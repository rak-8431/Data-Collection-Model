# **CloudPowerCap: Integrating Power Budget and Resource Management across a** **Virtualized Server Cluster**

Yong Fu [∗], Anne Holler [†], Chenyang Lu [∗]

∗ Computer Science and Engieering Department, Washington University in St. Louis

                  - Distributed Resource Management Team, VMware



_**Abstract**_ **—In many datacenters, server racks are highly**
**underutilized. Rack slots are left empty to keep the sum**
**of the server nameplate maximum power below the power**
**provisioned to the rack. And the servers that are placed in**
**the rack cannot make full use of available rack power. The**
**root cause of this rack underutilization is that the server**
**nameplate power is often much higher than can be reached**
**in practice. To address rack underutilization, server vendors**
**are shipping support for per-host power caps, which provide a**
**server-enforced limit on the amount of power that the server**
**can draw. Using this feature, datacenter operators can set**
**power caps on the hosts in the rack to ensure that the sum**
**of those caps does not exceed the rack’s provisioned power.**
**While this approach improves rack utilization, it burdens the**
**operator with managing the rack power budget across the**
**hosts and does not lend itself to flexible allocation of power to**
**handle workload usage spikes or to respond to changes in the**
**amount of powered-on server capacity in the rack. In this paper**
**we present CloudPowerCap, a practical and scalable solution**
**for power budget management in a virtualized environment.**
**CloudPowerCap manages the power budget for a cluster of**
**virtualized servers, dynamically adjusting the per-host power**
**caps for hosts in the cluster. We show how CloudPowerCap**
**can provide better use of power than per-host static settings,**
**while respecting virtual machine resource entitlements and**
**constraints.**


_**Keywords**_ **-power cap; resource management; virtualization;**
**cloud computing**


I. I NTRODUCTION

In many datacenters, server racks are as much as 40
percent underutilized [1]. Rack slots are intentionally left
empty to keep the sum of the servers’ nameplate power
below the power provisioned to the rack. And the servers that
are placed in the rack cannot make full use of the rack’s provisioned power. The root cause of this rack underutilization
is that a server’s peak power consumption is in practice often
significantly lower than its nameplate power [2]. This server
rack underutilization can incur substantial costs. In hosting
facilities charging a fixed price per rack, which includes
a power charge that assumes the rack’s provisioned power
is fully consumed, paying a 40 percent overhead for rack
underutilization is nontrivial. And in a private datacenter,
the amortized capital costs for the infrastructure to deliver
both the racks’ provisioned power and the cooling capacity
to handle the racks’ fully populated state comprises 18
percent of a datacenter’s total monthly costs [3]. If that



infrastructure is 40 percent underutilized, then 7 percent of
the data center’s monthly costs are wasted for this reason.
Due to the significant cost of rack underutilization, major
server vendors are now shipping support for per-host power
caps, which provide a hardware or firmware-enforced limit
on the amount of power that the server can draw [4], [5], [6].
These caps work by changing processor power states [7] or
by using processor clock throttling, which is effective since
the processor is the largest consumer of power in a server
and its activity is highly correlated with the server’s dynamic
power consumption [2], [4]. Using per-host power caps, data
center operators can set the caps on the servers in the rack
to ensure that the sum of those caps does not exceed the
rack’s provisioned power. While this approach improves rack
utilization, it burdens the operator with manually managing
the rack power budget allocated to each host in a rack. In
addition, it does not lend itself to flexible allocation of power
to handle workload spikes or to respond to the addition or
removal of a rack’s powered-on server capacity.
Many datacenters use their racked servers to run virtual
machines (VMs). Several research projects have investigated
power cap management for virtualized infrastructure [8], [9],

[10], [11], [12], [13]. While this prior work has considered
some aspects of VM Quality-of-Service (QoS) in allocating
the power budget, it has not explored operating in a coordinated fashion with a comprehensive resource management
system for virtualized infrastructure. Sophisticated cloud
resource management systems such as VMware Distributed
Resource Scheduler (DRS) support admission-controlled resource reservations, resource entitlements based fair-share
scheduling, load-balancing to maintain resource headroom
for demand bursts, and respect for constraints to handle
user’s business rules [14]. The operation of virtualized
infrastructure resource management can be compromised if
power cap budget management is not tightly coordinated
with it.


  - Host power cap changes may cause the violation
of VMs’ resource reservations, impacting end-users’
Service-Level Agreements (SLAs).

  - Host power cap changes may interfere with the delivery of VMs’ resource entitlements, impacting resource
fairness among VMs.

  - Host power cap changes may lead to imbalanced resource headroom across hosts, impacting peak perfor

mance and robustness in accommodating VM demand
bursts.


  - Power cap settings may limit the ability of the infrastructure to respect constraints, impacting infrastructure
usability.

  - For resource management systems supporting power
proportionality via powering hosts off and on along
with changing the level of VM consolidation, host
power cap settings may cause the power budget to be
inefficiently allocated to hosts, impacting the amount
of powered-on computing capacity available for a given
power budget.
This paper presents CloudPowerCap, an autonomic computing approach to power budget management in a virtualized environment. CloudPowerCap manages the power
budget for a cluster of virtualized servers, dynamically
adjusting the per-host power caps for servers in the cluster.
It allocates the power budget in close coordination with a
cloud resource management system, operating in a manner
consistent with the systems resource management constraints
and goals. To facilitate interoperability between power cap
and resource management, CloudPowerCap maps a servers
power cap to its CPU capacity and coordinate with the
resource management system through well defined interfaces
and protocols. The integration of power cap and resource
management results in the following novel capabilities in
cloud management.

  - **Constraint satisfaction via power cap reallocation:**
Dynamic power cap reallocation enhances the systems
capability to satisfy VM constraints, including resource
reservations and business rules.


  - **Power-cap-based entitlement balancing:** Power cap
redistribution provides an efficient mechanism to
achieve entitlement balancing among servers to provide
fairness in terms of robustness to accommodate demand
fluctuation. Power-cap- based entitlement balancing can
reduce or eliminate the need for moving VMs for
load balancing, reducing the associated VM migration
overhead.


  - **Power cap redistribution for power management:**
CloudPowerCap can redistribute power caps among
servers to handle server power-off/on state changes
caused by dynamic power management. Power cap
redistribution reallocates the power budget freed up by
powered-off hosts, while reclaiming budget to power-on
those hosts when needed.

We have implemented and integrated CloudPowerCap with
VMware Distributed Resource Scheduler (DRS). Evaluation
based on an industrial cloud simulator demonstrated the efficacy of integrated power budget and resource management
in virtualized servers clusters.


II. M OTIVATION

In this section, we motivate the problem CloudPowerCap
is intended to solve. We first describe the power model



mapping a host’s power cap to its CPU capacity, which
enables CloudPowerCap to integrate power cap management
with resource management in a coordinated fashion. We next
discuss some trade-offs in managing a rack power budget.
After a brief introduction of the resource management model,
we then provide several examples of the value of combining dynamic rack power budget management with a cloud
resource management system.


_A. CloudPowerCap Power Model_

The power model adopted by CloudPowerCap maps the
power cap of the host to the CPU capacity of the host,
which is in turn managed by a resource management system
directly. A host’s power consumption _P_ _consumed_ is commonly
estimated by its CPU utilization _U_ and the idle _P_ _idle_ and peak
_P_ _peak_ power consumption of the host via a linear function,
which is validated by real-world workloads in previous
measurements and analysis [15], [2],
_P_ _consumed_ = _P_ _idle_ + ( _P_ _peak_ − _P_ _idle_ ) _U_ . (1)
The power _P_ _idle_ represents the power consumption of the
host when the CPU is idle. _P_ _idle_ intentionally includes the
power consumption of the non-CPU components, such as
spinning disk, since in enterprise datacenter shared storage
is usually employed and their power draw does not vary
significantly with utilization. The power _P_ _peak_ represents the
power consumption of the host when the CPU is 100%
utilized at its maximum CPU capacity _C_ _peak_, with the
CPU utilization _U_ expressed as a fraction of the maximum
capacity.
We note that the power estimate _P_ _consumed_ is an upperbound if a host power management technology such as
dynamic voltage and frequency scaling (DVFS) is used.
DVFS can deliver a percentage of maximum CPU capacity
at a lower power consumption, e.g., DVFS could deliver the
equivalent of 50 percent utilization of a 2 GHz maximum
capacity processor at lower power consumption by running
the processor at 1 GHz with 100 percent utilization. Computing _P_ _consumed_ as an upper bound is desirable for the resource
management use case, to ensure sufficient power budget for

worst case.
For a host power cap _P_ _cap_ set below _P_ _peak_, Equation (1)
can be used to solve for the lower-bound of the CPU capacity
_C_ _capped_ reachable at that power cap, i.e., the host’s effective
CPU capacity limit which we refer to as its _power-capped_
_capacity_ . In this case, we rewrite Equation (1) as:
_P_ _cap_ = _P_ _idle_ + ( _P_ _peak_ − _P_ _idle_ )( _C_ _capped_ / _C_ _peak_ ). (2)
and then solve for _C_ _capped_ as:
_C_ _capped_ = _C_ _peak_ ( _P_ _cap_ − _P_ _idle_ )/( _P_ _peak_ − _P_ _idle_ ). (3)


_B. Managing a Rack Power Budget_

To illustrate some trade-offs in managing a rack power
budget, we consider the case of a rack with a budget of 8
KWatt, to be populated by a set of servers. Each server has
34.8 GHz CPU capacity comprising 12 CPUs, each running
at 2.9 GHz, along with the other parameters shown in Table I.


**CPU** **Memory** **Nameplate** **Peak** **Idle**


34.8 GHz 96 GB 400 W 320 W 160 W


**Table I: The configuration of the server in the rack.**
Given the power model presented in the previous section
and the servers in Table I, the rack’s 8 KWatt power
budget can accommodate various deployments including
those shown in Table II. Based on the 400 Watts nameplate
power, only 20 servers can be placed in the rack. Instead
setting each server’s power cap to its peak attainable power
draw of 320 Watts allows 25 percent more servers to be
placed in the rack. This choice maximizes the amount of
CPU capacity available for the rack power budget, since it
best amortizes the overhead of the servers’ powered-on idle
power consumption. However, if memory may sometimes
become the more constrained resource, the memory made
available by placing additional servers in the rack may
be critical. Setting each server’s power cap to (say) 250
Watts allows 32 hosts to be placed in the rack, significantly
increasing the memory available for the given power budget.
Note that the additional hosts may also be desirable in use
cases in which a constraint on the number of powered-on
VMs per host has been set to limit the workload impact of
a single host failure.
By dynamically managing the host power cap values,
CloudPowerCap allows the kinds of trade-offs between CPU
and memory capacity illustrated in Table II to be made at
runtime according to the VMs’ needs.


**Power** **CPU** **Memory**
**Cap(W)** **[Count]**

**Capa(GHz)** **Ratio** **Size(GB)** **Ratio**


400 20 696 1.00 1920 1.00

320 25 870 1.25 2400 1.25

285 28 761 1.09 2688 1.40

250 32 626 0.90 3072 1.60


**Table II: Server deployments in a rack with 8 KWatt**
**power budget with different power caps**


_C. Resource Management Model_

The comprehensive resource management system with
which CloudPowerCap is designed to interoperate computes
each VM’s entitled resources and handles the ongoing location of VMs on hosts so that the VMs’ entitlements can

be delivered while respecting constraints, providing resource
headroom for demand bursts, and optionally reducing power
consumption.
CloudPowerCap interoperates with support for the following kinds of resource controls, used to express allocation in
terms of _guaranteed service-rate_ and/or _relative importance_
(assuming a mapping between service level and delivered
resources).

  - **Reservation:** A reservation specifies the minimum
amount of CPU or memory resources guaranteed to a



VM, even if the cluster is over-committed. This control
is expressed in absolute units (e.g., MHz or MB).

  - **Limit:** A limit specifies the upper bound of CPU or
memory resources allocated to a VM, even if the cluster
is under-committed. This control is also expressed in
absolute units.


  - **Shares:** Shares specify _relative importance_ and represent weights of resource allocation used if there is
resource contention.

Each VM’s CPU and memory resource entitlement is
computed according to its configuration and resource control
settings, along with an estimate of its CPU and memory
resource _demand_, a metric expressed in absolute units that
estimates the amount of CPU and memory the VM would
use to satisfy its workload if there were no contention.
To clarify the CPU _entitlement_ model, a VM’s entitlement
indicates the amount of CPU capacity the VM deserves to be
given by the hypervisor over time in a shared environment
(assuming homogeneous hosts in the cluster). To illustrate, if
a server has an CPU capacity of 4 GHz, it can (for example)
accomodate 2 VMs, each with an entitlement of 2 GHz.
CloudPowerCap interoperates with the following kinds of
operations to manage the ongoing location of VMs.

  - **VM Placement:** VM placement involves initial placement of VMs for power-on and relocation of VMs for
constraint correction to respect user-defined business
rules. During initial placement, hypervisor hosts are
selected to accomodate powering-on VMs. User-defined
business rules restrict VMs’ locations on physical hosts.

  - **Entitlement** **Balancing:** Entitlement balancing responds to entitlement imbalance by migrating VMs
between hosts to avoid potential bottlenecks and ensure
fairness on performance.

  - **Distributed Power Management:** To optionally reduce
power consumption, the VMs distributed across hosts
may be consolidated on a subset of the hosts, with
the vacated hosts powered-off. Powered-off hosts can
subsequently be powered back on to handle workload
increases.

A number of cloud resource management systems, including
VMware Distributed Resource Scheduler (DRS), Microsoft
System Center, and Xenserver [16] provide such functionality, with proposals to include load balancing and power
management in OpenStack as well [17], [18].


_D. Powercap Distribution Examples_

We use several scenarios to illustrate how CloudPowerCap
can redistribute host power caps to support cloud resource
management, including enabling VM migration to correct
constraint violations, providing spare resource headroom for
robustness in handling bursts, and avoiding migrations during entitlement balancing. In these scenarios, we assume a
simple example of a cluster with two hosts. Each host has an
uncapped capacity of 2x3GHz (two CPUs, each with a 3GHz


capacity) with a corresponding peak power consumption of
600W (values chosen for ease of presentation).
**Enforcing constraints:** Host power caps should be redistributed when VMs are placed initially or relocated, if
necessary to allow constraints to be respected or constraint
violations to be corrected. For example, a cloud resource
management system would move VM(s) from a host violating affinity constraints to a target host with sufficient
capacity. However, in the case of static power cap management, this VM movement may not be feasible because
of a mismatch between the VM reservations and the host

capacity. As shown in Figure **??**, host A and B have the
same power cap of 480 W, which corresponds to a powercapped capacity of 4.8 GHz. Host A runs two VMs, VM
1 with reservation 2.4 GHz and VM 2 with reservation 1.2

GHz. And host B runs only one 3 GHz reservation VM.
When VM 2 needs to be colocated with VM 3 due to a new
VM-VM affinity rule between the two VMs, no target host
in the cluster has sufficient power-capped capacity to respect
their combined reservations. However, if CloudPowerCap
redistributes the power caps of host A and B as 3.6 GHz and
6 GHz respectively, then VM 2 can successfully be moved by
the cloud resource management system to host B to resolve
the rule violation in the cluster. Note that host A’s capacity
cannot be reduced below 3.6 GHz until VM 1’s migration to
host B is complete or else the reservations on host A would
be violated.
**Enhancing robustness to demand bursts:** Even when
VM moves do not require changes in the host power caps,
redistributing the power caps can still benefit the robustness
of the hosts to handling VM demand bursts. For example,
as shown in Figure **??**, suppose as in the previous example
that VM 1 needs to move from host A to host B because of

a rule. In this case, a cloud resource management system
can move VM 1 to host B while respecting the VMs’
reservations. However, after the migration of VM 1, the
_headroom_ between the power capped capacity and VMs’
reservations is only 0.6 GHz on host B, compared with 2.4
GHz on host A. Hence, host B can only accommodate as
high as a 15% workload burst without hitting the power cap
while host A can accommodate 100%, that is, host B is more
likely to introduce a performance bottleneck than host A. To
handle this imbalance of robustness between the two hosts,
CloudPowerCap can redistribute the power caps of host A
and B as 3.6 GHz and 6 GHz respectively. Now both hosts
have essentially the same robustness in term of _headroom_
to accommodate workload bursts.
**Reduce overhead of VM migration:** Before entitlement
balancing, power caps should be redistributed to reduce the
need for VM migrations. Load balancing of the resources to
which the VMs on a host are entitled is a core component of
cloud resource management since it can avoid performance
bottlenecks and improve system-wide throughput. However,
some recommendations to migrate VMs for load balancing
among hosts are unnecessary, given that power caps can be



redistributed to _balance_ workload, as shown in Fig **??** . In this
example, the VM on Host A has an entitlement of 1.8 GHz
while the VMs on host B have a total entitlement of 3.6 GHz.

The difference in entitlements between host A and B are high
enough to trigger entitlement balancing, in which VM 3 is
moved from host B to host A. After entitlement balancing,
host A and B have entitlements of 3 GHz and 2.4 GHz

respectively, that is, the workloads of both hosts are more
balanced. However, VM migration has an overhead cost
and latency related to copying the VM’s CPU context and
in-memory state between the hosts involved [19], whereas
changing a host power cap involves issuing a simple baseboard management system command which completes in
less than one millisecond [4]. CloudPowerCap can perform
the cheaper action of redistributing the power caps of hosts A
and B, increasing host B’s power capped capacity to 6 GHz
after decreasing host A’s power capped capacity to 3.6 GHz,
which also results in more balanced entitlements for host A

and B. In general, the redistribution of power caps before
entitlement balancing, called _powercap based entitlement_
_balancing_, can reduce or eliminate the overhead associated
with VM migration for load balancing, while introducing no
compromise in the ability of the hosts involved to satisfy the
VMs’ resource entitlements. We note that the goal of entitlement balancing is not _absolute_ balance of workload among
hosts, which may not be possible or even worthwhile given
VM demand variability, but rather reducing the imbalance
of hosts’ entitlements below a predefined threshold [14].
**Adapting to host power on/off:** Power caps should
be redistributed when cloud resource management powers
on/off host(s) to improve cluster efficiency. A cloud resource management system detects when there is ongoing
under-utilization of cluster host resources leading to _power-_
_inefficiency_ due to the high host idle power consumption, and
it consolidates workloads onto fewer hosts and powers the
excess hosts off. In the example shown in Figure **??**, host
B can be powered off after VM 2 is migrated to host A.
However, after host B is powered-off, it does not consume
power and hence does not need its power cap. And the
utilization of host A is increased due to migrated VM 2,
which impacts the capacity _headroom_ of host A. Power cap
redistribution after powering off host B can increase the
power cap of host A to 6 GHz, allowing the _headroom_ of
host A to increase to 3 GHz and hence increase system
robustness and reduce the likelihood of resource throttling.
Similarly, powercap redistribution can improve robustness
when resource management powers on hosts.
On the other hand, if there are _overloaded_ hosts in the
cluster, cloud resource management powers on stand-by
hosts to avoid performance bottlenecks as seen in Figure **??** .
Due to dynamic power cap management, active hosts can
fully utilize the cluster power cap for robustness. So a host
to be powered-on may not have enough power cap to run
VMs migrated to it with suitable robustness. CloudPowerCap
can handle this issue by redistributing the power cap among


the active hosts and the host exiting standby appropriately.
For example, as shown in Figure **??**, host B is powered
on because of the high utilization of host A, and can only
acquire 3.6 GHz power-capped capacity due to the limit of
the cluster power budget. If VM 2 migrates to the host B
to offload the heavy usage of host A, the _headroom_ of the
host B will only be 1.2 GHz, contrasting to the _headroom_
of host A, which is 3.6 GHz. However, after power cap
redistribution, the power caps of host A and B can be
assigned to 4.8 GHz respectively, balancing the robustness
of both hosts.


III. C LOUD P OWER C AP D ESIGN
In this section, we first present the design principles of
CloudPowerCap. We then give an overview of the operation
of CloudPowerCap.


_A. CloudPowerCap Design Priciples_

CloudPowerCap is designed to provide power budget
management to existing resource management systems, in
such a way as to support and reinforce such systems’
design and operation. Such resource management systems
are designed to satisfy VMs’ resource entitlements subject to
a set of constraints, while providing balanced headroom for
demand increases and, optionally, reduced power consumption. CloudPowerCap improves the operation of resource
management systems, via power cap allocation targeted to
their operation.
Existing resource management systems typically involve
nontrivial complexity. Fundamentally reimplementing them
to handle hosts of varying capacity due to power caps would
be difficult and the benefit of doing so is unclear, given the
coarse-grained scales at which cloud resource management
systems operate. In CloudPowerCap, we take the practical
approach of introducing power budget management as a
separate manager that coordinates with an existing resource
management system such that the existing system works on
hosts of _fixed_ capacity, with specific points at which that
capacity may be modified by CloudPowerCap in accordance
with the existing system’s operational phase. Our approach
therefore enhances modularity by separating power cap and
resource management, while coordinating them effectively
through well defined interfaces and protocols, as described
below.
CloudPowerCap is designed to work with a cloud resource
management system with the attributes described in Section II-C. Since the aim of CloudPowerCap is to enforce
the cluster power budget while dynamically managing hosts’
power caps by closely coordinating with the cloud resource
management system, CloudPowerCap consists of three components, as shown in Figure 1, corresponding to the three
major functions of the cloud resource management system.
The three components, corresponding to main components in
DRS, execute step by step and work on two-way interaction
with components in DRS.








|Col1|DRS CloudPowerCap|Col3|Col4|Col5|
|---|---|---|---|---|
||||||
||Constraints Correction||Powercap Allocation||
||||||
||Entitlement Balancing||Powercap-based<br>Entitlement Balancing||
||||||
||Dynamic Power<br>Management||Powercap<br>Redistribution||
||||||



Workflow Interaction


**Figure 1: Structure and two-way interaction of Cloud-**
**PowerCap working with DRS and DPM.**

**Powercap Allocation:** During the powercap allocation
phase, potential resource management constraint correction
moves may require redistribution of host power caps. Because CloudPowerCap can redistribute the host power caps,
the cloud resource management system is able to correct
more constraint violations than would be possible with
statically-set host power caps.
**Powercap-based Entitlement Balancing:** If the resource
management system detects entitlement imbalance over the
user-set threshold, powercap based entitlement balancing
first tries to reduce the imbalance, by redistributing power
caps without actually migrating VMs between hosts. This is
valuable because redistributing power caps, which takes less
than 1 millisecond [4], is cheaper than VM live migration in
terms of overhead. VM live migration engenders CPU and
memory overhead on both the source and target hosts to send
the VM’s virtual device state, to update its external device
connections, to copy its memory one or more times to the
target host while tracing the memory to detect any writes
requiring recopy, and to make the final switchover [20].
While the migration cost may be transparent to the VMs if
there is sufficient host headroom, reducing or avoiding the
cost when possible increases efficiency. Powercap Balancing
may not be able to fully address imbalance due to inherent
physical host capacity limits. If powercap balancing cannot
reduce the imbalance below the imbalance threshold, the
resource management entitlement balancing can address the
remaining imbalance by VM migration.
**Powercap Redistribution:** If the resource management
system powers on a host to match a change in workload
demands or other requirements, CloudPowerCap performs
a two-pass power cap redistribution. First it attempts to
re-allocate sufficient power cap for that host to power-on.
If that is successful and if the system selects the host in
question after its power-on evaluation, then CloudPowerCap
redistributes the cluster power cap across the updated hosts,
to address any unfairness in the resulting power cap distribution. Similarly, if the system powers off a host, its powercap
can be redistributed fairly to the remaining hosts after the
host power-off operation.


IV. C LOUD P OWER C AP I MPLEMENTATION

We implemented CloudPowerCap to work with the
VMware Distributed Resource Scheduler (DRS) [21] along
with its optional Distributed Power Management (DPM) [22]
feature, though as we noted in Section II-C, CloudPowerCap
could also complement some other distributed resource
management systems for virtualization environments. In this
section, we first present an overview of DRS and then
detail the design of each CloudPowerCap component and
its interaction with its corresponding DRS component.


_A. DRS Overview_

VMware DRS performs resource management for a cluster of ESX hypervisor hosts. It implements the features
outlined in Section II-C. By default, DRS is invoked every
five minutes. It evaluates the state of the cluster and considers recommendations to improve that state by executing
those recommendations in a what-if mode on an internal

representation of the cluster. At the end of each invocation,
DRS issues zero or more recommendations for execution on

the actual cluster.
At the beginning of each DRS invocation, DRS runs a
phase to generate recommendations to correct any cluster
constraint violations by migrating VMs between hosts. Examples of such corrections include evacuating hosts that the
user has requested to enter maintenance or standby mode
and ensuring VMs respect user-defined affinity and antiaffinity business rules. Constraint correction aims to create a
_constraint compliant snapshot_ of the cluster for further DRS
processing.
DRS next performs entitlement balancing. DRS employs
_normalized entitlement_ as the load metric of each host.
Denoted by _N_ _h_, _normalized entitlement_ is defined as the sum
of the per-VM entitlements _E_ _i_ for each VM running on the
host _h_, divided by the capacity of the host, _C_ _h_, i.e., _N_ _h_ = [∑] _C_ _[E]_ _h_ _[i]_ [.]

DRS’s entitlement balancing algorithm uses a greedy hillclimbing technique with the aim of minimizing the overall
cluster entitlement imbalance (i.e., the standard deviation
of the hosts’ normalized entitlements). DRS chooses as
each successive move the one that reduces imbalance most,
subject to a risk-cost-benefit filter on the move. The riskcost-benefit filter considers workload stability risk and VM
migration cost versus the increased balance benefit given the
last 60 minutes of VM demand history. The move-selection
step repeats until either the load imbalance is below a userset threshold, no beneficial moves remain, or the number of
moves generated in the current pass hits a configurable limit
based on an estimate of the number of moves that can be
executed in five minutes.
DRS then optionally runs DPM, which opportunistically
saves power by dynamically right-sizing cluster capacity
to match recent workload demand, while respecting the
cluster constraints and resource controls. DPM recommends

evacuating and powering off host(s) if the cluster contains
sufficient spare resources, and powering on host(s) if either



**Cluster Snapshot**


**Figure 2: Coordination between CloudPowerCap and**
**DRS to correct constraints. Solid arrows indicate invoca-**

**tions of CloudPowerCap functions while dashed arrows**
**indicate invocations of DRS functions.**


CloudPowerCap and DRS work in coordination, as shown
in Figure 2, to enhance the system’s capability to correct
constraints violations.
**1)** Powercap Allocation first calls _GetFlexiblePower_ to
get _flexiblePower_, which is a special clone of the
current cluster snapshot in which each host’s host
power cap is set to its reserved power cap, i.e., the
minimum power cap needed to support the capacity
corresponding to the reservations of the VMs currently
running on that host.
**2)** The _flexiblePower_ is used as a parameter to call
_ConstraintsCorrection_ function in DRS, which recommends VM migrations to enforce constraints and
update hosts’ reserved power caps for the new VM
placements after the recommended migrations. Then
DRS generates an action plan for migrating VMs.
**3)** As a result of performing _ConstraintsCorrection_, DRS
generates VM migration actions to correct constraints.
Note that when applying VMs migration actions on



resource demand increases appropriately or more resources
are needed to meet cluster constraints.


_B. Powercap Allocation_

Powercap Allocation redistributes power caps if needed
to allow DRS to correct constraint violations. DRS’s ability
to correct constraint violations is impacted by host power
caps, which can limit the available capacity on target hosts.
However, as shown in Fig **??**, by increasing the host
power cap, the DRS algorithm can be more effective in
correcting constraint violations. Hence to aid DRS constraint
correction, Powercap Allocation supports redistributing the
cluster’s unreserved power budget, i.e., the amount of power
not needed to support running VMs’ CPU and memory
reservations. The unreserved power budget represents the
maximum amount of power cap that can be redistributed
to correct violations; insufficient unreserved power budget
prevents the correction of constraint violations.


**DRS** **4** **CloudPowerCap**






















hosts in the cluster, dependencies are respected between these actions and any prerequisite power cap
setting actions generated by CloudPowerCap.
**4)** If some constraints are corrected by DRS, the power
caps of source and target hosts may need to be
reallocated to ensure fairness. For this case, _Redivvy-_
_PowerCap_ of CloudPowerCap is called to redistribute
the power cap.
**5)** Finally Powercap Allocation generates actions to set
the power cap of hosts in the cluster according to the
results of _RedivvyPowerCap_ .
The key function in Powercap Allocation is _RedivvyPow-_
_erCap_, in which the unreserved power budget is redistributed
after the operations for constraint violation correction. The
inputs to this function are S (the current snapshot of the cluster) and updated snapshot F (after the constraint correction
recommended by DRS). The objective of RedivvyPowerCap
is to distribute the cluster power budget according to _pro-_
_portional resource sharing_ [23] for maintaining fairness of
unreserved power budget distribution across hosts after the
constraint correction. The actions to change host power cap
on hosts are also generated if the hosts need more power
cap than those in _S_ or less power cap without violating VM
reservation. Note these sets of power cap changes are made
appropriately dependent on the actions generated by DRS to
correct the constraint violations.


**Algorithm 1** Powercap Allocation


_S_, _F_ : cluster snapshots before and after constraints correction;
_C_ _i_, _S_, _C_ _i_, _F_ power cap of the host _h_ _i_ in _S_ and _F_ ;
1: **function** R EDIVVY P OWER C AP ( _S_, _F_ )
2: _C_ _needed_ ← 0, _C_ _excess_ ← 0
3: **for** each host _h_ _i_ in the cluster **do**
5:4: **if** _C_ SetPowerCap( _i_, _F_   - _C_ _i_, _S_ **then** _h_ _i_, _C_ _i_, _F_ )
6: _C_ _needed_ ← _C_ _needed_ +( _C_ _i_, _F_ − _C_ _i_, _S_ )
7: **else**
9:8: **end if** _C_ _excess_ ← _C_ _excess_ +( _C_ _i_, _S_ − _C_ _i_, _F_ )

10: **end for**
11: **if** _C_ _needed_ - 0 **then**
12: _r_ ← _C_ _needed_ / _C_ _excess_
13: **for** each host _h_ _i_ in the cluster **do**
14: **if** _C_ _i_, _F_ ≤ _C_ _i_, _S_ **then**
15: sharing _C_ _i_, _F_ ← _C_ _i_, _F_ + _r_ ( _C_ _i_, _S_ − _C_ _i_, _F_ ) ⊲ Proportional
16: SetPowerCap( _h_ _i_, _C_ _i_, _F_ )
17: **end if**

18: **end for**

19: **end if**

20: **end function**


_C. Entitlement Balancing_

Entitlement balancing is critical for systems managing
distributed resources, to deliver resource entitlements and
improve the responsiveness to bursts in resource demand,
and is achieved by migrating VMs between hosts. For
resource management systems like DRS without the concept



of dynamic host capacity, entitlement balancing achieves
both of these goals by reducing imbalance via migrating
VMs between hosts. However, with dynamic power cap
management, CloudPowerCap can alleviate imbalance by
increasing the power caps of heavy loaded hosts while
reducing the power caps of lightly loaded hosts rather
than migrating VMs between those hosts as shown in
Figure **??** . Considering the almost negligible overhead of
power cap reconfiguration comparing to VM migration,
Powercap-based Entitlement Balancing is preferred to DRS
entitlement balancing when the cluster is imbalanced. However, because power cap adjustment has a limited range of
operation, Powercap-based Entitlement Balancing may not
fully eliminate imbalance in the cluster. But the amount of
VM migration involved in DRS entitlement balancing can
be reduced significantly.


**DRS** **4** **CloudPowerCap**





















**Cluster Snapshot**

**Figure 3: Work flow of Powercap-based Entitlement Bal-**
**ancing and its interaction with DRS entitlement balanc-**
**ing. Solid arrows indicate invocations of CloudPowerCap**
**functions while dashed arrows indicate invocations of**

**DRS functions.**


The process of powercap based entitlement balancing
and its interaction with DRS load balancing are shown in
Figure 3.
**1** ) To acquire the status of entitlement imbalance of the
cluster, Powercap-based Entitlement Balancing first
calculates the DRS imbalance metric for the cluster

(i.e., the standard deviation of the hosts’ normalized
entitlements).
**2** ) Then Powercap-based Entitlement Balancing tries to
reduce the entitlement imbalance among hosts by
adjusting their power caps in accordance with their
normalized entitlements.

**3** ) If Powercap-based Entitlement Balancing is able to
impact cluster imbalance, its host power cap redistribution actions are added to the recommendation

list, with the host power cap reduction actions being
prerequisites of the increase actions.
**4** ) If Powercap-based Entitlement Balancing has not fully
balanced the entitlement among the hosts, DRS entitlement balancing is invoked on the results of Powercap

**Algorithm 2** Powercap-based Entitlement Balancing


_S_, _F_ : cluster snapshot before and after Powercap Based Entitlement Balancing
_CCh_ ¯ˆ, _ii_ : capacity of the host: peak capacity of the host _l_ : hosts with highest and lowest normalized entitlement _i_ corresponding to average normalized _i_
entitlement of the cluster
1: **function** B ALANCE P OWER C AP (S)
2: _F_ ← _S_, pcBal ← false
3: **while** Cluster is imbalanced **do**

4: Choose _h_ and _l_ from the cluster
5: _C_ _needed_ ← _min_ ( _C_ [ˆ] _h_, _C_ [¯] _h_ ) − _C_ _h_
6: _C_ _avail_ ← _C_ _l_ − _C_ [¯] _l_
7: **if** _C_ _needed_ = 0 or _C_ _avail_ = 0 **then**
8: break ⊲ Then invoke DRS entitlement
balancing
9: **else**
10: pcBal ← true
11: **end if**
12: Add _C_ _avail_ to _h_ and reduce _C_ _needed_ from _l_
13: Recompute cluster balance metric on _F_
14: **end while**
15: **if** pcBal = true **then**
16: Set power cap of hosts according to _F_
17: **end if**

18: return _F_

19: **end function**


based Entitlement Balancing to reduce entitlement
imbalance further.

**5** ) DRS may generate actions to migrate VMs.
The sketch of the key function _BalancePowerCap_ in
Powercap-base Entitlement Balancing is shown in Algorithm 2, which was developed along the lines of _progressive_
_filling_ to achieve max-min fairness [24]. The algorithm
progressively increases the host power cap of the host(s) with
highest normalized entitlement while progressively reducing
the host power cap of the host(s) with lowest normalized
entitlement . This process is repeated until either the DRS
imbalance metric crosses the balance threshold or any of the
host(s) with highest normalized entitlement reach their peak
capacity and hence further reduction in overall imbalance is
limited by those hosts.


_D. Powercap Redistribution_

Powercap Redistribution responds to DPM dynamically
powering on/off hosts. When CPU or memory utilization
becomes high, DPM recommends powering on hosts and
redistributing the VMs across the hosts to reduce per-host
load. Before the host is powered on, Powercap Redistribution
ensures that sufficient power cap is assigned to the poweringon host. On the other hand, when both CPU and memory
utilization are low for a sustained period, DPM may recommend consolidating VMs onto fewer hosts and powering off
the remaining hosts to save energy. In this case, Powercap
Redistribution distributes the power caps of the powered-off
hosts among the active hosts to increase their capacity.



**Cluster Snapshot**


**Figure 4: Coordination between CloudPowerCap and**
**DRS and DPM in response to power on/off hosts. Solid**
**arrows indicate to invoke CloudPowerCap functions**
**while dashed arrows indicate to invoke DRS functions.**


The coordination between Powercap Redistribution and
DPM when DPM attempts to power on a host is depicted
in Figure 4.
**1** ) If there is sufficient unreserved cluster power budget
to set the target host’s power cap to peak, the host
obtains its peak host power cap from the unreserved
cluster power budget and no power cap redistribution
is needed.

**2** ) If the current unreserved cluster power budget is not
sufficient, _RedistributePowerCap_ is invoked to allow
the powering-on candidate host to acquire more power
from those hosts with lower CPU utilization.

**3** ) DPM decides whether to power on the candidate host
given its updated power cap after redistribution and its
ability to reduce host high utilization in the cluster.
**4** ) If the host is chosen for power-on, the normal DPM
function is invoked to generate the action plan for
powering on the host.
**5** ) If DPM decides to recommend the candidate power-on,
any needed host power cap changes are recommended
as prerequisites to the host power-on.
The algorithm of redistributing power caps is straightforward. To acquire sufficient power caps to power on a
host, the hosts with lower utilization have their power caps
reduced under the constraint of not causing those hosts to
enter the high utilization range that would trigger DPM to
power on another host.
When a host is being considered for powering-off, the
portion of its host power cap currently above its utilization
could be made available for redistribution to other poweredon hosts whose host power caps are below peak, providing
more target capacity for evacuating VMs.


_E. Implementation Details_

We implemented CloudPowerCap on top of VMware’s
production version of DRS. Like DRS, CloudPowerCap is
written in C++. The entire implementation of CloudPowerCap comprises less than 500 lines of C++ code, which



**DRS** **2** **CloudPowerCap**
















demonstrates the advantage of instantiating power budget
management as a separate module that coordinates with an
existing resource manager through well-defined interfaces.
As described previously in this section, DRS operates on
a snapshot of the VM and host inventory it is managing.
The main change we made for DRS to interface with
CloudPowerCap was to enhance the DRS method for determining a host’s CPU capacity to reflect the host’s current
power cap setting in the snapshot. Other small changes were
made to support the CloudPowerCap functionality, including
specifying the power budget, introducing a new action that
DRS could issue for changing a host’s power cap, and
providing support for testability.
During CloudPowerCap initialization, for each host, the
mapping between its current power cap and its effective
capacity is established by the mechanisms described in
Section II-A. For a powered-on host, the power cap value
should be in the range between the host’s idle and peak
power. When computing power-capped capacity of a host
based on the power model (3), it is important to ensure
that the capacity reserved by the hypervisor on the host is
fully respected. Hence, the power-capped capacity _C_ _mcapped_
managed by the resource management system, i.e., managed
capacity, is computed as:
_C_ _mcapped_ = _C_ _capped_ − _C_ _H_, (4)
where the power-capped raw capacity _C_ _capped_ is computed
using Equation (1) and _C_ _H_ is the capacity reserved by the
hypervisor.
The implementation of Powercap Allocation entailed updating corresponding DRS methods to understand that a
host’s effective capacity available for constraint correction
could be increased using the unreserved power budget,
and adding a powercap redivvy step optionally run at the
end of the constraint correction step. Powercap Balancing,
which leverages elements of the powercap redivvying code,
involved creating a new method to be called before the DRS
balancing method. Powercap Redistribution changed DPM
functions to consider whether to turn on/off hosts based not

only on utilization but also on the available power budget.


V. E VALUATION

In this section, we evaluate CloudPowerCap in the DRS
simulator under three interesting scenarios. The first experiment evaluates CloudPowerCap’s capability to rebalance
normalized entitlement among hosts while avoiding the
overhead of VM migration. The second experiment shows
CloudPowerCap reallocates the power budget of a poweredoff host to allow hosts to handle demand bursts. The third

experiment shows how CloudPowerCap allows CPU and
memory capacity trade-offs to be made at runtime. This
experiment includes a relatively large host inventory to show
the capacity trade-offs at scale.
In these experiments, we compare CloudPowerCap
against two baseline approaches of power cap management:
_StaticHigh_ and _Static_ . Both approaches assign equal power
cap to each host in the cluster at the beginning and maintain



those power caps throughout the experiment. _StaticHigh_ sets
power cap of the host to its peak power, maximizing throughput of CPU intensive applications. However for applications
in which memory or storage become constrained resources,
it can be beneficial to support more servers to provision
more memory and storage. Hence in _Static_, the power cap
of a host is intentionally set lower than the peak power of
the host. Compared with _StaticHigh_, more servers may be
placed with _Static_ to enhance the throughput of applications
with memory or storage as constrained resources. However
both approaches lack the capability of flexible power cap
allocation to respond to workload spikes and demand variation.


_A. DRS Simulator_

The DRS simulator [25] is used in developing and testing
all DRS algorithm features. It provides a realistic execution
environment, while allowing much more flexibility and
precision in specifying VM demand workloads and obtaining
repeatable results than running on real hardware.
The DRS simulator simulates a cluster of ESX hosts and
VMs. A host can be defined using parameters including
number of physical cores, CPU capacity per core, total
memory size, and power consumption at idle and peak. A
VM can be defined in terms of number of configured virtual
CPUs (vCPUs) and memory size. Each VM’s workload can
be described by an arbitrary function over time, with the
simulator generating CPU and memory demand for that VM
based on the specification.
Given the input characteristics of ESX hosts and the VMs’
resource demands and specifications, the simulator mimics
ESX CPU and memory schedulers, allocating resources to
the VMs in a manner consistent with the behavior of ESX

hosts in a real DRS cluster. The simulator supports all the
resource controls supported by the real ESX hosts. The
simulator can support vMotion of VMs, and models the cost
of vMotion and its impact on the workload running in the
VM. The simulator models the ESX hypervisor CPU and
memory overheads.
The simulator is able to estimate the power consumption
of the ESX hosts based on the power model given in
Equation (1) in Section II-B. For this work, the simulator
was updated to respect the CPU capacity impact associated
with a host’s power cap.


_B. Headroom Rebalancing_

CloudPowerCap can reassign power caps to balance headroom for bursts, providing a quick response to workload
imbalance due to VM demand changes. Such reassignment
of power caps can improve robustness of the cluster and
reduce or avoid the overhead of VM migration for load balancing. To evaluate impact of CloudPowerCap on headroom
balancing, we perform an experiment in which 30 VMs, each
with 1vCPU and 8GB memory, run on 3 hosts with the
configuration shown in Table I. Figures 5a and 5b plot the
simulation results under CloudPowerCap and Static with a


static power cap allocation of 250W per host, respectively.
Initially, at time 0 seconds, the VMs are each executing
similar workloads of 1 GHz CPU and 2 GB memory demand,
and are evenly distributed across the hosts. At time 750
seconds, the VMs on one host spike to 2.4 GHz demand,
thereby increasing the demand on that host above its powercapped capacity. When DRS is next invoked at time 900
seconds (running every 300 seconds by default), its goal
is to rebalance the hosts’ normalized entitlements. Under

the static power cap, DRS migrates the VMs to balance
the normalized entitlements. In contrast, CloudPowerCap
reassigns the hosts’ power caps to reduce the caps on
the light-loaded hosts (to 215W) and increase them on
the heavy-loaded host (to 320W). This addresses the host
overutilization and imbalance without requiring vMotion
latency and overhead, which is particularly important in
this case, since the overhead further impacts the workloads
running on the overutilized host. At time 1400 seconds, the
2.4 GHz VM demand spike ceases, and those VMs resume
running at their original 1 GHz demand until the experiment
ends at time 2100 seconds. Again, CloudPowerCap avoids
the need for migrations by reassigning the host power caps
to their original values. In contrast, Static performs two DRS
entitlement balancing phases and migrates several VMs at
time 900 seconds and 1500 seconds.



40


30


20


10



40


30


20


10







0
0 750 900 1400 1500

Time (s)



0
0 750 900 1400 1500

Time (s)



**(a) CloudPowerCap** **(b) Static**

**Figure 5: Headroom balancing on a group of 3 hosts.**
**Hosts are grouped at each event time.**


**CPU Payload Ratio** **vMotion**


CPC 0.99 0

Static 0.89 7
StaticHigh 1.00 0


**Table III: CloudPowerCap (CPC) rebalancing without**
**migration overhead**


Table III compares the CPU payload delivered to the VMs
under CloudPowerCap, Static using 250W static host power
caps, as well as StaticHigh using the power caps equivalent
to the peak capacity of the host. For Static, the vMotion
CPU overhead has a significant overall impact on the CPU
payload delivered to the VMs because the host is overutilized
during the burst and the cycles needed for vMotion directly
impact those available for VM use. For CloudPowerCap,
there is a relatively small impact to performance after the



burst and before DRS can run CloudPowerCap to reallocate
the host power caps. The power cap setting operation itself
can be executed by the host within 1 millisecond and
introduces minor payload overhead.


_C. Standby Host Power Reallocation_

CloudPowerCap can reallocate standby hosts’ power cap
to increase the capacity of powered-on hosts and thereby
their efficiency and ability to handle bursts. To demonstrate
this, we consider the same initial setup in terms of hosts
and VMs as in the previous experiment. In this case, all
VMs are running a similar workload of 1.2 GHz and 2
GB memory demand. At time 750 seconds, each VM’s
demand reduces to 400 MHz, and when DRS is next invoked
at time 900 seconds, DPM recommends that the VMs be
consolidated onto two hosts and that another host is poweredoff. After the host has been evacuated and powered-off
at time 1200 seconds, CloudPowerCap reassigns its power
cap to 0 and reallocates the rack power budget to the two
remaining hosts, setting their power caps to 320W each. At
time 1400 seconds, there is an unexpected spike. In the
case of statically-assigned power caps, the host that was
powered-off is powered back on to handle the spike, but
in the CloudPowerCap case, the additional CPU capacity
available on the 2 remaining hosts given their 320 W power
caps is sufficient to handle this spike and the powered-off
host is not needed.


**CPU Payload Ratio** **vMotion** **Power Ratio**


CPC 1.00 10 1.00

Static 0.98 19 1.36
StaticHigh 1.00 10 1.00


**Table IV: CloudPowerCap (CPC) reallocating standby**
**host power**


Table IV compares the CPU payload in cycles delivered
to the VMs for CloudPowerCap, Static, and StaticHigh.
In this case, a number of additional vMotions are needed
for Static, but the overhead of these vMotions does not
significantly impact the CPU payload, because there is plenty
of headroom to accomodate this overhead. However, Static
consumes much more power than the other 2 cases, since
powering the additional host back on and repopulating it
consumes significant power. In contrast, CloudPowerCap is
able to match the power efficiency of the baseline, by being
able to use peak capacity of the powered-on hosts.


_D. Flexible Resource Capacity_
CloudPowerCap supports flexible use of power to allow
trade-offs between resource capacities to be made dynamically. To illustrate such a trade-off at scale, we consider a
cluster of hosts as described in Section 2.1. We model the

situation in which the cluster is used to run both production
trading VMs and production hadoop compute VMs. The
trading VMs are configured with 2 vCPUs and 8 GB and


they are idle half the day (off-prime time), and they run
heavy workloads of 2x2.6 GHz and 7 GB demand the other
half of the day (prime time). They access high-performance
shared storage and hence are constrained to run on hosts with
access to that storage, which is only mounted on 8 hosts in
the cluster. The hadoop compute VMs are configured with
2 vCPUs and 16 GB and each runs a steady workload of
2x1.25 GHz and 14 GB demand. They access local storage
and hence are constrained to run on their current hosts and

cannot be migrated. During prime time, the 8 servers running
the trading VMs do not receive tasks for the hadoop VMs
running on those servers; this is accomplished via an elastic
scheduling response to the reduced available resources [26].
Figure 6 shows the simulation results of the cluster under
CloudPowerCap and the Static configuration of power caps.



1.5


1


0.5











1.5


1


0.5





|Col1|Col2|
|---|---|
|||
|||
|||


Prime time Off−prime time



0

|Col1|Col2|
|---|---|
|||
|||

Prime time Off−prime time



**(a) CloudPowerCap** **(b) Static**

**Figure 6: Trade-offs between dynamic resource capac-**
**ities.** _**Trading**_ **indicates a group of servers running**
**production trading VMs while** _**Hadoop**_ **represents servers**
**run production Hapdoop compute VMs.**


Table V compares the CPU and memory payload delivered
for three scenarios, and shows the impact on the trading
VMs. The staticHigh scenario involves deploying 25 servers
with power caps of 320 W, which immediately and fully
supports the trading VMs prime time demand but limits
the overall available memory and local disks in the cluster
associated with the 25 servers. The Static scenario instead

involves deploying 32 servers with each host power cap statically set to 250 Watts. This scenario allows more memory
and local disks to be accessed, increasing the overall CPU
and memory payload delivered because more hadoop work
can be accomplished, but limits the peak CPU capacity of
each host, meaning that the trading VMs run at only 62
percent of their prime time demand. With CloudPowerCap,
the benefits to the hadoop workload of the static scenario
are retained, but the power caps of the hosts running the
trading VMs can be dynamically increased, allowing those
VMs’ full prime time demand to be satisfied.


VI. R ELATED W ORK

Several research projects have considered power cap management for virtualized infrastructure [8], [9], [11], [12],

[10]. Among them, the research mostly related to our work
is [10], in which authors proposed VPM tokens, an abstraction of changeable weights, to support power budgeting in



**CPU Ratio** **Mem Ratio** **Trading Ratio**


CPC 1.24 1.28 1.00

Static 1.21 1.28 0.62
StaticHigh 1.00 1.00 1.00


**Table V: CloudPowerCap (CPC) enabling flexible re-**
**source capacity. Trading ratio indicates the ratio that**
**production trading VMs demands in prime time are**
**satisfied.**
virtualized environment. Like our work, VPM tokens enables
shifting _power budget slack_ which corresponds to _headroom_
in this paper, between hosts. However the power cap management system based on VPM tokens are independent of
resource management systems and may generate conflicting
actions without coordination mechanisms.
In contrast, interoperating with a cloud resource management system like DRS also allows CloudPowerCap to
support interesting additional features: 1) CloudPowerCap
accommodates consolidation of physical servers caused by
dynamic power management while previous work assumed a
fixed working server set, 2) CloudPowerCap is able to handle
and facilitate VM migration caused by correcting constraints
imposed on physical servers and VMs, 3) CloudPowerCap
can also deal with and enhance power cap management in
the presence of load balancing which is not considered in
the previous paper.
The authors of [8] describe managing performance and
power management goals at server, enclosure, and data
center level and propose handling the power cap hierarchically across multiple levels. Optimization and feedback
control algorithms are employed to coordinate the power
management and performance indices for entire clusters.
In [12], the authors build a framework to coordinate power
and performance via Model Predictive Control through
DVFS (Dynamic Voltage and Frequency Scaling). To provide power cap management through the VMs management
layer, [9] proposed throttling VM CPU usage to respect
the power cap. In their approach, feedback control is also
used to enforce the power cap while maintaining system
performance. Similarly, the authors in [11] also discussed
data center level power cap management by throttling VM
resource allocation. Like [8], they also adopted a hierarchical
approach to coordinate power cap and performance goals.
While all of these techniques attempt to manage both
power and performance goals, their resource models for
the performance goals are incomplete in various ways. For
examples, none of the techniques support guaranteed SLAs
(reservations) and fair share scheduling (shares). Some build
a feedback model needing application-level performance
metrics acquired from cooperative clients, which is rare
especially in public clouds [27].


VII. C ONCLUSION

Many modern data centers have underutilized racks.
Server vendors have recently introduced support for per-host
power caps, which provide a server-enforced limit on the


amount of power that the server can draw, improving rack
utilization. However, this approach is tedious and inflexible because it needs involvement of human operators and
does not adapt in accordance with workload variation. This
paper presents CloudPowerCap to manage a cluster power
budget for a virtualized infrastructure. In coordination with
resource management, CloudPowerCap provides holistic and
adaptive power budget management framework to support
service level agreements, fairness in spare power allocation,
entitlement balancing and constraint enforcement.


R EFERENCES


[1] Gartner Research, “Shrinking Data Centers: Your Next Data
Center Will Be Smaller Than You Think,” Mar 2011.

[2] X. Fan, W.-D. Weber, and L. A. Barroso, “Power provisioning
for a warehouse-sized computer,” _SIGARCH Comput. Archit._
_News_, vol. 35, no. 2, pp. 13–23, Jun. 2007.

[3] J. Hamilton, “Overall data center costs.”

[4] HP Inc., “HP Power Capping and HP Dynamic Power Capping for Proliant Servers,” 2011.

[5] Dell Inc., “Dell Energy Smart Management,” 2012.

[6] IBM Inc., “IBM Active Energy Manager,” 2012.

[7] Hewlett-Packard, Intel, Microsoft, Phoenix, and Toshiba,
“Advanced Configuration and Power Interface Specification,”
Tech. Rep., 2011.

[8] R. Raghavendra, P. Ranganathan, V. Talwar, Z. Wang, and
X. Zhu, “No power struggles: Coordinated multi-level power
management for the data center,” in _ACM SIGARCH Com-_
_puter Architecture News_, vol. 36, no. 1. ACM, 2008, pp.
48–59.

[9] R. Nathuji, P. England, P. Sharma, and A. Singh, “Feedback
driven QoS-aware power budgeting for virtualized servers,”
in _FeBID_, 2009.

[10] R. Nathuji, K. Schwan, A. Somani, and Y. Joshi, “VPM tokens: virtual machine-aware power budgeting in datacenters,”
_Cluster computing_, 2009.

[11] H. Lim, A. Kansal, and J. Liu, “Power Budgeting for Virtualized Data Centers,” in _USENIX ATC_, 2011.

[12] X. Wang and Y. Wang, “Coordinating Power Control and Performance Management for Virtualized Server Clusters,” _IEEE_
_Transactions on Parallel and Distributed Systems_, vol. 22,
no. 2, pp. 245–259, Feb. 2011.

[13] J. Davis, S. Rivoire, and M. Goldszmidt, “Star-Cap: Cluster
Power Management Using Software-Only Models,” MSR-TR2012-107, Microsoft Research, Tech. Rep., 2012.

[14] A. Gulati, G. Shanmuganathan, A. Holler, and I. Ahmad,
“Cloud-scale resource management: challenges and techniques,” in _HotCloud_, 2011.

[15] L. Minas and B. Elison, “The problem of power consumption
[in servers,” 2009, http://software.intel.com.](http://software.intel.com)

[16] XenServer, “Open Source Virtualization Features,” 2013.

[17] F. Wuhib, R. Stadler, and H. Lindgren, “Dynamic resource
allocation with management objectives - Implementation for
an OpenStack cloud,” in _CNSM_ . IEEE, 2012.

[18] A. Beloglazov and R. Buyya, “OpenStack Neat: A Framework
for Dynamic Consolidation of Virtual Machines in OpenStack
Clouds - A Blueprint,” CLOUDS-TR-2012-4, The University
of Melbourne, Tech. Rep., 2012.

[19] A. Strunk, “Costs of Virtual Machine Live Migration: A
Survey,” in _IEEE Eighth World Congress on Services_, 2012.

[20] VMware, Inc., “VMware vSphere vMotion: Architecture, Performance, and Best Practices in VMware vSphere 5,” 2011.

[21] ——, “Resource Management with VMware DRS,” 2006.

[22] ——, “VMware Distributed Power Management Concepts
and Use,” 2010.




[23] C. A. Waldspurger and W. E. Weihl, “Lottery scheduling:
flexible proportional-share resource management,” in _OSDI_ .
USENIX Association, 1994.

[24] D. Bertsekas, R. Gallager, and P. Humblet, _Data networks_ .
Prentice-Hall, 1992.

[25] A. Gulati, A. Holler, M. Ji, G. Shanmuganathan, C. Waldspurger, and X. Zhu, “VMware Distributed Resource Management: Design, Implementation, and Lessons Learned,”
_VMware Technical Journal_, Mar 2012.

[26] T. White, _Hadoop: The Definitive Guide_ . O’Reilly Media,
2009.

[27] O. A. Ben-Yehuda, M. Ben-Yehuda, A. Schuster, and
D. Tsafrir, “The resource-as-a-service (RaaS) cloud,” in _Hot-_
_Cloud’12_, 2012.


