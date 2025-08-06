1


# Spiking Optical Flow for Event-based Sensors Using IBM’s TrueNorth Neurosynaptic System

Germain Haessig, Andrew Cassidy, Rodrigo Alvarez, Ryad Benosman and Garrick Orchard



_**Abstract**_ **—This paper describes a fully spike-based neural**
**network for optical flow estimation from Dynamic Vision Sensor**
**data. A low power embedded implementation of the method**
**which combines the Asynchronous Time-based Image Sensor with**
**IBM’s TrueNorth Neurosynaptic System is presented. The sensor**
**generates spikes with sub-millisecond resolution in response**
**to scene illumination changes. These spike are processed by**
**a spiking neural network running on TrueNorth with a 1**
**millisecond resolution to accurately determine the order and**
**time difference of spikes from neighbouring pixels, and therefore**
**infer the velocity. The spiking neural network is a variant of the**
**Barlow Levick method for optical flow estimation. The system**
**is evaluated on two recordings for which ground truth motion**
**is available, and achieves an Average Endpoint Error of 11% at**
**an estimated power budget of under 80mW for the sensor and**
**computation.**


_**Index Terms**_ **—Neuromorphic vision, Event-Based imaging,**
**Neuromorphic hardware, Optical flow, Spiking neural network.**


I. I NTRODUCTION
# E STIMATION of optical flow is a computationally inten- sive task. Modern artificial systems achieve ever higher

accuracy on the task at the expense of more complex algorithms
and more powerful computing hardware such as GPUs. On
the other hand, many biological systems are able to estimate
optical flow both effectively and power-efficiently. Examples
include insects such as bees and drosophilia, which rely heavily
on optical flow for navigation [1], but must estimate optical
flow under severe size, weight, and power constraints. While
the optical flow estimated by such insect may not rival modern
computer vision approaches in terms of accuracy, the estimated
flow is good enough for the insects to use in navigation, and
impressive considering the tight constraints under which the
estimates were generated.
In artificial systems, early optical flow estimation approaches
relied on methods such as velocity-tuned filters in the frequency
domain [2], [3], phase-based methods [4], gradient based
methods, and correlation based methods [5]. The accuracy
of these methods for optical flow estimation on sequences
of images has long since been surpassed by even more
computationally intensive methods which estimate flow at
multiple scales [6], and more recently by convolutional neural
networks [7], which are mostly running on power inneficient
GPUs or dedicated ASICs, which are less accurate, more


G. Haessig and R. Benosman are with the Vision and Natural Computation
team, Institut de la vision, Universite Pierre et Marie Curie, Paris, France
e-mail: germain.haessig@inserm.fr
A. Cassidy and R. Alvarez are with IBM Research, Austin, USA.
G. Orchard is with Temasek Laboratories and the Singapore Institute for
Neurotechnology at the National University of Singapore, Singapore.



general, but are more power efficient (PX4Flow [8], optical
mouse). Direction selective neurons are found as early as the
retina in frogs [9], cats [10], rabbits, primates, and many other
animals.

A key difference between optical flow estimation in biological and artificial systems lies in the format of the data
from which optical flow is extracted. Both approaches start
off with light from a scene focused on an image sensor, but
most artificial systems convert this light signal into a sequence
of static digital images from which optical flow must later be
estimated. The retina works on a different principle, transducing
the light signal into a continuous electrical signal, and later
into discrete spikes for communication to the lateral geniculate
nucleus and downstream visual cortex.

Not all artificial methods rely on static images though. Tanner
and Mead [11] introduced the first analog two dimensional
optical flow chip, extracting a global motion from a given scene
on dedicated hardware. Delbruck [12] also implemented such
a network in VLSI. More recently, with the new event-based
cameras, some spike based techniques have been proposed

[13], but they require a dedicated computer for processing. An
extensive review of motion estimation designs can be found in

[14].
Over the last decade, so-called silicon-retinae have matured
to a level where they are now publicly available (described later
in Section II-B ). These bio-inspired devices provide a spiking
output more similar to the biological retina. Recently many
papers have proposed different methods for processing data,
including for estimating optical flow. Benosman _et al._ [13]
proposed a plane fitting approach which estimates the motion
of sharp edges. Later, Barranco _et al._ [15] proposed a method
which also estimates flow at edges, but their method estimates
the magnitude of the spatial and temporal image gradients at
the edge and then relies on a gradient-based method for optical
flow estimation. Bardow _et al._ [16] apply a variational method
which simultaneously estimates both the image grayscale values
and optical flow from events. By enforcing spatial and temporal
smoothness constraints, their method generates optical flow
estimates even for image regions where no gradient information
is available.

Some optical flow estimation methods take bio-inspiration a
step further and make use of biologically inspired computation
using spiking neurons to extract optical flow. Examples include
Brosch _et al._ implementing a phase based method [17],
Conradt _et al._ implementing a Reichardt detector [18], and
Orchard _et al._ [19] who simulated a method relying on synaptic
delays.
In this paper we propose a Spiking Neural Network variant


Fig. 1: Working principle of the ATIS camera. (left) A
significant relative change of the luminance (programmable
threshold _n_ ) generates an ON (respectively OFF) event when
there is an increase (resp. decrease) in luminosity. (right)
Snapshot of events over 100 ms for a car passing in front
of the camera. White dots represents ON events, black ones
OFF events.


of the Barlow & Levick model [10], using a silicon retina
coupled with IBM’s TrueNorth Neurosynaptic System.
The method exploits precise spike timing provided by
the silicon retina to reliably extract motion direction and
amplitude from a scene in real-time. Such methods promise
to allow for low power visual motion estimation in real-time.
TrueNorth is estimated to consume 70 mW and the silicon

retina consumes approximately 10 mW (chip only, omitting
FPGA for communication, which can be removed for dedicated
applications). This setup can then easily be used in embedded
devices such as drones or autonomous driving.
Section II introduces both the model, IBM’s TrueNorth
Neurosynaptic System, and the silicon retina. Details of the
model implementation are given in Section III. Section IV
describes how the model was tested, and results of testing are
described in Section V, followed by discussion in Section VI.


II. B ACKGROUND


_A. Direction Sensitive (DS) Unit_

The basis of the network, introduced in [20], is described
in Fig. 2. The original model, inspired by the neural circuitry
found in the rabbit’s retina by Barlow and Levick [10] is
based on inhibition-based direction-sensitive units, combined

in motion detectors.

Fig. 2 shows a simplified Direction Selective (DS) neuron
which responds (spikes) to the detection of motion in its
preferred direction (rightward). The DS neuron (gray) receives
inputs from two neighbouring ATIS pixels (bipolar cells). Each
ATIS pixel (orange and blue) will generate an output spike
when stimulated by the passing of an edge. For motion in the
preferred direction (rightward), the edge will pass over the
orange pixel first, and the blue pixel second.
When the edge passes over the orange pixel, a spike is
generated and the DS neuron is excited. The excitatory input
triggers a burst of spikes from the DS neuron. The burst
continues until the edge passes over the blue pixel, at which
point the blue pixel will generate an output spike which inhibits
the DS neuron, causing the spike burst to end. The time-length



2


Preferred direction


Exc


Inh


Out


Null direction


Exc


Inh


Fig. 2: Direction Sensitive (DS) unit. A stimulus from left
to right first excite (yellow cell) the output (gray), which is
self-excitatory until it gets an strong inhibitory input (blue cell),
as a movement in the other direction (right to left) doesn’t
produce any output. Thus, this unit is directive to a specified
direction. More, the timing between the beginning and the
end of the output spiking give an information of the (inverse)
velocity. Inspired by [20].


of the spike burst encodes the time taken for the edge to
pass from the orange pixel to the blue pixel, thus providing
information on the edge velocity in the preferred direction.
For motion in the opposite direction (leftward) the inhibition
from the blue pixel will arrive before the excitation from the
orange pixel. Due to the initial inhibition, the later excitation
from the orange pixel is not sufficient to drive the DS neuron
membrane potential above threshold, and thus the DS neuron
does not spike in response to leftward motion.
The full direction is obtained with a combination of four

single DS units, as shown in Fig. 3.
In implementation, there is a possibility of receiving an
isolated noise spike from the orange pixel, which would
cause the DS neuron to begin bursting, and continue bursting
indefinitely. To handle this case, a delayed copy of the spikes
from the orange pixel are used to inhibit the DS neuron, thus
limiting the maximum burst length to the length of delay used.


_B. Event-based Sensor_


Conventional image sensors sample the visual scene at fixed
temporal periods (framerate). All pixels acquire light in a
synchronous fashion by integrating photons over a fixed timeperiod. When observing a dynamic scene, this framerate, no
matter its value, will always be wrong because there is no
relation whatsoever between the temporal dynamics of the
scene and the acquisition period. This leads to simultaneous
over-sampling and under-sampling of different parts of the
scene, motion blur for moving objects, and data redundancy
for static background.


3






|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|
|---|---|---|---|---|---|---|---|---|---|---|---|---|
||||||||||||||
||||||||||||||
|||||||~~y~~|~~a~~|~~ti~~|~~c grid~~||||
||||||||||||||
||||||||||||||
||||||||||||||
||||||||||||||
||||||||||||||





Neurons













Fig. 3: Assembly of the 4 DS units (North, South, West,
East). The direction of the movement is gathered by taking
in consideration, for each pixel, a vertical and horizontal
component. Inspired by [20].


Event-based sensors [21], also known as silicon retinae, are
an alternative to fixed-frequency imaging devices. In these
devices, a time-varying signal is sampled on its amplitude-axis
instead of time-axis, leading to a non-uniform sampling rate
that matches the temporal dynamics of the signal, as shown
on Fig. 1. The Asynchronous Time-based Image Sensor (ATIS

[22]) is an QVGA array of asynchronous independent pixels,
each combining a change detection unit and an absolute gray
level measurement unit. Each time a pixel detects a significant
change in luminance in its field of view, an event is generated.
Each event can be represented as a triplet _ev_ _i_ = ( **x** _i_ _, t_ _i_ _, p_ _i_ ), _ev_ _i_
being the _i_ _−_ _th_ event, where **x** _i_ is the event spatial coordinates,
_t_ _i_ its timestamp and _p_ _i_ its polarity, indicating if the change is
an increase or decrease in luminance. In this work, only the
change detection unit is used.


_C. The TrueNorth Environment_


A TrueNorth Chip [23] consists of a network of 64 _×_ 64=4096
neurosynaptic cores with programmable connectivity, synapses,
and neuron parameters. Connectivity between neurons follows
a block-wise scheme. Each core has 256 input axons, with
programmable connectivity to any of the 256 neurons in that
core. Each neuron’s output can be routed to a single axon
anywhere on the chip. All communications to, from, and within
chip are performed asynchronously [24].
Each TrueNorth neurosynaptic core is made of 256 axons,
256 _×_ 256 synapse crossbar and 256 neurons (Fig. 4 A). In this
paper, the NS1e board was used, containing 4096 cores, 1 _M_ [+]

neurons, 268 _M_ [+] synapses, embedded in a board with a Zynq
FPGA containing an ARM-core (Fig. 4 B).



(a) (b)


Fig. 4: a) The TrueNorth topology. Each neurosynaptic core
has 256 axons, 256 _×_ 256 synapse crossbar and 256 neurons.
Information flows from axons to neurons gated by binary
synapses, where each axon fans out, in parallel, to all neurons
thus achieving a 256-fold reduction in communication volume
compared to a point-to-point approach. Network operation
is governed by a discrete time step. In a time step, if the
synapse value for a particular axon-neuron pair is non-zero
and the axon is active, then the neuron updates its state by the
synaptic weight corresponding to the axon type. Next, each
neuron applies a leak, and any neuron whose state exceeds its
threshold fires a spike [25]. b) IBM’s NS1e board (4096 cores,
1 Million neurons and 256 Million synapses) and ATIS sensor
with native link used for this paper.



III. I MPLEMENTATION

TrueNorth implementation of the model was achieved by
carefully configuring a single tile-able TrueNorth core, thanks
to the tools presented in [26], to handle a small local region of
the input space, and then tiling enough copies of these cores
to cover the full input image.
Within each core, neurons are divided into three main
modules, shown in different colors in Fig. 5. The first module
(red) receives input spikes from ATIS and generates a copy of
these spikes which can be used for further processing by the
other two modules. The second module (blue) implements the
delay required to generate the delayed inhibition for the DS
neurons. The third module (green) implements the DS neurons.
Each module is described further below.


_A. Input Module_

The input stage provides a copy of the input spikes which
serve as inputs to the DS neuron module and delay module.
The input stage is also used to enforce a refractory period
which limits the minimum allowable time between two input
spikes from the same pixel by blocking the second spike if it
falls within _τ_ _r_ of the first.
A refractory period of _τ_ _r_ (ms) is implemented using a
_refractory_ neuron model (see Table I). When at rest state
(membrane potential of zero), the neuron should fire an output
spike as soon as an input spike is received. This is achieved
by enforcing
_w_ _e_ + _l ≥_ Θ (1)


where _w_ _e_ is the excitatory synaptic weight, _l_ is the leak, and
Θ is the neuron threshold.


|West|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|Col17|Col18|Col19|Col20|Col21|Col22|Col23|Col24|Col25|Col26|Col27|Col28|Col29|Col30|Col31|Col32|Col33|Col34|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|̀x̀y  ̀x  ̀y<br>̀x̀y<br>TIS<br>̀x̀y  ̀x  ̀y<br>**Refractory**<br>**Delay**<br>DS<br>̀x̀y  ̀x  ̀y<br>4̀x̀y<br>̀x̀y  ̀x  ̀y<br>orth<br>est<br>orth<br>est<br>South<br>East<br>South<br>East<br>DS output<br>~~**raw** ~~~~**signal**~~<br>~~**ﬁlte**r~~~~**ed** s~~~~**ignal**~~<br>~~**delayed** ~~~~**signal**~~<br>Neurons||||||||||||||||||||||||||||||||||
|̀x̀y  ̀x  ̀y<br>̀x̀y<br>TIS<br>̀x̀y  ̀x  ̀y<br>**Refractory**<br>**Delay**<br>DS<br>̀x̀y  ̀x  ̀y<br>4̀x̀y<br>̀x̀y  ̀x  ̀y<br>orth<br>est<br>orth<br>est<br>South<br>East<br>South<br>East<br>DS output<br>~~**raw** ~~~~**signal**~~<br>~~**ﬁlte**r~~~~**ed** s~~~~**ignal**~~<br>~~**delayed** ~~~~**signal**~~<br>Neurons||||||||||||||||||||||||||||||||||
|̀x̀y  ̀x  ̀y<br>̀x̀y<br>TIS<br>̀x̀y  ̀x  ̀y<br>**Refractory**<br>**Delay**<br>DS<br>̀x̀y  ̀x  ̀y<br>4̀x̀y<br>̀x̀y  ̀x  ̀y<br>orth<br>est<br>orth<br>est<br>South<br>East<br>South<br>East<br>DS output<br>~~**raw** ~~~~**signal**~~<br>~~**ﬁlte**r~~~~**ed** s~~~~**ignal**~~<br>~~**delayed** ~~~~**signal**~~<br>Neurons||||||||||||||||||||||||||||||||||
|̀x̀y  ̀x  ̀y<br>̀x̀y<br>TIS<br>̀x̀y  ̀x  ̀y<br>**Refractory**<br>**Delay**<br>DS<br>̀x̀y  ̀x  ̀y<br>4̀x̀y<br>̀x̀y  ̀x  ̀y<br>orth<br>est<br>orth<br>est<br>South<br>East<br>South<br>East<br>DS output<br>~~**raw** ~~~~**signal**~~<br>~~**ﬁlte**r~~~~**ed** s~~~~**ignal**~~<br>~~**delayed** ~~~~**signal**~~<br>Neurons||||||||||||||||||||||||||||||||||
|̀x̀y  ̀x  ̀y<br>̀x̀y<br>TIS<br>̀x̀y  ̀x  ̀y<br>**Refractory**<br>**Delay**<br>DS<br>̀x̀y  ̀x  ̀y<br>4̀x̀y<br>̀x̀y  ̀x  ̀y<br>orth<br>est<br>orth<br>est<br>South<br>East<br>South<br>East<br>DS output<br>~~**raw** ~~~~**signal**~~<br>~~**ﬁlte**r~~~~**ed** s~~~~**ignal**~~<br>~~**delayed** ~~~~**signal**~~<br>Neurons|||||||||||||||||||||||~~**la**~~|~~**y**~~|~~**d**~~|~~**si**~~|~~**g**~~|~~**a**~~|~~**l**~~|||||
|̀x̀y  ̀x  ̀y<br>̀x̀y<br>TIS<br>̀x̀y  ̀x  ̀y<br>**Refractory**<br>**Delay**<br>DS<br>̀x̀y  ̀x  ̀y<br>4̀x̀y<br>̀x̀y  ̀x  ̀y<br>orth<br>est<br>orth<br>est<br>South<br>East<br>South<br>East<br>DS output<br>~~**raw** ~~~~**signal**~~<br>~~**ﬁlte**r~~~~**ed** s~~~~**ignal**~~<br>~~**delayed** ~~~~**signal**~~<br>Neurons||||||||||||||||||||||||||||||||||
|̀x̀y  ̀x  ̀y<br>̀x̀y<br>TIS<br>̀x̀y  ̀x  ̀y<br>**Refractory**<br>**Delay**<br>DS<br>̀x̀y  ̀x  ̀y<br>4̀x̀y<br>̀x̀y  ̀x  ̀y<br>orth<br>est<br>orth<br>est<br>South<br>East<br>South<br>East<br>DS output<br>~~**raw** ~~~~**signal**~~<br>~~**ﬁlte**r~~~~**ed** s~~~~**ignal**~~<br>~~**delayed** ~~~~**signal**~~<br>Neurons||||||||||||||||||||||||||||||||||
|̀x̀y  ̀x  ̀y<br>̀x̀y<br>TIS<br>̀x̀y  ̀x  ̀y<br>**Refractory**<br>**Delay**<br>DS<br>̀x̀y  ̀x  ̀y<br>4̀x̀y<br>̀x̀y  ̀x  ̀y<br>orth<br>est<br>orth<br>est<br>South<br>East<br>South<br>East<br>DS output<br>~~**raw** ~~~~**signal**~~<br>~~**ﬁlte**r~~~~**ed** s~~~~**ignal**~~<br>~~**delayed** ~~~~**signal**~~<br>Neurons||||||||||||||||||||||||||||||||||
|̀x̀y  ̀x  ̀y<br>̀x̀y<br>TIS<br>̀x̀y  ̀x  ̀y<br>**Refractory**<br>**Delay**<br>DS<br>̀x̀y  ̀x  ̀y<br>4̀x̀y<br>̀x̀y  ̀x  ̀y<br>orth<br>est<br>orth<br>est<br>South<br>East<br>South<br>East<br>DS output<br>~~**raw** ~~~~**signal**~~<br>~~**ﬁlte**r~~~~**ed** s~~~~**ignal**~~<br>~~**delayed** ~~~~**signal**~~<br>Neurons||||||||||||||||||||||||||||||||||
|̀x̀y  ̀x  ̀y<br>̀x̀y<br>TIS<br>̀x̀y  ̀x  ̀y<br>**Refractory**<br>**Delay**<br>DS<br>̀x̀y  ̀x  ̀y<br>4̀x̀y<br>̀x̀y  ̀x  ̀y<br>orth<br>est<br>orth<br>est<br>South<br>East<br>South<br>East<br>DS output<br>~~**raw** ~~~~**signal**~~<br>~~**ﬁlte**r~~~~**ed** s~~~~**ignal**~~<br>~~**delayed** ~~~~**signal**~~<br>Neurons||||||||||||||||||||||||||||||||||
|̀x̀y  ̀x  ̀y<br>̀x̀y<br>TIS<br>̀x̀y  ̀x  ̀y<br>**Refractory**<br>**Delay**<br>DS<br>̀x̀y  ̀x  ̀y<br>4̀x̀y<br>̀x̀y  ̀x  ̀y<br>orth<br>est<br>orth<br>est<br>South<br>East<br>South<br>East<br>DS output<br>~~**raw** ~~~~**signal**~~<br>~~**ﬁlte**r~~~~**ed** s~~~~**ignal**~~<br>~~**delayed** ~~~~**signal**~~<br>Neurons||||||||||||||||||||||||||||||||||
|̀x̀y  ̀x  ̀y<br>̀x̀y<br>TIS<br>̀x̀y  ̀x  ̀y<br>**Refractory**<br>**Delay**<br>DS<br>̀x̀y  ̀x  ̀y<br>4̀x̀y<br>̀x̀y  ̀x  ̀y<br>orth<br>est<br>orth<br>est<br>South<br>East<br>South<br>East<br>DS output<br>~~**raw** ~~~~**signal**~~<br>~~**ﬁlte**r~~~~**ed** s~~~~**ignal**~~<br>~~**delayed** ~~~~**signal**~~<br>Neurons||||||||||||||||||||||||||||||||||
|̀x̀y  ̀x  ̀y<br>̀x̀y<br>TIS<br>̀x̀y  ̀x  ̀y<br>**Refractory**<br>**Delay**<br>DS<br>̀x̀y  ̀x  ̀y<br>4̀x̀y<br>̀x̀y  ̀x  ̀y<br>orth<br>est<br>orth<br>est<br>South<br>East<br>South<br>East<br>DS output<br>~~**raw** ~~~~**signal**~~<br>~~**ﬁlte**r~~~~**ed** s~~~~**ignal**~~<br>~~**delayed** ~~~~**signal**~~<br>Neurons|||||||||||||||||~~**ﬁ**~~|~~**lt**~~|~~r~~|~~**d**~~|~~ s~~|~~**g**~~|~~**na**~~|~~**l**~~||||||||||
|̀x̀y  ̀x  ̀y<br>̀x̀y<br>TIS<br>̀x̀y  ̀x  ̀y<br>**Refractory**<br>**Delay**<br>DS<br>̀x̀y  ̀x  ̀y<br>4̀x̀y<br>̀x̀y  ̀x  ̀y<br>orth<br>est<br>orth<br>est<br>South<br>East<br>South<br>East<br>DS output<br>~~**raw** ~~~~**signal**~~<br>~~**ﬁlte**r~~~~**ed** s~~~~**ignal**~~<br>~~**delayed** ~~~~**signal**~~<br>Neurons||||||||||||||||||||||||||||||||||
|̀x̀y  ̀x  ̀y<br>̀x̀y<br>TIS<br>̀x̀y  ̀x  ̀y<br>**Refractory**<br>**Delay**<br>DS<br>̀x̀y  ̀x  ̀y<br>4̀x̀y<br>̀x̀y  ̀x  ̀y<br>orth<br>est<br>orth<br>est<br>South<br>East<br>South<br>East<br>DS output<br>~~**raw** ~~~~**signal**~~<br>~~**ﬁlte**r~~~~**ed** s~~~~**ignal**~~<br>~~**delayed** ~~~~**signal**~~<br>Neurons||||||||||||||||||||||||||||||||||
|̀x̀y  ̀x  ̀y<br>̀x̀y<br>TIS<br>̀x̀y  ̀x  ̀y<br>**Refractory**<br>**Delay**<br>DS<br>̀x̀y  ̀x  ̀y<br>4̀x̀y<br>̀x̀y  ̀x  ̀y<br>orth<br>est<br>orth<br>est<br>South<br>East<br>South<br>East<br>DS output<br>~~**raw** ~~~~**signal**~~<br>~~**ﬁlte**r~~~~**ed** s~~~~**ignal**~~<br>~~**delayed** ~~~~**signal**~~<br>Neurons||||||||||||||||||||||||||||||||||
|̀x̀y  ̀x  ̀y<br>̀x̀y<br>TIS<br>̀x̀y  ̀x  ̀y<br>**Refractory**<br>**Delay**<br>DS<br>̀x̀y  ̀x  ̀y<br>4̀x̀y<br>̀x̀y  ̀x  ̀y<br>orth<br>est<br>orth<br>est<br>South<br>East<br>South<br>East<br>DS output<br>~~**raw** ~~~~**signal**~~<br>~~**ﬁlte**r~~~~**ed** s~~~~**ignal**~~<br>~~**delayed** ~~~~**signal**~~<br>Neurons||||||||||||||||||||||||||||||||||
|̀x̀y  ̀x  ̀y<br>̀x̀y<br>TIS<br>̀x̀y  ̀x  ̀y<br>**Refractory**<br>**Delay**<br>DS<br>̀x̀y  ̀x  ̀y<br>4̀x̀y<br>̀x̀y  ̀x  ̀y<br>orth<br>est<br>orth<br>est<br>South<br>East<br>South<br>East<br>DS output<br>~~**raw** ~~~~**signal**~~<br>~~**ﬁlte**r~~~~**ed** s~~~~**ignal**~~<br>~~**delayed** ~~~~**signal**~~<br>Neurons||||||||||||||||||||||||||||||||||
|̀x̀y  ̀x  ̀y<br>̀x̀y<br>TIS<br>̀x̀y  ̀x  ̀y<br>**Refractory**<br>**Delay**<br>DS<br>̀x̀y  ̀x  ̀y<br>4̀x̀y<br>̀x̀y  ̀x  ̀y<br>orth<br>est<br>orth<br>est<br>South<br>East<br>South<br>East<br>DS output<br>~~**raw** ~~~~**signal**~~<br>~~**ﬁlte**r~~~~**ed** s~~~~**ignal**~~<br>~~**delayed** ~~~~**signal**~~<br>Neurons||~~**ra**~~|~~**w**~~|~~**si**~~|~~**g**~~|~~**a**~~|~~**l**~~|||||||||||||||||||||||||||
|̀x̀y  ̀x  ̀y<br>̀x̀y<br>TIS<br>̀x̀y  ̀x  ̀y<br>**Refractory**<br>**Delay**<br>DS<br>̀x̀y  ̀x  ̀y<br>4̀x̀y<br>̀x̀y  ̀x  ̀y<br>orth<br>est<br>orth<br>est<br>South<br>East<br>South<br>East<br>DS output<br>~~**raw** ~~~~**signal**~~<br>~~**ﬁlte**r~~~~**ed** s~~~~**ignal**~~<br>~~**delayed** ~~~~**signal**~~<br>Neurons||||||||||||||||||||||||||||||||||
|̀x̀y  ̀x  ̀y<br>̀x̀y<br>TIS<br>̀x̀y  ̀x  ̀y<br>**Refractory**<br>**Delay**<br>DS<br>̀x̀y  ̀x  ̀y<br>4̀x̀y<br>̀x̀y  ̀x  ̀y<br>orth<br>est<br>orth<br>est<br>South<br>East<br>South<br>East<br>DS output<br>~~**raw** ~~~~**signal**~~<br>~~**ﬁlte**r~~~~**ed** s~~~~**ignal**~~<br>~~**delayed** ~~~~**signal**~~<br>Neurons|||||||||**Delay**|**Delay**|**Delay**|**Delay**|**Delay**|**Delay**|**Delay**|**Delay**|**Delay**|**Delay**|**Delay**|**Delay**|**Delay**|**Delay**|**Delay**|**Delay**|**Delay**|**Delay**|**Delay**|**Delay**|**Delay**|**Delay**|**Delay**|**Delay**|**Delay**|


Fig. 5: Arrangement of a TrueNorth core implementing the
motion model. Refractory (red), Delay (Blue), and DS (green)
neurons are shown horizontally along the bottom of the core.
Input axons are shown vertically on the left of the core. Text
labels indicate the direction inputs are arriving from and outputs
are routed to. The number of neurons (horizontal axis) and
axons (vertical axis) are explicitly indicated for each part of
the model. Shaded regions indicate areas where connections
(synapses) exist between axons on the left and neurons at the
bottom.


After spiking, the neuron resets to a large negative voltage
and slowly leaks back to zero, thus implementing a refractory
period. The desired refractory period is achieved by setting the
reset and leak values such that



_Vτ_ _rr_ = _≈ −_ _[V]_ _l_ _[r]_ (2 _[n]_ _−_ 1) _,_ _n ∈_ N (2)



where _τ_ _r_ is the desired refractory period, and _V_ _r_ is the
reset potential, which can only take on limited values due
to constraints of the chip.
Input spikes received while the neuron potential is leaking
towards zero will not cause an output spike, but they will
shorten the refractory period. The actual refractory period
achieved, _τ_ _r_ _[′]_ [, is given by:]



_τ_ _r_ _[′]_ = _[V]_ _[r]_ [+] _l_ _[w]_ _[e]_ _[s]_



(3)



4


from one of the four neighbouring pixels. Thus, the spikes
from some pixels serve as input to neighbouring DS neurons
which reside on different cores. The input stage takes care of
generating copies of the spikes from these pixels and routing
them to the neighbouring cores.
Each core only sends spikes to its neighbouring cores lying

i to the South and East, and each core receives input spikes from

its neighbouring cores in the North and West.
The number of neurons required by the input module is
therefore


_N_ _in_ (∆ _x,_ ∆ _y_ ) = ∆ _x_ ∆ _y_ + ∆ _x_ + ∆ _y,_ (4)


where ∆ _x_ and ∆ _y_ specify the pixel size of the image region
in _x_ and _y_ direction processed by a single core.
The input module implementing refraction is shown in red
in Fig. 5.


_B. Delay Module_


The delay module implements the delay required by the
delayed DS neuron inhibitory input. Delays of _τ_ _d_ milliseconds
are implemented using the _Delay_ neuron model of Table I.
When at rest (zero membrane potential), then neuron will
remain at rest until an input spike is received. An input spike
will push the membrane potential above zero, and once above
zero the neuron membrane potential will leak towards a positive
threshold. The delay is implemented by the time taken to leak
to the positive threshold. Once the threshold is reached, an
output spike is emitted, and the neuron will be reset back to
the rest state.

A disadvantage of the second approach is that if two input
spikes arrive from the same pixel at times _t_ 1 and _t_ 2 such
that _t_ 2 _−_ _t_ 1 _< τ_ _d_, only a single delayed output spike will be
generated, and the output spike will be generated with delay
_τ_ _d_ _−_ 1 millseconds after _t_ 1 . To avoid such complications, we
use the refractory period from the input stage to limit the
probability of having two spikes occur close together. More
specifically, we choose _τ_ _r_ such that _τ_ _r_ _> τ_ _d_ .
All input spikes from the region covered by the core must be
delayed, and copies of the delayed spikes at the South and East
boundaries must be generated for neighbouring cores. Thus
the total number of neurons required for the delay module,
_N_ _delay_ (∆ _x,_ ∆ _y_ ), is


_N_ _delay_ (∆ _x,_ ∆ _y_ ) = _N_ _in_ (∆ _x,_ ∆ _y_ ) (5)
= ∆ _x_ ∆ _y_ + ∆ _x_ + ∆ _y._


The delay module (blue in Fig. 5) receives inputs from
the refractory input module (red), as well as input from the
refractory input modules of the cores to the North and West.
The delay module generates outputs which feed back to the
same core, as well as output for use in processing of the cores
to the South and East.


_C. DS Module_


The DS module holds the DS neurons. The parameters for
each neuron are shown in Table I. There are four DS neurons



= _τ_ _r_ + _[w]_ _l_ _[e]_ _[s]_



where _s_ is the number of spikes received during the refractory
period _τ_ _r_ _[′]_ [. To ensure that the achieved refractory period] _[ τ]_ _[ ′]_ _r_ [is]
as close as possible to the desired refractory period, _τ_ _r_, the
term _w_ _e_ _s/l_ must be minimized. The minimum value which
still satisfies constraint (1) occurs when _l_ = 254, _w_ _e_ = 255.
Connectivity on TrueNorth is bound by certain constraints,
one of which is that a spike can only be routed to one core.
This constraint can be overcome by implementing multiple
identical neurons on the same core. Each neuron will then

generate an identical output, thereby providing multiple copies,
each of which can be routed to different cores.

In the case of our TrueNorth model, there are four co-located
DS neurons at every pixel location, and they each require input


TABLE I: Neuron parameters

|Parameter|Symbol|Refractory|DS neuron|Delay|
|---|---|---|---|---|
|excitatory weight (mV)|_we_|255|150|1|
|inhibitory weight (mV)|_wi_|0|50|0|
|threshold (mV)|Θ|1|125|_τd_|
|leak (mV/ms)|_l_|_−_254|_−_1|1|
|reset potential (mV)|_Vr_|_−τr_|127|0|
|negative ﬂoor (mV)|_β_|_−τr_|_−_50|0|



per image location, so a core covering an image region of size
∆ _x_ by ∆ _y_ pixels will require


_N_ _DS_ (∆ _x,_ ∆ _y_ ) = 4∆ _x_ ∆ _y_ (6)


neurons.

The DS neurons are shown in green in Fig. 5 and receive
input from both the input refractory module, and the delay
module of the current core, as well as from the cores to the

North and West.


_D. Parameters_


TrueNorth neurons are a variant of linear leaky integrate and
fire model with 23 tunable parameters, as mentioned in [25].
Table I contains the neuron parameters for each population.
The total number of neurons _N_ [�] required by a core is


_N_ [�] (∆ _x,_ ∆ _y_ ) = _N_ _in_ (∆ _x,_ ∆ _y_ ) + _N_ _delay_ (∆ _x,_ ∆ _y_ )
+ _N_ _DS_ (∆ _x,_ ∆ _y_ )


= 6∆ _x_ ∆ _y_ + 2∆ _x_ + 2∆ _y_


_N_ [�] (∆ _x,_ ∆ _y_ ) _≤_ 256 _._
(7)
The values ∆ _X_ = 6 and ∆ _Y_ = 6 maximize the image area
processed by the core, subject to the constraint that the core
only has 256 neurons. The number of axons used is less than
the number of neurons, so neurons are the limiting factor.
285 identity cores are used to relay the ATIS input to the
motion model (see Section III-G ). For the motion model to
cover the 304 _×_ 240 pixel input image requires another 304 _/_ 6 _×_
240 _/_ 6 _≈_ 51 _×_ 40 = 2040 cores. In total the TrueNorth model
uses 2040 + 285 = 2325 cores to compute motion at all
locations in the input image space. 240 neurons are used
per core (a usage of 256 neurons per core is achievable if
∆ _X_ = 18 and ∆ _Y_ = 2, but each core would still only be
processing 36 pixels, and thus such an arrangement is less
efficient).


_E. Interpreting the Result_


To interpret the output spikes from the network at a particular
pixel location, the outputs of all four of the DS neurons
located at the pixel are combined. The same input spike will
excite all four DS neurons, so they should all start bursting
simultaneously (unless they are already inhibited). We use the
notation _t_ _x_ + to denote the length of the burst from the neuron



5


sensitive to motion in the positive x-direction. The velocity
can then be calculated using



where _v_ _x_ and _v_ _y_ indicate the component of velocity in the _x_
and _y_ directions respectively, in units of pixels per millisecond.


_F. Self excitatory state_


The output neuron of the DS unit should be self-excitatory
until it receives a strong inhibitory spike. This behavior was
achieved by setting the reset potential to be higher than the
threshold ( _α_ _j_ ). Then, when the membrane potential crosses
once the threshold, the cell enters a self-excitatory state until
a strong inhibition link is received.
Sometimes, due to noise, the inhibitory spike can be missing.
To prevent a cell to spike indefinitely, and second strong
inhibition spike is generated and delayed (typically 100ms) as
the excitation spike is generated.


_G. ATIS-TrueNorth link_

The ATIS and TrueNorth chips both use variants of the
Address Event-Representation (AER) protocol [27]. However,
the two are not directly compatible, so the Opal Kelly
XEM6010 board with Xilinx Spartan 6 FPGA which powers
and configures ATIS is also used to convert the ATIS AER
signals to TrueNorth AER signals.
The ATIS AER data consists of an absolute pixel address
and a polarity, all of which are communicated in parallel when
the AER request line is active.
The TrueNorth AER data consists of a relative core address,
an axon address, and a 4 bit target time. The data is communicated in two phases, with half the bits being communicated
in parallel during each phase.
The TrueNorth reset and 1kHz clock tick signals are shared
with the Opal Kelly board so that it can keep track of the state
of TrueNorth’s internal 4 bit time. All events are communicated

to TrueNorth with a target time 2ms later than the current time.
A one to one mapping from ATIS pixels to TrueNorth
neurons is generated such that each TrueNorth core accepts
events from a 16 _×_ 16 pixel region, with polarity being ignored.
An array of 19 _×_ 15 = 285 identity cores is instantiated at the
physical core locations targetted by the ATIS interface. These
identity cores generate a copy of the spikes they receive, which
can then be routed to the rest of the TrueNorth model.

This interface arrangement uses an extra 285 cores, but
allows the model to be rapidly changed by only reconfiguring
TrueNorth, instead of having to reprogram the ATIS FPGA
to target different cores and neurons for different TrueNorth
models.


IV. T ESTING


_A. Sources of Visual Data_


Two sources of visual data are used in this work: a recording
of a black pipe rotating in front of a white background,



_t_ _x_ = _t_ _x_ + _−_ _t_ _x_ _−_
_t_ _y_ = _t_ _y_ + _−_ _t_ _y_ _−_
_v_ _x_ = _t_ _x_ _/_ ( _t_ [2] _x_ [+] _[ t]_ [2] _y_ [)]
_v_ _y_ = _t_ _y_ _/_ ( _t_ [2] _x_ [+] _[ t]_ [2] _y_ [)]



(8)


using





6


(9)





_±_ _w_


_l_



�







_Speed_ ( _l_ ) = _|l|ω_ _t_


_l_ _∈_ [ _−_ 150 _,_ 150]
_t_ _∈_ [0 _,_ _|ωπ_ _t_ _|_ []]
_ω_ _t_ = 2 _._ 21 _rad/s_



Fig. 6: The two recordings used in this paper. (a) and (b)
show images of a rotating pipe and spiral respectively from the
sensor’s viewpoint. The direction of rotation is shown by the
green arrows inset. (c) and (d) show 10ms each of the pipe and
spiral recordings. Red points indicate OFF-events (decreases
in intensity) while blue points indicate ON-events (increases
in intensity). Axes directions used in (9) and (10) are shown
in the top left.


originally presented in [19], and a recording of a rotating spiral

[14]. The pipe and spiral sequences are both ATIS recordings
in which ground truth for motion can be predicted to quantify
the accuracy of the output. The pipe and spiral recordings are
shown in Fig. 6. This motion is modelled as described below.


_B. Modelling Motion for the Rotating Pipe_


We use a recording of just over half rotation of the pipe
due to symmetry (the second half of the rotation will look
almost identical to the first). A full rotation takes roughly 2.85
seconds, so we use a 1.5 second recording. The rotating pipe
was modelled as having two parallel edges spaced a width of
_w_ apart from each other and rotating about a point centered
between them. Motion of the pipe could then be modelled



where _R_ ( _t_ ) is a rotation matrix which varies with time ( _t_ ) to
model rotation of the pipe, _ω_ _t_ is the angular velocity of the
pipe, _Location_ ( _l, t_ ) gives the pixel location, [ _x, y_ ] _[T]_, of points
on the pipe as a function of time, their position on the edge of
the pipe _l_, and the location of the center of the pipe [ _x_ _c_ _, y_ _c_ ] _[T]_ .
The speed of each point is dependent only on its position on
the pipe _l_, while the direction depends on _t_ and _l_ because one
half of the pipe is moving in the opposite direction to the other.
The pipe has a finite length of 300 pixels, thereby limiting _l_ .
The recording is long enough for half a rotation of the pipe,
thereby limiting _t_ . The speed and direction given by (9) are
the components perpendicular to the edges of the pipe. The
direction of the _x_ and _y_ axes are shown top left of Fig. 6.


_C. Modelling Motion for the Rotating Spiral_

The spiral stimulus does not exhibit the same symmetry as
the pipe, so we use a recording of a full rotation of the spiral,
which takes 0.5 seconds. The shape of the spiral stimulus was
parameterized by angle with a variable _θ_ 0 from which the
speed, direction, and location of motion can be modelled using



_θ_ 0 _∈_ [0 _,_ 20]
_t_ _∈_ [0 _,_ _|ωπ_ _t_ _[|]_ []]
_ω_ _t_ = _−_ 12 _._ 57 _rad/s_
(10)
where _r_ ( _θ_ 0 ) is the radial distance to the spiral from the center,

[ _x_ 0 _, y_ 0 ] _[T]_ . _Location_ ( _θ_ 0 _, t_ ) describes the [ _x, y_ ] _[T]_ location of the
spiral edges. _Speed_ ( _θ_ 0 _, t_ ) and _Direction_ ( _θ_ 0 _, t_ ) give the speed
and direction of motion respectively. The Cosine and Sine
terms in the speed and direction equations account for the fact
that the spiral is not perpendicular to the radial vector (second
term in _Location_ ( _θ_ 0 _, t_ )).



_θ_ 0
_r_ ( _θ_ 0 ) = 2 _π_


_x_ _c_
_Location_ ( _θ_ 0 _, t_ ) =
� _y_ _c_



_r_ ( _θ_ 0 ) cos ( _−θ_ 0 + _tω_ _t_ )
� + � _r_ ( _θ_ 0 ) sin ( _−θ_ 0 + _tω_ _t_ )�



_θ_ 0
_Speed_ ( _θ_ 0 _, t_ ) = 2 _π_



1
_π_ _[ω]_ _[t]_ cos ( [ln 2]



_πωt_ [)]



_π_ 0 [ln 2]



_Direction_ ( _θ_ 0 _, t_ ) = _−θ_ 0 + _tω_ _t_ + sin ( _πω_ [ln 2] _t_ [)]


7



180


160


140


120


100


80


60


40



0.6


0.5


0.4


0.3


0.2


0.1



200



350


300


250


200


150


100


50


0



20


40


60


80


100


120



150





50 0

0



Fig. 7: 3D representation of network result on the Spiral data.
The direction of movement is color-coded in the HSV space.
Some individual isolated spikes are flow estimates generated
in response to sensor noise. Video available online [28].


V. R ESULTS


Output spikes are sent from the board as UDP packets. A
simple UDP receiver code for visualizing the output spikes
was developed that captures UDP packets, decodes them and
plots the results of the flow (direction and velocity).
The implemented network, as presented in Section III, uses
∆ _X_ = 6 and ∆ _Y_ = 6, leading to a use of 2325 cores, 558000
neurons. Feeding this network with input from a rotating spiral,
as shown in Fig. 6, gives results shown in Fig. 7. The estimated
direction of movment is color-coded in the HSV space. Fig. 8
shows the estimated error for this network. Here, the proposed
approach is able to extract the direction of movement with
an absolute error mean of ¯ _ϵ ≃_ 8 _._ 5 deg . This error is mainly
located at the end of the edges, where no neighborhood is
available, thus given wrong measurements.
Fig. 7 shows a 3D representation of the optical flow estimates
arising from the spiral data. Fig. 8 shows the angular error for
the same spiral recording. Fig. 9 shows the average endpoint
error for the spiral data. A video of the spiral result is available
online at [28].
Fig. 10 shows similar angular error for the pipe data. A
video of the pipe results can be found online at [29].
Fig. 11 shows a snapshot of the output from data captured
with the sensor hand held in the lab. A video of this data is

available online at [30].


VI. D ISCUSSION


The model presented here is capable of estimating visual
motion in real-time with good accuracy, but there are some
limitations.

The method described uses 57% of the cores available on

TrueNorth to estimate optical flow at every pixel over the full
ATIS resolution of 304 _×_ 240. To extend the method to operate
at higher resolutions, such as the prototype 640 _×_ 480 pixel
DAVIS sensor, would require either using multiple TrueNorth



20

140


0

0 50 100 150


(a)


350


20

300


40


250


60


200


80


150


100


100


120


50


140


0

0 50 100 150


(b)


Fig. 8: Rotating spiral. a) Absolute error. One can notice that
the error is mainly located at the end of edges, due to the lack
of adjacent active pixels. In some extend, it is impossible to
compute a flow here. b) Top view of the output of the network.


chips, or only computing optical flow at every second pixel in
the x and y directions.
Of the 256 neurons available on each TrueNorth core, 16
are unused. Of the 240 remaining neurons, 24 (10%) are
used to copy spike signals across the core boundaries to
prevent motion estimation artifacts at the core boundary. Since
copying the signal across the core boundary introduces a 1
tick delay, the inputs to each core must also be delayed 1
tick before processing, which uses another 6 _×_ 6=36 of the
240 used neurons. The block connectivity of TrueNorth has
many advantages for parallelizing local computations in each
core, but at the cost of requiring spikes to be copied between
neighbouring blocks, which ends up using 36+16 = 52 neurons

per core.
Another constraint is imposed by the time resolution of
TrueNorth, which is operating at a 1ms tick interval. This
time quantization results in each DS unit’s output speeds being


8



100


50


0


150





150





0
0


Fig. 9: Average Endpoint Error (AEE) for the spiral input.
Our network is able to reconstruct the velocity vector with
an average error of 11%, error which is mainly located at the
edges of the spiral, where it is impossible to now the speed
by our method.


quantized to 1 _/n, n ∈_ N pixels/ms. Such quantization can result
in large error for large speeds (since the quantized bins are
further apart at high speed), and speeds faster than 1 pixel/ms
will be detected as 0.

The maximum detectable speed could be increased by
placing DS input pixels further apart. A spacing of _k_ pixels
between the DS unit input pixels would result in a maximum
possible speed of _k_ pixels/ms. However, this approach would
aggravate the edge correspondence problem, because it becomes
less likely that the two pixels are seeing the same edge. Another
possible method for increasing the maximum detectable speed is
to reduce the tick period for TrueNorth. While this is definitely
possible, a maximum speed of 1 pixel/ms was deemed good
enough and reducing the tick period of TrueNorth was not
explored further.
The slowest speed which can be detected is 1 _/τ_ _r_, set by the
length of the delay, _τ_ _r_ . Increasing the spacing of DS pixels to
_k_ would also increase this minimum detectable speed to _k/τ_ _r_ .
There is a tradeoff between the slowest detectable stimulus,
and the minimum allowable time between two subsequent
stimuli. For two nearby, fast moving stimuli to each be uniquely
detected and measured, their onsets must be spaced as least _τ_ _r_
ms apart. Thus for fast moving stimuli it is desirable to have
_τ_ _r_ be small, but for slow stimuli, we require _τ_ _r_ to be large.
Spike IO bandwidth of the TrueNorth chip also poses a
constraint. The TrueNorth chip has four spike IO ports (North
South East West), each capable of 40k spikes per millisecond.
On the NS1e development platform used in this work, all
outputs spikes are communicated to a Xilinx Zynq through
one port. Although 40k spikes/ms is a lot, the model presented
in this paper does generate a lot of output spikes. The worst
case scenario happens in complex scenes with lots of slowly
moving edges. Edge density increases the number of DS units
which respond, while slow moving edges generate a lot more



100


200


50


250

0

50 100 150 200 250 300


(b)


Fig. 10: Rotating pipe. a) Absolute error. One can notice that
the error is mainly located at the end of edges, due to the lack
of adjacent active pixels. In some extend, it is impossible to
compute a flow here. b) Top view of the output of the network.
Video available online [29].


spikes than fast moving edges. An isolated noise event at a
single pixel is a particularly bad culprit for generating spikes
since it will simultaneously activate all four 4 DS units located
at that pixel, and each of these DS units will generate a train
of _τ_ _r_ spikes before self-inhibiting.
If too many output spikes are generated, the TrueNorth
chip tick period will extend to allow time for the spikes
to be communicated, which will distort the estimated flow
(which assumes a 1ms tick). In the case where pre-recorded
data is being run through the model (instead of live ATIS
data), the TrueNorth Neurosynaptic System will input spikes in
accordance with the slowed down tick, thereby still allowing
the model to estimate speeds accurately, but the system will
run slower than real-time. On-chip spike communication is
much faster than off-chip spike communication, so in future a
method which interprets velocity on-chip and more efficiently



0


50


100


150


200


250


0


50


100


150



50 100 150 200 250 300


(a)



180


160


140


120


100


80


60


40


20


0


350


300


250


200


150


9



Left Up Right Down Left
Direction



7 15 30 60 120 250

Speed (pixels/second)



Fig. 11: Snapshot from a video showing optical flow output from TrueNorth for data captured while moving the ATIS sensor
by hand in the lab. The leftmost image shows the scene from a similar angle captured using a cellphone camera. The middle
shows the direction of motion detected, and the right shows the speed. Strong vertical and horizontal edges come out clearly,
but the direction of motion differs because the network estimates the normal component of optical flow.



communicates the results off-chip can help to mitigate the IO
constraint.

The model described in this paper can be classified as a
token based method, where a token is generated whenever
an edge passes over a pixel. The actual gradient of the edge
is never estimated, the gradient just has to be large enough
to trigger a spike from the ATIS pixel. Large gradients may
result in multiple spikes in response to a single edge, but
the refractory period of the first stage will eliminate these
secondary spikes. Much like many other event-based optical
flow methods [13], [15], [20], this method only estimates flow
at edges, and it estimates normal flow (optical flow normal
to the edge direction). However, some event-based methods
do estimate gradients for use in optical flow computation [15],
or use global constraints to estimate optical flow for image
regions where little or no gradient is present [16].
Currently the output spike signals must be interpreted off
chip to extract the velocity information. Since 43% of the
TrueNorth cores are unused, there remains room to develop
on-chip interpretation of the spikes to extract velocity. However,
the output of the TrueNorth chip is always in spiking format,
so such development work would simplify, but not eliminate,
the off-chip velocity extraction.


VII. C ONCLUSION


A SNN method for normal optical flow computation from
silicon retina data has been proposed. The method is capable
of measuring the speed of edges in the range of 1/50 pixels/ms
to 1 pixel/ms in real time. The light signal coming into the
vision sensor is transduced into spikes by a silicon retina. These
spikes are then fed into the SNN for processing, which provides
an output estimate also encoded as spikes. This network,
consuming 80 _mW_ ( 70 _mW_ for TrueNorth, 10 _mW_ for the
ATIS, omitting FPGA used for communication, which can be
removed for targetted applications), running real time and using
2325 cores, 558000 neurons, is able to extract optical flow with
both a low angular error rate below 10 degrees, and Average
Enpoint Error (AEE [31]) of 11%, for a density estimation of
51%.



A CKNOWLEDGMENTS


This work was partially achieved during the 22 _[nd]_ edition of
the Telluride neuromorphic workshop in Telluride, Colorado,
2016. The authors would like to thank the organizers and
all the staff of this workshop for the fruitful discussions and
exchanges that took place there.


R EFERENCES


[1] M. Joesch, B. Schnell, S. V. Raghu, D. F. Reiff, and A. Borst, “On and
off pathways in drosophila motion vision,” _Nature_, vol. 468, no. 7321,
p. 300, 2010.

[2] A. B. Watson and A. J. Ahumada Jr, “A look at motion in the frequency
domain,” 1983.

[3] D. J. Heeger, “Model for the extraction of image flow,” _JOSA A_, vol. 4,
no. 8, pp. 1455–1471, 1987.

[4] I. Barron, “D.. i. fleet, and ss beauchemin, performance of optical flow
techniques,” _International Journal of Computer Vision_, vol. 12, no. 2,
1994.

[5] M. Sutton, W. Wolters, W. Peters, W. Ranson, and S. McNeill, “Determination of displacements using an improved digital correlation method,”
_Image and vision computing_, vol. 1, no. 3, pp. 133–139, 1983.

[6] L. Alvarez, J. Sanchez, and J. Weickert, “A scale-space approach to ´
nonlocal optical flow calculations,” in _International conference on scale-_
_space theories in computer vision_ . Springer, 1999, pp. 235–246.

[7] A. Dosovitskiy, P. Fischer, E. Ilg, P. Hausser, C. Hazirbas, V. Golkov,
P. van der Smagt, D. Cremers, and T. Brox, “Flownet: Learning
optical flow with convolutional networks,” in _Proceedings of the IEEE_
_International Conference on Computer Vision_, 2015, pp. 2758–2766.

[8] D. Honegger, L. Meier, P. Tanskanen, and M. Pollefeys, “An open source
and open hardware embedded metric optical flow cmos camera for indoor
and outdoor applications,” in _Robotics and Automation (ICRA), 2013_
_IEEE International Conference on_ . IEEE, 2013, pp. 1736–1741.

[9] J. Y. Lettvin, H. R. Maturana, W. S. McCulloch, and W. H. Pitts, “What
the frog’s eye tells the frog’s brain,” _Proceedings of the IRE_, vol. 47,
no. 11, pp. 1940–1951, 1959.

[10] H. B. Barlow and W. R. Levick, “The mechanism of directionally selective
units in rabbit’s retina.” _The Journal of physiology_, vol. 178, no. 3, p.
477, 1965.

[11] J. Tanner and C. Mead, “An integrated analog optical motion sensor,”
1986.

[12] T. Delbruck, “Silicon retina with correlation-based, velocity-tuned pixels,” ¨
_IEEE Trans. on Neural Networks_, vol. 4, no. 3, pp. 529–541, May 1993.

[13] R. Benosman, S.-H. Ieng, C. Clercq, C. Bartolozzi, and M. Srinivasan,
“Asynchronous frameless event-based optical flow,” _Neural Networks_,
vol. 27, pp. 32–37, 2012.

[14] G. Orchard and R. Etienne-Cummings, “Bioinspired visual motion
estimation,” _Proceedings of the IEEE_, vol. 102, no. 10, pp. 1520–1536,
2014.


[15] F. Barranco, C. Fermuller, and Y. Aloimonos, “Contour motion estimation ¨
for asynchronous event-driven cameras,” _Proceedings of the IEEE_, vol.
102, no. 10, pp. 1537–1556, 2014.

[16] P. Bardow, A. J. Davison, and S. Leutenegger, “Simultaneous optical
flow and intensity estimation from an event camera,” in _Proceedings_
_of the IEEE Conference on Computer Vision and Pattern Recognition_,
2016, pp. 884–892.

[17] T. Brosch and H. Neumann, “Event-based optical flow on neuromorphic
hardware,” in _proceedings of the 9th EAI International Conference on_
_Bio-inspired Information and Communications Technologies (formerly_
_BIONETICS) on 9th EAI International Conference on Bio-inspired_
_Information and Communications Technologies (formerly BIONETICS)_ .
ICST (Institute for Computer Sciences, Social-Informatics and Telecommunications Engineering), 2016, pp. 551–558.

[18] C. Richter, F. Rhrbein, and J. Conradt, “Bio-inspired optic flow detection
using neuromorphic hardware,” 2014, poster.

[19] G. Orchard, R. Benosman, R. Etienne-Cummings, and N. V. Thakor,
“A spiking neural network architecture for visual motion estimation,”
in _Biomedical Circuits and Systems Conference (BioCAS), 2013 IEEE_ .
IEEE, 2013, pp. 298–301.

[20] M. Giulioni, X. Lagorce, F. Galluppi, and R. B. Benosman, “Event-based
computation of motion flow on a neuromorphic analog neural platform,”
_Frontiers in neuroscience_, vol. 10, 2016.

[21] C. Posch, T. Serrano-Gotarredona, B. Linares-Barranco, and T. Delbruck,
“Retinomorphic event-based vision sensors: bioinspired cameras with
spiking output,” _Proceedings of the IEEE_, vol. 102, no. 10, pp. 1470–
1484, 2014.

[22] C. Posch, D. Matolin, and R. Wohlgenannt, “A QVGA 143 dB dynamic
range frame-free PWM image sensor with lossless pixel-level video
compression and time-domain CDS,” _IEEE Journal of Solid-State Circuits_,
vol. 46, no. 1, pp. 259–275, Jan 2011.

[23] P. A. Merolla, J. V. Arthur, R. Alvarez-Icaza, A. S. Cassidy, J. Sawada,
F. Akopyan, B. L. Jackson, N. Imam, C. Guo, Y. Nakamura _et al._, “A
million spiking-neuron integrated circuit with a scalable communication
network and interface,” _Science_, vol. 345, no. 6197, pp. 668–673, 2014.

[24] P. Merolla, R. Appuswamy, J. Arthur, S. K. Esser, and D. Modha, “Deep
neural networks are robust to weight binarization and other non-linear
distortions,” _[arXiv preprint arXiv:1606.01981](http://arxiv.org/abs/1606.01981)_, 2016.

[25] A. S. Cassidy, P. Merolla, J. V. Arthur, S. K. Esser, B. Jackson, R. AlvarezIcaza, P. Datta, J. Sawada, T. M. Wong, V. Feldman _et al._, “Cognitive
computing building block: A versatile and efficient digital neuron
model for neurosynaptic cores,” in _Neural Networks (IJCNN), The 2013_
_International Joint Conference on_ . IEEE, 2013, pp. 1–10.

[26] A. Amir, P. Datta, W. P. Risk, A. S. Cassidy, J. A. Kusnitz, S. K.
Esser, A. Andreopoulos, T. M. Wong, M. Flickner, R. Alvarez-Icaza
_et al._, “Cognitive computing programming paradigm: a corelet language
for composing networks of neurosynaptic cores,” in _Neural Networks_
_(IJCNN), The 2013 International Joint Conference on_ . IEEE, 2013, pp.
1–10.

[27] K. Boahen, “Point-to-point connectivity between neuromorphic chips
using address events,” _IEEE Trans. Circuits Syst. II Analog Digit. Signal_
_Process._, vol. 47, no. 5, pp. 416–434, may 2000.

[28] [Video]. (2017) Spiral optical flow result. [Online]. Available:
[https://youtu.be/Nt9tlMyv2 Q](https://youtu.be/Nt9tlMyv2_Q)

[29] [——. (2017) Pipe optical flow result. [Online]. Available: https:](https://youtu.be/cjtPA0-tAEE)
[//youtu.be/cjtPA0-tAEE](https://youtu.be/cjtPA0-tAEE)

[30] ——. (2017) Lab scene optical flow result. [Online]. Available:

[https://youtu.be/tTk1GbV7-9w](https://youtu.be/tTk1GbV7-9w)

[31] S. Baker, D. Scharstein, J. Lewis, S. Roth, M. J. Black, and R. Szeliski,
“A database and evaluation methodology for optical flow,” _International_
_Journal of Computer Vision_, vol. 92, no. 1, pp. 1–31, 2011.


**Germain Haessig** received the B.Sc. and the Agrgation degree in electrical engineering from Ecole
Normale Superieure de Cachan (2012, 2014), and
the M.Sc degree in advanced systems and robotics
from University Pierre and Marie Curie (2015). He
is currently pursuing the Ph.D. degree in neurally
inspired hardware systems and sensors within the
Vision Institute, Paris.



10


**Andrew Cassidy** (M97) received the M.S. degree in
electrical and computer engineering from Carnegie
Mellon University, Pittsburgh, PA, USA, in 2003,
and the Ph.D. degree in electrical and computer engineering from Johns Hopkins University, Baltimore,
MD, USA, in 2010.
He is a Research Staff Member in the BrainInspired Computing group at IBM ResearchAlmaden,
San Jose, CA, USA. He was one of the lead
researchers in developing the TrueNorth neurosynaptic processor, as a part of the DARPA SyNAPSE
program. His expertise is in non-traditional computer architecture, and he is
experienced in architectural optimization, design, and implementation, particularly for machine learning algorithms and cognitive computing applications. He
has authored over 30 publications in international journals and conferences.


**Rodrigo Alvarez-Icaza** is a Research Staff Member
in the Brain-Inspired Computing group at IBM
Research Almaden where he was one of the lead
developers of the TrueNorth processor. He has a Ph.D.
degree in Bioengineering from Stanford University
(2011) and a M.S. degree in Bioengineering from the
University of Pennsylvania (2006). His research interests are focused on brain-inspired system architecture
and their application on real-time control systems
and robotics. He has authored over 40 patents and
publications in international journals and conferences.


**Ryad Benosman** received the M.Sc. and Ph.D.
degrees in applied mathematics and robotics from
University Pierre and Marie Curie in 1994 and 1999,
respectively. He is Associate Professor with University Pierre and Marie Curie, Paris, France, leading
the Natural Computation and Neuromorphic Vision
Laboratory, Vision Institute, Paris. His work covers
neuromorphic visual computation and sensing. He
is currently involved in the French retina prosthetics
project and in the development of retina implants
and cofounder of Pixium Vision a french prosthetics
company. He is an expert in complex perception systems, which embraces the
conception, design, and use of different vision sensors covering omnidirectional
360 degree wide-field of view cameras, variant scale sensors, and non-central
sensors. He is among the pioneers of the domain of omni- directional vision
and unusual cameras and still active in this domain. He has been involved
in several national and European robotics projects, mainly in the design of
artifcial visual loops and sensors. His current research interests include the
understanding of the computation operated along the visual systems areas
and establishing a link between computational and biological vision. Ryad
Benosman has authored more than 100 scientific publications and holds several
patents in the area of vision, robotics and image sensing. In 2013 he was
awarded with the national best French scientific paper by the publication La
Recherche for his work on neuromorphic retinas.


11



**Garrick Orchard** is a Senior Research Scientist at
Temasek Laboratories and the Singapore Institute
for Neurotechnology (SINAPSE) at the National
University of Singapore. He holds a B.Sc. degree
(with honours, 2006) in electrical engineering from
the University of Cape Town, South Africa and M.S.E.
(2009) and Ph.D. (2012) degrees in electrical and
computer engineering from Johns Hopkins University,
Baltimore, USA. He was named a Paul V. Renoff
fellow in 2007, a Virginia and Edward M. Wysocki
Sr. fellow in 2011, and a Temasek Research Fellow
in 2015. He received the Johns Hopkins University Applied Physics Labs
Hart Prize for Best Research and Development Project, and won the best live
demonstration prize at the IEEE Biomedical Circuits and Systems conference
2012. His research focuses on developing neuromorphic vision algorithms and
systems for real-time sensing on mobile platforms. His other research interests
include mixed-signal very large scale integration (VLSI) design, compressive
sensing, spiking neural networks, visual perception, and legged locomotion.


