**Photon-efficient optical tweezers via wavefront shaping**


Un˙e G. B¯utait˙e, [1,] _[ ∗]_ Christina Sharp, [1,] _[ ∗]_ Michael Horodynski, [2] Graham M. Gibson, [3]

Miles J. Padgett, [3] Stefan Rotter, [2] Jonathan M. Taylor, [3,] _[ †]_ and David B. Phillips [1,] _[ ‡]_

_1_ _School of Physics and Astronomy, University of Exeter, Exeter, EX4 4QL. UK._
_2_ _Institute for Theoretical Physics, Vienna University of Technology (TU Wien), A–1040 Vienna, Austria, EU._
_3_ _School of Physics and Astronomy, University of Glasgow, Glasgow, G12 8QQ, UK._


Optical tweezers enable non-contact trapping of micro-scale objects using light. Despite their
widespread use, it is currently not known how tightly it is possible to three-dimensionally trap
micro-particles with a given photon budget. Reaching this elusive limit would enable maximally-stiff
particle trapping for precision measurements on the nanoscale, and photon-efficient tweezing of lightsensitive objects. Here we solve this problem by customising a trapping light field to suit a specific
particle, with the aim of simultaneously optimising trap stiffness in all three dimensions. Initially
taking a theoretical approach, we develop an efficient multi-parameter optimisation routine to design
bespoke optical traps for a wide range of micro-particles. We show that the confinement volume
of micro-spheres held in these sculpted traps can be reduced by one-to-two orders-of-magnitude
in comparison to a conventional optical tweezer of the same power. We go on to conduct proofof-principle experiments, and use a wavefront shaping inspired strategy to suppress the Brownian
fluctuations of optically trapped micro-spheres in every direction concurrently, thus demonstrating
order-of-magnitude reductions in their confinement volumes. Our work paves the way towards the
fundamental limits of optical control over the mesoscopic realm.



The ability to remotely control the motion of small particles with laser light has become a key tool in a diverse
range of scientific disciplines, from tests of fundamental physics to applications in the life sciences [1–4]. The
most widely used approach is the “optical tweezer”, first
introduced by Arthur Ashkin in 1986 [5], enabling threedimensional trapping of microscopic dielectric particles
by tightly focusing a single Gaussian laser beam onto the
target object. Since their conception, optical tweezers
have found a multitude of applications. They have been
used to reveal the bio-mechanics of molecular motors and
protein-DNA interactions [6, 7], to drive artificial micromachines [8, 9], to test the fundamental relationship between entropy and information [10, 11], and to suspend
nano-particles as their motion is cooled to the quantum
ground state [12, 13].


Given the widespread use of optical trapping, it may
seem surprising that after more than 30 years, the most
commonly employed spatial shape of laser beams used to
create an optical tweezer is still the conventional Gaussian beam profile first suggested by Ashkin [5]. Indeed,
Gaussian beams do come with many advantages: they
are straight-forward to create and highly versatile – operating in a broadly similar manner over a wide range of
micro-particle sizes and shapes [2, 14].


However, this versatility comes at a cost: a Gaussian
beam is typically not the optimal shape of light field to
tightly trap a given micro-particle. This drawback is ex

_∗_ These authors contributed equally to this work; Electronic ad[dress: u.butaite@exeter.ac.uk](mailto:u.butaite@exeter.ac.uk)

_†_ [Electronic address: Jonathan.Taylor@glasgow.ac.uk](mailto:Jonathan.Taylor@glasgow.ac.uk)

_‡_ [Electronic address: d.phillips@exeter.ac.uk](mailto:d.phillips@exeter.ac.uk)



acerbated for larger particles whose size is greater than
the trapping wavelength. Such objects, which include
many types of biological cells, are typically only weakly
optically tweezed, suffering from a low trapping stiffness
in a Gaussian beam. A straightforward way to overcome
this issue is to crank up the laser power: doubling the intensity of the trapping light in turn doubles the trapping
stiffness in all dimensions, thus confining a particle more
tightly. Unfortunately, increasing the power focused onto
the trapped object can lead to a variety of undesirable
effects: excess photons can damage photosensitive biological systems [15], heat the particle and its local environment [16], and increase decoherence effects in quantum
ground state experiments [13].


In this article we explore an alternate paradigm: we
demonstrate to what extent it is possible to enhance 3D
trap stiffness without increasing laser power, by instead
tailoring the _spatial profile_ of the laser beam. Optical
fields have been previously shaped in a plethora of different ways to exert targeted optical forces and torques
on micro-particles [17–29]. As far as enhancing trapping
stiffness is concerned, various beam shapes have been
tried in the past [30–35]. An important step forward
was taken by Taylor et al. in 2015, who demonstrated
that carefully sculpting the incident optical field can
deliver impressive _one-dimensional_ lateral stiffness enhancements of trapped micro-spheres – by up to a factor
of _∼_ 30 compared to conventional optical tweezers of the
same power [26]. It is possible to identify globally optimum structured fields that accomplish these 1D stiffness
enhancements using eigenvalue-based approaches [36–
40]. However, as we show in Supplementary Information
(SI) §1, these 1D trapping enhancements place no constraints on stiffness in other dimensions, and so do not


2


FIG. 1: **3D optimised optical trapping.** (a) Confinement volume ( _V_ c ) of an optically trapped micro-particle in a conventional (violet) and an optimised (blue) optical trap, with simulated trajectories of the CoM shown. The confinement volume
corresponding to the optimised trap is _∼_ 74 times smaller. (b) Simulations showing the _x_ -component of the optical force exerted on a micro-sphere as it is displaced laterally in the _x_ -direction. (c) An equivalent plot to (b) but for the _z_ -component
of the optical force as the micro-sphere is displaced axially. A plot for the _y_ -direction is available in SI §10. (d) Schematic
of the intensity of a 3D optimised optical trap (here we have accentuated the field inside the particle to present its features
more clearly). In this figure we model a micro-sphere of 5 _._ 56 µm in radius, with a refractive index of 1.48, immersed in water
( _n_ = 1 _._ 3), and illuminated from the negative _z_ -direction with laser light of wavelength 1 _._ 064 µm, through a numerical aperture
(NA) of 1.25.



guarantee that a particle is tightly trapped in 3D, or even
stably trapped at all [41].
It is not straightforward to extend such eigenvaluebased strategies to enhance _multi-dimensional_ optical
trapping, since the stiffnesses along different directions
are not independent. Consequently, the optimum 3D
trapping field will not simply be a superposition of optimal trapping fields for the individual axes. Thus, despite multiple decades of research into optical trapping,
an understanding of how to calculate the shape of ‘optimal’ _three-dimensional_ optical traps, or the level of multidimensional stiffness enhancement they may deliver, has
remained out of reach [41].
Here, we overcome these difficulties by designing
bespoke trapping beams using an integrated multiparameter optimisation strategy, guided efficiently to a
solution by the information held within the Generalised
Wigner Smith (GWS) operator [39, 40]. Our approach
allows all three dimensions to be considered simultane
ously – in terms of both stiffness enhancement and trap
stability. Remarkably, we predict that custom-tailored
trap shapes can hold micro-spheres up to a factor of 200
times more tightly than a Gaussian trap of equivalent
power. To validate this concept experimentally, we
develop a real-time optimisation routine that iteratively
adapts the trapping wavefront to the shape of the particle. We experimentally demonstrate order-of-magnitude
improvements in how tightly it is possible to hold microspheres in three dimensions. Our work establishes that
dramatic gains in 3D optical trapping efficiency are possible by judiciously structuring light fields, and presents
new theoretical and experimental routes to achieve them.



**Designing bespoke optical traps**
When submerged in a liquid, a trapped particle is
constantly jostled around by collisions with surrounding molecules which are undergoing Brownian motion.
But regardless of the direction in which the particle
is displaced, the laser light of the trapping field is
deflected to generate a near-Hookean optical restoring
force, pulling the particle back towards its equilibrium
position. For small displacements this force vector is
given by _**f**_ [opt] = _−_ _**κ**_ **∆** _**r**_, where _**κ**_ is a 3 _×_ 3-element stiffness matrix encapsulating the translational trapping stiffness in any direction, and vector **∆** _**r**_ describes the particle’s 3D displacement from equilibrium [42, 43].
Thermal motion of the fluid thus drives the particle’s
centre-of-mass (CoM) to stochastically explore a small region around its equilibrium position. To quantify the size
of this region, we utilise the concept of the _confinement_
_volume V_ c – see Fig. 1(a), also referred to as the thermal ellipsoid [44]. The shape of the confinement volume
is typically a prolate ellipsoid with its long axis parallel
to the optical axis of the trapping beam – reflecting the
lower axial trapping stiffness arising from weaker intensity gradients in this direction. _V_ c is given by:



and is such that the probability of finding the CoM inside it is _p ∼_ 0 _._ 99. Here _k_ B is Boltzmann’s constant, _T_
is the absolute temperature of the surrounding fluid, and
_κ_ _x,y,z_ are the eigenvalues of _**κ**_, which represent the stiffnesses of the optical trap along the principal axes of the
thermal ellipsoid (see SI §2). Our aim in this work is to



_V_ c = 36 _π_



�



_k_ B [3] _[T]_ [ 3]

_,_ (1)
_κ_ _x_ _κ_ _y_ _κ_ _z_


find the shape of light fields that minimise the particle’s
confinement volume by maximising all eigenvalues of the
stiffness matrix simultaneously.
We begin by investigating the level of 3D optical trapping enhancement possible from a theoretical perspective. We use the T-matrix formalism [45–47] (see SI §3)
to model the interaction of a shaped incident light field _**u**_
with a microscopic particle in an optical tweezers setup.
The incident field coefficients held in the column vector
_**u**_ are defined at the pupil plane of the objective lens,
expressed in the Bessel beam basis (see SI §4), enabling
us to explore the consequences of spatially shaping the
intensity and wavefront of the trapping beam.
We seek the power-normalised complex values of _**u**_ that
correspond to a structured light field that maximises the
trapping stiffness in three dimensions, while also stably
holding the particle. To this end, we employ a constrained numerical optimisation routine, where we treat
the desired relative stiffness in each dimension as a tunable parameter – yielding flexibility in the final aspect
ratio of the particle’s confinement volume (see Methods
and SI §5). A large number of optimisation variables _N_
(i.e. elements of _**u**_ ) is required in order to shape the light
effectively. This makes the problem computationally demanding, with previous examples of numerical 1-D trapping field optimisation taking on the order of days to
converge [26, 48]. Therefore we hone the efficiency of our
optimisation routine to significantly speed up this pro
cess.

The cornerstone of our approach is the GWS operators
for optical force ( _**Q**_ ) and trapping stiffness ( _**K**_ ) [39, 40,
49, 50]. These operators reduce the evaluation of force
and stiffness along a particular direction to a single matrix equation. For example, along the _x_ -dimension we
have:


_f_ _x_ [opt] = _**u**_ _[†]_ _**Q**_ _x_ _**u**_ = _**u**_ _[†]_ [ �] _−_ i _**S**_ _[†]_ _∂_ _x_ _**S**_ � _**u**_ _,_ (2)

_κ_ _x_ = _**u**_ _[†]_ _**K**_ _x_ _**u**_ = _**u**_ _[†]_ ( _−∂_ _x_ _**Q**_ _x_ ) _**u**_ _,_ (3)


where _**S**_ is the scattering matrix describing how the
light interacts with the particle (i.e. which incident
light modes are scattered into which outgoing modes),
_∂_ _x_ indicates a partial derivative with respect to the
_x_ -position of the particle, and _[†]_ indicates a conjugate
transpose. Equivalent expressions can be written down
for any other degree of freedom, including rotations.
Crucially, _**Q**_ and _**K**_ only encapsulate properties of the
particle, and are independent of the incident field. As
such, they only need to be evaluated once, before the
optimisation routine commences, significantly cutting
down on computational time. Expressions for _f_ [opt]

and _κ_ are also readily differentiable with respect to _**u**_,
providing access to analytical expressions for gradients
and Hessians, thus further speeding up the optimisation.
See SI §1,6-8 for more detail on _**S**_, _**Q**_, and _**K**_, including
our derivations of analytical expressions for calculating



3


the derivatives in Eqs. 2–3. This approach reduces the
time-scale for a single trap design from days to minutes
(see SI §9), allowing us to explore the enhancements
achievable over a wide range of different particles.


**Theoretical trapping enhancements**
An example of one such optimised trap can be seen in
Fig. 1 – here designed for a micro-sphere of diameter

_∼_
10 times larger than the laser wavelength. Our modelling shows that the achieved confinement volume is _∼_ 74
times smaller than that of a conventional optical trap carrying the same power – as seen in Fig. 1(a). Figure 1(b-c)
presents optical force curves of the optimised trap, indicating that the trapping stiffness has been increased by
factors of _∼_ 19 and _∼_ 15 in the _x_ and _z_ -directions respectively. In Fig. 1(d) we see that inside the particle the optimised optical field tracks around the micro-sphere’s surface – in stark contrast to a conventional Gaussian beam

which typically focuses at its centre. This optimised field
shape can be understood by considering that momentum
transfer between laser light and a trapped particle can
only take place where there is a spatial gradient in refractive index – i.e. at the interface between the particle and
the surrounding medium [51] (for a non-absorbing, homogeneous and isotropic particle, as in this case). Thus
our optimiser achieves three dimensional trapping stiffness enhancement by boosting the intensity of light at the
particle’s boundaries, as well as simultaneously ensuring
a stable trap by balancing momentum transfer due to
specular reflections from the particle. Figure 2 shows
the theoretical optical trapping enhancements possible
for 900 scenarios involving spherical particles of different
sizes (in the range 0.8 – 5 _._ 7 µm in radius) and refractive
indices ( _n_ = 1.33 – 2.4). We optimise the complex amplitude of _N_ = 820 spatial modes within each trapping
beam. Figures 2(g-l) show examples of the intensities of
these bespoke optical traps in transverse and axial crosssections through the particles. We compare the theoretical performance of these optimised optical traps against
a conventional optical trap of the same NA in two ways:
we show the directional stiffness enhancement as the factor of improvement in the eigenvalues of _**κ**_ in Fig. 2(a-c),
and the confinement volume reduction _V_ c [rel] as the factor
of improvement in _V_ c in Fig. 2(d).


Our simulations indicate that it is possible to achieve
very substantial 3D trapping enhancements – in some
cases of up to a 200-fold reduction in the confinement volume, and with stiffness enhancements exceeding _∼_ 20 in
all dimensions simultaneously for a broad range of microsphere sizes and refractive indices. Equivalently, these
reductions in particle confinement volume can be translated into improvements in relative trapping efficiency
_η_ [rel] : the factor of reduction in trapping power needed to
hold a particle as tightly as a conventional optical trap,
where _η_ [rel] = � _V_ c [rel] � 2 _/_ 3 (see SI §11). In Fig. 2(e) we see


4


FIG. 2: **Exploring 3D optical trap enhancement as a function of micro-sphere size and refractive index.** (a-c)
Simulated trapping stiffness enhancement (when compared to a conventional optical trap) achieved simultaneously in each
dimension, as a function of micro-sphere radius and refractive index. (d) Volume and (e) power reduction resulting from these
stiffness enhancements. Lavender shaded areas indicate particles which cannot be stably trapped along the axial direction in
conventional optical tweezers. Note that (a-e) are plotted on a logarithmic scale to better reveal detail. (f) Simulated _z_ -stiffness
achieved with our optimised traps; note that by design _x, y_ -stiffness is 3.2 times greater than the _z_ -stiffness (see SI §5) and
follows the exact same trend. (g-l) Examples of optimised trap intensity cross-sections; the light is propagating in the positive
_z_ -direction, and the white-red outline indicates the edges of the micro-sphere. Here we used the same parameters as in Fig. 1.



that _η_ [rel] is over a factor of ten for a wide range of particles – predicting that the same trapping performance as
a conventional optical tweezer can be achieved using less
than one-tenth of the laser power. We find that these
enhancements are highly repeatable, irrespective of the
choice of initial values used for the complex optimisation
variables _**u**_ (see SI §12). This suggests we may be finding
solutions that are close to the global optimum, given the
set of constraints that we have enforced.

A notable feature of our method is that it predicts an
extension of the range of particle parameters over which
optical trapping is possible: conventional optical tweezers
fail to create stable _z_ -equilibria for high refractive index
particles, while we see in Fig. 2(f) that stiff and stable optical trapping becomes possible in this high-index regime
by shaping the structure of the trapping field. Another
dominant trend in these results is that large particles
with low refractive indices benefit the most. The enhancements are lower for small dielectric particles ( _<_ 1 µm
radii) because the diffraction limit restricts the extent to
which the trapping light can be shaped within the footprint of the particle.
Driven by typical experimental capabilities, we also
investigate enhanced optical trapping using phase-only



beam shaping, rather than the intensity and phase
control employed so far. We reformulate our numerical
optimisation routine to incorporate this constraint – see
SI §13. We observe that the thermal volume compression
achieved by phase-only optimised traps is typically

_∼_
60 % of that achieved with full-field light shaping,
across the 900 scenarios considered. Nonetheless, our
analysis shows substantial trapping enhancements over
conventional optical tweezers are still possible with
phase-only light modulation.


**Live-optimised 3D optical trapping**
Encouraged by the predictions of our fully vectorial 3D
model, we now investigate the experimental implementation of optimised 3D optical trapping. We employ holographic optical tweezers and a 3D particle tracking platform, shown schematically in Fig. 3(a). The trapping
field is shaped with a liquid crystal spatial light modulator (SLM), conjugated with the pupil of the objective
lens, and the 3D motion of trapped particles, immersed in
water, is tracked in real-time (at up to 1 kHz) using highspeed stereo-microscopy, delivering nano-metric precision
in three dimensions [32, 52]. See Methods for more detail.
A number of specific challenges arise when seeking to


5


FIG. 3: **Experimental results of live-optimised optical trapping.** (a) Schematic of the holographic optical tweezers
system used for the experiments presented here. (b) Experimental data showing the thermal volume explored by a 5 µm
radius silica micro-sphere, with projections of 2D position probability distributions of the CoM. (c) Example of the progression
of the live optimiser in experiment. (d) Typical stiffness enhancements obtained for a range of particle radii (as quoted by
manufacturers) and (e) corresponding volume reduction factors. We also simulate the ideal performance of live-optimisation,
points shown in grey in (e). See SI §21 for a discussion of errors.



apply a numerically pre-designed trapping field in a realworld experiment. Commercially available colloids exhibit a statistical variation in size, and our modelling
shows (SI §14) that the optimal trap shape is highly dependent on the exact physical properties of the target
particle. The volumetric trapping fields must also be
generated with extremely high fidelity, since the mechanical response of the particle is highly sensitive to small
variations in the applied trapping field. The creation of
pre-designed fields is influenced by factors including: the
imperfect response of the SLM [53, 54], the precise action
of the objective lens [55–57], and the configuration of the
oil-glass-water interfaces that light passes through on its
way to the target particle [58] – even after _in situ_ aberration correction is performed with the SLM [59]. The
combined effect of the above factors means that employing pre-designed optimised traps is very challenging.


We therefore devise a new experimental strategy compatible with these challenges: we take inspiration from
the field of _wavefront shaping_ which has emerged as a
powerful way to optimise coherent light transport in unknown complex scattering environments [60–62]. We implement a _live_ iterative optimisation routine that au


tomatically tailors the trapping field to the (unknown)
properties of a target particle. The optimisation is
conducted using real-time measurements of the threedimensional trapping strength, as inferred from the
stochastic trajectory of the particle. Crucially, our approach does not require _a priori_ knowledge of the properties of the target particle, or the optical characteristics
of optical tweezers platform itself, since the optimisation
is conducted based purely on experimentally-measured
metrics. See Methods for a detailed description of our
algorithm.


Figure 3(b) displays measured point clouds representing the confinement volume explored by the CoM of a
5 µm radius silica micro-sphere trapped in water using
conventional optical tweezers (left) and an optimised trap
(right). We see that the thermal ellipsoid has shrunk in
all dimensions – in this case reducing in volume by a
factor of _V_ c [rel] _∼_ 13. We validate our live optimisation
strategy on silica micro-spheres ranging in size from 2.55 µm in radius. Figure 3(c) shows a typical progression
of the live optimiser.


Figure 3(d) shows examples of trapping stiffness enhancements for these different micro-sphere sizes. In all


cases we observe that stiffness enhancement factors in the
_x_ and _y_ dimensions ( _∼_ 6 _−_ 8) exceed those in the _z_ dimension ( _∼_ 2 _−_ 3). Cases where the _z_ stiffness enhancement
is larger result in a concomitant reduction in the _x_ and
_y_ enhancements, as highlighted for the trap optimisation
targeting the 4 _._ 5 µm radius micro-sphere (points enclosed
by a dashed ellipse).
Figure 3(e) shows the 3D confinement volume reduction factors ( _V_ c [rel] ) for each micro-sphere size. Our
experimentally optimised traps deliver about an order of
magnitude reduction in the confinement volume across
all tested particles. This corresponds to an improvement
in trapping efficiency by a factor of _∼_ 5: i.e. the same
3D trapping stiffness as conventional optical tweezers
can be achieved using only _∼_ 20% of the laser intensity.
Traps optimised for larger micro-spheres tend to yield
higher enhancements, consistent with our expectations
from theory and simulations. For the smallest and
largest micro-spheres, we perform five optimisation runs
on different particles within the sample to demonstrate
the repeatability of our live-optimisation strategy (see
SI §15), despite variation in particle size, and the presence of significant measurement noise.


**Discussion**

We have shown the first experimental demonstrations of
optical traps specifically customised to enhance microparticle confinement in all three dimensions simultaneously. For the experimentally tested range of silica micro-spheres, our modelling of ideal pre-designed
traps predicts that it is possible to use phase-only
optimisation to suppress confinement volumes by factors of _V_ c [rel] _≈_ 15 _−_ 30 (see SI §16.). Our proof-ofprinciple experiments reach _∼_ 33 _−_ 50% of these values
( _V_ c [rel] _≈_ 8 _−_ 13). We attribute these differences mainly to
the reduced search space available to the live optimiser
(see Methods for a detailed discussion of this effect).
In order to better understand the limitations of our

live optimisation strategy, we simulate its performance
when stiffness measurements are subjected to the level of
noise found in our experiments (for experimental noise
analysis see SI §17.). Figure 3(e) shows the anticipated
reduction in confinement volume based on these simulations (grey circles). By comparison, our experiments
reach _∼_ 70-90 % of these values. Residual differences are
due to real-world SLM diffraction losses that occur as
the complexity of the displayed patterns increases (see
SI §20), and the presence of minor system aberrations
that break the circular symmetry of the trapping field,
neither of which feature in our simulations.

In the future it may be possible to develop faster and
more sophisticated live-optimisation algorithms with improved resilience to noise [63, 64]. Furthermore, we anticipate it will become feasible to directly experimentally
deploy pre-optimised traps following high-fidelity system
and sample calibration – so that the trap design algo


6


rithm accurately captures the capabilities of the experimental platform. SI §16 shows a direct comparison of
our experimental results with all simulated optimisation
approaches, highlighting the future potential of such customised 3D optical trapping.
We now consider the advantages and trade-offs of enhanced optical trapping more broadly. Our optimised
trap design algorithm is efficient and versatile: capable
of full-field or phase-only optimisation, compatible with
microscopes of any numerical aperture up to a solid angle of 4 _π_ (thus including counter-propagating dual-beam
trapping [65, 66]), and can be readily extended to optimise beams with spatially varying polarisation, and to
multi-spectral light control. Our strategy also allows
the aspect-ratio of the confinement volume to be freely
tuned [32] (as shown in SI §5.). Additional optimisation criteria, such as prescribed optical forces, or optical
torques about any axis, can also be specified using the
GWS operators [28, 29, 40].
Here we have focused on the discovery of new traps
for homogeneous and isotropic micro-spheres. However,
these design techniques can be applied to optimise traps
for particles of arbitrary geometry by first pre-calculating
the shape’s T-matrix – in these cases, the optimised trapping fields will depend upon particle orientation. We
have shown how high refractive index particles, previously considered ‘untrappable’, have the potential to be
stably held using appropriately shaped beams. Furthermore, our design algorithm can also generate new
forms of optimised ‘bottle-beam’ or ‘dark’ optical tweezers [18, 67], capable of stably holding objects of lower
refractive index than the surrounding medium. Current dark trap design methods struggle with extended
low-index particles that are significantly larger than the
diffraction limit [68] – a challenge our optimiser can overcome, as shown in SI §18.
It is important to note that trapping stiffness enhancements tend to come at the expense of a reduction in
the energy barrier preventing a particle from escaping
the trap – as also observed previously for 1D optimised
traps [26]. This effect is noticeable in Fig. 1(b-c), where
the stiffness at the origin is many times higher for the
optimised trap (red curve), yet the trapping range, as
well as the maximum restoring force, are reduced (see
also extended plots in SI §10.) In practice, this means
that the beam must carry enough power to counteract
the thermal motion of the particle and prevent it from
‘jumping out’ of the trap, and this effect becomes more
acute for traps optimised for particles of high refractive
index (see SI §19).
Our concept relies on being able to shape the incident
field across the footprint of the target object. Therefore, dielectric particles of a diameter close to the diffraction limit and smaller do not benefit from dramatic 3D
stiffness enhancements over conventional optical tweezers
– although we note that sub-diffraction limited super

oscillating beams may offer new opportunities for tightly
trapping smaller particles [35]. In addition, lossy metallic particles cannot presently be treated by our fast optimiser in its current form, due to its reliance on fluxconservation. Recently, efficient single-parameter numerical optimisation of force or torque on metallic nanoparticles was demonstrated [69], pointing to a way forward in this regime.
Finally, we note that holographic beam shaping
has previously been used to adapt the 3D intensity
of light to match the shape of trapped particles [70]
– an approach capable of holding irregularly shaped
objects at desired positions and orientations, which can
be viewed as optimising the trapping _stability_ . Our
concept is fundamentally different – we aim to optimise
trapping _stiffness_, which entails shaping light fields to
create high intensity gradients on the boundaries of a
homogeneous particle, rather than projecting uniform
intensity throughout its volume. Recent work has also
begun to explore new ways to identify regions of high
refractive index gradients within large inhomogeneous
particles, in order to exert higher optical forces by
focusing light onto these areas [71].


**Conclusions**

In summary, we have shown there is plenty of scope to
enhance optical trapping through wavefront shaping, and
that order of magnitude improvements in 3D particle confinement are now within reach. In the future we envision
a union of customised light fields applied in concert with
specifically engineered micro-particles will lead to new
ultra-stiff and high-force optical traps with specialist capabilities [19, 51, 72, 73]. The areas of optical trapping
that we expect to benefit most from these advances are
those that require ultra-precise manipulation of microparticles, or feature samples intolerant of high optical
intensities. Examples include optical traps used to isolate particles as their motion is cooled to the quantum
ground state – where excess photons result in additional
heating and quantum decoherence [74], precision positioning of microscopic sensors [75], automated optical
assembly of micro-scale structures [76], and the study
of photo-sensitive biological systems [15]. The work we
have presented here offers new routes towards the optimal
transfer of momentum from the photonic to the micromechanical regime – pushing towards the fundamental
limits of passive far-field optical control over matter.


**METHODS**


**Simulated optimisation of optical traps**
Our modelling framework is built upon the freely available Optical Tweezers Toolbox (OTT) [46], with several
custom modifications to integrate the GWS operators
which allow fast optical force and stiffness calculations.



7


For the optimisation itself we used MATLAB’s ‘fmincon’
function with the ‘interior-point’ algorithm, which is designed for non-linear constrained optimisation. We note
that the ‘fmincon’ function is not capable of dealing with
complex numbers, so we split _**u**_ into its real and imaginary parts to perform the optimisation.
We set _κ_ _x_ as the objective function to be maximised,
and then, to make sure that the solution light field
possess the desired stiffness and stability requirements
we set the following constraints. Mimicking the properties of the conventional optical trap we want the
transverse stiffness to be isotropic, so we require that
_κ_ _y_ = _κ_ _x_ . And to further cement this property and avoid
solutions which preferentially treat the _y_ = _x_ or _y_ = _−x_
direction, we also require that _κ_ _y_ = _x,y_ = _−x_ = _κ_ _x_ . For
the _z_ -direction we follow the symmetries of a diffraction
limited spot (i.e. lower stiffness axial trapping) and
require that _κ_ _z_ = _κ_ _x_ _/_ 3 _._ 2 . We do note, however, that
any desired aspect ratio between the stiffnesses along
different dimensions can be specified (see SI §5). We
further require that there is no optical force acting on
the particle at the origin – _f_ _x,y,z_ ( **0** ) = 0 – so as to
ensure existence of a stable equilibrium. And lastly,
we require normalised power such that _|_ _**u**_ _|_ [2] = 1. We
also note that some of these constraints can be removed

if the basis in which _**u**_ is expressed is itself limited to
certain symmetries as, for example, is the case for our
phase-only optimiser.


**Live experimental optimisation**
In our experimental optimisation routine, we aim to minimise the number of optimisation variables _N_ in order to
converge to a solution as rapidly as possible. We achieve
this by exploiting knowledge of the symmetries of target particles and the optical system itself. We mimic the
Bessel basis used in simulations by splitting our SLM
screen into _N_ evenly radially-spaced rings, and aim to
determine the relative phase that should be imparted to
light reflecting from each ring. In this geometry, use of
circularly-polarised light limits the search space to cylindrically symmetric fields – well matched to the spherically shaped target particles.
The phase of each ring is optimised as follows. At the
start of each iteration, the optimiser randomly selects
half of the _N_ rings, and adds a small phase change ∆ _φ_
to them. The particle’s CoM is then tracked for a time ∆ _t_
to accumulate enough data for evaluating the trap stiffness _**κ**_ +∆ _φ_ (using the Equipartition theorem [2]). Next,
∆ _φ_ is subtracted from the same set of rings, and _**κ**_ _−_ ∆ _φ_
is evaluated. We then also perform the stiffness evaluation on the initial phase configuration – this way we
avoid the optimiser getting stuck in a noise-induced false
‘high-stiffness’ configuration. From the three phase configurations the one with the best stiffness is selected – this
completes one iteration, and the process is then repeated.
The ‘best field’ within each iteration is determined as the


one that increases _κ_ _x,y_ and does not decrease _κ_ _z_ (or vice
versa), and we rely on the symmetries of the rings, the
spherical particle itself, and circularly polarised light to
ensure that _κ_ _y_ does not diverge significantly from _κ_ _x_ .
Substantial measurement times ∆ _t_ are required for
precise and accurate measurements of trap stiffness, due
to the stochastic nature of Brownian motion [77]. In
order not to wait too long per iteration, we use the
shortest time that still enables successful optimisation,
which means the convergence process is inherently noisy
as shown in Fig. 3(c). The phase step size ∆ _φ_ tested
at each iteration must be small enough to ensure that
any trial fields projected onto the particle will not eject
it from the trap and end the experiment. At the same
time, ∆ _φ_ needs to be large enough so that the change
in stiffness is detectable above the thermal noise, for the
chosen measurement time ∆ _t_ . Typical values in our experiments were ∆ _φ_ = _π/_ 10, _N_ = 30, and ∆ _t_ = 10 s. We
also avoid abrupt jumps in the phase profile displayed
on the SLM (which lead to higher loss in diffraction efficiency) by linearly interpolating the phase between the
_N_ rings.
Our live-optimisation algorithm is designed to be
relatively tolerant of noisy experimental measurements [64]. However, in comparison to the optimiser
used to pre-design optical traps, live optimisation has
a reduced search space, due to the need to maintain
trap stability at all steps throughout the optimisation
pathway. This constraint limits the enhancements that
live-optimisation can deliver when compared to the
pre-designed traps, even in noiseless conditions (see SI
§16).


**Holographic optical tweezers with 3D tracking**
Our holographic optical tweezers setup is schematically
detailed in Fig. 3(a). It is based on a modified version of the “cube” optical tweezers platform presented
in ref. [78]. A 1064 nm continuous-wave diode-pumped
solid-state laser (Laser Quantum: VentusIR, 3 W) is expanded to fill a liquid crystal spatial light modulator
(Boulder Nonlinear Systems: XY-series, 512 × 512 resolution), which is in turn re-imaged onto the back of a
1 _._ 3 NA 100 x oil-immersion objective (Olympus) using a
4 _f_ -imaging system. A sample slide holding a dilute suspension of silica micro-spheres (microParticles Gmbh) is
placed in the front focal plane of the objective, where
the micro-spheres can be manipulated using wavefrontshaped optical traps.
We implement stereoscopic vision for 3D particle tracking. The sample is back-illuminated with two red LED
sources, forming twin views of the sample from different
angles. The two images are collected by the same objective lens and later passed through two spatially adjacent
prisms, positioned in the Fourier plane of the sample,
to separate the two ‘eyes’ of the stereo-vision system.
Finally the two spatially separated views of the sam


8


ple are imaged side-by-side onto a high-speed camera
(Mikrotron, EoSens CL). 2D centre-of-symmetry based
real-time tracking in each image enables reconstruction
of 3D micro-sphere trajectories using parallax [32], with
nanometric axial precision [52] (see SI §21). The system
is operated using the LabVIEW based “Red Tweezers”
software [79], which is modified to incorporate stereovision 3D tracking. For this work we made further
changes to implement our custom live-optimisation routine.

The optical traps used in the experiments presented
here were generated using the first diffraction order from
the light shaped by the SLM. We found that using the
full NA of the objective lens resulted in higher levels of
aberration. To combat this, we reduce the NA of our
system from 1.3 to 1.13 by including a circular aperture
on the phase masks displayed on the SLM – thus only
light reflecting from within the aperture is transmitted
to the first diffraction order, cutting out light from the
edges of the SLM. This circular aperture was used for all
Gaussian and optimised trapping experiments to ensure
an identical NA in all cases.


**ACKNOWLEDGEMENTS**


DBP acknowledges the financial support from the European Research Council (Grant no. 804626), and the
Royal Academy of Engineering. UGB acknowledges financial support from EPSRC (EP/N509668/1). MH and
SR are supported by the Austrian Science Fund (FWF)
through project No. P32300, and acknowledge access to
the Vienna Scientific Cluster (VSC). JMT acknowledges
the Royal Society of Edinburgh (sabbatical grant). We
used the Scientific Colour Map suite [80, 81] for our figures; Fig. 1(d) was produced using the Matlab VOXview
function [82].


**CONTRIBUTIONS**


UGB, JMT and DBP conceived the idea for the
project, and developed it with all other authors. DBP
and JMT supervised the project. UGB led the development of the optimiser and performed all simulations, with
support from CS. MH and SR developed the theory of the
GWS operators and derived the gradients and Hessians
used in the optimisation. JMT derived the analytical
expressions for the differential of the scattering matrix.
GMG and CS built the optical setup, with support from
DBP and MJP. UGB and CS modified the experimental control software. CS performed the experiments and
data analysis with support from UGB and DBP. UGB,
CS, JMT and DBP wrote the manuscript with editorial
input from all other authors.


[1] Marag`o, O. M., Jones, P. H., Gucciardi, P. G., Volpe, G.
& Ferrari, A. C. Optical trapping and manipulation of
nanostructures. _Nature Nanotechnology_ **8**, 807 (2013).

[2] Jones, P. H., Marag`o, O. M. & Volpe, G. _Optical Tweez-_
_ers: Principles and Applications_ (Cambridge University
Press, 2015).

[3] Favre-Bulle, I. A., Stilgoe, A. B., Scott, E. K. &
Rubinsztein-Dunlop, H. Optical trapping in vivo: theory,
practice, and applications. _Nanophotonics_ **8**, 1023–1040
(2019).

[4] Bustamante, C. J., Chemla, Y. R., Liu, S. & Wang, M. D.
Optical tweezers in single-molecule biophysics. _Nature_
_Reviews Methods Primers_ **1**, 25 (2021).

[5] Ashkin, A., Dziedzic, J., Bjorkholm, J. & Chu, S. Observation of a single-beam gradient force optical trap for
dielectric particles. _Optics Letters_ **11**, 288–290 (1986).

[6] Block, S. M., Goldstein, L. S. & Schnapp, B. J. Bead
movement by single kinesin molecules studied with optical tweezers. _Nature_ **348**, 348–352 (1990).

[7] Heller, I., Hoekstra, T. P., King, G. A., Peterman, E. J.
& Wuite, G. J. Optical tweezers analysis of dna–protein
complexes. _Chemical Reviews_ **114**, 3087–3119 (2014).

[8] Grier, D. G. A revolution in optical manipulation. _Nature_
**424**, 810–816 (2003).

[9] B¯utait˙e, U. G. _et al._ Indirect optical trapping using light
driven micro-rotors for reconfigurable hydrodynamic manipulation. _Nature Communications_ **10**, 1215 (2019).

[10] B´erut, A. _et al._ Experimental verification of landauer’s
principle linking information and thermodynamics. _Na-_
_ture_ **483**, 187–189 (2012).

[11] Saha, T. K., Lucero, J. N., Ehrich, J., Sivak, D. A. &
Bechhoefer, J. Maximizing power and velocity of an information engine. _Proceedings of the National Academy_
_of Sciences_ **118**, e2023356118 (2021).

[12] Deli´c, U. _et al._ Cooling of a levitated nanoparticle to the
motional quantum ground state. _Science_ **367**, 892–895
(2020).

[13] Tebbenjohanns, F., Mattana, M. L., Rossi, M., Frimmer,
M. & Novotny, L. Quantum control of a nanoparticle
optically levitated in cryogenic free space. _Nature_ **595**,
378–382 (2021).

[14] Simpson, S. Inhomogeneous and anisotropic particles in
optical traps: Physical behaviour and applications. _Jour-_
_nal of Quantitative Spectroscopy and Radiative Transfer_
**146**, 81–99 (2014).

[15] Bl´azquez-Castro, A. Optical tweezers: Phototoxicity and
thermal stress in cells and biomolecules. _Micromachines_
**10**, 507 (2019).

[16] Peterman, E. J., Gittes, F. & Schmidt, C. F. Laserinduced heating in optical traps. _Biophysical Journal_ **84**,
1308–1316 (2003).

[17] Friese, M., Nieminen, T., Heckenberg, N. & RubinszteinDunlop, H. Optical alignment and spinning of lasertrapped microscopic particles. _Nature_ **394**, 348 (1998).

[18] Arlt, J. & Padgett, M. Generation of a beam with a
dark focus surrounded by regions of higher intensity: the
optical bottle beam. _Optics Letters_ **25**, 191–193 (2000).

[19] Friese, M., Rubinsztein-Dunlop, H., Gold, J., Hagberg, P.
& Hanstorp, D. Optically driven micromachine elements.
_Applied Physics Letters_ **78**, 547–549 (2001).

[20] Ladavac, K., Kasza, K. & Grier, D. G. Sorting meso


9


scopic objects with periodic potential landscapes: Optical fractionation. _Physical Review E_ **70**, 010901 (2004).

[21] Roichman, Y., Sun, B., Roichman, Y., Amato-Grill, J. &
Grier, D. G. Optical forces arising from phase gradients.
_Physical Review Letters_ **100**, 013602 (2008).

[22] Dholakia, K. & Ciˇzm´ar, T. Shaping the future of manip- [ˇ]
ulation. _Nature Photonics_ **5**, 335–342 (2011).

[23] Padgett, M. & Bowman, R. Tweezers with a twist. _Na-_
_ture Photonics_ **5**, 343 (2011).

[24] Brzobohat`y, O. _et al._ Experimental demonstration of
optical transport, sorting and self-arrangement using a
‘tractor beam’. _Nature Photonics_ **7**, 123–127 (2013).

[25] Woerdemann, M., Alpmann, C., Esseling, M. & Denz,
C. Advanced optical trapping by complex beam shaping.
_Laser & Photonics Reviews_ **7**, 839–854 (2013).

[26] Taylor, M. A., Waleed, M., Stilgoe, A. B., RubinszteinDunlop, H. & Bowen, W. P. Enhanced optical trapping via structured scattering. _Nature Photonics_ **9**, 669
(2015).

[27] Bezryadina, A. S., Preece, D. C., Chen, J. C. & Chen,
Z. Optical disassembly of cellular clusters by tunable
‘tug-of-war’ tweezers. _Light: Science & Applications_ **5**,
e16158–e16158 (2016).

[28] Stilgoe, A. B., Nieminen, T. A. & Rubinsztein-Dunlop,
H. Controlled transfer of transverse orbital angular momentum to optically trapped birefringent microparticles.
_Nature Photonics_ **16**, 346–351 (2022).

[29] Hu, Y. _et al._ Structured transverse orbital angular momentum probed by a levitated optomechanical sensor.
_arXiv preprint arXiv:2209.09759_ (2022).

[30] Friese, M., Rubinsztein-Dunlop, H., Heckenberg, N. &
Dearden, E. Determination of the force constant of a
single-beam gradient trap by measurement of backscattered light. _Applied Optics_ **35**, 7112–7116 (1996).

[31] Simpson, N., McGloin, D., Dholakia, K., Allen, L. &
Padgett, M. Optical tweezers with increased axial trapping efficiency. _Journal of Modern Optics_ **45**, 1943–1949
(1998).

[32] Bowman, R., Gibson, G. & Padgett, M. Particle tracking stereomicroscopy in optical tweezers: control of trap
shape. _Optics Express_ **18**, 11785–11790 (2010).

[33] Phillips, D. B. _et al._ Optimizing the optical trapping
stiffness of holographically trapped microrods using highspeed video tracking. _Journal of Optics_ **13**, 044023
(2011).

[34] McAlinden, N., Glass, D. G., Millington, O. R. & Wright,
A. J. Accurate position tracking of optically trapped live
cells. _Biomedical Optics Express_ **5**, 1026 (2014).

[35] Singh, B. K., Nagar, H., Roichman, Y. & Arie, A. Particle manipulation beyond the diffraction limit using structured super-oscillating light beams. _Light: Science &_
_Applications_ **6**, e17050–e17050 (2017).

[36] Mazilu, M., Baumgartl, J., Kosmeier, S. & Dholakia, K.
Optical eigenmodes; exploiting the quadratic nature of
the energy flux and of scattering interactions. _Optics_
_Express_ **19**, 933–945 (2011).

[37] Taylor, M. A. Optimizing phase to enhance optical trap
stiffness. _Scientific Reports_ **7**, 555 (2017).

[38] Agate, B., Brown, C., Sibbett, W. & Dholakia, K.
Femtosecond optical tweezers for in-situ control of twophoton fluorescence. _Optics Express_ **12**, 3011–3017
(2004).

[39] Ambichl, P. _et al._ Focusing inside disordered media with
the generalized wigner-smith operator. _Physical Review_


_Letters_ **119**, 033903 (2017).

[40] Horodynski, M. _et al._ Optimal wave fields for micromanipulation in complex scattering environments. _Nature_
_Photonics_ **14**, 149–153 (2020).

[41] Volpe, G. _et al._ Roadmap for optical tweezers 2023 (chapter 2). _Journal of Physics: Photonics_ (2023).

[42] Simpson, S. H. & Hanna, S. Thermal motion of a holographically trapped spm-like probe. _Nanotechnology_ **20**,
395710 (2009).

[43] Phillips, D. _et al._ An optically actuated surface scanning
probe. _Optics Express_ **20**, 29679 (2012).

[44] Phillips, D. B. _et al._ Force sensing with a shaped dielectric micro-tool. _EPL (Europhysics Letters)_ **99**, 58004
(2012).

[45] Waterman, P. C. Symmetry, unitarity, and geometry in
electromagnetic scattering. _Physical Review D_ **3**, 825
(1971).

[46] Nieminen, T. A. _et al._ Optical tweezers computational
toolbox. _Journal of Optics A: Pure and Applied Optics_
**9**, S196 (2007).

[47] Barton, J., Alexander, D. & Schaub, S. Theoretical determination of net radiation force and torque for a spherical
particle illuminated by a focused laser beam. _Journal of_
_Applied Physics_ **66**, 4594–4602 (1989).

[48] B¯utait˙e, U. G. _Enhanced optical tweezing: from hydrody-_
_namic micro-manipulation to optimised optical trapping_ .
Ph.D. thesis, University of Glasgow (2020).

[49] Wigner, E. P. Lower limit for the energy derivative of the
scattering phase shift. _Physical Review_ **98**, 145 (1955).

[50] Smith, F. T. Lifetime matrix in collision theory. _Physical_
_Review_ **118**, 349 (1960).

[51] Phillips, D. _et al._ Shape-induced force fields in optical
trapping. _Nature Photonics_ **8**, 400 (2014).

[52] Hay, R., Gibson, G., Lee, M., Padgett, M. & Phillips, D.
Four-directional stereo-microscopy for 3d particle tracking with real-time error evaluation. _Optics Express_ **22**,
18662–18667 (2014).

[53] Moser, S., Ritsch-Marte, M. & Thalhammer, G. Modelbased compensation of pixel crosstalk in liquid crystal
spatial light modulators. _Optics Express_ **27**, 25046–25063
(2019).

[54] Kupianskyi, H., Horsley, S. A. & Phillips, D. B. Highdimensional spatial mode sorting and optical circuit design using multi-plane light conversion. _APL Photonics_
**8**, 026101 (2023).

[55] Gu, M. Effect of apodization on axial resolution with
a high-aperture objective. In _Three-Dimensional Mi-_
_croscopy:_ _Image Acquisition and Processing III_, vol.
2655, 53–61 (SPIE, 1996).

[56] Sheppard, C. J. Aberrations in high aperture conventional and confocal imaging systems. _Applied Optics_ **27**,
4782–4786 (1988).

[57] He, C., Antonello, J. & Booth, M. J. Vectorial adaptive
optics. _arXiv preprint arXiv:2110.02606_ (2021).

[58] Iwaniuk, D., Rastogi, P. & Hack, E. Correcting spherical
aberrations induced by an unknown medium through determination of its refractive index and thickness. _Optics_
_Express_ **19**, 19407–19414 (2011).

[59] Ciˇzm´ar, T., Mazilu, M. & Dholakia, K. In situ wavefront [ˇ]
correction and its application to micromanipulation. _Na-_
_ture Photonics_ **4**, 388–394 (2010).

[60] Vellekoop, I. M. & Mosk, A. Focusing coherent light
through opaque strongly scattering media. _Optics Letters_
**32**, 2309–2311 (2007).



10


[61] Gigan, S. _et al._ Roadmap on wavefront shaping and deep
imaging in complex media. _Journal of Physics: Photonics_
**4**, 042501 (2022).

[62] Cao, H., Mosk, A. P. & Rotter, S. Shaping the propagation of light in complex media. _Nature Physics_ **18**,
994–1007 (2022).

[63] Mastiani, B. & Vellekoop, I. M. Noise-tolerant wavefront
shaping in a hadamard basis. _Optics Express_ **29**, 17534–
17541 (2021).

[64] Mididoddi, C. K., Sharp, C., del Hougne, P., Horsley,
S. A. & Phillips, D. B. Threading light through dynamic
complex media. _arXiv preprint arXiv:2301.04461_ (2023).

[65] Ashkin, A. Acceleration and trapping of particles by radiation pressure. _Physical Review Letters_ **24**, 156 (1970).

[66] Thalhammer, G., Steiger, R., Bernet, S. & Ritsch-Marte,
M. Optical macro-tweezers: trapping of highly motile
micro-organisms. _Journal of Optics_ **13**, 044024 (2011).

[67] Xiao, Y. _et al._ Efficient generation of optical bottle
beams. _Nanophotonics_ **10**, 2893–2901 (2021).

[68] Melo, B. _et al._ Optical trapping in a dark focus. _Physical_
_Review Applied_ **14**, 034069 (2020).

[69] Lee, Y. E., Miller, O. D., Reid, M. H., Johnson, S. G.
& Fang, N. X. Computational inverse design of nonintuitive illumination patterns to maximize optical force
or torque. _Optics Express_ **25**, 6757–6766 (2017).

[70] Kim, K. & Park, Y. Tomographic active optical trapping
of arbitrarily shaped objects by exploiting 3d refractive
index maps. _Nature Communications_ **8**, 1–8 (2017).

[71] Landenberger, B., Yatish & Rohrbach, A. Towards
non-blind optical tweezing by finding 3d refractive index changes through off-focus interferometric tracking.
_Nature Communications_ **12**, 6922 (2021).

[72] Hu, Y., Nieminen, T. A., Heckenberg, N. R. &
Rubinsztein-Dunlop, H. Antireflection coating for improved optical trapping. _Journal of Applied Physics_ **103**,
093119 (2008).

[73] Jannasch, A., Demir¨ors, A. F., Van Oostrum, P. D.,
Van Blaaderen, A. & Sch¨affer, E. Nanonewton optical force trap employing anti-reflection coated, highrefractive-index titania microspheres. _Nature Photonics_
**6**, 469–473 (2012).

[74] Piotrowski, J. _et al._ Simultaneous ground-state cooling of
two mechanical modes of a levitated nanoparticle. _Nature_
_Physics_ 1–5 (2023).

[75] Millen, J., Deesuwan, T., Barker, P. & Anders, J. Nanoscale temperature measurements using non-equilibrium brownian dynamics of a levitated
nanosphere. _Nature Nanotechnology_ **9**, 425–429 (2014).

[76] Melzer, J. E. & McLeod, E. Assembly of multicomponent
structures from hundreds of micron-scale building blocks
using optical tweezers. _Microsystems & Nanoengineering_
**7**, 45 (2021).

[77] P´erez Garc´ıa, L., Donlucas P´erez, J., Volpe, G., V. Arzola, A. & Volpe, G. High-performance reconstruction of
microscopic force fields from brownian trajectories. _Na-_
_ture Communications_ **9**, 5166 (2018).

[78] Gibson, G. _et al._ A compact holographic optical tweezers
instrument. _Review of Scientific Instruments_ **83**, 113107
(2012).

[79] Bowman, R. W. _et al._ Red tweezers: Fast, customisable hologram generation for optical tweezers. _Computer_
_Physics Communications_ **185**, 268–273 (2014).

[80] Crameri, F., Shephard, G. E. & Heron, P. J. The misuse
of colour in science communication. _Nature Communica-_


_tions_ **11**, 1–10 (2020).

[81] Crameri, F. Scientific colour maps. `[https://doi.org/](https://doi.org/10.5281/zenodo.5501399)`
`[10.5281/zenodo.5501399](https://doi.org/10.5281/zenodo.5501399)` (2021). Retrieved April 17,
2023.



11


[82] Lukas. Voxview. `[https://www.mathworks.com/](https://www.mathworks.com/matlabcentral/fileexchange/78745-voxview)`
`[matlabcentral/fileexchange/78745-voxview](https://www.mathworks.com/matlabcentral/fileexchange/78745-voxview)` (2021).
MATLAB Central File Exchange. Retrieved April 17,
2023.


