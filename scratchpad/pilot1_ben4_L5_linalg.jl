# PILOT-1 ben4 -- L5 linear algebra: VW relation matrix (11), rank-revealing kernel,
# and the ECHELONIZED basis (KMSV Sec.5's "echelonized basis ... with respect to the
# coefficients b_n" = reduced row echelon form of the kernel in the natural order n=0,1,2,...).
#
# Arb/Nemo has no SVD, and VW's Sec.3 "Computing the numerical kernel" uses one; we use a
# column-pivoted modified Gram-Schmidt (rank-revealing QR) in Complex{BigFloat} instead.
# The pivot-norm sequence r_1 >= r_2 >= ... interlaces the singular values, so the
# rank gap it exhibits is the same diagnostic VW read off the SVD.  For a genuine
# singular-value spectrum we ALSO downcast to ComplexF64 and call LinearAlgebra.svdvals.

# ---- dimension formula (cocompact Gamma, signature (g'; e_1..e_r)), Shimura/Riemann-Roch
# dim M_k = (k-1)(g'-1) + sum_i floor(k(e_i-1)/(2 e_i))   (k even >= 4);  dim M_2 = g'
dimMk(k::Int, gp::Int, es::Vector{Int}) =
    k == 0 ? 1 : k == 2 ? gp : (k-1)*(gp-1) + sum(div(k*(e-1), 2*e) for e in es)

# ---- VW (11): one relation row for a sample point w --------------------------------------
# returns (row, ok, absw_reduced, trivial)
function vw_row(R::Reduction, w::CB, k::Int, N::Int, rho::BF)
    z  = zcoord(R.p, w)
    zr, gam, gamp, nit, conv, np = gamma_reduce(R, z)
    gamp[1] == 1 || return (CB[], false, BF(0), false)
    conv || return (CB[], false, BF(0), false)
    triv = maximum(abs.(gam - ID2)) < 1e-30 || maximum(abs.(gam + ID2)) < 1e-30
    wp = wcoord(R.p, zr)
    g  = minv(gam)                       # VW's g: z' = g z  (we produced z = gam z')
    jk = jfac(g, z)^k
    c1 = (1 - w )^k * jk
    c2 = (1 - wp)^k
    row = Vector{CB}(undef, N+1)
    wr  = w/rho; wpr = wp/rho            # VW Remark 3.4 rescaling b_n = rho^n btilde_n
    a = CB(1); b = CB(1)
    for n in 0:N
        row[n+1] = c1*a - c2*b
        a *= wr; b *= wpr
    end
    (row, true, abs(wp), triv)
end

function build_A(R::Reduction, k::Int, N::Int, rho::BF, radii::Vector{BF}, mult::Float64,
                 offset::BF)
    rows = Vector{Vector{CB}}(); maxwp = BF(0); ntriv = 0; nbad = 0
    for rr in radii
        Q = ceil(Int, mult*(N+1))
        for m in 0:Q-1
            th = 2*PI_BF*(BF(m) + offset)/Q
            w  = rr*exp(CB(0,1)*th)
            row, ok, awp, triv = vw_row(R, w, k, N, rho)
            ok || (nbad += 1; continue)
            maxwp = max(maxwp, awp)
            if triv; ntriv += 1; continue; end
            nr = sqrt(sum(abs2, row))
            nr > 0 && push!(rows, row ./ nr)
        end
    end
    A = Matrix{CB}(undef, length(rows), N+1)
    for (i, r) in enumerate(rows); A[i, :] = r; end
    (A, maxwp, ntriv, nbad)
end

# ---- rank-revealing QR (column-pivoted modified Gram-Schmidt) -----------------------------
function rrqr(A::Matrix{CB})
    M, n = size(A)
    C = copy(A)
    Rm = zeros(CB, n, n)
    piv = Int[]; used = falses(n); pivnorms = BF[]
    Q = Vector{Vector{CB}}()
    for _ in 1:min(M, n)
        jb = 0; nb = BF(-1)
        for j in 1:n
            used[j] && continue
            nj = sqrt(sum(abs2, @view C[:, j]))
            if nj > nb; nb = nj; jb = j; end
        end
        jb == 0 && break
        push!(pivnorms, nb)
        nb <= 0 && break
        used[jb] = true; push!(piv, jb)
        q = C[:, jb] ./ nb; push!(Q, q)
        i = length(Q)
        for j in 1:n
            c = sum(conj(q[m])*C[m, j] for m in 1:M)
            Rm[i, j] = c
            @views C[:, j] .-= c .* q
        end
    end
    (piv, pivnorms, Rm)
end

# rank detection: threshold on the pivot-norm sequence (relative to the leading pivot).
# tolrel = 1e-3 sits in the empty band between the two clusters seen in every run
# (numerical-kernel pivots <= 1e-4, in-range pivots >= 1e-1); the achieved gap ratio
# (last kept pivot / first dropped pivot) is returned so the separation is auditable.
function rank_from_gap(pivnorms::Vector{BF}; tolrel = BF("1e-3"))
    n = length(pivnorms); tol = tolrel*pivnorms[1]
    r = n
    for i in 1:n
        if pivnorms[i] < tol; r = i - 1; break; end
    end
    gap = r < n ? pivnorms[r]/pivnorms[r+1] : BF(Inf)
    (r, gap)
end

# ---- kernel basis from RRQR, then echelonise in natural column order ----------------------
function kernel_basis(A::Matrix{CB}, piv::Vector{Int}, Rm::Matrix{CB}, r::Int, n::Int)
    pv = piv[1:r]
    free = setdiff(1:n, pv)
    K = zeros(CB, length(free), n)
    for (fi, c) in enumerate(free)
        # solve upper-triangular T alpha = rho_c with T[i,l] = Rm[i, pv[l]], rho_c[i]=Rm[i,c]
        al = zeros(CB, r)
        for i in r:-1:1
            s = Rm[i, c]
            for l in i+1:r; s -= Rm[i, pv[l]]*al[l]; end
            al[i] = s / Rm[i, pv[i]]
        end
        K[fi, c] = 1
        for l in 1:r; K[fi, pv[l]] = -al[l]; end
    end
    K
end

# reduced row echelon form in the natural column order n = 0,1,2,... (=> KMSV echelon basis)
function echelonise(K::Matrix{CB})
    d, n = size(K); K = copy(K); piv = Int[]; row = 1
    for c in 1:n
        row > d && break
        bi = row; bv = abs(K[row, c])
        for i in row+1:d
            if abs(K[i, c]) > bv; bv = abs(K[i, c]); bi = i; end
        end
        bv < 1e-40 && continue
        K[[row, bi], :] = K[[bi, row], :]
        K[row, :] ./= K[row, c]
        for i in 1:d
            i == row && continue
            f = K[i, c]
            f != 0 && (K[i, :] .-= f .* K[row, :])
        end
        push!(piv, c); row += 1
    end
    (K, piv)
end

# ---- evaluate f_N at a point (b in the RESCALED coordinate btilde, i.e. b_n = btilde_n/rho^n)
function evalfN(bt::Vector{CB}, w::CB, k::Int, rho::BF)
    s = CB(0); a = CB(1); wr = w/rho
    for n in 1:length(bt); s += bt[n]*a; a *= wr; end
    (1 - w)^k * s
end
