# Link Budget Analysis for Free-Space Optical Satellite Networks

Jintao Liang [1], Aizaz U. Chaudhry [2], Eylem Erdogan [3], and Halim Yanikomeroglu [2]

12 Department of Systems and Computer Engineering, Carleton University, Ottawa, Canada – K1S 5B6
3 Department of Electrical and Electronics Engineering, Istanbul Medeniyet University, Uskudar, Istanbul, Turkey – 34700
1 jintaoliang@cmail.carleton.ca, 2 _{_ auhchaud, halim _}_ @sce.carleton.ca, 3 eylem.erdogan@medeniyet.edu.tr



_**Abstract**_ **—Free-space optical satellite networks (FSOSNs) will**
**employ free-space optical links between satellites and between**
**satellites and ground stations, and the link budget for optical**
**inter-satellite links and optical uplink/downlink is analyzed in**
**this paper. The satellites in these FSOSNs will have limited**
**energy and thereby limited power, and we investigate the effect**
**of link distance and link margin on optical inter-satellite link**
**transmission power, and the effect of slant distance, elevation**
**angle, and link margin on optical uplink/downlink transmission**
**power. We model these optical links and compute the results**
**for various parameters. We observe that the transmission power**
**increases when the link distance increases for inter-satellite and**
**uplink/downlink communications, while the transmission power**
**decreases when the elevation angle increases for uplink/downlink**
**transmission. We also observe an inverse relationship between**
**link margin and link distance. Furthermore, we highlight some**
**practical insights and design guidelines gained from this analysis.**


_**Index Terms**_ **—Free-space optical satellite networks, link bud-**
**get, optical inter-satellite link, optical uplink/downlink, transmis-**
**sion power.**


I. I NTRODUCTION


Free-space optical communication is receiving more and
more attention these days as it is a promising and rapidly
developing technology for wireless communication between
satellites due to its larger link bandwidth, license free spectrum, higher link data rate, better security, smaller antenna
size, lower terminal mass, and lower terminal power consumption compared to radio frequency-based satellite communication [1]. The free-space optical satellites networks (FSOSNs)
based on upcoming low Earth orbit (LEO) satellite constellations, such as SpaceX’s Starlink [2], and Telesat’s Lightspeed

[3], are expected to employ optical or laser inter-satellite links
while optical or laser uplink and downlink communications
are envisioned for future FSOSNs [4], [5].

A satellite harvests solar energy via its solar panels and
stores it in its battery. The lifetime of a satellite’s battery is
determined by the number of charging and recharging cycles,
and a satellite’s working lifetime is equal to its battery’s
lifetime. If the transmission power of a link between satellites
or between a satellite and a ground station is high, the satellite
needs more energy from the battery, which results in more
frequent discharging/charging and leads to shorter battery
lifetime and thereby shorter satellite lifetime. Once the battery
is depleted, the satellite will lose power, become inoperative,



and need to be replaced and de-orbited. In this way, the
analysis and design of link budget for FSOSNs is important.
In this work, we analyze the link budget for communication over optical inter-satellite links and optical uplink
and downlink communications. Since satellites are orbiting
around the Earth in space, the propagation medium for intersatellite communication is vacuum of space, and the optical
beams propagate without attenuation and fading due to the
propagation medium. For uplink and downlink, the optical
beams must go through the atmosphere, which causes multiple
attenuation and fading due to scattering and scintillation, and
the required transmission power should be adjusted accordingly to compensate for the loss caused by the atmosphere.
In the link budget analysis of FSOSNs, we first vary the link
distance and set the required received power as -35.5 dBm,
data rate as 10 Gbps, and bit error rate as 10 _[−]_ [12] [6]. We
observe that the link transmission power increases with the
increase in link distance. Then, we vary the elevation angle
for uplink/downlink and fix the altitude of the satellite. We
find out that the atmospheric attenuation increases when the
elevation angle decreases. We also investigate the relationship
between link margin and link distance for both optical intersatellite link and optical uplink/downlink, and the results show
an inverse relationship between the two. Furthermore, some
practical insights and design guidelines that emerge from this
anaylsis are discussed. To the best of our knowledge, for the
first time in literature we investigate transmission power in
terms of link distance, link margin, and elevation angle for
both optical inter-satellite link and optical uplink/downlink.
The rest of the paper is organized as follows. The related
work is discussed in Section II. Section III presents the
system model, including the link budget modelling for optical
inter-satellite link and optical uplink/downlink. Section IV
provides the results and analysis of various factors affecting
link transmission power. Section V discusses practical insights
and design guidelines. Conclusions and future work are summarized in Section VI.


II. R ELATED W ORK


In the literature, there are various studies that consider link
budget analysis for optical satellite communications as can be
seen in [6]–[10] and the references therein. Different from the
current literature, we investigate both optical inter-satellite link
between LEO satellites and optical uplink/downlink between


LEO satellites and ground stations that can establish FSOSNs
in space. In [6], the authors study the bit error rate vs.
received power for optical inter-satellite links, while we focus
on examining the factors affecting link transmission power
for optical inter-satellite link and optical uplink/downlink in
LEO FSOSNs. In [7], the authors investigate the optical intersatellite link with data rate of 10 Gbps and the relationship
between link margin and link distance, while in this work
we also study the link margin and slant distance for optical
uplink/downlink.
In [8], the authors mention the link budget model for optical
inter-satellite link and simulate links using QPSK modulation
to find relationship between link distance and data rate, while
in this work we assume on-off keying (OOK) and simulate
the optical links with more practical parameters. In [9], the
authors give the model for optical link budget and link margin,
but their analysis is based on simulation of LEO-to-GEO and
GEO-to-ground optical links, while we focus on LEO-to-LEO
and LEO-to-ground optical links. In [10], Mie scattering, and
geometrical scattering are considered in atmospheric attenuation for optical uplink/downlink, while in this work we also
investigate the effect of slant distance and elevation angle on
atmospheric attenuation for optical uplink/downlink.


III. S YSTEM M ODEL


This section introduces the system model for optical links in
FSOSNs, which includes optical inter-satellite link model and
optical uplink/downlink model as well as link margin model.
The geometrical expression of the parameters in the intersatellite link and uplink/downlink can be found in Fig. 1. In
this figure, the blue circular bound around the surface of the
Earth refers to the troposphere layer of the atmosphere with
height _h_ _A_ km and _O_ refers to the center of the Earth. The
ground station is located at _h_ _E_ km above the mean sea level,
and the elevation angle (i.e., the angle between the tangential
line to the surface of the Earth, shown as dashed line in Fig.
1, and the link between the ground station and the satellite
Sat A) is _θ_ _E_ degrees. _R_ _E_ is the radius of the Earth and is
considered as 6,378.1 km, and _h_ _S_ is the altitude of the satellites
Sat A and Sat B. The distance from _O_ to Sat A is _R_ _E_ + _h_ _S_
and the distance from _O_ to ground station is _R_ _E_ + _h_ _E_, _d_ _A_
represents the distance that the optical laser beam propagates
through the troposphere layer of the atmosphere, and _d_ _GS_ is
the slant distance for the uplink and downlink between satellite
Sat A and ground station. _d_ _SS_ is the distance between the two
satellites Sat A and Sat B.


_A. Optical Inter-Satellite Link Model_


For FSOSNs, the optical links between transmitters and
receivers can be classified as uplink, inter-satellite link and
downlink. An optical inter-satellite link is the link between
two satellites, and the propagation medium is the vacuum of
space since these links exist between satellites located in space.
For an optical inter-satellite link, the received power is given

as

_P_ _R_ = _P_ _T_ _η_ _T_ _η_ _R_ _G_ _T_ _G_ _R_ _L_ _T_ _L_ _R_ _L_ _P S_, (1)



Fig. 1. Geometrical representation of parameters for inter-satellite link and
uplink/downlink optical communication.


where _P_ _R_ is the received power in Watts, _P_ _T_ is the transmitted
power in Watts, _η_ _T_ is the optics efficiency of the transmitter,
_η_ _R_ is the optics efficiency of the receiver, _G_ _T_ is the transmitter
gain, _G_ _R_ is the receiver gain, _L_ _T_ is the transmitter pointing
loss, _L_ _R_ is the receiver pointing loss, and _L_ _P S_ is the free-space
path loss for the optical link between satellites [11]. The transmitter gain _G_ _T_ in (1) is expressed as _G_ _T_ = 16 _/_ (Θ _T_ ) [2], where
Θ _T_ is the full transmitting divergence angle in radians [12]; the
receiver gain _G_ _R_ is expressed as _G_ _R_ = ( _D_ _R_ _π/λ_ ) [2], where _D_ _R_
is the receiver’s telescope diameter in mm [12]; the transmitter
pointing loss _L_ _T_ is given as _L_ _T_ = exp ( _−G_ _T_ ( _θ_ _T_ ) [2] ), where _θ_ _T_
is the transmitter pointing error in radians [11]; the receiver
pointing loss _L_ _R_ is written as _L_ _R_ = exp ( _−G_ _R_ ( _θ_ _R_ ) [2] ), where
_θ_ _R_ is the receiver pointing error in radians [11]; and the freespace path loss _L_ _P S_ is given as


_L_ _P S_ = ( _λ/_ 4 _πd_ _SS_ ) [2], (2)


where _λ_ is the operating wavelength in nm, and _d_ _SS_ is the
distance between satellites in km [11].


_B. Optical Uplink/Downlink Model_


Optical uplink and downlink communications between satellites and ground stations experience attenuations because of
the atmosphere. Scattering is generally defined as the redirection of beam energy by particles present along the beam
propagation path. In this work, we consider Mie scattering
and geometrical scattering to model atmospheric attenuation
as these two are the primary sources of beam scattering and
thereby beam fading in the atmosphere.
To model optical uplink and downlink, atmospheric attenuation must be considered and the received power is given

as

_P_ _R_ = _P_ _T_ _η_ _T_ _η_ _R_ _G_ _T_ _G_ _R_ _L_ _T_ _L_ _R_ _L_ _A_ _L_ _P G_, (3)


where _L_ _A_ is the atmospheric attenuation loss, _L_ _P G_ is the freespace path loss for links between ground stations and satellites

[9] and other parameters are like the optical inter-satellite link
model in (1). The slant distance (i.e., the distance between


a ground station and a satellite) for uplink/downlink _d_ _GS_ is
given as


_d_ _GS_ = _R_ ( ~~�~~ (( _R_ + _H_ ) _/R_ ) [2] _−_ (cos( _θ_ _E_ )) [2] _−_ sin( _θ_ _E_ )), (4)


where _R_ = _R_ _E_ + _h_ _E_ and _H_ = _h_ _S_ _−_ _h_ _E_ [13]. The free-space
path loss _L_ _P G_ can be expressed based on slant distance as


_L_ _P G_ = ( _λ/_ 4 _πd_ _GS_ ) [2] . (5)


We consider the altitude of the ground station in (4) to model
practical scenarios as in real cases the ground stations are
mostly located at high places on the surface of the Earth.

_1) Atmospheric Attenuation due to Mie Scattering:_
Mie scattering occurs when the diameter of atmospheric
particles is equal to or greater than the wavelength of the
optical beam. It mainly occurs in the lower part of the
atmosphere where larger particles are more abundant, and it
is primarily caused by microscopic particles of water. The
following expression, which can precisely model the Mie
scattering effect, is appropriate for ground stations located at
altitudes between 0 and 5 km above the mean sea level:


_ρ_ = _a_ ( _h_ _E_ ) [3] + _b_ ( _h_ _E_ ) [2] + _ch_ _E_ + _d_, (6)


where _ρ_ denotes the extinction ratio, _h_ _E_ is the height of the
ground station above the mean sea level in km, and _a_, _b_, _c_ and
_d_ are the wavelength dependent empirical coefficients, which
can be expressed as _a_ = _−_ 0 _._ 000545 _λ_ [2] + 0 _._ 002 _λ −_ 0 _._ 0038,
_b_ = 0 _._ 00628 _λ_ [2] _−_ 0 _._ 0232 _λ_ +0 _._ 00439, _c_ = _−_ 0 _._ 028 _λ_ [2] +0 _._ 101 _λ−_
0 _._ 18, _d_ = _−_ 0 _._ 228 _λ_ [3] + 0 _._ 922 _λ_ [2] _−_ 1 _._ 26 _λ_ + 0 _._ 719, and the
atmospheric attenuation due to Mie scattering can be expressed

as
_I_ _m_ = exp ( _−ρ/_ sin( _θ_ _E_ )), (7)


where _θ_ _E_ is the elevation angle of the ground station in degrees

[14].

_2) Atmospheric Attenuation due to Geometrical Scattering:_
Geometrical scattering is used to model the attenuation due
to atmosphere that is close to the surface of the Earth and is
caused by fog or dense clouds. In this model, the following
expression shows the effect of geometrical scattering:


_V_ = 1 _._ 002 _/_ ( _L_ _W_ _N_ ) [0] _[.]_ [6473], (8)


where _V_ is the visibility in km, _L_ _W_ is the liquid water content
in _g/m_ _[−]_ [3] and _N_ is the cloud number concentration in _cm_ _[−]_ [3] .
The attenuation coefficient _θ_ _A_ can be expressed as


_θ_ _A_ = (3 _._ 91 _/V_ )( _λ/_ 550) _[−][ϕ]_, (9)


where _ϕ_ is the particle size related coefficient given according
to Kim’s model [15]. The Beer-Lambert law is given as _I_ ( _z_ ) =
exp ( _−µz_ ), where _µ_ is the attenuation coefficient that depends
on wavelength and _z_ is the distance of the transmission path

[16]. For geometrical scattering, the atmospheric attenuation
can be expressed using the Beer-Lambert law as


_I_ _g_ = exp ( _−θ_ _A_ _d_ _A_ ), (10)


where _d_ _A_ is the distance of the optical beam through the
troposphere layer of the atmosphere over which it encounters



geometrical scattering, and it can be expressed based on the
zenith angle (i.e., the angle between the perpendicular to the
surface of the Earth, shown as dotted line in Fig. 1, and the
link between the ground station and the satellite Sat A) _θ_ _Z_ as
_d_ _A_ = ( _h_ _A_ _−_ _h_ _E_ ) sec( _θ_ _Z_ ) [17], and it can also be calculated
using the elevation angle _θ_ _E_ as _d_ _A_ = ( _h_ _A_ _−_ _h_ _E_ ) csc( _θ_ _E_ ),
where _h_ _A_ is the height of the troposphere layer of atmosphere
in km, _h_ _E_ is the altitude of the ground station in km, and _θ_ _E_
= 90º _−_ _θ_ _Z_ .
The atmospheric attenuation loss considering both Mie scattering and geometrical scattering [10] can then be calculated

as


_L_ _A_ = _I_ _m_ _I_ _g_ = exp ( _−ρ/_ sin( _θ_ _E_ )) exp ( _−θ_ _A_ _d_ _A_ ). (11)


_C. Link Margin Model_


The performance of an optical communication system is
commonly evaluated in terms of link margin, bit error rate
and etc. The link margin is defined as the ratio of the received
signal power and the required signal power that is needed to
achieve a specific bit error rate at a given data rate. The link
margin is needed to counter unexpected losses and noises, and
it should be always positive to guarantee that the received
signal can be received properly. The link margin can be
modelled as
_LM_ = _P_ _R_ _/P_ _req_, (12)


where _P_ _R_ is the received power in mW and _P_ _req_ is the receiver
sensitivity in mW [9]. In this work, we are interested in the
link transmission power. Thereby, we have to find the received
power, which can be expressed based on the link margin as
_P_ _R_ = _LM_ × _P_ _req_ .
We first investigate the impact of link distance and elevation
angle on link transmission power with fixed link margin,
and then study the relationship between link margin and link
distance for fixed transmission power.


IV. R ESULTS


In this section, we present the numerical results obtained for
link transmission power based on link distance, link margin,
and elevation angle to analyze the performance of optical
uplink/downlink and optical inter-satellite link. Furthermore,
we investigate the relationship between link margin and link
distance for these links.


_A. Transmission Power vs. Link Distance for Optical Inter-_
_Satellite Link_


We consider the optical link model parameters summarized
in Table 1 to evaluate the optical inter-satellite links and
uplink/downlink. These parameters are used in practical and
realized optical satellite communication systems. We consider
OOK as the optical link’s modulation scheme. We use curve
fitting technique to find the receiver sensitivity as -35.5 dBm
for OOK modulation with 10 Gbps data rate and 10 _[−]_ [12] bit
error rate from [7]. We consider _P_ _req_ as -35.5 dBm and set
the _LM_ as 3 dB. Based on the parameters in Table 1, we use
(1) and (2) to compute the link transmission power _P_ _T_ for


TABLE 1

O PTICAL L INK M ODEL P ARAMETERS .


**Parameter** **Symbol** **Units** **Value**
Laser wavelength [6] _λ_ nm 1550
Transmitter optical efficiency [8] _η_ _T_ 0.8
Receiver optical efficiency [8] _η_ _R_ 0.8
Data rate [7] _R_ _data_ Gbps 10
Receiver telescope diameter [6] _D_ _R_ mm 80
Transmitter pointing error [8] _θ_ _T_ _µ_ rad 1
Receiver pointing error [8] _θ_ _R_ _µ_ rad 1
Full transmitting divergence angle [6] Θ _T_ _µ_ rad 15
Receiver sensitivity [7] _P_ _req_ dBm -35.5
Bit error rate [7] 10 [-12]


TABLE 2

T RANSMISSION P OWER VS . L INK D ISTANCE FOR O PTICAL

I NTER -S ATELLITE L INK .

|dSS (km)|LP S (dB)|PT (dBm)|PT (W)|
|---|---|---|---|
|1000|-258.18|15.32|34.05×10~~-3~~|
|2000|-264.20|21.34|136.20×10~~-3~~|
|3000|-267.74|23.87|306.46×10~~-3~~|
|4000|-270.24|27.36|544.81×10~~-3~~|
|4500|-271.24|28.39|689.53×10~~-3~~|
|5000|-272.18|29.30|851.27×10~~-3~~|
|5500|-272.98|30.13|1.03|
|6000|-273.76|30.88|1.23|
|7000|-275.10|32.22|1.67|
|8000|-276.26|33.38|2.18|
|9000|-277.26|34.41|2.76|
|10000|-278.18|35.32|3.41|



different link distances between satellites as shown in Table

2. As the table indicates, when _d_ _ss_ increases, _P_ _T_ increases as
expected.


_B. Transmission Power vs. Slant Distance for Optical Up-_
_link/Downlink_


For the computation of the optical uplink/downlink transmission power, the parameters related to the atmospheric
attenuation are summarized in Table 3. We use (6) and (7)
to compute Mie scattering _I_ _m_, which depends upon ground
station altitude _h_ _E_, elevation angle _θ_ _E_, and wavelength _λ_ . We
find geometrical scattering _I_ _g_ according to (8)–(10). Thereafter, we obtain the atmospheric attenuation loss _L_ _A_ by using
(11) and compute _P_ _T_ for optical uplink/downlink as shown in
Table 4 when _θ_ _E_ is fixed as 40º, and _LM_ is fixed as 3 dB.
In this table, we vary the altitude of the satellite _h_ _S_ and get
corresponding slant distance _d_ _GS_ using (4). With increase in
_h_ _S_ and thereby _d_ _GS_, _P_ _T_ increases as shown in this table.


TABLE 3

A TMOSPHERIC A TTENUATION P ARAMETERS .


**Parameter** **Symbol** **Units** **Value**
Ground station height [10] _h_ _E_ km 1
Thin cirrus cloud concentration [15] _L_ _W_ cm [-3] 0.5
Liquid water content [15] _N_ g/m [-3] 3.128×10 [-4]
Partial size coefficient [10] _ϕ_ 1.6
Elevation angle [2] _θ_ _E_ degree 40
Troposphere layer height [17] _h_ _A_ km 20



_C. Transmission Power vs. Elevation Angle for Optical Up-_
_link/Downlink_


Since both Mie and geometrical scatterings are related to
elevation angle _θ_ _E_ between the satellite and the ground station,
we further compute _P_ _T_ for various elevation angles from
10º to 90º and fix the altitude of the satellite _h_ _S_ as 550
km. The satellite is right above the ground station when _θ_ _E_
reaches 90º, and the slant distance _d_ _GS_ = _h_ _S_ _−_ _h_ _E_ . We show
the corresponding results in Table 5, which indicate that _P_ _T_
decreases with increase in _θ_ _E_ .


_D. Transmission Power vs. Link Margin for Optical Inter-_
_Satellite Link_


As shown in Table 6, we compute _P_ _T_ for different values
of _LM_ and _d_ _SS_ . For a certain value of _d_ _SS_ in this table, _P_ _T_
increases with increase in _LM_ . We also investigate the value
for _LM_ with a given _P_ _T_ based on different link distances.
For optical inter-satellite link, we find the value of _LM_ that is
available for establishing an optical link between satellites with
1 W _P_ _T_ at different values of _d_ _SS_ . Note that _P_ _T_ of Mynaric’s
laser communication terminal is limited to 1 W [6]. In this
table, when _d_ _SS_ is 4,000 km, 4,500 km, 5,000 km, and 5,500
km, the value for _LM_ that is available with 1 W _P_ _T_ is 5.6 dB,
4.6 dB, 3.7 dB, and 2.9 dB, respectively, and these results are
shown in red in the table.


_E. Transmission Power vs. Link Margin for Optical Up-_
_link/Downlink_


Table 7 shows that _P_ _T_ increases with increase in _LM_ for
a certain value of _d_ _GS_ when _θ_ _E_ is fixed at 40º. For optical
uplink/downlink, we also find _LM_ for 1 W _P_ _T_ at different
satellite altitudes and thereby different slant distances. In this
table, when _h_ _S_ is 600 km, 700 km, 800 km, and 900 km, the
_LM_ that can be achieved with 1 W _P_ _T_ is 18.3 dB, 17 dB, 15.9
dB, and 15 dB, respectively, and these results are highlighted
in red in the table.


V. P RACTICAL I NSIGHTS AND D ESIGN G UIDELINES


In this section, we provide important practical insights and
design guidelines that can be helpful for practical satellite
communication.

**Practical Insights**

_•_ For optical inter-satellite link and optical uplink/downlink,
_L_ _P S_ and _L_ _P G_ and thereby _P_ _T_ increase as _d_ _SS_ and _d_ _GS_
increase. Thereby, the deployment of satellites is of critical
importance to maximize their lifetime.

_•_ The _P_ _T_ needed for optical uplink/downlink is larger
compared to the one required for optical inter-satellite link
with same link distance. For example, for 2,000 km link
distance, _P_ _T_ needed for optical inter-satellite link and optical
uplink/downlink is 136.20 mW and 152.05 mW, respectively.

_•_ When _θ_ _E_ is fixed at 40º, _I_ _m_ and _I_ _g_ remain the same
irrespective of _h_ _S_ . This is because both scatterings are independent of _d_ _GS_ at a fixed _θ_ _E_ and this indicates that these two
attenuations only happen in the atmosphere near the Earth’s
surface.


TABLE 4

T RANSMISSION P OWER VS . S LANT D ISTANCE FOR O PTICAL U PLINK /D OWNLINK .

|hS (km)|dGS (km)|LP G (dB)|Im (dB)|Ig (dB)|LA (dB)|PT (dBm)|PT (W)|
|---|---|---|---|---|---|---|---|
|300|451.2|-251.27|-0.15|-0.33|-0.48|8.89|7.75×10~~-3~~|
|400|596.7|-253.69|-0.15|-0.33|-0.48|11.32|13.55×10~~-3~~|
|500|739.9|-255.56|-0.15|-0.33|-0.48|13.19|20.83×10~~-3~~|
|600|881.0|-257.08|-0.15|-0.33|-0.48|14.70|29.54×10~~-3~~|
|700|1020.1|-258.35|-0.15|-0.33|-0.48|15.98|39.60×10~~-3~~|
|800|1157.5|-259.45|-0.15|-0.33|-0.48|17.07|50.98 ×10~~-3~~|
|900|1293.2|-260.41|-0.15|-0.33|-0.48|18.04|63.64×10~~-3~~|
|1000|1427.4|-261.27|-0.15|-0.33|-0.48|18.90|77.54×10~~-3~~|
|1100|1560.2|-262.04|-0.15|-0.33|-0.48|19.67|92.63×10~~-3~~|
|1200|1691.7|-262.74|-0.15|-0.33|-0.48|20.37|108.90×10~~-3~~|
|1300|1821.9|-263.39|-0.15|-0.33|-0.48|21.01|126.31×10~~-3~~|
|1400|1951.0|-263.98|-0.15|-0.33|-0.48|21.61|144.85×10~~-3~~|
|1500|2079.0|-264.53|-0.15|-0.33|-0.48|22.16|164.48×10~~-3~~|



TABLE 5

T RANSMISSION P OWER VS . E LEVATION A NGLE FOR O PTICAL U PLINK /D OWNLINK .


|θE (º)|dGS (km)|dA (km)|LP G (dB)|Im (dB)|Ig (dB)|LA (dB)|PT (dBm)|PT (W)|
|---|---|---|---|---|---|---|---|---|
|10|1813.4|109.4|-263.35|-0.57|-1.22|-1.79|22.28|168.96×10~~-3~~|
|20|1291.8|55.6|-260.40|-0.29|-0.62|-0.91|18.45|70.02×10~~-3~~|
|30|991.2|38.0|-258.10|-0.20|-0.42|-0.62|15.87|38.60×10~~-3~~|
|40|810.7|29.6|-256.35|-0.15|-0.33|-0.48|13.98|25.01×10~~-3~~|
|50|697.7|24.8|-255.05|-0.13|-0.26|-0.41|12.60|18.20×10~~-3~~|
|60|625.8|21.9|-254.11|-0.11|-0.24|-0.36|11.61|14.48×10~~-3~~|
|70|581.2|20.2|-253.47|-0.11|-0.22|-0.33|10.94|12.41×10~~-3~~|
|80|556.8|19.3|-253.09|-0.10|-0.21|-0.32|10.55|11.35×10~~-3~~|
|90|549.0|19.0|-252.97|-0.10|-0.21|-0.31|10.42|11.02×10~~-3~~|



TABLE 6

T RANSMISSION P OWER VS . L INK M ARGIN FOR O PTICAL

I NTER -S ATELLITE L INK .



TABLE 7

T RANSMISSION P OWER VS . L INK M ARGIN FOR O PTICAL

U PLINK /D OWNLINK .










|dSS (km)|LM (dB)|PR (dBm)|PT (dBm)|PT (W)|
|---|---|---|---|---|
|4000|4|-31.5|28.36|0.686|
|4000|5|-30.5|29.36|0.863|
|4000|5.6|-29.9|29.96|0.991|
|4000|6|-29.5|30.36|1.087|
|4000|7|-28.5|31.36|1.369|
|4500|3|-32.5|28.39|0.690|
|4500|4|-31.5|29.39|0.868|
|4500|4.6|-30.9|29.99|0.997|
|4500|5|-30.5|30.34|1.093|
|4500|6|-29.5|31.39|1.376|
|5000|2|-33.5|28.30|0.676|
|5000|3|-32.5|29.30|0.851|
|5000|3.7|-31.8|30.00|1.000|
|5000|4|-31.5|30.30|1.072|
|5000|5|-30.5|31.30|1.349|
|5500|1|-34.5|28.13|0.650|
|5500|2|-33.5|29.13|0.818|
|5500|2.9|32.6|30.03|1.007|
|5500|3|-32.5|30.13|1.030|
|5500|4|-31.5|31.13|1.297|


|hS (km)|dGS (km)|LM (dB)|PR (dBm)|PT (dBm)|PT (W)|
|---|---|---|---|---|---|
|600|881.0|17|-18.5|28.70|0.742|
|600|881.0|18|-17.5|29.70|0.934|
|600|881.0|18.3|-17.2|30.00|1.001|
|600|881.0|19|-16.5|30.70|1.176|
|600|881.0|20|-15.5|31.70|1.480|
|700|1020.1|15|-20.5|27.98|0.628|
|700|1020.1|16|-19.5|28.98|0.790|
|700|1020.1|17|-18.5|29.98|0.995|
|700|1020.1|18|-17.5|30.98|1.252|
|700|1020.1|19|-16.5|31.98|1.577|
|800|1157.5|14|-21.5|28.07|0.642|
|800|1157.5|15|-20.5|29.07|0.808|
|800|1157.5|15.9|-19.6|29.97|0.994|
|800|1157.5|16|-19.5|30.07|1.017|
|800|1157.5|17|-18.5|31.07|1.281|
|900|1293.2|13|-22.5|28.04|0.636|
|900|1293.2|14|-21.5|29.04|0.801|
|900|1293.2|15|-20.5|30.04|1.009|
|900|1293.2|16|-19.5|31.04|1.270|
|900|1293.2|17|-18.5|32.04|1.599|




_•_ For optical uplink/downlink, _I_ _m_ and _I_ _g_ and thereby _L_ _A_
vary with _θ_ _E_ . However, the relationship between _θ_ _E_ and _L_ _A_ is
not linear. _L_ _A_ changes significantly when _θ_ _E_ is small and for
large values of _θ_ _E_, the change in _L_ _A_ becomes very small. For
example, _L_ _A_ changes significantly when _θ_ _E_ increases from
10º to 20º but changes slightly from 70º to 80º.

_•_ With the increase of _θ_ _E_, _d_ _GS_ and _d_ _A_ decrease and reduce



_L_ _P G_ and _I_ _g_, respectively; _I_ _m_ also decreases with increase in
_θ_ _E_ as according to (7) the larger the _θ_ _E_ the lower the _I_ _m_ ; and
this results in a decrease in _P_ _T_ for optical uplink/downlink
with increase in _θ_ _E_ .

_•_ The _LM_ decreases when _d_ _SS_ and _d_ _GS_ increase at a
fixed _P_ _T_, which indicates an inverse relationship. This is
because _L_ _P S_ and _L_ _P G_ increase with increase in _d_ _SS_ and _d_ _GS_,


which degrades _LM_ that is available with a fixed _P_ _T_ . The
_LM_ for optical inter-satellite link that is available with 1 W
_P_ _T_ decreases when _d_ _SS_ increases. A higher _LM_ is available
at lower _h_ _S_ and thereby lower _d_ _GS_ with 1 W _P_ _T_, and the
available _LM_ decreases with increase in _h_ _S_ and _d_ _GS_ for optical
uplink/downlink.
**Design Guidelines**

_•_ With 1 W _P_ _T_ and 3 dB _LM_ available to establish a 10
Gbps optical link in an FSOSN, _d_ _SS_ is limited to 5,419 km
for reliable optical inter-satellite link performance, and _h_ _S_ is
restricted to 4,062 km and _d_ _GS_ is constrained to 5,125 km for
reliable optical uplink/downlink performance.

_•_ For a 10 Gbps optical inter-satellite link limited by 1
W _P_ _T_, _LM_ reaches zero when _d_ _SS_ is 7,654 km. The 10
Gbps optical communication link between two satellites can
no longer be sustained when _LM_ falls below zero as _P_ _R_ falls
below _P_ _req_ .

_•_ For a 10 Gbps optical uplink/downlink with a limitation
of 1 W on _P_ _T_, _LM_ reaches zero when _d_ _GS_ is 7,240 km and
_h_ _S_ is 5,970 km. The satellites in an FSOSN should have _h_ _S_
less than 5,970 km when _θ_ _E_ is 40º and _P_ _T_ is limited to 1
W, as the satellites located at a higher _h_ _S_ will not be able to
maintain 10 Gbps optical uplink/downlink communication.


VI. C ONCLUSION


In this work, we investigated the link budget for optical
inter satellite link and optical uplink/downlink in FSOSNs. We
use appropriate system models for these links and study the
link transmission power at different link distances, different
elevation angles for uplink/downlink, and different link margins. It is observed that with the increase in link distance,
the link transmission power increases due to increase in
free-space path loss. The results show that the atmospheric
attenuation depends upon the elevation angle between the
satellite and the ground station for optical uplink/downlink,
and this loss increases when the elevation angle decreases.
We also investigate the relationship between link margin and
link distance for a given link transmission power and link date
rate. We observe that the link margin and link distance have
an inverse relationship. Furthermore, some practical insights
and design guidelines are provided.
In FSOSNs, satellites have an optical inter-satellite link (or
laser inter-satellite link (LISL)) range for connectivity. The
LISL range is a range within which a satellite can successfully
establish an LISL with any other satellite that is within this
range. The larger the LISL range, the more the possible
connectivity, and the longer the links between satellites. In this
way, fewer satellites and LISLs are needed on the path between
source and destination ground stations over the FSOSN, which
will reduce the latency but will result in an increase in satellite
transmission power. In future, we plan to analyze this tradeoff
between satellite transmission power and network latency in
FSOSNs arising from different LISL ranges.


A CKNOWLEDGEMENT


This work has been supported by the National Research
Council Canada’s (NRC) High Throughput Secure Networks



program (CSTIP Grant #CH-HTSN-625) within the Optical
Satellite Communications Consortium Canada (OSC) framework.


R EFERENCES


[1] A.U. Chaudhry and H. Yanikomeroglu, “Free Space Optics for NextGeneration Satellite Networks,” _IEEE Consumer Electronics Magazine_,
vol. 10(6), pp. 21–31, Nov. 2021.

[2] SpaceX FCC update, Nov. 2018, “SpaceX Non-Geostationary
Satellite System, Attachment A, Technical Information to Supplement Schedule S,” [Online]. Available:
https://licensing.fcc.gov/myibfs/download.do?attachment key=1569860.

[3] Telesat Canada FCC update, May 2020, “Application for Modification of Market Access Authorization,” [Online]. Available:
https://fcc.report/IBFS/SATMPL- 20200526-00053/2378318.pdf.

[4] A.U. Chaudhry and H. Yanikomeroglu, “Laser Intersatellite Links in a
Starlink Constellation: A Classification and Analysis,” _IEEE Vehicular_
_Technology Magazine_, vol. 16(2), pp. 48–56, Jun. 2021.

[5] A.U. Chaudhry and H.Yanikomeroglu, “When to Crossover from
Earth to Space for Lower Latency Data Communications?,” _IEEE_
_Transactions on Aerospace and Electronic Systems (Early Access)_,
doi:10.1109/TAES.2022.3156087.

[6] C. Carrizo, M. Knapek, J. Horwath, D. Gonzalez, and P. Cornwell,
“Optical Inter-Satellite Link Terminals for Next Generation Satellite
Constellations,” in _Proc. Society of Photo-Optical Instrumentation En-_
_gineers (SPIE)_, vol. 11272, article id. 1127203, 2020, pp. 1–11.

[7] A. Maho _et al._, “Assessment of the Effective Performance of DPSK vs.
OOK in Satellite-Based Optical Communications,” in _Proc. Society of_
_Photo-Optical Instrumentation Engineers (SPIE)_, vol. 11180, 2019, pp.
1–6.

[8] B. Patnaik and P.K. Sahu, “Inter-Satellite Optical Wireless Communication System Design and Simulation,” _IET Communication_, vol. 6(16),
pp. 2561–2567, Nov. 2012.

[9] H. Lim, J. Park, M. Choi, C. Choi, J. Choi, and J. Kim, “Performance
Analysis of DPSK Optical Communication for LEO-to-Ground Relay
Link Via a GEO Satellite,” _Journal of Astronomy Space Sciences_, vol.
37(1), pp. 11–18, Mar. 2020.

[10] E. Erdogan, I. Altunbas, G. Kurt, M. Bellemare, G. Lamontagne,
and H. Yanikomeroglu, “Site Diversity in Downlink Optical Satellite
Networks Through Ground Station Selection,” _IEEE Access_, vol. 9, pp.
31179–31190, Feb. 2021.

[11] S. Arnon, “Performance of a _µ_ Satellite Network with an Optical
Preamplifier,” _Journal of Optical Society of America_, vol. 22(4), pp.
708–715, Apr. 2005.

[12] A. Polishuk and S. Arnon, “Optimization of a Laser Satellite Communication System with an Optical Preamplifier,” _Journal of Optical Society_
_of America_, vol. 21(7), pp. 1307–1315, Jul. 2004.

[13] S. Cakaj, B. Kamo, V. Kolic¸i, and O. Shurdi, “The Range and Horizon
Plane Simulation for Ground Stations of Low Earth Orbiting (LEO)
Satellites,” _International Journal of Communication, Network and Sys-_
_tem Science_, vol. 4(9), pp. 585–589, Sep. 2011.

[14] ITU-R, “Prediction Methods Required for the Design of EarthSpace Systems Operating between 20 THz and 375 THz,”
_International_ _Telecommunication_ _Union_ _Radiocommunication_
_Recommendation_, P.1622, Apr. 2003, [Online]. Available:
https://www.itu.int/dms pubrec/itu-r/rec/p/R-REC-P.1622-0-200304I!!PDF-E.pdf.

[15] M.S. Awan, E. Leitgeb, B. Hillbrand, F. Nadeem, and M. Khan, “Cloud
Attenuations for Free-Space Optical Links,” in _Proc. International Work-_
_shop on Satellite and Space Communications_, Sep. 2009, pp. 274–278.

[16] Z. Ghassemlooy, W. Popoola, and S. Rajbhandari, _Optical Wireless_
_Communications System and Channel Modelling with Matlab®_, CRC
Press, Boca Raton, 2019.

[17] H. Guo, B. Luo, Y. Ren, S. Zhao, and A. Dang, “Influence of Beam
Wander on Uplink of Ground-to-Satellite Laser Communication and
Optimization for Transmitter Beam Radius,” _Optics letters_, vol. 35(12),
pp.1977–1979, Jun. 2010.


