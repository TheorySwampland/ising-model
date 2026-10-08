# TI：热／parity 成果接入与普通格点响应缺口

2026-10-08 UTC。Ising 3.3.3，第74批。采用 [TI1–TI10](../work/thermal-parity-intake-and-ordinary-site-gap.md)及[完整独立非作者审稿](../work/review-thermal-parity-intake-and-ordinary-site-gap.md)。本批保留已证的真实实验结果，给出 ordinary-site 响应在实际 forced-minus 法则下的有限至固定尺度比较，并明确尚需控制的量。**没有取得尺度上一致的 mean-screen 下界或原 native 正下界，原始共形联合问题仍开放。**

## 1. 冻结稿、审稿与两条必须保留的假设

作者 retained_profile_continuation 于2026-10-08 11:57:10 UTC冻结263 LF正文；root提供 TI10 条件平方诊断和先前 PS 接口，保留作者侧身份。独立审稿人 review_native_initial_cost 未在该冻结前参与 TI 推导，之后完整重构 TI1–TI10；320 LF审稿、1055 LF来源账及173 LF冻结回执于13:23:04 UTC冻结，13:23:12 UTC完成三件远端精确回读。审稿结论 PASS，无必修数学更改。

本次的一份独立审稿不构成审稿人旧 PS／AV／NG 的另一份独立认证，也不把其此前 DV 审稿重新计票。root完整读原 TI、完整新审稿和全部元数据，是采用及作者侧核查。peer 的 fan／morphology／resampling 报告中披露的开发参与亦照录，不重命名为盲审。

采用段明确两条源定理已经要求的条件：

- TI7 中 \(Z_R=\sum_x f(x/R)\sigma_x/\sqrt{V_R}\)，\(f\) 是固定非负、紧支撑于开半空间的光滑函数，由原 Gaussian 源及所需导数包络控制；常数为 \(C_f\)。不是任意未归一化或任意随尺度变化目标的 \(O(R^{-1})\) 定理。
- TI2 对物理键扰动要求在所考察整个区间，扰动支持上的耦合有共同正下界 \(J_->0\)，且满足源文中的 endpoint-kernel \(H,r\) 半径。弱扰动的统一 \(O(\varepsilon^2/R)\) KL 结论保留该正下界及固定充分小的 \(\varepsilon\)。

两份 canonical 只各加采用说明及空行，分别为265和322 LF。去掉第3–4行逐字恢复原稿，没有更改公式、来源或导航。[冻结文本与映射](thermal-parity-intake/frozen-manuscripts.json)、[作者／审稿元数据原文、精确来源和阅读范围](thermal-parity-intake/source-identities.json)。

## 2. 已有成果按真实实验接入

| 已读来源与对象 | 可接入结论 | 在本路线仍未支付的量 |
|---|---|---|
| defect 的四复制正 parity 源倾斜；原四个分离正源及 quartic 正规化 | 精确热响应恒等式、非负 remainder、全空间 \(\ell^3\) 预算和同物理 cooling 路径的稳定性窗口 | 源 pair 响应传至指定近邻 collar；现有尺度相关正证书不足以给原临界正幅度 |
| 四个未加源 vacuum replicas 的完整离散 parity 观测，有限物理键扰动 | 共用实际条件核、两个正确端点平均下的 KL 信息损失、上述弱扰动重构率 | 源倾斜、native 或 vacancy 实验的相应条件信息预算 |
| 实际 signed-defect row 的两端点模型 | 定义于一端的 conditional susceptibility 向另一端运输；entropy 与 density 具有各自窗口 | 任意固定强度、任意端点的无条件运输 |
| 四源 mod-4 完整 queried-edge stopping record | 原窗口内 retained plaquette loss 捕获其真实 entropy observable 的正比例，queried refund 是其小量 | 决定 compensated bracket 为正的另一侧比较；ordinary-site/native 下界 |
| VT 的退火 site activity 及分别重新退火的 forced 两态 | 精确自身 activity 导数、正 rank-one 上项与非负 slack；原平面定标 | 足够小的 slack 或足够大的真实单点响应 |
| NG 的 native record 独立于目标 spin 的 Gaussian 实验 | 原假设 \(\delta_R\to0\) 分支上的有序小强度上界 | 同一实验的正阶 \(tV_R\) 下界 |

这些量的名称接近，但 source multiplicity、条件变量、剩余图和似然不同，不能相互替换。热对数响应 \(-\partial_u\log D_R(u)\) 也不是原 Binder 缺陷 \(-\kappa_4(X_R)/(2V_R^2)\)。

TI1 保留 exact quartic 展开的系数。若 \(\bar c=D/(2A)\)、\(C_e,Q_e\) 为原单／双键 clock covariance，则
\[
Q_e-2G_eC_e=\widetilde B_e/2,\qquad
\Delta_e^{\rm par}=G_e^3\ell_e+G_e^2B_e/D,\qquad B_e\ge0.
\]
各向空间预算和熵给的是已述范数控制，不给 \(\|B\|_3\) 下界。cooling 的条件核 remainder 控制其**均值绝对值**，不能提升为绝对值的期望。\(u_RR^2\log R\to0\) 是充分稳定窗口，不能因原 staircase 超出该窗口就断言稳定不可能。

TI2 使用 replica 高阶 remainder 证明，先在匹配 vacuum 下得 moment bound，再以实际 full likelihood 的有限 Rényi 半径运到相应 averaging endpoint。一个共用的可测条件核满足 \(A_p''(u)=U_u(p)\)；两方向 conditional KL 分别以 \(u-s\) 与 \(t-u\) 加权，并分别在正确端点观测律下平均。单纯匹配-law Fisher 不能替代这一步。

TI3 的完整 record 包含 queried zero 和实际 tuple；停止后剩余边删图保留所有顶点。固定 seed 的 compatibility 因子在 cooling 前后相同，因似然已经 record-measurable，去掉 seed 仍保留似然和 KL。局部原窗口几何给正比例：
\[
\mathbb E\mathcal M_W^{\rm ret}\ge d_*\mathbb EN_W,\qquad
S\le(2-\bar v_c(\tau))\mathbb EN_W,\qquad
\mathbb E\mathcal M_W^{\rm ret}\ge
 \frac{d_*}{2-\bar v_c(\tau)}S .
\]
实际临界 KL 的通过依赖固定有限窗口的有界密度和已证完整 stopping-record TV，不从 scalar entropy 单独构造法则。这是该四源 stopping 实验的正 entropy 比例，仍不控制 compensated bracket 的另一项。

## 3. 真正 ordinary-site forced-law 比较

保持原平面
\[
q_{R,i}=\frac{w_R(i)}{\lambda_R^{\rm pl,G}},
\qquad r_i=\alpha q_{R,i},\qquad
\lambda_R^{\rm pl,G}\asymp\lambda_R/R .
\]
不能把分母换成 bulk \(\lambda_R\)。固定 \(R,A\) 满足 \(Aq_R^*\le1\)；TI8–TI9 先在有限对称自由盒、有限 eligible 集合和有限正半空间源证明，然后完成固定尺度窗口与外盒过限。

在站点 \(i\) 的实际 forced-minus 退火模型中，其他 vacancy 仍依自身 partition function 重新退火。设 \(a=i+e_1,b=i-e_1\)，\(H_i\) 为恢复普通自旋时的局部场，
\[
\varrho_i=(E_{\mu_i^-}\cosh H_i)^{-1},\qquad
u_i=(1+r_i\varrho_i)^{-1}.
\]
求和恢复自旋给精确恒等式
\[
\Delta_i=\varrho_i
 \operatorname{Cov}_{\mu_i^-}(Z\theta Z,\cosh H_i).
\]
原 twin 表示中两条垂直键仍为 \(\beta_c\)。\(\cosh H_i\) 的偶子集展开里 \(\sigma_a\sigma_b\) 系数至少 \(\sinh^2\beta_c\)，其余系数非负，有限零场 GKS 支付所有余项与重复物理标签。因此
\[
\Delta_i\ge\varrho_i\sinh^2\beta_c\,
 \operatorname{Cov}_{\mu_i^-}(Z\theta Z,\sigma_a\sigma_b)
 \ge\varrho_i\sinh^2\beta_c(a_i^2-b_i^2).
\]
其中 \(a_i=E_{\mu_i^-}(Z\sigma_a)\)、\(b_i=E_{\mu_i^-}(Z\sigma_b)\)。后一步复用 PS 的真实反射／switching 行列式接口；未主张新证明旧 PS。条件于剩余三值平面，在实际有符号半空间场下用 FKG 证明 \(a_i-b_i\ge0\)，而不是假定该条件场为零。

VT 的自身导数另带一个 \(\varrho_i\)：
\[
-\mathcal A_R'(\alpha)=\sum_iq_i\varrho_i u_i^2\Delta_i
\ge \frac{\sinh^2\beta_c\,\operatorname{sech}^2(6\beta_c)}4
 \sum_iq_i(a_i^2-b_i^2).
\]
这里 \(|H_i|\le6\beta_c\)、\(\varrho_i\ge\operatorname{sech}(6\beta_c)\)、\(u_i\ge1/2\)，所以是 \(\varrho_i^2\)，不是单次 cavity 因子。内部 twin coupling 的零／端点情形按有限图处理，没有把无穷 coupling 代入有限定理。

完整 eligible mask 用原 reference product odds、固定 \(R,A\) 下的正空集质量和 \(\sum_iq_i<\infty\) 支付尾；两 forced 模型分别使用自己的正 normalizer。有限 free 外盒先在有限源及 activity 窗下过限，再穷尽窗口。标量 covariance、derivative 和正下界尾均有固定尺度包络；不需要、也未得到尺度上一致的空集质量或窗口近似。

## 4. 已知较弱证书及真正剩余项

TI7 在零 activity 的真实单 cavity 律下，沿用 PS12：
\[
\sum_i q_i(a_i^2-b_i^2)\le C_f/R,\qquad
Z_R=\sum_x \frac{f(x/R)}{\sqrt{V_R}}\sigma_x .
\]
原图把距离2的差分移到固定光滑 \(f\) 上；单 cavity 到原图还必须支付两半 partition 因子和平面边缘的变化。这个上界只说明**上述行列式下界证书**太小，并不对完整 covariance 或真实 \(-\mathcal A_R'(0)\) 给上界，也不排除更强下界。

为定位其余项，TI10在同一实际 forced-minus 平面边缘下写
\[
z=E_\tau Z,\quad m=E_\tau\sigma_a,\quad
c=\operatorname{Cov}_\tau(Z,\sigma_a)\ge0.
\]
有限图条件反射两半独立，故
\[
\operatorname{Cov}_{\mu_i^-}(Z\theta Z,\sigma_a\sigma_b)
=E[c^2+2zmc]+\operatorname{Cov}(z^2,m^2).
\]
完整 covariance 已由 GKS／current 表示非负；这个分解并不是三个已知非负项的和。\(c\ge0\) 不能单独保证 \(2zmc\) 或 \(\operatorname{Cov}(z^2,m^2)\) 的符号。

需证明的是足够大的实际 crossed-current mass／完整 covariance，并在原 \(q_i\) 与真实 forced law 下求和，进而比较到 \(\mathcal A_R(\alpha)^2\) 等所需 mean 预算。先固定尺度构造、再各固定 bounded dose 下取 \(R\) 极限、最后才增大 dose；已发布 GR 的固定宏观条件形状不能替代微观相邻自旋及不同 forced law 的这项估计。

## 5. 后续 native／charged 去重记录

另原样接入 current_six_degree_continuation 于13:17:15 UTC冻结的[99 LF native 窄读取记录](thermal-parity-intake/native-parity-and-charged-response-intake.md)；236 LF来源账、36 LF冻结回执逐字保存在本批来源归档。它完整读取16份指定正文／审稿，另5份只校身份；root完整读这三件 intake，但没有据此宣称自己新读完21个源证明。

该记录确认 3.3.4 的 CP16 使用原 unconditioned two-pair-source law，却探索新的完整两 odd-support 联集；其 \(2\delta_f/3\le EC=EL\le\delta_f\) 下界来自已有 joining 分支的 defect 质量。TP16 的三端口 cell forest／至多两个 seed 条件也不能直接覆盖原复杂多端口 residual 图。两者都是实际法则下的有效结果，尚未给独立于 defect 的 native 正下界。

defect 的 charged Gram 积分可得到较弱 endpoint mass 界，但 plain-pro 的旧 pinned-GHS 已有更强 anchored-star 不等式，故该重排不作为本 unit 新成果。RCC 保留
\(\delta_{\rm thermal}(0;W)\ge[S-(1-\gamma)r]_+\)；
retained cost 的严格折扣没有自动比较 \(r\) 与 \(S\)，不能改写为已证正 entropy 比例。source-pair 响应向原指定 collar 的转移仍是缺口。此补充只是读源与选路去重，不增加新的独立审稿票或正下界定理。

## 6. 来源实际读取与发布边界

TI 原 pin 为 efeb51bbb2bec68335758c0cc140759982ebdf80。独立审稿人新取25个作者来源及8个补充来源，完整语义读其中26件；其余保留3个 NG／DV 范围读、2个旧版本精确差分读和2个较长补充源的指定范围。补充源中完整重构 plaquette switching、原 queried-zero stopping fiber、实际固定尺度 KL 通过和 replica 高阶 moment。完整祖先链、外部论文、后来 tree-sector 证明并未被宣称重新全审。

root 新取这33份全部精确正文并核对 bytes／LF／SHA256 与实际不可变路径的 Git blob；另精确核对4份 TI 作者对象、3份审稿对象和3份 native intake，共43份。作者／审稿的33源序列摘要哈希也独立验同。两个 ddc33261 旧版本与 pin 文本的差异已逐字复现：control 只加当前97–98行，spatial 只替换443行。该差异里的 tree-sector 链接不构成读过其完整证明。root 旧 PS／VT 正文与审稿读完范围保留，新33份的字节核对不冒充 root 全部语义重审。

外部 DSS 只复用已有实际有限 setup、Theorem 1.1／Lemma 2.1及两个 Corollary 1.3证明读取范围；本批没有新的完整 primary-paper 读取或镜像。root 与审稿人的独立 metadata helper 均按已有来源身份处理，root不执行作者所附代码，没有数值扫描或数学模拟。

本批只新增／修改本 unit 的11个文件，旧正文与其他 unit 均不改。[第73批实发回执](publication-batch73.json)记录 GR commit e877865c274d51c123ef5ff2a9bb1dfca9c6c24b，13:21:01 UTC，11 own／0 outside／0 deleted，保留2个并发提交、13个路径。当前批次在发布前再取新 main、构造精确增量并在发布后全树及全文件核验；其最终自身身份放入后续回执，不自指。

下一研究仍须支付普通格点的实际下界或 native 同实验下界。非高斯正幅度、固定纯幂全网格极限、全部 Schwartz 混合矩、OS 及完整 Möbius 协变仍未闭合。
