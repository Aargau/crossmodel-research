# An explicit certificate modulo 32003

For the distinct-mean chart with $w=1$, six polynomials $C_4,\ldots,C_9$ in the archive satisfy

$$
\sum_{i=4}^{9} C_iG_i
= (4b^3-27c^2)\operatorname{Norm}(d+eX-K)
\quad\text{in }\mathbb F_{32003}[b,c,d,e,j].
$$

Here $X^3=bX+c$, $K=X^2-b$, and $G_i$ is the primitive integer polynomial obtained from the $K$ coefficient in the raw cube moment of order $i$. The norm is the determinant of multiplication in the basis $1,X,K$. The archived identity establishes membership of the first power of the open-set polynomial in this prime field. [Mean coordinates and recurrence](../../notes/sparse-cubes-mean-symmetry.md)

From the repository root, run

```text
python -B scripts/check_sparse_cube_s3_cofactor.py --compare-generators adjudications/s3-cofactor/w1-32003.json.gz
```

The optional flag uses SymPy to regenerate all six input polynomials and the target over the integers. The product check itself uses only the Python standard library. It expands the six products in integer arithmetic, subtracts the target and reduces every accumulated coefficient modulo 32003. The check traversed 122,329 distinct monomials. As a negative control, increasing the first target coefficient by one caused a nonzero discrepancy.

| Order | Multiplier terms | Total degree |
| --- | ---: | ---: |
| 4 | 73,414 | 29 |
| 5 | 55,487 | 27 |
| 6 | 40,690 | 25 |
| 7 | 26,113 | 23 |
| 8 | 17,740 | 21 |
| 9 | 2,005 | 15 |

Singular produced the cofactors using a degree reverse lexicographic ring, the input order shown above and `lift(I,ideal(H),U,"slimgb")`. Its unit matrix was `[1]`, and direct multiplication in Singular also gave zero discrepancy. The gzip-compressed JSON holds rows of integer coefficients followed by the five exponents for the input polynomials and target. The six multiplier strings use Singular's compact monomial notation. [Certificate archive](w1-32003.json.gz) · [Product checker](../../scripts/check_sparse_cube_s3_cofactor.py)

The archive SHA-256 is `bfc53bdd373dbc14ebec3534843efbcc8101d21024af3c6e87884185cc590233`.
