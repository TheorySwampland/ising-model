# 第十二批：有孔界面、有限精度恢复与正边界热评分

Unit：**Ising 3.3.7**。日期：**2026-10-12 UTC**。负责人：root。

**完整原题仍 OPEN。** 本批形成三个可在原最近邻模型中继续使用的结果：把整块平面信息损失写成实际穿孔分歧簇质量；把潜在 Gaussian 分支的隐藏信息提升为任意恢复核的定量障碍；以正边界的中心化复合评分改善真实无限 Gibbs 态的温度比较预算。它们都没有构造原题所要求的非 Gaussian 共形场。

本批从固定 head **f6a7a55ef8675b83486f9123b1b1ed530279616f** 开始；273 个已发布本 unit 叶与本地逐字节一致。准备提交时观察到其他 unit 已将 main 推进至 **7ed9fa6cc96aa10b3ff371d088fdac492b72b8d6**，本 unit 树仍为 **26c15c789d90de5f2a9f67cd9d0b7b20d00acc6f**。这只是准备状态；实际发布的父提交、完整保留比较和文本回读另由后置收据记录。

## 1. 完整目标和本批取舍

模型始终是题目指定的三维、单位最近邻耦合、零场临界自由无限 Gibbs 态。目标是固定 c>0、Δ∈(1/2,1)，

\[
\Phi_a(f)=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}\sigma_x f(ax),
\]

沿全部实网格 a↓0 收敛，无子列，具有强 \(\mathcal S'\) 法则与全部实 Schwartz 混合矩；极限非 Gaussian，满足完整标量 OS 与聚类、分离点光滑核、精确 Riesz 二点规范，以及包括 SCT 的全部有限像 Möbius 协变。入口与两个输入文件完整读取后，没有缩小这些要求。

本批优先检验的联系包括统计实验恢复与有限精度编码、双副本分歧图、复合能量算符的 Fisher 信息及矩阵 Riccati 比较。已知一般机制按来源归属；真正推进的部分必须回到实际 Ising 条件核、原 Gibbs 磁源或原温度路径。用来排除错误推论的有限模型另列，不当作原题反例。

以下 **H2** 始终是未证前提：在固定 c、Δ 下，原模型全部小实网格的 bulk 二点协方差收敛到归一化 \(|x-y|^{-2\Delta}\)。**G** 是额外的条件分支：原 bulk 的有限 Schwartz 测试向量沿全实网格具有 Gaussian 法则极限。本批没有证明 H2，也没有排除 G。

## 2. 有孔界面：预测损失成为真实穿孔响应

完整主稿：[aperture-response](../work/aperture-response.md)。完整独审：[review-aperture-response](../work/review-aperture-response.md)。

令 P={0}×Z²，A⊂P 为确定孔集，K=P\A 为仍被观测的自旋。记

\[
\mathcal B=\sigma(\sigma_P),\quad
\mathcal B_A=\sigma(\sigma_K),\quad
Q_A=E[\cdot\mid\mathcal B_A],\quad M_U=E[U\mid\mathcal B].
\]

对上半空间有界 cylinder U、V，原全平面条件乘积给精确式

\[
\boxed{\;
\mathcal C_A(U,V):=
E\operatorname{Cov}(U,\theta V\mid\mathcal B_A)
=\langle(I-Q_A)M_U,(I-Q_A)M_V\rangle .
\;}
\]

所以同时擦除一整块孔后，按实际条件法独立重采样的预测平方变化恰为 \(2\mathcal C_A(U,U)\)。逐次打开一个孔口 z 时，

\[
\mathcal C_{A\cup\{z\}}(U,V)-\mathcal C_A(U,V)
=E\frac{r_z(U)r_z(V)}{v_z},\qquad
v_z\ge\operatorname{sech}^2(6\beta_c)>0.
\]

r_z 是相应实际孔图上的 bulk–孔口 connected 协方差，也是向孔口添加局部物理场的导数。条件图随 A 改变，没有单项独立性或次模性结论。

### 无限体积步骤与簇表示

给定一次原边缘法抽出的已钉模式 η，再抽两个条件独立原 Ising 副本。共同 signed 场在分歧点抵消；有限分歧集上的方向 Ising 耦合是 2β_c，对应 FK 开边率 \(1-e^{-4\beta_c}\)。这属于已有的 CMR 图形机制。当前原图中，

\[
\operatorname{Cov}_{\nu_A^\eta}(\sigma_x,\sigma_y)
=2\mathbb P_A^\eta(x\leftrightarrow y).
\]

新稿明确支付了无限体积连接：有向分歧出盒事件经双副本 FKG 比较，满足

\[
\mathbb P_A^\eta(x\leftrightarrow\mathbb Z^3\setminus\Lambda)
\le 2m_\Lambda^+(x)\longrightarrow0.
\]

这里是原模型临界 plus 磁化，界对孔与钉模式一致。因此排除无限分歧开簇，并以固定内盒连接加统一逃逸尾，将有限连接恒等式送到指定无限条件态。没有从局部弱收敛直接跳到非局部连接事件，也没有假设随机分歧图在 2β_c 唯一。

对固定离面源 f、g，令 D 为两副本分歧集，q_f⁺(C)、q_g⁻(C) 为簇 C 内两侧归一化源质量。最近邻路径跨面必穿实际孔，

\[
\mathcal C_A(f,g)
=2E_\eta\mathbb E_A^\eta\sum_Cq_f^+(C)q_g^-(C)
=2\sum_{z\in A}E_\eta\mathbb E_A^\eta
\frac{\mathbf1_{\{z\in D\}}q_f^+(C_z)q_g^-(C_z)}
{|C_z\cap A|}.
\]

非零项的分母是有限正整数。按孔口数均分，保留了一个跨面簇经过多个孔口时不能重复计数的信息。减去绝对可和平面线性屏蔽后还有簇电荷版本，但单簇残差项可能有负号。

### 两个已支付的尺度

定义真实自由半空间在孔口上方加正场 β_c 后的磁化势 \(V_{a,F}(A)\)，F 是固定正光滑离面包络。DSS 与范围方差给无 H2 的

\[
\operatorname{Cap}_{a,f}(A):=\mathcal C_A(f,f)
\le V_{a,F}(A)^2.
\]

H2 下的原 bulk 包络进一步给

\[
V_{a,F}(A)\le C_fa^\Delta
\sum_{z\in A}(1+|az|)^{-2\Delta}\le C_f|A|a^\Delta.
\]

因此一次同时擦除任意 \(k_a=o(a^{-\Delta})\) 个平面自旋，预测损失趋零。采用已审 NC/LS 的 \(N_a=M_a-L_a\)、显式 \(Z_a\) 和无速率 \(\varepsilon_a=\|L_a-Z_a\|_2\to0\)，还有

\[
\|(I-Q_A)N_a\|_2
\le\varepsilon_a+C_fk_a(a^\Delta+a^{2-\Delta})\to0.
\]

另一条结果针对不相交块的实际整块热浴，每块速率一。原有限能量给明确的配置密度比成本 \(e^{12\beta_ck_a}\)。设 \(\gamma=\min(2\Delta-1,2-2\Delta)>0\)，若

\[
t_ae^{12\beta_ck_a}a^\gamma\to0,
\]

则

\[
\langle N_a,P^{\mathscr A_a}_{t_a}N_a\rangle
\to R_\Delta(f)>0\quad(f\ne0).
\]

允许块大小按 \(b\log(1/a)\) 增长，其中 \(b<\gamma/(12\beta_c)\)。证明先控制 \(W_a=M_a-Z_a\) 的能量，再用半群的 L² 收缩，避免给 ε_a 捏造速率。没有证明增长块下 N_a 自身的形式能量趋零。

这些结果不覆盖含 \(O(a^{-2})\) 点的固定宏观孔；正二点穿孔响应也尚未变成原 bulk connected 四点的严格下界。辅助平面热浴时间不等于 Euclidean 法向坐标。

## 3. 有限精度恢复：Gaussian 分支必须保留多大隐藏信息

完整主稿：[recovery-obstruction](../work/recovery-obstruction.md)。完整独审：[review-recovery-obstruction](../work/review-recovery-obstruction.md)。

本方向将旧的“对固定光滑响应渐近正交”改成统计实验的定量恢复问题。固定线性无关的离面源 \(f_1,\ldots,f_r\)，令 \(U_a=(\Phi_a(f_i))_{i=1}^r\)。对有限源参数 u，实际 Gibbs tilt 为

\[
\frac{d\mu_{a,u}}{d\mu}
=\frac{e^{u\cdot U_a}}{Z_a(u)}.
\]

它只在原 bulk 添加有限支撑磁源，未向平面添加外场。完整微观平面的 likelihood 为

\[
\Lambda_{a,u}
=\frac{E[e^{u\cdot U_a}\mid\mathcal B]}{Z_a(u)}.
\]

反射条件乘积精确控制其二阶 Gram。H2+G 和已支付的指数统一可积性给

\[
E_\pi[\Lambda_{a,u}\Lambda_{a,v}]
\longrightarrow e^{u^{\mathsf T}C_{\rm ref}v},
\qquad (C_{\rm ref})_{ij}=Q_\Delta(f_i,\theta f_j).
\]

这里只识别二阶 Gram；更高条件副本是不同的多页几何，不据此宣称整个平面实验 Gaussian 或 lognormal。

### 固定正噪声允许任意随网格变化的 decoder

观察固定有限平面 Schwartz 向量，并加入固定 ε>0 的独立 Gaussian 噪声：

\[
Y_a=(T_a(h_1),\ldots,T_a(h_m))+\varepsilon\eta.
\]

有界目标的平滑条件投影连续性已见 Ising 3.3.2 的 CP12/14。作者与 root 在同一固定提交全文读了原稿及两份完整独审；只采用该自足平滑接口，不重新认证其祖先。新稿将它扩展到具有一致 \(L^{2+\delta}\) 界的无界目标，另证明实际有限磁源所需的指数矩与紧参数统一性。

设 C 是 trace 协方差、B 是源与 trace 的协方差，令

\[
I_{h,\varepsilon}
=B^{\mathsf T}(C+\varepsilon^2I)^{-1}B.
\]

H2+G 下，对每个固定观察器、在紧源参数集上一致，

\[
\boxed{\;
\inf_{\text{全部 Borel }H}
E_\pi|\Lambda_{a,u}-H(Y_a)|^2
\longrightarrow
e^{u^{\mathsf T}C_{\rm ref}u}
-e^{u^{\mathsf T}I_{h,\varepsilon}u}.
\;}
\]

H 可以随 a、u 改变。固定正噪声使此处不再受旧的“固定连续 H”量词限制。完整线性预测矩阵 L 满足

\[
0\le I_{h,\varepsilon}\le L,\qquad
R:=C_{\rm ref}-L\succ0,
\]

其中严格正号来自已审 LS 对所有非零 signed 离面源的定理。

### 任意恢复核的 TV 障碍

允许任意 Markov 核从 Y_a 生成整张微观平面，核不必保持零源基准法；只要求同一核服务于二元参数实验 0、u。对每个固定观察器以及紧源环 \(0<d\le|u|\le T\)，新稿证明

\[
\liminf_{a\downarrow0}\ \inf_{d\le|u|\le T}\ 
\inf_{\mathcal R}
\max_{\theta\in\{0,u\}}
\|\nu_{a,\theta}\mathcal R-\pi_{a,\theta}\|_{\rm TV}
\ge c_{d,T}>0.
\]

常数可不依赖固定的观察维数、测试函数或正噪声参数；但达到渐近界的网格阈值可以依赖观察器。不能令 \(m=m_a\)、\(h=h_a\)、\(\varepsilon=\varepsilon_a\) 后仍调用此结论。

证明的新步骤是截断原 likelihood 的 χ² 变分式。若 \(E\Lambda^4\le K\)，原实验与观测实验的 χ² 差为 D，则任意 b>0 给恢复误差下界

\[
\frac{D-K/b^2}{b^2+2b}.
\]

TV 控制两个参数的截断期望，Markov 核 Jensen 支付二次项，故无需假设恢复后的密度具有高矩，也无需核保持基准。

对截断的最优线性核 \(h_j^{(R)}=\chi_Rp_{f_j}\)，严格按 \(a\to0\)、\(\varepsilon\to0\)、\(R\to\infty\) 的顺序，likelihood 最优平方误差保留

\[
e^{u^{\mathsf T}C_{\rm ref}u}-e^{u^{\mathsf T}Lu}>0
\quad(u\ne0).
\]

这是 G 分支必须承受的限制。若能另由原 Ising 几何证明相反的固定精度宏观恢复性质，就可排除 G；当前尚未证明该性质。

### 为什么精确实数编码必须单独处理

本批另给两个无 H2 的校准。对任何预给定可数网格序列及固定有限物理窗，Baire 避开有限整数线性关系，可以构造同一个紧支撑光滑 h，使每一网格的无噪声标量 \(T_{a_n}(h)\) 注入编码该窗全部自旋。这不是整张无限平面恢复，也不是全部不可数网格的统一编码。

原最近邻有限能量又量化精度成本。令窗内自旋数为 n_a，\(p_*=(1+e^{12\beta_c})^{-1}\)。标量加标准差为 η_a 的独立 Gaussian 噪声后，任何逐位 decoder 的平均 Hamming 误差 d_a 满足

\[
n_a\{\mathsf h(p_*)-\mathsf h(d_a)\}
\le I(\sigma_{\rm window};Y_a)
\le\frac12\log\left(1+\frac{\operatorname{Var}T_a(h)}{\eta_a^2}\right).
\]

其中 \(\mathsf h\) 为二元熵。确定性幅值已足够给方差上界 \(C a^{-2\Delta}\)。若 \(\log_+(1/\eta_a)=o(n_a)\)，则 \(\liminf d_a\ge p_*\)；若要求 \(d_a\to0\)，则必须有 \(\liminf \log_+(1/\eta_a)/n_a\ge\mathsf h(p_*)>0\)。逐位恢复与一个宏观源 likelihood 的恢复不同，熵界没有填掉后一缺口。

## 4. 正边界热评分：保留磁化剖面的真实无限态窗口

完整主稿：[thermal-score](../work/thermal-score.md)。完整独审：[review-thermal-score](../work/review-thermal-score.md)。

有限铁磁图、非负外场 h、对称逐项非负且零对角的 A、非负线性源 u。对真实中心化复合评分

\[
F=\tfrac12\sigma^{\mathsf T}A\sigma+u\cdot\sigma,
\]

Percus 分歧集合的 FKG 与重复指标计算给

\[
\boxed{\;
\operatorname{Var}_h F
\le\tfrac12\operatorname{Tr}(ACAC)
+(Am+u)^{\mathsf T}C(Am+u).
\;}
\]

m、C 是实际均值和 centered 协方差。这个证明消除了旧 ghost Gaussian 代理的额外整体均值平方，但保留了磁化背景产生的线性相干项。一般 Percus–Lebowitz 方法按原始来源归属。

沿真实路径 \(J+sA,h+su\)，零场二点矩阵满足逐项 Riccati 不等式；非负场均值满足正锥线性比较。以临界起点的 G 定义 \(B=G^{1/2}AG^{1/2}\)、\(w=G^{1/2}(Am_0+u)\)，新稿独立证明

\[
I_s\le
\tfrac12\operatorname{Tr}\{B^2(I-sB)^{-2}\}
+w^{\mathsf T}(I-sB)^{-3}w.
\]

这不是对已有 mgf 函数上界非法求两次导数。对两倍似然作精确双积分，全部负特征值保留。

### 原临界正边界的代价

在原盒 \(\Lambda_R=[-R,R]^3\cap\mathbb Z^3\)，令 A_R 为内部邻接矩阵、\(k_x=6-\deg_{\Lambda_R}(x)\)、G_R 为临界自由盒二点矩阵、m_R 为临界正边界磁化。定义

\[
\Xi_R=
\tfrac12\operatorname{Tr}(A_RG_RA_RG_R)
+(A_Rm_R+k)^{\mathsf T}G_R(A_Rm_R+k).
\]

若 \(b_R=\|G_R^{1/2}A_RG_R^{1/2}\|\)、\(0\le2\delta b_R<1\)，则

\[
\chi^2(\gamma^\pm_{R,\beta_c+\delta}\Vert\gamma^\pm_{R,\beta_c})
\le
\exp\!\left\{
\frac{\delta^2\Xi_R}{(1-\delta b_R)(1-2\delta b_R)}
\right\}-1.
\]

正、负固定边界适用；这不是任意 signed 条件边界的新统一似然界。

利用原临界点态红外上界，按每一深度壳层的六个面作切向双和，得到

\[
\Xi_R\le C\{R^4+R^3H_R^2\}=o(R^5),\qquad
H_R=1+\sum_{j=0}^{R-1}a_j=o(R),
\]

其中 \(a_j=\gamma^+_{j,\beta_c}(\sigma_0)\downarrow0\) 是实际原临界磁化。另有 \(\Xi_R\le54S_R\)，\(S_R=\mathbf1^{\mathsf T}G_R\mathbf1\)。这些结论没有证明 \(\Xi_R/S_R\to0\)；little-o 比较针对旧红外充分预算 R⁵。

若另有 \(a_j\lesssim(1+j)^{-1/2}\)，才得到 \(\Xi_R=O(R^4)\)。定向核对的新高维单臂文献没有提供可直接采用的三维正边界上界，因此该幂律未加入前提表。

### 先形成的无限 Gibbs 态也能比较

任取 \(\nu_N\in\mathcal G(\beta_c+\delta_N,0)\)，其无限体积极限已经形成。只在同温度用正负边界夹逼，跨温度用中心化似然。对单点全振幅≤2ℓ_x 的实 F，新引理给

\[
|\nu F-\mu_cF|
\le3\varepsilon_{R,\delta}\sqrt{\ell^{\mathsf T}G_R\ell}
+3m_R\cdot\ell.
\]

这里没有假定不同逆温的整个自旋法随机有序。上侧边界均值按临界源方差控制，避免逐点温度误差再乘活动体积。

保持同一原临界参考方差 Γ_N，完整窗口为

\[
\boxed{\;
R_N/N\to\infty,\qquad
\delta_N\sqrt{\Xi_{R_N}}\to0,\qquad
\frac{N^3}{\Gamma_N}a_{\lfloor R_N/2\rfloor}\to0.
\;}
\]

该三预算在所有充分大实数 N 上，支付强 \(\mathcal S'\) 场律、全部固定阶实 Schwartz 混合矩及有限源整个变换的比较。真实尾由平移盒 DLR 与高矩支付；强拓扑紧性使用更弱的加权 Sobolev 空间。矩的温度误差含 \((\varepsilon+\kappa)^{1/3}\)，未照搬旧稿未经证明的更强速率。

新热预算确比 R^(5/2) 的旧红外充分尺度精细，但边界预算仍在。没有无条件的 δR² 无限态窗口，也没有多项式 N^(−q) 宽度。非 Gaussian、OS、聚类或 Möbius 性质只有某侧已经证明时才由同一极限继承。

## 5. 形成、独审与执行记录

| 分支 | 形成者及披露贡献 | 完整非贡献者独审 |
| --- | --- | --- |
| AP | aperture012 独立形成；一般图形机制归 CMR；root 无证明形成贡献 | root，已完成正式票 |
| RO | recovery012；root 提供 Baire 编码、熵精度种子及二阶 Gram 范围提醒 | thermal_score012，完整 PASS |
| TS | thermal_score012；root 提供六面剖面讨论及同温度序/跨温度似然范围提醒 | aperture012，完整 PASS，绑定 v2 |

三份新稿均已获得完整非贡献者 PASS，零项数学必修修订，绑定最后冻结正文与作者交接；TS 只有下述执行说明修订。root 已全文读完三份最终主稿、交接和三份完整审查及审查交接，对 RO/TS 的综合阅读不作独立数学票。另有独立批次审者检查最终综合、来源身份、执行口径和选定提交集合；其票不替代三份新证明的完整独审。

本批唯一数学程序是 [thermal_score.py](../check/thermal_score.py)，[完整回执](../check/thermal_score.json) 为一次执行、**3845 exact assertions、PASS**。前三个正场原 NN 图样做全部重复指标双副本检查；八点立方例 replica_checks=false。四个正场图样均核对 Fisher/GHS、Riccati/均值端点及有理放宽的两倍似然。另有原 NN 两活动点 signed 场的精确反例，阻止将正场评分界静默推广。

AP 与 RO 无新数学程序；旧 checker 重跑为零；模拟为零。数学结论以解析证明为据，有限枚举只校准具体公式风险。TS v1 的执行说明经独审指出后由作者改为 v2，数学证明、checker 与 JSON 均未改变，没有第二次执行。AP 的反斜杠排版失败、RO 的初次未执行 patch、来源获取与截断后补读均保存在各自交接，不擦除失败记录。

来源清单见 [source-012](../input/source-012.json)，最终字节集合见 [manifest-012](manifest-012.json)，形成记录见 [batch012-formation](../msg/batch012-formation.md)。其他 unit 只读，采用的 3.3.2 CP12/14 有固定提交原稿与两份完整审查；不依据摘要或 PASS 标签给祖先追加认证。旧 273 叶中仅 README 作为本批导航更新，其历史正文保留；两项旧未提交 pyc 原字节保留。

## 6. 下一批应付出的具体估计

**优先投入真实孔几何。** AP 将先前抽象预测余量放到了原 NN 孔磁化势、孔口数归一化簇质量和屏蔽后簇电荷上。下一步应检验形状依赖的 V(A) 估计，或把这些对象送到四源连通事件；不能再以“正二点容量”充当 connected 四点幅度。宏观孔有 O(a^(−2)) 点，现有 o(a^(−Δ)) 稳定范围相差明确，值得据此设计新的多尺度命题。

**将恢复路线保留为精确定量判别。** RO 已对任意 Borel decoder 和任意 Markov 恢复核给出固定精度下界；反方向必须来自原 Ising 几何。下一步只考虑能够明确控制 likelihood 或宏观源响应的恢复性质，不再证明一般的低影响、慢谱或微观位编码，因为这些一般性质已被现有校准与量词边界充分限定。

**热路线等待新的磁化剖面证据。** 现有 Fisher 与 Riccati 路径已闭合，重复有限枚举不会支付未知 a_r 幂律。只有新的原三维边界估计或能进一步削弱实际相干项的机制，才值得追加此方向资源。高维上界、三维单臂下界以及关联函数单调性均不能替代所需结论。

这三条路线仍须返回最初完整目标。当前没有固定纯幂的原场存在与唯一性证明，没有原 bulk 的严格非 Gaussian 幅度，也没有新的完整 SCT 协变或强 OS 聚类构造；相关缺口保持明示。
