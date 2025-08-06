# **Online Allocation with Replenishable Budgets: Worst Case** **and Beyond**

JIANYI YANG, University of California, Riverside, United States
PENGFEI LI, University of California, Riverside, United States
MOHAMMAD J. ISLAM, University of California, Riverside, United States
SHAOLEI REN, University of California, Riverside, United States


This paper studies online resource allocation with replenishable budgets, where budgets can be replenished
on top of the initial budget and an agent sequentially chooses online allocation decisions without violating the
available budget constraint at each round. We propose a novel online algorithm, called OACP (Opportunistic
Allocation with Conservative Pricing), that conservatively adjusts dual variables while opportunistically
utilizing available resources. OACP achieves a bounded asymptotic competitive ratio in adversarial settings as
the number of decision rounds _𝑇_ gets large. Importantly, the asymptotic competitive ratio of OACP is optimal
in the absence of additional assumptions on budget replenishment. To further improve the competitive ratio,
we make a mild assumption that there is budget replenishment every _𝑇_ [∗] ≥ 1 decision rounds and propose
OACP+ to dynamically adjust the total budget assignment for online allocation. Next, we move beyond the
worst-case and propose LA-OACP (Learning-Augmented OACP / OACP+ ), a novel learning-augmented algorithm
for online allocation with replenishable budgets. We prove that LA-OACP can improve the average utility
compared to OACP / OACP+ when the ML predictor is properly trained, while still offering worst-case utility
guarantees when the ML predictions are arbitrarily wrong. Finally, we run simulation studies of sustainable
AI inference powered by renewables, validating our analysis and demonstrating the empirical benefits of

LA-OACP.


CCS Concepts: • **Theory of computation** → **Online algorithms** .


Additional Key Words and Phrases: Online Allocation, Replenishable Budget, Learning-Augmented Algorithm


**ACM Reference Format:**

Jianyi Yang, Pengfei Li, Mohammad J. Islam, and Shaolei Ren. 2024. Online Allocation with Replenishable
Budgets: Worst Case and Beyond. _Proc. ACM Meas. Anal. Comput. Syst._ 8, 1, Article 4 (March 2024), 34 pages.
[https://doi.org/10.1145/3639030](https://doi.org/10.1145/3639030)


**1** **INTRODUCTION**


Online allocation subject to resource (or budget) constraints models a sequential decision-making
problem where the agent needs to allocate resources without violating the available budget constraint at each round. It is a central problem of critical importance in numerous applications, such
as revenue management, online advertising, computing resource management, among many others.
For example, Internet companies need to select advertisements based on online user arrivals subject


Authors’ addresses: Jianyi Yang, jyang239@ucr.edu, University of California, Riverside, 900 University Ave., Riverside,
California, 92521, United States; Pengfei Li, pli081@ucr.edu, University of California, Riverside, 900 University Ave., Riverside,
California, 92521, United States; Mohammad J. Islam, misla056@ucr.edu, University of California, Riverside, 900 University
Ave., Riverside, California, 92521, United States; Shaolei Ren, sren@ece.ucr.edu, University of California, Riverside, 900
University Ave., Riverside, California, 92521, United States.


Permission to make digital or hard copies of all or part of this work for personal or classroom use is granted without fee
provided that copies are not made or distributed for profit or commercial advantage and that copies bear this notice and the
full citation on the first page. Copyrights for components of this work owned by others than the author(s) must be honored.
Abstracting with credit is permitted. To copy otherwise, or republish, to post on servers or to redistribute to lists, requires
prior specific permission and/or a fee. Request permissions from permissions@acm.org.
© 2024 Copyright held by the owner/author(s). Publication rights licensed to ACM.
2476-1249/2024/3-ART4 $15.00
[https://doi.org/10.1145/3639030](https://doi.org/10.1145/3639030)


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


# **4**


4:2 Jianyi Yang, et al.


to advertisers’ budget constraints; cloud operators need to dynamically allocate user requests to
available machines subject to resource constraints; and edge devices need to dynamically optimize
its battery energy usage while intermittently harvesting energy from the surrounding environment.
As such, the problem of online allocation and its variants have received rich attention in the past
few decades [9, 11, 31, 40, 55, 59].
Online allocation decisions are temporally coupled due to total budget constraints, thus requiring
complete offline information to obtain the optimal solution. Nonetheless, the availability of only
online information in practice makes online allocation extremely challenging. To meet budget
constraints in online settings, a commonly considered approach is Lagrangian relaxation, which
includes weighted budget constraints as a regularizer for online decision making where the weights
are dual variables and can be interpreted as the budget/resource price [ 21, 45, 49, 63 ]. Consequently,
by adjusting the resource price, the agent’s budget consumption is also governed so as to meet
the budget constraint. For example, there have been a variety of approaches to updating the dual
variables online [1, 9, 11, 45, 63].
Despite these efforts and advances in various (relaxed) settings such as stochastic utility functions

[ 9 ], optimizing the total utility subject to strict budget constraints still remains a challenging problem
in _adversarial_ settings, where the utility functions can be arbitrarily presented to the agent. In fact,
competitive online algorithms for adversarial settings have only been proposed very recently. More
concretely, online resource allocation with a single-inventory constraint [ 41 ] and a multi-inventory
constraint [ 40 ] are two of the very few known competitive online algorithms with a finite number of
decision rounds under the assumption that the utility functions of each inventory are separable. In

[ 11 ], an online allocation algorithm that adjusts the dual variable is proposed, achieving a bounded
asymptotic competitive ratio in adversarial settings when the length of each problem instance
is sufficiently long. Nonetheless, these studies [ 11, 40, 41 ] are crucially limited in the following
aspects.

 - _No budget replenishment_ . First and foremost, the total budget constraint is fixed without allowing _replenishment_ online [ 11, 40, 41 ]. In fact, these algorithms explicitly assume that budgets
are _not_ replenishable, which would otherwise void their competitive analysis. However, budget
replenishment in an online manner is common in practice, e.g., dynamic energy harvesting (see
Section 2.3 for additional examples). While some studies [ 7, 28, 30, 50, 60 ] have considered budget replenishment, they typically focus on independent and identically distributed budget replenishment.
In contrast, arbitrary budget replenishment in adversarial settings naturally provides additional
power to the adversary, thus creating significantly more challenges.

 - _Worst-case performance only._ Second, the studies [ 11, 40, 41 ] only focus on the worst-case
performance in terms of the competitive ratio. As a result, the conservativeness needed to address
the worst possible problem input significantly limits their average-case performance for most typical
problem inputs. Online algorithms based on machine learning (ML) models have been considered
for various problems [ 2, 12, 35, 59 ], including online resource allocation [ 23, 24 ]. Nonetheless,
unlike the hand-crafted online algorithms [ 11, 40, 41 ], ML-based online optimizers may not offer
worst-case performance guarantees and can result in significantly bad results when, for example,
the training-testing distribution differs. Even though heuristic techniques such adversarial training
can empirically mitigate the lack of performance robustness to some extent, it is still challenging to
provably guarantee the worst-case performance of ML models. Thus, it remains an open problem
to achieve the _best of both worlds_ — improving the average utility while offering the worst-case
robustness (in the presence of budget replenishment). In fact, as highlighted above, there even do
not exist competitive online algorithms that address budget replenishment in adversarial settings,
let alone a learning-augmented algorithm that can improve the average performance while provably
offering worst-case performance guarantees.


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


Online Allocation with Replenishable Budgets: Worst Case and Beyond 4:3


**Algorithm** **Budget replenishment** **Budget cap** **Worst-case robustness** **Average utility bound**


CR-Pursuit [41] ✘ NA ✔ ✘


A&P [40] ✘ NA ✔ ✘


DMD [11] ✘ NA ✔ ✘


**OACP** (our work) ✔ ✔ ✔ ✘


**OACP+** (our work) ✔ ✔ ✔ ✘


**LA-OACP** (our work) ✔ ✔ ✔ ✔


Table 1. Comparison between our work and recent online competitive allocation algorithms for adversarial
settings. Algorithms for non-adversarial settings are discussed in Section 6 and not shown in the table.


**Contributions.** In this paper, we address the above points and consider online allocation with
replenishable budgets, where the agent receives budget replenishment on the fly and needs to
choose irrevocable online decisions to allocate _𝑀_ resources. The goal of the agent is to maximize the
total utility over _𝑇_ rounds subject to per-round available budget constraints, where the per-round
utility is a function in terms of the online allocation decision.
We first consider an adversarial setting and propose an online algorithm, called OACP (Opportunistic Allocation with Conservative Pricing), that updates the dual variable (i.e., resource pricing)
online to regulate the agent’s budget allocation and achieves an asymptotic competitive ratio as
_𝑇_ →∞ . The key insight of OACP is that we treat the uncertain budget replenishment differently
than the initially-assigned fixed budget and set the resource price in a conservative manner, which
encourages the agent to be more frugal while still allowing the agent to opportunistically utilize
the replenished budgets when applicable. Most importantly, we prove in Theorem 3.1 that OACP
achieves the same asymptotic competitive ratio bound as the state-of-the-art optimal bound in

[ 11 ] that does not address budget replenishment. In our setting with replenishable budgets, the
adversary naturally has more power than the setting of a fixed known budget, as it can arbitrarily
present budget replenishments to the agent. Therefore, achieving the same asymptotic competitive
ratio as that of the state-of-the-art algorithm for fixed budget allocation [ 11 ] highlights the benefit
of OACP in terms of addressing additional uncertainties of replenished budget.
Next, we propose OACP+ to utilize the budget replenishment more efficiently under a mild
assumption that the budget is replenished at least every _𝑇_ [∗] ≥ 1 decision rounds. Specifically, OACP+
divides the whole episode of _𝑇_ rounds into _𝐾_ frames of unequal lengths and performs frame-level
budget assignment online and a round-level online budget allocation within each frame. To account
for the maximum budget cap, a new threshold-based budget assignment strategy is proposed to
decide the assigned budget for each frame. Given the assigned budget for each frame, we apply OACP
for round-level budget allocation while deferring all the budget replenishment to future frames.
We prove that OACP+ achieves a higher asymptotic competitive ratio than OACP if the total budget
replenishment is positive in every _𝑇_ [∗] rounds (Theorem 3.2).
Last but not least, we move beyond the worst-case and aim to maximize the average utility while
still offering worst-case utility guarantees. We propose a novel learning-augmented algorithm,
called LA-OACP (Learning-Augmented OACP ), that integrates a trained ML predictor with OACP . More
concretely, LA-OACP utilizes the ML prediction (i.e., online allocation decision by the ML-based
optimizer) and expert decision (from OACP or OACP+ ) as advice, and judiciously combine them.
The key novelty of LA-OACP is to introduce a new reservation utility that produces a constrained
decision set within which all decisions can meet the worst-case utility constraint (defined with
respect to OACP or OACP+ ). Meanwhile, LA-OACP ensures that the online decisions are chosen from
the constrained decision set while being close to ML predictions so as to exploit the benefits of


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


4:4 Jianyi Yang, et al.


ML predictions to improve the average utility. We rigorously prove that LA-OACP can improve the
average utility compared to OACP when the ML predictor is properly trained, while still offering
worst-case utility guarantees (see Theorems 4.1 and 4.2).
Finally, we run simulation studies of sustainable AI inference to maximize the total utility subject
to energy constraints with renewable replenishment. Our results validate the analysis of OACP,
OACP+ and LA-OACP, demonstrating the empirical advantage of LA-OACP in terms of the average
utility over OACP and OACP+ as well as other baseline algorithms.
We highlight the main difference between our algorithms and recent online allocation algorithms
that consider adversarial settings in Table 1. _Our major contributions are also summarized as_
_follows_ . First, we propose two novel online algorithms OACP and OACP+ that achieve bounded
asymptotic competitive ratios for online allocation with replenishable budgets in adversarial
settings ( **Theorem 3.1 and Theorem 3.2** ). To our knowledge, the proposed provably-competitive
algorithms advance the existing competitive online algorithms to address budget replenishment
in adversarial settings for the first time [ 11, 40, 41 ]. Second, we move beyond the worst case and
propose a novel learning-augmented algorithm, LA-OACP, that probably improves the average
utility compared to OACP or OACP+ ( **Theorem 4.2** ), while still offering worst-case utility guarantees
for online allocation with budget replenishment for any problem instance ( **Theorem 4.1** ).


**2** **PROBLEM FORMULATION**


In this section, we present the problem formulation for online allocation with replenishable budgets.
**Notations:** For the convenience of presentation, we first introduce the common notations used
throughout the paper. Unless otherwise noted, we use [ _𝑁_ ] to denote the set { 1 _,_ 2 _,_ - · · _, 𝑁_ } for a
positive integer _𝑁_ . E(·) is the expectation operator, P is a probability measure, I( _𝑥_ ) is an indicator
function (i.e., I( _𝑥_ ) = 1 if the condition _𝑥_ is true and I( _𝑥_ ) = 0 otherwise), and R + _[𝐷]_ [and] [ R] ++ _[𝐷]_ [are]
_𝐷_ -dimensional non-negative and strictly positive real number spaces, respectively. For a vector _𝑥_,
_𝑥_ _𝑗_ denotes its _𝑗_ -the element and ∥ _𝑥_ ∥ is its norm ( _𝑙_ 2 norm by default). For two vectors _𝑥_ and _𝑦_, we use
_𝑥_ ≤ _𝑦_ to denote _element_ -wise inequality, i.e., _𝑥_ _𝑗_ ≤ _𝑦_ _𝑗_ for all _𝑗_ and use _𝑥_ ⊙ _𝑦_ to denote _element_ -wise
product. min( _𝑥,𝑦_ ) denotes the _element_ -wise minimization. We also use [ _𝑥_ ] _[𝑏]_ = min ( _𝑥,𝑏_ ) and

[ _𝑥_ ] [+] = max ( _𝑥,_ 0), where the capping and rectifying operators are applied for each element when _𝑥_
is a vector. For a sequence of variables _𝑐_ 1 _,_ - · · _,𝑐_ _𝑇_, we use _𝑐_ _𝑖_ : _𝑗_ to denote the subsequence _𝑐_ _𝑖_ _,_ - · · _,𝑐_ _𝑗_
for 1 ≤ _𝑖_ ≤ _𝑗_ ≤ _𝑇_ ; we have _𝑐_ _𝑖_ : _𝑗_ = ∅ if _𝑖_ _> 𝑗_ .


**2.1** **Model**


We consider an online allocation problem with replenishable resource budgets, where each sequence
(a.k.a., problem instance) includes _𝑇_ consecutive rounds and involves sequential allocation of _𝑀_
types of resources based on online information.
At the beginning of a sequence (i.e., round _𝑡_ = 1), the decision maker (i.e., agent) is endowed with
an initial resource budget _𝐵_ 1 = [ _𝐵_ 1 _,_ 1 _,_ - · · _, 𝐵_ _𝑀,_ 1 ] ∈R ++ _[𝑀]_ [, where] _[ 𝐵]_ _[𝑚,]_ [1] [=] _[ 𝑇𝜌]_ _[𝑚]_ [is the initial resource]
budget for type- _𝑚_ resource, with _𝜌_ _𝑚_ _>_ 0 being the per-round average budget initially assigned
to the agent, for _𝑚_ ∈[ _𝑀_ ] . Moreover, we have _𝐵_ 1 ≤ _𝐵_ max, where _𝐵_ max = [ _𝐵_ 1 _,_ max _,_ - · · _, 𝐵_ _𝑀,_ max ]
represents the maximum budget cap. The inclusion of _𝐵_ max is both practical and general: _𝐵_ max
captures practical constraints such as battery capacity for energy resources, space constraint for
product inventory, among others, and the budget cap can be effectively voided when setting a large
_𝐵_ _𝑚,_ max →∞ for _𝑚_ ∈[ _𝑀_ ], to which case our design also applies.
At the beginning of each round _𝑡_ ∈[ _𝑇_ ], the agent is presented with a utility function _𝑓_ _𝑡_ ( _𝑥_ ) :
R + _[𝑀]_ [→R] [+] [, where] _[ 𝑥]_ [∈X] [ is the allocation decision. Additionally, the agent also receives a potential]


ˆ
budget replenishment _𝐸_ [ˆ] _𝑡_ = � _𝐸_ 1 _,𝑡_ _,_ - · · _,_ ˆ _𝐸_ _𝑀,𝑡_ � ∈R + _[𝑀]_ [, resulting in a total budget of] [ min] � _𝐵_ _𝑡_ + _𝐸_ [ˆ] _𝑡_ _, 𝐵_ max � =


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


Online Allocation with Replenishable Budgets: Worst Case and Beyond 4:5


_𝐵_ _𝑡_ + _𝐸_ _𝑡_, available for allocation at round _𝑡_, where _𝐵_ _𝑡_ is the remaining budget at the end of round _𝑡_ .
In other words, due to the budget cap, the actual budget replenishment is _𝐸_ _𝑡_ = min( _𝐸_ [ˆ] _𝑡_ _, 𝐵_ max − _𝐵_ _𝑡_ )
at round _𝑡_ .
The agent’s allocation decision for round _𝑡_ is _𝑥_ _𝑡_ = [ _𝑥_ 1 _,𝑡_ _,_  - · · _,𝑥_ _𝑀,𝑡_ ] ∈X, where X = { _𝑥_ ∈R + _[𝑀]_ [|] [0] [ ≤]
_𝑥_ ≤ _𝑥_ ¯} with ¯ _𝑥_ = [ _𝑥_ ¯ 1 _,_ - · · _,_ ¯ _𝑥_ _𝑀_ ] representing the maximum allocation for each resource type at each
round. Note that we have ¯ _𝑥_ ≤ _𝐵_ max since otherwise the maximum budget cap is more stringent
while the maximum allocation constraint ¯ _𝑥_ is never binding.
Given the budget replenishment and the agent’s allocation decision, the budget evolves as
_𝐵_ _𝑡_ +1 = min _𝐵_ _𝑡_ + _𝐸_ [ˆ] _𝑡_ _, 𝐵_ max − _𝑥_ _𝑡_ = _𝐵_ _𝑡_ + _𝐸_ _𝑡_ − _𝑥_ _𝑡_ for round _𝑡_ + 1. Thus, the information revealed to the
� �

agent at the beginning of each round _𝑡_ can be summarized as _𝑦_ _𝑡_ = ( _𝑓_ _𝑡_ _,_ _𝐸_ [ˆ] _𝑡_ ), while all the information
for a sequence can be written as _𝑦_ = [ _𝑦_ 1 _,_ - · · _,𝑦_ _𝑇_ ] ∈Y, where Y denotes the space of all possible
episodic information. When the context is clear, we also use _𝑦_ to denote a sequence. Any remaining
budgets at the end of an sequence are wasted without rolling over to the next sequence. If an
algorithm _𝜋_ is used to solve the problem with information _𝑦_, the total the total utility is denoted as
_𝐹_ _𝑇_ _[𝜋]_ [(] _[𝑦]_ [)][ =][ �] _[𝑇]_ _𝑡_ =1 _[𝑓]_ _[𝑡]_ [(] _[𝑥]_ _[𝑡]_ [)][.]
To summarize, for a sequence _𝑦_, the _offline_ problem can be formulated as



max
_𝑥_ 1: _𝑇_ ∈X _[𝑇]_



_𝑇_
∑︁ _𝑓_ _𝑡_ ( _𝑥_ _𝑡_ ) (1a)

_𝑡_ =1



_𝑠.𝑡.,_ _𝑥_ _𝑡_ ≤ _𝐵_ _𝑡_ + _𝐸_ _𝑡_ and _𝑥_ _𝑡_ ∈X _,_ ∀ _𝑡_ ∈[ _𝑇_ ] (1b)


ˆ
_𝐵_ _𝑡_ +1 = _𝐵_ _𝑡_ + _𝐸_ _𝑡_ − _𝑥_ _𝑡_ and _𝐸_ _𝑡_ = min _𝐸_ _𝑡_ _, 𝐵_ max − _𝐵_ _𝑡_ _,_ ∀ _𝑡_ ∈[ _𝑇_ ] (1c)
� �


Next, we make the following standard assumptions on the utility function _𝑓_ _𝑡_ ( _𝑥_ ) for _𝑡_ ∈[ _𝑇_ ].


**Assumption 1** (Utility function _𝑓_ _𝑡_ ( _𝑥_ ) ) **.** For any _𝑡_ ∈[ _𝑇_ ], the utility function _𝑓_ _𝑡_ ( _𝑥_ ) : R + _[𝑀]_ [→R] [+] [is]
assumed to be non-negative, have subgradients at each point of _𝑥_ ∈X . In addition, we assume
_𝑓_ _𝑡_ (0) = 0 and sup _𝑓_ _𝑡_ ( _𝑥_ ) = _𝑓_ [¯] for _𝑡_ ∈[ _𝑇_ ] and _𝑥_ ∈X.


The assumptions are standard in the literature on online allocation with budget constraints

[ 9, 11, 40 ]. Note that we do not require concavity of the utility functions, making our algorithms
applicable for a wide range of applications.


**2.2** **Performance Metrics**

With complete information _𝑦_ = [ _𝑦_ 1 _,_ - · · _,𝑦_ _𝑇_ ] ∈Y provided to the agent at the beginning of a
sequence, the problem in (1) can be efficiently solved via subgradient methods for constrained
optimization [ 13, 16, 27 ]. If the utility functions are concave, subgradient methods such as the
projected subgradient method and the primal-dual subgradient method have provable convergence
guarantees [ 16, 27 ]. Nonetheless, in practice, the agent only has access to online information _𝑦_ 1: _𝑡_
before making its decision _𝑥_ _𝑡_ at round _𝑡_ ∈[ _𝑇_ ], adding substantial challenges.
Our goal is to design an online algorithm _𝜋_ that maps available online information _𝑦_ 1: _𝑡_ to a
decision _𝑥_ _𝑡_ ∈X subject to the budget constraint (1b) at each round _𝑡_ ∈[ _𝑇_ ] . To measure the decision
quality of an online algorithm _𝜋_, we use the following metrics that capture the _worst_ -case and
_average_ -case performance, respectively.


**Definition 1** (Asymptotic competitive ratio [ 10, 14 ]) **.** The asymptotic competitive ratio of an online
algorithm _𝜋_ is _𝐶𝑅_ _[𝜋]_ if lim _𝑇_ →∞ sup _𝑦_ ∈Y _𝑇_ 1 � _𝑂𝑃𝑇_ ( _𝑦_ ) − _𝐶𝑅_ 1 ~~_[𝜋]_~~ _[𝐹]_ _𝑇_ _[𝜋]_ [(] _[𝑦]_ [)][�] [≤] [0, where] _[ 𝐹]_ _𝑇_ _[𝜋]_ [(] _[𝑦]_ [)][ =][ �] _[𝑇]_ _𝑡_ =1 _[𝑓]_ _[𝑡]_ [(] _[𝑥]_ _[𝑡]_ [)] [ is]
the total utility of algorithm _𝜋_ and _𝑂𝑃𝑇_ ( _𝑦_ ) is the optimal utility obtained by the oracle given offline
information.


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


4:6 Jianyi Yang, et al.


**Definition 2** (Average utility) **.** Given an online algorithm _𝜋_, the average utility is defined as
_𝐴𝑉𝐺_ _[𝜋]_ = E _𝑦_ ∈Y � _𝐹_ _𝑇_ _[𝜋]_ [(] _[𝑦]_ [)] �, where the expectation is over the sequence information _𝑦_ ∼ P _𝑦_ .


Both competitive ratio and average utility are important in practice, characterizing the robustness
of an online algorithm (in terms of its utility ratio to the optimal oracle) and its quality for typical
problem instances, respectively. Here, we consider an asymptotic competitive ratio (in the sense of
_𝑇_ →∞ ) because of the intrinsic hardness of our problem — even for online allocation of a fixed
budget without replenishment, only an asymptotic competitive ratio is attainable in the state of
the art [ 11 ]. We shall design in Section 3 online allocation algorithms to address the worst-case
robustness, while we will consider the average performance (subject to a worst-case robustness
constraint) in Section 4.


**2.3** **Application Examples**


We now provide a few examples as motivating applications to make our model more concrete.
_Online advertising with budget replenishment._ Online advertisement serves as a prominent, if not
the most prominent, source of revenue for Internet companies [ 11 ]. Advertisers need to dynamically
set a biding budget, which will then be used by the publisher to maximize profits or the number
of impressions for advertisers per their contracts with the publisher. Meanwhile, they can also
increase budgets anytime they like. Thus, by viewing the bidding budget as an online decision, this
problem fits nicely into the online allocation of replenishable budgets.
_Sustainable AI inference._ Nowadays, the rapidly increasing demand for artificial intelligence
(AI) inference, especially large language models, has resulted in large carbon emissions [ 43 ]. To
achieve sustainable AI inference, it is important to exploit renewable generation to replenish on-site
energy storage. Meanwhile, for the same AI inference service, there often exist multiple models
(e.g., eight different GPT-3 models [ 17 ]), each having a distinct model size to offer a flexible tradeoff
between accuracy performance and energy consumption. However, the renewables are known to
be time-varying and unstable. Thus, by viewing the intermittent renewables as replenished budgets,
the resource manager needs to schedule an appropriate AI model for inference in an online manner
to maximize the utility (e.g. maximizing the accuracy) given available energy constraints [51, 53].
_Online inventory management with dynamic replenishment._ Manufacturers need to dynamically
dispatch available inventory to different distributors based on market demands. Meanwhile, they
will also replenish the inventory through newly manufactured products. The goal is to manage
the available inventory to maximize the total profit/revenue given dynamic replenishment and
environment (e.g., market demands and supply-chain situation), to which our model is well suited.


**3** **OACP: OPPORTUNISTIC ALLOCATION WITH CONSERVATIVE PRICING**


In this section, we address the worst-case robustness in adversarial settings and design an asymptotically competitive online algorithm, called OACP, that conservatively updates the dual variable based
on mirror descent and opportunistically allocates replenished budgets. Using a novel technique,
OACP provably offers the optimal worst-case performance guarantees for adversarial settings of
online allocation with replenishable budgets (Theorem 3.1). Then, by making an additional assumption on the minimum budget replenishment, we extend OACP to OACP+, which offers an improved
asymptotic competitive ratio (Theorem 3.2).
To solve the online allocation problem in (1), one can equivalently relax the budget constraints
using Lagrangian techniques. More specifically, instead of directly solving (1), we introduce a
regularizer and solve ˆ _𝑥_ _𝑡_ = arg max _𝑥_ ∈X { _𝑓_ _𝑡_ ( _𝑥_ ) − _𝜇_ _𝑡_ [⊤] _[𝑥]_ [}] [ where] _[ 𝜇]_ _[𝑡]_ [∈R] + _[𝑀]_ [is the Lagrangian multiplier]
vector (a.k.a., _dual_ variable) with each entry corresponding to one resource budget constraint. The


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


Online Allocation with Replenishable Budgets: Worst Case and Beyond 4:7


**Algorithm 1** Opportunistic Allocation with Conservative Pricing (OACP)


**Require:** Initialize dual variable _𝜇_ 1, and budget _𝐵_ 1 = _𝜌𝑇_ for _𝜌_ _>_ 0

1: **for** _𝑡_ = 1 to _𝑇_ **do**

2: Receive utility function _𝑓_ _𝑡_ ( _𝑥_ ) and potential budget replenishment _𝐸_ [ˆ] _𝑡_ .

3: Get the actual replenished budget _𝐸_ _𝑡_ = min{ _𝐸_ [ˆ] _𝑡_ _, 𝐵_ max − _𝐵_ _𝑡_ }
4: Pre-select action _𝑥_ _𝑡_ based on _𝜇_ _𝑡_ : ˆ _𝑥_ _𝑡_ = arg max _𝑥_ ∈X { _𝑓_ _𝑡_ ( _𝑥_ ) − _𝜇_ _𝑡_ [⊤] _[𝑥]_ [}]
5: **if** ˆ _𝑥_ _𝑡_ ≤ _𝐵_ _𝑡_ + _𝐸_ _𝑡_ **then**


ˆ
6: _𝑥_ _𝑡_ = ˆ _𝑥_ _𝑡_ and _𝑔_ _𝑡_ = − _𝑥_ _𝑡_ + _𝜌_ //for conservative pricing
7: **else**

8: _𝑥_ _𝑡_ = 0 and _𝑔_ _𝑡_ = 0
9: **end if**

10: Update budget _𝐵_ _𝑡_ +1 = _𝐵_ _𝑡_ + _𝐸_ _𝑡_ − _𝑥_ _𝑡_
11: Dual mirror descent:
_𝜇_ _𝑡_ +1 = arg min _𝜇_ ≥0 _𝑔_ _𝑡_ [⊤] _[𝜇]_ [+] _𝜂_ [1] _[𝑉]_ _[ℎ]_ [(] _[𝜇, 𝜇]_ _[𝑡]_ [)] [ where] _[ 𝑉]_ _[ℎ]_ [(] _[𝜇, 𝜇]_ _[𝑡]_ [)][ =] _[ ℎ]_ [(] _[𝜇]_ [) −] _[ℎ]_ [(] _[𝜇]_ _[𝑡]_ [) −] [▽] _[ℎ]_ [(] _[𝜇]_ _[𝑡]_ [)] [⊤] [(] _[𝜇]_ [−] _[𝜇]_ _[𝑡]_ [)] [ is the]

Bregman divergence in which _ℎ_ ( _𝜇_ ) is a _𝜎_ -strongly convex reference function (Assumption 2)
12: **end for**


interpretation of _𝜇_ _𝑡_ is that it can be viewed as the resource _price_ [ 49, 56 ]: a higher price encourages
resource conservation to meet the budget constraints, and vice versa.
If we were able to optimally set _𝜇_ _𝑡_ ∈R + _[𝑀]_ [for] _[ 𝑡]_ [∈[] _[𝑇]_ []] [, we could optimally solve] [ (][1][)] [ while satisfying]
the per-round budget constraints. Nonetheless, like in the original problem (1), finding the optimal
_𝜇_ _𝑡_ for _𝑡_ ∈[ _𝑇_ ] requires the complete offline information _𝑦_ = [ _𝑦_ 1 _,_ - · · _,𝑦_ _𝑇_ ] at the beginning of an
episode, but this information is clearly lacking for online allocation.
Despite this challenge, the interpretation of the dual variable _𝜇_ _𝑡_ as the resource price at round
_𝑡_ ∈[ _𝑇_ ] provides us with inspiration for the design of OACP . Specifically, in view of the dynamic
budget replenishment _𝐸_ _𝑡_, we propose to _conservatively_ update the price _𝜇_ _𝑡_ +1 to a higher value for
each round _𝑡_ + 1 as if _𝐸_ _𝑡_ does not exist, and then _opportunistically_ use the actually available budget
_𝐵_ _𝑡_ + _𝐸_ _𝑡_ . Our algorithm, called OACP, is described in Algorithm 1.


**3.1** **Competitive Algorithm Design**


At each round _𝑡_ ∈[ _𝑇_ ], given _𝜇_ _𝑡_ and online information, we solve the following relaxed optimization problem:

ˆ
_𝑥_ _𝑡_ = arg max _𝑡_ _[𝑥]_ [}] _[.]_ (2)
_𝑥_ ∈X [{] _[𝑓]_ _[𝑡]_ [(] _[𝑥]_ [) −] _[𝜇]_ [⊤]


Next, we check if ˆ _𝑥_ _𝑡_ satisfies the current budget constraint _𝐵_ _𝑡_ + _𝐸_ _𝑡_ : we set _𝑥_ _𝑡_ = ˆ _𝑥_ _𝑡_ if the budget
constraint is satisfied, and _𝑥_ _𝑡_ = 0 otherwise. Then, we update the dual variable based on mirror
descent _𝜇_ _𝑡_ +1 = arg min _𝜇_ ≥0 _𝑔_ _𝑡_ [⊤] _[𝜇]_ [+] [1] _[𝑉]_ _[ℎ]_ [(] _[𝜇, 𝜇]_ _[𝑡]_ [)] [, where] _[ 𝑉]_ _[ℎ]_ [(] _[𝜇, 𝜇]_ _[𝑡]_ [)][ =] _[ ℎ]_ [(] _[𝜇]_ [) −] _[ℎ]_ [(] _[𝜇]_ _[𝑡]_ [) −] [▽] _[ℎ]_ [(] _[𝜇]_ _[𝑡]_ [)] [⊤] [(] _[𝜇]_ [−] _[𝜇]_ _[𝑡]_ [)] [ is]



descent _𝜇_ _𝑡_ +1 = arg min _𝜇_ ≥0 _𝑔_ _𝑡_ [⊤] _[𝜇]_ [+] _𝜂_ [1] _[𝑉]_ _[ℎ]_ [(] _[𝜇, 𝜇]_ _[𝑡]_ [)] [, where] _[ 𝑉]_ _[ℎ]_ [(] _[𝜇, 𝜇]_ _[𝑡]_ [)][ =] _[ ℎ]_ [(] _[𝜇]_ [) −] _[ℎ]_ [(] _[𝜇]_ _[𝑡]_ [) −] [▽] _[ℎ]_ [(] _[𝜇]_ _[𝑡]_ [)] [⊤] [(] _[𝜇]_ [−] _[𝜇]_ _[𝑡]_ [)] [ is]

the Bregman divergence defined with respect to a reference function _ℎ_ ( _𝜇_ ).
The goal of mirror descent is to update the dual variable _𝜇_ _𝑡_ +1 such that it can set a resource
_price_ that reflects the current budget level while staying not too far away from the current dual
variable _𝜇_ _𝑡_ as regularized by _𝜂_ [1] _[𝑉]_ _[ℎ]_ [(] _[𝜇, 𝜇]_ _[𝑡]_ [)] [ in terms of Bregman divergence. In particular, the usage]

of mirror descent to update dual variables for online constrained optimization has begun to be
explored recently [ 7, 9, 11 ]. Nonetheless, the prior studies on online allocation under adversarial
settings have only considered a fixed budget without dynamic budget replenishment [11].
**Key insight.** The key insight of OACP lies in how we set _𝑔_ _𝑡_ and choose _𝑥_ _𝑡_ in Lines 5 and 6 of

ˆ
Algorithm 1. The dual variable _𝜇_ _𝑡_ is updated based on _𝑔_ _𝑡_ = − _𝑥_ _𝑡_ + _𝜌_, whose inverse (i.e., ˆ _𝑥_ _𝑡_ − _𝜌_ )
measures the overuse of the current allocation compared with a reference per-round budget _𝜌_ = _[𝐵]_ [1] [.]



_𝑇_ [.]



Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


4:8 Jianyi Yang, et al.



When _𝑔_ _𝑡_ is smaller, the degree of budget overuse is greater, and _𝜇_ _𝑡_ +1 tends to be greater in the
mirror descent step, encouraging the agent to use fewer resources at round _𝑡_ + 1. Under the setting
of no budget replenishment, it is natural to set the per-round budget _𝜌_ = _[𝐵]_ _𝑇_ [1] [to evaluate the degree]

of over-consumption for each round. Nonetheless, in the presence of budget replenishment, we
cannot simply use _𝜌_ + _𝐸_ _𝑡_ as the reference to incorporate new replenishment _𝐸_ _𝑡_ in resource pricing.
The reason is that the sequence of _𝐸_ _𝑡_ can be arbitrary and the future replenishment _𝐸_ _𝑡_ +1 _,_ - · · _, 𝐸_ _𝑇_
is unknown. As a result, aggressively using ˜ _𝜌_ = _𝜌_ + _𝐸_ _𝑡_ as the reference per-round resource
consumption can result in an unnecessarily low resource price _𝜇_ _𝑡_ +1 . Instead, OACP still sets the
reference per-round budget as _𝜌_ = _[𝐵]_ _𝑇_ [1] [as if no budget replenishment were received. Consequently,]

the resource price _𝜇_ _𝑡_ +1 tends to be higher than using _𝜌_ + _𝐸_ _𝑡_ otherwise, encouraging the agent to be
more frugal in resource consumption. On the other hand, the budget replenishment _𝐸_ _𝑡_ can be still
used opportunistically by increasing the actual available budget from _𝐵_ _𝑡_ to _𝐵_ _𝑡_ + _𝐸_ _𝑡_ (Line 5). Thus, by
doing so, OACP tends to be _more conservative in resource pricing (i.e.,_ _𝜇_ _𝑡_ _), while still opportunistically_
_using budget replenishment in actual allocation decisions_ .
Next, to make Algorithm 1 self-contained, we specify the following assumptions on the reference
function _ℎ_ ( _𝜇_ ) used in the mirror descent step.


**Assumption 2** (Reference function _ℎ_ ( _𝜇_ ) ) **.** The reference function _ℎ_ ( _𝜇_ ) : R + _[𝑀]_ [→R] [ is differentiable]
and _𝜎_ -strongly convex in ∥· ∥ 1 -norm in R + _[𝑀]_ [, i.e.,] _[ ℎ]_ [(] _[𝜇]_ [) −] _[ℎ]_ [(] _[𝜇]_ [′] [) ≥] [▽] _[ℎ]_ [(] _[𝜇]_ [′] [)] [⊤] [(] _[𝜇]_ [−] _[𝜇]_ [′] [) +] _[𝜎]_ 2 [∥] _[𝜇]_ [−] _[𝜇]_ [′] [∥] 1 [2] [for]

any _𝜇, 𝜇_ [′] ∈R + _[𝑀]_ [.]



Assumption 2 is standard in the analysis of mirror descent-based algorithms [ 9, 11 ]. Along with
Assumption 1 on the utility function, it essentially ensures that there is always a unique solution
in the mirror descent step in Line 11 of Algorithm 1. Importantly, this step can recover common
gradient-based update algorithms by a proper choice of the reference function. For example, with
_ℎ_ ( _𝜇_ ) = [�] _𝑚_ _[𝑀]_ =1 _[𝜇]_ _[𝑚]_ [log][(] _[𝜇]_ _[𝑚]_ [)] [, the update in Line 11 of Algorithm][ 1][ becomes] _[ 𝜇]_ _[𝑡]_ [+][1] [ =] _[ 𝜇]_ _[𝑡]_ [⊙] [exp][(−] _[𝜂𝑔]_ _[𝑡]_ [)] [ and]
captures multiplicative weight updates, where the operator “ ⊙ ” is the element-wise product [ 6 ];
for _ℎ_ ( _𝜇_ ) = [1] 2 [∥] _[𝜇]_ [∥] 2 [2] [, the update rule becomes] _[ 𝜇]_ _[𝑡]_ [+][1] [ =][ [] _[𝜇]_ _[𝑡]_ [−] _[𝜂𝑔]_ _[𝑡]_ []] [+] [ and recovers online sub-gradient]

descent method [11].


**3.2** **Performance Analysis**


We proceed with the analysis of OACP in terms of its worst-case performance. Our result highlights
that OACP is asymptotically competitive against the offline oracle _𝑂𝑃𝑇_, generalizing the prior results
on the allocation of a fixed budget [11] to replenishable budgets.


**Theorem 3.1.** _For any episode 𝑦_ ∈Y _and 𝜂_ _>_ 0 _, by Algorithm 1, the utility of_ OACP _satisfies_




_[𝜂][𝑇]_
_𝑂𝑃𝑇_ ( _𝑦_ ) − _𝛼𝐹_ _𝑇_ [OACP] ( _𝑦_ ) ≤ _𝛼_ _𝑓_ [¯] + _[𝛼]_ [(][ ¯] _[𝜌]_ [+ ][∥] _[𝑥]_ [¯][∥] [∞] [)] [2]



(3)
_𝜂_ _[𝑉]_ _[ℎ]_ [(] _[𝜇, 𝜇]_ [1] [)] _[,]_




_[𝑥]_ [∞] _[𝜂]_

+ _[𝛼]_
2 _𝜎_



_where_ _𝛼_ = max _𝑚_ ∈[ _𝑀_ ] _𝑥𝜌_ ¯ _𝑚𝑚_ _[,]_ [ ¯] _[𝜌]_ [=][ max] _[𝑚]_ [∈[] _[𝑀]_ []] _[ 𝜌]_ _[𝑚]_ _[is the maximum per-round average budget initially]_
_assigned to the agent at round_ _𝑡_ = 1 _,_ ¯ _𝑥_ _is the maximum per-round resource allocation constraint,_
_𝑉_ _convex reference function_ _with_ _ℎ_ ( _𝜇, 𝜇 𝑗_ 1 =) arg min _is the Bregman divergence between_ _𝑚_ ∈M _𝐴_ _𝑉 ℎ_ _ℎ_ ( _, and_ _𝛼𝜌𝑓_ ¯ _𝑚_ _𝜇_ _[𝑒]_ _[𝑚]_ = _[, 𝜇]_ 0 [1] _if Line 5 of Algorithm_ [)] _[ where]_ _𝜇_ [ M] _and the initial dual variable_ _[𝐴]_ [=] � _𝑚_ | ∃ _1_ _𝑡_ _is always true, and otherwise,_ ∈[ _𝑇_ ] _such that 𝜇_ ˆ _𝑥_ 1 _𝑚,𝑡_ _given the_ _>_ ( _𝐵_ _𝑡_ + _𝜎 𝐸 𝜇_ _-strongly_ _𝑡_ =) _𝑚𝛼𝜌_ � _𝑓_ ¯ _,_ _𝑒_ _𝑗_ _[𝑒]_ _𝑚_ _[𝑗]_

_is a standard_ _𝑀_ _-dimensional unit vector. Furthermore, by optimally setting_ _𝜂_ = _𝜌_ ¯+∥1 _𝑥_ ¯ ∥ ∞ ~~√~~ 2 _𝜎𝑉_ _ℎ_ ( _𝜇, 𝜇_ 1 )/ _𝑇_ _,_

_we have_



�



_𝛼_ _𝑓_ [¯] + _𝛼_ ( ¯ _𝜌_ + ∥ _𝑥_ ¯∥ ∞ )

�



√︂



_𝑉_ _ℎ_ ( _𝜇, 𝜇_ 1 ) _𝑇_


2 _𝜎_



lim
_𝑇_ →∞ _𝑦_ [sup] ∈Y



1 � _𝑂𝑃𝑇_ ( _𝑦_ ) − _𝛼𝐹_ _𝑇_ OACP ( _𝑦_ ) [�] ≤ lim 1
_𝑇_ _𝑇_ →∞ _𝑇_



= 0 _,_ (4)



Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


Online Allocation with Replenishable Budgets: Worst Case and Beyond 4:9



_i.e.,_ OACP _achieves an asymptotic competitive ratio of_ [1]



_𝑥𝜌_ ¯ _𝑚𝑚_ _[against][ 𝑂𝑃𝑇]_ _[.]_ [1]




[1] _𝜌_ ¯ _𝑚_

_𝛼_ [=][ min] _[𝑚]_ [∈[] _[𝑀]_ []] _𝑥_



The proof of Theorem 3.1 is deferred to Appendix A to keep the main body of the paper more
concise for better readability. Our proof relies on a technique specifically designed for budget
replenishment. Concretely, without budget replenishment, the allocation algorithm (e.g., DMD in

[ 11 ]) stops allocation whenever any resource type in the initial budget _𝐵_ 1 is exhausted. In contrast,
OACP continues allocation until the end of an episode due to new budget replenishment. To account
for this, we introduce a group T _𝐴_ of rounds that each has a budget violation event, and bound the
total utility for rounds that are not in T _𝐴_ .
Theorem 3.1 can be interpreted as follows. Without optimally setting _𝜂_, by rearranging the terms



_𝛼_ [1] _[𝑂𝑃𝑇]_ [(] _[𝑦]_ [) −] _[𝑓]_ [¯][−] [(][ ¯] _[𝜌]_ [+][∥] _[𝑥]_ [¯] 2 [∥] _𝜎_ [∞] [)] [2] _[𝜂][𝑇]_



in (3), we have _𝐹_ _𝑇_ [OACP] ( _𝑦_ ) ≥ _𝛼_ [1]




[∞] _[𝜂]_ − [1]

2 _𝜎_




_[𝑓]_ [−]

in (3), we have _𝐹_ _𝑇_ ( _𝑦_ ) ≥ _𝛼_ _[𝑂𝑃𝑇]_ [(] _[𝑦]_ [) −] 2 _𝜎_ [∞] − _𝜂_ _[𝑉]_ _[ℎ]_ [(] _[𝜇, 𝜇]_ [1] [)] [. That is, for any episode] _[ 𝑦]_ [∈Y] [,]

OACP can obtain a total utility of at least _𝛼_ [1] [times the optimal oracle’s utility, minus per-round]

utility bound achieves an asymptotic competitive ratio bound of _𝑓_ [¯] and a term related to the convergence of _𝛼_ [1] [as] _[ 𝑇]_ _𝜇_ [→∞] . Moreover, by setting [. The parameter] _[ 𝛼]_ _𝜂_ [=] ∼ [ max] _𝑂_ ( ~~√~~ _[𝑚]_ [1] _𝑇_ [∈[] [)] _[𝑀]_ [,] [ OACP] []] _𝑥𝜌_ ¯ _𝑚𝑚_

measures how stringent the initially assigned per-round budget is with respect to the agent’s own
maximum allocation constraint. Naturally, the larger _𝛼_ (i.e., the initial budget is relatively more
limited), a lower competitive ratio bound. Moreover, the asymptotic competitive ratio bound in
Theorem 3.1 matches the optimal bound for online allocation of a fixed budget [11].
We also note that, with the added uncertainties due to budget replenishment, the optimal (offline)
resource price _𝜇_ _𝑡_ [∗] [can also be time-varying, while the optimal resource price] _[ 𝜇]_ [∗] [is fixed when]
without budget replenishment [ 11 ]. Consequently, even if we aggressively update the resource
price _𝜇_ _𝑡_ by directly incorporating replenished budgets at each round, there is still no hope to learn
the optimal dynamic resource price _𝜇_ _𝑡_ [∗] [with a sublinear regret (or an asymptotic competitive ratio]
of 1); instead, we can incur additional utility losses due to aggressive but potentially incorrect
tracking of _𝜇_ _𝑡_ [∗] [in an adversarial setting. Therefore,] [ OACP] [ utilizes the design of conservative pricing]
while using opportunistic allocation for actual decisions. It adds to the literature by generalizing
the state-of-the-art (asymptotically) competitive online algorithm for the setting of a fixed budget

[11] to replenishable budgets.
In our setting with replenishable budgets, the adversary naturally has more power than the setting
of a fixed budget, as it can adversrially present budget replenishments to the agent. Thus, achieving
the same optimal asymptotic competitive ratio as that of state-of-the-art DMD for fixed budget
allocation [ 11 ] demonstrates the merit of OACP in terms of addressing additional uncertainties of
replenished budget.
Importantly, our asymptotic competitive ratio [1] [is optimal in the adversarial budget replenish-]



_𝑇_ [)] [,] [ OACP]



achieves an asymptotic competitive ratio bound of [1]



Importantly, our asymptotic competitive ratio _𝛼_ [is optimal in the adversarial budget replenish-]

ment setting. Specifically, in the adversarial case, it is possible that there is zero budget replenishment, or the budget replenishment only arises in the last decision round and the utility function for
this round is chosen as zero by the adversary. As a consequence, the replenished budget cannot be
utilized to improve the utility, and our setting essentially reduces to the no budget replenishment
setting in the worst case. This means that without further assumptions on the budget replenishment,
one cannot find a higher competitive ratio than the optimal bound _𝛼_ [1] [for online allocation with a]

fixed budget [11].



**3.3** **Extension to OACP+ with Minimum Budget Replenishment Assumption**


In the unrestricted adversarial budget replenishment case, there can be zero budget replenishment
and hence, one cannot expect a higher asymptotic competitive ratio than that of the optimal bound
for fixed budget allocation. Next, to avoid the trivial case of no budget replenishment and improve


1 Throughout the paper, the asymptotic competitive ratio is naturally no greater than 1, i.e., _𝐶𝑅_ OACP = min{1 _,_ _𝛼_ 1 [}][.]


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


4:10 Jianyi Yang, et al.


**Algorithm 2** Opportunistic Allocation with Conservative Pricing + (OACP+)


**Require:** Unit frame length _𝑇_ [∗] and initial budget _𝐵_ 1 = _𝜌𝑇_ for _𝜌_ _>_ 0

1: **for** frame _𝑖_ = 1 to _𝐾_ **do**
2: Initialize _𝜇_ _𝑇_ _𝑖_ −1 +1, set learning rate _𝜂_ _𝑖_ _>_ 0, assign the budget _𝐵_ _𝑇_ [(] _[𝑖]_ _𝑖_ − [)] 1 +1 [=] _[ 𝐵]_ [(] _[𝑖]_ [)] [ as Eqn.] [ (][5][)] [ and]

ˆ
_𝜌_ _𝑖_ = _𝐵_ [(] _[𝑖]_ [)] /( _𝑇_ _𝑖_ − _𝑇_ _𝑖_ −1 ), where _𝑇_ _𝑖_ = (2 _[𝑖]_ − 1) _𝑇_ [∗] .
3: **for** _𝑡_ = _𝑇_ _𝑖_ −1 + 1 to _𝑇_ _𝑖_ **do**

4: Receive utility function _𝑓_ _𝑡_ ( _𝑥_ ).
5: Pre-select action _𝑥_ _𝑡_ based on _𝜇_ _𝑡_ : ˆ _𝑥_ _𝑡_ = arg max _𝑥_ ∈X { _𝑓_ _𝑡_ ( _𝑥_ ) − _𝜇_ _𝑡_ [⊤] _[𝑥]_ [}]

6: **if** ˆ _𝑥_ _𝑡_ ≤ _𝐵_ _𝑡_ [(] _[𝑖]_ [)] **then**

ˆ
7: _𝑥_ _𝑡_ = ˆ _𝑥_ _𝑡_ and _𝑔_ _𝑡_ = − _𝑥_ _𝑡_ + ˆ _𝜌_ _𝑖_
8: **else**

9: _𝑥_ _𝑡_ = 0 and _𝑔_ _𝑡_ = 0
10: **end if**

11: Update budget _𝐵_ _𝑡_ [(] + _[𝑖]_ [)] 1 [=] _[ 𝐵]_ _𝑡_ [(] _[𝑖]_ [)] − _𝑥_ _𝑡_ and the actual remaining budget _𝐵_ _𝑡_ +1 = _𝐵_ _𝑡_ + _𝐸_ _𝑡_ − _𝑥_ _𝑡_
12: Update dual _𝜇_ _𝑡_ +1 = arg min _𝜇_ ≥0 _𝑔_ _𝑡_ [⊤] _[𝜇]_ [+] _𝜂_ [1] _𝑖_ _[𝑉]_ _[ℎ]_ [(] _[𝜇, 𝜇]_ _[𝑡]_ [)][.]

13: **end for**

14: **end for**


the asymptotic competitive ratio, we make a mild assumption on the minimum budget replenishment
every _𝑇_ [∗] rounds (referred to as a unit frame) and propose a new algorithm called OACP+.


_3.3.1_ _The Design of_ OACP+ _._ As discussed in the key insight of Algorithm 1, aggressively setting

ˆ
_𝑔_ _𝑡_ = − _𝑥_ _𝑡_ + _𝜌_ + _𝐸_ _𝑡_ for resource pricing cannot improve the competitive ratio since _𝐸_ _𝑡_ is arbitrary
and _𝜌_ + _𝐸_ _𝑡_ is not a reliable reference per-round budget in the adversarial case. On the other hand,
a higher fixed budget means that the online allocator is less starved and hence can increase the
competitive ratio [ 9, 11 ]. Thus, this provides us with an inspiration to improve the competitive
ratio of OACP : _Batching the budget replenishment and allocating it later as if we had a higher fixed_
_budget._
Concretely, we design a new two-level online allocation algorithm, called OACP+, which divides
an entire episode of _𝑇_ rounds into _𝐾_ frames and batches the budget replenishment in frame _𝑖_
for resource allocation in frame _𝑖_ + 1. Then, within each frame, OACP+ views the effective budget
replenishment (subject to frame-level budget allocation to be specified in Eqn. (5) ) in the previous
frame as if it were a fixed resource and allocates it online.

OACP+ is described in Algorithm 2, where we introduce a unit frame of length _𝑇_ [∗] ≥ 1 rounds
during which a minimum amount of budget is replenished (see Definition 3). Note that OACP+ only
needs the information of _𝑇_ [∗], but does not know the minimum budget replenishment within _𝑇_ [∗]

rounds. Within each frame _𝑖_ ∈[ _𝐾_ ] starting from round _𝑇_ _𝑖_ −1 + 1 to round _𝑇_ _𝑖_, we initialize the dual
variable, assign the budget _𝐵_ [(] _[𝑖]_ [)] as the initial budget for frame _𝑖_, and set the reference per-round
budget ˆ _𝜌_ _𝑖_ = _𝐵_ [(] _[𝑖]_ [)] /( _𝑇_ _𝑖_ − _𝑇_ _𝑖_ −1 ) . Then, by considering that all the budget replenishment in frame _𝑖_ is
deferred for allocation in frame _𝑖_ + 1 (Line 11 of Algorithm 2), we apply OACP with a fixed assigned
frame-level budget _𝐵_ [(] _[𝑖]_ [)] to choose actions for all rounds in frame _𝑖_ . The dual variable is updated
based on the reference per-round budget ˆ _𝜌_ _𝑖_ and learning rate _𝜂_ _𝑖_ for frame _𝑖_ . Note that in Line 6,
we make sure the allocation is not larger than the remaining frame budget _𝐵_ _𝑡_ [(] _[𝑖]_ [)] which is a part
of the fixed assigned frame-level budget _𝐵_ [(] _[𝑖]_ [)] . This means that the new budget replenishment in
frame _𝑖_ is not incorporated in the resource pricing or used for allocation in frame _𝑖_ . The remaining
frame-level budget _𝐵_ _𝑡_ [(] _[𝑖]_ [)] and the actual remaining budget _𝐵_ _𝑡_ are updated simultaneously in Line 11.


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


Online Allocation with Replenishable Budgets: Worst Case and Beyond 4:11



By batching the budget replenishment in frame _𝑖_ and deferring it for allocation in frame _𝑖_ + 1, OACP+
can allocate more resources as if it had a higher fixed budget in frame _𝑖_ + 1.
Nonetheless, to improve the competitive ratio, there are two key challenges in the design of
OACP+— frame construction and frame-level budget assignment — which we address as follows.
**Frame construction.** To defer the budget replenishment in one frame to the next frame and
allocate it as fixed budget, it is crucial to appropriately decide the length of each frame, i.e., frame
construction. An intuitive way of frame construction is to divide the entire episode of _𝑇_ rounds
uniformly into _𝐾_ = ⌈ _𝑇_ / _𝑇_ [∗] ⌉ frames, each with _𝑇_ [∗] ≥ 1 rounds (which is the length of a unit frame).
By doing so, OACP+ incurs an additional term of O(√ _𝑇_ [∗] ) in the reward bound of each frame by

Theorem 3.1 and hence a total additional term of O √ _𝑇_ [∗] ⌈ _𝑇_ / _𝑇_ [∗] ⌉, which grows linearly with
� �



_𝑇_ . Thus, to avoid the additional linear term O √ _𝑇_ [∗] ⌈ _𝑇_ / _𝑇_ [∗] ⌉, OACP+ utilizes a doubling frame
� �

construction as follows.
Specifically, the entire episode of _𝑇_ rounds is divided into _𝐾_ = �log 2 ( _𝑇_ / _𝑇_ [∗] )� frames, where _𝑇_ [∗] ≥ 1
is the length of a unit frame. The _𝑖_ -th frame starts from round _𝑇_ _𝑖_ −1 + 1 and ends at round _𝑇_ _𝑖_, where
_𝑇_ _𝑖_ = ( 2 _[𝑖]_ − 1 ) _𝑇_ [∗] . [2] In other words, assuming the first frame has a length of _𝑇_ [∗] rounds, the length of
frame _𝑖_ = 2 _,_ - · · _, 𝐾_ is 2 _[𝑖]_ [−][1] _𝑇_ [∗], doubling the length of its previous frame _𝑖_ − 1. For each frame _𝑖_, the
additional term incurred by OACP+ is O(√2 _[𝑖]_ [−][1] _𝑇_ [∗] ), the sum of which is still sublinear with respect

to _𝑇_, keeping the asymptotic competitive ratio independent of the choice of the initial dual in each
frame.
**Frame-level budget assignment.** It remains to set the frame-level budget _𝐵_ [(] _[𝑖]_ [)] for each frame _𝑖_
given uncertain future budget replenishment. The initial fixed budget _𝐵_ 1 = _𝑇𝜌_ is proportionally
divided into _𝐾_ frames: the frame-level budget _𝐵_ [(] _[𝑖]_ [)] for each frame _𝑖_ includes a fixed budget 2 _[𝑖]_ [−][1] _𝑇_ [∗] _𝜌_,
where 2 _[𝑖]_ [−][1] _𝑇_ [∗] is the length of frame _𝑖_ . Additionally, the assigned frame-level budget _𝐵_ [(] _[𝑖]_ [)] also includes
an additive budget Ω _𝑖_ which comes from the budget replenishment and unused budgets assigned
in previous frames. Without a maximum budget cap (i.e. _𝐵_ max = ∞ ), we can directly set Ω _𝑖_ as the
actual budget accumulation _𝐵_ _𝑇_ _𝑖_ −1 +1 −( _𝑇_ − _𝑇_ _𝑖_ −1 ) _𝜌_, where _𝐵_ _𝑇_ _𝑖_ −1 +1 is the actual remaining budget at
the beginning of frame _𝑖_ and ( _𝑇_ − _𝑇_ _𝑖_ −1 ) _𝜌_ = ( _𝑇_ −( 2 _[𝑖]_ [−][1] − 1 ) _𝑇_ [∗] ) _𝜌_ is the sum of the fixed budget
assignment reserved for the remaining frames (including frame _𝑖_ ). Thus, by combining the fixed
budget and replenished budget (including unused assignments) from previous frames, the assigned
total budget for frame _𝑖_ is _𝐵_ [(] _[𝑖]_ [)] = _𝐵_ _𝑇_ _𝑖_ −1 +1 −( _𝑇_ −(2 _[𝑖]_ − 1) _𝑇_ [∗] ) _𝜌_ .
However, if the maximum budget cap _𝐵_ max exists, it can restrict the actual budget replenishment.
Thus, if we assign all the actually accumulated budget for frame _𝑖_, it can happen that little additional
budgets (other than the fixed budget 2 _[𝑖]_ _𝑇_ [∗] _𝜌_ ) can be used for frame _𝑖_ + 1. To further explain this
point, consider an online allocation problem with a linear utility function _𝑓_ _𝑡_ ( _𝑥_ ) = _< 𝑐_ _𝑡_ _,𝑥_ _>_ (i.e.,
the inner product of _𝑐_ _𝑡_ and _𝑥_ ). Suppose that the remaining budget _𝐵_ _𝑇_ 1 +1 at the beginning of the
second frame (which has a length 2 _𝑇_ [∗] rounds) is as large as _𝐵_ max . This is possible if there is a large
budget replenishment during the first frame. As a result, new budget replenishments cannot be
accumulated due to the budget cap _𝐵_ max unless some budgets have been consumed. Assume that the
budget replenishment _𝐸_ [ˆ] _𝑡_ and context parameter _𝑐_ _𝑡_ for the second frame are as follows. In the first
_𝑇_ [∗] + 1 rounds of the second frame, the budget replenishment is _𝐸_ [ˆ] _𝑡_ _>_ 0 and the context is _𝑐_ _𝑡_ = 0; in
the following _𝑇_ [∗] − 1 rounds of the second frame, the budget replenishment for each round is _𝐸_ [ˆ] _𝑡_ = 0
and the context parameter _𝑐_ _𝑡_ is sufficiently large. In this example, OACP+ will not consume any
resource during the first _𝑇_ [∗] + 1 rounds, and instead consume all of the assigned budget _𝐵_ [(][2][)] during
the remaining _𝑇_ [∗] − 1 rounds. As a result, no budget replenishment can be accumulated in this frame


2 The last frame (i.e., _𝐾_ -th frame) starts from round ( 2 _𝐾_ −1 − 1 ) _𝑇_ ∗ + 1 and ends at the last round _𝑇_ . For the convenience of
presentation, we assume _𝑇_ = (2 _[𝐾]_ − 1) _𝑇_ [∗] to be consistent with the previous frame’s ending round _𝑇_ _𝑖_ = (2 _[𝑖]_ − 1) _𝑇_ [∗] .


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


4:12 Jianyi Yang, et al.



due to the maximum budget cap. If we still assign the frame budget as _𝐵_ [(][2][)] = _𝐵_ _𝑇_ [∗] +1 −( _𝑇_ − 3 _𝑇_ [∗] ) _𝜌_
as if there were no budget cap, the remaining budget at the beginning of the third frame will be
_𝐵_ _𝑇_ 2 +1 = ( _𝑇_ − 3 _𝑇_ [∗] ) _𝜌_ and the assigned total budget for the third frame will be 4 _𝑇_ [∗] _𝜌_, resulting in zero
additive budget for the third frame (Ω 3 = 0) other than the fixed budget assignment 4 _𝑇_ [∗] _𝜌_ .
To ensure a positive additive budget for each future frame, we need to allocate the budget
replenishment Ω _𝑖_ for frame _𝑖_ more conservatively: the additive budget Ω _𝑖_ _,𝑖_ ∈[ 2 _, 𝐾_ − 1 ] is set as
the minimum of the actual budget accumulation _𝐵_ _𝑇_ _𝑖_ −1 +1 −( _𝑇_ −( 2 _[𝑖]_ [−][1] − 1 ) _𝑇_ [∗] ) _𝜌_ and a threshold Γ _𝑖_,
i.e., Ω _𝑖_ = min{ _𝐵_ _𝑇_ _𝑖_ −1 +1 −( _𝑇_ −(2 _[𝑖]_ [−][1] − 1) _𝑇_ [∗] ) _𝜌,_ Γ _𝑖_ }.
It remains to design a proper threshold Γ _𝑖_ for frame-level budget assignment. Naturally, if the
budget cap _𝐵_ max becomes larger, the threshold Γ _𝑖_ should be set higher; also, Γ _𝑖_ should increase
with the length of the frame. We set the threshold as Γ _𝑖_ = 2 _[𝑖]_ [−][2] _𝑇_ [∗] _𝜌_ max ⊙ _𝛽_ where the operator
“ ⊙ ” is the element-wise product, _𝜌_ max = _[𝐵]_ _𝑇_ [max] and _𝛽_ ∈ _𝑅_ + _[𝑀]_ [is a hyper-parameter indicating the]

level of conservativeness to balance between the aggressive budget assignment for the next frame
and conservative budget reservation for subsequent future frames. Therefore, the assigned total
frame-level budget for frame _𝑖_ is the sum of the fixed budget assignment 2 _[𝑖]_ [−][1] _𝑇_ [∗] _𝜌_ (where _𝜌_ = _[𝐵]_ _𝑇_ [1] [)]

and an additive budget Ω _𝑖_, i.e.


_𝐵_ [(] _[𝑖]_ [)] = 2 _[𝑖]_ [−][1] _𝑇_ [∗] _𝜌_ + Ω _𝑖_ _,_ (5)


where Ω 1 = 0, Ω _𝑖_ = min � _𝐵_ _𝑇_ _𝑖_ −1 +1 −( _𝑇_ −(2 _[𝑖]_ [−][1] − 1) _𝑇_ [∗] ) _𝜌,_ Γ _𝑖_ � with Γ _𝑖_ = 2 _𝑖_ −2 _𝑇_ ∗ _𝜌_ max ⊙ _𝛽_ for _𝑖_ ∈

[ 2 _, 𝐾_ − 1 ], and Ω _𝐾_ = _𝐵_ _𝑇_ _𝐾_ −1 +1 − 2 _[𝐾]_ [−][1] _𝑇_ [∗] _𝜌_ . When _𝜌_ max = _[𝐵]_ _𝑇_ [max] is sufficiently large such that the

threshold Γ _𝑖_ is not activated, the assigned budget becomes _𝐵_ [(] _[𝑖]_ [)] = _𝐵_ _𝑇_ _𝑖_ −1 +1 −( _𝑇_ −( 2 _[𝑖]_ − 1 ) _𝑇_ [∗] ) _𝜌_, which
reduces to the budget assignment without a maximum budget cap and shows the flexibility of our
design of frame-level budget assignment.


_3.3.2_ _Performance Analysis._ In this section, we give the asymptotic competitive ratio of OACP+ to
highlight the benefits of budget replenishment. To avoid the adversarial case which can reduce to
the no budget replenishment setting, we first define the minimum replenishment _𝐸_ min ≥ 0 for a
unit frame with length _𝑇_ [∗] and then provide the asymptotic competitive ratio relying on _𝐸_ min . The
assumption of minimum budget replenishment in each unit frame is reasonably mild in practice,
especially for large _𝑇_ [∗] . For example, it is reasonable to assume that a minimum amount of solar
renewables are replenished each day [ 7, 11, 51 ]. Note that _𝐸_ min is decided by the environment and
OACP+ does not need the knowledge of _𝐸_ min .


**Definition 3** (Minimum budget replenishment) **.** Given a unit frame of _𝑇_ [∗] ≥ 1 rounds, the minimum
potential budget replenishment for type- _𝑚_ resource within each unit frame is _𝐸_ min _,𝑚_ ≥ 0, i.e.,

_𝐸_ min _,𝑚_ = inf _𝑗_ �� _𝑡𝑗_ =· _𝑇_ ( ∗ _𝑗_ −1) _𝑇_ [∗] +1 _[𝐸]_ [ˆ] _[𝑡,𝑚]_ �, where _𝐸_ [ˆ] _𝑡,𝑚_ is the budget that would be replenished at round _𝑡_ if

_𝐵_ max _,𝑚_ →∞, _𝑗_ = 0 _,_ - · · _,_ ⌈ _𝑇_ / _𝑇_ [∗] ⌉− 1 is the index of a unit frame and _𝐸_ min = � _𝐸_ min _,_ 1 _,_ - · · _, 𝐸_ min _,𝑀_ �.



**Theorem 3.2.** _If the learning rate for frame_ _𝑖_ _is chosen as_ _𝜂_ _𝑖_ = _𝜌_ ¯+ _𝛽_ 2 ~~¯~~ _[𝜌]_ [¯] [max] 1 [+∥] _[𝑥]_ [¯] [∥] [∞]



√︁2 _𝜎𝑉_ _ℎ_ ( _𝜇, 𝜇_ _𝑇_ _𝑖_ −1 +1 )/(2 _[𝑖]_ [−][1] _𝑇_ [∗] )



_with_ ¯ _𝜌_ max = max _𝑚_ _𝜌_ max _,𝑚_ _where_ _𝜌_ max _,𝑚_ = _[𝐵]_ [max] _𝑇_ _[,][𝑚]_ _and_ _𝛽_ [¯] = max _𝑚_ _𝛽_ _𝑚_ _,_ OACP+ _achieves an asymptotic_

_competitive ratio against 𝑂𝑃𝑇_ _as_


_𝜌_ _𝑚_ + Δ _𝜌_ _𝑚_
_𝐶𝑅_ [OACP+] = min ¯ _,_ (6)
_𝑚_ ∈[ _𝑀_ ] _𝑥_ _𝑚_


_where_ ¯ _𝑥_ _𝑚_ _is the maximum per-round allocation of type-_ _𝑚_ _resource and_ Δ _𝜌_ _𝑚_ ≥ 0 _is the improvement_
_due to budget replenishment. Specifically, if_ _𝐵_ max _,𝑚_ ≥( _𝑇_ + _𝑇_ [∗] ) _𝜌_ _𝑚_ _holds for a resource_ _𝑚_ _, we have_



Δ _𝜌_ _𝑚_ = min � _𝐸_ min 2 _𝑇_ ~~[∗]~~ _,𝑚_



min _,𝑚_

[2] _[𝐵]_ [max] _[,][𝑚]_
2 _𝑇_ ~~[∗]~~ _[,]_ 3 _𝑇_ + _𝑇_ ~~[∗]~~



3 _[𝑚]_ � _with the optimal choice of_ _𝛽_ _𝑚_ = 3( _𝑇_ 4+ _𝑇𝑇_ ~~[∗]~~ ) [−] 3 _𝜌_ 2 max _𝜌_ _𝑚,𝑚_ _[; and if]_ _[ 𝐵]_ [max] _[,𝑚]_ _[<]_




[max] _[,][𝑚]_

3( _𝑇_ + _𝑇_ ~~[∗]~~ ) [−] _[𝜌]_ 3 _[𝑚]_



Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


Online Allocation with Replenishable Budgets: Worst Case and Beyond 4:13



( _𝑇_ + _𝑇_ [∗] ) _𝜌_ _𝑚_ _holds for a resource_ _𝑚_ _, we have_ Δ _𝜌_ _𝑚_ = min � _𝐸_ min 2 _𝑇_ ~~[∗]~~ _,𝑚_




[max] _[,][𝑚]_ − [(] _[𝑇]_ [−] _[𝑇]_ [∗] [)] _[𝜌]_ _[𝑚]_

6 _𝑇_ ~~[∗]~~ 6 _𝑇_ ~~[∗]~~



min _,𝑚_

2 _𝑇_ ~~[∗]~~ _[,]_ _[ 𝐵]_ [max] 6 _𝑇_ ~~[∗]~~ _[,][𝑚]_



6 _[𝑇]_ _𝑇_ [∗] ~~[∗]~~ [)] _[𝜌]_ _[𝑚]_ � _with the optimal_



_choice of_ _𝛽_ _𝑚_ = 3 _𝑇𝑇_ ~~[∗]~~ [−] _[𝑇]_ 3 [−] _𝑇_ _[𝑇]_ ~~[∗]~~ [∗] _𝜌_ max _𝜌_ _𝑚,𝑚_ _[. Moreover, without the minimum budget replenishment (i.e.,]_ _[ 𝐸]_ [min] _[,𝑚]_ [=]

0 _), we have_ Δ _𝜌_ _𝑚_ = 0 _and the asymptotic competitive ratio_ _𝐶𝑅_ [OACP+] _reduces to the one in Theorem 3.1._



The proof of Theorem 3.2 is deferred to Section B. The key challenge is to lower bound the
assigned frame-level budget _𝐵_ [(] _[𝑖]_ [)] in Eqn. (5) for frame _𝑖_ and get an effective per-round budget

ˆ
_𝜌_ = _𝜌_ + Δ _𝜌_ . To do so, we construct an effective additive budget Ω [ˆ] _𝑖_ ( _𝛽_ ) for frame _𝑖_ given any _𝛽_ _>_ 0
in (21) and prove that Ω [ˆ] _𝑖_ ( _𝛽_ ) is the infimum of the additive budget Ω _𝑖_ ( _𝛽_ ) by OACP+ for any _𝛽_ _>_ 0.
Then, by selecting the worst-case per-round effective reference budget _𝜌_ + Ω [ˆ] _𝑖_ /( 2 _[𝑖]_ [−][1] _𝑇_ [∗] ) for each
frame _𝑖_ and optimizing it by choosing _𝛽_, we obtain the per-round budget ˆ _𝜌_ = _𝜌_ + Δ _𝜌_ . At last, by

_𝐶_ summing up the utility bounds of all the frames, the difference between the optimal utility and OACP+ˆ 2 are two finite constants in Appendix is bounded as _𝑂𝑃𝑇_ ( _𝑦_ ) − _𝛼𝐹_ ˆ _𝑇_ [OACP+] ( _𝑦_ B ) ≤ . This is then translated to the asymptotic competitive _𝐶_ [ˆ] 1 + _𝐶_ [ˆ] 2 ~~√~~ _𝑇_, where ˆ _𝛼_ = max _𝑚_ ∈[ _𝑀_ ] _𝜌_ _𝑚_ _𝑥_ +¯ _𝑚_ Δ _𝜌_ _𝑚_ [, and] [ ˆ] _[𝐶]_ [1] [ and]
ratio in Theorem 3.2.

Different from the competitive ratio of OACP which relies on the fixed per-round budget _𝜌_, the
competitive ratio of OACP+ utilizes the effective per-round budget _𝜌_ + Δ _𝜌_, which includes the fixed
part _𝜌_ and the additional part Δ _𝜌_ due to replenishment (subject to the maximum budget cap _𝐵_ max ).
Importantly, Δ _𝜌_ is positive if the minimum replenishment over a unit frame _𝐸_ min _>_ 0, resulting
in a higher asymptotic competitive ratio than OACP . When _𝐸_ min = 0, there is no guarantee of
minimum budget replenishment for each unit frame. Hence, the asymptotic competitive ratio of
OACP+ reduces to the one achieved by OACP in the worst case since we cannot rule out the case in
which there is no budget replenishment at all. Thus, the improvement of the competitive ratio by
OACP+ does not conflict with the optimality of the competitive ratio achieved by OACP for general
cases (which includes the case of no budget replenishment).
The insights of the asymptotic competitive ratio of OACP+ are further explained as follows. The
improvement of the competitive ratio compared with OACP depends on Δ _𝜌_ _𝑚_, which is lower bounded
by the minimum of two terms. The first term _[𝐸]_ [min] 2 _𝑇_ ~~[∗]~~ _[,][𝑚]_ indicates the effect of the minimum amount of

budget replenishment within a unit frame. Naturally, a larger minimum budget replenishment can
make the problem less resource-constrained and lead to a higher competitive ratio. The second term
in the minimum operation shows the effect of the maximum budget cap _𝐵_ max _,𝑚_ on constraining the
actual budget replenishment following (1c) . The second term has a different expression for resource
_𝑚_ with _𝐵_ max _,𝑚_ _<_ ( _𝑇_ + _𝑇_ [∗] ) _𝜌_ _𝑚_ because a small _𝐵_ max _,𝑚_ can result in less space for replenishment. No
matter whether _𝐵_ max _,𝑚_ ≥( _𝑇_ + _𝑇_ [∗] ) _𝜌_ _𝑚_ holds, a higher budget cap _𝐵_ max allows more budgets to be
replenished, thus leading to a higher competitive ratio. If the budget cap _𝐵_ max is large enough, it
does not constrain the budget replenishment any more and the competitive ratio improvement only
depends on the minimum budget replenishment _𝐸_ min . In addition, the best choices of threshold
hyper-parameter _𝛽_ _𝑚_ increases with _𝜌_ max _,𝑚_ = _𝐵_ max _,𝑚_ / _𝑇_ . This is consistent with the intuition that
with a larger budget cap _𝐵_ max _,𝑚_, the threshold of the additive budget in Eqn. (5) can be set larger to
assign the frame-level budget more aggressively. These observations all confirm the intuition that a
larger budget cap can utilize the budget replenishment more effectively, increasing the asymptotic
competitive ratio.


**4** **LA-OACP: LEARNING-AUGMENTED ONLINE ALLOCATION**


While OACP and OACP+ have provable worst-case performance guarantees (in terms of asymptotic
competitive ratio), they may not perform well on average due to their conservativeness in resource
pricing _𝜇_ _𝑡_ in order to address the worst-case uncertainties in budget replenishments. In this section,
we go beyond the worst-case and propose a novel learning-augmented approach, LA-OACP, that


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


4:14 Jianyi Yang, et al.


integrates an ML-based online optimizer with OACP (or OACP+ ) to improve the average performance
(Theorem 4.2) while still being able to guarantee the worst-case performance (Theorem 4.1).


**4.1** **Average Utility Maximization with Worst-Case Utility Constraint**


We first present our optimization objective of designing a learning-augmented online algorithm _𝜋_
as follows — maximizing the average utility subject to a worst-case utility constraint. Since the
competitive algorithms (i.e., OACP or OACP+ ) have been proved to ensure the asymptotic competitive
ratios, we guarantee the worst-case utility of the learning-augmented online algorithm _𝜋_ by
comparing it with the utility of a competitive algorithm. Thus, the objective of our learningaugmented online algorithm is


max _𝜋_ E _𝑦_ � _𝐹_ _𝑇_ _[𝜋]_ [(] _[𝑦]_ [)] � (7a)

_𝑠.𝑡.,_ _𝐹_ _𝑇_ _[𝜋]_ [(] _[𝑦]_ [) ≥] _[𝜆𝐹]_ _𝑇_ _[𝜋]_ [†] [(] _[𝑦]_ [) −] _[𝑅,]_ ∀ _𝑦_ ∈Y _,_ (7b)


where _𝐹_ _𝑇_ _[𝜋]_ [(] _[𝑦]_ [)][ =][ �] _[𝑇]_ _𝑡_ =1 _[𝑓]_ [(] _[𝑥]_ _[𝑡]_ _[,𝑐]_ _[𝑡]_ [)] [ is the total utility of an online algorithm] _[ 𝜋]_ [,] _[ 𝜆]_ [∈[] [0] _[,]_ [ 1] []] [ represents]
multiplicative competitiveness of the online algorithm _𝜋_ with respect to the algorithm _𝜋_ [†] (i.e.,
OACP or OACP+ in our case) and _𝑅_ ≥ 0 indicates the additive slackness in the utility constraint.
Note that considering a sequence-wise distribution of _𝑦_ ∼ P _𝑦_ differs from the standard stochastic
setting where each online input _𝑦_ _𝑡_ for _𝑡_ ∈[ _𝑡_ ] is assumed to follow an independent and identically
_𝐸_ distributed (i.i.d.) distribution (e.g., i.i.d. utility function ˆ _𝑡_ in [7]), because _𝑦_ _𝑡_ for _𝑡_ ∈[ _𝑡_ ] within an sequence can still be arbitrary in our problem ( _𝑓_ _𝑡_ in [ 11 ], or i.i.d. potential replenishment 7).
The parameters _𝜆_ ∈[ 0 _,_ 1 ] and _𝑅_ ≥ 0 can be viewed as worst-case robustness requirement
with respect to OACP or OACP+ (denoted as _𝜋_ [†] for the convenience of presentation). Concretely,
when _𝜆_ ∈[ 0 _,_ 1 ] increases and/or _𝑅_ ≥ 0 decreases, the online algorithm _𝜋_ is closer to _𝜋_ [†] in
terms of the worst-case utility, and vice versa. Moreover, as _𝜋_ [†] itself has performance guarantees and is asymptotically competitive against the optimal oracle _𝑂𝑃𝑇_ (Theorem 3.1 and Theorem 3.2), the constraint in (7b) also immediately translates into provable asymptotic competitiveness of the online algorithm _𝜋_ with respect to _𝑂𝑃𝑇_ . That is, given the asymptotic competitive
ratio _𝐶𝑅_ _[𝜋]_ [†] achieved by _𝜋_ [†], the constraint (7b) leads to lim _𝑇_ →∞ sup _𝑦_ _𝑇_ 1 � _𝑂𝑃𝑇_ ( _𝑦_ ) − _𝜆𝐶𝑅_ 1 _[𝜋]_ [†] _[𝐹]_ _𝑇_ _[𝜋]_ [(] _[𝑦]_ [)] � ≤

lim _𝑇_ →∞ sup _𝑦_ _𝑇_ 1 � _𝑂𝑃𝑇_ ( _𝑦_ ) − _𝐶𝑅_ 1 _[𝜋]_ [†] _[𝐹]_ _𝑇_ _[𝜋]_ [†] [(] _[𝑦]_ [) +] _𝜆𝐶𝑅𝑅_ _[𝜋]_ [†] � ≤ 0, guaranteeing an asymptotic competitive ra
tio of _𝜆_ - _𝐶𝑅_ _[𝜋]_ [†] for _𝜋_ . In fact, considering a baseline algorithm for worst-case robustness is also a
common practice in existing learning-augmented algorithms [ 19, 39, 52 ]. Thus, in the following, it
suffices to consider (7) to achieve the best of both worlds: maximizing the average utility while
bounding the worst-case utility (directly with respect to OACP or OACP+ and also indirectly with
respect to _𝑂𝑃𝑇_ ).
Unlike OACP or OACP+ that is particularly designed to address the worst-case robustness, an ML
model can readily exploit statistical information of _𝑦_ ∈Y based on history instances. Thus, one
may want to use a pure ML-based online optimizer to maximize the average utility for solving
(7) . Nonetheless, ML-based optimizers typically do not have worst-case performance guarantees
as hand-crafted algorithms ( OACP or OACP+ in our case) due to, e.g., training-testing distributional
shifts. In fact, even by assuming perfect ML-based optimizers, maximizing the average utility alone
does not necessarily guarantee the worst-case robustness in (7b) . The reason is that maximizing the
average utility needs to prioritize many typical problem instances, while the worst-case robustness
needs to address those rare but possible corner cases. In general, the trade-off between average
utility and worst-case robustness is unavoidable and well-known for online optimization problems,
thus spurring the emerging field of learning-augmented online algorithms that leverage both


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


Online Allocation with Replenishable Budgets: Worst Case and Beyond 4:15


ML predictions and hand-crafted algorithms (see, e.g., [ 5, 19, 52, 57 ] for studies in other online
problems).


**4.2** **Algorithm Design**


We now present the design of LA-OACP, a novel learning-augmented algorithm for online allocation
with replenishable budgets under an additional mild assumption of Lipschitz utility functions.


**Assumption 3** (Lipschitz utility) **.** For any _𝑡_ ∈[ _𝑇_ ], the utility function _𝑓_ _𝑡_ ( _𝑥_ ) is _𝐿_ -Lipschitz continuous with respect to _𝑥_, i.e. ∀ _𝑥,𝑥_ [′] ∈X, we have | _𝑓_ _𝑡_ ( _𝑥_ ) − _𝑓_ _𝑡_ ( _𝑥_ [′] )| ≤ _𝐿_ ∥ _𝑥_ − _𝑥_ [′] ∥, where _𝐿_ _>_ 0 and ∥· ∥ is
a norm operator.


The Lipschitz assumption implies a bounded utility change given a bounded action change,
which is reasonable for real applications and commonly assumed in online problems. Remember
that to guarantee a competitive ratio, OACP in Algorithm 1 and OACP+ in Algorithm 2 conservatively
set their resource prices _𝜇_ _𝑡_ in two different conservative manners. Thus, the key goal of LA-OACP
is to overcome the conservativeness of competitive algorithms like OACP and OACP+ by exploiting
the distribution of _𝑦_ ∈Y to improve the average utility while bounding the worst-case utility loss
with respect to OACP / OACP+ . [3] Towards this end, LA-OACP utilizes an ML policy/predictor (denoted
as ˜ _𝜋_ ) as well as a competitive algorithm (denoted as _𝜋_ [†] ) that output their decisions as advice, and
then judiciously chooses the actual online decisions.
Naturally, always following the decisions of competitive algorithm satisfies the worst-case utility
constraint in (7b), but fails to utilize ML for average utility improvement. On the other hand, blindly
following the ML policy can potentially improve the average performance but the worst-case utility
constraint is not guaranteed.
Thus, a key challenge of learning-augmented online algorithms is how to utilize the decisions
of the ML policy and a worst-case robust algorithm (i.e., OACP and OACP+ in our case) as online
advice [ 19, 52 ]. To address this challenge, given ˜ _𝑥_ _𝑡_ and _𝑥_ _𝑡_ [†] [that represent the allocation decisions by]
the ML policy and the competitive algorithm, respectively, LA-OACP chooses the actual decision _𝑥_ _𝑡_
using a novel reservation utility which we introduce as follows. In the following, to be consistent
with the literature [19], we also refer to the ML policy’s decision ˜ _𝑥_ _𝑡_ as ML predictions.
**Constrained decision set.** To ensure that an online algorithm _𝜋_ satisfies the worst-case utility
constraint (7b) for any sequence _𝑦_ ∈Y, it might seem sufficient to guarantee [�] _𝜏_ _[𝑡]_ =1 _[𝑓]_ _[𝑡]_ [(] _[𝑥]_ _[𝑡]_ [) ≥]
_𝜆_ [�] _𝜏_ _[𝑡]_ =1 _[𝑓]_ _[𝑡]_ [(] _[𝑥]_ _𝑡_ [†] [) −] _[𝑅]_ [for each round] _[ 𝑡]_ [∈[] _[𝑇]_ []] [. Nonetheless, even though the constraint] [ �] _𝜏_ _[𝑡]_ =1 _[𝑓]_ _[𝑡]_ [(] _[𝑥]_ _[𝑡]_ [) ≥]
_𝜆_ [�] _𝜏_ _[𝑡]_ =1 _[𝑓]_ _[𝑡]_ [(] _[𝑥]_ _𝑡_ [†] [) −] _[𝑅]_ [is satisfied for round] _[ 𝑡]_ [, it may not be guaranteed at round] _[ 𝑡]_ [+] [ 1, thus potentially]
violating the worst-case utility constraint at the end of the sequence. Let us now consider an
illustrative example to explain this point. Suppose that the algorithm _𝜋_ satisfies [�] _𝜏_ _[𝑡]_ =1 _[𝑓]_ _[𝑡]_ [(] _[𝑥]_ _[𝑡]_ [) ≥]
_𝜆_ [�] _𝜏_ _[𝑡]_ =1 _[𝑓]_ _[𝑡]_ [(] _[𝑥]_ _𝑡_ [†] [) −] _[𝑅]_ [but allocates more resources than] _[ 𝜋]_ [†] [ up to round] _[ 𝑡]_ [. Then, in future rounds, it]
is possible that there is very little budget replenishment and the algorithm _𝜋_ [†] can still allocate
resources to gain a higher utility, whereas the algorithm _𝜋_ does not have enough resources to match
the utility of _𝜋_ [†] . In other words, if _𝜋_ uses more resources than _𝜋_ [†] up to round _𝑡_, the satisfaction of
utility constraint by _𝜋_ in terms of [�] _𝜏_ _[𝑡]_ =1 _[𝑓]_ _[𝑡]_ [(] _[𝑥]_ _[𝑡]_ [) ≥] _[𝜆]_ [�] _𝜏_ _[𝑡]_ =1 _[𝑓]_ _[𝑡]_ [(] _[𝑥]_ _𝑡_ [†] [) −] _[𝑅]_ [is just] _[ temporary]_ [ and can still be]
violated in the future.
To address such uncertainties in the future, we introduce a novel reservation utility Δ( _𝑥_ _𝑡_ ) =

+
_𝜆𝐿_ [�] _𝑚_ _[𝑀]_ =1 ( _𝐵_ _𝑡_ [†] [+] _[ 𝐸]_ _𝑡_ [†] [−] _[𝑥]_ _𝑡_ [†] [)] _[𝑚]_ [−(] _[𝐵]_ _[𝑡]_ [+] _[ 𝐸]_ _[𝑡]_ [−] _[𝑥]_ _[𝑡]_ [)] _[𝑚]_ into the utility constraint for each round _𝑡_, where
� �
( _𝐵_ _𝑡_ + _𝐸_ _𝑡_ − _𝑥_ _𝑡_ ) _𝑚_ means the remaining budget for the type- _𝑚_ resource at the end of round _𝑡_ . The


3 For notational simplicity, we use LA-OACP to represent our learning-augmented algorithm, noting that the competitive
algorithm used by LA-OACP can also be OACP+.


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


4:16 Jianyi Yang, et al.


**Algorithm 3** Learning-Augmented Online Allocation with Replenishable Budgets (LA-OACP)


**Require:** ML policy ˜ _𝜋_ and the competitive algorithm _𝜋_ [†] (OACP or OACP+)

1: **for** _𝑡_ = 1 to _𝑇_ **do**
2: Receive reward function _𝑓_ _𝑡_, and potential budget replenishment _𝐸_ [ˆ] _𝑡_ .

3: Get replenished budgets _𝐸_ _𝑡_ = min{ _𝐸_ [ˆ] _𝑡_ _, 𝐵_ max − _𝐵_ _𝑡_ } for LA-OACP, and _𝐸_ _𝑡_ [†] [=][ min][{][ ˆ] _[𝐸]_ _[𝑡]_ _[, 𝐵]_ [max] [ −] _[𝐵]_ _𝑡_ [†] [}]
for _𝜋_ [†]


4: Get ML prediction ˜ _𝑥_ _𝑡_
5: Get the action _𝑥_ _𝑡_ [†] [of] _[ 𝜋]_ [†] [ based on its own history (by Algorithm][ 1][ or Algorithm][ 2][)]
6: Choose _𝑥_ _𝑡_ by solving

_𝑥_ _𝑡_ = arg min _𝑥_ ∈X [∥] _[𝑥]_ [−] _[𝑥]_ [˜] _[𝑡]_ [∥] (9a)



_𝑡_
∑︁ _𝑓_ _𝑡_ ( _𝑥_ _𝑖_ [†] [) +][ Δ][(] _[𝑥]_ _[𝑡]_ [) −] _[𝑅,]_ [ and] _[ 𝑥]_ _[𝑡]_ [≤] _[𝐵]_ _[𝑡]_ [+] _[ 𝐸]_ _[𝑡]_ _[,]_ (9b)

_𝑖_ =1



_𝑠.𝑡.,_



_𝑡_
∑︁ _𝑓_ _𝑡_ ( _𝑥_ _𝑖_ ) ≥ _𝜆_

_𝑖_ =1



+
where Δ( _𝑥_ _𝑡_ ) = _𝜆𝐿_ [�] _𝑚_ _[𝑀]_ =1 ( _𝐵_ _𝑡_ [†] [+] _[ 𝐸]_ _𝑡_ [†] [−] _[𝑥]_ _𝑡_ [†] [)] _[𝑚]_ [−(] _[𝐵]_ _[𝑡]_ [+] _[ 𝐸]_ _[𝑡]_ [−] _[𝑥]_ _[𝑡]_ [)] _[𝑚]_
� �

7: Update budgets _𝐵_ _𝑡_ +1 = _𝐵_ _𝑡_ − _𝑥_ _𝑡_ + _𝐸_ _𝑡_ for LA-OACP, and _𝐵_ _𝑡_ [†] +1 [=] _[ 𝐵]_ _𝑡_ [†] [−] _[𝑥]_ _𝑡_ [†] [+] _[ 𝐸]_ _𝑡_ [†] [for] _[ 𝜋]_ [†]

8: **end for**


interpretation of Δ( _𝑥_ _𝑡_ ) is to bound the maximum potential utility advantage (scaled by _𝜆_ ∈[ 0 _,_ 1 ] )
obtained by _𝜋_ [†] in future rounds, if _𝜋_ [†] has more remaining budgets compared to _𝜋_ at the end of
round _𝑡_ ; on the other hand, if the algorithm _𝜋_ has even more resources available than _𝜋_ [†], there is no
need to add the reservation since _𝜋_ can always roll back to the decision of _𝜋_ [†] in the future without
worrying about budget shortages. Here, we simply use Δ( _𝑥_ _𝑡_ ) for the convenience of presentation
while suppressing its dependency on other terms such as _𝑥_ _𝑡_ [†] [. Thus, by adding] [ Δ][(] _[𝑥]_ _[𝑡]_ [)] [, we now have]
a new constraint on the decision _𝑥_ _𝑡_ as follows:



_𝑡_
∑︁ _𝑓_ _𝑡_ ( _𝑥_ _𝑖_ ) ≥ _𝜆_

_𝑖_ =1



_𝑡_
∑︁ _𝑓_ _𝑡_ ( _𝑥_ _𝑖_ [†] [) +][ Δ][(] _[𝑥]_ _[𝑡]_ [) −] _[𝑅,]_ (8)

_𝑖_ =1



which, if satisfied at round _𝑡_, guarantees the existence of at least one feasible decision that can still
satisfy the constraint. In other words, if the decisions _𝑥_ _𝑡_ are chosen out of the constrained set (8)
for round _𝑡_ ∈[ _𝑇_ ], worst-case utility constraint (7b) can be satisfied at the end of any sequence
_𝑦_ ∈Y . To our knowledge, the design of Δ( _𝑥_ _𝑡_ ) for constructing a constrained decision set (8) is
novel for online allocation with replenishable budgets and also differs from many prior learningaugmented algorithms (e.g., [ 5 ] uses a pre-determined threshold for dynamically switching between
ML prediction ˜ _𝑥_ _𝑡_ and the worst-case robust action _𝑥_ _𝑡_ [†] [).]
**Algorithm.** Next, we describe the online optimization process of LA-OACP in Algorithm 3. In
LA-OACP, the competitive algorithm (i.e., _𝜋_ [†] ) runs independently for the purpose of bounding
the worst-case utility constraint (7b), and the ML predictor ˜ _𝜋_ takes the actual online information
_𝑦_ 1: _𝑡_ (including the actual remaining budget _𝐵_ _𝑡_ and replenishment _𝐸_ _𝑡_ ) as its input and generates
its prediction ˜ _𝑥_ _𝑡_ as advice to LA-OACP . Then, ˜ _𝑥_ _𝑡_ is projected into a constrained decision set (8)
to find the actual decision _𝑥_ _𝑡_ that guarantees the worst-case utility constraint. The purpose of
the projection in LA-OACP is to ensure that _𝑥_ _𝑡_ is both close to the ML prediction ˜ _𝑥_ _𝑡_ to exploit its
potential for improving the average utility, while still staying inside the constrained decision set (8)
for worst-case utility constraint (7b).
**ML training.** Up to this point, we have assumed that the ML predictor/policy ˜ _𝜋_ has been
provided to LA-OACP for online optimization. Next, we discuss how to train ˜ _𝜋_ used in Algorithm 3.


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


Online Allocation with Replenishable Budgets: Worst Case and Beyond 4:17


In the context of online optimization, the ML-based predictor/policy is typically trained offline and
then applied online for inference [ 2, 23, 35, 37 ]. Here, we adopt this standard practice for LA-OACP .
Specifically, we collect a training dataset S of episodic information _𝑦_ ∈Y based on history data
and/or data augmentation techniques, and build an ML model (e.g., a recurrent neural network for
online sequential decision making, with each base network parameterized by the same weights

[2, 35]).
We train the ML model ˜ _𝜋_ by optimizing the expected utility obtained by Algorithm 3. Denote
LA-OACP ( _𝜋_ ˜ ) as the algorithm LA-OACP with the ML model ˜ _𝜋_ . The training objective is expressed as



1
max _𝜋_ ˜ |S|



∑︁ _𝐹_ _𝑇_ [LA-OACP][(][ ˜] _[𝜋]_ [)] ( _𝑦_ ) _,_ (10)

_𝑦_ ∈S



where _𝐹_ _𝑇_ [LA-OACP][(][ ˜] _[𝜋]_ [)] ( _𝑦_ ) is the total utility of LA-OACP( ˜ _𝜋_ ) for the sequence _𝑦_ .
To train the ML model, we apply the state-of-the-art backpropagation, while noting that differentiation of the projection operator (which itself is a constrained optimization problem) with
respect to the ML prediction ˜ _𝑥_ _𝑡_ is needed and can be performed based on implicit differentiation
techniques [3, 4, 34].


**4.3** **Performance Analysis**


We now present the performance analysis of LA-OACP in terms of its worst-case utility as well as its
average performance. As formally stated below, our results highlight that LA-OACP guarantees the
worst-case utility constraint for any sequence _𝑦_ ∈Y and meanwhile is able to exploit the benefits
of ML predictions to improve the average utility.


_4.3.1_ _Worst-Case Utility._ We first present the worst-case utility of LA-OACP.


**Theorem 4.1.** _For any_ _𝜆_ ∈[ 0 _,_ 1 ] _and_ _𝑅_ ≥ 0 _, given any ML predictor_ ˜ _𝜋_ _and by the design_ Δ( _𝑥_ _𝑡_ ) =

+
_𝜆𝐿_ [�] _𝑚_ _[𝑀]_ =1 ( _𝐵_ _𝑡_ [†] [+] _[ 𝐸]_ _𝑡_ [†] [−] _[𝑥]_ _𝑡_ [†] [)] _[𝑚]_ [−(] _[𝐵]_ _[𝑡]_ [+] _[ 𝐸]_ _[𝑡]_ [−] _[𝑥]_ _[𝑡]_ [)] _[𝑚]_ _,_ LA-OACP _in Algorithm 3 always guarantees the worst-_
� �
_case utility constraint_ (7b) _for any sequence 𝑦_ ∈Y _._


The proof of Theorem 4.1 is available in Appendix C and shows that, based on the design of
Δ( _𝑥_ _𝑡_ ), if (8) is satisfied for round _𝑡_, then there must always exist a feasible solution satisfying (8)
for round _𝑡_ + 1.

Theorem 4.1 guarantees that the worst-case utility constraint (7b) is always satisfied for any
sequence _𝑦_ ∈Y regardless of how bad the ML predictions are. Thus, even when the training-testing
distributions differ and/or the ML predictions are adversarially modified, LA-OACP can still offer
worst-case utility guarantees with respect to the competitive algorithm OACP or OACP+.


_4.3.2_ _Average Utility._ Besides the robustness guarantee, the performance of a learning-augmented
algorithm is often analyzed by considering the _worst_ -case competitive ratio (a.k.a., consistency)
under the assumption that ML predictions are perfect and offline optimal for any sequence _𝑦_ ∈Y

[ 5, 57 ]. The consistency metric measures how closely a learning-augmented algorithm can follow
the perfect ML predictions in the worst case. However, an ML model in practice is typically not
perfect and instead is trained to maximize the average performance in practice. Thus, to measure
the capability of LA-OACP for following ML predictions, we directly bound the average utility
of LA-OACP and compare it with the average utility of the optimal unconstrained ML model
_𝜋_ ˜ [∗] = arg max _𝜋_ E _𝑦_ � _𝐹_ _𝑇_ _[𝜋]_ [(] _[𝑦]_ [)] � that provides the best average performance. As such, given an optimally
trained ML model, we measure the _average_ -case consistency of LA-OACP with respect to the optimal
unconstrained ML model ˜ _𝜋_ [∗] in terms of the average utility difference between LA-OACP and ˜ _𝜋_ [∗] .
Our consideration of an optimal ML model essentially parallels the assumption of “perfect ML


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


4:18 Jianyi Yang, et al.


prediction” for worst-case consistency analysis of learning-augmented algorithms [ 52, 57 ], while
noting that our optimality is in the average sense subject to our designed constrained decision set
(8).
More concretely, we consider an optimal ML predictor that optimizes the average utility of
LA-OACP, i.e.
_𝜋_ ˜ [◦] = arg max _𝜋_ ˜ E _𝑦_ � _𝐹_ _𝑇_ [LA-OACP][(][ ˜] _[𝜋]_ [)] ( _𝑦_ )� _,_ (11)

where LA-OACP( ˜ _𝜋_ ) outputs the actions _𝑥_ _𝑡_ satisfying (8) given the ML prediction ˜ _𝑥_ _𝑡_, and show the
average utility bound of LA-OACP in the next theorem.


**Theorem 4.2.** _For any_ _𝜆_ ∈[ 0 _,_ 1 ] _and_ _𝑅_ ≥ 0 _, the average utility of_ LA-OACP _with the optimal ML_
_model_ ˜ _𝜋_ [◦] _is bounded by_



�



_,_ E _𝑦_ _𝐹_ _𝑇_ _[𝜋]_ [†] [(] _[𝑦]_ [)]
� � [�]



E _𝑦_ � _𝐹_ _𝑇_ [LA-OACP][(][ ˜] _[𝜋]_ [◦] [)] ( _𝑦_ )� ≥ max



�



E _𝑦_ _𝐹_ _𝑇_ _[𝜋]_ [˜] [∗] [(] _[𝑦]_ [)] − _𝐿_ (1 − _𝛾_ _𝜆,𝑅_ )E _𝑦_
� �



_𝑇_
∑︁ ∥ _𝑥_ _𝑡_ [†] [−] _[𝑥]_ [˜] _𝑡_ [∗] [∥]
� _𝑡_ =1



(12)



_where_ _𝛾_ _𝜆,𝑅_ = min �1 _,_ 2 _𝜆𝐿𝜃𝑅_ � _,_ _𝜃_ = max _𝑦_ � _𝑇𝑡_ =1 [∥] _[𝑥]_ [˜] _𝑡_ [∗] [−] _[𝑥]_ _𝑡_ [†] [∥] [1] _[ indicates the maximum cumulative decision]_
_difference between the action_ _𝑥_ _𝑡_ [†] _[of]_ [ OACP] _[ or]_ [ OACP+] _[ and the action]_ [ ˜] _[𝑥]_ _𝑡_ [∗] _[of the optimal unconstrained ML]_
_predictor_ ˜ _𝜋_ [∗] _, and 𝐿_ _is the Lipschitz constant of the utility function (Assumption 3)._


The proof of Theorem 4.2 is available in Appendix D. The key idea is to translate the constraint
(8) into a new distance constraint between _𝑥_ _𝑡_ and _𝑥_ _𝑡_ [†] [. Thus, if] _[ 𝑥]_ _[𝑡]_ [is sufficiently close to] _[ 𝑥]_ _𝑡_ [†] [for each]
round _𝑡_ ∈[ _𝑇_ ], we guarantee the worst-case utility constraint (7b) . Meanwhile, by considering
the optimal unconstrained ML predictor ˜ _𝜋_ [∗] = arg max _𝜋_ E _𝑦_ � _𝐹_ _𝑇_ _[𝜋]_ [(] _[𝑦]_ [)] �, we find the closest distance
between _𝑥_ _𝑡_ and the ML prediction ˜ _𝑥_ _𝑡_ [∗] [subject to the distance constraint between] _[ 𝑥]_ _[𝑡]_ [and] _[ 𝑥]_ _𝑡_ [†] [, and use]
this as a feasible online algorithm. The bound of such a closest distance requires an analysis of
the remaining budget perturbation depending on the non-linear budget dynamics in (1c) due to
the maximum budget cap. Next, by optimality of ˜ _𝜋_ [◦] used by LA-OACP to explicitly maximize the
average utility satisfying our constraint (8), we obtain the bound in Theorem 4.2.
Theorem 4.2 shows that the average utility of LA-OACP( ˜ _𝜋_ [◦] ) with the optimal ML model ˜ _𝜋_ [◦] is
no worse than that of the competitive algorithm _𝜋_ [†] ( OACP or OACP+ ) which is the second term in
the maximum operator. The reason is that the competitive algorithm _𝜋_ [†] is one of the decision
policies with actions in the constrained decision sets (8), whereas LA-OACP( ˜ _𝜋_ [◦] ) is the optimal
policy satisfying the decision constraints (8) . This indicates that, while providing the worst-case
performance guarantee, LA-OACP can still improve the average utility compared with the competitive
algorithm ( OACP or OACP+ ). The improvement relies on the first term in the maximum operator,
which bounds the average utility difference between LA-OACP and the optimal-unconstrained ML
model ˜ _𝜋_ [∗] .

The first term in the maximum operator in Theorem 4.2 provides the key insight into the tradeoff
between the worst-case performance and average performance. Specifically, with a smaller _𝜆_ ∈[ 0 _,_ 1 ]
and/or greater _𝑅_ ≥ 0, the worst-case utility constraint is less stringent and hence provides more
flexibility for LA-OACP to exploit the benefits of ML predictions for higher average utility, and vice
versa. In particular, when _𝑅_ is large enough or _𝜆_ is small enough, the worst-case utility constraint
in (7b) is so relaxed that it does not affect average utility maximization. In such cases, LA-OACP
approaches the average utility of the optimal unconstrained ML predictor. When the decisions of
the optimal-unconstrained ML predictor and the competitive algorithm become more distinct (i.e.,

increasing _𝜃_ or E _𝑦_ _𝑇𝑡_ =1 [∥] _[𝑥]_ _𝑡_ [†] [−] _[𝑥]_ [˜] _𝑡_ [∗] [∥] in Theorem 4.2), it is natrually more difficult to follow the ML
�� �
predictions while still staying close to the competitive algorithm for worst-case utility, unless we
lessen the worst-case utility constraint by decreasing _𝜆_ ∈[0 _,_ 1] and/or increasing _𝑅_ ≥ 0.


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


Online Allocation with Replenishable Budgets: Worst Case and Beyond 4:19


Theorem 4.2 gives the bound of average utility by assuming an optimal ML model ˜ _𝜋_ [◦] which
parallels the assumption of “perfect ML prediction” for the worst-case consistency analysis in
existing learning-augmented algorithms [ 52, 57 ]. However, if the ML model ˜ _𝜋_ in LA-OACP is not
optimally trained, we can define the ML prediction imperfectness as _𝜖_ = E _𝑦_ � _𝐹_ _𝑇_ _[𝜋]_ [˜] [◦] [(] _[𝑦]_ [) −] _[𝐹]_ _𝑇_ _[𝜋]_ [˜] [(] _[𝑦]_ [)] �,

where ˜ _𝜋_ [◦] = arg max _𝜋_ ˜ E _𝑦_ � _𝐹_ _𝑇_ [LA-OACP][(][ ˜] _[𝜋]_ [)] ( _𝑦_ )� is the optimal ML model for LA-OACP . The imperfectness
can come from a variety of sources, including finite model capacity and potential training-testing
distributional shifts. Then, the average utility bound with respect to ˜ _𝜋_ can be obtained by subtracting
the ML imperfectness _𝜖_ from the average utility bound in Theorem 4.2. Nevertheless, even when
_𝜖_ →∞, the average utility of LA-OACP is always bounded by _𝜆_ E _𝑦_ � _𝐹_ _𝑇_ _[𝜋]_ [†] [(] _[𝑦]_ [)] � − _𝑅_, where E _𝑦_ � _𝐹_ _𝑇_ _[𝜋]_ [†] [(] _[𝑦]_ [)] �

is the average utility of the competitive algorithm ( OACP or OACP+ ) used by LA-OACP . This is a
natural byproduct of Theorem 4.1, which guarantees the worst-case utility constraint of LA-OACP
with respect to the competitive algorithm.
In general, achieving the optimal tradeoff between average utility and the worst-case utility is
extremely challenging for learning-augmented algorithms (see, e.g., [ 19, 52 ] for discussions on
smoothed online convex optimization). Nonetheless, although it remains an open problem to achieve
the best tradeoff, our result in Theorem 4.2 provides the first characterization of such a tradeoff in
the context of learning-augmented algorithms for online allocation with budget replenishment. In
fact, even a competitive online algorithm with budget replenishment is lacking prior to our design
of OACP and OACP+.


**5** **SIMULATION STUDY**


In this section, we run a simulation study on sustainable AI inference powered by renewables. First,
we present the experimental setup, followed by the comparative analysis of the results from our
algorithms with existing baselines. We show that LA-OACP has improved performance in terms of
average utility while still being able to offer good worst-case utility.


**5.1** **Setup**


This section presents our problem setting, dataset, baseline algorithms, and ML model architecture.
**Problem setting.** Edge data centers are becoming a major platform for AI inference thanks to
their proximity to end users. To achieve sustainable AI inference on the edge, it is important to
exploit renewable generation to replenish on-site energy storage. This can significantly lower the
carbon emissions caused by the surging demand for AI inference [ 43 ]. For a given AI inference
service, multiple models are often available. For instance, there are eight different GPT-3 models

[ 17 ], each with distinct model sizes, providing a flexible balance between accuracy and energy
consumption. However, the renewable sources are known for their time-varying and unstable
nature. Thus, we can use intermittent renewables to replenish the energy budgets, and schedule an
appropriate AI model for inference in an online manner to maximize the utility given available
energy budget constraints [51, 53].
Specifically, we focus on an edge data center with an on-site energy storage unit (e.g., batteries)
for AI inference. The initial energy budget is _𝐵_ 1 = 12 _𝑘𝑊ℎ_ . At each round _𝑡_, the time-varying
renewable energy _𝐸_ _𝑡_ is replenished to the energy storage subject to the maximum capacity constraint
_𝐵_ max = 30 _𝑘𝑊ℎ_ . Each problem instance has 120 rounds. If served by the full AI model, the energy
consumption for inference is _𝑐_ _𝑡_, which also measures the total demand. Nonetheless, the resource
manager can decide an AI model at each round _𝑡_, which consumes energy _𝑥_ _𝑡_ . If a smaller AI model
is chosen, then _𝑥_ _𝑡_ is also smaller, but the inference accuracy is potentially lower. Here, we use a
utility function to denote the reward by consuming _𝑥_ _𝑡_ energy for serving the demand. Specifically,


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


4:20 Jianyi Yang, et al.



we model the utility of serving each unit of AI inference demand as log( 1 + min{ 1 _,_ _[𝑥]_ _𝑐_ _𝑡_ _[𝑡]_ [})] [, where]

the min operator means that over-using energy _𝑥_ _𝑡_ beyond the maximum demand does not offer
additional utility. Next, by using the total demand _𝑐_ _𝑡_ to scale the demand, we have a utility function
of _𝑓_ _𝑡_ ( _𝑥_ _𝑡_ ) = _𝑐_ _𝑡_ log( 1 + min{ 1 _,_ _[𝑥]_ _𝑐_ _𝑡_ _[𝑡]_ [})] [ at time] _[ 𝑡]_ [. Note that choosing] _[ 𝑥]_ _[𝑡]_ [=] [ 0 means that the inference]

demand is not processed by the edge (and routed to cloud data centers beyond our scope). The
remaining budget in the energy storage is then updated according to (1c) . The goal of the resource
manager is to maximize [�] _[𝑇]_ _𝑡_ =1 _[𝑓]_ _[𝑡]_ [(] _[𝑥]_ _[𝑡]_ [)][ subject to the energy budget constraint.]
**Dataset.** In our experiment, the inference demand _𝑐_ _𝑡_ comes from the GPU power usage of the
BLOOM model (a large lanugage model) API running on 16 Nvidia A100 GPUs [ 43 ]. The budget
replenishment _𝐸_ _𝑡_ (harvested renewable energy) is constructed based on the renewable dataset
from California Independent System Operator [ 47 ], which contains hourly solar renewables. The
values are scaled down to our setting. We extend the BLOOM trace data by data augmentation to
construct a training dataset consisting of 1600 problem instances, each with 120 hours. Then, the
entire dataset is divided into training and testing sets with a 3:1 ratio.
**Baseline algorithms.** To compare our results, we consider the following baseline algorithms.
– _OPT_ : OPT is the optimal oracle algorithm that solves (1) based on complete offline information.
Thus, OPT has the highest utility for any problem instance.

–
_Equal:_ Equal uniformly allocates the initial budget, and greedily uses the replenished budget
whenever applicable, i.e., _𝑥_ _𝑡_ = min{ _𝑥, 𝜌_ ¯ + _𝐸_ _𝑡_ }.
– _Greedy:_ Greedy allocates as much budget as possible at each round, i.e., _𝑥_ _𝑡_ = min{ _𝑥, 𝐵_ ¯ _𝑡_ + _𝐸_ _𝑡_ }.
– _DMD:_ DMD (Dual Mirror Descent) updates the dual variable by mirror descent [ 11 ]. With

ˆ
replenishable budgets, DMD updates the dual variable based on subgradient _𝑔_ _𝑡_ = _𝜌_ + _𝐸_ _𝑡_ − _𝑥_ _𝑡_ .
– _ML:_ ML uses a standalone ML predictor to yield online allocation decisions subject to per-round
budget constraints. Such ML-based online optimizer empirically have superior _average_ performance
in a variety of online problems (when training-testing distributions are consistent) [ 2, 23, 35 ], but
cannot guarantee worst-case utility bounds.
The hyperparameters for these algorithms, if applicable, are tuned based on our validation
dataset to achieve the maximum utility. While it is not possible to compare our algorithms with
all the existing baselines in the literature, our choice of baseline algorithms is representative in
the sense that they cover the strongest OPT, naive Greedy, state-of-the-art competitive online
algorithm DMD, as well as state-of-the-art ML-based online optimizers. Thus, we do not consider
other competitive algorithms than state-of-the-art DMD, or other algorithms that focus on average
performance but do not have as empirically good performance as ML. Importantly, our design of
OACP or OACP+ is provably-competitive and LA-OACP can provably satisfy the worst-case utility
constraint (7b) with respect to any available online algorithm by using it to replace OACP or OACP+
as _𝜋_ [†] in Algorithm 3.
**ML model architecture.** We implement the ML model based on a neural network with 2
hidden layers each having a width of 10 with ReLu activation. To train the model, we use the
Adam optimizer for 100 epochs with a batch size of 20 and a learning rate of 0 _._ 001. The same ML
architecture is also used in LA-OACP.


**5.2** **Results**


In this section, we present a comparative analysis of different baselines with our proposed algorithms
in terms of the average utility and empirical competitive ratio. The average utility is empirically
calculated as the average utility of the testing samples and is normalized by the optimal average
utility. The competitive ratio is empirically calculated as the minimum ratio of an online algorithm’s
utility to the optimal utility among the testing samples. Because of the provably better asymptotic


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


Online Allocation with Replenishable Budgets: Worst Case and Beyond 4:21

|Col1|Col2|ML|OACP|OACP+|LA-OACP-0.3|LA-OACP-0.6|DMD|Greedy|Equal|
|---|---|---|---|---|---|---|---|---|---|
|**AVG**|**In**|**0.9340**|0.8959|0.9130|0.9311|0.9301|0.8715|0.8574|0.7246|
|**AVG**|**OOD**|0.8975|0.9036|**0.9041**|0.8953|0.8981|0.9016|0.9000|0.7528|
|**CR**|**In**|**0.8645**|0.8481|0.8565|0.8303|0.8223|0.8200|0.8048|0.5650|
|**CR**|**OOD**|0.7916|0.8234|**0.8411**|0.7916|0.8003|0.8076|0.8048|0.5650|



Table 2. Comparison of average utility (AVG) and empirical competitive ratio (CR). LA-OACP - _𝑛_ indicates
LA-OACP with _𝜆_ = _𝑛_ . “In” and “OOD” mean in-distribution and out-of-distribution, respectively. The average
utility is normalized by that of OPT (i.e., 80.2771 and 78.8540 for the in-distribution and out-of-distribution
cases, respectively).... Bold values represent the best for the respective metrics.


competitive ratio of OACP+, we use OACP+ in LA-OACP and set _𝑅_ = 0 in (7b) by default. All the utility
values are normalized with respect to that of OPT.
**Comparison with baselines.** We first compare OACP, OACP+ and LA-OACP with the baseline
algorithms in Table 2 under an _in-distribution_ case where the training-testing instances are drawn
from the same distribution. Our results show that ML has the highest average utility among the
considered online algorithms, while LA-OACP, OACP, and OACP+ outperform other baselines (DMD,
Greedy and Equal) in terms of the average utility. Importantly, by setting _𝜆_ = 0 _._ 3 and _𝜆_ = 0 _._ 6, the
average utilities of LA-OACP are both improved compared to OACP and OACP+, and closer to that of
ML.

For the in-distribution testing case, the empirical competitive ratio of ML is also the best, although
ML does not have a guaranteed competitive ratio. Besides, OACP and OACP+ both have higher
competitive ratios than other baselines (DMD, Greedy, Equal), demonstrating their advantages in
competitive ratio guarantees. Note that the empirical competitive ratios of OACP are higher than
that of DMD which sets its resource price more aggressively, showing the benefit of conservative
pricing in OACP . Moreover, while the empirical competitive ratios of LA-OACP are lower than ML,
they have provable competitive ratio which is scaled down by _𝜆_ compared to that of OACP+.
**Training-testing distributional shifts.** The above results consider that the training and testing
instances are drawn from the same distribution. Now, we consider an out-of-distribution ( _OOD_ )
testing case by adding perturbation noises to 30% of the testing instances, and show the results in
Table 2. OOD is commonly seen in practice, making ML predictions potentially untrusted. Since
the testing distribution shifts compared to the training distribution under the OOD setting, the
performances of ML in terms of both average utility and competitive ratio decrease and become
worse than OACP and OACP+ . Still, OACP and OACP+ outperform the other baselines (DMD, Greedy
and Equal) in terms of the empirical competitive ratio, again showing their benefits in the worst-case
competitive guarantee. The learning-augmented algorithm LA-OACP improves the competitive ratio
of ML with a large _𝜆_, showing its effects in providing the ML with guaranteed competitiveness.
**Performance under varying** _𝜆_ **.** Next, we show in Fig. 1(a) the impact of _𝜆_ ∈[ 0 _,_ 1 ] on LA-OACP
in terms of the average utility. We see that under the in-distribution setting, when _𝜆_ increases,
the average utility of LA-OACP can decrease due to the increasingly more stringent worst-case
robustness constraint (7b) . Interestingly, LA-OACP can achieve higher average utility than ML under
some _𝜆_ . This is due to the fact that OACP+ used by LA-OACP can correct the ML predictions for some
problem instances in which the original ML predictions do not perform well. For the OOD setting,
the average utility of ML is lower due to the distribution shift. By integrating OACP+ with ML,
LA-OACP is more beneficial in terms of improving the average utility. This confirms our analysis of
LA-OACP in Theorems 4.1 and 4.2.

We show the empirical competitive ratios under different _𝜆_ in Fig. 1(b). In practice, it is difficult
to evaluate the competitive ratio empirically since the adversarial samples for the algorithms
under evaluation may not exist in the actual testing dataset under evaluation. As a result, a few


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


4:22 Jianyi Yang, et al.

















|40 tion Out-of-distribution|Ou|ut-of-distr|ribution|Col5|
|---|---|---|---|---|
|~~0.0~~<br>~~0.2~~<br>~~0.4~~<br>~~0.6~~<br>~~0.8~~<br>~~1.~~<br>Parameter <br>0<br>10<br>20<br>30<br>|||||
|~~0.0~~<br>~~0.2~~<br>~~0.4~~<br>~~0.6~~<br>~~0.8~~<br>~~1.~~<br>Parameter <br>0<br>10<br>20<br>30<br>|||||


(c) Constraint violation rate of ML



|0.9 Ratio Out-of-dis|Out-of-dis|stribution|Col4|
|---|---|---|---|
|~~0.0~~<br>~~0.2~~<br>~~0.4~~<br>Para<br>0.5<br>0.6<br>0.7<br>0.8<br>Competitive||||
|~~0.0~~<br>~~0.2~~<br>~~0.4~~<br>Para<br>0.5<br>0.6<br>0.7<br>0.8<br>Competitive||||
|~~0.0~~<br>~~0.2~~<br>~~0.4~~<br>Para<br>0.5<br>0.6<br>0.7<br>0.8<br>Competitive||~~0.6~~<br>~~0.8~~<br>~~1.~~<br>meter|~~0.6~~<br>~~0.8~~<br>~~1.~~<br>meter|


(b) Competitive ratio LA-OACP


|0.95 ility Out-of-distribution|Out-of|f-distribution|
|---|---|---|
|~~0.0~~<br>~~0.2~~<br>~~0.4~~<br>~~0.6~~<br>~~0.8~~<br>~~1.~~<br>Parameter <br>0.80<br>0.85<br>0.90<br><br>Average Uti|||
|~~0.0~~<br>~~0.2~~<br>~~0.4~~<br>~~0.6~~<br>~~0.8~~<br>~~1.~~<br>Parameter <br>0.80<br>0.85<br>0.90<br><br>Average Uti|||



(a) Average utility of LA-OACP



Fig. 1. (a) Average utility of LA-OACP with varying _𝜆_ ∈[ 0 _,_ 1 ] ; (b) Empirical competitive ratio of LA-OACP with
varying _𝜆_ ∈[ 0 _,_ 1 ] (dotted lines represent the theoretical competitive ratio bounds); (c) Utility constraint (7b)
violation probability by the pure ML predictor.


unfavorable instances can affect the empirical competitive ratio significantly. Our results show
that LA-OACP has an empirical competitive ratio higher than the theoretical bound in Theorem 4.1
(dotted line in Fig. 1(b)), which is also very common in practice.
Finally, we show in Fig. 1(c) the worst-case utility constraint violation probability for the pure
standalone ML predictor. Naturally, when _𝜆_ increases, the worst-case utility constraint in (7b)
becomes tighter, making the pure ML predictor violate the constraint more frequently. This highlights the lack of worst-case utility guarantees of pure ML, as well as the necessity of LA-OACP to
safeguard the ML predictions. Thus, although ML empirically can have a good competitive ratio
(against OPT) as shown in Table 2 for the in-distribution case, this empirical advantage is not
always guaranteed.


**6** **RELATED WORKS**

Online constrained allocation is a classic problem extensively studied in the last few decades. For
example, some earlier works [ 20, 26 ] solve online allocation by estimating a fixed Lagrangian multiplier using offline data, while other studies design online algorithms by updating the Lagrangian
multiplier or resource price in an online manner [ 1, 21, 63 ]. Likewise, online algorithms have
also been proposed for online stochastic optimization with distributional information [ 32 ]. Online
algorithms that allow budget violations are also available [ 42, 45, 46 ]. In the context of network
optimization, Lyapunov optimization can address various resource constraints by introducing
resource queues (equivalent to the Lagrangian multiplier), but the extension to adversarial settings
with strict budget constraints is challenging [28, 29, 45, 61].
Online allocation with budget constraints in adversarial settings is very challenging and has not
been fully resolved yet. Concretely, for online allocation with inventory constraints, competitive
online algorithms are designed by pursuing a pseudo-optimal algorithm, but the utility function
either takes a single scalar [ 41 ] or is separable over multiple dimensions [ 40 ]. A recent study [ 9 ]
considers online allocation with a more general convex utility function and proposes dual mirror
descent (DMD) to update the Lagrangian multiplier given stochastic inputs at each round, while
the extension to adversarial settings has been considered more recently in [ 11 ] and extension to
uncertain time horizons is studied in [ 8 ]. Nonetheless, these studies do not apply to online budget
replenishment, which we address by proposing provably-competitive OACP and OACP+.
ML predictors/policies have been emerging for exploiting the distributional information of
problem inputs and hence improving the average performance of various (online) optimization
problems [ 18, 36, 54 ]. For example, online scheduling, resource management, and classic secretary
problems [ 12, 35, 54, 62 ] have all been considered. Nonetheless, a major drawback of these standalone


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


Online Allocation with Replenishable Budgets: Worst Case and Beyond 4:23


ML-based optimizers is that they do not have worst-case performance guarantees and may have
very high or even unbounded losses in the worst case. As a consequence, they may not be suitable
for mission-critical applications. While constrained ML-based policies [ 22, 25, 33, 58 ] are available,
they focus on orthogonal challenges (i.e., unknown cost/utility functions) and typically focus on
the average constraint, rather than worst-case utility constraint for any problem instance.
LA-OACP is relevant to the emerging field of learning-augmented algorithms [ 15, 15, 19, 38, 44, 57 ].
The goal of typical learning-augmented algorithms is to improve the worst-case competitive ratio
when the ML prediction is perfect, while bounding the worst-case competitive ratio when ML predicition is arbitrarily bad. While it has been considered in a variety of settings, a learning-augmented
algorithm for online allocation with replenishable budgets is still lacking. Thus, LA-OACP addresses
this gap and is the first learning-augmented algorithm for online allocation with replenishable
budgets that offers worst-case utility guarantees for any problem instance.


**7** **CONCLUSION**

In this paper, we study online resource allocation with replenishable budgets, and propose novel
competitive algorithms, called OACP and OACP+, that conservatively adjusts dual variables while
opportunistically utilizing available resources. We prove, for the first time, that OACP and OACP+
both achieve bounded asymptotic competitive ratios in adversarial settings as the number of
decision rounds _𝑇_ →∞ . In particular, under the mild assumption that the budget is replenished
every _𝑇_ [∗] rounds, OACP+ can improve the asymptotic competitive ratio over OACP . Then, to address
the conservativeness of OACP, we move beyond the worst-case and propose LA-OACP, a novel
learning-augmented algorithm for our problem setting. LA-OACP can provably improve the average
utility compared to OACP and OACP+ when the ML predictor is properly trained, while still offering
worst-case utility guarantees. Finally, we perform simulation studies using online power allocation
with energy harvesting. Our results validate our analysis and demonstrate the empirical benefits of
LA-OACP compared to existing baselines.


**ACKNOWLEDGEMENT**


This work was supported in part by the NSF under grants CNS-1910208 and CNS-2007115.


**REFERENCES**


[1] Shipra Agrawal and Nikhil R Devanur. 2014. Fast algorithms for online stochastic convex programming. In _Proceedings_
_of the twenty-sixth annual ACM-SIAM symposium on Discrete algorithms_ . 1405–1424.

[2] Mohammad Ali Alomrani, Reza Moravej, and Elias Boutros Khalil. 2022. Deep Policies for Online Bipartite Matching:
A Reinforcement Learning Approach. _Transactions on Machine Learning Research_ [(2022). https://openreview.net/](https://openreview.net/forum?id=mbwm7NdkpO)
[forum?id=mbwm7NdkpO](https://openreview.net/forum?id=mbwm7NdkpO)

[3] Brandon Amos, Ivan Jimenez, Jacob Sacks, Byron Boots, and J. Zico Kolter. 2018. Differentiable MPC for End-to-end
Planning and Control. In _Advances in Neural Information Processing Systems_, S. Bengio, H. Wallach, H. Larochelle,
[K. Grauman, N. Cesa-Bianchi, and R. Garnett (Eds.), Vol. 31. Curran Associates, Inc. https://proceedings.neurips.cc/](https://proceedings.neurips.cc/paper/2018/file/ba6d843eb4251a4526ce65d1807a9309-Paper.pdf)
[paper/2018/file/ba6d843eb4251a4526ce65d1807a9309-Paper.pdf](https://proceedings.neurips.cc/paper/2018/file/ba6d843eb4251a4526ce65d1807a9309-Paper.pdf)

[4] Brandon Amos and J. Zico Kolter. 2017. OptNet: Differentiable Optimization as a Layer in Neural Networks. In
_Proceedings of the 34th International Conference on Machine Learning (Proceedings of Machine Learning Research, Vol. 70)_ .
PMLR, 136–145.

[5] Antonios Antoniadis, Christian Coester, Marek Elias, Adam Polak, and Bertrand Simon. 2020. Online Metric Algorithms
with Untrusted Predictions. In _ICML_ .

[6] Sanjeev Arora, Elad Hazan, and Satyen Kale. 2012. The Multiplicative Weights Update Method: a Meta-Algorithm and
Applications. _Theory of Computing_ [8, 6 (2012), 121–164. https://doi.org/10.4086/toc.2012.v008a006](https://doi.org/10.4086/toc.2012.v008a006)

[7] Kamiar Asgari and Michael J. Neely. 2020. Bregman-Style Online Convex Optimization with Energy Harvesting
Constraints. _Proc. ACM Meas. Anal. Comput. Syst._ [4, 3, Article 52 (nov 2020), 25 pages. https://doi.org/10.1145/3428337](https://doi.org/10.1145/3428337)

[8] Santiago Balseiro, Christian Kroer, and Rachitesh Kumar. 2023. Online Resource Allocation under Horizon Uncertainty.
In _Abstract Proceedings of the 2023 ACM SIGMETRICS International Conference on Measurement and Modeling of Computer_


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


4:24 Jianyi Yang, et al.


_Systems_ (Orlando, Florida, United States) _(SIGMETRICS ’23)_ . Association for Computing Machinery, New York, NY,
[USA, 63–64. https://doi.org/10.1145/3578338.3593559](https://doi.org/10.1145/3578338.3593559)

[9] Santiago Balseiro, Haihao Lu, and Vahab Mirrokni. 2020. Dual mirror descent for online allocation problems. In
_International Conference on Machine Learning_ . PMLR, 613–628.

[10] Santiago R Balseiro and Yonatan Gur. 2019. Learning in repeated auctions with budgets: Regret minimization and
equilibrium. _Management Science_ 65, 9 (2019), 3952–3968.

[11] Santiago R. Balseiro, Haihao Lu, and Vahab Mirrokni. 2022. The Best of Many Worlds: Dual Mirror Descent for Online
Allocation Problems. _Operations Research_ [0, 0 (May 2022), null. https://doi.org/10.1287/opre.2021.2242](https://doi.org/10.1287/opre.2021.2242)

[12] Thomas Barrett, William Clements, Jakob Foerster, and Alex Lvovsky. 2020. Exploratory combinatorial optimization
with reinforcement learning. In _AAAI_ .

[13] Dimitri P Bertsekas. 2014. _Constrained optimization and Lagrange multiplier methods_ . Academic press.

[14] Allan Borodin and Ran El-Yaniv. 2005. _Online computation and competitive analysis_ . cambridge university press.

[15] Joan Boyar, Lene M. Favrholdt, Christian Kudahl, Kim S. Larsen, and Jesper W. Mikkelsen. 2016. Online Algorithms
with Advice: A Survey. _SIGACT News_ 47, 3 (Aug. 2016), 93–129.

[16] Stephen Boyd, Lin Xiao, and Almir Mutapcic. 2003. Subgradient methods. _lecture notes of EE392o, Stanford University,_
_Autumn Quarter_ 2004, 01 (2003).

[17] Tom Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared D Kaplan, Prafulla Dhariwal, Arvind Neelakantan,
Pranav Shyam, Girish Sastry, Amanda Askell, Sandhini Agarwal, Ariel Herbert-Voss, Gretchen Krueger, Tom Henighan,
Rewon Child, Aditya Ramesh, Daniel Ziegler, Jeffrey Wu, Clemens Winter, Chris Hesse, Mark Chen, Eric Sigler,
Mateusz Litwin, Scott Gray, Benjamin Chess, Jack Clark, Christopher Berner, Sam McCandlish, Alec Radford, Ilya
Sutskever, and Dario Amodei. 2020. Language Models are Few-Shot Learners. In _Advances in Neural Information_
_Processing Systems_, H. Larochelle, M. Ranzato, R. Hadsell, M.F. Balcan, and H. Lin (Eds.), Vol. 33. Curran Associates, Inc.,
[1877–1901. https://proceedings.neurips.cc/paper_files/paper/2020/file/1457c0d6bfcb4967418bfb8ac142f64a-Paper.pdf](https://proceedings.neurips.cc/paper_files/paper/2020/file/1457c0d6bfcb4967418bfb8ac142f64a-Paper.pdf)

[18] Tianlong Chen, Xiaohan Chen, Wuyang Chen, Howard Heaton, Jialin Liu, Zhangyang Wang, and Wotao Yin. 2021.
[Learning to Optimize: A Primer and A Benchmark. arXiv:2103.12828 [math.OC]](https://arxiv.org/abs/2103.12828)

[19] Nicolas Christianson, Tinashe Handina, and Adam Wierman. 2022. Chasing Convex Bodies and Functions with
Black-Box Advice. In _COLT_ .

[20] Nikhil R Devanur and Thomas P Hayes. 2009. The adwords problem: online keyword matching with budgeted bidders
under random permutations. In _Proceedings of the 10th ACM conference on Electronic commerce_ . 71–78.

[21] Nikhil R Devanur, Kamal Jain, Balasubramanian Sivan, and Christopher A Wilkens. 2019. Near optimal online
algorithms and fast approximation algorithms for resource allocation problems. _Journal of the ACM (JACM)_ 66, 1
(2019), 1–41.

[22] Dongsheng Ding, Kaiqing Zhang, Tamer Basar, and Mihailo Jovanovic. 2020. Natural policy gradient primal-dual
method for constrained markov decision processes. _Advances in Neural Information Processing Systems_ 33 (2020),

8378–8390.

[23] Bingqian Du, Zhiyi Huang, and Chuan Wu. 2022. Adversarial Deep Learning for Online Resource Allocation. _ACM_
_Trans. Model. Perform. Eval. Comput. Syst._ [6, 4, Article 13 (feb 2022), 25 pages. https://doi.org/10.1145/3494526](https://doi.org/10.1145/3494526)

[24] Bingqian Du, Chuan Wu, and Zhiyi Huang. 2019. Learning Resource Allocation and Pricing for Cloud Profit
Maximization. In _Proceedings of the Thirty-Third AAAI Conference on Artificial Intelligence and Thirty-First In-_
_novative Applications of Artificial Intelligence Conference and Ninth AAAI Symposium on Educational Advances_
_in Artificial Intelligence_ (Honolulu, Hawaii, USA) _(AAAI’19/IAAI’19/EAAI’19)_ . AAAI Press, Article 929, 8 pages.
[https://doi.org/10.1609/aaai.v33i01.33017570](https://doi.org/10.1609/aaai.v33i01.33017570)

[25] Yonathan Efroni, Shie Mannor, and Matteo Pirotta. 2020. Exploration-exploitation in constrained mdps. _arXiv preprint_
_arXiv:2003.02189_ (2020).

[26] Jon Feldman, Monika Henzinger, Nitish Korula, Vahab S Mirrokni, and Cliff Stein. 2010. Online stochastic packing
applied to display ad allocation. In _European Symposium on Algorithms_ . 182–194.

[27] Jean-Louis Goffin. 1977. On convergence rates of subgradient optimization methods. _Mathematical programming_ 13
(1977), 329–347.

[28] L. Huang. 2020. Fast-Convergent Learning-Aided Control in Energy Harvesting Networks. _IEEE Transactions on Mobile_
_Computing_ [19, 12 (dec 2020), 2793–2803. https://doi.org/10.1109/TMC.2019.2936344](https://doi.org/10.1109/TMC.2019.2936344)

[29] Longbo Huang, Xin Liu, and Xiaohong Hao. 2014. The Power of Online Learning in Stochastic Network Optimization.
_SIGMETRICS Perform. Eval. Rev._ 42, 1 (June 2014), 153–165.

[30] Longbo Huang and Michael J. Neely. 2011. Utility Optimal Scheduling in Energy Harvesting Networks. In _MobiHoc_ .

[31] Stefanus Jasin and Sunil Kumar. 2012. A re-solving heuristic with bounded revenue loss for network revenue
management with customer choice. _Mathematics of Operations Research_ 37, 2 (2012), 313–345.

[32] Jiashuo Jiang, Xiaocheng Li, and Jiawei Zhang. 2020. Online Stochastic Optimization with Wasserstein Based Nonstationarity. _arXiv preprint arXiv:2012.06961_ (2020).


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


Online Allocation with Replenishable Budgets: Worst Case and Beyond 4:25


[33] Abbas Kazerouni, Mohammad Ghavamzadeh, Yasin Abbasi Yadkori, and Benjamin Van Roy. 2017. Conservative
Contextual Linear Bandits. In _Advances in Neural Information Processing Systems_, I. Guyon, U. Von Luxburg, S. Bengio,
[H. Wallach, R. Fergus, S. Vishwanathan, and R. Garnett (Eds.), Vol. 30. Curran Associates, Inc. https://proceedings.](https://proceedings.neurips.cc/paper/2017/file/bdc4626aa1d1df8e14d80d345b2a442d-Paper.pdf)
[neurips.cc/paper/2017/file/bdc4626aa1d1df8e14d80d345b2a442d-Paper.pdf](https://proceedings.neurips.cc/paper/2017/file/bdc4626aa1d1df8e14d80d345b2a442d-Paper.pdf)

[[34] Zico Kolter, David Duvenaud, and Matt Johnson. http://implicit-layers-tutorial.org/. Deep Implicit Layers.](http://implicit-layers-tutorial.org/)

[35] Weiwei Kong, Christopher Liaw, Aranyak Mehta, and D. Sivakumar. 2019. A New Dog Learns Old Tricks: RL Finds
Classic Optimization Algorithms. In _ICLR_ [. https://openreview.net/forum?id=rkluJ2R9KQ](https://openreview.net/forum?id=rkluJ2R9KQ)

[36] Ke Li and Jitendra Malik. 2017. Learning to Optimize. In _ICLR_ .

[37] Pengfei Li, Jianyi Yang, and Shaolei Ren. 2022. Expert-Calibrated Learning for Online Optimization with Switching
Costs. _Proc. ACM Meas. Anal. Comput. Syst._ 6, 2, Article 28 (Jun 2022), 35 pages.

[38] Pengfei Li, Jianyi Yang, and Shaolei Ren. 2023. Robustified Learning for Online Optimization with Memory Costs. In

_INFOCOM_ .

[39] Tongxin Li, Ruixiao Yang, Guannan Qu, Guanya Shi, Chenkai Yu, Adam Wierman, and Steven Low. 2022. Robustness
and Consistency in Linear Quadratic Control with Untrusted Predictions. _Proc. ACM Meas. Anal. Comput. Syst._ 6, 1,
[Article 18 (feb 2022), 35 pages. https://doi.org/10.1145/3508038](https://doi.org/10.1145/3508038)

[40] Qiulin Lin, Yanfang Mo, Junyan Su, and Minghua Chen. 2022. Competitive Online Optimization with Multiple
Inventories: A Divide-and-Conquer Approach. _Proc. ACM Meas. Anal. Comput. Syst._ 6, 2, Article 36 (jun 2022), 28 pages.
[https://doi.org/10.1145/3530902](https://doi.org/10.1145/3530902)

[41] Qiulin Lin, Hanling Yi, John Pang, Minghua Chen, Adam Wierman, Michael Honig, and Yuanzhang Xiao. 2019.
Competitive Online Optimization under Inventory Constraints. _Proc. ACM Meas. Anal. Comput. Syst._ 3, 1, Article 10
[(mar 2019), 28 pages. https://doi.org/10.1145/3322205.3311081](https://doi.org/10.1145/3322205.3311081)

[42] Qingsong Liu, Wenfei Wu, Longbo Huang, and Zhixuan Fang. 2021. Simultaneously Achieving Sublinear Regret and
Constraint Violations for Online Convex Optimization with Time-Varying Constraints. _Performance Evaluation_ 152
[(2021), 102240. https://doi.org/10.1016/j.peva.2021.102240](https://doi.org/10.1016/j.peva.2021.102240)

[43] Alexandra Sasha Luccioni, Sylvain Viguier, and Anne-Laure Ligozat. 2023. Estimating the Carbon Footprint of BLOOM,
a 176B Parameter Language Model. _Journal of Machine Learning Research_ [24, 253, 1–15. http://jmlr.org/papers/v24/23-](http://jmlr.org/papers/v24/23-0069.html)
[0069.html](http://jmlr.org/papers/v24/23-0069.html)

[44] Thodoris Lykouris and Sergei Vassilvitskii. 2021. Competitive Caching with Machine Learned Advice. _J. ACM_ 68, 4,
Article 24 (July 2021), 25 pages.

[45] M. J. Neely. 2010. _Stochastic Network Optimization with Application to Communication and Queueing Systems_ . Morgan
& Claypool.

[46] Michael J Neely. 2010. Universal scheduling for networks with arbitrary traffic, channels, and mobility. In _49th IEEE_
_Conference on Decision and Control (CDC)_ . IEEE, 1822–1829.

[47] [California Independent System Operator. 2023. Calfornia Renewable Datasets. https://www.caiso.com/Pages/default.](https://www.caiso.com/Pages/default.aspx)

[aspx.](https://www.caiso.com/Pages/default.aspx)

[48] Francesco Orabona. 2019. A modern introduction to online learning. _arXiv preprint arXiv:1912.13213_ (2019).

[49] D. P. Palomar and M. Chiang. 2007. Alternative Distributed Algorithms for Network Utility Maximization: Framework
and Applications. _IEEE Trans. Automatic Control_ 52, 12 (Dec. 2007), 2254–2269.

[50] Chengrun Qiu, Yang Hu, Yan Chen, and Bing Zeng. 2018. Lyapunov optimization for energy harvesting wireless
sensor communications. _IEEE Internet of Things Journal_ 5, 3 (2018), 1947–1956.

[51] Ana Radovanović, Ross Koningstein, Ian Schneider, Bokan Chen, Alexandre Duarte, Binz Roy, Diyue Xiao, Maya
Haridasan, Patrick Hung, Nick Care, et al . 2022. Carbon-aware computing for datacenters. _IEEE Transactions on Power_
_Systems_ 38, 2 (2022), 1270–1280.

[52] Daan Rutten, Nicolas Christianson, Debankur Mukherjee, and Adam Wierman. 2023. Smoothed Online Optimization
with Unreliable Predictions. _Proc. ACM Meas. Anal. Comput. Syst._ 7, 1, Article 12 (mar 2023), 36 pages. [https:](https://doi.org/10.1145/3579442)
[//doi.org/10.1145/3579442](https://doi.org/10.1145/3579442)

[53] Roy Schwartz, Jesse Dodge, Noah A Smith, and Oren Etzioni. 2020. Green ai. _Commun. ACM_ 63, 12 (2020), 54–63.

[54] Zhihui Shao, Jianyi Yang, Cong Shen, and Shaolei Ren. 2022. Learning for Robust Combinatorial Optimization:
Algorithm and Application. In _INFOCOM_ .

[55] Kalyan T Talluri, Garrett Van Ryzin, and Garrett Van Ryzin. 2004. _The theory and practice of revenue management_ .
Vol. 1. Springer.

[56] H. R. Varian. 1992. _Microeconomic Analysis_ . W. W. Norton & Company.

[57] Alexander Wei and Fred Zhang. 2020. Optimal Robustness-Consistency Trade-offs for Learning-Augmented Online
Algorithms. In _NeurIPS_ .

[58] Yifan Wu, Roshan Shariff, Tor Lattimore, and Csaba Szepesvári. 2016. Conservative bandits. In _International Conference_
_on Machine Learning_ . PMLR, 1254–1262.


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


4:26 Jianyi Yang, et al.


[59] Jianyi Yang and Shaolei Ren. 2023. Learning-Assisted Algorithm Unrolling for Online Optimization with Budget

Constraints. In _AAAI_ .

[60] Hao Yu and Michael J Neely. 2019. Learning-aided optimization for energy-harvesting devices with outdated state
information. _IEEE/ACM Transactions on Networking_ 27, 4 (2019), 1501–1514.

[61] Hao Yu and Michael J. Neely. 2020. A Low Complexity Algorithm with O(√ _𝑇_ ) Regret and O( 1 ) Constraint Violations

for Online Convex Optimization with Long Term Constraints. _Journal of Machine Learning Research_ 21, 1 (2020), 1–24.

[62] Han Zhang, Wenzhong Li, Shaohua Gao, Xiaoliang Wang, and Baoliu Ye. 2019. ReLeS: A Neural Adaptive Multipath
Scheduler based on Deep Reinforcement Learning. In _INFOCOM_ .

[63] Martin Zinkevich. 2003. Online convex programming and generalized infinitesimal gradient ascent. In _Proceedings of_
_the 20th international conference on machine learning (icml-03)_ . 928–936.


**APPENDIX**


**A** **PROOF OF THEOREM 3.1**


We now prove Theorem 3.1 and first restate the convergence lemma of online mirror descent.


**Lemma A.1** ([ 11, 48 ]) **.** _Let_ _𝑉_ _ℎ_ ( _𝑥,𝑦_ ) = _ℎ_ ( _𝑥_ ) − _ℎ_ ( _𝑦_ ) − - _ℎ_ ( _𝑦_ ) [⊤] ( _𝑥_ − _𝑦_ ) _be the Bregman divergence_
_based on a_ _𝜎_ _-strongly convex function_ _ℎ_ _. If_ _𝑤_ _𝑡_ ( _𝜇_ ) _is a convex function with respect to_ _𝜇_ ∈D _where_
D _is a convex set and its sub-gradient satisfies_ ∥ _𝜕_ _𝜇_ _𝑤_ _𝑡_ ( _𝜇_ )∥ ∞ ≤ _𝐺_ _, by updating the variable_ _𝜇_ _𝑡_ +1 =
arg min _𝜇_ ∈D _𝜇_ [⊤] _𝜕_ _𝜇_ _𝑤_ _𝑡_ ( _𝜇_ ) + _𝜂_ [1] _[𝑉]_ _[ℎ]_ [(] _[𝜇, 𝜇]_ _[𝑡]_ [)] _[ from some initial variable][ 𝜇]_ [1] _[, it holds for any][ 𝜇]_ [∈D] _[ that]_



_𝑇_
∑︁




_[𝜂]_ [1]

2 _𝜎_ _[𝑇]_ [+]



(13)
_𝜂_ _[𝑉]_ _[ℎ]_ [(] _[𝜇, 𝜇]_ [1] [)] _[.]_



∑︁ _𝑤_ _𝑡_ ( _𝜇_ _𝑡_ ) − _𝑤_ _𝑡_ ( _𝜇_ ) ≤ _[𝐺]_ 2 [2] _𝜎_ _[𝜂]_

_𝑡_ =1



**Proof of Theorem 3.1**


Proof. We define T _𝐴_ = � _𝜏_ 1 _,_  - · · _,𝜏_ | T _𝐴_ | � as a set of rounds when ˆ _𝑥_ _𝑡_ violates the budget constraint,
i.e. ∀ _𝜏_ ∈T _𝐴_, there exists a dimension _𝑚_ such that ( ˆ _𝑥_ _𝜏_ ) _𝑚_ _>_ ( _𝐵_ _𝜏_ + _𝐸_ _𝜏_ ) _𝑚_ . By our algorithm design, if
_𝑡_ ∈T _𝐴_, we choose _𝑥_ _𝑡_ = 0 and _𝑔_ _𝑡_ = 0. Define a sequence of functions as


_𝜇_ _𝑡_ ⊤ [(] _[𝜌]_ [−] _[𝑥]_ [ˆ] _[𝑡]_ [)] _[,]_ _𝑡_ ∉ T _𝐴_ _,_
_𝑤_ _𝑡_ ( _𝜇_ ) = _𝜇_ _𝑡_ [⊤] _[𝑔]_ _[𝑡]_ [=] (14)
� 0 _,_ _𝑡_ ∈T _𝐴_ _._


By Lemma A.1, we have



_𝑇_
∑︁




_[𝜂]_ [1]

2 _𝜎_ _[𝑇]_ [+]



(15)
_𝜂_ _[𝑉]_ _[ℎ]_ [(] _[𝜇, 𝜇]_ [1] [)] _[,]_



∑︁ _𝑤_ _𝑡_ ( _𝜇_ _𝑡_ ) − _𝑤_ _𝑡_ ( _𝜇_ ) ≤ _[𝐺]_ 2 [2] _𝜎_ _[𝜂]_

_𝑡_ =1



where _𝐺_ = sup ∥ _𝑔_ _𝑡_ ∥ ∞ ≤ _𝜌_ ¯ + ∥ _𝑥_ ¯∥ ∞ . By our algorithm design, ∀ _𝑡_ ∉ T _𝐴_, the action is chosen as
_𝑥_ _𝑡_ = arg max _𝑥_ ∈X { _𝑓_ _𝑡_ ( _𝑥_ ) − _𝜇_ _𝑡_ [⊤] _[𝑥]_ [}] [, we have] _[ 𝑓]_ _[𝑡]_ [(] _[𝑥]_ _𝑡_ [∗] [) ≤] _[𝑓]_ _[𝑡]_ [(] _[𝑥]_ _[𝑡]_ [) +] _[𝜇]_ _𝑡_ [⊤] [(] _[𝑥]_ _𝑡_ [∗] [−] _[𝑥]_ _[𝑡]_ [)] [ and 0] [ =] _[ 𝑓]_ _[𝑡]_ [(] [0] [) ≤] _[𝑓]_ _[𝑡]_ [(] _[𝑥]_ _[𝑡]_ [) −] _[𝜇]_ _𝑡_ [⊤] _[𝑥]_ _[𝑡]_ [.]
Thus we have


_𝛼𝑓_ _𝑡_ ( _𝑥_ _𝑡_ ) = _𝑓_ _𝑡_ ( _𝑥_ _𝑡_ ) + ( _𝛼_ − 1) _𝑓_ _𝑡_ ( _𝑥_ _𝑡_ )


≥ _𝑓_ _𝑡_ ( _𝑥_ _𝑡_ [∗] [) −] _[𝜇]_ _𝑡_ [⊤] _[𝑥]_ _𝑡_ [∗] [+] _[ 𝜇]_ _𝑡_ [⊤] _[𝑥]_ _[𝑡]_ [+ (] _[𝛼]_ [−] [1][)] _[𝑓]_ _[𝑡]_ [(] _[𝑥]_ _[𝑡]_ [)]



≥ _𝑓_ _𝑡_ ( _𝑥_ _𝑡_ [∗] [) −] _[𝜇]_ _𝑡_ [⊤] _[𝑥]_ _𝑡_ [∗] [+] _[ 𝜇]_ _𝑡_ [⊤] _[𝑥]_ _[𝑡]_ [+ (] _[𝛼]_ [−] [1][)] _[𝜇]_ _𝑡_ [⊤] _[𝑥]_ _[𝑡]_

= _𝑓_ _𝑡_ ( _𝑥_ _𝑡_ [∗] [) −] _[𝛼𝜇]_ _𝑡_ [⊤] [(] _[𝜌]_ [−] _[𝑥]_ _[𝑡]_ [) −] _[𝜇]_ _𝑡_ [⊤] _[𝑥]_ _𝑡_ [∗] [+] _[ 𝛼𝜇]_ _𝑡_ [⊤] _[𝜌]_


≥ _𝑓_ _𝑡_ ( _𝑥_ _𝑡_ [∗] [) −] _[𝛼𝑤]_ _[𝑡]_ [(] _[𝜇]_ _[𝑡]_ [)] _[,]_


where the last inequality holds by setting _𝛼_ = max _𝑚_ ∈[ _𝑀_ ] _𝑥𝜌_ ¯ _𝑚𝑚_ [.]


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.



(16)


Online Allocation with Replenishable Budgets: Worst Case and Beyond 4:27


Then for any _𝜇_ _>_ 0, we have


_𝑂𝑃𝑇_ ( _𝑦_ ) − _𝛼𝐹_ _𝑇_ ( _𝑦_ )



_𝑓_ _𝑡_ ( _𝑥_ _𝑡_ )

_𝑡_ ∉T _𝐴_



≤


≤



_𝑇_
∑︁



∑︁ _𝑓_ _𝑡_ ( _𝑥_ _𝑡_ [∗] [) −] _[𝛼]_ ∑︁

_𝑡_ =1 _𝑡_ T



_𝑇_
∑︁



∑︁ _𝑓_ _𝑡_ ( _𝑥_ _𝑡_ [∗] [) −] ∑︁

_𝑡_ =1 _𝑡_ T



∑︁ _𝑓_ _𝑡_ ( _𝑥_ _𝑡_ [∗] [) +] ∑︁

_𝑡_ ∉T _𝐴_ _𝑡_ ∉T _𝐴_



(17)



_𝛼𝑤_ _𝑡_ ( _𝜇_ _𝑡_ )

_𝑡_ ∉T _𝐴_




[1]

_𝜂_ _[𝑉]_ _[ℎ]_ [(] _[𝜇, 𝜇]_ [1] [)] �


[1]

_𝜂_ _[𝑉]_ _[ℎ]_ [(] _[𝜇, 𝜇]_ [1] [)] �



≤
∑︁



∑︁ _𝑓_ _𝑡_ ( _𝑥_ _𝑡_ [∗] [) +] _[ 𝛼]_ ∑︁

_𝑡_ ∈T _𝐴_ _𝑡_ ∉T _𝐴_



_𝐺_ 2 _𝜂_
_𝑡_ ∑︁ ∉T _𝐴_ _𝑤_ _𝑡_ ( _𝜇_ ) + _𝛼_ � 2 _𝜎_



_𝐺_ _𝜂_ [1]

2 _𝜎_ _[𝑇]_ [+]



_𝑡_ ∑︁ ∉T _𝐴_ _𝜇_ [⊤] ( _𝜌_ − _𝑥_ _𝑡_ ) + _𝛼_ � _𝐺_ 2 2 _𝜎𝜂_



≤|T _𝐴_ | _𝑓_ [¯] + _𝛼_ ∑︁



_𝜂_ [1]

2 _𝜎_ _[𝑇]_ [+]



where the first inequality holds because the utility are non-negative, the second inequality holds
by (16), the third inequality holds by Lemma A.1, and the last inequality holds by _𝑓_ _𝑡_ ≤ _𝑓_ [¯] .
Now it remains to choose _𝜇_ to get the bound. If |T _𝐴_ | = 0, set _𝜇_ = 0, and the bound holds.
Otherwise, we choose _𝜇_ as follows. Define M _𝐴_ is the set of resources of which the corresponding
constraints are violated, i.e. for _𝑚_ ∈M _𝐴_, ∃ _𝑡_ ∈[ _𝑇_ ] such that ˆ _𝑥_ _𝑚,𝑡_ _>_ ( _𝐵_ _𝑡_ + _𝐸_ _𝑡_ ) _𝑚_ . Since the consumed
resource plus ˆ _𝑥_ _𝑡,𝑚_ is larger than the initial budget _𝐵_ 1 _,𝑚_ when the constraint resource _𝑚_ is violated
and ˆ _𝑥_ _𝑡,𝑚_ ≤ _𝑥_ ¯ _𝑚_, it holds for resource _𝑚_ ∈M _𝐴_ that
∑︁ _𝑥_ _𝑡,𝑚_ + ¯ _𝑥_ _𝑚_ ≥ _𝐵_ 1 _,𝑚_ = _𝜌_ _𝑚_ _𝑇._ (18)

_𝑡_ ∉T _𝐴_


We choose one resource _𝑗_ ∈M _𝐴_ and set _𝜇_ = _𝛼𝜌𝑓_ ¯ _𝑗_ _[𝑒]_ _[𝑗]_ [where] _[ 𝑒]_ _[𝑗]_ [is a unit vector with] _[ 𝑗]_ [th entry being]
one and other entries being zero, it holds that

_𝛼_ ∑︁ _𝜇_ [⊤] ( _𝜌_ − _𝑥_ _𝑡_ )

_𝑡_ ∉T _𝐴_



= _𝛼_ ∑︁ _𝜇_ _𝑗_ ( _𝜌_ _𝑗_ − _𝑥_ _𝑡,𝑗_ )

_𝑡_ ∉T _𝐴_

≤ _𝛼_ ( _𝑇_ −|T _𝐴_ |) _𝜇_ _𝑗_ _𝜌_ _𝑗_ − _𝛼𝜇_ _𝑗_ ( _𝑇𝜌_ _𝑗_ − _𝑥_ ¯ _𝑗_ )


≤− _𝛼_ |T _𝐴_ | _𝜇_ _𝑗_ _𝜌_ _𝑗_ + _𝛼𝜇_ _𝑗_ _𝑥_ ¯ _𝑗_

≤−|T _𝐴_ | _𝑓_ [¯] + _𝛼_ _𝑓,_ [¯]


where the first inequality holds by (18), and the last inequality holds by the choice of _𝜇_ .
Substituting (19) into (17), we get the bound as



(19)



_𝑂𝑃𝑇_ ( _𝑦_ ) − _𝛼𝑅_ _𝑇_ _[𝐷𝑀𝐷]_ ( _𝑦_ ) ≤ _𝛼_ _𝑓_ [¯] + _[𝛼𝐺]_ [2] _[𝜂][𝑇]_



(20)
_𝜂_ _[𝑉]_ _[ℎ]_ [(] _[𝜇, 𝜇]_ [1] [)] _[,]_




_[𝜂]_

+ _[𝛼]_
2 _𝜎_



where _𝛼_ = sup _𝑚_ ∈[ _𝑀_ ] _𝑥𝜌_ ¯ _𝑚𝑚_ [, and] _[ 𝜇]_ [=] [ 0 if] [ M] _[𝐴]_ [=][ ∅] [. Otherwise,] _[ 𝜇]_ [=] _𝛼𝜌𝑓_ ¯ _𝑗_ _[𝑒]_ _[𝑗]_ _[, 𝑗]_ [=][ arg min] _[𝑚]_ _[𝑉]_ _[ℎ]_ [(] _𝛼𝜌𝑓_ ¯ _𝑚_ _[𝑒]_ _[𝑚]_ _[, 𝜇]_ [1] [)] _[,𝑚]_ [∈]
M _𝐴_ }. Thus, we complete the proof. 

**B** **PROOF OF THEOREM 3.2**

**Lemma B.1.** _If a fixed budget_ _𝐵_ [(] _[𝑖]_ [)] = 2 _[𝑖]_ [−][1] _𝑇_ [∗] _𝜌_ + Ω _𝑖_ _where_ Ω _𝑖_ = min{ _𝐵_ _𝑇_ _𝑖_ −1 +1 −( _𝑇_ −( 2 _[𝑖]_ [−][1] −
1 ) _𝑇_ [∗] ) _𝜌,_ 2 _[𝑖]_ [−][2] _𝑇_ [∗] _𝜌_ max ⊙ _𝛽_ } _where_ _𝜌_ max = _𝐵_ max / _𝑇_ _is assigned to each frame_ _𝑖,_ 1 ≤ _𝑖_ ≤ _𝐾_ _with_ 2 _[𝑖]_ [−][1] _𝑇_ [∗]


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


4:28 Jianyi Yang, et al.


𝑩 𝒎𝒂 ~~𝒙~~










|𝒎𝒂𝒙<br>= 𝑻𝝆<br>𝑩𝟏<br>∗𝝆|Col2|
|---|---|
|𝒎𝒂~~𝒙~~<br>= 𝑻𝝆<br>𝑩𝟏<br>∗𝝆||
|𝒎𝒂~~𝒙~~<br>= 𝑻𝝆<br>𝑩𝟏<br>∗𝝆||
|𝒎𝒂~~𝒙~~<br>= 𝑻𝝆<br>𝑩𝟏<br>∗𝝆||
|𝒎𝒂~~𝒙~~<br>= 𝑻𝝆<br>𝑩𝟏<br>∗𝝆||
|𝒎𝒂~~𝒙~~<br>= 𝑻𝝆<br>𝑩𝟏<br>∗𝝆||
|𝒎𝒂~~𝒙~~<br>= 𝑻𝝆<br>𝑩𝟏<br>∗𝝆||
|𝒎𝒂~~𝒙~~<br>= 𝑻𝝆<br>𝑩𝟏<br>∗𝝆||



𝟎 𝑻 [∗] 𝟑𝑻 [∗] **7** 𝑻 [∗]


Fig. 2. An example of budget assignment with _𝑇_ = 7 _𝑇_ [∗] . Colored rectangles indicate the amount of remained budget and white rectangles are the spaces in the storage. Dark blue rectangles indicate permanent
budgets 2 _[𝑖]_ [−][1] _𝑇_ [∗] _𝜌_ for the current frame. Light blue rectangles indicate permanent budgets for the future
frames ( _𝑇_ −(2 [(] _[𝑖]_ [)] − 1) _𝑇_ [∗] ) _𝜌_ . Green rectangles indicate the budget accumulation min{ _𝐵_ _𝑇_ _𝑖_ −1 +1 −( _𝑇_ −(2 _[𝑖]_ [−][1] −
1) _𝑇_ [∗] ) _𝜌,_ 2 _[𝑖]_ [−][2] _𝑇_ [∗] _𝜌_ max ⊙ _𝛽_ }.


_rounds, the additive budget_ Ω _𝑖_ _is greater or equal to equivalent additive budget_ Ω [ˆ] _𝑖_ _,_ 1 ≤ _𝑖_ ≤ _𝐾_ − 1
_which is expressed as_


Ωˆ 1 = 0 (21a)

Ωˆ 2 = min{ _𝑇𝜌_ max − _𝑇𝜌, 𝐸_ min [′] [}] (21b)

ˆ
Ω _𝑖_ = min{ _𝑇𝜌_ max − 2 _[𝑖]_ [−][3] _𝑇_ [∗] _𝜌_ max ⊙ _𝛽_ −( _𝑇_ −(2 _[𝑖]_ [−][2] − 1) _𝑇_ [∗] ) _𝜌,_ 2 _[𝑖]_ [−][2] _𝐸_ min [′] [}] _[,]_ [ 3][ ≤] _[𝑖]_ [≤] _[𝐾]_ (21c)


_where 𝐸_ [′]
min [=][ min][{] _[𝐸]_ [min] _[,𝑇]_ [∗] _[𝜌]_ [max] [ ⊙] _[𝛽]_ [}] _[.]_


Proof. We prove that the equivalent additive budget Ω [ˆ] _𝑖_ does not exceed the true additive budget
Ω _𝑖_ for any frame _𝑖_ .
For the first frame, it is obvious that Ω [ˆ] 1 ≤ Ω 1 = 0 holds. For the second frame, we discuss the
value of Ω 2 in the following cases.
Firstly, if for a resource _𝑚_ ∈[ _𝑀_ ], _𝐵_ _𝑇_ [∗] +1 _,𝑚_ −( _𝑇_ − _𝑇_ [∗] ) _𝜌_ _𝑚_ ≤ _𝑇_ [∗] _𝛽_ _𝑚_ _𝜌_ max _,𝑚_, the additive budget Ω 2 _,𝑚_
is _𝐵_ _𝑇_ [∗] +1 _,𝑚_ −( _𝑇_ − _𝑇_ [∗] ) _𝜌_ _𝑚_, and it comprises the replenishment in the first frame [�] _[𝑇]_ _𝑡_ = [1] 1 _[𝐸]_ _[𝑡,𝑚]_ [and the]
unconsumed budget in the first frame _𝐵_ _𝑚_ [1] [−] [�] _[𝑇]_ _𝑡_ = [1] 1 _[𝑥]_ _[𝑡,𝑚]_ [. We can bound the replenishment in the first]
frame as


_𝑇_ 1
∑︁ _𝐸_ _𝑡,𝑚_ ≥ min{ _𝐵_ max _,𝑚_ − _𝑇𝜌_ _𝑚_ _, 𝐸_ min _,𝑚_ } ≥ min{ _𝐵_ max _,𝑚_ − _𝑇𝜌, 𝐸_ min [′] _,𝑚_ [}][ =][ ˆ][Ω] [2] _[,𝑚]_ _[.]_ (22)

_𝑡_ =1


The reason is that if the truly replenished budget of resource _𝑚_ at each round of the first frame is
not constrained by _𝐵_ max _,𝑚_, i.e. _𝐸_ _𝑡,𝑚_ = _𝐸_ [ˆ] _𝑡,𝑚_ _,_ ∀ _𝑡_ ∈[ 1 _,𝑇_ 1 ], we have [�] _[𝑇]_ _𝑡_ = [1] 1 _[𝐸]_ _[𝑡,𝑚]_ [=][ �] _[𝑇]_ _𝑡_ = [1] 1 _[𝐸]_ [ˆ] _[𝑡,𝑚]_ [≥] _[𝐸]_ [min] _[,𝑚]_ [≥]
_𝐸_ min [′] _,𝑚_ [. Otherwise, we must have] [ �] _[𝑇]_ _𝑡_ = [1] 1 _[𝐸]_ _[𝑡,𝑚]_ [≥] _[𝐵]_ [max] _[,𝑚]_ [−] _[𝑇𝜌]_ _[𝑚]_ [since] _[ 𝐵]_ [max] _[,𝑚]_ [−] _[𝑇𝜌]_ _[𝑚]_ [is the minimum]
replenished budget such that the replenishment is constrained by the budget cap _𝐵_ max _,𝑚_ . Therefore
for the first case, we always have for the resource _𝑚_, Ω [ˆ] 2 _,𝑚_ ≤ [�] _[𝑇]_ _𝑡_ = [1] 1 _[𝐸]_ _[𝑡,𝑚]_ [≤] [Ω] [2] _[,𝑚]_ [.]


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


Online Allocation with Replenishable Budgets: Worst Case and Beyond 4:29


For the second case when _𝐵_ _𝑇_ [∗] +1 _,𝑚_ −( _𝑇_ − _𝑇_ [∗] ) _𝜌_ _𝑚_ _> 𝑇_ [∗] _𝛽_ _𝑚_ _𝜌_ max _,𝑚_ for resource _𝑚_, we have Ω 2 _,𝑚_ =
_𝑇_ [∗] _𝛽_ _𝑚_ _𝜌_ max _,𝑚_ . Thus, we still have Ω [ˆ] 2 _,𝑚_ ≤ _𝐸_ min [′] _,𝑚_ [≤] _[𝑇]_ [∗] _[𝛽]_ _[𝑚]_ _[𝜌]_ [max] _[,𝑚]_ [=][ Ω] [2] _[,𝑚]_ [.]
Since the inequality holds for all the resources _𝑚_, we have Ω [ˆ] 2 ≤ Ω 2 .
For the _𝑖_ th (3 ≤ _𝑖_ ≤ _𝐾_ ) frame, we discuss for the value of Ω _𝑖_ in the following cases.
Firstly, if for a resource _𝑚_, _𝐵_ _𝑇_ _𝑖_ −1 +1 _,𝑚_ −( _𝑇_ −( 2 _[𝑖]_ [−][1] − 1 ) _𝑇_ [∗] ) _𝜌_ _𝑚_ ≤ 2 _[𝑖]_ [−][2] _𝑇_ [∗] _𝛽_ _𝑚_ _𝜌_ max _,𝑚_, then the additive
budget Ω _𝑖,𝑚_ includes the replenishment in the ( _𝑖_ − 1 ) th frame [�] _[𝑇]_ _𝑡_ = _[𝑖]_ [−] _𝑇_ [1] _𝑖_ −2 +1 _[𝐸]_ _[𝑡,𝑚]_ [, the unconsumed]

assigned budget in the ( _𝑖_ − 1 ) th frame _𝐵_ _𝑚_ _[𝑖]_ [−][1] [−][�] _[𝑇]_ _𝑡_ = _[𝑖]_ [−] _𝑇_ [1] _𝑖_ −2 +1 _[𝑥]_ _[𝑡,𝑚]_ [, and the possibly saved budget] [ [] _[𝐵]_ _[𝑇]_ _[𝑖]_ [−][2] [+][1] _[,𝑚]_ [−]
( _𝑇_ −( 2 _[𝑖]_ [−][2] − 1 ) _𝑇_ [∗] ) _𝜌_ _𝑚_ − 2 _[𝑖]_ [−][3] _𝑇_ [∗] _𝛽_ _𝑚_ _𝜌_ max _,𝑚_ ] [+] at the beginning of ( _𝑖_ − 1 ) th frame. The truly replenished
budget in the ( _𝑖_ − 1)th frame can be bounded as


_𝑇_ _𝑖_ −1
∑︁ _𝐸_ _𝑡,𝑚_ ≥ min{ _𝐵_ max _,𝑚_ − _𝐵_ _𝑇_ _𝑖_ −2 +1 _,𝑚_ _,_ 2 _[𝑖]_ [−][2] _𝐸_ min [′] _,𝑚_ [}] _[.]_ (23)

_𝑡_ = _𝑇_ _𝑖_ −2 +1


The reason is that if the replenishment at each round of the ( _𝑖_ − 1 ) th frame is not constrained by
_𝐵_ max _,𝑚_, i.e. _𝐸_ _𝑡,𝑚_ = _𝐸_ [ˆ] _𝑡,𝑚_ _,_ ∀ _𝑡_ ∈[ _𝑇_ _𝑖_ −2 + 1 _,𝑇_ _𝑖_ −1 ], we have [�] _[𝑇]_ _𝑡_ = _[𝑖]_ [−] _𝑇_ [1] _𝑖_ −2 +1 _[𝐸]_ _[𝑡,𝑚]_ [=][ �] _[𝑇]_ _𝑡_ = _[𝑖]_ [−] _𝑇_ [1] _𝑖_ −2 +1 _[𝐸]_ [ˆ] _[𝑡,𝑚]_ [≥] [2] _[𝑖]_ [−][2] _[𝐸]_ [min] _[,𝑚]_ [≥]

2 _[𝑖]_ [−][2] _𝐸_ min [′] _,𝑚_ [. Otherwise, we must have] [ �] _[𝑇]_ _𝑡_ = _[𝑖]_ [−] _𝑇_ [1] _𝑖_ −2 +1 _[𝐸]_ _[𝑡,𝑚]_ [≥] _[𝐵]_ [max] _[,𝑚]_ [−] _[𝐵]_ _[𝑇]_ _[𝑖]_ [−][2] [+][1] _[,𝑚]_ [since] _[ 𝐵]_ [max] _[,𝑚]_ [−] _[𝐵]_ _[𝑇]_ _[𝑖]_ [−][2] [+][1] _[,𝑚]_ [is]
the minimum replenished budget such that the replenishment is constrained by the budget cap
_𝐵_ max _,𝑚_ .
If it holds at the beginning of the ( _𝑖_ − 1 ) th frame that _𝐵_ _𝑇_ _𝑖_ −2 +1 _,𝑚_ ≤( _𝑇_ −( 2 _[𝑖]_ [−][2] − 1 ) _𝑇_ [∗] ) _𝜌_ _𝑚_ +
2 _[𝑖]_ [−][3] _𝑇_ [∗] _𝛽_ _𝑚_ _𝜌_ max _,𝑚_, we further have



Ω _𝑖,𝑚_ ≥



_𝑇_ _𝑖_ −1
∑︁ _𝐸_ _𝑡,𝑚_ ≥ min{ _𝐵_ max _,𝑚_ − 2 _[𝑖]_ [−][3] _𝑇_ [∗] _𝛽_ _𝑚_ _𝜌_ max _,𝑚_ −( _𝑇_ −(2 _[𝑖]_ [−][2] − 1) _𝑇_ [∗] ) _𝜌_ _𝑚_ _,_ 2 _[𝑖]_ [−][2] _𝐸_ min [′] _,𝑚_ [}][ =][ ˆ][Ω] _[𝑖,𝑚]_ _[.]_

_𝑡_ = _𝑇_ _𝑖_ −2 +1



(24)
Otherwise, [ _𝐵_ _𝑇_ _𝑖_ −2 +1 _,𝑚_ −( _𝑇_ −( 2 _[𝑖]_ [−][2] − 1 ) _𝑇_ [∗] ) _𝜌_ _𝑚_ − 2 _[𝑖]_ [−][3] _𝑇_ [∗] _𝛽_ _𝑚_ _𝜌_ max _,𝑚_ ] [+] is positive and is included in Ω _𝑖,𝑚_ .
Under such a case, we have

ˆ
Ω _𝑖,𝑚_ = min{( _𝑇_ − 2 _[𝑖]_ [−][3] _𝑇_ [∗] _𝛽_ _𝑚_ ) _𝜌_ max _,𝑚_ −( _𝑇_ −(2 _[𝑖]_ [−][2] − 1) _𝑇_ [∗] ) _𝜌_ _𝑚_ _,_ 2 _[𝑖]_ [−][2] _𝐸_ min [′] _,𝑚_ [}]

≤ min{ _𝐵_ max _,𝑚_ − _𝐵_ _𝑇_ _𝑖_ −2 +1 _,𝑚_ _,_ 2 _[𝑖]_ [−][2] _𝐸_ min [′] _,𝑚_ [} +] _[ 𝐵]_ _[𝑇]_ _𝑖_ −2 [+][1] _[,𝑚]_ [−(] _[𝑇]_ [−(][2] _[𝑖]_ [−][2] [ −] [1][)] _[𝑇]_ [∗] [)] _[𝜌]_ _[𝑚]_ [−] [2] _[𝑖]_ [−][3] _[𝑇]_ [∗] _[𝛽]_ _[𝑚]_ _[𝜌]_ [max] _[,𝑚]_



≤



_𝑇_ _𝑖_ −1
∑︁ _𝐸_ _𝑡,𝑚_ + _𝐵_ _𝑇_ _𝑖_ −2 +1 _,𝑚_ −( _𝑇_ −(2 _[𝑖]_ [−][2] − 1) _𝑇_ [∗] ) _𝜌_ _𝑚_ − 2 _[𝑖]_ [−][3] _𝑇_ [∗] _𝛽_ _𝑚_ _𝜌_ max _,𝑚_ ≤ Ω _𝑖,𝑚_ _,_

_𝑡_ = _𝑇_ _𝑖_ −2 +1



(25)


where the first inequality holds because min{ _𝐴_ + _𝐵,𝐶_ } ≤ min{ _𝐴,𝐶_ } + _𝐵_ for _𝐴, 𝐵,𝐶_ ≥ 0, the second
inequality holds by (23), and the last inequality holds since [�] _[𝑇]_ _𝑡_ = _[𝑖]_ [−] _𝑇_ [1] _𝑖_ −2 +1 _[𝐸]_ _[𝑡,𝑚]_ [and] [ [] _[𝐵]_ _[𝑇]_ _[𝑖]_ [−][2] [+][1] _[,𝑚]_ [−(] _[𝑇]_ [−]
(2 _[𝑖]_ [−][2] − 1) _𝑇_ [∗] ) _𝜌_ _𝑚_ − 2 _[𝑖]_ [−][3] _𝑇_ [∗] _𝛽_ _𝑚_ _𝜌_ max _,𝑚_ ] [+] are both included in Ω _𝑖,𝑚_ .
Secondly, if _𝐵_ _𝑇_ _𝑖_ −1 +1 _,𝑚_ −( _𝑇_ −( 2 _[𝑖]_ [−][1] − 1 ) _𝑇_ [∗] ) _𝜌_ _𝑚_ _>_ 2 _[𝑖]_ [−][2] _𝑇_ [∗] _𝛽_ _𝑚_ _𝜌_ max _,𝑚_, the additive budget Ω _𝑖,𝑚_ =
2 _[𝑖]_ [−][2] _𝑇_ [∗] _𝛽_ _𝑚_ _𝜌_ max _,𝑚_, and we have Ω [ˆ] _𝑖,𝑚_ ≤ 2 _[𝑖]_ [−][2] _𝐸_ min [′] _,𝑚_ [≤] [2] _[𝑖]_ [−][2] _[𝑇]_ [∗] _[𝛽]_ _[𝑚]_ _[𝜌]_ [max] _[,𝑚]_ [=][ Ω] _[𝑖,𝑚]_ [.]
Since the inequality holds for all the resources _𝑚_, we have Ω [ˆ] _𝑖_ ≤ Ω _𝑖_ for 3 ≤ _𝑖_ ≤ _𝐾_ .  

**Proof of Theorem 3.2**



Proof. Since dual mirror descent is applied to each frame, using similar techniques as the proof
of Theorem 3.1, we can prove that within each frame _𝑖,𝑖_ ∈[ _𝐾_ ], given the choice of _𝜂_ and _𝜇_, it holds
that
_𝑇_ _𝑖_ _𝑉_ _ℎ_ ( _𝜇, 𝜇_ 1 )(2 _[𝑖]_ [−][1] _𝑇_ [∗] )
∑︁ _𝑓_ _𝑡_ ( _𝑥_ _𝑡_ [∗] [) −] _[𝛼]_ _[𝑖]_ _[𝑓]_ _[𝑡]_ [(] _[𝑥]_ _[𝑡]_ [) ≤] _[𝛼]_ _[𝑖]_ _[𝑓]_ [¯] [+] _[ 𝛼]_ _[𝑖]_ [(][ ¯] _[𝜌]_ [(] _[𝑖]_ [)] [ + ∥] _[𝑥]_ [¯][∥] [∞] [)] √︂ _,_ (26)



∑︁ _𝑓_ _𝑡_ ( _𝑥_ _𝑡_ [∗] [) −] _[𝛼]_ _[𝑖]_ _[𝑓]_ _[𝑡]_ [(] _[𝑥]_ _[𝑡]_ [) ≤] _[𝛼]_ _[𝑖]_ _[𝑓]_ [¯] [+] _[ 𝛼]_ _[𝑖]_ [(][ ¯] _[𝜌]_ [(] _[𝑖]_ [)] [ + ∥] _[𝑥]_ [¯][∥] [∞] [)]

_𝑡_ = _𝑇_ _𝑖_ −1



√︂



_𝑉_ _ℎ_ ( _𝜇, 𝜇_ 1 )(2 _[𝑖]_ [−][1] _𝑇_ [∗] )



_,_ (26)
2 _𝜎_



Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


4:30 Jianyi Yang, et al.


where _𝑥_ _𝑡_ [∗] [is the offline-optimal solution for the whole episode with length] _[ 𝑇]_ [,] _[ 𝛼]_ _[𝑖]_ [=][ sup] _𝑚_ ∈[ _𝑀_ ] _𝑥_ ¯ _𝑚_
_𝜌_ _𝑚_ [(] _[𝑖]_ [)] [,]

and ¯ _𝜌_ [(] _[𝑖]_ [)] = sup _𝑚_ ∈[ _𝑀_ ] _𝜌_ _𝑚_ [(] _[𝑖]_ [)] [.]

To use the doubling trick, we need to bound _𝜌_ [(] _[𝑖]_ [)] = 2 _[𝑖]_ _𝐵_ [−][(][1] _[𝑖]_ _𝑇_ [)] [∗] [. By Lemma][ B.1][, we have] _[ 𝜌]_ [1] [ =] _[ 𝜌]_ [,]




[∗] 2 _𝑇_ _[𝜌]_ [+] ~~[∗]~~ [Ω] _[𝑖]_ ≥ 2 _𝑇_ [∗] _𝜌_ +min{ _𝑇_ 2 _𝜌𝑇_ max ~~[∗]~~ − _𝑇_ _𝜌,𝐸_ min [′] [}] = _𝜌_ + min{ _[𝑇]_ _[𝜌]_ [max] 2 _𝑇_ ~~[∗]~~ [−] _[𝑇]_ _[𝜌]_



2 [⊙] _[𝛽]_ _,_ _[𝐸]_ 2 _𝑇_ [min] ~~[∗]~~



_𝜌_ [2] = [2] _[𝑇]_ [∗] _[𝜌]_ [+] ~~[∗]~~ [Ω] _[𝑖]_




[max] 2 _𝑇_ ~~[∗]~~ [−] _[𝑇]_ _[𝜌]_ _,_ _[𝜌]_ [max] 2 [⊙] _[𝛽]_



_𝜌_ = 2 _𝑇_ ~~[∗]~~ _[𝑖]_ ≥ 2 _𝑇_ max ~~[∗]~~ min = _𝜌_ + min{ [max] 2 _𝑇_ ~~[∗]~~ [−] _,_ [max] 2 _,_ 2 _𝑇_ [min] ~~[∗]~~ [}] [, and for 3] [ ≤] _[𝑖]_ [≤] _[𝐾]_ [, we]

have




[1] _[𝑇]_ [∗] _[𝜌]_ [+][ Ω] _[𝑖]_

≥ [2] _[𝑖]_ [−][1] _[𝑇]_ [∗] _[𝜌]_ [+][ ˆ][Ω] _[𝑖]_
2 _[𝑖]_ [−][1] _𝑇_ [∗] 2 _[𝑖]_ [−][1] _𝑇_ [∗]



_𝜌_ [(] _[𝑖]_ [)] = _𝐵_ [(] _[𝑖]_ [)] /(2 _[𝑖]_ [−][1] _𝑇_ [∗] ) = [2] _[𝑖]_ [−][1] _[𝑇]_ [−][∗] _[𝜌]_ [+][ Ω] _[𝑖]_



2 _[𝑖]_ [−][1] _𝑇_ [∗]



� _𝑇𝜌_ max − 2 _[𝑖]_ [−][3] _𝑇_ [∗] _𝜌_ max ⊙ _𝛽_ −( _𝑇_ −(2 _[𝑖]_ [−][2] − 1) _𝑇_ [∗] ) _𝜌,_ 2 _[𝑖]_ [−][2] _𝐸_ min [′] �
= _𝜌_ + [min]

2 _[𝑖]_ [−][1] _𝑇_ [∗]



(27)



1
= _𝜌_ + min
� 2 _[𝑖]_ [−][1]



_𝑇_ _𝜌_ max
� _𝑇_ [∗]




[+] _[𝑇]_ [∗]

_𝜌_ + _[𝜌]_
_𝑇_ [∗] � 2




[ ⊙] _[𝛽]_

_,_ _[𝐸]_ [min]
2 2 _𝑇_ [∗]



2 _𝑇_ [∗]



_,_
�



_𝜌_ max − _[𝑇]_ [+] _[𝑇]_ [∗]

_𝑇_ [∗] _𝑇_ [∗]




_[𝜌]_

2 [−] _[𝜌]_ [max] 4 [ ⊙] _[𝛽]_



4 [ ⊙] _[𝛽]_ _,_ _[𝜌]_ [max] 2 [ ⊙] _[𝛽]_



where the first inequality holds since Ω _𝑖_ ≥ Ω [ˆ] _𝑖_, and the last equality holds since _𝐸_ min [′] [=][ min][{] _[𝐸]_ [min] _[,]_



_𝑇_ [∗] _𝜌_ max ⊙ _𝛽_ } . If it holds for a resource _𝑚_ that _𝐵_ max _,𝑚_ _<_ ( _𝑇_ + _𝑇_ [∗] ) _𝜌_ _𝑚_, we have 2 _[𝑖]_ 1 [−][1] � _𝑇_ _𝜌𝑇_ max ~~[∗]~~ _,𝑚_




[+] _[𝑇]_ [∗]

+
_𝑇_ ~~[∗]~~ _[𝜌]_ _[𝑚]_ �



max _,𝑚_ − _[𝑇]_ [+] _[𝑇]_ [∗]

_𝑇_ ~~[∗]~~ _𝑇_ ~~[∗]~~




_[𝜌]_ _[𝑚]_

2 [−] _[𝛽𝜌]_ [max] 4 _[,][𝑚]_



_𝑚_

2 [−] _[𝛽]_ _[𝑚]_ _[𝜌]_ 4 [max] _[,][𝑚]_




[−] [+] _[𝜌]_ _[𝑚]_ + _[𝜌]_ _[𝑚]_

4 _𝑇_ ~~[∗]~~ 2



_𝜌_ 2 _𝑚_ [−] _[𝑚]_ _[𝜌]_ 4 [max] _[,][𝑚]_ ≥ _[𝜌]_ [max] _[,][𝑚]_ [−] 4 _𝑇_ ~~[∗]~~ [+] _[𝜌]_ _[𝑚]_ + _[𝜌]_ 2 _[𝑚]_ [−] [max] 4 _[,][𝑚]_ . By optimally choosing _𝛽_ _𝑚_ = 3 _𝑇𝑇_ ~~[∗]~~ [−] _[𝑇]_ 3 [−] _𝑇_ _[𝑇]_ ~~[∗]~~ _𝜌_ max _𝜌_ _𝑚,𝑚_ [, we]

have



4 _[,][𝑚]_ . By optimally choosing _𝛽_ _𝑚_ = 3 _𝑇𝑇_ ~~[∗]~~ [−] _[𝑇]_ 3 [−] _𝑇_ _[𝑇]_ ~~[∗]~~ [∗]



_𝜌_ _𝑚_



4 [max] _[,][𝑚]_ ≥ _[𝑇]_ _[𝜌]_ [max] _[,][𝑚]_ [−] 4 _𝑇_ [(] _[𝑇]_ ~~[∗]~~ [+] _[𝑇]_ [∗] [)] _[𝜌]_ _[𝑚]_



_𝑇_ _𝜌_ max _,𝑚_ − ( _𝑇_ + _𝑇_ ∗ ) _𝜌_ _𝑚_
_𝜌_ _𝑚_ [(] _[𝑖]_ [)] [≥] _[𝜌]_ _𝑚_ [+][ min]
� 4 _𝑇_ [∗]




_[𝑚]_

2 [−] _[𝛽]_ _[𝑚]_ _[𝜌]_ 4 [max] _[,𝑚]_




[max] _[,𝑚]_ _,_ _[𝐸]_ [min] _[,𝑚]_

2 2 _𝑇_ [∗]



2 _𝑇_ [∗]



�



− + _𝜌_ _𝑚_

+ _[𝜌]_ _[𝑚]_
4 _𝑇_ [∗] 2




[max] _[,𝑚]_

4 _,_ _[𝛽]_ _[𝑚]_ _[𝜌]_ 2 [max] _[,𝑚]_



_𝑇_ _𝜌_ max _,𝑚_
= _𝜌_ _𝑚_ + min
� 6 _𝑇_ [∗]



max _,𝑚_ − [(] _[𝑇]_ [−] _[𝑇]_ [∗] [)] _[𝜌]_ _[𝑚]_

6 _𝑇_ [∗] 6 _𝑇_ [∗]




_[𝑇]_ [∗] [)] _[𝜌]_ _[𝑚]_ _,_ _[𝐸]_ [min] _[,𝑚]_

6 _𝑇_ [∗] 2 _𝑇_ [∗]



(28)

_._
�



2 _𝑇_ [∗]



If it holds for a resource _𝑚_ that _𝐵_ max _,𝑚_ ≥( _𝑇_ + _𝑇_ [∗] ) _𝜌_ _𝑚_, we have 2 _[𝑖]_ 1 [−][1] � _𝑇_ _𝜌𝑇_ max ~~[∗]~~ _,𝑚_




[+] _[𝑇]_ [∗]

+ _[𝜌]_ _[𝑚]_
_𝑇_ ~~[∗]~~ _[𝜌]_ _[𝑚]_ � 2



max _,𝑚_ − _[𝑇]_ [+] _[𝑇]_ [∗]

_𝑇_ ~~[∗]~~ _𝑇_ ~~[∗]~~



2 [−]



4 max _,𝑚_ ≥ 2 _[𝐾]_ 1 [−][1] � _𝑇_ _𝜌𝑇_ max ~~[∗]~~ _,𝑚_




[+] _[𝑇]_ [∗]

+ _[𝜌]_ _[𝑚]_
_𝑇_ ~~[∗]~~ _[𝜌]_ _[𝑚]_ � 2




_[𝑚]_

2 [−] _[𝛽]_ _[𝑚]_ _[𝜌]_ 4 [max] _[,][𝑚]_



_𝛽_ _𝑚_ _𝜌_ max _,𝑚_



max _,𝑚_ − _[𝑇]_ [+] _[𝑇]_ [∗]

_𝑇_ ~~[∗]~~ _𝑇_ ~~[∗]~~




[−] [+] _[𝜌]_ _[𝑚]_ + _[𝜌]_ _[𝑚]_

_𝑇_ + _𝑇_ ~~[∗]~~ 2




_[𝑚]_

2 [−] _[𝛽]_ _[𝑚]_ _[𝜌]_ 4 [max] _[,][𝑚]_



4 [max] _[,][𝑚]_ ≥ _[𝑇]_ _[𝜌]_ [max] _[,][𝑚]_ _𝑇_ [−] + [(] _𝑇_ _[𝑇]_ ~~[∗]~~ [+] _[𝑇]_ [∗] [)] _[𝜌]_ _[𝑚]_



4 [max] _[,][𝑚]_ given that



_𝑇_ ≥(2 _[𝐾]_ [−][1] − 1) _𝑇_ [∗] . By optimally choosing _𝛽_ _𝑚_ = 3( _𝑇_ 4+ _𝑇𝑇_ ~~[∗]~~ ) [−] 3 _𝜌_ 2 max _𝜌_ _𝑚,𝑚_ [, we have]



_𝑇_ _𝜌_ max _,𝑚_ − ( _𝑇_ + _𝑇_ ∗ ) _𝜌_ _𝑚_
_𝜌_ _𝑚_ [(] _[𝑖]_ [)] [≥] _[𝜌]_ _𝑚_ [+][ min]
� _𝑇_ + _𝑇_ [∗]




_[𝑚]_

2 [−] _[𝛽]_ _[𝑚]_ _[𝜌]_ 4 [max] _[,𝑚]_




[max] _[,𝑚]_ _,_ _[𝐸]_ [min] _[,𝑚]_

2 2 _𝑇_ [∗]



2 _𝑇_ [∗]



�



− + _𝜌_ _𝑚_

+ _[𝜌]_ _[𝑚]_
_𝑇_ + _𝑇_ [∗] 2




[max] _[,𝑚]_

4 _,_ _[𝛽]_ _[𝑚]_ _[𝜌]_ 2 [max] _[,𝑚]_



2 _𝑇_ _𝜌_ max _,𝑚_
= _𝜌_ _𝑚_ + min
� 3( _𝑇_ + _𝑇_ [∗]




_[𝑚]_

3 _[, 𝐸]_ 2 [min] _𝑇_ [∗] _[,𝑚]_



(29)

_._
�



_𝜌_ max _,𝑚_

3( _𝑇_ + _𝑇_ [∗] ) [−] _[𝜌]_ 3 _[𝑚]_



2 _𝑇_ [∗]



Therefore, we can bound _𝜌_ _𝑚_ [(] _[𝑖]_ [)] [as] _[ 𝜌]_ _𝑚_ [(] _[𝑖]_ [)] [≥] _[𝜌]_ _𝑚_ [+] [min] � 23 _𝑇_ ( _𝑇𝜌_ max + _𝑇_ ~~[∗]~~ _,𝑚_ )




_[𝑚]_

3 _[,]_ _[ 𝐸]_ [min] 2 _𝑇_ ~~[∗]~~ _[,][𝑚]_



_𝜌_ max _,𝑚_

3( _𝑇_ + _𝑇_ ~~[∗]~~ ) [−] _[𝜌]_ 3 _[𝑚]_




[min] 2 _𝑇_ ~~[∗]~~ _[,][𝑚]_ � when _𝐵_ max _,𝑚_ ≥( _𝑇_ + _𝑇_ [∗] ) _𝜌_ _𝑚_



and _𝜌_ _𝑚_ [(] _[𝑖]_ [)] ≥ _𝜌_ _𝑚_ + min � _𝑇_ _𝜌_ 6 max _𝑇_ ~~[∗]~~ _,𝑚_



max _,𝑚_ − [(] _[𝑇]_ [−] _[𝑇]_ [∗] [)] _[𝜌]_ _[𝑚]_

6 _𝑇_ ~~[∗]~~ 6 _𝑇_ ~~[∗]~~




[min] 2 _𝑇_ ~~[∗]~~ _[,][𝑚]_ � when _𝐵_ max _,𝑚_ _<_ ( _𝑇_ + _𝑇_ [∗] ) _𝜌_ _𝑚_ . We define Δ _𝜌_ _𝑚_ =




_[𝑇]_ [∗] [)] _[𝜌]_ _[𝑚]_

6 _𝑇_ ~~[∗]~~ _,_ _[𝐸]_ [min] 2 _𝑇_ ~~[∗]~~ _[,][𝑚]_




[min] _[,][𝑚]_

2 _𝑇_ ~~[∗]~~ �



min{ [2] _[𝑇]_ _[𝜌]_ [max] ~~[∗]~~ _[,][𝑚]_




_[𝑚]_

3 _[,]_ _[ 𝐸]_ [min] 2 _𝑇_ ~~[∗]~~ _[,][𝑚]_



max _,𝑚_ − [(] _[𝑇]_ [−] _[𝑇]_ [∗] [)] _[𝜌]_ _[𝑚]_

6 _𝑇_ ~~[∗]~~ 6 _𝑇_ ~~[∗]~~




_[𝑇]_ [∗] [)] _[𝜌]_ _[𝑚]_

6 _𝑇_ ~~[∗]~~ _,_ _[𝐸]_ [min] 2 _𝑇_ ~~[∗]~~ _[,][𝑚]_




_[𝜌]_ [max] _[,][𝑚]_

3( _𝑇_ + _𝑇_ ~~[∗]~~ ) [−] _[𝜌]_ 3 _[𝑚]_



_𝑇_ _𝜌_ max _,𝑚_

[min] _[,][𝑚]_

2 _𝑇_ ~~[∗]~~ [}] [ when] _[ 𝐵]_ [max] _[,𝑚]_ [≥(] _[𝑇]_ [+] _[𝑇]_ [∗] [)] _[𝜌]_ _[𝑚]_ [and] [ Δ] _[𝜌]_ _[𝑚]_ [=][ min] � 6 _𝑇_ ~~[∗]~~



when _𝐵_ max _,𝑚_ _<_ ( _𝑇_ + _𝑇_ [∗] ) _𝜌_ _𝑚_ . Thus, we have _𝜌_ _𝑚_ [(] _[𝑖]_ [)] [≥] _[𝜌]_ _𝑚_ [+][ Δ] _[𝜌]_ _𝑚_ [.]
Also, we can get the upper bound of _𝜌_ [(] _[𝑖]_ [)] for _𝑖_ ∈[ 2 _, 𝐾_ ] as _𝜌_ [(] _[𝑖]_ [)] ≤ [2] _[𝑖]_ [−][1] _[𝑇]_ [∗] _[𝜌]_ [+][2] _[𝑖]_ _[𝑖]_ [−][−][1][2] _[𝑇]_ [∗][∗] _[𝜌]_ [max] [⊙] _[𝛽]_



2 _,_




[2] [−] _[𝑇]_ [∗] _[𝜌]_ [max] [⊙] _[𝛽]_

2 _[𝑖]_ [−][1] _𝑇_ [∗] = _𝜌_ + _[𝜌]_ [max] 2 [⊙] _[𝛽]_



where the inequality holds because _𝛽_ ¯ Ω _𝑖_ ≤ 2 _[𝑖]_ [−][2] _𝑇_ [∗] ( _𝛽_ ⊙ _𝜌_ max ) . Thus we have ¯ _𝜌_ [(] _[𝑖]_ [)] = sup _𝑚_ ∈[ _𝑀_ ] _𝜌_ _𝑚_ [(] _[𝑖]_ [)] [≤] _[𝜌]_ [¯][+]
2 _[𝜌]_ [¯] [max] _[,]_ [ where] [ ¯] _[𝜌]_ [max] [ =][ max] _[𝑚]_ _[𝜌]_ [max] _[,𝑚]_ [,] [ ¯] _[𝛽]_ [=][ max] _[𝑚]_ _[𝛽]_ _[𝑚]_ [. When] _[ 𝐵]_ [max] _[,𝑚]_ [≥(] _[𝑇]_ [+] _[𝑇]_ [∗] [)] _[𝜌]_ _[𝑚]_ [, the optimal] _[ 𝜌]_ _[𝑚]_ [≤] [4] 3

as _𝑇_ →∞. When _𝐵_ max _,𝑚_ _<_ ( _𝑇_ + _𝑇_ [∗] ) _𝜌_ _𝑚_, the optimal _𝜌_ _𝑚_ ≤ [2] 3 [as] _[ 𝑇]_ [→∞] [since] _𝑇_ + _𝑇𝑇_ ~~[∗]~~ _[<]_ _𝜌_ max _𝜌_ _𝑚,𝑚_ [≤] [1.]


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


Online Allocation with Replenishable Budgets: Worst Case and Beyond 4:31


Define ˆ _𝛼_ = min _𝑚_ ∈[ _𝑀_ ] _𝜌_ _𝑚_ _𝑥_ +¯ _𝑚_ Δ _𝜌_ _𝑚_ [. By summing up frames with the lower and upper bounds of] _[ 𝜌]_ [(] _[𝑖]_ [)] [,]
we get



_𝑇_ _𝑖_
∑ _𝑓_ _𝑡_ ( _𝑥_ _𝑡_ [∗] [) −] _[𝛼]_ _[𝑖]_ _[𝑓]_ _[𝑡]_ [(] _[𝑥]_ _[𝑡]_ [)]

_𝑡_ = _𝑇_ _𝑖_ −1



_𝑇_
∑︁ _𝑓_ _𝑡_ ( _𝑥_ _𝑡_ [∗] [) −] _[𝛼𝑓]_ [ˆ] _[𝑡]_ [(] _[𝑥]_ _[𝑡]_ [) ≤]

_𝑡_ =1



3 _𝑇_ [∗]
∑︁ _𝑓_ _𝑡_ ( _𝑥_ _𝑡_ [∗] [) −] _[𝛼𝑓]_ [ˆ] _[𝑡]_ [(] _[𝑥]_ _[𝑡]_ [) +]

_𝑡_ =1



_𝐾_
∑︁

_𝑖_ =3



_𝑇_ _𝑖_
∑



~~√~~



_𝑉_ _ℎ_ ( _𝜇, 𝜇_ 1 )(2 _[𝑖]_ [−][1] _𝑇_ [∗] )


2 _𝜎_



(30)



≤ 3 _𝑓𝑇_ [¯] [∗] +



_𝐾_ ¯

_𝛽_

∑︁ _𝛼_ _𝑖_ _𝑓_ [¯] + _𝛼_ _𝑖_ ( ¯ _𝜌_ + 2 _[𝜌]_ [¯] [max] [ + ∥] _[𝑥]_ [¯][∥] [∞] [)]

_𝑖_ =3



_𝐾_
∑︁



_𝛽_ ¯
≤ 3 _𝑓𝑇_ [¯] [∗] + ˆ _𝛼𝐾_ _𝑓_ [¯] + ˆ _𝛼_ ( ¯ _𝜌_ + 2 _[𝜌]_ [¯] [max] [ + ∥] _[𝑥]_ [¯][∥] [∞] [)]


_𝛽_ ¯
≤ 3 _𝑓𝑇_ [¯] [∗] + ˆ _𝛼𝐾_ _𝑓_ [¯] + ˆ _𝛼_ ( ¯ _𝜌_ + 2 _[𝜌]_ [¯] [max] [ + ∥] _[𝑥]_ [¯][∥] [∞] [)]



~~√~~

~~√~~



_𝑉_ _ℎ_ ( _𝜇, 𝜇_ 1 )

(1 + √
2 _𝜎_



_𝑉_ _ℎ_ ( _𝜇, 𝜇_ 1 )


2 _𝜎_



_𝐾_
∑︁

_𝑖_ =3



√︁(2 _[𝑖]_ [−][1] _𝑇_ [∗] )



2)√ _𝑇,_



where the second inequality holds by (26) and the third inequality holds due to the fact that ˆ _𝛼_ ≥ _𝛼_ _𝑖_
for any _𝑖_ ∈[3 _, 𝐾_ ].
Since _𝐾_ = �log 2 ( _𝑇_ / _𝑇_ [∗] )� = _𝑂_ (log( _𝑇_ )), it holds for any sequence _𝑦_ that



1
lim
_𝑇_ →∞ _𝑇_



_𝑇_
∑︁ _𝑓_ _𝑡_ ( _𝑥_ _𝑡_ [∗] [) −] _[𝛼𝑓]_ [ˆ] _[𝑡]_ [(] _[𝑥]_ _[𝑡]_ [) ≤] [0] _[,]_ (31)

_𝑡_ =1




[1] ˆ _𝜌_ _𝑚_ +¯Δ _𝜌_ _𝑚_

_𝛼_ [=][ min] _[𝑚]_ [∈[] _[𝑀]_ []] _𝑥_



indicating an asymptotic competitive ratio of _𝐶𝑅_ [OACP+] = [1] ˆ



_𝑥_ ¯ _𝑚_ . 


**C** **PROOF OF THEOREM 4.1**


Proof. To prove the wost-case robustness of LA-OACP, we need to prove that there exists at
least one feasible action in each round. We prove by induction that ˇ _𝑥_ _𝑡_ = min{ _𝑥_ _𝑡_ [†] _[, 𝐵]_ _[𝑡]_ [+] _[ 𝐸]_ _[𝑡]_ [}] [ is always]
feasible for constraint (8).
When _𝑡_ = 1, _𝑥_ _𝑡_ [†] [is obviously a feasible solution of] [ (][8][)] [. Let] _[ 𝐹]_ _[𝑡]_ [=][ �] _𝜏_ _[𝑡]_ =1 _[𝑓]_ _[𝜏]_ [(] _[𝑥]_ _[𝜏]_ [)] [ for any] _[ 𝑡]_ [∈[] _[𝑇]_ []] [.]
Assume that at round _𝑡_ − 1, _𝐹_ _𝑡_ −1 − Δ( _𝑥_ _𝑡_ −1 ) + _𝑅_ ≥ _𝜆𝐹_ _𝑡_ [†] −1 [. At round] _[ 𝑡]_ [, we have]


_𝐹_ _𝑡_ − Δ( _𝑥_ _𝑡_ ) + _𝑅_ − _𝜆𝐹_ _𝑡_ [†]
= _𝐹_ _𝑡_ −1 − _𝜆𝐹_ _𝑡_ [†] −1 [−] [Δ][(] _[𝑥]_ _[𝑡]_ [) +] _[ 𝑅]_ [+] _[ 𝑓]_ _[𝑡]_ [(] _[𝑥]_ _[𝑡]_ [) −] _[𝜆𝑓]_ _[𝑡]_ [(] _[𝑥]_ _𝑡_ [†] [)]



≥(Δ( _𝑥_ _𝑡_ −1 ) − Δ( _𝑥_ _𝑡_ )) + _𝑓_ _𝑡_ ( _𝑥_ _𝑡_ ) − _𝜆𝑓_ _𝑡_ ( _𝑥_ _𝑡_ [†] [)]



(32)



= _𝜆𝐿_



_𝑀_
∑︁ | _𝐵_ _𝑚,𝑡_ [†] [−] _[𝐵]_ _[𝑚,𝑡]_ [|] [+] [ −|] _[𝐵]_ _𝑚,𝑡_ [†] +1 [−] _[𝐵]_ _[𝑚,𝑡]_ [+][1] [|] [+] + _𝑓_ _𝑡_ ( _𝑥_ _𝑡_ ) − _𝜆𝑓_ _𝑡_ ( _𝑥_ _𝑡_ [†] [)] _[,]_
� _𝑚_ =1 �



where _𝐵_ _𝑚,𝑡_ +1 = _𝐵_ _𝑚,𝑡_ + _𝐸_ _𝑚,𝑡_ − _𝑥_ _𝑚,𝑡_ and _𝐵_ _𝑚,𝑡_ [†] +1 [=] _[ 𝐵]_ _𝑚,𝑡_ [†] [+] _[ 𝐸]_ _𝑚,𝑡_ [†] [−] _[𝑥]_ _𝑚,𝑡_ [†] [by the budget dynamics.]
Next, we prove _𝑥_ _𝑡_ = ˇ _𝑥_ _𝑡_ is always a feasible solution for constraint (8) . If _𝑥_ _𝑡_ = ˇ _𝑥_ _𝑡_, we have
_𝐵_ _𝑡_ +1 = _𝐵_ _𝑡_ + _𝐸_ _𝑡_ − _𝑥_ ˇ _𝑡_ . If _𝐵_ _𝑚,𝑡_ + _𝐸_ _𝑚,𝑡_ ≥ _𝑥_ _𝑚,𝑡_ [†] [holds for] _[ 𝑚]_ [, then ˇ] _[𝑥]_ _[𝑚,𝑡]_ [=] _[ 𝑥]_ _𝑚,𝑡_ [†] [and we have]


| _𝐵_ _𝑚,𝑡_ [†] +1 [−] _[𝐵]_ _[𝑚,𝑡]_ [+][1] [|] [+] [ =][ |] _[𝐵]_ _𝑚,𝑡_ [†] [+] _[ 𝐸]_ _𝑚,𝑡_ [†] [−] _[𝐵]_ _[𝑚,𝑡]_ [−] _[𝐸]_ _[𝑚,𝑡]_ [|] [+]



= | min{ _𝐵_ _𝑚,𝑡_ [†] [+][ ˆ] _[𝐸]_ _[𝑚,𝑡]_ _[, 𝐵]_ [max] [} −] [min][{] _[𝐵]_ _[𝑚,𝑡]_ [+][ ˆ] _[𝐸]_ _[𝑚,𝑡]_ _[, 𝐵]_ [max] [}|] [+]

≤| _𝐵_ _𝑚,𝑡_ [†] [−] _[𝐵]_ _[𝑚,𝑡]_ [|] [+] _[,]_



(33)



Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


4:32 Jianyi Yang, et al.


where the last inequality holds by 1-Lipschitz of the function min{· _, 𝐵_ max } . On the other hand, if
_𝐵_ _𝑚,𝑡_ + _𝐸_ _𝑚,𝑡_ _< 𝑥_ _𝑚,𝑡_ [†] [holds for] _[ 𝑚]_ [, then ˇ] _[𝑥]_ _[𝑚,𝑡]_ [=] _[ 𝐵]_ _[𝑚,𝑡]_ [+] _[ 𝐸]_ _[𝑡]_ [holds for] _[ 𝑚]_ [. Thus]


| _𝐵_ _𝑚,𝑡_ [†] [−] _[𝐵]_ _[𝑚,𝑡]_ [|] [+] [ −|] _[𝐵]_ _𝑚,𝑡_ [†] +1 [−] _[𝐵]_ _[𝑚,𝑡]_ [+][1] [|] [+]



=( _𝐵_ _𝑚,𝑡_ [†] [−] _[𝐵]_ _[𝑚,𝑡]_ [) −|] _[𝐵]_ _𝑚,𝑡_ [†] [+] _[ 𝐸]_ _𝑚,𝑡_ [†] [−] _[𝑥]_ _𝑚,𝑡_ [†] [−] _[𝐵]_ _[𝑚,𝑡]_ [+][1] [|] [+]

= − _𝐵_ _𝑚,𝑡_ − _𝐸_ _𝑚,𝑡_ [†] [+] _[ 𝑥]_ _𝑚,𝑡_ [†]
≥ _𝑥_ [†]
_𝑚,𝑡_ [−] _[𝑥]_ [ˇ] _[𝑚,𝑡]_ _[,]_



(34)



where the first equality holds because min{ _𝐵_ _𝑚,𝑡_ + _𝐸_ [ˆ] _𝑚,𝑡_ _, 𝐵_ max } = _𝐵_ _𝑚,𝑡_ + _𝐸_ _𝑚,𝑡_ _< 𝑥_ _𝑚,𝑡_ [†] [≤] _[𝐵]_ _𝑚,𝑡_ [†] [+] _[ 𝐸]_ _𝑚,𝑡_ [†] [=]
min{ _𝐵_ _𝑚,𝑡_ [†] [+][ ˆ] _[𝐸]_ _[𝑚,𝑡]_ _[, 𝐵]_ [max] [}] [, so] _[ 𝐵]_ _[𝑚,𝑡]_ [≤] _[𝐵]_ _𝑚,𝑡_ [†] [, the second equality holds because] _[ 𝐵]_ _[𝑚,𝑡]_ [+][1] [ =] _[ 𝐵]_ _[𝑚,𝑡]_ [+] _[𝐸]_ _[𝑚,𝑡]_ [−] _[𝑥]_ [ˇ] _[𝑚,𝑡]_ [=]
0, and the inequality holds because _𝐸_ _𝑚,𝑡_ ≥ _𝐸_ _𝑚,𝑡_ [†] [given] _[ 𝐵]_ _[𝑚,𝑡]_ [≤] _[𝐵]_ _𝑚,𝑡_ [†] [. Thus we have for any] _[ 𝑚]_ [∈[] _[𝑀]_ []] [,]



≥ _𝐿_ ( _𝑥_ _𝑚,𝑡_ [†] [−] _[𝑥]_ [¯] _[𝑚,𝑡]_ [)] _[.]_ (35)


(36)



_𝐿_



_𝑀_
∑︁ | _𝐵_ _𝑚,𝑡_ [†] [−] _[𝐵]_ _[𝑚,𝑡]_ [|] [+] [ −|] _[𝐵]_ _𝑚,𝑡_ [†] +1 [−] _[𝐵]_ _[𝑚,𝑡]_ [+][1] [|] [+]
� _𝑚_ =1 �



Thus, by the Lipschiz continuity of _𝑓_, we have


_𝑓_ _𝑡_ ( _𝑥_ _𝑡_ [†] [) −] _[𝑓]_ _[𝑡]_ [(][ ˇ] _[𝑥]_ _[𝑡]_ [)]



≤


≤



_𝑀_
∑︁ _𝐿_ | _𝑥_ _𝑚,𝑡_ [†] [−] _[𝑥]_ [ˇ] _[𝑚,𝑡]_ [|]

_𝑚_ =1



_𝑀_
∑︁ _𝐿_ (| _𝐵_ _𝑚,𝑡_ [†] [−] _[𝐵]_ _[𝑚,𝑡]_ [|] [+] [ −|] _[𝐵]_ _𝑚,𝑡_ [†] +1 [−] _[𝐵]_ _[𝑚,𝑡]_ [+][1] [|] [+] [)] _[.]_

_𝑚_ =1



Continuing with (32), when _𝑥_ _𝑡_ = ˇ _𝑥_ _𝑡_, since _𝜆_ ∈[0 _,_ 1], we have


_𝐹_ _𝑡_ − Δ( _𝑥_ _𝑡_ ) + _𝑅_ − _𝜆𝐹_ _𝑡_ [†] [≥(][1][ −] _[𝜆]_ [)] _[𝑓]_ _[𝑡]_ [(][ ˇ] _[𝑥]_ _[𝑡]_ [) ≥] [0] _[.]_ (37)


Thus we prove that there always exists ˇ _𝑥_ _𝑡_ = min{ _𝑥_ _𝑡_ [†] _[, 𝐵]_ _[𝑡]_ [+] _[ 𝐸]_ _[𝑡]_ [}] [ such that] _[ 𝐹]_ _[𝑡]_ [−] [Δ][(] _[𝑥]_ _[𝑡]_ [) +] _[ 𝑅]_ [≤] _[𝜆𝐹]_ _𝑡_ [†]
holds for each round _𝑡_ . Since Δ( _𝑥_ _𝑡_ ) ≥ 0, if (8) holds for each round, we have (8) holds for the last
round, thus satisfying the worst-case utility constraint (7b). 

**D** **PROOF OF THEOREM 4.2**


Proof. The ML policy optimally trained aware of the projection for worst-case utility constraint
is the policy that optimizes the average utility that satisfies (8) for each round. Thus we bound the
average utility by bounding the average utility of the policy _𝜋_ [◦] based on the optimal unconstrained
ML policy ˜ _𝜋_ [∗] and OACP _𝜋_ [†], i.e. _𝜋_ [◦] = _𝛾𝜋_ ˜ [∗] + ( 1 − _𝛾_ ) _𝜋_ [†] . The constructed policy _𝜋_ [◦] gives the action
_𝑥_ _𝑡_ [◦] [=] _[ 𝛾][𝑥]_ [˜] _𝑡_ [∗] [+ (][1][ −] _[𝛾]_ [)] _[𝑥]_ _𝑡_ [†] [where ˜] _[𝑥]_ _𝑇_ [∗] [is the output of ML policy ˜] _[𝜋]_ [∗] [and] _[ 𝑥]_ _𝑡_ [†] [is the output of] _[ 𝜋]_ [†] [.]
We first prove that _𝑥_ _𝑡_ [◦] [is always a feasible action for the budget constraints. To show this, we]
prove by induction that the remaining budget _𝐵_ _𝑡_ [◦] [of] _[ 𝜋]_ [◦] [at each round is no less than a linear]
combination of the remaining budget _𝐵_ [˜] [∗] of ˜ _𝜋_ [∗] and the remaining budget _𝐵_ [†] of _𝜋_ [†] . At the first round,
it holds that


_𝐵_ 2 [◦] [=][ min][{] _[𝐵]_ [1] [ +][ ˆ] _[𝐸]_ [1] _[, 𝐵]_ [max] [} −] _[𝑥]_ 1 [◦]
(38)
= _𝛾𝐵_ [˜] 2 [∗] [+ (][1][ −] _[𝛾]_ [)] _[𝐵]_ 2 [†] _[.]_


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


Online Allocation with Replenishable Budgets: Worst Case and Beyond 4:33


Assume for the round _𝑡,𝑡_ _>_ 2, we have _𝐵_ _𝑡_ [◦] [≥] _[𝛾][𝐵]_ [˜] _𝑡_ [∗] [+ (][1][ −] _[𝛾]_ [)] _[𝐵]_ _𝑡_ [†] [. Then we have]


_𝐵_ _𝑡_ [◦] +1 [=][ min][{] _[𝐵]_ _𝑡_ [◦] [+][ ˆ] _[𝐸]_ _[𝑡]_ _[, 𝐵]_ [max] [} −] _[𝑥]_ _𝑡_ [◦]

≥ min{ _𝛾𝐵_ [˜] _𝑡_ [∗] [+ (][1][ −] _[𝛾]_ [)] _[𝐵]_ _𝑡_ [†] [+][ ˆ] _[𝐸]_ _[𝑡]_ _[, 𝐵]_ [max] [} −] _[𝛾][𝑥]_ [˜] _𝑡_ [∗] [−(][1][ −] _[𝛾]_ [)] _[𝑥]_ _𝑡_ [†]



≥ _𝛾_ min{ _𝐵_ [˜] _𝑡_ [∗] [+][ ˆ] _[𝐸]_ _[𝑡]_ _[, 𝐵]_ [max] [} −] _[𝑥]_ [˜] _𝑡_ [∗] + (1 − _𝛾_ ) min{ _𝐵_ _𝑡_ [†] [+][ ˆ] _[𝐸]_ _[𝑡]_ _[, 𝐵]_ [max] [} −] _[𝑥]_ _𝑡_ [†]
� � � �

= _𝛾𝐵_ [˜] _𝑡_ [∗] +1 [+ (][1][ −] _[𝛾]_ [)] _[𝐵]_ _𝑡_ [†] +1 _[,]_



(39)



where the second inequality holds because min{· _, 𝐵_ max } is a concave function. Thus, for any round
_𝑡_ ∈[ _𝑇_ ], we have _𝐵_ _𝑡_ [◦] [≥] _[𝛾][𝐵]_ [˜] _𝑡_ [∗] [+ (] [1] [ −] _[𝛾]_ [)] _[𝐵]_ _𝑡_ [†] [. Since the ML policy and] [ OACP] [ both guarantee that] [ ˜] _[𝐵]_ _𝑡_ [∗] [≥] [0]
and _𝐵_ _𝑡_ [†] [≥] [0, we have] _[ 𝐵]_ _𝑡_ [◦] [≥] [0 which means] _[ 𝑥]_ _𝑡_ [◦] [is a feasible action for budget constraints.]
Next, we need to find an _𝛾_ such that the policy _𝜋_ [◦] satisfy the robustness constraints. By the
robust algorithm design, we need to satisfy the robust constraint for each step _𝑡_ which can be
expressed as

_𝑡_ _𝑡_ _𝑀_
∑︁ _𝑓_ _𝑖_ ( _𝑥_ _𝑖_ [◦] [) ≥] _[𝜆]_ ∑︁ _𝑓_ _𝑖_ ( _𝑥_ _𝑖_ [†] [) +] _[ 𝜆𝐿]_ ∑︁ | _𝐵_ _𝑚,𝑡_ [†] +1 [−] _[𝐵]_ _𝑚,𝑡_ [◦] +1 [|] [+] [ −] _[𝑅]_ (40)



_𝑀_
∑︁



∑︁ | _𝐵_ _𝑚,𝑡_ [†] +1 [−] _[𝐵]_ _𝑚,𝑡_ [◦] +1 [|] [+] [ −] _[𝑅]_ (40)

_𝑚_ =1



_𝑓_ _𝑖_ ( _𝑥_ _𝑖_ [◦] [) ≥] _[𝜆]_

_𝑖_ =1



_𝑡_
∑︁



∑︁ _𝑓_ _𝑖_ ( _𝑥_ _𝑖_ [†] [) +] _[ 𝜆𝐿]_

_𝑖_ =1



By Lipschitz continuity of _𝑓_ _𝑡_, we have _𝑓_ _𝑖_ ( _𝑥_ _𝑖_ [†] [) ≤] _[𝑓]_ _[𝑖]_ [(] _[𝑥]_ _𝑖_ [◦] [) +] _[ 𝐿]_ [∥] _[𝑥]_ _𝑖_ [†] [−] _[𝑥]_ _𝑖_ [◦] [∥] [1] [ (We can use] _[ 𝐿]_ [1] [-norm since]
it returns the largest value among _𝐿_ _[𝑝]_ -norms ( _𝑝_ ≥ 1). ), and thus get a sufficient condition for the
robust constriant (40) as



_𝑡_
∑︁ _𝑓_ _𝑖_ ( _𝑥_ _𝑖_ [◦] [) −] _[𝑅.]_ (41)

_𝑖_ =1



_𝑀_
∑︁ | _𝐵_ _𝑚,𝑡_ [†] +1 [−] _[𝐵]_ _𝑚,𝑡_ [◦] +1 [|] [+] [ ≥(] _[𝜆]_ [−] [1][)]

_𝑚_ =1



− _𝜆𝐿_



_𝑡_
∑︁ ∥ _𝑥_ _𝑖_ [◦] [−] _[𝑥]_ _𝑖_ [†] [∥] [1] [ −] _[𝜆𝐿]_

_𝑖_ =1



By (39) and the monotonicity of ReLU operation, we have

| _𝐵_ _𝑚,𝑡_ [†] +1 [−] _[𝐵]_ _𝑚,𝑡_ [◦] +1 [|] [+] [ ≤|] _[𝐵]_ _𝑚,𝑡_ [†] +1 [−] _[𝛾][𝐵]_ [˜] _𝑚,𝑡_ [∗] +1 [−(][1][ −] _[𝛾]_ [)] _[𝐵]_ _𝑚,𝑡_ [†] +1 [|] [+] [ =] _[ 𝛾]_ [|] _[𝐵]_ _𝑚,𝑡_ [†] +1 [−] _[𝐵]_ [˜] _𝑚,𝑡_ [∗] +1 [|] [+] _[.]_ (42)


Substituting the expressions of _𝑥_ _𝑡_ [◦] [and] [ (][42][)] [ into the inequality, the sufficient condition for the robust]
constraint (40) becomes



_𝑡_
∑︁ _𝑓_ _𝑖_ ( _𝑥_ _𝑖_ [◦] [) −] _[𝑅.]_ (43)

_𝑖_ =1



_𝑀_
∑︁ | _𝐵_ _𝑚,𝑡_ [†] +1 [−] _[𝐵]_ [˜] _𝑚,𝑡_ [∗] +1 [|] [+] [ ≥(] _[𝜆]_ [−] [1][)]

_𝑚_ =1



−
_𝛾𝜆𝐿_



_𝑡_
∑︁ ∥ _𝑥_ ˜ _𝑖_ [∗] [−] _[𝑥]_ _𝑖_ [†] [∥] [1] [ −] _[𝛾𝜆𝐿]_

_𝑖_ =1



By the definition of _𝐵_ _𝑡_ [†] [and ˜] _[𝐵]_ _𝑡_ [∗] [, we have]


_𝑀_
∑︁ | _𝐵_ _𝑚,𝑡_ [†] +1 [−] _[𝐵]_ [˜] _𝑚,𝑡_ [∗] +1 [|] [+]

_𝑚_ =1



=


≤



_𝑀_
∑︁

_𝑚_ =1



_𝑀_
∑︁ | _𝐵_ _𝑚,𝑡_ [†] [−] _[𝐵]_ [˜] _𝑚,𝑡_ [∗] [|] [+] [ + |] _[𝑥]_ _𝑚,𝑡_ [†] [−] _[𝑥]_ [˜] _𝑚,𝑡_ [∗] [|] [+] [ ≤]

_𝑚_ =1



+
����min{ _𝐵_ _𝑚,𝑡_ [†] [+][ ˆ] _[𝐸]_ _[𝑚,𝑡]_ _[, 𝐵]_ [max] [} −] _[𝑥]_ _𝑚,𝑡_ [†] � − min{ _𝐵_ [˜] _𝑚,𝑡_ [∗] [+][ ˆ] _[𝐸]_ _[𝑚,𝑡]_ _[, 𝐵]_ [max] [} −] _[𝑥]_ [˜] _𝑚,𝑡_ [∗] ���



(44)



_𝑡_
∑︁

_𝑖_ =1



_𝑀_
∑︁ | _𝑥_ _𝑚,𝑡_ [†] [−] _[𝑥]_ [˜] _𝑚,𝑡_ [∗] [|] [+] [ ≤]

_𝑚_ =1



_𝑡_
∑︁ ∥ _𝑥_ _𝑡_ [†] [−] _[𝑥]_ [˜] _𝑡_ [∗] [∥] [1] _[,]_

_𝑖_ =1



where the second inequality holds by 1-Lipschitz of min{· _, 𝐵_ max }, and the second inequality holds
by iteratively applying the first inequality. Thus, the sufficient condition for the robust constraint
(40) becomes



_𝑡_
∑︁ _𝑓_ _𝑖_ ( _𝑥_ _𝑖_ [◦] [) +] _[ 𝑅.]_ (45)

_𝑖_ =1



2 _𝛾𝜆𝐿_



_𝑡_
∑︁ ∥ _𝑥_ ˜ _𝑖_ [∗] [−] _[𝑥]_ _𝑖_ [†] [∥] [1] [ ≤(][1][ −] _[𝜆]_ [)]

_𝑖_ =1



Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


4:34 Jianyi Yang, et al.


Since (1 − _𝜆_ ) [�] _𝑖_ _[𝑡]_ =1 _[𝑓]_ _[𝑖]_ [(] _[𝑥]_ _𝑖_ [◦] [) ≥] [0, if] _[ 𝛾]_ [∈[][0] _[,]_ [ 1][]][ satisfies]



�



_,_ (46)



_𝛾_ ≤ min



�



_𝑅_
1 _,_

2 _𝜆𝐿_ ~~[�]~~ _𝑖_ _[𝑡]_ =1 [∥] _[𝑥]_ [˜] _𝑖_ [∗] [−] _[𝑥]_ _𝑖_ [†] [∥] [1]



_𝑅_
1 _,_



then _𝑥_ _𝑡_ [◦] [satisfies the robust constraint (][40][) for each round] _[ 𝑡]_ [.]
Thus, by the definition of _𝜃_ = max _𝑦_ � _𝑇𝑡_ =1 [∥] _[𝑥]_ [˜] _𝑡_ [∗] [−] _[𝑥]_ _𝑡_ [†] [∥] [1] [, we further have the sufficient condition]
that ˆ _𝑥_ _𝑡_ satisfies the robust constraint is _𝛾_ ∈[0 _,_ 1] satisfies



_𝑅_
_𝛾_ ≤ min 1 _,_
� 2 _𝜆𝐿𝜃_



:= _𝛾_ _𝜆,𝑅_ _,_ (47)
�



Next, we can bound the average utility of _𝜋_ [◦] = _𝛾_ _𝜆,𝑅_ _𝜋_ ˜ [∗] + ( 1 − _𝛾_ _𝜆,𝑅_ ) _𝜋_ [†] which is also the bound of
the average utility of the proposed policy. Since the function _𝑓_ is _𝐿_ − Lipschitz continuous, then we
have


E _𝑦_ _𝐹_ _𝑇_ _[𝜋]_ [◦] [(] _[𝑦]_ [)] = E _𝑦_ _𝐹_ _𝑇_ _[𝜋]_ [˜] [∗] [(] _[𝑦]_ [)] − E _𝑦_ _𝐹_ _𝑇𝜋_ ◦ [(] _[𝑦]_ [) −] _[𝐹]_ _𝑇_ _[𝜋]_ [˜] [∗] [(] _[𝑦]_ [)]
� � � � ���� ����



�



≥ E _𝑦_ _𝐹_ _𝑇_ _[𝜋]_ [˜] [∗] [(] _[𝑦]_ [)] − _𝐿_ E _𝑦_
� �



_𝑇_
∑︁ ∥ _𝑥_ _𝑡_ [◦] [−] _[𝑥]_ [˜] _𝑡_ [∗] [∥]
� _𝑡_ =1



�



(48)



= E _𝑦_ _𝐹_ _𝑇_ _[𝜋]_ [˜] [∗] [(] _[𝑦]_ [)] − _𝐿_ (1 − _𝛾_ _𝜆,𝑅_ )E _𝑦_
� �



_𝑇_
∑︁ ∥ _𝑥_ _𝑡_ [†] [−] _[𝑥]_ [˜] _𝑡_ [∗] [∥]
� _𝑡_ =1



�



_𝑅_
= E _𝑦_ _𝐹_ _𝑇_ _[𝜋]_ [˜] [∗] [(] _[𝑦]_ [)] − _𝐿_ max{0 _,_ 1 −
� � 2 _𝜆𝐿𝜃_ [}][E] _[𝑦]_



_𝑇_
∑︁ ∥ _𝑥_ _𝑡_ [†] [−] _[𝑥]_ [˜] _𝑡_ [∗] [∥]
� _𝑡_ =1



_,_



where the inequality holds by the Lipschitz continuity of reward functions, and the second equality
holds since _𝑥_ _𝑡_ [◦] [−] _[𝑥]_ [˜] _𝑡_ [∗] [=][ (] [1] [ −] _[𝛾]_ _[𝜆,𝑅]_ [)(] _[𝑥]_ _𝑡_ [†] [−] _[𝑥]_ [˜] _𝑡_ [∗] [)] [. Since the ML policy] [ ˜] _[𝜋]_ [◦] [is optimally trained under the]

constraint (40), we have E _𝑦_ � _𝐹_ _𝑇_ [LA-OACP][(][ ˜] _[𝜋]_ [◦] [)] ( _𝑦_ )� ≥ E _𝑦_ � _𝐹_ _𝑇_ _[𝜋]_ [◦] [(] _[𝑦]_ [)] �, so we prove the average bound in our
theorem. 

Received February 2023; revised January 2024; accepted January 2024


Proc. ACM Meas. Anal. Comput. Syst., Vol. 8, No. 1, Article 4. Publication date: March 2024.


