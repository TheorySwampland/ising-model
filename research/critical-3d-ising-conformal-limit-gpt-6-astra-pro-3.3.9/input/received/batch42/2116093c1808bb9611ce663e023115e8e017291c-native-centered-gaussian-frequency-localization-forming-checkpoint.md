# 原 native 中心化核的 Gaussian 频率分解：形成节点

2026-10-13 UTC。作者 /root/overlap_subdivision_review。**形成中 checkpoint，尚非正式作者冻结；0 审票，0 接收，0 parent 采用。** 本人在 RDE 完整审票正式交付后独立恢复 native 研究，在收到 MOP 冻结后的独审指定时保存并暂停。Root 只收到定性元状态，未读本正文、未提供公式、未指定本节点的未来审者。不得把此节点当作已改善 NOM 总费用的结论。

## 1. 原合同与本段实际读入

全部使用已闭合 NGP 的原 Q_R：Gaussian 有序物理 marks prior w_R(a)w_R(b)G_c(a-b)/V_R、一条 sourced integer current、完整 odd 根记录 (a,b,S,xi)。N=|S|，原计数电荷 mu=1_S/N。保持全 Gaussian、临界原 G_c、全部 ordered/onsite、全部充分大实 R，以及固定 R 的自由盒通过以后再研究尺度极限。没有添加原 vacuum、改 physical marks 或 size bias。

本段已经实际全文新读 NGP main317 LF，分 1–175（ee98bd）及 176–317（9f938c），无截断。新读 NIP 1–225/340 LF（dd34f7），只作原路径预算查重。对 NOM/NSM/NE 及有限 nsm-source-daffe5c 缓存作 Fourier/spectral/frequency 关键词查询（cc2cf7）；对 NKA/NOM/NGP/旧 local-chain 作 kappa/短回路查询（ba8e12）。关键词返回不是相应主稿全文。未打开任何他人形成稿。

本段不重做旧 NKA 的 0<kappa<=1 及短回路衰减，不再尝试把错误的双共同访问点分源式延伸为任意链矩。之前 local-chain 两件保持已交付的 0 票未闭合状态。本段下面的数学不依赖该 Try1。

沿用 NGP1–3：w_R(x)=exp(-|x|²/(2R²))，lambda_R=(G_c*w_R)(0)，F_R<=lambda_R，V_R~R³lambda_R。E 是原记录事件，可取原 A_R，p=Q_R(E)。p>0 时 m_E=E_Q[1_E mu]/p。所有期望不改法。G_c 是非负、平移不变、PSD、G_c(0)=1 的核。

旧 NGP14–19 给
\[
\Theta_R(E)=\mathcal V_R(E)+b_R(E)-t_R(E),\qquad
0\le b_R(E)\le C_G,\quad 0\le t_R(E)\le C_Mp,
\]
\[
\mathcal V_R(E)=\frac{R^3}{\lambda_R}
E_Q\left[1_E\frac{\|1_S-Nm_E\|_{G_c}^2}{N^2}\right].
\]
這些是舊閉合式，不計為本段新增支付。

## 2. 当前手工推导：一个真正同记录的平滑分量

令 W_R=sum_x w_R(x)，g_R=w_R/W_R，定义确定性卷积核
\[
\mathsf L_R(x)=(g_R*G_c)(x)=F_R(x)/W_R,
\qquad \mathsf H_R=G_c-\mathsf L_R.
\tag{F1}
\]
这里 g_R 只是分析用的平滑核，不是原 source、marks 或 component law 的替代。

对 torus [-pi,pi]^3，离散 Gaussian 的 Fourier 变换由逐坐标 Gaussian Poisson 求和式为
\[
\widehat w_R(k)=(2\pi)^{3/2}R^3
\sum_{m\in\mathbb Z^3}e^{-R^2|k+2\pi m|^2/2}>0.
\]
又 g_R 是偶概率函数，所以 0<=hat g_R(k)<=1。使用 G_c 的有限正谱测度 nu（总质量 G_c(0)=1），L_R 与 H_R 分别对应 hat g_R nu 和 (1-hat g_R)nu。因此二者都是 PSD。H_R 不被声称逐项非负。

同时由旧原势界及非负性，0<=L_R(x)<=lambda_R/W_R。任意概率电荷 mu 的完整二次型满足
\[
0\le\|\mu\|_{\mathsf L_R}^2\le\lambda_R/W_R.
\tag{F2}
\]
这条是每一条 realized 原记录上的确定不等式，未把其中的随机测试点换成独立点。原 mu=1_S/N 的同一 N^-2 没有消失。

对 R>=2，在 |x|infinity<=R/2 至少有 R³/8 个格点，且 w_R(x)>=exp(-3/8)。故
\[
W_R\ge e^{-3/8}R^3/8,
\qquad R^3/W_R\le C_0:=8e^{3/8}.
\tag{F3}
\]
此格点计数对非整数 R 有效，不限整数子列。

分别定义 V_R^lo、V_R^hi，用 L_R、H_R 代替 V_R 定义中的 G_c。它们非负，且 V_R=V_R^lo+V_R^hi。保持原事件，用同一 Hilbert 均值—方差恒等式及 F2 得
\[
0\le\mathcal V_R^{lo}(E)
=\frac{R^3}{\lambda_R}
\{E_Q[1_E\|\mu\|_{L_R}^2]-p\|m_E\|_{L_R}^2\}
\le C_0p.
\tag{F4}
\]
这是本段确实算出的一个原同记录、同事件的中心化能量分量上界。它不是 NGP 的独立双记录交叉项；也不是整个 V_R 的上界。其证明是经典正谱平滑和旧原势界的组合，当前没有进行全库或全球优先性查证。

onsite 未删：L_R(0)=lambda_R/W_R，H_R(0)=1-lambda_R/W_R，二者相加仍等于 G_c(0)=1。分解使用完整 PSD 核，绝不称原硬截断核为 PSD。对 ell1 的所有有符号系数，二次型及交换均由 |G_c|<=1 和有限正谱测度支配。

## 3. 未付量的精确位置，不计作总费用改善

将 F4 代回旧 NGP 分解仅给
\[
\mathcal V_R^{hi}(E)-C_Mp\le\Theta_R(E)
\le\mathcal V_R^{hi}(E)+C_G+C_0p.
\tag{F5}
\]
于是原 NE7 仍要求原 V_R^hi(A_R) 一致有界。当前没有给出它的上界，也没有比 NOM 更小的原总费用。F5 本身只是把已付 F4 与旧分解组合，不能当作第二项支付。

为准确显示剩余量，令 T_z v(x)=v(x-z)。对任意 ell1 系数 v，平移不变性和偶 g_R 给
\[
\|v\|_{H_R}^2
=\frac12\sum_zg_R(z)\|v-T_zv\|_{G_c}^2.
\tag{F6}
\]
因此 V_R^hi 可写成同一原中心化记录与其分析用平移的平方差平均，分母仍是同一个 N²。这里的平移不是另抽一份 current，不是在新 physical marks 上运行实验，也没有把原事件同时平移后重抽。F6 不给独立性；四个展开项的符号均须保留。

谱上，未付量是
\[
\frac{R^3}{\lambda_R}\int(1-\widehat g_R(k))
 E_Q[1_E|\widehat\mu(k)-\widehat m_E(k)|^2]\,\nu(dk).
\tag{F7}
\]
行和为零只使 k=0 的中心化系数为零，不控制整个非零频率积分。原同记录二阶项不能用平移平滑后的一阶势替代。

一个已手工检查的频率定位：由 periodized Gaussian 公式可取有限绝对 C_P，使 R>=2、k in [-pi,pi]^3 时 hat g_R(k)<=C_P exp(-R²|k|²/4)。证明是将每个 Gaussian 因子分成两半，用 |k+2pi m|>=|k| 提取第一半，再以逐坐标 sum_m exp[-pi²(2|m|-1)²] 控制第二半。取固定 A 足够大，使 C_P exp(-A²/4)<=1/2，则在 |k|>=A/R 有 1-hat g_R>=1/2。故整个该高频原方差仍被 F7 以固定正系数保留。没有凭这一定位推出它发散或有界。

## 4. 原 RN 与限序的保留

本段没有另造温度 law。若之后用 NKA 辅助法表示 V_R^hi，必须保留
\[
\frac{dQ_R}{dQ_{R,u}}
=\frac{V_{R,u}}{V_R}e^{uM}\kappa_u(S),
\]
以及原临界的 H_R、m_E、事件和随机 N^-2；同记录分子为 ||1_S-Nm_E||_{H_R}²。因为 0<=H_R<=G_c 作为二次型，这一分子非负且<=4N²，旧窗外机制可用，但这里只记这一接口，未重算或声称新窗外/近窗支付。

F1–4 对每个有限 realized S 成立；固定 R 时，可在有限自由盒 law 上直接使用原无限 G_c 作为测试核。计数电荷总质量一，完整 G_c/L_R/H_R 的二次型有固定有限界，旧 fixed-R complete-record TV 通过即可传递期望。然后才研究 all-real R。不在有限 free box 内假设新的平移不变 current law，不交换 u、box、R 极限。

## 5. 暂存结论与下一步

已算出的窄增量是 F4：一个原同记录中心化平滑能量分量有一致概率费用；没有支付全部中心化方差。剩余 F7 是明确的高频同记录联合预算，不能用旧 NOM 的点对上界以外的新信息免费填补。后继若只再改变矩阶、只抄 F5/F6 或只重用原 RN，不算新的总费用支付。

原 NE7、NKA19 近窗、一般分离 physical marks、原非消失概率宏观响应、正第四振幅及原完整 conformal-limit 问题均 OPEN。本节点目前无完整作者最终自读、无 source freeze、无末守卫、无正式审查交付。此次只为 MOP 指定审查到达时准确保存独立形成状态；之后须另行完成来源限界与全文自读，不能回填这个时刻为最终冻结。

只做手工解析及新 scratch 文本；未运行数学程序、数值/CAS、收到的 helper，未读 AGENTS2 或 forming peer 文件，未改任何旧冻结件、repo、stage、其他 unit 或 remote。
