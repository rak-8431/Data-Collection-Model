Local readout enhancement for detuned signal-recycling interferometers


Henning Rehbein, [1] Helge M¨uller-Ebhardt, [1] Kentaro Somiya, [2] Chao
Li, [3] Roman Schnabel, [1] Karsten Danzmann, [1] and Yanbei Chen [2]

1 Max-Planck-Institut f¨ur Gravitationsphysik (Albert-Einstein-Institut),
Institut f¨ur Gravitationsphysik, Leibniz Universit¨at Hannover, Callinstr. 38, 30167 Hannover, Germany
2 Max-Planck-Institut f¨ur Gravitationsphysik (Albert-Einstein-Institut), Am M¨uhlenberg 1, 14476 Potsdam, Germany
3 California Institute of Technology, M/C 130-33, Pasadena, CA 91125, USA
(Dated: October 30, 2018)


High power detuned signal-recycling interferometers currently planned for second-generation interferometric gravitational-wave detectors (for example Advanced LIGO) are characterized by two
resonances in the detection band, an optical resonance and an optomechanical resonance which is
upshifted from the suspension pendulum frequency due to the so-called optical-spring effect. The
detector’s sensitivity is enhanced around these two resonances. However, at frequencies below the
optomechanical resonance frequency, the sensitivity of such interferometers is significantly lower than
non-optical-spring configurations with comparable circulating power; such a drawback can also compromise high-frequency sensitivity, when an optimization is performed on the overall sensitivity of
the interferometer to a class of sources. In this paper, we clarify the reason of such a low sensitivity,
and propose a way to fix this problem. Motivated by the optical-bar scheme of Braginsky, Gorodetsky
and Khalili, we propose to add a local readout scheme which measures the motion of the arm-cavity
front mirror, which at low frequencies moves together with the arm-cavity end mirror, under the
influence of gravitational waves. This scheme improves the low-frequency quantum-noise-limited
sensitivity of optical-spring interferometers significantly and can be considered as a incorporation
of the optical-bar scheme into currently planned second-generation interferometers. On the other
hand it can be regarded as an extension of the optical bar scheme. Taking compact-binary inspiral
signals as an example, we illustrate how this scheme can be used to improve the sensitivity of the
planned Advanced LIGO interferometer, in various scenarios, using a realistic classical-noise budget.
We also discuss how this scheme can be implemented in Advanced LIGO with relative ease.


PACS numbers: 04.80.Nn, 03.65.Ta, 42.50.Dv, 42.50.Lc, 95.55.Ym



I. INTRODUCTION


First-generation laser interferometric gravitationalwave (GW) detectors (LIGO [1], VIRGO [2], GEO [3] and
TAMA [4]) are reaching design sensitivities. These interferometers are usually Michelson interferometers with
Fabry-Perot cavities in the arms, with power-recycling
(PR) at the laser input port (with the exception of GEO,
which uses dual-recycling [5]), and operating close to the
dark-port condition.
In order to have a flexible sensitivity to specific astrophysical sources, and for other technical reasons such
as lowering power at the beam splitter (BS), secondgeneration interferometers, such as Advanced LIGO [6],
plan to use the so-called signal-recycling (SR) configuration, in which an additional mirror is placed at the dark
port of a Fabry-Perot Michelson interferometer, modifying the optical resonant structure of the interferometer. The adjustment of the location and reflectivity of
the signal-recycling mirror varies the optical resonance
frequency and bandwidth, respectively. Near the optical resonance, sensitivity to GWs is improved. When
the signal-recycling cavity, the cavity formed by the input test-mass mirrors and the signal-recycling mirror is
neither resonant nor anti-resonant with respect to the
carrier frequency, the optical configuration is called detuned signal-recycling. In these detuned configurations,
the optical resonance of the interferometer is away from



the carrier frequency, creating a peak sensitivity to GWs
away from DC.


FIG. 1: Schematic plot of a power- and signal-recycled Michelson interferometer with arm cavities and double-readout. The

added local readout sensing the ITM is realized by a secondary
laser which does not resonate in the arm cavities.


As demonstrated theoretically by Buonanno and
Chen [7, 8, 9] and experimentally by Somiya et al. [10]
and Miyakawa et al. [11], detuned signal-recycling also
makes the power inside the interferometer depend on the
motion of the mirrors, creating an optical spring, and can


shift the eigenfrequency of the test masses from the pen
∼
dulum frequency ( 1 Hz) up to the detection band. The
optical spring helps to improve the interferometer’s response to GWs around the optomechanical resonant frequency, even allowing the interferometer to surpass the
free-mass Standard Quantum Limit (SQL). However, the
quantum-noise-limited sensitivity of optical-spring interferometers at frequencies below the optomechanical resonant frequency is dramatically lower than the one of
non-optical-spring interferometers. Such a limitation in
sensitivity is caused by the optical spring, which rigidly
connects the front and the end mirror of the arm cavities at frequencies below the optomechanical resonance.
The general principle underlying this effect has already
been explained in the works of Braginsky, Gorodetsky
and Khalili, namely in their proposal of the optical bar
detection scheme [12]. In order to understand this more
conveniently, we need to use the local inertial frame of
the BS, in which the effect of GWs can be described completely as a tidal force field, which induces forces only on
the end test-mass mirrors (ETMs), but not on the input
test-mass mirrors (ITMs). We make the approximation
that the ITMs and the BS are co-located. In this frame,
the propagation of the light is unaffected by GWs. Remember that the optical spring connects the ITM and
the ETM. At frequencies substantially below the optomechanical resonance, the optical spring behaves like a rigid
optical bar, connecting the ITM and the ETM of each
arm rigidly. It is then easy to understand that the carrier light, which senses the change in arm-cavity length,
or the difference in ITM and ETM motion, cannot be
used to measure GW efficiently at these frequencies. On
the other hand, since the ITM and the ETM are rigidly
connected, they both move, in the local inertial frame of
the BS, by 1/2 the amount the ETM would have moved if
there were no optical spring present (assuming ITM and
ETM to have equal masses). To illustrate this situation,
assume that a low-frequency GW with amplitude h is
incident from right above our detector (with arm-length
L), then in the local inertial frame of the BS, the motion
of the ETM of a non-optical-spring interferometer would
be Lh, the motion of ITM and ETM of an optical-spring
interferometer below resonance will be both ∼ Lh/2. For
this reason, if one also measures the local motion of the
ITM using an additional local readout scheme, one can recover low-frequency sensitivity dramatically. Note that
as viewed by the local meter, the ITM has an effective
mass that is equal to the total mass of the ITM and the
ETM. If one applies a local readout scheme to the ETM,
the same sensitivity recovery is possible, since the ETM
also moves with respect to a free co-located mirror by

−
Lh/2. Braginsky, Gorodetsky and Khalili proposed an
optical-bar detection scheme, in which only the local motion of the ITM is measured [12]. In this sense, what we
are proposing can be considered as directly incorporating the optical-bar scheme into currently planned secondgeneration interferometers.


Local readout schemes have also been proposed for in


2


terferometers without optical spring, with a different motivation. In those interferometers, the motion of mirrors
with respect to their local inertial frames are caused by
radiation-pressure noise (if we only consider signal and
quantum noise sources); results of local readout schemes
can thus be used to cancel radiation-pressure noise and
improve low-frequency sensitivity [13, 14]. Furthermore,
such schemes are able to cancel parts of the classical
noise. Our treatment here can also be viewed as a generalization of these schemes because by setting detuning
in our treatment to zero will recover their results.

From an astrophysical point of view, the addition of
the local readout scheme, which broadens the detection
band, will allow the interferometer to search for multiple sources simultaneously, as well as to examine a wider
frequency range of the same source. As an example, we
will explore how the increase in detection bandwidth can
allow us to detect more efficiently the population of compact binary objects with a broad range of masses (and
hence signal frequency band).
In order to construct the local meter, we consider a
scheme where a second carrier is injected into the bright
port, which does not enter the arm cavities, but instead
senses the location of the ITMs, as shown in Fig. 1. An
alternative strategy would be attaching auxiliary interferometers at the ETMs. These two strategies are quite
equivalent in the ideal situation, but differ from each
other in terms of difficulty in implementation, in terms
of quantum noise and in terms of technical noise sources
such as laser noise as we will discuss in some more details.

This paper is organized as follows. In Sec. II, we study
the dynamics, sensing, and control of our double-readout
interferometer. In Sec. II A, we write down and solve
the joint Heisenberg equations of motion of test masses,
beam splitter, and optical fields; in Sec. II B, we evaluate
the optimal combined GW sensitivity of the two readout
channels; in Sec. II C, we prove that the use of control
schemes do not affect this sensitivity. In Sec. IV we show
the benefit, which the local readout scheme will provide
for the detection of intermediate-mass black-holes, using
a realistic Advanced LIGO noise budget. In Sec. IV we
consider practical issues for a possible implementation in
Advanced LIGO. In Sec. V we summarize our main con
clusions.


II. DYNAMICS, SENSING AND CONTROL


A. Equations of motion


Let us consider a configuration where the ITMs’ motion of a signal- and power-recycled Michelson interferometer with arm cavities is locally sensed by a small
interferometer which has the ITMs as its end mirrors
(cf. Fig. 1). This is realized by injecting a second carrier into the bright port, which does not resonate in the
arms (preferably anti-resonant). Because the frequency
(and the polarization) of the second carrier is (are) dif

ferent from that of the first, we effectively obtain two
interferometers in one scheme where parameters such as
detuning and mirror reflectivities for each interferometer
can be chosen independently; input vacuum fluctuations
associated with the two lasers are also independent.
Throughout this paper, we will assume the GW with
amplitude h as incident from right above the interferometer, with a polarization that maximizes the response of



3


our L-shaped Michelson interferometers. In the following we will list the Heisenberg equation of motions in frequency domain [7, 8, 9, 15, 16] for the differential mode
of motion (i.e., opposite in the two arms) of the input
mirrors ˆx ITM and the end mirrors ˆx ETM, respectively, as
well as for the BS motion normal to its reflective surface
xˆ BS and for the two measurement outputs ˆy [(][i][)]



ˆ ˆ
x ITM = −R xx (Ω) F [(1)] (Ω) + R F F [(1)] [(Ω) (ˆ][x] [ETM] [ −] [x][ˆ] [ITM] [)][ −] [F][ˆ] [ (2)] [(Ω)][ −] [R] F F [(2)] [(Ω) (ˆ][x] [ITM] [ +] √
�



2 ˆx BS ) + ξ [ˆ] ITM, (1)
�



xˆ ETM = R xx (Ω) Fˆ [(1)] (Ω) + R F F [(1)] [(Ω) (ˆ][x] [ETM] [ −] [x][ˆ] [ITM] [)] + L h + ξ [ˆ] ETM, (2)
� �

xˆ BS = R xx [BS] [(Ω)] Fˆ [(2)] (Ω) + R F F [(2)] [(Ω) (ˆ][x] [ITM] [ +] √2 ˆx BS ) + F [ˆ] BP [(1)] [(Ω) + ˆ][F] BP [ (2)] [(Ω)] + ξ [ˆ] BS, (3)
� �

yˆ [(1)] = Y [ˆ] 1 [(1)] (Ω) sin ζ [(1)] + Y [ˆ] 2 [(1)] (Ω) cos ζ [(1)] + �R Y [(1)] 1 F [(Ω) sin][ ζ] [(1)] [ +][ R] Y [(1)] 2 F [(Ω) cos][ ζ] [(1)] [�] (ˆx ETM − xˆ ITM ), (4)


ˆ
y [(2)] = Y [ˆ] 1 [(2)] (Ω) sin ζ [(2)] + Y [ˆ] 2 [(2)] (Ω) cos ζ [(2)] + �R Y [(2)] 1 F [(Ω) sin][ ζ] [(2)] [ +][ R] Y [(2)] 2 F [(Ω) cos][ ζ] [(2)] [�] (ˆx ITM + √2 ˆx BS ) . (5)



Note that ˆx ITM and ˆx ETM account for the differential
motion between two mirrors while ˆx BS describes the motion of a single mirror with an angle of 45 degree. This
explains the factor of √2 in front of the BS motion. The

out-going fields at the dark port belonging to the two
different carriers are each sensed by homodyne detection
such that the measurement outputs are a certain combination of amplitude and phase quadratures (described by
the phases ζ [(1)][,][(2)] ). Note that we have labeled all quantities with superscripts (1) and (2) for the large-scale interferometer and the local meter (the small interferometer,
formed by the BS and the ITMs), respectively. The operators F [ˆ] [(][i][)] and F [ˆ] BP [(][i][)] [describe the radiation pressure forces]
which would act on fixed mirrors caused by the incoming
vacuum fields at the dark port and the laser light fluctuations from the bright port, respectively. The operators
Yˆ j [(][i][)] account for the shot noise in case of fixed mirrors.
Each optical component is subject to classical noise generated by the corresponding operator ξ [ˆ] and has its own
mechanical susceptibility R xx . The susceptibilities R F F [(][i][)]
describe the optical springs [7] and R Y [(][i] i [)] F [the transfor-]
mation of the mirror motion into the two outputs. In
the following we will present all these quantities more
detailed while all appearing parameters are summarized
in Tab. I.


The free radiation pressure force and the free shot noise
in each of the two interferometers are given by [9]



Yˆ 2 [(][i][)] = [−][2][λ] [(][i] (Ω [)] [ǫ] [(][i] − [)] [ ˆ][a] λ [(] 1 [(][i][i][)][)] [+ ((] + iǫ [λ] [(][i][(][)][i] )(Ω+ [)] [)] [2] [ −] λ [(][ǫ] [(][(][i][i][)][)] [)] + i [2] [ −] ǫ [(] [Ω] [i][)] ) [2] [) ˆ][a] [(] 2 [i][)],

where θ [(][i][)] = [8] mL [P] [ (][i][)][(] [ω] [i][)] 0 [(] c [i][)] has units of frequency cube. Note
that P [(][i][)] refers to the circulating power in each arm, respectively. Here ˆa [(] 1 [i][)] and ˆa [(] 2 [i][)] are the amplitude and phase
quadrature operators of the incoming vacuum fields at
the dark port [15], associated with the first and second
carrier field, respectively. The susceptibilities are given
by [9]



where the (free) optical resonant frequency of the largescale interferometer at Ω= −λ [(1)] − iǫ [(1)] is determined
by

λ [(1)] = γ o 2ρ SR sin(2φ)
1 + ρ [2] SR [+ 2][ρ] [SR] [ cos(2][φ][)][,]

ǫ [(1)] = γ o 1 − ρ [2] SR
1 + ρ [2] SR [+ 2][ρ] [SR] [ cos(2][φ][)][ .]


As already mentioned, the second carrier does not resonate in the arm cavities and therefore the local meter



√2

R xx [BS] [=][ −] m BS Ω [2] [,]


2
R xx = − mΩ [2] [,]




[i][)] [m] λ [(][i][)]


4 − λ [(][i][)] + iǫ [(][i][)]



R F F [(][i][)] [=][ θ] [(][i][)] [m]



(Ω − λ [(][i][)] + iǫ [(][i][)] )(Ω+ λ [(][i][)] + iǫ [(][i][)] ) [,]



(Ω − λ [(][i][)] + iǫ [(][i][)] )(Ω+ λ [(][i][)] + iǫ [(][i][)] ) [,]



R Y [(][i] 1 [)] F [=]



�



ǫ [(][i][)] θ [(][i][)] m



θ [(][i][)] m λ [(][i][)]


2¯h − λ [(][i][)] + iǫ [(][i][)]



R Y [(][i] 2 [)] F [=][ −]

�



ǫ [(][i][)] θ [(][i][)] m ǫ [(][i][)] − iΩ


2¯h (Ω − λ [(][i][)] + iǫ [(][i][)] )(Ω+ λ [(][i][)] + iǫ [(][i][)] ) [,]



¯
ǫ [(][i][)] θ [(][i][)] mh (iΩ − ǫ [(][i][)] ) ˆa [(] 1 [i][)] [+][ λ] [(][i][)] [ ˆ][a] [(] 2 [i][)]

2 (Ω − λ [(][i][)] + iǫ [(][i][)] )(Ω+ λ [(][i][)] + iǫ [(][i][)] ) [,]



ˆ
F [(][i][)] =



�



Yˆ 1 [(][i][)] = [((][λ] [(][i] (Ω [)] [)] [2] [ −] − λ [(][ǫ] [(][i][(][)][i][)] + i [)] [2] [ −] ǫ [(][i] [Ω] [)] )(Ω+ [2] [) ˆ][a] 1 [(][i] λ [)] [+ 2] [(][i][)] + i [λ] [(][i] ǫ [)][(] [ǫ] [i][(][)][i] ) [)] [ ˆ][a] [(] 2 [i][)],


4



is just equivalent to a interferometer configuration without cavities in the arms. Thus, in Eq. (3) we only take
into account the forces on the BS due to field fluctuations
around the second carrier, in the same way as in Ref. [17]:
the first two terms in the bracket on the right-hand side
of Eq. (3) are due to dark-port fluctuations around the
second carrier, while the third and fourth term, given by



Symbol physical meaning value

m single mirror mass 40 kg

m BS beam splitter mass 40 kg
c/ω 0 [(1)] laser wavelength of 1 [st] carrier 1064 nm
P [(1)] circulating power of 1 [st] carrier 0.1 . . . 0.8 MW
L [(1)] large-scale interferometer arm length 4 km
ρ PR power-recycling mirror reflectivity √0.94



√



ˆ L [(1)] [�]
F BP [(1)] [=][ γ] [0]



√



¯

L [(1)] [�] θ [(1)] mh(1 − ρ [2] PR [)][γ] [0]

√2c(−γ 0 (1 − ρ PR ) + i(1 + ρ



m − ρ PR [γ] [0]

2c(−γ 0 (1 − ρ PR ) + i(1 + ρ PR )Ω) [b] 1 [(1)],



ρ PR power-recycling mirror reflectivity √0.94

φ detuning phase for 1 [st] carrier 0 . . . π
ρ SR signal-recycling mirror reflectivity √0.93



Fˆ BP [(2)] [=]



�



θ [(2)] mL [(2)] ¯h(1 + ρ PR )

2c(1 − ρ PR ) b [(2)] 1,



are forces due to bright-port fluctuations, where b [(] 1 [i][)] are
the amplitude quadrature of fluctuations around the first
and second carrier, at the input port. Forces due to fluctuations around the first carrier are usually negligible,
because the intensity of the first carrier at the beam splitter is lower than that of the second carrier; in addition,
fluctuations associated with the first carrier also do not
build up as much as those associated with the second
carrier, both in common and in differential mode.
In Eq. (4), we make the approximation that the first
carrier only senses the cavity length, ˆx ETM − xˆ ITM, ignoring the slight difference between its sensitivities to
ITM and ETM, as well as motion of the BS. In Eq. (5),
the second carrier only senses the ITM and BS motions,
since it does not enter the arm cavities.
The operators ξ [ˆ] ITM, ξ [ˆ] ITM and ξ [ˆ] BS model the classical noise at ITM, ETM and BS, respectively. We assume that they are uncorrelated but all have the same
spectrum, namely, one fourth of the classical noise spectrum generally expected for the differential mode of motion. By using the following only non-vanishing correlation functions


⟨aˆ [(] k [i][)] [(Ω) (ˆ][a] [(] l [j][)] [)] [†] [(Ω] [′] [)][⟩] [sym] [ =][ π δ][(Ω] [−] [Ω] [′] [)][ δ] [ij] [ δ] [kl] [,]

⟨ [ˆ] b [(] k [i][)] [(Ω) (ˆ][b] [(] l [i][)] [)] [†] [(Ω] [′] [)][⟩] [sym] [ =][ π δ][(Ω] [−] [Ω] [′] [)][ δ] [kl] [ S] l [(][i][)] [(Ω)][,]

⟨ξ [ˆ] ITM (Ω) (ξ [ˆ] ITM ) [†] (Ω [′] )⟩ sym = 2π δ(Ω − Ω [′] ) S cl (Ω),

⟨ξ [ˆ] ETM (Ω) (ξ [ˆ] ETM ) [†] (Ω [′] )⟩ sym = 2π δ(Ω − Ω [′] ) S cl (Ω),

⟨ξ [ˆ] BS (Ω) (ξ [ˆ] BS ) [†] (Ω [′] )⟩ sym = π δ(Ω − Ω [′] ) S cl (Ω), (6)


we obtain the single-sided noise spectral densities. Here
S l [(][i][)] [(Ω) is the spectrum of technical input laser noise]
while S cl (Ω) characterizes the spectrum of all the other
classical noise sources. In further calculations we will as
sume amplitude laser noise to be white and ten times in
power above shot noise level. For other classical noise
sources, we use the current noise budget of Advanced
LIGO, as given in Bench [18]; contributions such as suspension thermal noise, seismic noise, thermal fluctuations
in the coating and gravity gradient noise are presented
in Fig. 4.
Note that we can obtain two input-output relations
from the equation of motions in Eq. (1)-(5) and write



ρ SR signal-recycling mirror reflectivity 0.93

γ o cavity half bandwidth for 1 [st] carrier 2π 15 Hz
ζ [(1)] detection angle for 1 [st] carrier 0 . . . π
c/ω 0 [(2)] laser wavelength of 2 [nd] carrier 1064 nm
P [(2)] circulating power of 2 [nd] carrier 0 . . . 16 kW
L [(2)] local meter arm length 15 m
λ [(2)] detuning for 2 [nd] carrier 0 Hz
ǫ [(2)] cavity half bandwidth for 2 [nd] carrier 2π 4 kHz
ζ [(2)] detection angle for 2 [nd] carrier 0



TABLE I: Technical data and parameter values for large-scale
interferometer and local meter used throughout the calculations. Note that we have defined ρ SR with respect to the first
carrier while the local meter requires a different reflectivity in
order to achieve the bandwidth ǫ [(2)] .


them in the following compact form


ˆ ˆ
y [(1)] = ⃗n [T] 1 [⃗ν][ +][ s] [1] [ h,] y [(2)] = ⃗n [T] 2 [⃗ν][ +][ s] [2] [ h,] (7)


where ⃗ν [T] = (ˆa [(1)] 1 [,][ ˆ][a] [(1)] 2 [,][ ˆ][a] [(2)] 1 [,][ ˆ][a] [(2)] 2 [,] [ˆ][b] [(1)] 1 [,] [ˆ][b] [(2)] 1 [,][ ˆ][ξ] [ITM] [,][ ˆ][ξ] [ETM] [,][ ˆ][ξ] [BS] [)]
and T denotes transposed. Here the two vectors ⃗n 1,2
are the linear transfer functions from the noise channels
⃗ν into the two output channels, while the two functions
s 1,2 are the linear transfer functions from the signal, i.e.
the GW strain h, into the output channels.


B. Combined sensitivity


Now we seek for a linear combination of the two output
channels, ˆy [(1)] and ˆy [(2)],


ˆ
y = K 1 (Ω) ˆy [(1)] + K 2 (Ω) ˆy [(2)], (8)


which has optimal sensitivity to gravitational waves. In
this optimization, we only consider the signal-referred
noise spectral density of ˆy,



�

(9)
�



K 1 [∗]
� K 2 [∗]


K 1 [∗]
� K 2 [∗]



S h (Ω) =



K 1 K 2 N
� �


K 1 K 2 S
� �


with


N ≡



⃗n [T] 1
� ⃗n [T] 2



⃗n [∗] 1 [⃗n] [∗] 2
� �



1 2

S cl



�









1 4
S l [(1)]
S l [(2)]
2S cl









(10)
and



�



5


overall optimization to a broadband source is performed.
The underlying effect is that the sensitivity of the largescale interferometer can be shifted to higher frequencies
by choosing its detection angle to be closer to the phase
quadrature while the local meter helps to maintain sensitivity at low frequencies. This will be studied more
carefully in Sec. III.


C. Control


As it has been shown in Refs. [7, 8, 9] the optical spring
introduces an instability, which must be stabilized using
a feedback control system. In single-readout systems,
it is easy to show that such a control system does not
give rise to any fundamental change in our GW sensitivity [7, 8, 9], intuitively because signal and noise are fed
back with the same proportion onto the test masses. Our
double-readout system is more complex, but the same intuition still applies. If we denote ⃗x ≡ (ˆx ITM, ˆx ETM, ˆx BS ) [T]

and ⃗y ≡ (ˆy [(1)], ˆy [(2)] ) [T], the Eqs. (1)–(5) can be written
schematically as:


⃗x = A(Ω)⃗x + B(Ω)⃗ν + C [⃗] (Ω)h + D(Ω)⃗y, (13)
⃗y = F(Ω)⃗x + G(Ω)⃗ν . (14)


Here matrix A describes mirror dyanmics, matrix B describes how the noise sources in ⃗ν are applied as forces
onto the mirrors, vector C [⃗] describes how GW signal h
directly influences the mirrors, F describes how the output channels ⃗y sense the various motions ⃗x, G describes
sensing noise in ⃗y, and finally D describes the feedback.
Solving Eqs. (13) and (14) jointly, we obtain


⃗y = [ 1 2 − HD] [−][1] [ �] [HB + G]⃗ν + HCh [⃗] �, (15)


where we have defined H ≡ F( 1 2 − A) [−][1] . In Eq. (15) the
only dependence of ⃗y on the control system is through
D, which only appears in the first factor on the righthand side. The optimal sensitivity, which is obtained by
maximizing signal-referred noise spectrum of (K 1 K 2 ) ⃗y,
is then clearly invariant with respect to changes in D.


III. IMPROVEMENTS IN ADVANCED LIGO

SENSITIVITY


A. Matched-filtering signal-to-noise ratio


To quantify the astrophysical merit of various configurations, we will calculate the improvement in the
matched-filtering signal-to-noise ratio (SNR) or the detectable distance for a given threshold SNR, respectively,
for inspiral waves from compact binary systems. For a
known waveform (in the frequency domain) h(f ), the
optimal SNR achievable by correlating the data with a



S ≡



s 1 s [∗] 1 [s] [1] [s] 2 [∗]
� s 2 s [∗] 1 [s] [2] [s] [∗] 2



, (11)



where 1 k stands for a k-dimensional identity matrix. One
way of obtaining the minimum noise is to impose the constraint that the value of the denominator always remains
unity, and minimize the numerator under this constraint.
Note that an overall rescaling of the vector (K 1, K 2 ) does
not affect S h . The resulting minimum noise is one over
the bigger eigenvalue of the 2-by-2 matrix


M ≡ N [−][1] S, (12)


with the corresponding eigenvector providing the optimal
filters (K 1, K 2 ).
We now illustrate the local readout scheme using the
following configuration: the parameters are given in
Tab. I as well as phase quadrature readout ζ [(1)] = 0,
signal-recycling cavity detuning phase φ = π/2 − 0.014π
and power P [(1)] = 800 kW of the first carrier are used.
In Fig. 2 we plot the individual signal- and noise-transfer
functions of the first and second carriers, for the configuration with P [(2)] = 4 kW. As we can see from these
plots, the first carrier mainly senses frequencies above
the optical-spring resonance with signal-transfer function
suppressed at lower frequencies by the optical spring; the
second carrier offers complementary sensitivity for frequencies below the optical-spring resonance, when the
ITM is dragged together with the ETM by the optical
spring. As a consequence, as we see in the left panel of
Fig. 3, at frequencies above the optical-spring resonance,
the optimal combination depends mostly on the first
readout, while at frequencies below the optical-spring resonance, the optimal combination depends mostly on the
second readout.
Noise curves with optimal filters are plotted for different powers of the second carrier (0 kW, 1 kW, 4 kW and
16 kW) in the right panel of Fig. 3 where only quantum
noise is taken into account. This plot illustrates that the
local readout scheme can directly improve the sensitivity
only below the optomechanical resonance frequency. It
turns out that 4 kW in each arm of the local meter already gives a remarkable increase in sensitivity. In the
following studies we fix P [(2)] = 4 kW.
One could imagine that the combination of a signalrecycled Michelson interferometer with a local readout
may indirectly help improving the sensitivity at high frequencies or increasing the detection bandwidth, once an


6



10 [1]


10 [0]





10 [24]


10 [23]


10 [22]





10 [0] 10 [1] 10 [2] 10 [3]


f � Hz �



10 [0] 10 [1] 10 [2] 10 [3]


f � Hz �



FIG. 2: Example for the signal (left panel) and noise (right panel) transfer functions in a signal-recycled Michelson interferometer
with two carriers and double-readout, for a configuration with the parameters as given in Tab. I but ζ [(1)] = 0, φ = π/2 − 0.014π
and P [(1)] = 800 kW).


10 [�] [21]



1.0


0.5


0.0





10 [�] [22]


10 [�] [23]


10 [�] [24]





10 [0] 10 [1] 10 [2] 10 [3]


f � Hz �



10 [0] 10 [1] 10 [2] 10 [3]


f � Hz �



FIG. 3: Left panel: filter functions K 1 and K 2, for the same configuration as in Fig. 2. Here each filter function is rescaled such
that it gives the percentage of how much GW strain it feeds into the combined output. Right panel: quantum noise curves
for our proposed scheme with different powers of 2 [nd] carrier. Again phase quadrature readout ζ [(1)] = 0, signal-recycling cavity
detuning phase φ = π/2 − 0.014π and power P [(1)] = 800 kW of 1 [st] carrier are used.



known template is


ρ = 2



∞
�� 0



∞ df [|][h][(][f] [)][|] [2]

0 S h (f )



(16)
S h (f )



source to the detector. Here the amplitude is the one
where rms average over all directions is already taken
into account. There is an upper cutoff frequency, f max,
in Eq. (17) beyond which the systems undergoes a transition from adiabatic inspiral into non-adiabatic merger,
and Eq. (17) is no longer a valid approximation. This
frequency is usually taken to be the GW frequency at
the last stable circular orbit given, for a test mass in a
Schwarzschild space time with mass M



where S h (f ) is the single-sided noise spectral density. For
compact binary objects, the lowest Post-Newtonian approximation gives (see, e.g., [19])



|h(f )| = [G] [5][/][6] [µ] [1][/][2] [M] [ 1][/][3]



f max ≈ 4400 Hz M ⊙
� M



√



(17)
30π [2][/][3] c [3][/][2] D [f] [ −][7][/][6] [ Θ(][f] [max] [ −] [f] [)]



. (19)
�



with



M 1 M 2
M = (M 1 + M 2 ) and µ = (18)
M 1 + M 2


where µ, M, M 1 and M 2 are the reduced, total and single masses of the binary and D is the distance from the



A lower cut-off frequency f min should also be applied to
the integration in Eq. (16), below which it is no longer
possible to treat the system as stationary. We take
f min ≈ 7 Hz. Considering binaries of averaged orienta

7



10 [�] [21]


10 [�] [22]


10 [�] [23]


10 [�] [24]



10 [1] 10 [2] 10 [3]


f � Hz �

10 [�] [21]


10 [�] [22]


10 [�] [23]



10 [1] 10 [2] 10 [3]


f � Hz �







10 [�] [21]


10 [�] [22]


10 [�] [23]


10 [�] [24]





10 [�] [24]



10 [1] 10 [2] 10 [3]



f � Hz �


FIG. 4: Noise curves for the scheme with local readout (power of 2 [nd] carrier fixed to P [(2)] = 4 kW) and without local readout
both optimized for binary systems with total mass M = 2.8 M ⊙ (upper left), M = 40 M ⊙ (upper right) and M = 120 M ⊙
(lower). Special parameters used for optimizations are given in Tab. II and all others in Tab. I. Here classical noise (grey lines)
is included. Single contributions of the classical noise are labeled according to their appearance: suspension thermal noise
results from the fluctuations in the suspension system; seismic noise is due to motion of the ground; thermal fluctuations in the
coating dominates the one in the substrate; gravity gradient noise accounts for time-changing Newtonian gravitational forces.



tion the observable distance for a given SNR ρ 0 reaches



2 G [5][/][6] µ [1][/][2] M [1][/][3]
15 π [2][/][3] c [3][/][2] ρ 0



f max
�� f min



f max

df [f] [ −][7][/][3]
f min S h (f )



(20)
S h (f ) [.]



power P [(1)], detuning φ [(1)] and detection angle ζ [(1)] in such
a way that the SNR of the signal-recycled interferometer
without local readout is maximized for the total mass of

a given binary system in Tab. II. When we optimize our
scheme, we maximize the SNR varying the same set of
parameters of the large-scale interferometer (cf. Tab. II)
but with imposing a fixed power for the second carrier
(P [(2)] = 4 kW), requiring the second carrier to be resonant in the signal-recycling cavity (λ [(2)] = 0), and fixing
a detection quadrature phase of ζ [(2)] = 0 (i.e., detecting
the phase quadrature). Such a prescription is justified,
because a local meter with such a short arm length, low
power and finesse (as we have chosen) is mostly dominated simply by shot noise.
If we compare the two schemes with and without an
added local meter at the binary mass they are optimized
for we find moderate improvement in event rates (cf. last
column in Tab. II). The improvement increases for higher
binary masses since our scheme helps to enhance sensitivity mainly at low frequencies. Such a moderate improvement has been limited mainly due to low-frequency
classical noise.

The advantage of the local readout scheme can be ap


D =



�



In this paper, we assume event rate to be proportional
to the cube of detectable distance, i.e.,


R ∝ D [3] . (21)


B. Improvement in the event rate


The tools reviewed in the previous subsection enable
us to optimize a specific interferometer configuration for
given binary inspirals by maximizing its SNR with respect to certain interferometer parameters. Note that we
now take also classical noise into account as it is indicated
by the grey lines in Fig. 4. In this paper we assume that
Advanced LIGO refers to a signal-recycled interferometer without local readout and optimized for neutron star

- neutron star (NS-NS) binary systems, i.e. binary system with M = (1.4 + 1.4) M ⊙ . We then vary the optical


8


M/M ⊙ optimization parameters w/ local meter optimization parameters w/o local meter improvement
P [(1)] in kW φ in radian ζ [(1)] in radian P [(1)] in kW φ in radian ζ [(1)] in radian in event rate

2.8 800 0.48 π 0.7 π 800 0.48 π 0.49 π 29 %

20 450 0.47 π 0.58 π 500 0.48 π 0.48 π 28 %

30 250 0.46 π 0.46 π 200 0.46 π 0.49 π 30 %

40 150 0.45 π 0.43 π 150 0.45 π 0.46 π 33 %

80 100 0.45 π 0.38 π 100 0.45 π 0.46 π 44 %

120 100 0.46 π 0.32 π 100 0.47 π 0.41 π 42 %

160 110 0.47 π 0.25 π 100 0.47 π 0.30 π 45 %

200 110 0.48 π 0.25 π 100 0.48 π 0.27 π 48 %


TABLE II: Parameters used when optimizing our proposed double-readout scheme and the usual Advanced LIGO like configuration each for different binary systems. Last column gives the improvement in the event rate for our proposed scheme
compared to the usual scheme both optimized for the given equally distributed total binary mass. Reasonable errors in φ and
ζ [(1)] may decrease the event rate – but not more than 1%.



preciated better when we realize that there are different
populations of likely sources (e.g., binary total mass M
can reside in a range, M), whose signals extend to different frequency bands. We need to investigate how good a
configuration optimized for a particular system with total
mass M would perform for other possible masses in M.
In this paper, we consider M = [M ⊙, 630 M ⊙ ] with maximum mass determined by the condition f max = f min . In
Fig. 5, we show the improvements in event rates (with respect to Advanced LIGO baseline, optimized for NS-NS
binaries) obtainable by Advanced LIGO configurations
(solid lines) and double-readout configurations (dashed
lines) for binaries with M ∈M, when the configurations
are optimized specifically for M = 2.8 M ⊙ (black), 40 M ⊙
(dark gray) and 120 M ⊙ (light gray). In Fig. 4, we show
the corresponding noise spectral densities of these configurations, together with classical noise. Figures 5 and
4 provides us with at least two possible applications of
the double-readout scheme.

Detector with broader frequency band. The sensitivity
of the double-readout configuration optimized for 2.8 M ⊙
systems (solid curve on the upper left panel of Fig. 4)
is broader in band and globally better than the baseline design of Advanced LIGO (dashed curve in the same
figure), particularly at higher frequencies; this demonstrates that when an overall optimization is performed,
the local readout can indirectly improve sensitivity at
higher frequencies. Although Fig. 5 (solid curve) does
not show a significant increase in binary event rates, this
configuration is potentially interesting for detecting other
sources above 300 Hz, for example pulsars and Low-Mass
X-ray Binaries.
Detector for intermediate-mass black-hole binaries.
The double-readout configuration optimized for 40 M ⊙
systems (dark gray curve in Fig. 5) has the same sensitivity to low-mass binary systems as Advanced LIGO
baseline (up to M = 10 M ⊙ ), while improving event
rates for 60 M ⊙ – 300 M ⊙ by factors of 2 – 4.5. This
allows us to build a detector sensitive to the more speculative (yet in some sense astrophysically more interest


ing) intermediate-mass black-hole binaries, without sacrificing sensitivity at low-mass systems which are more
certain to exist. As we see from dashed curves in Fig. 5,
such broad improvement simultaneously for systems with
different total masses is not achievable by single-readout
Advanced LIGO like configurations. It is also interesting
to note that this configuration only requires a circulating
power of 150 kW in the arms.
The improvement in event rate increases significantly
for higher binary masses (cf. gray curve in Fig. 5 optimized for M = 120 M ⊙ ) since the local meter helps to
enhance sensitivity mainly at low frequencies. But if we
optimize for such high masses the sensitivity for lower
masses cannot keep up with Advanced LIGO.
It turns out that our scheme even improves sensitivity in the low-frequency regime when sensitivity is dominated by classical noise, as can be seen in Fig. 5, since for
high binary masses the dashed curves meet at a factor of
(4/3) [3][/][2] below the solid curves. We explain this factor
in the Appendix.


IV. IMPLEMENTATION ISSUES


In this section we discuss the possibility of implementing this technique explicitly in the Advanced LIGO detector. In fact, the so-called central Michelson degree of
freedom in the detector, already to be measured to keep
the signal-extraction port of the interferometer in dark
fringe, is exactly what our local readout scheme proposes
to measure. However, sensitivity of the current Michelson
control signal must be improved dramatically in order to
be turned into our regime. We note that more precise
measurement of this Michelson degree of freedom also
helps to decrease control-loop noise, which is shot noise
imposed on the control signal coupling to the main signal
due to unavoidable imbalances [20].
Optical Power. In the baseline design, a pair of radio
frequency (RF) sidebands created around the main carrier frequency will be injected to probe the motion as it


10

8

6


4





2


1


0.8

0.6

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|Col17|Col18|Col19|Col20|Col21|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||~~pti~~|~~iz~~||~~ f~~||~~:~~|||||||||||||||
||||||||||||||||||||||
||~~M ~~|~~=~~|~~.~~||||||||||||||||||
|||||||~~o~~|~~a~~|~~r~~|||||||||||||
||~~M ~~|~~=~~|~~0~~||s|ol|r||||||||||||||
||~~M~~|=~~ 1~~|~~2~~|~~0~~|~~M~~|s|ol|ar|||||||||||||
||||||||||||||||||||||
||||||||||||||||||||||
||||||||||||||||||||||
||||||||||||||||||||||
||||||||||||||||||||||
||||||||||||||||||||||
||||||||||||||||||||||
||||||||||||||||||||||



1 2 3 4 5 10 20 40 100 200 400

M � M solar


FIG. 5: Improvement in the event rate compared to Advanced
LIGO versus total binary mass with fixed optimization parameters for each curve. Signal-recycled interferometer with
(solid lines) and without (dashed lines) local readout are optimized for three different binary masses. Power of 2 [nd] carrier
is fixed to P [(2)] = 4 kW.


is already done in current detectors. However, the power
level of current RF sidebands is not high enough for our
local readout. In the baseline design, the input power
is 125 W, which is amplified to ∼ 1.0 kW at each ITM,
due to power recycling. Only about 1% of the power at
the input port is pumped into the RF sidebands that resonate in the power-recycling cavity but not in the arms.
Taking into account the fact that the RF sidebands do
not enter the arm cavities and thus suffer from less optical losses, the power of the Michelson-control sidebands
at the ITM is currently planned to be ∼ 34 W. Thus,
one needs to raise the current power by ∼ 120 times
in order to achieve P [(2)] = 4 kW. Another more realistic way of realization is to use a phase-locked secondary
laser with its frequency shifted by an odd number of half
free-spectral ranges from the primary laser to satisfy the
off-resonant condition in the arms. Furthermore, this
sub-carrier should almost be in dark fringe at the signalextraction port and should be resonant in both recycling
cavities. To achieve a circulating power of P [(2)] = 4 kW
for the sub-carrier we even need a little more input power
than for the primary laser. But we can hope to use the
higher-power laser for the sub-carrier while the parametric instability [21, 22] in the arm cavity may limit the
power of the primary laser. Indeed, a circulating power
of P [(2)] = 4 kW is only a few times more than the carrier
power of the current GEO detector which has a similar
topology compared to the local meter.

Detection. Each signal at the dark port should be extracted with some reference field, which will be another
set of RF sidebands in the RF readout scheme, or DC
offset light in the DC readout scheme. The former one
leaks through the dark port via macroscopic asymmetry
in the central Michelson interferometer, and the latter
one leaks through the dark port via microscopic asymmetry between two arm cavities. Either way, the refer


9


ence fields for the carrier and the sub-carrier should be
isolated before the photo-detection, otherwise the reference field which is not used for the signal extraction will
just impose extra shot noise. One way to solve the problem is to make use of orthogonal polarizations. Before
the photo-detection, the carrier and the sub-carrier accompanied with the reference fields can be separated by
a polarized beam splitter, which is all-reflective to one
polarization and transmissive to the other. In addition,
it is easy to combine the two beams before injection into
the interferometer without losing the power. An alternative way to the orthogonal polarizations is to use a
cavity that can separate the beams at different frequencies, where one resonates in the cavity while the other
does not. The cavity, a so-called output-mode-cleaner,
is already planned to be used at the detection port in
Advanced LIGO. In the same way an input mode cleaner
cavity can be used to combine two beams before the injection into the interferometer.
Alternative configuration. One may also place the local meters around the ETMs. In this case, a single laser
beam, which can be different in frequency from the carrier light, should be split and brought to each end of the
arms so that laser noise can be cancelled out after taking
a subtraction of the two ETMs’ motion measurements.
A cavity can be implemented as well as it is proposed for
a radiation-pressure-noise reduction method in [13, 14].
In this way the secondary laser for the local readout does
not need such high power and there is no concern of a
heat problem at the BS and the ITMs. However, in this
case much more additional optical components are required to realize this configuration.


V. CONCLUSION


Motivated by the optical-bar schemes [12] and
quantum-locking schemes [13, 14], we have proposed injecting a second laser beam into detuned signal-recycled
Michelson interferometers, sensing the differential motion
of the input mirrors, and improving low-frequency sensitivities of these interferometers, currently at low frequencies being limited by the rigidity of the optical spring. We
derived the optimal combined sensitivity of this doublereadout scheme, and demonstrated that this optimal sensitivity is invariant with respect to the application of a
feedback control scheme.

Taking into account the current classical noise budget of Advanced LIGO, as well constraints on optical
power, we performed an optimization of our doublereadout schemes toward the detection of compact binary
inspirals. This scheme is shown either to be able to
broaden the detection band and (indirectly) significantly
improving high-frequency sensitivities, or to allow the detection of intermediate-mass black-hole binaries with a
broad frequency range without sacrificing sensitivity to
neutron-star binaries and stellar-mass black-hole bina
ries.


We also discussed briefly how the sensing of the Michelson degree of freedom in the currently plan of Advanced
LIGO can be made dramatically more sensitive and
turned into our local readout scheme.

Finally, we would like to point out that this scheme
should be further investigated as a candidate design for
third-generation detectors, possible in conjunction with
the injection of squeezed vacuum states [23, 24] into the
interferometer’s dark port [25, 26].


Acknowledgments


We thank Stan Whitcomb for very useful discussions.
Research of H.M.-E., K.S. and Y.C. is supported by
the Alexander von Humboldt Foundation’s Sofja Kovalevskaja Programme. Research of H.R. and R.S.
is supported by the Deutsche Forschungsgemeinschaft
through the EGC programme and the SFB No. 407,
respectively. Research of C.L. is supported in part by
NSF grants PHY-0099568 and PHY-0601459.


APPENDIX A: DOUBLE-READOUT SCHEME

DOMINATED BY CLASSICAL NOISE


Suppose at low frequencies, sensing noise is negligible,
and noise is dominated by the classical force noise acting
on the mirrors. Then, the first carrier offers the following


yˆ [(1)] ∝ ξ [ˆ] ETM − ξ [ˆ] ITM + Lh, (A1)


[1] D. Shoemaker, and The LIGO Scientific Collaboration,
Nucl. Inst. and Meth. A 517, 154 (2004).

[2] L. D. Fiore, and VIRGO collaboration,
Class. Quant. Grav. 19, 1421 (2002).

[3] B. Willke, et al., Class. Quantum Grav. 19, 1377 (2002).

[4] M. Ando, and TAMA collaboration, Phys. Rev. Lett. 86,
3950 (2001).

[5] G. Heinzel, A. Freise, H. Grote, K. Strain, and K. Danzmann, Class. Quantum Grav. 19, 1547 (2002).

[6] www.ligo.caltech.edu/advLIGO.

[7] A. Buonanno and Y. Chen, Phys. Rev. D 64, 042006
(2001).

[8] A. Buonanno and Y. Chen, Phys. Rev. D 65, 042001
(2002).

[9] A. Buonanno and Y. Chen, Phys. Rev. D 67, 062002
(2003).

[10] K. Somiya, P. Beyersdorf, K. Arai, S. Sato, S. Kawamura,
O. Miyakawa, F. Kawazoe, S. Sakata, A. Sekido, and
N. Mio, Appl. Opt. 44, 3179 (2005).

[11] O. Miyakawa, et al., Phys. Rev. D 74, 022001 (2006).

[12] V. B. Braginsky, M. L. Gorodetsky, and F. Y. Khalili,
Phys. Lett. A 232, 340 (1997).

[13] S. Kawamura, O. Miyakawa, and K. Somiya, ”Reduction
of Radiation Pressure Noise Using an Auxiliary Interferometer in a Laser Interferometric Gravitational Wave



10


where ξ ETM and ξ ITM are classical noise on the ITM and
the ETM, respectively. The output of the second carrier
is proportional to


yˆ [(2)] ∝ ξ [ˆ] ETM + ξ [ˆ] ITM + 2√2ξ [ˆ] BS + Lh, (A2)


where ξ BS is the classical noise acting on the BS. Suppose
again that ξ ITM, ξ ETM, and ξ BS have independent noise
at the same level for ITM and ETM but half as high for
the BS (cf. Eqs. (6)). We obtain that the optimal filter
uses 3/4 of the output of the large-scale interferometer
and one fourth of the small interferometer in the units as
above. This is in contrast to the optimal filter functions
when only quantum noise is taken into account as in the
left panel of Fig. 3. Then the combined output is given
by



Then the large-scale interferometer’s noise spectral density versus the optimal noise spectral density reads 2/ 2 [3]

which gives the factor in Fig. 5. In this way the doublereadout is able to cancel some fraction of the classical

noise.


Antenna”, unpublished manuscript (2001).

[14] J. M. Courty, A. Heidmann, and M. Pinard,
Phys. Rev. Lett. 90, 083601 (2003).

[15] H. J. Kimble, Y. Levin, A. B. Matsko, K. S. Thorne, and
S. P. Vyatchanin, Phys. Rev. D 65, 022002 (2001).

[16] T. Corbitt, Y. Chen, and N. Mavalvala, Phys. Rev. A
72, 013818 (2005).

[17] J. Harms, R. Schnabel, and K. Danzmann, Phys. Rev. D
70, 102001 (2004).

[18] http://www.ligo.mit.edu/bench/bench.html.

[19] T. Damour, B. R. Iyer, and B. S. Sathyaprakash,
Phys. Rev. D 62, 084036 (2000).

[20] K. Somiya, O. Miyakawa, P. Fritschel, and R. Adhikali,
LIGO-T060272-00-I (2006).

[21] V. B. Braginsky, S. E. Strigin, and S. P. Vyatchanin,
Phys. Lett. A 287, 331 (2001).

[22] V. B. Braginsky, S. E. Strigin, and S. P. Vyatchanin,
Phys. Lett. A 305, 111 (2002).

[23] H. Vahlbruch, S. Chelkowski, B. Hage, A. Franzen,
K. Danzmann, and R. Schnabel, Phys. Rev. Lett. 97,
011101 (2006).

[24] K. McKenzie, N. Grosse, W. P. Bowen, S. E. Whitcomb, M. B. Gray, D. E. McClelland, and P. K. Lam,
Phys. Rev. Lett. 93, 161105 (2004).

[25] J. Harms, Y. Chen, S. Chelkowski, A. Franzen,



yˆ ∝ ξ ETM − [1]



(A3)
2 [ξ] [BS] [ +][ Lh .]




[1]

2 [ξ] [ITM] [ + 1] √


11



H. Vahlbruch, K. Danzmann, and R. Schnabel,
Phys. Rev. D 68, 042001 (2003).

[26] A. Buonanno and Y. Chen, Phys. Rev. D 69, 102004



(2004).


