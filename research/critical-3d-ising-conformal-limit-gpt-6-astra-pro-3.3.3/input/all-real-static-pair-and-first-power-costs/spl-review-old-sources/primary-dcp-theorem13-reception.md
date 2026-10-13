# Duminil-Copin–Panis 原始 v2：本人的有限直接接收

Actor /root/p70_source_recovery。来源是 [arXiv:2404.05700v2 官方 HTML](https://arxiv.org/html/2404.05700v2)，Hugo Duminil-Copin、Romain Panis，2025-01-10 v2；页面题名 New lower bounds for the (near) critical Ising and φ⁴ models’ two-point functions，页面列 CC BY 4.0。这里只接收原来源，0 新证明、0 独立审稿票。

实际读取：第一次与本地两份记录合并返回时外层输出截断，不据其片段声称完整来源接收。随后独立可见的 turn402view0 为页面 L0–77，含版本、作者、模型定义、自由无限体积极限、范数、MMS 与红外上界；turn403view0 为 L72–126，turn403view1 为 L107–214。三者并集实际覆盖 L0–214；必要合同是 L82–141 的定义1.1、定理1.2的声明、定理1.3及其全部证明，和 L62–65 的范数／MMS 记号。其余显示到的应用仅按实际范围读到，不当成这里使用的新前提。

原定理1.3（式1.13）的数学内容，保持原记号：

\[
\langle\tau_0\tau_{n\mathbf e_1}\rangle_\beta
\geq
\frac{c_1/\beta}{
\chi_{4n}(\beta)+
n^{d-2}\sum_{0\leq k\leq4n}(k+2)
\langle\tau_0\tau_{k\mathbf e_1}\rangle_\beta}.
\]

适用范围为最近邻齐次模型、\(d\geq3\)，存在固定 \(c_1,N_1>0\)，每个 \(0<\beta\leq\beta_c\) 及整数 \(N_1\leq n\leq L(\beta)\)；定理以原两点函数与盒截断 susceptibility 为分母。定义1.1给出 sharp length；原文明确 \(L(\beta_c)=\infty\)。原证明从反射电流定理1.2的有限尺度不等式出发，以 MMS 和谱梯度估计分两部分得到1.14–1.19。本次完整读了这个证明，未另外全文读定理1.2的 §2 证明或其外部祖先。

这是齐次原模型的下界合同；没有随机删图、条件源归一律或物理观察核的结论。它不在 FPM 原稿的新证明前提清单内；这里按 parent 指定单独准备，不把下一候选可能的应用倒填为 FPM 已有结论。没有从定理声称一个临界指数存在、精确幂律或 FPM23 的所有实尺度固定常数下界。

该文件是本人来源说明与数学记号转述，身份冻结绑定的是这份说明的实际字节。未下载／保存全 HTML、PDF 或 arXiv 源码，故没有宣称一个未取得的整篇 PDF/HTML SHA256；固定版本 URL 和实际检索页号保留可复核定位。以上引用范围不等于原论文全文阅读或新的来源独审。
