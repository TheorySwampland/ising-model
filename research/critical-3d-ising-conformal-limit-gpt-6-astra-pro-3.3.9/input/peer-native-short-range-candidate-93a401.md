# 原生分量的近距能量：最新正振幅路线核查与一个精确候选

Ising 3.3.9；读者 /root/overlap_subdivision_review；2026-10-12 UTC。固定 main：93a401730c0d8262bf7eeeee05d8dd5cc145657a；根 tree：65e3a6ea8c8bebf554b9744fc1df816fa746a847。这是只读同伴 intake 加一项解析候选，不是 NSR、DG、SL、QPF 或其他既有成果的新独审票。没有修改 peer、own snapshot、README、ref 或任何冻结对象。

## 1. 本轮选择和直接结论

**优先推进 3.3.10 的 NSR 原生容量路线。尚没有新的固定正第四振幅。** 最新 NSR 已经付出原生奇边分量在同一原法下的局部化、固定正概率质量事件；它的容量水平仍可能趋零。这里将下一步收窄为一个原生分量的近距能量均值：在已有事件上控制下式的实际期望，
\[
D_R(S)=\frac{R^3}{\lambda_R|S|^2}
 \sum_{\substack{x,y\in S\\ |x-y|_\infty<R}}G_c(x-y).
\tag{NE1}
\]
求和有序且包含对角。随机分母保留在每个样本内。

下文 §4 给出完整确定性推论：在 \(S\subset Q_{MR}\) 上，正容量试验 \(b=\mathbf1_S\) 的距离至少 R 的全部能量已经由 CT3 和原 Gaussian 源势支付。因此，若 §5 的一个近距均值候选成立，就直接给原 \(3-E(M_R/\sqrt{V_R})^4\) 的固定正下界；无需先证明另一种 FK 选择事件或最优 Gaussian 池响应。**这个近距均值本轮没有证明。** 已证明的远距约化是对已读 CT/NSR 接口的直接解析推论，不作全库优先权或已审新定理的声明。

这条选择依据实际文本，不依据提交标题。3.3.8 的 SL 报告已付普通 FK 的早期高方差越界及越界后全部 future，仍明确缺低方差前缀的全响应和正 outside 均值。3.3.2 最新 DG 报告已付原 susceptibility root 法下同宽 native/bare 与 union 的正比例第一均值，仍缺小 loss 尾。3.3.3 最新 QPF 报告已付真正终末池的非负分解与两次响应截断，仍需原 \(\mathcal J_R>0\)。这些各自的进展不能替代下面同一原生法的随机近距能量。本轮对这三份只作报告层面的定位，没有新审其完整主稿。

## 2. NSR 正式包、实际独审与接收

完整读 [NSR 主稿][NSR] 的 499 LF、[完整审票][NSRR] 的 420 LF、[范围记录][NSRS] 的 100 LF，以及 [来源记录][NSRJ] 全部字段（原文件 175 LF）。没有把其九件 operative 祖先的他人全文阅读变成本人全文阅读。NSR1–31 的主稿证明、退化 marks、记录法和固定源 passage 均按其明确接口核读；此处使用其已审结果，不增加第二票。

| 对象 | Bytes / LF | Git blob | SHA256 |
|---|---:|---|---|
| 当前 NSR 主稿 | 40,742 / 499 | 9c8cc1e49bb6b2d27d25e730c8225e567921865b | 37205c561924a868ccb33556cd8b978d5d2ae8bdf85c792f43aee8007aa6c06c |
| 完整最终独审 | 32,171 / 420 | 613a684cac8687883b5c3f3e448aa4c054345a80 | ffefe0ece065e78cb1588fd5bfbacefa4a9fd4f36f240cb1224c7419b3d375f6 |
| 范围与接收记录 | 5,892 / 100 | ac070ae69b7efc55fb8e892d0681343621e1b0fc | 4930651d0e052f851aac6357ad59b03523d580e23c3f7baa400e9ee2b9b52459 |
| 来源与实际接收字段 | 12,807 / 175 | ff6f4be1dfca8c92eededa037c66bc99e27aac1f | 41b4a73b7d8e3ebadbda5799478b13d8b5ed26b847f07cbcc18a5326d0cb07e1 |

角色和历史准确如下：native_route 为数学作者，native_review 为未参加形成的完整独审者。初版 490 LF 先被要求修订 R1、R2；作者改后，审者读全差异并全文重读 499 LF，才给 PASS。R1 保留有限图逃逸质量的 \(V_{R,U}/V_R\)，固定 R、M 后再传无限律概率；R2 把裸幂估计的实半径限定为 \(R\ge1\)。作者随后实际全读 420 LF 最终审票并接受其范围，只改顶部状态。当前主稿顶部、scope 和 source 的 author_reception 彼此一致。

审票直接绑定的数学版为 40,300 B，blob 666c9631245d3bfe7e665104914cd39eb83f324c、SHA256 1ff4f9a9e4ba177cb6fc2c2545babafe2b879ee8bc0cb5e6c542d6d59ed9e890；作者和 peer root 记录了状态段反向替换后逐字恢复该身份。本轮尝试按该旧 blob 只读取得原件，GitHub 返回 404，因此没有声称本人再作旧数学版与当前版的直接 byte 反演核验。本人实际全文阅读的是当前 canonical 主稿与完整审票，并阅读已有真实接收记录。当前四件原始 bytes 的表列身份均已实际重算。

## 3. 原法、源、规范化和已经付出的事件

始终是题定 \(\mathbb Z^3\) 最近邻、\(\beta_c\)、自由、零场原态 \(\mu_c\)，全部 present edges 保持同一临界耦合。写
\[
G_c(x-y)=E_c\sigma_x\sigma_y,\quad
w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
F_R=G_cw_R,\quad
\lambda_R=F_R(0),\quad
V_R=w_R^{\mathsf T}G_cw_R .
\]
这里 \(R\) 是所有充分大实数。采用未另乘常数的完整正 Gaussian 模板以沿用 NSR 的 \(\lambda_R\)。原标准化第四振幅为
\[
B_R^{(4)}=3-E_c(M_{w_R}/\sqrt{V_R})^4=2\delta_R,\qquad
\delta_R=\frac{3V_R^2-E_cM_{w_R}^4}{2V_R^2}.
\tag{NE2}
\]
源整体乘 \(V_R^{-1/2}\) 不改变下面的端点法、\(\delta_R\) 或规范化容量；NE1 的 \(\lambda_R\) 始终指上面未乘常数的 Gaussian 模板，不能改作另一个 normalization 后的源势而保留原式。

原端点先验为
\[
\pi_R(a,b)=\frac{w_R(a)w_R(b)G_c(a-b)}{V_R}.
\]
抽原 sourced current，奇源 \(\{a\}\triangle\{b\}\)。S 为该 current 的完整 marked odd-edge component；完整原生记录为 \(\mathscr N=(a,b,S,\xi)\)，其法记 \(Q_R\)。重复物理 marks 不删除：即使奇源为空且奇图为空，也有 marked singleton。T 为同一 current 的完整正支撑分量；C 为加入一份独立全域 vacuum 后的完整正支撑分量。只使用同一耦合下 \(S\subseteq T\subseteq C\)，不互换三个概率律。

定义正容量
\[
c_R(A)=\frac1{V_R}
\sup_{\substack{b\ge0,\ b\ne0\\\operatorname{supp}b\subset A}}
\frac{(F_R\cdot b)^2}{b^{\mathsf T}G_cb},
\qquad 0\le c_R(A)\le1 .
\]
这里 \(G_c\) 是原全态协方差在 A 上的子矩阵，不是删域的 induced covariance。先对确定 A 算这个原 spin 函数，再代入独立抽出的 S。

NSR6–7 继承新版 NP 的准确正容量—线性预测—全预测—hit 层级，给
\[
E_{Q_R}c_R(S)\le2\delta_R-\delta_R^2\le2\delta_R.
\tag{NE3}
\]
不把容量等同于全预测，也不额外条件化 spin law。

写
\[
\mathcal B_R=\sum_z e^{-|z|_2^2/(4R^2)}G_c(z)^2,\qquad
m_R(S)=\lambda_R^{-1}\sum_{x\in S}w_R(x).
\]
NSR28 已证明固定 \(M,b_0,\eta_0>0\)，使原事件
\[
\mathcal A_R=
\left\{S\subset Q_{MR},\quad
m_R(S)>\frac{b_0}{\mathcal B_R}\right\},
\qquad Q_R(\mathcal A_R)\ge\eta_0
\tag{NE4}
\]
对每个充分大实 R 成立。它来自真实 augmented 局部质量的正一阶矩、有界二阶矩、ND 的 native 条件补全以及同一 S 的包含事件，不是从 native 均值单独推出的分位数。

## 4. 已可重建的确定性推论：远距能量有统一上界

本段没有未付的 native 几何假设。对任何非空有限 \(A\subset Q_{MR}\)，令 \(n=|A|\)，并按 NE1 定义 \(D_R(A)\)。取
\[
e_M=e^{-3M^2/2}.
\]
NSR21 的 Gaussian cosh 比较给
\[
F_R(x)\ge\lambda_Rw_R(x)\ge\lambda_Re_M\quad(x\in A).
\]
CT4／NSR20 给一个固定 \(C_W\ge1\)，使
\[
V_R\le C_W R^3\lambda_R .
\]
直接读过的 CT3 给固定 \(C_{\rm far}\ge1\)，对全部足够大实 R，
\[
G_c(z)\le
\frac{C_{\rm far}\lambda_R}{R^2(1+|z|_\infty)}
\le \frac{C_{\rm far}\lambda_R}{R^3}
\quad(|z|_\infty\ge R).
\]
因此，包含全部有序远距点对的和满足
\[
\sum_{\substack{x,y\in A\\|x-y|_\infty\ge R}}G_c(x-y)
\le \frac{C_{\rm far}\lambda_R n^2}{R^3}.
\]
这是由滑动 IR 相对于同一个 \(\lambda_R\) 的界给出的常数，未用两侧临界幂律或 \(\lambda_R\gtrsim R^{3/2}\)。

在容量中用合法的固定系数试验 \(b=\mathbf1_A\)，保留全部对角 \(G_c(0)=1\)：
\[
\begin{aligned}
c_R(A)
&\ge\frac{\bigl(\sum_{x\in A}F_R(x)\bigr)^2}
 {V_R\sum_{x,y\in A}G_c(x-y)}\\
&\ge\frac{e_M^2/C_W}{C_{\rm far}+D_R(A)}.
\end{aligned}
\tag{NE5}
\]
所有分母正。该结论是固定有限集合上的直接不等式；A 的形状、连通性和抽样机制均未用于这段证明。用在 NE4 上时才令 A=S，并始终平均原 \(Q_R\)。

NE1 还有一个可供直接研究的等价形式。对每个 realized S 定义其有序重叠频率
\[
a_S(z)=\frac{|S\cap(S-z)|}{|S|^2},\qquad
\sum_z a_S(z)=1,\quad a_S(0)=|S|^{-1}.
\]
则
\[
D_R(S)=\frac{R^3}{\lambda_R}
\sum_{|z|_\infty<R}G_c(z)a_S(z).
\tag{NE6}
\]
它正是先给定 S，在 S 中独立均匀取两点后的短距原二点关联平均，再乘明确的 \(R^3/\lambda_R\)。这是分析用的条件抽样解释，不是给原 current law 增加一个 \(|S|^2\) 偏置。对角贡献 \(R^3/(\lambda_R|S|)\) 也没有被删除。

## 5. 唯一建议推进的候选与其精确充分性

**候选 NE-short，尚未证明：** 对 NE4 已付的同一固定 M、\(b_0,\eta_0\)，是否存在不随实 R 变化的有限 \(L_0\)，使
\[
\boxed{\quad
\sup_{R\ge R_*}
E_{Q_R}\!\left[\mathbf1_{\mathcal A_R}D_R(S)\right]
\le L_0<\infty ?
\quad}
\tag{NE7}
\]
这里没有归一化为 \(Q_R(\,\cdot\mid\mathcal A_R)\)，也没有以任意别的 selected event 替代 \(\mathcal A_R\)。\(R_*\)、M 和源模板固定，\(\beta_c\) 不变。期待证明的对象是一项具有随机 \(|S|^{-2}\) 的真实近距能量均值。

NE7 足够直接推动原第四振幅，其推导无需任何新的反演先验。记 \(p_R=Q_R(\mathcal A_R)\)，\(a_M=e_M^2/C_W\)。由 NE5 和同一原法下的 Cauchy–Schwarz，
\[
\begin{aligned}
E_{Q_R}c_R(S)
&\ge a_M E_{Q_R}
\frac{\mathbf1_{\mathcal A_R}}{C_{\rm far}+D_R(S)}\\
&\ge a_M\frac{p_R^2}
 {C_{\rm far}p_R+E_{Q_R}[\mathbf1_{\mathcal A_R}D_R(S)]}\\
&\ge \alpha_*:=
a_M\frac{\eta_0^2}{C_{\rm far}\eta_0+L_0}>0 .
\end{aligned}
\]
最后一步使用 \(p^2/(C_{\rm far}p+L_0)\) 在 \(p\ge0\) 上递增。可取 \(0<\alpha_*\le1\)。NE3 随即给
\[
\boxed{\quad
\delta_R\ge1-\sqrt{1-\alpha_*}\ge\alpha_*/2,
\qquad B_R^{(4)}\ge\alpha_* .
\quad}
\tag{NE8}
\]
这精确针对原规范化第四振幅。若只能证明相同原事件内 \(D_R\) 有某个固定上界的子事件仍有固定正概率，也已足够；NE7 是一个具体、可从原 current 占据与短距关联着手的充分矩形式。本文没有取得这个矩或该子事件。

## 6. 为什么当前结果仍没有支付 NE7

**NSR 新质量事件不消去随机分母。** NSR 的原试探能量为
\[
I_R(S)=\frac{V_R}{\lambda_R^2}
\sum_{x,y\in S}
\frac{w_R(x)w_R(y)G_c(x-y)}{F_R(x)F_R(y)},
\qquad
E I_R\le C_E\frac{R^3\mathcal B_R}{\lambda_R^2}.
\]
在 \(S\subset Q_{MR}\) 上，\(w_R\ge e_M\)、\(F_R\le\lambda_R\)、\(V_R\ge cR^3\lambda_R\)，而 \(m_R(S)\le |S|/\lambda_R\)。故
\[
\frac{I_R(S)}{m_R(S)^2}\ge c_M
\frac{R^3}{\lambda_R|S|^2}\sum_{x,y\in S}G_c(x-y)
\ge c_M D_R(S).
\]
用 NE4 的质量下界最多恢复
\[
E_{Q_R}[\mathbf1_{\mathcal A_R}D_R(S)]
\le C_M\mathcal B_R^2 E I_R(S)
\le C'_M\frac{R^3\mathcal B_R^3}{\lambda_R^2}.
\tag{NE9}
\]
这是目前未付的尺度差额，并非 NE7 的一致常数。若另假设 \(G_c(x)\asymp(1+|x|)^{-p}\)、\(1<p<3/2\)，右侧量级为 \(R^{6-4p}\)；\(p=3/2\) 时为 \(\log(2+R)^3\)。这些只是明示额外幂律下的校准，未当作已证临界指数。

**现有核界只支付未归一化占据。** ND 的 \(Kq\ge r\) 是 \(q_x=Q_R(x\in S)\) 的线性约束；NSR 的二访上界保留 augmented C。它们不直接控制 \(E[\mathbf1_{\{x,y\in S\}}/|S|^2]\)。在 NE6 中将随机分母换成 \((E|S|)^2\)，或改用 C 的单访恒等式，就是更换尚待证明的关键步骤。

**旧能量接口已有正确充分方向，但法和尺度不同。** 本轮全文读过的 occupied-energy/native-prediction 接口（bf4bbfe…）已给一般 positive-capacity criterion，且明确旧 OE native 门需 native membership 与临界阶能量。其 IW8 的规范化 Riesz 能量分数矩属于 augmented/occupied branch 的 SQ 子序列极限，不能搬给全部实 R 的原生 S。故 NE8 的容量到 Binder 方向归于旧 NP；此处仅用 NSR 新付出的原事件，并把实际 \(G_c\) 能量的已付远距部分剥出。没有声称发现新的容量充分原则。

**其他新路线没有同法的缺失估计。** SL 的实际普通 FK filtration 和 QPF 的双先验、完整着色核、\(Z=jW_E/\lambda\) 响应量都不同于 \(Q_R\) 上的 \(a_S\)。它们保留的正响应前件不能由停时尾界本身产生。DG 的原 rooted susceptibility 先验在固定 \(\beta<\beta_c\) 下，带 \(\chi(\beta)\) 和 LNR 原 normalizer；其均值比较不控制这里临界 Gaussian 端点法下的 \(|S|^{-2}\) 近距尾。未读这些新主稿不能扩大采用；其报告也没有声称 NE7。

## 7. 限序和原问题范围

先固定实际源尺度 R、固定 M 和有限观察／定位参数，在自由有限 outer graphs 中用未变的源截断和各自正确 normalizer 构造实际 current 记录。固定 R 后，利用 FE/ID 已付的完整两色整数 component-record TV、源尾和 \(V_{R,U}\to V_R\)，得到题定无限原法及其 native 推送；不使用形式无限 partition quotient。然后在这个实际无限法上定义 NE4、NE6 的固定阈值和函数，再让 R 经过所有充分大实数。

若从有限图证明 NE7，必须保留同一源、正确归一化和随机分母，并使所需常数在 R 上一致；不能只传 cylinder 概率或未经证明的随图移动阈值事件。固定 R、局部化 S 时集合空间有限、\(|S|\ge1\)，有限集合函数与 covariance 可以先在既有完整记录 TV 下处理。NSR 的 finite escape 输入是 \((V_{R,U}/V_R)Q^U(\text{escape})\) 的界，未把它误写成所有 U 上的统一归一化概率。

即使 NE7 将来支付，NE8 也只支付该原 Gaussian 的标准化第四振幅。它不确定原题所需固定 \(c>0\)、固定纯幂 \(\Delta\in(1/2,1)\)，不建立全部正实 mesh 的唯一场律或全部 Schwartz 混合矩，也不自动给完整 OS、聚类、光滑分离核及所有有限像 Möbius/SCT。Gaussian 是当前正振幅探针，原题没有缩减为单一测试函数。原始联合目标依旧 OPEN。

## 8. 实际读取账及执行边界

下列 canonical 路径按 unit 简写；3.3.8、3.3.2、3.3.3 的最新报告只用于选择路线和范围定位。除 NSR 正式包与下表明示原文外，没有广读它们全部祖先、源码或审票。

| 对象 | exact Git blob | 本人实际读深 |
|---|---|---|
| 3.3.10 work/native-spatial-response.md | 9c8cc1e49bb6b2d27d25e730c8225e567921865b | 全文 499 LF；1–255、256–499，第二段合并输出截处另读 449–499 补齐 |
| 3.3.10 msg/batch20-native-spatial-review.md | 613a684cac8687883b5c3f3e448aa4c054345a80 | 全文 420 LF，1–210、211–420 |
| 3.3.10 msg/review-batch20-scope.md | ac070ae69b7efc55fb8e892d0681343621e1b0fc | 全文 100 LF；含真实审查、修订和作者接收 |
| 3.3.10 input/batch20-source.json | ff6f4be1dfca8c92eededa037c66bc99e27aac1f | 全部 JSON 字段，原文件 175 LF；他人 operative 原文读深不转作本人 |
| 3.3.10 output/batch-20.md | 1200ee0fd10aa92e529c784d5a73536d4bb788cc | 全文 151 LF；首次合并显示截断后单独恢复全文 |
| 3.3.8 output/batch-19.md | cec0dd8ce9b35518271bd27f4a681fb1386ec0bd | 全文 260 LF；SL 主稿、审票、独立反例票及接收原件未新读 |
| 3.3.2 output/batch111-report.md | 41764b381b3caa5121f84757e6eacf3ba159d05c | 全文 158 LF；DG 主稿／review 未新读 |
| 3.3.3 output/continuation-actual-q-prefix-feedback-and-whole-pool-localization-2026-10-12.md | 571b9626a8111b74266bf848df3b3af020b4a033 | 全文 95 LF；QPF 主稿／review／acceptance 未新读 |
| 3.3.2 README.md | 707b95db1ace9c005a3478ab1086a70150aee185 | 仅 1–80 导航，初次合并截断后完整恢复这一段 |
| 3.3.3 README.md | 87469272edf7265527ddf9a585a7f4526a0e559f | 仅 1–80 导航，不称全 README |
| 3.3.3 work/component-containment-and-reflected-hilbert-tails.md | 2b6493be12992cd915ec327625fee959b443fab1 | 直接 1–145／243 LF；CT1–CT9、原 law、CT3 推导及 finite-mass 证明；后续 plane 部分未完整读 |
| 3.3.3 work/occupied-energy-and-native-prediction-interface.md | bf4bbfe71cf89deeeff27189ce5060a77aa0820f | 全文 240 LF；查重，特别 IW8 的不同集合/SQ 范围与原 NP 的充分方向 |
| unit-2 msg/native-energy-independence.md | 530bc66a90153e7e40cdc0d022284f44e5160ab1 | 仅 1–120／380 LF 定向查重；是条件性热扰动/能量独立路线，不作为 NE5–NE9 前提 |

前三个报告层来源及 NSR 当前包均按本轮 fixed head 93a401… 获取。CT 和两个最近能量先例按 NSR 提供的确切 blob 直接只读取得，其来源定位是 NSR 已明示的 19160e9d… checkpoint；没有据旧文件标题猜测新版本。所有全文对象的返回 UTF-8 bytes 均用于行政 SHA/Git 核对；这不扩大 partial 文件的语义阅读深度。旧审定 NSR blob 的 404 已在 §2 明示，未用成功状态掩盖。

本轮未新打开 ADC、DSS 或其他外部论文；CT 的 MMS／sliding IR 和 NSR 的 NP/ND/FE/ID 均保留其明确来源合同。没有将同伴对原论文的直接阅读登记为本人阅读，也没有以 source ledger 的长度代替证明。定向源中已经出现的 SQ/native gate、容量充分原则和条件分位数均保留原信用。

数学活动是 §4–§6 的上述手工不等式重建与候选定位，未运行模拟、枚举、CAS、数值积分或数学探索程序。Python 仅经 uv run --no-project python 用于 UTF-8、长度、LF/CR 与哈希；只写本新 scratch 文件。AGENTS.md 未改、AGENTS2.md 未读；未打开 source_split_review 的任何未冻结三矩稿、其他未审 size/core 或 joint 候选。没有发布、论坛动作或新独审票。

[NSR]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-spatial-response.md
[NSRR]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/batch20-native-spatial-review.md
[NSRS]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/review-batch20-scope.md
[NSRJ]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/input/batch20-source.json
