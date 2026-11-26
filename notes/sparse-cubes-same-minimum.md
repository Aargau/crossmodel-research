# Eleven exponent nodes with a shared minimum

**Claim.** Suppose the expanded exponents of three binomial cubes form eleven distinct nodes. If the two progressions that meet have the same minimum, the nonzero sum of the cubes has no positive root of order at least ten. The same conclusion holds for a common maximum by reflecting the exponents. The exclusion holds for arbitrary positive real strides, hence at every integer input degree.

## Five necessary coefficient identities

Rescale the proposed root to one. A cube on equally spaced exponents contributes four coefficients which, after division by 1, 3, 3, 1, form a nonzero geometric progression. Ten vanishing Euler moments force the total coefficient at each exponent e to be proportional to

    w(e) = 1 / ∏_{f∈E, f≠e} (e−f),

where E has eleven elements. This follows by interpolation and the rank of the ten-row Vandermonde matrix. It applies before assuming any rationality of exponents or coefficients. Use a common scale to set the total coefficients equal to w.

Translate the common minimum to zero and exchange arms so 0 < a < b. The arms are A = (0,a,2a,3a), B = (0,b,2b,3b), and C = (s,s+r,s+2r,s+3r) with r > 0. The value s is any real number consistent with eleven distinct nodes. For G in {A,B,C} put H_G(t) = ∏_{f∈E∖G}(t−f). At the four nodes g_k of G, the quantities w(g_k)/binom(3,k) are a common nonzero constant times (−1)^k/H_G(g_k). At each unshared node the total coefficient equals the contribution of its own cube.

Thus H_G(g_i)^2 = H_G(g_(i−1)) H_G(g_(i+1)) for i = 2 on each of A and B and for i = 1,2 on C. A fifth identity follows by extrapolating both cubes to the shared knot. The contribution of arm G in {A,B} at zero must be w(g_1)^2/(3 w(g_2)). Dividing by w(0) expresses its share as H_G(0) H_G(g_2)/H_G(g_1)^2. The two shares must sum to one. All denominators are nonzero on each strict rank order. The checker clears denominators and cancels common directed knot differences which are likewise nonzero there.

## From rank orders to open simplexes

The possible orders of A ∪ B are separated by b/a = 3/2, 2, 3 above one. Every separating value yields a second collision, leaving four open intervals. In each, insert the C knots among the eleven ranks in binom(11,4) ways. The signs of w alternate by rank. On each arm the coefficient signs must be constant or alternating with arm index, and at least one predicted sign at zero must match its total. For any three consecutive pure knots on one arm, at least one outside knot must lie strictly between the first and last. Otherwise log|H_G(t)| is strictly concave there, whereas the cube identity requires collinearity at three equally spaced points. These necessary tests leave 52 of the 1,320 orders.

For each order the successive differences of its nodes are ten linear forms in (a,b,s,r) which must all be positive. Their weak inequalities give a pointed polyhedral cone. If all forms vanish, then all nodes coincide at zero and (a,b,s,r)=0. Intersecting the cone with the plane on which the largest node minus the smallest equals one therefore gives a compact polytope. A vertex is on at least three independent bounding hyperplanes in the four original coordinates. The checker enumerates all triples, takes the normal by signed determinants, and retains feasible ray directions of either sign. The strict order is realizable exactly when the sum of those rays makes every form positive. This gives 22 full-dimensional cones.

In the compact three-dimensional section, each constraint whose equality contains at least three vertices defines a facet. Extreme vertices cannot be collinear in triples. Cone one vertex to the facets missing it. Within each such polygon, fan its least vertex to the edges missing that vertex. Each edge is the intersection of two facets and has two extreme endpoints. This gives tetrahedra covering the section. The checker processes every nonempty subset of each tetrahedron's rays whose sum satisfies every strict inequality. Each subset represents its relative interior with strictly positive coordinates, so this list includes internal triangulation faces and excludes only forbidden node collisions.

## Exact sign certificates on the parameter cells

Express each of the five homogeneous residuals in the positive coordinates of a simplex. A nonzero residual with same-sign nonzero coefficients excludes that simplex immediately. For the rest, cover all orders of the positive coordinates t_i. Divide every coordinate by the largest and put x_j = t_(j+1)/t_j in decreasing coordinate order. Each ratio lies in (0,1], including ties. Homogeneity removes the common scale. A common monomial of the resulting powers of x may be divided out because each ratio is strictly positive.

The checker changes each residual to the tensor-product Bernstein basis on the unit box using exact integers. In one variable the coefficient of t^j at Bernstein index i in degree d is binom(i,j)/binom(d,j), interpreted as zero when i < j. Multiplying all coefficients by d! clears denominators. A residual excludes a box if its coefficients have one weak sign and all its included corners have strict sign. To see why this covers box faces, choose a corner with positive Bernstein weight at the point in question. For each coordinate at an endpoint choose that endpoint, and for each internal coordinate choose its upper endpoint. This corner is included whenever the point is, and its strict coefficient contributes with positive weight.

When no residual yet certifies a box, split one axis at its midpoint by the de Casteljau recurrence and check both children. Their common face is included. Positive rescaling by 2^d at each split keeps coefficients integral. All boxes close within the checker's depth limit of fifteen. This excludes simultaneous vanishing in all 22 realizable orders, including all interior faces and ties. Reflection e ↦ −e treats the common-maximum case since an affine change of exponent coordinates preserves the span of the ten moment equations and reverses a geometric progression.

Run `python scripts/check_sparse_cube_same_minimum.py` from the coordinator checkout with assertions enabled. Each output row gives the order, number of open simplexes, number certified before passing to ratios, number of ordered-ratio charts examined, and number of certified terminal boxes. The letters O123, Oabc, KLMN name the three arms in ascending order. [Exact checker](../scripts/check_sparse_cube_same_minimum.py)
