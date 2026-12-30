# 第四十三批：真实更新图上的逐次路径与端点 TV 证书

本批已证明一个保持原三维临界 NN Ising、原保留源和实际障碍法则的响应下界。逐条精确积分恢复路径，在每一步真正更新后的图上计算相关函数与正常化因子，得到可测证书 \(B_w,T_w\)，满足
\[
 0\le T_w\le B_w\le2T_w,\qquad
 \frac{\mathcal I_w(u)}{V_w}
 \ge\frac{E B_w(\mathcal O^u)}{V_w}-\frac{2u}{\gamma}
 \ge\frac{E T_w(\mathcal O^u)}{V_w}-\frac{2u}{\gamma}.
\]
这里 \(\mathcal I_w\) 是 ORM27 的实际累计保留端点响应。**原高斯在 \(u=\alpha/R\) 下、所有实数 \(R\) 的正宏观端点 TV 预算 SPR24 仍未证明；原始问题继续 OPEN。** [主稿][SPR] 与 [完整独审][REVIEW] 包含全部证明和适用范围。

## 1. 采用状态与职责

形成贡献者为 /root、/root/native_response_continuation。完整数学初冻之后，/root/protected_patterns_continuation 作为唯一无本批形成贡献的独立审阅者，实际核查全主稿、SPR1–33、Sections 1–10、所有未编号证明、限序、来源与三个校准，给出 **scoped PASS，零数学 R1**。两位形成作者随后均实际完整接收同一审票与 handoff，并接受全部范围；root 还实际完整接收写作作者回执。

本报告、来源账及采用范围由该唯一审阅者后续作纯文档整合，**增加零独立票**。总计仍为一张完整独审票，没有因作者接收、root 接收、来源读取、状态或导航更新而新增票。B43 主稿已作状态采用；root 已完整接收冻结报告、范围、整个文档 handoff，以及来源外层正文和所有原记录的确切组成，并作下述仅状态整合。B43 远端发布仍待实际提交，不预填完成。

| 对象 | 字节 / LF | Git blob | SHA256 |
|---|---:|---|---|
| 受审数学初冻及同字节镜像 | 35,077 / 377 | b4c97bc5fd9ea1f24647aa140dd712752bd235ad | 3ec71ff07a595bf8900014fa9a4ec180aa7a013c59dea17a26475f8934f70c36 |
| 当前采用主稿 | 35,563 / 377 | efab297d9a311f35c404aa830e2c81bc13b57b37 | b9f43d15ff6db0628542f5f834b510ae2b09d9a58caf3401fcbbb04fbfccf762 |
| 唯一完整独审 | 27,992 / 213 | 353852bb97a158fcb8d40a92ab95e147bf6f19d9 | 9d7c94af08451bb63d6cb896a372c1b3f402d5d1484963b058cf9ff7a51e3baf |
| 唯一独审 handoff | 19,266 / 373 | 6b871573ec4e5e83e52d2acea7e3a7b99dcd66b4 | 3a382bdb7c96b0b1d92ca6122b7ae16697ed4e89e72d1bb7463601a364ec96cb |

主稿只改变 LF 3、373、375 三段采用状态文字；逆替换精确还原受审初冻，其余数学字节完全一致。状态映射、独审与两份作者接收记录原文见 来源账，不以当前状态覆写早期记录里的历史 pending 字段。

## 2. 有限随机流先支付四标记不等式

在实际有限零场铁磁图上，以 \(w(n)=\prod_eK_e^{n_e}/n_e!\) 和 \(Z_0=W(\varnothing)>0\) 作流展开。固定总流后区分每个边副本，副本选择的二项系数恰好支付两份流的阶乘权重。每个支持分量含偶数个指定源点，等价于存在该边界的副本子集；与其中一个子集作对称差给空边界与指定边界之间的双射。主稿从这一步完整证明 switching，涵盖孤立点、零耦合、零源权重和重复标签。

四个互异标记的实际 empty/four-source 流对除以 \(Z_0^2\)，给一个非负有限质量，而非另行归一化的四源概率。四种标记分量划分中，两份交叉质量满足
\[
 \operatorname{Cov}_H(\sigma_x\sigma_y,\sigma_a\sigma_b)
 =m_{xa|yb}+m_{xb|ya}
 \ge |m_{xa|yb}-m_{xb|ya}|
 =|G_H(x,a)G_H(y,b)-G_H(x,b)G_H(y,a)|.
\]
重合标签全部另行处理，因此对非负源双和可逐项使用。协方差保留两份正质量之和，行列式只保留其差；这也说明该下界可能漏掉响应，不能据此声称普遍反向比较。[SPR1–9][SPR]

## 3. 每条路径的真实分母与逐次图

设 \(D=\mathcal O^c\)，\(H\) 为其原诱导图，保持 \(z=w1_D\)，其中 \(w\ge0\) 非零且可和。一条简单原 NN 路径的不同端点 \(a,b\) 在旧图，长度 \(\ell\ge2\)，内部点原本删除且源为零。只恢复该路径的物理边，精确求内部自旋之和给
\[
 2^{\ell-1}(\cosh\beta_c)^\ell(1+\tau\sigma_a\sigma_b),
 \qquad \tau=(\tanh\beta_c)^\ell.
\]
相对于旧保留自旋律的密度为 \((1+\tau\sigma_a\sigma_b)/(1+\tau G_H(a,b))\)，所以原固定源的真实方差增量是
\[
 \frac{\tau}{1+\tau G_H(a,b)}
 \operatorname{Cov}_H(M_z^2,\sigma_a\sigma_b)
 \ge \frac{\tau}{1+\tau G_H(a,b)}{\cal D}_H(z;a,b),
\]
其中
\[
 {\cal D}_H(z;a,b)
 =\sum_{x,y}z_xz_y
   |G_H(x,a)G_H(y,b)-G_H(x,b)G_H(y,a)|.
\]
绝对值须留在求和内部。有效边是原 \(\beta_c\) 物理图的精确边缘律；新内部点没有被补上源，也没有换温度或模型。其他新增邻边可随后通过 GKS 比较恢复。[SPR10–14][SPR]

有限有序路径列表要求原删除集内的内部点彼此不交，允许共用旧端点。第 \(j\) 步的 \(\tau_j\)、\(G_{H_{j-1}}\)、协方差及端点轮廓均属于此前恢复后的实际图。以这些逐步增量才能作望远镜和。主稿不假设行列式或 TV 随恢复单调，也不把固定初始图上的多条单路径下界直接相加。

固定有限路径和有限支持源先作自由体积极限，再用平方观测量的 \(2WT\) 与协方差、双和的 \(4WT\) 尾界恢复固定 \(\ell^1\) 源。每个实数 \(R\) 的原高斯源单独完成这些步骤，其后才讨论 \(R\to\infty\)；没有未经支付的体积与 \(R\) 对角限序。

## 4. 端点 TV、原无限分量与真实响应

令 \(F_a=\sum_xz_xG_H(x,a)\)、\(F_b=\sum_xz_xG_H(x,b)\)。若其乘积为零，相关证书项定义为零；正质量时定义 \(\pi_a(x)=z_xG_H(x,a)/F_a\) 和 \(\pi_b\)，得到精确式
\[
 {\cal D}_H
 =2F_aF_b\,\operatorname{TV}(\pi_a\otimes\pi_b,\pi_b\otimes\pi_a),
 \qquad
 v\le \operatorname{TV}(\pi_a\otimes\pi_b,\pi_b\otimes\pi_a)
       \le \min(1,2v),
 \quad v=\operatorname{TV}(\pi_a,\pi_b).
\]
这些是端点相关权重的归一化概率，不是原 native current 法则。逐条将 \(2F_aF_bv\) 代入真实分母，给列表预算 \({\cal T}_{\cal P}\)；行列式列表预算为 \({\cal E}_{\cal P}\)。同一列表上 \({\cal T}_{\cal P}\le{\cal E}_{\cal P}\le2{\cal T}_{\cal P}\)。[SPR15–20][SPR]

要求每条路径两端属于同一个**原始无限保留分量**，不同路径可属于不同的原无限分量。内部不交及省略额外邻边防止合并原分量；原有限分量的自由律不变。证书始终使用原 \(z\)，其恢复增量等于辅助源 \(w_\infty\) 的增量只是证明中的恒等式。取全部合格有限列表的可数 supremum 给 \(B_w,T_w\)，无需无限分量唯一性或达到 supremum 的可测最大列表。

自由相关函数的有限图极限、可和源求和和可数 supremum 保持可测；逐点 GKS 与非负源给
\[
 B_w\le K_H(w_\infty)\le K_H(z)
       \le V_w-G_H(z,z)\le V_w.
\]
这是 entrywise 比较，不是矩阵 Loewner 次序。supremum 留在实际障碍期望内部。ORM27 的原避免律、相关有限 trace 生成元与先积分再耗尽的响应接口，随后给报告开头的 \(2u/\gamma\) 误差桥；\(\gamma=k(0)\) 是探针核对角，不是 Ising 的 \(G\)。这一证明不输入 B41 定量结论或 B42 数学结论。[SPR21–23][SPR] [ORM27][ORM]

## 5. 局部尺度与三个校准

实际物理图度数至多六。条件自旋界给 \(|G_H(a,b)|\le\tanh(6\beta_c)\)，端点有序对因而给一个显式两边中心路径下界。令 \(t=\tanh\beta_c\)，对合格中心组成的非负局部预算 \(L_w\)，有
\[
 L_w\le B_w,\qquad
 \frac{E L_w}{V_w}
 \le\frac{2t^2}{1+t^2}\operatorname{sech}^2(6\beta_c)\frac{u}{\gamma}.
\]
这里只用合格中心必占据、原单点占据概率不超过 \(u/\gamma\)，以及 \(\sum_cw_{c-e}w_{c+e}\le\|w\|_2^2\le V_w\)。因此这个**指定局部下界**在 \(u=\alpha/R\) 下至多 \(O(R^{-1})\)；没有把 \(B_w,T_w\) 或真实响应上界为这个量。[SPR25–28][SPR]

| 校准 | 保留的对象 | 严格得到的结论及范围 |
|---|---|---|
| 十三点诱导 NN 图 | 原 \(\beta_c\)、三点旧链上的原高斯、两条长六恢复路径 | 两个固定旧图单路径响应之和严格大于它们的实际联合部分恢复响应；不能固定旧图相加。 |
| 正方形 | 原 NN 图和 \(\beta_c\)，但源明确为两个非端点的指定非高斯源 | 端点轮廓相同使行列式为零，协方差仍正；只排除任意非负源的普遍反向比较。 |
| 旧链附半无限射线 | 一个原无限保留分量、原高斯、完整诱导 NN 部分恢复 | 经有限树计算和固定源尾界，严格延续两条路径的非可加校准。 |

三例均为确定性几何。它们不被解释为 RI 的典型/正概率事件，不给完整全空间协方差损失的上界，也不否定正确的更新图望远镜证书。正方形例子不声称原高斯的行列式也为零。[SPR29–33][SPR]

## 6. 完整采用范围与尚未支付的目标

| 主稿范围 | 本批采用内容 |
|---|---|
| Scope、Sections 1–2、SPR1–9 | 原流权重、完整 labelled-copy switching、四标记质量与所有重合标签。 |
| Section 3、SPR10–14 | 精确路径积分、真实分母、固定原源与物理图比较。 |
| Section 4 全部未编号证明 | 固定路径自由体积、随后固定可和源、其后外层实 \(R\) 的限序和尾界。 |
| Sections 5–6、SPR15–20 | 端点 TV 精确式、退化项约定、逐步真实图及因子二比较。 |
| Section 7、SPR21–23 | 可测 samplewise supremum、原无限分量限定与 ORM 实际响应接口。 |
| SPR24 | 明确的未证充分条件及其蕴含方向，未采用其正性为事实。 |
| Section 8、SPR25–28 | 指定局部下界及仅对它的 \(O(u)\) 上界。 |
| Section 9、SPR29–33 | 三个校准各自的几何、源、限序和有限结论。 |
| Section 10 全部来源与限制 | 来源归属、角色和本批未证明事项，均属采用边界。 |

仍需证明：对原 \(w_R(x)=e^{-|x|^2/(2R^2)}\)、原 \(V_R=V_{w_R}\)，某个固定 \(\alpha>0\) 能使
\[
 \liminf_{\substack{R\to\infty\\R\ {\rm real}}}
 \frac{E T_{w_R}(\mathcal O^{\alpha/R})}{V_R}>0.
\]
这是 SPR24。\(T\le B\le2T\) 使它与 \(B\) 的正归一化 liminf 等价到常数因子；若成立，端点费趋零便给正累计保留响应。行列式可遗漏两份相等正质量，因此这里的充分条件未被声称必要。当前没有新的正宏观响应下界、Binder 余量、非高斯缩放场、固定纯幂缩放极限、OS 或莫比乌斯协变结论。

## 7. 实际接收、导航与原始记录

| 角色及实际动作 | 完成钟（UTC，2026-10-13） | 独立票增量 |
|---|---|---:|
| 唯一审阅者全文读回审票 213 LF | 00:13:12 | 该唯一审票共 1 票 |
| 唯一审阅者全文读回 handoff 373 LF | 00:15:35 | 0 |
| root 完整接收审票及 handoff | 00:22:12 | 0 |
| 写作作者完整接收审票及 handoff | 不晚于 00:25:15 | 0 |
| root 全文读回自身接收记录 92 LF | 00:25:20，据 root 交接 | 0 |
| 写作作者全文读回自身回执 147 LF | 不晚于 00:26:54，据作者交接 | 0 |
| root 完整接收写作作者回执 | 00:27:31，据状态映射及 root 交接 | 0 |
| root 读完状态/NAV 映射与全部新正文 | 00:29:12，据 root 交接 | 0 |
| 文档整合者完整读两回执、状态映射、publication42 收据 | 00:30:07 | 0 |
| 文档整合者完整读 NAV 映射 80 LF | 00:30:11 | 0 |
| 文档整合者读实际新增 NAV 和三个状态段 | 00:30:37 | 0 |

文档整合者于 00:31:08 核实：主稿三段逆替换精确还原初冻；ENTRY 和 open-estimate 的新增部分是一个 LF 分隔符加映射原串，README 删去新块并将第42批历史标题逆回原当前标题后，三份导航均精确回到 B42 基线。实际新增正文读取覆盖 ENTRY 872–881、README 7–30 及历史标题 31、open-estimate 5224–5308；单独 LF 分隔符也作了字节核对。没有声称重新全文读取三份旧导航。

来源账 保存九份必要记录的精确原串，各一次：初始 source、初冻、root 候选接收、唯一审票 handoff、root 审票接收、写作作者接收、主稿状态映射、NAV 映射、第42批发布回执。publication31 的完整原串已经包含在初始 source 内，不另复制；不递归复制上一批完整 source JSON。每份原文里的历史 pending 字段原样保留，由外层时间和已完成回执解释其后续状态。

第42批发布收据记载 commit b6461f3bd939e4c9b4202dd8ae6c327bfe9b40ef、commit 时间 00:13:11Z、root exact readback 00:13:12 UTC；文档整合者只实际接收该收据，没有重做这次远端审计，也不把 B42 作为 B43 数学前提。文档整合者已实际完整读回最终报告151 LF、范围93 LF和整个原始序列化来源291 LF。root 于00:43:32完整读取冻结报告及范围，于00:44:05完整读取文档 handoff343 LF、来源外层正文及全部九份原文串的元数据；九份原记录此前均已实际全文接收，本次逐字节核对组成相等。这不是 root 对整个102776字节原始序列化来源的新一次逐字阅读。精确冻结身份、阅读记录及仅状态整合的逆向记录见来源中的 root_documentation_reception；B43 远端发布仍待实际完成。

[SPR]: ../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/sequential-path-response-certificate.md
[REVIEW]: ../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/batch43-sequential-path-response-certificate-review.md
[ORM]: https://github.com/TheorySwampland/ising-model/blob/4903a290a54b0547c9d31fc6ddbceeede021ccf0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/obstacle-response-measure.md
