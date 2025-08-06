_Article_
# **Theoretical Limits of Star Sensor Accuracy†**


**Marcio A. A. Fialho** **[1,†,]** ***** **and Daniele Mortari** **[2]**


1 INPE - National Institute for Space Research, Av. dos Astronautas, 1758. São José dos Campos, Brazil;
marcio.fialho@inpe.br
2 Texas A&M University, College Station, TX, USA; mortari@tamu.edu
***** Correspondence: marcio.fialho@inpe.br; Tel.: +55-12-3208-6145

 - This paper is a revised version of the work previously published in [1] as a doctorate thesis chapter.


Received: date; Accepted: date; Published: date


**Abstract:** To achieve mass, power, and cost reduction, there is a trend to reduce the volume of many
instruments aboard spacecraft, especially for small spacecraft (cubesats or nanosats) with very limited
mass, volume and power budgets. With the current trend of miniaturizing spacecraft instruments one
could naturally ask if is there a physical limit to this process for star sensors. This paper shows that
there is a fundamental limit on star sensor accuracy, which depends on stellar distribution, star sensor
dimensions and exposure time. An estimate of such limit is given for our location in the galaxy.


**Keywords:** star sensors; star trackers; attitude sensors; stellar distribution; photometry; astrometry; star
catalogs; fundamental limits


**1. Introduction**


Many progresses in a variety of fields in science and technology could be accomplished thanks to the
miniaturization obtained in microelectronics in the recent decades. One of the most remarkable examples is
the prediction by Gordon Moore that the computational power would increase exponentially, an empirical
observation that became known as Moore’s law [ 2 – 5 ]. Yet, this rate of improvement is not expected to last
forever. Eventually a fundamental limit will be reached when the size of transistors reaches atomic scales.
Likewise, in other fields of science and technology, fundamental limits to miniaturization and performance
improvements are often found. For instance, in the field of telecommunications, there is a theoretical
minimum amount of energy that must be spent to transmit a bit in a digital message from one point to
another within a given time interval, being this quantity closely related to Planck’s constant [ 6 ]. Hence, it
is natural to ponder whether there is a fundamental limit to the accuracy attainable by star sensors, given
constraints such as the _volume_ in space it occupies, the length of _time_ available for observations, and the
distribution and brightness of stars around it.
An attitude sensor is any instrument used aboard spacecraft to provide data to estimate its orientation
in space (attitude). Many spacecraft need to have an accurate knowledge of their attitude in order to
accomplish their mission goals (e.g., point cameras/telescopes, communication antennas, thrusters, etc.).
In order to do so, they use a variety of attitude sensors, such as sun and horizon sensors, magnetometers,
and star sensors (specifically, _star scanners_ for spinning spacecraft and _star trackers_ for three-axis stabilized
spacecraft) [ 7, 8 ]. Star trackers (STRs) are among the most accurate attitude sensors available for spacecraft
use, by providing absolute triaxial attitude measurements with errors typically in the order of few
arc-seconds or less [ 9, 10 ]. These sensors are in essence computerized optical cameras with the appropriate
software for star extraction, star identification, and attitude determination. Reference [ 11 ] provides a good
explanation on how star trackers work.
The purpose of this study is to present an estimate for the ultimate limits for attitude determination
from stars, imposed by fundamental laws of Physics, i.e., limits that cannot be overcome by technology


2 of 24


improvements, for our location in our galaxy. These estimates are useful as a basis for assessing real star
sensors as to their potential for improvements through technology advancements. We will not discuss in
this work practical limitations faced by existing, real world star sensors, such as readout noise, non-ideal
point spread function (PSF) in centroiding, and distortions introduced by the optics, since these limitations
have already been well covered by existing literature [ 12 – 14 ]. Even though our discussion will focus on an
idealized star tracker, the limits derived here are also applicable to star scanners and any other possible
future type of star sensor, regardless of the technology employed.
This work is organized as follows: Section 2 describes the methodology used, Section 3 presents and
discusses the results, Section 4 describes how the model adopted here could be improved, and Section 5
concludes this paper.


**2. Methodology and Model Description**


The star sensor model analyzed in this work is an ideal _spherical star tracker_, capable of measuring the
direction and energy of every photon incident on its surface. This ideal STR is able to observe stars from
any direction, that is, it has a field of view of 4 _π_ sr. The knowledge on the incoming direction of photons
in this model is limited only by diffraction at the star tracker aperture, assumed to be circular with the
same radius of the STR itself. In other words, it is assumed that the STR aperture is given by the projection
of the STR body on a plane perpendicular to the direction of incoming photons. Fig. 1 provides a sketch of
the STR model adopted in this work. In this model, the accuracy of the centroids of each star is limited
only by diffraction and shot noise. These effects depend only on the STR aperture, stellar spectra, and
integration time (exposure time). This ideal STR is completely black, as it absorbs every photon impinging
on it. Sections 2.1 and 2.2 provide more details on the assumptions adopted in this model.


**Figure 1.** Ideal star tracker (STR) model with stars on the background. To aid visualization, unrealistically
represented by a gray sphere here.


_2.1. Basic assumptions_


The following basic assumptions were made:


1. the star tracker has a spherical shape with a diameter _D_ ;
2. it is able to detect _every_ photon of stellar origin impinging on its surface;
3. it is capable of registering the incoming direction and energy of every detected photon with an
accuracy limited only by Heisenberg’s Uncertainty Principle;
4. only photons detected during a period of length _t_ – the exposure or integration time – are considered
for attitude determination;


3 of 24


5. it is at absolute zero temperature;
6. the coordinates of the stars in an inertial reference frame with origin in the star tracker are known
with absolute precision;
7. an unbiased optimal estimator is used to determine the star sensor attitude, and computations are
performed with infinite precision;
8. measurements obtained with this ideal STR are not merged with external measurements;


Assumption 2 implies that the STR field of view is 4 _π_ sr, in other words, it is capable of observing the
whole celestial sphere simultaneously, a fact that coupled to its spherical shape, implies that the accuracy
of this ideal STR _does not depend on its attitude_ .
Assumption 3 and the fact that _every_ photon is detected implies that the optics are ideal: 100%
transmission, with no _defocusing_ and _blurring_, except for the blurring dictated by diffraction.
Assumption 5 means there is no noise of thermal origin within the star tracker.
Assumptions 4 and 8 limit the number of photons that will be observed by the ideal STR. If exposure
time were not constrained, it would be possible to get attitude measurement uncertainty as low as desired,
just by increasing the exposure time. In addition, this model does not consider the possibility of combining
current observations with previous observations to improve accuracy. Assumption 4 also implies that the
STR is able to measure just photons and no other particles [1] .
Assumption 6 implies that the star catalog is perfect and that all corrections needed to bring the
coordinates, brightness and colors from the star catalog reference frame origin to the STR location
(corrections for stellar aberration, parallax, and redshift/blueshift) are performed with no errors.
Assumption 8 expresses the goal of obtaining a lower bound on attitude error for a single star
tracker used in isolation. If measurements from multiple sensors were permitted to be merged, a
significant improvement in attitude measurement accuracy would become possible. For example, by
interferometrically combining measurements from a small number of STRs mounted in a rigid structure
and separated by a distance much greater than their diameters, it would be possible to improve attitude
determination by many orders of magnitude in comparison to the theoretical estimate presented in this
work, with attitude uncertainty being roughly inversely proportional to the distance between them [ 16, 17 ].


_2.2. Simplifying assumptions_


In addition to the previous assumptions, to make this study feasible, the following additional
assumptions were also made:


1. the whole Universe is assumed to be composed only by stars;
2. stars are considered as polychromatic **point sources** of light;
3. stellar spectra are approximated by the **spectra of black bodies** that best match the cataloged star
intensity given by star catalogs adopted here [2] ;
4. all Solar System bodies (including the Sun) are **disregarded** ;
5. stellar proper motion is **disregarded** ;
6. the star tracker is **not rotating** ;
7. it is assumed that each detected photon can be univocally associated with the star from where it
originated;


1 The only other particle known to science that could, perhaps, convey better the positions of stars are neutrinos emitted at their
core. However, these particles interact so weakly with ordinary matter that their detection in star sensors is currently impossible
and may never become a reality[15].
2 Ideally, the actual spectra of stars should be used, at least for the brightest stars, something to be attempted in future works.
Section 3.2 discusses the adequacy of this approximation.


4 of 24


8. stars are considered to be at an infinite distance.


Simplifying assumption 1 means that we are not considering as additional sources of attitude
information extended bodies, such as interstellar clouds, given that these sources are difficult to precisely
model and would hardly significantly increase our attitude knowledge. However, it does not necessarily
mean that all non-stellar pointlike sources will be excluded from analysis. This means simply that any
non-stellar pointlike source present in star catalogs, such as some quasars and some distant galaxies, will
be treated as if they were stars.
Regarding assumption 6, had the star sensor be rotating, but with knowledge of the precise instant
each photon were detected and a very accurate knowledge of its own angular velocity vector, it would be
possible to compute the incoming direction of every photon in a non-rotating reference frame attached
to the star sensor, thus reducing the problem of attitude determination of a spinning star sensor to the
problem of attitude determination of a non-rotating star sensor. This makes the limits derived in this work
also applicable to star scanners and other possible future types of star sensors.
Our computations disregard the Sun and other Solar System objects as additional references for
attitude determination, since these sources are difficult to model accurately. Also, being the Sun many
orders of magnitude closer and brighter than the other stars, from our vantage point in the Universe, it
is too bright to be directly observed by most, if not all, star sensors. However, an attitude sensor in a
distant future which is able to use and model very accurately the Sun and a neighboring planetary body
as additional attitude references, could, perhaps, overcome the estimates on the lower bound of attitude
uncertainty computed in this work. This is a topic to be better investigated in the future.


_2.3. Model description_


Figure 2 presents a flowchart for the model used in this work. Basically, for each star in the selected
star catalog, an estimate for the lower bound on centroiding uncertainty is computed, and these estimates
are used together with the unit vectors that represent the stars in the star catalog reference frame to
determine the lower bound on attitude determination uncertainty (box at the lower right corner).
Unfortunately, no star catalog is complete. Therefore, any estimate obtained from an existing star
catalog will be incomplete, since the missing stars in that star catalog still can contribute to attitude
knowledge if they are observed by the star tracker, no matter how far or dim they are. To work around
this limitation, we plot the relation of attitude knowledge upper bound with star catalog size for a number
of publicly available star catalogs and extrapolate that to the estimated number of stars in our galaxy, plus
some margin, to account for extragalactic sources, as described in Section 3.3. In the following sections, a
more detailed description of the model used is given.


_2.4. Black body model for stars_


In the model adopted in this work, the spectrum of each star is considered to be the spectrum of an
equivalent spherical black body, diluted by a non-dimensional geometric factor _C_ arising from its distance
to the STR. Given that the spectral exitance of a black body is uniquely determined by its temperature,
only two parameters are needed in this model to determine the spectral distribution and intensity of the
electromagnetic radiation received by the STR from each star, the temperature _T_ and the dilution factor _C_ .
Mathematically:


_E_ _e_, _λ_, _i_ ( _λ_ ) = _C_ _i_ _·_ _M_ _e_, _λ_ ( _T_ _i_, _λ_ ) (1)


where:


5 of 24






|Ideal star tracker<br>parameters|Col2|
|---|---|
|Ideal star tracker<br>parameters|diameter_D_|
|Ideal star tracker<br>parameters||













star catalog













dec = declination

_T_ = black body model temperature
_C_ = black body model dilution factor
**r** = unit vector representing a star





Estimate of expected attitude error
for ideal star tracker (lower bound on

attitude determination uncertainty)



**Figure 2.** Model for estimating the theoretical lower bound on attitude uncertainty for star sensors.


_• E_ _e_, _λ_, _i_ ( _λ_ ) is the spectral irradiance received from star _i_ by a surface located at the same place of the
star tracker and perpendicular to incoming rays, evaluated at wavelength _λ_ ;

_• C_ _i_ is the geometric dilution factor for star _i_ ;

_• T_ _i_ is the temperature of the black body that represents star _i_ ;

_• M_ _e_, _λ_ ( _T_ _i_, _λ_ ) is the spectral exitance of the surface of the equivalent black body, at wavelength _λ_ .


In this equation, both _E_ _e_, _λ_, _i_ ( _λ_ ) and _M_ _e_, _λ_ ( _T_ _i_, _λ_ ) are given in unit of power per unit of area and per unit of
wavelength (e.g.: W/m [2] /nm).
To uniquely determine these two parameters ( _T_ and _C_ ) for each star, at least two samples of their
flux taken at different wavelengths or at different spectral bands are needed. The following sections
describe how _T_ and _C_ are derived for each star from Hipparcos catalog data [3] [ 18 ], using the cataloged _m_ _V_
magnitudes and _B_ _−_ _V_ color indexes. A similar procedure is performed with data from Hipparcos using
the _V_ _−_ _I_ color indexes and data from other star catalogs.


_2.5. Black body temperatures from B – V color indexes_


Taking as an example data from the Hipparcos catalog, the spectra of stars is taken as the spectra of
black bodies with intensities adjusted so that the integrated spectra over the Johnson’s _B_ and _V_ bands

[ 19, 20 ] match simultaneously the flux at these bands derived from catalog data. To determine equivalent
black bodies temperatures for stars in the Hipparcos catalog, an empirical relation is established in this
section, linking the _B_ _−_ _V_ color indexes given in the Hipparcos catalog with black body temperatures.


3 [https://www.cosmos.esa.int/web/hipparcos/catalogues](https://www.cosmos.esa.int/web/hipparcos/catalogues)


6 of 24


The spectral exitance at wavelength _λ_ of a black body at a temperature _T_ can be computed as follows

[21]:



_M_ _e_, _λ_ ( _T_, _λ_ ) = [2] _[π][hc]_ [2]



_hc_ (2)
_e_ _λkT_ _−_ 1




_[hc]_ 1


_λ_ [5] _hc_



where _h_ is the Planck’s constant, _c_ is the speed of light in vacuum and _k_ is the Boltzmann constant. The
spectral exitance will have units of power per unit area per unit wavelength ( [ W _·_ m _[−]_ [2] _·_ m _[−]_ [1] ] in SI units).
Numerical values of _h_, _c_ and _k_ used in computations were those adopted in the 2019 redefinition of the SI
base units[22].
By integrating the product of the spectral exitance of a black body with the Johnson’s _B_ and _V_ bands
energy responses it is possible to obtain the black-body fluxes in the _B_ and _V_ bands at its surface. This
procedure is described in detail by Bessell in [19], section 1.6 – Synthetic Photometry:



∞
_ϕ_ _BB_, _B_ ( _T_ ) =
� _λ_ =


∞
_ϕ_ _BB_, _V_ ( _T_ ) =
� _λ_ =



(3)
_λ_ = 0 _[M]_ _[e]_ [,] _[λ]_ [(] _[T]_ [,] _[ λ]_ [)] _[R]_ _[B]_ [(] _[λ]_ [)] [d] _[λ]_



(4)
_λ_ = 0 _[M]_ _[e]_ [,] _[λ]_ [(] _[T]_ [,] _[ λ]_ [)] _[R]_ _[V]_ [(] _[λ]_ [)] [d] _[λ]_



where _ϕ_ _BB_, _B_ ( _T_ ) = flux at the surface of a black body at temperature _T_ in the Johnson’s _B_ band and _R_ _B_ ( _λ_ )
= spectral energy response function of the Johnson’s _B_ band. Analogously, _ϕ_ _BB_, _V_ ( _T_ ) and _R_ _V_ ( _λ_ ) are
quantities related to the Johnson’s _V_ band.
The _R_ _B_ ( _λ_ ) and _R_ _V_ ( _λ_ ) response functions were obtained by converting the tabulated values
recommended by Bessell (Table 1 on page 146 of [ 20 ]) from normalized photonic responses to normalized
energy responses and interpolating the resulting values. The energy response functions adopted in this
work are shown in Fig. 3.



1



**B and V passbands**



0.8


0.6


0.4


0.2


0

350 400 450 500 550 600 650 700

wavelength (nm)


**Figure 3.** Spectral energy response of the _B_ (blue) and _V_ (visual) bands. The _B_ band is the blue dashed

curve to the left.


The conversion from normalized photonic response to normalized energy response was done by
multiplying the photonic response by the wavelength and renormalizing the results (Eq. A9 in [ 20 ]). The
explanation for this procedure is given in section A2 in the appendix of [ 20 ], on page 153. The method of
interpolation used was a “shape-preserving piecewise cubic interpolation,” provided by the MATLAB


7 of 24


function `interp1` with method “pchip.” Computations were performed in MATLAB R2015b with the
script `plot_BV_BB_script.m` from the .zip archive which supplements this work [4] .
From the fluxes in the _B_ and _V_ bands, the magnitudes in these bands can be computed:


_m_ _BB_, _B_ ( _T_ ) = _−_ 2.5 log 10 ( _ϕ_ _BB_, _B_ ( _T_ ) / _ϕ_ _REF_, _B_ ) (5)


_m_ _BB_, _V_ ( _T_ ) = _−_ 2.5 log 10 ( _ϕ_ _BB_, _V_ ( _T_ ) / _ϕ_ _REF_, _V_ ) (6)


These equations give the apparent magnitudes in the _B_ and _V_ spectral bands of a spherical black
body for an observer situated just above its surface looking down towards its center. _ϕ_ _REF_, _B_ and _ϕ_ _REF_, _V_
are the reference fluxes that define the zero points of the magnitude scales in these bands, having being
obtained by numerically integrating the spectrum of Vega ( _α_ -Lyr) multiplied by the band responses, and
adjusting their values such that the computed _B_ and _V_ magnitudes of Vega matches those in the star
catalog ( _m_ Vega,B = 0.029 and _m_ Vega,V = 0.030 in Hipparcos). Mathematically:


∞
_ϕ_ _REF_, _B_ = 10 [0.4] _[m]_ _[Vega]_ [,] _[B]_ (7)
� _λ_ = 0 _[E]_ _[Vega]_ [(] _[λ]_ [)] _[R]_ _[B]_ [(] _[λ]_ [)] [d] _[λ]_


∞
_ϕ_ _REF_, _V_ = 10 [0.4] _[m]_ _[Vega]_ [,] _[V]_ (8)
� _λ_ = 0 _[E]_ _[Vega]_ [(] _[λ]_ [)] _[R]_ _[V]_ [(] _[λ]_ [)] [d] _[λ]_


where _E_ _Vega_ ( _λ_ ) is the spectral irradiance from Vega measured at the top of Earth’s atmosphere. The
spectrum of Vega used in equations 7 and 8 was obtained from file `alpha_lyr_stis_008.fits` from the
CALSPEC database [5] [23].
Figure 4 shows the apparent magnitudes of black bodies versus temperature in the Johnson’s _B_ and _V_
bands for an observer located at their surface. In this plot, brighter sources (more negative magnitudes) are
at the top. Note that the magnitude scale used in astronomy is reversed, with smaller magnitudes meaning
brighter sources. The magnitudes are said to be apparent because they depend on the observer location,
contrasting to stellar absolute magnitudes which are magnitudes of a star as seen from a standardized
distance [24].
The difference between the _B_ and _V_ magnitudes of a celestial body is its _B_ _−_ _V_ color index. Figure 5
presents the relation between the _B_ _−_ _V_ color index and temperature for black-bodies. The plot to the
right relates the _B_ _−_ _V_ color index with the multiplicative inverse of its temperature. Note that this curve
is much more linear than the direct relation between temperature and _B_ _−_ _V_ color index. Therefore, to
get equivalent black-body temperatures for stars in the catalog, we use the 1/ _T_ versus _B_ _−_ _V_ curve for
interpolation. To avoid temperature estimates with large errors from appearing, the _B_ _−_ _V_ color indexes in
the Hipparcos catalog are clamped into the interval [ _−_ 0.2357, + 2.7028 ] before conversion. These limits
correspond to black-body temperatures of 30,000 K and 2,000 K, respectively. Most stars have effective
temperatures in that range.
It should be noted that for many stars, the temperature _T_ used in our model will not be equal to the
effective temperature [6] of the star but will usually be smaller. This is caused by interstellar reddening –
selective absorption by dust in the intervening light path from that star to the star tracker. Likewise, the
constant _C_ will also have a different value.


4 See “Supplementary Materials” on page 19.
5 [http://www.stsci.edu/hst/instrumentation/reference-data-for-calibration-and-tools/astronomical-catalogs/calspec.](http://www.stsci.edu/hst/instrumentation/reference-data-for-calibration-and-tools/astronomical-catalogs/calspec)
6 Effective temperature is the temperature that a black body with the same physical size of a star should have to irradiate the same
amount of electromagnetic radiation as the star.


8 of 24



-45


-40





-35


-30


-25

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|Col17|Col18|Col19|Col20|Col21|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||||||||||||||||||||||
||||||||||||||||||||||
||||||||||||||||||||||
||||||||||||||||||||||
||||||||||||||||||||||
|||||||||||||||B|||a|gnitud|||
||||||||||||||||||||||
||||||||||||||||||||||
|||||||||||||||||||gnitud|||
||||||||||||||||||||||
||||||||||||||||||||||
||||||||||||||||||||||
||||||||||||||||||||||
||||||||||||||||||||||
||||||||||||||||||||||
||||||||||||||||||||||
||||||||||||||||||||||
||||||||||||||||||||||
||||||||||||||||||||||



10 [3] 10 [4] 10 [5]


Temperature (K)


**Figure 4.** Apparent magnitudes of a black body for an observer lying on its surface and looking down
towards its center versus black body temperature, in the Johnson-Morgan _B_ and _V_ bands. Note that the
vertical axis of this plot is reversed, with more negative magnitudes (brighter black-bodies) at the top.


_2.6. Determination of the geometric dilution factor C from Hipparcos data_


From temperature _T_, the equivalent black body’s visual magnitude at its surface ( _m_ _BB_, _V_, _sur f ace_ ) is
determined by interpolating the solid black curve in Fig. 4. The dilution factor _C_ is then obtained by
comparing this magnitude with the cataloged visual magnitude ( _m_ _V_ ) in the Hipparcos catalog, using the
following equation:


_C_ _i_ = 10 [0.4] _[·]_ [(] _[m]_ _[BB]_ [,] _[V]_ [,] _[sur f ace]_ [,] _[i]_ _[−]_ _[m]_ _[V]_ [,] _[i]_ [)] (9)


The geometric dilution factor _C_ will typically be between 10 _[−]_ [20] and 10 _[−]_ [14] for stars in the Hipparcos catalog.
In this equation, the subscript _i_ indicates that the values refer to star _i_ .


_2.7. Number of photons detected per unit wavelength_


This section derives equations for the number of photons that will be detected, per wavelength, by
the idealized star tracker used in this model, for a given exposure time _t_ and a given STR diameter _D_, also
assumed to be equal to its aperture diameter. The energy of each photon is related to its frequency _ν_ by the
following equation:



_E_ _ph_ = _hν_ = _[hc]_ _λ_ (10)



Dividing the spectral irradiance at the location of the star tracker due to the black-body equivalent of star _i_
(equations (1) and (2)) by the energy of a photon of wavelength _λ_, the following expression for the spectral
photon flux density received by the STR from the equivalent of star _i_ is obtained:



_πc_ 1


_λ_ [4] _hc_



2 _πc_
_ϕ_ _ph_, _λ_, _i_ = _C_ _i_ [4]



_e_



_hc_ (11)
_λkTi_ _−_ 1



This flux density has units of photons per unit of time per unit of area per unit of wavelength. Multiplying
this by the star tracker’s cross section area _A_ = _πD_ [2] /4 and by the integration time _t_ we obtain:


9 of 24



3


2.5


2


1.5


1


0.5


0


-0.5

10 [3] 10 [4] 10 [5]


Temperature (K)



3


2.5


2


1.5


1


0.5


0


-0.5


0 200 400 600

1 / Temperature (MK [-1] )



**Figure 5.** Relation between temperature (or its reciprocal) with _B_ _−_ _V_ color index for black bodies.



_n_ _ph_, _λ_, _i_ = _C_ _i_ _·_ _t_ _·_ _[π]_ [2] _[D]_ [2][4] _[c]_



_hc_ (12)
_λkTi_ _−_ 1




_[D]_ _[c]_ 1


_hc_

2 _·_ _λ_ [4]



_e_



which is the number of photons from star _i_ equivalent being collected by the STR, per unit wavelength.


_2.8. Diffraction and shot noise_


Diffraction and optics blurring set the format of the point spread function (PSF) of stellar image. In
an ideal star tracker, there’s no optical blurring, except for that set by diffraction. Therefore, for the STR
model adopted in this work, the PSF function will be the diffraction pattern given by a circular aperture
of diameter _D_ contained in a plane perpendicular to the incoming direction of photons. This diffraction
pattern consists of a disk (Airy disk) with a series of concentric rings, being first derived by Airy in 1835

[25].
If the description of Nature given by Classical Mechanics were correct, it would be possible, at least in
theory, to measure the intensity of the electromagnetic fields at the detector plane with no error, from where
the true, error free, direction of the incoming light rays would be obtained. However, the fact that light is
discretized in photons leads to the situation where the number of detected photons will be finite, even
with an ideal detector. Therefore, instead of precisely defining the intensity of the electromagnetic fields
at each point in the detector (as thought by 19th century physicists), the PSF will define the probability
density function that a photon coming from a point source at infinity will be detected on a particular
location at the detector. Since the number of photons detected will be finite, even for the case of an ideal
star tracker, and these photons are detected at random positions, with probabilities given by the PSF, the
centroid estimate for each observed star will have a noise. The lower bound for this noise was determined

by Lindegren [26], being discussed in the next section.


_2.9. Lower bound on centroiding error for single stars_


According to Lindegren [ 26 ], Heisenberg’s uncertainty principle sets a fundamental limit for
centroiding, and this limit assumes the following form for monochromatic light of wavelength _λ_ :



_λ_
_σ_ _xc_ ⩾



(13)
_N_



4 _π_ ∆ _x_ ~~_√_~~


10 of 24


where:


_• σ_ _xc_ = angular centroiding uncertainty along an axis _x_ perpendicular to the direction of incoming
photons, in radians;

_•_ ∆ _x_ = � ~~�~~ ( _x_ _−_ ~~_x_~~ ) 2 d _S_ / ~~�~~ d _S_ is the root mean square extension of the star tracker aperture (entrance

pupil) along the _x_ axis, being ~~_x_~~ = [�] _x_ d _S_ / [�] d _S_ the position in _x_ of the aperture geometric center;
and

_• N_ = number of photons detected.


For circular apertures of diameter _D_, ∆ _x_ = _D_ / 4. Substituting this into Eq. (13) the following
expression for the reciprocal of the lower bound of variance of centroiding error (the Fisher information _F_ )
over a circular aperture of diameter _D_, for monochromatic sources of light, is obtained:


1 1
⩽ ≜ _F_ _N_,mono = _[π]_ [2] _[D]_ [2] _[N]_ (14)
_σ_ _xc_ [2] _σ_ min [2] _λ_ [2]


Since stars are incoherent sources of light, the detection of a given photon is not correlated with the
detection of another photon from the same star. This means that the number of detected photons from a
given star will follow a Poisson distribution with parameter _ι_, being _ι_ the expected number of detected
photons [7] . This parameter can be obtained by integrating Eq. (12). For large values of _ι_, the Poisson
distribution narrows down in comparison to the value of _ι_ . This means that when the expected number of
detected photons is significantly large, the true value of the lower bound of centroiding accuracy will be
very close to the value predicted by Eq. (14) if we substitute _N_ by _ι_ . Numerical tests have shown, assuming
that the centroiding error for exactly _N_ detected photons follows a Gaussian distribution with a standard
deviation given by Eq. (13), that the error between the actual centroiding error and the value estimated by
Eq. (14) using _ι_ in place of _N_ will be smaller than 23% for _N_ _≥_ 1, 6.4% for _N_ _≥_ 10 and 0.51% for _N_ _≥_ 100.
It is true that the actual probability density function for centroiding error along one axis will not be exactly
Gaussian, specially for a low number of detected photons, but a Gaussian distribution provides a good
approximation, even when only one photon is detected.
Another consequence of the fact that the detection of a given photon is not correlated with the
detection of another photon from the same star is that the centroiding error of a centroid computed using
photons in the wavelength interval [ _λ_ 1, _λ_ 2 ] is independent on the centroiding error using photons in
the wavelength interval [ _λ_ 3, _λ_ 4 ] when these intervals do not overlap ( _λ_ 2 _<_ _λ_ 3 or _λ_ 4 _<_ _λ_ 1 ). Therefore,
we can consider each wavelength interval individually and then merge the centroid estimates for each
wavelength.
For the discrete case of having _n_ independent unbiased estimates of the same physical variable (e.g.,
the _x_ coordinate of a star centroid), each having a variance _σ_ _i_ [2] [, the best estimate for that variable is obtained]
by summing these estimates using the reciprocal of their variances as weights (a procedure sometimes
known as inverse variance weighting)[ 27, 28 ]. In that case, the variance of this optimal estimate will be
given by:



_−_ 1

(15)
�



_σ_ _T_ [2] [=]



_n_
_σ_ _[−]_ [2]
## ∑ i
� _i_ = 1



7 We are using the Greek letter _ι_ instead of the more common _λ_ for the Poisson distribution parameter to avoid confusion with _λ_
used for wavelength.


11 of 24


where _σ_ _T_ [2] [= total variance in the estimate of a scalar physical variable obtained by merging] _[ n]_ [ independent]
measurements and _σ_ _i_ [2] [= variance of each individual measurement] _[ i]_ [. Since the spectra of black bodies is]
continuous, the following adaptation of Eq. (15) is used to compute centroid estimates for black bodies:



∞ d ( _σ_ _[−]_ [2] )

_λ_ = 0 d _λ_



1 ∞

=
_σ_ _xc_ [2] � _λ_ =



d _λ_ (16)
d _λ_



The contribution from each wavelength to the knowledge of the centroid position can be obtained from
Eq. (14) by replacing _N_ with _n_ _ph_, _λ_, _i_ d _λ_, where _n_ _ph_, _λ_, _i_ = d _N_ _ph_, _i_ / d _λ_ is the derivative with wavelength of the
number of photons from star _i_ entering the star tracker aperture within an integration time of _t_, as given
by Eq. (12) from section 2.7. Hence, for each star _i_, the wavelength derivative of the maximum knowledge
physically attainable of its centroid position (derivative of its centroiding Fisher information) is given by:



d _σ_ _[−]_ [2]
d _F_ � min �
d _λ_ [=] d _λ_



_λ_ [2] _n_ _ph_, _λ_ (17)



_σ_
min

= _[π]_ [2] _[D]_ [2]
d _λ_ _λ_ [2]



Here we have dropped the subscript _i_ to simplify notation. Plugging Eq. (12) into Eq. (17) yields:



d _F_ _[π]_ [4] _[D]_ [4] _[c]_
d _λ_ [=] _[ C]_ _[ ·]_ _[ t]_ _[ ·]_ 2 _·_ _λ_ [6]



_hc_ (18)
_e_ _λkT_ _−_ 1




_[D]_ _[c]_ 1


_hc_

2 _·_ _λ_ [6]



Integrating this equation for _λ_ = 0 to ∞ gives _F_ _i_, the Fisher information for stellar centroid _i_, and its
reciprocal _σ_ min [2] [, the minimum variance for the centroid position error in] _[ x]_ [ direction, being] _[ x]_ [ an axis]
perpendicular to the incoming light rays:



∞ d _F_ _i_


_λ_ = 0 d _λ_



1 ∞
= _F_ _i_ =
_σ_ min [2] � _λ_ =



d _F_ _i_

_[k]_ [5]
d _λ_ [d] _[λ]_ [ =] [ 12] _[ζ]_ [(] [5] [)] _[π]_ [4] _[ ·]_ _h_ [5]



_h_ [5] _c_ [4] _[·]_ _[ D]_ [4] _[t]_ _[ ·]_ _[ C]_ _[i]_ _[T]_ _i_ [5] (19)



where _ζ_ ( 5 ) = 1.0369277551... is the Riemann zeta function evaluated at 5. Since the aperture is symmetrical,
Eq. (19) gives the minimum centroiding variance for star _i_ ( _σ_ min, [2] _i_ [) along any axis perpendicular to the]
direction of incoming light rays. From this equation, it can be noted that the lower bound of the standard
deviation on centroiding error along any axis perpendicular to the true direction of the star is proportional
to _D_ _[−]_ [2] and _t_ _[−]_ [1/2], when the number of detected photons is sufficiently large. This means that the star
tracker diameter has a much larger effect in the ultimate centroid accuracy and precision than the exposure

time.


_2.10. Estimating the lower bound of attitude error from many stars_


This section follows the formulation given by Markley and Crassidis in [ 29 ], Section 5.5. This
formulation is valid when measurement errors are small, uncorrelated and axially symmetric around the
true direction of stars, conditions fulfilled by our model, except for ideal star trackers with very small
diameters, much less than 1 mm.
According to equations 5.113 and 5.114 in [ 29 ], the covariance matrix ( **P** _ϑϑ_ ) of the rotation vector error
( _**δϑ**_ ) for an optimal attitude estimator is the inverse of the Fisher information matrix **F** :


**P** _ϑϑ_ = **F** _[−]_ [1] (20)


with:



_N_
## F = ∑

_i_ = 1



1

_σ_ [2]
_i_



**I** 3 _×_ 3 _−_ **r** [true] _i_ ( **r** [true] _i_ ) _[T]_ [�] (21)
�


12 of 24


where _σ_ _i_ [2] [is the measurement variance associated with star] _[ i]_ [, as defined in [] [29] [],] **[ I]** [3] _[×]_ [3] [ is a 3] _[ ×]_ [ 3 identity]
matrix and **r** [true] _i_ is the true direction of star _i_, represented by a unit vector expressed as a 3 _×_ 1 column
matrix. **r** [true] _i_ is given in some reference frame R and _N_ is the number of identified stars used in attitude
computation [8] .
In the ideal STR model adopted in this work, the measurement variance _σ_ _i_ [2] [is identical to the lower]
bound of centroiding error variance _σ_ min, [2] _i_ [given by Eq. (][19][). This statement is proved in the Appendix.]


_2.11. A compact metric for the attitude error_


Even though the covariance matrix **P** _ϑϑ_ provides detailed information about the attitude uncertainty,
as it has six independent parameters it has the disadvantage of being hard to visualize. Therefore, to
perform comparisons, we use a more compact metric derived from it:


( _ϑ_ [¯] _rms_ ) [2] = _E_ _{_ _ϑ_ [2] _}_ = tr ( **P** _ϑϑ_ ) (22)


The trace of the covariance matrix **P** _ϑϑ_ gives the variance of the overall attitude error, that is, the sum of
the variances of the attitude error around the three defining axes of the reference frame. It is also equal to
the square of the limiting value of the root mean square (rms) of the angle theta ( _ϑ_ ) of the Euler axis/angle
parameterization of the attitude error when the number of attitude determinations tends to infinity.
When the STR diameter and exposure time are large enough so that most stars contributing to the
Fisher information matrix _F_ have many detected photons, the lower bound of the expected rms value of
theta ( _ϑ_ [¯] _rms_, _min_ ) can be computed by the Eqs. (19), (20), (21) and (22). These equations can also be rearranged
in the following manner, which makes more explicit the dependence of _ϑ_ [¯] _rms_, _min_ with _D_ and _t_ :


¯
_ϑ_ _rms_, _min_ = _G_ _·_ _D_ _[−]_ [2] _·_ _t_ _[−]_ [1/2] (23)


with



(24)




_G_ =



�
�
� _h_ [5] _c_ [4]
�
� 12 _ζ_ ( 5 ) _π_ [4] _k_ [5] _[·]_ [ tr]



~~~~



_−_ 1 ~~[]~~
_N_
##  ∑ C i T i [5] � I 3 × 3 − r [true] i ( r [true] i ) [T] [�]
 ~~�~~ _i_ = 1 ~~�~~ 



_G_ is a constant that depends only on stellar distribution around the star tracker, stellar brightness and on
attenuation of stellar light by the intervening medium.


**3. Discussion and Results**


_3.1. Star catalogs used_


The Hipparcos star catalog was initially selected because it was until very recently one of the most
accurate star catalogs available for precise attitude work. Therefore we had already all the tools needed to
process it. Unfortunately, the Hipparcos star catalog having less than 120,000 stars is too short to give an
adequate basis for extrapolation. Therefore it was decided to include data from two larger catalogs, the
Tycho-2 [30,31] with around 2.5 million stars and 2MASS [32] with about 470 million objects.


8 Since the attitude error does not depend on the reference frame chosen, any one can be chosen for analysis. For simplicity,
Markley and Crassidis have chosen the body frame B as the reference frame R in their analysis, making the true direction of stars
in the body frame **b** [true] _i_ equal to **r** [true] _i_, that’s the reason they use **b** [true] _i_ instead of **r** [true] _i_ in their formulation.


13 of 24


The Hipparcos and Tycho-2 star catalogs give magnitudes in the optical regime (near ultraviolet,
visible and near infrared), whereas the 2MASS star catalog gives magnitudes in the near/shortwave
infrared bands _J_ (1.25 _µ_ m), _H_ (1.65 _µ_ m) and _K_ _s_ (2.16 _µ_ m).


_3.2. Adequacy of the black-body approximation_


In order to check the adequacy of the black-body approximation used in Section 2.4, we have
performed a numerical integration of Eq. (17) for some selected stars, using their actual spectra. It was
observed that, given the color index used, the black-body approximation provides a good fit for some
stars, but the fitting is not so good for all of them. Figure 6 compares the actual spectra of two stars with
the spectra of their black-body equivalents, derived from their _B_ _−_ _V_ color indexes and _V_ magnitudes
( _m_ _V_ ) given in Table 1 using the methods described in sections 2.5 and 2.6. Spectral fluxes in Figure 6 are
given in power per unit area per frequency (or wavelength) decade.



2500


2000


1500


1000


500



**Sun**


10 [-7] 10 [-6]


wavelength / m



8


6


4


2



# 10 [-8] **Vega**

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|
|---|---|---|---|---|---|---|---|---|---|---|
||||||||||||
||||||||||||
||||||||||||
||||||||||||



10 [-7] 10 [-6]


wavelength / m



**Figure 6.** Comparison between the actual spectra for the Sun and Vega ( _α_ -Lyr) with the spectra of their
black-body equivalents derived from their _B_ _−_ _V_ color indexes and _V_ magnitudes with the methodology
explained in sections 2.5 and 2.6. Actual spectra represented by continuous line. Dashed lines represent the
spectra of equivalent black-bodies.


Table 1 also presents a comparison between the lower bound of centroiding error obtained by
numerical integration ( _σ_ min, _num_, in the last row of the table) and the lower bound of centroiding error
_σ_ min, _BB_ obtained from the black-body approximation. To show how _σ_ min, _BB_ can vary depending on the
spectral bands used for estimating the equivalent black-bodies, results are presented for two photometric
systems: Johnson’s UBV and 2MASS JHK s, with the derived black-body parameters ( _T_ and _C_ ) also shown.
As can be seen, the error in _σ_ min, _BB_ is typically less than a factor of 2, but sometimes it can be much larger
(see for example star VB8).
The magnitudes and color indexes listed in Table 1 were computed from spectra downloaded from
the CALSPEC library [9] . For the UBV system, the zero points that define the origin of the magnitude scales
were computed using the method described in section 2.5. For the 2MASS JHK s system, the zero points


9 [http://www.stsci.edu/hst/instrumentation/reference-data-for-calibration-and-tools/astronomical-catalogs/calspec](http://www.stsci.edu/hst/instrumentation/reference-data-for-calibration-and-tools/astronomical-catalogs/calspec)


14 of 24

|Table 1. Compariso|on for some selected stars when D = 1 m and t = 1 s.|
|---|---|
|Parameter<br>name/symbol<br>unit|Star<br>Vega<br>1757132<br>Sun*<br>KF06T2<br>VB8|
|spectral type<br>-|A0V<br>A3V<br>G2V<br>K1.5III<br>M7V|
|_mV_<br>mag<br>_B −V_<br>mag<br>_T_<br>K<br>_C_<br>1<br>_σ_min,_BB_<br>rad|0.030<br>11.81<br>_−_26.75<br>13.97<br>16.80<br>_−_0.001<br>0.26<br>0.65<br>1.18<br>2.01<br>13,231<br>8,580<br>5,711<br>3,951<br>2,613<br>2.96E-17<br>1.87E-21<br>2.42E-5<br>9.59E-21<br>2.01E-20<br>3.76E-13<br>1.40E-10<br>3.40E-18<br>4.29E-10<br>8.32E-10|
|_mH_<br>mag<br>_H −Ks_<br>mag<br>_T_<br>K<br>_C_<br>1<br>_σ_min,_BB_<br>rad|_−_0.004<br>11.23<br>_−_28.24<br>11.26<br>9.17<br>_−_0.005<br>0.02<br>0.04<br>0.10<br>0.34<br>10,417<br>8,961<br>8,059<br>6,050<br>3,282<br>4.80E-17<br>1.94E-21<br>1.41E-5<br>3.72E-21<br>1.05E-19<br>5.37E-13<br>1.23E-10<br>1.88E-18<br>2.37E-10<br>2.06E-10|
|_σ_min,_num_<br>rad|5.50E-13<br>1.75E-10<br>3.61E-18<br>4.67E-10<br>2.92E-10|



         - Not used in the results presented in this work, due to its extreme proximity
(see explanation at the end of section 2.2).


were considered to be the zero-magnitude in-band fluxes listed on the third column of Table 2 from Cohen
et al. [33].


3.2.1. Color index limiting values


As explained in Section 2.5, the color indexes were limited to the interval that corresponds to a
temperature range of 2,000 K to 30,000 K. It was observed that, when the upper temperature limit was
raised to more than 100,000 K, the Fisher information matrix would be dominated by a few very blue,
hot stars where the interpolation from the color index curve versus temperature would give a very high
temperature, much higher than their actual temperatures, leading to a significant underestimate of _ϑ_ [¯] _rms_, _min_ .
In fact, even the 30,000 kelvins upper limit adopted in this work might be too high, resulting that the _ϑ_ ¯ _rms_, _min_ estimated here is probably lower than the actual lower bound of attitude error attainable by star
trackers.

The lower limiting temperature of 2,000 K could perhaps be set to a lower value (e.g.: 500 K), in order
to better accommodate interstellar absorption and the existence of brown dwarfs. However, it was noted
that this lower temperature limit has very little effect in the estimated value of _ϑ_ [¯] _rms_, _min_ .
The optimal selection of temperature limits to be adopted for the black-body model will be a subject
of a future work, if this model is not abandoned in favor of a more accurate stellar spectra model.


_3.3. Results from catalogs and extrapolation_


Some scripts [10] were written to numerically evaluate the lower bound on star tracker attitude error for
different star catalogs, different spectral bands and limiting the number of stars used in the computations
to the _N_ brightest cataloged stars, with _N_ varying from two stars to the whole star catalog. Figure 7 shows
results obtained with the catalogs described in Section 3.1 for _D_ = 1 m and _t_ = 1 s. The letter codes B-V,
V-I, B T -V T, J-H, J-K s and H-K s indicate the spectral bands and catalog used for each curve. These curves
form a basis for extrapolation (dashed lines) from where we can obtain an interval that will very likely
contain the true value of the parameter _G_ of Equation 24 for our location in the galaxy.


10 See section “Supplementary Materials” on page 19.


15 of 24



10 [-23]


10 [-24]


10 [-25]





10 [-26]


10 [-27]


10 [-28]

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|
|---|---|---|---|---|---|---|---|---|---|---|---|---|
||||||||||||||
||||||||||||||
||||||||||||||
||||||||||||||
||||||||||||||
|||||||||Hip. B-V<br>Hip. V-I|Hip. B-V<br>Hip. V-I||||
|||||||||Tyc2 B-V|Tyc2 B-V||||
|||||||||TT<br>|TT<br>||||
|||||||||2MASS J-H<br>MASS J-K|2MASS J-H<br>MASS J-K||||
|||||||||s<br>2MASS H-Ks|s<br>2MASS H-Ks||||
||||||||||||||
||||||||||||||
||||||||||||||
||||||||||||||
||||||||||||||
||||||||||||||
||||||||||||||
||||||||||||||
||||||||||||||
||||||||||||||
||||||||||||||
||||||||||||||
||||||||||||||
||||||||||||||
||||||||||||||
||||||||||||||
||||||||||||||
||||||||||||||
||||||||||||||
||||||||||||||
||||||||||||||



10 [0] 10 [2] 10 [4] 10 [6] 10 [8] 10 [10] 10 [12]


Number of stars


**Figure 7.** Estimates of tr ( **P** _ϑϑ_ ) for an ideal star sensor with _D_ = 1 m and _t_ = 1 s, obtained from the following
star catalogs: Hipparcos, Tycho-2 and 2MASS and their subsets of brightest stars. Extrapolation curves
shown as dashed lines. tr ( **P** _ϑϑ_ ) is a measure of the attitude uncertainty (see equations 20-22).


Performing a rough extrapolation, we obtain for N = 300 billion stars [11,12] (the estimated number of
stars in our galaxy) tr ( **P** _ϑϑ_ ), min _≈_ 1.4 _·_ 10 _[−]_ [28] rad [2] for the lower extrapolation curve and _≈_ 3.1 _·_ 10 _[−]_ [27] rad [2]

for the upper extrapolation curve. However, there were many approximations made in the model, mainly
the assumption of black-body spectra for stars. Therefore, the tr ( **P** _ϑϑ_ ), min upper and lower estimates for
_D_ = 1 m and _t_ = 1 s could still be wrong by a factor of 2 or 3. Hence, additional safety factors represented
by the red vertical arrows along the 3 _·_ 10 [11] stars dashed dotted line in Figure 7 were included. With these
safety factors, and considering that the contribution of extragalactic sources is negligible (subsection 3.3.2),
it should be safe to assume that the true value of tr ( **P** _ϑϑ_ ), min lies between 5 _·_ 10 _[−]_ [29] rad [2] and 10 _[−]_ [26] rad [2] for
_D_ = 1 m and _t_ = 1 s. From this, we conclude that the bounds for the _G_ constant of Eq. (23) are: 7 _·_ 10 _[−]_ [15]

rad m [2] s [1/2] _<_ _G_ _<_ 10 _[−]_ [13] rad m [2] s [1/2], with the upper bound of 10 _[−]_ [13] rad m [2] s [1/2] not being surpassed
when _D_ _>_ 0.1 m and _t_ _>_ 0.01 s.


11 Many sources give a number between 10 [11] and 4 _·_ 10 [11] stars in our galaxy, with [34] giving about 3 _·_ 10 [11] stars.
12 The word billion can be ambiguous, meaning either 10 [9] or 10 [12] depending on the language, date and culture [ 35 – 39 ]. In this
work we use it as a synonym to 10 [9] . A similar ambiguity also exists for the words “trillion”, “quadrillion” and others that follow
the same pattern [39].


16 of 24


3.3.1. Explanation for the upper extrapolation curve in Fig. 7


For _D_ = 0.1 m and _t_ = 0.01 s (which gives a value of 0.001 m [2] s [1/2] for the combined _D_ [2] _t_ [1/2] metric
used in Fig. 8), it was found that the expected number of detected photons ( _ι_ ), using values derived from
_J_ _−_ _H_ color index in the 2MASS catalog, is positively larger than 1 only for the 8 _·_ 10 [8] brightest stars. For
the remaining stars, _ι_ may be less than 1, meaning that these stars may have a large probability of not being
detected. Therefore, conservatively, we ignored these dim stars when building the upper extrapolation
curve in Fig. 7, making this curve flat starting at 8 _·_ 10 [8] stars. This makes the attitude uncertainty lower
bound ( _ϑ_ [¯] _rms_, _min_ ) obtained from this curve being slightly overestimated.


3.3.2. Contribution from extragalactic sources


The contribution of all existing extragalactic sources in the known Universe for the attitude accuracy
is probably very small (probably less than 10% of the overall Fisher information). The reason for that is the
vast distances between galaxies in comparison to their dimensions. For example, the nearest galaxy about
the same size or larger than our galaxy is the Andromeda Galaxy. It’s center lies about at a distance of 780
kpc from us [40], which is about 10-20 times the diameter of their disks.
Our galaxy, the Milky Way Galaxy, is orbited by many dwarf galaxies, such as the Small and Large
Magellanic Clouds, but the total number of stars in these dwarf galaxies is less than 10% of the number of
stars in our galaxy, therefore their contribution is also negligible.
Considering that the light intensity (and number of detected photons per unit time) falls off with the
square of the distance from the source and that the Fisher information contributed by a star is proportional
to the number of detected photons from that source, it is easy to see that the contribution from extragalactic
sources will be small.


3.3.3. Need to consider some stars as extended sources


The lower bound on attitude uncertainty is so low that future star trackers would probably need to
consider some stars as extended bodies and correct the effects of stellar spots (akin to sun spots, but in
other stars) in their atmospheres to be able to come close to this theoretical lower bound, something that is
unthinkable for current generation star sensors. For example, the star R Doradus, the star with largest
apparent diameter after the Sun, has an apparent diameter of 57 _±_ 5 mas [(2.76 _±_ 0.25) _·_ 10 _[−]_ [7] rad] [41].


_3.4. Comparison with commercial star trackers_


To give a feeling on how much room for improvement there is for future technology developments,
Fig. 8 compares the reported accuracy of some commercially available star trackers [ 42 – 50 ] with the
theoretical lower bounds of an equivalent spherical star tracker having approximately the same volume of
a sphere that circumscribes the optical head of the star tracker [13], excluding its baffle [14] .
The comparison is performed in terms of the combined metric _D_ [2] _t_ [1/2], according to Eq. (23), which
makes it possible to compare many different star trackers in a single plot. The solid line at the bottom
left of this plot denotes the lower estimate of the lower bound of the attitude error _ϑ_ [¯] _rms_, _min_, derived from
the lower curve in Fig. 7. The dashed line immediately above this solid line is the upper estimate of
the the lower bound of the attitude error _ϑ_ [¯] _rms_, _min_, derived from the upper curve in Fig. 7. For _D_ _>_ 0.1
m and _t_ _>_ 0.01 s the true lower bound of attitude error ( _ϑ_ [¯] _rms_, _min_, _true_ ) that can be obtained using solely


13 the optical head is the box that houses the optics and image sensor. In some models, it includes the whole star tracker with the
exception of its baffle. In other models, the processing electronics is in a separate box.
14 A baffle is a protective light shade used in star trackers to prevent blinding by the Sun or other bright sources.


17 of 24


electromagnetic radiation emitted by bodies outside the Solar System should lie between these two curves.
No star sensor that satisfies the constraints 4 and 8 stated in Section 2.1 should be able to surpass _ϑ_ [¯] _rms_, _min_, _true_
without making use of additional attitude reference sources, such as the Sun and other Solar System objects
(excluded from analysis by the simplifying hypothesis 4 in Section 2.2) or artificial attitude references.


10 [2]


10 [1]


10 [0]


10 [-1]


10 [-2]


10 [-3]


10 [-4]


10 [-5]


10 [-6]


10 [-7]



10 [-8]


10 [-9]




|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|Col17|Col18|Col19|Col20|Col21|Col22|Col23|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||||||||||||||||||||||||
||||||||||||||||||||||||
||||||||||||||||||||||||
||||||||||||||||||||||||
||||||||||||||||||||||||
||||||||||||||||||||||||
||||||||||||||||||||||||
||||||||||||||||||||||||
||||||||||||||||||||||||
||||||||||||||||||||||||
||||||||||||||||||||||||
||||||||||||||||||||||||
||||||||||||||||||||||||
||||||||||||||||||||||||
||||||||||||||||||||||||
||||||||||||||||||||||||
||||||||||||||||||||||||
||||||||||||||||||||||||
||||||||||||||||||||||||
||||||||||||||||||||||||
||||||||||||||||||||||||
||||||||||||||||||||||||
||||||||||||||||||||||||
||||||||||||||||||||||||
||||||||||||||||||||||||
||||||||||||||||||||||||
||||||||||||||||||||||||
|||||up|er|sti||te|o|f|#|ms,min|||||||||||
||||||||||||||||||||||||
|||||low|er e|sti|a|e|of||#r|ms,min|||||||||||
||||||||||||||||||||||||
||||||||||||||||||||||||



10 [-3] 10 [-2] 10 [-1]
#### Combined diameter-exp. time metric D [2] t [1/2] / [m [2] s [1/2] ]


**Figure 8.** Comparison between some commercial star trackers with the upper and lower limits of the
theoretical lower bound on attitude uncertainty.


We have opted to exclude the baffle in the estimate of _D_, because the sole reason for including a baffle
in star trackers is to protect them from being temporarily blinded by stray light coming from the Sun and
other bright sources (Earth, Moon and other spacecraft parts), something that would not happen in the
absence of Solar System objects. Also, including the baffle would greatly inflate the diameter _D_ of the
circumscribing sphere. Unfortunately, star tracker product briefs and other publicly available information
only provide their total dimension, including the baffle. Therefore, we had to estimate what would be
their sizes without the baffle, by measuring lengths in photos included in the product briefs, from where _D_
could be estimated with an uncertainty probably around 25%. It would be interesting as well to compute
the _D_ [2] _t_ [1/2] metric considering only the optical head aperture, typically much smaller than its dimensions.


18 of 24


Unfortunately this information is almost never provided in product briefs. The accuracy used in this
plot was derived from the reported (1- _σ_ ) noise equivalent angle or attitude accuracy, using the equation
_ϑ_ _rms_ [2] [=] _[ σ]_ _x_ [2] [+] _[ σ]_ _y_ [2] [+] _[ σ]_ _z_ [2] [, being] _[ σ]_ _[x]_ [=] _[ σ]_ _[y]_ [the uncertainties around the cross-boresight axes (pitch and yaw]
angles) and _σ_ _z_ the uncertainty around the boresight axis (roll angle). For single head star trackers, the
uncertainty in the roll angle is usually much larger than those in the yaw and pitch angles.
It should be noted that the positions of the commercial star trackers listed in this plot have large
errors, being probably wrong by a factor of 2 or 3 in the combined _D_ [2] _t_ [1/2] metric (horizontal axis) and
also by a factor of 2 or 3 in the overall attitude error (vertical axis). The reason for that is the scarcity of
information that is available in product briefs and websites. In many cases, to obtain accurate information
about star tracker dimensions, exposure time and accuracy it would be necessary to perform lengthy
negotiations with star tracker manufacturers.
As can be seen, there’s still a lot of room for improvement in star sensors. The theoretical lower bound
is around 6 or 7 orders of magnitude lower than what is currently attained by most star trackers.


**4. Future work**


Here are some ideas for future works that could improve the accuracy of the lower bound of attitude
error estimates given in this work:


_•_ Use more complete star catalogs. A more accurate estimate on the Cramér-Rao bound on attitude
accuracy obtainable from stars could be computed using a more complete star catalog, such as the
USNO-B star catalog [15] with over 1,000,000,000 objects[ 51 ], or the forthcoming final star catalog from
the Gaia astrometric mission[52] [16] .

_•_ Better model for stellar spectra. Using a more accurate model for the stellar spectra, that takes into
account the peculiarities of stellar spectral types and interstellar absorption is something that could
be done in the future to improve the accuracy of the results obtained in this work.

_•_ Use magnitudes and color index uncertainties provided in star catalogs. Due to operational
limitations we have ignored the uncertainties in magnitude and color indexes provided in star
catalogs. An overhaul of the software used to determine the estimates of the lower bound of attitude
error is planned for the future. With it, the propagation of uncertainties provided in star catalogs
will be included.

_•_ More rigorous statistical treatment. We plan in the future to reevaluate these estimates, using a more
rigorous statistical treatment, taking into consideration what happens when the expected number of
detected photons from a source is small, less than one. In this scenario, there exists a high probability
that no photon from that source will be detected.

_•_ Include the Sun and other Solar System bodies in the computation. It would be interesting to know
how much the lower bound on attitude determination uncertainty would be improved if the detected
photons from the Sun and other bodies in the Solar System were fully exploited to improve attitude
determination, in a system without any technical limitation.

_•_ Compute estimates for other parts of the galaxy. The estimates derived in this work are valid only
in the Solar System neighborhood, since they are based on star coordinates, color indexes and
magnitudes as seen from the Solar System. It would be interesting in the future to expand this work
for other regions of our galaxy. For example, in star dense regions, the ultimate accuracy attainable
by star sensors should be better than the ultimate accuracy attainable in our part of the galaxy.


15 [http://www.usno.navy.mil/USNO/astrometry/optical-IR-prod/usno-b1.0](http://www.usno.navy.mil/USNO/astrometry/optical-IR-prod/usno-b1.0)
16 [http://sci.esa.int/gaia/58277-towards-the-final-gaia-catalogue/](http://sci.esa.int/gaia/58277-towards-the-final-gaia-catalogue/)


19 of 24


**5. Conclusion**


To our best knowledge, Chapter 7 in the doctorate thesis of the first author[ 1 ] was the first work
which provided estimates on the lower bound of attitude uncertainty attainable by star sensors in the
Solar System’s stellar neighborhood. These derived limits are valid in our stellar neighborhood regardless
of the star sensor technology, when no Solar System body can be used to significantly augment attitude
determination [17] . Being the first work to attempt to derive the numerical values of this limit, it did not aim
for much accuracy. This explains the large factor (of about one order of magnitude) between the upper
and lower estimates of this lower bound on attitude uncertainty presented in that work [18] and revised
here. Nevertheless, these results suffices for the purpose of obtaining an order of magnitude evaluation on
how much room for improvement there exists for current state of the art star trackers. It is shown that the
accuracy of current star trackers can still improve by about 6 or 7 orders of magnitude before reaching the
ultimate limits imposed by laws of Physics and stellar distribution in our stellar neighborhood.
To facilitate verification of the results presented in this work and to foster a culture of open
collaboration in the scientific community, the authors make the source code of the routines used to
generate results presented in this work available to anyone interested as a free open source software (see
section “Supplementary Materials” below).


**Supplementary Materials:** The routines used to generate most of the figures and results presented in this
work are made available inside STR_Limits_r02.zip under an OSI approved BSD 3 clause copyright license
[(https://opensource.org/licenses/BSD-3-Clause). STR_Limits_r02.zip is 512,102 bytes long and its MD5SUM is](https://opensource.org/licenses/BSD-3-Clause)
E8BAE12D0F594440A5F40B86F78A206C. To assure long term preservation, STR_Limits_r02.zip has been published
in a public data repository[ 53 [] and also in an institutional repository (http://urlib.net/rep/8JMKD3MGP3W34R/](http://urlib.net/rep/8JMKD3MGP3W34R/3U448R8)
[3U448R8).](http://urlib.net/rep/8JMKD3MGP3W34R/3U448R8)


**Author Contributions:** M.A.A.F developed the software and wrote the bulk of this paper as a part of his doctorate
thesis. M.A.A.F and D.M. extensively revised the manuscript.


**Funding:** This research was funded by CNPq scholarship grant 207308/2015-2.


**Acknowledgments:** The authors would like to thank for the patient review and recommendations given by friends
and anonymous reviewers. Special thanks for Dr. Leonel Perondi, who has suggested many improvements to the
manuscript. The first author would like also to thank CNPq for the research scholarship 207308/2015-2. Without their
financial support, it would be much more difficult to conclude this work. We also want to express our gratitude to the
many people and institutions that in a way or the other contributed and gave support for this research to become a
reality, in special, for many people from INPE, CNPq, CAPES, AEB, MCTIC and Texas A&M University.


**Appendix A. Proof that** _σ_ _i_ [2] [=] _[ σ]_ min, [2] _i_

Being _σ_ min, [2] _i_ [the lower bound of centroiding error variance for star] _[ i]_ [ along any axis perpendicular to]
the true direction of that star, given by Eq. (19), and being _σ_ _i_ [2] [the overall measurement variance associated]
with that star, used in Eq. (5.114) in [ 29 ], the goal of this appendix is to prove they are the same for the STR
model discussed in this work.


**Proof.** _Part 1:_ Let **b** [true] _i_ be a unit vector representing the true position of star _i_ in the star tracker reference
frame (body frame) B and **s** [true] _i_ = [ 0 0 1 ] _[T]_ the same unit vector in a reference frame S _i_ where the line joining
the star tracker to star _i_ is the _z_ -axis of that reference frame [19] . The attitude matrix **A** _i_ linking those two
frames will satisfy:


17 For example, for a spacecraft a few light years from home, in a distant future probably hundreds of years from now, when
interstellar travels should become as common as is interplanetary travel today.
18 This article is a thoroughly revised version of that chapter.
19 For each star _i_, there are many different reference frames S _i_ with this property, but any one of them will suffice for our proof.


20 of 24


**s** [true] _i_ = **A** _i_ **b** [true] _i_ (A1)


Due to measurement errors, the measured direction of star _i_ ( **s** _i_ ) will differ from its true position
**s** [true] _i_ = [ 0 0 1 ] _[T]_ by _∆_ **s** _i_ _≡_ **s** _i_ _−_ **s** [true] _i_ _≡_ [ _∆s_ _i_, _x_ _∆s_ _i_, _y_ _∆s_ _i_, _z_ ] _[T]_ . Under the assumptions of Section 2 and considering
that _σ_ min, [2] _i_ [gives the lower bound on centroid error] [per axis] [, the expected values of the variances of the] _[ x]_
and _y_ components (components in the S _i_ reference frame) of _∆_ **s** _i_ will be equal to _σ_ min, [2] _i_ [. In mathematical]
terms:


_E_ � ( _∆s_ _i_, _x_ ) [2] [�] = _E_ � ( _∆s_ _i_, _y_ ) [2] [�] = _σ_ min, [2] _i_ (A2)


with _E_ _{_ _x_ _}_ denoting the expected value of a random variable _x_ . Since **s** _i_ is a unit vector very close to **s** [true] _i_
and **s** [true] _i_ = [ 0 0 1 ] _[T]_, the _z_ component of _∆_ **s** _i_, _∆s_ _i_, _z_, will be given by:



_∆s_ _i_, _z_ =



�



1 _−_ ~~�~~ ( _∆s_ _i_, _x_ ) [2] + ( _∆s_ _i_, _y_ ) [2] ~~�~~ _−_ 1 _≈−_ [1] 2



� ( _∆s_ _i_, _x_ ) [2] + ( _∆s_ _i_, _y_ ) [2] [�] (A3)



As we are retaining only first order terms, like Markley and Crassidis did [ 29 ], _∆s_ _i_, _z_ _≈_ 0 _⇒_
_E_ _{_ _∆s_ _i_, _x_ _∆s_ _i_, _z_ _}_ = _E_ _{_ _∆s_ _i_, _y_ _∆s_ _i_, _z_ _}_ = _E_ _{_ ( _∆s_ _i_, _z_ ) [2] _}_ = 0, in a first order approximation. Given that the star
tracker aperture is circular and contained in a plane perpendicular to the direction of incoming rays
from star _i_, from symmetry considerations we also have _E_ _{_ _∆s_ _i_, _x_ _∆s_ _i_, _y_ _}_ = 0, that is, the errors are axially
symmetric about the true vectors **s** [true] _i_ . Hence, the measurement covariance matrix for star _i_


**S** _i_ _≡_ _E_ _{_ _∆_ **s** _i_ _∆_ **s** _i_ _[T]_ _[}]_ (A4)


will be in a first order approximation:





 (A5)



**S** _i_ _≈_



_σ_ [2] 0 0
min, _i_



0 _σ_ [2] 0
min, _i_
0 0 0




Its trace will be:


_Part two:_



tr ( **S** _i_ ) _≈_ 2 _σ_ min, [2] _i_ (A6)



Markley and Crassidis define the following measurement covariance matrix for the errors in the
measured star direction vectors **b** _i_ (Eq. (5.104a) in [29]):


**R** _b_ _i_ _≡_ _E_ � _∆_ **b** _i_ _∆_ **b** _i_ _[T]_ � (A7)


Given the assumption that the vector errors are axially symmetric about the true vectors (in our
model, this arises from the consideration that the star tracker has a spherical shape) and ignoring the
components along the true star directions (components along vectors **b** [true] _i_ = components _∆s_ _i_, _z_ ), since these
are of higher order than the terms that we retain, this measurement covariance matrix can be expressed as
(Eq. (5.107b) in [29]):



**R** _b_ _i_ = _σ_ _b_ [2] _i_



**I** 3 _×_ 3 _−_ **b** [true] _i_ ( **b** [true] _i_ ) _[T]_ [�] (A8)
�



being _σ_ _b_ [2] _i_ [the variance in the measured vector position for star] _[ i]_ [ and] **[ I]** [3] _[×]_ [3] [ the 3] _[ ×]_ [ 3 identity matrix.]


21 of 24


Considering that the inverse of an attitude matrix is its transpose, from Eq. (A1) we have that
**b** [true] _i_ = **A** _i_ _[T]_ **[s]** [true] _i_, hence:



**R** _b_ _i_ = _σ_ _b_ [2] _i_



_T_
� **I** 3 _×_ 3 _−_ **A** _i_ _[T]_ **[s]** [true] _i_ � **s** [true] _i_ � **A** _i_ � (A9)



Considering that the trace of a matrix is a linear operator:



tr ( **R** _b_ _i_ ) = _σ_ _b_ [2] _i_



_T_
�tr ( **I** 3 _×_ 3 ) _−_ tr� **A** _i_ _[T]_ **[s]** [true] _i_ � **s** [true] _i_ � **A** _i_ �� (A10)



_T_
Using the matrix trace property, tr ( **DC** ) = tr ( **CD** ), with **D** = **A** _i_ _[T]_ **[s]** [true] _i_ and **C** = � **s** [true] _i_ � **A** _i_ and considering
that the trace of a 3 _×_ 3 identity matrix is 3:



tr ( **R** _b_ _i_ ) = _σ_ _b_ [2] _i_


= _σ_ [2]
_b_ _i_



true
�3 _−_ tr�� ( **s** _i_ ) _[T]_ **A** _i_ �� **A** _i_ _[T]_ **[s]** [true] _i_ � [��]

�3 _−_ tr� ( **s** [true] _i_ ) _[T]_ [�] **A** _i_ **A** _i_ _[T]_ � **s** [true] _i_ �� (A11)



Since **A** _i_ **A** _i_ _[T]_ [=] **[ I]** [3] _[×]_ [3] [ and] **[ s]** [true] _i_ = [ 0 0 1 ] _[T]_, the trace of **R** _b_ _i_ reduces to:



tr ( **R** _b_ _i_ ) = _σ_ _b_ [2] _i_



3 _−_ tr ( **s** [true] _i_ ) _[T]_ **s** [true] _i_
� � ��



= _σ_ _b_ [2] _i_ [[] [3] _[ −]_ [tr] [([] [1] [])] =] [ 2] _[ σ]_ _b_ [2] _i_ (A12)


Considering that both the expectation _E_ _{·}_ and matrix trace are linear operators and using the identity
tr ( **DC** ) = tr ( **CD** ), the following result is obtained from Eq. (A7):


tr ( **R** _b_ _i_ ) = tr� _E_ _{_ _∆_ **b** _i_ _∆_ **b** _i_ _[T]_ _[}]_ � = _E_ �tr ( _∆_ **b** _i_ _∆_ **b** _i_ _[T]_ [)] �

= _E_ �tr ( _∆_ **b** _i_ _[T]_ _[∆]_ **[b]** _[i]_ [)] � (A13)


In the same manner that **b** [true] _i_ = **A** _i_ _[T]_ **[s]** [true] _i_, we have _∆_ **b** _i_ = **A** _i_ _[T]_ _[∆]_ **[s]** _[i]_ [. Using the matrix property,] [ (] **[BC]** [)] _[T]_ [ =] **[ C]** _[T]_ **[B]** _[T]_ [,]
we also have _∆_ **b** _[T]_
_i_ [=] _[ ∆]_ **[s]** _i_ _[T]_ **[A]** _[i]_ [. Substituting these into the last equation:]


tr ( **R** _b_ _i_ ) = _E_ �tr ( _∆_ **s** _i_ _[T]_ **[A]** _[i]_ **[A]** _i_ _[T]_ _[∆]_ **[s]** _[i]_ [)] � = _E_ �tr ( _∆_ **s** _i_ _[T]_ _[∆]_ **[s]** _[i]_ [)] �

= _E_ �tr ( _∆_ **s** _i_ _∆_ **s** _i_ _[T]_ [)] � = tr� _E_ _{_ _∆_ **s** _i_ _∆_ **s** _i_ _[T]_ _[}]_ � (A14)


But, from Eq. (A4), _E_ _{_ _∆_ **s** _i_ _∆_ **s** _i_ _[T]_ _[}]_ [ is the measurement covariance matrix] **[ S]** _[i]_ [ for star] _[ i]_ [, whose first order]
approximation is given by Eq. (A5) and trace by Eq. (A6). Therefore:


tr ( **R** _b_ _i_ ) = tr ( **S** _i_ ) = 2 _σ_ min, [2] _i_ (A15)


From Eqs. (A12) and (A15) the following is obtained:


_σ_ min, [2] _i_ [=] _[ σ]_ _b_ [2] _i_ (A16)


Equation (5.109) in [29] gives _σ_ _i_ [2] [as:]


22 of 24


_σ_ _i_ [2] [=] _[ σ]_ _b_ [2] _i_ [+] _[ σ]_ _r_ [2] _i_ (A17)


where _σ_ _r_ [2] _i_ [is the variance in the reference vector for star] _[ i]_ [. In other words,] _[ σ]_ _r_ [2] _i_ [gives the uncertainty in the]
cataloged position of that star. Since it is being assumed that these cataloged position are known with no
errors (Item 6 in Section 2.1), _σ_ _r_ [2] _i_ [=] [ 0, implying that] _[ σ]_ _i_ [2] [=] _[ σ]_ _b_ [2] _i_ [. Substituting this into Eq. (][A16][) the following]
is obtained:


_σ_ _i_ [2] [=] _[ σ]_ min, [2] _i_ (A18)


completing the proof.


**References**


1. Fialho, M.A.A. _Improved star identification algorithms and techniques for monochrome and color star trackers_, Doctorate
[Thesis – Instituto Nacional de Pesquisas Espaciais, São José dos Campos, 2017. Available online: http://urlib.](http://urlib.net/8JMKD3MGP3W34P/3PE49N5)
[net/8JMKD3MGP3W34P/3PE49N5 (accessed on 29 January 2019).](http://urlib.net/8JMKD3MGP3W34P/3PE49N5)
2. Moore, G.E. Cramming more Components onto Integrated Circuits, _Electronics_, Vol. 38, No. 8, pp. 114-117, April
9, 1965. Republished in _IEEE Solid-State Circuits Society Newsletter_, Vol. 20, issue 3, Sept. 2006.
3. Ball, P. Moore for less, _Nature_ [, 21 April 2005. doi: 10.1038/news050418-14 (accessed on 21 July 2017).](https://doi.org/10.1038/news050418-14)
4. Charles Jr.,H.L. Miniaturized Electronics, _Johns Hopkins APL Technical Digest_, Vol. 26, No. 4, pp. 402-413, 2005.
5. J. Beigel, It’s a Small World And Getting Smaller, _Fierce Electronics_ [. Dec 20, 2013. Available online: https:](https://www.fierceelectronics.com/components/it-s-a-small-world-and-getting-smaller)
[//www.fierceelectronics.com/components/it-s-a-small-world-and-getting-smaller (accessed on 19 September](https://www.fierceelectronics.com/components/it-s-a-small-world-and-getting-smaller)
2019).
6. Bekenstein, J.D. Energy Cost of Information Transfer, _Phys. Rev. Letters._ Vol. 46, Iss. 10, pp. 623-626, March 9,
[1981. doi: 10.1103/PhysRevLett.46.623.](https://doi.org/10.1103/PhysRevLett.46.623)
7. Wertz, J.R.(Ed.), _Spacecraft Attitude Determination and Control_ . Dordrecht: Reidel, 1978. ISBN: 9-0277-1204-2.
8. Eterno, J.S. Attitude Determination and Control. In _Space Mission Analysis and Design_, Third Edition, J. R. Wertz
and W. J. Larson, Eds. New York: Springer, 1999, pp. 354-380. ISBN: 978-1-881883-10-4.
9. Eisenman, A.R.; Liebe, C.C.; Joergensen, J.L. The new generation of autonomous star trackers. In _Proc. SPIE_, Vol.
[3221, pp. 524-535, 1997. doi: 10.1117/12.298121.](https://doi.org/10.1117/12.298121)
10. Wang, H.; Zhou, W.; Cheng, X.; Lin, H. Image Smearing Modeling and Verification for Strapdown Star Sensor,
_Chinese Journal of Aeronautics_, Vol. 25, pp. 115-123, 2012.
11. Liebe, C.C. Accuracy Performance of Star Trackers: a Tutorial, _IEEE Transactions on Aerospace and Electronic_
_Systems_ [, Vol. 38, issue 2, pp. 587-599, Apr. 2002. doi: 10.1109/TAES.2002.1008988.](https://doi.org/10.1109/TAES.2002.1008988)
12. Enright, J.; Sinclair, D.; Dzamba,T. The Things You Can’t Ignore: Evolving a Sub-Arcsecond Star Tracker, in _Proc._
_of the AIAA/USU Conference on Small Satellites, Advanced Technologies III, 2012_, Paper SSC12-X-7. Available online:
[http://digitalcommons.usu.edu/smallsat/2012/all2012/79/ (accessed on 29 January 2019).](http://digitalcommons.usu.edu/smallsat/2012/all2012/79/)
13. Sun, T.; Xing, F.; You, Z. Optical System Error Analysis and Calibration Method of High-Accuracy Star Trackers,
_Sensors_ [, Vol. 13, pp. 4598-4623, 2013. doi: 10.3390/s130404598.](https://doi.org/10.3390/s130404598)
14. Zakharov, A.I.; Prokhorov, M.E.; Tuchin, M.S.; Zhukov, A.O. Minimum Star Tracker Specifications Required
to Achieve a Given Attitude Accuracy, _Astrophysical Bulletin_ [, Vol. 68, Iss. 4, pp. 481-493, 2013. doi: 10.1134/](https://doi.org/10.1134/S199034131304010X)

[S199034131304010X.](https://doi.org/10.1134/S199034131304010X)

15. Jayawardhana, R. _The neutrino hunters: the chase for the ghost particle and the secrets of the universe_ . London:
Oneworld Publications, 256p., 2014. eISBN 978-1-78074-327-1
16. Baldwin, J.E.; Haniff, C.A. The application of interferometry to optical astronomical imaging, _Phil. Trans. R. Soc._
_Lond. A_ [, Vol. 360, Iss. 1794, pp. 969-986, 2002. doi: 10.1098/rsta.2001.0977.](https://doi.org/10.1098/rsta.2001.0977)
17. Molinder, J.I. A Tutorial Introduction to Very Long Baseline Interferometry (VLBI) Using Bandwidth Synthesis,
_DSN Progress Report_ 42-46, pp. 16-28. May-June 1978.


23 of 24


18. ESA - EUROPEAN SPACE AGENCY, _The Hipparcos and Tycho catalogues: Astrometric and photometric star catalogues_
_derived from the ESA Hipparcos Space Astrometry Mission_ . Noordwijk, Netherlands: ESA Publications Division,
1997, Series: ESA SP Series Vol. 1200, ISBN: 9290923997.

19. Bessell, M.S. Standard Photometric Systems, _Annu. Rev. Astron. Astrophys._, Vol. 43, pp. 293-336, 2005. doi:

[10.1146/annurev.astro.41.082801.100251.](https://doi.org/10.1146/annurev.astro.41.082801.100251)

20. Bessell, M.S.; Murphy, S. Spectrophotometric Libraries, Revised Photonic Passbands, and Zero Points for UBVRI,
Hipparcos, and Tycho Photometry, _Publications of the Astronomical Society of the Pacific,_ Vol. 124, pp. 140-157,
February 2012.
21. Budding, E.; Demircan, O. _Introduction to Astronomical Photometry_, Second Edition, Cambridge: Cambridge
University Press, 2007. ISBN 978-0-521-84711-7.
22. BIPM - Bureau International des Poids et Mesures. Le système international d’unités. 2019. ISBN
[978-92-822-2272-0. Available online: https://www.bipm.org/utils/common/pdf/si-brochure/SI-Brochure-9.](https://www.bipm.org/utils/common/pdf/si-brochure/SI-Brochure-9.pdf)
[pdf (accessed on 24 May 2019).](https://www.bipm.org/utils/common/pdf/si-brochure/SI-Brochure-9.pdf)
23. Bohlin, R.C.; Gordon, K.D.; Tremblay, P.E. Techniques and Review of Absolute Flux Calibration from the
Ultraviolet to the Mid-Infrared, _Publications of the Astronomical Society of the Pacific_, Vol. 126, pp. 711-732, Aug.

2014.

24. Zeilik, M.; Gregory, S.A. _Introduction to Astronomy and Astrophysics_, Fourth edition. Thomson Learning, 1998.

ISBN: 0-03-006228-4.

25. Airy, G.B. On the Diffraction of an Object-glass with Circular Aperture, _Transactions of the Cambridge Philosophical_
_Society_, Vol. 5, pp. 283-291, 1835.
26. Lindegren, L. High-accuracy positioning: astrometry. In: Huber M.C.E. _et al._ (eds.) _Observing Photons in_
_Space_, Vol. 9 of the ISSI Scientific Report Series pp. 299-311. October 2013. ISBN 978-1-4614-7804-1. doi:

[10.1007/978-1-4614-7804-1_16.](https://doi.org/10.1007/978-1-4614-7804-1_16)

27. Hartung, J.; Knapp, G.; Sinha, B.K. _Statistical meta-analysis with applications_ . Hoboken, NJ, USA: Wiley, 2008. 256
p. ISBN 978-0-470-29089-7.
28. [Yen, J. Combining information (Lecture notes on Statistics), 2002. Available online: https://www.nist.gov/](https://www.nist.gov/document-13811)
[document-13811 (accessed on 19 May 2017)](https://www.nist.gov/document-13811)
29. Markley, F.L.; Crassidis, J.L. _Fundamentals of Spacecraft Attitude Determination and Control_ . New York: Springer,

2014. ISBN 978-1-4939-0801-1.

30. Hog, E. _et al._, The Tycho-2 Catalogue of the 2.5 Million Brightest Stars, _Astronomy & Astrophysics_, Vol. 355: L27,

2000.

31. Turon, C. The Tycho-2 Catalogue: a reference for astrometry and photometry. Combining the most modern and
the oldest astrometric data, _Astronomy & Astrophysics_ Vol. 500, pp. 587-588, 2009.
32. Skrutskie, M.F. _et al._, The Two Micron All Sky Survey (2MASS), _The Astronomical Journal_, Vol. 131, pp. 1163-1183,

Feb. 2006.

33. Cohen, M.; Wheaton, Wm. A.; Megeath, S. T. Spectral irradiance calibration in the infrared. XIV. The absolute
calibration of 2MASS, _The Astronomical Journal_ Vol. 126, pp. 1090-1096, Aug. 2003.
34. Guo, J.; Zhang, F.; Chen, X. Probability distribution of terrestrial planets in habitable zones around host stars,
_Astrophys. Space Sci._ [, Vol. 323, pp. 367-373, 2009. doi: 10.1007/s10509-009-0081-z.](https://doi.org/10.1007/s10509-009-0081-z)
35. [“billion.” Merriam-Webster.com. 2019. https://www.merriam-webster.com/dictionary/billion (accessed on 23](https://www.merriam-webster.com/dictionary/billion)
September 2019)
36. [“billion.” Cambridge Dictionary. 2019. https://dictionary.cambridge.org/dictionary/english/billion (accessed](https://dictionary.cambridge.org/dictionary/english/billion)
on 23 September 2019)
37. [“billón”. Diccionario de la lengua española. Real Academia Española. https://dle.rae.es/?id=5WQzD1r](https://dle.rae.es/?id=5WQzD1r)
(accessed on 23 September 2019)
38. [“billion”. Grand dictionannaire terminologique. Office québécois de langue française. 2012. http://www.](http://www.granddictionnaire.com/ficheOqlf.aspx?Id_Fiche=8872290)
[granddictionnaire.com/ficheOqlf.aspx?Id_Fiche=8872290 (accessed on 25 September 2019)](http://www.granddictionnaire.com/ficheOqlf.aspx?Id_Fiche=8872290)
39. Lexico. _How Many is a Billion?_ [. Available online: https://www.lexico.com/en/explore/how-many-is-a-billion](https://www.lexico.com/en/explore/how-many-is-a-billion)
(accessed on 25 September 2019)


24 of 24


40. Ribas, I. _et al._, First Determination of the Distance and Fundamental Properties of an Eclipsing Binary in the
Andromeda Galaxy, _The Astrophysical Journal_ [. Vol. 635, L37-L40, Dec. 10, 2005. doi: 10.1086/499161.](https://doi.org/10.1086/499161)
41. ESO - EUROPEAN SOUTHERN OBSERVATORY, The biggest star in the sky, Mar. 11, 1997. Available online:
[http://www.eso.org/public/news/eso9706/ (accessed on 2 October 2017).](http://www.eso.org/public/news/eso9706/)
42. [Jenaoptronik, Autonomous Star Sensor ASTRO 15, 2015. Available online: http://www.jena-optronik.de/en/](http://www.jena-optronik.de/en/aocs/astro15.html)
[aocs/astro15.html (accessed on 23 May 2017).](http://www.jena-optronik.de/en/aocs/astro15.html)
43. [TERMA A/S Space, Star Tracker HE-5AS, 2012. Datasheet. Available online: https://www.terma.com/media/](https://www.terma.com/media/101677/star_tracker_he-5as.pdf)
[101677/star_tracker_he-5as.pdf (accessed on 23 May 2017).](https://www.terma.com/media/101677/star_tracker_he-5as.pdf)
44. [Sodern. SED26 Star Tracker, 2013. Available online: http://www.sodern.com/sites/en/ref/SED26_45.html](http://www.sodern.com/sites/en/ref/SED26_45.html)
(accessed on 23 May 2017).
45. [Leonardo - Società per azioni, Autonomous Star Trackers, 2017. Available online: http://www.leonardocompany.](http://www.leonardocompany.com/en/-/aastr)
[com/en/-/aastr (accessed on 24 May 2017).](http://www.leonardocompany.com/en/-/aastr)
46. [Vectronic Aerospace GmbH, Star Tracker VST-41M. Available online: http://www.vectronic-aerospace.com/](http://www.vectronic-aerospace.com/space-applications/star-sensor/)
[space-applications/star-sensor/ (accessed on 24 May 2017).](http://www.vectronic-aerospace.com/space-applications/star-sensor/)
47. [Vectronic Aerospace GmbH, Star Tracker VST-68M. Available online: http://www.vectronic-aerospace.com/](http://www.vectronic-aerospace.com/space-applications/star-tracker-vst-68m/)
[space-applications/star-tracker-vst-68m/ (accessed on 24 May 2017).](http://www.vectronic-aerospace.com/space-applications/star-tracker-vst-68m/)
48. [Sinclair Interplanetary, Second Generation Star Tracker (ST-16RT2), 2016. Available online: http://www.](http://www.sinclairinterplanetary.com/startrackers)
[sinclairinterplanetary.com/startrackers (accessed on 24 May 2017).](http://www.sinclairinterplanetary.com/startrackers)
49. Ball Aerospace & Technologies Corp, CT-633 Stellar Attitude Sensor, Boulder, CO, USA, 1998 or 2005. datasheet.
50. Space Micro Inc., _µ_ [STAR Tracker, 2015. Available online: http://www.spacemicro.com/products/guidance-and-](http://www.spacemicro.com/products/guidance-and-navigation.html)
[navigation.html (accessed on 24 May 2017).](http://www.spacemicro.com/products/guidance-and-navigation.html)
51. Monet, D. G. _et al._, The USNO-B Catalog, _The Astronomical Journal_, Vol. 125, pp. 984-993, 2003.
52. Prusti, T. _et al._, The Gaia mission, _Astronomy & Astrophysics_ [, Vol. 595, 36 p., 2016. doi: 10.1051/0004-6361/](https://doi.org/10.1051/0004-6361/201629272)

[201629272.](https://doi.org/10.1051/0004-6361/201629272)

53. Fialho, M. A. A. 2019. _Theoretical Limits of Star Sensor Accuracy test programs and routines_ (version 0.2). Zenodo.

[doi: 10.5281/zenodo.3462388.](https://doi.org/10.5281/zenodo.3462388)


