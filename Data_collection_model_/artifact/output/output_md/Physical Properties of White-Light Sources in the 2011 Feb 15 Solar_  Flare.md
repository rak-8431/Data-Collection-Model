Draft version October 23, 2018
Preprint typeset using L [A] TEX style emulateapj v. 04/17/13


PHYSICAL PROPERTIES OF WHITE-LIGHT SOURCES IN THE 2011 FEB 15 SOLAR FLARE


G. S. Kerr and L. Fletcher

SUPA, School of Physics and Astronomy, University of Glasgow, G12 8QQ, Scotland, U.K.
_Draft version October 23, 2018_


ABSTRACT

White light flares (WLFs) are observational rarities, making them understudied events. However,
optical emission is a significant contribution to flare energy budgets and the emission mechanisms
responsible could have important implications for flare models. Using _Hinode_ SOT optical continuum
data taken in broadband red, green and blue filters, we investigate white-light emission from the X2.2
flare SOL2011-02-15T01:56:00. We develop a technique to robustly identify enhanced flare pixels
and, using a knowledge of the RGB filter transmissions, determined the source color temperature
and effective temperature. We investigated two idealized models of WL emission - an optically thick
photospheric source, and an optically thin chromospheric slab. Under the optically thick assumption,
the color temperature and effective temperature of flare sources in sunspot umbra and penumbra
were determined as a function of time and position. Values in the range of 5000-6000K were found,
corresponding to a blackbody temperature increase of a few hundred kelvin. The power emitted in the
optical was estimated at _∼_ 10 [26] ergs s _[−]_ [1] . In some of the white-light sources the color and blackbody
temperatures are the same within uncertainties, consistent with a blackbody emitter. In other regions
this is not the case, suggesting that some other continuum emission process is contributing. An
optically thin slab model producing hydrogen recombination radiation is also discussed as a potential
source of WL emission; it requires temperatures in the range 5,500 - 25,000K, and total energies of
_∼_ 10 [27] ergs s _[−]_ [1] .
_Subject headings:_ Sun: chromosphere — Sun: flares — Sun: photosphere



1. INTRODUCTION

A solar flare with emission in the the visible continuum is classified as a white-light flare (WLF) (Svestka [ˇ]
1966; Neidig 1989). WLF enhancements in the optical continuum against the photospheric background are
typically a few tens of percent (Matthews et al. 2003;
Chen & Ding 2005), although it has been suggested that
the WLF observed by Carrington (1859) had an intensity double that of the quiet photosphere (Metcalf et al.
2003). The relative difficulty of observing a small, localized enhancement against the bright photospheric background led to the notion of WLFs as unusual occurrences
(Neidig 1989). Though still difficult to observe, it is now
clear that WLFs are not as rare as previously thought
and are not just a ‘big flare’ phenomenon. WLFs have
been observed down to _GOES_ class C1.6 (Hudson et al.
2006) using _TRACE_ data, and recently the superposed
epoch analysis of Kretzschmar (2011) suggests that most
flares from _GOES_ classes C to X exhibit continuum enhancement. The optical continuum can account for a
significant proportion of the total energy budget in a
flare (Woods et al. 2004, 2006), though with significant
uncertainties particularly in small events (Kretzschmar
2011). Thus, optical emission is key to understanding
flare physics, and particularly flare energetics. Identification of the emission mechanisms could shed light on
energy transport in solar flares in general.
To be classified as a WLF, an event must exhibit enhancement in the optical _continuum_ . Roughly speaking,
WLFs have enhancements in the continuum at wavelengths _λ >_ 3600 [˚] A (Machado et al. 1989; Neidig 1989).
That is, WLFs are enhancements in the Paschen con

[g.kerr.2@research.gla.ac.uk](mailto:g.kerr.2@research.gla.ac.uk)



tinuum ( _λ >_ 3647 [˚] A), with contributions from part of
the Balmer continuum (912 A [˚] _< λ <_ 3646 [˚] A). The intensity contrast tends to be most pronounced in the
blue - Svestka (1966) reported WLF ribbons as having [ˇ]
a “blueish white color” - and in many cases declines towards longer wavelengths (Svestka 1966; Neidig 1983). [ˇ]
Contrasts in the red part of the visible spectrum can
be three times smaller (Neidig 1989). In some WLFs
the Balmer jump at _λ_ = 3646 [˚] A can be observed, indicating hydrogen recombination radiation (Aller 1963;
Osterbrock & Ferland 2006). ‘Type I’ WLFs exhibit a
Balmer jump, while ‘Type II’ do not (Machado et al.
1986). Three spectra from different WLFs, shown in Neidig & Wiborg (1984) illustrate that not all WLF spectra
have the same properties, with the 10 September 1974
WLF having a Balmer jump (Hiei 1982), the 7 August
1972 WLF having no such jump (Machado & Rust 1974),
and the 24 April 1981 WLF (Neidig 1983) having a very
smoothed-out jump near, but not at, the Balmer jump
location (Neidig 1983). There are insufficient broadband
optical spectra to conclude whether the Balmer jump is
a common feature.
Fang & Ding (1995) investigated three WLFs with
HXR emission, two of which were considered Type I, and
one of which was Type II, and noted several differences
between them (as well as noting that there are WLFs
which present as a combination of the two Types). The
most noteworthy was that peak emission in the continuum of Type I WLFs correlate well in time with the peak
emission in hard X-ray (HXR) and microwave emissions
from the flare, whereas Type II WLF emissions are not
seen to coincide, with a discrepancy of several minutes (in
this case during the impulsive phase, but also reported


2 Kerr & Fletcher



in the gradual phase). The TRACE/RHESSI flares discussed by Fletcher et al. (2007a) showed a strong tendency for good spatial and temporal correlations between
white-light and HXR enhancements, as is also the case
with recent Hinode flares (Watanabe et al. 2010; Krucker
et al. 2011). The close association in these cases between
HXR and optical sources and timing suggests strongly
that the non-thermal electrons that generate flare footpoint HXR emission are also responsible for the WLF
emission.
There is no consensus on the height of WLF emission
in the solar atmosphere. Different models involved
the upper chromosphere, the temperature minimum
region (TMR) and the photosphere (Hudson 1972;
Aboudarham & Henoux 1986; Fletcher et al. 2007b; Xu
et al. 2006, among others). There are two main mechanisms proposed for the generation of WLF emission:
(i) chromospheric free-bound emission and (ii) enhanced
photospheric H _[−]_ continuum emission. Mechanism
(ii) should show spectral properties consistent with a
blackbody; (i) need not show this. Free-bound emission
occurs when hydrogen which is over-ionized during the
flare, by accelerated electrons or other means, recombines (Hudson 1972; Hudson et al. 2010). The Balmer
and (very weak) Paschen jumps have been observed in
WLFs (Machado et al. 1989). This continuum would be
optically thin; a property which has been demonstrated
in one flare by Potts et al. (2010). An enhancement in
the photospheric continuum due to an increase in H _[−]_
opacity following photospheric heating would provide an
enhanced blackbody spectrum. However, a significant
problem is how to heat this region. In the context of
the standard electron beam model, an electron energy
on the order of 100 keV is required to reach the lower
chromosphere (Aboudarham & Henoux 1986), and
around a few MeV in order to reach the _τ_ 5000 = 1
level. It has also been proposed that the photosphere is
heated by radiation originating in the chromosphere or
above (radiative backwarming). Aboudarham & Henoux
(1986) suggested that both emission mechanisms play a
role in different wavelength domains, and that radiative
backwarming would produce modest heating of the photosphere and temperature minimum region, with Balmer
continuum or UV photons responsible for an increase in
the temperature of the TMR of a few hundred kelvin.
So, heating and ionisation in the chromosphere leading
to the hydrogen free-bound continua can also produce a
photospheric radiation enhancement. It may be the case
that a combination of these mechanisms produces WLF
emission, with the strength of each component varying
from flare to flare.


In this paper, we carry out an analysis of WLF emission, and interpret it in the context of two idealized models of WL emission - optically thick radiation of photospheric origins, and an optically thin slab emitting freebound radiation. In Section 2 we describe the observations used and Section 3 the data reduction. The processing necessary to detect and characterise the optical
flare sources is explained in Section 4 and the energetics calculations in 5. Model calculations are presented
in Sections 6 and 7, and we end with Discussion and
Conclusions.



2. OBSERVATIONS

The X2.2 flare SOL2011-02-15T01:56:00 occurred in
NOAA active region 11158. It was the first X-flare of
Cycle 24 and was well observed by various space telescopes. Several studies of the event have been performed
using data from the Solar Dynamics Observatory (SDO,
Pesnell et al. 2012), and the Ramaty High Energy Solar
Spectroscopic Imager (RHESSI, Lin et al. 2002). Using
measurements in the extreme ultraviolet (EUV) from the
Extreme Ultraviolet Variability Experiment (EVE) on
SDO, Milligan et al. (2012) found that the free-bound
continuum at EUV wavelengths was well correlated with
25-50 keV RHESSI lightcurves, and suggested a chromospheric origin. Wang et al. (2012) reported HXR footpoint sources either side of the polarity inversion line,
which appear to follow the two flare ribbons. We focus
on optical observations with the _Hinode_ Solar Optical
Telescope (SOT, Suematsu et al. 2008). Figure 1 shows
the GOES and RHESSI lightcurves for this flare.


Fig. 1.— _RHESSI and GOES lightcurves for the event_


The SOT Broadband Filtergram Imager (BFI) observations between 01:50:21 UT and 01:59:42 UT captured
the peak of the event. The pixel size of the BFI is
0.109 arcseconds, and observations were made in the
red, green and blue continuum filters, at 6684 _±_ 2 [˚] A,
5550 _±_ 2 [˚] A, and 4504 _±_ 2 [˚] A respectively, as well as in the
Ca ii H line at 3968 _._ 5 _±_ 1 _._ 5 [˚] A. The BFI records sequentially at different wavelengths, and cycling through the
three continuum wavelengths and emission lines gives a
cadence per filter of around 19-21 s. Table 1 displays a
summary of the continuum data analyzed. Level-0 data
were downloaded from the _Hinode_ Data Centre, and calibration was performed using the standard SOT routines
in SolarSoft (Freeland & Handy 1998).
The flare occurs in a rotating sunspot group with
a complicated structure that includes penumbral fibrils with a twisted appearance, umbra only partly surrounded by penumbra, and light bridges, all seen in Figure 2. The penumbra, umbra and large scale features in


White light sources in the 2011 Feb 15 flare 3



Red Green Blue
**Wavelength** (6684 _±_ 2) A ~~[˚]~~ (5550 _±_ 2) A ~~[˚]~~ (4504 _±_ 2) A ~~[˚]~~
**Start Time** 01:50:21 UT 01:50:24 UT 01:50:28 UT
**End Time** 01:59:42 UT 01:59:45 UT 01:59:48 UT
**Exposure Time** 0.0512 s 0.0768 s 0.06144 s


TABLE 1
_Summary of 15-Feb-11 Level-0 Continuum_


Fig. 2.— _Calibrated_ Hinode _/SOT image made in the red contin-_

_uum_
the photospheric images have similar appearance across
the three continuum wavebands. Transient features are
likely to be emissions associated with flare footpoints or
with granulation. The granulation causes noticeable variation to the background intensity which must be dealt
with carefully when identifying the flare sources.


3. DATA REDUCTION

The level-0 data were pre-processed using the SolarSoftware (SSW) _Hinode_ routine `fg` _−_ `prep`, which corrects
for ADC offset, dark current, flat-field, and removes hotpixels (e.g. cosmic rays) using a median filter. The
counts (DN px _[−]_ [1] ) were divided by the exposure time for
each frame to give intensity measured in DN s _[−]_ [1] px _[−]_ [1] .
Typical exposure times are given in Table 1 but vary
slightly from frame to frame (on the order of 0.03 %). Ca
ii H images were also pre-processed using this routine.
For a quantitative analysis of the impulsive flare properties we require intensity in physical units, and the observed DN s _[−]_ [1] px _[−]_ [1] must be corrected for the telescope
response function. Conversion factors from DN s _[−]_ [1] to
absolute specific intensity _I_ _λ_ in units of W cm _[−]_ [2] sr _[−]_ [1]
˚A _[−]_ [1] were provided by Dr. T. Tarbell (Dr. T. Tarbell,
_private communication_ 2012). These calibrations by Dr.
T. Tarbell were calculated as follows. The average solar disk spectrum given by the Brault & Neckel 1987
Spectral Atlas available from Hamburg Observatory FTP
site (Neckel 1999), was convolved with the wavelengthdependant instrument response in each SOT channel.
Note the instrument response function from SSW is normalised, so the absolute response is then obtained by
comparing the numerical value of the convolution with
the observed quiet Sun disk centre intensity as measured
on 14 February 2011. This calibration was performed av


eraging over many images of the quiet sun at disk centre,
so the observed intensity (DN s _[−]_ [1] px _[−]_ [1] ) should correspond accurately to a solar spectral atlas (W cm _[−]_ [2] sr _[−]_ [1]
˚A _[−]_ [1] ) at disk centre.
This gives the power per unit area per unit solid angle
over the bandpass of the channel, for each waveband.
Intensities and conversion factors are given in Table 2.
Image frames were co-aligned with the 01:52:43 UT
(frame 10) using the small pore at [225, -215], just north
of the leading spot. This was done in two steps. First,
correction for the larger image jumps was done manually, by overlaying contours of each frame, in each waveband, (R, G, B and Ca ii H), onto the base image and
shifting until the contours lined up with the pore. The
images were then cropped and each crudely coaligned
waveband set was cross-correlated using the SSW routine `fg` _−_ `rigid` _−_ `align` to remove remaining small jitter.
Visual inspection showed that coalignment was accurate
to within 1-2 pixels.


4. OPTICAL FLARE SOURCES


4.1. Locating White Light Flare Pixels

Locating the newly flaring sources in each frame in the
SOT continuum images is challenging due to the bright
photospheric background, and difference imaging must
be used in order to identify the transient, localized flaring sources. However, granulation in the SOT continuum means that base-differencing introduces significant
and growing non-flaring signals to the difference images.
This is somewhat removed by doing running differences,
and we use (i-2) running differences as a compromise between reducing granulation noise and identifying clearly
the flare changes. However, there is still some signal from
the granulation, as can be seen in Figure 3(a), so that applying a simple threshold to the difference images would
still flag many non-flaring pixels.
In order to further reduce the appearance of granulation, before differencing the data were filtered using a
log-unsharp filter. If _I_ is the logarithm of the original image, the log-unsharp filtered image is _I_ _filter_ = _I−I_ _smooth_,
where we used a 10-pixel boxcar smoothing. This filter
enhances the edges of features, which helped to highlight
the flaring sources as required. It also enhances the cell
edges, but since granulation variability in the cell centers
is larger than the edges, differencing these filtered images
effectively suppressed granulation noise.
Figure 3(b) shows the result of this process, and an (i2) differenced image made from the filtered data in Figure 3(c) shows that both flare ribbons can be seen clearly,
whereas the western flare ribbon was not so well defined
in Figure 3(a). A mask created from the Ca ii H emission
seen in Figure 3(d), in which flare ribbons can easily be
identified using an intensity threshold, then further isolated flare brightenings. A masked, filtered difference image is shown in Figure 3(e). The flare enhancements were
most pronounced and most readily identified in the red
filter images, so the flare pixel selection is made based
on the red images. The reason that red sources were
more identifiable in the difference images is likely due
to granulation noise in the background. The red channel difference images were less noisy than green or blue
channel difference images, though the reason for this is
unknown. It is typically the blue wavelengths that show


4 Kerr & Fletcher


**Waveband** **Av. Disk Int.** **Av. SOT Int.** **Conversion Factor**
(Wcm _[−]_ [2] sr _[−]_ [1] A [˚] _[−]_ [1] ) (DN s _[−]_ [1] px _[−]_ [1] )


**Red** 0.2742 36023.8 7.6122 _×_ 10 ~~_[−]_~~ ~~[6]~~

**Green** 0.3541 24236.6 1.4610 _×_ 10 _[−]_ [5]

**Blue** 0.4316 22558.1 1.9133 _×_ 10 _[−]_ [5]


TABLE 2
_Disk intensities from the Brault & Neckel spectral atlas, Average SOT intensities measured on 14-Feb-2011, and the resulting SOT_
_conversion factors (Dr. Ted Tarbell, private communication 2012)._


(a) Difference image (b) Filtered image


(c) Difference of filtered image (d) Ca ii H emission


(e) Masked difference (f) Masked difference


Fig. 3.— _Image processing steps for frame 10 in the red continuum: (a) A difference image, made by subtracting frame 8, illustrating_
_the granulation noise. (b) Log-unsharp mask filter applied to frame 10. (c) Difference image of the filtered frames 10 and 8. (d) The Ca_ ii
_H flare ribbons used as a mask. (e) The mask applied to image (c). (f) Examples of the pixel groups. Groups were then associated with_
_either the eastern ribbon, or the western ribbon_


White light sources in the 2011 Feb 15 flare 5



greater enhancement (Neidig 1989), and this indeed observed in the eastern ribbon for this flare, but not the
western (c.f Section 4.2). For the subsequent temperature and intensity analyses, the same pixel locations are
used in the (co-aligned) green and blue filters.
Groups of WLF pixels were thus identified, and boxes
drawn around the pixel groups (Figure 3(f) illustrates
three such pixel groups) and the mean and standard deviation of the processed (masked, filtered difference) images inside the each of the boxes were calculated. Pixels
within each box with values greater than the local mean
plus _n_ standard deviations were identified as WLF pixels, where _n_ was allowed to take values 1, 2, 3, or 4, to
see the effects of different flare pixel detection criteria.
Upon visual comparison to the difference images, it was
decided that the 4- _σ_ detection threshold was too high;
many flare pixels visible to the eye were not automatically identified. The WL emission appears as ribbon-like
structures, which are a subset of the Ca ii H ribbons in
Figure 3(d). The WL sources identified were ‘assigned’
to a ribbon (East or West) depending upon their location in the image, in order to analyse the WL ribbons as
separate structures, seen Figure 3(f).
Figure 4 shows the flare foopoints overlaid on the continuum data, where the color represents time. These
pixels are identified using the criterion that their intensity is 2 _σ_ above the mean in the processed data. There
are three main ribbon sections. The eastern ribbon (ER)
between _x_ = [160” _,_ 190”] and above _y_ = _−_ 246”, is apparently split in two, being visible in the spot umbrae but
not in the lightbridge area, though this may be simply
due to low contrast in the lightbridge making detection
difficult. The eastern ribbon moves to the north. The
western ribbon (WR) is split in two, with one section
(WR1) in the western sunspot, and the other (WR2) in
a small portion of umbra, centred at [180” _, −_ 255”]. The
western ribbon moves to the south, into the umbra. WR2
was more difficult to observe, and less data was collected
in this region (again, this could be due to contrast issues).
Note that not every frame contained newly brightened
WLF pixels and that after 01:58UT no new WLF sources
were identified.
Uncertainties on the intensity in any one frame are
present due to uncertainties in identifying WLF pixels,
_σ_ _pixel_ . This can originate from both mis-identification of
flare pixels locations and misalignment of frames. The
size of _σ_ _pixel_ was estimated from the spread in intensities
obtained by shifting the WLF pixel mask by 2 pixels, in
each direction (x,y), resulting in 9 values for each shift
(including the (0,0) shift in each case). The standard
deviation of the intensities resulting from this shifts is
_σ_ _pixel_ . The values of _σ_ _pixel_ were added in quadrature
with photon counting error, _σ_ _phot_ providing the total uncertainty in WL intensity, _σ_ _I_ .


4.2. Optical Lightcurves

As described in Section 4.1, we have identified the
_newly brightened_ pixels in each frame. For each set of
new sources identified (e.g. those that first brighten in
Frame _i_ ), the temporal evolution of these WLF sources
was measured, with the intensity defined by summing
the intensity of the WLF pixels divided by the number
of flaring pixels. In subsequent analysis we refer to the
sources by the frame in which they initially brighten.



Flare excess lightcurves are shown in Figure 5 (east ribbon) and Figure 6 (western ribbon) - that is, the source
background subtracted source intensity. Typical error
bars are shown in the corner of each panel. Background
subtraction for early frames was difficult because the flare
had already began before SOT started making observations and post-flare observations were not available.
However, since the flare progresses through the field of
view it was possible to get an estimate of background
intensity for sources that brighten in later frames.
Some frames display ambiguous behaviour (particularly in the western ribbon, and in early frames for which
a good background is not available), however around the
peak of the HXR emission ( _≈_ frames 4 to 18) the excess
lightcurves show clear flare signatures with a contrast of
a few tens of percent observed.
All three wavebands increase simultaneously within the
cadence of each filter _∼_ 20 s, though it is interesting to
note that in some frames the red continuum passband
seems to peak shortly before the green and blue (the reason for this is unknown and is presently under investigation). The rise is rapid, with the impulsive peak lasting
around 1-2 minutes, and is followed by a long decay. This
is similar to the profiles associated with heating (Hudson
2007; Qiu et al. 2010; Fletcher et al. 2011). Other authors (e.g. Matthews et al. 2003; Jess et al. 2008) noted
similar timings for other WLFs.
The regions remained enhanced for a significant period of time following the peak. The survey of _Yohkoh_
WLFs by Matthews et al. (2003) showed similar contrasts
for energetic flares with footpoints in the penumbra or
umbra, similar to our event. All three continuum wavelengths observed by the SOT are in the Paschen continuum (i.e. longwards of the Balmer jump), and previous observations suggest that lower contrasts occur there
than wavelengths shortward of the Balmer jump where
100% contrasts have been seen (Neidig 1983). Due to the
relatively low cadence of the data, it is also possible that
the peaks have been smoothed, reducing the maximum
intensity and the measured contrast.
Type I WLFs are typically associated with the impulsive phase, whereas Type II WLFs can be associated with
the gradual phase (Fang & Ding 1995), and comparing
with the HXR curves in Figure 1, we see that all WLF
enhancement occurs within the impulsive phase of the
emission suggesting a Type 1 WLF.
Section 5, which discusses the WL energy output from
the flare, uses all of the identified WL emission. However, this WLF was difficult to detect, and was a reasonably weak WL emitter (evidenced by how difficult it
was to detect), which could explain some of the features
in the lightcurves, and so for the subsequent analysis of
the physical properties of WLF emission (Section 6 and
Section 7) we present one set of flaring source from each
ribbon that displays unambiguous behaviour. We select
sources identified in Frame 11 from the eastern ribbon,
and sources identified in Frame 9 from the western ribbon.


5. MEASURED OPTICAL POWER

Using the time history of each identified WL pixel we
investigated the power radiated and the total energy released in each WL channel over the observation period.
The background-subtracted intensity, _I_ _f,λ_ was used to


6 Kerr & Fletcher


Fig. 4.— _White light flare footpoints overlaid on a red continuum image._



measure the WLF instantaneous power in each passband,
_P_ _λ_ . _I_ _f,λ_ is defined as the flare excess intensity emitted
at _λ_ over a unit solid angle, per unit area _A_ across the
width of the passband ∆ _λ_ . Assuming isotropic radiation,
the power emitted is then


_P_ _λ_ = _πI_ _f,λ_ _A_ ∆ _λ_ (1)


In each frame the WLF pixels were identified and using Equation 1 the power of each pixel was calculated
over the duration of the SOT observations. Integrating
over time returned the energy produced by that pixel
over the course of the observations. Summing the energy
from each identified pixel gave the total energy emitted in
each SOT passband over the almost 10 minutes of observations. Table 3 shows energies on the order of 10 [25] ergs
in each passband. The passbands are around 4 A wide, [˚]
so scaling up to a whole WL range of _∼_ 2000 A the total [˚]
energy in WL would be expected to be around three orders of magnitude greater (i.e on the order 10 [28] _[−]_ [29] ergs).
If background subtraction is not carried out, an energy
per SOT channel is typically 10 [26] _[−]_ [27] ergs over the 10
minutes observed.
No SOT observations beyond 01:59UT were available,
but the lightcurves show a long decay phase that could
extend for much longer. Additional energy may have
been emitted as WL for an unknown period following
the available observational time window, increasing the
total energy. Milligan et al. (2012) report EUV emission
in this flare with a decay that lasts for over an hour after
the end of the SOT observations.


6. OPTICALLY THICK MODELING

We now return to the main topic of investigating the
properties of the WL sources, using Frame 11 from ER,
and Frame 9 from WR.
The first model considered was that of an optically



**Energy (ergs):** **Red** **Green** **Blue**


**1** _σ_ **threshold** 7.6 _×_ 10 ~~[25]~~ 7.3 _×_ 10 ~~[25]~~ 5.3 _×_ 10 ~~[25]~~

**2** _σ_ **threshold** 1.8 _×_ 10 [25] 1.7 _×_ 10 [25] 1.2 _×_ 10 [25]

**3** _σ_ **threshold** 5.0 _×_ 10 [24] 3.5 _×_ 10 [24] 2.4 _×_ 10 [24]


TABLE 3
_Energy emitted in the SOT red, green and blue channels between_
_01:50 to 01:59. Rows correspond to values obtained setting_
_different thresholds for identification of the flaring pixels._


thick blackbody source. A patch of local temperature
enhancement would produce an increase to the WL radiation emitted by that patch from enhanced H _[−]_ opacity.
We do not address the source of the required heating.


6.1. Source Temperature

The temperature of the WL sources was determined in
two ways. The color temperature was obtained using filter ratios, and the RGB intensity values were also fitted
to a blackbody curve, to determine the effective temperature _T_ eff . If WL emission was from a blackbody then
all of these temperatures should be consistent within errors. In this analysis, the pre-flare background was not
subtracted from the flare sources, consistent with the assumption of an optically thick source, the temperature
of which increases during the flare.


6.1.1. Filter Ratio Method


The Planck function



_B_ _λ_ ( _T_ ) = [2] _[hc]_ [2]



(2)
exp ~~�~~ _λkhc_ _b_ _T_ ~~�~~ _−_ 1




_[hc]_ 1


_λ_ [5] _hc_


White light sources in the 2011 Feb 15 flare 7


Fig. 5.— _Lightcurves showing flaring emission from ER sources._ _The frame number refers to the frame in which sources were first_
_identified. The typical error bar size in each frame is shown._


8 Kerr & Fletcher


Fig. 6.— _Lightcurves showing flaring emission from WR sources. The frame number refers to the frame in which sources were first_
_identified. The typical error bar size in each frame is shown._


White light sources in the 2011 Feb 15 flare 9


Fig. 7.— _The variation of the SOT blue to green filter intensities_
_as a function of blackbody temperature, illustrating the filter ratio_
_method for determination of source temperature_



was used to calculate model emission at 6684 [˚] A, 5550 [˚] A,
and 4504 A. These are [˚] _B_ _R_ 6684, _B_ _G_ 5550, and _B_ _B_ 4504, respectively, at temperatures in the range T _∈_ [0, 20000] K.
The observed intensities are the convolution of the
Planck function with the filter passband function, however as the width of the passbands for each of the filters is
the same and they are narrow and symmetric we can assume that the intensity does not vary significantly across
the passbands (this assumption was tested against gaussian filters which are good approximations to the filter
shapes, which resulted in differences of much less than
1%).
With three filters, two independent ratios can be calculated:



_R_ _BG_ ( _T_ ) = _[B]_ _[B]_ [4504] [(] _[T]_ [)]




[4504] (3)

_B_ _R_ 6684 ( _T_ )




_[B]_ _[B]_ [4504] [(] _[T]_ [)] _R_ _BR_ ( _T_ ) = _[B]_ _[B]_ [4504] [(] _[T]_ [)]

_B_ _G_ 5550 ( _T_ ) _[,]_ _B_ _R_ 6684 ( _T_ )



(a) East ribbon temperature


(b) West ribbon temperature


Fig. 8.— _Temperatures of WL sources from Frame 11 (ER) and_
_Frame 9 (WR), determined using the filter ratio method, and the_
_the blackbody fitting method. Coloured crosses show the colour_
_temperatures, while black diamonds show the effective tempera-_
_ture._


mean, but results were similar using 1- or 3- _σ_ thresholds.
Figure 8(a,b) shows the color temperature for each filter ratio measurement and the associated errors. Temperature increases of _≈_ 200 Kelvin were observed.
The filter ratio results suggest that, to within the uncertainty in the data, the color temperatures were consistent in both the eastern and western ribbons, though the



The curve _R_ _BG_ is shown in Figure 7, with the observed
filter ratios at a number of time steps overlaid. As images in each filter were not simultaneous the ratios were
made with the closest-in-time pairs, with RGB channels
separated by _≈_ (3-6) s. The error, _σ_ _time_, in the measured
ratio due to this lack of simultaneity was estimated by
assuming that the intensity in each filter varied linearly
between exposures (separated by _≈_ (19-21) s), providing
an estimate of the maximum variation of intensity over
the (3-6) seconds offset between exposures in different
filters. The timing error and the error on intensity are
summed in quadrature, and used to calculate the error
on the filter ratios. Using the upper and lower estimates
of the filter ratios, an error on the colour temperature
was measured. These uncertainties are large, and are
mostly due to systematic errors, which are the pixel detection and timing offset. It is hoped that a flare will be
observed with WL sources that are easier to identify can
help to reduce these systematic errors, in order to clarify
the results.
Using these measured filter ratios, the temperature of
the emitting region could be determined by comparing
the results to the model filter ratios. This was done using
a threshold for identifying the sources of 2 _σ_ above the


10 Kerr & Fletcher



temperatures obtained from _R_ _BR_ were generally slightly
higher than those from _R_ _GB_ in the eastern ribbon and
vice versa in the western ribbon. This could correspond
to the sources not being strictly blackbody but having
temperature and opacity structure. For a discussion
of the consistency with effective temperature see Section 6.1.2.
Kretzschmar (2011) performed a similar analysis with
full Sun fluxes, using blue and green passbands, and
found a WLF colour temperature larger than we observe
with this flare ( _≈_ 9000 K compared with _≈_ 5000-6000 K).
The reason behind the difference between these temperature values is unknown, though we note that the flare
analysed in our paper, though a very strong flare in HXR,
was not a very strong WL emitter (as evidenced by difficulty of detecting the WL pixels). The WLFs identified
by Kretzschmar (2011) from full sun fluxes were likely to
be have been very much stronger, being observable over
the full Sun background. A stronger WL emitter would
presumably be at a higher temperature (certainly if a
blackbody source). Additionally, Watanabe et al. (2013)
investigated a WLF occurring on 27 Janurary 2012, using Hinode/SOT, and measured a similar temperature to
our results.


6.1.2. Blackbody Fitting


Effective temperatures characterizing the SOT data
were determined by fitting the Planck function, calculated for each of the SOT filters over the range
T _∈_ [0,20000] K, and minimising the _χ_ [2] statistic:



Fig. 9.— _The power emitted by ER Frame 11 and WR Frame 9_
_based on calculated blackbody temperatures._


areas thresholded at intensity levels n- _σ_ above the mean,
the power _P_ = _σT_ eff [4] _[A]_ [ was calculated for the three cases.]
This would be the energy emitted by WL sources per
unit time during the impulsive phase. Figure 9 shows
the blackbody power of WL sources (Frame 11 in eastern ribbon, and Frame 9 in western ribbon), based on
temperatures derived in the previous section, which are
typically _≈_ 10 [26] ergs s _[−]_ [1] .
We compare the _observed_ power of these WL sources
with those calculated using the blackbody model with
the effective temperatures. From the specific intensity
per pixel, the total WLF instantaneous power in each
passband, _P_ _λ_, was measured, via Equation 1, and shown
in Figure 10(a,b) for the ER and WR. The total error on
intensity is described in Section 4.1. _I_ _λ_, the full intensity measured (i.e. background + flare enhancements)
was used in order to compare to the blackbody model.
Power was typically on the order _≈_ 10 [23] ergs s _[−]_ [1], in
each SOT filter. The power emitted over the whole WL
spectrum would then be expected to be on the order of
10 [26] ergs s _[−]_ [1] . This is consistent with values obtained
from the blackbody model.


7. HYDROGEN FREE-BOUND RADIATION

A simple chromospheric slab model was also investigated, which assumes that WL emission is produced
from an optically thin source sitting above the photosphere and that no radiative backwarming of the photosphere was present. Subtracting the pre-flare intensities
from the flare sources then determines the flare enhancements. This optically thin source was modelled simply
as a slab with thickness L, uniform electron density n _e_,
and isothermal temperature T.
Following Aller (1963), Kowalski (2012) and
Hiei (1982) the hydrogen free-bound intensity,
_I_ _λ,_ fb ergs s _[−]_ [1] cm _[−]_ [2] sr _[−]_ [1] A [˚] _[−]_ [1] is the product of the
emission coefficient, _j_ _λ,_ fb (ergs s _[−]_ [1] cm _[−]_ [3] sr _[−]_ [1] [ ˚] A _[−]_ [1] ), and
the slab thickness, L (cm).



_χ_ [2] = �

_i_ = _r,g,b_



( _I_ _i_ _−_ _B_ _i_ ) [2]

(4)
_σ_ [2]
_I,i_



Where _σ_ _I_ was the error on intensity.
Figure 8(a,b) shows the results of this (black diamonds) plotted with the filter ratio results for comparison. Errors on these temperatures are the blackbody
temperatures for the upper and lower values of intensity.
The eastern ribbon, for the most part, shows good consistency between the two-filter color temperatures and the
effective temperature. While the magnitude of effective
temperature is lower, the values are within the error of
the colour temperatures. T eff determined for the western
ribbon shows the same overall behavior at late stages, but
is not as large as the temperatures measured using the
filter ratios. The western ribbon might not be emitting
as a blackbody, or perhaps blackbody emission may be
a weak component in combination with another source
such as free-bound emission. Alternatively, the flare’s
position on the boundary of umbra/penumbra place it in
a location of high temperature gradient (flare enhancement not withstanding) so that a single temperature is
a poor characterization of the overall source. The reason
for the difference between the behaviour of _T_ _c_ and _T_ _e_ in
the western ribbon behaviour prior to flare onset is not
known, but could be due to noise in the data, enhanced
when dividing the intensities.


6.2. WL Power - Optically Thick Assumption
Stefan-Boltzmann’s law, _F_ = _σT_ eff [4] [was used to find]
the total integrated flux emitted by a blackbody at the
temperatures _T_ eff obtained from the data. Using source


White light sources in the 2011 Feb 15 flare 11


7.1. Parameter Constraints

There are three unknown parameters in Equation 5

            - the temperature, density and slab thickness. Our assumption is that I _λ,fb_ is the background-subtracted intensity, which is known for three SOT channels.
Equation 5 is rearranged to Equation 6:



4 _π ×_ 10 [14] _λ_ [2]
_n_ [2] _e_ _[L]_ [ =] 5



_λT_ _[×]_ [10] [8] ~~�~~ _n_ [3] _T_ [3] _[/]_ [2] _I_ _λ,_ fb (6)



1 _._ 58 _×_ 10 5
6 _._ 48 exp ~~�~~ _n_ [2] _T_



_×_ 10 5 _−_ [1] _[.]_ [44] _[×]_ [10] [8]

_n_ [2] _T_ _λT_



(a)


(b)


Fig. 10.— _The instantaneous power emitted in WL calculated_
_using 2σ dataset._



�



_−_ 14
6 _._ 48 _×_ 10
_I_ _λ,_ fb = _j_ _λ,_ fb _L_ =
� 4 _πλ_ [2]



2
_n_ _e_ _[T]_ _[ −]_ [3] _[/]_ [2]
� � _n_ [3]



1 _._ 58 _×_ 10 5
exp
� _n_ [2] _T_



5
_×_ 10

_−_ [1] _[.]_ [44] _[ ×]_ [ 10] [8]
_n_ [2] _T_ _λT_



_L_ (5)
�



and, for each of the observed _I_ _λ,_ fb, values of _n_ [2] _e_ [L were]
calculated for a range of temperatures T _∈_ [4000 _,_ 3 _×_
10 [4] ] K. These will be referred to as n [2] e [L] _[|]_ _[λ,]_ [obs] [(the errors]
on the red, green and blue intensity measurements were
as described in previous sections.) Examples of these
values are plotted in Figure 11. An overlapping section of
the curves corresponding to the red, green and blue filters
indicates a common region of _n_ [2] _e_ _[L]_ [ and] _[ T]_ [ constrained by]
all three filters. In the example shown, at temperatures
above 2 _×_ 10 [4] K, there are no values of _n_ [2] _e_ _[L]_ [ and] _[ T]_ [ for]
which the curves overlap. For all frames, temperatures
were typically in the range _≈_ 5500-20,000 K, but could
go as high as _≈_ 25,000 K and low as _≈_ 4500 K.
The temperatures bounding this overlap region were
recorded, as was the temperature that had the closest
overlap (this point of overlap was not always as close as
in Figure 11). It should be noted that this model produced overlap regions when the intensity excess was suitably large, usually around the flare onset. Prior to the
first detection the flare in each frame, this method was
not as accurate and sometimes no overlap regions were
present. This could indicate that the WL emission at
certain stages was not well described by this free-bound
model.
The values of temperature bounding this overlap are
the upper and lower limits permitted by both the model
and observed intensity. Plotting values of n [2] e [L] _[|]_ [model] [(cal-]
culated from a range of densities and slab thicknesses)
against slab thickness, and overlaying the minimum and
maximum value of n [2] _e_ [L] _[|]_ _[λ,]_ [obs] [for reasonable temperatures]
in Figure 12 indicates the range of possible values of density and slab thickness.
Figure 12, shows curves of n [2] e [L] _[|]_ [model] [plotted for a]
range of _n_ _e_ values, and shows that for temperatures allowed by the model, _n_ _e_ _≈_ 10 [13] _[−]_ [14] cm _[−]_ [3], depending on
slab thickness. It is likely that the slab is in the thinner range of values plotted, suggesting a lower limit of
around 10 [13] cm _[−]_ [3], for a slab a few hundred km thick,
and an upper limit of around 10 [14] cm _[−]_ [3] for a thickness
100 km or less. According to models, such electron densities are found only low in the atmosphere in non-flaring
chromospheres. However, they could be generated by
complete ionisation of the middle chromosphere. Electron densities of 10 [13] cm _[−]_ [3] have previously been found
by Cheng et al. (1981), using ions with a characteristic
formation temperature of 60 _,_ 000 _−_ 100 _,_ 000K, and the
inferred higher density and lower temperature we find is
not inconsistent with this.


7.2. WL Power - Optically Thin Assumption

For each value of temperature within the overlap region
in Figure 11, the upper and lower estimates of n [2] e [L] _[|]_ _[λ,]_ [obs]



_λT_



In Equation 5, _λ_ is the wavelength ( [˚] A), n _e_ is the density
(cm _[−]_ [3] ), T is the temperature (K), and _n_ is the principal quantum number of the energy level in the hydrogen
atom to which the electron recombines ( _n_ = 3 in our
case).
This expression assumes ionisation equilibrium, a
Maxwellian velocity distribution, that n e = n i, and the
Gaunt factor is _∼_ 1. These assumptions should be kept
in mind when interpreting results.


12 Kerr & Fletcher



Fig. 11.— _Example of temperature constraints in the simple free-_
_bound slab model. Area of overlap highlights the range of possible_
_values for n_ [2] _e_ _[L, and is bounded by the upper and lower estimate of]_
_temperature._


Fig. 12.— _Range of possible values of n_ [2] _e_ _[L][|]_ _model_ _[as a function of]_
_slab thickness. Curves are labelled according to the density used in_
_the calculation. Horizontal lines show the maximum and minimum_
_observed values for n_ [2] _e_ _[L][|]_ _λ,obs_ _[from a sensible temperature range]_
_based on Figure 11._


(the value of n [2] e [L] _[|]_ _[λ,]_ [obs] [along the continuous white lines)]
were used in Equation 5 to produce model free-bound optically thin continuum spectra over a wavelength range
_λ ∈_ [0-16000] A. This was repeated for each time step. [˚]
An example free-bound spectrum is shown in Figure 13.



Fig. 13.— _Example of a Hydrogen free-bound spectrum._


In this figure intensity has been normalized and temperature set to 8500 K.
Integrating these spectra over wavelength at each
time step yields the instantaneous energy flux,
_F_ fb ergs s _[−]_ [1] cm _[−]_ [2] sr _[−]_ [1] .
In the optically thin model ( _τ ≪_ 1) radiation emitted
within the flaring slab is not attenuated, so the instantaneous power was calculated by multiplying the emitting
area by F _fb_, and by _π_ to account for emission in all directions.
_P_ _fb_ = _πAF_ _fb_ (7)


_P_ fb was calculated at each time step, for each temperature value, and for the upper and lower limits, providing
a range of possible power values since the actual temperature of the emitting slab was not known. This range is
plotted in Figure 14.
The power was measured as being P fb _∼_ 10 [27] ergs s _[−]_ [1],
somewhat higher than the values determined assuming a
blackbody source.
Figure 14(a,b) shows the evolution of temperature and
of instantaneous power of two sources we have been
studying. The temperature plotted is the value for which
the overlap of constraints from the red, green and blue
channels was closest, but it should be remembered that
there was a range of temperatures allowed as described
above, which is represented as error bars in this plot.
Power is presented as upper and lower limits since the
density and slab thickness were not known. These plots
exhibit the same general trends as observed previously,
with the temperature in the western ribbon again being
more ambiguous.


8. DISCUSSION AND CONCLUSIONS

We have analysed the event SOL 15 February 2011
using _Hinode_ SOT/BFI continuum data and _RHESSI_
HXR data. Isolating flare footpoints in SOT red, green
and blue continuum filters, and using reference spectra


White light sources in the 2011 Feb 15 flare 13



(a)


(b)


Fig. 14.— _(a) The most probable temperature of WL sources,_
_with ranges plotted as error bars, using the simplified free-bound_
_model. (b) The upper and lower limits of instantaneous power from_
_the free-bound model_


to provide the absolute SOT calibration, as described in
Section 3, we determine the flare intensity, optical luminosity and footpoint temperature under the assumption
of (i) blackbody emission from the photosphere, and (ii)
hydrogen recombination radiation from an optically-thin
slab. We investigated one set of WL sources identified
as first brightening in Frame 11 from the eastern ribbon,
and one set of WL sources identified as first brightening in Frame 9 in the western ribbon, in order to show
typical WLF characteristics in this event.
Under assumption (i) we find temperature increases of
approximately 200 K, whereas (ii) leads us to conclude
a slab temperature in the range [5,500 - 25,000] K, with
_T ≈_ 20 _,_ 000 K at the peak . In the eastern ribbon color
temperatures and effective temperature agree within errors, consistent with a blackbody interpretation (with the
western ribbon showing some ambiguity). We have also



calculated the flare optical power radiated under model
assumptions (i) and (ii), finding an instantaneous power
emitted by the newly brightened sources in the range
10 [26] ergs s _[−]_ [1] for a blackbody source and 10 [27] ergs s _[−]_ [1]
for the free-bound slab. The observed radiated power was
measured to be consistent with the blackbody model and
the total energy emitted by WL over the course of the observations was found to be on the order of 10 [(28] _[−]_ [29)] ergs.
A photospheric origin for flare WL emission is difficult
to explain, but is nonetheless implied by the consistency
of color and effective temperatures in the eastern ribbon,
and by considering the observed power output compared
to model power output. Previous observations of a continuum enhancement near opacity minimum in the near
infra-red (Xu et al. 2004) support a source in the lower atmosphere, and Watanabe et al. (2013) recently reported
finding WL sources with a similar temperature increase
as we observe here, suggesting a photospheric origin
(though with with the different SOT channels separated
in height). Hiei (1982) proposed an upper photospheric
origin for flare optical emission, following observations of
a temperature increase of a few hundred kelvin (consistent with our observations), and temperature-minimum
heating is also implied by analysis of spectral line profiles (Metcalf et al. 1990a,b). Fletcher et al. (2007a) and
Watanabe et al. (2010) demonstrated that with an electron beam cutoff around 20-30 keV, there is sufficient
power in electrons to explain the flare WL emission. But
the power-law spectrum means that the beam energy is
concentrated around the cutoff, and such electrons certainly cannot reach the photosphere.
Our second model is an optically thin slab producing
an enhanced free-bound continuum, as a result of heating or possibly direct collisional ionisation with beam
electrons, but without allowing this continuum to produce backwarming of the photosphere. Our constraints
suggest a density of 10 [13] _[−]_ [14] cm _[−]_ [3], typical of midchromosphere. However, the temperature we find means
this region must be heated. From the temperature constraints, total power and energy integrated across the
free-bound continuum could also be estimated. The energy required is about an order of magnitude higher
than those required by the optically thick model, but in
terms of beam transport, a mid-chromosphere source is
less challenging to explain than is a photospheric source.
However, in other flares even this presents some problems
(e.g. Fletcher et al. 2007b). An alternative source of midchomosphere heating may be by Alfv´en wave damping as
explored by Emslie & Sturrock (1982) and more recently
by Russell & Fletcher (2013), who found it to be a viable heating mechanism for the temperature minimum
region.
A model combining the radiation from a free-bound
source and its radiative backwarming of the photosphere
is a possibility that we have not considered here. Isobe
et al. (2007) suggests that a ‘core and halo’ structure
in footpoints, as observed also by Xu et al. (2006) and
Neidig et al. (1993), is consistent with such a model. Inspecting our flare pixels identified using thresholds 1-,2-,
and 3- _σ_ above non-flaring levels shows that the brightest WL footpoint locations are in the middle of the larger
area 1 _σ_ results, illustrated in Figure 15. The implication
could be that the main energy deposition is into a small


14 Kerr & Fletcher


note that the decay timescales are similar to models of
photospheric cooling, which would seem to favour the
model of a photospheric blackbody enhancement.
It is essential that we obtain a deeper understanding of
white light flares, in particular that we conclusively identify the primary emission mechanism of the energetically
dominant optical and UV continuum radiation. WL enhancements are not simply a ‘Big Flare Syndrome’ and
are not unusual events, and we need to understand the
low-energy continuum emission to fully appreciate flare
energy transport mechanisms. This will require both
imaging and spectroscopic observations of chromospheric
flare emission, and numerical modelling of the radiative
transfer.



Fig. 15.— _A comparison of the different thresholds - colored_
_contours are 1-σ data, and the black lines are contours drawn using_
_2-σ data._

central area of each flare footpoint.
The flare peak duration is around one minute, and the
flare excess decays over the 5-10 minutes following the
flare peak for which the optical data are available. Similar time profiles were observed by Xu et al. (2006) who
find a typical cooling time of 30 seconds (followed by a
second stage lasting several minutes) in their 2 second
cadence data and around 2 minutes (again, followed by
a longer second stage) in their 1 minute cadence data.
Our timings seem largely consistent. Xu et al. (2006)



Acknowledgments: The authors would like to thank
the anonymous referee for comments that have improved the
clarity and quality of the paper, Dr. Ted Tarbell for calculating the Hinode/SOT response for us, and Drs. Hugh
Hudson and Petr Heinzel for useful discussions. This research
was improved following discussions between participants at an
International Space Science Institute (ISSI) team meeting on
Chromospheric Flares held at ISSI in Bern, Switzerland. GSK
acknowledges financial support of a postgraduate research
scholarship from the College of Science and Engineering at
the University of Glasgow. LF acknowledges financial support
by the European Commission through HESPE (FP7-SPACE2010-263086) and from STFC grant ST/l001808. _Hinode_ is
a Japanese mission developed and launched by ISAS/JAXA,
collaborating with NAOJ as a domestic partner, NASA and
STFC (UK) as international partners. Scientific operation of
the _Hinode_ mission is conducted by the _Hinode_ science team
organized at ISAS/JAXA. We are grateful to the data team
for the open data policy.



REFERENCES



Aboudarham, J. & Henoux, J. C. 1986, A&A, 156, 73
Aller, L. H. 1963, Astrophysics. The atmospheres of the sun and
stars, 2nd edn. (Ronald Press)
Carrington, R. C. 1859, MNRAS, 20, 13
Chen, Q. R. & Ding, M. D. 2005, ApJ, 618, 537
Cheng, C.-C., Tandberg-Hanssen, E., Bruner, E. C., et al. 1981,
ApJ, 248, L39
Emslie, A. G. & Sturrock, P. A. 1982, Sol. Phys., 80, 99
Fang, C. & Ding, M. D. 1995, A&AS, 110, 99
Fletcher, L., Dennis, B. R., Hudson, H. S., et al. 2011,
Space Sci. Rev., 159, 19
Fletcher, L., Hannah, I. G., Hudson, H. S., & Metcalf, T. R.
2007a, ApJ, 656, 1187
Fletcher, L., Hannah, I. G., Hudson, H. S., & Metcalf, T. R.
2007b, in Astronomical Society of the Pacific Conference Series,
Vol. 368, The Physics of Chromospheric Plasmas, ed.
P. Heinzel, I. Dorotoviˇc, & R. J. Rutten, 423
Freeland, S. L. & Handy, B. N. 1998, Sol. Phys., 182, 497
Hiei, E. 1982, Sol. Phys., 80, 113
Hudson, H. S. 1972, Sol. Phys., 24, 414
Hudson, H. S. 2007, in Astronomical Society of the Pacific
Conference Series, Vol. 368, The Physics of Chromospheric
Plasmas, ed. P. Heinzel, I. Dorotoviˇc, & R. J. Rutten, 365
Hudson, H. S., Fletcher, L., & Krucker, S. 2010,
Mem. Soc. Astron. Italiana, 81, 637
Hudson, H. S., Wolfson, C. J., & Metcalf, T. R. 2006, Sol. Phys.,
234, 79
Isobe, H., Kubo, M., Minoshima, T., et al. 2007, PASJ, 59, 807
Jess, D. B., Mathioudakis, M., Crockett, P. J., & Keenan, F. P.
2008, ApJ, 688, L119
Kowalski, A. F. 2012, PhD thesis, University of Washington
Kretzschmar, M. 2011, A&A, 530, A84
Krucker, S., Hudson, H. S., Jeffrey, N. L. S., et al. 2011, ApJ,
739, 96



Lin, R. P., Dennis, B. R., Hurford, G. J., et al. 2002, Sol. Phys.,
210, 3
Machado, M. E., Avrett, E. H., Falciani, R., et al. 1986, in The
lower atmosphere of solar flares, p. 483 - 488, ed. D. F. Neidig,
483–488
Machado, M. E., Emslie, A. G., & Avrett, E. H. 1989, Sol. Phys.,
124, 303
Machado, M. E. & Rust, D. M. 1974, Sol. Phys., 38, 499
Matthews, S. A., van Driel-Gesztelyi, L., Hudson, H. S., & Nitta,
N. V. 2003, A&A, 409, 1107
Metcalf, T. R., Alexander, D., Hudson, H. S., & Longcope, D. W.
2003, ApJ, 595, 483
Metcalf, T. R., Canfield, R. C., Avrett, E. H., & Metcalf, F. T.
1990a, ApJ, 350, 463
Metcalf, T. R., Canfield, R. C., & Saba, J. L. R. 1990b, ApJ, 365,
391
Milligan, R. O., Chamberlin, P. C., Hudson, H. S., et al. 2012,
ApJ, 748, L14
Neckel, H. 1999, Sol. Phys., 184, 421
Neidig, D. F. 1983, Sol. Phys., 85, 285
Neidig, D. F. 1989, Sol. Phys., 121, 261
Neidig, D. F., Kiplinger, A. L., Cohl, H. S., & Wiborg, P. H.
1993, ApJ, 406, 306
Neidig, D. F. & Wiborg, Jr., P. H. 1984, Sol. Phys., 92, 217
Osterbrock, D. E. & Ferland, G. J. 2006, Astrophysics of Gaseous
Nebulae and Active Galactic Nuclei, 2nd edn. (Unversity
Science Books)
Pesnell, W. D., Thompson, B. J., & Chamberlin, P. C. 2012,
Sol. Phys., 275, 3
Potts, H., Hudson, H., Fletcher, L., & Diver, D. 2010, ApJ, 722,
1514
Qiu, J., Liu, W., Hill, N., & Kazachenko, M. 2010, ApJ, 725, 319
Russell, A. J. B. & Fletcher, L. 2013, ApJ, 765, 81


White light sources in the 2011 Feb 15 flare 15



Suematsu, Y., Tsuneta, S., Ichimoto, K., et al. 2008, Sol. Phys.,
249, 197
ˇSvestka, Z. 1966, Space Sci. Rev., 5, 388
Wang, S., Liu, C., Liu, R., et al. 2012, ApJ, 745, L17
Watanabe, K., Krucker, S., Hudson, H., et al. 2010, ApJ, 715, 651



Watanabe, K., Shimizu, T., Masuda, S., Ichimoto, K., & Ohno,
M. 2013, ApJ, 776, 123
Woods, T. N., Eparvier, F. G., Fontenla, J., et al. 2004,
Geophys. Res. Lett., 31, 10802
Woods, T. N., Kopp, G., & Chamberlin, P. C. 2006, Journal of
Geophysical Research (Space Physics), 111, 10
Xu, Y., Cao, W., Liu, C., et al. 2006, ApJ, 641, 1210
Xu, Y., Cao, W., Liu, C., et al. 2004, ApJ, 607, L131


