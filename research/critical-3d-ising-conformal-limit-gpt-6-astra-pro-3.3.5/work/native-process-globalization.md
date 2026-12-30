# 原 native 后验过程的全时间半轴

2026-10-08 UTC。Ising 3.3.5，第十七批。作者：root；peer_survey_b 提出第6节的大时间 Doob 尾拼接并参与作者侧核对，root 补充原线性 MMSE 证明及全半轴 covariance 积分。此稿把已经核准的原质量谱律与 FNC 的两过滤过程估计连接起来；完整非作者复核另存。所有下述极限仍在同一原 SQ 列表的 \(\delta_R\to0\) 假设分支上。原始非高斯共形全标度极限未解决。

## 1. 原实验与新接口

保留 [FNC](fixed-dose-native-collapse.md) 的全部原 law、源和过滤约定：
\[
 w_i=e^{-|i|^2/(2R^2)},\quad X_R=\sum_iw_i\sigma_i,\quad
 V_R=EX_R^2,\quad\lambda_R=E[X_R\sigma_0],\quad q_i=w_i/\lambda_R,
 \quad \widehat X_R=X_R/\sqrt{V_R}.
 \tag{NPG1}
\]
原 odd native 记录 \(U,S\) 独立于新抽取的临界自由自旋及 Gaussian 噪声；观测 hard 值 \(\sigma_S\) 当然与自旋有关。所有 Gaussian 坐标包括 \(S\) 中的坐标均被保留。原 Brownian 观测率为 \(q_i\)，\(\mathcal G_t\) 记 Gaussian filtration，\(\mathcal K_t=\mathcal G_t\vee\sigma(U,\sigma_S)\)。定义
\[
 J_R(t)=E|E[X_R\mid\mathcal K_t]-E[X_R\mid\mathcal G_t]|^2,
 \quad \theta_R=2\delta_R-\delta_R^2.
\]

另取原 sourced-plus-vacuum complete 分量 law \(\mathcal Q_R\)，\(M_R=q(C)\)，并用 [SL](spectral-component-mass-law.md) 的谱指数混合 \(\mathcal E_R=\operatorname{Law}(L_RE)\)。令
\[
 d_R=W_1(\operatorname{Law}_{\mathcal Q_R}(M_R),\mathcal E_R).
 \tag{NPG2}
\]
\(d_R\) 是由原有限尺度的确定 law 决定的数，不是一个观察后选择的随机参数。SL5 给 \(d_R\to0\)，其证明明确使用同 SQ 的原删除均值、GE 尾及 \(J_3\) 输入；不能仅凭 \(\delta_R\to0\) 得出。在每个固定 \(R\)，两个质量一阶矩均不超过一，故 \(d_R\le2\)。

晚到的 3.3.2 第67批 MS 已先在远端发表同一原质量 law 的 \(W_3\) 谱混合定理。SL 是本轮在发现 MS 前完成并独立审查的同结论重构；它不取代 MS 的先发表归属。NPG 使用的输入可以由 SL 或 MS 提供。本稿新增的是下面的原 hard native 整段过程与增长时间连接，而非重新申领质量谱律或既有固定小强度的 native 能量上界。

补充来源核对还发现先发表的 3.3.3 第78批 [AS](https://github.com/TheorySwampland/ising-model/blob/9917587321b201b817b3a1730c841a8afab7d2fd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/all-strength-native-gain-and-mass-resolvent.md)：AS9/AS30 已有全时间的原 native 标量能量小量，AS31 已有 supremum 位于期望外的固定时刻 Lipschitz 增益，AS29 已有 \(\operatorname{mmse}(\widehat X_R\mid\mathcal G_T)\le(1+Tr_R)^{-1}\)。NPG4–5 是其原 Laplace/命中接口的显式 \(W_1\) 重构，第6节 \(K_0/T\) MMSE 是较弱的自含重证，不申领这些为首次结果。新增结论是期望内的全半轴过程、相应完整 posterior law 与无权 covariance 差全积分；它们在本轮全文读取的 AS、MS、ND、DX 及相应独审中未出现，不据此作全仓或全文献新颖性断言。

## 2. 不需要全强度的未阻尼 likelihood 上界

对每个固定 \(R\) 及所有有限 \(t\ge0\)，SL3 给
\[
 \begin{split}
 D_R(t)
 &:=
 \int(1+ts)^{-1}\nu_R(ds)-E_{\mathcal Q_R}e^{-tM_R}\\
 &=\frac{\mathcal A_R(t)}{V_R}
   +E_{\mathcal Q_R}[e^{-tM_R}(\Xi_C(t)-1)]\ge0 .
 \end{split}
 \tag{NPG3}
\]
这仍是原实际完整 Gaussian posterior 与零信号删除的恒等式。两个项分别非负。函数 \(x\mapsto e^{-tx}\) 在 \([0,\infty)\) 上有 Lipschitz 常数 \(t\)，故任意一阶 transport 耦合给
\[
 0\le D_R(t)\le t\,d_R,\qquad t\ge0.
 \tag{NPG4}
\]
这一式逐 \(R\)、逐 \(t\) 成立；不是将小强度解析误差作未经控制的外推。

从同一个完整记录上的 NW16 出发，
\[
 \begin{split}
 J_R(t)/V_R
 &\le E_{S,C}\!\left[
 1_{\{S\cap C\ne\varnothing\}}e^{-tM_R}\Xi_C(t)\right]\\
 &\le P(S\cap C\ne\varnothing)
       +E_{\mathcal Q_R}[e^{-tM_R}(\Xi_C(t)-1)] .
 \end{split}
\]
原命中比较给第一项不超过 \(\theta_R\)，第二项不超过 NPG3，因此
\[
 \boxed{\quad
 J_R(t)/V_R\le\min\{1,\theta_R+t\,d_R\},
 \qquad t\ge0 .
 \quad}
 \tag{NPG5}
\]
保留 \(e^{-tM_R}\) 正是这个连接的要点。无需在任意大 \(t\) 证明 \(E(\Xi_C(t)-1)\) 的同尺度小量，也无需把时间 supremum 移到该未阻尼成本的几何期望里。独立 \(S\) 的命中 indicator 与原 \(C\) likelihood 的剩余项可以丢至一；不额外要求两个误差独立。

每个固定尺度的完整等式与 NW16 在这里用于全部有限 \(t\)。原 \(\sum_i\sqrt{q_i}<\infty\) 支付其 fixed-\(R\) 场及输出可积性；其常数不需要随 \(R,t\) 一致。NPG4 的全强度估计来自 deterministic transport，避免以这些 fixed-scale 常数控制临界极限。

## 3. 任意有限时间的完整 native 过程

定义
\[
 k_R(T)=\min\{1,\theta_R+T d_R\},\quad
 C(T)=15+24T+3T^2,\quad
 \omega_R(T)=C(T)k_R(T).
 \tag{NPG6}
\]
FNC 的过程证明首先在任意有限铁磁实验和任意有限 \(T\) 成立，使用 \(q_iF_i\le b_i\)、真实两过滤漂移、FKG pin 比较和 Doob。小强度限制只在把原 GX/DX 能量预算代入 \(J\) 时出现；不是这些有限时间代数和 martingale 估计的限制。其未估计形式为
\[
 E\sup_{t\le T}|Z_F(t)|^2
 \le \frac{L_F^2}{V_R}
 \left\{3J_R(0)+12J_R(T)+(24+3T)\int_0^TJ_R(t)\,dt\right\}.
 \tag{NPG7}
\]

这里 \(F=\varphi((V_R^{-1/2}\sum_i a_{j,i}\sigma_i)_j)\)，且 \(\varphi\) 各坐标 Lipschitz 常数 \(\ell_j\) 满足
\[
 \sum_j\ell_j|a_{j,i}|\le L_Fw_i.
 \tag{NPG8}
\]
\(Z_F(t)=E[F\mid\mathcal K_t]-E[F\mid\mathcal G_t]\)。有限列表及其极限的确定 envelope 范围与 FNC 一致；不对未规范化目标漏去 \(\sqrt V\)。

用 NPG5 估计 NPG7 的每项，得到
\[
 \boxed{\quad
 E\sup_{0\le t\le T}|Z_F(t)|^2
 \le L_F^2\omega_R(T)
 \quad}
 \tag{NPG9}
\]
对任意固定 \(T<\infty\) 都有 \(\omega_R(T)\to0\)。因此允许的时间区间不再限于 GX/DX 的小强度截断。

同样，设 \(a_i(t),c_i(t)\) 是两个原 posterior 下 \(X_R\) 与 \(\sigma_i\) 的 covariance。真实过滤微分恒等式及 \(0\le E[Z\beta]\le J_R\) 给
\[
 \begin{split}
 \frac1{V_R}\int_0^T E\sum_iq_i(a_i-c_i)^2\,dt
 &\le \frac{J_R(T)-J_R(0)+2\int_0^TJ_R(t)\,dt}{V_R}\\
 &\le (1+2T)\theta_R+(T+T^2)d_R .
 \end{split}
 \tag{NPG10}
\]
不需要增长的 \(e^{2T}\) 因子；这里控制的是原 covariance 差的平方积分，不是任一不同定义的 field-covariance 或 retained deletion 积分。

## 4. 一个真正增长的观测时间窗口

NPG9 并不只适用于先固定的 \(T\)。对任意确定的 \(T_R<\infty\)，只要
\[
 (1+T_R)^2(\theta_R+T_Rd_R)\longrightarrow0,
 \tag{NPG11}
\]
就有 \(\omega_R(T_R)\to0\)，并得到整个 \([0,T_R]\) 的 NPG9 及 NPG10 消失。

这提供一个无须未知显式收敛速率的具体存在性选择。记
\[
 \alpha_R=\theta_R+d_R,\qquad
 T_R=\min\{R,\alpha_R^{-1/4}\},
 \tag{NPG12}
\]
并在 \(\alpha_R=0\) 时取 \(T_R=R\)。在同一假设分支上，\(\alpha_R\to0\)、\(R\to\infty\)，所以 \(T_R\to\infty\)。对 \(\alpha_R\le1\)，
\[
 \begin{split}
 \omega_R(T_R)
 &\le C(1+T_R)^2(\alpha_R+T_R\alpha_R)\\
 &\le C(\alpha_R+\alpha_R^{3/4}
                    +\alpha_R^{1/2}+\alpha_R^{1/4})
 \le C'\alpha_R^{1/4}\longrightarrow0 .
 \end{split}
 \tag{NPG13}
\]
若 \(\alpha_R=0\)，NPG5 给所有有限时间的 \(J_R=0\)，相应过程上界也为零。这个时间表由原 law 预先确定；没有看完 native 几何、spin 或噪声后再免费优化观测时间。

NPG12 不声称任意预先给出的发散时间表都可用，也不提供仅以 \(R\) 的一个已知幂表达的显式窗口。若另有 \(\delta_R\) 或 \(d_R\) 的定量模型估计，则可在 NPG11 中直接代入。

## 5. 整段 posterior law 与每个固定矩

令
\[
 \nu^+_{R,t}=\operatorname{Law}(\widehat X_R\mid\mathcal K_t),
 \qquad
 \nu_{R,t}=\operatorname{Law}(\widehat X_R\mid\mathcal G_t).
\]
原 Wick 界给 \(\widehat X_R\) 的统一 sub-Gaussian 尾。FNC 的 CDF smoothing、裁剪和 Doob 尾估计本身不含依赖于 \(T\) 的额外常数；其时间依赖只通过 Lipschitz 过程上界进入。因此对 \(\omega=\omega_R(T)\in(0,1]\)，直接从 NPG9 得
\[
 \begin{split}
 E\sup_{t\le T}W_1(\nu^+_{R,t},\nu_{R,t})
 &\le C\{\omega\log(e/\omega)\}^{1/4},\\
 E\sup_{t\le T}
 |E[\widehat X_R^k\mid\mathcal K_t]
          -E[\widehat X_R^k\mid\mathcal G_t]|^2
 &\le C_k\omega\log(e/\omega)^{k-1},\\
 E\sup_{t\le T}W_p(\nu^+_{R,t},\nu_{R,t})^p
 &\le C_p\omega^{1/4}\log(e/\omega)^{(2p-1)/4}.
 \end{split}
 \tag{NPG14}
\]
\(k\ge1\) 为固定整数，\(p\ge1\) 为固定实数；常数独立于 \(R,T\)。\(\omega=0\) 按连续极限取零。

为核对这里对增长时间的统一性，smoothing 截断式直接写成
\[
 E\sup_{t\le T}W_1
 \le h+\frac{A\sqrt\omega}{h}
       +4\|(|\widehat X_R|+h-A)_+\|_2 .
\]
四倍尾常数来自两个条件期望 martingale 的 Doob 不等式，对任何有限终时均为相同常数。取 \(A\asymp\sqrt{\log(e/\omega)}\)、\(h\asymp\sqrt A\,\omega^{1/4}\) 即得第一式。裁剪多项式与 \(p\)-次 transport 尾同理，其常数只依固定 \(k,p\)。未把原平均尾写成逐个 posterior 尾。

取 NPG12 的增长时间表，NPG14 所有左侧均趋零。固定有限个 signed Gaussian-envelope 探针的联合 posterior 和 FNC28 的可数紧化坐标 law 也由同一有限网证明收敛：只把 FNC29 中的 \(C_T\kappa_R(T)\) 换成 \(\omega_R(T_R)\)。对于可数版本，先固定网及坐标截断，再取 \(R\)，随后去截断；不作增长维数的无条件声明。

每个 \(R\) 的 \(T_R\) 有限，故 FNC 已支付的有理时间网及连续 \(\ell^1\) 场版本先定义完整过程，再取上述尺度极限即可。没有把一个仅固定 \(T\) 的收敛陈述直接代入 \(T_R\)；这里使用的是每个 \(R,T\) 共同成立且常数完全显示的 NPG5–NPG14。

## 6. 大时间尾把增长窗口升级到整个半轴

### 原模型的统一 MMSE 尾

写完整 Brownian 观测为
\[
 Y_i(t)=\sqrt{q_i}\sigma_i t+B_i(t).
\]
对 \(T>0\)，真正可测的线性估计
\[
 \mathfrak x_T=\frac1{T\sqrt{V_R}}
                    \sum_i\frac{w_i}{\sqrt{q_i}}Y_i(T)
\]
满足
\[
 E|\mathfrak x_T-\widehat X_R|^2
 =\frac1{TV_R}\sum_i\frac{w_i^2}{q_i}
 =\frac{\lambda_R\sum_iw_i}{TV_R}
 =\frac1{r_RT}\le\frac{K_0}{T}.
 \tag{NPG15}
\]
该级数按 \(L^2\) 定义，噪声系数的平方和有限；信号部分按绝对收敛定义。这里 \(K_0=\sup_R r_R^{-1}<\infty\) 只需沿原同 SQ 列表，正是 SL7 已使用的原源规范预算。最优条件期望的 MMSE 不大于 NPG15。等价地也可从线性谱 residual \(\int(1+Ts)^{-1}\nu_R(ds)\) 及逆一阶谱矩得到此界。

对满足 NPG8 的一般 \(F\)，两个函数 \(L_F\widehat X_R+F\) 和 \(L_F\widehat X_R-F\) 都对原自旋逐坐标单调。给定 Gaussian 记录后的原 spin law 是铁磁 Ising 在实际实场的 reweighting，所以 FKG 给
\[
 0\le\operatorname{Cov}
 (L_F\widehat X_R+F,L_F\widehat X_R-F\mid\mathcal G_T)
 =L_F^2\operatorname{Var}(\widehat X_R\mid\mathcal G_T)
      -\operatorname{Var}(F\mid\mathcal G_T).
\]
固定 \(R\) 的无限记录由此前的 finite-window 和 \(\ell^1\) 场 passage 支付。取平均并用 NPG15，
\[
 \operatorname{mmse}_{\mathcal G_T}(F)
 :=E|F-E[F\mid\mathcal G_T]|^2
 \le L_F^2K_0/T.
 \tag{NPG16}
\]
在较大 \(\mathcal K_T\) 中的 MMSE 还不超过此数。这里没有假定非线性 \(F\) 本身有线性预测器；是条件 FKG 方差比较把线性正目标的风险转移给 \(F\)。

### 两个 posterior 的后段 Doob 预算

分别在 \(\mathcal G\) 与 \(\mathcal K\) 各自的 filtration 中令 \(m_t=E[F\mid\mathcal F_t]\)。对任意有限 \(U\ge T\)，\(m_t-m_T\) 是相应 filtration 的 martingale，且
\[
 E\sup_{T\le t\le U}|m_t-m_T|^2
 \le4E|m_U-m_T|^2
 \le4\operatorname{mmse}_{\mathcal F_T}(F).
\]
由 \(F-m_t=(F-m_T)-(m_t-m_T)\) 及 \(L^2\) 三角不等式，
\[
 E\sup_{t\ge T}|F-m_t|^2
 \le9\operatorname{mmse}_{\mathcal F_T}(F),
\]
其中先取有限有理时间网和 \(U\)，再单调放大；不把小 filtration 的 posterior 当作大 filtration 的 martingale。将两条过程分别估计后相减，得到
\[
 \boxed{\quad
 E\sup_{t\ge T}|Z_F(t)|^2
 \le36 L_F^2K_0/T.
 \quad}
 \tag{NPG17}
\]
此不等式不需要假设原缺陷小。原 \(q_i>0\) 还保证 \(Y_i(t)/(\sqrt{q_i}t)\to\sigma_i\) 几乎处处同时对全部可数坐标成立；因此两个 posterior 在各自 filtration 中都以 \(F\) 为终值，\(L^2\) 及有理时间路径解释一致。

### 全半轴 posterior 过程

令
\[
 \eta_R=\theta_R^{1/3}+d_R^{1/4}.
\]
在 \(0<\eta_R\le1\) 时取 \(T=\eta_R^{-1}\ge1\)。前段 NPG9 中 \(C(T)\le42T^2\)，且
\[
 T^2\theta_R\le\theta_R^{1/3},
 \qquad T^3d_R\le d_R^{1/4}.
\]
把前段和 NPG17 的后段相加，得到
\[
 \boxed{\quad
 E\sup_{t\ge0}|Z_F(t)|^2
 \le(42+36K_0)L_F^2
                \bigl(\theta_R^{1/3}+d_R^{1/4}\bigr)
 \longrightarrow0 .
 \quad}
 \tag{NPG18}
\]
当 \(\eta_R=0\) 时，NPG5 和任意有限 \(T\) 的 NPG9 给相同的零结论，再取半轴 supremum。上述预算足以用于全部渐近分支；若需覆盖 \(\eta_R>1\)，原零场 FKG 方差比较与两个 Doob 界另给粗界 \(16L_F^2\)。

NPG14 的证明中把所有有限终时改成全半轴，并以
\[
 \Omega_R=(42+36K_0)
                    (\theta_R^{1/3}+d_R^{1/4})
\]
替换 \(\omega_R(T)\)，对充分大 \(R\) 仍有
\[
 \begin{split}
 E\sup_{t\ge0}W_1(\nu^+_{R,t},\nu_{R,t})
 &\le C\{\Omega_R\log(e/\Omega_R)\}^{1/4}\to0,\\
 E\sup_{t\ge0}
 |E[\widehat X_R^k\mid\mathcal K_t]
       -E[\widehat X_R^k\mid\mathcal G_t]|^2
 &\le C_k\Omega_R\log(e/\Omega_R)^{k-1}\to0,\\
 E\sup_{t\ge0}W_p(\nu^+_{R,t},\nu_{R,t})^p
 &\le C_p\Omega_R^{1/4}
                \log(e/\Omega_R)^{(2p-1)/4}\to0 .
 \end{split}
 \tag{NPG19}
\]
这些 Doob 尾常数对有限终时一致，故单调放大终时合法。固定有限个 signed Gaussian-envelope 探针的联合 law 与已明确紧化的可数坐标 law 同样成立。全过程结论允许任意确定的发散时间表，也控制同一已定义过程在任何可测有限随机时刻的取值；不再需要它们满足 NPG11。后一句只指 \(Z_F(\tau_R)\) 及同一 posterior 过程的取值：若把事后选时本身作为额外信息加入条件化，新的 posterior 需另行分析，不能以过程取值冒充新条件 law。

### 全半轴无权 covariance 差积分

令 \(a_i^F(t),c_i^F(t)\) 是两个真实 posterior 的 \(\operatorname{Cov}(F,\sigma_i)\)。各自过滤 martingale 的 Itô 等距给
\[
 \begin{split}
 \int_T^\infty E\sum_iq_i(a_i^F(t))^2\,dt
 &=\operatorname{mmse}_{\mathcal K_T}(F),\\
 \int_T^\infty E\sum_iq_i(c_i^F(t))^2\,dt
 &=\operatorname{mmse}_{\mathcal G_T}(F).
 \end{split}
\]
先在固定 \(R\)、有限时间完整记录上使用等距，再把上限放大，以非负积分单调收敛和终时 spin 恢复得到等式；仅为上界时甚至不需终值等于 \(F\)。因此
\[
 \int_T^\infty E\sum_iq_i(a_i^F-c_i^F)^2\,dt
 \le4 L_F^2K_0/T.
 \tag{NPG20}
\]
FNC20 的前段则不超过
\[
 L_F^2\{(1+2T)\theta_R+(T+T^2)d_R\}.
\]
当 \(\zeta_R=\sqrt{\theta_R}+d_R^{1/3}\in(0,1]\) 时取 \(T=\zeta_R^{-1}\)，前段至多 \(L_F^2(3\sqrt{\theta_R}+2d_R^{1/3})\)。故
\[
 \boxed{\quad
 \int_0^\infty E\sum_iq_i(a_i^F-c_i^F)^2\,dt
 \le(3+4K_0)L_F^2
                 \bigl(\sqrt{\theta_R}+d_R^{1/3}\bigr)
 \longrightarrow0 .
 \quad}
 \tag{NPG21}
\]
零和情形按任意有限时间的零界处理。取 \(F=\widehat X_R\) 就是原目标 covariance 差的 \(V_R\) 归一化全半轴积分。NPG21 不含指数时间权；FNC15 的 \(e^{2t}\) 加权积分不能无检查地扩为半轴结论。

## 7. 结论与剩余正见证

新结果是原 hard native 的完整 posterior 过程、每个固定矩和允许 envelope 下的联合 posterior law，在整个时间半轴相对于同一 Gaussian 背景消失；同时真实两 posterior 的无权 covariance 差平方积分在整个半轴消失。它们均是“若原缺陷沿同一 SQ 消失，则额外信息也必须消失”的必要条件，仍未提供任何正 native 信息下界。

若在完全相同的原实验中能证明一个满足 NPG8 的 posterior 区别、同一过程在可测有限时刻的取值，或 NPG21 的同一无权积分有固定正下界，就会排除这个假设分支。这里不额外条件化选时规则；不能把 current law、目标 envelope 或实际 sigma-field 换掉。原模型的正下界仍须另证。

本稿不控制增长多项式次数、微观记录 TV、所有 Schwartz 探针或指数加权全时间 covariance 积分。它不证明缺陷消失分支存在，不证明固定纯幂全族唯一性，也不建立特殊共形协变。

证明使用已审的原 NW16、SL3/SL5（晚到 MS 的对应已发表定理）、FNC 中真正普适的两过滤过程界，以及本稿写明的原 MMSE/Doob 尾。没有为这些解析连接重复已有有限图程序；完整非作者解析审查是它的验证步骤。大时间 Doob 拼接最初由 peer_survey_b 提出，不将参与推导者登记为该稿的非作者审查者。
