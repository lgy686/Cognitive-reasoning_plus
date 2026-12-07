# Relation-Aware Spatial Temporal Graph Convolutional Network for Spacecraft Formation Intention Recognition

- DOI: [ 10.1088/1742-6596/3350/1/012050 ](https://doi.org/10.1088/1742-6596/3350/1/012050)
- 原始文件：`Relation-Aware Spatial Temporal Graph Convolutional Network for Spacecraft Formation Intention Recog-2026.pdf`
- PDF 页数：15
- 转换方式：按原 PDF 页序提取英文文本；公式、图表和排版请与对应的原版页图或 [固定宽度文本](layout.txt) 交叉核对。

> 自动格式转换，非翻译、非摘要。标题与页码导航为转换时添加。原文的疑点未作改写；数学上下标、表格行列和阅读顺序可能有提取误差。

## 页面导航

[p. 1](#pdf-page-001) · [p. 2](#pdf-page-002) · [p. 3](#pdf-page-003) · [p. 4](#pdf-page-004) · [p. 5](#pdf-page-005) · [p. 6](#pdf-page-006) · [p. 7](#pdf-page-007) · [p. 8](#pdf-page-008) · [p. 9](#pdf-page-009) · [p. 10](#pdf-page-010) · [p. 11](#pdf-page-011) · [p. 12](#pdf-page-012) · [p. 13](#pdf-page-013) · [p. 14](#pdf-page-014) · [p. 15](#pdf-page-015)

## PDF page 001

[原版页面图（第 1 页）](pages/page-001.jpg)

Journal of Physics:
Conference Series

You may also like

PAPER • OPEN ACCESS

Relation-Aware Spatial Temporal Graph
Convolutional Network for Spacecraft Formation
Intention Recognition
To cite this article: Qi Zhuang et al 2026 J. Phys.: Conf. Ser. 3350 012050

View the article online for updates and enhancements.

- Environment of Internet Marketing and
Experiential Marketing in Indonesia
Context: Small and Medium Enterprises
(SMEs) Purchase Intentions
Muhammad Irfan Nasution, Muhammad
Andi Prayogi, Lukman Hakim Siregar et al.
- Factors Influencing Consumers Intention
for Online Grocery Shopping – A
Proposed Framework
SFF Pauzi, AC Thoo, LC Tan et al.
- Intention Recognition Method Based on
Resting-state and P300 Task-state
Dynamic Brain Functional Network
Features
X Yi, ZM Wang and X Heng

This content was downloaded from IP address 95.215.38.67 on 18/11/2026 at 14:11

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 001](pages/page-001.jpg)

</details>

---

## PDF page 002

[原版页面图（第 2 页）](pages/page-002.jpg)

2026 International Conference on Space Science and Technology
Journal of Physics: Conference Series 3350 (2026) 012050

IOP Publishing
doi:10.1088/1742-6596/3350/1/012050

Relation-Aware Spatial Temporal Graph Convolutional
Network for Spacecraft Formation Intention Recognition
Qi Zhuang1 , Ji-Yu Wang1 , Hai-Bo Zhang2 and Zong-Fu Luo1,∗
1

School of Systems Science and Engineering, Sun Yat-Sen University, Guangzhou
510275, China
2
Beijing Institute of Control Engineering, Beijing 100190, China
*

E-mail: luozf@mail.sysu.edu.cn

Abstract. Intention recognition for space non-cooperative targets is a key technique in space situational awareness. Existing methods for single-target intention
recognition have limited capability in extracting cooperative motion features from
multiple targets, which leads to poor performance in formation scenarios. This
paper proposes a relation-aware spatial temporal graph convolutional network. A
relation inference module reconstructs the interaction topology from multi-target
observations and suppresses interference from non-cooperative background targets. A spatial-temporal graph learning module then encodes the spatial and
temporal features of the formation. A spacecraft formation motion intention
dataset is constructed based on relative orbital dynamics and a group motion
model. Experimental results show that the proposed method reaches a recognition accuracy of 97.04%, which is significantly higher than commonly used
sequence models for space target intention recognition. The results provide a
new perspective for intention recognition of multiple spacecraft.

### 1. Introduction
In recent years, increasing space activities and intensified space competition have made the orbital environment more crowded and complex. Threat events caused by non-cooperative targets,
such as space debris, accidental approaches of failed spacecraft, and deliberate interference by
hostile spacecraft, have become more frequent and pose severe challenges to the safety of space
activities [1]. To address this challenge, advanced space situational awareness (SSA) techniques
are urgently needed to protect on-orbit space assets. As one of the key techniques in SSA,
space target intention recognition aims to infer the true purpose of non-cooperative targets from
observation data. It can provide decision support for orbit prediction, threat assessment, and
orbital games [2, 3].
Existing studies on intention recognition for space non-cooperative targets have made notable progress. Sun et al. [4] first established a relatively complete conceptual framework for
space non-cooperative target intentions. They used a multilayer perceptron to process the instantaneous motion state of a spacecraft and directly output intention probabilities, which laid
an important foundation for applying deep learning to this field. However, instantaneous states
alone cannot describe the time-varying behavior of orbital motion. Later studies therefore focused on extracting temporal features from trajectories more effectively. For example, Zhang et
al. [5] introduced a bidirectional gated recurrent unit and a self-attention mechanism to capture
Content from this work may be used under the terms of the Creative Commons Attribution 4.0 licence. Any further distribution
of this work must maintain attribution to the author(s) and the title of the work, journal citation and DOI.
Published under licence by IOP Publishing Ltd
1

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 002](pages/page-002.jpg)

</details>

---

## PDF page 003

[原版页面图（第 3 页）](pages/page-003.jpg)

2026 International Conference on Space Science and Technology
Journal of Physics: Conference Series 3350 (2026) 012050

IOP Publishing
doi:10.1088/1742-6596/3350/1/012050

temporal intention features. Considering sensor occlusion and missing data in practical spacebased observations, Sun et al. [6] further explored a robust recognition network based on incomplete time series, improving generalization under non-ideal conditions. For long-duration and
multi-stage complex orbital maneuvers, Yuan et al. [7] proposed a hierarchical intention recognition framework based on trajectory segmentation. The method first identifies non-maneuver
intention units using a bottom-level network and then infers the long-term non-cooperative intention from maneuver sequences at the top level. In addition to temporal feature extraction,
some studies have transformed feature modalities to introduce mature methods from computer
vision. Li et al. [8] converted the relative motion trajectory of a target into projected images
from front, top, and side views, and used a convolutional neural network for feature learning
and intention classification.
The objects considered in the above studies are mainly single targets. It should be noted
that space threats are evolving from individual behavior to grouped and cooperative behavior.
Spacecraft formation flying is an important form of multi-satellite coordination. It requires members to maintain a relatively stable close-range configuration in space and to share information,
signal processing, and payload functions through tight interconnection [9]. With these group
advantages, spacecraft formations show high flexibility and strong robustness in complex tasks
such as distributed observation and on-orbit servicing, and have been increasingly applied [10].
This cooperative behavior changes intention expression from purely temporal features of a single
target to spatial-temporal coupling features of multiple bodies. Directly transferring existing
single-target intention recognition methods to multi-body scenarios therefore faces fundamental
difficulties.
Studies on multiple targets are still limited, and most of them follow the sequential modeling strategy used for single targets. For example, He et al. [11] and Tong et al. [12] usually
concatenate the states of all formation members into a high-dimensional vector and feed it into
a temporal model. This strategy integrates multi-body information to some extent. However, it
imposes a fixed input order on unordered nodes and destroys the inherent topological structure
of the data. As a result, the model has difficulty extracting spatial features that are essential
for distinguishing formation configurations. In fact, space observation data contain the states of
multiple targets and are naturally non-Euclidean graph-structured data. There is no fixed grid
order among individual targets, and the data have inherent permutation invariance. Although
graph neural networks (GNNs) are well suited for non-Euclidean data, the interaction topology
of a formation is unknown in non-cooperative observation scenarios and is often mixed with interference from non-cooperative background targets. Directly applying existing GNN methods
therefore faces two challenges: graph construction and noise interference.
To address these challenges, this paper proposes a two-stage relation-aware spatial temporal
graph convolutional network (RA-STGCN). The proposed method first uses a relation inference
network to reconstruct the latent interaction topology from observations mixed with background
targets. It then applies a spatial-temporal graph convolutional network on the inferred graph
structure to extract spatial-temporal features. In this way, the representation capability of
GNNs in non-Euclidean space is fully used to capture cooperative motion patterns of spacecraft
formations. Finally, experiments on a simulation dataset verify the effectiveness of the proposed
method and demonstrate the clear advantage of graph neural networks in multi-body target
scenarios.

2

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 003](pages/page-003.jpg)

</details>

---

## PDF page 004

[原版页面图（第 4 页）](pages/page-004.jpg)

2026 International Conference on Space Science and Technology

IOP Publishing

Journal of Physics: Conference Series 3350 (2026) 012050

doi:10.1088/1742-6596/3350/1/012050

### 2. Problem Formulation
### 2.1 Scenario Description
The scenario considered in this paper is shown in Fig. 1. We consider a low Earth orbit environment containing multiple types of space targets. The spacecraft performing the monitoring
task is defined as the observer and denoted by O. The set of non-cooperative targets entering
the observation field consists of two types of objects. The first type is formation members,
denoted by F . They usually adopt a leader-follower control mode and move cooperatively by
tracking the trajectory of an invisible virtual leader L while maintaining a specific geometric
configuration. The second type is independent space background targets, denoted by B, such
as ordinary on-orbit objects or other independent spacecraft. These background targets may be
close to formation members in space, but their motion usually follows natural orbital drift or
independent maneuvers. They do not contain the cooperative features specific to a formation.

Z

Y
Observable Area
X

Figure 1. Schematic diagram of the intention recognition scenario for a non-cooperative spacecraft formation
To clarify the problem scope, the following reasonable assumptions are made:
1. O operates stably in a near-circular orbit with period T and does not perform any maneuver during the monitoring task. Its onboard sensors can obtain continuous multi-target
relative motion state sequences with uniform sampling intervals.
### 2. The two types of targets in the field of view have essentially different behavior drivers. F
can actively perform multiple orbital maneuvers over a long period, whereas B only maintains natural orbital drift or independent simple maneuvers during the whole observation
period and does not participate in formation coordination.
### 3. The motion intention types executed by F belong to a predefined finite set. The orbital
motion mode and spatial geometric configuration of the formation can remain stable.
### 2.2 Relative Motion Model
As shown in Fig. 1, a local-vertical local-horizontal (LVLH) coordinate system is established
with the centroid of O as the origin to describe the relative motion of F and B with respect to
O. In this coordinate system, the x-axis points outward along the geocentric radial direction, the
z-axis points along the orbital angular momentum direction, and the y-axis forms a right-handed

3

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 004](pages/page-004.jpg)

</details>

---

## PDF page 005

[原版页面图（第 5 页）](pages/page-005.jpg)

2026 International Conference on Space Science and Technology
Journal of Physics: Conference Series 3350 (2026) 012050

IOP Publishing
doi:10.1088/1742-6596/3350/1/012050

coordinate system with the x- and z-axes. For any target, its state vector at time t is defined
as xi (t) ∈ R6 , where xi (t) = [rx , ry , rz , vx , vy , vz ]T . Here, r and v denote relative position and
relative velocity, respectively. The relative motion dynamics follow the linear Clohessy-Wiltshire
(C-W) equations [13]. Their state-space form is
ẋi (t) = Acw xi (t) + Bcw ui (t)

(1)

where ui (t) ∈ R3 is the control acceleration applied to the target, Acw ∈ R6×6 is the state
transition matrix, and Bcw ∈ R6×3 is the control input matrix. They are given by




0 0
0
1
0 0
0 0 0
0 0 0
 0 0
0
0
1 0




 0 0
0 0 0
0
0
0 1




Acw =  2
(2)
 , Bcw = 1 0 0
3n
0
0
0
2n
0




 0 0
0 1 0
0
−2n 0 0
0 0 −n2
0
0 0
0 0 1
where n denotes the mean orbital angular velocity of the reference circular orbit of O. According
to the above definition, for i ∈ B, the target follows natural orbital evolution and thus ui (t) ≡ 0.
For i ∈ F, ui (t) is determined by the group motion model described in the next subsection.
### 2.3 Group Motion Model
To make formation members track the trajectory of L while maintaining a specific geometric
configuration, this paper introduces the interaction-matrix-based group motion model proposed
by Fedele et al. [14, 15] as the trajectory planner for F . For any i ∈ F, the control acceleration
ui (t) consists of a global tracking term utrack
(t) and a local interaction term uint
i
i (t):
ui (t) = utrack
(t) + uint
i
i (t),

(3)

where utrack
(t) acts like a global attractive force that pulls all formation members toward a
i
given reference trajectory:
utrack
(t) = −kt (ri (t) − rref (t)),
(4)
i
where ri (t) is the relative position vector of spacecraft i in the local coordinate system of O,
rref (t) is the trajectory of L, and kt > 0 is the tracking gain. The term uint
i (t) maintains the
geometric configuration of the formation by simulating attractive and repulsive forces in an
artificial potential field:
uint
i (t) = −

1
NF

X
j∈F ,j̸=i

M (ri (t) − rj (t))
,
∥ri (t) − rj (t)∥ν + ϵ

(5)

where NF is the number of formation members. The denominator ∥ri (t) − rj (t)∥ν + ϵ constructs
a repulsive field that decays nonlinearly with distance. When the distance between members
is very small, the repulsive force increases sharply and provides a certain collision avoidance
mechanism. The parameter ν > 0 controls the decay range of the physical interaction, and
ϵ > 0 is a numerical stability factor that avoids singularity at zero distance.
The advantage of this group motion model is that it introduces an interaction matrix
M ∈ R3×3 . Traditional swarm models usually assume an isotropic potential field, whereas
the eigenvalue distribution of M can directly determine the three-dimensional geometric configuration of the formation. For example, when M is a negative definite matrix, the interaction
4

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 005](pages/page-005.jpg)

</details>

---

## PDF page 006

[原版页面图（第 6 页）](pages/page-006.jpg)

2026 International Conference on Space Science and Technology

IOP Publishing

Journal of Physics: Conference Series 3350 (2026) 012050

doi:10.1088/1742-6596/3350/1/012050

between members is mainly isotropic radial repulsion. After balancing with the global centripetal
attraction, the members finally converge into a sphere and form an aggregate configuration, as
shown in Fig. 2a. If an antisymmetric component is introduced into M , the matrix has conjugate
imaginary eigenvalues. In this case, the interaction force contains not only radial repulsion but
also a tangential vortex force orthogonal to the relative position vector. The formation members then rotate around the geometric centroid and form a rotation configuration, as shown in
Fig. 2b. When M is a negative definite diagonal matrix and the absolute value of one eigenvalue
is much larger than those in the other dimensions, strong repulsive separation is generated along
that dimension. The members are pushed apart along this axis and finally form an elongated
line configuration, as shown in Fig. 2c.
x

x

F2
F2

F1

x

F3

F3

F1

F1

F2

L

F3

F4

y

F4

F4
(a) Aggregate configuration

y

L

y

L

(b) Rotation configuration

(c) Line configuration

Figure 2. Schematic diagram of three typical spatial geometric configurations of a formation
To describe the interaction relationship between targets from a network topology perspective,
the observed target set is abstracted as a time-invariant latent interaction graph G = (V, E).
The node set V = {1, . . . , N } corresponds to all targets in the field of view, and the edge
set E explicitly represents the existence of interaction forces in Eq. 5. An adjacency matrix
A ∈ {0, 1}N ×N is defined to describe this interaction topology. Its element aij is expressed as
(
1, if i, j ∈ V and i ̸= j
aij =
(6)
0, otherwise
Since A is unobservable in a non-cooperative scenario, one core task of this paper is to infer this
latent structure from observed trajectories.
### 2.4 Intention Space
The motion intention of a spacecraft formation is essentially reflected in the overall motion
trajectory of the formation and the spatial geometric configuration maintained among its members. Therefore, this paper defines formation motion intention as a cross combination of macro
intention and micro intention. The macro intention describes the overall orbital motion mode
of the formation, while the micro intention describes the spatial geometric configuration among
formation members. As shown in Fig. 3, there are C = 4 × 3 = 12 composite intention classes,
and the final intention label is denoted by y ∈ {0, 1, . . . , 11}.
As shown in Fig. 4, the macro intention corresponds to rref (t) in Eq. 4. Based on the relative motion configurations in Sun et al. [6], four typical relative motion modes are summarized:
hovering (b ∼ c), fly-around (d ∼ f ), fly-by (g ∼ i), and collision. The micro intention is determined by the algebraic properties of M in Eq. 4, and includes three geometric configurations:
aggregate, rotation, and line.

5

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 006](pages/page-006.jpg)

</details>

---

## PDF page 007

[原版页面图（第 7 页）](pages/page-007.jpg)

2026 International Conference on Space Science and Technology

IOP Publishing

Journal of Physics: Conference Series 3350 (2026) 012050

Micro

doi:10.1088/1742-6596/3350/1/012050

Aggregation

Rotation

Linear

Hover

0

1

2

Fly-around

3

4

5

Fly-by

6

7

8

Collision

9

10

11

Macro

Figure 3. Definition of spacecraft formation intention labels

The intention recognition task proposed in this paper can be formalized as follows. Given
an observed time series X ∈ RN ×T ×6 , the goal is to learn a mapping function fθ . The function
first implicitly infers the latent interaction topology A from X and then jointly predicts the
target intention label based on X and A:
ŷ = fθ (X, A(X)) ∈ Y

(7)

### 3. Intention Recognition Model Based on RA-STGCN
To address the limitation that existing sequence models focus mainly on temporal features
and ignore spatial interactions among spacecraft, this paper proposes a relation-aware spatial
temporal graph convolutional network (RA-STGCN). As shown in Fig. 5, RA-STGCN adopts a
two-stage processing pipeline and gradually maps the observation trajectory tensor of N targets,
X ∈ RN ×T ×F , to the predicted probability of intention labels.
### 3.1 Relation Inference Network
Traditional graph construction methods based on geometric distance often ignore target motion properties. They may incorrectly connect interference targets that are spatially close but
dynamically independent to the formation. To discover interactions among targets, this paper
introduces a relation inference network [16]. The network is based on a variational autoencoder
(VAE) framework and jointly learns the latent interaction graph structure Z by maximizing the
evidence lower bound (ELBO) of the observations. The key component of the relation inference
network is its encoder qϕ (Z|X), which infers the posterior distribution of latent edge variables
Zij from the observed trajectories X. The inference process uses multi-round GNN message
passing for feature aggregation. First, a 1D-CNN is used to obtain the initial node embedding
(1)
hi . The network then alternates node-to-edge and edge-to-node feature updates:


X
(1)
(1)
(1)
(2)
(1)
h(i,j) = fe(1) ([hi , hj ]) , hj = fv(1) 
h(i,j) 
(8)
i̸=j
(1)

(1)

where [·, ·] denotes feature concatenation, and fe and fv are the edge mapping function and
node update function, respectively. On this basis, a second round of node-to-edge message pass(2)
ing is performed to output the final edge type distribution, qϕ (Zij |X) = softmax(h(i,j) ). In this
6

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 007](pages/page-007.jpg)

</details>

---

## PDF page 008

[原版页面图（第 8 页）](pages/page-008.jpg)

2026 International Conference on Space Science and Technology

IOP Publishing

Journal of Physics: Conference Series 3350 (2026) 012050

doi:10.1088/1742-6596/3350/1/012050

x

x

y

O

x

y

O

(a) Collision

(b) Fixed-point hover

(c) Elliptical hover

x

x

O

y

x

y

O

(d) Elliptical fly-around

(f) Drip-style fly-around
x

x

y

O

y

O

(g) Linear fly-by

y

O

(e) Spiral fly-around

x

y

O

y

O

(h) Drip-style fly-by

(i) Curved fly-by

Figure x4. Schematic diagram of relative xmotion behavior modes of spacecraft
x
F3

F2
F2

F3

Observer

Input Trajectories
1

3

Edge Initialization

5
2

F4

F3

vi

(l) Linear

E to V

||

FC

MLP

MLP

eij

vj
V to E

Temporal CNN

Message Passing

9

4

V to E

E to V
Spatial Feature Extraction

Temporal Feature Extraction
STGCN Block×3

Encoder Output

Figure 5. Architecture of the RA-STGCN model

7

Readout

Softmax

FC

MeanPool

+

ReLU

Dropout

Temporal Attention

vj

BN

vvi
i
eeijij

Dilated Conv2d

eeikik

eij

ReLU

vi

BN

10

7

Conv2d

8
6

y

Softmax

AvgPool

MLP

vi
eij

Conv1d

×

BN

V to E

ReLU

Background Objects

Conv1d

vj

L

F2

eik

(k) Rotation

eij

Formation Members

MaxPool

Dropout

vi

F1

F4

Attention

(j) Aggregation

BN

F4

ReLU

F1
Conv1d

F1

y

L

y

L

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 008](pages/page-008.jpg)

</details>

---

## PDF page 009

[原版页面图（第 9 页）](pages/page-009.jpg)

2026 International Conference on Space Science and Technology
Journal of Physics: Conference Series 3350 (2026) 012050

IOP Publishing
doi:10.1088/1742-6596/3350/1/012050

paper, the number of edge types is set to K = 2, corresponding to cooperative interaction and
no interaction. During inference, an arg max operation is applied to the predicted distribution
to explicitly construct a discrete adjacency matrix A that can isolate interference targets.
The standard ELBO loss is first introduced to train the relation inference network:
LELBO = −Eqϕ [log pθ (x|Z)] + DKL (qϕ (Z|x)∥p(Z))

(9)

The reconstruction term forces the decoder pθ to verify the ability of the sampled graph Z to
explain physical motion, while the KL divergence term uses the sparse prior p(Z) to penalize
redundant connections. Considering the physical properties of cooperative control in spacecraft
formations, interactions among members usually have inherent symmetry. That is, if i cooperates
with j, then j also cooperates with i. Therefore, a symmetric consistency regularization term
Lsym is introduced [17]. It constrains the topology by minimizing the difference between posterior
distributions of bidirectional edges:
X
Lsym =
DKL (qϕ (Zij |x)∥qϕ (Zji |x))
(10)
i̸=j

Finally, the total training objective of the relation inference network is defined as
Ltotal = LELBO + Lsym

(11)

### 3.2 Intention Recognition Network
After the explicit interaction topology A is obtained by the relation inference network, the intention recognition task becomes a classification problem on graph-structured data. This paper
designs an intention recognition network with an improved spatial temporal graph convolutional
network (ST-GCN) [18] as the backbone to extract high-level semantic features from observations.
In the spatial dimension, an EdgeConv operator inspired by DGCNN [19] is introduced to
overcome the limitation that traditional graph convolution only aggregates absolute features
and may lose local geometric information. For any node i, EdgeConv aggregates not only the
absolute state xj of its neighbors, but also the relative state feature (xj − xi ). The spatial
feature update at layer l follows


X
(l+1)
(l)
(l)
(l)
xi
= σ
W (l) concat(xj , xj − xi )
(12)
j∈N (i)

where the neighbor set N (i) is defined by the adjacency matrix A inferred in the previous stage.
By explicitly introducing the relative term, the network is forced to focus on the geometric
configuration of the formation. It can therefore distinguish intentions that have similar centroid
trajectories but different configurations. For background targets identified as isolated nodes by
the relation inference network, their features cannot propagate to formation members during
convolution. Thus, interference targets are suppressed at the feature extraction level.
In the temporal dimension, a dilated temporal convolutional network (Dilated TCN) with
exponentially increasing dilation rates (d = 1, 2, 4, . . . ) is adopted. It significantly enlarges the
temporal receptive field without increasing the number of parameters, enabling the model to
cover long orbital periods. A temporal attention mechanism (TAM) is also introduced to learn
a temporal weight vector and weight the feature sequence. This allows the model to focus on
informative moments and suppress redundant information.
8

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 009](pages/page-009.jpg)

</details>

---

## PDF page 010

[原版页面图（第 10 页）](pages/page-010.jpg)

2026 International Conference on Space Science and Technology

IOP Publishing

Journal of Physics: Conference Series 3350 (2026) 012050

doi:10.1088/1742-6596/3350/1/012050

The optimization objective of this stage is to minimize the standard cross-entropy loss:
Lcls = −

C
X

yc log(ŷc )

(13)

c=1

### 4. Experimental Analysis
### 4.1 Dataset and Experimental Settings
Since public real data are scarce in the field of space target intention recognition, this paper
constructs a simulation dataset based on C-W dynamics and the Fedele group motion model.
The scenario is set in a low Earth orbit (LEO) with an altitude of 500km. Each sample contains
a fixed number of targets, N = 10. The number of formation members NF is randomly sampled
from [3, 10], and the remaining targets are background targets undergoing free drift. A total
of 24, 000 samples are generated, with 2, 000 samples for each intention class. All targets are
initialized near the observation boundary 100km away from the observer. The observation
duration of each sample is one orbital period T , and the sampling interval is ∆t = 120s. The
dataset is randomly divided into training, validation, and test sets at a ratio of 8 : 1 : 1. The
experiments are conducted on a computer equipped with an NVIDIA GeForce RTX 4060 GPU
and 32 GB memory. The software environment is Python 3.13. The model is developed based
on the PyTorch framework, version 2.9.0.
Accuracy, precision, recall, and F1-score are used as common evaluation metrics for the
classification task.
### 4.2 Results of the Relation Inference Network
To verify the effectiveness of the symmetric consistency regularization term Lsym , the encoder
inference capability is compared with and without this constraint. The results are shown in
Table 1. Without the symmetry constraint, the model obtains a very high recall of 98.41%
but a low precision of 77.80%. This indicates that the unconstrained model tends to predict
as many edges as possible to minimize reconstruction error. It can easily misclassify random
proximity between interference targets as cooperative edges, resulting in a dense graph with
false-positive connections. After the symmetry constraint is introduced, the model is forced to
search for strong bidirectionally consistent interaction evidence. It removes many one-way false
connections with almost no loss of recall, and significantly improves precision and F1-score.
Table 1. Effect of symmetric consistency regularization on the performance of the relation
inference network
Experimental setting

Accuracy

Precision

Recall

F1-score

w/o symmetry constraint
w/ symmetry constraint

0.8628
0.9844

0.7780
0.9765

0.9841
0.9903

0.8690
0.9834

As shown in Fig. 6, the symmetry constraint significantly improves model performance. In
the initial training stage, the rapid decrease in Lsym indicates that the network is quickly internalizing the symmetry rule of control-induced interactions. At the same time, the accuracy
of the constrained model increases more steeply and remains higher than that of the unconstrained model. As Lsym stabilizes at a low level, the peak accuracy of the constrained model
reaches about 98.44%, while the unconstrained model stagnates near 86%. This strong correlation confirms that imposing physical consistency on the inferred interaction graph can effectively
9

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 010](pages/page-010.jpg)

</details>

---

## PDF page 011

[原版页面图（第 11 页）](pages/page-011.jpg)

2026 International Conference on Space Science and Technology

IOP Publishing

Journal of Physics: Conference Series 3350 (2026) 012050

doi:10.1088/1742-6596/3350/1/012050

eliminate one-way false connections caused by noise and generate a higher-quality latent graph
structure.
2000

1.0

1750
0.9

1500

Train Symmetry Loss
Validation Symmetry Loss
0.8
Train Accuracy (w/ Symmetry)
Validation Accuracy (w/ Symmetry)
Train Accuracy (w/o Symmetry)
Validation Accuracy (w/o Symmetry)

Accuracy

Symmetry Loss

1250
1000
750

0.7
500
250

0.6

0
0

10

20

Epochs

30

40

50

Figure 6. Evolution of symmetry loss and relation inference accuracy during relation inference
network training

### 4.3 Experimental Results of the Intention Recognition Network
Based on the adjacency matrix A output by the first-stage relation inference network, the secondstage intention recognition network is trained. This stage is trained for 100 epochs. Adam is
selected as the optimizer, the weight decay coefficient is set to 1 × 10−4 , and the dropout rate is
0.5. Following the experimental settings of He et al. [11], four models, namely BP, BiLSTM-Att,
BiGRU-SA, and TCN-SA, are selected as baselines. All baseline models are tuned on the same
dataset. It should be noted that these baselines are essentially designed for sequential data. They
usually flatten multi-target observation sequences as input and lack explicit modeling capability
for spatial graph structures. Preliminary experimental results show that if only raw observation
data are used, these baselines cannot capture changes in relative configurations among formation
members, leading to very low intention recognition accuracy. To ensure fair comparison, two
key measures are adopted. First, feature augmentation (FA) is used. In the data preprocessing
stage, the geometric centroid of all observed targets is computed at each time step. The absolute
state of each target is then subtracted by the centroid state to obtain relative features. These
additional six-dimensional features are concatenated with the original feature vector and used
as the augmented input for baseline models. Second, the training duration is extended. Since
the baselines lack graph inductive bias, they converge much more slowly than RA-STGCN when
processing high-dimensional spatial-temporal data. To ensure that the baseline models fully
converge and reach their best performance, the training duration of all comparison models is
increased to 1000 epochs, much longer than the 100 epochs used for RA-STGCN.
Figure 7 shows the effect of feature augmentation on model performance. Without augmentation, the baseline models almost fail. After relative features are introduced, their performance
improves significantly. It is worth noting that RA-STGCN achieves the best performance using
only raw inputs. After additional relative features are introduced, its accuracy decreases slightly.
10

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 011](pages/page-011.jpg)

</details>

---

## PDF page 012

[原版页面图（第 12 页）](pages/page-012.jpg)

2026 International Conference on Space Science and Technology

IOP Publishing

Journal of Physics: Conference Series 3350 (2026) 012050

doi:10.1088/1742-6596/3350/1/012050

This phenomenon indicates that the built-in EdgeConv module can efficiently extract high-level
relative geometric features from the graph structure. Explicitly concatenating low-level features
instead introduces redundant information and increases the risk of fitting noise.

100

Without FA
With FA

98.9% 98.3%

80
Test Accuracy (%)

83.3%

81.2%
73.4%
57.8%

60

57.5%
49.4%

40

40.7%

35.8%

20

0

BiLSTM-Att

BP

BiGRU-SA
Models

TCN-SA

RA-STGCN

Figure 7. Accuracy comparison between baseline models and RA-STGCN before and after
feature augmentation

### 4.4 Ablation Study
To verify the effectiveness of each key module in the RA-STGCN architecture, a set of ablation
experiments is designed. The baseline model is set as a standard ST-GCN architecture with
a fully connected adjacency matrix. EdgeConv, RI, Dilated TCN, and TAM are then added
sequentially on the basis of the previous experiment. All models are trained with the same
hyperparameters. The final results are summarized in Table 2.
Table 2. Results of ablation experiments
Module

Accuracy

Precision

Recall

F1-score

Baseline
+ EdgeConv
+ RI
+ Dilated TCN
+ TAM

0.3571
0.5929
0.8888
0.9604
0.9704

0.3370
0.5941
0.8944
0.9614
0.9709

0.3571
0.5929
0.8888
0.9604
0.9704

0.3187
0.5886
0.8879
0.9603
0.9703

The experimental results clearly show the contribution of each module. Without targeted
design, the baseline model reaches only 35.71% accuracy, indicating that a fully connected graph
cannot handle interference in mixed observation scenarios. After EdgeConv is introduced, the
11

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 012](pages/page-012.jpg)

</details>

---

## PDF page 013

[原版页面图（第 13 页）](pages/page-013.jpg)

2026 International Conference on Space Science and Technology
Journal of Physics: Conference Series 3350 (2026) 012050

IOP Publishing
doi:10.1088/1742-6596/3350/1/012050

accuracy increases to 59.29%, demonstrating that explicit aggregation of relative spatial features is essential for distinguishing formation geometric configurations. The most significant
performance gain appears after RI is introduced, with the accuracy rising sharply to 88.88%.
This result strongly confirms that accurately inferring the latent interaction topology and isolating interference targets are prerequisites for effective recognition in the presence of background
targets. By replacing ordinary convolution with Dilated TCN, the model captures long-term
dependencies through an enlarged temporal receptive field, and the accuracy further increases
to 96.04%. TAM adaptively focuses on key frames and raises the final accuracy to 97.04%,
achieving strong performance on the non-cooperative formation intention recognition task.
### 4.5 Visualization Analysis
Figure 8 compares the confusion matrices of RA-STGCN and TCN-SA, the best-performing
baseline model. From the heatmap distributions in 8a and 8b, several blurred clusters can be
observed around the main diagonal of the TCN-SA confusion matrix. TCN-SA can recognize
the overall orbital motion mode of the formation to some extent. However, when facing similar
combinations that share the same orbital motion mode but differ in spatial geometric configuration, its feature extraction capability is insufficient for discrimination. The predicted labels are
therefore dispersed among several related neighboring classes. In contrast, the prediction heat
of RA-STGCN is concentrated along the main diagonal, showing higher classification precision.

(a) TCN-SA

(b) RA-STGCN

Figure 8. Comparison of confusion matrices between TCN-SA and RA-STGCN

### 5. Conclusion
This paper addresses the unknown topology and feature extraction problems in non-cooperative
spacecraft formation intention recognition, and proposes an RA-STGCN model. The method
first introduces a relation inference network with symmetric consistency regularization to reconstruct the latent interaction graph from mixed observations in an unsupervised manner, thereby
achieving structured isolation of background interference. On this basis, EdgeConv and Dilated
TCN are combined to effectively extract spatial and temporal formation features, and the final recognition accuracy reaches 97.04%. Comparative experiments with mainstream intention

12

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 013](pages/page-013.jpg)

</details>

---

## PDF page 014

[原版页面图（第 14 页）](pages/page-014.jpg)

2026 International Conference on Space Science and Technology
Journal of Physics: Conference Series 3350 (2026) 012050

IOP Publishing
doi:10.1088/1742-6596/3350/1/012050

recognition models such as LSTM and TCN-SA verify the superiority of RA-STGCN. The experiments show that even when baseline models are given manual feature augmentation and a much
longer training duration, the proposed model still achieves a clear lead in recognition accuracy
due to its stronger inductive bias. The ablation study further confirms that the RI module and
EdgeConv operator are decisive factors for improving model capability. Visualization analysis
based on confusion matrix heat distributions directly reveals the configuration discrimination
accuracy of the model under similar motion modes, proving that RA-STGCN can effectively
suppress misclassification among neighboring classes.
Future work will focus on improving the adaptability of the model to dynamic graphs, so
as to handle more complex scenarios with real-time changes in the number of nodes, such as
multi-formation cooperation and member reorganization.
### Acknowledgments
This research is supported by the State Key Laboratory of High-Efficiency Reusable Aerospace
Transportation Technology (No. RATT-KF03-2025010) and the Key Laboratory of Intelligent
Space TTC&O (Space Engineering University), Ministry of Education (No. CYK2025-01-07).
### References
[1] Yuan L, Jiang TT. Review on intelligent autonomous control for spacecraft confronting
orbital threats. Acta Automatica Sinica. 2023;49(2):229-45.
[2] Cao XY, Ning X, Liu SY, Lian XB, Wang HY, Chen F, et al. Spacecraft intelligent orbital
game technology: A review. Chinese Journal of Aeronautics. 2025;38(6):103480.
[3] Wang BC, Li S, Mu JZ, Hao XL, Zhu WS, Hu JQ. Research advancements in key technologies for space-based situational awareness. Space: Science & Technology. 2022;2022.
[4] Sun QB, Dang ZH. Deep neural network for non-cooperative space target intention recognition. Aerospace Science and Technology. 2023;142:108681.
[5] Zhang HL, Luo JJ, Gao Y, Ma WH. An intention inference method for the space
non-cooperative target based on BiGRU-Self Attention. Advances in Space Research.
2023;72(5):1815-28.
[6] Sun QB, Zhao LR, Tang SY, Dang ZH. Orbital motion intention recognition for space
non-cooperative targets based on incomplete time series data. Aerospace Science and Technology. 2025;158:109912.
[7] Yuan WZ, Xia QC, Qian HY, Qiao BB, Xu JW, Xiao B. An intelligent hierarchical recognition method for long-term orbital maneuvering intention of non-cooperative satellites.
Advances in Space Research. 2025;75(6):5037-50.
[8] Li JS, Yang Z, Luo YZ. Intention inference for space targets using deep convolutional neural
network. Advances in Space Research. 2025;75(2):2184-200.
[9] Liu GP, Zhang SJ. A survey on formation control of small satellites. Proceedings of the
IEEE. 2018;106(3):440-57.
[10] Chen DH, He JY, Liu XC, Liao WH. Review on Relative Trajectory Optimization Methods
for Spacecraft Formation Flying. Journal of Astronautics. 2024;45(03):325-40.

13

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 014](pages/page-014.jpg)

</details>

---

## PDF page 015

[原版页面图（第 15 页）](pages/page-015.jpg)

2026 International Conference on Space Science and Technology
Journal of Physics: Conference Series 3350 (2026) 012050

IOP Publishing
doi:10.1088/1742-6596/3350/1/012050

[11] He C, Luo JJ, Yang ZQ, Jing ZH. Intention recognition for spacecraft formation based on
two-layer temporal convolutional network-self attention. Aerospace Science and Technology.
2025;158:109939.
[12] Tong XD, Cai H, Hu AD, Zhang JR. Intention Recognition of Maneuvering Spacecraft Cluster Using MIC-Net. IEEE Transactions on Aerospace and Electronic Systems.
2025;61(5):13286-304.
[13] Clohessy W, Wiltshire R. Terminal guidance system for satellite rendezvous. Journal of
the Aerospace Sciences. 1960;27(9):653-8.
[14] Fedele G, D’Alfonso L. A kinematic model for swarm finite-time trajectory tracking. IEEE
transactions on cybernetics. 2018;49(10):3806-15.
[15] Fedele G, D’Alfonso L, Gazi V. A generalized Gazi–Passino model with coordinate-coupling
matrices for swarm formation with rotation behavior. IEEE Transactions on Control of
Network Systems. 2022;9(3):1227-37.
[16] Kipf T, Fetaya E, Wang KC, Welling M, Zemel R. Neural relational inference for interacting
systems. In: Proceedings of the 35th International Conference on Machine Learning. vol. 80.
PMLR; 2018. p. 2688-97.
[17] Chen SY, Wang JH, Li GQ. Neural relational inference with efficient message passing mechanisms. Proceedings of the AAAI Conference on Artificial Intelligence. 2021;35(8):7055-63.
[18] Yan SJ, Xiong Y, Lin DH. Spatial Temporal Graph Convolutional Networks for SkeletonBased Action Recognition. Proceedings of the AAAI Conference on Artificial Intelligence.
2018;32(1):7444-52.
[19] Wang Y, Sun YB, Liu ZW, Sarma SE, Bronstein MM, Solomon JM. Dynamic graph cnn
for learning on point clouds. ACM Transactions on Graphics. 2019;38(5):1-12.

14

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 015](pages/page-015.jpg)

</details>

---

