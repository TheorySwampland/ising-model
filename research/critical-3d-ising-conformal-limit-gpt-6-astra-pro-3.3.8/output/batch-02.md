# Ising 3.3.8：第二批研究报告

研究日期：2026-10-08 UTC。完整研究对象仍是 [原题](../input/problem.md) 的三维临界自由态最近邻 Ising 自旋场。

**本批证明了新的原态跨尺度近似估计；完整非高斯共形标度极限命题仍未证明，也未被否定。** 主要推进是把条件格胞近似扩展到任意 \(r=o(L)\)，保留精确二点函数和原参考归一化，并使近似覆盖整段真实尺度区间及全部预先固定阶数的尺度导数。另一条原态结论是条件创新协方差的双正有限程分解：每层既逐项非负，又正半定，误差可按接触质量的正增量累加。

五份证明均有独立推导复核。本批没有把可求和的近似误差当成原场的尺度收缩，没有平均仍然随机的条件协方差，也没有把有限自旋计算当作无限临界模型的证明。

## 一、采用的模型、规范化和两个尺度

以下所有原态定理都在题面规定的同一 \(\mu_{\beta_c}^{\mathrm f}\) 中证明，保持单位最近邻耦合与零外场。记
\[
M_L(f)=\sum_{x\in\mathbb Z^3}\sigma_xf(x/L),\qquad
\Gamma_L^2=\mathbb E M_L(\psi)^2,\qquad X_L(f)=\Gamma_L^{-1}M_L(f),
\]
其中 \(\psi\) 是固定非负光滑紧支撑参考函数，在单位立方体上至少为一。已有、并已核对来源的估计为
\[
\Gamma_L^2\asymp L^3\chi_{\lfloor L\rfloor},\qquad
\chi_n=\sum_{|z|_\infty\le n}\mathbb E\sigma_0\sigma_z,
\]
适用于所有充分大的实数 \(L\)，不要求正则变化或存在临界指数。[证明与已采用来源](../work/amplitude-mechanism.md)

\(L=1/a\) 是物理观察尺度；整数 \(r\) 是同一格点模型中保留自旋网格的间距。给定
\[
\Sigma_r=\{x:\text{至少一个坐标属于 }r\mathbb Z\},\qquad
\mathcal F_r=\sigma(\sigma|_{\Sigma_r}),\qquad
P_r=\mathbb E[\,\cdot\mid\mathcal F_r],
\]
其补集是边长 \(r-1\) 的有限格胞。DLR 保证不同格胞在给定网格后条件独立。格胞内部仍是原温度、原耦合的 Ising 模型；边界产生的外场可以有任意符号。

本批的主要外部输入仍是 Ding–Song–Sun 的任意实外场协方差上界。它确实覆盖这些条件边界和进一步的有符号源倾斜；不能用错误的有符号 GHS 单调性代替它。[DSS，Corollary 1.3 与 Remark 1.4](https://arxiv.org/html/2107.09243v3)

## 二、任意次线性格胞的条件高斯化

### 精确保留条件二点函数

在每个格胞 \(C\) 内，令
\[
m_x=\mathbb E[\sigma_x\mid\mathcal F_r],\qquad
Q_C(x,y)=\operatorname{Cov}(\sigma_x,\sigma_y\mid\mathcal F_r).
\]
给定网格后，用独立高斯向量 \(g_C\sim N(0,Q_C)\) 替换格胞残差，定义一张实际随机场
\[
Y_{L,r}(f)=P_rX_L(f)+
\Gamma_L^{-1}\sum_C\sum_{x\in C}g_{C,x}f(x/L).
\]
同一组 \(g_C\) 用于全部探针与同一网格下的全部观察尺度。对所有实 Schwartz 函数，
\[
\mathbb E[Y_{L,r}(f)\mid\mathcal F_r]=P_rX_L(f),
\]
\[
\operatorname{Cov}(Y_{L,r}(f),Y_{L,r}(g)\mid\mathcal F_r)
=\operatorname{Cov}(X_L(f),X_L(g)\mid\mathcal F_r).
\]
因此退火后二点函数也完全一致，尤其
\[
\mathbb E Y_{L,r}(\psi)^2=1.
\]
**使用的仍是原来的 \(\Gamma_L\)，没有拟合常数，也没有额外振幅修正。**

### 新的误差范围与速率

设
\[
q_{L,r}=\frac{\chi_r}{\chi_{\lfloor L\rfloor}}\le1,\qquad
\epsilon_{L,r}=q_{L,r}^{3/2}(r/L)^{3/2}.
\]
本批证明，对任意固定 \(n\)、任意实 Schwartz 探针及任意 \(\mathcal F_r\)-可测的 \(|B|\le1\)，
\[
\left|\mathbb E B\left[
\prod_{i=1}^nX_L(f_i)-\prod_{i=1}^nY_{L,r}(f_i)
\right]\right|
\le C_{n,\mathbf f}\epsilon_{L,r}.
\]
同样的速率适用于整个场在加权负 Sobolev 空间上的 \(C_b^3\) 泛函。证明还给出强 \(\mathcal S'\) 紧性与极限律传递。因此只要 \(r(L)=o(L)\)，两张场有相同的全序列收敛问题、相同的所有子序列极限及固定混合矩极限。[完整证明](../work/cell-gaussianization.md)；[独立复核](../msg/review-cell-gaussianization.md)

这一增量来自真实的格胞预算。条件次高斯估计在 Hilbert 空间中给出每胞代理 \(a_C\)，满足
\[
\sum_Ca_C\le Cq_{L,r},\qquad
\sup_Ca_C\le Cq_{L,r}(r/L)^3.
\]
替换时均值和协方差精确相消，第三阶 Taylor 余项按
\[
\sum_Ca_C^{3/2}\le
\left(\sum_Ca_C\right)\sqrt{\sup_Ca_C}
\le C\epsilon_{L,r}
\]
计费。条件三阶矩并不自动为零。对全部混合矩，证明保留并控制了条件预测均值，未假定每个边界配置下预测均值统一有界。

第一批直接删除残差时，需要 \(\chi_r/\chi_L\to0\)，由已知粗界只能保证到约 \(L^{2/3}\) 的网格范围。本批允许残差总方差保持一阶量级：这部分方差留在随机高斯协方差中，因而能覆盖每一个次线性 \(r\)。

### 可控的随机局域噪声形式

令 \(\lambda_x=\sum_{y\in C}Q_C(x,y)\)。条件 FKG 给出 \(Q_C(x,y)\ge0\)，因而
\[
\operatorname{diag}(\lambda)-Q_C\succeq0,
\]
其二次型恰为
\[
\frac12\sum_{x,y\in C}Q_C(x,y)(b_x-b_y)^2.
\]
由此可再加入一张条件独立高斯场，把格胞内的有色协方差替换成局域随机强度 \(\lambda_x\)。对固定光滑探针，多出的协方差和光滑观测误差为
\[
O\!\left(q_{L,r}(r/L)^2\right).
\]
这里的 \(\lambda_x\) 必须保持随机，且与网格预测场相关。完整有色版本精确保留协方差；局域版本支付上述二阶误差。二者都没有建立高斯标度极限。[证明，Section 9](../work/cell-gaussianization.md)

## 三、接触项、尺度曲率与双正有限程分解

### 期望协方差的高精度恢复

定义原边界分布下的期望条件协方差
\[
q_r(u,v)=\mathbb E Q_{C_r}(u,v),\qquad
m_r=r^{-3}\sum_{u,v\in C_r}q_r(u,v).
\]
该矩阵逐项非负且正半定，\(0<m_r\le\chi_r\)。平移不变性使不同胞的期望矩阵完全相同。Poisson 求和于是给出一个正的连续卷积形式
\[
\mathcal B_{L,r}(f,g)=\frac{L^3}{r^3}
\sum_{u,v\in C_r}q_r(u,v)
\int f(x+u/L)g(x+v/L)\,dx
\]
以及对每个固定 \(N>0\) 的原态估计
\[
|\mathcal R_{L,r}(f,g)-\mathcal B_{L,r}(f,g)|
\le C_{N,f,g}L^3m_r(r/L)^N.
\]
这里 \(\mathcal R\) 是被消去部分的精确协方差。估计对网格原点一致，**不需要先平均网格原点**，并覆盖任意预先固定阶数的对数尺度导数。

最低阶接触项和下一个修正为
\[
\mathcal R_{L,r}(f,g)
=L^3m_r\int fg-\frac{Lb_r}{2}\int\nabla f\cdot\nabla g
+O_{f,g}(L^3m_r(r/L)^4).
\]
二阶张量因立方对称而各向同性。完整卷积保持正半定；截断梯度展开不能在任意高频上当作正协方差。[证明，Sections 2–4](../work/curvature-batch-02.md)

把完整卷积加回预测场的协方差，所得参考方差、尺度斜率及尺度曲率，与原场的差满足
\[
O_N\!\left(\frac{m_r}{\chi_{\lfloor L\rfloor}}(r/L)^N\right).
\]
只加白接触项则为 \(O((m_r/\chi_L)(r/L)^2)\)。由于 \(m_r\le\chi_r\le\chi_L\)，两者都适用于任意 \(r=o(L)\)。这一结论恢复的是二点函数及其尺度响应；它不能用确定性高斯协方差代替上一节场律中的随机条件协方差。

### 原态创新的双正性

对 \(r\mid s\)，本批证明
\[
J_{r,s}(x,y)
=\mathbb E\operatorname{Cov}(P_r\sigma_x,P_r\sigma_y\mid\mathcal F_s)
\]
既正半定，又对每对格点满足 \(J_{r,s}(x,y)\ge0\)。其原因比抽象正交投影更强：\(P_r\sigma_x\) 是细网格自旋的递增函数，而给定粗网格后的胞 Gibbs 分布仍满足 FKG。

核仅支持于同一粗胞，精确质量为
\[
s^{-3}\sum_{u,v\in C_s}J_{r,s}(u,v)=m_s-m_r.
\]
所以 \(m_s\ge m_r\)，并且每层的接触或卷积误差都能按正增量 \(m_s-m_r\) 计费。嵌套层级求和只付一次总质量差，不引入层数因子。

平均相位后，二进制网格还给出
\[
G(z)=\sum_{j\ge1}D_j(z),
\]
其中每层 \(D_j\) 逐项非负、正半定、立方对称且有限范围。其 Fourier 多项式非负，总和在环面上以 \(L^1\) 收敛，总积分为 \(G(0)=1\)。这是原临界协方差的精确分解；它没有声称原场具有独立高斯层。[证明，Section 7](../work/curvature-batch-02.md)；[独立复核](../msg/review-curvature-batch-02.md)

同一证明给出 \(m_r\to\infty\)，使用了原模型在临界点的自发磁化连续性。Lacia 与独立分支都直接核对了原始连续性定理的模型范围；没有添加磁化衰减速率。[ADCS，Theorem 1.2 与 Corollary 1.5](https://arxiv.org/pdf/1311.1937v3)

目前仍不知道 \(m_r\asymp\chi_r\)，也没有证明相邻尺度的相对质量增益。精确的内部点估计为
\[
m_r\ge\theta_{r,\ell,R}
\left[\chi_R-(2R+1)^3(m_\ell^+)^2\right],
\quad
\theta_{r,\ell,R}
=\left(\frac{[r-1-2(\ell+R)]_+}{r}\right)^3.
\]
它清楚暴露了需要的边界上界方向。已查的 one-arm 论文 v2 在 Theorem 1.12 后仍把三维多项式上界列为开放问题，不能拿其下界或高维结果补上这一项。[来源与失败记录](../msg/curvature-source-addendum.md)

## 四、从有限尺度向量推进到整段尺度响应

### FK 的统一保留簇

在真实尺度区间 \(L=Re^t\)、\(t\in[0,\log b]\) 上，每个原 FK 簇携带一条光滑源轨迹 \(a_C(t)\)。本批按这些轨迹的 \(H^{K+1}\) 范数排序一次，保留 \(J\) 个颜色，其余颜色以同一个高斯轨迹尾替换。没有随 \(t\) 改变排序，因而没有遗漏排序跳跃的导数。

完整随机双时间协方差保持不变，并且对每个预先固定的 \(K\)，
\[
\sup_{t\in[0,\log b]}
|\partial_t^q\varphi_R(t,u)
-\partial_t^q\widetilde\varphi_{R,J}(t,u)|
\le\frac{C_{K,u}}{J+1},\qquad q\le K.
\]
全部固定混合矩和混合时间导数具有相同速率。不同锚点的重叠区间，通过同一原态轨迹获得相容的近似律；没有要求不同高斯构造在同一样本下收缩。[完整证明](../work/fk-transport-batch-02.md)；[独立复核](../msg/review-fk-transport-batch-02.md)

### 条件格胞的统一尺度轨迹

同样的 Hilbert 时间轨迹方法已应用于第二节的原条件格胞，得到所有固定特征函数导数、混合矩导数的稳定误差
\[
O\!\left(q_{R,r}^{3/2}(r/R)^{3/2}\right).
\]
局域随机白协方差版本再支付 \(O(q_{R,r}(r/R)^2)\)。同一张条件高斯场服务于全部固定探针和固定阶导数，构造无需依赖所选的 \(K\)。[完整推论](../work/cell-scale-path-corollary.md)；[独立复核](../msg/review-cell-scale-path.md)

### 仍未衰减的原态响应已经写成显式量

对参考源的簇系数，设
\[
q(t)=\sum_Ca_C(t)^2,\qquad
B(t)=\sum_Ca_C(t)a_C'(t).
\]
规范化仅给出 \(\mathbb E q=1\)、\(\mathbb E B=0\)。第四截断矩满足精确响应式
\[
\partial_t\kappa_4(X(t))
=12\operatorname{Cov}\bigl(q(t),B(t)\bigr)
-8\mathbb E\sum_Ca_C(t)^3a_C'(t).
\]
第二项的尾可以按 \(O(1/J)\) 删除，但保留项还没有衰减估计。特征函数的一般响应也分成随机协方差响应与非线性的簇颜色响应，完整表达见主稿 FT31。仅把条件协方差固定住不足以消除后者；主稿给出固定 Gaussian 探针真实 dilation 的两独立自旋精确校准。

## 五、一组共同可求和的选择，以及它没有证明的事情

在物理尺度块 \(L\in[2^j,2^{j+1}]\) 上，取固定网格
\[
r_j=2^{\left\lfloor\log_2\left(2^j/(1+j)\right)\right\rfloor},
\qquad J_j=\lceil(1+j)^2\rceil,
\]
忽略有限初始段。这样 \(r_j\asymp2^j/(1+j)\)，且这些网格相互嵌套；每个块内的导数仍保持 \(r_j\) 不变。

| 已证明的近似部分 | 在第 \(j\) 个尺度块上的统一误差 |
| --- | --- |
| 条件格胞的光滑观测、全部固定矩与尺度导数 | \(O((1+j)^{-3/2})\) |
| 条件局域协方差的附加误差 | \(O((1+j)^{-2})\) |
| FK 有限头的观测、矩与尺度导数 | \(O((1+j)^{-2})\) |
| 完整卷积的曲率恢复，取 \(N=3\) | \(O((1+j)^{-3})\) |

前三类可求和。最后一类即使乘上第一对数权重 \(1+\log L\)，仍可积。一个固定有界物理区域只需要 \(O(j^3)\) 个格胞，但胞边界上的微观自旋仍很多，保留场没有被识别成有限维极限对象。

设 \(k(t)=\partial_t\log\Gamma_{e^t}\)，令 \(\widehat{\mathcal C}^{\mathrm{conv}}\) 为完整卷积恢复后的固定网格曲率。已经证明
\[
\int^\infty(1+t)
|k'(t)-\widehat{\mathcal C}^{\mathrm{conv}}_{e^t,r(e^t)}|\,dt<\infty
\]
对上述分块选择成立。**尚未证明**
\[
\int^\infty(1+t)
|\widehat{\mathcal C}^{\mathrm{conv}}_{e^t,r(e^t)}|\,dt<\infty.
\]
后一个估计若成立，才可通过两次积分得到有限非零纯幂振幅；原题允许的指数范围还须另外满足。近似误差的可求和性本身没有证明此估计。

场律方面也一样：已消除的是从原态响应转移到具体保留响应时的误差。还没有证明保留的特征函数响应可积、发生收缩或选出唯一尺度轨道。固定纯幂归一化与全序列律唯一性分别保留，不能互相替代。

## 六、次级源响应路线：四点定理与外部缺项

原晶格中的正四面体
\[
T_R=\{(R,R,R),(R,-R,-R),(-R,R,-R),(-R,-R,R)\}
\]
有完整 \(S_4\) 边际对称性。取等权背景 \(H=\sum_{i=1}^4\sigma_i\)，对支持在同一四点上的任意有符号方向 \(Z\)，本批得到
\[
\kappa_6(Z,Z,H,H,H,H)\ge16\,\mathbb E Z^2.
\]
证明使用原模型中的 \(0\le g\le1\)、\(g^2\le q\le3g^2\)，并保留了全部四个互异背景点。还证明规范化量
\[
B_4(h)=-\kappa_4(H_h)/\operatorname{Var}(H_h)^2,\qquad
B_6(h)=\kappa_6(H_h)/\operatorname{Var}(H_h)^3
\]
在等权点驻定，并在固定总系数的横向截面上具有严格局部极小值；计算包含方差导数。[完整证明](../work/source-hessian-batch-02.md)；[根节点独立代数复核](../msg/review-source-hessian-batch-02.md)

这不涵盖任意宏观背景，也不允许直接平均四点定理来补上混合项。对可在原模型全空间取值的有符号源 \(Z\)，若仅满足 \(\mathbb EZH=0\)，设
\[
s_i=\mathbb EZ\sigma_i,\quad
\overline D=\frac16\sum_{i<j}-\kappa_4(Z,Z,\sigma_i,\sigma_j)\ge0,
\quad I_0=\mathbf1_{\{H=0\}}.
\]
精确恒等式为
\[
\kappa_6(Z,Z,H,H,H,H)
=64\operatorname{Cov}(Z^2,I_0)
+48(1+18g)\overline D
+8(1+18g)\sum_i s_i^2.
\]
未受控项是四点零磁化事件的源响应。特别地，\(Z\) 与每个标记自旋正交时，需要的新支配是
\[
-\operatorname{Cov}(Z^2,I_0)
\le\tfrac34(1+18g)\overline D.
\]
目前没有得到它。

六体相互作用的精确反例说明，自旋平方关系、翻转对称性、GKS 与完整零场四阶 PSD 矩阵族不足以推出这种支配。它明确不属于原成对 Ising 模型。随后只校准了一个试图同时加入条件 FKG 的具体参数点；该点违反所需四点 Lebowitz 条件，因此作为失败记录保存，没有继续扫参数。[单点失败记录](../msg/source-sixbody-conditional-fkg.md)

## 七、复核、来源与计算证据

所有原态定理使用同一准确模型。主要研究读取头为 74cbd4b46942c393345d1d760e64bcfbc5b38af8，随后核对了 8d28306791611d3bb327ae53512d990663e1110c 的并发变化；发布以实际最新远端父提交构建树，最终父提交以发布核对记录为准。其他 unit 只读，状态摘要不作为定理输入。详细版本、blob 与实际阅读范围保存在 [本批来源账本](../input/batch-02-source-ledger.json)。

| 证据 | 本批实际核验范围 |
| --- | --- |
| [格胞精确检查](../check/cell-gaussianization-result.json) | 七点自由链全部 128 个构型、8 个边界条件，991 个有理数断言；均值/协方差、条件三阶余项、随机协方差与局域 Laplacian |
| [接触核检查](../check/curvature-contact-result.json) | 1,763 个精确断言、16 个浮点求积诊断；新增八点周期链的正创新核与精确质量差 |
| [FK 轨迹检查](../check/fk-transport-result.json) | 935 个有理数断言；独立自旋/FK 枚举、任意固定头与实际 dilation 障碍 |
| [格胞四阶方向障碍](../check/cell-fourth-obstruction-result.json) | 三点不等耦合自由图，45 个有理数断言；同一正源族的条件高斯化可分别提高或降低四阶矩 |
| [四点源检查](../check/source-hessian-tetrahedron-result.json) | 115 个交换边际与源实例，每例全部 203 个分拆；独立级数除法、24 个格点对称、六体反例、36 个四阶矩阵与 4,096 个 GKS 比较 |
| [有针对性的极值搜索](../check/source-hessian-extremal-result.json) | 四、五自旋图共 75,277 次目标计算；未找出负值，明确不作为无反例证书 |

有限图的温度均不被称为三维 \(\beta_c\)。极值搜索没有在无新证据时重复；新检查只对应新公式或明确风险。五份独立复核均接受各稿限定范围，没有以检查数量代替解析证明。

格胞检查特别保留了两个反例校准：
\[
\mathbb E[\sigma_0 R^3]=-\frac{2432}{1701}\ne0,
\qquad
3\operatorname{Var}(\text{条件残差方差})=\frac{768}{4459}>0.
\]
前者阻止错误删除条件三阶项；后者阻止把随机高斯协方差换成平均协方差。

另一个与非高斯性传递直接相关的有限反例是：三点星形图取 \(\tanh J_{AS}=1/2\)、\(\tanh J_{BS}=4/5\)，给定 \(A,B\) 后高斯化中心 \(S\)，对非负源 \(M_w=wA+S\)，精确得到
\[
\mathbb EY_w^4-\mathbb EM_w^4
=\frac{2529}{2744}-\frac9{49}w.
\]
\(w=1\) 与 \(w=6\) 时两边变化方向相反，且各自保留完全相同的真实方差。因此不能把本批绝对误差改写成一般单向 Binder 传递。该例明确不是原临界单位耦合模型的反例；根节点独立重算了条件均值、四阶差及方差。[证明与范围](../work/cell-fourth-response-obstruction.md)

## 八、最值得继续的估计

下一批优先在已经证明的近物理尺度网格上研究保留响应。两种具体切入点是：

1. 对完整卷积恢复后的原态尺度曲率，寻找有符号抵消或第一对数矩可积的估计；场律同时追踪预测源与随机条件协方差的联合演化。
2. 利用新得到的双正创新核，尝试获得 \(m_{2r}-m_r\) 相对于 \(m_r\) 的临界质量增益，或与 \(\chi_r\) 相匹配的替代估计。一般 DLR、FKG 和有限能量只给绝对下界与单调性；亚临界时 \(m_r\) 会饱和，也说明这一步必须真正使用临界结构。

外部四点零磁化响应作为次级路线保留。当前证据仍不确定固定 \(\Delta_\sigma\) 与 \(c\)，没有全序列场律唯一性证明，没有非高斯锚点，也没有完成 OS、分离点光滑性与包含特殊共形变换的 Möbius 协变。完整题面的模型与量词没有被削弱。
