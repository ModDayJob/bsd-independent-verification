# BSD-001 — rank bounds and rational point independence
Date: 2026-12-30. Upstream: openai/math, commit 25d68c071b4859f800ddbe07a3d51f37830104d2 (weak BSD, family 386).
This is an independent **partial mathematical reconstruction**, not a complete proof or independent kernel replay. The upstream challenge is externally reported accepted in eight checks; the six challenges together passed 48 checks, repeated on isolated machines on December 24: https://math.mit.edu/~drew/openai-bsd/. That report allows propext, Classical.choice, Quot.sound. We do not infer that our own three declaration-level axiom reports have run.

## 1. Frozen statements and conventions
Let E/Q be nonsingular. G=E(Q), including O. Its integer-module rank rho is cardinal-valued. For each prime p the local minimal Weierstrass polynomial is f_p(T)=1-a_p T+p T^2 at good reduction, 1-T or 1+T at split/nonsplit multiplicative reduction, and 1 at additive reduction. Here a_p=p+1-#E(F_p) including O. L is *entire* and agrees with the actual infinite product of f_p(p^(-s))^(-1) for Re(s)>3/2; HasProd is a convergence proposition, not a totalized product value. The finite analytic order a at 1 is distinguished from infinity using extended naturals. This uses the all-prime L-function, unlike the incomplete Euler product in the original chat.

Source: EllipticRank/Statement.lean, RankCircuits/Arithmetic.lean, BSD/Statement.lean, RADCOM/HasOrder.lean (paths under lean/OAI/NumberTheory).

Upper: for every E, existence and uniqueness of L; any such L is nonzero for Re s>3/2, and there exists a natural a equal to its analytic order, with rho<=a.
LowerShort: for every short integral nonsingular W and positive integer a, if there exist E, its nonsingularity proof, an invertible variable change u with u*E=W, and its actual L of order a, then there are a points P_i in W(Q) with no nonzero integral relation.
Independent: for every E and its L, m<=analytic order implies m points of E(Q) independent modulo torsion.
MainStatement: both inequalities on the same curve and L give equality. No claim about Sha or leading coefficient is proved here. No transfer to a quadratic twist is implicit in LowerShort.

## 2. Upper: exact reduction and the analytic bottleneck
EllipticRank.upper = upper_of_arithmetic modularity.completion arithmetic.
Existence comes from a completion; uniqueness follows because convergence of the same Euler product gives equality on the open half-plane, then holomorphic identity theorem on C. The auxiliary Continued functions agree on Re s>1, since that half-plane is connected and contains Re s>3/2.

The key arithmetic proposition combines RankBound, EllipticRH and Radial. Radial requires a single L, holomorphic and nonzero on Re s>1, and for **every** natural r<=rho and **every** real c<r, eventually as x tends to 0 from above,
    c < x Re(L'(1+x)/L(1+x)).
A function whose analytic order is infinity is zero in a neighborhood and hence identically zero; this contradicts nonvanishing on the half-plane. Thus a is finite. Factor L(s)=(s-1)^a g(s), g analytic and g(1)!=0. Differentiation and division give
    x L'(1+x)/L(1+x)=a+x g'(1+x)/g(1+x).
Continuity of g'/g near 1 implies the limit is a. The strict eventual estimate for every c<r is equivalent to r<=a: if a<r choose c strictly between a and r; convergence contradicts the estimate. Conversely c<r<=a implies the estimate eventually. If rho>a, cardinal successor gives r=a+1<=rho, impossible. This also rules out infinite rho; no finite rank coercion can collapse infinite rank to zero. The proof in Radial.lean matches this argument. The completion has nonzero prefactors for Re s>0; its functional equation reflects zeros across Re s=1. Nonvanishing on the right therefore also excludes completed zeros on the left.

What supplies Radial? EllipticRank/Main -> Down.finish -> Down.arithmetic -> HW.arithmetic_of_window. Production supplies PNT.Effective and Desk.Arranges; activation, passage, soundness, tightness, engine, solver, and coupons are actual provider obligations, not declared mathematical axioms. HW.Tests asserts, for each matched environment and allowed rank, a cofinite subset S of *any* chosen cofinite prime set T with CellTests. Its rank r is either zero or the environment's rank with untwisted matching. It obtains these tests from Cab.airBudget.tests; the existence of this budget with its uniform bounds is not proved in this audit.

The source HW.arithmetic_of_window takes every r<=rho, chooses a matching environment, restricts to cofinite genuine Frobenius-angle primes, calls Tests, then CellTests.radial and continued_scores. For rank-zero environment, the auxiliary twist is explicitly d=1+16A+64B (odd, nonzero), with point (d/4,d^2/8) on y^2=x^3+d^2 A x+d^3 B. Substitution gives y^2=d^4/64 and RHS=d^3(1+16A+64B)/64. This is an auxiliary twist, not a rank-zero point on the original curve. The source must ensure the correct angle flip and cofinite bad-prime correction. For positive r it uses r independent original points. The p-adic non-torsion and environment construction remain dependencies.

Analytic continuation mechanism (HW/Continue.lean): on Re z>0 define pitch(z)=Laplace(kernel)(z)/moment(z)+finite-correction tone(z). The primitive F of -pitch with normalization F(1)=the original Dirichlet expression at 1 exists by analytic primitives on convex overlapping disks; equality on Re z>1/2 follows by derivative and normalization. Define L(s)=badPart(s) exp(F(s-1)). This is nonzero on Re s>1 once badPart is regular/nonzero, and matches Euler product for Re s>3/2. Its log derivative at 1+x is Z(x)-lap(K)(x)/momentR(x), with Z continuous at 0 and momentR(0)=width^2>0. The score inequality -x lap(K)(x)>d width^2 for every d<r eventually (as furnished by hky.lap_K; check exact inequality orientation in full score definition) and c<d<r give (c-x Re Z(x))*momentR(x)<d width^2, hence c<x Re(L'/L). This reconstructs bridge conditional on kernel bounds, moment nonvanishing, normalized Euler product, and actual RadialScores. CellTests.radial uses polynomial growth, long-range test bounds, hot palette, gap/jitter estimates, polar and Laplace machinery; those deep uniform bounds remain open in our audit.

## 3. LowerShort: explicit supplied services
RADCOM.Join.LowerShort (Join/Part24) calls Spine.lowerShort (Hub/Spine). All 26 direct service arguments have matching declarations in the 24 Join files; DIRECT_PROVIDERS.md and join_declarations.json record exact locations and lexical references. A service class : Prop with a field claiming a construction is not itself a new axiom if the caller constructs an inhabitant; tracing the provider proof is essential.

Spine.lowerShort introduces W,a>0,HasOrder W a. Its successive constructions:
1. Tower.exists_tower yields T with T.E=W (the rfl substitution anchors the final curve) and tower laws, levels, bridge.
2. C04.Construction.simultaneous on the two-element set {T.E, Curve.aux} supplies common cohomology/model W0, primes, packet and separation. Both colors belong to the same system.
3. C06.Stage.build supplies tagged test family Y, common K and supply. C07.Stage.build produces group G (full), rotation R, Haar/trace, ready and primed data.
4. C09.Spine.room uses the analytic order a to produce tapes and room for the optimal rotor action. This is a major analytic-to-geometric interface; do not treat it as proven from numerical tests.
5. inner W0 chooses free ultrafilter on N, constant family limit V, shifted joint map J and coordinates for its constant embedding delta. calibrate uses C10.Spine.realize and C11.Stage.realize to obtain D0, a free ultrafilter, joint L, rig and calibrated Gram family c.Valid.
6. Persistence: push R,Y, trace, Haar, priming and book data along the strong embedding F; preserve optimality, pad supply and tapes.
7. C12.Installer.install L creates final D, good ultrafilter joint N, strong map i, flattening. Saturation and scalar extension depend on their separately supplied services. Then Split.Spine.splitting and C12.Stage.align give aligned calibration.
8. C13.Stage.exists_mix constructs a mixed object M with core, energy, transfer and translation structures.
9. C15.Stage.points finally yields a integral-independent rational family on T.E. No existential point on an arbitrary different curve satisfies the statement.

The 26 providers are all explicit at the call; their 754 Join declaration headings are inventoried, not all independently reconstructed. The stages, particularly C09 angular energy input, C13 coordinate labels, and C15 support, are major proof obligations.

## 4. C15 endpoint — reconstructed contradiction
StageProof uses five lanes per axis j=0,1,2,3,4 with post index i+a*j. For a>0, these are distinct for fixed i and retain the same axis label. After restoration obtains thresholds R1,R2, for arbitrary R0 sets C0=max(R0,200a,R1,R2). Simultaneous returns gives R>C0 and rational c_i with c_i^2>=200aR, then propagation, comparison and support on lane 0. The same R works on every one of the finitely many axes. This proves M.Supported conditional on the six provider classes. In Join Part23 those classes are supplied (RestorationThm, ReturnsThm, PropagationThm, ComparisonThm, SupportThm, Independence).

Endpoint/Combine.lean fixes R>=1 and labels x_i, points P_i, c_i once, then for all sufficiently large N obtains integers N<=m_i<=2N and a common ticket with slope cap h=sum_i R*m_i. Ticket tensor product: for positive ranks r1,r2, degrees d1<=h1*r1,d2<=h2*r2, tensor degree d1*r2+d2*r1 <= (h1+h2)*r1*r2. Supports persist when tensors have disjoint frames. Finite intersection of eventual sets ensures one common N, not separately chosen incompatible sizes.

Assume nonzero integral v with sum v_i P_i=0. Define d=8a, mass=sum v_i^2, N=10 d mass. Increasing v by an integer k scales mass and N by k^2 and preserves relation. For any fixed eventual threshold choose k large enough, before selecting m_i. The fixed points, c_i, R and splitting constant C do not change. This is the exact quantifier discipline of fresh.

For the real scalar analogue of the source quaternion-Hermitian widths, use coordinate rows z_i (marker), u_i (auxiliary), with orthogonal incidence for u_i. Define:
    Q = sum m_i (z_i-c_i u_i)^*(z_i-c_i u_i)
    S = d (sum v_i z_i)^*(sum v_i z_i)
    G = (d/2) (sum v_i c_i u_i)^*(sum v_i c_i u_i).
Source generalizes through QMat/HMat; the real quadratic-form argument below is independent and extends to real coefficient combinations of quaternion rows given the norm and Hermitian order identities. Cauchy-Schwarz on any test column implies
    10 S <= sum m_i z_i^* z_i    (since m_i>=10d mass).
In particular marker subtraction of 4S retains at least half the marker width. Also put x=sum v_i(z_i-c_i u_i), y=sum v_i z_i. Then d x^*x<=Q and d y^*y=S. The squared difference bound (y-x)^*(y-x)<=2(x^*x+y^*y) implies G<=Q+S. G is supported purely on auxiliary coordinates. Its energy payment using incidence orthogonality is
    <G,gram> = (d/2) sum v_i^2 c_i^2
              >= (d/2)*200aR*mass
              = 10aR N.
The source variational lemma OK.le_energy transfers this to energy(Q+S). Independently on real block matrices, eliminating the marker variables yields Schur-complement trace d sum(v_i c_i)^2/(1+d sum(v_i^2/m_i)), at least the G trace because the denominator is <=1.1. This is a useful finite control, not a proof of the category construction.

Splitting gives an auxiliary constant C independent of v and m. For sufficiently large N, C<8aRN, while h<=2aRN. Descent supplies energy(Q+S)<=h+C. Combined,
    10aRN <= energy(Q+S) <= h+C < 10aRN,
a contradiction. All signs and constants check. If the relation is torsion rather than zero, multiply by its positive order; a nonzero integer vector stays nonzero. Therefore independence modulo torsion follows.

### The geometric descent, conditional on exactness and transfer
Endpoint/Splitting: over a commutative local ring, if z(P)^n=z(Q)^m=0, their residue points are O, and the group law on the identity disk writes z(P+Q)=u z(P)+v z(Q). Binomial expansion gives zero at exponent k>=n+m-1. Integer multiplication preserves nilpotence exponent. For a points each exponent 4D^2, the source safe bound is 4aD^2; nil_sum handles empty case with max(1,...). Under a relation, the mapped sum of translated deviations equals the sum of the coordinate points, so the thick rectangle maps to the tube via the integral row matrix of v. Pulling the axis patch produces two factors tau_i and a common V; their cross difference tau_0*(tau_1 V)-tau_1*(tau_0 V)=0 on the rectangle. Rectangle absorption rewrites this difference into the ideal generated by coordinate literal multipliers. The same absorption yields the two image covers. At the endpoint the paired pencil has widths 4D^2 and 6D^2, so positivity needs m_i>10. The actual paired-rectangle cohomology/exactness and axis fixed-cost bounds remain open.
Endpoint/Descent: if f0,f1 are a column with cokernel p and integral lifts g0,g1 obey g0 f1=g1 f0, then (g1,-g0) kills the column. It factors through p. If im(g0)+im(g1)=B, the induced map onto B is epi. The transfer/support hypotheses supply exactly this image equality and cross identity. For semistable A of slope s, rank additivity r(A)=r(B)+r(K) and supermodularity yield d(A)<=d(B)+d(K), d(K)<=s*r(K), hence s*r(B)<=d(B). The shift changes degree by C*r(B); positive r(B) and ticket cap give energy<=h+C. Audit status: linear factorization and slope arithmetic reconstructed; category rank/degree supermodularity, equality of generic/integral lifts, actual epi/transfer and semistability require deeper verification.

### A semantic edge to audit
Site(x,P) only states that if a point has all labels x then it equals P. In rational_site, nonexistent labels are assigned O and Site holds vacuously. This is not automatically an error: the paired-rectangle theorem uses only an implication from simultaneous zeros to the proposed point; empty zeros may still imply absorption. The source EC/Jet/Endpoint.lean uses u_site then paired_rectangle, with positivity from m_i>10. Need verify the paired-rectangle and support properties in the empty-label case; no valid counterexample to the complete construction yet. Do not silently strengthen Site into existence of a point. Also verify all quantifier uniformity of AxisPatch constant C, coefficients and arbitrary local rings.

## 5. Independent and the same-curve bridge
ShortBridge.independent_of_short handles m=0 by the empty family and the unique zero vector. For m>0, Upper supplies finite a>=m, reduce_short gives W and variable change u. Since HasOrder remembers E,u,L and its exact order a, LowerShort applies to W without any need to identify bad factors under a change of variables. A short model exists in characteristic zero by completing the square and shifting x then clearing denominators. For short coefficients A,B, discriminant -16(4A^3+27B^2) is nonzero. Scaling x'=q^2 x,y'=q^3 y gives A'=q^4 A,B'=q^6 B and discriminant scales q^12, with inverse over Q for q !=0. The actual code uses HW.exists_short and HW.VC.equiv and W.pointEquiv; inspect their proofs for full Weierstrass equations.

The group isomorphism W.Point(Q) -> E.toAffine.Point transports Z-linear independence: if sum n_i e(P_i)=0 then injectivity implies sum n_i P_i=0. Restrict to first m indices via Fin.castLEEmb, injection preserves independence. For torsion relation choose positive n annihilating the sum; then sum (n*n_i) P_i=0 and every n*n_i=0, so n_i=0 in Z. Conversely zero is torsion, so torsion-independence implies ordinary independence. This argument uses no unproved BSD direction. lower_of_short applies Module.le_rank_iff, giving m<=rho. Assembly.of_bounds specializes m=a, gets a<=rho and rho<=a, and order antisymmetry yields equality. WeakBSD.lean matches local polynomial coefficients using modularity atlas, Euler coefficients and product uniqueness, then translates finite cardinal rank and natural order to Mathlib finrank and meromorphicOrderAt.

## 6. Foundation and verification status
78 selected pinned modules (10,738 lines) verified against Git blob SHA; 1,440 *distinct unfetched OAI imports* are listed, not declared verified. All 24 Join parts were read and 754 public Join declarations lexically indexed. This is an import frontier, not a declaration-level closure. All 26 direct LowerShort providers have source references, not all independently established. The published proof explorer lists 14,694 local modules in the full weak BSD build closure. No proof objects were replayed locally; lean/lake unavailable in this shell. AuditRank.lean is an unexecuted diagnostic to run in the exact upstream checkout with Lean v4.34.1 and its locked Mathlib. External permitted axioms are classical choice, propositional extensionality, quotient soundness; we have not verified the actual axiom inventory of these roots. No source-level absence of a textual axiom or sorry can certify this.

Exact tests: python3 exact_tests.py, see test_run.txt. 62,000 assertions passed, including explicit negative controls, radical/order finite polynomial identities, torsion-free component arithmetic with torsion, scaling/fits/gain/Schur trace and strict margin, binomial nilpotence bound, auxiliary twist equation and change of model. The first trial failed due to test generator selecting c too small for the assumed lower bound; fixed the input generator (c magnitude 200..280), not the theorem. These are exact finite arithmetic analogues, not testing infinite primes, all models, universal limit claims, all matrix instances, or existence of all necessary services.

## 7. Next dependencies (priority)
1. C15.Endpoint.Geometry + Combine + Descent: audit actual quaternion-Hermitian order and energy elimination, fixed-cost AxisPatch and paired_rectangle including empty labels.
2. C15 support/propagation/returns and C13 mix; inspect that actual rational labels are recovered/used without assuming the desired independence.
3. C09.Spine.room and its analytic input (HasOrder to energy) — check same curve, error scales, uniform quantification.
4. Upper: HW.Tests / Cab.airBudget.tests -> CellTests.radial -> radial_of_large and kernelFacts. Audit cofinite choice for each rank, absolute convergence, normalized Euler factors, analytic continuation and positivity.
5. Full declaration export closure and independent kernel+statement comparator on pinned version. Compare export hashes from Sutherland and obtain root axiom reports. No need to finish GLN first, no GLN dependence yet demonstrated.

Companion GLN investigation: https://github.com/ModDayJob/gln-independent-verification/tree/verification. Separate evidence and conclusions.
