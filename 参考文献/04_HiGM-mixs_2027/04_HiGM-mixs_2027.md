# HiGM-mixs: A lightweight and efficient method for orbital motion intention recognition of non-cooperative space targets

- DOI: [ 10.1016/j.ast.2026.113765 ](https://doi.org/10.1016/j.ast.2026.113765)
- 原始文件：`HiGM-mixs A lightweight and efficient method for orbital motion intention recognition of non-cooper-Wang 等 -2027.pdf`
- PDF 页数：18
- 转换方式：按原 PDF 页序提取英文文本；公式、图表和排版请与对应的原版页图或 [固定宽度文本](layout.txt) 交叉核对。

> 自动格式转换，非翻译、非摘要。标题与页码导航为转换时添加。原文的疑点未作改写；数学上下标、表格行列和阅读顺序可能有提取误差。

## 页面导航

[p. 1](#pdf-page-001) · [p. 2](#pdf-page-002) · [p. 3](#pdf-page-003) · [p. 4](#pdf-page-004) · [p. 5](#pdf-page-005) · [p. 6](#pdf-page-006) · [p. 7](#pdf-page-007) · [p. 8](#pdf-page-008) · [p. 9](#pdf-page-009) · [p. 10](#pdf-page-010) · [p. 11](#pdf-page-011) · [p. 12](#pdf-page-012) · [p. 13](#pdf-page-013) · [p. 14](#pdf-page-014) · [p. 15](#pdf-page-015) · [p. 16](#pdf-page-016) · [p. 17](#pdf-page-017) · [p. 18](#pdf-page-018)

## PDF page 001

[原版页面图（第 1 页）](pages/page-001.jpg)

Aerospace Science and Technology 180 (2027) 113765

Contents lists available at ScienceDirect

Aerospace Science and Technology
journal homepage: www.elsevier.com/locate/aescte

HiGM-mixs: A lightweight and eﬃcient method for orbital motion
intention recognition of non-cooperative space targets
Yuhang Wang
a

a,b , Yuhan Liu

a , Pengyu Wang

a,b,∗, Yanning Guo

a,b , Robert Fonod c

Department of Control Science and Engineering, Harbin Institute of Technology, Harbin, 150001, China

b Zhengzhou Advanced Research Institute, Harbin Institute of Technology, Zhengzhou, 450000, China
c

School of Architecture, Civil and Environmental Engineering, École Polytechnique Fédérale de Lausanne, Lausanne, CH-1015, Switzerland

a r t i c l e

i n f o

Communicated by Dr Chen Anthony Siming
Keywords:
Non-cooperative space targets
Intention recognition
Deep learning
Hierarchical time-series architecture

a b s t r a c t
Accurate intention recognition of non-cooperative space targets is critical for spacecraft on-orbit safety, yet existing methods struggle to balance accuracy and model eﬃciency under onboard computational constraints. This
paper proposes a lightweight method for orbital motion intention recognition based on short-window relativemotion observations. First, a physics-guided grouped feature encoder organizes relative-motion variables according to their roles in conﬁguration evolution. Based on this encoder, a lightweight grouped mixer model,
termed GM-mixs, is developed to capture temporal dependencies and feature interactions with low computational complexity. Furthermore, a hierarchical extension, termed HiGM-mixs, employs a dual-branch design
to jointly exploit raw local motion details and physics-trend information, thereby enhancing local feature extraction and robustness. In addition, a phase-consistent sampling strategy is proposed to improve cross-orbit
generalization, while TH relative-motion dynamics are used to evaluate the applicability of HiGM-mixs under
eccentric reference-orbit conditions. Finally, extensive experiments demonstrate that HiGM-mixs achieves the
highest recognition accuracy of 99.49% among all compared models while using only 25.19% of the parameters
of the smallest recurrent or attention-based baseline model.

### 1. Introduction
The rapid advancement of aerospace technology in recent years has
accelerated the exploitation of space resources, while also increasing the
complexity of the near-Earth orbital environment [1–3]. Consequently,
Space Situational Awareness (SSA) has evolved from basic orbit determination to a comprehensive intelligence framework required to ensure
space ﬂight safety [4]. Modern SSA encompasses not only the tracking of space debris and active payloads but also the autonomous perception of target behaviors during complex rendezvous and proximity operations [5]. The evolution rate of the space security environment has surpassed the defense thresholds of traditional orbital early
warning systems. Existing early warning mechanisms based primarily
on collision probability assessment provide limited information about
the orbital motion intentions of unknown targets [6], motivating the
development of enhanced behavior-awareness capabilities. Therefore,
accurate orbital motion intention recognition of non-cooperative space
targets is crucial for ensuring the safe on-orbit operation of spacecraft
and can provide essential motion evidence for subsequent task intention
inference.

Intention recognition has attracted considerable research attention
in the ﬁeld of artiﬁcial intelligence. Conventional intention recognition
methods include evidence theory [7,8], expert systems [9], Bayesian
networks [10,11], and template matching [12]. These methods require
substantial prior knowledge and are highly dependent on manually designed features, thereby limiting their generalization capability. With
the rise of deep learning technology [13], intention recognition research has increasingly shifted toward neural network-based methods
that learn representations directly from data. Recent studies have explored sequence-oriented architectures (e.g., recurrent networks and
Transformers) and data augmentation strategies to capture temporal dynamics in intention-related behaviors [14,15].
Intention recognition of non-cooperative space targets can be naturally treated as a time series classiﬁcation task, in which intentions
are inferred from sequential observations of the target states. Accordingly, recent studies on space non-cooperative target intention recognition have increasingly explored data-driven sequence modeling methods
[16,17].
Recent studies have investigated intention recognition for noncooperative space targets, covering both traditional machine learning

∗ Corresponding author.

E-mail addresses: 26b304031@stu.hit.edu.cn (Y. Wang), yhliu@hit.edu.cn (Y. Liu), wangpy@hit.edu.cn (P. Wang), guoyn@hit.edu.cn (Y. Guo),
robert.fonod@ieee.org (R. Fonod).
https://doi.org/10.1016/j.ast.2026.113765
Received 3 March 2026; Received in revised form 9 August 2026; Accepted 8 September 2026
Available online 10 September 2026
1270-9638/© 2026 Elsevier Masson SAS. All rights are reserved, including those for text and data mining, AI training, and similar technologies.

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 001](pages/page-001.jpg)

</details>

---

## PDF page 002

[原版页面图（第 2 页）](pages/page-002.jpg)

Aerospace Science and Technology 180 (2027) 113765

Y. Wang, Y. Liu, P. Wang et al.

approaches and deep neural network methods. In [18], an HMM-variant
probabilistic sequence model (GMM–HMM) is employed for intention
recognition. In [19], a random-forest ensemble method is applied using motion features. More recently, deep learning has been increasingly
adopted for intention recognition [13]. In [20], a geometry-based representation of relative motion is obtained based on the Clohessy–Wiltshire
(CW) equations and fed into a deep neural network (DNN) classiﬁer for
intention recognition. In [21], motion data are converted into imagebased representations and recognized using a convolutional neural network (CNN). Motivated by the success of attention-based Transformers
in time-series modeling [22,23], subsequent studies have incorporated
self-attention mechanisms and Transformer components into models
for intention recognition of non-cooperative space targets. Speciﬁcally,
some works treat the task as sequence modeling and combine temporal modules such as gated recurrent units (GRUs) and long short-term
memory (LSTM) networks with attention mechanisms, including a bidirectional GRU (BiGRU) with self-attention [24–26], a CNN–LSTM with
self-attention under multi-constraint settings [27], and hybrid architectures integrated with the Transformer [28,29]. In addition, large language model (LLM)-based frameworks have been proposed to support
intention recognition using multi-source information and prompt-driven
inference [30]. Related recent studies have further investigated longterm orbital maneuver intention recognition for non-cooperative satellites [31] and intention recognition for maneuvering spacecraft clusters
[24].
It can be observed that many recent models for intention recognition of non-cooperative space targets seek to improve accuracy by stacking multiple components (e.g., convolutional/recurrent blocks with selfattention or Transformer modules), which often increases architectural
complexity and computational cost. Particularly, some models employing attention mechanisms and Transformer may introduce more prior
constraints due to the design of positional encoding or attention heads,
thereby potentially introducing redundant components that limit the
model’s generalization ability in complex scenarios. Studies [32,33]
have shown that Transformer-based models do not consistently outperform simpler models on widely used time-series forecasting benchmarks.
To reduce the architectural complexity and computational cost of
existing methods while improving recognition performance and generalization, this paper proposes a lightweight method for orbital motion
intention recognition of non-cooperative space targets from short observation windows. First, a physics-guided grouped feature encoder is
designed to organize diﬀerent orbital variables according to their physical relationships during orbital conﬁguration evolution. Multilayer perceptron (MLP)-based mixing has shown promising performance in time
series modeling [34,35]. Building on this encoding mechanism and MLPbased mixing, a lightweight grouped mixer model, termed GM-mixs, is
developed for orbital motion intention recognition from short observation windows.
Inspired by the eﬀectiveness of hierarchical modeling in sequential learning [36,37], we introduce a dual-branch design into the lowlevel module and incorporate hierarchical modeling into the proposed
architecture. Based on this design, a hierarchical extension of GMmixs, termed HiGM-mixs, is developed. It enhances local feature extraction and robustness under short-window setting. Speciﬁcally, each local
chunk consists of a raw motion sequence branch and a physics-trend
sequence branch, so that raw local motion details and stable physicstrend information can be jointly exploited. The resulting chunk-level
features are then aggregated at a higher level for orbital motion intention recognition. Furthermore, the generalization capability of HiGMmixs is investigated across diﬀerent orbital regimes and under eccentric
reference-orbit conditions. The main contributions of this work are as
follows:

Fig. 1. Observation scenario for short-window orbital motion intention recognition of a non-cooperative space target.

physically related groups according to their roles in conﬁguration
evolution and performs temporal and cross-group interaction modeling with simple MLP-based modules, thereby maintaining a compact
architecture with low computational cost.
2. By incorporating a hierarchical dual-branch chunk modeling architecture, HiGM-mixs is further developed. It jointly models raw local motion information and physics-trend information to strengthen
local representation and robustness under short-window conditions
while preserving a lightweight architecture.
3. A phase-consistent sampling strategy is proposed to improve crossorbit generalization without additional training. Furthermore, the
TH relative-motion dynamics for eccentric reference orbits are used
to analyze the eccentricity-induced conﬁguration evolution and
recognition results, thereby evaluating the applicability and limitations of HiGM-mixs under eccentric reference-orbit conditions.
The rest of this paper is organized as follows. Section 2 formulates
the orbital motion intention recognition problem and deﬁnes the associated conﬁguration label space. Section 3 presents the proposed HiGMmixs model for orbital motion intention recognition. Section 4 presents
the experimental setup and evaluates the proposed models through
comparative experiments. Section 5 summarizes the methodology and
results.
### 2. Problem statement
In this section, we formulate the orbital motion intention recognition
problem and deﬁne the intention space adopted in this work, following existing studies on space target intention recognition [26,28,30].
Speciﬁcally, ﬁfteen in-plane relative-motion geometric conﬁgurations
are adopted to deﬁne the conﬁguration label space for this task. These
labels represent the target’s orbital motion intention considered in this
study.
### 2.1. Problem formulation
This study addresses orbital motion intention recognition of a single non-cooperative space target from short observation windows in an
orbital rendezvous scenario. The rendezvous described here refers to
scenarios where non-cooperative targets exhibiting anomalous orbital
behavior approach the observer spacecraft. This scenario setting follows
the rendezvous scenario considered in [26].
The scenario considered in this study is shown in Fig. 1. In this scenario, the observing spacecraft 𝑆 follows its nominal orbit and does
not maneuver under normal conditions. The spacecraft 𝑆 is assumed
to carry onboard sensors (e.g., optical or radar tracking) that provide
target relative measurements within a ﬁnite detection range. The required relative information is obtained from these measurements and

1. A physics-guided lightweight grouped mixer model, termed GMmixs, is proposed for orbital motion intention recognition from short
observation windows. It organizes the relative-position variables into
2

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 002](pages/page-002.jpg)

</details>

---

## PDF page 003

[原版页面图（第 3 页）](pages/page-003.jpg)

Aerospace Science and Technology 180 (2027) 113765

Y. Wang, Y. Liu, P. Wang et al.

Fig. 3. Schematic diagram of the ECI and LVLH coordinate systems.

deﬁnitions have been reported in [38]. In the present work, the adopted
in-plane label space with 15 types is built on the existing 19 in-plane
types reported in the literature. The 15-type label space is obtained by
merging several geometrically similar types.
The recognition task considered here focuses on the relative motion of the target within a short observation window. Within this window, the target relative trajectory is governed by natural orbital dynamics and does not include controlled maneuvers. Under this setting, the
short-window observation time series corresponds to a relatively stable
relative-motion geometric conﬁguration. If a maneuver occurs within
the window, the current observation sequence will no longer satisfy the
non-maneuvering assumption. Therefore, the recognition result needs
to be updated using subsequent observation windows.
To facilitate the description of the relative motion between spacecraft 𝑆 and target 𝑇 , two coordinate systems are introduced here, as
shown in Fig. 3. To describe the inertial position of a spacecraft, the
Earth-Centered Inertial (ECI) coordinate system is introduced. To describe the relative motion between the target and the spacecraft, the
Local-Vertical Local-Horizontal (LVLH) coordinate system is introduced.
These two coordinate systems jointly establish the description framework for spacecraft motion in space. The Earth and both spacecraft are
treated as point masses, and the separation between 𝑆 and 𝑇 is assumed
to be much smaller than the distance from 𝑆 to the center of the Earth.
The ECI coordinate system is used as an inertial reference for dynamics analysis. The LVLH coordinate system establishes a local reference
system for speciﬁc satellite orbits.
√
The mean motion of spacecraft 𝑆 in this scenario is 𝑛 = 𝜇∕𝑎3 ,
where 𝜇 is Earth’s standard gravitational parameter and 𝑎 is the spacecraft orbital radius. The relative position of 𝑇 is deﬁned as (𝑥, 𝑦, 𝑧) in
the LVLH coordinate system centered at spacecraft 𝑆. The governing
equations of relative motion are given by [39]:

Fig. 2. Workﬂow of the proposed short-window orbital conﬁguration recognition method.

standard state estimation. As the non-cooperative target 𝑇 approaches
𝑆, a sequence of observations is collected over time for subsequent intention recognition. In practical scenarios, the target 𝑇 may approach
the observer spacecraft 𝑆 through natural drift or maneuvers. In this paper, the term non-cooperative means that the target does not share its
state, objective, or control information with the observer spacecraft. The
recognition task considered in this work focuses on non-maneuvering
short observation windows, where the relative trajectory is mainly governed by orbital dynamics. If a maneuver occurs within an observation window, the recognition result can be updated using a new rolling
observation window after the maneuver-induced trajectory change is
observed.
The recognition problem can be formulated as a mapping from shortwindow observation time series to predeﬁned relative-motion geometric conﬁguration labels. Let the relative-motion geometric conﬁguration
label space be 𝐺𝑅 = {𝑝𝑖 ∣ 𝑖 ∈ 𝕀15
}. Given the observation time series  ,
1
the recognition model outputs the predicted relative-motion geometric
conﬁguration label:
𝑝̃ = 𝑓 ( ), 𝑝̃ ∈ 𝐺𝑅

(1)

In a broader intention-analysis framework, the predicted conﬁguration label may be combined with complementary multi-source information through an interpretation mapping or inference model Γ(⋅) to infer
a higher-level task-intention hypothesis:
(
)
𝐼̂ = Γ 𝑝,
̃ 𝐜𝑚 , 𝐼̂ ∈ 𝑆𝐼𝐺
(2)

⎧𝑥̈ − 2𝑛𝑦̇ − 3𝑛2 𝑥 = 0
⎪
⎨𝑦̈ + 2𝑛𝑥̇ = 0
⎪
2
⎩𝑧̈ + 𝑛 𝑧 = 0

where 𝑝̃ denotes the predicted relative-motion geometric conﬁguration
label, 𝐜𝑚 denotes complementary multi-source information, and 𝐼̂ denotes the higher-level intention obtained from this conﬁguration label.
The development and validation of Γ(⋅) are beyond the scope of this
study; the present work focuses on learning 𝑓 (⋅) for orbital motion intention recognition from short observation windows. The overall recognition workﬂow is shown in Fig. 2.

(3)

The analytical solution of the CW equations is as follows:
⎧
⎪𝑥(𝑡) = 𝐴 ⋅ sin 𝑛𝑡 − 𝐵 ⋅ cos 𝑛𝑡 + 𝐶
⎪𝑦(𝑡) = 2𝐵 ⋅ sin 𝑛𝑡 + 2𝐴 ⋅ cos 𝑛𝑡 + 𝐷 ⋅ 𝑡 + 𝐸
⎪
⎪𝑧(𝑡) = 𝐹 ⋅ sin 𝑛𝑡 + 𝐺 ⋅ cos 𝑛𝑡
⎨
̇ = 𝑛𝐵 ⋅ sin 𝑛𝑡 + 𝑛𝐴 ⋅ cos 𝑛𝑡
⎪𝑥(𝑡)
⎪𝑦(𝑡)
̇ = −2𝑛𝐴 ⋅ sin 𝑛𝑡 + 2𝑛𝐵 ⋅ cos 𝑛𝑡 + 𝐷
⎪
⎪𝑧(𝑡)
̇ = −𝑛𝐺 ⋅ sin 𝑛𝑡 + 𝑛𝐹 ⋅ cos 𝑛𝑡
⎩

### 2.2. Intention space
Before constructing the recognition model, the conﬁguration label
space used in this task should be speciﬁed. In the present work, this
deﬁnition follows prior studies on space target intention modeling [26,
28,30]. For non-cooperative space targets, related-motion conﬁguration
3

(4)

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 003](pages/page-003.jpg)

</details>

---

## PDF page 004

[原版页面图（第 4 页）](pages/page-004.jpg)

Aerospace Science and Technology 180 (2027) 113765

Y. Wang, Y. Liu, P. Wang et al.

Fig. 4. Geometric conﬁgurations of relative motion for non-cooperative space targets, summarized from [26].

decoupled from the motion in the 𝑥 − 𝑦 plane in the relative motion
model. Accordingly, the orbital motion intention recognition task considered in this work is formulated primarily in terms of the geometric
patterns in the 𝑥 − 𝑦 plane.
Following the feature-point-based conﬁguration characterization in
[26], we adopt the same approach to distinguish diﬀerent in-plane relative motion conﬁgurations. See [26] for details. The resulting relative
motion conﬁgurations used in this work are shown in Fig. 4.
To illustrate the potential role of the recognized conﬁgurations in
subsequent task-intention inference, a conceptual interpretation of the
geometric conﬁguration labels is provided below. This mapping summarizes the task intention into three categories: ﬂy-by observation, ﬂyaround observation, and station-keeping. Each task-intention category
may be associated with several relative-motion geometric conﬁgurations. The mapping is as follows:

where
⎧𝐴 = 𝑥̇ 0
𝑛
⎪
⎪𝐵 = 2 𝑦̇ 0 + 3𝑥0
(𝑛
)
⎪
⎪𝐶 = 2 2𝑥0 + 𝑦̇ 0
𝑛
⎪
(
)
⎨𝐷 = −3 𝑦̇ 0 + 2𝑛𝑥0
⎪
2
⎪𝐸 = 𝑦0 − 𝑛 𝑥̇ 0
⎪
𝑧̇ 0
⎪𝐹 = 𝑛
⎪𝐺 = 𝑧
0
⎩

(5)

and [𝑥0 , 𝑦0 , 𝑧0 , 𝑥̇ 0 , 𝑦̇ 0 , 𝑧̇ 0 ]⊤ denotes the state of the non-cooperative target
𝑇 in the LVLH coordinate system at time 𝑡0 .
It should be noted that the CW equations are derived under the assumption of a circular reference orbit. Therefore, the CW-based relativemotion representation used in this work is primarily formulated for
short-window relative motion around near-circular reference orbits. As
the eccentricity of the reference orbit increases, variations in the orbital angular rate become more pronounced. In this case, model mismatch between the CW-based representation and the actual eccentricorbit dynamics may cause the observed relative-motion geometry to
deviate from the nominal conﬁguration associated with the same initial condition. For high-eccentricity scenarios, model predictions should
therefore be evaluated against the actual relative-motion geometry
rather than solely against the nominal CW-based labels. Further analysis
of eccentricity-induced conﬁguration evolution and the corresponding
recognition results is provided in Appendix A.
According to the spacecraft relative motion equations, the relative
motion of a space target is a three-dimensional motion with multiple
coupled variables. In this work, we focus on the in-plane relative motion. This is because in the CW model, the motion along the 𝑧 axis is

1. Fly-by observation: Encompasses two intention types: forward approach observation (𝑝1 , 𝑝3 , 𝑝6 ) and backward approach observation
(𝑝2 , 𝑝4 , 𝑝8 ), which may be associated with tasks such as orbit analysis.
### 2. Fly-around observation: Includes three intention types: long-term
ﬂy-around observation (𝑝9 ), drip-shaped ﬂy-around observation
(𝑝5 , 𝑝7 ), and spiral-shaped ﬂy-around observation (𝑝14 , 𝑝15 ), primarily serving tasks such as persistent monitoring.
### 3. Station-keeping: Covers two intention types: ﬁxed-point tracking
(𝑝12 , 𝑝13 ) and hovering following (𝑝10 , 𝑝11 ), which may be associated
with tasks such as stationary assessment and ﬁxed-point observation.
The above relative motion trajectory shapes are only considered in
the orbital plane, without accounting for motion in the 𝑧-axis direction.
Therefore, when motion in the z-axis direction is considered, a complete
ﬂy-around motion may not be achievable. However, given the complexity of three-dimensional motion and the conservatism in defensive strat4

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 004](pages/page-004.jpg)

</details>

---

## PDF page 005

[原版页面图（第 5 页）](pages/page-005.jpg)

Aerospace Science and Technology 180 (2027) 113765

Y. Wang, Y. Liu, P. Wang et al.

Fig. 5. Mapping from geometric conﬁguration labels to higher-level intention.

Fig. 6. Schematic diagram of GM-mixs and HiGM-mixs.

egy decision-making, we do not delve into this scenario in detail. The
conceptual task-intention space for target 𝑇 is shown in Fig. 5 and is
deﬁned as follows:
𝑆𝐼𝐺 = {𝐼𝑖 ∣ 𝑖 ∈ 𝕀71 }

guided grouped mixer architecture, as shown in Fig. 6. The proposed
method consists of three components: a physics-guided grouped feature
encoder, a stack of global mixer layers, and a classiﬁcation head. The
resulting ﬂat model is referred to as GM-mixs. Let the input sequence be
denoted by:
[
]T
 = 𝑿 1 , 𝑿 2 , … , 𝑿 𝑙 ∈ ℝ𝑙×𝑜
(7)

(6)

where 𝐼𝑖 denotes the 𝑖th task-intention category in 𝑆𝐼𝐺 .
Remark 1. The seven major categories and their associated intention
descriptions are introduced as a higher-level taxonomy to facilitate interpretation in the non-cooperative context. In our implementation and
experiments, the recognition task is performed at the geometric conﬁguration level: the model predicts one of the predeﬁned 15 relative-motion
geometric conﬁguration labels {𝑝𝑖 }. The taxonomy is only used to map
these conﬁguration-level outputs to higher-level intention hypotheses
when needed.

where 𝑙 is the sequence length and 𝑜 is the feature dimension at each
time step. In batched form, the input is denoted by  ∈ ℝ𝑏×𝑙×𝑜 , where 𝑏
denotes the batch size. In GM-mixs, the input at each time step consists
only of the relative position variables in the LVLH frame:
[
]T
𝑿 𝑡 = 𝑥 𝑡 , 𝑦 𝑡 , 𝑧 𝑡 ∈ ℝ3
(8)
thus 𝑜 = 3. In particular, the in-plane motion components (𝑥𝑡 , 𝑦𝑡 ) mainly
characterize the planar geometric evolution of the relative trajectory,
whereas the out-of-plane component 𝑧𝑡 reﬂects the cross-track deviation.
The motion conﬁgurations to be recognized in this work are primarily
determined by the relative motion pattern in the 𝑥 − 𝑦 plane and are
only weakly related to the variation along the 𝑧-direction. Therefore,
treating these variables in a fully uniform manner at the input stage
may weaken the representation of physically meaningful correlations.

### 3. Orbital motion intention recognition model
### 3.1. Overall architecture
To achieve lightweight and eﬃcient orbital motion intention recognition from orbital time series data, this section presents a physics5

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 005](pages/page-005.jpg)

</details>

---

## PDF page 006

[原版页面图（第 6 页）](pages/page-006.jpg)

Aerospace Science and Technology 180 (2027) 113765

Y. Wang, Y. Liu, P. Wang et al.

Fig. 7. Schematic diagram of the physics-guided grouped feature encoder, where the input feature dimension and hidden feature dimension satisfy 𝑜 = 𝑜1 + 𝑜2 and
𝑐 = 𝑐1 + 𝑐2 , respectively.

(𝑗)
where 𝑓IG
(⋅) denotes the MLP transformation of the in-group mixer for
the 𝑗-th group, and 𝒈′𝑡,𝑗 denotes the projected representation of 𝒈𝑡,𝑗 . The
in-group mixer is used to capture the correlations within each group.
Speciﬁcally, for 𝒈𝑡,1 , it captures the coupled geometric relationship between 𝑥𝑡 and 𝑦𝑡 ; for 𝒈𝑡,2 , it extracts a latent representation of the 𝑧𝑡 component.
The outputs of all groups are then concatenated as:
[
]
𝒖𝑡 = 𝒖𝑡,1 , 𝒖𝑡,2 ∈ ℝ𝑐 , 𝑐 = 𝑐1 + 𝑐2
(12)

We ﬁrst propose a physics-guided grouped feature encoder to transform
the raw input sequence into a structured latent sequence. The resulting
latent sequence is then processed by a stack of global mixer layers to
model temporal dependencies within the short observation window in
a shared hidden space. Finally, a classiﬁcation head maps the learned
representation to the geometric conﬁguration label space.
To improve model robustness and recognition performance, we construct a hierarchical model, termed HiGM-mixs, as shown in Fig. 6.
Unlike GM-mixs, HiGM-mixs employs a dual-branch low-level module.
Speciﬁcally, each local chunk is represented by a raw chunk and a
physics-trend chunk. The resulting branch-speciﬁc representations are
fused into a chunk-level feature, which is then aggregated by a global
mixer for ﬁnal classiﬁcation. The components of HiGM-mixs are detailed
in the following subsections.

A cross-group mixer is subsequently applied:
𝒒 𝑡 = (𝒖𝑡 ; 𝑓CG )

where 𝑓CG (⋅) denotes the MLP transformation of the cross-group mixer.
This step is used to capture the interactions between diﬀerent groups,
thereby producing a uniﬁed latent representation at time step 𝑡. The
obtained sequence is:
[
]T
𝑽 = 𝒒 1 , 𝒒 2 , … , 𝒒 𝑙 ∈ ℝ𝑏×𝑙×𝑐
(14)

### 3.2. Physics-guided grouped feature encoder
For convenience in the following description, the basic mixing layer
adopted in this paper is uniformly deﬁned as:
(𝑋; 𝑓 ) = 𝑋 + 𝑓 (LN(𝑋))

After the cross-group mixer, the encoder further employs a shallow
temporal mixer:

(9)

where 𝑋 and (𝑋; 𝑓 ) denote the input and output of the layer, LN(⋅)
denotes layer normalization, and 𝑓 (⋅) denotes an MLP transformation.
This sublayer consists of three components: layer normalization [40],
MLP-based transformation, and skip connections [41]. The MLP uses
GELU [42] as the activation function.
In the GM-mixs architecture, we propose a physics-guided grouped
feature encoder to organize the input physical variables before temporal modeling, as shown in Fig. 7. Instead of mixing all input variables
in a fully uniform manner, the encoder ﬁrst partitions the input feature
vector into several groups with distinct physical associations. It then performs projection, in-group mixing, and cross-group mixing in sequence
to generate a uniﬁed latent representation.
Taking the relative position input as an example, for each time step
𝑡 ∈ {1, 2, … , 𝑙}, the raw input vector is deﬁned as shown in (8). According to the physical associations among diﬀerent features, the input can
be partitioned into the following groups:
[
]T
[ ]T
𝒈𝑡,1 = 𝑥𝑡 , 𝑦𝑡 ∈ ℝ2 , 𝒈𝑡,2 = 𝑧𝑡 ∈ ℝ1
(10)

𝑯 = (𝑽 ; 𝑓PT )

(15)

where 𝑓PT (⋅) denotes the MLP transformation used in the shallow temporal mixer. In this encoder, the physically meaningful diﬀerences among
the raw variables are ﬁrst captured in the learned representation, and
preliminary temporal dependencies are then encoded before the sequence is processed by deeper global mixer layers.
### 3.3. Global mixer layer
Multiple global mixer layers are employed to perform deep feature
extraction and modeling over both the feature dimension and the temporal dimension of the feature sequence 𝑯 obtained in the previous step,
as shown in Fig. 8(a). For the 𝑚-th global mixer layer, the operation can
be expressed as:
̃(𝑚) = (𝑯 (𝑚−1) ; 𝑓 (𝑚) )
𝑯
GT
̃
𝑯 (𝑚) = (𝑯

where 𝒈𝑡,1 denotes the in-plane motion group, and 𝒈𝑡,2 denotes the outof-plane motion group. For the 𝑗-th group, a linear projection layer is
ﬁrst applied to map the input features from the group speciﬁc input
dimension 𝑜𝑗 to the hidden dimension 𝑐𝑗 . After projection, an in-group
mixer is applied to each group:
(𝑗)
𝒖𝑡,𝑗 = (𝒈′𝑡,𝑗 ; 𝑓IG
), 𝑗 = 1, 2

(13)

(𝑚)

(𝑚)
; 𝑓GF
)

(16)
(17)

(𝑚)
where 𝑓GT
(⋅) denotes the MLP transformation of the temporal mixer in
(𝑚)
the 𝑚-th layer, and 𝑓GF
(⋅) denotes the MLP transformation of the feature

mixer in the 𝑚-th layer. The ﬁnal output of the 𝑁 global mixer layers is
given by:

(11)

𝑯 out = 𝑯 (𝑁) ∈ ℝ𝑏×𝑙×𝑐
6

(18)

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 006](pages/page-006.jpg)

</details>

---

## PDF page 007

[原版页面图（第 7 页）](pages/page-007.jpg)

Aerospace Science and Technology 180 (2027) 113765

Y. Wang, Y. Liu, P. Wang et al.

Fig. 8. Schematic diagram of the proposed GM-mixs architecture.

### 3.4. Classiﬁcation head

shown in Fig. 9. The hierarchical model ﬁrst partitions the original time
series into overlapping chunks. The low-level module then captures local features from these chunks, and the resulting chunk-level feature
sequence is subsequently aggregated at the high-level module. Unlike
the ﬂat GM-mixs, the low-level module in the hierarchical model adopts
a dual-branch design to jointly exploit raw local trajectory details and
smoothed physics-trend information.
Given the original sequence  ∈ ℝ𝑏×𝑙×𝑜 , a sliding-window strategy is
adopted to generate 𝑣 local chunks:

Finally, a pooling layer followed by a fully connected layer is employed to map the output to the dimensionality of the geometric conﬁguration label space, as shown in Fig. 8(b). The resulting features are
then fed into a multi-class 𝑠𝑜𝑓 𝑡𝑚𝑎𝑥 function to compute the probabilities
corresponding to distinct geometric conﬁguration labels. The 𝑠𝑜𝑓 𝑡𝑚𝑎𝑥
function is deﬁned as follows:
𝑝̂𝑖 = softmax(𝑖 ) = ∑

𝑒𝑖

(19)

15
𝑗
𝑗=1 𝑒

𝑠̂ = arg max(𝑃 )
{
arg max(𝑃 ) = 𝑖 ∣ 𝑖 ∈ 1, 2, … , 15, 𝑝̂𝑖 =

}
max

𝑗∈{1,2,…,15}

𝑝̂𝑗

𝑾 𝑖 ∈ ℝ𝑏×𝑘×𝑜 , 𝑖 = 1, 2, … , 𝑣

(22)

where 𝑘 denotes the chunk length, and 𝑣 denotes the number of extracted chunks. For an input sequence of length 𝑙, the number of chunks
is given by:
⌊
⌋
𝑙−𝑘
𝑣=
+1
(23)
𝑠
where 𝑠 denotes the stride between two adjacent chunks. To generate
overlapping local chunks, the stride satisﬁes 0 < 𝑠 < 𝑘.
Unlike GM-mixs, HiGM-mixs adopts a dual-branch design in its lowlevel module for each local chunk. Speciﬁcally, for the 𝑖-th chunk, two
branch speciﬁc chunk representations are constructed:

(20)
(21)

where 𝑖 denotes the input to the 𝑠𝑜𝑓 𝑡𝑚𝑎𝑥 function, 𝑝̂𝑖 denotes the probability of geometric conﬁguration label 𝑖, 𝑃 denotes the predicted probability distribution over all geometric conﬁguration labels, and 𝑠̂ denotes
the predicted geometric conﬁguration label. The general architecture of
GM-mixs is shown in Fig. 8.
Remark 2. Compared with existing intention recognition models, the
proposed physics-guided grouped feature encoder and GM-mixs have
the following advantages.

𝑏×𝑘×3
𝑾 (𝑟)
,
𝑖 ∈ℝ

𝑏×𝑘×𝑑𝑝
𝑾 (𝑝)
𝑖 ∈ℝ

(24)

where 𝑾 (𝑟)
𝑖 denotes the raw chunk composed of the original relative position sequence (𝑥, 𝑦, 𝑧) within the chunk, 𝑾 (𝑝)
𝑖 denotes the physics-trend

### 1. The input variables are organized according to their physical roles
in orbital conﬁguration evolution. The in-plane components (𝑥𝑡 , 𝑦𝑡 )
are grouped together, while the out-of-plane component 𝑧𝑡 is treated
separately. This design reduces unnecessary feature mixing at the
input stage and provides a more structured representation for orbital
motion intention recognition.
### 2. Based on this encoding, GM-mixs uses simple MLP-based modules
for temporal mixing and cross-group interaction modeling. It avoids
recurrent units and self-attention mechanisms. Therefore, it has a
simple structure and low computational complexity, while still preserving the main physical relations in the input sequence.

chunk constructed from physics-based geometric descriptors and their
smoothed forms, and 𝑑𝑝 denotes the feature dimension of the physicstrend chunk. In the present implementation, 𝑑𝑝 = 6. The raw chunk
is used to preserve local motion details and geometric variations. The
physics-trend chunk is used to emphasize stable local geometric trends
while suppressing high frequency noise. In this paper, the following
physical-trend descriptors are selected:
√
√
𝜌𝑡 = 𝑥2𝑡 + 𝑦2𝑡 , 𝑟𝑡 = 𝑥2𝑡 + 𝑦2𝑡 + 𝑧2𝑡 , 𝜃𝑡 = atan2(𝑦𝑡 , 𝑥𝑡 )
(25)
Δ𝜌𝑡 = 𝜌𝑡 − 𝜌𝑡−1 ,

### 3.5. Hierarchical architecture

Δ𝑟𝑡 = 𝑟𝑡 − 𝑟𝑡−1 ,

Δ𝜃𝑡 = 𝜃𝑡 − 𝜃𝑡−1

(26)

where 𝜌𝑡 denotes the planar projected relative distance, 𝑟𝑡 denotes the
three dimensional relative distance, 𝜃𝑡 denotes the in-plane azimuth angle, and Δ𝜌𝑡 , Δ𝑟𝑡 , and Δ𝜃𝑡 denote their corresponding ﬁrst-order diﬀerences. Due to the short length of local chunks, the physical-trend descriptors may be aﬀected by local ﬂuctuations. Therefore, before the above

To further enhance local feature extraction capability and robustness, we develop a hierarchical version of GM-mixs, termed HiGM-mixs,
by incorporating a hierarchical time series modeling architecture, as
7

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 007](pages/page-007.jpg)

</details>

---

## PDF page 008

[原版页面图（第 8 页）](pages/page-008.jpg)

Aerospace Science and Technology 180 (2027) 113765

Y. Wang, Y. Liu, P. Wang et al.

Fig. 9. Schematic diagram of the proposed HiGM-mixs architecture.

Table 1
Orbital parameters of the GEO target spacecraft.

six variables are fed into the physics-trend branch, a simple movingaverage smoothing operation is applied along the temporal dimension.
Let the physical-trend vector be 𝝓𝑡 = [𝜌𝑡 , 𝑟𝑡 , 𝜃𝑡 , Δ𝜌𝑡 , Δ𝑟𝑡 , Δ𝜃𝑡 ]. For the j-th
component of 𝝓𝑡 , the smoothed value is computed as:
𝜅
1 ∑ (𝑗)
𝜙̄ (𝑗)
𝜙clip(𝑡+𝑞,1,𝑘) ,
𝑡 = 𝐾
𝑠 𝑞=−𝜅

𝐾𝑠 = 2𝜅 + 1

(27)

Here, clip(⋅) denotes replicate padding at the sequence boundaries. In
this work, the smoothing window is set to 𝐾𝑠 = 3, namely 𝜅 = 1. Thus,
𝑏×𝑘×6 .
the smoothed physics-trend chunk is obtained as 𝑾 (𝑝)
𝑖 ∈ℝ
These two chunk representations are then encoded by two branchspeciﬁc low-level GM-mixs:
(
)
(
)
(𝑝)
(𝑟)
𝑭 (𝑟)
, 𝑭 (𝑝)
(28)
𝑖 = 𝑟 𝑾 𝑖
𝑖 = 𝑝 𝑾 𝑖

Orbit elements

Value(unit)

Semi-major axis (𝑎)
Eccentricity (𝑒)
Inclination (𝑖)
Right ascension of ascending node (Ω)
Argument of perigee (𝑤)
True anomaly (𝑓 )

42164 km
0.00046
0.7◦
30◦
45◦
22◦

mensional disparities among data points, prevent gradient explosion,
optimize gradient descent, and enhance both training eﬃcacy and stability of the model. Among prevalent normalization methods, min-max
normalization is commonly employed. However, considering the characteristics of the sample orbital data in this study, such as its wide range,
processing with the min-max normalization method may generate outliers that aﬀect model training. Therefore, we adopt the “scale compression normalization" method to preprocess the data, compressing it into
the range of [−1, 1]. (𝑥, 𝑦, 𝑧) is the set of sample relative position data,
and the normalization processing formula is as follows:
√
𝐿(𝑚) = 𝑥2𝑚 + 𝑦2𝑚 + 𝑧2𝑚
(29)
[
]
[
]
𝑥𝑚
𝑦𝑚
𝑧𝑚
𝑥̄ 𝑚 , 𝑦̄𝑚 , 𝑧̄ 𝑚 =
,
,
(30)
𝐿(𝑚) 𝐿(𝑚) 𝐿(𝑚)

where 𝑟 (⋅) and 𝑝 (⋅) denote the GM-mixs modules in the raw branch
(𝑝)
and the physics-trend branch, respectively, and 𝑭 (𝑟)
𝑖 and 𝑭 𝑖 denote the
local feature sequences extracted by the corresponding branches, respectively.
In the raw-branch GM-mixs 𝑟 (⋅), each chunk is partitioned into an
in-plane group containing the (𝑥, 𝑦) sequence and an out-of-plane group
containing the 𝑧 sequence. In the physics-trend-branch GM-mixs 𝑝 (⋅),
each chunk is partitioned into a geometric-state group containing (𝜌, 𝑟, 𝜃)
and a trend-variation group containing (Δ𝜌, Δ𝑟, Δ𝜃).
(𝑝)
To fuse the two branch outputs, 𝑭 (𝑟)
𝑖 and 𝑭 𝑖 , a gated fusion mechanism is employed to generate the chunk-level feature 𝑭 𝑖 . By stacking
all chunk-level features, the high-level feature sequence is obtained as
[
]
𝑭 = 𝑭 1 , 𝑭 2 , … , 𝑭 𝑣 . The high-level feature sequence is then fed into the
global mixer. Since the high-level input is a sequence of fused chunklevel features rather than the original physical variables, the global
mixer is implemented by M-mixs without the physics-guided grouped
feature encoder, and outputs the ﬁnal class probability distribution, as
shown in Fig. 9.

where 𝐿(𝑚) is the magnitude of the relative position vector for 𝑚 ∈
{𝑡1 , … , 𝑡𝐻 }, and [𝑥̄ 𝑚 , 𝑦̄𝑚 , 𝑧̄ 𝑚 ] represents the normalized relative position
data.
Based on the above, the model was trained using backpropagation
and optimized using the adaptive moment estimation (Adam [43]) algorithm. Since this problem is a multi-class classiﬁcation task, we choose
the cross-entropy function as the loss function. The expression of the
cross-entropy function is as follows:

Remark 3. Compared with GM-mixs, HiGM-mixs introduces a hierarchical architecture to strengthen local feature extraction under short observation windows. In each local chunk, the raw chunk preserves local
motion details, while the physics-trend chunk provides more stable local
trend information. Their combination helps the model capture complementary information within each local chunk. The resulting chunk-level
feature is then aggregated by the high-level module for ﬁnal classiﬁcation. Therefore, HiGM-mixs improves representation capability and
robustness, while still preserving a lightweight design.

1 ∑ (𝑗) ⊤
(𝑃 ) ⋅ log 𝑃̂ (𝜔)(𝑗)
𝑀 𝑗=1
𝑀

(𝜔) = −

(31)

where 𝜔 denotes all weight parameters in the intention recognition
model, 𝑀 denotes the number of samples in the batch, 𝑃 denotes the actual probability distribution of the sample data, and 𝑃̂ denotes the probability distribution predicted by the model. All our models are trained
end-to-end, and the core of training the model is to ﬁnd a set of parameters 𝜔 that minimizes the total loss of all samples.

### 3.6. Training details

### 4. Simulation results

Before training the model, the dataset must ﬁrst be subjected to normalization processing. The purpose of normalization is to eliminate di-

In this section, the performance of the models in the orbital motion
intention recognition task will be evaluated through experiments, and
8

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 008](pages/page-008.jpg)

</details>

---

## PDF page 009

[原版页面图（第 9 页）](pages/page-009.jpg)

Aerospace Science and Technology 180 (2027) 113765

Y. Wang, Y. Liu, P. Wang et al.

Table 2
Hardware and software speciﬁcations.
Hardware and software

Speciﬁcations

CPU
GPU
RAM
Python version
Deep learning framework
CUDA version

Intel Xeon Platinum 8352V
NVIDIA GeForce RTX 4090
45 G
3.12
PyTorch 2.2.2
11.8

due to the diﬀerent orbital radii of GEO, MEO, and LEO, the same physical sampling interval does not correspond to the same relative-motion
phase in diﬀerent orbital regimes. This inconsistency changes the apparent temporal scale of the relative-motion sequence and further increases
the cross-orbit distribution shift.
To reduce this mismatch, GEO is used as the reference orbit. Let 𝑛G
denote the mean motion of the GEO reference orbit, and let Δ𝑡G denote
the physical sampling interval used for GEO sample generation. In this
study, Δ𝑡G is set to 120 s. The reference phase interval Δ𝜏ref is deﬁned
as:

the advantages and limitations of these models will be analyzed. Focus
on the following questions:

Δ𝜏ref = 𝑛G Δ𝑡G

(32)
√
For a target orbit (o), let 𝑎𝑜 and 𝑛𝑜 = 𝜇∕𝑎3𝑜 denote its semi-major
axis and mean motion, respectively. The sampling interval of this target
orbit is then set as:
Δ𝜏ref
Δ𝑡𝑜 =
(33)
𝑛𝑜

### 1. How does GM-mixs compare with existing models?
### 2. Can HiGM-mixs oﬀer advantages over ﬂat models?
### 3. What is the complexity of the proposed model?
### 4. How does the proposed model perform in cross orbit transfer and
under noisy observations?

Based on this strategy, the MEO and LEO samples are sampled with
adjusted intervals, so that their input windows cover the same nondimensional orbital phase span as the GEO samples. This strategy only
changes the sampling interval used for cross-orbit sample construction.
It does not change the model structure or introduce additional trainable
parameters.
The hardware platform conﬁguration and experimental environment
parameters used in this experiment are shown in Table 2. A total of
16,200,000 sample groups were generated to form the training dataset.
Additionally, 4,050,000 sample groups were generated for the validation set to facilitate hyperparameter tuning, and another 4,050,000 sample groups constituted the test set to evaluate the model’s identiﬁcation performance. The three subsets were independently generated using disjoint initial conditions. The batch size was set to 2048 with an
initial learning rate of 10−3 . A validation-based learning rate schedule
was adopted: the learning rate was multiplied by 0.1 when the validation loss did not decrease for 5 consecutive epochs, with a minimum
learning rate of 10−6 . No ﬁxed number of training epochs was speciﬁed;
instead, training was terminated using early stopping when the validation loss failed to improve for 10 consecutive epochs, ensuring that each
model reached its best validation performance. The test set was used exclusively for ﬁnal evaluation.

### 4.1. Experimental setting and dataset generation
Our experimental framework begins with dataset generation focusing on GEO targets. Following the initial training phase, cross-regime
validation is performed by adopting targets from various orbital environments to demonstrate the versatility and reliability of the proposed
recognition model. The six elements of the orbit of spacecraft 𝑆 are
shown in Table 1. Assume that the radius of the threatened area centered on the spacecraft 𝑆 is set to 10 km, and the radius of the rendezvous determination region is set to 0.5 km.
We generated a comprehensive dataset of various relative-motion
geometric conﬁguration categories by numerically propagating orbits
with a dynamics model that includes J2 and J4 perturbations. Gaussian white noise was injected into the simulated observations to replicate measurement uncertainties. Each simulation sample is generated
by forward integration over 10,800 s with a sampling interval of 120 s,
resulting a time-series comprising 90 time steps. Then, a sliding window with a length of 20 was applied along the time axis to construct
supervised learning samples. Each window segment was treated as one
sample and assigned the corresponding geometric conﬁguration label.
This study selects the position information time series as the input,
employing a sliding window size of 20. Each time series includes relative position coordinates (𝑥, 𝑦, 𝑧) at 20 consecutive time steps. In orbital
relative-motion dynamics, the relative position sequence is determined
by the local relative state through the state-transition relation. Based on
this relation, the observability analysis in [26] shows that adjacent position observations can constrain the local relative velocity when the corresponding transition submatrix is nonsingular. Therefore, when 𝑙 > 2,
the relative position sequence can already provide the basic dynamic
information required for conﬁguration recognition. The same study further reports that 𝑙 = 10 provides a practical trade-oﬀ between recognition accuracy and observation redundancy. For the proposed HiGMmixs, a longer input window is also useful for constructing overlapping
local chunks. This helps the model better extract local motion trends and
aggregate full-window information in the high-level module. Based on
these considerations, the input length is set to 𝑙 = 20. This setting provides additional temporal redundancy for noisy observations and slowly
evolving conﬁgurations, while preserving the short-window recognition
setting.
To mitigate the weak cross-orbit generalization caused by diﬀerent orbital time scales, this paper proposes a phase-consistent sampling
√ strategy for cross-orbit sample construction. The mean motion
𝑛 = 𝜇∕𝑎3 determines the temporal evolution rate of the relative motion and is directly related to the orbital semi-major axis. Therefore,

### 4.2. Model evaluation metrics
The intention recognition problem in this paper is a classiﬁcation
task, so this experiment adopts a classic evaluation metric system for
classiﬁcation tasks in the ﬁeld of machine learning. The speciﬁc evaluation metrics include: Accuracy, Precision, Recall, and F1-Score. The
calculation formulas are as follows:
𝑇𝑝 + 𝑇𝑛
𝐴𝑐𝑐 =
(34)
𝑇𝑝 + 𝑇𝑛 + 𝐹𝑝 + 𝐹𝑛
=
𝑅=

𝑇𝑝
𝑇𝑝 + 𝐹𝑝
𝑇𝑝
𝑇𝑝 + 𝐹𝑛

𝐹1 = 2 ⋅

 ×𝑅
 +𝑅

(35)
(36)
(37)

where 𝐴𝑐𝑐 denotes Accuracy,  denotes Precision, 𝑅 denotes Recall, 𝐹1
denotes the F1-score, 𝑇𝑝 denotes the number of true positive samples,
𝑇𝑛 denotes the number of true negative samples, 𝐹𝑝 denotes the number
of false positive samples, and 𝐹𝑛 denotes the number of false negative
samples. Accuracy is deﬁned as the proportion of correctly classiﬁed
samples to the total samples, which directly demonstrates the classiﬁcation capability of model. Precision is deﬁned as the ratio of true positive
predictions to all positive predictions made by the model. Recall is deﬁned as the proportion of true positives identiﬁed by the model relative

Source code and data are available at https://github.com/Yitu-W/
HiGM-mixs.git.
9

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 009](pages/page-009.jpg)

</details>

---

## PDF page 010

[原版页面图（第 10 页）](pages/page-010.jpg)

Aerospace Science and Technology 180 (2027) 113765

Y. Wang, Y. Liu, P. Wang et al.

Fig. 10. Validation accuracy of the model for diﬀerent numbers of hidden channels (feature embedding dimension 𝑐).

Fig. 12. Validation accuracy heatmap for diﬀerent numbers of time-mixing and
feature-mixing neurons.

tion diﬃculty and degraded generalization. Consequently, we set the
number of hidden layers to 2.
With the above hyperparameters ﬁxed, we perform a grid search
over the numbers of neurons in the time-mixing MLP and the featuremixing MLP to examine their eﬀects on performance. The neuron numbers for both MLPs are chosen from 64, 128, 256, 512, and the resulting validation-accuracy heatmap is shown in Fig. 12. When the MLP
widths are small, the model capacity is insuﬃcient to capture discriminative patterns, resulting in lower accuracy. Increasing the widths to
(128, 128) yields the better performance. Further enlarging the MLPs
increases the parameter count but does not provide additional accuracy
gains. The highest validation accuracy is achieved at time-mixing =
128 and feature-mixing = 128, which also oﬀers a favorable accuracy–
complexity trade-oﬀ. Therefore, we adopt (128, 128) as the ﬁnal neuron
conﬁguration.
To validate the advantages of the proposed GM-mixs, we compare it
with four representative ﬂat baselines: LSTM, BiGRU-SA [25], C-LSTMSA [27], and BiGAT [28]. All models are trained on the same dataset
with identical optimization settings, and an early-stopping strategy is
adopted based on the validation loss to avoid overﬁtting. For each
model, the best test accuracy and the corresponding loss at the earlystopping epoch are taken as its ﬁnal performance.
Fig. 13(a) and (b) show the evolution of test accuracy and loss with
respect to training epochs. It can be observed that GM-mixs converges
much faster than the other models: its accuracy rises above the 97%
level within only a few epochs, while the loss rapidly drops to a very
low value and remains stable thereafter. In contrast, BiGAT, BiGRUSA, C-LSTM-SA, and LSTM require more epochs to approach their best
performance, and their loss curves settle at noticeably higher levels.
With early stopping, GM-mixs achieves the highest test accuracy and
the lowest loss among all ﬂat models, with a test accuracy of 98.78%
and a loss of 0.0335, clearly outperforming the remaining baselines.
These results show that, under the same training conﬁguration, GM-mixs
converges faster and achieves better generalization than the compared
models.

Fig. 11. Validation accuracy of the model for diﬀerent numbers of hidden layers
(𝑁).

to all actual positive samples in the dataset. The F1-score is the harmonic
mean of precision and recall.
### 4.3. Experimental results and analysis
The experimental dataset was preprocessed, and model training was
conducted on a Linux system using the conﬁguration listed in Table 2.
In the following experiments, models without hierarchical modeling are
referred to as “ﬂat models", while models with hierarchical modeling are
referred to as “hierarchical models".
### 4.3.1. Performance of ﬂat models
Prior to model training, the hyperparameters must be tuned to
achieve better performance. To this end, we evaluate models with different hyperparameter settings on the validation set and select the conﬁguration that yields the best validation accuracy. First, we vary the
feature embedding dimension while keeping all other hyperparameters
ﬁxed. Speciﬁcally, the feature embedding dimension is set to 32, 64,
128, and 256, and the corresponding validation accuracies are shown in
Fig. 10. As the feature embedding dimension increases from 32 to 128,
the validation accuracy improves markedly; however, further increasing it to 256 leads to saturation and a slight degradation. This indicates
that a higher-dimensional embedding space provides richer representations for subsequent modules, whereas an excessively large embedding
dimension increases computational cost and may introduce overﬁtting.
Therefore, to balance accuracy and eﬃciency, we set the feature embedding dimension to 128.
Based on the above setting, we further tune the number of hidden
layers. We set the number of hidden layers to 1, 2, 3, 4, 5, and 6 while
keeping the other hyperparameters unchanged, and the validation accuracy curves are reported in Fig. 11. The accuracy consistently increases
when the number of layers grows from 1 to 2, suggesting that a deeper
network enhances the modeling capability for temporal patterns. When
the depth is further increased to 3–6 layers, the accuracy no longer improves and even slightly decreases, possibly due to increased optimiza-

### 4.3.2. Validation of hierarchical architecture gains
First, we tune the chunk length, which is a key hyperparameter in the
hierarchical model, on the validation set. In this experiment, the stride
is ﬁxed to s=3, and only the chunk length k is varied. We consider
four chunk length settings (5, 8, 11, and 14); the corresponding training
curves and validation set results are reported in Fig. 14. The results show
that the model achieves the best recognition performance when 𝑘 = 11,
with an accuracy of 99.42%. Analysis suggests that the chunk length
𝑘 = 11 provides a better balance between local feature extraction and
global information preservation:
10

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 010](pages/page-010.jpg)

</details>

---

## PDF page 011

[原版页面图（第 11 页）](pages/page-011.jpg)

Aerospace Science and Technology 180 (2027) 113765

Y. Wang, Y. Liu, P. Wang et al.

Fig. 13. Comparison of training performance between the GM-mixs and other ﬂat models under identical conditions. (a) shows the accuracy curve, while (b) depicts
the loss curve.
Table 3
Test set performance of ﬂat models and hierarchical variants formed by diﬀerent combinations of low-level and high-level models.
Each result is reported as the mean and standard deviation over 10 repeated runs with diﬀerent random seeds. The compared
BiGRU-SA, C-LSTM-SA, and BiGAT baselines follow [25,27], and [28], respectively.

Model type

Model Architecture

Accuracy/%

Precision/%

Recall/%

F1-Score/%

Flat

LSTM
C-LSTM-SA
BiGRU-SA
BiGAT
GM-mixs

92.517 ± 0.047
93.996 ± 0.040
97.137 ± 0.029
98.246 ± 0.022
98.852 ± 0.022

92.546 ± 0.045
94.029 ± 0.039
97.146 ± 0.028
98.249 ± 0.022
98.854 ± 0.022

92.517 ± 0.047
93.996 ± 0.040
97.137 ± 0.029
98.246 ± 0.022
98.852 ± 0.022

92.501 ± 0.047
93.998 ± 0.040
97.138 ± 0.029
98.246 ± 0.022
98.852 ± 0.022

Low-level

High-level

LSTM

LSTM
C-LSTM-SA
BiGRU-SA
BiGAT
M-mixs

97.904 ± 0.024
98.253 ± 0.021
98.204 ± 0.023
98.372 ± 0.023
98.752 ± 0.019

97.909 ± 0.024
98.258 ± 0.021
98.208 ± 0.023
98.377 ± 0.023
98.757 ± 0.019

97.904 ± 0.024
98.253 ± 0.021
98.204 ± 0.023
98.372 ± 0.023
98.752 ± 0.019

97.905 ± 0.024
98.254 ± 0.021
98.205 ± 0.023
98.373 ± 0.023
98.753 ± 0.019

C-LSTM-SA

LSTM
C-LSTM-SA
BiGRU-SA
BiGAT
M-mixs

98.408 ± 0.029
98.104 ± 0.028
98.295 ± 0.024
98.862 ± 0.020
99.099 ± 0.012

98.415 ± 0.027
98.109 ± 0.028
98.304 ± 0.023
98.869 ± 0.019
99.102 ± 0.011

98.408 ± 0.029
98.104 ± 0.028
98.295 ± 0.024
98.862 ± 0.020
99.099 ± 0.012

98.409 ± 0.028
98.104 ± 0.028
98.296 ± 0.023
98.863 ± 0.020
99.099 ± 0.012

BiGRU-SA

LSTM
C-LSTM-SA
BiGRU-SA
BiGAT
M-mixs

98.873 ± 0.017
98.627 ± 0.020
99.038 ± 0.015
98.918 ± 0.016
99.273 ± 0.011

98.880 ± 0.016
98.636 ± 0.019
99.045 ± 0.015
98.926 ± 0.015
99.277 ± 0.011

98.873 ± 0.017
98.627 ± 0.020
99.038 ± 0.015
98.918 ± 0.016
99.273 ± 0.011

98.874 ± 0.017
98.629 ± 0.019
99.039 ± 0.015
98.919 ± 0.016
99.274 ± 0.011

BiGAT

LSTM
C-LSTM-SA
BiGRU-SA
BiGAT
M-mixs

99.160 ± 0.013
99.106 ± 0.014
99.114 ± 0.015
99.208 ± 0.015
99.165 ± 0.016

99.162 ± 0.013
99.108 ± 0.014
99.115 ± 0.015
99.212 ± 0.015
99.165 ± 0.016

99.160 ± 0.013
99.106 ± 0.014
99.114 ± 0.015
99.208 ± 0.015
99.165 ± 0.016

99.160 ± 0.013
99.107 ± 0.014
99.114 ± 0.015
99.208 ± 0.015
99.165 ± 0.016

GM-mixs

LSTM
C-LSTM-SA
BiGRU-SA
BiGAT
M-mixs

99.297 ± 0.010
99.235 ± 0.008
99.290 ± 0.012
99.217 ± 0.013
99.494 ± 0.007

99.298 ± 0.010
99.237 ± 0.008
99.291 ± 0.012
99.219 ± 0.013
99.494 ± 0.007

99.297 ± 0.010
99.235 ± 0.008
99.290 ± 0.012
99.217 ± 0.013
99.494 ± 0.007

99.297 ± 0.010
99.235 ± 0.008
99.290 ± 0.012
99.217 ± 0.013
99.494 ± 0.007

Hierarchical

HiGM-mixs

+3.344 accuracy gain

### 1. Too small chunks might cause the model to over-focus on extremely
short-term local ﬂuctuations, failing to eﬀectively model key patterns over longer ranges and potentially introducing more noise.
### 2. Conversely, overly large chunks could lead to excessive aggregation
of information within chunks, losing important ﬁne grained temporal

dynamic features and reducing the model sensitivity and discriminative ability to local pattern changes.
Therefore, we set the chunk length to 𝑘 = 11 and ﬁx it in all subsequent experiments. The stride is ﬁxed to 𝑠 = 3. Since the input sequence

11

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 011](pages/page-011.jpg)

</details>

---

## PDF page 012

[原版页面图（第 12 页）](pages/page-012.jpg)

Aerospace Science and Technology 180 (2027) 113765

Y. Wang, Y. Liu, P. Wang et al.

Nevertheless, this variant is still lower than the proposed HiGM-mixs,
whose accuracy reaches 99.494%. In addition, diﬀerent high-level modules lead to diﬀerent performance gains under the same low-level module. For example, with C-LSTM-SA as the low-level model, the BiGAT
high-level module achieves 98.862% accuracy, whereas the C-LSTMSA high-level module achieves 98.104% accuracy. These results suggest
that the eﬀectiveness of hierarchical modeling depends on the compatibility between the low-level feature extractor and the high-level aggregation module. The proposed HiGM-mixs achieves the best performance
because the GM-mixs low-level module and the M-mixs high-level module are well matched for local-to-global temporal aggregation. This further supports the eﬀectiveness of the proposed HiGM-mixs architecture.
Although HiGM-mixs achieves the highest mean accuracy in Table 3, the diﬀerence from the strongest hierarchical variants is relatively small. Therefore, we further conduct statistical signiﬁcance tests
under the same random seeds and test settings. The paired comparison is performed between HiGM-mixs and the two strongest hierarchical variants, namely GM-mixs+LSTM and GM-mixs+BiGRU-SA. Compared with GM-mixs+LSTM, HiGM-mixs improves the mean accuracy
by 0.1962 percentage points, with a 95% conﬁdence interval of [0.1907,
0.2016]. The paired (t)-test gives 𝑝 = 3.31 × 10−14 , and the Wilcoxon
signed-rank test gives (p=0.00195). Compared with GM-mixs+BiGRUSA, HiGM-mixs improves the mean accuracy by 0.2040 percentage
points, with a 95% conﬁdence interval of [0.1997, 0.2082]. The paired
(t)-test gives 𝑝 = 2.48 × 10−15 , and the Wilcoxon signed-rank test gives
(p=0.00195). These results conﬁrm that the improvement of HiGMmixs is statistically signiﬁcant.
To further evaluate the discrimination ability of the proposed model
on similar classes, Fig. 16 shows the normalized confusion matrix for
the 15 geometric conﬁguration classes. Most classes are recognized with
high accuracy. The main confusions occur between geometrically similar classes, especially 𝑝7 and 𝑝8 , and 𝑝2 and 𝑝4 . These classes share similar local trajectory patterns under short observation windows, which
makes them more diﬃcult to distinguish. In contrast, 𝑝9 , 𝑝12 , and 𝑝13
are recognized almost perfectly.

Fig. 14. Recognition performance of HiGM-mixs with diﬀerent chunk lengths
under a ﬁxed stride. The chunk length 𝑘 is set to 5, 8, 11, and 14, and the best
performance is obtained at 𝑘 = 11.

Fig. 15. Recognition accuracy comparison of models with diﬀerent hierarchical levels. HiGM-mixs achieves the best performance among the hierarchical
models.

### 4.3.3. Model complexity analysis
Using a ﬁxed input size (a sequence of length 20 with 3 features),
we quantify model complexity in terms of model size, the number of
trainable parameters, and FLOPs per forward pass. The results are summarized in Table 4. To provide a fairer lightweight comparison, we add
two lightweight baselines in the revised manuscript: a shallow 1D convolutional neural network (S-CNN) and a handcrafted feature based MLP
(HF-MLP).
Analysis results show that the ﬂat model GM-mixs exhibits remarkable lightweight characteristics. It has only 0.126 M parameters, a model
size of only 0.54 MB, and an inference complexity of 8.53 MFLOPs.
Compared with the recurrent and attention-based baseline models, GMmixs uses only about 6.83% of the parameters of the smallest baseline model, while achieving an average accuracy improvement of about
3.38 percentage points. Compared with the newly added lightweight
baselines, GM-mixs also remains compact. It uses fewer parameters
than both S-CNN and HF-MLP, while achieving a higher accuracy of
98.852%.
The proposed HiGM-mixs model employing the hierarchical modeling architecture has 0.466 M parameters, a model size of 1.82 MB, and
an inference complexity of 40.36 MFLOPs. Compared with the GM-mixs
(proposed herein), HiGM-mixs exhibits elevated model complexity, including increased parameter size, larger model size, and higher computational complexity. This complexity arises from the enhanced modeling capability enabled by its hierarchical structure. Compared with
the recurrent and attention-based baselines, HiGM-mixs uses only about
25.19% of the parameters of the smallest recurrent and attention-based
baseline model, while achieving an average accuracy improvement of
about 5.21 percentage points. Although HiGM-mixs is larger than the
two newly added lightweight baselines, it achieves higher accuracy. It

length is 𝑙 = 20, the resulting number of chunks is 𝑣 = 4. Under this conﬁguration, we then evaluate the eﬀectiveness of the hierarchical modeling architecture by comparing it with several ﬂat models.
By replacing the low-level module and high-level module model in
the HiGM-mixs with other ﬂat models, various hierarchical variants can
be obtained. All hierarchical variants and ﬂat models are trained and
evaluated under the same experimental setup. The results are summarized in Table 3, where each metric is reported by its mean and standard
deviation over 10 repeated runs with diﬀerent random seeds. According
to the test results, the HiGM-mixs model outperforms the ﬂat model,
with the recognition accuracy in the task being further improved by
3.344 percentage points. Meanwhile, among hierarchical models, the
HiGM-mixs model also outperformed other hierarchical models, achieving an approximately 0.669 percentage points average improvement in
F1-Score.
As shown in Fig. 15, most hierarchical models achieve higher recognition accuracy than their corresponding ﬂat models. This result shows
that the hierarchical time series modeling architecture can improve
feature extraction for orbital conﬁguration recognition. For example,
HiLSTM improves the accuracy of LSTM by 5.387%. These results indicate that hierarchical modeling is generally eﬀective when the low-level
model and the high-level model are properly matched.
However, the performance gain of hierarchical modeling is not uniform across diﬀerent module combinations. For example, when BiGAT
is used as the low-level model and LSTM is used as the high-level model,
the accuracy reaches 99.160%, which is 0.914 percentage points higher
than that of the ﬂat BiGAT model. This result indicates that hierarchical aggregation can also improve strong attention-based ﬂat models.
12

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 012](pages/page-012.jpg)

</details>

---

## PDF page 013

[原版页面图（第 13 页）](pages/page-013.jpg)

Aerospace Science and Technology 180 (2027) 113765

Y. Wang, Y. Liu, P. Wang et al.

Fig. 16. Normalized confusion matrix of HiGM-mixs for the 15 geometric conﬁguration classes.
Table 4
Complexity of the models.
Module

Module Size

Parameter Count

Computational Complexity

Accuracy

LSTM
C-LSTM-SA
BiGRU-SA
BiGAT
S-CNN
HF-MLP
GM-mixs
HiGM-mixs

### 7.06 MB
### 8.47 MB
### 16.79 MB
### 22.43 MB
0.78 MB
### 1.06 MB
0.54 MB
### 1.82 MB

1,849,870
2,217,615
4,197,711
5,059,055
202,639
277,519
126,365
466,042

### 73.53 MFLOPs
### 45.04 MFLOPs
167.56 MFLOPs
226.03 MFLOPs
### 6.78 MFLOPs
### 10.93 MFLOPs
### 8.53 MFLOPs
### 40.36 MFLOPs

92.517%
93.996%
97.137%
98.246%
86.352%
97.461%
98.852%
99.494%

Table 5
Orbital parameters of the MEO target spacecraft.

Table 6
Orbital parameters of the LEO target spacecraft.

Orbit elements

Value(unit)

Orbit elements

Value(unit)

Semi-major axis (𝑎)
Eccentricity (𝑒)
Inclination (𝑖)
Right ascension of ascending node (Ω)
Argument of perigee(𝑤)
True anomaly (𝑓 )

26560.4 km
0.009659
55.9◦
110.7◦
55.5◦
100.0◦

Semi-major axis (𝑎)
Eccentricity (𝑒)
Inclination (𝑖)
Right ascension of ascending node (Ω)
Argument of perigee(𝑤)
True anomaly (𝑓 )

7218.24 km
0.001563
98.5◦
228.6◦
127.4◦
45◦

window orbital conﬁguration recognition of non-cooperative space targets.

improves the accuracy by 13.14 percentage points over S-CNN and by
2.03 percentage points over HF-MLP.
Overall, the proposed models achieve a favorable trade-oﬀ between
recognition accuracy and model complexity. GM-mixs is the most compact proposed model and still achieves high recognition accuracy.
HiGM-mixs further improves the recognition accuracy by using the hierarchical dual-branch design. Although HiGM-mixs has higher complexity than the two newly added lightweight baselines, it achieves better
recognition accuracy. Meanwhile, its model complexity remains much
lower than that of the recurrent and attention-based baselines. These results indicate that HiGM-mixs is an eﬀective lightweight model for short-

### 4.3.4. Evaluation of noise robustness and cross-orbit transfer
To evaluate the model’s noise tolerance and cross-orbit generalization, we conduct additional tests on two representative non-cooperative
targets in diﬀerent orbital regimes, namely one MEO satellite and one
LEO satellite, in addition to the original GEO scenario. The MEO and
LEO targets are selected from real on-orbit spacecraft, and their classical Keplerian orbital elements at a reference epoch are obtained from
the public CelesTrak database [44]. The corresponding nominal orbital
13

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 013](pages/page-013.jpg)

</details>

---

## PDF page 014

[原版页面图（第 14 页）](pages/page-014.jpg)

Aerospace Science and Technology 180 (2027) 113765

Y. Wang, Y. Liu, P. Wang et al.

Fig. 17. Test-set accuracy (left) and macro F1-score (right) of the original HiGM-mixs under diﬀerent measurement-disturbance levels 𝜎 (m), including Gaussian
noise, colored noise, and mixed noise, for the GEO orbit.

Fig. 18. Test-set accuracy (left) and macro F1-score (right) of HiGM-mixs under diﬀerent measurement-disturbance levels 𝜎 (m), including the training noise levels
of 𝜎train = 0.5 m and 𝜎train = 1.0 m, for the GEO orbit.

elements of the three targets (GEO, MEO, and LEO) are summarized in
Tables 1, 5, and 6. To separate the eﬀect of measurement noise from
the eﬀect of cross-orbit distribution shift, the noise robustness experiment is conducted only in the GEO case. Three types of measurement
noise are considered, including zero-mean additive Gaussian noise, colored noise, and mixed noise with sparse outliers. For all three noise
types, the nominal noise standard deviation 𝜎test is swept from 0 m
to 1 m in steps of 0.1 m. For colored noise, an AR(1) process is used,
and the temporal correlation coeﬃcient is set to 0.7. For mixed noise,
sparse outliers are randomly added to the Gaussian-noise measurements
with a probability of 5%, and the outlier amplitude is set to ﬁve
times 𝜎test .
The test results of the original HiGM-mixs model under diﬀerent
noise levels are shown in Fig. 17. When 𝜎test = 0 m, the model achieves
99.6816% accuracy and 99.682% macro F1-score. As 𝜎test increases,
the performance decreases smoothly under all three noise types. At
𝜎test = 1.0 m, the accuracy under Gaussian noise, colored noise, and
mixed noise decreases to 89.991%, 86.651%, and 87.695%, respectively. The corresponding macro F1-scores are 89.999%, 86.625%, and
87.680%, respectively. Compared with Gaussian noise, colored noise

and mixed noise lead to stronger performance degradation. Nevertheless, the performance curves remain stable, which indicates that HiGMmixs has a certain robustness to diﬀerent measurement noise types in
the GEO case.
To further enhance robustness in the high-noise regime, we additionally retrain the model with increased training noise levels 𝜎train = 0.5 m
and 𝜎train = 1.0 m, while keeping the same test protocol with 𝜎test ∈
[0, 1.0] m. The corresponding results are shown in Fig. 18. Compared
with the baseline model in Fig. 17, the retrained models show ﬂatter
degradation curves. When 𝜎train = 0.5 m, the accuracy at 𝜎test = 1.0 m
reaches 98.233%, 97.101%, and 96.725% under Gaussian noise, colored
noise, and mixed noise, respectively. When 𝜎train = 1.0 m, the accuracy
at 𝜎test = 1.0 m further increases to 99.412%, 99.121%, and 99.065% under the three noise types. These results show that noise-aware retraining signiﬁcantly improves the robustness of HiGM-mixs under strong
measurement noise. The clean-condition accuracy only changes slightly,
from 99.682% for the original model to 99.500% and 99.557% for the
two retrained models. This indicates that the retraining strategy improves high-noise robustness while maintaining high performance under
low-noise conditions.
14

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 014](pages/page-014.jpg)

</details>

---

## PDF page 015

[原版页面图（第 15 页）](pages/page-015.jpg)

Aerospace Science and Technology 180 (2027) 113765

Y. Wang, Y. Liu, P. Wang et al.

Fig. 19. Validation of orbital motion intention recognition under a continuous multi-maneuver scenario. (a) Relative trajectory evolution with two impulsive
maneuvers; (b) rolling-window recognition results. (For interpretation of the references to color in this ﬁgure legend, the reader is referred to the web version of this
article.)

Table 7
GEO-to-MEO and GEO-to-LEO transfer results of HiGM-mixs
under zero-shot, lightweight ﬁne-tuning and phase-consistent
sampling settings.
Setting

Accuracy/%

F1-Score/%

GEO test
GEO→MEO zero shot
GEO→LEO zero shot
GEO→MEO ﬁne-tuning
GEO→LEO ﬁne-tuning
GEO→MEO phase-consistent sampling
GEO→LEO phase-consistent sampling

99.494
36.060
21.972
87.662
83.985
99.269
98.993

99.494
29.685
17.665
87.351
83.516
99.268
98.952

### 4.3.5. Recognition in a continuous multi-maneuver scenario
To further evaluate the applicability of HiGM-mixs under
maneuvering-target conditions, a continuous relative-motion trajectory containing two impulsive maneuvers is constructed. In this
scenario, the 𝑇 initially approaches the observing spacecraft 𝑆
under orbital motion intention 𝑝1 . The target subsequently performs
two impulsive maneuvers, 𝐌1 = [0.706, 0.509, −0.019] m∕s, and
𝐌2 = [−0.990, 0.245, −0.049] m∕s, resulting in the orbital motion intention sequence 𝑝1 → 𝑝6 → 𝑝11 . The complete trajectory is propagated
using the 𝐽4 orbital model. The initial orbital conditions, sampling
interval of 120 s, measurement-noise setting, and data preprocessing procedure are kept consistent with those used in the original
experiments.
The actual relative trajectory is shown in Fig. 19(a). The solid curves
represent the three orbital-motion stages corresponding to 𝑝1 , 𝑝6 , and
𝑝11 . The dashed curves denote the corresponding no-maneuver continuations from the selected states and illustrate the trajectory changes
produced by the two impulsive maneuvers. The continuously acquired
relative-position sequence is processed using a 20-sample rolling observation window with a sliding step of one sample. Each rolling window is
fed directly into the pretrained HiGM-mixs model without retraining or
parameter updating. The resulting conﬁguration recognition sequence
is shown in Fig. 19(b).
Among the 660 rolling observation windows, 631 are correctly recognized, yielding an overall accuracy of 95.61%. The incorrect predictions mainly occur near the maneuver instants because the corresponding windows contain both pre-maneuver and post-maneuver observations. As the rolling windows are updated with post-maneuver observations, the recognition results stabilize at 𝑝6 and 𝑝11 , respectively. These
results demonstrate that the proposed method can eﬀectively identify
maneuver-induced orbital motion intention transitions in continuous
multi-maneuver scenarios.

To distinguish cross orbit adaptability from transfer generalization,
we further evaluate the ﬁnal HiGM-mixs model under GEO-to-MEO and
GEO-to-LEO transfer settings. The results are summarized in Table 7.
The zero-shot results show that direct cross-orbit transfer is diﬃcult, and
the recognition accuracy drops to 36.060% for GEO-to-MEO transfer and
21.972% for GEO-to-LEO transfer. In the lightweight ﬁne-tuning setting,
the low level parameters are ﬁxed, and only the high-level classiﬁcation
module is updated. The learning rate is set to 1 × 10−4 . Only 20% of the
target orbit training data is used. The model is ﬁne-tuned with early
stopping based on the validation loss. After lightweight ﬁne-tuning, the
recognition accuracy increases to over 80%. These results show that
strict zero-shot generalization across orbital regimes remains diﬃcult.
To address this issue, this paper proposes a lightweight phaseconsistent sampling strategy. In this setting, the MEO and LEO samples
are constructed using the strategy described in Section 4.1. Their input
windows cover the same nondimensional orbital phase span as the GEO
samples. This setting does not update the model parameters or change
the model structure. With the proposed phase consistent sampling strategy, the accuracy reaches 99.269% for GEO-to-MEO and 98.993% for
GEO-to-LEO. Compared with zero-shot transfer, the accuracy increases
by 63.209 percentage points for GEO-to-MEO and 77.021 percentage
points for GEO-to-LEO. These results show that the weak zero-shot performance is largely caused by the orbital time scale mismatch in the input sequences. After this mismatch is reduced, HiGM-mixs shows strong
cross-orbit generalization without additional training.

### 5. Conclusion
This paper studies orbital motion intention recognition of noncooperative space targets based on short-window observation time series. To address the problems of complex model structures and high computational cost in existing methods, this paper proposes a lightweight
grouped mixer model, termed GM-mixs. The proposed model improves
15

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 015](pages/page-015.jpg)

</details>

---

## PDF page 016

[原版页面图（第 16 页）](pages/page-016.jpg)

Aerospace Science and Technology 180 (2027) 113765

Y. Wang, Y. Liu, P. Wang et al.

### Acknowledgements

the balance between recognition performance and model eﬃciency. To
further improve local feature extraction and robustness, a hierarchical extension, termed HiGM-mixs, is developed by introducing a hierarchical dual-branch chunk modeling architecture. It preserves a simple structure and remains suitable for resource constrained onboard
scenarios. The proposed GM-mixs and HiGM-mixs can serve as eﬃcient and lightweight models for orbital motion intention recognition
of non-cooperative space targets. The experimental results show that
HiGM-mixs achieves an accuracy of 99.494% on the test set. Compared with the recurrent and attention-based baseline models, HiGMmixs uses only about 25.19% of the parameters of the smallest recurrent and attention-based baseline model, while achieving higher recognition accuracy. The cross-orbit experiments show that the proposed
phase-consistent sampling strategy improves GEO-to-MEO and GEO-toLEO generalization without additional training. Additional experiments
demonstrate that HiGM-mixs can track maneuver-induced orbital motion intention transitions and retains a certain degree of generalization under nonzero-eccentricity conditions. Future work will investigate
more general eccentric-orbit, strong-interference, and multi-target scenarios.

This work is supported by National Key Laboratory of Space Intelligent Control Foundation under Grant No. HTKJ2025KL502014, and
Shanghai Academy of Spaceﬂight Technology (SAST) Foundation under
Grant No. SAST2025-012.
### Data availability
Data will be made available on request.
Appendix A. Conﬁguration evolution and recognition under
eccentric reference-orbit conditions
To evaluate the applicability of HiGM-mixs beyond near-circular
reference-orbit conditions, the TH/YA analytical solution [45,46] is
used to analyze eccentricity-induced conﬁguration evolution. To separate the inﬂuence of orbital eccentricity from that of the initial orbital phase, the feature points are placed at the periapsis of the reference orbit, i.e., 𝑓𝑝 = 0, and the corresponding constant coeﬃcients
of the TH solution are determined from the same initial relative
states. The resulting evolution trends are numerically validated using the 𝐽4 orbital model. The complete results are summarized in
Table A.8.
The results show that orbital eccentricity generally increases the
radial excursion and introduces nonuniform along-track drift. Consequently, several drift, ﬂy-by, ﬂy-around, and leap conﬁgurations gradually evolve toward geometrically related classes, while the elliptical conﬁgurations may lose trajectory closure. In contrast, the two ﬁxed-point
conﬁgurations remain bounded because their ideal TH solutions contain no (𝐾(𝑓 ))-dependent secular term. Although increasing eccentricity
makes the boundaries between similar conﬁgurations less distinct, most
predictions within the tested range remain consistent with the evolved
geometric conﬁgurations. These results indicate that HiGM-mixs retains
a certain degree of conﬁguration recognition and generalization capability under nonzero-eccentricity conditions.

### CRediT authorship contribution statement
Yuhang Wang: Writing – original draft, Validation, Data curation;
Yuhan Liu: Software, Methodology; Pengyu Wang: Supervision, Funding acquisition, Conceptualization; Yanning Guo: Writing – review &
editing, Validation, Methodology; Robert Fonod: Validation, Methodology, Conceptualization.
Declaration of generative AI and AI-assisted technologies in the
manuscript preparation process
During the preparation of this work, the authors used ChatGPT, only
to assist with language polishing and grammar reﬁnement. The authors
reviewed and edited the output as needed and take full responsibility
for the content of the published article.
### Declaration of competing interest
The authors declare that they have no known competing ﬁnancial
interests or personal relationships that could have appeared to inﬂuence
the work reported in this paper.

16

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 016](pages/page-016.jpg)

</details>

---

## PDF page 017

[原版页面图（第 17 页）](pages/page-017.jpg)

Aerospace Science and Technology 180 (2027) 113765

Y. Wang, Y. Liu, P. Wang et al.

Table A.8
Conﬁguration evolution and model predictions for diﬀerent orbital motion intentions on eccentric reference orbits.
For each intention, 2000 trajectories are propagated for 36 h from their initial states and segmented into observation
windows of 20 time steps.
Label

Nominal CW
conﬁguration

Possible
conﬁgurations

Conﬁguration-evolution trend

Top-3 (> 1%) predictions

𝑝1

Forward
Curvilinear
Drift

𝑝1 , 𝑝3 , 𝑝6

Radial: Increasing excursion with
possible 𝑦-axis crossing.
Along-track: Accumulating positive-𝑦
drift with possible drip-shaped
deformation.

𝒆 = 𝟎.𝟎𝟐: 𝑝1 92.38%, 𝑝3 6.22%.
𝒆 = 𝟎.𝟏𝟎: 𝑝1 62.21%, 𝑝6 25.66%, 𝑝3 8.35%.

𝑝2

Backward
Curvilinear
Drift

𝑝2 , 𝑝4 , 𝑝8

Radial: Increasing excursion with
possible 𝑦-axis crossing.
Along-track: Accumulating negative-𝑦
drift with possible drip-shaped
deformation.

𝒆 = 𝟎.𝟎𝟐: 𝑝2 99.48%.
𝒆 = 𝟎.𝟏𝟎: 𝑝2 60.66%, 𝑝8 17.06%, 𝑝6
12.08%.

𝑝3

Drip-Shaped
Forward
Fly-by

𝑝1 , 𝑝3 , 𝑝6

Radial: Increasing excursion with
possible 𝑦-axis crossing.
Along-track: Accumulating positive-𝑦
drift with enhanced drip-shaped
motion.

𝒆 = 𝟎.𝟎𝟐: 𝑝3 61.81%, 𝑝1 24.50%, 𝑝6
11.58%.
𝒆 = 𝟎.𝟏𝟎: 𝑝6 36.12%, 𝑝3 30.57%, 𝑝1
26.89%.

𝑝4

Drip-Shaped
Backward
Fly-by

𝑝2 , 𝑝4 , 𝑝8

Radial: Increasing excursion with
possible 𝑦-axis crossing.
Along-track: Accumulating negative-𝑦
drift with enhanced drip-shaped
motion.

𝒆 = 𝟎.𝟎𝟐: 𝑝2 89.44%, 𝑝4 5.24%, 𝑝1 5.01%.
𝒆 = 𝟎.𝟏𝟎: 𝑝2 63.06%, 𝑝8 16.43%, 𝑝6 9.30%.

𝑝5

Drip-Shaped
Forward
Fly-Around

𝑝1 , 𝑝5 , 𝑝6

Radial: Repeated 𝑦-axis crossings with
increasing excursion.
Along-track: Drip-shaped oscillation
with accumulating positive-𝑦 drift.

𝒆 = 𝟎.𝟎𝟐: 𝑝5 49.39%, 𝑝6 32.38%, 𝑝14
7.96%.
𝒆 = 𝟎.𝟏𝟎: 𝑝6 30.87%, 𝑝5 21.48%, 𝑝1
17.74%.

𝑝6

Front/Rear
Drip-Shaped
Forward Leap

𝑝1 , 𝑝5 , 𝑝6

Radial: Repeated 𝑦-axis crossings with
increasing excursion.
Along-track: Drip-shaped oscillation
with accumulating positive-𝑦 drift.

𝒆 = 𝟎.𝟎𝟐: 𝑝6 81.81%, 𝑝14 6.93%, 𝑝1 4.89%.
𝒆 = 𝟎.𝟏𝟎: 𝑝6 52.62%, 𝑝1 15.67%, 𝑝14
13.76%.

𝑝7

Drip-Shaped
Backward
Fly-Around

𝑝2 , 𝑝7 , 𝑝8

Radial: Repeated 𝑦-axis crossings with
increasing excursion.
Along-track: Drip-shaped oscillation
with accumulating negative-𝑦 drift.

𝒆 = 𝟎.𝟎𝟐: 𝑝8 47.47%, 𝑝4 18.82%, 𝑝7
15.73%.
𝒆 = 𝟎.𝟏𝟎: 𝑝2 67.51%, 𝑝8 15.09%, 𝑝6 6.61%.

𝑝8

Front/Rear
Drip-Shaped
Backward
Leap

𝑝2 , 𝑝7 , 𝑝8

Radial: Repeated 𝑦-axis crossings with
increasing excursion.
Along-track: Drip-shaped oscillation
with accumulating negative-𝑦 drift.

𝒆 = 𝟎.𝟎𝟐: 𝑝8 60.19%, 𝑝4 17.38%, 𝑝2
14.20%.
𝒆 = 𝟎.𝟏𝟎: 𝑝2 66.35%, 𝑝8 16.25%, 𝑝6 6.29%.

𝑝9

Elliptical
Fly-Around

𝑝1 , 𝑝6 , 𝑝9 , 𝑝14

Radial: Increasing excursion with
possible delayed 𝑦-axis crossing.
Along-track: Accumulating positive-𝑦
drift with loss of trajectory closure.

𝒆 = 𝟎.𝟎𝟐: 𝑝14 88.94%, 𝑝9 6.50%, 𝑝10
3.76%.
𝒆 = 𝟎.𝟏𝟎: 𝑝1 64.21%, 𝑝6 17.89%, 𝑝14
8.39%.

𝑝10

Front
Elliptical
Hover

𝑝8 , 𝑝2 , 𝑝10 , 𝑝15

Radial: Increasing excursion with
possible delayed 𝑦-axis crossing.
Along-track: Accumulating negative-𝑦
drift with loss of trajectory closure.

𝒆 = 𝟎.𝟎𝟐: 𝑝15 82.32%, 𝑝10 16.08%, 𝑝9
1.58%.
𝒆 = 𝟎.𝟏𝟎: 𝑝2 39.51%, 𝑝4 23.85%, 𝑝8
18.80%.

𝑝11

Rear
Elliptical
Hover

𝑝8 , 𝑝2 , 𝑝11 , 𝑝15

Radial: Increasing excursion with
possible delayed 𝑦-axis crossing.
Along-track: Accumulating negative-𝑦
drift with loss of trajectory closure.

𝒆 = 𝟎.𝟎𝟐: 𝑝15 70.75%, 𝑝8 14.34%, 𝑝11
11.23%.
𝒆 = 𝟎.𝟏𝟎: 𝑝2 61.32%, 𝑝8 18.52%, 𝑝15
6.20%.

𝑝12

Front
Fixed-point
Hover

𝑝2 , 𝑝12

Radial: No radial motion, 𝑥(𝑓 ) = 0.
Along-track: Bounded periodic
motion on the positive-𝑦 side.

𝒆 = 𝟎.𝟎𝟐: 𝑝12 88.70%, 𝑝3 9.40%, 𝑝15
1.82%.
𝒆 = 𝟎.𝟏𝟎: 𝑝12 79.72%, 𝑝3 13.97%, 𝑝4
3.12%.

𝑝13

Rear
Fixed-point
Hover

𝑝1 , 𝑝13

Radial: No radial motion, 𝑥(𝑓 ) = 0.
Along-track: Bounded periodic
motion on the negative-𝑦 side.

𝒆 = 𝟎.𝟎𝟐: 𝑝13 63.88%, 𝑝1 36.03%.
𝒆 = 𝟎.𝟏𝟎: 𝑝13 56.16%, 𝑝1 42.01%, 𝑝2
1.26%.

𝑝14

Spiral-Shaped
Forward
Fly-Around

𝑝9 , 𝑝14 , 𝑝15

Radial: Increasing excursion with
possible 𝑦-axis crossing.
Along-track: Non-closed motion with
possible drift-direction changes.

𝒆 = 𝟎.𝟎𝟐: 𝑝14 70.16%, 𝑝15 17.25%, 𝑝9
5.17%.
𝒆 = 𝟎.𝟏𝟎: 𝑝8 28.64%, 𝑝4 24.82%, 𝑝2
14.16%.

𝑝15

Spiral-Shaped
Backward
Fly-Around

𝑝2 , 𝑝4 , 𝑝7 , 𝑝8 ,
𝑝15

Radial: Increasing excursion with
possible 𝑦-axis crossing.
Along-track: Non-closed motion with
accumulating negative-𝑦 drift.

𝒆 = 𝟎.𝟎𝟐: 𝑝15 60.17%, 𝑝8 22.01%, 𝑝7
16.67%.
𝒆 = 𝟎.𝟏𝟎: 𝑝2 57.79%, 𝑝8 17.28%, 𝑝4 8.90%.

Note: Higher 𝑒 generally leads to faster and stronger conﬁguration deformation; for 𝑝12 and 𝑝13 , it mainly increases the
along-track variation range.
17

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 017](pages/page-017.jpg)

</details>

---

## PDF page 018

[原版页面图（第 18 页）](pages/page-018.jpg)

Aerospace Science and Technology 180 (2027) 113765

Y. Wang, Y. Liu, P. Wang et al.

### References

[24] X. Tong, H. Cai, A. Hu, J. Zhang, Intention recognition of maneuvering spacecraft cluster using MIC-Net, IEEE Trans. Aerosp. Electron. Syst. 61 (5) (2025)
13286–13304.
[25] H. Zhang, J. Luo, Y. Gao, W. Ma, An intention inference method for the space noncooperative target based on BiGRU-self attention, Adv. Space Res. 72 (5) (2023)
1815–1828.
[26] Q. Sun, L. Zhao, S. Tang, Z. Dang, Orbital motion intention recognition for space
non-cooperative targets based on incomplete time series data, Aerosp. Sci. Technol.
158 (2025) 109912.
[27] Y. Chen, X. Zhang, W. Liao, G. Wei, S. Fan, Orbital behavior intention recognition for
space non-cooperative targets under multiple constraints, Aerospace 12 (6) (2025)
520.
[28] Q. Sun, L. Zhao, Z. Dang, BiGAT: a model for recognizing motion intentions of space
non-cooperative targets, IEEE Trans. Aerosp. Electron. Syst. 61 (2025) 2586–2600.
[29] Y. Yu, Y. Guo, P. Wang, H. Zhang, Intention recognition for space non-cooperative
targets using Kolmogorov-Arnold transformer, Aerosp. Sci. Technol. 170 (2026)
111497.
[30] H. Jing, Q. Sun, Z. Dang, H. Wang, Intention recognition of space noncooperative
targets using large language models, Space: Sci. Technol. 5 (2025) 0271.
[31] W. Yuan, Q. Xia, H. Qian, B. Qiao, J. Xu, B. Xiao, An intelligent hierarchical recognition method for long-term orbital maneuvering intention of non-cooperative satellites, Adv. Space Res. 75 (6) (2025) 5037–5050.
[32] A. Zeng, M. Chen, L. Zhang, Q. Xu, Are transformers eﬀective for time series forecasting?, in: Proceedings of the AAAI Conference on Artiﬁcial Intelligence, Vol. 37,
2023, pp. 11121–11128.
[33] V. Ekambaram, A. Jati, N. Nguyen, P. Sinthong, J. Kalagnanam, Tsmixer: lightweight
mlp-mixer model for multivariate time series forecasting, in: Proceedings of the
29th ACM SIGKDD Conference on Knowledge Discovery and Data Mining, 2023,
pp. 459–469.
[34] S.-A. Chen, C.-L. Li, S.O. Arik, N.C. Yoder, T. Pﬁster, TSMixer: an all-MLP architecture for time series forecast-ing, Trans. Mach. Learn. Res. (2023).
[35] F. Fusco, D. Pascual, P. Staar, D. Antognini, pNLP-Mixer: an eﬃcient all-MLP architecture for language, in: Proceedings of the 61st Annual Meeting of the Association
for Computational Linguistics (Volume 5: Industry Track), 2023, pp. 53–60.
[36] J. You, Y. Wang, A. Pal, P. Eksombatchai, C. Rosenburg, J. Leskovec, Hierarchical
temporal convolutional networks for dynamic recommender systems, in: The World
Wide Web Conference, 2019, pp. 2236–2246.
[37] T. Wang, N. Strodthoﬀ, S4Sleep: elucidating the design space of deep-learning-based
sleep stage classiﬁcation models, Comput. Biol. Med. 187 (2025) 109735.
[38] Q. Sun, L. Zhao, Z. Dang, Comprehensive classiﬁcation of non-periodic relative motion styles of spacecraft: a geometric approach and applications, Astrodynamics 9
(6) (2025) 969–992.
[39] W.H. Clohessy, R.S. Wiltshire, Terminal guidance system for satellite rendezvous, J.
Aerosp. Sci. 27 (9) (1960) 653–658.
[40] J.L. Ba, J.R. Kiros, G.E. Hinton, Layer normalization, (2016). arXiv preprint
arXiv:1607.06450
[41] K. He, X. Zhang, S. Ren, J. Sun, Deep residual learning for image recognition, in:
Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition,
2016, pp. 770–778.
[42] D. Hendrycks, K. Gimpel, Gaussian error linear units (GELUs), (2016). arXiv preprint
arXiv:1606.08415
[43] D.P. Kingma, J.L. Ba, Adam: a method for stochastic optimization, in: Proceedings
of the International Conference on Learning Representations (ICLR), 2015. https:
//doi.org/10.48550/arXiv.1412.6980
[44] T.S. Kelso, CelesTrak: Satellite Orbital Data, 2025, (https://celestrak.org/satcat/).
Accessed: 2025-12-11.
[45] J. Tschauner, P. Hempel, Rendezvous zu einem in elliptischer Bahn umlaufenden
Ziel, Astronaut. Acta 11 (2) (1965) 104–109.
[46] K. Yamanaka, F. Ankersen, New state transition matrix for relative motion on an
arbitrary elliptical orbit, J. Guid. Control Dyn. 25 (1) (2002) 60–66.

[1] J.-C. Liou, N.L. Johnson, Risks in space from orbiting debris, Science 311 (5759)
(2006) 340–341.
[2] C. Mu, S. Liu, M. Lu, Z. Liu, L. Cui, K. Wang, Autonomous spacecraft collision avoidance with a variable number of space debris based on safe reinforcement learning,
Aerosp. Sci. Technol. 149 (2024) 109131.
[3] C. Pardini, L. Anselmo, Evaluating the impact of space activities in low earth orbit,
Acta Astronaut. 184 (2021) 11–22.
[4] B. Wang, S. Li, J. Mu, X. Hao, W. Zhu, J. Hu, Research advancements in key technologies for space-based situational awareness, Space: Sci. Technol. 2022 (2022)
9802793.
[5] B.D. Little, C.E. Frueh, Space situational awareness sensor tasking: comparison of
machine learning with classical optimization methods, J. Guid. Control Dyn. 43 (2)
(2020) 262–273.
[6] C. Han, Y. Gu, X. Sun, S. Liu, Rapid algorithm for covariance ellipsoid model based
collision warning of space objects, Aerosp. Sci. Technol. 117 (2021) 106960.
[7] Z. Liao, S. Wang, J. Shi, S. Zhiyong, Y. Zhang, M.B. Sial, Cooperative situational
awareness of multi-UAV system based on improved D-S evidence theory, Aerosp.
Sci. Technol. 142 (2023) 108605.
[8] S. Le Hegarat-Mascle, I. Bloch, D. Vidal-Madjar, Application of Dempster-Shafer evidence theory to unsupervised classiﬁcation in multisource remote sensing, IEEE
Trans. Geosci. Remote Sens. 35 (4) (1997) 1018–1031.
[9] O.C. Schrempf, D. Albrecht, U.D. Hanebeck, Tractable probabilistic models for intention recognition based on expert knowledge, in: 2007 IEEE/RSJ International
Conference on Intelligent Robots and Systems, 2007, pp. 1429–1434.
[10] B.I. Ahmad, J.K. Murphy, S. Godsill, P.M. Langdon, R. Hardy, Intelligent interactive displays in vehicles with intent prediction: a bayesian framework, IEEE Signal
Process. Mag. 34 (2) (2017) 82–94.
[11] A. Koenig, T. Rehder, S. Hohmann, Exact inference and learning in hybrid Bayesian
networks for lane change intention classiﬁcation, in: 2017 IEEE Intelligent Vehicles
Symposium (IV), 2017, pp. 1535–1540.
[12] J. Margarito, R. Helaoui, A.M. Bianchi, F. Sartor, A.G. Bonomi, User-independent
recognition of sports activities from a single wrist-worn accelerometer: a templatematching-based approach, IEEE Trans. Biomed. Eng. 63 (4) (2015) 788–796.
[13] Y. LeCun, Y. Bengio, G. Hinton, Deep learning, Nature 521 (7553) (2015) 436–444.
[14] H. Zhang, J. Zhang, Z. Zhang, X. Ru, M. Shen, Intention inference for spacecraft proximity maneuver using cascaded neural network, Aerosp. Sci. Technol. 168 (2026)
111128.
[15] C. Li, K. Wang, Y. Song, P. Wang, L. Li, Air target intent recognition method combining graphing time series and diﬀusion models, Chin. J. Aeronaut. 38 (1) (2025)
103177.
[16] N. Mohammadi Foumani, L. Miller, C.W. Tan, G.I. Webb, G. Forestier, M. Salehi,
Deep learning for time series classiﬁcation and extrinsic regression: a current survey,
ACM Comput. Surv. 56 (9) (2024) 1–45.
[17] J.F. Torres, D. Hadjout, A. Sebaa, F. Martínez-Álvarez, A. Troncoso, Deep learning
for time series forecasting: a survey, Big Data 9 (1) (2021) 3–21.
[18] Y. Zhang, P. Lu, Y. Wang, Intention recognition of non-cooperative space targets
based on GMM-HMM, IFAC-Pap. 59 (20) (2025) 1279–1284.
[19] R. Zhao, Intention recognition method for spatial non-cooperative target based on
improved random forest, Adv. Space Res. 77 (1) (2026) 714–728.
[20] Q. Sun, Z. Dang, Deep neural network for non-cooperative space target intention
recognition, Aerosp. Sci. Technol. 142 (2023) 108681.
[21] J. Li, Z. Yang, Y. Luo, Intention inference for space targets using deep convolutional
neural network, Adv. Space Res. 75 (2) (2025) 2184–2200.
[22] Q. Wen, T. Zhou, C. Zhang, C. Weiqi, Z. Ma, J. Yan, L. Sun, Transformers in time
series: a survey, in: Proceedings of the 32nd International Joint Conference on Artiﬁcial Intelligence (IJCAI-23), International Joint Conferences on Artiﬁcial Intelligence
Organization, 2023, pp. 6778–6786.
[23] G. Zerveas, S. Jayaraman, D. Patel, A. Bhamidipaty, C. Eickhoﬀ, A transformer-based
framework for multivariate time series representation learning, in: Proceedings of
the 27th ACM SIGKDD Conference on Knowledge Discovery & Data Mining, 2021,
pp. 2114–2124.

18

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 018](pages/page-018.jpg)

</details>

---

