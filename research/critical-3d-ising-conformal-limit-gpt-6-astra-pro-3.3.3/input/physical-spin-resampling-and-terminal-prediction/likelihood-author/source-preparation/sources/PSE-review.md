# PSE-v1 完整非作者审查：可见双自旋分量、源倾斜及全记录模拟

2026-10-09 UTC，Ising 3.3.3，审者 transport_review。结论 **PASS；必须修订 0**。完整核验对象是 `visible-domain-energy-and-source-biased-simulation.md` 的全部 133 LF、PSE1–13、所有未编号论证/限序及十项 review request；不是只检查元数据或继承 PSK 的 PASS。本结论仅批准所写的条件性几何接口及无条件“不劣于 PSK”比较，不批准实际临界几何量衰减。原非高斯共形标度极限问题保持 OPEN。

作者主稿 13548 B / 133 LF / 0 CR，SHA256 `065c079b30188bcc8b312a567b404b82d3d9ca7a3ccc0f41779d90fa1dfe48bf`，Git blob `b5a8a92c8575001e35c3fc6ef8a0abe959c77b96`。作者 freeze SHA256 `0b4ed4e6b0c604d057e1dd039150c5526fc25e959bc667a4879b3b46aa8f843a`，Git blob `975ab059c61d956d3b9f53e68f6c3e6c98c64537`，37 件/36 bound。独立候选前旧源准备 SHA256 `029cdc2ba8a46695df81f5d53f20d8bde8230621a34e53280d0261032c9e0294`，19 件/18 bound。两包均逐字节保留、重新核验并复制绑定于本审稿包；未执行其中任何脚本。

Foundation 为本稿唯一新作者。Root 给问题及协调，无本稿证明步骤；我在候选前仅独立准备旧源，没有提出新图、新核、矩估计或修补。本人 GN/PSK 的既有完整审者身份，以及 AR/GM/BI/MI/LM/HR 等作者、CO 等审者身份照留。这一票只属于 PSE；不为本人旧稿或其他祖先增加审票。作者自检、其旧源阅读和 primary 术语查询均不是本次独立审查的替代。

## 1. 正输入、物理图和可测性

原双副本仍是未倾斜的 eta=mu tensor mu。给定有序四标记 U，A、X、C=A triangle X 只是奇偶边界；物理标记没有消失。s=g(A)、u=g(X)、z=g(C) 在实际有限偶源下为正，空源相关为一。输入是 h_A eta 与 h_C eta，h_S=E[1_F_S|sigma,tau]/g(S)，不是 sigma_S/g(S)。原 p=W4 su/V²、q=W4 z/(cV²) 各自归一；没有把 q 的 c 移到固定 U 的条件实验中。

NFK NF4–5 的实际构造在两自旋均跨边不变时以合法边币开放 Omega，其他边关闭。因此 PSE2 的 D 确实包含 Omega。D 只保留两自旋各自不变的边，比 q 相等图小：两副本同时翻号会保持 q，却不保留该边。无需任何随机电流支持随机序。D 的单个连接事件由可数个有限路径事件组成；有限 S 的分量偶性由其有限个标记的连接等价关系决定，故 H_S 可测，哪怕 D 有无限分量。

若 F_S 成立，每个 Omega 分量含偶数个 S 点；聚合进任何 D 分量仍是偶数。这里只聚合有限个含标记分量，没有“无穷多个奇偶数相加”。D 分量中 sigma、tau 分别常值，所以 H_S 蕴含两个 spin products 都为一。故 PSE3 两包含方向都正确。h_A eta 支持 H_A；在此支持上每个 D 分量内 C 的源奇偶就是 X 的奇偶，H_C=H_X。两个不同 target 的 H_X 等价于 D 内连接；相同 target 的 X 为空且自连接恒真。PSE4 不要求分量有限。

退化情况逐项保留：A 为空时 H_A 恒真，但原 nominal policy 立即完成，P^U=Q^U，故实际误差零；X 为空时 H_C=H_A，触发概率一而两个输出相同；C 为空时 H_C 恒真，Q-exact 核总抽 Q，允许有固定 U 的原 P 误差。多重标记经源集抵消后仍在全 Gaussian 和中计入。上述结论既未除以零事件概率，也未借连续极限补退化。

## 2. 同一 proper-T 全记录核和精确源代价

PSE5 的核只是两项固定目标概率的可测选择：在 H_C 抽 Q^U，否则抽 P^U。U 可数，记录空间和已有 proper-T 概率已固定，故这些选择拼成真正共同 Markov kernel。beta_U 支持 H_C，所以其输出恰为 Q^U。alpha_U 下输出是 (1-j_U)P^U+j_U Q^U，j_U=alpha_U(H_C)；因此 e_P^U=j_U TV(P^U,Q^U) 是等式，不丢半变差因子。核保持原物理四标记，不把原 priors 改为共同先验。

目标停时沿用 NFK/GN/PCC 的真实名义规则：普通完成回答保留，下一次 target-separating 删除回答不读。原 queried magnitudes、terminal UI、有限记录/填充合同原样。此核不读取当前实际 currents；允许用辅助随机性从已定义的目标概率抽整条记录。该统计存在性不构成在线重建、可计算有限算法或 selected-spin 实现。H_C subset J_C 使同一 U 的触发概率不增，故实际 e_P 不大于旧 PSK，同一 e_Q 都是零。

对 PSE7，我直接展开原混合而未把 sourced input 换成 eta：

\[
\sum_U\frac{W_4 su}{V^2}\int\frac{E[1_{F_A}\mid\sigma,\tau]}s\,1_{H_C}\,d\eta
=\int\frac{\sum_{a,b}w_aw_b E[1_{a\leftrightarrow b\text{ in }\Omega}\mid\sigma,\tau]}V
\frac{\sum_{x,y}w_xw_yG(x-y)1_{x\leftrightarrow y\text{ in }D}}V\,d\eta.
\]

H_C 到 H_X 的替换只在 h_A 的支持上完成。唯一 s 分母与原 p 的 s 消掉，u=G(x-y) 仍留在第二和；没有四点正常化或 vacuum 因子被删除。这给 Xi=E_eta[m d]，包括全部对角项。固定 R 时 Gaussian summable 且连接指标不超过一，正和有限，可用 Tonelli。0<=d<=1 来自其无连接限制的总和就是 V。原 P 全 marked-record TV 是按同一 p 的条件 TV 之和，故 <=Xi；任意确定标记子集的未归一误差也 <=Xi，不声称条件化后的 sector error 仍如此。

## 3. 两次非嵌套条件收缩的核算

令 Y=(X_sigma²+X_tau²)/(2V)，Z=S2/V。NFK/旧 component-sign 合同给 E[Y|q,Omega]=Z：每个 Omega 分量的第一 spin sign 独立、公平，跨分量项均值零；第二副本在各分量乘固定 q 值，其平方为一，所以两个条件二阶矩都等于 S2。原 w 非负且可和，即使存在无限分量也有 S2<=W²。只需先对有限 source 支持算恒等式，再用固定 R 的确定上界通过。

另一边 m=E[Z|sigma,tau]，因为展开 S2 得到全对连接和。因此按次序使用两个独立有效的 L² contraction：E m²<=E Z²<=E Y²。第一条件域与 (q,Omega) 不是嵌套；证明完全不需要 E[E[Y|q,Omega]|sigma,tau]=E[Y|sigma,tau]。这正是本稿避免的潜在错误。

原 eta 上两副本独立，E X²=V、E X⁴=cV²，所以 E Y²=(2cV²+2V²)/(4V²)=(c+1)/2=2-delta。又 E m=E Z=E Y=1。得到 Cauchy–Schwarz 的 Xi<=sqrt(E m² E d²)<=sqrt((2-delta)kappa)，PSE9–10 常数正确。源偏置 m 已真实支付为统一有限常数，右端在 delta→0 不变小；并未偷偷使用小 allocation 方差。

## 4. 原未倾斜两点能量与全实限序

平移不变性给 E 1_{x connected y in D}=K_D(y-x)，无源条件化或历史条件化。PSE11 是实际 eta 的能量恒等式，维持同一 full V。令 A_R(v)=sum_x w_R(x)w_R(x+v)。直接配方 A_R(v)=exp(-|v|²/(4R²)) sum_x exp(-|x+v/2|²/R²)<=C R³；单位格 Gaussian 和对平移和全部实 R>=1 一致，非连续空间替换。

在 |v|_infty<=L 部分用 K_D<=1、IR/MMS 的 G(v)<=C/(1+|v|_infty)，三维壳计数给 sum G<=C(1+L)²。除原 WS5 的 V>=lambda W_(R/sqrt2)>=cR³lambda 后为 C(1+L)²/lambda。长位移连接必使根分量到达距离至少 L，故 K_D(v)<=a(L)；其其余原非负权重总和最多 V。这独立重建 PSE12 第一式，且不需要 L<<R。

第二式继承 SSW 第5节已发表的原 susceptibility/variance下界和 WS 上界：V>=cR^(13/3)，V<=C R³lambda，因此 lambda>=cR^(4/3)。这是全实 R>=1 的原 Gaussian 量，不要求 IP-H、delta-collapse 或新 SQ 选择。SSW 的主文来源标签 SG 与晚期 source-hit 支线的 SG 同简称但不同文件，未混用。该次幂既非 PSE 新输入证明，也非本审稿的新 primary 定理。

局部有限 D 中，根分量无限当且仅当它到达任意远距离。因此 a(L) 单调降到根分量无限的概率。若假设该概率为零，先固定 L 令全部实 R→infinity，再令 L→infinity，PSE12 给 kappa→0，PSE10 给原 P error→0而 Q error恒零。没有把逐 R 选择半径或定性混合当成统一率。根处有限若成立，平移不变性及 countable union 才给每个根都有限；无需一端性、唯一无限分量或 tail 0–1。

Omega subset D 只给 K_D>=B(0 connected v in Omega)=G(v)。已知 Omega 有限与该不等式不能提供 D 的上界。PSE13 的 antecedent 没有在本稿支付，kappa 消失也没有被声称已经证明；更没有给实际三维反例。已有 PSK 的 1/4+CR^(-2/3) 可与本条件界取较小者，但 quarter 是旧证书质量边界，并非最优误差下界。均匀、未加权的全记录 TV 即使消失，也不能控制任意增长的 completed weights。

## 5. 读取范围、执行与角色边界

此次主稿133 LF全文、request14 LF、作者历史13 LF和自检14 LF完整读取。候选前19件独立 prep 保持原串：10旧主/审1568 LF覆盖，其中当时 fresh254、disjoint retained1314。正式审稿的新旧源复读只明确计 NFK1–115、WS1–110、GN113–170、SSW125–185，共344 LF；GN1–112与其他合同保留本人既有完整读取，不借这次批量显示被截断的输出增加全读范围。这344 LF是复读，不再与先行prep机械相加声称distinct新来源总数。其余作者复制的22原串只按实际既有范围/身份核验，不因归档复制就升级为本轮全文阅读。

独立 primary 查询仅核术语而非数学前提：[arXiv:2306.06220v2](https://arxiv.org/html/2306.06220v2) 的 renderer79–90给双 replica各自不变的 hard-constraint 定义与 square-lattice numerical范围。第二次定点open实际返回并读取52–152；无图像检查，无全文阅读票。第一返回与较大源显示合并后有截断，不计完整 primary 阅读，原返回未另保存；第二返回完整cache留包外，包内只写URL、版本、范围和精确hash。作者另查2511.05748v1的具体结果本审未独立重新查证，只保留其“未采用数学前提”账本；不把该报告当本稿证明。

本次实际0数学程序、0枚举、0 received helper、0仓库或远端 mutation；2 primary web calls（第一含open+find，第二为定点open），都返回，第二完整回执缓存包外。一次读取命令猜了三个不存在的JSON账本名而 exit1，实际随后按freeze精确路径读作者history/self-check；没有把该失败算验证成功。一次批量web/旧源显示截断已以单独344 LF有界复读修复；未声称未显示的行已经读取。只运行1次自写 uv 身份/复制/冻结元数据，成功不等于数学程序验证。作者自身2 metadata成功、0数学的记录与本审分开。

所有十项请求在上述逐式解析与明确未付边界中完成。没有需要修改作者字节的数学、范围或限序问题。新完整审票仅 PSE 一票；其改进是可见图核的点态比较、精确源偏置身份及支付偏置后的具体未倾斜几何条件，不是本模型的无条件 vanishing error 或原问题解答。
