JOURNAL OF L [A] TEX CLASS FILES, VOL. 14, NO. 8, AUGUST 2021 1

## A Survey: RTE Solutions for Underwater Optical Communications


YunLong Li, Xiang Yi, _Member, IEEE,_ ZhuoQi Chen, Peng Yue*, _Member, IEEE,_
State Key Laboratory of Integrated Services Networks, Xidian University, Xi’an, Shaanxi, 710071 China
_∗_ Email: pengy@xidian.edu.cn



_**Abstract**_ **—The Radiative Transfer Equation (RTE) is essential**
**for solving the spatial distribution of light energy. It plays a**
**crucial role in the link budget analysis of Underwater Wireless**
**Optical Communication (UWOC). However, due to its com-**
**plex integro-differential form, obtaining an exact solution is**
**extremely challenging. This paper provides a systematic overview**
**and comparison of key RTE solution strategies in case of**
**UWOC scenario—including the Monte Carlo Method (MCM),**
**Beer–Lambert Method (BLM), Beam Spread Function (BSF),**
**Finite Element Method (FEM), and others—and analyzes how**
**each approach balances accuracy, computational efficiency, and**
**ease of implementation. Results show that MCM, though compu-**
**tationally intensive, to best match the three-dimensional spatial**
**configuration of practical UWOC systems. BLM, while simplest,**
**loses accuracy in turbid conditions. BSF partially corrects for**
**scattering but yields only modest gains over BLM, and FEM**
**struggles at longer ranges due to discretization. These findings**
**help guide method selection for reliable estimation UWOC’s**
**system power budget.**


_**Index Terms**_ **—UWOC, Radiative Transfer Equation (RTE)**
**solutions, Monte Carlo Method (MCM), Beer–Lambert Method**
**(BLM), Beam Spread Function (BSF), Finite Element Method**
**(FEM).**


I. I NTRODUCTION

NDERWATER Wireless Optical Communication
# U (UWOC) is a highly efficient data transmission

technology with widespread applications in underwater
environments, including ocean exploration, environmental
monitoring, and intelligent underwater robotics [1]–[4].
Compared to traditional underwater acoustic communication,
UWOC offers significantly higher bandwidth and lower
latency. However, UWOC also faces unique challenges: the
propagation of light in underwater environments is influenced
by scattering, absorption, and multipath effects. These factors
result in signal attenuation and distortion, limiting the
communication distance and reliability of UWOC systems.
Consequently, an accurate model for light propagation is
critical for the design and analysis of UWOC. The Radiative
Transfer Equation (RTE) is widely regarded as a fundamental
mathematical tool for describing the spatial distribution of
light energy in a random medium based on the principle of
energy conservation [5], [6].
RTE is crucial in estimating the spatial irradiance distribution in random scattering media. Unfortunately, due to
its complex mathematical form, exact analytic solution are
hard to obtain [7], [8]. For many of these problems, the
researcher must resort to numerical solutions [9]–[11]. One
of the most used solutions is MC photon tracing method
(MCM). It tries to mimic the single photon’s absorption and
scattering events, and obtaining the statistical irradiance with



tracing a large number of photons [12], [13]. It avoid to
solve RTE directly, and therefore bypassing the mathematical difficulty. Hanson and Radic [14] compared the Monte
Carlo simulation results with laboratory experimental results,
demonstrating good agreement between the two. Leathers et
al. [15] provided a practical guide for generating Monte Carlo
computer simulations for typical applications. Generally, many
researchers have also utilized the MCM to evaluate the path
loss and channel impulse response (CIR) of underwater optical channels. [16], [17]. However, the MCM entails lengthy
simulation times for long-distance scenarios and is susceptible
to statistical errors.

Except for the widely used MCM, there still existed some
numerical solutions. All of them tries to simplify the RTE with
appropriate assumptions. As a numerical solution method for
the 3D RTE, the Discrete Ordinates Method (DOM) discretizes
the continuous directional and spatial domains, replacing the
original integrals with a finite set of discrete directions and
points. Studies related to DOM can be found in [18] and

[19], While DOM has certain advantages in handling multiangle scattering, its uniform directional sampling often leads to
over-sampling or under-sampling in scenarios where the scattering phase function is spatially uneven. Moreover, when the
scattering phase function exhibits sharp peaks or the inherent
optical properties (IOPs) vary significantly with depth, DOM
can still face computational challenges. Building on this, the
Finite Element Method (FEM) discretizes the angular space
and reduces the 3D RTE to 2D RTE for efficient solving.
Gao et al. [20] first suggested FEM as more suitable for
strong forward scattering and employed uniform discretization
in angular space. Later, Li et al. [8] proposed a non-uniform
angular discretization method tailored to the actual distribution of the scattering phase function, significantly reducing
computational costs. Illi et al. [21] further proposed a sevenpoint integration rule to optimize angular discretization and
introduced an improved finite difference scheme, achieving
simulation results for long-distance propagation.
On the other hand, inspired by advancements in image
transmission, researchers have convolved the derived Point
Spread Function (PSF) [22] with the light source to obtain
the Beam Spread Function (BSF) [23], which simplifying the
radiative transfer process to an analysis of beam property
variations. Meanwhile, Xu [24] further reduced the 3D RTE
to two dimensions using the azimuthal single-scattering approximation and derived an analytical BSF solution. Yang et
al. [25] applied this BSF model to analyze outage probability
and average bit error rate (ABER) in ACO-OFDM systems.
Notably, both FEM and BSF are two-dimensional solution
methods, inherently restricting the field of view (FOV) of


JOURNAL OF L [A] TEX CLASS FILES, VOL. 14, NO. 8, AUGUST 2021 2



receiver to 180 _[◦]_ . This represents a fundamental limitation of
such approaches.
At the 1D approximation level, the Invariant Embedding
Method (IEM) is based on the principle of energy conservation
and describes the spatial distribution of light energy in random
media. However, there has been no direct application of the
IEM to analyze the performance of UWOC channels. The
Beer–Lambert Method (BLM), as the simplest 1D approximation, considers only single-pass attenuation in uniform
media and does not account for multiple scattering or angular
distribution effects. It is typically regarded as the theoretical
bound when validating results of other complex methods [26].
Although each method has its unique strengths, their performance and suitability vary significantly depending on the
application context. This paper aims to conduct a systematic
comparison of all methods, providing a detailed discussion
of the advantages and limitations of each, comparing the
performance of the MCM, BLM, BSF, and FEM based
on simulation results, this study aims to provide valuable
insights for researchers in the field of underwater optical
communication. The ultimate goal is to guide the selection
of the most appropriate computational method for specific
application scenarios and to highlight potential directions for
future technological advancements.


II. O VERVIEW OF M ODELING M ETHODS


The scalar irradiance is determined by the radiance
_L_ ( _r, θ, ϕ_ ); _L_ is a function of five independent variables and is
the solution of the 3D RTE [6]:


_dL_ ( _r, θ,_ _ϕ_ ) = _−_ ( _a_ + _b_ ) _L_ ( _r, θ, ϕ_ )

_dr_



These include approximations based on azimuthal single
scattering, discretization of angular directions, and spatial
domain discretization, which reduce the 3D RTE to 2D RTE.
Building on this simplification, methods such as the BSF and
FEM have been developed. These approaches provide either
analytical or numerical solutions to efficiently solve the 2D
RTE:




_[y,][ θ]_ [)]
cos( _θ_ ) _[∂L]_ [(] _[x][,]_




_[,]_

= _−_ ( _a_ + _b_ ) _L_ ( _x, y, θ_ )
_∂y_




_[x][,]_ _[y,][ θ]_ [)] + sin( _θ_ ) _[∂L]_ [(] _[x][,]_ _[y,][ θ]_ [)]

_∂x_ _∂y_



2 _π_
+ _b_ _P_ ( _θ_ _[′]_ _→_ _θ_ ) _L_ ( _x, y, θ_ _[′]_ ) _dθ_ _[′]_ + _S_ ( _x, y, θ_ ) _._
� 0



(2)


Furthermore, Mobley et al. [26] assumed that the light field
is uniformly distributed within the horizontal plane and varies
only with depth _z_, resulting in the RTE for a 1D scenario:



_µ_ _[dL]_ [(] _[z]_ [;][ ˆ] _[ξ]_ [)]



_L_ ( _z_ ; _ξ_ [ˆ] _[′]_ ) _β_ ( _z_ ; _ξ_ [ˆ] _[′]_ _→_ _ξ_ [ˆ] ) _d_ Ω( _ξ_ [ˆ] _[′]_ )
H




[(] _[z]_ [;] _[ξ]_ [)]

= _−c_ ( _z_ ) _L_ ( _z_ ; _ξ_ [ˆ] )+
_dz_ �



2 _π_

+
� 0



_π_

_L_ ( _r, θ_ _[′]_ _, ϕ_ _[′]_ ) _β_ ( _r, θ_ _[′]_ _, ϕ_ _[′]_ _→_ _θ, ϕ_ ) sin _θ_ _[′]_ _dθ_ _[′]_ _dϕ_ _[′]_

� 0



+ _S_ ( _r, θ, ϕ_ ) _,_ (W m _[−]_ [3] sr _[−]_ [1] ) (1)


Here, _L_ ( _r, θ, ϕ_ ) represents the radiance, which is a function
of spatial coordinates ( _r_ ) and directional angles ( _θ, ϕ_ ). The
_a_ is absorption coefficient and _b_ is scattering coefficient.
The phase function _β_ ( _r, θ_ _[′]_ _, ϕ_ _[′]_ _→_ _θ, ϕ_ ) characterizes the
probability of light scattering from direction ( _θ_ _[′]_ _, ϕ_ _[′]_ ) to ( _θ, ϕ_ ).
The source term _S_ ( _r, θ, ϕ_ ) accounts for external or internal
radiation sources, while the geometric factor sin _θ_ _[′]_ accounts
for angular projection effects. The radiance is measured in
units of W m _[−]_ [3] sr _[−]_ [1], representing power per unit volume per
unit solid angle.
The solution of the 3D RTE is highly complex, particularly
in non-uniform media. To address this challenge, the MCM
offers an effective approach for solving the 3D RTE. MCM
operates by simulating the propagation paths of a large number
of photons and statistically estimating their contributions to the
radiative intensity, thereby approximating the photon distribution. Meanwhile, is a numerical approach that approximates
the radiation distribution by discretizing the angular domain,
dividing the spatial domain into grids, and solving the 3D RTE
for each discrete direction individually.



+ _S_ ( _z_ ; _ξ_ [ˆ] ) _,_ (3)


using the IEM to solve this equation, the Hydrolight model
has demonstrated the accuracy of this approach. If there is no
multiple-scattering, the RTE reduces to just:

_dL_ ( _r, θ,_ _ϕ_ ) = _−c_ ( _r_ ) _L_ ( _r, θ, ϕ_ ) _._ (4)

_dr_


In source-free water, the solution is a simple exponential decay
of the initial radiance with distance _L_ ( _r_ ) = _L_ (0) _e_ _[−][cr]_, this
result is known as Beer-lambert’s Law.

In Table I, we compare the advantages and limitations of
these methods, and below, we provide a brief description of
the methods to be compared in this paper.

1) The MCM employs stochastic sampling to simulate
photon interactions. By tracing the distribution of photons, it approximates solutions to the RTE, making it
particularly effective for analyzing intricate scattering
conditions and stratified water layers. Commonly applied to evaluate optical signal attenuation and angular
spreading in underwater communication channels, the
MC approach can yield accurate statistical characterizations—such as path loss as a function of distance—when
conducted over a large number of trials. However, in
medium- to long-distance scenarios, the MCM may
exhibit slow convergence, with improving accuracy often
requiring substantial computational resources and execution time. Moreover, limited computational resources
can easily lead to statistical errors.
2) The BLM is a fundamental approach that models
light attenuation along a LOS path in a homogeneous
medium, accounting for absorption and scattering effects. It provides a straightforward analytical framework
for estimating the attenuation of light intensity without
considering multiple scattering or angular distribution
changes. As one of the simplest techniques, the BeerLambert method offers a theoretical bound, making it a
valuable tool for verifying the reasonableness of results


JOURNAL OF L [A] TEX CLASS FILES, VOL. 14, NO. 8, AUGUST 2021 3


TABLE I: Advantages and Limitations of Various Methods for Solving the RTE










|Dimension|Method|Advantages|Limitations|
|---|---|---|---|
|3D|MCM|_•_ completely general; can solve time-dependent and<br>3-D problems with arbitrary geometry<br>_•_ Provides clear statistical characteristics, making<br>error estimation and uncertainty analysis straight-<br>forward<br>_•_ Widely applicable, capable of solving problems<br>ranging from simple to highly complex scenarios|_•_ Computationally expensive, especially for large op-<br>tical depths or intricate environmental conditions<br>_•_ Slow convergence, requiring a large number of<br>photon traces to achieve stable solutions<br>_•_ Results depend on initial parameters and model as-<br>sumptions, which can signifcantly affect outcomes|
|3D|DOM|_•_ computed radiances do not have statistical errors<br>_•_ Easy<br>to<br>implement<br>and<br>understand,<br>enabling<br>quicker initial problem-solving approaches|_•_ does not handle highly peaked scattering phase<br>functions well<br>_•_ Diffculty in managing boundary conditions, mak-<br>ing it challenging for complex geometrical confg-<br>urations|
|2D|BSF|_•_ Suitable for broadband signals<br>_•_ Simple computational approach that intuitively de-<br>scribes beam spreading in the medium|_•_ Limited accuracy<br>_•_ Dependence on simplifed assumptions<br>_•_ Unsuitable for dynamic environments|
|2D|FEM|_•_ High-accuracy solutions that capture detailed inter-<br>nal feld distributions in complex media<br>_•_ Highly adaptable, allowing for fexible mesh refne-<br>ment and sophisticated boundary condition han-<br>dling<br>_•_ Supported by a solid theoretical foundation, facil-<br>itating integration with other numerical techniques|_•_ High computational complexity<br>_•_ Sensitivity to mesh quality, where poorly chosen<br>discretization can degrade solution accuracy|
|1D|IEM|_•_ Effcient computation, providing rapid solutions for<br>layered media scenarios<br>_•_ Ideal for analysis of hierarchically structured media<br>_•_ Includes all orders of multiple scattering|_•_ can solve only 1-D problems (the one dimension<br>being the depth in optical oceanography)<br>_•_ diffcult to program<br>_•_ Limited applicability, not easily extended to more<br>complex geometrical confgurations|
|1D|BLM|_•_ Simple analytical expression<br>_•_ Provide a theoretical lower bound|_•_ Neglects multiple scattering<br>_•_ No angular distribution<br>_•_ No temporal dynamics|



from more complex models. However, its simplicity also
imposes significant limitations. It is best suited for idealized, uniform media and cannot accommodate scenarios involving non-homogeneous environments, multiple
scattering events, or dynamic angular variations. This
limits the BLM to providing theoretical reference only
in scenarios where the water is not highly turbid.
3) The BSF method streamlines radiative transfer analysis by concentrating on how the profile of a beam
evolves, deforms, and disperses while traveling through
water. Rather than tackling the full intricacy of light
transmission, it spotlights how beam shape and intensity distribution shift under the influence of scattering
and absorption. Often employed for far-field optical
modeling, the BSF technique enables rapid channel
characterization and provides an intuitive understanding
of spatial beam patterns. Its simplified representation
does, however, have limitations in highly intricate or
strongly multipath scenarios. Analyses typically rely on
basic assumptions—such as approximating beams as
Gaussian—which may not fully capture the complexity
inherent in actual oceanic conditions. These limitations

become more pronounced as the turbidity of the water
increases.

4) The FEM divides the spatial and angular domains into



discrete elements, transforming a continuous RTE-based
problem into a finite system of equations. This approach
supports high-fidelity simulations of light transmission
in non-uniform water masses and can adeptly accommodate intricate boundary configurations. For example, in
the case of Eq.(2), the FEM subdivides the XoY plane
into small grids, enabling it to account for underwater
medium inhomogeneity and complex boundary conditions. Simple basis functions are applied within each
grid element, and the local integral results from all elements are assembled to transform the partial differential
equation into a discrete integral equation. This is further
formulated into a sparse nonlinear algebraic system,
which is then solved. . However, the quality of the mesh
significantly influences both accuracy and efficiency, as
poorly constructed meshes can induce errors and slow
execution. Therefore, FEM can only provide rapid and
effective solutions over short to medium distances


III. V ERSUS THE R ESULT


In this section, we investigate the applicability of the MCM,
BSF, FEM and BLM across different propagation distances
and aquatic environments. Using the MCM outlined in [27],
the experimental parameters are configured as follows: the
transmitter emits 10 [8] photons, the FOV of the receiver is


JOURNAL OF L [A] TEX CLASS FILES, VOL. 14, NO. 8, AUGUST 2021 4



set to 180 _[◦]_ and the aperture diameter to 0.1 m to ensure a
fair comparison with the BSF and FEM models. Additionally,
the IOPs for various water types, as detailed in Table II,
are incorporated into the simulations. The primary aim of
this study is to assess whether the approximate solutions of
the RTE remain valid across different propagation distances
and water conditions. To improve computational efficiency
while maintaining comparative accuracy, all simulations use
the HG scattering phase function as a simplified model, with
the anisotropy factor g set to 0.924..


TABLE II: IOPs for Different Water Types

|Water Types|a(λ) (m−1)|b(λ) (m−1)|c(λ) (m−1)|
|---|---|---|---|
|Pure sea water|0.053|0.003|0.056|
|Clear ocean water|0.114|0.037|0.151|
|Coastal ocean water|0.179|0.219|0.398|
|Turbid harbor water|0.295|1.875|2.170|



Figure 1-4 presents a comparison of the results obtained
using MCM, BSF, FEM, and BLM under four different water
conditions. The MCM is widely regarded as the most accurate
numerical simulation technique because it comprehensively
models the stochastic processes of photon multiple scattering
and absorption in water. This makes it highly reliable across
various water quality conditions. In contrast, the BLM is
a fundamental exponential attenuation model, suitable for
scenarios where scattering is negligible or only simplified


8 0



single-scattering effects are considered. However, as water
quality transitions from clear to turbid, the effects of multiple
scattering become more pronounced, leading to significant deviations in BLM predictions (typically resulting in overestimation or underestimation). The BSF method builds upon BLM
by incorporating corrections for small-angle scattering and
transmission path adjustments. However, as the results show,
these scattering corrections offer negligible improvement in
clear and pure water conditions. As water turbidity increases,
the results of BSF also exhibit significant deviations. The FEM
method accounts for partial scattering effects, demonstrates
good reliability across four types of water bodies at short
distances. But struggles with increasing propagation distances
and cumulative scattering. As a result, its accuracy deteriorates
rapidly due to discretization and grid approximation errors.

As shown in Figures 1 and 2, the MCM exhibits the highest
and fastest-growing path loss curve in clear or pure water
environments. This is because the MCM tracks numerous

photon events, including multiple scattering and absorption
within the water. The cumulative effect significantly reduces
the number of effective photons reaching the receiver. In such
conditions, where the overall attenuation coefficient of the
water is relatively small, the exponential decay curves of BLM
and BSF show minimal growth. FEM partially corrects for
scattering effects, resulting in path loss values that lie between
those of MCM and BLM. However, due to limitations in
grid discretization and boundary conditions, FEM can only
simulate path loss effectively over limited distances. In coastal


1 2 0



|M C|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
|<br> <br>|||||
||||||
||||||
||||||


2 0 4 0 6 0 8 0


R ( m )


Fig. 2: Clear ocean water

|M<br>B|C<br>S|Col3|Col4|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
|<br>|<br>||||||
||||||||
||||||||
||||||||
||||||||



1 0 2 0 3 0 4 0 5 0 6 0


R ( m )


Fig. 4: Turbid harbor water



6 0


4 0


2 0


1 6 0


1 2 0


8 0


4 0



|M C<br>B S|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|<br>||||||
|||||||


2 0 4 0 6 0 8 0


R ( m )


Fig. 1: Pure sea water

|M C<br>B S|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|<br>||||||
|||||||
|||||||



2 0 4 0 6 0 8 0


R ( m )


Fig. 3: Coastal ocean water



1 0 0


8 0


6 0


4 0


2 0


5 0 0


4 0 0 S


L 3 0 0 L


2 0 0


1 0 0


JOURNAL OF L [A] TEX CLASS FILES, VOL. 14, NO. 8, AUGUST 2021 5



waters, as shown in Figure 3, scattering effects become more
pronounced. MCM captures more multiple scattering events,
leading to higher path loss. In contrast, BLM, which only
accounts for simple absorption and single scattering, begins
to exhibit significant errors due to its simplified assumptions.
BSF partially corrects for scattering contributions, causing its
results to diverge from those of BLM. FEM also shows higher
path loss in these waters compared to clear waters but remains
below the estimates provided by MCM. In the highly turbid
water scenario depicted in Figure 4, the intense scattering
exceeds the applicability of simple exponential decay models.
As a result, BLM and BSF experience severe energy attenuation with increasing distance. FEM also shows a significant
increase in path loss in such water conditions, but its values
remain lower than those of the other methods. Notably, the
MCM curve shows unexpectedly lower path loss at long
distances. This may be attributed to the extreme multiple
scattering and absorption effects causing a large proportion of
photons to be lost prematurely, leading to insufficient photon
counts at the receiver and statistical errors. Another potential reason is the assumed forward-scattering phase function,
which may inadvertently allow a small portion of photons to
retain a directional bias toward the receiver during random
processes. These photons contribute disproportionately to the
Monte Carlo results, outweighing photons that are scattered
at large angles or fully absorbed, thereby lowering the overall
macroscopic attenuation value.


IV. C ONCLUSION

In this study, we compared the performance of different
models across various water environments, ranging from clear
to highly turbid waters. The results highlight that each light
propagation model has its strengths and limitations in terms
of accuracy and applicability. In regions with relatively weak
scattering effects, BLM and BSF provide rapid and reasonably
accurate attenuation predictions, making them suitable for
large-scale preliminary assessments. For scenarios requiring
high-fidelity simulations of local scattering and boundary
conditions, FEM performs better over short distances. MCM,
while computationally intensive and time-consuming, excels in
capturing multiple scattering effects and complex water structures, making it nearly indispensable in high-turbidity environments. Therefore, selecting an appropriate solution method
requires a comprehensive consideration of water turbidity,
system range, computational cost, and the desired accuracy.
A balanced choice of model can ensure precise evaluations of
underwater communication performance and enable optimal
system design.


R EFERENCES


[1] G. Baiden and Y. Bissiri, “High bandwidth optical networking for
underwater untethered telerobotic operation,” in _OCEANS 2007_ . IEEE,
2007, pp. 1–9.

[2] H. Jing, W. Cheng, and X.-G. Xia, “Fast transceiver design for risassisted mimo mmwave wireless communications,” _IEEE Transactions_
_on Wireless Communications_, vol. 22, no. 12, pp. 9939–9954, 2023.

[3] S. Chen, Y.-C. Liang, S. Sun, S. Kang, W. Cheng, and M. Peng, “Vision,
requirements, and technology trend of 6g: How to tackle the challenges
of system coverage, capacity, user data-rate and movement speed,” _IEEE_
_Wireless Communications_, vol. 27, no. 2, pp. 218–228, 2020.




[4] Z. Zeng, S. Fu, H. Zhang, Y. Dong, and J. Cheng, “A survey of
underwater optical wireless communications,” _IEEE Communications_
_Surveys & Tutorials_, vol. 19, no. 1, pp. 204–238, 2017.

[5] S. Chandrasekhar, _Radiative transfer_ . Courier Corporation, 2013.

[6] J. R. V. Zaneveld, “Light and water: Radiative transfer in natural waters,”
1995.

[7] S. Arnon, J. Barry, and G. Karagiannidis, _Advanced optical wireless_
_communication systems_ . Cambridge university press, 2012.

[8] C. Li, K.-H. Park, and M.-S. Alouini, “On the use of a direct radiative
transfer equation solver for path loss calculation in underwater optical
wireless channels,” _IEEE Wireless Communications Letters_, vol. 4, no. 5,
pp. 561–564, 2015.

[9] M. Xu, “Electric field monte carlo simulation of polarized light propagation in turbid media,” _Optics express_, vol. 12, no. 26, pp. 6530–6539,
2004.

[10] Y. He, Y. Liu, C. Liu, and D. Li, “Analysis of transmission depth
and photon number in monte carlo simulation for underwater laser
transmission,” _Remote Sensing_, vol. 14, no. 11, p. 2565, 2022.

[11] Y. Ren, M. Zhu, K. Cui, L. Li, and S. Wang, “Simulation analysis of underwater wireless optical communication based on monte carlo method
and experimental research in complex hydrological environment,” _AIP_
_Advances_, vol. 13, no. 5, 2023.

[12] R. M. Lerner and J. D. Summers, “Monte carlo description of time-and
space-resolved multiple forward scatter in natural water,” _Applied optics_,
vol. 21, no. 5, pp. 861–869, 1982.

[13] L. Wang, S. L. Jacques, and L. Zheng, “Mcml—monte carlo modeling
of light transport in multi-layered tissues,” _Computer methods and_
_programs in biomedicine_, vol. 47, no. 2, pp. 131–146, 1995.

[14] F. Hanson and S. Radic, “High bandwidth underwater optical communication,” _Applied optics_, vol. 47, no. 2, pp. 277–283, 2008.

[15] R. A. Leathers, T. V. Downes, C. O. Davis, and C. D. Mobley, “Monte
carlo radiative transfer simulations for ocean optics: a practical guide,”
_Memorandum report A_, vol. 426624, 2004.

[16] S. Tang, Y. Dong, and X. Zhang, “Impulse response modeling for
underwater wireless optical communication links,” _IEEE Transactions_
_on Communications_, vol. 62, no. 1, pp. 226–234, 2014.

[17] D. Xu, P. Yue, X. Yi, and J. Liu, “Improvement of a monte-carlosimulation-based turbulence-induced attenuation model for an underwater wireless optical communications channel,” _JOSA A_, vol. 39, no. 8,
pp. 1330–1342, 2022.

[18] M. Machida and K. Das, “Three-dimensional analytical discreteordinates method for the radiative transport equation,” _Waves in Random_
_and Complex Media_, pp. 1–23, 2022.

[19] A. Ishimaru _et al._, _Wave propagation and scattering in random media_ .
Academic press New York, 1978, vol. 2.

[20] H. Gao and H. Zhao, “A fast-forward solver of radiative transfer
equation,” _Transport Theory and Statistical Physics_, vol. 38, no. 3, pp.
149–192, 2009.

[21] E. Illi, F. El Bouanani, K.-H. Park, F. Ayoub, and M.-S. Alouini,
“An improved accurate solver for the time-dependent rte in underwater
optical wireless communications,” _IEEE Access_, vol. 7, pp. 96 478–
96 494, 2019.

[22] W. H. Wells, “Loss of resolution in water as a result of multiple smallangle scattering,” _JOSA_, vol. 59, no. 6, pp. 686–691, 1969.

[23] B. M. Cochenour, L. J. Mullen, and A. E. Laux, “Characterization of the
beam-spread function for underwater wireless optical communications
links,” _IEEE Journal of Oceanic Engineering_, vol. 33, no. 4, pp. 513–
521, 2008.

[24] Z. Xu and D. K. Yue, “Analytical solution of beam spread function
for ocean light radiative transfer,” _Optics express_, vol. 23, no. 14, pp.
17 966–17 978, 2015.

[25] F. Yang, M. Yi, and X. Yang, “Ulmc-bsf: Underwater laser misalignment
channel modeling based on beam spread function,” _IEEE Internet of_
_Things Journal_, 2024.

[26] C. D. Mobley, “Light and water: radiative transfer in natural waters,”
_(No Title)_, 1994.

[27] M. Pharr, W. Jakob, and G. Humphreys, _Physically based rendering:_
_From theory to implementation_ . MIT Press, 2023.


