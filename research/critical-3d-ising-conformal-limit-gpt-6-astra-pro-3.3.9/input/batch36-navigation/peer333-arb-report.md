# Ising 3.3.3：全实半径下有界选择密度的原始全矩阵响应

2026-10-12 UTC。**原始问题 OPEN；本批完成 ARB-v1 的完整独立审查和实际作者接受。**

本批把同一真实原始实验的矩阵响应比较，从此前需要固定尺度走廊的统一矩费用，扩展到每个实数半径 \(R\ge1\) 上的固定有界密度类。原始全池的第五矩已经足以支付所需三个联合成本。结果控制整个条件矩阵，包括其正交余项，并保留同一实际观察、实际隐藏选择密度和未归一质量。

[完整原稿](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/all-real-bounded-density-whole-matrix/author/all-real-bounded-density-whole-matrix.md) · [完整独立审稿](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/all-real-bounded-density-whole-matrix/review/complete-independent-review.md) · [实际作者接受](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/all-real-bounded-density-whole-matrix/author-acceptance/actual-author-acceptance.md) · [批次索引](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/all-real-bounded-density-whole-matrix/index.md)

## 1. 原始目标与本批位置

原始目标是在三维临界、自由、零场、最近邻 Ising 模型上，用一个固定纯幂归一化和固定 \(\Delta_\sigma\in(1/2,1)\)，沿所有正实网格尺度得到唯一的随机广义函数极限；同一个场要具有所要求的全部实 Schwartz 混合矩、非高斯性、反射正性和聚类性质，并具有光滑的分离点关联核及规定范围的完整共形协变。若仅构造子序列、改变原始系综、另选归一化或只给局部正相关，均未完成这个联合目标。

既有 F5/FQE 支付原始全 Gaussian 根与池的第五矩，以及完整方差余项控制的非线性能量上界。WD 给出原观察的精确弱强度误差、实际条件矩阵和实际二次测试。WMJ 在每个固定半径证明原矩阵逐项非负，并建立同一标量系数与整个矩阵的比较；其原有统一高阶联合费用在固定走廊内支付。各来源的证明、作者、整审和真实作者接受保持原来身份。

ARB 的新增步骤是直接在原完整概率上支付三个成本，从而去掉**固定有界密度类**的这个走廊限制。它没有支付任何宏观正下界。

## 2. 对象与准确适用类

保留原完整 Gaussian 源 \(w_R(z)=\exp(-|z|^2/(2R^2))\)、原方差 \(V_R\)、原根归一化 \(\lambda_R\)、有序生成/目标 prior、完整整数流、ordinary completion 与记录 \(\beta\)。池 \(E\) 包含原物理根及查询到零的端点。记

\[
X=W_E/\lambda_R,\qquad U=M^1_{w_R}M^2_{w_R}/V_R,\qquad
\rho=\sum_C W_C^2/V_R .
\]

\(\rho\) 的分量是完整增广物理分量，不是 F5 中的 raw current 根分量。对一个固定常数 \(0<B<\infty\)，采用真实 RPF 行或其已允许的 precolor mask，并要求

\[
0\le j_R\le\min(B,\xi_R),\qquad m_R=E j_R\le M_B:=\min(B,3).
\]

该条件并不允许按颜色重新选择一个有利行；原 caps、guards、sources、已答 decrement、integrated hit probability 和普通未来均保留。隐藏的 \(j\) 留在给定 \(\beta\) 的真实条件分子内。改变观察强度时保持同一个 \(j_R\)。全部量均未除以 \(m_R\)；零质量直接置零。

## 3. 为什么第五池矩足够

已经支付的全实输入为 \(E X^5\le K_5^5\)。物理边缘恰有
\(\overline P_{q,\Omega}=\rho\,\mathcal B_{q,\Omega}\)，且真空律 \(E_{\mathcal B}\rho^n\le n!\)，故原 sourced 边缘满足 \(E_{\overline P}\rho^n\le(n+1)!\)。这个额外一阶不可删掉，也不可把边缘密度冒称为完整整数流或选后律的密度。

固定全部 pre-sign 数据后，两个磁化使用同一独立 fair first-sign 家族；固定相对颜色仅翻转系数。Cauchy 与二、四、八阶符号矩给出

\[
E_\epsilon |U|\le\rho,\qquad E_\epsilon U^2\le3\rho^2,\qquad
E_\epsilon U^4\le105\rho^4.
\]

在原完整概率上先用 \(j\le B\)，随后使用联合 Hölder/Cauchy，得到三个对所有实 \(R\ge1\) 统一的成本：

| 所需真实成本 | 已支付常数 |
| --- | --- |
| \(E[jU^4X^4]\) | \(K_B=105B K_5^4(21!)^{1/5}\) |
| \(E[jU^2X^3]\) | \(D_B=3B K_5^3(6!)^{2/5}\) |
| \(E[j\lvert U\rvert X^2]\) | \(T_B=BK_5^2\sqrt6\) |

前两项 Hölder 指数分别为 \(5/4,5\) 和 \(5/3,5/2\)，第三项用概率空间 \(L^4\le L^5\)。这些计算不需要 \(X\) 与 \(\rho\) 独立；只使用同一原概率上的已付边缘矩。固定有限阶、固定 B 才给出统一常数。

## 4. 整个矩阵与同一原标量

以真实选后条件矩阵 \(C_{zt}(\beta)=E_{Q_\beta}[U\sigma_z^1\sigma_t^2]\) 定义

\[
\mathcal H=\int\frac{\sum_{z,t\in E_\beta}w_zw_t C_{zt}^{\,2}}{\lambda_R^2}\,d\nu_j,
\qquad
\mathcal J=\int\frac{\sum_{z,t\in E_\beta}w_zw_t C_{zt}}{\lambda_R W_E}\,d\nu_j .
\]

WMJ 的每固定半径机制给 \(C_{zt}\ge0\)。在质量为 m 的原有序池对测度上，\(g=XC_{zt}\) 的一、二阶积分恰为 \(\mathcal J,\mathcal H\)，四阶积分受上述 \(K_B\) 控制。因此

\[
\mathcal J^2\le m\mathcal H,\qquad
0\le\mathcal H\le K_B^{1/3}\mathcal J^{2/3}.
\]

第二式没有额外 m 因子。由于 \(\mathcal H\) 是整个矩阵的量，WD 的全部 Hilbert–Schmidt 正交余项也得到控制。逐项非负不被改称新的半正定定理。

## 5. 实际观察的全实强度误差

令 \(\mathscr E(\alpha)\) 为原预测能量，\(\mathscr A(\alpha)\) 为同一可见观察上的最大有界测试响应，\(\mathscr R^{\rm quad}(\alpha)\) 为 WD 的实际二次符号测试，\(\mathcal B_j\) 为它的 Gaussian 双线性 \(L^1\) 系数。后者与真空律 \(\mathcal B\) 不同。

WD 的第一条实际成本不等式在每个实半径成立，然后才使用旧走廊常数。本批直接代入新成本，得到

\[
\left|\mathscr E(\alpha)/\alpha^2-\mathcal H\right|\le12eD_B\alpha,
\qquad
\max\!\left\{
|\mathscr A(\alpha)/\alpha-\mathcal B_j|,
|\mathscr R^{\rm quad}(\alpha)/\alpha-\mathcal B_j|
\right\}\le2T_B\alpha .
\]

原先的 recordwise Gaussian 比较同时给

\[
\mathcal J/3\le\mathcal B_j\le\sqrt{m\mathcal H}
 \le\sqrt{M_B}\,K_B^{1/6}\mathcal J^{1/3}.
\]

所以，对任意给定的趋于无穷的实半径族、同一个固定 B 的真实行族和任意速度趋零的确定性 \(\alpha_R>0\)，以下五者具有等价的严格正下极限性质：
\(\mathcal J\)、\(\mathcal H\)、\(\mathscr E/\alpha_R^2\)、\(\mathscr A/\alpha_R\) 和 \(\mathscr R^{\rm quad}/\alpha_R\)。
这证明了等价关系；其中任意一项的正下界仍须另外证明。

## 6. 完整方差余项仍保留

记原始完整余项
\(s_R=\delta_R+\operatorname{Var}_{\mathcal B_R}\rho_R\in[0,1]\)。
原行的 \(L^2\) 范数满足 \(B_{2,R}\le\min(B,\sqrt{3B})\)。FQE 在 \(q=2,p=20\) 的原非线性上界，配合每固定 R 下的强度极限，给出

\[
\mathcal H\le C_{20}B_{2,R}K_5^2\Psi_{20}(s_R)^2,\qquad
\mathcal J\le\sqrt{m_R C_{20}B_{2,R}}\,K_5\Psi_{20}(s_R).
\]

其中 \(C_{20},\Psi_{20}\) 完全沿用 FQE，且 \(\Psi_{20}(s)\to0\) 当 \(s\downarrow0\)。极限只在每个固定半径与固定行内取，不交换尺度极限。原四阶 deficit 消失不能自动删去完整 colored variance；CQA 的大分量坏事件预算尚须在同一真实族上支付。

## 7. 整审、真实接受与原件保留

当前 root 是 ARB 唯一新应用作者；完整非作者审者为 /root/blc_adoption_recovery。正式整审覆盖全部十五式、八组请求、全部未编号段落及整个候选，给出一票范围内通过；必改、阻塞、未解决异议和审稿修补贡献均为零。原作者于 23:01:31.796592 UTC 完成独立保存的实际接受。root 接收和作者自检不增加审稿票，来源审稿不累计作本批票数。

本批原样保留六个冻结包的 52 个原 resident 文件、207 项显式选定的原直接绑定及 42 条包外原对象路径，共 94 条原对象路径。全部原身份及原文件集合核对零差异。完整映射以两段 UTF-8 原字节和重建索引保存；不改原绝对路径、身份字段、pending 历史或来源作者。只接入显式直接数组，不把旧 freeze 的祖先阅读自动记到当前 actor。

前一 CWM 研究提交、真实回执、完整读回及并发更新恢复已完成，本批保留其实际结束观察。ARB 的远端提交、全部实际读回和其余 unit 保留情况由后续实际生成的发布回执记录；这里不预填成功。

## 8. 下一处必须支付的缺口

固定有界密度类已经有全实比较。接下来需要在原始临界系综、真实生成 prior 和真实 ordinary 记录下证明一个尺度统一的正 \(\mathcal J\)，或给出能够严格迫使相应原四阶 deficit 非消失的同场论证；局部逐项正性并不提供这个数值下界。若借助削薄、改变密度或路径恢复，还要支付隐藏选择造成的条件变化及被丢弃部分的真实成本。

全实高阶矩、严格次线性密度、实际整数流后验以及局部正响应的其他工作正在另行接入或整审，尚不是本批 ARB 的新前提。所有 unit 的结论按实际假设、证明与来源判断，其他 unit 的文件不作修改。原始非高斯共形标度极限问题仍为 OPEN。
