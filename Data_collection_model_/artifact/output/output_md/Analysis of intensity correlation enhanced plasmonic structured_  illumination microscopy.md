Letter Optics Letters 1

# **Analysis of intensity correlation enhanced plasmonic** **structured illumination microscopy**


**A** **NTON** **C** **LASSEN** [1,2,3,*] **, X** **INGHUA** **L** **IU** [1,2] **, A** **LEKSEI** **M. Z** **HELTIKOV** [1,4,5,6] **,** **AND** **G** **IRISH** **S. A** **GARWAL** [1,2,3]


1 _Institute for Quantum Science and Engineering, Texas A&M University, College Station, TX 77843-4242, USA_
2 _Department of Physics and Astronomy, Texas A&M University, College Station, TX 77843-4242, USA_
3 _Department of Biological and Agricultural Engineering, Texas A&M University, College Station, TX 77843-4242, USA_
4 _Physics Department, International Laser Center, M. V. Lomonosov Moscow State University, Moscow 119992, Russia_
5 _Russian Quantum Center, Skolkovo, Moscow Region 143025, Russia_
6 _Kazan Quantum Center, A. N. Tupolev Kazan National Research Technical University, Kazan 420126, Russia_
- _Corresponding author: aclassen@tamu.edu_


_Compiled March 22, 2021_



**We propose to enhance the performance of localized**
**plasmon structured illumination microscopy (LP-SIM)**
**via intensity correlations. LP-SIM uses sub-wavelength**
**illumination patterns to encode high spatial frequency**
**information. It can enhance the resolution up to three-**
**fold before gaps in the OTF support arise. For blinking**
**fluorophores or for quantum antibunching an intensity**
**correlation analysis induces higher harmonics of the il-**
**lumination pattern and enlarges the effective OTF. This**
**enables ultrahigh resolutions without gaps in the OTF**
**support, and thus a fully deterministic imaging scheme.**
**We present simulations that include shot and external**
**noise and demonstrate the resolution power under real-**
**istic photon budgets. The technique has potential in**
**light microscopy where low-intensity illumination is**
**paramount while aiming for high spatial but moderate**
**temporal resolutions.** © 2021 Optical Society of America


[http://dx.doi.org/10.1364/ao.XX.XXXXXX](http://dx.doi.org/10.1364/ao.XX.XXXXXX)


The resolution of optical microscopy is limited by diffraction
to around half the wavelength of light. Today, various superresolution microscopy techniques overcome this limit by drawing
on effects from statistical, non-linear and quantum optics [ 1 – 5 ].
Yet, each method comes with specific requirements and tradeoffs, leading to either low imaging speeds, limited resolution
improvements, high complexity of use, limited applicability, or
the need for prohibitively high illumination intensities. Structured illumination microscopy (SIM) is considered to be one of
the most powerful and versatile techniques due to its combination of resolution improvement with good acquisition speed
and flexibility of use [ 6 ]. SIM relies on spatial frequency mixing to double the resolution within the linear regime. Another
approach utilizes intensity auto-correlations, evaluated from an
image series. For these intensity correlation microscopy (ICM)
techniques, statistically blinking fluorophores [ 4 ] or quantum
emitters that exhibit anti-bunching [ 5 ] can be used. The first
approach is well-known as super-resolution optical fluctuation



imaging (SOFI) [ 4 ]. SOFI can be implemented without adjustments to microscope system but it leverages temporal resolution
to achieve a higher spatial resolutions as it is necessary to acquire
sufficient blinking statistics within a frame set.
Recently, we found that SIM and ICM can be combined into
_structured illumination intensity correlation microscopy_ (SI-ICM)

[ 7, 8 ]. For correlation order _m_ the enhancement scales favorably as up to _m_ + _m_ = 2 _m_ . Since ICM and SIM are both linear,
SI-ICM can operate at linear low-intensity illuminations. We
point out that the SI-ICM principle can equally be applied in
confocal microscopy as was successfully demonstrated using
anti-bunching [ 9 ] or blinking [ 10 ]. The advantage of widefield
SIM — as compared to confocal — is the stronger amplification of high spatial frequency information, resulting in better
effective resolutions [ 6 ]. This is the result of selective spatial
frequency mixing with only the highest spatial frequency _±_ **k** 0
of the illumination pattern _I_ str ( **r** ) = 1 + 1 cos ( **k** 0 **r** + _ϕ_ ) . Linear
SIM is diffraction-limited to illumination frequencies **k** 0 _≤_ **k** max,
leading to the total passband _|_ **k** 0 + **k** max _| ≤_ 2 _k_ max, where _k_ max
is the highest spatial frequency transmitted by optical transfer
function (OTF) of the imaging system _H_ ( **k** ) _≡_ _FT_ _{_ _h_ ( **r** ) _}_, and
_h_ ( **r** ) is the corresponding point spread function (PSF).
Here, we propose to combine SI-ICM with localized plasmon SIM (LP-SIM) [ 11, 12 ]. LP-SIM enables sub-wavelength
illuminations with **k** 0 _>_ **k** max, yet **k** 0 = 2 **k** max should not be
exceeded to prevent gaps in the OTF support (see upper row in
Fig. 1). The option to work with **k** 0 _≥_ 2 **k** max and gaps in the
OTF support has been explored [ 12 ], but such an approach is not
deterministic and can lead to artifacts since spatial frequency information in the gaps is truly lost. The gaps in the OTF support
will result in a real-space PSF with strong side-lobes. While this
may be OK for sparse samples, the side-lobes can significantly
skew the final image in non-sparse samples (e.g. compare the
upper and lower LP-SIM images in the third column of Fig. 2).
Notably, the goal of superresolution imaging techniques is to
resolve very fine close-by structures which inherently must carry
a higher fluorophore density to be imaged with a high fidelity
(according to the Nyquist sampling theorem). The deterministic resolution enhancement of LP-SIM alone is thus limited to
the factor 3. LP-SI-ICM, however, would highly benefit from


Letter Optics Letters 2


highly enlarged OTF support (see Fig. 1), mathematically expressed through the formula [14]



**Fig. 1.** The surface plots represent the total OTF passband for
various post-processing steps. Gaussian OTF disks have been
used as an approximation to the standard 2D widefield OTF.
The illumination frequency is chosen as _|_ **k** 0 _|_ = 3 _k_ max, creating
gaps in the OTF support of SIM but not SI-ICM.


spatial frequencies **k** 0 _>_ 2 **k** max since the enlarged OTF of ICM
_H_ 2 ( **k** ) _≡_ _FT_ _{_ _h_ ( **r** ) [2] _}_ prevents an early formation of gaps and
spatial frequency mixing with the higher harmonic cos ( 2 **k** 0 **r** )
samples very high spatial frequency information around _±_ 2 **k** 0 .
The total OTF passband for LP-SIM and LP-SI-ICM with illumination wave vector **k** 0 = 3 **k** max is illustrated in Fig. 1. A mostly
homogenous gap-less OTF support and a highly enhanced total
passband are clearly visible.
The object to be imaged _n_ ( **r** ) ∝∑ _i_ _[N]_ = 1 _[δ]_ [(] **[r]** _[ −]_ **[r]** _[i]_ [)] [ is assumed to]
be an ensemble of point-like emitters at positions **r** _i_ . We assume
the illumination _I_ str ( **r**, _α_, _ϕ_ _j_ ) to be flat for widefield and ICM,
and sinusoidally modulated for SIM and SI-ICM, with _α_ and _ϕ_ _j_
being the orientation and phase of the pattern. The mathematical
expressions for the widefield microscopy, ICM, SIM, and SI-ICM
signals are then given as [8].


_N_
# ⟨ I ( r, t ) ⟩ = ∑ i = 1 [h] [(] [r] [ −] [r] [i] [)]



_N_
# ICM 2 ( r ) = ∑ i = 1 [h] [(] [r] [ −] [r] [i] [)] [2]


_N_
# SIM ( r ) = ∑ i = 1 [h] [(] [r] [ −] [r] [i] [)] [ I] [str] [(] [r] [i] [,] [ α] [,] [ ϕ] [j] [)]


_N_
# SI-ICM 2 ( r ) = ∑ i = 1 [h] [(] [r] [ −] [r] [i] [)] [2] [ I] [str] [(] [r] [i] [,] [ α] [,] [ ϕ] [j] [)] [2]



**(1)**



˜ ∑ _j_ _c_ _[∗]_ _j_ _[H]_ _[∗]_ [(] **[k]** [ +] **[ k]** _[j]_ [)] [ ˜] _[n]_ [j] [(] **[k]** [)]
_n_ new ( **k** ) = ∑ _j_ _|_ _c_ _j_ _H_ ( **k** + **k** _j_ ) _|_ [2] + _γ_ [2] _[A]_ [(] **[k]** [)] [,] **(3)**


where _γ_ [2] is a constant that prevents division by zero and should
be chosen noise-dependently. _A_ ( **k** ) is a triangular apodization
function which reduces ringing in the final real-space image. The
maximum cut-off values for SIM and SI-ICM are _k_ max + _k_ 0 and
2 ( _k_ max + _k_ 0 ), respectively. If noise in the outer rims of the OTF
support is too strong the cut-off values can be slightly reduced to
suppress noise. Finally, we point out that any plasmon assisted
illumination leads to intrinsic surface imaging since the electric
field distribution _E_ = exp ( _ik_ _x_ _x_ _−_ _σz_ ) with _σ_ [2] = _−_ ( 2 _π_ / _λ_ ) [2] + _k_ [2] _x_
decays along the _z_ -axis, thus imaging structures that are located
within 100 nm of the substrate surface [11].
Simulations of final images for widefield microscopy, ICM,
LP-SIM, and LP-SI-ICM are shown in Fig. 2, and strikingly illustrate the potential advantage of combining LP-SIM with the
SI-ICM principle. Here we assumed sequential sinusoidal illumination patterns in a 2D plane. We utilized three different
software tools. The simulation of raw frames with blinking
fluorophores was implemented via the SOFI Simulation Tool
(SOFIsim) software described in [ 15 ].Note that Poisson sampling
of realistic photon number counts into the CCD pixel array intrinsically accounts for shot noise in the raw frames. External
and readout noise can be added along with a finite quantum
efficiency of the CCD camera. We modified the software to include the user-defined “ATM” mask and to enable scaling of
emitter intensities by _I_ str ( **r** _i_, _α_, _ϕ_ _j_ ), as in the third line of Eq. (1).
The auto-correlation analysis to obtain intermediate ICM frames
was conducted via the Fourier SOFI (fSOFI) software package
described in [ 16 ]. The intermediate LP-SIM frames are the averages of the simulated raw frames per orientation and phase
(without correlation analysis). The final widefield and ICM images are simply the sum over all orientations and phases of the
intermediate LP-SIM and ICM “frames”, respectively. The intermediate LP-SIM and ICM frames were post-processed according
to eqs. (2) and (3) by custom-written software in Matlab. If the
patterns are subject to aberrations or are in general unknown the
reconstruction can still be achieved by use of so-called Blind SIM
algorithms. These algorithms are robust and were previously
used in LP-SIM since LP patterns are not perfectly sinusoidal

[ 11, 12 ]. The details of these procedures can be looked up elsewhere [ 1, 7, 8, 12, 14, 17, 18 ]. Other experimental imperfections
(such as aberrations in the detection PSF) may reduce the SNR
but would not render the technique unviable in general.
The simulation parameters for the optical system were chosen
as: wavelength _λ_ = 600 nm, magnification _M_ = 100, numerical
aperture _A_ = 1.3, pixel size 6.45 _µm_ _×_ 6.45 _µm_, and an array of
64 _×_ 64 pixels. The simulation software utilizes a Gaussian PSF
_h_ ( _x_, _y_ ) = exp [ _−_ ( _x_ [2] + _y_ [2] ) / 2 _σ_ [2] ] to approximate the well-known
Airy disk _h_ ( _r_ ) = ( 2 _J_ 1 ( _r_ ) / _r_ ) [2] . The FWHM of the Gaussian PSF is
chosen according to the Rayleigh resolution limit _d_ _R_ _≡_ 0.61 _λ_ / _A_
to roughly match the resolution power of the Airy disk. Note
however, that it might be more realistic to match the respective
FWHMs of both PSFs, which for the Airy disk reads _≈_ 0.51 _λ_ / _A_,
resulting in a close to 20 % discrepancy. In our SIM software we
kept the original _d_ _R_ _≡_ 0.61 _λ_ / _A_ scaling for the Gaussian PSF
and OTF, respectively, to not alter the reconstruction. For the
illumination we chose _k_ 0 = 2 _k_ max . Accounting for the discrepancy in the FWHM of the PSFs one can argue that is effectively



Note that, the second and fourth line are the result of an intensity
correlations analysis conducted on a set of raw frames that capture the blinking statistics of the fluorophores [ 4 ], or the result
of antibunching photon-correlation measurements [ 5, 9 ]. Taking
the Fourier transforms yields.

# FT { SIM ( r ) } = H ( k ) × ∑ j c j e [i][ϕ] [j] n ˜ ( k − k j )

**(2)**
# FT { SI-ICM 2 ( r ) } = H 2 ( k ) × ∑ l d l e [i][φ] [l] n ˜ ( k − k l )


where the sums are taken over the spatial frequency components ( **k** _j_, _ϕ_ _j_, _c_ _j_ ) and ( **k** _l_, _φ_ _l_, _d_ _l_ ) contained in _I_ str ( **r** ) and _I_ str ( **r** ) [2],
respectively. Note that, the enlarged OTF _H_ 2 ( **k** ) also reduces the
need for many orientations _α_ (as compared to non-linear SIM
techniques [13]).
The individual components can be computationally unmixed
from a set of linearly independent images, which are acquired
by varying the phases _ϕ_ _j_ and _φ_ _l_, respectively. Post-processing is
achieved by shifting the disentangled components back to their
true positions in Fourier space [ _c_ _j_ _H_ ( **k** ) ˜ _n_ ( **k** _−_ **k** _j_ ) _→_ _n_ ˜ _j_ ( **k** ) _≡_
_c_ _j_ _H_ ( **k** + **k** _j_ ) ˜ _n_ ( **k** ) ], re-scaling and appropriate merging into a


Letter Optics Letters 3


**Fig. 2.** The two samples consist of emitters aligned along the letters A, T and M. In the upper sample the emitter spacing is less than
half the Rayleigh limit _d_ _R_, indicated by the white bar. The original pixel size corresponds to _d_ _R_ _≈_ 4.36 pixels, fulfilling Nyquist sampling for widefield and ICM. The LP-SIM and LP-SI-ICM image Fourier spectra have been eight-fold zero-padded to accommodate
the increased resolution in real space. The lower sample is shrunk by a factor of 2, rendering emitter separation smaller than _d_ _R_ / 4.
The images show final results for widefield microscopy, ICM, LP-SIM, and LP-SI-ICM (left to right).



closer to the value _k_ 0 _≈_ 2.4 _k_ max . Before final assembly, the LPSIM and LP-SI-ICM image Fourier spectra have been eight-fold
zero-padded to accommodate the increased resolution in real
space. The original pixel size corresponds to _d_ _R_ _≈_ 4.36 pixels,
fulfilling Nyquist sampling for the widefield and ICM images.

In the simulation software the frame rate was set as 100
frames/s (10 ms per frame). The acquisition time per orientation and phase of the structured illumination pattern was set
to 2 s, resulting in 200 raw frames each. The fluorophore on- and
off-time were set to 20 ms and 40 ms, respectively. The photon
number per emitter (in the on state) per frame was set to 800.
The background photon count was set to zero. In addition the
camera gain was set to 6 and the quantum efficiency to 0.9, the
readout noise to the lowest value allowed by the software 0.1 rms
and the dark current to the lowest value 0.001 electrons/pixel/s.
We call this setting the “low noise/strong signal” scenario.
The larger ATM structure is just resolved by widefield microscopy and slightly better resolved by the ICM signal (improvement of _√_ 2, without deconvolution). The individual emit
ters are not resolved since their separation is smaller than half
the Rayleigh limit _d_ _R_ / 2. LP-SIM and LP-SI-ICM resolve each
emitter position, but the LP-SIM PSF suffers from strong sidelobes due to small gaps in the OTF support (due to _k_ 0 _≈_ 2.4 _k_ _max_ ).
The second structure is two-fold shrunk in size and hardly resolved by the widefield and ICM images. LP-SIM achieves a
higher resolution but the strong side-lobes of the LP-SIM PSF
reduce the image fidelity, making the reconstruction not fully deterministic. LP-SI-ICM is still capable of resolving the structure
with a high fidelity and some individual emitter positions, but in
general the influence of (shot) noise is already apparent. The advantages of LP-SI-ICM are two-fold. First, the second harmonic
reaches out to _±_ 2 _|_ **k** 0 _| ≈±_ 4.8 _k_ max and second, the individual
OTF disks _H_ 2 ( **k** ) _≡_ _FT_ _{_ _h_ ( **r** ) [2] _}_ prevent an early formation of



gaps. Note that for LP-SIM utilizing the theory PSF/OTF without noise would not significantly enhance the image fidelity
since the strong PSF side-lobes can not be removed. The value
_k_ 0 _≈_ 2.4 _k_ _max_ for LP-SI-ICM still highly suppresses the appearance of side-lobes and this value can be readily implemented
with previous experimental setups and plasmonic substrates
made of silver nano-pillars of 60 nm size and 100 _−_ 200 nm pitch

[ 11, 12 ]. Varying the wavelength and/or the numerical aperture
of the microscope objective for fluorescence collection would
change the effective value of _k_ 0 .
The image acquisition procedure would require a total of 50 s
(10 ms/frame, 25 patterns, 200 raw frames). Adjusting the phase
and orientation of the structured illumination patterns can be
implemented with fast mirror galvanometers such that we do
not assign any time. Post processing of the data can be executed
later. If necessary the software can be adjusted to provide a closeto live feedback, since the intensity correlation analysis and the
SIM post-processing are fast. To achieve faster imaging a higher
frame rate on the order of 1 ms/frame would be beneficial. The
number of orientations for the structured illumination can be
reduced to three, and the raw frames per pattern to 100. The
total measurement time would then read 1.5 s (1 ms/frame,
15 patterns, 100 raw frames). To counterbalance lower photon
counts the illumination intensity should be increased.
To illustrate a reduction in raw frames and lower signal levels,
an additional simulation was conducted for “high noise/low
signal” settings, which were chosen as 100 raw frames per illumination pattern, 200 photons per emitter (in the on state) per
frame, 2 background photons per camera pixel per frame, 0.7
quantum efficiency, 6 camera gain, 1.6 rms pixel readout noise,
0.06 electrons/pixel/s dark current. In the reconstruction we
slightly reduced the size of the triangular cut-off and increased
the size of _γ_ to suppress noise (see Eq. (3)). The resulting fi

Letter Optics Letters 4


tions the imaging speed may be highly enhanced. The proposed
technique has potential in light microscopy where low-intensity
illumination is paramount while aiming for high spatial but
moderate temporal resolutions.


**FUNDING INFORMATION**


Robert A. Welch Foundation (Award numbers: A-1943-20180324
and A-1801-20180324); Russian Science Foundation (project 2012-00088 – ultrabroadband optics); Ministry of Science and
Higher Education of the Russian Federation (14.Z50.31.004017/02/2017); Russian Foundation for Basic Research (projects
18-29-20031, 19-02-00473);


**ACKNOWLEDGEMENTS**


A. C. acknowledges support from the Alexander von Humboldt
Foundation in the framework of a Feodor Lynen Research Fellowship.


**DISCLOSURES**


The authors declare no conflicts of interest.



**Fig. 3.** The samples are equivalent to Fig. 2. In the simulation
the “high noise/low signal” settings were used (see text).


nal images for the same “ATM” structures are shown in Fig. 3.
The final images suffer from enhanced noise and thus represent
lower fidelity reconstructions. Nonetheless the basic structure is
still apparent, both for LP-SIM and LP-SI-ICM.
To quantify the resolution further we conducted some additional simulations with randomly distributed emitters and
applied a FRC analysis [ 19 ]. We used standard settings and
looked at the 1/2-bit and 1-bit resolution criteria. We obtained
the following resolution values from low noise simulations of
WF, ICM, LP-SIM and LP-SI-ICM images (from left to right, in
units of pixels): (25.0, 18.2, 9.0, 4.5) for 1/2-bit, and (25.0, 19.2,
9.1, 5.6) for 1-bit. Note that the FRC analysis yields slightly better results for WF microscopy than expected from the Rayleigh
limit 8 _×_ 4.36 pixels _≈_ 34.5 pixels (after interpolation). For high
noise simulations we obtained (from left to right, in units of
pixels): (26.3, 22.2, 9.7, 5.9) for 1/2-bit, and (27.0, 23.2, 9.8, 6.5)
for 1-bit. The results are generally in good agreement with the
visual perception of the resolution enhancements.
Another avenue to significantly imaging speeds would be the
use of antibunching correlation measurements [ 7, 9, 20 ]. This
might be possible in the future with novel camera technology
such as SPAD arrays. The SNR values for ultra short measurement times can then be quite low, but one can utilize the same
imaging speed as for LP-SIM. Moreover, the lower resolution
SIM data (from the same data set) can be augmented by the highresolution low-SNR quantum correlation data via joint sparse
recovery, as has been demonstrated in the confocal variant of
SI-ICM with antibunching correlation measurements [20].
In conclusion, we proposed to enhance localized plasmon
SIM by use of intensity auto-correlations. The advantages are
two-fold. First, the resolution is highly enhanced because higher
harmonics of the illumination pattern arise and second, the
larger OTF from intensity correlations prevents an early formation of gaps in the OTF support. We presented simulations that
demonstrate the performance for realistic photon budgets and
with external noise sources. With the development of camera
technologies to reliably measure antibunching photon correla


**REFERENCES**


1. M. G. L. Gustafsson, J. Microsc. **198**, 82 (2000).
2. S. W. Hell and J. Wichmann, Opt. Lett. **19**, 780 (1994).
3. E. Betzig, G. H. Patterson, R. Sougrat, O. W. Lindwasser, S. Olenych,
J. S. Bonifacino, M. W. Davidson, J. Lippincott-Schwartz, and H. F.
Hess, Science **313**, 1642 (2006).
4. T. Dertinger, R. Colyer, G. Iyer, S. Weiss, and J. Enderlein, Proc. Natl.
Acad. Sci. USA **106**, 22287 (2009).
5. O. Schwartz, J. M. Levitt, R. Tenne, S. Itzhakov, Z. Deutsch, and
D. Oron, Nano Lett. **13**, 5832 (2013).
6. F. Ströhl and C. F. Kaminski, Optica **3**, 667 (2016).
7. A. Classen, J. von Zanthier, M. O. Scully, and G. S. Agarwal, Optica **4**,
580 (2017).
8. A. Classen, J. von Zanthier, and G. S. Agarwal, Opt. Express **26**, 27492
(2018).
9. R. Tenne, U. Rossman, B. Rephael, Y. Israel, A. Krupinski-Ptaszek,
R. Lapkiewicz, Y. Silberberg, and D. Oron, Nat. Photon. **13**, 116 (2019).
10. A. Sroda, A. Makowski, R. Tenne, U. Rossman, G. Lubin, D. Oron, and
R. Lapkiewicz, Optica **7**, 1308 (2020).
11. J. L. Ponsetto, A. Bezryadina, F. Wei, K. Onishi, H. Shen, E. Huang,
L. Ferrari, Q. Ma, Y. Zou, and Z. Liu, ACS Nano **11**, 5344 (2017).
12. A. Bezryadina, J. Zhao, Y. Xia, Y. U. Lee, X. Zhang, and Z. Liu, Opt.
Lett. **44**, 2915 (2019).
13. M. G. L. Gustafsson, Proc. Natl. Acad. Sci. USA **102**, 13081 (2005).
14. M. G. L. Gustafsson, L. Shao, P. M. Carlton, C. J. R. Wang, I. N.
Golubovskaya, W. Z. Cande, D. A. Agard, and J. W. Sedat, Biophys. J.
**94**, 4957 (2008).
15. A. Girsault, T. Lukes, A. Sharipov, S. Geissbuehler, M. Leutenegger,
W. Vandenberg, P. Dedecker, J. Hofkens, and T. Lasser, PLOS ONE
**11**, 1 (2016).
16. S. C. Stein, A. Huss, D. Hähnel, I. Gregor, and J. Enderlein, Opt.
Express **23**, 16154 (2015).
17. R. Ayuk, H. Giovannini, A. Jost, E. Mudry, J. Girard, T. Mangeat,
N. Sandeau, R. Heintzmann, K. Wicker, K. Belkebir, and A. Sentenac,
Opt. Lett. **38**, 4723 (2013).
18. S. Labouesse, M. Allain, J. Idier, S. Bourguignon, A. Negash, P. Liu, and
A. Sentenac, “Fluorescence blind structured illumination microscopy:
A new reconstruction strategy,” in _2016 IEEE International Conference_
_on Image Processing (ICIP),_ (2016), pp. 3166–3170.
19. N. Banterle, K. H. Bui, E. A. Lemke, and M. Beck, J. Struct. Biol **183**,
363 (2013).
20. U. Rossman, R. Tenne, O. Solomon, I. Kaplan-Ashiri, T. Dadosh, Y. C.
Eldar, and D. Oron, Optica **6**, 1290 (2019).


