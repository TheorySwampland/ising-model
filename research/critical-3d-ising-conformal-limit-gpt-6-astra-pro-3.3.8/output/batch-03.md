# Ising 3.3.8：第三批研究报告

日期：2026-10-09，Asia/Shanghai。对应研究时段为 2026-10-08 UTC。

**完整题面的联合命题仍未证明，也未被严格否定。** 本批完成了原模型中整条嵌套网格记录的统一近似，得到了预测源与随机条件方差的联合约束，并将接触质量的临界缺项落实为一个明确的 FK 质量加权逃逸量。固定纯幂振幅、物理尺度上的保留场收敛及全序列唯一性仍需要新的估计。

完整目标保持为 [input/problem.md](../input/problem.md) 指定的原三维临界自由态：固定 \(\Delta_\sigma\in(1/2,1)\) 与固定 \(c>0\)，全实网格上在 \(\mathcal S'\) 强拓扑中的全序列依分布收敛及全部固定实 Schwartz 混合矩收敛、非高斯性、完整 OS 公理与聚类、离对角光滑相关核，以及包括特殊共形变换的完整 Möbius 协变。以下结果没有替换状态、耦合或这一组量词。

## 1. 本批最主要的推进：整个网格层级只支付一次误差

沿用原态参考归一化
\[
 X_L(f)=\Gamma_L^{-1}\sum_x\sigma_x f(x/L),\qquad
 \Gamma_L^2=\operatorname{Var}\sum_x\sigma_x\psi(x/L),
 \qquad
 \Gamma_L^2\asymp L^3\chi_{\lfloor L\rfloor}.
\]
其中 \(\psi\) 是已经固定的非负光滑参考源，\(L\) 可取全部充分大的实数。令
\[
 \Sigma_r=\{x:\text{至少一个坐标属于 }r\mathbb Z\},\qquad
 \mathcal F_r=\sigma(\sigma|_{\Sigma_r}),\qquad
 P_r=E[\cdot\mid\mathcal F_r].
\]

对任意有限整除链
\[
 1=r_0\mid r_1\mid\cdots\mid r_J=s\le\lfloor L\rfloor,
\]
本批同时处理
\[
 (P_{r_0}X_L,\ldots,P_{r_J}X_L),
\]
不再逐层累加一个静态近似误差。给定最粗网格 \(\mathcal F_s\)，每个粗胞内的完整条件期望记录是一个反向 Hilbert 值鞅；不同粗胞的整条记录条件独立。Doob 最大不等式控制的是该记录的最大范数，因此不会出现层数 \(J\) 的额外因子。

逐粗胞把整条记录替换为匹配的高斯记录，得到
\[
 \left|E F((P_{r_i}X_L)_i)
       -E F((\widehat X_i)_i)\right|
 \le C\|D^3F\|_\infty
       q^{3/2}(s/L)^{3/2},
 \qquad q=\frac{\chi_s}{\chi_{\lfloor L\rfloor}}\le1.
 \tag{B3.1}
\]
导数范数使用“各层取最大值”的范数。常数不依赖 \(J\)，也不依赖中间插入了多少个整除网格。高斯记录精确匹配原记录的条件均值及全部跨层二点函数；其创新只在给定 \(\mathcal F_s\) 后独立。对有界 \(\mathcal F_s\)-可测插入以及任意固定混合矩，结论保持成立。[完整证明](../work/hierarchy-gaussianization-batch-03.md)

这也适用于整个分布场的加权负 Sobolev 实现，以及一个固定真实尺度区间内的 \(H^{K+1}\) 路径。后者给出预定有限阶数的物理尺度导数控制，但在区间内必须固定全部网格；没有对随 \(L\) 跳变的整数 \(r(L)\) 求导。

### 同时局部化所有层的噪声

令
\[
 \zeta_i(x)=P_{r_i}\sigma_x-P_{r_{i+1}}\sigma_x,\qquad
 K_i^{(s)}(x,y)=E[\zeta_i(x)\zeta_i(y)\mid\mathcal F_s].
\]
本批证明这些原模型条件核同时满足
\[
 K_i^{(s)}\succeq0,\qquad K_i^{(s)}(x,y)\ge0,\qquad
 \sum_iK_i^{(s)}=Q_s,
 \tag{B3.2}
\]
其中 \(Q_s(x,y)=\operatorname{Cov}(\sigma_x,\sigma_y\mid\mathcal F_s)\)。每个核局限在一个 \(r_{i+1}\)-胞内，全部核的行和共用一个预算
\[
 \sum_i\lambda_i^{(s)}(x)\le\chi_s,\qquad
 \lambda_i^{(s)}(x)=\sum_yK_i^{(s)}(x,y).
\]

于是
\[
 \operatorname{diag}\lambda_i^{(s)}-K_i^{(s)}\succeq0,
\]
其二次型是
\[
 \frac12\sum_{x,y}K_i^{(s)}(x,y)(b_x-b_y)^2.
\]
加入这些正协方差的独立高斯创新，可以把每层噪声局部化为在格点上条件独立、强度为 \(\lambda_i^{(s)}(x)\) 的随机高斯噪声。对权向量 \(v_x\)，全部层的精确误差预算是
\[
 \mathscr D=
 \frac12\sum_{i,x,y}K_i^{(s)}(x,y)\|v_x-v_y\|^2.
 \tag{B3.3}
\]
先求和再用 B3.2，使空间误差也没有 \(J\) 因子。对固定 Schwartz 探针，完整近似误差为
\[
 C\|D^3F\|_\infty q^{3/2}(s/L)^{3/2}
 +C\|D^2F\|_\infty q(s/L)^2.
 \tag{B3.4}
\]
整个分布场的这一空间局部化版本可在加权 \(H^{-h}\)、\(h>5/2\) 中实现；\(h>3/2\) 只足以支付不作空间局部化的构造。这个正则性区别没有被省略。[条件核、空间近似及完整证明](../work/hierarchical-local-noise-batch-03.md)

在固定最粗网格下，删除任意中间层只需合并连续创新，核及其行和精确相加。因此高斯记录和局部噪声记录在删除层级时都具有一致性。这一结论尚不比较两个不同终端网格的条件核。

例如取 \(L_j=2^j\)，将 \(s_j\asymp L_j/(1+j)\) 向下舍入为二的幂，并保留从 \(1\) 到 \(s_j\) 的全部二进网格。尽管层数为 \(O(j)\)，B3.4 的两项仍分别为
\[
 O(j^{-3/2}),\qquad O(j^{-2}),
\]
均可求和。原参考方差始终没有改变。

## 2. 预测源与随机条件方差的联合约束

这一部分限定于正参考源 \(X=X_L(\psi)\)，所以 \(\operatorname{Var}X=1\)。记
\[
 P=E[X\mid\mathcal F_r],\qquad
 Q=\operatorname{Var}(X\mid\mathcal F_r),\qquad
 D=1-Q.
\]
本节及下文的单网格估计记 \(q=\chi_r/\chi_{\lfloor L\rfloor}\)；第一节整条层级的 \(q\) 则使用终端半径 \(s\)。
DSS 的逐项上界直接给出 \(0\le Q\le1\)，而全方差公式给出
\[
 EP^2=ED.
\]
这些本来就成立的事实不计作新的方差尾估计。

新增的输入是对所有实数磁源 \(t\) 成立的条件压力控制。令
\[
 a_C=\chi_r\Gamma_L^{-2}\sum_{x\in C}\psi(x/L)^2,\qquad
 S=\sum_Ca_C^{3/2},\qquad \lambda=\frac23S.
\]
则
\[
 \left|\log E[e^{tX}\mid\mathcal F_r]
       -tP-\frac12t^2Q\right|
 \le\lambda|t|^3.
\]
结合原正源的 \(Ee^{tX}\le e^{t^2/2}\)，得到实际联合记录上的约束
\[
 \boxed{E\exp\!\left(tP-\frac12t^2D\right)
             \le e^{\lambda|t|^3},\qquad t\in\mathbb R.}
 \tag{B3.5}
\]
这不是关于给定 \(D\) 后 \(P\) 的条件高斯断言。

B3.5 给出一个实际的边界层估计：
\[
 \boxed{
 E\!\left[P^2\,\mathbf1_{\{Q\ge1-\delta\}}\right]
 \le C_\psi\left(
    \delta+\frac{\chi_r}{\chi_{\lfloor L\rfloor}}\frac rL
            \right),\qquad 0\le\delta\le1.}
 \tag{B3.6}
\]
更一般地，对 \(u>0\) 有
\[
 P(|P|\ge u,D\le\delta)
 \le2\exp\!\left[-\frac14
       \min\left(\frac{u^2}{\delta},
                  \frac{u^{3/2}}{\sqrt\lambda}\right)\right],
\]
并有全部固定 \(p>0\) 的联合矩界
\[
 E[|P|^p\mathbf1_{\{D\le\delta\}}]
 \le C_p(\delta^{p/2}+\lambda^{p/3}).
\]
尾界中 \(\delta=0\) 或 \(\lambda=0\) 按其极限解释，也可直接使用 B3.5 的指数优化式。
其含义是：在条件噪声几乎占满原方差的记录上，保留预测源必须相应变小。它不使 \(Q\) 自平均。

若 \(L\to\infty\) 且 \(r(L)=o(L)\)，于是 \(\lambda_L\to0\)，则在这种尺度选择的任意联合子列极限 \((P_*,D_*)\) 上，进一步有
\[
 E e^{tP_*-t^2D_*/2}\le1,
\]
以及对每个 \(a>0\)
\[
 E\!\left[
  \sqrt{\frac a{a+D_*}}
  \exp\!\left(\frac{P_*^2}{2(a+D_*)}\right)\right]\le1.
 \tag{B3.7}
\]
因此在 \(D_*=0\) 的事件上，\(P_*=0\) 几乎处处。有限尺度下对应的正积分核必须保留 \(-\lambda|t|^3\) 的阻尼；直接对增长的 \(e^{\lambda|t|^3}\) 作高斯积分会发散。

四阶方面，记各胞的条件累积量之和为 \(T_3,T_4\)，则
\[
 \kappa_4(X)
 =E[P^4-6P^2D+3D^2]+4E(PT_3)+ET_4.
\]
据此原正源 Lebowitz 不等式给出
\[
 E[P^4-6P^2D+3D^2]\le C_\psi q^{3/2}(r/L)^{3/2}.
 \tag{B3.8}
\]
这里没有丢掉混合项 \(E(PT_3)\)。全局自旋翻转只消去 \(ET_3\)，不消去这个混合项。

完整证明还保留了推理范围的反例：在满足极限指数恒等式的高斯披露模型中，\(Q\) 可以不确定，而且 \(\operatorname{Cov}(P^2,Q)\) 可正可负。这些比较模型不属于原 Ising 网格；它们说明 B3.5–B3.8 本身还不够选择唯一联合律。[证明及失败记录](../work/conditional-covariance-batch-03.md)

## 3. 振幅方向：接触质量的精确 FK 分解

上一批的正接触质量为
\[
 m_r=r^{-3}\sum_{x,y\in C_r}
          E\operatorname{Cov}(\sigma_x,\sigma_y\mid\mathcal F_r).
\]
本批在原无限体积 FK–Ising 律 \(\phi\) 中证明
\[
 \boxed{m_r=\mathfrak m_r+g_r,\qquad g_r\ge0,}
 \tag{B3.9}
\]
其中
\[
 \mathfrak m_r
 =r^{-3}E_\phi\sum_{K\subset C_r}|K|^2
 =E_\phi\!\left[
  |K(0)|\prod_{i=1}^3
    \left(1-\frac{\operatorname{span}_iK(0)+1}{r}\right)_+
           \right].
 \tag{B3.10}
\]
第一项是完全留在胞内的簇颜色方差；第二项是只观察网格自旋后，仍未揭示的边界簇几何贡献。若把完整 FK 几何也一并揭示，第二项会被删去。这两个观察记录不能互换。

对 \(R\le T\)，定义原 FK 的质量加权逃逸量
\[
 \mathcal E(R,T)
 =E_\phi[|K(0)\cap B_R|;\ K(0)\not\subset B_T].
\]
从簇的实际摆放因子直接得到
\[
 \boxed{
 m_r\ge\frac18\{\chi_R-\mathcal E(R,T)\},
 \qquad r\ge4T+2.}
 \tag{B3.11}
\]
因此，一个可具体追求的模型估计是固定半径比下的
\[
 \mathcal E(R,cR)\le(1-\eta)\chi_R
\]
或另一种对 \(g_r\) 的有效临界下界。这里 \(\eta>0\) 必须统一，不能随 \(R\) 消失。当前没有证明这一估计。普通根簇几乎处处有限只给固定 \(R\) 后 \(T\to\infty\) 的结论，不能支付同时增长的尺度。

B3.10 还给出 \(\mathfrak m_r\) 对全部整数 \(r\) 单调，以及旧结论 \(m_r\to\infty\) 的另一种证明；这不计作新的多项式增长率。稿件另外说明：仅保留双正有限程核的性质、有限程上界和同一个极限 \(G\)，仍可把质量任意延迟到更大的尺度标签。因此新的速率必须使用原 DLR 投影或质量局部化信息。[完整分解、检查和未解项](../work/contact-mass-batch-03.md)

## 4. 所有实磁源的响应与原胞更新的鞅括号

对任意固定实 Schwartz 探针，包括有符号探针，条件压力满足
\[
 K_r(t)=tM_r+\tfrac12t^2Q_r+\rho_r(t),\qquad t\in\mathbb R,
\]
\[
 |\rho_r(t)|\le\tfrac23S_r|t|^3,\quad
 |\rho_r'(t)|\le2S_rt^2,\quad
 |\rho_r''(t)|\le4S_r|t|.
 \tag{B3.12}
\]
这些是对所有真实边界及全部实源成立的确定性误差；没有藏在常数里的 \(e^{Ct^2}\) 因子。证明在每个实倾斜后继续使用 DSS，上界 \(|K_r'''|\le4S_r\) 再积分。

真磁源倾斜与条件高斯化倾斜在同一个网格边缘上的两种相对熵均满足
\[
 D(\pi_t\Vert\widehat\pi_t),\
 D(\widehat\pi_t\Vert\pi_t)
 \le\frac29 S_r^2|t|^6.
 \tag{B3.13}
\]
这是同一网格空间上的比较；不声称离散完整场与连续高斯替代场之间有有限相对熵。嵌套网格的条件指数压力是精确反向鞅，其二次近似误差只依赖链的两端。

还构造了一个辅助过程：固定已观察网格，每个实际条件胞以速率一整体重采样。对其中心源 \(U(t)\)，
\[
 N_T=U(T)-U(0)+\int_0^TU(t)\,dt
\]
是鞅，并有精确括号公式及误差
\[
 E[(\langle N\rangle_T-2TQ_r)^2\mid\mathcal F_r]
 =2(T-1+e^{-T})\sum_C\operatorname{Var}(U_C^2\mid\mathcal F_r)
 \le32(T-1+e^{-T})\sum_Ca_C^2.
 \tag{B3.14}
\]
后者是
\[
 O\!\left((T\wedge T^2)q^2(r/L)^3\right).
\]
它把随机条件方差实现为实际胞更新的 Dirichlet 形式与集中的鞅括号。集中中心仍然是随机 \(Q_r\)。该辅助重采样时间没有被解释为物理尺度或单自旋 Glauber 时间。[压力、熵与括号证明](../work/source-response-batch-03.md)

## 5. 一个已经排除的原模型错误捷径

正确的塔式公式是
\[
 \operatorname{Cov}(P_r\sigma_x,P_r\sigma_y\mid\mathcal F_t)
 =Q_t(x,y)-E[Q_r(x,y)\mid\mathcal F_t],
 \qquad r\mid t.
\]
中间的条件期望不能删除。

这个区别在原三维临界模型中可严格看见。取 \(x=(1,1,1)\)，将 \(C_4=\{1,2,3\}^3\) 的 54 个外邻接边界自旋全固定为正，将三个内部细网格点 \((2,1,1),(1,2,1),(1,1,2)\) 固定为负。这个 57 自旋事件具有至少
\[
 (1+e^{12\beta_c})^{-57}>0
\]
的原态概率。在细网格下，\(x\) 是三正三负邻居的单胞，故 \(Q_2(x,x)=1\)；在粗网格下，它属于全正边界的有限胞，均值 \(m_x^+>0\)。于是
\[
 Q_4(x,x)-Q_2(x,x)=-(m_x^+)^2<0.
\]
因此，原模型中两个实际条件协方差的直接差确实可能不是正半定的。新的层级核保留正确条件期望，从而避免这个错误。该反例只否定一个具体噪声耦合捷径，不否定共形极限。[HL25–HL26 的证明](../work/hierarchical-local-noise-batch-03.md)

## 6. 证据、独立复核和保存范围

五份核心证明各有完整的非作者推导复核。参与上一批前置定理或本批压力前置定理的审稿人，均明确披露相应角色；不把作者自检记作独立复核。

| 本批证明 | 完整复核 |
| --- | --- |
| 接触质量与原 FK 内簇 | [root 复核](../msg/review-contact-mass-batch-03.md) |
| 全实源压力、熵与重采样括号 | [root 复核](../msg/review-source-response-batch-03.md) |
| 任意长度网格记录高斯化 | [FK 分支复核](../msg/review-hierarchy-gaussianization-batch-03.md) |
| 条件创新核与全部层的空间局部化 | [接触质量分支复核](../msg/review-hierarchical-local-noise-batch-03.md) |
| \(P,Q\) 联合指数与四阶预算 | [源响应分支复核](../msg/review-conditional-covariance-batch-03.md) |

新增的四项定向检查均采用精确有理数，不作临界指数拟合：

| 检查对象 | 记录 |
| --- | --- |
| 九自旋、\(1\mid2\mid4\mid8\) 条件层级的支持、核正性、正交、二点函数及合并层级 | [5,079 个断言通过](../check/hierarchical-local-noise-result.json) |
| 原自旋与 FK/颜色条件方差分解、不同观察记录及簇摆放因子 | [338 个断言通过](../check/contact-mass-fk-result.json) |
| 有符号倾斜、整胞生成元、平方跳率、中心平方特征函数及两胞组合 | [900 个断言通过](../check/source-response-reset-result.json) |
| 新联合四阶恒等式及限制例的精确代数 | [186 个断言通过](../check/conditional-covariance-result.json) |

合计 6,503 个新增精确断言。它们校准新的有限恒等式与范围；原三维无限临界结论依赖正文解析证明。没有因完整目标仍未解决而重复旧数值扫描。

[本批来源账本](../input/batch-03-source-ledger.json) 固定实际远端提交、读取的 blob、采用或未采用的范围及新稿身份。[研究决策与失败记录](../msg/batch-03-attempts-and-source-intake.md) 保留了已排除的方差尾误判、原始条件协方差相减、不同观察记录混同等尝试。旧论文、题面和其他 unit 保持原状；初始草稿文件名作为明确的来源指针保留。

## 7. 原目标还差什么，下一批如何接续

本批把跨网格的条件依赖保留得更完整，也避免了层数累积误差。物理尺度方向仍需单独推进。

对固定纯幂，上一批将原态
\[
 k(t)=\frac{d}{dt}\log\Gamma_{e^t}
\]
的曲率转移到保留场与正卷积核，并给出可支付的误差。一个充分的闭合目标仍是相应保留曲率的
\[
 \int^\infty(1+t)|\mathcal C_{\mathrm{ret}}(t)|\,dt<\infty.
\]
本批没有证明这个积分，也没有用普通可求和近似误差代替它。仅有比例极限或慢变因子控制仍不等同于固定纯幂；所需指数的严格范围也必须核实。

继续的第一项是 B3.11 的原 FK 质量加权局部化，或边界簇几何项的独立增益，用于把接触质量与实际物理半径相联系。第二项是 B3.5–B3.8 在 \(D\) 不接近零的区域所留下的联合响应：需要新的 Ising 结构控制随机强度、预测源及其随物理尺度的变化。第三项才是将这些原模型估计送回纯幂振幅和全序列场律的原有归约。

这些是具体未解估计，不是已证明结论。后续应使用本批完整条件层级作为共同对象，避免再次丢掉其随机协方差，或仅重复已经支付的胞内近似。

