# 参考文献原文 Markdown 转换包

本包包含 9 篇独立文献，编号与此前文献汇总一致。重复的 Song 等论文仅保留一份。所有正文来源于用户上传的 PDF，不进行翻译、摘要或研究内容改写。

## 文献索引

| 编号 | 文献原文 Markdown | DOI | PDF 页数 |
|---|---|---|---:|
| 01 | [Relation-Aware Spatial Temporal Graph Convolutional Network for Spacecraft Formation Intention Recognition](01_RA-STGCN_2026/01_RA-STGCN_2026.md) | [10.1088/1742-6596/3350/1/012050](https://doi.org/10.1088/1742-6596/3350/1/012050) | 15 |
| 02 | [A Kinematic Model for Swarm Finite-Time Trajectory Tracking](02_Fedele_2019/02_Fedele_2019.md) | [10.1109/TCYB.2018.2856269](https://doi.org/10.1109/TCYB.2018.2856269) | 10 |
| 03 | [A Generalized Gazi–Passino Model With Coordinate-Coupling Matrices for Swarm Formation With Rotation Behavior](03_Fedele_2022/03_Fedele_2022.md) | [10.1109/TCNS.2022.3141012](https://doi.org/10.1109/TCNS.2022.3141012) | 11 |
| 04 | [HiGM-mixs: A lightweight and efficient method for orbital motion intention recognition of non-cooperative space targets](04_HiGM-mixs_2027/04_HiGM-mixs_2027.md) | [10.1016/j.ast.2026.113765](https://doi.org/10.1016/j.ast.2026.113765) | 18 |
| 05 | [Spacecraft Reachable Domain and Its Applications in Orbital Games: A Review and Future Perspectives](05_Yang_2026/05_Yang_2026.md) | [10.3390/astronautics1030012](https://doi.org/10.3390/astronautics1030012) | 30 |
| 06 | [Data-driven reachable-set-based receding-horizon adaptive dynamic programming for proximity operations of non-cooperative targets](06_Song_2027/06_Song_2027.md) | [10.1016/j.actaastro.2026.10.013](https://doi.org/10.1016/j.actaastro.2026.10.013) | 15 |
| 07 | [Intention recognition for spacecraft formation based on two-layer temporal convolutional network-self attention](07_TTCN-SA_2025/07_TTCN-SA_2025.md) | [10.1016/j.ast.2025.109939](https://doi.org/10.1016/j.ast.2025.109939) | 12 |
| 08 | [Cooperative encirclement hunting for space non-cooperative targets based on real-time reachable area prediction](08_Liang_2026/08_Liang_2026.md) | [10.1016/j.ast.2026.111672](https://doi.org/10.1016/j.ast.2026.111672) | 12 |
| 09 | [Conformal prediction for byte-level CPS traffic classification under adversarial attacks](09_Karanam_2026/09_Karanam_2026.md) | [10.1016/j.comnet.2026.112840](https://doi.org/10.1016/j.comnet.2026.112840) | 11 |

**合计：134 页。**

## 使用说明

- 每篇文献独立文件夹，其中 `.md` 是阅读顺序文本，`layout.txt` 是保留列布局的辅助文本，`pages/` 是每一页原版渲染图（180 DPI，JPEG）。
- 阅读 Markdown 时点击每页链接，或展开页面图片。所有引用均使用相对路径，请完整解压并保留目录结构。
- 给 Codex 使用时，可优先读取 `.md`，遇到公式、表格、图例和多栏顺序疑点时查阅 `layout.txt` 和对应原版页图。
- 自动提取不保证复杂公式为可编译 LaTeX，也不保证复杂表格成为可直接计算的 Markdown 表格。原版页面用于查证，未对每个符号和数值进行人工校对。
- `manifest.json` 提供原 PDF 文件名、SHA-256、页数和提取字符数，便于溯源。
