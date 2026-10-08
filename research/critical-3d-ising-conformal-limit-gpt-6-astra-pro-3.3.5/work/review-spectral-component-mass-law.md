# 谱混合质量律的完整非作者审查

2026-10-08 UTC。Ising 3.3.5，第十七批。
审查者：`peer_survey_a`。作者：本轮 root。

**结论：PASS。** 对 [完整作者稿](spectral-component-mass-law.md) 的
SL1–SL12、全部九节证明、三阶 Wasserstein 升级及其范围作了完整独立审查。
未发现需要修改数学公式、假设或结论的错误。一处强度截断的措辞已由作者
澄清；最终版本的全部数学内容与初审版本相同。

本审查者没有参与 SL3–SL5 的推导或作者稿写作。本轮此前做过其他 unit 的
只读现状审计，并独立研究了另一份 baseline cooling 反例；这些工作不构成
本稿的作者贡献。此处的 PASS 是书面数学审查，不是形式化认证或原始问题
已解决的声明。

## 1. 被审对象与修订绑定

完整初审稿为 17,292 bytes，SHA-256
`fc13ccd63dce768765ae90d25d43ef9bff7fe33948a491fca9cdd82f59adc5a3`，
原 Git blob 为 `18bc87cfa8709e3991c12e473349ba62e03330e3`。

第 5 节原句中的“取 SHF 和 GX 强度区间的一个共同固定正下界”可能让
区间端点的方向产生字面歧义。审查者建议改成两允许强度上限以下的固定
截断，作者采纳。最终稿为 17,307 bytes，SHA-256
`9019819b109bca82712424c29fe56cdb725e8dfb62d51348117a787cec6410c2`。
实际读取最终文件后，将唯一新短语逆替换成唯一旧短语，所得完整字节的
SHA-256 精确恢复上述初审 hash。因此该改动仅有这一处措辞澄清，没有
悄悄改变公式、来源或数学范围。本审查的 PASS 绑定该最终 hash。

## 2. 输入与原 law

逐项核对了原 law：先按 \(w_aw_bG_{ab}/V\) 抽有序物理端点，再抽一条
\(a\triangle b\) sourced current 和独立 vacuum current，取其完整正
支撑并集的 marked component \(C\)。\(a=b\) 保留物理根，不删除这部分
质量。\(M_R=q(C)\) 没有改成第一条 current 的 odd component、独立
double-vacuum 根簇或四 source collision-conditioned 分量。

采用输入的直接接口核查范围如下；祖先 current 构造和 SQ 包按原发表范围
采用，并未被描述为本轮重新证明。

| 输入 | 本次直接核对范围与作用 |
| --- | --- |
| 本 unit `native-witness-response.md` | 全文中的 NW1–NW10 部分，以及 NW18–NW28 的相关身份和采用范围。特别核对 source normalizer、重复根、零信号删除及 NW7 的似然方向。 |
| 本 unit `deletion-energy-response.md` | DE1–DE7；DE19–DE25 及固定实尺度完整分量 passage。核对三个质量身份、\(J_3\) 的系数六及全实尺度三阶矩上界。 |
| 本 unit `three-pin-response.md` | TE1–TE6、TE18–TE22 与 TE6 的证明收尾。采用的是同一预定 SQ 下 \(J_3\le C\delta_R^{2/3}\)，没有采用一个另外挑选的好尺度集合。 |
| 3.3.3 SHF | 固定提交 `859a3c951396457ab5c9139b4f4fe0d29161fcdc`，`work/strength-homogeneous-fisher-and-subset-prediction.md` 的 SHF16–SHF25 及对应 §§5–8。完整实际预测减确定系数闭线性预测，目标在完整加权系数空间，固定小强度后才取尺度极限。 |
| 3.3.2 GX | 同一固定提交，`work/gaussian-reference-gluing-actual-deletion-likelihoods.md` 的 GX1–GX7 与 GX17–GX21 及对应原 law、完整记录 passage。明确得到 \(E_{\mathcal Q_R}(\Xi_C-1)\) 的真实输出二阶似然上界，而非仅有 Gaussian 参照 KL。 |
| 3.3.2 GE | 同一固定提交，`work/static-exponential-covariance-deletion-tails.md` 的完整 §§1–4，GE1–GE18。重构 weak-\(L^2\) 截断到指数一阶尾、均值敏感二阶矩的推导；无限完整记录的均值和指数矩 passage 另由 GX 承担。 |

这里的输入核对不声称重新审完 SHF/GX 的全部上游证明或其全部历史审稿。
本次完整非作者审查对象是新的谱质量稿及上述精确组合接口。

## 3. 正算子、源向量与零谱

\(G\) 的 covariance 正性给 \(A_R\succeq0\)。离散 Gaussian 的 Fourier
变换非负，乘上 \(G\) 的正谱测度，给中心最大值 \(F_i\le F_0=\lambda\)。
因此对严格正 Schur 向量 \(\sqrt w\)，有
\[
\sum_j A_{ij}\sqrt{w_j}\le\sqrt{w_i}.
\]
对有限支撑向量使用加权 \(2|u_iu_j|\) 不等式，先证
\(\langle |u|,A|u|\rangle\le\|u\|_2^2\)，再延拓给
\(0\preceq A\preceq I\)。这不使用任何两个 covariance 之间的 Loewner
次序。

独立复算得到
\[
\|v\|^2=\lambda W/V=r_R^{-1},\qquad
Av=\sqrt q\,F/\sqrt V,\qquad
\langle v,Av\rangle=1.
\]
故 \(z=A^{1/2}v\) 是单位向量，谱测度 \(\nu\) 确为概率。
若 \(\mu_v\) 是 \(v\) 的谱测度，则
\[
\nu(ds)=s\mu_v(ds),\qquad
\nu(\{0\})=0,
\]
\[
\int_{(0,1]}s^{-1}\nu(ds)
=\mu_v((0,1])
=\|1_{(0,1]}(A)v\|^2\le\|v\|^2.
\]
SL7 因此没有形式上使用 \(A^{-1}\)，也没有把零谱部分的质量错误地
保留下来。小特征值只支付一个明确的逆一阶矩。SQ 上的 \(r_R\ge c_0\)
足够提供统一常数；无需额外假设谱隙或 covariance 唯一极限。

SL8 的因子亦正确：
\[
\int s^k\nu(ds)=\langle v,A^{k+1}v\rangle=\Phi_k/V,
\qquad E(LE)^k=k!\int s^k\nu(ds).
\]
其中 \(E\sim\operatorname{Exp}(1)\)，不是将原几何 law 本身假定为指数律。

## 4. SL3 的符号与完整记录

原 Gaussian 输出的 covariance 为 \(I+tA\)，对任意固定有限 \(t\ge0\)
可逆且逆有界。完整线性预测按 \(L^2\) 闭包定义，完全不要求独立 Gaussian
噪声序列属于 \(\ell^2\)。最小二乘给
\[
P_{\rm lin}(t)/V
=t\langle Av,(I+tA)^{-1}Av\rangle
=\int\frac{ts}{1+ts}\nu(ds).
\]

NW 的零信号删除密度在 \(C\) 内使用纯噪声，其完整二阶似然满足
\(\Xi_C=E_{P_t}D_C^2=1+\chi^2(P^0_{C,t}\Vert P_t)\ge1\)。
实际后验的分量身份因此是
\[
\frac{E\operatorname{Var}(X\mid Y)}V
=E_{\mathcal Q_R}[e^{-tM_R}\Xi_C(t)].
\]
另一方面，同一个后验 variance 是
\[
1-P_{\rm lin}(t)/V-\mathcal A_R(t)/V.
\]
两式相减确切给
\[
\int(1+ts)^{-1}\nu(ds)-E e^{-tM_R}
=\mathcal A_R(t)/V+E[e^{-tM_R}(\Xi_C-1)].
\]
两个误差项同号。对数似然的方向没有交换；没有用相反符号人为消除
\(\Xi_C-1\)。在 \(t=0\) 两侧均为零。

固定 \(R,t\) 的完整观测 passage 也闭合：\(\sum_i\sqrt{q_i}<\infty\)
使
\(h_i=tq_i\sigma_i+\sqrt{tq_i}N_i\) 几乎必然绝对可和，并有每个固定
指数阶的 \(\|h\|_1\) 矩母函数。实际孔洞和完整自旋态的场归一化比均有
\(e^{\pm\|h\|_1}\) 界，故
\[
(r_C(h)/a_C)^2\le e^{4\|h\|_1}
\]
一致于有限 \(C\)。这正是
\(e^{-tq(C)}D_C^2\) 的界。配合原 \(\sum_Cw_C=V\)，支配足以传递
完整分量求和与 Gaussian 积分。原稿没有让这些 fixed-\(R\) 支配常数
在 \(R\) 上保持一致，也没有以 Fatou 将一个上界当作等式。

## 5. 小强度误差确实趋零

对 \(X/\sqrt V\)，SHF 的准确系数范数是
\[
\sum_i\frac{(w_i/\sqrt V)^2}{q_i}=\lambda W/V\le K_0.
\]
所以 \(\mathcal A_R(t)/V\le Ct^3e_R\)。GX19 给的是同一个原
\(\mathcal Q_R\)、同一个完整输出分母与原 \(q\) 下的
\[
E(\Xi_C(t)-1)\le Ct^2(t_0e_R+\delta_R^{1/4}).
\]
乘上 \(e^{-tM_R}\le1\)，并在 \(t\le t_0\) 内取界，得到 SL9 的
\(\epsilon_R=C(2t_0e_R+\delta_R^{1/4})\)。所有常数在预定 SQ 上统一。
\(e_R\to0\) 仅在原 \(\delta_R\to0\) 的假设分支上使用，没有创造或
证明该分支存在。

这里只需要一个真正固定、足够小的正区间。没有把误差解析延拓成
所有强度上的同阶定量界；下一步使用的是极限变换的唯一性。

## 6. 小正区间到移动参照 law

DE 的 \(EM_R\le1\) 使原质量 law 紧；\(\nu_R\) 位于紧的谱区间
\([0,1]\)。对任意子列取共同弱收敛子子列后，SL4 对每个固定
\(0<t\le t_0\) 传递为
\[
E e^{-tM}=\int(1+ts)^{-1}\nu(ds).
\]
右边是独立 \(L\sim\nu\) 与标准指数变量乘积的变换。任意非负有限
随机变量的 Laplace 变换在 \(\operatorname{Re}t>0\) 解析：每个局部
导数均由 \(x^ke^{-ax}\) 的有界性支配。因此一个具有内部聚点的正实
区间已经足以应用解析唯一性。

原稿对测度唯一性的自含说明也正确：对 \(U=e^{-M}\in[0,1]\)，正整数
变换值给所有矩，加上总质量后用多项式逼近确定 law。\(M\) 是有限变量，
所以从 \(U\) 反解没有丢掉无穷远原子。

\(\nu_R\Rightarrow\nu\) 同时给 \(\mathcal E_R\Rightarrow\mathcal L(LE)\)：
对任何有界连续测试，先在独立指数变量上积分，所得是 \([0,1]\) 上的
有界连续函数。由此可反证整个假设分支上的两个移动 law 之间弱距离
趋零，而无需证明任何一个 law 单独全列收敛。

这一步不能直接升级到 \(W_3\)；作者正确地另行支付了第三阶尾。

## 7. 三阶矩与 \(W_3\)

独立复核了 SL10 对 DE5–6/DE24 的转换。\(J_3\) 的来源定义含
\(6\lambda^3V\)，所以 \(\mathcal U_3/V=6J_3\)，不是 \(J_3\) 或
\(3J_3\)。所有重复标签继续在求和中。

\(B_{q,C}\) 不需要半正定；它自伴，故 \(B_{q,C}^2\succeq0\)。由
\(0\preceq A\preceq I\)，有
\[
0\le T_C=\operatorname{Tr}(B_{q,C}^2A)\le\Gamma_C.
\]
固定 \(R\) 的绝对可和权使相关算子迹有定义。

GE 的尾是指数**一阶矩尾**：
\(E[\Gamma1_{\Gamma>x}]\le C_*e^{-c_*x}\)。结合均值 \(m\)，
\[
E\Gamma^2
=\int_0^\infty E[\Gamma1_{\Gamma>x}]\,dx
\le \frac m{c_*}\left(1+\log(C_*/m)\right).
\]
Tonelli 的 integrand 已经含一个 \(\Gamma\)，所以没有额外系数二。
\(m=0\) 时非负性直接给 \(\Gamma=0\)，处理正确。

于是
\[
E[M_R\Gamma_C]\le
\sqrt{EM_R^2}\sqrt{E\Gamma_C^2}
\le\sqrt{2E\Gamma_C^2},
\]
结合 \(ET_C\le m\)、NW 的 \(m\le C\sqrt\delta\) 以及 TE 的同 SQ
\(J_3\le C\delta^{2/3}\)，精确得到 SL11。

在共同弱收敛子子列上，参照三阶矩因谱区间紧而收敛：
\(EZ_R^3=6\int s^3\nu_R(ds)\to6\int s^3\nu(ds)\)。SL11 使原第三矩
也收敛到同一个极限第三矩。这比仅有 \(EM_R^3\le10\) 强。

为补明原稿的尾步骤，令 \(g_K(x)=x^3\wedge K\)。弱收敛给截断矩收敛，
总三阶矩收敛使
\(\limsup E[(M_R^3-K)_+]\) 随 \(K\to\infty\) 归零，再由
\[
x^3\mathbf1_{\{x^3>2K\}}\le2(x^3-K)_+
\]
得到三阶尾一致可积。分位数耦合上的几乎处处收敛和这一尾预算，给
三次距离均值归零。参照亦然，再用 \(W_3\) 三角不等式及子列反证，
SL5 完成。没有第四阶原质量矩的收敛断言。

## 8. 密度、尾部、几何见证与范围

SL7 给 \(L_R>0\) 几乎必然及有限逆一阶矩，故参照密度确为
\[
f_R(x)=\int s^{-1}e^{-x/s}\nu_R(ds),\qquad
0\le f_R(x)\le r_R^{-1}\le K_0.
\]
在每个固定正 \(x\) 上，任意阶微分由
\(s^{-k-1}e^{-x/(2s)}\) 的有界性合法；完全单调性和正区间密度递减
均成立。零点只需逆一阶矩，不能由此断言全部零点导数有限，原稿没有
作这一扩大。

SL12 上界来自 \(L_R\le1\)。下界对 \(1/L_R\) 作 Jensen：
\[
E e^{-x/L_R}\ge e^{-xE(1/L_R)}\ge e^{-x/r_R}.
\]
方向正确。在 \(x=0\)，无零点原子使两端都是一。

由一致密度界，对任意 \(W_1\) 耦合，截断事件
\(\{|M_R-Z_R|>h\}\) 给
\(d_K\le K_0h+W_1/h\)。所以 \(W_3\to0\) 确实推出统一的分布函数
比较。固定后移区间质量变大与递减密度冲突，即使两个区间重叠也成立，
因为它们由同一个长度为 \(h\) 的积分逐点比较。

三条所列违例如果以固定正幅度在所有充分大的原 SQ 上成立，则
\(\liminf\delta_R>0\) 的反证逻辑正确；稿件没有声称证明了任何违例。
离散质量尖峰本身不能替代固定宏观区间的违例。

每个固定 \(R\) 的完整分量空间是有限集合的可数集合，故原 \(M_R\)
law 纯原子；谱指数混合无原子。因此二者固定尺度 TV 距离为一，与
\(W_3\to0\) 不矛盾。没有 current 空间形状耦合、trace 充分性、应力
Ward 闭合、固定纯幂或完整共形极限从中被推出。

独立 spin 族的范围反例也逐式正确：\(\delta=1/n\)、\(M\equiv1\)、
\(A=I\)、\(\nu=\delta_1\)、\(m=1\)、\(J_3=2/3\)。它违反的是新
组合实际采用的 critical SQ 小缺陷控制，而不是 SL5 的完整假设。

## 9. 有限检查与最终判断

全文读取了作者的 `check/spectral-component-mass-law.py`，没有重复执行。
其五类边压缩保留两色 parity 与正支撑：零/零、至少一个正偶计数但
两色皆偶、奇/偶、偶/奇、奇/奇；相应除以 \(\cosh^2 J\) 后的权为
\(1-t^2,t^2,t,t,t^2\)。因此没有把正偶 current 当作缺边。
有序双 source 的 \(a\ne b\) 权含正确的因子二，\(a=b\) 项按各个
marked root 保留。删点 spin covariance 使用零延拓。

脚本独立从 spin 求和计算 \(V,F,G,J_3\)，再与完整压缩 current 的三个
质量身份比较。其有理 resolvent 与偶/奇阶 Taylor 夹逼检查有限 Laplace
差：对 \(e^{-x}\)、\(x\ge0\)，Taylor 余项的符号本来就决定该上下界，
无需假设逐项绝对值已经递减。作者报告的实际运行是五图、44 个原 Gibbs
atoms、781 个边类状态与 15 个严格有理夹逼；本审查只核对代码逻辑及
其声明范围，不把作者运行改记为审查者独立复跑。

这些检查没有分别计算 SL3 的两项误差，也不验证临界 SQ 假设；脚本和
正文均保留这一限制。新定理本身由完整解析组合证明成立。

**最终 PASS：** 原稿在其明确声明的原模型、原 law、原 SQ 假设分支和
极限次序内证明 SL3–SL5 与所列必要条件。唯一建议修订为第 5 节的措辞
澄清，已完成并精确绑定。非高斯原目标仍开放。

## 10. 晚到 MS 归属修订的后续绑定

本节在上述完整数学审查冻结后追加，保留此前全部审查记录。审查者随后
完整读取了固定远端 `9917587321b201b817b3a1730c841a8afab7d2fd` 下
3.3.2 的 MS 主稿和完整独审；实际时间、源身份及与 SL 的直接重合见
[晚到来源记录](../input/batch17-late-screen.json)。MS 已在研究提交
`877cf23794e384eadc7dc4a896eba26bdcf9388e` 先发表同一原质量 law 的
谱指数混合及 \(W_3\) 结论。本稿应保留为同期独立推导，不能将该中央
定理申领为本 unit 首次结果；这项归属判断不追认 MS 为本轮早先冻结
SL 证明的前提。

作者随后只改写顶部简介、加入明确的 MS 先发表归属段，并调整第 2 节
贡献措辞。审查者直接回读这些改动；其表述准确区分先发表结果、本轮
独立重构和后续 NPG 过程连接。最终作者稿为 18,319 bytes，SHA-256
`f1520539637c6f3a0e872f49a99c0e94822c0419112a2ed1e7b385f19c286342`。
将这三处文字改动按明确旧句逆替换，完整字节精确恢复本审查原先绑定的
17,307 bytes、SHA-256
`9019819b109bca82712424c29fe56cdb725e8dfb62d51348117a787cec6410c2`。
因此没有数学公式、原 law、估计或假设的变更。

原数学 PASS 对这一最终归属版本继续有效。本次只核读来源归属修订和
精确版本映射，没有重跑已充分完成的有限程序，也没有把这些字节核验
记成又一次完整数学独审。以上较早章节的“新组合”措辞记录当时的审查
范围，不构成现在已被晚到来源纠正的优先权主张。
