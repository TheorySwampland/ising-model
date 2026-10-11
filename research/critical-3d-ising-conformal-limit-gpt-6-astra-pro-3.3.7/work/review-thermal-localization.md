# TL：任意条件边界与真正无限上侧态的完整独立审查

Unit：Ising 3.3.7；batch011。审查者：**surface_influence011**。日期：2026-10-11 UTC。

**裁定：PASS，限于作者写明的原模型条件似然、TL4 场窗口及其全部转移结论。** 完整题面仍 **OPEN**。审查者未参与 TL 形成，未在冻结前读取或向作者提供其证明。此前形成的 SI 不作为 TL 的输入。本票不与 TG/TW 的祖先审查重复计数。

已全文读取作者稿 11 节、TL1–TL42、完整交接，以及 TG/TW 两主稿和两个完整指定审查。作者稿无需数学修改。新程序与整个 JSON 只读，不执行；下面的结论来自逐步解析重建。

冻结对象：

| 文件 | bytes / LF / CR | SHA256 | Git blob |
| --- | ---: | --- | --- |
| [thermal-localization.md](thermal-localization.md) | 26377 / 487 / 0 | d65acb6b94ba5ec3e138dde1d7c4fdd24e95f03d78154687cbe9ec93c5ca89e0 | 91ba7bc45cf8a3001cea6b875f31a4a2975c0800 |
| [作者完整交接](../msg/thermal-localization.md) | 8729 / 124 / 0 | a22ba4c6e290f78ee61fbb97a4fb1fc733be4a29550f0773695cd1232cccc2a8 | 86efadbf0e8df07c5d3a79704ec3b43922a120c9 |
| [新 exact 源码](../check/thermal_localization.py) | 12562 / 286 / 0 | 335c5ef0b8fbf87affd7a51c1edd1ced98fde65be38999323fb2a8df8fd09925 | 98fda2e0f97a69cca78cdc94048855456875cb3a |
| [完整执行记录](../check/thermal_localization.json) | 13319 / 277 / 0 | 2f8810e82d310bb1974a1f7ff993c29b57cb10b2ea086e1e3a7bfdae971fd0a0 | 3b318c547b83e74573dd69705e04317d024c41a0 |

输入源快照为 root 指定的 **10ca00b79a25321da9d5e850f9a72963e11e7dde**。本地无 .git；上述 blob 是按标准 blob header 与原字节计算，不表示审查者执行过 Git。

## 1. 模型、顺序与本票范围

临界态为原三维最近邻 Ising 的无限自由态 \(\mu_c\)。在逆温 \(\beta_c+\delta\)、零磁场，\(\nu\) 是任意一个已经存在的无限 Gibbs 态。它可以不平移不变，也不必是自由态。有限体积全部使用
\(\Lambda_R=[-R,R]^3\cap\mathbb Z^3\)，外侧最近邻自旋固定为 \(\eta\)；盒内最外层仍是活动自旋。

有两个不同的参考量：
\[
 S_R=\mu^{\rm f}_{\Lambda_R,c}\left[\left(\sum_{x\in\Lambda_R}\sigma_x\right)^2\right],
 \qquad
 \Gamma_N^2=\mu_c\left[\left(\sum_x\psi(x/N)\sigma_x\right)^2\right].
\tag{RTL1}
\]
前者是有限自由盒的真实总磁化二阶矩，后者是固定非负非零光滑参考源在无限临界态中的真实方差。没有将其中任一量替换为未知纯幂。

通过的场结论对作者 §1 所规定的**所有充分大实数 \(N\)** 成立；具体可固定 \(N\ge N_0(\psi)\ge1\)，使参考源格点和非零并满足采用的 TW7。§6 中的 \(N\ge1\) 用于格点计数。此票不把该节推广到参考方差可能为零或趋零的任意小尺度；渐近窗口没有这类要求。

窗口为
\[
 R_N/N\to\infty,\quad
 \delta_N\sqrt{S_{R_N}}\to0,\quad
 \kappa_N=\frac{N^3}{\Gamma_N}
 a_{\lfloor R_N/2\rfloor}\to0,
 \qquad a_r=\mu^+_{\Lambda_r,c}(\sigma_0).
\tag{RTL2}
\]
\(\delta_N\ge0\)、\(R_N\in\mathbb N\)。这些条件最终支付作者第 6 节全部小性假设。TL 不采用 H2、任何表面指数、超临界磁化幂率或 Gaussian 场法则。

## 2. 任意 signed 场的 FKG 半振幅与中心化源界

采用 [Ding–Song–Sun v3](https://arxiv.org/pdf/2107.09243) 的有限图 Corollary 1.3：在相同顶点集、相同铁磁内部耦合下，任意实外场 \(h\) 满足
\[
 0\le C_h(x,y)
 :=\operatorname{Cov}_h(\sigma_x,\sigma_y)
 \le G_0(x,y).
\tag{RTL3}
\]
这里的右侧是零场自由模型二点函数。左侧由 FKG；右侧由 DSS。该定理准许混合符号的外场，正适合 \(\beta k^\eta\)。本审查采用的 DSS 原始全文读取范围见第 13 节。

若 \(F\) 的第 \(x\) 坐标全振幅至多 \(2\ell_x\)，\(\ell_x\ge0\)，令
\(L=\sum_x\ell_x\sigma_x\)。由任意一次 \(-1\to+1\) 翻转，
\[
 \Delta_x(L+F)=2\ell_x+\Delta_xF\ge0,\qquad
 \Delta_x(L-F)=2\ell_x-\Delta_xF\ge0.
\]
FKG 因而适用于这两个递增函数。协方差的交叉项相消，得到
\[
 0\le\operatorname{Cov}(L+F,L-F)
 =\operatorname{Var}L-\operatorname{Var}F.
\]
再以非负系数逐项使用 RTL3，便得
\[
 \operatorname{Var}_hF
 \le\operatorname{Var}_hL
 \le\ell^{\mathsf T}G_0\ell.
\tag{RTL4}
\]
半振幅的因子准确；没有增加一个遗漏的 \(4\)。此为最大坐标振幅的包络，不是以平均梯度为右侧的 Poincaré 不等式。

对实源 \(b\)，写 \(M_b=\sum b_x\sigma_x\)，
\(V_b=|b|^{\mathsf T}G_0|b|\)。令
\(k(t)=\log\mu_h e^{t(M_b-\mu_hM_b)}\)。有限配分函数直接微分：
\[
 k''(t)=b^{\mathsf T}C_{h+tb}b
 \le |b|^{\mathsf T}C_{h+tb}|b|
 \le V_b.
\]
所有中间外场均由 RTL3 覆盖。因 \(k(0)=k'(0)=0\)，对正负 \(t\) 都可写
\[
 k(t)=t^2\int_0^1(1-u)k''(ut)\,du
 \le t^2V_b/2.
\tag{RTL5}
\]
于是 TL7 对所有实 \(t,b,h\) 成立。没有从逐项二点序推出 Loewner 序，也没有对一个既有函数上界求导。

## 3. 只在自由族使用 TG，并正确支付四倍参数条件

作者的一般图族为
\[
 \mu_s(\sigma)\propto
 \exp\left\{\tfrac12\sigma^{\mathsf T}(J+sR)\sigma
 +(h+su)\cdot\sigma\right\}.
\]
\(J,R\) 对称、非对角元非负；对角设为零。评分
\[
 F=\tfrac12\sigma^{\mathsf T}R\sigma+u\cdot\sigma,\qquad
 \ell_x=\sum_{y\ne x}R_{xy}+|u_x|
\]
具有 RTL4 所需半振幅：翻转差是
\(2(\sum_yR_{xy}\sigma_y+u_x)\)。

将同耦合、零外场的模型记为 \(\varphi_s\)，以 \(\varphi_0\) 的二点矩阵 \(G\) 定义
\[
 K=G^{1/2}RG^{1/2},\quad b=\|K\|_{\rm op},\quad
 T=\operatorname{Tr}K^2,\quad V_\ell=\ell^{\mathsf T}G\ell.
\]
TG 主稿与完整独审已经逐项重建并核对：零场 Ising 的配对界包括重复标签；非负原边系数准许逐能量矩比较；Gaussian 二次型的绝对指数可积条件为所采用的 \(sb<1\)。\(K\) 的负特征值被保留。其配置似然预算是
\[
 \chi^2(\varphi_s\Vert\varphi_0)
 \le\exp\left(\frac{Ts^2}{1-2bs}\right)-1.
\tag{RTL6}
\]
对正源 \(M_\ell\)，基准四阶配对给
\(\operatorname{Var}_{\varphi_0}(M_\ell^2)\le2V_\ell^2\)。因此
\[
 0\le\varphi_s(M_\ell^2)-V_\ell
 \le\sqrt2\,V_\ell
 \sqrt{\exp\left(\frac{Ts^2}{1-2bs}\right)-1}.
\tag{RTL7}
\]
若 \(\ell=0\)，评分为常数，所有结论直接成立；否则有限正支持保证 \(V_\ell>0\)。

任意场的条件似然需要到 \(2\delta\) 的 Fisher 路径。对自由族在 \(s=2\delta\) 使用 RTL6–RTL7，确需
\[
 4\delta b<1,\qquad
 e_\delta^2=\exp\left(\frac{4\delta^2T}{1-4\delta b}\right)-1.
\]
自由正源二阶矩沿非负耦合递增，所以对 \(0\le s\le2\delta\)，
\[
 \varphi_s(M_\ell^2)
 \le (1+\sqrt2\,e_\delta)V_\ell
 =A_\delta V_\ell.
\tag{RTL8}
\]
再对每个真实 \(\mu_s\) 使用 RTL4，得到
\[
 I_s=\operatorname{Var}_{\mu_s}F\le A_\delta V_\ell.
\tag{RTL9}
\]
此步骤支付了整个任意场温度路径；仅知道 \(I_0\) 的上界本来不足以完成它。

## 4. 条件似然、双向熵及原盒的常数

定义
\(g(s)=\log\mu_0e^{s(F-\mu_0F)}\)。有 \(g''(s)=I_s\) 与
\(g(0)=g'(0)=0\)。精确身份给
\[
 \log(1+\chi^2(\mu_\delta\Vert\mu_0))
 =g(2\delta)-2g(\delta)
 =\int_0^\delta sI_s\,ds
  +\int_\delta^{2\delta}(2\delta-s)I_s\,ds.
\tag{RTL10}
\]
两片三角面积之和为 \(\delta^2\)。此外
\[
 D(\mu_0\Vert\mu_\delta)=
 \int_0^\delta(\delta-s)I_s\,ds,\qquad
 D(\mu_\delta\Vert\mu_0)=
 \int_0^\delta sI_s\,ds.
\]
各面积均为 \(\delta^2/2\)。TL12 的方向及全部常数成立。

原最近邻条件能量包含所有内部无向边和所有跨界边：
\[
 F_R^\eta=\sum_{\{x,y\}\subset\Lambda_R,\ x\sim y}\sigma_x\sigma_y
 +\sum_x k_x^\eta\sigma_x,\qquad
 k_x^\eta=\sum_{y\notin\Lambda_R,\ y\sim x}\eta_y.
\]
每条原边只计一次。取 \(J=\beta_cA_R,\ R=A_R,\ h=\beta_ck^\eta,\ u=k^\eta\)，实际条件密度正是
\(\gamma^\eta_{R,\beta_c+s}\)。其半振幅满足
\[
 \ell_x=\deg_{\Lambda_R}(x)+|k_x^\eta|\le6,\qquad
 V_\ell\le36S_R.
\tag{RTL11}
\]
对混合边界出现的抵消只会减小 \(|k_x^\eta|\)；上界统一于全部 \(\eta\)。

由于 \(0\le G_{xy}\le1\)，
\[
 \|G\|_{\rm op}\le\|G\|_{\rm HS}\le\sqrt{S_R},\qquad b\le6\sqrt{S_R}.
\]
Hilbert–Schmidt Cauchy–Schwarz 还给
\[
 T=\langle A_RG,GA_R\rangle_{\rm HS}
 \le\|A_R\|_{\rm op}^2\operatorname{Tr}G^2
 \le36S_R.
\tag{RTL12}
\]
这里没有对邻接矩阵使用半正定性。

若 \(0\le\delta\sqrt{S_R}\le1/100\)，则
\[
 4\delta b\le24/100,\qquad
 q:=\frac{4\delta^2T}{1-4\delta b}\le\frac9{475}<\frac13.
\]
由 \(e^q-1\le q/(1-q)\)，有 \(e_\delta^2\le1/2\)，故 \(A_\delta\le2\)。代入 RTL10–RTL12，
\[
 \sup_\eta\chi^2(\gamma^\eta_{R,c+\delta}\Vert\gamma^\eta_{R,c})
 \le e^{72\delta^2S_R}-1=\varepsilon^2.
\tag{RTL13}
\]
双向熵至多 \(36\delta^2S_R\)，TV 至多 \(\varepsilon/2\)。常数 72 的来源完整。

原临界点态 IR 界与有限自由域比较给
\(G(x,y)\le C_{\rm IR}(1+|x-y|_\infty)^{-1}\)。半径 \(r\) 的壳层恰有 \(24r^2+2\) 个点。TG24 中的
\(S_1(R)\le79R^2\)、\(|\Lambda_R|\le27R^3\) 因而给
\[
 S_R\le2133C_{\rm IR}R^5.
\tag{RTL14}
\]
故作者报告的 \(R^{5/2}\) 是已付出的充分热预算。

## 5. 实际无限外界的混合与临界耦合

固定已经形成的 \(\nu\in\mathcal G(\beta_c+\delta,0)\)，令其有限外边界分布为 \(\pi_\nu\)。DLR 恰给
\[
 \nu|_{\Lambda_R}
 =\int\gamma^\eta_{R,c+\delta}\,\pi_\nu(d\eta),\qquad
 \lambda=\int\gamma^\eta_{R,c}\,\pi_\nu(d\eta).
\tag{RTL15}
\]
先在联合空间定义
\(Q(d\eta,d\sigma)=\pi_\nu(d\eta)\gamma^\eta_{R,c}(d\sigma)\)，
\(P(d\eta,d\sigma)=\pi_\nu(d\eta)\gamma^\eta_{R,c+\delta}(d\sigma)\)。
所有条件自旋密度严格正。边缘似然为联合似然在给定 \(\sigma\) 下的条件期望；条件 Jensen 给
\[
 \chi^2(P_\sigma\Vert Q_\sigma)
 \le\chi^2(P\Vert Q)
 =\int\chi^2(\gamma^\eta_{R,c+\delta}\Vert\gamma^\eta_{R,c})
 \,\pi_\nu(d\eta)\le\varepsilon^2.
\tag{RTL16}
\]
因此 TL2 的基准确为 \(\lambda\)。即使 \(\pi_\nu\) 依赖温度，也没有对该分布求导或改变它。

为比较 \(\lambda\) 与 \(\mu_c|_{\Lambda_R}\)，分别抽取它们所需的外界变量，再用同一组有限热浴随机数，将两套临界内核共同夹于全负、全正临界边界核之间。有限链遍历性给出这四个指定边缘的共同稳态耦合。极端态若在 \(x\) 不同，其概率为
\[
 \tfrac12(\gamma^+_{R,c}\sigma_x-\gamma^-_{R,c}\sigma_x)
 =m^+_{\Lambda_R,c}(x).
\]
两个中间态在 \(x\) 不同必然要求这一极端差异，故存在
\(\tau\sim\lambda,\sigma\sim\mu_c|_{\Lambda_R}\) 满足
\[
 E|\tau_x-\sigma_x|\le2m^+_{\Lambda_R,c}(x).
\tag{RTL17}
\]
并集界加 RTL16 的 TV 比较证明 TL20。

这段证明对每个固定 \(N,R,\delta\) 直接使用一个无限态的 DLR 性质。没有用增长的上侧有限盒替代该态，也没有在错误次序下发送一个未受控外盒到无限。

## 6. 临界正边界模量与一个固定块的参考方差

作者的
\(a_r=\mu^+_{\Lambda_r,c}\sigma_0\)
由正边界域单调性递减。采用 [ADS v3](https://arxiv.org/pdf/1311.1937) 的原三维最近邻临界连续性，得 \(a_r\downarrow0\)。若 \(r=\lfloor R/2\rfloor\) 且 \(x\in\Lambda_r\)，则
\(x+\Lambda_r\subset\Lambda_R\)，所以
\[
 |\gamma^\eta_{R,c}\sigma_x|
 \le m^+_{\Lambda_R,c}(x)\le a_r.
\tag{RTL18}
\]
这里使用外侧固定正自旋的边界约定；没有少掉一层活动自旋。

TL24 所需的 TW7 只是一个固定正紧支撑探针的二阶预算。已全文读完 TW 及其完整审查，核对其临界参考源、全实尺度及来源重建。这个特定用途还可直接检查，不依赖未知指数：固定一个物理小立方体，使 \(\psi\ge c_\psi>0\)；对充分大实 \(N\)，其格点集合包含一个半径 \(cN\) 的整数平移盒。GKS 非负二点给该小盒磁化方差至多 \(C_\psi\Gamma_N^2\)。任一固定 \(O(N)\) 盒可由固定有限数目的这些平移盒覆盖；临界平移不变性和 \(L^2\) 三角不等式给其同阶上界。再以探针的有界性覆盖 \(\varphi\) 的固定支撑，得到 TL24。

因此对作者分块
\(Q_{j,N}=\{x:x/N\in j+[0,1)^3\}\)，若块上 \(|b_x|\le w\)，有
\[
 |b|^{\mathsf T}G_c|b|\le C_\psi w^2\Gamma_N^2.
\tag{RTL19}
\]
格点平移的取整误差为 \(O(1)\)，由固定稍大的盒吸收。这只使用临界态的平移不变性。

对 \(|b_x|\le|f(x/N)|\)，每块上界为
\(C_mp_m(f)(1+|j|_\infty)^{-m}\)。以临界 \(L^2\) 三角对块求和，\(m>3\) 支付绝对级数，得 TL26；任意截断系数同样适用。正包络 \(|f|\) 无须光滑。

## 7. 条件均值、高矩与每个平移块的真实上侧预算

若 \(b\) 支撑于 \(\Lambda_r\)，RTL18 和格点计数给
\[
 \left|\gamma^\eta_{R,c}(M_b/\Gamma_N)\right|
 \le C_m\frac{N^3a_r}{\Gamma_N}p_m(f)
 =C_m\kappa p_m(f).
\tag{RTL20}
\]
由 RTL5、有限自由相关不超过 \(G_c\)、RTL19 及块和，中心化变量的指数矩至多
\(\exp(C_mt^2p_m(f)^2/2)\)。两尾 Chernoff 界与尾积分因而给
\[
 \|M_b/\Gamma_N\|_{p,\gamma^\eta_{R,c}}
 \le C_m\sqrt p\,p_m(f),\qquad p\ge2,\quad\kappa\le1.
\tag{RTL21}
\]
常数在 \(p,\eta\) 上的依赖如式所示。保留了任意条件均值，没有误设为零。由于右侧统一于 \(\eta\)，混合态 \(\lambda\) 也满足这一界。

由 RTL16 令 \(D=d(\nu|_{\Lambda_R})/d\lambda\)，有
\(\|D\|_{2,\lambda}\le\sqrt{1+\varepsilon^2}\)。于是
\[
 \|M_b/\Gamma_N\|_{p,\nu}
 \le\|D\|_2^{1/p}\,
      \|M_b/\Gamma_N\|_{2p,\lambda}
 \le C_m\sqrt p\,p_m(f)
\tag{RTL22}
\]
在 \(\varepsilon\le1\) 下统一成立。最后的密度因子在 \(p\ge2\) 上有绝对界。

对每个 \(Q_{j,N}\)，取附近一个整数中心的半径 \(R\) 盒。因 \(R\ge8N\)，该块在内半盒内。真实 DLR 条件化可以对这个新盒独立使用同一参数 \(S_R,a_r,\Gamma_N\)，故
\[
 \left\|\Gamma_N^{-1}
 \sum_{x\in Q_{j,N}}b_x\sigma_x\right\|_{p,\nu}
 \le C_\psi\sqrt p\,\sup_{Q_{j,N}}|b_x|.
\tag{RTL23}
\]
\(\nu\) 的各平移外界分布可以不同；RTL13 的一致性允许这种差异。证明没有用 \(\nu\) 平移不变或假设不同块独立。

对所有 Schwartz 源，Minkowski 给 TL32。若只留 \(|x|_\infty>r\)，所有有贡献的块满足 \(|j|_\infty\ge cR/N\)，边界相交块可截断系数。因此
\[
 \left\|\Gamma_N^{-1}\sum_{x\notin\Lambda_r}
 f(x/N)\sigma_x\right\|_{p,\nu}
 \le C_m\sqrt p\,p_m(f)(N/R)^{m-3}.
\tag{RTL24}
\]
固定 \(N\) 的源绝对可和；无限块和的 \(L^p\) 极限与该实际原子和相同。临界边缘可用零场有限自由极限的同一源界，亦满足 RTL23–RTL24。这里没有遗留 \(N^3/\Gamma_N\) 的发散确定性尾。

## 8. 全频率共同耦合与整个场的有界 Lipschitz 比较

令
\(\rho(u)=(1+|u|_2^2)^{-2}\)，
\(\|T\|_{\mathcal H_s}=\|\rho T\|_{H^{-s}}\)，\(s>3/2\)。
固定 \(N\) 下，\(\sum_x\rho(x/N)<\infty\) 与
\(\|\delta_u\|_{H^{-s}}=C_s\) 保证原场为可测 \(\mathcal H_s\)-值变量；其自旋映射可由确定性尾一致逼近。

把场先截到内半盒。RTL16 经同一个确定场映射的数据处理，使温度项对有界 \(F\) 至多
\(\varepsilon\|F\|_\infty\)。对剩下的临界边界项使用 RTL17 的一个共同自旋耦合：
\[
 E\left\|\Gamma_N^{-1}\sum_{x\in\Lambda_r}
   (\tau_x-\sigma_x)\delta_{x/N}\right\|_{\mathcal H_s}
 \le\frac{C_sa_r}{\Gamma_N}\sum_x\rho(x/N)
 \le C_s\kappa.
\tag{RTL25}
\]
同一个配置耦合同时支付全部 Fourier 频率与全部测试函数。

在单个物理单位块上，考虑 Fourier 系数
\(\rho(x/N)e^{-i\xi\cdot x/N}\)。实、虚部分开使用 RTL23 的二阶界，得到期望绝对平方至多 \(C(1+|j|)^{-8}\)，常数独立于 \(\xi\)。积分
\((1+|\xi|^2)^{-s}d\xi\) 后，
\[
 \left\|\Gamma_N^{-1}\sum_{x\in Q_{j,N}}
 \sigma_x\delta_{x/N}\right\|_{L^2(\nu;\mathcal H_s)}
 \le C_s(1+|j|)^{-4}.
\tag{RTL26}
\]
Hilbert 空间 Minkowski 与三维块尾和因而给
\[
 \|Z_N\mathbf1_{\{|x|_\infty>r\}}\|_{L^2(\nu;\mathcal H_s)}
 \le C_sN/R,
\tag{RTL27}
\]
其中指示表示保留相应格点原子。临界边缘同样成立。温度项、RTL25 和两边 RTL27 相加，恰为
\[
 |\nu F(Z_N)-\mu_cF(X_N)|
 \le\varepsilon\|F\|_\infty
   +C_s(\kappa+N/R)\operatorname{Lip}(F).
\tag{RTL28}
\]
TL35 的线性 \(\kappa\) 与尾指数均正确。

## 9. 全混合矩、强 \(\mathcal S'\) 与整个变换

对内源乘积 \(H=\prod_{i=1}^k(M_{b_i}/\Gamma_N)\)，RTL21 与 Hölder 给统一 \(L^2(\lambda)\) 上界。因此温度换测度误差至多
\(C_k\varepsilon\prod_i p_m(f_i)\)。

临界共同耦合下记第 \(i\) 个源差为 \(D_i\)。RTL17–RTL18 给
\(\|D_i\|_1\le C\kappa p_m(f_i)\)；两边 RTL21 给
\(\|D_i\|_4\le Cp_m(f_i)\)。插值指数满足
\(1/2=(1/3)\cdot1+(2/3)\cdot(1/4)\)，所以
\[
 \|D_i\|_2\le\|D_i\|_1^{1/3}\|D_i\|_4^{2/3}
 \le C\kappa^{1/3}p_m(f_i).
\]
对两个乘积作望远镜分解。每项以 Cauchy–Schwarz 支付 \(D_i\)，余下 \(k-1\) 个因子用已经支付的固定高矩和 Hölder。再以 RTL24 处理两边尾部，得到
\[
 \left|\nu\prod_i Z_N(f_i)-\mu_c\prod_i X_N(f_i)\right|
 \le C_{k,m}\left[\varepsilon+\kappa^{1/3}
 +(N/R)^{m-3}\right]\prod_i p_m(f_i).
\tag{RTL29}
\]
\(k=1\) 也成立。上侧奇矩并未被设为零；它们在窗口中趋向临界值。

对场紧性，将 RTL26 对全部块求和，得到 \(X_N,Z_N\) 在 \(\mathcal H_s\) 的一致二阶界。定义
\[
 \mathcal K_s=\{T:(1+|u|^2)^{-3}T\in H^{-s-1}\}.
\]
在非加权坐标中，嵌入 \(\mathcal H_s\to\mathcal K_s\) 为
\[
 M_h:H^{-s}\to H^{-s-1},\qquad h=(1+|u|^2)^{-1}.
\]
紧支撑截断乘法由正阶局部 Rellich 的对偶为紧算子；尾部乘子所需有限阶导数范数趋零。因此 \(M_h\) 是紧算子的算子范数极限。大 \(\mathcal H_s\) 球在 \(\mathcal K_s\) 的闭包紧，Markov 不等式给两族法则在后者紧性。

对每个 Schwartz 有界集 \(\mathcal B\)，
\[
 \sup_{f\in\mathcal B}|T(f)|
 \le\|T\|_{\mathcal K_s}
 \sup_{f\in\mathcal B}\|(1+|u|^2)^3f\|_{H^{s+1}},
\tag{RTL30}
\]
第二因子有限，故 \(\mathcal K_s\to\mathcal S'_\beta\) 对强对偶拓扑连续。连续嵌入也将 \(\mathcal K_s\) 上 BL 测试拉回 \(\mathcal H_s\)；RTL28 在较弱空间仍给渐近零差异。可分 Hilbert 空间中的紧性和 BL 度量因此给相同子序列法则极限，其强 \(\mathcal S'\) 像相同。若一族已有强 \(\mathcal S'\) 极限，另一族的任意 Hilbert 紧子序列像必须等于它；可数 Schwartz 坐标分离分布并在紧集上确定法则。这完整支付“其中一族收敛则另一族收敛”，没有误用 Hilbert 大球在自身范数内的紧性。

固定有限探针和复紧集，对
\(V=\sum_jz_j Z_N(f_j)\)（或临界版本），TL32 型界给
\(\|V\|_p\le C_K\sqrt p\)。因此
\[
 \sum_{k\ge0}\frac{E|V|^k}{k!}
 \le\sum_{k\ge0}\frac{(C_K\sqrt{k\vee2})^k}{k!}<\infty
\]
且尾部在 \(N\) 与该紧集上一致小。固定 \(N\) 的格点源绝对可和，变换 entire。RTL29 逐个比较 Taylor 系数，以上统一尾界允许交换极限并给复紧集上一致接近。多变量 Cauchy 公式再给固定阶导数比较。这也核对了作者的统一平方指数可积论证。

## 10. 非空全实窗口和固定纯幂的两个方向

GKS 与 \(\psi\) 的非零正区域给
\[
 \Gamma_N^2\ge\sum_x\psi(x/N)^2\ge c_\psi N^3
\tag{RTL31}
\]
对全部充分大实 \(N\) 成立。由于 \(a_r\downarrow0\)，作者定义的
\[
 R_N=\min\{R\in\mathbb N:
 R\ge\lceil N^2+8N\rceil,\ 
 a_{\lfloor R/2\rfloor}\le N^{-2}\}
\tag{RTL32}
\]
确为有限确定整数。它满足 \(R_N/N\to\infty\) 与
\(\kappa_N\le C_\psi N^{-1/2}\)。任取
\(0\le\delta_N\le N^{-1}R_N^{-5/2}\)，RTL14 给
\(\delta_N\sqrt{S_{R_N}}\to0\)。选择是所有实尺度上的函数，不涉及温度或网格子序列。

\(a_r\to0\) 没有给 RTL32 的多项式上界，故没有由此获得一个无条件 \(N^{-q}\) 温度宽度。保留原 \(S_R\) 的 TL4 比将其换成 IR 上界更准确。

设
\(b_N=cN^{\Delta-3}\Gamma_N>0\)，
\(\Phi_{1/N}=b_NX_N,\ \widehat\Phi_N=b_NZ_N\)。
临界侧参考二阶矩若趋于非零有限值 \(v_\psi\)，精确
\(E X_N(\psi)^2=1\) 给 \(b_N^2\to v_\psi\)。

反向若上侧场在同一个固定 \(c,\Delta\) 下已有全部混合矩收敛和非零有限参考方差，RTL29 对一阶和二阶分别给
\[
 EZ_N(\psi)\to0,\qquad EZ_N(\psi)^2\to1,\qquad
 \operatorname{Var}Z_N(\psi)\to1.
\]
因此即便“参考方差”按中心化意义读取，也有
\[
 b_N^2=\frac{\operatorname{Var}\widehat\Phi_N(\psi)}
                 {\operatorname{Var}Z_N(\psi)}
 \longrightarrow v_\psi\in(0,\infty).
\tag{RTL33}
\]
然后 \(b_N\) 有界且趋于正数，场律、固定混合矩和整个变换均由已证比较转移。没有先假设 \(\Gamma_N\) 的纯幂，亦没有只靠弱法则收敛推断二阶矩收敛。

非 Gaussian、OS/聚类、分离点光滑性和有限像 Möbius 协变若在某侧已被证明，作为同一极限法则及 Schwinger 函数的性质被继承。TL 自身没有产生这些性质。

## 11. 三个适用边界的独立校准

对非负边界计数 \(k\)，零场 ghost 图可写
\(\tau_x=\sigma_x\sigma_g\)。给定 \(\tau\)，两个 ghost 取值具有相同权重，推前准确等于原正外场模型。若物理均值为 \(m\)、截断协方差为 \(C\)，则
\[
 \widetilde G=\overline C+vv^{\mathsf T},\quad
 \overline C=\begin{pmatrix}C&0\\0&0\end{pmatrix},\quad v=(m,1),\quad
 \widetilde R=\begin{pmatrix}A&k\\k^{\mathsf T}&0\end{pmatrix}.
\]
逐项展开 \(\operatorname{Tr}[(\widetilde G\widetilde R)^2]\)：
\[
 \operatorname{Tr}(CACA)
 +2(Am+k)^{\mathsf T}C(Am+k)
 +(m^{\mathsf T}Am+2k^{\mathsf T}m)^2.
\tag{RTL34}
\]
两交叉迹相等，故因子为 \(2\)，最后秩一项必须保留。对 \(n\) 个独立均值 \(m\) 的自旋，\(A=0,k=\mathbf1\)，此迹为
\(2n(1-m^2)+4n^2m^2\)，而实际评分方差为 \(n(1-m^2)\)。TL-A 的零场包络是 \(n\)。这确认了 ghost Gaussian 代理的相干均值成本，并未把它认成必要物理能量发散。

其次，在一颗内部自旋、六个正外邻的原核中，均值为 \(\tanh(6\beta)\)，自由单点均值为零。故 \(\delta=0\) 仍不能删去环境差异；这是有限核校准。

最后，有限支持原边能量倾斜在 DLR 方程中只改变这些边，外部耦合保持临界。它不能单靠局部似然身份变成整体 \(\beta_c+\delta\) 的无限态。TL 使用实际环境的步骤恰支付了这个对象区别。三个说明均成立。

## 12. Exact checker 的范围与本审查执行数

新源码 **286 LF** 与 JSON **277 LF** 已逐行完整读取；字节身份见文首。保存回执只有 **1** 次执行：Python **3.12.14**，开始 **2026-10-11T22:29:12.460919+00:00**，结束 **22:29:14.470613+00:00**，**PASS / 40146 assertions**；源码 SHA 与记录相同。

代码用 \(\prod_e(1+t_e\sigma_x\sigma_y)\prod_x(1+u_x\sigma_x)\) 枚举真实有限 Gibbs 律，用有理数双曲正切加法准确组成边与场的 \(0,\delta,2\delta\) 倾斜。21 个实例为一个带权路径、16 个方形 signed 场图样与四个真实立方单元外界计数。所用边权漂移及场漂移为整数，符合其 multiple_tanh 构造范围。

逐配置核对包括正支持、\(L\pm F\) 单调性、DSS 截断协方差、半振幅方差包络和
\(p_2=p_1^2/[p_0(1+\chi^2)]\)。温度上界采用
\(\delta\le t/(1-t^2)\)，再以有理数上界 \(e^q-1\le q/(1-q)\) 支付。其有限 \(\chi^2\) 检查认证的是所写预算的**有理数放宽界**；精确一般指数界及其常数仍由第 3–4 节证明。

另外核对同环境混合和二坐标观察各一次收缩、五个 ghost 推前及迹分解、零温差边界校准。保存数字与源码案例范围一致；40146 包含大量逐配置支持和振幅断言，不是同数目的一般数学定理。

**本独审新数学程序运行 = 0；作者 checker 重跑 = 0；旧 checker 重跑 = 0；模拟 = 0。** 只用指定 uv/Python 运行元数据读取和哈希计算。没有删除旧 pyc，也没有新增数学检查文件。

## 13. 依赖、原文读取与来源边界

已在本批前一任务全文读取当前 AGENTS 临时副本、own ENTRY 和两个 input；此次身份再次核实未变。此次新完整读取：

| 依赖 | bytes / LF | SHA256 | Git blob |
| --- | ---: | --- | --- |
| work/thermal-geometry.md | 25565 / 425 | 49603eba88b1edb5fd940c194dc008e0278b50793bbbc7ad81aba12b8e744bb4 | cad1cff7bacbfdcd507762a877721fff029dbc47 |
| work/review-thermal-geometry.md | 13067 / 226 | 6226eb8b27055409eb45158a4f8a20c707eeb3c8471c00a8671e6da2d46ce452 | ebf35c6f7f7a96f9bc0d9be23a2b27a02e1cc1fe |
| work/thermal-window.md | 12564 / 272 | 8a6243bdb25601f4f3df31be602e26e43c97565ebcaa3f6a2841e086df37f03d | cfbaa347d32697447c8daa2804abb9a1c56188cc |
| work/review-thermal-window.md | 17506 / 317 | a1a60501052246b7e73b953a209de53d90fb10d601dcfda43bb8b0ebe5535de2 | 9016ca9feb143af8dcb6c0dc385628802f7b36a6 |

TG 的完整有限 Gaussian 配对与似然证明、TW review 的完整源预算和拓扑证明均已实际核读。初次五件合并输出使 TW 有截断且未完整显示 TW review，随后将两件各分两段重新完整读取。没有把截断当作完整证据。本审查没有重新读取 TG/TW 的作者 handoff、3.3.9 的 JB/BS/IR 原始全文或其他 unit；这些名称出现于已读完整审查的来源记录，不扩大本票的直接阅读范围，也不增加祖先票。

原始来源的实际范围：

- **DSS v3，2022-03-28，13 页。** 本审查者在本批此前 SI 任务已经直接读过模型、Theorem 1.1、Corollary 1.3、全部 §2（含 Lemma 2.1）及 §3 的 Corollary 1.3 完整证明；采用范围为 PDF renderer LF0–235、259–941，原回执 turn398view0、turn399view0、turn399view1、turn400view0。这是本人的既有完整阅读，不计作此次新鲜再读或新的祖先独审。此次 TL 只采用有限 signed 场比较。
- **ADS v3，2014-06-29，33 页。** 此次重新直接读取 [arXiv 原始 PDF](https://arxiv.org/pdf/1311.1937) 的页首版本、模型/free/plus、C1–C4、主定理语境及 §1.4 Corollaries 1.4–1.5 的最近邻三维范围；回执 turn418view0、turn419view0、turn420view0。采用 \(m^+(\beta_c)=0\)，没有声称重审整个无限随机流证明。
- **Duminil-Copin–Panis v2，2025-01-10。** 此次直接核读 [原文](https://arxiv.org/html/2404.05700v2) 的模型、无限自由态及公式 (1.6)，renderer LF41–78，回执 turn420view1、turn420view2；它支持采用的临界 IR 点态界。后续返回的下界定理片段不作为 TL 新输入。
- **Aizenman–Duminil-Copin v4。** 此次原文定位返回并核读 §5.1 的 MMS 陈述、§5.3 的谱表示陈述与 Theorem 5.6 适用范围，回执 turn419view2–turn419view4。没有在此次重读整个 §5.3 证明或其 Appendix。采用的修正滑动估计与参考源推导已在本次全文读取的 TW 完整审查中重建；第 6 节另直接核对 TL 实际只需的固定块预算。

此次新原文访问均成功，没有把搜索摘要或评论当作输入。SI 阶段的原文访问失败已在其作者交接记录；不把那些失败改记为此次 TL 的新访问。未读取 AGENTS2。只写本审查与其交接，以及外部 /tmp 元数据冻结记录；未改作者四件、共享汇总、Git、Forum 或其他 unit。

## 14. 最终裁定

**PASS：** TL-A 的任意场半振幅方差与中心化源界；TL-B 的正耦合/场漂移条件似然和双向熵；原最近邻盒的 \(72\delta^2S_R\) 一致预算；TL-C 的实际无限环境混合与局部配置比较；TL-D 的全 Schwartz、高矩、真实源尾、加权 Hilbert/强 \(\mathcal S'\) 场律、整个变换；TL40 的确定非空全实窗口及固定纯幂规范的双向继承；三个有限适用边界校准。

没有作者必修项，本审查没有改变被冻结的作者稿。该 PASS 保留真实条件核基准 \(\lambda_{R,\nu}\) 与临界边界模量，不包含全无限配置 TV、\(\delta_NN^2\to0\) 的无限上侧扩展、无条件多项式温度宽度、H2、纯幂存在性或完整非 Gaussian 共形极限。完整题面继续 **OPEN**。

