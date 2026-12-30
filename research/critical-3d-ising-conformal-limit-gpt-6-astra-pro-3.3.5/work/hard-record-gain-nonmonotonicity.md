# 三点铁磁模型中固定 hard 记录的 Gaussian 时间额外增益可以回升

2026-10-08 UTC。Ising 3.3.5，作者 concurrency_audit。**已通过 peer_survey_b 的[完整非作者复核](review-hard-record-gain-nonmonotonicity.md)。** 原三维临界 Ising 的非高斯共形全标度极限仍未解决。

本稿给出一个完全有限、零场、自由边界、两体铁磁反例：对非负线性目标、与原自旋独立的确定 hard 集合，以及原目标比例率 \(q_i=b_i/\lambda\)，[GN](native-gain-response.md) 的实际额外预测能量 \(J(t)\) 未必随 Gaussian 时间非增。反例只用三点、两个固定有限耦合，且可取 \(\rho=1\)。证明使用有限 Bayes 恒等式、一个有理正斜率和 Gaussian 分类尾，不用浮点求积。

这是对一个候选通用捷径的否定。它没有否定 GN14 的指数持留，也没有否定 \(J'(t)\le C\rho J(t)\) 这种仍可能成立的较弱上界；没有证明原 native 平均自身非单调。目标系数和时间具有很大分离，不能将本例写成三维临界 Gaussian 源在固定强度下的反例。

## 1. 实际实验和明确有限参数

图为三个顶点 \(0,A,H\)，仅有边 \(0A,0H\)。令
\[
 T=\sigma_0,\qquad A=\sigma_A,\qquad B=\sigma_H,
 \qquad \tanh J_{0A}=r=\frac9{10},\qquad
 \tanh J_{0H}=s=\frac12.
 \tag{NM1}
\]
因此 \(e^{2J_{0A}}=19\)、\(e^{2J_{0H}}=3\)，两耦合均有限且为正。外场为零，free boundary。等价的原树自旋表示是：\(T\) 公平，\(A=T\epsilon_A\)、\(B=T\epsilon_H\)，其中三者 \(T,\epsilon_A,\epsilon_H\) 独立，\(E\epsilon_A=r\)、\(E\epsilon_H=s\)。这是原 Gibbs law 的精确坐标表示。

取目标和固定 hard 集合
\[
 X_M=T+MA,\quad b=(1,M,0),\quad S=\{H\},\quad
 \mathcal H=\sigma(B),\qquad M\ge1.
 \tag{NM2}
\]
集合 \(S\) 确定，故其几何当然独立于原 spins 和全部 noises；不声称 hard 值 \(B\) 独立于目标。

原零场响应为
\[
 F_0=1+Mr,\qquad F_A=M+r,\qquad F_H=s(1+Mr).
\]
故令
\[
 \lambda_M=M+r=\max_iF_i,\qquad
 q=(1,M,0)/\lambda_M,
 \qquad \rho=\max_iF_i/\lambda_M=1.
 \tag{NM3}
\]
这是 GN2–GN4 的完整目标比例率；零目标系数和对应纯噪声坐标由 GN 允许。原 normalizer 在有、无 hard 记录之间始终不变。

在同一个自旋样本上观测全部坐标
\[
 Y_i(t)=\sqrt{tq_i}\,\sigma_i+Z_i,
\]
并令 \(\mathcal F_t=\sigma(Y_i(t):i=0,A,H)\)。所有 \(Z_i\) 是独立标准正态，并与原 spins 独立。定义
\[
 J_M(t)=E\left|E[X_M\mid\mathcal F_t,B]
                     -E[X_M\mid\mathcal F_t]\right|^2.
 \tag{NM4}
\]
时间一致的 Brownian 版本与这个终点实验等价。

**明确反例参数**是
\[
 M=10^7,\qquad
 \tau_1=\frac1{20000},\quad \tau_2=\frac1{10000},\qquad
 t_j=\lambda_M\tau_j.
 \tag{NM5}
\]
即 \(t_1=500.000045\)、\(t_2=1000.00009\)，均为 \(\rho=1\) 标定中的有限时间。本稿证明
\[
 \boxed{\quad J_M(t_2)-J_M(t_1)>10^{-6}-2\,10^{-60}>0.\quad}
 \tag{NM6}
\]

## 2. 实际偏置二值实验中的正斜率

先把 \(A\) 精确揭示。这一步目前只定义比较实验，随后用有限误差返回 NM4。给定 \(A=a\)，原中心自旋的均值为 \(ar\)，而 \(B=T\epsilon_H\) 的原边噪声 \(\epsilon_H\) 仍独立于 \(T,A\) 和 Gaussian noise。

若中心已有条件均值 \(m\)，再揭示 \(B\)，有限二值回归给
\[
 P(B=\eta)=\frac{1+s\eta m}{2},\qquad
 E[T\mid B=\eta]=\frac{m+s\eta}{1+s\eta m},
\]
\[
 k_s(m):=\operatorname{Var}(E[T\mid B])
       =\frac{s^2(1-m^2)^2}{1-s^2m^2}.
 \tag{NM7}
\]
这个二值 gain 公式已出现于 unit 3.3.3 的 ST4，本文明确复用并由上述 Bayes 式重推；新增用途是下面的目标比例率 Gaussian 时间反例。

在知道 \(A\) 的条件下，对中心用率一 Gaussian 过滤。记
\[
 m_\tau=E[T\mid A,\sqrt\tau\,T+Z],\qquad
 j(\tau)=E k_s(m_\tau).
 \tag{NM8}
\]
相应时间一致创新方程为
\[
 dm_\tau=(1-m_\tau^2)dI_\tau,
\]
其中 \(I\) 是在包含 \(A\) 的实际观测 filtration 下的 Brownian innovation。初值为 \(m_0=rA\)，对 \(A=\pm1\) 的两种情况，奇偶对称给同一能量。于是对光滑 \(f\)，
\[
 \frac d{d\tau}E f(m_\tau)
 =E\left[\frac12(1-m_\tau^2)^2f''(m_\tau)\right].
 \tag{NM9}
\]
这也能从两个原 spin atoms 的 Bayes likelihood 直接求导，不假定原自旋为 Gaussian。

当 \(s=1/2\)，有特别简单的有理式
\[
 k(m)=\frac{(1-m^2)^2}{4-m^2}
      =-m^2-2+\frac9{4-m^2},
\]
\[
 k''(m)=-2+\frac{18(4+3m^2)}{(4-m^2)^3},\qquad
 g(m)=\frac12(1-m^2)^2k''(m).
 \tag{NM10}
\]
由 NM9，\(j'(\tau)=E g(m_\tau)\)。在原偏置 \(r=9/10\) 处，
\[
 \boxed{\quad
 j'(0)=g(r)=\frac{9172375001}{324617590000}>\frac7{250}>0.
 \quad}
 \tag{NM11}
\]
正斜率来自实际平均，不是选择了一个不支付概率的稀有 pin pattern：\(A=+1\) 和 \(A=-1\) 各有概率 \(1/2\)，所得斜率相同。

一个独立的有限 atom 校准是：给定 \(A=+1\)，\((T,B)=(+,+),(+,-),(-,+),(-,-)\) 的整数权重分别为 \(57,19,1,3\)，总和 80。故 \(B=\pm1\) 的概率是 \(29/40,11/40\)，中心 posterior 均值是 \(28/29,8/11\)。Gaussian 率一作用于中心，所以直接由两层 MMSE 导数得到
\[
 j'(0)=\frac{29}{40}\left(1-\left(\frac{28}{29}\right)^2\right)^2
       +\frac{11}{40}\left(1-\left(\frac8{11}\right)^2\right)^2
       -\left(1-\left(\frac9{10}\right)^2\right)^2,
 \tag{NM12}
\]
它逐有理数等于 NM11。

### 2.1 一个明确时间区间的正余量

所有分母在 \([-1,1]\) 上至少为 3。直接微分给
\[
 k'''(m)=\frac{216m(4+m^2)}{(4-m^2)^4},
\]
\[
 k^{(4)}(m)=\frac{216(4+3m^2)}{(4-m^2)^4}
       +\frac{1728m^2(4+m^2)}{(4-m^2)^5}.
\]
其中 \(k''\) 偶且在 \([0,1]\) 递增，其端点值为 \(-7/8,8/3\)。因此
\[
 |k''|\le\frac83,\qquad
 |k'''|\le\frac{40}3,\qquad
 |k^{(4)}|\le\frac{488}9.
\]
写 \(u=1-m^2\)，则
\[
 g''(m)=(-2+6m^2)k''(m)-4mu\,k'''(m)
                         +\tfrac12u^2k^{(4)}(m).
\]
用 \(|m|,u\le1\) 得 \(|g''|\le820/9\)。再对 NM9 用 \(f=g\)，得到全时间粗界
\[
 |j''(\tau)|\le\frac{410}9<46.
 \tag{NM13}
\]
这里只对一个 bounded 二值目标和率一单坐标求导，常数不含 \(M\)。所有被求导函数及必要导数在紧区间有界，故有限时间期望和积分合法。

NM11–NM13 给
\[
 j'(\tau)>\frac7{250}-46\cdot10^{-4}>\frac1{50}
       \qquad(0\le\tau\le10^{-4}).
\]
因此对 NM5 的两时刻，
\[
 \boxed{\quad j(\tau_2)-j(\tau_1)>\frac1{50\cdot20000}=10^{-6}.\quad}
 \tag{NM14}
\]

## 3. 从有限 Gaussian 记录到 hard A 的定量误差

下面的二值补揭引理仅用条件方差和 Gaussian 分类，不用铁磁性。

设 \(|X|\le W\)、\(A\in\{-1,1\}\)，\(\mathcal F\) 为已有记录，\(\mathcal K\) 为任意额外记录。令
\[
 K_A(\mathcal F;X)=E|E[X\mid\mathcal F,A]-E[X\mid\mathcal F]|^2.
\]
在 \(\mathcal F\) 下写 \(p=P(A=+1\mid\mathcal F)\)，两个条件目标均值为 \(x_+,x_-\)。则
\[
 K_A(\mathcal F;X)=E[p(1-p)(x_+-x_-)^2]
 \le4W^2 E\min(p,1-p).
 \tag{NM15}
\]
若已有记录含 \(Y_A=\sqrt u A+Z_A\)，其中 \(Z_A\) 独立于全部原变量，则使用分类器 \(\operatorname{sign}Y_A\) 得 Bayes error 上界
\[
 E\min(p,1-p)\le\Phi(-\sqrt u)\le e^{-u/2}.
\]
最后一步为标准 Chernoff 界：\(P(Z\ge\sqrt u)\le\inf_{v\ge0}e^{-v\sqrt u+v^2/2}=e^{-u/2}\)。增加 \(\mathcal K\) 后仍可使用同一分类器。因此两个量 \(K_A(\mathcal F;X)\)、\(K_A(\mathcal F\vee\mathcal K;X)\) 均落在区间 \([0,4W^2e^{-u/2}]\)。

由 MMSE 或正交投影分解，hard \(\mathcal K\) 的有、无 A 增益之差恰为
\[
 \begin{split}
 &E|E[X\mid\mathcal F,\mathcal K]-E[X\mid\mathcal F]|^2
  -E|E[X\mid\mathcal F,A,\mathcal K]-E[X\mid\mathcal F,A]|^2\\
 &=K_A(\mathcal F;X)-K_A(\mathcal F\vee\mathcal K;X).
 \end{split}
 \tag{NM16}
\]
所以差的绝对值至多 \(4W^2e^{-u/2}\)，不需要把两个相同上界相加。

将此用于 NM2–NM4，在 \(t=\lambda_M\tau\) 时，有
\[
 Y_0=\sqrt\tau T+Z_0,\qquad Y_A=\sqrt{M\tau}A+Z_A,
\]
而 \(Y_H\) 是无信息纯噪声。补揭 A 后，\(MA\) 在两层预测中抵消；给定 A，\(Y_A\) 与其余 spins 和 \(Y_0\) 条件独立。因此 NM16 第二个能量**严格等于** NM8 的 \(j(\tau)\)，不是近似。

取 \(W=M+1\)、\(u=M\tau\)，得到
\[
 \boxed{\quad
 |J_M(\lambda_M\tau)-j(\tau)|
 \le4(M+1)^2e^{-M\tau/2}.
 \quad}
 \tag{NM17}
\]
这一步支付了很大的目标系数 \(M\)，没有把 \(MA\) 的残余风险无故丢弃。

当 \(M=10^7\)、\(\tau\ge\tau_1\) 时，\(M\tau/2\ge250\) 且 \(4(M+1)^2<10^{15}\)。由 \(e>2\)、\(2^{10}>10^3\)，
\[
 4(M+1)^2e^{-M\tau/2}
 <10^{15}2^{-250}<10^{-60}.
 \tag{NM18}
\]
把 NM14 和两次 NM18 合并即得 NM6。所有参数均有限，故这不是只在无穷目标系数或 hard Gaussian 极限中存在的反例。

有限 Gaussian mixtures 的能量在 \(t>0\) 光滑。因此 NM6 还保证 \((t_1,t_2)\) 内至少存在一点 \(J_M'(t)>0\)。本文没有用未经误差认证的数值定位该点。

### 3.1 全部目标系数严格正的扩展

GN 允许非负目标系数，故 NM2 已在其范围内。若另要求每个系数严格正，可取 \(b_\epsilon=(1,M,\epsilon)\)、\(\epsilon>0\)，以原 \(\lambda_\epsilon=\max_i(Gb_\epsilon)_i\) 标定，并取时间 \(t_j(\epsilon)=\lambda_\epsilon\tau_j\)。对这个固定有限图、固定 M 和有限两时刻，Bayes energies 对目标系数和 channel 均值连续，包括从零 query rate 逼近。理由是有限正 Gaussian mixtures 在 compact 输出上逐点连续，尾部由有界目标和 Gaussian 尾控制。NM6 有严格正余量，故所有足够小的正 \(\epsilon\) 仍给反例。本节只给严格正系数的存在邻域，不登记一个未经定量计算的显式 \(\epsilon\)。

## 4. 与 current 命中曲率的区别

### 4.1 此反例没有否定 NW14

实际 hard 增益 \(k_s(m)\) 与 current 命中上界是不同函数。在已经精确 pin A 的两点模型 \(0-H\) 中，中心背景场为 \(\pm\operatorname{arctanh}r\) 加 Gaussian 场，记其中心均值仍为 \(m\)。

对中心目标 T，命中 \(\{H\}\) 的唯一根分量是 \(C=\{0,H\}\)。双 sourceless current 的内部连通权为 \(W_{TT}(C)=\sinh^2J_{0H}\)，而 normalized partition 是 \(Z_{0H}(h)=\cosh J_{0H}\cosh h\)。因此该命中项为
\[
 \mathcal H_h(\{H\})=\frac{\sinh^2J_{0H}}{
                          \cosh^2J_{0H}\cosh^2h}
                       =s^2(1-m^2).
 \tag{NM19}
\]
它在率一中心 Gaussian 过滤下满足
\[
 \frac d{d\tau}E\mathcal H_h(\{H\})
 =-s^2E(1-m_\tau^2)^2\le0,
\]
同时 \(E k_s(m_\tau)\) 在 NM14 的区间严格增加。上界下降并不强迫下方的实际增益也下降。故这里没有把 ST 的 hard-set 非次模性或 NM6 的实际时间非单调性误写成 NW14 指定 current 子和的正漂移。

### 4.2 A2 中 query 坐标已在命中集内的限域观察

沿用 [NW3、NW14](native-witness-response.md) 及 CL19 的有限 signed-field current 分组。固定除 \(h_i\) 外的场，用 \(m_i\) 参数化；对 \(C\not\ni i\)，令
\[
 r_C(h)=\alpha_C+\beta_Cm_i.
\]
若 \(i\in T_\mathrm{hit}\)，则每个避开 \(T_\mathrm{hit}\) 的 C 也避开 i。总 current 和等于 \(\operatorname{Var}_hX\)，其 \(m_i^2\) 系数是
\[
 -d_i(X)^2,\qquad
 d_i(X)=\tfrac12\{E[X\mid\sigma_i=+1]-E[X\mid\sigma_i=-1]\},
\]
因为 conditional variances 对 \(m_i\) 仿射，而两点条件均值的方差为 \((1-m_i^2)d_i(X)^2\)。从总和减去避命中集的仿射平方项，精确得到
\[
 \boxed{\quad
 A_2^{T_\mathrm{hit},i}
 =-d_i(X)^2-
   \sum_{C:C\cap T_\mathrm{hit}=\varnothing}W_X(C)\beta_C^2\le0,
 \qquad i\in T_\mathrm{hit}.
 \quad}
 \tag{NM20}
\]
因此 NW14 的这一部分 queries 有非正漂移。真正未由该论证支付的部分是 \(i\notin T_\mathrm{hit}\)：被减去的避命中集 current 项此时也可能含 i，拥有负二次系数。NM20 是从既有有限恒等式直接得到的限域观察，不主张一般 \(A_2\le0\) 或方法优先权。

## 5. 研究边界与失败记录

1. **被否定的命题**：所有有限零场 pair-ferromagnet、非负线性目标、独立 hard 集合、完整 \(q=b/\lambda\) 查询下，实际额外增益 \(J(t)\) 全时间非增。NM6 给它的明确三点反例。
2. **仍未决定的命题**：通用的 \(J'(t)\le C\rho J(t)\)；一般 \(i\notin T_\mathrm{hit}\) 的 NW14 曲率；原 ordered-source native hard 集合平均的特殊全时间符号。反例中的 hard set 固定为一个叶子，不是原 native 分量抽样律。
3. **未受影响的旧结论**：GN12 的 \(-2\rho J\le J'\le\rho g\)、GN14 指数持留、GN22 原零时非正斜率。本例回升发生在噪声已经高精度揭示一个主要目标坐标后，原零场被实际 posterior 转成偏置背景。它不要求 GN22 在零时失效。
4. **临界范围**：本例的两条不等耦合、三点图、大目标权重及 \(t\asymp M\) 时间不等于题面的 \(\mathbb Z^3\) 最近邻临界 Gaussian 源。它只清除一个过强的通用证明捷径，不给 Binder 正幅度、固定纯幂标度极限或共形协变。
5. **计算范围**：只做明示八个原 Gibbs atoms 和解析有理常数的校准；没有随机图搜索、没有重复旧 2386 个 signed-field screen，也没有 Gauss–Hermite 精度被误当严格证书。初次调用 SymPy 因环境未安装而失败；最终证明和校准仅需 Python 标准库 Fraction。

## 来源与读取范围

本稿自己证明 NM1–NM18；NM7 明确复用并重推 ST4。NM19 是明示两点 current 的直接计算。NM20 以已发表 NW3 current 恒等式为输入，随后只用有限条件方差与仿射 ratio 代数；不登记对该 current switching 祖先链的新全审。

| 实际读取材料 | 固定身份与范围 | 用途 |
| --- | --- | --- |
| 本 unit [native-gain-response.md](native-gain-response.md) | 当前固定 main `859a3c951396457ab5c9139b4f4fe0d29161fcdc`；Git blob `ac90a252703381f36e13c6a0771c3b250991ff28`，26158 bytes；直接读取 GN1–GN29 和来源边界 | 固定原实验、q 比例率与未证全时间符号。未把旧稿的其他 primary-source 阅读登记为本稿阅读。 |
| 本 unit [native-witness-response.md](native-witness-response.md) | 同一 main；Git blob `97a40fe3eafd90e7bdf95ca4692b9f19eacfc132`，21437 bytes；直接读取 NW1–NW28 及失败记录 | 区分实际 gain 和指定 current hit 子和；NM20 使用有限 current 恒等式。 |
| unit 3.3.3 [star-prediction-nonsubmodularity.md](https://github.com/TheorySwampland/ising-model/blob/7404060d9785cf63ea89bda20f6b87b621e46131/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/star-prediction-nonsubmodularity.md) | 全文读取旧已验证 cache；没有本次重新请求远端 blob | 复用 ST4 二值 gain；其四点 hard-set 非次模性不能直接当作本稿 q 比例率 Gaussian 时间反例。 |
| unit 3.3.3 [conditional-current-likelihood-and-erasure-budget.md](https://github.com/TheorySwampland/ising-model/blob/472fd74f18c1200ea51e901e61199aec39289567/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/conditional-current-likelihood-and-erasure-budget.md) | Git blob `6de5d42da401a98627380983940f6c155f04f3a8`；此次仅直接读取 §4、CL16–CL19 | 查明一般二次凹性仍未证明；没有把此局部读取写成全文审查。 |

Root 提出了探索全时间单调性／Grönwall 界或有限反例的方向；本作者独立提出先恢复重权目标坐标的三点构造、推导偏置斜率和有限 M 误差。Root 收到构造后强调使用 \(t=\lambda_M\tau\) 保留原 q 标定，并要求完整有限参数论证。以上是作者与协调者贡献，不登记为完整独立复核。
