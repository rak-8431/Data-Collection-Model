# **Fortify Your Defenses: Strategic Budget Allocation to Enhance Power Grid** Cybersecurity [*]

**Rounak Meyur, Sumit Purohit, Braden K. Webb**


Pacific Northwest National Laboratory, Richland
_{_ rounak.meyur, sumit.purohit, braden.webb _}_ @pnnl.gov



**Abstract**


The abundance of cyber-physical components in modern day
power grid with their diverse hardware and software vulnerabilities has made it difficult to protect them from advanced
persistent threats (APTs). An attack graph depicting the propagation of potential cyber-attack sequences from the initial
access point to the end objective is vital to identify critical weaknesses of any cyber-physical system. A cyber security personnel can accordingly plan preventive mitigation
measures for the identified weaknesses addressing the cyberattack sequences. However, limitations on available cybersecurity budget restrict the choice of mitigation measures. We
address this aspect through our framework, which solves the
following problem: given potential cyber-attack sequences
for a cyber-physical component in the power grid, find the
optimal manner to allocate an available budget to implement
necessary preventive mitigation measures. We formulate the
problem as a mixed integer linear program (MILP) to identify
the optimal budget partition and set of mitigation measures
which minimize the vulnerability of cyber-physical components to potential attack sequences. We assume that the allocation of budget affects the efficacy of the mitigation measures. We show how altering the budget allocation for tasks
such as asset management, cybersecurity infrastructure improvement, incident response planning and employee training
affects the choice of the optimal set of preventive mitigation
measures and modifies the associated cybersecurity risk. The
proposed framework can be used by cyber policymakers and
system owners to allocate optimal budgets for various tasks
required to improve the overall security of a cyber-physical
system.


**Introduction**


An increased reliance on Information Technology (IT) in
various aspects of modern life has created a vast ecosystem


  - The research described in this paper is part of the Resilience
Through Data Driven, Intelligently Designed Control (RD2C) Initiative at Pacific Northwest National Laboratory (PNNL). It was
conducted under the Laboratory Directed Research and Development Program at PNNL, a multiprogram national laboratory operated by Battelle for the U.S. Department of Energy.
Copyright © 2024, Association for the Advancement of Artificial
Intelligence (www.aaai.org). All rights reserved.



of interconnected systems, networks and devices (Bansal
and Kumar 2020). This provides a large attack surface for
cyber adversaries to target, allowing them to gain unauthorized access, steal data, and disrupt operations. The availability of off-the-shelf hacking tools and malware in the underground market makes their task even easier to an extent,
which allows them to initiate complex attacks without the requirement of sophisticated programming expertise (Liggett
et al. 2019). Sophisticated malware, APTs and multi-stage
cyber attacks involving multiple attack vectors are principal
factors, which increase the complexity of these attacks and
make them harder to detect and mitigate (Li and Liu 2021).
This requires system owners and cybersecurity personnel to
be well aware about the latest vulnerabilities and plan to mitigate them effectively.
The modern day energy infrastructure is equipped with
smart devices, which aid in its monitoring and control. These
devices are an integral part of the cyber-physical energy system (CPES). They form the link between the physical power
grid and the communication network, allowing system operators to take online decisions and alter system conditions
remotely. However, this comes at a cost of increased vulnerability to cyber attacks where adversaries can gain access to these devices and adversely impact the power grid
infrastructure, leading to severe events such as widespread
blackout. A typical CPES consists of multiple smart devices
interlinked through a communication network. These smart
devices (such as a smart inverter or a protective relay) can
be accessed directly by a cyber adversary or via the communication network after a successful intrusion into a centrally
situated device (such as a substation automation controller).
Therefore, the goal of cybersecurity personnel is to protect
these smart devices (or components) from adversarial cyber
intrusions. From hereon, we use the terms ‘component’ and
‘smart device’ interchangeably. In this work, we aim to identify an optimal set of preventive cybersecurity measures for
each component in the CPES in order to reduce the risk of
adversarial cyber attacks.
A bottom-up approach involves evaluating the risk associated with the failure of a component by assessing the loss
of power grid resilience or stability, and thereafter, allocating budget towards securing the ‘critical’ components (Zo

grafopoulos et al. 2021). On the contrary, a top-down approach focuses on cyber vulnerabilities for a component,
possible adversarial techniques used to exploit them, and
preventive strategies to avoid them (Das et al. 2022; Dutta
et al. 2022; Subasi et al. 2022). This involves developing
and implementing patches for individual vulnerabilities in a
timely manner, which has been reported to be almost impossible (Culafi 2021). One of the major roadblocks responsible
for this is the lack of resources required to cover the sheer
surface area of diverse hardware and software vulnerabilities. To this end, an organizational effort is required which
addresses the prioritizing the vulnerabilities and allocating
available budget based on their priorities.
The MITRE Adversarial Tactics, Techniques, and Common Knowledge (MITRE ATT&CK) framework, developed
by the MITRE Corporation, serves as a comprehensive and
structured database to understand and organize information
about cyber threats (MITRE Corporation 2023). The framework consists of _tactics_, or high-level objectives of an adversary during an attack, and _techniques_, or specific methods
and procedures to accomplish their objectives within each
tactic. It also provides detailed information about associated
_mitigation_ measures, which refer to strategies that organizations can employ to defend against or reduce the impact
of specific techniques. However, information regarding both
the cost of implementing the preventive mitigation measures
and their efficacy against adversarial techniques are not included in the framework. This makes the task of evaluating
the investment required to implement a proposed mitigation
plan difficult to compute. At the same time, it is difficult to
quantify how the presence or absence of mitigation measures
affects the success rate of an adversarial technique.
In this paper, we approach the evaluation of optimal policies to improve a component’s cybersecurity in the CPES
with an aim to alleviate its risk to adversarial threats. An important aspect of policy formulation is to prioritize the problems to address and partitioning available budget to implement appropriate solutions. We treat the cybersecurity budget to be representative of the labor/staff hours and associated resources required to implement the different mitigation measures. Hence, we identify multiple organizational
sectors to segregate the mitigation measures based on the
skill or number of staff hours required for implementation (Georgiadou, Mouzakitis, and Askounis 2021). Thereafter, our proposed approach evaluates the high priority mitigation measures required to be implemented and the optimal
manner of partitioning the cybersecurity budget to achieve
this task. The underlying assumption of our approach is that
allocating budget in a particular sector implies prioritizing
mitigation measures within that sector. This improves the
overall efficacy of the mitigation against all adversarial techniques. The formal problem statement can be stated as follows: _Given potential cyber-attack sequences for a cyber-_
_physical component in the power grid, find the optimal man-_
_ner to allocate an available labor budget to implement nec-_
_essary preventive mitigation measures, which reduces the_
_risk to adversary threats._
**Contributions.** The major contributions of this paper are
listed below: (i) we use a top-down approach to define the



vulnerability of a CPES component based on the adversarial threats and attack sequences to which it is susceptible, (ii) we use the MITRE ATT&CK framework to define
the efficacy of mitigation measures against adversarial techniques and thereby, propose analytic expressions to evaluate
the success rate of both individual techniques and entire attack sequences, (iii) we formulate a MILP by using these
analytic expressions to identify the optimal partitions of a
given limited budget to improve mitigation measure efficacy
and evaluate the optimal mitigation set required to minimize
successful adversarial attack sequences on the cyber component. The proposed holistic framework can be generalized for any cyber-physical system or any component/system with recorded cyber vulnerabilities.


**Related Works**

Risk assessment of CPES has been studied extensively using
various methodologies, where the impact of cyber attacks
on specific nodes in the power network is analyzed to identify the resulting damage. This has been done either through
low fidelity simulation frameworks (Keliris et al. 2016; Chen
et al. 2014; Georg et al. 2013; Dorsch et al. 2014; Queiroz,
Mahmood, and Tari 2011) or through high fidelity real time
simulation test beds (Vasisht et al. 2022; Sridhar et al. 2017;
Haack et al. 2013; Stanovich et al. 2013). These frameworks
are useful, since they provide means to identify critical components in terms of their impact on the power grid and enable system planners to focus their cybersecurity countermeasures. However, recent intrusion reports show complex
cyber attack sequences, which utilize the interconnected nature of communication systems in order to gain system-wide
access (MITRE Corporation 2023). This necessitates a topdown approach, which identifies possible cyber attack sequences and recommend countermeasures to prevent them.
Authors in (Nandi, Medal, and Vadlamani 2016) propose
an interdiction plan by deploying countermeasures at optimal set of edges in an attack graph to minimize losses due to
security breaches. However, this work assumes a deterministic graph, with a 100% or 0% breach success rate along the
edges and also considers fixed budget for countermeasures
along each edge in the graph The MITRE ATT&CK framework has been used in (Das et al. 2022; Dutta et al. 2022)
to identify vulnerabilities in several CPES components and
generate attack sequences. It provides list of mitigation measures to prevent adversarial techniques. However, a holistic
framework to identify the optimal set of countermeasures
to prevent a set of attack sequences is not available in the
present literature.
The authors in (Li et al. 2019) have performed extensive
survey to show how investing in various organizational sectors has affected the overall improvement of cybersecurity
awareness in several organizations. The association of various mitigation measures specified in the MITRE ATT&CK
framework to the cybersecurity culture of various organizations has been presented in (Georgiadou, Mouzakitis, and
Askounis 2021). This allows a holistic approach to address
cybersecurity gaps in infrastructure and policies for an organization. The allocation of resources to improve cybersecurity in an organization is a pertinent problem due to contrast

ing interest of different individuals (Srinidhi, Yan, and Tayi
2015). In this regard, the present literature lacks a framework capable of addressing the aspect of allocating budget
to different organizational sectors serving a common goal
of reducing vulnerability of adversarial cyber attacks. This
paper aims to address this particular research gap.


**Preliminaries**

**MITRE ATT&CK framework.** The MITRE ATT&CK
framework (MITRE Corporation 2023) serves as a database
of cyber attack scenarios and methods undertaken by adversaries for cyber intrusion. It contains an extensive list of
tactics and techniques common to adversarial cyber attacks.
The ‘tactics’ denote adversarial motivation and ‘techniques’
represent the instrumental means of achieving those tactical objectives. Moreover, each technique is associated with
a list of mitigation measures such that a particular cyber defense system with a given set of mitigation measures will
be able to prevent only their corresponding techniques. We
denote sets of _N_ T techniques and _N_ M mitigation measures
by T and M respectively and define a mapping _g_ : T _→_ M
to identify the set of mitigation measures _g_ ( _t_ ) _⊆_ M, which
can prevent an adversary from performing technique _t_ . The
pre-image of a mitigation measure _m_ under _g_ provides the
induced mapping _g_ _[−]_ [1] : M _→_ T as the set of techniques
_g_ _[−]_ [1] ( _m_ ) which can be prevented when _m_ is available in the
cyber defense system.
**Hybrid Attack Graph (HAG).** The cybersecurity risk assessment of a component in the CPES involves identifying
possible adversarial techniques that can be performed on it.
To this end, we use a mapping framework, which maps common cyber vulnerabilities in the component to common attack patterns that can be executed on these vulnerabilities.
The framework is depicted in Fig. 1, where we provide the
name of a component as input and the framework evaluates
the vulnerabilities from the Common Vulnerability Enumeration (CVE) database, identifies respective weaknesses from
the Common Weakness Enumeration (CWE) database, gets
attack patterns from the Common Attack Pattern Enumeration and Classification (CAPEC) database and finally maps
to the MITRE ATT&CK framework to obtain the list of adversarial techniques. Refer (Dutta et al. 2022) for details
about each of these database.
However, cybersecurity risk assessment also requires us
to identify the sequence of techniques which can be performed on the component. A HAG serves as an excellent tool for this purpose. These are synthetically generated
graphs which are created based on past instances of cyber
attacks reported in openly available cyber intrusion reports
(Donald, Meyur, and Purohit 2023). An attack graph describes attack sequences through a set of possible techniques
from the MITRE ATT&CK framework. The nodes in the
graph represent adversarial techniques and the edges depict
consecutive techniques used in an attack sequence.
A single _attack sequence_ is represented as a _path_ in the
HAG, describing the progression of techniques. We denote
an attack sequence of length _n_ as A := _{t_ 1 _, t_ 2 _, · · ·, t_ _n_ _}_ . The
adversarial techniques _t_ 1 _, t_ 2 _, · · ·, t_ _n_ which comprise the sequence are nodes in the HAG. It is important to mention that



Figure 1: Framework to map between various vulnerability
and attack pattern databases. The list of adversarial techniques that might be possible to be executed on a “smart
inverter” are obtained in this mapping.


we assume the following while creating a HAG: (i) the transition of techniques follow a predefined order of the associated tactics, and (ii) techniques are not repeated. An example
HAG is shown in Fig. 2.


Figure 2: A sample HAG describing the possible attack sequences that can be performed on a “smart inverter”. Each
node denotes an adversarial technique and nodes with same
color denote techniques belonging to the same tactic.


**Vulnerability of a component.** The goal of this work is
to harness the MITRE ATT&CK framework to plan mitigation measures for a component. To this end, we need
to define a component’s _vulnerability_ in the context of the
MITRE ATT&CK framework and the HAG generated for
the component. The generated HAG provides us with possible sequences of techniques that adversaries could utilize
to perform a successful cyber attack. A planner might seek
to choose an optimal set of mitigation measures to minimize
the probability of compromising the component through any
of the attack sequences identified through the HAG. This
goal objective requires us to minimize the success probability of each and every attack sequence in the HAG. However,
for all practical purposes, reducing these success probabilities to a sufficiently small value is acceptable. We term this
objective as minimizing the number of “highly likely” attack sequences. First, we define what we mean by a “highly


likely” attack sequence. Here, we assume that the probability of successful execution of the techniques are independent.

**Definition 1.** _A sequence_ A _l_ := _{t_ 1 _, t_ 2 _, · · ·, } is said to be_
_“highly likely” if the probability of its successful execution_
_(or success rate v_ _l_ _) exceeds a chosen threshold δ >_ 0 _, i.e.,_



_v_ _l_ = �



� _r_ _t_ _≥_ _δ_ _⇐⇒_ �

_t∈_ A _l_ _t∈_ A



� log _r_ _t_ _≥_ log _δ_ (1)

_t∈_ A _l_



**Problem 2** (Cybersecurity Budget Allocation Problem) **.**
_Given a limited budget to enhance the cybersecurity of a_
_component_ D _, find the optimal way to partition the budget_
_in order to improve efficacy of a set of mitigation measures_
M S _and thereby minimize the vulnerability_ Vul (D _,_ M S ) _of_
_the component with a given set of attack sequences_ S D _._


**Budget allocation.** Following (Georgiadou, Mouzakitis,
and Askounis 2021), we categorize the mitigation measures
into the following overlapping sectors (or categories): asset management, business continuity, access and trust, operations, defense, security governance and employee training. We partition the entire available budget into the above
_N_ C sectors. Let _b_ _j_ denote the portion of budget assigned to
the _j_ _[th]_ category and [�] _j_ _[b]_ _[j]_ [ = 1][. Further, we define matrix]

_**C**_ _∈{_ 0 _,_ 1 _}_ _[N]_ [M] _[×][N]_ [C] such that _C_ _ij_ = 1 if the _i_ _[th]_ mitigation is
included in the _j_ _[th]_ category, otherwise _C_ _ij_ = 0.
The underlying assumption is that allocating budget improves mitigation measure efficacy, i.e., the probability that
a mitigation measure successfully prevents a technique. In
our case, we also assume that for a given mitigation, this
probability is uniform for all associated techniques. A mitigation measure _m_ _i_ _∈_ M belongs to one or more of the _N_ C
sectors. We assume that in order to improve the efficacy of
a mitigation, the budget must be allocated to all of the associated sectors to which it belongs. Therefore, we compute
the fractional budget _f_ _i_ allocated for improving efficacy of
mitigation measure _m_ _i_ as the weighted sum of the category
budgets,



_where r_ _t_ _is the success rate of technique t ∈_ A _l_ _._

**Definition 2.** _The vulnerability of the component_ D _with a_
_set of mitigation measures_ M S _⊆_ M _is given by the fraction_
_of “highly likely” attack sequences_

Vul (D _,_ M S _, δ_ ) = _[N]_ [D] [(][M] [S] _[,][ δ]_ [)] (2)

_N_ D


_where δ denotes the threshold success rate for a technique_
_to be “highly likely” and N_ D (M S _, δ_ ) _denotes the number of_
_“highly likely” attack sequences._


Table 1: Sets and set elements used


**Symbol** **Description**
T Set of all cyber adversary techniques
M Set of all mitigation measures
C Set of cybersecurity budget sectors
M S Set of selected mitigation measures
S D Set of attack sequences for device D
_N_ T Number of adversary techniques
_N_ M Number of mitigation measures
_N_ D Number of attack sequences in S D
_N_ C Number of cybersecurity budget sectors
_t_ An adversarial technique in set T
_m_ An adversarial technique in set M
A An attack sequence


**Proposed Approach**
The goal of cybersecurity planning is to identify which mitigation measures to implement to reduce the vulnerability of
the cyber-physical component under consideration. We define the _optimal defender problem_ as follows.

**Problem 1** (Optimal Defender Problem) **.** _Given limited_
_budget to enhance cybersecurity of a component_ D _, find the_
_optimal set of mitigation measures_ M S _to minimize its vul-_
_nerability_ Vul (D _,_ M S ) _for a given set of attack sequences_
S D _._

The main challenge arises when evaluating the cost of
implementing each mitigation measure—either in terms of
monetary investment or required time commitment. Furthermore, the efficacy of each mitigation measure against the adversarial techniques is usually unknown. However, we note
that allocating additional budget generally improves the efficacy of mitigation measures. Therefore, we formulate the
problem in a way to to address how to allocate a limited
cybersecurity budget to reduce component vulnerability. We
state the _strategic cybersecurity budget allocation_ problem
as follows:



_f_ _i_ =



� _Nj_ =1 C _[C]_ _[ij]_ _[b]_ _[j]_
~~�~~ _Nj_ =1 C _[C]_ _[ij]_ (3)



Let _**f**_ be the _N_ M -length vector obtained by stacking the _f_ _i_
entries for all mitigation measures. The matrix version of (3)
is written as _**f**_ = diag ( _**C**_ **1** ) _[−]_ [1] _**Cb**_, where **1** is a vector of
1s.
Let _η_ _i,_ 0 _∈_ [0 _,_ 1) denote the initial efficacy of the _i_ _[th]_ mitigation. This depends on the efficacy of the mitigation measures already in place – for example, the strength of firewall. We define an exponential improvement in the efficacy
with increase in the cybersecurity labor budget, such that it
is asymptotic to value of 1 _._ 0 based on the following expression:
_η_ _i_ = 1 _−_ (1 _−_ _η_ _i,_ 0 ) _e_ _[−][λf]_ _[i]_ (4)


where _η_ _i_ is the improved efficacy and _λ_ is a suitable scaling
factor to relate the improvement in efficacy to the overall
budget allocation. Fig. 3 shows the exponential improvement in mitigation efficacy for _λ_ = 0 _._ 1. An exponential
relation mimics the most natural behavior of diminishing
returns on investments and has been used in similar models (Kubanek 2017).
In practice, the parameter _λ_ denotes the organization’s efficiency in utilizing the allocated budget to improve the overall cybersecurity. A high _λ_ means a higher rate of improvement in efficacy for a given increase in budget allocation
factor. Further, note that for a given _λ_, the maximum improvement in efficacy of mitigation _i_ occurs when budget is
allocated to all the associated sectors.


_m_ _i_ _, ∀m_ _i_ _∈_ M to be independent. Therefore, the success rate
of a technique _t_ _k_ in the cyber system with a set of mitigation
measures M S is computed as



_r_ _k_ = � (1 _−_ _p_ _ik_ ) =

_i,m_ _i_ _∈_ M S



_N_ M
� (1 _−_ _x_ _i_ _M_ _ik_ _η_ _i_ ) (7)


_i_ =1



The logarithm of (7) is computed as



Figure 3: Improvement in mitigation efficacy with increase
in allocated budget.


**Success rate of techniques.** Let _p_ _i,k_ be the probability
that technique _t_ _k_ _∈_ T is avoided by a mitigation measure
_m_ _i_ _∈_ M. Note that _p_ _ik_ = 0 for all techniques _t_ _k_ _∈_ T which
cannot be mitigated by _m_ _i_, i.e., _t_ _k_ _/∈_ _g_ _[−]_ [1] ( _m_ _i_ ). Based on
the assumption mentioned in the previous section, we have


_η_ _i_ _,_ if _t_ _k_ _∈_ _g_ _[−]_ [1] ( _m_ _i_ )
_p_ _i,k_ = (5)
�0 _,_ otherwise


Let _**M**_ _∈{_ 0 _,_ 1 _}_ _[N]_ [M] _[×][N]_ [T] denote the mitigation-technique
relation matrix. The entry _M_ _ik_ along the _i_ _[th]_ row and _k_ _[th]_
column of _**M**_ is 1 if the technique _t_ _k_ _∈_ T is mitigated by
mitigation measure _m_ _i_ _∈_ M; otherwise the entry is 0. This
is constructed from the MITRE ATT&CK framework. Fig. 4
shows the matrix through a heat-map where the rows denote
the mitigation measures and columns represent techniques.
The techniques for each tactic are grouped together. The
opacity of every element in the matrix shows the efficacy
of the mitigation measure against the adversarial technique.
We call this matrix as the _mitigation profile_ .


Figure 4: Mitigation-technique relation matrix with efficacy
values for each mitigation measure against adversarial techniques.


We want to identify the set of mitigation measures M S _⊆_
M which would reduce the vulnerability of the component D
with possible attack sequences listed in S D . Let _x_ _i_ _∈{_ 0 _,_ 1 _}_
denote the absence/presence of mitigation measure _m_ _i_ in the
set M S . Note that the mitigation measures which are not
present in the cyber system cannot affect the success rate
of an adversarial technique. Using (5) we can write


_p_ _ik_ = _η_ _i_ _x_ _i_ _M_ _ik_ (6)


Observe that 1 _−_ _p_ _ik_ indicates the probability that technique _t_ _k_ is not avoided by mitigation measure _m_ _i_ . We consider each event of technique _t_ _k_ being avoided by mitigation



_N_ M

_L_ _k_ = log ( _r_ _k_ ) = � log (1 _−_ _x_ _i_ _M_ _ik_ _η_ _i_ ) (8)


_i_ =1


It is interesting to note that


log (1 _−_ _η_ _i_ ) if _x_ _i_ = 1 _, M_ _ik_ = 1
log (1 _−_ _x_ _i_ _M_ _ik_ _η_ _i_ ) =
�0 otherwise
(9)
which helps us simplify the log success rate of a technique
_t_ _k_ as



_L_ _k_ = log ( _r_ _k_ ) =



_N_ M
� _x_ _i_ _M_ _ik_ log (1 _−_ _η_ _i_ ) (10)


_i_ =1



Using (4) and (10) we have



log ( _r_ _k_ ) =



_N_ M
� _x_ _i_ _M_ _ik_ [log (1 _−_ _η_ _i,_ 0 ) _−_ _λf_ _i_ ] (11)


_i_ =1



Let _**x**_ be the _N_ M -length vector constructed by stacking
the _x_ _i_ for all mitigation measures. We define matrix _**P**_ _∈_
R _[N]_ [M] _[×][N]_ [T] with element _P_ _ik_ = _M_ _ik_ log (1 _−_ _η_ _i,_ 0 ) along the
_i_ _[th]_ row and _k_ _[th]_ column. Note that _P_ _ik_ _≤_ 0 for all _i, k_ since
it is the logarithm of fractional values. The logarithm of the
success rate of technique _t_ _k_ can therefore be computed as



log ( _r_ _k_ ) = _**P**_ _[T]_ _**x**_ _**M**_ _[T]_ diag( _**f**_ ) _**x**_
� � _k_ _[−]_ _[λ]_ � �



(12)
_k_



where [ _**z**_ ] _k_ denotes the _k_ _[th]_ element of vector _**z**_ .
Next, we evaluate the success rate of an attack sequence.
Recall that an attack sequence is a list of techniques. We
define the attack sequence and technique relation matrix
_**S**_ _∈{_ 0 _,_ 1 _}_ _[N]_ [D] _[×][N]_ [T] where the entry _S_ _lk_ along the _l_ _[th]_ row
and _k_ _[th]_ column is 1 if the technique _t_ _k_ is present in the attack sequence A _l_ _∈_ S D and 0 otherwise. The logarithm of
success rate of an attack sequence can be computed as



log ( _v_ _l_ ) = � log _r_ _k_ =

_t_ _k_ _∈_ A _l_



_N_ T
� _S_ _lk_ log _r_ _k_ (13)


_k_ =1



We can stack log ( _v_ _l_ ) for all the attack sequences to an _N_ D length vector _**l**_, which can be expressed as

_**l**_ = _**SP**_ _[T]_ _**x**_ _−_ _λ_ _**SM**_ _[T]_ diag( _**f**_ ) _**x**_ (14)

We can formulate Problem 2 as follows

min Vul (D _,_ M S ) (15a)
_**b**_ _,_ _**x**_

s.to _**l**_ = _**SP**_ _[T]_ _**x**_ _−_ _λ_ _**SM**_ _[T]_ diag( _**f**_ ) _**x**_ (15b)

_**f**_ = diag ( _**C**_ **1** ) _[−]_ [1] _**Cb**_ (15c)

**1** _[T]_ _**b**_ = 1 _,_ _**b**_ _≥_ 0 (15d)


Table 2: Matrices, vectors and variables used


**Symbol** **Description**
_**C**_ Mitigation & budget category relation matrix
_**M**_ Mitigation & technique relation matrix
_**S**_ Attack sequence & technique relation matrix
_**x**_ Vector of mitigation measure indicator
_**y**_ Vector of attack sequence indicator
_**f**_ Vector of mitigation specific budget partitions
_**b**_ Vector of cybersecurity budget partitions
_**l**_ Vector of log of attack sequence success rate
_η_ _i_ Efficacy of mitigation _m_ _i_
_r_ _k_ Success rate of technique _t_ _k_
_v_ _l_ Success rate of attack sequence A _l_
_λ_ Skill level of defender


**Proposed Optimization Framework**

First, we define variable _h_ _i_ = _f_ _i_ _x_ _i_ to get rid of the bi-linear
product term in the expression of (15b). The corresponding
_N_ M -length vector obtained by stacking them is denoted by
_**h**_ . Since _x_ _i_ _∈{_ 0 _,_ 1 _}_ and 0 _≤_ _f_ _i_ _≤_ 1, we can write the
following inequalities


_**h**_ _≤_ _**x**_ (16a)

_**h**_ _≥_ **0** (16b)

_**h**_ _≤_ _**f**_ (16c)
_**h**_ _≥_ _**x**_ _−_ ( **1** _−_ _**f**_ ) (16d)


Note that when _x_ _i_ = 0, we obtain the equality _h_ _i_ = 0
from the first two inequalities, and when _x_ _i_ = 1, we obtain
_h_ _i_ = _f_ _i_ from the last two inequalities.
We use the definition of vulnerability described through
(2), which leads us to a MILP as discussed below. We define
the binary variable _y_ _l_ _∈{_ 0 _,_ 1 _}_ to denote whether sequence
A _l_ _∈_ S D is “highly likely” or not. Mathematically,



**Results and Discussion**

We use the database mapping and the HAG generation
frameworks (discussed in Section ) to obtain the attack sequences for a component used in the CPES. In this section, we discuss the results obtained for the components - (i)
substation automation controller, and (ii) smart inverter. For
each component, we identify the set of MITRE ATT&CK
adversary techniques which can be executed on it. Thereafter, we use the HAG generation framework to generate
100 sample HAGs. These steps are accomplished using the
frameworks described in Section . From these HAGs, we
identify possible attack sequences which can be executed
on the components. In our case, we identify 397 sequences
for substation automation controller and 364 sequences for
smart inverter. We select only those attack sequences which
contains adversarial techniques included under the “Impact”
tactic of the MITRE ATT&CK framework. Therefore, we
shortlist the attack sequences which are meaningful in the
context of creating an impact in the CPES.


Figure 5: Matrix showing the optimal mitigation strategy for
the HAG for ‘smart inverter’ (top) and heat map of technique
success rates (bottom) after implementation of the strategy.


We assume a base case with the HAG presented in Fig. 2,
where no mitigation measures are implemented. Therefore,
all adversary techniques in the HAG have a success rate of
100%. Fig. 5 shows the optimal mitigation profile (top plot)
and success rates of the techniques after implementing the
optimal mitigation measures through a heat map on the HAG
(bottom plot). It is evident from the mitigation profile that
only particular set of mitigation measures are selected. The
heat map shows impact of implementing the optimal mitigation strategy in reducing the success rate of adversary
techniques in the HAG. We note that the optimal strategy



_y_ _l_ =



1 _,_ if _**S**_ _**P**_ _[T]_ _**x**_ _−_ _λ_ _**M**_ _[T]_ _**h**_
� � ��
�0 _,_ otherwise



_l_ (17)

0 _,_ otherwise



_l_ _[≥]_ [log] _[ δ]_



Define _δ_ _[′]_ = log _δ_ . We can rewrite (17) for all sequences
A _l_ _∈_ S D with a large positive constant _K_ using the following inequalities


_K_ _**y**_ _≥_ _**SP**_ _[T]_ _**x**_ _−_ _λ_ _**SM**_ _[T]_ _**h**_ _−_ _δ_ _[′]_ **1** (18a)

_K_ ( **1** _−_ _**y**_ ) _≥_ _δ_ _[′]_ **1** _−_ _**SP**_ _[T]_ _**x**_ + _λ_ _**SM**_ _[T]_ _**h**_ (18b)


Our aim is to minimize the number of “highly likely” attack
sequences. We can therefore write the optimization problem

as


_**x**_ _[⋆]_ = arg min **1** _[T]_ _**y**_ (19a)
_**b**_ _∈_ R _[N]_ [C] _,_ _**x**_ _∈{_ 0 _,_ 1 _}_ _[N]_ [M]

s.to _**f**_ = diag ( _**C**_ **1** ) _[−]_ [1] _**Cb**_ (19b)

**1** _[T]_ _**b**_ = 1 _,_ _**b**_ _≥_ 0 (19c)
(16) _,_ (18) (19d)


Figure 6: Optimal budget allocation in different sectors for improving cybersecurity of “substation automation controller”
(left) and “smart inverter” (right). The stacked bar plots denote the percentage budget allocated to each sector and the red line
plot denotes the vulnerability of the component with the prescribed budget allocation. Increased skill level of defender allows
allocated budget to be efficiently used in improving the efficacy of mitigation and hence we observe reduction in vulnerability.



identifies the mitigation measures which reduces the success rate of techniques such that maximum number of attack sequences are affected. This observation can be validated from the fact that the techniques with the highest outdegree are the most influential nodes in the HAG. These are
the techniques with the lowest success rates after the mitigation measures are implemented.

Next, we use the proposed optimization framework to partition allocated budget into various organizational sectors.
We choose 7 sectors and identify set of mitigation measures in each of the sectors as described in (Georgiadou,
Mouzakitis, and Askounis 2021) – (i) _assets_ includes hardware and software asset management, network infrastructure management, improving data security and privacy, (ii)
_continuity_ sector consists of preventive strategies to continue
business operations in the event of a data breach, (iii) _access_
_& trust_ deals with policies and practices for account and access management, (iv) _operations_ sector involves performing system risk assessment through _Threat Intelligence_ programs, (v) _defense_ sector includes mitigation measures associated with firewall implementation, (vi) _governance_ sector
covers tasks related to audit log management and (vii) _indi-_
_vidual_ category involves practices making employees aware
about cybersecurity risks through training programs and performing frequent security skill evaluation.

Fig. 6 shows the results of optimal budget allocation for
two components - (i) substation automation controller and
(ii) smart inverter. We perform multiple experiments for different skill level of the defender - thereby solving an optimization problem for each skill level. Recall that parameter
_λ_ denotes the skill level. Each bar shows the partitions of
the budget for a particular defender skill level. Note that the
partitions sum up to 100%. Further, we denote the vulnerability of the component to the HAG sequences under the
optimal mitigation policy with the red dot on each bar. This
is computed using (2) after computing the optimal value of



the objective function as follows.



where _**y**_ _[⋆]_ denotes the optimal value of _**y**_ in (19).
We note that with increases in defender skill level, the
vulnerability of the component to HAG sequences reduces.
However, we notice that the budget allocation for each sector do not follow any particular trend. This is because sectors
overlap in their coverage of mitigation measures. In the case
of “substation automation controller”, we observe that for
an unskilled defender, the proposed optimization framework
recommends the budget be allocated mostly towards the “access” sector which comprises of mitigation measures related to access management, account management and password robustness. With a skilled defender, we observe that
budget allocation gets divided to other sectors such as “assets” and “defense”. We note similar observation for “smart
inverter”—however, the budget gets divided to the “assets”
and “access” sectors for more skilled defenders.


**Conclusion**


We propose a generalized framework which performs an optimal partitioning of a limited cybersecurity budget into various organizational sectors in order to improve the cybersecurity of a smart device or component in the CPES. The
framework identifies the adversarial threats and possible attack sequences which can be performed to exploit cyber vulnerabilities of the component. Thereafter, we formulate an
MILP optimization problem which aims to evaluate the optimal budget partitions in order to minimize the number of
highly likely attack sequences. Though we provide results
for using the framework in CPES, the proposed methodology can be extended for any cyber-physical system. Such a
framework equips managers in an organization to formulate




[(][M] [S] _[,][ δ]_ [)] _**[y]**_ _[⋆]_

= **[1]** _[T]_
_N_ D _N_ _D_



Vul (D _,_ M S _, δ_ ) = _[N]_ [D] [(][M] [S] _[,][ δ]_ [)]



(20)
_N_ _D_


cybersecurity policies, allocate staff budgets in order to improve the overall security and reduce risk of APTs.
In practice, a significant portion of cybersecurity budget allocation is aimed at improving software and hardware
tools to prevent APTs along with hiring skilled cybersecurity personnel. In our paper, we combine aspects of cybersecurity tools and personnel skill through the parameters of
efficacy and defender skill in our simplified analytic expressions. We plan to identify dedicated parameters which quantify these aspects in order to infuse realism in our model as
part of our future work.


**References**

Bansal, S.; and Kumar, D. 2020. IoT Ecosystem: A Survey
on Devices, Gateways, Operating Systems, Middleware and
Communication. _International Journal of Wireless Informa-_
_tion Networks_, 27(3): 340–364.

Chen, B.; Butler-Purry, K. L.; Goulart, A.; and Kundur, D.
2014. Implementing a real-time cyber-physical system test
bed in RTDS and OPNET. In _2014 North American Power_
_Symposium (NAPS)_, 1–6.
Culafi, A. 2021. Why patching vulnerabilities is still
a problem, and how to fix it. https://www.techtarget.
com/searchsecurity/news/252503950/Why-patchingvulnerabilities-is-still-a-problem-and-how-to-fix-it.
Das, S. S.; Dutta, A.; Purohit, S.; Serra, E.; Halappanavar,
M.; and Pothen, A. 2022. Towards Automatic Mapping
of Vulnerabilities to Attack Patterns using Large Language
Models. In _2022 IEEE International Symposium on Tech-_
_nologies for Homeland Security (HST)_, 1–7.
Donald, S.; Meyur, R.; and Purohit, S. 2023. Hybrid Attack Graph Generation with Graph Convolutional Deep-Q
Learning. In _The 3rd Workshop on Artificial Intelligence-_
_Enabled Cybersecurity Analytics, KDD 2023_ . Long Beach,
CA, USA.

Dorsch, N.; Kurtz, F.; Georg, H.; H¨agerling, C.; and Wietfeld, C. 2014. Software-defined networking for Smart Grid
communications: Applications, challenges and advantages.
In _2014 IEEE International Conference on Smart Grid Com-_
_munications (SmartGridComm)_, 422–427.

Dutta, A.; Purohit, S.; Bhattacharya, A.; and Bel, O. 2022.
Cyber Attack Sequences Generation for Electric Power
Grid. In _The 10th Workshop on Modelling and Simulation_
_of Cyber-Physical Energy Systems (MSCPES)_, 1–6. IEEE.
Georg, H.; M¨uller, S. C.; Dorsch, N.; Rehtanz, C.; and Wietfeld, C. 2013. INSPIRE: Integrated co-simulation of power
and ICT systems for real-time evaluation. In _2013 IEEE_
_International Conference on Smart Grid Communications_
_(SmartGridComm)_, 576–581.

Georgiadou, A.; Mouzakitis, S.; and Askounis, D. 2021. Assessing MITRE ATT&CK Risk Using a Cyber-Security Culture Framework. _Sensors_, 21(9): 3267.

Haack, J.; Akyol, B.; Tenney, N.; Carpenter, B.; Pratt, R.;
and Carroll, T. 2013. VOLTTRON: An agent platform for
integrating electric vehicles and Smart Grid. In _2013 Inter-_
_national Conference on Connected Vehicles and Expo (IC-_
_CVE)_, 81–86.



Keliris, A.; Konstantinou, C.; Tsoutsos, N. G.; Baiad, R.;
and Maniatakos, M. 2016. Enabling multi-layer cybersecurity assessment of Industrial Control Systems through
Hardware-In-The-Loop testbeds. In _2016 21st Asia and_
_South Pacific Design Automation Conference (ASP-DAC)_,
511–518.

Kubanek, J. 2017. Optimal decision making and matching
are tied through diminishing returns. _Proceedings of the Na-_
_tional Academy of Sciences_, 114(32): 8499–8504.

Li, L.; He, W.; Xu, L.; Ash, I.; Anwar, M.; and Yuan,
X. 2019. Investigating the impact of cybersecurity policy
awareness on employees’ cybersecurity behavior. _Interna-_
_tional Journal of Information Management_, 45: 13–24.

Li, Y.; and Liu, Q. 2021. A comprehensive review study of
cyber-attacks and cyber security; Emerging trends and recent developments. _Energy Reports_, 7: 8176–8186.
Liggett, R.; Lee, J. R.; Roddy, A. L.; and Wallin, M. A. 2019.
_The Dark Web as a Platform for Crime: An Exploration of_
_Illicit Drug, Firearm, CSAM, and Cybercrime Markets_, 1–
27. Cham: Springer International Publishing.
MITRE Corporation. 2023. MITRE ATT&CK Framework.
Last accessed February 2023.

Nandi, A. K.; Medal, H. R.; and Vadlamani, S. 2016. Interdicting attack graphs to protect organizations from cyber
attacks: A bi-level defender–attacker model. _Computers &_
_Operations Research_, 75: 118–131.

Queiroz, C.; Mahmood, A.; and Tari, Z. 2011.
SCADASim—A Framework for Building SCADA
Simulations. _IEEE Transactions on Smart Grid_, 2(4):
589–597.

Sridhar, S.; Ashok, A.; Mylrea, M.; Pal, S.; Rice, M.; and
Gourisetti, S. N. G. 2017. A testbed environment for
buildings-to-grid cyber resilience research and development.
In _2017 Resilience Week (RWS)_, 12–17.

Srinidhi, B.; Yan, J.; and Tayi, G. K. 2015. Allocation of
resources to cyber-security: The effect of misalignment of
interest between managers and investors. _Decision Support_
_Systems_, 75: 49–62.

Stanovich, M. J.; Leonard, I.; Sanjeev, K.; Steurer, M.;
Roth, T. P.; Jackson, S.; and Bruce, M. 2013. Development of a smart-grid cyber-physical systems testbed. In _2013_
_IEEE PES Innovative Smart Grid Technologies Conference_
_(ISGT)_, 1–6.

Subasi, O.; Purohit, S.; Bhattacharya, A.; and Chatterjee, S.
2022. Impact-Driven Sampling Strategies for Hybrid Attack
Graphs. In _2022 IEEE International Symposium on Tech-_
_nologies for Homeland Security (HST)_, 1–7.

Vasisht, S.; Rahman, A.; Ramachandran, T.; Bhattacharya,
A.; and Adetola, V. 2022. Multi-fidelity Bayesian Optimization for Co-design of Resilient Cyber-Physical Systems. In
_2022 ACM/IEEE 13th International Conference on Cyber-_
_Physical Systems (ICCPS)_, 298–299.

Zografopoulos, I.; Ospina, J.; Liu, X.; and Konstantinou,
C. 2021. Cyber-Physical Energy Systems Security: Threat
Modeling, Risk Assessment, Resources, Metrics, and Case
Studies. _IEEE Access_, 9: 29775–29818.


