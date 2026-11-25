# Partial obstructions for contact of order ten

The open case in these calculations is three binomials nonzero at the root, with distinct logarithmic derivatives, without reflection symmetry. None of the arguments below settles that case. They allow real exponents, so the negative results apply in particular to ordinary polynomials. All calculations below have been checked by [the Taylor verification script](../scripts/check_sparse_cube_taylor.py) using Python and SymPy. The case splits and interpretation of the identities are mathematical arguments in this document.

Absorb each outer sign into its real cube root; rescale the positive root to x=1 and write x=exp(t). This local analytic coordinate preserves multiplicity. Identically zero terms can be discarded. With only two nonzero cubes the polynomial is a sum of at most eight distinct monomials and cannot have multiplicity ten unless zero (invertible Vandermonde on the distinct exponents). A single monomial among the three also leaves at most nine terms after expansion. A sharp cut between the four cases below is the number of individual binomials vanishing at t=0. Exactly two cannot vanish, by the constant term.

## Three vanishing binomials

Every such binomial is a constant times exp(bt)(exp(dt)-1), d>0. Divide its cube by t^3 and normalize its value at 0 to 1. The resulting function is exp(mt)(sinh(dt/2)/(dt/2))^3, where m=3b+3d/2. It is the moment generating function of a translate of the sum of three independent Uniform[-d/2,d/2] variables. Its centered second, fourth and sixth moments are v, (13/5)v^2 and (205/21)v^3, v=d^2/4. All odd centered moments vanish. Order ten implies that the three normalized mgfs have a nontrivial linear relation through degree 6 with coefficients summing to zero. Moving the coefficient with a unique sign to the opposite side and rescaling gives a mixture of two components with p,q=1-p in (0,1) equal to the third through degree 6.

If both component means agree, so does the target mean; the second and fourth moment constraints force the variance of the two-point list of component variances to be zero. The three mgfs are then identical, yielding only an identically zero sum. Otherwise make a common affine transformation, sending the target mean to 0 and the signed difference of component means to 1. The component means are q,-p. This transformation preserves the translated symmetric-uniform class. Let V be the second component's variance. The second and third moment conditions imply

    v1 = V+(2p-1)/3,  v2 = V,  v3 = V + p(2p-1)/3 + pq.

The fourth moment gives V=(8p^2-11p+8)/9. With this substitution the component mixture minus target fifth raw moment divided by pq equals 4(p-2)(p+1)(2p-1)/27. Thus p=q=1/2, v1=v2=1/2, v3=3/4. The sixth raw moment discrepancy then equals 1/42. This rules out this branch.

## One vanishing binomial

Normalize the nonvanishing terms so their cubes appear as a common constant times F^3-G^3, F(0)=G(0)=1. The remaining term vanishes to order three, so F-G vanishes to order at least three, by the nonzero factor F^2+FG+G^2. The first two derivatives agree. Write m=F'(0)=G'(0). Multiply all three binomials by exp(-mt) to center both nonvanishing ones, which preserves multiplicity. Now F and G have value 1, first derivative 0 and second derivative v in common. For a normalized centered binomial with exponential frequencies a,b, one has F''=(a+b)F'-abF. Evaluating at t=0 shows -ab=v. Thus F=F_s is exactly characterized by

    F_s''=s F_s'+v F_s, F_s(0)=1, F_s'(0)=0.

If v=0 both functions are constant; if their s values coincide the functions agree. Neither permits a nonzero sum with order ten. Otherwise write their s values as h+d and h-d, d nonzero. The function D=(F_{h+d}^3-F_{h-d}^3)/(vd t^3) has value 1. It must agree through degree six with one translated triple-uniform mgf. Hence its cumulants K_j, the derivatives of log D at zero, satisfy K3=K5=0, K4=-(2/5)K2^2 and K6=(16/21)K2^3. The last two follow from the centered moments above (or expanding log(sinh z/z)^3).

The recurrence for F_s derivatives at zero, followed by cubing the ordinary Taylor polynomial to order nine, gives

    K3=h(d^2+40v)/20
    K5=-h(2d^4+d^2 h^2-836d^2v-280h^2v+2240v^2)/140.

If h is nonzero the first constraint gives v=-d^2/40. The parenthesized expression in K5 then equals (243/10)d^4+8d^2 h^2>0. So h=0. Setting u=v/d^2, the fourth and sixth constraints yield

    816u^2-844u-1 = 0
    (8u-1)(1744u^2-1126u+1) = 0.

Their polynomial gcd is 1, excluding this branch.

## All nonvanishing with equal logarithmic derivatives

Normalize each F_i to have value 1, with its original cube constant retained in a signed coefficient c_i. Equal F_i'(0) allows centering all three at once. As above F_i satisfies F_i''=s_i F_i'+v_i F_i. For a centered monomial use F_i=1 and v_i=0. Put M_n(s,v)=(F_s^3)^(n)(0). Orders 0,2,3 give sum c_i=sum c_i v_i=sum c_i v_i s_i=0.

If any v_i vanishes, its F_i is 1. Two zero v_i force all zero. For exactly one zero, the two remaining s_i agree by orders 2,3, since both c_i v_i are nonzero. Order four uses M4=3v(s^2+7v), and forces these two v_i to agree as well. Their coefficients must sum to zero by order two, contrary to order zero and nonzero third coefficient. More generally one could omit monomials outright using the term count.

Assume v_i nonzero. Set L(g)=sum c_i v_i g_i; then L(1)=L(s)=0. If exactly two s_i agree, those two identities force the third weight to vanish, impossible. If all s_i agree, orders 0,2,4 yield sum c_i v_i^j=0 for j=0,1,2. With three distinct v_i the Vandermonde matrix is invertible. With two equal a nonzero weight at the unmatched v_i is impossible, and with all equal the sum vanishes identically.

Finally take distinct s_i. The functional L is a nonzero multiple of second divided difference on the three nodes, hence detects the quadratic coefficient in each quadratic interpolant. L(1/v)=sum c_i=0 implies 1/v_i is affine in s_i. Constant v violates order four since L(s^2)!=0. Write w_i=s_i+B, v_i=A/w_i with A nonzero. Let a,b,c denote the elementary symmetric polynomials of w_1,w_2,w_3. In particular c is nonzero. Order four reduces to L(s^2+7v)=0; L(1/w)/L(w^2)=1/c follows from 1/w=(w^2-aw+b)/c at the nodes. Thus A=-c/7. Order five reduces to L(s^3+22sv)=0. Using s=w-B and L(w^3)=aL(w^2) gives a-3B+22B/7=0, or B=-7a. In the quotient by w^3-aw^2+bw-c we can now use s=w+7a and v=-(w^2-aw+b)/7. At degree six the condition is L(s^4+53s^2v+61v^2)=0. Its reduced quadratic coefficient is -12(196a^2-b)/49. This forces b=196a^2, whereas real w_i imply b<=a^2/3, by the sum of squared pairwise differences. Hence a=b=0, and all w_i must be zero, contradicting c nonzero.

## All nonvanishing with reflection symmetry and unequal means

An additional restricted case has two reflection-related components with equal mixture weights and a symmetric target after removing a common shift. This imposes extra assumptions. Normalize the cube means to 1,-1,0. After centering the first component about its own mean its moments are M_j(s,v). The target, by symmetry of a nondegenerate binomial with two frequencies, has s_*=0, and matching the second moment gives v_*=v+1/3. The two components have identical even moments. For n=4,6,8 define P_n as the integer numerator after clearing denominators in

    sum binom(n,j) M_j(s,v) - M_n(0,v+1/3),   j=0,...,n.

The verifier computes P_4=9s^2v+36sv+12v-4 and checks gcd(Res_v(P4,P6),Res_v(P4,P8))=36 over the integers with the stated normalizations. Thus no complex parameter pair satisfies all three necessary equations, excluding this configuration.

## Remaining case

When the individual means (the logarithmic derivatives of their cubes at zero) are not all equal, any relation with nonzero coefficients c_i can be arranged as a two-component mixture equal to the target by assigning the unique-sign coefficient as target. Its mean equals the mixture mean, so all three means are distinct. The real affine normalization q,-p,0 with p+q=1 is available. Moment equality then defines a finite collection of explicit equations in p, the three v_i and three s_i. Normalize by matching the second and third moments to eliminate v3,s3 for v3 nonzero. The six constraints of degrees 4 to 9 in the five remaining unknowns are only a reduction. Counting equations and unknowns is not an inconsistency proof. The verification script does not assert one.
