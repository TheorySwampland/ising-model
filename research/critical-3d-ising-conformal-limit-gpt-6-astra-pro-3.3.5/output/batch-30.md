# 第 30 批：原 Gaussian 重复切片下界与任意有限图后验控制

2026-10-09 UTC。Ising 3.3.5；作者：root。本批采用的数学主稿与两段新增短证明均已获完整独立审阅。自然第 30 批接续已发布第 29 批；开发缓存 32、33 分别映射为本批的 CS、SL 两份主稿，不另设 research unit。

本批在原指定模型中得到完整四阶平方能量的显式下界，并据此把已付的相对三阶响应与可观测校准预测推进到 \(t_R\min(\lambda_R^2,W_R)\to0\)，特别是 \(t_RR^3\to0\)。另外，任意有限铁磁图现在有实际 Gaussian 后验张量预算；其常数仍显式依赖观测数。本报告还给出两段新短证明：原实验同一噪声上的相对三阶近似，以及利用新初始能量下界改进已有观测尾预算。

**原始“三维临界 Ising 模型的非高斯共形标度极限”仍为 OPEN。** 下述有限图常数、随尺度衰减的能量下界和观测截断精度，均不能替代原题要求的固定正非高斯幅度。

## 1. 原题、已发布基线与本批写入边界

[原题](../input/problem.md) 固定 \(\mathbb Z^3\) 最近邻临界自由态 \(\mu_{\beta_c}^{\mathrm f}\)，要求存在固定 \(\Delta\in(1/2,1)\)、\(c>0\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
沿全部实数网格 \(a\downarrow0\) 在分布空间收敛，同时有全部混合实 Schwartz 矩收敛、非高斯性、指定的 OS/聚类与分离点光滑相关核、纯幂二点函数，以及同一极限场的完整 admissible Möbius/SCT 协变。这是一个完整合取目标，指数与幅度本身也是待证结论。

直接基线是[第 29 批](batch-29.md)的实际提交 [96ba7624f113684ccb593facf70e3261f019304d](https://github.com/TheorySwampland/ising-model/commit/96ba7624f113684ccb593facf70e3261f019304d)。其实际父提交为 5529b376b2298f489d2c5f0fec5fdd0cb1dcb665；非强制 expected-parent 更新于 05:47:11 UTC 返回成功。随后 13 个变更文件的不可变原文共 1,369,181 字节，与本地 UTF-8、LF、SHA256、Git blob 全部一致。own 树 f42a73bc14fd329d4ce259a3945857b461a1d62d 有 519 blobs、6 directories、525 entries；506 个旧非导航正文及所有其他 unit 保持。05:48:33 UTC 的读回后 main 仍精确为该提交。完整实际回执将纳入本批 [source](../input/batch30-source.json)；这不是预写第 30 批成功。

本批只写当前 unit。其他 unit 只读，地位相等。第 22 批全 unit 来源审计继续作为历史基线；之后的完整树清单是并发与目录核对，不冒充再次全读每个 unit 的所有证明。旧会话后台是否彻底终止、未发布内容是否恢复，仍不能由这些树相等事实确定。实际发布须再次核对完整 own 树，保护所有旧正文，并使用实际父提交上的非强制预期值更新。

## 2. 本批采用的主稿与独立审阅

| 对象 | 本批作用 | 精确作者正文 |
|---|---|---|
| [SL：原完整 Gaussian 重复切片](../work/original-repeated-slice-response.md) | SL1–26 是原模型下界、完整与有限观测的响应；SL27–33 单独记录较差候选证书及其条件比较 | 25591 B / 407 LF；SHA256 05b673c1646d7d1944af694dbfd9c28226a16154d9c955c9fc3aeec668115064 |
| [CS：有限图复数场后验预算](../work/complex-strip-posterior-budget.md) | CS1–31 是任意有限铁磁图的复域、累积量、实际后验与观测数依赖 | 22708 B / 376 LF；SHA256 af6be114f0b5f1fb2401c7fe914737f3223253f4d3378cf1e45062612b54424b |

[CS 完整独审](../work/review-complex-strip-posterior-budget.md)由 complex_strip_review 给出，完整覆盖 CS1–31 及所有未编号论证，PASS 且无必须修正；24337 B / 208 LF，SHA256 78e0c28752297c2383def2cbea5892fb244531d50ce0b7a88138b83363ac458b。[SL 完整独审](../work/review-original-repeated-slice-response.md)由同一非作者分别完成，完整覆盖 SL1–33 与未编号论证，PASS 且无必须修正；29054 B / 279 LF，SHA256 337305d0a58fb7c3d7ee792a175d08316251258c73dfc26e64d4def04d09869d。两份是各自正文的一张完整票。

两份正文作者均为 complex_strip_author 与 root。root 的研究方向、公式核算和报告组合是实质作者贡献，不计独审。各局部条件审计也不替代整稿票。两份完整独审必须分别覆盖各自冻结正文；CS 的票不能自动覆盖使用它的 SL 附节。本文 §5–6 是 root 的新短证明，另交报告审阅者完整检查。

## 3. 原模型新增：保留完整重复指标切片

### 3.1 同一原源、校准和能量

在原自由态中，对每个实数 \(R\ge1\)，沿用
\[
 \begin{gathered}
 w_i=e^{-|i|^2/(2R^2)},\quad W_p=\sum_iw_i^p,\quad W=W_1,\quad
 X=\sum_iw_i\sigma_i,\quad F_i=E[X\sigma_i],\\
 \lambda=F_0=\sum_iw_iG(i),\quad V=EX^2,\quad
 q_i=w_i/\lambda,\quad a_R=\min(\lambda^2,W),\\
 \mathcal T_0=\sum_{i,j,k}q_iq_jq_k
       \kappa_4(X,\sigma_i,\sigma_j,\sigma_k)^2,\qquad
 J=\mathcal T_0/(6V).
 \end{gathered}
 \tag{B30.1}
\]
求和保留所有有序物理指标及重合项。原 Gaussian 比较给
\(\lambda w_i\le F_i\le\lambda\)、\(V\le\lambda W\)、\(W_p\ge p^{-3/2}W\)（\(p\ge1\)）。其中下侧 cosh 是 peer 3.3.4 SR20；所有正实半径的 Poisson 比较是 SR21；上侧原协方差谱测度论证已在 own FD/RC 采用。没有将这些平移不变结论移植到任意删除域。

旧 [NL6](../work/three-pin-native-link.md) 已有
\(\kappa_4(X,\sigma_i,\sigma_i,\sigma_k)=-2F_iG(i-k)\)。本批新增的是它的完整 Gaussian 求和。只保留一次 \((i,i,k)\)，令
\(\mathcal B_R=\sum_z w_zG(z)^2\)，得到
\[
 \boxed{\quad
 \mathcal T_0\ge\frac4\lambda
   \sum_{i,k}w_i^4w_kG(i-k)^2
 \ge\frac{4W_5}{\lambda}\mathcal B_R,
 \qquad
 J\ge\frac{2W_5\mathcal B_R}{3\lambda V}.
 \quad}
 \tag{B30.2}
\]
第二步使用整个格点和的反射恒等式
\(\sum_i w_i^4w_{i+z}=w_z\sum_iw_i^5\cosh(i\cdot z/R^2)\ge w_zW_5\)。非负项由 Tonelli 合法重排；没有多算三个重复位置，也没有把有限窗当成完整对称格点和。

原点项与加权 Cauchy 给 \(\mathcal B_R\ge\max(1,\lambda^2/W)\)，因此
\[
 \boxed{\quad
 J\ge\frac{2W_5}{3W}\max(\lambda^{-2},W^{-1})
 \ge\frac{2}{3\,5^{3/2}a_R}
 \ge\frac{2}{3\,5^{3/2}C_1}R^{-3},
 \quad C_1=(1+\sqrt{2\pi})^3 .
 \quad}
 \tag{B30.3}
\]
这是全实数 \(R\ge1\) 的原量下界，无 CS、IR 或临界纯幂前提。它主要利用微观重合指标，仍随尺度衰减。

### 3.2 已付响应的直接改进

保持原完整观测 \(Y_i(t)=\sqrt{tq_i}\sigma_i+Z_i\)。令 \(M_t=E[X\mid Y(t)]\)、\(L_t\) 为原最佳线性预测，\(N_t=E|M_t-L_t|^2\)。沿用 CV 的
\[
 B_{\rm cub}(t)=(1+t)^3+2t^3,\quad
 c(t)=\frac{(1-t)^2}{B_{\rm cub}(t)},\quad
 \alpha_t=\frac{1-t}{B_{\rm cub}(t)},\quad D_R=2/J.
\]
CV 的完整观测构造给出实际协方差正规序三次式 \(H_t\)，以及可观测预测
\(\widetilde X_t=L_t-\alpha_t t^{3/2}H_t\)。SL22–24 将已有 CV 上界中的 \(2t/J\) 付为
\[
 \boxed{\quad
 c(t)\le\frac{N_t}{t^3VJ}
 \le1+tD_R\le1+3\,5^{3/2}t a_R,\qquad
 \frac{E|M_t-\widetilde X_t|^2}{t^3VJ}
 \le5t+3\,5^{3/2}t a_R,\quad 0<t<1 .
 \quad}
 \tag{B30.4}
\]
所以任意变化的原实数尺度与强度只要满足
\[
 t_Ra_R\longrightarrow0
 \tag{B30.5}
\]
就有相对响应比趋于一、该校准预测相对平方误差趋于零；正的 \(J\) 可以同时趋零。\(t_R\lambda_R^2\to0\) 或 \(t_RW_R\to0\) 各自充分。由 \(W_R\le C_1R^3\)，\(R\to\infty\) 时 \(t_RR^3\to0\) 是简明充分条件。旧 CM 单原点加 CV 只直接给 \(t_RR^9\to0\)，全对角给 \(t_RR^6\to0\)。这比较的是已付充分条件，不是最优阈值。

任意有限 \(I\) 则单独使用
\[
 J_I\ge\frac{2W_{5,I}}{3\lambda V},\qquad
 W_{5,I}=\sum_{i\in I}w_i^5.
 \tag{B30.6}
\]
对原观测立方体 \(I_L\)、\(L\ge2R\)，SL17–18 给
\(W_{5,I_L}/W\ge b_*=5^{-3/2}-e^{-5}>0\)，从而 \(J_{I_L}\ge2b_*/(3\lambda^2)\)。相应有限窗的误差除以 \(J_I\)，不能改名成完整 \(J\)。空 \(I\) 不形成 \(J_I\)-比值。源 \(X,\lambda,V\) 在这些窗口中始终是原完整对象。

## 4. 任意有限铁磁图：实际后验预算已经成立，观测数成本仍在

CS 固定任意有限零场 pair-ferromagnet、有限非负耦合、原非负源 \(w\) 与率 \(q\)，设 \(F=G_0w\)、\(I_*=\{i:q_i>0,F_i>0\}\)、\(n=|I_*|\)。记 \(\mathcal T_q(h;b)\) 为同一原图在真实物理场 \(h\) 下、确定性源 \(0\le b\le w\) 的有序四阶平方张量。CS6 给
\[
 \boxed{\qquad
 \mathcal T_q(h;b)\le\frac{441}{4}n^2\mathcal T_q(0;w)
 \quad\text{对所有实场 }h .
 \qquad}
 \tag{B30.7}
\]
这一点态结论不要求 source adaptation 或 \(\rho\) 上界，故也覆盖每个有限强度的实际 Gaussian 输出平均。它不是逐项 \(|\kappa_{4,h}|\) 对相应 \(|\kappa_{4,0}|\) 的相对界。

若另有原适配 \(q_iF_i\le w_i\)，CS8–9 给
\[
 \begin{gathered}
 E\,\mathcal T_q(h(u);b)\le[1+\varepsilon_n(u)]^2\mathcal T_q(0;w),
 \qquad \varepsilon_n(u)=\frac{283}{2}n^2\sqrt{u+u^2},\\
 [1-\varepsilon_n(u)]_+^2\mathcal T_q(0;w)
 \le E\,\mathcal T_q(h(u);w)
 \le[1+\varepsilon_n(u)]^2\mathcal T_q(0;w).
 \end{gathered}
 \tag{B30.8}
\]
实际场严格为
\(h_i(u)=\sqrt{uq_i}Y_i(u)=uq_i\sigma_i+\sqrt{uq_i}Z_i\)，不是一个另造的随机场律。\(F_i=0\) 坐标用场导数恒零处理，不能把适配中的 \(0\le0\) 误除成 \(q_i\le1\)。全部结论允许零耦合、重复标签、观测子集；归一化只在原 \(V_w>0\) 下进行，\(J=0\) 直接由有效观测集为空处理。

证明用 Ding–Song–Sun v3 Corollary 1.3 的任意实场逐项协方差比较，并重新证明复数场的两副本分子分解。虚部 \(\ell^1\) 范数至多 \(1/2\) 时，分母至少 \(7/8\)；不一致集上的零场正高温展开给
\(|\operatorname{Cov}_z(\sigma_x,\sigma_i)|\le(64/49)G_0(x,i)\)。独立辅助变量的 Cauchy 估计保留重复物理指标，给四阶、五阶常数 \(21,283\)。最后以原对角 \(-2F_i\) 支付张量和
\(S\le n^2\sum_iq_i^3F_i^2\)，再在真实输出上取 \(L^2\) 范数。该过程不对一个实场不等式直接求导，也不假设高阶混合累积量符号。

特别地，
\[
 n\le4\quad\Longrightarrow\quad
 E\,\mathcal T_q(h(u);b)\le1764\,\mathcal T_q(0;w)
 \quad\text{对每个有限 }u\ge0 .
 \tag{B30.9}
\]
它包括四点全观测正四环以及任意有限隐藏图。第 29 批的四环二元树表示障碍因此仍只是表示障碍。固定 \(n\) 的小强度相对控制已付；当 \(n\) 增长时，本证明保留 \(n^2\) 或 \(n^2\sqrt u\) 成本。此处没有新增原无限态、完整观测的 CS 极限传递，更没有从这份有限图证明读出无尺度成本的结论。

## 5. 新短证明 A：原完整记录与同一噪声的相对三阶近似

本节只组合已付 CV 完整观测接口与 SL 下界。保留 B30.1–5 的原模型，令
\[
 d_{ijk}=-\kappa_4(X,\sqrt{q_i}\sigma_i,\sqrt{q_j}\sigma_j,\sqrt{q_k}\sigma_k).
\]
在原自旋与同一独立 Gaussian 噪声的联合空间，定义纯噪声三次式
\[
 H_Z=\frac16\sum_{i,j,k}d_{ijk}
  [Z_iZ_jZ_k-\delta_{ij}Z_k-\delta_{ik}Z_j-\delta_{jk}Z_i],
 \qquad EH_Z^2=VJ .
 \tag{B30.10}
\]
这是完整有序核的第三 Gaussian chaos，沿有限坐标限制在 \(L^2\) 中收敛；\(\sum d_{ijk}^2=6VJ<\infty\)。CV 的同一记录构造另外已经给出
\[
 \|H_t-H_Z\|_2\le\sqrt{B_{\rm cub}(t)-1}\sqrt{VJ}.
\]
所有这些对象依赖同一个 \(R\)。不要求不同尺度之间已有一个固定极限核。

由 SL21 的校准误差、三角不等式以及 \(EH_Z^2=VJ\)，
\[
 \boxed{\quad
 \frac{\|t^{-3/2}(M_t-L_t)+H_Z\|_2}{\sqrt{VJ}}
 \le
 \sqrt{tD_R+1-c(t)}
 +\alpha_t\sqrt{B_{\rm cub}(t)-1}
 +|1-\alpha_t|.
 \quad}
 \tag{B30.11}
\]
证明时直接写
\[
 t^{-3/2}(M_t-L_t)+H_Z
 =[t^{-3/2}(M_t-L_t)+\alpha_tH_t]
   +\alpha_t(H_Z-H_t)+(1-\alpha_t)H_Z .
\]
第一项的平方范数至多 \(V[2t+(1-c)J]\)，后两项使用上述 CV 噪声比较和纯噪声范数。只除以严格正的原 \(VJ\)，没有用更小窗口的能量替换它。

特别地，B30.11 的右边至多
\[
 \sqrt{3\,5^{3/2}t a_R+5t}
 +\alpha_t\sqrt{B_{\rm cub}(t)-1}+|1-\alpha_t|
 \longrightarrow0
 \quad\text{若 }t a_R\to0 .
 \tag{B30.12}
\]
这里 \(a_R\ge1\) 自动保证 \(t\to0\)，所以后两项也消失。结论允许实数尺度任意变化、\(J\to0\)，但纯噪声三次式一般不是 \(Y\) 的可观测函数；实际可观测预测仍是 \(\widetilde X_t\)。这不选出一个固定噪声极限律，也不证明原场的非高斯标度极限。\(t=0\) 只保留零未归一化误差，不定义上述含负幂的比值。

## 6. 新短证明 B：用重复切片支付已有观测尾预算

本节的 CM 专指 own [complete-moving-posterior-budget](../work/complete-moving-posterior-budget.md)，不是 peer 3.3.6 的 critical-mixture。沿用其原完整 Gaussian 源、率、窗口依赖终端校准与原 \(V\)。令 \(Q=W/\lambda\)、\(Q_{\rm tail}=W_{\rm tail}(I)/\lambda\)，并分别记
\[
 \begin{split}
 e_I^{\rm mov}(T)
 &=\frac{|\sqrt{\overline{\mathcal Q}_4(T;I)}
             -\sqrt{\overline{\mathcal Q}_4^{\rm all}(T)}|}{\sqrt J},
       &&0<T\le1,\\
 e_I^{\rm fix}(u)
 &=\frac{|\sqrt{\mathcal Q_4(u;I)}
             -\sqrt{\mathcal Q_4^{\rm all}(u)}|}{\sqrt J},
       &&0\le u\le1 .
 \end{split}
 \tag{B30.13}
\]
CM20、CM23 与其中明确写出的 fixed-source 同界，已证明两种误差均至多 \(E_I/\sqrt{6VJ}\)，其中一个共同数值上界为
\(E_I^2\le27474\,W^2Q^6Q_{\rm tail}\)。这保留完整 moving-source 的源变化与记录变化两项，未把终端校准固定成另一实验。

现在用 B30.2 的未归一化 \(\mathcal T_0=6VJ\) 下界重新计算，得到
\[
 \boxed{\quad
 e_I^{\rm mov}(T),\,e_I^{\rm fix}(u)
 \le83\,\frac{WQ^3}{\sqrt{W_5\mathcal B_R}}\sqrt{W_{\rm tail}(I)}
 \le83\,5^{3/4}
 \min\!\left\{\frac{W^{7/2}}{\lambda^3},
                   \frac{W^4}{\lambda^4}\right\}
       \sqrt{W_{\rm tail}(I)} .
 \quad}
 \tag{B30.14}
\]
确切平方代价为
\[
 \frac{E_I^2}{\mathcal T_0}
 \le\frac{27474}{4}\,
       \frac{W^2Q^6}{W_5\mathcal B_R}W_{\rm tail}(I).
\]
\(\sqrt{27474/4}<83\)；再用 \(W_5\ge5^{-3/2}W\) 与
\(\mathcal B_R\ge1,\lambda^2/W\)，分别得到两个分支。这里的第二个分支保留了实际 \(\lambda\) 的收益，并未假设其纯幂增长。

特别地，由 \(\lambda\ge1\)、CM25 的
\[
 W\le C_1R^3,\qquad
 W_{\rm tail}(I_L)\le C_2R^3e^{-L^2/(4R^2)},\quad
 C_2=(1+2\sqrt\pi)^3,
\]
两种误差都至多
\[
 C_{30}R^{12}e^{-L^2/(8R^2)},\qquad
 C_{30}=83\,5^{3/4}C_1^{7/2}\sqrt{C_2}>1 .
 \tag{B30.15}
\]
对 \(0<\eta\le1\)，选择确定性的原观测立方体
\[
 \boxed{\quad
 L_{30}(R,\eta)=
 \left\lceil2R\sqrt{24\log(2+R)+2\log(C_{30}/\eta)}\right\rceil
 \quad}
 \tag{B30.16}
\]
即可使上界成为
\(\eta[R/(2+R)]^{12}\le\eta\)，一致于全部实数 \(R\ge1\) 与 B30.13 的强度范围。这把 CM26 的对数系数 27 改为 24；\(R\sqrt{\log R}\) 的阶没有改变。

证明必须从 CM23 的实际张量误差与本批 \(\mathcal T_0\) 下界组合。不能只在已经粗化的旧 CM24 里替换一个 \(J\)-尺度，声称得到未重新核算的幂数。

沿这些新指定立方体，CM27–28 的同一三角不等式仍给出 complete-budget 与此一 cube-family 预算的等价问法，常数传递为 \((\sqrt C+\eta)^2\)。这不把未知预算付掉，也不证明 PF 对所有任意有限窗口的更强 supremum 要求。B30.14–16 是对同一原量的相对近似精度。

## 7. 来源归属、其他 unit 的可用范围与未采用的推断

SL 主体的来源顺序明确：旧 NL 重复指标恒等式；peer SR20–21 与 own RC/FD 的原 Gaussian 比较；旧 CV 的实际响应、可观测校准与完整观测构造；新完整切片求和。SL 附节单独采用 CS17/CS25，得到有限图偶性 Taylor 系数，并证明这一个绝对 Hessian、场 \(\ell^1\) 支付的候选上界即使另付完整极限传递，也比既有 CV 证书更差。它不是一般偶性方法不可能改进的结论，也不把条件性的完整 Taylor 预算登记成已证。

CS 的外部输入是 [Ding–Song–Sun v3](https://arxiv.org/html/2107.09243v3) Corollary 1.3 的有限图、任意实场逐项协方差界。作者与独审各自核验了所用陈述范围；本单元已读范围不等于新审整篇 DSS 证明。CS 的零场源比较另采用 own CV5 的带重复标签 switching 号。其余复数场分子、Cauchy 常数和实际输出支付在本稿中解析推导；不作文献全局优先权声称。

本批还按固定来源定向读取了以下同行主稿与其指定完整审稿。该 intake 的完整阅读由 scale_review24 完成，root 只对记账中的相关段落另作定向阅读；报告审阅者的完整读取则是比较与来源记录，并非这四套同行全文。

| 固定来源 | 确实证明的内容 | 不能直接替代的本批缺口 |
|---|---|---|
| peer 3.3.9 PR，提交 f9c68afedf7071bc7c718cbdfdea2b9ce52cad5d | 有序两模型在同一非负标量源方向，按各自方差归一化的真实压力、一二阶响应及磁熵，在方差损失趋零时有增长强度窗口；含原格点紧支源应用 | 没有任意混合符号场坐标的四阶相对张量界或真实 Gaussian 输出平均 |
| peer 3.3.9 EF，同一提交 | 至多五个实际场点、同号场的压力比较；同一非负源射线靠翻转覆盖全实标量轴 | 不能对压力不等式直接求导得到 \(\kappa_4\)，也不能把增长源支撑重命名为五个二元场点 |
| peer 3.3.6 critical-mixture CM，提交 0c683707cc4ddedc252f4b73759ff85fe62d47ea | 临界 Curie–Weiss 两副本 allocation 偶源的完整实际后验方差预算；保留原源、分母和全部阶数，常数不随 \(N\) 增长 | 依赖精确一维混合、实际密度下界与源系数求和，不是原 cubic 单副本实验；方差上界不能直接求导为 Hessian 或 \(Q_4\) 上界 |
| 额外完整读的 peer 3.3.9 MT | 原微观边平方证书为 \(O(N^{-1})\)，并保留精确有限响应与反例 | 正 clock 余项仍未付；这既非实际 \(Q_4\) 上界，也非其反例 |

第一次路由误把增长窗口定位为 MT，完整读 MT 后经固定 README 找到 PR，已修正并保留记录。七份其他路由缓存只读已列范围，其全文下载不算全文证明阅读。此处“未找到直接桥接”只指这些实际读到的结果，不排除未读 B14 或其他后续文件。

## 8. 原始缺口与下一步

三个未付方向仍须分开。其一，CS 常数的观测数依赖不能直接用于原完整增长观测集；需要保留源与空间结构的平方支付。其二，SL 的正 \(J\) 下界仍随尺度衰减，微观重合指标没有给固定正连续极限幅度。其三，即使将这两点进一步改进，也仍须证明原题的固定纯幂、全部网格同一场及矩收敛、OS/聚类与完整共形协变。

下一条研究路线将针对真实后验分母与原源相关平方能量，保留有符号 Gaussian 收缩或原 current 分量的精确源权重。已有原分量质量矩不是后验分母可积性的自动证明；\((E B)^2\) 也不能静默换成 \(E B^2\)。本批没有把这些尚未验证的桥接写成结论。

报告第5–6节B30.10–16及全部未编号共同耦合、一致性、尾误差、等价与退化处理，已由非作者batch22_report_review作完整独立短审并给出PASS；该短审为19473 bytes / 180 LF，SHA256 a6a924f228c06d52596e0bdee19430e73ecb7ccdb5fecafd0b98c5c24cb83efe，没有必须修正项。最终报告／source／导航另作完整性复核，短审不增加CS、SL或任何祖先整稿票。

本批 [source](../input/batch30-source.json)、[最终报告独审](../work/review-batch-30.md)与[绑定审计](../input/batch30-source-binding-audit.json)将分别保存作者冻结、完整独审、本文两段短证明、来源实际阅读范围、上一实际发布回执、并发与旧正文保护。本文没有预写本批 commit/ref 成功；实际回执只能在发布与不可变读回之后形成。开发稿 ET34 及后续 current 候选不属于本批采用的前提。

数学全部为解析推导；没有运行数学程序、枚举、模拟、数值或符号 checker，也没有重跑旧数学测试。文件与 Git 哈希、JSON、导航和字节核对仅用于来源与发布完整性。其他 unit 和已冻结旧正文保持不变。
