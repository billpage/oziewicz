# Index of results and open items

This index lists every labelled result (theorem, proposition, lemma, corollary,
definition) and every labelled open item in the [analysis notes](README.md),
with a section reference, a one-line paraphrase and a standing. The notes cite
each other by label; the index says, for a label, what it says, where it is, and
whether it still stands.

**Read the note before relying on a result.** A row identifies a result; it does
not carry its hypotheses. The *Standing* column records what a later note did to
a result (corrected, restricted, retracted), which the note itself cannot say.

`PYTHONPATH=src python3 -m ozlib.check_index analysis` checks that every labelled
result and open item has a row here and that every link resolves. Words are
defined in the [glossary](../GLOSSARY.md).

## Prefix registry

| Prefix | Step | Note |
|---|---|---|
| MC | 1 | [`mass_centre.md`](mass_centre.md) |
| TV | 2 | [`ternary_mass_centre.md`](ternary_mass_centre.md) |
| MF | 3 | [`metric_free_body.md`](metric_free_body.md) |
| CS | 4 | [`clock_centre.md`](clock_centre.md) |
| OI | 5 | [`observer_idempotents.md`](observer_idempotents.md) |
| GB | 6 | [`grammar_of_a_body.md`](grammar_of_a_body.md) |
| HH | 7 | [`heat_and_helicity.md`](heat_and_helicity.md) |
| MD | 8 | [`mass_centre_dynamics.md`](mass_centre_dynamics.md) |
| CB | 9 | [`composite_boosts.md`](composite_boosts.md) |

## Results by note

### Step 1: [`mass_centre.md`](mass_centre.md)

| ID | § | Says | Standing |
|---|---|---|---|
| [Def MC0](mass_centre.md#2-dictionary) | 2 | Dictionary from Oziewicz's symbols (`det g = -c^2`, clock, `gamma`, binary velocity, `E_iG`) to standard covariant relativity | — |
| [Prop MC1](mass_centre.md#3-the-binary-velocity) | 3 | `v_XY = Y/gamma - X` is the velocity of `Y` in the rest space of `X`; (1.7.15)-(1.7.23) hold; the boost `X -> Y` carries `v_XY` to `-v_YX` | Part 3 is Theorem 8.1 (i) of Oziewicz's 2004 draft ([`velocity_draft.md`](../supplement/velocity_draft.md)) |
| [Prop MC2](mass_centre.md#3-the-binary-velocity) | 3 | The velocity groupoid is the pair groupoid of the bodies; associativity is automatic; the metric postulates fix the Lorentz group | — |
| [Thm MC3](mass_centre.md#4-the-mass-centre-is-the-centre-of-momentum-frame) | 4 | Def. 2.1.3 gives `Z` along `sum p_i - G/c^2` and `M` the invariant mass; (2.1.5)-(2.1.7), (2.1.14) hold for null `G` | — |
| [Cor MC4](mass_centre.md#5-the-two-body-total-mass) | 5 | The radicand of (2.1.15) is misprinted (`gamma - 1` for `gamma^2 - 1`) and is zero without radiation | — |
| [Prop MC5](mass_centre.md#6-reduced-momentum-and-reduced-mass) | 6 | Reduced momenta (2.2.4)-(2.2.11) hold without radiation; (2.2.4) as printed is `c^2` times Planck's momentum | Radiation terms open (MC-SP5); reading of `mu_kl` refined by TV2, TV9; with interaction (2.2.10) holds with `sum eps_i` for `E_ZZ`, and `mu_12` is not the dynamical inertia (MD4) |
| [Thm MC6](mass_centre.md#7-the-mass-centre-as-an-idempotent) | 7 | `c = P/M^2` is the unique trace-1 idempotent with `cP = P = Pc`; it is `Z ⊗ clock_Z` | — |
| [Prop MC7](mass_centre.md#8-what-the-mass-centre-leaves-open-position) | 8 | Every observer's centroid moves with `Z`, displaced by `(S x beta)/(Mc)` (Møller); `Z` fixes direction, not position | Checked on 8 cases; general statement is Møller's. §8 and §9 on the worldline corrected by CS3 |

### Step 2: [`ternary_mass_centre.md`](ternary_mass_centre.md)

| ID | § | Says | Standing |
|---|---|---|---|
| [Def TV0](ternary_mass_centre.md#2-notation) | 2 | Notation: `w(P, A, B)`, `gamma_t`, `v(P, A, B)`, velocity space as hyperbolic space | — |
| [Prop TV1](ternary_mass_centre.md#3-two-bodies-the-eagle-lies-in-the-plane) | 3 | For `P` in the plane of `A`, `B`: `w = (P.B)A - (P.A)B`, `P ∧ w = A ∧ B`; one boost for all such `P` | — |
| [Thm TV2](ternary_mass_centre.md#3-two-bodies-the-eagle-lies-in-the-plane) | 3 | `p_ZB = -p_ZA = (m_A m_B / M) w(Z, A, B)`; `v(Z, A, B) = (m_A v_AB - m_B v_BA) / M`: the fraction in (2.2.10) is a ternary velocity | — |
| [Cor TV3](ternary_mass_centre.md#3-two-bodies-the-eagle-lies-in-the-plane) | 3 | A pair has one velocity, a Lorentz link and vector reciprocity in one rest space, with nothing exterior | — |
| [Prop TV4](ternary_mass_centre.md#4-three-or-more-bodies-the-eagle-leaves-the-plane) | 4 | `Z ∧ X_i ∧ X_j = sum_k (m_k / M) X_k ∧ X_i ∧ X_j`: `Z` leaves the plane of every pair; RV3's eagle is the mass centre of masses 4, 3, 12 | — |
| [Prop TV5](ternary_mass_centre.md#5-how-far-the-ternary-falls-below-the-binary) | 5 | `gamma_AB - 1 = cosh^2 r (gamma_t - 1)`; both halves of Theorem 2.5; RV-SP3 answered | — |
| [Prop TV10](ternary_mass_centre.md#5-how-far-the-ternary-falls-below-the-binary) | 5 | The 2004 ternary velocity keeps the binary speed and is reciprocal only in the plane; the boost-link is always reciprocal and slower | — |
| [Thm TV6](ternary_mass_centre.md#6-the-no-go-theorem) | 6 | No Lorentz link depends covariantly on the pair alone, carries `A` to `B` and composes; the Galilei group has one | Proved by hand; not machine-checked |
| [Prop TV7](ternary_mass_centre.md#6-the-no-go-theorem) | 6 | The three ways out on the example: 31.16°, 32.75°, and the based lift, which closes | — |
| [Prop TV8](ternary_mass_centre.md#8-the-algebra-of-observers-sees-the-same-line) | 8 | The Frobenius form has determinant `±(det gamma)^(2n)`; degenerate exactly for linearly dependent bodies; `gamma_t = gamma - alpha` |`det G` gives the rotation angle: OI3 |
| [Prop TV9](ternary_mass_centre.md#9-dynamics-where-two-bodies-work-and-three-do-not) | 9 | `mu_12` is Todorov's `epsilon_w`; `v(Z, A, B)` is the velocity of his effective particle | — |

### Step 3: [`metric_free_body.md`](metric_free_body.md)

| ID | § | Says | Standing |
|---|---|---|---|
| [Def MF0](metric_free_body.md#2-setting) | 2 | A body is a pair `(X, alpha)` with `alpha X = 1`; `Gamma_XY = alpha_X(Y)`, not assumed symmetric; gauge `(fX, alpha/f)` | (1.4.13), (1.6.6) as printed read `clock_X Y = (det g) gamma`: misprint |
| [Prop MF1](metric_free_body.md#3-creation-evaluation-and-the-split) | 3 | The split needs no metric; `im Pi` depends on the process, `ker Pi` on the clock; the clock is a Koszul homotopy; a clock needs `X` nowhere zero; `p` forgets scale and arrow | Pointwise; exact in `n = 3` symbolically and one case in `n = 4` |
| [Prop MF2](metric_free_body.md#4-velocity) | 4 | (1.7.19), (1.7.20), (1.7.22) hold with two `Gamma`s and no metric; direction needs no clock, size does | (1.4.11), line 1, is off by `gamma` |
| [Prop MF3](metric_free_body.md#5-the-mass-centre-and-radiation) | 5 | `(P/M, theta/M)`, `M^2 = theta(P)`, needs no metric or symmetry; radiation is a square-zero pair with no split | Which mean is right below the metric: MF8 |
| [Thm MF4](metric_free_body.md#6-reciprocity-of-clocks-is-the-metric) | 6 | Spanning bodies with symmetric `Gamma` give exactly one symmetric `b` with `alpha_i = b(X_i, .)` | Proved by hand; instance checked. Corrects `bodies_first.md` §2 |
| [Cor MF5](metric_free_body.md#6-reciprocity-of-clocks-is-the-metric) | 6 | Clocks can be made reciprocal for up to `n(n+1)/2` bodies; a gauge symmetrises exactly when cycle ratios are 1 | Proved by hand; instances checked |
| [Prop MF6](metric_free_body.md#6-reciprocity-of-clocks-is-the-metric) | 6 | `Gamma >= 1` near every body gives one positive direction, `Gamma <= 1` a definite form, `Gamma = 1` gives `b = alpha ⊗ alpha` | Proved by hand; needs bodies to fill a neighbourhood |
| [Prop MF7](metric_free_body.md#7-the-surface-of-unit-processes) | 7 | The tangent plane of the unit surface `L = 1` is the clock with no first-order effect; reciprocity holds exactly for a central quadric; `kappa` decides whether `c` is finite | Proved by hand; parts checked on `L^4 = t^4 - x^4`. Refines RV-SP1 |
| [Prop MF8](metric_free_body.md#7-the-surface-of-unit-processes) | 7 | If sums of vectors and of clocks are both a body, `L^2` is quadratic; otherwise the two mass centres differ | Proved by hand; the example is exact and numerical |
| [Prop MF9](metric_free_body.md#8-position-space) | 8 | (3.1.18) names the factor algebra of the instant; the basic algebra is the position space, with no clock and no integrability | Corrects `bodies_first.md` §2 |
| [Prop MF10](metric_free_body.md#9-the-clock-is-a-connection) | 9 | `Pi d alpha` is curvature; `L_X alpha` is the one-body acceleration; relative acceleration leaves the rest space; the holonomy is Sagnac | — |
| [Prop MF11](metric_free_body.md#10-time) | 10 | Time scalars exist only where `alpha ∧ d alpha = 0`; on a rotating body the reciprocal clock and a time function exclude each other | — |

### Step 4: [`clock_centre.md`](clock_centre.md)

| ID | § | Says | Standing |
|---|---|---|---|
| [Def CS0](clock_centre.md#2-a-body-needs-a-place) | 2 | A closed system has `P` and a bivector `L`; a clock is a covector with `zeta(P) != 0`; a body needs a place | — |
| [Thm CS1](clock_centre.md#3-each-clock-has-its-own-centre) | 3 | The centre of a clock is `(tau P - ev_zeta L)/zeta(P)`: Pryce (2.8) with `n` read as a clock; a supplementary condition is a choice of clock | Known result, read without a metric |
| [Prop CS2](clock_centre.md#3-each-clock-has-its-own-centre) | 3 | The spin is `P ∧ L`; two centres differ by it; all clocks agree exactly when it vanishes | — |
| [Prop CS3](clock_centre.md#4-what-pryce-and-møller-said) | 4 | The clock `b(P, .)` gives Pryce (d) and Møller's centre of gravity, a covariant worldline | Corrects `mass_centre.md` §§8, 9; answers MC-SP1 |
| [Prop CS4](clock_centre.md#4-what-pryce-and-møller-said) | 4 | One clock: centres add over subsystems; own clocks: they do not | Part 2 on one example |
| [Prop CS5](clock_centre.md#5-spin-in-dp) | 5 | `S_ij = -(1/2) ∫ r^2 (d pi)_ij`; on a rotor the `rho d alpha` term alone gives `-I Omega` | — |
| [Prop CS6](clock_centre.md#6-where-vorticity-does-give-the-spin) | 6 | For axisymmetric dust the clock's circulation is `u_phi`, so `S = (c^2/4 pi) ∫ Delta tau dm`; Møller's radius on a ring is `c Delta tau/(4 pi gamma)` | Dust only |

### Step 5: [`observer_idempotents.md`](observer_idempotents.md)

| ID | § | Says | Standing |
|---|---|---|---|
| [Def OI0](observer_idempotents.md#2-setting) | 2 | Bodies in `A = Cl(V, -g) = M2(H)`: `X^2 = 1`, `X.Y = gamma_XY`, idempotent `e_X = (1 + X)/2`, boost rotor `L_YX` | `Cl(V, g)` does not work (OI5) |
| [Lem OI1](observer_idempotents.md#3-one-body) | 3 | `e_X Y e_X = gamma_XY e_X`; the corner `e_X A e_X` is the quaternions of the rest space; `e_X` is primitive | — |
| [Prop OI2](observer_idempotents.md#4-two-bodies) | 4 | `e_Y e_X = (1/2)(1 + YX) e_X = (1/2)(X + Y) e_X = cosh(r/2) L_YX e_X`; the boost intertwines `e_X` and `e_Y` | Analogue of (9) of Oziewicz 2007 |
| [Thm OI3](observer_idempotents.md#5-three-bodies-the-loop-is-the-wigner-rotation) | 5 | `e_X e_Z e_Y e_X = (1/8)(1+XZ)(1+ZY)(1+YX) e_X = prod cosh(r/2) H e_X`, `H` the Wigner rotation; `tan(theta/2) = sqrt(det G)/(1 + sum gamma)` = Aravind's (2); TV7's angle exactly; polygons: path-ordered product | `Lambda` and the angle formula are Urbantke's (1990; Chruściel-Urbantke 2025; Macfarlane); angle = area is Aravind's (1997); the idempotent form, for triangles and polygons, not found |
| [Prop OI4](observer_idempotents.md#6-the-orientation-groupoid-in-the-algebra) | 6 | Corners `e_Y A e_X` are 4-dimensional; their unit elements form the gauge groupoid with isotropy `Spin(3)`; the boost section fails to compose by `H` | Answers TV-SP1 in part |
| [Prop OI5](observer_idempotents.md#7-what-the-algebra-of-mc6-cannot-see) | 7 | Rank-one projectors have 1-dimensional corners, as postulate (8) of 2007 demands, and real loops: only the pair groupoid; `Cl(V, g)` has no `e_X` | — |
| [Prop OI6](observer_idempotents.md#4-two-bodies) | 4 | On vectors `L_YX = id + Xbar + Xbar^2/(1 + gamma)`, `Xbar = X ∧ Y`, `Xbar^3 = (gamma^2 - 1) Xbar` (Observation 4.1, (41) of Cisło-Oziewicz-Page); `k_i = m_i Xbar_{Z X_i}(Z)` | Lean (`BoostPolynomial.lean`); added 7 Dec 2026 |

### Step 6: [`grammar_of_a_body.md`](grammar_of_a_body.md)

| ID | § | Says | Standing |
|---|---|---|---|
| [Def GB0](grammar_of_a_body.md#1-the-method-grammar-is-invariance) | 1 | A body `(X, alpha)`, `alpha X = 1`; on forms `D = cr_alpha ev_X`, `M = ev_X cr_alpha`, `U = ev_X + cr_alpha`, `e = (1 + U)/2`; momentum form `p = E alpha` | Operators from *Magnetismo* (MG1) |
| [Thm GB1](grammar_of_a_body.md#1-the-method-grammar-is-invariance) | 1 | The observer operators are natural: they commute with pull-back by local diffeomorphisms | Method: Palais 1959, Navarro-Sancho; easy |
| [Prop GB2](grammar_of_a_body.md#2-one-body-has-three-observers) | 2 | Three observers: `D` (derivation), `M` (algebra map), `e`; `D + M = 1 = U^2`, `UDU = M`, `eDe = eMe = e/2`; with `h = -g` and `alpha = h(X)`, `e` is step 5's `e_X` | — |
| [Prop GB3](grammar_of_a_body.md#3-the-third-observer-needs-no-metric) | 3 | Metric-free: `e_X U_Y e_X = s_XY e_X`; triangle `Lambda` as OI3; `(Lambda - <Lambda>_0)^2 = -4 det S`: rotation if `det S > 0`, boost if `< 0`, both occur | Answers OI-SP1 |
| [Prop GB4](grammar_of_a_body.md#4-the-pfaff-sequence-of-one-body) | 4 | `d alpha = alpha ^ a + Omega`; `alpha ^ d alpha = alpha ^ Omega`; `d alpha ^ d alpha = 2 alpha ^ a ^ Omega`; Frobenius survives rescaling, class 4 does not; `p ^ dp = E^2 alpha ^ d alpha` | Kiehn's Pfaff classes for a clock |
| [Prop GB5](grammar_of_a_body.md#5-kiehns-first-law-for-a-body) | 5 | Kiehn's first law for a body: `Q = W = a`; for `(P, p)`, `Q = W + d(E^2)`; reversibility `a ^ da = 0` not implied | A dictionary, not a law |
| [Prop GB6](grammar_of_a_body.md#6-grade-three-is-where-observer-independence-fails) | 6 | `L ^ L = 2 C ^ P ^ L` for every clock; `T = X ^ Y ^ Z` has `T^2 = -det G`; two triangle rotors commute iff `X ^ Y ^ Z ^ W = 0`; grade-3 table | The remark on CS6 refined by HH5; the one-body row has its own invariant, the helicity (HH4) |

### Step 7: [`heat_and_helicity.md`](heat_and_helicity.md)

| ID | § | Says | Standing |
|---|---|---|---|
| [Lem HH1](heat_and_helicity.md#1-the-flow-box) | 1 | Flow box: `X = d_t`, `alpha = dt + A(t, x)`, `a = dA/dt`, `Omega = d_x A - A ^ dA/dt` | — |
| [Prop HH2](heat_and_helicity.md#2-kiehns-irreversibility-of-one-body) | 2 | Vorticity identity `da = alpha ^ L_X a + L_X Omega`; `M da = L_X Omega` | — |
| [Prop HH3](heat_and_helicity.md#2-kiehns-irreversibility-of-one-body) | 2 | `a ^ da = -alpha ^ a ^ L_X a + a ^ L_X Omega`: the acceleration turns, or the rotation changes about it; rigid rotation reversible, turning Fermi frame not | Answers GB-SP4; Tolman and Thomas readings not checked |
| [Prop HH4](heat_and_helicity.md#3-helicity-is-not-spin) | 3 | For dust `int p ^ dp` is a conserved scalar (helicity), independent of `P ^ L` | Answers GB-SP1 (no) |
| [Prop HH5](heat_and_helicity.md#4-what-grade-3-says-the-axis-and-the-ring) | 4 | Axisymmetric: `alpha ^ d alpha = u_t^2 dt ^ dphi ^ d ell`; with the axis, no rotation; on a ring, constant `ell` gives spin with `alpha ^ d alpha = 0` | Refines GB6 on CS6 |
| [Prop HH6](heat_and_helicity.md#4-what-grade-3-says-the-axis-and-the-ring) | 4 | Fluid ring with closed `p`: `S = N (1/2 pi) oint p`; Bohr-Sommerfeld gives the quantized vortex | Algebra only |
| [Prop HH7](heat_and_helicity.md#5-the-algebra-of-evaluation-creation-and-d) | 5 | Pointwise `ev`, `cr` generate `Cl(W)`, rank `2^(rank W)` for a free summand `W`; infinite with `d`; `D = i_Phi`, `Phi = X ⊗ alpha` a connection with curvature `-Omega ⊗ X` | Answers GB-SP3 in part; `Phi` is Oziewicz's observer (MC6, 2007, *Magnetismo*) |
| [Prop HH8](heat_and_helicity.md#7-gb-sp5-restated-and-a-route) | 7 | Granted finite order and polynomiality (KMS 23.4, 24.1): natural functions, vector fields, 1-forms and 2-forms of a body are words; so is `i_X` of a natural 3-form | Rests on steps 1, 2 of §7 (outline); Part K checks up to four time derivatives |
| [Thm HH9](heat_and_helicity.md#7-gb-sp5-restated-and-a-route) | 7 | Granted finite order and polynomiality: the natural forms of a body are the exterior polynomials in `alpha`, `L_X^n a`, `L_X^n Omega`, i.e. the words | Rests on steps 1, 2 of §7 (outline); Parts K, L check weights 2, 3 |
| [Conj HH10](heat_and_helicity.md#7-gb-sp5-restated-and-a-route) | 7 | Every natural vector-valued form of a body is `X ⊗ beta + gamma ^ I`; first cases the observer `Phi = X ⊗ alpha`, `I - Phi`, curvature `-Omega ⊗ X` | Conjecture; holds for vector fields and (1,1) tensors (Part M) |

### Step 8: [`mass_centre_dynamics.md`](mass_centre_dynamics.md)

| ID | § | Says | Standing |
|---|---|---|---|
| [Def MD0](mass_centre_dynamics.md#2-the-bodies-and-their-mass-centre) | 2 | Bodies `p_i = m_i X_i` with interaction energy `V`: `(M c^2 - V) Z = sum m_i c^2 X_i`, `M = M_0 + V/c^2` | — |
| [Prop MD1](mass_centre_dynamics.md#3-the-equation-of-motion-in-the-clock-of-the-mass-centre) | 3 | `theta = sum k_i . dr_i - M c^2 dtau` in the clock of `Z`: Hamilton's equations, split velocities, `d theta` closed for any `V`; common translation in the kernel | Classical Bakamjian-Thomas (point form); avoids SO4 |
| [Prop MD2](mass_centre_dynamics.md#4-oziewiczs-balance-at-every-instant) | 4 | (2.1.4) holds at every instant with `G = -V Z`, `E_ZG = -V`; (2.1.5) as printed; (2.1.6) lacks `(E_G/c^2)^2`; the zero of `V` is physical | Lean (`bc3620f`) |
| [Prop MD3](mass_centre_dynamics.md#5-forces) | 5 | `D g(p,p) = 2 g(p, Dp)`; third law in the rest space of `Z`; `sum f_i = -(dV/dtau) Z/c^2` | Lean (`bc3620f`) |
| [Prop MD4](mass_centre_dynamics.md#6-two-bodies-with-a-harmonic-interaction) | 6 | Harmonic binary: `omega^2 = kappa/mu_dyn`; `mu_12` of (2.2.9) is not `mu_dyn`; (2.2.10) with `sum eps_i` for `E_ZZ`; precession `2 pi lambda mu^2 omega ell` per period | Item 5: averaging, numerical support only |
| [Prop MD5](mass_centre_dynamics.md#7-where-is-the-interaction-energy) | 7 | The bodies' energy centroid drifts; conservation places the interaction energy only up to `C/V`; energy-weighted places make velocity and momentum non-parallel | — |


### Step 9: [`composite_boosts.md`](composite_boosts.md)

| ID | § | Says | Standing |
|---|---|---|---|
| [Def CB0](composite_boosts.md#2-setting) | 2 | Boost as OI6's polynomial; space inversion `P_u v = -v + 2 g(u,v) u / g(u,u)`; `m = X + Y`, `m' = Y + Z`, `C = L_ZY L_YX`, `S = 1 + sum gamma` | — |
| [Prop CB1](composite_boosts.md#3-one-boost-is-two-space-inversions) | 3 | `L_YX = P_Y P_m = P_m P_X`; `P_m` exchanges `X` and `Y` | Lean; vector form of Urbantke's two reflections (OI2) |
| [Thm CB2](composite_boosts.md#4-two-boosts-make-a-boost) | 4 | `L_ZY L_YX = P_m' P_m`: a pure boost in `span(m, m')`, rapidity twice the distance of the centres; `C = L_{Cm,m} = L_{m'm}^2` | Lean (factorization); classical as half-turns |
| [Prop CB3](composite_boosts.md#5-the-invariants-of-the-composite) | 5 | `cosh a = S^2/(2(1+g_XY)(1+g_YZ)) - 1`; charpoly `(x-1)^2(x^2 - 2x cosh a + 1)`; generator `∝ X∧Y + Y∧Z + X∧Z`; `cosh(a/2) = cosh(r_XZ/2) cos(theta/2)`, `a <= r_XZ` | SymPy exact; numerical |
| [Prop CB4](composite_boosts.md#6-what-an-observer-sees) | 6 | `C = L_{CW,U} L_{UW}`, `U = P_m W`; `cosh(a/2) = cosh(r_W/2) cos(theta_W/2)`; `cosh r_W = cosh a + abs(w_perp)^2 (cosh a - 1)`; `theta_W` from 0 on the axis towards `pi` | SymPy exact; numerical |
| [Prop CB5](composite_boosts.md#7-in-the-spacetime-algebra) | 7 | `(1 + ZY)(1 + YX) = (Y + Z)(X + Y)` when `Y^2 = 1`; the rotor of `C` is a product of two vectors with scalar part `S` | Lean (`rotor_product`) |
| [Prop CB6](composite_boosts.md#8-three-boosts-and-more) | 8 | Three boosts: rotor `(X3+X4) X3 (X2+X3)(X1+X2)`, scalar part `S4`, grade 4 `X4^X3^X2^X1`; a screw iff the bodies are independent, `cosh(a/2)cos(b/2) = abs(S4)/sqrt(8P)`, `sinh(a/2)sin(b/2) = sqrt(-det G4)/sqrt(8P)`; every observer sees at least `b`; four boosts: the midpoints; two arbitrary boosts: the same with `B2^A2^B1^A1` | Lean (rotor identities); SymPy exact; observer inequalities numerical |
| [Prop CB7](composite_boosts.md#9-unequal-masses) | 9 | Unequal masses: no Lorentz map exchanges `p_X`, `p_Y`; `P_Z k_X = k_Y`, `P_Z p_X = p_Y + (eps_X - eps_Y) Z`; `L_YX = L_YZ L_ZX = P_(Y+Z) P_(Z+X)`; `m_X sinh r_XZ = m_Y sinh r_ZY` | SymPy exact |

## Open items

| ID | Says | Status |
|---|---|---|
| [MC-SP1](mass_centre.md#10-open-items) | Which integral curve of `Z` is the mass centre? | answered by CS3: the centre of the clock of `Z` |
| [MC-SP2](mass_centre.md#10-open-items) | No law is given for the radiation `G`; the non-null interaction field is unchecked | answered in part by MD2: read at every instant, `G = -V Z` (time-like); radiation open as MD-SP5 |
| [MC-SP3](mass_centre.md#10-open-items) | Relate spin in `dP` (Oziewicz 2018-2019) to the spin that sets Møller's disk | answered in part by CS5, CS6; continued as MF-SP1 |
| [MC-SP4](mass_centre.md#10-open-items) | Dynamics from binary accelerations relative to the mass centre | open |
| [MC-SP5](mass_centre.md#10-open-items) | Radiation terms of (2.2.8) and Clarification 2.2.3 | open |
| [MC-SP6](mass_centre.md#10-open-items) | Public link for the long version | answered: 2015 version on Academia.edu (§1) |
| [TV-SP1](ternary_mass_centre.md#11-open-items) | The groupoid that keeps orientation; `[[a,b],[b,c]]` in the algebra; spin | answered in part by OI4, OI5: it is the corners of the observer idempotents in `Cl(V, -g)`, not in the algebra of MC6; `[[a,b],[b,c]]` and spin open |
| [TV-SP2](ternary_mass_centre.md#11-open-items) | Sign of `alpha` on the 2005 slides; Theorem 10.5 of `velocity.pdf` | answered: the sign of `alpha` in the theorem of slide 8 and in slide 9 is wrong (§8); it is Theorem 11.5 |
| [TV-SP3](ternary_mass_centre.md#11-open-items) | Is the failure of cluster separability a rotation between `Z` of the pair and `Z` of the system? | open |
| [TV-SP4](ternary_mass_centre.md#11-open-items) | A three-body counterpart of TV2 for (2.2.11) | open |
| [TV-SP5](ternary_mass_centre.md#11-open-items) | The search of the correspondence was not exhaustive | open |
| [MF-SP1](metric_free_body.md#12-open-items) | Step 4: the vorticity of MF10 and Møller's spin, with mass as a density | answered in part by CS5, CS6 |
| [MF-SP2](metric_free_body.md#12-open-items) | Measuring `Gamma` without presupposing a synchronisation | open |
| [MF-SP3](metric_free_body.md#12-open-items) | Linear non-symmetric clocks; the meaning of the cycle ratio | open |
| [MF-SP4](metric_free_body.md#12-open-items) | Position space when `F^X` is trivial | open |
| [MF-SP5](metric_free_body.md#12-open-items) | Keres read only in part; the Kiev chapters of 1972 and 1973 are not located | open |
| [MF-SP6](metric_free_body.md#12-open-items) | Which text was emailed on 13 April 2017: two compiled texts print that revision date | answered: a third, 44 pages, compiled 12 April 2017, in the 2015 layout |
| [CS-SP1](clock_centre.md#8-open-items) | CS6 beyond dust and beyond stationary flows | open |
| [CS-SP2](clock_centre.md#8-open-items) | The disk on a non-quadric surface | open |
| [CS-SP3](clock_centre.md#8-open-items) | Møller's (29) from `Gamma >= 1` | open |
| [CS-SP4](clock_centre.md#8-open-items) | Pryce's brackets and `P ∧ L` | open |
| [CS-SP5](clock_centre.md#8-open-items) | Keres's vortex fields and the circulation of CS6 | open |
| [OI-SP1](observer_idempotents.md#9-open-items) | An observer idempotent for a metric-free body `(X, alpha)` in `Cl(V + V*)` | answered by GB3: `e = (1 + ev_X + cr_alpha)/2`; the loop is a rotation or a boost by the sign of `det S` |
| [OI-SP2](observer_idempotents.md#9-open-items) | What plays `e_X` in `Cl(V, g)` or the algebra of physical space | partly answered (§6.3): in the even algebra the observer enters through the conjugation `X rev(K) X`; `Cl(V, g)` open |
| [OI-SP3](observer_idempotents.md#9-open-items) | A map from the corners to Oziewicz's arrows that respects (21) | open |
| [OI-SP4](observer_idempotents.md#9-open-items) | Cluster separability (TV-SP3) as a holonomy of corners with the mass centre | open |
| [OI-SP5](observer_idempotents.md#9-open-items) | The literature search was short; Aravind 1997, Baylis-Sobczyk 2004, Urbantke 1990, Chruściel-Urbantke 2025 read: the rotor product is Urbantke's, the idempotent form not found; Jordan 1988 and the wider APS literature not read | open |
| [GB-SP1](grammar_of_a_body.md#8-open-items) | Is `P ^ L` an integral of `P ^ dP` for dust in general (beyond CS6)? | answered by HH4, HH5: no; `int p ^ dp` is the helicity, independent of spin |
| [GB-SP2](grammar_of_a_body.md#8-open-items) | Do "all loops are rotations" (`det S > 0`) and reciprocity of clocks (MF4-MF7) coincide? | open |
| [GB-SP3](grammar_of_a_body.md#8-open-items) | Which words of the algebra of `ev`, `cr` of several bodies (with `d`) are new; finitely many monomials? | answered in part by HH7: finite pointwise (`Cl(W)`), infinite with `d`; two-body words continued as HH-SP3 |
| [GB-SP4](grammar_of_a_body.md#8-open-items) | The meaning of Kiehn's irreversibility `a ^ da != 0` for one body | answered by HH3: turning acceleration or rotation changing about it; not `Omega` itself |
| [GB-SP5](grammar_of_a_body.md#8-open-items) | Are the natural operations on `(X, alpha)` generated by `d`, `^`, `i_X`, `L_X`, `alpha`? | restated as HH-SP4 (smooth operations; `L_X` redundant); answered for forms by HH9 |
| [HH-SP1](heat_and_helicity.md#9-open-items) | Thomas rotation over a velocity loop as an integral of `a ^ L_X a` | open |
| [HH-SP2](heat_and_helicity.md#9-open-items) | Kiehn's topological spin `A ^ G` for a body: which 2-form `G` gives `P ^ L`? | open |
| [HH-SP3](heat_and_helicity.md#9-open-items) | Two-body words: of the bilinear Frölicher-Nijenhuis operators (KMS 30.4) only `[X ⊗ alpha, Y ⊗ beta]` and `d(Gamma_XY Gamma_YX) ^ I` survive; what the bracket contains, and operations not of this form | open; narrowed by §6 |
| [HH-SP4](heat_and_helicity.md#9-open-items) | Prove or refute Conjecture HH10 on natural vector-valued forms; check KMS 23.4 for bodies line by line | open; forms, functions, vector fields answered by HH8, HH9 |
| [HH-SP5](heat_and_helicity.md#9-open-items) | The meaning of `a = f dPhi` with `f != 1` beyond Killing flows | open |
| [HH-SP6](heat_and_helicity.md#9-open-items) | Is the Bianchi identity `[Phi, R] = 0` of `Phi = X ⊗ alpha` (KMS 8.14) equivalent to HH2? | open |
| [HH-SP7](heat_and_helicity.md#9-open-items) | An algebraic proof of HH9 (automorphisms of `F` commuting with `X`; jets as `F/m^(k+1)`) | open |
| [MD-SP1](mass_centre_dynamics.md#10-open-items) | Which picture of MD5 a real third body requires; a condition fixing `C` | open |
| [MD-SP2](mass_centre_dynamics.md#10-open-items) | Three or more bodies: cluster separability fails; is it TV-SP3? | open |
| [MD-SP3](mass_centre_dynamics.md#10-open-items) | Quantization with `M` as operator and the clock of `Z` as time; relation to Horwitz-Piron | open |
| [MD-SP4](mass_centre_dynamics.md#10-open-items) | MD1 without a metric, with MF7's unit surface and SO5's Legendre map | open |
| [MD-SP5](mass_centre_dynamics.md#10-open-items) | Radiation: a law taking `V` to null `G`, and the decrease of `M` | open |
| [CB-SP1](composite_boosts.md#12-open-items) | Three boosts: when a pure boost, and the invariant angle | answered by CB6: pure iff the four bodies are dependent; screw invariants from `S4`, `det G4`, `P` |
| [CB-SP2](composite_boosts.md#12-open-items) | Unequal masses: a factorization through the mass centre of MC3 | answered by CB7: factors through the centre; masses do not enter the boosts; nothing new for step 8 |
| [CB-SP3](composite_boosts.md#12-open-items) | Literature | answered in part: van Wyk 1999 read in full (CB2 (1) for boosts out of one observer; one family of three); Tuynman 2013, O'Donnell-Visser 2011 via summary; van Wyk 1984/1991, Ben-Menahem 1985, Baylis-Jones 1988 paywalled; Ungar not read |
| [CB-SP4](composite_boosts.md#12-open-items) | Five or more boosts: a criterion in the bodies for no rotation of its own | open |
