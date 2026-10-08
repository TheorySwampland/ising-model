# 热浴得分的有限实倾斜与残余尾部接口

日期：2026-10-08，第十三批。作者：Lacia。证明范围与检查结论另见 [非作者复核](score-tilt-review.md)。

原模型始终是完整题面指定的三维最近邻、零场、临界无限自由 Ising 态 \(\mu_c\)。实尺度 \(N\in[1,\infty)\) 不取整。本文把原配置上的局部热浴得分与真正的键耦合倾斜分开：前者的有限实响应得到无附加假设的控制；后者只在明确写出的残余指数尾条件下得到结论。原题尚未解决。

## 1. 对象、输入及新增范围

令
\[
 P=I-\boldsymbol1\boldsymbol1^{\mathsf T}/3,\quad
 Q_i(x)=\tfrac12[\sigma_x\sigma_{x+e_i}
                  +\sigma_{x-e_i}\sigma_x]
     -\tfrac16\sum_j[\sigma_x\sigma_{x+e_j}
                  +\sigma_{x-e_j}\sigma_x].
\]
固定 \(u\in\operatorname{Ran}P,\ |u|=1\)，令 \(q=u^{\mathsf T}Q(0)\) 及
\[
 F_N(f)=N^{-3/2}\sum_x f(x/N)\tau_xq.
 \tag{ST1}
\]
采用本单元 [SS](slow-spectrum-response.md) 已复核的实际热浴生成元
\[
 Hf=-\sum_x r_x\delta_x f,\qquad
 r_x=\tfrac12[1-\sigma_x\tanh(\beta_c\sum_{y\sim x}\sigma_y)],
 \quad \delta_x f=f(\sigma^x)-f(\sigma),
\]
\[
 \Gamma(A,B)=\tfrac12\sum_xr_x\delta_xA\,\delta_xB,\qquad
 \mathbb E[(HA)B]=\mathbb E\Gamma(A,B).
 \tag{ST2}
\]
选一个**固定**偶局部势 \(\psi\)，它是 SS19–SS20 中有限 score 家族的实际 Gram 最优组合。定义
\[
 U_N(f)=N^{-3/2}\sum_xf(x/N)\tau_x\psi,\quad
 D_N(f)=H U_N(f),\quad R_N(f)=F_N(f)-D_N(f).
\]
相应 Gram 系数满足
\[
 \mathfrak b(\psi,q)=\mathfrak g(\psi,\psi)=:\tau\ge0.
 \tag{ST3}
\]
固定 \(N\) 的全部和在一致范数下绝对收敛；以下有限翻转恒等式先对截断源成立，再由可和翻转幅和指数的固定 \(N\) 有界性传递。

全文可用同一个 Schwartz 半范数
\[
 p(f)=\max_{|\alpha|\le1}\sup_y(1+|y|)^8|\partial^\alpha f(y)|.
 \tag{ST4}
\]
SS9、SS12–SS13、SS17–SS23 已给出
\[
 \|\Gamma(U_N(h),D_N(g))-\tau\langle h,g\rangle\|_2
 +\|\Gamma(U_N(h),R_N(g))\|_2
 \le C_\psi N^{-1}p(h)p(g),
 \tag{ST5}
\]
\[
 |\delta_xU_N(f)|+|\delta_xD_N(f)|+|\delta_xR_N(f)|
 \le C_\psi p(f)N^{-3/2}(1+|x|/N)^{-8},
 \tag{ST6}
\]
以及对每个固定 \(T,h\)
\[
 \sup_{N\ge1}\mathbb E e^{T|D_N(h)|}<\infty.
 \tag{ST7}
\]
特别地，固定局部 score 的所有实指数矩存在**不是本批新结果**。原场、残余及 score 的固定测试二阶矩也由 SS 统一控制。没有采用残余的高阶矩或指数可积性。

采用的另一个输入是 [EM8](even-moment-response.md) 的普通自旋 Wick 上界，以及原模型红外上界
\(0\le G(x)\le C(1+|x|)^{-1}\)。偶局部协方差的二次衰减已包含在式 (ST5) 所引用的接触自平均中。固定旧稿的 blob、实际重读范围与本批 peer 方法筛查见 [来源记录](../input/score-tilt-source.json)。

本批新增的是：带固定宏观观测的定量实/复 Laplace 恒等式；实 score 倾斜下的粗观测比较；全部配置总变差的正极限；逐层实指数升级；以及从可去截断的残余指数尾通往真实键源的明确条件接口。

## 2. 奇局部协方差改善磁化接触估计

**引理。** 对固定有界奇局部函数 \(A,B\)，有
\[
 |\mathbb E[A\,\tau_z B]|\le C_{A,B}(1+|z|)^{-1}.
 \tag{ST8}
\]
证明：有限 Walsh 展开只含奇次单项式。支撑不交时，两个奇数大小集合的每个完整配对都至少含一条跨越两组的边。EM8 的普通 Wick 上界把该单项式相关控制为有限个配对乘积；跨组因子由红外界给 \(C(1+|z|)^{-1}\)，其余两点函数至多一。有限距离及重叠情形用局部有界性吸收。全局翻转对称性给两个奇函数各自均值零。此证明没有对带符号 Walsh 系数使用相关的正性，而是逐项取绝对值。

故对任意固定奇局部 \(A\)，以及一致受 \(C(1+|x|/N)^{-8}\) 控制的确定权 \(w_{N,x}\)，
\[
 \left\|N^{-3}\sum_x w_{N,x}\tau_x A\right\|_2
 \le C N^{-1/2}.
 \tag{ST9}
\]
实际双和由
\(\sum_{x,y}w_8(x/N)w_8(y/N)/(1+|x-y|)\le C N^5\)
控制。该估计对全部实 \(N\ge1\) 成立。

给定规范
\[
 \Phi_N(f)=\lambda_N\sum_xf(x/N)\sigma_x.
\]
因 \(\delta_x\Phi_N(f)=-2\lambda_N f(x/N)\sigma_x\)，
\(\Gamma(U_N(h),\Phi_N(f))\) 是有限个固定奇局部函数的
\(\lambda_N N^{-3/2}\)-加权平移和：\(r_x\) 与 \(\delta_x\tau_z\psi\) 为偶函数，额外的 \(\sigma_x\) 为奇函数。于是
\[
 \boxed{\ \|\Gamma(U_N(h),\Phi_N(f))\|_2
       \le C_\psi p(h)p(f)|\lambda_N|N.\ }
 \tag{ST10}
\]
这改善了 SS56 的直接 Dirichlet Cauchy–Schwarz 界
\(C|\lambda_N|N^{3/2}\)。它仍没有给出磁化场的方差预算或紧性。

## 3. 带宏观观测的复 Laplace 恒等式

固定有限维观测
\[
 Y_N=(R_N(g_1),\ldots,R_N(g_m),
                    \Phi_N(f_1),\ldots,\Phi_N(f_k)).
\]
没有磁化坐标时以下取 \(\lambda_N=0\)。记
\[
 a_N=N^{-1}+|\lambda_N|N,\qquad
 b_N=N^{-3/2}+\lambda_N^2N^{3/2}.
 \tag{ST11}
\]
固定 \(h\)，简记 \(D=D_N(h)\)、\(v_h=\tau\|h\|_2^2\)。对有界复值 \(C^2\) 函数 \(A\)，其前两阶导数也全局有界，置
\(M_A(z)=\mathbb E[e^{zD}A(Y_N)]\)。固定 \(N\) 时该函数为整函数。由实际 Gibbs 积分分部，
\[
 M_A'(z)=\tfrac12\sum_x
 \mathbb E\!\left[r_x\delta_xU_N(h)e^{zD}
 \{e^{z\delta_xD}A(Y_N+\delta_xY_N)-A(Y_N)\}\right].
 \tag{ST12}
\]
在任意固定复圆盘 \(|z|\le T\) 内展开花括号的一次项，得到
\[
 z\,\Gamma(U_N(h),D)\,A(Y_N)
     +\nabla A(Y_N)\cdot\Gamma(U_N(h),Y_N).
\]
这里没有假定 \(\Gamma(U_N,D)\) 逐点非负；也没有把
\(\Gamma(U_N,R_N)\) 当成逐点零。误差分别由 (ST5)、(ST10) 的 \(L^2\) 界与 (ST7) 的 Cauchy–Schwarz 控制。

翻转余项由下列确定和控制：
\[
 \sum_x|\delta_xU_N|\,|\delta_xD|^2\le C N^{-3/2},
\]
\[
 \sum_x|\delta_xU_N|\,|\delta_xD|\,|\delta_xY_N|
   \le C(N^{-3/2}+|\lambda_N|),
\quad
 \sum_x|\delta_xU_N|\,|\delta_xY_N|^2\le C b_N.
 \tag{ST13}
\]
profile、有限维数和 \(\psi\) 的依赖归入常数。
\(|\lambda_N|\le a_N\) 且
\(2|\lambda_N|\le N^{-3/2}+\lambda_N^2N^{3/2}\)。
因此
\[
 |M_A'(z)-v_h zM_A(z)|
 \le C_T\{a_N(\|A\|_\infty+\|\nabla A\|_\infty)
                         +b_N\|\nabla^2A\|_\infty\}.
 \tag{ST14}
\]
常数在有限个 profile 的 (ST4) 有界集内一致。沿从零到 \(z\) 的线段解这个复常微分方程，得到
\[
 \boxed{\ 
 |\mathbb E[e^{zD}A(Y_N)]
       -e^{v_hz^2/2}\mathbb E A(Y_N)|
 \le C_T\{a_N\|A\|_{C^1}+b_N\|\nabla^2A\|_\infty\}.
 \ }
 \tag{ST15}
\]
\(C^1\) 范数在此是函数与梯度的一致范数之和。若 \(A=1\)，实际误差为 \(C_TN^{-1}\)，与是否列入磁化坐标无关。

对有限个 score 源，沿多复参数的径向路径应用相同积分分部，给出
\[
 \begin{split}
 &\mathbb E\exp\{\sum_jz_jD_N(h_j)+i\ell\cdot Y_N\}\\
 &\quad=
 \exp\{\tfrac12\tau\sum_{i,j}z_i z_j\langle h_i,h_j\rangle\}
       \mathbb E e^{i\ell\cdot Y_N}+O_K(a_N+b_N).
 \end{split}
 \tag{ST16}
\]
在固定复参数紧集及固定实 \(\ell\) 紧集内一致。复化用的是双线性
\(z_i z_j\)，不是 Hermitian 形式。各固定阶 score 导数可用 Cauchy 公式传递，因此允许实指数权乘任意固定 score 多项式。这里的残余/磁化参数仍为纯虚数；(ST16) 不是残余实 Laplace 定理。

特别地，令 \(\psi_N(t)=\log\mathbb E e^{tD}\)，实数 \(t\) 位于固定紧集，则
\[
 \boxed{\ 
 |\psi_N(t)-\tfrac12v_ht^2|
       +|\psi_N'(t)-v_ht|\le C_TN^{-1}.
 \ }
 \tag{ST17}
\]
均值 \(\mathbb ED=0\) 保证实分母至少一。任意固定阶更高导数也有
\(O(N^{-1})\) 误差：在固定复圆盘上，矩母函数一致接近无零的
\(e^{v_hz^2/2}\)，充分大 \(N\) 后在该圆盘内可取局部解析对数并用 Cauchy 公式。没有宣称有限 \(N\) 的矩母函数在全复平面无零。

## 4. 实倾斜：粗观测消失、完整配置仍可区分

定义原配置上的概率测度
\[
 d\mu_{N,t}=L_{N,t}\,d\mu_c,\qquad
 L_{N,t}=\exp\{tD_N(h)-\psi_N(t)\},\quad t\in\mathbb R.
 \tag{ST18}
\]
对每个有限 \(N\)，所有实 \(t\) 均合法，不要求保持最近邻铁磁参数锥。
这个 tilt 一般是固定范围多体势的平滑源；不能直接改称纯最近邻键耦合。

由 (ST15)、(ST17)，
\[
 |\mathbb E_{N,t}A(Y_N)-\mathbb E A(Y_N)|
 \le C_T\{a_N\|A\|_{C^1}+b_N\|\nabla^2A\|_\infty\}.
 \tag{ST19}
\]
对有界 Lipschitz 测试，以尺度 \(\eta\) 作有限维标准光滑化，
函数误差 \(O(\eta)\)、梯度 \(O(1)\)、Hessian \(O(\eta^{-1})\)。
选 \(\eta=\sqrt{b_N}\)（大于一时用总界），可得
\[
 d_{\rm BL}(\mathcal L_{\mu_{N,t}}Y_N,\mathcal L_{\mu_c}Y_N)
 \le C_T(a_N+\sqrt{b_N})
 \quad\text{在 }b_N\le1\text{ 时}.
 \tag{ST20}
\]
这不需要 \(Y_N\) 本身收敛或紧。若 \(|\lambda_N|N\to0\)，右端趋零。
原题纯幂规范 \(\lambda_N=cN^{\Delta-3}\)，
\(\Delta\in(1/2,1)\)，满足
\[
 a_N=O_c(N^{-1}),\qquad b_N=O_c(N^{-3/2});
\quad
 C^2\text{ 误差 }O(N^{-1}),\quad
 d_{\rm BL}\text{ 误差 }O(N^{-3/4}).
 \tag{ST21}
\]
这些界对 \(c\) 有界及 \(\Delta\in[1/2,1]\) 一致，但没有证明任何一个
\(c,\Delta\) 给出原题所需非零全极限。

完整 likelihood 的所有固定实次幂也明确：
\[
 \log\mathbb E L_{N,t}^{\,p}
 =\tfrac12p(p-1)t^2v_h+O_{p,t}(N^{-1}).
 \tag{ST22}
\]
包括负 \(p\)，紧参数内一致。两个方向的相对熵为
\[
 D(\mu_{N,t}\|\mu_c)
 =t\psi_N'(t)-\psi_N(t)
 =\tfrac12t^2v_h+O(N^{-1}),
\qquad
 D(\mu_c\|\mu_{N,t})
 =\psi_N(t)=\tfrac12t^2v_h+O(N^{-1}).
 \tag{ST23}
\]
结合 \(D_N(h)\Rightarrow N(0,v_h)\) 与 (ST22) 的某个 \(p>1\)，
\[
 \boxed{\ 
 \|\mu_{N,t}-\mu_c\|_{\rm TV}
 \longrightarrow 2\Phi_{\rm std}(|t|\sqrt{v_h}/2)-1.
 \ }
 \tag{ST24}
\]
约定总变差为 \(\sup_E|\mu(E)-\nu(E)|=\tfrac12\mathbb E|L-1|\)。
右端来自同方差 Gaussian 均值平移 \(N(tv_h,v_h)\) 与 \(N(0,v_h)\) 的交叉点；
\(v_h=0\) 或 \(t=0\) 时取零。

**实际原模型的区分。** 对每个固定 \(N\) 及 \(\lambda_N\ne0\)，完整分布场
\(\Phi_N\) 编码全部原配置：对每个 \(x\in\mathbb Z^3\)，可取
\(f_{N,x}\in C_c^\infty\)，支撑于以 \(x/N\) 为中心、半径小于 \(1/(2N)\) 的球，
且 \(f_{N,x}(x/N)=1\)，于是
\[
 \sigma_x=\lambda_N^{-1}\Phi_N(f_{N,x}).
\]
可数个连续测试给可测解码，因此恰有
\[
 \|\mathcal L_{\mu_{N,t}}\Phi_N
        -\mathcal L_{\mu_c}\Phi_N\|_{\rm TV}
       =\|\mu_{N,t}-\mu_c\|_{\rm TV}.
 \tag{ST25}
\]
所以宏观固定测试上的 (ST19)–(ST21) 不能升级为完整场 law 的总变差趋零。
解码测试的半范数随 \(N\) 增长，没有与 (ST21) 矛盾。
同样，(ST16) 没有给出在完整 \(\Phi_N\) 条件下的 \(L^1\) Gaussian 条件律：
该条件记录已经决定了 \(D_N\)。

## 5. 可增长截断及真正键源的条件接口

### 5.1 无附加假设的截断残余

以下先不含磁化坐标，或取 (ST21) 的目标规范。固定
\(R=R_N(g)\)，令 \(\chi_M\) 是奇光滑截断，满足
\[
 \chi_M(x)=x\ (|x|\le M),\quad
 |\chi_M(x)|\le\min\{|x|,M+1\},\quad
 |\chi_M'|\le1,\quad |\chi_M''|\le C.
\]
可由积分一个偶函数实现，该偶函数在 \([-M,M]\) 为一、在
\([-M-1,M+1]\) 外为零。由 \(\mathbb ER=0\)、\(\sup_N\mathbb ER^2<\infty\)，
\[
 |\mathbb E\chi_M(R)|\le C/M,\qquad
 \mathbb E e^{s\chi_M(R)}\ge e^{-C|s|/M}.
 \tag{ST26}
\]
将 \(A=e^{s\chi_M(R)}\) 代入 (ST15)，其 \(C^2\) 范数至多
\(C_S e^{SM}\)，得到在 \(N^{-1}e^{SM}\) 足够小时
\[
 \left|\log\mathbb E e^{tD_N(h)+s\chi_M(R_N(g))}
       -\log\mathbb E e^{s\chi_M(R_N(g))}
       -\tfrac12t^2v_h\right|
 \le C_{T,S}N^{-1}e^{SM},
 \tag{ST27}
\]
一致于 \(|t|\le T,|s|\le S\)。特别地，任意确定
\(M_N\to\infty,\ M_N=o(\log N)\) 均给误差趋零。

更一般，对固定有限个 residual/目标规范 spin 坐标组成的 \(Y_N\)，
把 \(R_N(g)\) 加入该向量，以 \(e^{s\chi_M(R_N(g))}A(Y_N)\) 代入 (ST15)。
乘积法则及 (ST26) 给两个归一化测度间的粗测试比较：
\[
 |\mathbb E_{\,tD+s\chi_MR}A(Y_N)
      -\mathbb E_{\,s\chi_MR}A(Y_N)|
 \le C_{T,S}N^{-1}e^{SM}\|A\|_{C^2}.
 \tag{ST28}
\]
下标表示相对于同一个原 \(\mu_c\) 的准确归一化倾斜。
该结论没有把截断残余的势改写成局部键势。

### 5.2 残余指数尾是可明确检验的额外输入

现**额外假设**存在 \(S>0,\eta>0\)，使
\[
 \boxed{\ \sup_{N\ge1}
       \mathbb E e^{(S+\eta)|R_N(g)|}<\infty.\ }
 \tag{ST29}
\]
这不是已知 SS、SB、DC 或本稿无条件部分的推论。
SS 仅给残余二阶有界，不允许删除 (ST29)。

取 \(q=(S+\eta)/(S+\eta/2)>1\) 及其共轭指数 \(p\)。
由 (ST22) 的 \(L^p\) 界和 Hölder，
\[
 \sup_{|t|\le T}
 \mathbb E_{N,t}[e^{S|R|}\boldsymbol1_{\{|R|>M\}}]
 \le C_{T,S,\eta}e^{-\eta M/2}.
 \tag{ST30}
\]
具体地，把 \(e^{S|R|}\) 写为
\(e^{(S+\eta/2)|R|}e^{-\eta|R|/2}\)，在尾事件上提出后一因子；
前一因子的 \(q\) 次幂正好由 (ST29) 控制。
因 \(|\chi_M(R)|\le|R|\)，同一界控制删除截断产生的所有误差。

令 \(M=\log N/(S+\eta/2)\)，把 (ST27) 与 (ST30) 合并，
\[
 \boxed{\ 
 \log\mathbb E e^{tD_N(h)+sR_N(g)}
       -\log\mathbb E e^{sR_N(g)}
 =\tfrac12t^2v_h+O_{T,S,\eta}(N^{-\gamma}),
 \quad \gamma=\frac{\eta}{2S+\eta}.
 \ }
 \tag{ST31}
\]
一致于 \(|t|\le T,|s|\le S\)。对数合法：基准
\(\mathbb E e^{sR}\ge1\)，截断分母由 (ST26) 控制，
而联合分母由已证明的加法误差及 Gaussian 因子在紧参数上的正下界控制。
不能仅凭总分子绝对差直接跳过这一步。

同样，固定有界 \(C^2\) 粗测试满足
\[
 |\mathbb E_{\,tD+sR}A(Y_N)-\mathbb E_{\,sR}A(Y_N)|
 \le C_{T,S,\eta}N^{-\gamma}\|A\|_{C^2}.
 \tag{ST32}
\]
对 BL 测试用固定光滑化后先令 \(N\to\infty\)、再令光滑尺度趋零，也得
\(d_{\rm BL}\to0\)，不需要先假定 \(Y_N\) 紧。
这里没有输出整个配置或全部分布场的 TV 等价。

当 \(g=h,\ s=t\)，逐配置有
\[
 tD_N(h)+tR_N(h)=tF_N(h).
 \tag{ST33}
\]
右边才是原各向异性最近邻键源。因而 (ST31)–(ST32) 是一个超出
[DC 的逐边支配锥](dominated-contact-response.md) 的**条件性**有限实响应接口：
Gaussian 接触压力贡献明确，宏观差异被送入同一配置上的 residual tilt。
未知量被集中为 (ST29)，没有被名称或截断掩盖。

## 6. 充分慢的局部层次可保留全部有限实响应

SS38–SS54 的实际谱 Gram 层次给局部多项式
\[
 D_{N,d}=P_d(H)F_N=H U_{N,d},\qquad
 R_{N,d}=F_N-D_{N,d},\qquad
 \tau_d\uparrow\tau_\infty=\kappa-q_\infty.
 \tag{ST34}
\]
每个固定 \(d\) 的局部势有限；相应常数可能很大。以下只延长 SS 的阈值选择，
不宣称这些常数对任意增长 \(d\) 一致。

保留 SS50–SS54 及其强 \(\mathcal S'\)、全部混合矩、协方差和慢性所需的全部阈值。
对每层 \(d\)，另增大阈值 \(N_d\)，使在**所有实 \(N\ge N_d\)** 上：

1. 本稿 (ST15)–(ST17)、(ST19) 的误差，对至多 \(d\) 个测试、
   \(p\le d\)、参数模长至多 \(d\)、\(\|A\|_{C^2}\le1\)，均至多 \(1/d\)；
2. 对目标规范 \(c\le d,\ \Delta\in[1/2,1]\)，同样误差至多 \(1/d\)；
3. 对 \(M(N)=\sqrt{\log(2+N)}\) 和 \(|s|,|t|\le d\)，固定层
   (ST27)–(ST28) 的上界 \(C_d(d)N^{-1}e^{dM(N)}\) 至多 \(1/d\)。

固定 \(d\) 的每个要求都有一个有限一致常数，且相应函数最终趋零；
可以同时覆盖全部较低层，以允许进一步放慢。取 \(N_d\ge e^d\)，
定义达到阈值的最高层 \(d(N)\)。于是
\[
 d(N)\to\infty,\quad d(N)\le\log N,\quad
 D_N^*=D_{N,d(N)},\quad R_N^*=F_N-D_N^*.
 \tag{ST35}
\]
这给全部实 \(N\) 上的单一确定构造。

除了 SS 已有的强 \(\mathcal S'\) Gaussian 极限及全部 Schwartz 混合矩，
现在对所有有限个固定源还得到
\[
 \mathbb E\exp\{\sum_jz_jD_N^*(h_j)\}
 \longrightarrow
 \exp\{\tfrac12\tau_\infty
                   \sum_{i,j}z_i z_j\langle h_i,h_j\rangle\},
 \tag{ST36}
\]
在全部有限复参数紧集内一致。所有固定阶 score 导数以及实指数加权 score 矩随之收敛。
特别地，固定有限实 score tilt 的全部固定正/负 likelihood 矩、
双向相对熵及完整配置 TV 极限由 (ST22)–(ST24) 把
\(v_h\) 换成 \(\tau_\infty\|h\|_2^2\) 得到。这里通常不再有显式的 \(N^{-1}\) 速率。

同时，(ST19)–(ST20) 的粗观测差趋零，观测中的 residual 取 \(R_N^*\)。
若预先给定的更一般规范仅满足 \(|\lambda_N|N\to0\)，可依该规范再次增大阈值；
量词为**先给定规范，再选择次数**。上述原题纯幂族则已有共同有界参数控制。
任何已有的联合 law 子列
\((\Phi_N,R_N^*,D_N^*)\Rightarrow(\Phi,Y,W_{\tau_\infty})\)
上，\(W_{\tau_\infty}\) 独立于 \((\Phi,Y)\)；在实 score 源 \(tD_N^*(h)\) 下，
极限成为
\[
 (\Phi,\ Y,\ W_{\tau_\infty}+t\tau_\infty h).
 \tag{ST37}
\]
标量标记 \(u\) 已固定；立方对称的向量版本使用
\(W_{\tau_\infty}+t\tau_\infty Ph\)。
证明先用带纯虚外部参数的 (ST16) 和 (ST36) 的指数 UI，
再用已有强紧性传递改变测度。此处没有产生此前不存在的磁化 law 子列。

增长截断 \(M(N)=\sqrt{\log(2+N)}\) 的 (ST27)–(ST28) 也保留为误差趋零的无条件结论。
若对 \(R_N^*\) 另有 (ST29) 型统一指数尾，则可先固定 \(M\)，再取
\(N\to\infty\)、最后 \(M\to\infty\)，取得 (ST31)–(ST32) 的定性版本；
不能把固定层显式 \(N^{-\gamma}\) 速率未经估计地带到增长层。

由于 \(d(N)\le\log N\)，SS47–SS49 的固定正物理间隙 OS-null 和线性响应保持仍可逐尺度精确成立。
其局部性不能单独给全部非线性 Ward 恒等式或 residual 的有限实指数尾。

## 7. 三维绝对红外比较为何没有提供同一个实倾斜结论

本批完整读取 defect 单元的 weighted-line-response 和 weighted-row-analytic-response
及各自独审。那里沿一维行的权重满足一个有用机制：有限图正耦合比较把加权
两点矩阵 \(K_s\) 控制为 Riccati 上解；
若 \(r=\|K_0\|_{\rm op}\) 小且 \(\|K_0\|_{\rm HS}\) 有界，
则固定有限实参数的 Laplace 控制可以保留。这一有限矩阵机制值得借鉴；
其一维几何估计不能直接移植成三维体源定理。

以下独立检查三维最朴素的**绝对红外包络**。固定非零、非负实 Schwartz 函数
\(h\)，则真实键源 (ST1) 的系数为
\[
 b_N(\{x,x+e_i\})=\tfrac12N^{-3/2}u_i
           [h(x/N)+h((x+e_i)/N)],\qquad
 \sum_e b_N(e)=0.
 \tag{ST38}
\]
最后的绝对可和恒等式来自 \(\sum_i u_i=0\)。取每条键的两个端点为索引，
定义非负包络矩阵
\[
 K_N^{\rm IR}(e,\alpha;f,\gamma)
  =\frac{\sqrt{|b_N(e)b_N(f)|}}
          {1+|x_{e,\alpha}-x_{f,\gamma}|}.
\]
当实 \(N\) 充分大时，存在依赖 \(h,u\) 的正常数，使
\[
 \boxed{\ 
 \|K_N^{\rm IR}\|_{\rm op}\asymp N^{1/2},
 \qquad \|K_N^{\rm IR}\|_{\rm HS}^{\,2}\asymp N .
 \ }
 \tag{ST39}
\]
下界：在 \(h\) 有正下界的一个固定开球内，选某个 \(u_i\ne0\) 的方向，
保留 \(M\asymp N^3\) 条键的一个端点。其绝对系数均为
\(\asymp N^{-3/2}\)。常数单位向量的 Rayleigh 商是
\(N^{-3/2}M^{-1}\sum_{x,y}(1+|x-y|)^{-1}\asymp N^{1/2}\)；
平方核双和为 \(N^{-3}\sum_{x,y}(1+|x-y|)^{-2}\asymp N\)。
上界：加权 Schur 检验选权 \(\sqrt{|b_N(e)|}\)，由
\(\sup_x\sum_e|b_N(e)|(1+|x-x_e|)^{-1}\le C N^{1/2}\) 得算符范数界；
两个 Schwartz 衰减因子的平方核卷积给 Hilbert–Schmidt 上界。
重复端点仅改变固定常数；零权索引删去即可。

(ST39) 是对选定红外**上界矩阵本身**的两侧估计。
它不是对实际 \(G_c\) 加权矩阵的下界，更不是增强耦合模型发散的结论。
它严格说明：直接以 \(|b_N|\) 和 \(1/(1+|x-y|)\) 进行三维绝对比较，
既丢掉了无迹符号相消，又没有一维行机制要求的小算符范数或有界
Hilbert–Schmidt 预算。因此这条直接搬运的证明路线没有给固定 \(t\) 的三维结论。
本文转用原配置上的热浴积分分部，所得无条件结论的对象是 score，
对真正键源仍明确保留 (ST29)。

## 8. 有限校准、失败记录与接续目标

一个独立有限图校准可检查热浴的二分之一因子。取 \(n\) 个彼此独立的双自旋键，
每条耦合 \(\beta\)，令 \(E_j=\sigma_{j,1}\sigma_{j,2}\)、\(b=\tanh\beta\)。
两端速率一热浴给 \(H E_j=2(E_j-b)\)。于是
\[
 U_n=\frac1{2\sqrt{n(1-b^2)}}\sum_jE_j,\qquad
 D_n=HU_n=\frac{\sum_j(E_j-b)}{\sqrt{n(1-b^2)}},
\]
\[
 \log\mathbb E e^{tD_n}
 =n\log\frac{\cosh(\beta+t/\sqrt{n(1-b^2)})}{\cosh\beta}
       -\frac{t\sqrt n\,b}{\sqrt{1-b^2}},
\quad
 \kappa_3(D_n)=-\frac{2b}{\sqrt{n(1-b^2)}}.
 \tag{ST40}
\]
在 \(\beta=0\) 时第四累积量为 \(-2/n\)。这是有限独立模型的规范校准，
不是三维临界状态的数值证据；本稿的临界结论依赖上面的实际积分分部与接触界。

保留以下不能越过的边界：

- SS17 已有固定局部 score 的指数矩；本批实 Laplace误差与混合测试响应建立在该输入上。
- 完整场 \(\Phi_N\) 可以解码原配置；(ST25) 给出实际而非抽象的 TV 区分。
  不能把有限固定宏观测试比较写成完整条件 law 的 \(L^1\) 收敛。
- (ST29) 没有被普通方差有界、全部 score 矩、渐近独立或 slowly growing truncation 证明。
  它也没有被 DC 的逐边耦合锥控制移到本稿任意 trace-free 方向。
- 局部层次的误差常数随层增长；(ST35) 是全实尺度的慢阈值存在构造，不是任意次数增长的定量定理。
- 本稿没有消去 \(q_\infty\)，没有证明原 \(F_N\) 的全高阶矩或其全部有限实响应，
  没有构造非零应力幅度、闭合 Ward/算符混合/接触等式，也没有建立原题的非高斯共形全极限。

下一项可检验的实质目标是原 Gram residual 的 (ST29)，或能替代它的
源特有均匀指数尾；若该估计成立，(ST31)–(ST33) 会直接传递真实键源的有限响应。
与此独立，边界恢复支线继续瞄准同一个实际 \(q_\infty\) 的消失，原随机流支线继续寻找
固定正宏观四阶亏损。接触支线的成功不会自动完成后两项。

## 9. 非作者复核清单

优先检查 (ST8) 的奇 Walsh 跨组配对；(ST12) 的实际翻转恒等式及复参数；
(ST13) 中磁化跳幅的三项阶数；(ST17) 的对数分母；
(ST24)–(ST25) 对粗观测与完整 law 的区分；
(ST26)–(ST32) 的截断、Hölder 指数、分母与条件量词；
(ST35) 的全实尺度、同一半范数及慢阈值；
以及 (ST39) 的对象确是红外包络，而非实际 Ising 核的未经证明下界。

