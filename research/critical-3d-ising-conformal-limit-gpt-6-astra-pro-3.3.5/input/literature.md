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

## L17：非负磁化射线的任意有限图 GHS

**Federico Camia, Christophe Garban, Charles M. Newman**, *Planar Ising magnetization field I. Uniqueness of the critical scaling limit*, [arXiv:1205.6610v5](https://arxiv.org/html/1205.6610v5)。

- 直接核对 Theorem 3.6：所引用的 GHS 不等式对任意有限铁磁图和非均匀非负外场成立。本单元只使用这一有限图定理，不使用二维标度构造。
- [矩桥接复核](../work/review-neighbor-moment.md) 对固定正探针的外场射线积分，独立重推亚 Gaussian 生成函数界。有限体积到无限 Schwartz 和的极限顺序另行证明。

## L18：协方差比较的适用方向

**Jian Ding, Jian Song, Rongfeng Sun**, *A new correlation inequality for Ising models with external fields*, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3)。

- 核对 Corollary 1.3 和 Remark 1.4。零外场相关提供可用的协方差上界；GHS 的非负外场射线不自动等同于任意有符号场射线上的逐参数单调性。
- 该源用于核查一般有限图磁化界，未提供本题所需的有符号 Eg 反射范数估计。
- 第七批重新直接读取 Theorem 1.1 与式 (1.3)：任意有限混号背景场上，施加 \(g+h\) 与 \(g-h\) 的磁化差不超过零背景的对应差，允许一个新查询点的 \(h_z=+\infty\)。已钉点先从比较图移去，诱导场进入 \(g\)。[boundary-response.md](../work/boundary-response.md) 用此证明实际揭示鞅的平方和及指数矩界，而不是仅由协方差上界除以可能很小的条件自旋方差。该论文严格高温的指数混合推论没有用于临界点。

## L19：最近邻临界二点下界、MMS 和三维 bubble 发散

**Hugo Duminil-Copin, Romain Panis**, *New lower bounds for the (near) critical Ising and φ⁴ models’ two-point functions*, arXiv:2404.05700v2，2025-01-10，CMP 接受版本。

- [HTML v2](https://arxiv.org/html/2404.05700v2)；[PDF v2](https://arxiv.org/pdf/2404.05700v2)。核对模型 (1.1)–(1.3) 为自由边界最近邻极限，范数约定为 ℓ∞。
- 脚注 1 的 MMS 轴向比较、(1.6) 实空间红外上界、(1.7) 临界 Simon 下界适用于本固定模型。后者给真实块方差 Γ_L²≥cL⁴，是本单元辅助同极限均方 O(a) 的实际输入。
- Theorem 1.8 无需预设 η 存在即证明 d=3、4 的临界 bubble 发散。本单元将其与正探针紧性和 MMS 组合，得固定纯幂紧性必有 Δ≤3/4；这不是直接移用以 η 存在为前提的 Theorem 1.5。
- Theorem 1.3 证明中的 (1.17) 为标量反射差分界；不能对它作有符号四点替换来证明应力 N。Remark 1.9 的 B_{16R}²≥c log R 允许 Δ=3/4 端点。
- 已核到 HTML 与成功读取的 PDF 在后续式编号上有一位差异：HTML 证明末式 (1.41)、Remark (1.42)，PDF 对应 (1.40)、(1.41)。引用以定理/Remark 名称与公式内容共同定位。
- 第五批将 (1.17) 的反射区域和最大坐标一步几何逐项匹配，同时另由 L20 的正二次型谱给常数 10 的独立证明。没有把脚注 4 的非轴向单独序列直接当作具有非负谱测度；[two-point-upgrade.md](../work/two-point-upgrade.md) 使用轴向与横移相关之和，避免该不充分推断。

## L20：精确 switching 与增强簇访问界

**Michael Aizenman, Hugo Duminil-Copin**, *Marginal triviality of the scaling limits of critical 4D Ising and φ⁴ models*, arXiv:1912.07973v4，2021-06-17；Annals of Mathematics **194** (2021), 163–235。

- [HTML v4](https://arxiv.org/html/1912.07973v4)；[PDF v4](https://arxiv.org/pdf/1912.07973v4)；[期刊页面](https://annals.math.princeton.edu/2021/194-1/p03)。逐式核对 Lemma 3.3、(3.6)、四点 (3.11)、Appendix A 的 Lemma A.1、Corollary A.2、Proposition A.3、(A.10)–(A.11)。这些有限图概率恒等式及访问界没有 d=4 限制。
- 本单元使用有限图着色切换独立证明全阶 Gaussian 支配，特别补足全部重复标签；增强簇的二阶矩计算严格区分真实事件与加无源电流后的事件。
- 主文显示式 (6.44) 的 raw S_{2n−4} 剩余因子不能按字面对重复标签使用：十个同点 Ising 自旋给 944>630。该问题保留在 [Lee–Yang 审计](../work/lee-yang-certificate.md)，本单元不用它。L21、L23 中对应安全版本使用 Wick 剩余因子。
- 四维 Gaussian 标度定理不能移用于三维最近邻模型；bubble 发散也不是该定理的反向非高斯判据。
- 第五批另直接读取 §5.1 的 (5.2)–(5.4)、Proposition 5.3 的 (5.16)–(5.17) 及 Proposition 5.9 证明中的 (5.47)。横向向量 \(q=(\delta_0+\delta_b)/\sqrt2\) 给 \(w_k=G(ke_1)+G(ke_1+b)\) 的正谱，其质量 \(1+G(b)\le2\)。这足以独立推出本 unit 所需的差分估计；没有使用一般有符号交叉谱或依赖印刷比值式。
- 真正单源簇删域稿的最后 q 下界，也可由 Lemma A.1 / (A.7) 的增强删域恒等式和 Ising 域单调性得到。本 unit 额外证明真正单簇相交事件本身也从下控制同一个删域量；归属和这两个事件的区别保存在 [独立复核](../work/review-single-current-occupancy.md)。

## L21：effective dimension 条件与真实/增强事件方向

**Romain Panis**, *Triviality of the scaling limits of critical Ising and φ⁴ models with effective dimension at least four*, arXiv:2309.05797v2，2025-04-30。

- [HTML v2](https://arxiv.org/html/2309.05797v2)。核对 Corollary 3.3 的 MMS、Propositions 4.7–4.8、(4.17) 的真实 U₄ 概率、(4.18) 的 q_true≤q_aug，以及 Appendix C 的有限 bubble 充分条件。
- Theorem 1.9 / Corollary 1.11 的三维例子具有 |x|^{-9/2} 长程尾；Theorem 7.1 同样需要明确的两侧长程耦合假设。仅假定最近邻模型某候选 Δ=3/4，不符合这些假设。
- 该版本引言脚注 4 明确将三维最近邻 non-triviality 列为未解；这里只据其核验范围定位瓶颈，不将文献状态当成不可解性定理。

## L22：Lee–Yang 规范乘积与 Gaussian 等价条件

**Charles M. Newman**, *Inequalities for Ising Models and Field Theories which Obey the Lee-Yang Theorem*, Communications in Mathematical Physics **41**, 1–9 (1975)。

- 已完整读取[原论文扫描 PDF](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf)。Theorem 1 对非负权重的射线给纯虚零点；Proposition 2 给含非负 Gaussian 因子的规范乘积；Theorems 3、5、7、10 分别涉及累积量、矩、最近零点和场闭性。
- [lee-yang-certificate.md](../work/lee-yang-certificate.md) 对本模型真实自由体积/Schwartz 极限重新证明闭性，随后给全矩缺陷的逐系数常数、正紧支撑见证以及 h=s_a z 的归一化关系。经典 Gaussian 判据不主张首创。
- Lee–Yang 零点落在虚轴不提供归一化零点高度的统一上界；因此不能用该定理单独完成本题非高斯性。

## L23：高阶 Gaussian 缺陷的安全剩余因子

**Michael Aizenman**, *A geometric perspective on the scaling limits of critical Ising and φ⁴_d models*, arXiv:2112.04248v3，2022-10-03。

- [HTML v3](https://arxiv.org/html/2112.04248v3)。直接核对 Proposition 7.2 的显示式 (7.1)，右侧是 Gaussian/Wick 剩余因子；同文稍后的显示式 (7.6) 又有 raw-moment 写法，本单元不使用后者。
- 这一来源支持 L20 的公式使用审计。实际采用的单正探针全矩缺陷界由 L22 规范乘积和本单元逐系数望远镜重新证明，不依赖有疑点的显示式。

## L24：有限铁磁关联性

**C. M. Fortuin, P. W. Kasteleyn, J. Ginibre**, *Correlation inequalities on some partially ordered sets*, Communications in Mathematical Physics **22**, 89–103 (1971)。

- [出版方/DOI](https://doi.org/10.1007/BF01651330) 已核元数据及摘要，未把未取得的 PDF 当作逐页核验。所需有限 Ising association 在 [cluster-transfer.md](../work/cluster-transfer.md) 中由单调热浴更新直接给出完整证明。
- 对两个有界 Lipschitz 柱函数，四个单调协方差给常数 1 的协方差上界，之后的多项式和完整张量聚类由本单元独立推导。
- 第十批已取得并直接阅读 [1971 年原文 PDF](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf) 的 Proposition 1，核对关联性前提；此前仅元数据的历史读取状态不被倒改。四个 FKG 组合、振荡常数 1/4 与准局部延拓在本批 NC7、EL3、DR14 分别写出证明。

## L25：自由态单调耗尽的 GKS 形式

**D. G. Kelly, S. Sherman**, *General Griffiths' Inequalities on Correlations in Ising Ferromagnets*, Journal of Mathematical Physics **9**, 466–484 (1968)。

- [DOI](https://doi.org/10.1063/1.1664600)。本轮出版社全文与 DOI 重定向返回不可获取，未声称读取正文。
- [translation-restoration.md](../work/translation-restoration.md) 第 8 节用两副本的 (σ+τ)/2、(σ−τ)/2 展开直接补全所需有限零场 GKS 协方差非负性，并据此证明自由态的耗尽独立与格点平移不变。

第四批检索/核验日期仍为 2026-10-07。其他 current 路线查阅的数值 bootstrap、作者综述及其未用范围，连同无法取得的扫描来源，逐项保存在 [current-intersection.md](../work/current-intersection.md) 的来源表；没有将其移作固定三维模型的已证非高斯下界。

## L26：单 current 的奇偶分解与严格超临界一臂下界

**Ulrik Thinggaard Hansen, Boris Kjær, Frederik Ravn Klausen**, *The Uniform Even Subgraph and Its Connection to Phase Transitions of Graphical Representations of the Ising Model*, Communications in Mathematical Physics **406**, 124 (2025)，2025-05-07。

- [出版方正式全文](https://link.springer.com/article/10.1007/s00220-025-05297-3)；[arXiv:2306.05130](https://arxiv.org/abs/2306.05130)。已直接读取模型定义、Theorem 2.5、Theorem 1.5 与 Corollary 1.6。
- Theorem 2.5 的无源 single current 支持为 odd subgraph 并上独立 Bernoulli \(1-\operatorname{sech}\beta\)。本 unit 的 [有源版本](../work/single-current-occupancy.md) 从 multiplicity 的奇偶级数直接推导，明确保留原耦合。
- Corollary 1.6 的 \(c/k\) 一臂下界要求 \(\beta>\beta_c\)，且用于无源单 current。没有将其用于三维临界有源占据条件 H。论文所综述的经典分解不主张首创。

## L27：2026 年超临界 current 唯一性与混合

**Ulrik Thinggaard Hansen, Frederik Ravn Klausen**, *The Supercritical Loop O(1) and Random Current Models: Uniqueness and Mixing*, [arXiv:2603.28520v2](https://arxiv.org/html/2603.28520v2)，2026-08-17。

- 直接核验 Theorems 1.1–1.2、4.1–4.2：loop O(1) 要求 \(x>x_c\)，single current 要求 \(\beta>\beta_c\)。§4 处理固定有限 bulk sources，严格超临界前提保留。
- Gibbs 唯一性及指数 ratio weak mixing 依赖其超临界 FK 输入。该版本没有提供 \(\beta=\beta_c\) 下真实 source cluster 的宏观占据或四点交叉正下界。

## L28：双 current 的拓扑端数不替代临界单簇估计

**Ulrik Thinggaard Hansen, Frederik Ravn Klausen**, *The End of the Double Random Current*, [arXiv:2607.07616v1](https://arxiv.org/abs/2607.07616v1)，2026-07-08。

- 本轮仅直接核验原始摘要及版本：对象为传递、amenable、one-ended 图上双 current 的 one-endedness。摘要明确说明相关 Ising/FK Gibbs 结论已有 Raoufi 的证明，本论文不新证这些分类。
- 不把拓扑端数结论视为临界三维单源占据指数或非高斯四点幅度估计；本 unit 的有限删域定理不依赖此文。

## L29：current 单调性的适用边界

**Frederik Ravn Klausen**, *On monotonicity and couplings of random currents and the loop-O(1)-model*, ALEA **19** (2022), 151–161，[arXiv:2006.15897v2](https://arxiv.org/abs/2006.15897v2)，v2 2021-06-04。

- 本轮核验作者元数据、摘要及其单调性反例的研究范围，仅用来提示不能默认 current FKG 或任意源／域随机单调性。该文不是本 unit 新不等式的证明前提。
- 真正源簇外部无源分解、\(\log Z_\varnothing\) 的 GKS 超模步骤，以及固定耦合的树枝比较反例均有本 unit 完整独立证明；后两项另作独立复核。

第五批检索/核验日期：2026-10-07。新旧来源均按实际维数、温区、源集合和边界条件使用，未把文献中的目标陈述当成已成立的三维临界估计。

## L30：分数 Gaussian 场的限制与外部条件分解

**Asad Lodhia, Scott Sheffield, Xin Sun, Samuel S. Watson**, *Fractional Gaussian fields: a survey*, arXiv:1407.5598v2，2016-02-05。

- [版本元数据](https://arxiv.org/abs/1407.5598v2)；[成功读取的 PDF](https://arxiv.org/pdf/1407.5598)。无版本后缀的 PDF 首页明确标记 v2 与 2016-02-05；直接带 v2 的 PDF 入口本轮一度返回不可访问，未把失败请求记为读取。
- 直接核验 §7、Theorem 7.1、Eq. (7.1)：\(s>1/2\) 时可作可测的余维一限制，所得 \(\mathrm{FGF}_{s-1/2}\) 带确定性归一化常数。\(s=3/2-\Delta\) 与本题 \(\Delta<1\) 的平面 Riesz 迹一致。
- §5、Proposition 5.4 与其后讨论给完整外部条件的分数调和分解，并在正整数 \(s\) 时进一步得到边界 germ 的决定性。这里不把“完整外部条件”换成仅 sharp boundary trace，也不将该段充分条件扩写为未经证明的 iff。
- [plane-trace.md](../work/plane-trace.md) 的 Ising 薄层误差由实际二点差分证明；[boundary-prediction.md](../work/boundary-prediction.md) 的单位规范 Fourier/Bessel 常数与严格 Schur 残差独立重算。高斯限制和分数非局部性本身不主张首创。

## L31：Gaussian germ-Markov 的必要 RKHS 局部性

**G. Kallianpur, V. Mandrekar**, *The Markov property for generalized gaussian random fields*, Annales de l'Institut Fourier **24**(2) (1974)，143–167，DOI 10.5802/aif.509。

- [官方扫描 PDF](https://aif.centre-mersenne.org/item/10.5802/aif.509.pdf)；[官方元数据](https://www.numdam.org/articles/10.5802/aif.509/)。主进程直接读取定义与 Lemma 4 的证明，独立研究分支另核对主 Theorem 1 的额外条件。
- 印刷页 145–146、(2.2)–(2.3) 的定义涉及投影交换及边界邻域交。Lemma 4（页 149–150）给必要条件：对所有开集有该 Markov 性时，RKHS 中不交分布支撑的元素正交；该必要方向没有先假设 dual process 存在。
- [boundary-markov-audit.md](../work/boundary-markov-audit.md) 用独立 Fourier 计算，将 Riesz inverse-covariance 能量写成分数 Dirichlet 双积分。两个不交非负 bump 的内积严格负，故目标范围 \(\Delta>1/2\) 的 Gaussian Riesz 场不满足该 germ-Markov 定义。这不证明实际 Ising 的 Markov 继承。
- Rozanov 1977 及 1979 后续论文只核到官方元数据，未取得全文；不将通常概括为逆谱多项式的等价定理当作本批输入，具体失败入口保存在审计主稿。

## L32：条件独立性所需的更强收敛

**Martin Barbie, Abhishek Gupta**, *The Topology of Information on the Space of Probability Measures over Product of Polish Spaces*, arXiv:1402.6364v1，2014-02-25；正文标题略去 Product，期刊为 Journal of Mathematical Economics **52** (2014)，98–111，DOI 10.1016/j.jmateco.2014.04.003。

- [原始正文 v1](https://arxiv.org/html/1402.6364v1)；[版本元数据](https://arxiv.org/abs/1402.6364)。直接核验 §3 的弱收敛失败例、Theorem 4.5 的条件乘积映射及其证明、随后反例。
- Theorem 4.5 的一份一致边缘 law 使用 information topology，另一份使用弱拓扑。结论不能在把前者也换成弱拓扑后保留；论文未证明 Ising 的边界通道满足这种较强收敛。
- 本 unit 的固定宏观多项式 \(L^2\) 逼近条件及误差恒等式独立证明。固定 \(K_{2,3}\) 单元和 Riesz 原子扰动反例只用于逐项审计本研究中可能误用的继承论证，不主张一般闭性失败是新发现。

## L33：GFF 刻画中已输入的调和性与缩放

**Juhan Aru, Ellen Powell**, *A characterisation of the continuum Gaussian free field in arbitrary dimensions*, Journal de l'École polytechnique — Mathématiques **9** (2022)，1101–1120，DOI 10.5802/jep.201。

- [官方全文 PDF](https://jep.centre-mersenne.org/item/10.5802/jep.201.pdf)；[官方文章页](https://jep.centre-mersenne.org/articles/10.5802/jep.201/)。主进程与独立研究分支分别读取 Definition 2、Theorem 3 及之后的假设讨论。
- Definition 2 已要求独立的域内缩放副本与 Laplace 调和扩张，涂抹缩放为 \(r^{1+d/2}\)；Theorem 3 还包含四矩和零边界方差前提。这不是任意格点 DLR 与未知指数的无条件分类。
- 本批不从这篇刻画倒推出尚未证明的 Ising 调和条件均值、经典维数或 Markov 性。实际可接续输入是 [boundary-prediction.md](../work/boundary-prediction.md) 的固定非线性边界预测误差上界。

第六批核验日期：2026-10-07。既有 L19 的临界上下界与 L20 的 MMS/RP 几何另经逐式复读，用于真实块源上界和正转移谱。新来源只在已检查的假设范围内使用，未改变完整原题。

## L34：FK 与自旋的共同表示

**Robert G. Edwards, Alan D. Sokal**, *Generalization of the Fortuin-Kasteleyn-Swendsen-Wang representation and Monte Carlo algorithm*, Physical Review D **38** (1988), 2009，1988-09-15。

- [出版方摘要与元数据](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.38.2009)；[DOI](https://doi.org/10.1103/PhysRevD.38.2009)。根节点与独立分支分别读到官方摘要，全文有授权限制，未声称核读受限正文。
- [review-magnetization-coupling.md](../work/review-magnetization-coupling.md) 在有限图上逐项求和验证 FK/Ising 边际，并用有序共同 heat-bath 链构造所需单调几何耦合。源权颜色继承、共同有符号测试与局部场输运明确归于此前已提交的 3.3.1 主稿；不是以标准 FK 表示的文献引用代替该具体构造的复核。

## L35：非负源的 Lee–Yang 乘积及磁化比较

**Charles M. Newman, Wei Wu**, *Lee-Yang Property and Gaussian multiplicative chaos*, arXiv:1708.08820v3，2018-08-21。

- [版本元数据](https://arxiv.org/abs/1708.08820v3)；[直接读取的 PDF](https://arxiv.org/pdf/1708.08820)。PDF 首页明确为 v3；无版本 HTML 入口本轮返回 DisabledError，不记作成功读取。
- §1 明确非负权 Ising 磁化的纯虚零点性质；Proposition 13 及其证明给对称 Lee–Yang 变量的配对整函数乘积、非负 Gaussian 因子和有限逆零点平方和。该 Proposition 明确回溯 Newman 的既有结果，本 unit 不主张这项乘积为新。
- [review-peer-progress.md](../work/review-peer-progress.md) 独立核算由该乘积产生的第四/六阶幂和、正实源响应夹界及优化常数。降耦合比较使用实际非负外场 GKS；没有假定第四累积量或各个复零点单调。

第七批核验日期：2026-10-07。L18 的 Theorem 1.1、L19 的临界 Simon/IR 范围及 L20 的原生反射几何重新核读。高阶核的卷积 cutoff、Hilbert 值条带、三圆传播与格点路径证明在本 unit 完整给出，未使用名称相近而量词不同的分别解析性结论。搜索未取得的新来源不作为已证明输入。

## L36：有界 Hankel 核与反射谱

**Karl-Hermann Neeb, Gestur Ólafsson**，[arXiv:1206.2039v2](https://arxiv.org/pdf/1206.2039)，读取的 PDF 首页为 v2，2013-06-17。

- root 与旋转分支分别核对 Proposition 3.1 和 Remark 3.2(b)。前者单独表述含整线正定前提，后者明确给有界强连续半群正核的偶延拓；不能只引用主命题而漏掉适用条件。
- [rotation-transfer.md](../work/rotation-transfer.md) §3 另给自含 GNS 证明：先由 log-convex 范数下降零空间，再以有界性取得正收缩与 Laplace 谱。完整多项式谱、Yukawa 两支延拓和正卷积支持在本 unit 重建；不由这个一般引理直接推出 Ising 连续旋转。

## L37：OS 线性增长的精确版本

**Maria Stella Adamo, Yuto Moriwaki, Yoh Tanimoto**，*Osterwalder-Schrader axioms for unitary full vertex operator algebras*，[arXiv:2407.18222v2](https://arxiv.org/html/2407.18222v2)，2024-08-06。

- 根节点读取 HTML §2.5、式 (23) 与 Remark 2.17；接触分支另核对同版 PDF 印刷页 18，对应公式编号为 (22)。两种提取版本的编号差异已保留。
- 这里只核对固定 \(s,C_1,C_2\) 的 \(|S_n(F)|\le C_1(n!)^{C_2}|F|_{sn}\) 这一 OS II 线性增长形式，不移植文献的二维 VOA、能谱或共形结论。三维完整 Schwartz 的 \(s=12\) 界在 [scalar-limit-reduction.md](../work/scalar-limit-reduction.md) §3 自含证明，并经 root 独立重算。
- OS II 的原始 PDF 入口本批仍未取得全文；未记为已读或用未核对的重构定理填补原题。题面要求的具体 regularity、Euclidean invariance、symmetry、RP 和 clustering 分别给出证明。

第八批核验日期：2026-10-07。L13 的 Biermé–Durieu–Wang 原始 v1 PDF 重新打开，补核 Lemma 5.2 和 Theorem 5.1 的强 \(\mathcal S'\) 紧性范围。ADC v4 的有限 switching (3.7)、MMS 与 Theorem 5.6 已由根节点及独立分支再核；热迹使用真实三维 \(p=1\) 而非额外 Gaussian 前提。peer 方法的完整固定 ref/blob 和采用范围保存在 neighbor-review.json；论坛未同步的二次动量张量余项只是后续待核输入。

第九批核验日期：2026-10-07。L13 的 Biermé–Durieu–Wang 原始 v1 PDF 再核 Theorem 2.1、强／弱 Borel 关系与完整随机分布 law 的特征泛函识别，用于 contact-noise 的有限维正 Gaussian 去卷积后的全场构造。正定性由实际有限条件区块证明，不由这个一般概率定理假定。L18 的 DSS Theorem 1.1 / Corollary 1.3 重新直接打开，用于有限 signed Hessian、两点 Schur 与非负场 Loewner 比较；L35 的配对 Lee–Yang 乘积及 2、12、24 常数在本 unit 独立重算。ADC v4 的 Prop.5.1、Theorem 5.6、有限 switching 及 fixed-source infinite-volume 范围再核；其四维 triviality 未用于三维。所有 peer 来源及晚到并行结果的读取范围另见 [neighbor-review.json](neighbor-review.json) 与各独审。

## L38：固定偶集合的有限图 switching 分割

**Sébastien Ott, Yvan Velenik**, *Asymptotics of even-even correlations in the Ising model*, arXiv:1804.08323v3（2020-03-25 修订版）；Probability Theory and Related Fields **175** (2019), 309–340。

- [作者全文 PDF](https://www.unige.ch/~velenik/papers/OV18.pdf)；[arXiv 元数据](https://arxiv.org/abs/1804.08323)。root 与两位非作者分支分别打开并阅读有限 current 定义、Lemma 2.1、式 (4) 和 Lemma 2.3／式 (7) 的完整证明。
- 采用的是有限零场铁磁图上的奇子集分割上界。先用完整 source 分量的偶奇性和 switching，再丢掉分离指标，给 EL1；固定集合下的有限和直接通过自由穷竭，所以可在原临界态使用。论文的次临界 OZ 渐近、路径耦合和不相交渐近未被用于临界点。
- [even-local-mixing.md](../work/even-local-mixing.md) 对每个奇—奇因子使用 L24 的振荡比较，再以有限 even Walsh 展开得到固定 cylinder 的 r⁻² 上界。实际局部接触系数恰是固定偶函数，故可把既有条件协方差的 L² 自平均率加强到 N⁻¹。没有得到随支撑增长一致的常数。

第十批核验日期：2026-10-07。正响应分支另直接读取 ADC arXiv:1912.07973v4 的 §3.2、附录 A 两目标范围，以及 Duminil-Copin–Panis arXiv:2404.05700v2 的 Theorem 1.8 与 (1.35)–(1.41)，只用于核对物理／增强方向和实际三维泡图发散。固定根 IIC 构造的历史输入明确保留，不由这些核验重新证明。完整源和范围见 [positive-response-source.json](positive-response-source.json)；本批没有得到原 heat 根律下的严格交叠或相互作用小量。


## L39：双副本分配与经典偶矩比较

**Joel L. Lebowitz**, *GHS and other Inequalities*, Communications in Mathematical Physics **35** (1974), 87–92。

- [作者原文](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf)；[另一作者存档](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf)。root、EM 作者与独审分别直接读取 §2 的双副本、分配 FKG、分区配分函数引理及所需证明。
- 本批只用有限零场铁磁图特例。诱导子图配分函数的孤立点因子精确抵消；重复标签保留所有触及点的分配条件。条件两色图中的 2β 不作为无限体积红外温度。
- defect unit 的 line-moment 与 replica-localization 来源已在 [even-moment-source.json](even-moment-source.json) 固定归属。新的三维 bulk 全 Lp 及两个 chaos 空间率在 [EM](../work/even-moment-response.md) 自含证明；经典机制不计作新发现。

## L40：Gaussian homogeneous chaos 的超收缩常数

**Paolo Da Pelo, Alberto Lanconelli, Aurel I. Stan**, [arXiv:1101.2947v1](https://arxiv.org/pdf/1101.2947)，2011。EM 作者和独审直接读取 (1.8) 与 (2.4)，核对二阶输入到 p 阶输出的 homogeneous degree k 常数 (p−1)^(k/2)。root 重建该常数在当前有限 Gaussian 多项式的使用，未宣称全文独审来源论文。

此一般 Gaussian 不等式只施于同一个比较多项式，不是 Ising 测度的 hypercontractivity。共同比较对象与固定有限 chaos 分解给 p 独立常数，才允许 FC 取 p≈log N。退化有限 Gaussian covariance 通过其像空间处理。

## L41：临界耦合的严格上界与分支收缩

**Jürg Fröhlich, Barry Simon, Thomas Spencer**, *Infrared Bounds, Phase Transitions and Continuous Symmetry Breaking*, Communications in Mathematical Physics **50** (1976)，79–95，DOI [10.1007/BF01608557](https://doi.org/10.1007/BF01608557)。

- [原文 PDF](https://math.caltech.edu/SimonPapers/65.pdf)。AI 作者与 root 直接核对 Section 2 无序边 Hamiltonian、Theorem 3.1 (3.1)–(3.3) 及 Ising 非零场说明，得到本模型 β_c≤I(3)/2=W/6。没有用周期极限代替指定临界自由态。
- 3.3.1 同行 IP11–IP15 的随机游走解析尾和 N=1024 精确有理返回和给 W<39/25，故 β_c<13/50。主稿和完整独审均重新阅读；本批未再次运行该 1024 阶求和，也未采用论文小数或模拟临界温度。新有限图生成函数常数另作有理核对。
- L19 的 Duminil-Copin–Panis v2 (1.1)–(1.7) 再次直接读取，实际三维 Simon 下界给 χ_L≥cL；没有假定 η 存在。它将原 Gaussian 源 ||w_N||²/V_N 转为 O(N⁻¹)。

第十一批核验日期：2026-10-08（Asia/Shanghai）。上述 primary 与 peer 的准确阅读角色分列于各来源和独审，不把读取文献标题或摘要作为批准全链。原模型非 Gaussian 共形全极限仍未证明。

## L42：有限 C4 正性与 signed 偶局部比较

Jean Ginibre, *General formulation of Griffiths' inequalities*, Communications in Mathematical Physics 16 (1970), 310–328, DOI [10.1007/BF01646537](https://link.springer.com/article/10.1007/BF01646537)。

root 直接打开出版页的书目信息与摘要，未取得原文全文，不声称核对某个不可访问的具体例子。本批实际数学输入是 defect unit 在固定 c371505 的 signed-energy-product.md 及两份完整审查；其 Z8 匹配奇偶双覆盖、平方和正性与混合配分归一化在 DC 和 AD 的作者及非作者审查中重新构造。一般偶 Walsh 的 Fourier majorant、同一个 Gaussian 多项式及实际 tilted-law 应用由本单元 DC 完整证明。无历史首创声称。

正参考的空间输入仍是 L19 中 Duminil-Copin–Panis v2 的临界自由态 G≤C/r。Gaussian hypercontractivity 按 EM 已核的 (p−1)^{k/2} 特例使用；signed Ising 测度上没有假定 hypercontractivity。

## L43：有限 FK 边缘差及当前用到的原文范围

Robert G. Edwards and Alan D. Sokal, *Generalization of the Fortuin–Kasteleyn–Swendsen–Wang representation and Monte Carlo algorithm*, Physical Review D 38 (1988), 2009–2012，DOI [10.1103/PhysRevD.38.2009](https://doi.org/10.1103/PhysRevD.38.2009)。

AD 的作者和独审按各自来源表记录了 APS 出版页、原文取得范围及未成功的截图；不得将这些合并为已读整篇原文。非作者独审还直接阅读 Grimmett [The Random-Cluster Model](https://arxiv.org/pdf/math/0205237) 的有限联合 law、§2.3 Theorem 2.1 及证明、§3.3 Theorem 3.4。AD8–AD11 和独审 RAD1–RAD2 自含重建 p=1−e⁻²ᴶ、单边热浴单调耦合及分区着色 TV，所得锐常数 1/2 用两点图独立校准。

本次只用于确定有限自旋边缘比较。它没有将原接受 current 分量换成 FK 分量，也没有借用未读的无限体积结论。

## L44：混号 pins、真实预测与接续限制

Ding–Song–Sun [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3) 的完整有限图 Theorem 1.1 在 SB 作者与 root 独审中再次直接核对；作者另读 §2 证明，root 本次只直接核对完整定理及其参数资格。它在本批用来检验一条失败的边界预算，不采用其 β<β_c 的强混合结论。

NPR 的自旋揭示收缩通过有限单调热浴耦合直接证明，不需要 DSS 的粗上预算。3.3.2 的 native-prediction-hit-kernel.md、conditional-boundary-projection-continuity.md 及独审、3.3.3 的 bounded-lipschitz-posterior-pruning.md 按固定 c371505 完整阅读并按实际用途重建；原 NA 的对角 physical marks 另作定向定义复核。具体读取角色和历史 HP/NA/SV 链未重新全文认证的边界保留在 NPR 来源记录中。

核验日期：2026-10-08。本批所有一级文献、同行方法、作者校准和非作者复核分别记载，未将文献范围之外的原非 Gaussian 共形目标标为已解。
