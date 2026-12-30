# 第四十四批：含环删域障碍与同族原实际上界

2026-10-12 UTC。Unit 仍为 **Ising 3.3.5**。接续目录不变；其他十三个 unit 和原始目标不改。原“三维临界 Ising 模型的非高斯共形标度极限”完整命题仍 **OPEN**。

本批采用两份互补的有限图结果。**CHD** 在一个显式 hub–triangle 图族上否定若干逐分量／固定 pair 的质量支付，却计算出坏 pair 在原 current Gram 概率下指数稀有。**CHU** 对同一原模型逐项应用已采用的 cactus 定理，证明整个原实际四阶张量具有与图大小无关的相对上界，并算出潜在树表示为什么不保持原删域标记。

这两项结果共同确定后续路线的边界：原实际上界可以成立，同时单个删域 pair 的质量与 score 费用无法只由删除质量统一支付。后续平均估计必须保留原权重。

## 1. 文件、审查与原问题

| 对象 | 正文 | 完整独审 | 作者接收 |
|---|---|---|---|
| CHD：原删域的逐分量障碍和坏 atom 的实际权重 | [cyclic-hub-deletion-obstruction.md](../work/cyclic-hub-deletion-obstruction.md) | [review-cyclic-hub-deletion-obstruction.md](../work/review-cyclic-hub-deletion-obstruction.md) | [CHD 作者接收](../input/batch44-chd-author-acceptance.md) |
| CHU：同族原实际四阶上界及删域表示差异 | [cyclic-hub-original-energy-compatibility.md](../work/cyclic-hub-original-energy-compatibility.md) | [review-cyclic-hub-original-energy-compatibility.md](../work/review-cyclic-hub-original-energy-compatibility.md) | [CHU 作者接收](../input/batch44-chu-author-acceptance.md) |

精确字节、LF、SHA-256、Git blob、各人实读范围、历史来源修订和采用边界见 [batch44-source.json](../input/batch44-source.json)。报告自身另有 [接收核对](../work/review-batch-44.md)，不增加数学独审票。

原始 [problem.md](../input/problem.md) 要求临界三维最近邻模型沿全部实网格趋零，在随机温和分布层面及全部混合 Schwartz 矩上取得同一个非高斯极限，并满足指定的二点归一化、欧氏／反射正性／聚类条件和完整共形协变。本批不把有限图的结论替换成该目标。

第 43 批已经实际发布为 [69c71f2f5087ef28f44d57ad1076c1857f3cda98](https://github.com/TheorySwampland/ising-model/commit/69c71f2f5087ef28f44d57ad1076c1857f3cda98)。其 14 个变更文件全部逐字 raw 读回，真实 [发布收据](../input/batch43-publication-receipt.json) 随本批归档。第 43 批 FCM、此前完整 fixed-R passage、原相对下界以及第 42 批的零场八阶成果均保持。

## 2. 完全保留的有限图、来源和实际输出

取三角形顶点 \(0,1,2\)，再给 \(0\) 添 \(N\ge2\) 个普通叶子，总共 \(N+3\) 个物理顶点。每条边耦合均为
\[
J=\tfrac12\log3,\qquad \tanh J=\tfrac12.
\]
初始场为零，所有物理来源权重均为 \(w_i=1\)。全部物理顶点始终被观测。

写
\[
X_N=\sum_i\sigma_i,\qquad
F_i=E_0X_N\sigma_i,\qquad
q_i=q_N=\frac1{\max_i F_i},\qquad
s_i=\sqrt{q_N}\sigma_i.
\]
显式有限自旋分解给出
\[
F_0=\frac N2+\frac73,\qquad
F_1=F_2=\frac N3+\frac73,\qquad
F_r=\frac N4+\frac{23}{12}.
\]
所以原速率恰为
\[
q_N=\frac6{3N+14},\qquad q_NF_i\le w_i=1.
\]
没有按反例效果另挑速率，也没有丢掉叶子的来源或观测。

原实际共同输出为
\[
O_i(t)=t\sqrt{q_N}\sigma_i+\sqrt t\,Z_i,\qquad
h_i(t)=\sqrt{q_N}O_i(t).
\]
每个 \(Z_i\) 独立标准高斯，与原自旋独立。以下所有 posterior、pair 质量和实际张量都使用这个 \(P_{N,t}\)，不是另造的场平均。

图的 hub 度数为 \(N+2\)，随 \(N\) 增长。它含真正的环，但不是有界度三维晶格族。

## 3. CHD：原删除质量不足以逐个支付

令 \(C=\{0\}\)，并把补域变量在删除顶点上延零。定义原零时刻标记
\[
A_N=q_NG,\quad \rho_N=\|A_N\|_{\rm op},\quad
B_N=A_N-\operatorname{Cov}^{\Lambda_N\setminus C}_0(\widetilde s),
\]
\[
M_N=\operatorname{tr}B_N=q_N,\qquad
\tau_N=\|B_N\|_{\rm HS}^2.
\]
CHD3 直接算出
\[
\rho_N\le1,\quad \rho_N\longrightarrow\frac12,\qquad
\tau_N=q_N^2\left(\frac{17}{6}+\frac{17N}{18}
+\frac{N(N-1)}{16}\right)\longrightarrow\frac14.
\]
因而删除质量 \(M_N\to0\)，但矩阵费用 \(\tau_N\) 不趋零。不存在独立于图的有限常数 \(K\)，使原 root law 中每个 admissible component 都满足
\[
\tau_C\le K\rho M_C.
\]
标记只有逐项非负性，一般并非 PSD。这里普通叶子上的一个主子矩阵即为零对角、非零正交叉项，已排除把 PSD 迹估计直接用在 \(B_N\) 上。

正时间仍保留原补域／全域比
\[
R_N(h)=\frac{\zeta_{\Lambda_N\setminus\{0\}}(h)}
{\zeta_{\Lambda_N}(h)},\qquad
d_N(h)=E_hs-E_h^{\Lambda_N\setminus\{0\}}\widetilde s,
\]
以及真实 pair mass 和归一化后的共同输出律
\[
\mathfrak Z_N(t)=E_{P_{N,t}}R_N^4,\qquad
d\nu_{N,t}=\frac{R_N^4}{\mathfrak Z_N(t)}\,dP_{N,t}.
\]
这里 \(\mathfrak Z_N\) 没有设成 1。

固定任意 \(0<t<1/4\)，设 \(u=t/2\)、\(Y\sim N(0,u)\)。CHD4–5 证明
\[
\mathfrak Z_N(t)\longrightarrow
e^{3u/2}E[\operatorname{sech}^3Y]>1,
\]
\[
E_{\nu_{N,t}}\|d_N\|^2\longrightarrow
\gamma_t=
\frac12\,
\frac{E[\operatorname{sech}^3Y\,\tanh^2Y]}
{E[\operatorname{sech}^3Y]}>0.
\]
所以在这个原固定 pair 上，以下两类统一支付也不成立：

- 用有限的、只依赖 \(t\) 的 \(K(t)M_C\) 或 \(K(t)\rho M_C\) 控制 pair 平均自 score 费用；
- 用 \(\exp\{b(t)(M_C+M_D)\}\) 控制每个 pair 的实际似然质量，其中 \(b(t)\) 有限且不依赖图。

这是真正固定正时间的结论，未用普通 Taylor 级数。证明保留 Gaussian 实际密度，并以
\[
E_{P_{N,t}}R_N^5\le C_t:=4e^{13t+t^2}
\]
完成四次似然和 score 乘积的统一可积性。该式是实际平均界，不是逐输出上界。有限量的极限来自显式条件自旋分解、已有的精确高斯和及消失的自旋涨落；没有把未经证明的高维 CLT 或时间解析性当前提。

## 4. 原 current Gram 权重使指定坏 atom 指数稀有

坏 pair 的合法性和它在原平均中的大小是两个需要分别计算的问题。CHD 都保留了原来源加真空双 current。

其精确重复根分量概率为
\[
Q_0(\{0\})=q_N\frac49\left(\frac34\right)^N>0.
\]
因此前节确实涉及原 root law 的合法分量。

令
\[
T_{0,N}=\sum_{i,j,k}
|\kappa_{4,0}(X_N,s_i,s_j,s_k)|^2
\]
为全部有序、允许重复物理指标的原张量规范，\(\Pi_0\) 为原 current Gram 概率。指定 atom
\[
\mathcal A_N=(k=0,C=\{0\},D=\{0\})
\]
满足
\[
0<\Pi_0(\mathcal A_N)\le
\frac{64}{81}\left(\frac9{16}\right)^N.
\]
这里使用原保留对角给出的 \(T_{0,N}\ge4q_N\)，没有把 Gram 权重替换成均匀抽样。

取 \(K_t=C_t^{4/5}\)，CHD20 给出该 atom 对原实际 pair mass 的贡献至多
\[
\frac{64K_t}{81}\left(\frac9{16}\right)^N,
\]
对两个 self-score 之和的实际加权费用贡献至多
\[
\frac{1024K_t}{81}\left(\frac9{16}\right)^N.
\]
删除质量费用另保留其原 \(2q_N\) 因子。

这些界只控制这个明确指定的 atom，不能据此声称其余所有 atom 之和已付、原 MC9 成立，或实际 moving Hessian 已受控。它们确切否定的是“找到一个坏 pair 就已反驳原平均估计”的推断。

## 5. CHU：同一原模型的整个实际张量已有统一上界

取任意确定系数 \(0\le a_i\le1\)，仅作为观测量
\(X_a=\sum_i a_i\sigma_i\) 的来源选择。保持原 prior、原 \(q_N\)、全部观测和实际输出不变。设
\[
\mathcal E_N(t;a)=
E_{P_{N,t}}\sum_{i,j,k}
|\kappa_{4,h(t)}(X_a,s_i,s_j,s_k)|^2.
\]
CHU3 对每个 \(N\ge2\)、每个有限 \(t\ge0\) 证明
\[
\boxed{\mathcal E_N(t;a)\le(1+6\sqrt t)^2T_{0,N}.}
\]
系数与 hub 度数和 \(N\) 无关。所有指标仍有序并包括重复，且 \(T_{0,N}\ge4q_N>0\)。

这是既有 [CA5](../work/cactus-source-reduction.md) 的精确应用。该图是有限 cactus，普通边均为桥，唯一 cycle block 恰有三个保留观测 ports。全部物理顶点被保留，CA 的来源投影就是恒等映射；原 \(q_NF_i\le w_i\) 已逐项验证。把 \(O_t/\sqrt t\) 代入 CA 的标准 Gaussian channel 后，两边正好是同一个原实际有序张量。不存在辅助模型归一化的替换。

若
\[
V_N=E_0X_N^2\ge N+3>0,\qquad
J_{3,N}=T_{0,N}/(6V_N),
\]
则原方差分母保持：
\[
\frac{\mathcal E_N(t;a)}{6V_N}
\le(1+6\sqrt t)^2J_{3,N}.
\]
完整有限 Brownian record 的 endpoint 充分性也逐项说明；这里不是新的无限体积极限定理。

CHD 的固定 pair 失败与 CHU 的整个原实际上界由此同时成立。该族不只是“尚不能作为原实际上界的反例”：它的原实际上界已有明确的统一系数。

## 6. 潜在树保持完整 posterior，但不保持原删除操作

CHU 另给出这次 CA 应用的显式有限表示。用零来源、零观测速率的潜在中心 \(z\)，以三个传输率
\[
\eta=\sqrt{2/3}
\]
的边连接 \(0,1,2\)，替换原三角形。保留所有普通叶边。所得图为树。

三角形与该星形在三个物理边界自旋上的完整分布相同：奇 Fourier 系数由翻转对称性消失，三个 pair correlation 均为 \(2/3\)。未归一化边界权重只差一个与物理自旋无关的正因子。因此接上原叶子后，完整物理 prior 相同；任意实物理场的 posterior、原来源、方差、张量和实际 Brownian 输出也都相同。

但是在两个 interaction graph 中删除同一个物理顶点 \(0\)，留下的补域不同：

| 删除后的物理量 | 原图 | 保留潜在中心的树图 |
|---|---|---|
| \(1,2\) 的剩余连通结构 | 原边 \(1\!-\!2\) | 路径 \(1\!-\!z\!-\!2\) |
| 补域 \(G_{12}\) | \(1/2\) | \(2/3\) |
| 原 full covariance 减补域的加权项 | \(B_{12}=q_N/6\) | \(B_{12}=0\) |

CHU8 还精确给出 likelihood 差：
\[
R_C^{\rm aug}(h)-R_C^{\rm orig}(h)
=
\frac{\frac16\sinh h_1\sinh h_2
\prod_{r\in\mathcal O_N}\cosh h_r}
{\zeta_{\Lambda_N}(h)}.
\]
当 \(h_1h_2\ne0\) 时非零，异号场时为负。既不能宣告两个删域比相同，也没有这里未证明的点态排序。

所以 full posterior 的树表示足以传递原实际张量，却不自动传递原 component law、固定矩阵标记、删域 likelihood、Gram 概率或 MC9。这一精确差异是本批对后续证明接口的实际约束。

## 7. 完整审查与来源采用

CHD 作者为 advance_actual_average；root 的路线建议和接收是作者侧贡献。CHU 作者为 root。两份完整候选各由非作者 review_source_defect 独立核对，审查范围包括所有编号与未编号陈述、实际输出／normalizer、退化和时间边界、原权重及来源记录。各自审票与作者全文接收按上表绑定；一个候选的一张票不替另一候选或旧依赖增加票。

CHU 的定量输入明确继承旧 CA5 及其已有完整独审；CA 的 TP5 定量祖先保持原有链条。root 已新读完整 canonical CA 正文 413 LF 及独审 278 LF，TP 正文只新读 1–100 LF，TP 独审只核对下载身份。root 对旧 TP 的作者身份和 CA 的共同作者身份没有变成独立审查。

CHU 主文始终是同一 156-LF、同一 Git blob 的 author-v1。来源 v1 把已显示的主文读取范围写成 1–180；实际显示命令为 1–230，正文只有 156 LF。独立的新 source-v2／freeze-v2 只修正这个读取记录，未改数学。旧来源、旧冻结与完整 diff 以 [历史原文档案](../input/batch44-chu-source-history.json) 原样保存。冻结时的待审状态字符串保留为当时事实，后来的完整审票和作者接收另记。

本批数学证明不依赖模拟、枚举、数值积分、符号计算或新数学程序。文件复制和散列是来源核对。后续原 \(Q_k\) 增标记比较、sign／幅值零场添叶桥、BFV 等其他支线和未采用的搜索结果均不是本批前提。

## 8. 剩余缺口与接续问题

1. **直接原平均。** 不能以删除质量独自支付每个 pair，需保持 \(Q_k\)、\(\Pi_0\) 和实际 pair normalizer 后证明其总和估计。CHD 只算清一个坏 atom，不替代全和。
2. **从固定标记到 moving tensor。** 旧 AC／MC／FCM 的固定初始矩阵控制与本批删域界，都未一般地支付实际协方差差和 score 外积形成的 moving Hessian。
3. **三维增长连通图。** CHU 所用三-port cactus 接口不覆盖全观测四-cycle 或三维多环 block；本图族也不是原立方晶格。没有沿原 \(R\) 或全部网格参数的极限识别。
4. **原目标全合取。** 原实际四阶相对上界的普遍版本、非高斯定量下界、全部实尺度唯一极限和完整共形协变仍须在原模型下闭合。已有 fixed-R passage 和相对下界继续可用，但不抵消这些缺口。

后续优先把正向比较写在原未归一化标记平均上：已知的标量原似然质量控制不能直接加入任意矩阵或 Gram 费用。只有在该插入被证明后，才能进一步调用原零场费用或推进 moving tensor 的传递。未闭合的候选与已采用结论分开保留。

## 9. 发布边界

本批以第 43 批已验证自有树 88597f8aadb82b6b0b7b7705ccb8c33ed5402eeb 为自有路径基线：672 个 tree 项，其中 666 个 blob、6 个目录。

拟新增 15 个本 unit 文件，只修改 ENTRY、README 与 input/README 三个既有导航；其余 663 个旧非导航 blob 逐项保持。报告接收后，在发布时重新读取 main 的实际父树，保持其他 13 个 unit、共享 research 内容和根目录其他内容；使用 expected-parent 非强制更新，并对所有 18 个变更文件逐字 raw 读回。

本报告不预写尚未发生的本批提交 SHA 或成功收据。发布事实在实际成功及验证后另行记录。各 unit 结论继续按假设、证明与来源判断，不按先后或身份排序。
