IEEE TRANSACTIONS ON MOLECULAR, BIOLOGICAL, AND MULTI-SCALE COMMUNICATIONS, VOL. -, NO. -, - 2020 1

# All-Optical Cochlear Implants


Stylianos E. Trevlakis, _Student Member, IEEE,_ Alexandros–Apostolos A. Boulogeorgos, _Senior Member, IEEE,_
Nestor D. Chatzidiamantis, _Member, IEEE,_ and George K. Karagiannidis, _Fellow, IEEE_



_**Abstract**_ **—In the present work, we introduce a novel cochlear**
**implant (CI) architecture, namely all-optical CI (AOCI), which**
**directly converts acoustic to optical signals capable of stimulating**
**the cochlear neurons. First, we describe the building-blocks (BBs)**
**of the AOCI, and explain their functionalities as well as their**
**interconnections. Next, we present a comprehensive system model**
**that incorporates the technical characteristics and constraints of**
**each BB, the transdermal-optical-channel particularities, i.e. op-**
**tical path-loss and external-implanted device stochastic pointing-**
**errors, and the cochlear neurons biological properties. Addition-**
**ally, in order to prove the feasibility of the AOCI architecture,**
**we conduct a link-budget analysis that outputs novel closed-form**
**expressions for the instantaneous and average photon flux that**
**is emitted on the cochlear neurons. Likewise, we define three**
**new key-performance-indicators (KPIs), namely probability of**
**hearing, probability of false-hearing, and probability of neural**
**damage. The proposed theoretical framework is verified through**
**respective simulations, which not only quantify the efficiency of**
**the proposed architecture, but also reveal an equilibrium between**
**the optical transmission power and the patient’s safety, as well**
**as the AOCI BBs specifications. Finally, it is highlighted that the**
**AOCI approach is greener and safer than the conventional CIs.**


_**Index Terms**_ **—Average photon flux, biomedical communica-**
**tions, cochlear implants, feasibility study, link-budget, optoge-**
**netics, transdermal optical communications.**


N OMENCLATURE


ABR Auditory brainstem response
AOCI All-optical cochlear implant
CCI Conventional cochlear implant
CI Cochlear implant
CL Coupling lens
DSP Digital signal processing
FBG Fiber Bragg grating
GL Guided lens

KPI Key performance indicator
LD Laser diode

LED Light emitted diode
LS Light source
MEM Microelectromechanical

MPE Maximum permissible exposure
OF Optical fiber
PDF Probability density function
PMF Probability mass function
RF Radio frequency
SNR Signa-to-noise-ratio
TOL Transdermal optical link


The authors are with the Department of Electrical and Computer Engineering, Aristotle University of Thessaloniki, Thessaloniki, 54124 Greece. e-mails:
_{_ trevlakis, nestoras, geokarag _}_ @auth.gr, al.boulogeorgos@ieee.org.
Alexandros–Apostolos A. Boulogeorgos is also with the Department of
Digital Systems, University of Piraeus, Piraeus 18534, Greece.
The work of S. E. Trevlakis was supported by the Hellenic Foundation for
Research and Innovation (H.F.R.I.) in the context of the ‘2nd Proclamation
of Scholarships from ELIDEK for PhD Candidates’ (G.A. No. 16788).
Manuscript received -, 2020; revised -, 2020.



I. I NTRODUCTION


Over half a million patients worldwide, suffering from mildto-severe hearing loss, regain their speech perception with the
aid of cochlear implants (CIs) [1]. Conventional CIs (CCIs)
consist of an external device that converts the audio into radio

frequency (RF) signals and emits them to an implanted device.
The latter processes the received signals in order to convert
them into electrical ones, which stimulate the acoustic nerve.
The main bottlenecks of the CCIs are twofold: (i) The poor
coding of spectral information due to the wide spread of
electric current from each electrode, which results in broad
excitation of the cochlear neurons; and (ii) The bandwidth
scarcity on the RF spectrum that significantly constraints the
achievable data rate; hence, the faithful reproduction of the
neural stimulus [2]–[5].


_A. State Of The Art and Motivation_


In order to surpass the electrical stimulation constraints,
a great amount of research effort has been directed toward
alternative neural stimulation mechanics. One of the most

promising concepts is the excitation of the neurons via optical signals [1], [6]–[10]. This approach is widely known
as optogenetic stimulation and utilizes optical radiation in
the wavelengths from 450 to 600 nm. Optogenetic interfaces
are characterized by increased spatial resolution in comparison with electrical ones, and present higher tolerance for
unwanted stimulation artifacts that interfere with the desir
able stimulation [11]. Aspired by this, in [6], the authors
experimentally verified that optogenetic cochlear stimulation
achieves increased temporal fidelity with low-light intensities.
This reveals that optogenetics can be used to develop CIs
with improved restorative capabilities. Likewise, in [7]–[9],
the narrow-light-spread in the cochlea was revealed, and it
was indicated that excitation can be achieved with optogenetic
stimulation with emitter intensities in the order of mW. Note

that, the CCI requires transmission power of approximately
40 mW [3]. Specifically, as reported in [9], optically evoked
auditory responses can be successfully measured with stimulations as low as 1 mW, while higher light-intensity will
result in increased amplitude and decreased latency. In [7]
and [9], it was proven that light in the range of 470 _−_ 640 nm
can be transmitted through optical fibers with diameter of
some decades of _µ_ m and cause neural stimulation. Moreover,
in [10], the authors explored the fundamental requirements for
developing a light delivery system for the cochlea and provided
practical implementations. Finally, in [1], the state-of-the-art
on the emerging concept of optogenetic stimulation of the auditory pathway was presented, while the need for engineering
novel multi-channel optical implants was highlighted.
In order to deal with the limitations of the RF band,
the optical wireless CI (OWCI) architecture was introduced


IEEE TRANSACTIONS ON MOLECULAR, BIOLOGICAL, AND MULTI-SCALE COMMUNICATIONS, VOL. -, NO. -, - 2020 2



and studied in [12]. In the same contribution, the authors
prove that OWCIs are capable of significantly improving
the reliability, spectral and power efficiency by replacing the
transdermal RF with an optical link. In addition, the OWCI
can achieve capacity in the order of Mbps with only few _µ_ W,
in contrast to the CCI, which requires at least few mW in
order to achieve the same capacity. Finally, the utilization
of the optical frequency band provides large amounts of
unexploited, non-standardized, almost-interference-free bandwidth with increased safety for the human organism. This
approach relied on several prior published works that had
experimentally proven the feasibility of the transdermal optical
link (TOL) [13]–[15]. In particular, in [13], TOLs were used
to establish transdermal high-data-rate links. In [14], the key
design parameters of transdermal OWC systems and their
interactions were identified, accompanied by several design
tradeoffs. In [15], Liu et al. evaluated the performance of
TOLs utilized for clinical neural recording purposes in terms
of data-rate and transmission power. In the same work, the
characteristics of the receiver were investigated with regard
to its size minimization and the signal-to-noise-ratio (SNR)
maximization. Despite the excellency in transmission data-rate
that OWCIs provide, they cannot fully counterbalance the poor
coding of spectral information in the acoustic nerve, since
they carry the constraints of the electrical stimulation units.
Likewise, their internal device has significant energy demands
that arise from the existence of its energy-consuming digital
signal processing (DSP) unit.
Based on the aforementioned research works and in combi
nation with opto-electronic advances, several optical fiber (OF)
designs were developed in order to output light in predetermined locations along the fiber body [16]–[20]. In more detail,
in [17], Nguyen et al. presented a multi-point, side-firing OF
capable of emitting light at multiple locations with power up to
25% of the total coupled light. Furthermore, in [18], Pisanello
et al. developed a single OF capable of delivering light to the
target area through multiple target windows, while, in [19],

[20], the influence of several design parameters (i.e. input
angle of light, numerical aperture) on the OF output light were
investigated. These OFs were proposed for neural stimulation
in several biomedical applications, including cochlear stimulation (see e.g. [1] and references therein).


_B. Contribution_


To sum up, the hitherto proposed architectures either counterbalance the nerve stimulation limitation or the RF scarcity
issue, but, none of them solves the combined problem. An
architecture that would convert the audio into optical signal
in the external device and transmit it directly to the cochlear
nerve, would not only counterbalance the aforementioned
challenges, but, it would also eliminate the necessity for an
energy consuming implanted DSP device. Aspired by this,
in this contribution, we propose an innovative architecture,
termed as all-optical CI (AOCI), which not only exploits the
characteristics of its predecessors but also is able to break
their barriers. While the proposed architecture takes advantage
of the beneficial particularities of the OWCI, it introduces
significant modifications. The most important one is that,



the AOCI is comprised only by passive components. As a
result, the internal device has no power demands, thus, the
proposed system is characterized by higher energy efficiency
and eliminates the need of designing sophisticated power
transfer approaches. Additionally, the utilization of light for
the excitation of the neuron of the cochlea provides higher
fidelity compared to electrical stimulations, due to the fact
that light is characterized by lower spread through the human
tissue. In more detail, the contribution is outlined below:


_•_ We introduce the AOCI architecture and explain its
building blocks (BBs) as well as their usage and functionalities.


_•_ We present a novel system model that accomodates
the particularities of each BB, such as the light source
(LS) divergence angle, the dimensions of the optical
components, the channel characteristics, such as its pathgain, and the pointing errors, as well as the biological
peculiarities of the human body, like the existence of
neural noise.


_•_ We study the AOCI feasibility and efficiency by providing
the theoretical framework that quantifies its performance
in terms of the average stimulation photon flux, with
regard to the LS emitted optical power as well as each
BBs specifications.

_•_ Finally, a side, yet important, contribution of this work
is that we extract a novel closed-form expression for
the instantaneous coupling efficiency in the presence of
stochastic pointing errors.


_C. Structure_


The remainder of this paper is organized as follows: Section II presents the architecture of the AOCI, followed by the
system model of the AOCI that is described in Section III. In
Section IV, we provide the analytic framework for accessing
the feasibility and efficiency of the AOCI. Respective numerical and simulation results, which illustrate the performance of
the AOCI and validate the theoretical framework, alongside
useful related discussions are provided in Section V. Finally,
closing remarks and a summary of the main findings of this
contribution are presented in Section VI.


_D. Notations_


_·_
Unless stated otherwise, _| · |_ denotes absolute value, exp( )
represents the exponential function, while log 10 ( _·_ ) stands
for the decadic logarithm. In addition, _P_ _r_ ( _A_ ) denotes the
probability of the event _A_, whereas erf( _·_ ) denotes the error
function. Also, _J_ _ν_ ( _·_ ) represents the Bessel function of the first
kind and the _ν_ -th order, while _I_ _ν_ ( _·_ ) represents the modified
Bessel function of the first kind and the _ν_ -th order. Finally,
Γ( _·_ ) is the Gamma function and Ψ 2 ( _·_ ) represents the fifth
Humbert hypergeometric series [21, eq. 7.2.4/10]. Finally,


_··_ : _·_ : _·_ : _··_ ; _·_ ; _·_ ; _·_ : _·_ ; _·_ ; _·_ ; _·_ ; _·_ ; _·_ : _·_ ; _·_ ; _·_ ; _·_ ;
_F_ [(4)] � _·_ : _·_ : _·_ : _··_ ; _·_ ; _·_ ; _·_ : _·_ ; _·_ ; _·_ ; _·_ ; _·_ ; _·_ : _·_ ; _·_ ; _·_ ; _·_ _[·][,][·][,][·][,][·]_ � is the generalized

quadruple hypergeometric function [22, eq. 16].


II. T HE AOCI A RCHITECTURE


As illustrated in Fig. 1, the AOCI architecture consists of
two devices; the external and the implanted. Much like the


IEEE TRANSACTIONS ON MOLECULAR, BIOLOGICAL, AND MULTI-SCALE COMMUNICATIONS, VOL. -, NO. -, - 2020 3





**Implanted device**





Fig. 1. The AOCI architecture.


conventional cochlear implant, the external device is fixed
on the outer surface of the skin, while the implanted one
is attached on the bone of the skull, right under the skin.
As a result, the total distance of the communication link is
the skin thickness, which is proven to be in the range of
2 _−_ 4 mm for the area of the skull [23]. However, in our
analysis we have considered a more pessimistic approach by
considering skin thickness values between 4 and 10 mm. The
role of the external device is to capture the acoustic signal with
a microphone, perform the necessary digital signal processing
and convert it into an optical one, which is suitable for the
stimulation of the acoustic nerve. Afterwards, it transmits
the optical signal to the implanted device. Notice that, the
main difference of the external unit of the AOCI with the

corresponding CCI is that the RF front-end is replaced with
a LS connected to its driver. This LS can be a light emitting
diode (LED) or a laser diode (LD). The implanted unit consists
of a guiding lens (GL), a microelectromechanical (MEM)
device, a coupling lens (CL) and an OF. The GL is used in
order to maximize the optical power captured by the implanted
device via guiding the light toward the MEM, which in turn
couples it into the OF via the CL. Finally, the coupled light
propagates through the OF and is emitted on the photosensitive
neurons of the cochlea. Next, we present in more detail the
functionalities of the main BBs of the implanted device.
MEM: Due to the unique nature of each human body (i.e.
different skin thickness and color, etc.), the need arises of
designing a flexible externally-operated light direction controlling system that is able to adjust AOCI to the human bodies
particularities. Any failure to align the optical beam properly
will result to loss of communication and, therefore, hearing
loss. The solution is provided through the utilization of the
MEM system, which have been greatly analyzed over the past
couple of decades, due to its reduced size, light-weight and
low-cost [24]–[26]. This system can be configured in order to
not only mitigate any imperfections during the implantation
process, but also customize its operation to the patient particularities. In the proposed architecture, the MEM is vital for
the functionality of the system, since it enables the appropriate
steering of the light beam toward the CL. In more detail, the
MEM is able to adjust its optical properties by applying the
appropriate electrical charge. The adjustment procedure can be



performed once during the implantation process, while under
stable operating state there is no need for any adjustment
performed by the MEM and thus, since no energy is required,
the MEM operates in a passive manner [27], [28].
CL: Light incident on the OF end with an angle greater than
the acceptance angle will not be coupled. To prevent this, the
CL is placed between the OF and the MEM to focus the signal
beam in the center of the OF. Thus, the CL plays a decisive
role in achieving the maximum achievable coupling efficiency.
The characteristics of the CL determine the optical power that
can be successfully coupled inside the OF. Note that, according
to [17], the maximum achievable coupling efficiency cannot
surpass 80%.
OF: Each region of the acoustic nerve is responsible for
the interpretation of a specific sound frequency in the audible spectrum. Consequently, the optical stimulations must be
guided toward specific photosensitive acoustic nerve regions.
This task can be accomplished by utilizing the OF architecture
that was proposed in [16]. The light propagates through the
single-mode OF and the optical beam output from the OF
behaves as a Gaussian beam [29]. It should be highlighted
that, modern conventional cochlear implants house up to 22
electrodes. However, due to the low spatial resolution of the
stimulation most patients perceive sound as if only 8 electrodes
are functioning [30]. In that respect, it has been proven that
at least 20 functional electrodes are needed for the patient
to successfully perceive speech in a noisy environment [31],
while this number rises to 32 in order to recognize music [32].
Since the objective of the AOCI is to achieve superior sound
perception, the number of output sites must exceed 32. To
satisfy the demand of emitting the optical signal inserted in the
OF in different locations, based on its wavelength, we employ
fiber Bragg gratings (FBGs), which are optical components
with a periodic variation of the refractive index along the
propagation direction in the core of the OF [33], [34]. FBGs
are low-complexity structures, have low-insertion-loss, highwavelength-selectivity and are fully compatible with singlemode OFs. Moreover, recent technological advances enabled
the construction of tilted FBGs, which filter the incident light
and allow only certain wavelengths to pass through, while
changing the direction of the light beam according to its tilted
nature [35], [36].


III. S YSTEM MODEL


Let us assume that the optical signal, _x_, is emitted through
a transdermal wireless channel. Thus, the received signal at
the implanted device can be expressed as


_y_ 1 = _h_ _t_ _x,_ (1)


where _h_ _t_ represents the optical channel coefficient [12]


_h_ _t_ = _h_ _l_ _h_ _p_ _._ (2)


In (2), _h_ _l_ and _h_ _p_ denote the deterministic channel coefficient,
due to the propagation and the stochastic process that models
the geometric spread, due to pointing error, respectively. The
deterministic term of _h_ _t_ can be expressed as


_h_ _l_ = exp ( _−_ ( _µ_ _α_ + _µ_ _s_ ) _δ_ ) _,_ (3)


IEEE TRANSACTIONS ON MOLECULAR, BIOLOGICAL, AND MULTI-SCALE COMMUNICATIONS, VOL. -, NO. -, - 2020 4



where _µ_ _α_ represents the attenuation coefficient, _µ_ _s_ is the
scattering coefficient and _δ_ is the total skin thickness. The
skin attenuation and scattering coefficients can be derived
from [37]–[43] and they depends on the wavelength of the
optical beam. We highlight that the external device is in
contact with the outer side of the skin, while the internal
device is implanted on the bone of the skull. Thus, the distance
between external and the internal device of the system can
be approximated by _δ_ . Also, it can be observed from (3)
that the signal attenuation due to scattering increases with
the skin thickness. However, the pointing requirement is not
affected substantially due to the limited thickness of the skin,
i.e. 4 _−_ 10 mm, and the necessary directivity of the optical
beam captured by the implanted device.
Next, by assuming spatial intensity of beam waist, _w_ _δ_, on
the implant’s plane at distance _δ_ from the LS with divergence
angle, _θ_, and circular aperture of radius _β_, the stochastic term
of the channel coefficient can be approximated as



The optical signal reflected by the MEM is captured by the
CL and forwarded inside the OF. The signal coupled into the
OF can be written as


_y_ 3 = _ηG_ _c_ _h_ _l_ _h_ _p_ _x._ (13)


where _η_ is the coupling efficiency. The following Theorem
returns a novel closed-form expression for the evaluation of _η_ .


**Theorem 1.** _The coupling efficiency can be evaluated as_



_η_ = 3 _._ 831 _._ 22 ~~_√_~~
�



83 ~~_√_~~ 2 _Dω_ 0 _−_ _[r]_ [2]

1 _._ 22 _λF_ exp� _ω_ 0 [2]



2
_,_ (14)
��



_ω_ 0 [2]



�Ψ 2 �1; 2 _,_ 1; _−_ [3] 1 _[.]_ _._ [83] 22 [2][2] _[D]_ _λ_ [2][2] _F_ _[ω]_ [2] 0 [2] ~~_[,]_~~ _ω_ _[r]_ [2] 0 [2]



_where ρ, D, F and ω_ 0 _denote the radial distance on the focal_
_plane, the focusing lens diameter, focal length and the OF_
_mode field radius, respectively._


_Proof:_ Please refer to Appendix A.
From (14), we observe that _η_ depends on the diameter
and focal length of the CL, the OF mode field radius, the
transmission wavelength and the pointing errors.
The signal coupled into the OF is subject to bending and
FBG losses. Thus, the optical signal that is emitted on the
acoustic nerve, can be written as


_y_ 4 = _kηG_ _c_ _h_ _l_ _h_ _p_ _x,_ (15)


where _k_ is the light beam’s propagation efficiency through the
OF. The bending losses of conventional OFs can be calculated using weakly guiding or adiabatic approximation [49].
However, these approximation are not valid for sharply bent
microfiber, which are usually high-index-contrast waveguides.
In practice, the strong optical confinement ability of the
microfiber limits the power leakage (0 _._ 14 dB _/_ 90 _[◦]_ ) even for
increased bending radius or index values. Also, the losses
generated by the use of FBGs are proven to be in the order
of 10% [50].
The stimulation of the cochlear neurons depends on the
number of photons emitted at the output of the OF [51].
When the received photons surpass a threshold, the neurons are
excited and an auditory brainstem response (ABR) is triggered.
In order to determine the amount of photons, we convert
the optical power of the optical signal that is emitted on the
cochlear neurons to the corresponding photon flux, Φ, which
can be expressed as [51]


Φ = _hcλ_ _[y]_ [4] _[,]_ (16)


where _h_ and _c_ denote the Plank’s constant and the speed of
light, respectively.
As indicated by the above analysis, the AOCI architecture
consists of only passive components; therefore, no-noise is
generated in the signal at the output of the OF. However,
given the photosensitive nature of the cochlear neurons and the
fact that a background fluorescence exists in the human body,
a photon-shot-noise is generated [52]–[56]. In more detail,
the background fluorescence that exists inside the human
body is generated by unlabeled cellular elements, as well as
properly and improperly targeted indicators received by the
neurons. In addition, it is represented by the rate of detected
photons, _F_ 0, in the absence of a transmission and combines



_h_ _p_ _≈_ _A_ 0 exp � _−_ _w_ [2] _[r]_ eq [2][2]



_,_ (4)
�



where
_w_ _eq_ [2] [=] _[ w]_ _δ_ [2]



~~_√π_~~ erf( _υ_ )
2 _υ_ exp( _−υ_ [2] ) _[,]_ (5)



~~_√π_~~ _β_
_υ_ = ~~_√_~~ 2 _w_ _δ_ _[,]_ (6)



_θ_
_w_ _δ_ = _δ_ tan � 2 � _,_ (7)



_A_ 0 = [erf ( _υ_ )] [2] _._ (8)


Notice that _h_ _p_ represents the fraction of the collected power
due to geometric spread with radial displacement, _r_, from the
origin of the detector. Likewise, this is a well-known approximation that has been used in several reported contributions
(see e.g., [44], [45], and references therein).
Moreover, it is assumed that the elevation and the horizontal displacement (sway) follow independent and identical
Gaussian distributions. Hence, based on [46], it can be proven
that the radial displacement at the implant follows a Rayleigh
distribution with a probability density function (PDF) that can
be obtained as [47]



_f_ _r_ ( _r_ ) = _σr_ _s_ [2] [exp] � _−_ 2 _[r]_ _σ_ [2] _s_ [2]



_,_ _r >_ 0 _._ (9)
�



The received signal, described by (1), is collected by the GL
and forwarded toward the MEM. The MEM output can be
expressed as
_y_ 2 = _G_ _c_ _h_ _l_ _h_ _p_ _x,_ (10)


where _G_ _c_ denotes the collimation gain and, according to [48],
can be obtained as


_G_ _c_ = ~~_√_~~ (1 _−d_ _in_ _/f_ 1 ) [2] + _z_ 0 [2] _[/f]_ [ 2] _[,]_ (11)


with _d_ _in_ being the distance between the beam waist location
and the MEM surface at the point of incidence. Moreover, _f_
is the focal length of the MEM and _z_ _o_ is the Rayleigh range
of the incident beam. In addition, the beam-waist ratio has
a maximum value occurring when the input distance and the
focal length are equal and can be evaluated as [48]


_G_ _[∗]_ _c_ [=] _z_ _[f]_ 0 _[.]_ (12)


IEEE TRANSACTIONS ON MOLECULAR, BIOLOGICAL, AND MULTI-SCALE COMMUNICATIONS, VOL. -, NO. -, - 2020 5



fluorescence excitation, emission, and detection. The shotnoise arises from the quantum nature of light and follows
a Poisson distribution, since photons arrive at the neuron
continuously and independently. As a result, the additive noise
follows a Poisson distribution with mean _B_ = _F_ 0 _τ_, where _τ_ is
the neurons time decay constant. The probability mass function
(pmf) of the photon-shot-noise can be obtained as [56]


_p_ _N_ ( _n_ ) = _[B]_ _n_ ~~_n_~~ ! _[e]_ _[−][B]_ _[,]_ (17)


where _n_ are the photons generated by the background fluorescence. As a result, the photon flux signal model can be
written as
_Y_ = Φ + _N,_ (18)


where _Y_ and _N_ represent the photon flux received by the
neurons and the background photon-shot-noise, respectively.


IV. A F EASIBILITY S TUDY


In order to validate the feasibility of the AOCI and reveal
the appropriate values of the design parameters, we derive the
average photon flux.


**Theorem 2.** _The average emitted photon flux can be evaluated_
_as in_ (19) _, given at the top of the next page._


_Proof:_ Please refer to Appendix B.
From (19) it becomes evident that the average
emitted photon flux is dependent upon three
terms, i.e. � _xA_ 0 _e_ _[−]_ [(] _[µ]_ _−_ _[α]_ 1 [+] _[µ]_ _[s]_ [)] _[δ]_ _/λσ_ _s_ [2] �, ( _Dω_ 0 _/F_ ) [2] and
�2 _/ω_ 0 [2] [+ 2] _[/w]_ _eq_ [2] [+ 1] _[/]_ [2] _[σ]_ _s_ [2] � . The first one models the impact
of the LS and the transdermal channel. We observe the

average emitted photon flux increases with the transmission
power, while it decreases with the wavelength, the skin
thickness and the misalignment standard deviation. The
second term contains the transmission wavelength and the
design parameters related to the coupling of the light, i.e. OF
mode field radius, CL focal length and diameter. This term
is proportional to Φ and has a more detrimental effect due
to the fact that it is raised to the square. However, it should
be noted that the selection of the CL and OF dimensions is

bound by the geometry of the coupling phenomenon. In other
words, the selection of a higher diameter CL does not ensure
a higher emitted photon flux. Finally, due to the last term, Φ
increases with the OF mode field radius, the misalignment
standard deviation and the equivalent beam radius.
However, after the successful excitation of a neuron, it
enters a relaxation period of duration _τ_ . This behavior can
be modeled based on [56] and the received photon flux can
be evaluated as
_Y_ 1 = Φ exp � _−_ _τ_ _[t]_ � + _F_ 0 _._ (20)


In addition, when a signal is transmitted, the average photon
flux of the signal plus the background noise is their time
integral, which can be expressed as



_τ_

_Y_ 1 =
ˆ 0



_Y_ 1 _dt_ = Φ _[τ]_ [(] _[e]_ _e_ _[−]_ [1][)]
0



_e_ _[−]_ + _B._ (21)



the average emitted photon flux and the neural relaxation
period. This indicates that the link budget is affected by the
characteristics of the optical devices, the transdermal channel
path-loss and pointing errors, as well as the background
photon-shot-noise.
Although, Φ is a widely-accepted feasibility study metric,
due to the stochastic nature of the channel, it is unable to fully
quantify the performance of the AOCI. Motivated by this, we
defined three key-performance-indicators (KPIs), which assess
the successful neural stimulation (probability of hearing), the
unintentional neural stimulation (probability of false-hearing)
and the neural damage (probability of neural damage). To the
best of the authors knowledge, this work is one of the first
that provides an engineering perspective to the important topic
of CIs. As a consequence, there are no previously published
papers that define these KPIs.
**Definition 1.** The probability of hearing can be defined as


_P_ _h_ = _P_ _r_ ( _Y ≥Y_ _th_ ) _,_ (22)


where _Y_ _th_ is the minimum required photon flux in order to
achieve neural excitation.

**Definition 2.** The probability of false-hearing is definde as
the probability to excite a neuron in the absence of transmitted
signal and can be evaluated as


_P_ _m_ = _P_ _r_ ( _N ≥Y_ _th_ ) _._ (23)


The following theorem returns a closed-form expression for
the probability of false-hearing.


**Theorem 3.** _The false-hearing probability can be evaluated as_


_P_ _m_ = [Γ][(] _[Y]_ _[th]_ _Y_ _th_ [+] ! [1] _[,][B]_ [)] _._ (24)


_Proof:_ From (23), we can rewrite the false-hearing probability as
_P_ _m_ = _F_ _N_ ( _Y_ _th_ ) _,_ (25)


where _F_ _N_ is the cumulative density function (CDF) of _N_ .
Since, N is a Poisson distributed random variable, its CDF

can be obtained as


_F_ _N_ ( _Y_ _th_ ) = [Γ][(] _[Y]_ _[th]_ _Y_ _th_ [+] ! [1] _[,][B]_ [)] _._ (26)


From (25) and (26), we get (24). This concludes the proof.

**Definition 3.** The probability of neural damage is defined as


_P_ _d_ = _P_ _r_ ( _N ≥D_ _th_ _|ξ_ = 0) + _P_ _r_ ( _Y ≥D_ _th_ _|ξ_ = 1) _,_ (27)


where _P_ _r_ ( _N ≥D_ _th_ _|ξ_ = 0) and _P_ _r_ ( _Y ≥D_ _th_ _|ξ_ = 1) are
the conditional probabilities that the instantaneous photon flux
surpasses the the maximum permissible exposure (MPE) for
the cochlear neurons, _D_ _th_, in the absence and presence of
optical signal, respectively. Additionally, _ξϵ{_ 0 _,_ 1 _}_ is a binary
variable that characterizes the absence ( _ξ_ = 0) and presence
( _ξ_ = 1) of optical signal.
Notice that, in practice, _N ≪D_ _th_, hence, (27) can be
approximated as


_P_ _d_ _≈_ _P_ _r_ ( _Y ≥D_ _th_ ) _._ (28)



Notice that (21) is the link budget of the proposed architecture
and that the average received photon flux is proportional to


IEEE TRANSACTIONS ON MOLECULAR, BIOLOGICAL, AND MULTI-SCALE COMMUNICATIONS, VOL. -, NO. -, - 2020 6



1
_ω_ 0 [2]
~~2~~
_ω_ 0 [2] ~~+~~ _w_ ~~[2]~~ _eq_ [2]



� 2



_kG_ _c_ _h_ _l_ _λxA_ 0
Φ =



3 _._ 83 ~~_√_~~

1 _._

�



83 ~~_√_~~ 2 _Dω_ 0

1 _._ 22 _λF_



1
_ω_ 0 [2]
~~2~~
_ω_ 0 [2] ~~+~~ _w_ ~~[2]~~ _eq_ [2]



�



_._ (19)



� _F_ [(4)] --::::::--;-;-;-;-;-;- : :--;-; 1;;-;--;-; 1;;- : 2; 2; 1; 1;-; 1 :-;-;-;-; [-] [ 3] 1 _[.]_ _._ [83] 22 [2][2] _[D]_ _λ_ [2][2] _F_ _[ω]_ [2] 0 [2] _[,]_ [-] [ 3] 1 _[.]_ _._ [83] 22 [2][2] _[D]_ _λ_ [2][2] _F_ _[ω]_ [2] 0 [2] ~~_[,]_~~

~~�~~ �



_w_ ~~[2]~~ _eq_ [2] ~~[+ ]~~ 2 _σ_ ~~[1]~~ _s_



2 _σ_ _s_ [2]



2 _hcσ_ _s_ [2]



2 2
~~�~~ _ω_ 0 [2] ~~+~~ _w_ _eq_ [2] ~~[+ ]~~ 2 _σ_ [1]



2 _σ_ _s_ [2]



_w_ ~~[2]~~ _eq_ [2] ~~[+ ]~~ 2 _σ_ ~~[1]~~



~~_,_~~
2 _σ_ _s_ [2]



3 0


2 5



1 0 [1 6]



2 0


1 5


1 0


1 0 1 2 1 4 1 6


�


Fig. 2. Average emitted photon flux vs skin thickness and LS divergence
angle, for optical transmission power of 20 mW.


V. N UMERICAL R ESULTS AND D ISCUSSIONS


In this section, we report numerical results, accompanied
by related discussions, which highlight the feasibility and
efficiency of the AOCI. In addition, insightful design guidelines for the BBs of the AOCI are extracted. Additionally, we
demonstrate and compare the theoretical results with Monte
Carlo simulations that verify the analytic framework. In the
following figures, the dashed-line specifies the minimum photon flux required for the excitation of the cochlear neurons [7].
In addition, we point out that based on [7], the highest LS
optical transmission power, 200 mW, corresponds to irradiance of approximately 12 mW _/_ mm [2] on the cochlear neurons
and 56 mW _/_ mm [2] on the skin, which are below the respective
MPE limits ( _∼_ 75 mW _/_ mm [2] and 500 mW _/_ mm [2] ) [57], [58].
Finally, the simulation parameters are presented in Table I
alongside the corresponding symbols, values and references.


TABLE I

S IMULATION PARAMETERS .


Parameter Symbol Value References
LS divergence angle _θ_ [5 _−_ 30] ~~_[◦]_~~ [13]
Wavelength _λ_ 594 nm [5], [9]
Skin thickness _δ_ [4 _−_ 10] mm [15]
CL radius _D_ 0 _._ 1 mm [59], [60]
OF mode field radius _ω_ 0 0 _._ 1 mm [5], [7]
Time decay constant _τ_ 0 _._ 15 s [56]


In Fig. 2, the average photon flux is depicted as a function
of the skin thickness and the divergence angle for optical
transmission power of 20 mW. From this figure, it is evident that for a fixed divergence angle, the average emitted
photon flux increases as the skin thickness decreases. For
example, for divergence angle equal to 20 _[◦]_, the average
emitted photon flux increases by approximately 44%, as the
skin thickness decreases from 8 to 6 mm. This is expected
because as the transmission distance increases, the amount of
the optical power captured by the implanted device decreases.
Additionally, a decrease in divergence angle, for the same



1 0 0


9 0


8 0


7 0


6 0


5 0


4 0


3 0


2 0


1 0



1 0 [1 7]


1 0 [1 6]



1 0 [1 5]


1 0


�


Fig. 3. Average emitted photon flux vs skin thickness and optical transmission

power.


skin thickness, results in an increase in the emitted photon
flux. For instance, for a fixed skin thickness equal to 6 mm,
as the divergence angle decreases from 30 _[◦]_ to 20 _[◦]_, an 3%
increase of the emitted photons is observed. This increase
is anticipated because, for higher divergence angle values,
the amount of light guided far from the implanted device
increases. Finally, we highlight the fact that the path-loss has a
more detrimental effect on the AOCI performance, compared
to the non-concentration of the optical beam.

In Fig. 3, the average emitted photon flux is presented
as a function of the skin thickness and optical transmission
power. From this figure, it becomes obvious that, for a fixed
skin thickness, as the optical transmission power of the LS
decreases, the average emitted photon flux also decreases. For
instance, for a skin thickness set to 6 mm, as the optical
transmission power decreases from 20 to 10 mW, the average
emitted photon flux decreases approximately 49%. Meanwhile,
for the same optical transmission power as the skin thickness
increases, the number of the emitted photons decreases. Likewise, this figure provides an illustration of the equilibrium
formed between the gain from increasing optical transmission
power and the possible restrictions imposed on the AOCI
from the skin thickness. In other words, it indicates that for
patients with increased skin thickness, the AOCI should use
a higher power to achieve the same performance, in terms of
the average emitted photon flux.

In Fig. 4, the average emitted photon flux is illustrated
as a function of the misalignment standard deviation, for
different values of skin thickness and optical transmission
power of 40 mW. It is obvious that simulation and analytic
results coincide, which verifies the validity of the theoretical
framework. From this figure, we observe that for a certain
standard deviation of the pointing error, as the skin thickness
increases, the average emitted photon flux decreases. This
is expected because the transmission distance of the optical
signal increases; thus, the channel attenuation is higher. More

IEEE TRANSACTIONS ON MOLECULAR, BIOLOGICAL, AND MULTI-SCALE COMMUNICATIONS, VOL. -, NO. -, - 2020 7


s s


t



1 0 [1 7]


1 0 [1 6]


1 0 [1 5]


1 0 [1 4] 0


s s


t



s s


t



s s


t



s s


t



s s


t



1 0 [1 7]


1 0 [1 6]


1 0 [1 5]


1 0 [1 4] 0


s s


t



s s


t



1 0 [1 3]

1 0 [- 2] 1 0 [- 1] 1 0

( m m ) s s


Fig. 4. Average emitted photon flux vs misalignment standard deviation, for
different values of skin thickness, and optical transmission power of 40 mW.


1 0 [1 7]


1 0 [1 6]


1 0 [1 5]


t



s s


1 0 [1 4] s


t



s s


t



s s


t



s s


t



s s


1 0 [1 3]

1 0 2 0 3 0 4 0 5 0 6 0 7 0 8 0 9 0 1 0 0


t [ ( m W]


Fig. 5. Average emitted photon flux vs optical transmission power, for
different values of misalignment standard deviation.


over, for a fixed skin thickness, the average emitted photon
flux is inversely proportional to the pointing error standard
deviation. For instance, for skin thickness equal to 6 mm, as
the pointing error standard deviation varies from 0 _._ 1 to 1 mm,
the average emitted photon flux decreases by approximately
98%, i.e. from 7 _._ 13 _×_ 10 [15] to 1 _._ 03 _×_ 10 [14] photons. It is
important to highlight that the misalignment between the LS
and the implanted device is the determining factor.

In Fig. 5, the average emitted photon flux is illustrated as a
function of the optical transmission power, for different values
of the pointing errors standard deviation. As expected, for a
fixed pointing error standard deviation value, an increase in
the optical transmission power, results in increased number
of emitted photons on the cochlear neurons. For example, for
a pointing errors standard deviation equal to 0 _._ 1 mm, as the
optical transmission power increases from 10 to 20 mW, the
average emitted photon flux clearly surpasses the excitation
limit of the cochlear neurons. This is of high significance
for the design of the AOCI because, on the one hand, the
effect of the pointing errors can be mitigated by increasing _P_ _t_
without surpassing the safe limits, while on the other hand,
the proposed architecture is proven capable of overcoming
the limitations that are entangled with the uniqueness of
each human organism. Additionally, it is worth-noting that,
for a fixed optical transmission power, an increase in the
pointing errors standard deviation results in a decrease of the
average emitted photon flux. For instance, for 20 mW optical



s s


t



1 0 [1 3]

1 0 [- 2] 1 0 [- 1] 1 0

s ( m m ) s


Fig. 6. Average emitted photon flux vs misalignment standard deviation, for
different OF dimensions, and optical transmission power of 20 mW.


transmission power, as the pointing errors standard deviation
decreases from 0 _._ 5 to 0 _._ 1 mm, the average emitted photon
flux increases by about 94%. However, for the same optical
transmission power, as the pointing errors standard deviation
decreases from 0 _._ 05 to 0 _._ 01 mm, the average emitted photon
flux increases by 45%. This fact highlights once more the
detrimental effect of the pointing errors on the performance

ss of the AOCI and the importance to mitigate it.

A possible solution for the mitigating the impact of the

s pointing errors is provided by altering the characteristics of the

CL and the OF, as depicted in Fig. 6. In particular, in Fig. 6,

t the average emitted photon flux is illustrated as a function of

the pointing errors standard deviation, for different CL and OF
dimensions, and optical transmission power of 20 mW. The
validity of the theoretical framework is verified through the
coincidence of the simulation and analytic results. We observe
that, for a specific CL and OF pair, as the pointing errors standard deviation increases, the emitted average emitted photon
flux decreases. However, for a fixed value of pointing errors
standard deviation, different characteristics of the CL and OF
can achieve different average emitted photon flux performance.
It is highlighted that, the selected values for CLs and OFs,
which are employed in this figure, have been carefully selected
in order to maintain the highest achievable coupling efficiency,
i.e. approximately 80%. In more detail, as the pointing errors
standard deviation increases, the impact of the characteristics
of the CL and the OF on the performance of the system
increases, as well. For instance, for mode field radius of 0 _._ 1
and 1 mm and the corresponding characteristics for the CL,
the average emitted photon flux degrades by approximately
99% and 67%, respectively, as the pointing errors standard
deviation varies from 0 _._ 1 to 1 mm. This observation reveals

that it is possible to mitigate the impact of the pointing errors
on the AOCI’s performance by increasing the mode field radius
of the OF.

In Fig. 7, the probability of hearing is depicted as a function
of the pointing errors standard deviation and the optical
transmission power. As expected, for a given pointing errors
standard deviation, the probability of hearing increases proportionately to the optical transmission power. For example,
for pointing errors standard deviation of 10 _[−]_ [1] mm, as the
optical transmission power varies from 20 to 120 mW, the


IEEE TRANSACTIONS ON MOLECULAR, BIOLOGICAL, AND MULTI-SCALE COMMUNICATIONS, VOL. -, NO. -, - 2020 8


t


t



1 0


1 0 [- 1]


1 0 [- 2]

t

t


2 0 4 0 6 0 8 0 1 0 0 1 2 0 1 4 0 1 6 0 1 8 0 2 0 0


t


t



1 . 0


0 . 9


0 . 8


0 . 7


0 . 6


0 . 5


0 . 4


0 . 3


0 . 2


0 . 1


0 . 0


t


t



t


t



t [ ( m W]


Fig. 7. Probability of hearing vs misalignment standard deviation and optical
transmission power.


t



t


1 . 0


0 . 9


0 . 8


0 . 7


0 . 6


0 . 5


0 . 4


0 . 3


0 . 2


0 . 1


t



t


t



t


t



t


t



t


0 . 0

0 . 0 0 1 0 . 0 1 0 . 1 1 0

t [ ( W]


Fig. 8. Probability of hearing and probability of neural damage vs optical
transmission power for different values of skin thickness, and misalignment
standard deviation of 0 _._ 05 mm.


probability of hearing increased by about 36%. In addition,
for a fixed value of the optical transmission power, as the
pointing errors standard deviation decreases the probability
of hearing increases. For instance, for a optical transmission
power of 100 mW, as the pointing errors standard deviation
increases from 0 _._ 1 to 0 _._ 5 mm, the probability of hearing
decreases by approximately 93%. These observations highlight
the detrimental impact of the pointing errors on the systems
performance, which can me mitigated by altering the optical
components characteristics and increasing the optical transmission power. Finally, from this figure it becomes noticeable that
for realistic values of the pointing errors standard deviation
(i.e. _σ_ _s_ _≤_ 0 _._ 05 mm), the AOCI achieves a probability of
hearing higher than 90% with an optical transmission power in
the order of 20 mW, while, according to (24), the probability
of false-hearing is approximately zero. Note that CCIs demand
a significantly additional transmission power in order to cover
the needs of the implanted device, while the implanted device
of the AOCI is composed only from passive elements. This
indicates that the AOCI approach is a greener biomedical
device paradigm in comparison with the conventional ones.
Fig. 8 presents the probability of hearing and the probability
of neural damage as a function of the optical transmission
power for different skin thickness values. The dashed-line
specifies the MPE limit for the optical optical beam irradiance
incident on the skin [58]. Note that, the values of the optical
transmission power on the horizontal axis are presented in a



logarithmic scale. We observe that for a specific skin thickness,
the probability of neural damage increases with the optical
transmission power, which is expected. Moreover, from this
figure it becomes evident that for a specific value of optical
transmission power the acoustic nerve damage probability is
highly influenced by the skin thickness. For instance, for
optical transmission power of 2 W and skin thickness lower
than 7 mm, the damage of acoustic nerve is almost certain.
It is highlighted that the values of the optical transmission
power, for which the probability of neural damage is defined,
i.e. higher than 1 W, are extremely high. Moreover, the MPE

t limit for the transdermal link is more strict than the probability

of neural damage; thus, it defines the safe dynamic range of
the AOCI system. In more detail, the dynamic range of the
AOCI is inversely proportional to the skin thickness, i.e. as
the skin thickness increases, the dynamic range decreases. For
example, as skin thickness varies from 8 to 4 mm, the dynamic
range increases approximately 2%. Finally, from this figure it
is apparent that the proposed AOCI architecture is safe for
optogenetic applications.


VI. C ONCLUSIONS


This paper was devoted on delivering an innovative AOCI
architecture and describing its BBs. Moreover, a system model
that incorporates its particularities, a link budget analysis that
theoretically verifies its feasibility, as well as the probabilities
of hearing, false-hearing and neural damage, which quantify

t its efficiency and safety for the human body, are presented.

The accuracy of the theoretical analysis was verified through
Monte Carlo simulations, which additionally revealed that the
AOCI outperforms CCIs in terms of energy consumption, and
constitutes a safe solution for a significant number of patients.
Finally, both the system model and theoretical framework are
expected to become the basic design tools of AOCIs.


A PPENDICES

A PPENDIX A


If we assume that a Gaussian optical beam is focused on a
single-mode fiber core, the coupling efficiency is given by [61,
eq. 6]


´ _∞_ 0 _[A]_ [(] _[ρ]_ [)] _[M]_ [(] _[ρ]_ [)] _[dρ]_ _[|]_ 2
_η_ = _[|]_ ~~´~~ ~~_∞_~~ 0 _[|][A]_ [(] _[ρ]_ [)] _[|]_ [2] _[dρ]_ _,_ (29)


where, _A_ ( _ρ_ ) and _M_ ( _ρ_ ) can be expressed as [61, eq. 2]



t


t


�



t


t


3 _._ 14 _ρD_

_λF_

�



t


t


_λF_



t


t


_A_ ( _ρ_ ) = _[πD]_ 2 _λF_ [2]



t


t


_J_ 1



t


t


3 _._ 14 _ρD_

_λF_

~~�~~



t


t


_λF_



t


t


~~�~~ _,_ (30)



t


t


and
~~_√_~~
_M_ ( _ρ_ ) = [2]



t


t


_ω_ 0 [2]



t


t


~~_√_~~ 2 _πρ_ _−_ _[ρ]_ [2] [+] _[r]_ [2]

_ω_ 0 exp � _ω_ 0 [2]



t


t


� _I_ 0 � 2 _ωρ_ 0 [2] _r_



t


t


_ω_ 0 [2]



t


t


_._ (31)
�



t


t


By substituting (30) and (31) into (29), the coupling efficiency can be rewritten as follows



t


t


2

_._ (32)



t


t


_η_ = �� ~~�~~ 2 _ω_ ~~_√_~~



t


t


� 2 [�]
~~�~~
~~�~~ ���



t


t


_dρ_
�
����



t


t


2

_ω_ 0



t


t


_∞_


_J_

ˆ 0



t


t


0 _J_ 1 � 3 _._ 14 _λFρD_



t


t


14 _ρD_ _−_ _[ρ]_ [2] [+] _[r]_ [2]

_λF_ �exp� _ω_ 0 [2]



t


t


_ω_ 0 [2]



t


t


� _I_ 0 � 2 _ωρ_ 0 [2] _r_



t


t


_ω_ 0 [2]



t


t


The coupling efficiency, from (32), can be written as follows



t


t


_η_ = �� ~~�~~ 2 _ω_ ~~_√_~~



t


t


~~_√_~~ 2 _−_ _[r]_ [2]

_ω_ 0 [exp] � _ω_ 0 [2]



t


t


_ω_ 0 [2]



t


t


2
���� _|I|_ [2] _,_ (33)


IEEE TRANSACTIONS ON MOLECULAR, BIOLOGICAL, AND MULTI-SCALE COMMUNICATIONS, VOL. -, NO. -, - 2020 9



� 2



where _∞_

_I_ =
ˆ 0



83 _×_ 2 _ρD_ _−_ _[ρ]_ [2]

1 _._ 22 _λF_ �exp� _ω_ 0 [2]



0 _J_ 1 � 3 _._ 183 _._ 22 _×λF_ 2 _ρD_



_K_ ( _r_ ) =


_C_ _m_ =



_∞_
� _C_ _m_
� _m_ =0



_∞_
�
� _m_ =0



_∞_
�


_n_ =0



(1) _n_ (2) _m_ _m_ ! _n_ ! _._ (46)



_ω_ 0 [2]



� _I_ 0 � 2 _ωρ_ 0 [2] _r_



_ω_ 0 [2]



_dρ._ (34)
�



_,_ (45)



_m_
_r_ [2]
� � _ω_ 0 [2]



_ω_ 0 [2]



By employing [62, eq. 8.441/2] and [62, eq. 8.447/1], (34) can
be rewritten as



_−_ [3] _[.]_ [83] [2] _[D]_ [2] _[ω]_ 0 [2]
1 _._ 22 [2] _λ_ [2] _F_ [2]



(1) _m_ + _n_



�



� _n_



Moreover, (45) can be equivalently written as



2 _m_ _ρr_
� � _ω_ 0 [2]



_ω_ 0 [2]



3 _._ 83 _ρD_ ( _−_ 1) _[m]_ 3 _._ 183 _._ 22 _×λF_ 2 _ρD_
�
� 1 _._ 22 _λF_ 4 _[m]_ _m_ !( _m_ +1)!(



_∞_

_I_ =
ˆ 0



_∞_
�



� 2 _n_



1 _._ 22 _λF_



_ω_ 0 [2]



1 _._ 22 _λF_ 4 _[m]_ _m_ !( _m_ +1)!( _n_ !) [2] 0 _dρ,_ (35)



0



_−_ _[ρ]_ [2]

�exp� _ω_ 0 [2]

_m,n_ =0



or equivalently



3 _._ 83 _D_ ( _−_ 1) _[m]_ [�][3] 1 _[.]_ [83] _._ 22 _[×]_ _λF_ [2] _[D]_



_∞_

_K_ ( _r_ ) = � _C_ _m_ _C_ _k_ _._ (47)

_m,k_ =0



� 2 _n_



_∞_
�

_m,n_ =0



2 _m_ [�] 2 _r_
� _ω_ 0 [2]



By using (46), (47) can be expressed as



_I_ =



1 _._ 22 _λF_ 4 _[m]_ [+] _[n]_ _m_ !( _m_ +1)!( _n_ !) 0 [2] ~~_I_~~ 1 _,_ (36)



1 _._ 22 _λF_



_m_ + _k_
_r_ [2]
� � _ω_ 0 [2]



with _∞_
_I_ 1 =
ˆ 0



_−_ [3] _[.]_ [83] [2] _[D]_ [2] _[ω]_ 0 [2]
1 _._ 22 [2] _λ_ [2] _F_ [2]

�



� _n_ + _l_



_−_ _[ρ]_ [2]
0 _ρ_ [2] _[m]_ [+2] _[n]_ [+1] exp� _ω_ 0 [2]



_K_ ( _r_ ) =



(1) _m_ + _n_ (1) _k_ + _l_



(1) _n_ (2) _m_ (1) _l_ (2) _k_ _m_ ! _n_ ! _k_ ! _l_ ! _._


(48)



_∞_
�

_m,k,n,l_ =0



_ω_ 0 [2]



_dρ._ (37)
�



Furthermore, by employing [62, eq. 2.33/10], (37) can be
expressed as Γ( _m_ + _n_ +1)
_I_ 1 = 2 ( _ω_ 0 _[−]_ [2] [)] _m_ + _n_ +1 _[.]_ (38)


Next, by substituting (38) into (36), the former can be equivalently written as



Next, by using (48), (19)can be rewritten as



Φ = _kG_ _c_ _h_ _l_ _[λ]_



_σ_ _s_ [2]



_hc_ _[λ]_ _[xA]_ [0] _σ_ [1] [2]



2

� 3 _._ 831 _._ ~~_√_~~ 222 _λFDω_ 0 � Λ( _r_ ) _,_ (49)



2 _n_
Γ( _m_ + _n_ +1)
�



_∞_
�



_m_ + _k_
1
� � _ω_ 0 [2]



_I_ = [3] _[.]_ [83] _[Dω]_ 0 [2]
1 _._ 22 _×_ 2 _λF_



_∞_
�



_−_
( 1) _[m]_ [�][3] 1 _[.]_ [83] _._ 22 _[×]_ _λF_ [2] _[D]_



1 _._ 22 _λF_



2 _m_ [�] 2 _r_
� _ω_ 0 [2]



� _n_ + _l_



where


Λ( _r_ ) =



(1) _m_ + _n_ (1) _k_ + _l_



(1) _n_ (2) _m_ (1) _l_ (2) _k_ _m_ ! _n_ ! _k_ ! _l_ !



_l_ _−_ [3] 1 _[.]_ _._ [83] 22 [2][2] _[D]_ _λ_ [2][2] _F_ _[ω]_ [2] 0 [2]

�



_l_

�



_m,n_ =0



0

( [4] _[ω]_ 0 _[−]_ [2] [)] _m_ + _n_ _m_ !( _m_ +1)!( _n_ !) 2 _._ (39)



(50)



Moreover, by taking into account that Γ( _m_ + _n_ + 1) =
Γ(1)(1) _m_ + _n_, ( _m_ + 1)! = Γ( _m_ + 2) = (2) _m_, Γ(1) = 1, and
( _n_ !) [2] = Γ(1)(1) _n_, (39) can be expressed as



_m,k,n,l_ =0



_∞_

_×_
ˆ 0



_−_ [2] _[r]_ [2]
0 exp� _ω_ 0 [2]




[2] _[r]_ [2]

_w_ _eq_ [2] _[−]_ 2 _[r]_ _σ_ [2] _s_ [2]



_r_ [2(] _[n]_ [+] _[l]_ [)+1] _dr._
�




[2] _[r]_ [2]

_ω_ 0 [2] _[−]_ _w_ [2] _[r]_ _eq_ [2][2]



2 _σ_ _s_ [2]



_m_
_r_ [2]
� � _ω_ 0 [2]



_ω_ 0 [2]



� _n_



_−_ [3] _[.]_ [83] [2] _[D]_ [2] _[ω]_ 0 [2]
1 _._ 22 [2] _λ_ [2] _F_ [2]



(1) _m_ + _n_



�



_I_ = [3] _[.]_ [83] _[Dω]_ 0 [2]
1 _._ 22 _×_ 2 _λF_



_∞_
�

_m,n_ =0



(1) _n_ (2) _m_ _m_ ! _n_ ! _._ (40)



Notice that (40) is the fifth Humbert hypergeometric series [21,
eq. 7.2.4/10]. Hence, (40) can be expressed as follows



_I_ = 1 [3] _._ 22 _[.]_ [83] _×_ _[Dω]_ 2 _λF_ 0 [2] ~~[Ψ]~~ [2] �1; 2 _,_ 1; _−_ [3] 1 _[.]_ _._ [83] 22 [2][2] _[D]_ _λ_ [2][2] _F_ _[ω]_ [2] 0 [2] ~~_[,]_~~ _ω_ _[r]_ [2] 0 [2] � _._ (41)



Finally, by substituting (41) into (33), the coupling efficiency
can be equivalently rewritten as in (14). This concludes
the proof.

A PPENDIX B


The expected value of the photon flux with respect to the
misalignment fading can be evaluated as


_∞_
Φ = Φ( _r_ ) _f_ _r_ ( _r_ ) _dr,_ (42)
ˆ 0


or equivalently,



_∞_

Φ =
ˆ 0



After performing the integration (50), can be equivalently
written as in (51), given at the top of the next page. Notice
that, according to [22, eq. 16], (51) can be expressed in terms
of the general quadruple hypergeometric function as in (52),
given at the top of the next page. Finally, by substituting (52)
into (49), the average emitted photon flux can be written as in
(19). This concludes the proof.


R EFERENCES


[1] T. Dombrowski, V. Rankovic, and T. Moser, “Toward the optical cochlear
implant,” _Cold Spring Harb. Perspect. Med._, p. a033225, Oct. 2018.

[2] B. S. Wilson and M. F. Dorman, “Cochlear implants: A remarkable past
and a brilliant future,” _Hear. Res._, vol. 242, no. 1-2, pp. 3–21, Aug.
2008.

[3] F. G. Zeng, S. Rebscher, W. Harrison, X. Sun, and H. Feng, “Cochlear
implants: System design, integration, and evaluation,” _IEEE Rev._
_Biomed. Eng._, vol. 1, pp. 115–142, Nov. 2008.

[4] B. S. Wilson, “The modern cochlear implant: A triumph of biomedical
engineering and the first substantial restoration of human sense using a
medical intervention,” _IEEE Pulse_, vol. 8, no. 2, pp. 29–32, Mar. 2017.

[5] T. Moser and A. Dieter, “Towards optogenetic approaches for hearing
restoration,” _Biochemical and Biophysical Research Communications_,
feb 2020.

[6] V. H. Hernandez, A. Gehrt, K. Reuter, Z. Jing, M. Jeschke, A. M. Schulz,
G. Hoch, M. Bartels, G. Vogt, C. W. Garnham, H. Yawo, Y. Fukazawa,
G. J. Augustine, E. Bamberg, S. Kgler, T. Salditt, L. de Hoz, N. Strenzke,
and T. Moser, “Optogenetic stimulation of the auditory pathway,” _J. Clin._
_Invest._, vol. 124, no. 3, pp. 1114–1129, Feb. 2014.

[7] C. Wrobel, A. Dieter, A. Huet, D. Keppeler, C. J. Duque-Afonso,
C. Vogl, G. Hoch, M. Jeschke, and T. Moser, “Optogenetic stimulation of
cochlear neurons activates the auditory pathway and restores auditorydriven behavior in deaf adult gerbils,” _Sci. Transl. Med._, vol. 10, no.
449, p. eaao0540, Jul. 2018.

[8] T. Mager, D. L. de la Morena, V. Senn, J. Schlotte, K. Feldbauer,
C. Wrobel, S. Jung, K. Bodensiek, V. Rankovic, L. Browne _et al._, “High
frequency neural spiking and auditory signaling by ultrafast red-shifted
optogenetics,” _Nat. Commun._, vol. 9, no. 1, p. 1750, May 2018.



_kη_ ( _r_ ) _G_ _c_ _h_ _l_ _h_ _p_ ( _r_ ) _hc_ _[λ]_
0




_[r]_ _−_ _[r]_ [2]

_σ_ _s_ [2] [exp] � 2 _σ_ _s_ [2]




_[r]_
_hc_ _[x]_ _σ_ [2]



2 _σ_ _s_ [2]



_dr,_ (43)
�



where, only _η_ and _h_ _p_ are affected by the pointing error, _r_ . By
substituting (14) and (4) into (43), the average emitted photon
flux can be rewritten as



Φ = _kG_ _c_ _h_ _l_ _[λ]_



_σ_ _s_ [2]



_hc_ _[λ]_ _[xA]_ [0] _σ_ [1] [2]



3 _._ 83 ~~_√_~~

1 _._ 22

�



2

~~_√_~~ 2 _Dω_ 0

1 _._ 22 _λF_ �



_∞_

_×_ _r_
ˆ 0



0 _r_ exp� _−_ [2] _ω_ _[r]_ 0 [2][2]




_[r]_ [2]

_ω_ 0 [2] _[−]_ _w_ [2] _[r]_ _eq_ [2][2]




[2] _[r]_ [2]

_w_ _eq_ [2] _[−]_ 2 _[r]_ _σ_ [2] _s_ [2]



2 _σ_ _s_ [2]



(44)
_K_ ( _r_ ) _dr,_
�



where


IEEE TRANSACTIONS ON MOLECULAR, BIOLOGICAL, AND MULTI-SCALE COMMUNICATIONS, VOL. -, NO. -, - 2020 10



_n_ + _l_



2 _σ_ _s_ [2]



_m_ + _k_




�








1
_ω_ 0 [2]
~~2~~ ~~2~~
_ω_ 0 [2] ~~+~~ _w_ _e_ [2] _q_ ~~[+ ]~~ 2 _σ_ ~~[1]~~



(1) _m_ + _n_ (1) _k_ + _l_ (1) _n_ + _l_

�



_−_ [3] _[.]_ [83] [2] _[D]_ [2] _[ω]_ 0 [2]
1 _._ 22 [2] _λ_ [2] _F_ [2]



Λ( _r_ ) = [1] 2 � _ω_ 2 0 [2] [+] _w_ 2 _eq_ [2] [+] 2 _σ_ 1 _s_ [2]



_−_ 1 _∞_
� �

_m,k,n,l_ =0










0 _eq_ _s_

(1) _n_ (2) _m_ (1) _l_ (2) _k_ _m_ ! _n_ ! _k_ ! _l_ ! _._ (51)



_w_ ~~[2]~~ _eq_ [2] ~~[+ ]~~ 2 _σ_ ~~[1]~~



Λ( _r_ ) = [1] 2 � _ω_ 2 0 [2] [+] _w_ 2 _eq_ [2] [+] 2 _σ_ 1 _s_ [2]



� _−_ 1 _F_ [(4)] --::::::--;-;-;-;-;-;- : :--;-; 1;;-;--;-; 1;;- : 2; 2; 1; 1;-; 1 :-;-;-;-; [-] [ 3] 1 _[.]_ _._ [83] 22 [2][2] _[D]_ _λ_ [2][2] _F_ _[ω]_ [2] 0 [2] _[,]_ [-] [ 3] 1 _[.]_ _._ [83] 22 [2][2] _[D]_ _λ_ [2][2] _F_ _[ω]_ [2] 0 [2] ~~_[,]_~~
�



1
_ω_ 0 [2]
~~2~~
_ω_ 0 [2] ~~+~~ _w_ ~~[2]~~ _eq_ [2]



~~_,_~~
2 _σ_ _s_ [2]



1
_ω_ 0 [2]
~~2~~
_ω_ 0 [2] ~~+~~ _w_ ~~[2]~~ _eq_ [2]



�



_._ (52)



_w_ ~~[2]~~ _eq_ [2] ~~[+ ]~~ 2 _σ_ ~~[1]~~



2 _σ_ _s_ [2]




[9] D. Keppeler, R. M. Merino, D. L. de la Morena, B. Bali, A. T. Huet,
A. Gehrt, C. Wrobel, S. Subramanian, T. Dombrowski, F. Wolf _et al._,
“Ultrafast optogenetic stimulation of the auditory pathway by targetingoptimized chronos,” _The EMBO journal_, vol. 37, no. 24, p. e99649, Nov.
2018.

[10] Y. Xu, N. Xia, M. Lim, X. Tan, M. H. Tran, E. Boulger, F. Peng,
H. Young, C. Rau, A. Rack, and C.-P. Richter, “Multichannel optrodes
for photonic stimulation,” _Neurophotonics_, vol. 5, no. 04, p. 1, Oct.
2018.

[11] W. L. Hart, T. Kameneva, A. K. Wise, and P. R. Stoddart, “Biological
considerations of optical interfaces for neuromodulation,” _Adv. Opt._
_Mater._, vol. 7, no. 19, p. 1900385, Jul. 2019.

[12] S. E. Trevlakis, A.-A. A. Boulogeorgos, P. C. Sofotasios, S. Muhaidat,
and G. K. Karagiannidis, “Optical wireless cochlear implants,” _Biomed._
_Opt. Express_, vol. 10, no. 2, pp. 707–730, Nov. 2019.

[13] D. M. Ackermann Jr, B. Smith, X.-F. Wang, K. L. Kilgore, and P. H.
Peckham, “Designing the optical interface of a transcutaneous optical
telemetry link,” _IEEE Trans. Biomed. Eng._, vol. 55, no. 4, pp. 1365–
1373, Apr. 2008.

[14] Y. Gil, N. Rotter, and S. Arnon, “Feasibility of retroreflective transdermal
optical wireless communication,” _Appl. Opt._, vol. 51, no. 18, pp. 4232–
4239, Jun. 2012.

[15] T. Liu, J. Anders, and M. Ortmanns, “Bidirectional optical transcutaneous telemetric link for brain machine interface,” _Electron. Lett._,
vol. 51, no. 24, pp. 1969–1971, Nov. 2015.

[16] J. D. Wells, A. Xing, M. P. Bendett, M. D. Keller, B. J. Norton,
J. M. Owen, S. Yuan, R. W. Royse, and C. A. Lemaire, “Laser-based
nerve stimulators for, eg, hearing restoration in cochlear prostheses and
method,” Jul. 29 2014, uS Patent 8.792.978.

[17] H. Nguyen, M. M. P. Arnob, A. T. Becker, J. C. Wolfe, M. K. Hogan,
P. J. Horner, and W.-C. Shih, “Fabrication of multipoint side-firing
optical fiber by laser micro-ablation,” _Opt. Lett._, vol. 42, no. 9, pp.
1808–1811, Apr. 2017.

[18] F. Pisanello, L. Sileo, I. A. Oldenburg, M. Pisanello, L. Martiradonna,
J. A. Assad, B. L. Sabatini, and M. D. Vittorio, “Multipoint-emitting
optical fibers for spatially addressable in vivo optogenetics,” _Neuron_,
vol. 82, no. 6, pp. 1245–1254, Jun. 2014.

[19] M. Pisanello, F. Pisano, L. Sileo, E. Maglie, E. Bellistri, B. Spagnolo,
G. Mandelbaum, B. L. Sabatini, M. De Vittorio, and F. Pisanello,
“Tailoring light delivery for optogenetics by modal demultiplexing in
tapered optical fibers,” _Sci. Rep._, vol. 8, no. 1, p. 4467, Oct. 2018.

[20] F. Pisano, M. Pisanello, L. Sileo, A. Qualtieri, B. L. Sabatini, M. De Vittorio, and F. Pisanello, “Focused ion beam nanomachining of tapered
optical fibers for patterned light delivery,” _Microelectron. Eng._, vol. 195,
pp. 41–49, Mar. 2018.

[21] A. P. Prudnikov, Y. A. Bryˇckov, and O. I. Mariˇcev, _Integrals and Series_
_of Special Functions_ . Moscow, Russia: Science, 1983.

[22] M. Saigo, “On properties of hypergeometric functions of three variables,
F _M_ and F _G_,” _Rendiconti del Circolo Matematico di Palermo_, vol. 37,
no. 3, pp. 449–468, Sep. 1988.

[23] P. Oltulu, B. Ince, N. Kokbudak, S. Findik, and F. Kilinc, “Measurement
of epidermis, dermis, and total skin thicknesses from six different body
regions with a new ethical histometric technique,” _Turkish Journal of_
_Plastic Surgery_, vol. 26, no. 2, p. 56, 2018.

[24] Y. Zou, W. Zhang, F. Tian, F. S. Chau, and G. Zhou, “Development
of miniature tunable multi-element alvarez lenses,” _IEEE J. Sel. Top._
_Quantum Electron._, vol. 21, no. 4, pp. 100–107, Jul. 2015.

[25] K. Hwang, Y.-H. Seo, and K.-H. Jeong, “Microscanners for optical
endomicroscopic applications,” _Micro and Nano Syst. Lett._, vol. 5, no. 1,
Jan. 2017.




[26] G. Zhou and C. Lee, Eds., _Optical MEMS, Nanophotonics, and Their_
_Applications_ . CRC Press, Dec. 2017.

[27] F. Khoshnoud and C. W. de Silva, “Recent advances in MEMS sensor
technology – biomedical applications,” _IEEE Instrumentation & Mea-_
_surement Magazine_, vol. 15, no. 1, pp. 8–14, feb 2012.

[28] A. S. Sezen, S. Sivaramakrishnan, S. Hur, R. Rajamani, W. Robbins,
and B. J. Nelson, “Passive wireless MEMS microphones for biomedical
applications,” _Journal of Biomechanical Engineering_, vol. 127, no. 6,
pp. 1030–1034, jul 2005.

[29] D. Marcuse, “Gaussian approximation of the fundamental modes of
graded-index fibers,” _J. Opt. Soc. Am._, vol. 68, no. 1, p. 103, Jan. 1978.

[30] A. G. Srinivasan, D. M. Landsberger, and R. V. Shannon, “Current focusing sharpens local peaks of excitation in cochlear implant stimulation,”
_Hearing Research_, vol. 270, no. 1-2, pp. 89–100, dec 2010.

[31] L. M. Friesen, R. V. Shannon, D. Baskent, and X. Wang, “Speech
recognition in noise as a function of the number of spectral channels:
Comparison of acoustic hearing and cochlear implants,” _The Journal of_
_the Acoustical Society of America_, vol. 110, no. 2, pp. 1150–1163, aug
2001.

[32] Y.-Y. Kong, R. Cruz, J. A. Jones, and F.-G. Zeng, “Music perception
with temporal cues in acoustic and electric hearing,” _Ear and Hearing_,
vol. 25, no. 2, pp. 173–185, apr 2004.

[33] K. Zhou, L. Zhang, X. Chen, and I. Bennion, “Optic sensors of high
refractive-index responsivity and low thermal cross sensitivity that use
fiber bragg gratings of _>_ 80 _[◦]_ tilted structures,” _Opt. Lett._, vol. 31, no. 9,
pp. 1193–1195, May 2006.

[34] R. Cotillard, G. Laffont, and P. Ferdinand, “Regeneration of tilted fiber
bragg gratings,” in _23rd International Conference on Optical Fibre_
_Sensors_, Jun. 2014, p. 91572S.

[35] G. Bharathan, D. D. Hudson, R. I. Woodward, S. D. Jackson, and
A. Fuerbach, “In-fiber polarizer based on a 45-degree tilted fluoride fiber
bragg grating for mid-infrared fiber laser technology,” _OSA Continuum_,
vol. 1, no. 1, pp. 56–63, Sep. 2018.

                                               
[36] C. Mou, K. Zhou, L. Zhang, and I. Bennion, “Characterization of 45 _[◦]_
tilted fiber grating and its polarization function in fiber ring laser,” _J._
_Opt. Soc. Am. B_, vol. 26, no. 10, p. 1905, Sep. 2009.

[37] S. Trevlakis, A.-A. Boulogeorgos, and G. Karagiannidis, “Signal quality assessment for transdermal optical wireless communications under
pointing errors,” _Technologies_, vol. 6, no. 4, p. 109, 2018.

[38] T. Lister, P. A. Wright, and P. H. Chappell, “Optical properties of human
skin,” _Journal of Biomedical Optics_, vol. 17, no. 9, p. 0909011, sep 2012.

[39] N. Bosschaart, R. Mentink, J. H. Kok, T. G. van Leeuwen, and M. C. G.
Aalders, “Optical properties of neonatal skin measured in vivo as a
function of age and skin pigmentation,” _Journal of Biomedical Optics_,
vol. 16, no. 9, p. 097003, 2011.

[40] A. N. Bashkatov, E. A. Genina, and V. V. Tuchin, “Optical properties of
skin, subcutaneous, and muscle tissues: a review,” _J. Innov. Opt. Health_
_Sci._, vol. 4, no. 01, pp. 9–38, Jan. 2011.

[41] A. Bashkatov, E. Genina, V. Kochubey, and V. Tuchin, “Optical properties of human skin, subcutaneous and mucous tissues in the wavelength
range from 400 to 2000 nm,” _J. Phys. D: Appl. Phys._, vol. 38, no. 15,
p. 2543, Jul. 2005.

[42] E. K. Chan, B. Sorg, D. Protsenko, M. O’Neil, M. Motamedi, and A. J.
Welch, “Effects of compression on soft tissue optical properties,” _IEEE_
_J. Sel. Topics Quantum Electron._, vol. 2, no. 4, pp. 943–950, Dec. 1996.

[43] M. Van Gemert, S. L. Jacques, H. Sterenborg, and W. Star, “Skin optics,”
_IEEE Trans. Biomed. Eng._, vol. 36, no. 12, pp. 1146–1154, Dec. 1989.

[44] A. A. Farid and S. Hranilovic, “Outage capacity optimization for freespace optical links with pointing errors,” _J. Lightwave Technol._, vol. 25,
no. 7, pp. 1702–1710, Jul. 2007.


IEEE TRANSACTIONS ON MOLECULAR, BIOLOGICAL, AND MULTI-SCALE COMMUNICATIONS, VOL. -, NO. -, - 2020 11




[45] H. G. Sandalidis, T. A. Tsiftsis, G. K. Karagiannidis, and M. Uysal,
“BER performance of FSO links over strong atmospheric turbulence
channels with pointing errors,” _IEEE Commun. Lett._, vol. 12, no. 1, pp.
44–46, Jan. 2008.

[46] S. Arnon, “Effects of atmospheric turbulence and building sway on
optical wireless-communication systems,” _Opt. Lett._, vol. 28, no. 2, pp.
129–131, Jan. 2003.

[47] A. Papoulis and S. Pillai, _Probability, Random Variables, and Stochastic_
_Processes_, ser. McGraw-Hill series in electrical engineering: Communications and signal processing. Tata McGraw-Hill, Jan. 2002.

[48] Y. Sabry, D. Khalil, B. Saadany, and T. Bourouina, “In-plane optical
beam collimation using a three-dimensional curved MEMS mirror,”
_Micromachines_, vol. 8, no. 5, p. 134, Apr. 2017.

[49] H. Yu, S. Wang, J. Fu, M. Qiu, Y. Li, F. Gu, and L. Tong, “Modeling
bending losses of optical nanofibers or nanowires,” _Appl. Opt._, vol. 48,
no. 22, pp. 4365–4369, Jul. 2009.

[50] G. Wang, C. Wang, Z. Yan, and L. Zhang, “Highly efficient spectrally
encoded imaging using a 45° tilted fiber grating,” _Opt. Lett._, vol. 41,
no. 11, p. 2398, May 2016.

[51] R. H. Hadfield, “Single-photon detectors for optical quantum information applications,” _Nat. Photonics_, vol. 3, no. 12, pp. 696–705, Dec.
2009.

[52] L. Sjulson and G. Miesenbck, “Optical recording of action potentials and
other discrete physiological events: A perspective from signal detection
theory,” _Physiology_, vol. 22, no. 1, pp. 47–55, feb 2007.

[53] T. Hendel, M. Mank, B. Schnell, O. Griesbeck, A. Borst, and D. F.
Reiff, “Fluorescence changes of genetic calcium indicators and OGB-1
correlated with neural activity and calcium in vivo and in vitro,” _Journal_
_of Neuroscience_, vol. 28, no. 29, pp. 7399–7411, jul 2008.

[54] T. Sasaki, N. Takahashi, N. Matsuki, and Y. Ikegaya, “Fast and accurate detection of action potentials from somatic calcium fluctuations,”
_Journal of Neurophysiology_, vol. 100, no. 3, pp. 1668–1676, sep 2008.

[55] J. T. Vogelstein, B. O. Watson, A. M. Packer, R. Yuste, B. Jedynak, and
L. Paninski, “Spike inference from calcium imaging using sequential
monte carlo methods,” _Biophysical Journal_, vol. 97, no. 2, pp. 636–
655, jul 2009.

[56] B. A. Wilt, J. E. Fitzgerald, and M. J. Schnitzer, “Photon shot noise
limits on optical detection of neuronal spikes and estimation of spike
timing,” _Biophys. J._, vol. 104, no. 1, pp. 51–62, Jan. 2013.

[57] X. Han, “In vivo application of optogenetics for neural circuit analysis,”
_ACS Chem. Neurosci._, vol. 3, no. 8, pp. 577–584, Jul. 2012.

[58] ICNIRP, “ICNIRP guidelines on limits of exposure to laser radiation of
wavelengths between 180 nm and 1,000 _µ_ m,” _Health Physics_, vol. 105,
no. 3, pp. 271–295, Sep. 2013.

[59] J. Jahns, Q. Cao, and S. Sinzinger, “Micro- and nanooptics - an
overview,” _Laser & Photonics Review_, vol. 2, no. 4, pp. 249–263, aug
2008.

[60] H.-M. Yang, S.-Y. Huang, C.-W. Lee, T.-S. Lay, and W.-H. Cheng,
“High-coupling tapered hyperbolic fiber microlens and taper asymmetry
effect,” _Journal of Lightwave Technology_, vol. 22, no. 5, pp. 1395–1401,
may 2004.

[61] M. Toyoshima, “Maximum fiber coupling efficiency and optimum beam
size in the presence of random angular jitter for free-space laser systems
and their applications,” _J. Opt. Soc. Am. A_, vol. 23, no. 9, p. 2246, Sep.
2006.

[62] I. S. Gradshteyn and I. M. Ryzhik, _Table of integrals, series, and_
_products_, 7th ed. Elsevier/Academic Press, Amsterdam, 2007.


**Stylianos E. Trevlakis** was born in Thessaloniki,
Greece in 1991. He received the Electrical and
Computer Engineering (ECE) diploma (5 year) from
the Aristotle University of Thessaloniki (AUTh) in
2016. Afterwards he served in the Hellenic Army in
for nine months in the Research Office as well as at
the Office of Research and Informatics of the School
of Management and Officers. During 2017, he joined
the Information Technologies Institute, while from
October 2017, he joined WCSG underthe leadership
Prof. Karagiannidis in AUTh as a PhD candidate.
His research interests are in the area of Wireless Communications, with
emphasis on Optical Wireless Communications, and Communications &
Signal Processing for Biomedical Engineering.



**Alexandros–Apostolos** **A.** **Boulogeorgos** (S11M16-SM19) was born in Trikala, Greece in 1988. He
received the Electrical and Computer Engineering
(ECE) diploma (5 year) and Ph.D. degree in Wireless
Communications from the Aristotle University of
Thessaloniki (AUTh) in 2012 and 2016, respectively.
From November 2012, he has been a member of
the wireless communications system group of AUTh.
During 2017, he joined the information technologies
institute, while from November 2017, he has joined
the Department of Digital Systems, University of Piraeus. Moreover, from October 2012 until September 2016, he was a teaching
assistant at the department of ECE of AUTh, whereas, from February 2017,
he serves as an adjunct lecturer at the Department of ECE of the University of
Western Macedonia and as an visiting lecturer at the Department of Computer
Science and Biomedical Informatics of the University of Thessaly.
He has been involved as member of Technical Program Committees
in several IEEE and non-IEEE conferences and served as a reviewer in
various IEEE journals and conferences. He was awarded with the Distinction
Scholarship Award of the Research Committee of AUTh for the year 2014,
was recognized as an exemplary reviewer for IEEE Communication Letters
for 2016 (top 3% of reviewers) and was named a top peer reviewer ( _<_ 1%) in
Cross-Field and Computer Science in the Global Peer Review Awards 2019,
which was presented by the Web of Science and Publons.
His current research interests spans in the area of wireless communications
and networks with emphasis in high frequency communications, optical
wireless communications and communications for biomedical applications.


**Nestor D. Chatzidiamantis** (S08, M14) was born
in Los Angeles, CA, USA, in 1981. He received the
Diploma degree (5 years) in electrical and computer
engineering (ECE) from the Aristotle University of
Thessaloniki (AUTH), Greece, in 2005, the M.Sc.
degree in telecommunication networks and software
from the University of Surrey, U.K., in 2006, and
the Ph.D. degree from the ECE Department, AUTH,
in 2012. From 2012 through 2015, he worked as
a Post-Doctoral Research Associate in AUTH and
from 2016 to 2018, as a Senior Engineer at the
Hellenic Electricity Distribution Network Operator (HEDNO). Since 2018, he
has been Assistant Professor at the ECE Department of AUTH and member
of the Telecommunications Laboratory.
His research areas span signal processing techniques for communication
systems, performance analysis of wireless communication systems over fading
channels, communications theory, cognitive radio and free-space optical
communications.


**George K. Karagiannidis** (M96-SM03-F14) was
born in Pithagorion, Samos Island, Greece. He received the University Diploma (5 years) and PhD
degree, both in electrical and computer engineering
from the University of Patras, in 1987 and 1999, respectively. From 2000 to 2004, he was a Senior Researcher at the Institute for Space Applications and
Remote Sensing, National Observatory of Athens,
Greece. In June 2004, he joined the faculty of Aristotle University of Thessaloniki, Greece where he
is currently Professor in the Electrical & Computer
Engineering Dept. and Head of Wireless Communications Systems Group
(WCSG). He is also Honorary Professor at South West Jiaotong University,
Chengdu, China.
His research interests are in the broad area of Digital Communications
Systems and Signal processing, with emphasis on Wireless Communications,
Optical Wireless Communications, Wireless Power Transfer and Applications
and Communications & Signal Processing for Biomedical Engineering.
Dr. Karagiannidis has been involved as General Chair, Technical Program
Chair and member of Technical Program Committees in several IEEE and nonIEEE conferences. In the past, he was Editor in several IEEE journals and from
2012 to 2015 he was the Editor-in Chief of IEEE Communications Letters.
Currently, he serves as Associate Editor-in Chief of IEEE Open Journal of
Communications Society.
Dr. Karagiannidis is one of the highly-cited authors across all areas
of Electrical Engineering, recognized from Clarivate Analytics as Web-ofScience Highly-Cited Researcher in the five consecutive years 2015-2019.


