Draft version June 4, 2024
Typeset using L [A] TEX default style in AASTeX631


**The Energy Budget in the Jet of High-frequency Peaked BL Lacertae Objects**


[X. Z. Zhao,](http://orcid.org/0009-0008-3339-2035) [1] H. Y. Yang, [2] [Y. G. Zheng](http://orcid.org/0000-0003-0170-9065) _[∗]_, [1] [and S. J. Kang](http://orcid.org/0000-0002-9071-5469) _[†]_ [3]


1 _Department of Physics, Yunnan Normal University, Kunming, Yunnan, 650092, People’s Republic of China_
2 _College of Physics and Information Engineering, Zhaotong University, Zhaotong, 657000, People’s Republic of China_
3 _School of Physics and Electrical Engineering, Liupanshui Normal University, Liupanshui, Guizhou, 553004, People’s Republic of China_


ABSTRACT


Energy equipartition and the energy budget in the jet are import issues for the radiation mechanism
of blazars. Early work predominantly concentrated on flat-spectrum radio quasars and a limited
number of BL Lacertae objects (BL Lacs). In this paper, we compile 348 high-frequency peaked BL
Lac objects (HBLs) based on the catalog of active galactic nuclei (4LAC-DR3) from Fermi-LAT, and
employ _JetSet_ to fit the spectral energy distributions (SEDs) of these HBLs in the framework of the
one-zone lepton model. We aim to determine whether the energy budget is reasonable and whether the
energy equipartition is satisfied in HBLs. The results of the statistical analysis suggest that: (1) SEDs
of HBLs can be reproduced well by using the one-zone lepton model; however it cannot achieve the
energy equalization, and the relativistic electron energy density is far greater than the magnetic field
energy density, _U_ _e_ ≳ 100 _U_ _B_ ; (2) the majority of the HBLs are located in the _t_ _cool_ _<t_ _dyn_ region (where
the horizontal coordinate represents the jet power of electrons, while the ordinate indicates the ratio
between the dynamic time scale to the cooling timescale), and the jet kinetic power of HBLs is greater
than the jet power of radiation; there is a very low radiation efficiency, we deduce that HBLs may
have optically thin advection-dominated accretion flows; (3) the log _ϵ_ _B_ of HBLs is less than zero, which
indicates that the jet kinetic power of HBLs is not affected by Poynting flux; (4) the relationships with
_U_ _e_ _> U_ _Syn_ _∼_ _U_ _B_, _L_ _e_ _∼_ _L_ _p_ _> L_ _B_ _∼_ _L_ _rad_ and log _ϵ_ _e_ _>_ 0 _._ 5 are established. These relations indicate
that most of the energy of HBLs is stored in the population of low-energy electrons.


_Keywords:_ Blazars (164); BL Lacertae objects (158)


1. INTRODUCTION


Active galactic nuclei (AGNs) are some of the most mumerous extragalactic objects in astronomy, among which
blazars are an extreme subclass of radio-loud AGNs that exhibit extreme properties such as rapid variability, high
luminosity, and high polarization (Wills et al. 1992; Bai et al. 1998; Ghisellini et al. 2010; Kang et al. 2014; Fan
et al. 2016; Yang et al. 2022). The equivalent width (EW) of optical emission lines divides blazars into flat-spectrum
radio quasars (FSRQs) and BL Lacertae (BL Lac) objects, where FSRQs have strong broad emission lines (EW
⩾ 5 [˚] A) and BL Lac objects have weak or no broad emission lines (EW _<_ 5 [˚] A) (Urry & Padovani 1995). Although
the two subclasses exhibit numerous observational similarities, disparities in the characteristics of broad emission line
imply distinct physical mechanisms underlying the production of these lines. The multiwavelength spectral energy
distributions (SEDs) of the blazars show a typical double-hump structure (Inoue & Takahara 1996; Abdo et al. 2010a;
Ghisellini et al. 2010; Kang et al. 2014; Zheng et al. 2019; Xiong et al. 2020; Zheng et al. 2020; Zhou et al. 2021,
2024; Zhu et al. 2021; Hu et al. 2024). The low-energy hump extends from the radio to the X-ray band, and its
origin is effectively accounted for by synchrotron (Syn) mechanisms. On the other hand, the high-energy hump is in
the MeV-TeV energy range. However, the mechanism that produces the high-energy hump is an outstanding issue.
The causes of this hump could be inverse Compton scattering of relativistic electrons, either on synchrotron photons


Corresponding author: Y. G. Zheng

_∗_ [ynzyg@ynu.edu.cn](mailto: $^\ast $ynzyg@ynu.edu.cn)


_†_ [kangshiju@alumni.hust.edu.cn](mailto: $^\dagger $kangshiju@alumni.hust.edu.cn)


2 Zhao et al.


(Synchrotron Self-Compton, SSC; Maraschi et al. 1992; Tavecchio et al. 2010b; Zheng et al. 2018) or on other photon
groups (external Compton, EC; Dermer & Schlickeiser 1993; Sikora et al. 1994; Kang et al. 2014). The position of
the first peak in SEDs, _ν_ _p_ _[S]_ [(synchrotron peak frequency), classifies the sources as low-synchrotron-peaked (LSP; e.g.,]
_ν_ _p_ _[S]_ _[<]_ [ 10] [14] [ Hz), intermediate-synchrotron-peaked (ISP; e.g., 10] [14] [ Hz] _[ <ν]_ _p_ _[S]_ _[<]_ [ 10] [15] [ Hz), and high-synchrotron-peaked]
(HSP; e.g., _ν_ _p_ _[S]_ _[>]_ [ 10] [15] [ Hz) blazars (e.g.,][ Padovani & Giommi 1995][;][ Abdo et al. 2010a][). There are noticeable obvious]
differences in the frequency of low-energy peaks in the SEDs distribution of BL Lac objects. Abdo et al. (2010a) also
divided BL Lac objects into low-frequency peaked BL Lacs (LBLs; e.g., _ν_ _p_ _[S]_ _[<]_ [ 10] [14] [ Hz), intermediate-frequency peaked]
BL Lacs (IBLs; e.g., 10 [14] Hz _<ν_ _p_ _[S]_ _[<]_ [ 10] [15] [ Hz), and high-frequency peaked BL Lacs (HBLs; e.g.,] _[ ν]_ _p_ _[S]_ _[>]_ [ 10] [15] [ Hz). Many]
authors (Tavecchio et al. 2010b; Zhang et al. 2012; Fan et al. 2023) have found that the SEDs of BL Lac objects
appears to accord with a pure SSC model, especially for HBLs.
The formation mechanism of relativistic jet in AGNs is still a mystery, and many proposed models discuss jet
formation. At present, the two most mature theories are the Blandford-Znajek mechanism (Blandford & Znajek
1977), where the jet extracts the rotational energy of the black hole (BH), and the Blandford-Payne mechanism
(Blandford & Payne 1982), where the jet mainly extracts the rotational energy of the accretion disk. In both cases,
the magnetic field is import in directing power from the BH or disk into the jet (Maraschi & Tavecchio 2003).
The Poynting flux initially dominates the energy budget of the jet, which gradually transforms into the plasma’s
kinetic energy as the flow accelerates. Theoretical studies of the energy dissipation process suggest that in this case
the emitting electrons and the electromagnetic field may carry the same amount of energy (Sironi et al. 2015); that is,
the magnetic energy flux of the large-scale jet should still account for a large part (about half) of the total jet power.
Ideally, the magnetic flux carried by the jet should be comparable to that supported by the inner accretion disk and
should regulate the energy extracted from the BH (Tavecchio & Ghisellini 2016). However, from an observational
point of view, the situation is unclear. Therefore, understanding the magnitude of the magnetic field inside the jet
is crucial to understanding its formation and energy budget. By using the observed frequency dependence (Lobanov
1998) of the position of the optically thick jet core, Zamaninasab et al. (2014) obtained that the jet magnetic flux at
the parsec scale is related to the power of the corresponding accretion current, and is similar to the value predicted
by magnetohydrodynamics. Another reliable method for estimating the associated magnetic field in the innermost
emission region of the jet is by modeling the SEDs of blazars (Ghisellini et al. 1998, 2010; Tavecchio et al. 1998, 2010a).
The SEDs modeling of FSRQs by B¨ottcher et al. (2013) and Tan et al. (2020) shows that the parameters of SEDs are
close to the equipartition condition between the magnetic field and the relativistic electrons.
As previously mentioned, most of the sources investigated for their magnetic field effects are FSRQs. It is important
to note that BL Lac objects and FSRQs exhibit distinct characteristics, which implies potential differences in the
formation and structure of their jets. Tavecchio et al. (2010b) used the one-zone lepton model (Syn+SSC) to model 45
BL Lac objects. Based on their results, Tavecchio & Ghisellini (2016) studied the relativistic electron energy density
and magnetic field energy density and found that the relativistic electron energy density of BL Lac objects is two
orders of magnitude larger their magnetic field energy density and has lower radiation efficiency. Since the successful
launch of the Fermi Space Telescope, many AGNs have been detected in high-energy gamma rays (Abdo et al. 2009,
2010a,b; Acero et al. 2015; Abdollahi et al. 2020, 2022), in particular, we can expand our collection of blazar samples.
Compared to previous studies, we emphasize objects such as HBLs and employ the one-zone lepton model to elucidate
the observations. In this paper, we have expanded our sample size, making it perhaps the most comprehensive collection
of HBL samples modeled by incorporating a physical SED model. The primary objective of our study is to investigate
whether the energy budget is reasonable and whether HBLs achieve energy equipartition within the framework of
the one-zone lepton model, while we also examine their fundamental characteristics. In Section 2, we introduce our
samples. In Section 3, we present the fitting tools and the fitting process. Section 4 describes the results and provides
a discussion. Finally, we present the conclusion of this work in Section 5. Throughout the paper, we assume the
Hubble constant to be _H_ 0 = 67 _._ 8 km s _[−]_ [1] Mpc _[−]_ [1], the matter energy density to be Ω M = 0 _._ 307, the radiation energy
density to be Ω r = 0, and the dimensionless cosmological constant to be Ω Λ = 0 _._ 69.


2. THE SAMPLE


2.1. _HBL Sample_


The Energy Budget in the Jet of High-frequency Peaked BL Lacertae Objects 3


4FGL-DR3 [1] (Abdollahi et al. 2022) is the fourth comprehensive catalog of Fermi Large Area Telescope sources,
drawing from 12 years of survey data within the 50 MeV-1 TeV energy range. 4LAC-DR3 [2] (Ajello et al. 2022) is an
AGN catalog that is derived from the 4FGL-DR3 and encompasses 3743 blazars, comprising 1458 BL Lac objects, 792
FSRQs, and 1493 blazars of uncertain type. Our compilation includes 425 HBLs identified in the 4LAC-DR3 (High
Latitude Sources) catalog, with 292 possessing usable redshifts. For sources lacking redshift information, we initially
search SIMBAD [3] (Wenger et al. 2000), identifying the redshifts of 61 HBLs. Subsequently, we utilize our sample’s
average redshift ( _⟨z⟩≃_ 0 _._ 399) to estimate redshifits for the remaining sources.


2.2. _Multiband Data_


The multiband data for 404 of the sample of 425 HBLs we constructed were derived from the BlaST (acronym
for blazar synchrotron tool or blazar SED tool) [4] (Glauch et al. 2022), which is a subsample of the master list of
blazars, selected on the basis of the availability of sufficient multifrequency data and to ensure that all blazars types
(LBLs, IBLs, and HBLs) and data combinations (jet emission plus other non-jet-related components) are adequately
represented. The SEDs of each blazar in the BlaST sample was assembled using the VOU-Blazars (V1.94) tool (Chang
et al. 2020), which retrieves multiband data from 71 catalogs and spectral databases from different online services
using Virtual Observatory [5] protocols. Once the data have been downloaded, VOU-Blazars automatically converts
them to homogeneous SED units, and then the optical measurements are de-reddening and converted to soft X-ray
measurements to remove the effects of Galactic absorption. The remaining 21 HBLs were not present in the BlaST
sample, and we have collected multiband data for these 21 HBLs from 2008 October to 2023 October, using data from
the Space Science Data Center (SSDC) SED Builder, an online service developed by SSDC [6] ( Stratta et al. 2011). The
SSDC synthesizes flux data across the radio to _γ_ -ray (including TeV) bands, from various catalogs archival data, etc.
Our collection of SEDs contains data from different time periods, which is unavoidable since measurements are
rarely made simultaneously. Hence, the result predicted by the _JetSet_ is a time-averaged one, as typically used in the
literature (Glauch et al. 2022).
Then, we fit the SEDs of these sources and filter them according to our fitting results. First, we remove sources
whose peak frequency of synchrotron radiation is less than 10 [15] Hz, and secondly we exclude the sources with poor
fitting results ( _χ_ [2] _/dof ≥_ 30). In the end, we identify 348 HBLs, 298 of which have reliable redshifts. Table 1 presents
information about these sources.


1 [https://fermi.gsfc.nasa.gov/ssc/data/access/lat/12yr](https://fermi.gsfc.nasa.gov/ssc/data/access/lat/12yr_catalog/) ~~c~~ atalog/
2 [https://fermi.gsfc.nasa.gov/ssc/data/access/lat/4LACDR3/](https://fermi.gsfc.nasa.gov/ssc/data/access/lat/4LACDR3/)
3 [http://simbad.cds.unistra.fr/simbad/](http://simbad.cds.unistra.fr/simbad/)
4 [https://github.com/tkerscher/blast/blob/master/4LAC.zip](https://github.com/tkerscher/blast/blob/master/4LAC.zip)
5 [https://ivoa.net/](https://ivoa.net/)
6 [https://tools.ssdc.asi.it](https://tools.ssdc.asi.it)


4 Zhao et al.


The Energy Budget in the Jet of High-frequency Peaked BL Lacertae Objects 5


**Table 2.** The fit range and the
default Values of the parameters


Wave Band Log Range (Hz)


(1) (2)


Radio [6, 10]
_Radio_ ~~_m_~~ _m_ [10, 11]
_mm_ ~~_I_~~ _R_ [11, 13]
_IR_ ~~_O_~~ _pt_ [13, 14]
_Opt_ ~~_U_~~ _V_ [14, 16]
_UV_ ~~_X_~~ [15, 17.5]
BBB [15, 16]
X [16, 19]
Fermi [22.38, 25.38]
TeV [25, 28.38]


Note—mm: millimeter, IR: infrared, Opt: optics, UV: ultraviolet, BBB: big blue bump. These values come from _JetSet_ .


3. MULTIBAND SED FITTING BASED ON _JETSET_


3.1. _The JetSet fitting tool_


_JetSet_ [7] (Tramacere et al. 2009, 2011; Tramacere 2020) is an open-source C/Python framework to reproduce radiative
and accelerative processes acting in relativistic jet, and galactic objects (beamed and unbeamed), allowing to fit the
numerical models to observed data. The main features of this framework are:

_•_ Handling observed data involves rebinning, defining data sets, connecting to _astropy_ [8] (Astropy Collaboration et al.
2013, 2018, 2022) tables, and defining quantities for complex numerical radiative scenarios: SSC, EC, and EC against
the Cosmic Microwave Background (CMB).

_•_ During the prefitting stage, the model is constrained by leveraging precise and previously published phenomenological trends. The process commences with well-established parameters, such as spectral indices, peak fluxes, frequencies,
and spectral curvatures, which the code automatically evaluates. The prefitting algorithm utilizes these parameters to
generate an initial model in alignment with the phenomenological trends implemented in _JetSet_ . The subsequent fitting of multiwavelength SEDs follows these approaches, the frequentist approach (iminuit [9] (V2.22.0 (Dembinski et al.
2023)) and the Bayesian Markov Chain Monte Carlo (MCMC) sampling (emcee [10] (Foreman-Mackey et al. 2013)).

_•_ Self-consistent temporal evolution of the plasma under radiative and accelerative processes, and adiabatic expansion. Implementation of both first-order and second-order (stochastic acceleration) processes.


3.2. _Modeling the SEDs_


To pursue consistency between objects in statistical analysis, we only consider a simple one-zone lepton Syn+SSC
model to fit the observed broadband SEDs. In SED modeling, the radiation region is taken to be a uniform sphere of
radius R. The size of the emission region can be derived from the relation (Ghisellini et al. 2014):


_R_ = _ct_ _var_ _δ/_ (1 + _z_ ) (1)


where _t_ _var_ is the variability timescale. In this paper _t_ _var_ = 1 day (Fan et al. 2013; Nalewajko 2013), _δ_ = (Γ(1 _−βcosθ_ )) _[−]_ [1]

is the Doppler factor, and _θ_ is the angle between the jet axis and line of sight of the observer. We denote the Lorentz


7 [https://jetset.readthedocs.io/en/1.2.2/index.html](https://jetset.readthedocs.io/en/1.2.2/index.html)
8 [https://www.astropy.org/](https://www.astropy.org/)
9 [https://iminuit.readthedocs.io/en/stable/index.html](https://iminuit.readthedocs.io/en/stable/index.html)
10 [https://emcee.readthedocs.io/en/stable/index.html](https://emcee.readthedocs.io/en/stable/index.html)


6 Zhao et al.






























































|10 9 SSC Sum J0033.5-1921/KUV 00311-1938|9 SSC Sum J0033.5-1921/KUV 00311-1938|Col3|Col4|
|---|---|---|---|
|1~~010~~<br>~~1013~~<br>~~1016~~<br>~~1019~~<br>~~1022~~<br>~~1025~~<br>~~1028~~<br>  (Hz)<br>10<br>14<br>10<br>13<br>10<br>12<br>10<br>11<br>10<br>10<br>F    (erg cm<br>  s<br>)<br>SSC<br>Sync<br>Sum<br>J0033.5~~-~~1921/KUV 00311~~-~~1938<br>1~~010~~<br>~~1013~~<br>~~1016~~<br>~~1019~~<br>~~1022~~<br>~~1025~~<br>~~1028~~<br>  (Hz)<br>0<br>50<br>rec()|~~10~~<br>~~13~~<br>~~16~~<br>~~19~~<br>~~22~~<br>~~25~~<br>~~28~~<br>4<br>3<br>2<br>1<br>0<br>SSC<br>Sync<br>Sum<br>J0033.5~~-~~1921/KUV 00311~~-~~1938|~~10~~<br>~~13~~<br>~~16~~<br>~~19~~<br>~~22~~<br>~~25~~<br>~~28~~<br>4<br>3<br>2<br>1<br>0<br>SSC<br>Sync<br>Sum<br>J0033.5~~-~~1921/KUV 00311~~-~~1938|~~10~~<br>~~13~~<br>~~16~~<br>~~19~~<br>~~22~~<br>~~25~~<br>~~28~~<br>4<br>3<br>2<br>1<br>0<br>SSC<br>Sync<br>Sum<br>J0033.5~~-~~1921/KUV 00311~~-~~1938|
|1~~010~~<br>~~1013~~<br>~~1016~~<br>~~1019~~<br>~~1022~~<br>~~1025~~<br>~~1028~~<br>  (Hz)<br>10<br>14<br>10<br>13<br>10<br>12<br>10<br>11<br>10<br>10<br>F    (erg cm<br>  s<br>)<br>SSC<br>Sync<br>Sum<br>J0033.5~~-~~1921/KUV 00311~~-~~1938<br>1~~010~~<br>~~1013~~<br>~~1016~~<br>~~1019~~<br>~~1022~~<br>~~1025~~<br>~~1028~~<br>  (Hz)<br>0<br>50<br>rec()|~~0~~<br>~~10~~<br>~~10~~<br><br>0|~~10~~<br>~~10~~<br>~~10~~<br><br>  (Hz)|~~0~~|
|1~~010~~<br>~~1013~~<br>~~1016~~<br>~~1019~~<br>~~1022~~<br>~~1025~~<br>~~1028~~<br>  (Hz)<br>10<br>14<br>10<br>13<br>10<br>12<br>10<br>11<br>10<br>10<br>F    (erg cm<br>  s<br>)<br>SSC<br>Sync<br>Sum<br>J0033.5~~-~~1921/KUV 00311~~-~~1938<br>1~~010~~<br>~~1013~~<br>~~1016~~<br>~~1019~~<br>~~1022~~<br>~~1025~~<br>~~1028~~<br>  (Hz)<br>0<br>50<br>rec()|~~0~~<br>~~10~~<br>~~10~~<br><br>0|~~1019~~<br>~~1022~~<br>~~1025~~<br>~~1~~<br>  (Hz)|~~028~~|



**Figure 1.** Example of broadband SEDs of J0013.9-1854 (upper left), J0014.1-5022 (upper right), J0030.2-1647(lower left) and
J0033.5-1921(lower right) are modeled using a one-zone model. Here the solid line is the best fit for the SEDs, the red dashed
represents the emission from the synchrotron process, and the green dashed line represents the emission from the SSC process.
(The complete figure set (348 images) is available.)


**Table 3.** Fit Range and the Default Values of the Parameters


Name Parameter Type Fit Range or the Default values


(1) (2) (3)


_δ_ Doppler factor [5, 50]
B(G) Magnetic field [10 _[−]_ [4], 10]
_γ_ min Minimum Lorentz factor [2, 10 [4] ]
_γ_ _b_ Broken Lorentz factor [10,10 [7] ]
_R_ _H_ (cm) Position of the region 10 [17] _[a]_


_NH_ ~~_c_~~ _old_ ~~_t_~~ _o_ ~~_r_~~ _el_ ~~_e_~~ Cold proton to relativistic electron ratio 0 _._ 1 _[a]_

_γ_ _max_ Maximum Lorentz factor [2 _×_ 10 [3] _,_ 10 [8] ] _[b]_

_p_ 1 Low-energy electron spectral index [1 _,_ 3 _._ 5] _[b]_

_delta_ ~~_p_~~ Customized parameters [0 _,_ 3 _._ 5] _[b]_

_gamma_ ~~_b_~~ _reak_ ~~_f_~~ _rac_ Customized parameters [0 _._ 001 _,_ 0 _._ 5] _[b]_


a.Default value for _JetSet_ .

b.Refine the fit range.


The Energy Budget in the Jet of High-frequency Peaked BL Lacertae Objects 7


factor as Γ. For blazars, sin( _θ_ ) _≈_ 1 _/_ Γ and thus, Γ _≃_ _δ_ (Ghisellini et al. 2014). The jet’s relativistic speed is
_β_ = ~~�~~ 1 _−_ 1 _/_ Γ [2] . We assume that the electron distribution _N_ ( _γ_ ) in the jet follows a broken power law distribution

(Tavecchio et al. 2010b; Zhang et al. 2012) governed by the electron spectral index _p_ 1 and _p_ 2 as follows:



_N_ ( _γ_ ) = _N_ 0








 _γ_ _[−][p]_ [1] _γ_ min ⩽ _γ_ ⩽ _γ_ b _,_

 _γ_ b _[p]_ [2] _[−][p]_ [1] _γ_ _[−][p]_ [2] _γ_ b _< γ < γ_ max



_,_ (2)

_γ_ b _[p]_ [2] _[−][p]_ [1] _γ_ _[−][p]_ [2] _γ_ b _< γ < γ_ max _,_



where _γ_ _min_, _γ_ _b_, and _γ_ _max_ are the minimum Lorentz factor, broken Lorentz factor, and maximum Lorentz factor
respectively, _N_ 0 is the normalization constant in units of 1 cm _[−]_ [3] .
Our goal is mainly to reproduce the ”average” SED of the source, and it is worth noting that some sources, especially
in the X-ray band, show a very large dispersion (due to flare activity), whereas other energy bands collect more dispersed
samples. It is possible to obtain an average SED, which is affected by flares in some bands, and sporadic sampling in
other bands.

In the _JetSet_, we fit SEDs using the _iminuit_ module and determine the best-fitting parameter based on the size
of _χ_ [2] _/dof_ . First, we import the multiband data we collected and add systematics (the size is 0.1 and the range is

[10 [6] _∼_ 10 [29] ]). As we all know, due to the overlapping of different instruments and to snapshots at different times, some
points have multiple values, however, this is not a problem for _JetSet_ . So we do not bin/average our multiband data in
this work. It is worth noting that if we want to bin/average the multiband data, we can use the _group_ ~~_d_~~ _ata_ code on the
imported data. In the second step we obtain the phenomenological model constraints, we use the _SEDshape_ module to
perform a binned combination of our collected data, with the ranges for radio to TeV bands as shown in Table 2. And
then we use the _ObsConstrain_ module; in this step we do not perform a fit, but we obtain the phenomenological model.
In this step we can select our electron distribution: a variety of electron distributions are available in _JetSet_, including
log-parabola (lp), power law (pl), log-parabola with low-energy power law branch (lppl), log-parabola defined by peak
energy (lpep), power law with cutoff (plc), broken power law (bkn), power law with superexp cut-off (superexp). For
HBLs, lp, pl, lppl, plc and bkn etc can be fitted very well (Tramacere et al. 2011; Pandey et al. 2018; Zhou et al.
2021; Markowitz et al. 2022), but in this paper we choose bkn, which is used in Tavecchio et al. (2010b), Zhang et al.
(2012), Tavecchio & Ghisellini (2016) and Zheng et al. (2018), all of which have achieved good fitting results, and we
would like to compare our results with those. Third, we fit the phenomenological model with multiband data using
the fitting method _iminuit_, in _JetSet_, where each free parameter has a specific physical boundary. We can use _freeze_ to
fix specific parameters and _fit_ ~~_r_~~ _ange_ to set the fitting range of the remaining parameters to speed up convergence of
the fit. Considering all our samples are HBLs and adopting the one-zone lepton model Syn+SSC, we fix the redshift
and the distance of the radiation region from the central black hole _R_ _H_ . We have defined fitting ranges for Doppler
factor, magnetic field strength, _γ_ _min_, and _γ_ _b_ to avoid biased results, ensure output parameters fall within physically
acceptable ranges, and enhance the convergence rate. We have studied various articles (Massaro et al. 2004a,b, 2006;
Tavecchio et al. 2010b; Ghisellini et al. 2010; Zhang et al. 2012; Zheng et al. 2018; Zhou et al. 2021; Fan et al. 2023)
and decided to choose as an upper limit the maximum value of those found in the literature; the lower bound of the
fitting parameter is obtained using the identical methodology. For parameters without obvious constraints, we use
_JetSet_ ’s default parameter range. Note that the fit will fail if the default parameter range of _JetSet_ is exceeded. The
relevant information is shown in Table 3. Finally, we compile all obtained results. In our study, the ratio of cold
protons to relativistic electrons is taken as 0.1 (Ghisellini 2012).
The fact that we did not set specific constraints on certain parameters led to some extreme cases, thus making the
results look less reasonable and physically meaningless. For example, _p_ 1 is greater than _p_ 2, _γ_ _max_ is less than _γ_ b, or some
values reach extreme value. This is not a specific _JetSet_ issue, it is a typical problem of parameters boundaries during
the minimization process. The functional dependency helps in preventing this problem. We needed to check our results
and we found 56 HBLs with extreme cases. In order to ensure that the parameters obtained from our fit are reasonable
and physically meaningful, we need to refit and add functional dependences in the third step of the fitting process. We
added _‘delta_ ~~_p_~~ _’_ using _add_ _user_ ~~_p_~~ _ar_ code, with an initial value of 1, we set the _delta_ ~~_p_~~ fit range from 0 to 3.5 and define
_p_ 2 = _p_ 1 + _delta_ ~~_p_~~, the fitting range of _p_ 1 is [1, 3.5]. Secondly, we adopted the same method to add _‘gamma_ ~~_b_~~ _reak_ ~~_f_~~ _rac’_,
the initial value is 0.01, the fitting range is [0.001,0.5] and we defined _γ_ b = _γ_ _max_ _× gamma_ ~~_b_~~ _reak_ ~~_f_~~ _rac_, where the
fitting range of _γ_ _max_ is [2 _×_ 10 [3] _,_ 10 [8] ].
The peak frequency of the SED’s two humps can be obtained in _JetSet_ using the _Jet.get_ ~~_s_~~ _pectral_ _component_ _by_ ~~_n_~~ _ame_ ()
method, where _restframe =_ _[′]_ _obs_ _[′]_ ; we can obtain the peak frequency in the observer”s coordinate system. Utilizing


8 Zhao et al.


_restframe =_ _[′]_ _src_ _[′]_, we can obtain the peak frequency in the comoving coordinate system. On the other hand, using
_energy_ ~~_r_~~ _eport_ (), we can obtain the energy density and jet power of every component of each source. In this module,
we can get the energy report of the jet model. This report gives energy densities ( _U_ ~~)~~ (in the rest frames of both
the blob end disk), the power of the emitted components in the restframe of the blob ( _L_ ~~)~~, and the power carried by
the jet ( _jet_ ~~_L_~~ ) for the radiative components, the electrons, the magnetic fields, and for the cold protons in the jet.
Figure 1 displays our fitted broadband SEDs.


4. RESULTS AND DISCUSSION


4.1. _The Distribution_


























|(e)|Col2|Col3|
|---|---|---|
|0<br>0<br>0<br>0<br>0<br>|0<br>0<br>0<br>0<br>0<br>|0<br>0<br>0<br>0<br>0<br>|
|~~-3.00~~<br>~~-2.~~<br>|~~00~~<br>~~-~~<br>logB [Gs]|~~.00~~<br>~~0.00~~|


|80 (f)|(f)|Col3|Col4|
|---|---|---|---|
|~~14.00~~<br>~~15.00~~<br>~~16.00~~<br>~~17.00~~<br>~~18.00~~<br>~~19.~~<br>logR [cm]<br>0<br>20<br>40<br>60<br>0<br>||||
|~~14.00~~<br>~~15.00~~<br>~~16.00~~<br>~~17.00~~<br>~~18.00~~<br>~~19.~~<br>logR [cm]<br>0<br>20<br>40<br>60<br>0<br>||~~6.00~~<br><br>logR [cm]|~~17.00~~<br>~~18.00~~<br>~~19.~~<br>|



**Figure 2.** Distribution of (a, b) the electron spectral index, (c) the normalization constant, (d) the Doppler factors _δ_, (e) the
magnetic field B, (f) the radiation region R, (g) the minimum Lorentz factor _γ_ _min_, (h) the broken Lorentz factor _γ_ _break_, and (i)
the maximum Lorentz factor _γ_ _max_ .


We present the best-fitting values of the parameters in Table 1. In Figure 2 (a-i), we display the parameter distribution of jet of the HBLs. The range of the Doppler factor of HBLs is 0 _._ 70 _≤_ log _δ ≤_ 1 _._ 70, with a mean value
_⟨_ log _δ⟩≃_ 1 _._ 55. The magnetic field is in the range _−_ 3 _._ 66 _Gs ≤_ log _B ≤_ 0 _._ 60 _Gs_, with a mean value of _⟨_ log _B⟩≃−_ 1 _._ 25 _Gs_ .
The size of emission region is in the range 13 _._ 69 cm _≤_ log _R ≤_ 18 _._ 95 cm, with a mean value of _⟨_ log _R⟩≃_ 16 _._ 14 cm. The
range of the low-energy electron spectral index parameter _p_ 1 is 1 _≤_ _p_ 1 _≤_ 3with a mean value is _⟨p_ 1 _⟩≃_ 2 _._ 11. The range
of the high-energy electron spectral index parameter _p_ 2 range is 2 _._ 07 _≤_ _p_ 2 _≤_ 6 _._ 08 with a mean value of _⟨p_ 2 _⟩≃_ 3 _._ 44. In
Figure 3 (a), we plot a histogram of ∆ _p_ (∆ _p_ = _p_ 2 _−_ _p_ 1 ), the mean value of _⟨_ ∆ _p⟩_ in our sample is 1.34 and the median
is 1.36. Since in the slow cooling case. We can deduce ∆ _p_ = 1, but ∆ _p_ = _s −_ 1 in the case of fast cooling, we can
deduce, with the spectrum index of injected particles s=2.5 (Zheng et al. 2018). Therefore, it can be seen that the
result in this context is closer to the fast cooling scenario. The range of _γ_ _b_ is 1 _._ 50 _≤_ log _γ_ _b_ _≤_ 6 _._ 66 with a mean value of
_⟨_ log _γ_ _b_ _⟩≃_ 4 _._ 38. In addition, in Figure 3 (b), we plot histograms of _γ_ b _, γ_ _min_, and _γ_ _max_, from which we can see that the


The Energy Budget in the Jet of High-frequency Peaked BL Lacertae Objects 9























**Figure 3.** (a) Distribution of the ∆ _p_ (∆ _p_ = _p_ 2 _−_ _p_ 1 ). (b) Distributions of _γ_ _min_ ( _yellow_ ) _, γ_ b ( _blue_ ) _, γ_ _max_ (green). (c) Distribution
of the peak frequency, the blue shows the synchrotron radiation peak frequency (log _v_ p [S] [), green shows the synchrotron self-]
Compton peak frequency (log _v_ _p_ _[SSC]_ ).













**Figure 4.** Left panel shows the relation between the magnetic energy density (y-axis) and the electron energy density (x-axis).
The green dotted line represents _U_ _e_ = _U_ _B_, the blue dotted line represents _U_ _e_ = 10 [2] _U_ _B_, and the purple dotted line represents
_U_ _e_ = 10 [4] _U_ _B_ . Right panel shows the distribution of the equipartition coefficient _η_ equi .


distributions of the three are similar; the mean value of _⟨gamma_ ~~_b_~~ _reak_ ~~_f_~~ _rac⟩_ in our sample is 0.08 and the median
is 0.02. There are some larger values of _γ_ _max_ in our sample. Our results are similar to those of Dong et al. (2021)
and Dong et al. (2023), who both utilized the same electron distribution model and larger _γ_ _max_ values in their SED
fitting. We infer that this portion of these sources may be candidates for extreme high-energy peaked BL Lac objects,
but the specific details need to be confirmed by obtaining more details, and we leave this to subsequent work.
Compared to findings from other authors (Ghisellini et al. 2010; Zhang et al. 2012), the parameter range in our results
aligns closely, but disparities exist in the mean values. These differences could stem from several factors. (1) Our
study focuses explicitly on the HBL subclass of BL Lac objects, whereas the dataets of other authors predominantly
comprise HBLs but also include various other BL Lac objects. (2) The multiband data employed in our analysis
represent an average state. (3) Variations in the methodologies used for calculating parameter may also contribute to
differences in the rresult.
The main acceleration processes of blazar jets are assumed to be shock acceleration and stochastic acceleration.
Since the acceleration rate of these two processes depends on the nature of the diffusion of particles into the jet
medium, a simple judgment can be made by means of a power-law index (Baheeja et al. 2022). In the case of strong
electrostatic/shock acceleration, we expect to find that the high-energy power-law index is in the range of [2, 3]
(Kroon et al. 2016; Zheng et al. 2019). The case of strong electrostatic/shock acceleration accounts for 33% of HBLs
in our samples, while other acceleration mechanisms may be responsible for the remainder. However, a more detailed
study/simulation of the process of HBL jet acceleration is needed in future work if a more accurate understanding of
the HBL acceleration mechanism is to be obtained.
Figure 3 (c) shows the distribution of the synchrotron peaked frequency and the synchrotron self-Compton peaked
frequency ( _v_ p [SSC] ) of HBLs. We find that the range of log _v_ p [S] [is 15] _[.]_ [00Hz] _[ ≤]_ [log] _[ v]_ p [S] _[≤]_ [21] _[.]_ [39Hzwith a mean value of]


10 Zhao et al.


_⟨_ log _v_ p [S] _[⟩≃]_ [16] _[.]_ [52Hz, and the range of log] _[ v]_ _p_ _[SSC]_ is 21 _._ 46Hz _≤_ log _v_ p [SSC] _≤_ 26 _._ 73Hz, with a mean value of _⟨_ log _v_ p [SSC] _⟩≃_
24 _._ 44Hz.


4.2. _Electron and Magnetic Field Energy Densities_











**Figure 5.** Left panel: the relationship between the magnetic power (y-axis) and the electron power (x-axis). The green dotted
line represents _L_ _e_ = _L_ _B_, the blue dotted line represents _L_ _e_ = 10 [2] _L_ _B_, and the purple dotted line represents _L_ _e_ = 10 [4] _L_ _B_ . Right
panel: _t_ _dyn_ _/t_ _cool_ as a function of the _L_ _e_ .


The blazar jet contains relativistic electron energy density and magnetic field energy density. In the system of a
black hole-based jet, the particle-field relations depend on uncertain mechanisms of jet formation, particle acceleration,
and radiation, it is natural that systems with interacting components often tend to equipartition (Dermer et al. 2014).
Nevertheless, Lewis et al. (2018) contend that the jet does not consistently maintain equipartition between the particles
and magnetic field. Thus we introduce an equipartition coefficient _η_ equi (Zheng et al. 2017, 2018), i.e.,



_η_ equi = _[U]_ [e] (3)

_U_ _B_



where _U_ e is the electron energy density and _U_ B is the magnetic field energy density (Ghisellini et al. 2010),


_U_ e = _m_ e _c_ [2] _N_ ( _γ_ ) _γdγ_ (4)
�


_U_ B = _B_ [2] _/_ 8 _π_ (5)


Figure 4 indicates the distribution and comparison of the magnetic and electron energy densities on the left, and the
distribution of the equipartition coefficient on the right. We find that: (1) under the simple one-zone lepton Sync+SSC
model, approximately 93% of HBLs in our samples are identified, with _U_ _B_ _<< U_ _e_ ; (2) the range of the equipartition
coefficient log _η_ equi is from -2.19 to 4.90, and its average is _⟨_ log _η_ equi _⟩≃_ 1 _._ 82. There exists a substantial gap between
the electron energy density and the magnetic energy density in our HBL samples, which may be due to the smaller
magnetic field obtained by fitting, and we contend that the magnetic field in the core region may not be generated by
the amplification of the magnetic field of the interstellar medium by the shock. Magnetic fields may come from near
the center of the black hole or from the accretion disk (Harris & Krawczynski 2006). The magnetic field strength in
the inner accretion disk region can be estimated by comparing it with the magnetic field strength of the BH binary
(Zhang et al. 2000 found _B_ AGN _∼_ 10 _[−]_ [4] _B_ Binary _∼_ 10 [4] G). This magnetic field is much stronger than the value found in
the jet, so the magnetic field in the jet appears to be carried by accretion flow, but is significantly diluted as the jet
spreads out and expands (Zhang et al. 2012).
Similarly, Figure 5 on the left compares the relativistic electron power _L_ _e_ and magnetic field power _L_ _B_ . We observe
that the vast majority of HBLs are located in the _L_ _e_ _>L_ _B_ region, and we also consider the radiation efficiency of the


The Energy Budget in the Jet of High-frequency Peaked BL Lacertae Objects 11


**Table 4.** Mass of the Central Black Hole and the Accretion Disk Luminosity


4FGL Name log _M_ _BH_ log _L_ _disk_ 4FGL Name log _M_ _BH_ log _L_ _disk_


(1) (2) (3) (4) (5) (6)


J0013 _._ 9 _−_ 1854 9.65 43.27 J1136 _._ 4 + 6736 8.67 43.49

J0022 _._ 0 + 0006 8.02 43.79 J1140 _._ 5 + 1528 8.70 43.97

J0059 _._ 3 _−_ 0152 8.63 43.52 J1145 _._ 5 _−_ 0340 8.39 43.28

J0115 _._ 8 + 2519 9.03 44.53 J1149 _._ 4 + 2441 8.21 44.32

J0121 _._ 8 _−_ 3916 8.58 44.39 J1154 _._ 0 _−_ 0010 8.13 43.75

J0152 _._ 6 + 0147 9.34 42.92 J1212 _._ 0 + 2242 8.16 44.50

J0201 _._ 1 + 0036 8.19 43.93 J1221 _._ 3 + 3010 9.00 44.17

J0232 _._ 8 + 2018 10.08 43.18 J1224 _._ 4 + 2436 8.29 44.11

J0237 _._ 6 _−_ 3602 8.31 44.66 J1251 _._ 2 + 1039 7.62 43.89

J0238 _._ 7 + 2555 9.63 44.56 J1253 _._ 8 + 0327 8.49 42.65

J0250 _._ 6 + 1712 9.47 44.23 J1256 _._ 2 _−_ 1146 8.94 43.06

J0304 _._ 5 _−_ 0054 9.16 44.68 J1257 _._ 6 + 2413 8.56 43.33

J0305 _._ 1 _−_ 1608 9.24 44.10 J1305 _._ 9 + 3858 8.91 44.07

J0316 _._ 2 _−_ 2608 9.42 44.66 J1326 _._ 1 + 1232 8.75 43.70

J0325 _._ 5 _−_ 5635 9.10 42.84 J1340 _._ 8 _−_ 0409 9.60 43.96

J0326 _._ 2 + 0225 9.21 43.51 J1341 _._ 2 + 3958 8.91 43.45

J0338 _._ 1 _−_ 2443 9.72 43.73 J1348 _._ 9 + 0756 8.90 43.70

J0339 _._ 2 _−_ 1736 8.98 43.39 J1400 _._ 2 _−_ 4010 8.93 43.20

J0416 _._ 9 + 0105 8.40 44.15 J1406 _._ 9 + 1643 8.90 44.77

J0505 _._ 6 + 0415 9.32 44.26 J1410 _._ 3 + 6058 8.62 43.99

J0558 _._ 0 _−_ 3837 9.81 44.52 J1411 _._ 8 + 5249 8.82 42.78

J0710 _._ 4 + 5908 9.75 42.75 J1416 _._ 1 _−_ 2417 9.21 43.48

J0744 _._ 1 + 7434 9.94 44.15 J1417 _._ 9 + 2543 8.17 43.59

J0809 _._ 6 + 3455 8.80 43.00 J1428 _._ 5 + 4240 8.59 43.59

J0809 _._ 8 + 5218 8.55 43.85 J1438 _._ 6 + 1205 7.91 45.05

J0814 _._ 4 + 2941 8.58 44.96 J1439 _._ 3 + 3932 8.79 44.65

J0830 _._ 0 + 5231 8.79 43.53 J1439 _._ 9 _−_ 3953 8.80 43.83

J0837 _._ 3 + 1458 7.74 43.43 J1442 _._ 6 _−_ 4623 9.25 43.25

J0850 _._ 5 + 3455 8.67 43.82 J1442 _._ 7 + 1200 8.74 43.64

J0912 _._ 9 _−_ 2102 9.53 43.93 J1508 _._ 8 + 2708 8.30 43.95

J0916 _._ 7 + 5238 8.60 43.66 J1518 _._ 6 + 4044 8.25 42.65

J0917 _._ 3 _−_ 0342 9.34 44.09 J1626 _._ 3 + 3514 8.82 44.47

J0930 _._ 5 + 4951 8.87 43.64 J1640 _._ 9 + 1143 9.71 43.06

J0940 _._ 4 + 6148 8.63 43.66 J1653 _._ 8 + 3945 9.91 43.30

J0946 _._ 2 + 0104 7.70 43.43 J1744 _._ 0 + 1935 9.69 43.28

J1010 _._ 2 _−_ 3119 9.97 43.57 J1814 _._ 0 + 3828 9.14 43.78

J1023 _._ 8 + 3002 9.06 44.43 J1954 _._ 9 _−_ 5640 8.37 44.08

J1033 _._ 5 + 4221 8.65 43.52 J2000 _._ 0 + 6508 9.07 42.89

J1046 _._ 8 _−_ 2534 9.94 43.77 J2158 _._ 8 _−_ 3013 8.91 43.51

J1049 _._ 7 + 5011 8.49 44.01 J2159 _._ 1 _−_ 2840 8.31 44.02

J1057 _._ 8 _−_ 2754 9.36 43.69 J2220 _._ 5 + 2813 8.62 43.31

J1104 _._ 4 + 3812 9.05 42.18 J2232 _._ 8 + 1334 8.32 43.55

J1112 _._ 4 + 1751 8.46 44.45 J2250 _._ 0 + 3825 9.44 43.31

J1117 _._ 0 + 2013 8.51 43.71 J2314 _._ 0 + 1445 9.11 43.55

J1117 _._ 2 + 0008 8.79 44.35 J2319 _._ 1 _−_ 4207 9.41 43.30

J1130 _._ 5 _−_ 3137 9.24 43.43 J2322 _._ 7 + 3436 9.55 42.80

J1133 _._ 8 _−_ 2048 8.71 42.67 J2343 _._ 6 + 3438 8.47 44.19


Note—Columns (1) and (4) is the 4FGL name of sources; columns (2) and (5) is
the mass of the central black hole, in _M_ _⊙_ ;columns (3) and (6) is the accretion
disk luminosity, in erg _s_ _[−]_ [1]


12 Zhao et al.













**Figure 6.** The distribution of _λ_ for 94 HBLs. The red dotted line is _λ_ 1, the purple dotted line is _λ_ 2, and the gray dotted line is
_λ_ 3 . There are four areas in the picture: _λ < λ_ 1 is pure ADAFs, _λ_ 1 _≤_ _λ ≤_ _λ_ 2 is ADAFs+SSD, _λ_ 2 _≤_ _λ ≤_ _λ_ 3 is SSD, and _λ ≥_ _λ_ 3
is SEA.







**Figure 7.** Left panel: the relationship between the equipartition coefficient (y-axis) and the ratio of dynamic time scale to
cooling time scale (x-axis): log _η_ equi = ( _−_ 0 _._ 75 _±_ 0 _._ 03) log _t_ dyn _/t_ cool + (0 _._ 81 _±_ 0 _._ 06). Right panel: the relation between the
equipartition coefficient and the jet power of relativistic electrons: log _η_ equi = (0 _._ 96 _±_ 0 _._ 06) log _L_ e _−_ (40 _._ 76 _±_ 2 _._ 49).








|0<br>]|Ue = 102UB<br>Ue = 104UB|
|---|---|
|4<br>2<br> [erg cm|4<br>2<br> [erg cm|











**Figure 8.** (a) Correlation between electron energy density and magnetic energy density across 299 sources with available
redshift. (b) Correlation between jet power of electrons and jet power of magnetic field across 299 sources with available
redshift. (c) Correlation between the ratio of dynamic time scale to cooling time scale and jet power of electrons across 299
sources with available redshift.


jet. In the right of Figure 5, we give the ratio of the dynamic time scale _t_ _dyn_ = _R/c_ to the electron cooling time scale


The Energy Budget in the Jet of High-frequency Peaked BL Lacertae Objects 13


_t_ _cool_ as a function of _L_ _e_ . In our model, we choose the smaller of the synchrotron radiation cooling scale and the SSC
cooling scale. The expression is as follows (Rybicki & Lightman 1986; Sobacchi & Lyubarsky 2019):

_t_ _[Syn]_ cool [=] _[γ]_ [b] _P_ _[m]_ Syn [e] _[c]_ [2] (6)

_t_ _[SSC]_ cool [=] _[γ]_ _P_ [b] _[m]_ SSC [e] _[c]_ [2] (7)


where
_P_ Syn = [4] b _[,]_ (8)

3 _[σ]_ [T] _[cU]_ [B] _[γ]_ [2]

_P_ SSC = [4] 3 _[σ]_ [T] _[cU]_ _[γ]_ _[γ]_ b [2] _[,]_ (9)


where _U_ _γ_ = _L_ s _/_ 4 _πR_ [2] _cδ_ [4] is the radiation energy density of the synchrotron photons and _L_ s =
(4 _πR_ [3] _/_ 3) _δ_ [4] [ �] _N_ ( _γ_ ) _P_ Syn d _γ_ is the synchrotron peak luminosity. So,


_t_ cool = min � _t_ _[Syn]_ cool _[, t]_ cool _[SSC]_ � (10)


Most HBLs (86 _._ 5%) are located in the _t_ _cool_ _<t_ _dyn_ region, which indicates that the jet radiation efficiency of HBLs
is inferior. Therefore, we argue that HBLs may have optically thin advection-dominated accretion flows (ADAFs;
Narayan & Yi 1994; Cao 2002, 2003; Wang et al. 2003; Chen et al. 2023a).
Moreover, we also discuss the accretion rates of a fraction of the HBLs for which we collected black hole masses and
accretion disk luminosity from Paliya et al. (2021). However, only 94 HBLs in our sample have black hole masses and
accretion disk luminosity. This is shown in Table 4.
Through the ‘line accretion rate’ we can determine the accretion disk condition of the HBL. Wang et al. (2002)
define the formula for the ‘line accretion rate’ _λ_ as follows:


_λ_ = _[L]_ [lines] (11)

_L_ Edd


, where _L_ lines = _ξL_ disk . Assuming that most of the line luminosity ( _L_ lines ) is photoionized by the accretion disk
(Netzer 1990), the _L_ lines should be proportional to the total luminosity of the accretion disks. Netzer (1990) defined
_ξ ∼_ 0 _._ 1. _L_ Edd is the Eddington luminosity, _L_ Edd = 1 _._ 3 _×_ 10 [38] ( _M_ BH _/M_ _⊙_ ) erg s _[−]_ [1] . Wang et al. (2002) found the
relation between _λ_ and the dimensionless accretion rate ( ˙ _m_ ) for an optically thin ADAF as follows:


_m_ ˙ = 2 _._ 17 _×_ 10 _[−]_ [2] _α_ 0 _._ 3 _ξ_ _−_ _[−]_ 1 [1] _[/]_ [2] _λ_ [1] _−_ _[/]_ 4 [2] _[,]_ (12)


, where _α_ 0 _._ 3 = _α/_ 0 _._ 3 _, ξ_ _−_ 1 = _ξ/_ 0 _._ 1, and _λ_ _−_ 4 = _λ/_ 10 _[−]_ [4] (Wang et al. 2003). The viscosity parameter _α_ is 0.3 (Narayan
& Yi 1995). Narayan et al. (1998) suggested that an optically thin ADAF appears when ˙ _m ≤_ _α_ [2] . So, Equation (12)
can then be rewritten as
_λ_ 1 = 1 _._ 72 _×_ 10 _[−]_ [3] _ξ_ _−_ 1 _α_ 0 [2] _._ 3 _[.]_ (13)


Optically thin ADAFs require _λ < λ_ 1 . When 1 _>_ ˙ _m ≥_ _α_ [2], the disk has a standard optically thick, geometrically thin
structure (Shakura & Sunyaev 1973). Wang et al. (2003) has,


˙
_m_ = _[L]_ [line] = 10 _ξ_ _−_ _[−]_ 1 [1] _[λ,]_ (14)

_ξL_ Edd


and
_λ_ 2 = 9 _._ 0 _×_ 10 _[−]_ [3] _ξ_ _−_ 1 _α_ 0 [2] _._ 3 _[,]_ (15)


. When _λ ≥_ _λ_ 2, the standard disk (SSD) can exist. Furthermore, when _λ_ is between _λ_ 1 and _λ_ 2, the accretion flow may
be in a state where the standard disk coexists with the ADAF (Wang et al. 2003) The possibility of a mixed state of
AGN accretion disks has already been discussed (Quataert et al. 1999; Ho et al. 2000; R´o˙za´nska & Czerny 2000), and
Gu & Lu (2000), Kang et al. (2024), and Ren et al. (2024) suggest that a transition from SSD to the ADAF is possible,
perhaps in the form of evaporation (Liu et al. 1999). The transition radius depends on the accretion rate, black hole


14 Zhao et al.


mass, and viscosity. However, the structure of the disk in such a state is complex, mainly due to uncertainties in the
viscosity. If ˙ _m ≥_ 1, we can get
_λ_ 3 = 0 _._ 1 _ξ_ _−_ 1 _,_ (16)


. When _λ ≥_ _λ_ 3, the slim disk can exist, and so-called super-Eddington accretion flow (SEA).
Based on the distribution of _λ_, we can determine the condition of the HBL’s accretion disk. As shown in Fig 6, 91
(96 _._ 8%) of our 94 HBLs may be purely optically thin ADAFs, 2 (2 _._ 1%) belong to the mixed state of ADAFs+SSD,
and the rest are SSD. Our results are consistent with (Wang et al. 2002, 2003) and Chen et al. (2023a). To sum up,
our results suggest HBLs may have optically thin ADAFs.
In the left panel of Figure 7, we present the equipartition coefficient of HBLs and illustrate its relationship to the
ratio of the dynamic timescale to cooling timescale. We have observed a significant correlation between these two
factors across all HBLs ( _r_ = _−_ 0 _._ 75, _P_ = 2 _._ 16 _×_ 10 _[−]_ [69] ). Specifically, HBLs with high radiative efficiency tend to exhibit
an equipartition coefficient closer to unity. Conversely, our findings indicate a notable positive correlation between the
equipartition coefficient and the relativistic electron carrying power ( _r_ = 0 _._ 68, _P_ = 4 _._ 26 _×_ 10 _[−]_ [48] ). As shown in the
right panel of Figure 7, HBLs with lower relativistic electron power display correspondingly smaller values for their
equipartition coefficients.

Tavecchio & Ghisellini (2016) studied the electron and magnetic field energy densities of 45 BL Lac objects using
the same one-zone lepton model, and they found that most of the sources are characterized by an electron component
strongly dominating over the magnetic one, with an average ratio _U_ e _/U_ _B_ _∼_ 100 (see Figures 3 and 4 of Tavecchio &
Ghisellini 2016). We have expanded the samples and validated their results.
In addition, 50 sources in our sample do not have available redshifts. As shown Figure 8, we perform a similar
analysis excluding these sources. Clearly, even excluding these sources did not make much difference to our results
and is consistent with previous studies.


4.3. _Energy budget_


|Col1|U /U<br>Sync e<br>U /U<br>B e|
|---|---|
|||











**Figure 9.** Lrft panel: the _U_ _i_ _/U_ _e_ ( _i_ = _Sync, B_ ) as a function of _γ_ _mean_ . Right panel: the distribution of the average electrons
Lorentz factor _γ_ _mean_ .


Zheng et al. (2018) discussed Mrk 501, a typical HBL, for which they plot the predicted comoving energy density
of ultrarelativistic electrons (the Figure 3). By comparison, they discovered that most of the energy is stored in
low-energy electrons, and the average Lorentz factor of electrons is _γ_ _mean_ = 2447.
In this paper, we plot the ratio of magnetic field energy density and synchrotron radiation energy density to electron
energy density as a function of the mean electron Lorentz factor in the left panel of Figure 9 and the distribution of
the mean electron Lorentz factor _γ_ mean _≃_ _γ_ min ln ( _γ_ b _/γ_ min ) in the right panel. We found that: (1) most HBLs have
_U_ _e_ _> U_ _Syn_ _∼_ _U_ _B_ . (2) log _γ_ _mean_ is in the range (1 _∼_ 4), and the mean value is _⟨_ log _γ_ _mean_ _⟩≃_ 2 _._ 75. Our results are
consistent with Zheng et al. (2018) in that most of the energy of the HBLs is stored in low-energy electrons.


4.4. _Physical Properties of the HBL Jet_


The Energy Budget in the Jet of High-frequency Peaked BL Lacertae Objects 15


16 Zhao et al.














|80<br>60<br>40<br>20<br>04|(c)|
|---|---|
|~~4~~<br>0<br>20<br>40<br>60<br>80|~~0~~<br>~~41~~<br>~~42~~<br>~~43~~<br>~~44~~<br>~~45~~<br>|


|(d)<br>80<br>60<br>40<br>20<br>0 40 41 42 43 44 45|(d)|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
|~~40~~<br>~~41~~<br>~~42~~<br>~~43~~<br>~~44~~<br>~~45~~<br><br>0<br>20<br>40<br>60<br>80<br>(d)|(d)|~~40~~<br>~~4~~|~~1~~<br>~~42~~<br>|~~43~~<br>|~~4~~<br>|~~4~~<br>~~4~~|~~5~~|


|(e)|Col2|Col3|Col4|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
|~~42~~<br>~~4~~|~~3~~<br>~~44~~||~~45~~<br>|~~46~~<br>|~~47~~<br>|~~48~~|



**Figure 10.** Distribution of the jet power of (a) relativistic electrons, (b) cold protons, (c) magnetic fields, (d) radiation, and
(e) the kinetic power.


In _JetSet_, we can easily estimate the jet power by fitting SEDs. The jet kinetic power is carried by electrons,
magnetic fields, and cold protons (Blandford & Znajek 1977; Ghisellini et al. 2014; Singh et al. 2019), i.e.,


_L_ i = _πR_ [2] Γ [2] _cU_ _i_ (17)


_L_ kin = ( _L_ _e_ + _L_ _B_ + _L_ _p_ ) (18)


where _U_ _i_ ( _i_ = _e, p, B_ ) is the energy density. The total emitted radiative power is _L_ rad _≃_ ( _L_ Syn + _L_ SSC ), where _L_ Syn
and _L_ SSC are the radiative powers of Syn and SSC respectively (Zheng et al. 2018). Table 5 lists our results.
Figure 10 (a)-(e) plot the distribution of _L_ _e_, _L_ _B_, _L_ _p_, _L_ _rad_, and _L_ _kin_ . The range of _L_ _e_ and _L_ _p_ is 10 [42] _[∼]_ [48] _ergs_ _[−]_ [1] . The
range of _L_ _B_ and _L_ _rad_ is 10 [40] _[∼]_ [46] _ergs_ _[−]_ [1] . We found that _L_ _e_ _∼_ _L_ _p_ _> L_ _B_ _∼_ _L_ _rad_ . Our results are consistent with Chen
et al. (2023b).
In Figure 11, we plot the ratios of the power of relativistic electrons, magnetic fields, cold protons, and radiation to
the jet kinetic power, (i.e. _ϵ_ _i_ = _LL_ _kini_ _[, i]_ [ =] _[ e, p, B, rad]_ [). We find that: (1) The part of the power carried by the magnetic]
field is equivalent to that carried by the radiation (Zhang et al. 2012). (2) The log _ϵ_ _B_ of HBLs is always less than zero,
which indicates that the jet kinetic power of HBLs is not affected by Poynting flux (Zdziarski et al. 2015; Paliya et al.
2017; Chen et al. 2023b). (3) The log _ϵ_ _rad_ of HBLs is less than zero, which means that the jet kinetic power of blazars
is greater than the radiant power. There is a very low radiant efficiency, as we obtained in Section 4.2. (4) For most
sources, the power in the jet is carried by relativistic electrons, log _ϵ_ _e_ _>_ 0 _._ 5, consistent with the results we obtain in
Section 4.3. However, when the jet kinetic power is greater than 10 [46] _ergs_ _[−]_ [1], cold protons dominate it.


The Energy Budget in the Jet of High-frequency Peaked BL Lacertae Objects 17







**Figure 11.** A portion of the total jet power is converted into relativistic electrons, cold protons, and radiation.


5. SUMMARY


We have used the open-source program _JetSet_ to fit the SEDs of 348 HBL samples. Several physical parameters
of the jet can be obtained, such as the Doppler factor, magnetic field, jet power, etc. With the above-mentioned
information, we further discussed the energy budget and the energy equiseparation of the jets of HBLs. The main
results are summarized as follows.
(1) The one-zone Syn+SSC model can reasonably reproduce the SEDs of HBLs.
(2) We discover that the electron energy density of HBLs is much higher than the magnetic field energy density. We
contend that the magnetic field in the core region may not be caused by the amplification of the magnetic field of the
interstellar medium by shock waves. The magnetic field may come from near the center of the black hole or from the
accretion disk.
(3) Most the HBLs are located in the _t_ _cool_ _<t_ _dyn_ region and log _ϵ_ _em_ is less than zero, which means that the jet kinetic
power of blazars is greater than the jet power of radiation, and they have a very low radiant efficiency. Therefore, we
argue that HBLs may have optically thin ADAFs. The log _ϵ_ _B_ of HBLs is less than zero, which indicates that the jet
kinetic power of HBLs is not affected by Poynting flux.


1


2


3


4


5



18 Zhao et al.


(4) For most HBLs, we find that _U_ _e_ _> U_ _Syn_ _∼_ _U_ _B_, _L_ _e_ _∼_ _L_ _p_ _> L_ _B_ _∼_ _L_ _rad_ and log _ϵ_ _e_ _>_ 0 _._ 5. We contend that most
of the energy in the HBLs is stored in low-energy electrons. When the jet kinetic power is greater than 10 [46] _ergs_ _[−]_ [1], it
is dominated by cold protons.


We thank the anonymous referee for insightful comments and constructive suggestions. We acknowledge the use of
data, analysis tools, and services from the Open Universe platform, the ASI Space Science Data Center (SSDC), the
_JetSet_ Tools, the Astrophysics Data System (ADS), and the SIMBAD. This work is supported by the National Natural
Science Foundation of China (grant Nos.12363002, 12163002). The authors would like to express their gratitude to
EditSprings (https://www.editsprings.cn ) for the expert linguistic services provided.


_Software:_ _JetSet_ (Tramacere et al. 2009, 2011; Tramacere 2020), iminuit (V2.22.0) (Dembinski et al. 2023), Astropy
(Astropy Collaboration et al. 2013, 2018, 2022), Matplotlib (Hunter 2007), Numpy (Harris et al. 2020).


REFERENCES



Abdo, A. A., Ackermann, M., Ajello, M., et al. 2009, ApJS,

[183, 46, doi: 10.1088/0067-0049/183/1/46](http://doi.org/10.1088/0067-0049/183/1/46)


Abdo, A. A., Ackermann, M., Agudo, I., et al. 2010a, ApJ,

[716, 30, doi: 10.1088/0004-637X/716/1/30](http://doi.org/10.1088/0004-637X/716/1/30)


Abdo, A. A., Ackermann, M., Ajello, M., et al. 2010b,

[ApJS, 188, 405, doi: 10.1088/0067-0049/188/2/405](http://doi.org/10.1088/0067-0049/188/2/405)


Abdollahi, S., Acero, F., Ackermann, M., et al. 2020, ApJS,

[247, 33, doi: 10.3847/1538-4365/ab6bcb](http://doi.org/10.3847/1538-4365/ab6bcb)


Abdollahi, S., Acero, F., Baldini, L., et al. 2022, ApJS, 260,

[53, doi: 10.3847/1538-4365/ac6751](http://doi.org/10.3847/1538-4365/ac6751)


Acero, F., Ackermann, M., Ajello, M., et al. 2015, ApJS,

[218, 23, doi: 10.1088/0067-0049/218/2/23](http://doi.org/10.1088/0067-0049/218/2/23)


Ajello, M., Baldini, L., Ballet, J., et al. 2022, ApJS, 263,

[24, doi: 10.3847/1538-4365/ac9523](http://doi.org/10.3847/1538-4365/ac9523)


Astropy Collaboration, Robitaille, T. P., Tollerud, E. J.,

et al. 2013, A&A, 558, A33,

[doi: 10.1051/0004-6361/201322068](http://doi.org/10.1051/0004-6361/201322068)


Astropy Collaboration, Price-Whelan, A. M., Sip˝ocz, B. M.,

[et al. 2018, AJ, 156, 123, doi: 10.3847/1538-3881/aabc4f](http://doi.org/10.3847/1538-3881/aabc4f)


Astropy Collaboration, Price-Whelan, A. M., Lim, P. L.,

[et al. 2022, ApJ, 935, 167, doi: 10.3847/1538-4357/ac7c74](http://doi.org/10.3847/1538-4357/ac7c74)


Baheeja, C., Sahayanathan, S., Rieger, F. M., Jagan, S. K.,

& Ravikumar, C. D. 2022, MNRAS, 514, 3074,

[doi: 10.1093/mnras/stac1548](http://doi.org/10.1093/mnras/stac1548)


Bai, J. M., Xie, G. Z., Li, K. H., Zhang, X., & Liu, W. W.

[1998, A&AS, 132, 83, doi: 10.1051/aas:1998360](http://doi.org/10.1051/aas:1998360)


Blandford, R. D., & Payne, D. G. 1982, MNRAS, 199, 883,

[doi: 10.1093/mnras/199.4.883](http://doi.org/10.1093/mnras/199.4.883)


Blandford, R. D., & Znajek, R. L. 1977, MNRAS, 179, 433,

[doi: 10.1093/mnras/179.3.433](http://doi.org/10.1093/mnras/179.3.433)


B¨ottcher, M., Reimer, A., Sweeney, K., & Prakash, A.

[2013, ApJ, 768, 54, doi: 10.1088/0004-637X/768/1/54](http://doi.org/10.1088/0004-637X/768/1/54)


[Cao, X. 2002, ApJL, 570, L13, doi: 10.1086/340855](http://doi.org/10.1086/340855)


[—. 2003, ApJ, 599, 147, doi: 10.1086/379240](http://doi.org/10.1086/379240)



Chang, Y. L., Brandt, C. H., & Giommi, P. 2020,


Astronomy and Computing, 30, 100350,


[doi: 10.1016/j.ascom.2019.100350](http://doi.org/10.1016/j.ascom.2019.100350)


Chen, Y., Gu, Q., Fan, J., et al. 2023a, MNRAS, 526, 4079,


[doi: 10.1093/mnras/stad2623](http://doi.org/10.1093/mnras/stad2623)


[—. 2023b, ApJS, 268, 6, doi: 10.3847/1538-4365/ace444](http://doi.org/10.3847/1538-4365/ace444)


Dembinski, H., Ongmongkolkul, P., Deil, C., et al. 2023,


scikit-hep/iminuit, v2.22.0, Zenodo,


[doi: 10.5281/zenodo.8070217](http://doi.org/10.5281/zenodo.8070217)


Dermer, C. D., Cerruti, M., Lott, B., Boisson, C., & Zech,


[A. 2014, ApJ, 782, 82, doi: 10.1088/0004-637X/782/2/82](http://doi.org/10.1088/0004-637X/782/2/82)


Dermer, C. D., & Schlickeiser, R. 1993, ApJ, 416, 458,


[doi: 10.1086/173251](http://doi.org/10.1086/173251)


Dong, Q., Zheng, Y. G., & Yang, C. Y. 2021, Ap&SS, 366,


[36, doi: 10.1007/s10509-021-03938-2](http://doi.org/10.1007/s10509-021-03938-2)


Dong, W., Dong, Q., & Zheng, Y. 2023, Galaxies, 12, 2,


[doi: 10.3390/galaxies12010002](http://doi.org/10.3390/galaxies12010002)


Fan, J., Xiao, H., Yang, W., et al. 2023, ApJS, 268, 23,


[doi: 10.3847/1538-4365/ace7c8](http://doi.org/10.3847/1538-4365/ace7c8)


Fan, J.-H., Yang, J.-H., Liu, Y., & Zhang, J.-Y. 2013,


Research in Astronomy and Astrophysics, 13, 259,


[doi: 10.1088/1674-4527/13/3/002](http://doi.org/10.1088/1674-4527/13/3/002)


Fan, J. H., Yang, J. H., Liu, Y., et al. 2016, ApJS, 226, 20,


[doi: 10.3847/0067-0049/226/2/20](http://doi.org/10.3847/0067-0049/226/2/20)


Foreman-Mackey, D., Hogg, D. W., Lang, D., & Goodman,


[J. 2013, PASP, 125, 306, doi: 10.1086/670067](http://doi.org/10.1086/670067)


Ghisellini, G. 2012, MNRAS, 424, L26,


[doi: 10.1111/j.1745-3933.2012.01280.x](http://doi.org/10.1111/j.1745-3933.2012.01280.x)


Ghisellini, G., Celotti, A., Fossati, G., Maraschi, L., &


Comastri, A. 1998, MNRAS, 301, 451,


[doi: 10.1046/j.1365-8711.1998.02032.x](http://doi.org/10.1046/j.1365-8711.1998.02032.x)


Ghisellini, G., Tavecchio, F., Foschini, L., et al. 2010,


[MNRAS, 402, 497, doi: 10.1111/j.1365-2966.2009.15898.x](http://doi.org/10.1111/j.1365-2966.2009.15898.x)


The Energy Budget in the Jet of High-frequency Peaked BL Lacertae Objects 19



Ghisellini, G., Tavecchio, F., Maraschi, L., Celotti, A., &

Sbarrato, T. 2014, Nature, 515, 376,

[doi: 10.1038/nature13856](http://doi.org/10.1038/nature13856)


Glauch, T., Kerscher, T., & Giommi, P. 2022, Astronomy

and Computing, 41, 100646,

[doi: 10.1016/j.ascom.2022.100646](http://doi.org/10.1016/j.ascom.2022.100646)


Gu, W.-M., & Lu, J.-F. 2000, arXiv e-prints, astro,

[doi: 10.48550/arXiv.astro-ph/0008319](http://doi.org/10.48550/arXiv.astro-ph/0008319)


Harris, C. R., Millman, K. J., van der Walt, S. J., et al.

[2020, Nature, 585, 357, doi: 10.1038/s41586-020-2649-2](http://doi.org/10.1038/s41586-020-2649-2)


Harris, D. E., & Krawczynski, H. 2006, ARA&A, 44, 463,

[doi: 10.1146/annurev.astro.44.051905.092446](http://doi.org/10.1146/annurev.astro.44.051905.092446)


Ho, L. C., Rudnick, G., Rix, H.-W., et al. 2000, ApJ, 541,

[120, doi: 10.1086/309440](http://doi.org/10.1086/309440)


Hu, H.-B., Wang, H.-Q., Xue, R., Peng, F.-K., & Wang,

Z.-R. 2024, MNRAS, 528, 7587,

[doi: 10.1093/mnras/stae522](http://doi.org/10.1093/mnras/stae522)


Hunter, J. D. 2007, Computing in Science and Engineering,

[9, 90, doi: 10.1109/MCSE.2007.55](http://doi.org/10.1109/MCSE.2007.55)


Inoue, S., & Takahara, F. 1996, ApJ, 463, 555,

[doi: 10.1086/177270](http://doi.org/10.1086/177270)


Kang, S.-J., Chen, L., & Wu, Q. 2014, ApJS, 215, 5,

[doi: 10.1088/0067-0049/215/1/5](http://doi.org/10.1088/0067-0049/215/1/5)


Kang, S.-J., Lyu, B., Wu, Q., Zheng, Y.-G., & Fan, J. 2024,

[ApJ, 962, 122, doi: 10.3847/1538-4357/ad0fdf](http://doi.org/10.3847/1538-4357/ad0fdf)


Kroon, J. J., Becker, P. A., Finke, J. D., & Dermer, C. D.

[2016, ApJ, 833, 157, doi: 10.3847/1538-4357/833/2/157](http://doi.org/10.3847/1538-4357/833/2/157)


Lewis, T. R., Finke, J. D., & Becker, P. A. 2018, ApJ, 853,

[6, doi: 10.3847/1538-4357/aaa19a](http://doi.org/10.3847/1538-4357/aaa19a)


Liu, B. F., Yuan, W., Meyer, F., Meyer-Hofmeister, E., &

[Xie, G. Z. 1999, ApJL, 527, L17, doi: 10.1086/312383](http://doi.org/10.1086/312383)


Lobanov, A. P. 1998, A&A, 330, 79,

[doi: 10.48550/arXiv.astro-ph/9712132](http://doi.org/10.48550/arXiv.astro-ph/9712132)


Maraschi, L., Ghisellini, G., & Celotti, A. 1992, ApJL, 397,

[L5, doi: 10.1086/186531](http://doi.org/10.1086/186531)


Maraschi, L., & Tavecchio, F. 2003, ApJ, 593, 667,

[doi: 10.1086/342118](http://doi.org/10.1086/342118)


Markowitz, A. G., Nalewajko, K., Bhatta, G., et al. 2022,

[MNRAS, 513, 1662, doi: 10.1093/mnras/stac917](http://doi.org/10.1093/mnras/stac917)


Massaro, E., Perri, M., Giommi, P., & Nesci, R. 2004a,

[A&A, 413, 489, doi: 10.1051/0004-6361:20031558](http://doi.org/10.1051/0004-6361:20031558)


Massaro, E., Perri, M., Giommi, P., Nesci, R., &

Verrecchia, F. 2004b, A&A, 422, 103,

[doi: 10.1051/0004-6361:20047148](http://doi.org/10.1051/0004-6361:20047148)


Massaro, E., Tramacere, A., Perri, M., Giommi, P., &

Tosti, G. 2006, A&A, 448, 861,

[doi: 10.1051/0004-6361:20053644](http://doi.org/10.1051/0004-6361:20053644)


Nalewajko, K. 2013, MNRAS, 430, 1324,

[doi: 10.1093/mnras/sts711](http://doi.org/10.1093/mnras/sts711)



Narayan, R., Mahadevan, R., & Quataert, E. 1998, in

Theory of Black Hole Accretion Disks, ed. M. A.

Abramowicz, G. Bj¨ornsson, & J. E. Pringle, 148–182,

[doi: 10.48550/arXiv.astro-ph/9803141](http://doi.org/10.48550/arXiv.astro-ph/9803141)


Narayan, R., & Yi, I. 1994, ApJL, 428, L13,

[doi: 10.1086/187381](http://doi.org/10.1086/187381)


[—. 1995, ApJ, 452, 710, doi: 10.1086/176343](http://doi.org/10.1086/176343)


Netzer, H. 1990, in Active Galactic Nuclei, ed. R. D.

Blandford, H. Netzer, L. Woltjer, T. J. L. Courvoisier, &

M. Mayor, 57–160


Padovani, P., & Giommi, P. 1995, ApJ, 444, 567,

[doi: 10.1086/175631](http://doi.org/10.1086/175631)


Paliya, V. S., Dom´ınguez, A., Ajello, M., Olmo-Garc´ıa, A.,

& Hartmann, D. 2021, ApJS, 253, 46,

[doi: 10.3847/1538-4365/abe135](http://doi.org/10.3847/1538-4365/abe135)


Paliya, V. S., Marcotulli, L., Ajello, M., et al. 2017, ApJ,

[851, 33, doi: 10.3847/1538-4357/aa98e1](http://doi.org/10.3847/1538-4357/aa98e1)


Pandey, A., Gupta, A. C., & Wiita, P. J. 2018, ApJ, 859,

[49, doi: 10.3847/1538-4357/aabc5b](http://doi.org/10.3847/1538-4357/aabc5b)


Quataert, E., Di Matteo, T., Narayan, R., & Ho, L. C.

[1999, ApJL, 525, L89, doi: 10.1086/312353](http://doi.org/10.1086/312353)


Ren, S. S., Zhou, R. X., Zheng, Y. G., Kang, S. J., & Wu,

Q. 2024, arXiv e-prints, arXiv:2402.17099,

[doi: 10.48550/arXiv.2402.17099](http://doi.org/10.48550/arXiv.2402.17099)


R´o˙za´nska, A., & Czerny, B. 2000, A&A, 360, 1170,

[doi: 10.48550/arXiv.astro-ph/0004158](http://doi.org/10.48550/arXiv.astro-ph/0004158)


Rybicki, G. B., & Lightman, A. P. 1986, Radiative

Processes in Astrophysics


Shakura, N. I., & Sunyaev, R. A. 1973, A&A, 24, 337


Sikora, M., Begelman, M. C., & Rees, M. J. 1994, ApJ, 421,

[153, doi: 10.1086/173633](http://doi.org/10.1086/173633)


Singh, K. K., Bisschoff, B., van Soelen, B., et al. 2019,

[MNRAS, 489, 5076, doi: 10.1093/mnras/stz2521](http://doi.org/10.1093/mnras/stz2521)


Sironi, L., Petropoulou, M., & Giannios, D. 2015, MNRAS,

[450, 183, doi: 10.1093/mnras/stv641](http://doi.org/10.1093/mnras/stv641)


Sobacchi, E., & Lyubarsky, Y. E. 2019, MNRAS, 484, 1192,

[doi: 10.1093/mnras/stz044](http://doi.org/10.1093/mnras/stz044)


Stratta, G., Capalbi, M., Giommi, P., et al. 2011, arXiv

[e-prints, arXiv:1103.0749, doi: 10.48550/arXiv.1103.0749](http://doi.org/10.48550/arXiv.1103.0749)


Tan, C., Xue, R., Du, L.-M., et al. 2020, ApJS, 248, 27,

[doi: 10.3847/1538-4365/ab8cc6](http://doi.org/10.3847/1538-4365/ab8cc6)


Tavecchio, F., & Ghisellini, G. 2016, MNRAS, 456, 2374,

[doi: 10.1093/mnras/stv2790](http://doi.org/10.1093/mnras/stv2790)


Tavecchio, F., Ghisellini, G., Bonnoli, G., & Ghirlanda, G.

2010a, MNRAS, 405, L94,

[doi: 10.1111/j.1745-3933.2010.00867.x](http://doi.org/10.1111/j.1745-3933.2010.00867.x)


Tavecchio, F., Ghisellini, G., Ghirlanda, G., Foschini, L., &

Maraschi, L. 2010b, MNRAS, 401, 1570,

[doi: 10.1111/j.1365-2966.2009.15784.x](http://doi.org/10.1111/j.1365-2966.2009.15784.x)


20 Zhao et al.



Tavecchio, F., Maraschi, L., & Ghisellini, G. 1998, ApJ,

[509, 608, doi: 10.1086/306526](http://doi.org/10.1086/306526)

Tramacere, A. 2020, JetSeT: Numerical modeling and SED

fitting tool for relativistic jets, Astrophysics Source Code
[Library, record ascl:2009.001. http://ascl.net/2009.001](http://ascl.net/2009.001)

Tramacere, A., Giommi, P., Perri, M., Verrecchia, F., &

Tosti, G. 2009, A&A, 501, 879,

[doi: 10.1051/0004-6361/200810865](http://doi.org/10.1051/0004-6361/200810865)

Tramacere, A., Massaro, E., & Taylor, A. M. 2011, ApJ,
[739, 66, doi: 10.1088/0004-637X/739/2/66](http://doi.org/10.1088/0004-637X/739/2/66)

Urry, C. M., & Padovani, P. 1995, PASP, 107, 803,
[doi: 10.1086/133630](http://doi.org/10.1086/133630)

Wang, J. M., Ho, L. C., & Staubert, R. 2003, A&A, 409,
[887, doi: 10.1051/0004-6361:20031218](http://doi.org/10.1051/0004-6361:20031218)

Wang, J.-M., Staubert, R., & Ho, L. C. 2002, ApJ, 579,
[554, doi: 10.1086/342875](http://doi.org/10.1086/342875)

Wenger, M., Ochsenbein, F., Egret, D., et al. 2000, A&AS,
[143, 9, doi: 10.1051/aas:2000332](http://doi.org/10.1051/aas:2000332)

Wills, B. J., Wills, D., Breger, M., Antonucci, R. R. J., &
[Barvainis, R. 1992, ApJ, 398, 454, doi: 10.1086/171869](http://doi.org/10.1086/171869)

Xiong, D., Bai, J., Fan, J., et al. 2020, ApJS, 247, 49,
[doi: 10.3847/1538-4365/ab789b](http://doi.org/10.3847/1538-4365/ab789b)

Yang, J. H., Fan, J. H., Liu, Y., et al. 2022, ApJS, 262, 18,
[doi: 10.3847/1538-4365/ac7deb](http://doi.org/10.3847/1538-4365/ac7deb)



Zamaninasab, M., Clausen-Brown, E., Savolainen, T., &


Tchekhovskoy, A. 2014, Nature, 510, 126,


[doi: 10.1038/nature13399](http://doi.org/10.1038/nature13399)


Zdziarski, A. A., Sikora, M., Pjanka, P., & Tchekhovskoy,


[A. 2015, MNRAS, 451, 927, doi: 10.1093/mnras/stv986](http://doi.org/10.1093/mnras/stv986)


Zhang, J., Liang, E.-W., Zhang, S.-N., & Bai, J. M. 2012,


[ApJ, 752, 157, doi: 10.1088/0004-637X/752/2/157](http://doi.org/10.1088/0004-637X/752/2/157)


Zhang, S. N., Cui, W., Chen, W., et al. 2000, Science, 287,


[1239, doi: 10.1126/science.287.5456.1239](http://doi.org/10.1126/science.287.5456.1239)


Zheng, Y. G., Kang, S. J., Yang, C. Y., & Bai, J. M. 2019,


[ApJ, 873, 7, doi: 10.3847/1538-4357/ab02fb](http://doi.org/10.3847/1538-4357/ab02fb)


[—. 2020, MNRAS, 499, 1188, doi: 10.1093/mnras/staa2919](http://doi.org/10.1093/mnras/staa2919)


Zheng, Y. G., Long, G. B., Yang, C. Y., & Bai, J. M. 2018,


[MNRAS, 478, 3855, doi: 10.1093/mnras/sty1323](http://doi.org/10.1093/mnras/sty1323)


Zheng, Y. G., Yang, C. Y., Zhang, L., & Wang, J. C. 2017,


[ApJS, 228, 1, doi: 10.3847/1538-4365/228/1/1](http://doi.org/10.3847/1538-4365/228/1/1)


Zhou, R. X., Zheng, Y. G., Zhu, K. R., & Kang, S. J. 2021,


[ApJ, 915, 59, doi: 10.3847/1538-4357/abfe69](http://doi.org/10.3847/1538-4357/abfe69)


Zhou, R. X., Zheng, Y. G., Zhu, K. R., Kang, S. J., & Li,


[X. P. 2024, ApJ, 962, 22, doi: 10.3847/1538-4357/ad0a66](http://doi.org/10.3847/1538-4357/ad0a66)


Zhu, K. R., Kang, S. J., Zhou, R. X., & Zheng, Y. G. 2021,


[ApJ, 916, 93, doi: 10.3847/1538-4357/ac088c](http://doi.org/10.3847/1538-4357/ac088c)


