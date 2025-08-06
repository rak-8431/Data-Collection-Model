# On the feasibility of laser satellite communications from the Martian surface

Eva Fernandez Rodriguez [1], Zachary C. Rowland [2], and Roderik A.
Overzier [3]


1 Netherlands Organisation for Applied Scientific Research (TNO),
The Netherlands
2 TU Delft, Civil Engineering and Geosciences, The Netherlands
3 TNO & Leiden Observatory, Leiden University, The Netherlands


**Abstract**


Free space optical (FSO) communication using lasers is a rapidly developing field in telecommunications that can offer advantages over traditional radio frequency technology. For example, optical laser links may
allow transmissions at far higher data rates, require less operating power
and smaller systems and have a smaller risk of interception. In recent
years, FSO laser links have been demonstrated, tested or integrated in a
range of environments and scenarios. These include FSO links for terrestrial communication, between ground stations and cube-sats in low Earth
orbit, between ground and satellite in lunar orbit, as part of scientific or
commercial space relay networks, and deep space communications beyond
the moon. The possibility of FSO links from and to the surface of Mars
could be a natural extension of these developments. In this paper we evaluate some effects of the Martian atmosphere on the propagation of optical
communication links, with an emphasis on the impact of dust on the total
link budget. We use the output of the Mars Climate Database to generate
maps of the dust optical depth for a standard Mars climatology, as well
as for a warm (dusty) atmosphere. These dust optical depths are then
extrapolated to a wavelength of 1.55 _µ_ m, and translated into total slant
path optical depths to calculate link budgets and availability statistics
for a link between the surface and a satellite in a sun-synchronous orbit.
The outcomes of this study are relevant to potential future missions to
Mars that may require laser communications to or from its surface. For
example, the results could be used to constrain the design of communication terminals suitable to the Mars environment, or to assess the link
performance as a function of ground station location.

## **1 Introduction**


Free space optical (FSO) communication using lasers is a rapidly developing
field in telecommunications that can offer advantages over traditional radio frequency technology. For example, optical laser links may allow transmissions at


1


2


far higher data rates, require less operating power and smaller systems, have
a far smaller risk of interception, and could also be used to relay information
between antennas without a direct line of sight while maintaining low latency.
In recent years, several technology demonstrators have tested FSO laser links in
a range of environments and scenarios. These included FSO links for terrestrial
communication, between ground stations and low earth orbit [TeraByte Infrared
Delivery (TBIRD); 1], between ground and satellite in lunar orbit [Lunar Laser
Communication Demonstration (LLCD); 2], as part of space relay networks
between ground and, for example, the International Space Station [Integrated
Low-Earth Orbit LCRD User Modem and Amplifier Optical Communications
Terminal (ILLUMA-T); 3] using the Laser Communications Relay Demonstration (LCRD) [4], and deep space communications beyond the moon such as the
Deep Space Optical Communication (DSOC) project [5]. In the future, highdefinition direct-to-Earth laser communications are planned for the Orion crew
vehicle on the lunar surface [Orion Artemis II Optical Communications System
(O2O); 3].
FSO links from and to the surface of Mars could be a natural extrapolation
of these developments. In fact, in the 1980s optical links had already been
envisioned for the future Mars Rovers [e.g. 6, 7]. [7] presented a first review of
parameters of interest to the optical channel modeling on Mars based on data
derived from the Viking 1 and 2 and Mariner 9 missions. That paper anticipated
the use of a Nd:YAG laser at 0.53 _µ_ m, for which ample optical imaging at _≈_ 0.4–
0.7 _µ_ m obtained by the Viking Orbiters and Landers could be used to provide
initial assessments of atmospheric transmission and blurring. A summary of
that work, followed by a small review of more recent work that provides much
more detail will be presented in Sect. 2.
Although FSO laser communication from Mars has been considered before,
previous studies were based on either limited atmospheric and climatological
data [e.g. 6, 7] or focused purely on link budget and modulation schemes [e.g. 8].
Rowland and Fern´andez-Rodr´ıguez [9] explored possible network architectures
that would allow communication from the Martian surface to orbit, including
possible relay options during extreme dust storms. In this paper, we will continue on that theme by exploring optical channel modeling and link budgets
under a variety of scenarios and dust conditions.
The structure of this paper is as follows. In Sect. 2 the data source used for
the analysis is discussed, Sect. 3 outlines the methodology for evaluating the
link budget performancer, Sect. 4 describes the different scenarios considered in
the study, and Sects. 5 and 6 include the results and conclusions respectively.

## **2 Atmospheric modeling**


**2.1** **General description**


An early global overview of atmospheric conditions and optical depth measurements was given by [7], which is summarized here.
Due to the thinness of the Martian atmosphere, the scattering by atmospheric molecules is negligible (optical depth _τ ≈_ 0 _._ 002). Molecular absorption
is dominated by the same bands as on Earth, although they are weak overall
due to the thinness of the atmosphere. CO 2 is relatively strong, and H 2 O is


_75th International Astronautical Congress (IAC), Milan, Italy, October 2024_


3


relatively weak, in accordance with their atmospheric proportions (Table 1).


Table 1: Comparison of atmospheric compositions of Earth and Mars.

Molecule Earth (wet) Mars
N 2 75 % 2.7 %
O 2 20.1 % 0.13 %
CO 2 0.9 % 95.3 %
H 2 O 4 % 0.03 %
Ar 0.9 % 1.6 %
CO 0.1 ppm 0.07 ppm


The attenuation on Mars is dominated by aerosol scattering in the form of
dust, clouds, fog and haze. Taking all these effects together, the optical depth
data derived from images toward the Sun and Phobos from the landing sites of
Viking 1 (+22 _[◦]_ N.) and 2 (+48 _[◦]_ N.) showed _τ ∼_ 0 _._ 5 _−_ 1 _._ 0 over a large fraction of
the year, which was linked to the existence of global dust storms. The minimum
found was _τ ≈_ 0 _._ 2 _−_ 0 _._ 3, presumably due to local _∼_ 5 _µ_ m dust particle haze,
while peaks of _τ_ = 1 _−_ 4 lasting from several days to many tens of days are
also present. Single day and strong seasonal variations were found linked to
the North Polar Hood (NPH), a system of (white) clouds that develops from
Summer to Spring. The NPH can extend down to +30-40 _[◦]_ N., and is smaller
or absent during dust storms. Local dust storms last about one day. They are
found at the edge of the South Polar Cap, and at the lower S. latitudes especially
at Perihelion. Global storms last tens of days, from Spring to Summer in the S.
They are caused by solar heating that magnifies local dust storms. Storms seen
by Viking 1 had _τ ≈_ 3 _−_ 4.
In-orbit imaging found a few percent of Mars covered in cloud or fog, and
about 30 % in haze. In the same season, the N. is generally cloudier than the
S., and cloud coverage in the N. increases towards the higher latitudes. The
thick H 2 O clouds do not occur at high latitudes (N. and S.) during late Autumn/Winter, and not at mid latitudes in the S. during early Winter. The
typical clouds have _τ ∼_ 0 _._ 05 _−_ 3, which is similar to Earth cirrus clouds. Optically thick clouds ( _τ_ ≳ 1) frequently occur in the form of (seasonal) H 2 O and
CO 2 clouds and polar hood haze, in the Tharsis Bulge on the NW. flank of
large volcanoes, and in fields of cellular clouds S. of the Western Marineris Valley during Summer. Isolated clouds include lee clouds (downwind volcanoes),
wave clouds not linked to surface features, and CO 2 cirrus ( _τ ∼_ 0 _._ 05). Optically
thick hazes of dust or ice also occur. A diurnal variation of ∆ _τ ∼_ 0 _._ 2 is associ
ated with H 2 O fog, which disappears during the hours after Sunrise. Thick fog
can be found at the bottom of craters, mostly in the S. and in Spring/Summer.
Using data at 450, 670, 883 and 989 nm from the Imager for Mars Pathfinder,

[10] found slight increases in the blue opacity during mornings, while the longer
wavelength opacities were stable during the day. This was interpreted as having
more small particles in the morning that Rayleigh scatter the blue light. Because
smaller particles tend to be suspended in an atmosphere longer than larger
particles, it was deemed unlikely that the increased blue opacity is due to smaller
dust particles. However, the data is consistent with small water ice aerosols
(sizes less than about 0.3 _µ_ m). _H_ 2 _O_ clouds above the dust layer have been
seen by the Hubble Space Telescope ([11]). [10] conclude that these water ice


_75th International Astronautical Congress (IAC), Milan, Italy, October 2024_


4


particles are responsible for an optical depth increase of _τ ≃_ 0 _._ 05 _−_ 0 _._ 15 at blue
wavelengths, while they have no effect in the red.
Summarizing these results, the gaseous atmosphere has a negligible impact
on the total transmission, while haze/dust or fog/clouds dominate the optical
depth with background values of a few tenths under normal conditions to _τ ≫_ 1
in the case of dust storms or thick clouds. Because clouds have limited occur
rence, tend to be highly localized, and only add limited opacity long-ward of 1
_µ_ m, we focus here on the opacity contribution due to dust only.


**2.2** **Mars Climate Database**


The Mars climate database (MCD; [12]) is a database of meteorological fields
that describe the Martian atmosphere. These fields are derived from numerical
simulations of the Martian atmosphere performed using the Mars planetary
climate model (Mars PCM) general circulation model (GCM) and are validated
using observational data.
The observational data covers dust climatology of more than a decade of
Martian years and is derived from measurements obtained through TES (Thermal Emission Spectrometer onboard the Mars Global Surveyor launched in 1996

[13]), THEMIS (THermal Emission Imaging System onboard the Mars Odyssey
launched in 2001 [14]), MCS (Mars Climate Sounder onboard the Mars Reconnaissance Orbiter launched in 2005), and MERs (Mars Exploration Rovers)
instruments [12].
The MCD includes mean and statistical values of parameters that impact
the performance of free space optical communications such as atmospheric temperature and pressure as well as dust, water vapor and ice content values. Dust
loading of the atmosphere is particularly relevant for FSO performance due to
its impact on the optical depth of the atmosphere.
The MCD can provide information for a series of synthetic dust scenarios:
a standard Mars year (climatology), cold (i.e. extremely clear, low dust), warm
(i.e. dusty atmosphere) and dust storm (i.e. Mars during a global dust storm)

[12]. All scenarios include the option of solar minimum, average or maximum
Extreme UltraViolet (EUV) forcings. In this regard, the MCD provides daily
and monthly mean values of parameters relevant for FSO communications assessment including the mean dust column visible optical depth above surface.
This value is provided as a measurement from the local surface to the top of the
atmosphere at a wavelength of 0.67 _µ_ m.


**2.3** **Optical turbulence**


It is well known that a laser beam propagating through the Earth’s atmosphere
experiences scintillation as a consequence of optical turbulence. This turbulence
is due to minute gradients in the local air temperature that affect the density
and hence the optical refractive index. In this section we will show that for
most practical purposes, optical turbulence is negligible on Mars ([7, 15]).
In the so-called Rytov approximation, scintillation of a laser beam is described by ([16]):


_σ_ _I_ = 1 _._ 23 _C_ _n_ [2] _[k]_ [7] _[/]_ [6] _[x]_ [11] _[/]_ [6] _[,]_ (1)


_75th International Astronautical Congress (IAC), Milan, Italy, October 2024_


5


where _k_ = 2 _π/λ_, _x_ is the length of the propagation path and _C_ _n_ [2] [the refractive]
index structure constant, an expression for the strength of the turbulence. Values for _C_ _n_ [2] [on Earth at the surface typically range from] _[ ∼]_ [10] _[−]_ [16] [ to 10] _[−]_ [12] [ m] _[−]_ [2] _[/]_ [3] [,]
corresponding to very low to strong turbulence. For the investigation presented
in this paper, an important question concerns the value of _C_ _n_ [2] [on Mars.]
The refractive index of the Martian atmosphere is much smaller than that
of Earth. Taking into account the differences in atmospheric pressure and temperature at the surface between Earth (1000 hPa and 293 K) and Mars (610
Pa and 240 K), as well as the different atmospheric compositions, the refractive
index on Mars is about 80 _×_ lower than that on Earth. As a result, the value
for _C_ _n_ [2] [is substantially lower as well. For zero humidity, a common expression]
is ([17]):



2
_,_ (2)
�



_P_
_C_ _n_ [2] [=] _[ aL]_ [4] _[/]_ [3] � _C_ 1 _T_ [2]



2 _∂θ_
� � _∂h_



_P_ 0
_θ_ = _T_
� _P_



_R/C_ _p_
_._ (3)
�



Here _a_ = 2 _._ 8, _L_ is the outer scale of turbulence, _P_ 0 is a reference pressure at
the surface, _R/C_ _p_ is the ratio of the gas constant to the molar isobaric heat
capacity, _θ_ is the potential temperature and _h_ is altitude. The constant _C_ 1
has a value of _≈_ 7 _._ 9 _×_ 10 _[−]_ [5] for air, and _≈_ 1 _._ 31 _×_ 10 _[−]_ [4] for the (dry) Martian
atmosphere ([18]). The ratio _R/C_ _p_ is 0.284 for Earth and 0.257 for Mars ([19]).



_∂θ_
_C_ _T_ [2] [=] _[ aL]_ [4] _[/]_ [3]
� _∂h_



2
_,_ (4)
�



and assuming that _C_ _T_ [2] [(Mars)][ ≲] _[C]_ _T_ [2] [(Earth) (see [7, 18]), we expect that] _[ C]_ _n_ [2] [(Mars)][ ≲]
2 _×_ 10 _[−]_ [4] _C_ _n_ [2] [(Earth). This implies optical turbulence strengths on Mars of] _[ ≃]_
10 _[−]_ [20] _−_ 10 _[−]_ [16] m _[−]_ [2] _[/]_ [3] for the full range of _C_ _n_ [2] [values experienced on Earth. We]
therefore neglect the optical turbulence in this analysis.

## **3 Methodology**


The goal of this paper is to understand the conditions and parameters that
would enable FSO communications through the Mars atmosphere. We consider
two main scenarios. The first scenario assumes an FSO link between a ground
station located on the Martian surface and an orbiting satellite. In this scenario
we perform a planet-wide link budget analysis under a set of climatology conditions retrieved from the MCD. The second scenario we will consider assumes an

FSO link between a ground station at a fixed location and various short-range
communications across the surface or to airborne vehicles. The scenarios are

described in more detail in Sect. 4.


**3.1** **Dust opacity at 1.55** _µ_ **m**


In this paper we will assume that the broad-band dust opacity as determined
at wavelengths shorter than 1 _µ_ m can be extrapolated to the FSO wavelength


_75th International Astronautical Congress (IAC), Milan, Italy, October 2024_


6


of 1.55 _µ_ m. We convert the optical depth results at 0.67 _µ_ m provided by the
MCD to 1.55 _µ_ m following the Angstrom power law:



_τ_ 1 _._ 55 0 _._ 67

=
_τ_ 0 _._ 67 � 1 _._ 55



_α_
_._ (5)
�



We use an Angstrom exponent, _α_, of _−_ 0 _._ 082, based on the average value for
sol 1450 from [20], such that _τ_ 1 _._ 55 _≃_ 1 _._ 1 _×τ_ 0 _._ 67 . In [20] values ranging from _−_ 0 _._ 16
to _−_ 0 _._ 036 are also cited, however this variation has only a small effect on the
calculation of _τ_ due to the similarity between the two wavelengths. Therefore
the specific choice of _α_ is not considered critical for the results presented in this

paper.


**3.2** **Link budget**


The Martian atmosphere is very thin and it presents a much smaller volume
than the atmosphere on Earth. However, the properties of the atmosphere are
modified by highly fluctuating amounts of suspended dust carried by winds

[21], establishing dust as one of the main drivers of Martian climatology. The
characteristics of Martian climatology are incorporated into the calculation of
atmospheric losses in the link budget, with dust optical losses identified as the
main contributor to these losses.


_P_ rx = _P_ tx + _G_ tx + _G_ rx _−_ _L_ fs _−_ _L_ atm _,_ (6)


_M_ = _P_ rx _−_ _P_ req _._ (7)


The link budget calculation used in this paper is given by Eq. 6. This is a
simplification of the standard FSO scenario, as we will only consider the primary
gains and losses of a hypothetical system with _P_ rx and _P_ tx being the received
and transmitted powers, _G_ rx and _G_ tx the received and transmitted gains, and
_L_ fs and _L_ atm the free space and atmospheric losses. Eq. 7 represents the link
margin, _M_, given the sensitivity of the receiver, as expressed by the difference
between the power received and the minimum power required for transfer of the
signal.


**3.2.1** **Loss contributions**


In scenarios where the transmitter and receiver are separated by long distances,
one of the primary losses to consider in the link budget calculation is the FSO
path loss,



2
_,_ (8)
�



_L_ fs = _−_ 10 log 10



_λ_
� 4 _πL_



where _λ_ is the laser wavelength and _L_ the (slant) range between transmitter
and receiver.

Atmospheric attenuation is also an important source of losses. As described
in Sect. 2, the dust optical depth is typically the dominant factor of attenuation
on Mars. The atmospheric loss in terms of the optical depth _τ_ is given by


_L_ atm = _−_ 10 log 10 _e_ _[−][τ]_ _,_ (9)


_75th International Astronautical Congress (IAC), Milan, Italy, October 2024_


7


Figure 1: For dates ( _L_ _s_ ) in months 5 - 10 at the Curiosity landing site (4.5895°S
137.4417°E) in the ”warm” scenario of the MCD, from 0–100 km altitude, at
local solar time 12h: (left) dust effective radius; (middle) dust mass mixing
ratio; (right) estimated optical depth, _τ_ est .


where _τ_ represents the (wavelength dependent) atmospheric attenuation coefficient, _α_, integrated along the path of transmission:


_L_ 2
_τ_ = _α_ ( _l_ ) _dl._ (10)
� _L_ 1


In this paper, we will use the optical depths determined for different levels
of dust activity on Mars as extracted from the MCD. Further details on the
optical depth profiles used are given in Sect. 3.3.


**3.2.2** **Gain contributions**


The antenna transmission gain is typically calculated from the divergence angle
of the transmitted beam _θ_ as follows



_,_ (11)
�



_G_ tx = 10 log 10



8
� _θ_ [2]



while the receiver antenna gain is defined by its aperture size _D_ :



2
_._ (12)
�



_G_ rx = 10 log 10



_πD_
� _λ_



**3.3** **Optical depth profile parametrisation**


Dust optical depth is only provided by the MCD in the form of the integrated
value of _τ_ for a column from the surface of Mars to the top of the atmosphere.
Therefore, it cannot be readily applied to slant paths to an orbiting satellite, or
to shorter paths between a transmitter and receiver closer to the surface.
For a more flexible analysis of possible optical link paths, we have made a
parametrisation of the vertical dust profile through the atmosphere. We assume
that the dust mass mixing ratio profile as retrieved from the MCD correlates
exactly with the vertical optical depth profile. Then, a cumulative _τ_ profile can
be estimated by scaling it with the normalised mass mixing ratio profile. Fig. 1


_75th International Astronautical Congress (IAC), Milan, Italy, October 2024_


8


shows the dust effective radius and mass mixing ratios for dates (defined by solar
longitude, _L_ _s_ ) in months 5 - 10 (months being defined as covering 30° of _L_ _s_ in
the MCD) in the ”warm” scenario of the MCD, as well as the cumulative value
of optical depth, _τ_ est _._, from the surface to 100 km as derived from the monthly
mean dust column visible optical depth from the MCD at the Curiosity landing
site, using the mass mixing ratio method.
As can be seen in Fig. 1, while the effective radius of the dust is fairly
constant on some dates up to the thickest part of the atmosphere, this is not
always the case. There will thus be wavelength-dependent effects on the optical
depths that change with height. Currently, this is reserved for future work.


**3.4** **Slant path calculation**


This paper considers two methods to calculate the slant path optical depth
from the vertical profiles we extract from the MCD. We will show below that
the results obtained using these two methods are quite comparable.


**3.4.1** **Through air-mass scaling**


First, we can simply make the approximation that the normal to slant-path
optical depths are related by the air mass factor. This ratio is given by Eq. 13,
where _θ_ corresponds to the slant angle:


1
(13)
cos( _θ_ ) _[.]_


This approximation is valid for angles of _θ_ that are not too large ([22]). Note
that we define slant angle as the angle the transmitter (e.g. the satellite) makes
with the zenith directly overhead the ground station.


**3.4.2** **Through optical depth profile parametrisation**


The (cumulative) vertical optical depth profiles that we have obtained, as described in Sect. 3.3, can also be used to calculate optical depths along a slant
path, as illustrated in Fig. 2. Our method consists of the following: _n_ threedimensional spatial coordinates are calculated along a path from the ground
station to the transmitter. At each altitude, the slant path intersects a specific
vertical profile of optical depth, as calculated using the dust mass mixing ratio
method described above. In Fig. 2 these points are indicated by “profile 1”,
“profile 2”, “profile 3”, etc. At the altitude where the link intercepts the profile
we take the vertical resolution used to calculate _dτ_ for that profile and scale it
using the correction factor in Eq. 13, then recalculate _dτ_ _i_ for that part of the
link path based on the longer, slant increment resolution. We then sum all the
values of _dτ_ _i_ to calculate an estimated slant optical depth, _τ_ est _._ :



_τ_ est _._ =



_n_
� _dτ_ _i_ _._ (14)


_i_ =0



_75th International Astronautical Congress (IAC), Milan, Italy, October 2024_


9





Profile 1 Profile 2 Profile 3 Slant profile


















|Col1|Slant profile|Col3|
|---|---|---|
|𝑧|||
|𝑧||𝜏𝑒𝑠𝑡.|



Figure 2: Illustration of the algorithm in Eq. 14 used to calculate optical depths
along slant paths through the atmosphere using the MCD data.

## **4 Scenarios**


The scenarios considered in this study were developed after a comprehensive
assessment of both past and current Mars missions, paired with a forwardthinking consideration of the unique obstacles that a human settlement on the
planet may encounter.
Having in mind the needs of future missions and human settlements on Mars,
the definition of scenarios has been divided into two categories: atmospheric dust
and operational scenarios. The atmospheric dust scenarios explore the impact of
different dust concentrations on optical communications capabilities considering
a satellite transmitting to a fixed ground station. The operational scenarios
consider different configurations of transmitter and receiver for a single, dusty
scenario.


**4.1** **Atmospheric dust scenarios**


Atmospheric dust scenario results are determined for monthly averages of months
5 - 10 for the entire surface of Mars. Months 5 - 10 are chosen to cover the relatively clean northern summer to autumn months (5 - 7) and the dustier northern
winter months (8 - 10), thus giving a representation of a variety of conditions
on Mars.
Values of monthly mean dust column visible optical depth (here labelled _τ_ 0,
to specify the vertical column value) are extracted for a grid of 3.75 _[◦]_ latitude
_×_ 5.625 _[◦]_ longitude cells (the resolution of the MCD). We then calculated the
maximum possible slant angle before the link margin (eq. 7) falls below 3
dB for _τ_ est _._ calculated using the correction in eq. 13. The results consider a
configuration where a satellite (transmitter) with an orbit altitude of 350 km
above the Martian aeroid sends optical data to a ground station (receiver) on
the surface of Mars.

We also calculate statistics regarding how frequently the link margin of 3 dB
is exceeded, both spatially across the planet (see Fig. 5) and in time for specific
sites of interest (see Fig. 6). The specific sites considered were:
(1) the Phoenix landing site (68.2188 _[◦]_ N, 125.7492 _[◦]_ W, Green Valley, Vastitas
Borealis), as it lies in the northern polar region and provides an example of a
site in a relatively clean (non-dusty) region of Mars,


_75th International Astronautical Congress (IAC), Milan, Italy, October 2024_


10


(2) the Hellas Planitia (42.4 _[◦]_ S, 70.5 _[◦]_ E), a plain within the large Hellas impact
crater which is associated with consistently high dust concentrations throughout
the year,
(3) the Curiosity landing site (4.5895 _[◦]_ S, 137.4417 _[◦]_ E, Bradbury Landing, Gale
crater) as it lies on the boundary between the dusty northern plains and the
southern highlands.
The two different atmospheric scenarios analysed in this paper differ by their
dust conditions. The dust condition characteristics are represented in the MCD
through the “climatology” and “warm” scenarios described below.


1. **Climatology:** the dust distributions on the Mars PCM are reconstructed
from observations from Mars years 24 - 35, resulting in a ”standard year”
climatology (i.e. no planet-encircling global dust storm). This scenario is
for average solar EUV conditions.


2. **Warm:** this corresponds to ”dusty atmosphere” conditions where dust
opacity at a given location is set to the maximum observed and further
increased by 50%, except during a global dust storm. This scenario also
assumes a thermosphere under maximum solar EUV conditions.


The MCD also offers a “global dust storm” scenario, but this was not considered in this study. The dust optical depths are generally so large in this
scenario that the link margin threshold is never met across almost the entire
planet, even when the satellite is at zenith. Alternative possibilities for optical
communications under such extreme conditions could be an interesting topic for
future research.


**4.2** **Operational scenarios**


The operational scenarios include different possibilities for links between a ground
station on the Martian surface and transmitters flying overhead at different altitudes. This is done to observe the performance of the link in three possible
mission scenarios, conveniently spaced in altitude.
We apply the two slant path models described in Sect. 3.4 to calculate _τ_
at each slant angle. In the case of the air-mass scaling model (Sect. 3.4.1),
we calculate the initial vertical column value of _τ_ 0 at the altitude considered in
each scenario by applying the optical depth profile parameterisation described
in Sect. 3.3 to the entire atmospheric profile and then sum only the increments
of _dτ_ up to the altitude of the transmitter, to get the column optical depth for
the dust from the ground station to the transmitter at zenith.
In the case of the optical depth profile parameterisation of the slant path
(3.4.2), the increments of _dτ_ are calculated as the link intercepts each profile.


**4.2.1** **Satellite to ground**


Sun-synchronous orbits with heights between 300 and 400 km have been used
in different missions such as Mars Global Surveyor (MGS), Mars Odyssey, and
Mars Reconnaissance Orbiter (MRO). In this orbit type, the orbital plane precesses with nearly the same period as the planet’s solar orbit which can be
beneficial when the instruments onboard the satellite depend on a certain angle
of solar illumination on the surface [23].


_75th International Astronautical Congress (IAC), Milan, Italy, October 2024_


11


Foreseeing the need of high throughput to download data from instruments
onboard satellites in Martian orbits, an architecture using optical communications can be considered. In this scenario, the optical link is set between the
surface of Mars and a satellite orbiting the planet in a sun-synchronous orbit
(SSO) with an altitude of 350 km above the Mars aeroid where the satellite
passes directly over the ground station on the surface of Mars during its orbit.


**4.2.2** **Balloon to ground**


High-altitude balloons could be utilised for optical communications on Mars, as
they are capable of flying above the densest part of the atmosphere and a large
fraction of the depth of a relatively dusty atmosphere, reducing attenuation in
the link budget. The concept of using a balloon to act as a rely between a ground
station and a satellite on Mars was explored in [9]. In this paper we consider the
scenario of a ground station receiving from a balloon operating at 18 km above
the Mars areoid, identified in [9] as being an equivalent operating altitude (in
terms of atmospheric density) to the maximum altitude of stratospheric balloons
on Earth.


**4.2.3** **Helicopter to ground**


NASA’s Ingenuity Mars helicopter demonstrated the feasibility of helicopters
as a platform for planetary exploration, by operating in the extreme conditions
of the Martian atmosphere (low density, higher radiation environment, limited
power supply, etc.) and even performing operational flights as a scout for the
Perseverance rover ([24]). In a typical flight on Mars, Ingenuity would reach a
height of 10 metres travelling a horizontal distance of a few hundred metres. On
the 5th of October 2023, Ingenuity achieved its maximum height of 24 metres

[25].
The values reached by Ingenuity serve as a reference for feasibility considerations in future missions to Mars. In this study, we consider a helicopter
travelling at 10 metres altitude, to measure the performance of the FSO link
with a moving object in the densest part of the atmosphere.

## **5 Results and discussion**


This section includes the results obtained for the different scenarios previously
defined in Sect. 4. Table 2 includes the values for the common parameters when
calculating the link budget for the different configurations, with the exception
of the receiver and transmitter efficiencies that were both set to 0.8.


Table 2: Common parameters for the link budget scenarios.
Parameter Value

Wavelength 1550 _µ_ m
Receiver antenna diameter 800 mm

Transmitter beam divergence 380 _µ_ rad
Transmitted power 200 mW
Required power -35.5 dBm


_75th International Astronautical Congress (IAC), Milan, Italy, October 2024_


12


For the receiver part of the system, we use values from the Optical Ground
Station (OGS) at a TNO location in The Hague, Netherlands. We use the
receiver antenna diameter for this OGS (800 mm) from [26]. Small satellite
requirements were considered for the transmitter. This is reflected in the relatively low transmitted power of 200 mW set for the experiments as well as the
transmitted beam divergence, inspired by the corresponding on-orbit value on
the TBIRD laser communications (a CubeSat based mission) [1].


**5.1** **Atmospheric dust scenarios**


In Figs. 3 and 4 (left columns) we show the monthly mean dust column optical
depth ( _τ_ 0 ) as retrieved from the MCD, for the “climatology” (Fig. 3) and
“warm” scenarios (Fig. 4). In the right columns of the corresponding figures
we show the maximum slant angles achieved by a satellite in SSO transmitting
to a ground station located at each grid cell on the map ( _θ_ max ).
The maximum slant angle is calculated as angle beyond which the link margin exceeds a maximum permissible value of 3 dB, calculated using the air-mass
model described in Sect. 3.4.1. A maximum slant path angle close to 0 _[◦]_ implies
that the optical link budget can only be closed when the satellite is directly
over the ground station (i.e. at zenith). Maximum slant path angles closer to
90 _[◦]_ imply that optical transmission is feasible even when passing through the
thickest possible atmosphere, owing to the low dust optical depths in a certain
region and month.
In both scenarios it is possible to distinguish areas of high dust optical depth
that align with regions with depressions in the terrain [27] where the dust could
be accumulating. During the “climatology” scenario, optical communications
are possible across the entire planet, albeit with variations in _θ_ max .
In the “warm” scenario the values of dust optical depth are typically higher
than in the “climatology” scenario. The white grid cells in Fig. 4 indicate
regions in which the link budget cannot be closed even with a satellite at zenith,
making FSO communications impossible at that location in that month. This
situation primarily occurs during the winter months in the northern plains when
the dust concentration is highest, as well as in Hellas Planitia throughout the

year.
In the polar regions, there is a seasonal shift for both the “climatology” and
“warm” scenarios but the optical depth remains low throughout the year. In
the northern lowlands, dust tends to build up over the course of the 6 months
considered, as the northern hemisphere transitions from summer to winter. In
both scenarios, the mountainous Tharsis Rise region remains largely free of dust
and consequentially the link margin remains low, allowing for relatively large
_θ_ max .
Figs. 5 and 6 present the information from the maps shown in Figs. 3 and 4
in the form of frequency distributions for the entire planet and at specific sites
of interest, respectively, over an entire year (considering only _τ_ at zenith, _τ_ 0 ).
The _τ_ 0 distributions correlate well with the link margin values throughout the
year, save for the additional (small) effect of the altitude of the ground station
causing an additional variation of the FSO path loss (Eq. 8).
When _τ_ 0 is low, the received power calculated in the link budget is relatively
high, resulting in link margins over the 3 dB threshold. These margins indicate
that optical communications are feasible. However, when _τ_ 0 increases, the re

_75th International Astronautical Congress (IAC), Milan, Italy, October 2024_


13


ceived power becomes attenuated and the margins fall below the threshold for
feasible communications.

In Fig. 5 the differences in the dust attenuations between the “climatology”
and “warm” scenarios are readily apparent. However this difference only has
a significant impact on link margin in the autumn and winter months of the
northern hemisphere (approximately months 8 - 12 and month 1). In other
months, almost all locations on Mars have margins above the threshold at zenith.
However, the difference between the two scenarios is more apparent in other
months when considering slant paths, as in Figs. 3 and 4.
Fig. 6 shows the frequency of _τ_ 0 and link margin values per day throughout
an entire year for the “climatology” and “warm” scenarios for the Phoenix and
Curiosity landing sites and for a site in Hellas Planitia. The relatively clean
atmosphere at the Phoenix landing site leads to lower _τ_ 0 and thus a higher
received power, with successful link budget closure throughout the year, even in
the “warm” scenario. In the Curiosity and Hellas Planitia sites the frequency of
days with insufficient link margins at zenith are less distinct, even though the
Hellas Planitia is dustier, as margin values at the Curiosity landing site are still
below the threshold. The number of days (out of 360 total solar days) with link
margins below 3 dB for each site are given in Table 3.


Table 3: Total number of days with link margins at zenith below the threshold
of 3 dB.

**Site** **Scenario** **Total days**
Phoenix Climatology 0
Phoenix Warm 5

Curiosity Climatology 10
Curiosity Warm 184
Hellas Planitia Climatology 29
Hellas Planitia Warm 260


**5.2** **Operational scenarios**


The results obtained for the scenarios described in Sect. 4 are included in

Fig. 7. The three scenarios for satellite, balloon, and helicopter were calculated
considering the “warm” MCD scenario for both the air-mass model (Sect. 3.4.1)
and the optical depth profile parameterisation model (Sect. 3.4.2). The link
lengths for the satellite and balloon scenarios are extended vs. their height
above the aeroid to account for the altitude of the Curiosity site (4.5 km below
aeroid).
Fig. 7 shows both slant optical depth ( _τ_ ) and received power ( _P_ _r_ ) for each
of the three operational scenarios with a link between the transmitter and a
ground station at the Curiosity landing site. As the slant angle ( _θ_ ) increases, _τ_
increases as the link travels further through the densest part of the atmosphere
(which extends up to around 40 km following our parameterisation based on the
dust mass mixing ratio, as can be seen in Fig. 1). This leads to a consequent
decrease in _P_ _r_ . This trend is the same in all three scenarios, with only the
magnitude of losses varying significantly.
The curves obtained for the optical depth profile parameterisation in Fig.
7 are less smooth compared to those for the air-mass model for all operational


_75th International Astronautical Congress (IAC), Milan, Italy, October 2024_


14


scenarios. This is likely because of the variations in the dust mass mixing ratio
with altitude (see Fig. 1), while the air-mass model depends on the smoothly
varying cos( _θ_ ).
The results obtained for the link analyses made for each of the operational
scenarios are provided in Tables 5, 6, and 7. These tables list the gains, losses,
and outputs for the satellite, balloon, and helicopter to ground station links,
respectively.


Table 4: Altitude above aeroid and surface as defned for each sceni ario.

Scenario Altitude
Satellite to Ground Station 350 km (adj. to 354.5 km)
Balloon to Ground Station 18 km (adj. to 22.5 km)
Helicopter to Ground Station 10 m

     - adj. = adjusted


Table 5: Link analysis results for the satellite to ground scenario considering
a slant angle equal to zero.

**Parameter** **dB — dBm**

_**Gains**_

Transmitter gain 77.4
Receiver gain 124.2
_**Losses**_

Transmitter efficiency 0.8
Atmospheric transmission loss 7.2
Free space loss 249.2
Receiver efficiency 0.8
_**Outputs**_
Received power -33.7
Margin 1.8


Table 6: Link analysis results for the balloon to ground scenario considering a
slant angle equal to zero.

**Parameter** **dB — dBm**

_**Gains**_

Transmitter gain 77.4
Receiver gain 124.2
_**Losses**_

Transmitter efficiency 0.8
Atmospheric transmission loss 3.6
Free space loss 225.2
Receiver efficiency 0.8
_**Outputs**_
Received power -6.1
Margin 29.4


_75th International Astronautical Congress (IAC), Milan, Italy, October 2024_


15


Table 7: Link analysis results for helicopter to ground scenario considering a
slant angle equal to zero.

**Parameter** **dB — dBm**

_**Gains**_

Transmitter gain 77.4
Receiver gain 124.2
_**Losses**_

Transmitter efficiency 0.8
Atmospheric transmission loss 1.7e-3
Free space loss 158.2
Receiver efficiency 0.8
_**Outputs**_
Received power 64.5
Margin 100.0

## **6 Conclusions**


In this paper we investigated the feasibility of FSO laser communications on
Mars using a laser at 1.55 _µ_ m and assuming different dust and operational
scenarios.

Due to the negligible impact of the atmosphere itself on the total transmission, we focused on the dominant effect of the dust optical depths on the link
losses. We also neglected the impact of clouds and other hydrometeors.
We presented an algorithm to estimate the vertical optical depth profile
based on vertical profiles of the dust mass mixing ratio from the MCD. This
model enables an alternative estimate of the optical depth expected along a
slant path. Although we did not take into account the changes in optical depth
expected from the changing particle size distributions with altitude, we compared our results with a simple air-mass-based estimate finding similar results.
We use the direction-dependent optical depth models to analyse communication
links to transmitters at three different altitudes and at different slant angles.
We conclude that global dust storms (as in the “dust storm” scenario of
the MCD) are characterised by extremely high opacity which does not allow
for optical link closure. In the case of dusty conditions (the “warm” scenario),
the optical links are still sometimes significantly degraded making large areas of
the planet unfeasible for FSO communications. During the cleaner conditions
predicted by the “climatology” scenario, as well as during the cleaner months
of the “warm” scenario, optical links are feasible across most of the planet.
Our results show that site selection is a key consideration for the deployment of FSO communications on Mars. Sites such as Hellas Planitia, which
accumulate high dust concentrations throughout the year are particularly unsuitable for an optical link. However, even the Curiosity landing site suffers
from significant degradation in link margin during dusty conditions. Therefore,
the less dusty high altitude or polar regions of Mars would prove more suitable
for siting a ground station. However, for the context of a future Mars mission
it is important to highlight that even in these less dusty regions the link margin
would still fall short of the threshold during a global dust storm. Therefore, it


_75th International Astronautical Congress (IAC), Milan, Italy, October 2024_


16


Figure 3: Results for the “climatology” scenario from months 5-10. _Left panel:_
MCD monthly mean dust column visible optical depth above the surface ( _τ_ 0 ).
_Right panel:_ Maximum slant angle allowed between ground station and satellite
assuming a minimum acceptable margin of 3 dB ( _θ_ _max_ ), calculated using the
air mass scaling model (Sect. 3.4.1). The Hellas Planitia and the Phoenix and
Curiosity landing sites are marked on the map.


_75th International Astronautical Congress (IAC), Milan, Italy, October 2024_


17


Figure 4: Results for the “warm” scenario from months 5-10. _Left panel:_ MCD
monthly mean dust column visible optical depth above surface ( _τ_ 0 ). _Right panel:_
Maximum slant angle allowed between ground station and satellite assuming
a minimum acceptable margin of 3 dB ( _θ_ _max_ ), calculated using the air mass
scaling model (Sect. 3.4.1. White cells indicate areas where the link margin is
exceeded even when the satellite is directly overhead (i.e., _θ_ = 0 _[◦]_ ). The Hellas
Planitia and the Phoenix and Curiosity landing sites are marked on the map.


_75th International Astronautical Congress (IAC), Milan, Italy, October 2024_


18


Figure 5: Frequency distributions of monthly mean dust column visible optical
depth above surface, _τ_ 0, (left) and link margin (right), including both the “climatology” (blue) and “warm” (orange) scenarios. The red dashed line marks
the threshold of 3 dB margin on the link budget needed to allow communications between transmitter and receiver.


_75th International Astronautical Congress (IAC), Milan, Italy, October 2024_


19


Figure 6: Frequency distributions of daily mean dust column visible optical
depth above surface, _τ_ 0, (left) and link margin (right) for the Phoenix (top
panels) and Curiosity (middle panels) landing sites, and Hellas Planitia (bottom
panels) for one year duration. The results are given for both the “climatology”
(blue) and “warm” (orange) scenarios. The red dashed line marks the threshold
of 3 dB margin on the link budget needed to allow communications between
transmitter and receiver.


Figure 7: Optical depth (top panels) and received power (bottom panels) versus
slant range for month 7, _L_ _s_ = 270, and local solar time 12h at the Curiosity
landing site in the “warm” scenario. Left to right panels show the satellite to
ground station (GS), balloon to GS, and helicopter to GS scenarios. The values
at zenith correspond to the _τ_ and _P_ _rx_ calculations using the vertical monthly
mean dust column visible optical depth above the surface as retrieved from the
MCD ( _τ_ 0 ; dashed line). Different curves indicate the results obtained using
the air-mass model (blue) and the optical depth profile parametrisation model
(orange) for calculations of _τ_ along a slant path (see 3.4).


_75th International Astronautical Congress (IAC), Milan, Italy, October 2024_


20


would be necessary to have a robust communications fallback in case of a global
storm such as radio communications or local data storage for transmission when
conditions improve. High altitude relay stations operating above the dust would
also be interesting to consider.
In future work we intend to improve the characterization of the dust optical depth as a function of altitude and slant angle by accounting for variations
in dust effective radius with altitude. Transmission modeling as a function of
wavelength is also needed in order to select optimal laser wavelengths and obtain more precise optical depth data. Inclusion of a wider range of conditions
at the surface and in the atmosphere (haze, fog and clouds, as well as global
dust storms), and other important factors such as sky radiance levels and jitter
motions would also be important to obtain a complete picture of FSO communication on Mars. Finally, an accurate understanding of the atmospheric losses
on the link budget will allow for an optimization of the design requirements for
the optical laser communication terminals needed at the ground station and in
orbit.

## **Acknowledgements**


The MCD database is developed at Laboratoire de M´et´eorologie Dynamique du
CNRS (Paris, France) in collaboration with LATMOS (Paris, France), the Open
University (UK), the Oxford University (UK) and the Instituto de Astrof´ısica
de Andalucia (Spain) with support from the European Space Agency (ESA)
and the Centre National d’Etudes Spatiales (CNES).

## **References**


[1] K. Riesing et al. _Operations and Results from the 200 Gbps TBIRD Laser_
_Communication Mission_ . Tech. rep. 37th Annual Small Satellite Conference, 2023.


[2] Don M. Boroson et al. “Oaverview and results of the Lunar Laser Communication Demonstration”. In: _SPIE_ (Mar. 2014). Ed. by Hamid Hemmati
and Don M. Boroson. issn: 0277-786X. doi: `[https://doi.org/10.1117/](https://doi.org/https://doi.org/10.1117/12.2045508)`

`[12.2045508](https://doi.org/https://doi.org/10.1117/12.2045508)` .


[3] B. S. Robinson et al. “Laser communications for human space exploration
in cislunar space: ILLUMA-T and O2O”. In: _Free-Space Laser Communi-_
_cation and Atmospheric Propagation XXX_ . Ed. by Hamid Hemmati and
Don M. Boroson. Vol. 10524. International Society for Optics and Photonics. SPIE, 2018, 105240S. doi: `[10.1117/12.2291128](https://doi.org/10.1117/12.2291128)` . url: `[https:](https://doi.org/10.1117/12.2291128)`
`[//doi.org/10.1117/12.2291128](https://doi.org/10.1117/12.2291128)` .


[4] David J. Israel, Bernard L. Edwards, and John W. Staren. “Laser Communications Relay Demonstration (LCRD) update and the path towards
optical relay operations”. In: _SPIE_ (Mar. 2017). doi: `[10.1109/AERO.](https://doi.org/10.1109/AERO.2017.7943819)`

`[2017.7943819](https://doi.org/10.1109/AERO.2017.7943819)` .


[5] Abhijit Biswas et al. “Status of NASA’s deep space optical communication
technology demonstration”. In: _SPIE_ (Nov. 2017). doi: `[10.1109/ICSOS.](https://doi.org/10.1109/ICSOS.2017.8357206)`

`[2017.8357206](https://doi.org/10.1109/ICSOS.2017.8357206)` .


_75th International Astronautical Congress (IAC), Milan, Italy, October 2024_


21


[6] Donald L. Sipes. _Mars to Earth optical communication link for the pro-_
_posed Mars Sample Return Mission Roving Vehicle_ . Tech. rep. NASA/JPL,
1986. doi: `[10.1117/12.961040](https://doi.org/10.1117/12.961040)` .


[7] J. Annis. “The Atmosphere of Mars and Optical Communications”. In:
_TDA Progress Report 42-91_ (1987).


[8] Stephanie L. Booth and Robert M. Manning. _Optical Communication_
_Link Assessment Utilizing a Modulated Retro-Reflector on Mars_ . Tech.
rep. NASA, 2018.


[9] Zachary Rowland and Eva Fern´andez-Rodr´ıguez. “Feasibility assessment
of optical communications between ground and satellite on Mars through
the simulation of atmospheric effects on signal quality leading to a proposal for a new communications network architecture during extreme
weather”. In: Sept. 2022.


[10] Peter H. Smith and Mark Lemmon. “Opacity of the Martian atmosphere
measured by the Imager for Mars Pathfinder”. In: _Journal of Geophysical_
_Research: Planets_ 104.E4 (Apr. 1999), pp. 8975–8985. issn: 0148-0227.
doi: `[10.1029/1998JE900017](https://doi.org/10.1029/1998JE900017)` .


[11] Philip B. James et al. “Global imaging of Mars by Hubble space telescope
during the 1995 opposition”. In: 101.E8 (Aug. 1996), pp. 18883–18890.
doi: `[10.1029/96JE01605](https://doi.org/10.1029/96JE01605)` .


[12] E. Millour et al. “The Mars Climate Database (Version 6.1)”. In: _Euro-_
_planet Science Congress_ (Sept. 2022). doi: `[https://doi.org/10.5194/](https://doi.org/https://doi.org/10.5194/epsc2022-786)`
`[epsc2022-786](https://doi.org/https://doi.org/10.5194/epsc2022-786)` .


[13] Arizona State University. _What is TES?_ `[http://tes.asu.edu/about/](http://tes.asu.edu/about/index.html)`
`[index.html](http://tes.asu.edu/about/index.html)` . [Online; accessed 29-August-2024].


[14] Christensen Research Group. _THEMIS_ . `[https : / / christensen . asu .](https://christensen.asu.edu/instrument/themis/)`
`[edu/instrument/themis/](https://christensen.asu.edu/instrument/themis/)` . [Online; accessed 29-August-2024].


[15] Baptiste Chide et al. “An acoustic investigation of the near-surface turbulence on Mars”. In: _The Journal of the Acoustical Society of America_ 155.1
(Jan. 2024), pp. 420–435. issn: 0001-4966. doi: `[10.1121/10.0024347](https://doi.org/10.1121/10.0024347)` .


[16] Larry C. Andrews and Ronald L. Phillips. _Laser beam propagation through_
_random media_ . SPIE Press, 2006, p. 782. isbn: 0819459488.


[17] Zhaopeng Wu et al. “Large Eddy Simulations of the Dusty Martian Convective Boundary Layer With MarsWRF”. In: _Journal of Geophysical_
_Research: Planets_ 126.9 (Sept. 2021). issn: 2169-9100. doi: `[10.1029/](https://doi.org/10.1029/2020JE006752)`

`[2020JE006752](https://doi.org/10.1029/2020JE006752)` .


[18] Christian Ho, Nasser Golshan, and Arvydas Kliore. _Radio Wave Propa-_
_gation Handbook for Communication on and Around Mars_ . NASA JPL,
2002.


[19] A. Petrosyan et al. “The Martian Atmospheric Boundary Layer”. In: _Re-_
_views of Geophysics_ 49.3 (Sept. 2011). issn: 1944-9208. doi: `[10.1029/](https://doi.org/10.1029/2010RG000351)`

`[2010RG000351](https://doi.org/10.1029/2010RG000351)` .


_75th International Astronautical Congress (IAC), Milan, Italy, October 2024_


22


[20] M. T. Lemmon et al. “Large Dust Aerosol Sizes Seen During the 2018
Martian Global Dust Event by the Curiosity Rover”. In: _Geophysical Re-_
_search Letters_ 46.16 (2019), pp. 9448–9456. doi: `[https : / / doi. org /](https://doi.org/https://doi.org/10.1029/2019GL084407)`
`[10.1029/2019GL084407](https://doi.org/https://doi.org/10.1029/2019GL084407)` . eprint: `[https://agupubs.onlinelibrary.](https://agupubs.onlinelibrary.wiley.com/doi/pdf/10.1029/2019GL084407)`
`[wiley.com/doi/pdf/10.1029/2019GL084407](https://agupubs.onlinelibrary.wiley.com/doi/pdf/10.1029/2019GL084407)` . url: `[https://agupubs.](https://agupubs.onlinelibrary.wiley.com/doi/abs/10.1029/2019GL084407)`
`[onlinelibrary.wiley.com/doi/abs/10.1029/2019GL084407](https://agupubs.onlinelibrary.wiley.com/doi/abs/10.1029/2019GL084407)` .


[21] Forget, F. “The present and past climates of planet Mars”. In: _EPJ Web_
_of Conferences_ 1 (2009), pp. 235–248. doi: `[10.1140/epjconf/e2009-](https://doi.org/10.1140/epjconf/e2009-0924-9)`
`[0924-9](https://doi.org/10.1140/epjconf/e2009-0924-9)` . url: `[https://doi.org/10.1140/epjconf/e2009-0924-9](https://doi.org/10.1140/epjconf/e2009-0924-9)` .


[22] N. Nijegorodov and P.V.C. Luhanga. “Air mass: Analytical and empirical
treatment; an improved formula for air mass”. In: _Renewable Energy_ 7.1
(1996), pp. 57–65. issn: 0960-1481. doi: `[https://doi.org/10.1016/](https://doi.org/https://doi.org/10.1016/0960-1481(95)00111-5)`
`[0960 - 1481(95 ) 00111 - 5](https://doi.org/https://doi.org/10.1016/0960-1481(95)00111-5)` . url: `[https : / / www . sciencedirect . com /](https://www.sciencedirect.com/science/article/pii/0960148195001115)`
`[science/article/pii/0960148195001115](https://www.sciencedirect.com/science/article/pii/0960148195001115)` .


[23] NASA. _Chapter 5: Planetary Orbits_ . `[https : / / science . nasa . gov /](https://science.nasa.gov/learn/basics-of-space-flight/chapter5-1/)`
`[learn/basics-of-space-flight/chapter5-1/](https://science.nasa.gov/learn/basics-of-space-flight/chapter5-1/)` . Accessed on June 27,
2024.


[24] NASA. _NASA’s Ingenuity Helicopter to Begin New Demonstration Phase_ .
```
   https://science.nasa.gov/missions/mars- 2020- perseverance/
```

`[nasas-ingenuity-helicopter-to-begin-new-demonstration-phase/](https://science.nasa.gov/missions/mars-2020-perseverance/nasas-ingenuity-helicopter-to-begin-new-demonstration-phase/)` .
Accessed on October 5, 2024.


[25] NASA. _Ingenuity Mars Helicopter_ . `[https://science.nasa.gov/mission/](https://science.nasa.gov/mission/mars-2020-perseverance/ingenuity-mars-helicopter/)`
`[mars-2020-perseverance/ingenuity-mars-helicopter/](https://science.nasa.gov/mission/mars-2020-perseverance/ingenuity-mars-helicopter/)` . Accessed on
June 27, 2024.


[26] Rudolf Saathof et al. “In orbit demonstration plans for an optical satellite
link between a CubeSat and a ground terminal at TNO”. In: Mar. 2021,
p. 6. doi: `[10.1117/12.2583381](https://doi.org/10.1117/12.2583381)` .


[27] F. Crameri. _Mars Topography_ . `[https://s-ink.org/mars-topography](https://s-ink.org/mars-topography)` .

[Online; accessed 19-September-2024].


_75th International Astronautical Congress (IAC), Milan, Italy, October 2024_


