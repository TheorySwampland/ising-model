# CT：完整分量空间尾与反射 Hilbert 尾的来源审计

2026-10-08 UTC。Ising 3.3.3，第71批。采用 [CT1–CT15 正文](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/component-containment-and-reflected-hilbert-tails.md)与[完整独立非作者审稿](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-component-containment-and-reflected-hilbert-tails.md)。**完整分量逃逸与反射坐标尾在所列全实大尺度范围成立；NW 缺陷预算仍仅限原 SQ。原始非高斯全共形联合问题仍开放。**

## 1. 采用对象与审查角色

CT 作者为 current_six_degree_continuation 与 root。241 LF 作者正文于 2026-10-08 12:20:14 UTC 冻结。retained_profile_continuation 在冻结后首次读取新证明，未参与其冻结前论证；其294 LF完整独立审稿于12:43:33 UTC冻结，结论 PASS，无必修数学修改。根完整读取作者正文与所有作者元数据、完整审稿及其账本／协议／冻结字段，未发现必修问题。新独立非作者审查计数为 **1**，根的重构属于作者侧。

审稿者曾为旧 IH、PD、D、HG、CS 等上游成果作者，已在本次审稿和账本中明确。这不算对自己旧成果的新独审；IHR648 是 current 的新重构，其完整独审为 NI329，均与未恢复的旧 IH 作者正文区别。NCL 随附文本准确登记为作者自审，各 unit 地位不决定结论是否采用。

两篇 canonical 文稿仅各增加采用说明和空行，共增加2 LF；删除 LF3–4 可逐字恢复各自冻结原文。所有数学正文、原导航和原来源字符串不变。[冻结档案](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/component-spatial-tail-intake/frozen-manuscripts.json)保存两份原字串与可逆映射；[来源档案](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/component-spatial-tail-intake/source-identities.json)保存七份作者／审稿元数据原字串、来源身份及实际阅读范围。审稿 primary 返回捕获只保留精确身份和阅读范围，不重复整份返回文本。

| 冻结对象 | UTF-8 字节 / LF | Git blob |
|---|---:|---|
| CT 作者正文 | 20354 / 241 | 7b352b51a8e433be6f0793bae165fdeaf47615cc |
| 作者来源 intake | 8603 / 58 | 004575bb6f290425fb5dfe300c20aab07ee52486 |
| 作者 primary 范围 | 3965 / 83 | 4f2f235133af226ed7c5b1acf0f0d7f1b5b4738d |
| 作者来源账本 | 28422 / 613 | b12412ed7255eee4837bbb05034f28e596f620b7 |
| 作者冻结记录 | 8288 / 221 | c6f98508bdf5800cc8887a484ba679c71661504e |
| 完整独立审稿 | 32393 / 294 | 8359721c0197aa6d2287094f4bdc6953b809e190 |
| 独审来源账本 | 36854 / 771 | 9fa5cd0fe480e828903b67beb69b3a7d2332d141 |
| 独审身份协议 | 6231 / 61 | d98cfb600ba05adf1cd5ccc004c800474b0d55c3 |
| 独审 primary 捕获，身份核验 | 78399 / 57 | ed8d8ab953aab2b78843a9547b1cd4b62d43ce11 |
| 独审冻结记录 | 11206 / 289 | 38a4f37f760f01ab133846af528cb4de21c7f734 |

根对以上10件、19件 CT 直接来源、1件冻结后 P20 intake，共30件对象核验完整 UTF-8、LF、SHA256 及服务器 blob 身份。抓取整个对象不等于新读整个来源；阅读边界见第3节。

## 2. 新应用的完整证明接口

保留原临界零场最近邻自由态、原全 Gaussian 源 \(w_R\)、原 \(W_R=\sum w_R\)、\(\lambda_R=G*w_R(0)\) 与 \(V_R=G(w_R,w_R)\)。MMS 与滑动 susceptibility 界，在 \(m=\lfloor R\rfloor\ge R/2\) 后给
\[
G(z)\le \frac{C\lambda_R}{R^2(1+|z|_\infty)},\qquad |z|_\infty\ge R,\ R\ge R_0.
\]
原 Gaussian 正谱卷积及移位自卷积给
\[
W_R\asymp R^3,\quad 0\le G*w_R\le\lambda_R,\quad
cW_R\lambda_R\le V_R\le W_R\lambda_R.
\]
这些输入在所有充分大的实数 \(R\) 成立，不使用 SQ 的近场幂界，也不要求 Binder 缺陷趋零。

对确定性非负 \(b_R\le B w_R/\sqrt{V_R}\)，只得 \(V(b_R)\le B^2\)，没有隐含的方差下界。截取 \(d=b_R\mathbf1_{Q_{\lfloor MR/2\rfloor}}\)，原非负分量系数满足
\[
\sum_C\bigl(W_{b_R}(C)-W_d(C)\bigr)a_C^2
=V(b_R)-V(d)\le CB^2e^{-cM^2}.
\]
不重新正规化截断源。有限 free 图包含整个 \(Q_{\lfloor MR\rfloor}\) 和其外顶点边界，内部无洞。WSO／FE 的共同大环面反射证明先在每个这种图上控制完整分量逃逸；六个面取在坐标 \(\pm(\lfloor MR\rfloor+1)\)，反射源间距至少 \(MR\)。每面相关项不超过
\[
\frac{C\lambda_R}{MR^3}\left(\sum_xd_x\right)^2\le CB^2/M.
\]
加回源尾，得到 CT6
\[
\sum_{C\not\subset Q_{MR}}W_{b_R}(C)a_C^2\le CB^2/M.
\]
该界先统一于规定的有限自由外图，再用 FE／ID 已有完整记录法则通过固定 \(R,M,b_R\) 的无限体积极限。重复物理端点和 singleton 权重均保留。只有 canonical \(b_R=w_R/\sqrt{V_R}\) 方差为1，可直接读成概率界 \(C/M\)；一般非零源的概率界仍带 \(V(b_R)^{-1}\)。

对支撑于 \(D=\{x_1>0\}\) 的包络源，只取 \(C\subset D\)。IHR 已证的真实整微观平面 \(P\) 条件半空间独立与 RS 平方边缘比较给
\[
E(r_C^P)^2=a_{C\cup\theta C}\le s_C^D a_C,\qquad
r_C^P=E[L_C\mid\sigma_P].
\]
这是实际平方平面边缘下的平均界。有限 free 半盒展开与 Fatou 给
\[
\sum_{C\subset D}W_{b_R}(C)(s_C^D)^2
\le V_D^f(b_R)\le B^2.
\]
不另假定无限半空间电流的完整分量定理。在空间尾上用加权 Cauchy–Schwarz，得到 CT11–CT12：
\[
E\|v_R^{\mathrm{out}}(M)\|_{\ell^2}^2\le CB^2M^{-1/2},
\qquad
\|v_R^{\mathrm{out}}(M)\|_{L^2(\mu;\ell^2)}
\le CBM^{-1/4},
\quad v_R(C)=\sqrt{W_{b_R}(C)}r_C^P.
\]
平方范数期望与 \(L^2\) 范数的幂次不同。该坐标集没有包括碰到平面的分量。

CT13 的另一个应用在固定可和 \(b,q\) 下进行。对真实删集后的自由补图协方差差 \(B_C(i,j)=G(i,j)-G_{\mathbb Z^3\setminus C}^f(i,j)\)，零延拓后 \(0\le B_C\le1\)，故
\[
\Gamma_C(q)=\sum_{i,j}q_iq_jB_C(i,j)^2\le\|q\|_1^2.
\]
固定有限 \(C\) 先逐坐标过限，观察尾由 \(2\|q\|_1\sum_{i\notin J}q_i\) 一致控制；再用 ID 完整标记法则 TV 和有界收敛，通过实际随机有限删集的平均。无需共同的随机删集外盒阈值。

这传递 NW 原有限四点与两次访问恒等式，包括 \(B_C(i,i)=\mathbf1_{\{i\in C\}}\) 和全部重复标签。CT15 将 NW28 已有的 finite-outer limsup 识别为真实无限法则期望：
\[
E_{\mathcal Q_{w_R}}\Gamma_C(w_R/\lambda_R)
\le C\min\left(\sqrt{\delta_R},
  \frac{R^2}{\lambda_R}\delta_R^{2/3}\right).
\]
此式仍仅在原 **SQ**、原 **bulk** \(q=w_R/\lambda_R\) 下使用；其尺度范围不同于 CT6／CT11。既不证明 \(\delta_R\to0\) 分支存在，也不允许把分母替换成平面算符范数。

## 3. 已有成果归属与实际阅读

FE／ID 已建立固定与可和物理端点的完整 pair-source-plus-vacuum 分量记录法则；OL 已支付全 Gaussian 源及 occupied-record 接口。WSO／FE 的有限自由图反射 screen、RS 的平方平面系数比较、IHR 的实际整面固定分量通过是既有输入。Pro unit 的 NCL 已将反射、滑动界和源方差比较用于 compact native parity 的全尺度包含；CT 对它明确归属，不因 QT 部分结论选尺度而宣称此前不存在全尺度定位。CT 的新增内容是全 Gaussian 包络下未正规逃逸质量与实际反射 Hilbert 坐标的定量尾应用，以及 NW 有界量的实际无限法则识别。

作者与独审账本保留各自实际范围。独审本轮核对全部19件来源的完整身份；其中17件全文读取或完成 IHR 的精确 banner 去重，TP／TPR 仅各 LF1–155。IHR raw648、NI review329 全读；published650 删除 LF3–4 与 raw 精确相同。

根本轮全文读取新 CT241、新审稿294、作者 intake58、作者 primary83／ledger613／freeze221 全部字段、审稿 ledger771／protocol61／freeze289 全部字段。根对19件既有来源均新核验完整身份；其新数学阅读限于 NCL369 及自审37 全文、TP／TPR 各1–155、OL157–224、NW215–368、WSO88–143。此前在第70批真实全文读取的 FE215／FER139、ID260／IDR146、IHR648／IHRR329 沿用记录；根为历史 ID 审稿作者，这次不增加独审计数。RS 的完整平方边缘证明沿用第70批新读1–148范围。其余源不能因 identity 检查称作根新读全文。

[ADC 官方 v4](https://arxiv.org/html/1912.07973v4) 的日期为2021-06-17。根直接读取 MMS Proposition5.1 及相邻显示范围651–678、Theorem5.6完整陈述825–832和显示证明833–872，另读周围770–880；独审的精确范围为655–680、802–817、825–872、874–880。采用其中 \(d>2,\beta\le\beta_c\) 的既有滑动定理，在固定正 \(\beta_c\) 将 \(1/\beta_c\) 吸收入常数。没有将同论文的四维 Gaussian 结论用于三维，没有声称完整论文、祖先证明或原 PDF 字节身份已审计。ADS／DSS 保留 FE／IHR 已有并明确读取的来源链，本次独审没有冒称重新开启这些整篇论文。

## 4. 冻结后的 P20 intake

[独立记录的29 LF intake](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/component-spatial-tail-intake/postfreeze-P20-intake.md)是 CT 作者 current 在冻结后的只读来源比较，基于 main7404060d9785cf63ea89bda20f6b87b621e46131。current 完整读取 SG117、TG617 与其完整审稿399；根本轮只读该29 LF intake，没有据此自称新读 TG 的全部证明。源路径、blob 和精确范围均保留在该记录。

P20 使用 NS 同步双 sourced parity 法则，对确定性有限切边及可求和域族支付 confined-core 概率；它不同于 CT 的完整 pair+vac 分量。近最短 ambient induced path 排除有自己的 stretch 和域族条件，不覆盖所有低容量集合，也不直接给原同一记录的残留协方差下界。这次比较不增加 CT 前提或修改任一冻件。P20 的另一个 residual-transport 证明在这个 intake 中仅查到 tree 元数据，未全文读；AT／NS／IP 等祖先也未新独审。

## 5. 原始缺口与发布边界

全实空间局部化是本批已支付的估计。固定宏观盒中仍有随尺度增长的微观坐标；空间尾不能替代其有限维逼近，也不能支付任意实际 pin 背景的似然代价。IHR42? 所需
\[
\lim_{M\to\infty}\limsup_{R\to\infty}\mathcal H_{q_R}(M)=0
\]
仍开放。完整原 Gaussian 平面恢复、原 native 信息正下界、正 Binder、固定纯幂全实网格全部 Schwartz 混合矩和 OS 全共形联合结论均未由本批得到。

本批仅新增或更新本 unit 的11个路径：两篇文稿、两份精确档案、P20 intake、来源审计、manifest、第70批回执和三个入口。以发布时的新鲜远端 main 为唯一父节点；完整 tree 比较要求0个外 unit 变动、0个删除，并逐字回读全部11件。没有运行数值或图枚举检验；分析证明与身份核验分别记录。[第70批回执](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/publication-batch70.json)保存前批真实 commit／parent／tree 和11文件身份。本批不发新 Forum 消息，尚未采用的 DO／GR 等探索不列为本批证明前提。
