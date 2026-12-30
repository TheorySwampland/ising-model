# TW 全实尺度原场应用的独立审查

Unit：Ising 3.3.7，batch010。审查者：deletion_prediction010。日期：2026-10-09 UTC。

**裁定：PASS，限于作者完整条件下的增长自由盒比较及双向继承。** 已全文读完 root 的 [thermal-window.md](thermal-window.md) 七节、TW1–TW22 和作者交接。被冻结主稿为 12564 bytes、272 LF，SHA256 8a6243bdb25601f4f3df31be602e26e43c97565ebcaa3f6a2841e086df37f03d，blob cfbaa347d32697447c8daa2804abb9a1c56188cc。没有发现需要作者修改的实质数学缺口。

审查者未参与 TW 或其 TG 核心的形成。核心的独立重建另保存在 [review-thermal-geometry.md](review-thermal-geometry.md)。本审查完整核对了被采用的真实自由边界证明、共同场耦合、源尾、有限温度换测度及场拓扑。不能把本人的这两份依赖相连审查当作 TW 的两张独立审票。

## 1. 同一个原模型与同一个规范

有限盒能量
\[
E_R=\sum_{\{x,y\}\subset\Lambda_R,\ |x-y|_1=1}\sigma_x\sigma_y
=\tfrac12\sigma^{\mathsf T}A_R\sigma
\]
每条无向边恰计一次。以临界自由盒 \(\mu_{R,c}\) 倾斜 \(e^{\delta E_R}\)，\(\delta\ge0\)，确为原最近邻图在 \(\beta_c+\delta\) 的零场自由律 \(\nu_{R,\delta}\)。没有长边、额外外场或新的单点作用量。

三种场都除以同一个 \(\Gamma_N\)，其中
\[
\Gamma_N^2=E_{\mu_c}\left(\sum_x\psi(x/N)\sigma_x\right)^2,
\]
即题面规定原无限临界自由态中同一个固定正参考源的真实方差。有限盒并未自行重新标准化。特别地，
\[
E X_N(\psi)^2=1
\tag{RTW1}
\]
是每个 \(N\) 的精确恒等式，不是未知临界指数的假设。

有限盒与温度变化均由自旋配置到加权分布的同一确定映射给出。全实 \(N\) 的定义不涉及随机取整，也不需要在不同 \(N\) 之间选择一个联合概率空间。

## 2. 实际采用的边界输入

所有同伴文本固定于提交
[bc175f5bff3d515466877fba44e8a886c1953bf3](https://github.com/TheorySwampland/ising-model/commit/bc175f5bff3d515466877fba44e8a886c1953bf3)。
本审查实际读取：

| Ising 3.3.9 文本 | 实际阅读 | 被采用部分 |
|---|---|---|
| work/joint-boundary-response.md | 全文，311 LF | JB4、JB16–JB21 及其完整证明 |
| msg/review-joint-boundary-response.md | 全文，154 LF | 指定独审的共同耦合、源尾、拓扑与矩论证 |
| work/boundary-scale.md | LF1–274，第 1–4 节完整 | BS11 的反射像证明、BS16–BS19 的尺度预算 |
| msg/review-boundary-scale.md | 全文，158 LF | 反射像、有限前缀及尺度输入的指定独审 |
| msg/infrared-source-reconstruction.md | 全文，206 LF | IR1–IR12 的修正滑动易感度证明 |

完整文件身份见交接。没有采用 BS 后文的第一零点或 stop-loss 结论，也没有因读完其独审而声称全文读过 BS 后文。FT、TS 不是本审查的证明输入；本审查没有阅读这两篇主稿，尽管定位副本已计算身份。没有修改任何同伴文件。

### 2.1 滑动易感度、点态上界与真实源方差

直接核对 [Aizenman–Duminil-Copin v4](https://arxiv.org/html/1912.07973v4) §5.1 的 MMS 陈述、§5.3 所采用的谱表示及单调性、Corollary 5.5、Theorem 5.6 与其完整证明。所用范围是原最近邻 \(d>2\) 模型；没有导入该文四维 Gaussian 极限定理。

实际推导使用同伴 IR 修正稿，不逐字采用原显示式 (5.30)–(5.35)。独立重建如下。先在 \(\beta_c/2\le\beta<\beta_c\) 固定温度，记非负 Fourier 密度为 \(H_\beta\)。精确 Poisson 恒等式比较
\[
\widetilde\chi_L
\asymp L^3 I_L,\qquad
I_L=\int_{[-\pi,\pi]^3}e^{-L^2|p|^2/4}H_\beta(p)\,dp.
\]
Gaussian 的 \(1/4\) 和外侧 \(L^3\) 因子都保留。空间 Gaussian 平均与 \(\chi_L\) 可比的上界由内立方体 MMS 平均和 Gaussian 可积尾获得。

令 \(\alpha=L/\ell\)、\(a=\pi/12\)，使用频率立方体
\([-a/\alpha,a/\alpha]^3\)。坐标单调性保证其每个坐标包含固定正比例的加权积分，因为该坐标经 \(u=Lp\) 缩放的截断端点为 \(a\ell\ge a\)。连续三次截断仅损失固定常数。

在此安全区域设 \(q=\alpha p\)，有 \(\|q\|_1\le\pi/4\)。轴向谱比较及低频对角比较给
\[
H_\beta(p)\le9\alpha^2\{H_\beta(q)+C/\beta\}.
\]
变量替换的 Jacobian 是 \(\alpha^{-3}\)，加性 Gaussian 积分是 \(O(\ell^{-3})\)，故
\[
I_L\le C\frac{\ell}{L}\left(I_\ell+\frac C{\beta\ell^3}\right),
\qquad
\widetilde\chi_L
\le C(L/\ell)^2(\widetilde\chi_\ell+C/\beta).
\]
\(G_\beta(0)=1\) 和固定 \(\beta\ge\beta_c/2\) 吸收加性常数。对每个固定半径对先取 \(\beta\uparrow\beta_c\)；有限自由相关对域和温度单调，两个上确界可交换，因此极限恰是原临界自由态。获得
\[
\chi_L\le C(L/\ell)^2\chi_\ell.
\tag{RTW2}
\]

若 \(|z|_\infty=r\)，MMS 给 \(G(u)\ge G(z)\) 对所有
\(|u|_\infty\le\lfloor r/3\rfloor\)。在这个内立方体平均，得到
\[
G(z)\le C\chi_r/r^3.
\tag{RTW3}
\]
此方向正确；外环上较小相关函数的平均不能支持这个上界。RTW2 在小半径为 1 时也给所需 \(G(z)\le C/(1+r)\)。

固定正参考源的 plateau 为每个 \(|z|\le a_\psi N\) 提供至少 \(c_\psi N^3\) 个正权配对；支撑给相反上界。结合固定半径比例的 RTW2，
\[
\Gamma_N^2\asymp_\psi N^3\chi_{\lfloor N\rfloor}.
\tag{RTW4}
\]
这对充分大实数 \(N\) 成立，固定 floor/ceiling 比例只改变常数。

### 2.2 反射像证明与事件方向

对严格在盒内的 \(x,y\)，有限混合域流切换给
\[
G_H(x,y)-G_{\Lambda_R}(x,y)
=G_H(x,y)P^{xy,\varnothing}_{H,\Lambda_R}
 (x\not\leftrightarrow y\text{ 于 }\Lambda_R).
\]
失败连通蕴含第一条流的选定 backbone 至少到达内顶点边界，不能反向当作事件等价。BS 保留了这个正确的扩大事件。

在第一次边界命中前停止，所有被检查而取消的边都在盒内。前缀保持一致排序、首次命中以及未提前碰到目标的限制。在固定盒上只有有限多个前缀；局部权重比和有限删边相关函数均有自由外盒极限。

对某面的一侧删边图，取关于该面的对称外盒并配对自旋。令未删边侧的自旋为 \(s+t\)，删边侧为 \(s-t\)。每对参考变量在 \((\pm1,0),(0,\pm1)\) 上均匀，所有单项式积分非负；Boltzmann 指数中的 \(ss,tt,st,ts\) 系数亦非负。展开有限指数证明面上点对未删边侧的相关不小于其反射侧。因此可以把每个残余后缀改到外侧反射目标。

反射目标在原盒外，不会被前缀先访问。先在有限外图中重新拼接前后缀，再取外盒极限，所得只是完整反射目标 backbone 和的子族，受对应两点函数控制。由此得到
\[
0\le G(x-y)-G_{\Lambda_R}^{f}(x,y)
\le\sum_{\text{六面}}G(x-y^{\mathrm{image}}).
\tag{RTW5}
\]
边界端点的某个反射项已等于 \(G(x-y)\)，重合端点左侧为零。无须对无限 backbone 展开作质量守恒断言。

本审查完整读取并重建的是固定同伴 BS 的相关证明及指定审查。一次直接读取 Camia–Jiang–Newman 学术机构 PDF 的请求返回 Internal Error；没有声称本审查直接全文读过那篇原论文。其原始 (58) 在采用高维幂律的 (59) 之前这一来源范围，按已完整读取的 BS/指定独审保留；TG/TW 实际数学不以未读页面或失败检索为证据。

### 2.3 同一个场耦合，而非矩阵序

在有限外图上单调耦合 FK 图 \(\omega^-\subset\omega^+\)。预先固定一个非负包络 \(a\)；在每个大簇中，以包络质量最大的一个小簇之公平颜色给大簇上色。不同大簇选用互不相交的独立小簇颜色，故两个自旋边缘均正确。

若小簇包络质量为 \(a_i\)，大簇总质量 \(A\)，最大者为 \(a_k\)，对任意 \(|b_x|\le a_x\) 的复源，有
\[
E(|D_C|^2\mid\omega^\pm)
\le(A-a_k)^2+\sum_{i\ne k}a_i^2
\le A^2-\sum_i a_i^2.
\tag{RTW6}
\]
最后一步使用 \(\sum a_i^2\le Aa_k\)。选择颜色时未使用 \(b\)，所以同一耦合同时覆盖所有受包络支配的源。

取 \(a_x=\rho(x/N)\mathbf1_{|x|_\infty\le\lfloor R/2\rfloor}\)，\(\rho=(1+|u|_2^2)^{-2}\)。其总质量 \(O(N^3)\)，与 \(R/N\) 无关。内半盒的所有反射位移至少为 \(R\)，RTW2–RTW5 因此给包络方差损失
\[
V_\infty(a)-V_R(a)
\le CN^6\chi_R/R^3
\le C\Gamma_N^2 N/R.
\]
对全部 Fourier 频率用同一 \(b_x=a_xe^{-i\xi\cdot x/N}\)，再积分
\((1+|\xi|^2)^{-s}\)，\(s>3/2\)，获得内源的加权 \(H^{-s}\) 比较。

半径 \(2^jN\) 上大小为 \(2^{-mj}\) 的源，其除以 \(\Gamma_N\) 后 \(L^2\) 范数至多 \(C2^{(5/2-m)j}\)。对 \(\rho\) 取 \(m=4\)，外半盒尾的归一化范数为 \(O((R/N)^{-3/2})\)。这个是每个边缘的估计，不需比较耦合后的尾协方差。三角不等式得到 JB4。

先固定 \(N,R\)，再使有限外盒增长。加权原子和对自旋乘积拓扑连续，其确定性尾被 \(\Gamma_N^{-1}\sum_{x\text{在外盒外}}\rho(x/N)\) 控制。因此有限联合自旋律的子序列极限给所需无限原场与有限自由盒的同一场耦合。该次序不需要无限 FK 着色约定。

上述证明没有从逐项 covariance 比较推断 Loewner 比较。JB4、JB16–JB21 是同伴既有结果，本批只重建本次采用范围，不将其认作本批新增定理。

## 3. 有限上侧能量预算

TG 核心在独立审查后给出
\[
\chi^2(\nu_{R,\delta}\Vert\mu_{R,c})
\le \exp\!\left(\frac{\delta^2 t_R}{1-2\delta r_R}\right)-1,
\qquad 2\delta r_R<1.
\tag{RTW7}
\]
\(r_R=\|G_R^{1/2}A_RG_R^{1/2}\|_{\rm op}\)，
\(t_R=\operatorname{Tr}(G_RA_RG_RA_R)\)。\(A_R\) 与中间矩阵可以不定；TG 的证明条件是非负原边系数，保留全部特征值。

\(G_R(x,y)\le C/(1+|x-y|_\infty)\) 给
\(\|G_R\|_{\rm op}\le C(R+1)^2\) 及
\(\operatorname{Tr}G_R^2\le C(R+1)^4\)。另有
\[
\begin{aligned}
t_R
&=\langle A_RG_R,G_RA_R\rangle_{\rm HS}\\
&\le\|A_RG_R\|_{\rm HS}\|G_RA_R\|_{\rm HS}\\
&\le\|A_R\|_{\rm op}^2\operatorname{Tr}G_R^2.
\end{aligned}
\tag{RTW8}
\]
对称性使最后两个 Hilbert–Schmidt 范数相同；这个不等式没有假设 \(A_R\succeq0\)。因此 TW11 成立。

令 \(\eta=\sqrt{\chi^2(\nu\Vert\mu)}\)。在充分小的 \(\delta(R+1)^2\) 下，指数和分母有统一控制，
\[
\eta\le C\delta(R+1)^2,\qquad
\mathrm{TV}(\nu,\mu)\le\eta/2.
\]
同一确定场映射的数据处理使有界观测之差至多
\(2\mathrm{TV}\|F\|_\infty\le\eta\|F\|_\infty\)。再用 JB4 的 \(L^2\) 耦合，恰得到 TW13。方向从基准 \(\mu_{R,c}\) 向 \(\nu_{R,\delta}\)，没有采用上侧无限态的 covariance 上界。

## 4. 固定高矩、带符号源与整个变换

在临界基准下，JB18 的固定源矩界对全实 Schwartz 函数成立：由 GKS 非负关联展开，先移去源系数的符号；对非负源使用完整配对上界或同伴的 Lee–Yang 系数证明。正包络 shell 和必须满足 \(m>5/2\)。这里 \(|f|\) 未必光滑不影响格点求和估计。

对 \(H=\prod_{j=1}^kY(f_j)\)，临界 \(2k\) 阶矩和 Hölder 给
\[
\|H\|_{2,\mu}
\le[(2k-1)!!]^{1/2}C_m^{k/2}
 \prod_jp_m(f_j).
\]
密度 \(L=d\nu/d\mu\) 因而给
\[
|\nu H-\mu H|\le\|L-1\|_{2,\mu}\|H\|_{2,\mu}
\le C_k\eta\prod_jp_m(f_j).
\]
结合 JB20 的 \(X-Y\) 矩比较，证明 TW14。各常数允许依赖固定阶数和固定探针，不宣称随阶数统一的小误差。零场奇数矩为零。

上侧高矩独立由同一个密度计算：
\[
\nu|Y(f)|^{2k}
\le\|L\|_{2,\mu}\,[\mu|Y(f)|^{4k}]^{1/2},
\qquad \|L\|_2=\sqrt{1+\eta^2}.
\]
这给出 TW16 的 \([(4k-1)!!]^{1/2}\)，未假设上侧 variance 被临界 variance 逐项支配。

对 \(H=e^{\sum_jz_jY(f_j)}\)，
\[
\|H\|_{2,\mu}
=[\mu e^{2\sum_j(\operatorname{Re}z_j)Y(f_j)}]^{1/2}
\le \exp\!\left[
C_m\Big(\sum_j|\operatorname{Re}z_j|p_m(f_j)\Big)^2\right].
\]
平方根与指数中的因子相抵后正是 TW17。JB21 支付剩余的临界边界误差。固定 \(N\) 的格点 Schwartz 源绝对可和，自旋有界，故其联合变换 entire；固定复紧集的一致差界允许使用 Cauchy 公式。没有在未证零点空缺区间上求导。

## 5. 全实尺度与取整

设 \(\theta_N=\delta_NN^2\to0\)，\(u_N=\theta_N+N^{-1}>0\)，
\[
R_N=\lceil Nu_N^{-2/5}\rceil.
\]
当 \(N\) 足够大，\(u_N\to0\)，所以 \(R_N\ge4N\)，且
\[
\sqrt{N/R_N}\le u_N^{1/5}.
\]
对 \(N\ge1,u_N\le1\)，
\[
R_N+1\le Nu_N^{-2/5}+2
\le3Nu_N^{-2/5},
\]
于是
\[
\delta_N(R_N+1)^2
\le9\theta_Nu_N^{-4/5}\le9u_N^{1/5}.
\tag{RTW9}
\]
因此温度小性条件最终自动成立，所有固定阶误差趋零。即使 \(\delta_N=0\)，该安排也有定义。证明没有选择实尺度的子序列；\(1/5\) 只是平衡这两个成本的算术指数。

若外部径向定理已给 \(0\le\delta_N\le C/t_N\)，则 \(t_N/N^2\to\infty\) 推出上述条件。此处只是代入一个确定上界，不读取或认证径向定理的其余比较，更不将它自动识别为上侧无限态。

## 6. 强 \(\mathcal S'\) 拓扑与紧性

令
\[
\mathcal H_s=\{T:\rho T\in H^{-s}\},\qquad
\mathcal K_s=\{T:(1+|u|^2)^{-3}T\in H^{-s-1}\}.
\]
\(\mathcal H_s\) 到 \(\mathcal K_s\) 的嵌入在非加权坐标中为
\[
M_h:H^{-s}\longrightarrow H^{-s-1},\qquad h=(1+|u|^2)^{-1}.
\]
用光滑紧支撑截断逼近 \(h\)。每个截断乘法的紧性可由正阶 Sobolev 的局部 Rellich 紧嵌入取对偶得到；尾部乘子及控制 Sobolev 乘法范数所需的有限阶导数一致趋零。因此 \(M_h\) 是紧算子的 operator-norm 极限，嵌入紧。

对任意 Schwartz 有界集 \(\mathcal B\)，
\[
\sup_{f\in\mathcal B}|T(f)|
\le\|T\|_{\mathcal K_s}
\sup_{f\in\mathcal B}
\|(1+|u|^2)^3f\|_{H^{s+1}}.
\tag{RTW10}
\]
右边第二因子有限。这证明 \(\mathcal K_s\to\mathcal S'_\beta\) 对强对偶拓扑连续，不仅是逐个探针的弱连续。

JB16 的 \(\mathcal H_s\) 二阶界给大球外概率 \(O(M^{-2})\)；大球在 \(\mathcal K_s\) 的闭包紧，故临界 \(X,Y\) 场律紧。没有声称相同 \(\mathcal H_s\) 球在自身范数内紧。

上侧场的紧性可由总变差趋零转移。亦可直接用已有 \(L^2\) 密度界核对：若 \(K_M\) 是上述紧闭包，则
\[
\nu(Y\notin K_M)
\le\|L\|_2\sqrt{\mu(Y\notin K_M)}
\le C/M
\]
在本窗口一致成立。这个推导不需要额外的上侧 \(\mathcal H_s\) 四阶矩。

JB4 又给 \(\mathcal K_s\) 和强 \(\mathcal S'\) 中趋零的耦合误差。温度部分虽只给法则 TV，不要求将 \(X,Y,Z\) 全部放进一个统一最优耦合；三角比较足够。紧性与固定探针联合分布的相同极限，确定相同的 \(\mathcal K_s\) 法则及其强 \(\mathcal S'\) 像。具体地，可在可分 Hilbert 空间取可数稠密 Schwartz 探针；它们分离分布，紧集上的坐标映射确定 Radon 法则。故本稿确能转移整个场律，不限于有限维随机变量。

## 7. 纯幂规范的两个方向

记
\[
b_N=cN^{\Delta-3}\Gamma_N>0,\qquad
\Phi_{1/N}=b_NX_N,\quad
\widetilde\Phi_N=b_NZ_{N,R_N,\delta_N}.
\]
这一步恢复同一个固定 \(c,\Delta\)，没有按盒或温度另选常数。

正向采用题面的二阶混合矩收敛和规定 Riesz 二点核，得到
\[
b_N^2=E\Phi_{1/N}(\psi)^2
\longrightarrow
v_\psi=\iint\psi(x)\psi(y)|x-y|^{-2\Delta}\,dx\,dy.
\tag{RTW11}
\]
\(2\Delta<3\) 保证局部可积，固定非零正 \(\psi\) 保证 \(0<v_\psi<\infty\)。因此 \(b_N\) 有界并趋于正数，TW13–TW17 在乘该系数后仍趋零。此处不是仅从任意弱法则收敛未经一致可积性而推断矩收敛；所采用的是题面明确要求的二阶矩收敛。

反向假设作者写明有限盒族已在同一 \(c,\Delta\) 下证明场律和全部混合矩收敛，且参考源方差极限 \(v_\psi\) 非零有限。TW14 与 RTW1 给
\[
E Z_{N,R_N,\delta_N}(\psi)^2=1+o(1).
\]
于是
\[
b_N^2
=\frac{E\widetilde\Phi_N(\psi)^2}
        {E Z_{N,R_N,\delta_N}(\psi)^2}
\longrightarrow v_\psi\in(0,\infty).
\tag{RTW12}
\]
已证比较再将场律、全部固定混合矩和整个变换送回原无限临界态。这个论证没有预先假定 \(\Gamma_N\) 的纯幂渐近，也没有循环使用待转移的原场极限。

对场律的继承使用第 6 节的紧性与有限维唯一性；对 \(k\) 阶矩仅多乘有界 \(b_N^k\)；对固定复紧集把 \(b_Nz\) 放在一个较大的固定紧集。三类极限都分别支付了所需条件。

最后，非 Gaussian、OS、聚类及 Möbius 协变属于极限法则/Schwinger 函数的性质。同一极限继承同一性质是正确条件结论，温度窗口并不独立证明任何一项。

## 8. 证据与剩余范围

本审查没有数学程序，也未运行作者或旧有程序。TG 程序的完整源码和回执另已纯读，不能替代此处的边界、全实尺度及拓扑证明。

读取时一次合并输出截断了同伴 review-boundary-scale.md 的部分文字，随后将该文件单独全文读取补齐。CJN 学术机构 PDF 请求失败已在第 2.2 节说明；未用重复网络尝试代替已有完整证明复核。来源定位、字节身份及真实阅读范围均保留在交接。

窗口比较的是 \(\beta_c+\delta_N\) 下同时增长的真实自由盒。对每个正 \(\delta_N\) 先取无限体积的上侧自由态，不在已证窗口中。没有连续四阶正幅度、纯幂存在性、完整场极限构造或特殊共形协变的新证明。这个 PASS 只使候选后续可以在一个明确原模型族中工作，并知道返回原题场的定量成本。
