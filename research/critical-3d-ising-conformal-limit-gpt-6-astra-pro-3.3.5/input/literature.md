# 原始文献核验

核验日期：2026-10-07。对象始终是 [完整题面](problem.md) 中固定的三维最近邻临界 Ising 模型。以下来源用于方法与适用条件核验；其中的数值估计、连续场 RG 框架及算符匹配假设不升级为该固定模型的定理。未下载批量论文，主要通过作者 arXiv 原文与出版方页面核验。

## L1：各向异性自旋响应

**Daniel Dantchev, Michael Krech**, *The critical Casimir force and its fluctuations in lattice spin models: exact and Monte Carlo results*, arXiv:cond-mat/0402238v1，2004-02-09；*Physical Review E* **69**, 046119 (2004)。

- [作者版本](https://arxiv.org/abs/cond-mat/0402238v1)；[原文 PDF](https://arxiv.org/pdf/cond-mat/0402238v1)；[DOI](https://doi.org/10.1103/PhysRevE.69.046119)。
- 已核验 §II，尤其 Eqs. (2.2)–(2.11)：用体积保持的轴向耦合变化构造 Casimir 应力候选；归一化涉及各向异性相关长度振幅的响应。论文将补充推导置于 Appendix B。
- \(\beta_c'(0)=0\) 的推导先假设平滑、置换对称、法向非退化的临界面 \(K(\beta J_1,\ldots,\beta J_d)=1\)。该推导不是三维临界面的可微性证明。
- 式 (2.11) 使用周期边界与有限尺寸标度前提；三维 Ising 部分为 Monte Carlo，二维 Ising、Gaussian 与 spherical model 提供可解校验。宏观形变响应不构成任意局部探针的平移 Ward 恒等式。

## L2：格点标量应力的早期方案

**Sergio Caracciolo, Giuseppe Curci, Pietro Menotti, Andrea Pelissetto**, *The energy-momentum tensor on the lattice: The scalar case*, *Nuclear Physics B* **309** (1988), 612–624。

- [出版方](https://www.sciencedirect.com/science/article/pii/055032138890332X)；[DOI](https://doi.org/10.1016/0550-3213(88)90332-X)。
- 本批核验了作者、题名、卷页及其在 L4–L6 中的引用，出版方全文请求返回 403。没有声称逐行核验该原文的所有阶证明。
- 可接续用途：应力必须按格点对称性补入混合项，并用 Ward 条件确定重整化。具体操作依据本批可读的 L4–L6，而不依赖无法检查的早期原文细节。

## L3：规范场对应方案

**Sergio Caracciolo, Giuseppe Curci, Pietro Menotti, Andrea Pelissetto**, *The energy-momentum tensor for lattice gauge theories*, *Annals of Physics* **197** (1990), 119–153。

- [出版方摘要](https://www.sciencedirect.com/science/article/abs/pii/000349169090203Z)；[DOI](https://doi.org/10.1016/0003-4916(90)90203-Z)。
- 摘要说明以守恒 Ward 恒等式构造应力并讨论迹反常；模型为格点规范场。只作为方案来源，不作为 Ising 模型极限或旋转恢复的定理。

## L4：流探针与 Ward 归一化

**Luigi Del Debbio, Agostino Patella, Antonio Rago**, *Space-time symmetries and the Yang-Mills gradient flow*, arXiv:1306.1173v1，2013-06-05；*JHEP* **11** (2013), 212。

- [作者版本](https://arxiv.org/abs/1306.1173v1)；[PDF](https://arxiv.org/pdf/1306.1173v1)；[DOI](https://doi.org/10.1007/JHEP11(2013)212)。
- 已核验 §3、§6，尤其 Eqs. (6.17)–(6.20)：正流时间探针给出可用于重整化的、无紫外接触发散的 Ward 条件；探针、位置和流时间提供过定约束。
- 文中的局部变换右端仍须保留。其“无接触项”指消除需要新增重整化的接触奇异性，不表示局部变换对平滑探针的作用等于零。
- 这是规范场构造；不能代替 Ising 自旋上的合法无穷小换元或固定临界点的一致误差估计。

## L5：三维实标量的直接参考

**Francesco Capponi, Luigi Del Debbio, Susanne Ehret, Roberto Pellegrini, Antonin Portelli, Antonio Rago**, *Renormalisation of the scalar energy-momentum tensor with the Wilson flow*, arXiv:1612.07721v1，2016-12-22，Lattice 2016 会议报告。

- [作者版本](https://arxiv.org/abs/1612.07721v1)；[PDF](https://arxiv.org/pdf/1612.07721v1)。
- 已核验 Eqs. (3.2)–(3.6)、(5.1)–(5.3)：格点平移破缺项可能通过紫外发散给出有限或发散贡献，不能仅凭裸系数含 \(a\) 的正幂将其丢弃。混合候选按对称性组织，用多个流探针解归一化系数。
- §6 的连续极限沿固定物理比值、靠近连续标量理论的 UV 固定点研究；它不是固定 \(\pm1\) 自旋临界 Ising 的全 IR 极限证明。
- 标量换元使用对实变量的微分。固定 Ising 可用 [精确辅助场表示](../work/auxiliary-field.md) 获得合法微分变量，但仍需重新分析其非多项式、指数局部的作用量。

## L6：混合与接触发散的明确区分

**Luigi Del Debbio, Elizabeth Dobson, Andreas Jüttner, Ben Kitching-Morley, Joseph K. L. Lee, Valentin Nourry, Antonin Portelli, Henrique Bergallo Rocha, Kostas Skenderis**, *Renormalization of the energy-momentum tensor in three-dimensional scalar \(SU(N)\) theories using the Wilson flow*, arXiv:2009.14767v3，2021-06-07；*Physical Review D* **103**, 114501 (2021)。

- [作者版本](https://arxiv.org/abs/2009.14767v3)；[PDF](https://arxiv.org/pdf/2009.14767v3)；[DOI](https://doi.org/10.1103/PhysRevD.103.114501)。
- 已核验 §II.B–C，Eqs. (7)–(12)、(17)、(25)–(32)：应力中 \(\delta_{\mu\nu}\operatorname{Tr}\phi^2\) 的发散混合与应力—探针相关函数的纯接触发散是两件事。正流时间改变接触项的短程行为，不消除前者。
- 改进项不受平移 Ward 条件约束。论文把它置零以进行其数值研究，不能据此断言 Ising 应力的迹已被调为零。
- 文中只需一个发散混合系数的结论使用该连续三维超可重整化理论的维数分析，不是对固定自旋模型完整混合谱的严格分类。

## L7：Karsch 系数的来源

**Frithjof Karsch**, *SU(N) gauge theory couplings on asymmetric lattices*, *Nuclear Physics B* **205** (1982), 285–300。

- [出版方](https://www.sciencedirect.com/science/article/pii/055032138290390X)；[DOI](https://doi.org/10.1016/0550-3213(82)90390-X)。
- 本批核验出版元数据与摘要，全文请求返回 403。研究对象是非对称格点规范理论。
- 对本单元的可取启示只是：裸耦合对物理各向异性／长度参数的导数需要标定。名称“Karsch 系数”不提供三维 Ising 临界面或度量映射的数值，更不提供其存在与正则性。

## L8：二维可解度量标定

**Richard C. Brower, Evan K. Owen**, *Ising Model on the Affine Plane*, arXiv:2209.15546v1，2022-09-30；*Physical Review D* **108**, 014511 (2023)。

- [作者版本](https://arxiv.org/abs/2209.15546v1)；[PDF](https://arxiv.org/pdf/2209.15546v1)；[DOI](https://doi.org/10.1103/PhysRevD.108.014511)。
- 已核验 §3–4 的方法定位及 Eqs. (2)–(4)：二维三角格点临界耦合与几何长度的对应包含 \(\sinh(2K_i)=\ell_i^*/\ell_i\)，不同于自由标量有限元中的线性耦合关系。
- 作者使用 star–triangle 结构及 Wilson–Majorana 表示，明确依赖二维三价对偶图。一般三维最近邻 Ising 没有由这些计算得到的对应式。
- 可转移的是“先由动力学标定几何”的研究步骤；具体二维映射不可按维数替换直接使用。

## L9：二维应力的严格构造

**Dmitry Chelkak, Alexander Glazman, Stanislav Smirnov**, *Discrete stress-energy tensor in the loop \(O(n)\) model*, arXiv:1604.06339v4，2025-01-04；初版 2016-04-21。

- [核验版本](https://arxiv.org/abs/1604.06339v4)；[HTML 原文](https://arxiv.org/html/1604.06339v4)；[PDF](https://arxiv.org/pdf/1604.06339v4)。
- 已核验 §1.2 的 Theorems 1–3、§2 的几何变分与 §5 的收敛机制：在 \(n=1\) 的二维 Ising 情形，离散应力及与主场的相关函数收敛到满足 \(c=1/2\) 结构的连续对象。
- 几何定义使用局部非平面变形；证明仍使用二维离散复分析、费米观测量及其收敛。不能把“非平面变形”误读为三维格点定理。
- 对一般 \(n\) 的相关收敛仍有猜想成分。可转移的是局部响应、体积背景扣除与混合关联逐项验证的结构；解析控制是维数依赖部分。

## L10：scale 到 conformal 的假设审计

**Bertrand Delamotte, Matthieu Tissier, Nicolás Wschebor**, *Scale invariance implies conformal invariance for the three-dimensional Ising model*, arXiv:1501.01776v4，2016-01-27；*Physical Review E* **93**, 012144 (2016)。

- [核验版本](https://arxiv.org/abs/1501.01776v4)；[HTML 原文](https://arxiv.org/html/1501.01776v4)；[DOI](https://doi.org/10.1103/PhysRevE.93.012144)。
- 已核验 §III–VI，特别是 §VI Eq. (24)：作者显式假设某些有相同形式连续表达的格点算符，在非微扰长距离相关函数中可由乘性系数匹配。§III 也没有构造本题要求的随机温和分布全极限。
- 无维数 \(-1\) 的内部对称不变**积分向量**这一条件，在其 RG 框架内给出特殊共形 Ward 恒等式；对应局部 virial 候选的维数为 \(d-1\)。
- 该论文不能替代对标度场存在、算符匹配、完整混合控制、旋转恢复及全极限唯一性的逐项证明。

## L11：三维向量数值检验与混合讨论

**Simao Meneses, Joao Penedones, Slava Rychkov, J. M. Viana Parente Lopes, Pierre Yvernay**, *A structural test for the conformal invariance of the critical 3d Ising model*, arXiv:1802.02319v5，2021-01-16；*JHEP* **04** (2019), 115。

- [核验版本](https://arxiv.org/abs/1802.02319v5)；[PDF](https://arxiv.org/pdf/1802.02319v5)；[DOI](https://doi.org/10.1007/JHEP04(2019)115)。
- 最新版本作者包括 Joao Penedones；引用不沿用初版作者列表。
- 已核验 §1、Appendices B–C。Appendix B 的有限格点例子说明“形式连续表达是全导数”不推出格点算符本身是全格点导数；Appendix C 明确解释立方群允许的多重算符匹配。
- 其最低 virial 候选维数界来自 Monte Carlo 分析，不作为严格格点谱隙。附录中的 \(O(3)\) IR 理论及 scaling-operator 展开是物理框架输入，不是本题已证结论。

## L12：Gaussian 应力的正则性警示

**Michael Dütsch, Karl-Henning Rehren**, *Generalized free fields and the AdS-CFT correspondence*, arXiv:math-ph/0209035v1，2002-09-19；*Annales Henri Poincaré* **4** (2003), 613–635。

- [作者版本](https://arxiv.org/abs/math-ph/0209035v1)；[PDF](https://arxiv.org/pdf/math-ph/0209035v1)；[DOI](https://doi.org/10.1007/s00023-003-0141-9)。
- 已核验 §3，特别是 Eqs. (3.6)–(3.9)：所构造的 generalized-free-field 应力作为局部守恒的生成元密度存在，但其涂抹对象仍有无限真空涨落，只是适当域上的二次型，并非 Wightman 场。
- 因而“构造了一个形式局部守恒应力”不能单独排除 Gaussian 极限。若本单元以应力证非高斯，需证明相应有限矩、局域归属与非零作用，而不能忽略这些正则性量词。

## L13：随机温和分布的依分布收敛

**Hermine Biermé, Olivier Durieu, Yizao Wang**, *Generalized random fields and Lévy's continuity theorem on the space of tempered distributions*, arXiv:1706.09326v1，2017-06-28。

- [作者版本](https://arxiv.org/abs/1706.09326v1)；[PDF](https://arxiv.org/pdf/1706.09326v1)。
- 独立复核时核验 PDF 第 4 页的 Theorem 2.3 与 Corollary 2.4：特征泛函逐点收敛到零点连续的泛函，给出随机温和分布的依分布收敛，并明确强／弱分布拓扑下依分布收敛的等价。
- 在 [辅助场表示](../work/auxiliary-field.md) 中仅用于把已经证明的特征泛函差趋零转为两个模型的同极限结论；该一般定理并未提供 Ising 的候选极限本身。

## L14：应力与标量三点的 Ward 归一化

**H. Osborn, A. Petkou**, *Implications of Conformal Invariance in Field Theories for General Dimensions*, arXiv:hep-th/9307010v2，1993-08-04；*Annals of Physics* **231** (1994), 311–362。arXiv 作者元数据与该版本首页将第二作者写作 **A. Petkos**。

- [核验版本](https://arxiv.org/abs/hep-th/9307010v2)；[已读取 PDF](https://arxiv.org/pdf/hep-th/9307010)；[DOI](https://doi.org/10.1006/aphy.1994.1045)。无版本后缀的 PDF 返回正文明确标注 v2、1993-08-04；带 v2 后缀的 PDF 请求在本批一度返回 DisabledError。
- 已核验正文印刷页 7、10、23：Eq. (2.23) 的应力二点张量、Eqs. (3.1)–(3.2) 的应力—标量—标量结构，以及 Eq. (6.20) 的接触 Ward 归一化。三维标量二点系数为一时，所用约定给出三点系数 \(-3\Delta/(8\pi)\)。
- 在 [四点条件证书](../work/stress-gaussian-criterion.md) 中，只把它作为已构造连续 CFT 的充分机制。有限范数应力与径向正 Hilbert 重构仍为额外前提；它不构造固定 Ising 的标度极限。

## L15：Gaussian 自旋二比较的原始参照

**A. Liam Fitzpatrick, Jared Kaplan, David Poland, David Simmons-Duffin**, *The Analytic Bootstrap and AdS Superhorizon Locality*, arXiv:1212.3616v2，2013-01-24；初版 2012-12-14；*JHEP* **12** (2013), 004。

- [核验版本](https://arxiv.org/abs/1212.3616v2)；[已读取 PDF](https://arxiv.org/pdf/1212.3616)；[DOI](https://doi.org/10.1007/JHEP12(2013)004)。
- 已核验 §2.1、印刷页 3–4 的 Eqs. (6)–(7)：Gaussian 四点 Wick 分解及对应 double-trace 维数。这里仅参照显式 Gaussian 模型；不使用其大自旋或 bootstrap 结论来填补格点证明。
- [四点条件证书](../work/stress-gaussian-criterion.md) 的球谐 Wick 积分与常数由 Rodrigues 公式独立推导，无需假定相互作用理论的 OPE 完备性。Fock 能隙段只是独立解释，主证明不依赖它。

## L16：平面反射形式的原始背景

**Konrad Osterwalder, Robert Schrader**, *Axioms for Euclidean Green's Functions*, *Communications in Mathematical Physics* **31** (1973), 83–112。

- [出版社与 DOI 记录](https://doi.org/10.1007/BF01645738) 已核验作者、1973 年 6 月、卷页和摘要；[Project Euclid 原始 PDF 地址](https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-31/issue-2/Axioms-for-Euclidean-Greens-functions/cmp/1103858969.pdf) 在根节点本轮访问时要求额外安全检查，未从该入口读取全文。
- 此条仅标注平面 OS 形式的原始背景，不以未读取的重构证明填补格点缺口。[有限格点证书](../work/lattice-os-certificate.md) 所需 site-reflection、Gram 商空间和 Cauchy–Schwarz 均直接给出证明；[平面连续证书](../work/plane-os-gaussian-criterion.md) 把相应正性明确作为输入。

## 范围结论

第三批的平面与两方向证书继续使用 L14 的同一规范。其有限格点版本只依赖直接证明的共同反射正形式；不需要以完整径向或共形重构作为非高斯不等式的前提。

已核验来源提供了可执行的重整化结构与明确反误用条件；没有一个来源替本单元完成固定三维 Ising 的原始目标。文献导出的工作判断见 [文献路线](../work/literature-route.md)。有限状态换元障碍的一个精确处理见 [辅助场表示](../work/auxiliary-field.md)；该处理是本单元重算的 Gaussian 恒等式，不声称其技巧本身具有文献首创性。
