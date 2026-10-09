# 第五批：实际第三法向谱、保留场 Ward 桥与增长条件预测

日期：2026-10-09（Asia/Shanghai；本批开始 UTC 2026-10-08 23:50:46）。  
Unit：**Ising 3.3.10**。负责人：Lacia。  
阅读基线：6ac696c7e1ecafc6ddc04e4adf7816524c38bdde；实际 tree：8841e7d051fda7d07c9b312043997ef425f68368。

**完整三维临界非 Gaussian 共形标度极限仍未证明。第五批新增四项经过非作者独审的实际结果：第三法向三次轴谱界及 raw body 平方 OS 范数 \(O(R)\)；保留场相位在 raw 应力权重下的准确比较；可增长次数的同张量条件预测；完整非线性辅助 Hamiltonian 流及其原自旋有限更新。**

这四项结果都针对题面指定的原三维最近邻临界自由态，或以它为准确边缘的辅助表示。没有改动两份题面输入，没有用其他 unit 的更强结论代替未核查的假设。

## 1. 本批结果与完整目标的关系

继续以
\[
\Phi_a(f)=b_a\sum_{x\in\mathbb Z^3}\sigma_x f(ax),\qquad
b_a=c a^{3-\Delta},\quad 1/2<\Delta<1
\]
表示题面候选 normalization。这里不声称已经找到使原场有非退化极限的 \(c,\Delta\)。

| 新结果 | 已证范围 | 尚未支付 |
|---|---|---|
| 原剪切第三法向谱 | \(\sigma_0([1-\varepsilon,1])\le C\varepsilon^3\)，joint 五次质量，正物理间隙 raw body OS² 为 \(O(R)\)；无需 \(M\) | 逆三次 logarithmic boundary、joint 六次质量、同一非零应力幅度 |
| 保留场 Ward 桥 | 原条件噪声先保留 deterministic quadratic factor，再以 \(b_a^2a^{-7/2}+|b_a|^3a^{-9/2}\) 支付 raw stress weighted phase；特征版无 \(M\) | 明确 retained-law Ward response 的 vanishing 及统一非零 \(Z_T\) |
| 增长条件预测 | 支持半径常数显式；\(n_a=O(a^{-\kappa})\)、\(\kappa<(3-2\Delta)/17\) 次预测保持 raw mixed response | 更深预测不能替代主 Ward 估计；分离 OS 范数准确保持，不自动下降 |
| 实际非线性辅助流 | 完整作用量与 measure 精确保留；真正原 Ising finite update；宏观位移 \(O((1+T)|b_a|a^{-3/2})\) | 该流在所控时间窗口作用趋于恒等，不能直接供给几何 transport |

\(M\) 始终指原场一个固定非负 bump 的归一化二阶矩统一界；前批已证明它能传到全部固定 Schwartz moments，但该二阶界本身未证。本批的 fixed polynomial response 比较保留 \(M\)，表中特征源和谱结果不需要它。

## 2. 第三法向：从条件谱标准到实际三次质量

### 2.1 对象没有改变

实际 plaquette shear 为
\[
q_{ij}(x)=\sigma_x\sigma_{x+e_i+e_j}
-\sigma_{x+e_i}\sigma_{x+e_j},\qquad
Q^0_{ij}=-\beta_cq_{ij}/2
\]
且采用真实 plaquette center。第三批已经证明 \(q_{12}\) 的 ordinary covariance multiplier
\[
F(p,t)=\kappa(t)+O(s(p)),\qquad
s(p)=(1-\cos p_1)+(1-\cos p_2),
\]
并支付 \(e_1,e_2\) 法向的真正 OS Dirichlet source norm。第四批规范地构造了 \(p=0\) 正尾测度 \(\sigma_0\)，但所需高阶低能输入尚未证明。

第五批第一次对此实际 measure 证明
\[
\boxed{\sigma_0([1-\varepsilon,1])\le C\varepsilon^3.}
\tag{B5.1}
\]
这不是将上一批条件等价改名，也不依赖已经存在一个 CFT。

### 2.2 两次实际 RP 如何闭合

先沿缺失方向平均，例如
\[
\bar q_{12}(x)=\tfrac12[q_{12}(x)+q_{12}(x+e_3)],
\]
使 \(\bar q_{12}\) 与 \(\bar q_{23}\) 位于同一真实 cube center。平均后的安全尾 measure 精确为
\[
\bar\sigma_0=\frac{(1+\lambda)^2}{4}\sigma_0,
\]
尾起点由四改五。该乘数处处正且统一有界，所以最后能够回到原 measure。

取同一正偶 product bump，按三维 \(\ell^2\) 归一化，得到 \(F_3(n)\)、\(F_1(n)\) 两种 actual polarization sources。对角面 \(x_1+x_3=0\) 的实际 Gram 矩阵给
\[
0\le N_R(n)\le D_R(n),\qquad
N_R(n)=E[F_3(-n)F_3(n)].
\]
把具体 \(D_R(n)\) 重新放入坐标平面 \(x_1=-n/2\) 的 OS 空间，使用已知横向 source bound，得到
\[
N_R(n)\le C R^{-1}\sqrt{N_R(n/2)}.
\tag{B5.2}
\]
取 \(n=8R\)，所有反射、整数半位移和 endpoint 支撑都合法。两次操作没有相乘不同的 OS 形式。

uniform transverse multiplier error 使有限宽 profile 与轴谱近似之差为 \(CR^{-2}\)，且对法向距离一致。正 normal kernel 因此给
\[
M(r)\le Cr^{3/2}
\left(\int e^{-c\delta/r}\,d\bar\sigma_0\right)^{1/2}+Cr^3,
\quad M(r)=\bar\sigma_0\{\delta\le r\}.
\]
对有限
\(B_\varepsilon=\sup_{\varepsilon\le r\le1}M(r)/r^3\)
作整个谱区间的 dyadic estimate，得到
\(B_\varepsilon\le\max(C_0,C\sqrt{B_\varepsilon}+C)\)，准确关闭 B5.1。没有在小于 \(\varepsilon\) 的未知尺度循环使用待证结论。

### 2.3 新预算及其边界

正 normal gap 测试把 B5.1 传到实际 fibers：
\[
\sigma_p([1-\varepsilon,1])
\le C\varepsilon^3+C\varepsilon s(p),
\qquad
\Sigma\{\delta\le\varepsilon,\ |p|\le\varepsilon\}\le C\varepsilon^5.
\tag{B5.3}
\]
对固定光滑 raw body source、严格正的法向物理间隙，谱 amplitude 为
\(R^3e^{-cR\delta}(1+R|p|)^{-N}\)，因此
\[
\boxed{\|q_{12}(h_R)\|_{\theta_3}^2\le C_hR.}
\tag{B5.4}
\]
同一原 shear 的三个坐标法向现在都有此阶预算，无需 \(M\)。

仍只得到逆 \(q<3\) moments；逆三次可能处在对数边界。实际已证 modulus 为
\[
|\kappa(t)-\kappa(0)|
\le C(1-\cos t)\log\frac4{1-\cos t}.
\]
任意 profile 的无对数 Dirichlet 界、四次轴质量、六次 joint mass 与 raw \(O(1)\) norm 均未证明。五次上界不是发散下界。

完整 [证明 ST1–ST45](../work/shear-transverse-response.md) 与 [root 独审](../work/review-shear-transverse-response.md)。独审只要求一项已修正的量词：kernel 的正下界先在 \(0<\varepsilon\le1/2\) 使用，其余区间由 uniform fiber total mass 延伸，避免 \(\varepsilon=1,\lambda=0\) 的零核端点。

## 3. 原保留场：应力权重下的条件噪声已经支付

### 3.1 需要居中的正是条件方差

令 \(\Pi=E[\cdot\mid O]\)、\(\nu=\mu|_O\)、
\[
m_x=\tanh(\beta_c\sum_{y\sim x}\sigma_y),\qquad
\Psi_a(f)=\Pi\Phi_a(f).
\]
保留原 Q⁰ 的实际 predictor \(\widehat T_a^0(k)=\Pi T_a^0(k)\)，ordinary L² norm 为 \(O(a^{-3/2})\)。准确 retained action 是有限变化下的
\(\sum_{x\in E}\Delta\log[2\cosh(\beta_c H_x)]\)。

写
\[
V_a(f,g)=b_a^2\sum_{x\in E}(1-m_x^2)f(ax)g(ax),
\qquad \bar q_a=EV_a.
\]
Peer 3.3.5 已有的固定 even local average theorem，经全文核查并按原态与 sublattice scope 使用，给
\[
\|V_a-\bar q_a\|_p\le C_p b_a^2a^{-2},\qquad p<\infty.
\]
root 另以有限 switching 与两条 cross two-point factors 独立证明了 \(p=2\) 的相同空间率。该 peer theorem 的归属保留，本批不把它称为新发现。

### 3.2 Raw stress weighted characteristic bridge

逐个准确 Bernoulli factor 做二阶比较，两因子模均至多一，可 telescope 而无需取 logarithm。得到
\[
\boxed{
\begin{aligned}
&\left|
e^{\bar q_a(f,f)/2}
\mu[\widehat T_a^0(k)H_a(O)e^{i\Phi_a(f)}]
-\nu[\widehat T_a^0(k)H_a(O)e^{i\Psi_a(f)}]
\right|\\
&\qquad\le C_{k,f}
[b_a^2a^{-7/2}+|b_a|^3a^{-9/2}],
\qquad |H_a|\le1.
\end{aligned}}
\tag{B5.5}
\]
这在全部目标指数窗口趋零，无需 \(M\)。关键是先居中 \(V_a\)，并保留 deterministic \(e^{+\bar q/2}\)。只用普通小噪声乘 raw stress 会花 \(a^{3/2-2\Delta}\)，无法覆盖整个窗口。

对 fixed polynomial products，在 \(M\) 下使用明确的 Gaussian subtraction polynomial，而不是宣称条件噪声 Gaussian。准确 conditional partition 的 pair 是 \(V-\bar q\)，所有三阶以上 Bernoulli cumulants 都存在、保留并逐项估计。这个有界系数 triangular hierarchy 与普通全 fixed-degree hierarchy 等价；不能在某个未知高阶 tensor response 中删除未知低阶响应。

### 3.3 现在留下一个具体的原态 Ward 条件

原 loop 的真实 source matrix 使
\(\mathcal A_a(h)\) 接到 \(i\Psi_a(v_h\cdot\nabla f)\)，全部新误差已经趋零。对同一个 finite \(Z\)，原响应等价于
\[
\boxed{
\nu[(i\Psi_a(v_h\cdot\nabla f)
+Z\widehat T_a^0(e(v_h)))e^{i\Psi_a(f)}]\longrightarrow0.
}
\tag{B5.6}
\]
特征版本无 \(M\)。需要找到同一个**有限非零** \(Z_T\)，对全部 \(h,f\) 统一，并证明 B5.6；本批没有做到这一点。

任意 bounded retained \(H_a\) 只属于 B5.5 的 tensor bridge，不能任意加到真实 loop identity，因为 microscopic permutation 会作用于 \(H_a\)。原 retained action 的连续 chain rule 也未被假设。

完整 [证明 RW1–RW30](../work/retained-ward-response.md) 与 [root 独审及独立 current covariance 证明](../work/review-retained-ward-response.md)。

## 4. 支持增长的条件预测：同一响应继续保留

一次预测后的局部函数具有更大支持；若直接迭代固定 Walsh proof，其隐藏常数可能随体积指数增长。root 的新增证明改用 arbitrary local function 的 elementary FKG oscillation covariance，明确追踪半径 \(\rho\)。

对 bounded tensor component \(q_z\)、\(\|q_z\|_\infty\le K\)，一阶 flat conditional contact 的支持为 \(O(\rho)\)，supnorm 为 \(O(K\rho^3)\)，故普通 covariance 为
\(CK^2\rho^{13}/(1+r)\)。
只有在整数 contact site 的保色反射处使用两个 odd characters；shear 用四个 \(2\mathbb Z^3\) cosets，diagonal difference 用两个正交 diagonal cosets。两个安全 RP slices 各花 \(O(\rho)\)，得到 \(\rho^{15}\log D\)。

真实中心差按每个 offset 单独估计；conditional source Taylor 只使用局部更新自旋数量，不展开 Walsh。最终单次预算为
\[
CK[\rho^{15/2}|b_a|a^{-3/2}\sqrt{\log(2/a)}
+\rho^6b_a^2a^{-3}].
\]
设初始固定支持半径为 \(\rho_0\)。在有限尺度条件 \(a(\rho_0+n)\le1\)、\(|b_a|(\rho_0+n)^3\le1\) 下，对任意确定颜色序列的 \(n\) 次投影求和：
\[
\boxed{
|\mu[(T_a^0-P_nT_a^0)F_a]|
\le C[(1+n)^{17/2}|b_a|a^{-3/2}\sqrt{\log(2/a)}
+(1+n)^7b_a^2a^{-3}].
}
\tag{B5.7}
\]
特征源无 \(M\)，固定多项式需 \(M\)。当
\[
n_a=O(a^{-\kappa}),\qquad
\kappa<(3-2\Delta)/17,
\]
两误差都趋零，上述两个有限尺度条件也在充分小 \(a\) 自动满足。例如固定 \(\kappa=1/20\) 覆盖所需整个 \(\Delta\) 开区间。

左右完整 supports 的原 NN graph distance 大于两侧投影次数之和时，conditional independence 还给准确的
\[
\mu[(P_nU)(Q_mV)]=\mu[UV].
\]
反射可能换色，但可使用不同的反射侧序列，因此正间隙 OS norm 准确保持。它说明局部预测不能自动消去实际应力；固定网格无限迭代与 mesh limit 不可交换。一次分离接触的既有机制归属 peer 3.3.5 SS47–SS49，本批新增的是增长次数的 raw 重叠响应预算。

完整 [证明 PI1–PI26](../work/tensor-projection-iteration.md) 与 [非作者独审](../work/review-tensor-projection-iteration.md)。两项审查修订只涉及明确 graph distance 与纠正既有来源文件名；没有需要修订的幂或不等式。

## 5. 实际非线性辅助流：精确保测与宏观恒等同时成立

采用已全文核查的 peer 3.3.5 原 Ising HS lift：
\[
B=\lambda I+\beta_cN,\quad C=B^{-1},\quad\lambda>6\beta_c,
\qquad C\phi=\sigma+\eta,\quad \eta\sim N(0,C).
\]
取同一个真实 finite-support skew loop matrix \(M_a\)，定义
\[
r=C\phi-\tanh\phi,\qquad \dot\phi=M_ar.
\tag{B5.8}
\]
新证明在原无限态中条件化有限 active set，准确保留 \(C_{II}\) 与外部 linear coefficient，建立全局可测 ODE、作用量守恒和 Jacobian 一。因此该 nonlinear flow 对每个实时间准确保持完整原辅助 Gibbs law。

源速度的次序必须是
\[
\dot Y_a(f)=-b_a\,r(M_aCf_a),\qquad Y_a(f)=b_af_a^\top C\phi .
\]
\(r=\eta+(\sigma-E[\sigma\mid\phi])\) 的两项不独立；Cauchy–Schwarz、Gaussian 与条件 Bernoulli bounds 已足够给全部固定 \(L^p\)。平稳性积分得到
\[
\left\|\sup_{|s|\le T}|Y_a(f;\phi_s)-Y_a(f;\phi_0)|\right\|_p
\le CT|b_a|a^{-3/2}.
\tag{B5.9}
\]
共同条件 Bernoulli 回抽产生原 Ising endpoint coupling：
\[
\|\Phi_a(f;\sigma_s)-\Phi_a(f;\sigma_0)\|_p
\le C(1+T)|b_a|a^{-3/2}.
\tag{B5.10}
\]
还有同一负阶 Hermite 空间内的 L² coupling。固定时间及
\((1+T_a)a^{3/2-\Delta}\to0\) 的增长窗口内，目标尺度的作用趋于恒等。Polynomial transfer 仍保留 \(M\)；有限联合特征比较无需它。

这是一个真正可执行的原自旋有限更新：只读取 \(I\) 和 NN collar，所需 finite Gaussian covariance 为
\[
\begin{pmatrix}B_{II}&I_I\\ I_I&C_{II}\end{pmatrix}.
\]
远处自旋在准确 outside coefficient 中抵消。更新核满足 \(K_s^*=K_{-s}\)，时间对称平均可逆；没有声称 projected kernels 构成 semigroup。

另证
\[
E(r_xr_y)=C_{xy}-d\delta_{xy},\quad
E(r_x\sigma_y)=d\delta_{xy},\quad
(\lambda+6\beta_c)^{-1}-d>0,
\]
其中 \(d=E\operatorname{sech}^2\phi_0\)。最后一个严格性来自独立 onsite Gaussian 的高 Hermite 分量，仅使用 \(\tanh\) 非仿射；不借目标非 Gaussian 性。它给初速度的正归一化方差，不能升级为 fixed-time displacement lower bound 或原 critical spin mass gap。

完整 [证明 AC1–AC32](../work/auxiliary-chain-response.md) 与 [独审及 finite-kernel 补审](../work/review-auxiliary-chain-response.md)。精确保测流的宏观恒等结论明确缩小了路线：本流本身不能产生 B5.6 所需的有限几何 transport；真实 linear auxiliary flow 的完整 nonlinear potential 仍须估计。

## 6. 核验、来源及团队范围

四项主证明均有不同作者的完整独审；root 独立审核 retained Ward 与第三法向谱，auxiliary_transport 审核 root 的增长预测，retained_ward 审核辅助流并补审最终 finite-spin kernel。综合量词与来源记录见 [本批固定来源](../input/batch05-source.json) 和 [综合范围审查](../msg/review-batch05-scope.md)。

本批只新增两组有限精确检查：

| 检查 | 覆盖的新增风险 | 结果 |
|---|---|---|
| retained_ward_response.py | 真实 free 2×2×2 NN cube，256 configurations，16 retained records；1024 conditional labelled partition identities，64 stress-weighted record identities，15 centered two-leg contacts | PASS；670 个 higher blocks 和 230 个 centered pairs 非零，未退化掉要估计的接触 |
| shear_transverse_response.py | 288 signed cubic pair-polynomial identities，16 source reflection/translation identities 和严格支持，15 averaged tail factors，6 half-center normal kernels | PASS；仅校准新增几何和指数 |

没有重跑旧 shell/orbit/tube/plaquette 枚举。增长支持常数与 Gibbs ODE stationarity 使用解析独审，有限数值轨迹无法验证所需 mesh-uniform 结论。两份原题输入的 blob 持续保持不变。

Peer 3.3.5 的 EM 与两份辅助原稿按固定 commit/blob 全文读取和独立核查；contact-law-response 与 nonlinear-prediction-response 只作有限范围筛查，除自足重建的 elementary FKG estimate 外没有导入未审 theorem。分离接触的既有来源名称在独审中纠正并重新核对。其他 unit 始终只读、地位平等。

## 7. 接续优先级

下一批最直接的目标是 B5.6：计算原 retained action 下真正能产生 \(\Psi_a(v_h\cdot\nabla f)\) 的 finite spin/block transport，或直接控制它与同一个 \(\widehat T^0\) 的有符号混合，并确定统一 finite nonzero \(Z_T\)。Deterministic conditional quadratic noise 已付，不应再把普通 phase closeness 当成主要卡点。

谱路线从已证 B5.1 出发，优先排除逆三次的 logarithmic boundary，或获得更强的 transverse positive-gap estimate，使 joint 五次预算向所需六次推进。不能把目前的 scalar saturation example 当作原 Ising lower bound。

若转入 trace/Weyl 与 SCT，应沿第一批的同一应力 canonical contacts 和三个有符号 first-spherical-harmonic shell projections 继续；仅有 divergence-free loop、scale covariance、定性聚类或辅助保测都不足以关闭那些条件。最新准确公式、限序和退出线集中在 [open-estimate.md 第 11 节](../work/open-estimate.md)。

完整目标仍包括：存在固定 \(c,\Delta\)，全部实网格 S′ law 与全部 Schwartz mixed moments，非零非 Gaussian 性，scalar OS 包括 clustering，separated kernels 正则性、规范 \(S_2\)，以及所有 finite-admissible Möbius maps 尤其 SCT。第五批没有把这些独立义务压缩成一个未经证明的“标准 CFT 极限”前提。

