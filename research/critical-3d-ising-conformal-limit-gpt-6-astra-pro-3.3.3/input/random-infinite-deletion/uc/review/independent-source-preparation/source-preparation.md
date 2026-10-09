# 随机无限删图协方差接口：候选前独立旧来源准备

Ising 3.3.3；准备者 /root/new_unit_intake；2026-10-09 UTC。本准备仅核旧输入、原法则和限序，未接触 root 后续候选正文、公式、request 或贡献账，未向该候选提供新推导。尚无新候选可审，故本包不作 PASS 裁决，祖先新增票为 0。原始非高斯共形标度极限目标仍 OPEN。

## 1. 精确实际读取

本次重新完整读取九件旧数学正文，共 **1465 LF**：GM 主201与完整审稿114、FE 主215与完整审稿139、ID 主260与完整审稿146、MC 主199、MC/FT 共同 self-review 19、FT 主172。旧完整阅读没有再次计作独立审票。所有正文原串与冻结来源/实际 GET 身份绑定于 source-identities.json。

GM 是 gaussian-root-mass-in-the-original-current-iic；FE 是 fixed-source-current-exhaustion；ID 是 summable-critical-current-deletion。MC 是 peer331 source-martingale-deletion-coupling；FT 是 peer331 random-deleted-field-transport。这里 FT 不指本线程此前的 sixth-tree 稿。MC/FT 的配套 review-fk-deletion-transport 明确自称 self-review，不能记录成独立非作者审稿。

MC、FT 和该 self-review 为固定 e5d4fee2e087527010ddbf5d87b80e27eb09c2a1 的本轮 fresh GET；另外实际 commit API 确认其真树 b8a25d19c4517d5c41c16fbe36fac89e18dcacb9。一次猜测 review-random-deleted-field-transport.md 的 GET 返回404；随后按真实主稿与已存树导航确认共同 self-review，未把404当作全文不存在或审查缺失结论。GM/FE/ID 使用既有已冻原串，不冒称新的远端 GET。

## 2. GM 的具体旧接口

GM 的 Q_s 是原 ordered Gaussian pair prior π_s 与 pair-plus-vacuum 两流的混合，随后按物理根平移；它不同于 proper four-source Q，也不同于 FK cluster 或原 record 的 spin posterior。两端点相同仍保留物理根。GM6 保留所有源/observer 碰撞，GM7 是该原 π_s 的字面归并；完整 Gaussian 归一化 V_s 不改。

GM8–9 在每个固定局部盒和固定两个 observer 点先作 s→∞，再用 AR 的完整 return 余量放大盒子。它因此通过完整两点命中事件。GM11 的 D_∞ 是其所定义 D_s 的极限，而稿件及完整审稿都明确未把它认作 IIC 无限 root component 的随机补域 covariance-square 期望。

原有 EM_R=λ_R、EM_R²≤2λ_R² 是在 IIC 已构造后对确定、可和 observer 的求和；不自动适用于由自身组件再适配的 observer。GM 中另一处独立双 IIC overlap 实验也不识别原共享输出/多源联合律。本准备没有把这些质量界或两点事件限序用于证明尚未写出的补域泛函连续性。

## 3. FE / ID 的固定删图与随机有限洞范围

FE 的两条原 current 源集、路径及有限 marks 全在外盒极限前固定。其完整整数记录 TV 依赖有源路径常数，不能读成移动宏观源的统一估计；固定两流 marked components 几乎处处有限，也不是 IIC 无限根组件的有限性声明。FE15 的局部计数极限与 FE17–18 的完整记录限序需分别保留。

ID 的状态空间是有限顶点洞 F；每次删洞和暴露组件后仍处于这一空间。ID4 用有限 incident-edge zero 事件的严格正概率，ID5 对完整记录作条件 TV，随后将固定有限删边的 spin reweighting 通过真实自由外盒。其 exterior law 是两个真正的补域 vacuum currents，不是给定 current record 的 spin 条件场。

ID8–9 先固定源、summable rates、有限时间及 rate support；外盒之后才放大 rate support。随机 descendant 的通过使用有限洞的可数状态空间、完整记录 TV 和统一有界性。ID14–15 确有随机有限第二洞上的平方 covariance/variance 泛函，但上述有限性是证明的一部分。它不单独支付无限洞上非局部泛函的同样极限。

因此候选若处理 IIC 的随机无限补域，应明确其自由态定义、可测性、局部图/组件逼近与泛函限序；不能仅引用 ID9 的 finite-state argument 或取消有限 zero-event 的概率下界。此处只标明旧定理适用域，不预写新候选的构造。

## 4. MC / FT 的实际 fresh-field 法则

MC 在每个有限零场自由铁磁图、每个确定删点集 S 与非负参考源 v 上，构造源特异 FK/color coupling。其 upper/lower 完整 spin marginals 都正确；lower 是在实际删图重新采样后才补零。所得 source-martingale 与 entrywise nonnegative error covariance 控制每个 |h|≤v 的 signed probe。它不是每个坐标的 vector martingale，error covariance 也不是 G−G^S 的 Loewner 比较。

先按任意规定法则选择 S，再逐 S 使用这一核，upper conditional law 恒为原 μ_H，因此这个新 upper sample 独立于 S；lower 条件律是 fresh μ_{H\S}。选择 S 的原 currents 不被重新解释为 FK 几何，也没有把原 current-selected spin replica 的条件律替换掉。MC 的完整源变换比较保留相应 V_w、V_v 归一化。

FT 使用该 finite coupling；全局型 H^{-s} 结论要求正 source plateau、方差上界和其逐条规定的 covariance envelope（s>3/2 的较弱结论不用后者）。tangent/geometry 联合限序还需要它明列的紧性与 tangent 假设；任意复杂删除 S 在有限图上可用，并不自动给随机无限补域下的新的 current-to-spin 条件恒等式。FT 最后还明确：独立极限场与 occupied measure 不足以合法交换奇异配对极限。

## 5. 必要外部旧定理：只保留定位和范围

[Aizenman–Duminil-Copin–Sidoravicius, arXiv:1311.1937v3](https://arxiv.org/pdf/1311.1937v3)，实际 PDF renderer 版本标 29 Jun 2014。本轮所用限定区间为 0–24、48–157、246–319、363–465、1872–1937，合378行；涉及约定、临界唯一性结论与 Appendix B 的一般图准则，而非全文重新证明。最近邻三维适用的临界 magnetization/uniqueness 来自其主结论和 Corollaries 1.4–1.5。Proposition B.1 的图量词是逐点可和铁磁两体相互作用、零场；所有点 plus 磁化为零与唯一态的等价，以及 FKG bracket，按原文解释。它未把随机无限补域的局部 current 收敛自动提升为所需 functional 收敛。

[Friedli–Velenik, Ising Model 章](https://www.unige.ch/~velenik/smbook/Ising_Model.pdf)，实际 footer 为 revised August 22 2017。本轮采用 renderer 1895–1960、2015–2254，共306行。Theorem3.20 允许非均匀非负 J，GKS 的边界/场限制保持；Theorem3.21 允许任意场及边界但限 increasing functions；Lemma3.22、spatial Markov 及 Lemma3.23 给其原声明下的体积单调与 plus/minus bracket。两点 spin product 一般并非 increasing function，不能仅用 increasing-observable bracket 符号省略这一区别。该章是作者官方学术文本，不冒充原始 GKS/FKG 论文的完整重审。

只读了这些选段，没有 PDF 图像视觉检查。完整论文、图片及第三方全文工具返回均不放进本准备包；primary-scope-and-hashes.json 仅含 URL、版本、渲染区间及实际收到的选段/工具返回 SHA256。这些 hash 明确是 renderer/tool-return 身份，**不是原 PDF 文件字节的 hash**；本轮未取得后者。临时解析返回留在包外 random-infinite-deletion-primary-read-cache/，不得随待发布包归档。

这些旧结果是后续核对原图/边界量词的来源，不是本轮新证明。一般图 Proposition B.1、原 cubic 临界唯一性与局部边界比较应分别引用，不应把齐次模型定理的全部假设悄悄删掉，也不在候选尚未交付时宣告其随机泛函结论成立或不可能。

## 6. 角色、失败记录与冻结边界

本人为旧 GM 完整审稿人、AR 完整审稿人、RP intake 作者，以及更早 CP/HC/RM/FUI/SX/RS 等作者；这些角色不构成后续 root 新候选的证明贡献，也不产生本包祖先新票。尚未读取 root 后续新稿或未冻公式，没有提供新构造或修补。future review 只有候选正式冻结后才开始。

本轮无数学程序、枚举、模拟或 received-helper 执行。repo/remote 和既有全部冻结包只读；shell 仅用 rg/sed/wc/jq 等读取定位，Python 仅一次自写 uv metadata 操作用于字节、复制与封存。一次 FE read 的 exec-server transport disconnected 在进程创建阶段失败，随后成功读取；两次合并显示超预算的必要范围均已单独补读，不把失败或 locator 输出当正文阅读。远端共3成功 file GET、1文件404、1成功 commit GET；外部检索/选段打开另记，未假装新读原始完整论文。

