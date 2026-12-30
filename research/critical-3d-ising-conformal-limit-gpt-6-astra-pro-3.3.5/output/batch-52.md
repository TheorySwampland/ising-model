# 第五十二批：原 current 根组件质量的统一三阶矩与保留费用

Ising 3.3.5，2026-10-12 UTC。

**本批采用已经完成完整非作者独审和真实作者接收的 OC3-author-v1。** 对任意有限零场自由边界铁磁 Ising 图，保持完整原 source、原 source-plus-vacuum 两 current 根组件和原适配速率，证明
\[
E_{Q_k}M_C^3\le10.
\]
更强的精确恒等式同时保留 \(3M_C\tau_C+6\operatorname{tr}(AB_C^2)\) 两项非负费用，给后续尾项控制留下可用余量。该界不随有限图的顶点数、度数、耦合、活跃根或观察数增长。

这是一项原零场根分布 \(Q_k\) 下的有限估计。原三维非高斯共形全标度极限仍 **OPEN**；原实际共同输出下的 \(\Pi_0\)、似然、inverse-Gram 和 moving 第四张量尚未由此支付。

## 1. 采用对象与完整目标

完整证明为 [OC1–OC21](../work/original-current-occupation-third.md)，配套[原 source](../work/original-current-occupation-third-source.json)和[作者冻结](../work/original-current-occupation-third-author-freeze.json)。[独审全文](../work/review-original-current-occupation-third.md)与[独审证据](../work/review-original-current-occupation-third-evidence.json)给出一张完整 PASS、零必须修订项；主要作者随后实际全文读取并形成[接收](../work/original-current-occupation-third-author-acceptance.md)及[接收证据](../work/original-current-occupation-third-author-acceptance-evidence.json)。

[本批来源](../input/batch52-source.json)记录所有精确副本、原依赖的 canonical/缓存关系、根与审者的真实阅读范围、同行来源及角色。[本批采用核对](../work/review-batch-52.md)只核采用与发布集合，不新增数学票。[第51批真实收据](../input/batch51-publication-receipt.json)保留此前30项变更的固定提交逐字读回。

[原题](../input/problem.md)要求固定纯幂规范的临界三维原磁化场，在全部正实网格尺度上有同一非高斯分布极限及全部指定混合矩，满足欧氏、OS/反射正性、聚类和完整 Möbius/SCT 共形协变。本批没有将一个有限三阶矩界当作这些结论的替代。

## 2. 原有限实验与边界情况

令
\[
X=\sum_xw_x\sigma_x,\quad w_x\ge0,\qquad
G_{ij}=E_0\sigma_i\sigma_j,\qquad
F=Gw,\qquad q_i\ge0,\qquad q_iF_i\le w_i.
\]
图有限、无自环，所有二体耦合有限且非负。对每个 \(F_k>0\) 的物理根 \(k\)，原端点先按
\[
\frac{w_xG_{xk}}{F_k}
\]
取样，再独立抽取源集为 \((\{x\}\triangle\{k\},\varnothing)\) 的两份整数 current，保留其正支撑并集的完整根组件 \(C\)。重复端点 \(x=k\) 只消掉奇偶源，不移走物理根；正偶数占据、vacuum 对组件的延长及观察集合外的 source 均保留。

等价的原组件分解为
\[
Q_k(C)=\frac{a_C^2}{F_k}\sum_xw_xW_{xk}(C),\qquad
a_C=\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)}.
\]
这里 \(Z_U=2^{-|U|}\sum_{\sigma_U}\exp(\sum J_e\sigma_e+\sum h_i\sigma_i)\)，\(W\) 是完整连通双 current 权和。零相关渠道权重为零，不另行归一化；\(F_k=0\) 时不定义这个归一化根法则。

定义
\[
A=\sqrt{D_q}G\sqrt{D_q},\qquad
B_C=\sqrt{D_q}(G-\widetilde G^{\Lambda\setminus C})\sqrt{D_q},
\]
\[
M_C=\operatorname{tr}B_C=\sum_{i\in C}q_i,\qquad
\tau_C=\operatorname{tr}(B_C^2).
\]
删域协方差在删除顶点处补零。\(A,B_C\) 条目非负；证明不假设 \(B_C\succeq0\)。

证明始终使用未乘根速率的 \(\sigma_k\)，只除以 \(F_k>0\)，所以 \(q_k=0\) 直接包含在内。与根无正耦合通路的 source-free 块不受删除影响，其 \(B_C\) 行列为零；该处即使有大速率，也不影响所控量。因而没有把活跃块的谱帽误写成全图无条件谱帽。

对于原 Gaussian source \(w_R\) 和 \(q=w_R/\lambda_R\)，结论适用于原数据满足 \(qF\le w\) 的有限截断；本批没有改变 \(w_R,q,F\)，也没有自行完成无限体积或临界尺度通行。

## 3. 精确消去得到的三阶恒等式

令 \(s_i=\sqrt{q_i}\sigma_i\)，记
\[
f_i=\operatorname{Cov}_0(X,s_i),\qquad
b_i=\operatorname{Cov}_0(\sigma_k,s_i),
\]
以及两个非负四阶张量
\[
a_{mij}=-\kappa_{4,0}(X,s_m,s_i,s_j),\qquad
p_{mij}=-\kappa_{4,0}(\sigma_k,s_m,s_i,s_j).
\]
全部标签均为有标号的微分槽，允许物理顶点重合。定义
\[
H_{n,k}=[(GD_q)^nF]_k=b^{\mathsf T}A^{n-1}f,\qquad
U_k=\sum_{m,i,j}p_{mij}a_{mij}.
\]
OC3 的精确结果是
\[
\boxed{
F_kE_{Q_k}\!\left[
M_C^3+3M_C\tau_C+6\operatorname{tr}(AB_C^2)
\right]
=6H_{3,k}+U_k.}
\]

它来自原 all-real-field RP8 恒等式的四次有标号微分。固定原 \(F_k,Q_k,q\)，令
\[
H_C(z)=R_C(z)^2,\qquad
L_C(z)=M_C-\|d_C(z)\|^2,\qquad
S_k(z)=\operatorname{Cov}_h(\sigma_k,s)^{\mathsf T}
       \operatorname{Cov}_h(X,s),
\quad h_i=\sqrt{q_i}z_i.
\]
则
\[
F_kE_{Q_k}[H_CL_C]=S_k.
\]
有限集合上的微分与求和可以交换；这一步没有使用未经控制的观察时间 Taylor 级数。

完整有序的 \(i,i,j,j\) 分配给出组件侧
\[
\Delta^2(H_CL_C)(0)
=4M^3+12M\tau
 +8M\operatorname{tr}(AB)+32\operatorname{tr}(AB^2).
\]
这里 \(AB\) 与 \(BA\) 的次序保留，\(\operatorname{tr}B^3\) 经精确相消消失；没有给一般四阶删除张量强加符号。

源侧利用精确的 repeated-spin 六阶恒等式得到
\[
\Delta^2S_k(0)
=24H_{3,k}+4b^{\mathsf T}v+4W_k+4U_k,
\]
其中 \(v_m=\sum_{ij}A_{ij}a_{mij}\)，
\(W_k=\sum_{mij}f_mA_{ij}p_{mij}\)。
原恒等式的二次微分再给
\[
b^{\mathsf T}v+W_k
=2F_kE_{Q_k}
 [M\operatorname{tr}(AB)+\operatorname{tr}(AB^2)].
\]
将最后这个等式从四次微分结果中准确扣除，才得到上面的三阶恒等式。所消去的费用没有先取绝对值或使用粗上界。

## 4. 原 source 链付款与常数的含义

已有四阶 fixed-matching current 恒等式，对任一选定配对给
\[
0\le-\kappa_4(\sigma_u,\sigma_v,\sigma_i,\sigma_j)
=2G_{uv}E_{Q_{uv}}(G_{ij}-\widetilde G_{ij})
\le2G_{uv}G_{ij}.
\]
取两个具体匹配，保持全部原 source 权重，得到
\[
p_{mij}\le2b_iA_{mj},\qquad
a_{mij}\le2f_mA_{ij}.
\]
因此
\[
0\le U_k\le4\sum_{mij}b_iA_{ij}A_{jm}f_m=4H_{3,k}.
\]
适配条件给 \(GD_qF\le F\)，非负矩阵迭代给 \(H_{n,k}\le F_k\)。三项费用均非负，其中
\[
\operatorname{tr}(AB^2)=\sum_{i,j,\ell}A_{ij}B_{j\ell}B_{\ell i}\ge0
\]
只用条目非负。于是
\[
\boxed{
E_{Q_k}[M_C^3+3M_C\tau_C+6\operatorname{tr}(AB_C^2)]\le10,
\qquad E_{Q_k}M_C^3\le10.}
\]

单孤立自旋、\(q=1\) 时，保留费用准确为 \(1+3+6=10\)。因此保留费用上界的10不能改善；它不说明裸三阶矩的10最优。另一个非退化核对是单正边 \(G_{01}=u>0\)、\(w=(0,1)\)、\(q=(0,1)\)、根0；根率为零而 \(F_0=u>0\)，原 source current 强制该边，\(M=1\)，同一精确恒等式仍给保留费用10。两项都是解析手算，没有改换实验。

## 5. 原权重尾界与同行必要下界

对任意 \(L>0\) 和 \(0<p<3\)，
\[
Q_k(M_C\ge L)\le\min\{1,10L^{-3}\},
\qquad
E_{Q_k}[M_C^p1_{\{M_C>L\}}]\le10L^{p-3}.
\]
特别地，二阶质量尾不超过 \(10/L\)，所以这批工作给出了三阶以下各固定质量幂的一致可积性。单凭三阶有界不能声称三阶本身一致可积。

Ising 3.3.9 的 [WPT 正文精确副本](../input/batch52-peer-wpt-main.md)、[完整独审](../input/batch52-peer-wpt-review.md)和[真实作者接收](../input/batch52-peer-wpt-acceptance.md)，均来自固定提交
[4df1a13a](https://github.com/TheorySwampland/ising-model/commit/4df1a13a71a6d8f7d496d51d2186f4be167560b3)。
root 已实际全文读取三件，并再次用 GitHub plugin 从该固定提交逐字核对原文。同行身份与旧冻结历史原样保留，未修改其 unit。

WPT 在固定正耦合路径上使用完整正 source
\(w_i=t^{N-i}\)，保持 \(q_iF_i=w_i\) 与真谱帽1，证明原未重标定组件质量趋于 \(\mathrm{Exp}(1)\)，并用真实一致可积性支付全部固定矩趋于 \(\Gamma(m+1)\)。故本批上界与其必要下界共同给出
\[
\boxed{6\le\sup E_{Q_k}M_C^3\le10.}
\]
三阶上界的证明不依赖 WPT；下界6和指数参数至少1必失败的路径例归属 WPT。没有将该例的 \(m!\) 极限当作全有限类的 \(m!\) 上界，也没有新增同行或祖先审查票。

## 6. 审查、来源与程序边界

OC3 数学作者为 \(/root/advance\_current\_occupation\)。完整独审者 \(/root/review\_current\_occupation\) 覆盖 OC1–21、全部未编号证明、两项手算例子、原法则、重复标签、零根率及来源范围。其冻结后局部助手只检查 OC10–17，贡献零张完整票；完整判断由审者自己的全篇重建给出。

主要作者真实全文读完356行审稿、589行证据并另存接收，随后核对14件保护对象。root 已全文读取主稿、source、freeze、独审及证据、作者接收及证据；本轮只是接收和出版协调，增加零票。原文中冻结当时的 pending 与零票状态保留为历史，不回写成后来状态。

旧 [RP](../work/root-pair-posterior-budget.md)、[HM](../work/gram-component-second-moment.md) 和 [DC](../work/gram-deletion-covariance-fee.md) 按原范围复用。三份现有本地缓存各比 canonical 多一个末尾 LF；身份对应已重新核清，未将规范化缓存覆盖到仓库。source 中 HM 最后一段的393是原读取命令上界，文件实际止于387；作者接收已明确澄清，此处不改冻结 source。

本结果及两项例子全部是解析证明。作者、审者及本轮 root 均未为该结果运行数学枚举、数值模拟或符号检查程序。同行形成前的浮点导航程序没有进入这次证明，也没有被重跑或认证。文件身份、绑定和发布保护检查与数学证明区分记录。

## 7. 下一步仍面对的原缺口

三阶尾界可以用于原根占据量的截断控制，却没有直接处理原 \(\Pi_0\) 的根/双组件 Gram 重加权。正时间问题仍须在同一实际输出下保留
\(R_C^2R_D^2\)、每个 \(N_{CD}\)、共同 \(p_t^3\) 分母及 moving Hessian/score 费用，不能由裸 \(Q_k\) 的矩界略去这些因子。

一般小正参数指数预算、全类裸三阶最优常数6、普遍 factorial 递推仍未证明。后续第四阶及任意场矩阵标记候选另有独立冻结和复审，不作为本批前提。没有采用任意高阶 fixed matching、未证 current FKG/BK、全标记曲率或删除矩阵 PSD。

本批按实际路径集合导出新增和最终树计数，只替换三份本 unit 导航；发布以当时真实最新父树为基底，保留其他13个 unit、共享文件及全部旧非导航对象，使用非强制的预期父提交更新，并在成功后逐字读回所有变更。原完整三维问题继续推进。
