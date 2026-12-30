# 第102批：实际后验四阶张量的全有限强度控制

2026-10-09 UTC，**Ising 3.3.3**。接续第101批实际提交 [ed22ecde](https://github.com/TheorySwampland/ising-model/commit/ed22ecdeca7b5bc0ad36ad5cde4c2b12efe612e0)。本批采用 [PAT 完整正文](../../../../../work/posterior-appell-transfer-and-all-strength-tensors.md)和[完整非作者审查](../../../../../work/review-posterior-appell-transfer-and-all-strength-tensors.md)，审查结论 PASS、零必修。它将原实际后验四阶张量的消失从第100批的小强度区间推进到每个固定有限强度区间；完整 bulk 记录另有大强度尾控制。**原始非高斯共形全标度极限仍 OPEN。**

这里控制的是同一真实输出法则下、整个有序三指标四阶累积量张量的平方范数。它没有把绝对趋零升级为初始 \(J_3\) 的线性相对界，也没有证明所假设的 Binder 缺陷趋零分支存在。

## 1. 原题、实验与精确结论

完整题面仍要求原临界零场自由最近邻 Ising 模型、固定 \(1/2<\Delta_\sigma<1\)、固定非零纯幂归一化，在全部实 mesh 上收敛为唯一非零温和随机场及全部 Schwartz 混合矩，并同时满足非 Gaussian 性、指定 OS／聚类、分离点光滑核与完整可容许 Möbius／SCT 协变。本批不替换这些联合量词。

保持原完整 Gaussian 源与归一化
\[
 w_x=e^{-|x|^2/(2R^2)},\quad
 X=\sum_xw_x\sigma_x,\quad V=EX^2,\quad
 \lambda=(G*w)_0,\quad q_x=w_x/\lambda,\quad s_x=\sqrt{q_x}\sigma_x.
\]
观察为原单副本
\(Y_{t,I}=(\sqrt t\,s_i+N_i)_{i\in I}\)，
\(I\) 是确定性有限窗口。源 X 不随 I 截断。定义
\[
 \mathcal Q_{4,R}(t;I)=\frac1{6V}
 E\sum_{i,j,k\in I}
 \left|\kappa_4(X,s_i,s_j,s_k\mid Y_{t,I})\right|^2.
\]
所有有序指标及重复物理位置保留；平均在真实输出法则下。第100批 PFT 已证明其完整记录版本由强张量极限给出，而不只保留一个未识别的下极限。

| 结论 | 精确适用范围 |
|---|---|
| \(\mathcal Q_4(t;I)\le864\)，完整记录亦同 | 每个实 \(R\ge1\)、每个有限 \(t\ge0\)、所有确定性有限 I；不要求缺陷趋零 |
| \(\sup_{0\le t\le T,I\ {\rm finite}}\mathcal Q_4(t;I)\to0\) | 每个固定有限 T；原已指定的同一 SQ 分支上 \(\delta_R\to0\) |
| \(\sup_{0\le t<\infty}\mathcal Q_4^{\rm all}(t)\to0\) | 同一假设分支；只对完整 bulk 记录 |
| 显式大强度尾 | \(\mathcal Q_4^{\rm all}(t)\le864\lambda W/[V(t+1/2)]\)，\(W=\sum w\)，\(t>0\) |

有限窗口可随 R 或 t 确定性变化。最后一行依赖完整 bulk 的线性估计器，不能给任意部分窗口的全强度趋零。整个讨论没有一个 \(t=\infty\) 的观察实验。

## 2. 原协方差与真实反向核

令
\[
 K=\sqrt q\,G\sqrt q,\qquad u_i=\sqrt{\lambda w_i},\qquad X=u\cdot s.
\]
原两点函数的正谱测度和 Gaussian 的非负 Fourier 变换给
\((G*w)_x\le\lambda\)。非负 Schur 比较因此在每个实 R 上证明 \(0\preceq K\preceq I\)，并有 \(V=\langle u,Ku\rangle\)。

有限实际后验只给原自旋加上真实观测产生的实外场。DSS／FKG 逐项比较，加上对 signed 向量先取绝对值的二次型估计，给
\[
 0\preceq\operatorname{Cov}(s_I\mid Y_\rho)\preceq I,\qquad
 -\nabla^2\log p_\rho
 =I-\rho\,\operatorname{Cov}(s_I\mid Y_\rho).
\]
这不声称后验协方差矩阵在 Loewner 意义下小于 \(K_I\)。当 \(\rho>1\) 时，后一式的下界 \(1-\rho\) 可以为负。

固定 \(0<h<1\)、\(\rho=t+h\)，用同一信号构造强记录 \(Z=Y_{\rho,I}\) 与弱记录
\[
 Y=\sqrt{t/\rho}\,Z+\sqrt{h/\rho}\,N'.
\]
实际反向条件密度是
\[
 \pi_y(dz)=
 \frac{p_\rho(z)\,\phi_{(h/\rho)I}(y-\sqrt{t/\rho}\,z)}
 {p_t(y)}\,dz.
\]
保留真实分母后，反向势能曲率恰满足
\[
 \frac{\rho(1-h)}h\,I
 \preceq-\nabla_z^2\log\pi_y
 \preceq\frac{\rho}h\,I.
\]
因此 Poincaré 常数 \(c_h=h/[\rho(1-h)]\) 对每个有限 t 都可用，且不随维数或观测值增长。即使正向输出不再强 log-concave，反向核仍有这项正曲率。

## 3. Appell 张量比较与正确的源校正

对一个固定反向核，写 \(U=Z-EZ\)、\(C=EUU^T\)、\(m_{ijk}=EU_iU_jU_k\)。采用
\[
 A_{ijk}=U_iU_jU_k-C_{ij}U_k-C_{ik}U_j-C_{jk}U_i-m_{ijk}.
\]
对任意对称张量 H，其多项式收缩 \(P_H=\sum H_{ijk}A_{ijk}\) 的值、梯度与 Hessian 都有零均值。连续三次 Poincaré 得
\[
 E P_H^2\le36c_h^3\|H\|_{\rm HS}^2.
\]
再用
\(E[gA_{ijk}]=\kappa_4(g,Z_i,Z_j,Z_k)\)
及张量对偶，得到
\[
 \sum_{ijk}|\kappa_4(g,Z_i,Z_j,Z_k)|^2
 \le36c_h^3\operatorname{Var}_{\pi_y}(g).
\]
这是完整张量算子界；没有逐项相加产生的窗口维数因子。

关键是选择实际强端目标，令
\[
 d=E[s_IX],\quad b_t=(I+tK_I)^{-1}d,\qquad
 X^\star=X+h\,b_t\cdot s_I.
\]
其强端最佳线性系数正好是 \(\sqrt\rho\,b_t\)。设
\[
 g_{\rho,I}(X^\star)=
 E[X^\star\mid Z]-\sqrt\rho\,b_t\cdot Z.
\]
实际 Gaussian 条件均值与 Markov 塔式给
\[
 E[g_{\rho,I}(X^\star)\mid Y]
 =E[X\mid Y]-\sqrt t\,b_t\cdot Y.
\]
这个源校准与 peer335 PM7–10 已发表的终端校准是反向参数化的同一个恒等式，PAT 明确归功于 PM；本批的新步骤是把它与反向核、Appell 估计和已支付的目标类连接。

对弱记录作三阶导数并保留所有 t、\(\rho\)、h 因子，最后除以原 \(6t^3V\)，得到
\[
 \boxed{\mathcal Q_{4,R}(t;I)\le
 C_h\,\frac{\|g_{\rho,I}(X^\star)\|_2^2}{V},
 \qquad C_h=\frac6{h^3(1-h)^3}.}
\]
右边是校正源在真实强实验中的非线性相对于最佳线性的预测增益。它不是更换成一个参考 Gaussian 输出的范数。

由 \(K^2\preceq K\) 得 \(\|d\|^2\le V\)；两个嵌套投影的差是收缩，故 \(\|g_{\rho,I}(X^\star)\|_2\le(1+h)\sqrt V\)。取 h=1/2 即得全实尺度、全有限强度的常数 \(384(3/2)^2=864\)。

## 4. 怎样真正付清校正源的预测增益

旧 UT4 已在同一 SQ 缺陷趋零分支上证明
\[
 \eta_R(B,M)=
 \sup_{\substack{|b_i|\le Bw_i\\0\le D\le MI}}
 \frac{\|E[X_b\mid Y_D]-\widehat X_b(D)\|_2^2}{V}
 \longrightarrow0
\]
对每个固定有限 B、M 成立。目标与观察 profile 可随 R 变化，但都是确定性的；始终用原 V。PAT 不假设真实逆算子直接保留所需的逐点源包络，而是实际支付它的逼近误差。

对 \(0\le t\le T\)，用
\[
 p_{n,t}(x)=\frac1{1+t}
 \sum_{k=0}^n\left(\frac t{1+t}\right)^k(1-x)^k,
 \qquad r_T=\frac T{1+T}
\]
逼近 \((1+tx)^{-1}\)。在 \(x\in[0,1]\) 上误差不超过 \(r_T^{n+1}\)。非负 K 与 \(K_Iu_I\le u_I\) 又给
\[
 |(I-K_I)^kd|\le2^ku_I.
\]
因此对应的近似源 \(X_n^\star\) 有确定性包络
\[
 |w_i^{(n)}|\le B_nw_i,\qquad
 B_n=1+h(2^{n+1}-1),
 \quad
 \|X_n^\star-X^\star\|_2/\sqrt V\le h r_T^{n+1}.
\]
这真正落在 UT 的已付目标类内。残差投影收缩于是给统一的定量接口
\[
 \boxed{\sup_{0<t\le T,I\ {\rm finite}}\mathcal Q_{4,R}(t;I)
 \le C_h\left[
 \sqrt{\eta_R(B_n,T+h)}+h r_T^{n+1}\right]^2.}
\]
先固定 n、T、h，沿原分支取 R 极限；再令 n 增大。不能让 \(B_n\) 随 R 增大后，继续冒用 UT 对固定 B 的定理。这个次序证明定性趋零，却没有给固定幂次的缺陷率或 \(C_\tau J_3\)。

## 5. 完整记录、零强度与大强度尾

有限外场先进入真实自由盒极限，完整源再用确定性可和尾恢复。固定 R、I 时，实际有限 Gaussian 混合的连续性处理 \(t=0\)；不要求一个关于 R、I 的统一连续性率。

完整记录使用 PFT 的 \(L^2(\Omega;\ell^2)\) 强张量收敛。先固定 R 再穷尽 I，完整平方范数才得以正确通过；没有将坐标收敛误当成范数收敛或逆向使用 Fatou。

大强度尾另用真强端源的 \(\ell^2\) 极限
\[
 c_I=h(I+tK_I)^{-1}P_IKu
 \longrightarrow c=h(I+tK)^{-1}Ku.
\]
有界自旋级数算子和两种递增投影的强收敛支付移动目标 \(X+c_I\cdot s\) 的极限。此处不要求极限源仍有逐点 Gaussian 包络，也不在这里调用 UT。

令 \(a=u+c\)，取 h=1/2 时 \(\|a\|\le(3/2)\|u\|\)。完整 bulk 的实际线性估计器
\[
 \rho^{-1/2}a\cdot Y_\rho
 =a\cdot s+\rho^{-1/2}a\cdot N
\]
具有均方误差 \(\|a\|^2/\rho\)。它是收敛的普通 \(L^2\) Gaussian 级数。代入已证传输即得
\[
 \boxed{\mathcal Q_{4,R}^{\rm all}(t)
 \le864\,\frac{\lambda W}{V(t+1/2)}.}
\]
同一 SQ 的 \(\lambda W/V\) 有界；固定 T 的区间由第4节支付，t>T 的尾由此支付，按“先 R、后 T”的顺序得完整记录的全有限强度趋零。部分窗口未必允许这个估计器，因此不继承该结论。

## 6. 已解决的接口与保留的缺口

PFT 已解决完整张量存在与小强度预算；本批解决其任意固定有限强度区间及完整 bulk 全有限强度预算。旧 UT 已解决相应标量预测增益，不把该标量结论重复当新定理。PM 的源校准也保持原归属。

本批仍没有证明：

- 原始固定纯幂幅度、全实 mesh 唯一场与全部混合矩、非 Gaussian 性或完整共形协变。
- 同一 SQ 上存在 \(\delta_R\to0\) 的分支，或反过来排除该分支。
- PF18 的线性初始 \(J_3\) 相对界，或大强度仍保持 PFT 原 \(e_R\) 率。
- 自然 microscopic-plane 校准、任意 informative hard-pin 后验或适应性查询的同一张量结论。
- 实际 native/current 费用的上界或正捕获下界。
- 任意部分窗口上的全强度一致趋零。

同期同 unit 的 [RG／BS／RH 报告](https://github.com/TheorySwampland/ising-model/blob/483e944cbb64f1b2b912c506ec8faacc7e53479d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-gaussian-interface-2026-10-09.md)已经区分 quotient 与 raw，并给出采用 PFT 的中心化 Hessian 接口。Root 完整读该报告202 LF，只按报告范围记录；它不是 PAT 的隐藏前提，也不凭报告给全部 RH 证明增加审稿票。后续可按其精确接口继续接入本批结果。

## 7. 作者、独审、来源与实际发布

PAT 新作者是 retained_profile_continuation。完整非作者审查由 native_query_intake 完成，覆盖 PAT1–23、所有未编号论证、真实法则、分母、重复指标与全部限序，PASS、零必修。Root 只作任务／来源导航及装配阅读；作为旧 UT／PFT 的共同作者，不新增独审票。

作者两件原串为260／324 LF，实际冻结回读完成于02:25:58 UTC。独审主稿287 LF的完整语义回读完成于02:43:07；两审件整串再次核同于02:46:35，971 LF元数据的完整语义回读于02:46:53完成。Root 随后完整读入作者与审者四件共1842 LF；没有把他人的全文阅读转记为自己的来源阅读。

[四件精确原串](../../../../all-strength-posterior-tensor-intake/frozen-manuscripts.json)保留每一个旧字符；规范正文只在 H1 后新增两 LF 导航，整个逆操作与全部 display 逐字一致。[来源账本](../../../../all-strength-posterior-tensor-intake/source-identities.json)和[采用审计](../../../../all-strength-posterior-tensor-source-audit.md)区分作者、审者、root 的完整／选读与复用。

Native 本轮完整读 UT、PFT、PF 三对主稿与独审及 PM 报告共1869 LF；PM 主稿1–225／857与审稿1–122／332为选读。作者自己的新读／复用范围另列。Root 新读 UT296 LF，UT 完整审稿本轮只有实际取回与身份核对，不冒称本轮全读；PFT 的共同作者阅读与既有独审保留原范围。Root 与审者各自亲开 [DSS v3](https://arxiv.org/html/2107.09243v3) 核对有限设置、外场／pin 含义、Theorem 1.1、Corollary 1.3及非单调性警示，不冒称整篇归纳证明重审。采用版本以2022年的 v3 banner 为准，不以 HTML 生成日期改变定理版本。

准备基线是第101批实际已验证的 ed22ecde／真树 ecf0cb6b37ad712cd8edd2dc30bb46ec80f3dcc5（7980条，无截断）。仅本 unit 的11个明确路径改变，其中三个导航是纯插入；所有同行、同 unit 并发数学稿、来源档案和旧导航字节保留。最终依新鲜实际父树、非强制 expected_sha 和完整 immutable 回读确定实际发布事实，不在本报告预填成功。

[第101批实际回执](../../../../publication-batch101.json)记录已经发生的17文件、1502531字节完整回读，以及真正父提交与完整树。当前批次只有成功后才生成自己的后续回执。数学工作仍按原模型的明确缺口继续推进。
