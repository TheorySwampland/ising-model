# P24：原查询时限与实际残图预算

Ising 3.3.1，2026-10-08 UTC（Asia/Shanghai 2026-10-09）。在既有目录中接续，其他 unit 只读。**原始“三维临界 Ising 模型的非高斯共形标度极限”仍未解决，O1–O5 全部开放。** 本批得到原始查询数的定量尾界、源响应加权历史的明确时限，以及真实终端残图的平均相关／谱预算。最重要的未付项仍是把源归一化响应转成实际保留能量。

## 查询时限

取完整 Gaussian 源 \(w_L(z)=e^{-|z|^2/(2L^2)}\)，原临界协方差 \(G\)，势 \(F_L=Gw_L\)，方差 \(V_L=w_L^TGw_L\)，以及 \(\Theta_L=F_L(0)\)。所有量都来自实际临界三维格；\(L\) 可为任意充分大的实数。新 [QH 正文](../work/ns-extinction-query-horizon.md) 采用 3.3.3 已证明的 CT 空间包含与远距离协方差界，再补足显式 Gaussian 卷积，证明
\[
F_L(z)\le C\Theta_L\frac{L}{L+|z|_\infty},
\qquad
\sum_{z\in[-ML,ML]^3}F_L(z)^2\le C M L^3\Theta_L^2.
\]
这里的势衰减是继承归一化协方差包络后的确定性估计，不是确定临界指数。

**对原未加权单次停止律 \(\mu_L\)**，令 \(\tau\) 为全部查询数。每个查询发起点都在同一原 sourced-plus-vacuum 完整分量里；每顶点最多发起六次查询。用旧 CT 的分量逃逸概率 \(C/M\) 和原一访恒等式控制窗口内查询数，得到
\[
\boxed{\mu_L\{\tau>s\Theta_L\}\le C s^{-1/2},\qquad s\ge1.}
\]
因而对每个固定 \(0<q<1/2\)，\(E_{\mu_L}(\tau/\Theta_L)^q\le C_q\)。这不需要缺陷趋零，也不需要挑选 SQ 尺度；它没有证明查询数的一阶矩有限。

**对原响应加权所选查询律**，令
\[
\delta_L=-\frac{\kappa_4(M_{w_L})}{2V_L^2},\qquad
l_L=E_{\mu_L}\!\left[1-\frac{V_{H_\beta}(w_L)}{V_L}\right]\le\delta_L,
\quad m_L=2-2\delta_L+l_L.
\]
在 \(m_L>0\) 时，按第一色可预测损失 \(\mathcal L_{1,k}\) 选择一个查询，记 \(j=k+1\)：
\[
\widehat\mu_{1,L}(d\beta,j)
=\frac{\mathcal L_{1,j-1}(\beta)}{V_Lm_L}\,\mu_L(d\beta).
\]
QH 另行证明
\[
\boxed{\widehat\mu_{1,L}\{j>s\Theta_L\}
\le\frac{l_L+C s^{-1/2}}{m_L}.}
\]
若某条实尺度序列有 \(\delta_L\to0\)，则 \(m_L\to2\)，所选前缀长度 \(j/\Theta_L\) 在该加权律下紧。此处 \(j\) 是截至所选桥的查询数；不是完成后原记录的 \(\tau\)。上一个未加权 \(\tau\) 定理不能重新加权后直接使用。非碰撞灭绝子测度另有 \(q<1/2\) 分数矩；碰撞子测度仅以其精确质量 \(l_L\) 支付事件概率。

证明中的两项成本是 \(C/M+CM/s\)，取 \(M=\sqrt{s}\) 得到 \(s^{-1/2}\)。固定尺度的临界法则先建立，再使用各个有限窗口的确定性界；没有将外盒边界当成已查询边界，也没有交换未经证明的一致极限。

## 颜色与时钟

新的 [HR 正文](../work/ns-extinction-component-clock.md) 采用 3.3.5 已发表的 ES 完整记录扇区定理。主导非碰撞灭绝部分能表示成两个已接受的、带两色完整整数记录的分量：交换第二块的整体颜色后，再把两个 sourced colours 合并到同一色，使用原 nominal roots 运行，可确定重建 first-killed prefix。该参照保留接受权重，不是独立抽取两个原分量。

各块的合法单对 replay 具有旧 P21 packing 的边缘密度，经 SP 条件 clearing 写成
\[
\frac{d\bar\mu}{d\mu}(\beta)=\frac{1-d_\beta}{1-\delta},
\quad d_\beta=\ell_\beta+E_\xi\mathscr H_{H_\beta,w}(T_{\beta,\xi})/V.
\]
它在 \(\delta<1\) 时给 TV 至多 \(\delta\)，但不提供正捕获。一个允许重复标记的正权有限例说明：两个合法 replay 都可为空，而 nominal killed prefix 非空；这三种历史的 \(F,H,D,q\) 不能互换。

对原查询发起点累计 Gaussian 权重，令 \(\mathcal T_{L,k+1}=\sum_{r=0}^{k}w_L(z_r)\)。在未归一化非碰撞灭绝子测度上，其一、二阶矩分别至多 \(24\Theta_L\)、\(576\Theta_L^2\)。最后一次查询的发起点在其 parity 揭示前已知，first-kill 前缀抵消因而给出
\[
\boxed{
E_{\mu_L}\sum_{k<\tau}\frac{\mathcal L_{1,k}}{V_L}
\mathbf1_{\{\mathcal T_{L,k+1}>s\Theta_L\}}
\le l_L+\min\{24/s,576/s^2\}.
}
\]
HR 本身的加权时钟界与后来 QH 加入 CT 后的全前缀查询数界，保留各自来源和先后范围。HR5 的可预测性及旧边缘机制，也与后来读到的 3.3.3 XC9／XC11 重叠，已在[晚期来源核读](../input/peer-audits/p24-late-intake.md.txt)明确归属；本批不申领首次获得这些已有机制或原时钟空间局部化。

## 残图

[FB 正文](../work/ns-terminal-fragment-budget.md) 始终使用同一原记录的实际终端图 \(H_\beta\) 和实际 active set \(D_\beta\)。对每个完整残图分量 \(C\)，记
\[
\nu_C=\sum_{x\in C}w_xF_G(x),\quad v_C=V_H(w\mathbf1_C),
\quad L_C=\nu_C-v_C\ge0,\qquad \sum_C L_C=V\ell.
\]
在非孤立分量上，令 \(h_C(x)=\max_{z\in D\cap C}G_H(x,z)\)，并按残余源权定义
\[
\eta_C=\frac{\sum_{x\in C}w_xF_C(x)h_C(x)^2}{v_C},
\qquad\alpha_C=\eta_C^2.
\]
空 active set 或零源方差按正文取零；孤立点另用真实直接观测／padding 取 \(\alpha_C=1\)。对非孤立分量，显式非负 anchor 试探向量具有方差至多 \(v_C\)、目标协方差至少 \(v_C\eta_C\)。这既保留最坏存活边距离的旧下界 \(\alpha_C\ge t^{4d_C}\)，也适用于没有有限统一距离、但只有有限 anchor 的无限分量。

SP 的同一个缺陷预算给
\[
\boxed{\delta\ge\frac1V E_\mu\sum_C(L_C+p\alpha_Cv_C),\quad p=t^2.}
\]
普通删除损失和残留可达性在同一分量账户中支付。对原固定边缘 \(\rho_G(x)=w_xF_G(x)/V\)，取 \(\widetilde h=h_C\) 于非孤立分量，孤立点取已支付的直接项 \(\widetilde h=1\)，还能得到
\[
\boxed{\delta\ge pE_\mu\left(\sum_x\rho_G(x)\widetilde h(x)^2\right)^2.}
\]
这是记录抽取后的固定测试边缘质量；不能把它视为生成该记录的实际物理源坐标落在随机分量中的概率。

有限终端分量的真实协方差范数 \(\lambda_C=\|G_H|_C\|_{2\to2}\) 给更具体的混合界：
\[
\boxed{
E_{\mu_L}\left[\sum_{C\text{ finite}}
\left(1-(1-p\alpha_C)\min\{1,\lambda_C/\Theta_L\}\right)\rho_G(C)
+p\alpha_{C_\infty}\rho_G(C_\infty)\right]\le\delta_L.
}
\]
无限分量只取 \(b=1\)，没有给它赋予有限协方差算子范数。旧 IR 与格点等周估计给 \(\lambda_C\le C|C|^{2/3}\le C_\partial|\partial_EC|\)。因此先前 first-detachment 的边界预算扩展到所有终端有限碎片，包括之后进一步裂开的后代。互不相交、由终端整分量构成的有限集合族也可用；全部嵌套节点不能同时累计。

所有普通桥切割的交叉协方差恰好结算为 \(V-\sum_CV_G(w\mathbf1_C)\le V\ell\)。逐目标对的源响应也只在首次分离时灭绝，但仍带 \(g_{H_s}(S_{j,s}\triangle x\triangle y)/g_{H_s}(S_{j,s})\)。消除重数没有消除源归一化放大，这个差别正是剩余接口。

## 原始缺口

原题要求一个固定 \(c>0\)、固定 \(\Delta_\sigma\in(1/2,1)\)，使 \(c a^{3-\Delta_\sigma}\sum_x\sigma_x f(ax)\) 沿全部实网格尺度、不取子列地收敛，并有全部 Schwartz 混合矩、非高斯性、最终完整标量 OS 和完整 Möbius／SCT 协变。详见[原题](../input/problem.md)和[冻结接续页](../work/continuation-frontier-p24-2026-10-08.md)。

| 义务 | 已有工作 | 当前仍开放 |
| --- | --- | --- |
| O1 | 正则尺度及条件性指数限制 | 固定纯幂与固定幅度 |
| O2 | 方差归一化紧性、非零切向极限与子列矩 | 原指定归一化的唯一全尺度场与全矩 |
| O3 | 第四缺陷恒等式、原实际停止预算与本批查询／残图控制 | 原尺度一致的正第四振幅或另一非高斯见证 |
| O4 | 适当切向场欧氏对称与所有平面反射正性 | 原指定最终场上的完整 OS 联合条件 |
| O5 | 分离点代表与条件性约化 | 特殊共形协变和完整归一化相关层级 |

唯一 active 目标继续是原实际停止集的正 \(E_{\mu_L}q_\beta\)，或将晚期源插入响应支付到原 \(E_{\mu_L}(\ell_\beta+q_\beta)\)。原参考不变的 count-entropy challenger 保持原状。

3.3.5 SH 已在同一 SQ 上证明 \(j\) 离开每个 \(o(L)\) 时限；QH 现在给 \(\Theta_L\) 量级的上尾，XC 给原响应的空间局部化，ES 给其源放大比的下逃逸。这些都在明确的加权法则上成立，尚未与 FB 的普通终端质量构成已证比较。下一步应在这个受控查询范围内处理源插入势与实际保留能量，不以两套上界之间的表面冲突宣称矛盾。

## 来源与验证

初始只读快照是 `d6e49bf6cbf0a49368a5a4377ae7918d8b62261c`，真树 `fe765b58993635746035740807f8045729a0649e`。相对 P23 有 49 个变化对象、零删除、本 unit 零变化；全部实际获取 2,337,509 bytes。七对十四份数学主稿／审稿全文阅读，另两份完整导航、一份指针差分、32 份仅身份对象，具体见[初始核读](../input/peer-audits/p24-peer-delta-review.md.txt)与[身份表](../input/peer-audits/p24-peer-source-identity.json)。原有 282 处 peer pins、179 个不同路径在开工检查时无漂移。

发布前 `2f7d2bc576685074d4002ebfeace05434dacd59c` 的真树 `043fe8a0371225a3a3bd4c501158becc726994f5` 又出现 24 个同行变化路径，仍零删除、本 unit 零变化。[晚期核读](../input/peer-audits/p24-late-intake.md.txt)保留完整／局部范围和后来直接读取的 CT 祖先。XC9、XC11 及空间钟结论已经发表；HR／QH 的新增内容限定为所写颜色重建、查询量与时限推论。其他新增 mixed-plane 和 six-core 结果按各自实际法则及阅读范围记录，不被隐含接入本题证明。

其后的固定刷新 `58f69d8277dea1d611613445dac54b24bf2ee52d`，真树 `058e6adeb0f0f8532f287c2dfd8c3207696f25af`，相对 `2f7d` 有 62 个同行变化路径，仍零删除、本 unit 零变化。[四对象补核](../input/peer-audits/p24-publication-overlap.md.txt)全文核读 3.3.4 的局部响应／边界压缩主稿与作者检查，以及 3.3.5 的混合包络容量主稿与完整审稿。后者改善同一 SQ 上的缺陷与完整分量容量下界；前者的“terminal”指边界附着点。它们的具体新增范围保留同行归属，没有被接成 QH／FB 的隐含依赖。Root 另对新建 3.3.6–3.3.10 的 ENTRY 和完整题面共十份对象作[只读方向核对](../input/peer-audits/p24-new-unit-orientation.json)：分别以 Defect 接续、跨领域机制、纯幂与全序列唯一性、磁场／Lee–Yang 非高斯机制、格点共形响应为初始方向；各自仍指向同一个完整题面。这是方向材料，不计为数学成果。

HR、FB 与 P24-I 经[完整非作者审阅](../work/review-p24-clock-fragment.md)；QH 经[另份完整非作者审阅](../work/review-p24-query-horizon.md)。两份审稿出自同一未参与推导的审阅者，不计为两个独立审稿人。作者／root 的贡献和 frontier／late 的贡献者范围检查单列。冻结原稿中的作者阶段措辞保留，不伪造其原先已发布或已执行。

[新精确有理数诊断](../checks/check_ns_clock_fragment.py)只新成功运行一次，[输出](../checks/p24-clock-fragment-exact.json)覆盖两个非临界格点诱导图、750 个解析 current 类别候选、4,096 个四标记原子、68 个原停止记录、680 次颜色交换／致死前缀重建、208 个终端分量和 32 个非孤立试探。它独立枚举原响应与改变源的时钟分布并逐值比较；分量部分用实际残图、独立自旋和及有理数 Schur 界。它不验证无限临界过程、逐整数 multiplicity、临界指数或宏观非高斯性。QH 使用解析推导，没有新有限 fixture 或旧诊断复跑。

原 181 个 claims、83 条 current records、57 个基础来源及全部 supplement 原对象保留。本批新增 7 条明确登记，其中 2 条是同行结果的直接采用、5 条是具体接口／推论；新增 4 条 current records，总计 188 claims、87 records。登记、链接、字节校验和数学证明保留不同证据范围。

## 发布

数学内容已发布为 [`fbfd8407420b319049dca8f346adb6244d1c6339`](https://github.com/TheorySwampland/ising-model/commit/fbfd8407420b319049dca8f346adb6244d1c6339)，实际父提交 `60be50e24f1e89a5ff4b94bcda71bd9b5473e02c`，父 true tree `d72561cbb8650eea56ee9a62592c9d35cf8ff943`，新 tree `32a5db89ba7aff65cc780f9dee402ee1b57c8ecd`。`main` 的 non-forced、expected-head 更新实际成功。

完整真树比较通过：本 unit 内 38 个变化文件，其中 34 个新增、4 个既有导航／登记文件更新；1,094 个未改 own entries 与父树全部 3,730 个 outside-unit non-tree entries 的 SHA/type/mode 保全，零删除。内容批次共 1,132 个 own 文件。87 份 current records 内的 282 处 peer pins、179 个不同路径与实际父树匹配，零漂移。

发布后从固定内容提交完整重新获取全部 38 个变更文件，逐份 UTF-8 文本与冻结 payload 精确相同；不可变 commit 的 parent 和 tree 也另行核对。观察时间 `2026-10-08 19:04:22 UTC`，当时 main 为 `fbfd8407420b319049dca8f346adb6244d1c6339`。这些结论绑定固定提交，不依赖 main 后续是否推进。相对开工只读快照，实际父树的 106 个变化路径原样保留；该身份检查不扩大有界数学阅读范围。

[内容清单](../input/peer-audits/p24-content-manifest.json)、[最终整合范围核对](../input/peer-audits/p24-integration-scope-review.md.txt)及[本地字节观察](../input/peer-audits/p24-integration-byte-observed.json)按精确字节归档。整合检查者也是 HR 作者，因此明确属于贡献者检查；完整非作者数学审稿仍是 p24_peer 的两份独立正文审阅。整合中将 ENTRY 的当前“八个 unit”措辞改为不限定数量的平等地位说明，保留旧 P17 的历史八 unit 阅读范围。三份既有 Python 缓存不属于版本内容，操作性计数修复没有执行数学脚本。

本回执加入实际发布证据与三份附件，将四条新 current records 的 prepared 前缀改为 published，并再生导航；全部数学正文、完整数学审稿、四份 source records、188 个 claims、83 条旧 records、57 个基础来源、旧 supplement 及原始义务状态保全。不编造尚未发生的自身 commit。

内容结构检查通过：1,132 files、2,739 local links、577 blob pins、582 dependency paths、188 claims、87 current records 及 13 个登记负控制。新增附件后的检查另记入[机器回执](ns-clock-fragment-continuation-2026-10-08.json)。这些检查只验证登记、链接、字节和保存范围；临界数学结论按各自假设、证明与审阅判断。原始正振幅与完整共形极限仍未证明，O1–O5 全部开放。
