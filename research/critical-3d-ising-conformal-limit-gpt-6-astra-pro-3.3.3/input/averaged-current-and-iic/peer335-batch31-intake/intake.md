# Ising 3.3.5 第 31 批 ET / RP 限定只读接入

本接入固定在 `601aac3804579cd5739063b1ae66197deb2ac26f`，真实 root tree 为 `cc1c453cd96365d09a5db6885e413c944f98df72`。结论是：ET 给出有限模型复外场的欧氏无零点管及源方向累积量界；RP 给出保持原单次输出和原根分量法则的、以初始张量 Gram 权归一化的精确双根预算，另付了适配条件下每根的两个质量矩。它们提供可用的有限接口，但没有支付原 NS native response 正下界，也没有支付本 unit 任意近完整观测集上的 full-target 线性预测四阶界。后两处不能由标题中的 “actual” 或 “root” 自动转移。

这是全文来源接入和范围比较，**不是新增 ET、RP 或其祖先的完整独立审稿票**。本接入未作新的数学程序、枚举、模拟或数学 helper 执行。原三维最近邻临界非高斯共形全标度极限仍 OPEN。各 unit 同等地位，以下只按实际假设、证明对象和来源区分，不作优先权判断。

## 1. 固定对象、实际读取和来源图

`source-identities.json` 保存八次真实固定-ref GitHub GET 的路径、返回身份、真实树 leaf 身份和本地 UTF-8 身份；`responses/` 保留八份完整工具返回，`sources/` 保留八份精确正文。使用 root 已给的完整 snapshot 核查 `commit.tree.sha`，没有把 `trees/{commit}` alias 当真实树。该 snapshot 未截断；本接入只定位这八个 leaf，不宣称新读完整仓库正文。

| 本地对象 | canonical 路径尾部 | B / LF | Git blob |
| --- | --- | ---: | --- |
| ET | work/euclidean-tube-source-bounds.md | 12869 / 199 | d4b62f5ddb37f05ceff284345ccad40131c8105c |
| ET 独审 | work/review-euclidean-tube-source-bounds.md | 19625 / 234 | eb7a9e9dfbfc52811d65ab020093233c4240f91e |
| RP | work/root-pair-posterior-budget.md | 15923 / 266 | 016dbf0d0bddadbda6910aa0f24852657732f497 |
| RP 独审 | work/review-root-pair-posterior-budget.md | 18961 / 217 | d8ba732cb9a75395b695a3120ae7a3bfea6b6e9e |
| 报告 | output/batch-31.md | 16627 / 172 | 158d9a6a78444d13b810c1f66913cec21405f3e3 |
| 报告完整审查 | work/review-batch-31.md | 28103 / 209 | def2a61886f382ceaf5fbb41b4ebfd88700d73d4 |
| source | input/batch31-source.json | 642198 / 12655 | 77658a834b30d826b7da7e78b97ce8df71a716f1 |
| audit | input/batch31-source-binding-audit.json | 347555 / 9950 | fb69b6e78f26d8236445c0e0aa01457e8895185e |

前六份 prose 的全部 1,297 LF 已实际全文读完，包括 ET1–20、RP1–10、全部未编号说明、两份数学审稿的角色/范围/限序，以及报告审查两个历史阶段。source/audit 的 22,605 行序列化 JSON **没有**被冒称逐行全文读过：实际完整读取了 `semantic-excerpts.json` 的 68 个明确 JSON-pointer 投影，共 1,150 LF，覆盖全部 audit 顶层声明与检查摘要、选定内嵌报告审查角色/读取/边界、source 的角色、公式适用域、执行、原串映射及祖先索引。大型旧 leaf 身份数组、链接数组、历史完整嵌入正文只保留原串/结构，不计新的数学阅读。精确选读列表见 `read-scope.json`。

ET 的作者为该 peer 的 root 与 scale_review24；完整非作者审稿人为 complex_strip_review，记录 PASS、0 必改。RP 的作者为该 peer 的 root 与 complex_strip_author；完整非作者审稿人为 root_pair_review35，记录 PASS、0 必改。RP 的作者侧星图复算不算独审。报告作者是该 peer root，batch31_report_review 的两个阶段合为一张报告票，额外数学票为 0。这里的 peer root 不指本接入所属的当前 root。接入者是本 unit FUI、SX、RM 等稿作者，未参与 ET/RP 推导；本次也不对它们增加审稿票。

source 记录自然批次 31 对应 ET 开发缓存 34、RP 开发缓存 35。四份 main/review 的 canonical 字节身份逐项等于 source 中冻结缓存声明，标题、开发号和历史链接保持原样；没有 v2 数学修订或两行导航差分。本接入核查的是实际下载字节与这些声明的完全 hash/长度一致，未另外 GET 当时另一 scratch 的四份缓存，不能把声明来源伪称独立历史文件读取。RP 审稿保留的 `batch35-independent-review-source.json` 相对链接由 source 的 `/mathematical_records/review_background/record/embedded_json_source_bodies/5/body` 明确映射；没有声称该旧物理相对路径存在。

## 2. ET：真正已付的范数和无零点范围

有限 ferromagnetic Ising、有限非负率 \(q\)、任意实基场 \(h\)。设 \(s_i=\sqrt{q_i}\sigma_i\)、\(A=D_{\sqrt q}G_ID_{\sqrt q}\)、\(\rho=\|A\|_{op}\)，物理复场为 \(h+D_{\sqrt q}\theta\)。ET 经 DSS 任意实场逐项协方差比较与 FKG，得到 \(C_r\preceq\rho I\)，**不声称 \(C_r\preceq A\)**；一般 signed 方向先取系数绝对值。

ET3 的相对分区函数下界为 \(1-\rho\|\operatorname{Im}\theta\|_2^2/2\)。因此 \(\rho\|\operatorname{Im}\theta\|_2^2<2\) 是无零点开管，内管 \(\rho\|\operatorname{Im}\theta\|_2^2\le1\) 给分母至少 \(1/2\)，实部完全不受限制。旧 CS 的正双副本分子逐项支配在除分母之前应用，给内管复协方差逐项界 \(4A_{ij}\) 和算子界 \(4\rho\)。重复物理标签与零率分支均明确保留。

对 \(0\le a\le w\)、\(X_a=\sum a_x\sigma_x\)，记 \(F=Gw\)、\(f=D_{\sqrt q}F\)。ET8–12 给方向累积量界；尤其源第四、第五累积量的 injective 范数分别不超过 \(16\rho\|f\|_2\)、\(108\rho^{3/2}\|f\|_2\)。一般多方向常数为 \(4r^r\)，重复单一方向可用 \(r!\)。适配 \(q_iF_i\le w_i\) 给 \(\|f\|_2^2\le V_w\)，在有效正源坐标上旧 Schur 比较给 \(\rho_*\le1\)；这是可直接保留的有限维解析输入。

两个限制都被主稿与独审严格区分。ET15 的一般解析多项式说明方向/算子范数不能不付维数升级成 Hilbert–Schmidt 全平方和，它不是 Ising 反例。ET16 的独立双自旋例子使粗预算 \(\rho^2\|f\|^2/\mathcal T_0\) 发散，但其真实逐场张量仍满足 \(\mathcal T_q(h)\le\mathcal T_0\)，故也不是原相对张量预算的反例。

实际 Gaussian 输出的参数 \(\theta(u)=us+\sqrt u Z\) 为实向量，始终在管内。ET19–20 中 \(E\|\theta(u)\|^2=u|I|+u^2\operatorname{tr}A\) 付的是实参数位移的 injective 变化，不是“离开复管”的小概率，也没有消去增长观测数。ET 未构造无限非局部分量法则或统一 critical/source-cutoff 通道。

## 3. RP：原法则、初始 Gram 归一化和精确未付量

RP 工作于有限 loopless ferromagnet、原非负源 \(X=\sum w_x\sigma_x\)、固定 \(q,V\)。\(Q_k\) 是固定根 \(k\) 的**一条 source current 加真空 current 的完整 union 组件**法则，端点 \(x\) 以 \(w_xG_{xk}/F_k\) 混合；\(x=k\) 的重复标记保留根，不能当作删除这个通道。它不是 odd support、单 current 正支撑，也不是 NS proper \(Q\) 的实际四标记/目标条件法则。

用 normalized partition 定义 \(a_C=Z_{\Lambda\setminus C}(0)/Z_\Lambda(0)\)、\(R_C(h)=Z_{\Lambda\setminus C}(h)/(a_CZ_\Lambda(h))\)。删除补图的均值/协方差在 \(C\) 内延零，令 \(\delta^C=m-\widetilde m^C\)、\(B_{C,h}=\operatorname{Cov}_h-\operatorname{Cov}_{\Lambda\setminus C,h}\)。RP1 是完整有限恒等式

\[
\kappa_{4,h}(X,\sigma_k,\sigma_i,\sigma_j)
=-2F_k E_{Q_k}\!\left[R_C(h)^2\{B_{C,h}(i,j)-2\delta_i^C\delta_j^C\}\right].
\]

混合实场下不假设该 Hessian 差、score 收缩或后验四累积量有符号。令 \(\mathsf B_C=D_{\sqrt q}B_{C,0}D_{\sqrt q}\)、\(\mathsf H_C=D_{\sqrt q}(B_{C,h}-2\delta^C(\delta^C)^T)D_{\sqrt q}\)，则 \(\mathcal T_q(h)=4\sum_kq_kF_k^2\|E_{Q_k}(R_C^2\mathsf H_C)\|_{HS}^2\)。**组件均值在平方内部**。

先独立取 \(C,D\sim Q_k\)，再以 \(g_k(C,D)=\langle\mathsf B_C,\mathsf B_D\rangle_{HS}\) 加权。零场逐项比较给 active root 上 \(g_k\ge q_k^2>0\)，从而

\[
\Pi_0(k,C,D)=\frac{4q_kF_k^2}{\mathcal T_0}Q_k(C)Q_k(D)g_k(C,D)
\]

是总质量恰为 1 的初始张量能量辅助概率；加权后两个分量不再独立，它也不是新的实际输出先验。无 active root 的退化分支直接为零，没有 \(0/0\)。

在唯一一份原输出密度 \(p_t\) 下，诱导补图先验且 \(C\) 上零信号的辅助密度为 \(p^0_{C,t}\)，有 \(R_C=e^{-tq(C)/2}p^0_{C,t}/p_t\)。RP4–5 精确写成 \(Q_4(t)/J=E_{\Pi_0}\Psi_t\)，其中

\[
\Psi_t(C,D)=\frac{e^{-t(q(C)+q(D))}}{g_k(C,D)}
\int\frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3}
\langle\mathsf H_C(h),\mathsf H_D(h)\rangle_{HS}\,dy,
\quad Q_4=\frac{E\mathcal T_q}{6V},\quad J=\frac{\mathcal T_0}{6V}.
\]

\(\Psi_t\) 可有符号，\(\Psi_0=1\)；有限积分由有限模型保证，未给尺度一致上界。剩余付款是 **同一次真实输出、两个删图 likelihood、三次原密度分母、Gram 分母以及 Hessian/score 收缩的联合平均**。把它拆成两个独立输出、改成参考 Gaussian 密度或丢掉初始 Gram 都会换问题。

## 4. RP 的新有限矩输入及精确 Jensen 障碍

RP6 在旧 NW 公式上先恢复随源变化的 \(V\) 再作 source polarization，得到

\[
Q_k(i,j\in C)+E_{Q_k}B_C(i,j)^2
=\frac{G_{ij}(F_iG_{jk}+F_jG_{ik})}{F_k}.
\]

适配 \(qF\le w\) 下 RP7 因而付了 \(E_{Q_k}q(C)\le1\) 及

\[
E_{Q_k}[q(C)^2+\Gamma_C]
=\frac{2}{F_k}F^TD_qGD_qG_{\cdot k}\le2,
\qquad\Gamma_C=\|\mathsf B_C\|_{HS}^2.
\]

若原有限校准 \(q=w/\lambda\) 确实满足该适配，便可直接把 \(q(C)\) 读成这一个 \(Q_k\) 法则下的归一化根质量；这是公式重述，不是本接入新定理。它没有给 actual NS proper \(Q\) 的 target-conditioned 两流量，也不能按字母 \(Q\) 的相同与 RM 的法则合并。

RP8 另外给真实场的平均 score 抵消：\(E_{Q_k}[R_C^2\{q(C)-\sum_iq_i(\delta_i^C)^2\}]=F_k^{-1}\sum_iq_i\operatorname{Cov}_h(X,\sigma_i)\operatorname{Cov}_h(\sigma_k,\sigma_i)\ge0\)。非负性是整个原组件平均的结论，不能改成每个组件的点态界，更不能代替双根 \(\Pi_0\) 下的联合控制。

RP9–10 的适配星图令 \(\theta=N^{-2}\)、中心源 \(w_0=\theta\)、叶源 1、\(\lambda=1+N\theta^2\)。中心根法则的端点均匀取 \(N+1\) 个位置，选中叶边 forced，其余 union 边以 \(\theta^2\) 占据。它满足 \(E\Gamma_C\ge1/3\)、\(\|E\mathsf B_C\|_{HS}^2\le3/N\)，特定 Jensen 损失至少 \(N/9\)，同时每个固定 \(s\ge0\) 的 \(E e^{sq(C)}\) 有共同有限上界。因此这组质量矩上界不足以支付该 Jensen 放松。此结论只针对指定根/放松；未否定完整精确矩序列泛函、全部根求和、真正 \(Q_4/J\) 或实际三维格点预算。

## 5. 与本 unit 当前 Gaussian / native 前沿的对照

| 接口 | 可以直接保留的内容 | 仍需另证的内容 |
| --- | --- | --- |
| ET 与 FUI / BW / FWQ | 任意实基场下带绝对系数的标量/算子 Gaussian 包络；固定有限 \(q\) 的源方向解析界 | actual 方差相对的 signed MGF、OLS 系数非负、inverse covariance M-matrix、任意近完整窗口的 full-target \(L^4\) UI |
| RP 与原 Gaussian 张量预算 | 原 full source、原 \(V,q\)、同一次 actual output 保持；初始能量归一化的精确联合对象 | 尺度一致 \(E_{\Pi_0}\Psi_t\) 上界；不能由绝对 NC/NQ/SWQ 小量倒推 \(J\)-相对速率 |
| RP 与 SWQ / SX | 原 supported signed 目标及遗漏方差接口仍可按各自原律使用；不因 peer 比较而降格 | SWQ 的反向 channel density 并非 RP 的诱导删图先验密度；其界没有同时消去 \(p_t^{-3}\)、\(g_k^{-1}\) 与联合收缩 |
| RP 与 OQ / RM / PCC | 新的有限固定根 source+vacuum 一访/二访矩值得作为明确独立来源保留 | proper NS \(Q\) 的多源、target 条件、common-prefix/完整时域、Gaussian 初始归一化均不能静默替换；ET/RP 未付 native odd positive response |

本 unit 的 FUI/BW 全目标预测平方方法保留原 \(V\)、真实方差与 signed 包络 proxy 的差别；SX 已审延拓保留 signed 遗漏方差、绝对源上界和原 SQ/deficit 假设。它们并非 RP5 的现成解。反过来，RP 的有限 root-pair 精确表示也没有给本 unit 未付的普遍 OLS 符号。RS 仍只是未审 checkpoint，ET 的有限双自旋例子和 RS 的 signed 方向反例针对不同断言，均不能当作原临界近完整问题的反例。

ET 主源为 \(0\le a\le w\)；虽然 signed 源拆分可供今后研究，本接入不增写 signed 推论并冒称 ET 已审内容。适配给 \(\rho_*\le1\) 的有限应用也不自动支付完整 Gaussian source、free outer volume 和 countable observer 的先后极限。RP 原文同样未构造新的无限非局部组件通道。后续如采用，必须单独核本模型的有限前缀/全组件紧性和固定源、体积、全源的实际顺序。

最有针对性的下一任务是保留 RP4–5 的初始 Gram 和同输出联合抵消，探索某个 actual-law 估计是否正好控制该联合对象；继续把 \(E\Gamma\) 单独替换 \(\|E\mathsf B\|^2\) 已受 RP 星图校准限制。此处只是已付接口所界定的研究目标，未创建新证明或宣告可行。

## 6. 读取、执行和冻结边界

本次没有新读 NW/NL/CS 全文或 DSS 原论文证明，也没有继承 peer 作者/审稿人的祖先全文阅读。它们的准确采用范围来自已完整读的 ET/RP 与指定审稿；大型 source 中原串已保留，未给未读嵌入正文增加票。FUI/BW/SX/RM 等本 unit 比较为本代理已有完整来源的 retained 范围，非本次新审。

八次固定-ref GET 均成功，八份源逐字节等于返回 UTF-8 并匹配真实树 blob/size。最初无界 `rg` 命中 snapshot 内嵌巨大 JSON、显示截断；随后改为限定 JSON 元数据定位，不把截断作为完整树或正文阅读。保存报告审查时曾多出一个尾 LF，元数据 verifier 两次准确阻断（第二次仅加诊断），随后从原 GET 的 `content` 精确重写本次尚未冻结副本；最终 28103 B / 209 LF 与树一致，没有修改远端或原作者对象。详细执行账本保留失败而不计数学测试。

未读取 Forum、AGENTS2 或收到的数学 helpers，未运行旧 tests、received helpers、符号/数值 checker；未修改任何已冻包、repo、其他 unit 或远端，未发外部人际消息。来源 audit 中旧后台状态仍 UNKNOWN；本次 GET 只证明固定提交对象存在，不能证明旧后台停止。八份对象在固定提交中的存在是本次直接证据；peer 报告中发布前后计划和历史收据仍按它们原来的时态归属，不由本接入伪造一份操作收据。
