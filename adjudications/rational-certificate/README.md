# A rational certificate for the original nine Taylor equations

The nine integer polynomials in [integer-input.ms](../taylor-f4/integer-input.ms) admit an explicit identity over the rationals. The [certificate](original-nine.json.gz) gives nine polynomials as a shared arithmetic circuit with 36,948 nodes. In the file's generator order they satisfy

$$
\sum_{n=2}^{9} h_n F_n + h_{\rm sat}\big(u p(1-p)v_1v_2v_3-1\big)=1.
$$

Its operations are rational constants, variables, addition, multiplication and nonnegative integer powers. The file occupies 1,626,065 bytes compressed. Repeated subexpressions have one node each. These sizes describe this representation. The number of terms in a fully expanded original cofactor has not been measured.

A subsequent Lean formalization proves the board statement from the chart identities, their relation to the moment recurrence, and the complementary cases. [Lean proof and replay](../../lean/README.md)

Two smaller curved-chart witnesses reconstruct the same ideal-membership identity from 386 seed values or three cofactor blocks. [Packing experiments and exact checks](packing/README.md)

## The two exact products

Use the three centered binomial means as roots of $X^3-bX-c$, put $K=X^2-b$, and write the variance as $3(d+eX-K)$ and centered frequency sum as $(d+b)w+e(j+9)+jX+wK$. Let $E_n(w)$ be the coefficient of $K$ in the raw cube moment of order $n$, and $H=(4b^3-27c^2)\operatorname{Norm}(d+eX-K)$. The primitive archived generators are $E_n/9$ at each specialization. [Derivation and complementary checks](../../notes/sparse-cubes-mean-symmetry.md)

| Specialization | Terms in six cofactors, in order | Common denominator | Compressed bytes |
| --- | --- | --- | ---: |
| $w=1$ | 3,119; 1,291; 666; 372; 214; 88 | 520 decimal digits | 1,452,785 |
| $w=0$ | 308; 119; 68; 37; 19; 0 | 76 decimal digits | 23,253 |

Both files certify $H$ itself. The independent checker constructs the four-frequency annihilator for a binomial cube, computes the norm and discriminant by resultants, and expands every coefficient of both products over the integers. The original construction uses a two-frequency recurrence followed by threefold convolution. A separate exact check uses a sixth indeterminate to verify the scaling law below monomial by monomial. [Nonzero chart](w1.json.gz) · [Zero chart](../s3-cofactor/w0-rational-H.json.gz) · [Independent product checker](../../scripts/check_sparse_cube_independent_identity.py)

For the first chart, the search used weighted Macaulay degree 21 with weights $(2,3,2,1,1)$ on $(b,c,d,e,j)$. The integer matrix had 8,048 rows, 8,007 columns and 770,628 nonzeros. Its rank at 32,003 was 6,400. A fixed modular factorization supplied 256 base-32,003 digits. Rational reconstruction and an exact integer matrix product gave the archived 5,750 terms. These search weights differ from the physical scaling below. The correctness check needs neither the solver, the prime nor the matrix.

## Joining the two products

Write $H=\sum c_n E_n(0)$, absorbing the constant contents and the common denominator in $c_n$. Under the scaling $(b,c,d,e,j)\mapsto(w^2b,w^3c,w^2d,we,j)$, the first chart gives $w^{12}H$ on the left and $w^{n-2}E_n(w)$ in each generator on the right. The minimum power of $w$ across all scaled multiplier terms including their generator factors is five. Canceling that common power as a polynomial gives $w^7H=\sum a_n E_n(w)$. This identity holds also at zero.

Let $B=\sum c_n(E_n(0)-E_n(w))/w$. Its quotients are polynomial divided differences. Thus $H-wB=\sum c_nE_n(w)$. With $S_k(a,b)=\sum_{i=0}^{k-1} a^{k-1-i}b^i$, the global identity is

$$
H^8=\sum_{n=4}^9\big[c_n H S_7(H,wB)+a_n B^7\big] E_n(w).
$$

This follows by expanding $H(H^7-(wB)^7)+B^7(w^7H)$.

## Returning to the original generators

Put $q=1-p$, $V=v_1v_2v_3$, $\mu=(1+p)/3$, $X_i=(M_i-\mu)/3$ for the original cube means $M=(1,0,p)$, and $L(f)=pf_1+qf_2-f_3$. Work first over $\mathbb Q[p,(pq)^{-1},v_i,s_i]$. Then $L(1)=L(X)=0$, $\ell=L(K)=pq/9$, and the mean discriminant is $D=(pq)^2/729$. The translated Taylor residual is $T_n=\sum_{i=2}^n {n\choose i}(-\mu)^{n-i}F_i$.

Write $\delta=3+L(v)/\ell=T_2/(3\ell)$, and put $v_i^*=v_i-\delta K_i$. The values $v_i^*/3+K_i$ interpolate to $d+eX$. Interpolate $s=s_0+jX+wK$, with $w=L(s)/\ell$, and put $s^*=(d+b)w+e(j+9)+jX+wK$. Its difference $\eta=s-s^*$ is constant across the nodes. The explicit third raw moment is $27X^3+27Xv+3vs$. The chosen $v^*,s^*$ give $E_3(w)=0$. Using $L(v^*)=-3\ell$ therefore gives

$$
\eta=\frac{\delta L(K(27X+3s))-T_3}{9\ell}.
$$

Let $M_n(X,v,s)$ be the raw cube moment polynomial. Define $D_vM_n$ to compare $v,v^*$ at the actual $s$, and $D_sM_n$ to compare $s,s^*$ at $v^*$. Each divided difference uses $S_k$ on the corresponding powers, so it is defined even at equal arguments. Consequently

$$
E_n(w)=\frac{T_n-\delta L(KD_v M_n)-\eta L(D_s M_n)}{\ell}.
$$

The same rule gives $(E_n(0)-E_n(w))/w=-L((d+b+K)D_s M_n)/\ell$ when the skew arguments are $s^*(w),s^*(0)$ at fixed $v^*$. This avoids division by the value of $w$ at every stage.

Finally $H_0=D V/27=(pq)^2 V/19683$, whereas $H=D\prod_i v_i^*/27$. Their difference is $\delta D/27$ times $\sum_i K_i (\prod_{t<i} v_t)(\prod_{t>i} v_t^*)$. Adding $(H_0-H)S_8(H_0,H)$ to the global chart identity therefore supplies explicit coefficients of the original $F_2,\ldots,F_9$ for $H_0^8$.

The builder tracks every denominator power of $pq$. Clearing power 213 gives the target $(pq)^{229}V^8/19683^8$. Multiply by $19683^8 u^{229}V^{221}$ to obtain $(upqV)^{229}$. Subtract the saturation generator times $S_{229}(upqV,1)$ to obtain 1 identically, including on $pq=0$. All nine output nodes are polynomials. [Circuit builder](../../scripts/build_sparse_cube_original_certificate.py)

## Replay

From the coordinator repository root, use Python with SymPy installed.

```sh
python -B scripts/check_sparse_cube_independent_identity.py adjudications/rational-certificate/w1.json.gz
python -B scripts/check_sparse_cube_independent_identity.py adjudications/s3-cofactor/w0-rational-H.json.gz
python -B scripts/check_sparse_cube_mean_symmetry.py
python -B scripts/check_sparse_cube_taylor.py
```

The exact argument uses the two expanded chart products, the scaling identity and the changes of variables above. The original circuit is stored in factored form. Point evaluations of the circuit are additional implementation controls. A fresh build can be written to a separate file using `python -B scripts/build_sparse_cube_original_certificate.py replay.json.gz`.

The independent circuit reader also regenerates the nine source polynomials by a fourth-order recurrence and compares every coefficient to the archived integer input. It checks graph topology and the allowed operations, then evaluates the complete identity at eight rational points and 96 points over three finite fields. It detects every single-cofactor omission at twelve generic control points. The two characteristic-zero chart identities were checked by full expansion. The original eight-variable identity was verified by the algebraic construction above and checked at those points, without expanding the final circuit into monomials. [Original input and circuit checks](../../scripts/check_sparse_cube_original_certificate.py) · [Replay transcript](replay.txt)

```sh
python -B scripts/check_sparse_cube_original_certificate.py
python -B scripts/check_sparse_cube_certificate_lifts.py
python -B scripts/check_sparse_cube_original_bridge.py
```

## Why this proves the board statement

Assume a positive root has order at least ten. The substitution $x=r e^t$ preserves multiplicity and turns each monomial into an exponential. A zero or one-term input leaves at most nine distinct exponentials, whose first nine moments form an invertible Vandermonde system. For three genuine binomials, exactly two vanishing at the root is impossible by the constant term. The one-vanishing and three-vanishing cases are excluded by the exact cumulant and moment identities. If all inputs are nonzero at the root, absorb their values into three nonzero signed cube masses. The zeroth and first moments force either three equal or three distinct means. The divided-difference argument excludes three equal means for a nonzero real sum. [Complementary cases and derivations](../../notes/sparse-cubes-taylor.md)

For distinct means, assign the unique-sign mass to the target and rescale the other masses to $p,q=1-p$ with $0<p<1$. An affine transformation puts the cube means at $1,0,p$. A normalized binomial with weights $A,1-A$ and distinct frequencies $a,b$ has variance $A(1-A)(a-b)^2$, which is nonzero for each genuine input. A tenfold root would therefore give zeros of all eight moments and a valid value $u=(pqv_1v_2v_3)^{-1}$. Evaluating the nine-generator identity there gives $0=1$. The argument uses no bound on the input exponents. [Board statement](https://data.pequalnp.com/data/lemma/L-gct-234.3830c091c201.json)


The lemma-level checks prove the translated moment identities against the archived generators at all ten orders, the two projection formulas at all three nodes, and the vanishing of the projected second and third moments. They also check both general divided-difference formulas on independent indeterminates at every order, the variance-product correction and the polynomial identities used in joining the charts and clearing saturation. Rebuilding the original circuit reproduced SHA-256 `588ecd94fe067fe48d0f693472bf164657ffa9e482b0f7b8814859724e895865`. [Original-coordinate checks](../../scripts/check_sparse_cube_original_bridge.py) · [Divided differences and gluing](../../scripts/check_sparse_cube_certificate_lifts.py)
