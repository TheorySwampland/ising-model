# 第十三批：真实恢复与有限实响应

日期：2026-10-08。研究单元：
research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5。
本批从固定 main
[70e34b605c38eb19655a9b235adc11d8d1caf010](https://github.com/TheorySwampland/ising-model/tree/70e34b605c38eb19655a9b235adc11d8d1caf010)
接续，第十二批数学与发布记录均保持。
全部研究仍针对 [原完整题面](../input/problem.md)。

**本批推进了四个实际模型接口，原非高斯共形全标度极限仍未证明。**
热浴得分的有限实响应现在有定量控制；实际边界恢复给每个有限块证书一个严格正的改进；
原 \(W^2\) 接受成本能够剔除大偶电流分量；完整弱观测的后验比较覆盖全部实尺度。
每项结论的有效概率律、极限顺序、额外条件和失败机制分别保存。
来源与独审总索引见 [batch13-source.json](../input/batch13-source.json)。

## 1. 证明与复核入口

| 内容 | 主证明 | 非作者复核 |
| --- | --- | --- |
| 热浴得分的实/复 Laplace、宏观响应与残余指数尾接口 | [score-tilt-response](../work/score-tilt-response.md)，ST1–ST40 | [score-tilt-review](../work/score-tilt-review.md) |
| 实际边界嵌套增益、有限块严格升级和 free/wired 区间 | [boundary-recovery-response](../work/boundary-recovery-response.md)，BR1–BR41 | [boundary-recovery-review](../work/boundary-recovery-review.md) |
| 不连接接受律的偶电流尾及保留 \(W^2\) 的成本截断 | [accepted-cost-response](../work/accepted-cost-response.md)，AC1–AC27 | [accepted-cost-review](../work/accepted-cost-review.md) |
| 完整后验向量、概率尾与原 native 坐标删除 | [posterior-information-response](../work/posterior-information-response.md)，PI1–PI30 | [posterior-information-review](../work/posterior-information-review.md) |

独审关系交叉安排：Lacia 撰写 ST、复核 AC；
nonlinear_frontier 撰写 PI、复核 ST；
spectral_coercivity 撰写 BR、复核 PI；
accepted_geometry 撰写 AC、复核 BR。
作者的有限校准与非作者的完整证明审查分别记账，未合并称为同一种验证。

同行采用也按用途区分。defect 的一维加权行实响应只作为矩阵比较机制的参照，
本批独立检查其三维绝对红外包络为何不满足所需预算。
defect 的偶电流支撑方法则经过重建，转用于原两 sourced currents 的不连接条件。
3.3.3 的完整观测单坐标回归和 likelihood 预算被用于完整后验比较；
3.3.2 的 signed/vacuum-square 进展用于核对接受成本的剩余结构，
没有把其尚未证明的负余项估计设为本批前提。
每个来源的全文、局部重读、旧链继承或仅标题筛查范围，均在各自 manifest 中分列。

## 2. 有限实得分倾斜已经得到定量控制

### 2.1 对象是同一原配置上的局部得分

固定无迹单位方向 \(u\)，记中心对称键场的投影为 \(q=u^{\mathsf T}Q\)，
\[
 F_N(f)=N^{-3/2}\sum_x f(x/N)\tau_xq.
\]
沿第十一批实际热浴 Gram 构造，选固定偶局部势 \(\psi\)，令
\[
 U_N(f)=N^{-3/2}\sum_xf(x/N)\tau_x\psi,\qquad
 D_N(f)=H U_N(f),\qquad R_N(f)=F_N(f)-D_N(f).
\]
这里 \(H\) 是原临界自由态的速率一热浴正生成元。
Gram 系数满足
\(\mathfrak b(\psi,q)=\mathfrak g(\psi,\psi)=\tau\)。
这是逐配置减项，不增加外部 Gaussian 随机性。

SS17 已证明固定局部 \(D_N\) 具有所有固定实指数矩。
本批没有重复把该事实列为新定理；新增的是带 residual 和磁化观测的定量实/复恒等式。

先补上一个更有效的混合接触估计。
固定奇局部函数的 Walsh 展开与普通自旋 Wick 上界给
\[
 |\mathbb E[A\,\tau_xB]|\le C(1+|x|)^{-1}.
\]
两边各为奇函数，任何完整配对至少有一条跨越两边的边；该因子由红外界控制。
因此对
\(\Phi_N(f)=\lambda_N\sum_xf(x/N)\sigma_x\)，
\[
 \|\Gamma(U_N(h),\Phi_N(f))\|_2\le C|\lambda_N|N.
 \tag{B13.1}
\]
这比原 Dirichlet Cauchy–Schwarz 的 \(C|\lambda_N|N^{3/2}\) 更强，
但没有提供磁化场紧性。

### 2.2 宏观测试的真实实响应

令 \(Y_N\) 为有限个固定 residual 和磁化 Schwartz 测试组成的向量，
\(D=D_N(h)\)、\(v_h=\tau\|h\|_2^2\)。设
\[
 a_N=N^{-1}+|\lambda_N|N,\qquad
 b_N=N^{-3/2}+\lambda_N^2N^{3/2}.
\]
实际翻转积分分部直接给，对于固定复参数紧集和有界 \(C^2\) 函数 \(A\)，
\[
 \left|\mathbb E[e^{zD}A(Y_N)]
      -e^{v_hz^2/2}\mathbb EA(Y_N)\right|
 \le C\{a_N\|A\|_{C^1}+b_N\|\nabla^2A\|_\infty\}.
 \tag{B13.2}
\]
两个关键输入是：固定偶接触的 \(L^2\) 自平均误差 \(O(N^{-1})\)，
以及 Gram residual 与 score 的平均交叉接触为零。
它们都不是逐配置的点态消去。

取 \(A=1\) 得固定层的 \(O(N^{-1})\) Gaussian 对数 Laplace 误差和各固定阶导数误差。
于是相对于原 \(\mu_c\) 的实得分倾斜
\[
 d\mu_{N,t}
 =\exp\{tD_N(h)-\psi_N(t)\}\,d\mu_c,\qquad
 \psi_N(t)=\log\mathbb E e^{tD_N(h)}
\]
满足
\[
 |\mathbb E_{N,t}A(Y_N)-\mathbb EA(Y_N)|
 \le C\{a_N\|A\|_{C^1}+b_N\|\nabla^2A\|_\infty\}.
 \tag{B13.3}
\]
对原题规范 \(\lambda_N=cN^{\Delta-3}\)，\(c\) 有界、
\(\Delta\in[1/2,1]\)，
\[
 C^2\text{ 测试误差 }O(N^{-1}),\qquad
 d_{\rm BL}(\mathcal L_{N,t}Y_N,\mathcal L_0Y_N)
                       =O(N^{-3/4}).
 \tag{B13.4}
\]
这比较的是有限个固定宏观测试，无须先假定它们存在极限。
对更一般规范，只要 \(|\lambda_N|N\to0\)，也有相应的定性比较。

充分慢地增加局部 Gram 层数，可以在全部实 \(N\) 上保留这些实响应结论，
并抽取全部 \(\tau_\infty=\kappa-q_\infty\)。
新构造还保留局部一致的复 Laplace 收敛、所有实指数加权固定 score 矩，
以及固定正间隙下原已成立的精确 OS-null 和分离线性响应。
增长层数依赖逐层有限常数，通常不再有固定层的显式 \(N^{-1}\) 速率。

### 2.3 完整测度仍可区分

本节显示的显式误差首先固定局部 Gram 层；慢增长层经阈值选择保留相应定性极限。

所有固定实 likelihood 次幂均有
\[
 \log\mathbb E L_{N,t}^{\,p}
 =\tfrac12p(p-1)t^2v_h+O(N^{-1}).
\]
因此双向相对熵都趋于 \(t^2v_h/2\)，而完整配置总变差有准确极限
\[
 \|\mu_{N,t}-\mu_c\|_{\rm TV}
 \longrightarrow
 2\Phi_{\rm std}(|t|\sqrt{v_h}/2)-1.
 \tag{B13.5}
\]
在非退化情形这严格为正。

这是原模型中的真实区别：对每个有限 \(N\)，完整 \(\Phi_N\) 可以用支撑小于一个格距的
光滑测试恢复每个 \(\sigma_x\)。只要 \(\lambda_N\ne0\)，完整场 law 的 TV
与完整配置 TV 恰相等。那些解码测试随 \(N\) 变得越来越尖，
不属于 B13.4 的共同 Schwartz 半范数有界集。
所以不能把宏观测试的不变性写成全部微观测度的 TV 等价，
也不能声称在完整格点场条件下得分还有独立 Gaussian 条件律。

### 2.4 真正键耦合还差残余指数尾

局部 score 的 tilt 一般是多体势，不自动等于原最近邻各向异性耦合。
本批对此给出两个层次的接口。
以下任意 \(M_N=o(\log N)\) 的截断结论和显式速率先固定 Gram 层。
慢增长层只保留经逐层阈值选择的定性版本，例如可同时安排
\(M_N=\sqrt{\log(2+N)}\)，不能原样继承固定层速率。

无附加假设时，取增长截断 \(\chi_{M_N}(R_N)\)，
\(M_N\to\infty,\ M_N=o(\log N)\)，有
\[
 \log\mathbb E e^{tD_N(h)+s\chi_{M_N}(R_N(g))}
 -\log\mathbb E e^{s\chi_{M_N}(R_N(g))}
 =\tfrac12t^2v_h+o(1).
\]
若**额外证明**
\[
 \sup_N\mathbb E e^{(S+\eta)|R_N(g)|}<\infty
 \quad(S>0,\eta>0),
 \tag{B13.6}
\]
则可以去掉截断，固定层误差为
\[
 \log\mathbb E e^{tD_N(h)+sR_N(g)}
 -\log\mathbb E e^{sR_N(g)}
 =\tfrac12t^2v_h+O(N^{-\eta/(2S+\eta)}),
 \quad |s|\le S.
 \tag{B13.7}
\]
对应归一化粗测试也有同阶比较。
当 \(s=t,\ g=h\) 时，左侧联合源逐配置等于 \(tF_N(h)\)，才成为真实键源。
B13.6 仍未证明，不能由 residual 二阶有界、score 全矩或渐近独立推出。

三维绝对红外筛查同时解释了一条失败路线：
真实无迹体源的绝对权包络矩阵满足
\[
 \|K_N^{\rm IR}\|_{\rm op}\asymp N^{1/2},\qquad
 \|K_N^{\rm IR}\|_{\rm HS}^2\asymp N
\]
（实 \(N\) 充分大）。它丢掉了无迹相消，无法提供一维加权行实响应机制所需的
小算符范数与有界平方预算。这是对该**包络比较法**的障碍，
没有被扩写成实际 Ising 加权核的下界或真实形变不可能存在的定理。

## 3. 每个实际有限块证书都有严格改善

### 3.1 零误差的嵌套恢复

沿第十二批，\(A_R\) 是边长 \(R\) 立方块所有 incident 键的无迹加权和，
每条边只计一次；\(v_R\) 是给定全部外部自旋后其条件方差的原态平均。
已有
\[
 v_R/(R+1)^3\le\tau_\infty,\qquad
 v_R/R^3\to\tau_\infty,\qquad
 \tau_\infty=\kappa-q_\infty.
\]
固定整数 \(w\ge1,\ L\ge w+1,\ m\ge2\)。
将粗块分为 \(m^3\) 个细块，中间保留 \(w\) 层真实自旋，
对每个混号粗边界先用条件独立和全方差公式，再按原态取平均，得到
\[
 \boxed{\quad v_{mL-w}=m^3v_{L-w}+\bar g_{L,m}^{(w)},\qquad
          \bar g_{L,m}^{(w)}\ge0.\quad}
 \tag{B13.8}
\]
没有 shell 误差；也没有把细边界抽成独立、free 或 plus 分布。

在隔层中选完整最近邻 star 仍可观察的顶点，
\(S_x=(I-E_x)A_C\) 就是隔层可测的热浴得分。
同一棋盘颜色上的这些得分条件正交，并且每项的条件二阶矩至少
\(2\operatorname{sech}^4(6\beta_c)\)。
在 \(m=2\) 时，一层隔网在交线产生 \(6L-11\) 个合法中心；
三层隔网在面上产生 \(12L^2-66L+91\) 个中心。
从这些中心中取数目较多的棋盘颜色，至少保留一半，
得分二阶矩中的因子二因而给出 \(a_*\) 乘全部中心数的增益下界。
真实预测方差至少包含选中这些正交方向的方差。

令 \(a_*=\operatorname{sech}^4(6\beta_c)\)，沿倍增求和得到
\[
 \boxed{\quad
 \tau_\infty\ge\frac{v_{L-1}}{L^3}
       +a_*\left(\frac1{L^2}-\frac{11}{7L^3}\right),
 \qquad L\ge2.\quad}
 \tag{B13.9}
\]
修正项对每个有限 \(L\ge2\) 都严格为正。
所以旧的每个固定块证书都严格变强，而不仅是换一个缺口记号。

三层隔网另给
\[
 \tau_\infty\ge\frac{v_{L-3}}{L^3}
       +a_*\left(\frac3L-\frac{11}{L^2}+\frac{13}{L^3}\right),
 \qquad L\ge4.
 \tag{B13.10}
\]
它的块密度不同，不能只比较修正项就宣布对同一个 \(R\) 优于 B13.9。
两个有效证书可取最大值，不能相加。

### 3.2 有限 free/wired 数据有了准确误差

固定 \(R\)，\(c_R(\eta)=\operatorname{Var}_{B_R,\eta}A_R\) 是有限边界函数。
在含其外边界 \(A\) 于严格内部的有限盒 \(\Lambda\) 上，
free 与把盒内边界全部识别、再整体随机正负着色的 wired law 给
\[
 \varepsilon_{R,\Lambda}
 =\min\left\{1,\frac12\sum_{\{a,b\}\subset A}
        [G_\Lambda^{\rm w}(a,b)-G_\Lambda^{\rm f}(a,b)]\right\}.
\]
按真实 FK 边界分区顺序耦合，两个端点 law 与原 \(\mu_c^A\) 的 TV
均不超过这个量。于是
\[
 \left|v_R-\mathbb E_{\mu_\Lambda^b}c_R(\sigma_A)\right|
 \le\operatorname{osc}(c_R)\,\varepsilon_{R,\Lambda},
 \qquad b={\rm f,w}.
 \tag{B13.11}
\]
没有假定 \(c_R\) 随 wiring 单调。
已发表的 [ADS 临界唯一性](https://arxiv.org/pdf/1311.1937v3)
只用于说明固定 \(R\) 后 \(\Lambda\uparrow\mathbb Z^3\) 时区间收紧。
本批核对了所用陈述、Corollary 1.4 的证明和 Proposition B.1，
没有声称重新证明其随机流核心定理，也没有得到同步增长的速率。

若另有可靠的 \(\kappa\) 上界，
B13.9、B13.11 就组成一个可验证的有限 \(q_\infty\) 上界；
有限尺度增益可以望远镜累加，再以显式未算尾保底。
本批未计算新的临界数值 \(\kappa\) 上界。

### 3.3 尚缺的是相对恢复

固定隔层宽度 \(w\)，写
\[
 r_L=\kappa-v_{L-w}/L^3,\qquad
 \theta_L=\frac{v_{2L-w}/(2L)^3-v_{L-w}/L^3}{r_L}.
\]
仅在 \(r_L>0\) 时定义 \(\theta_L\)；若 \(r_L=0\)，则已得到 \(q_\infty=0\)。
除某层 \(\theta_L=1\) 已使余量归零外，准确地有
\[
 q_\infty=r_L\prod_{j\ge0}(1-\theta_{2^jL}),\qquad
 q_\infty=0\ \Longleftrightarrow
             \sum_{j\ge0}\theta_{2^jL}=\infty.
 \tag{B13.12}
\]
新得分见证给的是线级或面积级绝对增益；沿倍增可和，
不足以证明相对恢复的累计发散。原慢谱质量仍未消去。

## 4. 原接受 \(W^2\) 成本可以剔除大偶电流分量

先固定有限自由零场最近邻图 \(H\)，\(0\le J_e\le\beta_c\)，
非负固定源权及有正归一化的合法根与 partner 通道。原接受次概率
\[
 \mu=\mathbf1_{K\cap L=\varnothing}W_H(K,L)^2
        \rho(x,y)Q_H^x(dK)Q_H^y(dL),\qquad
 \mu(1)=1-r
\]
保持原根、partner 源权和原完整正支撑分量。
记 \(h=\mathbb P_\rho(K\cap L\ne\varnothing)\)，其中 \(\mathbb P_\rho\)
是未加接受权的原根混合独立分量 law。
将内部两条电流也保留，并只在第二分量内交换颜色，
可准确识别为原两 sourced currents 的物理不连接实验。

固定合法总奇偶边图 \(B\) 后，两组源各自在一个 \(B\) 分量内。
正偶支撑 \(\omega\) 的准确条件 law 正比于
\[
 2^{c(B\cup\omega)}
   \prod_{e\in\omega}[\cosh(2J_e)-1]\,
       \mathbf1_{\{x\not\leftrightarrow y\}}.
\]
关闭边保持不连接，故其单边条件开概率只可能是
\(0,v/(1+v),v/(2+v)\)，都不超过
\(1-\operatorname{sech}(2\beta_c)\le3/16\)。
这里是在原最大度六图上比较，未收缩奇边。

结合准确临界耦合上界和分枝探索，
原接受提升的归一化 law（\(r<1\)）以及任意真实删域 \(Q_D^y\) 都有
固定点偶分量尾 \(2e^{-n/500}\)。
不连接条件的特殊结构避免了全连接条件所需的逆 joining normalizer。
这不是把后者的归一化因子直接删去。

现在给任意非负成本 \(f(K,L)\le C(K)<\infty\) 和 \(\varepsilon\in(0,1]\)，
选择随第一历史和位置增长的阈值
\[
 n_{K,y}^{\varepsilon}(z)
 =\left\lceil500\log
   \frac{54(1+C(K))(1+\|z-y\|_\infty)^4}{\varepsilon}
   \right\rceil.
\]
以 \(G_\varepsilon\) 表示第二分量中全部偶分量满足此界的好事件，
可和空间权与原接受因子给
\[
 \boxed{\quad
 \int f\,\mathbf1_{G_\varepsilon^c}\,d\mu
                 \le\varepsilon(1-r).\quad}
 \tag{B13.13}
\]
可取 \(f=\log W\)，也可取整条 AD36 局部插入核。
逐步部分域与最终域之间的 \(W^2\) 仍完整留在换测度中；
没有在应用尾界之前将它去掉，也不需要 \(\mathbb E|K|\) 的先验上界。

因此，\(J_{\rm good}=\int\log W\,\mathbf1_{G_\varepsilon}\,d\mu\)
满足 \(J\le J_{\rm good}+\varepsilon(1-r)\)。
原四阶证书可改写为
\[
 r\ge\frac{[h-2J_{\rm good}-2\varepsilon]_+}{1-2\varepsilon},
 \qquad 0<\varepsilon<1/2.
 \tag{B13.14}
\]
分子尚未证明严格为正。

一个真实最近邻 \(2\times m\) ladder 精确展示剩余困难：
奇图为上下两条路径，不连接迫使全部竖向短桥关闭，
正偶分量因此全为孤点；但
\[
 \log W_H(K,L)\ge m\log\cosh\beta.
\]
很多潜在短桥就能累积大成本，完全不需要大的偶分量。
这只排除逐记录捷径，不是原临界接受平均的反例。
下一项实际工作仍是好历史中奇图几何和短桥总作用的原加权平均。

回到无限模型时，先固定实尺度 \(N\) 和有限源截断，再令外盒趋于全格点，
随后移去源截断，最后研究 \(N\to\infty\)。
B13.13 的统一 \(\varepsilon\) 误差可直接传递这些成本的上、下极限；
若要表述为完整无限记录上的同一事件，仍须使用已建立的记录收敛。
这一步不声称整个未截断成本具有一致可积性。

## 5. 完整弱观测的后验比较覆盖全部实尺度

### 5.1 比较完整记录及完整后验值

取正系数、方差一目标 \(X=\sum_xa_x\sigma_x\)，
\(d_i=\mathbb E[X\sigma_i]\)，以及匹配的两个实验：
\[
 {\mathsf E}=(\xi_i,\xi_i\sigma_i)_i,\qquad
 {\mathsf G}=(\sqrt{s_i}\sigma_i+Z_i)_i,\qquad
 s_i=\pi_i/(1-\pi_i).
\]
Gaussian 实验在每个指定位置均有坐标；不是只在已擦除掩码选中的位置加噪。
erasure 实验保留全部缺席标志。

利用原有序 pin 耦合和 DSS 归一化半跳幅，
任意 Lipschitz \(f\) 在一次单自旋更新中的后验半跳满足
\(|b_{f,i}|\le\operatorname{Lip}(f)d_i\)。
精确二态回归再给完整向量的 \(C^4\) hybrid 比较，
并用完整后验的概率尾控制任意固定阶矩。
证明不截断自旋多项式或 Hermite 展开。

对原临界 Gaussian 磁化探针
\[
 w_{N,x}=e^{-|x|^2/(2N^2)},\quad
 \ell_N=\sum_xw_{N,x}G(0,x),\quad
 X_N=\frac{\sum_xw_{N,x}\sigma_x}
               {\sqrt{\operatorname{Var}(\sum_xw_{N,x}\sigma_x)}},
\]
采用 \(s_{N,i}=\alpha w_{N,i}/\ell_N\)，其中 \(\ell_N\) 是实际离散卷积量。
实际 Gaussian 卷积与红外界给
\(d_*^2\le C/N\)、\(D_G\le\alpha\)、\(\beta_*\le\alpha\)。
对固定有限个 Lipschitz 函数 \(f_j\)，定义中心化的完整后验向量
\[
 U_{N,{\mathsf A}}
 =\alpha^{-1/2}\bigl(\mathbb E[f_j(X_N)\mid{\mathsf A}]
                          -\mathbb Ef_j(X_N)\bigr)_j,
 \qquad {\mathsf A}={\mathsf E},{\mathsf G}.
\]
对于 \(H\in C^4\) 且二至四阶导数全局有界，有
\[
 |\mathbb EH(U_{N,{\mathsf E}})
       -\mathbb EH(U_{N,{\mathsf G}})|
 \le C_{H,f}\left(\alpha+N^{-1/2}
                         +\frac1{\alpha N}\right).
 \tag{B13.15}
\]
在全部实尺度、任意路径
\[
 \alpha_N\to0,\qquad \alpha_NN\to\infty
\]
上，所有固定 \(p\ge1\) 均有
\[
 W_p(\mathcal L U_{N,{\mathsf E}},
                    \mathcal L U_{N,{\mathsf G}})\to0.
 \tag{B13.16}
\]
只说明两 law 接近，不要求它们各自趋于已识别的某个 law。
高矩 UI 来自 erasure martingale 的 Bernstein 尾与完整 Gaussian filter 的指数鞅。
它是后验**值**的尾，不能改称展开次数的尾。

上述结论也可条件于独立于自旋、erasure bits 和 Gaussian noises 抽取的原 native 几何，
在其选中的位置上比较完整弱通道。
它没有将原硬 native 自旋记录换成一个独立 Bernoulli 掩码。

### 5.2 原 native 恢复仍有定量缺口

完整 Gaussian 通道的确定线性预测已经给
\(q_{N,G}\ge c\alpha\)。
令 \(\mathcal L_N\) 是在同一概率空间上删去非 native 坐标后的真实预测损失，
原 native 四阶预算给
\[
 \mathcal L_N\ge c\alpha-\theta_N,\qquad
 \theta_N=2\delta_N-\delta_N^2,\qquad
 \delta_N=(3-\mathbb EX_N^4)/2.
 \tag{B13.17}
\]
因此如果 \(\delta_N=o(\alpha_N)\)，完整弱通道的一部分预测必留在 native 坐标之外。
相反，若能证明 \(\mathcal L_N<q_{N,G}\) 的统一严格余量，
才会通过原判据产生正四阶亏损。这个恢复上界仍未证明。

B13.16 的尺度是主阶 \(\sqrt{\alpha}\)。
它不比较扣除完整最佳线性 score 后可能位于
\(\alpha^{3/2}\) 尺度的非线性 residual，
因此没有自动证明三次非线性增益。

### 5.3 良好 likelihood 仍不够

有限独立自旋校准取
\(X_n=n^{-1/2}\sum_i\sigma_i,\ \pi_n=\tau/n\)。
所有固定正/逆输出 likelihood 矩均趋于一，
完整预测能量也相对一致；
但以自然信号 \(\sqrt{\pi_n}\) 归一化后，
erasure 后验趋于方差一的有符号 compound Poisson law，
Gaussian 后验趋于 \(N(0,1)\)。
第四矩分别为 \(3+1/\tau\) 和 \(3\)。

原因是 \(d_*^2/\pi_n=1/\tau\)：一次稀疏揭示在信号尺度上仍是有限跳。
这解释 B13.16 中相对小跳条件的作用。
该例是零耦合有限铁磁模型的逻辑校准，没有被当成原三维临界模型的反例。

## 6. 复核、计算和修正

三份作者有限校准与一份非作者有限 law 检查的脚本和输出保存在 [check](../check/README.md)。

- BR：36 个整数网格案例，另有 98 个薄网格、96 个厚网格的准确有理尾和及零耦合校准。
  root 仅将脚本的两条输出路径改为可移植形式，再执行一遍并比较原作者 JSON；
  数学算法与全部结果保持。
- AC：64 图、16384 个标记通道、3648 个不连接奇偶条件 law、
  22656 个单边概率以及 11136 个合并内部奇偶/支撑记录的接受权恒等式。
  无限电流计数先被准确积分；不是截断计数的近似枚举。
- PI：20 个准确 erasure 矩案例、20 个二态 Gaussian filter 校准、
  五个完整有理 erasure 分布及七个尺寸的独立自旋例。
  Gaussian 部分使用两套 Simpson 网格，只是数值校准；网格差不是严格求积误差证书。
- BR 独审：对三种真实固定边界、三个无迹方向，逐一准确求和全部 512 个内部自旋，
  核对九个条件方差、可观察得分及其下界案例；另核对五点的 52 个分区和 358 个
  有序分区对，含 50 个非平凡着色 TV 的 \(1/2\) 系数等号例。
  该九点域只校准局部 Gibbs 机制，立方几何另由一般证明和作者计数负责。

root 全文阅读 AC、PI 以及 BR 独审的脚本和输出并逐字保存，
未将作者或独审者的执行记录改称 root 的重复执行。
ST 的有限双自旋键公式用于解析规范校准，没有额外临界数值实验。
一般定理的依据是完整证明与独审。

审读中已修正 BR 对旧稿零耦合校准的编号误引，
准确位置是 SB §10 的未编号段；全部 BR 新公式不变。
AC 的 split 行尾、左括号命令和罗马字形命令转义已修正。
ST 的红外包络下界明确只在充分大 \(N\) 成立，
且固定层与增长层、粗观测与完整 law、score 与真实键源的量词均单列。
未发现可以据此宣布原题已解的理由。

发布前另固定读取 main
[33f097f5ef7352f2e0bbcc09f4285fcc7e42d25a](https://github.com/TheorySwampland/ising-model/tree/33f097f5ef7352f2e0bbcc09f4285fcc7e42d25a)。
该快照相对本批起点有 116 项其他路径 blob 变化，本单元原有 210 项均保持；
这只是该次快照计数，最终并发保全量另记发布回执。
[晚期筛查记录](../input/batch13-late-screen.md) 分别保存四份相关材料的读取范围。
其中 neutral-root 条件化障碍全文核对后不影响 AC：AC 没有条件于根占据后再除占据因子。
固定奇次数预算和 native collision bridge 只读取已标明的开头范围，
尚未作为本批新前提采用；它们为下一批非线性余项和原短桥平均提供候选入口。

## 7. 原目标与接续投入

原题仍须在**同一个**三维临界自由最近邻 Ising law 中完成：

1. 构造固定 \(c>0,\ \Delta\in(1/2,1)\) 的非零、全部实格距、完整强
   \(\mathcal S'\) law 极限，并识别全族唯一性；
2. 在这个同一极限中证明严格非 Gaussian 幅度；
3. 完成全部有限 admissible Möbius 配置的协变，包括 inversion 与特殊共形变换。

既有条件性 scalar reduction、全矩、解析核、Euclidean 对称与反射正性接口继续保留，
没有用本批接触定理替代尚缺的全 law。
本批也没有消去 \(q_\infty\)、构造非零应力幅度或闭合完整 Ward/算符混合与接触项。

接续优先围绕四个现在更具体的模型估计：

- 隔层预测中的相对恢复，而非继续累计可和的绝对 star 增益；
- 原 Gram residual 的源特有指数尾，使 B13.7 真正作用于无迹键耦合；
- 保留全部接受因子的奇图/短桥总成本，使 B13.14 的括号变为正；
- 原 native 坐标的恢复上界或实际非线性正见证，而非完整 product 通道之间的进一步形式匹配。

四者可以分别推进并相互校验。
本批结果提供了更清楚、可计算和可反驳的入口；
原全极限目标与所有模型、归一化及量词保持不变。

