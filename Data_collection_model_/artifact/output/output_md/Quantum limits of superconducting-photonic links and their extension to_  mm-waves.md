**Quantum Limits of Superconducting-Photonic Links & Their Extension to mm-Waves**


Kevin K. S. Multani, [1, 2,] _[ ∗]_ Wentao Jiang, [2,] _[ ∗]_ Emilio A. Nanni, [3] and Amir H. Safavi-Naeini [2,] _[ †]_

1 _Department of Physics, Stanford University, Stanford, California 94305._
2 _Department of Applied Physics and Ginzton Laboratory, Stanford University, Stanford, California 94305._
3 _SLAC National Accelerator Laboratory, Stanford University, Menlo Park, California 94025._
(Dated: June 21, 2024)


Photonic addressing of superconducting circuits has been proposed to overcome wiring complexity
and heat load challenges, but superconducting-photonic links suffer from an efficiency-noise trade-off
that limits scalability. This trade-off arises because increasing power conversion efficiency requires
reducing optical power, which makes the converted signal susceptible to shot noise. We analyze
this trade-off and find the infidelity of qubit gates driven by photonic signals scales inversely with
the number of photons used, and therefore the power efficiency of the converter. While methods
like nonlinear detection or squeezed light could mitigate this effect, we consider generating higher
frequency electrical signals, such as millimeter-waves (100 GHz), using laser light. At these higher
frequencies, circuits have higher operating temperatures and cooling power budgets. We demonstrate an optically-driven cryogenic millimeter-wave source with a power efficiency of 10 _[−]_ [4] that can
generate 1 µW of RF power at 80 GHz with 1500 thermal photons of added noise at 4 K. Using
this source, we perform frequency-domain spectroscopy of superconducting NbTiN resonators at
80-90 GHz. Our results show a promising approach to alleviate the efficiency-noise constraints on
optically-driven superconducting circuits while leveraging the benefits of photonic signal delivery.
Further optimization of power efficiency and noise at high frequencies could make photonic control
of superconducting qubits viable at temperatures exceeding 1 K.



**I.** **INTRODUCTION**


The field of superconducting quantum computing
needs efficient and scalable methods to control and read
out qubits. Current approaches using attenuated coaxial lines face limitations regarding heat load and wiring
complexity as the number of qubits scales toward the
millions needed for fault-tolerant quantum computing.
Optically-driven microwave devices present an attractive
alternative, leveraging the low thermal conductivity and
large bandwidth of optical fibers to deliver many control
signals with minimal heat load.
In classical applications, optically-driven techniques
for RF signal generation, distribution, and processing,
fall under the umbrella of microwave photonics, and have
been actively investigated [1–11]. In turn, the photonic
approach for signal distribution was adapted for quantum
control and readout of a superconducting qubit operating
at 5 GHz [12, 13].
We begin by evaluating the potential of using modulated lasers and cryogenic photodetection to create microwave drive fields within a dilution refrigerator for superconducting qubit systems. The current leading approach, in terms of power efficiency _η_ P = _P_ _µ_ w _/P_ 0 (the
ratio between microwave output power and optical input power), uses photodiodes to detect modulated laser
light. Given the small heat budget available at cryogenic
temperatures, we find that the power efficiency must be
improved over the current state of the art to allow for
many drive lines. While considering the consequences


_∗_ These authors contributed equally to this work.

_†_ [safavi@stanford.edu](mailto:safavi@stanford.edu)



of improving the power efficiency, we encounter a fundamental limitation stemming from optical shot-noise,
which makes implementing such approaches while maintaining low noise performance technically challenging.
As an alternative, we consider higher frequency microwave systems which can operate at higher temperatures. We find that the equivalent temperature of optically generated microwave radiation decreases as we go
to higher frequencies. Moreover, by operating at higher
temperatures where a significantly larger heat budget
is possible, the issues related to shot-noise also become
more easily surmountable, since we can reduce the efficiency of the optical-electric conversion. Turning our attention to the mm-wave regime, where progress is being
made in superconducting qubit development [14–16], we
construct and characterize an optically-driven cryogenic
millimeter-wave source (mm-wave or Ω _/_ 2 _π ≈_ 100 GHz).
We measure our source’s power efficiency and noise properties and use it to probe superconducting mm-wave circuits [17–19]. Our source consists of one diode laser in
the optical C-band (1550 nm), a high-bandwidth electrooptic modulator, and a high-speed photodiode. The photodiode is mounted on the 4 K stage of a dilution refrigerator, where the mm-waves are generated [5, 20, 21].


**II.** **THE CHALLENGE WITH**

**OPTICAL-TO-MICROWAVE CONVERSION**


Suppose we are trying to generate microwave pulses to
drive the gate lines of 10 [4] superconducting qubits [22] using laser light. For simplicity, we use one photodiode per
drive line, then send an optical signal to each photodiode
to generate a voltage or current signal that drives each


qubit. Our goal is to dissipate less than 10 _[−]_ [5] watts of
power in total, which means that each of photodiode will
need to absorb about 10 _[−]_ [9] watts of optical power on average. Qubit gates in this architecture are implemented
by electrical pulses with duration on the order of 10 _[−]_ [8]

seconds. This means that each gate pulse will need to be
encoded with an optical energy of roughly 10 _[−]_ [17] joules,
which corresponds to roughly 10 [2] optical photons. Optical shot noise would then lead to fluctuations in energy
from gate to gate of roughly 10%. As we will show below,
this leads to a gate infidelity on the order of a few percent. In other words, quantum fluctuations in the light
field fundamentally limit approaches for optically-driven
microwave control of superconducting systems.
In the following sections, we consider the above example in more detail, and consider strategies for improving
the prospects for this approach.


**A.** **Optical-to-Electrical Power Conversion**
**Efficiency**


To understand the performance of optically driven microwave sources, we consider a system where an optical
signal is intensity modulated at the desired frequency Ω
and sent onto a photodiode to generate a microwave signal. The optical power is given by,


_P_ opt ( _t_ ) = _P_ 0 1 + _ϵ_ m cos(Ω _t_ ) _,_ (1)
� �


where _P_ 0 is the time-averaged optical power, _ϵ_ m is the
modulation depth ( _|ϵ_ m _| ≤_ 1), and Ωis the modulation
frequency.
When light at a sufficiently high frequency _ω_ opt impinges on a photodiode, carriers are generated by absorption of photons. The photodiode converts this optical signal into an electrical current proportional to the
instantaneous optical power. If all the incident photons
are detected by the generation of a carrier of charge _e_ 0,
then we achieve a responsivity,


_e_ 0
_R_ q = ℏ _ω_ opt _≈_ 1 _._ 25 A W _[−]_ [1] at _λ_ = 1550 nm _,_ (2)


where _e_ 0 is the electron charge, ℏ is the reduced Planck
constant, and _ω_ opt is the optical frequency. The observed
responsivity may be modified by the quantum efficiency
( _η_ q ) and gain of internal or external amplification processes ( _G_ ), giving


_R_ = _Gη_ q _R_ q _._ (3)


The instantaneous photocurrent generated by the photodiode is given by _I_ ( _t_ ) = _RP_ opt ( _t_ ). When this photocurrent is sent into a microwave transmission line with characteristic impedance _Z_ 0, the resulting average microwave
power at the modulation frequency Ωis,

_P_ _µ_ w = [1] 2 _[R]_ [2] _[P]_ [ 2] 0 _[ϵ]_ [2] m _[Z]_ [0] _[.]_ (4)



2


The power efficiency, defined as the ratio of microwave
power output to optical power input, is then,



_η_ P = _[P]_ _[µ]_ [w]



m _[Z]_ [0] _[P]_ [0] _[.]_ (5)
2 _[R]_ [2] _[ϵ]_ [2]




_[µ]_ [w] = [1]

_P_ 0 2



The maximum number of drive lines, and thus, qubits is
limited by cooling power of the environment and can be
written as,



_P_ cool
_N_ qubit = = _η_ P
� _P_ 0 ~~[op]~~ � �



_P_ cool
� _P_ _µ_ ~~[op]~~ w



_,_ (6)
��



where _P_ cool is the cooling power of the environment that
the qubits are thermalized to, _P_ 0 [op] is the optical power
required to perform a qubit operation (state preparation,
gate operation, etc.), and _P_ _µ_ [op] w [is the corresponding mi-]
crowave power. Considering the 10 _[−]_ [6] watts of cooling
power available in the state-of-the-art dilution refrigerators, the analysis above suggests that at most 10 [2] qubits
can have their gate lines optically-driven with unamplified photodiodes before deleterious effects of heating begin to dominate. This limit highlights the need for improved power efficiency to scale to the larger numbers of
physical qubits that fault-tolerant quantum computing
requires.


**B.** **Shot-Noise in Optically Generated Electrical**
**Signals**


Noise and fluctuations in the optically-generated electrical signals may strongly affect the quantum systems
we intend to control. A fundamental source of noise is
the shot-noise of the detected optical field, which we encapsulate using an effective photon noise occupation at
the microwave frequency, _n_ eff (Ω). This effective noise occupation represents the number of thermal noise photons
that would produce the same current fluctuations as the
optically generated shot-noise.
The double-sided shot noise current spectral density is,


_S_ _II_ [shot] _[−]_ [noise] (Ω) = _e_ 0 _RP_ 0 _._ (7)


We convert this to an effective photon noise occupation
by comparing it to the quantum current noise spectral
density of a thermal source [23],

_S_ _II_ [thermal] _[,]_ [q] (Ω) = ℏΩ(1 + 2 _⟨n⟩_ ) _Z_ [1] 0 _,_ (8)


where _⟨n⟩_ is given by the Bose-Einstein distribution. In
this expression, 2 _⟨n⟩_ represents the thermal fluctuations
due to operation at a temperature above absolute zero.
The broad shot-noise background is then indistinguishable (over a small fractional bandwidth around frequency
Ω) from operation at an elevated temperature with an effective occupation number,



_._ (9)
�



_n_ eff (Ω) = [1]

2



_e_ 0 _RP_ 0 _Z_ 0
� ℏΩ


3



As expected, increased optical power, responsivity, and
circuit impedance all lead to higher effective occupation
number and noise temperature. Higher frequencies tends
to reduce the effective occupation number since the occupation number for a fixed noise temperature goes with
increasing frequency.


**C.** **Quantum Noise Limit of Qubit Gate Fidelity**
**Due to Shot-Noise**


Noise in the optical field affects not only the environment ( _n_ eff ) but also qubit control. Consider an ideal twolevel system with transitions driven by an electric field or
voltage _V_ ( _t_ ). We assume this voltage is generated from a
detected optical signal with power _P_ opt ( _t_ ) modulated at
the qubit’s transition frequency. The voltage is proportional to the optical power, _V_ ( _t_ ) _∝_ _P_ 0 _f_ ( _t_ ) _,_ where _f_ ( _t_ ) is
the pulse shape for performing the gate. In a simplified
model, the Rabi frequency is proportional to _V_ ( _t_ ), making the qubit rotation given by the pulse area, _A_, proportional to the integrated optical power and therefore
the total number of optical photons in the pulse _N_ opt,tot .
Assuming that we want to perform an _X_ -gate using a coherent laser with no other technical noise present, there
will be a relative uncertainty in this area proportional to
( _N_ opt,tot ) _[−]_ [1] _[/]_ [2], leading to a gate error (see Appendix A),



10 [6]


10 [4]


10 [2]


10 [0]


10 [-2]


10 [-4]


10 [-6]



10 [-8]

|N u P o m w b e e r r o (μ f W) lin e s|Col2|Col3|
|---|---|---|
||Gate error||


10 [-2] 10 [-1] 10 [0] 10 [1] 10 [2] 10 [3]



2 1
_._ (10)
� _N_ opt,tot



_π_
_ε_ QNL =
� 2



_π_ _δA_


2 _A_



Responsivity (A/W)


FIG. 1. This plot shows the efficiency-noise trade-off. The
solid blue line is the maximum number of qubits (Eq. 6), the
red long-dashed line is the quantum noise limited _X_ -gate error
(Eq. 10), and the yellow short-dashed line is the corresponding
optical power required to perform the _X_ -gate (Eq. 11) in units
of microwatts. To create this plot, we use _P_ cool = 10 µW,
˜Ω R _/_ (2 _π_ ) = 1 _._ 303 THz V _[−]_ [1], ∆ _t_ gate = 50 ns, and _Z_ 0 = 50 Ω.
The outlined markers are the operating parameters for a
typical C-band photodiode responsivity _R_ = 0 _._ 84 A W _[−]_ [1] :
_P_ 0 _[X]_ = 180 nW, _ε_ QNL = 3 _._ 5 _·_ 10 _[−]_ [5], and _N_ qubit = 50. The unoutlined markers are for a system with increased responsivity
_R_ = 240 A W _[−]_ [1] : _P_ 0 _[X]_ = 0 _._ 65 nW, _ε_ QNL = 9 _._ 7 _·_ 10 _[−]_ [3] ≲ 10 _[−]_ [2],
and _N_ qubit = 15000.


Assume for a moment that novel detector technologies with improved responsivity are possible and can be
implemented in a scalable way. In Figure 1, we plot
the number of qubits (Eq. 6, blue solid line), gate error (Eq. 10, red long-dashed line), and the optical power
to perform an _X_ -gate (yellow short-dashed line), as the
photodiode responsivity is increased. Note that the optical power needed to perform an _X_ -gate is computed
by,



_A_



2
_π_

=
� � 2



**D.** **Efficiency-Noise Trade Off**


Sections II A and II C reveal that we face a fundamental trade-off between power efficiency and noise: Improving the power conversion efficiency _η_ P reduces the
number of optical photons _N_ opt,tot required to perform
a given gate, and therefore increases the gate infidelity
caused by photon number fluctuations.


**E.** **Strategies for Improvement**


_1._ _Improving efficiency, responsivity, and impedance_


Our first challenge is improving efficiency so that more
qubits can be optically addressed given a limited heat
budget. Considering Equation 5, a clear strategy is
to either improve the photodiodes by achieving higher
quantum efficiency ( _η_ q ), higher responsivity via external or internal amplification processes ( _G_ ), or to increase
the impedance of transmission line ( _Z_ 0 ) connected to
the photodiode, _e.g._, by integrating high-impedance resonators or transformers with the photodiodes. These
approaches have similar effects, so we only consider increases in total responsivity ( _R_ ).



_V_ _π_
_P_ 0 _[X]_ [=] _RZ_ 0 = _[π][/]_ [(][˜Ω] _R_ [R] _Z_ [∆] 0 _[t]_ [g][ate] [)] _,_ (11)



where Ω [˜] R is the qubit Rabi frequency per volt, ∆ _t_ gate is
the gate duration, and _R_ = _η_ q _GR_ q is the total responsivity (see Appendix A).
The plot shows a trade-off between the required optical
power to perform the gate and the gate error, reminiscent of the shot-noise limit in optical measurements. If
we hold gate error constant at 10 _[−]_ [2], we can increase the
number of qubits _N_ qubit by three orders of magnitude
from 10 [1] to 10 [4] while keeping the optical power around


10 _[−]_ [10] watts, assuming that the approaches for improving the photodiode responsivity do not affect any other
aspect of the system, _e.g._, lead to excess noise or power
consumption.
For reference, pulses used to perform single-qubit _X_  gates on superconducting qubits require average microwave powers ranging between 10 _[−]_ [11] and 10 _[−]_ [12] watts
at the device for durations on the order of 50 _·_ 10 _[−]_ [9] seconds [24].


_2._ _Reducing fluctuations by nonlinear detection or intensity_
_squeezed light_


Other strategies are needed to increase the number of
drives while keeping the gate errors low. One approach
is to use a nonlinear detector, _e.g._, by operating beyond
the saturation power of the detector. In this regime,
fluctuations of photon number around a certain value
have a smaller effect. Alternatively, intensity-squeezed
light could be used as a driving field while using standard
square-law response detectors. Here, _ε_ QNL _∝_ _S_ _[−]_ [1], where
_S_ is the amount of squeezing.


_3._ _Generating driving fields by coherent_
_optical-to-microwave conversion_


An alternate approach, which in principle has no shotnoise, is to use a quantum transducer, such as an optomechanical transducer, to convert an incoming optical
field coherently into a microwave field via a beam-splitter
interaction. Such converters are under development to
realize quantum connectivity between superconducting
quantum machines [25–29]. Quantum efficiencies on the
order of unity have been demonstrated in several platforms [30–32]. A unity conversion efficiency would correspond to a power efficiency on the order of Ω _/ω_ opt _≈_ 10 _[−]_ [5]

for microwave systems. However, this efficiency only
takes into account the power in the sideband. The process would need to be mediated by a much stronger optical pump field, likely 10 [3] larger than the sideband. This
means that the overall power conversion efficiency would
be at best 10 _[−]_ [8] in this approach. Average microwave
powers of 10 _[−]_ [11] watts are typical for gate lines, which
would correspond to an incoming optical power of 10 _[−]_ [3]

watts. To realize the targeted 10 microwatt of heating
which enables a single gate line, all optical losses including absorption, scattering, and fiber-to-chip losses would
need to be below 10 _[−]_ [2], which is beyond the reach of current photonic technology.


_4._ _Prospects for increased RF frequency_


Now we consider a different perspective on opticallydriven electrical signals at cryogenic temperatures. The



4


expression for the power efficiency can be written in
terms of the added noise from shot-noise,



_n_ eff _._ (12)
�



_η_ P = _η_ q _ϵ_ [2] m



Ω
� _ω_ opt



In other words, if we increase Ωfrom 5 GHz (microwaves)
to 100 GHz (mm-waves), for a fixed _n_ eff, our power efficiency increases by a factor of 20. At the same time,
the comparative advantage of optically driving mm-wave
systems are accentuated by two additional factors:


1. The cost and complexity of cryogenic mm-wave
wiring and related components are significantly
higher than that for microwave systems, so the simplicity of routing and multiplexing signals on optical fibers is attractive for scalability.


2. Superconducting mm-wave systems and quantum
devices can operate at higher temperatures, _i.e._
300 mK vs. 10 mK [15, 16]. In a dilution refrigerator, the cooling power _P_ cool is proportional to
_T_ stg [2] [[][33][], where] _[ T]_ [stg] [is the stage temperature. This]
scaling means that much larger cooling power is
available _P_ cool _≈_ 10 _[−]_ [3] watts, allowing for an increased number of control lines _i.e. N_ qubit _∝_ _T_ stg [2] [.]


Together, these three factors: lower noise, high mm-wave
wiring cost and complexity, and the ability to operate at
higher temperatures with greater cooling power, make
optical driving at higher RF frequencies an attractive
prospect in terms of its future scaling potential. While
the efficiency-noise trade off still exists at higher frequencies, it is less pronounced due to the increased cooling
power. So, in this work we focus our effort in building and
characterizing an optically-driven millimeter-wave source
inside of a dilution refrigerator. In the following sections,
we provide details on the cryogenic photogeneration of
mm-wave signals and using these signals to probe a superconducting mm-wave resonator.


**III.** **OPTICALLY-DRIVEN MILLIMETER-WAVE**

**SOURCE**


**A.** **Principle of Operation**


Our goal is to build a mm-wave source that generates
RF power by mixing two coherent optical fields with different frequencies on a high-speed photodiode (HSPD) in
a 4 K environment.

To characterize the source and measure superconducting mm-wave circuits we attach an adapter that converts
the RF signals from the coaxial output of the HSPD
into a rectangular waveguide. We do this because rectangular waveguides have lower loss than coaxial cables
at mm-wave frequencies [17–19]. Figure 2 illustrates the
spectrum at the HSPD input and waveguide output, emphasizing that the output spectral bandwidth set by the
cutoff frequency of the rectangular waveguide and and
bandwidth of the HSPD.


5













FIG. 2. Schematic of our optically-driven source. The blue
arrow represents the optical path, and the black arrow represents a coaxial mm-wave path. The double-black line indicates a waveguide mm-wave path. The bottom left graph
(blue shading) shows the power spectral density of two optical tones impinging onto the high-speed photodiode (HSPD).
The bottom right graph (red shading) shows the power spectral density at the output of the coax-to-waveguide adapter.
The black dashed line is the response of the HSPD, and the
gold dashed line shows the waveguide response.


**B.** **Cryogenic Power and Noise Characterization**


By mounting the HSPD, a W-band harmonic mixer,
and a cryogenically calibrated zero-bias GaAs mm-wave
detector in a dilution refrigerator (Bluefors, LD-250),
we characterized the signal power and broadband noise
power generated by the source. Figure 3 (c) shows a
schematic of our setup, which we used to characterize �
both quantities. To generate the mm-waves, we modulated a laser with a QPSK electro-optic modulator (Fujitsu FTM7961EX) driven by a signal generator (SG1,
Keysight E8257D). We null-biased the EOM with a bias
controller (BC, Plugtech MBC-IQ-03) to maximize power
in the first-order sidebands. From the output of the
EOM, the modulated light was amplified by an Erbiumdoped fiber amplifier (EDFA) and sent into the dilution
fridge via optical fiber to the HSPD on the 4 K stage.
From here, the mm-wave signal is generated and sent to
one of two paths used in separate cooldowns, as shown
in Figure 3 (c). We used the the first path, labeled (1) to
measure the generated mm-wave power, and the second
path, labeled (2), to measure the noise power spectral
density and mm-wave superconducting circuits.

To characterize the mm-wave power generated by the
source, we drove the null-biased EOM at 40 GHz so that
the first-order sidebands would generate an 80 GHz signal. After the sidebands mixed on the HSPD, the mmwave signal continued through a 10-inch long stainless
steel 1.85 mm coaxial cable (RF Coax, V086MMSB-10R)
to a 1.85 mm-to-WR15 adapter (Eravant), then through
a WR15-WR10 waveguide adapter (Eravant). After the
WR10 adapter, the signal is detected by a zero-bias GaAs
W-band detector (MMW DET, Pacific Millimeter Products WDH-SP), which we calibrated at cryogenic temper

# (a) (b) (c)



10 [-5]


10 [-6]


10 [-7]


10 [-8]


10 [-9]


10 [4]


10 [2]


10 [0]



1 2 3 4 5 6 7 8 910

Optical Power (mW)





1 2 3 4 5 6 7 8 910

Optical Power (mW)





































1 K


FIG. 3. (a) 80 GHz power at 298 K (red) and at 3 _._ 09 K
(blue) measured using path (1). The solid points indicate
data, while the dashed lines are quadratic fits. Error bars
indicate standard deviation. (b) 80 GHz added thermal photons as a function of optical power at 3 _._ 31 K measured using
path (2) in a separate cooldown. The solid black line with
square markers shows the expected noise level, assuming we
are limited by shot noise. It is plotted using Equation 9, given
_R_ = 0 _._ 05 A W _[−]_ [1] . (c) Schematic of the measurement set-up.
The blue lines indicate the optical signal path, the black single
lines denote the mm-wave signal path connected by 1.85 mm
coaxial cables, the double black lines show mm-wave paths
connected by rectangular waveguides, and the red lines indicate the microwave signal path.


atures (see Appendix B). Using this setup, we measured
the mm-wave power as a function of optical power, shown


in Figure 3 (a). We performed the optical power sweep
at room temperature (red data) and cryogenic temperatures (blue data) using a voltage-controlled optical attenuator (VOA). During these measurements, we observed
no appreciable heating of the dilution refrigerator stages
(see Appendix E).
Since we measured the mm-wave power after the
WR15-WR10 tapered transition, the insertion loss of the
components before are included in our observations. The
total insertion loss from the output of the HSPD to the
input of the detector by,


= _a_ ( _ω, T_ )
_|L_ ( _ω, T_ ) _|_ [2] _,_ (13)
_R_ [2] ( _T_ ) _· Z_ 0


where _L_ ( _ω, T_ ) is the total insertion loss as a function of
RF frequency and temperature, and _a_ is a fit parameter
to the function _f_ ( _x_ ) = 1 _/_ 2 _ax_ [2] used to fit the power data
in Figure 3 (a). This equation compares the coefficients of
the measured data to the expected quadratic relationship
discussed in Section II A and Section III A. If there were
no insertion loss between the output of the HSPD and the
mm-wave detector, then _L_ ( _ω, T_ ) = _H_ ( _ω, T_ ), the HSPD
transfer function.


TABLE I. Insertion loss estimates from HSPD output to mmwave detector.


_T_ (K) _R_ (AW _[−]_ [1] ) _a_ (W _[−]_ [2] ) _|L|_ (dB)
298 0 _._ 40 _±_ 0 _._ 02 0 _._ 090 _±_ 0 _._ 001 _−_ 20 _±_ 0 _._ 4

3.09 0 _._ 050 _±_ 0 _._ 003 0 _._ 020 _±_ 0 _._ 0003 _−_ 8 _±_ 0 _._ 4


Table I shows the measured HSPD responsivity, the
fit parameter _a_, and the total insertion loss estimates
for two different temperatures. We find that the responsivity changes as a function of temperature, which we
attribute to thermal effects introducing misalignment to
the optical-fiber-photodiode interface [5]. The 12 dB difference in insertion loss is attributed to the increased
electrical conductivity of the RF cables and waveguides
at 3 _._ 09 K.
We find minimal change in the HSPD bandwidth [5, 20]
from room temperature down to cryogenic temperatures
in these measurements. We provide further details on
our room temperature HSPD characterization in Appendix F.
In a separate measurement, we investigate the broadband noise generated by the source using path (2). After the WR15 to WR10 transition, the signal was routed
through a standard WR10 waveguide section (DUT). Afterwards, we send the signal into the detection chain.
The detection chain consists of a mm-wave low noise amplifier (MMW LNA, Low Noise Factory LNC65 ~~1~~ 15WB)
with cryogenic isolators (ISO, MicroHarmonics FR100C)
before and after the amplifier. The waveguide section
that joins the first isolator and the MMW LNA is stainless steel, to avoid a thermal short between the 1 K and
4 K stage. After the second isolator, we connect a harmonic mixer (HM, MI-WAVE 920W/387) to a diplexer



6


(DP, MiniCircuits ZDSS-5G6G-S+). To measure the 80
GHz signal we mix it down using the HM to an IF frequency of 500 MHz and measure the power spectral density on a real-time spectrum analyzer (RSA) as a function of optical power. We drive the harmonic mixer at
1
_f_ LO = _N_ [(] _[f]_ [RF] _[ −]_ _[f]_ [IF] [) = 5] _[.]_ [6786 GHz, where] _[ N]_ [ = 14]
is the harmonic factor for the mixer (SG2, Keysight
E8257D). From these measurements we can calibrate the
total power gain of the detection chain, _G_ tot = 0 _._ 53 and
measure the single-sided 500 MHz noise power spectral
density (PSD), _S_ [ss, IF] in watts per hertz. The total detection gain relates the measured IF power to the generated
mm-wave power, _P_ IF = _G_ tot _P_ RF .
The solid blue circles in Figure 3 (b) denote the effective thermal photon number at 80 GHz as a function
of optical power. We calculate this by converting the
measured single-sided 500 MHz noise PSD to a doublesided 80 GHz noise PSD, _S_ _II_ [ds, RF] = _S_ [ss, IF] _/_ (2 _G_ tot _Z_ 0 ),
with _Z_ 0 = 50 Ω. To convert this to _n_ eff we use,
_n_ eff = [1] 2 [(] _[S]_ _II_ [ds, RF] _Z_ 0 ) _/_ (ℏΩ), where Ω _/_ (2 _π_ ) = 80 GHz. The

measured noise scales nonlinearly with optical power,
which we fit with _f_ ( _x_ ) = _ax_ [2] + _b_, where _a_ = 1 _._ 5 _·_
10 [7] photons/W [2] and _b_ = 23 photons. This suggests the
presence of excess noise in our measurements [12, 34].
Moreover, we plot the expected noise level in Figure 3
(b), assuming we are limited only by shot noise, with
the solid black and square markers. We observe that the
measured noise is about an order of magnitude higher
than would be expected in a quantum-limited setting.
For the theory plot we have assumed a responsivity of
_R_ = 0 _._ 05 A W _[−]_ [1] which we measured at 3.09 K. The
minimum and maximum measured 80 GHz noise power
is equivalent to _n_ [min] eff = 30 for 0 _._ 5 mW of optical power
and _n_ [max] eff = 1200 for 8 _._ 7 mW of optical power (see Appendix C.)


**IV.** **SUPERCONDUCTING**

**MILLIMETER-WAVE CIRCUITS**


We fabricated superconducting mm-wave circuits and
characterized them using the source. These circuits are
quarter-wave resonators made from 100 nm thick NbTiN,
sputtered onto a 195 µm thick sapphire substrate (STAR
Cryogenics). A microscope image of the resonators is
shown in Figure 4 (a). We pattern the device using photolithography and etch using a Chlorine-based reactive
ion etch. Figure 4 (b) and (c) show the final dimensions of the device chip and how it is packaged into a
WR10 rectangular waveguide, respectively. The copper
holder secures the chip so that the normal vector of the
NbTiN plane is parallel to the broad wall of the rectangular waveguide. This ensures that the fundamental
TE mode of the waveguide can sufficiently couple to the
dipole moment of the superconducting electrodes, driving the resonators. In these measurements, we used path
(2) shown in Figure 3 (c), with the DUT now being the
packaged chip.


DUT



7



Because the maximum output frequency of our signal
generator was 40 GHz (SG1), we used the second-order
sidebands of the modulated light to generate the frequencies necessary to characterize the cavities. In this scheme,
to cover the W-band (75 GHz – 110 GHz), the modulation frequencies must be between 18.75 GHz and 27.50
GHz. So, if we drive a null-biased EOM at Ω, we generate
sidebands _ω_ _c_ _±_ Ωand _ω_ _c_ _±_ 2Ω, where _ω_ _c_ is the laser carrier
frequency. This generates RF beat tones at the output
of the HSPD at Ω _,_ 2Ω _,_ 3Ω _,_ 4Ω, where the desired signal is
_f_ RF = 4Ω. Our system’s highest cutoff frequency is due
to the WR10 waveguide at 59 GHz. For the frequencies
of interest, Ωand 2Ωare always below the cutoff, so only
3Ωand 4Ωpropagate.
After the desired mm-wave frequency is generated, it
is guided to the device and down-converted to a fixed intermediate frequency _f_ IF, using the harmonic mixer, by
driving it at a local oscillator (LO) frequency, _f_ LO, as explained in Section III B. Because the IF frequency is fixed,
the relationship between the EO modulation frequency
and the LO frequency is _f_ IF = _f_ RF _−_ _Nf_ LO = 4Ω _−_ 8 _f_ LO .
To perform mm-wave spectroscopy, we adjust Ωand
_f_ LO accordingly (SG1 and SG2 frequencies, respectively).
Note that it is possible to do this process with only one
signal generator instead of two, by building an additional
RF amplification chain (see Appendix D). In selecting
the harmonic mixer drive frequency in this way, we ensure that the measured power spectral density has no
component from the 3Ωleakage.

Figure 4 (d) shows the result of the frequency domain
spectroscopy. We expect an asymmetric Lorentzian line
shape in these measurements due to mismatched input
and output impedances, as seen from the resonator [19].
We measure four different cavities with different electrode
lengths to vary the resonance frequency. Figure 4 (e)
shows a zoomed-in portion of the lowest frequency cavity
and a corresponding Lorentzian fit. From the fit, we can
deduce the external quality factor to be _Q_ e = 2 _·_ 10 [3] and
the internal quality factor to be _Q_ i = 6 _·_ 10 [4] .


**V.** **CONCLUSION**


Controlling large numbers of superconducting qubits
is rapidly becoming one of the major challenges in scaling up nascent quantum computers to the scales required
for fault-tolerant algorithms. Optical interconnects have
been proposed as a solution [12, 13], yet we find that
these approaches present an efficiency-noise trade-off that
make them challenge to use at millikelvin temperatures.
Moving to higher temperatures and higher frequencies
may alleviate some of these constraints. As a proof of
principle, we demonstrate and characterize a cryogenic
optically-driven mm-wave source. We used this source
to perform frequency domain spectroscopy of superconducting resonators in the W-band (75 - 110 GHz). Additionally, we measured the mm-wave power generated
and broadband noise characteristics of the source as a



(b) (c)



-30


82.335 82.34 82.345 82.35 82.355 82.36

Frequency (GHz)


FIG. 4. (a) Optical microscope image of the 100 nm thick
NbTiN cavities. The gap between the electrodes is 22 _µ_ m,
and the lengths of the electrodes from left to right are 275
_µ_ m, 265 _µ_ m, 255 _µ_ m, 245 _µ_ m. (b) A graphic indicating the
in-plane dimensions of the double-side polished sapphire substrate on which the cavities are fabricated. (c) A graphic of
the packaging of the full device. The sapphire die is glued inside of a custom holder, establishing a fin-line geometry. (d)
Frequency domain spectroscopy of all the cavities using the
optically-driven source. (e) Zoom in on the lowest frequency
mode, where _ω_ 0 _/_ 2 _π ≈_ 82.348 GHz and _Q ≈_ 2 _·_ 10 [3] . The inset
shows measurements taken while warming up the cryostat.
We observe a clear signature of a superconducting-to-normal
phase transition.


function of optical power in a 4 K environment. Operating the source with roughly 10 mW of modulated optical
power modulated, we were able to generate _∼_ 1 µW at
80 GHz with about 1500 photons of added noise. We
also observed that the measured noise had a nonlinear
dependence with increasing optical power, indicating the
presence of excess noise, which we expect can be reduced



3 mm



(d)


(e)



0


-5


-10


-15


-20


-25


-30


0


-5


-10


-15


-20


-25







To MMW LNA From HSPD


Frequency (GHz)


8



by using a lower noise optical driving circuit.
Besides qubit control, these sources may be more suitable in other applications of quantum technologies, such
as serving as pumps to drive parametric processes in superconducting mm-wave circuits [17, 19], for frequency
conversion [35, 36], amplification [37], and quantum sensing [38].


**ACKNOWLEDGMENTS**


K.K.S.M. and W.J. would like to acknowledge Yudan
Guo and Nathan Lee for helpful discussions. A.S.-N.
acknowledges useful conversations with Florent Lecocq,
John Teufel, Scott Diddams, Frank Quinlan, Mohammad Mirhosseini, and Oskar Painter. K.K.S.M. gratefully acknowledges support from the Natural Sciences
and Engineering Research Council of Canada (NSERC).
Part of this work was performed at the Stanford Nano
Shared Facilities (SNSF) and Stanford Nanofabrication
Facility (SNF), supported by the National Science Foundation under award ECCS-2026822. Supported in part
by the Department of Energy Contract No. DEAC0276SF00515.


**Appendix A: Derivation of Qubit Gate Error Due to**
**Shot Noise**


In this section we sketch the relationship between qubit
gate error and shot noise, as discussed in Section II C. For
a general rotation about the _x_ -axis of the Bloch sphere,
we can write


_R_ ˆ _X_ ( _θ_ ) = cos( _θ/_ 2)ˆ **1** _−_ _i_ sin( _θ/_ 2)ˆ _σ_ _x_ _,_ (A1)


where **1** [ˆ] is the identity operator and ˆ _σ_ _x_ is the Pauli X
operator.
We are interested in what an imperfect _π_ -pulse would
do to the ground state _|_ 0 _⟩_ . If we let _θ_ = _π_ + _δθ_ with
_δθ/π ≪_ 1 and neglect _O_ ( _δθ_ [2] ) terms, we obtain the relation


ˆ
_R_ _X_ ( _π_ + _δθ_ ) _|_ 0 _⟩≈−_ [1] (A2)

2 _[δθ][ |]_ [0] _[⟩−]_ _[i][ |]_ [1] _[⟩]_ _[.]_


So the error probability is,



we can write the rotation angle as



_θ_ ( _t_ ) = Ω [˜] _V_ 0



_t_

_f_ ( _t_ _[′]_ )d _t_ _[′]_ _,_ (A4)

� 0



where Ω [˜] R = ( _C_ xy _/C_ Σ ) _Q_ zp denotes the Rabi frequency
per volt and _V_ ( _t_ ) = _V_ 0 _f_ ( _t_ ), where _V_ 0 is the drive voltage and _f_ ( _t_ ) is a dimensionless envelope function. Here
_C_ xy and _C_ Σ are the capacitance of the qubit to the microwave drive line and total capacitance, respectively.
Also, _Q_ zp = �ℏ _/_ (2 _Z_ q ), where _Z_ q = 1 _/_ ( _ω_ qubit _C_ Σ ) is the

impedance of the transmon.
Now, suppose the pulse is generated by modulating coherent optical light impinging on a photodiode,
mounted in the dilution refrigerator. Then, we can
write _V_ 0 = _Z_ 0 _I_ PD = _Z_ 0 _RP_ 0 = _Z_ 0 _Gη_ q _R_ q _P_ 0 =
_Z_ 0 _Gη_ q _R_ q ℏ _ω_ opt _N_ tot,opt _/_ ∆ _t_ gate, where _Z_ 0 is the characteristic impedance of the environment of which the photodiode is coupled and _N_ tot,opt is the total number of
optical photons in the pulse. Here we assume the envelope function is rectangular with unit height and width
∆ _t_ gate . The gate angle can be written as,


_θ_ = Ω [˜] R _Z_ 0 _R_ ℏ _ω_ opt _· N_ tot,opt _._ (A5)


Because we are utilizing a coherent optical drive we know
that _δN_ tot,opt = ~~�~~ _N_ tot,opt



_δθ_ = �˜Ω R _Z_ 0 _R_ ℏ _ω_ opt � _·_ �



_N_ tot,opt _._ (A6)



In the case of a _π_ -pulse, the target angle is _θ_ = _π_, implying _π/N_ tot,opt = Ω [˜] R _Z_ 0 _R_ ℏ _ω_ opt . So we have,


_π_
_δθ_ = (A7)
~~�~~ _N_ tot,opt


Therefore using Equation A3 the probability of an error occurring after a _π_ -pulse using optically driven techniques is,



_π_
_P_ error =
� 2



2 1
_._ (A8)
� _N_ tot,opt



To plot Figure 1 we used _C_ xy = 0 _._ 3 fF, _C_ Σ = 200 fF,
_ω_ qubit _/_ (2 _π_ ) = 5 GHz, and ∆ _t_ gate = 50 ns. These numbers
give Ω [˜] R _/_ (2 _π_ ) = 1 _._ 303 THz V _[−]_ [1] .


**Appendix B: Cryogenic Calibration of W-band**
**Detector**


In order to measure the power output of our opticallydriven source, benchmarked a mm-wave diode power
detector at cryogenic temperatures. We purchased a
GaAs zero-bias diode detector from Pacific Millimeterwave Products and characterized its sensitivity at 298 K
and at 5 K. The sensitivity at cryogenic temperatures
was characterized in three steps: (1) Assume the room
temperature sensitivity of the detector and measure the



_δθ_
_P_ error = � 2



2
_._ (A3)
�



This error probability is the probability that we measure
_|_ 0 _⟩_ given that we prepared _|_ 1 _⟩_ and is equal to the probability that we measure _|_ 1 _⟩_ given that we prepared _|_ 0 _⟩_ .
Now consider, the two-level system driven by an electric field or voltage _V_ ( _t_ ), like in the case of a transmon
qubit coupled to an XY drive line. By selecting the microwave drive frequency and phase carefully, we can coherently control the qubit so that we can generate rotations about the _x_ -axis of angle _θ_ [22, 39]. In this case,


power of our mm-wave frequency extender (2) Measure
the insertion loss of the test setup at 298 K and at 5 K
(3) Put the detector at a known location in the setup and
measure the sensitivity at 5 K.
The detector’s datasheet tells us the sensitivity as
a function of frequency and the square-law saturation
power. At 298 K, we measured the power of our mm-wave
frequency extender as a function of frequency. Additionally, we varied the attenuation level going to the detector
using a variable WR10 attenuator at each frequency. Figure 5 (a) shows the result of this measurement. The light
blue data shows the power at the extender output port
after removing the effect of the attenuation. The black
line shows a typical frequency extender response.


(a)



120


100


80


60


40


20





(b)



0
75 80 85 90 95 100 105 110



14000


12000


10000


8000


6000


4000


2000





0

75 80 85 90 95 100 105 110

Frequency (GHz)


FIG. 5. (a) Output power of the VDI WR15 VNAX
as a function of frequency, measured by the mm-wave detector from Pacific Millimeter Products (PMP). The blue
points show the measured power, while the black line shows
a typical output power spectrum from a generic data sheet
(VDI). (b) Sensitivity of the zero-bias GaAs diode detector
at _T_ = 294 K (red) and _T_ = 5 _._ 1 K (blue). The black line
shows the datasheet for the detector’s sensitivity from PMP.


We built a symmetric rectangular waveguide setup so
that we can measure the insertion loss as a function of
temperature. By “symmetric”, we mean that we use the
same components at the input and output of the measurement chain. Then, at the symmetric point, we assume half of the measured insertion loss has been ac
cumulated. We built this setup in a Montana Instruments cryostat. After characterizing the insertion loss,
we install the mm-wave detector at the symmetric point.
Then, we perform the power and frequency measurements as before. Figure 5 (b) shows the result of these
measurements. The blue data is the sensitivity measured
at base temperature. The red data shows the measured
sensitivity at room temperature, and the light grey line
is the data sheet sensitivity.
In the main text, we use the sensitivity at 80 GHz, _S_ =
4649 _±_ 673 mV mW _[−]_ [1] to deduce the output power generated by the optically-driven source. Note this method
only works if we are beating the first-order sidebands



9


because the mm-wave spectrum has no other frequency
components.


**Appendix C: Harmonic Mixer Gain and Noise**
**Figure Estimates**


As depicted in Figure 3 (a) the detection chain
includes a cryogenic low noise mm-wave amplifier
(LNF-LNC65 ~~1~~ 15WB), a harmonic mixer (MI-WAVE
920W/387), and a cryogenic microwave low noise amplifier (LNF-LNC0.2 ~~3~~ B). The amplifiers’ respective data
sheet values are tabulated in Table II.


TABLE II. Cryogenic gain and noise figure for the mm-wave
and microwave low noise amplifiers.


P/N _f_ (GHz) _G_ (dB) _F_ (dB)
LNF-LNC0.2 ~~3~~ B 0.5 31 0.03

LNF-LNC65 ~~1~~ 15WB 80 22 _._ 5 0.3


We note that microwave power and the mm-wave
power are directly proportional, _P_ 500 MHz = _G_ tot _P_ 80 GHz .
We measure _G_ tot = 0 _._ 53 or _−_ 2 _._ 76 dB. Therefore,
the harmonic figure’s conversion gain is no more than
_G_ tot _/_ ( _G_ mm-wave _G_ _µ_ w ) = 2 _._ 29 _·_ 10 _[−]_ [6] or _−_ 56 _._ 3 dB.
Using the Friis formula for cascaded noise we write the
total noise figure of the detection chain,



To estimate the mixer’s noise factor, we need to calculate
the total noise figure of the detection chain _i.e. F_ tot =
SNR in _/_ SNR out . In experiment, we determined SNR out
by recording the noise and signal power on the RSA. For
_P_ 0 _≈_ 1 mW, we obtain SNR out 12 _._ 6 or 11 _._ 0 dB.
The input SNR is determined by the input signal power
and the total input noise power. We assume the input
noise power is composed of 4 K Johnson-Nyquist noise
and shot noise. For _P_ 0 _≈_ 1 mW, the shot-noise power is
0 _._ 0167 nW, and the thermal noise power is 0 _._ 00116 nW,
where we used the bandwidth 80 _._ 0 GHz _−_ 59 _._ 0 GHz =
21 _._ 0 GHz, defined by the lower cut-off frequency of the
WR10 rectangular waveguide and by the 3 dB bandwidth
of the HSPD. The signal power is _P_ 80 GHz = 14 _._ 97 nW.



_F_ tot = _F_ mmw + _[F]_ [mixer] _G_ mmw _[ −]_ [1] + _G_ mmw _F_ µw _−G_ mixer 1 _,_



where _F_ denotes the noise factor of each respective
component and _G_ is the gain. Noise factor is defined
as the ratio of the input SNR and the output SNR,
_F_ = SNR in _/_ SNR out . For us, the input of the detection
chain is the output port of the HSPD and the output
of the detection chain is the input of the RSA. The data
sheet provides values for the gain and noise factor of each
of the cryogenic low noise amplifiers, so we can solve for
the mixer’s noise factor,



_F_ mixer = 1 + _G_ mmw ( _F_ tot _−_ _F_ mmw ) _−_ _[F]_ [µ][w] _[ −]_ [1] _._

_G_ mixer


10



Therefore, the input SNR is SNR in = 838 or 29 _._ 2 dB,
and the total noise factor is _F_ tot = 76 _._ 2 or 18 _._ 8 dB. Finally, we compute the mixer’s noise factor using the Friisformula, as _≈_ 41 dB. �


**Appendix D: Same LO, fixed IF (SLFI)**
**Measurement**


In the main text, we explained the readout chain for
the noise measurement and the superconducting cavity
measurement. In those measurements, we used two different signal generators, SG1 and SG2 (see Figure 8).
One signal generator is to drive the electro-optic modulator, and the other is to drive the harmonic mixer. In
this section, we describe how to use just one signal generator for both the mm-wave generation and readout; we
are calling this SLFI: same LO, fixed IF, alluding to the
fact that the same local oscillator (LO) is being used
for the signal up-conversion and down-conversion so that
the intermediate frequency (IF) is fixed. This can also
be seen as a type of superheterodyne scheme.
We built an up-conversion setup to control the optical
sidebands generated by the modulator. The local oscillator (LO) signal is generated by an analog signal generator (Keysight E8257D 250 kHz - 40 GHz) at frequency
_f_ LO _∼_ 10 GHz. The LO is split to feed both an IQ mixer
(Marki microwave IQ0618) and the harmonic mixer for
down-conversion (MI-WAVE 920W/387). We use IF signals at _f_ IF = 50 MHz from an arbitrary waveform generator (Rigol DG4102, 100 MHz) as the IQ input with
optimized phase and amplitude such that the RF output
of the IQ mixer is dominated by a single up-converted
sideband. The RF signal at _f_ RF = _f_ LO + _f_ IF is then
amplified (Mini-Circuits, ZX60-06183LN+), frequencydoubled (Mini-Circuits, ZXF90-2-44-K+), and amplified
(Mini-Circuits, ZX60-24-S+) again before the electrooptic modulator. The electro-optic modulator (Fujitsu,
FTM7961EX) operates in the null-biased mode, where
we are using the second-order sidebands to generate the
mm-wave signal. This null-biased setting is controlled by
a modulator bias controller (PlugTech MBC-IQ-03). A
99:1 beam splitter after the modulator provides feedback
for the bias controller. The output of the beam splitter
is amplified by an erbium-doped fiber amplifier (EDFA,
FiberPrime EDFA-C-26G-S) before entering the dilution
refrigerator.
Because of the frequency limits of the microwave components, we used the second-order sidebands from the
modulator to generate the mm-wave signal used for the
device characterization. As a result, the mm-wave frequency _f_ mmw = 8 _f_ RF . The output noise is sent through a
circulator (Microharmonics, FR100C), a mm-wave cryogenic low noise amplifier (Low Noise Factory, LNFLNC65 ~~1~~ 15WB), and to the harmonic mixer. We use the
same LO for the down-conversion at harmonic number
8. The resulting IF signal at the output of the harmonic
mixer is _f_ o = 8 _f_ IF = 400 MHz. We record the output sig



|Col1|Col2|
|---|---|
|||
|||



-50

82.25 82.3 82.35 82.4 82.45

Frequency (GHz)


FIG. 6. (a) Schematic of the SLFI setup. Note most of
the setup is similar to what is shown in Figure 8, with the
exception of the driver block. The purpose of the driver block
is to use the same source to drive the EOM and the downconverting harmonic mixer. (b) A measurement of the same
superconducting cavity is shown in Figure 4 (e), except with
the SLFI setup.


nal power using a spectrum analyzer (Rohde & Schwarz
FSW). As we sweep the LO frequency, the mm-wave frequency sweeps across the mm-wave resonators without
affecting the output signal frequency.


**Appendix E: Dilution Fridge Stage Heating**


In Sections II and III, we describe operating the source
in a dilution refrigerator. Below, we show a plot of the dilution fridge (Bluefors LD-250) stage temperatures while
we were conducting the base temperature power sweeps,
shown in Figure 3 (a) (blue data). We observe no stage
heating correlated with our measurements. We do not

























1 K



(b)


(c)



0


-10


-20


-30


-40



Driver


















observe fluctuations in the MXC temperature because
the thermometer reading stayed below its 7 mK threshold.



(a)


(b)


(c)



4


3


2


1


0


3.11


3.1


3.09


3.08


3.07


1.005


1







12:30 12:45 13:00 13:15

Time (HH:MM) Oct 03, 2023





12:30 12:45 13:00 13:15

Time (HH:MM) Oct 03, 2023



0.995


0.99


0.985


0.98


12:30 12:45 13:00 13:15

Time (HH:MM) Oct 03, 2023


FIG. 7. (a) Temperatures of the stages in the dilution refrigerator while conducting source power sweeps. The MXC
value did not change throughout the measurement, indicating
that the MXC temperature reading did not go above 7 mK.
(b) Zoomed-in data of the 4 K stage. (c) Zoomed-in data of
the Still stage.


**Appendix F: High-Speed Photodiode**
**Characterization**


As the HSPD (II-V XPDV2120R-VF-FA) is a critical component in our optically-driven mm-wave source,
we built an experimental setup to benchmark its properties. Figure 8 (a) shows a schematic of the setup. At
room temperature, two lasers were combined at a 50:50
beam splitter and then sent to the HSPD. The output of
the HSPD was routed to one of two mm-wave receivers



11


via a 1.85 mm coaxial cable. Subsequently, the receiver
down-converted the mm-wave signal to approximately 3
GHz. We then recorded the power spectral density using
a real-time spectrum analyzer (RSA, Rhode & Schwarz)
as a function of the laser detuning (which changes the RF
frequency). The results of this measurement are shown
in Figure 8 (c). We found the 3-dB bandwidth to be
_f_ 3dB _≈_ 75 GHz.

Figure 8 (b) shows a diagram of the two mm-wave receivers we used. One uses a V-band frequency extension
module (Virginia Diodes, WR15-VNAX), and the other
uses a W-band harmonic mixer (MI-WAVE 920W/387).
We built these two receivers because we were interested
in comparing their performance at room temperature
before mounting one of them in the dilution refrigerator. Figure 8 (c) shows that these two receivers agree
relatively well at room temperature. However, the harmonic mixer’s conversion loss varies with frequency, leading to inconsistent output power. Due to the harmonic
mixer’s lower power consumption and smaller size (no
DC bias, 3 in x 3 in x 1 in), we selected it to be mounted
in the dilution refrigerator for cryogenic measurements
(Section III B, Section IV) [40].
To investigate the HSPD’s responsivity as a function of
temperature, we mounted it inside a 4 K cryostat (Montana Instruments). To simplify the cryogenic setup, we
measured beat frequencies in the microwave frequency
range directly on the RSA to stay well within the photodiode’s bandwidth, as indicated in Figure 8 (a). Figure 8
(d) shows the measurement of DC and RF responsivity
as a function of temperature. We performed an optical
power sweep for each data point by varying a voltagecontrolled optical attenuator (VOA). We recorded the
DC photocurrent and RF power spectral density at each
attenuation setting and temperature. The DC and RF
responsivities show 10 dB extra insertion loss in a 4 K
environment. Notably, this insertion loss is recoverable
as the responsivity curves show no signs of hysteresis, denoted by the _warmup_ and _cooldown_ labels in Figure 8 (d).
This indicates that there is no permanent damage due to
the temperature cycling. We attribute the responsivity
drop to extra insertion loss due to the thermal contraction and expansion effect at the optical-fiber-photodiode
interface [5].


12



(a)


(b)



���















































0


-2


-4


-6


-8


-10


-12



(c)



0


-10


-20


-30



(d)







40 50 60 70 80 90 100

Frequency (GHz)



0 50 100 150 200 250 300

Temperature (K)



FIG. 8. (a) Schematic of the room-temperature high-speed photodiode measurement setup. The blue lines indicate the optical
signal path, the black single lines denote the mm-wave signal path connected by 1.85 mm coaxial cables, the double black lines
show mm-wave paths connected by rectangular waveguides, and the red lines indicate the microwave signal path. Note two
output paths are coming from the HSPD. The mm-wave signal path is used at room temperature, and the microwave signal
path is used when the HSPD is mounted in the cryostat at 4 K. (b) The mm-wave receiver is subdivided into two sections,
highlighted in blue and red, corresponding to blue and red data in Figure 8 (c). On the left, the mm-wave receiver uses
a Virginia Diodes WR15-VNAX to mix down the signal. On the right, the receiver uses an MI-WAVE 920W/387 W-band
Harmonic Mixer. (c) Magnitude response of the photodiode as a function of frequency at room temperature. The data are
normalized to the maximum measured power. We see a drop in the response at the lower frequencies due to the banded nature
of the WR15 VNAX. At higher frequencies, we see a roll-off due to a combination of the HSPD’s bandwidth, mixing electronics’
response, and insertion loss of coaxial cables. (d) DC and RF responsivity, normalized to their respective room temperature
values as a function of temperature.


[1] J. Capmany and D. Novak, Microwave photonics combines two worlds, Nature photonics **1**, 319 (2007).

[2] Payne and Shillue, Photonic techniques for local oscillator generation and distribution in millimeter-wave radio
astronomy, in _2002 International Topical Meeting on Mi-_
_crowave Photonics_ (IEEE, 2002) pp. 9–12.

[3] M. Bagnell, J. Davila-Rodriguez, and P. J. Delfyett,
Millimeter-wave generation in an optoelectronic oscillator using an ultrahigh finesse etalon as a photonic filter,
Journal of lightwave technology **32**, 1063 (2013).

[4] Y. Niu, Y. Li, D. Jin, L. Su, and A. V. Vasilakos, A
survey of millimeter wave communications (mmwave) for
5g: opportunities and challenges, Wireless Networks **21**,
2657 (2015).

[5] E. Bardalen, B. Karlsen, H. Malmbekk, M. N. Akram,
and P. Ohlckers, Evaluation of InGaAs/InP photodiode
for high-speed operation at 4 K, International Journal of
Metrology and Quality Engineering **9**, 13 (2018).

[6] M. Burla, C. Hoessbacher, W. Heni, C. Haffner, Y. Fedoryshyn, D. Werner, T. Watanabe, H. Massler, D. L.
Elder, L. R. Dalton, _et al._, 500 GHz plasmonic machzehnder modulator enabling sub-THz microwave photonics, Apl Photonics **4** (2019).

[7] D. A. Miller, Attojoule optoelectronics for low-energy
information processing and communications, Journal of
Lightwave Technology **35**, 346 (2017).

[8] D. Marpaung, J. Yao, and J. Capmany, Integrated microwave photonics, Nature photonics **13**, 80 (2019).

[9] S. Zhu, Y. Zhang, J. Feng, Y. Wang, K. Zhai, H. Feng,
E. Y. B. Pun, N. H. Zhu, and C. Wang, _Integrated_
_lithium niobate photonic millimeter-wave radar_, Tech.
Rep. (2023).

[10] I. Kudelin, W. Groman, Q.-X. Ji, J. Guo, M. L. Kelleher, D. Lee, T. Nakamura, C. A. McLemore, P. Shirmohammadi, S. Hanifi, _et al._, Photonic chip-based low-noise
microwave oscillator, Nature, 1 (2024).

[11] S. Sun, B. Wang, K. Liu, M. W. Harrington,
F. Tabatabaei, R. Liu, J. Wang, S. Hanifi, J. S. Morgan,
M. Jahanbozorgi, _et al._, Integrated optical frequency division for microwave and mmwave generation, Nature, 1
(2024).

[12] F. Lecocq, F. Quinlan, K. Cicak, J. Aumentado, S. Diddams, and J. Teufel, Control and readout of a superconducting qubit using a photonic link, Nature **591**, 575
(2021).

[13] N. Li, Y.-H. Li, D.-J. Fan, L.-C. Han, Y. Xu, J. Lin,
C. Guo, D.-D. Li, M. Gong, S.-K. Liao, _et al._, Optical
transmission of microwave control signal towards largescale superconducting quantum computing, Optics Express **32**, 3989 (2024).

[14] F. Faramarzi, P. Day, J. Glasby, S. Sypkens, M. Colangelo, R. Chamberlin, M. Mirhosseini, K. Schmidt, K. K.
Berggren, and P. Mauskopf, Initial design of a w-band
superconducting kinetic inductance qubit, IEEE Transactions on Applied Superconductivity **31**, 1 (2021).

[15] A. Anferov, K.-H. Lee, F. Zhao, J. Simon, and D. I.
Schuster, Improved coherence in optically defined niobium trilayer-junction qubits, Physical Review Applied
**21**, 024047 (2024).

[16] A. Anferov, S. P. Harvey, F. Wan, J. Simon, and D. I.
Schuster, _Superconducting Qubits Above 20 GHz Operat-_



13


_ing over 200 mK_, Tech. Rep. (2024).

[17] H. Stokowski, M. Pechal, E. Snively, K. K. Multani,
P. B. Welander, J. Witmer, E. A. Nanni, and A. H.
Safavi-Naeini, Towards millimeter-wave based quantum
networks, in _2019 44th International Conference on In-_
_frared, Millimeter, and Terahertz Waves (IRMMW-THz)_
(IEEE, 2019) pp. 1–2.

[18] K. K. Multani, H. Stokowski, E. Snively, R. Patel,
W. Jiang, N. Lee, P. B. Welander, E. A. Nanni, and
A. H. Safavi-Naeini, Development of a millimeter-wave
transducer for quantum networks, in _2020 45th Interna-_
_tional Conference on Infrared, Millimeter, and Terahertz_
_Waves (IRMMW-THz)_ (IEEE, 2020) pp. 1–2.

[19] A. Anferov, A. Suleymanzade, A. Oriani, J. Simon, and
D. I. Schuster, Millimeter-wave four-wave mixing via kinetic inductance for quantum devices, Physical Review
Applied **13**, 024056 (2020).

[20] Y. Zhang, V. Borzenets, N. Dubash, T. Reynolds,
Y. Wey, and J. Bowers, Cryogenic performance of a highspeed gainas/inp p-i-n photodiode, Journal of Lightwave
Technology **15**, 529 (1997).

[21] P. Huggard, A. Fontana, B. Ellison, Y. Bortolotti,
B. Lazareff, and A. Navarrini, Photonic local oscillator
operating at 77 K for a 2 mm band sis astronomical heterodyne receiver array, in _2007 Joint 32nd International_
_Conference on Infrared and Millimeter Waves and the_
_15th International Conference on Terahertz Electronics_
(IEEE, 2007) pp. 710–711.

[22] P. Krantz, M. Kjaergaard, F. Yan, T. P. Orlando, S. Gustavsson, and W. D. Oliver, A quantum engineer’s guide
to superconducting qubits, Applied Physics Reviews **6**,
021318 (2019).

[23] A. A. Clerk, M. H. Devoret, S. M. Girvin, F. Marquardt, and R. J. Schoelkopf, Introduction to quantum
noise, measurement, and amplification, Reviews of Modern Physics **82**, 1155 (2010).

[24] S. Krinner, S. Storz, P. Kurpiers, P. Magnard, J. Heinsoo, R. Keller, J. Luetolf, C. Eichler, and A. Wallraff,
Engineering cryogenic setups for 100-qubit scale superconducting circuit systems, EPJ Quantum Technology
**6**, 2 (2019).

[25] S. Meesala, S. Wood, D. Lake, P. Chiappina, C. Zhong,
A. D. Beyer, M. D. Shaw, L. Jiang, and O. Painter, Nonclassical microwave–optical photon pair generation with
a chip-scale transducer, Nature Physics, 1 (2024).

[26] W. Jiang, F. M. Mayor, S. Malik, R. Van Laer, T. P.
McKenna, R. N. Patel, J. D. Witmer, and A. H. SafaviNaeini, Optically heralded microwave photon addition,
Nature Physics **19**, 1423 (2023).

[27] R. Delaney, M. Urmey, S. Mittal, B. Brubaker,
J. Kindem, P. Burns, C. Regal, and K. Lehnert, Superconducting-qubit readout via low-backaction
electro-optic transduction, Nature **606**, 489 (2022).

[28] X. Han, W. Fu, C.-L. Zou, L. Jiang, and H. X. Tang,
Microwave-optical quantum frequency conversion, Optica **8**, 1050 (2021).

[29] N. J. Lambert, A. Rueda, F. Sedlmeir, and H. G. Schwefel, Coherent conversion between microwave and optical
photons—an overview of physical implementations, Advanced Quantum Technologies **3**, 1900077 (2020).

[30] B. M. Brubaker, J. M. Kindem, M. D. Urmey, S. Mit

14



tal, R. D. Delaney, P. S. Burns, M. R. Vissers, K. W.
Lehnert, and C. A. Regal, Optomechanical ground-state
cooling in a continuous and efficient electro-optic transducer, Physical Review X **12**, 021062 (2022).

[31] H.-T. Tu, K.-Y. Liao, Z.-X. Zhang, X.-H. Liu, S.-Y.
Zheng, S.-Z. Yang, X.-D. Zhang, H. Yan, and S.-L. Zhu,
High-efficiency coherent microwave-to-optics conversion
via off-resonant scattering, Nature Photonics **16**, 291
(2022).

[32] R. Sahu, W. Hease, A. Rueda, G. Arnold, L. Qiu,
and J. M. Fink, Quantum-enabled operation of a
microwave-optical interface, Nature communications **13**,
1276 (2022).

[33] P. Wikus and T. O. Niinikoski, Theoretical models for
the cooling power and base temperature of dilution refrigerators, Journal of Low Temperature Physics **158**, 901
(2010).

[34] A. W. Setiawan Putra, M. Yamada, H. Tsuda, and
S. Ambran, Theoretical analysis of noise in erbium doped
fiber amplifier, IEEE Journal of Quantum Electronics **53**,
1 (2017).

[35] M. Pechal and A. H. Safavi-Naeini, Millimeter-wave interconnects for microwave-frequency quantum machines,
Physical Review A **96**, 042305 (2017).

[36] A. Kumar, A. Suleymanzade, M. Stone, L. Taneja,
A. Anferov, D. I. Schuster, and J. Simon, Quantumenabled millimetre wave to optical transduction using
neutral atoms, Nature **615**, 614 (2023).

[37] B.-K. Tan, N. Klimovich, R. Stephenson, F. Faramarzi, and P. Day, Operation of kinetic-inductance travelling wave parametric amplifiers at millimetre wavelengths, Superconductor Science and Technology **37**,
035006 (2024).

[38] A. Vaartjes, A. Kringhøj, W. Vine, T. Day, A. Morello,
and J. J. Pla, _Strong Microwave Squeezing Above 1 Tesla_
_and 1 Kelvin_, Tech. Rep. (2023).

[39] A. Blais, R.-S. Huang, A. Wallraff, S. M. Girvin, and
R. J. Schoelkopf, Cavity quantum electrodynamics for
superconducting electrical circuits: An architecture for
quantum computation, Phys. Rev. A **69**, 062320 (2004).

[40] In comparison, the frequency extender has a larger footprint and higher power demand (9 V/45 W, 3 in x 13 in
x 3 in).


