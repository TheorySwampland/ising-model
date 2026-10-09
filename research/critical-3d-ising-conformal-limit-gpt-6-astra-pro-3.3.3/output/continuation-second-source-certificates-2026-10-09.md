# CS 接续：第二源证书对数尾与当前接口边界

Ising 3.3.3；2026-10-09 UTC。原三维临界 Ising 非 Gaussian 共形标度极限目标仍 **OPEN**。本批新采用 [CS 主稿](../work/original-second-source-certificates-and-logarithmic-tails.md)与[完整非作者独审](../work/review-original-second-source-certificates-and-logarithmic-tails.md)。其他归档项是限定来源接入，不增加新证明或审稿票；各 unit 的结论只按实际假设、法则、证明与来源判断。

## 1. 本批新增：不依赖目标连接的第二源证书

保留原 proper \(Q\) 的四个有序物理标记、源 \((ab\triangle xy,\varnothing)\)、从 nominal \((ab,\varnothing)\) 开始的实际 NS 规则、两色分别记录的查询历史、CP 的真实单顶点附着核心，以及目标分离答案之前的原 stop。这里不是 MI 的独立 \(\pi_R^{\otimes2}\) 四流先验。

记 \(K_a,K_b\) 为原两流正支持并集在两原根处的完整分量，\(U=|K_a|+|K_b|\)，重合分量仍双计。对每个实际 reached prefix，其 CP 核心 \(B_k\) 上第二源 \(A_{2,k}\) 不带目标 shift。CS6 用这条实际第二流的有限分量奇偶性证明
\[
d_{2,k}\le |(K_a\cup K_b)\cap B_k|\le U,
\]
其中 \(d_{2,k}\) 是只由查询前 \(B_k,A_{2,k}\) 确定、固定枚举打破平局的最短有限 T-join 长度。实际未读流只用于证明存在及长度上界，不被暴露为算法证书；这个证明无需未来目标连接事件。

令 \(t=\tanh\beta_c\)、\(a_t=\log(1/t)\)，
\[
g_{2,k}=g_{B_k}(A_{2,k}),\quad
\kappa^*_{0,k}=t^{d_{2,k}}/g_{2,k},\quad
h_{0,k}=\log(1/\kappa^*_{0,k}),\quad
v_{2,k}=\log(1/g_{2,k}).
\]
原 GKS 输入保证两个损失非负，CS8 得到精确和式
\[
h_{0,k}+v_{2,k}=a_t d_{2,k}\le a_t U.
\]
最短证书的星号不能删去；任意添加循环的非最短证书不享有该结论。

对任意原可预测 \(0\le d_k\le1\)，原查询时钟给
\[
E_Q\sum_{k<T}w(z_k)d_k
 1_{\{h_{0,k}+v_{2,k}>a_t n\}}
\le \Delta_{\rm deg}E_Q[M_w1_{\{U>n\}}].
\]
这里同一个原 \(U,M_w\) 控制整条实际历史，没有把未来分量事件当作新查询旗标。采用 RM 的旧二阶矩和尺度尾，在真实无限临界模型的全部足够大实 \(R\)、\(n=L\lambda_R\)、\(L\ge16\) 下，
\[
\frac1{\lambda_R}E_{Q_R}\sum_{k<T}w_R(z_k)d_k
1_{\{h_{0,k}+v_{2,k}>a_tL\lambda_R\}}
\le
\Delta_{\rm deg}\sqrt{\frac{60}{c_R}}
\sqrt{\min\!\left\{1,\frac{2\delta_R+C_*L^{-1/2}}{c_R}\right\}}.
\]
\(\delta_R=(3-c_R)/2\)；RM/LG 的另一记号等于 \(2\delta_R\)。在实际已经给定的同一 \(\delta_R\to0\) 家族上，先取尺度 limsup 再令 \(L\to\infty\)，支付的是这个 \(\lambda_R\) 尺度的对数损失尾。

## 2. 不能由该尾界取消的费用

在旧 SC 的同一 likelihood/covariance 旗标下，\(\gamma_k\ge\eta\kappa^*_{0,k}\)，故 CS 控制 \(\gamma_k<\eta e^{-a_tL\lambda_R}\) 的原带权 occupation。固定 \(\varepsilon>0\) 对应的 \(n=\log(\eta/\varepsilon)/a_t\) 却是常数量级，未落入已付的 \(L\lambda_R\) 尾。因此尚无固定阈值坏证书区域消失、正逆幂可积性、原 unweighted occupation 或 native 奇响应正幅度。

与旧 SC/RSO 直接拼接只能得到 CS13
\[
\mathcal O(m)\le
 \eta^{-1}t^{-n}\mathcal R(m)+\mathcal R(n),
\qquad
\mathcal R(n)=\Delta_{\rm deg}E_Q[M_w1_{\{U>n\}}].
\]
让第二项进入已付尺度会在第一项引入指数损失；现有幂尾和 deficit 余项没有支付该损失。它表示这个上界不能闭合，不表示实际费用发散。第一源仍有原目标连接障碍；本批也没有比较 proper \(Q\) 与 MI 的四独立流，更没有支付其 \(\Gamma_R\)。

## 3. 同批只读来源接入：保留已有付款，避免扩大

| 接入 | 实际新读取范围及本批地位 | 对当前缺口的约束 |
|---|---|---|
| [peer 3.3.4 B36 / peer 3.3.5 B33 / peer 3.3.7 B008](../input/second-source-certificates/peer-frontier/intake.md) | Transport 全读 B36 主稿/全审及报告、来源记录；B33 仅完整报告，B008 仅所列报告段；0 新票 | SC 只比较两流 union support 的非负 increasing 函数，保留源正规化和奇边关闭后的 \(t^2\) 装饰损失。固定好证书区域已付；低 \(\gamma\) 区域仍需 CS 之后的新输入。另两 unit 的未读新证明不被采用或否定。 |
| [own117 TGT/SEP](../input/second-source-certificates/own117/intake.md) | NI 已完整接收四份主审及限定祖先；root 本批全读接入稿，未宣称重审四份证明；0 新票 | TGT 的完整 Gaussian 双槽尾 \(r_{\Lambda_n}\le36e^{-n^2/R^2}\) 支付指定 cube 窗口；后验完整目标仍保持原 SQ 与同一 collapse 家族。SEP 支付实际剩余自由图的源权×势 occupation，平方势仍有 \(\lambda_R\) 损失，不能换成初始势或 current 条件自旋势。 |
| [own120 paid posterior / native 边界](../input/second-source-certificates/own120/intake.md) | NI 完整接收报告、卡片和纠正/来源 metadata；34 项 cited blob 仅做身份匹配，正文未新读；root 全读接入稿；0 新票 | 已有 full posterior 下界的来源纠正必须保留；它不等于绝对 \(J_3\) 或原 native 幅度。原偶目标 Brownian terminal-energy 尾和原 native 奇目标继续区分。 |
| [own121 MDS](../input/second-source-certificates/own121/intake.md) | NI 全读固定 SHA 的主稿242LF、全审84LF、报告84LF；root 全读55LF接入稿；本次未继承 DS/WM/BW/CF/AS 祖先阅读；0 新票 | 确定性向下耦合改变下，场与真实有限自旋记录的联合比较必须付交叉 deficit。纯幂和 M0 是前提；原 stress 绝对总和及有符号 Ward/SCT 抵消仍未付。 |

Own120 的纠正卡明确归功于 CV/PF/PM/PFT 的已有路线：在原完整 Gaussian 源、同一真实 Gaussian 观察记录、\(0<t<1\) 下，记录
\[
Q_4(t)\ge
\frac{(1-t)^5}{(1+t)^3+2t^3}J_3(R).
\]
本批按其原来源范围接收这一纠正，不再笼统宣称该下界方向缺失，也不将卡片变成另一份新定理独审。该系数不依赖 \(R\)，但并未给出 \(J_3(R)\) 的绝对正下界或将其识别为 \(J_{\mathrm{nat},G}\)。

同一接入卡区分了确定 near-complete 窗口 \(r_I\to0\) 的原偶目标 Brownian innovation-energy 尾，与原 native 随机集 \(S\) 的 \(E_{\rm na}[1-r(S)]\le2\delta-\delta^2\)。在假设的 collapse 家族上后者使 \(r(S)\) 靠近一，不能代入要求 \(r_I\) 靠近零的尾估计。未经读取的 P43/QS 等证明在本批仍是报告级定位。

[Own117 执行措辞附页](../input/second-source-certificates/own117-execution-correction/execution-wording.md)澄清确实使用 shell、所有 Python 经 uv，原 50 件包不改；不是数学修订。Own121 并发来源中的同名 /root、作者或审者不自动映射为本线程身份。

## 4. 证明贡献、完整独审与原件

Transport 是 CS 唯一新作者；root 仅给出研究问题、协调和采用，0 新证明贡献。NI 在接收候选前先冻 22 件独立旧准备，完整重建 CS1–13、主稿全部 153 LF 及十项请求；99 LF 审稿 PASS、必改 0。NI 的 RM/CP 作者身份、Transport 的 OQ 作者及旧来源读取身份都保留；原作者“reviewed RM”的不精确旧措辞有单独冻结澄清，RM 真正非作者审者为 foundation，不增加祖先票。

Root 本批完整接收 CS 主稿153+全审99 LF，以及 own117 110、其附页4、own120 82、peer 接入93、own121 55 LF，共 **596 LF**。这不包括那些接入者已读但 root 未新读的底层证明，也不继承 primary 阅读数量。新完整独审票只有 CS 一票；数学程序、收到 helper 执行及重放均为0。

7 个 native 冻结包共163件全部逐对象核验保留，主稿和全审另有2个 canonical 原串副本。旧脚本仅作为未执行的来源对象归档。没有转载整篇外部 primary 返回，也没有编辑其他 unit。

## 5. 实际并发基线及发布程序

本批准备实际 main 为 `5a056161436b238ea1ed3c6f3983a4d1a839e4fb`，真 commit.tree 为 `eacb0e80901bdf801f7f09535f3e98d767f29124`，2026-10-09 10:56:35 UTC，共11,712个叶对象，相对刚完成固定提交全文回读的 MI 无变化。三份 current navigation 均按固定 ref 取得。实际 root/research/变化子树闭包只复用 SHA/type/mode 完全相同的既有子树，不宣称新整仓 recursive GET。

[上一 MI 实际回执](../input/second-source-certificates/finite-source-meeting-publication-receipt.json)已在本批导航改动前归档。计划174件：171个新路径，三份导航纯插入；旧同 unit 与所有其他 unit 未声明叶对象必须保持 mode/type/blob 原样。旧后台仍有 batch121 等实际并发成果，全停和未发布工作未知。提交须再次 fresh parent/基线检查、非 force expected-SHA CAS、整树验证和固定提交全文回读；准备报告不预报成功。

[来源审计](../input/second-source-certificates-source-audit.md)、[完整清单](../input/second-source-certificates-source-manifest.json)、[原件索引](../input/second-source-certificates/README.md)。下一步接入 DV/EH 与 LM 已审结果，并沿真实法则研究尚未支付的宏观幅度和比较费用。固定纯幂、全实网格的唯一非 Gaussian 共形场目标仍待解决。
