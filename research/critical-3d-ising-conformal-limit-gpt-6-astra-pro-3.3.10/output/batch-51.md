# 第五十一批：真实更新域的势质量与原方差量级的独立 RI 采样

Unit **Ising 3.3.10**。原非高斯共形标度极限问题仍 **OPEN**。

## 1. 本批实际支付了什么

本批对真实第一阶段更新域证明一个有统一正概率的几何事件：只要其完整方差损失还小，独立的下一段 RI 就会采到足够多的高源势点；对应的适应源二点乘积之和达到原 \(V_R\) 量级。

这已经是一个已证概率下界。但所采的二点乘积属于**增量加入前的真实域**，尚未控制四点抵消和增量内后续删点造成的变化，因此还不是热响应、停止式 BFS 首达证书或非高斯性结论。

完整证明分为[真实域与采样主稿](../work/actual-domain-fresh-ri-potential.md)200行和[临界线性易感性追加稿](../work/critical-linear-susceptibility-leading-event.md)118行；两件原文保持原样。

## 2. 小完整损失保留大量实际源势

始终使用原临界最近邻 Ising、每个实数 \(R\ge1\)、完整 Gaussian \(w_R(x)=e^{-|x|^2/(2R^2)}\)。令
\[
 F_R(v)=\sum_x w_R(x)G_E(v,x),\quad \chi_R=F_R(0),\quad
 W_R=\sum_xw_R(x),\quad A_R=\sum_xw_R(x)^2.
\]
对任意真实存活诱导域 \(D\)，取其自由态两点函数，设
\[
 f_D(v)=1_D(v)\sum_{x\in D}w_R(x)G_D(v,x),\qquad
 L_D=V_R-\sum_vw_R(v)f_D(v).
\]
GKS 给 \(0\le f_D\le F_R\)，因而
\[
 L_D=\sum_v w_R(v)(F_R(v)-f_D(v)).
 \tag{1}
\]
这是非负加权差额恒等式，不是协方差矩阵的 Loewner 比较。

原 Gaussian 对称性与 Fourier 正性给
\[
 w_R(v)\chi_R\le F_R(v)\le\chi_R,\qquad
 A_R\chi_R\le V_R\le W_R\chi_R.
\]
于是 \(Q_D=\sum_vw_R(v)f_D(v)^2\) 满足
\[
 Q_D\ge \chi_RV_R\left(\frac{A_R}{W_R}-2\frac{L_D}{V_R}\right).
 \tag{2}
\]
这里的 Gaussian 剖面界直接针对完整源；有限截断只用于绝对收敛代数，不能把任意截断源当成仍满足该剖面界。

取
\[
 a=e^{-3/2},\quad c=3/4,\quad C_w=(1+\sqrt{2\pi})^3,\quad
 \varepsilon_0=\frac{a^2}{8C_w}.
\]
由 \(W_R\le C_wR^3\)，若 \(L_D\le\varepsilon_0V_R\)，则
\[
 A_D=\{v\in D\cap J_{\lfloor R\rfloor}:f_D(v)\ge a\chi_R/2\}
 \quad\text{满足}\quad |A_D|\ge cR^3.
 \tag{3}
\]
证明逐点收费：盒内每个低势点至少花费 \(a^2\chi_R/2\) 的(1)差额，所以低势点至多 \(R^3/4\)。域可以随机且形状任意，未替换为原始未删图。

## 3. 真实 RI 的容量与二阶矩支付

RI 的 Green 函数采用每条有向最近邻边跳率为一的规约，\(\gamma=g(0)\)。热核 Fourier 估计直接给
\[
 p_s(x,y)\le\frac{\pi^{3/2}}{64s^{3/2}},\qquad
 \sum_{y\in A}g(x,y)\le C_g|A|^{2/3},\qquad C_g=3\pi/16.
\]
由有限 Green 能量变分式，
\[
 \operatorname{cap}_g(A)\ge |A|^{1/3}/C_g.
\]
给定确定整个 \(D\) 的过去信息，令 \(I\) 是独立的新 RI 增量，level为 \(\theta/R\)，\(\theta>0\)。在小损失域上，命中 \(A_D\) 的条件概率至少
\(1-\exp[-\theta c^{1/3}/C_g]>0\)。

更强地，RI 精确二点容量给
\[
 \operatorname{Cov}(1_{\{x\in I\}},1_{\{y\in I\}})
 \le 2(\theta/R)g(x,y)/\gamma^2.
\]
故对
\[
 B_\theta=1+\frac{8C_g}{\theta c^{1/3}}+\frac{2\gamma}{\theta c},
\]
Paley–Zygmund 得到
\[
 \mathbb P\left(
 |I\cap A_D|\ge\frac{\theta cR^2}{4\gamma}\,\middle|\,D
 \right)\ge\frac1{4B_\theta},
 \qquad R\ge\max(1,\theta/\gamma).
 \tag{4}
\]
这保留了 RI 的相关性，没有使用 iid 占据假设。条件必须是独立增量之前的过去，不能替换成同一增量内的适应查询条件。

## 4. 不猜测指数的 \(V_R\) 量级转换

令 \(t=\tanh\beta_c\)。Duminil-Copin–Tassion 的[修改版 Simon 不等式](https://arxiv.org/pdf/1502.03050)（Lemma 2.7）使用明确的 \(\tanh(\beta J)\) 切边系数。若某有限盒的出口系数和小于1，迭代该不等式会得到指数衰减和有限易感性，与原临界不可求和性矛盾。因此每一立方壳层的原相关和至少 \(1/(6t)\)，从而
\[
 \chi_R\ge \frac{a}{12t}R,\qquad R\ge2.
 \tag{5}
\]
这里只证明线性下界，没有声称临界幂律。结合 \(V_R\le C_wR^3\chi_R\)，有
\(R^2\chi_R^2\ge aV_R/(12tC_w)\)。

对 \(v\in A_D\)，取原单点适应源
\[
 z^{(v)}=w_R1_{D\setminus\{v\}},\qquad
 F^{(v)}(x)=\sum_yG_D(x,y)z^{(v)}_y.
\]
在固定顺序下选一个存活邻点 \(b_v\)。当
\[
 R\ge R_0=\max(2,\theta/\gamma,48/a^2)
\]
时，(5)保证该邻点存在，并给
\(F^{(v)}(v)\ge f_D(v)/2\)、
\(F^{(v)}(b_v)\ge t f_D(v)/2\)。
因此在(4)的同一个事件上
\[
 {\cal P}_{\rm fresh}(D,I)
 :=\sum_{v\in I\cap A_D}w_R(v)F^{(v)}(v)F^{(v)}(b_v)
 \ge k_\theta V_R,\qquad
 k_\theta=\frac{\theta c a^4}{768\gamma C_w}>0.
 \tag{6}
\]
这是原方差量级的、真正已支付的条件采样事件，且使用实际 \(D\) 的源势。

## 5. 原 RI 的合法分割与剩余两步

把原 level \(\alpha/R\) 的 Poisson 过程分成两个独立 level \(\theta/R\) 的增量 \(I_1,I_2\)，其中 \(\theta=\alpha/2\)，取 \(D=E\setminus I_1\)。

若第一阶段完整损失大，则 full-loss 单调性和已有 source-removal 费用给
\[
 \frac{\mathbb E d_{\rm final}}{V_R}
 \ge\varepsilon_0\,\mathbb P(L_D>\varepsilon_0V_R)
       -2(1-e^{-\alpha/(\gamma R)}).
\]
若第一阶段损失小，(4)–(6)对 \(I_2\) 有固定正条件概率。这个分支的几何采样已经证明，仍有两项缺口：

1. 二点势乘积不能直接下界真实热协方差，必须控制四点抵消或使用源分离信息。
2. (6)在加入 \(I_2\) 前的图 \(D\) 上计算；必须控制删除 \(I_2\) 过程中图和源的更新，不能假设热响应背景单调。

因此没有把(6)命名为第48批的正首达证书，也没有宣布原宏观响应、非高斯性或完整共形场极限。完整审阅、来源、适用范围和实际接收见[来源索引](../input/batch51-source.json)与[scope](../msg/review-batch51-scope.md)。
