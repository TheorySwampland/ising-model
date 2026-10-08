# 第二十批：原测度源比、局部响应与标记恢复

研究 unit 仍为 **Ising 3.3.4**。日期：2026-10-08 UTC。本批接续已发布的第十九批，所有其他 unit 只读。**完整原题尚未证明，也未被严格否定。** 本报告先记录数学批次；实际提交身份及全树读回另由发布回执记录。

## 1. 原始目标和远端事实

完整题面为 [input/problem.md](../input/problem.md)。模型始终是三维最近邻零场临界 Ising 的自由盒耗尽态，要求存在固定 `1/2<Δσ<1` 和固定 `c>0`，使

\[
\Phi_a(f)=c a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_xf(ax)
\]

沿所有实数 mesh `a↓0`、不选子序列，在题定随机分布空间收敛，并传递全部 Schwartz 混合矩。还要在同一对象上证明非高斯、scalar OS 的全部题定义务、平滑分离点 Schwinger 函数、精确二点纯幂规范和完整 admissible Möbius 协变，包含特殊共形变换。

启动只读快照是 `af963525edfaa99e6a50b92c84ebebe627a43117`，完整树没有截断。本 unit 有 361 个已发布 blob，最近提交为 `544dd1b0ef02e31d46094f32e09abb2e2819636d`，时间 `2026-10-08T18:20:30Z`。只采用能与该树逐字节匹配的旧成果；没有假设已结束的 Ising 3.3.4.1 另有未发布成果。

原导航滞后于正文：ENTRY 仍突出第十八批，其他集中入口停在第十七批。本批补齐 [第十八批](batch-18.md)、[第十九批](batch-19.md) 的历史导航，旧证明及旧审查范围不改。启动的 13 个研究 unit 均已按任务、假设、实质证明和来源审读，完整范围见 [远端全 unit 审读](../input/remote-main-unit-audit-batch20.md)。没有把读入口／报告扩写为审核该 unit 的全部证明。

研究中的第二次只读快照为 `78f6b73a64659dce9db4ea8d816ecd09305727e4`，本 unit 的全部 361 个旧 blob 仍相同。其他 unit 已有新工作，相关补读写在同一审读附录。提交应从最后核准的当前 main 接入，不覆盖这些并行修改。 后续 8287b80d 的四份完整报告补读另见[提交前限定审读](../input/publication-preflight-audit-batch20.md)；该树中本 unit 的 361 个旧 blob 仍无变化。

## 2. 已关闭的有限符号缺口与新的原局部响应

[TI 主稿](../work/transport-intake-batch20.md) 全面接入并归功 Ising 3.3.3 的 TC：对每个有限零场 pair-ferromagnetic 图、所有有限非负耦合及所有物理标记重合，

\[
Q(y,b,c,d)\ge G_{xy}Q(x,b,c,d),\qquad Q=-\kappa_4,
\]

而且本 unit S6 分子的所有 parity Bernstein 角点均非负。采用来自完整三电流 switching／gluing、非负 Taylor 系数和有限 parity 投影证明，不来自新增有限图枚举。旧六核心证明保持有效，但一般有限符号问题已经由同行解决，继续扩大核心枚举不再是本批研究方向。归一化两流传递仍有 `G_xy²` 费用，不能由符号直接得出临界正质量。

令 `M=Σwσ`、`V=EM²`、`h_x=Eσ_xM`、`q_x=−κ₄(σ_x,M,M,M)`。TI 的新结论包括根位于所改边端点时

\[
\partial_{J_{xy}}q_x
=q_y-G_{xy}q_x+3h_x\partial_{J_{xy}}V
\ge3h_x\partial_{J_{xy}}V\ge0.
\]

有限单边重权还使 `q_x/h_x`、`q_y/h_y` 作精确正混合，另加共同的 `3ΔV`，其差有显式收缩系数。这个收缩只针对一条局部耦合路径，不是物理观察尺度上的场收缩。

对同一个原上模型中的单边删除，

\[
3h_x\Delta_eV\le q_x,
\qquad
\sum_{e=xy}(b_{x,e}h_x+b_{y,e}h_y)\Delta_eV
\le\frac{-\kappa_4(M)}3,
\]

其中 `b≥0` 且 `Σ_(e∋x)b_(x,e)≤w_x`。删边预算本身还有普通 Lebowitz 加精确单边重权的短证；它没有被夸大为 TC 独有的结论。

在临界立方格，设 `δ=−κ₄(M)/(2V²)`、`ρ_x=w_xh_x/V`，固定原状态的 `ρ` 后，得到

\[
\left.\frac d{ds}\log V\bigl(J_e+s c_\beta(\rho_x+\rho_y)\bigr)\right|_{s=0}
\le4\delta.
\]

每个固定完整 Gaussian 源都有严格的自由体积、源尾及无限边有界扰动解释。尚无该加权响应的尺度一致正下界；去掉权重会付体积费用，不能冒充更强的 susceptibility 热窗口。

## 3. 带源两端口压缩和原 NS 放大预算

[SRB 主稿](../work/source-ratio-budget-batch20.md) 证明任意铁磁内区若至多连接两个保留端点，则其内部源条件期望有非负 character 系数。拼接后的 source-ratio 混合权必须是

\[
\rho_S(Q)=\frac{c_Qg_T(S_T\triangle Q)}{g_H(S)}.
\]

所有正系数扇区的可行性、零分母例外、源在保留端点上的抵消和断连图均已处理。不能只归一化 `c_Q`，也不能把带符号的自旋源乘子称作正概率密度。

在任意实际剩余图上，两个目标的源相关比有精确形式

\[
r_H(S;x,y)=(1-\theta)g+\theta/g,
\qquad 0\le\theta\le1,\quad g=G_H(x,y)>0.
\]

结合并归功 3.3.1 已证明的原 NS 首次分离恒等式，普通割预算能支付的响应测度部分为

\[
\mathcal K_j(r/b\le A)\le A\delta,
\qquad
\mathcal K_j(gb\ge\varepsilon)\le\delta/\varepsilon,
\quad b=G_{\rm original}(x,y).
\]

这里同一目标对只在第一次被实际剩余图的桥分离时计入；实际剩余相关 `g` 和原图相关 `b` 不混同。若 `δ→0`，第一颜色响应测度的总质量趋于 `2`，却必须离开每个有界放大区和每个固定正 `gb` 区。这个必要条件准确定位了尚未支付的原响应，尚未排除其发生。

三端口通用带源正展开则严格失败：五站点、可嵌入立方格的例子在 `t=s=1/2` 时出现 `−1/14` 的唯一边界 character 系数。偶源例的内区是允许的不连通并集；它不被宣传为 connected-even-interior 反例。无源三端口 pair compression、Harnack 和原三维临界命题都没有被这个有限反例否定。

## 4. 原标记符号的恢复证书

[MR](../work/marked-sign-recovery-batch20.md) 与 [MS](../work/marked-sign-mmse-batch20.md) 保留 3.3.6 CC 的原 mark/current/coloring law。确定有限 observation `q_K` 的 hidden sign 是公平的，其条件密度、posterior 和 common even fluctuation 均保留在真实原律内。

MR 给出误判率的熵型证书、有限 Walsh 精确式，以及原分量质量压倒其余分量平方质量时的 Chernoff 证书；MS 改用直接 MMSE，并得到确定线性 overlap `T_a=Σa_vq_v` 的真实矩

\[
H_a=E(ST_a)=\sum_v a_v\frac{\langle X\sigma_v\rangle^2}{C},
\qquad
R_a=E(T_a^2)=\sum_{u,v}a_ua_v\frac{G_{uv}\langle X^2\sigma_u\sigma_v\rangle}{C},
\quad\Theta_a=H_a^2/R_a.
\]

分母是 source-induced whole-union 的真实二阶矩，不能换成 two-vacuum 核。系数和观察集预先确定，不由隐藏 marks 或已看到的分量几何选择。

[RL](../work/replica-recovery-ceiling-batch20.md) 再构造两份原自旋 replica 的正 lift，得到对每个实际 observation-only decoder 的精确下界

\[
e_K^*\ge\frac{1-(E|Z|)^2}{2},
\qquad Z=X/\sqrt C,
\]

以及对任意平方可积 observation-only 统计量的

\[
\Theta_T\le E\frac{2Z^2Z'^2}{Z^2+Z'^2},
\]

其中 `Z'` 是独立副本。结合同行正源 Lee–Yang 系数证明，若 `δ_R→0`，则统一于任意变化的确定观察集，

\[
\liminf_R e_{K_R}^*\ge\frac{1-2/\pi}{2}\simeq0.18169,
\qquad
\limsup_R\Theta_{T_R}\le\frac12.
\]

RL 给出显式 `O(δ^(1/4))` 绝对矩模量，并构造每个有限次数的有理多项式证书

\[
\Theta_T\le\frac12+\frac1{(r+2)(r+3)}+C_r\delta,
\]

例如 `C₀=14/9`、`C₁=2195/144`、`C₂=32141/256`。因此任何固定严格超过 `1/2` 的实际 explained-variance 下界，都能用某个固定有限次数给出显式正 `δ`。次数必须先固定，不能在固定 `δ` 下把增长的 `C_r` 丢弃。

## 5. 线性类的进一步收紧

[LO 主稿](../work/linear-overlap-schur-batch20.md) 专门利用线性 overlap 的原 Gram 结构，并完整归功 unit −2 的两侧 Schur 机制。新结果为

\[
\boxed{\quad
\Theta_a\le\frac{1+\delta}{3-\delta},
\qquad
\delta\ge\left[\frac{3\Theta_a-1}{1+\Theta_a}\right]_+.
\quad}
\]

因此，任意确定系数线性观察（也可优化整个有限线性空间）若有原模型一致下界 `Θ≥1/3+η`，便已足够产生一致正第四缺陷。这比一般 nonlinear 统计量的 `1/2` 门槛更强；两个结论的观察类不同。

例如，若能在原模型证明 `Θ≥2/5`，就有 `δ≥1/7`。这是对尚缺输入强度的具体标尺，当前没有取得该原格点估计；超过 `1/3` 是这条证书的充分输入，不被表述为所有非高斯场必须满足的必要条件。

自然选择 `a_v=w_v/(Gw)_v` 有 `H=1`，满足更具体的 `Θ≤1/(3−2δ)`。其原 mark 转移核与 Gram 分解把需要的 fourth-slice 抵消写得明确。优化 observer 可以改变数值，却没有绕过原模型必须提供的非高斯响应。

这一充分条件尚未在原三维临界 Gaussian 源上得到验证。本批没有因为阈值变低，就宣称实际观察量已越过阈值。

## 6. 独立审核、计算与版本

TI、SRB、MR/MS/RL 和 LO 的完整非作者审查均已通过；各自冻结稿、实际来源与执行范围由单独审稿和本批最终 manifest 绑定。形成步骤与审核角色分别记录，Lacia 的 co-development 不计独立审稿。

| 成分 | 形成者 | 非作者审查与实际计算范围 |
|---|---|---|
| TI | `audit_scale` 与 Lacia | `audit_native` 全文审；作者 checker 在临时副本重跑，结果逐字节相同 |
| SRB | `audit_native` | `audit_response` 全文审及完整源核对；原 NS 有理枚举独立重跑 |
| MR / MS | `audit_response` | `audit_scale` 全文解析审；单 spin／独立 spin 是解析校准，未冒称运行程序 |
| RL | Lacia；平方预测扩展另有 `audit_response` 平行建议 | `audit_scale` 全文审；冻结 checker 独立重跑，另独立计算 Gaussian 多项式系数 |
| LO | `audit_native` 与 Lacia | `audit_response` 全文审并重构 Gram/Schur 推导；临时副本重跑原矩优化，结果逐字节相同 |

已有精确结果：TI 的六图给 368 个有限更新、84 个根比收缩、184 个逆向余项及各 12 个 incidence／degree 预算；SRB 给 24 个分支、1,440 个外部源比、2,928 个两目标系数、356 个原 NS mark/parity 原子、1,096 个 prefix、1,312 个 bridge-color 身份及 3,188 个首次分离检查；RL 给九图 26 个源、6,008 个 replica 原子、328 个观察数据处理和 984 个真实 overlap 矩检查，另有 364 个矩误差及 156 个有限多项式律检查。LO 复用明确归功的九图、26 个源 fixture，重建 6,008 个真实 replica 原子并检查 78 个 observer、236 个正主元及 42 个零半正定主元；五个抽象算子校准明确不当作 Ising 实现。没有做数值临界外推。

MR 原冻结稿两处 `\rm` 被写成 CR 控制字符，已只修复这两个排版字节。旧 v1 原字节存 [归档](../input/archive/marked-sign-recovery-batch20-v1.md)，新旧身份和差异见 [格式记录](../input/marked-sign-recovery-batch20-format.json) 与单独格式审查。MS、RL 及原审稿里的 v1 hash 由归档保留；数学没有改变。其他冻结作者稿不为更新审核状态而回写。 格式审查证书的当前字节另与较早报告身份不符，旧证书原字节未能恢复；[单独绑定记录](../input/format-review-binding-batch20.json)保留两个身份并仅绑定当前实际正文，不凭记忆重建，也不重复计算独立审稿票数。MR 的两版原稿、MS/RL 和已有数学审稿未受影响。

主证明之外的试探及方向转移见 [研究决策](../work/research-decision-batch20.md)。包括未证明的 full-correlation 系数加强、不能从浮点近零残差推出反例、source-free 消元不能免费输送源，以及一般数据处理界与专门线性界的区别。

## 7. 同行最新进展的采用边界

发布前补读中，3.3.6 的 F1–23 已给 actual infinite-current 全分量 coloring 的严格 completion：原 hidden-mark FK 密度、source-averaged tail、固定 root 完整整数记录 total variation 和完整 summable source 尾。Lacia 与 `audit_response` 全读新正文，后者还全文读其独立审稿并重构关键 tail；其 Defect frozen nonpercolation 输入保留归因。MR/MS/RL 的有限观察证明不依赖这项更强 completion，但本批不再把该接口列作全局 open。

3.3.1 的 P25 支付初始 source response 的固定阶矩与实际终图质量局部化；3.3.3 的 CP 把共享记录公式传到实际临界固定源；3.3.2 的 NKO 新付出同 SQ 子列 plane operator norm compactness；3.3.7 新动态权和 3.3.10 首批几何／Ward 接口也在准确读取范围内登记。它们各有实质作用，均没有在本批所读范围内补足原临界正振幅、固定纯幂全尺度律和完整特殊共形协变。

最后的限定报告补读还登记 3.3.2 的自然平面 faithfulness／occupation Dirichlet factor、3.3.8 的任意亚线性 cell 条件场控制和 3.3.9 的二阶边界／复零点转移。3.3.3 的新报告已有真实临界 SQ 序列上 `δ_R≥c R^(-2/5)[log(2+R)]^(-7/5)` 及原分量容量事件，不能再概括为没有任何定量下界；这些阈值仍可能随尺度消失，尚未给出一致正幅度。四份报告的实际读取者和“报告级、非新增证明前提”的边界均保存在上述补读文件。

## 8. 原问题仍缺的输入

| 原题义务 | 本批之后的状态 |
|---|---|
| 固定指数、固定正常数的纯幂规范 | 未证；方差归一化及慢变／尺度比控制不自动给固定振幅 |
| 全部实 mesh 的唯一随机分布极限与全部混合矩 | 未证；已知方差规范子序列结构按其原范围保留 |
| 原模型的非高斯正见证 | 新恢复、响应与 first-separation 判据更明确；实际尺度一致正下界仍缺 |
| 同一目标场的全部 OS、聚类及平滑分离点核 | 已有条件／子序列结果按原范围保留；不能拼成尚未构造的全尺度目标场 |
| 完整 Möbius、尤其 admissible 特殊共形变换 | 仍缺原格点几何变形／Ward 误差的充分控制 |

最直接的下一道门是：在原三维临界源上证明 `Θ≥1/3+η` 的真实线性 overlap 估计，或足够好的合法符号恢复；也可从 SRB 定位出的高放大区域或 TI 加权响应寻找另一条正均值机制。现有有限恒等式、固定源 completion、条件 Gaussian 刚性和较大图的正连接概率，尚未支付这些原模型输入。
