# 完整非作者审查：Gaussian 标量源与非消失的实际完整 allocation 恢复

审查者：audit_response。作者：audit_scale。日期：2026-10-08 UTC。

**结论：数学 PASS；归属范围按一并冻结的补记修正后 PASS，无剩余必须修改项。** 本审查绑定 G-v1 与下列 post-freeze scope supplement 两份文件，不单独认可 G-v1 引言和 §10 对共享 Gaussian／giant window 的新颖性措辞。冻结稿 G1–32 的实际有限模型构造成立：可以同时有正第四缺陷趋零、归一 source 的所有固定矩趋于标准 Gaussian，而真实完整 q-only hidden-sign 恢复趋于 \(1/2\)。加入有限模型逐项选择的严格正 source 扰动后，结论仍成立，图本身已连通。

该结论排除了 unrestricted finite-model 的任意 complete-recovery vanishing modulus；它没有排除 deterministic linear-overlap 的比较，也不触及固定最近邻临界 cubic Gaussian 源的专属估计。不同模型的 growing complete core 与大 subdivision couplings 是构造的必要范围，而非在实际临界模型中发现的反例。

我未参与 G1–32 的形成，只在收到完整冻结稿后阅读并开始审查。我参与过既有 MR／AR 上游身份，也审过上一份 finite-replication 稿；这些角色均不构成本新 triangular giant-observer 论证的作者贡献。本次是该新稿的一次完整非作者审查，不重复计算 SF 或旧稿的 review 票。

## 1. 冻结版本、读取与执行边界

| 对象 | bytes / LF / CR | Git blob | SHA-256 |
|---|---:|---|---|
| next22-curie-weiss-giant-recovery.md | 19,906 / 317 / 0 | 4ba545ce332d4774e0698ea3f46196afb2680112 | 77d3c579c3fce6b6bcf31b3203ad02caa35f2da300542c1305232f52e410402a |
| next22-giant-recovery-post-freeze-scope.md | 12,161 / 109 / 0 | 77096583f9dc491cddca41619163ed597c0caaf1 | 0f6009813cf04e98259d2db6b13005869d16ab6dd8d7b42647d368237b38b87c |

实际读完全部主稿、G1–32、Claim and limitation 及 §§1–10；在本审查冻结前另完整读完 post-freeze scope supplement §§1–6。下文逐段重构：原 source-sign law、Hubbard 三角阵列的全矩控制、actual overlap 与四 cells、条件独立 ER、外部定理的随机参数采用、bounded observer 的 source-weighted 误差、固定 N 的物理细分转移、最终严格正源的对角选择。没有修改两份冻结稿。

同行 SF 主文 SF1–21 及其完整 review §§1–12 已在此前为本轮接续准备时逐字阅读。其精确固定 ref 为 08c9a2bfb9d68af4985323a87780c2e4225a1098，原路径如下：

| 来源 | Git blob | SHA-256 |
|---|---|---|
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/subdivision-fk-even-mode-counterexample.md；18,935 B | 1dd4bd7c9ec30095da6f857bcedc54064ed7a26a | eed077f3b57f5179ca4168fd83c587ed360db366698df9d4e64e1ee205f43f6b |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-subdivision-fk-even-mode-counterexample.md；25,483 B | 06d7e062cfb6d544105f38871b00838f8bbbc47c | 0778940132f234e43e1d573d5c443d8867df78afb24c3e893f482ad51617014e |

这两份从 connector 取得的 exact bytes 位于 scratch/batch22-sf-source/，并与作者 next21-source-0.md、next21-source-1.md 一致。此次采用 SF 的有限 path preservation、原条件开边公式和固定 core 的 finite-state convergence；并未借其 fixed-\(\beta\) cumulant 展开来支付本稿的 triangular-\(\beta_N\) Gaussian 极限。

外部原始文献已由我亲自打开固定 [Nachmias–Peres, arXiv:math/0610466v2 PDF](https://arxiv.org/pdf/math/0610466v2)，阅读第一页 Introduction 的设定与 Theorem 2 的最大分量结论，并查看第一页截图确认公式、版本标记与条件。浏览工具的对应文本为第一页 lines 0–60；没有声称全文阅读该论文证明，没有采用第二大分量断言。精确采用范围在 §6 说明。

本次不新增或执行数学程序，不重跑 SF、GA 或 MR／AR checker。没有用有限数值例子支持 growing-model 的渐近结论。实际程序性操作只有原文读取、远端 primary 取得、原字节身份核验和 scratch review 保存。全部 batch21 文件和同行文件保持不动。

## 2. G2–6 的原法则、变分 payoff 和 finer-record 范围

设原 independent-replica 概率为 \(\pi\)。令
\[
 W=\frac{X^2+Y^2}{2C},\qquad C=E_\pi X^2>0.
\]
则 \(E_\pi W=1\)。hidden sign 可由以下真实 joint law 给出：
\[
 P(S=+,d\sigma d\tau)=\frac{(X+Y)^2}{4C}\,d\pi,\qquad
 P(S=-,d\sigma d\tau)=\frac{(X-Y)^2}{4C}\,d\pi.
\]
S 公平；两层 spin 的输出边缘是 \(W\pi\)，其 full-replica regression 为 \(r_{\rm full}=2XY/(X^2+Y^2)\)。在 \(X=Y=0\) 上 W 为零，设 regression 为零不影响任何式子。

令 \(\mu\) 是原 q pushforward；条件期望给 \(m=E_\pi(W\mid q)\)、\(d=E_\pi(XY/C\mid q)\)，因此 q 输出边缘为 \(\nu=m\mu\)，其 posterior 是 \(d/m\)。有限零场 ferromagnet 和非零非负 source 有
\[
 m(q)\ge C^{-1}\sum_xw_x^2>0
\]
（给定 q 的 equal-allocation \(2J\) 域 GKS 保留对角项），故所有有限恢复分母合法。

对任意 bounded q-only observer O，原 \(\pi\) 下
\[
 J(O)=E_\pi(2XY\,O/C-WO^2)
      =2E_\mu(dO)-E_\mu(mO^2).
\]
完成平方给 \(J(O)\le\Theta\)，而 full-replica 空间上的同一完成平方给
\[
 J(O)
 =E_\pi(Wr_{\rm full}^2)
  -E_\pi[W(O-r_{\rm full})^2].
\]
第一项就是 G5 的
\[
 B=E_\pi\frac{2X^2Y^2}{C(X^2+Y^2)}.
\]
条件投影收缩又给 \(\Theta\le B\)。因此 G4、G5、G6 的系数与原法则都正确。

追加 conditional coin kernel 时，必须在给定原两层 spins 后让 coins 与 S 条件独立；本稿使用的 SF kernel 正如此。上式外期望可扩展为原 \(\pi\) 加 coin 的 base law，保持 W 与 \(r_{\rm full}\) 不变。此时 payoff 暂时只下界 finer-record recovery，不能立即下界原 core 的 q-only recovery。主稿在 G26 明确停住，随后 G27–31 改变物理图来完成转移，没有反用 data processing。

## 3. G7–10：三角阵列 Hubbard 控制确实支付所有固定矩

取任意固定 \(\alpha\in(1/3,1/2)\)，\(\epsilon_N=N^{-\alpha}\)、\(\beta_N=1-\epsilon_N\)。从足够大 N 开始，所有 core coupling \(\beta_N/N\) 均正且有限。原 complete-core 权由
\(\sum_{i<j}\beta_N\sigma_i\sigma_j/N
=\beta_N X^2/(2N)-\beta_N/2\)
得到，故书写的 Curie–Weiss scalar law 精确。

向该原法则追加
\(x\mid X\sim N(\beta_NX/N,\beta_N/N)\)。
联合权完成平方后与 \(\exp[-Nx^2/(2\beta_N)+xX]\) 成比例，求和 spin 得给定的 marginal。令
\(z=\sqrt{N\epsilon_N/\beta_N}\,x\)，其 exponent 精确拆成
\[
 -\frac{z^2}{2}
 +N\{\log\cosh(y_N)-y_N^2/2\},\qquad
 y_N=\sqrt{\frac{\beta_N}{N\epsilon_N}}\,z.
\]
这里二次项合并使用 \(1-\beta_N=\epsilon_N\)，没有遗留 \(1/\epsilon_N\) 的大项。

\(\log\cosh y\le y^2/2\) 给 \(R_N(z)\le0\)。对每个固定 z，
\[
 |R_N(z)|=O\!\left(\frac{z^4}{N\epsilon_N^2}\right)\to0,
\]
因为 \(\alpha<1/2\)。所以未归一密度由 \(e^{-z^2/2}\) 支配；normalizer 趋于 \(\sqrt{2\pi}\)，任意固定多项式矩同样由 Gaussian 可积函数支配。这一步给分布收敛和全部固定矩收敛，并自动给稍高阶矩的一致界，不只是二阶近似。

原 conditional Gaussian 构造又精确实现
\[
 z=\sqrt{\beta_N}\,A_N+\sqrt{\epsilon_N}\,Z,\qquad
 A_N=\sqrt{\epsilon_N/N}\,X,
\]
其中 Z 独立于 X。由误差 \(\sqrt{\epsilon_N}Z\to0\) 和 \(\beta_N\to1\)，分布上的 Slutsky 或 characteristic-function 身份给 \(A_N\Rightarrow N(0,1)\)。

矩的论证也独立成立：展开 \(E z^k\)，最高项为 \(\beta_N^{k/2}E A_N^k\)；其余非零项带正整数次 \(\epsilon_N\) 并乘较低阶矩。由低阶到高阶归纳，较低阶矩已有界且趋于 Gaussian 值，所有这些余项趋零，最高系数趋一。因此每个固定矩收敛。没有使用 SF 的不一致 \(O_\beta\) remainder。

于是 \(C_N/(N/\epsilon_N)\to1\)，改用 \(\sqrt{C_N}\) 归一仍给全部 Gaussian 矩。两 replicas 原本独立，故联合分布和任意固定 mixed moments 相应收敛。特别是标准化第四矩趋于 3，\(\delta_N\to0\)；更高偶矩也足够支持后面所需 UI。

有限 N 的正性不是由极限猜测。零场 ferromagnet 的 repeated-label Lebowitz 界给每个 spin 四阶 connected moment 非正，all-equal 项为 \(-2\)。单位非负源对 ordered 四指标求和，至少包含 N 个这样的项，所以
\[
 3C_N^2-EX^4\ge2N>0.
\]
这保留了正亏损，未删除 diagonal labels。

## 4. G11–15：actual overlap 与精确四 cell 分解

exchangeability 给 \(G_{ij}=(C_N-N)/(N(N-1))\)。独立 replicas 后
\[
 EQ^2=\sum_{ij}G_{ij}^2
 =N+\frac{(C_N-N)^2}{N(N-1)}
 =N+O(\epsilon_N^{-2})=O(N).
\]
这是实际 q 的等式，不是 independent coloring 近似。令 \(s_N=\sqrt{N/\epsilon_N}\)，便有
\[
 E(Q/s_N)^2\to0,\qquad
 \epsilon_NN/s_N=\sqrt{N\epsilon_N^3}\to0.
\]
后一式需要 \(\alpha>1/3\)；前面 Hubbard 需要 \(\alpha<1/2\)。两个条件相容。

给定原两层 spins，edge 两端同时在两层相等，当且仅当属于同一个 spin-pair cell。展开 indicator
\(\frac14(1+a\sigma_i)(1+b\tau_i)\)，得到每个 cell 的精确大小
\[
 n_{ab}=(N+aX+bY+abQ)/4.
\]
SF 的 coins 在这些 cell 内独立，概率 \(p_N=1-e^{-4\beta_N/N}\)，其他边闭合。因此在此条件下恰好是四个独立的 ER graphs \(G(n_{ab},p_N)\)。这一步不是条件 q 后 cluster-weight-two FK 的 stochastic lower comparison；使用的是条件于完整两层 spins 后的确切 coin law。

当各 fluctuation 为 \(o(N)\)，Taylor expansion \(p_N=4\beta_N/N+O(N^{-2})\) 给
\[
 n_{ab}p_N-1
 =-\epsilon_N+\beta_N(aX+bY+abQ)/N+O(N^{-1}).
\]
其 remainder 在这些 cells 上一致。q=+ 的两个 cells 有 \(aX+bY=\pm U\)，q=- 的两个为 \(\pm V\)；相同颜色内的共同 Q shift 为 \(\pm Q\)，均可由 \(Q=o_P(s_N)\) 吸收。故 sign-majority 与 sign-minority cells 的超／次临界判断成立，虽然 observer 实际并不观察 cell 内的单层 sign。

## 5. G18–21：远离零振幅后的尺度计算和 minority 上界

固定 \(\eta>0\)、有限 K，限制到 \(\eta\le|U|/s_N,|V|/s_N\le K\)，同时取确定性 \(\zeta_N\downarrow0\)，满足 \(P(|Q|>\zeta_Ns_N)\to0\) 并吸收 \(\epsilon_NN/s_N+1/s_N\)。这样的慢趋零序列由已证 \(Q/s_N\to0\) 和 deterministic error 趋零直接得到。

在此范围，\(X,Y=O_{\eta,K}(s_N)=o(N)\)、\(n_{ab}\sim N/4\)。G15 的扰动相对 \(|U|/N\) 或 \(|V|/N\) 为 \(o(1)\)，一致于固定 \(\eta,K\)。majority cell 因此有
\[
 \gamma=np_N-1\sim|U|/N\quad\hbox{或}\quad|V|/N,
\]
且
\[
 \gamma\asymp s_N/N\to0,\qquad
 n\gamma^3\asymp\frac1{\sqrt{N\epsilon_N^3}}\to\infty.
\]
这里 factor \(n\sim N/4\) 不改变 diverging quantity，稍后 giant 系数中却必须保留。

minority cell 用 \(\gamma_-=1-np_N>0\)，有同样数量级。exploration 每步新邻居数可被独立 \(\operatorname{Bin}(n,p_N)\) offspring 支配，均值 \(1-\gamma_-\)。branching total progeny 的均值 \(1/\gamma_-\) 给
\[
 E\sum_C|C|^2=\sum_vE|C(v)|\le n/\gamma_-.
\]
因此最大分量的平方也受该和控制；Markov 对任何固定 \(a>0\) 给
\[
 P(L_{\rm min}>as_N\mid\sigma,\tau)
 \le \frac{n}{a^2\gamma_-s_N^2}
 =O_{\eta,K,a}\!\left(\sqrt{N\epsilon_N^3}\right)\to0.
\]
这一 elementary 上界已足够；不需要外部第二大分量定理、subcritical sharp asymptotics 或整个 FK susceptibility 的一致结论。

## 6. primary Theorem 2 与随机参数的合法采用

亲自核对固定 [arXiv:math/0610466v2, Theorem 2](https://arxiv.org/pdf/math/0610466v2) 的首个结论：ER 参数写为 \(p(n)=(1+\varepsilon(n))/n\)，在 \(\varepsilon(n)\to0\)、\(\varepsilon(n)n^{1/3}\to\infty\) 的设定下，最大分量大小与 \(2n\varepsilon(n)\) 的比趋于一（概率意义）。其条件正等价于 G20 的正 \(\gamma\to0\)、\(n\gamma^3\to\infty\)。没有另加 fixed-\(\gamma\)、monotonicity 或固定速度条件。

应用到随机 cell 参数不能只写“条件后即用定理”。本稿给出的 deterministic violating-sequence 论证足够，我重构如下。若在 admissible cell sizes 上某个固定相对误差的 conditional ER probability 的上确界不趋零，就可选出 deterministic \(N_j,n_j\) 使该误差概率保持正。因为 \(n_j\sim N_j/4\to\infty\)，抽取严格增长的 \(n_j\)；其 \(\gamma_j=n_jp_{N_j}-1\) 满足定理两条件。若需定义于所有整数 n，可在余下 n 上填入任意满足这两条件的正序列。Theorem 2 沿 \(n_j\) 的结论矛盾。由此得到本稿所需的 uniform error probability，而非未证定量速率。

所以 majority giant 是 \(2n\gamma(1+o_P(1))\)。保留 \(n\sim N/4\) 和 \(\gamma\sim|U|/N\)，得
\[
 2n\gamma=|U|/2+o(s_N)
\]
（另一颜色用 V）。与 minority bound 合并，观察到的同色最大分量就是该量到 \(o_P(s_N)\) 精度。

最後解除 G18：已证 \((U/s_N,V/s_N)\Rightarrow(Z_1+Z_2,Z_1-Z_2)\)，极限在坐标零处无原子且尾概率可控。先取 N 极限，再 \(\eta\downarrow0,K\uparrow\infty\)，discarded probability 趋零。由此 G17 是无附加条件的概率收敛，未在随 N 的稀有事件上得出全局结论。

我只采用该 primary 的这一个最大分量定理；没有新审其证明，亦未把其第二大分量断言放入本构造。

## 7. G22–26：bounded q/FK observer、\(\nu\) 权及 Gaussian ceiling

O 只用可见的 q 色和 \(\Omega\) 的 connected components：
\[
 O_N=(L_+^2-L_-^2)/(L_+^2+L_-^2),
\]
零分母时置零。它不需识别哪一 cell 的 \(\sigma\) 为正，也不观察 X、Y。allocation 全翻转交换两色，所以 O 为 allocation-odd；必有 \(|O|\le1\)。

G17 给 \((L_+/s_N,L_-/s_N)\) 距离 \((|U|/(2s_N),|V|/(2s_N))\) 趋零。对应函数在非原点连续；原点的极限概率为零。故 Slutsky／连续映射的差值版本给
\[
 O_N-\frac{U^2-V^2}{U^2+V^2}
 =O_N-\frac{2XY}{X^2+Y^2}\to0
\]
于原 spin/coin 概率。必要的原点邻域可以先剔除再让其极限概率趋零，不要求在全平面有一致 Lipschitz 常数。

恢复 payoff 不是在原概率下普通 \(L^2\)，而是带原 source density W 的 \(L^2\)。主稿正确单独支付这一点。由全矩 Gaussian 控制，
\[
 E W_N^2
 =\frac12\left(\frac{EX^4}{C_N^2}+1\right)\to2.
\]
若 \(D_N=(O_N-r_{\rm full})^2\)，则 \(0\le D_N\le4\)、\(D_N\to0\) 于概率。固定 \(\rho>0\) 后分开 \(\{D_N\le\rho\}\) 与其余，得到
\[
 E(W_ND_N)\le \rho EW_N
       +4(EW_N^2)^{1/2}P(D_N>\rho)^{1/2}.
\]
先 N 后 \(\rho\downarrow0\)，正是 G24。没有省略 \(\nu\) 的权，也没有假定 rare observation 的 unweighted error 自动控制 source-weighted error。

full-replica ceiling 写作标准化变量的函数
\[
 F(z,z')=\frac{2z^2z'^2}{z^2+z'^2},\quad F(0,0)=0.
\]
它连续且 \(0\le F\le(z^2+z'^2)/2\)。后者有一致二阶矩界，所以 F uniformly integrable，joint Gaussian limit 给期望极限。Gaussian polar coordinates 中 \(E R^2=2\)、uniform angle 的 \(E(\cos^2\theta\sin^2\theta)=1/8\)，故 \(E F=1/2\)。

因此 \(J_N(O_N)=B_N-E(W_ND_N)\to1/2\)。这是逐渐达到 full-replica ceiling 的 finer-record payoff；到此尚未证明原 core q 本身能做到，主稿明确保留了这一区别。

## 8. G27–31：每个有限 N 后细分，把观察变成实际 q-only

对每个已经固定的有限 N，SF 路径取 \(\tanh J_{N,L}=u_N^{1/L}\)、\(u_N=\tanh(\beta_N/N)\in(0,1)\)。每个有限 L 都有有限正 coupling。私有 path interiors 的 spin 求和给原 endpoint 参数 \(u_N\)，所以整个 core-spin 边缘精确保留；cycle 不造成额外项。两 independent replicas 分别如此，source 仍在 core，所以所有 source moments、\(C_N,\delta_N\)、full ceiling \(B_N\) 都精确保留。

实际完整 allocation \(q^{(L)}\) 决定所有 core paths 是否常色，故 \(\Omega_L\) 是 q-only 的确定性函数。SF 的 exact conditional probability
\[
 \frac{2(a_L+ru_N)}{(1+ru_N)^2}
\]
只在两层 endpoint products 同为 r 时适用；products 不同则为零。给定 core spins，各 path interiors 独立。\(a_L\to u_N\) 给 r=+ 的极限 \(4u_N/(1+u_N)^2=1-e^{-4\beta_N/N}\)，r=- 的极限零。因此 fixed N 的有限 joint state 上确实收敛到本稿所用 original spin/coin kernel。

在 \(\Omega_L\) 上计算同样的两色最大分量并代入 O，得到真实 \(q^{(L)}\)-measurable \(O_{N,L}\)。其 payoff integrand 只依赖 core spins、q 的 core restriction 和 \(\Omega_L\)。对于固定 N，source 取值有限，故该 integrand 是固定有限 state space 上的 bounded function；joint-measure convergence 足够给 G30。其界可以依赖 N，完全不要求两参数一致。

于是逐 N 选择有限 \(L_N\)，使 \(|J_{N,L_N}-J_N|\le1/N\)。恢复下界此时才来自真实 enlarged-graph 的 q-only variational payoff。上界仍是相同 core sources 的 \(B_N\)：即使观察完整 enlarged replicas，hidden sign regression 仍只依赖 X、Y，而它们的 law 未改。故
\[
 B_N\ge\Theta_{N,L_N}\ge J_N(O_N)-1/N\to1/2
\]
两侧夹逼成立。图已由 complete core 的路径细分组成，连通。

新 triangular sequence 的选择与 SF 原 variance-ratio 定理的 fixed-\(\beta\) 次序没有混淆：本稿独立证明 G8–10，SF 只在每个有限 N 后提供有限 core 的 exact interface。没有“先无限 subdivision 再宣称有限模型”的跳跃，也没有在不变 core 图上把 finer-record 信息倒灌给原 q。

## 9. G32：严格正源同时保留全部固定矩

在每个选定的有限 subdivided graph 上，往全部 zero-weight vertices 添加 sufficiently small positive weights。所有 original source moments 是 finite source coordinates 的多项式；\(C>0\) 后其 normalized moments 连续。每个 allocation atom 的原概率正，条件二阶密度 m 有正 diagonal lower bound，完整 \(\Theta=\sum_q\mu(q)d(q)^2/m(q)\) 也连续。

所以可以同时保持主稿要求的三个有限约束：\(\Theta\) 变化小于 \(1/N\)，\(\delta\) 变化小于 \(\min(\delta_N/2,1/N)\)，以及每个 normalized source moment（次数不超过 N）变化小于 \(1/N\)。对每个 N 只是有限个连续函数，尽管图或 constraint list 很大，仍存在一个足够小但严格正的扰动。

\(\delta_N>0\) 使扰动后 \(\delta_N^{\rm pert}>0\)，其上界仍趋零；恢复 limit 仍为 \(1/2\)。对任意预先固定的次数 k，最终 N 总大于 k，因此该 moment 的差趋零，其 Gaussian 极限不变。若还需 distribution convergence，可由这些矩与 Gaussian moment determinacy 得到；variance normalization 为一保证 tightness，较高偶矩界保证 subsequential moment passage。不存在只保护二／四阶却擅称 all moments 的缺口。

source 扰动不改变 connected graph 或 couplings。新增 weights 不具有 family-uniform lower bound，原 degree 与大 path coupling 也未受到一致约束。这一 extension 并未产生预定 Gaussian 空间 profile。

## 10. 晚到先行同行结果与归属补记

在 G-v1 数学冻结之后、此次 review 冻结之前，root 发现同级 3.3.7 已发表的相同窗口工作。作者随后冻结 scope supplement。我完整阅读该补记，并另外检查下列实际正文。共同 prefix 为 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/；intake ref 为 3a3508a4335e81173eb42b3517cce6b2e4fddad2。

| 同行路径 | 本审查者实际阅读范围 | bytes / Git blob | SHA-256 |
|---|---|---|---|
| work/mean-field-cancellation.md | 全文 MC1–13、归功与限制 | 9,065 / e31e8b8ca5eae064d11e44ce64a80f9ff09e2184 | f6f85b57f8e9770bfc9e306e7b1c40c7c397c11820aafa667ff9570626895fd4 |
| msg/mean-field-cancellation-review.md | 完整 review | 5,576 / 57f90f9367cc94b24ebdeae57e032107fe55d7cc | 34c424ac1fda5d877b8437ddf48d0ba37d4c6417a92adf29ee6c92609c1a9f85 |
| work/cluster-stein.md | lines 183–318，完整 §§4–5，C17–26 的 giant、uniformity、UI 及 cluster cancellation | 25,380 / 7719d98be73535d7c7c001197adbba883947cdf3 | 740ea2e74e303a8cf689a4f5287ac51d2e3c87c1ea4bb4e929bd18770bcc6f2a |
| msg/cluster-stein-review.md | 完整 review §§1–5 | 7,502 / ff3a0729cc205dde359e4df7b99775f885c85306 | fd937765f4de48fd1b42f025d929a7fd21c3ff0bc347d2c9fbac457740562f3a |

作者 exact scratch copies g-late-337-0.md 至 -3.md 的完整 blob／SHA-256 均已独立重算。补记另记录作者在先行发表 commit 7748a22fddd5b49ce5d45ba91031aa1125e97a49 核两份 main 的完整原字节；本 review 不将作者的历史取得过程冒充自己的执行，也不声称全文重审了 cluster-stein 的全部祖先、固定临界或 Palm 证明。该文正文 §§4–5 和完整 review 已足够核对这里的窗口／giant 重叠。

MC1 的 exact pair coupling 就是 \(J_{ij}=(1-N^{-\alpha})/N\)、\(1/3<\alpha<1/2\)，不是只在 \(\tanh J\) 上近似相同。其 Gaussian all-moment 结论先于本稿，且还给 first normalized correction \(D_N\sim2/(N\epsilon_N^2)\)。G-v1 只需较弱的全矩 Gaussian 和亏损趋零；其 Hubbard 展示是独立再推导，不能以不同证明形式将共同结论记为首次成果。

cluster-stein C18–23 也已从 ordinary one-replica Edwards–Sokal 条件化得到 majority ER graph、相同 compact-band 参数验证、giant size、deterministic violating-sequence uniformization 和解除 band。C24–25 以原 spin moment／conditional Jensen 支付 UI 和 ordinary cluster cancellation。选择本稿的 Nachmias–Peres 接口而非该文的 Ding–Kim–Lubetzky–Peres 接口，并不创造新的 giant 现象。原稿引言与 §10 的窗口及机制“new”须受 supplement 明确修正。

同时必须保留 law dictionary：同行 ordinary edge parameter 为 \(1-e^{-2\beta_N/N}\)，只有两个 spin-sign cells；本稿 conditional agreement record 为 \(1-e^{-4\beta_N/N}\)，有四个 two-replica cells。同行的温度 gap 记作 \(\delta_n\)，而本稿的 \(\delta_N\) 是原 fourth deficit 的一半，故其 \(D_N=2\delta_N\)。ordinary \(S_2\) 方差趋于 2 不是本稿 colored common density 的方差；不可混用。

本稿需要另证明的扩展是 actual two-replica Q 控制、两色 giant、其平方比的 hidden-sign regression 近似、实际 W-weighted payoff、以及结合 SF 细分实现完整 q-only 的 \(\Theta\to1/2\)。本 review 对这些步骤的数学审查已在 §§4–9 完成。这里的归属判断是对明确读取的同行范围的有限比较，不声称该扩展在全部其他 unit 或全部文献中从未出现。

未读取同行 ER primary 的全文或新执行其 checker；本稿继续只以亲自核过的 Nachmias–Peres Theorem 2 作为外部渐近输入。补记没有把 MC 的更强 fourth correction偷偷加入冻结 G 的前提。其归属修正与数学正文相容，足以消除当前需要纠正的新颖性措辞。

## 11. 结论的确切强度、来源归功和最终处置

令 \(\omega(s)\to0\)。若它对全部 finite pair-ferromagnets 和任意非负（甚至严格正）source 给 \(\Theta^{\rm all}\le\omega(\delta)\)，本构造的 \(\delta_N\to0\)、\(\Theta_N\to1/2\) 将直接矛盾。因此相较先前复制稿仅否定常数型比较，新稿确实排除了 unrestricted complete-observation 的任何 vanishing modulus。

其逻辑仍不限制 deterministic linear observers：一个 nonlinear complete posterior 恢复得好，不意味着任何线性 span 具有同样比例。这里观察更换模型的整套 fine allocation，并且 couplings、degrees、source supports 一同增长；不能外推为固定临界 \(\mathbb Z^3\) Gaussian 源的恢复下界、第四幅度或反例。operator-normalized weak Gaussian channel 的时长／强度约束也未在本构造实现，不与 GA 所缺的平均弱观察预算矛盾。

source-sign payoff 是既有 MR／RL／AR 原 law 的直接有限条件期望推论。有限 subdivision-to-FK interface、其 authors 和既有 review 全按 SF 归功。相同 CW Gaussian／giant window 及相关 uniformization、UI 机制则按 §10 和 supplement 归功 3.3.7 先行稿。当前认可的 G 扩展聚焦 two-replica 原四 cell、bounded hidden-sign giant observer、source-weighted recovery 与 diagonal physical realization；唯一外部渐近输入仍保留在 primary Theorem 2 的确切范围。

本审查认可完整冻结 G1–32 的数学，并以 scope supplement 修正的归属范围为必要组成部分；无需改动已冻结原字节。没有新数学程序执行，也没有重新执行任何上游 checker。本 scratch review 及其身份另行保存；两份作者稿和已经冻结／发表的 batch21 文件保持原字节。若后续接入自然研究批次，应同时绑定 G-v1、scope supplement 和本 review，维持上述 unrestricted finite-model 与实际临界 cubic 问题之间的量词边界。
