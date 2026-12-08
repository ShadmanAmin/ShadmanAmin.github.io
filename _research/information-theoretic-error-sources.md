---
title: Information Theoretic Breakdown of Error Sources
subtitle: "Why a coarse ET map is wrong, term by term: what the energy balance does to sub-pixel variance and covariance, and how much of the lost detail entropy, mutual information and cross-entropy say we could ever get back."
description: "A full derivation, from the surface energy balance to mutual information and cross-entropy, of how sub-pixel land surface temperature and NDVI variance and covariance turn into evapotranspiration aggregation error."
year: 2026
status: Working notes
math: true
cover: /assets/img/covers/landscapeview3.jpg
thumb: /assets/img/cards/landscapeview3.jpg
cover_alt: Oak woodland and grassland at the Dangermond Preserve, California
role: Author (derivations for the ET heterogeneity and synthetic raster information studies)
stack: [Information theory, Surface energy balance, Python, Monte Carlo]
---

When we run an ET model on a 1 km pixel and ask it about a surface that
doesn't exist: one temperature, one greenness, one canopy, where the ground
actually has shaded crowns at 25 °C and bare soil at 55 °C. The answer comes
out wrong, and it is wrong in a way we can analyze it. Here I do it in two
ways. The first is the physics, where the error is a **Jensen
gap**: a curved model fed the mean of its inputs doesn't return the mean of
its outputs, and the size of the gap is set by the sub-pixel **variances and
covariance** of land surface temperature (LST) and vegetation. The second is
information theory, where the same sub-pixel variance becomes **bits**: how
much of the 1 m temperature field a coarse pixel keeps, how much a 1 m NDVI
map could put back, how much is gone for good, and how much a bell-curve
assumption costs.

{% raw %}

I derive everything from first principles to maintain the
cross-field communication, something I have always struggled with.
I aim for rather redundant explanations so that an ET modeller who has
never opened an information theory book can follow each step, and an
information theorist who has never computed an aerodynamic resistance can follow the
physics. Equations are numbered; the closed forms in Sections 2 to 5 were
checked by Monte Carlo (Section 7).

**Contents**

1. [From the first law to five ET models](#1-from-the-first-law-to-five-et-models)
2. [Aggregation error as a Jensen gap](#2-aggregation-error-as-a-jensen-gap)
3. [Entropy and mutual information: the information budget](#3-entropy-and-mutual-information-the-information-budget)
4. [Cross-entropy and the cost of the wrong shape](#4-cross-entropy-and-the-cost-of-the-wrong-shape)
5. [Transfer divergence: when a relation moves between scenes](#5-transfer-divergence-when-a-relation-moves-between-scenes)
6. [Summary: one table of error sources](#6-summary-one-table-of-error-sources)
7. [How the closed forms were checked](#7-how-the-closed-forms-were-checked)
8. [References](#8-references)

### Notation

| Symbol | Meaning | Units |
|---|---|---|
| $$T$$ | land surface (radiometric) temperature, LST, of a 1 m cell | K or °C |
| $$V$$ | vegetation state of a 1 m cell: NDVI, or LAI where a model reads LAI | –, m² m⁻² |
| $$P$$ | a coarse pixel (30 m, 70 m, 250 m, 1 km) made of $$n$$ cells $$i \in P$$ | – |
| $$\bar T_P,\ \bar V_P$$ | block (arithmetic) mean over the cells of pixel $$P$$ | as $$T$$, $$V$$ |
| $$T_c$$ | the coarse field on the fine grid: every cell carries its pixel's $$\bar T_P$$ | as $$T$$ |
| $$\sigma_T^2,\ \sigma_V^2,\ C_{TV}$$ | scene variance of $$T$$, of $$V$$, and their covariance | K², –, K |
| $$\sigma_{T,P}^2,\ \sigma_{V,P}^2,\ C_{TV,P}$$ | the same moments *within* pixel $$P$$ (divisor $$n$$) | K², –, K |
| $$f$$ | within-pixel share of the LST variance, Eq. (2.4) | – |
| $$F(T,V)$$ | an ET model: latent heat flux LE as a function of the surface state, with the meteorology held fixed | W m⁻² |
| $$H(\cdot),\ h(\cdot)$$ | discrete (Shannon) and differential entropy | bits |
| $$I(\cdot\,;\cdot),\ D(\cdot\Vert\cdot)$$ | mutual information, Kullback–Leibler divergence | bits |
| $$Q = R_n - G$$ | available energy | W m⁻² |

Apologies for using a few letters unavoidably twice, as in their own fields: $$H$$ is
sensible heat in Section 1 and entropy from Section 3 on; $$\sigma$$ alone
is the Stefan–Boltzmann constant, $$\sigma$$ with a subscript a standard
deviation; $$\alpha$$ is albedo, $$\alpha_{PT}$$ the Priestley–Taylor
coefficient. Mode A and Mode B are the two runs of Section 2.1; scenes $$A$$
and $$B$$ in Section 5 are a training and a target scene.

All information quantities use $$\log_2$$, so they are in bits; divide a
natural-log (nat) value by $$\ln 2$$ to get bits. LE converts to ET with
$$\mathrm{ET} = \mathrm{LE}/\lambda$$, $$\lambda \approx 2.45\ \mathrm{MJ\,kg^{-1}}$$,
so 1 mm d⁻¹ is about 28.4 W m⁻² as a 24-hour mean.

---

## 1. From the first law to five ET models

The point of this section is not to re-teach micrometeorology but to show,
for each model, *where the non-linearity lives*. Non-linearity in $$T$$ or $$V$$ is
what turns sub-pixel variance into aggregation error (Section 2), so it is
worth knowing exactly which terms affect it.

### 1.1 The surface energy balance

Take a thin control volume around the land surface, thin enough that it
stores no heat. The first law of thermodynamics for it, written as fluxes
per unit area (positive towards the surface for radiation, away from it for
the turbulent and ground fluxes), is

$$
R_n = G + H + \mathrm{LE}, \tag{1.1}
$$

with $$R_n$$ the net radiation, $$G$$ the ground heat flux, $$H$$ the
sensible heat flux and LE the latent heat flux, the energy carried away by
evaporating water. Canopy heat storage and photosynthesis (a few W m⁻²) are
neglected, as in all five models. Every model below is a different way of
closing Eq. (1.1) with one more equation for $$H$$ or LE.

### 1.2 Radiation: Stefan–Boltzmann and Kirchhoff

A body at temperature $$T$$ (in kelvin) with emissivity $$\varepsilon$$ emits
$$\varepsilon\sigma T^4$$, with $$\sigma = 5.670\times10^{-8}\ \mathrm{W\,m^{-2}\,K^{-4}}$$
(Stefan–Boltzmann, the integral of Planck's law over wavelength).
Kirchhoff's law makes a grey surface absorb the fraction $$\varepsilon$$ of
the longwave it receives. The surface balance of shortwave (albedo $$\alpha$$)
and longwave is then

$$
R_n = (1-\alpha)\,S_\downarrow + \varepsilon_s L_\downarrow - \varepsilon_s \sigma T_s^4 .
$$

The harmonised net radiation used by PT-JPL, MOD16, TSEB-PT and SEBAL in
these studies (Verma et al., 2016, Eq. 1) drops the $$\varepsilon_s$$ on the
incoming longwave, i.e. it leaves out the reflected part
$$(1-\varepsilon_s)L_\downarrow$$, a few percent of $$L_\downarrow$$:

$$
\begin{gathered}
R_n = \max\!\Big[(1-\alpha)S_\downarrow + \varepsilon_a\sigma T_a^4 - \varepsilon_s(V)\,\sigma T_s^4,\ 0\Big],\\
\varepsilon_s(V) = 0.95 + 0.04\,\mathrm{NDVI}\ \ (\text{clipped to }0.90\text{–}0.99).
\end{gathered} \tag{1.2}
$$

The clear-sky atmospheric emissivity is Prata's (1996) fit, with $$e_a$$ the
vapour pressure in Pa and $$T_a$$ in K:

$$
\xi = 0.465\,\frac{e_a}{T_a},\qquad \varepsilon_a = 1-(1+\xi)\exp\!\left(-\sqrt{1.2+3\xi}\right).
$$

**Where the non-linearity lives.** $$T_s$$ enters only through $$T_s^4$$, and
NDVI enters through the emissivity. Differentiating Eq. (1.2) inside its
positive branch:

$$
\frac{\partial R_n}{\partial T_s} = -4\varepsilon_s\sigma T_s^3,\qquad
\frac{\partial^2 R_n}{\partial T_s^2} = -12\,\varepsilon_s\sigma T_s^2,\qquad
\frac{\partial^2 R_n}{\partial T_s\,\partial\,\mathrm{NDVI}} = -4(0.04)\,\sigma T_s^3 . \tag{1.3}
$$

At $$T_s = 310$$ K and $$\varepsilon_s = 0.97$$ these are −6.55 W m⁻² K⁻¹,
−0.0634 W m⁻² K⁻² and −0.270 W m⁻² K⁻¹ per unit NDVI. We need to keep the second
number in mind: it is small, and Section 2 shows why that makes radiation a
minor source of aggregation error.

One more consequence of $$T^4$$: a pixel's radiometric temperature is the
fourth-root mean of its cells, not the arithmetic mean. For a Gaussian
spread, $$\langle T^4\rangle^{1/4} - \bar T \approx \tfrac{3}{2}\sigma_T^2/\bar T$$,
which is 0.04 K for $$\sigma_T = 3$$ K at 310 K. Mode A in these studies
uses the arithmetic block mean, so this is a statement about sensors, not
about the bias reported below.

### 1.3 Sensible heat: from flux–gradient to a bulk resistance

In the surface layer the turbulent flux of heat is written with an eddy
diffusivity $$K_h$$ (K-theory): $$H = -\rho c_p K_h\,\partial\theta/\partial z$$.
With $$K_h = \kappa u_* (z-d)$$ in neutral conditions (von Kármán constant
$$\kappa = 0.41$$, friction velocity $$u_*$$, displacement height $$d$$) the
temperature profile is logarithmic. Integrating from the aerodynamic surface
($$z = d + z_{0h}$$) to the measurement height $$z$$, and using the log wind
profile $$u_* = \kappa u/\ln[(z-d)/z_{0m}]$$, gives a single resistance:

$$
H = \rho c_p\,\frac{T_s - T_a}{r_{ah}},\qquad
r_{ah} = \frac{\ln\!\big[(z-d)/z_{0m}\big]\,\ln\!\big[(z-d)/z_{0h}\big]}{\kappa^2 u}. \tag{1.4}
$$

Monin–Obukhov stability functions add $$\psi$$ corrections to both logs
(TSEB-PT iterates them; SEBAL here uses one neutral pass). $$\rho c_p$$ is
about 1200 J m⁻³ K⁻¹ near sea level.

### 1.4 Water vapour: the psychrometric constant and Clausius–Clapeyron

Treating dry air and vapour as ideal gases, The specific humidity is
$$q \approx \epsilon\,e/P$$ with $$\epsilon = M_w/M_d = 0.622$$. The vapour
analogue of Eq. (1.4) is $$E = \rho\,(q_s - q_a)/r$$; multiplying by
$$\lambda$$ and substituting $$q$$:

$$
\mathrm{LE} = \frac{\rho c_p}{\gamma}\,\frac{e_s - e_a}{r},\qquad
\gamma \equiv \frac{c_p P}{\epsilon\,\lambda}\ \ (\approx 67\ \mathrm{Pa\,K^{-1}}\text{ at sea level}). \tag{1.5}
$$

The saturation vapour pressure over a wet surface follows the
Clausius–Clapeyron equation, the slope of the liquid–vapour coexistence curve
for an ideal-gas vapour with a negligible liquid volume:

$$
\frac{d e^*}{dT} = \frac{\lambda\,e^*}{R_v T^2}
\quad\Longrightarrow\quad
e^*(T) \approx 611\,\exp\!\left(\frac{17.27\,T}{T+237.3}\right)\ \mathrm{Pa}\ \ (T\text{ in °C}), \tag{1.6}
$$

the second form being the Tetens-type fit (Allen et al., 1998; the model
code here uses 237.7 in the denominator). The slope used below is
$$\Delta = de^*/dT$$, about 145 Pa K⁻¹ at 20 °C and 395 Pa K⁻¹ at 40 °C.
$$e^*$$ is strongly convex in $$T$$: $$d^2e^*/dT^2 > 0$$. It would be a
large source of aggregation error if it were evaluated at the surface
temperature; in every model here it is evaluated at the air temperature,
which is uniform over the scene, so it sets the level of LE but adds
nothing to the sub-pixel error.

### 1.5 Penman–Monteith (MOD16)

For a canopy, vapour leaves through stomata (surface resistance $$r_s$$) and
then the air ($$r_a$$), so $$r = r_a + r_s$$ in Eq. (1.5), while heat sees only
$$r_a$$. Write the available energy $$Q = R_n - G$$ and the vapour pressure
deficit $$\mathrm{VPD} = e^*(T_a) - e_a$$. Penman's (1948) step is to linearise $$e^*$$ about the
air temperature, $$e^*(T_s) \approx e^*(T_a) + \Delta\,(T_s - T_a)$$, and
eliminate the unknown surface temperature with Eq. (1.4):
$$T_s - T_a = H r_a/(\rho c_p) = (Q - \mathrm{LE})\,r_a/(\rho c_p)$$.
Substituting into Eq. (1.5),

$$
\mathrm{LE}\,\frac{\gamma\,(r_a + r_s)}{\rho c_p} = \mathrm{VPD} + \frac{\Delta\,r_a\,(Q-\mathrm{LE})}{\rho c_p}
\quad\Longrightarrow\quad
\mathrm{LE} = \frac{\Delta Q + \rho c_p\,\mathrm{VPD} / r_a}{\Delta + \gamma\,(1 + r_s/r_a)} . \tag{1.7}
$$

MOD16 (Monteith, 1965; Mu et al., 2011) applies Eq. (1.7) separately to the wet canopy, the
transpiring canopy and the soil, with $$r_s$$ built from a biome maximum
conductance, Tmin and VPD ramps, and LAI. In these studies LAI and the cover
fraction come from NDVI:

$$
\mathrm{FVC} = \mathrm{clip}\!\left(\frac{\mathrm{NDVI}-0.04}{0.52-0.04},\,0,\,1\right),\qquad
\mathrm{LAI} = -\frac{\ln\!\big(1 - (\mathrm{NDVI}-0.05)\big)}{0.5} . \tag{1.8}
$$

In the code NDVI is first clipped to 0.01–0.95, $$\mathrm{NDVI}-0.05$$
(fIPAR) to 0–1 and LAI to 0–10, which keeps Eq. (1.8) finite.

**Where the non-linearity lives.** LE is concave and saturating in the canopy
conductance $$g_s = 1/r_s$$; LAI is convex in NDVI
($$d^2\mathrm{LAI}/d\,\mathrm{NDVI}^2 = 2/(1.05-\mathrm{NDVI})^2 > 0$$); FVC is
piecewise linear with kinks at NDVI 0.04 and 0.52; and $$T_s$$ enters only
through $$R_n$$. The vegetation terms, not the temperature terms, dominate.

### 1.6 Priestley–Taylor (PT-JPL, and the canopy of TSEB-PT)

Over a large, uniformly wet surface the air saturates downwind, $$\mathrm{VPD} \to 0$$,
and with $$r_s \to 0$$ Eq. (1.7) collapses to the equilibrium rate
$$\mathrm{LE}_{eq} = \Delta Q/(\Delta+\gamma)$$. Priestley and Taylor (1972)
found real, well-watered surfaces evaporate about 26 % faster, because
entrainment of dry air keeps $$\mathrm{VPD} > 0$$:

$$
\mathrm{LE}_{PT} = \alpha_{PT}\,\frac{\Delta}{\Delta+\gamma}\,(R_n - G),\qquad \alpha_{PT}\approx 1.26 . \tag{1.9}
$$

PT-JPL (Fisher et al., 2008) multiplies Eq. (1.9) by constraint factors
between 0 and 1 for green cover, temperature, moisture and wetness
($$f_g$$, $$f_T$$, $$f_M$$, $$f_{wet}$$), split into canopy, soil and
interception. In these studies $$f_T = f_M = 1$$ by construction, so the
remaining shape comes from NDVI through SAVI, fAPAR and fIPAR (clipped
linear functions), the ratio $$f_g = \mathrm{fAPAR}/\mathrm{fIPAR}$$, the
exponential soil share of $$R_n$$ (through LAI), and from $$R_n$$ itself. Since $$\Delta/(\Delta+\gamma)$$ depends
only on $$T_a$$, which is uniform, PT-JPL is linear in $$R_n - G$$ and
inherits $$T_s$$ non-linearity only through Eq. (1.3).

### 1.7 Contextual models: SSEBop and SEBAL

**SSEBop** (Senay, 2018) bounds each pixel between a cold limit $$T_{cold}$$ (where
$$H \approx 0$$, so LE ≈ $$Q$$) and a hot limit (where LE = 0, so
$$H = Q$$). Applying Eq. (1.4) at the hot limit with the same $$r_{ah}$$ and
$$Q$$ everywhere gives the hot–cold temperature difference

$$
dT = \frac{Q\,r_{ah}}{\rho c_p},
$$

and for any pixel in between, $$H = \rho c_p (T_s - T_{cold})/r_{ah}$$, so the
evaporative fraction is

$$
\mathrm{ETf} = 1 - \frac{H}{Q} = \frac{T_{cold} + dT - T_s}{dT},\qquad
\mathrm{ET} = \mathrm{clip}(\mathrm{ETf},\,0,\,1.05)\cdot k\,\mathrm{ET}_r . \tag{1.10}
$$

With $$T_{cold}$$ fixed for the scene (the FANO, "forcing and normalizing
operation", form of Senay et al., 2023,
$$T_{cold} = \langle T_s\rangle - 1.25\,dT\,(0.9-\langle\mathrm{NDVI}\rangle)$$ on
scene means), **SSEBop is exactly linear in $$T_s$$**. Its second derivative
is zero, so its only aggregation error comes from the clip. Two caveats on
Eq. (1.10): operational SSEBop reads ETf as a fraction of the reference ET
$$\mathrm{ET}_r$$ (scaled by $$k$$), on the assumption that the cold limit
evaporates at the reference rate, which is not quite the fraction of
$$Q$$ derived above; and in the studies $$dT$$ is a per-scene constant
read from Senay's climatological rasters, not computed from $$Q$$ and
$$r_{ah}$$. Neither changes the linearity in $$T_s$$.

**SEBAL** (Bastiaanssen et al., 1998) calibrates $$dT = a + bT_s$$ on a cold and a hot anchor and closes
LE = $$R_n - G - H$$ with $$H = \rho c_p(a+bT_s)/r_{ah}$$. With fixed
anchors and a fixed roughness this is linear in $$T_s$$ apart from $$R_n$$,
$$G$$ and the clip at LE ≥ 0.

### 1.8 Two-source mixing (TSEB-PT)

TSEB (Norman et al., 1995) splits the radiometric temperature into canopy
and soil by the fraction of the view filled by canopy:

$$
T_{rad}^4 = f_\theta\,T_{canopy}^4 + (1-f_\theta)\,T_{soil}^4,\qquad
f_\theta = 1 - \exp\!\left(\frac{-0.5\,\Omega\,\mathrm{LAI}}{\cos\theta_v}\right), \tag{1.11}
$$

starts the canopy at the Priestley–Taylor rate of Eq. (1.9) on the canopy
share of $$R_n$$, gets $$T_{canopy}$$ from the canopy $$H$$, solves
Eq. (1.11) for $$T_{soil}$$, and closes the soil balance; if soil LE comes
out negative, $$\alpha_{PT}$$ is stepped down. **Where the non-linearity lives:**
the exponential in LAI, the quartic mixing, the resistances, the
$$\alpha_{PT}$$ loop, and a hard switch to a bare-soil branch at
$$f_\theta \le 0.1$$, which makes ET jump by about 1.15 mm d⁻¹ in the
TSEB-PT implementation of the synthetic raster study (measured there under
its placeholder NDVI-to-LAI mapping). The $$f_\theta$$ form follows Kustas
and Norman (1999).

### 1.9 The common form

With the meteorology held uniform over a scene (one $$T_a$$, $$u$$,
$$e_a$$, $$P$$, $$S_\downarrow$$ per scene, as in both studies), every model
reduces to

$$
\mathrm{LE}_i = F(T_i, V_i;\ \mathbf m), \tag{1.12}
$$

a deterministic, non-linear function of the cell's surface state, with the
meteorology $$\mathbf m$$ as fixed parameters. From here on I drop
$$\mathbf m$$. The whole problem of aggregation error is what
Eq. (1.12) does to a *distribution* of $$(T,V)$$ inside a pixel.

| Model | Linear in $$T_s$$? | Main non-linearity | Hard thresholds |
|---|---|---|---|
| PT-JPL | through $$R_n$$ only ($$T_s^4$$, weak) | clipped fAPAR, fIPAR, SAVI; the ratio $$f_g$$; exponential soil share of $$R_n$$ | clips at 0 and 1 |
| MOD16 | through $$R_n$$ only | conductance saturation, convex LAI(NDVI), FVC kinks | FVC clip, $$R_n \ge 0$$ |
| SSEBop | exactly linear (fixed $$T_{cold}$$) | none | ETf clip at 0 and 1.05 |
| SEBAL | linear except $$R_n$$, $$G$$ | $$R_n$$, $$G(T_s,\alpha,\mathrm{NDVI})$$ | LE ≥ 0 |
| TSEB-PT | no | exponential $$f_\theta$$(LAI), quartic mixing, resistances | bare-soil switch at $$f_\theta = 0.1$$, $$\alpha_{PT}$$ loop |

---

## 2. Aggregation error as a Jensen gap

### 2.1 Mode A and Mode B

For a coarse pixel $$P$$, the "truth" (Mode B) is the model run on every
1 m cell, with the flux averaged afterwards; the coarse product (Mode A) is
the model run once on the averaged inputs:

$$
B_P = \frac1n\sum_{i\in P} F(T_i, V_i),\qquad
A_P = F(\bar T_P, \bar V_P),\qquad
\text{bias} = 100\,\frac{\langle A_P\rangle - \langle B_P\rangle}{\langle B_P\rangle}\ \%. \tag{2.1}
$$

Fluxes average linearly (Raupach and Finnigan, 1995), so $$B_P$$ is the
right pixel flux. $$A_P \ne B_P$$ whenever $$F$$ is not linear: this is
Jensen's (1906) inequality, $$F(\mathbb E X) \ge \mathbb E F(X)$$ for concave
$$F$$ and the reverse for convex $$F$$.

### 2.2 Splitting variance and covariance across scales

Let the cells of a scene be indexed by pixel. The **law of total variance**
splits the scene variance into a within-pixel and a between-pixel part:

$$
\sigma_T^2 = \underbrace{\big\langle \sigma_{T,P}^2 \big\rangle_P}_{\text{within}}
+ \underbrace{\mathrm{Var}_P\big(\bar T_P\big)}_{\text{between}}, \tag{2.2}
$$

and the same algebra on the product $$(T-\mu_T)(V-\mu_V)$$ gives the **law
of total covariance**:

$$
C_{TV} = \big\langle C_{TV,P}\big\rangle_P + \mathrm{Cov}_P\big(\bar T_P, \bar V_P\big). \tag{2.3}
$$

Proof of Eq. (2.2): write $$T_i - \mu = (T_i - \bar T_P) + (\bar T_P - \mu)$$,
square, and average; the cross term vanishes because
$$\sum_{i\in P}(T_i - \bar T_P) = 0$$ inside every pixel. Eq. (2.3) is the same
argument with two variables. The **within-pixel share of the LST variance**,
the heterogeneity metric of both studies, is

$$
f = \frac{\big\langle \sigma_{T,P}^2\big\rangle_P}{\sigma_T^2}\ \in [0,1], \tag{2.4}
$$

with $$f_V$$ and $$f_{TV} = \langle C_{TV,P}\rangle/C_{TV}$$ defined the same
way. $$f$$ falls from 1 (pixel = scene) towards 0 (pixel = cell). Only the
within part is invisible to Mode A, and Section 2.3 shows that it is the
within part, not the scene variance, that sets the bias.

### 2.3 The second-order (delta-method) expansion

Expand $$F$$ around the pixel mean $$\boldsymbol\mu_P = (\bar T_P, \bar V_P)$$
with Taylor's theorem and an integral remainder. Write
$$\mathbf x_i = (T_i, V_i)$$ and $$\boldsymbol\delta_i = \mathbf x_i - \boldsymbol\mu_P$$:

$$
F(\mathbf x_i) = F(\boldsymbol\mu_P) + \nabla F^{\top}\boldsymbol\delta_i
+ \tfrac12\,\boldsymbol\delta_i^{\top}\,\mathbf H\,\boldsymbol\delta_i + R_3(\boldsymbol\delta_i),
\qquad
\mathbf H = \begin{pmatrix} F_{TT} & F_{TV}\\ F_{TV} & F_{VV}\end{pmatrix}.
$$

Average over the cells of $$P$$. The linear term averages to zero exactly
(the $$\boldsymbol\delta_i$$ sum to zero), and the quadratic term averages to
$$\tfrac12\mathrm{tr}(\mathbf H\boldsymbol\Sigma_P)$$, where
$$\boldsymbol\Sigma_P$$ is the within-pixel covariance matrix. So

$$
\boxed{\;A_P - B_P = -\tfrac12\Big[F_{TT}\,\sigma_{T,P}^2 + 2F_{TV}\,C_{TV,P} + F_{VV}\,\sigma_{V,P}^2\Big] - \langle R_3\rangle_P\;} \tag{2.5}
$$

with the derivatives taken at the pixel mean. This is the core result, and
it reads term by term:

* **Temperature variance term** $$-\tfrac12 F_{TT}\sigma_{T,P}^2$$: zero for a
  model linear in $$T$$ (SSEBop, Eq. 1.10), small when $$T$$ enters only
  through $$T^4$$ (Eq. 1.3).
* **Vegetation variance term** $$-\tfrac12 F_{VV}\sigma_{V,P}^2$$: carries the
  saturating and convex vegetation transforms (Eq. 1.8, 1.11).
* **Covariance term** $$-F_{TV}C_{TV,P}$$: the only place where the *pairing*
  of hot and green cells matters. Cool cells are usually green, so
  $$C_{TV,P} < 0$$ and the sign of this term is the sign of $$F_{TV}$$.
* **Remainder** $$\langle R_3\rangle_P$$: third and higher moments (skewness,
  bimodality). For an $$F$$ with bounded third derivatives,
  $$\lvert\langle R_3\rangle\rvert \le \tfrac16 M_3\,\langle\lVert\boldsymbol\delta\rVert^3\rangle$$,
  so it shrinks faster than the variance terms as pixels get more uniform.
  For a quadratic $$F$$ it is exactly zero and Eq. (2.5) is exact for any
  sub-pixel distribution.

Averaging Eq. (2.5) over the pixels of a scene, and assuming the Hessian
varies slowly between pixels, gives the scene-level bias in terms of the
within-pixel shares of Eq. (2.4):

$$
\langle A\rangle - \langle B\rangle \approx -\tfrac12\Big[F_{TT}\,f\,\sigma_T^2 + 2F_{TV}\,f_{TV}\,C_{TV} + F_{VV}\,f_V\,\sigma_V^2\Big]. \tag{2.6}
$$

This is why $$f$$ is the natural heterogeneity axis: at fixed scene
statistics, the bias scales with the within-pixel fractions of the variances
and the covariance.

### 2.4 The terms, model by model, with numbers

**Radiation, all four $$R_n$$ models.** With Eq. (1.3), the $$R_n$$ part of
Eq. (2.5) is

$$
A_P - B_P\big|_{R_n} = 6\,\varepsilon_s\sigma\bar T^2\,\sigma_{T,P}^2 + 0.16\,\sigma\bar T^3\,C_{TV,P} .
$$

At $$\bar T = 310$$ K, $$\sigma_{T,P} = 3$$ K, $$\sigma_{\mathrm{NDVI},P} = 0.15$$
and a within-pixel correlation of −0.7 ($$C_{TV,P} = -0.315$$ K), the first
term is +0.29 W m⁻² and the second −0.09 W m⁻²: about +0.2 W m⁻² in total,
well under 0.1 % of a midday $$R_n$$ of 500 W m⁻². (For a Gaussian the
$$T^4$$ term is exact with an extra $$3\varepsilon_s\sigma\sigma_{T,P}^4$$,
which is negligible.) **The surface temperature non-linearity of the radiation
budget is too weak to explain a percent-level bias.**

**Vegetation, MOD16 and PT-JPL.** For the LAI rule of Eq. (1.8),
$$\mathrm{LAI}'' = 2/(1.05-\mathrm{NDVI})^2$$, so

$$
\big\langle\mathrm{LAI}\big\rangle_P - \mathrm{LAI}(\overline{\mathrm{NDVI}}_P) \approx \frac{\sigma_{\mathrm{NDVI},P}^2}{(1.05-\overline{\mathrm{NDVI}}_P)^2}.
$$

At a pixel-mean NDVI of 0.5 with a within-pixel standard deviation of 0.2,
Mode A under-reads the mean LAI by about 0.13 (Monte Carlo: 0.16, the rest
being the higher-order terms that grow as NDVI approaches the 1.05 pole). The
sign that reaches LE goes through $$\partial\mathrm{LE}/\partial\mathrm{LAI}$$,
which is positive for the transpiration term, so this term pushes Mode A
low. The talk version tested the split directly with MOD16 on a 1 m UAV
field at 30 m (the illustrative field and forcing of Section 4.4; the
talk's recorded outputs): the block-mean error was −10.5 %; giving the model the 1 m
NDVI with the 30 m LST cut it to −1.4 %, while giving it the 1 m LST with
the 30 m NDVI left it at −10.6 %. Almost all of that error is in the
vegetation terms, as Eq. (1.3) and the convexity above predict. The
studies did not isolate the LAI term on its own.

**Clips (SSEBop, the FVC and fAPAR ramps, $$R_n \ge 0$$, LE ≥ 0).** A clip is
not differentiable, so Eq. (2.5) does not apply, but for a Gaussian the gap
is exact. For $$X \sim \mathcal N(\mu, s^2)$$, integrating against the normal
density ($$\phi$$, $$\Phi$$ its pdf and cdf):

$$
\mathbb E\big[\max(X,0)\big] = \mu\,\Phi(\mu/s) + s\,\phi(\mu/s), \tag{2.7}
$$

so Mode A, which returns $$\max(\mu, 0)$$, misses
$$s\,\phi(\mu/s) - \lvert\mu\rvert\,\Phi(-\lvert\mu\rvert/s)$$, which peaks at
$$s/\sqrt{2\pi} \approx 0.40\,s$$ when the pixel mean sits on the clip. For
SSEBop this is the *only* source of aggregation error; an upper clip at
1.05 is the mirror image.

**Thresholds (TSEB-PT).** A step of size $$J$$ at a threshold $$x_0$$,
$$F = J\,\mathbb 1(x > x_0)$$, has an exact Gaussian gap too: Mode B is
$$J\,\Phi((\mu - x_0)/s)$$ and Mode A is $$J\,\mathbb 1(\mu > x_0)$$, so
$$\lvert A_P - B_P\rvert$$ reaches $$J/2$$ when the pixel mean sits on the
threshold, however small the sub-pixel spread.

### 2.5 The second-order correction (method M2) and why it fails at a jump

Method M2 adds the bracket of Eq. (2.5) back onto Mode A, with the Hessian
estimated by central finite differences at the pixel mean,

$$
\begin{gathered}
F_{TT} \approx \frac{F(\bar T + h_T, \bar V) - 2F(\bar T,\bar V) + F(\bar T - h_T, \bar V)}{h_T^2},\\[4pt]
F_{TV} \approx \frac{F_{++} - F_{+-} - F_{-+} + F_{--}}{4h_T h_V},
\end{gathered}
$$

(with $$F_{\pm\pm} = F(\bar T \pm h_T, \bar V \pm h_V)$$, and $$F_{VV}$$ like
$$F_{TT}$$), steps $$h_T = 0.05$$ °C and $$h_V = 0.002$$, and the within-pixel
moments either true or estimated. It works when $$F$$ is smooth. If a jump
$$J$$ falls inside the stencil, the central difference does not estimate a
derivative at all: with $$F$$ otherwise flat, it returns

$$
\hat F_{VV} = \frac{J}{h_V^2} = \frac{1.15}{0.002^2} \approx 2.9\times10^{5}\ \ (\mathrm{mm\,d^{-1}\ per\ NDVI^2}),
$$

exactly the value recorded for TSEB-PT at its $$f_\theta = 0.1$$ switch. The
"correction" is then $$\tfrac12\hat F_{VV}\sigma_V^2$$, hundreds of times
the flux. Widening the step only helps once $$h$$ is as large as the
sub-pixel spread, at which point it is no longer a derivative. That is the
reason M2 is excluded for TSEB-PT. In the synthetic raster study it is kept for the LST–NDVI trapezoid model, whose edge clips are far enough from most pixel means that the same five step sizes all beat Mode A.

---

## 3. Entropy and mutual information: the information budget

Section 2 says the error is set by the within-pixel moments. The information
budget asks a different question: *how much of the 1 m temperature field
does a coarse pixel still hold, and how much could a 1 m covariate restore?*
The answer is in bits, and for Gaussian fields it is a direct function of
the same variance fractions. The budget is computed on LST only: NDVI is the
covariate it conditions on, not a variable whose own information is
counted.

### 3.1 Entropy, and why bin width matters for H but not for I

For a discrete variable with probabilities $$p_k$$, Shannon's (1948) entropy
is the expected number of yes/no questions needed to pin down its value:

$$
H(X) = -\sum_k p_k \log_2 p_k\quad\text{bits}. \tag{3.1}
$$

For a continuous variable with density $$p(x)$$, the differential entropy is
$$h(X) = -\int p\log_2 p\,dx$$. Binning at width $$\Delta$$ makes
$$p_k \approx p(x_k)\Delta$$, so

$$
H_\Delta(X) \approx h(X) - \log_2\Delta . \tag{3.2}
$$

Halving the bin width adds one bit to $$H$$: entropy measures the field *at
a stated precision* (1 °C here). Mutual information is a difference of two
entropies of the same variable at the same $$\Delta$$, so the
$$\log_2\Delta$$ cancels, and $$I$$ converges to a bin-free value as
$$\Delta \to 0$$. Every budget term below that is an $$I$$ is therefore
resolution-independent in the limit; only $$H$$ and the "lost" term carry
the bin width.

### 3.2 The Gaussian has the largest entropy for its variance

Among all densities with variance $$\sigma^2$$, the Gaussian maximises
$$h$$ (maximise $$-\int p\ln p$$ under normalisation, mean and variance
constraints; the Lagrange condition makes $$\ln p$$ quadratic in $$x$$). Its
entropy is

$$
h_G = \tfrac12\log_2\!\big(2\pi e\,\sigma^2\big). \tag{3.3}
$$

The gap $$\mathcal J(p) = h_G - h(p) \ge 0$$ is the **negentropy**, the information
in the *shape* of $$p$$ beyond its variance. It returns in Section 4.

### 3.3 Mutual information, and the Gaussian formula

The mutual information between $$X$$ and $$Y$$ is how much knowing one
reduces the uncertainty about the other:

$$
I(X;Y) = H(X) - H(X\mid Y) = \sum_{x,y} p(x,y)\log_2\frac{p(x,y)}{p(x)\,p(y)} = D\big(p_{XY}\,\Vert\,p_X p_Y\big). \tag{3.4}
$$

It is zero exactly when $$X$$ and $$Y$$ are independent, symmetric, and never
negative. For jointly Gaussian $$X, Y$$ with correlation $$\rho$$, the
conditional distribution of $$X$$ given $$Y$$ is Gaussian with variance
$$\sigma_X^2(1-\rho^2)$$ whatever the value of $$Y$$. Using Eq. (3.3) twice:

$$
I(X;Y) = \tfrac12\log_2(2\pi e\sigma_X^2) - \tfrac12\log_2\!\big(2\pi e\sigma_X^2(1-\rho^2)\big) = -\tfrac12\log_2\!\big(1-\rho^2\big). \tag{3.5}
$$

A correlation of 0.5 is worth 0.21 bits, 0.9 is worth 1.20 bits, 0.99 is
worth 2.83 bits. In general, $$I \to \infty$$ as $$\lvert\rho\rvert \to 1$$ for
continuous variables; binning caps it at $$H_\Delta$$.

### 3.4 Retained information: what the coarse pixel keeps

Let $$T$$ be the 1 m LST and $$T_c$$ its pixel mean on the fine grid.
Decompose $$T = T_c + \varepsilon$$. Inside each pixel $$\varepsilon$$ averages
to zero, so $$\mathrm{Cov}(T_c, \varepsilon) = 0$$ and (Eq. 2.2)
$$\mathrm{Var}(\varepsilon) = f\sigma_T^2$$,
$$\mathrm{Cov}(T, T_c) = \mathrm{Var}(T_c) = (1-f)\sigma_T^2$$. The squared
correlation between the fine and the coarse field is therefore

$$
\rho^2_{T,T_c} = \frac{\mathrm{Cov}(T,T_c)^2}{\mathrm{Var}(T)\,\mathrm{Var}(T_c)} = 1 - f .
$$

This step is exact. If, in addition, the field is jointly Gaussian, with a
sub-pixel residual that is Gaussian and independent of the pixel mean,
Eq. (3.5) applies:

$$
\boxed{\;\text{retained} = I(T; T_c) = -\tfrac12\log_2 f\;} \tag{3.6}
$$

This is the Gaussian retained-bits metric of the study. A pixel that holds
half the scene variance within it ($$f = 0.5$$) keeps 0.5 bits of the 1 m
field; $$f = 0.1$$ keeps 1.66 bits, $$f = 0.01$$ keeps 3.32 bits. Each
halving of the within-pixel variance buys half a bit. Two caveats are
built into Eq. (3.6):

* **Shape.** For a non-Gaussian field (a bimodal crown/soil mixture, say)
  Eq. (3.6) is a reference value, not the plug-in number; the plug-in
  retained information of Section 3.8 makes no Gaussian assumption.
* **Counting.** $$I(T;T_c) \le H(T_c) \le \log_2 N_{pix}$$: a scene of 25
  one-kilometre pixels cannot retain more than 4.64 bits however uniform each
  pixel is.

### 3.5 Restorable information: what a 1 m covariate can put back

Sharpening methods use a 1 m covariate (NDVI here) to rebuild the sub-pixel
temperature. The information it can add, *beyond what the coarse pixel
already gives*, is the conditional mutual information

$$
\text{restorable} = I(T; V\mid T_c) = H(T\mid T_c) - H(T\mid T_c, V). \tag{3.7}
$$

For a Gaussian field this has a closed form in the variance and covariance
terms of Section 2. Decompose both variables into pixel means and
within-pixel residuals, $$T = T_c + \varepsilon_T$$ and $$V = V_c + \varepsilon_V$$,
with the between-pixel pair $$(T_c, V_c)$$ correlated at $$\rho_b$$, the
within-pixel pair $$(\varepsilon_T, \varepsilon_V)$$ correlated at $$\rho_w$$,
and the two pairs independent. Then:

1. Given $$T_c$$, the temperature residual has variance $$f\sigma_T^2$$ and
   is independent of $$T_c$$.
2. Given $$T_c$$, $$V$$ still contains the part of $$V_c$$ that $$T_c$$ does
   not predict, with variance $$(1-f_V)\sigma_V^2(1-\rho_b^2)$$, plus its own
   residual, with variance $$f_V\sigma_V^2$$. Only the residual covaries with
   $$\varepsilon_T$$, with covariance $$C_{TV}^{w} = \rho_w\sqrt{f f_V}\,\sigma_T\sigma_V$$.
3. The squared partial correlation of $$T$$ and $$V$$ given $$T_c$$ is therefore

$$
\begin{gathered}
\rho^2_{TV\cdot T_c} = \frac{(C_{TV}^{w})^2}{f\sigma_T^2\,\big[f_V\sigma_V^2 + (1-f_V)\sigma_V^2(1-\rho_b^2)\big]}
= \rho_w^2\,\beta,\\[4pt]
\beta = \frac{f_V}{f_V + (1-f_V)(1-\rho_b^2)} \in [0,1],
\end{gathered}
$$

and Eq. (3.5), applied conditionally, gives

$$
\boxed{\;\text{restorable} = I(T;V\mid T_c) = -\tfrac12\log_2\!\big(1 - \rho_w^2\,\beta\big)\;} \tag{3.8}
$$

This is where the **covariance term** shows up in information units. The
restorable information is driven by the *within-pixel* temperature–greenness
correlation $$\rho_w = C_{TV,P}/(\sigma_{T,P}\sigma_{V,P})$$, the very
covariance that enters the Jensen gap through $$F_{TV}C_{TV,P}$$.
$$\beta$$ discounts it for the part of the 1 m NDVI that varies *between*
pixels and is not explained by the coarse temperature: a cell's NDVI value
alone cannot tell a high NDVI pixel from a cell that is greener than its
pixel. A method that also uses the pixel's mean NDVI $$V_c$$, which the
1 m map provides for free, removes that ambiguity:
$$I(T;V\mid T_c, V_c) = -\tfrac12\log_2(1-\rho_w^2)$$, i.e. $$\beta \to 1$$
(0.49 against 0.28 bits in the check field of Section 7). If NDVI has no within-pixel variance
($$f_V \to 0$$) or no within-pixel link to LST ($$\rho_w = 0$$), nothing is
restorable, however strong the scene-level correlation.

### 3.6 The budget identity, the loss, and the ceiling

The chain rule of entropy (Cover and Thomas, 2006, §2.5), applied twice,
$$H(T) = I(T;T_c) + H(T\mid T_c)$$ and
$$H(T\mid T_c) = I(T;V\mid T_c) + H(T\mid T_c,V)$$, splits the entropy of
the 1 m field into three non-negative parts:

$$
\underbrace{H(T)}_{\text{total}} = \underbrace{I(T;T_c)}_{\text{retained}} + \underbrace{I(T;V\mid T_c)}_{\text{restorable}} + \underbrace{H(T\mid T_c,V)}_{\text{lost}} . \tag{3.9}
$$

The check value (synthetic, illustrative) from the synthetic clustered
scene of the study, at the first coarsening step: retained 2.0361 + restorable 0.3406 + lost 1.6150 =
3.9917 bits against $$H = 3.9916$$ bits, the difference being rounding.

The sum of the first two terms is, again by the chain rule, the information
the pair (coarse temperature, fine NDVI) holds about the fine temperature:

$$
\text{ceiling} = \text{retained} + \text{restorable} = I(T;\,T_c, V). \tag{3.10}
$$

It is a ceiling because of the **data-processing inequality**: any
sharpened field $$\hat T = g(T_c, V)$$, linear or not, is a function of
$$(T_c, V)$$, so $$T \to (T_c, V) \to \hat T$$ is a Markov chain and

$$
I(T;\hat T) \le I(T;\,T_c, V). \tag{3.11}
$$

The recovered information $$I(T;\hat T)$$ of each sharpening method (M3
linear, M4 non-linear) is measured against this bound. The bound holds for
any sharpening that maps each cell's own pair $$(T_{c,i}, V_i)$$ to
$$\hat T_i$$, linear or not. It does **not** bind a method that also uses
the NDVI map's block means or neighbourhood (TsHARP-style regressions on
pixel-mean NDVI do): such a method conditions on more than $$(T_c, V)$$,
and in the dispersed synthetic scene of the study (synthetic, illustrative)
the linear sharpener does slightly exceed retained + restorable at the coarsest steps (1.5235
against 1.517–1.520 bits). For those methods the relevant bound is
$$I(T;\,T_c, V, V_c)$$, with $$\beta \to 1$$ in Eq. (3.8).

In the Gaussian model, combining Eqs. (3.6) and (3.8),
$$2^{-2\,\text{ceiling}} = f\,(1-\rho_w^2\beta)$$, and the lost term is the
entropy of the residual that nothing can predict:

$$
\text{lost} \approx \tfrac12\log_2\!\Big(2\pi e\,\sigma_T^2\,f\,(1-\rho_w^2\beta)\Big) - \log_2\Delta . \tag{3.12}
$$

On the right-hand side of Eq. (3.9) it is the only term that depends on
the bin width $$\Delta$$ (the total $$H$$ on the left does too, Eq. 3.2), and
it is valid while $$\Delta$$ is smaller than the residual standard
deviation $$\sigma_T\sqrt{f(1-\rho_w^2\beta)}$$; once $$\Delta$$ exceeds
that, the binned "lost" goes to zero, because the residual fits in one
bin.

### 3.7 From bits back to W m⁻²

The ceiling has a direct flux meaning. In the Gaussian model, the best
possible (minimum mean-square error) sharpening is the conditional mean
$$\hat T = \mathbb E[T\mid T_c,V]$$, and the temperature variance it cannot
explain is

$$
\mathrm{Var}(T\mid T_c, V) = \sigma_T^2\,2^{-2\,I(T;\,T_c,V)} . \tag{3.13}
$$

Run the flux model on $$(\hat T_i, V_i)$$ at 1 m and write the true
temperature as $$T = \hat T + e$$. For the Gaussian conditional mean the
error $$e$$ is independent of $$(\hat T, V)$$, so expanding $$F(\hat T + e, V)$$
around $$(\hat T, V)$$ the first-order term averages to zero, the $$V$$
terms never appear ($$V$$ is used at 1 m), and what remains is

$$
\langle F(\hat T, V)\rangle - \langle F(T,V)\rangle \approx -\tfrac12\,F_{TT}\,\sigma_T^2\,2^{-2\,\text{ceiling}} . \tag{3.14}
$$

**Every bit of ceiling divides the temperature part of the Jensen gap by
four.** Now compare the "control" that runs the model at 1 m on the 1 m
vegetation but the coarse temperature, $$\hat T = T_c$$. Its error
$$e = \varepsilon_T$$ is *not* independent of $$V$$: it covaries with the
vegetation residual. The first-order term then leaves
$$F_{TV}\,\mathrm{Cov}(\varepsilon_T,\varepsilon_V)$$ behind, and

$$
\begin{aligned}
\langle F(T_c, V)\rangle - \langle F(T,V)\rangle &\approx -\tfrac12\,F_{TT}\,f\sigma_T^2 - F_{TV}\,\langle C_{TV,P}\rangle\\
&= -\tfrac12\,F_{TT}\,\sigma_T^2\,2^{-2\,\text{retained}} - F_{TV}\,\langle C_{TV,P}\rangle .
\end{aligned} \tag{3.15}
$$

(The first form is exact for a quadratic $$F$$, Section 7; the second
needs the Gaussian retained bits of Eq. 3.6, not the plug-in value. For a
general smooth $$F$$ both Eq. 3.15 and Eq. 4.5 below are second-order
statements with the Hessian taken at each pixel mean; the independent audit
found them within 10–15 % of Monte Carlo for an exponential–tanh test model,
against under 1 % for Eq. 3.14.) Reading
Eqs. (3.14) and (3.15) side by side gives the flux meaning of the
restorable bits: **using them removes the covariance term completely and
shrinks the temperature term from $$2^{-2\,\text{retained}}$$ to
$$2^{-2\,\text{ceiling}}$$ of the scene variance.** Two consequences for ET
modellers:

* Running the model at 1 m on the 1 m vegetation removes the
  $$F_{VV}$$ term on its own, whatever is done to temperature. For a model
  that is nearly linear in $$T$$ (PT-JPL and MOD16 through $$R_n$$, SSEBop away
  from its clips), $$F_{TT} \approx 0$$ and what the 1 m vegetation leaves
  behind is the covariance term, which only a covariate-aware sharpening
  removes.
* For a model with real temperature non-linearity (TSEB-PT, contextual models
  near their clips), the temperature term matters too, and the restorable
  bits reduce it, but only down to the ceiling (or the larger
$$\beta \to 1$$ bound, for methods that use $$V_c$$).

### 3.8 Estimating the terms from rasters

The studies do not assume Gaussian fields; they estimate every term by
**plug-in** on binned values (LST in 1 °C bins, over −10 to 90 °C in the site runs and from 10 °C in the synthetic tests; the coarse
LST in 0.5 °C bins, NDVI in 0.05 bins), replacing each $$p$$ in Eq. (3.1) by
a relative count. Plug-in entropy is biased low. With $$m$$ occupied bins
and $$N$$ samples (Miller, 1955),

$$
\mathbb E\big[\hat H\big] \approx H - \frac{m-1}{2N\ln 2}, \tag{3.16}
$$

and because $$I = H(X) + H(Y) - H(X,Y)$$, the bias of the plug-in mutual
information is the difference of three such terms (Panzeri and Treves,
1996). It is usually **high**, whenever the joint distribution occupies
more than $$m_X + m_Y - 1$$ cells; it turns low when one variable nearly
determines the other, as the fine and coarse LST do at small pixel sizes:

$$
\begin{aligned}
\mathbb E\big[\hat I(X;Y)\big] - I &\approx \frac{m_{XY} - m_X - m_Y + 1}{2N\ln 2},\\
\mathbb E\big[\hat I(X;Y\mid Z)\big] - I &\approx \sum_z\frac{m_{XY\mid z} - m_{X\mid z} - m_{Y\mid z} + 1}{2N\ln 2} .
\end{aligned} \tag{3.17}
$$

The conditional form shows why the restorable term is the fragile one: it
needs counts in every (coarse temperature bin × fine temperature bin × NDVI
bin) cell, and at small pixel sizes the bias is as large as the signal.
In the talk version the shuffled-NDVI estimate of the bias was 11.5, 14.0
and 12.6 % of $$H$$ at 2, 5 and 10 m pixels, and 5.3 and 2.5 % at 30 and
60 m. Those are plug-in estimates on the summer UAV field of Section 4.4,
with 1 °C fine LST, 0.5 °C coarse LST and 0.05 NDVI bins, one permutation
(seed 0), and $$H \approx 4.64$$ bits. The sample was every valid 1 m cell
of the field. The recorded outputs do not give that count; the 26 complete
30 m blocks imply at least 23,400 cells. One more difference: that budget
conditions on both the 1 m NDVI and its block mean, so its restorable term
is the $$\beta \to 1$$ form of Section 3.5. The
study estimates that floor directly: **permute NDVI** across cells, which
makes the true $$I(T;V_{perm}\mid T_c)$$ zero while keeping the NDVI
marginal, and the plug-in value that remains estimates the bias. Because a
global shuffle also spreads NDVI over more bins within each coarse
temperature bin than the real (coarse-correlated) NDVI occupies, the floor
usually *over*-states the bias, so the corrected ceiling is conservative:

$$
\text{ceiling}^{*} = \text{retained} + \max\!\big(0,\ \text{restorable} - \text{restorable}_{perm}\big). \tag{3.18}
$$

A Miller–Madow correction (adding back Eq. 3.16) is available for every
term. A Kraskov–Stögbauer–Grassberger (2004) $$k$$-nearest-neighbour
estimator, which avoids bins altogether, cross-checks the unconditional
terms (retained, recovered); its conditional form is not implemented, so it
cannot check the restorable term.

---

## 4. Cross-entropy and the cost of the wrong shape

### 4.1 Cross-entropy is entropy plus a penalty

If the true distribution is $$p$$ but values are coded (or predicted) as if
they came from $$q$$, the average cost is the cross-entropy

$$
H(p,q) = -\sum_k p_k\log_2 q_k = \underbrace{-\sum_k p_k\log_2 p_k}_{H(p)} + \underbrace{\sum_k p_k\log_2\frac{p_k}{q_k}}_{D(p\Vert q)} . \tag{4.1}
$$

The first term is the irreducible cost of the field itself; the second, the
Kullback–Leibler (1951) divergence, is the extra paid for using the wrong
model. Gibbs' inequality ($$\ln x \le x - 1$$) makes $$D \ge 0$$, with equality
only when $$q = p$$.

### 4.2 A Gaussian model: mean, spread and shape

Let $$p$$ be the 1 m LST histogram inside a pixel, with mean $$\mu$$ and
variance $$\sigma^2$$, and let the model be any Gaussian $$q = \mathcal N(m, s^2)$$.
Because $$\ln q$$ is a quadratic in $$x$$, its average under $$p$$ depends
only on the first two moments of $$p$$:

$$
-\int p\,\ln q\,dx = \tfrac12\ln(2\pi s^2) + \frac{\sigma^2 + (\mu - m)^2}{2s^2}.
$$

Subtracting $$h(p) = h_G(\sigma) - \mathcal J(p)$$ (Eq. 3.3) gives an exact
three-way split of the divergence (in nats, with $$\mathcal J$$ in nats too; divide everything by $$\ln 2$$ for bits):

$$
\boxed{\;D\big(p\,\Vert\,\mathcal N(m,s^2)\big) = \underbrace{\frac{(\mu-m)^2}{2s^2}}_{\text{mean error}} + \underbrace{\tfrac12\Big[\ln\frac{s^2}{\sigma^2} + \frac{\sigma^2}{s^2} - 1\Big]}_{\text{spread error}} + \underbrace{\mathcal J(p)}_{\text{shape}}\;} \tag{4.2}
$$

The three terms are each non-negative and vanish separately: the first when
the mean is right, the second when the variance is right
($$\ln x \le x - 1$$ again), the third only if the field really is Gaussian.
This is the variance breakdown of the cross-entropy. For a moment-matched
bell curve ($$m = \mu$$, $$s = \sigma$$) only the shape term survives, and the
cross-entropy equals the Gaussian entropy whatever $$p$$ looks like:

$$
H(p, q_G) = h(p) + \mathcal J(p) = h_G(\sigma) . \tag{4.3}
$$

That is the "extra for the wrong shape" of the talk version: the 1 m
histogram coded with a bell curve of the same mean and spread costs
exactly its negentropy more than the histogram itself. On the talk's
summer UAV field (1 °C bins, the binned analogue of Eq. 4.3), the recorded
values are $$H(p) = 4.64$$ bits and $$D(p\Vert q) = 0.47$$ bits, so
$$H(p,q) = 5.11$$ bits. This is univariate: LST only, with no NDVI. A two-class pixel
(60 % at 28 ± 1.5 °C, 40 % at 42 ± 2.5 °C) has a negentropy of 0.98 bits;
shift the bell's mean by 2 °C and 0.06 bits are added; widen it by half and
0.18 bits are added (numbers from the numerical check of Section 7).

### 4.3 Why the coarse pixel itself has infinite cross-entropy

Mode A replaces the sub-pixel distribution by a single value, a spike at
$$\bar T_P$$ (or, binned, one occupied bin). Wherever $$p$$ has mass and
$$q$$ has none, $$-p_k\log_2 q_k = +\infty$$. The cross-entropy of the 1 m
histogram against the coarse one is infinite, which is information theory's
way of saying that Mode A does not merely misjudge the sub-pixel
distribution, it denies that there is one. Any model that does put a
distribution inside the pixel, even the crude bell curve of Eq. (4.3), turns
an infinite penalty into a finite one.

### 4.4 Mutual information is a cross-entropy against "links broken"

Eq. (3.4) already wrote mutual information as a divergence:
$$I(T;V) = D(p_{TV}\Vert p_T\,p_V)$$. The product $$p_Tp_V$$ is what the
joint distribution becomes if each cell keeps its own temperature and its
own NDVI but the *pairing* between them is shuffled: the right marginals,
the links broken. So, by Eq. (4.1),

$$
H\big(p_{TV},\,p_Tp_V\big) = H(T,V) + I(T;V), \tag{4.4}
$$

The ladder below shuffles the pairing *inside each pixel*, which replaces
$$p(T,V\mid P)$$ by $$p(T\mid P)\,p(V\mid P)$$; what it destroys is the
within-pixel information $$I(T;V\mid P)$$, which for a Gaussian pair is
$$-\tfrac12\log_2(1-\rho_w^2)$$ with $$\rho_w = C_{TV,P}/(\sigma_{T,P}\sigma_{V,P})$$.
For a Gaussian pair, breaking the links therefore removes two things that
both vanish with the within-pixel covariance: the $$I(T;V\mid P)$$ bits and
the $$-F_{TV}C_{TV,P}$$ term of the Jensen gap, Eq. (2.5). (For
non-Gaussian pairs the information can be non-zero at zero covariance.)

This gives a reading of the "ladder" in the talk version. Each rung
replaces the 1 m sub-pixel distribution of every 30 m block with something
simpler, runs MOD16 on it, and reports the block-flux error in % of the
1 m truth. The rungs are built in `collapses()` of the talk's
`make_talk_figures.py` (ET Model Heterogeneity, commit `2026002`) and are
described here as the code builds them. The numbers are the talk's
recorded outputs (`numbers.json`): 26 complete 30 m blocks of a 1 m UAV
(MicaSense) LST and NDVI field over the Dangermond Preserve oak woodland,
1 July 2021. The LST is a radiometric temperature with no emissivity
correction, and its unit was inferred from the band statistics. MOD16 runs
with illustrative noon forcing. These are illustrative numbers from one
field, not a result of either study.

| Rung | What is kept inside the pixel | Error | What Eq. (2.5) says is missing |
|---|---|---|---|
| average only (Mode A) | the mean | −10.5 % | all three second-order terms |
| bell curve | per-block Gaussian with the 1 m mean and SD, drawn jointly with NDVI so it keeps the within-block LST–NDVI covariance (900 draws per block); MOD16; mean ± SD over 10 seeds | +0.6 ± 0.5 % | third- and higher-order shape terms (and sampling noise) |
| links broken | every 1 m value, NDVI permuted within the block; mean ± SD over 10 seeds | −1.45 ± 0.02 % | the covariance term $$-F_{TV}C_{TV,P}$$ |
| real | the 1 m field | 0 | nothing |

Expanding $$F(T, V_{perm})$$ around the true pairs shows that shuffling
changes only the cross moment, so to second order

$$
\langle F(T, V_{perm})\rangle - \langle F(T,V)\rangle \approx -F_{TV}\,\langle C_{TV,P}\rangle , \tag{4.5}
$$

exact for a quadratic $$F$$. In the code, the bell-curve rung draws, for
each block $$i$$,
`rng.multivariate_normal([bT[i].mean(), bV[i].mean()], np.cov(bT[i], bV[i]), size=bT.shape[1], method="svd")`:
LST and NDVI together, with the block's 1 m means and its full 2 × 2
covariance (sample divisor $$n-1$$), 900 draws for a 30 m block. The NDVI
draws are then clipped to [−1, 1]. The links-broken rung keeps the real
LST and applies `rng.permutation` to each block's NDVI. Seeds are 0–9, and
the ± is the standard deviation over the ten seeds (`np.std`, divisor
$$n$$). So the bell curve matches every term of Eq. (2.5), and the
expansion predicts an error of third order only, which is what it gives
(+0.6 ± 0.5 %). The ladder is the second-order expansion in action: almost
all of the −10.5 % is recovered once the within-block means, variances and
covariance are represented, and what the pairing (the copula, i.e. the dependence
structure between LST and NDVI once their individual distributions are
fixed) adds is about one and a half percent. Eq. (4.5)
also ties the ladder to the control of Section 3.7. For a model with
$$F_{TT} \approx 0$$, Eq. (3.15) and Eq. (4.5) predict, to second order with the Hessian at each pixel mean, the same number,
$$-F_{TV}\langle C_{TV,P}\rangle$$: on the UAV field the control (1 m
NDVI, 30 m LST) gave −1.37 % and the links-broken rung −1.45 %. Variances
first, pairing second, temperature non-linearity last: the signature of a model
whose non-linearity lives in vegetation (Section 2.4).

---

## 5. Transfer divergence: when a relation moves between scenes

Sharpening fits a relation on one scene ($$A$$, the source scene) and
applies it to another ($$B$$, the target scene). Let $$Y$$ be the target
variable (fine LST) and $$X$$ the conditions it is predicted from. The KL
divergence has its own chain rule, which splits the change between scenes
into a shift of the inputs and a change of the relation:

$$
\begin{aligned}
D\big(p_B(X,Y)\,\Vert\,p_A(X,Y)\big) = {}&\underbrace{D\big(p_B(X)\,\Vert\,p_A(X)\big)}_{\text{input shift}}\\
&+ \underbrace{\mathbb E_{p_B(X)}\Big[D\big(p_B(Y\mid X)\,\Vert\,p_A(Y\mid X)\big)\Big]}_{\text{transfer divergence}} .
\end{aligned} \tag{5.1}
$$

The second term is Eq. 5 of the synthetic raster study, with the fine LST
as the target and the coarse LST and a 1 m covariate as the conditions:
$$\mathbb E_B\big[D\big(p_B(T_f\mid T_c, C)\,\Vert\,p_A(T_f\mid T_c, C)\big)\big]$$,
i.e. scene $$B$$ relative to scene $$A$$, weighted by $$B$$.

**The estimator.** In the study's code (`cond_kl(sB, sA, r, alpha=0.5, K=50)`
in `drivers_fig2_fig4.py`) the transfer divergence is a plug-in sum over
conditioning cells $$c$$ and target bins $$t$$, in bits:

$$
\begin{gathered}
\hat D_{B\Vert A}=\sum_{c} w_B(c)\sum_{t=0}^{K-1} p_B(t\mid c)\,\log_2\frac{p_B(t\mid c)}{q_A(t\mid c)},\\[4pt]
w_B(c)=\frac{n_B(c)}{N_B},\qquad p_B(t\mid c)=\frac{n_B(c,t)}{n_B(c)},
\end{gathered} \tag{5.2}
$$

$$
q_A(t\mid c)=\frac{n_A(c,t)+\alpha}{n_A(c)+K\alpha},\qquad \alpha=\tfrac12,\ K=50 . \tag{5.3}
$$

* **Smoothing on $$A$$ only.** Scene $$B$$ enters with its raw relative
  counts. Only the reference $$q_A$$ is smoothed, with add-½
  (Krichevsky–Trofimov) pseudo-counts over the $$K$$ target bins, which keeps
  every $$q_A > 0$$ and so keeps $$\hat D$$ finite (the problem of
  Section 4.3). A conditioning cell seen in $$B$$ but never in $$A$$ has
  $$n_A(c) = 0$$ and gets the uniform $$q_A = 1/K$$.
* **Bins.** A conditioning cell is (coarse LST: the 16 m block mean
  upsampled to 1 m, $$r = 16$$, in 1 °C bins from 10 °C) × (fine 1 m NDVI in
  0.1 bins from −0.5). The target is the fine 1 m LST in 1 °C bins from
  10 °C, clipped to bins 0–49 (10–60 °C). **These conditioning bins are
  coarser than the ones of the information budget of Section 3** (coarse LST
  0.5 °C, NDVI 0.05), so the two sets of numbers are not on the same grid.
* **Units reported.** The figure of the study (Fig. 4d) gives $$\hat D$$ as
  a percentage of $$H(T_f)$$ of the source scene $$A$$.

**The input-shift comparator** (`cov_kl`) is a divergence of the block
means, not of the conditioning cells above:
$$D\big(p_B(\bar T, \bar V)\,\Vert\,q_A(\bar T, \bar V)\big)$$ on the 16 m
block means of LST and NDVI, in 1 °C × 0.05 NDVI bins, with the same add-½
smoothing on $$A$$ over the union of the two scenes' occupied bins. Because
it lives on different variables and bins from Eq. (5.2), the two estimates
do not add up to the joint divergence of Eq. (5.1); the chain rule is the
reason for the split, not an identity between the two numbers.

**What the transfer divergence measures, in the Gaussian case.** Take
Gaussian conditionals, $$Y\mid x \sim \mathcal N(a_S + b_Sx,\ s_S^2)$$ in
scene $$S \in \{A, B\}$$. Applying Eq. (4.2) at every $$x$$ and averaging
over $$p_B(x)$$:

$$
\begin{gathered}
\text{transfer divergence} = \tfrac12\left[\ln\frac{s_A^2}{s_B^2} - 1 + \frac{\mathrm{MSE}_{A\to B}}{s_A^2}\right],\\[4pt]
\mathrm{MSE}_{A\to B} = s_B^2 + \mathbb E_B\big[(\delta a + \delta b\,X)^2\big],
\end{gathered} \tag{5.4}
$$

in nats (divide by $$\ln 2$$ for bits), with $$\delta a = a_B - a_A$$ and
$$\delta b = b_B - b_A$$. $$\mathrm{MSE}_{A\to B}$$ is the mean squared
error of the relation fitted on $$A$$ when it is used on $$B$$, so in this
idealised case the transfer divergence is a linear function of the
transfer error. The input shift enters only through
$$\mathbb E_B[(\delta a + \delta bX)^2]$$: moving the inputs costs nothing
if the relation is the same ($$\delta a = \delta b = 0$$).

**What the study's synthetic test shows.** On the study's own synthetic
scenes the advantage does not show up. Eq. 5 ranked transfer loss no
better than the input shift (Spearman ρ 0.68 vs 0.52, $$n = 18$$ synthetic
scenes; $$p = 0.21$$ for dependent correlations; equal under per-target
normalisation). This is an illustration only, not support for either
measure:

* The variants table has 19 rows. The 18 used leave out the "shuffled"
  scene. Recomputed deterministically from `drivers_fig2_fig4.py` and
  `figlib.py`, ρ is 0.676 against 0.523.
* The two correlations share the same 18 scenes, and the two divergences
  are themselves correlated (ρ = 0.81). An independent-samples Fisher $$z$$
  is therefore the wrong test. The test for dependent correlations
  (Meng, Rosenthal and Rubin, 1992) gives $$Z = 1.24$$, $$p = 0.21$$, and
  a bootstrap of the difference (10,000 resamples) gives a 95 % interval of
  [−0.13, 0.48].
* If each loss is divided by its own target-fitted RMSE, the two
  correlations are the same: 0.484 against 0.486 ($$p = 0.99$$).
* Putting the "shuffled" scene back in ($$n = 19$$) gives 0.71 against 0.30
  ($$p = 0.02$$). That one scene drives the whole gap, because the
  target-fitted relation fails there (error 6.94 °C, loss −5.17 °C), so it
  is not counted as support either.

---

## 6. Summary: one table of error sources

| Source of error | Physics term | Information term | Grows with | Fixed by |
|---|---|---|---|---|
| sub-pixel temperature spread | $$-\tfrac12F_{TT}\,f\sigma_T^2$$ (Eq. 2.5, 2.6) | retained $$= -\tfrac12\log_2 f$$ (Eq. 3.6); the rest of $$H$$ is restorable + lost | $$f$$, $$F_{TT}$$ | sharpening, down to $$2^{-2\,\text{ceiling}}$$ (Eq. 3.14) |
| sub-pixel vegetation spread | $$-\tfrac12F_{VV}\,f_V\sigma_V^2$$ | (not in the LST budget) | $$f_V$$, saturating vegetation transforms | running the model on 1 m vegetation |
| temperature–greenness pairing | $$-F_{TV}\,f_{TV}C_{TV}$$ | restorable, via $$\rho_w$$ (Eq. 3.8); $$I(T;V)$$ (Eq. 4.4) | within-pixel correlation | a covariate-aware sharpening (Eq. 3.14 vs 3.15) |
| clips and thresholds | outside the Taylor series; exact Gaussian forms, Eq. (2.7) | – | pixel means near a limit | nothing local: a property of the model |
| shape (bimodality, skew) | $$\langle R_3\rangle$$, third and higher moments | negentropy $$\mathcal J(p)$$, Eq. (4.2) | mixed land cover | a distribution-aware method |
| wrong mean or spread of an assumed distribution | – | mean and spread terms of Eq. (4.2) | a mis-specified sub-pixel model | moment matching |
| moving a fitted relation | – | transfer divergence, Eq. (5.1)–(5.3); Gaussian form (5.4) | change of the $$Y\mid X$$ relation | refitting per scene |
| finite sample | – | plug-in bias, Eq. (3.16)–(3.18) | many bins, few cells | permutation floor, KSG |

The two approaches agree on the main point: **an ET model only feels the
part of the sub-pixel variability that is both inside the pixel and
multiplied by non-linearity**. The information budget measures the first factor
in bits; the model's Hessian supplies the second; and Eq. (3.14) is the
exchange rate between them.

---

## 7. How the closed forms were checked

Each boxed result was checked against Monte Carlo or numerical integration
before publishing (script: 2 × 10⁶ to 2.6 × 10⁶ draws per check):

| Check | Analytic | Numerical |
|---|---|---|
| Eq. (3.6), $$f = 0.3$$ | 0.8685 bits | 0.8683 (plug-in, 0.25 °C bins) |
| Eq. (3.8), $$f = 0.3,\ f_V = 0.4,\ \rho_w = -0.7,\ \rho_b = -0.8$$ | 0.2763 bits | 0.2740 (sample partial correlation) |
| Eq. (3.13), same field | 3.2727 K² | 3.2778 K² |
| $$I(T;V\mid T_c,V_c)$$, same field (Section 3.5) | 0.4857 bits | 0.4864 |
| Eq. (2.5) for a quadratic $$F$$, 64-cell blocks | 10.00 (9.84 with the block divisor, 10.00 × 63/64) | 9.85 |
| Eq. (3.15), control, quadratic $$F$$, same field | 8.0569 | 8.0569 (with divisor-$$n$$ block moments) |
| Eq. (4.5), links broken, quadratic $$F$$ | 4.2804 | 4.2845 |
| Eq. (2.7), $$\mu = 0.1,\ s = 0.3$$ | 0.17627 | 0.17645 |
| FD $$F_{VV}$$ across a 1.15 jump, $$h = 0.002$$ | 2.875 × 10⁵ | 2.875 × 10⁵ |
| Eq. (4.2), bimodal pixel, four Gaussian models | 0.98490, 1.04160, 1.16912, 4.13142 bits | identical to 5 decimals (quadrature) |
| Eq. (5.4), Gaussian regressions | 2.1121 bits | 2.1130 |
| Eq. (3.16), 50 equiprobable bins, $$N = 400$$ | −0.0884 bits | −0.0905 |

For the block-divisor line, it is worth noting Eq. (2.5) is exact per pixel when
the within-pixel moments use the divisor $$n$$ (the pixel's own population),
not $$n-1$$.

---

## 8. References

* Allen, R. G., Pereira, L. S., Raes, D., Smith, M. (1998). *Crop evapotranspiration: guidelines for computing crop water requirements.* FAO Irrigation and Drainage Paper 56.
* Bastiaanssen, W. G. M., Menenti, M., Feddes, R. A., Holtslag, A. A. M. (1998). A remote sensing surface energy balance algorithm for land (SEBAL). 1. Formulation. *Journal of Hydrology* 212–213, 198–212.
* Cover, T. M., Thomas, J. A. (2006). *Elements of Information Theory*, 2nd ed. Wiley. (Chain rules §2.5, KL and Gibbs §2.6, data processing §2.8, Gaussian entropy §8.4.)
* Fisher, J. B., Tu, K. P., Baldocchi, D. D. (2008). Global estimates of the land–atmosphere water flux based on monthly AVHRR and ISLSCP-II data. *Remote Sensing of Environment* 112, 901–919.
* Jensen, J. L. W. V. (1906). Sur les fonctions convexes et les inégalités entre les valeurs moyennes. *Acta Mathematica* 30, 175–193.
* Kraskov, A., Stögbauer, H., Grassberger, P. (2004). Estimating mutual information. *Physical Review E* 69, 066138.
* Krichevsky, R. E., Trofimov, V. K. (1981). The performance of universal encoding. *IEEE Transactions on Information Theory* 27, 199–207.
* Kullback, S., Leibler, R. A. (1951). On information and sufficiency. *Annals of Mathematical Statistics* 22, 79–86.
* Kustas, W. P., Norman, J. M. (1999). Evaluation of soil and vegetation heat flux predictions using a simple two-source model with radiometric temperatures for partial canopy cover. *Agricultural and Forest Meteorology* 94, 13–29.
* MacKay, D. J. C. (2003). *Information Theory, Inference, and Learning Algorithms.* Cambridge University Press.
* Meng, X.-L., Rosenthal, R., Rubin, D. B. (1992). Comparing correlated correlation coefficients. *Psychological Bulletin* 111, 172–175.
* Miller, G. A. (1955). Note on the bias of information estimates. In H. Quastler (ed.), *Information Theory in Psychology*, Free Press, 95–100.
* Monteith, J. L. (1965). Evaporation and environment. *Symposia of the Society for Experimental Biology* 19, 205–234.
* Mu, Q., Zhao, M., Running, S. W. (2011). Improvements to a MODIS global terrestrial evapotranspiration algorithm. *Remote Sensing of Environment* 115, 1781–1800.
* Norman, J. M., Kustas, W. P., Humes, K. S. (1995). Source approach for estimating soil and vegetation energy fluxes in observations of directional radiometric surface temperature. *Agricultural and Forest Meteorology* 77, 263–293.
* Panzeri, S., Treves, A. (1996). Analytical estimates of limited sampling biases in different information measures. *Network: Computation in Neural Systems* 7, 87–107.
* Prata, A. J. (1996). A new long-wave formula for estimating downward clear-sky radiation at the surface. *Quarterly Journal of the Royal Meteorological Society* 122, 1127–1151.
* Penman, H. L. (1948). Natural evaporation from open water, bare soil and grass. *Proceedings of the Royal Society of London A* 193, 120–145.
* Priestley, C. H. B., Taylor, R. J. (1972). On the assessment of surface heat flux and evaporation using large-scale parameters. *Monthly Weather Review* 100, 81–92.
* Raupach, M. R., Finnigan, J. J. (1995). Scale issues in boundary-layer meteorology: surface energy balances in heterogeneous terrain. *Hydrological Processes* 9, 589–612.
* Senay, G. B. (2018). Satellite psychrometric formulation of the Operational Simplified Surface Energy Balance (SSEBop) model for quantifying and mapping evapotranspiration. *Applied Engineering in Agriculture* 34, 555–566.
* Senay, G. B., Parrish, G. E. L., Schauer, M., et al. (2023). Improving the operational simplified surface energy balance evapotranspiration model using the forcing and normalizing operation. *Remote Sensing* 15, 260.
* Shannon, C. E. (1948). A mathematical theory of communication. *Bell System Technical Journal* 27, 379–423 and 623–656.
* Verma, M., Fisher, J. B., Mallick, K., et al. (2016). Global surface net-radiation at 5 km from MODIS Terra. *Remote Sensing* 8, 739.

{% endraw %}

This page is the mathematical companion to
[Scaling Evapotranspiration Across Thermal Scales]({{ '/research/scaling-evapotranspiration/' | relative_url }}).
