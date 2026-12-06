# Dynamics in the clock of the mass centre: interaction as the mass of a third body

> Step 1 found that Oziewicz's mass centre $`Z`$ comes with a balance law but no force law (MC-SP2), and Souriau showed that bodies which each keep their own time cannot interact through a closed Lagrange form (SO4). This note takes Oziewicz's remark that two bodies always define a third, the mass centre, and lets the clock of $`Z`$ be the one time that all bodies share. **Definition MD0**: with an interaction energy $`V`$ of the bodies' relative positions and momenta, $`(Mc^2 - V)\, Z = \sum_i m_i c^2 X_i`$, so $`Z`$ is the 4-velocity of the bodies' total momentum and $`M = M_0 + V/c^2`$, where $`M_0`$ is their invariant mass. **Proposition MD1**: on the evolution space of the time $`\tau`$ of $`Z`$, the positions $`r_i`$ and the reduced momenta $`k_i`$ ($`\sum_i k_i = 0`$) in its rest space, the Cartan form $`\theta = \sum_i k_i \cdot dr_i - Mc^2\, d\tau`$ gives Hamilton's equations, and $`dr_i/d\tau = c^2 k_i/\varepsilon_i`$ is Oziewicz's split velocity of body $`i`$ relative to $`Z`$; $`d\theta`$ is closed for every $`V`$, so the obstruction of SO4 does not arise; and $`\theta`$ depends on relative positions only, so the common translation of the bodies lies in the kernel of $`d\theta`$ and the dynamics leaves the place of the centre open. This is the classical form of the Bakamjian–Thomas construction in the point form, $`P = MZ`$. **Proposition MD2**: Oziewicz's balance (2.1.4) then holds at every instant, with $`G = -VZ`$, which is time-like, not null; (2.1.5) holds as printed, (2.1.6) lacks the term $`(E_G/c^2)^2`$, and the zero of $`V`$ is physical: it is the rest energy of the third body. **Proposition MD3**: a body keeps its mass exactly when $`g(p_i, f_i) = 0`$ for its force $`f_i = dp_i/d\tau`$; translation invariance of $`V`$ gives Newton's third law in the rest space of $`Z`$, and the time parts of the forces sum to $`-(dV/d\tau)\, Z/c^2`$. **Proposition MD4**: for two bodies with $`V = \kappa r^2/2`$, circular orbits have $`\omega^2 = \kappa/\mu_{\mathrm{dyn}}`$ with $`\mu_{\mathrm{dyn}} = \varepsilon_1 \varepsilon_2/(c^2(\varepsilon_1 + \varepsilon_2))`$; Oziewicz's $`\gamma`$-dependent reduced mass (2.2.9) is not this inertia (for equal masses it is $`(1 + 2\beta^2)/(1 + \beta^2)`$ times it, $`\beta = |k|/mc`$), and his (2.2.10) holds with $`\sum_i \varepsilon_i`$ in place of $`E_{ZZ}`$; the orbits are ellipses that precess by $`2\pi \lambda \mu^2 \omega \ell`$ per period to first order, $`\lambda = (m_1^{-3} + m_2^{-3})/8c^2`$, which a numerical integration confirms. **Proposition MD5**: the bodies' own energy centroid moves; conservation then places the interaction energy only up to a constant vector; and placing the bodies by energy instead makes a body's velocity differ in direction from its momentum, the pair $`(u, P)`$ that Oziewicz started from. Checked exactly with SymPy; MD2 and MD3 proved in Lean; the orbits are numerical. No new prediction: this is standard relativistic Hamiltonian dynamics written in Oziewicz's terms.

*Ladder abstract — see the [full list](README.md#the-ladder).*

**Status.** Analysis note, step 8 of the ladder. Theorem prefix **MD**. Companion scripts:
[`src/verify_mass_centre_dynamics.py`](../src/verify_mass_centre_dynamics.py) (exact, Parts A to E;
§9) and [`src/mass_centre_orbit.py`](../src/mass_centre_orbit.py) (numerical); Lean proofs in
[`lean/Oziewicz/MassCentreDynamics.lean`](../lean/Oziewicz/MassCentreDynamics.lean). Prompted by
Bill Page, 5 December 2026: continue the ladder with interaction defined through the clock of the
mass centre, read at every instant, and take seriously Oziewicz's view that the mass centre is a
physically real third body. Derivation and checks were drafted with Claude (Anthropic) and are
subject to review; no separate reader has checked them. Every claim about what a paper says is a
reading of the cited page.
[PDF](https://github.com/billpage/oziewicz/releases/latest/download/mass_centre_dynamics.pdf)

---

## 0. What this note asks, inherits and retracts

**Question.** Oziewicz, as Bill Page recalls him: "There is no such thing as a two-body problem!
If we suppose two bodies, these two bodies always define a third body called the centre of
mass." He wanted that third body to be physically real, and thought this mattered for how
interactions should be treated. If every body has its own clock, which time does an equation of
motion use? Here: the clock of the mass centre. What dynamics does that give, and what does it
say about Oziewicz's balance law and his reduced mass?

**Inherits.** From step 1: MC0 (the dictionary: $`(gX)X = \det g = -c^2`$, $`E_{XY}`$,
$`\gamma_{XY}`$, the binary velocity), MC3 (that $`Z`$ is the centre-of-momentum frame), MC5 (the
reduced momenta) and the open item MC-SP2. From step 4: CS1 and CS3 (a centre worldline needs a
clock and the angular momentum $`L`$). From the supplements: CM (the equation $`\iota_X d\theta = 0`$ with
$`\alpha(X) = 1`$; `motion_iff`), SO4 (on an asynchronous evolution space $`d\sigma = 0`$
forbids interaction), SO5 (the scalar product is a Legendre map), DS9 (conservation from
symmetries), and the open items LA-SP6, LA-SP10 and SO-SP2.

**Retracts or corrects.** Nothing is retracted.

| Earlier statement | What happens to it |
|---|---|
| `mass_centre.md` MC-SP2: "the paper gives no law for [$`G`$], so Def. 2.1.3 is kinematics" | Answered in part (MD2): read at every instant, $`G = -VZ`$ and the balance holds along a dynamics |
| `mass_centre.md` §6: the $`\gamma`$ in $`\mu_{kl}`$ "is a definition chosen to make (2.2.10) hold; it is not a dynamical result" | Confirmed and sharpened (MD4): with a dynamics, the inertia of the relative motion is $`\mu_{\mathrm{dyn}}`$, not $`\mu_{12}`$ |
| `souriau.md` SO-SP2: must the interaction go through a field or one shared clock? | Answered for the shared clock of $`Z`$ (MD1); the field route is not taken here |
| `lie_acceleration.md` LA-SP6: a force law | Given for direct interaction (MD1, MD3) |
| `lie_acceleration.md` LA-SP10: $`N`$ derivations of one algebra, or one derivation of a larger one? | Answered in part (MD1): both; the $`N`$ processes are joined into one motion on the evolution space by the clock of $`Z`$ |

Sentences in earlier notes were not rewritten; the places are marked here.

---

## 1. Sources

- Oziewicz, *Many-body mass-centre*, 62-page version (step 1, §1): Definition 2.1.3 and the
  balance (2.1.4), Lemma 2.1.5 with (2.1.5) and (2.1.6), the reduced momentum (2.2.4), the reduced
  mass (2.2.9) and the two-body formula (2.2.10). In the 44-page text emailed on 13 April 2017
  these are (8.3), (8.4), (8.5), (9.4), (9.9) and (9.10) (MF-SP6). In both, the bodies $`X_i`$ on
  the right of (2.1.4) are "a free decoupled many-body system" and $`G`$ is radiation: the law
  balances a state before binding against a state after it. Reading it at every instant, with
  $`X_i`$ the bound bodies, is this note's reinterpretation, adopted with Bill Page on 5 December
  2026.
- Oziewicz's remark on the two-body problem is quoted from Bill Page's memory of conversations
  with him; no written source has been found.
- Bakamjian and Thomas (1953) put the interaction into the mass operator and leave the other
  Poincaré generators free; Keister (1994) and Reichelt, Schweiger and Klink (2017) describe the
  construction, the second in the point form, where the four-momentum factors as mass times a free
  four-velocity. The 1953 paper was not read; the two accounts were read through a search summary
  only.

---

## 2. The bodies and their mass centre

Units and conventions are those of step 1 (MC0): $`g`$ has $`\det g = -c^2`$ in the rest frame
of $`Z`$, a body is a vector field $`X`$ with $`(gX)X = \det g`$, $`\gamma_{XY} = (gX)Y/\det g`$
and $`E_{XY} = \gamma_{XY} E_{YY}`$. In the rest frame of $`Z`$, with coordinates $`(t, x)`$ and
$`g = \mathrm{diag}(-c^2, 1, 1, 1)`$, a body is $`X = \gamma\,(1, u)`$.

**Definition MD0 (a system of bodies with an interaction).** A system is a finite set of bodies
$`X_i`$ with masses $`m_i > 0`$ and momenta $`p_i = m_i X_i`$, together with an interaction
energy $`V`$, a function of the bodies' positions and reduced momenta in the rest space of the
mass centre that is unchanged by a common translation of the bodies. Its mass centre $`Z`$, with
$`(gZ)Z = \det g`$, and its mass $`M`$ are defined by

```math
(Mc^2 - V)\, Z = \sum_i m_i c^2 X_i .
```

So $`Z`$ is the 4-velocity of $`\sum_i p_i`$, as in MC3, and $`M = M_0 + V/c^2`$, where
$`M_0`$, the norm of $`\sum_i p_i`$, is the invariant mass of the bodies alone. The definition is
not circular: $`Z`$ and $`M_0`$ come from the momenta, and $`V`$ is then evaluated in the rest
space of $`Z`$.

In that rest space body $`i`$ has the reduced momentum $`k_i = m_i \gamma_i u_i`$, the spatial
part of $`p_i`$; Oziewicz's (2.2.4) is $`p_{Zi} = E_{ii}(X_i - \gamma_i Z) = c^2 k_i`$, with the
factor $`c^2`$ of MC5. By the definition of $`Z`$, $`\sum_i k_i = 0`$. Its energy relative to
$`Z`$ is $`\varepsilon_i = E_{Zi} = \gamma_i m_i c^2 = \sqrt{m_i^2 c^4 + c^2 k_i^2}`$. The clock
of $`Z`$ is $`\alpha_Z = gZ/\det g`$, with $`\alpha_Z(Z) = 1`$; in the rest frame
$`\alpha_Z = dt`$, and its time is written $`\tau`$.

---

## 3. The equation of motion in the clock of the mass centre

**Proposition MD1 (the equation of motion).** On the evolution space with coordinates
$`(\tau, r_i, k_i)`$, $`\sum_i k_i = 0`$, let

```math
\theta = \sum_i k_i \cdot dr_i - Mc^2\, d\tau, \qquad
Mc^2 = \sum_i \varepsilon_i(k_i) + V .
```

1. A vector field $`X`$ with $`\iota_X d\theta = 0`$ and $`d\tau(X) = 1`$ is, up to the kernel of
   item 4, Hamilton's equations $`dr_i/d\tau = \partial (Mc^2)/\partial k_i`$,
   $`dk_i/d\tau = -\partial V/\partial r_i`$ (CM, `motion_iff`).
2. $`dr_i/d\tau = c^2 k_i/\varepsilon_i = u_i`$, which is Oziewicz's split velocity
   $`v_{Zi} = X_i/\gamma_i - Z`$ of body $`i`$ relative to $`Z`$ (Part B6).
3. $`Mc^2`$ is constant, so $`P = MZ`$ is constant; $`d\theta`$ is closed for every $`V`$.
4. Because $`\sum_i k_i = 0`$, $`\theta = \sum_{i < N} k_i \cdot d(r_i - r_N) - Mc^2\, d\tau`$
   involves relative positions only. A common translation of all bodies lies in the kernel of
   $`\theta`$ and of $`d\theta`$: the dynamics fixes where the bodies are relative to one another,
   not where they are relative to the centre (§7).

Item 3 is where SO4 is avoided. SO4 found that when each particle keeps its own time, a closed
Lagrange form allows no interaction. Here all bodies share the time of $`Z`$: the evolution
space is synchronous in Souriau's sense, but its time is not that of an observer; it is the
clock of a body that the system itself defines. That is the sense in which the description is
intrinsic. It is also exactly the Bakamjian–Thomas construction, classically: the interaction
enters only the mass, and the four-momentum is the mass times the four-velocity $`Z`$ of the free
bodies, as in the point form of Reichelt, Schweiger and Klink. Nothing in MD1 is new physics.

For LA-SP10 this gives both pictures at once: the bodies remain $`N`$ processes $`X_i`$, and the
system is one motion $`X`$ on an evolution space of dimension $`1 + 2d(N - 1)`$ in $`d`$ space
dimensions, once the common translation is divided out, plus the centre's own place and momentum.
For two bodies in three dimensions that is $`6 + 6 = 12`$ phase-space dimensions, as for two
free particles: the third body adds no degrees of freedom; it regroups them into the centre and
the relative motion.

---

## 4. Oziewicz's balance at every instant

**Proposition MD2 (the balance along the motion).** For the system of MD0, along any motion of
MD1:

1. Oziewicz's (2.1.4), $`G + E_{ZZ} Z = \sum_i E_{ii} X_i`$, holds at every instant with
   $`G = -VZ`$, and $`E_{ZG} = (gZ)G/\det g = -V`$ (Lean `balance_energy`).
2. $`G`$ is time-like when $`V \ne 0`$: $`(gG)G = V^2 \det g`$, so in Oziewicz's notation
   $`E_G = |V|`$.
3. (2.1.5), $`E_{ZZ} = \sum_i E_{Zi} - E_{ZG}`$, holds as printed: $`Mc^2 = \sum_i \varepsilon_i + V`$.
4. (2.1.6) holds only with the term $`(E_G/c^2)^2`$ added, which vanishes for null $`G`$; see
   the display below (Lean `mass_of_bodies`; Parts A and E for two and three bodies).
5. The zero of $`V`$ is physical. Adding a constant $`V_0`$ to $`V`$ leaves the motion unchanged
   and changes $`M`$ by $`V_0/c^2`$.

The corrected (2.1.6), and an equivalent form:

```math
M^2 = \sum_{ij} m_i m_j \gamma_{ij} + \frac{2}{\det g} \sum_i m_i E_{iG} + \left(\frac{E_G}{c^2}\right)^2,
\qquad
\left(M - \frac{V}{c^2}\right)^2 = \sum_{ij} m_i m_j \gamma_{ij} .
```

Item 5 is where Oziewicz's third body shows. In Newtonian mechanics the zero of the potential is a
convention; here it is part of the mass of the system, the rest energy of the mass centre that is
not the rest energy of any body. In Oziewicz's reading (before and after binding, null $`G`$), the
binding energy leaves as radiation; in this reading it stays, as $`V`$, in the mass of $`Z`$. The
two readings agree when $`V`$ is the energy that the radiation would carry off.

---

## 5. Forces

Let $`f_i = dp_i/d\tau`$ be the force on body $`i`$ in the clock of $`Z`$.

**Proposition MD3 (forces in the clock of the mass centre).**

1. For any derivation $`D`$ of a commutative algebra and any symmetric bilinear form $`g`$ with
   $`D`$-constant coefficients, $`D\,(g(p, p)) = 2\, g(p, Dp)`$. So a body keeps its mass exactly
   when $`g(p_i, f_i) = 0`$, if $`2`$ is invertible (Lean `deriv_pair_self`, `mass_const_iff`).
   In MD1 this holds (Parts B1, B2).
2. If $`V`$ is unchanged by a common translation of all bodies, its derivative along every common
   displacement vanishes, so the forces $`-\partial V/\partial r_i`$ sum to zero: Newton's third
   law holds in the rest space of $`Z`$ (Lean `forces_sum_zero`, for configurations in any real
   normed space; Part B3).
3. $`\sum_i f_i = -(dV/d\tau)\, Z/c^2`$: the time parts of the forces carry the exchange of energy
   with the interaction, and $`\sum_i p_i + (V/c^2) Z`$ is conserved (Parts B4, B5).

Item 2 bears on the non-reciprocity that Oziewicz and Bill Page discussed in April 2017
(`lie_acceleration.md` §4, point 4). There each body's acceleration was measured in the other's
rest space, and the defect $`X(1/\gamma)\, Y + Y(1/\gamma)\, X`$ appeared. Here all forces are
referred to one rest space, that of $`Z`$, and reciprocity holds there exactly. Whether the defect
of LA6 is the difference between these two ways of referring forces was not checked.

---

## 6. Two bodies with a harmonic interaction

For two bodies, $`k = k_1 = -k_2`$ and $`r = r_1 - r_2`$. Take $`V = \kappa r^2/2`$, the
time-independent harmonic interaction asked about at the start of this line of work (Bill Page, 4
December 2026). Then

```math
Mc^2 = \sqrt{m_1^2 c^4 + c^2 k^2} + \sqrt{m_2^2 c^4 + c^2 k^2} + \tfrac12 \kappa r^2, \qquad
\frac{dr}{d\tau} = c^2 k \left(\frac{1}{\varepsilon_1} + \frac{1}{\varepsilon_2}\right), \qquad
\frac{dk}{d\tau} = -\kappa r .
```

**Proposition MD4 (the relativistic harmonic binary).**

1. On a circular orbit, $`\omega^2 = \kappa/\mu_{\mathrm{dyn}}`$ with
   $`\mu_{\mathrm{dyn}} = \varepsilon_1 \varepsilon_2 / (c^2 (\varepsilon_1 + \varepsilon_2))`$, exactly (Part C1).
2. Oziewicz's reduced mass (2.2.9), $`\mu_{12} = \gamma_{12} m_1 m_2 / M`$ in mass units, is not
   this inertia. With $`\gamma_{12} = (\varepsilon_1 \varepsilon_2 + c^2 k^2)/(m_1 m_2 c^4)`$ in the
   frame of $`Z`$ (C2), for equal masses and $`V \to 0`$,
   $`\mu_{12}/\mu_{\mathrm{dyn}} = (1 + 2\beta^2)/(1 + \beta^2)`$ with $`\beta = |k|/(mc)`$ (C3).
3. His two-body formula (2.2.10),
   $`p_{Z1} = \mu_{12}(E_{22} v_{21} - E_{11} v_{12})/E_{ZZ}`$, holds without interaction (C4).
   With interaction it holds when $`E_{ZZ}`$, in it and in $`\mu_{12}`$, is read as
   $`\sum_i \varepsilon_i = Mc^2 - V`$, the energy of the bodies, not of the system (C5, C6).
4. $`Mc^2 - (m_1 + m_2)c^2 = k^2/2\mu + V - (k^4/8c^2)(m_1^{-3} + m_2^{-3}) + O(c^{-4})`$, with
   $`\mu = m_1 m_2/(m_1 + m_2)`$ (C7).
5. To first order in $`\lambda = (m_1^{-3} + m_2^{-3})/8c^2`$ the Newtonian ellipse precesses, in
   the sense of its angular momentum $`\ell`$, by the angle below.

```math
\Delta\psi = 2\pi \lambda \mu^2 \omega \ell \quad\text{per period}, \qquad \omega^2 = \kappa/\mu .
```

Item 5 comes from averaging the term $`-\lambda k^4`$ of item 4 over the Newtonian ellipse
$`r = (a\cos\omega t, b \sin\omega t)`$, which gives
$`\langle k^4 \rangle = \tfrac32 \mu^2 E_0^2 - \tfrac12 \mu^2 \omega^2 \ell^2`$ with $`E_0`$ the
Newtonian energy, and taking $`d\psi/dt = \partial \langle H_1 \rangle / \partial \ell`$ at fixed
$`E_0`$. That step is a proposal; it is checked only numerically, below.

**Numerical check** (`src/mass_centre_orbit.py`, scipy DOP853 with tolerances $`10^{-12}`$, 40
periods; numerical). Units $`c = \kappa = 1`$, $`m_1 = 1`$, $`m_2 = 3`$; start on the Newtonian
ellipse with semi-axes $`a`$, $`b = a/2`$; $`\beta_1`$ is the largest $`|k|/(m_1 c)`$:

| $`a`$ | $`\beta_1`$ | energy drift | $`\Delta\psi`$ per period | first order | ratio |
|---|---|---|---|---|---|
| 0.02 | 0.0173 | 3.3e-14 | 9.161828e-05 | 9.162979e-05 | 0.9999 |
| 0.05 | 0.0433 | 8.5e-14 | 5.722006e-04 | 5.726862e-04 | 0.9992 |
| 0.10 | 0.0866 | 1.7e-13 | 2.283003e-03 | 2.290745e-03 | 0.9966 |
| 0.30 | 0.2598 | 9.6e-13 | 2.000313e-02 | 2.061670e-02 | 0.9702 |
| 0.60 | 0.5196 | 2.7e-12 | 7.333755e-02 | 8.246681e-02 | 0.8893 |

The ratio tends to 1 as $`\beta_1 \to 0`$, with a deviation close to $`0.45\, \beta_1^2`$. The
figure shows 12 periods of the relative orbit $`r = r_1 - r_2`$ at $`a = 0.6`$, where
$`\beta_1`$ reaches 0.52; the Newtonian orbit would be one closed ellipse centred on the origin.

![Relative orbit of the harmonic binary in the clock of the mass centre: an ellipse precessing in the sense of its angular momentum (numerical)](https://raw.githubusercontent.com/billpage/oziewicz/output/figures/mass_centre_orbit.png)

Item 2 continues step 1, §6 and §9: $`\mu_{12}`$ is a definition that makes (2.2.10) true, and in
a dynamics the inertia of the relative motion is $`\mu_{\mathrm{dyn}}`$. Both depend on the
speeds, but differently. Neither is large for wide binaries (step 1, §9).

---

## 7. Where is the interaction energy?

MD1, item 4, leaves the bodies' places relative to the centre open. The obvious choice, the
canonical one, takes $`dr_i/d\tau = c^2 k_i/\varepsilon_i`$ for each body.

**Proposition MD5 (the place of the third body).**

1. For any $`V`$, $`\sum_i \varepsilon_i\, dr_i/d\tau = c^2 \sum_i k_i = 0`$, so
   $`d/d\tau \sum_i \varepsilon_i r_i = \sum_i (d\varepsilon_i/d\tau)\, r_i`$ (D2). For the
   harmonic binary this is
   $`-\kappa c^2 (k \cdot r)(r_1/\varepsilon_1 + r_2/\varepsilon_2)`$, which is not zero in
   general (D1). The bodies' own energy centroid is not a worldline, and the bodies' own angular
   momentum is not conserved, so CS1 does not yet give a centre.
2. Let the interaction energy be a third body with momentum $`(V/c^2) Z`$ at a place $`R_V`$.
   The energy centroid of the three is at rest at a place $`X_c`$ exactly when
   $`\sum_i \varepsilon_i r_i + V R_V = Mc^2 X_c`$ (D4), that is
   $`R_V = (Mc^2 X_c - \sum_i \varepsilon_i r_i)/V`$, and this $`R_V`$ moves with a common
   translation of everything (D3). But $`X_c`$ is free: conservation places the interaction
   energy only up to adding $`C/V(\tau)`$ for a constant vector $`C`$, and nowhere where $`V = 0`$.
3. Alternatively, place the bodies by energy, so that their own energy centroid stays fixed. For
   two bodies, $`r_1 = w r`$, $`r_2 = -(1 - w) r`$ with $`w = \varepsilon_2/(\varepsilon_1 + \varepsilon_2)`$.
   Then $`dr_1/d\tau = c^2 k_1/\varepsilon_1 + (dw/d\tau)\, r`$ (D5, `zero_at`), and $`dw/d\tau \ne 0`$
   for unequal masses unless $`k \cdot r = 0`$ (D6): a body's velocity is no longer parallel
   to its momentum.

So MD5 leaves a choice between two pictures. In the first, each body's momentum is $`m_i`$ times
its velocity, and the interaction energy is a third body whose place the conservation laws fix
only up to a constant. In the second, the interaction energy sits at the centre, and each body's
velocity $`u_i`$ and momentum $`p_i`$ are independent, which is the pair $`(u, P)`$ with which
Oziewicz first described a body (MF, SO5). For equal masses, and on circular orbits, the two
pictures agree. Which one Oziewicz's "real" third body requires is open (MD-SP1).

---

## 8. Assessment

What the note establishes, with what support:

| Claim | Support |
|---|---|
| The clock of $`Z`$ gives a consistent dynamics with interaction, intrinsic to the system | MD1; standard (Bakamjian–Thomas) |
| Oziewicz's balance (2.1.4) holds at every instant with $`G = -VZ`$; (2.1.5) as printed, (2.1.6) with one added term | MD2; exact and Lean |
| Masses constant, third law in the rest space of $`Z`$ | MD3; Lean, general |
| $`\mu_{12}`$ of (2.2.9) is not the dynamical inertia; (2.2.10) holds with $`\sum_i \varepsilon_i`$ for $`E_{ZZ}`$ | MD4; exact |
| The relativistic harmonic binary precesses, $`\Delta\psi = 2\pi\lambda\mu^2\omega\ell`$ to first order | MD4.5; derivation by averaging (a proposal), confirmed numerically |
| The place of the interaction energy is not fixed by conservation | MD5; exact |

What it does not do. It does not give a law for $`V`$; any translation- and rotation-invariant
function will do, as in Bakamjian–Thomas. For three or more bodies the construction is known to
fail cluster separability (Reichelt, Schweiger and Klink), which is the pattern of step 2 (TV) and
is left as MD-SP2. It uses the metric, through $`\varepsilon_i`$, which SO5 and MF7 suggest can be
replaced by a unit surface (MD-SP4). Oziewicz's own (2.1.4) is about radiation between two states;
this note does not treat radiation (MD-SP5).

---

## 9. Verification

[`src/verify_mass_centre_dynamics.py`](../src/verify_mass_centre_dynamics.py), SymPy 1.14.0,
exact, run 5 December 2026: 29 checks, all pass (a few minutes). Coordinates of the rest frame
of $`Z`$, $`g = \mathrm{diag}(-c^2, 1, 1, 1)`$. Where SymPy does not simplify nested radicals,
the identity is tested at three random rational points to 50 digits (`zero_at`); that is
marked below.

| Part | Checks | For |
|---|---|---|
| A | $`(gX_i)X_i = \det g`$; (2.1.4) with $`G = -VZ`$; $`E_{ZG} = -V`$; (2.1.5); $`(gG)G = V^2 \det g`$; (2.1.6) misses $`(E_G/c^2)^2`$; $`(Mc^2 - V)^2 = c^4 \sum m_i m_j \gamma_{ij}`$ | MD2 |
| B | for a general $`V(r_1 - r_2)`$ in three dimensions: $`g(p_i, f_i) = 0`$; spatial forces sum to zero; $`dH/d\tau = 0`$; $`\sum f_i = -(dV/d\tau) Z/c^2`$; $`dr_i/d\tau = c^2 k_i/\varepsilon_i`$ | MD1, MD3 |
| C | circular orbits; $`\gamma_{12}`$ in the frame of $`Z`$; $`\mu_{12}/\mu_{\mathrm{dyn}}`$; (2.2.10) with and without $`V`$ (`zero_at`); its right side in the rest space of $`Z`$ (`zero_at`); the expansion of $`Mc^2`$ | MD4 |
| D | the drift of $`\sum \varepsilon_i r_i`$; $`R_V`$ and its covariance; energy-weighted places (`zero_at` for D5 and for $`dw/d\tau \ne 0`$) | MD5 |
| E | three bodies: $`G = -VZ`$ and $`(Mc^2 - V)^2 = c^4 \sum m_i m_j \gamma_{ij}`$ | MD2 |

Three expectations were corrected while the checks were written: the missing term of (2.1.6)
($`(E_G/c^2)^2`$, not $`(gG)G/\det g^2`$), the ratio in MD4.2, and the form of the factor in
MD4.3. [`src/mass_centre_orbit.py`](../src/mass_centre_orbit.py) is numerical (§6).

**Lean.** [`lean/Oziewicz/MassCentreDynamics.lean`](../lean/Oziewicz/MassCentreDynamics.lean).

| Theorem | Statement in words |
|---|---|
| `deriv_pair_self` | for a derivation $`D`$ of a commutative algebra over a commutative ring and a symmetric matrix $`g`$ with $`D`$-constant entries, $`D(g(p,p)) = 2\, g(p, Dp)`$ |
| `mass_const_iff` | with $`2`$ invertible, $`D(g(p,p)) = 0`$ iff $`g(p, Dp) = 0`$ |
| `forces_sum_zero` | a function $`V`$ on $`\iota \to E`$ ($`E`$ any real normed space) unchanged by common translations has derivative zero along every common displacement |
| `balance_energy` | for a bilinear form $`B`$ over a field, $`B(Z, -VZ)/d = -V`$ when $`B(Z, Z) = d \ne 0`$ |
| `mass_of_bodies` | if $`G + EZ = S`$ and $`G = -VZ`$ then $`B(S, S) = (E - V)^2 B(Z, Z)`$ |

Build record: `lean_build` of commit `bc3620f` (main, merge of PR #72) on Bill Page's server,
5 December 2026, Lean 4.36.0 and Mathlib v4.36.0: status `ok`, "Build completed successfully
(18266 jobs)", with only the "consider adding `module`" warnings (log
`host-runs/20261205-221935-build-oziewicz/build.out`). `#print axioms` (run
`host-runs/20261205-222012-md_axioms`): `mass_of_bodies` uses `propext` and `Quot.sound`, the
other four `propext`, `Classical.choice` and `Quot.sound`. The same build had passed earlier in
Claude's workspace with the same pins. CI does not build Lean.

**Not verified:** the readings of Bakamjian and Thomas, Keister, and Reichelt, Schweiger and Klink
(search summaries only); the averaging step of MD4.5 (numerical support only); the remark on LA6
in §5; Oziewicz's remark, which is quoted from memory.

---

## 10. Open items

- **MD-SP1.** Which of the two pictures of MD5 does a real third body require: momentum along
  velocity with the interaction energy placed up to $`C/V`$, or the interaction energy at the
  centre with $`u_i`$ and $`p_i`$ independent? Is there a condition, for example that $`R_V`$
  depend only on relative variables, that fixes $`C`$?
- **MD-SP2.** Three or more bodies. The construction fails cluster separability (Reichelt,
  Schweiger and Klink): a distant body still changes the clock that two near bodies use. Is this
  TV-SP3, a rotation between the $`Z`$ of a pair and the $`Z`$ of the system?
- **MD-SP3.** Quantization: the mass $`M`$ as the operator whose eigenvalues are the bound masses,
  with the clock of $`Z`$ as time. How does this relate to the wave equations of Horwitz and Piron
  (SO-SP2)?
- **MD-SP4.** The metric enters only through $`\varepsilon_i(k_i)`$, the dual mass shell. With MF7's
  unit surface and SO5's Legendre map in its place, can MD1 be stated without a metric?
- **MD-SP5.** Radiation. In Oziewicz's reading $`G`$ is null and carries the binding energy away.
  What law takes $`V`$ in MD1 to a null $`G`$, and does the mass $`M`$ then decrease as he wrote?

---

## References

- B. Bakamjian and L. H. Thomas, "Relativistic particle dynamics. II", *Phys. Rev.* 92 (1953)
  1300. Not read.
- B. D. Keister, "Forms of relativistic dynamics: what are the possibilities?", Few-Body XIV,
  1994, [arXiv:nucl-th/9406032](https://arxiv.org/abs/nucl-th/9406032). Read through a search
  summary.
- N. Reichelt, W. Schweiger and W. H. Klink, "Cluster separability in relativistic few body
  problems", [arXiv:1711.04555](https://arxiv.org/abs/1711.04555). Read through a search summary.
- Z. Oziewicz, *Many-body mass-centre*, long versions of 2017 and 2020 (not public); see
  [`mass_centre.md`](mass_centre.md) §1.
- J.-M. Souriau, *Structure of Dynamical Systems* (Birkhäuser, 1997), §§12, 15; see
  [`../supplement/souriau.md`](../supplement/souriau.md).
