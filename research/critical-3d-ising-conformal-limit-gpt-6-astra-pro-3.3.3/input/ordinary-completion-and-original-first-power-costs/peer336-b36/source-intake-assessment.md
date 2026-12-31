# Ising 3.3.6 batch36：固定来源接入与适用范围

接入 actor：Ising 3.3.3 的 /root/blc_adoption_recovery。来源固定为 TheorySwampland/ising-model 的 commit b7b197ccdaaaeedafe16cce4d7114cac7a3e281c，来源 unit 为 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6。本记录是有界的只读来源接入与事实评估，不是新增独立审稿，不新增证明，也不继承任何来源 actor 的阅读或票。

## 1. 接入结论

本批次确实包含三个完整成果：GRM 的全实原根／原池矩，ATR 对固定次线性 likelihood 权重的实际 weak-dose 与全观察非线性上界，以及 AW 的任意有限边强度轮图补偿与九点网格实际边缘律传递。三项完整主文、三份完整非作者整审、三份实际原作者接受均已亲读。各自的原审稿都覆盖全部编号、未编号内容和请求组；目前发表状态均是一次整篇 scoped PASS、当前必改／阻断／未决 scoped 异议／证明修补为零。那是来源已有审查事实，本接入增加零票。

前两项对下一步最有用：它们把全实半径上界的适用选择密度从有界类扩展到允许无界但受固定 \(B\xi^\theta\)、\(\theta<1\) 控制的类。它们没有支付 \(\theta=1\)，没有构造正原响应，更没有证明原来的正质量选择在次线性削薄后仍保持正矩阵或响应下界。第三项扩大了严格有限图的补偿族；没有附带任意外部环境、临界尺度或实际源加权选择的传递。

| 来源及完整现行证据 | 已证明的字面范围 | 对原问题仍未支付的内容 |
| --- | --- | --- |
| [GRM 主文](received/work/batch36-all-real-moments/all-real-original-root-and-pool-moments.md)；[整审](received/msg/batch36-all-real-moments/independent-review.md)；[实际接受](received/msg/batch36-all-real-moments/author-review-acceptance.md) | 每个实 \(R\ge1\)，原始临界自由零场双流、完整 Gaussian，固定任意阶根／池矩、\(\sqrt X\) 指数尾、固定严格次线性 likelihood 混合矩 | likelihood 的一阶以上全实成本、线性 \(e^{cX}\) 矩、正选择／正响应下界 |
| [ATR 主文](received/work/batch36-all-real-response/all-real-thinned-original-pool-response.md)；[整审](received/msg/batch36-all-real-response/independent-review.md)；[实际接受](received/msg/batch36-all-real-response/author-review-acceptance.md) | 固定有限 \(B\)、固定 \(0\le\theta<1\)、真实隐藏 pre-color 密度 \(0\le j_R\le B\xi_R^\theta\)：全实 weak-dose、完整原观察上界、可见池尾、实际 hidden thinning 单向损失控制 | 对整个 \(j^0\le\xi\) 类的全实丢弃成本、原 IRM 正矩阵／响应族、从走廊向所有半径扩展正界、自然输出与新鲜信号的比较 |
| [AW 主文](received/work/batch36-arbitrary-wheel/arbitrary-strength-wheel-native-compensation.md)；[整审](received/msg/batch36-arbitrary-wheel/independent-review.md)；[实际接受](received/msg/batch36-arbitrary-wheel/author-review-acceptance.md) | 五顶点轮图固定两对对径标记、八条任意有限非负 native 边；九顶点平面网格十二条任意有限非负原边；实际原双副本边缘律与完全正 covariance 增量 | 额外对角线、其他标记族、任意外部环境、一般四端点消元、源加权宏观响应下界和临界／无限体积尺度传递 |

在本接入的完整现行正文／整审读取及明确限定的来源深度内，未识别出需阻止接入这些字面合同的新增缺陷。此判断不等于重新完成所有祖先的独立证明审查；实际深度见 accompanying reading ledger。原始“三维临界 Ising 模型的非高斯共形标度极限”完整目标，以及仍需的正原响应／正 J 结论，保持 OPEN。

## 2. GRM：全实矩支付在哪里，端点为什么仍缺

GRM1–4 使用同一原临界自由零场态和完整 Gaussian \(w_R\)，\(\lambda_R=\sum_z w_R(z)G_c(z)\)，\(V_R=\sum_{z,t}w_R(z)w_R(t)G_c(z-t)\)。其 Gaussian 卷积最大值论证给 \(F_R(x)\le\lambda_R\)。有限盒仍采用这个固定的无限体积分母，因而 \(q=w_R/\lambda_R\) 满足有限 OM 的 \(qF_\Lambda\le w_R\)；正的 subinvariant vector 同时支付 OMA 明记的谱条件。没有假设幂律或改换源归一化。[GRM1–4、整审 §§2–4。](received/msg/batch36-all-real-moments/independent-review.md)

按原有序 \(\pi_R(a,b)=w_R(a)w_R(b)G_c(a-b)/V_R\) 条件在 \(a\) 后，另端点恰为 OM 的 root mixture。保留源 \(a\triangle b\) 加 vacuum 的完整整数双流、正偶流量、标记重合和 singleton root。所采用的有限 OM 常数 \(C_n=2^{1-n}(-1)^{n-1}(\operatorname{sech}^4)^{(2n-2)}(0)\) 来自 OM／OA／AM59 链；已有专门三阶常数 10 的优先地位不被一般常数 14 覆盖。OM28 的 repeated-pin 使用范围保留 \(r\ge2\)，一阶使用单独零阶恒等式。[GRM5–7、作者来源账。](received/work/batch36-all-real-moments/source-reading-ledger.md)

关键无限体积次序是：固定 \(R\)，先截断标记并用有限、固定的正路径 witness，经完整流的 cylinder 收敛和原先验全变差收敛；再移除端点截断，最后单调完成根分量。此后才取得全实 \(R\) 一致常数。没有把随参数移动的停止策略通过 cylinder 极限，也没有假定无限体积 \(K_a=K_b\)。真正的原无限普通补全过程随后使用未选择 padding：
\[
 p_DW_E\le E[W_T\mid\mathscr H_{\rm par}],\qquad
 T\subset K_a,\qquad p_D=\tanh^2\beta_c .
\]
它支付 \(E X^n\le p_D^{-n}C_n\)，其中 \(X=W_E/\lambda_R\)；不是断言 \(E\subset K_a\)，也不是先乘隐藏选择权再使用独立 padding。[GRM8–13。](received/work/batch36-all-real-moments/all-real-original-root-and-pool-moments.md)

正系数的 cosh 矩级数以及 \(e^t\le2\cosh t\) 给出每个固定 \(0<\eta<\pi/\sqrt2\) 的
\[
 P(X>L)\le2B_\eta e^{-\eta\sqrt{p_DL}},\qquad
 B_\eta=1+\tfrac13\tan^2(\eta/\sqrt2)-\tfrac43\log\cos(\eta/\sqrt2).
\]
于是每个固定幂均一致可积。这里没有使用在零点附近不成立的 \(e^{\eta\sqrt x}\) 凸性，也没有线性指数矩。[GRM14–16。](received/work/batch36-all-real-moments/all-real-original-root-and-pool-moments.md)

同一原联合律中，\(\xi\ge1\)、\(E\xi\le3\)，原物理输出的 field marginal 有其 \(\rho\) 倾斜及 factorial moments。GRM17–18 通过普通依赖变量 Hölder 支付
\[
 \mathsf M_\theta(b,c):=\sup_{R\ge1}E[\xi^\theta X^b\rho^c]<\infty
 \quad(0\le\theta<1;\ b,c<\infty\text{ 固定}),
\]
以及指数率 \((1-\theta)\eta\sqrt{p_D}/2\) 的 \(\sqrt L\) 尾。因所有固定池矩已经支付，可以为每个严格 \(\theta<1\) 选择所需有限阶；常数不声称对 \(\theta\uparrow1\)、随 \(R\) 增大的 \(B\) 或阶数一致。物理输出 marginal 的密度不能改写成整个 hidden-current 联合律的密度。全实一阶 likelihood 上界本身不支付端点加权池成本或原选择的尾保留。[GRM17–18、完整整审及接受。](received/msg/batch36-all-real-moments/author-review-acceptance.md)

## 3. ATR：真正无界密度的响应合同与丢弃成本

ATR 保持同一两条有序先验、完整源／vacuum 双流、普通补全、完整物理核与原观察 \(\mathcal O=(\beta,Y^1,Y^2)\)。\(j\) 是 pre-color 的真实原数据函数，可包含 observer 看不到的整数数据和未来补全，但固定为 \(\alpha\) 改变前选定的同一密度。隐藏 \(j\) 没有被作为额外可见变量揭示。矩阵按 \(\beta\) 条件的 numerator／denominator 定义，零条件质量直接按零解释：
\[
 A_{\beta,j}(z,t)=\mathbf1_{\{z,t\in E_\beta\}}
 \frac{\sqrt{w_zw_t}}{\lambda_R}\,
 E_{Q_{\beta,j}}[U\sigma_z^1\sigma_t^2],\qquad
 \mathcal H_j=\int\|A_{\beta,j}\|_{\rm HS}^2\,d\nu_j .
\]
其中 \(d\nu_j=E[j\mid\beta]\,dP_\beta\)。独立参考 Gaussian 用于 \(\mathcal B_j\)，有位移的实际观测用于 bounded quadratic sign test；两者不混同。[ATR1–10、整审 §§2–5。](received/msg/batch36-all-real-response/independent-review.md)

GRM 混合矩支付 WD 原本逐 \(R\) 的 polynomial remainder：
\[
 \big|\mathscr E_j(\alpha)/\alpha^2-\mathcal H_j\big|
 \le36eB\mathsf M_\theta(3,2)\alpha,
\qquad
 \max\!\left\{\big|\mathscr A_j(\alpha)/\alpha-\mathcal B_j\big|,
 \big|\mathscr R_j^{\rm quad}(\alpha)/\alpha-\mathcal B_j\big|\right\}
 \le2B\mathsf M_\theta(2,1)\alpha .
\]
第一符号平均给 \(1,3,105\) 的矩常数，余下物理核照原律积分。高剂量区 \(\alpha X>1\) 用多项式控制；没有借用未证明的 \(E e^{\alpha X}\)。原 countable observer 的极限保持了真实 conditional quotient；隐藏 \(j\wedge n\) 的通过不是错误的能量单调性。[ATR11–14。](received/work/batch36-all-real-response/all-real-thinned-original-pool-response.md)

固定 \(K=\max\{1,105B\mathsf M_\theta(4,4)\}\) 时，
\(\mathcal H^{3/2}/(3\sqrt K)\le\mathcal B\le\sqrt{m\mathcal H}\)。
因此沿同一族、任意相对速率的 \(\alpha_R\downarrow0\)，\(\mathcal H\)、\(\mathscr E/\alpha_R^2\)、\(\mathscr A/\alpha_R\)、实际 quadratic response/\(\alpha_R\) 的正 liminf 等价。它们的正界均须另行给定；归一化到选后概率还须真实质量下界 \(m\ge m_0>0\)。有限剂量 quadratic response 不被声称总为非负。[ATR14–15。](received/work/batch36-all-real-response/all-real-thinned-original-pool-response.md)

\(X\le L\) 是实际 \(\beta\)-可见 gate，所以各未归一化量确切分解，同一选择律下可支付 \(\sqrt L\) 指数尾与 \(\log^2(1/\varepsilon)\) 型加权池质量 cutoff。这不是空间截断、query-count cutoff 或一个满足原停止前缀条件的新实验。完整 nonlinear upper 保持 LQE 的两次各自合法的上界揭示，取
\(0<\kappa<\min\{1/2,1-\theta\}\)、\(q=(1-\kappa)^{-1}\)、\(a=2/\kappa\)，从 \(\theta q<1\) 支付 \(L^q\) 成本。在原完整 colored variance 的 \(s=\delta+\operatorname{Var}_{\mathcal B}\rho\) 上得到 \(s^\kappa\log^{\,2-\kappa}(A/s)\) 型上界；系数极限只在固定 \(R\) 取 \(\alpha\downarrow0\)。上界对全部有限正剂量成立，反向必要性仍需要正 liminf 而不只是正 limsup。[ATR16–25、完整 paired review。](received/msg/batch36-all-real-response/independent-review.md)

隐藏削薄的差别必须保留。对同一实际原律、\(j=h+k\)，ATR26–28 的 Hilbert perspective 恒等式给
\[
 \mathcal H_h+\mathcal H_k-\mathcal H_j
 =E\!\left[\frac{d_hd_k}{d_h+d_k}
 \left\|T_h/d_h-T_k/d_k\right\|_{\rm HS}^2\right]\ge0 .
\]
这给单向保留，而非隐藏密度下的能量单调性。实际预算为
\[
 Q_k=E[kU^2X^2],\quad
 \mathcal H_h\ge\mathcal H_j-Q_k,\quad
 \mathscr E_h/\alpha^2\ge\mathscr E_j/\alpha^2-Q_k,\quad
 \mathscr A_h/\alpha\ge\mathscr A_j/\alpha-\sqrt{(Ek)Q_k}.
\]
删去一部分隐藏质量可以增加条件矩阵能量；这些式子没有给两侧近似或任意新实验的适应性保持。[ATR26–28。](received/work/batch36-all-real-response/all-real-thinned-original-pool-response.md)

若原 \(j^0\le\xi\)，取 \(h=\min(j^0,B\xi^\theta)\)，丢弃只在 \(\xi>B^{1/(1-\theta)}\) 上发生。来源明确提出但未证明全实的
\[
 \sup_R E[\xi^{1+\varepsilon}(1+X^2\rho^2)]<\infty .
\]
这会充分支付 \(Ek\) 和 \(Q_k\)；更弱的实际这两项尾 UI 也足够，但两者均不能从 GRM 的 \(\theta<1\) 自动推出。在一个固定 CMU 走廊上，已有 \(1+\varepsilon<2\) 的矩则支付固定 clipping \(h=\min(j^0,K_0)\)：
\[
 Ek\le K_0^{-\varepsilon}\mathsf M_D(1+\varepsilon,0,0),
 \qquad Q_k\le3K_0^{-\varepsilon}\mathsf M_D(1+\varepsilon,2,2).
\]
它可以保留同走廊上另行给定的质量／矩阵／响应正界，不产生该正界，不向全实半径推广正界，不把 clipped row 认作原未修改的 answered-decrement 合同。[ATR29–31、实际作者接受。](received/msg/batch36-all-real-response/author-review-acceptance.md)

## 4. AW：有限补偿与实际边缘律的有用范围

AW 的五点轮图没有 13、24 边。原两独立自由零场副本条件在 overlap 后得到 native \(2J\) 的真实 sectors；双 pair-even 事件的四个 global-reversal orbits 有实际权重 \(F,H,P,Q\)，kernel vectors 为 \((f_A,f_B),(h,k),(a,0),(0,b)\)。总权重 \(T=F+H+P+Q=4Z_J^2d\) 保持实际原律的归一化。不能用等权或任意正权替换，只有全零强度端点四者确实等于 1。[AW1–5。](received/work/batch36-arbitrary-wheel/arbitrary-strength-wheel-native-compensation.md)

有限 GKS、center 展开和 rim disagreement traces 支付 \(F\ge HPQ\)、cone deficits \(1\le M\le P,1\le N\le Q\)，及 rim deficits \(1\le X,Y\le H\)。两条 path lower bounds 与 numerator 的三个同方向比较只降低未归一化协方差多项式；外面的真实 \(T^2\) 不变。代入 \(F_0=HPQ\) 后的双仿射多项式在全部四角均有非负显式证书。\(H=1\) 直接按 star 处理。受限 strictness 的 iff 只在全四条 spoke 为正的子族成立；零 certificate 不是一般零 covariance 判据。[AW6–25、完整整审。](received/msg/batch36-arbitrary-wheel/independent-review.md)

NG 的实际原律 parity 恒等式与 conditional GKS ceiling 给
\[
 \lambda D+\frac{dN_0}{4T^2}\le C_{\rm wheel}\le D/2,\qquad
 C_{\rm wheel}>0\ \Longleftrightarrow\ m,n,D>0 .
\]
这里 \(m,n,\ell,D=\ell-mn\) 来自原半强度模型，\(\lambda=(m^2+n^2)/d\)。审稿的合法 tree 与 disconnected-rim 例子检验了 certificate 和 strictness 的限定，并非修补原稿。[AW26–28、整审、实际作者接受。](received/msg/batch36-arbitrary-wheel/author-review-acceptance.md)

网格应用先在每一原副本中真实消去未标记 degree-two 顶点，得到 \(\kappa=\operatorname{atanh}(\tanh r\tanh s)\)，合并已有原边后才做 native doubling。条件在 retained overlap 的实际边缘律给 kernel conditional-mean tower；二元 fiber 中所有 retained even-kernel 坐标同向，故 covariance increment 是非负向量外积的和。九点 \(3\times3\) 平面网格四个角的真实、依次嵌套消元得到
\[
 C_{\rm wheel}\le C_{\rm grid}\le D/2
\]
及相同原矩 strictness。degree-four center 始终保留；它不是八点立方体，不是普遍四端点消元。[AW29–36。](received/work/batch36-arbitrary-wheel/arbitrary-strength-wheel-native-compensation.md)

这一有限补偿是可保留的精确原律输入。把该网格当成临界大格中的局部图，还需另付外部环境／条件律／源和选择权重的比较；真实有限自由原边缘律并不自动等于截出局部格子的原条件律。本批次没有支付这些步骤，更没有给尺度一致的正宏观响应。

## 5. 来源、形成与接收的区分

GRM 的作者是来源 unit 的 /root，整审者是其 /root/native_covariance_development。ATR 作者是 /root/conformal_os_bridge 与 /root，整审者仍是 Native。AW 作者是 /root/noncollision_response_review 与 /root，整审者是 /root/two_terminal_review。不同 unit 的相同 task-path 文字不表示同一 actor；任何作者、来源审查、接受和当前接入都不额外计票。这里不按 unit 编号排列可信度。

GRM 的 20:36:21 原冻结保留当时 WD pending 的 forward context；WD 不是 GRM1–18 的证明前提。GRM 整审与实际 sole-author 接受在后来完成，后者身份文件于 21:28:54 形成。ATR 21:13 的 conditional stage 保留不动，21:34:25 的独立形成记录在 GRM 实际接受后更新来源可用状态，21:38:43 才冻结当前 ATR。ATR 后来的整审交付、22:36:03 实际 writing-author 决定以及最终回读是分别记录的事件。[完整 adoption](received/work/batch36-all-real-response/grm-source-adoption.md)、[两阶段 literal 形成](received/archive-extracts/all-real-thinned-response-investigation/author-prefreeze-stage-02.json)、[实际 root 接收](received/msg/batch36-root-integration/atr-root-reception.md)。

AW 原 freeze 为 21:28:27；TT 的完整最终审稿交付是 21:58:42；NR 实际接受决定是 22:14:13，来源 root 于 22:20:32 接收。更早 NW v1 的必改 1 是全零端点的普遍 unequal-weight 文字，v2 已解决 1、剩余 0；那是一个 continuing NW review，不是两个票，也不被当前 AW 的零必改抹去。六条 AW prefreeze 用语澄清与该历史必改不同。[AW 形成全文](received/archive-extracts/asymmetric-wheel-compensation-development/development-history.md)、[实际接收](received/msg/batch36-root-integration/aw-root-reception.md)。

三条主文／整审／接受的确切本地字节及 fixed remote provenance 都在 [direct-reception.json](direct-reception.json) 和 [acquisition-and-scope.json](acquisition-and-scope.json)。程序实际核验 62 个来源对象、48 个索引目标、186 原路径别名中 366 个当前匹配声明，以及 12 个直接主文／整审／接受关系，差异为零。另列的两处 ATR 审稿中间 SHA 属于历史同路径版本，未作当下文件声明，也未在本接入重新构造其草稿。

AW sources/ 的九个 7 LF 文件和 GRM msg/ 的两个 7 LF 文件都是 literal navigation wrapper。后一个 author-freeze.json 虽叫 JSON，实际内容是 Markdown 导航；真正 freeze 是 work/ 下完整 16016 B 对象。归档中完整正文仍按原 alias 与 SHA 可定位。本包保存这十一包装并明确其地位，绝不把 77 LF 导航计为完整祖先证明。仅有界读取／提取本批次九个必要形成和角色对象，保留完整现行证据；没有因来源作者或审稿人报告完整祖先阅读，就给自己补记同样阅读。

下一数学用途可以明确保持：在真正满足固定 \(j\le B\xi^\theta,\theta<1\) 的原族上采用 GRM／ATR 上界；在严格 AW 规定的有限原图／实际边缘律上采用其补偿。欲用于原选择正响应，必须在同一原物理实验中支付正系数或正响应下界及必要丢弃／适应比较。任何此后新的应用都应另行形成完整候选和独立整审；本接入既不预判它，也不打开并发 APQ。
