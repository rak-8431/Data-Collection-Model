**Nonlinear Multi-Resonant Cavity Quantum Photonics Gyroscopes**
**for Quantum Light Navigation**


Mengdi Sun _[∗]_ and Vassilios Kovanis
_Bradley Department of Electrical and Computer Engineering, Virginia Tech, Arlington, VA, USA_


Marko Lonˇcar
_John A. Paulson School of Engineering and Applied Sciences, Harvard University, Cambridge, MA, USA_


Zin Lin
_Bradley Department of Electrical and Computer Engineering, Virginia Tech, Blacksburg, VA, USA_
(Dated: October 17, 2023)


We propose an on-chip all-optical gyroscope based on nonlinear multi-resonant cavity quantum
photonics in thin film _χ_ [(2)] resonators—Quantum-Optic Nonlinear Gyro or QONG in short. The key
feature of our gyroscope is _co-arisal and co-accumulation_ of quantum correlations, nonlinear wave
mixing and non-inertial signals, all inside the same sensor-resonator. We theoretically analyze the
Fisher Information of our QONGs under fundamental quantum noise conditions. Using Bayesian
optimization, we maximize the Fisher Information and show that _∼_ 900 _×_ improvement is possible
over the shot-noise limited linear gyroscope with the same footprint, intrinsic quality factors and
power budget.



**I.** **INTRODUCTION**


Gyroscopes are critical components of an inertial navigation system for augmenting the GPS guidance or salvaging GPS-denied operational environments [1]. In an
optical gyroscope, the rotation rate is measured through
the phase shift between two counter-propagating beams
in an optical loop. This approach was first proposed by
Sagnac in 1913 [2, 3] and soon different types of optical gyroscopes were developed [4, 5]. Careful studies
have been performed on the sensitivity and the quantum
noise of these gyroscopes [6, 7], and remarkable levels
of sensitivity ( _<_ 0 _._ 001 _[◦]_ /h) have been achieved in stateof-the-art discrete component optical gyroscopes, including fiber optic gyroscopes (FOG) [8–10], ring laser gyroscopes (RLG) [11], atom-laser gyroscope [12] and optical cavity gyroscopes [13–15]. However, bulky components and relatively high power consumption remain major roadblocks to further exploiting discrete component
optical gyroscopes. On the other hand, on-chip optical
gyroscopes [16–20] exhibit great potential for fully integrated inertial navigation platforms (free of fragile moving parts) and can outperform their discrete component
counterparts in size, weight, power consumption, maneuverability, manufacturing scalability, robustness and the
ability to operate in harsh environments. However, onchip gyros are yet to reach sensitivity levels smaller than
1 _[◦]_ /h. This is due to fundamentally limited optical path
lengths even in ultra-high quality factor resonantors [16],
leaving dubious prospects for further improvements via
increasing resonator size or quality factors. To address
the challenge of this seemingly intrinsic trade-off between
sensitivity and compactness, novel physics and designs


_∗_ mengdis@vt.edu



have been investigated, including exceptional point sensing [21, 22], slow light [23, 24], dispersive enhancements

[25, 26], dynamic thermal drift cancellation [15, 27] and
nuclear magnetic resonance [28].


Meanwhile, driven by the emerging trend of quantum
technologies [29–31], quantum light sensors have been
identified as a _promising_ option that can extend the fundamental sensitivity limits beyond the shot noise regime

[32–34]. These ideas were reinforced by decades of development and analysis that lead to the construction of
very large laser interferometers with extreme sensitivity
that is capable of detecting gravitational waves from remote cosmological events. Recently, squeezed light was
used in the LIGO in the US and the VIRGO in Italy
to substantially improve the sensitivity of the observing
runs that happened late in April 2019 [35, 36]. On the
other hand, recent advances in nanofabrication, integration and packaging of ultra-coherent laser sources [37],
low-loss photonic circuits [38, 39] and highly efficient
photo-detectors [40] have opened up exciting opportunities for realizing fully on-chip quantum devices. Along
this trend, we identify on-chip quantum light gyroscopes,
which combine high sensitivities, low power consumption,
and small form factors, as promising candidates for nextgeneration rotation sensing.


In this paper, we theoretically introduce a new type of
on-chip quantum light gyroscope that exploits nonlinear
multi-resonant cavity quantum photonics in integrated
thin film resonators with strong quadratic _χ_ [(2)] nonlinearities. We call our gyroscope Quantum-Optic Nonlinear
Gyro or QONG in short. Instead of externally injecting quantum states of light into the gyroscope [33], one
of the distinguishing features of our gyroscope is that it
_fuses_ quantum-coherent nonlinear interactions, quantum
light generation and non-inertial signal accumulation inside the same sensor-resonator, enabling ≳ 900 _×_ im

2



provements in gyroscopic sensitivity over the linear shot
noise limit. In our scheme, classical laser light (coherent
state) is injected into a doubly-resonant _χ_ [(2)] cavity, and
output light is measured at the fundamental ( _ω_ 1 ) and
second-harmonic frequencies ( _ω_ 2 = 2 _ω_ 1 ). The sensitivity of the gyroscope is evaluated by Fisher information
(FI) [41, 42], and the latter is maximized by Bayesian
optimization [43]. Various parameter regimes associated
with both fundamental and second harmonic injection
schemes were investigated, which reveal correlated noise
suppression and sensitivity enhancements via parametric oscillations and critically sensitive three wave mixing
dynamics. We predict that, under quantum noise conditions, a minimum detectable rotation rate (MDR) of
_<_ 0 _._ 01 _[◦]_ /h can be achieved using a thin film lithium niobate (TFLN) ring resonator with a diameter of 20 mm,
intrinsic quality factors _Q_ _i_ 2 = 10 [6] at the second harmonic wavelength (795 nm), _Q_ _i_ 1 = 10 [7] at the fundamental wavelength (1590 nm). We discuss the scope, validity
and implications of our approach and results, while the
key sensitivity enhancement factors are summarized in
Table I of Section III D.


**II.** **GYROSCOPIC MODEL**


**A.** **Linear resonant gyroscope as a baseline**


We first review a basic interferometric scheme probing
the gyroscopic shift of a linear resonant cavity, as outlined
in Fig. 1. We perform a quantum noise analysis similar to
Ref. [44] or Section 4 of Ref. [7]. Two identical counterpropagating probes (seeded from the same on-chip laser)
are injected into the clockwise (CW) and the counterclockwise (CCW) modes of a ring resonator; at the exit,
the two probe fields are set to interfere via balanced homodyne detection [45]. In the absence of rotation, the
CW and the CCW modes are degenerate and the exiting
fields register a vanishing _differential_ photocurrent signal
at the detection setup [7]. Rotational motion induces a
frequency splitting proportional to the rotation rate Ω,
which in turn induces a phase difference between the outgoing CW and CCW probes. Subsequently, interference
of the two probe fields gives rise to a non-zero differential signal and the underlying Ωcan be measured. For
conceptual simplicity, we assume that the frequency of
the probe laser is always locked to the degenerate frequency of the unperturbed gyro [7]. In principle, this
can be achieved by self-injection locking the laser to an
independent rotation-insensitive cavity (such as a high-Q
spiral resonator [46]) having the exact same frequency as
the unperturbed gyro ring. It has been demonstrated

[47] that self-injection locking to a high-Q cavity can
produce an ultra-coherent _integrated_ laser with a subHertz linewidth; therefore, we can readily approximate
the laser state as a quantum-mechanical coherent state.
In the Heisenberg picture, the ring resonator gyro obeys
the Heisenberg-Langevin equations [48]:



_da_ ˆ cw




_[κ]_

2 _[−]_ _[γ]_ 2



_a_ cw = _−_ _[κ]_ _a_ ˆ cw + _iβa_ ˆ ccw + _[√]_ _κ_ ~~[ˆ]~~ _b_ [in] cw [+] _[ √]_ ~~_[γ][c]_~~ [ˆ] [in] cw

_dt_ � 2 _[−]_ _[γ]_ 2 [+] _[ iδ]_ �

(1)
_da_ ˆ ccw _[κ]_ _[γ]_ ˆ ˆ ~~[ˆ]~~ [ˆ]



_a_ cw = _−_ _[κ]_

_dt_ � 2



ccw = _−_ _[κ]_

_dt_ � 2



ˆ ˆ

_[γ]_ _a_ ccw + _iβa_ cw + _[√]_ _κ_ ~~[ˆ]~~ _b_ [in] ccw [+] _[ √]_ ~~_[γ][c]_~~ [ˆ] [in] ccw

2 _[−]_ _[iδ]_ �
(2)




_[κ]_

2 _[−]_ _[γ]_ 2



where ˆ _a_ cw and ˆ _a_ ccw are the annihilation operators for
the cavity CW and CCW modes excited by the injections [ˆ] _b_ [in] cw [and ˆ] _[b]_ [in] ccw [respectively. ˆ] _[c]_ [in] cw [and ˆ] _[c]_ [in] ccw [represent]
intrinsic loss channels (such as radiative losses). _κ_ and
_γ_ are the decay rates for the coupling and the intrinsic
losses. We approximate Rayleigh-type back-scattering as
a linear (conservative) coupling _β_ between CW and CCW
modes inside the cavity [16]. _δ_ is the rotation-induced
resonant frequency shift due to the Sagnac effect. Here
we have assumed single-photon normalization for each
eigenmode so that ˆ _a_ _[†]_ _a_ ˆ, for example, represents the photon number operator inside the cavity.
We denote _⟨A_ [ˆ] _⟩_ = _⟨ψ|_ _A_ [ˆ] _|ψ⟩_ as the usual notation for
computing the expectation value of a physical observable _A_ ˆ with respect to the quantum state _|ψ⟩_ . In the linear
problem, we will consider coherent states of the same amplitude _b_ [in] in the input waveguides and vacuum states in
the intrinsic loss channels for both CW and CCW light

[7]. The input quantum state of the gyro is then given
by _|ψ⟩_ = _|b_ [in] _⟩_ cw _|b_ [in] _⟩_ ccw _|_ 0 _⟩_ cw _|_ 0 _⟩_ ccw . The classical counterpart of the input operator [ˆ] _b_ [in] is the input amplitude
of a coherent state in the feeder waveguide, and can be
related to the input power _P_ by the formula:


_|b_ [in] _|_ [2] = _⟨_ [ˆ] _b_ [in] _[†]_ [ˆ] _b_ [in] _⟩_ = _[P]_ (3)

ℏ _ω_


The output operators in the waveguides are given by

[7]:


ˆ _b_ [out] cw [= ˆ] _[b]_ [in] cw _[−√]_ ~~_[κ]_~~ [1] ~~_[a]_~~ [ˆ] [cw] (4)
ˆ _b_ [out] ccw [= ˆ] _[b]_ [in] ccw _[−√]_ ~~_[κ]_~~ [1] ~~_[a]_~~ [ˆ] [ccw] (5)


The clockwise and counterclockwise signals are set
to interfere through a directional coupler/beam splitter
with a controllable phase shift _ϕ_, followed by photodetection. The signal incident on the photodetectors and
the photocurrent operators are then given by:



ˆ _b_ + = �ˆ _b_ [out] cw _[e]_ _[iϕ/]_ [2] [ +] _[ i]_ [ˆ] _[b]_ [out] ccw _[e]_ _[−][iϕ/]_ [2] [�] _/√_


ˆ
_b_ _−_ = � _i_ [ˆ] _b_ [out] cw _[e]_ _[iϕ/]_ [2] [ + ˆ] _[b]_ [out] ccw _[e]_ _[−][iϕ/]_ [2] [�] _/√_



2 (6)


2 (7)



ˆ _i_ + = ˆ _b_ _[†]_ + [ˆ] _[b]_ [+] (8)

ˆ
_i_ _−_ = ˆ _b_ _[†]_ _−_ [ˆ] _[b]_ _[−]_ (9)


We measure the differential current signal:


ˆ ˆ
_i_ = ˆ _i_ + _−_ _i_ _−_ (10)


As a figure of merit, we will investigate the minimum
detectable frequency shift by calculating the ratio between the standard variation of the measured differential current and the derivative of the mean value of the
current over the rotation-induced frequency shift, as reported by Dowling in 1998 [12]:



3


MDR [LG] min _[∼]_ ~~_√_~~ _NQ_ 1 _i_ [recovers the familiar shot noise limit]

or the standard quantum limit [12]. In addition, the _R_ 1
dependence in Equation (13) indicates that a larger ring
radius _R_ offers better sensitivity, which is one of the common control knobs of classical linear optical gyroscope.



(11)
����� _δ_ =0



_δ_ min =



� _⟨_ [ˆ] _i_ [2] _⟩−⟨_ [ˆ] _i⟩_ [2]



~~��~~ � _∂∂δ⟨_ ˆ _i⟩_ ~~��~~ �





Since the resonant frequency shift due to the Sagnac
effect is given by _δ_ = [2] _λn_ _[πr]_ 0 [Ω] [[7], the minimum detectable]

rotation rate (MDR) is given by:



(12)
����� _δ_ =0





Ω min = _[λn]_ [0]

2 _πR_



�



_⟨_ [ˆ] _i_ [2] _⟩−⟨_ [ˆ] _i⟩_ [2]



~~��~~ � _∂∂δ⟨_ ˆ _i⟩_ ~~��~~ �







where R and _n_ 0 are the radius and the refractive index
of the micro-ring. _λ_ is the wavelength of the input light.
We emphasize that Ω min is a holistic measure that considers the _deterministic_ sensitivity of the noise-averaged
photocurrent with respect to Ωas well as the variance
of the measured current signals _due to noise_ (Both are
critical to correctly characterizing the overall sensitivity
of the gyro; it has been pointed out [49] that an analysis
only of the deterministic sensitivity could often lead to
misleading conclusions).
If we ignore Rayleigh back-scattering _β_ = 0, we can
derive a simple closed-form expression for MDR in the
linear gyroscope (LG):



(13)
_N_



Ω [LG] min [=]



_√_



2 _λn_ 0 ( _κ_ + _γ_ ) [2]



32 _πRκ_ ~~_√_~~



FIG. 1. The schematic of the linear micro-ring gyroscope.
The input and output light of the micro-ring cavity is injected
at two waveguide ports _b_ [in] 1 [(CW) /] _[ b]_ [in] 1 [(CCW) and] _[ b]_ [out] 1 (CW)
/ _b_ [out] 1 (CCW). The radiation losses are expressed by the ficticious radiation channel _c_ [in] 1 [(CW) /] _[ c]_ [in] 1 [(CCW). The output]
light is measured by homodyne detection.


**B.** **Nonlinear Multi-Resonant Cavity Quantum**
**Photonics Gyro**


We now consider the gyroscopic operation of a doubly
resonant ring resonator with quadratic _χ_ [(2)] nonlinearities
(Fig. 2). Quadratic nonlinearities are well-known generators of quantum-coherent correlations such as squeezing and entanglement [50, 51]. Our Nonlinear Multiresonant Cavity Quantum Photonics Gyro, or QuantumOptic Nonlinear Gyro (QONG) in short, _fuses_ nonlinear
dynamics, quantum correlations, and non-inertial Sagnac
effects in the same sensor-resonator, to maximally leverage any possible nonlinear quantum-optical effects for gyroscopic sensitivity. Specifically, we investigate the following Heisenberg-Langevin equations:



where _N_ = ℏ _Pω_ [is the incident number of photons]
per unit time. Ω [LG] min [is minimized at] _[ κ]_ [ =] _[ γ]_ [, yielding]
MDR [LG] min [=] 4 _R_ ~~_√√_~~ 2 _cnNQ_ 0 _i_ [, where the intrinsic quality factor is]

defined by _Q_ _i_ = _[ω]_ _γ_ [. Note that this is only an example to]

illustrate the sensitivity dependence of the simplest linear
gyroscope without considering Rayleigh back-scattering,
which will be taken into account in the following discussions. We note that, in our analysis, we only consider fundamental quantum noise: without loss of generality, we have assumed perfect beam splitters and detectors external to the resonator, while we do consider
realistic losses inside the resonator. This linear quantum result will serve as a baseline comparison for our
later analysis of a new mode of gyroscope that relies on
nonlinear quantum optical effects. Note that the scaling


4



_da_ ˆ 1 _,_ cw



_κ_ 1 _[γ]_ [1]

2 [+] 2




[1] ˆ ˆ

_a_ 1 _,_ cw + _iβ_ 1 _a_ 1 _,_ ccw
2 _[−]_ _[iδ]_ [1] �



1 _,_ cw = _−_ _κ_ 1

_dt_ � 2



4 ~~_√_~~



3 _χ_ [(2)]



~~�~~



�� _u_ _[∗]_ 1 [(] _[z, r]_ [)] [2] _[u]_ [2] [(] _[z, r]_ [)] _[drdz]_
(20)
~~��~~ _|u_ _[∗]_ 1 [(] _[z, r]_ [)] _[|]_ [2] _[drdz]_ ~~���~~ _|u_ 2 ( _z, r_ ) _|_ [2] _drdz_



ℏ _ω_ 1 [2] _[ω]_ [2] _ζ_
_ϵ_ 0 2 _πR_ _ϵ_ 1 ~~_[√]_~~ ~~_ϵ_~~ 2



It is important to realize that the nonlinear Langevin
equations [48, 58] encode the time evolution of _four cou-_
_pled infinite-dimensional_ quantum operators; as such, it
is very challenging to obtain an exact solution either analytically or numerically (we note that straightforward
numerical methods using a truncated Fock basis [59] are
not feasible because our system typically involves milliwatts of optical power amounting to _∼_ 10 [16] photons).
However, at milli-watt injection powers, quantum fluctuations can be considered “small signals” compared to
much stronger average field intensities at steady state,
so that each operator can be decomposed into a classical scalar-valued amplitude and a quantum fluctuation

ˆ
operator, e.g. _a_ = _α_ + _δa_ [ˆ] . The details of calculating steady state solutions are included in Appendix A.
The classical amplitude represents a steady-state solution to the mean-field averaged Langevin equations at the
classical (large photon number) limit while the “smallsignal” fluctuation operator approximately obeys the linearized Langevin equations in the vicinity of the steadystate mean-field solution. Linearizing a nonlinear steady
state to study the fluctuations in its vicinity is commonly known as small-signal modeling in electronics engineering [60]. In a similar spirit, the small-signal treatment of quantum fluctuation operators in the HeisenbergLangevin picture is a simple but effective approach widely
accepted for steady-state noise analysis in laser and nonlinear quantum optics literature with experimental support [7, 61–64]. Theoretically, it is important to note that
such an approach is justified as long as the steady state
we consider is a hyperbolic fixed point whose neighborhood is a topologically stable manifold that ensures small
fluctuations (Hartman-Grobman theorem [65]). On the
other hand, a more sophisticated phase-space formalism,
which employs quasi-probability distributions, FokkerPlanck equations and stochastic calculus, can be used to
study more complicated dynamics such as large fluctuations at non-hyperbolic critical points and self-pulsing
(limit-cycle) solutions [66]. Using the small-signal approximation, we can compute the differential photocurrent signals at both the fundamental and the second harmonic resonances (see also Fig. 2):


ˆ _i_ 1 = _iA_ 1 �ˆ _b_ [out] 1,cw _[†]_ [ˆ] _[b]_ 1,ccw [out] _[e]_ _[−][iϕ]_ [1] _[ −]_ [ˆ] _[b]_ [out] 1,ccw _[†]_ [ˆ] _[b]_ 1,cw [out] _[e]_ _[iϕ]_ [1] [�] (21)

ˆ _i_ 2 = _iA_ 2 �ˆ _b_ [out] 2,cw _[†]_ [ˆ] _[b]_ 2,ccw [out] _[e]_ _[−][iϕ]_ [2] _[ −]_ [ˆ] _[b]_ [out] 2,ccw _[†]_ [ˆ] _[b]_ 2,cw [out] _[e]_ _[iϕ]_ [2] [�] (22)


Here _A_ 1 and _A_ 2 are constant factors determined by
the frequencies of the light and the responsivity of the



_χ ≈_


_ζ_ =



(19)
2



+ _χa_ ˆ _[†]_ 1 _,_ cw _[a]_ [ˆ] [2] _[,]_ [cw] [ +] _[ √]_ ~~_[κ]_~~ [1] ~~[ˆ]~~ _[b]_ 1 [in] _,_ cw [+] _[ √]_ ~~_[γ]_~~ [1] _[c]_ [ˆ] 1 [in] _,_ cw



_da_ ˆ 1 _,_ ccw



_κ_ 1 _[γ]_ [1]

2 [+] 2




[1] ˆ ˆ

_a_ 1 _,_ ccw + _iβ_ 1 _a_ 1 _,_ cw
2 [+] _[ iδ]_ [1] �



1 _,_ ccw = _−_ _κ_ 1

_dt_ � 2



+ _χa_ ˆ _[†]_ 1 _,_ ccw _[a]_ [ˆ] [2] _[,]_ [ccw] [ +] _[ √]_ ~~_[κ]_~~ [1] ~~[ˆ]~~ ~~_[b]_~~ 1 [in] _,_ ccw [+] _[ √]_ ~~_[γ]_~~ [1] _[c]_ [ˆ] [in] 1 _,_ ccw



(14)


(15)


(16)


(17)



_da_ ˆ 2 _,_ cw



_κ_ 2 _[γ]_ [2]

2 [+] 2



2 _,_ cw = _−_ _κ_ 2

_dt_ � 2




[2] ˆ ˆ

_a_ 2 _,_ cw + _iβ_ 2 _a_ 2 _,_ ccw
2 _[−]_ _[iδ]_ [2] �



_−_ [1]

2 _[χ][a]_ [ˆ] 1 [2] _,_ cw [+] _[ √]_ ~~_[κ]_~~ [2] ~~[ˆ]~~ ~~_[b]_~~ [in] 2 _,_ cw [+] _[ √]_ ~~_[γ]_~~ [2] _[c]_ [ˆ] 2 [in] _,_ cw



_da_ ˆ 2 _,_ ccw



_κ_ 2 _[γ]_ [2]

2 [+] 2




[2] ˆ ˆ

_a_ 2 _,_ ccw + _iβ_ 2 _a_ 2 _,_ cw
2 [+] _[ iδ]_ [2] �



2 _,_ ccw = _−_ _κ_ 2

_dt_ � 2



_−_ [1]

2 _[χ][a]_ [ˆ] 1 [2] _,_ ccw [+] _[ √]_ ~~_[κ]_~~ [2] ~~[ˆ]~~ _[b]_ [in] 2 _,_ ccw [+] _[ √]_ ~~_[γ]_~~ [2] _[c]_ [ˆ] 2 [in] _,_ ccw



In these equations, the index _j_ = 1 _,_ 2 in the field operators (ˆ _a_ _j_, [ˆ] _b_ _j_, ˆ _c_ _j_ ) stands for the fundamental _ω_ 1 and
second harmonic _ω_ 2 = 2 _ω_ 1 resonances. _κ_ _j_ and _γ_ _j_ are the
decay rates of the coupling and the intrinsic loss channels. Rayleigh scattering rate between CW and CCW
modes at each resonance _j_ is again characterized by _β_ _j_,

terms _χa_ ˆ _[†]_ 1 _[a]_ [ˆ] [2] [ indicate a multi-photon process in which]
one incident photon with _ω_ 2 breaks down into two photons of half the frequency _ω_ 1 = _ω_ 2 _/_ 2 (parametric down
conversion [52]), or its reverse, [1] 2 _[χ][a]_ [ˆ] 1 [2] [, indicating that two]

photons with _ω_ 1 combine into one photon with the double
frequency _ω_ 2 = 2 _ω_ 1 (second harmonic generation [53]).
These are quantum-coherent, energy-conserving, threewave mixing processes, which preserve the fundamental
commutation relations [54]. The rotation-induced frequency shifts ( _δ_ 1, _δ_ 2 ) are different for each resonance,
have opposite polarity between CW and CCW modes,
and can be approximated by _δ_ 2 = 2 _δ_ 1 (since _δ_ = [2] _λn_ _[πr]_ 0 [Ω]

improve the accuracy of the model, however, the dispersion effect should be taken into account in future exploration. The key parameter in this model is the nonlinear
modal coupling strength [48, 56]:



_χ_ = _[ϵ]_ [0]

ℏ



3 _χ_ (2) ( _r_ )
��� 4 ~~_√_~~ 2



4 ~~_√_~~



_u_ _[∗]_ 1 [(] _[z, r, θ]_ [)] [2] _[u]_ [2] [(] _[z, r, θ]_ [)] _[rdrdθdz]_ [ (18)]
2



where _u_ _[∗]_ 1 [(] _[z, r, θ]_ [) and] _[ u]_ [2] [(] _[z, r, θ]_ [) are the electric field]
profiles (in polar coordinates) of the fundamental and the
second harmonic eigenmodes of the gyroscopic resonator.
Given that our sensor is a ring resonator of radius _R_, it
is instructive to decompose _χ_ into cross-sectional modal
overlap _ζ_ and the remaining contributions. Following

[57], we approximate:


photodetectors. _e_ _[iϕ]_ [1] and _e_ _[iϕ]_ [2] are the propagation phase

maximal information out of the nonlinear wave-mixing

gyro.
The output of our quantum-optic nonlinear gyro
(QONG) is now characterized by a mean vector _⟨_ **i** _⟩_ and
a covariance matrix _⟨_ ∆ **i** [2] _⟩_ :


_⟨_ **i** _⟩_ = _⟨_ [ˆ] _i_ 1 _⟩_ (23)
� _⟨_ [ˆ] _i_ 2 _⟩_ �



5


examine the quantum fluctuations around a stable hyperbolic fixed point. On the other hand,
non-hyperbolic fixed points and non-steady state
attractors (such as limit cycles) require more sophisticated non-perturbative treatment (while their
implications for quantum correlations and sensing
remain unexplored). One such treatment involves
expanding the density operator in a non-diagonal
coherent state basis (so-called positive P representation), deriving a Fokker-Planck equivalent of the
Lindblad Master equation and simulating the associated stochastic dynamics [48]. However, to the
best of our knowledge, Fokker-Planck equations
corresponding to more than two bosonic operators

[66, 69] have not been well studied; our nonlinear
multi-resonant cavity quantum photonic gyro is described by 4 coupled Langevin equations and will
lead to an 8+1 dimensional Fokker Planck equation, which requires substantial computational resources and will be the subject of future investigations.


- In our approach, we have assumed idealized sources
and detectors in order to simplify our gyroscopic
model to physically most crucial components, and
thereby to unveil the fundamental informationtheoretic limits (in the same spirit as the analysis presented in Ref. [44] or Section 4 of Ref. [7]).
Future works will develop more detailed models
that can compute commonly accepted experimental metrics such as the integration-time dependent Allan deviation curve [70], for example, by
incorporating the quantum theory of photodetection [71, 72], which can explicitly take into account
photo-electron generation rates and detector integration times.


- Last but not least, we note that our present model
focuses on _χ_ [(2)] processes to delineate their effects
on the gyroscopic sensitivity. A more thorough
gyro model may also consider _χ_ [(3)] (Kerr-type self
modulation) nonlinearities, which may come into
effect at ultra-high quality factors and are found to
limit the sensitivity of the (otherwise) _linear_ gyroscope [7, 16]. While we shall take into account _χ_ [(3)]

processes in detailed comprehensive models in the
future (see Section IV), we note that Eqs. 14-17 are
fully applicable to material platforms, such as thin
film lithium niobate [56, 73], which possess prominent _χ_ [(2)] . Furthermore, unlike their linear counterparts, resonators with _χ_ [(2)] can be engineered to
exhibit negative Kerr shifts via cascaded secondorder effects [74], which can mitigate the intrinsic
positive Kerr shift; we shall investigate such cancellation schemes in our future works. On the other
hand, we would like to emphasize that _χ_ [(3)] processes, including even the Kerr shift, need not be
treated as a nuisance, but as extra complexities and
additional degrees of freedom that can be optimized



_⟨_ ∆ **i** [2] _⟩_ =



2 _⟨_ [ˆ] _i_ 1 [ˆ] _i_ 2 _⟩_ + _⟨_ [ˆ] _i_ 2 [ˆ] _i_ 1 _⟩_
_⟨_ [ˆ] _i_ [2] 1 _[⟩−⟨]_ [ˆ] _[i]_ [1] _[⟩]_ 2

_⟨_ [ˆ] _i_ 1 [ˆ] _i_ 2 _⟩_ + _⟨_ [ˆ] _i_ 2 [ˆ] _i_ 1 _⟩_

� 2 _−⟨_ [ˆ] _i_ 2 _⟩⟨_ [ˆ] _i_ 1 _⟩_ _⟨_ [ˆ] _i_ [2] 2



_⟨i_ 1 _i_ 2 _⟩_ + _⟨i_ 2 _i_ 1 _⟩_
_⟨_ [ˆ] _i_ [2] 1 _[⟩−⟨]_ [ˆ] _[i]_ [1] _[⟩]_ 2 _−⟨_ [ˆ] _i_ 1 _⟩⟨_ [ˆ] _i_ 2 _⟩_

_⟨_ [ˆ] _i_ 1 [ˆ] _i_ 2 _⟩_ + _⟨_ [ˆ] _i_ 2 [ˆ] _i_ 1 _⟩_ [ˆ] [ˆ] [ˆ] [2] [ˆ] 2



+ _⟨_ [ˆ] _i_ 2 [ˆ] _i_ 1 _⟩_ 2

2 _−⟨_ [ˆ] _i_ 2 _⟩⟨_ [ˆ] _i_ 1 _⟩_ _⟨_ [ˆ] _i_ [2] 2 _[⟩−⟨]_ [ˆ] _[i]_ [2] _[⟩]_



�



(24)


Assuming that the joint probability distribution of the
measured photocurrents follow a bi-variate Gaussian, we
can express the Fisher information [42] of our QONG:



_I_ ( _δ_ ) = ( _[d][⟨]_ **[i]** _[⟩]_




_[⟨]_ **[i]** _[⟩]_ _−_ 1 _d⟨_ **i** _⟩_

_dδ_ [)] _[T]_ _[ ⟨]_ [∆] **[i]** [2] _[⟩]_ ( _dδ_



_dδ_ [)] (25)



The details of the statistial analysis of the differential
currents are included in Appendix B. Then the sensitivity
is determined by Cramer-Rao bound [67]:


1
_δ_ min = (26)
~~�~~ _I_ ( _δ_ )


Similar to the linear gyroscope, here MDR is given by:


Ω min = _[λn]_ [0] (27)

2 _πR_ _[δ]_ [min]


Before we provide further estimation for particular
QONG implementation, we want to offer a few remarks
of our modeling approach:


  - In this paper, we have stuck to a Langevin description of our quantum gyro, which takes into account
quantum noise through the Langevin fluctuation
operator [ˆ] _b_ or ˆ _c_ in each coupling or dissipation channel (with the rates determined by the fluctuationdissipation theorem), preserving the fundamental
commutation relations [48].


We note that while the Langevin form is widely
utilized in many experimental situations [57], more
sophisticated theoretical analysis, delineating the
open-system quantum dynamics [68], can be performed using the density operator formalism and
the Master equation, which will be the subject
of future investigations. In particular, our simple perturbative approach restricts our solution to


to our advantage (see Section IV). For example, it
has been recently reported that the bistability effects associated with the Kerr-shift self-modulation

can even enhance sensitivities under appropriate
sensing schemes [75, 76].


b 2+ i 2 b 2


6


weak nonlinear coupling _χ ∼_ 10 [3] Hz in Eqs. 19). Only
recently, high quality wafer-scale TFLN becomes widely
available for realizing integrated photonic circuits with
nonlinear and electro-optic functionalities [73]. Associated with large _χ_ [(2)], low optical loss and strong nanophotonic confinement [84], TFLN devices offer orders of magnitude enhancements in nonlinear coupling _χ ∼_ 10 [6] Hz

[56].
Fig. 3 shows the design of a TFLN ring resonator which
can used as an QONG. Note that feeder waveguides
of different dimensions, frequency cutoffs, and dispersion characteristics, can be designed to selectively couple to the fundamental (1590nm) and the second harmonic (795nm) modes [85], and their coupling rates can
be further tuned by TFLN electro-optics [86]. To realize
strong nonlinear coupling _χ_ between the two resonances,
two zeroth-order transverse electric eigenmodes (TE00)
can be (quasi-)phase-matched [56] via periodic poling [87]
that achieves crystal domain inversion, leading to periodically varying nonlinear susceptibility _χ_ [(2)] which compensates wave vector mismatch between the fundamental
and the second harmonic modes _k_ _χ_ = _k_ ( _ω_ 2 ) _−_ 2 _k_ ( _ω_ 1 ) [56].
Apart from the phase-matched resonator itself, a fully integrated QONG can be implemented in TFLN, incorporating flip-chip bonded semiconductor lasers [88] and heterogeneously integrated uni-travelling carrier photodetectors [89]. Furthermore, we note that TFLN comes
with unique electro-optic control capabilities [73] which
can be used for tuning resonator parameters such as the
coupling rates to the waveguides [90], managing long
term temperature stability, cancelling thermal drifts and
electronic noise [15, 91], and performing signal processing

[92].


FIG. 3. The 3D schematic (not drawn to scale) of quasi-phasematching (QPM) achieved by periodic poling. Poled rings are
used to form quasi-phase matched structures. Semiconductor
lasers [88] and photodetectors [89] are also integrated on the
chip. The numerically simulated field profiles of both the
fundamental frequency (1590 nm) and the second harmonic
(795 nm) cavity modes are shown in the inset.


In our gyroscopic model, intrinsic losses _γ_ and backscattering rates _β_ should be treated as “fixed” parameters which depend on the experimentally feasible characteristics of a particular implementation platform, such
as residual material losses and surface roughness due to
fabrication imperfections. In thin film lithium niobate,
intrinsic quality factors reaching _∼_ 10 [8] have been demonstrated [93], and we expect proportionate back-scattering
rates with the same order of magnitude. It is important to realize that, apart from _γ_ and _β_, almost all other





FIG. 2. The schematic of the nonlinear micro-ring gyroscope.
The input light is injected at four waveguide ports _b_ [in] 1 [(CW)]
/ _b_ [in] 1 [(CCW) and] _[ b]_ [in] 2 [(CW) /] _[ b]_ [in] 2 [(CCW). The input/output]
and loss channels for the second harmonic light are expressed
by blue arrows. The output light is measured by a joint measurement using the differential currents at both output ports
( _b_ [out] 1 and _b_ [out] 2 ). The accuracy of the measurement is determined by evaluating the quantum Fisher information of the
output light.


**C.** **Thin film lithium niobate as an implementation**
**platform**


Our nonlinear multi-resonant cavity quantum photonic
gyro (or quantum-optic nonlinear gyro QONG in short)
can be implemented in any thin film material platform,
including LiNbO3 [73], AlN [77], SiC [78], GaAs [79], etc,
which has prominent _χ_ [(2)] . In this work we consider thin
film lithium niobate (TFLN) as a particularly promising
platform, as it has gained widespread popularity for realizing quantum-grade ultra-low loss photonic integrated
circuits [80, 81]. Indeed, lithium niobate has been traditionally employed in quantum optics applications as
a nonlinear medium for generating squeezed light and
entangled photon states [82, 83]. However, traditional
LN crystals are bulky and suffer from relatively limited strength of light-matter interactions (leading to very


parameters can be designed, engineered and optimized,
including injection powers, coupling rates, resonator radius, resonator waveguide cross section and dispersion as
well as quasi-phase matching processes. We will utilize
these parameters as degrees of freedom (DoF) in optimizing the Fisher Information and hence the minimum detectable rotation (MDR) of our QONG (as compared to
the linear gyro). While any optimization algorithm can
be employed, gradient-free global optimization methods
are most suitable for a relatively low-dimensional problem like our two-resonance gyro (where about 5–10 DoFs
can be optimized). We will use Bayesian optimization,
a simple but powerful machine-learning-based optimization algorithm which requires relatively few function evaluations (as compared to other heuristic methods such as
simulated annealing and evolutionary algorithms [94, 95])
and has been observed to be particularly effective for optimizing _∼_ 20 DoFs [43].


**III.** **RESULTS**


As noted above, the Fisher Information and the Minimum Detectable Rotation (MDR) of the gyroscope is
determined by various parameters and can be optimized
by judiciously adjusting their values. In our design, the
operational wavelengths (of the input/output light) are
fixed at _λ_ 1 = 1590 nm and at _λ_ 2 =795 nm. The material property of TFLN is taken from the literature [84]:
the refractive index is _n_ = 2 _._ 2 while the second order
nonlinear susceptibility is _χ_ [(2)] = 30 pm/V. The intrinsic quality factors are fixed at _Q_ _i_ 1 = 10 [7] for the 1590
nm and _Q_ _i_ 2 = 10 [6] for the 795 nm. The Rayleigh scattering rates for both cavity modes _β_ 1 = 5 _._ 4 _×_ 10 [4] Hz
and _β_ 2 = 5 _._ 4 _×_ 10 [5] Hz are inferred by adjusting the
literature-reported values [16] to the quality factors _Q_ _i_
of our TFLN platform. We have also fixed the radius of
the resonator at _R_ = 20 mm as well as the cross-sectional
dimensions of the resonator waveguide (1 _._ 2 µm width
_×_ 0 _._ 6 µm thickness) and the fabrication side wall angle
of 75 _[◦]_, leading to a cross-sectional area of 0 _._ 8 µm [2] . The
two TE00 modes have phase mismatch of 1 _._ 354 µm _[−]_ [1],
which can be compensated by poling with a period of
4 _._ 64 µm. Based on Eqs. 19, the quasi-phase matched
_χ_ [(2)] [56], and the numerically simulated modal overlapping factor _ζ_ = 1 _._ 18 _/_ µm, the nonlinear coupling strength
is _χ_ = 1 _._ 26 _×_ 10 [6] Hz, which is independent of the injection
schemes. The rest of the parameters remain to be determined, including the injection power at the fundamental
and the second harmonics _P_ 1 and _P_ 2, the quality factors
due to coupling to the waveguides for each cavity mode:
_Q_ _c_ 1 and _Q_ _c_ 2 . These four parameters will be determined
by Bayesian optimization. We will investigate gyroscopic
performance under different injection schemes including
(1) coherent state input at the second harmonic ( _λ_ 2 ), (2)
coherent state input at the sub-harmonic ( _λ_ 1 ), and (3)
coherent state inputs at both second and sub-harmonics
( _λ_ 1 and _λ_ 2 ).



7


**A.** **Optical parametric oscillator gyro (coherent**
**injection at second harmonic)**


First, we study the performance of an optical parametric oscillator gyroscope under the coherent injection
at the second harmonic frequency. As shown in Fig.
4(a), classical laser light with a wavelength _λ_ 2 = 795
nm is injected from opposite directions from the waveguide ports _b_ [in] 2,cw [and] _[ b]_ [in] 2,ccw [, while no light is injected from]
the waveguide port _b_ [in] 1,cw [or] _[ b]_ [in] 1,cw [, i.e.,] _[ P]_ [1] [= 0. The care-]
fully phase-matched fundamental and second harmonic
modes facilitate parametric down conversion, in which
one photon with higher frequency (shorter wavelength
_λ_ 2 breaks down into two photons with half the frequency
(longer wavelength _λ_ 1 ), generating phase-squeezed signals [48]. First we investigate the mininum detectable
rotation (MDR) as a function of the input power _P_ 2 and
the coupling factor _Q_ _c_ 2 . Using Bayesian optimization, we
identify a high sensitivity regime, that is, low MDR, as
shown in the 2D density plot of MDR in terms of _P_ 2 and

eter space where _Q_ _c_ 2 ranges from 5 _×_ 10 [5] to 6 _×_ 10 [5] and

_P_ 2 ranges from 20 mW to 30 mW. At the second harmonic injection, the selection of _P_ 2 is determined by the
critical power _P_ _c_, below which the steady-state solutions
of the system become unstable. This phenomenon has
been discussed in details by Drummond [58]. Here _P_ _c_ =
14.05 mW such that _P_ 2 should be larger than this value.
Within this region, small MDR (0 - 1.7 _[◦]_ /h) is observed
(indicated by rainbow colors), showing that high sensitivity is achieved for a sizable parameter range such that the
enhanced sensitivity is not an isolated singularity. The
lowest MDR (Ω min _<_ 0 _._ 25 _[◦]_ /h) appears in the narrow
purple band. Outside this region, MDR gradually increases as the color becomes more greenish and reddish,
indicating reduced sensitivity. In principle, as the rotation rate increases, the difference between the CW and
CCW mode becomes more significant. To benchmark
the gyroscope performance, we compared the sensitivity
of our optical parametric oscillator (OPO) gyro under the
second harmonic injection (solid blue line) with the sensitivity of a standard linear gyroscope (solid red line) in
Fig. 4(c). The optimal coupling factors for the OPO gyro
are _Q_ _c_ 1 = 1 _._ 018 _×_ 10 [5] and _Q_ _c_ 2 = 5 _._ 462 _×_ 10 [5], both discovered by Bayesian optimization. Meanwhile, the highest
sensitivity of the linear gyroscope (Ω min = 4 _._ 465 _×_ 10 _[−]_ [3]

_◦_ 6 7
/h) is found at _Q_ _c_ 1 = 9 _._ 58 _×_ 10 _≈_ 10 . Note that,
in the limit of vanishing _β_ 1, the lowest linear gyro MDR
is achieved when _κ_ 1 = _γ_ 1 (see Eq. 13). Since _Q_ _i_ 1 is
fixed at 10 [7], the optimal _Q_ _c_ 1 for the linear gyro is expected to be close but not exactly equal to this value,


8



considering the influence of the small but non-zero backscattering. As the input power is increased from 20 mW
to 30 mW, the MDR of the OPO gyro drops from _∼_
0.42 _[◦]_ /h down to near zero and rises back to _∼_ 1.21 _[◦]_ /h
with a local minimum at 23.507 mW, corresponding to
the optimal sensitivity point. We also found that the
optimal-sensitivity point is associated with 9.9 dB phase
squeezing at an experimentally feasible value on a TFLN
platform [80]. Meanwhile, the MDR of the linear gyroscope remains _>_ 0 _._ 49 _[◦]_ /h, which demonstrates that the
OPO gyro is _∼_ 124.4 _×_ more sensitive than the linear
gyro under the same injection power, resonator size and
intrinsic quality factors. In order to visualize this effect,
we investigated the mean current values as a function of
the rotation rate Ωat different frequencies in Fig. 4(d).
The mean values of the output differential currents at
the subharomonic ( _< i_ 1 _>_ ) and the second harmonic
( _< i_ 2 _>_ ) are expressed by the solid blue and red line respectively, while that of the linear gyroscope at the same
power consumption is expressed by the solid green line
for reference. It is shown that as Ωincreases from 0 - 100
_◦_ /h, _< i_ 1 _>_ increases from 0 - 0.43 nA, _< i_ 2 _>_ increases
from 0 - 0.4 nA while the output current of the linear
gyroscope increases from 0 - 0.17 nA. This result shows
that the nonlinear eigenmode dispersion, as discussed in
Section II B, produces stronger output signals (differential currents) at both wavelengths compared to the linear

gyroscope.


Ω min (°/h)



(a) b out2,ccw b out2,cw





~~1~~ .5


1.0











0.5


0.0



b 1,cwout b 1,ccwout





0.5


0.4


0.3


0.2


0.1







1





0.1


0.01



20 22 24 26 28 30

P 2 (mW)



0.0
20 40 60 80 100

Ω min (°/h)



FIG. 4. (a) The schematic of the second harmonic injection
scheme. The input light is only injected at the second harmonic (blue arrow). (b) 2D density plot of the sensitivity
at second harmonic injection. The sensitivity (MDR) is expressed as a function of the input power _P_ 2 and the quality
factor due to coupling loss of the second harmonic cavity mode
_Q_ _c_ 2 . (c) 1D plot of the sensitivity of the second harmonic injection scheme (blue) and the standard linear gyroscope (red)
at optimal _Q_ _c_ in terms of the input power. (d) 1D linear plot
of the mean differential current of the output light at fundamental frequency (blue), second harmonic (green) and the
standard linear gyroscope (red).



**B.** **Coherent injection at the fundamental**
**frequency**


Aside from injecting light at the second harmonic,
we also investigated the scheme of the fundamental frequency (subharmonic) injection. As shown in Fig. 5(a),
the input light at the wavelength _λ_ 1 = 1590 nm is injected from the waveguide ports _b_ [in] 1,cw [and] _[ b]_ [in] 1,cw [while]
_P_ 2 = 0, stimulating intra-cavity up-conversion (two photons of lower energy are combined to one photon of higher
energy). We study the sensitivity (MDR) in terms of _P_ 1
and _Q_ _c_ 1, as indicated by the 2D density plot Fig. 5(b),
in which variations in MDR again show up in rainbow
colors. In Fig. 5(b) we mapped over the parameter
space where _Q_ _c_ 1 ranges from 6 _×_ 10 [6] to 7 _×_ 10 [6] and _P_ 1
ranges from 0 _._ 9 _µW_ to 1 _µW_ . Note that much lower
power injection is required at this injection scheme compared to coherent injection at the second harmonic, related to the fact that the steady-state solutions of the
cavity modes are stable only when _P_ 1 is below the critical power when the second harmonic injection is absent

[58]. Here the critical power is _P_ _c_ = 3 _._ 24 mW. Only
solutions of _P_ 1 smaller than this value are stable, resulting in orders of magnitude lower power consumption. In
Fig. 5(b), MDR varies from 0 - 5 _[◦]_ /h across the entire
parameter space. The lowest MDR is found in a narrow band-like region. The mean values of the output
currents are also studied here. To better evaluate the
gyroscope performance, we compared it with the linear
gyroscope at the same power consumption. Figure 5(c)
shows the sensitivity of the fundamental frequency injection (solid blue line) and the linear gyroscope (solid red
line) in terms of the injection power at fixed optimal Q
factors ( _Q_ _c_ 1 = 6 _._ 747 _×_ 10 [6] _, Q_ _c_ 2 = 6 _._ 675 _×_ 10 [7] ), which
are determined by Bayesian optimization, and optimal
_Q_ _c_ = 9 _._ 58 _×_ 10 [6] in the linear gyro. As _P_ 1 increases from
0 _._ 9 _µW_ to 1 _µW_, MDR drops from _∼_ 0.46 _[◦]_ /h down to
near zero at 0 _._ 945 _µW_, then rises back to _∼_ 0.49 _[◦]_ /h.
Meanwhile, the sensitivity of the linear gyroscope monotonically but slowly decreases from _∼_ 89.78 _[◦]_ /h to _∼_
85.17 _[◦]_ /h. The optimal sensitivity Ω min = 0 _._ 093 _[◦]_ /h is
found at _P_ 1 = 0 _._ 945 _µW_ . At the optimal point, a surprisingly high sensitivity improvement of _∼_ 942.5 _×_ is
observed (0.093 _[◦]_ /h vs 87.62 _[◦]_ /h). Most importantly,
the fundamental frequency injection scheme merges high
sensitivity and low power consumption together in a compact form, which shows great potential in practical applications. Similar to the analysis in Section III A, the
mean differential currents ( _< i_ 1 _>_, _< i_ 2 _>_ and linear)
as a function of the rotation rate Ωare shown in Fig.
5(d) in solid blue, red and green lines. As Ωincreases
from 0 - 100 _[◦]_ /h, _< i_ 1 _>_ increases from 0 - 0.05 pA,
_< i_ 2 _>_ increases from 0 - 0.0062 pA and the output differential current of the linear gyroscope increases from
0 - 0.0069 pA. The differential currents are in the pA
range, not the nA range, again because of much weaker
input power. It is shown that the sensitivity of _< i_ 1 _>_
is almost 10 _×_ larger than that of _< i_ 2 _>_ and that of


the output current in the linear gyroscope, suggesting
that, even though very little second harmonic power is
ultimately extracted, the presence of a non-linearly interacting second harmonic mode critically enhances the
sensitivity of the fundamental mode.


Ω min (°/h)



(a) b out2,ccw b out2,cw







b 1,cwout b 1,ccwout









5


4


3


~~2~~


~~1~~


0



1000


100









10


1





0.1


0.01
0.90 0.92 0.94 0.96 0.98 1.00

P 1 (µW)



0.06


0.05


0.04


0.03


0.02


0.01



0.00
20 40 60 80 100

Ω min (°/h)



FIG. 5. (a) The schematic of the fundamental frequency (subharmonic) injection scheme. The input light is only injected
at the fundamental frequency (red arrow). (b) 2D density
plot of the sensitivity at the fundamental frequency injection
scheme. The sensitivity (MDR) is expressed as a function of
the input power _P_ 1 and the quality factor due to coupling
loss of the cavity mode _Q_ _c_ 1 . (c) 1D plot of the sensitivity
of the fundamental frequency injection scheme (blue) and the
standard linear gyroscope (red) at optimal _Q_ _c_ in terms of the
input power. The inset shows the magnified plot of the critical region. (d) 1D linear plot of the mean differential current
of the output light at fundamental frequency (blue), second
harmonic (green) and the standard linear gyroscope (red).


**C.** **Dual frequency injection**


For the sake of completeness, we also studied the dual
injection scheme (Fig. 6a) where coherent light is injected
at both fundamental and second harmonics ( _λ_ 1 = 1590
nm and _λ_ 2 = 795 nm). Here, we optimize four independent parameters: _P_ 1, _P_ 2, _Q_ _c_ 1, and _Q_ _c_ 2 . The 2D density
plot of the sensitivity (MDR) in terms of _P_ 1 and _P_ 2 is
shown in Fig. 6(b). Here _Q_ _c_ 1 and _Q_ _c_ 2 are fixed at the
optimal values of 4 _._ 353 _×_ 10 [5] and 8 _._ 769 _×_ 10 [6], again discovered by Bayesian optimization. In Fig. 6(b), _P_ 1 ranges
from 1 mW to 2 mW and _P_ 2 ranges from 1 mW to 2
mW. Similar to the scheme of fundamental frequency injection, we found that low input power is also necessary
for high sensitivity, which is beneficial for integrated optical gyroscopes. As shown in the figure, MDR ranges
from 0 - 1.4 _[◦]_ /h across the entire parameter space. The
region of the lowest MDR is expressed by a narrow purple
band in the figure while outside this region MDR gradually increases. We also compare the MDR of the dual
injection scheme (solid blue line) with the linear gyro


9


scope (solid red line), as shown in Fig. 6(c). Note that
in the figure the x-axis denotes the total input power _P_,
which equals to _P_ 1 + _P_ 2 for the dual frequency injection

quency injection drops from _∼_ 0 _._ 88 _[◦]_ /h down to near zero
as _P_ increases from 3 mW to 3.373 mW, then rises back
to _∼_ 0.762 _[◦]_ /h as _P_ increases to 4 mW while sensitivity
of the linear gyroscope drops from 1.555 _[◦]_ /h to 1.347 _[◦]_ /h
within the same range of injection power. At the optimal
power (3.373 mW), a high sensitivity of 0.013 _[◦]_ /h is observed, leading to a substantial sensitivity improvement
of _∼_ 113.1 _×_ over the linear gyroscope (0.013 _[◦]_ /h vs 1.47
_◦_ /h). To better understand the influence of rotation, the
mean output currents are shown in Fig. 6(d). As the rotation rate Ωincreases from 0 - 100 _[◦]_ /h, _< i_ 1 _>_, _< i_ 2 _>_
and the mean differential current of the linear gyroscope
monotonically increases from 0 to 5.3 pA, 11.1 pA and
24.7 pA respectively. Note that here neither the sub nor
the second harmonic mode shows stronger output current compared to the linear gyroscope. This is because
the injection power of the linear gyroscope equals to the
summation of both the sub and the second harmonic injection. Nonetheless, significant sensitivity improvement
is still observed in this case due to the combination of
the nonlinear coupling and the generation of the phasesqueezed photons.


Ω min (°/h)



(a)

b out2,ccw b out2,cw



b out2,ccw









b 1,cwout b 1,ccwout



10





~~1~~ .25


1.00


0.75


0.50


~~0~~ .25


0.00





30


25


20


15


10


5



1



0.1


0.01



0.001
3.0 3.2 3.4 3.6 3.8 4.0

P (mW)



0
20 40 60 80 100

Ω min (°/h)



FIG. 6. (a) The schematic of the dual (sub-second harmonic)
injection scheme. The input light is only injected at both
the second (blue arrow) and the fundamental frequency (red
arrow). (b) 2D density plot of the sensitivity at the dual injection scheme. The sensitivity (MDR) is expressed as a function
of the input power _P_ 1 and _P_ 2 . (c) 1D plot of the sensitivity
of the dual injection scheme (blue) and the standard linear
gyroscope (red) at optimal _Q_ _c_ in terms of the input power.
The inset shows the magnified plot of the critical region. (d)
1D linear plot of the mean differential current of the output
light at the fundamental frequency (blue), second harmonic
(green) and the standard linear gyroscope (red).


**D.** **Discussion**


Table I summarizes the maximal sensitivity enhancement factors (over the linear baseline) that can obtained
in multiple operational regimes over a wide range of
critical power requirements. Under the optimal secondharmonic injection at _≈_ 23 _._ 5 mW, a 9.9 dB quadrature squeezing is predicted, where our nonlinear multiresonant cavity quantum photonics gyro (or quantumoptic nonlinear gyro QONG in short) can be nearly
124 _._ 4 _×_ more sensitive than an optimized linear gyro with
the same radius, intrinsic quality factor and power budget, allowing for a minimum detectable rotation (MDR)
as small as 0.0044 _[◦]_ /h. Alternatively, even larger enhancement factors can be obtained at lower powers under the fundamental and the dual frequency injection
schemes. The dual frequency injection scheme achieves
near 7 _×_ sensitivity improvement over the fundamental frequency injection scheme (0.013 _[◦]_ /h vs 0.093 _[◦]_ /h),
which could be the result of the extra squeezed photons
generated by the process of parametric down conversion.

either of our fundamental or second-harmonic injection
scheme, we measured the output signals at both the fundamental and the second harmonic frequencies in order to
fully utilize the input pump power (which gets converted
into both harmonics), setting up a fair comparison to a
linear gyro under the same pump power. For a more
conservative comparison, one may argue for using dual
inputs and outputs in the linear case. Aside from the
fact that having to use two different frequency lasers can
be disadvantageous, a simple calculation readily shows
that measuring two _non-interacting_ resonances in a linear gyro can offer only up to _√_ 2 _×_ improvement (under

the same power budgets)—in fact, much less than _√_ 2 due

to the smaller _Q_ _i_ 2 —highlighting that nonlinear effects are
indeed indispensable for significant sensitivity enhancements. Most importantly, the crucial insight we have
drawn from our investigations is to realize that multiple
resonances in a nonlinear resonator can be engineered
to reinforce each other through nonlinear wave mixing,
and can be used as powerful degrees of freedom to optimize sensitivities. This critical realization suggests an
exciting future direction: to generalize our QONG from
just two resonances to many more nonlinearly interacting
resonances (see also Section IV), which may lead to even
better sensitivities and functionalities (approaching the
ultimate Heisenberg limit).


**IV.** **SUMMARY AND OUTLOOK**


We have introduced a new type of quantum light gyroscopes based on nonlinear multi-resonant cavity quantum photonics (quantum-optic nonlinear gyro or QONG



10

|Col1|P1 (mW)|P2 (mW)|Qc1|Qc2|Ωmin (°/h)|<Y> (dB)|
|---|---|---|---|---|---|---|
|Linear|23.507|None|9.58*106|None|0.5555|None|
|Second harmonic|None|23.507|1.018*105|5.462*105|0.004465|9.91|
|Sensitivity enhancement factor: 124.4×|Sensitivity enhancement factor: 124.4×|Sensitivity enhancement factor: 124.4×|Sensitivity enhancement factor: 124.4×|Sensitivity enhancement factor: 124.4×|Sensitivity enhancement factor: 124.4×|Sensitivity enhancement factor: 124.4×|
|Linear|0.000945|None|9.58*106|None|87.6183|None|
|Fundamental|0.000945|None|6.747*106|6.765*107|0.09296|4.8|
|Sensitivity enhancement factor: 942.5×|Sensitivity enhancement factor: 942.5×|Sensitivity enhancement factor: 942.5×|Sensitivity enhancement factor: 942.5×|Sensitivity enhancement factor: 942.5×|Sensitivity enhancement factor: 942.5×|Sensitivity enhancement factor: 942.5×|
|Linear|3.373|None|9.58*106|None|1.4666|None|
|Dual|1.5|1.873|4.353*105|8.769*106|0.01296|5.09|
|Sensitivity enhancement factor: 113.1×|Sensitivity enhancement factor: 113.1×|Sensitivity enhancement factor: 113.1×|Sensitivity enhancement factor: 113.1×|Sensitivity enhancement factor: 113.1×|Sensitivity enhancement factor: 113.1×|Sensitivity enhancement factor: 113.1×|



TABLE I. Optimal sensitivities of various injection schemes


in short). Specifically, we analyzed and optimized the
quantum-enhanced gyroscopic sensitivity of a doubly resonant _χ_ [(2)] cavity, revealing that, under quantum noise
conditions, ≳ 900 _×_ enhancement is possible over the clas
light that our current design, which uses two resonances,
represents only an elementary step and a relatively simple example of an QONG. In future works, we will develop a _comprehensive_ QONG inertial sensing paradigm,
where a synergistic amalgamation of both quadratic _χ_ [(2)]

and cubic _χ_ [(3)] nonlinearities, along with multiple intermixing resonances, mutually reinforced Sagnac shifts,
co-arising quantum correlations, electro-optics dynamical control and geometry-induced anomalous dispersion
effects, can unleash extraordinary complexities and freedoms, which can be fully exploited by state-of-the-art
optimization techniques [98–101] in order to identify unprecedented regimes for gyroscopic operation and sensitivities. A full incarnation of an QONG can be described by a Heisenberg-Langevin system of the form (or
an equivalent density-operator Master equation [66]):



_da_ ˆ _[µ]_
_j_
_dt_ [=] � _iω_ _j_ + _iδ_ _j_ _[µ]_ [(Ω)] _[ −]_ _[κ]_ 2 _[j]_




_[j]_

2 _[−]_ _[γ]_ 2 _[j]_



2



� _a_ ˆ _[µ]_ _j_ [+] _[ iβ]_ _[j]_ _[a]_ [ˆ] _[ν]_ _j_



ˆ

+ � _f_ _klαβ_ [(2)] � _a_ _[α]_ _k_ _[,]_ [ ˆ] _[a]_ _[β]_ _l_ _[,]_ [ (ˆ] _[a]_ _k_ _[α]_ [)] _[†]_ _[,]_ [ (ˆ] _[a]_ _[β]_ _l_ [)] _[†]_ [�]

_klαβ_



ˆ

+ � _f_ _klmαβθ_ [(3)] � _a_ _[α]_ _k_ _[,]_ [ ˆ] _[a]_ _[β]_ _l_ _[,]_ [ ˆ] _[a]_ _m_ _[θ]_ _[,]_ [ (ˆ] _[a]_ _[α]_ _k_ [)] _[†]_ _[,]_ [ (ˆ] _[a]_ _[β]_ _l_ [)] _[†]_ _[,]_ [ (ˆ] _[a]_ _m_ _[θ]_ [)] _[†]_ [�]

_klmαβθ_



_κ_ _[c]_ _jk_ _[a]_ [ˆ] _[µ]_ _jk,in_ [+] �


_k_



� _γ_ _jk_ _[r]_ _[η]_ [ˆ] _jk_ _[µ]_ (28)



+
�


_k_



�



for a selected set of carefully phase-matched and
dispersion-engineered resonances _{ω_ _j_ _, j_ = 1 _, ..., N_ _}_ .
Here, _δ_ _[µ]_ (Ω) _, µ ∈{_ cw,ccw _}_, is the rotation-dependent
Sagnac shift in the CW or CCW mode at each resonance. The functions _f_ [(2)] and _f_ [(3)] are polynomials
of the annihilation and creation operators, representing all possible quantum-coherent three-wave mixing and


four-wave mixing interactions between the selected resonances; these processes include sum and difference frequency generations of different orders and combinations
as well as Kerr-variety self-phase and cross-phase modulation, and even cascaded processes [102]. It is important to note that the strengths of different _f_ [(2)] and _f_ [(3)]

terms are determined by nonlinear coupling factors [57]
which characterize the field concentration and nonlinear overlaps of the modes of the photonic resonator and
can be computed from nanophotonic simulations. Therefore, on-chip structural parameters, ranging from a few
simple shape parameters to entire permittivity distributions, can serve as design degrees of freedom [103], by
which we can engineer and optimize the different nonlinear processes (e.g. their relative contributions). The
outputs of this multi-resonance system are collected by
multiple waveguide ports and are set to passively interfere with each other and/or go through active electrooptics pulse processing (readily achievable on a TFLN
platform [73]) before arriving at multiple photodetectors
to yield multiple photocurrent signals **i** = _{_ [ˆ] _i_ 1 _, ...,_ [ˆ] _i_ _M_ _}_ .
From these multi-variable (vector-valued) measurements,
one can perform deep inferential analysis (such as advanced Bayesian computing [104]) to deduce the underlying non-inertial motion; the sensitivity of the entire process can be characterized by an end-to-end computation
of Fisher Information, which will serve as an optimization
figure of merit. We recognize tremendous opportunity in
analyzing and optimizing such a system with increasing
levels of mathematical and computational vigor, starting from steady-state analysis, small-signal modeling,
classical stochastic simulations, to the non-perturbative
quantum phase-space apparatus involving positive Prepresentations, Fokker-Planck equations and stochastic
calculus [48, 66], from few-parameter deterministic global
optimization [99, 105], multi-parameter Bayesian optimization [43] and evolutionary algorithms [106], machinelearning assisted hybrid optimization [107], and Monte
Carlo gradient computations [101] to billion-voxel topology optimization [108] and full end-to-end inverse design

[109] of the entire workflow from the underlying resonator
geometry to multi-variable inferential processes. Experimentally, thin film lithium niobate (TFLN) continues
to offer the most suitable platform which features stateof-the-art on-chip frequency combs, pulse shaping, frequency shifting and ultra-fast signal processing capabilities [81, 110–112].


**ACKNOWLEDGMENTS**


We thank Charles Roques-Carmes, Steven G. Johnson, Kiyoul Yang and Michael Larsen for informative
discussions. Financial support was provided by generous
gifts from the Virginia Tech Foundation. VK thanks the
late Stavros Katsanevas for pointing out the new runs of
VIRGO based on quantum mechanical states in November of 2018.



11


**Appendix A: Steady state solutions**


As discussed in Section II B, the nonlinear coupled
equations are solved by linearization. The classical scalar
valued amplitudes _α_ are obtained from the steady state
analysis of Eqs. 14-17. To evaluate the steady state solutions, the noise terms containing the quantum operators
are omitted. The equations are thus simplified as follows:



Next, the steady state solutions are hence obtained by
solving the equations _F_ ( _f_ 1 _, f_ 2 _, f_ 3 _, f_ 4 ) = 0. Aside from
the cavity modes _a_ _n,cw/ccw_, the input fields are also expressed as the steady states _b_ _n,cw/ccw_ . These values are
determined by the input power _P_ _n_ at both waveguide
ports as discussed in Equation 3. Here we fix _b_ _n_ as
real values, which reduces the phase noise as reported
by Dowling [12]. At different injection schemes, different
arrangements of _b_ _n_ are employed. For example, _b_ 2 = 0
at when the input light is injected at the fundamental
frequency and _b_ 1 = 0 at the second harmonic injection. Though the steady state solutions of a similar system has been studied by Drummond [58], in which the
analytical solutions are given at each injection scheme.
In our system, however, the rotation-induced frequency
shift _δ_ _n_ and the Rayleigh back-scattering _β_ _n_ which introduces cross-coupling between the CW and the CCW
modes make it impossible to calculate the analytical solution, hence we calculated the numerical solutions instead.
Since these equations are nonlinear equations, multiple
solutions are expected at each set of parameters. In order to discover the steady state solutions, linear stability
analysis is performed [113, 114]. By checking the eigen
values of the Jacobian matrix [115] associated with each
set of solution we can determine the stability of these solutions. The Jacobian matrix J of Eqs A1-A4 is obtained
by taking the gradient over a vector of the unknown variables _a_ n,cw/ccw :


_J_ = _∇F_ _|_ _a_ n,cw/ccw (A5)


Note that in Equation A5 the function system _F_ and
the variables _a_ n,cw/ccw are both vectors, hence the gradient operator _∇_ generates a matrix _J_ instead of a vector.



_κ_ 1
_f_ 1 =
� 2




[1]

_a_ 1,cw _−_ _iβ_ 1 _a_ 1,ccw
2 _[−]_ _[iδ]_ [1] �



1 _[γ]_ [1]

2 [+] 2



2 2 (A1)


_−_
_χa_ _[∗]_ 1,cw _[a]_ [2,cw] _[−√]_ ~~_[κ]_~~ [1] _[b]_ [in] 1,cw



_κ_ 1
_f_ 2 =
� 2




[1]

_a_ 1,ccw _−_ _iβ_ 1 _a_ 1,cw
2 [+] _[ iδ]_ [1] �



1 _[γ]_ [1]

2 [+] 2



2 2 (A2)


_−_
_χa_ _[∗]_ 1,ccw _[a]_ [2,ccw] _[−√]_ ~~_[κ]_~~ [1] ~~_[b]_~~ [in] 1,ccw



_κ_ 2
_f_ 3 =
� 2




[2]

_a_ 2,cw _−_ _iβ_ 2 _a_ 2,ccw
2 _[−]_ _[iδ]_ [2] �



2 _[γ]_ [2]

2 [+] 2



(A3)

[1] 2 _[χa]_ 1,cw [2] _[−√]_ ~~_[κ]_~~ [2] _[b]_ [in] 2,cw



+ [1]



_κ_ 2
_f_ 4 =
� 2




[2]

_a_ 2,ccw _−_ _iβ_ 2 _a_ 2,cw
2 [+] _[ iδ]_ [2] �



2 _[γ]_ [2]

2 [+] 2



(A4)

[1] 2 _[χa]_ 1,ccw [2] _[−√]_ ~~_[κ]_~~ [2] ~~_[b]_~~ [in] 2,ccw



+ [1]


When the real part of the eigen values of the matrix is
negative, the solution is stable and can be used for further calculation.


**Appendix B: The algebra of the quantum operators**


The system is assumed to be quantum-limited, meaning that the shot noise is considered as the main source
of noise. To this end, it is necessary to investigate the
statistical properties of the output light. As discussed in
Section II B, the output light are expressed by the operators [ˆ] _b_ [out]
n,cw/ccw [. As shown in Fig. 2, the output light]

is measured by homodyne detection that [ˆ] _b_ [out] n,cw [and ˆ] _[b]_ [out] n,ccw
are coupled with each other before being detected by two
independent photodetectors:



operators:



12


_b_ [out] n,cw/ccw [=] _[ X]_ n,cw/ccw [out] [+] _[ iY]_ n,cw/ccw [ out] (B11)

_b_ [out] n,cw/ccw _[∗]_ [=] _[ X]_ n,cw/ccw [out] _[−]_ _[iY]_ n,cw/ccw [ out] (B12)



ˆ _b_ 1+ = �ˆ _b_ [out] 1,cw _[e]_ _[−][iϕ]_ [1] [ +] _[ i]_ [ˆ] _[b]_ [out] 1,ccw _[e]_ _[iϕ]_ [1] [�] _/√_


ˆ
_b_ 1 _−_ = � _i_ [ˆ] _b_ [out] 1,cw _[e]_ _[−][iϕ]_ [1] [ + ˆ] _[b]_ 1,ccw [out] _[e]_ _[iϕ]_ [1] [�] _/√_

ˆ _b_ 2+ = �ˆ _b_ [out] 2,cw _[e]_ _[−][iϕ]_ [2] [ +] _[ i]_ [ˆ] _[b]_ 2,ccw [out] _[e]_ _[iϕ]_ [2] [�] _/√_


ˆ
_b_ 2 _−_ = � _i_ [ˆ] _b_ [out] 2,cw _[e]_ _[−][iϕ]_ [2] [ + ˆ] _[b]_ 2,ccw [out] _[e]_ _[iϕ]_ [2] [�] _/√_



2 (B1)


2 (B2)


2 (B3)


2 (B4)



ˆ out out out
_δb_ n,cw/ccw [= ˆ] _δX_ n,cw/ccw [+] _[ i]_ _δY_ [ ˆ] n,cw/ccw (B13)


ˆ out _†_ out out
_δb_ n,cw/ccw [= ˆ] _δX_ n,cw/ccw _[−]_ _[i]_ _δY_ [ ˆ] n,cw/ccw (B14)


Hence, Eqs. B9-B10 are converted to:


ˆ out out
_δi_ 1 = 2 _A_ 1 � _X_ 1,ccw [out] _δY_ [ˆ] 1,cwout _[−]_ _[Y]_ 1,ccw [ out] _δX_ [ˆ] 1,cwout (B15)

_−_ _X_ 1,cw [out] _δY_ [ˆ] 1,ccw [+] _[ Y]_ 1,cw [ out] _δX_ [ˆ] 1,ccw �


ˆ out out
_δi_ 2 = 2 _A_ 2 � _X_ 2,ccw [out] _δY_ [ˆ] 2,cwout _[−]_ _[Y]_ 2,ccw [ out] _δX_ [ˆ] 2,cwout (B16)

_−_ _X_ 2,cw [out] _δY_ [ˆ] 2,ccw [+] _[ Y]_ 2,cw [ out] _δX_ [ˆ] 2,ccw �


Next we need to determine the statistical properties ofˆ
_δi_ 1 and ˆ _δi_ 2 . Nevertheless, the output light is in complex quantum states (squeezed vacuum/squeezed coherent) which are difficult to calculate. On the other hand,
these quadrature operators are nothing but linear combinations of the input light which is in relatively simple
quantum states (vacuum/coherent). To this end, we calculate the mean values and the variances from the input
states. Rewrite Eqs. B15 and B16 in the form below:



Here _ϕ_ 1 and _ϕ_ 2 are the propagation phase shifts of the
output light at the sub and the second harmonics, which
can be arbitrarily selected. Here we set them to zero.
The resultant differential current current is given by:


ˆ _i_ 1 = _R_ ℏ _ω_ 1 �ˆ _b_ _[†]_ 1+ [ˆ] _[b]_ [1+] _[ −]_ [ˆ] _[b]_ 1 _[†]_ _−_ [ˆ] _[b]_ [1] _[−]_ � (B5)

ˆ _i_ 2 = _R_ ℏ _ω_ 2 �ˆ _b_ _[†]_ 2+ [ˆ] _[b]_ [2+] _[ −]_ [ˆ] _[b]_ 2 _[†]_ _−_ [ˆ] _[b]_ [2] _[−]_ � (B6)


Here R is the responsivity of the photodetectors, set as
0 _._ 58 _A/W_ in our analysis. Setting _A_ 1 = _R_ ℏ _ω_ 1 and _A_ 2 =
_R_ ℏ _ω_ 2, Eqs. B5-B6 can be further simplified as:


ˆ _i_ 1 = _iA_ 1 �ˆ _b_ [out] 1,cw _[†]_ [ˆ] _[b]_ 1,ccw [out] _[−]_ [ˆ] _[b]_ [out] 1,ccw _[†]_ [ˆ] _[b]_ 1,cw [out] � (B7)

ˆ _i_ 2 = _iA_ 2 �ˆ _b_ [out] 2,cw _[†]_ [ˆ] _[b]_ 2,ccw [out] _[−]_ [ˆ] _[b]_ [out] 2,ccw _[†]_ [ˆ] _[b]_ 2,cw [out] � (B8)


Following Maleki’s approach [7], the output operators are
out
linearized as [ˆ] _b_ [out]
n,cw/ccw [=] _[ b]_ [out] n,cw/ccw [+ ˆ] _[δb]_ n,cw/ccw [. Here we]
analyze the perturbation terms, such that Eqs. B7- B8
are simplified as:


ˆ out _†_ out
_δi_ 1 = _iA_ 1 � _b_ [out] 1,ccw _[δb]_ [ˆ] 1,cwout [+] _[ b]_ [out] 1,cw _[∗]_ _[δb]_ [ˆ] 1,ccwout _†_ (B9)

_−_ _b_ [out] 1,ccw _[∗]_ _[δb]_ [ˆ] 1,cw _[−]_ _[b]_ [out] 1,cw _[δb]_ [ˆ] 1,ccw �


ˆ out _†_ out
_δi_ 2 = _iA_ 2 � _b_ [out] 2,ccw _[δb]_ [ˆ] 2,cwout [+] _[ b]_ [out] 2,cw _[∗]_ _[δb]_ [ˆ] 2,ccwout _†_ (B10)

_−_ _b_ [out] 2,ccw _[∗]_ _[δb]_ [ˆ] 2,cw _[−]_ _[b]_ [out] 2,cw _[δb]_ [ˆ] 2,ccw �


Then quadrature basis expansion is performed to separate the real and the imaginary parts ( _X_ and _Y_ ) of the



_δi_ ˆ 1 =



2
�( _b_ [(1)] x,n,cw/ccw [ˆ] _[b]_ X,n,cw/ccw [in] [+] _[ b]_ [(1)] y,n,cw/ccw [ˆ] _[b]_ Y,n,cw/ccw [in]

_n_ =1



+ _c_ [(1)] x,n,cw/ccw _[c]_ [ˆ] X,n,cw/ccw [in] [+] _[ c]_ [(1)] y,n,cw/ccw _[c]_ [ˆ] Y,n,cw/ccw [in] [)]
(B17)



_δi_ ˆ 2 =



2
�( _b_ [(2)] x,n,cw/ccw [ˆ] _[b]_ X,n,cw/ccw [in] [+] _[ b]_ [(2)] y,n,cw/ccw [ˆ] _[b]_ Y,n,cw/ccw [in]

_n_ =1



+ _c_ [(2)] x,n,cw/ccw _[c]_ [ˆ] X,n,cw/ccw [in] [+] _[ c]_ [(2)] y,n,cw/ccw _[c]_ [ˆ] Y,n,cw/ccw [in] [)]
(B18)


In Eqs. B17-B18, [ˆ] _b_ [in]
X,n,cw/ccw [, ˆ] _[b]_ [in] Y,n,cw/ccw [, ˆ] _[c]_ [in] X,n,cw/ccw
and ˆ _c_ [in] Y,n,cw/ccw [are the quadrature operators (real and]

imaginary parts) of the injection light light [ˆ] _b_ [in] n,cw/ccw
and the intrinsic loss channels ˆ _c_ [in] n,cw/ccw [for sub/second]

(n=1,2) harmonic light, where [ˆ] _b_ [in] X,n,cw/ccw [, ˆ] _[b]_ [in] Y,n,cw/ccw [are]
in coherent states and ˆ _c_ [in] X,n,cw/ccw [and ˆ] _[c]_ [in] Y,n,cw/ccw [are in]

vacuum states. _b_ [(1] _[,]_ [2)]
x,n,cw/ccw [,] _[ b]_ [(1] y,n,cw/ccw _[,]_ [2)] [,] _[ c]_ [(1] x,n,cw/ccw _[,]_ [2)] [and]

_c_ [(1] _[,]_ [2)]
y,n,cw/ccw [are the corresponding coefficients of these op-]
erators at either sub or second harmonic. Assume _ψ_ 1 / _ψ_ 2
and _N_ 1 / _N_ 2 are the initial phases and the numbers of the
injected photons of the input light [ˆ] _b_ 1,cw/ccw and [ˆ] _b_ 2,cw/ccw,
where _N_ 1 = _|b_ [in] 1 _[|]_ [2] [ and] _[ N]_ [2] [=] _[ |][b]_ [in] 2 _[|]_ [2] [. With all these ingredi-]
ents, now we can calculate mean values and the variances
of both differential currents. For a coherent state _|α >_,
the mean values of both quadrature operators and their


squares are given by [116]:


_< α|X_ [ˆ] _|α >_ = _√_



13


correlation between _δi_ [ˆ] 1 and _δi_ [ˆ] 2 following the rule of operator calculation defined above:



_N_ cos _ψ_ (B19)


_N_ sin _ψ_ (B20)



� _b_ [(1)] x,n,cw/ccw _[b]_ [(2)] x,n,cw/ccw



2
�



_< α|Y_ [ˆ] _|α >_ = _√_



_<_ _δi_ [ˆ] 1 _δi_ [ˆ] 2 _> −_ _<_ _δi_ [ˆ] 1 _><_ _δi_ [ˆ] 2 _>_ =




_[ψ]_ [)] [2] [ + 1]
_< α|X_ [ˆ] [2] _|α >_ = [4] _[N]_ [(][cos] (B21)

4




_[ψ]_ [)] [2] [ + 1]
_< α|Y_ [ˆ] [2] _|α >_ = [4] _[N]_ [(][sin] (B22)

4



and the variances are defined as the mean values of the
square minus the square of the mean values of the quadrature operators:


_< α|_ ∆ _X_ [ˆ] [2] _|α >_ = _< α|X_ [ˆ] [2] _|α > −_ ( _< α|X_ [ˆ] _|α >_ ) [2] = [1]

4
(B23)

_< α|_ ∆ _Y_ [ˆ] [2] _|α >_ = _< α|Y_ [ˆ] [2] _|α > −_ ( _< α|Y_ [ˆ] _|α >_ ) [2] = [1]

4
(B24)


Note that when two quadrature operators do not share
the same eigen vectors, the definitions are different. For
example, the inner product of a real quadrature operator at the second harmonic and an imaginary quadrature
operator at the fundamental frequency injection is given
by:



_N_ 1 ~~�~~



_< α|X_ [ˆ] 2 _Y_ [ˆ] 1 _|α >_ = ~~�~~



_N_ 2 cos _ψ_ 2 sin _ψ_ 1 (B25)



_< α|X_ [ˆ] 2 _Y_ [ˆ] 1 _|α > −_ _< α|X_ [ˆ] 2 _|α >< α|Y_ [ˆ] 1 _|α >_ = 0 (B26)


Now we can obtain the mean values and the variances of

ˆ
_δi_ 1 and ˆ _δi_ 2 :



_<_ _δi_ [ˆ] 1 _>_ =


_<_ _δi_ [ˆ] 2 _>_ =



2
�� _b_ [(1)] x,n,cw/ccw �



2
�� _b_ [(2)] x,n,cw/ccw �



_N_ _n_ cos _ψ_ _n_



_N_ _n_ cos _ψ_ _n_



_n_ =1



+ _b_ [(1)] y,n,cw/ccw �



(B27)

_N_ _n_ sin _ψ_ _n_ �



_n_ =1

+ _b_ [(1)]
y,n,cw/ccw _[b]_ [(2)] y,n,cw/ccw

+ _c_ [(1)]
x,n,cw/ccw _[c]_ [(2)] x,n,cw/ccw

+ _c_ [(1)] y,n,cw/ccw _[c]_ [(2)] y,n,cw/ccw �

(B31)

_<_ _δi_ [ˆ] 2 _δi_ [ˆ] 1 _> −_ _<_ _δi_ [ˆ] 2 _><_ _δi_ [ˆ] 1 _>_ = _<_ _δi_ [ˆ] 1 _δi_ [ˆ] 2 _> −_ _<_ _δi_ [ˆ] 1 _><_ _δi_ [ˆ] 2 _>_
(B32)


With everything discussed in this section, particularly
Eqs. B27-B32, now we can calculate Eqs. 23-25 to determine the Fisher information and the corresponding
sensitivity of the system.


**Appendix C: Further analysis on sensitivity**
**enhancement**



_n_ =1



+ _b_ [(2)] y,n,cw/ccw �



(B28)

_N_ _n_ sin _ψ_ _n_ �



2
�


_n_ =1



2
_<_ ∆ _δi_ [ˆ] 1 _[>]_ [ =] [1]

4



�[( _b_ [(1)] x,n,cw/ccw [)] [2] [ + (] _[b]_ [(1)] y,n,cw/ccw [)] [2]



2
�


_n_ =1



2
_<_ ∆ _δi_ [ˆ] 2 _[>]_ [ = 1]

4



+ ( _c_ [(1)] x,n,cw/ccw [)] [2] [ + (] _[c]_ [(1)] y,n,cw/ccw [)] [2] []] �

(B29)


�[( _b_ [(2)] x,n,cw/ccw [)] [2] [ + (] _[b]_ [(2)] y,n,cw/ccw [)] [2]



+ ( _c_ [(2)] x,n,cw/ccw [)] [2] [ + (] _[c]_ [(2)] y,n,cw/ccw [)] [2] []] �

(B30)


As discussed in Section II B, in order to determine the
covariance matrix, it is also necessary to calculate the


6.0


5.8


5.6


5.4


5.2













5.8


5.6


5.4


5.2


5.0
20 22 24 26 28 30

P 2 (mW)





5.0

|Col1|Ωmin (°/h)|Col3|Col4|
|---|---|---|---|
|(b)<br>(a)|(b)<br>(a)||9.0<br>9.5<br>10.0<br>10.5<br>11.0|

20 22 24 26 28 30

P 2 (mW)



7.0


6.8


6.6


6.4


6.2







7.0


6.8


6.6


6.4


6.2



6.0

|Col1|Ωmin (°/h)|Col3|Col4|
|---|---|---|---|
|(d)|(d)||6.0276<br>6.0278<br>6.0280<br>6.0282<br>6.0284<br>6.0286|

0.90 0.92 0.94 0.96 0.98 1.00

P 1 (μW)



6.0

|Ωmin (°/h)<br>(c) 4.83<br>4.82<br>4.81<br>4.80<br>4.79<br>4.78<br>4.77|Ωmin (°/h)|Col3|Col4|
|---|---|---|---|
|Ωmin (°/h)<br>4.77<br>4.78<br>4.79<br>4.80<br>4.81<br>4.82<br>4.83<br>(c)|Ωmin (°/h)<br>||4.77<br>4.78<br>4.79<br>4.80<br>4.81<br>4.82<br>4.83|

0.90 0.92 0.94 0.96 0.98 1.00

P 1 (μW)







2.0


1.8


1.6


1.4


1.2





2.0


1.8


1.6


1.4


1.2



1.0

|Col1|Ωmin (°/h)|Col3|Col4|
|---|---|---|---|
|(e)|(e)||4.8<br>4.9<br>5.0<br>5.1<br>5.2|

1.0 1.2 1.4 1.6 1.8 2.0

P 1 (mW)



1.0

|Col1|Ωmin (°/h)|Col3|Col4|
|---|---|---|---|
|(f)|(f)||6.19<br>6.20<br>6.21<br>6.22<br>6.23<br>6.24<br>6.25|

1.0 1.2 1.4 1.6 1.8 2.0

P 1 (mW)




[1] U. S. G. A. Office, Defense navigation capabilities: Dod
is developing positioning, navigation, and timing technologies to complement gps (2021).

[2] G. Sagnac, L’ether lumineux demontre par l’effet du
vent relatif d’ether dans un interferometre en rotation
uniforme, Proceedings of the USSR Academy of Sciences
**157**, 708 (1913).

[3] E. J. Post, Sagnac effect, Reviews of Modern Physics
**39**, 475 (1967).

[4] H. J. Arditty and H. C. Lef`evre, Sagnac effect in fiber
gyroscopes, Opt. Lett. **[6](https://doi.org/10.1364/OL.6.000401)**, 401 (1981).

[5] W. W. Chow, J. Gea-Banacloche, L. M. Pedrotti, V. E.
Sanders, W. Schleich, and M. O. Scully, The ring laser
[gyro, Rev. Mod. Phys.](https://doi.org/10.1103/RevModPhys.57.61) **57**, 61 (1985).

[6] J. D. Cresser, W. H. Louisell, P. Meystre, W. Schleich,
and M. O. Scully, Quantum noise in ring-laser gyros.
[i. theoretical formulation of problem, Phys. Rev. A](https://doi.org/10.1103/PhysRevA.25.2214) **25**,
[2214 (1982).](https://doi.org/10.1103/PhysRevA.25.2214)



14


10


1


0.1


0.01


0.001

1.20 1.22 1.24 1.26 1.28 1.30

χ (MHz)


[7] A. B. Matsko, W. Liang, A. A. Savchenkov, V. S.
Ilchenko, and L. Maleki, Fundamental limitations of sen[sitivity of whispering gallery mode gyroscopes, Physics](https://doi.org/https://doi.org/10.1016/j.physleta.2017.09.028)
Letters A **[382](https://doi.org/https://doi.org/10.1016/j.physleta.2017.09.028)**, 2289 (2018), special Issue in memory of
Professor V.B. Braginsky.

[8] Z. Wang, Y. Yang, P. Lu, R. Luo, Y. Li, D. Zhao,
C. Peng, and Z. Li, Dual-polarization interferometric
fiber-optic gyroscope with an ultra-simple configuration,
Opt. Lett. **[39](https://doi.org/10.1364/OL.39.002463)**, 2463 (2014).

[9] H. Ma, W. Wang, Y. Ren, and Z. Jin, Low-noise lowdelay digital signal processor for resonant micro op[tic gyro, IEEE Photonics Technology Letters](https://doi.org/10.1109/LPT.2012.2233727) **25**, 198
[(2013).](https://doi.org/10.1109/LPT.2012.2233727)

[10] G. A. Sanders, S. J. Sanders, L. K. Strandjord, T. Qiu,
J. Wu, M. Smiciklas, D. Mead, S. Mosor, A. Arrizon,
W. Ho, and M. Salit, Fiber optic gyro development
at Honeywell, in _[Fiber Optic Sensors and Applications](https://doi.org/10.1117/12.2228893)_
_XIII_, Vol. 9852, edited by E. Udd, G. Pickrell, and


H. H. Du, International Society for Optics and Photonics (SPIE, 2016) p. 985207.

[11] W. Z. Korth, A. Heptonstall, E. D. Hall, K. Arai, E. K.
Gustafson, and R. X. Adhikari, Passive, free-space het[erodyne laser gyroscope, Classical and Quantum Grav-](https://doi.org/10.1088/0264-9381/33/3/035004)
ity **33** [, 035004 (2016).](https://doi.org/10.1088/0264-9381/33/3/035004)

[12] J. P. Dowling, Correlated input-port, matter-wave interferometer: Quantum-noise limits to the atom-laser
gyroscope, Phys. Rev. A **[57](https://doi.org/10.1103/PhysRevA.57.4736)**, 4736 (1998).

[13] W. Liang, V. S. Ilchenko, A. A. Savchenkov, E. Dale,
D. Eliyahu, A. B. Matsko, and L. Maleki, Resonant microphotonic gyroscope, Optica **4** [, 114 (2017).](https://doi.org/10.1364/OPTICA.4.000114)

[14] J. Zhang, H. Ma, H. Li, and Z. Jin, Single-polarization
fiber-pigtailed high-finesse silica waveguide ring res[onator for a resonant micro-optic gyroscope, Opt. Lett.](https://doi.org/10.1364/OL.42.003658)
**42** [, 3658 (2017).](https://doi.org/10.1364/OL.42.003658)

[15] P. P. Khial, A. D. White, and A. Hajimiri, Nanophotonic optical gyroscope with reciprocal sensitivity en[hancement, Nature Photonics](https://doi.org/10.1038/s41566-018-0266-5) **12**, 671 (2018).

[16] Y.-H. Lai, M.-G. Suh, Y.-K. Lu, B. Shen, Q.-F. Yang,
H. Wang, J. Li, S. H. Lee, K. Y. Yang, and K. Vahala,
Earth rotation measured by a chip-scale ring laser gy[roscope, Nature Photonics](https://doi.org/10.1038/s41566-020-0588-y) **14**, 345 (2020).

[17] L. Ge, R. Sarma, and H. Cao, Rotation-induced evolution of far-field emission patterns of deformed microdisk
cavities, Optica **2** [, 323 (2015).](https://doi.org/10.1364/OPTICA.2.000323)

[18] J. Scheuer, Direct rotation-induced intensity modula[tion in circular bragg micro-lasers, Opt. Express](https://doi.org/10.1364/OE.15.015053) **15**,
[15053 (2007).](https://doi.org/10.1364/OE.15.015053)

[19] C. Ciminelli, D. D’Agostino, G. Carnicella, F. Dell’Olio,
D. Conteduca, H. P. M. M. Ambrosius, M. K. Smit, and
M. N. Armenise, A high-q inp resonant angular velocity
sensor for a monolithically integrated optical gyroscope,
[IEEE Photonics Journal](https://doi.org/10.1109/JPHOT.2015.2507549) **8**, 1 (2016).

[20] M. J. Grant, P.-B. Vigneron, A. Feshali, W. Jin,
N. Abrams, M. Paniccia, and M. Digonnet, Chip-scale
gyroscope using silicon-nitride waveguide resonator with
a Q factor of 100 million, in _[Optical and Quantum Sens-](https://doi.org/10.1117/12.2617219)_
_[ing and Precision Metrology II](https://doi.org/10.1117/12.2617219)_, Vol. 12016, edited by
J. Scheuer and S. M. Shahriar, International Society for
Optics and Photonics (SPIE, 2022) p. 120160S.

[21] J. Ren, H. Hodaei, G. Harari, A. U. Hassan, W. Chow,
M. Soltani, D. Christodoulides, and M. Khajavikhan,
Ultrasensitive micro-scale parity-time-symmetric ring
laser gyroscope, Opt. Lett. **[42](https://doi.org/10.1364/OL.42.001556)**, 1556 (2017).

[22] R. Kononchuk, J. Cai, F. Ellis, R. Thevamaran, and
T. Kottos, Exceptional-point-based accelerometers with
enhanced signal-to-noise ratio, Nature **607** [, 697 (2022).](https://doi.org/10.1038/s41586-022-04904-w)

[23] J. Scheuer and A. Yariv, Sagnac effect in coupled[resonator slow-light waveguide structures, Phys. Rev.](https://doi.org/10.1103/PhysRevLett.96.053901)
Lett. **96** [, 053901 (2006).](https://doi.org/10.1103/PhysRevLett.96.053901)

[24] L. Yan, Z. Xiao, X. Guo, and A. Huang, Circlecoupled resonator waveguide with enhanced Sagnac
phase-sensitivity for rotation sensing, Applied Physics
Letters **95** [, 10.1063/1.3243456 (2009), 141104.](https://doi.org/10.1063/1.3243456)

[25] D. D. Smith, H. Chang, L. Arissian, and J. C. Diels,
[Dispersion-enhanced laser gyroscope, Phys. Rev. A](https://doi.org/10.1103/PhysRevA.78.053824) **78**,
[053824 (2008).](https://doi.org/10.1103/PhysRevA.78.053824)

[26] M. S. Shahriar, G. S. Pati, R. Tripathi, V. Gopal,
M. Messall, and K. Salit, Ultrahigh enhancement in absolute and relative rotation sensing using fast and slow
light, Phys. Rev. A **[75](https://doi.org/10.1103/PhysRevA.75.053807)**, 053807 (2007).

[27] M. J. F. Digonnet and J. N. Chamoun, Recent developments in laser-driven and hollow-core fiber optic gyro


15


scopes, in _[Fiber Optic Sensors and Applications XIII](https://doi.org/10.1117/12.2229080)_,
Vol. 9852, edited by E. Udd, G. Pickrell, and H. H. Du,
International Society for Optics and Photonics (SPIE,
2016) p. 985204.

[28] M. Larsen and M. Bulatowicz, Nuclear magnetic resonance gyroscope: For darpa’s micro-technology for positioning, navigation and timing program, in _[2014 Inter-](https://doi.org/10.1109/ISISS.2014.6782506)_
_[national Symposium on Inertial Sensors and Systems](https://doi.org/10.1109/ISISS.2014.6782506)_
_[(ISISS)](https://doi.org/10.1109/ISISS.2014.6782506)_ (2014) pp. 1–5.

[29] G. T´oth and I. Apellaniz, Quantum metrology from
[a quantum information science perspective, Journal of](https://doi.org/10.1088/1751-8113/47/42/424006)
[Physics A: Mathematical and Theoretical](https://doi.org/10.1088/1751-8113/47/42/424006) **47**, 424006
[(2014).](https://doi.org/10.1088/1751-8113/47/42/424006)

[30] C. L. Degen, F. Reinhard, and P. Cappellaro, Quantum
sensing, Rev. Mod. Phys. **[89](https://doi.org/10.1103/RevModPhys.89.035002)**, 035002 (2017).

[31] C. Roques-Carmes, Y. Salamin, J. Sloan, S. Choi,
G. Velez, E. Koskas, N. Rivera, S. E. Kooi, J. D.
Joannopoulos, and M. Soljaˇci´c, Biasing the quantum
vacuum to control macroscopic probability distributions, Science **[381](https://doi.org/10.1126/science.adh4920)**, 205 (2023).

[32] C. M. Caves, Quantum-mechanical noise in an interferometer, Phys. Rev. D **[23](https://doi.org/10.1103/PhysRevD.23.1693)**, 1693 (1981).

[33] M. R. Grace, C. N. Gagatsos, Q. Zhuang, and
S. Guha, Quantum-enhanced fiber-optic gyroscopes using quadrature squeezing and continuous-variable entanglement, Phys. Rev. Appl. **[14](https://doi.org/10.1103/PhysRevApplied.14.034065)**, 034065 (2020).

[34] M. Fink, F. Steinlechner, J. Handsteiner, J. P. Dowling, T. Scheidl, and R. Ursin, Entanglement-enhanced
[optical gyroscope, New Journal of Physics](https://doi.org/10.1088/1367-2630/ab1bb2) **21**, 053010
[(2019).](https://doi.org/10.1088/1367-2630/ab1bb2)

[35] A. et al. (Virgo Collaboration), Increasing the astrophysical reach of the advanced virgo detector via the
[application of squeezed vacuum states of light, Phys.](https://doi.org/10.1103/PhysRevLett.123.231108)
Rev. Lett. **[123](https://doi.org/10.1103/PhysRevLett.123.231108)**, 231108 (2019).

[36] T. et al., Quantum-enhanced advanced ligo detectors
[in the era of gravitational-wave astronomy, Phys. Rev.](https://doi.org/10.1103/PhysRevLett.123.231107)
Lett. **123** [, 231107 (2019).](https://doi.org/10.1103/PhysRevLett.123.231107)

[37] W. Jin, Q.-F. Yang, L. Chang, B. Shen, H. Wang, M. A.
Leal, L. Wu, M. Gao, A. Feshali, M. Paniccia, K. J. Vahala, and J. E. Bowers, Hertz-linewidth semiconductor
lasers using cmos-ready ultra-high-q microresonators,
[Nature Photonics](https://doi.org/10.1038/s41566-021-00761-7) **15**, 346 (2021).

[38] I. Krasnokutska, J.-L. J. Tambasco, X. Li, and A. Peruzzo, Ultra-low loss photonic circuits in lithium niobate
on insulator, Opt. Express **[26](https://doi.org/10.1364/OE.26.000897)**, 897 (2018).

[39] K. Liu, N. Jin, H. Cheng, N. Chauhan, M. W. Puckett, K. D. Nelson, R. O. Behunin, P. T. Rakich, and
D. J. Blumenthal, Ultralow 0.034 db/m loss wafer-scale
integrated photonics realizing 720 million q and 380 _µ_ w
threshold brillouin lasing, Opt. Lett. **[47](https://doi.org/10.1364/OL.454392)**, 1855 (2022).

[40] L. Li, H. Lin, Y. Huang, R.-J. Shiue, A. Yadav, J. Li,
J. Michon, D. Englund, K. Richardson, T. Gu, and
J. Hu, High-performance flexible waveguide-integrated
photodetectors, Optica **5** [, 44 (2018).](https://doi.org/10.1364/OPTICA.5.000044)

[41] M. Zhang, W. Sweeney, C. W. Hsu, L. Yang, A. D.
Stone, and L. Jiang, Quantum noise theory of excep[tional point amplifying sensors, Phys. Rev. Lett.](https://doi.org/10.1103/PhysRevLett.123.180501) **123**,
[180501 (2019).](https://doi.org/10.1103/PhysRevLett.123.180501)

[42] D. Anderson, M. Shah, and L. Fan, Clarification of
the exceptional-point contribution to photonic sensing,
Phys. Rev. Appl. **[19](https://doi.org/10.1103/PhysRevApplied.19.034059)**, 034059 (2023).

[43] B. Shahriari, K. Swersky, Z. Wang, R. P. Adams, and
N. de Freitas, Taking the human out of the loop: A re[view of bayesian optimization, Proceedings of the IEEE](https://doi.org/10.1109/JPROC.2015.2494218)


**104** [, 148 (2016).](https://doi.org/10.1109/JPROC.2015.2494218)

[44] M. Zhang, W. Sweeney, C. W. Hsu, L. Yang, A. Stone,
and L. Jiang, Quantum noise theory of exceptional point
amplifying sensors, Physical review letters **123**, 180501
(2019).

[45] H. Lee, M.-G. Suh, T. Chen, J. Li, S. A. Diddams, and
K. J. Vahala, Spiral resonators for on-chip laser fre[quency stabilization, Nature Communications](https://doi.org/10.1038/ncomms3468) **4**, 2468
[(2013).](https://doi.org/10.1038/ncomms3468)

[46] C. Ciminelli, F. Dell’Olio, and M. N. Armenise, High-q
spiral resonator for optical gyroscope applications: Nu[merical and experimental investigation, IEEE Photonics](https://doi.org/10.1109/JPHOT.2012.2218098)
Journal **[4](https://doi.org/10.1109/JPHOT.2012.2218098)**, 1844 (2012).

[47] N. M. Kondratiev, V. E. Lobanov, A. E. Shitikov, R. R.
Galiev, D. A. Chermoshentsev, N. Y. Dmitriev, A. N.
Danilin, E. A. Lonshakov, K. N. Min’kov, D. M. Sokol,
S. J. Cordette, Y.-H. Luo, W. Liang, J. Liu, and I. A.
Bilenko, Recent advances in laser self-injection lock[ing to high-q microresonators, Frontiers of Physics](https://doi.org/10.1007/s11467-022-1245-3) **18**,
[21305 (2023).](https://doi.org/10.1007/s11467-022-1245-3)

[48] P. D. Drummond, Squeezing with nonlinear optics, in
_[Quantum Squeezing](https://doi.org/10.1007/978-3-662-09645-1_4)_ (Springer Berlin Heidelberg, Berlin,
Heidelberg, 2004) pp. 99–139.

[49] H. Wang, Y.-H. Lai, Z. Yuan, M.-G. Suh, and K. Vahala, Petermann-factor sensitivity limit near an excep[tional point in a brillouin ring laser gyroscope, Nature](https://doi.org/10.1038/s41467-020-15341-6)
[Communications](https://doi.org/10.1038/s41467-020-15341-6) **11**, 1610 (2020).

[50] Y. Zhao, Y. Okawachi, J. K. Jang, X. Ji, M. Lipson,
and A. L. Gaeta, Near-degenerate quadrature-squeezed
[vacuum generation on a silicon-nitride chip, Phys. Rev.](https://doi.org/10.1103/PhysRevLett.124.193601)
Lett. **124** [, 193601 (2020).](https://doi.org/10.1103/PhysRevLett.124.193601)

[51] G. Masada, K. Miyata, A. Politi, T. Hashimoto, J. L.
O’Brien, and A. Furusawa, Continuous-variable entan[glement on a chip, Nature Photonics](https://doi.org/10.1038/nphoton.2015.42) **9**, 316 (2015).

[52] C. Couteau, Spontaneous parametric down-conversion,
[Contemporary Physics](https://doi.org/10.1080/00107514.2018.1488463) **59**, 291 (2018).

[53] D. A. Kleinman, Theory of second harmonic generation
of light, Phys. Rev. **[128](https://doi.org/10.1103/PhysRev.128.1761)**, 1761 (1962).

[54] I. Breunig, Three-wave mixing in whispering gallery res[onators, Laser and Photonics Reviews](https://doi.org/https://doi.org/10.1002/lpor.201600038) **10**, 569 (2016).

[55] R. Sarma, L. Ge, and H. Cao, Optical resonances in
[rotating dielectric microcavities of deformed shape, J.](https://doi.org/10.1364/JOSAB.32.001736)
[Opt. Soc. Am. B](https://doi.org/10.1364/JOSAB.32.001736) **32**, 1736 (2015).

[56] J. Lu, J. B. Surya, X. Liu, A. W. Bruch, Z. Gong, Y. Xu,
and H. X. Tang, Periodically poled thin-film lithium niobate microring resonators with a second-harmonic generation efficiency of 250,000%/w, Optica **6** [, 1455 (2019).](https://doi.org/10.1364/OPTICA.6.001455)

[57] X. Guo, C.-L. Zou, and H. X. Tang, Secondharmonic generation in aluminum nitride microrings
with 2500%/w conversion efficiency, Optica **[3](https://doi.org/10.1364/OPTICA.3.001126)**, 1126
[(2016).](https://doi.org/10.1364/OPTICA.3.001126)

[58] P. Drummond, K. McNeil, and D. Walls, Nonequilibrium transitions in sub/second harmonic genera[tion, Optica Acta: International Journal of Optics](https://doi.org/10.1080/713820226) **27**,
[321 (1980).](https://doi.org/10.1080/713820226)

[59] J. R. Johansson, P. D. Nation, and F. Nori, Qutip: An
open-source python framework for the dynamics of open
quantum systems, Computer Physics Communications
**183**, 1760 (2012).

[60] W. Tang, F. Lee, and R. Ridley, Small-signal modeling
[of average current-mode control, IEEE Transactions on](https://doi.org/10.1109/63.223961)
[Power Electronics](https://doi.org/10.1109/63.223961) **8**, 112 (1993).

[61] L. Gillner, G. Bj¨ork, and Y. Yamamoto, Quantum noise
properties of an injection-locked laser oscillator with



16


[pump-noise suppression and squeezed injection, Phys.](https://doi.org/10.1103/PhysRevA.41.5053)
Rev. A **[41](https://doi.org/10.1103/PhysRevA.41.5053)**, 5053 (1990).

[62] S. Machida, Y. Yamamoto, and Y. Itaya, Observation of
amplitude squeezing in a constant-current–driven semiconductor laser, Phys. Rev. Lett. **[58](https://doi.org/10.1103/PhysRevLett.58.1000)**, 1000 (1987).

[63] Y. K. Chembo, Quantum dynamics of kerr optical frequency combs below and above threshold: Spontaneous
four-wave mixing, entanglement, and squeezed states of
light, Physical Review A **93**, 033820 (2016).

[64] S. Pontula, J. Sloan, N. Rivera, and M. Soljacic,
Strong intensity noise condensation using nonlinear dispersive loss in semiconductor lasers, arXiv preprint
arXiv:2212.07300 (2022).

[65] P. J. Costa, The hartman–grobman theorem, in _[Select](https://doi.org/10.1007/978-3-031-02434-4_9)_
_[Ideas in Partial Differential Equations](https://doi.org/10.1007/978-3-031-02434-4_9)_ (Springer International Publishing, Cham, 2021) pp. 173–198.

[66] P. D. Drummond and C. W. Gardiner, Generalised p[representations in quantum optics, Journal of Physics](https://doi.org/10.1088/0305-4470/13/7/018)
[A: Mathematical and General](https://doi.org/10.1088/0305-4470/13/7/018) **13**, 2353 (1980).

[67] S. L. Braunstein and C. M. Caves, Statistical distance
[and the geometry of quantum states, Phys. Rev. Lett.](https://doi.org/10.1103/PhysRevLett.72.3439)
**72** [, 3439 (1994).](https://doi.org/10.1103/PhysRevLett.72.3439)

[68] R. Kapral, Quantum dynamics in open quantum[classical systems, Journal of Physics: Condensed Matter](https://doi.org/10.1088/0953-8984/27/7/073201)
**27** [, 073201 (2015).](https://doi.org/10.1088/0953-8984/27/7/073201)

[69] P. Drummond, K. McNeil, and D. Walls, Nonequilibrium transitions in sub/second harmonic genera[tion, Optica Acta: International Journal of Optics](https://doi.org/10.1080/713820531) **28**,
[211 (1981).](https://doi.org/10.1080/713820531)

[70] M. Giglio, P. Patimisco, A. Sampaolo, G. Scamarcio,
F. K. Tittel, and V. Spagnolo, Allan deviation plot
as a tool for quartz-enhanced photoacoustic sensors
[noise analysis, IEEE Transactions on Ultrasonics, Fer-](https://doi.org/10.1109/TUFFC.2015.2495013)
[roelectrics, and Frequency Control](https://doi.org/10.1109/TUFFC.2015.2495013) **63**, 555 (2016).

[71] J. H. Shapiro, The quantum theory of optical commu[nications, IEEE Journal of Selected Topics in Quantum](https://doi.org/10.1109/JSTQE.2009.2024959)
[Electronics](https://doi.org/10.1109/JSTQE.2009.2024959) **15**, 1547 (2009).

[72] H. J. Carmichael, Dissipation in quantum mechanics:
The master equation approach, in _[Statistical Methods](https://doi.org/10.1007/978-3-662-03875-8_1)_
_[in Quantum Optics 1: Master Equations and Fokker-](https://doi.org/10.1007/978-3-662-03875-8_1)_
_[Planck Equations](https://doi.org/10.1007/978-3-662-03875-8_1)_ (Springer Berlin Heidelberg, Berlin,
Heidelberg, 1999) pp. 1–28.

[73] D. Zhu, L. Shao, M. Yu, R. Cheng, B. Desiatov,
C. J. Xin, Y. Hu, J. Holzgrafe, S. Ghosh, A. ShamsAnsari, E. Puma, N. Sinclair, C. Reimer, M. Zhang, and
M. Lonˇcar, Integrated photonics on thin-film lithium
[niobate, Adv. Opt. Photon.](https://doi.org/10.1364/AOP.411024) **13**, 242 (2021).

[74] C. Cui, L. Zhang, and L. Fan, In situ control of effective kerr nonlinearity with pockels integrated photonics,
Nature Physics **[18](https://doi.org/10.1038/s41567-022-01542-x)**, 497 (2022).

[75] J. M. Silver, L. Del Bino, M. T. Woodley, G. N. Ghalanos, A. Ø. Svela, N. Moroney, S. Zhang, K. T. Grattan, and P. Del’Haye, Nonlinear enhanced microresonator gyroscope, Optica **8**, 1219 (2021).

[76] K. J. Peters and S. R. Rodriguez, Exceptional precision
of a nonlinear optical sensor at a square-root singularity,
Physical Review Letters **129**, 013901 (2022).

[77] J. Pastrˇn´ak and L. Roskovcov´a, Refraction index mea[surements on aln single crystals, physica status solidi](https://doi.org/https://doi.org/10.1002/pssb.19660140127)
(b) **[14](https://doi.org/https://doi.org/10.1002/pssb.19660140127)**, K5 (1966).

[78] S. Singh, J. R. Potopowicz, L. G. Van Uitert, and S. H.
Wemple, Nonlinear Optical Properties of Hexagonal Sil[icon Carbide, Applied Physics Letters](https://doi.org/10.1063/1.1653819) **19**, 53 (2003).


[79] D. E. Aspnes, S. M. Kelso, R. A. Logan, and R. Bhat,
[Optical properties of alxga1x as, Journal of Applied](https://doi.org/10.1063/1.337426)
Physics **[60](https://doi.org/10.1063/1.337426)**, 754 (1986).

[80] R. Nehra, R. Sekine, L. Ledezma, Q. Guo, R. M. Gray,
A. Roy, and A. Marandi, Few-cycle vacuum squeezing
in nanophotonics, Science **377** [, 1333 (2022).](https://doi.org/10.1126/science.abo6213)

[81] M. W. McCutcheon, D. E. Chang, Y. Zhang, M. D.
Lukin, and M. Lonˇcar, Broadband frequency conversion
and shaping of single photons emitted from a nonlinear
cavity, Opt. Express **[17](https://doi.org/10.1364/OE.17.022689)**, 22689 (2009).

[82] P.-K. Chen, I. Briggs, S. Hou, and L. Fan, Ultrabroadband quadrature squeezing with thin-film lithium
niobate nanophotonics, Opt. Lett. **[47](https://doi.org/10.1364/OL.447695)**, 1506 (2022).

[83] J. Zhao, C. Ma, M. R¨using, and S. Mookherjea, High
quality entangled photon pair generation in periodically
[poled thin-film lithium niobate waveguides, Phys. Rev.](https://doi.org/10.1103/PhysRevLett.124.163603)
Lett. **124** [, 163603 (2020).](https://doi.org/10.1103/PhysRevLett.124.163603)

[84] M. Zhang, C. Wang, R. Cheng, A. Shams-Ansari, and
M. Lonˇcar, Monolithic ultra-high-q lithium niobate microring resonator, Optica **4** [, 1536 (2017).](https://doi.org/10.1364/OPTICA.4.001536)

[85] Z.-F. Bi, A. W. Rodriguez, H. Hashemi, D. Duchesne, M. Loncar, K.-M. Wang, and S. G. Johnson,
High-efficiency second-harmonic generation in doublyresonant _χ_ [(2) microring resonators, Opt. Express](https://doi.org/10.1364/OE.20.007526) **20**,
[7526 (2012).](https://doi.org/10.1364/OE.20.007526)

[86] A. Shams-Ansari, M. Yu, Z. Chen, C. Reimer,
M. Zhang, N. Picqu´e, and M. Lonˇcar, Thin-film lithiumniobate electro-optic platform for spectrally tailored
[dual-comb spectroscopy, Communications Physics](https://doi.org/10.1038/s42005-022-00865-8) **5**, 88
[(2022).](https://doi.org/10.1038/s42005-022-00865-8)

[87] K. Nakamura, J. Kurz, K. Parameswaran, and
M. M. Fejer, Periodic poling of magnesium-oxide-doped
[lithium niobate, Journal of Applied Physics](https://doi.org/10.1063/1.1456965) **91**, 4528
[(2002).](https://doi.org/10.1063/1.1456965)

[88] A. Rantamaki, E. Saarinen, J. Lyytik¨ainen, J. Kontio,
J. Heikkinen, K. Lahtonen, M. Valden, and O. Okhotnikov, Towards high power flip-chip long-wavelength
semiconductor disk lasers, in _[Vertical External Cav-](https://doi.org/10.1117/12.2076795)_
_[ity Surface Emitting Lasers (VECSELs) V](https://doi.org/10.1117/12.2076795)_, Vol. 9349,
edited by M. Guina, International Society for Optics
and Photonics (SPIE, 2015) p. 934908.

[89] X. Guo, L. Shao, L. He, K. Luke, J. Morgan, K. Sun,
J. Gao, T.-C. Tzu, Y. Shen, D. Chen, B. Guo, F. Yu,
Q. Yu, M. Jafari, M. Lonˇcar, M. Zhang, and A. Beling,
High-performance modified uni-traveling carrier photodiode integrated on a thin-film lithium niobate platform,
Photon. Res. **[10](https://doi.org/10.1364/PRJ.455969)**, 1338 (2022).

[90] A. Guarino, G. Poberaj, D. Rezzonico,
R. Degl’Innocenti, and P. G¨unter, Electro–optically
[tunable microring resonators in lithium niobate, Nature](https://doi.org/10.1038/nphoton.2007.93)
[Photonics](https://doi.org/10.1038/nphoton.2007.93) **1**, 407 (2007).

[91] M. Wang, J. Li, H. Yao, X. Li, J. Wu, K. S. Chiang,
and K. Chen, Thin-film lithium-niobate modulator with
[a combined passive bias and thermo-optic bias, Opt.](https://doi.org/10.1364/OE.474594)
Express **[30](https://doi.org/10.1364/OE.474594)**, 39706 (2022).

[92] R. Lu, Y. Yang, M.-H. Li, and S. Gong, Ghz lowloss acoustic rf couplers in lithium niobate thin film,
[IEEE Transactions on Ultrasonics, Ferroelectrics, and](https://doi.org/10.1109/TUFFC.2020.2971196)
[Frequency Control](https://doi.org/10.1109/TUFFC.2020.2971196) **67**, 1448 (2020).

[93] A. Shams-Ansari, G. Huang, L. He, Z. Li, J. Holzgrafe, M. Jankowski, M. Churaev, P. Kharel, R. Cheng,
D. Zhu, N. Sinclair, B. Desiatov, M. Zhang, T. J.
Kippenberg, and M. Lonˇcar, Reduced material loss in
[thin-film lithium niobate waveguides, APL Photonics](https://doi.org/10.1063/5.0095146) **7**,



17


[081301 (2022).](https://doi.org/10.1063/5.0095146)

[94] D. Bertsimas and J. Tsitsiklis, Simulated Annealing,
[Statistical Science](https://doi.org/10.1214/ss/1177011077) **8**, 10 (1993).

[95] A. Eiben, R. Hinterding, and Z. Michalewicz, Parameter
[control in evolutionary algorithms, IEEE Transactions](https://doi.org/10.1109/4235.771166)
[on Evolutionary Computation](https://doi.org/10.1109/4235.771166) **3**, 124 (1999).

[96] Boreas d90 gnss/ins (advanced navigation, sydney, austratia), Product information (2021),
uRL: `[https://www.advancednavigation.com/](https://www.advancednavigation.com/inertial-navigation-systems/fog-gnss-ins/boreas/)`
```
   inertial-navigation-systems/fog-gnss-ins/
```

`[boreas/](https://www.advancednavigation.com/inertial-navigation-systems/fog-gnss-ins/boreas/)` .

[97] Gg1320an digital ring laser gyroscope (honeywell, charllote, usa), Product information (2015), uRL: `[https://aerospace.](https://aerospace.honeywell.com/us/en/products-and-services/product/hardware-and-systems/sensors/gg1320an-digital-ring-laser-gyroscope)`
```
   honeywell.com/us/en/products-and-services/
   product/hardware-and-systems/sensors/
```

`[gg1320an-digital-ring-laser-gyroscope](https://aerospace.honeywell.com/us/en/products-and-services/product/hardware-and-systems/sensors/gg1320an-digital-ring-laser-gyroscope)` .

[98] S. H. Haji and A. M. Abdulazeez, Comparison of optimization techniques based on gradient descent algo[rithm: A review, PalArch’s Journal of Archaeology of](https://archives.palarch.nl/index.php/jae/article/view/6705)
[Egypt / Egyptology](https://archives.palarch.nl/index.php/jae/article/view/6705) **18**, 2715 (2021).

[99] C. A. Floudas, _Deterministic global optimization: the-_
_ory, methods and applications_, Vol. 37 (Springer Science
and Business Media, 2013).

[100] A. G. Baydin, B. A. Pearlmutter, A. A. Radul, and J. M.
Siskind, Automatic differentiation in machine learning:
a survey, Journal of Marchine Learning Research **18**, 1
(2018).

[101] S. Mohamed, M. Rosca, M. Figurnov, and A. Mnih,
Monte carlo gradient estimation in machine learning,
Journal of Machine Learning Research **21** (2020).

[102] L. Misoguti, S. Backus, C. G. Durfee, R. Bartels, M. M.
Murnane, and H. C. Kapteyn, Generation of broadband
[vuv light using third-order cascaded processes, Phys.](https://doi.org/10.1103/PhysRevLett.87.013601)
Rev. Lett. **[87](https://doi.org/10.1103/PhysRevLett.87.013601)**, 013601 (2001).

[103] S. Molesky, Z. Lin, A. Y. Piggott, W. Jin, J. Vuckovi´c,
and A. W. Rodriguez, Inverse design in nanophotonics,
[Nature Photonics](https://doi.org/10.1038/s41566-018-0246-9) **12**, 659 (2018).

[104] K. Csill´ery, M. G. Blum, O. E. Gaggiotti, and
O. Fran¸cois, Approximate bayesian computation (abc)
in practice, Trends in ecology and evolution **25**, 410
(2010).

[105] R. Horst and H. Tuy, _[Global Optimization: Determinis-](https://books.google.com/books?id=Pe_1CAAAQBAJ)_
_[tic Approaches](https://books.google.com/books?id=Pe_1CAAAQBAJ)_ (Springer Berlin Heidelberg, 2013).

[106] T. B¨ack and H.-P. Schwefel, An overview of evolution[ary algorithms for parameter optimization, Evolution-](https://doi.org/10.1162/evco.1993.1.1.1)
[ary Computation](https://doi.org/10.1162/evco.1993.1.1.1) **1**, 1 (1993).

[107] Q. Wu, Y. Cao, H. Wang, and W. Hong, Machinelearning-assisted optimization and its application to antenna designs: [Opportunities and challenges, China](https://doi.org/10.23919/JCC.2020.04.014)
[Communications](https://doi.org/10.23919/JCC.2020.04.014) **17**, 152 (2020).

[108] N. Aage, E. Andreassen, B. S. Lazarov, and O. Sigmund,
Giga-voxel computational morphogenesis for structural
design, Nature **550**, 84 (2017).

[109] Z. Lin, R. Pestourie, C. Roques-Carmes, Z. Li, F. Capasso, M. Soljaˇci´c, and S. G. Johnson, End-to-end
metasurface inverse design for single-shot multi-channel
imaging, Opt. Express **[30](https://doi.org/10.1364/OE.449985)**, 28358 (2022).

[110] C. Wang, M. Zhang, M. Yu, R. Zhu, H. Hu, and M. Loncar, Monolithic lithium niobate photonic circuits for
[kerr frequency comb generation and modulation, Na-](https://doi.org/10.1038/s41467-019-08969-6)
[ture Communications](https://doi.org/10.1038/s41467-019-08969-6) **10**, 978 (2019).

[111] M. Yu, D. Barton III, R. Cheng, C. Reimer, P. Kharel,
L. He, L. Shao, D. Zhu, Y. Hu, H. R. Grant, L. Jo

hansson, Y. Okawachi, A. L. Gaeta, M. Zhang, and
M. Lonˇcar, Integrated femtosecond pulse generator on
thin-film lithium niobate, Nature **612** [, 252 (2022).](https://doi.org/10.1038/s41586-022-05345-1)

[112] J. Lu, D. N. Puzyrev, V. V. Pankratov, D. V. Skryabin,
F. Yang, Z. Gong, J. B. Surya, and H. X. Tang, Twocolour dissipative solitons and breathers in microres[onator second-harmonic generation, Nature Communi-](https://doi.org/10.1038/s41467-023-38412-w)
cations **[14](https://doi.org/10.1038/s41467-023-38412-w)**, 2798 (2023).

[113] T. Erneux and P. Glorieux, _[Laser Dynamics](https://doi.org/10.1017/CBO9780511776908)_ (Cambridge University Press, 2010).

[114] A. Gavrielides, V. Kovanis, and T. Erneux, Analytical
stability boundaries for a semiconductor laser subject
[to optical injection, Optics Communications](https://doi.org/https://doi.org/10.1016/S0030-4018(96)00705-5) **136**, 253
[(1997).](https://doi.org/https://doi.org/10.1016/S0030-4018(96)00705-5)



18


[115] H. Sayama, Introduction to the modeling and analysis
of complex systems (2015).

[116] M. O. Scully and M. S. Zubairy, _[Quantum Optics](https://doi.org/10.1017/CBO9780511813993)_ (Cambridge University Press, 1997).

[117] D. D. Smith, H. Chang, L. Arissian, and J. C. Diels,
[Dispersion-enhanced laser gyroscope, Phys. Rev. A](https://doi.org/10.1103/PhysRevA.78.053824) **78**,
[053824 (2008).](https://doi.org/10.1103/PhysRevA.78.053824)

[118] M. S. Stefszky, C. M. Mow-Lowry, S. S. Y. Chua,
D. A. Shaddock, B. C. Buchler, H. Vahlbruch, A. Khalaidovski, R. Schnabel, P. K. Lam, and D. E. McClelland, Balanced homodyne detection of optical quantum
[states at audio-band frequencies and below, Classical](https://doi.org/10.1088/0264-9381/29/14/145015)
[and Quantum Gravity](https://doi.org/10.1088/0264-9381/29/14/145015) **29**, 145015 (2012).


