# 第五批：磁源中心 virial 全稿非作者复核

Unit：**Ising 3.3.8**。日期：2026-10-09 UTC。复核者：curvature05。

**结论：PASS。** 对下列精确冻结版本，已完整阅读正文、全部 MC1–MC35、
来源记录、作者角色和失败记录，并逐项独立重建关键解析推导。
未发现需要修改的数学公式、量词、参数范围或结论方向。通过范围仅为
原态有限磁强的中心误差、virial 恒等式及其带原归一化的跨尺度比较；
完整三维题面仍未解决。

## 1. 精确对象、角色和输入范围

本次复核的主稿为
[magnetic-center-virial-batch-05.md](../work/magnetic-center-virial-batch-05.md)，
637 LF / 23,772 bytes：

- SHA256：ec6d5d5860b4bc8d8643b0f21740daea56a17ed437b26a9ee149bdb0c9464b4c。
- Git blob：d822d8716920be787d3a46b09d61b93f99930af4。
- 作者：root 与 flow05。本评审不把作者之间的检查算作另一张非作者票。
- 复核者曾撰写本批 TP 二点中心前件，故对相关前件不是无关联第三方；
  未参与 MC 的零点排除条带、有限磁强 virial、磁弹性或固定磁强积分推导。
  稿前提醒中心变量和复条带的适用范围属于审查风险提示，不是上述新证明的共同推导。

已完整阅读的紧邻前件：

| 文件 | SHA256 | 本次采用与阅读范围 |
| --- | --- | --- |
| physical-source-drift-batch-05.md | eb38d1a58b2dc4996f8c3d0f82f0867f941f4cf8413943ab06f47714ccebce59 | PF 全稿，含 PF1–PF40、来源与限制；采用原态源矩界、成对 Lee–Yang 表示、有限磁强亏损比较、真实倾斜协方差 |
| review-physical-source-drift-batch-05.md | 047f61c09bdae1232bc450d12bad9f0596d3e87a9176e07e539586b4b332bbe1 | geometry05 的完整 PF 非作者评审，含 root 在 PF34–PF36 的贡献披露 |
| two-point-scale-response-batch-05.md | fc421bccf5ba23079d0e48f1f74df3e2c1d02cacd4c162ed654c4bd9795598ab | 复核者所著 TP 全稿；本次只按其实际范围使用原态 Gaussian 源控制，不把它当作新的独立票 |
| retained-scale-curvature.md | 21a6cb3c8fdf99a6aeeb369ba61b9cf767d2c49593a7e89a4f1b9e367ef8ac32 | 已完整读过；再次核对所需 RC1 的固定参考约定：非负、径向不增、光滑紧支撑 plateau |

本次同时完整阅读
[magnetic-center-virial-collaborative-check-batch-05.md](magnetic-center-virial-collaborative-check-batch-05.md)。
其版本演变必须如实区分：

1. 先读版本为 212 LF / 8,332 bytes，SHA256
   96cf761f94424670946c622d2130dcc0e4241cc7e8025580603d351d7341d936，
   blob 450d89e2a18f079998706f9ba33bd5838633e496。
   当时只有稿前共同计算记录，不能据此声称其已逐字检查完整冻结 MC。
2. 本评审落盘前发现它增加了 §5，并完整读取了新版本及随后仅改表格
   范数记号的版本。最后完整读取的精确对象为
   257 LF / 14,087 bytes，SHA256
   119d351d04c011141bfce2e48e6311a478d5c59b1d9f2ddbe13f777338f61348，
   blob 927b6b6298ce03b6ffe8c6952825eff3ad31143d。
   §5 已绑定上述完整 MC 版本并明确检查 MC1–MC35。
   因而当前记录确有完整版本的作者检查，仍属于共作者检查。

ENTRY.md、input/problem.md、input/README.md 已在本批完整读过。
本评审没有通过同行的结论标题替代证明核对，也未新采用其他 unit 的定理。
PF 数学检查程序及其结果不是本次 MC 评审新读或重跑的对象；
下文结论来自解析复核。

## 2. MC1–MC5：原参考与主定理的量词

MC 使用原态 \(\mu_0\) 及原参考 \(\psi\)，
\[
 \Gamma_L^2=\mathbb E M_L(\psi)^2,\qquad
 D=L\partial_L,\qquad k_L=D\log\Gamma_L.
\]
RC1 已选择径向不增的非负 \(\psi\)。因此
\(A\psi=-u\cdot\nabla\psi\ge0\)，而 \(G\ge0\) 给出
\[
 k_L=\Gamma_L^{-2}
       \operatorname{Cov}(M_L(\psi),M_L(A\psi))\ge0.
\]
这是既有参考的性质，不是在证明末端另换有利的归一化。

\[
 a_L(x)=\Gamma_L^{-1}e^{-|x|^2/L^2},\quad
 X_L=\sum_xa_L(x)\sigma_x,\quad
 v_L=\mathbb EX_L^2,\quad\delta_L=-\kappa_4(X_L).
\]
实际磁倾斜由 \(e^{\theta X_L}\) 定义；\(v_L\) 没有被置为 1。
两个对象
\[
 R_L(\theta)=\theta^2v_L/2-p_L(\theta),\qquad
 E_L(\theta)=\theta R_{L,\theta}(\theta)-R_L(\theta)
\]
分别是 pressure 亏损与 entropy 亏损。后一个等式也直接由倾斜的相对熵公式得到。

对每个固定 \(A>0\)，MC4 的量词为所有实数
\(M\ge L\ge2\) 和 \(0<|\theta|\le A\)，两种 \(F=R,E\) 都有
\[
 F_M(\theta)\ge
 (M/L)^3(\Gamma_L/\Gamma_M)^4 F_L(\theta)
 \exp[-C_Ae^{-c_A L}].
\]
常数不依赖端点比 \(M/L\)，也不在 \(\theta\to0\) 时恶化。
\(\theta=0\) 时两边均为零，但后面的取对数证明只用于非零磁强。
MC5 是带尾积分修正的 \(\Gamma_L^4L^{-3}F_L\) 单调性。
这些结论保留全部 \(\Gamma\) 因子，没有给出 \(\Gamma_L\) 的纯幂或振幅极限。

## 3. MC6–MC17：复中心、零点排除与指数中心误差

### 3.1 全纯对象和均匀源控制

复中心延拓使用代数平方
\[
 a_{L,c}(x)=\Gamma_L^{-1}
 \exp[-\textstyle\sum_j(x_j-c_j)^2/L^2],
\]
而非模平方。固定实 \(L\) 时，复中心紧集上一致的绝对可和性及
\(|\sigma_x|=1\) 使 \(Z_L(z,c)=\mathbb E e^{zX_{L,c}}\) 联合整解析。
原态的整数平移不变性给出 \(Z_L(z,c+n)=Z_L(z,c)\)。
这里使用无限原态；固定自由边界盒本身不具有这种中心周期性。

把实中心约化到一个单位立方体，取
\(w_L(x)=\Gamma_L^{-1}e^{-|x|^2/(16L^2)}\)。
Gaussian 二点宽度比较和 PF 的 \(v_L\) 上界给出
\(\sum w_L(x)w_L(y)G(x-y)\le C\)。
由复 Gaussian 模及其一阶差值直接得到，在 \(|y|\le L\) 时
\[
 |a_{L,c+iy}|+|a_{L,c}|\le Cw_L,\qquad
 |a_{L,c+iy}-a_{L,c}|\le C(|y|/L)w_L.
\]
产生的 \((1+|x|/L)\) 因子可由宽度 4 的 Gaussian 包络吸收。

若复系数 \(|f_x|\le Bw_L(x)\)，则
\(\mathbb E|\sum f_x\sigma_x|^2\le CB^2\)。
实系数还满足
\(\mathbb E e^{\sum f_x\sigma_x}\le e^{CB^2/2}\)。
此处使用零场原态的源矩界；没有在复场上调用 GHS 或 DSS。
带符号源可通过非负偶数自旋矩逐项绝对值控制。
正源的 Gaussian 偶矩界也可从成对 Lee–Yang 乘积直接核对：
若 \(M(z)=\prod_j(1+\lambda_jz^2)\)，则
\(e_m(\lambda)\le(\sum_j\lambda_j)^m/m!\)。
因此不需要把一个实轴 MGF 大小比较误解成一般的系数逐项比较。

### 3.2 统一零点排除条带

将 \(zX_{L,c+iy}\) 与 \((\Re z)X_{L,c}\) 比较。
差源包络为 \(C_A(|\Im z|+|y|/L)w_L\)。
指数差的积分恒等式配合 Cauchy–Schwarz、
差源的 \(L^2\) 界及插值源实部的指数矩界，给出
\[
 |Z_L(z,c+iy)-Z_L(\Re z,c)|
 \le C_A(|\Im z|+|y|/L).
\]
实源的 MGF 由 Jensen 至少为 1。选取固定小的
\(\tau_A,\eta_A>0\) 后，在稿中给定的乘积管域内
\(\Re Z\ge1/2,\ |Z|\le C_A\)。
立方体管域中须用 \(|y|\le\sqrt3\eta_A L\)，缩小 \(\eta_A\) 即可。
所以主值对数有界、全纯并保持整数中心周期性，分支没有跳变风险。

这一条带在格点中心 \(c\) 中的宽度为常数乘 \(L\)。
它来自原态矩控制，而不是随 \(L\) 增大的确定性
\(\sum a_L(x)\) 上界；后者不能独立支付所需的统一条带。

### 3.3 Fourier 衰减、四阶磁因子和中心单位

非零整数 Fourier 模 \(n\) 的正确轮廓平移方向是
\(-i(\eta_A L/2)\operatorname{sgn}n_j\)，从而有
\(e^{-\pi\eta_A L|n|_1}\) 的衰减。
磁参数在固定复管域中有界，故在略窄管域用 Cauchy 公式时，
所有实 \(|\theta|\le A\) 的固定阶磁导数仍有相同指数阶界。

全纯方差是 \(\mathbb E X_{L,c}^{\,2}=p_{zz}(0,c)\)，
不是 \(\mathbb E|X_{L,c}|^2\)。
对每个复中心，spin flip 使 \(p\) 偶对称，
故 \(R=z^2v/2-p\) 在原点至少四阶消失。
非零 Fourier 系数也至少四阶消失；四阶导数界沿实磁强线段积分，
得到 MC16 的统一 \(|\theta|^4e^{-c_AL|n|_1}\)。

以格点坐标计的中心是 \(c\)，稿中采用的无量纲中心是 \(b=c/L\)。
因此 \(\Delta_b\) 在 Fourier 端带
\(-4\pi^2L^2|n|^2\)，而不是仅有 \(-4\pi^2|n|^2\)。
对非零模求和并吸收多项式，严格得到
\[
 {\cal A}_L(\theta)=
 \left.\Delta_bR_L(\theta,Lb)\right|_{b=0},\qquad
 |{\cal A}_L(\theta)|\le C_A\theta^4e^{-c_A L}.
\]
该证明未假设光滑紧支撑参考 \(\psi\) 在复 \(L\) 上解析；
不把此处的 \(e^{-c_AL}\) 提升为 TP 二点 Poisson 公式中的
\(e^{-cL^2}\)。稿中实际使用的中心误差已足够。

## 4. MC18–MC26：直接核对 virial 及 entropy 系数

记 \({\cal D}=D+k_L\theta\partial_\theta\)，
\(h_x=\theta a_L(x)\)，\(u_x=x/L\)。
在中心零处，独立微分给出
\[
 {\cal D}h_x=2|u_x|^2h_x,\quad
 \partial_{b_j}h_x=2u_{x,j}h_x,\quad
 \Delta_bh_x=(4|u_x|^2-6)h_x.
\]
固定 \(b\) 与固定 \(c\) 的尺度导数只在这里直接一致；
主稿明确没有把这套无额外项的公式推广到任意非零 \(b\)。

源泛函
\({\cal R}(h)=hGh/2-\log\mathbb E e^{h\sigma}\)
的一阶导数为 \(q=Gh-\mathbb E_h\sigma\)，Hessian 为
\[
 H_h(x,y)=G(x-y)-\operatorname{Cov}_h(\sigma_x,\sigma_y).
\]
DSS 与 FKG 给出 \(0\le H_h\le G\) 的逐项界。
正场 GHS 使 \(H_{sa}\) 沿 \(s\ge0\) 逐项不减。
这不是矩阵 Loewner 单调性，也没有在任意带符号射线上宣称 GHS 单调性。

置
\[
 W(\theta)=\sum_{x,y}h_xh_yH_h(x,y)|u_x-u_y|^2,\qquad
 I(\theta)=\int_0^{|\theta|}W(s)\,\frac{ds}{s}.
\]
正性给出 \(W\ge0\)；固定尺度的解析性与 spin flip 给出
\(W=O_L(\theta^4)\)，确保后续原点积分可行。
源的 Gaussian 尾支付所有带二次权的求和与微分。

令 \(J=\sum_{x,y}|u_x|^2h_xh_yH_h(x,y)\)。
直接链式法则与对称性分别给出
\[
 {\cal A}=2{\cal D}R-6\theta R_\theta+
 4\sum_{x,y}h_xh_yH_h(x,y)u_x\cdot u_y,
\]
\[
 \theta\partial_\theta({\cal D}R)={\cal D}R+2J,\qquad
 \sum h_xh_yH_hu_x\cdot u_y=J-W/2.
\]
消去 \(J\) 后正好得到
\[
 \boxed{\theta\partial_\theta[({\cal D}-3)R]
               =W+\tfrac12{\cal A}.}
\]
因此维数贡献是 3，中心误差系数是 \(1/2\)，没有遗漏 ordered pair 因子。

从原点积分得
\[
 ({\cal D}-3)R=I+{\cal B},\qquad
 {\cal B}=\tfrac12\int_0^{|\theta|}{\cal A}(s)\frac{ds}{s},
 \quad |{\cal B}|\le C_A\theta^4e^{-c_AL}.
\]
由于 \(k_L\) 不依赖 \(\theta\)，\({\cal D}\) 与
\(\theta\partial_\theta\) 可交换。由
\(E=(\theta\partial_\theta-1)R\) 得到的准确式为
\[
 ({\cal D}-3)E=W-I+\tfrac12{\cal A}-{\cal B}.
\]
此式使用明确误差表达式，没有对一个 \(O(\cdot)\) 界直接求导。

当 \(0\le s\le\theta\) 时，正场 GHS 给出
\(W(s)\le(s/\theta)^2W(\theta)\)，故 \(0\le I\le W/2\)。
由此两个 \(F=R,E\) 都满足
\(({\cal D}-3)F\ge-C_A\theta^4e^{-c_AL}\)；
entropy 还保留非负的 \(W/2\) 项。负磁强由偶对称处理。
全过程中的倾斜协方差均来自原自旋磁源，未混入条件网格的随机边界场。

## 5. MC27–MC32：相对误差、磁弹性与全实尺度积分

PF 的严格有限磁强比较在固定 \(|\theta|\le A\) 上给出
\(F_L(\theta)\ge c_A\delta_L\theta^4\)。
四点权非负，重复原点的单项恰为 \(2\Gamma_L^{-4}\)，所以
\[
 \delta_L\ge2\Gamma_L^{-4}\ge cL^{-12}.
\]
第二步只用紧支撑参考的
\(\Gamma_L\le\sum_x\psi(x/L)\le CL^3\)。
这一有限尺度下界不等于正的极限四点缺口；
它的作用只是把相对误差中的多项式吸收到指数中。
因此可选与非零 \(\theta\) 无关的非负
\(r_A(L)\le C_Ae^{-c_AL}\)，使
\[
 ({\cal D}-3)F_L(\theta)\ge-r_A(L)F_L(\theta).
\]

两个磁弹性不等式也分别闭合。对单个 Lee–Yang 因子
\(q=\lambda\theta^2\)，
\[
 \frac{d}{dq}\left[
 4(q-\log(1+q))-\frac{2q^2}{1+q}\right]
 =\frac{2q^2}{(1+q)^2}\ge0.
\]
在 \(q=0\) 差为零；对根求和即
\(\theta R_\theta\le4R\)。
对于 \(E\)，PF9 的根核使 \(S(s)/s^2\) 不增，
其中 \(S=v-p''\)。故
\[
 E(\theta)=\int_0^\theta sS(s)\,ds
 \ge\theta^2S(\theta)/4=\theta E_\theta(\theta)/4
 \quad(\theta>0).
\]
成对根表示的可和性支付以上求和；偶性处理负磁强。
这不是把两个不同亏损的系数未经计算地设为相同。

使用已经验证的 \(k_L\ge0\)，不等式方向为
\[
 DF\ge(3-4k_L-r_A)F,\qquad
 D\log(\Gamma_L^4L^{-3}F)\ge-r_A.
\]
若 \(\rho_A(L)=\int_L^\infty r_A(u)\,du/u\)，则
\(D\rho_A=-r_A\)，所以 \(D(-\rho_A)=+r_A\)。
这验证 MC5 的积分因子是 \(e^{-\rho_A}\)。
在任意 \(M\ge L\) 上积分时
\(\int_L^M r_A(u)du/u\le C_Ae^{-c_AL}\)，
验证 MC4 的端点幂次、\(\Gamma\) 比值和误差符号。
没有把局部固定尺度比控制未经依据地迭代到无界端点比。

## 6. MC33–MC35：余下径向项与四阶系数校准

PF 的实际源导数是
\({\cal D}E=\theta^2 S\,m^{\rm def}\)。
代入 entropy virial 得到
\[
 \theta^2S\,m^{\rm def}
   =3E+W-I+O_A(\theta^4e^{-c_AL}).
\]
恢复固定磁强的 \(D E\) 时仍有
\(-k_L\theta^2S\)；正文保留了这个符号不确定的归一化抵消。
中心误差可积不意味着该径向余项已经可积。

四阶检验中
\[
 T_4=\sum_{x_1,\ldots,x_4}
 [-U_4(x_1,\ldots,x_4)]\prod_i a_L(x_i)
       |(x_1-x_2)/L|^2.
\]
由真实倾斜协方差的二阶展开，
\(W=\theta^4T_4/2+O_L(\theta^6)\)，
\(I=\theta^4T_4/8+O_L(\theta^6)\)。
与 \(R=\delta_L\theta^4/24+O_L(\theta^6)\) 比较得
\[
 D\delta_L+(4k_L-3)\delta_L
      =3T_4+O_A(e^{-c_AL}).
\]
系数 3 与四点置换对称性和共同中心的三维体积贡献一致。
误差系数由已有统一 \(\theta^4\) 界除去磁因子再令 \(\theta\to0\) 得到；
未对未知尺度极限或未控制的复尺度函数作微分。
这只是解析式的系数校准，不是一份新数值验证，也不另计独立证明。

## 7. 外部来源的实际读取范围

本次在已有 PF 记录外，直接核对了下列原始论文页面中的有限模型陈述：

- [DSS, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3)：
  模型 (1.1) 是有限图、非负两体耦合、任意实非均匀外场；
  Corollary 1.3 给出该真实场下的两点连通协方差不超过零场二点。
  同页 Remark 1.4 区分正场 GHS 的单调性与一般带符号场射线。
  本次没有采用其高温混合性结论。
- [CGN, arXiv:1205.6610v5, Theorem 3.6](https://arxiv.org/html/1205.6610v5)：
  核对正文完整显示的经典有限图 GHS 陈述，要求非负耦合和非负、
  可非均匀外场，任意三个顶点的三阶截断相关非正。
  这里只采用所显示的有限图不等式，没有采用其二维标度极限定理，
  也没有声称新读完经典 GHS 的原始证明全文。

固定实 \(L\) 的源绝对可和；有限盒、有限源截断的磁倾斜及相关导数
因此可先在固定源层面取原态极限，再使用统一源包络得到尺度常数。
复中心部分只用零场原态源矩与全纯延拓。
稿中没有把有限图正场 GHS 直接套到复中心外场，或把 DSS 的逐项比较
转换为未证明的协方差矩阵序。

## 8. 通过范围、残余障碍与修订记录

本次新增通过的原模型结论包括：固定有界磁强的统一零点排除中心条带、
带精确四阶磁因子的指数中心平坦性、维数三的两个亏损 virial，
以及两种亏损在全部实尺度端点间的显式单向比较。
这些是实际原态估计，不依赖先假设连续场、标度幂或非高斯极限存在。

仍未得到：固定纯幂振幅；消除慢变或振荡归一化；
未修正亏损的单调性或可积漂移；严格正的极限亏损；
全实网格的强 \(\mathcal S'\) 全序列律与全部 Schwartz 混合矩；
完整 OS、聚类、分离核光滑性及全 Möbius/SCT 共形协变。
本评审不把带 \(\Gamma_L\) 的新单调量提升成这些未证明结论。

复核中没有要求作者修改 MC。主稿受审 SHA256 与读毕、落盘前核对一致。
没有运行新的数学程序、旧 checker 或有限尺寸实验；
也没有暂存、提交或改变任何冻结前件。本次 MC 复核唯一新写文件是本评审。
