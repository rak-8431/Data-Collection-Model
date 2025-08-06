1

# BIA Transmission in Rate Splitting-based Optical Wireless Networks


Ahmad Adnan Qidan, Khulood Alazwary, Taisir El-Gorashi, Majid Safari, Harald Haas, Richard V. Penty, Ian H.
White, and Jaafar M. H. Elmirghani



_**Abstract**_ **—Optical wireless communication (OWC) has recently**
**received massive interest as a new technology that can sup-**
**port the enormous data traffic increasing on daily basis. In**
**particular, laser-based OWC networks can provide terabits per**
**second (Tbps) aggregate data rates. However, the emerging OWC**
**networks require a high number of optical access points (APs),**
**each AP corresponding to an optical cell, to provide uniform**
**coverage for multiple users. Therefore, inter-cell interference**
**(ICI) and multi-user interference (MUI) are crucial issues that**
**must be managed efficiently to provide high spectral efficiency.**
**In radio frequency (RF) networks, rate splitting (RS) is proposed**
**as a transmission scheme to serve multiple users simultaneously**
**following a certain strategy. It was shown that RS provides**
**high data rates compared to orthogonal and non-orthogonal**
**interference management schemes. Considering the high density**
**of OWC networks, the application of RS within each optical cell**
**might not be practical due to severe ICI. In this paper, a new**
**strategy is derived referred to as blind interference alignment-**
**rate splitting (BIA-RS) to fully coordinate the transmission**
**among the optical APs, while determining the precoding matrices**
**of multiple groups of users formed beforehand. Therefore, RS can**
**be implemented within each group to manage MUI. The proposed**
**BIA-RS scheme requires two layers of power allocation to achieve**
**high performance. Given that, a max-min fractional optimization**
**problem is formulated to optimally distribute the power budget**
**among the groups and the messages intended to the users of**
**each group. Finally, a power allocation algorithm is designed**
**with multiple Lagrangian multipliers to provide practical and**
**sub-optimal solutions. The results show the high performance of**
**the proposed scheme compared to other counterpart schemes.**


_**Index Terms**_ **—Optical wireless communications, interference**
**management, power allocation, optimization problems**


I. I NTRODUCTION
# T He use of the Internet has massively increased in recentyears due to emerging technologies such as Internet

of Things (IoT), robotics, video streaming, 3D printing and
virtual reality (VR), etc. This unprecedented growth in data
traffic causes several challenges on current radio frequency
(RF) networks including lack of resources, power consumption
and secrecy. Therefore, researchers in both industrial and
academic communities have investigated the possibility to
define new technologies that can work with RF networks to
support high-user demands and relax traffic-congestion in the
next generation (6G) of wireless communications [1]. Optical
wireless communication (OWC) has received attention as a
promising technology with the potential to overcome the drawbacks of RF networks where the optical band offers licensefree bandwidth, improved secrecy and usually optical access
points (APs) provide high energy efficiency compared with RF
APs. An OWC network can provide an aggregate data rate in



a range of gigabit per second (Gbps) using conventional light
emitting diodes (LEDs) [1], [2]. Like other technologies, OWC
faces several challenges such as light blockage, the confined
converge area of the optical AP, and the low modulation speed
of LED light sources [3], [4]. It is worth mentioning that
increasing the number of LED-based optical APs in an indoor
environment can provide a wide coverage area and seamless
user-transition. However, LEDs usually are installed primarily
for illumination, and therefore, increasing the number of LEDs
is limited by the recommended illumination levels in such
indoor environments. Alternatively, Infrared lasers such as
vertical-cavity surface-emitting lasers (VCSELs) can be used
for data transmission since they have high modulation speeds
compared to LEDs, and they are commercially available at
low prices. In an indoor environment, clusters of VCSELs
can be deployed on the ceiling to provide uniform coverage.
However, the total radiated power of the VCSELs must be
within eye safety regulations. It was shown that VCSEL-based
OWC networks can provide up to terabits per second (Tbps)
aggregate data rates [5]–[7].
Interference management is a crucial issue in high density
multiple-input and multiple-output (MIMO) OWC scenarios
where multiple users must be served simultaneously to enhance spectral efficiency. Various orthogonal techniques can be
applied to allocate resources in an orthogonal fashion among
users. Despite the avoidance of interference, users might
experience low quality of service due to lack of resources.
Recently, non-orthogonal multiple access (NOMA) [8], [9]
has been proposed for OWC to manage multi-user interference
(MUI) through exploiting the power domain at the transmitters
where users are classified as strong and weak users, and
then, power allocation is performed considering the channel
quality of each user. It was shown that NOMA provides high
spectral efficiency in OWC compared with other orthogonal
transmission schemes due to the fact that the resources of

the network can be reused among users at a given time

[9]. However, if users have comparable channel gains, the
application of NOMA becomes a challenge. Besides, the
strong users in NOMA might perform multi-layer successive
interference cancellation (SIC) to decoded the information
intended to all other users, which results in high complexity
for such users.


_A. Related Works_


For RF networks, a new transmission scheme referred to
as rate splitting (RS) was proposed in [10] to decode part


of the interference, while treating the other part as noise. RS
is usually defined as a bridge between two different interference management strategies, orthogonal and non-orthogonal.
Basically, in a wireless network serving multiple users, the
methodology of RS relies on splitting the message of each user
into common and private messages in order to combine all the
common messages of the users into a super common message
superimposed on top of the private messages. In RS, users first
decode the super common message with minimum error probability, and remove it from the received signal using SIC. Then,
each user decodes its private message while treating the other
private messages as noise. Interestingly, the power must be
carefully allocated between the common and private messages
to minimize MUI and maximize the spectral efficiency of the
network. In [11], a closed-form strategy for RS was proposed
to serve _K_ users in a time correlated multiple-input singleoutput (MISO) broadcast channel scenario. It was shown that
the strategy of splitting the message of each user into two parts
offers higher sum rates compared to traditional interference
management schemes schemes such as zero forcing (ZF) and
TDMA. In [12], the RS strategy was applied in a downlink
multi-user MISO system to achieve high quality of service
under low power consumption. In [13], a novel scheme called
hierarchical rate splitting (HRS) using two-layers of RS was
proposed to manage intra-group and inter-group interference in
MIMO networks. In [14], a topological RS (TRS) scheme with
weighted sum interpretation is derived in _L_ -cell MISO interference channel scenarios. In HRS and TRS, users are arranged
into groups, and multiple common messages are transmitted
to the formed groups where each common message contains
the private messages of the users belonging to a certain group.
The superiority of HRS and TRS was demonstrated compared
to traditional RS in terms of the data rate achieved due to

the fact that theses more advanced schemes reduce the noise

resulting from the use of SIC at each user.
In the context of OWC, the application of RS has been
considered in [15]–[17]. Specifically, in [15], RS was used
to manage the interference between two users served by a
signal optical cell deployed in an indoor environment where
an optimization problem is formulated to maximize the sum
rate under the power constraint of the optical transmitter. In

[16], the performance of RS and HRS schemes were evaluated
in a multi-user signal cell OWC network, where it was shown
that the data rate achieved by RS and/or HRS decreases
considerably as the number of users increases due to noise
enhancement. In [17], an optimization problem was formulated
to allocate the power of the optical cell among the messages
of the RS scheme with the aim of enhancing the sum rate
of the network. However, the application of the proposed RS
schemes in the literature is not straightforward when it is
considered for high density OWC networks. In other words,
the emerging OWC networks using lasers are composed of
a high number of optical APs due to the confined coverage
area of these optical APs. Therefore, users might experience
severe inter-cell interference (ICI) if the transmission among
the optical APs is not coordinated properly. In [18], the RS
scheme was applied in a multiple cell OWC to manage MUI
within the coverage of each cell, while a coordinated multi


2


point transmission (CoMP) technique was implemented to
enhance signal to noise ratio (SNR) for users located at the
edges of the cells. It is worth mentioning that CoMP is enabled
in an OWC network through backbone links connecting all
the optical APs together to share the data streams intended
to all the users [19]. One of the limitations in using CoMP
for ICI in laser-based OWC networks is that users located at

the center of their corresponding cell are also subject to ICI
from the adjacent cells due to the small coverage area of each
optical AP. One of the solutions for this issue is to consider a
frequency reuse (FR) approach or to implement ZF on top of
CoMP to cancel ICI at the users located at the center of each

cell. Note that, the implementation of FR might affect the
spectral efficiency of the network considerably. In addition,
ZF is known by its low performance at low SNR regime,
and the design of the ZF precoder along with CoMP involves
high complexity especially in RS-based OWC networks where
power allocation is essential to address [20].
Recently, blind interference alignment (BIA) has been
considered as a promising transmission scheme due to its
unique interference management strategy that offers coordination among multiple optical APs and allocate non-orthogonal
resources to all users with the guarantee of MUI management

[21]. Interestingly, applying BIA can be possible if the users
receive linearly independent channel responses from all the
transmitters. In [22], a reconfigurable optical detector composed of multiple photodiodes is derived to apply BIA in
OWC networks. In [23], it was shown that BIA is more
suitable for OWC networks compared to ZF and orthogonal
transmission schemes due to its ability to fully coordinate the
transmission among the transmitters, turning the ICI signals
into useful signals for all the users regardless of their locations.
However, BIA suffers performance degradation as the number
of users increases due to the requirements of the channel
coherence time and noise enhancement [23]–[25]. It is worth
mentioning that, the strategy of BIA can be redesigned as
a precoder that achieves full coordination among the optical
APs, and manages the interference among multiple groups of
users rather than MUI in order to relax the BIA limitations

[26].
The discussion above has motivated this work to design a robust transmission scheme referred to as BIA-RS from now on,
which combines the features of BIA and RS, where the BIA
precoder manages ICI and the interference among multiple
groups of users, while RS manages MUI. In the literature of
BIA, uniform power allocation schemes are usually considered
among the resources allocated to multiple users. However, the
proposed BIA-RS needs a new power allocation scheme that
guarantee a high quality of service for multiple users. In the
following, the main contributions of this work are reported in
detail.


_B. Main contributions_


We consider an OWC network composed of multiple APs
using VCSEL, which is a strong candidate in the emerging 6G
OWC networks. Each optical AP operates under eye safety
regulations, and illuminates a confined area. All the optical


3



APs overlap among each other causing ICI for multiple users
distributed on the communication floor. In this work, the users
are divided into multiple groups to relax noise enhancement,
and the ICI signals are managed as useful signals using a
precoder designed according to the BIA strategy that also
manages inter-group interference, and therefore, RS can be
implemented successfully within each group to manage MUI.
In contrast to the literature, the integration of BIA and RS
is investigated for the first time in this paper. Additionally,
the strategy of BIA simply assumes a fixed power allocation
approach, which can cause high power consumption for the
proposed BIA-RS scheme. Therefore, power allocation is
investigated to enhance the overall performance of the network
and guarantee high quality of service for the users. The main
contributions can be listed as follows


_•_ The proposed BIA-RS scheme is derived for interference
management in a laser-based OWC network, which involves two steps. First, BIA operates as an outer precoder
where a transmission block comprising resource blocks
is built from the whole set of optical APs, i.e., full
coordination. These resource blocks are determined ac
cording to the number of optical APs and groups of users,
and they are allocated in a non-orthogonal fashion with
the guarantee of inter-group interference management.
Second, RS is applied for MUI within each group where
the power allocated to a certain group is divided between
two different messages, common and private messages.
Furthermore, the achievable sum rate of the proposed
BIA-RS scheme is derived to define it as a general
framework applicable to different scenarios.

_•_ Power allocation is crucial in OWC networks where the

power budget must be used efficiently. In the context
of BIA-RS, two layers of power allocation, i.e., power
allocation among the groups of users and power allocation among the messages intended to the users of each
group, are needed to maximize the overall sum rate
of the network. Interestingly, a fixed power allocation
approach among the groups can be considered, as well
as among the common and private messages. However,
it might result in waste of power due to the fact that
users belonging to a certain group might not use their
power fully. In this context, an optimization problem is
formulated for power allocation under certain constraints
to maximize the minimum sum rate within each group.

_•_ The formulated optimization problem is defined as maxmin fractional program with a particular structure, which
is difficult to solve, Therefore, the optimization problem
is reformulated to solve using the parametric approach.
The new objective function contains four Lagrangian
multipliers. Two of these multipliers guarantee low power
consumption, while the other two multipliers guarantee
that the users belonging to each group experience high
quality of service. The overall power allocation algorithm
iterates over these multipliers until a significant suboptimal solution is reached and the sum rate of the
network is maximized.


The results demonstrate that our proposed BIA-RS scheme









|AP 1<br>Ceiling|AP 𝑙 AP 𝑙′<br>AP 𝑳<br>Central<br>Unit<br>User 𝐾|Col3|
|---|---|---|
|**Floor**<br>**Receiver plane**<br>User 1<br>User 2<br>**RF UL transmission**<br>User𝑘|||
|**Floor**<br>**Receiver plane**<br>User 1<br>User 2<br>**RF UL transmission**<br>User𝑘|||


Fig. 1. An OWC network composed of a number of optical APs serving
multiple users.


achieves high performance in terms of sum data rate, BER and
energy efficiency in dense OWC networks compared to BIA,
NOMA, RS and two baseline schemes derived according to
the majority of work in the literature.
The remainder of this paper is organized as follows. In
Section II, the system model of the OWC network considered
is described. In Section III, the proposed BIA-RS scheme
is derived in detail. The formulation and analysis of power
allocation for the proposed scheme are derived in Section IV.
Finally, Section V presents simulation results, and Section VI
provides concluding remarks and future work.
_Notation_ . The notations considered in this work are defined
as follows. First, matrices and vectors are denoted by the bold
upper case and lower case letters, respectively. To represent
identity and zero matrices with _M × M_ dimension, we call
out to **I** _M_ and **0** _M_ notations, respectively, while **0** _M,N_ denotes
a _M ×_ _N_ zero matrix, [ ] _[T]_ and [ ] _[H]_ indicate the transpose and
hermitian transpose operators, respectively. Finally, col _{}_ is
the column operator that stacks the considered vectors in a
column.


II. S YSTEM M ODEL


An indoor downlink OWC network is considered as shown

in Fig. 1. We define a set, _L_, consisting multiple optical APs,
_L, l_ = �1 _, . . ., L_ �, installed on the ceiling where each optical
AP is an array of _L_ _v_ _× L_ _v_ VCSELs in order to expand its
coverage area. On the receiving plane, a set, _K_, is defined
consisting multiple users, _K, k_ = �1 _, . . ., K_ �, distributed
randomly where each user is equipped with an optical detector
with _M, m_ = �1 _, . . ., M_ �, photodiodes to guarantee wide
field of view (FoV) [22], [23]. The users can be arranged into
a set, _G_, consisting multiple groups, _G, g_ = �1 _, . . ., G_ �, where
each group, _g_, is formed of a set, _K_ _g_, consisting multiple users,
_K_ _g_ _, k_ = �1 _, . . ., K_ _g_ �. The groups of users are formed using
a well known clustering algorithm called _K_ -means algorithm

[23] where users located at a distance less than or equal to


a threshold distance _d_ _th_ are more likely to form a group. In
the network considered, users experience severe ICI, which is
managed in a certain way as explained in the rest of the paper
where the transmission among _L_ optical APs is coordinated
forming a large-scale optical cell. Given that, the received
signal at photodiode _m_ of a generic user _k_, i.e., without
considering the formation of _G_ groups, from _L_ optical APs
can be written as


_y_ [[] _[k]_ []] [ _n_ ] = _ζ_ **h** [[] _[k]_ []] ( _m_ [[] _[k]_ []] [ _n_ ]) _[T]_ **x** [ _n_ ] + _z_ [[] _[k]_ []] [ _n_ ] _,_ (1)


where _ζ_ is the receiver responsivity, **h** [[] _[k]_ []] ( _m_ [[] _[k]_ []] [ _n_ ]) _[T]_ _∈_ R _[L]_ + _[×]_ [1],
_m_ [[] _[k]_ []] [ _n_ ] is the channel state of photodiode _m_ at time slot _n_,
and **x** = _ρ√P_ [[] _[k]_ []] **s** [[] _[k]_ []] + _ρ_ [�] _[K]_ _k_ _[′]_ = _̸_ _k_ _√P_ [[] _[k]_ _[′]_ []] **s** [[] _[k]_ _[′]_ []] + _ρI_ _Dc_ _×_ **1** _L×_ 1 is


_̸_



_P_ [[] _[k]_ []] **s** [[] _[k]_ []] + _ρ_ [�] _[K]_ _k_ _[′]_ = _̸_ _k_ _√_


_̸_



and **x** = _ρ√P_ [[] _[k]_ []] **s** [[] _[k]_ []] + _ρ_ [�] _[K]_ _k_ _[′]_ = _̸_ _k_ _√P_ [[] _[k]_ _[′]_ []] **s** [[] _[k]_ _[′]_ []] + _ρI_ _Dc_ _×_ **1** _L×_ 1 is

the transmitted signal where _ρ_ is the electric to optical power
conversion factor, _P_ [[] _[k]_ []] is the power allocated to user _k_, **s** [[] _[k]_ []]

is the useful information of user _k_, [�] _[K]_ _k_ _[′]_ = _̸_ _k_ _√P_ [[] _[k]_ _[′]_ []] **s** [[] _[k]_ _[′]_ []] is the

information sent to other users, and _I_ _Dc_ is the direct current
that guarantees the non-negativity of the transmitted signal
1, which can be removed from the received signal using a
capacitor. Moreover, _z_ [[] _[k]_ []] is real valued additive white Gaussian
noise with zero mean and variance determined as contributions

from shot noise, thermal noise and the intensity noise of the
laser [6]. In this work, all the optical APs are connected
through a central unit (CU) that has information regarding the
distribution of the users and the channel coherence time. It also

controls the resources of the network such that optimization
problems with different contexts can be performed to enhance
the performance of the network. Moreover, a WiFi AP is
deployed to provide uplink transmission where users can
forward the information needed for solving the optimization
problems.



4


where _r_ is the radial distance from the beam spot center and
_P_ _tr_ is the transmit power per the beam. On the user side,
each optical detector is composed of _M_ photodiodes [2] with a
whole detection area given by _A_ _rec_, where the area of each
photodiode equals to _A_ _m_ = _[A]_ _M_ _[rec]_ with radius _r_ _m_, _m ∈_ _M_ .

Note that, each photodiode points to a distinct direction to
guarantee wide FoV, and its orientation vector is determined
by the elevation _θ_ [[] _[k,m]_ []] and azimuth _α_ [[] _[k,m]_ []] angles on the x-y
plane, as follows


ˆ
**n** [[] _[k,m]_ []] = sin _θ_ [[] _[k,m]_ []] [�] cos _α_ [[] _[k,m]_ []] [�] _,_
� � �

(4)
sin _θ_ [[] _[k,m]_ []] [�] sin _α_ [[] _[k,m]_ []] [�] _,_ cos _θ_ [[] _[k,m]_ []] [��] _,_
� � �

_̸_


_̸_



_̸_


is the useful information of user _k_, [�] _[K]_ _k_ _[′]_ = _̸_ _k_ _√_



_̸_

At this point, the irradiance angleuser _k_ can be determined by _ϕ_ [[] _t_ _ϕ_ _[k]_ []] [[] _t_ _[k]_ = cos []] of the VCSEL towards _[−]_ [1] [ �] **n** ˆ _∥_ _t_ **d** _·_ **t** **d** _,_ **kt** _,_ _∥_ **k** �, and

_̸_



_̸_


user _k_ can be determined by _ϕ_ [[] _t_ _[k]_ []] = cos _[−]_ [1] [ �] **n** ˆ _∥_ _t_ **d** _·_ **t** **d** _,_ **kt** _,_ _∥_ **k** �, and

_̸_ the incidence anglecos _[−]_ [1] [ �] **n** ˆ [[] _[k,m]_ _∥_ **d** []] **t** _·−_ _,_ **k** _∥_ **d** **t** _,_ **k** � _ψ_, where _t_ _[k]_ [(] _[m]_ [)][ can be expressed as] **d** **t** _,_ **k** = **P** _t_ _−_ **P** _k_ is the distance _[ ψ]_ _t_ _[k]_ [(] _[m]_ [) =]



_̸_


_̸_

cos _[−]_ [1] [ �] **n** ˆ [[] _[k,m]_ _∥_ **d** []] **t** _·−_ _,_ **k** _∥_ **d** **t** _,_ **k** �, where **d** **t** _,_ **k** = **P** _t_ _−_ **P** _k_ is the distance

vector determined according to the locations of the transmitter
and user, **P** _t_ and **P** _k_, respectively. In this context, the spatial
distribution of the intensity of the transmitter is a function of
_∥_ **d** **t** _,_ **k** _∥_ and _ϕ_, i.e., _I_ _t_ ( _∥_ **d** **t** _,_ **k** _∥, ϕ_ ). Thus, the optical channel
between photodiode _m_ of user _k_ and the VCSEL is given by



_̸_


_̸_


_h_ [[] _[t,m]_ []] = _I_ _t_ ( _∥_ **d** **t** _,_ **k** _∥, ϕ_ ) _A_ _m_ _G_ _m_ cos( _ψ_ _t_ _[k]_ [(] _[m]_ [))][rect] � _ψ_ _t_ _[k]_ Ψ [(] _F_ _[m]_ [)]

= [2 cos][(] _[ψ]_ _t_ _[k]_ [(] _[m]_ [))] _[P]_ _[tr]_ _[A]_ _[m]_ _[G]_ _[m]_
_πW_ [2] ( _∥_ **d** **t** _,_ **k** _∥_ cos _ϕ_ [[] _t_ _[k]_ []] [)]



_̸_


_̸_


�



_̸_


_̸_


�



_̸_


_̸_


_,_ (5)
�



_̸_


_̸_


exp



_̸_


_̸_


_−_ [2] _[∥]_ **[d]** **[t]** _[,]_ **[k]** _[∥]_ [2] [ sin] [2] _[ϕ]_ [[] _t_ _[k]_ []]

� _W_ [2] ( _∥_ **d** **t** _,_ **k** _∥_ cos _ϕ_ [[] _t_ _[k]_ []] [)]



_̸_


_̸_


rect _ψ_ _t_ _[k]_ [(] _[m]_ [)]

Ψ

�



_̸_


_̸_


Ψ



_̸_


_̸_


where _G_ _m_ is the gain of the photodiode, and Ψ _F_ is the field of



_̸_


_̸_


= 1 if 0 _≤_ _ψ_ _t_ _[k]_ _[≤]_ [Ψ] _[F]_ [, or it equals]
�



_̸_


_̸_


_A. Transmitter and receiver_


We consider each optical AP as an array of VCSELs
operating under eye safety regulations [5], [6]. Basically, the
VCSEL transmitter has Gaussian beam profile dictated by
the DC bias current applied, and its power distribution is
determined based on the beam waist _W_ 0, the wavelength _λ_
and the distance _d_ through which the beam travels. In this
context, the beam radius of the VCSEL at the receiving plane
located at distance _d_ is given by



_̸_


_̸_


view where rect _ψ_ _t_ _[k]_ [(] _[m]_ [)]

Ψ

�



_̸_


_̸_


Ψ



_̸_


_̸_


zero otherwise. As considered in the majority of the previous
works on OWC, we neglect the diffuse components of the
optical channel considering the fact that the biggest portion of
the optical power received is due to the line of sight (LoS)
components [5]–[7].



_̸_


_̸_


_W_ ( _d_ ) = _W_ 0



_̸_


_̸_


�



_̸_


_̸_


_d_
1 +
� _d_



_̸_


_̸_


_d_ _Ra_



_̸_


_̸_


2 [�] [1] _[/]_ [2]
�



_̸_


_̸_


_,_ (2)



_̸_


_̸_


where _d_ _Ra_ is the Rayleigh range determined by _d_ _Ra_ = _[πW]_ _λ_ [ 2] 0 _[n]_ _,_
where _n_ is the refractive index of the medium, which is air in
this case, i.e., _n_ = 1. Moreover, the spatial distribution of the
intensity of the VCSEL over the transverse plane at distance
_d_ can be expressed as



_̸_


_̸_


_I_ _t_ ( _r, d_ ) = 2 _P_ _tr_ _−_ 2 _r_ [2]
_πW_ [2] ( _d_ ) [exp] � _W_ [2] ( _d_ )



_̸_


_̸_


_,_ (3)
�



_̸_


_̸_


_B. Eye safety_


The use of the VCSEL or any IR laser as a transmitter
in indoor environments might be harmful to the human eye
where a power constraint must be imposed to ensure that the
transmit power of the VCSEL is safe at any position in the
room. According to [5], the maximum permissible exposure
to the power of the laser is set as a function of the wavelength
and the exposure time. Therefore, the exposure level at the
most hazard potion in the room must be less than or equal
to the maximum permissible exposure, more details are in
the appendix. At this point, we limit the transmit power
of the VCSEL to any value within the range [ _P_ min _, P_ max ],
where _P_ min is the minimum power to turn the VCSEL on,
and _P_ max is the maximum permissible power. It is worth


2 Usually, the number of photodiodes in such optical detectors must be at
least equal to the number of the optical APs in the environment to guarantee
the ability to provide linearly independent channel responses [5], [6].



_̸_


_̸_


1 We consider a fixed value for _I_ _Dc_ ensuring that the VCSEL transmitters
work in the linear region. Note that, enhancing the DC biasing current can
be achieved through complex optimization problems, which is not the scope
of this work.


**Optical AP 1** **Optical AP 2**








|𝑔]|𝐡𝟏(𝟏)|𝐡𝟏(𝟐)|Col4|Col5|𝐡𝟏(𝟏)|
|---|---|---|---|---|---|
|𝑔′]<br>𝐡𝟐(𝟏)|𝑔′]<br>𝐡𝟐(𝟏)|𝐡𝟐|(𝟏)|(𝟏)|𝐡𝟐(𝟐)|















Fig. 2. An OWC use case where _L_ = 2 APs serving _G_ = 2 groups, each
group _g_ with _K_ _g_ = 2 users. The users of each group receive the same signal.


mentioning that the power range corresponds to the maximum
and minimum input currents for the VCSEL, [ _I_ min _, I_ max ],
where the amplitude of the transmitted signal must be less
than or equal to min( _I_ _Dc_ _−_ _I_ min _, I_ max _−_ _I_ _Dc_ ).
In this work, each optical AP _l ∈L_ contains _L_ _v_ _× L_ _v_
is the total transmit power of the AP, ensuring that all theVCSELs, and therefore, _P_ min _≤_ _L_ _v_ _P×_ _l_ _L_ _v_ _[≤]_ _[P]_ [max] [, where] _[ P]_ _[l]_
VCSELs transmit the same power, which complies with the
eye safety regulation as determined in the appendix.


III. A N OVEL R ATE S PLITTING  - BASED I NTERFERENCE

M ANAGEMENT S CHEME


The conventional RS scheme derived in [13], [16] is suitable
for RF networks due to the large coverage area of the RF AP.
However, RS is subject to performance-degradation in high
density OWC networks in which a high number of optical
APs are deployed to expand the coverage and serve multiple
active users simultaneously. In other words, users in an OWC
network experience severe ICI if the transmission among
the optical APs is not coordinated properly. Therefore, we
design a novel and general framework transmission scheme,
namely BIA-RS transmission, which smartly combines the
features of both BIA and RS resulting in a robust interference management scheme. Basically, the BIA methodology
is followed to design an outer precoder that coordinates the
transmission among multiple APs, turning ICI into useful
information, and allocates non-orthogonal resources to users
divided into multiple groups in a way that guarantees enough
dimensions for the users to measure inter-group interference.
Therefore, parallel RS schemes can work simultaneously in
multiple groups to manage intra-group interference and maximize the performance of the network. It is worth mentioning
that traditional BIA schemes have low performance in OWC
networks as the size of the transmission block increases due

to the requirements of the channel coherence time, which is
determined according to the number of APs and users [23]–

[25] [26]. However, the transmission block of BIA-RS is
given by the number of APs and groups, and therefore, its
application relaxes such requirements. In this section, we first



5


report the design of the BIA-RS scheme for a use-case, and
then, the general case is considered to derive the sum rate of
the network.


_A. Motivational example of BIA-RS_


For illustrative purposes, we first derive the mathematical
expressions of the BIA-RS scheme for a toy OWC example
that is composed of _L_ = 2 optical AP serving _K_ = 4 users
forming _G_ = 2 groups, each group with _K_ _g_ users, as shown
in Fig. 2. In this context, the methodology of BIA explained in
the previous section is followed to coordinate the transmission
and determine the precoding matrix of each group denoted by
**B** [[] **[g]** []], i.e., the users of each group use the same outer precoding
matrix, such that the interference among the groups is aligned.
Therefore, the transmitted signal considering the application of
RS within each group can be expressed as



It is worth pointing out that these outer precoding matrices
are given by 0 and 1 following the structure of the BIA
transmission block as shown in Fig. 2. Focussing on user 1
belonging to group 1, without loss of generality, and omitting
the received DC part to shorten the equation, the received



**X** = **B** [[1]] � _ρ_ �



�



_P_ _c_ [[1]] **[w]** _c_ [[1]] **[s]** [[1]] _c_ [+] _[ ρ]_



_K_ _g_
�


_k_ =1



� _P_ _p_ [[] _[k,]_ [1]] **w** _p_ [[] _[k,]_ [1]] **s** [[] _p_ _[k,]_ [1]]



+ **B** [[2]] � _ρ_ �



�



_P_ _c_ [[2]] **[w]** _c_ [[2]] **[s]** [[2]] _c_ [+] _[ ρ]_



_K_ _g_
�


_k_ =1



� _P_ _p_ [[] _[k,]_ [2]] **w** _p_ [[] _[k,]_ [2]] **s** [[] _p_ _[k,]_ [2]]



+ _ρI_ _Dc_ _×_ **1** 2 _×_ 1 _,_ (6)


where _P_ _c_ [[] _[g]_ []] is the power of the common message intended
to group _g_, **w** _c_ [[] _[g]_ []] is the unit-norm precoding vector of the
common message intended to group _g_ and **s** [[] _c_ _[g]_ []] denotes the
common message intended to users 1 and 2 belonging to
group _g_ . Moreover, _P_ _p_ [[] _[k,g]_ []], _k ∈K_ _g_, is the power allocated to
the private message intended to user _k_ belonging to group _g_,
**w** _p_ [[] _[k,g]_ []] is the unit-norm precoding vector of the private message
intended to user _k ∈K_ _g_, and **s** [[] _p_ _[g]_ []] = [ **s** [[1] _p_ _[,g]_ []] _,_ **s** _p_ [[2] _[,g]_ []] ] _∈_ C [2] is
the data vector of the private messages intended to the user
1 and 2 of group _g_ . In this example, the transmission from
two transmitters to two groups must occur over a predefined
transmission block comprising three time slots in accordance
to the BIA methodology as in (6), where the users of each
group switch their channel pattern over two time slots to
receive information, while devoting a certain time slot to
measure the interference received due to the transmission to

the adjacent group. Therefore, the BIA-based outer precoding
matrices for groups 1 and 2 denoted by **B** [[1]] and **B** [[2]],
respectively, can be expressed as



 _,_ **B** [[2]] =



**I** **2**

 **0** **2**

 **I** **2**





 _,_ (7)



**B** [[1]] =



**I** **2**

 **I** **2**

 **0** **2**


signal can be expressed as


**y** [[1] _[,]_ [1]] =



�



_K_ _g_
�


_k_ =1



� _P_ _p_ [[] _[k,]_ [1]] **w** _p_ [[] _[k,]_ [1]] **s** [[] _p_ _[k,]_ [1]]









� _ρ_ �



_P_ _c_ [[1]] **[w]** _c_ [[1]] **[s]** [[1]] _c_ [+] _[ρ]_



_ζ_



 **hh** [[1][[1] _[,][,]_ [1]][1]] (2)(1) _[T][T]_

 **0** _[T]_ 2 1







**h** [[1] _[,]_ [1]] (2) _[T]_



**0** _[T]_ 2 _,_ 1



~~�~~ ~~��~~ ~~�~~

rank=2



 **h** [[1] **0** _[,]_ [1]] _[T]_ 2 (1) _,_ 1 _[T]_

 **h** [[1] _[,]_ [1]] (1) _[T]_







6


consider an OWC system composed of _L_ optical APs serving
_K_ users arranged into a set of groups _G_, and each group
contains _K_ _g_ users. The proposed BIA-RS scheme has the
ability to coordinate the transmission among _L_ optical APs and
deliver interference-free signals for the users in the network
according the the following criterion; _the methodology of BIA_
_is used to create a transmission block comprising a number_
_of alignment blocks allocated to each group by the whole_
_set of the transmitters. In contrast to the conventional BIA_
_schemes, the number of alignment blocks allocated to each_
_group is given by ℓ_ = _{_ 1 _, . . .,_ ( _L −_ 1) _[G][−]_ [1] _}, and therefore,_
_a total of G ×_ ( _L −_ 1) _[G][−]_ [1] _alignment blocks are built for_
_all the groups over the transmission block. To satisfy the_
_rules of constructing these alignment blocks while guarantee_
_the ability to measure inter-group interference by the users_
_belonging to each group, the transmission block must comprise_
( _L −_ 1) _[G]_ + _G ×_ ( _L −_ 1) _[G][−]_ [1] _time slots._ Once the construction of the transmission block is determined, the BIA-based
outer precoding matrix of each group **B** [[] _[g]_ []] can be designed
by arranging each alignment block _ℓ_ into a column in the
precoding matrix, and the rows corresponding to the time slots
over which the transmission occurred are given by _L × L_
identity matrices. For instance, in equation (7), the precoding
matrix **B** [[1]] contains 2 _×_ 2 identity matrices in the first and
second rows corresponding to the first and second time slots
that form the only alignment block allocated to group 1,
which is determined according to the number of transmitters
and groups in that use case. It is worth mentioning that the
outer precoding matrices for all the groups can be determined
in this way following the structure of the BIA transmission
block predefined at the transmitters. Considering that the users
belonging to the group use the same outer precoding matrix,
the transmitted signal for the general case can be expressed

as



�



_K_ _g_
�


_k_ =1



�



_P_ _p_ [[] _[k,]_ [2]] **w** _p_ [[] _[k,]_ [2]] **s** [[] _p_ _[k,]_ [2]]









� _ρ_ �



_P_ _c_ [[2]] **[w]** _c_ [[2]] **[s]** [[2]] _c_ [+] _[ρ]_



+ _ζ_



**0** _[T]_ 2 _,_ 1
**h** [[1] _[,]_ [1]] (1) _[T]_



~~�~~ ~~��~~ �

rank=1



 _zz_ [[1][[1] _[,][,]_ [1]][1]] (1)(2)

 _z_ [[1] _[,]_ [1]] (3)











 _,_ (8)



+



where **y** [[1] _[,]_ [1]] = col _{y_ [[1] _[,]_ [1]] ( _κ_ ) _}_ [3] _κ_ =1 [. It can be seen from equation]
(8) that the desired information of user 1 appears into a full
rank matrix [1 1 0] _[T]_, while the interference caused by the
transmission to the users belonging to group 2 is received
into one dimension [1 0 1] _[T]_ . Thus, the desired information is
decodable after measuring and canceling inter-group interference. Note that, user 1 receives the desired information over
the first time slot polluted with interference and the second
time slot, which is an interference-free time slot. In other
words, the first and second time slots form an alignment block
over which the users of group 1 receive information. As a
consequence, user 1 devotes the third time slot to measure
and cancel the interference received over the first time slot
at the cost of noise enhancement. Thus, the received signal
of user 1 belonging to group 1 after inter-group interference
cancellation can be written as



**y** ˜ [[1] _[,]_ [1]] = _ρζ_ **h** [[1] _[,]_ [1]] (1) _[T]_
� **h** [[1] _[,]_ [1]] (2) _[T]_



�� ~~�~~ _P_ _c_ [[1]] **[w]** _c_ [[1]] **[s]** [[1]] _c_ [+] �



_P_ _p_ [[1] _[,]_ [1]] **w** _p_ [[1] _[,]_ [1]]



**s** [[1] _p_ _[,]_ [1]] + ~~�~~ _P_ _p_ [[2] _[,]_ [1]] **w** _p_ [[2] _[,]_ [1]] **s** [[2] _p_ _[,]_ [1]]



_z_ [1 _,_ 1] (1) _−_ _z_ [1 _,_ 1] (3)
+ _._ (9)
� � _z_ [[1] _[,]_ [1]] (2) �



�



**X** =



_G_
�



� **B** [[] _[g]_ []] _ρ_ ~~�~~

_g_ =1 �



_P_ _c_ [[] _[g]_ []] **[w]** _c_ [[] _[g]_ []] **[s]** [[] _c_ _[g]_ []] [+] _[ ρ]_ �



_P_ _p_ [[] _[k,g]_ []] **W** _p_ [[] _[g]_ []] **[s]** [[] _p_ _[g]_ []]



It can be easily seen that the received signal of user 1 is
free of inter-group interference with an increase in noise.
Interestingly, **h** (1) and **h** (2) are linearly independent channel
responses, and therefore, the information of user 1 can be
decoded after canceling intra-group interference by applying
the RS technique. In (9), the message of user 1 is split into
common and private messages, **s** [[1]] _c_ [and] **[ s]** [[1] _p_ _[,]_ [1]] . In this case, user
1 follows the same procedure of conventional RS to decode
its private message by decoding first the common message
**s** [[1]] _c_ [, while treating the private messages] **[ s]** [[1] _p_ _[,]_ [1]] and **s** [[2] _p_ _[,]_ [1]] as
noise. After that, the decoded common message is eliminated
by applying SIC, giving user 1 the opportunity to decode its
interference-free private message. Note that, user 2 belonging
to group 1 follows the same procedure to decode the private
message **s** _p_ [[2] _[,]_ [1]], as well as the other users belonging to group
2.


_B. General framework of BIA-RS_


We define the BIA-RS transmission scheme as a general
framework that is applicable for different scenarios. Thus, we



+ _ρI_ _Dc_ _×_ **1** _L×_ 1 _,_ (10)



Note that, **X** = col _{_ **x** ( _κ_ ) _}_ _[V]_ _κ_ =1 [, where] _[ V]_ [ is the total]
number of time slots that form the transmission block of
BIA, **W** _p_ [[] _[g]_ []] = **w** _p_ [[1] _[,g]_ []] _, . . .,_ **w** _p_ [[] _[k,g]_ []] _, . . .,_ **w** _p_ [[] _[K]_ _[g]_ _[,g]_ []] is the inner
� �

precoding vector that contains the inner precoding matrices
of the private messages intended to the _K_ _g_ users belonging



to group _g_, and **s** [[] _c_ _[g]_ []] = col **s** [[] _c,ℓ_ _[g]_ []]
�



( _L−_ 1) _[G][−]_ [1]
� _ℓ_



contains the

_ℓ_



common messages transmitted to group _g_, _g ∈G_, during
the entire transmission block, where **s** [[] _c,ℓ_ _[g]_ []] [is the common]
message transmitted over a certain alignment block _ℓ_ . More


over, **s** [[] _p_ _[g]_ []] = **s** [[1] _p_ _[,g]_ []] _, . . .,_ **s** [[] _p_ _[k,g]_ []] _, . . .,_ **s** [[] _p_ _[K]_ _[g]_ _[,g]_ []]
�



, where **s** [[] _p_ _[k,g]_ []] =
�



col **s** [[] _[k,g]_ []]
_p,ℓ_
�



( _L−_ 1) _[G][−]_ [1]
� _ℓ_



contains the private messages transmitted

_ℓ_



to user _k_, _k ∈K_ _g_, over all the alignment blocks allocated
to group _g_, where **s** [[] _p,ℓ_ _[k,g]_ []] is the private message transmitted
over a certain alignment block _ℓ_ . For detailed mathematical


explanation on the allocation of alignment blocks to multiple
groups over the BIA transmission block, we refer readers to

[21]. Note that, power allocation in BIA-RS transmission is
addressed in the next section.

The BIA-based outer precoding matrix of each group gives
the opportunity for _K_ _g_ users to measure and cancel the
interference received due to serving other _K_ _g_ _′_ users belonging
to adjacent group _g_ _[′]_, _g_ _[′]_ = _̸_ _g_ . At this point, the _K_ _g_ users of
each group _g_ are subject to intra-group interference. Without
loss of generality, the received signal of user _k ∈K_ _g_ polluted
by intra-group interference can be written as


_̸_


_̸_



7


where _b_ _ab_ is the ratio of the alignment blocks allocated
uniformly among the groups. For _L_ transmitters serving _G_
1
groups, it is given by _G_ + _L−_ 1 [. Moreover,] **[ R]** **[˜z]** [ is the covariance]
matrix that results from subtracting the information intended
to _G−_ 1 groups. On the other hand, the sum rate of the private
messages intended to _K_ _g_ users belonging to each group can
be expressed as

_̸_


_̸_


_̸_



_̸_

_R_ _p_ [[] _[g]_ []] [=]


_̸_


_̸_



_̸_ _K_ _g_

_−_ 1 [��]

� _b_ _ab_ _×_ E �log det � **I** + _γ_ _p_ [[] _[k,g]_ []] **H** [[] **[k]** _[,]_ **[g]** []] **H** [[] **[k]** _[,]_ **[g]** []] **[H]** **R** **˜z** _._

_k_ =1


_̸_


_̸_



_̸_


˜
**y** [[] _[k,g]_ []] = _ρζ_ **H** [[] _[k,g]_ []] � ~~�~~ _P_ _c_ [[] _[g]_ []] **[w]** _c_ [[] _[g]_ []] **[s]** [[] _c_ _[g]_ []] [+] �


_̸_


_̸_



_̸_


_P_ _p_ [[] _[k,g]_ []] **w** _p_ [[] _[k,g]_ []] **s** [[] _p_ _[k,g]_ []]


_̸_


_̸_



_̸_


(15)
As a result, the overall sum rate of the proposed scheme is
equal to _R_ BIA-RS = _R_ _c_ + [�] _[G]_ _g_ =1 _[R]_ _p_ [[] _[g]_ []] [.]


IV. P OWER A LLOCATION IN BIA-RS TRANSMISSION

The proposed BIA-RS scheme eliminates ICI and inter
_̸_ group interference following the construction of the BIA

transmission block. However, the traditional BIA transmission
block considers uniform power allocation among the groups,
which causes high power consumption if the users of a certain
group do not use their power fully. Besides, the powers of
the common and private messages must be determined in an
optimal fashion to ensure the principles of RS. In this context,
we derive a power allocation optimization problem for data
rate-maximization to efficiently use the power budget among
the messages of BIA-RS intended to the users belonging to
different groups.


_A. Problem formulation_

Considering the number of groups _G_ and the common and
private messages sent to each _K_ _g_ users, the sum rate of the
proposed BIA-RS can be expressed as


_̸_



_̸_


+ ˜ **z** [[] _[k,g]_ []] _._ (11)
�

_̸_


_̸_



_̸_


+


_̸_


_̸_



_̸_


_K_ _g_
�


_k_ _[′]_ = _̸_ _k_


_̸_



_̸_


~~�~~ _P_ _p_ [[] _[k]_ _[′]_ _[,g]_ []] **w** _p_ [[] _[k]_ _[′]_ _[,g]_ []] **s** [[] _p_ _[k]_ _[′]_ _[,g]_ []]

_̸_


_̸_



_̸_


_̸_

~~�~~ ~~��~~ �
intra-group interference


Following the conventional RS procedure in canceling intragroup interference, user _k_ can decode its desired information
at the cost of noise enhancement. However, the proposed BIARS scheme results in low noise compared with traditional RS
due to the fact that each user measures and cancels the private
messages sent to _K_ _g_ _< K_ users regardless of all other users
in the network.

We derive now the achievable sum rate of the BIA-RS

transmission scheme for the general case taking into account
the distinct features of the optical signal and the optical
power constraints. Focussing on the use of RS within each
group, the message of user _k_ is divided into common and
private messages. These messages are decodable, and user
_k_ belonging to group _g_ decodes first the common message
treating all the private messages as noise, and therefore, the
SINR of the common message is upper bounded according to

[27], and can be expressed as


2

[ _g_ ]
_cρ_ [2] _ζ_ [2] _P_ _c_ [[] _[g]_ []] �� **w** _c_ ��
_γ_ _c_ [[] _[k,g]_ []] = _cρ_ [2] _ζ_ [2] ~~[�]~~ _[K]_ _k_ =1 _[g]_ _[P]_ _p_ [ [] _[k,g]_ []] � ~~�~~ **w** _p_ [ _k,g_ � ] ~~�~~ 2 + _σ_ _z_ [2] _._ (12)

�� ��


_̸_



_̸_


_̸_


_K_ _g_
� _R_ _p_ [[] _[k,g]_ []] ( _P_ _p_ [[] _[k,g]_ []] ) _,_

_k_ =1 �


_̸_



_̸_


_̸_


_U_ ( _R_ BIA-RS ) =


_̸_



_̸_


_̸_


_G_
�


_g_


_̸_



_̸_


_̸_


_R_ _c_ [[] _[g]_ []] [(] _[P]_ [ [] _c_ _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] ) +
�


_̸_



_̸_


_̸_


where _c_ = min _{_ 2 _πe_ [1] _[,]_ 2 _eII_ max [2] _DC_ [2] _[π]_ _[}]_ [ where] _[ e]_ [ is the Euler number.]

Note that, the deriving input current to the VCSEL is _I_ _DC_ =
_I_ max 1


_̸_



_̸_


_̸_


where _c_ = min _{_ [1]


_̸_



_̸_


_̸_


_I_ max 1

2 [. Hence,] _[ c]_ [ =] 2 _πe_ [. Subsequently, user] _[ k]_ [ decodes its private]
message treating the private messages intended to other users
belonging to group _g_ as noise. That is, the SINR of the private
message upper bounded according to [27] is given by


_̸_



_̸_


_̸_


(16)
Note that, _R_ _c_ [[] _[g]_ []] [(] _[P]_ [ [] _c_ _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] ) and _R_ _p_ [[] _[k,g]_ []] ( _P_ _p_ [[] _[k,g]_ []] ) can be easily
derived from equations (14) and (15), respectively. Note that,
each group is composed of a unique set of users, and therefore,
the overall data rate of the network can be maximized by
ensuring higher sum rate within each group. In this context,
we formulate an optimization problem that maximizes the
minimum sum rate of the _K_ _g_ users belonging to each group
through controlling power allocation among the common and
private messages as follows:


_̸_



_̸_


_̸_


2

[ _k,g_ ]
_γ_ _p_ [[] _[k,g]_ []] = _cρ_ [2] _ζ_ [2] ~~[�]~~ _cρ_ _[K]_ _k_ _[′]_ [2] _[g]_ = _̸_ _ζ_ _k_ [2] _[P]_ _P_ [ [] _pp_ [[] _[k][k,g]_ _[′]_ _[,g]_ []][]] ��� ~~�~~ �� **ww** _pp_ [ _k_ _′_ _,g_ ��� ] ~~�~~ �� 2 + _σ_ _z_ [2] _._ (13)



_̸_


_̸_


_̸_

s.t. _R_ sum [[] _[g]_ []] [(] _[P]_ [ [] _c_ _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] ) _≥_ _R_ _min_ [[] _[g]_ []] _[,]_

_P_ _c_ [[] _[g]_ []] + � _P_ _p_ [[] _[k,g]_ []] _≤_ _P_ _max_ [[] _[g]_ []] _[,]_ _∀g ∈G,_

_k∈K_ _g_

_P_ _p_ [[] _[k,g]_ []] _≤_ _P_ _p_ _[T]_ _[,]_ _∀k ∈K_ _g_ _,_

_P_ _p_ [[] _[k,g]_ []] _≥_ 0 _,_ � _P_ _max_ [[] _[g]_ []] _[≤]_ _[P]_ _[T]_ _[,]_ _k ∈K_ _g_ _, g ∈G,_

_g∈G_

(17)



_̸_


_̸_


max

_p_


_̸_



_̸_


_̸_


� min _g∈G_ _[R]_ sum [[] _[g]_ []] [(] _[P]_ [ [] _c_ _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] )�


_̸_



_̸_


_̸_


_̸_


Considering the full procedure of the BIA-RS scheme in
managing interference among multiple groups in the network,
the sum rate of the common messages is given by



_̸_


_̸_


_̸_


_G_

_−_ 1 [��]

_R_ _c_ = � _b_ _ab_ _×_ E �log det � **I** + _γ_ _c_ [[] _[k,g]_ []] **H** [[] **[k]** _[,]_ **[g]** []] **H** [[] **[k]** _[,]_ **[g]** []] **[H]** **R** **˜z** _,_

_g_ =1

(14)


where _R_ sum [[] _[g]_ []] [(] _[P]_ [ [] _c_ _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] ) = _R_ _c_ [[] _[g]_ []] [(] _[P]_ [ [] _c_ _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] ) +
�

� _Kk_ =1 _g_ _[R]_ _p_ [[] _[k,g]_ []] ( _P_ _p_ [[] _[k,g]_ []] ) . The optimization problem in (17)
�

is defined as max-min fractional program under several
constraints with a particular structure. It is classified as
concave-convex fractional program that has high complexity

[28]. The first constraint guarantees that the sum rate of
the users belonging to a given group _g_ is higher than the
minimum data rate _R_ _min_ [[] _[g]_ []] [required to ensure high quality]
of service. The second constraint controls the total power
allocated to the common and private messages intended to
_K_ _g_ users, which must be less than or equal to the maximum
power dedicated to each group _P_ _max_ [[] _[g]_ []] [to easy measure the]
interference caused by the transmission to the other groups
in the network [29]. The third constraint limits the power
allocated to the private message intended to a certain user,
_k ∈K_ _g_, where _P_ _p_ _[T]_ [is the maximum power devoted to send]
each of the _K_ _g_ private messages in order to guarantee enough
power for the common message needed to manage intra-group
interference [17]. The last constraint defines the feasible
region of the optimization problem, as well as ensures that
the total power consumed by _G_ groups is less than or equal
to the maximum power consumption _P_ _T_ = [�] _[L]_ _l_ =1 _[P]_ _[l]_ [ allowed]
in the network, which is calculated according to our system
model that guarantees eye safety.


_B. Sub-optimal solution_


The optimization problem in (17) can be solved using a
parametric approach [28], where it can be transformed into a
convex optimization problem at a given parameter value. Thus,
the new objective function can be written as


_̸_



8


pliers [31], [32]. Given that, The Lagrangian function of (19)
considering other groups in the network can be written as


_̸_



� _F_ _g_ _,_

_g∈G_


_̸_



� _λ_ _g_

_g∈G_


_̸_






_̸_



+
�
 _g∈G_


_̸_



_F_ = min
_g∈G_


_̸_



� _R_ sum [[] _[g]_ []] [(] _[P]_ [ [] _c_ _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] ) _−_ Υ� 


_̸_



1 _−_
�
 _g∈G_


_̸_



� _R_ sum [[] _[g]_ []] [(] _[P]_ [ [] _c_ _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] ) _−_ Υ� [�] _,_ (18)


_̸_



_f_ (Υ) = max
_p_


_̸_



min
� _g∈G_


_̸_



where Υ = _P_ _T_ [[] _[g]_ []] _[δ]_ [, considering] _[ P]_ [ [] _T_ _[g]_ []] = _P_ _c_ [[] _[g]_ []] + [�] _k∈K_ _g_ _[P]_ [ [] _p_ _[k,g]_ []]
as the total power consumed by group _g_ . Moreover, _δ_ =
min _R_ sum [[] _[g]_ []] [(] _[P]_ [ [] _c_ _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] ) _/P_ _T_ [[] _[g]_ []] is a non-negative parameter
� _g∈G_ � ��

where at its optimal value, the power is allocated among
the common and private messages intended to _K_ _g_ users
maximizing the minimum sum rate of group _g_ . According
to [30], equation (18) can be optimally determined under the
constraints in equation (17) through finding a root of _f_ (Υ) = 0
using Dinkelbach-type algorithm. From equations (17) and _̸_
(18), the optimization problem can be reformulated as



_̸_


� _R_ sum [[] _[g]_ []] [(] _[P]_ [ [] _c_ _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] ) _−_ Υ� [�]



_̸_


max

_p_



_̸_


min
� _g∈G_



_̸_


s.t. min
_g∈G_



_̸_


� _R_ sum [[] _[g]_ []] [(] _[P]_ [ [] _c_ _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] ) _−_ Υ�

_≤_ _R_ sum [[] _[g]_ []] [(] _[P]_ [ [] _c_ _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] ) _−_ Υ _,_



_̸_


(19)



(20)
where


_F_ _g_ = �( _λ_ _g_ + _ξ_ _g_ ) _R_ sum [[] _[g]_ []] [(] _[P]_ [ [] _c_ _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] )

_−_ ( _δλ_ _g_ + _ν_ _g_ )( _P_ _c_ [[] _[g]_ []] + � _P_ _p_ [[] _[k,g]_ []] )

_k∈K_ _g_

+ _β_ _g_ [[] _[k]_ []] [(] _[P]_ _[ T]_ _p_ _[−]_ _[P]_ [ [] _p_ _[k,g]_ []] ) _−_ _ξ_ _g_ _R_ _min_ [[] _[g]_ []] [+] _[ ν]_ _[g]_ _[P]_ [ [] _max_ _[g]_ []] � _,_ (21)


and _λ_ _g_, _ξ_ _g_, _ν_ _g_ and _β_ _g_ [[] _[k]_ []] are Lagrangian multipliers corresponding to the constraints in equation (19), respectively. Therefore,
the optimal values of the power allocated to the private
messages in the network can be equivalently found through
maximizing _F_ in equation (20). However, power allocationbased data rate-maximization in RS transmission is a complex
task due to the fact that the powers of the common and private
messages are coupled (see equations (12) and (13)). In this
context, we consider sending the private messages to the _K_ _g_
users at the highest permissible power _P_ _p_ _[T]_ [, and therefore, the]
interference term in the common data rate can be managed as
constant, decoupling _P_ _c_ [[] _[g]_ []] and _P_ [[] _[k,g]_ []] . Therefore, according to
the Karush-Kuhn-Tucker (KKT) conditions [33], the partial
derivatives _∂F_ _g_ and _∂F_ _g_ are defined as monotonically
_∂P_ _p_ [[] _[k,g]_ []] _∂P_ _c_ [[] _[g]_ []]

decreasing functions with respect to the power _P_ _p_ [[] _[k,g]_ []] allocated
to user _k_ belonging to group _g_ and to the power _P_ _c_ [[] _[g]_ []] allocated
to the common message received by all the _K_ _g_ users, respec_∂F_ _g_
tively. That is, if the partial derivatives _∂P_ _p_ [[] _[k,g]_ []] _|_ _P_ [ _pk,g_ ] =0 _[≤]_ [0][ and]

_∂P∂F_ _c_ [[] _g_ _[g]_ []] _[|]_ _[P]_ [ [] _c_ _[g]_ []] =0 _[≤]_ [0][, the optimum powers] _[ P]_ _[ ∗]_ _p_ [[] _[k,g]_ _∂F_ []] _g_ and _P_ _c_ _[∗]_ [[] _[g]_ []] equal

zero. Moreover, if the partial derivatives _∂P_ _p_ [[] _[k,g]_ []] _|_ _P_ [ _pk,g_ ] =1 _[≥]_ [0]

equal one. Otherwise, the optimum powers allocated to theand _∂P∂F_ _c_ [[] _g_ _[g]_ []] _[|]_ _[P]_ [ [] _c_ _[g]_ []] =1 _[≥]_ [0][, the optimum powers] _[ P]_ _p_ _[ ∗]_ [[] _[k,g]_ []] and _P_ _c_ _[∗]_ [[] _[g]_ []]
common and private messages can be found as follows


_1) Optimality at β_ _g_ [[] _[k]_ []] _and ν_ _g_ _values :_ At given values for
Υ, _λ_ _g_ and _ξ_ _g_ _, ∀g ∈G_, _P_ _p_ _[∗]_ [[] _[k,g]_ []] can be calculated for each
user, _k ∈K_ _g_, belonging to group _g_ assuming the other users,
_k_ _[′]_ = _̸_ _k, k_ _[′]_ _∈_ _K_ _g_ _,_ served at _P_ _p_ _[T]_ [as follows]


_∂P∂F_ _p_ [[] _[k,g]_ _g_ []] = ( _λ_ _g_ + _ξ_ _g_ ) _[∂R]_ _p_ [[] _∂P_ _[k,g]_ []] _p_ [[] ( _[k,g]_ _P_ _p_ [[][]] _[k,g]_ []] ) _−_ ( _δλ_ _g_ + _ν_ _g_ + _β_ _g_ [[] _[k]_ []] [) = 0] _[.]_

(22)


While _P_ _c_ _[∗]_ [[] _[g]_ []] can be calculated for each group, _g ∈G_, as
follows

_∂P∂F_ _c_ [[] _g_ _[g]_ []] = ( _λ_ _g_ + _ξ_ _g_ ) _[∂R]_ _c_ [[] _[k,g]_ []] ( _∂PP_ _c_ [[] _c_ _[g]_ [[] _[g]_ []][]] _[,][ P]_ _p_ [ [] _[k,g]_ []] ) _−_ ( _δλ_ _g_ + _ν_ _g_ ) = 0 _._

(23)



_̸_


(1-4) Constraints in (17) _._


Interestingly, the optimal solution of the optimization problem
in (19) can be equivalently found using a distributed algorithm
via Lagrangian decomposition, i.e., using Lagrangian multi

9


_̸_



Therefore, equation (21) can be modified taking into consideration the optimum values of the private and common messages
from (22) and (23). At this point, the gradient projection
method can be applied to solve the dual problem, then,
updating the Lagrangian multipliers _β_ _g_ [[] _[k]_ []] and _ν_ _g_ as follows


+
_β_ _g_ [[] _[k]_ []] [(] _[κ]_ [) =] � _β_ _g_ [[] _[k]_ []] [(] _[κ][ −]_ [1)] _[ −]_ _[ϵ]_ [1] [(] _[κ][ −]_ [1)] � _P_ _p_ _[T]_ _[−]_ _[P]_ [ [] _p_ _[k,g]_ []] ( _κ −_ 1)�� _,_
(24)


_ν_ _g_ ( _κ_ ) = _ν_ _g_ ( _κ −_ 1) _−_ _ϵ_ 2 ( _κ −_ 1) _P_ _max_ [[] _[g]_ []]
� �

_−_ � _P_ _c_ [[] _[g]_ []] + � _P_ _p_ [[] _[k,g]_ []] ( _κ −_ 1)�� [�] [+] _,_ (25)

_k∈K_ _g_


where _κ_ denotes the iteration of the gradient algorithm, and

[ _._ ] [+] is a projection on the positive orthant to take into account
the fact that we have _β_ _g_ [[] _[k]_ []] _[, ν]_ _g_ _[≥]_ [0][. Moreover,] _[ ϵ]_ 1 [and] _[ ϵ]_ 2
are sufficient small step sizes at a given iteration ( _κ −_ 1)
that are taken in the direction of the negative gradient for
the multipliers _β_ _g_ [[] _[k]_ []] [,] _[ ν]_ _g_ [, respectively. According to equation]
(25), the Lagrangian multiplier _β_ _g_ [[] _[k]_ []] works as a message to
ensure that the power allocated to the private message of
user _k_ satisfies the maximum power allowed for each private
message. While in equation (25), _ν_ _g_ works to ensure that the
overall power allocated to the common and private messages
intended to _K_ _g_ users satisfies the maximum power constraint
of group _g_ . Note that at each iteration, the multipliers _β_ _g_ [[] _[k]_ []] and
_ν_ _g_ are updated until the optimal values _P_ _c_ _[∗]_ [[] _[g]_ []] and _P_ _p_ _[∗]_ [[] _[k,g]_ []] are
found.


_̸_



(29)
Therefore, for a given value of _ξ_ _g_ _≥_ 0, if Γ _[∗]_ _>_
_R_ sum [[] _[g]_ []] [(] _[P]_ _c_ [ [] _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] ) _−_ Υ, _R_ sum [[] _[g]_ []] [(] _[P]_ _c_ [ [] _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] ) _−_ Υ cannot be less
� �


_̸_



_∂P∂F_ _c_ [[] _g_ _[g]_ []] = ( _λ_ _g_ + _ξ_ [�] _g_ ) _[∂R]_ _c_ [[] _[k,g]_ []] ( _∂PP_ _c_ [[] _c_ _[g]_ [[] _[g]_ []][]] _[,][ P]_ _p_ [ [] _[k,g]_ []] ) _−_ ( _δλ_ _g_ + _ν_ � _g_ _[∗]_ [) = 0] _[.]_


_̸_



(27)


Similar to equations (24) and (25), the gradient projection
method can be applied to obtain an updated value for the
Lagrangian multiplier _λ_ _g_ as follows


_λ_ _g_ ( _κ_ ) = _λ_ _g_ ( _κ−_ 1) _−ϵ_ 3 ( _κ−_ 1) _R_ sum [[] _[g]_ []] [(] _[P]_ [ [] _c_ _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] )( _κ−_ 1) _−_ Υ
� �


_̸_



_−_ min
_g∈G_


_̸_



� _R_ sum [[] _[g]_ []] [(] _[P]_ [ [] _c_ _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] ) _−_ Υ� [��] [+] _,_ (28)


_̸_



where _ϵ_ 3 ( _κ −_ 1) is a sufficiently small step size at a given
iteration ( _κ −_ 1). Note that, the optimal value _λ_ _[∗]_ _g_ [determines]
the optimal power values allocated to the common and privates messages intended to each _K_ _g_ users for a given value
_ξ_ _g_ _≥_ 0. To find the optimal value _λ_ _[∗]_ _g_ [, according to the first]

constraint in (19), _R_ sum [[] _[g]_ []] [(] _[P]_ _c_ [ [] _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] ) _−_ Υ _≥_ Γ _[∗]_, where
� �


_̸_



Γ _[∗]_ = min

_g_


_̸_



_R_ sum [[] _[g]_ []] [(] _[P]_ _c_ [ [] _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] ) _−_ Υ . Let _G_ [�] give the total
� �


_̸_



number of the groups with _R_ sum [[] _[g]_ []] [(] _[P]_ _c_ [ [] _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] ) _−_ Υ _>_ Γ _[∗]_,
� �
and then, using the KKT conditions, the optimal value _λ_ _[∗]_ _g_ [= 0]
given that


_̸_



_λ_ _[∗]_
_g_


_̸_



�� _R_ sum _[∗]_ [[] _[g]_ []] [(] _[P]_ [ [] _c_ _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] ) _−δ_ � _P_ _c_ [[] _[g]_ []] [+] _k_ � _∈K_ _g_ _P_ _p_ _[∗]_ [[] _[k,g]_ []] �� _−_ Γ _[∗]_ � = 0 _._


_̸_



than min

_g_

_̸_



_R_ sum [[] _[g]_ []] [(] _[P]_ _c_ [ [] _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] ) _−_ Υ . As a consequence, the op� �

_̸_



_2) Optimality at λ_ _g_ _and ξ_ _g_ _values :_ Interestingly, the _̸_
multipliers _λ_ _g_ and _ξ_ _g_ must also be updated to guarantee high
quality of service for the _K_ _g_ users of each group _g_, where
at their optimal values, the power allocated to the private and
common messages determined from equation (22) and (23),
respectively, at the optimal values of _β_ _g_ _[∗]_ [[] _[k]_ []] and _ν_ _g_ _[∗]_ [must be]
modified to satisfy the first and second constraints in equation
(19). First, at a given value of _ξ_ _g_, the optimal value of _λ_ _g_
can be determined by applying the KKT conditions. That is,
_∂F_ [[] _[g]_ []] _[g]_ []] _[k,g]_ []]



timal value for any group _g_ _[′]_, _g_ _[′]_ = _̸_ _g_ not within the group set _G_ [�]
is obtained when _λ_ _[∗]_ _g_ _[>]_ [ 0][ and][ Γ] _[∗]_ [=] � _R_ sum [[] _[g]_ []] [(] _[P]_ _c_ [ [] _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] ) _−_ Υ�.

Otherwise, _R_ sum [[] _[g]_ []] [(] _[P]_ _c_ [ [] _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] ) _−_ Υ _>_ Γ _[∗]_ for any group with
� �
_λ_ _[∗]_ _g_ [= 0][.]

The optimal value of _ξ_ _g_ _[∗]_ [must also be determined according]
to



_̸_


+

_,_ (30)
��



_̸_


_ξ_ _g_ ( _κ_ ) = _ξ_ _g_ ( _κ −_ 1) _−_ _ϵ_ 4 ( _κ −_ 1)
�

_R_ sum [[] _[g]_ []] [(] _[P]_ [ [] _c_ _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] )( _κ −_ 1) _−_ _R_ _min_ [[] _[g]_ []]
�



_̸_


_∂_ Γ [= 0][, where][ Γ = min]
_g∈G_



_̸_


_R_ sum [[] _[g]_ []] [(] _[P]_ _c_ [ [] _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] ) _−_ Υ . From
� �



_̸_


equation (20), [�] _g∈G_ _[λ]_ _[g]_ [ = 1][. Therefore, the optimum power]

value _P_ _p_ _[∗]_ [[] _[k,g]_ []] allocated to the private message intended to each
user _k ∈K_ _g_ belonging to group _g_ can be modified according

to



_̸_


_∂P∂F_ _p_ [[] _[k,g]_ _g_ []] = ( _λ_ _g_ + _ξ_ [�] _g_ ) _[∂R]_ _p_ [[] _∂P_ _[k,g]_ []] _p_ [[] ( _[k,g]_ _P_ _p_ [[][]] _[k,g]_ []] ) _−_ ( _δλ_ _g_ + _ν_ � _g_ _[∗]_ [+] _[β]_ [�] _g_ _[∗]_ [[] _[k]_ []] ) = 0 _,_

(26)



_̸_


where _ϵ_ 4 is a sufficiently small step size. It is worth pointing
out that the overall algorithm iterates over the power allocated
to the common and private messages intended to each _K_ _g_
users until the optimal values _P_ _c_ _[∗]_ [[] _[g]_ []] and _P_ _p_ _[∗]_ [[] _[k,g]_ []] are determined,
which can significantly maximize the sum rate of the _K_ _g_ users
belonging to each group with respect to power consumption.
Finally, the computational complexity of the overall algorithm
can be determined according to the complexity of the dual
problem. Therefore, considering the implementation of the
gradient method, the computational complexity is given by
_O_ ( _T_ [�] _[G]_ _g_ =1 _[K]_ _[g]_ [)][, where] _[ T]_ [ is the total number of the iterations.]



_̸_


where _ξ_ [�] _g_ = _ξ_ _g_ � _g∈G_ _[λ]_ _[g]_ [,][ �] _[ν]_ _[g]_ [ =] _[ ν]_ _[g]_ � _g∈G_ _[λ]_ _[g]_ [ and][ �] _[β]_ _g_ [[] _[k]_ []] =

_β_ _g_ [[] _[k]_ []] � _[λ]_ _[g]_ [. Moreover, the optimum power value] _[ P]_ _c_ _[ ∗]_ [[] _[g]_ []]



_̸_


where _ξ_ [�] _g_ = _ξ_ _g_ �



_̸_


_g∈G_ _[λ]_ _[g]_ [,][ �] _[ν]_ _[g]_ [ =] _[ ν]_ _[g]_ �



_̸_


_β_ _g_ [[] _[k]_ []] � _g∈G_ _[λ]_ _[g]_ [. Moreover, the optimum power value] _[ P]_ _c_ _[ ∗]_ [[] _[g]_ []]

allocated to the common message intended to the _K_ _g_ users
belonging to group _g_ can be modified according to


10



TABLE I

S IMULATION P ARAMETERS

|Parameter|Value|
|---|---|
|Transmitter Bandwidth|1.5 GHz|
|Spectral response range|950-1700 nm|
|Laser wavelength|1550 nm|
|Laser beam waist|8_µ_m|
|Physical area of the photodiode|15 mm~~2~~|
|Receiver FOV|60 deg|
|Detector responsivity|0.9 A/W|
|Gain of optical flter|1.0|
|Laser noise|_−_155_ dB/H_z|



It is worth mentioning that the traditional BIA, RS or NOMA
scheme employs fixed power allocation under the methodology
of MUI management for each scheme. Moreover, Baselines 1
and 2 are schemes proposed in the next section, where Baseline 1 employs uniform power allocation among _G_ groups,
and Baseline 2 employs the rate-maximization-based power
allocation formulated in this section with a computational
complexity given by _O_ ( _T_ [�] _[L]_ _l_ =1 [(] _[K]_ _[l]_ [ +] _[ K]_ _[eg]_ [))][, where] _[ K]_ _[l]_ [ are]
users assigned to each optical AP, and _K_ _eg_ are users located
at the edges of the cells.


V. PERFORMANCE EVALUATION



40


35


30


25


20




|Col1|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|||||||
|||||||
|||||||
|||||||
|||BIA-RS<br>BIA-RS|, optimal solution<br>, sub-optimal sol|ution, all constrai|nts in (24)|
|||BIA-RS<br>Baselin|, sub-optimal sol<br>e 1|ution, constraints|3 and 4 in (24)|
|||||||
|||||||
|||||||
|||||||



In an indoor environment with 8m _×_ 8m _×_ 3m dimensions,
_L_ = 4 _×_ 4 optical APs are deployed on the ceiling where each
optical AP is an array of _L_ _v_ _×L_ _v_ VCSELs. The transmit power
of the VCSEL is set to 60mW [5], which is determined according to the so-called divergence angle Θ _D_ = Θ _F_ _/_ �2 ln(2),

where Θ _F_ = _πWλ_ 0 [is defined as the angle for full width at half]
maximum intensity points. On a communication floor located
at 2m distance from the ceiling, _K_ = 20 users are distributed
randomly, where each user is equipped with an optical detector
consisting of _M_ photodiodes, which has the ability to provide
a set of linearly independent channel responses and guarantee
connectivity to almost all the optical APs in the room [22],

[23]. All other simulation parameters are listed in **Table 1** .
Interestingly, two baseline RS schemes are designed taking
into account the most common strategies investigated in the
literature to test the effectiveness of the proposed BIA-RS
scheme and the formulated power allocation problem. The
baseline schemes work as follows



15


10


5


0

0 10 20 30 40 50 60

Iterations


Fig. 3. The sum rate of the proposed BIA-RS scheme after power allocation
under different constraints. SNR= 30 dB and _K_ = 20.


_•_ **Baseline 2:** The CU has information on the distribution

of the users. Therefore, it can assign each user located at
the center of a cell to the respective optical AP [24],
while the users located at the edges of the cells are
cooperatively served by all the optical APs considering
the implementation of CoMP, detailed mathematical expressions are presented in [19]. Note that, Baseline 2
cancels ICI at the edge users, while the users assigned
to their corresponding optical APs might experience ICI
from the adjacent optical APs. Moreover, MUI within the
coverage area of each optical AP is managed using RS.
For power allocation, the optimization problem formulated in Section IV can be easily rewritten in the context
of maximizing the minimum sum rate within the coverage
of each optical AP in order to conduct a fair comparison
with the proposed BIA-RS scheme.




_•_ **Baseline 1:** The same strategy of the proposed BIARS transmission is applied. However, a uniform power
allocation approach is implemented among the messages
intended to all the groups to avoid complexity [23], [26].
The power allocated to a certain group is determined by
_P_ _max_ [[] _[g]_ []] [=] _[P]_ _[T]_ [, where] _[ P]_ _max_ [ [] _[g]_ []] [=] _[ P]_ [ [] _c_ _[g]_ []] + [�] _[P]_ [ [] _[k,g]_ []] . More



_[P]_ _G_ _[T]_ [, where] _[ P]_ _max_ [ [] _[g]_ []] [=] _[ P]_ [ [] _c_ _[g]_ []] + [�]



_k∈K_ _g_ _[P]_ _p_ [ [] _[k,g]_ []] . More


In Fig. 3, the performance of the proposed BIA-RS scheme
is shown against a set of iterations after performing the
optimization problem of power allocation. It can be seen
that the sum rate of the proposed scheme can be enhanced
considerably after maximizing the minimum sum rate of the
users belonging to each group where the power budget is
utilized efficiently compared to simply dividing the power
among the common and private messages intended to the
users regardless of their requirements as in Baseline 1. The
figure further shows that the reformulation of the optimization
problem using four Lagrangian multipliers provides solutions
close to the optimal at low complexity. Specifically, the
optimization problem is solved using the multipliers _β_ _g_ [[] _[k]_ []] and
_ν_ _g_ in the red curve, and therefore, it can be seen that the sum
rate is around 31 [bits/s/Hz] compared to slightly above 35

[bits/s/Hz] achieved from solving the main power allocation
problem. This is because of allocating the power to maximize the sum rate of each group without guaranteeing high
quality of service for the users, i.e., without the constraints
min _R_ sum [[] _[g]_ []] [(] _[P]_ [ [] _c_ _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] ) _−_ Υ _≤_ _R_ sum [[] _[g]_ []] [(] _[P]_ _c_ [ [] _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] ) _−_ Υ and
_g∈G_ � �

_R_ sum [[] _[g]_ []] [(] _[P]_ _c_ [ [] _[g]_ []] _[, P]_ _p_ [ [] _[k,g]_ []] ) _≥_ _R_ _min_ [[] _[g]_ []] [. On the other hand, when the]
overall algorithm iterates over the four multipliers _β_ _g_ [[] _[k]_ []] [,] _[ ν]_ _g_ [,] _[ λ]_ _g_
and _ξ_ _g_ in the green curve, a significant solution is provided
close to the optimal one. This solution is considered for the
rest of the results due to its practicality in terms of complexity.



over, the power allocated to the common message _P_ _c_ [[] _[g]_ []] is
determined according to [17], while the power allocated
to each private message is _P_ _p_ [[] _[k,g]_ []] = ( _P_ _max_ [[] _[g]_ []] _K_ _[−]_ _g_ _[P]_ [ [] _c_ _[g]_ []] ) . It is
worth mentioning that Baseline 1 ignores the constraint
that ensures high quality of service, resulting in inefficient
use of the power budget.


11





40


35


30





40


35


30



25


20


15


10


5


0

|Col1|Col2|Col3|Col4|Col5|Col6|n|Col8|
|---|---|---|---|---|---|---|---|
||||BIA-R<br>BIA-R<br>Baseli<br>Baseli|S, optimal pow<br>S, sub-optimal<br>ne 1<br>ne 2|er allocation<br>power allocatio|n|n|
||||RS<br>NOMA<br>BIA|||||
|||||||||
|||||||||
|||||||||
|||||||||
|||||||||


-5 0 5 10 15 20 25 30

SNR [dB]


Fig. 4. The sum rate of the proposed BIA-RS scheme versus SNR compared
with benchmark schemes. _K_ = 20.


The sum rate of the proposed BIA-RS scheme is shown
in Fig. 4 against a range of SNR values to demonstrate its
superiority compared to benchmarking schemes that work with
different interference management strategies. It is shown that
the proposed BIA-RS scheme (sub-optimal solution) provides
sum rates close to the optimal solution for _T_ beyond 30
(see Fig. 3), and higher than other transmission schemes at
different SNR values. Compared to Baselines 1 and 2, the
proposed BIA-RS scheme coordinates the transmission among
all the optical APs determining the outer precoding matrices
of the groups, and it allocates the power budget to ensure high
quality of service at low power consumption. The application
of Baseline 1 allocates fixed power to each message without
considering rate-maximization, while in Baseline 2, users assigned to optical APs based on their locations experience high
ICI from the neighboring optical APs. Among RS, NOMA
and BIA, RS implemented within the coverage area of each
optical AP provides high sum rates as the SNR increases due
to allocate a fraction of the power to the common message

[17] that gives the users the opportunity to cancel MUI,
however, the performance of traditional RS is subject to ICI
and significant noise enhancement. In BIA [23], all the optical
APs cooperatively serve the users, i.e., the number of optical
APs and users determines the length of the transmission block,
and each user must subtract the information transmitted to

_K −_ 1 users. Therefore, the sum rate of the users using BIA
slightly increases with the increase of SNR. Moreover, the low
performance of NOMA proposed in [8] within the coverage
area of each optical AP is due to the comparable channel gains
of the users, i.e., high residual noise resulting from SIC, and
the high interference received from the adjacent APs. From
now on, we focus our attention on RS-based transmission to
understand the proposed schemes.
In Fig. 5, the performance of the proposed BIA-RS scheme
is depicted against different numbers of users compared to the
counterpart schemes. It can been seen that the sum rate of
the network increases with the number of users regardless of
the transmission scheme implemented for interference management since it represents the aggregate data rate determined
from the sum of the user data rates. The proposed BIA-RS
scheme is more suitable for the OWC network as the number

of users increases, providing higher sum rates in all the sce


25


20


15


10


5


0

5 10 20

Number of users


Fig. 5. The sum rate of the proposed BIA-RS scheme versus _K_ users
compared with benchmark schemes.


25



15


10


5


0

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|er allocation|
|---|---|---|---|---|---|---|---|
||||||BIA-RS, su<br>Baseline 1<br>Baseline 2<br>RS|b-optimal pow|er allocation|
|||||||||
|||||||||
|||||||||
|||||||||
|||||||||
|||||||||
|||||||||


0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9

Blockage probability


Fig. 6. Sum rates against blockage probability. _K_ = 20.


narios considered due to the fact that full coordination among
the optical APs is achieved, where the users receive useful
information from the neighboring optical APs. It is worth
mentioning that the overall power allocation algorithm further
enhances the performance of the proposed BIA-RS scheme
compared to the fixed power allocation method implemented in
Baseline 1. Despite the implementation of the power allocation
algorithm in Baseline 2, each user receives low data rate
limited because of relatively high ICI received at the users
assigned to each optical APs considering the characteristics
of the transmitters used. The traditional RS proposed in [17]
shows low performance compared to the other schemes due
to the use of fixed power allocation among the messages sent
by each optical APs, as well as the high ICI generated among
the optical APs.

Fig.6 shows the sum rate of the network versus blockage
probability. The blockage of the LoS link in OWC can be
easily caused by any object in the room. It is shown that the
sum rate decreases considerably as the blockage probability
increases where each user receives low channel gain. However,
the proposed BIA-RS scheme is robust compared to the other
schemes considered due to the fact that each user receives

useful information from the whole set of the optical APs, and
that the power is allocated to maximize the minimum sum rate
of each group. Note that, if a certain user receives low channel
gain, more power might be allocated to meet the requirements
of the minimum sum rate. In our network, blocked users might



20




12



10 [0]





10 [11]





6


5



10 [-1]


10 [-2]


10 [-3]


10 [-4]

|Col1|Col2|Col3|Col4|Col5|Col6|IA-RS, su<br>aseline 1<br>aseline 2<br>S|b-optimal|power allo|cation|Col11|
|---|---|---|---|---|---|---|---|---|---|---|
||||||B<br>B<br>|B<br>B<br>|B<br>B<br>|B<br>B<br>|B<br>B<br>|B<br>B<br>|
||||||B|IA|||||
||||||||||||
||||||||||||


4 5 6 7 8 9 10 11 12 13 14

SNR [dB]


Fig. 7. BER for 2-PAM Modulation. _K_ = 20.


experience handover to a neighboring optical AP or to another
system in the room, i.e., WiFi, depending on the transmission
scheme implemented. However, it is beyond the scope of this

paper.

To evaluate the BER of the proposed BIA-RS scheme,
multi-level N-ary pulse amplitude modulation (N-PAM) is
considered where the mean of the transmitted signal is equal
to the current, which ensures the linear response of the optical
transmitter. In Fig. 7, BER is plotted against a range of SNR
values, (4-14) dB, considering different transmission schemes.
It can be seen that the proposed BIA-RS is superior compared
to Baselines 1 and 2, RS and BIA at different SNR values.
Interestingly, the implementation of BIA to coordinate the
transmission among the optical APs achieves a BER value
less than 10 _[−]_ [4] at 13 dB and 14 dB SNRs with and without

performing the power allocation algorithm, respectively. On
the other hand, Baseline 2, RS and BIA achieve BER values
less than 10 _[−]_ [3], less than 10 _[−]_ [2] and 10 _[−]_ [2], respectively, at 14
dB SNR. This is due to the fact that Baseline 2 does not

cancel ICI for all the users, and all the users in RS experience
high ICI from the neighboring cells, in addition to the fixed
power allocation approach among the common and private
messages. Moreover, BIA suffers noise enhancement due to
the high number of users.

To further test the performance of the proposed BIA-RS
scheme, the energy efficiency of the network, which is one
of the most important metrics in wireless communications, is
depicted in Fig. 8 against an extremely high number of users
_{_ 30 _,_ 35 _,_ 40 _}_ . It can be seen that the energy efficiency of the
network decreases as the number of users increases up to 40
users due to the fact that more power is consumed to support
such a high number of users. Interestingly, the proposed BIARS scheme is more energy efficient than the benchmarking
schemes for all the scenarios considered. It is expected as
the strategy of the proposed BIA-RS scheme is more suitable
for dense OWC networks, and the power allocation algorithm
distributes the power efficiently among the messages intended
to all the users resulting in high aggregate data rates as proven
in the previous results. Baseline 1 has higher energy efficiency
compared to Baseline 2, RS and BIA since it uses the same
methodology as the proposed BIA-RS scheme in coordinating
the transmission and managing the interference.



4


3


2


1


0

30 35 40

Number of users


Fig. 8. Energy efficiency of the proposed BIA-RS scheme versus _K_ users.


VI. C ONCLUSIONS


In this work, a novel RS-based transmission scheme is
proposed in an OWC network to serve multiple users simultaneously, maximizing the spectral efficiency of the network.
We first derive the BIA-RS scheme to achieve three essential
points: _i)_ full coordination among the optical APs, _ii)_ allocate
non-orthogonal resource to multiple groups of users with guarantee of inter-group interference management, _iii)_ enabling
parallel RS schemes to work simultaneously in the groups
to manage MUI. After that, a power allocation optimization
problem is formulated to maximize the minimum sum rate
within each group through finding the optimum power values
allocated to the groups and to the common and private
messages intended to the users belonging to each group.
The optimization problem is reformulated via Lagrangian
multipliers to obtain sub-optimal solutions at low complexity.
The results show that the proposed BIA-RS scheme achieves
high performance in terms of sum rate, BER and energy
efficiency compared to BIA, NOMA, RS and two baselines
schemes derived according to the majority of the RS work in
the literature.

For future directions, the application of BIA-RS in a very
dense OWC network might be considered at the cost of high
complexity to determine the precoding matrices of the groups
from the whole set of optical APs, and to manage the resources of the network. Therefore, AP-user combinations can
be determined to form multiple amorphous intelligent optical
cells with soft edges, i.e., no ICI. The strategy of BIA-RS
can be applied within each amorphous cell instead of blindly
forming large-scale single optical cell in the network. Such
scenarios lead to the formulation of optimization problems
with different contexts including load balancing, handover,

resource management, etc.


A PPENDIX


We denote the the maximum permissible exposure as
_E_ _e,_ max ( _t_ _e_ ), where _t_ _e_ is the exposure duration. In [5],
_E_ _e,_ max ( _t_ _e_ ) is determined for different wavelengths. At this
point, the level of exposure to a certain wavelength at the


most hazard position can be determined by



1
_E_ _e_ ( _d_ _h_ ) =
_π_ ( _[d]_ 2 _[c]_ [)] [2]



_d_ _c_ _/_ 2

_I_ ( _r, d_ _h_ )2 _πrdr_

� 0



_πW_ 2 _P_ [2] ( _tr_ _d_ _h_ ) [exp] � _−_ _W_ 2 [2] _r_ ( _d_ [2] _h_ )



2 _πrdr_
�



1
= _π_ ( _[d]_ 2 _[c]_ [)] [2]



� 0 _d_ _c_ _/_ 2



13


[15] S. Naser, P. C. Sofotasios, L. Bariah, W. Jaafar, S. Muhaidat, M. AlQutayri, and O. A. Dobre, “Rate-splitting multiple access: Unifying
NOMA and SDMA in MISO VLC channels,” _IEEE Open Journal of_
_Vehicular Technology_, vol. 1, pp. 393–413, 2020.

[16] K. Alazwary, A. A. Qidan, T. El-Gorashi, and J. M. H. Elmirghani, “Rate
splitting in vcsel-based optical wireless networks,” in _2021 6th Interna-_
_tional Conference on Smart and Sustainable Technologies (SpliTech)_,
2021, pp. 1–5.

[17] ——, “Optimizing rate splitting in laser-based optical wireless networks,” in _ICC workshop 2022 - IEEE International Conference on_
_Communications_, 2022, pp. 1–6.

[18] S. Tao, H. Yu, Q. Li, Y. Tang, and D. Zhang, “One-layer rate-splitting
multiple access with benefits over power-domain noma in indoor multicell visible light communication networks,” in _2020 IEEE International_
_Conference on Communications Workshops (ICC Workshops)_, 2020, pp.
1–7.

[19] C. Chen, D. Tsonev, and H. Haas, “Joint transmission in indoor
visible light communication downlink cellular networks,” in _2013 IEEE_
_Globecom Workshops (GC Wkshps)_, Dec 2013, pp. 1127–1132.

[20] F. Xing, S. He, V. C. M. Leung, and H. Yin, “Energy efficiency
optimization for rate-splitting multiple access-based indoor visible light
communication networks,” _IEEE Journal on Selected Areas in Commu-_
_nications_, vol. 40, no. 5, pp. 1706–1720, 2022.

[21] T. Gou, C. Wang, and S. A. Jafar, “Aiming perfectly in the darkblind interference alignment through staggered antenna switching,” _IEEE_
_Transactions on Signal Processing_, vol. 59, no. 6, pp. 2734–2744, June
2011.

[22] M. Morales-Cespedes, M. C. Paredes-Paredes, A. Garcia-Armada, and
L. Vandendorpe, “Aligning the light without channel state information
for visible light communications,” _IEEE Journal on Selected Areas in_
_Communications_, vol. 36, no. 1, pp. 91–105, Jan 2018.

[23] A. Adnan-Qidan, M. Morales-Cespedes, and A. Garcia-Armada, “Usercentric blind interference alignment design for visible light communications,” _IEEE Access_, vol. 7, pp. 21 220–21 234, 2019.

[24] ——, “Load balancing in hybrid VLC and RF networks based on blind
interference alignment,” _IEEE Access_, vol. 8, pp. 72 512–72 527, 2020.

[25] A. A. Qidan, M. Morales-Cespedes, A. Garcia-Armad, and J. M.
H.Elmirghani, “User-centric cell formation for blind interference alignment in optical wireless networks,” in _ICC 2021 - IEEE International_
_Conference on Communications_, 2021, pp. 1–7.

[26] M. Morales-Cespedes, O. A. Dobre, and A. Garcia-Armad, “Semiblind interference aligned noma for downlink mu-miso systems,” _IEEE_
_Transactions on Communications_, vol. 68, no. 3, pp. 1852–1865, 2020.

[27] A. Chaaban, Z. Rezki, and M.-S. Alouini, “On the capacity of the
intensity-modulation direct-detection optical broadcast channel,” _IEEE_
_Transactions on Wireless Communications_, vol. 15, no. 5, pp. 3114–
3130, 2016.

[28] J. Frenk and S. Schaible, “Fractional Programming,” Erasmus Research
Institute of Management (ERIM), Tech. Rep. ERS-2004-074-LIS, Sep.
2004.

[29] R. Zhang, H. Claussen, H. Haas, and L. Hanzo, “Energy efficient visible
light communications relying on amorphous cells,” _IEEE Journal on_
_Selected Areas in Communications_, vol. 34, no. 4, pp. 894–906, 2016.

[30] J. P. G. Crouzeix and J. A. Ferland, “Algorithms for generalized
fractional programming,” _Math. Programm_, vol. 52, no. 3, pp. 191–207,
1991.

[31] M. Ismail, A. T. Gamage, W. Zhuang, X. Shen, E. Serpedin, and
K. Qaraqe, “Uplink decentralized joint bandwidth and power allocation
for energy-efficient operation in a heterogeneous wireless medium,”
_IEEE Transactions on Communications_, vol. 63, no. 4, pp. 1483–1495,
2015.

[32] A. A. Qidan, M. Morales-Cespedes, A. Garcia-Armad, and J. M.
H.Elmirghani, “Resource allocation in user-centric optical wireless
cellular networks based on blind interference alignment,” _Journal of_
_Lightwave Technology_, vol. 39, no. 21, pp. 6695–6711, 2021.

[33] S. Boyd and L. Vandenberghe, “Convex optimization,” in _Cambridge_
_University Press_, 2004.



_P_ _tr_
= _π_ ( _[d]_ 2 _[c]_ [)] [2]



1 _−_ exp _−_ _d_ [2] _c_
� � 2 _W_ [2] ( _d_ _h_ )



_,_ (31)
��



where _d_ _h_ is the hazard distance and _d_ _c_ is the aperture diameter
of the cornea. Interestingly, if _E_ _e_ ( _d_ _h_ ) _≤_ _E_ _e,_ max ( _t_ _e_ ), it means
that the transmit power of the VCSEL is safe regardless of the
position of the user, otherwise, _E_ _e_ ( _d_ _h_ ) _≥_ _E_ _e,_ max ( _t_ _e_ ), causing
damage to the human eye. Therefore, the transmit power of the
VCSEL _P_ _tr_ must be less or equal to the maximum permissible
transmit power determined according to



_P_ max = _[π]_ _c_ _[E]_ _[e,]_ [max] [(] _[t]_ _[e]_ [)] 1 _−_ exp _d_ [2] _c_

4 _[d]_ [2] � � 2 _W_ [2] ( _d_ _h_ )



_−_ 1

_._ (32)
��



R EFERENCES


[1] T. Koonen, “Indoor optical wireless systems: Technology, trends, and
applications,” _Journal of Lightwave Technology_, vol. 36, no. 8, pp. 1459–
1467, 2018.

[2] H. Haas, J. Elmirghani, and W. Ian, “Optical wireless communication,”
_philosophical Transactions of the Royal Society A: Mathematical, Phys-_
_ical and Engineering Sciences_, vol. 378, no. 2169, 2020.

[3] P. H. Pathak, X. Feng, P. Hu, and P. Mohapatra, “Visible light communication, networking, and sensing: A survey, potential and challenges,”
_IEEE Communications Surveys Tutorials_, vol. 17, no. 4, pp. 2047–2077,
2015.

[4] A. Jovicic, J. Li, and T. Richardson, “Visible light communication:
opportunities, challenges and the path to market,” _IEEE Communications_
_Magazine_, vol. 51, no. 12, pp. 26–32, 2013.

[5] M. D. Soltani, E. Sarbazi, N. Bamiedakis, P. de Souza, H. Kazemi, J. MH
Elmirghani, I. H. White, R. V Penty, H. Haas, and M. Safar, “Safety
analysis for laser-based optical wireless communications: A tutoria,”
_arXiv:2102.08707_, 2021.

[6] A. Adnan-Qidan, M. Morales-Cespedes, A. Garcia-Armada, and J. M. H.
Elmirghani, “Resoures allocation in laser-based optical wireless networks,” in _GLOBECOM 2021 - IEEE Global Communications Con-_
_ference_, 2021, pp. 1–6.

[7] A. Qidan., T. El-Gorashi., and J. Elmirghani., “Towards terabit lifi networking,” in _Proceedings of the 10th International Conference on Pho-_
_tonics, Optics and Laser Technology - OWC-SP,_, INSTICC. SciTePress,
2022, pp. 203–212.

[8] R. C. Kizilirmak, C. R. Rowell, and M. Uysal, “Non-orthogonal multiple
access (noma) for indoor visible light communications,” in _2015 4th_
_International Workshop on Optical Wireless Communications (IWOW)_,
2015, pp. 98–101.

[9] L. Yin, W. O. Popoola, X. Wu, and H. Haas, “Performance evaluation of
non-orthogonal multiple access in visible light communication,” _IEEE_
_Transactions on Communications_, vol. 64, no. 12, pp. 5162–5175, 2016.

[10] B. Clerckx, H. Joudeh, C. Hao, M. Dai, and B. Rassouli, “Rate splitting
for mimo wireless networks: a promising phy-layer strategy for lte
evolution,” _IEEE Communications Magazine_, vol. 54, no. 5, pp. 98–
105, 2016.

[11] S. Yang, M. Kobayashi, D. Gesbert, and X. Yi, “Degrees of freedom
of time correlated miso broadcast channel with delayed csit,” _IEEE_
_Transactions on Information Theory_, vol. 59, no. 1, pp. 315–328, 2013.

[12] H. Joudeh and B. Clerckx, “Robust transmission in downlink multiuser
miso systems: A rate-splitting approach,” _IEEE Transactions on Signal_
_Processing_, vol. 64, no. 23, pp. 6227–6242, 2016.

[13] M. Dai, B. Clerckx, D. Gesbert, and G. Caire, “A rate splitting strategy
for massive mimo with imperfect csit,” _IEEE Transactions on Wireless_
_Communications_, vol. 15, no. 7, pp. 4611–4624, 2016.

[14] C. Hao and B. Clerckx, “Miso networks with imperfect csit: A topological rate-splitting approach,” _IEEE Transactions on Communications_,
vol. 65, no. 5, pp. 2164–2179, 2017.


