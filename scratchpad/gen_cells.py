cells = [
 ("A", "type-A_(5,5,5,5)", [5,5,5,5], 8, 4, 625),
 ("A", "type-A_(5,5,5,5)", [5,5,5,5], 8, 5, 7500),
 ("A", "type-A_(5,5,5,5)", [5,5,5,5], 8, 6, 12500),
 ("A", "type-A_(5,5,5,5)", [5,5,5,5], 10, 6, 7500),
 ("B", "type-B_(10,5,5)", [10,5,5], 7, 5, 1250),
 ("B", "type-B_(10,5,5)", [10,5,5], 7, 6, 5100),
 ("B", "type-B_(10,5,5)", [10,5,5], 9, 4, 125),
 ("B", "type-B_(10,5,5)", [10,5,5], 9, 5, 4000),
 ("B", "type-B_(10,5,5)", [10,5,5], 9, 6, 13000),
 ("C", "type-C_(10,10)", [10,10], 6, 6, 2500),
 ("C", "type-C_(10,10)", [10,10], 8, 5, 500),
 ("C", "type-C_(10,10)", [10,10], 8, 6, 20500),
 ("C", "type-C_(10,10)", [10,10], 10, 4, 25),
 ("C", "type-C_(10,10)", [10,10], 10, 5, 300),
 ("C", "type-C_(10,10)", [10,10], 10, 6, 2000),
]

for tag, label, cyc, k, m, target in cells:
    cell_id = "%s_k%d_m%d" % (tag, k, m)
    fname = "search/probe/wac_v1/r4cells/r4_cell_%s.g" % cell_id
    content = """CELL_LABEL := "%s_k%d_m%d";;
W0LABEL := "%s";;
W0CYC := %s;;
K := %d;;
M := %d;;
TARGET := %d;;
OUTFILE := "search/certs/.r4_cell_%s.json";;
REPSFILE := "search/certs/.r4_cell_%s_reps.g";;
TRY_CAP := 600000000;;
TIME_CAP_SEC := 900;;
Read("search/probe/wac_v1/r4_cell_logic.g");;
""" % (label, k, m, label, cyc, k, m, target, cell_id, cell_id)
    with open(fname, "w") as f:
        f.write(content)
    print(fname)
