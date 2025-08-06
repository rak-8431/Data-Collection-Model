**Discover the world's research**

  * Home
  * Communication Systems
  * Engineering
  * Communication Engineering
  * Optical Engineering
  * Satellite Communication

ArticlePDF Available

# A review of link budget analysis of satellite communication systems

  * September 2023
  * Applied and Computational Engineering 12(1):238-243

DOI:10.54254/2755-2721/12/20230355

Authors:

Jinbao Li

Jinbao Li

  * This person is not on ResearchGate, or hasn't claimed this research yet.

Download full-text PDFRead full-text

Download full-text PDF

Read full-text

Download citation

Copy link Link copied

* * *
Read full-text

Download citation

Copy link Link copied

## Abstract

At present, the link budget of satellite systems has become an essential part of the engineering design of satellite communication systems.
Through the link budget, the performance of communication equipment and the loss of signal attenuation and interference during transmission
can be comprehensively analysed, and the equipment resource configuration and device parameters can be continuously optimised to meet the
user's communication capacity and quality requirements while leaving appropriate margins. This study aims to explore the link budget of the
satellite system, study the parameters, channel characteristics and application of the satellite link budget, and provide a theoretical
basis and practical reference for the design and performance optimisation of the satellite communication system. Firstly, the research
background and significance of satellite communication links are introduced, and the characteristics and advantages of other communication
systems are analysed and compared from multiple dimensions. The main factors affecting the link budget, such as path loss, related
atmospheric attenuation, and carrier-to-noise ratio, were mainly discussed using the parameter estimation method and comparative analysis.
Then, from the perspective of channel characteristics, the critical issues of satellite link budget, including signal-to-noise ratio, code
rate and other factors, are discussed. Based on the above research, this paper summarises the performance evaluation of satellite
communication systems and provides a reference for practical applications.

**Discover the world's research**

  * 25+ million members
  * 160+ million publication pages
  * 2.3+ billion citations

Join for free

Available via license: CC BY 4.0

Content may be subject to copyright.

A review of link budget analysis of satellite communication

systems

Jinbao Li

School of Information, North China University of Technology, Beijing, China,100043

1204954031@qq.com

Abstract. At present, the link budget of satellite systems has become an essential part of the

engineering design of satellite communication systems. Through the link budget, the

performance of communication equipment and the loss of signal attenuation and interference

during transmission can be comprehensively analysed, and the equipment resource configuration

and device parameters can be continuously optimised to meet the user's communication capacity

and quality requirements while leaving appropriate margins. This study aims to explore the link

budget of the satellite system, study the parameters, channel characteristics and application of

the satellite link budget, and provide a theoretical basis and practical reference for the design and

performance optimisation of the satellite communication system. Firstly, the research

background and significance of satellite communication links are introduced, and the

characteristics and advantages of other communication systems are analysed and compared from

multiple dimensions. The main factors affecting the link budget, such as path loss, related

atmospheric attenuation, and carrier-to-noise ratio, were mainly discussed using the parameter

estimation method and comparative analysis. Then, from the perspective of channel

characteristics, the critical issues of satellite link budget, including signal-to-noise ratio, code

rate and other factors, are discussed. Based on the above research, this paper summarises the

performance evaluation of satellite communication systems and provides a reference for

practical applications.

Keywords: satellite systems, link budget, signal transmission, Modulation optimisation,

Frequency planning.

1. Introduction
Satellite communication involves transmitting or reflecting radio waves between multiple ground

stations, utilising artificial earth satellites as relay stations.

Compared with other communication methods, satellite communication has the following

characteristics:

The first one is that the communication distance is long, and the cost of building the station has

nothing to do with the communication distance. Secondly, Flexible networking is convenient for

multiple access connections and large communication capacity. Then another characteristic is that the

quality of communication lines is stable and reliable. Finally, the last notable feature is good

manoeuvrability [1].

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

©  2023  The Authors.  This  is  an  open  access  article  distributed  under  the  terms  of  the  Creative  Commons  Attribution  License
4.0

(https://creativecommons.org/licenses/by/4.0/).

238

Therefore, satellite communication has developed rapidly in recent years and has become one of the

most potent modern means of communication, playing an essential role in satellite television,

broadcasting, communication and multimedia systems. When carrying out satellite communication,

proper planning and design of satellite transmission links is an essential basis for satellite users to ensure

the system’s stability.

Before planning the satellite link system, it is necessary to calculate the link and reasonably equip

the ground station equipment according to the calculation results so that the equipment parameters can

not only meet the communication needs but also save costs.

The link budget can be summarised as a basis for weighing gains and losses

Detailed ratios of transmitter and receiver, noise sources and signal gain and attenuation, and the

impact of each device on the overall link process.

2. Relevant parameters and influencing factors 
2.1. Basic path loss

2.1.1. Free space path loss. The basic path loss mainly covers two parts: free space propagation loss

between satellite-ground links and shadow fading [2].

Radio waves usually propagate in free space in the form of electromagnetic waves. The energy of

electromagnetic waves during the propagation process will spread with the increase of propagation

distance, and the propagation loss generated is called free space path loss. The propagation distance of

radio waves is  (km), the carrier frequency is  (GHz), and the free space path loss is  (dB) can

be expressed as

(,) = 32.45 +20 () + 20 () (1)

For satellite-ground communication systems, the distance from the satellite  can be determined by

the satellite altitude  (km) and the elevation angle  (°) can be expressed as

=

sin+ℎ

+ 2ℎ.  (2)

Among them, the radius of the earth  is 6371km.

2.1.2. Shadow fading. Shadow fading refers to the signal fading caused by enormous obstacles

absorbing and diverging signal energy during satellite wireless signal transmission. The shadow fading

model follows a log-normal distribution, which, when measured in dB, is a normal distribution with a

mean of zero and a standard deviation of :

~(0, 

) (3)

Among them, N represents a normal distribution.

2.2. Atmospheric attenuation

Atmospheric attenuation refers to the signal attenuation phenomenon caused by the scattering and

absorption of atmospheric molecules when radio waves propagate in the air. Atmospheric attenuation is

affected by factors such as frequency, distance, weather conditions, etc. For example, as the frequency

increases, atmospheric attenuation increases. In severe weather conditions such as thunderstorms and

haze, atmospheric attenuation is more serious [3].

2.3. Carrier signal-to-noise ratio

The signal-to-noise ratio is the ratio of useful signal power to noise signal power (in the same frequency

band), and the size of SNR is the decisive factor for whether we can accurately extract useful information

from the received wireless signal. A commonly used representation that represents the ratio of signal

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

239

energy to noise power spectral density in each bit of time. Different signal modulation methods have

different signal-to-noise ratios. That is, the bit error rate performance that can be achieved is different,

so there are different ones.

For QPSK, the most commonly used modulation method in satellite communications, If the required

bit error rate is not higher than10, The required signal [/] is 9.598dB. This value is usually 10dB

in the satellite communication link budget.

2.4. Simplified handling of interference estimation

In link budget calculation, in addition to the C/T or C/N of the uplink and downlink, factors such as

cross-polarization interference, adjacent satellite interference, and intermodulation interference should

also be considered. When considering cross-polarization interference, the ratio of the power spectral

density of the interfered signal to that of the interference signal, as well as the comprehensive effects of

the polarisation isolation of the ground antenna and the satellite transceiver antenna, should be

considered. Assuming that two polarisation transceivers have the same operating status, and both

polarisation carriers only occupy the average power of the transceiver, the carrier-to-interference ratio

of cross-polarization interference can be simplified as the comprehensive impact of the antenna

polarisation isolation. In general, in adjacent satellite interference, downlink interference plays a

decisive role. The C/I of adjacent satellite interference is determined by the ratio of the downlink EIRP

spectral density of the two carriers at the receiving site and the difference in off-axis gain of the receiving

antenna (the difference between the maximum receiving gain of the ground antenna pointing to the

satellite and the off-axis receiving gain pointing to the adjacent satellite). The calculation of the above

three interference factors is difficult to obtain accurate results due to insufficient data. As the impact of

these factors on the link budget result is limited, a simplified estimation method is usually adopted,

which only calculates the comprehensive C/N of the uplink and downlink and then subtracts 0.5 to 2dB

of interference factors or does not deduct at all. The link budget estimation result obtained in this way

generally has an error within 1dB compared to the different results calculated by various satellite

companies [4].

3. Coding analysis 
3.1. Overall overview

In digital satellite communication systems, in order to improve the transmission quality of information

and improve the performance of the system, bit error rate and channel coding is usually used. Due to the

influence of noise and interference in the actual channel, bit errors will inevitably occur during

transmission. In memoryless channels, noise affects each transmission element independently and

randomly, so errors occur independently and randomly in the received sequence. The use of forward

error correction coding (FEC) can effectively correct such errors.

Commonly used FECs are packet codes and convolutional codes and their cascading use. At present,

the most widely used binary block code in satellite communication is BCH code, and the multi-base

block code is RS code. For convolutional codes with too long a constraint length, in the case that the bit

error rate is low, the convolutional code and Viterbi decoding algorithm are not only simple in

equipment but also suitable for high information rates. They can be closely combined with demodulation

algorithms through soft decision decoding to significantly reduce the demodulation detection threshold

[5].

3.2. Convolutional encoding

Convolutional codes are dust-producing sequences of sent information through a linear, finite-state shift

register. The convolutional code gives three integers n, k, and K description, where k/n represents the

encoding efficiency of the packet code (the information contained in each encoded bit); K is called the

constraint length and represents the number of stages of the k-tuple in the encoding shift register. The

encoder of the convolutional code has memory. That is, the n-tuple produced by the convolution

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

240

encoding process is not only a function of the input k tuple but also a function of the previous K-1 input

k tuple. In practice, n and k often take smaller values, and the ability and complexity of coding are

controlled by changes in k [6].

In satellite communication systems, short-constraint length convolutional codes with a code rate of

1/2 or 3/4 are mostly used as the internal codes of FEC or cascade codes, and the reasons for this analysis

are rough as follows:

Firstly, in the case of medium signal-to-noise ratio, the short-constraint-length convolutional code

using soft decision Viterbi decoding has a higher coding gain than the packet code of the same code rate,

the implementation is simple, and the decoding delay is not significant.

Secondly, convolutional codes with a code rate of less than 1/2 decrease rapidly with the further

decrease of the code rate, while the coding gain does not increase significantly. Therefore, convolutional

codes with a bit rate of less than 1/2 are rarely used.

Finally, due to the continuous improvement of the information rate, it is necessary to adopt a pattern

with a high bit rate and good performance. The truncated convolutional code with a code rate of 1/2 has

a higher bitrate, the implementation is simple, and the performance is better than other 1/V (v>2)

truncated codes, so more 1/2 truncated convolutional codes are used. The cut-off Shortcodes, together

with 1/2 codes, also provide easy adaptive bitrate adjustment [7].

3.3. Viterbi decoding

The decoding of convolutional codes is divided into two categories: algebraic decoding and probabilistic

decoding. Algebraic decoding is rarely used at present because it needs to make full use of convolutional

codes. Among the probability decoding, Viterbi decoding is widely used in satellite communication

equipment. When the length of the coding constraint is not too large, or the bit error rate requirements

are not too high (about 10~), its equipment is relatively simple, the calculation speed is fast, and it can

currently achieve tens of megabits or even hundreds of megabits per second, so it is especially suitable

for correcting random errors in the satellite near-white noise channel [8].

Viterbi decoding is further divided into the hard decision (i.e., using a two-level quantisation decision)

and soft decision (i.e., using a multilevel quantisation decision) s.

Through theoretical calculations, it can be obtained: the use of soft decision decoding is higher than

the gain obtained by hard decision decoding, and the more quantisation levels are used, the greater the

gain obtained, but this means that the complexity of the decoder increases, and the soft decision gain

increases very slowly after greater than eight-level quantisation, so eight-level quantisation is generally

used, and the decoder is not too complicated, and there is a soft decision gain of 2dB.

3.4. Combined use

Combining convolutional code and Viterbi decoding has become almost a universal standard for satellite

communications. Intelsat/International China Excellent Master's Dissertation Full-text Database No. 51,

2011 Information Technology Series 1136-540-48 INTELSAT IESS 308/309 standard, using a Viterbi

code with a limited length of 7. It provides very useful encoding gain, and its short decoding delay and

error burst to make it ideal for low-rate encoded speech applications. For all encoding rates, its short

limit length is a fixed value of 7. Choose a different encoding rate (1/2,3/4 or 7/8); the user exchanges

the bandwidth expansion with the coding gain. Encoding rate 1/2 provides the best improvement in bit

error rate but multiplies the transmission rate, so the bandwidth consumed by the signal also doubles. In

some extreme cases, an encoding rate of 7/8 provides the most appropriate performance improvement

but only extends the transmission bandwidth by 14%. A major advantage of Viterbi's decoding method

is that the performance is independent of the data rate, and there is no significant threshold effect [9].

3.5. The reed-solomon code

The Reed-Solomon code (R-S) is a linear grouping code based on symbols on the finite field GF(2b);

each symbol consists of bits with a code length N=2b-1, an information symbol length of K, and a coding

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

241

rate R=K/N. If we assume that the minimum code distance of the RS (N, K) code is d, then d=N-K+1,

and the error correction ability of this code is t=0.5(N-K).

The main reasons why RS codes are widely used and used as foreign codes are:

Firstly, it has good distance characteristics and is a maximum distance division code.

Secondly, there is an effective hard judgment decoding rule, which makes RS codes with longer

codes practical. We know you can only achieve considerable coding gain at high bit rates when you

have a long code length. Therefore, in actual use, it is desirable to use a more extended code.

Thirdly, since the RS code is a symbol code built on a valid domain, it is convenient to integrate and

improve the working speed. At present, the practical RS code machine has reached hundreds of

megabytes.

Fourthly, RS code has a strong ability to correct burst errors, and both the Viterbi decoder and

satellite fading channel output errors are multi-burst errors, so it is very suitable for the RS decoder.

Finally, the bit error rate performance curve of the RS code on the AWGN channel is at E/N. Higher

is steeper, so its excellent error correction performance can only be reflected in the case of a higher

signal-to-noise ratio, so it is mostly used as an external code [10].

3.6. Chapter summary

Channel coding is the key technology to improve system performance; satellite communication often

uses forward error correction (FEC) technology to achieve channel coding; this chapter first for

INTELSAT recommended for fixed satellite communication convolutional code and Viterbi decoding

analysis, respectively give the principle and some cases of application, and introduce the cascade use of

the two. Then, the application of RS coding is introduced and analysed.

4. Conclusion
Through the analysis of the influencing factors of the link budget of satellite communication, this paper

introduces the main attenuation and interference losses in the process of radio wave transmission and

summarises the main influencing factors to meet the communication capacity and quality requirements

of users while leaving appropriate margins. This paper does not carry out a specific quantitative analysis

but only proposes a comprehensive consideration of the above factors. Then, the important coding

methods are discussed and analysed, including convolutional code, Viterbi decoding, and The Reed-

Solomon code, which provides a theoretical basis and practical reference for the design and performance

optimisation of satellite communication systems. However, for each channel coding method, an exact

bit error rate formula cannot be given like the modulation method, nor can only the theoretical curve be

given, which varies with different coding construction methods. Judging the advantages and

disadvantages of a coding method can only rely on the closer to the Shannon limit, the better. Still, the

practical application also needs to consider the complexity of the equipment implementation, and the

two factors of the performance of the system and the complexity of the equipment should be

comprehensively evaluated. As technology continues to advance, satellite communication is becoming

more diverse and efficient. High-throughput satellite systems with flexible coverage and low cost per

bandwidth are gaining popularity and driving the development of higher frequency bands and diversified

orbits. The progress of multi-beam antennas and communication loads is also contributing to the growth

of satellite communication capabilities. With the continuous breakthrough of cutting-edge technology,

satellite communication will continue to evolve in a more intelligent direction in the future.

References

[1] Li Zhiguo; WEI Ying; Command Information System and Technology, 2014(01 VO 5): 73-76+82.

[2] LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing

University of Aeronautics and Astronautics, 2012.

[3] Influence of antenna characteristics on antenna noise temperature and system signal-to-noise

ratio[J].Journal of Space Electronics & Telemetry, 1961, SET-7(3): 71–79.

[4] Ning Haibin. Radio and Television Information, 2010(6): 87–91.

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

242

[5] MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for

high-orbit satellite communication system[J].Digital Communication World, 2012(7): 65–68.

[6] H. Attar, E. S. Abass, M. Al-Nairat and A. Alrosan, "Convolutionally coded Wideband Code

Division Multiple Access in 6G LEO Satellite Communication System," 2022 International

Engineering Conference on Electrical, Energy, and Artificial Intelligence (EICEEAI), Zarqa,

Jordan, 2022, pp. 1-5, doi: 10.1109/EICEEAI56378.2022.10050493.

[7] Yeon-Mo Yang, Soeun Kim and C. G. Lee, "Performance of an indoor optical wireless

communication system employing convolutional encoding," 2012 Photonics Global

Conference (PGC), Singapore, 2012, pp. 1-3, doi: 10.1109/PGC.2012.6457969.

[8] R. Samy and A. Mahran, "Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe

Weather Conditions," 2020 12th International Conference on Electrical Engineering

(ICEENG), Cairo, Egypt, 2020, pp. 203-207, doi: 10.1109/ICEENG45378.2020.9171745.

[9] T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding

with diversity combining for multi-beam mobile satellite communication systems," in IEEE

Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi

10.1109/49.345872.

[10] Y. Liu, Y. Guan, J. Zhang, G. Wang and Y. Zhang, "Reed-Solomon Codes for Satellite

Communications," 2009 IITA International Conference on Control, Automation and Systems

Engineering (case 2009), Zhangjiajie, China, 2009, pp. 246-249, doi: 10.1109/CASE.2009.30.

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

243

ResearchGate has not been able to resolve any citations for this publication.

Convolutionally coded Wideband Code Division Multiple Access in 6G LEO Satellite Communication System

Conference Paper

Full-text available

  * Nov 2022

  * Hani Attar
  * Eman S. Abass
  * Mohammad Al-Nairat
  * Ayat Alrosan

View

Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe Weather Conditions

Conference Paper

  * Jul 2020

  * Ramy Samy
  * Ashraf Mahran

View

Performance of an indoor optical wireless communication system employing convolutional encoding

Conference Paper

  * Dec 2012

  * Yeon-Mo Yang
  * Soeun Kim
  * Chung Ghiu Lee

The optical wireless communication attracts much attention as an option for the indoor mobile communication technology. It utilizes the
optical transmitter as a carrier source and photodiodes in the transmitted wavelength range as a signal detector. An indoor optical wireless
communication system using convolutional coding is demonstrated by computer simulation. The data stream is coded into a convolutional code
and then modulates the light from a optical transmitter. In this paper, we consider the convolutional encoding with k=1, n=2, K=3. In the
receiver, a photodiode senses the optical signals transmitted from the optical transmitter and the received electrical signal is amplified.
And then, the digital data is decoded. The simulation results show that the BER performance is improved by the convolutional
encoding/decoding algorithm. The soft decision algorithm provides the BER improvement of approximately 2 dB compared to the hard decision
algorithm.

View

Show abstract

Reed-Solomon Codes for Satellite Communications

Article

  * Jul 2009

  * Yongmei Liu
  * Yong Guan
  * Jie Zhang
  * Yan Zhang

In the fields of mobile phone and satellite communications, the quality of data transmission is required highly. In view of the hard space
environment of high radiation for satellite, the hardening of anti-radiation must be considered during satellite communications for avoiding
the phenomenon which influences communication or error, such as the SEU. Response to the request of the Consultative committee for Space
Data Systems (CCSDS) which adopts the approach of Reed-Solomon channel coding which has a strong ability of signal error correction, the
encoding form of RS (255,223) codes is analyzed and the error-correcting capabilities of RS (255,223) is simulated. Experimental results
show that RS (255,223) code can correct the 16 error characters synchronously.

View

Show abstract

Research on key technology of small satellite communication system

  * Jan 2012

  * Li Wenna

LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing University of Aeronautics and Astronautics, 2012.

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio

  * Jan 1961
  * 71-79

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio[J].Journal of Space Electronics &
Telemetry, 1961, SET-7(3): 71-79.

Radio and Television Information

  * Jan 2010
  * 87-91

  * Ning Haibin

Ning Haibin. Radio and Television Information, 2010(6): 87-91. Proceedings of the 2023 International Conference on Mechatronics and Smart
Systems DOI: 10.54254/2755-2721/12/20230355

Development of link budget software package for high-orbit satellite communication system

  * Jan 2012
  * 65-68

  * Meng
  * Wang Hui
  * Jianfeng
  * Yachong Xu

MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for high-orbit satellite communication system[J].Digital
Communication World, 2012(7): 65-68.

Soft-decision Viterbi decoding with diversity combining for multi-beam mobile satellite communication systems

  * Feb 1995
  * IEEE J SEL AREA COMM
  * 285-290

  * T Sakai
  * K Kobayashi
  * S Kubota
  * M Morikura
  * S Kato

T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding with diversity combining for multi-beam mobile
satellite communication systems," in IEEE Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi
10.1109/49.345872.

Powered By

10

Hire top scientific talent with ResearchGate

Share

Next

Stay

## Recommended publications

Discover more about: Satellite Communication

Article

Full-text available

### Open-Loop Precoding Scheme for Multi-beam Mobile Satellite Communication Systems

June 2019

  * Zeliang An
  * Gaojun Song
  * Huihui Chen

Multi-beam joint precoding technique has received significant attention since its capability of improving the transmission rate in multi-
beam satellite system. Existing works on precoding technique assume the availability of accurate channel-state information (CSI) at the
satellite transmitter. Unfortunately, the precoding method has suffered considerable limitations due to the huge transmission ... [Show full
abstract] delay in mobile satellite communication system. To deal with the problem, this paper proposes an open-loop multi-beam joint
precoding scheme. This state-of-the-art strategy compensates for the drawbacks of the conventional precoding schemes. In addition, an
optimal power allocation scheme is also presented to put the system resource to good use and further eliminate the effects of inter-beam
interference as well as channel fading. Simulation results demonstrate substantial performance gains compared with traditional frequency
reuse scheme.

View full-text

Preprint

### Rate-Splitting Multiple Access for Multigateway Multibeam Satellite Systems with Feeder Link Interfe...

February 2021

  * Zhi Wen Si
  * Longfei Yin
  * Bruno Clerckx

This paper studies the precoder design problem of achieving max-min fairness (MMF) amongst users in multigateway multibeam satellite
communication systems with feeder link interference. We propose a beamforming strategy based on a newly introduced transmission scheme known
as rate-splitting multiple access (RSMA). RSMA relies on multi-antenna rate-splitting at the transmitter and successive ... [Show full
abstract] interference cancellation (SIC) at the receivers, such that the intended message for a user is split into a common part and a
private part and the interference is partially decoded and partially treated as noise. In this paper, we formulate the MMF problem subject
to per-antenna power constraints at the satellite for the system with imperfect channel state information at the transmitter (CSIT). We also
consider the case of two-stage precoding which is assisted by on-board processing (OBP) at the satellite. Numerical results obtained through
simulations for RSMA and the conventional linear precoding method are compared. When RSMA is used, MMF rate gain is promised and this gain
increases when OBP is used. RSMA is proven to be promising for multigateway multibeam satellite systems whereby there are various practical
challenges such as feeder link interference, CSIT uncertainty, per-antenna power constraints, uneven user distribution per beam and frame-
based processing.

Read more

Article

### Bulk transfer protocols on satellite link - Study within the OSI reference model

January 1983

  * I. Valet

Since satellite systems, such as TELECOM1 in France, are available for data transmission, new protocols need to be designed to fit the
requirements of satellite communication systems and to offer specific facilities to the users. The main features of these new transmission
protocols, as they have been specified by NADIR studies, are described. Next, the reasons for choosing to study these ... [Show full
abstract] protocols within the OSI Reference Model are explained. A detailed study about introducing the protocol mechanisms described above
in the OSI Reference model layers is then presented. Different approaches are presented, and the solutions studied are appraised in terms of
efficiency, and of conformity to the OSI Reference Model. Finally, the experiments planned by NADIR are mentionned.

Read more

Article

### Rate-Splitting Multiple Access for Multigateway Multibeam Satellite Systems With Feeder Link Interfe...

March 2022 · IEEE Transactions on Communications

  * Zhi Wen Si
  * Longfei Yin
  * Bruno Clerckx

This paper studies the precoder design problem of achieving max-min fairness (MMF) amongst users in multigateway multibeam satellite
communication systems with feeder link interference. We propose a beamforming strategy based on a newly introduced transmission scheme known
as rate-splitting multiple access (RSMA). RSMA relies on multi-antenna rate-splitting at the transmitter and successive ... [Show full
abstract] interference cancellation (SIC) at the receivers, such that the intended message for a user is split into a common part and a
private part and the interference is partially decoded and partially treated as noise. In this paper, we formulate the MMF problem subject
to per-antenna power constraints at the satellite for the system with imperfect channel state information at the transmitter (CSIT). We also
consider the case of two-stage precoding which is assisted by on-board processing (OBP) at the satellite. Numerical results obtained through
simulations for RSMA and the conventional linear precoding method are compared. When RSMA is used, MMF rate gain is promised and this gain
increases when OBP is used. RSMA is proven to be promising for multigateway multibeam satellite systems whereby there are various practical
challenges such as feeder link interference, CSIT uncertainty, per-antenna power constraints, uneven user distribution per beam and frame-
based processing.

Read more

Last Updated: 06 Aug 2025

Interested in research on Satellite Communication?

Join ResearchGate to discover and stay up-to-date with the latest research from leading experts in **Satellite Communication** and many
other scientific topics.

Join for free

**ResearchGate iOS App**

Get it from the App Store now.

Install

Keep up with your stats and more

Access scientific knowledge from anywhere

  * Home
  * Communication Systems
  * Engineering
  * Communication Engineering
  * Optical Engineering
  * Satellite Communication

# A review of link budget analysis of satellite communication systems

  * September 2023
  * Applied and Computational Engineering 12(1):238-243

DOI:10.54254/2755-2721/12/20230355

Authors:

Jinbao Li

Jinbao Li

  * This person is not on ResearchGate, or hasn't claimed this research yet.

Download full-text PDFRead full-text

# A review of link budget analysis of satellite communication systems

  * September 2023
  * Applied and Computational Engineering 12(1):238-243

DOI:10.54254/2755-2721/12/20230355

Authors:

Jinbao Li

Jinbao Li

  * This person is not on ResearchGate, or hasn't claimed this research yet.

  * September 2023
  * Applied and Computational Engineering 12(1):238-243

DOI:10.54254/2755-2721/12/20230355

  * September 2023
  * Applied and Computational Engineering 12(1):238-243

DOI:10.54254/2755-2721/12/20230355

Authors:

Jinbao Li

Jinbao Li

  * This person is not on ResearchGate, or hasn't claimed this research yet.

Jinbao Li

Jinbao Li

  * This person is not on ResearchGate, or hasn't claimed this research yet.

Jinbao Li

Jinbao Li

  * This person is not on ResearchGate, or hasn't claimed this research yet.

Jinbao Li

Jinbao Li

Jinbao Li

Jinbao Li

Jinbao Li

Jinbao Li

Jinbao Li

Jinbao Li

Jinbao Li

Jinbao Li

  * This person is not on ResearchGate, or hasn't claimed this research yet.

Jinbao Li

  * This person is not on ResearchGate, or hasn't claimed this research yet.

Jinbao Li

  * This person is not on ResearchGate, or hasn't claimed this research yet.

Jinbao Li

  * This person is not on ResearchGate, or hasn't claimed this research yet.

Jinbao Li

  * This person is not on ResearchGate, or hasn't claimed this research yet.

Jinbao Li

  * This person is not on ResearchGate, or hasn't claimed this research yet.

Jinbao Li

  * This person is not on ResearchGate, or hasn't claimed this research yet.

Jinbao Li

  * This person is not on ResearchGate, or hasn't claimed this research yet.

Jinbao Li

Jinbao Li

  * This person is not on ResearchGate, or hasn't claimed this research yet.

  * This person is not on ResearchGate, or hasn't claimed this research yet.

  * This person is not on ResearchGate, or hasn't claimed this research yet.

This person is not on ResearchGate, or hasn't claimed this research yet.

Download full-text PDFRead full-text

Download full-text PDFRead full-text

Download full-text PDFRead full-text

Download full-text PDFRead full-text

Download full-text PDFRead full-text

Download full-text PDF

Read full-text

Download citation

Copy link Link copied

* * *
Read full-text

Download citation

Copy link Link copied

Download full-text PDF

Read full-text

Download citation

Copy link Link copied

* * *
Read full-text

Download citation

Copy link Link copied

Download full-text PDF

Read full-text

Download citation

Copy link Link copied

* * *
Read full-text

Download citation

Copy link Link copied

Download full-text PDF

Read full-text

Download citation

Copy link Link copied

* * *
Read full-text

Download citation

Copy link Link copied

* * *
Read full-text

Download citation

Copy link Link copied

* * *
Read full-text

Download citation

Copy link Link copied

* * *
Read full-text

Download citation

Copy link Link copied

* * *
Read full-text

Download citation

Copy link Link copied

Read full-text

Download citation

Copy link Link copied

## Abstract

At present, the link budget of satellite systems has become an essential part of the engineering design of satellite communication systems.
Through the link budget, the performance of communication equipment and the loss of signal attenuation and interference during transmission
can be comprehensively analysed, and the equipment resource configuration and device parameters can be continuously optimised to meet the
user's communication capacity and quality requirements while leaving appropriate margins. This study aims to explore the link budget of the
satellite system, study the parameters, channel characteristics and application of the satellite link budget, and provide a theoretical
basis and practical reference for the design and performance optimisation of the satellite communication system. Firstly, the research
background and significance of satellite communication links are introduced, and the characteristics and advantages of other communication
systems are analysed and compared from multiple dimensions. The main factors affecting the link budget, such as path loss, related
atmospheric attenuation, and carrier-to-noise ratio, were mainly discussed using the parameter estimation method and comparative analysis.
Then, from the perspective of channel characteristics, the critical issues of satellite link budget, including signal-to-noise ratio, code
rate and other factors, are discussed. Based on the above research, this paper summarises the performance evaluation of satellite
communication systems and provides a reference for practical applications.

**Discover the world's research**

  * 25+ million members
  * 160+ million publication pages
  * 2.3+ billion citations

Join for free

## Abstract

At present, the link budget of satellite systems has become an essential part of the engineering design of satellite communication systems.
Through the link budget, the performance of communication equipment and the loss of signal attenuation and interference during transmission
can be comprehensively analysed, and the equipment resource configuration and device parameters can be continuously optimised to meet the
user's communication capacity and quality requirements while leaving appropriate margins. This study aims to explore the link budget of the
satellite system, study the parameters, channel characteristics and application of the satellite link budget, and provide a theoretical
basis and practical reference for the design and performance optimisation of the satellite communication system. Firstly, the research
background and significance of satellite communication links are introduced, and the characteristics and advantages of other communication
systems are analysed and compared from multiple dimensions. The main factors affecting the link budget, such as path loss, related
atmospheric attenuation, and carrier-to-noise ratio, were mainly discussed using the parameter estimation method and comparative analysis.
Then, from the perspective of channel characteristics, the critical issues of satellite link budget, including signal-to-noise ratio, code
rate and other factors, are discussed. Based on the above research, this paper summarises the performance evaluation of satellite
communication systems and provides a reference for practical applications.

## Abstract

At present, the link budget of satellite systems has become an essential part of the engineering design of satellite communication systems.
Through the link budget, the performance of communication equipment and the loss of signal attenuation and interference during transmission
can be comprehensively analysed, and the equipment resource configuration and device parameters can be continuously optimised to meet the
user's communication capacity and quality requirements while leaving appropriate margins. This study aims to explore the link budget of the
satellite system, study the parameters, channel characteristics and application of the satellite link budget, and provide a theoretical
basis and practical reference for the design and performance optimisation of the satellite communication system. Firstly, the research
background and significance of satellite communication links are introduced, and the characteristics and advantages of other communication
systems are analysed and compared from multiple dimensions. The main factors affecting the link budget, such as path loss, related
atmospheric attenuation, and carrier-to-noise ratio, were mainly discussed using the parameter estimation method and comparative analysis.
Then, from the perspective of channel characteristics, the critical issues of satellite link budget, including signal-to-noise ratio, code
rate and other factors, are discussed. Based on the above research, this paper summarises the performance evaluation of satellite
communication systems and provides a reference for practical applications.

## Abstract

At present, the link budget of satellite systems has become an essential part of the engineering design of satellite communication systems.
Through the link budget, the performance of communication equipment and the loss of signal attenuation and interference during transmission
can be comprehensively analysed, and the equipment resource configuration and device parameters can be continuously optimised to meet the
user's communication capacity and quality requirements while leaving appropriate margins. This study aims to explore the link budget of the
satellite system, study the parameters, channel characteristics and application of the satellite link budget, and provide a theoretical
basis and practical reference for the design and performance optimisation of the satellite communication system. Firstly, the research
background and significance of satellite communication links are introduced, and the characteristics and advantages of other communication
systems are analysed and compared from multiple dimensions. The main factors affecting the link budget, such as path loss, related
atmospheric attenuation, and carrier-to-noise ratio, were mainly discussed using the parameter estimation method and comparative analysis.
Then, from the perspective of channel characteristics, the critical issues of satellite link budget, including signal-to-noise ratio, code
rate and other factors, are discussed. Based on the above research, this paper summarises the performance evaluation of satellite
communication systems and provides a reference for practical applications.

At present, the link budget of satellite systems has become an essential part of the engineering design of satellite communication systems.
Through the link budget, the performance of communication equipment and the loss of signal attenuation and interference during transmission
can be comprehensively analysed, and the equipment resource configuration and device parameters can be continuously optimised to meet the
user's communication capacity and quality requirements while leaving appropriate margins. This study aims to explore the link budget of the
satellite system, study the parameters, channel characteristics and application of the satellite link budget, and provide a theoretical
basis and practical reference for the design and performance optimisation of the satellite communication system. Firstly, the research
background and significance of satellite communication links are introduced, and the characteristics and advantages of other communication
systems are analysed and compared from multiple dimensions. The main factors affecting the link budget, such as path loss, related
atmospheric attenuation, and carrier-to-noise ratio, were mainly discussed using the parameter estimation method and comparative analysis.
Then, from the perspective of channel characteristics, the critical issues of satellite link budget, including signal-to-noise ratio, code
rate and other factors, are discussed. Based on the above research, this paper summarises the performance evaluation of satellite
communication systems and provides a reference for practical applications.

**Discover the world's research**

  * 25+ million members
  * 160+ million publication pages
  * 2.3+ billion citations

Join for free

**Discover the world's research**

  * 25+ million members
  * 160+ million publication pages
  * 2.3+ billion citations

Join for free

Available via license: CC BY 4.0

Content may be subject to copyright.

A review of link budget analysis of satellite communication

systems

Jinbao Li

School of Information, North China University of Technology, Beijing, China,100043

1204954031@qq.com

Abstract. At present, the link budget of satellite systems has become an essential part of the

engineering design of satellite communication systems. Through the link budget, the

performance of communication equipment and the loss of signal attenuation and interference

during transmission can be comprehensively analysed, and the equipment resource configuration

and device parameters can be continuously optimised to meet the user's communication capacity

and quality requirements while leaving appropriate margins. This study aims to explore the link

budget of the satellite system, study the parameters, channel characteristics and application of

the satellite link budget, and provide a theoretical basis and practical reference for the design and

performance optimisation of the satellite communication system. Firstly, the research

background and significance of satellite communication links are introduced, and the

characteristics and advantages of other communication systems are analysed and compared from

multiple dimensions. The main factors affecting the link budget, such as path loss, related

atmospheric attenuation, and carrier-to-noise ratio, were mainly discussed using the parameter

estimation method and comparative analysis. Then, from the perspective of channel

characteristics, the critical issues of satellite link budget, including signal-to-noise ratio, code

rate and other factors, are discussed. Based on the above research, this paper summarises the

performance evaluation of satellite communication systems and provides a reference for

practical applications.

Keywords: satellite systems, link budget, signal transmission, Modulation optimisation,

Frequency planning.

1. Introduction
Satellite communication involves transmitting or reflecting radio waves between multiple ground

stations, utilising artificial earth satellites as relay stations.

Compared with other communication methods, satellite communication has the following

characteristics:

The first one is that the communication distance is long, and the cost of building the station has

nothing to do with the communication distance. Secondly, Flexible networking is convenient for

multiple access connections and large communication capacity. Then another characteristic is that the

quality of communication lines is stable and reliable. Finally, the last notable feature is good

manoeuvrability [1].

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

©  2023  The Authors.  This  is  an  open  access  article  distributed  under  the  terms  of  the  Creative  Commons  Attribution  License
4.0

(https://creativecommons.org/licenses/by/4.0/).

238

Therefore, satellite communication has developed rapidly in recent years and has become one of the

most potent modern means of communication, playing an essential role in satellite television,

broadcasting, communication and multimedia systems. When carrying out satellite communication,

proper planning and design of satellite transmission links is an essential basis for satellite users to ensure

the system’s stability.

Before planning the satellite link system, it is necessary to calculate the link and reasonably equip

the ground station equipment according to the calculation results so that the equipment parameters can

not only meet the communication needs but also save costs.

The link budget can be summarised as a basis for weighing gains and losses

Detailed ratios of transmitter and receiver, noise sources and signal gain and attenuation, and the

impact of each device on the overall link process.

2. Relevant parameters and influencing factors 
2.1. Basic path loss

2.1.1. Free space path loss. The basic path loss mainly covers two parts: free space propagation loss

between satellite-ground links and shadow fading [2].

Radio waves usually propagate in free space in the form of electromagnetic waves. The energy of

electromagnetic waves during the propagation process will spread with the increase of propagation

distance, and the propagation loss generated is called free space path loss. The propagation distance of

radio waves is  (km), the carrier frequency is  (GHz), and the free space path loss is  (dB) can

be expressed as

(,) = 32.45 +20 () + 20 () (1)

For satellite-ground communication systems, the distance from the satellite  can be determined by

the satellite altitude  (km) and the elevation angle  (°) can be expressed as

=

sin+ℎ

+ 2ℎ.  (2)

Among them, the radius of the earth  is 6371km.

2.1.2. Shadow fading. Shadow fading refers to the signal fading caused by enormous obstacles

absorbing and diverging signal energy during satellite wireless signal transmission. The shadow fading

model follows a log-normal distribution, which, when measured in dB, is a normal distribution with a

mean of zero and a standard deviation of :

~(0, 

) (3)

Among them, N represents a normal distribution.

2.2. Atmospheric attenuation

Atmospheric attenuation refers to the signal attenuation phenomenon caused by the scattering and

absorption of atmospheric molecules when radio waves propagate in the air. Atmospheric attenuation is

affected by factors such as frequency, distance, weather conditions, etc. For example, as the frequency

increases, atmospheric attenuation increases. In severe weather conditions such as thunderstorms and

haze, atmospheric attenuation is more serious [3].

2.3. Carrier signal-to-noise ratio

The signal-to-noise ratio is the ratio of useful signal power to noise signal power (in the same frequency

band), and the size of SNR is the decisive factor for whether we can accurately extract useful information

from the received wireless signal. A commonly used representation that represents the ratio of signal

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

239

energy to noise power spectral density in each bit of time. Different signal modulation methods have

different signal-to-noise ratios. That is, the bit error rate performance that can be achieved is different,

so there are different ones.

For QPSK, the most commonly used modulation method in satellite communications, If the required

bit error rate is not higher than10, The required signal [/] is 9.598dB. This value is usually 10dB

in the satellite communication link budget.

2.4. Simplified handling of interference estimation

In link budget calculation, in addition to the C/T or C/N of the uplink and downlink, factors such as

cross-polarization interference, adjacent satellite interference, and intermodulation interference should

also be considered. When considering cross-polarization interference, the ratio of the power spectral

density of the interfered signal to that of the interference signal, as well as the comprehensive effects of

the polarisation isolation of the ground antenna and the satellite transceiver antenna, should be

considered. Assuming that two polarisation transceivers have the same operating status, and both

polarisation carriers only occupy the average power of the transceiver, the carrier-to-interference ratio

of cross-polarization interference can be simplified as the comprehensive impact of the antenna

polarisation isolation. In general, in adjacent satellite interference, downlink interference plays a

decisive role. The C/I of adjacent satellite interference is determined by the ratio of the downlink EIRP

spectral density of the two carriers at the receiving site and the difference in off-axis gain of the receiving

antenna (the difference between the maximum receiving gain of the ground antenna pointing to the

satellite and the off-axis receiving gain pointing to the adjacent satellite). The calculation of the above

three interference factors is difficult to obtain accurate results due to insufficient data. As the impact of

these factors on the link budget result is limited, a simplified estimation method is usually adopted,

which only calculates the comprehensive C/N of the uplink and downlink and then subtracts 0.5 to 2dB

of interference factors or does not deduct at all. The link budget estimation result obtained in this way

generally has an error within 1dB compared to the different results calculated by various satellite

companies [4].

3. Coding analysis 
3.1. Overall overview

In digital satellite communication systems, in order to improve the transmission quality of information

and improve the performance of the system, bit error rate and channel coding is usually used. Due to the

influence of noise and interference in the actual channel, bit errors will inevitably occur during

transmission. In memoryless channels, noise affects each transmission element independently and

randomly, so errors occur independently and randomly in the received sequence. The use of forward

error correction coding (FEC) can effectively correct such errors.

Commonly used FECs are packet codes and convolutional codes and their cascading use. At present,

the most widely used binary block code in satellite communication is BCH code, and the multi-base

block code is RS code. For convolutional codes with too long a constraint length, in the case that the bit

error rate is low, the convolutional code and Viterbi decoding algorithm are not only simple in

equipment but also suitable for high information rates. They can be closely combined with demodulation

algorithms through soft decision decoding to significantly reduce the demodulation detection threshold

[5].

3.2. Convolutional encoding

Convolutional codes are dust-producing sequences of sent information through a linear, finite-state shift

register. The convolutional code gives three integers n, k, and K description, where k/n represents the

encoding efficiency of the packet code (the information contained in each encoded bit); K is called the

constraint length and represents the number of stages of the k-tuple in the encoding shift register. The

encoder of the convolutional code has memory. That is, the n-tuple produced by the convolution

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

240

encoding process is not only a function of the input k tuple but also a function of the previous K-1 input

k tuple. In practice, n and k often take smaller values, and the ability and complexity of coding are

controlled by changes in k [6].

In satellite communication systems, short-constraint length convolutional codes with a code rate of

1/2 or 3/4 are mostly used as the internal codes of FEC or cascade codes, and the reasons for this analysis

are rough as follows:

Firstly, in the case of medium signal-to-noise ratio, the short-constraint-length convolutional code

using soft decision Viterbi decoding has a higher coding gain than the packet code of the same code rate,

the implementation is simple, and the decoding delay is not significant.

Secondly, convolutional codes with a code rate of less than 1/2 decrease rapidly with the further

decrease of the code rate, while the coding gain does not increase significantly. Therefore, convolutional

codes with a bit rate of less than 1/2 are rarely used.

Finally, due to the continuous improvement of the information rate, it is necessary to adopt a pattern

with a high bit rate and good performance. The truncated convolutional code with a code rate of 1/2 has

a higher bitrate, the implementation is simple, and the performance is better than other 1/V (v>2)

truncated codes, so more 1/2 truncated convolutional codes are used. The cut-off Shortcodes, together

with 1/2 codes, also provide easy adaptive bitrate adjustment [7].

3.3. Viterbi decoding

The decoding of convolutional codes is divided into two categories: algebraic decoding and probabilistic

decoding. Algebraic decoding is rarely used at present because it needs to make full use of convolutional

codes. Among the probability decoding, Viterbi decoding is widely used in satellite communication

equipment. When the length of the coding constraint is not too large, or the bit error rate requirements

are not too high (about 10~), its equipment is relatively simple, the calculation speed is fast, and it can

currently achieve tens of megabits or even hundreds of megabits per second, so it is especially suitable

for correcting random errors in the satellite near-white noise channel [8].

Viterbi decoding is further divided into the hard decision (i.e., using a two-level quantisation decision)

and soft decision (i.e., using a multilevel quantisation decision) s.

Through theoretical calculations, it can be obtained: the use of soft decision decoding is higher than

the gain obtained by hard decision decoding, and the more quantisation levels are used, the greater the

gain obtained, but this means that the complexity of the decoder increases, and the soft decision gain

increases very slowly after greater than eight-level quantisation, so eight-level quantisation is generally

used, and the decoder is not too complicated, and there is a soft decision gain of 2dB.

3.4. Combined use

Combining convolutional code and Viterbi decoding has become almost a universal standard for satellite

communications. Intelsat/International China Excellent Master's Dissertation Full-text Database No. 51,

2011 Information Technology Series 1136-540-48 INTELSAT IESS 308/309 standard, using a Viterbi

code with a limited length of 7. It provides very useful encoding gain, and its short decoding delay and

error burst to make it ideal for low-rate encoded speech applications. For all encoding rates, its short

limit length is a fixed value of 7. Choose a different encoding rate (1/2,3/4 or 7/8); the user exchanges

the bandwidth expansion with the coding gain. Encoding rate 1/2 provides the best improvement in bit

error rate but multiplies the transmission rate, so the bandwidth consumed by the signal also doubles. In

some extreme cases, an encoding rate of 7/8 provides the most appropriate performance improvement

but only extends the transmission bandwidth by 14%. A major advantage of Viterbi's decoding method

is that the performance is independent of the data rate, and there is no significant threshold effect [9].

3.5. The reed-solomon code

The Reed-Solomon code (R-S) is a linear grouping code based on symbols on the finite field GF(2b);

each symbol consists of bits with a code length N=2b-1, an information symbol length of K, and a coding

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

241

rate R=K/N. If we assume that the minimum code distance of the RS (N, K) code is d, then d=N-K+1,

and the error correction ability of this code is t=0.5(N-K).

The main reasons why RS codes are widely used and used as foreign codes are:

Firstly, it has good distance characteristics and is a maximum distance division code.

Secondly, there is an effective hard judgment decoding rule, which makes RS codes with longer

codes practical. We know you can only achieve considerable coding gain at high bit rates when you

have a long code length. Therefore, in actual use, it is desirable to use a more extended code.

Thirdly, since the RS code is a symbol code built on a valid domain, it is convenient to integrate and

improve the working speed. At present, the practical RS code machine has reached hundreds of

megabytes.

Fourthly, RS code has a strong ability to correct burst errors, and both the Viterbi decoder and

satellite fading channel output errors are multi-burst errors, so it is very suitable for the RS decoder.

Finally, the bit error rate performance curve of the RS code on the AWGN channel is at E/N. Higher

is steeper, so its excellent error correction performance can only be reflected in the case of a higher

signal-to-noise ratio, so it is mostly used as an external code [10].

3.6. Chapter summary

Channel coding is the key technology to improve system performance; satellite communication often

uses forward error correction (FEC) technology to achieve channel coding; this chapter first for

INTELSAT recommended for fixed satellite communication convolutional code and Viterbi decoding

analysis, respectively give the principle and some cases of application, and introduce the cascade use of

the two. Then, the application of RS coding is introduced and analysed.

4. Conclusion
Through the analysis of the influencing factors of the link budget of satellite communication, this paper

introduces the main attenuation and interference losses in the process of radio wave transmission and

summarises the main influencing factors to meet the communication capacity and quality requirements

of users while leaving appropriate margins. This paper does not carry out a specific quantitative analysis

but only proposes a comprehensive consideration of the above factors. Then, the important coding

methods are discussed and analysed, including convolutional code, Viterbi decoding, and The Reed-

Solomon code, which provides a theoretical basis and practical reference for the design and performance

optimisation of satellite communication systems. However, for each channel coding method, an exact

bit error rate formula cannot be given like the modulation method, nor can only the theoretical curve be

given, which varies with different coding construction methods. Judging the advantages and

disadvantages of a coding method can only rely on the closer to the Shannon limit, the better. Still, the

practical application also needs to consider the complexity of the equipment implementation, and the

two factors of the performance of the system and the complexity of the equipment should be

comprehensively evaluated. As technology continues to advance, satellite communication is becoming

more diverse and efficient. High-throughput satellite systems with flexible coverage and low cost per

bandwidth are gaining popularity and driving the development of higher frequency bands and diversified

orbits. The progress of multi-beam antennas and communication loads is also contributing to the growth

of satellite communication capabilities. With the continuous breakthrough of cutting-edge technology,

satellite communication will continue to evolve in a more intelligent direction in the future.

References

[1] Li Zhiguo; WEI Ying; Command Information System and Technology, 2014(01 VO 5): 73-76+82.

[2] LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing

University of Aeronautics and Astronautics, 2012.

[3] Influence of antenna characteristics on antenna noise temperature and system signal-to-noise

ratio[J].Journal of Space Electronics & Telemetry, 1961, SET-7(3): 71–79.

[4] Ning Haibin. Radio and Television Information, 2010(6): 87–91.

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

242

[5] MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for

high-orbit satellite communication system[J].Digital Communication World, 2012(7): 65–68.

[6] H. Attar, E. S. Abass, M. Al-Nairat and A. Alrosan, "Convolutionally coded Wideband Code

Division Multiple Access in 6G LEO Satellite Communication System," 2022 International

Engineering Conference on Electrical, Energy, and Artificial Intelligence (EICEEAI), Zarqa,

Jordan, 2022, pp. 1-5, doi: 10.1109/EICEEAI56378.2022.10050493.

[7] Yeon-Mo Yang, Soeun Kim and C. G. Lee, "Performance of an indoor optical wireless

communication system employing convolutional encoding," 2012 Photonics Global

Conference (PGC), Singapore, 2012, pp. 1-3, doi: 10.1109/PGC.2012.6457969.

[8] R. Samy and A. Mahran, "Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe

Weather Conditions," 2020 12th International Conference on Electrical Engineering

(ICEENG), Cairo, Egypt, 2020, pp. 203-207, doi: 10.1109/ICEENG45378.2020.9171745.

[9] T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding

with diversity combining for multi-beam mobile satellite communication systems," in IEEE

Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi

10.1109/49.345872.

[10] Y. Liu, Y. Guan, J. Zhang, G. Wang and Y. Zhang, "Reed-Solomon Codes for Satellite

Communications," 2009 IITA International Conference on Control, Automation and Systems

Engineering (case 2009), Zhangjiajie, China, 2009, pp. 246-249, doi: 10.1109/CASE.2009.30.

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

243

Available via license: CC BY 4.0

Content may be subject to copyright.

A review of link budget analysis of satellite communication

systems

Jinbao Li

School of Information, North China University of Technology, Beijing, China,100043

1204954031@qq.com

Abstract. At present, the link budget of satellite systems has become an essential part of the

engineering design of satellite communication systems. Through the link budget, the

performance of communication equipment and the loss of signal attenuation and interference

during transmission can be comprehensively analysed, and the equipment resource configuration

and device parameters can be continuously optimised to meet the user's communication capacity

and quality requirements while leaving appropriate margins. This study aims to explore the link

budget of the satellite system, study the parameters, channel characteristics and application of

the satellite link budget, and provide a theoretical basis and practical reference for the design and

performance optimisation of the satellite communication system. Firstly, the research

background and significance of satellite communication links are introduced, and the

characteristics and advantages of other communication systems are analysed and compared from

multiple dimensions. The main factors affecting the link budget, such as path loss, related

atmospheric attenuation, and carrier-to-noise ratio, were mainly discussed using the parameter

estimation method and comparative analysis. Then, from the perspective of channel

characteristics, the critical issues of satellite link budget, including signal-to-noise ratio, code

rate and other factors, are discussed. Based on the above research, this paper summarises the

performance evaluation of satellite communication systems and provides a reference for

practical applications.

Keywords: satellite systems, link budget, signal transmission, Modulation optimisation,

Frequency planning.

1. Introduction
Satellite communication involves transmitting or reflecting radio waves between multiple ground

stations, utilising artificial earth satellites as relay stations.

Compared with other communication methods, satellite communication has the following

characteristics:

The first one is that the communication distance is long, and the cost of building the station has

nothing to do with the communication distance. Secondly, Flexible networking is convenient for

multiple access connections and large communication capacity. Then another characteristic is that the

quality of communication lines is stable and reliable. Finally, the last notable feature is good

manoeuvrability [1].

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

©  2023  The Authors.  This  is  an  open  access  article  distributed  under  the  terms  of  the  Creative  Commons  Attribution  License
4.0

(https://creativecommons.org/licenses/by/4.0/).

238

Therefore, satellite communication has developed rapidly in recent years and has become one of the

most potent modern means of communication, playing an essential role in satellite television,

broadcasting, communication and multimedia systems. When carrying out satellite communication,

proper planning and design of satellite transmission links is an essential basis for satellite users to ensure

the system’s stability.

Before planning the satellite link system, it is necessary to calculate the link and reasonably equip

the ground station equipment according to the calculation results so that the equipment parameters can

not only meet the communication needs but also save costs.

The link budget can be summarised as a basis for weighing gains and losses

Detailed ratios of transmitter and receiver, noise sources and signal gain and attenuation, and the

impact of each device on the overall link process.

2. Relevant parameters and influencing factors 
2.1. Basic path loss

2.1.1. Free space path loss. The basic path loss mainly covers two parts: free space propagation loss

between satellite-ground links and shadow fading [2].

Radio waves usually propagate in free space in the form of electromagnetic waves. The energy of

electromagnetic waves during the propagation process will spread with the increase of propagation

distance, and the propagation loss generated is called free space path loss. The propagation distance of

radio waves is  (km), the carrier frequency is  (GHz), and the free space path loss is  (dB) can

be expressed as

(,) = 32.45 +20 () + 20 () (1)

For satellite-ground communication systems, the distance from the satellite  can be determined by

the satellite altitude  (km) and the elevation angle  (°) can be expressed as

=

sin+ℎ

+ 2ℎ.  (2)

Among them, the radius of the earth  is 6371km.

2.1.2. Shadow fading. Shadow fading refers to the signal fading caused by enormous obstacles

absorbing and diverging signal energy during satellite wireless signal transmission. The shadow fading

model follows a log-normal distribution, which, when measured in dB, is a normal distribution with a

mean of zero and a standard deviation of :

~(0, 

) (3)

Among them, N represents a normal distribution.

2.2. Atmospheric attenuation

Atmospheric attenuation refers to the signal attenuation phenomenon caused by the scattering and

absorption of atmospheric molecules when radio waves propagate in the air. Atmospheric attenuation is

affected by factors such as frequency, distance, weather conditions, etc. For example, as the frequency

increases, atmospheric attenuation increases. In severe weather conditions such as thunderstorms and

haze, atmospheric attenuation is more serious [3].

2.3. Carrier signal-to-noise ratio

The signal-to-noise ratio is the ratio of useful signal power to noise signal power (in the same frequency

band), and the size of SNR is the decisive factor for whether we can accurately extract useful information

from the received wireless signal. A commonly used representation that represents the ratio of signal

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

239

energy to noise power spectral density in each bit of time. Different signal modulation methods have

different signal-to-noise ratios. That is, the bit error rate performance that can be achieved is different,

so there are different ones.

For QPSK, the most commonly used modulation method in satellite communications, If the required

bit error rate is not higher than10, The required signal [/] is 9.598dB. This value is usually 10dB

in the satellite communication link budget.

2.4. Simplified handling of interference estimation

In link budget calculation, in addition to the C/T or C/N of the uplink and downlink, factors such as

cross-polarization interference, adjacent satellite interference, and intermodulation interference should

also be considered. When considering cross-polarization interference, the ratio of the power spectral

density of the interfered signal to that of the interference signal, as well as the comprehensive effects of

the polarisation isolation of the ground antenna and the satellite transceiver antenna, should be

considered. Assuming that two polarisation transceivers have the same operating status, and both

polarisation carriers only occupy the average power of the transceiver, the carrier-to-interference ratio

of cross-polarization interference can be simplified as the comprehensive impact of the antenna

polarisation isolation. In general, in adjacent satellite interference, downlink interference plays a

decisive role. The C/I of adjacent satellite interference is determined by the ratio of the downlink EIRP

spectral density of the two carriers at the receiving site and the difference in off-axis gain of the receiving

antenna (the difference between the maximum receiving gain of the ground antenna pointing to the

satellite and the off-axis receiving gain pointing to the adjacent satellite). The calculation of the above

three interference factors is difficult to obtain accurate results due to insufficient data. As the impact of

these factors on the link budget result is limited, a simplified estimation method is usually adopted,

which only calculates the comprehensive C/N of the uplink and downlink and then subtracts 0.5 to 2dB

of interference factors or does not deduct at all. The link budget estimation result obtained in this way

generally has an error within 1dB compared to the different results calculated by various satellite

companies [4].

3. Coding analysis 
3.1. Overall overview

In digital satellite communication systems, in order to improve the transmission quality of information

and improve the performance of the system, bit error rate and channel coding is usually used. Due to the

influence of noise and interference in the actual channel, bit errors will inevitably occur during

transmission. In memoryless channels, noise affects each transmission element independently and

randomly, so errors occur independently and randomly in the received sequence. The use of forward

error correction coding (FEC) can effectively correct such errors.

Commonly used FECs are packet codes and convolutional codes and their cascading use. At present,

the most widely used binary block code in satellite communication is BCH code, and the multi-base

block code is RS code. For convolutional codes with too long a constraint length, in the case that the bit

error rate is low, the convolutional code and Viterbi decoding algorithm are not only simple in

equipment but also suitable for high information rates. They can be closely combined with demodulation

algorithms through soft decision decoding to significantly reduce the demodulation detection threshold

[5].

3.2. Convolutional encoding

Convolutional codes are dust-producing sequences of sent information through a linear, finite-state shift

register. The convolutional code gives three integers n, k, and K description, where k/n represents the

encoding efficiency of the packet code (the information contained in each encoded bit); K is called the

constraint length and represents the number of stages of the k-tuple in the encoding shift register. The

encoder of the convolutional code has memory. That is, the n-tuple produced by the convolution

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

240

encoding process is not only a function of the input k tuple but also a function of the previous K-1 input

k tuple. In practice, n and k often take smaller values, and the ability and complexity of coding are

controlled by changes in k [6].

In satellite communication systems, short-constraint length convolutional codes with a code rate of

1/2 or 3/4 are mostly used as the internal codes of FEC or cascade codes, and the reasons for this analysis

are rough as follows:

Firstly, in the case of medium signal-to-noise ratio, the short-constraint-length convolutional code

using soft decision Viterbi decoding has a higher coding gain than the packet code of the same code rate,

the implementation is simple, and the decoding delay is not significant.

Secondly, convolutional codes with a code rate of less than 1/2 decrease rapidly with the further

decrease of the code rate, while the coding gain does not increase significantly. Therefore, convolutional

codes with a bit rate of less than 1/2 are rarely used.

Finally, due to the continuous improvement of the information rate, it is necessary to adopt a pattern

with a high bit rate and good performance. The truncated convolutional code with a code rate of 1/2 has

a higher bitrate, the implementation is simple, and the performance is better than other 1/V (v>2)

truncated codes, so more 1/2 truncated convolutional codes are used. The cut-off Shortcodes, together

with 1/2 codes, also provide easy adaptive bitrate adjustment [7].

3.3. Viterbi decoding

The decoding of convolutional codes is divided into two categories: algebraic decoding and probabilistic

decoding. Algebraic decoding is rarely used at present because it needs to make full use of convolutional

codes. Among the probability decoding, Viterbi decoding is widely used in satellite communication

equipment. When the length of the coding constraint is not too large, or the bit error rate requirements

are not too high (about 10~), its equipment is relatively simple, the calculation speed is fast, and it can

currently achieve tens of megabits or even hundreds of megabits per second, so it is especially suitable

for correcting random errors in the satellite near-white noise channel [8].

Viterbi decoding is further divided into the hard decision (i.e., using a two-level quantisation decision)

and soft decision (i.e., using a multilevel quantisation decision) s.

Through theoretical calculations, it can be obtained: the use of soft decision decoding is higher than

the gain obtained by hard decision decoding, and the more quantisation levels are used, the greater the

gain obtained, but this means that the complexity of the decoder increases, and the soft decision gain

increases very slowly after greater than eight-level quantisation, so eight-level quantisation is generally

used, and the decoder is not too complicated, and there is a soft decision gain of 2dB.

3.4. Combined use

Combining convolutional code and Viterbi decoding has become almost a universal standard for satellite

communications. Intelsat/International China Excellent Master's Dissertation Full-text Database No. 51,

2011 Information Technology Series 1136-540-48 INTELSAT IESS 308/309 standard, using a Viterbi

code with a limited length of 7. It provides very useful encoding gain, and its short decoding delay and

error burst to make it ideal for low-rate encoded speech applications. For all encoding rates, its short

limit length is a fixed value of 7. Choose a different encoding rate (1/2,3/4 or 7/8); the user exchanges

the bandwidth expansion with the coding gain. Encoding rate 1/2 provides the best improvement in bit

error rate but multiplies the transmission rate, so the bandwidth consumed by the signal also doubles. In

some extreme cases, an encoding rate of 7/8 provides the most appropriate performance improvement

but only extends the transmission bandwidth by 14%. A major advantage of Viterbi's decoding method

is that the performance is independent of the data rate, and there is no significant threshold effect [9].

3.5. The reed-solomon code

The Reed-Solomon code (R-S) is a linear grouping code based on symbols on the finite field GF(2b);

each symbol consists of bits with a code length N=2b-1, an information symbol length of K, and a coding

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

241

rate R=K/N. If we assume that the minimum code distance of the RS (N, K) code is d, then d=N-K+1,

and the error correction ability of this code is t=0.5(N-K).

The main reasons why RS codes are widely used and used as foreign codes are:

Firstly, it has good distance characteristics and is a maximum distance division code.

Secondly, there is an effective hard judgment decoding rule, which makes RS codes with longer

codes practical. We know you can only achieve considerable coding gain at high bit rates when you

have a long code length. Therefore, in actual use, it is desirable to use a more extended code.

Thirdly, since the RS code is a symbol code built on a valid domain, it is convenient to integrate and

improve the working speed. At present, the practical RS code machine has reached hundreds of

megabytes.

Fourthly, RS code has a strong ability to correct burst errors, and both the Viterbi decoder and

satellite fading channel output errors are multi-burst errors, so it is very suitable for the RS decoder.

Finally, the bit error rate performance curve of the RS code on the AWGN channel is at E/N. Higher

is steeper, so its excellent error correction performance can only be reflected in the case of a higher

signal-to-noise ratio, so it is mostly used as an external code [10].

3.6. Chapter summary

Channel coding is the key technology to improve system performance; satellite communication often

uses forward error correction (FEC) technology to achieve channel coding; this chapter first for

INTELSAT recommended for fixed satellite communication convolutional code and Viterbi decoding

analysis, respectively give the principle and some cases of application, and introduce the cascade use of

the two. Then, the application of RS coding is introduced and analysed.

4. Conclusion
Through the analysis of the influencing factors of the link budget of satellite communication, this paper

introduces the main attenuation and interference losses in the process of radio wave transmission and

summarises the main influencing factors to meet the communication capacity and quality requirements

of users while leaving appropriate margins. This paper does not carry out a specific quantitative analysis

but only proposes a comprehensive consideration of the above factors. Then, the important coding

methods are discussed and analysed, including convolutional code, Viterbi decoding, and The Reed-

Solomon code, which provides a theoretical basis and practical reference for the design and performance

optimisation of satellite communication systems. However, for each channel coding method, an exact

bit error rate formula cannot be given like the modulation method, nor can only the theoretical curve be

given, which varies with different coding construction methods. Judging the advantages and

disadvantages of a coding method can only rely on the closer to the Shannon limit, the better. Still, the

practical application also needs to consider the complexity of the equipment implementation, and the

two factors of the performance of the system and the complexity of the equipment should be

comprehensively evaluated. As technology continues to advance, satellite communication is becoming

more diverse and efficient. High-throughput satellite systems with flexible coverage and low cost per

bandwidth are gaining popularity and driving the development of higher frequency bands and diversified

orbits. The progress of multi-beam antennas and communication loads is also contributing to the growth

of satellite communication capabilities. With the continuous breakthrough of cutting-edge technology,

satellite communication will continue to evolve in a more intelligent direction in the future.

References

[1] Li Zhiguo; WEI Ying; Command Information System and Technology, 2014(01 VO 5): 73-76+82.

[2] LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing

University of Aeronautics and Astronautics, 2012.

[3] Influence of antenna characteristics on antenna noise temperature and system signal-to-noise

ratio[J].Journal of Space Electronics & Telemetry, 1961, SET-7(3): 71–79.

[4] Ning Haibin. Radio and Television Information, 2010(6): 87–91.

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

242

[5] MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for

high-orbit satellite communication system[J].Digital Communication World, 2012(7): 65–68.

[6] H. Attar, E. S. Abass, M. Al-Nairat and A. Alrosan, "Convolutionally coded Wideband Code

Division Multiple Access in 6G LEO Satellite Communication System," 2022 International

Engineering Conference on Electrical, Energy, and Artificial Intelligence (EICEEAI), Zarqa,

Jordan, 2022, pp. 1-5, doi: 10.1109/EICEEAI56378.2022.10050493.

[7] Yeon-Mo Yang, Soeun Kim and C. G. Lee, "Performance of an indoor optical wireless

communication system employing convolutional encoding," 2012 Photonics Global

Conference (PGC), Singapore, 2012, pp. 1-3, doi: 10.1109/PGC.2012.6457969.

[8] R. Samy and A. Mahran, "Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe

Weather Conditions," 2020 12th International Conference on Electrical Engineering

(ICEENG), Cairo, Egypt, 2020, pp. 203-207, doi: 10.1109/ICEENG45378.2020.9171745.

[9] T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding

with diversity combining for multi-beam mobile satellite communication systems," in IEEE

Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi

10.1109/49.345872.

[10] Y. Liu, Y. Guan, J. Zhang, G. Wang and Y. Zhang, "Reed-Solomon Codes for Satellite

Communications," 2009 IITA International Conference on Control, Automation and Systems

Engineering (case 2009), Zhangjiajie, China, 2009, pp. 246-249, doi: 10.1109/CASE.2009.30.

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

243

Available via license: CC BY 4.0

Content may be subject to copyright.

A review of link budget analysis of satellite communication

systems

Jinbao Li

School of Information, North China University of Technology, Beijing, China,100043

1204954031@qq.com

Abstract. At present, the link budget of satellite systems has become an essential part of the

engineering design of satellite communication systems. Through the link budget, the

performance of communication equipment and the loss of signal attenuation and interference

during transmission can be comprehensively analysed, and the equipment resource configuration

and device parameters can be continuously optimised to meet the user's communication capacity

and quality requirements while leaving appropriate margins. This study aims to explore the link

budget of the satellite system, study the parameters, channel characteristics and application of

the satellite link budget, and provide a theoretical basis and practical reference for the design and

performance optimisation of the satellite communication system. Firstly, the research

background and significance of satellite communication links are introduced, and the

characteristics and advantages of other communication systems are analysed and compared from

multiple dimensions. The main factors affecting the link budget, such as path loss, related

atmospheric attenuation, and carrier-to-noise ratio, were mainly discussed using the parameter

estimation method and comparative analysis. Then, from the perspective of channel

characteristics, the critical issues of satellite link budget, including signal-to-noise ratio, code

rate and other factors, are discussed. Based on the above research, this paper summarises the

performance evaluation of satellite communication systems and provides a reference for

practical applications.

Keywords: satellite systems, link budget, signal transmission, Modulation optimisation,

Frequency planning.

1. Introduction
Satellite communication involves transmitting or reflecting radio waves between multiple ground

stations, utilising artificial earth satellites as relay stations.

Compared with other communication methods, satellite communication has the following

characteristics:

The first one is that the communication distance is long, and the cost of building the station has

nothing to do with the communication distance. Secondly, Flexible networking is convenient for

multiple access connections and large communication capacity. Then another characteristic is that the

quality of communication lines is stable and reliable. Finally, the last notable feature is good

manoeuvrability [1].

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

©  2023  The Authors.  This  is  an  open  access  article  distributed  under  the  terms  of  the  Creative  Commons  Attribution  License
4.0

(https://creativecommons.org/licenses/by/4.0/).

238

Therefore, satellite communication has developed rapidly in recent years and has become one of the

most potent modern means of communication, playing an essential role in satellite television,

broadcasting, communication and multimedia systems. When carrying out satellite communication,

proper planning and design of satellite transmission links is an essential basis for satellite users to ensure

the system’s stability.

Before planning the satellite link system, it is necessary to calculate the link and reasonably equip

the ground station equipment according to the calculation results so that the equipment parameters can

not only meet the communication needs but also save costs.

The link budget can be summarised as a basis for weighing gains and losses

Detailed ratios of transmitter and receiver, noise sources and signal gain and attenuation, and the

impact of each device on the overall link process.

2. Relevant parameters and influencing factors 
2.1. Basic path loss

2.1.1. Free space path loss. The basic path loss mainly covers two parts: free space propagation loss

between satellite-ground links and shadow fading [2].

Radio waves usually propagate in free space in the form of electromagnetic waves. The energy of

electromagnetic waves during the propagation process will spread with the increase of propagation

distance, and the propagation loss generated is called free space path loss. The propagation distance of

radio waves is  (km), the carrier frequency is  (GHz), and the free space path loss is  (dB) can

be expressed as

(,) = 32.45 +20 () + 20 () (1)

For satellite-ground communication systems, the distance from the satellite  can be determined by

the satellite altitude  (km) and the elevation angle  (°) can be expressed as

=

sin+ℎ

+ 2ℎ.  (2)

Among them, the radius of the earth  is 6371km.

2.1.2. Shadow fading. Shadow fading refers to the signal fading caused by enormous obstacles

absorbing and diverging signal energy during satellite wireless signal transmission. The shadow fading

model follows a log-normal distribution, which, when measured in dB, is a normal distribution with a

mean of zero and a standard deviation of :

~(0, 

) (3)

Among them, N represents a normal distribution.

2.2. Atmospheric attenuation

Atmospheric attenuation refers to the signal attenuation phenomenon caused by the scattering and

absorption of atmospheric molecules when radio waves propagate in the air. Atmospheric attenuation is

affected by factors such as frequency, distance, weather conditions, etc. For example, as the frequency

increases, atmospheric attenuation increases. In severe weather conditions such as thunderstorms and

haze, atmospheric attenuation is more serious [3].

2.3. Carrier signal-to-noise ratio

The signal-to-noise ratio is the ratio of useful signal power to noise signal power (in the same frequency

band), and the size of SNR is the decisive factor for whether we can accurately extract useful information

from the received wireless signal. A commonly used representation that represents the ratio of signal

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

239

energy to noise power spectral density in each bit of time. Different signal modulation methods have

different signal-to-noise ratios. That is, the bit error rate performance that can be achieved is different,

so there are different ones.

For QPSK, the most commonly used modulation method in satellite communications, If the required

bit error rate is not higher than10, The required signal [/] is 9.598dB. This value is usually 10dB

in the satellite communication link budget.

2.4. Simplified handling of interference estimation

In link budget calculation, in addition to the C/T or C/N of the uplink and downlink, factors such as

cross-polarization interference, adjacent satellite interference, and intermodulation interference should

also be considered. When considering cross-polarization interference, the ratio of the power spectral

density of the interfered signal to that of the interference signal, as well as the comprehensive effects of

the polarisation isolation of the ground antenna and the satellite transceiver antenna, should be

considered. Assuming that two polarisation transceivers have the same operating status, and both

polarisation carriers only occupy the average power of the transceiver, the carrier-to-interference ratio

of cross-polarization interference can be simplified as the comprehensive impact of the antenna

polarisation isolation. In general, in adjacent satellite interference, downlink interference plays a

decisive role. The C/I of adjacent satellite interference is determined by the ratio of the downlink EIRP

spectral density of the two carriers at the receiving site and the difference in off-axis gain of the receiving

antenna (the difference between the maximum receiving gain of the ground antenna pointing to the

satellite and the off-axis receiving gain pointing to the adjacent satellite). The calculation of the above

three interference factors is difficult to obtain accurate results due to insufficient data. As the impact of

these factors on the link budget result is limited, a simplified estimation method is usually adopted,

which only calculates the comprehensive C/N of the uplink and downlink and then subtracts 0.5 to 2dB

of interference factors or does not deduct at all. The link budget estimation result obtained in this way

generally has an error within 1dB compared to the different results calculated by various satellite

companies [4].

3. Coding analysis 
3.1. Overall overview

In digital satellite communication systems, in order to improve the transmission quality of information

and improve the performance of the system, bit error rate and channel coding is usually used. Due to the

influence of noise and interference in the actual channel, bit errors will inevitably occur during

transmission. In memoryless channels, noise affects each transmission element independently and

randomly, so errors occur independently and randomly in the received sequence. The use of forward

error correction coding (FEC) can effectively correct such errors.

Commonly used FECs are packet codes and convolutional codes and their cascading use. At present,

the most widely used binary block code in satellite communication is BCH code, and the multi-base

block code is RS code. For convolutional codes with too long a constraint length, in the case that the bit

error rate is low, the convolutional code and Viterbi decoding algorithm are not only simple in

equipment but also suitable for high information rates. They can be closely combined with demodulation

algorithms through soft decision decoding to significantly reduce the demodulation detection threshold

[5].

3.2. Convolutional encoding

Convolutional codes are dust-producing sequences of sent information through a linear, finite-state shift

register. The convolutional code gives three integers n, k, and K description, where k/n represents the

encoding efficiency of the packet code (the information contained in each encoded bit); K is called the

constraint length and represents the number of stages of the k-tuple in the encoding shift register. The

encoder of the convolutional code has memory. That is, the n-tuple produced by the convolution

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

240

encoding process is not only a function of the input k tuple but also a function of the previous K-1 input

k tuple. In practice, n and k often take smaller values, and the ability and complexity of coding are

controlled by changes in k [6].

In satellite communication systems, short-constraint length convolutional codes with a code rate of

1/2 or 3/4 are mostly used as the internal codes of FEC or cascade codes, and the reasons for this analysis

are rough as follows:

Firstly, in the case of medium signal-to-noise ratio, the short-constraint-length convolutional code

using soft decision Viterbi decoding has a higher coding gain than the packet code of the same code rate,

the implementation is simple, and the decoding delay is not significant.

Secondly, convolutional codes with a code rate of less than 1/2 decrease rapidly with the further

decrease of the code rate, while the coding gain does not increase significantly. Therefore, convolutional

codes with a bit rate of less than 1/2 are rarely used.

Finally, due to the continuous improvement of the information rate, it is necessary to adopt a pattern

with a high bit rate and good performance. The truncated convolutional code with a code rate of 1/2 has

a higher bitrate, the implementation is simple, and the performance is better than other 1/V (v>2)

truncated codes, so more 1/2 truncated convolutional codes are used. The cut-off Shortcodes, together

with 1/2 codes, also provide easy adaptive bitrate adjustment [7].

3.3. Viterbi decoding

The decoding of convolutional codes is divided into two categories: algebraic decoding and probabilistic

decoding. Algebraic decoding is rarely used at present because it needs to make full use of convolutional

codes. Among the probability decoding, Viterbi decoding is widely used in satellite communication

equipment. When the length of the coding constraint is not too large, or the bit error rate requirements

are not too high (about 10~), its equipment is relatively simple, the calculation speed is fast, and it can

currently achieve tens of megabits or even hundreds of megabits per second, so it is especially suitable

for correcting random errors in the satellite near-white noise channel [8].

Viterbi decoding is further divided into the hard decision (i.e., using a two-level quantisation decision)

and soft decision (i.e., using a multilevel quantisation decision) s.

Through theoretical calculations, it can be obtained: the use of soft decision decoding is higher than

the gain obtained by hard decision decoding, and the more quantisation levels are used, the greater the

gain obtained, but this means that the complexity of the decoder increases, and the soft decision gain

increases very slowly after greater than eight-level quantisation, so eight-level quantisation is generally

used, and the decoder is not too complicated, and there is a soft decision gain of 2dB.

3.4. Combined use

Combining convolutional code and Viterbi decoding has become almost a universal standard for satellite

communications. Intelsat/International China Excellent Master's Dissertation Full-text Database No. 51,

2011 Information Technology Series 1136-540-48 INTELSAT IESS 308/309 standard, using a Viterbi

code with a limited length of 7. It provides very useful encoding gain, and its short decoding delay and

error burst to make it ideal for low-rate encoded speech applications. For all encoding rates, its short

limit length is a fixed value of 7. Choose a different encoding rate (1/2,3/4 or 7/8); the user exchanges

the bandwidth expansion with the coding gain. Encoding rate 1/2 provides the best improvement in bit

error rate but multiplies the transmission rate, so the bandwidth consumed by the signal also doubles. In

some extreme cases, an encoding rate of 7/8 provides the most appropriate performance improvement

but only extends the transmission bandwidth by 14%. A major advantage of Viterbi's decoding method

is that the performance is independent of the data rate, and there is no significant threshold effect [9].

3.5. The reed-solomon code

The Reed-Solomon code (R-S) is a linear grouping code based on symbols on the finite field GF(2b);

each symbol consists of bits with a code length N=2b-1, an information symbol length of K, and a coding

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

241

rate R=K/N. If we assume that the minimum code distance of the RS (N, K) code is d, then d=N-K+1,

and the error correction ability of this code is t=0.5(N-K).

The main reasons why RS codes are widely used and used as foreign codes are:

Firstly, it has good distance characteristics and is a maximum distance division code.

Secondly, there is an effective hard judgment decoding rule, which makes RS codes with longer

codes practical. We know you can only achieve considerable coding gain at high bit rates when you

have a long code length. Therefore, in actual use, it is desirable to use a more extended code.

Thirdly, since the RS code is a symbol code built on a valid domain, it is convenient to integrate and

improve the working speed. At present, the practical RS code machine has reached hundreds of

megabytes.

Fourthly, RS code has a strong ability to correct burst errors, and both the Viterbi decoder and

satellite fading channel output errors are multi-burst errors, so it is very suitable for the RS decoder.

Finally, the bit error rate performance curve of the RS code on the AWGN channel is at E/N. Higher

is steeper, so its excellent error correction performance can only be reflected in the case of a higher

signal-to-noise ratio, so it is mostly used as an external code [10].

3.6. Chapter summary

Channel coding is the key technology to improve system performance; satellite communication often

uses forward error correction (FEC) technology to achieve channel coding; this chapter first for

INTELSAT recommended for fixed satellite communication convolutional code and Viterbi decoding

analysis, respectively give the principle and some cases of application, and introduce the cascade use of

the two. Then, the application of RS coding is introduced and analysed.

4. Conclusion
Through the analysis of the influencing factors of the link budget of satellite communication, this paper

introduces the main attenuation and interference losses in the process of radio wave transmission and

summarises the main influencing factors to meet the communication capacity and quality requirements

of users while leaving appropriate margins. This paper does not carry out a specific quantitative analysis

but only proposes a comprehensive consideration of the above factors. Then, the important coding

methods are discussed and analysed, including convolutional code, Viterbi decoding, and The Reed-

Solomon code, which provides a theoretical basis and practical reference for the design and performance

optimisation of satellite communication systems. However, for each channel coding method, an exact

bit error rate formula cannot be given like the modulation method, nor can only the theoretical curve be

given, which varies with different coding construction methods. Judging the advantages and

disadvantages of a coding method can only rely on the closer to the Shannon limit, the better. Still, the

practical application also needs to consider the complexity of the equipment implementation, and the

two factors of the performance of the system and the complexity of the equipment should be

comprehensively evaluated. As technology continues to advance, satellite communication is becoming

more diverse and efficient. High-throughput satellite systems with flexible coverage and low cost per

bandwidth are gaining popularity and driving the development of higher frequency bands and diversified

orbits. The progress of multi-beam antennas and communication loads is also contributing to the growth

of satellite communication capabilities. With the continuous breakthrough of cutting-edge technology,

satellite communication will continue to evolve in a more intelligent direction in the future.

References

[1] Li Zhiguo; WEI Ying; Command Information System and Technology, 2014(01 VO 5): 73-76+82.

[2] LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing

University of Aeronautics and Astronautics, 2012.

[3] Influence of antenna characteristics on antenna noise temperature and system signal-to-noise

ratio[J].Journal of Space Electronics & Telemetry, 1961, SET-7(3): 71–79.

[4] Ning Haibin. Radio and Television Information, 2010(6): 87–91.

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

242

[5] MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for

high-orbit satellite communication system[J].Digital Communication World, 2012(7): 65–68.

[6] H. Attar, E. S. Abass, M. Al-Nairat and A. Alrosan, "Convolutionally coded Wideband Code

Division Multiple Access in 6G LEO Satellite Communication System," 2022 International

Engineering Conference on Electrical, Energy, and Artificial Intelligence (EICEEAI), Zarqa,

Jordan, 2022, pp. 1-5, doi: 10.1109/EICEEAI56378.2022.10050493.

[7] Yeon-Mo Yang, Soeun Kim and C. G. Lee, "Performance of an indoor optical wireless

communication system employing convolutional encoding," 2012 Photonics Global

Conference (PGC), Singapore, 2012, pp. 1-3, doi: 10.1109/PGC.2012.6457969.

[8] R. Samy and A. Mahran, "Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe

Weather Conditions," 2020 12th International Conference on Electrical Engineering

(ICEENG), Cairo, Egypt, 2020, pp. 203-207, doi: 10.1109/ICEENG45378.2020.9171745.

[9] T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding

with diversity combining for multi-beam mobile satellite communication systems," in IEEE

Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi

10.1109/49.345872.

[10] Y. Liu, Y. Guan, J. Zhang, G. Wang and Y. Zhang, "Reed-Solomon Codes for Satellite

Communications," 2009 IITA International Conference on Control, Automation and Systems

Engineering (case 2009), Zhangjiajie, China, 2009, pp. 246-249, doi: 10.1109/CASE.2009.30.

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

243

Available via license: CC BY 4.0

Content may be subject to copyright.

Available via license: CC BY 4.0

Content may be subject to copyright.

Available via license: CC BY 4.0

Content may be subject to copyright.

Available via license: CC BY 4.0

Content may be subject to copyright.

Available via license: CC BY 4.0

Content may be subject to copyright.

Available via license: CC BY 4.0

Content may be subject to copyright.

Available via license: CC BY 4.0

Content may be subject to copyright.

Available via license: CC BY 4.0

Content may be subject to copyright.

Available via license: CC BY 4.0

Available via license: CC BY 4.0

Content may be subject to copyright.

Content may be subject to copyright.

A review of link budget analysis of satellite communication

systems

Jinbao Li

School of Information, North China University of Technology, Beijing, China,100043

1204954031@qq.com

Abstract. At present, the link budget of satellite systems has become an essential part of the

engineering design of satellite communication systems. Through the link budget, the

performance of communication equipment and the loss of signal attenuation and interference

during transmission can be comprehensively analysed, and the equipment resource configuration

and device parameters can be continuously optimised to meet the user's communication capacity

and quality requirements while leaving appropriate margins. This study aims to explore the link

budget of the satellite system, study the parameters, channel characteristics and application of

the satellite link budget, and provide a theoretical basis and practical reference for the design and

performance optimisation of the satellite communication system. Firstly, the research

background and significance of satellite communication links are introduced, and the

characteristics and advantages of other communication systems are analysed and compared from

multiple dimensions. The main factors affecting the link budget, such as path loss, related

atmospheric attenuation, and carrier-to-noise ratio, were mainly discussed using the parameter

estimation method and comparative analysis. Then, from the perspective of channel

characteristics, the critical issues of satellite link budget, including signal-to-noise ratio, code

rate and other factors, are discussed. Based on the above research, this paper summarises the

performance evaluation of satellite communication systems and provides a reference for

practical applications.

Keywords: satellite systems, link budget, signal transmission, Modulation optimisation,

Frequency planning.

1. Introduction
Satellite communication involves transmitting or reflecting radio waves between multiple ground

stations, utilising artificial earth satellites as relay stations.

Compared with other communication methods, satellite communication has the following

characteristics:

The first one is that the communication distance is long, and the cost of building the station has

nothing to do with the communication distance. Secondly, Flexible networking is convenient for

multiple access connections and large communication capacity. Then another characteristic is that the

quality of communication lines is stable and reliable. Finally, the last notable feature is good

manoeuvrability [1].

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

©  2023  The Authors.  This  is  an  open  access  article  distributed  under  the  terms  of  the  Creative  Commons  Attribution  License
4.0

(https://creativecommons.org/licenses/by/4.0/).

238

Therefore, satellite communication has developed rapidly in recent years and has become one of the

most potent modern means of communication, playing an essential role in satellite television,

broadcasting, communication and multimedia systems. When carrying out satellite communication,

proper planning and design of satellite transmission links is an essential basis for satellite users to ensure

the system’s stability.

Before planning the satellite link system, it is necessary to calculate the link and reasonably equip

the ground station equipment according to the calculation results so that the equipment parameters can

not only meet the communication needs but also save costs.

The link budget can be summarised as a basis for weighing gains and losses

Detailed ratios of transmitter and receiver, noise sources and signal gain and attenuation, and the

impact of each device on the overall link process.

2. Relevant parameters and influencing factors 
2.1. Basic path loss

2.1.1. Free space path loss. The basic path loss mainly covers two parts: free space propagation loss

between satellite-ground links and shadow fading [2].

Radio waves usually propagate in free space in the form of electromagnetic waves. The energy of

electromagnetic waves during the propagation process will spread with the increase of propagation

distance, and the propagation loss generated is called free space path loss. The propagation distance of

radio waves is  (km), the carrier frequency is  (GHz), and the free space path loss is  (dB) can

be expressed as

(,) = 32.45 +20 () + 20 () (1)

For satellite-ground communication systems, the distance from the satellite  can be determined by

the satellite altitude  (km) and the elevation angle  (°) can be expressed as

=

sin+ℎ

+ 2ℎ.  (2)

Among them, the radius of the earth  is 6371km.

2.1.2. Shadow fading. Shadow fading refers to the signal fading caused by enormous obstacles

absorbing and diverging signal energy during satellite wireless signal transmission. The shadow fading

model follows a log-normal distribution, which, when measured in dB, is a normal distribution with a

mean of zero and a standard deviation of :

~(0, 

) (3)

Among them, N represents a normal distribution.

2.2. Atmospheric attenuation

Atmospheric attenuation refers to the signal attenuation phenomenon caused by the scattering and

absorption of atmospheric molecules when radio waves propagate in the air. Atmospheric attenuation is

affected by factors such as frequency, distance, weather conditions, etc. For example, as the frequency

increases, atmospheric attenuation increases. In severe weather conditions such as thunderstorms and

haze, atmospheric attenuation is more serious [3].

2.3. Carrier signal-to-noise ratio

The signal-to-noise ratio is the ratio of useful signal power to noise signal power (in the same frequency

band), and the size of SNR is the decisive factor for whether we can accurately extract useful information

from the received wireless signal. A commonly used representation that represents the ratio of signal

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

239

energy to noise power spectral density in each bit of time. Different signal modulation methods have

different signal-to-noise ratios. That is, the bit error rate performance that can be achieved is different,

so there are different ones.

For QPSK, the most commonly used modulation method in satellite communications, If the required

bit error rate is not higher than10, The required signal [/] is 9.598dB. This value is usually 10dB

in the satellite communication link budget.

2.4. Simplified handling of interference estimation

In link budget calculation, in addition to the C/T or C/N of the uplink and downlink, factors such as

cross-polarization interference, adjacent satellite interference, and intermodulation interference should

also be considered. When considering cross-polarization interference, the ratio of the power spectral

density of the interfered signal to that of the interference signal, as well as the comprehensive effects of

the polarisation isolation of the ground antenna and the satellite transceiver antenna, should be

considered. Assuming that two polarisation transceivers have the same operating status, and both

polarisation carriers only occupy the average power of the transceiver, the carrier-to-interference ratio

of cross-polarization interference can be simplified as the comprehensive impact of the antenna

polarisation isolation. In general, in adjacent satellite interference, downlink interference plays a

decisive role. The C/I of adjacent satellite interference is determined by the ratio of the downlink EIRP

spectral density of the two carriers at the receiving site and the difference in off-axis gain of the receiving

antenna (the difference between the maximum receiving gain of the ground antenna pointing to the

satellite and the off-axis receiving gain pointing to the adjacent satellite). The calculation of the above

three interference factors is difficult to obtain accurate results due to insufficient data. As the impact of

these factors on the link budget result is limited, a simplified estimation method is usually adopted,

which only calculates the comprehensive C/N of the uplink and downlink and then subtracts 0.5 to 2dB

of interference factors or does not deduct at all. The link budget estimation result obtained in this way

generally has an error within 1dB compared to the different results calculated by various satellite

companies [4].

3. Coding analysis 
3.1. Overall overview

In digital satellite communication systems, in order to improve the transmission quality of information

and improve the performance of the system, bit error rate and channel coding is usually used. Due to the

influence of noise and interference in the actual channel, bit errors will inevitably occur during

transmission. In memoryless channels, noise affects each transmission element independently and

randomly, so errors occur independently and randomly in the received sequence. The use of forward

error correction coding (FEC) can effectively correct such errors.

Commonly used FECs are packet codes and convolutional codes and their cascading use. At present,

the most widely used binary block code in satellite communication is BCH code, and the multi-base

block code is RS code. For convolutional codes with too long a constraint length, in the case that the bit

error rate is low, the convolutional code and Viterbi decoding algorithm are not only simple in

equipment but also suitable for high information rates. They can be closely combined with demodulation

algorithms through soft decision decoding to significantly reduce the demodulation detection threshold

[5].

3.2. Convolutional encoding

Convolutional codes are dust-producing sequences of sent information through a linear, finite-state shift

register. The convolutional code gives three integers n, k, and K description, where k/n represents the

encoding efficiency of the packet code (the information contained in each encoded bit); K is called the

constraint length and represents the number of stages of the k-tuple in the encoding shift register. The

encoder of the convolutional code has memory. That is, the n-tuple produced by the convolution

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

240

encoding process is not only a function of the input k tuple but also a function of the previous K-1 input

k tuple. In practice, n and k often take smaller values, and the ability and complexity of coding are

controlled by changes in k [6].

In satellite communication systems, short-constraint length convolutional codes with a code rate of

1/2 or 3/4 are mostly used as the internal codes of FEC or cascade codes, and the reasons for this analysis

are rough as follows:

Firstly, in the case of medium signal-to-noise ratio, the short-constraint-length convolutional code

using soft decision Viterbi decoding has a higher coding gain than the packet code of the same code rate,

the implementation is simple, and the decoding delay is not significant.

Secondly, convolutional codes with a code rate of less than 1/2 decrease rapidly with the further

decrease of the code rate, while the coding gain does not increase significantly. Therefore, convolutional

codes with a bit rate of less than 1/2 are rarely used.

Finally, due to the continuous improvement of the information rate, it is necessary to adopt a pattern

with a high bit rate and good performance. The truncated convolutional code with a code rate of 1/2 has

a higher bitrate, the implementation is simple, and the performance is better than other 1/V (v>2)

truncated codes, so more 1/2 truncated convolutional codes are used. The cut-off Shortcodes, together

with 1/2 codes, also provide easy adaptive bitrate adjustment [7].

3.3. Viterbi decoding

The decoding of convolutional codes is divided into two categories: algebraic decoding and probabilistic

decoding. Algebraic decoding is rarely used at present because it needs to make full use of convolutional

codes. Among the probability decoding, Viterbi decoding is widely used in satellite communication

equipment. When the length of the coding constraint is not too large, or the bit error rate requirements

are not too high (about 10~), its equipment is relatively simple, the calculation speed is fast, and it can

currently achieve tens of megabits or even hundreds of megabits per second, so it is especially suitable

for correcting random errors in the satellite near-white noise channel [8].

Viterbi decoding is further divided into the hard decision (i.e., using a two-level quantisation decision)

and soft decision (i.e., using a multilevel quantisation decision) s.

Through theoretical calculations, it can be obtained: the use of soft decision decoding is higher than

the gain obtained by hard decision decoding, and the more quantisation levels are used, the greater the

gain obtained, but this means that the complexity of the decoder increases, and the soft decision gain

increases very slowly after greater than eight-level quantisation, so eight-level quantisation is generally

used, and the decoder is not too complicated, and there is a soft decision gain of 2dB.

3.4. Combined use

Combining convolutional code and Viterbi decoding has become almost a universal standard for satellite

communications. Intelsat/International China Excellent Master's Dissertation Full-text Database No. 51,

2011 Information Technology Series 1136-540-48 INTELSAT IESS 308/309 standard, using a Viterbi

code with a limited length of 7. It provides very useful encoding gain, and its short decoding delay and

error burst to make it ideal for low-rate encoded speech applications. For all encoding rates, its short

limit length is a fixed value of 7. Choose a different encoding rate (1/2,3/4 or 7/8); the user exchanges

the bandwidth expansion with the coding gain. Encoding rate 1/2 provides the best improvement in bit

error rate but multiplies the transmission rate, so the bandwidth consumed by the signal also doubles. In

some extreme cases, an encoding rate of 7/8 provides the most appropriate performance improvement

but only extends the transmission bandwidth by 14%. A major advantage of Viterbi's decoding method

is that the performance is independent of the data rate, and there is no significant threshold effect [9].

3.5. The reed-solomon code

The Reed-Solomon code (R-S) is a linear grouping code based on symbols on the finite field GF(2b);

each symbol consists of bits with a code length N=2b-1, an information symbol length of K, and a coding

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

241

rate R=K/N. If we assume that the minimum code distance of the RS (N, K) code is d, then d=N-K+1,

and the error correction ability of this code is t=0.5(N-K).

The main reasons why RS codes are widely used and used as foreign codes are:

Firstly, it has good distance characteristics and is a maximum distance division code.

Secondly, there is an effective hard judgment decoding rule, which makes RS codes with longer

codes practical. We know you can only achieve considerable coding gain at high bit rates when you

have a long code length. Therefore, in actual use, it is desirable to use a more extended code.

Thirdly, since the RS code is a symbol code built on a valid domain, it is convenient to integrate and

improve the working speed. At present, the practical RS code machine has reached hundreds of

megabytes.

Fourthly, RS code has a strong ability to correct burst errors, and both the Viterbi decoder and

satellite fading channel output errors are multi-burst errors, so it is very suitable for the RS decoder.

Finally, the bit error rate performance curve of the RS code on the AWGN channel is at E/N. Higher

is steeper, so its excellent error correction performance can only be reflected in the case of a higher

signal-to-noise ratio, so it is mostly used as an external code [10].

3.6. Chapter summary

Channel coding is the key technology to improve system performance; satellite communication often

uses forward error correction (FEC) technology to achieve channel coding; this chapter first for

INTELSAT recommended for fixed satellite communication convolutional code and Viterbi decoding

analysis, respectively give the principle and some cases of application, and introduce the cascade use of

the two. Then, the application of RS coding is introduced and analysed.

4. Conclusion
Through the analysis of the influencing factors of the link budget of satellite communication, this paper

introduces the main attenuation and interference losses in the process of radio wave transmission and

summarises the main influencing factors to meet the communication capacity and quality requirements

of users while leaving appropriate margins. This paper does not carry out a specific quantitative analysis

but only proposes a comprehensive consideration of the above factors. Then, the important coding

methods are discussed and analysed, including convolutional code, Viterbi decoding, and The Reed-

Solomon code, which provides a theoretical basis and practical reference for the design and performance

optimisation of satellite communication systems. However, for each channel coding method, an exact

bit error rate formula cannot be given like the modulation method, nor can only the theoretical curve be

given, which varies with different coding construction methods. Judging the advantages and

disadvantages of a coding method can only rely on the closer to the Shannon limit, the better. Still, the

practical application also needs to consider the complexity of the equipment implementation, and the

two factors of the performance of the system and the complexity of the equipment should be

comprehensively evaluated. As technology continues to advance, satellite communication is becoming

more diverse and efficient. High-throughput satellite systems with flexible coverage and low cost per

bandwidth are gaining popularity and driving the development of higher frequency bands and diversified

orbits. The progress of multi-beam antennas and communication loads is also contributing to the growth

of satellite communication capabilities. With the continuous breakthrough of cutting-edge technology,

satellite communication will continue to evolve in a more intelligent direction in the future.

References

[1] Li Zhiguo; WEI Ying; Command Information System and Technology, 2014(01 VO 5): 73-76+82.

[2] LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing

University of Aeronautics and Astronautics, 2012.

[3] Influence of antenna characteristics on antenna noise temperature and system signal-to-noise

ratio[J].Journal of Space Electronics & Telemetry, 1961, SET-7(3): 71–79.

[4] Ning Haibin. Radio and Television Information, 2010(6): 87–91.

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

242

[5] MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for

high-orbit satellite communication system[J].Digital Communication World, 2012(7): 65–68.

[6] H. Attar, E. S. Abass, M. Al-Nairat and A. Alrosan, "Convolutionally coded Wideband Code

Division Multiple Access in 6G LEO Satellite Communication System," 2022 International

Engineering Conference on Electrical, Energy, and Artificial Intelligence (EICEEAI), Zarqa,

Jordan, 2022, pp. 1-5, doi: 10.1109/EICEEAI56378.2022.10050493.

[7] Yeon-Mo Yang, Soeun Kim and C. G. Lee, "Performance of an indoor optical wireless

communication system employing convolutional encoding," 2012 Photonics Global

Conference (PGC), Singapore, 2012, pp. 1-3, doi: 10.1109/PGC.2012.6457969.

[8] R. Samy and A. Mahran, "Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe

Weather Conditions," 2020 12th International Conference on Electrical Engineering

(ICEENG), Cairo, Egypt, 2020, pp. 203-207, doi: 10.1109/ICEENG45378.2020.9171745.

[9] T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding

with diversity combining for multi-beam mobile satellite communication systems," in IEEE

Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi

10.1109/49.345872.

[10] Y. Liu, Y. Guan, J. Zhang, G. Wang and Y. Zhang, "Reed-Solomon Codes for Satellite

Communications," 2009 IITA International Conference on Control, Automation and Systems

Engineering (case 2009), Zhangjiajie, China, 2009, pp. 246-249, doi: 10.1109/CASE.2009.30.

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

243

A review of link budget analysis of satellite communication

systems

Jinbao Li

School of Information, North China University of Technology, Beijing, China,100043

1204954031@qq.com

Abstract. At present, the link budget of satellite systems has become an essential part of the

engineering design of satellite communication systems. Through the link budget, the

performance of communication equipment and the loss of signal attenuation and interference

during transmission can be comprehensively analysed, and the equipment resource configuration

and device parameters can be continuously optimised to meet the user's communication capacity

and quality requirements while leaving appropriate margins. This study aims to explore the link

budget of the satellite system, study the parameters, channel characteristics and application of

the satellite link budget, and provide a theoretical basis and practical reference for the design and

performance optimisation of the satellite communication system. Firstly, the research

background and significance of satellite communication links are introduced, and the

characteristics and advantages of other communication systems are analysed and compared from

multiple dimensions. The main factors affecting the link budget, such as path loss, related

atmospheric attenuation, and carrier-to-noise ratio, were mainly discussed using the parameter

estimation method and comparative analysis. Then, from the perspective of channel

characteristics, the critical issues of satellite link budget, including signal-to-noise ratio, code

rate and other factors, are discussed. Based on the above research, this paper summarises the

performance evaluation of satellite communication systems and provides a reference for

practical applications.

Keywords: satellite systems, link budget, signal transmission, Modulation optimisation,

Frequency planning.

1. Introduction
Satellite communication involves transmitting or reflecting radio waves between multiple ground

stations, utilising artificial earth satellites as relay stations.

Compared with other communication methods, satellite communication has the following

characteristics:

The first one is that the communication distance is long, and the cost of building the station has

nothing to do with the communication distance. Secondly, Flexible networking is convenient for

multiple access connections and large communication capacity. Then another characteristic is that the

quality of communication lines is stable and reliable. Finally, the last notable feature is good

manoeuvrability [1].

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

©  2023  The Authors.  This  is  an  open  access  article  distributed  under  the  terms  of  the  Creative  Commons  Attribution  License
4.0

(https://creativecommons.org/licenses/by/4.0/).

238

Therefore, satellite communication has developed rapidly in recent years and has become one of the

most potent modern means of communication, playing an essential role in satellite television,

broadcasting, communication and multimedia systems. When carrying out satellite communication,

proper planning and design of satellite transmission links is an essential basis for satellite users to ensure

the system’s stability.

Before planning the satellite link system, it is necessary to calculate the link and reasonably equip

the ground station equipment according to the calculation results so that the equipment parameters can

not only meet the communication needs but also save costs.

The link budget can be summarised as a basis for weighing gains and losses

Detailed ratios of transmitter and receiver, noise sources and signal gain and attenuation, and the

impact of each device on the overall link process.

2. Relevant parameters and influencing factors 
2.1. Basic path loss

2.1.1. Free space path loss. The basic path loss mainly covers two parts: free space propagation loss

between satellite-ground links and shadow fading [2].

Radio waves usually propagate in free space in the form of electromagnetic waves. The energy of

electromagnetic waves during the propagation process will spread with the increase of propagation

distance, and the propagation loss generated is called free space path loss. The propagation distance of

radio waves is  (km), the carrier frequency is  (GHz), and the free space path loss is  (dB) can

be expressed as

(,) = 32.45 +20 () + 20 () (1)

For satellite-ground communication systems, the distance from the satellite  can be determined by

the satellite altitude  (km) and the elevation angle  (°) can be expressed as

=

sin+ℎ

+ 2ℎ.  (2)

Among them, the radius of the earth  is 6371km.

2.1.2. Shadow fading. Shadow fading refers to the signal fading caused by enormous obstacles

absorbing and diverging signal energy during satellite wireless signal transmission. The shadow fading

model follows a log-normal distribution, which, when measured in dB, is a normal distribution with a

mean of zero and a standard deviation of :

~(0, 

) (3)

Among them, N represents a normal distribution.

2.2. Atmospheric attenuation

Atmospheric attenuation refers to the signal attenuation phenomenon caused by the scattering and

absorption of atmospheric molecules when radio waves propagate in the air. Atmospheric attenuation is

affected by factors such as frequency, distance, weather conditions, etc. For example, as the frequency

increases, atmospheric attenuation increases. In severe weather conditions such as thunderstorms and

haze, atmospheric attenuation is more serious [3].

2.3. Carrier signal-to-noise ratio

The signal-to-noise ratio is the ratio of useful signal power to noise signal power (in the same frequency

band), and the size of SNR is the decisive factor for whether we can accurately extract useful information

from the received wireless signal. A commonly used representation that represents the ratio of signal

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

239

energy to noise power spectral density in each bit of time. Different signal modulation methods have

different signal-to-noise ratios. That is, the bit error rate performance that can be achieved is different,

so there are different ones.

For QPSK, the most commonly used modulation method in satellite communications, If the required

bit error rate is not higher than10, The required signal [/] is 9.598dB. This value is usually 10dB

in the satellite communication link budget.

2.4. Simplified handling of interference estimation

In link budget calculation, in addition to the C/T or C/N of the uplink and downlink, factors such as

cross-polarization interference, adjacent satellite interference, and intermodulation interference should

also be considered. When considering cross-polarization interference, the ratio of the power spectral

density of the interfered signal to that of the interference signal, as well as the comprehensive effects of

the polarisation isolation of the ground antenna and the satellite transceiver antenna, should be

considered. Assuming that two polarisation transceivers have the same operating status, and both

polarisation carriers only occupy the average power of the transceiver, the carrier-to-interference ratio

of cross-polarization interference can be simplified as the comprehensive impact of the antenna

polarisation isolation. In general, in adjacent satellite interference, downlink interference plays a

decisive role. The C/I of adjacent satellite interference is determined by the ratio of the downlink EIRP

spectral density of the two carriers at the receiving site and the difference in off-axis gain of the receiving

antenna (the difference between the maximum receiving gain of the ground antenna pointing to the

satellite and the off-axis receiving gain pointing to the adjacent satellite). The calculation of the above

three interference factors is difficult to obtain accurate results due to insufficient data. As the impact of

these factors on the link budget result is limited, a simplified estimation method is usually adopted,

which only calculates the comprehensive C/N of the uplink and downlink and then subtracts 0.5 to 2dB

of interference factors or does not deduct at all. The link budget estimation result obtained in this way

generally has an error within 1dB compared to the different results calculated by various satellite

companies [4].

3. Coding analysis 
3.1. Overall overview

In digital satellite communication systems, in order to improve the transmission quality of information

and improve the performance of the system, bit error rate and channel coding is usually used. Due to the

influence of noise and interference in the actual channel, bit errors will inevitably occur during

transmission. In memoryless channels, noise affects each transmission element independently and

randomly, so errors occur independently and randomly in the received sequence. The use of forward

error correction coding (FEC) can effectively correct such errors.

Commonly used FECs are packet codes and convolutional codes and their cascading use. At present,

the most widely used binary block code in satellite communication is BCH code, and the multi-base

block code is RS code. For convolutional codes with too long a constraint length, in the case that the bit

error rate is low, the convolutional code and Viterbi decoding algorithm are not only simple in

equipment but also suitable for high information rates. They can be closely combined with demodulation

algorithms through soft decision decoding to significantly reduce the demodulation detection threshold

[5].

3.2. Convolutional encoding

Convolutional codes are dust-producing sequences of sent information through a linear, finite-state shift

register. The convolutional code gives three integers n, k, and K description, where k/n represents the

encoding efficiency of the packet code (the information contained in each encoded bit); K is called the

constraint length and represents the number of stages of the k-tuple in the encoding shift register. The

encoder of the convolutional code has memory. That is, the n-tuple produced by the convolution

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

240

encoding process is not only a function of the input k tuple but also a function of the previous K-1 input

k tuple. In practice, n and k often take smaller values, and the ability and complexity of coding are

controlled by changes in k [6].

In satellite communication systems, short-constraint length convolutional codes with a code rate of

1/2 or 3/4 are mostly used as the internal codes of FEC or cascade codes, and the reasons for this analysis

are rough as follows:

Firstly, in the case of medium signal-to-noise ratio, the short-constraint-length convolutional code

using soft decision Viterbi decoding has a higher coding gain than the packet code of the same code rate,

the implementation is simple, and the decoding delay is not significant.

Secondly, convolutional codes with a code rate of less than 1/2 decrease rapidly with the further

decrease of the code rate, while the coding gain does not increase significantly. Therefore, convolutional

codes with a bit rate of less than 1/2 are rarely used.

Finally, due to the continuous improvement of the information rate, it is necessary to adopt a pattern

with a high bit rate and good performance. The truncated convolutional code with a code rate of 1/2 has

a higher bitrate, the implementation is simple, and the performance is better than other 1/V (v>2)

truncated codes, so more 1/2 truncated convolutional codes are used. The cut-off Shortcodes, together

with 1/2 codes, also provide easy adaptive bitrate adjustment [7].

3.3. Viterbi decoding

The decoding of convolutional codes is divided into two categories: algebraic decoding and probabilistic

decoding. Algebraic decoding is rarely used at present because it needs to make full use of convolutional

codes. Among the probability decoding, Viterbi decoding is widely used in satellite communication

equipment. When the length of the coding constraint is not too large, or the bit error rate requirements

are not too high (about 10~), its equipment is relatively simple, the calculation speed is fast, and it can

currently achieve tens of megabits or even hundreds of megabits per second, so it is especially suitable

for correcting random errors in the satellite near-white noise channel [8].

Viterbi decoding is further divided into the hard decision (i.e., using a two-level quantisation decision)

and soft decision (i.e., using a multilevel quantisation decision) s.

Through theoretical calculations, it can be obtained: the use of soft decision decoding is higher than

the gain obtained by hard decision decoding, and the more quantisation levels are used, the greater the

gain obtained, but this means that the complexity of the decoder increases, and the soft decision gain

increases very slowly after greater than eight-level quantisation, so eight-level quantisation is generally

used, and the decoder is not too complicated, and there is a soft decision gain of 2dB.

3.4. Combined use

Combining convolutional code and Viterbi decoding has become almost a universal standard for satellite

communications. Intelsat/International China Excellent Master's Dissertation Full-text Database No. 51,

2011 Information Technology Series 1136-540-48 INTELSAT IESS 308/309 standard, using a Viterbi

code with a limited length of 7. It provides very useful encoding gain, and its short decoding delay and

error burst to make it ideal for low-rate encoded speech applications. For all encoding rates, its short

limit length is a fixed value of 7. Choose a different encoding rate (1/2,3/4 or 7/8); the user exchanges

the bandwidth expansion with the coding gain. Encoding rate 1/2 provides the best improvement in bit

error rate but multiplies the transmission rate, so the bandwidth consumed by the signal also doubles. In

some extreme cases, an encoding rate of 7/8 provides the most appropriate performance improvement

but only extends the transmission bandwidth by 14%. A major advantage of Viterbi's decoding method

is that the performance is independent of the data rate, and there is no significant threshold effect [9].

3.5. The reed-solomon code

The Reed-Solomon code (R-S) is a linear grouping code based on symbols on the finite field GF(2b);

each symbol consists of bits with a code length N=2b-1, an information symbol length of K, and a coding

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

241

rate R=K/N. If we assume that the minimum code distance of the RS (N, K) code is d, then d=N-K+1,

and the error correction ability of this code is t=0.5(N-K).

The main reasons why RS codes are widely used and used as foreign codes are:

Firstly, it has good distance characteristics and is a maximum distance division code.

Secondly, there is an effective hard judgment decoding rule, which makes RS codes with longer

codes practical. We know you can only achieve considerable coding gain at high bit rates when you

have a long code length. Therefore, in actual use, it is desirable to use a more extended code.

Thirdly, since the RS code is a symbol code built on a valid domain, it is convenient to integrate and

improve the working speed. At present, the practical RS code machine has reached hundreds of

megabytes.

Fourthly, RS code has a strong ability to correct burst errors, and both the Viterbi decoder and

satellite fading channel output errors are multi-burst errors, so it is very suitable for the RS decoder.

Finally, the bit error rate performance curve of the RS code on the AWGN channel is at E/N. Higher

is steeper, so its excellent error correction performance can only be reflected in the case of a higher

signal-to-noise ratio, so it is mostly used as an external code [10].

3.6. Chapter summary

Channel coding is the key technology to improve system performance; satellite communication often

uses forward error correction (FEC) technology to achieve channel coding; this chapter first for

INTELSAT recommended for fixed satellite communication convolutional code and Viterbi decoding

analysis, respectively give the principle and some cases of application, and introduce the cascade use of

the two. Then, the application of RS coding is introduced and analysed.

4. Conclusion
Through the analysis of the influencing factors of the link budget of satellite communication, this paper

introduces the main attenuation and interference losses in the process of radio wave transmission and

summarises the main influencing factors to meet the communication capacity and quality requirements

of users while leaving appropriate margins. This paper does not carry out a specific quantitative analysis

but only proposes a comprehensive consideration of the above factors. Then, the important coding

methods are discussed and analysed, including convolutional code, Viterbi decoding, and The Reed-

Solomon code, which provides a theoretical basis and practical reference for the design and performance

optimisation of satellite communication systems. However, for each channel coding method, an exact

bit error rate formula cannot be given like the modulation method, nor can only the theoretical curve be

given, which varies with different coding construction methods. Judging the advantages and

disadvantages of a coding method can only rely on the closer to the Shannon limit, the better. Still, the

practical application also needs to consider the complexity of the equipment implementation, and the

two factors of the performance of the system and the complexity of the equipment should be

comprehensively evaluated. As technology continues to advance, satellite communication is becoming

more diverse and efficient. High-throughput satellite systems with flexible coverage and low cost per

bandwidth are gaining popularity and driving the development of higher frequency bands and diversified

orbits. The progress of multi-beam antennas and communication loads is also contributing to the growth

of satellite communication capabilities. With the continuous breakthrough of cutting-edge technology,

satellite communication will continue to evolve in a more intelligent direction in the future.

References

[1] Li Zhiguo; WEI Ying; Command Information System and Technology, 2014(01 VO 5): 73-76+82.

[2] LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing

University of Aeronautics and Astronautics, 2012.

[3] Influence of antenna characteristics on antenna noise temperature and system signal-to-noise

ratio[J].Journal of Space Electronics & Telemetry, 1961, SET-7(3): 71–79.

[4] Ning Haibin. Radio and Television Information, 2010(6): 87–91.

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

242

[5] MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for

high-orbit satellite communication system[J].Digital Communication World, 2012(7): 65–68.

[6] H. Attar, E. S. Abass, M. Al-Nairat and A. Alrosan, "Convolutionally coded Wideband Code

Division Multiple Access in 6G LEO Satellite Communication System," 2022 International

Engineering Conference on Electrical, Energy, and Artificial Intelligence (EICEEAI), Zarqa,

Jordan, 2022, pp. 1-5, doi: 10.1109/EICEEAI56378.2022.10050493.

[7] Yeon-Mo Yang, Soeun Kim and C. G. Lee, "Performance of an indoor optical wireless

communication system employing convolutional encoding," 2012 Photonics Global

Conference (PGC), Singapore, 2012, pp. 1-3, doi: 10.1109/PGC.2012.6457969.

[8] R. Samy and A. Mahran, "Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe

Weather Conditions," 2020 12th International Conference on Electrical Engineering

(ICEENG), Cairo, Egypt, 2020, pp. 203-207, doi: 10.1109/ICEENG45378.2020.9171745.

[9] T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding

with diversity combining for multi-beam mobile satellite communication systems," in IEEE

Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi

10.1109/49.345872.

[10] Y. Liu, Y. Guan, J. Zhang, G. Wang and Y. Zhang, "Reed-Solomon Codes for Satellite

Communications," 2009 IITA International Conference on Control, Automation and Systems

Engineering (case 2009), Zhangjiajie, China, 2009, pp. 246-249, doi: 10.1109/CASE.2009.30.

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

243

A review of link budget analysis of satellite communication

systems

Jinbao Li

School of Information, North China University of Technology, Beijing, China,100043

1204954031@qq.com

Abstract. At present, the link budget of satellite systems has become an essential part of the

engineering design of satellite communication systems. Through the link budget, the

performance of communication equipment and the loss of signal attenuation and interference

during transmission can be comprehensively analysed, and the equipment resource configuration

and device parameters can be continuously optimised to meet the user's communication capacity

and quality requirements while leaving appropriate margins. This study aims to explore the link

budget of the satellite system, study the parameters, channel characteristics and application of

the satellite link budget, and provide a theoretical basis and practical reference for the design and

performance optimisation of the satellite communication system. Firstly, the research

background and significance of satellite communication links are introduced, and the

characteristics and advantages of other communication systems are analysed and compared from

multiple dimensions. The main factors affecting the link budget, such as path loss, related

atmospheric attenuation, and carrier-to-noise ratio, were mainly discussed using the parameter

estimation method and comparative analysis. Then, from the perspective of channel

characteristics, the critical issues of satellite link budget, including signal-to-noise ratio, code

rate and other factors, are discussed. Based on the above research, this paper summarises the

performance evaluation of satellite communication systems and provides a reference for

practical applications.

Keywords: satellite systems, link budget, signal transmission, Modulation optimisation,

Frequency planning.

1. Introduction
Satellite communication involves transmitting or reflecting radio waves between multiple ground

stations, utilising artificial earth satellites as relay stations.

Compared with other communication methods, satellite communication has the following

characteristics:

The first one is that the communication distance is long, and the cost of building the station has

nothing to do with the communication distance. Secondly, Flexible networking is convenient for

multiple access connections and large communication capacity. Then another characteristic is that the

quality of communication lines is stable and reliable. Finally, the last notable feature is good

manoeuvrability [1].

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

©  2023  The Authors.  This  is  an  open  access  article  distributed  under  the  terms  of  the  Creative  Commons  Attribution  License
4.0

(https://creativecommons.org/licenses/by/4.0/).

238

Therefore, satellite communication has developed rapidly in recent years and has become one of the

most potent modern means of communication, playing an essential role in satellite television,

broadcasting, communication and multimedia systems. When carrying out satellite communication,

proper planning and design of satellite transmission links is an essential basis for satellite users to ensure

the system’s stability.

Before planning the satellite link system, it is necessary to calculate the link and reasonably equip

the ground station equipment according to the calculation results so that the equipment parameters can

not only meet the communication needs but also save costs.

The link budget can be summarised as a basis for weighing gains and losses

Detailed ratios of transmitter and receiver, noise sources and signal gain and attenuation, and the

impact of each device on the overall link process.

2. Relevant parameters and influencing factors 
2.1. Basic path loss

2.1.1. Free space path loss. The basic path loss mainly covers two parts: free space propagation loss

between satellite-ground links and shadow fading [2].

Radio waves usually propagate in free space in the form of electromagnetic waves. The energy of

electromagnetic waves during the propagation process will spread with the increase of propagation

distance, and the propagation loss generated is called free space path loss. The propagation distance of

radio waves is  (km), the carrier frequency is  (GHz), and the free space path loss is  (dB) can

be expressed as

(,) = 32.45 +20 () + 20 () (1)

For satellite-ground communication systems, the distance from the satellite  can be determined by

the satellite altitude  (km) and the elevation angle  (°) can be expressed as

=

sin+ℎ

+ 2ℎ.  (2)

Among them, the radius of the earth  is 6371km.

2.1.2. Shadow fading. Shadow fading refers to the signal fading caused by enormous obstacles

absorbing and diverging signal energy during satellite wireless signal transmission. The shadow fading

model follows a log-normal distribution, which, when measured in dB, is a normal distribution with a

mean of zero and a standard deviation of :

~(0, 

) (3)

Among them, N represents a normal distribution.

2.2. Atmospheric attenuation

Atmospheric attenuation refers to the signal attenuation phenomenon caused by the scattering and

absorption of atmospheric molecules when radio waves propagate in the air. Atmospheric attenuation is

affected by factors such as frequency, distance, weather conditions, etc. For example, as the frequency

increases, atmospheric attenuation increases. In severe weather conditions such as thunderstorms and

haze, atmospheric attenuation is more serious [3].

2.3. Carrier signal-to-noise ratio

The signal-to-noise ratio is the ratio of useful signal power to noise signal power (in the same frequency

band), and the size of SNR is the decisive factor for whether we can accurately extract useful information

from the received wireless signal. A commonly used representation that represents the ratio of signal

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

239

energy to noise power spectral density in each bit of time. Different signal modulation methods have

different signal-to-noise ratios. That is, the bit error rate performance that can be achieved is different,

so there are different ones.

For QPSK, the most commonly used modulation method in satellite communications, If the required

bit error rate is not higher than10, The required signal [/] is 9.598dB. This value is usually 10dB

in the satellite communication link budget.

2.4. Simplified handling of interference estimation

In link budget calculation, in addition to the C/T or C/N of the uplink and downlink, factors such as

cross-polarization interference, adjacent satellite interference, and intermodulation interference should

also be considered. When considering cross-polarization interference, the ratio of the power spectral

density of the interfered signal to that of the interference signal, as well as the comprehensive effects of

the polarisation isolation of the ground antenna and the satellite transceiver antenna, should be

considered. Assuming that two polarisation transceivers have the same operating status, and both

polarisation carriers only occupy the average power of the transceiver, the carrier-to-interference ratio

of cross-polarization interference can be simplified as the comprehensive impact of the antenna

polarisation isolation. In general, in adjacent satellite interference, downlink interference plays a

decisive role. The C/I of adjacent satellite interference is determined by the ratio of the downlink EIRP

spectral density of the two carriers at the receiving site and the difference in off-axis gain of the receiving

antenna (the difference between the maximum receiving gain of the ground antenna pointing to the

satellite and the off-axis receiving gain pointing to the adjacent satellite). The calculation of the above

three interference factors is difficult to obtain accurate results due to insufficient data. As the impact of

these factors on the link budget result is limited, a simplified estimation method is usually adopted,

which only calculates the comprehensive C/N of the uplink and downlink and then subtracts 0.5 to 2dB

of interference factors or does not deduct at all. The link budget estimation result obtained in this way

generally has an error within 1dB compared to the different results calculated by various satellite

companies [4].

3. Coding analysis 
3.1. Overall overview

In digital satellite communication systems, in order to improve the transmission quality of information

and improve the performance of the system, bit error rate and channel coding is usually used. Due to the

influence of noise and interference in the actual channel, bit errors will inevitably occur during

transmission. In memoryless channels, noise affects each transmission element independently and

randomly, so errors occur independently and randomly in the received sequence. The use of forward

error correction coding (FEC) can effectively correct such errors.

Commonly used FECs are packet codes and convolutional codes and their cascading use. At present,

the most widely used binary block code in satellite communication is BCH code, and the multi-base

block code is RS code. For convolutional codes with too long a constraint length, in the case that the bit

error rate is low, the convolutional code and Viterbi decoding algorithm are not only simple in

equipment but also suitable for high information rates. They can be closely combined with demodulation

algorithms through soft decision decoding to significantly reduce the demodulation detection threshold

[5].

3.2. Convolutional encoding

Convolutional codes are dust-producing sequences of sent information through a linear, finite-state shift

register. The convolutional code gives three integers n, k, and K description, where k/n represents the

encoding efficiency of the packet code (the information contained in each encoded bit); K is called the

constraint length and represents the number of stages of the k-tuple in the encoding shift register. The

encoder of the convolutional code has memory. That is, the n-tuple produced by the convolution

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

240

encoding process is not only a function of the input k tuple but also a function of the previous K-1 input

k tuple. In practice, n and k often take smaller values, and the ability and complexity of coding are

controlled by changes in k [6].

In satellite communication systems, short-constraint length convolutional codes with a code rate of

1/2 or 3/4 are mostly used as the internal codes of FEC or cascade codes, and the reasons for this analysis

are rough as follows:

Firstly, in the case of medium signal-to-noise ratio, the short-constraint-length convolutional code

using soft decision Viterbi decoding has a higher coding gain than the packet code of the same code rate,

the implementation is simple, and the decoding delay is not significant.

Secondly, convolutional codes with a code rate of less than 1/2 decrease rapidly with the further

decrease of the code rate, while the coding gain does not increase significantly. Therefore, convolutional

codes with a bit rate of less than 1/2 are rarely used.

Finally, due to the continuous improvement of the information rate, it is necessary to adopt a pattern

with a high bit rate and good performance. The truncated convolutional code with a code rate of 1/2 has

a higher bitrate, the implementation is simple, and the performance is better than other 1/V (v>2)

truncated codes, so more 1/2 truncated convolutional codes are used. The cut-off Shortcodes, together

with 1/2 codes, also provide easy adaptive bitrate adjustment [7].

3.3. Viterbi decoding

The decoding of convolutional codes is divided into two categories: algebraic decoding and probabilistic

decoding. Algebraic decoding is rarely used at present because it needs to make full use of convolutional

codes. Among the probability decoding, Viterbi decoding is widely used in satellite communication

equipment. When the length of the coding constraint is not too large, or the bit error rate requirements

are not too high (about 10~), its equipment is relatively simple, the calculation speed is fast, and it can

currently achieve tens of megabits or even hundreds of megabits per second, so it is especially suitable

for correcting random errors in the satellite near-white noise channel [8].

Viterbi decoding is further divided into the hard decision (i.e., using a two-level quantisation decision)

and soft decision (i.e., using a multilevel quantisation decision) s.

Through theoretical calculations, it can be obtained: the use of soft decision decoding is higher than

the gain obtained by hard decision decoding, and the more quantisation levels are used, the greater the

gain obtained, but this means that the complexity of the decoder increases, and the soft decision gain

increases very slowly after greater than eight-level quantisation, so eight-level quantisation is generally

used, and the decoder is not too complicated, and there is a soft decision gain of 2dB.

3.4. Combined use

Combining convolutional code and Viterbi decoding has become almost a universal standard for satellite

communications. Intelsat/International China Excellent Master's Dissertation Full-text Database No. 51,

2011 Information Technology Series 1136-540-48 INTELSAT IESS 308/309 standard, using a Viterbi

code with a limited length of 7. It provides very useful encoding gain, and its short decoding delay and

error burst to make it ideal for low-rate encoded speech applications. For all encoding rates, its short

limit length is a fixed value of 7. Choose a different encoding rate (1/2,3/4 or 7/8); the user exchanges

the bandwidth expansion with the coding gain. Encoding rate 1/2 provides the best improvement in bit

error rate but multiplies the transmission rate, so the bandwidth consumed by the signal also doubles. In

some extreme cases, an encoding rate of 7/8 provides the most appropriate performance improvement

but only extends the transmission bandwidth by 14%. A major advantage of Viterbi's decoding method

is that the performance is independent of the data rate, and there is no significant threshold effect [9].

3.5. The reed-solomon code

The Reed-Solomon code (R-S) is a linear grouping code based on symbols on the finite field GF(2b);

each symbol consists of bits with a code length N=2b-1, an information symbol length of K, and a coding

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

241

rate R=K/N. If we assume that the minimum code distance of the RS (N, K) code is d, then d=N-K+1,

and the error correction ability of this code is t=0.5(N-K).

The main reasons why RS codes are widely used and used as foreign codes are:

Firstly, it has good distance characteristics and is a maximum distance division code.

Secondly, there is an effective hard judgment decoding rule, which makes RS codes with longer

codes practical. We know you can only achieve considerable coding gain at high bit rates when you

have a long code length. Therefore, in actual use, it is desirable to use a more extended code.

Thirdly, since the RS code is a symbol code built on a valid domain, it is convenient to integrate and

improve the working speed. At present, the practical RS code machine has reached hundreds of

megabytes.

Fourthly, RS code has a strong ability to correct burst errors, and both the Viterbi decoder and

satellite fading channel output errors are multi-burst errors, so it is very suitable for the RS decoder.

Finally, the bit error rate performance curve of the RS code on the AWGN channel is at E/N. Higher

is steeper, so its excellent error correction performance can only be reflected in the case of a higher

signal-to-noise ratio, so it is mostly used as an external code [10].

3.6. Chapter summary

Channel coding is the key technology to improve system performance; satellite communication often

uses forward error correction (FEC) technology to achieve channel coding; this chapter first for

INTELSAT recommended for fixed satellite communication convolutional code and Viterbi decoding

analysis, respectively give the principle and some cases of application, and introduce the cascade use of

the two. Then, the application of RS coding is introduced and analysed.

4. Conclusion
Through the analysis of the influencing factors of the link budget of satellite communication, this paper

introduces the main attenuation and interference losses in the process of radio wave transmission and

summarises the main influencing factors to meet the communication capacity and quality requirements

of users while leaving appropriate margins. This paper does not carry out a specific quantitative analysis

but only proposes a comprehensive consideration of the above factors. Then, the important coding

methods are discussed and analysed, including convolutional code, Viterbi decoding, and The Reed-

Solomon code, which provides a theoretical basis and practical reference for the design and performance

optimisation of satellite communication systems. However, for each channel coding method, an exact

bit error rate formula cannot be given like the modulation method, nor can only the theoretical curve be

given, which varies with different coding construction methods. Judging the advantages and

disadvantages of a coding method can only rely on the closer to the Shannon limit, the better. Still, the

practical application also needs to consider the complexity of the equipment implementation, and the

two factors of the performance of the system and the complexity of the equipment should be

comprehensively evaluated. As technology continues to advance, satellite communication is becoming

more diverse and efficient. High-throughput satellite systems with flexible coverage and low cost per

bandwidth are gaining popularity and driving the development of higher frequency bands and diversified

orbits. The progress of multi-beam antennas and communication loads is also contributing to the growth

of satellite communication capabilities. With the continuous breakthrough of cutting-edge technology,

satellite communication will continue to evolve in a more intelligent direction in the future.

References

[1] Li Zhiguo; WEI Ying; Command Information System and Technology, 2014(01 VO 5): 73-76+82.

[2] LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing

University of Aeronautics and Astronautics, 2012.

[3] Influence of antenna characteristics on antenna noise temperature and system signal-to-noise

ratio[J].Journal of Space Electronics & Telemetry, 1961, SET-7(3): 71–79.

[4] Ning Haibin. Radio and Television Information, 2010(6): 87–91.

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

242

[5] MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for

high-orbit satellite communication system[J].Digital Communication World, 2012(7): 65–68.

[6] H. Attar, E. S. Abass, M. Al-Nairat and A. Alrosan, "Convolutionally coded Wideband Code

Division Multiple Access in 6G LEO Satellite Communication System," 2022 International

Engineering Conference on Electrical, Energy, and Artificial Intelligence (EICEEAI), Zarqa,

Jordan, 2022, pp. 1-5, doi: 10.1109/EICEEAI56378.2022.10050493.

[7] Yeon-Mo Yang, Soeun Kim and C. G. Lee, "Performance of an indoor optical wireless

communication system employing convolutional encoding," 2012 Photonics Global

Conference (PGC), Singapore, 2012, pp. 1-3, doi: 10.1109/PGC.2012.6457969.

[8] R. Samy and A. Mahran, "Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe

Weather Conditions," 2020 12th International Conference on Electrical Engineering

(ICEENG), Cairo, Egypt, 2020, pp. 203-207, doi: 10.1109/ICEENG45378.2020.9171745.

[9] T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding

with diversity combining for multi-beam mobile satellite communication systems," in IEEE

Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi

10.1109/49.345872.

[10] Y. Liu, Y. Guan, J. Zhang, G. Wang and Y. Zhang, "Reed-Solomon Codes for Satellite

Communications," 2009 IITA International Conference on Control, Automation and Systems

Engineering (case 2009), Zhangjiajie, China, 2009, pp. 246-249, doi: 10.1109/CASE.2009.30.

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

243

A review of link budget analysis of satellite communication

systems

Jinbao Li

School of Information, North China University of Technology, Beijing, China,100043

1204954031@qq.com

Abstract. At present, the link budget of satellite systems has become an essential part of the

engineering design of satellite communication systems. Through the link budget, the

performance of communication equipment and the loss of signal attenuation and interference

during transmission can be comprehensively analysed, and the equipment resource configuration

and device parameters can be continuously optimised to meet the user's communication capacity

and quality requirements while leaving appropriate margins. This study aims to explore the link

budget of the satellite system, study the parameters, channel characteristics and application of

the satellite link budget, and provide a theoretical basis and practical reference for the design and

performance optimisation of the satellite communication system. Firstly, the research

background and significance of satellite communication links are introduced, and the

characteristics and advantages of other communication systems are analysed and compared from

multiple dimensions. The main factors affecting the link budget, such as path loss, related

atmospheric attenuation, and carrier-to-noise ratio, were mainly discussed using the parameter

estimation method and comparative analysis. Then, from the perspective of channel

characteristics, the critical issues of satellite link budget, including signal-to-noise ratio, code

rate and other factors, are discussed. Based on the above research, this paper summarises the

performance evaluation of satellite communication systems and provides a reference for

practical applications.

Keywords: satellite systems, link budget, signal transmission, Modulation optimisation,

Frequency planning.

1. Introduction
Satellite communication involves transmitting or reflecting radio waves between multiple ground

stations, utilising artificial earth satellites as relay stations.

Compared with other communication methods, satellite communication has the following

characteristics:

The first one is that the communication distance is long, and the cost of building the station has

nothing to do with the communication distance. Secondly, Flexible networking is convenient for

multiple access connections and large communication capacity. Then another characteristic is that the

quality of communication lines is stable and reliable. Finally, the last notable feature is good

manoeuvrability [1].

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

©  2023  The Authors.  This  is  an  open  access  article  distributed  under  the  terms  of  the  Creative  Commons  Attribution  License
4.0

(https://creativecommons.org/licenses/by/4.0/).

238

Therefore, satellite communication has developed rapidly in recent years and has become one of the

most potent modern means of communication, playing an essential role in satellite television,

broadcasting, communication and multimedia systems. When carrying out satellite communication,

proper planning and design of satellite transmission links is an essential basis for satellite users to ensure

the system’s stability.

Before planning the satellite link system, it is necessary to calculate the link and reasonably equip

the ground station equipment according to the calculation results so that the equipment parameters can

not only meet the communication needs but also save costs.

The link budget can be summarised as a basis for weighing gains and losses

Detailed ratios of transmitter and receiver, noise sources and signal gain and attenuation, and the

impact of each device on the overall link process.

2. Relevant parameters and influencing factors 
2.1. Basic path loss

2.1.1. Free space path loss. The basic path loss mainly covers two parts: free space propagation loss

between satellite-ground links and shadow fading [2].

Radio waves usually propagate in free space in the form of electromagnetic waves. The energy of

electromagnetic waves during the propagation process will spread with the increase of propagation

distance, and the propagation loss generated is called free space path loss. The propagation distance of

radio waves is  (km), the carrier frequency is  (GHz), and the free space path loss is  (dB) can

be expressed as

(,) = 32.45 +20 () + 20 () (1)

For satellite-ground communication systems, the distance from the satellite  can be determined by

the satellite altitude  (km) and the elevation angle  (°) can be expressed as

=

sin+ℎ

+ 2ℎ.  (2)

Among them, the radius of the earth  is 6371km.

2.1.2. Shadow fading. Shadow fading refers to the signal fading caused by enormous obstacles

absorbing and diverging signal energy during satellite wireless signal transmission. The shadow fading

model follows a log-normal distribution, which, when measured in dB, is a normal distribution with a

mean of zero and a standard deviation of :

~(0, 

) (3)

Among them, N represents a normal distribution.

2.2. Atmospheric attenuation

Atmospheric attenuation refers to the signal attenuation phenomenon caused by the scattering and

absorption of atmospheric molecules when radio waves propagate in the air. Atmospheric attenuation is

affected by factors such as frequency, distance, weather conditions, etc. For example, as the frequency

increases, atmospheric attenuation increases. In severe weather conditions such as thunderstorms and

haze, atmospheric attenuation is more serious [3].

2.3. Carrier signal-to-noise ratio

The signal-to-noise ratio is the ratio of useful signal power to noise signal power (in the same frequency

band), and the size of SNR is the decisive factor for whether we can accurately extract useful information

from the received wireless signal. A commonly used representation that represents the ratio of signal

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

239

energy to noise power spectral density in each bit of time. Different signal modulation methods have

different signal-to-noise ratios. That is, the bit error rate performance that can be achieved is different,

so there are different ones.

For QPSK, the most commonly used modulation method in satellite communications, If the required

bit error rate is not higher than10, The required signal [/] is 9.598dB. This value is usually 10dB

in the satellite communication link budget.

2.4. Simplified handling of interference estimation

In link budget calculation, in addition to the C/T or C/N of the uplink and downlink, factors such as

cross-polarization interference, adjacent satellite interference, and intermodulation interference should

also be considered. When considering cross-polarization interference, the ratio of the power spectral

density of the interfered signal to that of the interference signal, as well as the comprehensive effects of

the polarisation isolation of the ground antenna and the satellite transceiver antenna, should be

considered. Assuming that two polarisation transceivers have the same operating status, and both

polarisation carriers only occupy the average power of the transceiver, the carrier-to-interference ratio

of cross-polarization interference can be simplified as the comprehensive impact of the antenna

polarisation isolation. In general, in adjacent satellite interference, downlink interference plays a

decisive role. The C/I of adjacent satellite interference is determined by the ratio of the downlink EIRP

spectral density of the two carriers at the receiving site and the difference in off-axis gain of the receiving

antenna (the difference between the maximum receiving gain of the ground antenna pointing to the

satellite and the off-axis receiving gain pointing to the adjacent satellite). The calculation of the above

three interference factors is difficult to obtain accurate results due to insufficient data. As the impact of

these factors on the link budget result is limited, a simplified estimation method is usually adopted,

which only calculates the comprehensive C/N of the uplink and downlink and then subtracts 0.5 to 2dB

of interference factors or does not deduct at all. The link budget estimation result obtained in this way

generally has an error within 1dB compared to the different results calculated by various satellite

companies [4].

3. Coding analysis 
3.1. Overall overview

In digital satellite communication systems, in order to improve the transmission quality of information

and improve the performance of the system, bit error rate and channel coding is usually used. Due to the

influence of noise and interference in the actual channel, bit errors will inevitably occur during

transmission. In memoryless channels, noise affects each transmission element independently and

randomly, so errors occur independently and randomly in the received sequence. The use of forward

error correction coding (FEC) can effectively correct such errors.

Commonly used FECs are packet codes and convolutional codes and their cascading use. At present,

the most widely used binary block code in satellite communication is BCH code, and the multi-base

block code is RS code. For convolutional codes with too long a constraint length, in the case that the bit

error rate is low, the convolutional code and Viterbi decoding algorithm are not only simple in

equipment but also suitable for high information rates. They can be closely combined with demodulation

algorithms through soft decision decoding to significantly reduce the demodulation detection threshold

[5].

3.2. Convolutional encoding

Convolutional codes are dust-producing sequences of sent information through a linear, finite-state shift

register. The convolutional code gives three integers n, k, and K description, where k/n represents the

encoding efficiency of the packet code (the information contained in each encoded bit); K is called the

constraint length and represents the number of stages of the k-tuple in the encoding shift register. The

encoder of the convolutional code has memory. That is, the n-tuple produced by the convolution

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

240

encoding process is not only a function of the input k tuple but also a function of the previous K-1 input

k tuple. In practice, n and k often take smaller values, and the ability and complexity of coding are

controlled by changes in k [6].

In satellite communication systems, short-constraint length convolutional codes with a code rate of

1/2 or 3/4 are mostly used as the internal codes of FEC or cascade codes, and the reasons for this analysis

are rough as follows:

Firstly, in the case of medium signal-to-noise ratio, the short-constraint-length convolutional code

using soft decision Viterbi decoding has a higher coding gain than the packet code of the same code rate,

the implementation is simple, and the decoding delay is not significant.

Secondly, convolutional codes with a code rate of less than 1/2 decrease rapidly with the further

decrease of the code rate, while the coding gain does not increase significantly. Therefore, convolutional

codes with a bit rate of less than 1/2 are rarely used.

Finally, due to the continuous improvement of the information rate, it is necessary to adopt a pattern

with a high bit rate and good performance. The truncated convolutional code with a code rate of 1/2 has

a higher bitrate, the implementation is simple, and the performance is better than other 1/V (v>2)

truncated codes, so more 1/2 truncated convolutional codes are used. The cut-off Shortcodes, together

with 1/2 codes, also provide easy adaptive bitrate adjustment [7].

3.3. Viterbi decoding

The decoding of convolutional codes is divided into two categories: algebraic decoding and probabilistic

decoding. Algebraic decoding is rarely used at present because it needs to make full use of convolutional

codes. Among the probability decoding, Viterbi decoding is widely used in satellite communication

equipment. When the length of the coding constraint is not too large, or the bit error rate requirements

are not too high (about 10~), its equipment is relatively simple, the calculation speed is fast, and it can

currently achieve tens of megabits or even hundreds of megabits per second, so it is especially suitable

for correcting random errors in the satellite near-white noise channel [8].

Viterbi decoding is further divided into the hard decision (i.e., using a two-level quantisation decision)

and soft decision (i.e., using a multilevel quantisation decision) s.

Through theoretical calculations, it can be obtained: the use of soft decision decoding is higher than

the gain obtained by hard decision decoding, and the more quantisation levels are used, the greater the

gain obtained, but this means that the complexity of the decoder increases, and the soft decision gain

increases very slowly after greater than eight-level quantisation, so eight-level quantisation is generally

used, and the decoder is not too complicated, and there is a soft decision gain of 2dB.

3.4. Combined use

Combining convolutional code and Viterbi decoding has become almost a universal standard for satellite

communications. Intelsat/International China Excellent Master's Dissertation Full-text Database No. 51,

2011 Information Technology Series 1136-540-48 INTELSAT IESS 308/309 standard, using a Viterbi

code with a limited length of 7. It provides very useful encoding gain, and its short decoding delay and

error burst to make it ideal for low-rate encoded speech applications. For all encoding rates, its short

limit length is a fixed value of 7. Choose a different encoding rate (1/2,3/4 or 7/8); the user exchanges

the bandwidth expansion with the coding gain. Encoding rate 1/2 provides the best improvement in bit

error rate but multiplies the transmission rate, so the bandwidth consumed by the signal also doubles. In

some extreme cases, an encoding rate of 7/8 provides the most appropriate performance improvement

but only extends the transmission bandwidth by 14%. A major advantage of Viterbi's decoding method

is that the performance is independent of the data rate, and there is no significant threshold effect [9].

3.5. The reed-solomon code

The Reed-Solomon code (R-S) is a linear grouping code based on symbols on the finite field GF(2b);

each symbol consists of bits with a code length N=2b-1, an information symbol length of K, and a coding

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

241

rate R=K/N. If we assume that the minimum code distance of the RS (N, K) code is d, then d=N-K+1,

and the error correction ability of this code is t=0.5(N-K).

The main reasons why RS codes are widely used and used as foreign codes are:

Firstly, it has good distance characteristics and is a maximum distance division code.

Secondly, there is an effective hard judgment decoding rule, which makes RS codes with longer

codes practical. We know you can only achieve considerable coding gain at high bit rates when you

have a long code length. Therefore, in actual use, it is desirable to use a more extended code.

Thirdly, since the RS code is a symbol code built on a valid domain, it is convenient to integrate and

improve the working speed. At present, the practical RS code machine has reached hundreds of

megabytes.

Fourthly, RS code has a strong ability to correct burst errors, and both the Viterbi decoder and

satellite fading channel output errors are multi-burst errors, so it is very suitable for the RS decoder.

Finally, the bit error rate performance curve of the RS code on the AWGN channel is at E/N. Higher

is steeper, so its excellent error correction performance can only be reflected in the case of a higher

signal-to-noise ratio, so it is mostly used as an external code [10].

3.6. Chapter summary

Channel coding is the key technology to improve system performance; satellite communication often

uses forward error correction (FEC) technology to achieve channel coding; this chapter first for

INTELSAT recommended for fixed satellite communication convolutional code and Viterbi decoding

analysis, respectively give the principle and some cases of application, and introduce the cascade use of

the two. Then, the application of RS coding is introduced and analysed.

4. Conclusion
Through the analysis of the influencing factors of the link budget of satellite communication, this paper

introduces the main attenuation and interference losses in the process of radio wave transmission and

summarises the main influencing factors to meet the communication capacity and quality requirements

of users while leaving appropriate margins. This paper does not carry out a specific quantitative analysis

but only proposes a comprehensive consideration of the above factors. Then, the important coding

methods are discussed and analysed, including convolutional code, Viterbi decoding, and The Reed-

Solomon code, which provides a theoretical basis and practical reference for the design and performance

optimisation of satellite communication systems. However, for each channel coding method, an exact

bit error rate formula cannot be given like the modulation method, nor can only the theoretical curve be

given, which varies with different coding construction methods. Judging the advantages and

disadvantages of a coding method can only rely on the closer to the Shannon limit, the better. Still, the

practical application also needs to consider the complexity of the equipment implementation, and the

two factors of the performance of the system and the complexity of the equipment should be

comprehensively evaluated. As technology continues to advance, satellite communication is becoming

more diverse and efficient. High-throughput satellite systems with flexible coverage and low cost per

bandwidth are gaining popularity and driving the development of higher frequency bands and diversified

orbits. The progress of multi-beam antennas and communication loads is also contributing to the growth

of satellite communication capabilities. With the continuous breakthrough of cutting-edge technology,

satellite communication will continue to evolve in a more intelligent direction in the future.

References

[1] Li Zhiguo; WEI Ying; Command Information System and Technology, 2014(01 VO 5): 73-76+82.

[2] LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing

University of Aeronautics and Astronautics, 2012.

[3] Influence of antenna characteristics on antenna noise temperature and system signal-to-noise

ratio[J].Journal of Space Electronics & Telemetry, 1961, SET-7(3): 71–79.

[4] Ning Haibin. Radio and Television Information, 2010(6): 87–91.

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

242

[5] MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for

high-orbit satellite communication system[J].Digital Communication World, 2012(7): 65–68.

[6] H. Attar, E. S. Abass, M. Al-Nairat and A. Alrosan, "Convolutionally coded Wideband Code

Division Multiple Access in 6G LEO Satellite Communication System," 2022 International

Engineering Conference on Electrical, Energy, and Artificial Intelligence (EICEEAI), Zarqa,

Jordan, 2022, pp. 1-5, doi: 10.1109/EICEEAI56378.2022.10050493.

[7] Yeon-Mo Yang, Soeun Kim and C. G. Lee, "Performance of an indoor optical wireless

communication system employing convolutional encoding," 2012 Photonics Global

Conference (PGC), Singapore, 2012, pp. 1-3, doi: 10.1109/PGC.2012.6457969.

[8] R. Samy and A. Mahran, "Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe

Weather Conditions," 2020 12th International Conference on Electrical Engineering

(ICEENG), Cairo, Egypt, 2020, pp. 203-207, doi: 10.1109/ICEENG45378.2020.9171745.

[9] T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding

with diversity combining for multi-beam mobile satellite communication systems," in IEEE

Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi

10.1109/49.345872.

[10] Y. Liu, Y. Guan, J. Zhang, G. Wang and Y. Zhang, "Reed-Solomon Codes for Satellite

Communications," 2009 IITA International Conference on Control, Automation and Systems

Engineering (case 2009), Zhangjiajie, China, 2009, pp. 246-249, doi: 10.1109/CASE.2009.30.

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

243

A review of link budget analysis of satellite communication

systems

Jinbao Li

School of Information, North China University of Technology, Beijing, China,100043

1204954031@qq.com

Abstract. At present, the link budget of satellite systems has become an essential part of the

engineering design of satellite communication systems. Through the link budget, the

performance of communication equipment and the loss of signal attenuation and interference

during transmission can be comprehensively analysed, and the equipment resource configuration

and device parameters can be continuously optimised to meet the user's communication capacity

and quality requirements while leaving appropriate margins. This study aims to explore the link

budget of the satellite system, study the parameters, channel characteristics and application of

the satellite link budget, and provide a theoretical basis and practical reference for the design and

performance optimisation of the satellite communication system. Firstly, the research

background and significance of satellite communication links are introduced, and the

characteristics and advantages of other communication systems are analysed and compared from

multiple dimensions. The main factors affecting the link budget, such as path loss, related

atmospheric attenuation, and carrier-to-noise ratio, were mainly discussed using the parameter

estimation method and comparative analysis. Then, from the perspective of channel

characteristics, the critical issues of satellite link budget, including signal-to-noise ratio, code

rate and other factors, are discussed. Based on the above research, this paper summarises the

performance evaluation of satellite communication systems and provides a reference for

practical applications.

Keywords: satellite systems, link budget, signal transmission, Modulation optimisation,

Frequency planning.

1. Introduction
Satellite communication involves transmitting or reflecting radio waves between multiple ground

stations, utilising artificial earth satellites as relay stations.

Compared with other communication methods, satellite communication has the following

characteristics:

The first one is that the communication distance is long, and the cost of building the station has

nothing to do with the communication distance. Secondly, Flexible networking is convenient for

multiple access connections and large communication capacity. Then another characteristic is that the

quality of communication lines is stable and reliable. Finally, the last notable feature is good

manoeuvrability [1].

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

©  2023  The Authors.  This  is  an  open  access  article  distributed  under  the  terms  of  the  Creative  Commons  Attribution  License
4.0

(https://creativecommons.org/licenses/by/4.0/).

238

A review of link budget analysis of satellite communication

systems

Jinbao Li

School of Information, North China University of Technology, Beijing, China,100043

1204954031@qq.com

Abstract. At present, the link budget of satellite systems has become an essential part of the

engineering design of satellite communication systems. Through the link budget, the

performance of communication equipment and the loss of signal attenuation and interference

during transmission can be comprehensively analysed, and the equipment resource configuration

and device parameters can be continuously optimised to meet the user's communication capacity

and quality requirements while leaving appropriate margins. This study aims to explore the link

budget of the satellite system, study the parameters, channel characteristics and application of

the satellite link budget, and provide a theoretical basis and practical reference for the design and

performance optimisation of the satellite communication system. Firstly, the research

background and significance of satellite communication links are introduced, and the

characteristics and advantages of other communication systems are analysed and compared from

multiple dimensions. The main factors affecting the link budget, such as path loss, related

atmospheric attenuation, and carrier-to-noise ratio, were mainly discussed using the parameter

estimation method and comparative analysis. Then, from the perspective of channel

characteristics, the critical issues of satellite link budget, including signal-to-noise ratio, code

rate and other factors, are discussed. Based on the above research, this paper summarises the

performance evaluation of satellite communication systems and provides a reference for

practical applications.

Keywords: satellite systems, link budget, signal transmission, Modulation optimisation,

Frequency planning.

1. Introduction
Satellite communication involves transmitting or reflecting radio waves between multiple ground

stations, utilising artificial earth satellites as relay stations.

Compared with other communication methods, satellite communication has the following

characteristics:

The first one is that the communication distance is long, and the cost of building the station has

nothing to do with the communication distance. Secondly, Flexible networking is convenient for

multiple access connections and large communication capacity. Then another characteristic is that the

quality of communication lines is stable and reliable. Finally, the last notable feature is good

manoeuvrability [1].

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

©  2023  The Authors.  This  is  an  open  access  article  distributed  under  the  terms  of  the  Creative  Commons  Attribution  License
4.0

(https://creativecommons.org/licenses/by/4.0/).

238

A review of link budget analysis of satellite communication

systems

Jinbao Li

School of Information, North China University of Technology, Beijing, China,100043

1204954031@qq.com

Abstract. At present, the link budget of satellite systems has become an essential part of the

engineering design of satellite communication systems. Through the link budget, the

performance of communication equipment and the loss of signal attenuation and interference

during transmission can be comprehensively analysed, and the equipment resource configuration

and device parameters can be continuously optimised to meet the user's communication capacity

and quality requirements while leaving appropriate margins. This study aims to explore the link

budget of the satellite system, study the parameters, channel characteristics and application of

the satellite link budget, and provide a theoretical basis and practical reference for the design and

performance optimisation of the satellite communication system. Firstly, the research

background and significance of satellite communication links are introduced, and the

characteristics and advantages of other communication systems are analysed and compared from

multiple dimensions. The main factors affecting the link budget, such as path loss, related

atmospheric attenuation, and carrier-to-noise ratio, were mainly discussed using the parameter

estimation method and comparative analysis. Then, from the perspective of channel

characteristics, the critical issues of satellite link budget, including signal-to-noise ratio, code

rate and other factors, are discussed. Based on the above research, this paper summarises the

performance evaluation of satellite communication systems and provides a reference for

practical applications.

Keywords: satellite systems, link budget, signal transmission, Modulation optimisation,

Frequency planning.

1. Introduction
Satellite communication involves transmitting or reflecting radio waves between multiple ground

stations, utilising artificial earth satellites as relay stations.

Compared with other communication methods, satellite communication has the following

characteristics:

The first one is that the communication distance is long, and the cost of building the station has

nothing to do with the communication distance. Secondly, Flexible networking is convenient for

multiple access connections and large communication capacity. Then another characteristic is that the

quality of communication lines is stable and reliable. Finally, the last notable feature is good

manoeuvrability [1].

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

©  2023  The Authors.  This  is  an  open  access  article  distributed  under  the  terms  of  the  Creative  Commons  Attribution  License
4.0

(https://creativecommons.org/licenses/by/4.0/).

238

A review of link budget analysis of satellite communication

systems

Jinbao Li

School of Information, North China University of Technology, Beijing, China,100043

1204954031@qq.com

Abstract. At present, the link budget of satellite systems has become an essential part of the

engineering design of satellite communication systems. Through the link budget, the

performance of communication equipment and the loss of signal attenuation and interference

during transmission can be comprehensively analysed, and the equipment resource configuration

and device parameters can be continuously optimised to meet the user's communication capacity

and quality requirements while leaving appropriate margins. This study aims to explore the link

budget of the satellite system, study the parameters, channel characteristics and application of

the satellite link budget, and provide a theoretical basis and practical reference for the design and

performance optimisation of the satellite communication system. Firstly, the research

background and significance of satellite communication links are introduced, and the

characteristics and advantages of other communication systems are analysed and compared from

multiple dimensions. The main factors affecting the link budget, such as path loss, related

atmospheric attenuation, and carrier-to-noise ratio, were mainly discussed using the parameter

estimation method and comparative analysis. Then, from the perspective of channel

characteristics, the critical issues of satellite link budget, including signal-to-noise ratio, code

rate and other factors, are discussed. Based on the above research, this paper summarises the

performance evaluation of satellite communication systems and provides a reference for

practical applications.

Keywords: satellite systems, link budget, signal transmission, Modulation optimisation,

Frequency planning.

1. Introduction
Satellite communication involves transmitting or reflecting radio waves between multiple ground

stations, utilising artificial earth satellites as relay stations.

Compared with other communication methods, satellite communication has the following

characteristics:

The first one is that the communication distance is long, and the cost of building the station has

nothing to do with the communication distance. Secondly, Flexible networking is convenient for

multiple access connections and large communication capacity. Then another characteristic is that the

quality of communication lines is stable and reliable. Finally, the last notable feature is good

manoeuvrability [1].

A review of link budget analysis of satellite communication

systems

Jinbao Li

School of Information, North China University of Technology, Beijing, China,100043

1204954031@qq.com

Abstract. At present, the link budget of satellite systems has become an essential part of the

engineering design of satellite communication systems. Through the link budget, the

performance of communication equipment and the loss of signal attenuation and interference

during transmission can be comprehensively analysed, and the equipment resource configuration

and device parameters can be continuously optimised to meet the user's communication capacity

and quality requirements while leaving appropriate margins. This study aims to explore the link

budget of the satellite system, study the parameters, channel characteristics and application of

the satellite link budget, and provide a theoretical basis and practical reference for the design and

performance optimisation of the satellite communication system. Firstly, the research

background and significance of satellite communication links are introduced, and the

characteristics and advantages of other communication systems are analysed and compared from

multiple dimensions. The main factors affecting the link budget, such as path loss, related

atmospheric attenuation, and carrier-to-noise ratio, were mainly discussed using the parameter

estimation method and comparative analysis. Then, from the perspective of channel

characteristics, the critical issues of satellite link budget, including signal-to-noise ratio, code

rate and other factors, are discussed. Based on the above research, this paper summarises the

performance evaluation of satellite communication systems and provides a reference for

practical applications.

Keywords: satellite systems, link budget, signal transmission, Modulation optimisation,

Frequency planning.

1. Introduction
Satellite communication involves transmitting or reflecting radio waves between multiple ground

stations, utilising artificial earth satellites as relay stations.

Compared with other communication methods, satellite communication has the following

characteristics:

The first one is that the communication distance is long, and the cost of building the station has

nothing to do with the communication distance. Secondly, Flexible networking is convenient for

multiple access connections and large communication capacity. Then another characteristic is that the

quality of communication lines is stable and reliable. Finally, the last notable feature is good

manoeuvrability [1].

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

©  2023  The Authors.  This  is  an  open  access  article  distributed  under  the  terms  of  the  Creative  Commons  Attribution  License
4.0

(https://creativecommons.org/licenses/by/4.0/).

238

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

©  2023  The Authors.  This  is  an  open  access  article  distributed  under  the  terms  of  the  Creative  Commons  Attribution  License
4.0

(https://creativecommons.org/licenses/by/4.0/).

238

Therefore, satellite communication has developed rapidly in recent years and has become one of the

most potent modern means of communication, playing an essential role in satellite television,

broadcasting, communication and multimedia systems. When carrying out satellite communication,

proper planning and design of satellite transmission links is an essential basis for satellite users to ensure

the system’s stability.

Before planning the satellite link system, it is necessary to calculate the link and reasonably equip

the ground station equipment according to the calculation results so that the equipment parameters can

not only meet the communication needs but also save costs.

The link budget can be summarised as a basis for weighing gains and losses

Detailed ratios of transmitter and receiver, noise sources and signal gain and attenuation, and the

impact of each device on the overall link process.

2. Relevant parameters and influencing factors 
2.1. Basic path loss

2.1.1. Free space path loss. The basic path loss mainly covers two parts: free space propagation loss

between satellite-ground links and shadow fading [2].

Radio waves usually propagate in free space in the form of electromagnetic waves. The energy of

electromagnetic waves during the propagation process will spread with the increase of propagation

distance, and the propagation loss generated is called free space path loss. The propagation distance of

radio waves is  (km), the carrier frequency is  (GHz), and the free space path loss is  (dB) can

be expressed as

(,) = 32.45 +20 () + 20 () (1)

For satellite-ground communication systems, the distance from the satellite  can be determined by

the satellite altitude  (km) and the elevation angle  (°) can be expressed as

=

sin+ℎ

+ 2ℎ.  (2)

Among them, the radius of the earth  is 6371km.

2.1.2. Shadow fading. Shadow fading refers to the signal fading caused by enormous obstacles

absorbing and diverging signal energy during satellite wireless signal transmission. The shadow fading

model follows a log-normal distribution, which, when measured in dB, is a normal distribution with a

mean of zero and a standard deviation of :

~(0, 

) (3)

Among them, N represents a normal distribution.

2.2. Atmospheric attenuation

Atmospheric attenuation refers to the signal attenuation phenomenon caused by the scattering and

absorption of atmospheric molecules when radio waves propagate in the air. Atmospheric attenuation is

affected by factors such as frequency, distance, weather conditions, etc. For example, as the frequency

increases, atmospheric attenuation increases. In severe weather conditions such as thunderstorms and

haze, atmospheric attenuation is more serious [3].

2.3. Carrier signal-to-noise ratio

The signal-to-noise ratio is the ratio of useful signal power to noise signal power (in the same frequency

band), and the size of SNR is the decisive factor for whether we can accurately extract useful information

from the received wireless signal. A commonly used representation that represents the ratio of signal

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

239

Therefore, satellite communication has developed rapidly in recent years and has become one of the

most potent modern means of communication, playing an essential role in satellite television,

broadcasting, communication and multimedia systems. When carrying out satellite communication,

proper planning and design of satellite transmission links is an essential basis for satellite users to ensure

the system’s stability.

Before planning the satellite link system, it is necessary to calculate the link and reasonably equip

the ground station equipment according to the calculation results so that the equipment parameters can

not only meet the communication needs but also save costs.

The link budget can be summarised as a basis for weighing gains and losses

Detailed ratios of transmitter and receiver, noise sources and signal gain and attenuation, and the

impact of each device on the overall link process.

2. Relevant parameters and influencing factors 
2.1. Basic path loss

2.1.1. Free space path loss. The basic path loss mainly covers two parts: free space propagation loss

between satellite-ground links and shadow fading [2].

Radio waves usually propagate in free space in the form of electromagnetic waves. The energy of

electromagnetic waves during the propagation process will spread with the increase of propagation

distance, and the propagation loss generated is called free space path loss. The propagation distance of

radio waves is  (km), the carrier frequency is  (GHz), and the free space path loss is  (dB) can

be expressed as

(,) = 32.45 +20 () + 20 () (1)

For satellite-ground communication systems, the distance from the satellite  can be determined by

the satellite altitude  (km) and the elevation angle  (°) can be expressed as

=

sin+ℎ

+ 2ℎ.  (2)

Among them, the radius of the earth  is 6371km.

2.1.2. Shadow fading. Shadow fading refers to the signal fading caused by enormous obstacles

absorbing and diverging signal energy during satellite wireless signal transmission. The shadow fading

model follows a log-normal distribution, which, when measured in dB, is a normal distribution with a

mean of zero and a standard deviation of :

~(0, 

) (3)

Among them, N represents a normal distribution.

2.2. Atmospheric attenuation

Atmospheric attenuation refers to the signal attenuation phenomenon caused by the scattering and

absorption of atmospheric molecules when radio waves propagate in the air. Atmospheric attenuation is

affected by factors such as frequency, distance, weather conditions, etc. For example, as the frequency

increases, atmospheric attenuation increases. In severe weather conditions such as thunderstorms and

haze, atmospheric attenuation is more serious [3].

2.3. Carrier signal-to-noise ratio

The signal-to-noise ratio is the ratio of useful signal power to noise signal power (in the same frequency

band), and the size of SNR is the decisive factor for whether we can accurately extract useful information

from the received wireless signal. A commonly used representation that represents the ratio of signal

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

239

Therefore, satellite communication has developed rapidly in recent years and has become one of the

most potent modern means of communication, playing an essential role in satellite television,

broadcasting, communication and multimedia systems. When carrying out satellite communication,

proper planning and design of satellite transmission links is an essential basis for satellite users to ensure

the system’s stability.

Before planning the satellite link system, it is necessary to calculate the link and reasonably equip

the ground station equipment according to the calculation results so that the equipment parameters can

not only meet the communication needs but also save costs.

The link budget can be summarised as a basis for weighing gains and losses

Detailed ratios of transmitter and receiver, noise sources and signal gain and attenuation, and the

impact of each device on the overall link process.

2. Relevant parameters and influencing factors 
2.1. Basic path loss

2.1.1. Free space path loss. The basic path loss mainly covers two parts: free space propagation loss

between satellite-ground links and shadow fading [2].

Radio waves usually propagate in free space in the form of electromagnetic waves. The energy of

electromagnetic waves during the propagation process will spread with the increase of propagation

distance, and the propagation loss generated is called free space path loss. The propagation distance of

radio waves is  (km), the carrier frequency is  (GHz), and the free space path loss is  (dB) can

be expressed as

(,) = 32.45 +20 () + 20 () (1)

For satellite-ground communication systems, the distance from the satellite  can be determined by

the satellite altitude  (km) and the elevation angle  (°) can be expressed as

=

sin+ℎ

+ 2ℎ.  (2)

Among them, the radius of the earth  is 6371km.

2.1.2. Shadow fading. Shadow fading refers to the signal fading caused by enormous obstacles

absorbing and diverging signal energy during satellite wireless signal transmission. The shadow fading

model follows a log-normal distribution, which, when measured in dB, is a normal distribution with a

mean of zero and a standard deviation of :

~(0, 

) (3)

Among them, N represents a normal distribution.

2.2. Atmospheric attenuation

Atmospheric attenuation refers to the signal attenuation phenomenon caused by the scattering and

absorption of atmospheric molecules when radio waves propagate in the air. Atmospheric attenuation is

affected by factors such as frequency, distance, weather conditions, etc. For example, as the frequency

increases, atmospheric attenuation increases. In severe weather conditions such as thunderstorms and

haze, atmospheric attenuation is more serious [3].

2.3. Carrier signal-to-noise ratio

The signal-to-noise ratio is the ratio of useful signal power to noise signal power (in the same frequency

band), and the size of SNR is the decisive factor for whether we can accurately extract useful information

from the received wireless signal. A commonly used representation that represents the ratio of signal

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

239

Therefore, satellite communication has developed rapidly in recent years and has become one of the

most potent modern means of communication, playing an essential role in satellite television,

broadcasting, communication and multimedia systems. When carrying out satellite communication,

proper planning and design of satellite transmission links is an essential basis for satellite users to ensure

the system’s stability.

Before planning the satellite link system, it is necessary to calculate the link and reasonably equip

the ground station equipment according to the calculation results so that the equipment parameters can

not only meet the communication needs but also save costs.

The link budget can be summarised as a basis for weighing gains and losses

Detailed ratios of transmitter and receiver, noise sources and signal gain and attenuation, and the

impact of each device on the overall link process.

2. Relevant parameters and influencing factors 
2.1. Basic path loss

2.1.1. Free space path loss. The basic path loss mainly covers two parts: free space propagation loss

between satellite-ground links and shadow fading [2].

Radio waves usually propagate in free space in the form of electromagnetic waves. The energy of

electromagnetic waves during the propagation process will spread with the increase of propagation

distance, and the propagation loss generated is called free space path loss. The propagation distance of

radio waves is  (km), the carrier frequency is  (GHz), and the free space path loss is  (dB) can

be expressed as

(,) = 32.45 +20 () + 20 () (1)

For satellite-ground communication systems, the distance from the satellite  can be determined by

the satellite altitude  (km) and the elevation angle  (°) can be expressed as

=

sin+ℎ

+ 2ℎ.  (2)

Among them, the radius of the earth  is 6371km.

2.1.2. Shadow fading. Shadow fading refers to the signal fading caused by enormous obstacles

absorbing and diverging signal energy during satellite wireless signal transmission. The shadow fading

model follows a log-normal distribution, which, when measured in dB, is a normal distribution with a

mean of zero and a standard deviation of :

~(0, 

) (3)

Among them, N represents a normal distribution.

2.2. Atmospheric attenuation

Atmospheric attenuation refers to the signal attenuation phenomenon caused by the scattering and

absorption of atmospheric molecules when radio waves propagate in the air. Atmospheric attenuation is

affected by factors such as frequency, distance, weather conditions, etc. For example, as the frequency

increases, atmospheric attenuation increases. In severe weather conditions such as thunderstorms and

haze, atmospheric attenuation is more serious [3].

2.3. Carrier signal-to-noise ratio

The signal-to-noise ratio is the ratio of useful signal power to noise signal power (in the same frequency

band), and the size of SNR is the decisive factor for whether we can accurately extract useful information

from the received wireless signal. A commonly used representation that represents the ratio of signal

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

239

Therefore, satellite communication has developed rapidly in recent years and has become one of the

most potent modern means of communication, playing an essential role in satellite television,

broadcasting, communication and multimedia systems. When carrying out satellite communication,

proper planning and design of satellite transmission links is an essential basis for satellite users to ensure

the system’s stability.

Before planning the satellite link system, it is necessary to calculate the link and reasonably equip

the ground station equipment according to the calculation results so that the equipment parameters can

not only meet the communication needs but also save costs.

The link budget can be summarised as a basis for weighing gains and losses

Detailed ratios of transmitter and receiver, noise sources and signal gain and attenuation, and the

impact of each device on the overall link process.

2. Relevant parameters and influencing factors 
2.1. Basic path loss

2.1.1. Free space path loss. The basic path loss mainly covers two parts: free space propagation loss

between satellite-ground links and shadow fading [2].

Radio waves usually propagate in free space in the form of electromagnetic waves. The energy of

electromagnetic waves during the propagation process will spread with the increase of propagation

distance, and the propagation loss generated is called free space path loss. The propagation distance of

radio waves is  (km), the carrier frequency is  (GHz), and the free space path loss is  (dB) can

be expressed as

(,) = 32.45 +20 () + 20 () (1)

For satellite-ground communication systems, the distance from the satellite  can be determined by

the satellite altitude  (km) and the elevation angle  (°) can be expressed as

=

sin+ℎ

+ 2ℎ.  (2)

Among them, the radius of the earth  is 6371km.

2.1.2. Shadow fading. Shadow fading refers to the signal fading caused by enormous obstacles

absorbing and diverging signal energy during satellite wireless signal transmission. The shadow fading

model follows a log-normal distribution, which, when measured in dB, is a normal distribution with a

mean of zero and a standard deviation of :

~(0, 

) (3)

Among them, N represents a normal distribution.

2.2. Atmospheric attenuation

Atmospheric attenuation refers to the signal attenuation phenomenon caused by the scattering and

absorption of atmospheric molecules when radio waves propagate in the air. Atmospheric attenuation is

affected by factors such as frequency, distance, weather conditions, etc. For example, as the frequency

increases, atmospheric attenuation increases. In severe weather conditions such as thunderstorms and

haze, atmospheric attenuation is more serious [3].

2.3. Carrier signal-to-noise ratio

The signal-to-noise ratio is the ratio of useful signal power to noise signal power (in the same frequency

band), and the size of SNR is the decisive factor for whether we can accurately extract useful information

from the received wireless signal. A commonly used representation that represents the ratio of signal

Therefore, satellite communication has developed rapidly in recent years and has become one of the

most potent modern means of communication, playing an essential role in satellite television,

broadcasting, communication and multimedia systems. When carrying out satellite communication,

proper planning and design of satellite transmission links is an essential basis for satellite users to ensure

the system’s stability.

Before planning the satellite link system, it is necessary to calculate the link and reasonably equip

the ground station equipment according to the calculation results so that the equipment parameters can

not only meet the communication needs but also save costs.

The link budget can be summarised as a basis for weighing gains and losses

Detailed ratios of transmitter and receiver, noise sources and signal gain and attenuation, and the

impact of each device on the overall link process.

2. Relevant parameters and influencing factors 
2.1. Basic path loss

2.1.1. Free space path loss. The basic path loss mainly covers two parts: free space propagation loss

between satellite-ground links and shadow fading [2].

Radio waves usually propagate in free space in the form of electromagnetic waves. The energy of

electromagnetic waves during the propagation process will spread with the increase of propagation

distance, and the propagation loss generated is called free space path loss. The propagation distance of

radio waves is  (km), the carrier frequency is  (GHz), and the free space path loss is  (dB) can

be expressed as

(,) = 32.45 +20 () + 20 () (1)

For satellite-ground communication systems, the distance from the satellite  can be determined by

the satellite altitude  (km) and the elevation angle  (°) can be expressed as

=

sin+ℎ

+ 2ℎ.  (2)

Among them, the radius of the earth  is 6371km.

2.1.2. Shadow fading. Shadow fading refers to the signal fading caused by enormous obstacles

absorbing and diverging signal energy during satellite wireless signal transmission. The shadow fading

model follows a log-normal distribution, which, when measured in dB, is a normal distribution with a

mean of zero and a standard deviation of :

~(0, 

) (3)

Among them, N represents a normal distribution.

2.2. Atmospheric attenuation

Atmospheric attenuation refers to the signal attenuation phenomenon caused by the scattering and

absorption of atmospheric molecules when radio waves propagate in the air. Atmospheric attenuation is

affected by factors such as frequency, distance, weather conditions, etc. For example, as the frequency

increases, atmospheric attenuation increases. In severe weather conditions such as thunderstorms and

haze, atmospheric attenuation is more serious [3].

2.3. Carrier signal-to-noise ratio

The signal-to-noise ratio is the ratio of useful signal power to noise signal power (in the same frequency

band), and the size of SNR is the decisive factor for whether we can accurately extract useful information

from the received wireless signal. A commonly used representation that represents the ratio of signal

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

239

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

239

energy to noise power spectral density in each bit of time. Different signal modulation methods have

different signal-to-noise ratios. That is, the bit error rate performance that can be achieved is different,

so there are different ones.

For QPSK, the most commonly used modulation method in satellite communications, If the required

bit error rate is not higher than10, The required signal [/] is 9.598dB. This value is usually 10dB

in the satellite communication link budget.

2.4. Simplified handling of interference estimation

In link budget calculation, in addition to the C/T or C/N of the uplink and downlink, factors such as

cross-polarization interference, adjacent satellite interference, and intermodulation interference should

also be considered. When considering cross-polarization interference, the ratio of the power spectral

density of the interfered signal to that of the interference signal, as well as the comprehensive effects of

the polarisation isolation of the ground antenna and the satellite transceiver antenna, should be

considered. Assuming that two polarisation transceivers have the same operating status, and both

polarisation carriers only occupy the average power of the transceiver, the carrier-to-interference ratio

of cross-polarization interference can be simplified as the comprehensive impact of the antenna

polarisation isolation. In general, in adjacent satellite interference, downlink interference plays a

decisive role. The C/I of adjacent satellite interference is determined by the ratio of the downlink EIRP

spectral density of the two carriers at the receiving site and the difference in off-axis gain of the receiving

antenna (the difference between the maximum receiving gain of the ground antenna pointing to the

satellite and the off-axis receiving gain pointing to the adjacent satellite). The calculation of the above

three interference factors is difficult to obtain accurate results due to insufficient data. As the impact of

these factors on the link budget result is limited, a simplified estimation method is usually adopted,

which only calculates the comprehensive C/N of the uplink and downlink and then subtracts 0.5 to 2dB

of interference factors or does not deduct at all. The link budget estimation result obtained in this way

generally has an error within 1dB compared to the different results calculated by various satellite

companies [4].

3. Coding analysis 
3.1. Overall overview

In digital satellite communication systems, in order to improve the transmission quality of information

and improve the performance of the system, bit error rate and channel coding is usually used. Due to the

influence of noise and interference in the actual channel, bit errors will inevitably occur during

transmission. In memoryless channels, noise affects each transmission element independently and

randomly, so errors occur independently and randomly in the received sequence. The use of forward

error correction coding (FEC) can effectively correct such errors.

Commonly used FECs are packet codes and convolutional codes and their cascading use. At present,

the most widely used binary block code in satellite communication is BCH code, and the multi-base

block code is RS code. For convolutional codes with too long a constraint length, in the case that the bit

error rate is low, the convolutional code and Viterbi decoding algorithm are not only simple in

equipment but also suitable for high information rates. They can be closely combined with demodulation

algorithms through soft decision decoding to significantly reduce the demodulation detection threshold

[5].

3.2. Convolutional encoding

Convolutional codes are dust-producing sequences of sent information through a linear, finite-state shift

register. The convolutional code gives three integers n, k, and K description, where k/n represents the

encoding efficiency of the packet code (the information contained in each encoded bit); K is called the

constraint length and represents the number of stages of the k-tuple in the encoding shift register. The

encoder of the convolutional code has memory. That is, the n-tuple produced by the convolution

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

240

energy to noise power spectral density in each bit of time. Different signal modulation methods have

different signal-to-noise ratios. That is, the bit error rate performance that can be achieved is different,

so there are different ones.

For QPSK, the most commonly used modulation method in satellite communications, If the required

bit error rate is not higher than10, The required signal [/] is 9.598dB. This value is usually 10dB

in the satellite communication link budget.

2.4. Simplified handling of interference estimation

In link budget calculation, in addition to the C/T or C/N of the uplink and downlink, factors such as

cross-polarization interference, adjacent satellite interference, and intermodulation interference should

also be considered. When considering cross-polarization interference, the ratio of the power spectral

density of the interfered signal to that of the interference signal, as well as the comprehensive effects of

the polarisation isolation of the ground antenna and the satellite transceiver antenna, should be

considered. Assuming that two polarisation transceivers have the same operating status, and both

polarisation carriers only occupy the average power of the transceiver, the carrier-to-interference ratio

of cross-polarization interference can be simplified as the comprehensive impact of the antenna

polarisation isolation. In general, in adjacent satellite interference, downlink interference plays a

decisive role. The C/I of adjacent satellite interference is determined by the ratio of the downlink EIRP

spectral density of the two carriers at the receiving site and the difference in off-axis gain of the receiving

antenna (the difference between the maximum receiving gain of the ground antenna pointing to the

satellite and the off-axis receiving gain pointing to the adjacent satellite). The calculation of the above

three interference factors is difficult to obtain accurate results due to insufficient data. As the impact of

these factors on the link budget result is limited, a simplified estimation method is usually adopted,

which only calculates the comprehensive C/N of the uplink and downlink and then subtracts 0.5 to 2dB

of interference factors or does not deduct at all. The link budget estimation result obtained in this way

generally has an error within 1dB compared to the different results calculated by various satellite

companies [4].

3. Coding analysis 
3.1. Overall overview

In digital satellite communication systems, in order to improve the transmission quality of information

and improve the performance of the system, bit error rate and channel coding is usually used. Due to the

influence of noise and interference in the actual channel, bit errors will inevitably occur during

transmission. In memoryless channels, noise affects each transmission element independently and

randomly, so errors occur independently and randomly in the received sequence. The use of forward

error correction coding (FEC) can effectively correct such errors.

Commonly used FECs are packet codes and convolutional codes and their cascading use. At present,

the most widely used binary block code in satellite communication is BCH code, and the multi-base

block code is RS code. For convolutional codes with too long a constraint length, in the case that the bit

error rate is low, the convolutional code and Viterbi decoding algorithm are not only simple in

equipment but also suitable for high information rates. They can be closely combined with demodulation

algorithms through soft decision decoding to significantly reduce the demodulation detection threshold

[5].

3.2. Convolutional encoding

Convolutional codes are dust-producing sequences of sent information through a linear, finite-state shift

register. The convolutional code gives three integers n, k, and K description, where k/n represents the

encoding efficiency of the packet code (the information contained in each encoded bit); K is called the

constraint length and represents the number of stages of the k-tuple in the encoding shift register. The

encoder of the convolutional code has memory. That is, the n-tuple produced by the convolution

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

240

energy to noise power spectral density in each bit of time. Different signal modulation methods have

different signal-to-noise ratios. That is, the bit error rate performance that can be achieved is different,

so there are different ones.

For QPSK, the most commonly used modulation method in satellite communications, If the required

bit error rate is not higher than10, The required signal [/] is 9.598dB. This value is usually 10dB

in the satellite communication link budget.

2.4. Simplified handling of interference estimation

In link budget calculation, in addition to the C/T or C/N of the uplink and downlink, factors such as

cross-polarization interference, adjacent satellite interference, and intermodulation interference should

also be considered. When considering cross-polarization interference, the ratio of the power spectral

density of the interfered signal to that of the interference signal, as well as the comprehensive effects of

the polarisation isolation of the ground antenna and the satellite transceiver antenna, should be

considered. Assuming that two polarisation transceivers have the same operating status, and both

polarisation carriers only occupy the average power of the transceiver, the carrier-to-interference ratio

of cross-polarization interference can be simplified as the comprehensive impact of the antenna

polarisation isolation. In general, in adjacent satellite interference, downlink interference plays a

decisive role. The C/I of adjacent satellite interference is determined by the ratio of the downlink EIRP

spectral density of the two carriers at the receiving site and the difference in off-axis gain of the receiving

antenna (the difference between the maximum receiving gain of the ground antenna pointing to the

satellite and the off-axis receiving gain pointing to the adjacent satellite). The calculation of the above

three interference factors is difficult to obtain accurate results due to insufficient data. As the impact of

these factors on the link budget result is limited, a simplified estimation method is usually adopted,

which only calculates the comprehensive C/N of the uplink and downlink and then subtracts 0.5 to 2dB

of interference factors or does not deduct at all. The link budget estimation result obtained in this way

generally has an error within 1dB compared to the different results calculated by various satellite

companies [4].

3. Coding analysis 
3.1. Overall overview

In digital satellite communication systems, in order to improve the transmission quality of information

and improve the performance of the system, bit error rate and channel coding is usually used. Due to the

influence of noise and interference in the actual channel, bit errors will inevitably occur during

transmission. In memoryless channels, noise affects each transmission element independently and

randomly, so errors occur independently and randomly in the received sequence. The use of forward

error correction coding (FEC) can effectively correct such errors.

Commonly used FECs are packet codes and convolutional codes and their cascading use. At present,

the most widely used binary block code in satellite communication is BCH code, and the multi-base

block code is RS code. For convolutional codes with too long a constraint length, in the case that the bit

error rate is low, the convolutional code and Viterbi decoding algorithm are not only simple in

equipment but also suitable for high information rates. They can be closely combined with demodulation

algorithms through soft decision decoding to significantly reduce the demodulation detection threshold

[5].

3.2. Convolutional encoding

Convolutional codes are dust-producing sequences of sent information through a linear, finite-state shift

register. The convolutional code gives three integers n, k, and K description, where k/n represents the

encoding efficiency of the packet code (the information contained in each encoded bit); K is called the

constraint length and represents the number of stages of the k-tuple in the encoding shift register. The

encoder of the convolutional code has memory. That is, the n-tuple produced by the convolution

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

240

energy to noise power spectral density in each bit of time. Different signal modulation methods have

different signal-to-noise ratios. That is, the bit error rate performance that can be achieved is different,

so there are different ones.

For QPSK, the most commonly used modulation method in satellite communications, If the required

bit error rate is not higher than10, The required signal [/] is 9.598dB. This value is usually 10dB

in the satellite communication link budget.

2.4. Simplified handling of interference estimation

In link budget calculation, in addition to the C/T or C/N of the uplink and downlink, factors such as

cross-polarization interference, adjacent satellite interference, and intermodulation interference should

also be considered. When considering cross-polarization interference, the ratio of the power spectral

density of the interfered signal to that of the interference signal, as well as the comprehensive effects of

the polarisation isolation of the ground antenna and the satellite transceiver antenna, should be

considered. Assuming that two polarisation transceivers have the same operating status, and both

polarisation carriers only occupy the average power of the transceiver, the carrier-to-interference ratio

of cross-polarization interference can be simplified as the comprehensive impact of the antenna

polarisation isolation. In general, in adjacent satellite interference, downlink interference plays a

decisive role. The C/I of adjacent satellite interference is determined by the ratio of the downlink EIRP

spectral density of the two carriers at the receiving site and the difference in off-axis gain of the receiving

antenna (the difference between the maximum receiving gain of the ground antenna pointing to the

satellite and the off-axis receiving gain pointing to the adjacent satellite). The calculation of the above

three interference factors is difficult to obtain accurate results due to insufficient data. As the impact of

these factors on the link budget result is limited, a simplified estimation method is usually adopted,

which only calculates the comprehensive C/N of the uplink and downlink and then subtracts 0.5 to 2dB

of interference factors or does not deduct at all. The link budget estimation result obtained in this way

generally has an error within 1dB compared to the different results calculated by various satellite

companies [4].

3. Coding analysis 
3.1. Overall overview

In digital satellite communication systems, in order to improve the transmission quality of information

and improve the performance of the system, bit error rate and channel coding is usually used. Due to the

influence of noise and interference in the actual channel, bit errors will inevitably occur during

transmission. In memoryless channels, noise affects each transmission element independently and

randomly, so errors occur independently and randomly in the received sequence. The use of forward

error correction coding (FEC) can effectively correct such errors.

Commonly used FECs are packet codes and convolutional codes and their cascading use. At present,

the most widely used binary block code in satellite communication is BCH code, and the multi-base

block code is RS code. For convolutional codes with too long a constraint length, in the case that the bit

error rate is low, the convolutional code and Viterbi decoding algorithm are not only simple in

equipment but also suitable for high information rates. They can be closely combined with demodulation

algorithms through soft decision decoding to significantly reduce the demodulation detection threshold

[5].

3.2. Convolutional encoding

Convolutional codes are dust-producing sequences of sent information through a linear, finite-state shift

register. The convolutional code gives three integers n, k, and K description, where k/n represents the

encoding efficiency of the packet code (the information contained in each encoded bit); K is called the

constraint length and represents the number of stages of the k-tuple in the encoding shift register. The

encoder of the convolutional code has memory. That is, the n-tuple produced by the convolution

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

240

energy to noise power spectral density in each bit of time. Different signal modulation methods have

different signal-to-noise ratios. That is, the bit error rate performance that can be achieved is different,

so there are different ones.

For QPSK, the most commonly used modulation method in satellite communications, If the required

bit error rate is not higher than10, The required signal [/] is 9.598dB. This value is usually 10dB

in the satellite communication link budget.

2.4. Simplified handling of interference estimation

In link budget calculation, in addition to the C/T or C/N of the uplink and downlink, factors such as

cross-polarization interference, adjacent satellite interference, and intermodulation interference should

also be considered. When considering cross-polarization interference, the ratio of the power spectral

density of the interfered signal to that of the interference signal, as well as the comprehensive effects of

the polarisation isolation of the ground antenna and the satellite transceiver antenna, should be

considered. Assuming that two polarisation transceivers have the same operating status, and both

polarisation carriers only occupy the average power of the transceiver, the carrier-to-interference ratio

of cross-polarization interference can be simplified as the comprehensive impact of the antenna

polarisation isolation. In general, in adjacent satellite interference, downlink interference plays a

decisive role. The C/I of adjacent satellite interference is determined by the ratio of the downlink EIRP

spectral density of the two carriers at the receiving site and the difference in off-axis gain of the receiving

antenna (the difference between the maximum receiving gain of the ground antenna pointing to the

satellite and the off-axis receiving gain pointing to the adjacent satellite). The calculation of the above

three interference factors is difficult to obtain accurate results due to insufficient data. As the impact of

these factors on the link budget result is limited, a simplified estimation method is usually adopted,

which only calculates the comprehensive C/N of the uplink and downlink and then subtracts 0.5 to 2dB

of interference factors or does not deduct at all. The link budget estimation result obtained in this way

generally has an error within 1dB compared to the different results calculated by various satellite

companies [4].

3. Coding analysis 
3.1. Overall overview

In digital satellite communication systems, in order to improve the transmission quality of information

and improve the performance of the system, bit error rate and channel coding is usually used. Due to the

influence of noise and interference in the actual channel, bit errors will inevitably occur during

transmission. In memoryless channels, noise affects each transmission element independently and

randomly, so errors occur independently and randomly in the received sequence. The use of forward

error correction coding (FEC) can effectively correct such errors.

Commonly used FECs are packet codes and convolutional codes and their cascading use. At present,

the most widely used binary block code in satellite communication is BCH code, and the multi-base

block code is RS code. For convolutional codes with too long a constraint length, in the case that the bit

error rate is low, the convolutional code and Viterbi decoding algorithm are not only simple in

equipment but also suitable for high information rates. They can be closely combined with demodulation

algorithms through soft decision decoding to significantly reduce the demodulation detection threshold

[5].

3.2. Convolutional encoding

Convolutional codes are dust-producing sequences of sent information through a linear, finite-state shift

register. The convolutional code gives three integers n, k, and K description, where k/n represents the

encoding efficiency of the packet code (the information contained in each encoded bit); K is called the

constraint length and represents the number of stages of the k-tuple in the encoding shift register. The

encoder of the convolutional code has memory. That is, the n-tuple produced by the convolution

energy to noise power spectral density in each bit of time. Different signal modulation methods have

different signal-to-noise ratios. That is, the bit error rate performance that can be achieved is different,

so there are different ones.

For QPSK, the most commonly used modulation method in satellite communications, If the required

bit error rate is not higher than10, The required signal [/] is 9.598dB. This value is usually 10dB

in the satellite communication link budget.

2.4. Simplified handling of interference estimation

In link budget calculation, in addition to the C/T or C/N of the uplink and downlink, factors such as

cross-polarization interference, adjacent satellite interference, and intermodulation interference should

also be considered. When considering cross-polarization interference, the ratio of the power spectral

density of the interfered signal to that of the interference signal, as well as the comprehensive effects of

the polarisation isolation of the ground antenna and the satellite transceiver antenna, should be

considered. Assuming that two polarisation transceivers have the same operating status, and both

polarisation carriers only occupy the average power of the transceiver, the carrier-to-interference ratio

of cross-polarization interference can be simplified as the comprehensive impact of the antenna

polarisation isolation. In general, in adjacent satellite interference, downlink interference plays a

decisive role. The C/I of adjacent satellite interference is determined by the ratio of the downlink EIRP

spectral density of the two carriers at the receiving site and the difference in off-axis gain of the receiving

antenna (the difference between the maximum receiving gain of the ground antenna pointing to the

satellite and the off-axis receiving gain pointing to the adjacent satellite). The calculation of the above

three interference factors is difficult to obtain accurate results due to insufficient data. As the impact of

these factors on the link budget result is limited, a simplified estimation method is usually adopted,

which only calculates the comprehensive C/N of the uplink and downlink and then subtracts 0.5 to 2dB

of interference factors or does not deduct at all. The link budget estimation result obtained in this way

generally has an error within 1dB compared to the different results calculated by various satellite

companies [4].

3. Coding analysis 
3.1. Overall overview

In digital satellite communication systems, in order to improve the transmission quality of information

and improve the performance of the system, bit error rate and channel coding is usually used. Due to the

influence of noise and interference in the actual channel, bit errors will inevitably occur during

transmission. In memoryless channels, noise affects each transmission element independently and

randomly, so errors occur independently and randomly in the received sequence. The use of forward

error correction coding (FEC) can effectively correct such errors.

Commonly used FECs are packet codes and convolutional codes and their cascading use. At present,

the most widely used binary block code in satellite communication is BCH code, and the multi-base

block code is RS code. For convolutional codes with too long a constraint length, in the case that the bit

error rate is low, the convolutional code and Viterbi decoding algorithm are not only simple in

equipment but also suitable for high information rates. They can be closely combined with demodulation

algorithms through soft decision decoding to significantly reduce the demodulation detection threshold

[5].

3.2. Convolutional encoding

Convolutional codes are dust-producing sequences of sent information through a linear, finite-state shift

register. The convolutional code gives three integers n, k, and K description, where k/n represents the

encoding efficiency of the packet code (the information contained in each encoded bit); K is called the

constraint length and represents the number of stages of the k-tuple in the encoding shift register. The

encoder of the convolutional code has memory. That is, the n-tuple produced by the convolution

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

240

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

240

encoding process is not only a function of the input k tuple but also a function of the previous K-1 input

k tuple. In practice, n and k often take smaller values, and the ability and complexity of coding are

controlled by changes in k [6].

In satellite communication systems, short-constraint length convolutional codes with a code rate of

1/2 or 3/4 are mostly used as the internal codes of FEC or cascade codes, and the reasons for this analysis

are rough as follows:

Firstly, in the case of medium signal-to-noise ratio, the short-constraint-length convolutional code

using soft decision Viterbi decoding has a higher coding gain than the packet code of the same code rate,

the implementation is simple, and the decoding delay is not significant.

Secondly, convolutional codes with a code rate of less than 1/2 decrease rapidly with the further

decrease of the code rate, while the coding gain does not increase significantly. Therefore, convolutional

codes with a bit rate of less than 1/2 are rarely used.

Finally, due to the continuous improvement of the information rate, it is necessary to adopt a pattern

with a high bit rate and good performance. The truncated convolutional code with a code rate of 1/2 has

a higher bitrate, the implementation is simple, and the performance is better than other 1/V (v>2)

truncated codes, so more 1/2 truncated convolutional codes are used. The cut-off Shortcodes, together

with 1/2 codes, also provide easy adaptive bitrate adjustment [7].

3.3. Viterbi decoding

The decoding of convolutional codes is divided into two categories: algebraic decoding and probabilistic

decoding. Algebraic decoding is rarely used at present because it needs to make full use of convolutional

codes. Among the probability decoding, Viterbi decoding is widely used in satellite communication

equipment. When the length of the coding constraint is not too large, or the bit error rate requirements

are not too high (about 10~), its equipment is relatively simple, the calculation speed is fast, and it can

currently achieve tens of megabits or even hundreds of megabits per second, so it is especially suitable

for correcting random errors in the satellite near-white noise channel [8].

Viterbi decoding is further divided into the hard decision (i.e., using a two-level quantisation decision)

and soft decision (i.e., using a multilevel quantisation decision) s.

Through theoretical calculations, it can be obtained: the use of soft decision decoding is higher than

the gain obtained by hard decision decoding, and the more quantisation levels are used, the greater the

gain obtained, but this means that the complexity of the decoder increases, and the soft decision gain

increases very slowly after greater than eight-level quantisation, so eight-level quantisation is generally

used, and the decoder is not too complicated, and there is a soft decision gain of 2dB.

3.4. Combined use

Combining convolutional code and Viterbi decoding has become almost a universal standard for satellite

communications. Intelsat/International China Excellent Master's Dissertation Full-text Database No. 51,

2011 Information Technology Series 1136-540-48 INTELSAT IESS 308/309 standard, using a Viterbi

code with a limited length of 7. It provides very useful encoding gain, and its short decoding delay and

error burst to make it ideal for low-rate encoded speech applications. For all encoding rates, its short

limit length is a fixed value of 7. Choose a different encoding rate (1/2,3/4 or 7/8); the user exchanges

the bandwidth expansion with the coding gain. Encoding rate 1/2 provides the best improvement in bit

error rate but multiplies the transmission rate, so the bandwidth consumed by the signal also doubles. In

some extreme cases, an encoding rate of 7/8 provides the most appropriate performance improvement

but only extends the transmission bandwidth by 14%. A major advantage of Viterbi's decoding method

is that the performance is independent of the data rate, and there is no significant threshold effect [9].

3.5. The reed-solomon code

The Reed-Solomon code (R-S) is a linear grouping code based on symbols on the finite field GF(2b);

each symbol consists of bits with a code length N=2b-1, an information symbol length of K, and a coding

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

241

encoding process is not only a function of the input k tuple but also a function of the previous K-1 input

k tuple. In practice, n and k often take smaller values, and the ability and complexity of coding are

controlled by changes in k [6].

In satellite communication systems, short-constraint length convolutional codes with a code rate of

1/2 or 3/4 are mostly used as the internal codes of FEC or cascade codes, and the reasons for this analysis

are rough as follows:

Firstly, in the case of medium signal-to-noise ratio, the short-constraint-length convolutional code

using soft decision Viterbi decoding has a higher coding gain than the packet code of the same code rate,

the implementation is simple, and the decoding delay is not significant.

Secondly, convolutional codes with a code rate of less than 1/2 decrease rapidly with the further

decrease of the code rate, while the coding gain does not increase significantly. Therefore, convolutional

codes with a bit rate of less than 1/2 are rarely used.

Finally, due to the continuous improvement of the information rate, it is necessary to adopt a pattern

with a high bit rate and good performance. The truncated convolutional code with a code rate of 1/2 has

a higher bitrate, the implementation is simple, and the performance is better than other 1/V (v>2)

truncated codes, so more 1/2 truncated convolutional codes are used. The cut-off Shortcodes, together

with 1/2 codes, also provide easy adaptive bitrate adjustment [7].

3.3. Viterbi decoding

The decoding of convolutional codes is divided into two categories: algebraic decoding and probabilistic

decoding. Algebraic decoding is rarely used at present because it needs to make full use of convolutional

codes. Among the probability decoding, Viterbi decoding is widely used in satellite communication

equipment. When the length of the coding constraint is not too large, or the bit error rate requirements

are not too high (about 10~), its equipment is relatively simple, the calculation speed is fast, and it can

currently achieve tens of megabits or even hundreds of megabits per second, so it is especially suitable

for correcting random errors in the satellite near-white noise channel [8].

Viterbi decoding is further divided into the hard decision (i.e., using a two-level quantisation decision)

and soft decision (i.e., using a multilevel quantisation decision) s.

Through theoretical calculations, it can be obtained: the use of soft decision decoding is higher than

the gain obtained by hard decision decoding, and the more quantisation levels are used, the greater the

gain obtained, but this means that the complexity of the decoder increases, and the soft decision gain

increases very slowly after greater than eight-level quantisation, so eight-level quantisation is generally

used, and the decoder is not too complicated, and there is a soft decision gain of 2dB.

3.4. Combined use

Combining convolutional code and Viterbi decoding has become almost a universal standard for satellite

communications. Intelsat/International China Excellent Master's Dissertation Full-text Database No. 51,

2011 Information Technology Series 1136-540-48 INTELSAT IESS 308/309 standard, using a Viterbi

code with a limited length of 7. It provides very useful encoding gain, and its short decoding delay and

error burst to make it ideal for low-rate encoded speech applications. For all encoding rates, its short

limit length is a fixed value of 7. Choose a different encoding rate (1/2,3/4 or 7/8); the user exchanges

the bandwidth expansion with the coding gain. Encoding rate 1/2 provides the best improvement in bit

error rate but multiplies the transmission rate, so the bandwidth consumed by the signal also doubles. In

some extreme cases, an encoding rate of 7/8 provides the most appropriate performance improvement

but only extends the transmission bandwidth by 14%. A major advantage of Viterbi's decoding method

is that the performance is independent of the data rate, and there is no significant threshold effect [9].

3.5. The reed-solomon code

The Reed-Solomon code (R-S) is a linear grouping code based on symbols on the finite field GF(2b);

each symbol consists of bits with a code length N=2b-1, an information symbol length of K, and a coding

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

241

encoding process is not only a function of the input k tuple but also a function of the previous K-1 input

k tuple. In practice, n and k often take smaller values, and the ability and complexity of coding are

controlled by changes in k [6].

In satellite communication systems, short-constraint length convolutional codes with a code rate of

1/2 or 3/4 are mostly used as the internal codes of FEC or cascade codes, and the reasons for this analysis

are rough as follows:

Firstly, in the case of medium signal-to-noise ratio, the short-constraint-length convolutional code

using soft decision Viterbi decoding has a higher coding gain than the packet code of the same code rate,

the implementation is simple, and the decoding delay is not significant.

Secondly, convolutional codes with a code rate of less than 1/2 decrease rapidly with the further

decrease of the code rate, while the coding gain does not increase significantly. Therefore, convolutional

codes with a bit rate of less than 1/2 are rarely used.

Finally, due to the continuous improvement of the information rate, it is necessary to adopt a pattern

with a high bit rate and good performance. The truncated convolutional code with a code rate of 1/2 has

a higher bitrate, the implementation is simple, and the performance is better than other 1/V (v>2)

truncated codes, so more 1/2 truncated convolutional codes are used. The cut-off Shortcodes, together

with 1/2 codes, also provide easy adaptive bitrate adjustment [7].

3.3. Viterbi decoding

The decoding of convolutional codes is divided into two categories: algebraic decoding and probabilistic

decoding. Algebraic decoding is rarely used at present because it needs to make full use of convolutional

codes. Among the probability decoding, Viterbi decoding is widely used in satellite communication

equipment. When the length of the coding constraint is not too large, or the bit error rate requirements

are not too high (about 10~), its equipment is relatively simple, the calculation speed is fast, and it can

currently achieve tens of megabits or even hundreds of megabits per second, so it is especially suitable

for correcting random errors in the satellite near-white noise channel [8].

Viterbi decoding is further divided into the hard decision (i.e., using a two-level quantisation decision)

and soft decision (i.e., using a multilevel quantisation decision) s.

Through theoretical calculations, it can be obtained: the use of soft decision decoding is higher than

the gain obtained by hard decision decoding, and the more quantisation levels are used, the greater the

gain obtained, but this means that the complexity of the decoder increases, and the soft decision gain

increases very slowly after greater than eight-level quantisation, so eight-level quantisation is generally

used, and the decoder is not too complicated, and there is a soft decision gain of 2dB.

3.4. Combined use

Combining convolutional code and Viterbi decoding has become almost a universal standard for satellite

communications. Intelsat/International China Excellent Master's Dissertation Full-text Database No. 51,

2011 Information Technology Series 1136-540-48 INTELSAT IESS 308/309 standard, using a Viterbi

code with a limited length of 7. It provides very useful encoding gain, and its short decoding delay and

error burst to make it ideal for low-rate encoded speech applications. For all encoding rates, its short

limit length is a fixed value of 7. Choose a different encoding rate (1/2,3/4 or 7/8); the user exchanges

the bandwidth expansion with the coding gain. Encoding rate 1/2 provides the best improvement in bit

error rate but multiplies the transmission rate, so the bandwidth consumed by the signal also doubles. In

some extreme cases, an encoding rate of 7/8 provides the most appropriate performance improvement

but only extends the transmission bandwidth by 14%. A major advantage of Viterbi's decoding method

is that the performance is independent of the data rate, and there is no significant threshold effect [9].

3.5. The reed-solomon code

The Reed-Solomon code (R-S) is a linear grouping code based on symbols on the finite field GF(2b);

each symbol consists of bits with a code length N=2b-1, an information symbol length of K, and a coding

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

241

encoding process is not only a function of the input k tuple but also a function of the previous K-1 input

k tuple. In practice, n and k often take smaller values, and the ability and complexity of coding are

controlled by changes in k [6].

In satellite communication systems, short-constraint length convolutional codes with a code rate of

1/2 or 3/4 are mostly used as the internal codes of FEC or cascade codes, and the reasons for this analysis

are rough as follows:

Firstly, in the case of medium signal-to-noise ratio, the short-constraint-length convolutional code

using soft decision Viterbi decoding has a higher coding gain than the packet code of the same code rate,

the implementation is simple, and the decoding delay is not significant.

Secondly, convolutional codes with a code rate of less than 1/2 decrease rapidly with the further

decrease of the code rate, while the coding gain does not increase significantly. Therefore, convolutional

codes with a bit rate of less than 1/2 are rarely used.

Finally, due to the continuous improvement of the information rate, it is necessary to adopt a pattern

with a high bit rate and good performance. The truncated convolutional code with a code rate of 1/2 has

a higher bitrate, the implementation is simple, and the performance is better than other 1/V (v>2)

truncated codes, so more 1/2 truncated convolutional codes are used. The cut-off Shortcodes, together

with 1/2 codes, also provide easy adaptive bitrate adjustment [7].

3.3. Viterbi decoding

The decoding of convolutional codes is divided into two categories: algebraic decoding and probabilistic

decoding. Algebraic decoding is rarely used at present because it needs to make full use of convolutional

codes. Among the probability decoding, Viterbi decoding is widely used in satellite communication

equipment. When the length of the coding constraint is not too large, or the bit error rate requirements

are not too high (about 10~), its equipment is relatively simple, the calculation speed is fast, and it can

currently achieve tens of megabits or even hundreds of megabits per second, so it is especially suitable

for correcting random errors in the satellite near-white noise channel [8].

Viterbi decoding is further divided into the hard decision (i.e., using a two-level quantisation decision)

and soft decision (i.e., using a multilevel quantisation decision) s.

Through theoretical calculations, it can be obtained: the use of soft decision decoding is higher than

the gain obtained by hard decision decoding, and the more quantisation levels are used, the greater the

gain obtained, but this means that the complexity of the decoder increases, and the soft decision gain

increases very slowly after greater than eight-level quantisation, so eight-level quantisation is generally

used, and the decoder is not too complicated, and there is a soft decision gain of 2dB.

3.4. Combined use

Combining convolutional code and Viterbi decoding has become almost a universal standard for satellite

communications. Intelsat/International China Excellent Master's Dissertation Full-text Database No. 51,

2011 Information Technology Series 1136-540-48 INTELSAT IESS 308/309 standard, using a Viterbi

code with a limited length of 7. It provides very useful encoding gain, and its short decoding delay and

error burst to make it ideal for low-rate encoded speech applications. For all encoding rates, its short

limit length is a fixed value of 7. Choose a different encoding rate (1/2,3/4 or 7/8); the user exchanges

the bandwidth expansion with the coding gain. Encoding rate 1/2 provides the best improvement in bit

error rate but multiplies the transmission rate, so the bandwidth consumed by the signal also doubles. In

some extreme cases, an encoding rate of 7/8 provides the most appropriate performance improvement

but only extends the transmission bandwidth by 14%. A major advantage of Viterbi's decoding method

is that the performance is independent of the data rate, and there is no significant threshold effect [9].

3.5. The reed-solomon code

The Reed-Solomon code (R-S) is a linear grouping code based on symbols on the finite field GF(2b);

each symbol consists of bits with a code length N=2b-1, an information symbol length of K, and a coding

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

241

encoding process is not only a function of the input k tuple but also a function of the previous K-1 input

k tuple. In practice, n and k often take smaller values, and the ability and complexity of coding are

controlled by changes in k [6].

In satellite communication systems, short-constraint length convolutional codes with a code rate of

1/2 or 3/4 are mostly used as the internal codes of FEC or cascade codes, and the reasons for this analysis

are rough as follows:

Firstly, in the case of medium signal-to-noise ratio, the short-constraint-length convolutional code

using soft decision Viterbi decoding has a higher coding gain than the packet code of the same code rate,

the implementation is simple, and the decoding delay is not significant.

Secondly, convolutional codes with a code rate of less than 1/2 decrease rapidly with the further

decrease of the code rate, while the coding gain does not increase significantly. Therefore, convolutional

codes with a bit rate of less than 1/2 are rarely used.

Finally, due to the continuous improvement of the information rate, it is necessary to adopt a pattern

with a high bit rate and good performance. The truncated convolutional code with a code rate of 1/2 has

a higher bitrate, the implementation is simple, and the performance is better than other 1/V (v>2)

truncated codes, so more 1/2 truncated convolutional codes are used. The cut-off Shortcodes, together

with 1/2 codes, also provide easy adaptive bitrate adjustment [7].

3.3. Viterbi decoding

The decoding of convolutional codes is divided into two categories: algebraic decoding and probabilistic

decoding. Algebraic decoding is rarely used at present because it needs to make full use of convolutional

codes. Among the probability decoding, Viterbi decoding is widely used in satellite communication

equipment. When the length of the coding constraint is not too large, or the bit error rate requirements

are not too high (about 10~), its equipment is relatively simple, the calculation speed is fast, and it can

currently achieve tens of megabits or even hundreds of megabits per second, so it is especially suitable

for correcting random errors in the satellite near-white noise channel [8].

Viterbi decoding is further divided into the hard decision (i.e., using a two-level quantisation decision)

and soft decision (i.e., using a multilevel quantisation decision) s.

Through theoretical calculations, it can be obtained: the use of soft decision decoding is higher than

the gain obtained by hard decision decoding, and the more quantisation levels are used, the greater the

gain obtained, but this means that the complexity of the decoder increases, and the soft decision gain

increases very slowly after greater than eight-level quantisation, so eight-level quantisation is generally

used, and the decoder is not too complicated, and there is a soft decision gain of 2dB.

3.4. Combined use

Combining convolutional code and Viterbi decoding has become almost a universal standard for satellite

communications. Intelsat/International China Excellent Master's Dissertation Full-text Database No. 51,

2011 Information Technology Series 1136-540-48 INTELSAT IESS 308/309 standard, using a Viterbi

code with a limited length of 7. It provides very useful encoding gain, and its short decoding delay and

error burst to make it ideal for low-rate encoded speech applications. For all encoding rates, its short

limit length is a fixed value of 7. Choose a different encoding rate (1/2,3/4 or 7/8); the user exchanges

the bandwidth expansion with the coding gain. Encoding rate 1/2 provides the best improvement in bit

error rate but multiplies the transmission rate, so the bandwidth consumed by the signal also doubles. In

some extreme cases, an encoding rate of 7/8 provides the most appropriate performance improvement

but only extends the transmission bandwidth by 14%. A major advantage of Viterbi's decoding method

is that the performance is independent of the data rate, and there is no significant threshold effect [9].

3.5. The reed-solomon code

The Reed-Solomon code (R-S) is a linear grouping code based on symbols on the finite field GF(2b);

each symbol consists of bits with a code length N=2b-1, an information symbol length of K, and a coding

encoding process is not only a function of the input k tuple but also a function of the previous K-1 input

k tuple. In practice, n and k often take smaller values, and the ability and complexity of coding are

controlled by changes in k [6].

In satellite communication systems, short-constraint length convolutional codes with a code rate of

1/2 or 3/4 are mostly used as the internal codes of FEC or cascade codes, and the reasons for this analysis

are rough as follows:

Firstly, in the case of medium signal-to-noise ratio, the short-constraint-length convolutional code

using soft decision Viterbi decoding has a higher coding gain than the packet code of the same code rate,

the implementation is simple, and the decoding delay is not significant.

Secondly, convolutional codes with a code rate of less than 1/2 decrease rapidly with the further

decrease of the code rate, while the coding gain does not increase significantly. Therefore, convolutional

codes with a bit rate of less than 1/2 are rarely used.

Finally, due to the continuous improvement of the information rate, it is necessary to adopt a pattern

with a high bit rate and good performance. The truncated convolutional code with a code rate of 1/2 has

a higher bitrate, the implementation is simple, and the performance is better than other 1/V (v>2)

truncated codes, so more 1/2 truncated convolutional codes are used. The cut-off Shortcodes, together

with 1/2 codes, also provide easy adaptive bitrate adjustment [7].

3.3. Viterbi decoding

The decoding of convolutional codes is divided into two categories: algebraic decoding and probabilistic

decoding. Algebraic decoding is rarely used at present because it needs to make full use of convolutional

codes. Among the probability decoding, Viterbi decoding is widely used in satellite communication

equipment. When the length of the coding constraint is not too large, or the bit error rate requirements

are not too high (about 10~), its equipment is relatively simple, the calculation speed is fast, and it can

currently achieve tens of megabits or even hundreds of megabits per second, so it is especially suitable

for correcting random errors in the satellite near-white noise channel [8].

Viterbi decoding is further divided into the hard decision (i.e., using a two-level quantisation decision)

and soft decision (i.e., using a multilevel quantisation decision) s.

Through theoretical calculations, it can be obtained: the use of soft decision decoding is higher than

the gain obtained by hard decision decoding, and the more quantisation levels are used, the greater the

gain obtained, but this means that the complexity of the decoder increases, and the soft decision gain

increases very slowly after greater than eight-level quantisation, so eight-level quantisation is generally

used, and the decoder is not too complicated, and there is a soft decision gain of 2dB.

3.4. Combined use

Combining convolutional code and Viterbi decoding has become almost a universal standard for satellite

communications. Intelsat/International China Excellent Master's Dissertation Full-text Database No. 51,

2011 Information Technology Series 1136-540-48 INTELSAT IESS 308/309 standard, using a Viterbi

code with a limited length of 7. It provides very useful encoding gain, and its short decoding delay and

error burst to make it ideal for low-rate encoded speech applications. For all encoding rates, its short

limit length is a fixed value of 7. Choose a different encoding rate (1/2,3/4 or 7/8); the user exchanges

the bandwidth expansion with the coding gain. Encoding rate 1/2 provides the best improvement in bit

error rate but multiplies the transmission rate, so the bandwidth consumed by the signal also doubles. In

some extreme cases, an encoding rate of 7/8 provides the most appropriate performance improvement

but only extends the transmission bandwidth by 14%. A major advantage of Viterbi's decoding method

is that the performance is independent of the data rate, and there is no significant threshold effect [9].

3.5. The reed-solomon code

The Reed-Solomon code (R-S) is a linear grouping code based on symbols on the finite field GF(2b);

each symbol consists of bits with a code length N=2b-1, an information symbol length of K, and a coding

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

241

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

241

rate R=K/N. If we assume that the minimum code distance of the RS (N, K) code is d, then d=N-K+1,

and the error correction ability of this code is t=0.5(N-K).

The main reasons why RS codes are widely used and used as foreign codes are:

Firstly, it has good distance characteristics and is a maximum distance division code.

Secondly, there is an effective hard judgment decoding rule, which makes RS codes with longer

codes practical. We know you can only achieve considerable coding gain at high bit rates when you

have a long code length. Therefore, in actual use, it is desirable to use a more extended code.

Thirdly, since the RS code is a symbol code built on a valid domain, it is convenient to integrate and

improve the working speed. At present, the practical RS code machine has reached hundreds of

megabytes.

Fourthly, RS code has a strong ability to correct burst errors, and both the Viterbi decoder and

satellite fading channel output errors are multi-burst errors, so it is very suitable for the RS decoder.

Finally, the bit error rate performance curve of the RS code on the AWGN channel is at E/N. Higher

is steeper, so its excellent error correction performance can only be reflected in the case of a higher

signal-to-noise ratio, so it is mostly used as an external code [10].

3.6. Chapter summary

Channel coding is the key technology to improve system performance; satellite communication often

uses forward error correction (FEC) technology to achieve channel coding; this chapter first for

INTELSAT recommended for fixed satellite communication convolutional code and Viterbi decoding

analysis, respectively give the principle and some cases of application, and introduce the cascade use of

the two. Then, the application of RS coding is introduced and analysed.

4. Conclusion
Through the analysis of the influencing factors of the link budget of satellite communication, this paper

introduces the main attenuation and interference losses in the process of radio wave transmission and

summarises the main influencing factors to meet the communication capacity and quality requirements

of users while leaving appropriate margins. This paper does not carry out a specific quantitative analysis

but only proposes a comprehensive consideration of the above factors. Then, the important coding

methods are discussed and analysed, including convolutional code, Viterbi decoding, and The Reed-

Solomon code, which provides a theoretical basis and practical reference for the design and performance

optimisation of satellite communication systems. However, for each channel coding method, an exact

bit error rate formula cannot be given like the modulation method, nor can only the theoretical curve be

given, which varies with different coding construction methods. Judging the advantages and

disadvantages of a coding method can only rely on the closer to the Shannon limit, the better. Still, the

practical application also needs to consider the complexity of the equipment implementation, and the

two factors of the performance of the system and the complexity of the equipment should be

comprehensively evaluated. As technology continues to advance, satellite communication is becoming

more diverse and efficient. High-throughput satellite systems with flexible coverage and low cost per

bandwidth are gaining popularity and driving the development of higher frequency bands and diversified

orbits. The progress of multi-beam antennas and communication loads is also contributing to the growth

of satellite communication capabilities. With the continuous breakthrough of cutting-edge technology,

satellite communication will continue to evolve in a more intelligent direction in the future.

References

[1] Li Zhiguo; WEI Ying; Command Information System and Technology, 2014(01 VO 5): 73-76+82.

[2] LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing

University of Aeronautics and Astronautics, 2012.

[3] Influence of antenna characteristics on antenna noise temperature and system signal-to-noise

ratio[J].Journal of Space Electronics & Telemetry, 1961, SET-7(3): 71–79.

[4] Ning Haibin. Radio and Television Information, 2010(6): 87–91.

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

242

rate R=K/N. If we assume that the minimum code distance of the RS (N, K) code is d, then d=N-K+1,

and the error correction ability of this code is t=0.5(N-K).

The main reasons why RS codes are widely used and used as foreign codes are:

Firstly, it has good distance characteristics and is a maximum distance division code.

Secondly, there is an effective hard judgment decoding rule, which makes RS codes with longer

codes practical. We know you can only achieve considerable coding gain at high bit rates when you

have a long code length. Therefore, in actual use, it is desirable to use a more extended code.

Thirdly, since the RS code is a symbol code built on a valid domain, it is convenient to integrate and

improve the working speed. At present, the practical RS code machine has reached hundreds of

megabytes.

Fourthly, RS code has a strong ability to correct burst errors, and both the Viterbi decoder and

satellite fading channel output errors are multi-burst errors, so it is very suitable for the RS decoder.

Finally, the bit error rate performance curve of the RS code on the AWGN channel is at E/N. Higher

is steeper, so its excellent error correction performance can only be reflected in the case of a higher

signal-to-noise ratio, so it is mostly used as an external code [10].

3.6. Chapter summary

Channel coding is the key technology to improve system performance; satellite communication often

uses forward error correction (FEC) technology to achieve channel coding; this chapter first for

INTELSAT recommended for fixed satellite communication convolutional code and Viterbi decoding

analysis, respectively give the principle and some cases of application, and introduce the cascade use of

the two. Then, the application of RS coding is introduced and analysed.

4. Conclusion
Through the analysis of the influencing factors of the link budget of satellite communication, this paper

introduces the main attenuation and interference losses in the process of radio wave transmission and

summarises the main influencing factors to meet the communication capacity and quality requirements

of users while leaving appropriate margins. This paper does not carry out a specific quantitative analysis

but only proposes a comprehensive consideration of the above factors. Then, the important coding

methods are discussed and analysed, including convolutional code, Viterbi decoding, and The Reed-

Solomon code, which provides a theoretical basis and practical reference for the design and performance

optimisation of satellite communication systems. However, for each channel coding method, an exact

bit error rate formula cannot be given like the modulation method, nor can only the theoretical curve be

given, which varies with different coding construction methods. Judging the advantages and

disadvantages of a coding method can only rely on the closer to the Shannon limit, the better. Still, the

practical application also needs to consider the complexity of the equipment implementation, and the

two factors of the performance of the system and the complexity of the equipment should be

comprehensively evaluated. As technology continues to advance, satellite communication is becoming

more diverse and efficient. High-throughput satellite systems with flexible coverage and low cost per

bandwidth are gaining popularity and driving the development of higher frequency bands and diversified

orbits. The progress of multi-beam antennas and communication loads is also contributing to the growth

of satellite communication capabilities. With the continuous breakthrough of cutting-edge technology,

satellite communication will continue to evolve in a more intelligent direction in the future.

References

[1] Li Zhiguo; WEI Ying; Command Information System and Technology, 2014(01 VO 5): 73-76+82.

[2] LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing

University of Aeronautics and Astronautics, 2012.

[3] Influence of antenna characteristics on antenna noise temperature and system signal-to-noise

ratio[J].Journal of Space Electronics & Telemetry, 1961, SET-7(3): 71–79.

[4] Ning Haibin. Radio and Television Information, 2010(6): 87–91.

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

242

rate R=K/N. If we assume that the minimum code distance of the RS (N, K) code is d, then d=N-K+1,

and the error correction ability of this code is t=0.5(N-K).

The main reasons why RS codes are widely used and used as foreign codes are:

Firstly, it has good distance characteristics and is a maximum distance division code.

Secondly, there is an effective hard judgment decoding rule, which makes RS codes with longer

codes practical. We know you can only achieve considerable coding gain at high bit rates when you

have a long code length. Therefore, in actual use, it is desirable to use a more extended code.

Thirdly, since the RS code is a symbol code built on a valid domain, it is convenient to integrate and

improve the working speed. At present, the practical RS code machine has reached hundreds of

megabytes.

Fourthly, RS code has a strong ability to correct burst errors, and both the Viterbi decoder and

satellite fading channel output errors are multi-burst errors, so it is very suitable for the RS decoder.

Finally, the bit error rate performance curve of the RS code on the AWGN channel is at E/N. Higher

is steeper, so its excellent error correction performance can only be reflected in the case of a higher

signal-to-noise ratio, so it is mostly used as an external code [10].

3.6. Chapter summary

Channel coding is the key technology to improve system performance; satellite communication often

uses forward error correction (FEC) technology to achieve channel coding; this chapter first for

INTELSAT recommended for fixed satellite communication convolutional code and Viterbi decoding

analysis, respectively give the principle and some cases of application, and introduce the cascade use of

the two. Then, the application of RS coding is introduced and analysed.

4. Conclusion
Through the analysis of the influencing factors of the link budget of satellite communication, this paper

introduces the main attenuation and interference losses in the process of radio wave transmission and

summarises the main influencing factors to meet the communication capacity and quality requirements

of users while leaving appropriate margins. This paper does not carry out a specific quantitative analysis

but only proposes a comprehensive consideration of the above factors. Then, the important coding

methods are discussed and analysed, including convolutional code, Viterbi decoding, and The Reed-

Solomon code, which provides a theoretical basis and practical reference for the design and performance

optimisation of satellite communication systems. However, for each channel coding method, an exact

bit error rate formula cannot be given like the modulation method, nor can only the theoretical curve be

given, which varies with different coding construction methods. Judging the advantages and

disadvantages of a coding method can only rely on the closer to the Shannon limit, the better. Still, the

practical application also needs to consider the complexity of the equipment implementation, and the

two factors of the performance of the system and the complexity of the equipment should be

comprehensively evaluated. As technology continues to advance, satellite communication is becoming

more diverse and efficient. High-throughput satellite systems with flexible coverage and low cost per

bandwidth are gaining popularity and driving the development of higher frequency bands and diversified

orbits. The progress of multi-beam antennas and communication loads is also contributing to the growth

of satellite communication capabilities. With the continuous breakthrough of cutting-edge technology,

satellite communication will continue to evolve in a more intelligent direction in the future.

References

[1] Li Zhiguo; WEI Ying; Command Information System and Technology, 2014(01 VO 5): 73-76+82.

[2] LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing

University of Aeronautics and Astronautics, 2012.

[3] Influence of antenna characteristics on antenna noise temperature and system signal-to-noise

ratio[J].Journal of Space Electronics & Telemetry, 1961, SET-7(3): 71–79.

[4] Ning Haibin. Radio and Television Information, 2010(6): 87–91.

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

242

rate R=K/N. If we assume that the minimum code distance of the RS (N, K) code is d, then d=N-K+1,

and the error correction ability of this code is t=0.5(N-K).

The main reasons why RS codes are widely used and used as foreign codes are:

Firstly, it has good distance characteristics and is a maximum distance division code.

Secondly, there is an effective hard judgment decoding rule, which makes RS codes with longer

codes practical. We know you can only achieve considerable coding gain at high bit rates when you

have a long code length. Therefore, in actual use, it is desirable to use a more extended code.

Thirdly, since the RS code is a symbol code built on a valid domain, it is convenient to integrate and

improve the working speed. At present, the practical RS code machine has reached hundreds of

megabytes.

Fourthly, RS code has a strong ability to correct burst errors, and both the Viterbi decoder and

satellite fading channel output errors are multi-burst errors, so it is very suitable for the RS decoder.

Finally, the bit error rate performance curve of the RS code on the AWGN channel is at E/N. Higher

is steeper, so its excellent error correction performance can only be reflected in the case of a higher

signal-to-noise ratio, so it is mostly used as an external code [10].

3.6. Chapter summary

Channel coding is the key technology to improve system performance; satellite communication often

uses forward error correction (FEC) technology to achieve channel coding; this chapter first for

INTELSAT recommended for fixed satellite communication convolutional code and Viterbi decoding

analysis, respectively give the principle and some cases of application, and introduce the cascade use of

the two. Then, the application of RS coding is introduced and analysed.

4. Conclusion
Through the analysis of the influencing factors of the link budget of satellite communication, this paper

introduces the main attenuation and interference losses in the process of radio wave transmission and

summarises the main influencing factors to meet the communication capacity and quality requirements

of users while leaving appropriate margins. This paper does not carry out a specific quantitative analysis

but only proposes a comprehensive consideration of the above factors. Then, the important coding

methods are discussed and analysed, including convolutional code, Viterbi decoding, and The Reed-

Solomon code, which provides a theoretical basis and practical reference for the design and performance

optimisation of satellite communication systems. However, for each channel coding method, an exact

bit error rate formula cannot be given like the modulation method, nor can only the theoretical curve be

given, which varies with different coding construction methods. Judging the advantages and

disadvantages of a coding method can only rely on the closer to the Shannon limit, the better. Still, the

practical application also needs to consider the complexity of the equipment implementation, and the

two factors of the performance of the system and the complexity of the equipment should be

comprehensively evaluated. As technology continues to advance, satellite communication is becoming

more diverse and efficient. High-throughput satellite systems with flexible coverage and low cost per

bandwidth are gaining popularity and driving the development of higher frequency bands and diversified

orbits. The progress of multi-beam antennas and communication loads is also contributing to the growth

of satellite communication capabilities. With the continuous breakthrough of cutting-edge technology,

satellite communication will continue to evolve in a more intelligent direction in the future.

References

[1] Li Zhiguo; WEI Ying; Command Information System and Technology, 2014(01 VO 5): 73-76+82.

[2] LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing

University of Aeronautics and Astronautics, 2012.

[3] Influence of antenna characteristics on antenna noise temperature and system signal-to-noise

ratio[J].Journal of Space Electronics & Telemetry, 1961, SET-7(3): 71–79.

[4] Ning Haibin. Radio and Television Information, 2010(6): 87–91.

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

242

rate R=K/N. If we assume that the minimum code distance of the RS (N, K) code is d, then d=N-K+1,

and the error correction ability of this code is t=0.5(N-K).

The main reasons why RS codes are widely used and used as foreign codes are:

Firstly, it has good distance characteristics and is a maximum distance division code.

Secondly, there is an effective hard judgment decoding rule, which makes RS codes with longer

codes practical. We know you can only achieve considerable coding gain at high bit rates when you

have a long code length. Therefore, in actual use, it is desirable to use a more extended code.

Thirdly, since the RS code is a symbol code built on a valid domain, it is convenient to integrate and

improve the working speed. At present, the practical RS code machine has reached hundreds of

megabytes.

Fourthly, RS code has a strong ability to correct burst errors, and both the Viterbi decoder and

satellite fading channel output errors are multi-burst errors, so it is very suitable for the RS decoder.

Finally, the bit error rate performance curve of the RS code on the AWGN channel is at E/N. Higher

is steeper, so its excellent error correction performance can only be reflected in the case of a higher

signal-to-noise ratio, so it is mostly used as an external code [10].

3.6. Chapter summary

Channel coding is the key technology to improve system performance; satellite communication often

uses forward error correction (FEC) technology to achieve channel coding; this chapter first for

INTELSAT recommended for fixed satellite communication convolutional code and Viterbi decoding

analysis, respectively give the principle and some cases of application, and introduce the cascade use of

the two. Then, the application of RS coding is introduced and analysed.

4. Conclusion
Through the analysis of the influencing factors of the link budget of satellite communication, this paper

introduces the main attenuation and interference losses in the process of radio wave transmission and

summarises the main influencing factors to meet the communication capacity and quality requirements

of users while leaving appropriate margins. This paper does not carry out a specific quantitative analysis

but only proposes a comprehensive consideration of the above factors. Then, the important coding

methods are discussed and analysed, including convolutional code, Viterbi decoding, and The Reed-

Solomon code, which provides a theoretical basis and practical reference for the design and performance

optimisation of satellite communication systems. However, for each channel coding method, an exact

bit error rate formula cannot be given like the modulation method, nor can only the theoretical curve be

given, which varies with different coding construction methods. Judging the advantages and

disadvantages of a coding method can only rely on the closer to the Shannon limit, the better. Still, the

practical application also needs to consider the complexity of the equipment implementation, and the

two factors of the performance of the system and the complexity of the equipment should be

comprehensively evaluated. As technology continues to advance, satellite communication is becoming

more diverse and efficient. High-throughput satellite systems with flexible coverage and low cost per

bandwidth are gaining popularity and driving the development of higher frequency bands and diversified

orbits. The progress of multi-beam antennas and communication loads is also contributing to the growth

of satellite communication capabilities. With the continuous breakthrough of cutting-edge technology,

satellite communication will continue to evolve in a more intelligent direction in the future.

References

[1] Li Zhiguo; WEI Ying; Command Information System and Technology, 2014(01 VO 5): 73-76+82.

[2] LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing

University of Aeronautics and Astronautics, 2012.

[3] Influence of antenna characteristics on antenna noise temperature and system signal-to-noise

ratio[J].Journal of Space Electronics & Telemetry, 1961, SET-7(3): 71–79.

[4] Ning Haibin. Radio and Television Information, 2010(6): 87–91.

rate R=K/N. If we assume that the minimum code distance of the RS (N, K) code is d, then d=N-K+1,

and the error correction ability of this code is t=0.5(N-K).

The main reasons why RS codes are widely used and used as foreign codes are:

Firstly, it has good distance characteristics and is a maximum distance division code.

Secondly, there is an effective hard judgment decoding rule, which makes RS codes with longer

codes practical. We know you can only achieve considerable coding gain at high bit rates when you

have a long code length. Therefore, in actual use, it is desirable to use a more extended code.

Thirdly, since the RS code is a symbol code built on a valid domain, it is convenient to integrate and

improve the working speed. At present, the practical RS code machine has reached hundreds of

megabytes.

Fourthly, RS code has a strong ability to correct burst errors, and both the Viterbi decoder and

satellite fading channel output errors are multi-burst errors, so it is very suitable for the RS decoder.

Finally, the bit error rate performance curve of the RS code on the AWGN channel is at E/N. Higher

is steeper, so its excellent error correction performance can only be reflected in the case of a higher

signal-to-noise ratio, so it is mostly used as an external code [10].

3.6. Chapter summary

Channel coding is the key technology to improve system performance; satellite communication often

uses forward error correction (FEC) technology to achieve channel coding; this chapter first for

INTELSAT recommended for fixed satellite communication convolutional code and Viterbi decoding

analysis, respectively give the principle and some cases of application, and introduce the cascade use of

the two. Then, the application of RS coding is introduced and analysed.

4. Conclusion
Through the analysis of the influencing factors of the link budget of satellite communication, this paper

introduces the main attenuation and interference losses in the process of radio wave transmission and

summarises the main influencing factors to meet the communication capacity and quality requirements

of users while leaving appropriate margins. This paper does not carry out a specific quantitative analysis

but only proposes a comprehensive consideration of the above factors. Then, the important coding

methods are discussed and analysed, including convolutional code, Viterbi decoding, and The Reed-

Solomon code, which provides a theoretical basis and practical reference for the design and performance

optimisation of satellite communication systems. However, for each channel coding method, an exact

bit error rate formula cannot be given like the modulation method, nor can only the theoretical curve be

given, which varies with different coding construction methods. Judging the advantages and

disadvantages of a coding method can only rely on the closer to the Shannon limit, the better. Still, the

practical application also needs to consider the complexity of the equipment implementation, and the

two factors of the performance of the system and the complexity of the equipment should be

comprehensively evaluated. As technology continues to advance, satellite communication is becoming

more diverse and efficient. High-throughput satellite systems with flexible coverage and low cost per

bandwidth are gaining popularity and driving the development of higher frequency bands and diversified

orbits. The progress of multi-beam antennas and communication loads is also contributing to the growth

of satellite communication capabilities. With the continuous breakthrough of cutting-edge technology,

satellite communication will continue to evolve in a more intelligent direction in the future.

References

[1] Li Zhiguo; WEI Ying; Command Information System and Technology, 2014(01 VO 5): 73-76+82.

[2] LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing

University of Aeronautics and Astronautics, 2012.

[3] Influence of antenna characteristics on antenna noise temperature and system signal-to-noise

ratio[J].Journal of Space Electronics & Telemetry, 1961, SET-7(3): 71–79.

[4] Ning Haibin. Radio and Television Information, 2010(6): 87–91.

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

242

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

242

[5] MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for

high-orbit satellite communication system[J].Digital Communication World, 2012(7): 65–68.

[6] H. Attar, E. S. Abass, M. Al-Nairat and A. Alrosan, "Convolutionally coded Wideband Code

Division Multiple Access in 6G LEO Satellite Communication System," 2022 International

Engineering Conference on Electrical, Energy, and Artificial Intelligence (EICEEAI), Zarqa,

Jordan, 2022, pp. 1-5, doi: 10.1109/EICEEAI56378.2022.10050493.

[7] Yeon-Mo Yang, Soeun Kim and C. G. Lee, "Performance of an indoor optical wireless

communication system employing convolutional encoding," 2012 Photonics Global

Conference (PGC), Singapore, 2012, pp. 1-3, doi: 10.1109/PGC.2012.6457969.

[8] R. Samy and A. Mahran, "Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe

Weather Conditions," 2020 12th International Conference on Electrical Engineering

(ICEENG), Cairo, Egypt, 2020, pp. 203-207, doi: 10.1109/ICEENG45378.2020.9171745.

[9] T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding

with diversity combining for multi-beam mobile satellite communication systems," in IEEE

Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi

10.1109/49.345872.

[10] Y. Liu, Y. Guan, J. Zhang, G. Wang and Y. Zhang, "Reed-Solomon Codes for Satellite

Communications," 2009 IITA International Conference on Control, Automation and Systems

Engineering (case 2009), Zhangjiajie, China, 2009, pp. 246-249, doi: 10.1109/CASE.2009.30.

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

243

[5] MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for

high-orbit satellite communication system[J].Digital Communication World, 2012(7): 65–68.

[6] H. Attar, E. S. Abass, M. Al-Nairat and A. Alrosan, "Convolutionally coded Wideband Code

Division Multiple Access in 6G LEO Satellite Communication System," 2022 International

Engineering Conference on Electrical, Energy, and Artificial Intelligence (EICEEAI), Zarqa,

Jordan, 2022, pp. 1-5, doi: 10.1109/EICEEAI56378.2022.10050493.

[7] Yeon-Mo Yang, Soeun Kim and C. G. Lee, "Performance of an indoor optical wireless

communication system employing convolutional encoding," 2012 Photonics Global

Conference (PGC), Singapore, 2012, pp. 1-3, doi: 10.1109/PGC.2012.6457969.

[8] R. Samy and A. Mahran, "Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe

Weather Conditions," 2020 12th International Conference on Electrical Engineering

(ICEENG), Cairo, Egypt, 2020, pp. 203-207, doi: 10.1109/ICEENG45378.2020.9171745.

[9] T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding

with diversity combining for multi-beam mobile satellite communication systems," in IEEE

Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi

10.1109/49.345872.

[10] Y. Liu, Y. Guan, J. Zhang, G. Wang and Y. Zhang, "Reed-Solomon Codes for Satellite

Communications," 2009 IITA International Conference on Control, Automation and Systems

Engineering (case 2009), Zhangjiajie, China, 2009, pp. 246-249, doi: 10.1109/CASE.2009.30.

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

243

[5] MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for

high-orbit satellite communication system[J].Digital Communication World, 2012(7): 65–68.

[6] H. Attar, E. S. Abass, M. Al-Nairat and A. Alrosan, "Convolutionally coded Wideband Code

Division Multiple Access in 6G LEO Satellite Communication System," 2022 International

Engineering Conference on Electrical, Energy, and Artificial Intelligence (EICEEAI), Zarqa,

Jordan, 2022, pp. 1-5, doi: 10.1109/EICEEAI56378.2022.10050493.

[7] Yeon-Mo Yang, Soeun Kim and C. G. Lee, "Performance of an indoor optical wireless

communication system employing convolutional encoding," 2012 Photonics Global

Conference (PGC), Singapore, 2012, pp. 1-3, doi: 10.1109/PGC.2012.6457969.

[8] R. Samy and A. Mahran, "Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe

Weather Conditions," 2020 12th International Conference on Electrical Engineering

(ICEENG), Cairo, Egypt, 2020, pp. 203-207, doi: 10.1109/ICEENG45378.2020.9171745.

[9] T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding

with diversity combining for multi-beam mobile satellite communication systems," in IEEE

Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi

10.1109/49.345872.

[10] Y. Liu, Y. Guan, J. Zhang, G. Wang and Y. Zhang, "Reed-Solomon Codes for Satellite

Communications," 2009 IITA International Conference on Control, Automation and Systems

Engineering (case 2009), Zhangjiajie, China, 2009, pp. 246-249, doi: 10.1109/CASE.2009.30.

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

243

[5] MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for

high-orbit satellite communication system[J].Digital Communication World, 2012(7): 65–68.

[6] H. Attar, E. S. Abass, M. Al-Nairat and A. Alrosan, "Convolutionally coded Wideband Code

Division Multiple Access in 6G LEO Satellite Communication System," 2022 International

Engineering Conference on Electrical, Energy, and Artificial Intelligence (EICEEAI), Zarqa,

Jordan, 2022, pp. 1-5, doi: 10.1109/EICEEAI56378.2022.10050493.

[7] Yeon-Mo Yang, Soeun Kim and C. G. Lee, "Performance of an indoor optical wireless

communication system employing convolutional encoding," 2012 Photonics Global

Conference (PGC), Singapore, 2012, pp. 1-3, doi: 10.1109/PGC.2012.6457969.

[8] R. Samy and A. Mahran, "Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe

Weather Conditions," 2020 12th International Conference on Electrical Engineering

(ICEENG), Cairo, Egypt, 2020, pp. 203-207, doi: 10.1109/ICEENG45378.2020.9171745.

[9] T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding

with diversity combining for multi-beam mobile satellite communication systems," in IEEE

Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi

10.1109/49.345872.

[10] Y. Liu, Y. Guan, J. Zhang, G. Wang and Y. Zhang, "Reed-Solomon Codes for Satellite

Communications," 2009 IITA International Conference on Control, Automation and Systems

Engineering (case 2009), Zhangjiajie, China, 2009, pp. 246-249, doi: 10.1109/CASE.2009.30.

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

243

[5] MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for

high-orbit satellite communication system[J].Digital Communication World, 2012(7): 65–68.

[6] H. Attar, E. S. Abass, M. Al-Nairat and A. Alrosan, "Convolutionally coded Wideband Code

Division Multiple Access in 6G LEO Satellite Communication System," 2022 International

Engineering Conference on Electrical, Energy, and Artificial Intelligence (EICEEAI), Zarqa,

Jordan, 2022, pp. 1-5, doi: 10.1109/EICEEAI56378.2022.10050493.

[7] Yeon-Mo Yang, Soeun Kim and C. G. Lee, "Performance of an indoor optical wireless

communication system employing convolutional encoding," 2012 Photonics Global

Conference (PGC), Singapore, 2012, pp. 1-3, doi: 10.1109/PGC.2012.6457969.

[8] R. Samy and A. Mahran, "Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe

Weather Conditions," 2020 12th International Conference on Electrical Engineering

(ICEENG), Cairo, Egypt, 2020, pp. 203-207, doi: 10.1109/ICEENG45378.2020.9171745.

[9] T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding

with diversity combining for multi-beam mobile satellite communication systems," in IEEE

Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi

10.1109/49.345872.

[10] Y. Liu, Y. Guan, J. Zhang, G. Wang and Y. Zhang, "Reed-Solomon Codes for Satellite

Communications," 2009 IITA International Conference on Control, Automation and Systems

Engineering (case 2009), Zhangjiajie, China, 2009, pp. 246-249, doi: 10.1109/CASE.2009.30.

[5] MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for

high-orbit satellite communication system[J].Digital Communication World, 2012(7): 65–68.

[6] H. Attar, E. S. Abass, M. Al-Nairat and A. Alrosan, "Convolutionally coded Wideband Code

Division Multiple Access in 6G LEO Satellite Communication System," 2022 International

Engineering Conference on Electrical, Energy, and Artificial Intelligence (EICEEAI), Zarqa,

Jordan, 2022, pp. 1-5, doi: 10.1109/EICEEAI56378.2022.10050493.

[7] Yeon-Mo Yang, Soeun Kim and C. G. Lee, "Performance of an indoor optical wireless

communication system employing convolutional encoding," 2012 Photonics Global

Conference (PGC), Singapore, 2012, pp. 1-3, doi: 10.1109/PGC.2012.6457969.

[8] R. Samy and A. Mahran, "Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe

Weather Conditions," 2020 12th International Conference on Electrical Engineering

(ICEENG), Cairo, Egypt, 2020, pp. 203-207, doi: 10.1109/ICEENG45378.2020.9171745.

[9] T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding

with diversity combining for multi-beam mobile satellite communication systems," in IEEE

Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi

10.1109/49.345872.

[10] Y. Liu, Y. Guan, J. Zhang, G. Wang and Y. Zhang, "Reed-Solomon Codes for Satellite

Communications," 2009 IITA International Conference on Control, Automation and Systems

Engineering (case 2009), Zhangjiajie, China, 2009, pp. 246-249, doi: 10.1109/CASE.2009.30.

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

243

Proceedings of the 2023 International Conference on Mechatronics and Smart Systems

DOI: 10.54254/2755-2721/12/20230355

243

ResearchGate has not been able to resolve any citations for this publication.

Convolutionally coded Wideband Code Division Multiple Access in 6G LEO Satellite Communication System

Conference Paper

Full-text available

  * Nov 2022

  * Hani Attar
  * Eman S. Abass
  * Mohammad Al-Nairat
  * Ayat Alrosan

View

Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe Weather Conditions

Conference Paper

  * Jul 2020

  * Ramy Samy
  * Ashraf Mahran

View

Performance of an indoor optical wireless communication system employing convolutional encoding

Conference Paper

  * Dec 2012

  * Yeon-Mo Yang
  * Soeun Kim
  * Chung Ghiu Lee

The optical wireless communication attracts much attention as an option for the indoor mobile communication technology. It utilizes the
optical transmitter as a carrier source and photodiodes in the transmitted wavelength range as a signal detector. An indoor optical wireless
communication system using convolutional coding is demonstrated by computer simulation. The data stream is coded into a convolutional code
and then modulates the light from a optical transmitter. In this paper, we consider the convolutional encoding with k=1, n=2, K=3. In the
receiver, a photodiode senses the optical signals transmitted from the optical transmitter and the received electrical signal is amplified.
And then, the digital data is decoded. The simulation results show that the BER performance is improved by the convolutional
encoding/decoding algorithm. The soft decision algorithm provides the BER improvement of approximately 2 dB compared to the hard decision
algorithm.

View

Show abstract

Reed-Solomon Codes for Satellite Communications

Article

  * Jul 2009

  * Yongmei Liu
  * Yong Guan
  * Jie Zhang
  * Yan Zhang

In the fields of mobile phone and satellite communications, the quality of data transmission is required highly. In view of the hard space
environment of high radiation for satellite, the hardening of anti-radiation must be considered during satellite communications for avoiding
the phenomenon which influences communication or error, such as the SEU. Response to the request of the Consultative committee for Space
Data Systems (CCSDS) which adopts the approach of Reed-Solomon channel coding which has a strong ability of signal error correction, the
encoding form of RS (255,223) codes is analyzed and the error-correcting capabilities of RS (255,223) is simulated. Experimental results
show that RS (255,223) code can correct the 16 error characters synchronously.

View

Show abstract

Research on key technology of small satellite communication system

  * Jan 2012

  * Li Wenna

LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing University of Aeronautics and Astronautics, 2012.

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio

  * Jan 1961
  * 71-79

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio[J].Journal of Space Electronics &
Telemetry, 1961, SET-7(3): 71-79.

Radio and Television Information

  * Jan 2010
  * 87-91

  * Ning Haibin

Ning Haibin. Radio and Television Information, 2010(6): 87-91. Proceedings of the 2023 International Conference on Mechatronics and Smart
Systems DOI: 10.54254/2755-2721/12/20230355

Development of link budget software package for high-orbit satellite communication system

  * Jan 2012
  * 65-68

  * Meng
  * Wang Hui
  * Jianfeng
  * Yachong Xu

MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for high-orbit satellite communication system[J].Digital
Communication World, 2012(7): 65-68.

Soft-decision Viterbi decoding with diversity combining for multi-beam mobile satellite communication systems

  * Feb 1995
  * IEEE J SEL AREA COMM
  * 285-290

  * T Sakai
  * K Kobayashi
  * S Kubota
  * M Morikura
  * S Kato

T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding with diversity combining for multi-beam mobile
satellite communication systems," in IEEE Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi
10.1109/49.345872.

ResearchGate has not been able to resolve any citations for this publication.

Convolutionally coded Wideband Code Division Multiple Access in 6G LEO Satellite Communication System

Conference Paper

Full-text available

  * Nov 2022

  * Hani Attar
  * Eman S. Abass
  * Mohammad Al-Nairat
  * Ayat Alrosan

View

Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe Weather Conditions

Conference Paper

  * Jul 2020

  * Ramy Samy
  * Ashraf Mahran

View

Performance of an indoor optical wireless communication system employing convolutional encoding

Conference Paper

  * Dec 2012

  * Yeon-Mo Yang
  * Soeun Kim
  * Chung Ghiu Lee

The optical wireless communication attracts much attention as an option for the indoor mobile communication technology. It utilizes the
optical transmitter as a carrier source and photodiodes in the transmitted wavelength range as a signal detector. An indoor optical wireless
communication system using convolutional coding is demonstrated by computer simulation. The data stream is coded into a convolutional code
and then modulates the light from a optical transmitter. In this paper, we consider the convolutional encoding with k=1, n=2, K=3. In the
receiver, a photodiode senses the optical signals transmitted from the optical transmitter and the received electrical signal is amplified.
And then, the digital data is decoded. The simulation results show that the BER performance is improved by the convolutional
encoding/decoding algorithm. The soft decision algorithm provides the BER improvement of approximately 2 dB compared to the hard decision
algorithm.

View

Show abstract

Reed-Solomon Codes for Satellite Communications

Article

  * Jul 2009

  * Yongmei Liu
  * Yong Guan
  * Jie Zhang
  * Yan Zhang

In the fields of mobile phone and satellite communications, the quality of data transmission is required highly. In view of the hard space
environment of high radiation for satellite, the hardening of anti-radiation must be considered during satellite communications for avoiding
the phenomenon which influences communication or error, such as the SEU. Response to the request of the Consultative committee for Space
Data Systems (CCSDS) which adopts the approach of Reed-Solomon channel coding which has a strong ability of signal error correction, the
encoding form of RS (255,223) codes is analyzed and the error-correcting capabilities of RS (255,223) is simulated. Experimental results
show that RS (255,223) code can correct the 16 error characters synchronously.

View

Show abstract

Research on key technology of small satellite communication system

  * Jan 2012

  * Li Wenna

LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing University of Aeronautics and Astronautics, 2012.

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio

  * Jan 1961
  * 71-79

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio[J].Journal of Space Electronics &
Telemetry, 1961, SET-7(3): 71-79.

Radio and Television Information

  * Jan 2010
  * 87-91

  * Ning Haibin

Ning Haibin. Radio and Television Information, 2010(6): 87-91. Proceedings of the 2023 International Conference on Mechatronics and Smart
Systems DOI: 10.54254/2755-2721/12/20230355

Development of link budget software package for high-orbit satellite communication system

  * Jan 2012
  * 65-68

  * Meng
  * Wang Hui
  * Jianfeng
  * Yachong Xu

MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for high-orbit satellite communication system[J].Digital
Communication World, 2012(7): 65-68.

Soft-decision Viterbi decoding with diversity combining for multi-beam mobile satellite communication systems

  * Feb 1995
  * IEEE J SEL AREA COMM
  * 285-290

  * T Sakai
  * K Kobayashi
  * S Kubota
  * M Morikura
  * S Kato

T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding with diversity combining for multi-beam mobile
satellite communication systems," in IEEE Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi
10.1109/49.345872.

ResearchGate has not been able to resolve any citations for this publication.

Convolutionally coded Wideband Code Division Multiple Access in 6G LEO Satellite Communication System

Conference Paper

Full-text available

  * Nov 2022

  * Hani Attar
  * Eman S. Abass
  * Mohammad Al-Nairat
  * Ayat Alrosan

View

Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe Weather Conditions

Conference Paper

  * Jul 2020

  * Ramy Samy
  * Ashraf Mahran

View

Performance of an indoor optical wireless communication system employing convolutional encoding

Conference Paper

  * Dec 2012

  * Yeon-Mo Yang
  * Soeun Kim
  * Chung Ghiu Lee

The optical wireless communication attracts much attention as an option for the indoor mobile communication technology. It utilizes the
optical transmitter as a carrier source and photodiodes in the transmitted wavelength range as a signal detector. An indoor optical wireless
communication system using convolutional coding is demonstrated by computer simulation. The data stream is coded into a convolutional code
and then modulates the light from a optical transmitter. In this paper, we consider the convolutional encoding with k=1, n=2, K=3. In the
receiver, a photodiode senses the optical signals transmitted from the optical transmitter and the received electrical signal is amplified.
And then, the digital data is decoded. The simulation results show that the BER performance is improved by the convolutional
encoding/decoding algorithm. The soft decision algorithm provides the BER improvement of approximately 2 dB compared to the hard decision
algorithm.

View

Show abstract

Reed-Solomon Codes for Satellite Communications

Article

  * Jul 2009

  * Yongmei Liu
  * Yong Guan
  * Jie Zhang
  * Yan Zhang

In the fields of mobile phone and satellite communications, the quality of data transmission is required highly. In view of the hard space
environment of high radiation for satellite, the hardening of anti-radiation must be considered during satellite communications for avoiding
the phenomenon which influences communication or error, such as the SEU. Response to the request of the Consultative committee for Space
Data Systems (CCSDS) which adopts the approach of Reed-Solomon channel coding which has a strong ability of signal error correction, the
encoding form of RS (255,223) codes is analyzed and the error-correcting capabilities of RS (255,223) is simulated. Experimental results
show that RS (255,223) code can correct the 16 error characters synchronously.

View

Show abstract

Research on key technology of small satellite communication system

  * Jan 2012

  * Li Wenna

LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing University of Aeronautics and Astronautics, 2012.

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio

  * Jan 1961
  * 71-79

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio[J].Journal of Space Electronics &
Telemetry, 1961, SET-7(3): 71-79.

Radio and Television Information

  * Jan 2010
  * 87-91

  * Ning Haibin

Ning Haibin. Radio and Television Information, 2010(6): 87-91. Proceedings of the 2023 International Conference on Mechatronics and Smart
Systems DOI: 10.54254/2755-2721/12/20230355

Development of link budget software package for high-orbit satellite communication system

  * Jan 2012
  * 65-68

  * Meng
  * Wang Hui
  * Jianfeng
  * Yachong Xu

MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for high-orbit satellite communication system[J].Digital
Communication World, 2012(7): 65-68.

Soft-decision Viterbi decoding with diversity combining for multi-beam mobile satellite communication systems

  * Feb 1995
  * IEEE J SEL AREA COMM
  * 285-290

  * T Sakai
  * K Kobayashi
  * S Kubota
  * M Morikura
  * S Kato

T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding with diversity combining for multi-beam mobile
satellite communication systems," in IEEE Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi
10.1109/49.345872.

ResearchGate has not been able to resolve any citations for this publication.

ResearchGate has not been able to resolve any citations for this publication.

ResearchGate has not been able to resolve any citations for this publication.

ResearchGate has not been able to resolve any citations for this publication.

ResearchGate has not been able to resolve any citations for this publication.

Convolutionally coded Wideband Code Division Multiple Access in 6G LEO Satellite Communication System

Conference Paper

Full-text available

  * Nov 2022

  * Hani Attar
  * Eman S. Abass
  * Mohammad Al-Nairat
  * Ayat Alrosan

View

Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe Weather Conditions

Conference Paper

  * Jul 2020

  * Ramy Samy
  * Ashraf Mahran

View

Performance of an indoor optical wireless communication system employing convolutional encoding

Conference Paper

  * Dec 2012

  * Yeon-Mo Yang
  * Soeun Kim
  * Chung Ghiu Lee

The optical wireless communication attracts much attention as an option for the indoor mobile communication technology. It utilizes the
optical transmitter as a carrier source and photodiodes in the transmitted wavelength range as a signal detector. An indoor optical wireless
communication system using convolutional coding is demonstrated by computer simulation. The data stream is coded into a convolutional code
and then modulates the light from a optical transmitter. In this paper, we consider the convolutional encoding with k=1, n=2, K=3. In the
receiver, a photodiode senses the optical signals transmitted from the optical transmitter and the received electrical signal is amplified.
And then, the digital data is decoded. The simulation results show that the BER performance is improved by the convolutional
encoding/decoding algorithm. The soft decision algorithm provides the BER improvement of approximately 2 dB compared to the hard decision
algorithm.

View

Show abstract

Reed-Solomon Codes for Satellite Communications

Article

  * Jul 2009

  * Yongmei Liu
  * Yong Guan
  * Jie Zhang
  * Yan Zhang

In the fields of mobile phone and satellite communications, the quality of data transmission is required highly. In view of the hard space
environment of high radiation for satellite, the hardening of anti-radiation must be considered during satellite communications for avoiding
the phenomenon which influences communication or error, such as the SEU. Response to the request of the Consultative committee for Space
Data Systems (CCSDS) which adopts the approach of Reed-Solomon channel coding which has a strong ability of signal error correction, the
encoding form of RS (255,223) codes is analyzed and the error-correcting capabilities of RS (255,223) is simulated. Experimental results
show that RS (255,223) code can correct the 16 error characters synchronously.

View

Show abstract

Research on key technology of small satellite communication system

  * Jan 2012

  * Li Wenna

LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing University of Aeronautics and Astronautics, 2012.

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio

  * Jan 1961
  * 71-79

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio[J].Journal of Space Electronics &
Telemetry, 1961, SET-7(3): 71-79.

Radio and Television Information

  * Jan 2010
  * 87-91

  * Ning Haibin

Ning Haibin. Radio and Television Information, 2010(6): 87-91. Proceedings of the 2023 International Conference on Mechatronics and Smart
Systems DOI: 10.54254/2755-2721/12/20230355

Development of link budget software package for high-orbit satellite communication system

  * Jan 2012
  * 65-68

  * Meng
  * Wang Hui
  * Jianfeng
  * Yachong Xu

MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for high-orbit satellite communication system[J].Digital
Communication World, 2012(7): 65-68.

Soft-decision Viterbi decoding with diversity combining for multi-beam mobile satellite communication systems

  * Feb 1995
  * IEEE J SEL AREA COMM
  * 285-290

  * T Sakai
  * K Kobayashi
  * S Kubota
  * M Morikura
  * S Kato

T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding with diversity combining for multi-beam mobile
satellite communication systems," in IEEE Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi
10.1109/49.345872.

Convolutionally coded Wideband Code Division Multiple Access in 6G LEO Satellite Communication System

Conference Paper

Full-text available

  * Nov 2022

  * Hani Attar
  * Eman S. Abass
  * Mohammad Al-Nairat
  * Ayat Alrosan

View

Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe Weather Conditions

Conference Paper

  * Jul 2020

  * Ramy Samy
  * Ashraf Mahran

View

Performance of an indoor optical wireless communication system employing convolutional encoding

Conference Paper

  * Dec 2012

  * Yeon-Mo Yang
  * Soeun Kim
  * Chung Ghiu Lee

The optical wireless communication attracts much attention as an option for the indoor mobile communication technology. It utilizes the
optical transmitter as a carrier source and photodiodes in the transmitted wavelength range as a signal detector. An indoor optical wireless
communication system using convolutional coding is demonstrated by computer simulation. The data stream is coded into a convolutional code
and then modulates the light from a optical transmitter. In this paper, we consider the convolutional encoding with k=1, n=2, K=3. In the
receiver, a photodiode senses the optical signals transmitted from the optical transmitter and the received electrical signal is amplified.
And then, the digital data is decoded. The simulation results show that the BER performance is improved by the convolutional
encoding/decoding algorithm. The soft decision algorithm provides the BER improvement of approximately 2 dB compared to the hard decision
algorithm.

View

Show abstract

Reed-Solomon Codes for Satellite Communications

Article

  * Jul 2009

  * Yongmei Liu
  * Yong Guan
  * Jie Zhang
  * Yan Zhang

In the fields of mobile phone and satellite communications, the quality of data transmission is required highly. In view of the hard space
environment of high radiation for satellite, the hardening of anti-radiation must be considered during satellite communications for avoiding
the phenomenon which influences communication or error, such as the SEU. Response to the request of the Consultative committee for Space
Data Systems (CCSDS) which adopts the approach of Reed-Solomon channel coding which has a strong ability of signal error correction, the
encoding form of RS (255,223) codes is analyzed and the error-correcting capabilities of RS (255,223) is simulated. Experimental results
show that RS (255,223) code can correct the 16 error characters synchronously.

View

Show abstract

Research on key technology of small satellite communication system

  * Jan 2012

  * Li Wenna

LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing University of Aeronautics and Astronautics, 2012.

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio

  * Jan 1961
  * 71-79

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio[J].Journal of Space Electronics &
Telemetry, 1961, SET-7(3): 71-79.

Radio and Television Information

  * Jan 2010
  * 87-91

  * Ning Haibin

Ning Haibin. Radio and Television Information, 2010(6): 87-91. Proceedings of the 2023 International Conference on Mechatronics and Smart
Systems DOI: 10.54254/2755-2721/12/20230355

Development of link budget software package for high-orbit satellite communication system

  * Jan 2012
  * 65-68

  * Meng
  * Wang Hui
  * Jianfeng
  * Yachong Xu

MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for high-orbit satellite communication system[J].Digital
Communication World, 2012(7): 65-68.

Soft-decision Viterbi decoding with diversity combining for multi-beam mobile satellite communication systems

  * Feb 1995
  * IEEE J SEL AREA COMM
  * 285-290

  * T Sakai
  * K Kobayashi
  * S Kubota
  * M Morikura
  * S Kato

T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding with diversity combining for multi-beam mobile
satellite communication systems," in IEEE Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi
10.1109/49.345872.

Convolutionally coded Wideband Code Division Multiple Access in 6G LEO Satellite Communication System

Conference Paper

Full-text available

  * Nov 2022

  * Hani Attar
  * Eman S. Abass
  * Mohammad Al-Nairat
  * Ayat Alrosan

View

Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe Weather Conditions

Conference Paper

  * Jul 2020

  * Ramy Samy
  * Ashraf Mahran

View

Performance of an indoor optical wireless communication system employing convolutional encoding

Conference Paper

  * Dec 2012

  * Yeon-Mo Yang
  * Soeun Kim
  * Chung Ghiu Lee

The optical wireless communication attracts much attention as an option for the indoor mobile communication technology. It utilizes the
optical transmitter as a carrier source and photodiodes in the transmitted wavelength range as a signal detector. An indoor optical wireless
communication system using convolutional coding is demonstrated by computer simulation. The data stream is coded into a convolutional code
and then modulates the light from a optical transmitter. In this paper, we consider the convolutional encoding with k=1, n=2, K=3. In the
receiver, a photodiode senses the optical signals transmitted from the optical transmitter and the received electrical signal is amplified.
And then, the digital data is decoded. The simulation results show that the BER performance is improved by the convolutional
encoding/decoding algorithm. The soft decision algorithm provides the BER improvement of approximately 2 dB compared to the hard decision
algorithm.

View

Show abstract

Reed-Solomon Codes for Satellite Communications

Article

  * Jul 2009

  * Yongmei Liu
  * Yong Guan
  * Jie Zhang
  * Yan Zhang

In the fields of mobile phone and satellite communications, the quality of data transmission is required highly. In view of the hard space
environment of high radiation for satellite, the hardening of anti-radiation must be considered during satellite communications for avoiding
the phenomenon which influences communication or error, such as the SEU. Response to the request of the Consultative committee for Space
Data Systems (CCSDS) which adopts the approach of Reed-Solomon channel coding which has a strong ability of signal error correction, the
encoding form of RS (255,223) codes is analyzed and the error-correcting capabilities of RS (255,223) is simulated. Experimental results
show that RS (255,223) code can correct the 16 error characters synchronously.

View

Show abstract

Research on key technology of small satellite communication system

  * Jan 2012

  * Li Wenna

LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing University of Aeronautics and Astronautics, 2012.

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio

  * Jan 1961
  * 71-79

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio[J].Journal of Space Electronics &
Telemetry, 1961, SET-7(3): 71-79.

Radio and Television Information

  * Jan 2010
  * 87-91

  * Ning Haibin

Ning Haibin. Radio and Television Information, 2010(6): 87-91. Proceedings of the 2023 International Conference on Mechatronics and Smart
Systems DOI: 10.54254/2755-2721/12/20230355

Development of link budget software package for high-orbit satellite communication system

  * Jan 2012
  * 65-68

  * Meng
  * Wang Hui
  * Jianfeng
  * Yachong Xu

MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for high-orbit satellite communication system[J].Digital
Communication World, 2012(7): 65-68.

Soft-decision Viterbi decoding with diversity combining for multi-beam mobile satellite communication systems

  * Feb 1995
  * IEEE J SEL AREA COMM
  * 285-290

  * T Sakai
  * K Kobayashi
  * S Kubota
  * M Morikura
  * S Kato

T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding with diversity combining for multi-beam mobile
satellite communication systems," in IEEE Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi
10.1109/49.345872.

Convolutionally coded Wideband Code Division Multiple Access in 6G LEO Satellite Communication System

Conference Paper

Full-text available

  * Nov 2022

  * Hani Attar
  * Eman S. Abass
  * Mohammad Al-Nairat
  * Ayat Alrosan

View

Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe Weather Conditions

Conference Paper

  * Jul 2020

  * Ramy Samy
  * Ashraf Mahran

View

Performance of an indoor optical wireless communication system employing convolutional encoding

Conference Paper

  * Dec 2012

  * Yeon-Mo Yang
  * Soeun Kim
  * Chung Ghiu Lee

The optical wireless communication attracts much attention as an option for the indoor mobile communication technology. It utilizes the
optical transmitter as a carrier source and photodiodes in the transmitted wavelength range as a signal detector. An indoor optical wireless
communication system using convolutional coding is demonstrated by computer simulation. The data stream is coded into a convolutional code
and then modulates the light from a optical transmitter. In this paper, we consider the convolutional encoding with k=1, n=2, K=3. In the
receiver, a photodiode senses the optical signals transmitted from the optical transmitter and the received electrical signal is amplified.
And then, the digital data is decoded. The simulation results show that the BER performance is improved by the convolutional
encoding/decoding algorithm. The soft decision algorithm provides the BER improvement of approximately 2 dB compared to the hard decision
algorithm.

View

Show abstract

Reed-Solomon Codes for Satellite Communications

Article

  * Jul 2009

  * Yongmei Liu
  * Yong Guan
  * Jie Zhang
  * Yan Zhang

In the fields of mobile phone and satellite communications, the quality of data transmission is required highly. In view of the hard space
environment of high radiation for satellite, the hardening of anti-radiation must be considered during satellite communications for avoiding
the phenomenon which influences communication or error, such as the SEU. Response to the request of the Consultative committee for Space
Data Systems (CCSDS) which adopts the approach of Reed-Solomon channel coding which has a strong ability of signal error correction, the
encoding form of RS (255,223) codes is analyzed and the error-correcting capabilities of RS (255,223) is simulated. Experimental results
show that RS (255,223) code can correct the 16 error characters synchronously.

View

Show abstract

Research on key technology of small satellite communication system

  * Jan 2012

  * Li Wenna

LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing University of Aeronautics and Astronautics, 2012.

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio

  * Jan 1961
  * 71-79

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio[J].Journal of Space Electronics &
Telemetry, 1961, SET-7(3): 71-79.

Radio and Television Information

  * Jan 2010
  * 87-91

  * Ning Haibin

Ning Haibin. Radio and Television Information, 2010(6): 87-91. Proceedings of the 2023 International Conference on Mechatronics and Smart
Systems DOI: 10.54254/2755-2721/12/20230355

Development of link budget software package for high-orbit satellite communication system

  * Jan 2012
  * 65-68

  * Meng
  * Wang Hui
  * Jianfeng
  * Yachong Xu

MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for high-orbit satellite communication system[J].Digital
Communication World, 2012(7): 65-68.

Soft-decision Viterbi decoding with diversity combining for multi-beam mobile satellite communication systems

  * Feb 1995
  * IEEE J SEL AREA COMM
  * 285-290

  * T Sakai
  * K Kobayashi
  * S Kubota
  * M Morikura
  * S Kato

T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding with diversity combining for multi-beam mobile
satellite communication systems," in IEEE Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi
10.1109/49.345872.

Convolutionally coded Wideband Code Division Multiple Access in 6G LEO Satellite Communication System

Conference Paper

Full-text available

  * Nov 2022

  * Hani Attar
  * Eman S. Abass
  * Mohammad Al-Nairat
  * Ayat Alrosan

View

Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe Weather Conditions

Conference Paper

  * Jul 2020

  * Ramy Samy
  * Ashraf Mahran

View

Performance of an indoor optical wireless communication system employing convolutional encoding

Conference Paper

  * Dec 2012

  * Yeon-Mo Yang
  * Soeun Kim
  * Chung Ghiu Lee

The optical wireless communication attracts much attention as an option for the indoor mobile communication technology. It utilizes the
optical transmitter as a carrier source and photodiodes in the transmitted wavelength range as a signal detector. An indoor optical wireless
communication system using convolutional coding is demonstrated by computer simulation. The data stream is coded into a convolutional code
and then modulates the light from a optical transmitter. In this paper, we consider the convolutional encoding with k=1, n=2, K=3. In the
receiver, a photodiode senses the optical signals transmitted from the optical transmitter and the received electrical signal is amplified.
And then, the digital data is decoded. The simulation results show that the BER performance is improved by the convolutional
encoding/decoding algorithm. The soft decision algorithm provides the BER improvement of approximately 2 dB compared to the hard decision
algorithm.

View

Show abstract

Reed-Solomon Codes for Satellite Communications

Article

  * Jul 2009

  * Yongmei Liu
  * Yong Guan
  * Jie Zhang
  * Yan Zhang

In the fields of mobile phone and satellite communications, the quality of data transmission is required highly. In view of the hard space
environment of high radiation for satellite, the hardening of anti-radiation must be considered during satellite communications for avoiding
the phenomenon which influences communication or error, such as the SEU. Response to the request of the Consultative committee for Space
Data Systems (CCSDS) which adopts the approach of Reed-Solomon channel coding which has a strong ability of signal error correction, the
encoding form of RS (255,223) codes is analyzed and the error-correcting capabilities of RS (255,223) is simulated. Experimental results
show that RS (255,223) code can correct the 16 error characters synchronously.

View

Show abstract

Research on key technology of small satellite communication system

  * Jan 2012

  * Li Wenna

LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing University of Aeronautics and Astronautics, 2012.

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio

  * Jan 1961
  * 71-79

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio[J].Journal of Space Electronics &
Telemetry, 1961, SET-7(3): 71-79.

Radio and Television Information

  * Jan 2010
  * 87-91

  * Ning Haibin

Ning Haibin. Radio and Television Information, 2010(6): 87-91. Proceedings of the 2023 International Conference on Mechatronics and Smart
Systems DOI: 10.54254/2755-2721/12/20230355

Development of link budget software package for high-orbit satellite communication system

  * Jan 2012
  * 65-68

  * Meng
  * Wang Hui
  * Jianfeng
  * Yachong Xu

MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for high-orbit satellite communication system[J].Digital
Communication World, 2012(7): 65-68.

Soft-decision Viterbi decoding with diversity combining for multi-beam mobile satellite communication systems

  * Feb 1995
  * IEEE J SEL AREA COMM
  * 285-290

  * T Sakai
  * K Kobayashi
  * S Kubota
  * M Morikura
  * S Kato

T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding with diversity combining for multi-beam mobile
satellite communication systems," in IEEE Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi
10.1109/49.345872.

Convolutionally coded Wideband Code Division Multiple Access in 6G LEO Satellite Communication System

Conference Paper

Full-text available

  * Nov 2022

  * Hani Attar
  * Eman S. Abass
  * Mohammad Al-Nairat
  * Ayat Alrosan

View

Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe Weather Conditions

Conference Paper

  * Jul 2020

  * Ramy Samy
  * Ashraf Mahran

View

Performance of an indoor optical wireless communication system employing convolutional encoding

Conference Paper

  * Dec 2012

  * Yeon-Mo Yang
  * Soeun Kim
  * Chung Ghiu Lee

The optical wireless communication attracts much attention as an option for the indoor mobile communication technology. It utilizes the
optical transmitter as a carrier source and photodiodes in the transmitted wavelength range as a signal detector. An indoor optical wireless
communication system using convolutional coding is demonstrated by computer simulation. The data stream is coded into a convolutional code
and then modulates the light from a optical transmitter. In this paper, we consider the convolutional encoding with k=1, n=2, K=3. In the
receiver, a photodiode senses the optical signals transmitted from the optical transmitter and the received electrical signal is amplified.
And then, the digital data is decoded. The simulation results show that the BER performance is improved by the convolutional
encoding/decoding algorithm. The soft decision algorithm provides the BER improvement of approximately 2 dB compared to the hard decision
algorithm.

View

Show abstract

Reed-Solomon Codes for Satellite Communications

Article

  * Jul 2009

  * Yongmei Liu
  * Yong Guan
  * Jie Zhang
  * Yan Zhang

In the fields of mobile phone and satellite communications, the quality of data transmission is required highly. In view of the hard space
environment of high radiation for satellite, the hardening of anti-radiation must be considered during satellite communications for avoiding
the phenomenon which influences communication or error, such as the SEU. Response to the request of the Consultative committee for Space
Data Systems (CCSDS) which adopts the approach of Reed-Solomon channel coding which has a strong ability of signal error correction, the
encoding form of RS (255,223) codes is analyzed and the error-correcting capabilities of RS (255,223) is simulated. Experimental results
show that RS (255,223) code can correct the 16 error characters synchronously.

View

Show abstract

Research on key technology of small satellite communication system

  * Jan 2012

  * Li Wenna

LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing University of Aeronautics and Astronautics, 2012.

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio

  * Jan 1961
  * 71-79

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio[J].Journal of Space Electronics &
Telemetry, 1961, SET-7(3): 71-79.

Radio and Television Information

  * Jan 2010
  * 87-91

  * Ning Haibin

Ning Haibin. Radio and Television Information, 2010(6): 87-91. Proceedings of the 2023 International Conference on Mechatronics and Smart
Systems DOI: 10.54254/2755-2721/12/20230355

Development of link budget software package for high-orbit satellite communication system

  * Jan 2012
  * 65-68

  * Meng
  * Wang Hui
  * Jianfeng
  * Yachong Xu

MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for high-orbit satellite communication system[J].Digital
Communication World, 2012(7): 65-68.

Soft-decision Viterbi decoding with diversity combining for multi-beam mobile satellite communication systems

  * Feb 1995
  * IEEE J SEL AREA COMM
  * 285-290

  * T Sakai
  * K Kobayashi
  * S Kubota
  * M Morikura
  * S Kato

T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding with diversity combining for multi-beam mobile
satellite communication systems," in IEEE Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi
10.1109/49.345872.

Convolutionally coded Wideband Code Division Multiple Access in 6G LEO Satellite Communication System

Conference Paper

Full-text available

  * Nov 2022

  * Hani Attar
  * Eman S. Abass
  * Mohammad Al-Nairat
  * Ayat Alrosan

View

Convolutionally coded Wideband Code Division Multiple Access in 6G LEO Satellite Communication System

Conference Paper

Full-text available

  * Nov 2022

  * Hani Attar
  * Eman S. Abass
  * Mohammad Al-Nairat
  * Ayat Alrosan

View

Convolutionally coded Wideband Code Division Multiple Access in 6G LEO Satellite Communication System

Conference Paper

Full-text available

  * Nov 2022

  * Hani Attar
  * Eman S. Abass
  * Mohammad Al-Nairat
  * Ayat Alrosan

View

Convolutionally coded Wideband Code Division Multiple Access in 6G LEO Satellite Communication System

Conference Paper

Full-text available

  * Nov 2022

  * Hani Attar
  * Eman S. Abass
  * Mohammad Al-Nairat
  * Ayat Alrosan

View

Convolutionally coded Wideband Code Division Multiple Access in 6G LEO Satellite Communication System

Conference Paper

Full-text available

  * Nov 2022

  * Hani Attar
  * Eman S. Abass
  * Mohammad Al-Nairat
  * Ayat Alrosan

View

Convolutionally coded Wideband Code Division Multiple Access in 6G LEO Satellite Communication System

Conference Paper

Full-text available

  * Nov 2022

  * Hani Attar
  * Eman S. Abass
  * Mohammad Al-Nairat
  * Ayat Alrosan

View

Convolutionally coded Wideband Code Division Multiple Access in 6G LEO Satellite Communication System

Conference Paper

Full-text available

  * Nov 2022

  * Hani Attar
  * Eman S. Abass
  * Mohammad Al-Nairat
  * Ayat Alrosan

Convolutionally coded Wideband Code Division Multiple Access in 6G LEO Satellite Communication System

Conference Paper

Full-text available

  * Nov 2022

  * Hani Attar
  * Eman S. Abass
  * Mohammad Al-Nairat
  * Ayat Alrosan

Convolutionally coded Wideband Code Division Multiple Access in 6G LEO Satellite Communication System

Convolutionally coded Wideband Code Division Multiple Access in 6G LEO Satellite Communication System

Conference Paper

Full-text available

  * Nov 2022

Conference Paper

Full-text available

  * Nov 2022

Conference Paper

Full-text available

  * Nov 2022

  * Hani Attar
  * Eman S. Abass
  * Mohammad Al-Nairat
  * Ayat Alrosan

View

View

View

View

View

View

Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe Weather Conditions

Conference Paper

  * Jul 2020

  * Ramy Samy
  * Ashraf Mahran

View

Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe Weather Conditions

Conference Paper

  * Jul 2020

  * Ramy Samy
  * Ashraf Mahran

View

Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe Weather Conditions

Conference Paper

  * Jul 2020

  * Ramy Samy
  * Ashraf Mahran

View

Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe Weather Conditions

Conference Paper

  * Jul 2020

  * Ramy Samy
  * Ashraf Mahran

View

Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe Weather Conditions

Conference Paper

  * Jul 2020

  * Ramy Samy
  * Ashraf Mahran

View

Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe Weather Conditions

Conference Paper

  * Jul 2020

  * Ramy Samy
  * Ashraf Mahran

View

Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe Weather Conditions

Conference Paper

  * Jul 2020

  * Ramy Samy
  * Ashraf Mahran

Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe Weather Conditions

Conference Paper

  * Jul 2020

  * Ramy Samy
  * Ashraf Mahran

Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe Weather Conditions

Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe Weather Conditions

Conference Paper

  * Jul 2020

Conference Paper

  * Jul 2020

Conference Paper

  * Jul 2020

  * Ramy Samy
  * Ashraf Mahran

View

View

View

View

View

View

Performance of an indoor optical wireless communication system employing convolutional encoding

Conference Paper

  * Dec 2012

  * Yeon-Mo Yang
  * Soeun Kim
  * Chung Ghiu Lee

The optical wireless communication attracts much attention as an option for the indoor mobile communication technology. It utilizes the
optical transmitter as a carrier source and photodiodes in the transmitted wavelength range as a signal detector. An indoor optical wireless
communication system using convolutional coding is demonstrated by computer simulation. The data stream is coded into a convolutional code
and then modulates the light from a optical transmitter. In this paper, we consider the convolutional encoding with k=1, n=2, K=3. In the
receiver, a photodiode senses the optical signals transmitted from the optical transmitter and the received electrical signal is amplified.
And then, the digital data is decoded. The simulation results show that the BER performance is improved by the convolutional
encoding/decoding algorithm. The soft decision algorithm provides the BER improvement of approximately 2 dB compared to the hard decision
algorithm.

View

Show abstract

Performance of an indoor optical wireless communication system employing convolutional encoding

Conference Paper

  * Dec 2012

  * Yeon-Mo Yang
  * Soeun Kim
  * Chung Ghiu Lee

The optical wireless communication attracts much attention as an option for the indoor mobile communication technology. It utilizes the
optical transmitter as a carrier source and photodiodes in the transmitted wavelength range as a signal detector. An indoor optical wireless
communication system using convolutional coding is demonstrated by computer simulation. The data stream is coded into a convolutional code
and then modulates the light from a optical transmitter. In this paper, we consider the convolutional encoding with k=1, n=2, K=3. In the
receiver, a photodiode senses the optical signals transmitted from the optical transmitter and the received electrical signal is amplified.
And then, the digital data is decoded. The simulation results show that the BER performance is improved by the convolutional
encoding/decoding algorithm. The soft decision algorithm provides the BER improvement of approximately 2 dB compared to the hard decision
algorithm.

View

Show abstract

Performance of an indoor optical wireless communication system employing convolutional encoding

Conference Paper

  * Dec 2012

  * Yeon-Mo Yang
  * Soeun Kim
  * Chung Ghiu Lee

The optical wireless communication attracts much attention as an option for the indoor mobile communication technology. It utilizes the
optical transmitter as a carrier source and photodiodes in the transmitted wavelength range as a signal detector. An indoor optical wireless
communication system using convolutional coding is demonstrated by computer simulation. The data stream is coded into a convolutional code
and then modulates the light from a optical transmitter. In this paper, we consider the convolutional encoding with k=1, n=2, K=3. In the
receiver, a photodiode senses the optical signals transmitted from the optical transmitter and the received electrical signal is amplified.
And then, the digital data is decoded. The simulation results show that the BER performance is improved by the convolutional
encoding/decoding algorithm. The soft decision algorithm provides the BER improvement of approximately 2 dB compared to the hard decision
algorithm.

View

Show abstract

Performance of an indoor optical wireless communication system employing convolutional encoding

Conference Paper

  * Dec 2012

  * Yeon-Mo Yang
  * Soeun Kim
  * Chung Ghiu Lee

The optical wireless communication attracts much attention as an option for the indoor mobile communication technology. It utilizes the
optical transmitter as a carrier source and photodiodes in the transmitted wavelength range as a signal detector. An indoor optical wireless
communication system using convolutional coding is demonstrated by computer simulation. The data stream is coded into a convolutional code
and then modulates the light from a optical transmitter. In this paper, we consider the convolutional encoding with k=1, n=2, K=3. In the
receiver, a photodiode senses the optical signals transmitted from the optical transmitter and the received electrical signal is amplified.
And then, the digital data is decoded. The simulation results show that the BER performance is improved by the convolutional
encoding/decoding algorithm. The soft decision algorithm provides the BER improvement of approximately 2 dB compared to the hard decision
algorithm.

View

Show abstract

Performance of an indoor optical wireless communication system employing convolutional encoding

Conference Paper

  * Dec 2012

  * Yeon-Mo Yang
  * Soeun Kim
  * Chung Ghiu Lee

The optical wireless communication attracts much attention as an option for the indoor mobile communication technology. It utilizes the
optical transmitter as a carrier source and photodiodes in the transmitted wavelength range as a signal detector. An indoor optical wireless
communication system using convolutional coding is demonstrated by computer simulation. The data stream is coded into a convolutional code
and then modulates the light from a optical transmitter. In this paper, we consider the convolutional encoding with k=1, n=2, K=3. In the
receiver, a photodiode senses the optical signals transmitted from the optical transmitter and the received electrical signal is amplified.
And then, the digital data is decoded. The simulation results show that the BER performance is improved by the convolutional
encoding/decoding algorithm. The soft decision algorithm provides the BER improvement of approximately 2 dB compared to the hard decision
algorithm.

View

Show abstract

Performance of an indoor optical wireless communication system employing convolutional encoding

Conference Paper

  * Dec 2012

  * Yeon-Mo Yang
  * Soeun Kim
  * Chung Ghiu Lee

The optical wireless communication attracts much attention as an option for the indoor mobile communication technology. It utilizes the
optical transmitter as a carrier source and photodiodes in the transmitted wavelength range as a signal detector. An indoor optical wireless
communication system using convolutional coding is demonstrated by computer simulation. The data stream is coded into a convolutional code
and then modulates the light from a optical transmitter. In this paper, we consider the convolutional encoding with k=1, n=2, K=3. In the
receiver, a photodiode senses the optical signals transmitted from the optical transmitter and the received electrical signal is amplified.
And then, the digital data is decoded. The simulation results show that the BER performance is improved by the convolutional
encoding/decoding algorithm. The soft decision algorithm provides the BER improvement of approximately 2 dB compared to the hard decision
algorithm.

View

Show abstract

Performance of an indoor optical wireless communication system employing convolutional encoding

Conference Paper

  * Dec 2012

  * Yeon-Mo Yang
  * Soeun Kim
  * Chung Ghiu Lee

The optical wireless communication attracts much attention as an option for the indoor mobile communication technology. It utilizes the
optical transmitter as a carrier source and photodiodes in the transmitted wavelength range as a signal detector. An indoor optical wireless
communication system using convolutional coding is demonstrated by computer simulation. The data stream is coded into a convolutional code
and then modulates the light from a optical transmitter. In this paper, we consider the convolutional encoding with k=1, n=2, K=3. In the
receiver, a photodiode senses the optical signals transmitted from the optical transmitter and the received electrical signal is amplified.
And then, the digital data is decoded. The simulation results show that the BER performance is improved by the convolutional
encoding/decoding algorithm. The soft decision algorithm provides the BER improvement of approximately 2 dB compared to the hard decision
algorithm.

Performance of an indoor optical wireless communication system employing convolutional encoding

Conference Paper

  * Dec 2012

  * Yeon-Mo Yang
  * Soeun Kim
  * Chung Ghiu Lee

The optical wireless communication attracts much attention as an option for the indoor mobile communication technology. It utilizes the
optical transmitter as a carrier source and photodiodes in the transmitted wavelength range as a signal detector. An indoor optical wireless
communication system using convolutional coding is demonstrated by computer simulation. The data stream is coded into a convolutional code
and then modulates the light from a optical transmitter. In this paper, we consider the convolutional encoding with k=1, n=2, K=3. In the
receiver, a photodiode senses the optical signals transmitted from the optical transmitter and the received electrical signal is amplified.
And then, the digital data is decoded. The simulation results show that the BER performance is improved by the convolutional
encoding/decoding algorithm. The soft decision algorithm provides the BER improvement of approximately 2 dB compared to the hard decision
algorithm.

Performance of an indoor optical wireless communication system employing convolutional encoding

Performance of an indoor optical wireless communication system employing convolutional encoding

Conference Paper

  * Dec 2012

Conference Paper

  * Dec 2012

Conference Paper

  * Dec 2012

  * Yeon-Mo Yang
  * Soeun Kim
  * Chung Ghiu Lee

The optical wireless communication attracts much attention as an option for the indoor mobile communication technology. It utilizes the
optical transmitter as a carrier source and photodiodes in the transmitted wavelength range as a signal detector. An indoor optical wireless
communication system using convolutional coding is demonstrated by computer simulation. The data stream is coded into a convolutional code
and then modulates the light from a optical transmitter. In this paper, we consider the convolutional encoding with k=1, n=2, K=3. In the
receiver, a photodiode senses the optical signals transmitted from the optical transmitter and the received electrical signal is amplified.
And then, the digital data is decoded. The simulation results show that the BER performance is improved by the convolutional
encoding/decoding algorithm. The soft decision algorithm provides the BER improvement of approximately 2 dB compared to the hard decision
algorithm.

The optical wireless communication attracts much attention as an option for the indoor mobile communication technology. It utilizes the
optical transmitter as a carrier source and photodiodes in the transmitted wavelength range as a signal detector. An indoor optical wireless
communication system using convolutional coding is demonstrated by computer simulation. The data stream is coded into a convolutional code
and then modulates the light from a optical transmitter. In this paper, we consider the convolutional encoding with k=1, n=2, K=3. In the
receiver, a photodiode senses the optical signals transmitted from the optical transmitter and the received electrical signal is amplified.
And then, the digital data is decoded. The simulation results show that the BER performance is improved by the convolutional
encoding/decoding algorithm. The soft decision algorithm provides the BER improvement of approximately 2 dB compared to the hard decision
algorithm.

View

Show abstract

View

Show abstract

View

Show abstract

View

Show abstract

View

Show abstract

View

Show abstract

Reed-Solomon Codes for Satellite Communications

Article

  * Jul 2009

  * Yongmei Liu
  * Yong Guan
  * Jie Zhang
  * Yan Zhang

In the fields of mobile phone and satellite communications, the quality of data transmission is required highly. In view of the hard space
environment of high radiation for satellite, the hardening of anti-radiation must be considered during satellite communications for avoiding
the phenomenon which influences communication or error, such as the SEU. Response to the request of the Consultative committee for Space
Data Systems (CCSDS) which adopts the approach of Reed-Solomon channel coding which has a strong ability of signal error correction, the
encoding form of RS (255,223) codes is analyzed and the error-correcting capabilities of RS (255,223) is simulated. Experimental results
show that RS (255,223) code can correct the 16 error characters synchronously.

View

Show abstract

Reed-Solomon Codes for Satellite Communications

Article

  * Jul 2009

  * Yongmei Liu
  * Yong Guan
  * Jie Zhang
  * Yan Zhang

In the fields of mobile phone and satellite communications, the quality of data transmission is required highly. In view of the hard space
environment of high radiation for satellite, the hardening of anti-radiation must be considered during satellite communications for avoiding
the phenomenon which influences communication or error, such as the SEU. Response to the request of the Consultative committee for Space
Data Systems (CCSDS) which adopts the approach of Reed-Solomon channel coding which has a strong ability of signal error correction, the
encoding form of RS (255,223) codes is analyzed and the error-correcting capabilities of RS (255,223) is simulated. Experimental results
show that RS (255,223) code can correct the 16 error characters synchronously.

View

Show abstract

Reed-Solomon Codes for Satellite Communications

Article

  * Jul 2009

  * Yongmei Liu
  * Yong Guan
  * Jie Zhang
  * Yan Zhang

In the fields of mobile phone and satellite communications, the quality of data transmission is required highly. In view of the hard space
environment of high radiation for satellite, the hardening of anti-radiation must be considered during satellite communications for avoiding
the phenomenon which influences communication or error, such as the SEU. Response to the request of the Consultative committee for Space
Data Systems (CCSDS) which adopts the approach of Reed-Solomon channel coding which has a strong ability of signal error correction, the
encoding form of RS (255,223) codes is analyzed and the error-correcting capabilities of RS (255,223) is simulated. Experimental results
show that RS (255,223) code can correct the 16 error characters synchronously.

View

Show abstract

Reed-Solomon Codes for Satellite Communications

Article

  * Jul 2009

  * Yongmei Liu
  * Yong Guan
  * Jie Zhang
  * Yan Zhang

In the fields of mobile phone and satellite communications, the quality of data transmission is required highly. In view of the hard space
environment of high radiation for satellite, the hardening of anti-radiation must be considered during satellite communications for avoiding
the phenomenon which influences communication or error, such as the SEU. Response to the request of the Consultative committee for Space
Data Systems (CCSDS) which adopts the approach of Reed-Solomon channel coding which has a strong ability of signal error correction, the
encoding form of RS (255,223) codes is analyzed and the error-correcting capabilities of RS (255,223) is simulated. Experimental results
show that RS (255,223) code can correct the 16 error characters synchronously.

View

Show abstract

Reed-Solomon Codes for Satellite Communications

Article

  * Jul 2009

  * Yongmei Liu
  * Yong Guan
  * Jie Zhang
  * Yan Zhang

In the fields of mobile phone and satellite communications, the quality of data transmission is required highly. In view of the hard space
environment of high radiation for satellite, the hardening of anti-radiation must be considered during satellite communications for avoiding
the phenomenon which influences communication or error, such as the SEU. Response to the request of the Consultative committee for Space
Data Systems (CCSDS) which adopts the approach of Reed-Solomon channel coding which has a strong ability of signal error correction, the
encoding form of RS (255,223) codes is analyzed and the error-correcting capabilities of RS (255,223) is simulated. Experimental results
show that RS (255,223) code can correct the 16 error characters synchronously.

View

Show abstract

Reed-Solomon Codes for Satellite Communications

Article

  * Jul 2009

  * Yongmei Liu
  * Yong Guan
  * Jie Zhang
  * Yan Zhang

In the fields of mobile phone and satellite communications, the quality of data transmission is required highly. In view of the hard space
environment of high radiation for satellite, the hardening of anti-radiation must be considered during satellite communications for avoiding
the phenomenon which influences communication or error, such as the SEU. Response to the request of the Consultative committee for Space
Data Systems (CCSDS) which adopts the approach of Reed-Solomon channel coding which has a strong ability of signal error correction, the
encoding form of RS (255,223) codes is analyzed and the error-correcting capabilities of RS (255,223) is simulated. Experimental results
show that RS (255,223) code can correct the 16 error characters synchronously.

View

Show abstract

Reed-Solomon Codes for Satellite Communications

Article

  * Jul 2009

  * Yongmei Liu
  * Yong Guan
  * Jie Zhang
  * Yan Zhang

In the fields of mobile phone and satellite communications, the quality of data transmission is required highly. In view of the hard space
environment of high radiation for satellite, the hardening of anti-radiation must be considered during satellite communications for avoiding
the phenomenon which influences communication or error, such as the SEU. Response to the request of the Consultative committee for Space
Data Systems (CCSDS) which adopts the approach of Reed-Solomon channel coding which has a strong ability of signal error correction, the
encoding form of RS (255,223) codes is analyzed and the error-correcting capabilities of RS (255,223) is simulated. Experimental results
show that RS (255,223) code can correct the 16 error characters synchronously.

Reed-Solomon Codes for Satellite Communications

Article

  * Jul 2009

  * Yongmei Liu
  * Yong Guan
  * Jie Zhang
  * Yan Zhang

In the fields of mobile phone and satellite communications, the quality of data transmission is required highly. In view of the hard space
environment of high radiation for satellite, the hardening of anti-radiation must be considered during satellite communications for avoiding
the phenomenon which influences communication or error, such as the SEU. Response to the request of the Consultative committee for Space
Data Systems (CCSDS) which adopts the approach of Reed-Solomon channel coding which has a strong ability of signal error correction, the
encoding form of RS (255,223) codes is analyzed and the error-correcting capabilities of RS (255,223) is simulated. Experimental results
show that RS (255,223) code can correct the 16 error characters synchronously.

Reed-Solomon Codes for Satellite Communications

Reed-Solomon Codes for Satellite Communications

Article

  * Jul 2009

Article

  * Jul 2009

Article

  * Jul 2009

  * Yongmei Liu
  * Yong Guan
  * Jie Zhang
  * Yan Zhang

In the fields of mobile phone and satellite communications, the quality of data transmission is required highly. In view of the hard space
environment of high radiation for satellite, the hardening of anti-radiation must be considered during satellite communications for avoiding
the phenomenon which influences communication or error, such as the SEU. Response to the request of the Consultative committee for Space
Data Systems (CCSDS) which adopts the approach of Reed-Solomon channel coding which has a strong ability of signal error correction, the
encoding form of RS (255,223) codes is analyzed and the error-correcting capabilities of RS (255,223) is simulated. Experimental results
show that RS (255,223) code can correct the 16 error characters synchronously.

In the fields of mobile phone and satellite communications, the quality of data transmission is required highly. In view of the hard space
environment of high radiation for satellite, the hardening of anti-radiation must be considered during satellite communications for avoiding
the phenomenon which influences communication or error, such as the SEU. Response to the request of the Consultative committee for Space
Data Systems (CCSDS) which adopts the approach of Reed-Solomon channel coding which has a strong ability of signal error correction, the
encoding form of RS (255,223) codes is analyzed and the error-correcting capabilities of RS (255,223) is simulated. Experimental results
show that RS (255,223) code can correct the 16 error characters synchronously.

View

Show abstract

View

Show abstract

View

Show abstract

View

Show abstract

View

Show abstract

View

Show abstract

Research on key technology of small satellite communication system

  * Jan 2012

  * Li Wenna

LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing University of Aeronautics and Astronautics, 2012.

Research on key technology of small satellite communication system

  * Jan 2012

  * Li Wenna

LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing University of Aeronautics and Astronautics, 2012.

Research on key technology of small satellite communication system

  * Jan 2012

  * Li Wenna

LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing University of Aeronautics and Astronautics, 2012.

Research on key technology of small satellite communication system

  * Jan 2012

  * Li Wenna

LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing University of Aeronautics and Astronautics, 2012.

Research on key technology of small satellite communication system

  * Jan 2012

  * Li Wenna

LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing University of Aeronautics and Astronautics, 2012.

Research on key technology of small satellite communication system

  * Jan 2012

  * Li Wenna

LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing University of Aeronautics and Astronautics, 2012.

Research on key technology of small satellite communication system

  * Jan 2012

  * Li Wenna

LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing University of Aeronautics and Astronautics, 2012.

Research on key technology of small satellite communication system

  * Jan 2012

  * Li Wenna

LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing University of Aeronautics and Astronautics, 2012.

Research on key technology of small satellite communication system

Research on key technology of small satellite communication system

  * Jan 2012

  * Jan 2012

  * Jan 2012

  * Li Wenna

LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing University of Aeronautics and Astronautics, 2012.

LI Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing University of Aeronautics and Astronautics, 2012.

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio

  * Jan 1961
  * 71-79

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio[J].Journal of Space Electronics &
Telemetry, 1961, SET-7(3): 71-79.

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio

  * Jan 1961
  * 71-79

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio[J].Journal of Space Electronics &
Telemetry, 1961, SET-7(3): 71-79.

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio

  * Jan 1961
  * 71-79

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio[J].Journal of Space Electronics &
Telemetry, 1961, SET-7(3): 71-79.

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio

  * Jan 1961
  * 71-79

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio[J].Journal of Space Electronics &
Telemetry, 1961, SET-7(3): 71-79.

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio

  * Jan 1961
  * 71-79

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio[J].Journal of Space Electronics &
Telemetry, 1961, SET-7(3): 71-79.

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio

  * Jan 1961
  * 71-79

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio[J].Journal of Space Electronics &
Telemetry, 1961, SET-7(3): 71-79.

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio

  * Jan 1961
  * 71-79

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio[J].Journal of Space Electronics &
Telemetry, 1961, SET-7(3): 71-79.

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio

  * Jan 1961
  * 71-79

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio[J].Journal of Space Electronics &
Telemetry, 1961, SET-7(3): 71-79.

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio

  * Jan 1961
  * 71-79

  * Jan 1961
  * 71-79

  * Jan 1961
  * 71-79

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio[J].Journal of Space Electronics &
Telemetry, 1961, SET-7(3): 71-79.

Influence of antenna characteristics on antenna noise temperature and system signal-to-noise ratio[J].Journal of Space Electronics &
Telemetry, 1961, SET-7(3): 71-79.

Radio and Television Information

  * Jan 2010
  * 87-91

  * Ning Haibin

Ning Haibin. Radio and Television Information, 2010(6): 87-91. Proceedings of the 2023 International Conference on Mechatronics and Smart
Systems DOI: 10.54254/2755-2721/12/20230355

Radio and Television Information

  * Jan 2010
  * 87-91

  * Ning Haibin

Ning Haibin. Radio and Television Information, 2010(6): 87-91. Proceedings of the 2023 International Conference on Mechatronics and Smart
Systems DOI: 10.54254/2755-2721/12/20230355

Radio and Television Information

  * Jan 2010
  * 87-91

  * Ning Haibin

Ning Haibin. Radio and Television Information, 2010(6): 87-91. Proceedings of the 2023 International Conference on Mechatronics and Smart
Systems DOI: 10.54254/2755-2721/12/20230355

Radio and Television Information

  * Jan 2010
  * 87-91

  * Ning Haibin

Ning Haibin. Radio and Television Information, 2010(6): 87-91. Proceedings of the 2023 International Conference on Mechatronics and Smart
Systems DOI: 10.54254/2755-2721/12/20230355

Radio and Television Information

  * Jan 2010
  * 87-91

  * Ning Haibin

Ning Haibin. Radio and Television Information, 2010(6): 87-91. Proceedings of the 2023 International Conference on Mechatronics and Smart
Systems DOI: 10.54254/2755-2721/12/20230355

Radio and Television Information

  * Jan 2010
  * 87-91

  * Ning Haibin

Ning Haibin. Radio and Television Information, 2010(6): 87-91. Proceedings of the 2023 International Conference on Mechatronics and Smart
Systems DOI: 10.54254/2755-2721/12/20230355

Radio and Television Information

  * Jan 2010
  * 87-91

  * Ning Haibin

Ning Haibin. Radio and Television Information, 2010(6): 87-91. Proceedings of the 2023 International Conference on Mechatronics and Smart
Systems DOI: 10.54254/2755-2721/12/20230355

Radio and Television Information

  * Jan 2010
  * 87-91

  * Ning Haibin

Ning Haibin. Radio and Television Information, 2010(6): 87-91. Proceedings of the 2023 International Conference on Mechatronics and Smart
Systems DOI: 10.54254/2755-2721/12/20230355

Radio and Television Information

Radio and Television Information

  * Jan 2010
  * 87-91

  * Jan 2010
  * 87-91

  * Jan 2010
  * 87-91

  * Ning Haibin

Ning Haibin. Radio and Television Information, 2010(6): 87-91. Proceedings of the 2023 International Conference on Mechatronics and Smart
Systems DOI: 10.54254/2755-2721/12/20230355

Ning Haibin. Radio and Television Information, 2010(6): 87-91. Proceedings of the 2023 International Conference on Mechatronics and Smart
Systems DOI: 10.54254/2755-2721/12/20230355

Development of link budget software package for high-orbit satellite communication system

  * Jan 2012
  * 65-68

  * Meng
  * Wang Hui
  * Jianfeng
  * Yachong Xu

MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for high-orbit satellite communication system[J].Digital
Communication World, 2012(7): 65-68.

Development of link budget software package for high-orbit satellite communication system

  * Jan 2012
  * 65-68

  * Meng
  * Wang Hui
  * Jianfeng
  * Yachong Xu

MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for high-orbit satellite communication system[J].Digital
Communication World, 2012(7): 65-68.

Development of link budget software package for high-orbit satellite communication system

  * Jan 2012
  * 65-68

  * Meng
  * Wang Hui
  * Jianfeng
  * Yachong Xu

MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for high-orbit satellite communication system[J].Digital
Communication World, 2012(7): 65-68.

Development of link budget software package for high-orbit satellite communication system

  * Jan 2012
  * 65-68

  * Meng
  * Wang Hui
  * Jianfeng
  * Yachong Xu

MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for high-orbit satellite communication system[J].Digital
Communication World, 2012(7): 65-68.

Development of link budget software package for high-orbit satellite communication system

  * Jan 2012
  * 65-68

  * Meng
  * Wang Hui
  * Jianfeng
  * Yachong Xu

MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for high-orbit satellite communication system[J].Digital
Communication World, 2012(7): 65-68.

Development of link budget software package for high-orbit satellite communication system

  * Jan 2012
  * 65-68

  * Meng
  * Wang Hui
  * Jianfeng
  * Yachong Xu

MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for high-orbit satellite communication system[J].Digital
Communication World, 2012(7): 65-68.

Development of link budget software package for high-orbit satellite communication system

  * Jan 2012
  * 65-68

  * Meng
  * Wang Hui
  * Jianfeng
  * Yachong Xu

MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for high-orbit satellite communication system[J].Digital
Communication World, 2012(7): 65-68.

Development of link budget software package for high-orbit satellite communication system

  * Jan 2012
  * 65-68

  * Meng
  * Wang Hui
  * Jianfeng
  * Yachong Xu

MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for high-orbit satellite communication system[J].Digital
Communication World, 2012(7): 65-68.

Development of link budget software package for high-orbit satellite communication system

Development of link budget software package for high-orbit satellite communication system

  * Jan 2012
  * 65-68

  * Jan 2012
  * 65-68

  * Jan 2012
  * 65-68

  * Meng
  * Wang Hui
  * Jianfeng
  * Yachong Xu

MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for high-orbit satellite communication system[J].Digital
Communication World, 2012(7): 65-68.

MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for high-orbit satellite communication system[J].Digital
Communication World, 2012(7): 65-68.

Soft-decision Viterbi decoding with diversity combining for multi-beam mobile satellite communication systems

  * Feb 1995
  * IEEE J SEL AREA COMM
  * 285-290

  * T Sakai
  * K Kobayashi
  * S Kubota
  * M Morikura
  * S Kato

T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding with diversity combining for multi-beam mobile
satellite communication systems," in IEEE Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi
10.1109/49.345872.

Soft-decision Viterbi decoding with diversity combining for multi-beam mobile satellite communication systems

  * Feb 1995
  * IEEE J SEL AREA COMM
  * 285-290

  * T Sakai
  * K Kobayashi
  * S Kubota
  * M Morikura
  * S Kato

T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding with diversity combining for multi-beam mobile
satellite communication systems," in IEEE Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi
10.1109/49.345872.

Soft-decision Viterbi decoding with diversity combining for multi-beam mobile satellite communication systems

  * Feb 1995
  * IEEE J SEL AREA COMM
  * 285-290

  * T Sakai
  * K Kobayashi
  * S Kubota
  * M Morikura
  * S Kato

T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding with diversity combining for multi-beam mobile
satellite communication systems," in IEEE Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi
10.1109/49.345872.

Soft-decision Viterbi decoding with diversity combining for multi-beam mobile satellite communication systems

  * Feb 1995
  * IEEE J SEL AREA COMM
  * 285-290

  * T Sakai
  * K Kobayashi
  * S Kubota
  * M Morikura
  * S Kato

T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding with diversity combining for multi-beam mobile
satellite communication systems," in IEEE Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi
10.1109/49.345872.

Soft-decision Viterbi decoding with diversity combining for multi-beam mobile satellite communication systems

  * Feb 1995
  * IEEE J SEL AREA COMM
  * 285-290

  * T Sakai
  * K Kobayashi
  * S Kubota
  * M Morikura
  * S Kato

T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding with diversity combining for multi-beam mobile
satellite communication systems," in IEEE Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi
10.1109/49.345872.

Soft-decision Viterbi decoding with diversity combining for multi-beam mobile satellite communication systems

  * Feb 1995
  * IEEE J SEL AREA COMM
  * 285-290

  * T Sakai
  * K Kobayashi
  * S Kubota
  * M Morikura
  * S Kato

T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding with diversity combining for multi-beam mobile
satellite communication systems," in IEEE Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi
10.1109/49.345872.

Soft-decision Viterbi decoding with diversity combining for multi-beam mobile satellite communication systems

  * Feb 1995
  * IEEE J SEL AREA COMM
  * 285-290

  * T Sakai
  * K Kobayashi
  * S Kubota
  * M Morikura
  * S Kato

T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding with diversity combining for multi-beam mobile
satellite communication systems," in IEEE Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi
10.1109/49.345872.

Soft-decision Viterbi decoding with diversity combining for multi-beam mobile satellite communication systems

  * Feb 1995
  * IEEE J SEL AREA COMM
  * 285-290

  * T Sakai
  * K Kobayashi
  * S Kubota
  * M Morikura
  * S Kato

T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding with diversity combining for multi-beam mobile
satellite communication systems," in IEEE Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi
10.1109/49.345872.

Soft-decision Viterbi decoding with diversity combining for multi-beam mobile satellite communication systems

Soft-decision Viterbi decoding with diversity combining for multi-beam mobile satellite communication systems

  * Feb 1995
  * IEEE J SEL AREA COMM
  * 285-290

  * Feb 1995
  * IEEE J SEL AREA COMM
  * 285-290

  * Feb 1995
  * IEEE J SEL AREA COMM
  * 285-290

  * T Sakai
  * K Kobayashi
  * S Kubota
  * M Morikura
  * S Kato

T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding with diversity combining for multi-beam mobile
satellite communication systems," in IEEE Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi
10.1109/49.345872.

T. Sakai, K. Kobayashi, S. Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding with diversity combining for multi-beam mobile
satellite communication systems," in IEEE Journal on Selected Areas in Communications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi
10.1109/49.345872.

Powered By

10

Hire top scientific talent with ResearchGate

Share

Next

Stay

Powered By

10

Hire top scientific talent with ResearchGate

Share

Next

Stay

Powered By

10

Hire top scientific talent with ResearchGate

Share

Next

Stay

Powered By

10

Hire top scientific talent with ResearchGate

Share

Next

Stay

Powered By

10

Hire top scientific talent with ResearchGate

Share

Next

Stay

Powered By

10

Hire top scientific talent with ResearchGate

Share

Next

Stay

Powered By

10

Hire top scientific talent with ResearchGate

Share

Next

Stay

Powered By

10

Hire top scientific talent with ResearchGate

Share

Next

Stay

Powered By

10

Hire top scientific talent with ResearchGate

Share

Next

Stay

Powered By

10

Hire top scientific talent with ResearchGate

Share

Next

Stay

Powered By

10

Hire top scientific talent with ResearchGate

Share

Next

Stay

Powered By

10

Hire top scientific talent with ResearchGate

Share

Next

Stay

Powered By

Powered By

10

10

10

Hire top scientific talent with ResearchGate

Hire top scientific talent with ResearchGate

Hire top scientific talent with ResearchGate

Share

Share

Next

Stay

Next

Next

Stay

Stay

## Recommended publications

Discover more about: Satellite Communication

Article

Full-text available

### Open-Loop Precoding Scheme for Multi-beam Mobile Satellite Communication Systems

June 2019

  * Zeliang An
  * Gaojun Song
  * Huihui Chen

Multi-beam joint precoding technique has received significant attention since its capability of improving the transmission rate in multi-
beam satellite system. Existing works on precoding technique assume the availability of accurate channel-state information (CSI) at the
satellite transmitter. Unfortunately, the precoding method has suffered considerable limitations due to the huge transmission ... [Show full
abstract] delay in mobile satellite communication system. To deal with the problem, this paper proposes an open-loop multi-beam joint
precoding scheme. This state-of-the-art strategy compensates for the drawbacks of the conventional precoding schemes. In addition, an
optimal power allocation scheme is also presented to put the system resource to good use and further eliminate the effects of inter-beam
interference as well as channel fading. Simulation results demonstrate substantial performance gains compared with traditional frequency
reuse scheme.

View full-text

Preprint

### Rate-Splitting Multiple Access for Multigateway Multibeam Satellite Systems with Feeder Link Interfe...

February 2021

  * Zhi Wen Si
  * Longfei Yin
  * Bruno Clerckx

This paper studies the precoder design problem of achieving max-min fairness (MMF) amongst users in multigateway multibeam satellite
communication systems with feeder link interference. We propose a beamforming strategy based on a newly introduced transmission scheme known
as rate-splitting multiple access (RSMA). RSMA relies on multi-antenna rate-splitting at the transmitter and successive ... [Show full
abstract] interference cancellation (SIC) at the receivers, such that the intended message for a user is split into a common part and a
private part and the interference is partially decoded and partially treated as noise. In this paper, we formulate the MMF problem subject
to per-antenna power constraints at the satellite for the system with imperfect channel state information at the transmitter (CSIT). We also
consider the case of two-stage precoding which is assisted by on-board processing (OBP) at the satellite. Numerical results obtained through
simulations for RSMA and the conventional linear precoding method are compared. When RSMA is used, MMF rate gain is promised and this gain
increases when OBP is used. RSMA is proven to be promising for multigateway multibeam satellite systems whereby there are various practical
challenges such as feeder link interference, CSIT uncertainty, per-antenna power constraints, uneven user distribution per beam and frame-
based processing.

Read more

Article

### Bulk transfer protocols on satellite link - Study within the OSI reference model

January 1983

  * I. Valet

Since satellite systems, such as TELECOM1 in France, are available for data transmission, new protocols need to be designed to fit the
requirements of satellite communication systems and to offer specific facilities to the users. The main features of these new transmission
protocols, as they have been specified by NADIR studies, are described. Next, the reasons for choosing to study these ... [Show full
abstract] protocols within the OSI Reference Model are explained. A detailed study about introducing the protocol mechanisms described above
in the OSI Reference model layers is then presented. Different approaches are presented, and the solutions studied are appraised in terms of
efficiency, and of conformity to the OSI Reference Model. Finally, the experiments planned by NADIR are mentionned.

Read more

Article

### Rate-Splitting Multiple Access for Multigateway Multibeam Satellite Systems With Feeder Link Interfe...

March 2022 · IEEE Transactions on Communications

  * Zhi Wen Si
  * Longfei Yin
  * Bruno Clerckx

This paper studies the precoder design problem of achieving max-min fairness (MMF) amongst users in multigateway multibeam satellite
communication systems with feeder link interference. We propose a beamforming strategy based on a newly introduced transmission scheme known
as rate-splitting multiple access (RSMA). RSMA relies on multi-antenna rate-splitting at the transmitter and successive ... [Show full
abstract] interference cancellation (SIC) at the receivers, such that the intended message for a user is split into a common part and a
private part and the interference is partially decoded and partially treated as noise. In this paper, we formulate the MMF problem subject
to per-antenna power constraints at the satellite for the system with imperfect channel state information at the transmitter (CSIT). We also
consider the case of two-stage precoding which is assisted by on-board processing (OBP) at the satellite. Numerical results obtained through
simulations for RSMA and the conventional linear precoding method are compared. When RSMA is used, MMF rate gain is promised and this gain
increases when OBP is used. RSMA is proven to be promising for multigateway multibeam satellite systems whereby there are various practical
challenges such as feeder link interference, CSIT uncertainty, per-antenna power constraints, uneven user distribution per beam and frame-
based processing.

Read more

## Recommended publications

Discover more about: Satellite Communication

Article

Full-text available

### Open-Loop Precoding Scheme for Multi-beam Mobile Satellite Communication Systems

June 2019

  * Zeliang An
  * Gaojun Song
  * Huihui Chen

Multi-beam joint precoding technique has received significant attention since its capability of improving the transmission rate in multi-
beam satellite system. Existing works on precoding technique assume the availability of accurate channel-state information (CSI) at the
satellite transmitter. Unfortunately, the precoding method has suffered considerable limitations due to the huge transmission ... [Show full
abstract] delay in mobile satellite communication system. To deal with the problem, this paper proposes an open-loop multi-beam joint
precoding scheme. This state-of-the-art strategy compensates for the drawbacks of the conventional precoding schemes. In addition, an
optimal power allocation scheme is also presented to put the system resource to good use and further eliminate the effects of inter-beam
interference as well as channel fading. Simulation results demonstrate substantial performance gains compared with traditional frequency
reuse scheme.

View full-text

Preprint

### Rate-Splitting Multiple Access for Multigateway Multibeam Satellite Systems with Feeder Link Interfe...

February 2021

  * Zhi Wen Si
  * Longfei Yin
  * Bruno Clerckx

This paper studies the precoder design problem of achieving max-min fairness (MMF) amongst users in multigateway multibeam satellite
communication systems with feeder link interference. We propose a beamforming strategy based on a newly introduced transmission scheme known
as rate-splitting multiple access (RSMA). RSMA relies on multi-antenna rate-splitting at the transmitter and successive ... [Show full
abstract] interference cancellation (SIC) at the receivers, such that the intended message for a user is split into a common part and a
private part and the interference is partially decoded and partially treated as noise. In this paper, we formulate the MMF problem subject
to per-antenna power constraints at the satellite for the system with imperfect channel state information at the transmitter (CSIT). We also
consider the case of two-stage precoding which is assisted by on-board processing (OBP) at the satellite. Numerical results obtained through
simulations for RSMA and the conventional linear precoding method are compared. When RSMA is used, MMF rate gain is promised and this gain
increases when OBP is used. RSMA is proven to be promising for multigateway multibeam satellite systems whereby there are various practical
challenges such as feeder link interference, CSIT uncertainty, per-antenna power constraints, uneven user distribution per beam and frame-
based processing.

Read more

Article

### Bulk transfer protocols on satellite link - Study within the OSI reference model

January 1983

  * I. Valet

Since satellite systems, such as TELECOM1 in France, are available for data transmission, new protocols need to be designed to fit the
requirements of satellite communication systems and to offer specific facilities to the users. The main features of these new transmission
protocols, as they have been specified by NADIR studies, are described. Next, the reasons for choosing to study these ... [Show full
abstract] protocols within the OSI Reference Model are explained. A detailed study about introducing the protocol mechanisms described above
in the OSI Reference model layers is then presented. Different approaches are presented, and the solutions studied are appraised in terms of
efficiency, and of conformity to the OSI Reference Model. Finally, the experiments planned by NADIR are mentionned.

Read more

Article

### Rate-Splitting Multiple Access for Multigateway Multibeam Satellite Systems With Feeder Link Interfe...

March 2022 · IEEE Transactions on Communications

  * Zhi Wen Si
  * Longfei Yin
  * Bruno Clerckx

This paper studies the precoder design problem of achieving max-min fairness (MMF) amongst users in multigateway multibeam satellite
communication systems with feeder link interference. We propose a beamforming strategy based on a newly introduced transmission scheme known
as rate-splitting multiple access (RSMA). RSMA relies on multi-antenna rate-splitting at the transmitter and successive ... [Show full
abstract] interference cancellation (SIC) at the receivers, such that the intended message for a user is split into a common part and a
private part and the interference is partially decoded and partially treated as noise. In this paper, we formulate the MMF problem subject
to per-antenna power constraints at the satellite for the system with imperfect channel state information at the transmitter (CSIT). We also
consider the case of two-stage precoding which is assisted by on-board processing (OBP) at the satellite. Numerical results obtained through
simulations for RSMA and the conventional linear precoding method are compared. When RSMA is used, MMF rate gain is promised and this gain
increases when OBP is used. RSMA is proven to be promising for multigateway multibeam satellite systems whereby there are various practical
challenges such as feeder link interference, CSIT uncertainty, per-antenna power constraints, uneven user distribution per beam and frame-
based processing.

Read more

## Recommended publications

Discover more about: Satellite Communication

Article

Full-text available

### Open-Loop Precoding Scheme for Multi-beam Mobile Satellite Communication Systems

June 2019

  * Zeliang An
  * Gaojun Song
  * Huihui Chen

Multi-beam joint precoding technique has received significant attention since its capability of improving the transmission rate in multi-
beam satellite system. Existing works on precoding technique assume the availability of accurate channel-state information (CSI) at the
satellite transmitter. Unfortunately, the precoding method has suffered considerable limitations due to the huge transmission ... [Show full
abstract] delay in mobile satellite communication system. To deal with the problem, this paper proposes an open-loop multi-beam joint
precoding scheme. This state-of-the-art strategy compensates for the drawbacks of the conventional precoding schemes. In addition, an
optimal power allocation scheme is also presented to put the system resource to good use and further eliminate the effects of inter-beam
interference as well as channel fading. Simulation results demonstrate substantial performance gains compared with traditional frequency
reuse scheme.

View full-text

Preprint

### Rate-Splitting Multiple Access for Multigateway Multibeam Satellite Systems with Feeder Link Interfe...

February 2021

  * Zhi Wen Si
  * Longfei Yin
  * Bruno Clerckx

This paper studies the precoder design problem of achieving max-min fairness (MMF) amongst users in multigateway multibeam satellite
communication systems with feeder link interference. We propose a beamforming strategy based on a newly introduced transmission scheme known
as rate-splitting multiple access (RSMA). RSMA relies on multi-antenna rate-splitting at the transmitter and successive ... [Show full
abstract] interference cancellation (SIC) at the receivers, such that the intended message for a user is split into a common part and a
private part and the interference is partially decoded and partially treated as noise. In this paper, we formulate the MMF problem subject
to per-antenna power constraints at the satellite for the system with imperfect channel state information at the transmitter (CSIT). We also
consider the case of two-stage precoding which is assisted by on-board processing (OBP) at the satellite. Numerical results obtained through
simulations for RSMA and the conventional linear precoding method are compared. When RSMA is used, MMF rate gain is promised and this gain
increases when OBP is used. RSMA is proven to be promising for multigateway multibeam satellite systems whereby there are various practical
challenges such as feeder link interference, CSIT uncertainty, per-antenna power constraints, uneven user distribution per beam and frame-
based processing.

Read more

Article

### Bulk transfer protocols on satellite link - Study within the OSI reference model

January 1983

  * I. Valet

Since satellite systems, such as TELECOM1 in France, are available for data transmission, new protocols need to be designed to fit the
requirements of satellite communication systems and to offer specific facilities to the users. The main features of these new transmission
protocols, as they have been specified by NADIR studies, are described. Next, the reasons for choosing to study these ... [Show full
abstract] protocols within the OSI Reference Model are explained. A detailed study about introducing the protocol mechanisms described above
in the OSI Reference model layers is then presented. Different approaches are presented, and the solutions studied are appraised in terms of
efficiency, and of conformity to the OSI Reference Model. Finally, the experiments planned by NADIR are mentionned.

Read more

Article

### Rate-Splitting Multiple Access for Multigateway Multibeam Satellite Systems With Feeder Link Interfe...

March 2022 · IEEE Transactions on Communications

  * Zhi Wen Si
  * Longfei Yin
  * Bruno Clerckx

This paper studies the precoder design problem of achieving max-min fairness (MMF) amongst users in multigateway multibeam satellite
communication systems with feeder link interference. We propose a beamforming strategy based on a newly introduced transmission scheme known
as rate-splitting multiple access (RSMA). RSMA relies on multi-antenna rate-splitting at the transmitter and successive ... [Show full
abstract] interference cancellation (SIC) at the receivers, such that the intended message for a user is split into a common part and a
private part and the interference is partially decoded and partially treated as noise. In this paper, we formulate the MMF problem subject
to per-antenna power constraints at the satellite for the system with imperfect channel state information at the transmitter (CSIT). We also
consider the case of two-stage precoding which is assisted by on-board processing (OBP) at the satellite. Numerical results obtained through
simulations for RSMA and the conventional linear precoding method are compared. When RSMA is used, MMF rate gain is promised and this gain
increases when OBP is used. RSMA is proven to be promising for multigateway multibeam satellite systems whereby there are various practical
challenges such as feeder link interference, CSIT uncertainty, per-antenna power constraints, uneven user distribution per beam and frame-
based processing.

Read more

## Recommended publications

Discover more about: Satellite Communication

Article

Full-text available

### Open-Loop Precoding Scheme for Multi-beam Mobile Satellite Communication Systems

June 2019

  * Zeliang An
  * Gaojun Song
  * Huihui Chen

Multi-beam joint precoding technique has received significant attention since its capability of improving the transmission rate in multi-
beam satellite system. Existing works on precoding technique assume the availability of accurate channel-state information (CSI) at the
satellite transmitter. Unfortunately, the precoding method has suffered considerable limitations due to the huge transmission ... [Show full
abstract] delay in mobile satellite communication system. To deal with the problem, this paper proposes an open-loop multi-beam joint
precoding scheme. This state-of-the-art strategy compensates for the drawbacks of the conventional precoding schemes. In addition, an
optimal power allocation scheme is also presented to put the system resource to good use and further eliminate the effects of inter-beam
interference as well as channel fading. Simulation results demonstrate substantial performance gains compared with traditional frequency
reuse scheme.

View full-text

Preprint

### Rate-Splitting Multiple Access for Multigateway Multibeam Satellite Systems with Feeder Link Interfe...

February 2021

  * Zhi Wen Si
  * Longfei Yin
  * Bruno Clerckx

This paper studies the precoder design problem of achieving max-min fairness (MMF) amongst users in multigateway multibeam satellite
communication systems with feeder link interference. We propose a beamforming strategy based on a newly introduced transmission scheme known
as rate-splitting multiple access (RSMA). RSMA relies on multi-antenna rate-splitting at the transmitter and successive ... [Show full
abstract] interference cancellation (SIC) at the receivers, such that the intended message for a user is split into a common part and a
private part and the interference is partially decoded and partially treated as noise. In this paper, we formulate the MMF problem subject
to per-antenna power constraints at the satellite for the system with imperfect channel state information at the transmitter (CSIT). We also
consider the case of two-stage precoding which is assisted by on-board processing (OBP) at the satellite. Numerical results obtained through
simulations for RSMA and the conventional linear precoding method are compared. When RSMA is used, MMF rate gain is promised and this gain
increases when OBP is used. RSMA is proven to be promising for multigateway multibeam satellite systems whereby there are various practical
challenges such as feeder link interference, CSIT uncertainty, per-antenna power constraints, uneven user distribution per beam and frame-
based processing.

Read more

Article

### Bulk transfer protocols on satellite link - Study within the OSI reference model

January 1983

  * I. Valet

Since satellite systems, such as TELECOM1 in France, are available for data transmission, new protocols need to be designed to fit the
requirements of satellite communication systems and to offer specific facilities to the users. The main features of these new transmission
protocols, as they have been specified by NADIR studies, are described. Next, the reasons for choosing to study these ... [Show full
abstract] protocols within the OSI Reference Model are explained. A detailed study about introducing the protocol mechanisms described above
in the OSI Reference model layers is then presented. Different approaches are presented, and the solutions studied are appraised in terms of
efficiency, and of conformity to the OSI Reference Model. Finally, the experiments planned by NADIR are mentionned.

Read more

Article

### Rate-Splitting Multiple Access for Multigateway Multibeam Satellite Systems With Feeder Link Interfe...

March 2022 · IEEE Transactions on Communications

  * Zhi Wen Si
  * Longfei Yin
  * Bruno Clerckx

This paper studies the precoder design problem of achieving max-min fairness (MMF) amongst users in multigateway multibeam satellite
communication systems with feeder link interference. We propose a beamforming strategy based on a newly introduced transmission scheme known
as rate-splitting multiple access (RSMA). RSMA relies on multi-antenna rate-splitting at the transmitter and successive ... [Show full
abstract] interference cancellation (SIC) at the receivers, such that the intended message for a user is split into a common part and a
private part and the interference is partially decoded and partially treated as noise. In this paper, we formulate the MMF problem subject
to per-antenna power constraints at the satellite for the system with imperfect channel state information at the transmitter (CSIT). We also
consider the case of two-stage precoding which is assisted by on-board processing (OBP) at the satellite. Numerical results obtained through
simulations for RSMA and the conventional linear precoding method are compared. When RSMA is used, MMF rate gain is promised and this gain
increases when OBP is used. RSMA is proven to be promising for multigateway multibeam satellite systems whereby there are various practical
challenges such as feeder link interference, CSIT uncertainty, per-antenna power constraints, uneven user distribution per beam and frame-
based processing.

Read more

## Recommended publications

Discover more about: Satellite Communication

## Recommended publications

Discover more about: Satellite Communication

## Recommended publications

Discover more about: Satellite Communication

Discover more about: Satellite Communication

Article

Full-text available

### Open-Loop Precoding Scheme for Multi-beam Mobile Satellite Communication Systems

June 2019

  * Zeliang An
  * Gaojun Song
  * Huihui Chen

Multi-beam joint precoding technique has received significant attention since its capability of improving the transmission rate in multi-
beam satellite system. Existing works on precoding technique assume the availability of accurate channel-state information (CSI) at the
satellite transmitter. Unfortunately, the precoding method has suffered considerable limitations due to the huge transmission ... [Show full
abstract] delay in mobile satellite communication system. To deal with the problem, this paper proposes an open-loop multi-beam joint
precoding scheme. This state-of-the-art strategy compensates for the drawbacks of the conventional precoding schemes. In addition, an
optimal power allocation scheme is also presented to put the system resource to good use and further eliminate the effects of inter-beam
interference as well as channel fading. Simulation results demonstrate substantial performance gains compared with traditional frequency
reuse scheme.

View full-text

Preprint

### Rate-Splitting Multiple Access for Multigateway Multibeam Satellite Systems with Feeder Link Interfe...

February 2021

  * Zhi Wen Si
  * Longfei Yin
  * Bruno Clerckx

This paper studies the precoder design problem of achieving max-min fairness (MMF) amongst users in multigateway multibeam satellite
communication systems with feeder link interference. We propose a beamforming strategy based on a newly introduced transmission scheme known
as rate-splitting multiple access (RSMA). RSMA relies on multi-antenna rate-splitting at the transmitter and successive ... [Show full
abstract] interference cancellation (SIC) at the receivers, such that the intended message for a user is split into a common part and a
private part and the interference is partially decoded and partially treated as noise. In this paper, we formulate the MMF problem subject
to per-antenna power constraints at the satellite for the system with imperfect channel state information at the transmitter (CSIT). We also
consider the case of two-stage precoding which is assisted by on-board processing (OBP) at the satellite. Numerical results obtained through
simulations for RSMA and the conventional linear precoding method are compared. When RSMA is used, MMF rate gain is promised and this gain
increases when OBP is used. RSMA is proven to be promising for multigateway multibeam satellite systems whereby there are various practical
challenges such as feeder link interference, CSIT uncertainty, per-antenna power constraints, uneven user distribution per beam and frame-
based processing.

Read more

Article

### Bulk transfer protocols on satellite link - Study within the OSI reference model

January 1983

  * I. Valet

Since satellite systems, such as TELECOM1 in France, are available for data transmission, new protocols need to be designed to fit the
requirements of satellite communication systems and to offer specific facilities to the users. The main features of these new transmission
protocols, as they have been specified by NADIR studies, are described. Next, the reasons for choosing to study these ... [Show full
abstract] protocols within the OSI Reference Model are explained. A detailed study about introducing the protocol mechanisms described above
in the OSI Reference model layers is then presented. Different approaches are presented, and the solutions studied are appraised in terms of
efficiency, and of conformity to the OSI Reference Model. Finally, the experiments planned by NADIR are mentionned.

Read more

Article

### Rate-Splitting Multiple Access for Multigateway Multibeam Satellite Systems With Feeder Link Interfe...

March 2022 · IEEE Transactions on Communications

  * Zhi Wen Si
  * Longfei Yin
  * Bruno Clerckx

This paper studies the precoder design problem of achieving max-min fairness (MMF) amongst users in multigateway multibeam satellite
communication systems with feeder link interference. We propose a beamforming strategy based on a newly introduced transmission scheme known
as rate-splitting multiple access (RSMA). RSMA relies on multi-antenna rate-splitting at the transmitter and successive ... [Show full
abstract] interference cancellation (SIC) at the receivers, such that the intended message for a user is split into a common part and a
private part and the interference is partially decoded and partially treated as noise. In this paper, we formulate the MMF problem subject
to per-antenna power constraints at the satellite for the system with imperfect channel state information at the transmitter (CSIT). We also
consider the case of two-stage precoding which is assisted by on-board processing (OBP) at the satellite. Numerical results obtained through
simulations for RSMA and the conventional linear precoding method are compared. When RSMA is used, MMF rate gain is promised and this gain
increases when OBP is used. RSMA is proven to be promising for multigateway multibeam satellite systems whereby there are various practical
challenges such as feeder link interference, CSIT uncertainty, per-antenna power constraints, uneven user distribution per beam and frame-
based processing.

Read more

Article

Full-text available

### Open-Loop Precoding Scheme for Multi-beam Mobile Satellite Communication Systems

June 2019

  * Zeliang An
  * Gaojun Song
  * Huihui Chen

Multi-beam joint precoding technique has received significant attention since its capability of improving the transmission rate in multi-
beam satellite system. Existing works on precoding technique assume the availability of accurate channel-state information (CSI) at the
satellite transmitter. Unfortunately, the precoding method has suffered considerable limitations due to the huge transmission ... [Show full
abstract] delay in mobile satellite communication system. To deal with the problem, this paper proposes an open-loop multi-beam joint
precoding scheme. This state-of-the-art strategy compensates for the drawbacks of the conventional precoding schemes. In addition, an
optimal power allocation scheme is also presented to put the system resource to good use and further eliminate the effects of inter-beam
interference as well as channel fading. Simulation results demonstrate substantial performance gains compared with traditional frequency
reuse scheme.

View full-text

Preprint

### Rate-Splitting Multiple Access for Multigateway Multibeam Satellite Systems with Feeder Link Interfe...

February 2021

  * Zhi Wen Si
  * Longfei Yin
  * Bruno Clerckx

This paper studies the precoder design problem of achieving max-min fairness (MMF) amongst users in multigateway multibeam satellite
communication systems with feeder link interference. We propose a beamforming strategy based on a newly introduced transmission scheme known
as rate-splitting multiple access (RSMA). RSMA relies on multi-antenna rate-splitting at the transmitter and successive ... [Show full
abstract] interference cancellation (SIC) at the receivers, such that the intended message for a user is split into a common part and a
private part and the interference is partially decoded and partially treated as noise. In this paper, we formulate the MMF problem subject
to per-antenna power constraints at the satellite for the system with imperfect channel state information at the transmitter (CSIT). We also
consider the case of two-stage precoding which is assisted by on-board processing (OBP) at the satellite. Numerical results obtained through
simulations for RSMA and the conventional linear precoding method are compared. When RSMA is used, MMF rate gain is promised and this gain
increases when OBP is used. RSMA is proven to be promising for multigateway multibeam satellite systems whereby there are various practical
challenges such as feeder link interference, CSIT uncertainty, per-antenna power constraints, uneven user distribution per beam and frame-
based processing.

Read more

Article

### Bulk transfer protocols on satellite link - Study within the OSI reference model

January 1983

  * I. Valet

Since satellite systems, such as TELECOM1 in France, are available for data transmission, new protocols need to be designed to fit the
requirements of satellite communication systems and to offer specific facilities to the users. The main features of these new transmission
protocols, as they have been specified by NADIR studies, are described. Next, the reasons for choosing to study these ... [Show full
abstract] protocols within the OSI Reference Model are explained. A detailed study about introducing the protocol mechanisms described above
in the OSI Reference model layers is then presented. Different approaches are presented, and the solutions studied are appraised in terms of
efficiency, and of conformity to the OSI Reference Model. Finally, the experiments planned by NADIR are mentionned.

Read more

Article

### Rate-Splitting Multiple Access for Multigateway Multibeam Satellite Systems With Feeder Link Interfe...

March 2022 · IEEE Transactions on Communications

  * Zhi Wen Si
  * Longfei Yin
  * Bruno Clerckx

This paper studies the precoder design problem of achieving max-min fairness (MMF) amongst users in multigateway multibeam satellite
communication systems with feeder link interference. We propose a beamforming strategy based on a newly introduced transmission scheme known
as rate-splitting multiple access (RSMA). RSMA relies on multi-antenna rate-splitting at the transmitter and successive ... [Show full
abstract] interference cancellation (SIC) at the receivers, such that the intended message for a user is split into a common part and a
private part and the interference is partially decoded and partially treated as noise. In this paper, we formulate the MMF problem subject
to per-antenna power constraints at the satellite for the system with imperfect channel state information at the transmitter (CSIT). We also
consider the case of two-stage precoding which is assisted by on-board processing (OBP) at the satellite. Numerical results obtained through
simulations for RSMA and the conventional linear precoding method are compared. When RSMA is used, MMF rate gain is promised and this gain
increases when OBP is used. RSMA is proven to be promising for multigateway multibeam satellite systems whereby there are various practical
challenges such as feeder link interference, CSIT uncertainty, per-antenna power constraints, uneven user distribution per beam and frame-
based processing.

Read more

Article

Full-text available

### Open-Loop Precoding Scheme for Multi-beam Mobile Satellite Communication Systems

June 2019

  * Zeliang An
  * Gaojun Song
  * Huihui Chen

Multi-beam joint precoding technique has received significant attention since its capability of improving the transmission rate in multi-
beam satellite system. Existing works on precoding technique assume the availability of accurate channel-state information (CSI) at the
satellite transmitter. Unfortunately, the precoding method has suffered considerable limitations due to the huge transmission ... [Show full
abstract] delay in mobile satellite communication system. To deal with the problem, this paper proposes an open-loop multi-beam joint
precoding scheme. This state-of-the-art strategy compensates for the drawbacks of the conventional precoding schemes. In addition, an
optimal power allocation scheme is also presented to put the system resource to good use and further eliminate the effects of inter-beam
interference as well as channel fading. Simulation results demonstrate substantial performance gains compared with traditional frequency
reuse scheme.

View full-text

Article

Full-text available

### Open-Loop Precoding Scheme for Multi-beam Mobile Satellite Communication Systems

June 2019

  * Zeliang An
  * Gaojun Song
  * Huihui Chen

Multi-beam joint precoding technique has received significant attention since its capability of improving the transmission rate in multi-
beam satellite system. Existing works on precoding technique assume the availability of accurate channel-state information (CSI) at the
satellite transmitter. Unfortunately, the precoding method has suffered considerable limitations due to the huge transmission ... [Show full
abstract] delay in mobile satellite communication system. To deal with the problem, this paper proposes an open-loop multi-beam joint
precoding scheme. This state-of-the-art strategy compensates for the drawbacks of the conventional precoding schemes. In addition, an
optimal power allocation scheme is also presented to put the system resource to good use and further eliminate the effects of inter-beam
interference as well as channel fading. Simulation results demonstrate substantial performance gains compared with traditional frequency
reuse scheme.

View full-text

Article

Full-text available

### Open-Loop Precoding Scheme for Multi-beam Mobile Satellite Communication Systems

June 2019

  * Zeliang An
  * Gaojun Song
  * Huihui Chen

Multi-beam joint precoding technique has received significant attention since its capability of improving the transmission rate in multi-
beam satellite system. Existing works on precoding technique assume the availability of accurate channel-state information (CSI) at the
satellite transmitter. Unfortunately, the precoding method has suffered considerable limitations due to the huge transmission ... [Show full
abstract] delay in mobile satellite communication system. To deal with the problem, this paper proposes an open-loop multi-beam joint
precoding scheme. This state-of-the-art strategy compensates for the drawbacks of the conventional precoding schemes. In addition, an
optimal power allocation scheme is also presented to put the system resource to good use and further eliminate the effects of inter-beam
interference as well as channel fading. Simulation results demonstrate substantial performance gains compared with traditional frequency
reuse scheme.

View full-text

Article

Full-text available

### Open-Loop Precoding Scheme for Multi-beam Mobile Satellite Communication Systems

June 2019

  * Zeliang An
  * Gaojun Song
  * Huihui Chen

Multi-beam joint precoding technique has received significant attention since its capability of improving the transmission rate in multi-
beam satellite system. Existing works on precoding technique assume the availability of accurate channel-state information (CSI) at the
satellite transmitter. Unfortunately, the precoding method has suffered considerable limitations due to the huge transmission ... [Show full
abstract] delay in mobile satellite communication system. To deal with the problem, this paper proposes an open-loop multi-beam joint
precoding scheme. This state-of-the-art strategy compensates for the drawbacks of the conventional precoding schemes. In addition, an
optimal power allocation scheme is also presented to put the system resource to good use and further eliminate the effects of inter-beam
interference as well as channel fading. Simulation results demonstrate substantial performance gains compared with traditional frequency
reuse scheme.

View full-text

Article

Full-text available

Article

Full-text available

June 2019

Multi-beam joint precoding technique has received significant attention since its capability of improving the transmission rate in multi-
beam satellite system. Existing works on precoding technique assume the availability of accurate channel-state information (CSI) at the
satellite transmitter. Unfortunately, the precoding method has suffered considerable limitations due to the huge transmission ... [Show full
abstract] delay in mobile satellite communication system. To deal with the problem, this paper proposes an open-loop multi-beam joint
precoding scheme. This state-of-the-art strategy compensates for the drawbacks of the conventional precoding schemes. In addition, an
optimal power allocation scheme is also presented to put the system resource to good use and further eliminate the effects of inter-beam
interference as well as channel fading. Simulation results demonstrate substantial performance gains compared with traditional frequency
reuse scheme.

Preprint

### Rate-Splitting Multiple Access for Multigateway Multibeam Satellite Systems with Feeder Link Interfe...

February 2021

  * Zhi Wen Si
  * Longfei Yin
  * Bruno Clerckx

This paper studies the precoder design problem of achieving max-min fairness (MMF) amongst users in multigateway multibeam satellite
communication systems with feeder link interference. We propose a beamforming strategy based on a newly introduced transmission scheme known
as rate-splitting multiple access (RSMA). RSMA relies on multi-antenna rate-splitting at the transmitter and successive ... [Show full
abstract] interference cancellation (SIC) at the receivers, such that the intended message for a user is split into a common part and a
private part and the interference is partially decoded and partially treated as noise. In this paper, we formulate the MMF problem subject
to per-antenna power constraints at the satellite for the system with imperfect channel state information at the transmitter (CSIT). We also
consider the case of two-stage precoding which is assisted by on-board processing (OBP) at the satellite. Numerical results obtained through
simulations for RSMA and the conventional linear precoding method are compared. When RSMA is used, MMF rate gain is promised and this gain
increases when OBP is used. RSMA is proven to be promising for multigateway multibeam satellite systems whereby there are various practical
challenges such as feeder link interference, CSIT uncertainty, per-antenna power constraints, uneven user distribution per beam and frame-
based processing.

Read more

Preprint

### Rate-Splitting Multiple Access for Multigateway Multibeam Satellite Systems with Feeder Link Interfe...

February 2021

  * Zhi Wen Si
  * Longfei Yin
  * Bruno Clerckx

This paper studies the precoder design problem of achieving max-min fairness (MMF) amongst users in multigateway multibeam satellite
communication systems with feeder link interference. We propose a beamforming strategy based on a newly introduced transmission scheme known
as rate-splitting multiple access (RSMA). RSMA relies on multi-antenna rate-splitting at the transmitter and successive ... [Show full
abstract] interference cancellation (SIC) at the receivers, such that the intended message for a user is split into a common part and a
private part and the interference is partially decoded and partially treated as noise. In this paper, we formulate the MMF problem subject
to per-antenna power constraints at the satellite for the system with imperfect channel state information at the transmitter (CSIT). We also
consider the case of two-stage precoding which is assisted by on-board processing (OBP) at the satellite. Numerical results obtained through
simulations for RSMA and the conventional linear precoding method are compared. When RSMA is used, MMF rate gain is promised and this gain
increases when OBP is used. RSMA is proven to be promising for multigateway multibeam satellite systems whereby there are various practical
challenges such as feeder link interference, CSIT uncertainty, per-antenna power constraints, uneven user distribution per beam and frame-
based processing.

Read more

Preprint

### Rate-Splitting Multiple Access for Multigateway Multibeam Satellite Systems with Feeder Link Interfe...

February 2021

  * Zhi Wen Si
  * Longfei Yin
  * Bruno Clerckx

This paper studies the precoder design problem of achieving max-min fairness (MMF) amongst users in multigateway multibeam satellite
communication systems with feeder link interference. We propose a beamforming strategy based on a newly introduced transmission scheme known
as rate-splitting multiple access (RSMA). RSMA relies on multi-antenna rate-splitting at the transmitter and successive ... [Show full
abstract] interference cancellation (SIC) at the receivers, such that the intended message for a user is split into a common part and a
private part and the interference is partially decoded and partially treated as noise. In this paper, we formulate the MMF problem subject
to per-antenna power constraints at the satellite for the system with imperfect channel state information at the transmitter (CSIT). We also
consider the case of two-stage precoding which is assisted by on-board processing (OBP) at the satellite. Numerical results obtained through
simulations for RSMA and the conventional linear precoding method are compared. When RSMA is used, MMF rate gain is promised and this gain
increases when OBP is used. RSMA is proven to be promising for multigateway multibeam satellite systems whereby there are various practical
challenges such as feeder link interference, CSIT uncertainty, per-antenna power constraints, uneven user distribution per beam and frame-
based processing.

Read more

Preprint

### Rate-Splitting Multiple Access for Multigateway Multibeam Satellite Systems with Feeder Link Interfe...

February 2021

  * Zhi Wen Si
  * Longfei Yin
  * Bruno Clerckx

This paper studies the precoder design problem of achieving max-min fairness (MMF) amongst users in multigateway multibeam satellite
communication systems with feeder link interference. We propose a beamforming strategy based on a newly introduced transmission scheme known
as rate-splitting multiple access (RSMA). RSMA relies on multi-antenna rate-splitting at the transmitter and successive ... [Show full
abstract] interference cancellation (SIC) at the receivers, such that the intended message for a user is split into a common part and a
private part and the interference is partially decoded and partially treated as noise. In this paper, we formulate the MMF problem subject
to per-antenna power constraints at the satellite for the system with imperfect channel state information at the transmitter (CSIT). We also
consider the case of two-stage precoding which is assisted by on-board processing (OBP) at the satellite. Numerical results obtained through
simulations for RSMA and the conventional linear precoding method are compared. When RSMA is used, MMF rate gain is promised and this gain
increases when OBP is used. RSMA is proven to be promising for multigateway multibeam satellite systems whereby there are various practical
challenges such as feeder link interference, CSIT uncertainty, per-antenna power constraints, uneven user distribution per beam and frame-
based processing.

Read more

Preprint

Preprint

February 2021

This paper studies the precoder design problem of achieving max-min fairness (MMF) amongst users in multigateway multibeam satellite
communication systems with feeder link interference. We propose a beamforming strategy based on a newly introduced transmission scheme known
as rate-splitting multiple access (RSMA). RSMA relies on multi-antenna rate-splitting at the transmitter and successive ... [Show full
abstract] interference cancellation (SIC) at the receivers, such that the intended message for a user is split into a common part and a
private part and the interference is partially decoded and partially treated as noise. In this paper, we formulate the MMF problem subject
to per-antenna power constraints at the satellite for the system with imperfect channel state information at the transmitter (CSIT). We also
consider the case of two-stage precoding which is assisted by on-board processing (OBP) at the satellite. Numerical results obtained through
simulations for RSMA and the conventional linear precoding method are compared. When RSMA is used, MMF rate gain is promised and this gain
increases when OBP is used. RSMA is proven to be promising for multigateway multibeam satellite systems whereby there are various practical
challenges such as feeder link interference, CSIT uncertainty, per-antenna power constraints, uneven user distribution per beam and frame-
based processing.

Article

### Bulk transfer protocols on satellite link - Study within the OSI reference model

January 1983

  * I. Valet

Since satellite systems, such as TELECOM1 in France, are available for data transmission, new protocols need to be designed to fit the
requirements of satellite communication systems and to offer specific facilities to the users. The main features of these new transmission
protocols, as they have been specified by NADIR studies, are described. Next, the reasons for choosing to study these ... [Show full
abstract] protocols within the OSI Reference Model are explained. A detailed study about introducing the protocol mechanisms described above
in the OSI Reference model layers is then presented. Different approaches are presented, and the solutions studied are appraised in terms of
efficiency, and of conformity to the OSI Reference Model. Finally, the experiments planned by NADIR are mentionned.

Read more

Article

### Bulk transfer protocols on satellite link - Study within the OSI reference model

January 1983

  * I. Valet

Since satellite systems, such as TELECOM1 in France, are available for data transmission, new protocols need to be designed to fit the
requirements of satellite communication systems and to offer specific facilities to the users. The main features of these new transmission
protocols, as they have been specified by NADIR studies, are described. Next, the reasons for choosing to study these ... [Show full
abstract] protocols within the OSI Reference Model are explained. A detailed study about introducing the protocol mechanisms described above
in the OSI Reference model layers is then presented. Different approaches are presented, and the solutions studied are appraised in terms of
efficiency, and of conformity to the OSI Reference Model. Finally, the experiments planned by NADIR are mentionned.

Read more

Article

### Bulk transfer protocols on satellite link - Study within the OSI reference model

January 1983

  * I. Valet

Since satellite systems, such as TELECOM1 in France, are available for data transmission, new protocols need to be designed to fit the
requirements of satellite communication systems and to offer specific facilities to the users. The main features of these new transmission
protocols, as they have been specified by NADIR studies, are described. Next, the reasons for choosing to study these ... [Show full
abstract] protocols within the OSI Reference Model are explained. A detailed study about introducing the protocol mechanisms described above
in the OSI Reference model layers is then presented. Different approaches are presented, and the solutions studied are appraised in terms of
efficiency, and of conformity to the OSI Reference Model. Finally, the experiments planned by NADIR are mentionned.

Read more

Article

### Bulk transfer protocols on satellite link - Study within the OSI reference model

January 1983

  * I. Valet

Since satellite systems, such as TELECOM1 in France, are available for data transmission, new protocols need to be designed to fit the
requirements of satellite communication systems and to offer specific facilities to the users. The main features of these new transmission
protocols, as they have been specified by NADIR studies, are described. Next, the reasons for choosing to study these ... [Show full
abstract] protocols within the OSI Reference Model are explained. A detailed study about introducing the protocol mechanisms described above
in the OSI Reference model layers is then presented. Different approaches are presented, and the solutions studied are appraised in terms of
efficiency, and of conformity to the OSI Reference Model. Finally, the experiments planned by NADIR are mentionned.

Read more

Article

Article

January 1983

Since satellite systems, such as TELECOM1 in France, are available for data transmission, new protocols need to be designed to fit the
requirements of satellite communication systems and to offer specific facilities to the users. The main features of these new transmission
protocols, as they have been specified by NADIR studies, are described. Next, the reasons for choosing to study these ... [Show full
abstract] protocols within the OSI Reference Model are explained. A detailed study about introducing the protocol mechanisms described above
in the OSI Reference model layers is then presented. Different approaches are presented, and the solutions studied are appraised in terms of
efficiency, and of conformity to the OSI Reference Model. Finally, the experiments planned by NADIR are mentionned.

Article

### Rate-Splitting Multiple Access for Multigateway Multibeam Satellite Systems With Feeder Link Interfe...

March 2022 · IEEE Transactions on Communications

  * Zhi Wen Si
  * Longfei Yin
  * Bruno Clerckx

This paper studies the precoder design problem of achieving max-min fairness (MMF) amongst users in multigateway multibeam satellite
communication systems with feeder link interference. We propose a beamforming strategy based on a newly introduced transmission scheme known
as rate-splitting multiple access (RSMA). RSMA relies on multi-antenna rate-splitting at the transmitter and successive ... [Show full
abstract] interference cancellation (SIC) at the receivers, such that the intended message for a user is split into a common part and a
private part and the interference is partially decoded and partially treated as noise. In this paper, we formulate the MMF problem subject
to per-antenna power constraints at the satellite for the system with imperfect channel state information at the transmitter (CSIT). We also
consider the case of two-stage precoding which is assisted by on-board processing (OBP) at the satellite. Numerical results obtained through
simulations for RSMA and the conventional linear precoding method are compared. When RSMA is used, MMF rate gain is promised and this gain
increases when OBP is used. RSMA is proven to be promising for multigateway multibeam satellite systems whereby there are various practical
challenges such as feeder link interference, CSIT uncertainty, per-antenna power constraints, uneven user distribution per beam and frame-
based processing.

Read more

Article

### Rate-Splitting Multiple Access for Multigateway Multibeam Satellite Systems With Feeder Link Interfe...

March 2022 · IEEE Transactions on Communications

  * Zhi Wen Si
  * Longfei Yin
  * Bruno Clerckx

This paper studies the precoder design problem of achieving max-min fairness (MMF) amongst users in multigateway multibeam satellite
communication systems with feeder link interference. We propose a beamforming strategy based on a newly introduced transmission scheme known
as rate-splitting multiple access (RSMA). RSMA relies on multi-antenna rate-splitting at the transmitter and successive ... [Show full
abstract] interference cancellation (SIC) at the receivers, such that the intended message for a user is split into a common part and a
private part and the interference is partially decoded and partially treated as noise. In this paper, we formulate the MMF problem subject
to per-antenna power constraints at the satellite for the system with imperfect channel state information at the transmitter (CSIT). We also
consider the case of two-stage precoding which is assisted by on-board processing (OBP) at the satellite. Numerical results obtained through
simulations for RSMA and the conventional linear precoding method are compared. When RSMA is used, MMF rate gain is promised and this gain
increases when OBP is used. RSMA is proven to be promising for multigateway multibeam satellite systems whereby there are various practical
challenges such as feeder link interference, CSIT uncertainty, per-antenna power constraints, uneven user distribution per beam and frame-
based processing.

Read more

Article

### Rate-Splitting Multiple Access for Multigateway Multibeam Satellite Systems With Feeder Link Interfe...

March 2022 · IEEE Transactions on Communications

  * Zhi Wen Si
  * Longfei Yin
  * Bruno Clerckx

This paper studies the precoder design problem of achieving max-min fairness (MMF) amongst users in multigateway multibeam satellite
communication systems with feeder link interference. We propose a beamforming strategy based on a newly introduced transmission scheme known
as rate-splitting multiple access (RSMA). RSMA relies on multi-antenna rate-splitting at the transmitter and successive ... [Show full
abstract] interference cancellation (SIC) at the receivers, such that the intended message for a user is split into a common part and a
private part and the interference is partially decoded and partially treated as noise. In this paper, we formulate the MMF problem subject
to per-antenna power constraints at the satellite for the system with imperfect channel state information at the transmitter (CSIT). We also
consider the case of two-stage precoding which is assisted by on-board processing (OBP) at the satellite. Numerical results obtained through
simulations for RSMA and the conventional linear precoding method are compared. When RSMA is used, MMF rate gain is promised and this gain
increases when OBP is used. RSMA is proven to be promising for multigateway multibeam satellite systems whereby there are various practical
challenges such as feeder link interference, CSIT uncertainty, per-antenna power constraints, uneven user distribution per beam and frame-
based processing.

Read more

Article

### Rate-Splitting Multiple Access for Multigateway Multibeam Satellite Systems With Feeder Link Interfe...

March 2022 · IEEE Transactions on Communications

  * Zhi Wen Si
  * Longfei Yin
  * Bruno Clerckx

This paper studies the precoder design problem of achieving max-min fairness (MMF) amongst users in multigateway multibeam satellite
communication systems with feeder link interference. We propose a beamforming strategy based on a newly introduced transmission scheme known
as rate-splitting multiple access (RSMA). RSMA relies on multi-antenna rate-splitting at the transmitter and successive ... [Show full
abstract] interference cancellation (SIC) at the receivers, such that the intended message for a user is split into a common part and a
private part and the interference is partially decoded and partially treated as noise. In this paper, we formulate the MMF problem subject
to per-antenna power constraints at the satellite for the system with imperfect channel state information at the transmitter (CSIT). We also
consider the case of two-stage precoding which is assisted by on-board processing (OBP) at the satellite. Numerical results obtained through
simulations for RSMA and the conventional linear precoding method are compared. When RSMA is used, MMF rate gain is promised and this gain
increases when OBP is used. RSMA is proven to be promising for multigateway multibeam satellite systems whereby there are various practical
challenges such as feeder link interference, CSIT uncertainty, per-antenna power constraints, uneven user distribution per beam and frame-
based processing.

Read more

Article

Article

March 2022 · IEEE Transactions on Communications

This paper studies the precoder design problem of achieving max-min fairness (MMF) amongst users in multigateway multibeam satellite
communication systems with feeder link interference. We propose a beamforming strategy based on a newly introduced transmission scheme known
as rate-splitting multiple access (RSMA). RSMA relies on multi-antenna rate-splitting at the transmitter and successive ... [Show full
abstract] interference cancellation (SIC) at the receivers, such that the intended message for a user is split into a common part and a
private part and the interference is partially decoded and partially treated as noise. In this paper, we formulate the MMF problem subject
to per-antenna power constraints at the satellite for the system with imperfect channel state information at the transmitter (CSIT). We also
consider the case of two-stage precoding which is assisted by on-board processing (OBP) at the satellite. Numerical results obtained through
simulations for RSMA and the conventional linear precoding method are compared. When RSMA is used, MMF rate gain is promised and this gain
increases when OBP is used. RSMA is proven to be promising for multigateway multibeam satellite systems whereby there are various practical
challenges such as feeder link interference, CSIT uncertainty, per-antenna power constraints, uneven user distribution per beam and frame-
based processing.

Last Updated: 06 Aug 2025

Last Updated: 06 Aug 2025

Last Updated: 06 Aug 2025

Interested in research on Satellite Communication?

Join ResearchGate to discover and stay up-to-date with the latest research from leading experts in **Satellite Communication** and many
other scientific topics.

Join for free

Interested in research on Satellite Communication?

Join ResearchGate to discover and stay up-to-date with the latest research from leading experts in **Satellite Communication** and many
other scientific topics.

Join for free

Interested in research on Satellite Communication?

Join ResearchGate to discover and stay up-to-date with the latest research from leading experts in **Satellite Communication** and many
other scientific topics.

Join for free

Interested in research on Satellite Communication?

Join ResearchGate to discover and stay up-to-date with the latest research from leading experts in **Satellite Communication** and many
other scientific topics.

Join for free

Interested in research on Satellite Communication?

Join ResearchGate to discover and stay up-to-date with the latest research from leading experts in **Satellite Communication** and many
other scientific topics.

Join for free

Interested in research on Satellite Communication?

Join ResearchGate to discover and stay up-to-date with the latest research from leading experts in **Satellite Communication** and many
other scientific topics.

Interested in research on Satellite Communication?

Join ResearchGate to discover and stay up-to-date with the latest research from leading experts in **Satellite Communication** and many
other scientific topics.

Interested in research on Satellite Communication?

Join ResearchGate to discover and stay up-to-date with the latest research from leading experts in **Satellite Communication** and many
other scientific topics.

Join for free

Join for free

**ResearchGate iOS App**

Get it from the App Store now.

Install

Keep up with your stats and more

Access scientific knowledge from anywhere

**ResearchGate iOS App**

Get it from the App Store now.

Install

Keep up with your stats and more

Access scientific knowledge from anywhere

**ResearchGate iOS App**

Get it from the App Store now.

Install

Keep up with your stats and more

Access scientific knowledge from anywhere

**ResearchGate iOS App**

Get it from the App Store now.

Install

**ResearchGate iOS App**

Get it from the App Store now.

Install

**ResearchGate iOS App**

Get it from the App Store now.

**ResearchGate iOS App**

Get it from the App Store now.

**ResearchGate iOS App**

**ResearchGate iOS App**

Get it from the App Store now.

Get it from the App Store now.

Install

Keep up with your stats and more

Keep up with your stats and more

Keep up with your stats and more

Keep up with your stats and more

Access scientific knowledge from anywhere

Access scientific knowledge from anywhere

Access scientific knowledge from anywhere

Access scientific knowledge from anywhere

ArticlePDF Available

This person is not on ResearchGate, or hasn't claimed this research yet.

Download full-text PDFRead full-textDownload full-text PDFRead full-textDownload citation Copy link Link copied Copy link Link copied

Read full-text

Read full-text

Download citation

Copy link Link copied

Copy link Link copied

Join for free

nalysis of satellite communication  f Technology, Beijing, China,100043  At present, the link budget of satellite systems has become an
essential part of the At present, the link budget of satellite systems has become an essential part of the link budget of satellite systems
has become an essential part of the atellite systems has become an essential part of the atellite communication systems. Through the link
budget, the ation equipment and the loss of signal attenuation and interference on can be comprehensively analysed, and the equipment
resource configuration user's communication capacity nts while leaving appropriate margins. This study aims to explore the link of the
satellite communication system. Firstly, the research nce of satellite communication links are introduced, and the nd advantages of other
communication systems are analysed and compared from he main factors affecting the link budget, such as path loss, related -to-noise ratio,
were mainly discussed using the parameter to-noise ratio, were mainly discussed using the parameter -noise ratio, were mainly discussed
using the parameter noise ratio, were mainly discussed using the parameter  were mainly discussed using the parameter  comparative analysis.
Then, from the perspective of channel s of satellite link budget, including signal-to-noise ratio, code ncluding signal-to-noito-se ratio,
code applications. applications. words: satellite systems, link budget, signal transmission, Modulation optimisation,  satellite systems,
link budget, signal transmission, Modulation optimisation, satellite systems, link budget, signal transmission, Modulation optimisation, k
budget, signal transmission, Modulation optimisation, . Introduction flecting radio waves between multiple ground lising artificial earth
satellites as relay stations. ication has the following  is long, and the cost of building the station has xible networking is convenient
for ions and large communication capacity. Then another characteristic is that the reliable. Finally, the last notable feature is good  2023
The Authors.  This  is  an  open  access  article  distributed  under  the  terms  of  the  Creative  Commons  Attribution  License  4.0
communication has developed rapidly in recent years and has become one of the cation, playing an essential role in satellite television,
roadcasting, communication and multimedia systems. When carrying out satellite communication, arrying out satellite communication, ial basis
for satellite users to ensure  te link system, it is necessary to calculate the link and reasonably equip t is necessary to calculate the
link and reasonably equip so save costs. be summarised as a basis for weighing gains and losses s a basis for weighing gains and losses e
overall link process. parameters and influencing factors  Basic icpath loss Free space path loss. The basic path loss mainly covers two
parts: free space propagation loss ers two parts: free space propagation loss llite-ground links and shadow fading [2].  ground links and
shadow fading [2].  propagate in free space in the form of electromagnetic waves. The energy of  propagation process will spread with the
increase of propagation ted is called free space path loss. The propagation distance of  (km), the carrier frequency is  (GHz), and the
free space path loss is  (dB) can  (km), the carrier frequency is  (GHz), and the free space path loss is  (dB) can (km), the
carrier frequency is  (GHz), and the free space path loss is  (dB) can  (GHz), and the free space path loss is  (dB) can 
(GHz), and the free space path loss is  (dB) can  (GHz), and the free space path loss is  (dB) can (GHz), and the free space path
loss is  (dB) can ace path loss is  (dB) can  (dB) can (dB) can  (,) = 32.45 +20 () + 20 () (1) (,) = 32.45
+20 () + 20 () (1) ,) = 32.45 +20 () + 20 () (1) ) = 32.45 +20 () + 20 () (1) ) = 32.45 +20 () + 20 () (1)
= 32.45 +20 () + 20 () (1) .45 +20 () + 20 () (1)  +20 () + 20 () (1)  () + 20 () (1) ) + 20 () (1) ) + 20
() (1) ) + 20 () (1)  + 20 () (1)  () (1) ) (1)  (1)  (1) -ground communication systems, the distance from the satellite  can
be determined by ground communication systems, the distance from the satellite  can be determined by  can be determined by  can be
determined by can be determined by titude  (km) and the elevation angle  (°) can be expressed as  (°) can be expressed as xpressed
as ==sinn+ℎ+ℎℎ+ 2ℎ 2ℎ.  (2) .  (2) .  (2)  (2)  is 6371km.  is 6371km.  is 6371km. is 6371km.  Shadow fading
refers to the signal fading caused by enormous obstacles signal fading caused by enormous obstacles tellite wireless signal transmission.
The shadow fading measured in dB, is a normal distribution with a  : ~(0, ~~(0,  ) (3)  (3)  (3) N represents a
normal distribution. gate in the air. Atmospheric attenuation is istance, weather conditions, etc. For example, as the frequency tenuation
increases. In severe weather conditions such as thunderstorms and ze, atmospheric attenuation is more serious [3]. n is more serious [3].
Carrier signal-to-noise ratio to-noise ratio-to-noise ratio is the ratio of useful signal power to noise signal power (in the same frequency
to-noise ratio is the ratio of useful signal power to noise signal power (in the same frequency  SNR is the decisive factor for whether we
can accurately extract useful information ly extract useful information epresentation that represents the ratio of signal each bit of time.
Different signal modulation methods have -to-to-noise ratios. That is, the bit error rate performance that can be achieved is different,
tios. That is, the bit error rate performance that can be achieved is different, es.  tion method in satellite communications, If the
required  is not higher than10, The required signal [/] is 9.598dB. This value is usually 10dB , The required signal [/] is
9.598dB. This value is usually 10dB /] is 9.598dB. This value is usually 10dB /] is 9.598dB. This value is usually 10dB /] is
9.598dB. This value is usually 10dB ] is 9.598dB. This value is usually 10dB ] is 9.598dB. This value is usually 10dB ] is 9.598dB. This
value is usually 10dB s value is usually 10dB e communication link budget. Simplified handling of interference estimation andling of
interference estimation link and downlink, factors such as -polarization interference, adjacent satellite interference, and intermodulation
interference should polarization interference, adjacent satellite interference, and intermodulation interference should nt satellite
interference, and intermodulation interference should -polarization interference, the ratio of the power spectral polarization interference,
the ratio of the power spectral  interfered signal to that of the interference signal, as well as the comprehensive effects of interference
signal, as well as the comprehensive effects of ld be  two polarisation transceivers have the same operating status, and both and both rier-
to-interference ratio to-interference ratio -polarization interference can be simplified as the comprehensive impact of the antenna
polarization interference can be simplified as the comprehensive impact of the antenna simplified as the comprehensive impact of the antenna
ent satellite interference, downlink interference plays a erference, downlink interference plays a jacent satellite interference is
determined by the ratio of the downlink EIRP ite and the difference in off-axis gain of the receaxis gaiving ximum receiving gain of the
ground antenna pointing to the ff-axis receiving gain pointing to the adjacent satellite). The calculation of the above axis receiving gain
pointing to the adjacent satellite). The calculation of the above  the adjacent satellite). The calculation of the above is difficult to
obtain accurate results due to insufficient data. As the impact of t is limited, a simplified estimation method is usually adopted, link and
then subtracts 0.5 to 2dB t all. The link budget estimation result obtained in this way results calculated by various satellite  Coding
analysis  Overall overview tellite communication systems, in order to improve the transmission quality of information rformance of the
system, bit error rate and channel coding is usually used. Due to the d interference in the actual channel, bit errors will inevitably occur
during it errors will inevitably occur during ryless channels, noise affects each transmission element independently and eceived sequence.
The use of forward use of forward orward tively correct such errors. t, code in satellite communication is BCH code, and the multi-base base
ional codes with too long a constraint length, in the case that the bit w, the convolutional code and Viterbi decoding algorithm are not
only simple in e for high information rates. They can be closely combined with demodulation high information rates. They can be closely
combined with demodulation ined with demodulation dulation detection threshold  -producing sequences of sent information through a linear,
finite-state shift -state shift state shift tegers n, k, and K description, where k/n represents the d bit); K is called the the -tuple in
the encoding shift register. The s memory. That is, the n-tuple produced by the convolution  function of the input k tuple but also a
function of the previous K-1 input ten take smaller values, and the ability and complexity of coding are -constraint length convolutional
codes with a code rate of constraint length convolutional codes with a code rate of  codes of FEC or cascade codes, and the reasons for this
analysis  -to-noise ratio, the shortto--constraint-length convolutioconstraint-nal code ket code of the same code rate, tation is simple,
and the decoding delay is not significant. crease rapidly with the further rther te, while the coding gain does not increase significantly.
Therefore, convolutional ss than 1/2 are rarely used. rmation rate, it is necessary to adopt a pattern  to adopt a pattern rformance. The
truncated convolutional code with a code rate of 1/2 has le, and the performance is better than other 1/V (v>2) es, so more 1/2 truncated
convolutional codes are used. The cut-off Shortcodes, together tional codes are used. The cut-off Shortcodes, together off Shortcodes,
together te adjustment [7]. Viterbi decoding lgebraic decoding and probabilistic sed at present because it needs to make full use of
convolutional d in satellite communication irements dreds of megabits per second, so it is especially suitable t is especially suitable
rrors in the satellite near-white noise channel [8]. ision (i.e., using a two-level quantisation decision) isation decision) s. an more
quantisation levels are used, the greater the the complexity of the decoder increases, and the soft decision gain ter than eight-level
quantisation, so eight-level quantisation is generally  so eight-level quantisation is generally and there is a soft decision gain of 2dB.
use ecoding has become almost a universal standard for satellite at/International China Excellent Master's Dissertation Full-text Database
No. 51, text Database No. 51, -540-48 INTELSAT IESS 308/309 standard, using a Viterbi  It provides very useful encoding gain, and its short
decoding delay and -rate encoded speech applications. For all encoding rates, its short rate encoded speech applications ent in bit t
multiplies the transmission rate, so the bandwidth consumed by the signal also doubles. In te, so the bandwidth consumed by the signal also
doubles. In f 7/8 provides the most appropriate performance improvement  major advantage of Viterbi's decoding method independent of the
data rate, and there is no significant threshold effect [9]. The reed-solomon code reed-Solomon code (R-S) is a linear grouping code based
on symbols on the finite field GF(2b); Solomon code (R-S) is a linear grouping code based on symbols on the finite field GF(2b); inear
grouping code based on symbols on the finite field GF(2b); h N=2b-1, an information symbol length of K, and a coding e that the minimum code
distance of the RS (N, K) code is d, then d=N-K+1,  is d, then d=N-K+1, K+1, -K). nd used as foreign codes are: nce characteristics and is a
maximum distance division code. ment decoding rule, which makes RS codes with longer nly achieve considerable coding gain at high bit rates
when you , it is desirable to use a more extended code. more extended code. built on a valid domain, it is convenient to integrate and l RS
code machine has reached hundreds of rthly, RS code has a strong ability to correct burst errors, and both the Viterbi decoder and rs, and
both the Viterbi decoder and l output errors are multi-burst errors, so it is very suitable for the RS decoder. r the RS decoder. y, the bit
error rate performance curve of the RS code on the AWGN channel is at E/N. Higher rection performance can only be reflected in the case of a
higher to-noise ratio, so it is mostly used as an external code [10]. summary ey technology to improve system performance; satellite
communication often  technology to achieve channel coding; this chapter first for  communication convolutional code and Viterbi decoding
give the principle and some cases of application, and introduce the cascade use of troduced and analysed. Conclusion ation and interference
losses in the process of radio wave transmission and e main influencing factors to meet the communication capacity and quality requirements
users while leaving appropriate margins. This paper does not carry out a specific quantitative analysis ppropriate margins. This paper does
not carry out a specific quantitative analysis ideration of the above factors. Then, the important coding onal code, Viterbi decoding, and
The Reed-rovides a theoretical basis and practical reference for the design and performance lite communication systems. However, for each
channel coding method, an exact ate formula cannot be given like the modulation method, nor can only the theoretical curve be ike the
modulation method, nor can only the theoretical curve be it, the better. Still, the lexity of the equipment should be  technology continues
to advance, satellite communication is becoming d efficient. High-throughput satellite systems with flexible coverage and low cost per
throughput satellite systems with flexible coverage and low cost per ystems with flexible coverage and low cost per the development of
higher frequency bands and diversified -beam antennas and communication loads is also contributing to the growth ith the continuous
breakthrough of cutting-edge technology, munication will continue to evolve in a more intelligent direction in the future. Li Zhiguo; WEI
Ying; Command Information System and Technology, 2014(01 VO 5): 73-76+82. nformation System and Technology, 2014(01 VO 5): 73-76+82. LI
Wenna. Research on key technology of small satellite communication system[D/OL].Nanjing  technology of small satellite communication
system[D/OL].Nanjing /OL].Nanjing  Influence of antenna characteristics on antenna noise temperature and system signal-to-noise cteristics
on antenna noise temperature and system signal-to-noise to-noise try, 1961, SET-7(3): 71–79. Ning Haibin. Radio and Television Information,
2010(6): 87–91. (6): 87–91.  MENG Hui, WANG Jianfeng, XU Yachong. Development of link budget software package for velopment of link budget
software package for orbit satellite communication system[J].Digital Communication World, 2012(7): 65–68. ite communication
system[J].Digital Communication World, 2012(7): 65–68.  H. Attar, E. S. Abass, M. Al-Nairat and A. Alrosan, "Convolutionally coded Wideband
Code munication System," 2022 International  Artificial Intelligence (EICEEAI), Zarqa, oi: 10.1109/EICEEAI56378.2022.10050493. 493. Yeon-Mo
Yang, Soeun Kim and C. G. Lee, "Performance of an indoor optical wireless oor optical wireless ing," 2012 Photonics Global :
10.1109/PGC.2012.6457969.  R. Samy and A. Mahran, "Efficient Decoding of RSCC over Ka-band Satellite Channel in Severe of RSCC over Ka-band
Satellite Channel in Severe ational Conference on Electrical Engineering i: 10.1109/ICEENG45378.2020.9171745.  T. Sakai, K. Kobayashi, S.
Kubota, M. Morikura and S. Kato, "Soft-decision Viterbi decoding rikura and S. Kato, "Soft-decision Viterbi decoding decision Viterbi
decoding rbi decoding -beam mobile satellite communication systems," in IEEE beam mobile satellite communication systems," in IEEE e
satellite communication systems," in IEEE munications, vol. 13, no. 2, pp. 285-290, Feb. 1995, doi Y. Liu, Y. Guan, J. Zhang, G. Wang and Y.
Zhang, "Reed-Solomon Codes for Satellite ang and Y. Zhang, "Reed-Solomon Codes for Satellite mation and Systems ie, China, 2009, pp.
246-249, doi: 10.1109/CASE.2009.30. -249, doi: 10.1109/CASE.2009.30. 249, doi: 10.1109/CASE.2009.30.

Conference PaperFull-text availableNov 2022 Hani Attar Hani AttarEman S. AbassEman S. Abass Mohammad Al-Nairat Mohammad Al-Nairat Ayat
Alrosan Ayat AlrosanViewConference PaperJul 2020 Ramy Samy Ramy Samy Ashraf Mahran Ashraf MahranViewConference PaperDec 2012 Yeon-Mo Yang
Yeon-Mo Yang Soeun Kim Soeun Kim Chung Ghiu Lee Chung Ghiu LeeThe optical wireless communication attracts much attention as an option for
the indoor mobile communication technology. It utilizes the optical transmitter as a carrier source and photodiodes in the transmitted
wavelength range as a signal detector. An indoor optical wireless communication system using convolutional coding is demonstrated by
computer simulation. The data stream is coded into a convolutional code and then modulates the light from a optical transmitter. In this
paper, we consider the convolutional encoding with k=1, n=2, K=3. In the receiver, a photodiode senses the optical signals transmitted from
the optical transmitter and the received electrical signal is amplified. And then, the digital data is decoded. The simulation results show
that the BER performance is improved by the convolutional encoding/decoding algorithm. The soft decision algorithm provides the BER
improvement of approximately 2 dB compared to the hard decision algorithm.ViewShow abstractShow abstractArticleJul 2009Yongmei LiuYongmei
LiuYong GuanYong Guan Jie Zhang Jie ZhangYan ZhangYan ZhangIn the fields of mobile phone and satellite communications, the quality of data
transmission is required highly. In view of the hard space environment of high radiation for satellite, the hardening of anti-radiation must
be considered during satellite communications for avoiding the phenomenon which influences communication or error, such as the SEU. Response
to the request of the Consultative committee for Space Data Systems (CCSDS) which adopts the approach of Reed-Solomon channel coding which
has a strong ability of signal error correction, the encoding form of RS (255,223) codes is analyzed and the error-correcting capabilities
of RS (255,223) is simulated. Experimental results show that RS (255,223) code can correct the 16 error characters synchronously.ViewShow
abstractShow abstractJan 2012Li WennaLi WennaJan 196171-79Jan 201087-91Ning HaibinNing HaibinJan 201265-68MengMengWang HuiWang
HuiJianfengJianfengYachong XuYachong XuFeb 1995IEEE J SEL AREA COMM285-290T SakaiT SakaiK KobayashiK KobayashiS KubotaS KubotaM MorikuraM
MorikuraS KatoS KatoArticleFull-text availableJune 2019 Zeliang An Zeliang AnGaojun SongGaojun SongHuihui ChenHuihui Chen delay in mobile
satellite communication system. To deal with the problem, this paper proposes an open-loop multi-beam joint precoding scheme. This state-of-
the-art strategy compensates for the drawbacks of the conventional precoding schemes. In addition, an optimal power allocation scheme is
also presented to put the system resource to good use and further eliminate the effects of inter-beam interference as well as channel
fading. Simulation results demonstrate substantial performance gains compared with traditional frequency reuse scheme.PreprintFebruary
2021Zhi Wen SiZhi Wen SiLongfei YinLongfei Yin Bruno Clerckx Bruno Clerckx interference cancellation (SIC) at the receivers, such that the
intended message for a user is split into a common part and a private part and the interference is partially decoded and partially treated
as noise. In this paper, we formulate the MMF problem subject to per-antenna power constraints at the satellite for the system with
imperfect channel state information at the transmitter (CSIT). We also consider the case of two-stage precoding which is assisted by on-
board processing (OBP) at the satellite. Numerical results obtained through simulations for RSMA and the conventional linear precoding
method are compared. When RSMA is used, MMF rate gain is promised and this gain increases when OBP is used. RSMA is proven to be promising
for multigateway multibeam satellite systems whereby there are various practical challenges such as feeder link interference, CSIT
uncertainty, per-antenna power constraints, uneven user distribution per beam and frame-based processing.ArticleJanuary 1983I. ValetI. Valet
protocols within the OSI Reference Model are explained. A detailed study about introducing the protocol mechanisms described above in the
OSI Reference model layers is then presented. Different approaches are presented, and the solutions studied are appraised in terms of
efficiency, and of conformity to the OSI Reference Model. Finally, the experiments planned by NADIR are mentionned.ArticleMarch 2022 · IEEE
Transactions on CommunicationsZhi Wen SiZhi Wen SiLongfei YinLongfei Yin Bruno Clerckx Bruno Clerckx interference cancellation (SIC) at the
receivers, such that the intended message for a user is split into a common part and a private part and the interference is partially
decoded and partially treated as noise. In this paper, we formulate the MMF problem subject to per-antenna power constraints at the
satellite for the system with imperfect channel state information at the transmitter (CSIT). We also consider the case of two-stage
precoding which is assisted by on-board processing (OBP) at the satellite. Numerical results obtained through simulations for RSMA and the
conventional linear precoding method are compared. When RSMA is used, MMF rate gain is promised and this gain increases when OBP is used.
RSMA is proven to be promising for multigateway multibeam satellite systems whereby there are various practical challenges such as feeder
link interference, CSIT uncertainty, per-antenna power constraints, uneven user distribution per beam and frame-based processing.Join for
freeInstall

# A review of link budget analysis of satellite communication systems

## Abstract

## Recommended publications

### Open-Loop Precoding Scheme for Multi-beam Mobile Satellite Communication Systems

### Rate-Splitting Multiple Access for Multigateway Multibeam Satellite Systems with Feeder Link Interfe...

### Bulk transfer protocols on satellite link - Study within the OSI reference model

### Rate-Splitting Multiple Access for Multigateway Multibeam Satellite Systems With Feeder Link Interfe...

