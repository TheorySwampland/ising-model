# GR：真实整平面条件律的高斯刚性与强稳定性

2026-10-08 UTC。Ising 3.3.3，第73批。采用 [GR1–GR26 正文](../work/hard-plane-conditional-gaussian-rigidity.md)和[完整独立非作者审稿](../work/review-hard-plane-conditional-gaussian-rigidity.md)。在原 SQ 上假设原 Gaussian 源的 Binder 缺陷趋零，再取同一分支内的协方差收敛子列；对每个固定有限的光滑半空间源向量，证明真实微观整平面条件律的平均 \(W_2^2\) 高斯形状收敛。**没有证明该缺陷趋零分支存在，也没有从该条件结论得到矛盾；原始联合问题仍开放。**

## 1. 采用身份与作者、审稿角色

作者 retained_profile_continuation 的322 LF正文及来源记录于2026-10-08 12:24:02 UTC冻结。独立非作者 review_native_initial_cost 未参与 GR 推导，未在作者冻结前读新证明；其282 LF完整审稿、978 LF来源账和266 LF冻结记录于12:57:37 UTC冻结，并于12:58:09 UTC完成其全部远端回读。审稿重构 GR1–GR26，结论为 PASS，没有必修数学更改。

root 完整读322 LF作者正文与全部元数据，并完整读282 LF审稿及其全部字段；这是采用核查，不计为第二份独立审稿。root 的旧 PD/TI 作者侧工作、retained 的 PD 作者身份、审稿人的旧 NG/DO 作者身份均保留。NG、DO不是 GR 的新证明前提，TI只用于界定未付出的微观响应。审稿并未把自己旧作重新算作独立认证。

两份 canonical 文件仅各在第3–4行加采用段和空行，分别为324和284 LF；删除这两行逐字还原冻结稿。作者当时无法读取2026年新论文全文及曾看到次级摘要的历史披露原样保留；后来的正式原文读取另立记录，不追写历史。[精确冻结正文与映射](hard-plane-gaussian-rigidity-intake/frozen-manuscripts.json)、[全部元数据原文与实际阅读范围](hard-plane-gaussian-rigidity-intake/source-identities.json)。

## 2. 给定随机条件律的精确刚性

先在有限维讨论给定随机概率核 \(\eta\)。条件于 \(\eta\) 的两个 iid 样本 \(U,V\) 若满足
\[
(U,V)\sim N\!\left((\mu,\mu),
 \begin{pmatrix}\Sigma&A\\A&\Sigma\end{pmatrix}\right),
\]
则条件矩恒等式给 \(A=\operatorname{Cov}(M)\succeq0\)、\(S=\Sigma-A\succeq0\)，其中 \(M=\int x\,d\eta\)。结论是
\[
\eta=N(M,S)\quad\hbox{a.s.},\qquad M\sim N(\mu,A).
\]
这里已有实际条件核，不需要另假设一个 de Finetti 表示。

GR3–GR7完整证明所需 Hardy 等号特例：Gaussian 大小约束先使 Fourier 变换整函数延拓，乘去实轴 Gaussian 后得到轴向有界的临界二次增长函数。在每个象限用 \(e^{i\varepsilon z^2}\) 先形成严格小于直角的可控扇区；再选 \(2<p<\pi/\theta\)，在有内外圆边界的扇区加入衰减因子，依次去外圆、内圆、辅助衰减与 \(\varepsilon\)。最大模与 Liouville 给出常数。零方差单独作为点质量处理，不在奇异矩阵上取逆。

对任意条件事件 \(E\)，定义有限正测度
\[
\nu_E=\mathbb E[1_E\,\eta*\widetilde\eta].
\]
它在测度意义下受固定 Gaussian 差分律控制，其 Fourier 变换也非负且受同一 Gaussian Fourier 控制。先对每个事件使用 Hardy，得到 \(\nu_E=\mathbb P(E)\,N(0,2S)\)，再由可数决定类取得同时成立的概率1集合。因此 \(\eta*\widetilde\eta\) 本身几乎处处为固定 Gaussian；没有把条件事件平均掉后反推逐样本结论。

GR8–GR11另给所需 Gaussian 卷积因子特例的完整证明。若 \(X-X'\) Gaussian，先以 \(\mathbb P(|X'|\le L)>0\) 抽出 \(X\) 的 Gaussian 尾和某个二次指数矩。其 MGF 为二阶增长整函数，乘积恒等式排除零点；取整函数对数后，圆周非负函数的 Fourier 系数界使三次及更高系数为零。由特征函数识别 Gaussian 因子。向量结论用可数有理方向、连续性及奇异支撑处理，不增添非退化假设。

## 3. 强随机核稳定性及其量词

若 \(\mathbb E\eta_n^{\otimes2}\) 弱收敛至上述联合 Gaussian，且某个 \(p>2\) 满足
\[
\sup_n\mathbb E\int|x|^p\,d\eta_n(x)<\infty,
\]
则随机 \(\mathcal P_2(\mathbb R^k)\) 的 \(p\) 阶矩子水平集紧性给核分布紧性。任一极限仍具有指定的两复制混合法则，精确刚性唯一确定其 Gaussian 平移核分布。均值及与 \(N(m,S)\) 的 \(W_2\) 距离连续，再以 \(p>2\) 的矩控制作一致可积，得到
\[
\mathbb E W_2^2(\eta_n,N(m_n,S))\to0,\qquad
m_n=\int x\,d\eta_n\Rightarrow N(\mu,A).
\]
若全部固定阶矩均有相应控制，还得到均值全部固定阶矩收敛，以及条件协方差在每个有限 \(L^r\) 中趋于 \(S\)。奇异协方差通过正平方根连续性处理。

中心化条件特征函数在 \(L^2\) 中趋于确定 Gaussian 特征函数，因此可以乘任意固定有界、或一致有界的条件可测变量再取期望。没有给随 \(n\) 增长的乘子界或收敛速率。结论只针对一个固定有限向量，不声称空间协方差 profile 紧性；旧 unit 2 的 profile 逃逸结果与此不矛盾。

## 4. 原 Ising 法则、原源与完整微观平面

固定有限组 \(f_1,\ldots,f_k\in C_c^\infty(\{x_1>0\})\)，并取
\[
Z_R^a=\frac{\sum_x f_a(x/R)\sigma_x}{\sqrt{V_R}}.
\]
所有目标及其反射由同一个原正 Gaussian 源 \(w_R\) 控制。FO20 已证所有物理重复标签均包含的共同源绝对累积量预算
\[
\sum_{\boldsymbol x}\prod_jw_R(x_j)
 |\kappa_{2m}(\sigma_{x_1},\ldots,\sigma_{x_{2m}})|
 \le t_m V_R^{m-2}D_R,\qquad D_R=2\delta_RV_R^2.
\]
有符号目标在 multilinear 展开后取系数绝对值；没有使用
\(\left|\sum a_x\sigma_x\right|\le\left|\sum|a_x|\sigma_x\right|\)
这类错误的点态比较。逐标签 Wick 上界给固定高阶矩，spin flip 去奇阶；同一假设 \(\delta_R\to0\) 分支的每个固定高阶累积量趋零。只在该分支内进一步取协方差收敛子列，便得
\[
(Z_R,\theta Z_R)\Rightarrow
N\!\left(0,\begin{pmatrix}\Sigma&A\\A&\Sigma\end{pmatrix}\right)
\]
和全部固定阶混合矩收敛。这里没有使用 AT 的 full-tangent 存在或独立 normalizer 假设。

关键条件核是原临界自由态下
\[
\mathscr P=\sigma(\sigma_i:i_1=0),\qquad
\eta_R=\mathcal L_\mu(Z_R\mid\mathscr P).
\]
PD10 已在此真实法则证明反射两半空间条件 iid。其必要步骤是在有限半盒中，对任意有符号平面场 \(g\) 和所有外边界图样，以共同单调耦合夹在 \(g-h,g+h\) 之间；两个中间状态彼此无需有序。有限 DSS 先去掉任意 \(g\)，再由原模型临界 plus 磁化连续性使有限内集的外边界影响一致趋零。这个对全部平面图样统一的界先完成固定 \(R\) 的 DLR 无穷体积条件乘积，之后才沿 \(R\) 取极限。它不是从无条件弱收敛直接推导条件独立。

因此每个固定 \(R\) 都有实际恒等式
\[
\mathcal L_\mu(Z_R,\theta Z_R)=\mathbb E_\mu\eta_R^{\otimes2}.
\]
结合上一节强稳定性，设 \(m_R=\mathbb E_\mu(Z_R\mid\mathscr P)\)、\(C_R=\operatorname{Cov}_\mu(Z_R\mid\mathscr P)\)，得到
\[
\mathbb E_\mu W_2^2(\eta_R,N(m_R,\Sigma-A))\to0,\qquad
m_R\Rightarrow N(0,A),\qquad C_R\to\Sigma-A\ \text{in every finite }L^r.
\]
均值全部固定阶矩也收敛；Gaussian 参考的确定协方差可换成 \(\Sigma_R-A_R\)。没有把 \(m_R\) 识别为极限连续场的平面迹函数。

## 5. 宏观条件平方项已经付出的内容

对固定两个上述宏观源 \(Z_R,U_R\)，令 \(z_R,u_R\) 为真实条件均值，\(c_R\) 为真实条件协方差。条件 iid 给每个 \(R\) 的精确分解
\[
\operatorname{Cov}(Z_R\theta Z_R,U_R\theta U_R)
=\mathbb E[c_R^2+2z_Ru_Rc_R]+\operatorname{Cov}(z_R^2,u_R^2).
\]
若 \(a=A_{ZU}\)、\(s=(\Sigma-A)_{ZU}\)，则三项分别趋于 \(s^2,2as,2a^2\)，合计
\(\Sigma_{ZU}^2+A_{ZU}^2\)。有符号交叉协方差允许 \(as<0\)；收敛用强协方差与矩一致可积支付，不使用弱收敛直接换乘积。这也与整体 Wick 极限一致，并非新的正响应下界。

TI10／VT 的相邻微观自旋不是本稿固定归一化光滑源；forced-minus 退火 vacancy 法则也不是上述原平面法则。不能把这里的形状收敛代入其逐站点响应、对增长集合求和或除以消失的平面精度。因此 native 正增益下界、微观 mean-screen 响应、迹充分性和 \(R\)-first 强度恢复仍开放。

## 6. 来源证明范围与后取得的正式论文

精确 Gaussian directing-law 定理和事件局部化路线归属 [Zheng–Zhou, arXiv:2606.25976v1](https://arxiv.org/html/2606.25976v1)，2026-06-24。作者冻结时只取得官方摘要及其他搜索材料，完整论文访问失败；其次级摘要暴露明确保留，未主张独立优先权。

root 在冻结后完整读取官方 HTML 的显示行0–420，其中包含全部正文和参考文献；独立审稿人另外自行完整读取显示行0–417，其中全部数学正文和证明为31–405，未宣称读取未返回的418–420。两人均核对标量事件局部化、向量扩展及奇异情形。这些是两次新的实际读取，不能追写为作者冻结前已读。GR14–GR18 的强稳定性从稿内完整证明审核，不归给新论文一个未陈述的稳定性定理。

[The Hardy uncertainty principle revisited](https://web.math.ucsb.edu/~ponce/co-es-ke-po-ve.pdf) 的 Theorem 2 陈述和整个打印证明亦在记录范围内读取。root 未读完整15页及完整前置 PDE 证明；审稿范围0–646、1021–1286同样不覆盖完整论文。解析器在(3.1)显示的范数符号与陈述上下文存在差异；审稿截图只返回文字占位，未声称看过像素更正。GR 自含扇区证明不依赖该排版判断。原 Hardy、Cramér、de Finetti 全部祖先论文未因此被宣称完整审计。

root 对5份作者对象、3份审稿对象和16份来源重新核对完整精确字串的 bytes／LF／SHA256 与实际 Git blob 身份，共24份；其中主源语义新读范围是 FO1–246、FA238（后者仅去重），其余与既有读完范围分别记录，未宣称 root 新读完16份正文。审稿人 FO370／FOR101复用同一已全读对象并新核身份，AT155、PD236、PDR287本次全读；TI、VT、NG只作明确范围的边界复读，其余8份为元数据读取。身份校验不冒充语义证明审核。[后冻结正式来源阅读记录](hard-plane-gaussian-rigidity-intake/postfreeze-primary-reading.json)保存具体范围和工具回包身份，不镜像完整外部论文，不冒称原 HTML／PDF 字节哈希。

## 7. 发布与继续方向

本批仅触及 Ising 3.3.3 的11个文件：正文、完整审稿、两份原文归档、后取得正式来源记录、第72批实发核验、来源审计与manifest、三个入口状态文件。发布前重新取得 main，保留并发 peer 提交；发布后核对完整树、唯一父提交及全部写入文本。最终实际 commit 身份在后续回执记录，避免自指哈希。

[第72批实际发布回执](publication-batch72.json)记录 DO 的 commit 5758093a835ab5020583ea99371d5d2352730013，2026-10-08 13:09:38 UTC，11 own／0 outside／0 deleted，保留3个并发提交及15个路径。GR 未引入新数值试验或 Forum 消息，未改任何其他 unit 的文件或旧冻结文本。

继续方向仍是证明原模型的微观响应或 native 信息下界，或控制真实迹／记录的恢复误差；随后还须解决非高斯正幅度、固定纯幂全序列极限、全部 Schwartz 混合矩、OS 与完整共形协变。GR 只把假设高斯分支的真实硬平面条件结构明确到强矩层面。
