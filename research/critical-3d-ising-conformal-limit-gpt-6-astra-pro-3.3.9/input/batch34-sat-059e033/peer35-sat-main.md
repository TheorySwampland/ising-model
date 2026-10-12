# SAT-author-v1：原完整张量的一坐标实际观测传递及其迭代缺口

主要作者：/root/advance_matrix_marks。Unit：Ising 3.3.5。日期：2026-10-12 UTC。

**状态：完整手工解析作者候选，0 张完整独审票、0 张采用票。** 本稿支付从原零场状态出发、只开启一个观测时钟时的原 moving fourth tensor；张量仍使用全部原 q 坐标、全部原 source 和原初始 Gram 双和。它不是把 q 截成单点后的标量张量，也不是同步开启所有原观测时钟的上界。

定理给出全部有限时间上的
\[
\mathcal R_i(t)\le
1+3t^2\left[q_i+
3\|Ae_i\|_2\,
\frac{\|a_{\cdot\cdot i}\|_{\rm HS}}{\|a\|_{\rm HS}}\right]^2
\le1+48\rho^2t^2.
\tag{SAT1}
\]
这里 \(\|Ae_i\|_2\) 是该列的通常欧氏范数。原 \(\rho\le1\) 时得到 \(1+48t^2\)。证明不借任意图全标记坐标曲率，也不借 \(\kappa_6/\kappa_8\) 的零时刻切片余项。

本稿还写出一般背景下一步真实 Bayes 更新的精确四次式。其线性系数为当前五阶累积量；该系数的平方在实际平均中留下正费用，说明 SAT1 不能逐坐标重启而被当作原同步时钟结论。原实际全预算及原三维共形全标度目标保持 **OPEN**。

## 1. 完整原接口与辅助时钟

取有限 loopless ferromagnet、有限 \(J_e\ge0\)、原零场 free Ising law。保留
\[
X=\sum_{x\in\Lambda}w_x\sigma_x,\quad w_x\ge0,\qquad
G_{xy}=E_0\sigma_x\sigma_y,\quad F=Gw,\quad V=E_0X^2.
\]
原 observation set 是 \(I=\{j:q_j>0\}\)，置 \(s_j=\sqrt{q_j}\sigma_j\)、
\[
A=\operatorname{Cov}_0(s),\qquad \rho=\|A\|_{\rm op}.
\]
原应用的 \(qF\le w\) 及显式全 \(I\) 谱帽 \(\rho\le1\) 保持不变；本稿的单轴估计本身只需要非负 source、原零场删除比较和该实际 \(A\) 的范数。特别不从 source-free observed blocks 上的适配式推断整个 \(I\) 的谱帽。

定义所有有序、允许重合的观察标签张量
\[
a_{kj\ell}=-\kappa_{4,0}(X,s_k,s_j,s_\ell)\ge0,\qquad
T_0=\|a\|_{\rm HS}^2,\qquad J=\frac{T_0}{6V}.
\tag{SAT2}
\]
只在 \(T_0>0\) 时形成比值；无活跃根时原张量恒为零。所有 source 顶点仍参与 X，未把它限制到 I。

以 \(f_k=\sqrt{q_k}F_k>0\) 的原活跃根为索引。采用 RP 的完整 source-plus-vacuum union root law \(Q_k\)：原 source 渠道权重恰为 \(w_xG_{xk}/F_k\)，重复 \(x=k\) 时 parity source 虽抵消，物理根仍在组件内。具体地，\(W_{xk}(C)\) 对诱导图 C 内的两份原 current 求和，sources 为 \((\{x\}\triangle\{k\},\varnothing)\)，完整 union 连通覆盖 C，包含两个标记端点，每份权重为 \(\prod_eJ_e^{n_e}/n_e!\)。故
\[
Q_k(C)=\frac{\sum_xw_xW_{xk}(C)}{F_k}
\left[\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)}\right]^2.
\]
这里 \(Z_U(h)=2^{-|U|}\sum_{\sigma_U}\exp(\sum_{e\subset U}J_e\sigma_e+\sum_{j\in U}h_j\sigma_j)\)、\(Z_\varnothing=1\)。用原规范化分区的比值
\[
R_C(h)=\frac{Z_{\Lambda\setminus C}(h)/Z_{\Lambda\setminus C}(0)}
                 {Z_\Lambda(h)/Z_\Lambda(0)}.
\]
删域均值和协方差在 C 上零延拓。记
\[
A_C=\widetilde{\operatorname{Cov}}_{0,\Lambda\setminus C}(s),\quad
B_C=A-A_C,\quad g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS}.
\]
原零场比较给 \(0\le B_C\le A\) 逐项；不声称 B_C 为 PSD。原 RP 恒等式是
\[
a_{kj\ell}=2f_kE_{Q_k}(B_C)_{j\ell},\quad
\Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
\tag{SAT3}
\]
所有原根、对角与非对角次序保留，\(g_k\ge q_k^2>0\)。在任意场，记 \(m=E_hs\)、\(\mathsf C(h)=\operatorname{Cov}_h(s)\)，带 C 的对应量取原删域并零延拓；若
\[
d_C=m-m_C,\qquad
H_C(h)=\mathsf C(h)-\mathsf C_C(h)-2d_Cd_C^T,
\]
则原 moving tensor 为
\[
-\kappa_{4,h}(X,s_k,s_j,s_\ell)
=2f_kE_{Q_k}[R_C(h)^2(H_C(h))_{j\ell}].
\tag{SAT4}
\]
其期望始终在平方里面。

引入辅助多时钟 \(\boldsymbol\tau\)，记录
\[
Y_j=\sqrt{\tau_jq_j}\sigma_j+Z_j,\qquad
h_j=\tau_jq_j\sigma_j+\sqrt{\tau_jq_j}Z_j.
\]
这只是用于定位原同一噪声实验的坐标轴：原 q、X、\(a,T_0,\Pi_0\) 都不随时钟改变。同步原目标是 \(\tau_j=t\) 对所有 j；本稿定理取 \(\tau_i=t,\tau_{j\ne i}=0\)，记实际 law 为 \(P^{(i)}_t\)。零时钟坐标仍可以保留为同一空间上的纯 Gaussian noise。

置
\[
\mathcal R_i(t)
=\frac{E_{P^{(i)}_t}\|\kappa_{4,h}(X,s,s,s)\|_{\rm HS}^2}{T_0}.
\tag{SAT5}
\]
这是使用全部原 q 标签的 actual tensor 比值，等于同一 V 下的 \(\mathcal Q^{(i)}_4(t)/J\)。

## 2. 一坐标场下的精确 moving Hessian

先取 \(q_i>0\)。对任意实 \(h_i\)，其余物理场为零，令
\[
\tau=\tanh h_i,\quad u=\tau^2,\quad
v=\frac{Ae_i}{\sqrt{q_i}},\quad
v_C=\frac{A_Ce_i}{\sqrt{q_i}},\quad
b_C=v-v_C=\frac{B_Ce_i}{\sqrt{q_i}},\quad
\chi_C=\mathbf1_{\{i\in C\}}.
\tag{SAT6}
\]
这里 \(0\le b_C\le v\) 逐项；\(\chi_C=1\) 时 \(v_C=0,b_C=v\)。

零场翻转对称性使全模型中每个偶二次矩的单点场倾斜保持原值，每个奇一次矩乘 \(\tau\)。在删域中，若 i 被删除则场消失、\(v_C=0\)；否则同样计算。因此严格有
\[
m=\tau v,\quad m_C=\tau v_C,\qquad
\mathsf C(h_i)=A-u vv^T,\quad
\mathsf C_C(h_i)=A_C-u v_Cv_C^T.
\tag{SAT7}
\]
这些是有限场恒等式，不是 \(h_i=0\) 的 Taylor 展开。原分区比也精确为
\[
R_C(h_i)^2=1-u\chi_C.
\tag{SAT8}
\]
定义逐项非负的对称矩阵
\[
K_{C,i}=v b_C^T+b_Cv^T+b_Cb_C^T.
\tag{SAT9}
\]
由 \(v_C=v-b_C\)，保留原 mean-square 项后得到
\[
\boxed{H_C(h_i)=B_C-uK_{C,i}.}
\tag{SAT10}
\]
尤其 \(\chi_C=1\) 时 \(K_{C,i}=3vv^T\)。这里没有把 moving covariance 差换成初始 \(B_C\)。

## 3. 原共同分母与精确张量四次式

记 \(\gamma=tq_i\)，在原全 \(\mathbb R^I\) 输出空间用标准 Gaussian density \(\varphi_I\)。单轴原实际密度和被删信号密度为
\[
p=\varphi_I e^{-\gamma/2}\cosh(\sqrt\gamma\,y_i),\qquad
p_C^0=\begin{cases}\varphi_I,&\chi_C=1,\\p,&\chi_C=0.\end{cases}
\]
删域在未删除 i 时的单点边缘仍是 fair spin，故第二个式子不要求其余先验相关函数相同。精确共同密度抵消是
\[
e^{-\gamma(\chi_C+\chi_D)}
\frac{(p_C^0)^2(p_D^0)^2}{p^3}
=p(1-u)^{\chi_C+\chi_D}.
\tag{SAT11}
\]
使用的是同一个随机 u，两个组件没有各取一次独立观测。这里只把原多时钟质量 \(\sum_j\tau_jq_j1_{\{j\in C\}}\) 取在 i 轴上，未把原满时钟的 \(\sum_jq_j1_{\{j\in C\}}\) 偷换成另一种组件质量。

于是原 RP5 核在轴上恰为
\[
\Psi^{(i)}_{k,C,D}(t)
=\frac1{g_k(C,D)}E_{P_t^{(i)}}\!
\left[(1-u)^{\chi_C+\chi_D}
 \langle B_C-uK_{C,i},B_D-uK_{D,i}\rangle_{\rm HS}\right],
\]
\[
\mathcal R_i(t)=E_{\Pi_0}\Psi^{(i)}_{k,C,D}(t).
\tag{SAT12}
\]
原 pair normalizer 是 \(E(1-u)^{\chi_C+\chi_D}\)，保留在式内。其在这个轴上不超过 1，但仅此质量事实不支付 moving tensor；后面的矩阵估计才完成该步。

定义全部原有序标签上的确定性张量
\[
T^{(i)}_{kj\ell}
=2f_kE_{Q_k}[\chi_C(B_C)_{j\ell}+(K_{C,i})_{j\ell}],\qquad
S^{(i)}_{kj\ell}
=2f_kE_{Q_k}[\chi_C(K_{C,i})_{j\ell}].
\tag{SAT13}
\]
无活跃 root 的对应条目按原 raw 零渠道取零。先做原组件均值，再用 SAT8–10，得到
\[
\boxed{\mathfrak a(h_i):=-\kappa_{4,h_i}(X,s,s,s)
=a-uT^{(i)}+u^2S^{(i)}.}
\tag{SAT14}
\]
对每个原标签条目，
\[
T^{(i)}-S^{(i)}
=2f_kE_{Q_k}[\chi_CB_C+(1-\chi_C)K_{C,i}]\ge0,
\]
所以
\[
\boxed{0\le S^{(i)}\le T^{(i)}\quad\hbox{逐项}.}
\tag{SAT15}
\]
这一步来自完整原 Q 的正权、初始删除矩阵和 rank 项，不使用某个 mark 的一般场曲率，也不使用 GHS 或未审的六/八阶切片估计。

令 \(D(u)=u(T^{(i)}-uS^{(i)})\)。因 \(0\le u\le1\)，有 \(0\le D(u)\le uT^{(i)}\)。注意 \(\mathfrak a(h_i)\) 可以出现负条目；只利用 \(a,D(u)\) 的逐项非负性：
\[
\begin{split}
\|\mathfrak a(h_i)\|_{\rm HS}^2
&=T_0-2\langle a,D(u)\rangle+\|D(u)\|_{\rm HS}^2\\
&\le T_0+u^2\|T^{(i)}\|_{\rm HS}^2.
\end{split}
\tag{SAT16}
\]
没有把 \(E_{Q_k}\) 内的平方改成组件二阶矩，也没有逐个 pair 使用矩阵 PSD 比较。

## 4. 完整 HS 范数的四项支付

令 \(a_{\cdot\cdot i}=(a_{kji})_{k,j\in I}\)。它是整个原三观察标签张量的一个切片，所以
\[
\|a_{\cdot\cdot i}\|_{\rm HS}\le\|a\|_{\rm HS},\qquad
\sum_i\|a_{\cdot\cdot i}\|_{\rm HS}^2=T_0.
\]
SAT13 中的 \(\chi_CB_C\) 项逐项不超过 a，因此其完整 HS 范数不超过 \(\|a\|_{\rm HS}\)。

对 SAT9 的第一个 rank 项，原均值给
\[
2f_k E_{Q_k}[v_j(b_C)_\ell]
=\frac{v_j}{\sqrt{q_i}}a_{k\ell i}.
\]
它在所有 \(k,j,\ell\) 上的 HS 范数恰为
\[
\frac{\|v\|_2}{\sqrt{q_i}}\|a_{\cdot\cdot i}\|_{\rm HS}
=\frac{\|Ae_i\|_2}{q_i}\|a_{\cdot\cdot i}\|_{\rm HS}.
\]
第二个 rank 项相同。第三个项虽然保留原组件二阶因子，但有逐项比较
\[
2f_k E_{Q_k}[(b_C)_j(b_C)_\ell]
\le 2f_k v_jE_{Q_k}(b_C)_\ell
=\frac{v_j}{\sqrt{q_i}}a_{k\ell i}.
\tag{SAT17}
\]
理由是原 \(0\le b_C\le v\)，不是 Jensen。先保留原根均值作该比较，然后才取完整范数。因此
\[
\boxed{\|T^{(i)}\|_{\rm HS}
\le \|a\|_{\rm HS}
 +3\frac{\|Ae_i\|_2}{q_i}\|a_{\cdot\cdot i}\|_{\rm HS}.}
\tag{SAT18}
\]
它保留了全部原 roots 与观察标签。没有 \(\sum_jq_j\)、观察数或脱离原 Gram 的 \(E\|B_C\|^2\) 费用。

## 5. Fair 实际单坐标 law 的全时间支付

原零场下 \(\sigma_i\) 是 fair spin，不管图上其余相关性如何。在该轴上
\[
h_i=\gamma\sigma_i+\sqrt\gamma Z,\qquad
u=\tanh^2h_i,\qquad \gamma=tq_i.
\tag{SAT19}
\]
用 \(p_1(\gamma)=Eu,p_2(\gamma)=Eu^2\)。以下重写所需短证明，已有 ALB26–32 的标量支付保留原作者归属。

记 \(E_+\) 为 \(H=\gamma+\sqrt\gamma Z\) 下期望。Bayes 恒等式给
\[
E_+[\tau\psi(\tau^2)]=E_+[\tau^2\psi(\tau^2)],\qquad \tau=\tanh H.
\]
对有界光滑 f，Gaussian 分部积分给
\[
\frac d{d\gamma}E_+f(H)=E_+f'(H)+\tfrac12E_+f''(H).
\]
取 \(f=\tanh^2H,\tanh^4H\)，得到
\[
p_1'(\gamma)=E(1-u)^2\le1,\qquad
p_2'(\gamma)=6E[u(1-u)^2]\le6p_1(\gamma).
\]
两者在零时刻为零，故对每个有限 \(\gamma\ge0\)，
\[
p_1(\gamma)\le\gamma,\qquad p_2(\gamma)\le3\gamma^2.
\tag{SAT20}
\]
这由微分不等式在全区间积分而来，不要求任何时间 Taylor 级数收敛。

令 \(r_i=\|a_{\cdot\cdot i}\|_{\rm HS}/\|a\|_{\rm HS}\)。SAT16、18、20 证明
\[
\boxed{\mathcal R_i(t)
\le1+3t^2(q_i+3\|Ae_i\|_2r_i)^2.}
\tag{SAT21}
\]
因为 \(A\succeq0,A_{ii}=q_i\)，
\[
q_i\le\rho,\qquad \|Ae_i\|_2\le\rho,\qquad
\|Ae_i\|_2^2=(A^2)_{ii}\le\rho q_i,
\]
可另保留
\[
\mathcal R_i(t)\le1+3t^2(q_i+3\sqrt{\rho q_i}\,r_i)^2
\le1+3t^2(q_i+3\rho)^2
\le1+48\rho^2t^2.
\tag{SAT22}
\]
所有 t 均为有限非负数；没有随图大小缩小的允许时间区间。保留 \(p_2(tq_i)\) 的精确值代替 SAT20 也给另一有效的有限时间界，但不作其最优性声称。

若 \(q_i=0\)，这一时钟根本不改变场，故 \(\mathcal R_i(t)=1\)，不使用任何除以 \(q_i\) 的式子。若 \(q_i>0,F_i=0\)，该正耦合连通块没有正 source 权重，与有 source 的块独立，原 source 张量不受该观察影响，同样有 \(\mathcal R_i(t)=1\)。这条独立性说明不改变全 \(I\) 谱帽的定义。

## 6. 一般背景下一步真实 Bayes 传递

现固定任意有限背景场 \(h^0\)，仍是原同一 Ising 模型及同一个 X、q；它可以是先前实际记录给出的 posterior。设
\[
\mu=E_{h^0}\sigma_i\in(-1,1).
\]
再观察同一 \(\sigma_i\) 的一个强度 \(\gamma\) 的独立 Gaussian 增量。新后验均值为 \(\mu'\)，定义
\[
x=\frac{\mu'-\mu}{1-\mu^2}.
\]
精确重加权为
\[
\frac{d\mu_{\rm new}}{d\mu_{h^0}}=1+x(\sigma_i-\mu),\qquad
E[x\mid h^0]=0.
\tag{SAT23}
\]
这里只在该条件实验内对新噪声求平均，未把 original source/current law 换成新 Q。

对四个带位置的标签 \(L=(X,s_k,s_j,s_\ell)\)，允许任意重复，令 \(\mathcal P_4\) 是其四个位置的 set partitions。小的辅助 field \(z\) 下，旧 \(m_i(z)-\mu\) 在零点为零，故对
\(\log[1+x(m_i(z)-\mu)]\) 做四次标签导数，得到精确恒等式
\[
\boxed{
\kappa_{4,\rm new}(L)=\kappa_{4,h^0}(L)
+\sum_{\pi\in\mathcal P_4}
(-1)^{|\pi|-1}(|\pi|-1)!\,x^{|\pi|}
\prod_{B\in\pi}\kappa_{h^0}(\sigma_i,L_B).
}
\tag{SAT24}
\]
这是关于 x 的完整四次多项式，不是小增量截断。四标签位置重合时仍保留原 partition multiplicities。

具体记
\[
L_i=\kappa_{5,h^0}(\sigma_i,X,s,s,s),\qquad
\mathcal B_{p,i}
=\sum_{\substack{\pi\in\mathcal P_4\\|\pi|=p}}
\prod_{B\in\pi}\kappa_{h^0}(\sigma_i,L_B),\quad p=2,3,4.
\]
每个式子仍是全原三观察标签张量。于是
\[
\kappa_{4,\rm new}
=\kappa_{4,h^0}+xL_i-x^2\mathcal B_{2,i}
 +2x^3\mathcal B_{3,i}-6x^4\mathcal B_{4,i}.
\tag{SAT25}
\]
\(\mathcal B_2\) 有四个 \(1|3\) 和三个 \(2|2\) 项，\(\mathcal B_3\) 有六个 \(2|1|1\) 项。零场时 \(\mu=0,x=\tanh h_i\)、奇三阶和五阶系数消失；SAT25 与 SAT14 一致。一般背景没有这些消失性质。

原共同分母在这一步也仍可写出。对固定 C，让 \(p_{C,\gamma}^{h^0,0}\) 为旧删域 posterior 的被删信号条件密度，\(p_\gamma^{h^0}\) 为同一旧 full posterior 的实际新输出密度，则
\[
\frac{R_C(h^0+\Delta h)}{R_C(h^0)}
=e^{-\gamma\chi_C/2}
 \frac{p_{C,\gamma}^{h^0,0}}{p_\gamma^{h^0}}.
\]
两个组件同取这一实际输出，原 old factor \(R_C(h^0)^2R_D(h^0)^2\) 保持在外，新的 joint factor 仍是
\[
e^{-\gamma(\chi_C+\chi_D)}
\frac{(p_{C,\gamma}^{h^0,0})^2(p_{D,\gamma}^{h^0,0})^2}
     {(p_\gamma^{h^0})^3}.
\tag{SAT26}
\]
因此 SAT24–25 并未回避 RP5 的共同分母。

## 7. 条件标量矩可付，新的张量系数尚未付

给出一个不依赖旧 bias \(\mu\) 的有限时间标量界，以便准确区分已付 scalar channel 与未付 tensor。令
\[
p_\pm(y)=\varphi(y\mp\sqrt\gamma),\quad
\pi=(1+\mu)/2,\quad p_\mu=\pi p_+ +(1-\pi)p_-.
\]
Bayes 公式直接给
\[
x=\frac{p_+-p_-}{2p_\mu}.
\]
对整数 \(r=1,2,3,4\)，若 \(\pi\ge1/2\)，用 \(p_\mu\ge p_+/2\)；另一半情况交换符号。保留这个实际二值混合密度作积分，可得
\[
E|x|^{2r}\le
\frac12 E_{p_+}\left(1-\frac{p_-}{p_+}\right)^{2r}
=:\mathcal M_r(\gamma).
\]
在 \(p_+\) 下，\(p_-/p_+=\exp(-2\gamma-2\sqrt\gamma Z)\)，所以
\[
\mathcal M_r(\gamma)
=\frac12\sum_{j=0}^{2r}(-1)^j{2r\choose j}
 e^{2j(j-1)\gamma}\ge0.
\tag{SAT27}
\]
该下界操作只用于这一个真实条件二值通道，不是对多坐标原 p 作维数相关的 density floor。由 SAT25 的整个张量多项式和三角不等式，
\[
\begin{split}
(E\|\kappa_{4,\rm new}\|_{\rm HS}^2)^{1/2}
\le{}&\|\kappa_{4,h^0}\|_{\rm HS}
 +\sqrt{\mathcal M_1}\|L_i\|_{\rm HS}
 +\sqrt{\mathcal M_2}\|\mathcal B_{2,i}\|_{\rm HS}\\
&+2\sqrt{\mathcal M_3}\|\mathcal B_{3,i}\|_{\rm HS}
 +6\sqrt{\mathcal M_4}\|\mathcal B_{4,i}\|_{\rm HS}.
\end{split}
\tag{SAT28}
\]
这里的范数在原 component 均值已按 SAT4 完成之后取，未作 RP9 排除的组件 Jensen 替换。所有标量费用仅依赖 \(\gamma\)；一般背景下右侧各张量系数相对原 \(T_0\) 的控制则未由本稿证明。

更直接的 infinitesimal 检查揭示不能迭代 SAT21 的原因。条件二值 posterior mean 是 innovation martingale，
\(d\mu_\gamma=(1-\mu_\gamma^2)dW_\gamma^{\rm inn}\)，不是把原独立 raw noise 当作 innovation。由 SAT23，
也可直接使用原增量 \(\Delta h=\gamma\sigma_i+\sqrt\gamma Z\) 写成
\(x=\tanh(\Delta h)/(1+\mu\tanh(\Delta h))\)。对固定有限背景，分母至少为 \(1-|\mu|>0\)，所以 \(x/\sqrt\gamma\to Z\) 在每个固定有限 \(L^p\) 中成立；这给出下面所需的初始导数，而不需把 raw noise 当作 innovation：
\[
\left.\frac d{d\gamma}E x^2\right|_{0}=1,\qquad
\left.\frac d{d\gamma}E x^r\right|_{0}=0\quad(r\ge3).
\]
因此 SAT25 给出精确初始增量导数
\[
\boxed{
\left.\frac d{d\gamma}E\|\kappa_{4,\rm new}\|_{\rm HS}^2\right|_{0}
=\|L_i\|_{\rm HS}^2
-2\langle\kappa_{4,h^0},\mathcal B_{2,i}\rangle_{\rm HS}.
}
\tag{SAT29}
\]
这与原 posterior cumulant generator 的方向相同，不声称是一个新 generator theorem。尤其 \(E x=0\) 只取消线性 cross term，不取消 \(\|L_i\|^2\) 的条件方差费用。\(\mathcal B_2\) 又含当前三阶张量乘积，不能用零场符号替代。把物理时钟的 \(q_i\) 乘回并对 i 求和时，这些是原同步时钟面对的真实未付项。

## 8. 贡献、读取范围与后续边界

本稿主要作者的新步骤是：原单轴 \(R_C,H_C\) 的精确传递、原 pair 核与 mean-inside-square 的保留、\(0\le S\le T\) 的 current 正结构、三个 rank 项的完整 HS 支付，以及一般背景有限 Bayes 多项式和显式 bias-uniform scalar bound。root 提出的 \(\chi_CB_C\) 项直接以 \(\|a\|\) 支付及保留 \(\rho\) 的常数改进已采用，属于作者侧贡献、0 张独审票。root 提到的 \(\kappa_6/\kappa_8\) 粗切片路线没有作为证明前提。

RP 原稿本轮实际全文读 267 LF；缓存比 canonical 多一个末尾 LF，未改动。MC 原稿实际全文读 408 LF，用来排除重复声称其已有的 mass–curl drift；AC-v2 实际读 350–431 LF，其中 AC21–23 的 moving-Hessian/Bochner 边界仅为定位；ALB 实际读 327–398 LF，其 scalar channel 前例明确保留归属。MCC 本轮读 28–116 LF；恢复 CSH 的 main/source/freeze 分别全文读 434/276/217 LF。这些恢复与定位读取不转成新数学票，CSH 也不是 SAT 的证明前提。没有新读外部论文，没有新执行数学程序或有限模型测试。

同步时钟的 \(\tau_j=t\) 仍未被估计，除非原实验本来就仅有这一个非零观察坐标。SAT21 的完整原 q 张量轴界不能在一个已经偏置的 background 上重置为零场；SAT29 和当前 \(\mathcal B_p\) 正是必须补的接口。本稿没有证明 MC9、一般图固定标记 domination D、原 actual \(\Pi_0\) 同步平均上界、任何新 scaling passage 或原全标度共形极限。

只在新目录 matrix_mark_research/actual_axis_followup 写新稿及其来源/冻结文件。旧 CNH、CSH、THS、RP、MC、AC、ALB 及其他 unit 保持原字节；不读 AGENTS2，不写远端。Python 仅以 uv run 用于身份核对。本稿等待自己的完整独立非作者复审，原目标保持 **OPEN**。

