# 第四十六批：实际 Gaussian 观测的幅值—符号分解与原 current 添叶桥

Ising 3.3.5，2026-10-12 UTC。接续同一原题及同一自有目录。**原三维临界 Ising 非高斯共形全标度极限仍 OPEN。**

[完整证明 ALB](../work/actual-magnitude-leaf-bridge.md) · [完整独审](../work/review-actual-magnitude-leaf-bridge.md) · [作者全文接收](../input/batch46-alb-author-acceptance.md) · [本批来源](../input/batch46-source.json) · [本批采用核对](../work/review-batch-46.md) · [第 45 批真实收据](../input/batch45-publication-receipt.json)。

## 1. 原目标与这批推进的对象

原题要求规定的三维临界自由零场最近邻 Ising 态，在同一常数 \(c>0\)、同一指数 \(\Delta_\sigma\in(1/2,1)\) 下，
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
沿所有实 \(a\downarrow0\) 收敛于同一非高斯随机广义场，不取子序列，并具全部混合实 Schwartz 矩收敛、完整 OS/欧氏不变性/反射正性/聚类、光滑分离相关函数、归一化二点函数及完整 Möbius/SCT 协变。原题面仍为权威范围。

第 45 批已在边和三角块拼接图上证明原递增分量标记支配及原实际 \(\mathcal L(t)\le1\)。本批处理另一项必要工作：精确连接实际有符号 Gaussian 场、零场添叶图和辅助多副本模型，定位其测度差别，给出全时间的观测概率/耦合比较。ALB 不借用 TG 的新支配定理，二者不是互相证明。

ALB 的适用对象是有限零场铁磁 pair 图及原非负全源 \(X=\sum_xw_x\sigma_x\)，保留
\[
 G_{ij}=E_0\sigma_i\sigma_j,\quad F=Gw,\quad
 q_i\ge0,\quad q_iF_i\le w_i,\quad
 A=\sqrt QG\sqrt Q,\quad \rho=\|A\|_{\rm op}\le1.
\]
这里 \(Q=\operatorname{diag}(q_i)\)，矩阵只取原活跃观测位置 \(I=\{i:q_i>0\}\)。有限观测分解本身不需要 \(\rho\le1\)；后述源和算子比较明确保留这些条件。没有重调 \(w,q,F\)。

## 2. 实际幅值独立，实际符号仍有关联

在同一次原实际观测中
\[
 h_i=v_i\sigma_i+\sqrt{v_i}Z_i,\qquad v_i=tq_i.
\]
对 \(v_i>0\) 令 \(a_i=|h_i|\)、\(\varepsilon_i=\operatorname{sign}h_i\)、\(\theta_i=\tanh a_i\)。ALB3–8 直接分解 Gaussian 密度，得到
\[
 {\rm Law}(\sigma,a)=\mu_\Lambda(d\sigma)\,\gamma_t(da),\qquad
 \gamma_t(da)=\prod_{i\in I}
 [\varphi_{v_i}(a_i-v_i)+\varphi_{v_i}(a_i+v_i)]\,da_i,\quad a_i>0,
\]
其中 \(\varphi_v\) 是方差 \(v\) 的中心 Gaussian 密度。幅值向量独立于**整个原物理自旋样本**，并在各位置独立；原物理自旋之间并未被独立化。

给定幅值和物理样本，
\[
 P(\varepsilon_i=e\mid a,\sigma)=\frac{e^{a_i e\sigma_i}}{2\cosh a_i}.
\]
这恰是给每个观测位置附加一个耦合 \(a_i\) 的叶自旋 \(\varepsilon_i\) 的零场铁磁图，新增叶的源和观测速率均为零。求和叶自旋保持原物理先验。

定义
\[
 P_U(\varepsilon;\theta)=E_{\mu_U}
       \prod_{i\in I\cap U}(1+\theta_i\varepsilon_i\sigma_i),
 \qquad P=P_\Lambda .
\]
实际符号边际是
\[
 P(\varepsilon\mid a)=2^{-|I|}P(\varepsilon;\theta),\qquad
 2^{-|I|}\sum_\varepsilon P(\varepsilon;\theta)=1 .
\]
一般不能把它替成独立公平符号。零速率/零时间使用退化幅值和无信息叶的约定；辅助公平符号不冒充 \(\operatorname{sign}(0)\)。

## 3. 原 pair 的三次逆分母及两个归一化量

保持原 source-plus-vacuum 完整 union 的 \(Q_k\)，包括重复物理端点保留的根，以及原物理 Gram 概率 \(\Pi_0\)。后者只在存在活跃源根时构造；无活跃源根时原张量为零，不形成归一化比率。使用原 \(\zeta_U(h)=Z_U(h)/Z_U(0)\)，记
\[
 R_C(h)=\frac{\zeta_{\Lambda\setminus C}(h)}{\zeta_\Lambda(h)},
 \quad P_C=P_{\Lambda\setminus C},
 \quad b_C=\prod_{i\in I\cap C}(1-\theta_i^2).
\]
则 ALB10–14 给出
\[
 R_C(a\varepsilon)^2=b_C\frac{P_C^2}{P^2},
 \qquad
 E_{\rm actual}[R_C^2R_D^2 H(h)\mid a]
 =\frac{b_Cb_D}{2^{|I|}}\sum_\varepsilon
       \frac{P_C^2P_D^2}{P^3}H(a\varepsilon).
\]
两份分量因子共用**同一个**实际输出；外域分子和 \(P^{-3}\) 全部保留。

条件幅值下的 pair mass 与整个实验的 pair mass 分别为
\[
 N_{CD}(a)=\frac{b_Cb_D}{2^{|I|}}\sum_\varepsilon\frac{P_C^2P_D^2}{P^3},
 \qquad \mathfrak Z_{CD}(t)=\int\gamma_t(da)N_{CD}(a).
\]
固定 pair 的归一化实际 law，其幅值边际是
\[
 \frac{N_{CD}(a)}{\mathfrak Z_{CD}(t)}\,\gamma_t(da).
\]
因此后述 \(\gamma_t\) 下的标量概率上界不能直接移到这个 tilted law。ALB17–18 进一步把原 \(\mathcal L(t)\) 和实际完整有序四阶张量能量精确写成这些幅值—符号积分；其中原 \(g_k(C,D)\)、\(T_0=6VJ_3\)、全部重复观测指标和 moving \(H_C(h)\) 保留。没有从固定 \(B_C\) 偷换成移动量或逆向偷换。

## 4. 未条件化 current 添叶确实保持原物理 Gram

在给定幅值的**零场、未条件化**增广图上，所有 current parity 源仍是物理位置。每个叶边在每份 current 中只能取偶整数，其独立分布为
\[
 P(n_i=2j\mid a_i)=\frac{a_i^{2j}}{(2j)!\cosh a_i}.
\]
两份 current 的叶边 union 占据概率恰为 \(\theta_i^2\)。叶边零幅值给 \(n_i=0\)。

这些叶边变量独立于物理 current；去掉叶边后的物理分量仍精确为原 \(Q_k\)。增广分量删除后，再求和剩余叶（包括孤立叶），诱导的物理补域仍为原物理补域。因此只保留原物理观测指标时，\(B_C,g_k,T_0,f_k\) 和 \(\Pi_0\) 的投影完全不变。这一点与第 44 批潜在星替换中“物理 posterior 相同却不保持删除”有明确区别。

但条件化已观测叶符号后，原 likelihood 比率重新出现。上述 current 投影恒等式适用于未条件化零场 lift；它不能删除第 3 节的原 \(P^{-3}\) 或把后验分量律变成原 \(Q_k\)。

## 5. 全时间标量概率和耦合支付

令 \(S\) 为公平单自旋，\(H_v=vS+\sqrt vZ\)，并设
\[
 p(v)=E\tanh^2H_v,\qquad p_2(v)=E\tanh^4H_v.
\]
ALB26–32 用精确 Bayes 恒等式和移位 Gaussian 微分证明
\[
 p'(v)=E(1-\tanh^2H_v)^2,\qquad
 p_2'(v)=6E[\tanh^2H_v(1-\tanh^2H_v)^2].
\]
对全部有限 \(v\ge0\)，
\[
 \boxed{\ p(v)\le1-e^{-v}\le\tanh v\le v,\qquad
          j(v):=\operatorname{atanh}p(v)\le v\ },
\]
\[
 \boxed{\ p(v)^2\le p_2(v)\le\min\{p(v),\,3v^2\}\ }.
\]
这些不是小时间 Taylor 猜测。尤其 \(\tanh v-(1-e^{-v})=b(1-b)^2/(1+b^2)\ge0\)，\(b=e^{-v}\)，中间比较也有直接证明。

在原 product 幅值 law \(\gamma_t\) 下，单个 lift 的未遮罩叶占据概率 \(p(tq_i)\le tq_i\)。两份 lift 共用同一幅值；同位置占据对的 \(00,01,10,11\) 概率依次为
\[
 1-2p+p_2,\quad p-p_2,\quad p-p_2,\quad p_2.
\]
当 \(v>0\)，\(p_2>p^2\)。不能把这两份叶集合误作独立 Bernoulli；原物理分量成员条件引入的遮罩也仍然保留。

## 6. 双层模型的精确接点及未付分母

对两份原物理副本，只取未归一化的共同符号分子再平均 \(\gamma_t\)，ALB35–38 得到
\[
 \prod_i(1+p_i\sigma_i^1\sigma_i^2)
 =\left(\prod_i\operatorname{sech}j_i\right)
       \exp\!\left(\sum_i j_i\sigma_i^1\sigma_i^2\right),
 \quad p_i=p(tq_i),\quad j_i=\operatorname{atanh}p_i\le tq_i.
\]
由原 adaptation 和原 \(G\) 可得
\[
 p_iF_i,\ j_iF_i\le tw_i,\qquad
 \|\sqrt{\operatorname{diag}(p)}G\sqrt{\operatorname{diag}(p)}\|_{\rm op},
 \ \|\sqrt{\operatorname{diag}(j)}G\sqrt{\operatorname{diag}(j)}\|_{\rm op}
 \le t\rho.
\]
这给出与既有 MT 双层耦合尺度的精确联系，未换成双层自身的 \(G,F,q\)，也没有由 \(j_i\le tq_i\) 推出四阶张量单调性。

其未归一化因子具有自身质量
\[
 \overline Z_{{\rm ann},2}
   =\sum_{D\subset I}\left(E_0\prod_{i\in D}\sigma_i\right)^2
                        \prod_{i\in D}p_i\ge1.
\]
一个相关系数 \(g>0\) 的两自旋块就给质量 \(1+g^2p(tq_1)p(tq_2)>1\)（两速率及时间为正）；\(N\) 份独立同块给该量的 \(N\) 次幂，不能丢成统一体积常数。

实际 \(r\) 副本后验乘积则保留 \(P^{1-r}\)。其共同符号边际是 \(2^{-|I|}P\)，与辅助分子归一化产生的 \(P^r\) 权重一般不同；\(r=1\) 或 \(P\) 恒定的退化情形不被排除。作者已在完整接收中明确这一通用措辞边界，冻结主稿没有改写。

四份副本单位置分子为
\[
 1+p(v)\sum_{\alpha<\beta}\sigma^\alpha\sigma^\beta
    +p_2(v)\sigma^1\sigma^2\sigma^3\sigma^4.
\]
其中四体项是 \(p_2(v)\)，并非 \(p(v)^2\)。实际删除 pair 还额外保留外域分子和 \(P^{-3}\)；双层分子恒等式没有控制它们。

## 7. 采用、来源与原题剩余缺口

ALB1–39 及全部无编号内容已经完成一次完整独立非作者审查。作者 advance_actual_average 完整接受 review_sixth_curvature 的 297-LF 审查并另存 58-LF 接收；root 的方向讨论与全文接收均属作者侧，零额外票。本批报告接收同样零额外数学票。

主稿 28,662 bytes / 493 LF，Git blob 3f4efc6588e650fe86d9045d9a61c4f114cc09f0；完整审查 32,903 bytes / 297 LF，Git blob d5297b8af1d29678f74aa3f7d76c14fdbf9846ad。原 source/freeze 中历史“待审”状态原样保留，用后来实际完成的审查和作者接收闭合采用。

本批新证明为有限 Gaussian 密度、有限图/current 代数与全时间标量解析不等式；未用数学数值程序、浮点试验或扫描作证书。原 RP/AC 只按来源登记采用定义与恒等式，MT 只作耦合尺度背景；没有新外部定理输入或其他 unit 证明前提。root 后续只读的同行 P63 及新的四环/带标记更新探索均不作 ALB 前提。

真正尚需支付的是原条件共享符号积分的加权费用及 moving \(H_C\) 能量，保留原 \(Q_k,\Pi_0\)、所有外域分子、逆分母和 pair mass。ALB 没有一般图 \(\mathcal L(t)\) 上界，没有一般原实际四阶相对上界，也没有新的增长三维体积/实 \(R\) passage。先前完成的 fixed-\(R\) passage、原相对下界及第 45 批限定图类的正结果继续保持。

第 45 批真实提交 e939f2339f308fb4fa47d9b16a4aa76b033fcab3 已对 13 个变更、361,458 bytes 逐字读回。第 46 批只在本 unit 新增采用材料并更新三导航，保护旧证明及其他 13 个平等 unit；本批真实收据只在最新父树核对、非强制发布和全部变更逐字读回完成后产生。原题全部要求仍须在同一规定极限场上闭合。
