1


# Capacity Limitation and Optimization Strategy for Flexible Point-to-Multi-Point Optical Networks

Ji Zhou, Haide Wang, Liangchuan Li, Weiping Liu, Changyuan Yu, and Zhaohui Li



_**Abstract**_ **—Point-to-multi-point (PtMP) optical networks be-**
**come the main solutions for network-edge applications such as**
**passive optical networks and radio access networks. Entropy-**
**loading digital subcarrier multiplexing (DSCM) is the core**
**technology to achieve low latency and approach high capacity**
**for flexible PtMP optical networks. However, the high peak-**
**to-average power ratio of the entropy-loading DSCM signal**
**limits the power budget and restricts the capacity, which can**
**be reduced effectively by clipping operation. In this paper, we**
**derive the theoretical capacity limitation of the flexible PtMP**
**optical networks based on the entropy-loading DSCM signal.**
**Meanwhile, an optimal clipping ratio for the clipping operation is**
**acquired to approach the highest capacity limitation. Based on an**
**accurate clipping-noise model under the optimal clipping ratio,**
**we establish a three-dimensional look-up table for bit-error ratio,**
**spectral efficiency, and link loss. Based on the three-dimensional**
**look-up table, an optimization strategy is proposed to acquire**
**optimal spectral efficiencies for achieving a higher capacity of**
**the flexible PtMP optical networks.**


_**Index Terms**_ **—Flexible PtMP optical networks, theoretical**
**capacity limitation, entropy-loading DSCM, three-dimensional**
**look-up table, optimization strategy.**


I. I NTRODUCTION

OINT-to-multi-point (PtMP) optical networks with hub# P to-leaves architecture become the main solutions for the

network-edge applications such as optical access networks
and optical metro networks [1]–[3]. Compared to traditional
point-to-point (PtP) optical networks, PtMP optical networks
require less optical transceivers, thus have lower capital expense (CapEx) and operating expense (OpEx) costs [4]–[6].
In current commercial PtMP optical access networks, only
time-division multiple access (TDMA) has been widely applied, which is statistical multiple access to make full use of
bandwidth [7]–[9]. However, the TDMA-based PtMP optical
networks naturally have a high latency, which faces the challenge in the latency-sensitive scenarios [10]–[12]. Particularly,
the low-latency requirement becomes stricter and stricter in the
future optical networks [13]–[15].


Manuscript received; revised. This work was supported in part by the
National Natural Science Foundation of China (62371207, 62005102); Hong
Kong Scholars Program (XJ2021018). (Corresponding authors: Ji Zhou and
Liangchuan Li), (e-mail: zhouji@jnu.edu.cn, liliangchuan@huawei.com).
J. Zhou, H. Wang, and W. Liu are with the Department of Electronic Engineering, College of Information Science and Technology, Jinan University,
Guangzhou 510632, China.
Z. Xing and L. Li are with Optical Research Department, Huawei Technologies Co Ltd, Dongguan, 523808, China.
C. Yu is with the Department of Electronic and Information Engineering,
The Hong Kong Polytechnic University, Hong Kong.
Z. Li is with the Guangdong Provincial Key Laboratory of Optoelectronic Information Processing Chips and Systems, Sun Yat-sen University,
Guangzhou 510275, China



Owing to the development of coherent optical techniques,
entropy-loading digital subcarrier multiplexing (DSCM) has
been commercially applied in the 800Gb/s long-haul optical
communications [16]–[18]. Furthermore, coherent entropyloading DSCM can implement the revolutionary frequencydivision multiple access (FDMA) for the PtMP optical networks [19]–[21]. For the leaves of the PtMP optical networks,
the FDMA can provide the independent frequency channel
to achieve low latency, and the entropy loading allocates
maximal spectral efficiency to approach high capacity [22]–

[24]. Meanwhile, the leaves of FDMA can use a relatively lowbandwidth transceiver matching the subcarrier bandwidth but
that of TDMA needs a whole-bandwidth transceiver matching
the signal bandwidth. Unfortunately, the high peak-to-averagepower-ratio (PAPR) of the entropy-loading DSCM signal
causes a low optical power budget, thus limiting the capacity
in the peak-power-constrained (PPC) PtMP optical networks

[25]–[27].
In this paper, the entropy-loading digital subcarriers with
well-matched spectral efficiencies are assigned to the leaves
depending on their different link losses, which can approach
the highest possible capacity for the flexible PtMP optical
networks. Meanwhile, the clipping operation is used to reduce
the PAPR of the entropy-loading DSCM signal, thus increasing
the optical power budget and gaining more capacity. Furthermore, the theoretical capacity limitation and optimization
strategy will be investigated, which can guide the optimal
parameter setting for the flexible PtMP optical networks. The
main contributions of this paper are as follows:


_•_ The theoretical capacity limitation is derived considering
the clipping operation for the flexible PtMP optical networks. Meanwhile, an optimal clipping ratio is acquired
based on the theoretical capacity limitation.

_•_ We establish a three-dimensional look-up table for biterror ratio (BER), spectral efficiency, and link loss, and
propose an optimization strategy to approach the capacity
limitation of the flexible PtMP optical networks.

The remainder of this paper is organized as follows. The
capacity limitation for flexible PtMP optical networks is derived in Section II. In Section III, an optimization strategy for
flexible PtMP optical networks is introduced in detail. Finally,
the paper is concluded in Section IV.


II. C APACITY L IMITATION FOR F LEXIBLE P T MP O PTICAL

N ETWORKS


Figure 1 shows the schematic diagram of the DSCM-based
flexible PtMP optical networks. At the hub, the optical DSCM


Fig. 1. The schematic diagram of the DSCM-based flexible PtMP optical
networks with different link losses.


signal is generated and sent to the leaves. The transmitted
subcarriers are set to the same power. After the optical
distribution network (ODN), the leaves select and detect their
corresponding subcarriers by coherent optical detection. In the
actual situation, the optical signals to the different leaves pass
the different numbers of optical splitters and different lengths
of fiber, leading to different link losses. Based on the onhand statistic of the deployed PON, the maximum difference
of the link losses among the leaves is probably larger than
10 dB [28]. Therefore, the received signal at the different
leaves has different power and signal-to-noise ratio (SNR).
By considering the difference of the leaves, we will investigate
the theoretical capacity limitation for the DSCM-based flexible
PtMP optical networks, and simultaneously use the clipping
operation to increase the capacity.
At the hub, the DSCM signal is generated, of which the
subcarriers are set to the same average power _P_ t . After the
ODN and fiber transmission, the _i_ -th subcarrier is selected
and detected by the _i_ -th leaf. The received signal power of
the _i_ -th subcarrier can be defined as


_P_ r- _i_ = _P_ t _/Loss_ _i_ = _P_ DSCM _/_ ( _N × Loss_ _i_ ) (1)


where _P_ DSCM is the average power of the DSCM signal. _N_ is
the subcarrier number in the DSCM signal. _Loss_ _i_ is the link
loss of the _i_ -th subcarrier.

Assuming that the devices for the leaves have good uniformity, all the subcarriers suffer from the white noise with the
same power. Therefore, the SNR of the DSCM signal on _i_ -th
subcarrier is expressed as


_SNR_ _i_ = _P_ r- _i_ _/σ_ n [2] [=] _[ P]_ [DSCM] _[/]_ [(] _[N][ ×][ Loss]_ _[i]_ _[×][ σ]_ n [2] [)] (2)


where _σ_ n [2] [is the variance of the white noise on each subcarrier.]
Obviously, the increase of _P_ DSCM directly improves the SNR.
However, a high-PAPR DSCM signal has a low average power
due to the constrained peak power in the PPC PtMP optical
networks. The clipping operation can effectively reduce the
PAPR of the DSCM signal to increase the average power,
which can be expressed as



2


Fig. 2. The simulation architecture of the flexible PtMP optical networks
based on the entropy-loading DSCM.


the clipping operation, the frequency-domain signal on each
subcarrier is expressed as


_X_ c = _α × X_ + _Noise_ c (4)


where _X_ is the frequency-domain signal on each subcarrier
before the clipping operation. _Noise_ c denotes the clipping
noise. The clipping attenuation _α_ can be calculated by



_α_ = _[E]_ [(] _[x]_ [c] _[ ·][ x]_ [)] =

_E_ ( _x_ [2] )



� _−∞∞_ _[x]_ [c] _[ ·][ x][ ·][ p]_ [(] _[x]_ [)][d] _[x]_

= 1 _−_ 2 _Q_ ( _η_ ) (5)
_P_ DSCM



where _p_ ( _x_ ) is the probability distribution function of the
DSCM signal. Due to the central limit theorem, the DSCM
signal with enough subcarriers becomes a Gaussian distribution with zero mean, which can be expressed as


1 _x_ [2]
_p_ ( _x_ ) = _e_ _[−]_ 2 _P_ DSCM _._ (6)
~~_√_~~ 2 _πP_ DSCM


_Q_ ( _x_ ) denotes the Q function, which can be defined as



_∞_
_Q_ ( _x_ ) =
� _x_



1

~~_√_~~



2

2 _π_ _[e]_ _[−]_ _[x]_ [2]



2 _dx._ (7)



Based on the Eqs. (4) and (5), the average power _P_ c of the
clipping noise _Noise_ c can be calculated by


_P_ c = _E_ ( _X_ c [2] [)] _[ −]_ _[α]_ [2] _[E]_ [(] _[X]_ [2] [)]


_∞_
= _x_ [2] c _[·][ p]_ [c] [(] _[x]_ [)] _[dx][ −]_ _[α]_ [2] _[P]_ [DSCM]
� _−∞_



_A_
= 2 _A_ [2] _Q_ ( _η_ ) + _x_ [2] _p_ ( _x_ ) _dx −_ _α_ [2] _P_ DSCM
� _−A_



(8)




[2]

2
�



= 2 _P_ DSCM



_Q_ ( _η_ )[1 + _η_ [2] _−_ 2 _Q_ ( _η_ )] _−_ _η_
� ~~_√_~~ 2



2

2 _π_ _[e]_ _[−]_ _[η]_ [2]



where _p_ c ( _x_ ) is the probability distribution of the clipping
DSCM signal, which can be defined as


_p_ ( _x_ ) _,_ _|x| ≤_ _A_
_p_ c ( _x_ ) = (9)
� _Q_ ( _η_ ) _δ_ ( _|x| −_ _A_ ) _,_ _|x| > A_


where _δ_ ( _x_ ) is the Dirac delta function with a unit impulse.
In the PPC PtMP optical networks, the signal peak is limited
to constant value _A_ p due to the nonuse of expensive optical
amplifier. The peak amplitude _A_ of the clipping DSCM signal
is matched to the _A_ p . We define a matching coefficient _β_ as
_A_ p _/A_ for the clipping DSCM signal. The effective SNR on
_i_ -th subcarrier of the clipping DSCM signal depends on the



_x_ c =










_A,_ _x > A_
_x,_ _|x| ≤_ _A_ (3)
_−A,_ _x < −A_



where _A_ is the clipping amplitude. The clipping ratio can be
defined as 20 _×_ log 10 ( _η_ ) where _η_ is equal to _A/_ _[√]_ _P_ DSCM . After


Fig. 3. The effective SNR versus the clipping ratio for the subcarriers with
different link losses. The solid and dashed lines denote the simulation and
theoretical results, respectively.


power of the clipping signal, clipping noise, and white noise,
which can be calculated by


_α_ [2] _×_ _β_ [2] _× P_ DSCM
_ESNR_ _i_ = _._ (10)
_β_ [2] _× P_ c + _N × Loss_ _i_ _× σ_ n [2]


Obviously, the _ESNR_ _i_ depends on the clipping ratio _η_ and
the link loss _Loss_ _i_ . When the link loss of the _i_ -th subcarrier
is confirmed, there is an optimal clipping ratio to maximize
the effective SNR of the _i_ -th subcarrier. The optimal clipping
ratios are different among the subcarriers with different link
losses. Considering the effective SNRs of all the subcarriers,
an optimal clipping ratio can be obtained to maximize the
capacity of the DSCM-based flexible P2MP network. The
theoretical capacity limitation of the DSCM-based flexible
P2MP network can be defined as



_N_
� log 2 (1 + _ESNR_ _i_ ) (11)


_i_ =1



_C_ =



_N_
� _C_ _i_ = _B_


_i_ =1



where _B_ is the bandwidth of one subcarrier. The optimal
clipping ratio to maximize the capacity can be acquired by



3


Fig. 4. The theoretical capacity limitation versus the clipping ratio for
the DSCM-based flexible PtMP optical networks when the symbol rate per
subcarrier is 8Gbaud.


same peak amplitude _A_ _p_, the different losses and the white
noise with the same power are added to the signals on
the subcarriers for the different leaves. At the receiver, the
frequency downshift and matched filter are used to select the
subcarrier and recover the PS-64QAM signal for each leaf.
Finally, the recovered PS-64QAM signal is used to estimate
the SNR and calculate the BER.

Figure 3 depicts the effective SNR versus clipping ratio for
the subcarriers with different link losses. The solid and dashed

lines denote the simulation and theoretical results, respectively.
The subcarrier number _N_ is set to 8. The losses of the leaves

are set to the _**Loss**_ of [1, 1.33, 1.74, 2.32, 3.05, 4.03, 5.25,
6.53]. The noise power _σ_ n [2] [and the peak value] _[ A]_ _[p]_ [are set]
to 0.0237 and 2.579, respectively. The theoretically effective
SNR can be calculated by Eq. (10). Obviously, the effective
SNR obtained by the simulations coincides with the theoretically effective SNR well. The effective SNR is improved with
the decrease of clipping ratio at the beginning owing to the
increasing signal power and then decreased with the decrease
of clipping ratio due to the increasing clipping noise. There
is an optimal clipping ratio to maximize the effective SNR
for each subcarrier. However, the optimal clipping ratios are
different among the subcarriers with different losses.
The theoretical capacity limitation can be calculated by
Eq. (11) for the flexible PtMP network. Meanwhile, the
optimal clipping ratio can be obtained by Eq. (12) to achieve
the highest capacity limitation. Fig. 4 shows the theoretical
capacity limitation versus clipping ratio for the DSCM-based
flexible PtMP optical networks when the symbol rate per
subcarrier is 8Gbaud. When the clipping operation is not used
(i.e. a large clipping ratio is set such as 13dB), the capacity
limitation of the DSCM-based flexible PtMP optical networks
is approximately 263Gb/s. When the clipping operation is used
and the clipping ratio is set to the optimal value of 7dB, the
capacity limitation of the DSCM-based flexible PtMP optical
networks is approximately 361Gb/s. The capacity limitation
of the DSCM-based flexible PtMP optical networks with the
optimal clipping operation is approximately 98Gb/s higher
than that of the DSCM-based flexible PtMP optical networks
without clipping operation.



_η_ opt = arg max _B_
_η_



_N_
� log 2 (1 + _ESNR_ _i_ ) _._ (12)


_i_ =1



When the link losses of the leaves are measured, the theoretical
results based on Eq. (12) can get the optimal clipping ratio
to achieve the highest capacity for the DSCM-based flexible
PtMP optical networks.
Figure 2 shows the simulation architecture of the flexible
PtMP optical networks based on the entropy-loading DSCM.
First of all, the SNR of each leaf should be estimated to calculate the spectral efficiency for implementing entropy loading.
At the transmitter, the probabilistic-shaping 64-level quadrature amplitude modulation (PS-64QAM) for each subcarrier is
mapped depending on the calculated spectral efficiency of each
leaf. After the root-raised-cosine-shaping (RRC) shaping and
frequency upshift, the PS-64QAM-modulated subcarriers are
multiplexed to generate an entropy-loading DSCM signal. The
clipping operation is applied in the entropy-loading DSCM
signal to reduce the PAPR. After the normalization to the


Fig. 5. The BERs of the subcarriers for the DSCM-based flexible PtMP
optical networks without and with the clipping operation.


III. O PTIMIZATION S TRATEGY FOR FLEXIBLE P T MP

O PTICAL N ETWORKS


In this section, we will investigate the optimization strategy
to increase the capacity of the DSCM-based flexible PtMP
optical networks. A three-dimensional look-up table for BER,
spectral efficiency, and link loss will be established to acquire
the spectral efficiencies for the subcarriers with different losses
under the same targeted BER.
Figure 5 depicts the BERs of the subcarriers for the DSCMbased flexible PtMP optical networks without and with the
clipping operation. When the clipping operation is not employed, the spectral efficiencies of the 8 subcarriers are set
to the _**SE**_ of [4.80, 4.40, 4.00, 3.60, 3.20, 2.80, 2.40, 2.00]
bits/symbol depending on the _**Loss**_ of [1, 1.33, 1.74, 2.32,
3.05, 4.03, 5.25, 6.53]. Under the _**SE**_, the BER of each
subcarrier is on the forward error correction (FEC) limit with
7% overhead. When the clipping operation is used and the
clipping ratio is set to optimal 7dB, the BER performance of
each subcarrier is much improved, particularly the subcarrier
with low spectral efficiency. To obtain a higher capacity, the
spectral efficiency of each subcarrier can be increased until
the BER approaches the 7% FEC limit. In this section, we
will establish a three-dimensional look-up table for the BER,
spectral efficiency, and link loss. When the link losses of the
leaves and targeted BERs of the subcarriers are confirmed, the
corresponding spectral efficiency for each subcarrier can be
obtained from the three-dimensional look-up table to achieve
the highest capacity for the DSCM-based flexible PtMP optical
networks.

For obtaining the three-dimensional look-up table, a theoretical BER should be derived considering the white noise and
clipping noise. The PS-64QAM signal can be decomposed into
independent in-phase and quadrature amplitudes, which are
PS 8-level pulse amplitude modulation (PS-8PAM) signals.
Gray code is applied to generate the PS-8PAM signals. Fig.
6 (a) shows the probability density function for the in-phase
PS-8PAM of the PS-64QAM in the clipping entropy-loading
DSCM signal. It demonstrates that the clipping noise does



4


Fig. 6. (a) Probability density function (PDF) of the in-phase PS-8PAM of
the PS-64QAM in the clipping entropy-loading DSCM signal. The Probability
density function of clipping noise on the amplitude of (b) 1, (c) 3, (d) 5, and (e)
7, respectively. The red lines denote the fitting curves based on the piecewise
power exponential model.


not coincide with the Gaussian distribution. Figs. 6 (b)-(e)
depict the probability density functions of clipping noise on
the amplitudes of 1, 3, 5, and 7, respectively. Obviously,
the distributions of the clipping noise on different amplitudes
are different. The piecewise power exponential model is used
to get the accurate fitting curves for the probability density
function of the clipping noise on the different amplitudes as
the red lines in Figs. 6 (b)-(e) show. Based on the piecewise
power exponential model, the theoretical probability density
function of the clipping noise can be defined as



where _k_ is the amplitudes of [ _−_ 7, _−_ 5, _−_ 3, _−_ 1, 1, 3, 5, 7]
for the in-phase amplitude of the PS-64QAM in the clipping
entropy-loading DSCM signal. _D_ _k_ is the value corresponding
to the highest probability near the amplitude of _k_ . _A_ _k,_ 1, _µ_ _k,_ 1,
_b_ _k,_ 1 and _σ_ _k,_ [2] 1 [are the fitting parameters of the signal at the left]
of _D_ _k_, while _A_ _k,_ 2, _µ_ _k,_ 2, _b_ _k,_ 2 and _σ_ _k,_ [2] 2 [are the those of the]
signal at the right of _D_ _k_, respectively.
Based on Eq. (13), the accurate fitting curves are used to
acquire the fitting parameters of _A_ _k,_ 1, _µ_ _k,_ 1, _b_ _k,_ 1, _σ_ _k,_ [2] 1 [,] _[ A]_ _[k,]_ [2] [,]
_µ_ _k,_ 2, _b_ _k,_ 2, _σ_ _k,_ [2] 2 [, and] _[ D]_ _[k]_ [ for the theoretical probability density]
function of the clipping noise. Meanwhile, to make sure the
integral value of _f_ _Y_ c ( _y | k_ ) is equal to 1, the _A_ _k,i_ should be
updated by

_A_ _k,i_ = ~~�~~ _−∞_ ~~_∞_~~ _[f]_ _[Y]_ _A_ [c] [(] _k_ _[y]_ _,i_ _[ |][ k]_ [)][d] _[y]_ (14)



_A_ _k,_ 1 _× e_


_A_ _k,_ 2 _× e_



_−_ _|_ _y−µk,_ 1 _|_ _bk,_ 1

2 _σk,_ ~~[2]~~ 1 _,_ _y ≤_ _D_ _k_

_−_ _|_ _y−µk,_ 2 _|_ _bk,_ 2

2 _σk,_ ~~[2]~~ 2 _,_ _y > D_ _k_



_f_ _Y_ c ( _y | k_ ) =







(13)


_Pr_ 1

�



�



5 _d_


_d_

��



�



5


�



_∞_


3 _d_

��



_∞_ _−d_

_f_ _Z_ ( _z |_ 3)d _z_ +
3 _d_ � _−_ 5 _d_



_−d_ _−_ 9 _d_

_f_ _Z_ ( _z |_ 3)d _z_ +
_−_ 5 _d_ � _−∞_



_f_ _Z_ ( _z |_ 3)d _z_

_−∞_



_E_ b _,_ 3 = 2



5 _d_ _−_ 3 _d_

_f_ _Z_ ( _z |_ 1)d _z_ +
_d_ � _−_ 7 _d_



_f_ _Z_ ( _z |_ 1)d _z_
_−_ 7 _d_



+ _Pr_ 3



� _d∞_
�



_f_ _Z_ ( _z |_ 5)d _z_

_−∞_



�



��



+ _Pr_ 5



_∞_ _−_ 3 _d_

_f_ _Z_ ( _z |_ 5)d _z_ +
_d_ � _−_ 7 _d_



_−_ 3 _d_ _−_ 11 _d_

_f_ _Z_ ( _z |_ 5)d _z_ +
_−_ 7 _d_ � _−∞_



+ _Pr_ 7



_−d_
� _−_ 5 _d_
�



_−d_ _−_ 9 _d_

_f_ _Z_ ( _z |_ 7)d _z_ +
_−_ 5 _d_ � _−_ 13 _d_



_f_ _Z_ ( _z |_ 7)d _z_
_−_ 13 _d_



where _i_ = 1 _,_ 2 denotes the left and the right parts of the
probability density function, respectively.
The theoretical BER can be derived by the joint probability
density function based on the probability density functions of
the white noise and clipping noise. The white noise and clipping noise can be considered as two independent continuous
random variables _Y_ n and _Y_ c . The white noise coincides with
Gaussian distribution, and its probability density functions
_f_ _Y_ n is equal to 1 _/_ ( _√_ 2 _πσ_ n ) _e_ _[−][y]_ [2] _[/]_ [(2] _[σ]_ n [2] [)] . The probability density

functions of the clipping noise _f_ _Y_ c is equal to Eq. (13). The
random variable of combined noise _Z_ is equal to _Y_ n + _Y_ c, and
its probability density functions _f_ _Z_ can be calculated by



_∞_
_f_ _Z_ ( _z_ ) = _f_ _Y_ n ( _y_ ) _f_ _Y_ c ( _z −_ _y_ )d _y_ (15)
� _−∞_



Substituting _f_ _Y_ n and _f_ _Y_ c into Eq. (15), the probability density
functions _f_ _Z_ can be expressed as



_bk,_ 1

_[y]_ [2] _−_ _[|]_ _[z][−][y][−][µk,]_ [1] _[|]_

2 _σ_ n ~~[2]~~ _e_ 2 _σk,_ ~~[2]~~ 1



_f_ _Z_ ( _z | k_ ) = _A_ _k,_ 1
~~_√_~~ 2 _πσ_ n



+ _∞_
� _z−D_



+ _∞_ _−_ _[y]_ [2]

_e_ 2 _σ_

_z−D_ _k_



2 _σk,_ ~~[2]~~ 1 d _y_



(19)


Fig. 7. Three-dimensional look-up table for BER, spectral efficiency (SE),
and link loss under the optimal clipping ratio.


As shown in Eqs. (17)-(19), the _d_ should be confirmed
before calculating the theoretical error ratios of the three bits
for the PS-8PAM signal. The relationship between _d_ and the
average power of the PS-64QAM signal can be defined as



(16)



_bk,_ 2

_[y]_ [2] _−_ _[|]_ _[z][−][y][−][µk,]_ [2] _[|]_

2 _σ_ n ~~[2]~~ _e_ 2 _σk,_ ~~[2]~~ 2



+ _A_ _k,_ 2
~~_√_~~ 2 _πσ_ n



� _−∞z−D_ _k_



_z−D_ _k_ _−_ _[y]_ [2]

_e_ 2 _σ_

_−∞_



2 _σk,_ ~~[2]~~ 2 d _y_



The BER of the PS-64QAM signal is similar to that of
the decomposed PS-8PAM signal. For the PS-8PAM signal,
the probabilities of the amplitudes are different, which can be
defined as _**P r**_ = [ _Pr_ _±_ 1 _, Pr_ _±_ 3 _, Pr_ _±_ 5 _, Pr_ _±_ 7 ]. The theoretical
error ratio of the first bit for the PS-PAM8 signal can be
calculated by



_d_ =



~~�~~



_P_ PS-64QAM
_._ (20)
4 ~~[�]~~ [3]
_i_ =0 [(2] _[i]_ [ + 1)] [2] _[ ×][ Pr]_ [2] _[i]_ [+1]



�



_−_ 3 _d_

_f_ _Z_ ( _z |_ 3)d _z_

� _−∞_



_−d_

_f_ _Z_ ( _z |_ 1)d _z_ + _Pr_ 3

� _−∞_



_E_ b, 1 = 2



_Pr_ 1



_−_ 7 _d_

_f_ _Z_ ( _z |_ 7)d _z_

� _−∞_



� _−∞−_ 7 _d_



�



+ _Pr_ 5



_−_ 5 _d_

_f_ _Z_ ( _z |_ 5)d _z_ + _Pr_ 7

� _−∞_



(17)
where _d_ is the Euclidean distance. Similarly, the theoretical
error ratio of the second bit can be calculated by



�

�



_E_ b _,_ 2 = 2 _Pr_ 1


+ 2 _Pr_ 3


+ 2 _Pr_ 5



_∞_


3 _d_

��


_∞_


_d_

��



_−d_

_f_ _Z_ ( _z |_ 5)d _z_ + 2 _Pr_ 7

� _−_ 9 _d_



_∞_ _−_ 5 _d_

_f_ _Z_ ( _z |_ 1)d _z_ +
3 _d_ � _−∞_


_∞_ _−_ 7 _d_

_f_ _Z_ ( _z |_ 3)d _z_ +
_d_ � _−∞_



_f_ _Z_ ( _z |_ 1)d _z_

_−∞_



_f_ _Z_ ( _z |_ 3)d _z_

_−∞_



3 _d_

_f_ _Z_ ( _z |_ 7)d _z._

� _−_ 11 _d_



(18)
The theoretical error ratio of the third bit can be calculated by
Eq. (19).



where _P_ PS-64QAM is the average power of the PS-64QAM
signal on the subcarrier, which can be calculated by _α_ [2] _×_
_β_ [2] _× P_ DSCM _/_ ( _N × Loss_ _i_ ). Finally, the theoretical BER of the
PS-64QAM signal on the subcarrier can be calculated by


_E_ b = ( _E_ b, 1 + _E_ b, 2 + _E_ b, 3 ) _/_ 3 _._ (21)


For the PS-64QAM signal, the spectral efficiency corresponds to the specific probabilities _**P r**_ of the amplitudes.
As shown in Eqs. (17)-(19), the _E_ b _, i_ is related to the _**P r**_
(i.e., spectral efficiency) and the _d_ where _i_ is from 1 to 3.
Meanwhile, as Eq. (20) shows, the _d_ is relevant to the _Loss_ _i_
and the _**P r**_ (i.e., spectral efficiency) under a given clipping
ratio. In conclusion, the theoretical BER of the PS-64QAM
signal is determined by the _Loss_ _i_ and spectral efficiency. Fig.
7 depicts the three-dimensional look-up table for BER, spectral
efficiency, and link loss under the optimal clipping ratio for the
flexible PtMP optical networks. In Fig. 4, the optimal clipping
ratio can be confirmed depending on the link losses of the
leaves to achieve the highest capacity limitation of the flexible
PtMP optical networks. The three-dimensional look-up table
is established by Eq. (21) under the optimal clipping ratio. As


**Algorithm 1** Optimization strategy for the capacity of flexible
point-to-multi-point optical networks


**Require:** Subcarrier number _N_ ; link losses _**Loss**_ ; Noise
variance _σ_ n [2] [; Signal power] _[ P]_ [DSCM] [; Targeted BER] _[ BER]_ [T] [;]
Maximum spectral efficiency _SE_ max ; Spectral-efficiency
updating step size ∆ _SE_ ; Three-dimensional look-up tables _**LUT**_ ( _BER, SE, Loss_ ).

**Ensure:** Optimal clipping ratio _η_ opt and optimal spectral efficiencies _**SE**_ .


1: Calculate the effective SNRs _**ESNR**_ of the subcarriers

by Eq. (10) based on subcarrier number _N_, link losses
_**Loss**_, noise variance _σ_ n [2] [, and signal power] _[ P]_ [DSCM] [.]
2: Calculate the optimal clipping ratio _η_ opt by Eq. (12) based
on the _**ESNR**_ .

3: Choose the corresponding three-dimensional look-up table
_LUT_ ( _BER, SE, Loss_ ) based on the optimal clipping
ratio _η_ opt . _▷_ Next, the iterative algorithm is used to find
the optimal _**SE**_ based on _BER_ T and _**Loss**_ in _LUT_ .
4: **Initialize:** _**SE**_ := _SE_ max _×_ ones(1 _, N_ )
5: **for** _i_ = 1 to _N_ **do**
6: **Initialize:** _BER_ _i_ by ( _SE_ _i_ _, Loss_ _i_ ) in _LUT_
7: **while** _BER_ _i_ _> BER_ T **do**

8: Update _SE_ _i_ _←_ _SE_ _i_ _−_ ∆ _SE_
9: Update _BER_ _i_ by ( _SE_ _i_ _, Loss_ _i_ ) in the _LUT_
10: **end while**

11: **end for**

12: **return** Optimal clipping ratio _η_ opt and optimal spectral
efficiencies _**SE**_


Fig. 5 shows, the BER of each subcarrier for the DSCM-based
flexible PtMP optical networks with the clipping operation has
a large margin compared to the 7% FEC limit. Therefore, when
the targeted BER is set to 7% FEC limit, the spectral efficiency
can be further improved for each subcarrier based on the threedimensional look-up table.
**Algorithm 1** shows the proposed optimization strategy
for increasing the capacity of the flexible PtMP optical networks. The input of the algorithm includes the subcarrier
number _N_, link losses _**Loss**_, noise variance _σ_ n [2] [, signal power]
_P_ DSCM, targeted BER _BER_ T, maximum spectral efficiency
_SE_ max, spectral-efficiency updating step size ∆ _SE_, and threedimensional look-up tables _**LUT**_ ( _BER, SE, Loss_ ). The
first step of the proposed algorithm is to calculate the effective
SNRs _**ESNR**_ of the subcarriers by Eq. (10) based on
subcarrier number _N_, link losses _**Loss**_, noise variance _σ_ n [2] [, and]
signal power _P_ DSCM . In the second step, the optimal clipping
ratio _η_ opt is calculated by Eq. (12) based on the _**ESNR**_ .
In the third step, the corresponding three-dimensional look-up
table _LUT_ ( _BER, SE, Loss_ ) is chosen based on the optimal
clipping ratio _η_ opt . The last step uses an iterative algorithm to
find the optimal _**SE**_ based on _BER_ T and _**Loss**_ based on the
_LUT_ . In the iterative algorithm, the spectral efficiency of all
subcarriers is initialized as the maximum spectral efficiency
_SE_ max (i.e., 6bit/symbol for 64QAM). The outer iterations
traverse all the subcarriers to find the optimized spectral
efficiencies _**SE**_ . In the inner iterations, the spectral efficiency



6


Fig. 8. The BERs of the subcarriers for the DSCM-based flexible PtMP
optical networks after improving spectral efficiency by using a conventional
look-up table (LUT) and a new look-up table.


_SE_ _i_ is reduced by the step size ∆ _SE_ each iteration until
the BER updated by ( _SE_ _i_ _, Loss_ _i_ ) using the _LUT_ is lower
than the targeted BER _BER_ T . After outer and inner iterations,
the optimal spectral efficiencies _**SE**_ are obtained for all the
subcarriers of the flexible PtMP optical network. Finally, the
optimal clipping ratio _η_ opt and the optimal spectral efficiencies
_**SE**_ are returned.

Figure 8 depicts the BERs of the subcarriers for the DSCMbased flexible PtMP optical networks after improving spectral
efficiency by using a conventional look-up table and a new
look-up table. For the conventional look-up table, the clipping
noise is assumed to coincide with Gaussian distribution. Based

on the conventional look-up table, the spectral efficiencies for
the 8 subcarriers are set to [5.90, 5.72, 5.49, 5.19, 4.87, 4.54,
4.20, 3.90] bits/symbol, respectively. However, the BERs of
all the subcarriers cannot be under the targeted 7% FEC limit.
Thus, the assumption of Gaussian distribution is not exact for
the clipping noise. For the new look-up table, the clipping
noise coincides with the distribution based on Eq. (13). When
the new look-up table in Fig. 7 is used, the BERs of all the
subcarriers are below and close to the targeted 7% FEC limit.
Therefore, the new look-up table is more precise than the
conventional look-up table.

When the clipping operation is not used, the spectral efficiencies for the 8 subcarriers are set to [4.80, 4.40, 4.00, 3.60,
3.20, 2.80, 2.40, 2.00] bits/symbol, respectively. The corresponding capacity is approximately 217.6Gb/s (i.e. 203.3GB/s
excluding the 7% FEC overhead) for the flexible PtMP optical
networks based on 8 _×_ 8Gbaud DSCM signal. When the new
look-up table is employed, the spectral efficiencies for the 8
subcarriers are set to [5.65, 5.51, 5.27, 5.04, 4.75, 4.38, 4.08,
3.80] bits/symbol, respectively. The corresponding capacity is
approximately 307.84Gb/s (i.e. 287.7GB/s excluding the 7%
FEC overhead). Using the optimal clipping operation and new
look-up table, the capacity of the DSCM-based flexible PtMP
optical networks is approximately 90.4Gb/s higher than that
without clipping operation, which approaches the theoretical


result in Section II. Thus, the optimal clipping operation and
new look-up table can be used to achieve 41% higher capacity.


IV. C ONCLUSION


In this paper, we derive the theoretical capacity limitation
versus the link losses for the flexible PtMP optical networks
based on the entropy-loading DSCM signal. Meanwhile, the
clipping operation with the optimal clipping ratio reduces
the PAPR of the entropy-loading DSCM signal to improve
the effective SNR for approaching the highest capacity limit.
Based on the piecewise power exponential model for the
clipping noise, we establish a three-dimensional look-up table
for bit-error ratio, spectral efficiency, and link loss under the
optimal clipping ratio. Based on the three-dimensional look-up
table, an optimization strategy is proposed to acquire optimal
spectral efficiencies for achieving a higher capacity of the
flexible PtMP optical networks.


R EFERENCES


[1] J. Zhang, G. Li, S. Xing, and N. Chi, “Flexible and adaptive coherent
PON for next-generation optical access network,” _Optical Fiber Tech-_
_nology_, vol. 75, p. 103190, 2023.

[2] M. M. Hosseini, J. Pedro, N. Costa, A. Napoli, J. E. Prilepsky, and
S. K. Turitsyn, “Multi-period Planning in Metro-Aggregation Networks
using Point-to-Multipoint Transceivers,” in _IEEE Global Communica-_
_tions Conference_ . IEEE, 2022, pp. 2921–2926.

[3] M. M. Hosseini, J. Pedro, A. Napoli, N. Costa, J. E. Prilepsky, and
S. K. Turitsyn, “Optimized design of filterless horseshoe networks
exploiting point-to-multipoint coherent transceivers,” _Journal of Optical_
_Communications and Networking_, vol. 15, no. 9, pp. 569–578, 2023.

[4] J. B¨ack, P. Wright, J. Ambrose, A. Chase, M. Jary, F. Masoud, N. Sugden, G. Wardrop, A. Napoli, J. Pedro _et al._, “CAPEX savings enabled
by point-to-multipoint coherent pluggable optics using digital subcarrier
multiplexing in metro aggregation networks,” in _European Conference_
_on Optical Communications_ . IEEE, 2020, pp. 1–4.

[5] L. A. Campos, Z. Jia, H. Zhang, and M. Xu, “Coherent optics for
access from P2P to P2MP,” _Journal of Optical Communications and_
_Networking_, vol. 15, no. 3, pp. A114–A123, 2023.

[6] R. Li, Q. Lv, and Z. Zhu, “On the Network Planning of Wavelength
Switched Optical Networks with P2MP Transceivers,” _Journal of Light-_
_wave Technology_, 2023.

[7] E. Wong, “Next-generation broadband access networks and technologies,” _Journal of Lightwave Technology_, vol. 30, no. 4, pp. 597–608,
2011.

[8] F. J. Effenberger, “PON standardisation status and future prospects,” in
_45th European Conference on Optical Communication (ECOC 2019)_ .
IET, 2019, pp. 1–3.

[9] J.-i. Kani and D. van Veen, “Current TDM-PON Technologies,” in
_Springer Handbook of Optical Networks_ . Springer, 2020, pp. 849–
870.

[10] W. J. Shan, “The outlook for PON standardization: a tutorial,” _Journal_
_of Lightwave Technology_, vol. 38, no. 1, pp. 31–42, 2019.

[11] J.-i. Kani, J. Terada, K.-I. Suzuki, and A. Otaka, “Solutions for future
mobile fronthaul and access-network convergence,” _Journal of Light-_
_wave Technology_, vol. 35, no. 3, pp. 527–534, 2017.

[12] D. Schaber, P. Schulte, S. Calabr`o, G. Caruso, and M. Kuschnerov,
“PON Downstream Scheme Supporting Simultaneously Different ONU
Categories,” _IEEE Photonics Technology Letters_, vol. 35, no. 21, pp.
1171–1174, 2023.

[13] I. Dias, L. Ruan, C. Ranaweera, and E. Wong, “From 5G to beyond:
Passive optical network and multi-access edge computing integration
for latency-sensitive applications,” _Optical Fiber Technology_, vol. 75, p.
103191, 2023.

[14] D. Larrabeiti, L. M. Contreras, G. Otero, J. A. Hern´andez, and J. P.
Fernandez-Palacios, “Toward end-to-end latency management of 5G
network slicing and fronthaul traffic,” _Optical Fiber Technology_, vol. 76,
p. 103220, 2023.



7


[15] S. Bidkar, K. Christodoulopoulos, T. Pfeiffer, and R. Bonk, “Evaluating
Bandwidth Efficiency and Latency of Scheduling Schemes for 5G
Fronthaul over TDM-PON,” in _2022 European Conference on Optical_
_Communication (ECOC)_ . IEEE, 2022, pp. 1–4.

[16] H. Sun, M. Torbatian, M. Karimi, R. Maher, S. Thomson, M. Tehrani,
Y. Gao, A. Kumpera, G. Soliman, A. Kakkar _et al._, “800G DSP ASIC
design using probabilistic shaping and digital sub-carrier multiplexing,”
_Journal of Lightwave Technology_, vol. 38, no. 17, pp. 4744–4756, 2020.

[17] D. Welch, A. Napoli, J. B¨ack, S. Buggaveeti, C. Castro, A. Chase,
X. Chen, V. Dominic, T. Duthel, T. A. Eriksson _et al._, “Digital subcarrier
multiplexing: enabling software-configurable optical networks,” _Journal_
_of Lightwave Technology_, vol. 41, no. 4, pp. 1175–1191, 2022.

[18] D. Che and W. Shieh, “Approaching the capacity of colored-SNR
optical channels by multicarrier entropy loading,” _Journal of Lightwave_
_Technology_, vol. 36, no. 1, pp. 68–78, 2018.

[19] D. Welch, A. Napoli, J. B¨ack, W. Sande, J. Pedro, F. Masoud, C. Fludger,
T. Duthel, H. Sun, S. J. Hand _et al._, “Point-to-multipoint optical
networks using coherent digital subcarriers,” _Journal of Lightwave_
_Technology_, vol. 39, no. 16, pp. 5232–5247, 2021.

[20] Z. Xing, K. Zhang, X. Chen, Q. Feng, K. Zheng, Y. Zhao, Z. Dong,
J. Zhou, T. Gui, Z. Ye _et al._, “First Real-time Demonstration of 200G
TFDMA Coherent PON using Ultra-simple ONUs,” in _Optical Fiber_
_Communication Conference_ . Optica Publishing Group, 2023, pp.
Th4C–4.

[21] H. Wang, J. Zhou, Z. Xing, Q. Feng, K. Zhang, K. Zheng, X. Chen,
T. Gui, L. Li, J. Zeng, J. Yang, W. Liu, C. Yu, and Z. Li, “FastConvergence Digital Signal Processing for Coherent PON Using Digital
SCM,” _Journal of Lightwave Technology_, vol. 41, no. 14, pp. 4635–4643,
2023.

[22] Y. Fan, M. Fu, H. Jiang, X. Liu, Q. Liu, Y. Xu, L. Yi, W. Hu,
and Q. Zhuge, “Point-to-Multipoint Coherent Architecture with Joint
Resource Allocation for B5G/6G Fronthaul,” _IEEE Wireless Communi-_
_cations_, vol. 29, no. 2, pp. 100–106, 2022.

[23] D. Welch, A. Napoli, J. B¨ack, N. Swenson, W. Sande, J. Pedro,
F. Masoud, A. Chase, C. Fludger, H. Sun _et al._, “Digital subcarriers: A
universal technology for next generation optical networks,” in _Optical_
_Fiber Communication Conference_ . Optica Publishing Group, 2022, pp.
Tu3H–1.

[24] H. Wang, J. Zhou, J. Wei, W. Mo, Y. Feng, W. Liu, C. Yu, and
Z. Li, “Record Capacity-Reach of C band IM/DD Optical Systems over
Dispersion-Uncompensated Links,” in _CLEO: Science and Innovations_ .
Optica Publishing Group, 2022, pp. SM2J–6.

[25] J. Zhou, L. Li, J. He, X. Lu, Y. Bo, G. Wang, Y. Huang, G. Liu, Y. Lu,
S. Gao _et al._, “Clipping discrete multi-tone for peak-power-constraint
IM/DD optical systems,” _Science China Information Sciences_, vol. 66,
no. 5, p. 152302, 2023.

[26] B. M. Oliveira, M. S. Neves, F. P. Guiomar, M. C. Medeiros, and P. P.
Monteiro, “ML-based Optimization of Geometric Constellation Shaping
for Unamplified Coherent Optical Systems,” in _2023 23rd International_
_Conference on Transparent Optical Networks (ICTON)_ . IEEE, 2023,
pp. 1–4.

[27] J. Zhou, J. He, X. Lu, G. Wang, Y. Bo, G. Liu, Y. Huang, L. Li,
C. Yang, H. Wang _et al._, “100G fine-granularity flexible-rate passive
optical networks based on discrete multi-tone with PAPR optimization,”
_Journal of Optical Communications and Networking_, vol. 14, no. 11,
pp. 944–950, 2022.

[28] P. Parolari, A. Gatto, C. Neumeyr, and P. Boffi, “Flexible transmitters
based on directly modulated VCSELs for next-generation 50G passive
optical networks,” _Journal of Optical Communications and Networking_,
vol. 12, no. 10, pp. D78–D85, 2020.


