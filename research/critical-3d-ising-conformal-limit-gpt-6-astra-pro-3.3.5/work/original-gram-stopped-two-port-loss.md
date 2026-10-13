# STPL：原一次 Gram 法下停止前的两端口相互作用损失

Unit **Ising 3.3.5**，自然批次候选 **64**。
本次共同数学作者：**/root** 与 **/root/resume_slp_reception**。
这是共同形成的作者稿，形成与作者预核均增加 **0 张独立审票**。
新的完整非作者审查及本稿的真实作者接收仍待实际完成。

本稿把 MCS 的正长度质量补偿停止窗口与 peer Ising 3.3.9 的 TPL
两端口损失势连接起来。对原始配对记录 \(U\)，停止前保留真正的
\(K_t=R_C(O_t)^2R_D(O_t)^2\)，证明
\[
\mathbb E[K_{t\wedge\sigma_U}\,
 \mathsf e_U(O_{t\wedge\sigma_U})\mid U]
\le\frac t2\sqrt{\eta_U(\eta_U+\rho)}
\le\frac{\sqrt6}{2}\rho t.
\tag{ST1}
\]
原一次 Gram 平均的停止前累计损失因此至多
\(\sqrt6\,\rho T^2/4\)，右侧没有未付的 \(\mathcal L(T)\) 或
\(\mathcal M_1(t)\)。这里控制的对象有明确的配对停止条件。
退出之后的 \(K_t\) 加权损失及完整 signed moving Hessian 仍未支付。
原始三维临界 Ising 非高斯共形标度极限问题仍 **OPEN**。

## 1. 原有限实验与完整一次 Gram 概率

设 \(G_{\mathrm{phys}}=(V,E,J)\) 是有限无自环图，耦合 \(0\le J_e<\infty\)，
采用自由边界、零场 Ising 先验。保留全部物理顶点、原源 \(w\ge0\)
及全部有限观测率 \(q_i\ge0\)。
令 \(G_{ij}=\langle\sigma_i\sigma_j\rangle_0\)、\(F=Gw\)，并假设原适配
\(q_iF_i\le w_i\)。在完整观察集 \(I=\{i:q_i>0\}\) 上设
\[
s_i=\sqrt{q_i}\sigma_i,\quad
A=\operatorname{Cov}_0(s),\quad
0<\rho=\|A\|_{\mathrm{op}}\le1,\quad
O_t=t s+B_t^{\mathrm{raw}}.
\tag{ST2}
\]
这是全部原观察坐标的谱帽；一般情况下它是额外明确假设。
有源块上的适配不能替无源但被观察的独立块补上该谱帽。
第 8 节验证原全正 Gaussian 源满足此完整假设。

以通常完备、右连续的原观察滤过工作。
原实际输出具有创新表示
\[
dO_t=\mathbf m(O_t)\,dt+dW_t,\qquad
\mathbf m(z)=\mathbb E_z s,\qquad
\mathscr L=\tfrac12\Delta+\mathbf m\cdot\nabla.
\tag{ST3}
\]
因为 \(\|s\|^2=\sum_iq_i\) 与自旋状态无关，
后验的场为 \(h_i=\sqrt{q_i}z_i\)，且 \(\mathbf m\) 没有额外时间变量。
所有外部原输出均保留在这个 drift 中。

对任意诱导顶点集 \(S\) 用归一化自旋配分函数
\[
Z_S(h)=2^{-|S|}\sum_{\sigma_S}
 \exp\!\left(\sum_{ij\subset S}J_{ij}\sigma_i\sigma_j+
                   \sum_{i\in S}h_i\sigma_i\right),
\qquad
\zeta_S(z)=Z_S(\sqrt q\,z)/Z_S(0).
\]
对活跃根 \(k\)，即 \(f_k=\sqrt{q_k}F_k>0\)，原组件法是
\[
Q_k(C)=\frac{\sum_x w_xW_{xk}(C)}{F_k}
          \left[\frac{Z_{V\setminus C}(0)}{Z_V(0)}\right]^2.
\tag{ST4}
\]
\(W_{xk}\) 保留原两条整数电流、完整正支撑、正偶数占用和两个物理标记，
奇偶源为 \(x\triangle k\) 与空集。
当 \(x=k\) 时物理根不消失，\(W_{kk}(\{k\})=1\)。
零源通道只取 raw 零权，不定义零分母概率。
这个原法来自 RP/MCS 和 TPL15，不是新构造。

记零延拓的原删除矩阵、组件质量和似然函数为
\[
\begin{gathered}
B_C=A-\widetilde{\operatorname{Cov}}_{V\setminus C,0}(s),
\quad M_C=\sum_{i\in C\cap I}q_i,\quad
R_C(z)=\zeta_{V\setminus C}(z)/\zeta_V(z),\\
g(C,D)=\langle B_C,B_D\rangle_{\mathrm{HS}},\quad
T_0=4\sum_{k:f_k>0}f_k^2
          \|\mathbb E_{Q_k}B_C\|_{\mathrm{HS}}^2,\quad
\beta_k=4f_k^2/T_0,\\
d\Pi_0(k,C,D)=\beta_k g(C,D)\,dQ_k(C)dQ_k(D).
\end{gathered}
\tag{ST5}
\]
两组件都含活跃根，故 \(g(C,D)\ge q_k^2>0\)。
\(B_C\) 对称且逐项非负，不假定半正定。
所有矩阵指标有序并允许重合；完整 \(T_0\) 保留全部对角项。
由展开均值的平方，\(\sum_k\beta_k\mathbb E_{Q_k\otimes Q_k}g=1\)；
因此 \(\Pi_0\) 是概率，而 \(\beta_k\) 自身不必总和为一。
没有活跃根时不形成这些归一化量，只使用对应的 raw 零式。

先按 \(\Pi_0\) 抽初始记录，再独立运行同一个原实际观察实验。
若记录包括原电流端点、整数计数或第 7 节的有序条目，
必须按给定 \((k,C,D)\) 的原条件律扩张，不添加第二个 \(g\) 或新的倾斜。
以下 \(U\) 表示这样的初始记录；给定 \(U\)，未来输出仍有 ST3 的原法。
所有区域和势的选择都在观察任何输出之前完成。

在 \(t>0\) 的确定时刻，原实际密度及其配对权严格保持
\[
\begin{split}
p_t(z)&=\varphi_t(z)e^{-tq_\Sigma/2}\zeta_V(z),\\
p_t(z)K_t(z)
&=\varphi_t(z)e^{-tq_\Sigma/2}
 \zeta_{V\setminus C}(z)^2\zeta_{V\setminus D}(z)^2\zeta_V(z)^{-3},
\qquad K_t(z)=R_C(z)^2R_D(z)^2.
\end{split}
\tag{ST6}
\]
这是一份共同实际输出和原 \(p^{-3}\) 因子。
到随机停止时刻时使用路径上的 \(K_{t\wedge\sigma_U}\)，
不能以“把 \(t\) 换成 \(\sigma_U\)”来宣称一个 \(p_{\sigma_U}\) 密度。

## 2. 必须是原物理图上的真实两端口势

固定初始记录 \(U\) 后，选择不同物理端点 \(a,b\) 和区域
\(B\subset V\setminus\{a,b\}\)，要求从 \(B\) 接到外部的每条正物理边
都终止在 \(a\) 或 \(b\)。允许 \(B\) 为空、不连通或有环。
条件必须在原 \(G_{\mathrm{phys}}\) 上成立；仅在已抽电流支撑或删图中成立不够。
也可选择恒零势。

令 \(H\) 保留 \(B,a,b\)、全部原 \(B\) 内边和到端口的边，排除原直接边 \(ab\)。
对四种固定端口值 \((\epsilon,\delta)\) 的严格正权作分解：
\[
\log Z_B(z;\epsilon,\delta)
=c(z)+\ell_a(z)\epsilon+\ell_b(z)\delta
          +\kappa_U(z)\epsilon\delta.
\]
所有原内部观测仍在 \(Z_B\) 中；没有把正率内部当成零场电流消元。
定义
\[
\begin{gathered}
\gamma_U=\langle\sigma_a\sigma_b\rangle_{H,0}\in[0,1),
\quad \kappa_U(0)=\operatorname{arctanh}\gamma_U,\\
\mathsf e_U(z)=\kappa_U(0)-\kappa_U(z),\qquad
c_i=\frac{G^H(i,a)+G^H(i,b)}{1+\gamma_U},\quad
\eta_U=\sum_{i\in B}q_i c_i^2 .
\end{gathered}
\tag{ST7}
\]
这里 \(\gamma_U\) 是端口相关，与 ST5 的 Gram 权 \(g(C,D)\) 不同。

采用已闭合 peer TPL1–12 的核心有限结论：
\[
\begin{gathered}
0\le\mathsf e_U(z)\le\kappa_U(0),\qquad \mathsf e_U(0)=0,\\
0\le\eta_U\le\frac{2\rho}{1+\gamma_U}\le2\rho,\qquad
\|\nabla\mathsf e_U\|^2\le\rho\mathsf e_U,\qquad
\mathscr L\mathsf e_U\le\eta_U/2.
\end{gathered}
\tag{ST8}
\]
这些量在给定 \(U\) 后固定，生成元始终是完整原 ST3。
为明确依赖，下述重述保留 TPL 的实际证明要点。

任意内部实场下有限铁磁关联给 \(\kappa_U(z)\ge0\)。
在同一 \(H\) 上用端场 \(-\ell_a,-\ell_b\) 居中，端点 covariance 为
\(\tanh\kappa_U(z)\)；Ding–Song–Sun Corollary 1.3 给其不超过 \(\gamma_U\)。
所以 \(\kappa_U(z)\le\kappa_U(0)\)。
旧 FC11 只按四权参数化与端场居中方法归属；
一般区域的这一上界使用 TPL 写出的居中加 DSS 比较。
没有 signed-field 倍率单调性结论。

设 \(v_{\epsilon\delta}\) 为原内部 \(s_B\) 在固定两端口和实际内部输出下的均值。
真实物理分离条件保证
\(\mathbf m_B=\sum_{\epsilon,\delta}p_{\epsilon\delta}(z)v_{\epsilon\delta}\)，
其中 \(p_{\epsilon\delta}\) 含全部原外部输出。
有限场序及 DSS Theorem 1.1 给
\[
v_{--}\le v_{\epsilon\delta},\mathbf m_B\le v_{++},\qquad
0\le(v_{++}-v_{--})_i\le2\sqrt{q_i}\,c_i .
\]
令 \(Y=\sigma_a+\sigma_b\)。
原零场 \(H\) 有
\(\operatorname{Var}Y=2(1+\gamma_U)\) 和
\(\operatorname{Cov}(s_B,Y)=(1+\gamma_U)(\sqrt{q_i}c_i)_i\)。
零场 domain comparison 加绝对值二次型把其内部 covariance 范数界在 \(\rho\)；
标量 covariance Cauchy–Schwarz 在单位向量上取上确界给 ST8 的 \(\eta_U\) 界。

同理每个 pin 的 covariance \(C_{\epsilon\delta}\preceq\rho I\)。
四个 Hessian 的原符号给
\(\nabla^2\mathsf e_U=(C_{+-}+C_{-+}-C_{++}-C_{--})/4
\preceq(\rho/2)I\)。
沿 \(-2\nabla\mathsf e_U/\rho\) 的全局 Taylor 上界结合 \(\mathsf e_U\ge0\)
推出梯度自界；不需要势凸。
又由
\(\operatorname{tr}C_{\epsilon\delta}=\sum_{i\in B}q_i-\|v_{\epsilon\delta}\|^2\)，
共同 trace 精确取消，得到
\[
\mathscr L\mathsf e_U
=\frac18\bigl(
\|v_{++}-\mathbf m_B\|^2+\|v_{--}-\mathbf m_B\|^2
-\|v_{+-}-\mathbf m_B\|^2-\|v_{-+}-\mathbf m_B\|^2\bigr)
\le\eta_U/2.
\tag{ST9}
\]
最后一步先舍弃已知带负号的两项，再逐坐标用
\((l-m)^2+(u-m)^2\le(u-l)^2\)（\(l\le m\le u\)）。
这不声称 drift 非负，也没有用总观察质量的一致上界。

DSS 的正式来源是
[arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3)，
只采用其有限任意实背景场均值差和二点 covariance 比较。
两位当前共同作者各自实际读取的准确网页范围在 source 中区分，
不声称重新审完该论文的完整归纳证明。
TPL 的 LSI/熵乘子及含 \(\mathcal L,\mathcal M_1\) 的累计式不是本稿新证明的前提。

## 3. 质量补偿的原配对停止时间

给定 \(U=(k,C,D,\ldots)\)，用原后验和原诱导补图后验定义
\[
d_C=\mathbf m-\widetilde{\mathbf m}_{V\setminus C},\quad
d_D=\mathbf m-\widetilde{\mathbf m}_{V\setminus D},\quad
Y_t=\|d_C(O_t)\|^2+\|d_D(O_t)\|^2,\quad
J(t)=\int_0^tY_s\,ds,\quad m_U=M_C+M_D.
\tag{ST10}
\]
活跃根给 \(m_U\ge2q_k>0\)。
使用 MCS 的 \(p=2\)、零预算首次正时回返：
\[
\sigma_U=\inf\{t>0:J(t)-m_Ut/7\ge0\},
\qquad \theta_U(t)=t\wedge\sigma_U .
\tag{ST11}
\]
这与允许 \(t=0\) 的朴素首次命中不同，后者会等于零。
MCS 已证明在每个固定有限模型、每个原合法配对条件下
\[
0<\sigma_U<\infty\quad\text{a.s.},\qquad
\mathbb E[K_{\theta_U(t)}^2\mid U]\le1
\quad\text{对所有有限 }t\ge0.
\tag{ST12}
\]
选择额外初始端点、计数或条目不改变条件输出法，因此不改变此结论。

所用旧证明的关键点如下。零场 \(d_C(0)=d_D(0)=0\) 且连续，
所以 \(J(t)=o(t)\) a.s.，而 \(m_U>0\)，保证首次正时回返严格为正。
从 \(1/n\) 后的首次命中构成递减停时列，
通常右连续滤过保证其极限为停时。
固定有限信号的后验最终识别观察信号，原补图仍保留其全部可用配置，
故 \(Y_t\to m_U\)、\(J(t)/t\to m_U\)；
\(J(t)-m_Ut/7\) 最终趋向正无穷，保证有限回返。

令 \(h_t=\langle d_C(O_t),d_D(O_t)\rangle\)。似然的精确 \(p=2\) 方程及漂移上界是
\[
\frac{dK_t^2}{K_t^2}
=(-2m_U+6Y_t+16h_t)\,dt-4(d_C+d_D)\cdot dW_t ,
\qquad -2m_U+6Y_t+16h_t\le-2m_U+14Y_t .
\tag{ST13}
\]
这是保留负质量后以交叉 score 内积的 Cauchy 界得到，
并非逐对假设 \(d_C\cdot d_D\ge0\)。
停止前 \(14J(\theta)-2m_U\theta\le0\)；
写 \(\mathcal E^{(2)}\) 为积分核 \(-4(d_C+d_D)\) 的 Doléans 指数，
则随机指数解给
\(K_\theta^2\le\mathcal E^{(2)}_\theta
\exp(14J(\theta)-2m_U\theta)\le\mathcal E^{(2)}_\theta\)。
有限 \(q_\Sigma\) 的 Novikov 合法性使它在每个有限区间是真鞅，
有界条件 optional sampling 给 ST12。\(q_\Sigma\) 只用于每个固定有限模型的合法性，
不进入 ST1 的一致系数。
这段说明引用 MCS 已闭合的正回返、有限性与 \(L^2\) 停止结果，
不把旧证明或旧审票重记为本批新成果。

## 4. 新的条件停止整数矩

固定原初始记录 \(U\)。事实上，本节允许任意条件观察停时 \(\tau\)，
并令 \(\vartheta(t)=t\wedge\tau\)；不需要它独立于观察过程。
只需要 \(U\) 的选择在输出前，且 ST8 对给定 \(U\) 的原生成元成立。
对每个整数 \(n\ge1\)，有
\[
\mathbb E[\mathsf e_U(O_{\vartheta(t)})^n\mid U]
\le\left(\frac t2\right)^n
       \prod_{j=0}^{n-1}(\eta_U+j\rho).
\tag{ST14}
\]
这里空零阶矩定义为 1，\(n=1\) 另含零初值 \(\mathsf e_U(0)=0\)。

**证明。** 固定有限图内 \(0\le\mathsf e_U\le\kappa_U(0)<\infty\)，
梯度由 ST8 有界；因此 \(\mathsf e_U^n\) 的随机积分在每个有限区间
平方可积，停止后条件期望为零。
若选的是零势，结论直接为零。
若原计数记录取无限多值，给定 \(U\) 后仍是上述同一有限图上的某个合法区域；
原图的合法区域与两端口选择只有有限多种。
不存在把非一致有限合法性常数塞进最终系数的问题。

链式法则及 ST8 给
\[
\begin{split}
\mathscr L(\mathsf e_U^n)
&=n\mathsf e_U^{\,n-1}\mathscr L\mathsf e_U
+\tfrac{n(n-1)}2\mathsf e_U^{\,n-2}\|\nabla\mathsf e_U\|^2\\
&\le\frac n2[\eta_U+(n-1)\rho]\mathsf e_U^{\,n-1}.
\end{split}
\tag{ST15}
\]
当 \(n=1\) 时第二项按零处理；不使用在 \(\mathsf e_U=0\) 处的负次幂。
令 \(a_n(t)=\mathbb E[\mathsf e_U(O_{t\wedge\tau})^n\mid U]\)，\(a_0(t)=1\)。
停止 Ito 先给
\[
a_n(t)\le\frac n2[\eta_U+(n-1)\rho]
\int_0^t
 \mathbb E[\mathsf e_U(O_s)^{n-1}\mathbf1_{\{s<\tau\}}\mid U]\,ds.
\]
可用可预测的 \(\mathbf1_{\{s\le\tau\}}\) 写随机积分，
单个边界时刻不影响 \(ds\) 或二次变差积分。
关键是势非负，所以逐路径有
\[
\mathsf e_U(O_s)^{n-1}\mathbf1_{\{s<\tau\}}
\le \mathsf e_U(O_{s\wedge\tau})^{n-1},
\qquad
a_n(t)\le\frac n2[\eta_U+(n-1)\rho]\int_0^t a_{n-1}(s)\,ds.
\tag{ST16}
\]
退出路径上的右侧保留非负停止值。
对 \(n=1\) 该比较就是 \(\mathbf1_{\{s<\tau\}}\le1\)。
由 \(a_0=1\) 归纳，每步积分中的 \(1/n\) 恰抵消 ST16 的 \(n\)，
得到 ST14。整个推导在给定 \(U\) 的原输出法上进行。

特别地，取 \(\tau=\sigma_U\)：
\[
\mathbb E[\mathsf e_U(O_{\theta_U(t)})\mid U]\le\eta_Ut/2,\qquad
\mathbb E[\mathsf e_U(O_{\theta_U(t)})^2\mid U]
\le\eta_U(\eta_U+\rho)t^2/4.
\tag{ST17}
\]
这一步不能从未停止时刻的密度公式中把 \(t\) 换成随机时间来代替。
本节的条件停止 Ito 是实际需要的新桥。

## 5. 原配对 \(L^2\) 与损失矩的连接

在同一个给定 \(U\) 的原路径空间，条件 Cauchy–Schwarz、ST12 和 ST17 给
\[
\begin{split}
\mathbb E[K_{\theta_U(t)}\mathsf e_U(O_{\theta_U(t)})\mid U]
&\le
\mathbb E[K_{\theta_U(t)}^2\mid U]^{1/2}
\mathbb E[\mathsf e_U(O_{\theta_U(t)})^2\mid U]^{1/2}\\
&\le\frac t2\sqrt{\eta_U(\eta_U+\rho)}
\le\frac{\sqrt6}{2}\rho t.
\end{split}
\tag{ST18}
\]
没有假设 \(K\) 与势独立；它们使用完全相同的观察路径和同一配对停止时刻。
最后一步只用 \(0\le\eta_U\le2\rho\)。
这证明 ST1，适用于所有有限 \(t\)，没有 \(\rho t<1\) 的额外限制。

令 \(\widetilde\Pi_0\) 为保留原条件记录的 \(\Pi_0\) 扩张。
它仍是总质量 1 的初始法。定义
\[
\mathcal J_{\mathrm{stop}}(t)
=\mathbb E_{\widetilde\Pi_0}
  \mathbb E[K_{\theta_U(t)}\mathsf e_U(O_{\theta_U(t)})\mid U].
\]
按原非负权积分，保留较细的平方影响版本：
\[
\mathcal J_{\mathrm{stop}}(t)
\le\frac t2\,\mathbb E_{\widetilde\Pi_0}\sqrt{\eta_U(\eta_U+\rho)}
\le\frac{\sqrt6}{2}\rho t.
\tag{ST19}
\]
Tonelli 与确定性时间积分给
\[
\int_0^T\mathcal J_{\mathrm{stop}}(t)\,dt
\le\frac{T^2}{4}\,
 \mathbb E_{\widetilde\Pi_0}\sqrt{\eta_U(\eta_U+\rho)}
\le\frac{\sqrt6}{4}\rho T^2
\quad(0\le T<\infty).
\tag{ST20}
\]
这里没有改变初始配对律，也没有引入与区域数、条目数或图大小成比例的因子。

## 6. 真正的确定时刻停止前部分与共同 \(p^{-3}\)

定义
\[
\mathcal J_{<}(t)=\mathbb E_{\widetilde\Pi_0}
 \mathbb E[K_t\,\mathsf e_U(O_t)\mathbf1_{\{t<\sigma_U\}}\mid U].
\]
非负性给出逐路径比较
\[
K_t\mathsf e_U(O_t)\mathbf1_{\{t<\sigma_U\}}
\le K_{\theta_U(t)}\mathsf e_U(O_{\theta_U(t)}).
\tag{ST21}
\]
因此 ST19–20 同样上界 \(\mathcal J_<\) 及其累计量，
并且
\[
\mathbb E_{\widetilde\Pi_0}\mathbb E
 \int_0^{T\wedge\sigma_U}K_t\mathsf e_U(O_t)\,dt
=\int_0^T\mathcal J_<(t)\,dt
\le\frac{\sqrt6}{4}\rho T^2.
\tag{ST22}
\]
这是真正原似然 \(K_t\) 的停止前费用，不仅是停止终点上的抽象范数。

若希望在确定 \(t>0\) 显示密度，取原条件生存概率
\(S_U(t,z)=\mathbb P(t<\sigma_U\mid O_t=z,U)\in[0,1]\)。
则内层精确等于
\[
\int \varphi_t(z)e^{-tq_\Sigma/2}
 \zeta_{V\setminus C}(z)^2\zeta_{V\setminus D}(z)^2
 \zeta_V(z)^{-3}\,\mathsf e_U(z)S_U(t,z)\,dz.
\tag{ST23}
\]
\(S_U\) 是同一个原过程的条件路径概率，不是更换后的端点分布。
本稿没有求其统一下界，也没有把它删掉后继续使用 ST22。
这个式子保留原共同 \(p^{-3}\)，没有使用所谓的 \(p_{\sigma_U}\) 密度。

## 7. 有序条目势与保持对角的抽样

设对每个 \(k,i,j\) 在输出前指定合法物理两端势 \(\mathsf e_{kij}\) 或零势。
给定原 \((k,C,D)\)，额外预抽有序标签 \((i,j)\)：
\[
\pi(i,j\mid k,C,D)=\frac{B_C(i,j)B_D(i,j)}{g(C,D)}.
\tag{ST24}
\]
逐项非负性及完整有序 Hilbert–Schmidt 求和保证总和为 1。
标签可以重合；这里没有把无序对当有序对，亦没有额外乘除 2。
扩张的 \(U=(k,C,D,i,j)\) 使用原 ST24 条件分布，
所以 \(\widetilde\Pi_0\) 仍只含原来的一次 \(g\) 和完整 \(T_0\)。
停止时间仍由原 \(C,D\) 决定。

由 ST22 得
\[
\begin{split}
&\int_0^T\sum_{k,i,j}\beta_k
\mathbb E_{Q_k\otimes Q_k}\mathbb E_{\mathrm{actual}}
\bigl[
B_C(i,j)B_D(i,j)R_C(O_t)^2R_D(O_t)^2\\
&\hspace{44mm}\cdot\mathsf e_{kij}(O_t)
                  \mathbf1_{\{t<\sigma_{k,C,D}\}}
\bigr]\,dt
\le\frac{\sqrt6}{4}\rho T^2.
\end{split}
\tag{ST25}
\]
固定的共同势、依初始完整记录选择的势及本条目版本各自满足同一费用。
将两个不同 observable 相加不能仍计一次相同上界。

对真实二点 interaction 可令 \(\mathsf e_{kij}=\mathsf e_{ij}\)（\(i\ne j\)），
并定义 \(\mathsf e_{kii}=0\)。
同点的零势仅定义这个 observable，不代表存在一个同点“双端口”区域，
也不删掉原 \(g,T_0,\Pi_0\) 或原张量里的任何对角项。

\(\sigma_{k,C,D}\) 一般同时依赖两组件。
所以本稿的停止或生存平均始终按配对核写；
不能重写成某个共同停止时刻的组件均值平方
\(\|\mathbb E_{Q_k}[\cdots]\|^2\)，
也不能继承这种错误分解所暗示的梯度平方或独立性。
未停止 TPL18 的原条目平方身份仍是旧身份，不延伸为这里的停止分解。

## 8. 原全正 Gaussian 源和真实 posterior 两点相互作用

在任意有限三维临界格点诱导域 \(\Lambda\) 上，保留原
\[
w_R(x)=e^{-|x|^2/(2R^2)},\qquad
\lambda_R=\sum_{x\in\mathbb Z^3}w_R(x)G_{\mathrm{crit}}(0,x),\qquad
q_x=w_R(x)/\lambda_R,\qquad R\ge1\ \text{为任意实数}.
\]
TPL24 所采用的旧 GM5 确定性比较给
\(F_x^\Lambda\le(G_{\mathrm{crit}}*w_R)(x)\le\lambda_R\)。
其原理由是齐次相关的正谱测度与格点 Gaussian 的非负 Fourier 变换：
卷积为正定函数，绝对值不超过零点值；原逐项非负性消去绝对值。
Gaussian 可和且 \(G_{\mathrm{crit}}\le1\) 保证合法性，
原有限自由域再由 domain comparison 比较到无限齐次相关。
这不是有限盒内的平移 Fourier 身份。

于是 \(qF^\Lambda\le w_R\)。
所有保留顶点均 \(w_R,q,F^\Lambda>0\)，
故对完整观察向量 \(f_i=\sqrt{q_i}F_i^\Lambda>0\) 有 \(Af\le f\)；
非负对称矩阵的加权 Schur 界给完整 \(\rho\le1\)。
即使 \(\Lambda\) 不连通，也使用同一个原 \(\lambda_R\)，不重调率。
因此 ST22、ST25 在所有这些原有限模型中给统一常数
\(\sqrt6\,T^2/4\)。

对任意不同 \(i,j\) 取 \(B=V\setminus\{i,j\}\)。
它在原物理图中自动满足两端口条件。
设 \(P_z^{ij}\) 是完整原 posterior 的真实二点边缘，定义
\[
\Theta_{ij}(z)=\frac14\log
\frac{P_z^{ij}(++)P_z^{ij}(--)}
     {P_z^{ij}(+-)P_z^{ij}(-+)},\qquad
\mathsf e_{ij}(z)=\Theta_{ij}(0)-\Theta_{ij}(z).
\tag{ST26}
\]
四权分解给 \(\Theta_{ij}(z)=J_{ij}+\kappa_U(z_B)\)。
端点自身场和所生成的线性场在交叉比中取消，原直接边 \(J_{ij}\) 在差中取消，
而端点输出仍留在原实际法和 drift 中。
全部内部原正率仍保留。
这只是原自旋边缘的一项 interaction 损失，不是电流、孔、Gram 张量
或完整 moving covariance 的投影恒等式。

## 9. 退化、初始和停止边界

若 \(\eta_U=0\)，ST17 与非负性给每个固定停止时刻的势为零 a.s.；
连续性和可数有理时刻进一步给停止过程同时为零。
没有内部观测或 \(B=\varnothing\) 时可直接从四权定义得零势。
缺失某一端口接触、\(\gamma_U=0\) 的情形也保留 TPL 的零势解释。
这些情况下 ST18–25 的左侧为零。

在 \(t=0\) 使用 \(\mathsf e_U(0)=0\)、\(K_0=1\)，全部损失及累计量为零。
没有代入 \(1/t\)、无穷强度或朴素 \(\sigma=0\)。
只有一个物理顶点时不同端点陈述为空，条目 observable 的对角按零定义。

若没有活跃根，则原 raw Gram 张量和本稿 raw 加权损失均为零；
不除以 \(T_0=0\)，也不虚构归一化 \(\Pi_0\) 或活跃根停止时间。
这允许仍有无源的观测块，但它们不自动满足一个未声明的谱帽。
若 \(\rho=0\)，由 \(A_{ii}=q_i\) 得所有率均零，只处于上述 raw 零情形。

ST11 的每个原合法配对均有正且有限的 \(\sigma_U\)，
但没有推出跨体积、尺度或配对的一致确定下界，
也没有推出任意给定确定时刻的生存概率接近 1。
一切累计结论先在固定有限模型的原概率上成立。

## 10. 正确的未停止缺口和原目标

对同一个预先选择的原 observable，未停止量严格分解为
\[
\begin{split}
\mathcal J_{\mathrm{full}}(t)
&=\mathcal J_<(t)+\mathcal J_{\mathrm{exit}}(t),\\
\mathcal J_{\mathrm{exit}}(t)
&=\mathbb E_{\widetilde\Pi_0}
 \mathbb E[K_t\mathsf e_U(O_t)\mathbf1_{\{\sigma_U\le t\}}\mid U]\ge0.
\end{split}
\tag{ST27}
\]
本稿支付第一项；第二项仍 **UNPAID**。
MCS 的停止 \(L^2\) 界控制 \(K_{t\wedge\sigma_U}\)，
不能把退出事件上的 \(K_t\) 替换为 \(K_{\sigma_U}\)。
即使某个未加权退出概率很小，也不能在没有真实加权论证时删掉此项。

两端口损失不控制全部诱导单点场、完整 signed moving Hessian 或原非线性余项。
没有新证明完整 remainder 被 ST22 的正 observable 支配。
原 \(\mathcal L\)、正时间 \(\mathcal M_1\)、一般加权退出尾及所需支配关系仍开放。
不存在无限体积 \(\Pi_0\) 构造或 current/output/volume/mesh 极限交换的新结论。
原 Gaussian 探针不缩小原问题对全体实 Schwartz 测试、固定纯幂规范、
全实 mesh 唯一非高斯极限及完整 conformal/Schwinger/OS/clustering 的要求。

## 11. 来源、真实形成角色与方法

MCS 提供原负质量补偿、\(p=2\) 正有限零预算停止时间和条件停止 \(L^2\)。
Peer Ising 3.3.9 的 TPL 提供真实物理两端口势及 ST8–9 的核心有限证明，
还有原 once-Gram、全正 Gaussian 与真实二点边缘的准确接口。
TPL 原审票 §9.2 的 FC11 来源精度解释、实际作者接收和 root 采用
均保持其原含义。
本稿不采用 TPL 的 LSI14 或含 \(\mathcal L,\mathcal M_1\) 的 20–23
作为停止付款的前提，也不重复其旧票。

Root 提出条件二阶停止矩与 MCS \(p=2\) 的连接、
原配对/有序条目解释及主要边界；本次协作者完成手工整数矩递推、
完整条件 Ito、源绑定和本文形成。
两人均为真正共同数学作者，不能互称本稿独立审者。
旧 MCS、TPL 或 RSC2 的票不转移成 STPL 新票。
后续应由未参与本稿形成者在正式冻结后独审。

全部数学均为手工解析证明；没有数学程序、枚举、CAS、模拟或旧数学测试。
uv Python 只用于文本、JSON、路径、字节、哈希和时刻管理。
其他 unit、冻结 MCS/TPL/RSC2 对象和导航文件均只读，未读 AGENTS2。
精确固定 peer commit、我方实际缓存、必要原节点映射、
本次真实 FULL/partial 读深及闭合 MCS 七件身份由配套 source/freeze 绑定。
不把 peer 原绝对 scratch 路径当成我方实际存在的路径，
不把任何历史作者阅读或根接收伪装成本次亲历，也不预签本稿接收或远端发布。
