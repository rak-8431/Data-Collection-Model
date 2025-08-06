# Hybrid iterating-averaging low photon budget Gabor holographic microscopy

#### Mikołaj Rogalski [1,] *, Piotr Arcab [1], Emilia Wdowiak [1], José Ángel Picazo-Bueno [2,3], Vicente Micó [2], Michał Józwik [1], Maciej Trusiak [1,^]

1 Institute of Micromechanics and Photonics, Warsaw University of Technology, 8 Sw. A. Boboli St.,

02‑525 Warsaw, Poland


2 Departamento de Óptica y Optometría y Ciencias de la Visión, Universidad de Valencia,

C/Doctor Moliner 50, 46100 Burjassot, Spain


3 Biomedical Technology Center, University of Muenster, Mendelstr. 17 D-48149, Muenster,

Germany


*mikolaj.rogalski.dokt@pw.edu.pl


^ maciej.trusiak@pw.edu.pl

# Abstract


One of the primary challenges in live cell culture observation is achieving high-contrast imaging

with minimal impact on sample behavior. Quantitative phase imaging (QPI) techniques address

this by providing label-free, high-contrast images of transparent samples. Measurement system’s
influence may be further reduced by imaging samples under low illumination intensity (low
photon budget – LPB), thereby minimizing photostimulation, phototoxicity, and photodamage,
and enabling high-speed imaging. LPB imaging is particularly challenging in QPI due to significant
camera shot noise and quantification noise. Digital in-line holographic microscopy (DIHM),
working with or without lenses, is a QPI technique known for its robustness to quantification
noise. However, reducing simultaneously the camera shot noise and the inherent in-line

holographic twin image disturbances remain a critical, yet unaddressed, challenge. This study
introduces an innovative iterative Gabor averaging (IGA) algorithm designed specifically for filling
this important scientific gap in multi-frame DIHM under LPB conditions. We evaluated the
performance of the IGA on simulated data showing that it outperformed traditional algorithms in

terms of reconstruction accuracy under high noise conditions. Those results were corroborated

by experimental validation involving high-speed imaging of dynamic sperm cells and a phase test
target under significantly reduced illumination power. Additionally, the IGA algorithm proved
successful in reconstructing optically thin samples, which typically produce low signal-to-noise

ratio holograms even under high photon budget conditions. These advancements facilitate

photostimulation-free and high-speed imaging of dynamic biological samples and enhance the

capability to image samples with extremely low optical thickness, potentially transforming

various applications in biomedical and environmental imaging.


# Introduction

Imaging live bio-samples, such as cell cultures, poses a significant challenge in optical
microscopy due to their inherent transparency, which leads to generally very low contrast.

Quantitative phase imaging (QPI) techniques have emerged as a popular solution for visualizing

transparent objects with high contrast, independent of their absorption properties [1], [2]. QPI

methods are based on measuring the phase delay between the light wave that passes through the

sample and the light wave that passes through its surrounding medium. As long as the optical
thickness of the sample and the surrounding medium differs, QPI methods can provide highcontrast images even for completely transparent samples. Additionally, QPI reconstruction yields

quantitative information about the sample’s optical thickness [3].


Among the various QPI methods, digital in-line holographic microscopy (DIHM) is particularly

noteworthy [4]. DIHM setups distinguish themselves from other QPI techniques due to their
simplicity and cost-effectiveness. For example, DIHM can be implemented in classical brightfield
microscopes with added coherent illumination module [5], [6]. But probably the biggest
advantages come in lensless microscopy configuration (lensless DIHM) [7], [8], which, aside from
being extremely simple, size-optimized and cost-effective (as it eliminates the need for
microscope objectives and embodiments), offers exceptionally large fields of view (easily over
100 mm²) with reasonable spatial resolution (typically around 1-2 µm) – a so-called high space
bandwidth-product imaging [9]. By eliminating microscope objectives, lensless phase
microscopes also avoid optical aberrations, depth of field, and working distance limitations.


DIHM belongs to a broader category of computational microscopy techniques [10] where data

captured by the camera requires appropriate processing to reconstruct physically meaningful

information. Although DIHM reconstruction ideally requires only a single image (in-line hologram),
single-frame reconstructions are plagued by the twin image effect [7], [8] – a disturbance
numerical phenomenon resulting from lack of phase information at the camera plane. Minimizing
this effect – and thus improving QPI results – from a single hologram is an ill-posed problem, which
can be partially addressed through regularization [11], [12] or deep learning approaches [13], [14].

More robust methods for twin image minimization involve capturing multiple images under
different imaging conditions (e.g., different camera positions along the optical axis [15], [16] or
different illumination wavelengths [17]–[19]). Multi-frame reconstruction is a well-posed problem
that can efficiently converge to the true solution. However, its main drawback is the need to
collect multiple images, which is usually done sequentially, reducing temporal resolution and

increasing hardware burden.


Another significant challenge in imaging live cell cultures is to avoid the photostimulation [20] and
in more severe cases phototoxicity [21], [22] and photodamage [23], [24] of the cells due to the
influence of illumination light. This influence can be mitigated by reducing the illumination
radiation dose, leading to low photon budget (LPB) imaging conditions characterized by low

illumination power relative to the measurement time (camera exposure time). LPB conditions can

also arise when imaging samples in high speed scenario [25] or using exotic wavelengths that
greatly fall outside the detector's optimal quantum efficiency range [26], [27].


LPB imaging conditions in QPI [28]–[32] are challenging due to two primary factors: (1) low signal
to-noise ratio (SNR), resulting in images marred by camera shot noise, and (2) low signal intensity,
leading to quantification noise (when the signal is sampled by a low number of camera gray
levels). Interestingly, as shown by our previous results [33], DIHM demonstrates great potential in
LPB imaging using single-frame setups due to its reduced sensitivity to quantification noise


compared to other QPI systems. This capability allowed for high-accuracy DIHM reconstructions

even from images collected with only few camera’s gray levels. Nonetheless, the persistent

challenges include the presence of camera shot noise and twin image perturbation, which are
very difficult to minimize simultaneously from a single acquired image (although training deep
neural network with noisy data [28]–[31], [34] or employing appropriate regularizations [12], [35],

[36] may potentially allow for enhanced reconstructions).


Intuitively, the drawbacks of single-frame DIHM methods in LPB imaging should be mitigated by

multi-frame DIHM techniques. As previously stated, multi-frame iterative DIHM algorithms are

more robust against twin image disturbance than single-frame methods. Additionally, acquiring

multiple images can also aid in averaging shot noise. However, the conventional iterative QPI

methods are generally known for their low accuracy when working with noisy data [37]–[39], and

as shown by our novel results presented in this paper, this is also the case in DIHM.


In this work, we propose a novel, open-source [40], multi-frame DIHM reconstruction framework
specifically designed to simultaneously minimize shot noise and twin image disturbance in LPB
conditions. We evaluate the robustness of the proposed method through numerical simulations,
demonstrating, for the first time to the best of our knowledge, the ability to effectively reduce both
types of noise without compromising image resolution. The numerical results are validated by

experimental LPB imaging outcomes of (1) a static two-photon polymerization (TPP) printed phase

object measured in a lensless DIHM setup and (2) a dynamic sperm cell sample imaged in a highspeed brightfield microscope DIHM. Furthermore, we show that the proposed algorithm can be
successfully applied to measure extremely low phase change samples by imaging a phase test

target with a thickness of only 16 nm (0.08 rad phase thickness) – a very challenging case even

under high photon budget (HPB) imaging conditions.

# Methods

## DIHM and Lensless DIHM systems


Figure 1(a) illustrates the scheme of the DIHM system used in this study that, essentially, was the

same one as presented in Ref. [5], [6]. The system consisted of a regular upright microscope
embodiment (Olympus BX-60 with UMPlanFl 20X 0.46NA objective) where a fiber coupled diode
laser was externally inserted to provide coherent illumination in the system. The multiwavelength

laser source (Blue Sky Research (SpectraTec 4 STEC4 405/450/532/635 nm) provided RGB

(450/532/635 nm) illumination and a RGB camera (Ximea USB3 MQ042CG-CM, CMOS sensor

type, 2048 × 2048 pixels, 5.5 μm pixel pitch, 90 fps) was used to record the RGB holograms in a

single snapshot. As in previous setups [5], [6], the sample was moved away from the microscope

lens so that the image plane was located before the digital sensor plane. Under these conditions,

the camera recorded three color-coded in-line holograms with free-space propagation defocus
each one of them from the image plane as in a classical Gabor configuration. LPB imaging
conditions were introduced by lowering the camera exposure time, extremely important regime in

high-speed imaging scenarios.


Figure 1(b) depicts the scheme of the lensless DIHM system employed. The laser used in this

system (CNI Lasers MGL-FN-561-20 mW, λ = 561 nm) emitted light with linear polarization. To

facilitate easy control of the illumination power, a linear polarizer was positioned directly after the

laser. By rotating the polarizer, the illumination intensity could be easily adjusted, ranging from
zero to the maximum laser power. The light was then coupled into a fiber (Thorlabs P1-460B-FC

1), with the fiber end aligned on-axis with the camera (ALVIUM Camera 1800 U-2050 m mono
Bareboard, pixel size 2.4 × 2.4 µm, 5496 × 3672 pixels), at a distance of approximately 20 cm from

the camera plane. The camera was mounted on a translational stage (Thorlabs KMTS25E/M),

allowing for precise control over the distance between camera and sample planes.


Despite the significant differences, both systems are based on the same physical principles
(Gabor in-line holography), allowing for similar processing paths to reconstruct the data acquired.

In both systems, the sample was illuminated with a quasi-monochromatic wave illumination. The
sample's complex optical field was then propagated in free space to the camera (in the lensless
DIHM system) or to the objective focal plane and subsequently imaged onto the camera (in the

DIHM system). The camera captures the amplitude part of the free-space propagated (defocused)
optical field (in-line hologram), which can be then numerically backpropagated [41], [42] to the
sample/image plane to retrieve its complex (amplitude and phase) distribution – this is known as

the Gabor holography reconstruction scheme (GHR) [43].


Due to the lack of the phase information in the recording process performed at the camera plane,
GHR is compromised by the twin image presence. As discussed in the Introduction, this effect
can be minimized via iterative approach introducing data multiplexity – collecting several different
holograms using varied illumination wavelengths or defocus distances. In the used DIHM system,
data multiplexity was achieved by illuminating the sample with three different RGB wavelengths,
thereby producing three different holograms simultaneously, each captured by a different color
channel of the RGB camera. In the lensless DIHM system, data multiplexity was achieved by

moving the camera along the optical axis and collecting sequentially three holograms with
different defocus (sample-to-camera) distances.


Used systems differ in their imaging capabilities. The DIHM system’s imaging resolution is
diffraction-limited (to 0.8 µm), with a field of view constrained by the camera sensor dimensions
and the optical magnification (to 0.39 x 0.39 mm), and its temporal resolution is limited by the
camera framerate (90 fps). The lensless DIHM system’s resolution is limited by the camera pixel
size (2.4 µm), its field of view is limited solely by the camera sensor dimensions (13.19 x 8.81 mm),
and its temporal resolution is restricted by the need to scan the camera along the optical axis and

acquire multiple images (a single unoptimized measurement of three scanned heights took

approximately 2 seconds).


_Fig. 1. Scheme of (left) lens-based and (right) lensless DIHM systems._

## Proposed iterative Gabor averaging algorithm


Traditionally, twin image disturbance can be minimized from multiplexed holograms using various

iterative algorithms, such as Gerchberg-Saxton (GS) [44], hybrid input-output [45], or conjugate

gradient [46]. These methods rely on the iterative numerical propagation of the estimated optical
field between different hologram planes, updating the optical field in each plane based on the
collected hologram. This approach converges to the true solution if the acquired holograms
accurately represent the amplitude part of the optical field. However, this assumption does not
hold in the presence of noisy holograms, which also contain information unrelated to the
reconstructed optical field (e.g., camera shot noise).


Figure 2 presents a simple simulation showing the performance of iterative GS algorithm in terms

of twin image minimization for noisy and noise-free DIHM data. In this simulation, the GS
algorithm was provided with two multiplexed holograms (collected with different defocus
distances) of a purely amplitude object and performed for 100 iterations. For shot noise-free data,
the GS converged to true solution, efficiently minimizing the twin image contribution. However,
for shot noise-spoiled data, the reconstruction root mean square (RMS) error increases with the


number of iterations. Closer analysis of the reconstruction results reveals that GS managed to

minimize the twin image disturbance at the cost of shot noise multiplication, which is extremely
alarming effect in LPB imaging. To the best of our knowledge, this property was not shown in the
DIHM before, although it is consistent with observations made for iterative phase retrieval
methods in different QPI systems [37]–[39].


_Fig. 2. Simulation results of GS twin image minimization for shot noise-free and shot noise-spoiled data. There were_
_simulated holograms (collected with different defocus) of a purely amplitude object with amplitude values ranging from_
_0 to 1 [a.u.]. Noisy data holograms were spoiled with a Gaussian noise of 0.05 standard deviation._


When having multiple images of the same object, which differ only by the shot noise (of similar
level in each image), the most straightforward and natural way to minimize the noise is to average

the acquired images [47]. Shot noise can also be minimized in single-frame scenarios [48] using
methods such as spatial filtering [49], iterative regularization [35], frequency filtering [50] or deep
learning [51]. However, for successful denoising, single-frame methods: (1) require some 'a priori'

knowledge about the measured object and/or noise characteristics, (2) may incur in high

computational costs, and (3) may reduce spatial resolution (blurring the image). Single-frame
denoising methods can also be applied in multi-frame scenarios, either by first averaging the
acquired images and then performing single-frame denoising or by starting with single-frame

methods applied to each image and then averaging the results.


In the case of multi-frame shot noise minimization of multiplexed DIHM data, frame averaging
cannot be directly applied to the collected images, as the input DIHM holograms contain different
object information (acquired with different defocus/illumination wavelengths). However, the
averaging can be applied to the reconstructed holograms (numerically backpropagated to the

object plane) – we denote this operation as Gabor averaging (GA) method. Each reconstructed
hologram contains the same in-focus object information and differs by the presence of shot noise
and partially by twin image disturbance (especially higher spatial frequency twin image

information). Therefore, averaging them allows for not only shot noise reduction but also partial

twin image presence reduction, though not to the accuracy of iterative DIHM algorithms.


Depending on the shot noise level, different multi-frame reconstruction approaches may be more
successful. For low shot noise levels, the twin image issue is the main source of noise, favoring
iterative DIHM methods. For strong shot noise, its influence is dominant, favoring the GA
approach. However, in mixed scenarios where both noise types are similarly significant, neither


method will provide accurate denoising results. This is precisely the gap in the state-of-the-art we

address in this contribution.


Here, we present a novel algorithm called iterative Gabor averaging (IGA), which combines the

advantages of iterative and GA approaches to provide a multi-frame LPB DIHM reconstruction

with both noise types minimized. To design an accurate algorithm, the properties of both noise

types should be analyzed. Figure 3(a) presents a numerically simulated amplitude-type object,

and Fig. 3(c) shows its reconstruction spoiled by shot noise, twin image disturbance, and both

noise types simultaneously. As observed, the noise types are visually distinct: shot noise is

uniformly distributed across the entire reconstructed image, while twin image disturbance
manifests as a diffraction pattern overlaying the measured object. The difference between the
noise types can be distinguished in the frequency domain. Figure 3(b) presents a plot of the

horizontal spatial frequencies of the noise error maps (calculated as the simulated object minus
the noise-spoiled reconstruction). Shot noise is uniformly distributed across different spatial
frequencies, while twin image noise is primarily concentrated in low spatial frequencies.


The proposed IGA method leverages the above-mentioned noise properties by combining iterative

GS phase retrieval reconstruction for low-frequency information (where twin image disturbance

is dominant) with GA reconstruction for high-frequency information (where shot noise is

dominant). The IGA processing path is presented in Fig. 3(d). The algorithm takes as input several
(at least two) in-line holograms collected with different defocus distances/illumination
wavelengths, which are then processed by two algorithm paths independently. In the first patch,
each input hologram is low-pass filtered with a Gaussian kernel of user-chosen standard
deviation (σ). The low-pass filtered holograms are then provided to the GS phase retrieval
algorithm, which, thanks to the shot noise minimization via low-pass filtering, retrieve the twin
image-free (but blurred) reconstruction without significant noise amplification. Simultaneously,
in the second path, the GA method is applied to obtain shot noise averaged reconstruction from
the input data. This reconstruction is then high-pass filtered with the same Gaussian kernel (same
σ) as used for low-pass filtering in the first path. Finally, the results from both paths are combined
by summation giving twin image minimized, shot noise averaged reconstruction without

information blur (see Supplementary Document 1 sections 1-4 and the released open-source

codes [40] for the implementation details).


The proposed algorithm is based on the concept of combining high-pass and low-pass image
filtering, which is fundamental in many image processing applications [52]–[54]. Notably, the
proposed method is relatively simple, resulting in low computational costs (insignificantly larger
than the combined time of the GS and GA methods). The simplicity of the method also enhances

its robustness, as it does not involve many steps that could introduce algorithmic errors. The
algorithm's outcome depends on two user-defined parameters: (1) the number of iterations of the
GS algorithm (T), and (2) the Gaussian kernel standard deviation σ. Increasing T enhances twin

image minimization accuracy but also extends reconstruction time. The σ value balances the
influence between the GA and GS algorithm components – the larger the σ, the stronger the shot
noise minimization and the weaker the twin image minimization. The proposed novel open-ended
numerical framework for LPB holographic denoising can be easily modified while maintaining its
core novel idea of hybrid GA and iterative DIHM processing. For example, the GS algorithm can be
replaced with a different iterative phase retrieval method [45], [46], or the Gaussian kernel highpass/low-pass filtering can be substituted with another filtering method [50]. Especially,
algorithm’s performance could be further improved by adjusting the high-pass/low-pass filtration


to the system shot noise characteristics [55], [56] (also resulting in algorithm automatization by

eliminating the need to manually set σ parameter).


_Fig. 3. (a) Simulated purely amplitude object and (c1) object spoiled with shot noise, (c2) twin image noise and (c3) both_
_noise types. (b) Fourier transform (horizontal frequencies) of noise error maps (differences between simulated object_
_and the noise spoiled image) from (c), showing the frequency response of different noises. (d) Proposed IGA algorithm_
_processing path for reconstruction of the object shown in (a) from two in-line holograms collected with different defocus_
_distance and spoiled with shot noise (shown in top-left corner of (d)). In order to make the algorithm scheme clearer_
_only the amplitude part of reconstructed optical fields are shown for GS, GA and IGA methods._


# Results

## Simulations

To numerically evaluate the proposed algorithm, we simulated holograms acquired using the

lensless DIHM system under varying shot noise levels. In the simulated system, three holograms
were acquired at different camera-sample distances (2, 3, and 4 mm). The camera pixel size was
set to 2 µm, and a perfectly coherent light source of 500 nm wavelength was simulated. The

measured object was modeled as a purely phase object (our lab’s logo) with phase values ranging

from -0.4 to 0.6 rad, as shown in Fig. 4(a). Camera shot noise was simulated as Gaussian

distribution noise with standard deviation (std) varying from 0 to 0.3 [a.u.], resulting in a minimal

hologram peak SNR (PSNR) of 10.46 dB. The simulated holograms were reconstructed using the

GS, GA, and IGA (σ = 1, 4) methods. The GS and IGA methods were performed with T=100
iterations to ensure good convergence of the final result. Additionally, classical GHR phase
retrieval was performed using single-frame data (holograms collected at a single camera-sample

distance of 2 mm).


Figure 4(b) shows the plot of phase RMS error in relation to the shot noise std and hologram PSNR.

As observed, for low shot noise levels, the GS and IGA methods achieved similarly good results

with lower RMS error than straightforward GA and GHR. For higher shot noise levels, the GS
performance decreased significantly compared to the other investigated algorithms – we
showcase this disadvantage of GS for the first time, to the best of our knowledge, and link it to
detrimental “convergence” to dominant noise (results presented in Fig. 2). The proposed IGA

method performed similarly well to GS in high SNR cases and similarly well to GA in low SNR

cases, demonstrating that it feasibly merges the advantages of both methods without being
affected by their drawbacks.


Both investigated σ parameters resulted in comparable reconstruction accuracy. A larger σ was

slightly more suitable for higher shot noise, while a smaller σ was slightly better for lower shot

noise. Surprisingly, even a relatively small σ parameter (with σ = 1, where the GS part of the IGA
method was dominant) allowed for significantly better performance than GS in shot noise spoiled
data. This indicates that the σ value is a fine-tuning parameter rather than a critical one that must
be set carefully to enable high accuracy reconstruction. Basing on this conclusion, in further

experiments we empirically set σ equal 2 (between σ = 1 and σ = 4, which worked well for the entire
range of investigated noise levels). Detailed discussion on influence of σ parameter is present in
Supplementary Document 1 section 5.


Figure 4(c) presents the exemplifying reconstructions (zoomed-in letter Q of the simulated object

achieved by the investigated methods for the noise-free and noisy cases, while Fig. 4(d) shows a

cross-section through the central part of the reconstructed letter Q for the noisy data shown in

Fig. 4(c). It can be observed that GHR and GA reconstructions are spoiled by twin image

disturbances, which manifest mainly as a false positive information in the center of the letter Q.

The GS method minimizes the twin image almost perfectly, however, for noisy data, the shot noise

is increased. The IGA outperforms the GA method in terms of twin image minimization, achieving

results nearly as good as GS for shot noise-free cases. However, unlike GS, it also performs well

for shot noise spoiled data, achieving similar shot noise levels to GA.


_Fig. 4. (a) Simulated purely phase object. (b) Reconstruction RMS errors for different algorithms and different input data_
_noise levels. (c) Exemplifying reconstructions (zoomed-in letter Q from the investigated object) for shot noise free and_
_shot noise spoiled data. (d) Cross-section for shot noise spoiled data shown in (c)._

## Experiments


Figure 5 presents the evaluation of a LPB QPI measurement in a lensless DIHM system. In the

performed experiment, the measured object was a custom-made phase test target printed using

the TPP technique (see Supplementary Document 1 section 6 for details). Three datasets (HPB,
LPB1, and LPB2) were collected, each containing three in-line holograms recorded at different


camera-sample distances (3, 4, and 5 mm). The HPB dataset was collected with laser illumination
irradiance (L) of 2.71 µW/cm² (measured at the sample plane with Thorlabs S120C photodiode
power sensor). For the LPB1 and LPB2 datasets, L was reduced to 0.21 and 0.11 µW/cm²,

respectively. The camera exposure time was set to 10 ms for each dataset. This combination of

laser irradiance and camera exposure time resulted in the acquisition of reference “bright”

holograms in the HPB data (utilizing most of the 8 bits camera’s dynamic range) and “dark”
holograms in the LPB data (utilizing only the few first camera gray levels). The brightness of the
measured holograms was quantified as their mean value (M) ± their standard deviation (ΔM). The
M and ΔM values (given in camera gray level (cgl) units), along with exemplary collected holograms
and their histograms, are shown in the first two rows of Fig. 5.


The acquired datasets were then reconstructed using the GS, GA, and IGA algorithms. The

obtained phase results are shown in the bottom three rows of Fig. 5. These results were also

compared quantitatively by calculating the std of the object-free area (S) marked with a yellow

rectangle in Fig. 5. The results achieved by the GA algorithm were again spoiled by twin image
disturbance, visible as a diffraction pattern around the measured object. The GS and IGA methods
reduced most of the twin image noise, resulting in a significantly more uniform background
around the object in the case of HPB data, as quantitatively confirmed by the S measure. The GS
results for LPB data were spoiled by shot noise, whereas the GA and IGA methods seemed to be
much more robust to its negative influence.


Interestingly, all three methods managed to reconstruct the LPB1 dataset with only slightly worse

accuracy (S measurement) than the HPB dataset, despite the fact that the LPB1 dataset was

collected with over 12 times lower illumination power than the HPB dataset. This once again
indicates the ability of DIHM to work effectively with LPB data [33].


_Fig. 5. Top two rows – input in-line holograms and their histograms. Bottom three rows – GS, proposed IGA and GA_
_reconstructions. Left, central and right column correspond to HPB, LPB1 and LPB2 datasets. L – laser irradiance_
_measured in camera plane, M – hologram mean value, ΔM – hologram standard deviation, S – standard deviation of_
_object-free area marked with yellow rectangle given in [rad] units._


One of the potential applications where LPB imaging conditions are critical is high-speed imaging

of dynamic biospecimens. In such cases, the low illumination radiation dose required to avoid

stimulating or damaging the sample cannot be compensated by increasing the camera exposure

time, as this would reduce both the measurement's temporal (as a direct consequence of the

frame rate enlargement) and lateral (because higher exposure times will allow sample’s
movement thus averaging final acquired image and presenting blurred reconstructions)

resolutions.


Typically, multi-frame DIHM systems are configured to collect the holograms needed for a singleinstance reconstruction sequentially (as in lensless DIHM in Fig. 1), which limits the system's
temporal resolution. However, in some configurations, the required input holograms can be
collected simultaneously (e.g., using wavelength multiplexing, as in DIHM in Fig. 1), allowing for
imaging at the camera's frame rate at the expenses of defining a higher effective pixel size.


Figure 6 presents the results of high-speed imaging of human spermatozoa (see Supplementary

Document 1 section 7 for sample preparation and measurement details). In this experiment, we

employed a wavelength multiplexing lens-based DIHM system (Fig. 1), collecting two sets of time
series data (HPB: M ± ΔM = 74.05 ± 22.57 [cgl] and LPB: M ± ΔM = 4.08 ± 1.81 [cgl]), acquired with
different camera exposure times (HPB – 4 ms and LPB – 0.3 ms) but with the same illumination
laser power. Each dataset comprised 300 RGB images collected at 90 fps. Each of the three image
channels was treated as a single hologram collected with a different illumination wavelength.
These three holograms were then processed using the GS, GA, and IGA methods to retrieve the

phase image in each frame (since the object phase values are proportional to the illumination
wavelengths, the employed algorithms were modified to account for this factor – see their
implementation details in Supplementary Document 1 sections 1-4). The results in Fig. 6 are
shown for the first of the collected frames. The time-lapse reconstructions of all frames for both
datasets and each investigated algorithm are shown in Supplementary Videos 1-6.


The obtained reconstruction results confirm the ability of the IGA method to minimize twin image
contribution with a quality similar to the GS method while maintaining the GA method's ability to

average shot noise from multiple acquired images. It is noteworthy that the IGA method minimizes

shot noise by averaging multiple frames (which are necessary to collect in multi-frame DIHM
anyway), thus avoiding any loss of spatial resolution. This property is confirmed by the
experiment, where the spermatozoid tails (approximately 0.4-0.5 µm width [57] – below the
objective's diffraction-limited resolution of 0.8 µm) are visible with the same quality and
sharpness in the IGA reconstruction as in the GS method. Moreover, in the GS LPB reconstruction,
the sperm tail appears with worse contrast due to shot noise amplification. The IGA method
averages the shot noise without blurring the tail, demonstrating its effectiveness in high-speed,
low-photon imaging scenarios.


_Fig. 6. Phase images of a dynamic live human sperm sample reconstructed with investigated algorithms. Results are_
_shown for first frames of HPB and LPB datasets. Full time-lapse reconstructions are shown in Supplementary Videos 1-_
_6._


The proposed IGA algorithm is not only limited to LPB imaging. It can be in general applied to any

multi-frame DIHM system with low SNR data. This scenario may arise when imaging samples with

extremely low optical thickness. Such objects scatter light minimally, resulting in holograms with

low signal values (and therefore low SNR) even in HPB illumination regimes.


Figure 7 presents the QPI results of the lensless DIHM (Fig. 1(b)) of an optically thin phase
resolution test target (custom-made - Lyncée Tec, Boroflat 33 glass). The test's physical thickness,
given by the manufacturer is 16 ± 3 nm, corresponding to a phase change of 8.47 ± 1.59 [10 [-2] rad]

for the employed wavelength (561 nm). In the performed system, we collected three in-line
holograms with different camera-sample distances (4.5, 6.5, 8.5 mm). The holograms were
acquired with camera exposure times adjusted to the illumination intensity, resulting in a M value

of 50.95 cgl – similar to HPB data in previous experiments. However, due to the weak scattering of

light by the optically thin sample, the ΔM value was only 4.22 cgl, which is more comparable to

LPB than HPB data from previous experiments.


The obtained results corroborate the usefulness of the proposed algorithm for DIHM
reconstruction of low SNR data. The GA method suffers from twin image disturbances, visible
mainly as a "halo" around larger test elements and as a diffraction pattern around optically thicker
dust particles contaminating the sample. The GS algorithm successfully minimizes the twin image
contribution, however, it amplifies the shot noise, which reduces the spatial resolution (compare
zoomed-in elements from group Q in Fig. 7). The IGA method minimizes both noise types, as
confirmed both qualitatively and quantitatively by calculating the S measurement from the
object-free area marked with a yellow rectangle in Fig. 7. The height of the phase test elements

estimated by the proposed method closely matches the reference height provided by the

manufacturer (see the cross-section in Fig. 7). This demonstrates the IGA algorithm's


effectiveness in accurately reconstructing low SNR holographic data, maintaining spatial
resolution while minimizing both shot noise and twin image disturbances.


_Fig. 7. Top – phase reconstruction of optically thin resolution phase test target. S values are given in [10_ _[-2]_ _rad] units._
_Bottom – cross-section of the vertical elements from group M compared to the reference height measurement from_
_white light interferometer._

# Conclusion and Discussion


Low photon budget (LPB) imaging is crucial in various applications, particularly in

photostimulation-free living cell imaging, high-speed imaging of dynamic biospecimens and in

scenarios where maintaining the natural environment of live cell cultures is essential. The primary

challenge in LPB imaging is to obtain high-quality images despite the reduced illumination, which

leads to low SNR data.


As shown by the previous works [33], DIHM technique shows promising prospects in QPI under

LPB conditions. However, the conventional DIHM reconstruction algorithms struggle in


simultaneous minimizing of camera shot noise (present due to LPB) and twin image effect
(inherent in DIHM). In this work, we addressed these challenges by proposing a novel IGA

algorithm tailored for multi-frame DIHM under LPB conditions. The IGA algorithm combines the
strengths of iterative phase retrieval methods and frame averaging to effectively minimize both
twin image contribution and shot noise, what was validated numerically and experimentally.
Additionally, the IGA algorithm proved effectiveness in reconstructing other kinds of low SNR
DIHM data – HPB images of objects with extremely low optical thickness.


In summary, the proposed IGA algorithm offers a novel powerful tool for DIHM systems operating
under LPB conditions, providing accurate phase reconstructions with minimized noise. This

advancement opens new possibilities for high-speed imaging of dynamic biological samples and

imaging of samples with extremely low optical thickness. Future work could explore the further
optimization and automatization of parameters for specific imaging scenarios and the application
of IGA algorithm in other computational imaging systems. In particular, the IGA based algorithms

should be possible to implement in other QPI systems, where the iterative phase retrieval

algorithms from multiplexed data are employed (e.g., ptychography [58] or Fourier ptychographic

microscopy [59]).

# Funding


Funded by the European Union (ERC, NaNoLens, Project 101117392). Views and opinions
expressed are however those of the author(s) only and do not necessarily reflect those of the
European Union or the European Research Council Executive Agency (ERCEA). Neither the

European Union nor the granting authority can be held responsible for them.


Research was funded by the Warsaw University of Technology within the Excellence Initiative:

Research University (IDUB) programme (YOUNG PW 504/04496/1143/45.010008 and

504/04496/1143/45.010009).


M.R. is supported by the Foundation for Polish Science (FNP start programme).


This research has been funded by the Grant PID2020-120056 GB-C21 funded by

MCIN/AEI/10.13039/501100011033. J. A. Picazo-Bueno is supported by the Spanish grant

“Margarita Salas” (Ref. MS21-100), proposed by the Ministry of Universities of the Government of

Spain (UP2021-044) funded by the European Union, NextGenerationEU.

# Data Availability Statement


In-line holograms employed in Figs. 5-7 are available at Ref. [60]. Employed IGA, GS and GA codes

are available at Ref. [40]. Any other data may be obtained from the authors upon reasonable

request.

# References


[1] Y. Park, C. Depeursinge, and G. Popescu, “Quantitative phase imaging in biomedicine,”
_Nat. Photonics_, vol. 12, no. 10, pp. 578–589, Oct. 2018, doi: 10.1038/s41566-018-0253-x.


[2] T. L. Nguyen, S. Pradeep, R. L. Judson-Torres, J. Reed, M. A. Teitell, and T. A. Zangle,
“Quantitative Phase Imaging: Recent Advances and Expanding Potential in Biomedicine,”


_ACS Nano_, vol. 16, no. 8, pp. 11516–11544, Aug. 2022, doi: 10.1021/acsnano.1c11507.


[3] T. Cacace, V. Bianco, and P. Ferraro, “Quantitative phase imaging trends in biomedical
applications,” _Opt. Lasers Eng._, vol. 135, no. June, p. 106188, Dec. 2020, doi:
10.1016/j.optlaseng.2020.106188.


[4] J. Garcia-Sucerquia, W. Xu, S. K. Jericho, P. Klages, M. H. Jericho, and H. J. Kreuzer,
“Digital in-line holographic microscopy,” _Appl. Opt._, vol. 45, no. 5, p. 836, Feb. 2006, doi:

10.1364/AO.45.000836.


[5] V. Micó, K. Trindade, and J. Á. Picazo-Bueno, “Phase imaging microscopy under the
Gabor regime in a minimally modified regular bright-field microscope,” _Opt. Express_, vol.
29, no. 26, p. 42738, Dec. 2021, doi: 10.1364/OE.444884.


[6] V. Micó, M. Rogalski, J. Á. Picazo-Bueno, and M. Trusiak, “Single-shot wavelengthmultiplexed phase microscopy under Gabor regime in a regular microscope
embodiment,” _Sci. Rep._, vol. 13, no. 1, p. 4257, Mar. 2023, doi: 10.1038/s41598-023
31300-9.


[7] Y. Wu and A. Ozcan, “Lensless digital holographic microscopy and its applications in
biomedicine and environmental monitoring,” _Methods_, vol. 136, pp. 4–16, Mar. 2018, doi:
10.1016/j.ymeth.2017.08.013.


[8] C. J. Potter, Z. Xiong, and E. McLeod, “Clinical and Biomedical Applications of Lensless
Holographic Microscopy,” _Laser Photon. Rev._, vol. 2400197, pp. 1–19, May 2024, doi:
10.1002/lpor.202400197.


[9] J. Park, D. J. Brady, G. Zheng, L. Tian, and L. Gao, “Review of bio-optical imaging systems
with a high space-bandwidth product,” _Adv. Photonics_, vol. 3, no. 04, pp. 1–18, Jun. 2021,

doi: 10.1117/1.AP.3.4.044001.


[10] E. McLeod and A. Ozcan, “Unconventional methods of imaging: computational
microscopy and compact implementations,” _Reports Prog. Phys._, vol. 79, no. 7, p.
076001, Jul. 2016, doi: 10.1088/0034-4885/79/7/076001.


[11] W. Zhang _et al._, “Twin-Image-Free Holography: A Compressive Sensing Approach,” _Phys._
_Rev. Lett._, vol. 121, no. 9, p. 093902, Aug. 2018, doi: 10.1103/PhysRevLett.121.093902.


[12] Y. Gao and L. Cao, “Iterative projection meets sparsity regularization: towards practical
single-shot quantitative phase imaging with in-line holography,” _Light Adv. Manuf._, vol. 4,
no. 1, p. 1, 2023, doi: 10.37188/lam.2023.006.


[13] Y. Rivenson, Y. Zhang, H. Günaydın, D. Teng, and A. Ozcan, “Phase recovery and
holographic image reconstruction using deep learning in neural networks,” _Light Sci._
_Appl._, vol. 7, no. 2, pp. 17141–17141, Feb. 2018, doi: 10.1038/lsa.2017.141.


[14] M. Rogalski, P. Arcab, L. Stanaszek, V. Micó, C. Zuo, and M. Trusiak, “Physics-driven
universal twin-image removal network for digital in-line holographic microscopy,” _Opt._
_Express_, vol. 32, no. 1, p. 742, Jan. 2024, doi: 10.1364/OE.505440.


[15] A. Greenbaum and A. Ozcan, “Maskless imaging of dense samples using pixel superresolution based multi-height lensfree on-chip microscopy,” _Opt. Express_, vol. 20, no. 3,
p. 3129, Jan. 2012, doi: 10.1364/OE.20.003129.


[16] A. Greenbaum _et al._, “Wide-field computational imaging of pathology slides using lensfree on-chip microscopy,” _Sci. Transl. Med._, vol. 6, no. 267, p. AW4J.6, Dec. 2014, doi:

10.1126/scitranslmed.3009850.


[17] C. Zuo _et al._, “Lensless phase microscopy and diffraction tomography with multi-angle
and multi-wavelength illuminations using a LED matrix,” _Opt. Express_, vol. 23, no. 11, p.
14314, Jun. 2015, doi: 10.1364/OE.23.014314.


[18] M. Sanz, J. Á. Picazo-Bueno, L. Granero, J. García, and V. Micó, “Compact, cost-effective
and field-portable microscope prototype based on MISHELF microscopy,” _Sci. Rep._, vol.
7, no. 1, p. 43291, Feb. 2017, doi: 10.1038/srep43291.


[19] Y. Gao and L. Cao, “Projected refractive index framework for multi-wavelength phase
retrieval,” _Opt. Lett._, vol. 47, no. 22, p. 5965, Nov. 2022, doi: 10.1364/OL.476707.


[20] W.-P. Hu, J.-J. Wang, C.-L. Yu, C.-C. E. Lan, G.-S. Chen, and H.-S. Yu, “Helium–Neon
Laser Irradiation Stimulates Cell Proliferation through Photostimulatory Effects in
Mitochondria,” _J. Invest. Dermatol._, vol. 127, no. 8, pp. 2048–2057, Aug. 2007, doi:
10.1038/sj.jid.5700826.


[21] J. Icha, M. Weber, J. C. Waters, and C. Norden, “Phototoxicity in live fluorescence
microscopy, and how to avoid it,” _BioEssays_, vol. 39, no. 8, pp. 1–15, Aug. 2017, doi:

10.1002/bies.201700003.


[22] P. P. Laissue, R. A. Alghamdi, P. Tomancak, E. G. Reynaud, and H. Shroff, “Assessing
phototoxicity in live fluorescence imaging,” _Nat. Methods_, vol. 14, no. 7, pp. 657–661, Jul.
2017, doi: 10.1038/nmeth.4344.


[23] A. Hopt and E. Neher, “Highly Nonlinear Photodamage in Two-Photon Fluorescence
Microscopy,” _Biophys. J._, vol. 80, no. 4, pp. 2029–2036, Apr. 2001, doi: 10.1016/S00063495(01)76173-5.


[24] S. Wäldchen, J. Lehmann, T. Klein, S. van de Linde, and M. Sauer, “Light-induced cell
damage in live-cell super-resolution microscopy,” _Sci. Rep._, vol. 5, no. 1, p. 15348, Oct.
2015, doi: 10.1038/srep15348.


[25] J. Zhang _et al._, “Pixel-wise programmability enables dynamic high-SNR cameras for highspeed microscopy,” _Nat. Commun._, vol. 15, no. 1, p. 4480, May 2024, doi:

10.1038/s41467-024-48765-5.


[26] A. Anand, A. Faridian, V. Chhaniwal, G. Pedrini, W. Osten, and B. Javidi, “High-resolution
quantitative phase microscopic imaging in deep UV with phase retrieval,” _Opt. Lett._, vol.
36, no. 22, p. 4362, Nov. 2011, doi: 10.1364/OL.36.004362.


[27] F. Ströhl, D. L. Wolfson, I. S. Opstad, D. H. Hansen, H. Mao, and B. S. Ahluwalia, “Labelfree superior contrast with c-band ultra-violet extinction microscopy,” _Light Sci. Appl._,
vol. 12, no. 1, p. 56, Mar. 2023, doi: 10.1038/s41377-023-01105-6.


[28] A. Goy, K. Arthur, S. Li, and G. Barbastathis, “Low Photon Count Phase Retrieval Using
Deep Learning,” _Phys. Rev. Lett._, vol. 121, no. 24, p. 243902, Dec. 2018, doi:
10.1103/PhysRevLett.121.243902.


[29] M. Deng, A. Goy, S. Li, K. Arthur, and G. Barbastathis, “Probing shallower: perceptual loss
trained Phase Extraction Neural Network (PLT-PhENN) for artifact-free reconstruction at
low photon budget,” _Opt. Express_, vol. 28, no. 2, p. 2511, Jan. 2020, doi:

10.1364/OE.381301.


[30] M. Deng, S. Li, A. Goy, I. Kang, and G. Barbastathis, “Learning to synthesize: robust phase
retrieval at low photon counts,” _Light Sci. Appl._, vol. 9, no. 1, p. 36, Mar. 2020, doi:

10.1038/s41377-020-0267-2.


[31] Z. Zhang _et al._, “Holo-UNet: hologram-to-hologram neural network restoration for high
fidelity low light quantitative phase imaging of live cells,” _Biomed. Opt. Express_, vol. 11,
no. 10, p. 5478, Oct. 2020, doi: 10.1364/BOE.395302.


[32] K. Inoue, A. Anand, and M. Cho, “Angular spectrum matching for digital holographic
microscopy under extremely low light conditions,” _Opt. Lett._, vol. 46, no. 6, p. 1470, Mar.
2021, doi: 10.1364/OL.416002.


[33] B. Mirecki _et al._, “Low-intensity illumination for lensless digital holographic microscopy
with minimized sample interaction,” _Biomed. Opt. Express_, vol. 13, no. 11, p. 5667, Nov.
2022, doi: 10.1364/BOE.464367.


[34] Y. Zhang, S. H. Chan, and E. Y. Lam, “Photon-starved snapshot holography,” _APL_
_Photonics_, vol. 8, no. 5, May 2023, doi: 10.1063/5.0145833.


[35] L. I. Rudin, S. Osher, and E. Fatemi, “Nonlinear total variation based noise removal
algorithms,” _Phys. D Nonlinear Phenom._, vol. 60, no. 1–4, pp. 259–268, Nov. 1992, doi:
10.1016/0167-2789(92)90242-F.


[36] Y. Gao and L. Cao, “A Complex Constrained Total Variation Image Denoising Algorithm
with Application to Phase Retrieval,” Sep. 2021, [Online]. Available:
http://arxiv.org/abs/2109.05496


[37] L. Waller, M. Tsang, S. Ponda, S. Y. Yang, and G. Barbastathis, “Phase and amplitude
imaging from noisy images by Kalman filtering,” _Opt. Express_, vol. 19, no. 3, p. 2805, Jan.
2011, doi: 10.1364/OE.19.002805.


[38] L. Bian, J. Suo, G. Zheng, K. Guo, F. Chen, and Q. Dai, “Fourier ptychographic
reconstruction using Wirtinger flow optimization,” _Opt. Express_, vol. 23, no. 4, p. 4856,
Feb. 2015, doi: 10.1364/OE.23.004856.


[39] Y. Zhou _et al._, “Wirtinger gradient descent optimization for reducing Gaussian noise in
lensless microscopy,” _Opt. Lasers Eng._, vol. 134, no. March, p. 106131, Nov. 2020, doi:
10.1016/j.optlaseng.2020.106131.


[40] M. Rogalski, “MRogalski96/IGA: IGA release 1.0.” Zenodo, 2024. doi:

10.5281/zenodo.13771666.


[41] K. Matsushima and T. Shimobaba, “Band-limited angular spectrum method for numerical
simulation of free-space propagation in far and near fields,” _Opt. Express_, vol. 17, no. 22,
p. 19662, Oct. 2009, doi: 10.1364/OE.17.019662.


[42] T. Latychevskaia and H.-W. Fink, “Practical algorithms for simulation and reconstruction
of digital in-line holograms,” _Appl. Opt._, vol. 54, no. 9, p. 2424, Mar. 2015, doi:

10.1364/AO.54.002424.


[43] D. Gabor, “A New Microscopic Principle,” _Nature_, vol. 161, no. 4098, pp. 777–778, May
1948, doi: 10.1038/161777a0.


[44] R. W. Gerchberg, “A practical algorithm for the determination of phase from image and
diffraction plane pictures,” _Optik (Stuttg)._, vol. 35, pp. 237–246, 1972.


[45] J. R. Fienup, “Phase retrieval algorithms: a comparison,” _Appl. Opt._, vol. 21, no. 15, p.
2758, Aug. 1982, doi: 10.1364/AO.21.002758.


[46] J. Winnik, D. Suski, P. Arcab, M. Rogalski, and M. Trusiak, “Phase retrieval via conjugate
gradient minimization in double-plane lensless holographic microscopy,” _Opt. Express_,
vol. 32, no. 16, p. 28666, Jul. 2024, doi: 10.1364/OE.525986.


[47] R. C. Gonzalez, _Digital image processing_ . Pearson education india, 2009.


[48] L. Fan, F. Zhang, H. Fan, and C. Zhang, “Brief review of image denoising techniques,” _Vis._
_Comput. Ind. Biomed. Art_, vol. 2, no. 1, p. 7, Dec. 2019, doi: 10.1186/s42492-019-0016-7.


[49] C. Tomasi and R. Manduchi, “Bilateral filtering for gray and color images,” in _Sixth_
_International Conference on Computer Vision (IEEE Cat. No.98CH36271)_, Narosa
Publishing House, 1998, pp. 839–846. doi: 10.1109/ICCV.1998.710815.


[50] P. Jain and V. Tyagi, “Spatial and Frequency Domain Filters for Restoration of Noisy
Images,” _IETE J. Educ._, vol. 54, no. 2, pp. 108–116, Jul. 2013, doi:

10.1080/09747338.2013.10876113.


[51] C. Tian, L. Fei, W. Zheng, Y. Xu, W. Zuo, and C.-W. Lin, “Deep learning on image
denoising: An overview,” _Neural Networks_, vol. 131, pp. 251–275, Nov. 2020, doi:
10.1016/j.neunet.2020.07.025.


[52] D. Lim, K. K. Chu, and J. Mertz, “Wide-field fluorescence sectioning with hybrid speckle
and uniform-illumination microscopy,” _Opt. Lett._, vol. 33, no. 16, p. 1819, Aug. 2008, doi:

10.1364/OL.33.001819.


[53] I. W. Selesnick, H. L. Graber, D. S. Pfeil, and R. L. Barbour, “Simultaneous Low-Pass
Filtering and Total Variation Denoising,” _IEEE Trans. Signal Process._, vol. 62, no. 5, pp.
1109–1124, Mar. 2014, doi: 10.1109/TSP.2014.2298836.


[54] Y. Zhu, A. Shanker, L. Tian, L. Waller, and G. Barbastathis, “Low-noise phase imaging by
hybrid uniform and structured illumination transport of intensity equation,” _Opt. Express_,
vol. 22, no. 22, p. 26696, Nov. 2014, doi: 10.1364/OE.22.026696.


[55] F. Luisier, T. Blu, and M. Unser, “Image Denoising in Mixed Poisson–Gaussian Noise,”
_IEEE Trans. Image Process._, vol. 20, no. 3, pp. 696–708, Mar. 2011, doi:

10.1109/TIP.2010.2073477.


[56] Z. Yue, H. Yong, Q. Zhao, D. Meng, and L. Zhang, “Variational denoising network: Toward
blind noise modeling and removal,” _Adv. Neural Inf. Process. Syst._, vol. 32, 2019.


[57] S. K. Patel, “Human Sperm Morphology,” in _Atlas of Assisted Reproductive Technologies_,
S. Ghumman, Ed., Singapore: Springer Nature Singapore, 2023, pp. 179–188. doi:
10.1007/978-981-99-0020-6_10.


[58] J. Rodenburg and A. Maiden, “Ptychography,” _Springer Handb. Microsc._, pp. 819–904,
2019, doi: 10.1007/978-3-030-00069-1_17.


[59] G. Zheng, R. Horstmeyer, and C. Yang, “Wide-field, high-resolution Fourier ptychographic
microscopy,” _Nat. Photonics_, vol. 7, no. 9, pp. 739–745, Sep. 2013, doi:
10.1038/nphoton.2013.187.


[60] M. Rogalski _et al._, “Hybrid iterating-averaging low photon budget Gabor holographic
microscopy - dataset.” Zenodo, 2024. doi: 10.5281/zenodo.13771363.


