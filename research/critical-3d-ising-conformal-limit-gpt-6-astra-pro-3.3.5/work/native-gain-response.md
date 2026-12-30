# 原 native 预测增益的正时演化与零时条件三阶能量

2026-10-08 UTC，Ising 3.3.5，第十六批。作者：native_gain。状态：完整作者稿，尚待非作者复核。原三维临界 Ising 的非高斯共形全标度极限未解决。来源、阅读范围、实际执行和冻结身份见 [source](../input/native-gain-source.json)。

本稿完整读取并重建 unit 3.3.3 的 [NG 主稿][NG] 与 [完整非作者 review][NGR]。NG 对同一个真实 Gaussian/native 实验给出 \(J(t)\le J(0)+\rho^2t^2V/(1+\rho t)\)，其原 native 初始项来自 NP/NPR/NI。这里继续研究这个实际预测差，得到
\[
 e^{-2\rho t}J(0)\le J(t)
 \le J(0)+\min\!\left\{\frac{\rho A_0t^2}{2},\,
 V(\rho t-1+e^{-\rho t})\right\}.
 \tag{GN1}
\]
更强的版本保留真实删除图的两个非负扣除项。零时导数严格识别为原条件协方差的损失；零时二阶导数则是原 pins 下的条件三阶张量平方，加上一项不超过 \(6\rho^2J(0)\) 的非负误差。对原完整 Gaussian 源，这些是逐个实尺度的结论，未用 Binder 小性或 SQ。

GN1 的下界保留已有原硬记录能量，不证明这个能量有尺度一致的正下界。新上界只把 NG 的小强度系数一降低为二分之一，没有得到固定正强度的 Binder 一致恢复。原 native 单流奇分量、NW 的 sourced-plus-vacuum 删除分量、完整 Gaussian 预测的非线性优势以及本稿的条件三阶张量，是不同对象。

## 1. 固定有限原模型和完整观测

令 \(\mu\) 为任意有限、零场、自由边界两体铁磁 Ising law；所有耦合有限且非负。定义
\[
 X=\sum_i b_i\sigma_i,\qquad b_i\ge0,\qquad
 G_{ij}=E_\mu\sigma_i\sigma_j,\qquad F_i=\sum_jb_jG_{ij},
 \qquad V=EX^2>0.
 \tag{GN2}
\]
固定一个确定 \(\lambda>0\)，取原噪声率 \(q_i=b_i/\lambda\)，并记
\[
 Q=\operatorname{diag}(q_i),\qquad
 \rho=\frac{\max_iF_i}{\lambda},\qquad
 A_0=\sum_iq_iF_i^2\le\rho V.
 \tag{GN3}
\]
所有有限观察窗的结论也允许把窗外 \(q_i\) 置零而保留 \(F,V,\lambda,\rho\) 的完整源定义；证明只用 \(q_iF_i\le\rho b_i\)。原 native 应用最终使用全部原 \(q_i=b_i/\lambda\)。删除图或 pins 后不重新定义 \(\lambda\)。

几何记录 \(U\) 与原自旋样本及全部 Brownian noises **联合独立**。令 \(S=S(U)\) 是确定于几何的观察集合，保留
\[
 \mathcal H=\sigma(U,\sigma_S),\qquad
 dY_i(t)=\sqrt{q_i}\sigma_i\,dt+dW_i(t),\qquad
 \mathcal G_t=\sigma(Y_i(s):0\le s\le t,\ i\in\Lambda).
 \tag{GN4}
\]
每个 Gaussian 坐标都保留，包括已经属于 \(S\) 的坐标。全体几何 metadata 和失败 flags 仍在 \(\mathcal H\) 中。有限终点与历史等价于 spins 的信息：条件似然为
\(\exp\{\sum_i\sqrt{q_i}Y_i(t)\sigma_i-\frac t2\sum_iq_i\}\)，其余 Brownian bridge 独立于自旋。

沿用 NG 的实际增益
\[
 \begin{split}
 g(t)&=E|E[X\mid\mathcal G_t]|^2,\\
 g_{\mathcal H}(t)&=E|E[X\mid\mathcal H\vee\mathcal G_t]
                                  -E[X\mid\mathcal H]|^2,\\
 J(t)&=E|E[X\mid\mathcal H\vee\mathcal G_t]
                                  -E[X\mid\mathcal G_t]|^2.
 \end{split}
 \tag{GN5}
\]
原零均值及投影正交性给精确分解
\[
 J(t)=J(0)+g_{\mathcal H}(t)-g(t).
 \tag{GN6}
\]
下文所有期望都在这个实际实验中；不引入协方差相配的 Gaussian spin prior。

## 2. 同一个实际输出下的两层条件协方差

固定 \(t\) 和 Gaussian 输出。记
\[
 m_X=E[X\mid\mathcal G_t],\quad m_i=E[\sigma_i\mid\mathcal G_t],
 \quad c_i=\operatorname{Cov}(X,\sigma_i\mid\mathcal G_t).
\]
进一步固定 \(U=u\)，对实际条件 law \(\mu(\cdot\mid\mathcal G_t)\) 中的 pins 求平均。令
\[
 m_X^u=E[X\mid\sigma_{S(u)},\mathcal G_t],\quad
 m_i^u=E[\sigma_i\mid\sigma_{S(u)},\mathcal G_t],\quad
 a_i^u=\operatorname{Cov}(X,\sigma_i\mid\sigma_{S(u)},\mathcal G_t),
\]
\[
 R_i^u=\operatorname{Cov}_{\sigma_{S(u)}\mid\mathcal G_t}(m_X^u,m_i^u),
 \qquad j_u=\operatorname{Var}_{\sigma_{S(u)}\mid\mathcal G_t}(m_X^u).
 \tag{GN7}
\]
条件于输出后仍是原铁磁两体模型加任意实单点场。条件自旋均值随 pins 单调，\(b\ge0\) 使 \(m_X^u\) 同样单调；pins 的边缘 law 由 FKG 正关联。因此
\[
 R_i^u\ge0,\qquad
 E[a_i^u\mid U=u,\mathcal G_t]=c_i-R_i^u,\qquad
 \sum_i b_iR_i^u=j_u,\qquad E_{U,\mathcal G_t}j_u=J(t).
 \tag{GN8}
\]
中间式是实际 tower covariance，最后两式用 \(\sum_i b_im_i^u=m_X^u\)。pins 可以互相矛盾；这里只用共同背景下的条件单调性，未假定所有外场同号。

直接采用并核对 DSS Theorem 1.1 的 normalized single-pin 推论，得到
\[
 0\le c_i\le F_i,\qquad
 0\le a_i^u\le \widetilde F_{S(u),i}\le F_i,
\quad
 \widetilde F_{S,i}=\mathbf1_{i\notin S}
        \sum_{x\notin S}b_xG_{\Lambda\setminus S}(x,i).
 \tag{GN9}
\]
为检查这个应用，给定已删 pins 的图，在未 pin 的 \(i\) 上 binary regression 将 covariance 写成 \(\operatorname{Var}(\sigma_i)\) 乘 plus/minus 条件均值半差。DSS 允许所有共同场、共同 pins 有任意符号，半差不超过同一已删图的零场二点函数。乘上方差 \(\le1\)，再按 \(b_x\ge0\) 求和，即得 GN9；已 pin 的坐标 covariance 为零，无需除以零条件方差。此为 NG6 和 NI4–NI5 的已发表机制。

## 3. 新的双侧演化预算

有限条件 Bayes 公式与 Itô 等距给
\[
 g'(t)=E\sum_iq_ic_i^2,\qquad
 g_{\mathcal H}'(t)=E\sum_iq_i(a_i^U)^2,
\]
从而
\[
 \begin{split}
 J'(t)
 &=E_{U,\mathcal G_t}\sum_iq_i
     \left\{\operatorname{Var}_{\sigma_S\mid U,\mathcal G_t}(a_i^U)
       -2c_iR_i^U+(R_i^U)^2\right\}.
 \end{split}
 \tag{GN10}
\]
原输出边缘独立于 \(U\)，所以没有额外的 output-tilted geometry 权重。GN10 就是将 GN8 代入 \(E(a_i^U)^2-c_i^2\)。

定义两个非负的实际量
\[
 D(t)=E\sum_iq_ic_i(F_i-c_i),\qquad
 I(t)=E_{U,\mathcal G_t}\sum_iq_iF_iR_i^U.
 \tag{GN11}
\]
GN9 允许 \((a_i^U)^2\le F_ia_i^U\)，故
\[
 \boxed{\qquad
 -2\rho J(t)\le J'(t)\le D(t)-I(t)\le\rho g(t).
 \qquad}
 \tag{GN12}
\]
左侧由 GN10 丢掉两个平方非负项，再用 \(c_i\le F_i\)、\(q_iF_i\le\rho b_i\) 和 GN8。右侧第一步为
\[
 E[(a_i^U)^2\mid U,\mathcal G_t]-c_i^2
 \le F_i(c_i-R_i^U)-c_i^2.
\]
最后一步由 \(q_ic_i\le\rho b_i\) 与
\[
 \sum_i b_i(F_i-c_i)=V-\operatorname{Var}(X\mid\mathcal G_t),
 \qquad E\operatorname{Var}(X\mid\mathcal G_t)=V-g(t).
\]
这些恒等式解释了为何新误差是二阶：噪声之前 \(c_i=F_i\)，所以 \(D(0)=0\)。条件 pins 的协方差波动没有被假定非正。

同样使用 \(q_ic_i\le\rho b_i\)，原完整 Gaussian 增益满足
\[
 0\le g'(t)\le\rho\{V-g(t)\},\qquad g'(t)\le A_0,
 \quad
 g(t)\le\min\{A_0t,\ V(1-e^{-\rho t})\}.
 \tag{GN13}
\]
将 GN12 积分即得 GN1，并且对任意 \(0\le s\le t\)，有更一般的持留不等式
\[
 J(t)\ge e^{-2\rho(t-s)}J(s).
 \tag{GN14}
\]
这不是正时单调性。它只限制同一个 hard record 的额外预测能量下降的速度。

令 \(u=\rho t\)。对 \(u>0\)，\(e^{-u}<1/(1+u)\)，因此
\[
 u-1+e^{-u}<\frac{u^2}{1+u},\qquad
 u-1+e^{-u}=\frac{u^2}{2}+O(u^3).
 \tag{GN15}
\]
故 GN1 的 \(V\)-上界严格改进 NG9 最后一个标量上界，并在小 \(t\) 保留二分之一系数。若原 \(A_0<\rho V\)，GN1 的另一个上界继续保留这个信息。NG9 的完整矩阵式仍可能更强；本稿未废弃它。

### 3.1 持留下界的另一个直接检验

固定一个确定 \(S\)，令 \(f_S=E_\mu[X\mid\sigma_S]\)。它是增加函数。设
\(L_S(t)=E\operatorname{Cov}(X,f_S\mid\mathcal G_t)\)。过滤等式给
\[
 L_S'(t)=-E\sum_iq_ic_i\operatorname{Cov}(f_S,\sigma_i\mid\mathcal G_t)
 \ge-\rho L_S(t),
\]
因为 FKG 使最后的 covariances 非负，且其按 \(b_i\) 求和就是 \(\operatorname{Cov}(f_S,X\mid\mathcal G_t)\)。初值 \(L_S(0)=\operatorname{Var}(f_S)=J_S(0)\)。

测试函数 \(f_S-E[f_S\mid\mathcal G_t]\) 属于 \(\mathcal H\vee\mathcal G_t\) 对 \(\mathcal G_t\) 的正交补。它与 \(X\) 的内积为 \(L_S(t)\)，平方范数不超过 \(J_S(0)\)。Cauchy–Schwarz 因此给 \(J_S(t)\ge e^{-2\rho t}J_S(0)\)。零初值直接给非负性。对独立几何平均得到 GN1 下界。这一验证同样属于作者推导，不登记为非作者复核。

## 4. 保留原删除图的非负扣除项

用 GN9 中较小的 \(\widetilde F_{S,i}\)，而不放大成 \(F_i\)，定义
\[
 \begin{split}
 D_{\rm del}(t)&=E_{U,\mathcal G_t}\sum_iq_ic_i
                         (F_i-\widetilde F_{S,i}),\\
 I_{\rm del}(t)&=E_{U,\mathcal G_t}\sum_iq_i\widetilde F_{S,i}R_i^U.
 \end{split}
 \tag{GN16}
\]
它们都非负，且仍取原几何平均。完全相同的代数给
\[
 \boxed{\quad
 J'(t)\le D(t)-D_{\rm del}(t)-I_{\rm del}(t),\qquad
 J(t)\le J(0)+\rho\int_0^t g(s)\,ds
           -\int_0^t\{D_{\rm del}(s)+I_{\rm del}(s)\}\,ds.
 \quad}
 \tag{GN17}
\]
第二式中的正项可分别用 GN1 的两个显式正误差替代。这里保留的是实际删除自由图和实际 pins 预测 covariance；它不是 NW 中替代 spin law 的 likelihood 平方。

还可把一部分扣除写成显式小强度项。令
\[
 L_{\rm del}=\sum_iq_iF_i\{F_i-E_U\widetilde F_{S,i}\}.
 \tag{GN18}
\]
对 \(f_i(t)=Ec_i(t)\)，原过滤 covariance 演化和 GN9 给
\[
 -f_i'(t)=E\sum_jq_jc_j
        \operatorname{Cov}(\sigma_i,\sigma_j\mid\mathcal G_t)
 \le\sum_jq_jF_jG_{ij}\le\rho F_i.
\]
因此 \(f_i(t)\ge(1-\rho t)_+F_i\)。\(U\) 与原输出独立，故
\[
 D_{\rm del}(t)\ge(1-\rho t)_+L_{\rm del},\qquad
 J(t)\le J(0)+\frac{\rho A_0t^2}{2}
              -L_{\rm del}\left(t-\frac{\rho t^2}{2}\right)
 \quad(0\le t\le1/\rho).
 \tag{GN19}
\]
这个系数不被假定宏观为正。事实上，DSS 还给
\[
 0\le L_{\rm del}
 \le\rho E_U\{V-V_{\Lambda\setminus S}\}
 \le\rho J(0).
 \tag{GN20}
\]
最后一步因为给定 pins 的剩余方差不超过同一删除图零场方差。因此如果原 native 初始能量小，显式删除扣除也可能小。

这里 \(V_{\Lambda\setminus S}=\sum_i b_i\widetilde F_{S,i}\)，使用原系数在删除图上的限制，并对已删坐标补零。

并行保留 NG 的完整谱预算。置 \(a=Q^{1/2}F\)、\(K=Q^{1/2}GQ^{1/2}\)，NG2 给 \(0\preceq K\preceq\rho I\)，而 NG9 给
\[
 J(t)\le J(0)+tE_U\sum_iq_i\widetilde F_{S,i}^{\,2}
              -t\,a^{\mathsf T}(I+tK)^{-1}a.
 \tag{GN21}
\]
GN17、GN19 和 GN21 可以取最小值。GN21 是明确复用 NG 的旧结果；GN17 的真实扣除并没有凭空支付未知的临界几何成本。

## 5. 精确零时斜率

现在所有 covariances 条件于最初 hard record，尚无 Gaussian 信息。简记
\[
 a_i=\operatorname{Cov}(X,\sigma_i\mid\mathcal H),\quad
 d_i=F_i-Ea_i,\quad I_0=\sum_iq_iF_id_i,\quad
 E_i=F_i-a_i.
\]
GN8 给 \(d_i\ge0\)、\(\sum_i b_id_i=J(0)\)。GN9 给 \(0\le E_i\le F_i\)。于是
\[
 \boxed{\quad
 J'(0)=-2I_0+E\sum_iq_iE_i^2,
 \qquad I_0\le-J'(0)\le2I_0\le2\rho J(0).
 \quad}
 \tag{GN22}
\]
这是 GN10 在零场处的精确形式；也可直接由两种过滤能量的一阶导数相减得到。平方余项没有被删除。若查询率是完整 \(q_i=b_i/\lambda\)，则 \(J'(0)<0\) 当且仅当 \(J(0)>0\)：若后者为正，至少一个 \(b_id_i>0\)，此时 \(F_i\ge b_i>0\)，故 \(I_0>0\)。有限观察窗可遗漏该坐标，这个“当且仅当”不推广到任意截断查询。

因此原 finite native 硬记录最初总是降低其额外预测能量，而不是立即创造正的一阶增益。GN22 不限制后续正时导数的符号，也不允许把零时微分和大尺度极限交换。

## 6. 零时曲率与条件三阶张量

定义
\[
 C_{ij}^{\mathcal H}=\operatorname{Cov}(\sigma_i,\sigma_j\mid\mathcal H),
 \qquad T_{ij}^{\mathcal H}
   =\kappa_3(X,\sigma_i,\sigma_j\mid\mathcal H),
\]
\[
 \mathcal T_{\mathcal H}=E\sum_{i,j}q_iq_j(T_{ij}^{\mathcal H})^2,
 \quad B_0=\sum_{i,j}q_iq_jF_iF_jG_{ij},
 \quad B_{\mathcal H}=E\sum_{i,j}q_iq_j a_i a_j C_{ij}^{\mathcal H}.
 \tag{GN23}
\]
所有重复 \(i=j\)、source 与 pin 重合的项都保留。条件第三 cumulant 是在同一个实际 pin posterior 中取的 centered moment；它不是额外三条电流的权重。

对任意固定有限起始 spin law，条件 covariance 的过滤 SDE 为
\[
 dc_i=-\sum_jq_jc_j C_{ij}\,dt
          +\sum_j\sqrt{q_j}\kappa_3(X,\sigma_i,\sigma_j\mid\text{past})\,dI_j.
\]
因此 \(E\sum_iq_ic_i^2\) 的导数等于
\[
 E\sum_{i,j}q_iq_j\{\kappa_3(X,\sigma_i,\sigma_j\mid\text{past})^2
                      -2c_ic_jC_{ij}\}.
\]
原无 pins 的零场三阶 cumulants 全为零。由 GN6 得
\[
 \boxed{\qquad
 J''(0)=\mathcal T_{\mathcal H}+2(B_0-B_{\mathcal H}),\qquad
 0\le B_0-B_{\mathcal H}\le3\rho^2J(0).
 \qquad}
 \tag{GN24}
\]
从而
\[
 \mathcal T_{\mathcal H}\le J''(0)
 \le\mathcal T_{\mathcal H}+6\rho^2J(0),\qquad J''(0)\ge0.
 \tag{GN25}
\]

### 6.1 非负误差的证明

DSS 给 \(0\le a_i\le F_i\)、\(0\le C_{ij}^{\mathcal H}\le G_{ij}\)，故 \(B_{\mathcal H}\le B_0\) 逐项成立。定义
\(R_{ij}=G_{ij}-EC_{ij}^{\mathcal H} =E[E(\sigma_i\mid\mathcal H)E(\sigma_j\mid\mathcal H)]\ge0\)。则
\[
 \begin{split}
 B_0-B_{\mathcal H}
 &\le2\sum_iq_id_i\sum_jq_jF_jG_{ij}
        +\sum_{i,j}q_iq_jF_iF_jR_{ij}\\
 &\le2\rho\sum_iq_iF_id_i
        +\rho^2\sum_{i,j}b_ib_jR_{ij}
 \le3\rho^2J(0).
 \end{split}
\]
第一行按 \(F_i-a_i\)、\(F_j-a_j\)、\(G_{ij}-C_{ij}^{\mathcal H}\) 三部分展开；每一步只放大非负因子。没有主张每个随机矩阵 \(G-C^{\mathcal H}\) 在 Loewner 意义下非负。

### 6.2 单针的显式四阶展开

当 \(S=\{s\}\) 时，记 \(g_i=G_{is}\)、\(f=F_s\)。零场全局翻转给
\[
 a_i=F_i-fg_i,\qquad C_{ij}^{\mathcal H}=G_{ij}-g_ig_j,
\]
\[
 \boxed{\quad
 T_{ij}^{\mathcal H}
 =\sigma_s\{\kappa_4(X,\sigma_i,\sigma_j,\sigma_s)+2f g_i g_j\}.
 \quad}
 \tag{GN26}
\]
它由条件三阶 centered moment 直接展开，并对重合标签成立。因此单针的 \(\mathcal T\) 是这个**四阶项加明确 rank-one 项**的平方。原完整 native 集合通常含多针，不能把 GN26 直接平均成 TE 的三针平方能量。完整 native 的 \(\mathcal T_{\mathcal H}\) 仍要求真实多针条件 law。

## 7. 固定源下的微分与 Taylor 余项

GN24 首先是有限模型的精确恒等式。为使固定 Gaussian 源的完整记录 passage 不偷换导数，给一个有意粗糙但统一于 cutoff 的余项。令
\[
 W=\sum_i b_i,\qquad Q_* =\sum_iq_i.
\]
对任意有限的源、查询、pins、实时间 \(t\ge0\)，有
\[
 |J'''(t)|\le11520\,W^2Q_*^3,
\]
\[
 \left|J(t)-J(0)-tJ'(0)-\frac{t^2}{2}J''(0)\right|
 \le1920\,W^2Q_*^3t^3.
 \tag{GN27}
\]

证明只用有限 bounded filtering。对于 \(k\) 个后验矩的乘积 \(\prod_{r=1}^k m_{A_r}\)，Itô 生成元为
\[
 \sum_{r<s}\sum_iq_i
  (m_{A_r\sigma_i}-m_{A_r}m_{\sigma_i})
  (m_{A_s\sigma_i}-m_{A_s}m_{\sigma_i})
     \prod_{\ell\ne r,s}m_{A_\ell}.
\]
展开后系数绝对值总和至多乘上 \(4\binom{k}{2}Q_*\)，矩因子数至多增二。自 \(m_X^2\) 起，三次迭代的界为
\(4\binom22\,4\binom42\,4\binom62=5760\)，且始终只有两个含 \(X\) 的因子，乘积绝对值不超过 \(W^2\)。有、无 hard record 的两个能量相减给 \(11520\)，Taylor 积分余项再除以六。条件于任意 pin pattern 同样成立，故几何平均不改变常数。

GN27 在固定源时足以过 cutoff；它不是好的临界尺度余项。在原 full Gaussian 源上 \(Q_*=W_R/\lambda_R\)，所以归一余项系数为
\(1920 W_R^2(W_R/\lambda_R)^3/V_R\)。本稿没有得到它在 \(R\to\infty\) 时的统一小性。特别不能由 GN25 的非负曲率推断固定强度的非高斯正幅度。

## 8. 原 native law、完整源和全实尺度应用

### 8.1 原法则与已核对的初始桥

原 finite native law 先以
\(b_ab_bG_{ab}/V\) 抽取**有序物理端点**，再抽取一条边界为 \(\{a\}\triangle\{b\}\) 的 sourced current。\(S\) 是这条流的完整带 marks 的 odd-edge 分量。若 \(a=b\)，parity source 为空，但物理根仍保留，允许根孤立。所有正偶数 occupations 和其 metadata 可保留在 \(U\) 中；不能把 odd component 换成该流的正支撑或另加 vacuum 的完整分量。

本稿完整阅读 NP 及其 review、NI 及其 review，并重读本单元 NPR1–NPR9。所需原初始桥的有限重建是：确定 pin set \(T\) 的完整 posterior energy 不超过 sourced-plus-vacuum hitting budget，差为逐项非负的条件 partition-ratio 方差和。在一个原 native record 下，已发表的两个实际 inside-record 密度给
\[
 1-h=sE\alpha^2,\qquad1-r=sE(\alpha\beta),\qquad
 0<\alpha\le\beta\le1,\quad0\le s\le1.
\]
因此 \((1-r)^2\le s(1-h)\le1-h\)，即 \(h\le2r-r^2\)。\(s=0\) 分支直接取 \(h=r=1\)，不取无意义 quotient。原 law 的 \(Er=\delta=-\kappa_4(X)/(2V^2)\)，Jensen 给
\[
 J_{\rm nat}(0)\le\theta V,\qquad
 \theta=2\delta-\delta^2,\qquad0\le\delta\le1.
 \tag{GN28}
\]
这保留 NP/NA/HP/SV 的既有 switching 和 fixed-source localization 来源，不声称本稿重新审完全部祖先。NG 的初始 input 与 GN28 是同一个原完整 posterior bound。

### 8.2 固定实 \(R\) 的顺序

在原无限临界自由态上固定任意实 \(R\ge1\)，用
\[
 b_i=w_{R,i}=e^{-|i|^2/(2R^2)},\qquad
 \lambda_R=F_{R,0},\qquad q_i=w_{R,i}/\lambda_R.
\]
已核对 NI18 的 positive spectral measure 与离散 Gaussian Fourier positivity 论证给 \(F_{R,i}\le\lambda_R\)。有限自由外盒的受限完整源同样满足 \(F_{\Lambda,i}\le F_{R,i}\le\lambda_R\)，故 \(\rho_\Lambda\le1\)，而噪声分母一直是原 full \(\lambda_R\)。

对已经构造的无限 native law，先固定其完整 \(U\)，与原无限自旋及噪声联合独立。取有限 hard window \(S\cap K_m\) 和有限 Gaussian query window \(I_n\)，保留所有 \(U\)。给定 \(U\)，有限窗内仅有有限多可能的选中集合，所有 spin posterior 是有限 pins。

实际有限不等式始终对外盒中的完整受限源 \(w_R|_\Lambda\) 及原有限查询率应用。为证明其能量收敛，才以有限 target 支持近似；不把这个近似当成新的噪声标定。先以固定有限 target、pin、query 支持通过 free outer spin limit。有限 spin atoms 收敛，有限 pin pattern 的极限概率由有限能量严格为正；Gaussian 输出是有限个固定均值的混合，对 compact 输出作密度比收敛，尾部用 bounded target 与 Gaussian tails 控制。随后恢复固定 \(R\) 的完整源。其 \(\ell^1\) 尾使 \(X_R\) 逐配置一致近似，所有条件期望收缩；临时 target 截断不改变实际 query rates。有限外盒不重新按截断 source 设定 normalizer。

再令 \(m\to\infty\)，最后令 \(n\to\infty\)。各 posterior 的 squared norm 分别由增大 sigma-fields 的 \(L^2\) martingale 定理收敛；其差 \(J\) 不必对 \(n\) 单调。全 Gaussian noise 不要求属于 \(\ell^2\)。\(W_R<\infty\)、\(\sum_iq_i<\infty\)，GN27 对全部 cutoffs 一致，且一、二阶导数公式中的 cumulants 受 bounded \(X_R\) 与绝对可和的 \(q\) 支配；因此 GN22、GN24、GN25 及 GN27 的固定 \(R\) Taylor 界也通过。这是固定源的微分 passage，不交换 \(R\to\infty\) 与 \(t\downarrow0\)。

若只保留每个有限外盒自身的 native experiment，也可以先对它应用 GN1，再取数值 outer \(\limsup\)，使用固定 \(R\) 的二阶、四阶源矩收敛。这给相同标量上界，但单凭标量 moments 不构造完整无限 native geometry。使用实际无限 law 的较强陈述时，仍采用 NP §7 所述先 fixed-source current localization、再 summable ordered-endpoint mixture 的输入；辅助 vacuum 只负责 localization，最终积分掉。

### 8.3 原归一化的结论与剩余门槛

记 \(j_R=J_{{\rm nat},R}(0)/V_R\)。GN1、GN28 在每个实 \(R\ge1\) 给
\[
 \boxed{\quad
 e^{-2t}j_R\le\frac{J_{{\rm nat},G,R}(t)}{V_R}
 \le j_R+t-1+e^{-t}
 \le2\delta_R-\delta_R^2+t-1+e^{-t}.
 \quad}
 \tag{GN29}
\]
同一原 law 的固定 \(R\) 零时响应满足
\[
 0\le-\frac{J_R'(0)}{V_R}\le2\theta_R,
 \qquad
 0\le\frac{J_R''(0)-\mathcal T_{\mathcal H_R}}{V_R}\le6\theta_R.
 \tag{GN30}
\]
若已经指定某条原尺度子序列并且其 \(\delta_R\to0\)，则 GN29 给固定 \(t>0\) 的 limsup 至多 \(t-1+e^{-t}\)，再除以 \(t\) 后令 \(t\downarrow0\) 得零。它仍不说明每个固定正 \(t\) 的增益消失，也不证明这样的 Binder-vanishing 分支存在。

GN14 表明：任何已经建立的原 hard-record 正能量在有限噪声强度下仍有可比较的正能量。反过来，要从本路线证明非高斯幅度，仍须提供同一个原 native law 下足够强的正下界或条件三阶机制。GN24 把零时曲率的主要未知部分明确集中在 \(\mathcal T_{\mathcal H_R}\)；它不同于 TE 的无 pins 四阶平方核，不能因符号相似而换用。

NG13–NG15 的既有 conditional FKG envelope 可直接复用本稿的新上界：若 \(CX+F^\circ\)、\(CX-F^\circ\) 都增加，则 \(J_{F^\circ,\mathcal H}(t)\le C^2J_{X,\mathcal H}(t)\)。这提供正包络下的非线性上预算。GN14 的下界只对所声明的正线性 \(X\) 证明，本稿不把它扩展成任意 \(F^\circ\) 的下界。

## 9. 校准、失败记录和下一步

### 已执行的作者校准

1. [exact 程序](../check/batch16_native_gain_exact.py) 以原 spin atoms 的整数 Gibbs 权重和 Fraction 运算运行一次。10 个有限图、每图两种外加 normalizer，共 20 个 source/calibration；294 个 hard-set checks、2164 个 pin atoms。239 个完整 parity/root records 给原**单流** native law，其全部有序端点边缘和重复根质量均与 \(b_ab_bG_{ab}/V\) 完全相等。没有截断整数 occupations；所有 even occupations 按 hyperbolic 因子解析积分。
2. 同一程序对原有限 posterior 的 \(e^{z\sigma_j}\) 似然作二阶有理 jet，从 raw moments 计算 Gaussian generator，未调用第三 cumulant 公式作为该计算的实现。2184 个 generator 等式、58560 个逐项 normalized covariance 检查、2416 个单针四阶展开均完全通过。这是同一作者程序中的两种计算形式，不是独立作者复核。
3. [实际输出 quadrature](../check/batch16_native_gain_quadrature.py) 运行一次，在三种有限图、四个强度与实际 hard/native records 上做 88 个检查。15 和 25 阶 Gauss–Hermite 最大变化约 \(7.07\times10^{-3}\)，全部声明的不等式具有非负 margin，只有约 \(3.1\times10^{-16}\) 的浮点负零。这是经验稳定性校准；未作 interval 误差认证，高强度积分不称为精确数值。它导入作者 exact 程序的有限 law helper，也不算独立实现。

完整输出分别为 [exact result](../check/batch16_native_gain_exact_result.json) 与 [quadrature result](../check/batch16_native_gain_quadrature_result.json)。所有 finite couplings 都明示，未冒充三维 \(\beta_c\) simulation。零 source 坐标、断开图、空/全 pins、重复物理根都包括在 exact 记录中。

### 已排除或未闭合的方向

* 最初试图仅对 NG 的非负矩阵上界优化 \(t\)，反推删除能量与 \(J(0)\) 的关系；随后 GN20 给更直接的线性预算，不需要那个较弱的平方根反演。
* 正时 \(J'\le0\) 未证明。GN10 的 covariance 波动平方允许正贡献；DSS 只比较零场参考，并不把真实 signed Gaussian posterior 当成新的零场参考。已全读 peer ST 的 hard-set 非次模性反例；该反例否定更一般的 hard-set 捷径，但不被描述为本稿这个 Gaussian-time 单调性的反例。
* GN25 的非负曲率与 GN22 的负斜率不能直接产生一致正幅度。GN27 的明确 fixed-source remainder 随临界 source 规模恶化，记录这个限制而不交换极限。
* 本稿没有支付 \(\Xi_C(t)\)、其高阶矩或 NW 的 hit-subsum 正漂移。实际 \(J\) 的上界不推出更大 sufficient budget 的上界；没有将 sourced-plus-vacuum \(Q_X\) 换成单流 native law。
* 同批关于原三质量的未冻结候选只收到同行消息，没有在本稿中采用；完整 Gaussian cubic advantage 的独立研究也不作本文前提。

下一步可直接研究 GN24 的真实 \(\mathcal T_{\mathcal H_R}\)，或 GN17 中两个非负扣除的原测度平均；任何正下界必须保留完整 native geometry、原 spins 和原 \(q=w_R/\lambda_R\)。与之并行，零时到固定强度的 Taylor 预算需要比 GN27 更能反映 \(\rho\) 或原几何的信息。当前没有足以关闭这两项的估计。

## 来源边界

源固定于 `7404060d9785cf63ea89bda20f6b87b621e46131`。NG 及 review、NP 及 review、NI 及 review 都从该 ref 全文获取、逐字缓存 hash 与 Git blob 核对并完整阅读。NG1–NG17 的有限与 ordered-passage 内容已重建；本稿为 NG 的非作者读取者，但本稿自己的新结论需要另行非作者复核。NPR 是本单元旧稿，本次重读 1–205 行；没有把它的 572 行登记为本次全读。

DSS 的直接原始来源为 [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3)，本次阅读 finite setup、Theorem 1.1、Corollary 1.3 和 Remarks 1.2/1.4（渲染行 45–84），并据此重建 normalized pin 应用；未重新审查整篇双重归纳证明。v3 日期为 2022-03-28，网页单独的 2026 日期不当成新版本。

Forum #12 评论 `6059103301` 已全文阅读，NG 部分经正文核对后采用；同条评论中的 vacancy 部分不作本稿证明输入。额外缓存的 peer conditioned-hit-Hilbert 正文只读 1–140 行、posterior-covariance-deletion-drift 只筛查标题和公式标签，均未采用为前提。所有主来源、这些未采用阅读及实际执行的精确身份见 accompanying JSON；没有把缓存成功当成全文阅读。

[NG]: https://github.com/TheorySwampland/ising-model/blob/7404060d9785cf63ea89bda20f6b87b621e46131/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/quadratic-native-prediction-gain.md
[NGR]: https://github.com/TheorySwampland/ising-model/blob/7404060d9785cf63ea89bda20f6b87b621e46131/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-quadratic-native-prediction-gain.md
