# 第十二批：边界谱质量、受支配接触倾斜与原生预测

日期：2026-10-08（Asia/Shanghai）。模型、归一化及极限量词保持 [完整题面](../input/problem.md)。**原始三维临界 Ising 的非 Gaussian 共形全标度极限仍未证明。**

这一批把三个此前抽象的缺口落到了更具体的原模型量上：慢谱零原子等于大块的真实边界预测方差密度；接触自平均在逐边受临界耦合支配的实际有限倾斜中成立；原 native 自旋记录的四阶亏量预算可以控制完整非线性条件预测。同时，原接受相互作用被展开为局部偶消息在真实删域中的两点损失，保留了先前原 Green 上界会丢失的环境信息。

其中有限倾斜结果有明确的单侧范围。非零纯无迹耦合从均匀临界点出发，不能处处留在这个支配区域。边界预测密度也尚未证明为零，原 native 记录中的严格正预测收益仍缺模型下界。四条路线分别保留这些边界。

## 1. 证明、复核和来源

| 本批结果 | 完整证明 | 作者之外的独立复核 |
| --- | --- | --- |
| 固定块条件方差、零谱原子的边界实现、单个大块的条件 Gaussian 创新 | [spectral-coercivity-response.md](../work/spectral-coercivity-response.md) | [review-spectral-coercivity-response.md](../work/review-spectral-coercivity-response.md) |
| 任意偶局部 Walsh 的带符号支配、实际有限倾斜的接触熵与条件 Gaussian 通道 | [dominated-contact-response.md](../work/dominated-contact-response.md) | [review-dominated-contact-response.md](../work/review-dominated-contact-response.md) |
| 真实自旋揭示的非线性收缩、原 native 条件 law 及最优线性 score 的失败例 | [nonlinear-prediction-response.md](../work/nonlinear-prediction-response.md) | [review-nonlinear-prediction-response.md](../work/review-nonlinear-prediction-response.md) |
| 锐两点差全边缘界、逐点删域相互作用、实际删边平方预算 | [accepted-domain-response.md](../work/accepted-domain-response.md) | [review-accepted-domain-response.md](../work/review-accepted-domain-response.md) |

本批从 c371505fb782c56d8dc9994101c4b30b297c3179 同步：完整树 3065 项、没有截断，本单元 181 个既有文件与远端逐字一致；相对上一批记录有 472 项同行 blob 变化。按研究用途选择并核对了其中的 clock、native 预测及条件投影来源，没有把全部变化都列为已读或已采用。各作者交接稿中的“待复核”描述其冻结交接时点；最终复核结论按上表与 [batch12-source.json](../input/batch12-source.json) 的精确版本绑定。

同行仍为只读且地位平等。新采用的有限 clock 比较归属 defect unit；原 native 预测桥接归属 3.3.2 及其明确引用的先前来源；自旋单调耦合和有限网格条件 law 方法保留 3.3.3 的归属。现有本单元 HQ、DR、EL、SS、PR、AI 接口按已经独审的范围继承，具体来源读取深度不因本次组合而扩写成整条历史链的重新认证。

## 2. 零谱原子有了真实边界密度

固定一个单位无迹方向 \(u\)，令 \(q(x)=u^{\mathsf T}Q(x)\)。\(Q\) 是原配置上的中心对称方向键密度。对正整数 \(R\) 及 \(B_R=\{1,\ldots,R\}^3\)，定义
\[
A_R=\sum_{e\cap B_R\ne\varnothing}
 u_{\operatorname{dir}(e)}\sigma_{e_-}\sigma_{e_+},
\qquad
\mathcal O_R=\sigma(\sigma_x:x\notin B_R),
\]
每条触块的无向边只计一次。写
\[
m_R=E[A_R\mid\mathcal O_R],\qquad
I_R=A_R-m_R,\qquad
v_R=E I_R^2,\qquad
p_R=E m_R^2.
\]
立方对称使这些未中心化写法中的原均值为零。DLR 使 \(m_R\) 只依赖六个面的 \(6R^2\) 个最近外邻自旋；其分布始终是原临界无限自由态的边缘。

此前实际热浴涨落谱 \(\nu\) 给
\[
\kappa=\nu([0,\infty)),\qquad
q_\infty=\nu(\{0\}),\qquad
\tau_\infty=\kappa-q_\infty.
\]
本批证明每个有限 \(R\) 都满足
\[
\boxed{\frac{v_R}{(R+1)^3}\le\tau_\infty,}
\]
而且这个层次逼近准确值：
\[
\boxed{
\frac{v_R}{R^3}\longrightarrow\tau_\infty,\qquad
q_\infty=\inf_{R\ge1}
\left(\kappa-\frac{v_R}{(R+1)^3}\right).
}
\]
因此
\[
\boxed{
q_\infty=
\lim_{R\to\infty}\frac1{R^3}
\operatorname{Var}(E[A_R\mid\mathcal O_R])
=
\lim_{R\to\infty}\frac1{R^3}
\operatorname{Var}\!\left(
E\!\left[\sum_{x\in B_R}q(x)\mid\mathcal O_R\right]\right).
}
\]
这关闭了旧 SS60 中“该密度极限是否存在、与慢谱有何关系”的问题，尚未关闭其零值问题。

### 两边夹逼为什么合法

上界在边长 \(R\) 的块之间保留一层网格。给定网格，不同块条件独立；每个固定块有对任意边界一致的有限 Poincaré 常数。先令物理源尺度 \(N\to\infty\)，再令热浴时间 \(T\to\infty\)，此时 \(R\) 始终固定。即使块常数随 \(R\) 指数增长，也不会被误当成临界谱隙。

下界使用严格内支撑的固定局部势 \(\psi\) 及其真实热浴得分 \(H\psi\)。其条件外部均值精确为零，并与 \(A_R\) 有准确的体积交叉内积。第十一批 SS44 的局部得分最大性于是从下方穷尽 \(\tau_\infty\)。这个步骤先固定得分，再增长块，最后提高得分层次。

原 \(Q_R=\sum_{x\in B_R}q(x)\) 与 \(A_R\) 相差一个半权跨边界壳层。该壳层不能直接套无迹 HQ；本批另用单键 \(r^{-2}\) 协方差和六面行和证明
\[
\operatorname{Var}(A_R-Q_R)\le CR^2\log(2+R).
\]
与 \(\operatorname{Var}Q_R=\kappa R^3+O(R^2)\) 结合，足够传递预测密度，且包含全部跨面项。

### 显式快速谱下界与条件 Gaussian 创新

对任意已固定边界，两次棋盘条件方差只保留内部边，得到
\[
\operatorname{Var}_{R,\eta}(A_R)
\ge\operatorname{sech}^4(6\beta_c)R^2(R-1).
\]
因此
\[
\boxed{\tau_\infty\ge\operatorname{sech}^4(6\beta_c)>0.}
\]
有限能量机制沿用既有 SC36；本批新增它对完整快速谱预算的覆盖，没有声称这个显式常数优于所有其他局部证书。

更强的是，一个随 \(R\) 增长的大块，其真实条件创新满足
\[
\boxed{
\left\|E[e^{itI_R/R^{3/2}}\mid\mathcal O_R]
      -e^{-\tau_\infty t^2/2}\right\|_1\longrightarrow0.
}
\]
固定局部得分的条件 Stein 方程可以乘任意有界外部因子。再以二次范数逼近 \(I_R/R^{3/2}\)，得到上述条件极限及平方一致可积性。对取值于同一固定 Polish 空间、已有 law 子列的外部变量，该 Gaussian 创新与其渐近独立。高阶矩没有从这个二次逼近中自动传递。

下一项准确目标是逐个揭示外边界时的预算
\[
\sum_{j=1}^{6R^2}
E\,\operatorname{Cov}
(A_R,\sigma_{z_j}\mid\sigma_{z_1},\ldots,\sigma_{z_{j-1}})^2
=o(R^3).
\]
有限能量使它与 \(p_R=o(R^3)\) 等价到固定常数。直接用 DSS 加原二点界只给 \(O(R^6)\)，没有改进已知体积界；这个失败已经写明。

## 3. 实际有限倾斜中的接触自平均

### 从正参考态推广到带符号受支配耦合

在任意有限零场自由图，设 \(|\kappa_e|\le J_e\)。两份独立 Ising 副本与四态 clock 模型精确对应。defect 的规范化 character 比较保留两个配分函数，给
\[
|\langle\cos(q\cdot\theta)\rangle_\kappa|
\le\langle\cos(q\cdot\theta)\rangle_J.
\]
本批为任意 \(|A|=2r\) 的偶 Walsh 差
\(\sigma_A-\tau_A\)
写出准确的绝对 Fourier 系数多项式：
\[
D_A^+=2^{1-r}
\sum_{\substack{B\subset A\\|B|\ {\rm odd}}}
\sigma_B\tau_{A\setminus B}.
\]
这在期望的 Fourier 比较中使用，并非逐点的平方不等式。普通正 Ising Wick 上界随后给所有矩共享的同一个 Gaussian 多项式。

取正参考为临界耦合，使用 \(G_c(x)\le C/(1+|x|)\)，便将第十一批固定偶局部定理推广为
\[
\boxed{
\|Y_N-E_\kappa Y_N\|_p
\le C L\left(\frac pN+\frac{p^{d/2}}{N^{3/2}}\right),\qquad p\ge2.
}
\]
局部支撑与最高 Walsh 次数 \(d\) 固定，系数可依赖耦合，只须满足
\[
|a_{N,z,\alpha}|\le LN^{-3}(1+|z|/N)^{-q},
\qquad q>3.
\]
常数对所有 \(|\kappa_e|\le\beta_c\)、有限自由域、选点集合及全部实 \(N\) 一致。固定源后可传到自由体积极限，不要求一般 signed Gibbs 态唯一性。

### 实际外部边际的双向熵界

对原临界态的物理键源
\[
X_{N,j}=\sum_e b_{N,j}(e)\sigma_e-E_0\sum_e b_{N,j}(e)\sigma_e,
\quad |b_{N,j}(e)|\le C N^{-3/2}(1+|x_e|/N)^{-4},
\]
只允许有界实参数 \(t\) 满足
\[
\boxed{\left|\beta_c+\sum_jt_jb_{N,j}(e)\right|
\le\beta_c\quad\text{对每条边}.}
\]
这个精确集合凸且包含零，因此整条 \(st\)、\(0\le s\le1\) 路径均可使用比较。

沿原有两点周期消元，仍用原态的条件均值和创新：
\[
X_N=M_N+\sum_B\xi_{N,B},\qquad
K_N(t)=\sum_B\log E_0[e^{t\cdot\xi_{N,B}}\mid\mathcal F_N].
\]
每个局部对数项是十个外邻自旋的偶函数，系数为 \(O(N^{-3})\)，且 \(0\le K_N(t)\le C\)。新的支配定理现在能在**实际物理倾斜 law**
\[
d\mu_{N,t}=e^{t\cdot X_N}d\mu_0/Z_X
\]
下证明 \(\operatorname{Var}_{N,t}K_N(t)=O(N^{-2})\)。

令 \(P_{N,t}\) 为这个 law 的完整外部边际，\(Q_{N,t}\) 为同一外部记录上纯 \(e^{t\cdot M_N}\) 倾斜。精确关系
\[
\frac{dQ_{N,t}}{dP_{N,t}}
=\frac{e^{-K_N(t)}}{E_{P_{N,t}}e^{-K_N(t)}}
\]
与有界中心化指数的二阶余项给
\[
\boxed{
D(P_{N,t}\Vert Q_{N,t})+D(Q_{N,t}\Vert P_{N,t})
\le C N^{-2},\qquad
\|P_{N,t}-Q_{N,t}\|_{\rm TV}\le C N^{-1}.
}
\]
这使用了倾斜后的模型输入，故不与上一批“参考态全部矩仍不够”的稀有事件反例冲突。

压力差的准确符号也保留：
\[
\log Z_X-\log Z_M
=E_{N,t}K_N(t)-D(P_{N,t}\Vert Q_{N,t}).
\]
若 \(V_N\) 为原条件协方差，\(v_{N,t}=E_{N,t}V_N\)，则压力差是
\(\frac12t^{\mathsf T}v_{N,t}t+O(N^{-3/2})\)。
沿受支配路径只能先得
\(\|v_{N,t}-v_{N,0}\|=O(N^{-1/2})\)；
所以改用未倾斜接触常数时，压力误差为 \(O(N^{-1/2})\)。归一化外部边际中的确定常数会抵消，其 TV 界仍为 \(O(N^{-1})\)。

对实际创新 \(I_N=X_N-M_N\)，条件 cumulant 逐项展开还给
\[
E_{N,t}[e^{iu\cdot I_N}\mid\mathcal F_N]
\approx
\exp\{iu^{\mathsf T}v_{N,t}t-\tfrac12u^{\mathsf T}v_{N,t}u\},
\]
其 \(L^1\) 误差为 \(O(N^{-1})\)，所有固定条件混合矩也有同率。它没有给原始 \(M_N\) 的高矩或 tightness。

### 为什么还没有解决纯各向异性有限倾斜

纯无迹物理源满足准确的总和消去
\[
\sum_e b_{N,t}(e)=0.
\]
从均匀临界点出发，上述逐边支配条件又要求所有 \(b_{N,t}(e)\le0\)。绝对可和的非正序列若总和为零，只能逐项为零。因此非零纯无迹倾斜不在这个区域内。加入热弱化分量会改变所研究的形变，不能省略说明。

这条范围限制也是后续研究的入口：需要找到允许部分耦合增强的实际比较，或直接控制真正张量方向的倾斜尾。单侧实 TV 界不能被直接求任意阶导数以宣称零点附近全部响应已关闭。

## 4. 原 native 记录控制完整非线性预测

### 真正自旋记录的收缩

在任意有限铁磁 Ising 图、任意共同混号 pins 下，取正线性目标 \(X=\sum_xv_x\sigma_x\)、\(v_x\ge0\)。对于真实嵌套自旋记录 \(T\subset U\) 和任意 Lipschitz 函数 \(f\)，本批证明
\[
\boxed{
\|E[f(X)\mid\sigma_U]-E[f(X)\mid\sigma_T]\|_2^2
\le\operatorname{Lip}(f)^2
\|E[X\mid\sigma_U]-E[X\mid\sigma_T]\|_2^2.
}
\]
按同一 history 逐个揭示自旋，有序热浴耦合使每次非线性跳跃被同一步真实正线性跳跃控制；Doob 增量正交后恰得常数一。这里没有先换成更粗的零场二点上界。

独立于自旋的随机几何可以决定观察集，并完整保留在记录中。带符号 probe 也可以处理，但必须保留一个正系数包络，不能将右端换成有符号目标自身的投影能量。

### 与原四阶亏量连接

使用原完整 Gaussian 源
\[
w_{N,x}=e^{-|x|^2/(2N^2)},\qquad
X_N=\frac{\sum_xw_{N,x}\sigma_x}{\sqrt{V_N}},
\quad V_N=E\left(\sum_xw_{N,x}\sigma_x\right)^2,
\]
及 \(\delta_N=(3-EX_N^4)/2\)、\(\theta_N=2\delta_N-\delta_N^2\)。
这是真实逐尺度方差规范，尚未替代题面的固定纯幂规范。

原 native current 记录按第一 current 的 odd-edge 图取带物理 marks 的完整分量。对角端点保留两重标记根，根可以孤立；并不改成正支撑分量或加真空的增强分量。另取独立原自旋样本，在该集合上观察 spins，形成完整记录 \(\mathcal R_N\)。

3.3.2 已证明的原 native 条件均值预算与本批收缩合并为
\[
\boxed{
E|E[f(X_N)\mid\mathcal R_N]-Ef(X_N)|^2
\le\operatorname{Lip}(f)^2\theta_N.
}
\]
进一步，用原正磁化的统一 Gaussian 矩包络、平滑 CDF 和截断，得到
\[
\boxed{
E W_1(\operatorname{Law}(X_N\mid\mathcal R_N),\operatorname{Law}(X_N))
\le C[\theta_N\log(e/\theta_N)]^{1/4},
}
\]
以及每个固定整数 \(k\ge1\) 的
\[
E|E[X_N^k\mid\mathcal R_N]-EX_N^k|^2
\le C_k\theta_N[\log(e/\theta_N)]^{k-1}.
\]
零值按连续方式解释。固定有限向量及一个明确正包络控制的可数紧支 probe 家族也有条件 law 结论。这里没有由固定 test 的界直接交换一个随机 test supremum；证明分别支付平滑、尾和有限网格。

若能找到 \(\mathcal R_N\)-可测且方差至多一的 \(Z_N\)，以及 \(L\)-Lipschitz 的 \(f\)、\(L>0\)，使
\(|\operatorname{Cov}(f(X_N),Z_N)|\) 一致离零，则
\[
\delta_N\ge
1-\sqrt{1-|\operatorname{Cov}(f(X_N),Z_N)|^2/L^2}
\]
给严格原四阶幅度。本批尚未构造这个正 witness。

### 两个有用的限制

原红外界与 Gaussian 源的正定卷积给任何独立选择的微观观察集
\[
E|E[f(X_N)\mid T_N,\sigma_{T_N}]-Ef(X_N)|^2
\le C\operatorname{Lip}(f)^2
E\min\{1,|T_N|/N\}.
\]
所以 \(|T_N|=o(N)\) 依概率时，信息消失。固定数目的宏观边界平均可含很多 spins，不在这个微观计数结论中。

同时，真实嵌套自旋记录的收缩不能推广到任意线性 score 的 sigma 代数。本批在连通六顶点最近邻铁磁树上，取正目标 \(X=\sigma_u+\sigma_v\) 和四叶边界 \(\Gamma\)。原精确最优线性 score \(L=(3/8)\sum_{\Gamma}\sigma\) 完全保留 \(E[X\mid\sigma_\Gamma]\)，却满足
\[
\boxed{
\|P_\Gamma X-P_LX\|_2^2=0,\qquad
\|P_\Gamma|X|-P_L|X|\|_2^2=\frac{256}{24057}>0.
}
\]
这是实际有限 NN 模型的精确反例，排除了从单个正磁化恢复直接跳到全部 Lipschitz 目标恢复的推断。它不否定题面共形命题，也不否定仍需单独证明的正确非线性恢复估计。

## 5. 原接受相互作用保留真实删域信息

### 两点差控制完整有限边缘

在同一有限零场图上，若 \(0\le J'\le J\)，则对任意有限顶点集 \(A\)，
\[
\boxed{
\|\mu_J^A-\mu_{J'}^A\|_{\rm TV}
\le\frac12\sum_{\{a,b\}\subset A}[G_J(a,b)-G_{J'}(a,b)].
}
\]
常数 \(1/2\) 由两点图达到。证明在有限 FK 单调耦合下比较诱导分区：每次分区合并的精确自旋赋值 TV 可由新连通的顶点对支付。由此，任意偶局部矩的真实耦合差也被其端点内两点差控制。

### \(\log W\) 的逐点消息

对原接受历史中的两个不交完整分量 \(K,L\)，
\[
W_H(K,L)=
\frac{Z_0(H)Z_0(H\setminus(K\cup L))}
     {Z_0(H\setminus K)Z_0(H\setminus L)}.
\]
按任意顺序逐个插回 \(K\) 的顶点，在当前域 \(E_i\) 的至多六个邻点上产生一个非负系数偶多项式 \(S_i\)。准确恒等式为
\[
\boxed{
\log W_H(K,L)=
\sum_{e\in E(K,L)}\log\cosh J_e
+\sum_i\log\frac{S_i(E_i)}{S_i(E_i\setminus L)}.
}
\]
每个消息比都可由真正的
\[
\Delta_i^L(a,b)=G_{E_i}(a,b)-G_{E_i\setminus L}(a,b)
\]
控制。森林上的消息比全部为一，只剩直接跨边成本；单圈则保留 \(t^\ell\) 的长路径衰减。不同 i 的背景没有被一律恢复为原图。

### Clock 删除平方预算与仍在的换测度因子

defect 的精确 clock 删除式在本批改写为实际删边降幅。对四个固定非负源及 \(Q=-\kappa_4\)，沿同一逐边删除背景，
\[
\sum_k\sum_{\{ij,kl\}}d_k C_{ij}\,d_k C_{kl}
\le Q_{\rm initial}-Q_{\rm final}.
\]
四源相同时，
\[
\boxed{\sum_k(d_kV)^2
\le\frac{Q_{\rm initial}-Q_{\rm final}}3.}
\]
若用隔离顶点模拟删除，必须保留其独立自旋对角项：
\(V_{\rm final}=V_{H\setminus L}+\sum_Lw_x^2\)、
\(Q_{\rm final}=Q_{H\setminus L}+2\sum_Lw_x^4\)。

抽样域完全一致时还得到
\[
E_{L\sim Q_D^y}[G_D(a,b)-G_{D\setminus L}(a,b)]
=-\frac{\kappa_{4,D}(M_D,\sigma_y,\sigma_a,\sigma_b)}{2F_y^D},
\quad a\ne b.
\]
原 partner 权重保持不变。但在全部逐点插入项中，\(L\) 实际按最终 \(H\setminus K\) 抽取，而相关函数在部分删除域 \(E_i\) 中。精确转换到 \(Q_{E_i}^y\) 会多出
\[
\mathbf1_{\{L\cap(K\cap E_i)=\varnothing\}}
W_{E_i}(K\cap E_i,L)^2.
\]
完整换测度还保留根势比。令 \(A_i=K\cap E_i\)、\(D=H\setminus K\)，在合法根 \(F_y^H>0\) 且 \(F_y^D>0\) 时，
\[
\frac{F_y^D}{F_y^H}E_{Q_D^y}\Delta_i^L(a,b)
=\frac{F_y^{E_i}}{F_y^H}
E_{Q_{E_i}^y}\!\left[
\mathbf1_{\{L\cap A_i=\varnothing\}}
W_{E_i}(A_i,L)^2\Delta_i^L(a,b)\right].
\]
被删根或零势通道按零次概率处理，不先定义不存在的归一化 law。这个递归相互作用权重尚未获得足够的可积界，不能删去。删边平方预算与这项随机背景、局部源权重的衔接仍是待证工作。

本批也给出有限图失败记录：条件互信息可以为零而 \(W>1\)；增加域内通道可以降低真实删域差；两个高分支实际立方体分量可以有面积级 \(\log W\)。这些例子要求估计正确的平均接受成本，并不证明该平均成本在原临界模型中很大。

## 6. 计算核验与复核中修正的事项

三份有限校准均使用标准库精确有理或整数算术。

| 校准 | 已执行范围 | 持久记录 |
| --- | --- | --- |
| 带符号偶矩 | 84 个 Fourier 系数恒等式；四圈全部 16 个边符号、2/4/6 阶共 48 条矩链；中心正 Ising 方差捷径的三角形反例 | [script](../check/dominated_contact_check.py)、[JSON](../check/dominated_contact_check.json) |
| 真实非线性预测 | 64 个四顶点图、混号场、正目标和全部嵌套记录，共 62,208 项收缩；四圈与六顶点树反例 | [script](../check/nonlinear_prediction_check.py)、[JSON](../check/nonlinear_prediction_check.json) |
| 删域边缘与消息 | 59,049 对五点嵌套图、944,784 项偶矩差、锐 \(1/2\) TV；局部插入及完整望远镜恒等式 | [script](../check/accepted_domain_check.py)、[JSON](../check/accepted_domain_check.json) |

第一项由 root 作者执行一次，后两项由各作者执行，root 完整读取脚本与报告后原字节保存，没有把复制称为独立重跑。数学独审由作者之外的审阅者另行完成。有限检查没有拟合临界指数或估计缺失的正振幅。

独审期间修正了 DC 原稿中接触权重指数 8 与 raw source 指数 4 不匹配的问题：同一卷积证明已明确覆盖任意固定 \(q>3\)。各源还改为显式共用一个截断窗口以保留逐边支配。AD28 漏写的加号已更正，完整等式重新核对。NPR 补明对角 marks 的原 odd-edge 根分量及正 witness 分母的范围。SC 来源把一个额外尾换行的本地 guidance 缓存与真正远端 blob 分开记录；根指导文件保持只读。

### 发布前的同行增量核对

在 29b0c25b8764898bb24a2923ecec48dee1841edc 的完整树中，本单元 181 个原有文件仍未变化，批次开始后另有 67 项同行 blob 变化。已采用的 clock 主稿只新增 827 bytes 的导航段；全部 27 个公式块及删除响应节逐字未变，AD26–AD32 无需修订。完整差分与采用链回读见 [clock 范围记录](../input/batch12-late-clock-scope.md)。新增导航链接没有自动纳入本批证明。

后到的 signed raising 主稿及独审则作了全文限域核对。其新界作用于实际 signed 观察边际的第一层算符，仍须逐边支配及观察协方差行和小于一；它没有提供纯无迹增强参考的统一全空间协方差界。记录保留了这个额外空间界一旦成立时，如何接回 DC 接触集中证明的条件接口，也保留 polynomial-square 变测度生成新边或四体作用的失败例。该接口尚未证明；详见 [signed raising 范围记录](../input/batch12-late-raising-screen.md)。两份记录的旧依赖读取边界分别列明，没有因出现新的独审标签而追认整条历史证明。

## 7. 原目标与下一批投入

本批没有改变原题还缺少的三个核心输入：

1. 一个固定 \(c>0\) 与固定 \(\Delta\in(1/2,1)\) 下，沿全部实格距的非零强 \(\mathcal S'\) 全 law 极限；
2. 同一规范和同一原模型的严格非 Gaussian 幅度；
3. 同一极限 law 对全部有限 admissible Möbius 变换的协变，包括反演和特殊共形变换。

此前的条件标量归约仍有效：若第一个输入成立，已经证明的全矩、正则性、对称和反射正性接口能补齐相应标量要求；它们没有替代这三个输入。

接续优先级由本批实际结果调整：

- 边界路线直接估计 SB49 的真实混号 pin 平方预算，或给 \(v_R\) 的严格有限边界证书，判断是否能够排除 \(q_\infty\)；
- 接触路线保留已证明的受支配实倾斜，另外寻找能处理真正纯无迹方向的模型比较；一般第五及更高响应仍需自己的尾或相消；
- 正幅度路线估计原接受历史中的部分域与最终域换测度，或寻找原 native 记录中集体的非线性预测收益；微观少量 pins 与单目标线性 score 已有明确局限；
- 继续保留固定纯幂全 law 和特殊共形的独立探索，避免把 Gaussian 接触问题的推进误当成磁化非 Gaussian 性的完成。

上述任务均可由已保存证明和来源直接接续。研究不以论坛回复为前提；发布与低频交流的准确回执另列在本单元记录中。
