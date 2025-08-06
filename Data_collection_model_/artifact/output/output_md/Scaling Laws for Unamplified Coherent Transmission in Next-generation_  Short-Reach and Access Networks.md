1


# Scaling Laws for Unamplified Coherent Transmission in Next-generation Short-Reach and Access Networks

Giuseppe Rizzelli, Antonino Nespola, Stefano Straullu and Roberto Gaudino, _Senior Member, IEEE_



_**Abstract**_ **—International standardization bodies (IEEE and**
**ITU-T) working on the evolution of transmission technologies**
**are still considering traditional direct detection solutions for the**
**most relevant short reach optical link applications, that are**
**Passive Optical Networks (PON) and intra-data center inter-**
**connects. Anyway, future jumps towards even higher bit rates**
**per wavelength will require a complete paradigm shift, moving**
**towards coherent technologies. In this paper, we thus study both**
**analytically and experimentally the scaling laws of unampli-**
**fied coherent transmission in the short-reach communications**
**ecosystems. We believe that, given the extremely tight techno-**
**economic constraints, such a revolutionary transition towards**
**coherent in short-reach first requires a very detailed study**
**of its intrinsic capabilities in largely extending the limitation**
**currently imposed by direct detection systems. To this end,**
**this paper focuses on the ultimate physical layer limitations of**
**unamplified coherent systems in terms of bit rate and power**
**budget. The main parameters of our performance estimation**
**model are extracted through fitting with a set of experimental**
**characterizations and later used as the starting point of a scaling**
**laws study regarding local oscillator power, modulator-induced**
**attenuation, bit rate, and maximum achievable power budget.**
**The analytically predicted performance is then verified through**
**transmission experiments, including a demonstration on a 37-km**
**installed metropolitan dark fiber in the city of Turin. Our findings**
**show that coherent detection without optical pre-amplification**
**and using PM-QPSK can tolerate optical power budget (OPB)**
**well above, for instance, the 29** _dB_ **imposed by the current PON**
**standards even at extremely high raw bit rates up to 800** _Gbps_ **.**
**PM-16QAM, on the other hand, can provide up to 190** _Gbps_ **at**
**29** _dB_ **OPB only if combined with soft FEC algorithms. Even**
**higher bit rate are also shown for the less demanding power**
**budget needed in intra-data centers links.**


_**Index Terms**_ **—Coherent Detection, Optical Fiber Communica-**
**tion, Passive Optical Networks.**


I. I NTRODUCTION

# C OHERENT technology is today the state-of-the-art forany new commercial installation in long-haul fiber sys
tems [1], [2]. For techno-economic reasons, coherent is not
yet used in the other shorter telecommunication segments,
but the situation may rapidly change. For instance, the new
standard 400ZR for inter-Data Center Interconnect (DCI) [3]
is currently introducing coherent also in the metro segment
(single span, typically up to 80 _km_ ), and it is expected to
largely reduce the costs of the required transceivers.


G. Rizzelli and R. Gaudino are with the Department of Electronics and Telecommunications, Politecnico di Torino, Torino, Italy, e-mail:
giuseppe.rizzelli@polito.it.
A. Nespola and S. Straullu are with LINKS Foundation, Torino, Italy.



Moreover, also other short distance market segments are
today rapidly approaching the typical bit rate limitations
imposed by traditional intensity modulation-direct detection
(IM-DD) solutions [4]–[6], in particular in optical access
networks based on PON architectures or intra-DCI links. In

this paper, we thus study the ultimate scaling laws of coherent
transmission for a potential future use in these short-reach
communications scenario, focusing achievable bit rates vs.
physical layer parameters.
For what concerns PON, the standardization committees
in IEEE and ITU-T are today working towards realizing a
new generation of standards for PON transmission at 25 and
50 Gbps per wavelength [7], [8], stretching DD systems to
their limits, also due to the fact that PON has a very high
requirement in terms of optical power budget (OPB) (at least
29 _dB_ ) [9], and of resilience to chromatic dispersion. The next
leap in bit rate (100 Gbps per wavelength or more) will thus
be increasingly difficult if sticking with DD.
Similarly, for what concerns DCI, IEEE is rapidly moving
towards 100G per wavelength using DD PAM-4, but a jump
to even higher bit rate per wavelength relying on DD seems
difficult, in this case mostly for the resulting bandwidth
limitation in the opto-electronics.
A jump towards coherent technologies may be the next
move in both sectors. However, the cost constraints for PON
and DCI (particularly for intra-DCI transceivers) are so tight
that such a revolutionary paradigm shift may be envisioned
only if it ensures a long term and ample roadmap towards
ultra high bit rate. We believe that our present study on the
physical layer ultimate limitations of coherent in short-reach
can be of interest for system vendors and telecom operators,
when and if they are willing to consider the new technology.
In this paper, we focus in particular on finding, through
analytic formulas and by practical experiments, the maximum
bit rates achievable using coherent technologies but without
any optical amplification, that is, maintaining the ”passive”
paradigm of the two main short reach application scenarios
(PON and DCI). It is interesting to note that current efforts
towards 50G-PON [7] are considering DD systems but only
after introducing optical amplifiers (either as boosters or preamplifiers, using semiconductor optical amplifiers), while coherent may allow again avoiding optical amplifiers, as shown
in this paper, thus partially reducing the cost-gap between DD
and coherent transceivers.

We consider here a full implementation of coherent systems
having the same transceiver architectures that are today used


2


Fig. 1: Experimental setup of the coherent system. CW: continuous wave. AWG: arbitrary waveform generator. _P_ _L_ _[CW]_ :
continuous wave optical power of the lasers. _V_ _pp_ : peak-to-peak voltage. OPB: optical power budget. LO: local oscillator. BS:
beam splitter. PBS: polarization beam splitter. _P_ _s_ : received signal optical power. TIA: transimpedance amplifier.



for long-haul, including all the required Digital Signal Processing (DSP) for phase recovery and dispersion compensation

[10], while we do not consider ”ad-hoc” simplified solutions
for coherent over short-reach which are largely present in the
literature [11], [12], but are often not suitable for target bit
rates well above 100 Gbps per wavelength and/or for high
OPB. However, for intra-data center applications, with target
length up to 2 km, the accumulated chromatic dispersion can
be sufficiently low [13] to avoid having a dedicated DSP stage
for dispersion compensation, leaving this task to the adaptive
equalizer, and thus reducing the ASIC footprint and power
consumption. An analysis on cost, complexity and power
consumption of the optoelectronic+ASIC is mentioned in the
paper conclusions, but it is outside the main scope of this
paper. It is anyway worth mentioning that pre-commercial
proposal for coherent in short reach starts to appear, as
reported in [14].

We will show in our study that the unamplified coherent
transmission can work well above 100 Gbps per wavelength
even at the very high required PON OPB, and even more for
DCI. The paper focuses on finding scaling laws towards higher
bit rates related to fundamental noise (transmitter Relative
Intensity Noise (RIN), thermal noise, shot noise), passive
components attenuation and target Bit Error Rate (BER). To
this end, we did not consider in the analytical derivation any
effect related to opto-electronic bandwidth limitations since
we want to focus mostly on physical fundamental limitations
(i.e. on the key noise sources), observing that in the history
of optical transceivers, any major jump in bit rate (10G, 40G,
100G) has always been achieved by a breakthrough in devices
bandwidth.

Moreover, for what concerns possible application in the
PON area, we did not consider yet in our present work
any issue related to PON upstream burst-mode transmission

[15], [16]. Burst-mode coherent receivers are still an open
topic, even though several preliminary works are available in
the literature [17]. The results presented in this paper thus
apply directly to PON downstream transmission, and more in
general to PON architectures based on a Point-to-Point (P2P)
approach, in which a ultra-high speed Optical Network Unit
(ONU), for instance for mobile front-hauling applications,
operates on a dedicated pair of wavelengths per each of the



two directions, as it was already envisioned for the NG-PON2
standard in its P2P flavour.
We discuss in our paper on the scalability of non-amplified
coherent receivers in terms of baud rate, in a short-reach
environment, showing novel results for advanced modulation
formats, such as PM-16QAM and PM-64QAM, and detailed
experimental validation of the analytic formula our work is
based upon.
This paper is organized as follows. In Section II we
introduce an analytical performance model of a standard
coherent receiver without optical amplification and, in parallel,
its experimental confirmation on a setup running PM-QPSK
and PM-16QAM transmission at 28 _GBaud_ . In Subsection
II-A, we present the results of the modulation peak-to-peak
voltage experimental optimization. By fitting the experimental
results with the analytical ones, we extract a set of optimal
realistic parameters for the model. In Section III we use
these parameters to run a detailed analysis of an amplifierless coherent short-reach system, showing the scaling laws that
describe the maximum achievable OPB as a function of the

raw bit rate, for different transmission scenarios. In Section IV
we make some considerations on the validity of the analytical
results and show the outcome of a practical implementation of
the system with transmission experiments on 37-km installed
dark fiber. Lastly, in Section V we make further considerations
on the practical implementation of such system and show how
varying the main system parameters affects the performance
in terms of the maximum admissible OPB.


II. E XPERIMENTAL S ETUP AND A NALYTICAL M ODEL


Our analysis of coherent for short-reach starts from a
set of laboratory experiments that are then used to validate
an analytical performance model for unamplified coherent
transmission. Fig. 1 shows our experimental setup comprising
an optical modulator to generate PM-QPSK or PM-16QAM
signals, a standard single mode fiber (SMF) and a commercial,
dual-polarization coherent receiver. We study performance in
terms of BER and maximum achievable OPB as a function of

several system parameters, such as CW laser power, component attenuation, baud rate and fundamental opto-electronics
noise sources but without optical amplification, as typically
envisioned for short reach applications.


All DSP functionalities at the transmitter and receiver

side are implemented using the well-known off-line processing approach, including typically used routines such as
a Viterbi&Viterbi algorithm for carrier phase recovery [13]
and an adaptive equalizer with 2x2 butterfly-structured FIR
filters [18] for polarization impairments compensation. In our
setup, an external cavity laser (ECL) at the transmitter side
generates a continuous wave signal at 1550 _nm_ which is
then sent to a Lithium-Niobate dual arm and dual polarization
Mach-Zehnder external optical modulator (EOM) operating in
single-drive push-pull mode driven by a 92 _GS/s_ arbitrary
waveform generator (AWG) working as a four output digitalto-analog converter (DAC) to generate PM-QPSK or PM16QAM signals. The input digital stream is a pseudorandom
binary sequence (PRBS) of degree 15.
The OPB is varied through a variable optical attenuator
(VOA), either in a ”back-to-back” (B2B) transmission configuration, or over 37 _km_ of metro-network dark fiber installed
underneath the city of Turin, which was intentionally selected
in our experiments to check our results in a realistic environment. The 37 _km_ link includes in fact many (relatively old)
connectors and crosses several central offices. The coherent
receiver is a commercial one (FIM24706 by Fujitsu) with a
22 _GHz_ 3dB bandwidth. The four electrical signals at the
transimpedence amplifiers (TIAs) output are then digitized
through a real time oscilloscope serving as an analog-to-digital
converter (ADC) running at 200 _GS/s_ and post-processed
after proper downsampling at two samples per symbol through
an off-line DSP routine in Matlab [®] .

The experiments, as shown in the following, were instrumental to validate the model performance for unamplified
coherent receiver reported in [19] and confirmed in [20],

[21], which we used (with some upgrades) in the following
Section III to derive some general scalability laws. We briefly
report here the main results of the performance estimation
introduced in [19], which derives the equivalent signal-tonoise ratio (SNR) on each of the four output electrical signals
(corresponding to each of the four available quadratures), in
terms of the relevant system parameters:



3


noise current density (IRND in _pA/√Hz_ ) of a single tran
simpedance amplifier, _B_ _eq_ _[RX]_ is the effective noise bandwidth
of the receiver, _q_ is the electron charge and _RIN_ is the
LO RIN parameter. Finally, the _SNR_ _Q_ parameter in Eq.(1)
accounts for the additional implementation penalties occurring
in a high-speed coherent system such as quantization noise,
phase noise, imperfect constellation generation, which are usually signal power-independent effects. We added the _SNR_ _Q_
contribution (which was not present in the model developed
in [19]) since in most experimental cases we found that the
BER curves as a function of the received optical power may
exhibit an error floor at low BER values.
Using Eq. (1) we then derived BER values according to the
following well-known Equations for three modulation formats
of interest:



�


�



_BER_ _QP SK_ = [1]

2 [erfc]



_BER_ _QP SK_ = [1]



��



_SNR_ _RX_


2



_BER_ 16 _QAM_ = [3]

8 [erfc]



_BER_ 16 _QAM_ = [3]



� ~~�~~



_SNR_ _RX_


10



�



(3)


(4)


(5)



_BER_ 64 _QAM_ = [7]

24 [erfc]



_SNR_ _RX_


42

��



_SNR_ _RX_ = _P_ _s_
_Pσ_ _L_ _[CW]_ _th_ [2] + _P_ _L_ _[CW]_ _· σ_ _n_ [2] _LO_ _· CMRR_ + _σ_ _shot_ [2] [+] _SNRP_ _s_ _Q_



(1)



To validate this analytical model for BER performance
estimation, we run a set of experimental measurements on
the coherent setup of Fig. 1 for both PM-QPSK and PM16QAM modulation and different LO power levels, and then
optimized the model parameters to obtain the best fitting
between analytic and experimental results. The symbol rate
used in the experiments was _D_ = 28 _GBaud_ . At the
transmitter, digital pre-filtering was used to obtain a squareroot-raised-cosine (SRRC) spectrum with a roll-off equal to
0.2. The baud rate _D_ = 28 _GBaud_ was selected on purpose in
order to test the performance of the system without significant
opto-electronic bandwidth limitations.
The obtained experimental results are shown in Fig. 2
in terms of BER (obtained in off-line processing by error
counting on six PRBS repetitions) vs. received average optical
power _P_ _s_ at the input of the coherent receiver, for several
LO powers and for the two modulation formats (PM-QPSK
and PM-16QAM). On the same figure, we superimpose the
curves obtained by the analytical model expressed by Eq.(1),
(3), (4), in which the values of the four free parameters
( _R_, _CMRR_, _i_ _T IA_ and _SNR_ _Q_ ) were obtained by a least
mean square numerical fitting running simultaneously on all
experimental curves shown in Fig. 2. The resulting numerically
fitted values are shown in Table I, and give a very good
agreement with the experimental BER sensitivity curves for
all 10 curves reported in Fig. 2. The rest of the paper is
based on this excellent matching between experiments and
analytical model, allowing us to derive in next Sections general
scaling laws for non-amplified coherent receivers. We also
set _RIN_ = _−_ 145 _dB/Hz_ (as specified in the used laser
datasheet), while for the overall receiver noise bandwidth
we set _B_ _eq_ _[RX]_ = 0 _._ 6 _· D_, where _D_ is the system baud rate.



where _P_ _s_ is the received average signal optical power, _P_ _L_ _[CW]_ is
the continuous wave (CW) optical power of the local oscillator
(LO), _CMRR_ is the Common Mode Rejection Ratio of the
balanced photodetector, _σ_ _n_ [2] _LO_ [is the variance of the LO RIN]
contribution, _σ_ _th_ [2] [is the variance of the TIA thermal noise]
and _σ_ _shot_ [2] [is the variance of the shot noise generated in the]
photodetection process. These terms can be expressed as:


_T IA_ _[·][ B]_ _e_ _[RX]_ _q_ _eq_ _eq_
_σ_ _th_ [2] [=] _[ i]_ [2] ; _σ_ _shot_ [2] [=] _[q][ ·][ B]_ _[RX]_ ; _σ_ _n_ [2] _LO_ [=] _[ RIN][ ·][ B]_ _[RX]_
8 _· R_ [2] 2 _· R_ 2

(2)


where _R_ is the overall responsivity (in [ _A/W_ ]) of the
coherent receiver (which includes the coherent receiver passive
losses before the photodiodes), _i_ _T IA_ is the input-referred


Fig. 2: BER vs. received signal power for different local oscillator powers _P_ _L_ _[CW]_ and two modulation formats (PM-QPSK
and PM-16QAM) at 28 _GBaud_ . Solid lines: experiments.
Dashed lines: analytical model.


This is a good estimation of the equivalent bandwidth for
the full receiver, including the DSP adaptive equalizer. In our
experiments at 28 _Gbaud_, we verified that, even though the
coherent receiver bandwidth is 22 _GHz_, then the adaptive
equalizer (running at two samples per symbol) converges in
our experiments to an optimal bandwidth approximately equal
to _B_ _[RX]_ = 0 _._ 6 _· D_ .
_eq_
The parameters optimization yielded a set of consistent
parameters shown in Table I. For instance, the responsivity
value _R_ = 0 _._ 07 _A/W_ is perfectly in line with our coherent receiver datasheet, which declares values greater than _R_ = 0 _._ 04
_A/W_ (we remind that for coherent receivers this parameter is
not the usual photodiode responsivity, but it is an equivalent
responsivity that also takes into account the loss introduced
by the optical passive elements placed before the photodiode,
i.e. polarizing beam splitters and optical hybrid). Similarly,
the fitting on the IRND parameter gives _i_ _T IA_ = 19 _pA/√Hz_,

which is again a typical value for high speed TIAs. Parameters
in Table I will be used as the starting point for the scalability
analysis introduced in the following Section, whose goal is to
determine accurate scaling laws for future coherent detectionbased short-reach systems on a much larger set of values
compared to the one we were able to span in our experiments.


TABLE I: Model parameters extracted through fitting.


**Parameter** **Value** **Unit**


_R_ 0.07 _A/W_

_CMRR_ -20 _dB_
_i_ _T IA_ 19 _pA/√Hz_

_SNR_ _Q_ 18.4 _dB_


_A. Insertion loss under modulation_


In the previous Section, we were able to obtain a characterization of an unamplified coherent receiver in terms of



4


BER vs. received optical power. The overall available power
budget in an unamplified short-reach system is also strictly
related to the average optical power available at the output
of the optical modulator at the transmitter which, in turn,
for PM-QPSK and PM-16QAM depends on the driving peakto-peak voltage ( _V_ _pp_ ) applied to the modulator, in particular
in relation to the _V_ _π_ of the modulator itself. Hence, for the
following analysis we define the “modulation index” parameter
as _m_ _index_ = _V_ _pp_ _/V_ _π_ .
For a fixed laser CW power=14 _dBm_, Fig. 3 shows on
the left _y_ axis the resulting transmitted optical power at the
modulator output, while the right _y_ axis reports the received
sensitivity at a BER target level of 4 _·_ 10 _[−]_ [3], both as a function
of the modulation index. As expected, the modulated output
power increases with _V_ _pp_, saturating above 2 _· V_ _π_ at the input
electrical port of the modulator.


Fig. 3: Transmitted optical power (left axis labels) and receiver
sensitivity @ _BER_ = 4 _·_ 10 _[−]_ [3] (rigth axis labels) vs. the ratio
between peak-to-peak voltage and _V_ _π_ . Solid lines: 28 _GBaud_
PM-QPSK modulation. Dashed lines: 28 _GBaud_ PM-16QAM
modulation. _P_ _L_ _[CW]_ = 14 _dBm_ .


Fig. 4: Maximum achievable OPB at _BER_ = 4 _·_ 10 _[−]_ [3] as a
function of the ratio between peak-to-peak voltage and _V_ _π_ .
Black curve (circles): 28 _GBaud_ PM-QPSK modulation. Red
curve (squares): 28 _GBaud_ PM-16QAM modulation.


The received sensitivity remains constant vs. _m_ _index_ in the
PM-QPSK case, since there is no significant signal distortion
when increasing _V_ _pp_ inside the analyzed experimental range of
Fig. 3a, due to the fact that PM-QPSK uses a binary signal on


each of the four quadratures of the modulator. On the contrary,
for PM-16QAM, the receiver sensitivity starts degrading for
high _m_ _index_, since the 4-PAM signal to be applied to each
of the four quadratures in the PM-16QAM case becomes
distorted when the modulation swing becomes comparable
to 2 _· V_ _π_ (we did not use any transmitter non-linearity precompensation in our experiments).
The following Fig. 4 re-interprets the results shown in Fig. 3
in terms of the achievable OPB, defined here as the difference
between the modulator output power and the sensitivity of
the receiver. For PM-16QAM, an optimum is evident around
_m_ _index_ = 2, while there is not yet an optimum for PMQPSK in the spanned _V_ _pp_ range up to 3 _V_ _π_, even though a
saturation is evident, and no further gain would be expected for
even higher (and by the way impractical) _V_ _pp_ . For PM-QPSK,
performance keeps (slightly) improving above _m_ _index_ = 2
since for this modulation format the electrical signal on each
of the four quadratures is a two-level signal. Thus, in the
presence of mild bandwidth limitations in the opto-electronics
(electrical driver and optical modulator), as it happens in
our experiments, it is known that overdriving the external
modulator cleans the binary eye diagrams, since it compresses
the signal imperfections in the high and low levels. The graphs
in Fig. 4 can be useful for a hardware transceiver designer to
find the best trade off in terms of required voltage swing at
the input of the modulator between the cost of the electronic
driver and the achievable OPB performances.
In order to make some considerations on the best and a

sub-optimal case scenarios, the experimental results presented
in Section IV have been obtained for only two _m_ _index_ values
for the two modulation formats, namely 0.9 and 2.7 for PMQPSK, and 0.9 and 1.5 for PM-16QAM.


III. A NALYTICAL R ESULTS


In this Section, we first analyze the performance of ultrahigh-speed coherent short-reach systems at different baud
rates and then we study their scalability under some realistic
assumptions. We consider all the noise contributions described
and experimentally measured in previous Sections, while we
do not assume any significant bandwidth limitation when we
scale the baud rate up to higher values. The goal of this section
is to find ultimate scaling laws in terms of achievable bit rates
and OPB limited by intrinsic noises in an unamplified coherent receiver, but not limited by opto-electronic components
bandwidth.

Fig. 5 shows the tolerable OPB as a function of the laser
CW power _P_ _L_ _[CW]_ . We assume the same laser technology is
used both for the LO and the transmission laser, therefore
_P_ _L_ _[CW]_ corresponds to the LO power and to the modulator
input power as well. Fig. 5 reports the resulting curves at
two different BER targets: _BER_ _target_ = 4 _·_ 10 _[−]_ [3] assuming
the receiver is equipped with a hard-decision forward error
correction (HD-FEC) algorithm, and _BER_ _target_ = 2 _·_ 10 _[−]_ [2]

for a more advanced soft-decision FEC (SD-FEC). The actual
transmitted power is determined by the total modulator loss
under modulation shown in Fig. 6, which in turn was derived
from Fig. 3. The overall loss introduced by the modulator is



5


intended as the sum of its passive intrinsic insertion loss and
the attenuation associated with the modulation process, which
depends on the modulation index. At the considered optimal
voltages, the measured modulator loss is 18.2 _dB_ and 14 _dB_
for PM-16QAM and PM-QPSK modulation respectively.
We have investigated four different configurations:

1) Dual polarization PM-16QAM at 56 _GBaud_, 448 _Gbps_
gross bit rate, for 400G.
2) Dual polarization PM-QPSK at 56 _GBaud_, 224 _Gbps_
gross bit rate, for 200G.
3) Dual polarization PM-QPSK at 28 _GBaud_, 112 _Gbps_
gross bit rate, for 100G.
4) Single polarization QPSK at 56 _GBaud_, 112 _Gbps_ gross
bit rate, for 100G. In this case the modulator loss was

set to 10 _dB_ .


Fig. 5: Maximum achievable OPB as a function laser power
_P_ _L_ _[CW]_ for the four cases under consideration. Solid lines:
_BER_ = 4 _·_ 10 _[−]_ [3] (HD-FEC). Dashed lines: _BER_ = 2 _·_ 10 _[−]_ [2]

(SD-FEC).


Fig. 6: Attenuation introduced by the modulator as a function
of the ratio between peak-to-peak voltage _V_ _pp_ and _V_ _π_ . Black
curve (circles): PM-QPSK modulation. Red curve (squares):
PM-16QAM modulation.


According to our model, with the exception of PM-16QAM
modulation at 56 _GBaud_ discussed later, in all the other cases
coherent systems can provide OPB in excess of, for instance,
the 29 _dB_ target required by the ITU-T optical distribution
network class N1, for laser powers _P_ _L_ _[CW]_ as low as 10 _dBm_
and for both BER targets. Increasing laser power enables even
higher OPB classes, such as the 31 _dB_ of Class N2. Assuming


an even higher, but still practical laser power of 16 _dBm_,
the maximum admissible OPB would be greater than 36 _dB_,
which would allow for an extra system margin to account
for other system impairments not considered in this work,
such as phase noise, burst mode implementation or component
imperfections.
Among the four considered configurations, PM-16QAM at
56 _GBaud_ for 400G scenario is the only one that is critical
in terms of OPB for PON applications. In fact, even assuming
_P_ _L_ _[CW]_ =16 _dBm_, the highest achievable OPB is about 27 _dB_
even using SD-FEC. It should be anyway mentioned that
ITU-T and IEEE are considering splitting ratio smaller that
64, and thus a lower OPB target, in future architectures for
fronthauling PON. Moreover, 23 _dB_ OPB can ensure successful 400G transmission in most of the short-reach system
configurations, including inter- and intra-data center, which
have much less demanding OPB requirements than PON, but
target even higher bit rates.


Fig. 7: OPB as a function of the raw bit rate for three
modulation formats. Solid lines: _BER_ = 4 _·_ 10 _[−]_ [3] (HD-FEC).
Dashed lines: _BER_ = 2 _·_ 10 _[−]_ [2] (SD-FEC). The laser power is
set to _P_ _L_ _[CW]_ = 14 _dBm_ .


In order to get an even more general view, we show in Fig.
7 the achievable OPB as a function of the raw bit rate at the
two BER targets, when laser power _P_ _L_ _[CW]_ is set to 14 _dBm_,
for four modulation formats including a more advanced PM64QAM. In terms of general scalability laws of unamplified
coherent, this is the most important graph of our paper. It
should be remembered that here we did not consider any
bandwidth limitation even at extremely high baud rate, so Fig.
7 is to be interpreted as a quite ideal scaling laws curve. In
fact, the right end side of the graph would require baud rate
(and thus available analog bandwidth) that are for the moment
impractical, even though some pioneering experiments are
today showing baud rates going towards 100 _GBaud_ [22].
Assuming the typical 29 _dB_ OPB target for PON, Fig.
7 shows that QPSK modulation in dual-polarization configuration seems to be the best option, even at extremely high
raw bit rates up to 800 _Gbps_ and with simpler, less powerhungry HD-FEC algorithm. On the other hand, PM-16QAM
transmission can be taken into consideration only for bit rates
up to 190 _Gbps_ and only when very tight system constraints
can be tolerated, such as the use of SD-FEC algorithm and no



6


additional system margin. Increasing _P_ _L_ _[CW]_ to 16 _dBm_ would
allow for bit rates up to approx. 260 _Gbps_ at 29 _dB_ OPB.
In DCI transmission, the required OPB is sensibly lower
than in PON, so that all the investigated modulation formats
offer ample margin to allow for high-speed communication.
For instance, Fig. 7 shows that PM-64QAM can enable high
raw bit rates up to 400 _Gbit/s/λ_ while still ensuring OPB
above 14 _dB_, which could be allocated to take into account
the losses due to physical phenomena (e.g. propagation, connectors, nonlinear effects), but also the penalty introduced by
novel techniques for power consumption reduction such as
DSP-free operations [23] or self-coherent detection [24].
In both cases, PM-16QAM and PM-64QAM would be
interesting since for the same bit rate as PM-QPSK they
require significantly lower baud rate and, consequently, lower
analog bandwidth in the transceivers.
All the OPB curves at the HD-FEC threshold in Fig. 7
show an inflection point at high bit rates where the system
performance quickly degrades for increasing bit rate. This is
due to the _SNR_ _Q_ parameter in Eq. (1) which produces a
floor in the sensitivity curves of BER as a function of the
received signal optical power. In our model, we extracted
_SNR_ _Q_ through fitting with the experimental curves at 28
_GBaud_ and then scaled it inversely to the baud rate to
match the conditions of our experimental measurements. In
fact, our DAC and ADC run at fixed sampling rates (92 and
200 _Gsample/s_ respectively) but the DSP then applies a
downsampling to two samples per symbol, effectively low-pass
filtering the received signal and thus progressively reducing the
variance of quantization noise for increasing baud rates. It is
worth mentioning that this would not be the case in a realistic
installed system, where DACs and ADCs are usually chosen
in accordance to the baud rate the system has to work at.


Fig. 8: OPB as a function of the raw bit rate for three
modulation formats. Solid lines: with _i_ _T IA_ ( _B_ ) = _i_ _T IA_ ( _B_ 0 ) _∗_
( _B/B_ 0 ) _[x]_ . Dashed lines: with _i_ _T IA_ ( _B_ ) = 19 _pA/√Hz_ . The

laser power is set to _P_ _L_ _[CW]_ = 16 _dBm_ . _BER_ = 4 _·_ 10 _[−]_ [3] (HDFEC). Legend in Fig. 7 applies also here.


Another important parameter in a coherent receiver is the
IRND _i_ _T IA_ that represents the TIA-induced thermal noise
contribution. The results in Fig.7 were obtained for a fixed
_i_ _T IA_ = 19 _pA/√Hz_ value extracted through the fitting

procedure. However, literature results suggest that IRND tends
to slightly increase for higher bandwidth TIA. Since we want


to study in this paper the scalability for a wide range of
bandwidths, we further investigate on this point. A detailed
literature review of transimpedance amplifiers performance
including noise current spectral density and bandwidth can
be found in [25] for different technologies and architectures.
Starting from the devices listed in Table I in [25], and after
removing two ”outlier” values, we have extrapolated through
linear polynomial fitting a relation between the bandwidth
of a TIA and its noise current density (the _i_ _T IA_ parameter)
based on the state of the art. The inset in Fig. 8 shows the
parameter for the devices reported in [25] (blue dots), the
result of a linear polynomial fitting on the set of published
performance (solid line) and the curve (dashed line) describing
the relation _i_ _T IA_ ( _B_ ) = _i_ _T IA_ ( _B_ 0 ) _∗_ ( _B/B_ 0 ) _[x]_ where _B_ is
the TIA bandwidth, _B_ 0 is the bandwidth of our coherent
receiver (22 _GHz_ ), _i_ _T IA_ ( _B_ 0 ) is the TIA noise current density
extracted through fitting in section II (19 _pA/√Hz_ ) and _x_

is the polynomial coefficient returned by the linear fitting
procedure.
A comparison of OPB vs raw bit rate curves obtained with a
variable _i_ _T IA_ ( _B_ ) parameter and with the constant _i_ _T IA_ ( _B_ ) =
19 _pA/√Hz_ is shown in Fig. 8. The two sets of curves are

almost perfectly superimposed highlighting that, at least for
high values of the LO power (16 _dBm_ in this case), the effect
of the thermal noise variation with the receiver bandwidth

is practically negligible, since the system performance for
increasing bit rate is limited by other noise sources. Anyway,
for lower LO power our proposed scaling law for _i_ _T IA_ ( _B_ )
can have a practical relevance.


IV. E XPERIMENTAL V ALIDATION ON AN INSTALLED FIBER

METROPOLITAN TESTBED


An experimental confirmation of the results depicted in
Fig. 5 and Fig. 7 can be obtained by comparison with Fig.
4. For PM-QPSK at _m_ _index_ = 2 _._ 7 (the considered optimal
modulation index) the OPB at _BER_ = 4 _·_ 10 _[−]_ [3] is 37.51 _dB_
in Fig. 4, whereas it is 37.13 _dB_ both from Fig. 5 (solid red
curve at 14 _dBm_ LO power) and From Fig. 7 (solid red curve
at 112 _Gbps_ ). For PM-16QAM at _m_ _index_ = 1 _._ 5 the OPB at
_BER_ = 4 _·_ 10 _[−]_ [3] is 25 _dB_ in Fig. 4 and 24.81 _dB_ in Fig. 7
at 224 _Gbps_ . Slight discrepancies can be due to a non perfect
parameter fitting, but also to a slightly different LO power in
the experiments as opposed to the ideal power considered in
the model.

Results depicted in Fig. 7 have also been experimentally
verified in a realistic short-reach scenario for both PM-QPSK
and PM-16QAM modulation in back-to-back transmission and
over a 37 _km_ installed metropolitan dark fiber optical link.
We could only perform measurements at 28 _GBaud_ due to
available hardware. The results are shown in Fig. 9. For both
modulations no significant impairment can be observed when
a 37 _km_ fiber link is considered, with respect to the backto-back condition. The sensitivity (solid) curves are perfectly
superimposed on the back-to-back (dashed) curves, showing
negligible detrimental effects due to propagation in the fiber.
Moreover, the coherent receiver sensitivity is affected by
the modulation peak-to-peak voltage only to a small extent.



7


Fig. 9: Comparison of sensitivity curves in back-to-back
(dashed) and with transmission over 37 km of installed dark
fiber (solid), for the two modulation formats at 28 _GBaud_
and for the best and a sub-optimal modulation index.


Nevertheless, as already stated in Section II-A, the decrease in
sensitivity is counterbalanced by the reduced insertion loss of
the modulator, which results in an overall better performance
in terms of achievable OPB.


V. E XAMPLES OF P RACTICAL I MPLEMENTATION OF O UR

M ODEL

In this Section, we show as an example the application
of our model to predict and optimize the performance of
specific transceiver architectures for inter-data center coherent
transceivers. For instance, some recently developed integrated
transceivers are equipped with a single laser followed by a
splitter that feeds the signal modulator and the local oscillator

[26] as shown in the inset of Fig. 10c. In the following, we use
our model to predict system performance of this architecture
and to optimize the splitting ratio after the laser. Moreover,
to extend the scope of the paper to a wider range of possible
component parameters, we show in the folllowing three graphs
for the specific case of 28 _GBaud_ PM-16QAM modulation
at the SD-FEC threshold, the achievable OPB when changing
three of the most relevant system parameters: laser power,
TIA noise current and RIN. We define the split ratio as
_ρ_ = _P_ _sig_ _/P_ _laser_, where _P_ _sig_ is the signal power at the external
modulator input and _P_ _laser_ is the total power emitted by the
laser before the splitting stage (Fig. 10c).
The contour plot of OPB as a function of the split ratio and
of the CW laser power is depicted in Fig. 10a. The optimal
split ratio strongly depends on _P_ _laser_ starting from 65% for
low _P_ _laser_ and moving towards 80% for very high _P_ _laser_,
suggesting that the impact of increased RIN contribution has
to be mitigated by re-balancing the signal and LO power at
the receiver (see Eq. (1)). For a 16 _dBm_ CW laser power the
achievable OPB is about 28 _dB_ with a split ratio in the range
70-80%.

The effect of different IRND values on the optimal split
ratio is shown in Fig. 10b for a 16 _dBm_ CW laser power.


For low _i_ _T IA_ values, the optimal ratio is again in the order of
80%, but reduces down to about 60% when the thermal noise
becomes dominant. Finally, Fig. 10c shows how RIN affects
the optimal split ratio and the overall OPB. As expected, when
the RIN coefficient is low, a stronger LO is advantageous,
whereas for high RIN values the optimal split ratio moves
towards a higher percentage of signal power. Similar results
were obtained (but not shown for space limitations), and
therefore similar conclusions can be drawn for the other three

modulation formats under analysis, regardless of the selected
FEC threshold.


Fig. 10: a) OPB as a function of split ratio and CW laser power.
b) OPB as a function of split ratio and TIA noise current
density for 16 _dBm_ laser power. c) OPB as a function of
split ratio and laser RIN for 16 _dBm_ laser power. 28 _GBaud_
PM-16QAM modulation at _BER_ = 2 _·_ 10 _[−]_ [2] (SD-FEC).


VI. D ISCUSSION AND C ONCLUSION

In the mid-to-long-term timeframe assumed in our analysis,
several techno-economic factors will affect the decision on

whether or not coherent technologies will replace DD for
short-reach. It seems anyway unlikely that IM-DD systems
will be able to cope with the growing traffic demand well
beyond 100G _/λ_ without the need to sensibly increase their
complexity and cost [27]. In our opinion, a turning point can
be 400G per wavelength for short reach data center solutions,
and 100G+ for access since at this data rate chromatic dispersion and power budget become exceedingly critical for DD.



8


Current IM-DD higher speed standards, for instance, envisage
multiple lanes (wavelength or parallel fibers) and/or optical
amplification to ensure the same aggregate bit rate provided
by a single-channel coherent system, resulting in additional
hardware components coupled with some form of DSP both
at the transmitter and receiver side, which may reduce the
cost-effectiveness of DD solutions.

Moreover, extensive research is today being performed on
hardware and software solutions targeting power/cost reduction of coherent technology in the mid-to-long-term. Studies
on self-coherent systems [28], [29], DSP-free configurations

[23], low-power DSP [30], optical signal processing [23],

[28], narrow-linewidth semiconductor low-cost lasers [31] and
integration [32] are achieving ground-breaking results that
will likely pave the way to the introduction of coherent in
short reach communications. Some specific techno-economic
studies tailored for 400G have shown that a single-wavelength
coherent solution has very similar power consumption and
ASIC footprint of a 4 lanes 100G DD solution [33].
Given the ongoing ASIC power consumption and complexity improvements [33]–[35], one of the remaining issues
related to the transition from DD to coherent is related to the

quality of the lasers in terms of low linewidth for phase noise
requirements. Currently, coherent transmission normally uses
costly external cavity lasers ( _<_ 100 kHz linewidth). However,
chances are that as technology improves, low-cost lasers
with these features will become available. Moreover, at least
for QPSK modulation, experiments have already shown the
possibility of using lower cost DFB lasers [36].
The tolerance to laser linewidth is, thus, one of the major
issues to be solved to enable the use of coherent for short

reach communications. Nevertheless, recent works show:


_•_ For QPSK modulation the tolerance is very high. Total
linewidths up to tens of MHz can be allowed by using
appropriate phase estimation methods such as maximum
a posteriori or Wiener filter-based [37].

_•_ A 1 _dB_ SNR penalty is achieved at the soft-FEC
threshold in 32 _GBaud_ coherent systems when the total
linewidth (transmission laser + local oscillator) is 9.6
_MHz_ or 1.8 _MHz_ for 16-QAM and 64-QAM modulation respectively, by using a non-linear least squares
method [38].

_•_ The total linewidth tolerance at 1 _dB_ SNR penalty and
BER=10 _[−]_ [3] for a 32 _GBaud_ PM-16QAM system is about
4 _MHz_ when a blind phase search based algorithm is
used [39].
Thus, the laser linewidth seems to be of great concern
only for higher order modulation formats such as 64-QAM,
provided that a proper carrier phase estimation algorithm is
used. Moreover, the impact of phase noise reduces with the
data rate [37]–[39], which helps envisaging the use of low-cost
DFB lasers for high-speed short-reach coherent communications thanks to the high available power budget shown in our

paper.
A roadmap from traditional DD transceivers to coherent
transceivers in short-reach will require a complete revolution
in the techno-economics of such systems, mostly in terms of
opto-electronic components and on the DSP in the transceivers


ASIC chipsets. On the contrary, regarding the protocol stacks,
and in particular regarding interoperability issues, the changes
for the Physical Media Dependent (PMD) and the Physical
Medium Attachment (PMA) sublayers would be relatively
limited, even though to be considered in detail. For instance,
the initial bootstrap of a coherent receiver will need a relatively long training sequence for the initial settings of the
local oscillator central frequency and then for setting the RX
adaptive equalizer initial taps condition.


In conclusion, we have given general scaling laws for
unamplified ultra-high speed coherent short-reach systems,
showing results that may allow vendors and telecom operators
in the PON and DCI areas to drive their decision on which

bit rate will require a complete paradigm change from DD to
coherent in short-reach.


To do so, we have extended a previously introduced [19]
analytical model for predicting the performance of unamplified
full coherent receiver affected by shot, thermal and RIN
noise sources by including the influence of additional powerindependent implementation factors, through the term _SNR_ _Q_
in Eq. (1). We have validated our model and optimized its
parameters to obtain the best fitting with experimental results
for two different modulation formats, PM-16QAM and PMQPSK. The model-predicted coherent receiver sensitivity has
proven to be in excellent agreement with the experimental
results. We have also performed an experimental optimization
of the modulation peak-to-peak voltage finding the best operating conditions in the linear regime of the electro-optical
modulator.


The model has then been used to generate scaling laws for
amplifier-less coherent detection-based high-speed short-reach
networks showing that 100G and 200G per wavelength are
at hand from a power budget perspective, when single- or
dual-polarization QPSK modulation is used, providing also a
conspicuous additional system margin of more than 8 _dB_ over
the typical 29 _dB_ OPB required by modern PON standards.


Our findings also highlight that PM-16QAM modulation
could be used to reach 190 _Gbps_ speed at the 29 _dB_ OPB
threshold, but only in combination with advanced SD-FEC algorithms and high laser power level. Nonetheless, PM-16QAM
seems to be largely suitable for short-reach systems that
require less than 23 _dB_ OPB at 400G. In DCI communication,
where the OPB requirement can be further relaxed, the use of
a more advanced PM-64QAM format can be envisaged up
to 800 _Gbit/s/λ_ thanks to the _>_ 14 _dB_ OPB ensured in the
considered bit rate range.


We have validated these results with a transmission experiment using PM-QPSK and PM-16QAM modulation at 28
_GBaud_ in back-to-back and on a 37 _km_ fiber link. OPB values
notably close to the ones predicted by the model have been
obtained and no impact of fiber propagation impairments has
been observed.


Lastly, as an example of application we have shown the
effect of various system parameters on the optimal split ratio
required for practical implementation with a single laser for
transmission and reception in the transceiver.



9


A CKNOWLEDGMENT


This work was carried out under the PhotoNext initiative

[at Politecnico di Torino (http://www.photonext.polito.it/). The](http://www.photonext.polito.it/)
authors would also like to thank Cisco Photonics for the

fruitful discussion exchanged on these topics.


R EFERENCES


[1] Coherent WDM Technologies  - White Paper, Infinera Corporation, Sunnyvale, CA, USA, 2016

[Online]. Available: https://www.infinera.com/wpcontent/uploads/Infinera Coherent Tech.pdf.

[2] P. Winzer, D. Neilson, and A. Chraplyvy, “Fiber-optic transmission and
networking: the previous 20 and the next 20 years [Invited],” Optics
Express **26**, 24190–24239 (2018).

[3] The Optical Internetworking Forum, “Flex Coherent DWDM Transmission Framework Document,” August 3, 2017 [Online]. Available: https://www.oiforum.com/wp-content/uploads/2019/01/OIF-FDFLEXCOH-DWDM-01.0-1.pdf.

[4] J. Kahn, and K. Ho, “Spectral efficiency limits and modulation/detection techniques for DWDM systems,” IEEE Journal of Selected Topics in Quantum Electronics **10**, 259–272 (2004).

[5] A. Mecozzi, and M. Shtaif, “Information Capacity of Direct Detection
Optical Transmission Systems,” Journal of Lightwave Technology **36**,
689–694 (2018).

[6] S. Straullu, J. Chang, R. Cigliutti, V. Ferrero, A. Nespola, A. Vinci,
S. Abrate, and R. Gaudino, “Single-Wavelength Downstream FDMAPON at 32 Gbps and 34 dB ODN Loss,” IEEE Photonics Technology
Letters **27**, 774–777 (2015).

[7] IEEE P802.3ca 50G-EPON Task Force, [Online]. Available:
[http://www.ieee802.org/3/ca/.](http://www.ieee802.org/3/ca/)

[8] ITU-T G.Sup64 PON transmission technologies above 10 Gbit/s
per wavelength, [Online]. Available: https://www.itu.int/rec/T-RECG.
Sup64-201802-I/en.

[9] J. Wey, D. Nesset, M. Valvo, C. Grobe, H. Roberts, Y. Luo, and
J. Smith, “Physical layer aspects of NG-PON2 standards—Part 1:
Optical link design [Invited],” IEEE/OSA Journal of Optical Communications and Networking **8**, 33–42 (2016).

[10] D. Pilori, L. Bertignono, A. Nespola, F. Forghieri, and G. Bosco,
“Comparison of Probabilistically Shaped 64QAM With Lower Cardinality Uniform Constellations in Long-Haul Optical Systems,” Journal
of Lightwave Technology **36**, 501–509 (2018).

[11] M. Erkilinc¸, D. Lavery, K. Shi, B. Thomsen, R. Killey, S. Savory, and
P. Bayvel, “Comparison of Low Complexity Coherent Receivers for
UDWDM-PONs ( _λ_ -to-the-User),” Journal of Lightwave Technology
**36**, 3453–3464 (2018).

[12] K. Matsuda, R. Matsumoto, H. Miura, K. Onohara, and N. Suzuki,
“Hardware-Efficient Signal Processing Technologies for Coherent PON
Systems,” European Conference on Optical Communication (2018).

[13] S. J. Savory, “Digital Coherent Optical Receivers: Algorithms and
Subsystems,” IEEE Journal of Selected Topics in Quantum Electronics
**16**, 1164–1179 (2010).

[14] A. Rashidinejad, A. Nguyen, M. Olson, S. Hand and D. Welch, “RealTime Demonstration of 2.4Tbps (200Gbps/ _λ_ ) Bidirectional Coherent
DWDM-PON Enabled by Coherent Nyquist Subcarriers,” 2020 Optical
Fiber Communications Conference and Exhibition (OFC), San Diego,
CA, USA, 2020, pp. 1-3.

[15] E. de Betou, E. Mobilon, B. Angeli, P. ¨Ohlen, A. Lindstr¨om,
S. Dahlfort, and E. Trojer, “Upstream FEC performance in combination with burst mode receivers for next generation 10 Gbit/s PON,”
36th European Conference and Exhibition on Optical Communication
(2010).

[16] F. Saliou, B. Le Guyader, L. Guillo, G. Simon, P. Chanclou, G. Bo,
G. Jianhe, and W. Xuming, “Upstream wavelength drift during burst
time for G-PON, XG-PON1 and TWDM-PON co-existing on the same
ODN,” 2014 The European Conference on Optical Communication
(2014).

[17] R. Koma, M. Fujiwara, J. Kani, K. Suzuki, and A. Otaka, “Burstmode digital signal processing that pre-calculates FIR filter coefficients
for digital coherent PON upstream,” IEEE/OSA Journal of Optical
Communications and Networking **10**, 461–470 (2018).

[18] K. Kikuchi, “Fundamentals of Coherent Optical Fiber Communications,” Journal of Lightwave Technology **34**, 157–179 (2016).


10




[19] B. Zhang, C. Malouin, and T. Schmidt, “Design of coherent receiver
optical front end for unamplified applications,” Optics Express **20**,
3225–3234 (2012).

[20] K. Kikuchi, and S. Tsukamoto, “Evaluation of Sensitivity of the Digital
Coherent Receiver,” Journal of Lightwave Technology **26**, 1817–1822
(2008).

[21] D. Lavery, S. Liu, Y. Jeong, J. Nilsson, P. Petropoulos, P. Bayvel, and
S. Savory, “Realizing High Sensitivity at 40 Gbit/s and 100 Gbit/s,”
Optical Fiber Communication Conference, paper OW3H.5 (2012).

[22] S. Zhalehpour et al., “All-Silicon IQ Modulator for 100 GBaud
32QAM Transmissions,” Optical Fiber Communications Conference
and Exhibition (2019).

[23] J. K. Perin, A. Shastri and J. M. Kahn, “Design of Low-Power DSPFree Coherent Receivers for Data Center Links,” IEEE J. Lightwave
Technol. **35**, 4650–4662 (2017).

[24] M. Morsy-Osman, M. Sowailem, E. El-Fiky, T. Goodwill, T. Hoang,
S. Lessard and D. V. Plant, “DSP-free coherent-lite transceiver for next
generation single wavelength optical intra-datacenter interconnects,”
Optics Express **26**, 8890–8903 (2018).

[25] S. G. Kim, C. Hong, Y. S. Eo, J. Kim and S. M. Park, “A 40GHz Mirrored-Cascode Differential Transimpedance Amplifier in 65nm CMOS,” in IEEE Journal of Solid-State Circuits,” IEEE Journal of
Solid-State Circuits **54**, 1468–1474 (2019).

[26] Optical Internetworking Forum - Implementation Agreement for
Integrated Coherent Transmit-Receive Optical Sub Assembly (ICTROSA), 2019 [Online]. Available: https://www.oiforum.com/wpcontent/uploads/OIF-IC-TROSA-01.0.pdf.

[27] P. Torres-Ferrera, G. Rizzelli Martella, V. Ferrero and R. Gaudino,
”100+ Gbps/ 50km C-band Downstream PON using CD Digital PreCompensation and Direct-Detection ONU Receiver,” Journal of Lightwave Technology.

[28] Mohamed Morsy-Osman, Mohammed Sowailem, Eslam El-Fiky, Tristan Goodwill, Thang Hoang, Stephane Lessard, and David V. Plant,
“DSP-free ‘coherent-lite’ transceiver for next generation single wavelength optical intra-datacenter interconnects,” Opt. Express **26**, 8890–
8903 (2018).

[29] T. Gui, X. Wang, M. Tang, Y. Yu, Y. Lu, and L. Li, “Real-Time
Demonstration of 600 Gb/s DP-64QAM SelfHomodyne Coherent BiDirection Transmission with Un-Cooled DFB Laser,” Optical Fiber
Communication Conference Postdeadline Papers (2020).

[30] M. Erkilinc¸,, R. Emmerich, K. Habel, V. Jungnickel, C. SchmidtLanghorst, C. Schubert, and R. Freund, “PON transceiver technologies
for _≥_ 50 Gbits/s per lambda: Alamouti coding and heterodyne detection

[Invited],” Journal of Optical Communications and Networking **12**,
A162–A17, 2020.

[31] Huang, S., Zhu, T., Yin, G. et al. “Dual-cavity feedback assisted DFB
narrow linewidth laser,” Scientific Reports **7**, 1185 (2017).

[32] G. M. Brodnik, M. W. Harrington, D. Bose, A. M. Netherton, W.
Zhang, L. Stern, P. A. Morton, J. E. Bowers, S. B. Papp, and
D. J. Blumenthal, “Chip-Scale, Optical-Frequency-Stabilized PLL for
DSP-Free, Low-Power Coherent QAM in the DCI,” Optical Fiber
Communication Conference, paper M3A.6 (2020).

[33] J. Cheng, C. Xie, Y. Chen, X. Chen, M. Tang and S. Fu, “Comparison
of Coherent and IMDD Transceivers for Intra Datacenter Optical
Interconnects,” 2019 Optical Fiber Communications Conference and
Exhibition (2019).

[34] C. Xie and J. Cheng, “Coherent Optics for Data Center Networks,”
2020 IEEE Photonics Society Summer Topicals Meeting Series (SUM)
(2020).

[35] X. Zhou, R. Urata and H. Liu, “Beyond 1 Tb/s Intra-Data Center Interconnect Technology: IM-DD OR Coherent?,” Journal of Lightwave
Technology **38**, 475–484 (2020).

[36] R. Gaudino, V. Curri, G. Bosco, G. Rizzelli, A. Nespola, D. Zeolla,
S. Straullu, S. Capriata, and P. Solina, ”On the use of DFB Lasers
for Coherent PON,” Optical Fiber Communication Conference, paper
OTh4G.1 (2012).

[37] M. G. Taylor, “Phase Estimation Methods for Optical Coherent Detection Using Digital Signal Processing,” Journal of Lightwave Technology **27**, 901–914 (2009).

[38] N. Argyris, S. Dris, C. Spatharakis and H. Avramopoulos, “High
performance carrier phase recovery for coherent optical QAM,” 2015
Optical Fiber Communications Conference and Exhibition (2015).

[39] J. H. Ke, K. P. Zhong, Y. Gao, J. C. Cartledge, A. S. Karar and M. A.
Rezania, “Linewidth-Tolerant and Low-Complexity Two-Stage Carrier
Phase Estimation for Dual-Polarization 16-QAM Coherent Optical
Fiber Communications,” Journal of Lightwave Technology **30**, 3987–
3992 (2012).


