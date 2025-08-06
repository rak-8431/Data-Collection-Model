**Millimeter-wave interconnects for microwave-frequency quantum machines**


Marek Pechal _[∗]_ and Amir H. Safavi-Naeini _[†]_

_Ginzton Laboratory, Stanford University, Stanford, California 94305, USA_
(Dated: June 19, 2017)


Superconducting microwave circuits form a versatile platform for storing and manipulating quantum information. A major challenge to further scalability is to find approaches for connecting these
systems over long distances and at high rates. One approach is to convert the quantum state of
a microwave circuit to optical photons that can be transmitted over kilometers at room temperature with little loss. Many proposals for electro-optic conversion between microwave and optics use
optical driving of a weak three-wave mixing nonlinearity to convert the frequency of an excitation.
Residual absorption of this optical pump leads to heating, which is problematic at cryogenic temperatures. Here we propose an alternative approach where a nonlinear superconducting circuit is driven
to interconvert between microwave-frequency (7 _×_ 10 [9] hertz) and millimeter-wave-frequency photons
(3 _×_ 10 [11] hertz). To understand the potential for quantum state conversion between microwave and
millimeter-wave photons, we consider the driven four-wave mixing quantum dynamics of nonlinear
circuits. In contrast to the linear dynamics of the driven three-wave mixing converters, the proposed
four-wave mixing converter has nonlinear decoherence channels that lead to a more complex parameter space of couplings and pump powers that we map out. We consider physical realizations of such
converter circuits by deriving theoretically the upper bound on the maximum obtainable nonlinear
coupling between any two modes in a lossless circuit, and synthesizing an optimal circuit based on
realistic materials that saturates this bound. Our proposed circuit dissipates less than 10 _[−]_ [9] times
the energy of current electro-optic converters per qubit. Finally, we outline the quantum link budget
for optical, microwave, and millimeter wave connections, showing that our approach is viable for
realizing interconnected quantum processors for intracity or quantum datacenter environments.



**I.** **INTRODUCTION**


As engineered quantum systems of ever-greater complexity are realized in labs across the world, it is important to address the practical challenges facing largescale machines. One vision of scaling involves the construction of a quantum internet [1] enabled by nodes
connected via links that distribute entanglement at a
high rate. High bandwidth quantum interconnects able
to faithfully transmit quantum information may facilitate implementation of large-scale quantum systems composed in a modular way of specialized subsystems [2]. In
the superconducting circuits architecture [3] – one of the
most promising platforms for engineered quantum systems – short-distance connections use on-chip coplanar
stripline or machined hollow waveguides. But options
for connecting qubits across longer distances are limited.
Losses in long superconducting waveguides and the difficulty of cooling them to millikelvin temperatures pose a
challenge in distributing entanglement across a network.
Estimates of losses in hollow metallic waveguides at dilution cryostat temperatures [4–6] indicate that direct links
longer than tens of meters are impractical. Moreover, the
low electromagnetic carrier frequency used to transmit
the quantum information means that these wavelengthscale waveguides are physically large and are affected by
noise due to the significant thermal photon occupation
at higher temperatures.


_∗_ [mpechal@stanford.edu](mailto:mpechal@stanford.edu)

_†_ [safavi@stanford.edu](mailto:safavi@stanford.edu)



A commonly suggested approach to circumvent the
three serious limitations of microwave-frequency interconnects – high loss, large size, and excess thermal noise
– is to convert the quantum information processed in the
microwave-frequency quantum machine into optical photons for transmission. Optical fibers provide a medium
that has losses below 0 _._ 2 dB/km over several terahertz of
bandwidth with essentially no background thermal photon occupation. There is now a wide-ranging effort to
realize quantum microwave-to-optical converters. Often
such converters use strong optical pumping of a weak
electromagnetic nonlinearity to shift signals across the
five orders of magnitude disparity in energy. The high optical pump power introduces significant heat dissipation
per converted qubit which ultimately limits transmission

rates.

Here we propose and investigate the feasibility of an
alternative approach, _i.e._, conversion of the microwave
signals to millimeter wave (mm-wave) frequencies in the
range of hundreds of gigahertz. As we will show, an
advantage in comparison with microwave connections is
that links useful for quantum information transfer can
be realized at much more modest cryogenic temperatures and with a smaller footprint. Compared to optical links, it avoids the need for strong optical pumping
of the electro-optic converters and associated issues with
heating and optical absorption in superconductors that
may limit scaling.
We start in section II by describing the merits and
limitations of current approaches. We are particularly
interested in conversion rate limitation due to the energy
consumption of existing methods based on three-wave
mixing. We present a theoretical description of mm

wave systems that use four-wave mixing to convert information between mm-wave and microwave frequencies
in section III. To understand how such a converter circuit
can make orders of magnitude higher transmission rates
possible, we place bounds on the energy consumption.
We do this by deriving a general theorem in section IV
that sets an upper bound on the effective interaction rate
achievable between any two modes in an arbitrary lossless quantum circuit incorporating nonlinear elements. In
section V we use this sum rule to arrive at estimates of
circuit parameters and propose circuits that saturate this
bound and enable significant interaction rates with current state-of-the-art materials. We calculate the energy
dissipated per converted qubit in section VI. Note that
unlike the three-wave mixing processes which become
linear at large pump powers, nonlinear effects become
more important with increasing pump power in conversion schemes based on four-wave mixing. This means
that there is a trade-off between high conversion rates
and linearity. To understand the resulting upper limits
of achievable conversion rates, we need to carefully consider the nonlinear effective Hamiltonian and account for
shot noise decoherence channels which result from treating the pump as a quantized mode rather than a classical
drive. The more complex nonlinear dynamics leads to a
rich parameter space that we explore in section VI. We
note that these nonlinear effects were not considered in
the analysis of four-wave mixing conversion experiments
demonstrated to-date [7, 8], as they operated in a regime
where fully classical treatment of the pump was satisfactory. Finally, in sections VII and VIII we compare the
mm-wave approach to the pure microwave and optical
methods by taking into account the expected end-to-end
losses and the physical space required by the link.


**II.** **OPTICAL-TO-MICROWAVE CONVERSION**

**ENERGY AND MOTIVATION FOR MM-WAVES**


Parametric processes can be used for quantum conversion of excitations with vastly different energies [9,
10]. For conversion between optical and microwave frequency excitations, the three-wave mixing process provided by optomechanics [11–15], electro-optics [16–18],
and magneto-optics [19] can be used. We describe these
processes using an interaction Hamiltonian _g_ 0 _a_ ˆ _[†]_ _a_ ˆ( [ˆ] _b_ + [ˆ] _b_ _[†]_ ),
where ˆ _a_ and [ˆ] _b_ are the annihilation operators for the
optical mode and the microwave-frequency resonance.
The basic requirement in all cases is that the parametrically enhanced interaction rate _g_ 0 _[√]_ ~~_n_~~ p ~~,~~ where _n_ p is the
mean optical pump photon occupation, equals the geometric mean of the losses into the microwave and optical channels. This condition is captured by the requirement of unity cooperativity, _C ≡_ 4 _g_ 0 [2] _[n]_ [p] _[/κ]_ [opt] _[κ]_ _[µ]_ [w] [= 1]
(see appendix A). Here _κ_ _µ_ w is the loaded microwave
bandwidth, which is the bandwidth of conversion. A
pump photon occupation of _n_ p leads to a heating rate
of _P_ heating = _n_ p _κ_ opt,i where _κ_ opt,i is the part of the op


2


tical linewidth due to absorption and scattering into the
cryogenic environment. From here we can calculate an
energy per “bit” or temporal mode that is converted:



2
1
(1)
� _η_ [2] (1 _−_ _η_ [2] ) _[,]_



_E_ qbit = ℏ _ω_ opt



_κ_ opt,i
� _g_ 0



where the efficiency _η_ is defined by the relation _κ_ opt,i =
(1 _−_ _η_ [2] ) _κ_ opt . _E_ qbit is an important figure of merit as it
sets a bound on the achievable conversion rate due to the
maximum allowed heat load _P_ max in the cryostat. This
upper bound is given by _P_ max _/E_ qbit, so we should aim
to minimize _E_ qbit . Note that since we can in principle
have a large number of converters operating in parallel,
it is the energy per bit which determines the throughput
rather than just the bandwidth of the converter. As the
time required to convert one qubit is given by the inverse
of the converter’s bandwidth ∆, we can estimate _E_ qbit
in terms of the power _P_ heating dissipated by the device
operating in a continuous mode as _E_ qbit = _P_ heating _/_ ∆.
To outline the technical challenges in optimizing _E_ qbit,
we note an interesting relation between the quantum converters and classical electro-optic modulators. In classical electro-optic modulators where an electrical signal is
used to modulate an optical field, the important figure of
merit is the electrical energy required to switch the optical beam. This is approximately equal to the charging
energy of the capacitor _C_ m surrounding an electro-optic
medium, _E_ cbit _∝_ _C_ m _V_ _π_ [2] [[20]. The voltage] _[ V]_ _[π]_ [needed to]
switch the state is determined by the geometry and the
material’s nonlinear properties. We can estimate _V_ _π_ for
the optically resonant systems typically considered for
quantum conversion by noting that a shift in frequency
on the order of the optical linewidth _κ_ opt is needed to
switch the beam from an on to an off state, and so we
set _V_ _π_ = _κ_ opt _/g_ V where _g_ V is the shift in the optical cavity frequency per volt. This parameter is related simply
to the modal coupling rate as _g_ 0 = _g_ V _V_ zp, where _V_ zp is
the zero point voltage fluctuation amplitude, leading to
a relation


_E_ qbit _∝_ _[ω]_ [o][p][t] _E_ cbit _._ (2)

_ω_ _µ_ w


A surprising aspect of this relation is that _E_ qbit and _E_ cbit
correspond to different types of loss. _E_ qbit accounts for
the heating when _optical_ energy is dissipated in the modulator, while _E_ cbit is the _microwave_ energy required to
switch a classical modulator. The energy consumption
of classical electro-optic modulators, _E_ cbit, has been subject to intense optimization by industry and academia in
the last decade for interconnect and data center applications. Current world records are on the order of femtojoules [21]. A quantum converter leveraging the best
available classical technology would therefore be limited
to _E_ qbit _≈_ 1 _−_ 10 nanojoules due to the “quantum conversion” prefactor _ω_ opt _/ω_ _µ_ w in equation (2). Similar and
slightly lower numbers are obtained for recent experimental efforts utilizing mechanical resonators [13–15] as intermediaries. From here we conclude that reducing _E_ qbit


can be accomplished either by improving the magnitude
of the nonlinearity ( _g_ 0 _/κ_ opt,i ) or by reducing the carrier
frequency _ω_ opt . As we will see below, moving the carrier
from optical (10 [14] _−_ 10 [15] hertz) to mm-wave frequencies
(10 [11] hertz) achieves both.


**III.** **MICROWAVE TO MM-WAVE**

**CONVERSION THEORY**


The envisaged method for efficiently converting the
quantum state of photons between gigahertz and hundreds of gigahertz with small added noise is an extension
of the impedance matched three-wave mixing scheme proposed in [11]. Variants of this technique have been used
for interconverting microwave-frequency photons [22–25],
optical-frequency photons [26, 27], and there are on-going
experiments to demonstrate conversion between optical
and microwave frequencies [13–15, 28]. In superconducting circuits, the more natural nonlinearity is a nonlinear
kinetic inductance which leads to four-wave mixing. Conversion between modes by four-wave mixing was initially
considered by Louisell _et al._ [9] and quantum converters
at microwave [7] and optical frequencies [8] have been experimentally demonstrated. The key idea is that pumping at an intermediate frequency couples microwave and
a mm-wave resonant modes _a_ and _b_ and induces an effective beam-splitter interaction _g_ ( _a_ _[†]_ _b_ + _b_ _[†]_ _a_ ). The two
modes are coupled to open transmission lines with rates
_κ_ _µ_ w and _κ_ mm . A fraction of the power sent through the
microwave line is up-converted by the pumped system
and emitted into the mm-wave line. An input-output
theory analysis (see Appendix A) shows that the theoretical efficiency of this conversion process reaches unity
when the cooperativity parameter _C_ = 4 _g_ [2] _/κ_ _µ_ w _κ_ mm is
equal to one. The beam-splitter coupling strength required for perfect conversion is therefore given by


_g_ [2] = [1] (3)

4 _[κ]_ _[µ]_ [w] _[κ]_ [mm] _[.]_


A kinetic inductor – typically a thin wire made of a
suitable material such a niobium nitride (NbN) or niobium titanium nitride (NbTiN) – is a weakly nonlinear
element approximately described by the Hamiltonian



ˆ

ˆ
_φ_ [2]
_H_ KI =



4 _L_ [3] _I_ _∗_ [2] _,_



_φ_ ˆ [2] _φ_ ˆ [4]

2 _L_ _[−]_ 4 _L_ [3]



where _φ_ [ˆ] is the difference of the flux variable � _V_ ˆ d _t_ across
the inductor, _I_ _∗_ is the _cross-over current_ [29] and _L_ the
wire’s low-current inductance. The term quadratic in _φ_ [ˆ]
corresponds to a linear inductor and we can include it
into the free Hamiltonian _H_ [ˆ] 0 of the circuit together with
terms due to the other linear circuit elements. Diagonalization of _H_ [ˆ] 0 then yields the normal modes of the circuit,
two of which will be the microwave mode _a_ and the mm
wave mode _b_ . The quartic term can then be treated as



3


� � � p =(� mm �� �w )/2 � mm

# (d)


FIG. 1. (a) Spectrum of the system, showing the three relevant modes and (b) a diagram representing their mutual interaction via the _φ_ [4] nonlinearity of the kinetic inductor and
coupling to their respective continuum input/output fields.
(c) The effective coupled system of modes _a_ and _b_ when _c_ is
coherently displaced by a strong pump signal. (d) Model of
heat dissipation due to the pump tone at the base stage of
the cryostat. The terms shown in red are, from top left to
bottom right, the internal dissipation in the pump mode and
the pump line losses of the incoming and reflected field.


a perturbation inducing four-wave mixing. In particular,
it enables two photons of a strong pump at a frequency
_ω_ p = ( _ω_ mm _−_ _ω_ _µ_ w ) _/_ 2 to combine with a microwave photon at _ω_ _µ_ w and produce a mm-wave photon at _ω_ mm .
We assume that to couple the pump signal into the
system, it is designed to have a third normal mode _c_
at the pump frequency _ω_ p, as shown schematically in
Figs. 1(a,b). We will write the operator _φ_ [ˆ] as a combination of the ladder operators ˆ _a,_ [ˆ] _b,_ ˆ _c_ of the three relevant
modes: _φ_ [ˆ] = _φ_ _a_ (ˆ _a_ + ˆ _a_ _[†]_ ) + _φ_ _b_ ( [ˆ] _b_ + [ˆ] _b_ _[†]_ ) + _φ_ _c_ (ˆ _c_ + ˆ _c_ _[†]_ ). We perform the rotating wave approximation (RWA), retaining
only energy-conserving terms in _φ_ [ˆ] [4] . After putting the result in normal order, we get terms which are second and
fourth order in the ladder operators. The resulting form
of the Hamiltonian is shown in full detail in appendix B.


The quadratic terms describe a dressing of the normal mode frequencies by the nonlinearity and we will absorb them into _H_ [ˆ] 0 . We are then left with a Hamiltonian
containing terms such as ˆ _a_ _[†]_ _a_ ˆ _[†]_ _a_ ˆ _a_ ˆ describing anharmonicities of the modes, cross-Kerr coupling terms of the form

ˆ ˆ ˆˆ
_a_ _[†]_ _a_ [ˆ] _b_ _[†]_ [ˆ] _b_ and an energy exchange term _g_ 0 (ˆ _a_ [ˆ] _b_ _[†]_ _cc_ + H _._ c _._ )
If the mode _c_ is driven resonantly by a coherent pump
tone, this results in a constant displacement of ˆ _c_ to
_c_ ˆ+ _[√]_ ~~_n_~~ p in the reference frame co-rotating with the pump.
Here _n_ p is the mean number of photons induced in the
mode by the pump. As in other four-wave mixing conversion schemes, we assume that _n_ p _≫_ 1 and to first
approximation, we only keep the largest coupling terms
proportional to _n_ p in the Hamiltonian. In our initial
analysis of the system, we neglect the lower-order terms.
Later in section VI and appendix C, we analyze the effects of the higher order terms in ˆ _c_, which cause nonlinear
behavior of the pump mode, and the cross terms such
as ˆ _a_ _[†]_ _a_ ˆ _c_ ˆ _[√]_ ~~_n_~~ p, which induce shot noise dephasing of the
converted photons. This allows us to identify operating
regimes in which the linear approximation is justified.
Assuming for now that nonlinearities in the Hamiltonian can indeed be neglected, displacement of the cou
ˆˆ
pling term ˆ _a_ [ˆ] _b_ _[†]_ _cc_ + H _._ c _._ yields the desired beam-splitter
interaction of the form _g_ 0 _n_ p (ˆ _a_ _[†]_ [ˆ] _b_ + [ˆ] _b_ _[†]_ _a_ ˆ), where the coupling strength is


_c_
_g_ 0 = _−_ [3] _[φ]_ _[a]_ _[φ]_ _[b]_ _[φ]_ [2] _._ (4)
_L_ [3] _I_ _∗_ [2]


The system can then be effectively described by two directly coupled modes, as shown in Fig. 1(c).
If the system parameters are chosen such that the
dressed modes _a_ and _b_ are resonant in the reference frame
co-rotating with the pump tone and the matching condition

4 _g_ 0 [2] _[n]_ [2] p = 1 (5)
_κ_ _µ_ w _κ_ mm


is satisfied, the incoming fields _a_ in and _b_ in resonant with
the modes are perfectly converted into _b_ out and _a_ out, respectively.
To further evaluate the coupling _g_ 0, we need to know
the product _φ_ _a_ _φ_ _b_ _φ_ [2] _c_ [of vacuum fluctuation amplitudes]
of _φ_ [ˆ] for the three modes. Instead of calculating it for
any specific circuit configuration, we will derive a very
general result about vacuum fluctuation amplitudes in an
arbitrary linear circuit and use it to find the maximum
achievable value of _φ_ _a_ _φ_ _b_ _φ_ [2] _c_ [. We believe this result may be]
very useful in the process of designing quantum circuits
and we therefore show its derivation in some detail in the
following section.


**IV.** **SUM RULE FOR VACUUM FLUCTUATION**

**AMPLITUDES**


The process of electrical circuit quantization is usually
presented in the context of Lagrangian and Hamiltonian



4


dynamics [30]. Although the procedure to arrive at the
quantized model is straightforward, it is not immediately
obvious if there is a connection between its parameters
such as the vacuum fluctuation amplitudes and classical
parameters of the circuits such as the impedance matrix.
The answer to this question turns out to be positive and
provides a convenient shortcut from the circuit diagram
to the quantum Hamiltonian. It can be derived either
from considering a specific canonical form of the circuit,
as for example in [31], or more generally as follows:
An arbitrary lossless linear circuit can be represented
as a network of capacitors and inductors described by a
capacitance matrix **C** and an inductance matrix **L** . The
impedance matrix is then given by


**Z** ( _ω_ ) = (i _ω_ **C** + (i _ω_ **L** ) _[−]_ [1] ) _[−]_ [1] _._


This matrix is singular for _ω_ equal to any of the resonance
frequencies _ω_ 1 _, ω_ 2 _, . . ._ of the circuit. A simple algebraic
manipulation shows that **Z** ( _ω_ ) can be written as


**Z** ( _ω_ ) = i _ω_ **C** _[−]_ [1] _[/]_ [2] **U** ( **D** _−_ _ω_ [2] ) _[−]_ [1] **U** [T] **C** _[−]_ [1] _[/]_ [2] _,_


where **U** is an orthogonal transformation which brings
the symmetric matrix **C** _[−]_ [1] _[/]_ [2] **L** _[−]_ [1] **C** _[−]_ [1] _[/]_ [2] into its diagonal
form **D** = diag( _ω_ 1 [2] _[, ω]_ 2 [2] _[, . . .]_ [). From here it follows that the]
residues of the impedance matrix poles are given by


res _ω_ _k_ _Z_ _ij_ = _−_ [i]

2 [(] **[C]** _[−]_ [1] _[/]_ [2] **[U]** [)] _[ik]_ [(] **[C]** _[−]_ [1] _[/]_ [2] **[U]** [)] _[jk]_ _[.]_



we can easily verify that _H_ [ˆ] = [�] _k_ [ℏ] _[ω]_ _[k]_ [(ˆ] _[a]_ _[†]_ _k_ _[a]_ [ˆ] _[k]_ [ + 1] _[/]_ [2) and]

the operators ˆ _a_ _k_ satisfy the canonical commutation relations [ˆ _a_ _i_ _,_ ˆ _a_ _[†]_ _j_ [] =] _[ δ]_ _[ij]_ [, assuming that [ˆ] _[φ]_ _[i]_ _[,]_ [ ˆ] _[q]_ _[j]_ [] = i][ℏ] _[δ]_ _[ij]_ [. By]
inverting this relation, we obtain


ˆ
_φ_ _i_ = � _φ_ [(] _i_ _[k]_ [)] (ˆ _a_ _k_ + ˆ _a_ _[†]_ _k_ [)] _[,]_


_k_


where the vacuum fluctuation amplitudes _φ_ [(] _i_ _[k]_ [)] associated with node _i_ and normal mode _k_ are given by
( **C** _[−]_ [1] _[/]_ [2] **U** ) _ik_ ~~�~~ ℏ _/_ 2 _ω_ _k_ . Combining this result with the ex
pression for the impedance matrix residues, we get


res _ω_ _k_ _Z_ _ij_ = _−_ [i] _[ω]_ ℏ _[k]_ _[φ]_ _i_ [(] _[k]_ [)] _φ_ [(] _j_ _[k]_ [)] _[.]_ (6)


This equation provides a simple way to directly access the vacuum fluctuation amplitudes of the node fluxes
from the impedance of the circuit. The residues of the
impedance matrix in general depend on the capacitive



The matrix **U** is closely related to the canonical transformation which diagonalizes the circuit’s Hamiltonian
_H_ = [1] [1]

2 _**[q]**_ [T] **[C]** _[−]_ [1] _**[q]**_ [ +] 2 _**[φ]**_ [T] **[L]** _[−]_ [1] _**[φ]**_ [ written in terms of the vec-]

tors _**q**_ and _**φ**_ of node charges and fluxes. Indeed, if we
define



_a_ ˆ _k_ = _[ω]_ _k_ [1] _[/]_ [2] ( **C** [1] _[/]_ [2] **U** ) _ik_ _φ_ [ˆ] _i_ + i ~~_√_~~ 2 _ω_ ℏ _k_ _[−]_ [1] _[/]_ [2] ( **C** _[−]_ [1] _[/]_ [2] **U** ) _ik_ _q_ ˆ _i_ _,_


5



as well as inductive elements of the circuit. In typical
superconducting circuits, the nonlinear elements are the
inductors and it is therefore natural to ask if there is
any fundamental relation linking the inductance matrix
to the vacuum fluctuation amplitudes, independently of
the capacitance matrix. To derive such a relation, we
divide Eq. (6) by _ω_ _k_ [2] [and sum over all modes] _[ k]_ [.] The
resulting sum on the left-hand side can be evaluated using Cauchy’s integral theorem. The form of **Z** ( _ω_ ) implies
that the complex integral of **Z** ( _ω_ ) _/ω_ [2] along a circle of radius _R →∞_ asymptotically approaches zero. This means
that the sum of residues of **Z** ( _ω_ ) _/ω_ [2] vanishes. These
residues are res _±ω_ _k_ **Z** _/ω_ _k_ [2] [due to the poles of] **[ Z]** [ at] _[ ±][ω]_ _[k]_
plus the additional residue at _ω_ = 0 introduced by the
1 _/ω_ [2] term. This last residue is equal to **Z** _[′]_ (0) = i **L** . We
therefore get


# _j_ (a) (b) j L ij [(eff)]






# (c)


# _i_ _j_






# (d)



130 fF 1.2 fF



�


_k_



_φ_ [(] _i_ _[k]_ [)] _φ_ [(] _j_ _[k]_ [)]
= [1]
ℏ _ω_ _k_ 2 _[L]_ _[ij]_ _[.]_



The nonlinear terms in the Hamiltonian are directly
related to the vacuum fluctuation amplitudes ∆ _φ_ [(] _ij_ _[k]_ [)] _≡_


_−_
_φ_ [(] _i_ _[k]_ [)] _φ_ [(] _j_ _[k]_ [)] of flux differences across the nonlinear components. For these, the last equation implies



2 _[L]_ _ij_ [(eff)] _,_ (7)



FIG. 2. (a) Schematic representation of an arbitrary linear circuit and the vacuum fluctuation amplitude ∆ _φ_ [(] _ij_ _[k]_ [)] in
a normal mode _k_ of the flux difference across an inductance
_L_ (highlighted in purple) connecting its two nodes _i_ and _j_ .
According to the sum rule expressed by Eq. (7), this vacuum
fluctuation amplitude is related to the effective inductance
_L_ [(eff)] _ij_ (b) we would measure by an ideal impedance meter in
a circuit from which the capacitive elements have been removed (c). This inductance is in turn bounded from above
by _L_ . (d) An example of a circuit in a Cauer topology in
which the product _φ_ _a_ _φ_ _b_ _φ_ _c_ [2] [of vacuum fluctuation amplitudes]
across the inductance _L_ is maximized for given mode frequencies _ω_ _a_ _/_ 2 _π_ = 7 GHz, _ω_ _b_ _/_ 2 _π_ = 300 GHz, _ω_ _c_ = ( _ω_ _b_ _−_ _ω_ _a_ ) _/_ 2 and
for _L_ = 1 nH.


(∆ _φ_ [(] _ij_ _[k]_ [)] [)] [2] _[/]_ [ℏ] _[ω]_ _[k]_ _[m]_ _[k]_ [ is identical for all] _[ k]_ [, that is if]



�


_k_



(∆ _φ_ [(] _ij_ _[k]_ [)] [)] [2]



_φ_ _ij_

= [1]
ℏ _ω_ _k_ 2



where _L_ [(eff)] _ij_ _≡_ _L_ _ii_ + _L_ _jj_ _−_ _L_ _ij_ _−_ _L_ _ji_ is the equivalent
inductance we would measure between nodes _i_ and _j_ .
This equation relates elements of the inductance matrix to the vacuum fluctuation amplitudes of a flux difference between an arbitrary pair of nodes. In particular,
if two nodes are directly connected by an inductance _L_
then _L_ [(eff)] _ij_ _≤_ _L_ (with equality if and only if there is no
path of inductors linking the two nodes except for this direct connection) and Eq. (7) therefore gives us an upper
bound on a weighted sum of the squared vacuum fluctuation amplitudes over all modes. Since we are typically
interested in their products rather than sums, we can
use the inequality between the geometric and arithmetic
mean to write



(∆ _φ_ [(] _ij_ _[k]_ [)] [)] [2]



_φ_ _ij_ [)] = _[m]_ _[k]_ _[L]_

ℏ _ω_ _k_ 2 _M_



2 _M_ _[.]_



Using Eq. (6), we can rewrite this condition in terms of
the impedance _Z_ _ij_ [(eff)] measured between nodes _i_ and _j_ :

res _ω_ _k_ _Z_ _ij_ [(eff)] = _−_ [i] _[ω]_ _k_ 2 [2] _[m]_ _M_ _[k]_ _[L]_ _._ (9)



_L_
_k_ (∆ _φ_ [(] _ij_ _[k]_ [)] [)] _[m]_ _[k]_ _[ ≤]_ � 2



�



2 _M_



_M/_ 2
� � _k_ (ℏ _ω_ _k_ _m_ _k_ ) _[m]_ _[k]_ _[/]_ [2], where



_M_ = _m_ 1 + _m_ 2 + _. . ._ (8)


This inequality is the main result of this section. It puts
an upper bound on products of vacuum fluctuation amplitudes across an inductor only in terms of its inductance
and the frequencies of the modes. It therefore allows us
to estimate coupling rates achievable with a given nonlinear element between modes at specific frequencies, with
no reference to the details of the underlying circuit. The
bound is sharp – it is saturated when _L_ [(eff)] _ij_ = _L_ and



Circuits which saturate inequality (8) can be implemented with passive circuits. This follows from the classical realizability condition in network synthesis theory

[32, 33] which states that a function _Z_ ( _ω_ ) can be realized
as an impedance of a passive circuit if and only if _Z_ ( _−_ i _s_ )
is a positive real function of _s_ . The condition given by
Eq. (9) prescribes the values _r_ _k_ of the impedance residues
at its positive real poles _ω_ _k_ . A function satisfying it can
be written as _Z_ _ij_ [(eff)] ( _ω_ ) = [�] _k_ _[r]_ _[k]_ _[/]_ [(] _[ω][ −]_ _[ω]_ _[k]_ [)] _[ −]_ _[r]_ _k_ _[∗]_ _[/]_ [(] _[ω]_ [ +] _[ ω]_ _[k]_ [).]

Since the residues _r_ _k_ are purely imaginary with a negative
imaginary part, _Z_ _ij_ [(eff)] ( _−_ i _s_ ) is a positive real function.

The requirement that _L_ [(eff)] _ij_ = _L_, in other words that
there is no path of inductors shunting _L_, can be satisfied


by choosing a suitable topology for the circuit – for example Foster’s second form or a Cauer topology, as shown
in Fig. 2(d).


**V.** **MAXIMUM COUPLING BETWEEN THE**

**MODES**


We can use the results of section IV to evaluate the
maximum achievable beam-splitter coupling in our converter system. The quantity of interest is _φ_ _a_ _φ_ _b_ _φ_ [2] _c_ [, where]
_φ_ _a_, _φ_ _b_ and _φ_ _c_ are the vacuum fluctuation amplitudes of
the microwave, mm-wave and pump mode, which become
∆ _φ_ [(] _ij_ _[a]_ [)] [, ∆] _[φ]_ [(] _ij_ _[b]_ [)] [and ∆] _[φ]_ [(] _ij_ _[c]_ [)] [in Eq. (8). In this particular case,]
we have _m_ _a_ = _m_ _b_ = 1 and _m_ _c_ = 2 which gives us



_L_
_φ_ _a_ _φ_ _b_ _φ_ [2] _c_ _[≤]_ � 8



2
~~�~~
�



ℏ _ω_ _a_ ~~�~~



ℏ _ω_ _b_ (2ℏ _ω_ _c_ ) _._ (10)



6


**VI.** **ENERGY DISSIPATED PER CONVERTED**

**QUBIT AND DEPHASING EFFECTS**


Heating generation in the converter is caused predominantly by the strong pump signal whose power in
turn depends linearly on the number of pump photons
_n_ p = _[√]_ ~~_κ_~~ _µ_ w ~~_κ_~~ mm ~~_/_~~ 2 _g_ 0 required to reach unit cooperativity. To estimate the dissipated power, we use a simplified
model of the pump line shown in Fig. 1(d). We assume
the section of the line in thermal contact with the base
stage of the cryostat is characterized by a transmittivity
_η_ . This will most likely be limited by losses in the line
and the elements connecting it to the superconducting
circuit. Note that unlike for standard microwave drive
lines, strong attenuation at base temperature to thermalize the field is not necessary here. The pump tone
frequency is in the 100 GHz range and the noise in the
field is therefore close to quantum-limited even if it is
thermalized only at 4 kelvin, where far greater cooling
power is available.
If the incoming and reflected pump photon flux at the
sample are _|c_ in _|_ [2] and _|c_ out _|_ [2] and the intrinsic loss rate
of the mode is _κ_ int, the total power dissipated at the
base stage can be expressed as a sum of the three terms
highlighted in red in Fig. 1(d). The photon fluxes are
related to _n_ p by _n_ p = _κ_ ext _|c_ in _|_ [2] _/_ ( _δ_ [2] + _κ_ [2] p _[/]_ [4) and] _[ |][c]_ [out] _[|]_ [2] [ =]
_|c_ in _|_ [2] _−_ _n_ p _κ_ int . Here _κ_ ext is the external coupling rate of
the mode which we can control by design, _κ_ p = _κ_ ext + _κ_ int
its total linewidth and _δ_ the detuning of the pump from
the mode’s resonance frequency. The dissipated power
therefore depends on the loss rates as



The maximum value of _φ_ _a_ _φ_ _b_ _φ_ [2] _c_ [given by the right-hand]
side is reached if _a_, _b_ and _c_ are the only modes coupling
to _L_, there is no inductive path shunting the kinetic inductor and if _φ_ [2] _a_ _[/]_ [ℏ] _[ω]_ _[a]_ [=] _[ φ]_ [2] _b_ _[/]_ [ℏ] _[ω]_ _[b]_ [ =] _[ φ]_ _c_ [2] _[/]_ [2][ℏ] _[ω]_ _[c]_ [.]
We then find that the maximum achievable exchange
coupling strength _g_ 0 given by Eq. (4) is

_g_ 0 = _−_ [3][ℏ][(] _[ω]_ [mm] _[ −]_ _[ω]_ _[µ]_ [w] [)] _[√]_ ~~_[ω]_~~ _[µ]_ [w] ~~_[ω]_~~ [mm] _._

64 _LI_ _∗_ [2]


The other important parameters of this system are the
Kerr couplings of mode _c_ – the coefficients of terms
such as ˆ _c_ _[†]_ _c_ ˆ _[†]_ _c_ ˆ _c_ ˆ, ˆ _a_ _[†]_ _a_ ˆ _c_ ˆ _[†]_ _c_ ˆ,. . ., as defined in appendix B. In
the configuration which optimizes the vacuum amplitude
product _φ_ _a_ _φ_ _b_ _φ_ [2] _c_ [, these are related to] _[ g]_ [0] [by]


_χ_ _c_ = _g_ 0 ( _ω_ mm _−_ _ω_ _µ_ w ) _/_ _[√]_ ~~_ω_~~ mm ~~_ω_~~ _µ_ w (11)

_χ_ _ac_ =2 _g_ 0 ~~�~~ _ω_ _µ_ w _/ω_ mm (12)

_χ_ _bc_ =2 _g_ 0 ~~�~~ _ω_ mm _/ω_ _µ_ w (13)


To estimate their numerical values, we consider a 5 nm
thick, 50 nm wide and 2 _µ_ m long kinetic inductor with
_L_ = 1 nH [34]. Assuming the same crossover current
density as determined in [29] for a 20 nm thick and 2 _._ 5 _µ_ m
wide wire, our inductor should have _I_ _∗_ = 0 _._ 05 mA. Here
and in the rest of the text, we will assume a microwave
frequency of _ω_ _µ_ w _/_ 2 _π_ = 7 GHz and a mm-wave frequency
_ω_ mm _/_ 2 _π_ = 300 GHz. For these values, we get


_g_ 0 _/_ 2 _π_ = _−_ 170 kHz _,_
_χ_ _c_ _/_ 2 _π_ = _−_ 1 _._ 1 MHz _,_
_χ_ _ac_ _/_ 2 _π_ = _−_ 51 kHz _,_
_χ_ _bc_ _/_ 2 _π_ = _−_ 2 _._ 2 MHz _._


The corresponding circuit, which is characterized
by the given resonance frequencies and the associated
impedance residues expressed by Eq. (9), can be built
up from lumped elements using standard circuit synthesis techniques. An example implementation in a Cauer
topology for the values stated above is shown in Fig. 2(d).



We can now see that since the bandwidth ∆does
not depend on the parameters of the pump mode, we
should choose _δ_ = 0 and _κ_ ext = _κ_ int to minimize
_E_ qbit = _P_ heating _/_ ∆. In this case of matched internal and
external coupling rates, the pump signal is fully absorbed
by mode _c_ and we get _P_ heating = ℏ _ω_ p _n_ p _κ_ int _/η_ . There are,
however, several other factors that constrain _κ_ p and _δ_
and we need to determine if we can in fact let _κ_ ext = _κ_ int
under these constraints.
First of all we would like to work in the regime where
mode _c_ behaves as a harmonic oscillator. If the nonlinear
frequency shift _χ_ _c_ _n_ p due to the self-Kerr term ˆ _c_ _[†]_ _c_ ˆ _[†]_ _c_ ˆ _c_ ˆ becomes large enough to significantly change the response
of the mode, it can no longer be treated as an approximately linear system. Then the approximation we made
by replacing ˆ _c_ with _[√]_ ~~_n_~~ p in the ˆ _a_ [ˆ] _b_ _[†]_ _c_ ˆ _c_ ˆ coupling term may
not be justified.
A calculation of the perturbation expansion of the resonator’s steady state _ρ_ in the Kerr nonlinearity _χ_ _c_, as
outlined in appendix E, shows that to lowest order in _χ_ _c_,
the state’s overlap with the closest coherent state _|α⟩_ is
reduced by an amount on the order of _n_ [2] p _[χ]_ _c_ [2] _[/]_ [(4] _[δ]_ [2] [ +] _[ κ]_ [2] p [).]
We will therefore require that 4 _δ_ [2] + _κ_ [2] p _[≥]_ _[Fn]_ [2] p _[χ]_ _c_ [2] [, where]



�



_P_ heating = ℏ _ω_ p _n_ p



�



_κ_ int _η_ + _[δ]_ [2] [ +] _[ κ]_ p [2] _[/]_ [4] (1 _/η −_ _η_ )
_κ_ ext



_._ (14)


_F_ is a dimensionless factor quantifying the linearity of
the pump mode. For linear operation, we will assume
_F ≫_ 1.


After substituting for _χ_ _c_ from Eq. (11) and for _n_ p from
the unit cooperativity requirement (5), the linearity condition can be written as


4 _δ_ [2] + _κ_ [2] p _[≥]_ _[Frκ]_ _[µ]_ [w] _[κ]_ [mm] _[,]_ (15)



7


where _r_ denotes the ratio ( _ω_ mm _−_ _ω_ _µ_ w ) [2] _/_ 4 _ω_ mm _ω_ _µ_ w (for
_ω_ mm _/_ 2 _π_ = 300 GHz and _ω_ _µ_ w _/_ 2 _π_ = 7 GHz we have approximately _r ≈_ 10). This inequality presents a lower
limit for _δ_ and _κ_ p . If the expression on the right-hand
side is smaller than 4 _κ_ [2] int [then we can set] _[ δ]_ [ = 0 and]
_κ_ ext = _κ_ int to reach the global minimum of the dissipated power _P_ heating in Eq. (14). Otherwise, the constrained minimum of _P_ heating is reached for _δ_ = 0 and _κ_ p
which saturates Eq. (15). We can then write the energy
per bit as



_κ_ int _/η_ for _Frκ_ _µ_ w _κ_ mm _<_ 4 _κ_ [2] int

_κ_ int _η_ + _[Frκ]_ ~~�~~ _Frκ_ _[µ]_ [w] _[κ]_ _µ_ [mm] w _κ_ [(] mm [1] _[/η]_ _−_ _[ −]_ _κ_ _[η]_ int [)] _[/]_ [4] for _Frκ_ _µ_ w _κ_ mm _≥_ 4 _κ_ [2] int (16)



_E_ qbit = [ℏ] _[ω]_ [p] _[√]_ ~~_[κ]_~~ _[µ]_ [w] ~~_[κ]_~~ [mm] _×_

2 _|g_ 0 _|_ ∆










We elucidate this result with the help of Fig. 3(a) which
shows a plot of _E_ qbit as a function of the two linewidths
_κ_ _µ_ w and _κ_ mm based on Eq. (16). In this example, we
again assume the mode frequencies to be _ω_ _µ_ w _/_ 2 _π_ =
7 GHz, _ω_ mm _/_ 2 _π_ = 300 GHz and _ω_ p = ( _ω_ mm _−_ _ω_ _µ_ w ) _/_ 2.
For the transmittance _η_ of the pump line at the cryostat’s base temperature, we choose _η_ = 0 _._ 9 and for the
linearity parameter _F_ = 100. To estimate the intrinsic
losses _κ_ int of mode _c_, we assume an internal quality factor
_Q_ mm _≈_ 1000, consistent with values previously observed
in measurements of NbTiN mm-wave resonators by Endo
_et al._ [35]. This gives us a value _κ_ int _/_ 2 _π_ = 150 MHz to
use in Eq. (16).


For combinations of linewidths below the blue diagonal
line in Fig. 3(a), the required number of pump photons
_n_ p _∝_ _[√]_ ~~_κ_~~ _µ_ w ~~_κ_~~ mm is small and the resulting frequency shift
of mode _c_ is small compared with its intrinsic linewidth.
We can therefore choose for the pump mode _κ_ ext = _κ_ int to
minimize _E_ qbit with respect to _κ_ ext . In this case, _E_ qbit
depends on the two linewidths _κ_ _µ_ w and _κ_ mm through
_n_ p _/_ ∆ _∝_ _[√]_ ~~_κ_~~ _µ_ w ~~_κ_~~ mm ~~_/_~~ ∆, as expressed by the first line in
Eq. (16). The lines of constant _E_ qbit in this regime occur
for _κ_ _µ_ w _κ_ mm = const. From the general expression for
the bandwidth ∆derived in Appendix A, we see that
_E_ qbit depends only on the ratio of the two linewidths
and reaches its minimum for _κ_ _µ_ w = _κ_ mm .


Increasing the linewidth to values above the blue line
forces us to increase the linewidth of mode _c_ above the
ideal value _κ_ p = 2 _κ_ int to keep its response approximately
linear. This makes the mode overcoupled and further increases the pump power required to reach the necessary
number of pump photons. The amount of power dissipated in the pump input line then increases, changing
the scaling of _P_ heating with the linewidths of modes _a_
and _b_ from _[√]_ ~~_κ_~~ _µ_ w ~~_κ_~~ mm to roughly _κ_ _µ_ w _κ_ mm . In the regime
where either _κ_ _µ_ w _≪_ _κ_ mm or _κ_ mm _≪_ _κ_ _µ_ w, the bandwidth
∆becomes simply proportional to the lower of the two
linewidths and therefore _E_ qbit scales linearly with the
larger linewidth. This explains why deep in the upper



region of Fig. 3(a) the lines of constant _E_ qbit become
roughly parallel with the horizontal axis.
Thus, in the absence of any other constraints, we would
minimize _E_ qbit by choosing _κ_ _µ_ w = _κ_ mm while the actual
values of the linewidths do not matter as long as they satisfy _Frκ_ _µ_ w _κ_ mm _<_ 4 _κ_ [2] int [. In practice, the two linewidths]
need to be significantly larger than the intrinsic losses of
modes _a_ and _b_ to achieve a conversion efficiency _T_ close
to unity. This is shown in Fig. 3(a) by the red dashed
lines of constant efficiency which we approximate by


_T ≈_ 1 _−_ max( _κ_ _µ_ w _,_ int _/κ_ _µ_ w _, κ_ mm _,_ int _/κ_ mm ) _._ (17)


To estimate the intrinsic losses _κ_ _µ_ w _,_ int and _κ_ mm _,_ int, we
again assume a mm-wave unloaded quality factor of 1000
and a microwave quality factor of 10 [5] . At the same time,
both _κ_ _µ_ w and _κ_ mm must be small compared with the
respective mode frequencies (quality factors need to be
much higher than 1), otherwise our analysis of the converter as a system with three discrete modes is not valid.
In fact, as explained below, the mm-wave linewidth needs
to be small even in comparison to the microwave frequency to justify our use of the rotating wave approximation when deriving the effective Hamiltonian of the
converter. The contour of _Q_ _µ_ m = 1 is shown in the plot
by the black dashed line and the contour _κ_ mm = _ω_ _µ_ w by
the solid black line.
In addition to the reduction in efficiency due to intrinsic dissipation of the modes captured by the parameter _T_, we must also take into account decoherence from
quantum noise processes arising from strongly pumping
a fourth-order nonlinearity. We group these into type
(1) and type (2) processes in accordance to whether the
terms giving rise to them in the Hamiltonian scale with
pump intensity as _O_ ( _[√]_ ~~_n_~~ p ) or _O_ ( _n_ p ), respectively. We
treat these two types of decoherence independently. Type
(1) processes arise from terms such as ˆ _ca_ ˆ _[†]_ _a_ ˆ and ˆ _ca_ ˆ [ˆ] _b_ _[†]_ and
are energy conserving. The effect of these terms can be
interpreted as the shot noise of the pump signal causing
fluctuations in the phase of the converted photons, or


8





quantity value cf.

microwave frequency _ω_ _µ_ w _/_ 2 _π_ 7 GHz
microwave linewidth _κ_ _µ_ w _/_ 2 _π_ 10 MHz
mm-wave frequency _ω_ mm _/_ 2 _π_ 300 GHz
mm-wave linewidth _κ_ mm _/_ 2 _π_ 2 GHz
pump mode frequency _ω_ p _/_ 2 _π_ 146 _._ 5 GHz
pump mode linearity _F ≡_ ( _κ_ p _/n_ p _χ_ _c_ ) [2] 100

pump line transmittivity _η_ 0 _._ 9


**derived quantities**
conversion bandwidth ∆ _/_ 2 _π_ 20 MHz (A11)
pump mode linewidth _κ_ p _/_ 2 _π_ 4 _._ 5 GHz (15)
number of pump photons _n_ p 420 (5)
coupling strength _g_ 0 _n_ p _/_ 2 _π_ 70 MHz
pump mode Kerr shift _n_ p _χ_ _c_ _/_ 2 _π −_ 450 MHz
dissipated power _P_ heating 100 pW (14)
in mode _c_ 37 pW (14)
in pump line 63 pW (14)
energy per qubit _E_ qbit 0 _._ 8 aJ (16)
conversion efficiency _T_ 0 _._ 843 (17)
shot noise dephasing _δ_ Tr ˆ _ρ_ [2] 0 _._ 0020 (C2)
shot noise heating _δ_ Tr ˆ _ρ_ [2] 0 _._ 0051 (D4)


TABLE I. Summary of the relevant device parameters at the
example operating point (red dot in Figure 3).


equivalently as measurement-induced dephasing due to
the pump getting entangled with the converter modes
_a_ and _b_ . A perturbation theory analysis of this process is carried out in appendix C. The calculated loss
of the photon state purity as a function of the microwave
and mm-wave linewidth is plotted in Fig. 3(b). Type
(2) processes are due to terms like ˆ _a_ _[†]_ [ˆ] _b_ _[†]_ that are energy
non-conserving by _ω_ _µ_ w but can lead to spontaneous emission of correlated photons when _κ_ mm becomes comparable to _ω_ _µ_ w leading to a slight violation of RWA. This
type of noise is analogous to the quantum limits found in
three-wave mixing nonlinear converters and the quantum
back-action limit to sideband cooling [36–39]. The calculated loss of purity for the type (2) process is plotted
in Fig. 3(c).


Taking into account these additional constraints, we
choose a typical operating point of a converter that
compromises between the effects of the two main decoherence channels shown in Figs. 3(b,c). At this point
which is indicated in the plots by the red dot, we have
_κ_ _µ_ w _/_ 2 _π_ = 10 MHz and _κ_ mm _/_ 2 _π_ = 2 GHz. The conversion efficiency approaches 85 % with sub-attojoule dissipated energy per converted qubit. This is more than nine
orders of magnitude less energy dissipation than current
microwave-optical converters. These values are summarized in Table I outlining the parameters of the example
operating point.



(a) 10 [10]


10 [9]



-17.0


-17.5


-18.0


-18.5


-19.0


-19.5


-1.0


-2.0


-3.0


-4.0


-5.0


-1.0


-2.0


-3.0


-4.0


-5.0




|9|Col2|Col3|Col4|
|---|---|---|---|
|9<br>|m|_T_=0.95<br>m= w||
|9<br>|m|_T_=0.95<br>m= w||
|9<br>|_T_=0.8|_T_=0.8||
|8|ext=int|_T_=0.5<br>_Q_<br>ext>int|w=1|



(b)


(c)



10 [8]


10 [10]


10 [9]


10 [8]

|9|Col2|Col3|Col4|
|---|---|---|---|
|9<br>||||
|9<br>||||
|9<br>||||
|9<br>||||
|||||
|||||



10 [10]


10 [9]



10 [8]

|9|Col2|Col3|Col4|
|---|---|---|---|
|9<br>||||
|9<br>||||
|9<br>||||
|9<br>||||
|9<br>||||
|9<br>||||
|9<br>||||
|9<br>||||
|8||||
|8||||
|8||||


10 [5] 10 [6] 10 [7] 10 [8] 10 [9] 10 [10]

� �w /2� [Hz]



FIG. 3. (a) Plot of the dissipated energy per qubit _E_ qbit as a
function of the linewidths of modes _a_ and _b_, optimized with
respect to the linewidth of mode _c_, as given by Eq. (16). The
dashed red lines represent different values of the converter efficiency limited by the ratio between the external coupling of
the modes and their internal losses. Close to the dashed black
line, corresponding to unity quality factor of the microwave
mode, the discrete mode model of the system becomes invalid. The solid black line indicates a value of the mm-wave
linewidth equal to the microwave frequency, implying breakdown of the rotating wave approximation. The solid blue line
shows the boundary between the two regimes in Eq. (16).
Below the line, the nonlinearity of mode _c_ is low enough to
let us set _κ_ ext = _κ_ int while above the line, Eq. (15) forces
_κ_ ext _> κ_ int . (b,c) Loss of photon state purity due to (b) dephasing and (c) heating by the pump shot noise. Evaluated
using Eq. (C2) and Eq. (D4), respectively, with the linewidth
of mode _c_ chosen to maximize _E_ qbit, as in (a). The red dot
indicates the operating point chosen in our example as a compromise between the dephasing and heating effects.


**VII.** **LOSSES AND ADDED NOISE IN THE**

**QUANTUM LINK**


A lossy link with a transmittance _t_ at a temperature
_T_ can be modeled as a beam-splitter with the same
transmittance whose second input port is connected to
a thermal bath. It therefore adds _N_ = (1 _−_ _t_ ~~)~~ ~~_n_~~ thermal
photons to each mode of the transmitted signal, where
~~_n_~~ = 1 _/_ (exp(ℏ _ω/k_ _B_ _T_ ) _−_ 1) is the Bose-Einstein thermal
photon occupation per mode at the signal’s frequency _ω_ .
The number of noise photons added by the link is an im

portant figure of merit since quantum information can
be only transmitted without significant coherence loss if
_N ≪_ 1. The transmittance _t_ itself is a less critical quantity because even with low _t_, quantum information can
be sent coherently using heralding techniques at the cost
of effectively reduced transmission rate.
The transmittance of the link varies exponentially with
its length _l_ as _t_ = exp( _−αl_ ), where _α_ is the attenuation
constant. For a given photon frequency _ω_, link temperature _T_ and attenuation constant _α_, we can calculate the
length of the link at which the number of added noise
photons (1 _−_ _t_ ~~)~~ ~~_n_~~ reaches a given threshold. The calculated lengths for microwave, mm-wave and optical links
at a few selected temperatures are shown in Table II.
At dilution cryostat temperatures, all three links can
be cooled very close to their quantum ground state and
the length of the link is therefore not limited by added
thermal noise. At 4 K, a temperature which can be
reached with significantly less resources, the microwave
link becomes unusable because a length of mere 40 cm introduces 0 _._ 1 thermal photon. On the other hand, a mmwave link at 300 GHz remains useful – the added noise
is below 0 _._ 01 photon for distances up to about 20 m and
never exceeds 0 _._ 1 photon since the thermal occupation
per mode at this temperature and frequency is only 0 _._ 03.
At 70 K, the distance reachable with less than 0 _._ 1 added
noise photon in a 300 GHz link drops to 70 cm. An optical link does not suffer from added thermal noise at all
because the equilibrium thermal occupation per mode is
extremely low all the way up to room temperature.
This comparison shows that the mm-wave link presents
an appealing alternative to direct microwave links operable at liquid helium temperatures. The significant loss in
the link means that the expected energy cost per successfully transmitted qubit is scaled up from the value given
by Eq. (16) by the inverse of the link transmittance _t_ .
However, since the conversion energy cost is much lower
than for electro-optic converters, the theoretical energylimited transmission rate of a mm-wave link at 4 K still
exceeds that of an optical link for distances up to several
hundred meters.


**VIII.** **FOOTPRINT OF THE QUANTUM LINK**


Another aspect in which mm-wave quantum links can
be advantageous when compared with direct microwave
connections is the size of the waveguide. While WR90 microwave waveguides operating around 10 gigahertz
are relatively large with a cross section of approximately
1 cm _×_ 2 cm, the dimensions of dielectric waveguides at
mm-wave frequencies [44] can be smaller by a factor of
more than 10 determined by the frequency ratio and the
dielectric constant of the used material. This means that
the number of quantum channels which can be established in a given cross-section is more than hundred times
higher in the mm-wave domain. By the same token, a
given number of channels requires a smaller space and



9

|Col1|Col2|20 mK|4 K|70 K|300 K|
|---|---|---|---|---|---|
|7 GHz<br>(microwaves)|~~_n_~~<br>_ α_ [dB_/_m]<br>_l_0_._01 [m]<br>_l_0_._1 [m]|5_ ×_ 10_−_8 <br>0.01<br>_∞_<br>_∞_|11<br>0.1<br>0.04<br>0.4|210<br>_>∼_0_._1<br>_<∼_0_._002<br>_<∼_0_._02|890<br>_>∼_0_._2<br>_ <∼_0_._0002<br>_<∼_0_._002|
|300 GHz<br>(mm waves)|~~_n_~~<br>_α_ [dB_/_m]<br>_l_0_._01 [m]<br>_l_0_._1 [m]|_≈_0<br>0.08<br>_∞_<br>_∞_|0.03<br>0.08<br>22<br>_∞_|4.4<br>0.15<br>0.07<br>0.7|20<br>3.8<br>0.0006<br>0.006|
|200 THz<br>(optics)|~~_n_~~<br>_α_ [dB_/_m]<br>_l_0_._01 [m]<br>_l_0_._1 [m]|_≈_0<br>0_._0005<br>_∞_<br>_∞_|_≈_0<br>0_._0005<br>_∞_<br>_∞_|_≈_0<br> 0_._0005<br>_∞_<br>_∞_|_≈_0<br>0_._0005<br>_∞_<br>_∞_|



TABLE II. Thermal photon occupations ~~_n_~~ ~~,~~ expected link
losses per meter _α_ and link lengths _l_ 0 _._ 01, _l_ 0 _._ 1 for which the
number of added thermal photons reaches 0.01 and 0.1, respectively, at microwave, mm-wave and optical frequencies at
a range of selected temperatures. The _≈_ 0 thermal occupation entries stand for values lower than 10 _[−]_ [10] . The microwave
waveguide losses are taken from [4], the mm wave losses estimated assuming a PTFE waveguide with a loss tangent of
10 _[−]_ [4] at room temperature [40], 2 _×_ 10 _[−]_ [6] below 20 K and
4 _×_ 10 _[−]_ [6] at 70 K [41]. The latter source only provides loss
tangent values up to 20 GHz at cryogenic temperatures. We
assume these to be good estimates for losses up to 300 GHz
since other sources [42, 43] do not show a significant variation
of the PTFE loss tangent over this frequency range at room
temperature.


thermal mass which makes cooling the link to cryogenic
temperatures easier.


**IX.** **CONCLUSIONS**


We have theoretically analyzed the potential of quantum interconnects at mm-wave frequencies in the range
of several hundred gigahertz. In contrast with direct microwave connections, mm-wave quantum links using dielectric waveguides could be operated at or even above
liquid helium temperature. We have studied one particular strategy for conversion from microwave to mm-wave
frequencies using four-wave mixing by a kinetic inductance nonlinearity. We derived a general upper bound for
couplings between modes achievable in electrical circuits
with weakly nonlinear elements and found that if the coupling in our proposed converter is optimized with respect
to this bound, the conversion process is expected to require less than one attojoule per converted qubit. This
is about eight orders of magnitude lower than conversion
to optical photons and therefore much more suitable for
operation in dilution cryostats.


**ACKNOWLEDGMENTS**


The authors would like to thank Amin Arbabian, Nemat Dolatsha, Michel Devoret, for insightful conversations. M.P. is supported by the Swiss National Science
Foundation. A.-H.S.N. is supported by Stanford University, a SystemX seed grant on quantum technologies as
well as the Terman and Hellman fellowships.


**Appendix A: Ideal operation of the converter**


Here we derive the unitary evolution of the two converter modes _a_ and _b_ and their associated input/output
fields within the single-photon subspace. We neglect all
coupling to the pump mode _c_ except for the effective exchange term ˆ _a_ _[†]_ [ˆ] _b_ + ˆ _a_ [ˆ] _b_ _[†]_ induced by its displacement. The
Hamiltonian we consider is


_H_ ˆ = _g_ (ˆ _a_ _[†]_ ˆ _b_ + ˆ _b_ _[†]_ _a_ ˆ)

+ _[√]_ ~~_κ_~~ _a_ ~~(~~ _a_ ˆ _[†]_ _a_ ˆ _f_ ( _t_ ) + ˆ _aa_ ˆ _[†]_ _f_ [(] _[t]_ [)) +] _[ √]_ ~~_[κ]_~~ _[b]_ ~~[(]~~ [ˆ] _[b]_ _[†]_ [ˆ] _[b]_ _[f]_ [(] _[t]_ [) + ˆ] _[b]_ [ˆ] _[b]_ _[†]_ _f_ [(] _[t]_ [))]


The energy terms ˆ _a_ _[†]_ _a_ ˆ and [ˆ] _b_ _[†]_ [ˆ] _b_ are absent since we assume
the modes are resonant in the rotating frame of the pump.
The operators ˆ _a_ _f_ ( _t_ ) and [ˆ] _b_ _f_ ( _t_ ) represent the continuum
of field modes coupled to ˆ _a_ and [ˆ] _b_, respectively.
In the single-photon subspace, we can write the state
of the system in general as


ˆ ˆ
_|_ Ψ _⟩_ = _u_ _a_ _a_ _[†]_ + _u_ _b_ [ˆ] _b_ _[†]_ + _α_ _τ_ _a_ _[†]_ _f_ [(] _[τ]_ [) +] _[ β]_ _[τ]_ [ˆ] _[b]_ _[†]_ _f_ [(] _[τ]_ [) d] _[τ]_ _|_ 0 _⟩,_
� � �


where _α_ _τ_ and _β_ _τ_ are functions describing the shape of
the photon wave packet in the input/output fields. The
Schr¨odinger equation for _|_ Ψ _⟩_ then reads


d
(A1)
d _t_ _[u]_ _[a]_ [ =] _[ −]_ [i] _[gu]_ _[b]_ _[ −]_ [i] _[√]_ ~~_[κ]_~~ _[a]_ ~~_[α]_~~ _[t]_


d
(A2)
d _t_ _[u]_ _[b]_ [ =] _[ −]_ [i] _[gu]_ _[a]_ _[ −]_ [i] _[√]_ ~~_[κ]_~~ _[b]_ ~~_[β]_~~ _[t]_


d
(A3)
d _t_ _[α]_ _[τ]_ [ =] _[ −]_ [i] _[√]_ ~~_[κ]_~~ _[a]_ ~~_[c]_~~ _[a]_ _[δ]_ [(] _[t][ −]_ _[τ]_ [)]


d
(A4)
d _t_ _[β]_ _[τ]_ [ =] _[ −]_ [i] _[√]_ ~~_[κ]_~~ _[a]_ ~~_[c]_~~ _[b]_ _[δ]_ [(] _[t][ −]_ _[τ]_ [)] _[.]_


We define the input and output wave packets as


_α_ in ( _τ_ ) = lim
_t→−∞_ _[α]_ _[τ]_


_α_ out ( _τ_ ) = lim
_t→_ + _∞_ _[α]_ _[τ]_


_β_ in ( _τ_ ) = lim
_t→−∞_ _[β]_ _[τ]_


_β_ out ( _τ_ ) = lim
_t→_ + _∞_ _[β]_ _[τ]_ _[.]_


Integration of equations (A3) and (A4) yields the inputoutput relations


_α_ out ( _τ_ ) = _α_ in ( _τ_ ) _−_ i _[√]_ ~~_κ_~~ _a_ ~~_c_~~ _a_ ( _τ_ )
_β_ out ( _τ_ ) = _β_ in ( _τ_ ) _−_ i _[√]_ ~~_κ_~~ _b_ ~~_c_~~ _b_ ( _τ_ ) _,_



10


as well as _α_ _t_ ( _t_ ) = _α_ in ( _t_ ) _−_ i _[√]_ ~~_κ_~~ _a_ ~~_c_~~ _a_ ( _t_ ) _/_ 2 and analogously
for _β_ _t_ ( _t_ ). Substituting these relations into evolution
equations (A1) and (A2) allows us to write a closed set of
equations for only _u_ _a_ and _u_ _b_ in terms of the input wave
packet functions:


d

(A5)

d _t_ _[u]_ _[a]_ [ =] _[ −]_ [i] _[gu]_ _[b]_ _[ −]_ 2 [1] _[κ]_ _[a]_ _[u]_ _[a]_ _[ −]_ [i] _[√]_ ~~_[κ]_~~ _[a]_ ~~_[α]_~~ [in]


d

(A6)

d _t_ _[u]_ _[b]_ [ =] _[ −]_ [i] _[gu]_ _[a]_ _[ −]_ 2 [1] _[κ]_ _[b]_ _[u]_ _[b]_ _[ −]_ [i] _[√]_ ~~_[κ]_~~ _[b]_ ~~_[β]_~~ [in]


We will solve these equations in frequency space under
the assumption of _C_ = 4 _g_ [2] _/κ_ _a_ _κ_ _b_ = 1. This results in



(A11)


_≈_ 2 _κ_ _a_ if _κ_ _a_ _≪_ _κ_ _b_

_≈_ 2 _κ_ _b_ if _κ_ _b_ _≪_ _κ_ _a_


**Appendix B: The full RWA Hamiltonian**


For reference, we show the full form of the _φ_ [ˆ] [4] term
in the Hamiltonian after performing the rotating wave
approximation.




_[κ]_ _[b]_ (A7)

4



_u_ _a_ ( _ω_ ) = _[√]_ ~~_κ_~~ _a_


_u_ _b_ ( _ω_ ) = _[√]_ ~~_κ_~~ _b_



� _ω_ + [i] _[κ]_ 2 _[b]_



_ω_ + _[κ]_ 2 _[b]_ � _α_ in ( _ω_ ) + 2 _[κ]_ _[b]_ _[β]_ [in] [(] _[ω]_ [)]

~~�~~ _ω_ + [i] _[κ]_ 2 _[a]_ ~~��~~ _ω_ + [i] _[κ]_ 2 _[b]_ ~~�~~ _−_ _[κ]_ _[a]_ 4 _[κ]_ _[b]_

_ω_ + [i] _[κ]_ 2 _[a]_ � _β_ in ( _ω_ ) + [1] 2 _[κ]_ _[a]_ _[α]_ [in] [(] _[ω]_ [)]

~~�~~ _ω_ + [i] _[κ]_ 2 _[a]_ ~~��~~ _ω_ + [i] _[κ]_ 2 _[b]_ ~~�~~ _−_ _[κ]_ _[a]_ 4 _[κ]_ _[b]_




_[κ]_ 2 _[b]_ � _α_ in ( _ω_ ) + [1] 2




_[a]_

2 ~~��~~ _ω_ + [i] _[κ]_ 2 _[b]_




_[b]_ _−_ _[κ]_ _[a]_ _[κ]_ _[b]_

2 ~~�~~ 4




_[a]_

2 ~~��~~ _ω_ + [i] _[κ]_ 2 _[b]_




_[b]_ _−_ _[κ]_ _[a]_ _[κ]_ _[b]_

2 ~~�~~ 4



� _ω_ + [i] _[κ]_ 2 _[a]_




_[a]_

2 � _β_ in ( _ω_ ) + [1] 2




_[κ]_ _[b]_ (A8)

4



_ω_ _ω −_ [i][(] _[κ]_ _[a]_ _[−][κ]_ _[b]_ [)]

2

�
_α_ out ( _ω_ ) =




_[−][κ]_ _[b]_ [)]

2 _α_ in ( _ω_ ) _−_ [i] _[κ]_ _[a]_ 2 _[κ]_ _[b]_
�




_[κ]_ _[b]_ _−_ _[κ]_ _[a]_ _[κ]_ _[b]_

2 ~~�~~ 4




_[κ]_ _[a]_ _[−][κ]_ _[b]_ _[κ]_ _[a]_ _[κ]_ _[b]_

2 _α_ in ( _ω_ ) _−_ 2 _β_ in ( _ω_ )

~~�~~ _ω_ + [i] _[κ]_ 2 _[a]_ ~~��~~ _ω_ + [i] _[κ]_ 2 _[b]_ ~~�~~ _−_ _[κ]_ _[a]_ 4 _[κ]_ _[b]_

[i][(] _[κ]_ _[b]_ _[−]_ 2 _[κ]_ _[a]_ [)] _β_ in ( _ω_ ) _−_ [i] _[κ]_ _[a]_ 2 _[κ]_ _[b]_ _α_ in ( _ω_ )

�

~~�~~ _ω_ + [i] _[κ]_ 2 _[a]_ ~~��~~ _ω_ + [i] _[κ]_ 2 _[b]_ ~~�~~ _−_ _[κ]_ _[a]_ 4 _[κ]_ _[b]_




_[a]_

2 ~~��~~ _ω_ + [i] _[κ]_ 2 _[b]_




_[κ]_ _[b]_ (A9)

4



_ω_ _ω −_ [i][(] _[κ]_ _[b]_ _[−][κ]_ _[a]_ [)]

2

�
_β_ out ( _ω_ ) =




_[−][κ]_ _[a]_ [)]

2 _β_ in ( _ω_ ) _−_ [i] _[κ]_ _[a]_ 2 _[κ]_ _[b]_
�




_[κ]_ _[b]_ _−_ _[κ]_ _[a]_ _[κ]_ _[b]_

2 ~~�~~ 4




_[κ]_ _[b]_ _._

4




_[a]_

2 ~~��~~ _ω_ + [i] _[κ]_ 2 _[b]_



(A10)


For signals on resonance ( _ω_ = 0) with a small bandwidth this results in principle in perfect conversion with
_α_ out = i _β_ in and _β_ out = i _α_ in .


The full-width-half maximum bandwidth ∆of the converter defined by _|∂α_ out _/∂α_ in _|_ [2] _ω_ = _±_ ∆ _/_ 2 [= 1] _[/]_ [2 is given by]



2

�





4
~~�~~ _−_ � _κ_ _a_ _−_ 2 _κ_ _b_



∆ [2] = 2









~~�~~



_κ_ _a_ _−_ _κ_ _b_
_κ_ [2] _a_ _κ_ [2] _b_ [+] ~~�~~ 2



2


ˆ 1
_H_ = ˆ _H_ 0 _−_ : 6 _φ_ [4] _a_ _[a]_ [ˆ] _[†]_ _[a]_ [ˆ] _[†]_ _[a]_ [ˆ] _[a]_ [ˆ][ + 6] _[φ]_ [4] _b_ [ˆ] _[b]_ _[†]_ [ˆ] _[b]_ _[†]_ [ˆ] _[b]_ [ˆ] _[b]_ [ + 6] _[φ]_ [4] _c_ _[c]_ [ˆ] _[†]_ _[c]_ [ˆ] _[†]_ _[c]_ [ˆ] _[c]_ [ˆ]
4 _L_ [3] _I_ _∗_ [2] �

+ 24 _φ_ [2] _a_ _[φ]_ [2] _b_ _[a]_ [ˆ] _[†]_ _[a]_ [ˆ][ˆ] _[b]_ _[†]_ [ˆ] _[b]_ [ + 24] _[φ]_ [2] _a_ _[φ]_ [2] _c_ _[a]_ [ˆ] _[†]_ _[a]_ [ˆ] _[c]_ [ˆ] _[†]_ _[c]_ [ˆ][ + 24] _[φ]_ [2] _b_ _[φ]_ [2] _c_ [ˆ] _[b]_ _[†]_ [ˆ] _[b][c]_ [ˆ] _[†]_ _[c]_ [ˆ]


+12 _φ_ _a_ _φ_ _b_ _φ_ [2] _c_ [(ˆ] _[a]_ [ˆ] _[b]_ _[†]_ _[c]_ [ˆ] _[c]_ [ˆ][ + ˆ] _[a]_ _[†]_ [ˆ] _[b][c]_ [ˆ] _[†]_ _[c]_ [ˆ] _[†]_ [)] :
�



1
= _H_ [ˆ] 0 _−_
4 _L_ [3] _I_ _∗_ [2]



6 _φ_ [4] _a_ _[a]_ [ˆ] _[†]_ _[a]_ [ˆ] _[†]_ _[a]_ [ˆ] _[a]_ [ˆ][ + 6] _[φ]_ [4] _b_ [ˆ] _[b]_ _[†]_ [ˆ] _[b]_ _[†]_ [ˆ] _[b]_ [ˆ] _[b]_ [ + 6] _[φ]_ [4] _c_ _[c]_ [ˆ] _[†]_ _[c]_ [ˆ] _[†]_ _[c]_ [ˆ] _[c]_ [ˆ]
�



+ 24 _φ_ [2] _a_ _[φ]_ [2] _b_ _[a]_ [ˆ] _[†]_ _[a]_ [ˆ][ˆ] _[b]_ _[†]_ [ˆ] _[b]_ [ + 24] _[φ]_ [2] _a_ _[φ]_ [2] _c_ _[a]_ [ˆ] _[†]_ _[a]_ [ˆ] _[c]_ [ˆ] _[†]_ _[c]_ [ˆ][ + 24] _[φ]_ [2] _b_ _[φ]_ [2] _c_ [ˆ] _[b]_ _[†]_ [ˆ] _[b][c]_ [ˆ] _[†]_ _[c]_ [ˆ]

+ 12 _φ_ _a_ _φ_ _b_ _φ_ [2] _c_ [(ˆ] _[a]_ [ˆ] _[b]_ _[†]_ _[c]_ [ˆ] _[c]_ [ˆ][ + ˆ] _[a]_ _[†]_ [ˆ] _[b][c]_ [ˆ] _[†]_ _[c]_ [ˆ] _[†]_ [)]

+ 12( _φ_ [2] _a_ [+] _[ φ]_ [2] _b_ [+] _[ φ]_ [2] _c_ [)(] _[φ]_ [2] _a_ _[a]_ [ˆ] _[†]_ _[a]_ [ˆ][ +] _[ φ]_ [2] _b_ [ˆ] _[b]_ _[†]_ [ˆ] _[b]_ [ +] _[ φ]_ [2] _c_ _[c]_ [ˆ] _[†]_ _[c]_ [ˆ][)]

+ 3( _φ_ [2] _a_ [+] _[ φ]_ [2] _b_ [+] _[ φ]_ [2] _c_ [)] [2] [�] _._


Here : [ _. . ._ ] : denotes symmetric ordering of the ladder
operators. Transforming all the terms into normal order results in the second expression. Terms quadratic in
the ladder operators can be absorbed into _H_ [ˆ] 0 and the
remaining higher order terms written in an abbreviated
form as



_H_ ˆ = ˆ _H_ 0 + [1]

2



� _χ_ _A_ _A_ [ˆ] _[†]_ [ ˆ] _A_ _[†]_ [ ˆ] _AA_ [ˆ] + �

_A∈{a,b,c}_ _A<B∈{_



�



+ � _χ_ _AB_ _A_ [ˆ] _[†]_ [ ˆ] _AB_ [ˆ] _[†]_ [ ˆ] _B_

_A<B∈{a,b,c}_



+ _g_ 0 (ˆ _a_ [ˆ] _b_ _[†]_ _c_ ˆ _c_ ˆ + ˆ _a_ _[†]_ [ˆ] _bc_ ˆ _[†]_ _c_ ˆ _[†]_ ), where


_A_
_χ_ _A_ = _−_ [3] _[φ]_ [4] _,_
_L_ [3] _I_ _∗_ [2]

_A_ _[φ]_ [2] _B_
_χ_ _AB_ = _−_ [6] _[φ]_ [2] _,_
_L_ [3] _I_ _∗_ [2]


_c_
_g_ 0 = _−_ [3] _[φ]_ _[a]_ _[φ]_ _[b]_ _[φ]_ [2] _._
_L_ [3] _I_ _∗_ [2]


After replacing ˆ _c_ by ˆ _c_ + _[√]_ ~~_n_~~ p with _n_ p chosen such that
terms linear in ˆ _c_ and ˆ _c_ _[†]_ exactly cancel the terms in _H_ [ˆ] 0
due to the coherent pump, and after absorbing terms
proportional to ˆ _a_ _[†]_ _a_ ˆ, [ˆ] _b_ _[†]_ [ˆ] _b_ and ˆ _c_ _[†]_ _c_ ˆ into _H_ [ˆ] 0, we get



_H_ ˆ = ˆ _H_ 0 + [1]




[1] [1]

2 _[χ]_ _[a]_ _[a]_ [ˆ] _[†]_ _[a]_ [ˆ] _[†]_ _[a]_ [ˆ] _[a]_ [ˆ][ +] 2



2 _[χ]_ _[b]_ [ˆ] _[b]_ _[†]_ [ˆ] _[b]_ _[†]_ [ˆ] _[b]_ [ˆ] _[b]_ [ +] _[ χ]_ _[ab]_ _[a]_ [ˆ] _[†]_ _[a]_ [ˆ][ˆ] _[b]_ _[†]_ [ˆ] _[b]_



+ _n_ p _g_ 0 (ˆ _a_ [ˆ] _b_ _[†]_ + ˆ _a_ _[†]_ [ˆ] _b_ ) + _n_ p _χ_ _c_ (ˆ _c_ _[†]_ _c_ ˆ _[†]_ + ˆ _cc_ ˆ)

+ _[√]_ ~~_n_~~ p [( _χ_ _ac_ _a_ ˆ _[†]_ _a_ ˆ + _χ_ _bc_ [ˆ] _b_ _[†]_ [ˆ] _b_ + _ga_ ˆ _[†]_ [ˆ] _b_ )ˆ _c_ _[†]_ + H _._ c _._ ]


ˆ ˆ
+ 2 _[√]_ ~~_n_~~ p _χ_ _c_ (ˆ _c_ _[†]_ _c_ _[†]_ _c_ + H _._ c _._ )

+ [1]

2 _[χ]_ _[c]_ _[c]_ [ˆ] _[†]_ _[c]_ [ˆ] _[†]_ _[c]_ [ˆ] _[c]_ [ˆ]

+ _χ_ _ac_ _a_ ˆ _[†]_ _a_ ˆ _c_ ˆ _[†]_ _c_ ˆ + _χ_ _bc_ [ˆ] _b_ _[†]_ [ˆ] _bc_ ˆ _[†]_ _c._ ˆ


If _n_ p _χ_ _c_ _≪_ _κ_ p, mode _c_ can be approximated as a linear
system in its (displaced) ground state and the squeezing
terms ˆ _c_ _[†]_ _c_ ˆ _[†]_ + ˆ _cc_ ˆ as well as ˆ _c_ _[†]_ _c_ ˆ _[†]_ _c_ ˆ + ˆ _c_ _[†]_ _c_ ˆ _c_ ˆ and ˆ _c_ _[†]_ _c_ ˆ _[†]_ _c_ ˆ _c_ ˆ may be
neglected. From the terms which couple _a_ and _b_ to _c_, we
only keep the ones of highest order in _n_ p . Moreover, we
will assume that at most a single photon exists in modes
_a_ and _b_ at any time. This also allows us to neglect the
Kerr terms ˆ _a_ _[†]_ _a_ ˆ _[†]_ _a_ ˆ _a_ ˆ, [ˆ] _b_ _[†]_ [ˆ] _b_ _[†]_ [ˆ] _b_ [ˆ] _b_ and ˆ _a_ _[†]_ _a_ ˆ [ˆ] _b_ _[†]_ [ˆ] _b_ . We are then left



11


with


_H_ ˆ = ˆ _H_ 0 + _n_ p _g_ 0 (ˆ _a_ ˆ _b_ _[†]_ + ˆ _a_ _[†]_ ˆ _b_ ) (B1)


ˆ ˆ ˆ
+ _[√]_ ~~_n_~~ p [( _χ_ _ac_ _a_ _[†]_ _a_ + _χ_ _bc_ [ˆ] _b_ _[†]_ [ˆ] _b_ + _g_ 0 _a_ _[†]_ [ˆ] _b_ )ˆ _c_ _[†]_ + H _._ c _._ ] _._


The terms on the first line describe the ideal operation
of the converter while the second line represents in principle unwanted coupling between the converter modes _a_
and _b_ and quantum fluctuations of the pump mode _c_ .


**Appendix C: Derivation of converter dephasing due**
**to pump shot noise**


To estimate how the shot noise of the pump tone affects the performance of the converter, we need to take
into account some of the terms from the _φ_ [ˆ] [4] nonlinearity
which we have neglected when analyzing the ideal operation of the device. The largest among them is the coupling term proportional to _[√]_ ~~_n_~~ p shown on the second line
of Eq. (B1). This term describes back-action of the converted photons on the pump field. This results in some
degree of entanglement between the two and therefore
dephasing of the converter’s reduced density matrix.
To describe this effect, we first note that the characteristic relaxation timescale of mode _c_, determined by
its linewidth _κ_ p, will typically be much faster than the
evolution of modes _a_ and _b_ . This means that we can approximate mode _c_ as a Markovian bath and write an effective master equation for _a_ and _b_ and their input/output
modes. We will neglect the weak nonlinearity of mode
_c_ and approximate its steady state by the vacuum in
the displaced reference frame. We will further assume
that the dynamics of modes _a_ and _b_ can be neglected on
time-scales over which the correlation functions of _c_ relax to their steady state values. We can then perform the
standard master equation derivation with a system-bath
coupling given by _K_ [ˆ] _c_ ˆ _[†]_ + _K_ [ˆ] _[†]_ _c_ ˆ, where


ˆ ˆ ˆ ˆ ˆ ˆ ˆ
_K_ = _[√]_ ~~_n_~~ p ( _χ_ _ac_ _a_ _[†]_ _a_ + _χ_ _bc_ _b_ _[†]_ _b_ + _g_ 0 _a_ _[†]_ _b_ ) _._


This results in

d
d _t_ _[ρ]_ [ˆ] _[ab]_ [ =] _[ −]_ [i[] _[H]_ [0] [ +] _[ g]_ [(ˆ] _[a]_ [ˆ] _[b]_ _[†]_ [ + ˆ] _[a]_ _[†]_ [ˆ] _[b]_ [)] _[,]_ [ ˆ] _[ρ]_ _[ab]_ []]


1 1
_−_ _K_ [ˆ] _[†]_ [ ˆ] _K_ ˆ _ρ_ _ab_ _κ_ p _/_ 2 + i _δ_ _[−]_ _[ρ]_ [ˆ] _[ab]_ [ ˆ] _[K]_ _[†]_ [ ˆ] _[K]_ _κ_ p _/_ 2 _−_ i _δ_



1 1
+ _K_ [ˆ] ˆ _ρ_ _ab_ _K_ [ˆ] _[†]_ � _κ_ p _/_ 2 + i _δ_ [+] _κ_ p _/_ 2 _−_ i _δ_


= _−_ i[ _H_ [ˆ] 0 + _g_ (ˆ _a_ [ˆ] _b_ _[†]_ + ˆ _a_ _[†]_ [ˆ] _b_ ) + ∆ _H,_ [ˆ] ˆ _ρ_ _ab_ ]
+ _D_ _q_ ˆ _K_ [[ˆ] _[ρ]_ _[ab]_ [], where]


~~_κ_~~ p
_q_ =
~~�~~ _δ_ [2] + _κ_ [2] p _/_ 4 _[,]_


_δ_ ˆ ˆ
∆ _H_ [ˆ] = _−_ _K_ _[†]_ _K._
_δ_ [2] + _κ_ [2] p _/_ 4



�


Here _δ_ is the detuning of mode _c_ in the pump reference
frame.
Instead of solving this master equation for the full density matrix ˆ _ρ_ _ab_, we will consider the purity Tr ˆ _ρ_ [2] _ab_ [as a]
useful figure of merit quantifying the decoherence of the
converted photons. It evolves according to


d _ab_ [=2Tr dˆ] _[ρ]_ _[ab]_
d _t_ [Tr ˆ] _[ρ]_ [2] d _t_ _[ρ]_ [ˆ] _[ab]_

=2 _q_ [2] Tr( _K_ [ˆ] ˆ _ρ_ _ab_ _K_ [ˆ] _[†]_ _ρ_ ˆ _ab_ _−_ _K_ [ˆ] _[†]_ [ ˆ] _K_ ˆ _ρ_ _ab_ _ρ_ ˆ _ab_ ) _._


We will calculate the purity to lowest order in _K_ [ˆ] by
integrating this equation and approximating ˆ _ρ_ _ab_ on its
right-hand side by the pure state _|_ Ψ _⟩_ unitarily evolving
under the Hamiltonian _H_ [ˆ] 0 + _g_ (ˆ _a_ [ˆ] _b_ _[†]_ +ˆ _a_ _[†]_ [ˆ] _b_ ). The final state
purity at _t →_ + _∞_ is then


+ _∞_
Tr ˆ _ρ_ [2] _ab_ [= 1] _[ −]_ [2] _[q]_ [2] _⟨K_ [ˆ] _[†]_ [ ˆ] _K⟩−⟨K_ [ˆ] _[†]_ _⟩⟨K_ [ˆ] _⟩_ d _t._ (C1)
� _−∞_


As derived in appendix A, the state of the system has
the form


ˆ
_|_ Ψ _⟩_ = _u_ _a_ _a_ _[†]_ + _u_ _b_ [ˆ] _b_ _[†]_ + _. . ._ _|_ 0 _⟩,_
� �


where the omitted terms contain photons in the input/output fields which do not contribute to the expectation values of _K_ [ˆ] and _K_ [ˆ] _[†]_ _K_ . The evolution of the coefficients _u_ _a_ and _u_ _b_ is given in frequency space by equations (A7) and (A8). We will assume that the converted
photon has a very narrow bandwidth. Under this assumption, the frequency dependence of the converter’s
response can be neglected and we have


_u_ _a_ ( _t_ ) = _−_ ( _β_ in ( _t_ ) + i _α_ in ( _t_ )) _/_ _[√]_ ~~_κ_~~ _a_
_u_ _b_ ( _t_ ) = _−_ ( _α_ in ( _t_ ) + i _β_ in ( _t_ )) _/_ _[√]_ ~~_κ_~~ _b_ ~~_._~~


Note that this means that each of the expectation values in the expression for the purity is a quadratic function of the the input wave packet functions. Due to
the normalization condition � _|α_ in _|_ [2] d _t_ + � _|β_ in _|_ [2] d _t_ = 1,
the two functions scale as 1 _/√T_ with the characteris
tic time scale _T_ of the wave packets. This implies that
_⟨K_ [ˆ] _[†]_ [ ˆ] _K⟩∼_ 1 _/T_ and _⟨K_ [ˆ] _[†]_ _⟩⟨K_ [ˆ] _⟩∼_ 1 _/T_ [2], so we can neglect
the term _⟨K_ [ˆ] _[†]_ _⟩⟨K_ [ˆ] _⟩_ in the limit of narrow-band wave packets.
By substituting


_⟨K_ [ˆ] _[†]_ [ ˆ] _K⟩_ = _n_ p _χ_ [2] _ac_ _[|][u]_ _[a]_ _[|]_ [2] [ +] _[ n]_ [p] [(] _[χ]_ [2] _bc_ [+] _[ g]_ 0 [2] [)] _[|][u]_ _[b]_ _[|]_ [2]

+ _n_ p _g_ 0 _χ_ _ac_ ( _u_ _[∗]_ _a_ _[u]_ _[b]_ [+] _[ u]_ _[∗]_ _b_ _[u]_ _[a]_ [)]


into Eq. (C1), we get



12


side but not both at the same time. The terms in
this expression can be understood intuitively as follows.
The decoherence is due to the pump field carrying away
information about the state of the converter modes _a_
and _b_ . A leaky resonator coupled to a quantum system causes a measurement-induced dephasing at a rate
given by _κ_ p _|δc|_ [2] _/_ 2, where _δc_ is the difference in the displacements of the pointer states caused by a change in
the quantum system’s state. In our case, addition of
a photon into mode _a_ results in a frequency shift _χ_ _ac_
of mode _c_ which leads to a displacement shift of _|δc|_ =



with _n_ heating = 2 [1]



_χ_ _ac_ _[√]_ ~~_n_~~ p _/_
�



_δ_ [2] + _κ_ [2] p _/_ 4. The converted photon spends on



_._ (C2)
�



average a time on the order of 1 _/κ_ _a_ in mode _a_, accumulating a dephasing proportional to _n_ p _κ_ p _χ_ [2] _ac_ _[/κ]_ _[a]_ [(] _[δ]_ [2] [ +] _[ κ]_ [2] p _[/]_ [4)]
due to measurement of mode _a_ by the pump. This is
exactly the first term in the purity loss expression on
the right-hand side of our equation above. Similarly, the
second term in the brackets results from measurementinduced dephasing in mode _b_ . The additional term with
_g_ 0 [2] [is due to the third type of dephasing process where a]
photon can be swapped from _b_ to _a_ while two additional
photons are created in the pump field.


**Appendix D: Back-action noise heating**


In addition to the terms considered above that are energy conserving and cause dephasing and scale as _[√]_ ~~_n_~~ p ~~,~~
there are terms which were neglected as they are approximately non-energy conserving (by _≈_ _ω_ _µ_ w ), but may still
be significant since they scale as _n_ p . We consider the
spontaneous emission process which may only be partially filtered by the cavity and becomes significant at
larger _κ_ mm _/ω_ _µ_ w [36–38]. In the full RWA Hamiltonian
we neglected the term _H_ [ˆ] noise = exp(2 _iω_ _µ_ w _t_ ) _g_ [ˆ] _b_ _[†]_ _a_ ˆ _[†]_ + h.c..
Consider a highly simplified conversion Hamiltonian _H_ [ˆ] =
_g_ (ˆ _a_ _[†]_ [ˆ] _b_ + [ˆ] _b_ _[†]_ _a_ ˆ) + _H_ [ˆ] noise, which can be written in a timeindependent way as


_H_ ˆ = _ω_ _µ_ w (ˆ _a_ _[†]_ _a_ ˆ + ˆ _b_ _[†]_ ˆ _b_ ) + _g_ (ˆ _a_ _[†]_ + ˆ _a_ )(ˆ _b_ _[†]_ + ˆ _b_ ) _._ (D1)


By solving the Heisenberg-Langevin equations, we find
that the spectral density of the microwave mode with
vacuum bath inputs at the matching condition 4 _g_ [2] =
_κ_ mm _κ_ _µ_ w in the limit where _κ_ mm _≫_ _κ_ _µ_ w _, g_ is given by [45]


_∞_
_S_ _a_ ˆ _a_ ˆ ( _ω_ ) = � _−∞_ _[dω]_ _[′]_ _[⟨][a]_ [ˆ] _[†]_ [(] _[ω]_ [)ˆ] _[a]_ [(] _[ω]_ _[′]_ [)] _[⟩]_ (D2)

= ( _ω_ + _ω_ _µ_ w 2 _κ_ ) [2] _µ_ +( w _κ_ _µ_ w ) [2] _[n]_ [heating] _[.]_ (D3)


2

_κ_ mm

with _n_ heating = 2 [1] � 4 _ω_ _µ_ w � . The converter’s microwave

mode temperature with vacuum inputs approaches a

ˆ ˆ
steady-state photon occupation of _⟨a_ _[†]_ _a⟩_ = _n_ heating due
to the emission into the lower frequency sideband of the
mm-wave resonator. This means that microwave output
for a vacuum input will be thermal radiation at this temperature. This allows us to calculate the purity of the



_κ_ mm

[1]

2 � 4 _ω_ _µ_ w



Tr ˆ _ρ_ [2] _ab_ [= 1] _[ −]_ _δ_ [2] 2+ _n_ p _κκ_ [2] pp _/_ 4



2
_χ_ _ac_ + _[χ]_ _bc_ [2] [+] _[g]_ 0 [2]
� _κ_ _a_ _κ_ _b_



Here we made the assumption that either _α_ in ( _t_ ) = 0 or
_β_ in ( _t_ ) = 0 for all _t_ . In other words, that we are sending a photon either from the microwave or mm wave


converted state for vacuum input. For very small heating rates, ˆ _ρ_ out = (1 _−_ _n_ heating ) _|_ 0 _⟩⟨_ 0 _|_ + _n_ heating _|_ 1 _⟩⟨_ 1 _|_ so
Tr ˆ _ρ_ out _a_ ˆ _[†]_ _a_ ˆ = _n_ heating . The purity of this state is



13


serves each of the subspaces _S_ _m_ (for _m_ = 0 _, ±_ 1 _, ±_ 2 _, . . ._ )
spanned by the basis _B_ _m_ = _{_ ( _C_ [ˆ] _[†]_ ) _[k]_ _ρ_ ˆ 0 _C_ [ˆ] _[l]_ : _k −_ _l_ = _m}_ .
In fact, it maps each ( _C_ [ˆ] _[†]_ ) _[k]_ _ρ_ ˆ 0 _C_ [ˆ] _[l]_ with the exception of
_k_ = _l_ = 0 onto a linear combination of itself and (if

ˆ
_k, l >_ 0) ( _C_ [ˆ] _[†]_ ) _[k][−]_ [1] _ρ_ 0 _C_ [ˆ] _[l][−]_ [1] . In other words, the matrix
corresponding to _L_ 0 in the basis _B_ _m_ is upper triangular
(with only a single off-diagonal band) and has a zero on
the first diagonal position for _m_ = 0. This means that we
can always find a solution ˆ _σ_ such that _L_ 0 [ˆ _σ_ ] matches any
given right-hand side up to some multiple of ˆ _ρ_ 0 . The coefficient of this multiple is fixed by the property Tr _L_ 0 = 0
and therefore a solution exists for any traceless righthand side. Since the expression on the right-hand side of
Eq. (E2) is a commutator, this requirement is satisfied
identically.


The calculation of the individual corrections ˆ _ρ_ _j_ is then
rather straightforward but leads to very long expressions.
We have used the SymPy package for Python [46] to calculate the first and second-order corrections ˆ _ρ_ 1 and ˆ _ρ_ 2 .
We could then evaluate the overlap _⟨α|ρ_ ˆ _|α⟩_ as a function
of _α_ and _χ_ _c_ to second order in _χ_ _c_ . Since the overlap has
a global maximum for _α_ = _α_ 0 and _χ_ _c_ = 0, we expanded
it around this point into _⟨α|ρ_ ˆ _|α⟩_ = 1 _−_ _K_ ( _α −_ _α_ 0 _, χ_ _c_ ),
where _K_ is quadratic in _α_ _−_ _α_ 0 and _χ_ _c_ . Finally, we found
the minimum of _K_ with respect to _α −_ _α_ 0 for fixed _χ_ _c_
which then yielded an approximation for the maximum
overlap


3 _n_ [2] p _[χ]_ _c_ [2]
max
_α_ _[⟨][α][|][ρ]_ [ˆ] _[|][α][⟩]_ [= 1] _[ −]_ 2(4 _δ_ [2] + _κ_ [2] p )


Physics **13** [, 013017 (2011), arXiv:1009.3529.](http://dx.doi.org/10.1088/1367-2630/13/1/013017)

[[12] Y.-D. Wang and A. A. Clerk, New Journal of Physics](http://dx.doi.org/10.1088/1367-2630/14/10/105010) **14**,
[105010 (2012), arXiv:1205.5284.](http://dx.doi.org/10.1088/1367-2630/14/10/105010)

[13] R. W. Andrews, R. W. Peterson, T. P. Purdy, K. Cicak,
R. W. Simmonds, C. A. Regal, and K. W. Lehnert,
Nature Physics **[10](http://dx.doi.org/ 10.1038/nphys2911)**, 321 (2014).

[14] K. C. Balram, M. I. Davan¸co, J. D. Song, and
K. Srinivasan, Nature Photonics **10**, 346 (2016),
[arXiv:1508.01486.](http://arxiv.org/abs/1508.01486)

[15] A. Vainsencher, K. J. Satzinger, G. A. Peairs, and A. N.
[Cleland, Applied Physics Letters](http://dx.doi.org/10.1063/1.4955408) **109**, 033107 (2016).

[16] M. Tsang, Physical Review A **[81](http://dx.doi.org/10.1103/PhysRevA.81.063837)**, 063837 (2010).

[17] A. Rueda, F. Sedlmeir, M. C. Collodo, U. Vogl, B. Stiller,
G. Schunk, D. V. Strekalov, C. Marquardt, J. M. Fink,
[O. Painter, G. Leuchs, and H. G. L. Schwefel, E-Print,](http://arxiv.org/abs/1601.07261)
[1 (2016), arXiv:1601.07261.](http://arxiv.org/abs/1601.07261)

[18] J. D. Witmer, J. A. Valery, P. Arrangoiz-Arriola, C. J.
[Sarabalis, J. T. Hill, and A. H. Safavi-Naeini, Scientific](http://dx.doi.org/10.1038/srep46313)
Reports **[7](http://dx.doi.org/10.1038/srep46313)** [, 46313 (2017), arXiv:1612.02421.](http://arxiv.org/abs/1612.02421)

[19] R. Hisatomi, A. Osada, Y. Tabuchi, T. Ishikawa,
A. Noguchi, R. Yamazaki, K. Usami, and Y. Nakamura,
Physical Review B **[93](http://dx.doi.org/10.1103/PhysRevB.93.174427)** [, 174427 (2016), arXiv:1601.03908.](http://arxiv.org/abs/1601.03908)



Tr ˆ _ρ_ [2] out _[≈]_ [1] _[ −]_ � 4 _κω_ mm _µ_ w



2
_._ (D4)
�



**Appendix E: Perturbative expansion of a nonlinear**
**resonator’s steady state**


To find how the steady state of a driven lossy nonlinear resonator deviates from a coherent state with increasing mean photon number, we perform a perturbative expansion in the Kerr nonlinearity _χ_ _c_ . We write the
Liouvillian of the system as _L_ = _L_ 0 + _δL_, where _L_ 0 is
the generator of a linear resonator’s dissipative evolution

ˆ ˆˆ
and _δL_ [ˆ _ρ_ ] = _−_ i _χ_ _c_ [ˆ _c_ _[†]_ _c_ _[†]_ _cc,_ ˆ _ρ_ ] _/_ 2. If we expand the density
matrix ˆ _ρ_ in powers of _χ_ _c_ as ˆ _ρ_ = ˆ _ρ_ 0 + ˆ _ρ_ 1 + _. . ._, and require
the steady-state equation _L_ [ˆ _ρ_ ] = 0 to be satisfied to all
orders, we get the following recursive relations for ˆ _ρ_ _j_ :


_L_ 0 [ˆ _ρ_ 0 ] = 0 _,_ (E1)
_L_ 0 [ˆ _ρ_ _j_ +1 ] = _−δL_ [ˆ _ρ_ _j_ ] for _j >_ 0 _._ (E2)


ˆ
_ρ_ 0 is therefore the steady state of a linear resonator –
a coherent state _|α_ 0 _⟩⟨α_ 0 _|_ . The higher order corrections
can then be found one by one by successively solving
Eq. (E2). This equation does not have a unique solution
because the superoperator _L_ 0 has a nontrivial null space
spanned by ˆ _ρ_ 0 . We can, however, find ˆ _ρ_ _j_ +1 uniquely
by further requiring that Tr ˆ _ρ_ = 1 to all orders, that is,
Tr ˆ _ρ_ _j_ = 0 for _j >_ 0.
To find the solution of Eq. (E2), we note that if we
define displaced ladder operators _C_ [ˆ] = ˆ _c −_ _α_ 0, _L_ 0 pre

[1] H. J. Kimble, Nature **453** [, 1023 (2008), arXiv:0806.4195.](http://dx.doi.org/10.1038/nature07127)

[2] M. Reiher, N. Wiebe, K. M. Svore, D. Wecker, and
[M. Troyer,, 1 (2016), arXiv:1605.03590.](http://dx.doi.org/ 10.1021/acscatal.5b02577)

[3] M. H. Devoret and R. J. Schoelkopf, Science **[339](http://dx.doi.org/10.1126/science.1231930)**, 1169
[(2013).](http://dx.doi.org/10.1126/science.1231930)

[4] P. Kurpiers, T. Walter, P. Magnard, Y. Salathe, and
[A. Wallraff, arXiv preprint arXiv:1612.07977](http://arxiv.org/abs/1612.07977) (2016),
[arXiv:1612.07977.](http://arxiv.org/abs/1612.07977)

[[5] Z.-L. Xiang, M. Zhang, L. Jiang, and P. Rabl, Physical](http://dx.doi.org/ 10.1103/PhysRevX.7.011035)
Review X **[7](http://dx.doi.org/ 10.1103/PhysRevX.7.011035)** [, 011035 (2017), arXiv:1611.10241.](http://arxiv.org/abs/1611.10241)

[6] B. Vermersch, P.-O. Guimond, H. Pichler, and
[P. Zoller, Physical Review Letters](http://dx.doi.org/10.1103/PhysRevLett.118.133601) **118**, 133601 (2017),
[arXiv:1611.10240.](http://arxiv.org/abs/1611.10240)

[7] E. Zakka-Bajjani, F. Nguyen, M. Lee, L. R. Vale, R. W.
Simmonds, [and J. Aumentado, Nature Physics](http://dx.doi.org/ 10.1038/nphys2035) **7**, 599
[(2011), arXiv:1106.2523.](http://dx.doi.org/ 10.1038/nphys2035)

[[8] Q. Li, M. Davanco, and K. Srinivasan, Nature Photonics](http://dx.doi.org/10.1038/nphoton.2016.64)
**10** [, 406 (2015), arXiv:1510.02527.](http://dx.doi.org/10.1038/nphoton.2016.64)

[[9] W. H. Louisell, A. Yariv, and A. E. Siegman, Physical](http://dx.doi.org/10.1103/PhysRev.124.1646)
Review **[124](http://dx.doi.org/10.1103/PhysRev.124.1646)**, 1646 (1961).

[10] P. Kumar, Optics Letters **[15](http://dx.doi.org/10.1364/OL.15.001476)**, 1476 (1990).

[[11] A. H. Safavi-Naeini and O. Painter, New Journal of](http://dx.doi.org/10.1088/1367-2630/13/1/013017)


[20] D. A. B. Miller, Optics Express **[20](http://dx.doi.org/10.1364/OE.20.00A293)**, A293 (2012).

[[21] D. A. B. Miller, Journal of Lightwave Technology](http://dx.doi.org/10.1109/JLT.2017.2647779) **35**, 346
[(2017), arXiv:1609.05510.](http://dx.doi.org/10.1109/JLT.2017.2647779)

[22] B. Abdo, K. Sliwa, F. Schackert, N. Bergeal, M. Ha[tridge, L. Frunzio, A. D. Stone, and M. Devoret, Physi-](http://dx.doi.org/ 10.1103/PhysRevLett.110.173902)
[cal Review Letters](http://dx.doi.org/ 10.1103/PhysRevLett.110.173902) **110** [, 173902 (2013), arXiv:1212.2231.](http://arxiv.org/abs/1212.2231)

[23] F. Lecocq, J. B. Clark, R. W. Simmonds, J. Aumentado,
[and J. D. Teufel, Physical Review Letters](http://dx.doi.org/ 10.1103/PhysRevLett.116.043601) **116**, 043601
[(2016), arXiv:1512.00078.](http://dx.doi.org/ 10.1103/PhysRevLett.116.043601)

[24] C. F. Ockeloen-Korppi, E. Damskagg, J. M. Pirkkalainen,
[T. T. Heikkila, F. Massel, and M. A. Sillanpaa, Physical](http://dx.doi.org/10.1103/PhysRevX.6.041024)
[Review X](http://dx.doi.org/10.1103/PhysRevX.6.041024) **6** [, 1 (2016), arXiv:1602.05779.](http://arxiv.org/abs/1602.05779)

[25] J. M. Fink, M. Kalaee, A. Pitanti, R. Norte, L. Hein[zle, M. Davan¸co, K. Srinivasan, and O. Painter, Nature](http://dx.doi.org/10.1038/ncomms12396)
[Communications](http://dx.doi.org/10.1038/ncomms12396) **7** [, 12396 (2016), arXiv:1512.04660.](http://arxiv.org/abs/1512.04660)

[[26] C. Dong, V. Fiore, M. C. Kuzyk, and H. Wang, Science](http://dx.doi.org/ 10.1126/science.1228370)
**338** [, 1609 (2012), arXiv:1207.2490.](http://dx.doi.org/ 10.1126/science.1228370)

[27] J. T. Hill, A. H. Safavi-Naeini, J. Chan, and O. Painter,
[Nature Communications](http://dx.doi.org/10.1038/ncomms2201) **3**, 1196 (2012).

[28] T. Bagci, a. Simonsen, S. Schmid, L. G. Villanueva,
E. Zeuthen, J. Appel, J. M. Taylor, a. Sørensen, K. Usami, a. Schliesser, and E. S. Polzik, Nature **[507](http://dx.doi.org/10.1038/nature13029)**, 81
[(2014), arXiv:1307.3467.](http://dx.doi.org/10.1038/nature13029)

[29] M. R. Vissers, J. Hubmayr, M. Sandberg, S. Chaudhuri,
[C. Bockstiegel, and J. Gao, Applied Physics Letters](http://dx.doi.org/10.1063/1.4927444) **107**,
[62601 (2015), arXiv:1507.05126.](http://dx.doi.org/10.1063/1.4927444)

[30] M. H. Devoret, in _Quantum Fluctuations_, Vol. 7 (1997)
pp. 351–386.

[31] S. E. Nigg, H. Paik, B. Vlastakis, G. Kirchmair,
S. Shankar, L. Frunzio, M. H. Devoret, R. J. Schoelkopf,
[and S. M. Girvin, Physical Review Letters](http://dx.doi.org/10.1103/PhysRevLett.108.240502) **108**, 240502
[(2012), arXiv:1204.0587.](http://dx.doi.org/10.1103/PhysRevLett.108.240502)

[32] O. Brune, Studies in Applied Mathematics **10**, 191
(1931).

[33] E. Cauer, W. Mathis, and R. Pauli, in _Proc. 14th Int._
_Symp. Mathematical Theory of Networks and Systems,_



14


_MTNS_ (2000) pp. 1–10.

[34] S. Miki, M. Takeda, M. Fujiwara, M. Sasaki, A. Otomo,
[and Z. Wang, Applied Physics Express](http://dx.doi.org/ 10.1143/APEX.2.075002) **2**, 075002 (2009).

[35] A. Endo, C. Sfiligoj, S. J. C. Yates, J. J. A. Baselmans,
D. J. Thoen, S. M. H. Javadzadeh, P. P. Van Der Werf,
[A. M. Baryshev, and T. M. Klapwijk, Applied Physics](http://dx.doi.org/ 10.1063/1.4813816)
Letters **[103](http://dx.doi.org/ 10.1063/1.4813816)** [, 032601 (2013), arXiv:arXiv:1303.7151v2.](http://arxiv.org/abs/arXiv:1303.7151v2)

[36] S. Chu, L. Hollberg, J. E. Bjorkholm, A. Cable, and
[A. Ashkin, Physical Review Letters](http://dx.doi.org/ 10.1103/PhysRevLett.55.48) **55**, 48 (1985).

[37] F. Marquardt, J. P. Chen, A. A. Clerk, and S. M. Girvin,
[Physical Review Letters](http://dx.doi.org/10.1103/PhysRevLett.99.093902) **99** [, 1 (2007), arXiv:0701416](http://arxiv.org/abs/0701416)

[[cond-mat].](http://arxiv.org/abs/0701416)

[38] I. Wilson-Rae, N. Nooshi, W. Zwerger, and T. J.
[Kippenberg, Physical Review Letters](http://dx.doi.org/10.1103/PhysRevLett.99.093901) **99**, 1 (2007),
[arXiv:0702113 [cond-mat].](http://arxiv.org/abs/0702113)

[39] R. W. Peterson, T. P. Purdy, N. S. Kampel, R. W. An[drews, P. L. Yu, K. W. Lehnert, and C. A. Regal, Phys-](http://dx.doi.org/ 10.1103/PhysRevLett.116.063601)
[ical Review Letters](http://dx.doi.org/ 10.1103/PhysRevLett.116.063601) **116** [, 1 (2016), arXiv:1510.03911.](http://arxiv.org/abs/1510.03911)

[[40] J. W. Lamb, International Journal of Infrared and Mil-](http://dx.doi.org/10.1007/BF02069487)
[limeter Waves](http://dx.doi.org/10.1007/BF02069487) **17**, 1997 (1996).

[41] M. V. Jacob, J. Mazierska, K. Leong, and J. Krupka,
[IEEE Transactions on Microwave Theory and Techniques](http://dx.doi.org/ 10.1109/22.982226)
**50** [, 474 (2002).](http://dx.doi.org/ 10.1109/22.982226)

[42] A. J. Bur, Polymer **26**, 963 (1985).

[43] C. A. Balanis, NASA technical note (1969).

[44] N. Dolatsha, N. Saiz, and A. Arbabian, Electronics Letters **51**, 1339 (2015).

[45] A. H. Safavi-Naeini, J. Chan, J. T. Hill, S. Gr¨oblacher,
[H. Miao, Y. Chen, M. Aspelmeyer, and O. Painter, New](http://dx.doi.org/ 10.1088/1367-2630/15/3/035007)
[Journal of Physics](http://dx.doi.org/ 10.1088/1367-2630/15/3/035007) **15**, 035007 (2013).

[46] A. Meurer, C. P. Smith, M. Paprocki, O. Cert´ık, S. B. [ˇ]
Kirpichev, M. Rocklin, A. Kumar, S. Ivanov, J. K.
Moore, S. Singh, T. Rathnayake, S. Vig, B. E. Granger,
R. P. Muller, F. Bonazzi, H. Gupta, S. Vats, F. Johansson, F. Pedregosa, M. J. Curry, A. R. Terrel, S. Rouˇcka, [ˇ]
A. Saboo, I. Fernando, S. Kulal, R. Cimrman, and
[A. Scopatz, PeerJ Computer Science](http://dx.doi.org/10.7717/peerj-cs.103) **3**, e103 (2017).


