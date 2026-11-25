# Sharp bound when an input vanishes

For integer exponents and real coefficients, let the nonzero polynomial F be the sum of three signed binomial cubes. If at least one input vanishes at a positive root r of F, the multiplicity of that root is at most seven. Seven is attained. This strengthens the corresponding restricted case in packet N6.

Use the analytic coordinate X=r exp(t) at the root. A zero input polynomial, a monomial, or a sum with at most two genuine cubes needs care. If any input is identically zero, the two remaining cubes must cancel at the root. If both vanish, write the sum as P³−Q³ (absorb signs into real coefficients). The order of the factor P²+PQ+Q² is exactly two because each nonzero vanishing binomial has a simple positive root and the real quadratic form is positive definite. The factor P−Q has at most four monomials and order at most three unless zero. If neither remaining input vanishes, the same factorization gives order at most three. These cases include any identically zero binomial. For three nonzero inputs exactly two cannot vanish at r. A nonzero monomial never vanishes at r and is included in the one-vanishing calculation (centered variance zero).

**Three vanish.** Assume order at least eight. After removing t³ and individual nonzero constants, the three functions have the form exp(mt)(sinh(dt/2)/(dt/2))³, with integer width d>0, rational mean m=3(a+b)/2 and variance d²/4, for input exponents a,b. One function equals a convex mixture of the other two through moment four because the three nonzero outer coefficients sum to zero. When the means coincide, the second and fourth moments force identical variances and thus identical normalized functions. Only the zero polynomial could then have this contact. Otherwise normalize the difference between component means to one by a common rational rescaling and shift the target mean to zero. Write p=k/n for the first mixture weight and q=1−p, with positive coprime k,n and 0<k<n. This weight is rational because the three means are rational. The component means become q and −p; the target mean is zero. Each normalized standard deviation is rational because the original widths are integers and the rescaling is rational. The moment equations through degree four in the companion Taylor argument give, in order of the second component, first component and target,
```
9 n² v2 = 8k² − 11kn + 8n²
9 n² v1 = 8k² − 5kn + 5n²
9 n² v3 = 5k² − 5kn + 8n².
```
An integer which is a rational square is an integer square. None of the 192 residue pairs (k,n) modulo 16 with at least one odd makes all three expressions square residues. This rules out this case.

**One vanishes.** An order at least eight requires equality through Taylor degree four after removing t³. Use the centered ODE, its cumulants K_j, and the parameters h,d,v defined in the companion Taylor argument. When the centered variance v=0 or the two ODEs coincide, the normalized nonvanishing functions agree identically and cannot cancel the nonzero third term to order eight. Otherwise d is nonzero. The third and fourth cumulants require h(d²+40v)=0 and K4+(2/5)K2²=0. If v=−d²/40, the latter left side equals
```
−(18549d⁴ + 14720d²h² + 400h⁴)/350000,
```
which is negative. If h=0, write u=v/d². The fourth-cumulant equation gives 816u²−844u−1=0. To see u is rational, write a_i,b_i for the original (integer) exponent pairs of the two nonvanishing inputs and m for their common logarithmic derivative. Centering gives v=−(a_i−m)(b_i−m) for both i. As d≠0, their exponent sums are different. Equating the two products determines m as a quotient of differences of integer products and sums, so m and v are rational. Also 2d is the difference of those exponent sums. But the discriminant 715600 lies strictly between 845² and 846². This excludes the second case.

**Attainment.** Put
```
F(X)=45(X⁴−X²)³−9(X⁵−X)³+(X⁶−1)³.
```
The integer weights can be absorbed into real binomial coefficients by taking real cube roots. In the factorization F=(X−1)⁷(X+1)³Q, the coefficients of Q in ascending order are 1,4,13,23,35,23,13,4,1. Thus the root 1 has order exactly seven. This gives a lower-bound control for the full conjecture as well.
