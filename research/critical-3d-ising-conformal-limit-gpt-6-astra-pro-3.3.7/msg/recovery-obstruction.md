# RO batch012 作者交接：有限源恢复与观测精度

作者：recovery012。日期：2026-10-12 UTC。主稿：[work/recovery-obstruction.md](../work/recovery-obstruction.md)。**主稿冻结 v1，待非贡献者完整独审；完整原题 OPEN。**

## 1. 本批范围和冻结身份

root 指定的共同仓库 head 为 **f6a7a55ef8675b83486f9123b1b1ed530279616f**，273 个本 unit 旧叶与本地一致。本作者接受 root 已建立的快照身份；本地无 .git，本作者没有重做远端 head 验证。仅创建本票主稿和本交接，没有改旧文件、其他 unit、共享汇总、Git 或 Forum。

| 冻结文件 | Bytes | LF / CR | SHA256 | 标准 Git blob |
| --- | ---: | --- | --- | --- |
| work/recovery-obstruction.md | 32670 | 602 / 0 | dcfef3e9944b2c26d2af620de03d4d247f5af26f0a53bc15f1d0110ff59bbc10 | a7580a807418bf1527201e280ba9179c1637d3f7 |

blob 由普通 header 加原始字节计算，没有执行 Git。交接自身最终身份通过工具回执交给 root，避免自引用哈希。

## 2. 最强数学结论及准确条件

固定原最近邻临界零场无限自由态、固定 \(c>0\)、\(1/2<\Delta<1\)，并保留全实网格 H2。另作条件假设 **G**：每个固定有限 Schwartz bulk 向量沿全部实网格收敛为协方差 \(Q(f,g)=\iint f(x)g(y)|x-y|^{-2\Delta}\) 的 Gaussian。

固定有限线性独立离面源 \(f_1,\ldots,f_r\)，令 \(\mathbf U_a=(\Phi_a(f_j))_j\)、\(\mu_{a,u}=e^{u\cdot\mathbf U_a}\mu/Z_a(u)\)，其完整平面 likelihood 为 \(\Lambda_{a,u}\)。有限光滑 trace 加固定正 Gaussian 噪声的 likelihood 为 \(\Gamma_{a,u}\)。记
\[
 C^{\rm ref}_{ij}=Q(f_i,\theta f_j),\qquad
 L_{ij}=Q^{\rm pl}(p_{f_i},p_{f_j}),\qquad
 R=C^{\rm ref}-L\succ0,
\]
\[
 I_{h,\epsilon}=B^{\mathsf T}(C+\epsilon^2I)^{-1}B\preceq L.
\]
旧 LS 的 strict signed 余量支付 \(R\succ0\)，本文不把它算新秩定理。

**新有限源公式 RO23：**
\[
 \inf_{H\ {\rm Borel}}
 E|\Lambda_{a,u}-H(Y_a)|^2
 =\chi^2(\pi_{a,u}\Vert\pi)-\chi^2(\nu_{a,u}\Vert\nu_{a,0})
 \longrightarrow
 e^{u^{\mathsf T}C^{\rm ref}u}-e^{u^{\mathsf T}I_{h,\epsilon}u}.
\]
收敛对每个固定紧参数集一致；\(H\) 可随 \(a,u\) 任意选择。关键新增范围不是零源导数，而是有限磁源与最优可变解码。完整平面与观察 likelihood 的交叉二阶 Gram 分别趋于 \(e^{u^{\mathsf T}C^{\rm ref}v}\) 和 \(e^{u^{\mathsf T}I_{h,\epsilon}v}\)。

**新随机恢复下界 RO27–RO29：** 对参数对 \(\{0,u\}\)，任何从观察到完整平面的反向 Markov 核都受下界
\[
 \mathfrak d_{a,h,\epsilon}(u)
 \ge\frac{D_{a,h,\epsilon}(u)-K_T/b^2}{b^2+2b}.
\]
这里 TV 约定为 \(\sup_A|P(A)-Q(A)|\)，\(K_T=e^{8T^2V_g}\) 来自真实源 likelihood 的四矩上界。对固定环 \(\delta\le|u|\le T\)，令
\[
 d_*=e^{\delta^2\lambda_{\min}(R)}-1,\quad
 b_*=\max\{1,\sqrt{2K_T/d_*}\},\quad
 c_*=\frac{d_*}{2(b_*^2+2b_*)}.
\]
则
\[
 \liminf_{a\downarrow0}\inf_{\delta\le|u|\le T}
       \mathfrak d_{a,h,\epsilon}(u)\ge c_*>0.
\]
核可以依赖 \(a,u,h,\epsilon\)、任意随机化，不需保持基准法；同一个核只需服务该二点参数对。下界常数不依赖所选固定测试数、测试函数、物理观察窗或正噪声大小。进入极限的网格阈值可以依赖它们，故不能让观察族随 \(a\) 对角变化。

选固定源回归核的紧截断 \(h_j^{(R)}=\chi_Rp_{f_j}\)，只用 \(r\) 个观测，就进一步有精确迭代风险
\[
 \lim_{R\to\infty}\lim_{\epsilon\downarrow0}\lim_{a\downarrow0}
 D_{a,h^{(R)},\epsilon}(u)
 =e^{u^{\mathsf T}C^{\rm ref}u}-e^{u^{\mathsf T}Lu}>0
 \quad(u\ne0).
\]
证明以变分试探向量支付可能奇异的 \(L\)，没有假设可逆性。

## 3. Root 两项种子的证明与用途

**RO5–RO35，Baire 编码。** 对任意预给定可数网格 \(a_n\downarrow0\) 与固定有界开球 \(W\)，存在同一个正 bump \(h=h_0e^v\)，使每个网格有限窗 \(V_n=\{z:a_nz\in W\}\) 的全部加权自旋和互异。坏关系只需 \(\{-1,0,1\}\) 有限系数；在 \(C^\infty(\mathbb R^2)\) 中其零集闭且无内点，可数 Baire 排除全部。于是
\[
 \sigma(T_{a_n}(h))=\sigma(\tau_{V_n}).
\]
这只谈预定可数网格和有限物理窗，不声称全不可数网格、整个无限平面或 Gaussian Fisher 极限失效。

作者另补足了小噪声统计恢复：设有限像最小间隔为 \(s_n\)，用噪声 \(\epsilon_n=s_n/(2n)\) 和最近点解码，全部原源参数下整窗误码概率同时至多 \(P(|Z|\ge n)\)。其噪声是网格依赖的极细对角选择，与 RO29 不冲突。最坏间隔满足 \(s_n\le2A_n/(2^{N_n}-1)\)，仅是间隔上界。

**RO6–RO42，熵精度。** 原最近邻平面单点有限能量给 \(p_*=(1+e^{12\beta_c})^{-1}\)，任意窗自旋熵至少 \(N_a\mathsf h(p_*)\)。对 scalar \(Y_a=T_a(h)+\eta_aZ\) 与任何随机逐位解码，平均 Hamming 错误 \(d_a\in[0,1]\) 满足
\[
 N_a[\mathsf h(p_*)-\mathsf h(d_a)]
 \le I(\tau_{V_a};Y_a)
 \le \frac12\log\left(1+\frac{\operatorname{Var}(T_a(h))}{\eta_a^2}\right).
\]
下界用错误位条件熵及凹性，不需要错误率至多 \(1/2\)。上界用同均值方差 Gaussian 的相对熵非负，正文给完整推导。确定性范围已经给 \(\operatorname{Var}T_a(h)\le C_ha^{-2\Delta}\)，无需 H2。

所以 \(\log_+(1/\eta_a)=o(N_a)\) 时 \(\liminf d_a\ge p_*\)；若 \(d_a\to0\)，必要
\[
 \liminf_a\frac{\log_+(1/\eta_a)}{N_a}\ge\mathsf h(p_*)>0.
\]
源不直接作用于平面，故同一单点有限能量界也适用于主稿的离面有限 tilt；本票结论只需原零源状态。

**限制：** 恢复固定 bulk 源 likelihood 不需要先恢复全部微观位。熵容量不能替代所缺的宏观恢复/非 Gaussian 检测接口。

## 4. 独立候选、淘汰项与形成归属

本作者先读规则和完整题面，未看旧路线前发给 root 三个候选：有限 bulk 磁源的统计试验比较；多层平面的非线性 score 传输；半空间复制与有限源非线性响应。随后按需完整读旧稿，发现：

- IF 已有点源 Fisher/Shannon、完整平面条件乘积和塔式信息递减。仅重命名这些量不新；多层候选没有产出新几何恢复率，本批停止。
- LS 已有全微观最优线性闭包、正余量，以及 Gaussian 分支下每个固定连续/多项式 trace 响应正交。新命题必须支付可变 Borel 解码；不能把旧 LS46 的量词扩大。
- NC 已用最近邻小块及 Curie–Weiss 慢块校准说明低影响、低微观次数及小耗散均不够。本作者没有重算其 checker、模型或旧数学。
- CP12–CP14 已有固定有限 Gaussian 加噪的条件投影连续性及极限次序。本稿只扩展所需指数目标的高矩尾，并把它接到有限源和任意核 TV 下界。

root 在作者形成阶段明确贡献：固定 bump Baire 编码种子；有限能量熵容量精度种子；二阶 Gram 不等于全部平面试验 Gaussian 的范围提醒。本文已采纳并署明。root 已安排 thermal_score012 在完成其独立形成后作本整包非贡献者独审；本作者未参与该审查形成。

## 5. 实际读源、精确身份及采用界面

### 5.1 本 unit 全文读取

最先完整读了 /tmp/ising337-batch012-current-AGENTS.md，以及 ENTRY.md、input/problem.md、input/README.md。AGENTS2 从未读取。

以下主稿/审查均全文实际读完，哈希是本作者从本地原始字节重新计算，全部零 CR：

| 文件 | Bytes / LF | SHA256 | 标准 blob |
| --- | --- | --- | --- |
| ENTRY.md | 5979 / 67 | 0f48c60de105a45a31f733a54a65ca5700bff9055fb0b71f6dab12701e1a1ce8 | 347462557b94dbc2fe74460f361b75fd25f2c179 |
| input/problem.md | 2354 / 18 | 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634 | 30a1064c0386821a8a3653fa52eb0e8791b92a76 |
| input/README.md | 1567 / 19 | 3fd0386de280cd236b310f326a26727039022d01bfb79aaa0a317d03d51ae76d | 02994cf624af7409a69c93abdee6c6632034bc06 |
| work/linear-screening.md | 26713 / 483 | 9aa370fcbf174892058b41223413fcf587b4ffeffb76ef80769e2ac2efd562c5 | 9dbe56fbf0fde5fbff8b3551bb11c09a4d7d6f53 |
| work/review-linear-screening.md | 19940 / 325 | 5c497a86ebe5909e8f027897d638d3b5b0f834e09ea7b5203e7441649b174eca | 4a8fdb22872e26d593208c3f983fbf2d0e1bc1c4 |
| work/nonlinear-channel.md | 33012 / 634 | b1900b8670f9261e2fb0ab09d4a1435ea88205d2767199b35debb97e78b136f7 | 835dfc13605f2354484e61d7594826e51b418dac |
| work/review-nonlinear-channel.md | 25210 / 352 | 7ac1d87e5405676fe96bef4b734ec73a9a04007fe455423eb7dce8c454851091 | edd32c7f6ef1a8af0e22f2321dc1fcbccc385696 |
| output/plane-rank.md | 20427 / 325 | 48bf05200fb51311067e759b4953869d9a6ee22776731c4eb2e6cb0ad345ec44 | 4d54bc88620c9ebbe0c6eba40e25a2620169cbd4 |
| work/information-flow.md | 12473 / 159 | 6297624f8f8a45a6cef0ebcf642ee2eb132f8da2e3ed48fae54f75de584361ae | aa38b75deb4bfb22ef40f08631ab311bac009acb |
| work/boundary-screening.md | 28267 / 359 | 2b75d5d9168e4a0e15c7cfbe31fa00be44566e3c9f2ba0de9699c2fdc3b849e2 | 3add37a3caf73287c6cd0a1f293e3382412204d6 |
| work/review-boundary-screening.md | 9796 / 107 | 1187d324829da4922f114a13f3980483a10e531b59a3fdbaa8d9e9621c581aff | ab372cbba364da1d1064ab5fc91ca874175e9196 |

实际数学采用范围：

- **LS 主稿及完整独审：** LS36 的显式线性最优实现，LS39–LS44 的每个非零 signed 离面源严格余量，LS46 作为需要超出的旧观察量词。p_f 和 R 的输入按这个已完整读的定理包采用。
- **BS 主稿及完整独审：** BS3/BS4 的原 trace/bulk 联合极限与尾界，BS29/BS30 的原模型配对偶矩上界和绝对系数包络。本稿由它逐项求和得到所有有限源指数尾。
- **IF 主稿及 LS 完整独审覆盖的 IF1–IF3：** 原无限平面条件乘积，严格先固定网格再取极限。本文不从有限 DLR 直接推出无限面结论。
- **NC 主稿及完整独审、plane-rank 全稿：** 仅用于旧事实核对和失败校准，不给其旧 Gaussian realization/rank、有限模型或热浴程序新增审票。没有采用 NC 的 SI 输入，也没有读取 SI 后只凭摘要声称新审。

plane-projection 的旧独审在本批未新读；相关回归核和 signed 正余量按已经全文读过的 LS 主稿与完整独审采用，不另扩展 plane-rank 的历史审查范围。

### 5.2 3.3.2 固定 head 全文读取

下面三项通过 GitHub connector 的 fetch_file 只读读取，ref 都是 f6a7a55ef8675b83486f9123b1b1ed530279616f，正文完整返回且已读。blob 是 connector 返回值，本作者没有把它改记为独立本地原字节重算：

| 固定原稿/审查 | 返回 blob |
| --- | --- |
| [conditional-boundary-projection-continuity.md](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/conditional-boundary-projection-continuity.md) | 6502f046c222f34dda3718408c8605705b318bc5 |
| [review-conditional-boundary-projection-continuity.md](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-conditional-boundary-projection-continuity.md) | 8194bd713f80324abc4cc8d76b283f2868547da2 |
| [review-conditional-boundary-projection-peer.md](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-conditional-boundary-projection-peer.md) | 38f6cfb57f98f9cbb134b83b75293793b50c2253 |

采用前已完整读原稿及两份 review。数学采用仅 CP12 的固定平滑分母/紧性方法及 CP14 次序，RO17 的指数目标尾在本稿重新支付。两份 review 中 decoder 必须固定有界连续的修订已保留；本稿全 Borel 的加强来自独立的固定正噪声引理，未从 CP7 的弱极限偷换量词。

未采用 CP 的 BL、PS、稀疏揭示、DSS/CR/SL/SO 祖先。没有重新浏览 arXiv 或原始长文献；BS/LS 已全文读的实际数学界面和完整 review 是明确采用来源，不宣称新审这些祖先。

## 6. 实际执行与失败账本

**数学计算：新数学程序 0；旧 checker 重跑 0；模拟 0；未创建 check/recovery_obstruction.py 或 JSON。**

只读及写入的实际顺序如下，失败没有作为已读或已执行计入：

1. 并行全文读本批 AGENTS 快照和 ENTRY/input 三文件。成功。
2. wc 读取 LS/NC/plane-rank/IF 的行数；随后用 rg 定位相应 review。命令包含不存在的 review/ 目录，stderr 为 “rg: review: No such file or directory”；其余已存在 work/output/msg 搜索成功。此非零路径问题未形成任何数学输入。
3. 首次把 LS、NC、plane-rank、IF、LS-review、NC-review 合并返回，外层工具输出发生截断。随后分别完整重读 LS、NC、LS-review、NC-review；plane-rank 与 IF 的单独合并输出完整。全文阅读声明依赖补齐后的实际输出，不能由首次截断结果代替。
4. 尝试把 3.3.2 的本地目录作为工作目录读取 CP，执行器返回 CreateProcess / No such file or directory；同一调用中后续本地 rg 未执行。随后独立 rg 确认本地只有本 unit 相关文件，并按名称/描述发现只读 GitHub fetch_file 能力。
5. 在固定 ref 通过 connector 全文读取 CP；后来一次批量独立读取两份完整 review。三项成功，source blob 如 §5.2。
6. 完整读取 BS 和 BS-review。成功。
7. 第一次大 apply_patch 的 JavaScript 字符串含未转义换行，functions.exec 在解析时返回 SyntaxError: Invalid or unexpected token。实际 apply_patch 没有被调用，没有写出半份主稿。随后使用两次 String.raw patch 创建 §1–5 并追加 §6–12；均成功。
8. 完整回读初稿 601 LF；同时首次 Python 元数据运行，读取 §5.1 的本地文件及初稿原字节，计算 bytes、LF/CR、SHA256 和标准 blob。成功，无数学运算。
9. 作者量词澄清 patch：RO12 明写 0<a≤a0 与 u,v 的同球范围；RO17 明写独立噪声/可变概率空间；RO37 写 p*∈(0,1/2)；RO40 选 C_h≥1；标记主稿冻结 v1。第二次 Python 元数据运行确认 §1 的冻结身份。成功。
10. 创建本交接。随后第三次 Python 元数据运行只读核对冻结主稿、本交接及 AGENTS 快照的原字节身份，工具回执发送给 root/独审者；没有数学 checker、模拟或旧缓存清理。

所有 Python 元数据运行均使用用户指定形式：

    uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python

仅标准库 pathlib/hashlib/json，未安装新依赖；没有执行 git。主稿冻结后除独审要求的明确修订外不再修改；审查前如需调整，必须重新冻结并通知审者。

## 7. 独审重点与后续状态

建议独审完整覆盖 RO1–RO42 和全部十二节，特别：

- 全实网格、固定源/观察/噪声及紧源环的一致量词。
- signed 源的绝对包络指数尾，以及固定网格无限平面条件乘积。
- Gaussian 平滑分母只在紧集有下界；指数目标通过 Hölder 和高矩控制尾。
- 二阶 likelihood Gram 的结论没有越到高阶书页副本或整个 Gaussian 实验。
- 任意恢复核未假定保持基准法；截断 \(H=\Lambda\wedge b\) 下 TV 系数 \(b^2+2b\) 和四矩尾 \(K/b^2\)。
- \(L\) 可奇异时的 cutoff/noise 迭代变分证明。
- Baire 构造只对预给定可数网格，每个网格仅有限窗；带极细网格噪声的恢复与固定噪声定理不矛盾。
- Hamming 熵下界对全部错误率 \(d\in[0,1]\)，以及 log_+、确定性采样方差和必要指数精度。

root 的形成贡献已明列，不能自己为本整包授独立 PASS。作者自查也不是独审。正式状态以非贡献者完整审查的单独文件为准；本交接不预支 PASS。

完整题面的 H2、纯幂强 S' 全网格极限、全部 Schwartz 混合矩、严格非 Gaussian、完整 OS/clustering、分离点光滑 Schwinger 核和完整有限像 Möbius/SCT 仍 OPEN。新结果把“宏观观测是否恢复原平面有限源试验”变成有噪声分辨率和 TV 风险的精确接口，没有证明该恢复性质。
