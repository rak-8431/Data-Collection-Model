# Budget Allocation for Power Networks Reliability Improvement: Game-Theoretic Approach



Hamzeh Davarikia
Electrical and Computer
Engineering Department
Louisiana State University
Baton Rouge, LA, USA



Masoud Barati
Electrical and Computer
Engineering Department
University of Pittsburgh
Pittsburgh, PA, USA



Yupo Chan
Systems Engineering Department
University of Arkansas at Little
Rock

Little Rock, AR, USA



Kamran Iqbal
Systems Engineering Department
University of Arkansas at Little
Rock

Little Rock, AR, USA



_**Abstract**_ **—Budget allocation for power system reliability**
**improvement is considered among the sophisticated problems**
**because of its nonlinear nature. This nonlinearity makes the**
**problem intractable for large-scale power systems. This paper**
**compares two approaches for budget allocation for power system**
**reliability improvement. The first method is the traditional one,**
**which suffers from the non-convexity and nonlinearity. In the**
**second approach, a linear zero-sum mixed-strategy game is**
**proposed where a limited budget is allocated among the network**
**elements based on the game variables along with an iterative**
**algorithm to find the solution. Both models are applied to the**
**modified RTBS system. The results show that while each strategy**
**adopts a different tactic for reliability improvement, both**
**strategies improve the system reliability to the same level for a**
**given budget.**


_**Keywords— Power system reliability, game theory, budget**_
_**allocation model, natural hazards.**_


I. I NTRODUCTION


Electric power network is among the most sophisticated
systems that have been evolved by engineering design. The
power system is always encountered the risks, including the
physical intrusion and the natural disasters [1], treats imposed
from the nature of the power networks like the dynamic
instability [2]-[4], oscillation of the grid-connected renewable
generation resources [5], [6] or other sort of components that are
always threaten the networks [7]-[11]. Different approaches
including data security enhancement [12], [13], optimization,
operational procedure and design of new approaches to mitigate
and protect counter measures are used to improve the reliability
and resiliency of the power grids [14]-[22]. Innovative and
effective protective algorithm and damping controller is
proposed to mitigate the oscillation of renewable generation
resources in the vicinity of series compensated lines in [6].
While there is a wealth of research dealing with optimization in
grid operation through the stochastic [14] or deterministic
approaches [15]-[18], but there is a little attraction to improve
power system resilience, or the reliability through the
optimization approaches. Salehi et. al [19] evaluated the
automated substation reliability with different configuration.
The power system resilience improvement sought through
network reconfiguration in [20], which can be considered as a
cost-effective redeem for bulk power system. This approach can



be utilized in case of extreme event or crafted attack to facilities
the power restoration [22] as a cost-effective approach.


Improving power systems reliability against such risks can
be achieved through the resource allocation models, which seek
to maximize statistical-reliability of the system [23]. The
system’s statistical-reliability is the probability that a source-tosink path exists in a system at a particular time instant, given the
network is only subject to statistical failures [24]. The
interpretation of this concept in the power systems context is to
define the probabilities that alternate paths between loads and
generators are available. To this end, we developed two
optimization models where network planner can recognize the
most invulnerable elements and allocate his limited resource in
the right place to improve network reliability.


Similar to our work, authors in [25] consider the power
network as the extensive system consisting of subsystems
connected in series and parallel. Power system reliability
improvement sought through forming trees of power flow paths,
which facilitate improving subsystem’s reliability. An integrated
optimization and simulation method is proposed in [26] that
nominates the facilities for the reliability improvement
considering the limited budget. The elaborate Monte Carlo
simulation approach along with an instance of the Genetic
Algorithm makes their model computationally expensive,
particularly in the case of large-scale power networks.


A nonlinear approach to power system reliability indices
improvement is discussed in [27]. While the nonlinearity is the
most prominent challenge of their model, ant colony
optimization method is employed to find solutions. A two-player
non-cooperative game is proposed by [28], where the router and
attacker are the players. While the attacker targets the most
critical link in the network, a router seeks to minimize the system
cost by changing the operation strategies. Similarly, [29]
proposed a game-theoretic approach, where the author
recognizes the essential power network’s facilities, which are
vulnerable to attack.


While investment planning against deliberate attack is quite
essential and attracts a considerable amount of attention among
researchers [29], there is a dearth of work in investment planning
against natural hazards in the power network, which happen
frequently [30]. In this paper, we propose models for improving


network resiliency to address the natural hazards problems. In
particular, our paper considers two analytical models: one, a
traditional improvement model, and two, a game-theoretic
model. In the first approach, a nonlinear model is proposed to
allocate the limited budget to the elements to maximize power
system statistical reliability. While this method can distribute the
budget efficiently among the components, the nonlinearity
results in an inefficient (or perhaps intractable) model for the
large-scale power network.


The second approach is a linear programming mixedstrategy zero-sum game, which assigns a portion of the budget
to the most vulnerable elements with an iterative algorithm. The
algorithm will continue until the budget is exhausted or system
reaches the desired reliability level. The modified RTBS test
system is employed to test the model’s performance, and the
results illustrate that with the same budget, the two approaches
improve the network reliability to the same level, albeit with
different strategies. The rest of this paper organized as follows:
section II proposes the traditional reliability improvement model
and explains the model with an illustrative example. Section III
discusses the game-theoretic model, forming the payoffs matrix,
the steps of algorithms and presents the case study. Finally,
Section IV gives the conclusion.


II. T RADITIONAL R ELIABILITY I MPROVEMENT M ODEL

The traditional nonlinear reliability improvement model is
proposed in this section. Fig. 1 shows the modified RTBS
system [31], where the reliability of generators and lines
demonstrated beside each element. This grid can be interpreted
as the network with multiple origins (O) and multiple
destinations (D), or Multi OD network in short. In this case, the
sources are generators G1 and G2, and the destinations are loads
L1-L4, and power traverses the paths between each OD.



𝑅 𝑂−𝐷 = 1 − ( 1 −𝑝 1 )( 1 −𝑝 2 ) … ( 1 −𝑝 𝑛 ) (1)

where 𝑝 𝑛 is the reliability of path 𝑛. For example, the paths
between G1 and L4 are:


P𝑎𝑡ℎ 1 = [1,2,4,3,5,6], 𝑝 1 = 𝑟 𝑔1 𝑟 3 𝑟 2 𝑟 4 𝑟 5 𝑟 7 = 0.461
P𝑎𝑡ℎ 2 = [1,2,4,5,6], 𝑝 2 = 𝑟 𝑔1 𝑟 3 𝑟 2 𝑟 6 𝑟 7 = 0.324
P𝑎𝑡ℎ 3 = [1,3,4,5,6], 𝑝 3 = 𝑟 𝑔1 𝑟 1 𝑟 4 𝑟 6 𝑟 7 = 0.412
P𝑎𝑡ℎ 4 = [1,3,5,6], 𝑝 4 = 𝑟 𝑔1 𝑟 1 𝑟 5 𝑟 7 = 0.71


Then, according to (1), reliability between generator 1 and
load 4 is:


𝑅 𝐺 1 −𝐿 4 = 1 −(1 −𝑟 𝑔1 𝑟 3 𝑟 2 𝑟 4 𝑟 5 𝑟 7 )(1 −𝑟 𝑔1 𝑟 3 𝑟 2 𝑟 6 𝑟 7 )
(1 −𝑟 𝑔1 𝑟 1 𝑟 4 𝑟 6 𝑟 7 )(1 −𝑟 𝑔1 𝑟 1 𝑟 5 𝑟 7 ) = 0.938
As can be seen in the abovementioned simple calculations,
power can traverse through four different paths from G1 to L4.
While each track is not highly reliable, the 𝑅 𝐺 1 −𝐿 4 is relatively
reliable because the paths are in parallel. Based on this concept,
we propose a resource allocation based Multi OD reliability
improvement model (2)-(6) where system planner can allocate
his limited budget to improve power network resiliency against
natural hazards and hence improve system reliability.



𝑅 𝑜𝑑 = 1 − ∏ (1 −𝑅 𝑜𝑑𝑝



∏ (1 −𝑅 𝑜𝑑𝑝 ) ; ∀𝑜∈𝐺, ∀𝑑∈𝐿 (6)

𝑝∈𝑃𝑎𝑡ℎ𝑠 𝑜𝑑



𝑝 )



max [1]

𝑁 𝑜𝑑



(2)
∑∑𝑅 𝑜𝑑
𝑜∈𝐺 𝑑∈𝐿



subject to


𝑟 𝑖 = 𝑟 𝑖0 + 𝑥 𝑖 ; ∀𝑖 ∈ 𝐸 (3)



∑𝑐 𝑖
𝑖∈𝐸



𝑥 𝑖 = 𝐵 [𝑅] (4)



0 ≤𝑟 𝑖 ≤1; ∀𝑖 ∈ 𝐸 (5)



G1













rg2=
0.85


L1





L3
L2


Fig. 1. Modified RTBS system


To calculate the statistical reliability between generators and
lodes, the possible routes between ODs is first enumerated.
Since the paths between an OD are in parallel, the OD reliability
of the system with n paths are calculated with the following
equation:



In the above equations 𝑁 𝑜𝑑 is the number of total ODs (8 in
our case study), 𝑅 𝑜𝑑 is the statistical-reliability between origin
𝑜 and destination 𝑑, 𝑟 𝑖 is the components reliability after
0
improvement 𝑥 𝑖 added to the initial reliability 𝑟 𝑖, 𝑐 𝑖 is the cost
of reliability improvement for element 𝑖, which are considered
as 1 for the lines and 2 for the generators, 𝑃𝑎𝑡ℎ𝑠 𝑜𝑑 is the set of
𝑝
paths between origin 𝑜 and destination 𝑑, 𝑅 𝑜𝑑 is the reliability
of path 𝑝 between origin 𝑜 and destination 𝑑, 𝐸 is the set of
system’s components, 𝐺 is the set of generators or origins, 𝐿 is
the set of loads or destinations, and 𝐵 is the total budget for
reliability improvement..


In the traditional model, the nonlinear equation (6) is used to
calculate reliability between each load-generation (OD), while
(2) serves as an index to measure the overall reliability of the
power system. Further, (3) is the reliability improvement
constraint, and (4) is the budget constraint for the reliability
improvement. Finally, the reliability of each (OD) is ensured to
be in 0-1 range by (5).


The modified RTBS reliability test system shown in Fig. 1
is employed in this section to show the model’s performance.
The first step is to enumerate all the paths between generators
and loads. Table I shows the paths between generators and loads
in the RTBS system, which forms the components of sets


𝑃𝑎𝑡ℎ𝑠 𝑜𝑑 . Table II displays the statistical-reliability between
generators and loads in each path shown in Table I, and Table
III demonstrates the overall reliability of each load and generator
before improvement, or when 𝐵 [𝑅] = 0 . The objective function
before improvement is 0.917. This is the normalized summation
of all ODs reliability, which is an 0-1 ranged index and stands
for the power system reliability.


TABLE I. P ATHS BETWEEN GENERATORS AND LOADS


**Loads (destinations)**



Fig. 2. Sensitivity of system’s reliability to budget increment


1



0.95


0.9














|L1|L2|L3|L4|
|---|---|---|---|
|{1,2}<br>{1,3,4,2}<br>{1,3,5,4,2}|{1,2,4,3}<br>{1,2,4,5,3}<br>{1,3}|{1,2,4}<br>{1,3,4}<br>{1,3,5,4}|{1,2,4,3,5,6}<br>{1,2,4,5,6}<br>{1,3,4,5,6}<br>|
|{2}|{2,1,3}<br>{2,4,3}<br>{2,4,5,3}|{2,1,3,4}<br>{2,1,3,5,4}<br>{2,4}|{1,3,5,6}<br>{2,1,3,4,5,6}<br>{2,1,3,5,6}<br>{2,4,3,5,6}<br>{2,4,5,6}|



TABLE II. S TATISTICAL - RELIABILITY OF OD PATHS - BEFORE

IMPROVEMENT


**Generator** **Load** 𝒑 𝟏 𝒑 𝟐 𝒑 𝟑 𝒑 𝟒



**G1**


**G2**



**L1** 0.733 0.591 0.388


**L2** 0.816 0.531 0.348


**L3** 0.584 0.742 0.487


**L4** 0.461 0.324 0.412 0.71


**L1** 0.85


**L2** 0.614 0.616 0.404


**L3** 0.677 0.558 0.366



**L4** 0.31 0.534 0.535 0.376


TABLE III. OD RELIABILITY     - BEFORE IMPROVEMENT

**L1** **L2** **L3** **L4**

**G1** 0.933 0.944 0.945 0.938


**G2** 0.85 0.912 0.91 0.907


To examine the model performance, reliability budget 𝐵 [𝑅] is
gradually increased from 0 to 1 with an interval of 0.1. Fig. 2
depicts the trend of system reliability improvement when the
budget is increasing. As can be seen, the system reliability
increased considerably when the budget is ranging from 0 to 0.4.
Fig. 3 shows sensitivity of each OD pair to the budget increment.
In this figure, the sharpest reliability increment belongs to the
𝑅 𝐺 2 −𝐿 1 where there is only one element on its path. While each
path has its own trend, the interesting characteristic of this figure
is that the reliability of the paths that originate from one
generator has almost the same trend.



0.85


0 0.2 0.4 0.6 0.8 1
Budget


Fig. 3. Sensitivity of OD reliabilities to budget increment


Fig. 4 shows the reliability improvement for each element in
a different budget. As can be seen 𝑟 1, 𝑟 𝑔1 𝑟 𝑔2 and 𝑟 3 got the
reliability improvement in the various amount of budget. One
can say these components are among the important elements
within the system. Interestingly, 𝑟 6, which has the lowest
reliability in the system did not receive any improvement
through the proposed model.



Fig. 4. Element’s reliability improvement in different budget


After this illustrative example, the next section proposes
a linear game-theoretic model for reliability budget
allocation model






III. . R ELIABILITY I MPROVEMENT M ODEL : G AME - THEORETIC

A PPROACH

While the model proposed in Section II allocates the budget
to the proper component, the nonlinearity of (6) may cause an
intractable problem for the large-scale power network. In this
section, a game-theoretic approach is proposed which helps the
system planner to recognize the most vulnerable elements
against natural hazards. To this end, a two-player zero-sum
mixed-strategy game between “Blue” (network planner) and
“Red” (Mother Nature) is established here, where Blue can
improve network resiliency with spending budget and players
can only target one component at a time.


Suppose that the overall network statistical reliability before
improvement is 𝑅 [0] . If Red destroys element, the statistical
reliability will decrease to 𝑅 𝑖′, and the associated damage to the
system reliability is (𝑅 [0] −𝑅 𝑖′ ). This damage is ranging from 0
to 1 since the 𝑅 𝑖′ is less than or equal to 𝑅 0 . In order to improve
system resiliency, we need a function that may evaluate the
invulnerability of the system. This can be achieved by defining
damage utility function as 𝑦 𝑖 = 1 −(𝑅 [0] −𝑅 𝑖′ ), which is a 0-1
ranged function that measures system invulnerability resulting
from a Blue decision.


The game payoffs, depicted in Fig. 5, shows the outcome of
a pure strategy game, i.e., the payoff allowed when Red and Blue
each pick a specific row and column strategy respectively. Let
us introduce the game variable 𝜓 𝑖 as the percentage of total
portion of budget consumed on component 𝑖 in a game. The
percentage of time Blue should adopt the strategy 𝜓 𝑖 to improve
reliability of component 𝑖 is attributed to a row of the game
matrix. In the payoff matrix, each row is the Blue’s strategy,
while each column indicates Red’s decisions. Blue protects and
Red tampers the component 𝑖 in the _i_ _[th ]_ row and _i_ _[th]_ column
respectively. Accordingly, the diagonal elements are those for
which Blue has already made hundred percent reliability
improvement strategies and hence they are totally invulnerable
to damage, while the off-diagonal elements in column 𝑖 indicate
the damage utility function when Red tampers component 𝑖.


𝒓 𝟏 𝒓 𝟐 𝒓 𝟑 𝒓 𝟒 𝒓 𝟓 𝒓 𝟔 𝒓 𝟕 𝒓 𝒈𝟏 𝒓 𝒈𝟐


𝒓 𝟏 1 𝑦 2 𝑦 3 𝑦 4 𝑦 5 𝑦 6 𝑦 7 𝑦 𝑔1 𝑦 𝑔2


𝒓 𝟐 𝑦 1 1 𝑦 3 𝑦 4 𝑦 5 𝑦 6 𝑦 7 𝑦 𝑔1 𝑦 𝑔2


𝒓 𝟑 𝑦 1 𝑦 2 1 𝑦 4 𝑦 5 𝑦 6 𝑦 7 𝑦 𝑔1 𝑦 𝑔2


𝒓 𝟒 𝑦 1 𝑦 2 𝑦 3 1 𝑦 5 𝑦 6 𝑦 7 𝑦 𝑔1 𝑦 𝑔2


𝒓 𝟓 𝑦 1 𝑦 2 𝑦 3 𝑦 4 1 𝑦 6 𝑦 7 𝑦 𝑔1 𝑦 𝑔2


𝒓 𝟔 𝑦 1 𝑦 2 𝑦 3 𝑦 4 𝑦 5 1 𝑦 7 𝑦 𝑔1 𝑦 𝑔2


𝒓 𝟕 𝑦 1 𝑦 2 𝑦 3 𝑦 4 𝑦 5 𝑦 6 1 𝑦 𝑔1 𝑦 𝑔2


𝒓 𝒈𝟏 𝑦 1 𝑦 2 𝑦 3 𝑦 4 𝑦 5 𝑦 6 𝑦 7 1 𝑦 𝑔2


𝒓 𝒈𝟐 𝑦 1 𝑦 2 𝑦 3 𝑦 4 𝑦 5 𝑦 6 𝑦 7 𝑦 𝑔1 1


Fig. 5. Payoff matrix for game-theoretic model



From the game matrix, the game value can be obtained by
calculating the expected value of each Red strategy. For
example, the expected value for the Red’s tampers on element
𝑟 2, corresponding to column 2, is 𝑦 2 (𝜓 1 � 𝜓 3 + 𝜓 4 � 𝜓 5 +
𝜓 6 � 𝜓 7 + 𝜓 𝑔1 � 𝜓 𝑔2 ) + 𝜓 2 . Based on the above explanation,
(7)-(9) shows the game-theoretic model, where 𝜐 is the value of
the game, which is equal to statistical-reliability of the system.


max 𝜐 (7)


subject to



Constraint (8) is the game constraints as explained above and
(9) enforces the game variables sum to 1, promising a mixedstrategy defensive game. The proposed game should repeat
iteratively to allocate the total budget to the elements or in order
to reach the desired reliability level. To this end, our proposed
algorithm is described as per the following steps.


_**Step 0**_ **:** set the iteration counter 𝑡= 0 .


_**Step 1**_ **:** 𝑟 𝑖 ← 𝑟 𝑖𝑡 . Calculate system reliability using (2) and
𝑡
obtain payoff matrix 𝑦 [𝑡] . Run the LP model (7)-(9) to obtain 𝜓 𝑖 .


_**Step 2**_ **:** 𝑡 � 𝑡+ 1 .Pump the budget 𝐵 [𝑡] until the first element
reaches to perfect reliability 1.00 using the following equation:
𝑟 𝑖𝑡 = 𝜓 𝑖𝑡−1 𝐵 𝑡 ⁄𝑐 𝑖 + 𝑟 𝑖𝑡−1 .


_**Step 3**_ **:** calculate the remaining budget by 𝐵 [𝑅] −∑𝐵 [𝑡] If the
total budget 𝐵 [𝑅] is not exhausted or the desire system reliability
is not achieved, go to _**Step 1**_, otherwise return the system
reliability 𝑟 𝑖 ← 𝑟 𝑖𝑡 .


The modified RTBS system is employed to demonstrate the
algorithm performance. The target is to have perfect reliability
1.00 based on (2). Table IV shows one iteration of the proposed
0
model. The column 𝑟 𝑖 simply displays the initial elements
reliability as shown in Fig.1. Column 𝑅 𝑖′ [0] shows the reliability
degradation as a result of damaging component 𝑖, which is
needed to calculate damage utility function shown in column
0 0
𝑦 𝑖 . According to _**Step 1**_, 𝜓 𝑖 are the game variables obtained
from LP problem (7)-(9). Now we can pump the budget 𝐵 [1]
based on the equation shown in _**Step 2**_ . To this end, the budget
is increased until the first element reaches its desired reliability.
In this case, by increasing the budget to 𝐵 [1] = 0.35, the 𝑟 𝑔1 is
the first elements that reaches to the perfect reliability of 1.00,
meanwhile there are some reliability improvement for 𝑟 7 and
𝑟 𝑔2 based on their game variable. At the end of iteration 1, the
system reliability jumped from 0.917 to 0.952. This procedure
is repeated six times, consuming total budget 1.00 and the
system reliability (2) reaches to the perfect value of 1.00.


Fig. 6 shows the cumulative reliability improvement for the
six iterations. As an instance, while the second iteration allocates
the budget equal to 0.205, the associated budget in the figure is
0.555, which is summation of 0.205 in the second iteration and
0.35 in the first iteration. As can be seen, while the budget and



𝜐≤ 𝑦 𝑖 ∑𝜓 𝑗
𝑖,𝑗∈𝐸

𝑖≠𝑗



+ 𝜓 𝑖 ; ∀𝑖∈𝐸 (8)



∑𝜓 𝑖
𝑖∈𝐸



= 1 (9)


system reliability target are similar to the case shown in Fig.4,
the game-theoretic model employed a different strategy rather
than the traditional model. The improvement results are clearly
visible in Fig.7, where a comparison between both models is
provided for each element.


TABLE IV. I NSTANCE OF ONE ITERATION OF THE PROPOSED METHOD


𝟎 ′ [𝟎] 𝟎 𝟎 𝟏
**Element** 𝒓 𝒊 𝑹 𝒊 𝒚 𝒊 𝝍 𝒊 𝒓 𝒊


𝒓 𝟏 0.897 0.707 0.79 0 0.897

𝒓 𝟐 0.797 0.763 0.846 0 0.797

𝒓 𝟑 0.805 0.784 0.867 0 0.805

𝒓 𝟒 0.909 0.804 0.887 0 0.909

𝒓 𝟓 0.966 0.804 0.887 0 0.966

𝒓 𝟔 0.617 0.86 0.943 0 0.617

𝒓 𝟕 0.9 0.687 0.77 0.002 0.901

𝒓 𝒈𝟏 0.91 0.447 0.53 0.512 1.000

𝒓 𝒈𝟐 0.85 0.47 0.553 0.486 0.935



Power system reliability improvement is among the most
sophisticated problems because of its nonlinear nature. This
nonlinearity makes the problem considerably complicated for
large-scale power systems. We define the reliability as the
availability of paths between loads and generators and propose
an index for overall system’s reliability based on the
normalized summation of all the routes between demands and

sources. Then we introduce two budget allocation models for
power grid reliability improvement, where the first model
follows traditional approach to reliability improvement and the
second model is a game-theoretic linear programming model.
In the first model, the limited budget is allocated to the elements
to maximize system reliability by nonlinear programming.
However, this approach is highly non-convex and non-linear
for large-scale problems, which commonly result in an
inefficient solution.

In the second method, we propose a linear two-player zerosum mixed-strategy game for the budget allocation problem.
This game should repeat iteratively using the proposed
algorithm until the budget is exhausted, or the reliability
reaches the desired level. The second approach is linear, and
hence convex, and promotes effective solutions even for the
large-scale power systems. The case studies run on the modified
RTBS systems shows the two approaches result in the same
reliability level for a given budget, albeit with a different
strategy. For the future work, one may apply the model to a
large-scale power network as well as further improve the
algorithm used in the game-theoretic approach.
Moreover, Mother Nature causes damage to an electric grid
as a matter of randomness. She is not an adversary and does not
cause damage deliberately. The zero-sum game used in this
paper treated her as an adversary, which is a conservative
consideration. One may address this issue using other than a
zero-sum game like a non-cooperative game, which will fit
Mother Nature role more accurately.


R EFERENCES



IV. C ONCLUSION









Fig. 6. Inctance of one iteration of the proposed method




[1] DAVARIKIA, Hamzeh, and Masoud BARATI. "A tri-level programming
model for attack-resilient control of power grids." Journal of Modern
Power Systems and Clean Energy (2018): 1-12.

[2] Davarikia, Hamzeh, Faycal Znidi, Mohammad Reza Aghamohammadi,
and Kamran Iqbal. "Identification of coherent groups of generators based
on synchronization coefficient." In Power and Energy Society General
Meeting (PESGM), 2016, pp. 1-5. IEEE, 2016.

[3] Znidi, Faycal, Hamzeh Davarikia, and Kamran Iqbal. "Modularity
clustering based detection of coherent groups of generators with generator
integrity indices." In Power & Energy Society General Meeting, 2017
IEEE, pp. 1-5. IEEE, 2017.

[4] H. Davarikia, M. Barati, F. Znidi, and K. Iqbal, "Real-Time Integrity
Indices in Power Grid: A Synchronization Coefficient Based Clustering
Approach," in _Power & Energy Society General Meeting, 2018 IEEE_,
2018, pp. 1-5: IEEE.

[5] F. Salehi, I. B. M. Matsuo and W. Lee, "Detection of Sub-Synchronous
Control Interaction (SSCI) Using Modal Identification Analysis and
FFT," 2018 North American Power Symposium (NAPS), Fargo, ND,
USA, 2018, pp. 1-5.

[6] Nia, Hamed Khalili, Farshid Salehi, Mandhir Sahni, Neeraj Karnik, and
Haiping Yin. "A filter-less robust controller for damping SSCI









Fig. 7. Inctance of one iteration of the proposed method


oscillations in wind power plants." In Power & Energy Society General
Meeting, 2017 IEEE, pp. 1-1. IEEE, 2017.

[7] L. Zhao, I. Matsuo, F. Salehi, Y. Zhou and W. Lee, "Development of a
Real-Time Web-Based Power Monitoring system for the substation of
petrochemical facilities," _2018 IEEE/IAS 54th Industrial and Commercial_
_Power Systems Technical Conference (I&CPS)_, Niagara Falls, ON, 2018,
pp. 1-6. doi: 10.1109/ICPS.2018.8369965

[8] F. Salehi, M. Sahni and W. Lee, "Arc Flash Study in large scale industrial
plant with internal generation and complex interconnected network,"
_2017 IEEE IAS Electrical Safety Workshop (ESW)_, Reno, NV, 2017, pp.
1-1.doi: 10.1109/ESW.2017.7914864.

[9] V. Jahangiri and M. M. Ettefagh, “Multibody Dynamics of a Floating
Wind Turbine Considering the Flexibility Between Nacelle and Tower,”
Int. J. Struct. Stab. Dyn., p. 1850085, Nov. 2017.

[10] V. Jahangiri, H. Mirab, R. Fathi, and M. M. Ettefagh, “TLP structural
health monitoring based on vibration signal of energy harvesting system,”
Lat. Am. J. Solids Struct., vol. 13, no. 5, 2016.

[11] H. Mirab, R. Fathi, V. Jahangiri, and M. Ettefagh, “Energy harvesting
from sea waves with consideration of airy and JONSWAP theory and
optimization of energy harvester parameters,” J. Mar., 2015.

[12] Orooji, Marmar, and Gerald M. Knapp. "Improving Suppression to
Reduce Disclosure Risk and Enhance Data Utility." IIE Annual
Conference. Proceedings. Institute of Industrial and Systems Engineers
(IISE), 2018.

[13] Orooji, Marmar, and Gerald M. Knapp. "A Novel Microdata Privacy
Disclosure Risk Measure." IIE Annual Conference. Proceedings. Institute
of Industrial and Systems Engineers (IISE), 2018.

[14] Sharafi Masouleh, Mahmoud, Farshid Salehi, Fatima Raeisi, Mojtaba
Saleh, Azade Brahman, and Abdollah Ahmadi. "Mixed-integer
programming of stochastic hydro self-scheduling problem in joint energy
and reserves markets." Electric Power Components and Systems 44, no.
7 (2016): 752-762.

[15] Liu, Xian, and Hamzeh Davarikia. "Optimal Power Flow with Disjoint
Prohibited Zones: New Formulation and Solutions." arXiv preprint
arXiv:1805.03769 (2018).

[16] Safdarian, F., M. M. Ardehali, and G. B. Gharehpetian. "Ramp Rate
Effect on Maximizing Profit of a Microgrid Using Gravitational Search
Algorithm." In Proceedings of The. 2014.

[17] Safdarian, Farnaz, and Mohammad Esmaeil Nazari. "Optimal tilt angle
and orientation for solar collectors in Iran." In Diagnostics for Electrical
Machines, Power Electronics and Drives (SDEMPED), 2015 IEEE 10th
International Symposium on, pp. 494-500. IEEE, 2015.

[18] Safdarian, Farnaz, Okan Ciftci, and Amin Kargarian. "A Time
Decomposition and Coordination Strategy for Power System MultiInterval Operation." arXiv preprint arXiv:1805.10185 (2018).

[19] Salehi, Farshid, Azade Brahman, Reza Keypour, and Wei-jen Lee.
"Reliability assessment of automated substation and functional
integration." In Industry Applications Society Annual Meeting, 2016
IEEE, pp. 1-7. IEEE, 2016.

[20] Dehghanian, Pooria. "Quantifying power system resilience improvement
through network reconfiguration in cases of extreme emergencies."
(2017).

[21] Dehghanian, Pooria, Semih Aslan, and Payman Dehghanian.
"Maintaining Electric System Safety through An Enhanced Network
Resilience." IEEE Transactions on Industry Applications (2018).

[22] Dehghanian, Pooria, and Semih Aslan. "Enhancing electric safety by
improving system resiliency in face of extreme emergencies." In
Electrical Safety Workshop (ESW), 2017 IEEE IAS, pp. 1-1. IEEE, 2017.

[23] Y. Chan, "Network throughput and reliability: Preventing hazards and
attacks through Gaming—Part I: Modeling," in Game Theoretic Analysis
of Congestion, Safety and SecurityAnonymous Springer, 2015, pp. 113139.

[24] D. Lyle, Y. Chan and E. Head, "Improving information-network
performance: reliability versus invulnerability," Iie Transactions, vol. 31,
(9), pp. 909-919, 1999.

[25] M. Čepin, Assessment of Power System Reliability: Methods and
Applications. Springer Science & Business Media, 2011.

[26] R. Sacaan et al, "Improving power system reliability through optimization
via simulation," in PowerTech, 2017 IEEE Manchester, 2017, pp. 1-6.

[27] Y. Massim et al, "Optimal design and reliability evaluation of multi-state
series-parallel power systems," Nonlinear Dyn., vol. 40, (4), pp. 309-321,
2005.




[28] X. Zhang and S. Mahadevan, "A Game Theoretic Approach to Network
Reliability Assessment," IEEE Trans. Reliab., vol. 66, (3), pp. 875-892,
2017.

[29] Davarikia, Hamzeh. "Investment plan against malicious attacks on power
networks: multilevel game-theoretic models with shared cognition." PhD
diss., University of Arkansas at Little Rock, 2017.

[30] M. Panteli and P. Mancarella, "Modeling and evaluating the resilience of
critical electrical power infrastructure to extreme weather events," IEEE
Systems Journal, 2015.

[31] Kumar, T. Bharath, O. Chandra Sekhar, and M. Ramamoorty. "Reliability
modelling of power system components through electrical circuit
approach." Journal of Electrical Engineering 16 (2016): 232-239.


