# Conformal prediction for byte-level CPS traffic classification under adversarial attacks

- DOI: [ 10.1016/j.comnet.2026.112840 ](https://doi.org/10.1016/j.comnet.2026.112840)
- 原始文件：`Conformal prediction for byte-level CPS traffic classification under adversarial attacks-Karanam和Ramamurthy -2026.pdf`
- PDF 页数：11
- 转换方式：按原 PDF 页序提取英文文本；公式、图表和排版请与对应的原版页图或 [固定宽度文本](layout.txt) 交叉核对。

> 自动格式转换，非翻译、非摘要。标题与页码导航为转换时添加。原文的疑点未作改写；数学上下标、表格行列和阅读顺序可能有提取误差。

## 页面导航

[p. 1](#pdf-page-001) · [p. 2](#pdf-page-002) · [p. 3](#pdf-page-003) · [p. 4](#pdf-page-004) · [p. 5](#pdf-page-005) · [p. 6](#pdf-page-006) · [p. 7](#pdf-page-007) · [p. 8](#pdf-page-008) · [p. 9](#pdf-page-009) · [p. 10](#pdf-page-010) · [p. 11](#pdf-page-011)

## PDF page 001

[原版页面图（第 1 页）](pages/page-001.jpg)

Computer Networks 290 (2026) 112840

Contents lists available at ScienceDirect

Computer Networks
journal homepage: www.elsevier.com/locate/comnet

Conformal prediction for byte-level CPS traffic classification under
adversarial attacksI
Venkat Sai Suman Lamba Karanam a
a
b

,∗, Byrav Ramamurthy b

Department of Computer Science, Bowling Green State University, Bowling Green, OH, USA
School of Computing, University of Nebraska-Lincoln, Lincoln, NE, USA

ARTICLE

INFO

Dataset link: https://github.com/saisumanv/co
nformal-for-byte-level-adversarial-classification

Keywords:
AI for cybersecurity
Networked cyber–physical systems
Byte-level traffic classification
Adversarial machine learning
Uncertainty quantification
Conformal prediction
Smart grids
Carlini–Wagner

### ABSTRACT
AI-driven traffic classification is increasingly used in networked cyber–physical systems (CPS) (e.g., smart grids)
to enable monitoring from packet-byte representations, without relying on protocol-specific parsing. However,
recent work shows that learning-based traffic classifiers can be vulnerable to adaptive adversarial manipulation
of observed packet bytes, leading to severe degradation and brittle decisioning at runtime. In this paper,
we propose a security-oriented traffic classification framework that integrates adversarial robustness with
calibrated uncertainty quantification for CPS networks. Our approach employs a byte-level representation that
requires no protocol-specific feature engineering, evaluates robustness under adaptive Carlini–Wagner attacks,
and incorporates conformal prediction to provide statistical risk control on predictions during inference.
Across multiple CPS traffic datasets, we show that adversarial perturbations substantially reduce classification
performance, while adversarial retraining improves robustness. Further, conformal prediction exposes lowconfidence regimes and supports reliable operational handling of suspicious or adversarial traffic via selective
prediction (accept/reject) with coverage guarantees.

### 1. Introduction
Recent innovations in Machine Learning (ML) and Artificial Intelligence (AI), while producing advanced security mechanisms for networked cyber–physical systems (CPS), have also enabled more stealthy
and adaptive adversarial attacks [1]. This tension is especially visible in networked CPS settings such as smart-grid (SG) substation
networks, where monitoring and threat detection must operate under
tight latency constraints and heterogeneous protocol stacks. In practice,
many deployments increasingly rely on AI-driven traffic classification
to infer device identity, application intent, or anomalous behavior
without decrypting payloads. This is appealing for operational reasons,
but it introduces a fragile dependency: if the learned traffic model fails
under shift or manipulation, the security monitor can make incorrect
high-confidence decisions exactly when it matters most.
Motivated by this, we focus on a concrete but widely representative
setting: byte-level traffic classification in SG-like CPS networks under
an adaptive packet-byte adversary. Prior work (including in IoT/NIDS
settings) has shown that learning-based traffic classifiers can be evaded
by small perturbations to features or bytes, leading to severe degradation and brittle runtime behavior [2]. In CPS, this brittleness is
operationally dangerous: a wrong confident label can trigger automated

actions (blocking, isolation, failover) that propagate into physical consequences. The practical question is When the model is being fooled, can
the system know it is being fooled, and can it handle that case in a controlled
way?
What we do (and what we do not do). We do not revisit the question
of whether encrypted payload bytes contain device-specific signal; we
assume such signal exists as is common in deployed monitoring systems. Instead, our focus is security-oriented: we stress-test a byte-level
traffic classifier under an adaptive attacker, and we add a calibrated
uncertainty layer that turns raw model confidence into a principled
risk-control knob at inference time.
Scope: general networked CPS vs. smart grids, and offline evaluation.
Our framework targets networked CPS broadly. We use SG substation communication as a representative and thoroughly instrumented
case because of its strong regularity and operational stakes, and Section 2.1 states this scope precisely. We conduct all experiments in this
paper offline, i.e., training, calibration, and adversarial-sample generation operate on previously captured traffic segments rather than in a
live, streaming deployment. We return in Section 7 to the additional

I This article is part of a Special issue entitled: ‘Artificial Intelligence for Security in Networked CPS’ published in Computer Networks.
∗ Corresponding author.

E-mail address: vlambak@bgsu.edu (V.S.S.L. Karanam).
https://doi.org/10.1016/j.comnet.2026.112840
Received 31 January 2026; Received in revised form 3 September 2026; Accepted 2 October 2026
Available online 14 October 2026
1389-1286/© 2026 The Authors. Published by Elsevier B.V. This is an open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/).

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 001](pages/page-001.jpg)

</details>

---

## PDF page 002

[原版页面图（第 2 页）](pages/page-002.jpg)

Computer Networks 290 (2026) 112840

V.S.S.L. Karanam and B. Ramamurthy

Fig. 1. Workflow of our approach: (1) Packet preprocessor (Section 3.2) transforms observed packet bytes into a protocol-agnostic representation. (2) A
lightweight traffic classifier (Classifier C) learns device/traffic signatures directly from bytes (Section 3). (3) A CW-based adversarial attack model trains
against Classifier C under a grey-box view to generate byte-level evasive samples (Section 4). (4) A conformal layer converts softmax outputs into calibrated
prediction sets and provides an operational accept/abstain signal with statistical coverage guarantees (Section 5).

• RQ3. Does adversarial retraining recover robustness, and at what
cost to benign classification performance as the adversarial training fraction increases?
• RQ4. Does conformal prediction coverage provide a reliable,
interpretable signal that the classifier has left its trusted operating
regime under attack, and does this signal track the robustness
gains from adversarial retraining?

considerations that online operation would raise, namely, calibration
drift, concept drift, and rate-limited decision policies.
Why conformal prediction belongs in CPS security. Most traffic classifiers
expose only softmax scores, which are notoriously miscalibrated under distribution shift. In CPS monitoring, the correct behavior under
uncertainty is often to abstain and escalate (e.g., higher-cost analysis,
rate limiting, human review), not to force an unreliable label. Conformal prediction (CP) provides a simple and auditable mechanism to
do this as follows. It produces prediction sets with explicit coverage
guarantees, yielding interpretable operational signals (coverage, abstention rates, thresholds) rather than opaque post-hoc explanations,
emphasizing interpretable and trustworthy AI for CPS security.

Hereafter, we organize the paper as follows. Section 2 presents
the threat model and limitations in current studies. Section 3 presents
the packet preprocessor and Classifier C. Section 4 presents the CWbased adversarial attack generator. Section 5 presents the conformal
prediction component. Section 6 presents the evaluation setup and
results. Section 7 concludes the work.

Contributions and approach. Our approach is summarized in Fig. 1. The
main contributions are:

### 2. Technical background

• Security-oriented byte-level traffic learning for networked
CPS. We present a protocol-agnostic, byte-level pipeline that
avoids protocol-specific feature engineering and supports supervised device/traffic discrimination directly from observed packet
bytes.
• Adaptive adversarial threat modeling at the packet-byte
level. We instantiate a grey-box adversary and implement a
CW-based attack generator tailored to the multi-class CPS setting, showing that subtle byte perturbations can reliably induce
misclassification and degrade monitoring.
• Mitigation with calibrated uncertainty for operational handling. We combine adversarial retraining with conformal prediction to obtain calibrated selective prediction (accept/reject),
enabling risk-aware handling of suspicious traffic with explicit
coverage guarantees.
• Evaluation across CPS/smart-grid datasets with cross-dataset
analysis. We evaluate on multiple publicly available CPS/SG
datasets and show robustness gains and a practical detection
signal from uncertainty under attack.
• Interpretability by design via CP outputs. We emphasize that
our uncertainty outputs are operationally interpretable: coverage/abstention rates and conformal thresholds provide an auditable signal for when the model is reliable, something that
is often more useful in CPS operations than post-hoc feature
attributions on observed packet bytes.

In this section, we describe the adversarial setting considered in
this work and highlight key limitations in existing approaches. We first
present the threat model assumed throughout the paper (Section 2.1),
followed by a discussion of gaps in prior studies on CPS and smart-grid
security (Section 2.2). Fig. 2 shows the threat model.
### 2.1. Threat model
Scope. This work does not assume that payloads are encrypted in all
datasets. Instead, we model a realistic monitoring setting in which a
defender observes packet bytes available at a network tap and trains
a traffic classifier for device/source attribution. Our focus is securityoriented: we stress-test byte-level traffic classifiers under adaptive perturbations of the observed packet-byte representation and quantify reliability via calibrated uncertainty. We explicitly exclude trivial identifiers (e.g., explicit IP/MAC addresses if used as labels) from the feature
representation. Although SG substation communication is our primary
and most thoroughly instrumented case, neither the Packet Preprocessor (Section 3.2) nor Classifier C (Section 3.3) impose SG-specific
structural assumptions; accordingly, Table 1 includes both general
industrial-control traffic (4SICS) and SG-specific protocols (IEC 60870,
IEC 61850, IEC 104). We therefore expect the approach to extend to
other networked CPS domains that exhibit similar byte-level regularities, namely, building automation and process-control networks. We
leave a systematic evaluation of that generalization to future work.
SG substation communication is predominantly continuous and follows a request–response pattern. Master devices initiate communication
with field devices such as Intelligent Electronic Devices (IEDs) or
Remote Terminal Units (RTUs), which respond with status, control,
or sensor data. In addition, field devices may transmit unsolicited
messages such as periodic updates or safety alerts. This communication exhibits strong regularity and tight latency constraints, properties
that have been widely exploited by timing- and flow-based intrusion
detection methods.

Research questions. Concretely, we design the experiments in Section 6
to answer four questions.
• RQ1. Can a shallow, protocol-agnostic byte-level classifier
achieve high device/source identification accuracy on networked
CPS traffic without protocol-specific feature engineering?
• RQ2. How much does an adaptive, grey-box CW attack degrade
this classifier’s performance, and does the degree of degradation
vary across CPS/SG datasets?
2

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 002](pages/page-002.jpg)

</details>

---

## PDF page 003

[原版页面图（第 3 页）](pages/page-003.jpg)

Computer Networks 290 (2026) 112840

V.S.S.L. Karanam and B. Ramamurthy

Fig. 2. Grey-box threat model. The attacker has access to network traffic and to the input–output behavior of the traffic classification model. Adversarial samples
are generated by learning perturbations on packet bytes that preserve validity while inducing misclassification.

However, adversaries that understand these patterns can remain
stealthy by preserving timing characteristics while manipulating packet
contents. Our threat model therefore assumes that an attacker has
gained access to the SG substation network and can observe encrypted
traffic, inject packets, and adapt to the behavior of the deployed
classifier. Consistent with prior work on adversarial ML in CPS and
networked systems [2–5], we adopt a grey-box assumption where the
attacker has partial knowledge of the model and access to its inputs
and outputs, but not full internal parameters.

ensemble framework, and FATRAF [8] explores federated learning over
distributed time-series data. Other approaches focus on measurementbased detection using sensor readings [9]. While effective in their respective settings, these methods are generally vulnerable to adversarial
manipulation and often assume benign operating conditions.
Recent work has begun to address adversarial robustness in CPS,
but most efforts are limited to power-state estimation or sensor-level
attacks rather than network communication [10–13]. At the network
level, adversarial attacks on traffic classifiers and IDSs have been
studied extensively in IoT and enterprise networks [2,14,15], but relatively little work targets SG substation communication, especially for
byte-level encrypted traffic.
More importantly, existing defenses often focus solely on improving
accuracy or robustness, without providing a mechanism to quantify
uncertainty or control risk at runtime. In CPS deployments, a classifier that produces an incorrect high-confidence decision can be more
harmful than one that abstains. This motivates our focus on combining adversarial robustness with calibrated uncertainty quantification,
enabling risk-aware decisioning rather than blind thresholding.

Adversarial objective. The attacker’s goal is not necessarily to disrupt
communication overtly, but to induce confident misclassification by the
traffic classifier while maintaining packet validity. In CPS environments, such misclassification can lead to incorrect automated responses
or delayed detection, both of which carry physical risk. We therefore
model attacks that introduce small perturbations at the packet-byte
level, sufficient to shift the classifier’s decision while remaining within
plausible operational bounds.
Attacker capability. The adversary in our threat model can craft packetbyte representations that are presented to the classifier (e.g., by controlling a compromised endpoint or by injecting their crafted traffic) rather
than claiming cryptographic ciphertext malleability. For this reason,
our adversarial attack operates on the observed byte input used by the
model.

3. A shallow supervised byte-level traffic classifier using NLPinspired byte modeling
We now describe the byte-level traffic classification component
of our framework. We first discuss properties inherent to SG packet
communication that motivate our design choices (Section 3.1). We then
present the Packet Preprocessor (Section 3.2) and the lightweight supervised traffic classification model, referred to as Classifier C (Section 3.3),
which learns device/traffic signatures directly from observed packet
bytes without protocol-specific feature engineering.

Two evaluation views: identification vs. security handling. We explicitly
separate two perspectives in our evaluation: (i) device identification performance, measured via multi-class classification metrics under benign
and adversarial conditions, and (ii) security handling signals, derived
from conformal prediction, which indicate when the classifier is operating outside a reliable regime. The latter is used as an operational
trigger for escalation rather than as a new binary attack detector.

### 3.1. Learning correlations from packet communication

### 2.2. Limitations in current studies

We begin by identifying the types of correlations present in SG
substation communication and how they manifest at the packet-byte
level.

Much of the existing CPS and smart-grid security literature focuses
on the wireless or sensing layers of the infrastructure, where rich
physical-layer signals are available. In contrast, SG substation networks rely largely on wired communication and administrative traffic,
where physical-layer features are not observable and payloads are
often encrypted. As a result, many deployed security mechanisms depend on protocol-specific parsing, timing statistics, or application-level
semantics.
Several ML-based intrusion and anomaly detection systems have
been proposed for SG and ICS environments. MARLA-SG [6] employs
multi-agent deep reinforcement learning, MADICS [7] uses a deep

Intra-packet correlations. A single packet encodes multiple contextsensitive components dictated by the protocol stack, including headers,
control fields, and payload structure. Even when encrypted, this layered encapsulation induces intra-packet correlations: raw bytes within
a packet are not independent, but reflect structured transformations
of underlying protocol semantics. In the byte representation, this implies that individual bytes may be statistically related to other bytes
within the same packet, despite the apparent randomness introduced
by encryption.
3

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 003](pages/page-003.jpg)

</details>

---

## PDF page 004

[原版页面图（第 4 页）](pages/page-004.jpg)

Computer Networks 290 (2026) 112840

V.S.S.L. Karanam and B. Ramamurthy

Fig. 3. The Packet Preprocessor. The output consists of fixed-size binary vectors fed to Classifier C. The packet preprocessor operates on observed packet bytes at
a network tap and does not enforce encryption-only filtering. The output may include payloads, headers, and framing/padding depending on dataset visibility.

Temporal and cross-flow correlations. Packets also exhibit temporal correlations when they occur as part of a communication sequence. In SG
networks, communication typically follows a chained request–response
pattern that may span a single flow or multiple interacting flows (referred to here as nested flows). For example, a master device may initiate
communication with a field device, receive an immediate response,
and subsequently trigger further exchanges across intermediate components. Such interactions introduce spatio-temporal cross-correlations
that extend beyond individual packets.

coarse scale. In our setting, this raises a key question: what invariances
exist in encrypted packet bytes, and how can a CNN exploit them?
Direct application of CNNs to raw packet bytes is challenging because encrypted bytes lack strong local spatial consistency, and because
relevant correlations may span multiple packets and flows. To address
this, we adopt two design principles. First, we strategically increase the
input breadth by batching packets, allowing the model to observe a
wider contextual window. Second, we transform temporal dependencies into a form that can be learned as spatial structure via embedding
and convolution, without imposing strict positional assumptions.
Rather than using Temporal Convolutional Networks (TCNs), which
rely on causal ordering and dilation (both problematic for observed
packet bytes), we employ a learned embedding layer as the first stage of
the model. The embedding assigns contextual meaning to each binary
input vector and enables the network to learn correlations among
packets despite obfuscation and positional variation.
The resulting model architecture, shown in Fig. 4, consists of an
embedding layer, a single 1D convolutional layer with ReLU activation,
a global max-pooling layer, and a final dense layer with softmax
activation. The output dimension corresponds to the number of known
devices, with an additional class reserved for unidentified or anomalous
traffic. The use of global pooling allows the model to remain insensitive
to positional variance and reduces the need for deeper fully connected
layers.
Overall, Classifier C is designed to balance expressiveness and efficiency. It captures intra-packet and cross-packet correlations while
remaining shallow enough to be practical for CPS monitoring environments with tight computational and latency constraints.

Concept drift. Packet sequences further exhibit concept drift due to
variability in packet types, protocol states, routing paths, and ordering
of events. Concept drift may occur within a single flow (e.g., different
stages of a control exchange) or across multiple flows (e.g., different
device types communicating with a shared server). From a security
perspective, this variability complicates the use of rigid protocol- or
timing-based features and motivates a protocol-agnostic modeling approach that can accommodate heterogeneous standards and network
upgrades.
Impact of protocol structure and partial obfuscation. Packet-byte representations in CPS networks often reflect a mixture of protocol structure
(headers, control fields, framing) and application content. Depending
on the dataset and deployment, payloads may be plaintext, partially
encoded, or encrypted at higher layers. Consequently, individual byte
positions can carry stable protocol artifacts that a classifier may exploit.
This motivates our emphasis on robustness and calibrated uncertainty:
models that appear highly accurate under benign conditions may fail
sharply under adaptive manipulation or distribution shift.

### 4. Adversarial attack generation

### 3.2. Packet preprocessor

To evaluate robustness beyond benign conditions, we explicitly
model adaptive adversarial manipulation of encrypted traffic. Adversarial attacks aim to induce misclassification by introducing small,
carefully crafted perturbations to the input samples while preserving
validity and plausibility. In the context of networked CPS, such attacks
are particularly dangerous because they can remain stealthy, evade
monitoring, and trigger incorrect automated responses.
We adopt the Carlini–Wagner (CW) attack [17] as our adversarial
generation mechanism and integrate it into the grey-box threat model
described in Section 2.1. CW is a strong optimization-based attack
that has been shown to reliably bypass defenses across a range of ML
models, making it suitable as a stress test for CPS traffic classifiers.

The Packet Preprocessor, shown in Fig. 3, is inspired by NLP techniques applied to binary inputs, as previously explored in domains such
as malware analysis [16]. Its design serves two primary goals: (i) enabling the learning model to capture high-level representations of correlations, cross-correlations, and concept drift directly from observed
bytes, and (ii) offloading as much structural processing as possible
from the ML model itself, allowing for a shallow and computationally
efficient architecture.
The preprocessor operates as follows. Raw packets are read from
pcap captures, and payload bytes are extracted while source identifiers
(e.g., IP addresses) are retained as labels. Packets are grouped into
randomized batches of length 𝑀, which increases the effective input
breadth and exposes temporal structure to the model. Each batch is
then string-encoded and converted into a binary corpus representation.
Finally, vectors are padded to a uniform length, yielding fixed-size
binary inputs suitable for neural processing.

### 4.1. Attack generation algorithm
Consistent with our threat model, we assume a grey-box adversary. The attacker has access to network traffic, observes the input–
output behavior of the classification model, and can adapt perturbations accordingly, but does not require direct access to internal model
parameters.
Let 𝑆 = {𝑆1 , 𝑆2 , … , 𝑆𝑛 } denote the set of input samples fed to the
traffic classification model 𝐶. The model 𝐶 is a multi-class classifier

### 3.3. Traffic classification model
Convolutional Neural Networks (CNNs) are well known for capturing high-level patterns when some degree of invariance exists at a
4

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 004](pages/page-004.jpg)

</details>

---

## PDF page 005

[原版页面图（第 5 页）](pages/page-005.jpg)

Computer Networks 290 (2026) 112840

V.S.S.L. Karanam and B. Ramamurthy

Fig. 4. Architecture of the lightweight CNN-based traffic classifier, Classifier C. An embedding layer followed by a single 1D convolutional layer and global max
pooling enables learning from observed byte representations with minimal depth.

over device labels  = {1, … , 𝑚} and produces a softmax probability
̂
vector 𝒑(𝑥)
∈ [0, 1]𝑚 , with predicted label 𝑦(𝑥)
̂
= arg max𝑦∈ 𝑝̂𝑦 (𝑥).
The goal of the adversary is to generate, for each benign sample 𝑆𝑖 , a
corresponding adversarial sample 𝑆𝑖′ such that 𝐶(𝑆𝑖′ ) yields an incorrect
prediction, while 𝑆𝑖′ remains close to 𝑆𝑖 under a chosen distance metric.
This constraint ensures that adversarial samples remain valid packetbyte representations and do not introduce overt anomalies detectable
by simple sanity checks.
Formally, the perturbation must satisfy:

Role in the overall framework. The CW-based attack model serves two
purposes in our framework. First, it provides a principled and strong
adversarial baseline for evaluating the fragility of byte-level traffic classifiers in CPS environments. Second, it generates adversarial samples
that are later used for adversarial retraining (Section 6.3), enabling the
classifier to learn from realistic perturbations. Importantly, adversarial
success is not treated as a binary outcome; instead, the uncertainty
induced by these attacks is explicitly quantified and operationalized via
conformal prediction in the subsequent section.

𝐷(𝑆𝑖 , 𝑆𝑖′ ) ≤ 𝜖,

### 5. Conformal prediction for calibrated selective inference

(1)

where 𝐷(⋅, ⋅) is a distance metric (e.g., 𝐿2 ) and 𝜖 controls the perturbation magnitude.
The CW attack formulates adversarial generation as the following
optimization problem:
(
)
min
𝐿2 (𝑆𝑖 , 𝑆𝑖′ ) + 𝑐 ⋅ 𝑓 (𝑆𝑖′ ) ,
(2)
′

The traffic classifier described in Section 3 outputs a softmax probability vector for each input sample. While these probabilities are useful
for ranking candidate device labels, they do not provide a reliable
measure of uncertainty under distribution shift or adversarial manipulation. In CPS settings, acting on such uncalibrated confidence scores
can be risky. We therefore apply conformal prediction (CP) as a posthoc calibration step to convert classifier outputs into prediction sets
with formal coverage guarantees.
Conformal prediction is distribution-free and requires only an exchangeability assumption between calibration and test samples. This
makes it well suited for networked CPS environments, where modeling
the full data-generating process is often infeasible.

𝑆𝑖

where 𝑐 > 0 is a user-defined constant that balances distortion against
attack success, and 𝑓 (⋅) is a loss function that enforces misclassification.
The loss function is defined as [17,18]:
(
)
𝑓 (𝑆𝑖′ ) = max max 𝑍𝑗 (𝑆𝑖′ ) − 𝑍𝑡 (𝑆𝑖′ ), −𝑘 ,
(3)
𝑗≠𝑡

where 𝑍(⋅) denotes the logits output by classifier 𝐶, 𝑡 is the target class
(or any class different from the true label in the untargeted setting),
and 𝑘 controls the confidence margin of the misclassification.
To enforce valid input bounds, CW employs a box-constrained
optimization via a change-of-variables formulation. Specifically, we
introduce an auxiliary variable 𝑤𝑖 such that:

Classifier outputs. Let 𝐶 denote the trained multi-class classifier over
device labels  = {1, … , 𝑚}. For an input sample 𝑥, the classifier
∑
̂
outputs a probability vector 𝒑(𝑥)
∈ [0, 1]𝑚 , where 𝑦∈ 𝑝̂𝑦 (𝑥) = 1.
Calibration set and nonconformity scores. Let cal = {(𝑥𝑖 , 𝑦𝑖 )}𝑛𝑖=1 be a
held-out calibration dataset that is disjoint from the training and test
sets. For each calibration sample, we compute a nonconformity score
based on the classifier’s confidence in the true label:

𝑆𝑖′ = 12 (tanh(𝑤𝑖 ) + 1),
which ensures that adversarial samples remain within the allowed input
range. Under this transformation, the 𝐿2 distance term becomes:

𝑠𝑖 = 1 − 𝑝̂𝑦𝑖 (𝑥𝑖 ).

‖
‖
𝐿2 (𝑆𝑖 , 𝑆𝑖′ ) = ‖ 12 (tanh(𝑤𝑖 ) + 1) − 𝑆𝑖 ‖ .
‖
‖2

Lower scores correspond to confident correct predictions, while higher
scores indicate uncertainty or error.

(4)

We solve the resulting optimization using gradient descent with the
Adam optimizer. Each update step is given by:
′
′
𝑆𝑖,new
= 𝑆𝑖,old
− 𝛼 ⋅ Adam(cost),

(6)

Quantile threshold. Fix a target miscoverage level 𝛼 ∈ (0, 1). We compute the conformal threshold 𝑞𝛼 as the empirical (1 − 𝛼) quantile of the
calibration scores, using the standard finite-sample correction:
(
)
𝑞𝛼 = Quantile {𝑠𝑖 }𝑛𝑖=1 , ⌈(𝑛 + 1)(1 − 𝛼)⌉ ∕(𝑛 + 1) .
(7)

(5)

where 𝛼 is the learning rate and cost = 𝐿2 (𝑆𝑖 , 𝑆𝑖′ ) + 𝑐 ⋅ 𝑓 (𝑆𝑖′ ).

Prediction sets. For a new test sample 𝑥, the conformal prediction set
is defined as:

CW under bytes only setting (discrete-byte realization). Although CW
optimization is performed in a continuous relaxation (𝑡𝑎𝑛ℎ bounds),
we project each resulting adversarial sample back to a valid bytedomain representation. To do this, we clip [0, 1] (or [0, 255) depending
on normalization) and quantize (discrete to continuous) it to the nearest
representable byte value before evaluation.

𝛤𝛼 (𝑥) = {𝑦 ∈  ∶ 1 − 𝑝̂𝑦 (𝑥) ≤ 𝑞𝛼 }.

(8)

Intuitively, 𝛤𝛼 (𝑥) contains all labels that are sufficiently compatible
with the classifier’s output under the calibrated threshold.
5

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 005](pages/page-005.jpg)

</details>

---

## PDF page 006

[原版页面图（第 6 页）](pages/page-006.jpg)

Computer Networks 290 (2026) 112840

V.S.S.L. Karanam and B. Ramamurthy

Table 1
Datasets used in evaluation. We use benign traffic segments for training and evaluation
of device/source identification, and then generate adversarial variants of those samples
for robustness testing.
Dataset

Description

4SICS [19]

Industrial control network traffic collected from ICS equipment and
controllers. We use subdatasets containing device-to-device
communications representative of CPS monitoring settings.
Substation-network traffic generated using an intrusion injection
framework over IEC 60870-style communication. We use the benign
portions for the adversarial stress test and treat device/source
identity as the multi-class label.
Synthetic IEC-61850 substation traffic including normal and
disturbance scenarios. We use benign segments for training and
generate adversarial samples to study model fragility.
Emulated power-grid network traffic with multiple scenarios over
IEC-104. We use benign traffic to train and then apply byte-level
adversarial perturbations to evaluate robustness under a grey-box
attacker.

IEC60870-IEC IDS [20]

IEC-61850-GOOSE [21]

RICSel21-IEC104 [22]

Table 2
Training and validation results for Classifier C.

Coverage guarantee. Under the exchangeability assumption between
calibration and test data, conformal prediction guarantees:
(
)
Pr 𝑌 ∈ 𝛤𝛼 (𝑋) ≥ 1 − 𝛼.
(9)
We refer to 𝛼 as the conformal risk level.
Selective prediction for CPS monitoring. We use the conformal prediction
set to implement a simple selective prediction policy:
• If 𝛤𝛼 (𝑥) is empty, the classifier abstains and the sample is flagged
for further inspection.
• If 𝛤𝛼 (𝑥) is non-empty, the prediction is accepted. In more conservative settings, automated actions may be taken only when
|𝛤𝛼 (𝑥)| = 1.

Dataset

Train. Loss

Val. Loss

AUC

Accuracy

Max. Epoch

4SICS

0.0028
0.04
0.02

0.0005
0.024
0.011

0.996
0.999
0.999

0.999
0.994
0.997

2
2
25

IEC60870-IEC IDS

0.026

0.023

0.999

0.995

5

IEC-61850-GOOSE

0.0588
0.0349
0.047

0.071
0.1102
0.1507

0.999
0.999
0.998

0.9762
0.977
0.952

500
500
500

IEC61850-IEC MS

0.0199

0.0166

1.00

0.997

125

RICSel21-IEC104

0.0036

0.002

0.99

0.999

1

datasets that include labeled intrusions, we restrict training and calibration to benign segments only. This avoids mixing conventional
intrusions with adversarial examples and keeps the stress test focused
on the adaptive byte-level attacker defined in Section 4.

This approach converts raw softmax outputs into calibrated decision
logic with an explicit and interpretable risk parameter. Rather than
forcing a potentially incorrect label under adversarial conditions, the
system can defer decisions when uncertainty is high, which is often
preferable in CPS security pipelines.

### 6.2. Traffic classification results
We split each dataset into 80% training and 10% held-out data using
stratified random sampling over device/source labels; classes with two
or fewer samples are removed before splitting, since they cannot be
stratified. The classifier is trained to minimize categorical cross-entropy
using Adam (learning rate 10−5 ) with a training mini-batch size of 32.
Each dataset is trained for a fixed epoch budget, reported in the last
column of Table 2. Unless stated otherwise, all remaining hyperparameters are held fixed across datasets. Appendix gives the complete
architecture, hyperparameter, and split configuration required to reproduce these results. For subclasses that have very few samples in one or
more classes, we report the macro averages (marked with a †) since the
support-weighted averages for those datasets is dominated by a single
large class and thus hides the behavior of rare classes.

### 6. Experimental evaluation and results
This section describes the experimental setup and evaluation results
for the three components in Fig. 1: (i) the byte-level traffic classifier (Classifier C), (ii) the CW-based adversarial attack generator, and
(iii) conformal prediction for calibrated selective inference. We report
results across multiple CPS/smart-grid network datasets to assess (a)
benign device identification performance, (b) robustness degradation
under attack, (c) robustness recovery via adversarial retraining, and
(d) whether CP provides a stable operational signal under adversarial
manipulation.
### 6.1. Datasets

Training and validation behavior. Table 2 reports training/validation
loss and accuracy for Classifier C. Most datasets converge quickly, while
some (e.g., the IEC-61850-GOOSE scenarios) require more epochs due
to scenario variability and label imbalance.

Although our motivation includes encrypted monitoring settings,
several evaluated CPS datasets contain predominantly plaintext or
structured protocol payloads. Due to this reason, we frame our inputs
as observed packet-byte traffic rather than assuming ciphertext-only
payloads.
We evaluate on publicly available datasets representative of networked CPS and smart-grid communication (Table 1). Each dataset
contains one or more scenarios/subdatasets. We retain subdatasets that
have sufficient volume and stable labeling for supervised device/source
identification.

Benign test performance. Table 3 reports device/source identification
performance on the benign test set. We report weighted-averaged metrics as the primary summary due to extreme label imbalance and rare
device classes in several datasets. Macro-averaged metrics are therefore
omitted from the main tables (see Fig. 5).
### 6.3. Adversarial attack on traffic classification

Benign-only training split. Our adversarial evaluation is performed by
generating adversarial samples from benign traffic. Therefore, for

We next evaluate the CW-based adversarial attack (Section 4)
against Classifier C. For each benign test sample, we generate an
6

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 006](pages/page-006.jpg)

</details>

---

## PDF page 007

[原版页面图（第 7 页）](pages/page-007.jpg)

Computer Networks 290 (2026) 112840

V.S.S.L. Karanam and B. Ramamurthy

Table 3
Benign device/source identification performance of Classifier C on held-out test sets (no
adversarial perturbations).
Dataset

Accuracy

Weighted-F1

Weighted-Recall

Weighted-Precision

4SICS

1.0
0.998
0.999

1.0
0.99
0.999

1.0
0.99
0.93†

1.0
0.99
0.94

IEC60870-IEC IDS

0.9996

0.9945

0.9996

0.99

IEC-61850-GOOSE

0.99
1.0
1.0

0.986
1.0
1.0

0.94†
1.0
1.0

0.99
1.0
1.0

IEC61850-IEC MS

1.0

1.0

1.0

1.0

RICSel21-IEC104

0.999

0.999

0.999

0.999

(a)

(b)

(c)

(d)

(e)

(f)

(g)

(h)

Fig. 5. Training dynamics (accuracy, loss, AUC) for representative datasets and subdatasets.
Table 4
Performance of Classifier C under CW-based adversarial attack.
Dataset

Accuracy

Weighted-F1

Weighted-Recall

Weighted-Precision

4SICS

0.60
0.29
0.10

0.54
0.18
0.09

0.60
0.29
0.10

0.60
0.13
0.14

IEC60870-IEC IDS

0.23

0.09

0.23

0.05

IEC-61850-GOOSE

0.00
0.02
0.02

0.00
0.00
0.00

0.00
0.02
0.25†

0.00
0.01
0.01

IEC61850-IEC MS

0.01

0.00

0.12†

0.00

RICSel21-IEC104

0.70

0.61

0.76†

0.58

adversarial variant under the same model configuration and report
post-attack device/source-identification performance. The goal of this
experiment is to measure the fragility of byte-level traffic classification
under an adaptive attacker.
Table 4 shows that adversarial perturbations substantially degrade
performance across datasets, often collapsing both accuracy and F1.
This demonstrates that even when benign performance is near-perfect,
the classifier can be driven into unreliable regimes by small, targeted
input manipulations.

accuracy/F1. In some cases, larger adversarial fractions can slightly
reduce benign discrimination, which is consistent with the known
robustness vs. accuracy tradeoff in adversarial learning.
### 6.4. Conformal prediction on the adversarial attack
We apply conformal prediction (Section 5) to quantify when the
classifier is operating in a reliable regime. We use a held-out calibration
set drawn from benign traffic and compute prediction-set coverage
under three conditions: (i) benign test samples, (ii) adversarially perturbed test samples, and (iii) adversarially retrained models evaluated
on adversarial samples.
We set the conformal risk level to 𝛼 = 0.05 (target coverage 0.95).
The results in Table 6 show that overall coverage is near the target
in benign conditions, collapses under CW attack, and recovers after
adversarial retraining. In our setting, this drop serves as a practical

Adversarial retraining. We mitigate the above degradation using adversarial retraining, i.e., we retrain Classifier C with a mixture of
benign samples and CW-generated adversarial samples. We vary the
adversarial fraction in the training set (30%, 40%, 50%) to expose the
robustness–utility tradeoff.
Table 5 shows that adversarial retraining improves robustness substantially across datasets, with some scenarios recovering to high
7

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 007](pages/page-007.jpg)

</details>

---

## PDF page 008

[原版页面图（第 8 页）](pages/page-008.jpg)

Computer Networks 290 (2026) 112840

V.S.S.L. Karanam and B. Ramamurthy

Table 5
Robustness after adversarial retraining for varying adversarial fractions.
Dataset

Adversarial fraction of training set
30%

40%
W-F1

M-F1

Acc.

W-F1

M-F1

Acc.

W-F1

M-F1

4SICS

1.00
0.90
0.88

1.00
0.90
0.86

0.87
0.80
0.14

1.00
0.99
0.84

1.00
0.99
0.81

0.86
0.80
0.12

0.98
0.96
0.88

0.98
0.95
0.84

0.72
0.70
0.12

IEC60870-IEC IDS

0.88

0.87

0.31

0.82

0.81

0.30

0.74

0.72

0.23

IEC-61850-GOOSE

0.85
0.96
0.95

0.77
0.95
0.93

0.11
0.25
0.24

0.85
0.96
0.95

0.77
0.95
0.93

0.11
0.25
0.24

0.85
0.96
0.95

0.77
0.95
0.93

0.11
0.25
0.24

IEC61850-IEC MS

0.91

0.87

0.12

0.91

0.82

0.17

0.91

0.87

0.12

RICSel21-IEC104

0.99

0.978

0.902

0.942

0.87

0.84

0.91

0.826

0.73

Table 6
Overall conformal coverage at 𝛼 = 0.05 (target 0.95) under benign, adversarial,
and adversarially retrained conditions.
Dataset

50%

Acc.

We emphasize that the purpose of CP here is not to create a
new learned attack detector. Instead, CP provides a calibrated accept/abstain mechanism that makes failure modes visible and supports
risk-aware handling in CPS monitoring pipelines.

Overall coverage
Benign

Under CW attack

After adv. retraining

4SICS

0.949
0.949
0.935

0.537
0.300
0.441

0.954
0.950
0.835

IEC60870-IEC IDS

0.948

0.540

0.946

IEC-61850-GOOSE

0.916
0.929
0.937

0.043
0.025
0.013

0.916
0.894
0.920

IEC61850-IEC MS

0.949

0.084

0.936

RICSel21-IEC104

0.942

0.112

0.931

### 6.5. Computational cost and deployment feasibility
Because the intended use case is on-the-fly monitoring, we report
the computational profile of the pipeline in addition to its classification
behavior.
Evaluation platform. We executed all experiments on a single commodity workstation, namely, an HP laptop running Windows with an AMD
Ryzen 5000-series CPU, 64 GB of RAM, and integrated AMD Radeon
graphics. We used no discrete GPU and no CUDA acceleration, and
we ran training, adversarial-sample generation, and inference on the
CPU. We collected the runtime measurements below on this host under
WSL2. This platform establishes an upper bound on the resources the
approach requires, i.e., the pipeline does not depend on accelerator
hardware that a substation monitoring appliance is unlikely to have.
Model complexity. We designed Classifier C to be shallow. We fix its
configuration across datasets, namely, an input length of 𝐿 = 1000
bytes, a byte vocabulary of 256, an embedding width of 8, a single
1D convolution with 128 filters of kernel size and stride 500, and a
128-unit dense layer. Under this configuration the model has 534,945
trainable parameters for the 33-class 4SICS subdataset. Parameter count
varies across datasets only in the final layer (128𝑚 + 𝑚 for 𝑚 device
classes), so the model size is approximately constant at roughly 0.53 M
parameters. A single forward pass requires about 1.04 × 106 multiply–
accumulate operations (≈ 2.1 MFLOPs), dominated by the convolution.
For comparison, this is between two and three orders of magnitude
smaller than the deep byte-level models that malware and traffic analysis typically use. We attribute this reduction to offloading structural
processing into the Packet Preprocessor (Section 3.2).

Fig. 6. Example per-device coverage using class-balanced conformal prediction for 4SICS (Subdataset 2).

signal that the classifier’s outputs should not be trusted blindly and that
the system should abstain/escalate more aggressively.
Since CW perturbations break exchangeability between the benign
calibration set and attacked samples, we must note that the CP coverage guarantee need not hold under attack. In this paper, we interpret coverage/abstention shifts as a diagnostic rather than a violated
guarantee.

Measured cost. We report a representative measurement on IEC60870IEC IDS, the largest of the evaluated captures, with 151,173 training
samples. Training Classifier C for two epochs required 98.4 s, i.e., approximately 49 s per epoch; training cost scales with the sample count
and with the per-dataset epoch budget listed in Table 2. At inference,
the mean latency of a forward pass was 0.069 ms per sample, giving
a sustained throughput of 14,459 samples/s. These inference figures
cover the model forward pass only. The Packet Preprocessor performs
pcap parsing and byte encoding once and offline, and we exclude both
from the measurement. Conformal prediction adds negligible cost at
inference. It requires one comparison of the softmax vector against a
precomputed per-class threshold, i.e., 𝑂(𝑚) work per sample with no
additional forward passes. We perform the calibration step once and
offline, and it reduces to a quantile computation over the calibration
scores. We did not instrument power draw, and we therefore make no
claim regarding energy cost.

Per-device coverage. We also compute class-wise (per-device) coverage
using class-balanced conformal prediction. Fig. 6 shows an example
result for 4SICS (Subdataset 2). Per-device coverage can be informative
when each class has sufficient calibration support. However, in datasets
with rare devices or highly imbalanced class support, per-class CP can
become unstable due to insufficient calibration samples for one or
more devices. For these cases, overall coverage remains the more stable
operational signal.
8

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 008](pages/page-008.jpg)

</details>

---

## PDF page 009

[原版页面图（第 9 页）](pages/page-009.jpg)

Computer Networks 290 (2026) 112840

V.S.S.L. Karanam and B. Ramamurthy

### Declaration of competing interest

Cost of the adversarial components. The CW attack is by far the most
expensive component, since it runs 100 optimization steps per sample
(Appendix). The attacker bears this cost, not the defender, and our
evaluation incurs it offline when generating the adversarial corpora
used for retraining. Adversarial retraining costs approximately the same
as ordinary training per epoch, since the mixed training set is the same
size as the original.

The authors declare the following financial interests/personal relationships which may be considered as potential competing interests:
Byrav Ramamurthy reports a relationship with National Science Foundation that includes: funding grants. If there are other authors, they
declare that they have no known competing financial interests or
personal relationships that could have appeared to influence the work
reported in this paper.

Feasibility remark. Three observations follow. First, the parameter
count and the per-sample operation count are small. Second, the
pipeline requires no accelerator. Third, the conformal layer adds no
forward passes. These three observations suggest that the classification
and conformal layers suit on-the-fly monitoring at substation traffic
rates. We note, however, that our experiments are offline (Section 1),
i.e., the numbers above characterize computational cost and not endto-end behavior in a live capture pipeline, where packet acquisition,
buffering, and preprocessing throughput would also bind. We identify
this online characterization as future work (Section 7).

### Acknowledgments
This work was supported in part by internal research funding from
the Nebraska Center for Energy Sciences Research (NCESR) in collaboration with the Nebraska Public Power District (NPPD), and in part by
the University of Nebraska–Lincoln.
Appendix. Hyperparameters and reproduction details

### 7. Conclusion and future work

This appendix specifies the input representation, model configuration, training procedure, attack parameters, and conformal prediction
settings used to produce all reported results.

Conclusion. This paper studied adversarial fragility and calibrated handling for encrypted traffic classification in networked CPS, with smartgrid substation settings as the main motivating case. We presented
three connected components: (i) a lightweight supervised byte-level
classifier that learns device/source signatures directly from observed
packet bytes without protocol-specific feature engineering (Section 3);
(ii) an adaptive CW-based adversarial attack model that induces misclassification via small byte-level perturbations under a grey-box setting
(Section 4); and (iii) a conformal prediction layer that converts softmax
outputs into prediction sets with coverage guarantees, enabling selective prediction (accept/abstain) for risk-aware monitoring (Section 5).
Across multiple CPS datasets, we observed that near-perfect benign
identification can collapse under adaptive attack, that adversarial retraining recovers substantial robustness, and that conformal coverage
provides a clear signal of when the model is operating outside a reliable
regime.

A.1. Input representation and input-space dimension
Packets are read from the public pcap captures with scapy. The
preprocessing proceeds in three steps, namely, byte extraction, encoding, and length normalization. First, for each packet carrying a payload,
we extract the payload bytes and retain the source IP address as the
class label. We never present the address itself to the model as a
feature. Second, we convert each payload to a decimal-encoded byte
sequence. Third, we pad or truncate the sequence at the tail to a fixed
length 𝐿 = 1000. The input space presented to Classifier C is therefore
{0, … , 255}1000 , i.e., a 1000-dimensional integer vector per sample over
a byte vocabulary of size 𝑉 = 256. We group samples into mini-batches
of 32 during training and 64 during inference.
A.2. Classifier architecture

Limitations. Our evaluation focuses on byte-level perturbation attacks
and a grey-box adversary that adapts to the deployed classifier’s behavior. This does not cover the full space of CPS threats, including replay,
protocol-aware semantic manipulations, coordinated multi-stage campaigns, or attackers constrained by strict protocol validity and timing.
In addition, conformal guarantees rely on exchangeability between calibration and deployment data; under strong and sustained distribution
shift, prediction sets can become less informative even if coverage is
maintained via increased abstention.

Table A.7 gives the layer-by-layer configuration and the resulting
tensor shapes. Note that with a kernel size and stride both equal to
𝑊 = 500 over an input of length 𝐿 = 1000, the convolution produces
two output positions, and the global max pool operates over these two
positions.
A.3. Training configuration

Future work. There are several directions that follow naturally. First,
we will evaluate additional adversarial families beyond CW, including
protocol-constrained and sequence-level manipulations that preserve
higher-level semantics. Second, we will study online deployment constraints, including calibration drift, concept drift, and rate-limited decision policies for abstention and escalation. Third, we will integrate
the framework into a realistic testbed setting and quantify end-toend operational effects (e.g., abstention rates, operator workload, and
response latency) under attack.

• Loss: categorical cross-entropy. Optimizer: Adam, learning rate
10−5 .
• Monitored metrics: categorical accuracy and AUC.
• Training mini-batch size 32; inference batch size 64.
• Epoch budget: fixed per dataset, as listed in the final column of
Table 2.
• Splits: stratified sampling over device/source labels with a training fraction of 0.8 and a held-out fraction of 0.1, using a fixed
random_state of 4. The remaining 10% of each dataset is not
used by this draw. We drop classes with two or fewer samples
before splitting, since they cannot be stratified. For this reason,
some datasets report fewer device classes than are nominally
present in the capture.
• Random seeds: NumPy 2 and TensorFlow 2 for weight initialization and background operations; 4 for the split and for generator
shuffling, so that predictions can be aligned with ground-truth
labels after batching.

### CRediT authorship contribution statement
Venkat Sai Suman Lamba Karanam: Writing – review & editing, Writing – original draft, Visualization, Validation, Supervision,
Software, Resources, Methodology, Investigation, Formal analysis, Data
curation, Conceptualization. Byrav Ramamurthy: Writing – review &
editing, Supervision, Investigation, Funding acquisition.
9

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 009](pages/page-009.jpg)

</details>

---

## PDF page 010

[原版页面图（第 10 页）](pages/page-010.jpg)

Computer Networks 290 (2026) 112840

V.S.S.L. Karanam and B. Ramamurthy

Table A.7
Layer configuration of Classifier C. Only the final layer varies across datasets, with 𝑚 the number
of device/source classes.
Layer

Configuration

Output shape

Params

Input
Embedding
Conv1D
Activation
GlobalMaxPool1D
Dense
Dense

𝐿 = 1000
𝑉 = 256, width 8
128 filters, kernel 500, stride 500, same
ReLU
–
128 units, linear
𝑚 units, softmax

(1000)
(1000, 8)
(2, 128)
(2, 128)
(128)
(128)
(𝑚)

0
2048
512,128
0
0
16,512
128𝑚 + 𝑚

Total (for 𝑚 = 33, 4SICS subdataset 2)

534,945

A.4. Adversarial attack configuration

[3] I. Corona, G. Giacinto, F. Roli, Adversarial attacks against intrusion detection
systems: Taxonomy, solutions and open issues, Inform. Sci. 239 (2013) 201–225,
URL https://www.sciencedirect.com/science/article/pii/S0020025513002119.
[4] Y. Jia, J. Wang, C.M. Poskitt, S. Chattopadhyay, J. Sun, Y. Chen, Adversarial
attacks and mitigation for anomaly detectors of cyber-physical systems, Int. J.
Crit. Infrastruct. Prot. 34 (2021) 100452, URL https://www.sciencedirect.com/
science/article/pii/S1874548221000445.
[5] P. Freitas de Araujo-Filho, G. Kaddoum, D.R. Campelo, A. Gondim Santos, D.
Macêdo, C. Zanchettin, Intrusion detection for cyber–physical systems using
generative adversarial networks in fog environment, IEEE Internet Things J. 8
(8) (2021) 6247–6256, http://dx.doi.org/10.1109/JIOT.2020.3024800.
[6] S. Aladdin, S. El-Tantawy, M.M. Fouda, A.S. Tag Eldien, MARLA-SG: Multi-agent
reinforcement learning algorithm for efficient demand response in smart grid,
IEEE Access 8 (2020) 210626–210639, http://dx.doi.org/10.1109/ACCESS.2020.
3038863.
[7] Á.L. Perales Gómez, L. Fernández Maimó, A. Huertas Celdrán, F.J. García Clemente, MADICS: A Methodology for Anomaly Detection in Industrial
Control Systems, Symmetry 12 (10) (2020) URL https://www.mdpi.com/20738994/12/10/1583.
[8] H.T. Truong, B.P. Ta, Q.A. Le, D.M. Nguyen, C.T. Le, H.X. Nguyen, H.T. Do,
H.T. Nguyen, K.P. Tran, Light-weight federated learning-based anomaly detection
for time-series data in industrial control systems, Comput. Ind. 140 (2022)
103692, http://dx.doi.org/10.1016/j.compind.2022.103692, URL https://www.
sciencedirect.com/science/article/pii/S0166361522000896.
[9] S. Mokhtari, A. Abbaspour, K.K. Yen, A. Sargolzaei, A machine learning approach
for anomaly detection in industrial control systems based on measurement data,
Electronics 10 (4) (2021) http://dx.doi.org/10.3390/electronics10040407, URL
https://www.mdpi.com/2079-9292/10/4/407.
[10] M.S. Munir, S. Proddatoori, M. Muralidhara, W. Saad, Z. Han, S. Shetty, A zero
trust framework for realization and defense against generative AI attacks in
power grid, 2024, arXiv preprint arXiv:2403.06388.
[11] J. Tian, B. Wang, J. Li, C. Konstantinou, Adversarial attack and defense methods
for neural network based state estimation in smart grid, IET Renew. Power Gener.
16 (16) (2022) 3507–3518.
[12] J. Li, Y. Yang, J.S. Sun, K. Tomsovic, H. Qi, Towards adversarial-resilient deep
neural networks for false data injection attack detection in power grids, in: 2023
32nd International Conference on Computer Communications and Networks,
ICCCN, IEEE, 2023, pp. 1–10.
[13] A. Sayghe, J. Zhao, C. Konstantinou, Evasion attacks with adversarial deep
learning against power system state estimation, in: 2020 IEEE Power & Energy
Society General Meeting, PESGM, 2020, pp. 1–5, http://dx.doi.org/10.1109/
PESGM41954.2020.9281719.
[14] Z. Lin, Y. Shi, Z. Xue, Idsgan: Generative adversarial networks for attack
generation against intrusion detection, in: Pacific-Asia Conference on Knowledge
Discovery and Data Mining, Springer, 2022, pp. 79–91.
[15] K. He, D.D. Kim, M.R. Asghar, Adversarial machine learning for network intrusion detection systems: A comprehensive survey, IEEE Commun. Surv. & Tutorials
25 (1) (2023) 538–566, http://dx.doi.org/10.1109/COMST.2022.3233793.
[16] L. Yang, J. Liu, TuningMalconv: Malware detection with not just raw bytes,
IEEE Access 8 (2020) 140915–140922, http://dx.doi.org/10.1109/ACCESS.2020.
3014245.
[17] N. Carlini, D. Wagner, Towards evaluating the robustness of neural networks,
in: 2017 IEEE Symposium on Security and Privacy, SP, 2017, pp. 39–57, http:
//dx.doi.org/10.1109/SP.2017.49.
[18] R. Yumlembam, B. Issac, S.M. Jacob, L. Yang, Comprehensive botnet detection by
mitigating adversarial attacks, navigating the subtleties of perturbation distances
and fortifying predictions with conformal layers, Inf. Fusion (2024) 102529,
http://dx.doi.org/10.1016/j.inffus.2024.102529, URL https://www.sciencedirect.
com/science/article/pii/S1566253524003075.
[19] Capture Files from 4SICS Geek Lounge, Industrial cyber security conference
4SICS, (Accessed 22 August 2023). https://www.netresec.com/index.ashx?page=
PCAP4SICS.
[20] P. Maynard, K. McLaughlin, S. Sezer, An open framework for deploying experimental scada testbed networks, in: 5th International Symposium for ICS & SCADA
Cyber Security Research 2018, BCS Learning & Development, 2018.

We instantiate the CW attack (Section 4) with a trade-off constant
𝑐 = 1, confidence margin 𝑘 = 0, 100 optimization steps, and an
optimizer learning rate of 0.01, in the untargeted setting. We clip each
resulting sample to the valid range and quantize it to the nearest representable byte value before evaluation. Adversarial retraining mixes
CW-generated samples with benign samples at fractions of 0.3, 0.4, and
0.5 of the training set, as reported in Table 5.
A.5. Conformal prediction configuration
The conformal risk level is 𝛼 = 0.05, giving a target coverage of
0.95. Nonconformity scores are 𝑠𝑖 = 1 − 𝑝̂𝑦𝑖 (𝑥𝑖 ) as in Eq. (6). For the
class-balanced variant, we compute a separate threshold 𝑞𝛼 per device
class from that class’s calibration scores. We clip the quantile level at 1
when a class has too few calibration samples to reach the finite-sample
corrected level. This clipping is the mechanism behind the per-class
instability discussed in Section 6.4. For the clustered class-conditional
variant, we use an average of 500 calibration examples per class.
A.6. Software environment
We implement the pipeline in Python using three libraries, namely,
TensorFlow/Keras for the classifier, scikit-learn for splitting and
metrics, and scapy for pcap parsing. We pin exact package versions
in the archived artifact.
### Data availability
To support reproduction, we release the source code for the Packet
Preprocessor, Classifier C, the CW attack generator, the adversarial
retraining procedure, and the conformal prediction layer, together with
the preprocessing scripts that convert the public pcap captures into
the byte-level CSV inputs. The repository is available at https://github.
com/saisumanv/conformal-for-byte-level-adversarial-classification,
and we tag the version used for the reported results as v1.0.0. All
four evaluation datasets (Table 1) are already public, and we cite them
in place. We redistribute only our preprocessing and experiment scripts
and not the captures themselves. Appendix lists the exact hyperparameters, random seeds, and split configuration used to produce the reported
results.

### References
[1] D. Zügner, A. Akbarnejad, S. Günnemann, Adversarial attacks on neural networks for graph data, in: Proceedings of the 24th ACM SIGKDD International
Conference on Knowledge Discovery & Data Mining, KDD ’18, Association for
Computing Machinery, New York, NY, USA, 2018, pp. 2847–2856, URL https:
//doi.org/10.1145/3219819.3220078.
[2] I. Rosenberg, A. Shabtai, Y. Elovici, L. Rokach, Adversarial machine learning
attacks and defense methods in the cyber security domain, ACM Comput. Surv.
54 (5) (2021) URL https://doi.org/10.1145/3453158.
10

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 010](pages/page-010.jpg)

</details>

---

## PDF page 011

[原版页面图（第 11 页）](pages/page-011.jpg)

Computer Networks 290 (2026) 112840

V.S.S.L. Karanam and B. Ramamurthy
[21] P.P. Biswas, H.C. Tan, Q. Zhu, Y. Li, D. Mashima, B. Chen, A synthesized dataset
for cybersecurity study of IEC 61850 based substation, in: 2019 IEEE International Conference on Communications, Control, and Computing Technologies
for Smart Grids (SmartGridComm), 2019, pp. 1–7, http://dx.doi.org/10.1109/
SmartGridComm.2019.8909783.

[22] C.-Y. Lin, A. Fundin, E. Westring, T. Gustafsson, S. Nadjm-Tehrani, RICSel21
data collection: Attacks in a virtual power network, in: 2021 IEEE International Conference on Communications, Control, and Computing Technologies for
Smart Grids (SmartGridComm), 2021, pp. 201–206, http://dx.doi.org/10.1109/
SmartGridComm51999.2021.9632328.

11

<details>
<summary>查看原版页面（含公式、图表）</summary>

![PDF page 011](pages/page-011.jpg)

</details>

---

