p = 691
xA = [[386, 326], [476, 658]]
yA = [[175, 337], [156, 178]]
xB = [[658, 159], [595, 316]]
yB = [[399, 232], [423, 575]]


def tr(M):
    return (M[0][0] + M[1][1]) % p


def det(M):
    return (M[0][0] * M[1][1] - M[0][1] * M[1][0]) % p


def mul(A, B):
    return [[(A[0][0] * B[0][0] + A[0][1] * B[1][0]) % p, (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % p],
            [(A[1][0] * B[0][0] + A[1][1] * B[1][0]) % p, (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % p]]


print("trace(xA)=", tr(xA), "det(xA)=", det(xA))
print("trace(yA)=", tr(yA), "det(yA)=", det(yA))
print("trace(xB)=", tr(xB), "det(xB)=", det(xB))
print("trace(yB)=", tr(yB), "det(yB)=", det(yB))
print("trace(xA*yA)=", tr(mul(xA, yA)))
print("trace(xB*yB)=", tr(mul(xB, yB)))
