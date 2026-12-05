# Cartan's form of mechanics: a tutorial

> Mechanics can be written with one 1-form $`\theta`$, the action form. Its exterior derivative $`d\theta`$ picks out a direction at each point, and the motions are the curves along that direction. A clock $`\alpha`$, with $`\alpha(X) = 1`$, picks out the length of the vector $`X`$ along it. In short, $`d\theta`$ says *where* and $`\alpha`$ says *when*. The equation of motion is $`\iota_X d\theta = 0`$. This tutorial derives it from Hamilton's principle and works through six examples: Hamilton's equations, the Lagrangian form, the oscillator and the pendulum with Poincaré and Cartan's integral invariant, constants of motion from symmetries, a free relativistic body whose clock is its action form, and dust, where the equation becomes Euler's equation and the invariant becomes Kelvin's circulation theorem. It then reads Scotti's exterior-calculus derivation of the Euler equations (2016) against these examples: his action equation is the spatial part of $`\iota_X d\theta = 0`$ for a barotropic fluid, he assumes Kelvin's theorem where the action form gives it, and he handles the baroclinic case, where no single action form exists. A section on discrete exterior calculus (Desbrun, Hirani, Leok and Marsden 2005) says which of these structures survive exactly on a mesh: $`d`$, Stokes' theorem and circulations do, contraction and the wedge product do not; discretising Hamilton's principle in time gives integrators that keep the integral invariant exactly. The last section says how this applies to a body $`(X, \alpha)`$ in the Oziewicz project, with four open questions on the clock.

**Status.** Supplement (a tutorial, with a reading of one paper), prefix **CM**. Written for
Bill Page, 4 December 2026, after the remark that Cartan's form of mechanics was new to him;
§10 on Scotti (2016) and §11 on discrete exterior calculus added 5 December 2026 at his
request. Drafted with Claude (Anthropic)
and subject to review. Companion files: [`src/verify_cartan_mechanics.py`](../src/verify_cartan_mechanics.py)
(SymPy, 45 exact checks of every formula in the examples, of the two formulas taken from
Scotti and of the exact statements of §11),
[`src/cartan_integral_invariant.py`](../src/cartan_integral_invariant.py) (the figure;
numerical) and [`src/cartan_discrete_numerics.py`](../src/cartan_discrete_numerics.py)
(§11; numerical). What follows from the definitions alone is proved in Lean, in
[`lean/Oziewicz/CartanMechanics.lean`](../lean/Oziewicz/CartanMechanics.lean), for
derivations of any commutative algebra: Cartan's formula (§2), the equation of motion in the
form $`L_X \theta = d(\theta X)`$ (§3), $`d \circ d = 0`$ and $`L_X d\theta = d(\iota_X d\theta)`$,
which give the integral invariant and Kelvin's theorem (§§6, 9), and the step of CM-SP1; the
Noether identity of §7 is DS9 of [`degroot_suttorp.md`](degroot_suttorp.md). The variational
derivation of §3, the examples in coordinates and §§10-11 are checked in SymPy, not proved. Nothing here is new mathematics except the questions CM-SP1 to CM-SP4: it is the
classical theory (Cartan 1922; Arnold 1989, §44) in the notation of the repository. What §10
says of Scotti's paper is a reading of its arXiv version 3.
[PDF](https://github.com/billpage/oziewicz/releases/latest/download/cartan_mechanics.pdf)

---

## 1. The idea in one picture

Arnold's image for this theory comes from fluids. A velocity field $`v`$ in space has a curl,
and the integral curves of the curl are the *vortex lines*. Helmholtz's theorem says that the
circulation $`\oint v \cdot dx`$ is the same around any loop that encircles a tube of vortex
lines.

Cartan's mechanics is the same picture one level up. Replace the velocity field by a 1-form
$`\theta`$ on a space of odd dimension; replace the curl by the 2-form $`d\theta`$. At each point
$`d\theta`$ has a one-dimensional kernel: the direction of a "vortex line" of $`\theta`$. **The
motions of the mechanical system are the vortex lines of $`\theta`$.** Helmholtz's theorem
becomes the statement that $`\oint \theta`$ is the same around every loop that encircles a tube
of motions (the Poincaré–Cartan integral invariant, §6).

A vortex line is a curve, not a parametrised curve. To say *when* the system is at each point
of it, one needs a clock: a 1-form $`\alpha`$ with $`\alpha(X) = 1`$, which fixes the length of
the vector $`X`$ along the line. In the examples the clock is $`dt`$; for a relativistic body it
is the body's own clock.

---

## 2. Tools

Let $`x^1, \dots, x^n`$ be coordinates on a space $`M`$ (later: extended phase space, or event
space). Summation over repeated indices is understood.

A **vector field** $`X = X^i \partial_i`$, with $`\partial_i = \partial/\partial x^i`$, acts on
functions as a derivation: $`X f = X^i \partial_i f`$. A **1-form** $`\theta = \theta_i\, dx^i`$
eats a vector and gives a function: $`\theta(X) = \theta_i X^i`$.

The **exterior derivative** of $`\theta`$ is the 2-form
$`d\theta = \tfrac12 W_{ij}\, dx^i \wedge dx^j`$ with $`W_{ij} = \partial_i \theta_j - \partial_j \theta_i`$.
On two vector fields,

```math
d\theta(A, B) = A^i B^j W_{ij} = A(\theta B) - B(\theta A) - \theta([A, B]),
```

where $`[A, B] = AB - BA`$ is the bracket of vector fields. The second form uses only
derivations, functions and the bracket, so it makes sense for derivations of any commutative
algebra. That is Oziewicz's setting, and the one used in the repository's Lean proofs.

The **interior product** $`\iota_X d\theta`$ is the 1-form $`B \mapsto d\theta(X, B)`$, with
components $`(\iota_X d\theta)_j = X^i W_{ij}`$. The **Lie derivative** of $`\theta`$ along
$`Z`$ is $`(L_Z \theta)(Y) = Z(\theta Y) - \theta([Z, Y])`$. **Cartan's formula** connects the
three:

```math
L_X \theta = \iota_X d\theta + d(\theta X).
```

(Lean `CartanMechanics.cartan_one`, for any function $`\theta`$ of derivations; on
antisymmetric 2-forms, `cartan_two`.)

*A small example.* On the plane with coordinates $`(q, p)`$, $`\theta = p\, dq`$ has
$`d\theta = dp \wedge dq`$. For a closed loop $`c`$, Stokes' theorem gives
$`\oint_c p\, dq = \int d\theta`$ over the enclosed region: up to sign, the enclosed area.

---

## 3. Hamilton's principle as a statement about one form

Let $`\gamma(\tau)`$ be a curve in $`M`$ with parameter $`\tau`$ and tangent $`\dot\gamma = d\gamma/d\tau`$.
The **action** of the curve is

```math
S[\gamma] = \int_\gamma \theta = \int \theta(\dot\gamma)\, d\tau .
```

It does not depend on the parameter: replacing $`\tau`$ by $`s(\tau)`$ multiplies $`\dot\gamma`$
by $`ds/d\tau`$ and $`d\tau`$ by its inverse (check 1b). So the action is a function of the
curve as a set, and the equation it gives can only fix the *direction* of $`\dot\gamma`$.

Vary the curve: let $`\gamma_\varepsilon(\tau)`$ be a family with $`\gamma_0 = \gamma`$ and
variation field $`V = \partial_\varepsilon \gamma_\varepsilon |_{\varepsilon = 0}`$, zero at the
end points. Then (check 1a)

```math
\frac{d}{d\varepsilon}\, \theta(\dot\gamma_\varepsilon) = d\theta(V, \dot\gamma) + \frac{d}{d\tau}\, \theta(V),
\qquad
\delta S = \int d\theta(V, \dot\gamma)\, d\tau = -\int (\iota_{\dot\gamma} d\theta)(V)\, d\tau ,
```

because the total derivative integrates to $`\theta(V)`$ at the end points, which is zero.
$`\delta S = 0`$ for every $`V`$ if and only if

```math
\iota_{\dot\gamma}\, d\theta = 0 \quad \text{along } \gamma .
```

That is the equation of motion. A vector field $`X`$ whose integral curves all satisfy it obeys
$`\iota_X d\theta = 0`$; by Cartan's formula this is the same as

```math
L_X \theta = d(\theta X),
```

(Lean `motion_iff`), and on a solution $`\theta X`$ is the Lagrangian (§4, §5).

**Why the solution is unique.** In odd dimension $`2n + 1`$, a 2-form of the largest possible
rank $`2n`$ has a kernel of dimension exactly one. For mechanics, $`\theta = p_i\, dq^i - H\, dt`$
on extended phase space $`(t, q^1, \dots, q^n, p_1, \dots, p_n)`$ always has this rank (checks 2a,
2e). So $`\iota_X d\theta = 0`$ fixes the line of $`X`$ at every point, and the clock condition
$`dt(X) = 1`$ fixes its length. Nothing is chosen: the form determines the motion.

**The reverse order (Souriau).** Souriau builds mechanics from the closed 2-form, not from
$`\theta`$: his Lagrange form $`\sigma`$ is written from the forces, its kernel is the motion for
any forces, and $`d\sigma = 0`$ is a separate law; $`\theta`$ is a local, gauge-dependent
primitive, and for a particle with spin no global one exists. See
[`souriau.md`](souriau.md), SO1; the kernel's closure under the bracket is SO2.

---

## 4. Example 1: Hamilton's equations

Extended phase space for one degree of freedom has coordinates $`(t, q, p)`$: time, position,
momentum. Take a Hamiltonian $`H(t, q, p)`$ and

```math
\theta = p\, dq - H\, dt, \qquad d\theta = dp \wedge dq - dH \wedge dt .
```

Write $`X = a\, \partial_t + b\, \partial_q + c\, \partial_p`$ and subscripts for partial
derivatives ($`H_q = \partial H/\partial q`$, and so on). Using
$`dH = H_t\, dt + H_q\, dq + H_p\, dp`$,

```math
\iota_X d\theta = (c + a H_q)\, dq + (-b + a H_p)\, dp + (a H_t - X H)\, dt .
```

With the clock $`dt(X) = a = 1`$, the $`dq`$ and $`dp`$ components vanish exactly when

```math
b = \dot q = H_p, \qquad c = \dot p = -H_q ,
```

Hamilton's equations, and then $`X H = H_t`$, so the $`dt`$ component vanishes too (check 2b).
Along the solution,

```math
\theta(X) = p H_p - H = p \dot q - H = \text{the Lagrangian},
```

the Legendre transform of $`H`$ (check 2c), and $`L_X \theta = d(\theta X)`$ (check 2d).
The same holds with any number of degrees of freedom (check 2f).

---

## 5. Example 2: the Lagrangian form

The same mechanics can be written on the space $`(t, q, v)`$ of time, position and velocity,
for a Lagrangian $`L(t, q, v)`$:

```math
\theta_L = L_v\, dq - (v L_v - L)\, dt .
```

This is $`p\, dq - H\, dt`$ with $`p = L_v`$ and $`H = v L_v - L`$: the Legendre transform
done inside the form. Take $`X = \partial_t + w\, \partial_q + A\, \partial_v`$ with $`w`$ and
$`A`$ unknown. Then (checks 3a-3d):

- the $`dv`$ component of $`\iota_X d\theta_L`$ is $`(v - w) L_{vv}`$. If $`L_{vv} \ne 0`$, the
  equation itself forces $`w = v`$, that is $`\dot q = v`$: velocity is the derivative of
  position. It is not put in by hand;
- the $`dq`$ component is the Euler–Lagrange expression
  $`\frac{d}{dt} L_v - L_q`$, with $`\frac{d}{dt} = \partial_t + v \partial_q + A \partial_v`$;
- the $`dt`$ component is $`-v`$ times the $`dq`$ component, so it adds nothing;
- $`\theta_L(X) = L`$: the action form evaluated on the motion is the Lagrangian.

So $`\iota_X d\theta_L = 0`$ is the Euler–Lagrange equation, and $`S = \int \theta_L`$ is the
usual action $`\int L\, dt`$ on solutions.

---

## 6. Example 3: the oscillator, the pendulum and the integral invariant

**The oscillator.** $`H = p^2/2m + k q^2/2`$, with mass $`m`$ and spring constant $`k`$. Its
motion is $`X = \partial_t + (p/m)\, \partial_q - k q\, \partial_p`$ (check 4a). In
$`(q, p, t)`$ the motions are helices, the vortex lines of $`\theta`$ (figure, panel (a)).

**The integral invariant.** Let $`c_t`$ be a closed loop carried along by the motions. Its
$`\theta`$-circulation does not change:

```math
\frac{d}{dt} \oint_{c_t} \theta = \oint_{c_t} L_X \theta = \oint_{c_t} \big( \iota_X d\theta + d(\theta X) \big) = 0 ,
```

because $`\iota_X d\theta = 0`$ and the integral of an exact form round a loop vanishes. This is
what Cartan's title *invariants intégraux* refers to. For a loop at one instant
$`dt = 0`$ on the loop, so $`\oint \theta = \oint p\, dq`$, which is minus the enclosed area
when the loop runs anticlockwise in the $`(q, p)`$ plane: phase-space area is conserved (Liouville's theorem with one degree of freedom). For the oscillator the flow map is
linear with determinant 1 (checks 4b, 4c). Equivalently, the 2-form itself is carried along,
$`L_X d\theta = d(\iota_X d\theta) = 0`$ (check 4d; Lean `kelvin` and `kelvin_of_motion`,
which rest on $`d \circ d = 0`$, `dd_zero`).

**The pendulum.** $`H = p^2/2 - \cos q`$, in units where mass, length and gravity are 1. The
flow is not linear: a round loop is sheared into a crescent, but its area does not change
(panel (b)). Numerically (RK4, step 0.001, loop of 4000 points, radius 0.45): the enclosed area is
0.6361722507 at $`t = 0`$ and 0.6361722158 at $`t = 6`$. The difference from
$`\pi r^2 = 0.6361725124`$ is the polygon approximation of the circle, about
$`(2\pi/4000)^2/6 = 4 \times 10^{-7}`$ relative.

![Integral invariant: an oscillator loop carried along helices in extended phase space, and a pendulum loop sheared at constant area](https://raw.githubusercontent.com/billpage/oziewicz/output/figures/cartan_integral_invariant.png)

*Figure.* (a) Oscillator ($`m = k = 1`$) in extended phase space: motions (grey, one in blue)
and a loop (red) carried along them. (b) Pendulum: one loop at five times, with the level sets of
$`H`$; the enclosed area, $`-\oint p\, dq`$, stays 0.6362. Numerical.

---

## 7. Example 4: symmetries and constants of motion

For any 1-form $`\theta`$ and vector fields $`X, Z`$, the definitions of §2 give

```math
X(\theta Z) = (L_Z \theta)(X) + d\theta(X, Z) .
```

If $`X`$ is a motion ($`\iota_X d\theta = 0`$) and $`Z`$ is a symmetry in the sense
$`(L_Z \theta)(X) = X f`$ for some function $`f`$, then $`\theta Z - f`$ is constant along the
motion. This is Noether's theorem in Cartan's form. It is the result DS9 of
[`degroot_suttorp.md`](degroot_suttorp.md), proved there in Lean for derivations of any
commutative algebra.

- **Energy.** For the oscillator, $`Z = \partial_t`$ has $`L_Z \theta = 0`$, so
  $`\theta(\partial_t) = -H`$ is constant (checks 5a, 5b). "Non-time-varying potential"
  means exactly that $`\partial_t`$ is a symmetry of $`\theta`$.
- **A time-varying spring.** With $`k(t)`$, $`L_{\partial_t} \theta = -\tfrac12 k'(t)\, q^2\, dt`$
  and $`X H = \tfrac12 k'(t)\, q^2`$: the energy changes at the rate of the explicit time
  dependence (checks 5c-5e).
- **Many particles.** For $`\theta = \sum_i P_i \cdot dR_i - H\, dt`$ with a potential that
  depends only on the differences $`R_i - R_j`$, translations, rotations and Galilean boosts are
  symmetries, with constants $`P`$, $`L`$ and $`tP - MR`$, where $`P`$ is the total momentum,
  $`L`$ the angular momentum, $`M`$ the total mass and $`R`$ the mass centre. The last is the
  mass-centre theorem (DS9 (ii), checked there for three Coulomb particles).

---

## 8. Example 5: a free relativistic body, whose clock is its action form

Event space with coordinates $`(x^0, x^1, x^2, x^3) = (ct, \mathbf x)`$ and metric
$`g = \mathrm{diag}(-1, 1, 1, 1)`$. A body is a vector field $`u`$, normalised by
$`g(u, u) = -c^2`$ (so $`u = dx/ds`$ with $`s`$ the proper time), and its **metric clock** is

```math
\alpha = \frac{g(u, \cdot)}{g(u, u)} = -\frac{g(u, \cdot)}{c^2}, \qquad \alpha(u) = 1 .
```

Take $`\theta = -m c^2 \alpha = m\, g(u, \cdot)`$, the momentum form. Then (checks 6a-6e)

```math
\iota_u d\alpha = -\frac{g(\dot u, \cdot)}{c^2}, \qquad \iota_u d\theta = m\, g(\dot u, \cdot),
\qquad \dot u = u^i \partial_i u ,
```

where $`\dot u`$ is the 4-acceleration. So $`\iota_u d\theta = 0`$ is $`\dot u = 0`$: the free
motion. In the notation of GB4 ([`grammar_of_a_body.md`](../analysis/grammar_of_a_body.md)), $`a = \iota_u d\alpha`$ is the
acceleration form and

```math
d\alpha = \alpha \wedge a + \Omega, \qquad \iota_u a = \iota_u \Omega = 0 .
```

The equation of motion sees only the acceleration part $`a`$. The rotation $`\Omega`$ is
unconstrained: a congruence of straight world lines may rotate.

Here **one form does both jobs**. The clock $`\alpha`$ fixes when ($`\alpha(u) = 1`$), and
$`d\alpha`$ fixes where ($`\iota_u d\alpha = 0`$). For a free relativistic body the pair
(process, clock) is already a complete dynamics, with $`\theta = -mc^2 \alpha`$, because here the
clock is tied to the process by the metric. Without a metric it still works for the natural clock
of a unit surface (MF7), and fails for a clock given independently of the process
([`souriau.md`](souriau.md), SO5). An interaction
adds to $`\theta`$: for a charge $`e`$ in an electromagnetic potential $`A`$ (which de Groot and
Suttorp write $`a`$), $`\theta = -mc^2 \alpha + c^{-1} e\, g(A, \cdot)`$, and
$`\iota_u d\theta = 0`$ is the Lorentz force law, checked against their (112) in DS9 (i).

**The Newtonian limit.** In coordinates $`(t, x)`$ with metric $`-c^2 dt^2 + dx^2`$, a body with
velocity $`v`$ is $`u = \gamma(\partial_t + v\, \partial_x)`$, $`\gamma = (1 - v^2/c^2)^{-1/2}`$,
and its clock is $`\alpha = \gamma\, (dt - v\, dx/c^2)`$. Note $`\alpha(\partial_t + v \partial_x) = 1/\gamma`$:
normalised to its own clock the body is $`u`$, normalised to the reference clock $`dt`$ it is
$`u/\gamma`$ (check 7d). Since $`\iota_X d\theta = 0`$ does not depend on the length of
$`X`$, both give the same motions. Expanding (check 7e),

```math
-m c^2 \alpha = m v\, dx - \big(m c^2 + \tfrac12 m v^2\big)\, dt + O(v^3) ,
```

which is the Newtonian $`\theta`$ of the next section plus $`-mc^2\, dt`$, an exact form that
changes nothing in $`d\theta`$.

---

## 9. Example 6: a body as a field: dust, Euler and Kelvin

In Oziewicz's reading a body is a vector field on all of event space, a congruence of world
lines, like a fluid. Take pressureless dust in a potential $`V(\mathbf x)`$, with velocity field
$`\mathbf v(t, \mathbf x)`$, body $`X = \partial_t + \mathbf v \cdot \nabla`$ and

```math
\theta = m\, \mathbf v \cdot d\mathbf x - \big(\tfrac12 m v^2 + V\big)\, dt .
```

Now $`\theta`$ is built from the body itself. Then (checks 7a-7c)

```math
\iota_X d\theta = \big(m (\partial_t + \mathbf v \cdot \nabla)\mathbf v + \nabla V\big) \cdot d\mathbf x - \mathbf v \cdot \big(m (\partial_t + \mathbf v \cdot \nabla)\mathbf v + \nabla V\big)\, dt ,
```

so $`\iota_X d\theta = 0`$ is **Euler's equation**
$`m(\partial_t + \mathbf v \cdot \nabla)\mathbf v = -\nabla V`$, and $`\theta(X) = \tfrac12 m v^2 - V`$
is the Lagrangian. Note the material acceleration $`(\partial_t + \mathbf v \cdot \nabla)\mathbf v`$:
the Lie derivative of the velocity *form* along the body gives the material acceleration, not
Oziewicz's local acceleration $`\partial_t \mathbf v`$ (LA3, LA8 of
[`lie_acceleration.md`](lie_acceleration.md)).

The integral invariant of §6 becomes **Kelvin's circulation theorem**: since
$`L_X d\theta = d(\iota_X d\theta)`$ for any fields (check 7c; Lean `kelvin`), a solution has
$`L_X d\theta = 0`$, and $`\oint \theta`$ round a loop moving with the dust is constant. At one
instant this is $`m \oint \mathbf v \cdot d\mathbf x`$, the circulation.

**Two settings, one equation.** The examples use $`\iota_X d\theta = 0`$ in two different ways:

| | Phase space (§§4-7) | Event space (§§8-9) |
|---|---|---|
| $`\theta`$ | given in advance | built from the body: $`-mc^2\alpha`$, or $`m \mathbf v \cdot d\mathbf x - \dots`$ |
| $`\iota_X d\theta = 0`$ | determines $`X`$ uniquely (the kernel of $`d\theta`$) | an equation $`X`$ must satisfy |
| the congruence | determined by $`\theta`$ | chosen by initial data, then evolved |
| dimension | odd, $`2n + 1`$ | event space, 4 |

---

## 10. Fluids in Cartan's spirit: Scotti (2016)

A. Scotti, "Fluid dynamics in the spirit of Cartan: a coordinate-free formulation for an
inviscid fluid in inertial and non-inertial frames",
[arXiv:1607.06437](https://arxiv.org/abs/1607.06437) (version 3, 14 August 2016). It derives
the Euler equations with scalar-valued differential forms only. What follows is a reading of
that version; equation numbers are his.

**What the paper does.**

1. *Absolute time as an ideal.* Space-time is $`\mathbb R \times M`$ with absolute
   simultaneity. The forms with a factor $`dt`$, those that vanish on every slice
   $`t = \text{const}`$, make an ideal $`T`$, and physical quantities are forms modulo $`T`$:
   what every observer can read off at one instant. For a flow $`X = \partial_t + v`$, the
   space-time Lie derivative of such a form is, modulo $`T`$, the **Cartan derivative**
   $`\dot L_v = \partial_t + L_v`$, with $`L_v`$ the Lie derivative in space alone
   (his Theorem II, (11)-(13)). On functions it is the material derivative. (Checks 8a, 8b:
   for 1-forms, and $`L_X dt = 0`$ for every flow, which is why the ideal is kept.)
2. *Kelvin's theorem as an axiom.* With the "action" 1-form $`\lambda = v^\flat`$ per unit mass
   and $`\Omega = d\lambda`$, he postulates $`\dot L_v \Omega = \Gamma`$ (25), where by the state
   postulate of thermodynamics $`\Gamma = h(b, p)\, db \wedge dp`$ (26): $`p`$ is the pressure and
   $`b`$ a second state variable (entropy, say).
3. *The action equation.* Adding the energy of free particles and hydrostatic balance at rest,
   he arrives at (30),
   $`\dot L_v \lambda = d(E_k - Z) - \rho^{-1} dp`$, with $`E_k = \tfrac12 |v|^2`$, external
   potential $`Z`$ and density $`\rho`$, and calls $`E_k - Z`$ the Lagrangian per unit mass. In
   Cartesian components this is Euler's equation (33).
4. *Conservation laws by applying $`d`$ and $`\iota_v`$:* the energy $`n`$-form (36)-(39), the
   Bernoulli function as a Lagrangian invariant (40), potential vorticity
   $`ds \wedge \Omega`$ (41), helicity $`\lambda \wedge \Omega`$ (42). Here $`n`$ is the
   dimension of space.
5. *Frames.* A non-inertial frame has a "frame action" $`\lambda^f`$. In that frame the action
   equation gains the generalised Coriolis force $`-\partial_t \lambda^f - \iota_v d\lambda^f`$
   (53). Frames are Galilean, Maxwellian ($`\lambda^f`$ exact) or Leibnizian
   ($`d\lambda^f \ne 0`$, a rotating frame for example). He also remarks that an observer who
   knew the distribution of all masses could compute the centre of mass of the Universe,
   Mach's absolute frame (p. 21).

**Correspondence with this supplement.**

| Scotti (2016) | Here |
|---|---|
| flow $`\partial_t + v`$ with $`v^0 = dt/ds = 1`$ (2)-(3) | body $`X`$ with clock $`dt(X) = 1`$ |
| action $`\lambda = v^\flat`$ per unit mass, and "$`\lambda - E_k\, dt`$" | $`\theta/m`$ of §9 |
| (30), $`\dot L_v \lambda = d(E_k - Z) - \rho^{-1} dp`$ | for a barotropic fluid, $`\rho^{-1} dp = dh`$ (enthalpy $`h`$): the spatial part of $`\iota_X d\theta = 0`$ with $`\theta = \lambda - (E_k + Z + h)\, dt`$ (checks 8c-8e) |
| Kelvin's theorem assumed (25) | derived: $`L_X d\theta = d(\iota_X d\theta) = 0`$ (check 7c) |
| baroclinic source $`\Gamma \ne 0`$ | no action form with $`\iota_X d\theta = 0`$ |
| Cartan derivative, modulo $`T`$ | the Lie derivative along $`X`$, read on one slice |
| frame action $`\lambda^f`$, frame vorticity $`d\lambda^f`$ | a reference's own action form; compare the rotation $`\Omega`$ of GB4 |

**What it adds.**

- *Pressure, and where one action form stops.* A barotropic fluid fits §9 with the enthalpy
  added to the potential. A baroclinic fluid does not: $`\Gamma = h\, db \wedge dp`$ creates
  vorticity, so Kelvin's theorem fails and no $`\theta`$ with $`\iota_X d\theta = 0`$ describes the
  flow. This is the fluid counterpart of DS9, where interacting relativistic particles stop the
  action-form route.
- *Conservation laws of higher degree.* Potential vorticity and helicity are 3-forms. The
  helicity has a direct analogue for a clock (CM-SP2).
- *Frames as forms.* A frame carries its own action form; its exterior derivative measures its
  rotation, and its time derivative and rotation give the Coriolis-type forces. This is close
  to Oziewicz's reference as a body with a clock.

**Problems.**

- Kelvin's theorem and the energy of free particles are postulated (his assumptions 1-4). The
  variational route of §3 derives the barotropic case from one equation. Conversely, Scotti's
  axiom covers the baroclinic case, which the variational route as given here does not.
- Absolute simultaneity is built into the ideal $`T`$, so the construction is Galilean. In
  relativity $`dt`$ would be replaced by a body's clock $`\alpha`$, and two things fail in
  general: $`L_X \alpha = a \ne 0`$ for an accelerated body, and there are no slices when
  $`\alpha \wedge d\alpha \ne 0`$ (CM-SP1).
- Only scalar-valued forms are used. He says himself that momentum conservation needs
  vector-valued forms; this matches DS9, where the balance law needs a tensor.
- Minor: p. 3 says "intensive" twice where the second should be "extensive". The novelty
  claimed for the generalised Coriolis force (p. 25) is not assessed here.

**References it gives that may matter here:** Flanders, *Differential Forms with Applications to
the Physical Sciences* (the basis of his appendix); Cantwell, *Introduction to Symmetry Analysis*
(2002), p. 138, for Cartan's formula; Desbrun, Hirani, Leok and Marsden, "Discrete exterior
calculus", [arXiv:math/0508341](https://arxiv.org/abs/math/0508341), for discretisations
that keep these identities; Stommel and Moore (1989) on the Coriolis force; and Vargas (2014),
*Differential Geometry for Physicists and Mathematicians*, for vector- and Clifford-valued
forms, which bears on Oziewicz's Clifford-algebra work. None of these was read.

---

## 11. Discretising in Cartan's form: discrete exterior calculus

Bill Page suggested this section (5 December 2026): if the equations are written with forms,
a discretisation of the forms themselves may keep their structure. The basic reference is
M. Desbrun, A. N. Hirani, M. Leok and J. E. Marsden, "Discrete exterior calculus",
[arXiv:math/0508341](https://arxiv.org/abs/math/0508341) (2005), which Scotti cites. What
follows is a reading of that preprint and the abstracts of two related papers.

**What is exact and what is not.** Space (or space-time) is replaced by a simplicial complex,
a mesh of triangles or tetrahedra, together with its circumcentric dual. A discrete $`k`$-form
is a cochain: one number on each $`k`$-simplex, standing for the integral of the smooth form
over it. The exterior derivative is the coboundary, $`\langle d\alpha, c \rangle = \langle \alpha, \partial c \rangle`$,
so Stokes' theorem holds by definition and $`d \circ d = 0`$ follows from
$`\partial \circ \partial = 0`$. Both are exact integer identities, independent of the metric
and the mesh size (checks 9a-9c, on a triangulated square). The metric enters only through the
Hodge star, the ratio of primal and dual volumes (their Definition 6.1). The rest is
approximate. The wedge product is associative only for closed forms (Lemma 8.3); contraction
$`\iota_X`$ and the Lie derivative satisfy Leibniz only for closed forms, or in the limit of a
fine mesh; and the authors call the work "for the most part formal", without convergence
proofs.

**What this means for $`\iota_X d\theta = 0`$.** In this supplement, $`d\theta`$ and every
circulation $`\oint \theta`$ are topological and survive exactly on a mesh. The contraction
$`\iota_X`$, which turns $`d\theta`$ into an equation of motion, does not. The DEC fluid scheme
of Elcott, Tong, Kanso, Schröder and Desbrun, "Stable, circulation-preserving, simplicial
fluids", *ACM Trans. Graph.* 26 (1) (2007) 4, is built around the integral invariant of §9
rather than the equation: its abstract says it keeps the circulation along loops carried by the
flow, so discrete vorticity is not diffused. For an Euler fluid that is Kelvin's theorem on a
mesh. (The scheme itself was not read.)

**Discretising Hamilton's principle in time.** The same idea applies to the time direction, and
there it is complete. J. E. Marsden and M. West, "Discrete mechanics and variational integrators",
*Acta Numerica* 10 (2001) 357-514, replace the action $`\int \theta`$ of §3 by a sum of discrete
Lagrangians $`L_d(q_k, q_{k+1})`$ and vary it. For
$`L_d = h\,[\tfrac12 m ((q_1 - q_0)/h)^2 - \tfrac12 (V(q_0) + V(q_1))]`$ the discrete
Euler–Lagrange equation is the Störmer–Verlet scheme (check 9d). The resulting map on
$`(q, p)`$ keeps $`dp \wedge dq`$ exactly, for every potential (check 9f): the integral
invariant of §6 holds step by step, not only in the limit. RK4, used for the figure of §6, does
not: on the oscillator one step multiplies areas by $`1 - h^6/72 + h^8/576`$ (check 9g).
Symmetries of $`L_d`$ give exactly conserved discrete momenta, a discrete Noether theorem (§7).
Their Part 4 treats extended phase space, the setting of §4.

**Numerically** (`src/cartan_discrete_numerics.py`, step $`h = 0.1`$, $`10^4`$ steps): an
oscillator loop keeps its area to twelve digits under Verlet, and under RK4 shrinks by the
factor $`0.999861294342`$, the predicted $`(1 - h^6/72 + h^8/576)^{10^4}`$. For the pendulum
the energy error of RK4 grows linearly ($`-5.8 \times 10^{-6}`$ at $`t = 100`$,
$`-5.8 \times 10^{-5}`$ at $`t = 1000`$), while that of Verlet stays bounded but is larger over
this run (at most $`1.4 \times 10^{-3}`$). A structure-preserving method keeps the invariants,
not necessarily the accuracy; it wins over long times.

**For the project.** A system on phase space, with one $`\theta`$ given in advance, is best
discretised in time by a variational integrator. A body as a field on event space would be a
cochain on a space-time mesh: the clock $`\alpha`$ a 1-cochain, $`d\alpha`$ an exact 2-cochain
and the clock circulation of CS6 a sum over edges, all exact. The split
$`d\alpha = \alpha \wedge a + \Omega`$ of GB4 needs the wedge product and the contraction, which
are not exact (CM-SP4). The DEC paper also assumes, for its Lorentzian construction in §12,
that no 1-cell is lightlike, and defers general space-time meshes to future work.

---

## 12. How this applies to a body $`(X, \alpha)`$ in the project

1. **The division of labour.** A body is a process $`X`$ with a clock $`\alpha`$,
   $`\alpha(X) = 1`$. A dynamics adds an action form $`\theta`$ with $`\iota_X d\theta = 0`$:
   $`d\theta`$ says where, $`\alpha`$ says when.
2. **Free bodies need nothing more.** With $`\theta = -mc^2\alpha`$ the equation is
   $`\iota_X d\alpha = 0`$, the vanishing of the acceleration form $`a`$ of GB4. In the language
   of LA5, a reference is inertial exactly when $`L_X \alpha = a = 0`$.
3. **Interactions are additions to $`\theta`$.** An external field adds $`c^{-1} e\, g(A, \cdot)`$.
   Particles interacting through a potential need one $`\theta`$ on a larger space: for
   $`N`$ particles, $`\theta = \sum_i P_i \cdot dR_i - H\, dt`$ with a single clock $`dt`$
   for all of them, which in relativity has to be some body's clock (the mass centre's is the
   natural choice; on the asynchronous space, with a time for each particle, a closed
   Lagrange form admits no interaction at all, [`souriau.md`](souriau.md) SO4). For example,
   the harmonic interaction
   $`H = \sum_i P_i^2/2m_i + \tfrac{\kappa}{2} \sum_{i<j} m_i m_j |R_i - R_j|^2`$ gives each
   particle the force $`-\kappa M m_i (R_i - R)`$ towards the mass centre $`R`$.
4. **Two kinds of Lie derivative.** Along the body, of the action form:
   $`L_X \theta = d(\theta X)`$ is the equation of motion. Along a symmetry or a reference:
   $`(L_Z \theta)(X)`$ gives constants of motion (§7). Oziewicz's acceleration $`L_X v_{XY}`$ is
   a third thing, the Lie derivative of a *vector* along the reference. On phase space, with
   reference $`\partial_t`$, it is $`[\partial_t, X] = (0, \partial_t F)`$: the explicit time
   variation of the force, zero for a non-time-varying potential.
5. **The clock's circulation.** For a free congruence, $`L_X d\alpha = 0`$, so
   $`\oint \alpha`$ round a loop moving with the body is constant: Kelvin's theorem for the
   clock. By CS6 ([`clock_centre.md`](../analysis/clock_centre.md)), for axisymmetric dust the circulation of the clock
   is the specific angular momentum, so this is consistent with the conservation of angular
   momentum. That connection is noted here and not checked.
6. **Fluids and frames.** Scotti's reading of fluids (§10) uses absolute time; replacing
   $`dt`$ by a body's clock raises CM-SP1 and CM-SP2.
7. **Numerics.** On a mesh, the clock's $`d\alpha`$ and circulations are exact; its
   acceleration and rotation forms are not (§11, CM-SP4).

---

## 13. Three exercises

1. For $`H = p^2/2m + V(q)`$, find the kernel of $`d\theta`$ directly from the matrix
   $`W_{ij}`$ of §2 (three by three) and check that it has rank 2 everywhere.
2. Show that $`\theta' = \theta + df`$, for any function $`f`$, has the same motions. What does
   this mean for the constant $`-mc^2 dt`$ in §8, and for a gauge change of the potential $`A`$?
3. For dust with $`\theta = -mc^2\alpha`$ and $`d\alpha = \alpha \wedge a + \Omega`$ (GB4), show that
   a free congruence ($`a = 0`$) carries $`\Omega`$ along: $`L_X \Omega = 0`$. (Hint: §9.)

---

## 14. Open questions

- **CM-SP1 (a Cartan derivative for a body's clock).** Scotti's Cartan derivative rests on
  $`L_X dt = 0`$: the ideal generated by $`dt`$ is kept by every flow (check 8b). For a body's
  clock, $`L_X \alpha = \iota_X d\alpha = a`$, the acceleration form of GB4. Since
  $`L_X(\alpha \wedge \beta) = a \wedge \beta + \alpha \wedge L_X \beta`$, the ideal generated by
  $`\alpha`$ is kept exactly when $`a`$ is a multiple $`f\alpha`$; and $`\iota_X a = 0`$ with
  $`\alpha(X) = 1`$ gives $`f = 0`$. So only a free body (inertial in the sense of LA5) gives
  Scotti's construction along its own flow, and slices exist only where
  $`\alpha \wedge d\alpha = 0`$. What replaces the Cartan derivative for an accelerated or
  rotating reference? (The step from $`a = f\alpha`$ to $`a = 0`$ is proved in Lean:
  `clock_accel`, `accel_self`, `accel_multiple_clock`. The wedge-product step,
  $`L_X(\alpha \wedge \beta) = a \wedge \beta + \alpha \wedge L_X \beta`$, is not formalised.)
- **CM-SP2 (the helicity of a clock).** By GB4, $`\alpha \wedge d\alpha = \alpha \wedge \Omega`$,
  since $`\alpha \wedge \alpha = 0`$. It vanishes exactly when the clock's simultaneity is
  integrable, and for a free congruence it is carried along
  ($`L_X \alpha = 0`$ and $`L_X d\alpha = 0`$), like Scotti's helicity (42). What does its integral
  measure for a rotating congruence, and how does it relate to the clock circulation of CS6?
- **CM-SP3 (baroclinic flow).** Can a baroclinic fluid be given one action form on a larger
  space, with the state variables or potentials for them as extra coordinates? Variational
  principles of this kind, with Clebsch-type potentials, are attributed to Seliger and Whitham
  (1968); not read. Souriau would ask a different question: his Lagrange form needs no
  potential, its kernel is the motion even when it is not closed, and closedness is a separate
  law ([`souriau.md`](souriau.md), SO1). Is the baroclinic Lagrange form closed on some larger
  evolution space?
- **CM-SP4 (a discrete clock).** On a space-time mesh, which parts of the grammar of a body are
  exact? The clock $`\alpha`$ as a 1-cochain, $`d\alpha`$ and every clock circulation are exact.
  The acceleration form $`a = \iota_X d\alpha`$ and the split $`d\alpha = \alpha \wedge a + \Omega`$
  use the contraction and the wedge product, which in DEC satisfy their rules only for closed
  forms. Is the helicity $`\alpha \wedge d\alpha`$ of CM-SP2 exact on a mesh, given that
  $`d\alpha`$ is closed (their Lemma 8.3 makes the wedge associative for closed forms)?

---

## 15. Verification

`PYTHONPATH=src python3 -u src/verify_cartan_mechanics.py` runs 45 exact checks with SymPy
1.14.0 and prints `CHECKS 45` and `FAILURES []` (run 5 December 2026, a few seconds).

| Part | Section | What is checked |
|---|---|---|
| 1 | §3 | the variation formula for a general 1-form and curve family; reparametrisation invariance |
| 2 | §3-4 | rank of $`d\theta`$ (one and two degrees of freedom); Hamilton's equations solved from the kernel; $`\theta(X)`$; $`L_X \theta = d(\theta X)`$ |
| 3 | §5 | the Lagrangian form: $`\dot q = v`$ forced by $`L_{vv} \ne 0`$; Euler–Lagrange; $`\theta_L(X) = L`$ |
| 4 | §6 | oscillator flow; determinant 1; $`L_X d\theta = 0`$ |
| 5 | §7 | energy for the static oscillator; the time-varying spring; the identity |
| 6 | §8 | $`\iota_u d\alpha = -g(\dot u, \cdot)/c^2`$ for a general normalised field |
| 7 | §8-9 | Euler's equation; $`L_X d\theta = d(\iota_X d\theta)`$; the Newtonian limit of $`-mc^2\alpha`$ |
| 8 | §10 | Scotti's Theorem II for 1-forms and $`L_X dt = 0`$; his (30) as the spatial part of $`\iota_X d\theta = 0`$ for a barotropic fluid, with a time-dependent potential |
| 9 | §11 | on a triangulated square, $`d \circ d = 0`$ and discrete Stokes as exact identities; Störmer–Verlet as the discrete Euler–Lagrange equation; its step has determinant 1 for every potential; the RK4 determinant on the oscillator |

`PYTHONPATH=src python3 -u src/cartan_integral_invariant.py` draws the figure and first prints
the loop areas quoted in §6 (numerical: RK4 with step 0.001).
`PYTHONPATH=src python3 -u src/cartan_discrete_numerics.py` prints the comparison of §11
(numerical: Verlet and RK4, step 0.1, $`10^4`$ steps; run 5 December 2026).

**Lean.** [`lean/Oziewicz/CartanMechanics.lean`](../lean/Oziewicz/CartanMechanics.lean).
The setting is that of `Oziewicz.Acceleration`: derivations $`X, Y, Z`$ of any commutative
algebra $`A`$ over any commutative ring, with their commutator as bracket. A 1-form is a
function from derivations to $`A`$ and a 2-form a function of two derivations, given by the
invariant formulas of §2; additivity is assumed only where stated.

| Theorem | Statement in words |
|---|---|
| `cartan_one` | $`(L_X \theta)(Y) = d\theta(X, Y) + Y(\theta X)`$ for any function $`\theta`$ (§2) |
| `motion_iff` | $`\iota_X d\theta = 0`$ if and only if $`L_X \theta = d(\theta X)`$ (§3) |
| `cartan_two` | $`L_X \omega = \iota_X d\omega + d(\iota_X \omega)`$ for an antisymmetric 2-form $`\omega`$ |
| `d1_skew`, `dd_zero` | for additive $`\theta`$: $`d\theta`$ is antisymmetric and $`d(d\theta) = 0`$ (by the commutator rule and the Jacobi identity) |
| `kelvin`, `kelvin_of_motion` | for additive $`\theta`$: $`L_X d\theta = d(\iota_X d\theta)`$; so $`\iota_X d\theta = 0`$ gives $`L_X d\theta = 0`$ (§§6, 9) |
| `clock_accel` | if $`\alpha(X) = 1`$ then $`L_X \alpha = \iota_X d\alpha`$ (CM-SP1, GB4) |
| `accel_self`, `accel_multiple_clock` | for additive $`\alpha`$ with $`\alpha(X) = 1`$: $`d\alpha(X, X) = 0`$, and if $`L_X \alpha = f\alpha`$ then $`L_X \alpha = 0`$ (CM-SP1) |
| `lie1_eq_lieForm`, `d1_eq_dForm` | for linear forms these are `Acceleration.lieForm` and `DeGroot.dForm` |

Build record: `lean_build` of commit `b07cb90` (branch `claude/cartan-lean`), Lean 4.36.0
with Mathlib v4.36.0, 5 December 2026, status `ok` ("Build completed successfully (3910
jobs)"; only the "consider adding `module`" warnings), log `20261205-122821-build-oziewicz`.
`#print axioms` (run `20261205-122835-cm-axioms-b07cb90`): every theorem uses at most
`propext`, `Classical.choice` and `Quot.sound`. CI does not build Lean.

---

## References

- É. Cartan, *Leçons sur les invariants intégraux* (Hermann, Paris, 1922). The origin of the
  theory and of the name. Not read for this tutorial.
- V. I. Arnold, *Mathematical Methods of Classical Mechanics*, 2nd ed. (Springer, New York,
  1989), chapter 9, §44, "The integral invariant of Poincaré–Cartan",
  [doi:10.1007/978-1-4757-2063-1](https://doi.org/10.1007/978-1-4757-2063-1). The vortex-line
  picture of §1 is his. Section title and pages as cited by others; not re-read.
- J.-M. Souriau, *Structure des systèmes dynamiques* (Dunod, Paris, 1970); English
  translation *Structure of Dynamical Systems: A Symplectic View of Physics* (Birkhäuser,
  Boston, 1997), [doi:10.1007/978-1-4612-0281-3](https://doi.org/10.1007/978-1-4612-0281-3).
  Mechanics on the evolution space with a closed 2-form whose kernel gives the motions,
  including the relativistic particle (14.4). Read in translation for
  [`souriau.md`](souriau.md), 5 December 2026.
- A. Scotti, "Fluid dynamics in the spirit of Cartan: a coordinate-free formulation for an
  inviscid fluid in inertial and non-inertial frames",
  [arXiv:1607.06437](https://arxiv.org/abs/1607.06437) (2016). Read (version 3) for §10;
  publication status not checked.
- M. Desbrun, A. N. Hirani, M. Leok and J. E. Marsden, "Discrete exterior calculus",
  [arXiv:math/0508341](https://arxiv.org/abs/math/0508341) (2005). Read for §11; journal
  publication not checked.
- S. Elcott, Y. Tong, E. Kanso, P. Schröder and M. Desbrun, "Stable, circulation-preserving,
  simplicial fluids", *ACM Trans. Graph.* 26 (1) (2007) 4. Abstract only.
- J. E. Marsden and M. West, "Discrete mechanics and variational integrators", *Acta Numerica*
  10 (2001) 357-514, [doi:10.1017/S096249290100006X](https://doi.org/10.1017/S096249290100006X).
  Abstract and table of contents only.
- In the repository: [`degroot_suttorp.md`](degroot_suttorp.md) (DS9: Noether in this form,
  proved in Lean), [`lie_acceleration.md`](lie_acceleration.md) (LA2, LA3, LA5, LA8),
  [`grammar_of_a_body.md`](../analysis/grammar_of_a_body.md) (GB4, and GB5 on Kiehn's reading of
  Cartan's formula), [`clock_centre.md`](../analysis/clock_centre.md) (CS6).
