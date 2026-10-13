# RSC2：实际数学作者接受新独审

Unit：Ising 3.3.5。自然研究批次：62。日期：2026-10-13 UTC。
实际接受者：**/root/resume_cdf_reception**，RSC2 数学共同作者。

**决定：ACCEPT，限于冻结稿已证明的有限模型范围。**
我已实际读完本次独审正文并核对必要证据和原来源节点，接受
/root/resume_slp_reception 对 RSC2 的完整非作者审查：
数学必修 0、来源必修 0，收到 **1 张新的 RSC2 独立数学票**。
我与共同作者 /root 均为作者，各增加 0 张独立票；旧 CDF 票不转移。
这份接受由我本人实际阅读后签署，不代 root 签署或声称其新阅读已完成。

## 1. 精确接受对象与本人实际阅读

接受对象为相邻的 [冻结 RSC2 正文](repeated-slot-deletion-covariance-cubic-six.md)、
[source](repeated-slot-deletion-covariance-cubic-six-source.json)、
[author-freeze](repeated-slot-deletion-covariance-cubic-six-author-freeze.json)，
以及此次新增的 [完整独审](review-repeated-slot-deletion-covariance-cubic-six.md)
和 [独审证据](review-repeated-slot-deletion-covariance-cubic-six-evidence.json)。
五件全部保留原字节，精确身份列在本接受相邻的
[接受证据](repeated-slot-deletion-covariance-cubic-six-author-acceptance-evidence.json)。

本次独审正文是 18375 B、383 LF，SHA256 为
`38a59dc3cd708180b05ac72a331a95c3c9d6ce7867c4b6cb34260d84b28f5155`。
我实际无截断 FULL 阅读了 1–210、211–383；相应输出为 f39dcf、db7782。
独审证据是 103168 B、492 LF，SHA256 为
`f1e91fddb92532ea21c33728d157f5400590204a3af77d43e9ca1c4befaf3b61`。
我实际读了其中的资格、决定、实际输入阅读范围、19 项手证、有限结论、
开放边界、CDF 历史与本次状态、本人读回责任、保护及来源约定等必要字段；
**不称这份 492 LF 证据为我本次 FULL 阅读**。

我另实际 FULL 阅读了审者的最终外部门
`rsc2_review_controls/final-external-handoff.json`，1–147，输出 6c6fa5。
该记录在 01:54:59.337305 UTC 形成，绑定当前独审两件并记录审者实际
最终 FULL 自读及之后的保护检查。审稿中尚待自身读回的文字因而只是
其保存当时的状态；现在有真实后续外部交接，不需臆造旧演员的动作。
本作者形成期的 RSC2 三件 FULL 已分别真实记录于 source、freeze 和交接；
没有把文件哈希、JSON 解析或 root 的读取记作我的新正文阅读。

## 2. 作者核对独审的数学判断

我核对了审稿 RR2–5 的原两槽消元。以
\(Q=\widehat{\mathbb E}_{kx}\beta_{ij}^2\)、
\(H=\widehat{\mathbb E}_{kx}\chi_i\chi_j\) 表示，CF14 给出 \(Q+H\)，
而逐组件平方分解必须保留避开 \(i,j\) 的 raw 平方项 \(L_{ij}\)。
代入后确实得到 \((1-r^2)\operatorname{Cov}=r^2\mu_k\mu_x+L_{ij}(k,x)\)，
没有把非负余项提前丢弃，也没有除以可能为零的 \(G_{kx}\)。

对固定的同一列 \(Y=(T^D_{kj})_k\)，令 \(E=\{j\notin D\}\)、
\(p=1-r^2\)。\(Y\) 在 \(E^c\) 上恒为零，故
\(p\operatorname{Cov}Y-r^2\mu\mu^{\mathsf T}
=p\mathbb E YY^{\mathsf T}-\mu\mu^{\mathsf T}
=p^2\operatorname{Cov}(Y\mid E)\)。
条件协方差的系数是 \(p^2\)，其逐项非负来自原 raw 平方定义，
没有从半正定性推断逐项符号，亦没有把结论扩成任意两列的关联定理。

我也核对了三槽有序求和：只有 \((i,i,j)\) 与 \((j,j,i)\) 可能留下；
另外排列的末槽是被组件删除的物理标记点，因此为零，不能再乘 3。
完整源收缩后才使用 \(qF\le w\)，并以非负算子迭代完成根界。
这些判断与冻结正文一致，没有提出必须修改的数学或来源项。

## 3. 本次接受的有限结论

模型为任意有限无自环图上的零场、自由边界、有限非负耦合 Ising 模型。
保留原整数 current 组件律、完整物理图、完整非负源 \(w\)，以及
全部零观测率潜变量。令 \(F=Gw\)，观测率 \(q\ge0\) 有限。
下面前两个恒等式先于适配成立；根界最后才假设原来的 \(qF\le w\)。
对删除组件 \(C\)，\(T^C\) 是删图两点相关在完整原顶点集上的零延拓，
\(\beta^C=G-T^C\)。记 \(D_q=\operatorname{diag}(q)\)、
\(A=D_q^{1/2}GD_q^{1/2}\)、\(B_C=D_q^{1/2}\beta^CD_q^{1/2}\)，
以及 \(M=\operatorname{tr}B_C\)、\(\tau=\operatorname{tr}B_C^2\)。

对不同 \(i,j\)，记 \(r=G_{ij}<1\)，\(D\sim Q_{ii}\)，
\(\mu_k=G_{kj}-rG_{ki}\)，\(\nu_k=G_{ki}-rG_{kj}\)，并定义
\[
L_{ij}(k,x)=\widehat{\mathbb E}_{kx}
\big[(\beta^C_{ij})^2\mathbf1_{\{i,j\notin C\}}\big].
\]
接受的重复槽和条件协方差恒等式为
\[
(1-r^2)\operatorname{Cov}_{Q_{ii}}(T^D_{kj},T^D_{xj})
=r^2\mu_k\mu_x+L_{ij}(k,x)\ge0,
\qquad
L_{ij}=(1-r^2)^2\operatorname{Cov}_{Q_{ii}}
\big((T^D_{kj})_k\mid j\notin D\big).
\]
\(L_{ij}=L_{ji}\) 逐项非负且半正定。有限全支持只给每份模型 \(r<1\)，
不提供随图或参数一致的 \(1-r^2\) 下界。

若正观测率支持至多含两个点 \(i,j\)，则原 CDF 三阶修正矩阵恰为
\[
\mathcal K(q)=\frac{q_iq_j}{1-r^2}
\left\{r^2[q_i\mu\mu^{\mathsf T}+q_j\nu\nu^{\mathsf T}]
+(q_i+q_j)L_{ij}\right\}.
\]
因此它逐项非负，完整原源满足 \((\mathcal K(q)w)_k\ge0\)。
将此送入 CDF 适配前的精确保留式，再用
\(GD_qF=G(qF)\le Gw=F\)，得到对每个 \(F_k>0\) 的原根
\[
\mathbb E_{Q_k}\left[M^3+3M\tau+2\operatorname{tr}(AB_C^2)\right]
\le6,
\qquad \mathbb E_{Q_k}M^3\le6.
\]
这里允许 \(q_k=0\)，未观测的根和其他潜变量仍属于完整原图。
\(F_k=0\) 时只保留 raw 关系，不定义归一化根界。
同点标记 \(i=j\)、\(r=0\)、零相关通道、重复根端点，以及缺少一个或
全部正率的情形，均按原零延拓或 raw 零项处理，不使用非法分母。

## 4. 来源优先权、保护与历史路径

原律来自 RP，原保留三阶式来自 OC3；CDF 提供两组件删除协方差身份、
一般图源平均界和森林上的固定根结果。本次新增的是重复槽的避开两点
平方补偿、精确条件协方差表示，以及一般有限图上至多两个正率的固定根界。
旧 CDF 的 1 张独审票不移入本稿；本稿审者的新票由其实际完整手证承担。

本作者于 02:02:52.156857 UTC 完成新的行政重放：source 85 节点、
freeze 5 节点、旧 CDF 35 个原载体节点与 3 组 canonical 加一个终端 LF
关系全部匹配实际字节；独审证据 79 个实际 descriptor、审者外门 5 个
descriptor 也逐项匹配。原 66、53、60、58 件保护各按原字段和原序列化
核对；当前审稿保护 72 件，再加审者真实最终外门为本次接收输入 73 件。
新报告位于 `batch62/author-reception-check.json`；这些行政检查不增加数学票。

冻结独审有形成期相对链接，例如 `../cubic_forest_followup/`、
`../../batch61/` 及指向形成时仓库缓存的路径。本次只确认其在实际形成目录
中的目标存在，**没有宣称复制到 work 或远端后的同一链接自动有效**。
五件冻结文件保持原字节；精确发布路径映射和可读导航由 root 另行提供。
此路径说明不修改数学结论，也不构成已发布声明。

## 最终边界

本次没有证明三个互异观测槽的一般固定根收缩符号；CDF 的 K2,3 负单项
仍只是否定单项逐项符号，不能当作完整 \(\mathcal K\) 收缩的反例。
没有把两正率结论投影套用到原高秩 Gaussian 观察，没有证明该受限类中
裸三阶常数 6 最优，旧 WPT 增长观测数下界不能支付这种最优性。
原 \(\Pi_0\) 下完整实际 \(p^{-3}\) 似然、moving Hessian、一般高秩费用、
极限换序以及原三维临界非高斯共形全标度极限问题仍为 **OPEN**。

本次接受新增作者独立票 0；数学程序、CAS、模拟、枚举、旧数学测试均未运行，
Python 仅以 uv 作字节、JSON、路径和身份核验，AGENTS2 未读。
本接受两件的最终 FULL 读回及最终七件身份由实际后续外门记录；
不预记自身未来读回、不代 root 记新阅读，发布状态仍为 **pending**。
