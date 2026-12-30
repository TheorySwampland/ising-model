# Batch 20：native spatial response 的完整独立审查

审查者：/root/native_review。日期：2026-10-12 UTC。

## 1. 审查结论、角色与冻结绑定

**最终状态：PASS，严格绑定本文 §9 的 40,300-byte / 499-LF 修订版。** R1、R2 均已落实；审查者又完整读完全部新稿并核对全部差异。下段保留初次审查的历史判断，不再是待办状态。

**初次全文审查结论：NSR2、NSR3、NSR4 的数学推导可以重建；冻结文字必须先完成 R1、R2 两项范围／来源精度修订，才给最终 PASS。** 两项修订分别是有限图未归一化质量与无限律概率的区别，以及 NSR17 明示实半径 \(R\ge1\)。没有发现需要新增临界模型估计、改变随机集合之律或撤回主定理的错误。最终修订版本的审票绑定留在本文末尾，不能把本段解释为对未修订字节的最终 PASS。

本审查从下列唯一冻结文本重新开始，全文逐行读完全部 490 LF，包括全部公式、限定语、来源表及链接：

| 项目 | 初次冻结身份 |
|---|---|
| 文件 | /workspace/scratch/b95d938bf448/batch20-review-freeze/native-spatial-response.md |
| 标题 | Source-potential cancellation for native occupation and a localized capacity quantile |
| 作者 | /root/native_route |
| 字节数 / LF | 38,193 bytes / 490 LF |
| Git blob SHA-1 | 3bb3de99acafbbe388914ee8f9fdc966b8976e7a |
| SHA-256 | d621645eaf455526c309e529a536e59b2daa186e4a0054c89ea59b4629c5b8e6 |
| 数学来源 checkpoint | 19160e9dede421565ba20ad4490b228bbfda5ea0 |

本次独立计算了该冻结件的 SHA-256、Git blob 与字节/LF，并核对了当时 work/native-spatial-response.md 的同一长度。未参与候选证明的形成，未担任其作者、共同推导者或所用新论证的提供者。root 的研究方向与 checkpoint 路由、stress_route 的 SPC 来源指针，不作为独立审票。本次没有读取或借用前一中断审查者的意见；来源文件里已有的审查标签，也没有被当作证明。

已读取仓库根 AGENTS.md、本 unit ENTRY.md 的权限／任务／复核约束与当前接续、完整 input/problem.md；没有读取 AGENTS2.md。本次写入仅限本审查文件，不修改主稿、其他 unit 或共享文件，不发布。验证为解析重建；没有运行数值模拟、有限枚举、旧 checker 或重算测试。哈希和长度检查只是文件身份检查。

## 2. 实际阅读深度与来源边界

以下仓库原稿均由本审查者通过 GitHub 只读接口在同一固定 checkpoint 直接取得。表中的完整阅读指正文、证明、退化情况、后记与适用范围全部读完；不声称递归重审所有祖先。这里 NP 始终是新的 prediction 文件，绝不是同样使用过 NP 缩写的旧 path 文件。

| ID | canonical 来源与 Git blob | 本次阅读及核对范围 |
|---|---|---|
| NP | [3.3.2/work/native-prediction-hit-kernel.md][NP]；fe778f350455c9d04d3357d7e81571d00ab7e121 | 全文。重建 NP4–NP10 的 spin prediction／Schur 接口、NP13 的原 native–augmented 比较、NP17–NP24 的二观察点代数、全部退化 marks 及 §7 的 fixed-source／summable-source passage。其四源应用亦已读，未作为 NSR 的额外前提。 |
| ND | [unit-2/msg/native-decoration-capacity.md][ND]；2186d695c361b01366f7b1431bf7e6ab36b7c829 | 全文。重建条件 exterior factorization、(4)–(7) 的避免查询分量求和与 crossing sech、(3)/(8)/(9a)。其 mixed deleted-domain 下界也读完，但 NSR 没有调用该下界。 |
| CT | [3.3.3/work/component-containment-and-reflected-hilbert-tails.md][CT]；2b6493be12992cd915ec327625fee959b443fab1 | 全文。重点核对 CT2–CT9 的 all-real Gaussian、完整分量逃逸与未归一化 finite-graph 形式。其 reflected Hilbert tail 和 SQ 条款读完；均未被挪作 native covariance 恒等式。 |
| SPC | [3.3.5/work/single-positive-component-capacity.md][SPC]；950e634ffc6b50741c7e857a4304aa2934ba6e39 | 全文。核对 SPC4 的 \(T\) 平均容量数值下界、SPC9–SPC16 的条件补全和 Gaussian energy；确认这些量不自动给 \(S\) 下界。SQ 优化部分读完，未借来支持 NSR 的 all-real 量词。 |
| NA | [unit-2/msg/native-augmented-collision.md][NA]；2054dd3117b45bc616415c53e01df5fb7f92c416 | 全文。重建 ratio／physical nonmeeting 的两式、Cauchy–Schwarz 与 mean averaging；核对已有 (15) 的平方根和 (16) 的幂／端点对数 floor。 |
| NT | [unit-2/msg/native-thermal-stability.md][NT]；061dd86b6e29d1aa0fbcb857847657b730da735a | 全文，含 dated square-root supplement。重建 NT1–NT5 的实际记录密度、TV convention、非均匀 attenuation 和 finite-edge bounded density。后续 field-law 结论读完但没有加入 NSR18。 |
| NL | [unit-2/msg/native-component-laplace.md][NL]；5a655cef5f95786339d43bf84fb954cc78f46f44 | 全文。核对 odd parity record factorization、vacuum edge occupation 与 induced-domain attenuation 方向，含 zero strength 与 repeated marks。 |
| FE | [3.3.3/work/fixed-source-current-exhaustion.md][FE]；ad7106aa37f4f4c93936551281544bfd02c55d45 | 全文。特别重建 FE5–FE10 的有限局部 parity tilt、FE11 的双 vacuum 对角使用、FE15–FE18 的局部完整整数计数 TV、screen 截断、完整 marked-record TV。 |
| ID | [3.3.3/work/summable-critical-current-deletion.md][ID]；51b5f5bd5bd6abdff94a53ffdcde40e1b77c54e3 | 全文。重点重建 §2 的 finite-hole conditioning 和 ID10 的有限 tuple-list 加 summable tail；ID13 第一式明确确认原 pair+vacuum endpoint mixture。其 semigroup／六阶应用虽已读，不作为新 NSR 结论。 |

另外，旧 [native-path-capacity-anchor.md][OLD]（blob 8dc8f628fd6fa2c43707e0d29645d638d53ac6fd）只读本次直接取得的第 1–125 行，用于确认旧稿明示的 \(R^{1-p}\) floor 与集合之律。没有重审其全部 path 定理，亦没有用其式号替代新 NP。

外部原始文献 [Aizenman–Duminil-Copin, arXiv:1912.07973v4][ADC] 直接读取了 §5.1 Proposition 5.1 与 §5.3 Theorem 5.6 的陈述和相关证明段。确认 sliding infrared 陈述是 \(d>2\)、\(\beta\le\beta_c\)、全部 \(L\ge\ell\ge1\)，固定 \(\beta_c\) 的 \(1/\beta_c\) 可收入常数。没有全文重审该论文、其 critical-continuity 祖先或全部反射谱论。

主稿 §7–§8 的 ACW/GCV/AFN/BCO 及其他去重阅读清单，已作为主稿的一部分读完；本审查没有另外核验作者每一项历史阅读记录，也没有对这些非 operative 稿件再作全篇审核。它们不是 NSR1–NSR31 的前提。本报告不根据它们宣称全仓库优先权、未发现即不存在，或把其他模型的反例升级为本临界三维模型的反例。

## 3. 有限图的原律、容量与两个输入接口

### 3.1 三个随机集合不能交换

固定一个有限零场 ferromagnetic 图。非负非零 \(w\) 给
\[
V=w^{\mathsf T}Gw\ge\sum_xw_x^2>0,\qquad
Q_w(a,b)=w_aw_bG_{ab}/V.
\]
第一色 current 的 odd-edge marked component 是 \(S\)，同色 positive-support component 是 \(T\)，加入一份独立 full-domain vacuum 后的 complete positive-union component 是 \(C\)。使用同一第一色与同一对物理 marks 构造，才有路径上的 \(S\subseteq T\subseteq C\)。\(Q_w\) 始终是 \((a,b,S,\xi)\) 的第一色边缘律。

源 mark 重合只取消 parity，不取消标记顶点；空 odd graph 仍给 marked singleton。\(G_{ab}=0\) 的 endpoint pair 权重为零，可始终用未归一化 current sum，不构造零 normalizer 的条件概率。若 \(x\in S\)，它通过正耦合路径连接到一个 \(w>0\) 的 mark，因此 \(F_x>0\)。被定义为零的 \(g_x/F_x\) 只出现在 native 从不占据的区域。

有限耦合使每个有限 spin configuration 都有正概率，所以 \(G_A\) 对非空 \(A\) 严格正定。对任意合法 \(b\ge0\)，spin covariance 的 Cauchy–Schwarz 给
\[
(F\cdot b)^2
 =\langle M_wM_b\rangle^2
 \le V\,b^{\mathsf T}Gb.
\]
故 NSR5 中的 \(0\le c_w(A)\le1\) 正确。随机集合的容量，是先在固定 \(A\) 的原 spin covariance 中计算后再代入随机 \(S\)，没有把 current record 加进 spin conditioning。

### 3.2 Prediction 上界和 sharpened two-visit

NP7 的 signed linear energy 对所有实系数优化，故包含 NSR5 的非负系数试验。NP9 是线性投影包含于所有 \(\sigma_A\)-可测函数的正交投影；NP5 的 entrywise 非负 remainder 经 \(w_aw_b\ge0\) 收缩后给 NP10。于是
\[
\operatorname{Cap}_G(F;A)\le\mathcal L_w(A)
\le\mathcal P_w(A)\le Vp_w(A)
\]
正是主稿 NSR6，并非把 \(\mathcal P_w\) 与容量认作同一量。

对于一个固定 native record，NA/NP 的两种避免概率是
\[
1-p=(1-\ell)E a^2,\qquad
1-\rho=(1-\ell)E(ab),\qquad 0<a\le b\le1.
\]
这里 \(a\) 是 full/deleted partition-ratio 商，\(b\) 是 crossing sech 乘积。先得 \(\rho\le p\)，再由
\[
(Eab)^2\le E a^2\,E b^2\le E a^2
\]
得到 \(p\le1-(1-\rho)^2/(1-\ell)\le2\rho-\rho^2\)。cemetery \(V_D=0\) 分支直接取 \(\ell=\rho=p=1\)。原 physical meeting identity 给 \(E\rho=\delta\)，所以 \(Ep\le2\delta-\delta^2=\kappa\)。这验证 NSR7 及 \(Ec_w(S)\le\kappa\)，没有删除 first-current 的偶 crossing。

对不同观察点 \(x,y\)，\(g_0=G_{xy}<1\)。两个 spin bits 的奇函数必为线性，因此 NP17 的 posterior 是直接解二元 covariance 方程所得。singleton hitting 与 inclusion–exclusion 给 NP19，再用原 endpoint 权重收缩得到
\[
P(x,y\in C)
\le\frac{2g_0F_xF_y-g_0^2(F_x^2+F_y^2)}
        {V(1-g_0^2)}
\le\frac{F_xF_y}{V}\frac{2g_0}{1+g_0}.
\]
最后一步只用 \(F_x^2+F_y^2\ge2F_xF_y\)。\(x=y\) 必须直接用 \(P(x\in C)=F_x^2/V\)，不能代入奇异的 \(1-g_0^2\)。不同点而 \(g_0=0\) 时两访质量为零。上述检查涵盖 NSR8、NSR9 的系数与所有源／查询点重合。

### 3.3 ND 的条件比较确实属于本耦合

条件于完整 native record 后，第一色在 \(D=\Lambda\setminus S\) 上是 vacuum；到 \(S\) 的第一色 crossing count 是独立 even Poisson，零概率为 sech；第二色仍是原 full-domain vacuum。ND 查询分量的避免概率有
\[
\sum_{J\subseteq K\subseteq D}
W_J(K)\,r_D(K)r_\Lambda(K)
\prod_{e:K\leftrightarrow S}\operatorname{sech}J_e.
\]
独立 full double-vacuum 的相应避免概率把后面三个因子换成 \(r_\Lambda(K)^2\)。even partition 的 vertex log-supermodularity 给
\[
r_D(K)\prod_{e:K\leftrightarrow S}\operatorname{sech}J_e
\ge r_\Lambda(K).
\]
所以逐项比较、取补集，正好是 NSR10 所需的条件 hitting 上界。对 singleton query 再用 vacuum switching 和 union bound，
\[
P(z\in C\mid\mathscr N)\le\sum_{x\in S}G_{zx}^2.
\]
平均后得 \(Kq\ge r\)。NSR11–NSR12 的方向正确；它没有证明 native singleton identity，也没有把第二色改成在 \(D\) 上抽样。

## 4. NSR2、NSR3 与两个应用的重建

### 4.1 真正的 source-potential cancellation

给定 \(S\)，取 \(b_x=g_x1_{\{x\in S\}}/F_x\)，于是
\[
F\cdot b=m_g(S),\qquad
Vb^{\mathsf T}Gb=I_g(S).
\]
若 \(m_g=0\)，NSR14 平凡；否则严格正定保证试验合法且分母正。由容量定义，
\[
m_g(S)^2\le c_w(S)I_g(S).
\]
由于所有系数非负，可以只在上界中使用 \(S\subseteq C\)。NSR8–NSR9 给
\[
E I_g(S)
\le\sum_{x,y:F_xF_y>0}g_xg_y
       \frac{2G_{xy}^2}{1+G_{xy}}
\le g^{\mathsf T}Hg.
\]
对角恰给 \(H_{xx}=1\)，不是额外的 2。两个源 potential 和 \(V\) 在这一步精确约去。

在同一个 \(Q_w\) 上用 Cauchy–Schwarz，
\[
(Em_g)^2\le Ec_w(S)\,EI_g(S)
\le Ec_w(S)\,g^{\mathsf T}Hg
\le\kappa g^{\mathsf T}Hg.
\]
没有假设随机 mass 与 energy 独立，也没有把随机归一化分母换成其均值。只需 \(H\) entrywise 非负；其在 signed vectors 上是否 PSD 不参与推导。对非零 \(g\ge0\)，\(g^{\mathsf T}Hg\ge\sum_xg_x^2>0\)，故 NSR16 的 cone functional 合法。

### 4.2 确定性卷积及常数

对任意 \(h\ge0\)，\(g=Kh\ge0\)。由 \(Kq\ge r\) 与 \(K\) 对称，
\[
h\cdot r\le(Kh)\cdot q.
\]
结合上式即得 NSR19。选 \(h_x=w_x/F_x\) 于 \(w_x>0\) 处，其余取零；\(F_x\ge w_x\) 保证无零分母，且
\[
h\cdot r=V^{-1}\sum_xw_xF_x=1.
\]
记 \(\mathcal I=(Kh)^{\mathsf T}H(Kh)\)。\(1\le Ec_w\,\mathcal I\) 与 \(Ec_w\le1\) 给 \(\mathcal I\ge1\)，所以平方根为实数。因 \(0\le\delta\le1\)，
\[
\delta\ge1-\sqrt{1-1/\mathcal I}
\ge\frac1{2\mathcal I}.
\]
entrywise \(H\le2K\)、\(Kh\ge0\) 给
\[
\mathcal I\le2h^{\mathsf T}K^3h,\qquad
\delta\ge\frac1{4h^{\mathsf T}K^3h}.
\]
这里确为普通矩阵三次乘积，NSR3 的两处常数没有丢失。

无限卷积不因符号写出便自动有限。对有限支撑 \(h\)，\(G(x)\lesssim(1+|x|)^{-p}\)、\(p>1\) 下，三条距离都同阶 \(L\) 的 dyadic shell 为 \(O(L^{6-6p})\)；一对靠近或一个变量有界的区域还要分别求和，它们在 \(p>1\) 同样收敛。例如近 \(x=y\) 区的壳可界为
\[
L^{3-4p}\sum_{|u|\le cL}(1+|u|)^{-2p},
\]
当 \(1<p<3/2\) 为同阶 \(L^{6-6p}\)，端点有额外对数但指数负，\(p>3/2\) 为更直接的可和壳。只有 IR 的 \(p=1\) 时，三条远距离可比的该 majorant 每个 dyadic shell 有常数量级，因而不能支付无限三核成本。主稿没有把 majorant 的对数失败称成实际 Ising 成本发散，范围正确。

### 4.3 NSR17 与 NSR18

对固定 \(L>0\)、\(R\ge1\)，\(D\subset Q_{LR}\) 有 \(O_L(R^3)\) 个点。逐位移求 \(G^2\) 后，
\[
\mathbf1_D^{\mathsf T}H\mathbf1_D
\le C_LR^{6-2p}\quad(p<3/2),\qquad
\le C_LR^3\log(2+R)\quad(p=3/2).
\]
与 \(\kappa\le2\delta\) 合并即 NSR17。它对任意固定非负 summable source 使用该 source 自己的 \(\delta\)，不要求 lower potential 或 lower variance。需以 R2 明示 \(R\ge1\)，避免小半径时单个对角点破坏裸 \(R\) 幂式。

NT/NL 给 NSR18 的实际 record density
\[
D(\mathscr N)
=\frac{W(\mathscr N)J_{\Lambda\setminus S}}
       {J_\Lambda(V'/V)},\qquad J_{\Lambda\setminus S}\ge J_\Lambda.
\]
原 positive attenuation \(0<s_e\le1\) 保证 \(W\le1\)、\(V'/V\le1\)、\(EW\le V'/V\)、\(D\ge W\)。按 \(\sup_A|P(A)-Q(A)|\) convention，
\[
\|Q'_w-Q_w\|_{\rm TV}=E(1-D)_+\le E(1-W),\qquad
1-V'/V\le E(1-W).
\]
有限乘积满足 \(1-W\le\sum_e(1-s_e)1_{\{e\in\xi\}}\)。定义
\[
g_x=\frac12\sum_{e\ni x}(1-s_e)
\]
以后，一条 native odd edge 的两端均属于 \(S\)，故对应 edge budget 至多 \(\sum_{x\in S}g_x\)。这与 NSR2 正好给 NSR18，无多出或少掉的 2。全部 attenuation 为一／空 edge set 时 RHS 为零，原律确相同。无限态 finite-edge passage 使用 \(\prod_es_e>0\) 的固定参数 bounded density；它没有宣称全部整数 current counts 的 TV。

## 5. 完整记录 TV 与 NSR31 的固定源极限

### 5.1 为什么这里能传完整 native record

FE 在固定 source path 上的 parity toggle 有界密度，加入有限路径只能连接有限多个 double-vacuum 分量。其 screen 常数可随固定 paths 很大，但先固定 sources 再取 outer limit，已足够。FE15 的每个有限整数-count atom 由有限 spin observable 给出极限，FE16 的有限一阶 count bound 防止局部计数质量逃到无穷；因此得到局部完整 count TV。将 marked component 截在固定盒并把逃逸归到 cemetery，局部 TV 与 FE3 的尾界合并，就是 FE18 的 complete-record TV。

ID10 再对有限 endpoint tuple-list 应用此 theorem；list 外的未归一化质量由 \(\sum a(\text{tuple})\) 的可和尾一致控制。对 \(a(a,b)=w_aw_b\)，该尾可和，normalizer 是同一原 \(V_w\)，其正极限使归一化 endpoint/component law 也在 TV 下收敛。这样得到的是原两色整数 current complete marked-component record，不是另造的 comparison coupling。

\(C\) 的 complete record 包括两色在 induced \(C\) 内的整数 counts 和零 crossing。由第一色 counts 的 parity、原 marks，可确定其完整 odd marked component \(S\) 及 \(\xi\)。所以 joint \((C,\mathscr N)\) 是这一 record 的可测推送，TV 收缩足以传递它。只知道 union support 的二值记录则不够，但本稿采用的 FE/ID theorem 保留了颜色和整数 counts。这里没有断言两个整个无限 current configurations 在 TV 下收敛。

### 5.2 条件概率不直接取极限，传其积分形式

有限图中，将 NSR11 乘以 bounded nonnegative native-record function \(\varphi\)，并限制它仅在 \(S\subset K_0\) 上非零。对有限 \(J\) 和 \(a_z\ge0\) 求和即 NSR31。左右分别以
\[
\|\varphi\|_\infty\sum_{z\in J}a_z,\qquad
\|\varphi\|_\infty|K_0|\sum_{z\in J}a_z
\]
界住。右侧的 graph-dependent coefficients 只涉及有限个 \(G(z-x)^2\)，逐项极限因此在这些 indices 上一致。complete-record TV 加这个有限 coefficient convergence 传递全部积分不等式。

令 \(K_0=Q_{MR}\)、\(J=Q_R\)、\(a_z=w_z/\lambda\)，对所有 such \(\varphi\) 成立，才由 conditional expectation 的定义得到 NSR26。既不需要未知 infinite conditional partition quotient，也不需要对 conditional probability 作未经证明的逐记录极限。native event \(E_M\) 可保留在任意测试函数上，因此条件式的量词完全足够用于 NSR28。

### 5.3 容量期望与观察 cutoff

每个固定有限 \(A\) 上，limiting finite spin marginal 仍 full support，\(G_A\) 严格正定。把非负试验归一化到 Euclidean unit sphere 的紧子集，分母有正最小值，故 source potential、\(G_A\)、\(V\) 的收敛给 \(c_{w,H}(A)\to c_w(A)\)。再用 \(0\le c_{w,H}\le1\)、complete-record tightness／TV，便能传随机 \(S\) 的容量期望；不要求 random inverse 一致有界。

任意非负 observation test 先在有限窗使用 NSR15，随后 monotone convergence。full Gaussian 的确定性能量 NSR30 有限，故其 cutoff 可合法去除。更一般 infinite test 的成本仍必须有限才能得到非平凡定量界。源尺度与 localization 参数先固定，outer free volume 后取极限，再去各固定可和 cutoff，最后才改变 \(R\)。没有需要在增长 \(R\) 上一致的 outer-volume threshold。

## 6. All-real native localized quantile 的完整重建

### 6.1 Gaussian normalization 与 CT 的准确作用

PSD 的原 covariance 有正 spectral measure，lattice Gaussian 的 Fourier series 非负，因此 \(G*w_R\) 为 positive definite，最大绝对值在零点。entrywise positivity 给 \(0<F_x\le\lambda\)。Gaussian 自卷积及 uniformly shifted lattice sum 又给
\[
W\asymp R^3,\qquad cW\lambda\le V\le W\lambda.
\]
这些是原 full-state 的关系，没有施加在条件删域或 arbitrary finite graph 上。

同一 Gaussian 还直接给
\[
F_x=w_x\sum_zG(z)w_z e^{x\cdot z/R^2}
=w_x\sum_zG(z)w_z\cosh(x\cdot z/R^2)
\ge\lambda w_x.
\]
用偶性配成 cosh 的和绝对收敛。NSR20–NSR21 对每个实 \(R\ge1\) 有效，不需要 lower power 或 SQ。

CT2 的 MMS averaging 加 sliding IR 对 \(m=\lfloor R\rfloor\)、\(n=|z|_\infty\) 给
\[
G(z)\le C\lambda_R/[R^2(1+|z|_\infty)]\quad(|z|_\infty\ge R).
\]
CT 先截 endpoint 的 Gaussian tail，再对内源使用六个 reflected screens；两部分分别是 \(O(e^{-cM^2})\) 与 \(O(M^{-1})\)。它的 all-real 常数来自 floor rounding 及原尺度的 Gaussian estimates，未在 selected radii 之间插值。

R1 必须保留这个准确的 finite-volume normalization。若 \(w_H=w_R1_H\)、\(V_H=E_HM_{w_H}^2\)，CT6 直接给的是
\[
\frac{V_H}{V_R}\,
Q_{w_H}^{H}(C\not\subset Q_{MR})
\le C_{\rm CT}/M.
\]
在固定 \(R,M\) 下，\(V_H\to V_R\) 和 complete-record TV 才给无限律 NSR22。主证明之后只需要这一无限律概率。因此改正原文字不会改变 NSR4 的假设或结论，但不能略去 finite \(V_H/V_R\) 而声称 CT6 直接给原式的有限归一化概率。

### 6.2 从 augmented 二阶矩得到 native 质量事件

令 \(m_C^0=\lambda^{-1}\sum_{x\in C\cap Q_R}w_x\)。singleton identity 和 \(F_x\ge\lambda w_x\)、\(V\le W\lambda\) 给
\[
Em_C^0\ge W^{-1}\sum_{x\in Q_R}w_x^3\ge a_0>0.
\]
逐格点 Gaussian count 可选 fixed \(a_0\le1\)。包含对角的 unsharpened two-visit bound 给
\[
E(m_C^0)^2\le E\mu_C(\mathbb Z^3)^2
\le\frac2{V\lambda^2}\sum_{x,y}w_xw_yG_{xy}F_xF_y
\le2.
\]

取一个 fixed \(M\ge4\)，使 \(\sqrt{2C_{\rm CT}/M}\le a_0/2\)。记 \(E_M=\{S\subset Q_{MR}\}\)、\(Z=m_C^0 1_{E_M}\)。因 \(S\subset C\)，
\[
E Z\ge a_0/2,\qquad E Z^2\le2.
\]
这里没有把 \(S\) 重新按 localization 条件抽样。

由已经传过极限的 NSR31，
\[
E[Z\mid\mathscr N]\le
1_{E_M}\sum_{x\in S,z\in Q_R}\frac{w_z}{\lambda}G(z-x)^2.
\]
在 \(E_M\) 上 \(z-x\in Q_{(M+1)R}\)，且 \(w_x\ge e_M=e^{-3M^2/2}\)。于是以
\[
b_M=e^{3(M+1)^2/4},\qquad A_M=b_M/e_M
\]
有 \(E[Z\mid\mathscr N]\le Y=A_M\mathcal B_Rm_S1_{E_M}\)。

重要的是 \(Y\) 是 native-record 可测。取 \(a=a_0/4\)，则
\[
E Z
=E[Z1_{\{Y\le a\}}]+E[Z1_{\{Y>a\}}]
\le a+\sqrt{E Z^2\,Q_w(Y>a)}.
\]
第一项必须使用条件不等式；单独一个 native mean 下界不能得到此结论。代入前两个矩界，得到
\[
Q_w\left(E_M,\ m_S>\frac{b_0}{\mathcal B_R}\right)
\ge\eta_0,\qquad
b_0=\frac{a_0}{4A_M},\quad \eta_0=\frac{a_0^2}{32}.
\]
NSR28 的 event、严格阈值、常数与原律全部一致。它是 ND9a 条件机制在此 Gaussian/localized 设置中的合法应用。

### 6.3 同一事件的容量能量

取 \(\mu_S(x)=w_x1_{\{x\in S\}}/\lambda\)。每个 realized \(S\) 有限且至少含物理 root，故 \(m_S>0\)、\(I_R(S)>0\)。相同容量试验给 \(c_w(S)\ge m_S^2/I_R(S)\)。由 NSR15 与 exact Gaussian convolution，
\[
E I_R(S)
\le\frac2{\lambda^2}\sum_{x,y}w_xw_yG(x-y)^2
\le C_E\frac{R^3\mathcal B_R}{\lambda^2}.
\]
shifted Gaussian sum 对所有 \(z\in\mathbb Z^3\)、所有 real \(R\ge1\) 一致为 \(O(R^3)\)；\(\mathcal B_R\) 有限且至少为其对角 1。

Markov 排除
\[
I_R(S)>\frac{2C_E}{\eta_0}
\frac{R^3\mathcal B_R}{\lambda^2}
\]
的概率至多 \(\eta_0/2\)。与 NSR28 相交后，native 概率至少 \(\eta_0/2\)，而同一 \(S\) 上
\[
c_w(S)\ge
\frac{b_0^2\eta_0}{2C_E}
\frac{\lambda_R^2}{R^3\mathcal B_R^3}.
\]
这正是 NSR4。三个事件不需要独立；其阈值常数不随 \(R\) 改变。capacity mean 再乘该固定事件概率，physical defect 再用 \(Ec_w\le2\delta\)，得到主稿所述数值 floor。

## 7. NSR1–NSR31 覆盖表

下表记录的是上面完整重建后的逐式判断，不是仅按式号扫读。

| 式号 | 判断与关键边界 |
|---|---|
| NSR1 | 正确列为尚未支付的 scale-independent mean-capacity 目标；未被后面的衰减 level 证明。 |
| NSR2 | 通过；nonnegative trial、same-law Cauchy–Schwarz、\(F_xF_y/V\) cancellation。 |
| NSR3 | 通过；\(h=w/F\)、\(h\cdot r=1\)、\(\mathcal I\ge1\)，普通 \(K^3\)，最终常数 \(1/4\)。 |
| NSR4 | 通过其推导；all-real、完整 native \(S\)、共同 mass／energy／containment event；依 R1 精确陈述 CT 来源。 |
| NSR5 | 通过；finite full support、empty set 取零、归一化容量在 \([0,1]\)。 |
| NSR6 | 通过；positive capacity 包含于 signed linear prediction，后者包含于完整 spin posterior。 |
| NSR7 | 通过；NA 两个不同 ratio powers 与 crossing factors 均保留，cemetery 单独处理。 |
| NSR8 | 通过；新 NP19/NP24；不同点 \(G<1\)，\(G=0\) 的零质量无除零。 |
| NSR9 | 通过；singleton 对角 exact coefficient 1，物理 repeated marks 不删除。 |
| NSR10 | 通过；ND 完整 query-component 避免求和；第二 vacuum 在 full graph。 |
| NSR11 | 通过；条件 NSR10 加 vacuum singleton switching／union bound。 |
| NSR12 | 通过；原 \(q\) 的下要求 \(Kq\ge r\)，没有赋予 native augmented singleton law。 |
| NSR13 | 通过；所有 occupied \(F_x>0\)，非负 energy。 |
| NSR14 | 通过；样本容量试验，\(m_g=0\) 先处理。 |
| NSR15 | 通过；只对非负系数使用 \(S\subset C\)，对角 \(H_{xx}=1\)。 |
| NSR16 | 通过；仅在 nonnegative cone 上定义，分母严格正，无 signed PSD 前提。 |
| NSR17 | 推导通过；文字依 R2 限定 fixed \(L>0\)、real \(R\ge1\)，一般 summable source 自己的 defect。 |
| NSR18 | 通过；NT/NL exact density、TV convention、edge-to-vertex 的 \(1/2\) 计数与固定 positive attenuation。 |
| NSR19 | 通过；确定性 \(h\ge0\)、对称 \(K\)、NSR12 与 NSR2。 |
| NSR20 | 通过；原 full-state spectral positivity／Gaussian convolution；无 SQ 或 lower power。 |
| NSR21 | 通过；even \(G\) 的 cosh identity；每个固定 \(x,R\) 绝对收敛。 |
| NSR22 | 无限实际律概率通过；有限图直接输入须按 R1 保留 \(V_H/V_R\)。 |
| NSR23 | 通过；source normalizer 与核心 Gaussian count 的方向、\(\lambda\) 次数正确。 |
| NSR24 | 通过；两访收缩恰得 \(\le2\)，含重复观察点。 |
| NSR25 | 通过；\(E_M^c\subset\{C\text{ escapes}\}\) 和 Cauchy–Schwarz，不用独立性。 |
| NSR26 | 通过；由 NSR31 对全部 localized native tests 导出，条件之律正确。 |
| NSR27 | 通过；有限 displacement box、\(e_M,b_M,A_M\) 均 fixed，非负 Gaussian weight。 |
| NSR28 | 通过；conditional first moment 加 augmented second moment，确实是 native fixed-probability event。 |
| NSR29 | 通过；full Gaussian 源逐点严格为正，确保 realized trial 的 \(m_S,I_R>0\)。 |
| NSR30 | 通过；Tonelli／observer cutoff、uniform shifted Gaussian lattice sum、original-source energy。 |
| NSR31 | 通过；bounded integrated inequality、完整 two-color integer record TV、有限 covariance coefficients。 |

## 8. 必要修订、贡献范围与原题

**R1：修正有限体积来源的归一化表述。** 初次冻结稿第 299、422、437 行的相关说明，必须准确区分 CT6 的 finite unnormalized mass bound 与 CT9 的 infinite normalized probability。可写出本报告 §6.1 的含 \(V_H/V_R\) 的有限式，然后明确固定 \(R,M\)、先 outer limit 的顺序。不要为了维持旧文字而增添一个未经证明、对所有 finite \(H,R\) 一致的 variance-ratio 下界。

**R2：明示 NSR17 的尺度域。** §3.1 指定 fixed \(L>0\)、real \(R\ge1\)。例如 \(D=\{0\}\) 在任意小 \(R>0\) 仍有非零对角项，而裸 \(R^{6-2p}\) 趋零；这说明范围文字应当补全，虽然它不影响大尺度结果。

两项均已在审查中及时向作者与 root 指出；作者确认保留旧冻结件供全审，待全文意见收束后修订。没有第三项需要撤回主定理的修改要求。

NSR2 的任意非负权重／无 lower-potential 形式与其 deterministic convolution consequence，是明确可用的有限图组合。NSR4 的结论是原 native 奇边集合的 localized capacity quantile。Gaussian energy algebra 已见 SPC，conditional-quantile 机制已见 ND9a，平方根和对 two-sided-power 假设的数值 floor 已见 NA/NT；本稿对这些既有结果的署名与数值范围没有越界。

若另假设 \(G(x)\asymp(1+|x|)^{-p}\)，\(1<p<3/2\)，则本 level 为 \(R^{4p-6}\)；\(p=3/2\) 时为 \(\log(2+R)^{-3}\)。这些都可以趋零。fixed positive event probability 不等于 fixed positive capacity level。NSR3 也明确留下其 deterministic convolution cost；只有 IR majorant 不能将它控制成统一有限常数。

因此本稿没有支付 NSR1，没有证明 positive non-Gaussian amplitude，也没有解决原题的同一 fixed pure-power normalization、全部实网格的 full field limit、全部 Schwartz 混合矩、完整 OS／clustering 或全部 finite-admissible Möbius／SCT covariance。原题仍 OPEN。审查不会以 finite exact identities、来源阅读量或两项术语修正把这些未闭合目标改写为完成。

## 9. 修订版最终绑定

**最终独立审票：PASS。**

| 项目 | 最终已审身份 |
|---|---|
| 文件 | /workspace/scratch/b95d938bf448/ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-spatial-response.md |
| 作者 | /root/native_route |
| 字节数 / LF | 40,300 bytes / 499 LF |
| Git blob SHA-1 | 666c9631245d3bfe7e665104914cd39eb83f324c |
| SHA-256 | 1ff4f9a9e4ba177cb6fc2c2545babafe2b879ee8bc0cb5e6c542d6d59ed9e890 |
| checkpoint | 19160e9dede421565ba20ad4490b228bbfda5ea0，未改变 |
| 审查方法 | 初次 490 LF 全文独立重建；完整 unified diff；修订后 499 LF 全文重新读取；直接 operative 来源按 §2 的实际深度核对 |

新件的 SHA-256、Git blob 与 bytes/LF 均由本审查者直接重新计算，匹配作者报告。一次元数据读取发生临时 transport disconnect，随后成功重试了相同只读检查；没有将失败调用当作验证成功。

完整差异只有以下范围：

1. 第 193 行补 fixed \(L>0\)、每个 real \(R\ge1\)，落实 R2。
2. §5.1 增加保留 \(V_{R,U}/V_R\) 的有限未归一化逃逸式，并以 fixed \(R,M\) 的 normalizer convergence／complete-record TV 推得 NSR22，落实 R1。
3. §6 对 CT6／CT9 的文字保持相同 finite-mass→infinite-probability 顺序，不再声称无需归一化因子的有限图概率上界。
4. §6、来源表和链接补入作者实际新读的 FE、ID，范围分别准确指向 fixed-source integer-record TV 与 summable endpoint-mixture TV。两份源本次已由审查者各自独立全文读取，blob 与新增来源行相符。

所有 NSR1–NSR31 主公式、law definitions、conditional-quantile 常数与新旧结论的区别均保持不变；新无编号有限式是 CT6 按实际 normalizer 展开的合法写法。复读未发现修订造成新的量词问题。R1、R2 已全部关闭，没有未完成的审查修订要求。

此 PASS 的范围是本文重建过的 NSR2／NSR3／NSR4 与附属 NSR17／NSR18 的确切模型、hypotheses、normalization 和限序。它不承诺 \(\lambda_R^2/(R^3\mathcal B_R^3)\) 有正下极限，不给 H 的 signed PSD 定理，不把 \(T\) 或 \(C\) 换为 \(S\)，也不证明原非高斯共形全标度极限。若后续改变数学正文或适用范围，不能自动沿用本次 exact-byte binding。

签署：/root/native_review，原候选形成过程的非贡献者；解析全文审查完成。

[NP]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-prediction-hit-kernel.md
[ND]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-2/msg/native-decoration-capacity.md
[CT]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/component-containment-and-reflected-hilbert-tails.md
[SPC]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/single-positive-component-capacity.md
[NA]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md
[NT]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-2/msg/native-thermal-stability.md
[NL]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-2/msg/native-component-laplace.md
[FE]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fixed-source-current-exhaustion.md
[ID]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/summable-critical-current-deletion.md
[OLD]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-path-capacity-anchor.md
[ADC]: https://arxiv.org/html/1912.07973v4
