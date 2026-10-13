# ROT-author-v1：完整重复观测标签扇区的 root 范围采用

Ising **3.3.9**，2026-10-13 UTC。数学作者 /root/repeated_sector_bounds，唯一完整非作者、非盲审者 /root/overlap_subdivision_review，采用者 /root（Lacia）。**采用全部ROT1–20、未编号证明/来源/边界、整个freeze及实际作者接收；root增加0票。** 本链仍1张完整票，0必改、0blocker、0候选patch。

## 1. 对象及本人实际全文阅读

对象均在 /workspace/scratch/8adc72944d9b/，stem repeated-observation-tensor-actual-payment；共同0CR、0NUL、finalLF。

| 对象 | B / LF | Git blob |
|---|---:|---|
| .md | 15008 / 360 | 26717f3de23425e62dcc073156bea88b6cf8f9d4 |
| -author-freeze.json | 18675 / 410 | ed872944bb07bc9bf9b38a252e4f9c9f4828b806 |
| -full-review.md | 19356 / 223 | e88e5f8e3771aa78e5fe66c0a3d4a229e7a37acc |
| -review-delivery.json | 20990 / 114 | b3cc6cb98124f8103576215e822ac3678869f458 |
| -author-acceptance.md | 9466 / 74 | a936d78068c0ef4b71cfd8a659eb88c7f08db25e |

本人03:49:03.775696 UTC先核前四件（4b8f65，batch42-ngl-rot-root-initial-identities.json），再全文读取主稿360（59644c）、freeze410（95a432）、author-final44（e15916）、审票1–120/121–223（788723 /510d72）、delivery114（47f065）。作者接受正式交付后，本人03:58:58.328495 UTC先核接受及其finalguard（8a7d92），再全文读取接受74及guard51（79b4af）。五核心总1181 LF，加两守卫95 LF为1276 LF，均实际完整读毕；author-final44不是第一次四件身份清单中的对象，后续全绑定守卫才统一再核。

实际作者独立亲核最终票后完整读review223（66e645）和delivery114（6405b9），再全文自读接受74（21b565）；03:51:34.756074 UTC末核69旧描述符、36旧路径加接受共37路径、10嵌入hash0差异。接收finalguard51已由作者自读78fbd6。这是作者实际接收，不是root代签。作者和审者的阅读各自记录，不继承为本人来源阅读。

写本采用前，本人04:00:12.492848 UTC（e81b0f）核76描述符、38路径0差异，见batch42-rot-root-preadoption-guard.json。389 LF行政清单解析不冒称所有源正文新全文读。

## 2. 实际采用的原tensor结论

原完整source X、所有原观察坐标、完整rho<=1、source-plus-vacuum、Q/Pi、一次g和全T0保留。Tk,ij是原负四cumulant在三个observation labels上的对称tensor。所估的是这些标签至少两个相同的全部条目，绝不是只选source endpoint等于root。零率坐标/无源正边块先按raw tensor零值处理，再置换标签，不在f_k=0处除法。

二值恒等式s_k²=q_k给准确重复行
\[
\frac{T_{k,kj}}{2f_k}
=a_k\{\operatorname{Cov}(s_k,s_j)-2m_k\widehat d_{k,j}\}.
\]
根必在原分量内，初始根行等于完整A的根行。实际posterior mean为有界martingale，entrywise DSS协方差比较给E m_k²<=t||A_{k\cdot}||²；原全实score界给a_k²||dhat_k||²<=rho/(2e)。向量L2 Minkowski，无独立性前提，因而
\[
\left(E\left\|\frac{T_{k,k\cdot}}{2f_k}\right\|^2\right)^{1/2}
\le(1+\sqrt{2\rho t/e})\|A_{k\cdot}\|.
\]

设beta_k=4f_k²/T0，eta0=sum beta_k||A_{k\cdot}||²。它满足0<eta0<=1，但beta不是概率权。完整有序重复扇区的包含排除恰为E_rep=3A_rep-2D_diag：恰两标签相同的三个placement各一次，三者全同只计一次。故每个有限t,T>=0，
\[
\mathcal E_{\rm rep}(t)\le3\eta_0(1+\sqrt{2\rho t/e})^2,
\]
\[
\int_0^T\mathcal E_{\rm rep}(t)\,dt
\le3\eta_0[T+\tfrac43\sqrt{2\rho/e}T^{3/2}+(\rho/e)T^2].
\]
初值仍准确为3eta0-2D_diag(0)<=1。未证明原临界eta0趋零，亦未证明该扇区占完整能量的非消失比例。

entry mask P_rep,k保留根行、根列及对角，是矩阵条目空间的正交mask，不是顶点投影或初始谱投影。原Pi下的S/g内积，以及TCI endpoint扩展中的ZZ、ZY、YZ、YY四项和全部source onsite、原共同输出p^-3均保留；上界支付它们相加的真实扇区，不给每一项绝对值或固定pair kernel加上未证界。完整HS能量=重复标签+三个标签全异，两部分均为非负条目平方和；后者仍未付。

## 3. 原临界适用范围、来源与角色

同一原临界最近邻零场模型、原全正Gaussian w_R、原无限lambda_R及q=w_R/lambda_R，在每个有限自由诱导立方图满足完整适配及rho<=1，所有实R>=1常数共同。未截微小率、未换有限盒lambda、未用有限盒平移不变性。这只是有限模型统一界，未另造无限Pi/观察tensor极限或交换时间、体积、尺度。

Root自己已有RP原法全266阅读（batch41的1–165 e38698及本次166–266 f39e0d）；本次RNI68–222 4df6ce、前批285–375 e53091准确为部分新读，旧全链采用保留。TCI旧batch39五件完整2203LF已闭合，batch41新读主稿450–631 ee0fbe/561c5f；MOP旧闭环不被当成ROT必需定理。官方DSS v3 https://arxiv.org/html/2107.09243v3 的root直接窄读仍为turn262view0/1上述有限setup、corollary及短推导，不冒称完整Theorem1.1归纳证明。

审者本轮RP全266、RNI接受105、MOP接受68，以及RNI/TCI/GM的部分新读、官方DSS的其本人窄读，属于其真实审查记录，不转记成root阅读。经典二值cumulant、martingale、Minkowski及计数保留来源；新增的是原完整规范下的组合支付，不宣称全球优先。

审者指定在作者完整freeze之后；其首次ROT正文读取又在自身NGL完整冻结之后。双方的ROT/NGL票均对已冻结候选完成，并各自先交出自己所审完整票，才首次打开自己候选的最终票。交叉旧角色非盲且披露，没有形成证明交换、预读形成票或修补共同写作。后到distinct-label便笺只有0增量历史，不回填本稿。本人root范围采用亦不产生第二票。

## 4. 保留缺口与保存

三个标签全异、一般实际M1、完整TCI/MC/RNI/RSM signed累计费用、无限法通过及正第四幅度均OPEN。原固定纯幂、全部实mesh/Schwartz、唯一非Gaussian场、OS/clustering、分离核正则及完整有限像Möbius/SCT不由此得到。

只新写本采用并稍后实际全文读回和最终身份核验；不改旧冻结对象、源、其他unit/shared，不预签发布。仅手工解析和自写uv文本/JSON/身份行政管理，无数学程序/received helper/Git CLI或AGENTS2正文读取。
