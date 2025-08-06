JOURNAL OF L [A] TEX CLASS FILES, VOL. XX, NO. XX, XXX XXXX 1

# Turbulence-Resistant All Optical Relaying Based on Few-Mode EDFA in Free-Space Optical Systems


Shanyong Cai, _Member, OSA,_ Zhiguo Zhang, and Xue Chen



_**Abstract**_ **—We investigate the communication performance of**
**a few-mode EDFA based all-optical relaying system for atmo-**
**spheric channels in this paper. A dual-hop free space optical**
**communication model based on the relay with two-mode EDFA**
**is derived. The BER performance is numerically calculated.**
**Compared with all-optical relaying system with single-mode**
**EDFA, the power budget is increased by 4 dB, 7.5 dB and**
**11.5 dB at BER = 1** _**×**_ **10** **[-4]** **under the refractive index structure**
**constant C** **[2]** **n** **[= 2]** _**[×]**_ **[10]** **[-14]** **[, 5]** _**[×]**_ **[10]** **[-14]** **[ and 1]** _**[×]**_ **[10]** **[-13]** **[ respectively when]**
**a few mode fiber supporting 4 modes is utilized as the receiving**
**fiber at the destination. The optimal relay location is slightly**
**backward from the middle of the link. The BER performance is**
**the best when mode-dependent gain of FM-EDFA is zero.**


_**Index Terms**_ **—free space optical communication, relay, few**
**mode fiber, EDFA.**


I. I NTRODUCTION
# R ECENTLY, free-space optical (FSO) communicationsystems have attracted a lot of attention for its high

bandwidth, unlicensed spectrum and high security [1]. However, in FSO system, atmospheric turbulence results in reduced
transmission distance and degraded bit error rate (BER). A variety of techniques have been proposed to mitigate atmospheric
turbulence fading including spatial diversity [2], [3], wavefront correction [4] and relay-assisted optical communication
system [5]–[14]. Relay-assisted transmission system relays the
data signal from the source to destination through intermediate
nodes (relays). It exploits the fact that the turbulence induced
fading variance is distance-dependent and yields improved
transmission distance and BER by taking advantage of the
shorter hop distances [13]. Moreover, relaying systems support
optical connection between source and destination which do
not have a line of sight.
The current literature on relaying system including serial
and parallel electrical relaying and all-optical relaying [5], [8].
Compared with electrical relaying where the relays employ
optical-to-electrical (OE) and electrical-to-optical (EO) convertors, all-optical relaying avoids the requirement for highspeed electronics and electro-optics. The state-of-art all-optical
relaying system is based on single-mode (SM) erbium-doped
fiber amplification (EDFA) which only receives and amplifies
the power of spatial fundamental mode (Gaussian) [9]–[12].


Shanyong Cai, Zhiguo Zhang and Xue Chen are with State Key Laboratory
of Information Photonics and Optical Communications, Beijing University of
Posts and Telecommunications, Beijing, 100876, China. e-mail: (caishanyong@bupt.edu.cn, zhangzhiguo@bupt.edu.cn, xuechen@bupt.edu.cn).
Manuscript received xxx xx, xxxx; revised xxx xx, xxxx. This work is
supported by National Natural Science Foundation of China (No. 61671076
and No. 61801043) and “the Fundamental Research Funds for the Central
Universities”.



Thus, the turbulence induced fading variance at the relay
is high which limits the hop distance. In fact, the distorted
wavefront after atmospheric channel is a superposition of
spatial fundamental mode and spatial high-order modes (e.g.
Laguerre-Gaussian). If multiple spatial modes are received
and amplified, the turbulence induced fading at the relay will
be improved. Recently, spatial-division multiplexing (SDM)
optical fiber communication system has attracted a lot of
attention [15], [16] for its ability to increase system capacity.
Few mode fiber (FMF) components like FMFs [17] and fewmode erbium-doped fiber amplifications (FM-EDFAs) [18]
have been fabricated and implemented in SDM optical fiber
communication system. FMF components have also been
paid attention to in FSO systems [19]–[24]. For example,
experimental results show that the relative standard deviation
(RSD) of turbulence fading can be significantly improved by
using a FMF receiver compared with single mode fiber (SMF)
receiver [21]. Moreover, FM-EDFAs which could receive and
amplify several spatial modes simultaneously have been used
in preamplified receiver in FSO system at ECOC’17 to resist
turbulence [22].
In this paper, a scheme of FM-EDFA based all-optical
relaying system to resist turbulence for atmospheric channels
is proposed which is the extension of our earlier work on
CLEO’18 [25]. The relay is composed of a two-mode EDFA
with two mode fiber (TMF) pigtails. At the relay, the TMF
pigtail is utilized as a receiver leading to the improvement
of the turbulence induced fading. After FM-EDFA, the mixed
spatial modes field is equally amplified and forward to the
destination. Compared with previous SM-EDFA based relaying system, the simulation resuls show that system BER is
optimized for both fixed and variable gain amplification under
atmospheric turbulence.


II. DUAL-HOP FSO MODEL BASED ON FM-EDFA


In this section, we develop model for dual-hop FSO system
based on FM-EDFA. Firstly, the scheme is given. Secondly,
the signals and noises at the destination terminal for dual-hop
FSO communication systems are obtained according to the
general approach introduced in [10].


_A. Scheme_


The scheme of FM-EDFA based dual-hop transmission
system is shown in Fig. 1(a). The relay is composed of
receiving lens, FM-EDFA and transmitting lens (Fig. 1(a,c)).
At the input end of relay, the signal and background light
is coupled into FMF pigtail of FM-EDFA. In the remainder


JOURNAL OF L [A] TEX CLASS FILES, VOL. XX, NO. XX, XXX XXXX 2



d 1 d 2



E rb f 1 E db



f r1 E db [f] r2



f t1 r f t2







(a) S R
SMF TMF TMF FMF



S R D



TMF TMF FMF
**Source**

|1 rf|Col2|2 tf|
|---|---|---|
|TMF<br>r<br>E||TMF<br><br>t|
|TMF<br>r<br>E|R|R|


**Relay** **Destination**



**Relay**











|Col1|Fiber Specifications|
|---|---|
|SMF|10.4 μm<br>Mode field diameter (MFD) of LP01 mode|
|FMF|11 μm|


**Structure Parameters**





(d)


(e)























(c)



**Relay**





**Relay**


|Col1|Transmitting lens focal length|Col3|Receiving lens focal length|Col5|Source-<br>destination link<br>length (d )<br>sd|
|---|---|---|---|---|---|
||first hop (ft<br>1)|second hop (ft<br>2)|first hop (fr<br>1)|second hop (fr<br>2)|second hop (fr<br>2)|
|Relaying system<br>with SM-EDFA|20 cm|20 cm|38 cm|40 cm|5 km|
|Relaying system<br>with FM-EDFA|20 cm|21.15 cm|40 cm|40 cm|5 km|



Fig. 1. The schematic of (a) dual-hop all-optical relaying system based on FM-EDFA, (b) the relay with SM-EDFA, and (c) the relay with FM-EDFA. (d)
SMF/FMF’s specifications. (e) Structure parameters for all-optical relaying system with SM-EDFA/FM-EDFA.



of this paper, assuming FM-EDFA only supports two modes
(LP 01 mode and degenerate LP 11 modes). Assuming the mode
dependent gain of FM-EDFA is zero, the noisy spatial mode
fields are equally amplified by FM-EDFA and forwarded to
the destination. A FMF which supports N modes (N=1, 2
or 4) is placed on the destination to collect light field. The
optical links between source and relay and between relay
and destination are atmospheric turbulence channels. The light
field is distorted by atmospheric turbulence in the links.
The fiber specifications and link parameters are shown in
Fig. 1(d-e). The source-destination link length is 5 _._ 0 _km_ . The
relay is placed in the middle of the link ( _d_ 1 = _d_ 2 ). SMF
at Source/Relay or FMF at Relay/Destination is placed on the
focal point of transmiting/receiving lens. SMF is commercially
available SMF-28 fiber. The mode field diameter of SMF-28
is 10 _._ 4 _µm_ (Fig. 1(d)). FMF is taken to be graded-index fiber
with profile parameter _ρ_ = 2, thus the spatial distribution of
core mode in the FMF is given by



_r_
_∗_
� � _ω_



_m_
_∗_ exp( _−_ _[r]_ [2]
� 2 _ω_



(1)
_cos_ ( _mθ_ )
_∗_
� _sin_ ( _mθ_ ) _[,]_



_ψ_ _m,n_ ( _r, θ_ ) = _C ∗_ _L_ _[m]_ _n−_ 1



2
_r_
� _ω_ [2]



2 _ω_ [2] [)]



At this time, the coupling efficiencies from free space to LP 01
mode in SMF/FMF are the same and all equal to 44% without
atmospheric turbulence.
Compared with SM-EDFA based all-optical relay (Fig.
1(b)), FM-EDFA based relay characterizes lower turbulence
fading RSD. In analogy with aperture averaging, the reason
can be attributed to mode averaging where multiple spatial
modes contained in the turbulence induced distorted light field
are received simultaneously. In addition, the average receiving
power at the relay with FM-EDFA is higher than that with SMEDFA. In moderate to strong turbulence, the average receiving
power can be increased by 4 dB for TMF compared with SMF

[21]. After SM-EDFA or FM-EDFA, the fixed amplification
gain of EDFA keeps the average relay output power constant
at _P_ _r_ .


_B. Model_

_1) Channel Model:_ The considered system operates at
wavelength _λ_ = 1550 _nm_ with on-off keying (OOK) and
direct detection (DD). The temporal random atmospheric
channel impairments are denoted by _h_ _i_ ( _t_ ) for the _i_ th hop.
The channel impairments _h_ _i_ ( _t_ ) usually can be formulated as
_h_ _i_ ( _t_ ) _≈_ _[√]_ _L_ _i_ _h_ _[i]_ _p_ _[η]_ _[i]_ [.] _[ L]_ _[i]_ [=] _[ α]_ _[attn]_ _[d]_ _[i]_ [denotes the atmospheric]
attenuation caused by absorption and scattering effects where
_α_ _attn_ and _d_ _i_ represent the attenuation coefficient and hop
distance, respectively. It can be considered constant since the
weather changes slowly over a long time. _h_ _[i]_ _p_ [denotes impair-]
ment caused by the spatial spread of the optical beam and
also can be considered constant for a given transmitting beam
diameter and link distance. _η_ _i_ denotes turbulence-induced
fading factor and is a random coefficients. In this paper, to
obtain _h_ _i_ when FMF is utilized as receiving fiber in the two
hops, atmospheric turbulence is simulated by phase plates with
appropriate randomness.
Turbulence phase plates are generated via Fourier Transform
method [26]. The basic idea is using atmospheric phase



where _C_ is the amplitude constant, _L_ _[m]_ _n_ [are the associated]
Laguerre polynomials, and _ω_ is a constant relating modal
diameter. Here, _ω_ = 3 _._ 89 _µm_ is set, so the mode field diameter
of LP 01 mode is 11 _µm_ which is equal to that of OFS’
FMFs (Fig. 1(d)). For relaying system with FM-EDFA, the
transmitting lens focal lengths of the first and second hop are
_f_ _t_ [1] [= 20] _[cm]_ [ and] _[ f]_ _t_ [ 2] [= 21] _[.]_ [15] _[cm]_ [ respectively (Fig. 1(a,e)) to]
ensure that the diameter of the output beams are the same.
The receiving lens focal lengths of the first and second hop
are equal to 40 cm ( _f_ _r_ [1] = _f_ _r_ [2] = 40 _cm_ ) (Fig. 1(e)). In
addition, in relaying system with SM-EDFA, the receiving
lens focal lengths of the first hop is set to 38 cm for fair
comparison with relaying system with FM-EDFA (Fig. 1(e)).


JOURNAL OF L [A] TEX CLASS FILES, VOL. XX, NO. XX, XXX XXXX 3



spectrum according to atmospheric turbulence theory to filter
Gaussian random noises. The phase screen in x-space is
calculated by


_ϕ_ ( _x, y_ ) = _IFFT_ ( _C · σ_ ( _k_ _x_ _, k_ _y_ )) (2)



_−_ [5]

3

_σ_ [2] ( _k_ _x_ _, k_ _y_ ) = 0 _._ 023 _r_ 0



0 _−_ 3 [ _k_ _x_ [2] [+] _[ k]_ _y_ [2] []] _[−]_ [11] 6



6 _,_ (3)



where _σ_ [2] ( _k_ _x_ _, k_ _y_ ) is the variance of phase spectrum, and _C_
is a matrix of complex Gaussian random numbers. _r_ 0 is the
atmospheric coherence length, which denotes the turbulence
strength and is a function of refractive index structure constant,
link distance and optical beam. For Gaussian beam, _r_ 0 can be
approximated by the simple expression [27]


8
_r_ 0 = [ _n_ _[k]_ [2] _[d]_ [)] _[−]_ [3] _[/]_ [5] _[, l]_ [0] _[≪]_ _[r]_ [0] _[≪]_ _[L]_ [0] _[,]_
3( _a_ + 0 _._ 62Λ [11] _[/]_ [6] ) []] [3] _[/]_ [5] [(0] _[.]_ [423] _[C]_ [2]

(4)
where _C_ _n_ [2] [is the refractive index structure constant,] _[ k]_ [ is the]
wave number, _d_ is link distance, _a_ and Λ are the parameters
related to the beam waist, divergence angle of transmitting
Gaussian beam and transmission distance ( _d_ ). The detailed
derivation of _a_ and Λ can be referred to reference [27]. In this
paper, _D/r_ 0 is used to characterize the effect of turbulence
on FSO beams where _D_ = 38 _mm_ is the transmitting beam
diameter in our scheme. Source-destination length _d_ _sd_ is used
to calculate _D/r_ 0 .



corresponds to LP 01, _m_ = 2 corresponds to LP 11a and _m_ = 3
corresponds to LP 11b, respectively.). _N_ _b_ = _P_ _b_ _/B_ _o_ denotes
the background radiation power spectral density, where _P_ _b_
and _B_ _o_ are the background radiation power of single mode
and the optical bandwidth of the system, respectively. The
background radiation noise is modeled as a white Gaussian
noise in space, thus, values of _N_ _b_ corresponding to three
spatial modes are the same. Following the approach in [28],
the electric field corresponding to the background radiation in
(5) is written as a sum of 2 _M_ + 1 ( _M_ = _B_ _o_ _/_ (2 _δν_ )) cosine
terms at frequencies _ω_ _l_ = _ω_ 0 + 2 _πlδν_ with center frequency
_ω_ 0 = 2 _πν_ 0 ( _ν_ 0 : optical center frequency), where _δν_ denotes
the spacing of the considered frequencies. _φ_ _l,m_ denotes a
random phase corresponding to the _m_ th mode. _ψ_ _m_ ( _r, θ_ ) is
the spatial complex amplitude of the _m_ th fiber mode.
FM-EDFA is followed to amplify the received electric field.
ASE noise is introduced after FM-EDFA. For amplification,
a fixed gain or a variable gain can be employed. The fixed
amplification gain keeps the average output power of the relay
limited at _P_ _r_ and is expressed as:

_G_ _fixed_ = _P_ _r_ + 3 _n_ _sp_ _hν_ 0 _B_ _o_ _,_ (6)
_P_ _t_ _E_ [ _α_ 1 ] + 3 _P_ _b_ + 3 _n_ _sp_ _hν_ 0 _B_ _o_


where _E_ [ _α_ 1 ] is the average channel impairment of first hop
with _α_ 1 = [�] [3] _m_ =1 _[h]_ 1 [2] _,_ 1 _m_ [.][ 3] _[P]_ _[b]_ [represents the total background]
radiation power of three modes. _n_ _sp_ is the amplifier spontaneous emission factor. _h_ denotes Planck‘s constant. The

variable amplification gain keeps the output power of relay
stabilized at constant value _P_ _r_ at all times and is given by


_P_ _r_ + 3 _n_ _sp_ _hν_ 0 _B_ _o_
_G_ _var_ = _._ (7)
_P_ _t_ _α_ 1 + 3 _P_ _b_ + 3 _n_ _sp_ _hν_ 0 _B_ _o_


Channel impairment _α_ 1, required in the above equation can
be estimated at the relay based on pilot symbols emitted by
the source. For the sake of brevity, in the remainder of this
paper, _G_ _EDF A_ represents both _G_ _fixed_ and _G_ _var_ of the relay
and supposing _P_ _r_ = _P_ _t_ .
The total electric field at the destination is given by



**H** **1** **H** **H** **2**




#### h 2 e  j 2,mn



















Destination



Relay


**H=H** **FM-EDFA** **=**


**Channel model: H** **1** **HH** **2T**



 G EDFA 0 0 
 0 G EDFA 0 

 0 0 G EDFA 



G 0 0





0 G 0





0 0 G





Fig. 2. Channel model of the dual-hop relaying system with FM-EDFA.


_2) Dual-Hop Transmission Model Based on FM-EDFA:_ A
diagram of dual-hop model with FM-EDFA is shown in Fig.
2. For relay, at the input port of FM-EDFA, the total received
electric field is composed of three spatial modes (including
two degenerate modes) and is the sum of the signal electric
field and the background radiation electric field



_E_ _d_ ( _r, θ, t_ ) = � _E_ _d,n_ ( _t_ ) _ψ_ _n_ ( _r, θ_ ) _,_ (8)


_n_



which is the superposition of multiple spatial mode fields
( _ψ_ _n_ ( _r, θ_ )) supported by the receiving FMF in the destination.
The time dependent component _E_ _d,n_ ( _t_ ) is given by


_E_ _d,n_ ( _t_ ) = _E_ _s_ ( _t_ ) + _E_ _b,r_ ( _t_ ) + _E_ _ASE_ ( _t_ ) + _E_ _b,d_ ( _t_ )



= �2 _xP_ _t_ _|_ **H** 1 **HH** _[T]_ 2 _[|]_ [ cos(] _[ω]_ [0] _[t]_ [ +] _[ φ]_ _[s]_ [)]



_M_
�



3
�


_m_ =1



� _h_ 2 _,mn_ cos( _ω_ _l_ _t_ + _φ_ _r,l,mn_ )


_l_ = _−M_



_E_ _r_ ( _r, θ, t_ ) = ~~�~~



� _ℜ{h_ 1 _,_ 1 _m_ _e_ _[jφ]_ [1] _[,]_ [1] _[m]_ _e_ _[jω]_ [0] _[t]_ _ψ_ _m_ ( _r, θ_ ) _}_


_m_ =1



+�



2 _N_ _b_ _δνG_ _EDF A_



2 _xP_ _t_



3
�



(9)



_M_
�



_M_
� _ℜ{e_ _[jφ]_ _[l,m]_ _e_ _[jω]_ _[l]_ _[t]_ _ψ_ _m_ ( _r, θ_ ) _},_


_l_ = _−M_



3
�


_m_ =1



� _h_ 2 _,mn_ cos( _ω_ _l_ _t_ + _φ_ _ASE,l,mn_ )


_l_ = _−M_



+ ~~�~~ 2 _N_ _b_ _δν_



3
�


_m_ =1



+ ~~�~~ 2 _N_ 0 _δν_



(5)
where _P_ _t_ and _x ∈{_ 0 _,_ 2 _}_ denote the transmit power of
the source and the transmitted OOK symbol. _h_ 1 _,_ 1 _m_ _e_ _[jφ]_ [1] _[,]_ [1] _[m]_
represent fading coefficients from transmitting LP 01 mode to
the _m_ th fiber mode of FM-EDFA in the first hop ( _m_ = 1



which is the add of signal light electric field
_E_ _s_, background radiation electric field at the



+�2 _N_ _b_ _δν_



_M_
� cos( _ω_ _l_ _t_ + _φ_ _d,l,n_ ) _,_


_l_ = _−M_


JOURNAL OF L [A] TEX CLASS FILES, VOL. XX, NO. XX, XXX XXXX 4


_̸_


_̸_



relay _E_ _b,r_, ASE noise after FM-EDFA _E_ _ASE_ and
background radiation electric field at the destination
_E_ _b,d_ . **H** 1 = [ _h_ 1 _,_ 11 _e_ _[jφ]_ [1] _[,]_ [11] _, h_ 1 _,_ 12 _e_ _[jφ]_ [1] _[,]_ [12] _, h_ 1 _,_ 13 _e_ _[jφ]_ [1] _[,]_ [13] ],
**H** 2 = [ _h_ 2 _,_ 1 _n_ _e_ _[jφ]_ [2] _[,]_ [1] _[n]_ _, h_ 2 _,_ 2 _n_ _e_ _[jφ]_ [2] _[,]_ [2] _[n]_ _, h_ 2 _,_ 3 _n_ _e_ _[jφ]_ [2] _[,]_ [3] _[n]_ ] and
**H** 1 **HH** _[T]_ 2 = [�] [3] _m_ =1 _[ℜ{][h]_ [1] _[,]_ [1] _[m]_ _[e]_ _[jφ]_ [1] _[,]_ [1] _[m]_ _[√][G]_ _[EDF A]_ _[h]_ [2] _[,mn]_ _[e]_ _[jφ]_ [2] _[,mn]_ _[}]_
where _h_ 2 _,mn_ _e_ _[jφ]_ [2] _[,mn]_ denote the fading coefficients
from the _m_ th spatial mode at relay to the _n_ th spatial
mode at the destination for the second hop (Fig. 2).
_N_ 0 = _n_ _sp_ ( _G_ _EDF A_ _−_ 1) _hν_ 0 is the spectral density of
the ASE noise. _φ_ _r,l,mn_, _φ_ _ASE,l,mn_ and _φ_ _d,l,n_ in (9) are
mutual independent random phase. At the destination, after
photodetector (PD), the optical signal is converted into _̸_
electrical signal. The expression of the photocurrent is as
follows:
_i_ _photo_ ( _t_ ) = _R_ � _E_ _d,n_ [2] [(] _[t]_ [)] _[,]_ (10)


_n_


where _R_ = _ρq_
_hν_ 0 [denotes the responsivity of the PD,] _[ ρ]_ [ and]
_q_ = 1 _._ 6 _×_ 10 _[−]_ [19] denote the efficiency of PD and the charge
of an electron, respectively. The useful signal terms and
unwanted noise terms can be obtained by inserting (9) into
(10). Following the approach in reference [10], the expressions
of these terms are as follows.

_Signal Direct Current term :_


_I_ _s_ = � _RxP_ _t_ _|_ **H** 1 **HH** _[T]_ 2 _[|]_ [2] _[.]_ (11)


_n_


_Background-Background Direct Current terms :_


_̸_



_̸_


_σ_ _s_ [2] _×ASE_ [=] �


_̸_



_̸_


4 _R_ [2] _xP_ _t_ _|_ **H** 1 **HH** _[T]_ 2 _[|]_ [2] [(]

_n_


_̸_



_ASE-ASE Direct Current term :_


_̸_


_̸_



_I_ _ASE×ASE_ = �


_̸_


_̸_



� _h_ [2] 2 _,mn_ [)] _[.]_ (18)


_m_ =1


_̸_


_̸_



3
�


_̸_


_̸_



_RN_ 0 _B_ _o_ (

_n_


_̸_


_̸_



_ASE-ASE Beat Noise:_


_σ_ _ASE_ [2] _×ASE_ [=] � _R_ [2] _N_ 0 [2] [(2] _[B]_ _[e]_ _[B]_ _[o]_ _[−]_ _[B]_ _e_ [2] [)]


_n_


_̸_


_̸_



3
�

_̸_


_̸_



3 (19)
� _h_ [2] 2 _,in_ _[h]_ 2 [2] _,jn_ [)] _[.]_

_j_ =1 _,j_ = _̸_ _i_


_̸_



� _h_ [4] 2 _,mn_ [+ 4]


_m_ =1 _̸_


_̸_



3
�


_i_ =1 _̸_


_̸_



(


_̸_


_̸_



_̸_


_Signal-Background Beat Noise:_


_̸_



_̸_


_σ_ _s_ [2] _×b,r_ [=] �


_̸_



_̸_


3
�


_̸_



_̸_


� _h_ [2] 2 _,mn_ [)] _[N]_ _[b]_ _[B]_ _[e]_ _[,]_


_m_ =1


_̸_



_̸_


4 _R_ [2] _xP_ _t_ _|_ **H** 1 **HH** _[T]_ 2 _[|]_ [2] _[G]_ _[EDF A]_ [(]

_n_


_̸_



_̸_


(20)


_σ_ _s_ [2] _×b,d_ [=] � 4 _R_ [2] _xP_ _t_ _|_ **H** 1 **HH** _[T]_ 2 _[|]_ [2] _[N]_ _[b]_ _[B]_ _[e]_ _[,]_ (21)


_n_


_̸_



_̸_


where _σ_ _s_ [2] _×b,r_ [and] _[ σ]_ _s_ [2] _×b,d_ [denote the variance of beat noise]
between signal and relay background radiation and that of beat
noise between signal and destination background radiation,
respectively.
_Signal-ASE Beat Noise:_


_̸_



_̸_


3
�


_̸_



_̸_


� _h_ [2] 2 _,mn_ [)] _[N]_ [0] _[B]_ _[e]_ _[.]_ [ (22)]


_m_ =1


_̸_



_̸_


_I_ _b×b,r_ = � _RN_ _b_ _B_ _o_ _G_ _EDF A_


_n_


_̸_



_̸_


3
� _h_ [2] 2 _,mn_ _[,]_ (12)


_m_ =1


_̸_



_̸_


_Background-ASE Beat Noise:_


_̸_



_̸_


� _h_ [2] 2 _,mn_ [)]


_m_ =1


_̸_



_̸_


3
�


_̸_



_̸_


(23)


_̸_



_̸_


_I_ _b×b,d_ = � _RN_ _b_ _B_ _o_ _,_ (13)


_n_


_̸_



_̸_


_σ_ _b_ [2] _×ASE_ [=] �


_̸_



_̸_


4 _R_ [2] _N_ _b_ _N_ 0 (2 _B_ _o_ _B_ _e_ _−_ _B_ _e_ [2] [)(]

_n_


_̸_



_̸_


where _I_ _b×b,r_ and _I_ _b×b,d_ denote the background-background
direct current at relay and destination, respectively.
_Background-Background Beat Noise:_


_σ_ _b_ [2] _×b,r_ [=] � _R_ [2] _N_ _b_ [2] _[G]_ [2] _EDF A_ [(2] _[B]_ _[e]_ _[B]_ _[o]_ _[−]_ _[B]_ _e_ [2] [)]


_n_


_̸_



_̸_


3
� _h_ [2] 2 _,mn_ [)] _[,]_


_m_ =1


_̸_



_̸_


(1 + _G_ _EDF A_


_̸_



_̸_


3
�


_̸_



_̸_


which is composed of relay background-ASE beat noise and
destination background-ASE beat noise.
_Shot Noise:_


_σ_ _shot,off_ [2] [= 2] _[q]_ [(] _[I]_ _[b][×][b,r]_ [+] _[ I]_ _[b][×][b,d]_ [+] _[ I]_ _[ASE][×][ASE]_ [)] _[B]_ _[e]_ _[,]_ (24)


_̸_ _σ_ _shot,on_ [2] [=] _[ σ]_ _shot,off_ [2] [+ 2] _[qI]_ _[s]_ _[B]_ _[e]_ _[,]_ (25)


where _σ_ _shot,off_ [2] [and] _[ σ]_ _shot,on_ [2] [denote the shot noise variances]
for transmit symbol _x_ = 0 and _x_ = 2, respectively.
In addition to the noise terms discussed above, the impact
of thermal noise of PD at the destination is also important.
Finally, the total noise variance of relaying system is


_σ_ _off_ [2] [=] _[ σ]_ _th_ [2] [+] _[ σ]_ _shot,off_ [2] [+] _[ σ]_ _b_ [2] _×b_ [+] _[ σ]_ _ASE_ [2] _×ASE_ [+] _[ σ]_ _b_ [2] _×ASE_ _[,]_
(26)
for transmit symbol _x_ = 0, and


_σ_ _on_ [2] [=] _[ σ]_ _off_ [2] [+ 2] _[qI]_ _[s]_ _[B]_ _[e]_ [+] _[ σ]_ _s_ [2] _×b,r_ [+] _[ σ]_ _s_ [2] _×b,d_ [+] _[ σ]_ _s_ [2] _×ASE_ _[,]_ (27)


for transmit symbol _x_ = 2 with thermal noise variance
_σ_ _th_ [2] [= 4] _[KTB]_ _[e]_ _[/R]_ _[L]_ [.] _[ K]_ [ is the Boltzmann constant,] _[ T]_ [ is]
the temperature in Kelvin, and _R_ _L_ is the photodetector load
resistance. In general, the model for dual-hop transmission



_̸_


3
�

_̸_



_̸_


� _h_ [4] 2 _,mn_ [+ 4]


_m_ =1 _̸_



_̸_


3 3 (14)
� � _h_ [2] 2 _,in_ _[h]_ 2 [2] _,jn_ [)] _[,]_

_i_ =1 _j_ =1 _,j_ = _̸_ _i_



_̸_


(


_̸_



_̸_


_̸_


_σ_ _b_ [2] _×b,d_ [=] � _R_ [2] _N_ _b_ [2] [(2] _[B]_ _[e]_ _[B]_ _[o]_ _[−]_ _[B]_ _e_ [2] [)] _[,]_ (15)


_n_



_̸_


_̸_


_σ_ _b,r_ [2] _×d_ [=] �



_̸_


_̸_


3
�



_̸_


_̸_


� _h_ [2] 2 _,mn_ [)(2] _[B]_ _[e]_ _[B]_ _[o]_ _[−]_ _[B]_ _e_ [2] [)] _[,]_


_m_ =1



_̸_


_̸_


4 _R_ [2] _N_ _b_ [2] _[G]_ _[EDF A]_ [(]

_n_



_̸_


_̸_


(16)
where _σ_ _b_ [2] _×b,r_ [,] _[ σ]_ _b_ [2] _×b,d_ [and] _[ σ]_ _b,r_ [2] _×d_ [denote the variance of the]
relay background-background radiation beat noise, the destination background-background radiation beat noise and the
relay-destination background beat noise, respectively. _B_ _e_ is
the electronic bandwidth of the system. The total backgroundbackground radiation beat noise variance is given by


_σ_ _b_ [2] _×b_ [=] _[ σ]_ _b_ [2] _×b,r_ [+] _[ σ]_ _b_ [2] _×b,d_ [+] _[ σ]_ _b,r_ [2] _×d_ _[.]_ (17)


JOURNAL OF L [A] TEX CLASS FILES, VOL. XX, NO. XX, XXX XXXX 5


P



system based on FM-EDFA is composed of signal current
_I_ _s_, in (11) and the noise variances in (26) and (27). In the
remainder of this paper, the performance comparison between
dual-hop transmission system with FM-EDFA and dual-hop
transmission system with SM-EDFA will be given where the n
model for dual-hop transmission system based on SM-EDFA
can be obtained when only LP 01 mode is considered at the
relay.


III. NUMERICAL RESULTS

To evaluate the system performance, we present simulation
results for BER of dual-hop all-optical relaying system with
FM-EDFA. At first, the system parameters of the relaying
system is given in Table 1. The system operates at bit-rates
(BR) 2 Gpbs. The BER is averaged over 1000 different fading
states with 2 _×_ 10 [6] bits transmitted per fading state.


TABLE I

S YSTEM P ARAMETERS

|Parameter|value|
|---|---|
|Wavelength (_λ_)|1550_ nm_|
|Electrical bandwidth (_Be_)|2_ GHz_|
|Optical bandwidth (_Bo_)<br>|125_ GHz_<br>|
|Data rate (_Rb_)<br>Ampliﬁer spontaneous emission factor (_nsp_)|2_ Gbps_<br>1_._4|
|Receiver noise temperature (_T_)<br>Receiver quantum efﬁciency (_ρ_)<br>|300_ K_<br>0_._75<br>|
|Photodetector load resistance (_RL_)|50 Ω|
|Background radiation energy (_Pb_)|20_ nW_|
|Photodetector load resistance (_RL_)|50 Ω|



In the presence of atmospheric turbulence, atmospheric fad- N = 1, n [=] [2] [×] [1]
ing coefficients _h_ _i_ are time-varying. With the aid of the 1000
turbulence screens generated by Fourier Transform method,
the 1000 values of _h_ _i_ are calculated over _N_ = 1000 fading
states. Considering the refractive index structure constant P
_C_ _n_ [2] [= 1] _[×]_ [10] _[−]_ [13] [ and no atmospheric attenuation, the statistical]
distribution of 1000 values of _α_ 1 ( _α_ 1 = [�] [3] _m_ =1 _[h]_ 1 [2] _,_ 1 _m_ [denotes]
the atmospheric fading at the relay) is displayed in Fig. 3.
Obviously, the average value of fading at the relay with FMEDFA ( _E_ ( _α_ 1 _,F M_ ) = 9 _._ 84 _dB_ ) is smaller than that of the relay
with SM-EDFA ( _E_ ( _α_ 1 _,SM_ ) = 12 _._ 5 _dB_ ). The atmospheric
fading at the relay with FM-EDFA shows a narrower distribution (RSD is restrained by 69%) which is expected to bring
improved BER for all optical relaying system.
A FMF which supports N modes (N=1, 2 or 4) is placed
on the destination. For _N_ = 1, the BER for dual-hop relaying
system with SM-EDFA or with FM-EDFA is given in Fig.
4-6. Fig. 4 shows the BER vs transmitting power ( _P_ _t_ ) under
fixed and variable gain with _C_ _n_ [2] [= 2] _[ ×]_ [ 10] _[−]_ [14] [ (] _[D/r]_ [0] [= 1] _[.]_ [093][)]
and _α_ _attn_ = 0 _._ 43 _dB/km_ . With the increase of transmitting
power, the BER of fixed gain relaying system with FM-EDFA
decreases faster than that of relaying system with SM-EDFA.
The power budget is increased by 0 _._ 6 _dB_ at _BER_ = 1 _×_ 10 _[−]_ [4]

compared with fixed gain relaying system with SM-EDFA.
The reason is mainly due to the increase of signal-dependent
noise. When signal-dependent noise is the major noise, the
SNR of two relaying system is optimized. At this time, for the
turbulence-resistant effect of FM-EDFA, BER performance of
fixed gain relaying system with FM-EDFA is better.


|W i t h S - E D F<br>W i t h F M - E D F A<br>= 1 × 1 0 - 1 3<br>n<br>α<br>1|Col2|
|---|---|
|||


|Col1|Col2|
|---|---|
|||


|Col1|Col2|
|---|---|
|||



P




               - 8

                - 2 0                 - 1 5                 - 1 0                 - 5

P t ( d B m )


Fig. 4. BER vs transmitting power under atmospheric turbulence and clear
air ( _C_ _n_ [2] [= 2] _[ ×]_ [ 10] _[−]_ [14] [,] _[ α]_ _[attn]_ [ = 0] _[.]_ [43] _[dB/km]_ [) with SM-EDFA or with]
FM-EDFA when a FMF supporting one mode is utilized as receiver at the
destination.


With the increase of turbulence level, the growth of power
budget for fixed gain relaying system with FM-EDFA is more
obvious compared to the fixed gain relaying system with SMEDFA. Fig. 5 shows the BER performance considering the
refractive index structure constant _C_ _n_ [2] [= 5] _[ ×]_ [ 10] _[−]_ [14] [ (] _[D/r]_ [0] [=]
1 _._ 895) and attenuation coefficient _α_ _attn_ = 4 _._ 2 _dB/km_ . Obviously, the BER of relaying system with FM-EDFA is always
better. The power budget is increased by 1 _._ 8 _dB_ at _BER_ =
1 _×_ 10 _[−]_ [4] . Furthermore, the power budget is increased by 2 _dB_
at _BER_ = 1 _×_ 10 _[−]_ [4] under _C_ _n_ [2] [= 1] _[ ×]_ [ 10] _[−]_ [13] [ (] _[D/r]_ [0] [= 2] _[.]_ [872][)]
and _α_ _attn_ = 0 _._ 43 _dB/km_ (Fig. 6). From Fig. 4 to Fig. 6,
with the increasing intensity of turbulence, the turbulence
compensation effect of FM-EDFA is becoming more and more
obviously. In general, the stronger the turbulence is, the better
the performance of FM-EDFA based relaying system is than
the relaying system with SM-EDFA.
Fig. 4-6 also depict the BER of variable gain relaying
system with SM-EDFA or with FM-EDFA as a function of



2 0 0


1 6 0


P



P



P



P



1 2 0


8 0


4 0


1 2 1 6 2 0 2 4 2 8 3 2


A t m o s p h e r i c f a d i n g a t t h e r e l a y ( d B )


Fig. 3. The statistical number of 1000 values of _α_ 1 (atmospheric fading of
the first hop) in the range of [2 _i,_ 2 _i_ + 2] dB ( _i_ = 0 _,_ 1 _,_ 2 _,_ 3 _, · · ·_ ).


P




 - 1


 - 2 i x e d a i n i t h - E D F


 - 3


 - 4


 - 5


 - 6


 - 7 N = 1, n [=] [2] [×] [1]


P



P



P



P



P


JOURNAL OF L [A] TEX CLASS FILES, VOL. XX, NO. XX, XXX XXXX 6


t

t


t




- 1


- 2 i x e d a i n i t h - E D F


- 3


- 4


- 5


- 6


- 7 N = 1, n [=] [5] [×] [1]


t

t


t



t

t


t




- 2


- 3


- 4


- 5


- 6


t

t


t



t

t


t



t

t


t



t

t


t



t

t


t



t

t


t



t

t


t



t

t


t



t

t


t




               - 8

|F i x e d g a i n w i t h S - E D F<br>V a r i a b l e g a i n w i t h S - E D F<br>F i x e d g a i n w i t h F - E D F<br>V a r i a b l e g a i n w i t h F - E D F<br>1 . 8 d<br>N = 1, C = 5 × 1 - 1 4<br>n|Col2|
|---|---|
|||

1 0 1 5 2 0 2 5


t

t [ ( d B m )]


Fig. 5. BER vs transmitting power under turbulence and haze ( _C_ _n_ [2] [=]
5 _×_ 10 _[−]_ [14], _α_ _attn_ = 4 _._ 2 _dB/km_ ) with SM-EDFA or with FM-EDFA when
a FMF supporting one mode is utilized as receiver at the destination. The
performance of both fixed amplification gain and variable amplification gain
is considered.


t



N = 1, n [=] [5] [×] [1] - 7


1 0 1 5 2 0 2 5


t [ ( d B m )]

t


Fig. 7. BER vs transmitting power for FM-EDFA with different modedependent gain (MDG) under weak turbulence and haze ( _C_ _n_ [2] [= 5] _[ ×]_ [ 10] _[−]_ [14] [,]
_α_ _attn_ = 4 _._ 2 _dB/km_ ) in fixed gain amplification system.


t



t

t


- 1


- 2


i x e d a i n i t h - E D F - 3 1


- 4


- 5 1 1


- 6 1 1


- 7 1 1


t



t

t


t



t

t


t



t

t


t



t

t


t



t

t


- 1


- 2 i x e d a i n i t h - E D F 1


- 3


- 4 1 1


- 5 1 1


- 6 1 1


- 7 N = 1, n [=] [1] [×] [1]


t



t

t


t



t

t


t



t

t


t



t

t


t



t

t


t



t

t


t



t

t


N = 1, n [=] [1] [×] [1] - 8

1 0 1 5 2 0 2 5


t



t

t


t



t

t


t



t

t


               - 8


t [ ( d B m )]


Fig. 6. BER vs transmitting power under the parameters _C_ _n_ [2] [= 1] _[ ×]_ [ 10] _[−]_ [13]
and _α_ _attn_ = 0 _._ 43 _dB/km_ for the fixed amplification gain and variable
amplification gain relaying system with SM-EDFA or with FM-EDFA when
a FMF supporting one mode is utilized as receiver at the destination.


transmitting power. The BER performance of the variable
amplification gain is always outperform that of the fixed
amplification gain. Different from the fixed gain system, the
BER of variable gain relaying system with SM-EDFA is
superior to that of variable gain relaying system with FMEDFA under weak to moderate turbulence ( _D/r_ 0 = 1 _._ 093,
_D/r_ 0 = 1 _._ 895 and _D/r_ 0 = 2 _._ 872)(Fig. 4-6).
To comment on whether the mode-dependent gain (MDG)
of FM-EDFA have an impact on the system performance,
MDG of FM-EDFA is taken into account for fixed gain
amplification relaying system in Fig. 7. The performance
is the best when _MDG_ = 0 and a little bit worse when

_MDG_ = 3 _dB_ (the gain coefficient of LP 01 mode is twice
that of LP 11 mode).

To analyze the optimal relay placement of dual-hop relaying



t

t


P t ( d B m )


t Fig. 8. BER vs transmitting power for FM-EDFA based relaying system with

different relay locations ( _d_ 1 = 1 _km_, 2 _._ 5 _km_, 3 _km_ and 4 _km_ respectively)
under weak turbulence and haze ( _C_ _n_ [2] [= 5] _[ ×]_ [ 10] _[−]_ [14] [,] _[ α]_ _[attn]_ [ = 4] _[.]_ [2] _[dB/km]_ [).]


system with FM-EDFA. Fig. 8 shows the BER performance
corresponding to different relay locations _d_ 1 = 1 _km_, 2 _._ 5 _km_,
3 _km_ and 4 _km_ . _d_ 1 is the link lengths of the first hop. The
total source-destination length is 5 _km_ ( _d_ 1 + _d_ 2 = 5 _km_ ). The
best BER performance occurs at _d_ 1 = 3 _km_ under atmospheric
turbulence and haze ( _C_ _n_ [2] [= 5] _[ ×]_ [ 10] _[−]_ [14] [,] _[ α]_ _[attn]_ [= 4] _[.]_ [2] _[dB/km]_ [)]
when N=1. For fair comparison, the focal lengths of receiving
lenses of relaying system with different relay locations are
optimized to achieve the maximum coupling efficiency.
Using FMF supporting multiple spatial modes at the destination can further increase the system performance. Fig. 9
and Fig. 10 give the BER for dual-hop relaying system for
_N_ = 2 and _N_ = 4, respectively. Similar to the relaying system
with _N_ = 1, the BER performance of the fixed gain relaying
system with FM-EDFA is superior to that of the fixed gain
relaying system with SM-EDFA. For _N_ = 2, the power budget
is increased by 2 _._ 2 _dB_, 6 _._ 3 _dB_ and 12 _dB_ at _BER_ = 1 _×_ 10 _[−]_ [4]

under the refractive index structure constant _C_ _n_ [2] [= 2] _[ ×]_ [ 10] _[−]_ [14] [,]


JOURNAL OF L [A] TEX CLASS FILES, VOL. XX, NO. XX, XXX XXXX 7


P P t


P P t




- 1


- 2 i x e d a i n i t h - E D F


- 3


- 4


- 5


- 6 n


- 7 i x e d a i n i t h - E D F


- 8 n a r i a b l e a i n i t h - E D F


P P t


P P t



P P t


P P t




- 1 0 - 5 1 0

P P t ( d B m ) t


P P t



P P t


P P t



P P t


P P t




- 1


i x e d a i n i t h - E D F - 2


- 3


- 4


- 5


- 6 n


- 7 i x e d a i n i t h - E D F


n - 8 a r i a b l e a i n i t h - E D F


P P t


P P t



P P t


P P t



P P t


P P t



P P t


P P t



P P t


P P t



P P t


P P t



P P t


P P t



P P t


P P t



P P t


P P t



P P t


P P t




- 1


i x e d a i n i t h - E D F - 2


- 3


- 4


- 5


n - 6


- 7 n


- 8


P P t


P P t




- 9

     - 1 0     - 5 1 0

P P t [ ( d B m )]


P P t



P P t


P P t



P P t


P P t



P P t


P P t




 - 2 0 - 1 5 - 1 0 - 5

P t ( d B m ) P t


P P t



P P t


Fig. 9. BER vs transmitting power under (left) weak turbulence and clear air ( _C_ _n_ [2] [= 2] _[ ×]_ [ 10] _[−]_ [14] [,] _[ α]_ _[attn]_ [ = 0] _[.]_ [43] _[dB/km]_ [), (centre) weak turbulence and haze]
( _C_ _n_ [2] [= 5] _[ ×]_ [ 10] _[−]_ [14] [,] _[ α]_ _[attn]_ [ = 4] _[.]_ [2] _[dB/km]_ [) and (right) moderate turbulence and clear air (] _[C]_ _n_ [2] [= 1] _[ ×]_ [ 10] _[−]_ [13] [ and] _[ α]_ _[attn]_ [ = 0] _[.]_ [43] _[dB/km]_ [) for the fixed and]
variable gain amplification relaying system with SM-EDFA or with FM-EDFA. A TMF ( _N_ = 2) is placed on the destination to collect light.


P P t



P P t


- 1


- 2 a r i a b l e a i n i t h - E D F i x e d a i n i t h - E D F i x e d a i n i t h - E D F


- 3 a r i a b l e a i n i t h - E D F


- 4


- 5


- 6


- 7


- 8 - 1


- 9 n n


P P t



P P t


P P t



P P t


P P t



P P t


P P t



P P t


P P t



P P t


- 1


- 2 i x e d a i n i t h - E D F i x e d a i n i t h - E D F


- 3


- 4


- 5


- 6


n - 1 - 7


P P t



P P t


P P t



P P t


- 1


i x e d a i n i t h - E D F - 2 i x e d a i n i t h - E D F


- 3


- 4


- 5


- 6


- 1 - 7


n - 8 n


P P t



P P t


P P t



P P t


P P t



P P t


P P t



P P t


P P t



P P t


P P t



P P t


P P t



P P t


P P t



P P t


P P t



P P t


P P t



P P t


P P t



P P t


- 1 0 - 5 1 0

P P t [ ( d B m )]



P P t


- 2 0 - 1 5 - 1 0 - 5


P t ( d B m ) P t



P P t


- 8 n

     - 1 0     - 5 1 0


P P t



P P t


P P t ( d B m ) t



P P t


P P t


Fig. 10. BER vs transmitting power under (left) weak turbulence and clear air ( _C_ _n_ [2] [= 2] _[ ×]_ [ 10] _[−]_ [14] [,] _[ α]_ _[attn]_ [ = 0] _[.]_ [43] _[dB/km]_ [) (centre) weak turbulence and haze]
( _C_ _n_ [2] [= 5] _[ ×]_ [ 10] _[−]_ [14] [,] _[ α]_ _[attn]_ [ = 4] _[.]_ [2] _[dB/km]_ [) and (right) moderate turbulence and clear air (] _[C]_ _n_ [2] [= 1] _[ ×]_ [ 10] _[−]_ [13] [ and] _[ α]_ _[attn]_ [ = 0] _[.]_ [43] _[dB/km]_ [) with SM-EDFA or]
with FM-EDFA. A four mode fiber ( _N_ = 4) is placed on the destination.



P P t


P P t


5 _×_ 10 _[−]_ [14] and 1 _×_ 10 _[−]_ [13], respectively. For _N_ = 4, the
power budget is increased by 4 _dB_, 7 _._ 5 _dB_ and 11 _._ 5 _dB_ at
_BER_ = 1 _×_ 10 _[−]_ [4] under the refractive index structure constant
_C_ _n_ [2] [= 2] _[×]_ [10] _[−]_ [14] [,][ 5] _[×]_ [10] _[−]_ [14] [ and][ 1] _[×]_ [10] _[−]_ [13] [, respectively. Under]
the same _C_ _n_ [2] [, at] _[ BER]_ [ = 1] _[ ×]_ [ 10] _[−]_ [4] [, the increase of power]
budget for FM-EDFA based relaying systems with _N_ = 2 or
_N_ = 4 are larger than that with _N_ = 1. Moreover, when
a four mode fiber is placed on the destination, the BER of
the variable gain system with FM-EDFA is also always better
than that of the variable gain system with SM-EDFA (Fig. 10)
which is different from the relaying system with _N_ = 1 (Fig.
4-6). In addition, under the same turbulence level, the bigger
the N-value, the smaller the transmitting power required for
the same BER.


IV. C ONCLUSION


A FM-EDFA based all-optical relaying system is proposed
in this paper to resist atmospheric turbulence. Atmospheric
turbulence is modeled with turbulence phase screen. At the relay, using FM-EDFA as the receiver leads to the improvement
of the turbulence induced fading which is expected to bring
improved BER for all optical relaying system. A model for
dual-hop FSO system with FM-EDFA is derived and the BER



P P t


P P t


performance of FM-EDFA based relaying system is given.
Compared with relaying system based on SM-EDFA, the BER
of FM-EDFA based relaying system is always superior to
that of SM-EDFA based relaying system for the fixed gain
amplification. When a FMF supporting 2 or 4 spatial modes
is placed at the destination, the BER performance of relaying
system will be further improved. Under moderate turbulence
_D/r_ 0 = 2 _._ 872 ( _C_ _n_ [2] [= 1] _[ ×]_ [ 10] _[−]_ [13] [), at] _[ BER]_ [ = 1] _[ ×]_ [ 10] _[−]_ [4] [,]
the power budget of the fixed gain relaying system with
FM-EDFA is increased more than 10 _dB_ than that of the

fixed gain relaying system with SM-EDFA. In general, the
proposed FM-EDFA based all-optical relaying systems have
better communication capacity for its turbulence suppression
ability and have potential to be used in future last-mile FSO

systems.


R EFERENCES


[1] M. A. Khalighi and M. Uysal, “Survey on free space optical communication: A communication theory perspective,” _IEEE Commun. Surv. Tut._,
vol. 16, pp. 2231-2258, 2014.

[2] Z. Xiaoming and J. M. Kahn, “Free-space optical communication through
atmospheric turbulence channels,” _IEEE Trans. Commun._, vol. 50, pp.
1293-1300, 2002.


JOURNAL OF L [A] TEX CLASS FILES, VOL. XX, NO. XX, XXX XXXX 8




[3] S. M. Navidpour, M. Uysal, and M. Kavehrad, “BER performance of freespace optical transmission with spatial diversity,” _IEEE Trans. Wireless_
_Commun._, vol. 6, pp. 2813-2819, 2007.

[4] G. D. Love, “Wave-front correction and production of Zernike modes with
a liquid-crystal spatial light modulator,” _App. Opt._, vol. 36, pp. 1517-1524,
1997.

[5] M. Safari and M. Uysal, “Relay-assisted free-space optical communication,” _IEEE Trans. Wireless Commun._, vol. 7, pp. 5441-5449, 2008.

[6] M. Karimi and M. Nasiri-Kenari, “BER analysis of cooperative systems
in free-space optical networks,” _J. Lightwave Technol._, vol. 27, pp. 56395647, 2009.

[7] C. Abou-Rjeily and A. Slim, “Cooperative Diversity for Free-Space
Optical Communications: Transceiver Design and Performance Analysis,”
_IEEE Trans. Commun._, vol. 59, pp. 658-663, 2011.

[8] M. Karimi and M. Nasiri-Kenari, “Free space optical communications via
optical amplify-and-forward relaying,” _J. Lightwave Technol._, vol. 29, pp.
242-248, 2011.

[9] S. Kazemlou, S. Hranilovic, and S. Kumar, ”All-optical multihop freespace optical communication systems,” _J. Lightwave Technol._, vol. 29,
pp. 2663-2669, 2011.

[10] E. Bayaki, D. S. Michalopoulos, and R. Schober, ”EDFA-based alloptical relaying in free-space optical systems,” _IEEE Trans. Commun._,
vol. 60, pp. 3797-3807, 2012.

[11] M. A. Kashani, M. M. Rad, M. Safari, and M. Uysal, “All-optical
amplify-and-forward relaying system for atmospheric channels,” _IEEE_
_Commun. Lett._, vol. 16, pp. 1684-1687, 2012.

[12] N. A. M. Nor, Z. Ghassemlooy, J. Bohata, P. Saxena, M. Komanec, S.
Zvanovec, et al., “Experimental investigation of all-optical relay-assisted
10 Gb/s FSO link over the atmospheric turbulence channel,” _J. Lightwave_
_Technol._, vol. 35, pp. 45-53, 2017.

[13] M. A. Kashani, M. Safari, and M. Uysal, “Optimal relay placement
and diversity analysis of relay-assisted free-space optical communication
systems,” _J. Opt. Commun. Netw._, vol. 5, pp. 37-47, 2013.

[14] R. Boluda-Ruiz, A. Garcła-Zambrana, C. Castillo-Vzquez, B. CastilloVzquez, and S. Hranilovic, “Amplify-and-forward strategy using MRC
reception over FSO channels with pointing errors,” _J. Opt. Commun._
_Netw._, vol. 10, pp. 545-552, 2018.

[15] D. Richardson, J. Fini, and L. Nelson, “Space-division multiplexing in
optical fibres,” _Nat. Photonics_, vol. 7, pp. 354-362, 2013.

[16] G. Li, N. Bai, N. Zhao, and C. Xia, “Space-division multiplexing: the
next frontier in optical communication,” _Adv. Opt. Photonics_, vol. 6, pp.
413-487, 2014.

[17] P. Sillard, “Few-mode fibers for space division multiplexing,” in _Optical_
_Fiber Communication Conference_, Anaheim, California, 2016, p. Th1J.1.

[18] N. Bai, E. Ip, Y.-K. Huang, E. Mateo, F. Yaman, M.-J. Li, et al., “Modedivision multiplexed transmission with inline few-mode fiber amplifier,”
_Opt. Express_, vol. 20, pp. 2668-2680, 2012.

[19] I. Ozdur, P. Toliver, A. Agarwal, and T. K. Woodward, “Free-space to
single-mode collection efficiency enhancement using photonic lanterns,”
_Opt. Lett._, vol. 38, pp. 3554-3557, 2013.

[20] M. Arikawa, T. Ishikawa, K. Hosokawa, S. Takahashi, Y. Ono, and T.
Ito, “Mitigation of fading caused by atmospheric turbulence with FMF
coupling and maximum ratio combining used in 320-m free-space optical
transmission of 10 Gb/s BPSK,” in _ECOC_, 2016, pp. 1205-1207.

[21] D. Zheng, Y. Li, E. Chen, B. Li, D. Kong, W. Li, et al., “Free-space
to few-mode-fiber coupling under atmospheric turbulence,” _Opt. Express_,
vol. 24, pp. 18739-18744, 2016.

[22] Bin Huang et al., “Turbulence-resistant free-space optical communication using few-mode preamplified receivers,” in _ECOC_, 2017, paper
Tu.2.E.4.

[23] D. J. Geisler, T. M. Yarnall, G. Lund, C. M. Schieler, M. L. Stevens, N.
K. Fontaine, et al., “Experimental comparison of 3-mode and single-mode
coupling over a 1.6-km free-space link,” in _Proc. SPIE, Free-Space Laser_
_Communication and Atmospheric Propagation_, Vol. 10524, 105240H,
2018.

[24] D. Zheng, Y. Li, H. Zhou, Y. Bian, C. Yang, W. Li, et al., “Performance
enhancement of free-space optical communications under atmospheric
turbulence using modes diversity coherent receipt,” _Opt. Express_, vol.
26, pp. 28879-28890, 2018.

[25] Shanyong Cai, Zhiguo Zhang, Xue Chen, “Few-mode EDFA based alloptical relaying system for atmospheric channels,” in _CLEO_, 2018, San
Jose, California, p. JTu2A.37.

[26] X. Tong et al., “Simulating atmospheric turbulence using a spatial
light modulator based on fourier transform,” in _CLEO_, 2014, San Jose,
California, p. SM4J.3.

[27] L. C. Andrews and R. L. Phillips, _Laser Beam Propagation Through_
_Random Media_, 2nd ed. WA Bellingham:SPIE 2005.




[28] N. A. Olsson, “Lightwave systems with optical amplifiers,” _J. Lightwave_
_Technol._, vol. 7, pp. 1071-1082, 1989.


**Shanyong Cai** received his Ph.D. degree in information and communication engineering from Beijing University of Posts and Telecommunications
(BUPT), Beijing, China, in 2017 and the M.S. degree in optics from South
China Normal University, Guangzhou, China, in 2013. He currently holds
a postdoctoral position with the Institute of Information Photonics and
Optical Communications, BUPT. His research interests include space-division
multiplexing (SDM), free space optical communication (FSO) and orthogonal
frequency-division multiple access (OFDMA) PON.


**Zhiguo Zhang** received the B.S. degree from Shandong University, Shandong,
China, in 2002 and the Ph.D. degree from Beijing University of Posts and
Telecommunications (BUPT), Beijing, China, in 2007. He is now an associate
professor of Institute of Information Photonics and Optical Communications,
BUPT. His main research interests include free space optical communication,
optical fiber sensor and optical access networks.


**Xue Chen** received the B.S. degree from Dalian University of Technology,
Dalian, China, in 1982 and the M.S. degree from Beijing University of Posts
and Telecommunications (BUPT), Beijing, China, in 1985. She is now a
professor of Institute of Information Photonics and Optical Communications,
BUPT. Her main research interests focus on backbone optical transmission
and optical access networks.


