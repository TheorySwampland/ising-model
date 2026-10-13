# 第六十七批：组件杀死保留原 Gram 平方，并给出全时间鞅上包络

日期：2026-10-13 UTC。Unit：**Ising 3.3.5**。

**已完整非作者独审并由真实共同作者 root 接收；本批发布采用新增数学票0。**

## 本批的有限数学进展

把 MCS 的正时回返规则分别赋给单个原始组件，再在组件对上取两个回返时间的较小者，可以恢复**同一完整观测路径上的原一次 Gram 平方结构**。
被杀死的原 Gram 平均具有一个连续正真鞅上包络，因此得到与有限图大小、源、率、耦合和时间范围无关的最大尾界及低于 \(p\) 阶的最大矩。

这个结论控制被杀死的量。原始未停止量与它之间保留一个精确的非负 \(K_t\) 加权退出差，仍未支付。
原始三维临界非 Gaussian 共形标度极限问题继续为 **OPEN**。

## 原对象和新的组件规则

使用原有限零场、自由边界铁磁实验及完整观测，保持非负源、有限率和原适配条件 \(qF\le w\)。
所有组件都在同一条实际输出 \(O\) 上求值；原电流的正偶占据、物理重复标记、原一次 Gram 因子、完整 \(T_0\) 与所有有序及对角条目均保留。
本结果不要求为完整观测协方差另外添加谱帽。

固定一个确定的实数 \(p>1\)。对原活跃根支持中的每个组件 \(C\)，定义

\[
J_C(t)=\int_0^t\|d_C(O_u)\|^2\,du,\qquad
\sigma_C=\inf\left\{t>0:J_C(t)-\frac{M_Ct}{4p-1}\ge0\right\},
\qquad I_C(t)=\mathbf1_{\{t<\sigma_C\}}.
\]

这是**首次正时回返**，不是在时间零即结束的普通命中。
每个固定有限模型中，所有相关组件同时满足 \(0<\sigma_C<\infty\) 几乎处处成立。
该规则依赖 \(C,p\) 和原路径，不依赖配对组件，也不依赖抽到 \(C\) 的根。
令 \(\tau_{CD}=\sigma_C\wedge\sigma_D\)。两个组件预算在 \(t\wedge\tau_{CD}\) 都非正，于是原同噪声指数鞅给出

\[
E_{\mathrm{actual}}K_{CD,t\wedge\tau_{CD}}^p\le1,\qquad
K_{CD,t}=R_C(O_t)^2R_D(O_t)^2.
\]

这个配对窗口不晚于 MCS 原来的配对正时回返窗口；恢复组件分解可能需要较早停止。
没有统一的确定性生存窗口，也没有统一杀死时间的矩界。

## 同一路径上的原 Gram 平方

令

\[
V_k(t)=E_{Q_k}[R_C(O_t)^2B_C I_C(t)],\qquad
\mathcal G_t=E_{\Pi_0}[K_{CD,t}I_C(t)I_D(t)].
\]

这里 \(E_{\Pi_0}\) 只平均初始记录，不平均实际观测。
展开 Hilbert–Schmidt 平方，组件指标可以逐个分解，得到精确恒等式

\[
\boxed{\displaystyle
\mathcal G_t=\frac4{T_0}\sum_{k:f_k>0}f_k^2\|V_k(t)\|_{\mathrm{HS}}^2.}
\]

只有原来的一个 \(g(C,D)=\langle B_C,B_D\rangle\)，没有第二次 Gram 加权或重新归一化。
这是依赖完整路径的平方，未证明其为仅依赖 \(O_t\) 的端点平方。

\(V_k\) 和 \(\mathcal G\) 是适应的 càdlàg 过程。
组件死亡时，包括多个组件同时死亡时，减去的矩阵逐项非负，故平方范数及 \(\mathcal G\) 的跳跃均非正。
这只控制跳跃；不推出死亡之间的漂移符号，也不宣称 \(\mathcal G\) 本身是超鞅。

## 连续真鞅包络和全时间最大界

将各组件对的原 Doléans 指数鞅停止在 \(\tau_{CD}\)，再按有限的原 \(\Pi_0\) 概率平均，得到

\[
\mathcal M_t
=E_{\Pi_0}\mathcal E^{(p)}_{CD,t\wedge\tau_{CD}},
\qquad \mathcal M_0=E\mathcal M_t=1.
\]

\(\mathcal M\) 在每个有限时间范围是真正连续正鞅。
共用观测路径不会破坏条件期望的线性；组件支持有限，也不需要无穷鞅混合的交换步骤。
逐路径 Jensen 不等式给出

\[
\boxed{\mathcal G_t^p\le\mathcal M_t\quad(t\ge0).}
\]

因此，对每个有限或无限时间范围 \(T\)，以及每个 \(u>0\)，

\[
P\!\left(\sup_{0\le t\le T}\mathcal G_t\ge u\right)
\le\min(1,u^{-p}).
\]

对所有 \(0<r<p\)，还得到

\[
\boxed{\displaystyle
E\left(\sup_{t\ge0}\mathcal G_t\right)^r\le\frac{p}{p-r}.}
\]

证明先在有限时间对连续包络作有界可选停止，再增加时间范围并从下方逼近阈值。
不使用无限时间的鞅一致可积性，也不宣称 \(r=p\) 的最大矩有限。
每个 \(p\) 对应自己的组件杀死规则，改变 \(p\) 会改变过程。
每个固定有限模型中相关组件只有有限多个且死亡时间均有限，所以 \(\mathcal G\) 最终几乎处处恒为零，并在每个 \(0<r<p\) 的 \(r\) 阶绝对矩意义下趋于零。
这没有给出跨模型统一的死亡时间。

## 原退出差仍然精确保留

去掉杀死指标的原 Gram 平均满足

\[
\mathcal G_t^{\mathrm{full}}-\mathcal G_t
=E_{\Pi_0}[K_{CD,t}\mathbf1_{\{\tau_{CD}\le t\}}]\ge0.
\]

这一恒等式在实际输出期望之前成立。取输出期望后，右侧就是原确定时间 \(K_t\) 加权退出费用，最大界没有支付它。
原确定时刻密度仍含原 \(p_t^{-3}\) 和原质量指数因子。
给定端点 \(O_t=z\) 后，还需要共同路径的条件生存概率；路径上 \(I_CI_D\) 的乘积不能推出这两个条件生存概率的乘积。
没有停止端点密度、独立输出替换或端点化的杀死平方。
没有活跃根时，原未归一化表达式为零，不形成 \(T_0=0\) 的归一化比值。

## 完整材料、审查与作者身份

| 文件 | 作用 |
|---|---|
| [CKG 主文](../work/original-gram-component-killing-martingale-envelope.md) | CK1–21及所有有限条件、证明与边界 |
| [原形成来源](../work/original-gram-component-killing-martingale-envelope-source.json) | 10项直接前提、实际作者读深与优先权 |
| [作者冻结](../work/original-gram-component-killing-martingale-envelope-author-freeze.json) | 原主文、来源及真实作者读回身份 |
| [完整非作者独审](../work/review-original-gram-component-killing-martingale-envelope.md) | 全部有限范围PASS，0必要修正，1新票 |
| [独审证据](../work/review-original-gram-component-killing-martingale-envelope-evidence.json) | 手工数学核对和实际来源绑定 |
| [真实共同作者接收](../work/original-gram-component-killing-martingale-envelope-author-acceptance.md) | root 实际完整阅读新独审后接受，作者0独立票 |
| [接收证据](../work/original-gram-component-killing-martingale-envelope-author-acceptance-evidence.json) | 实际接收与后来外门所闭合的事件 |

CKG 作者为 /root 与 /root/batch59_adoption_resume，两者独立票均为0。
新非作者、非盲独审者是 /root/resume_slp_reception，保留1张CKG票。
审者也是已接受前提 MCS 与 STPL 的作者，这一关系明确披露；本次没有把自己的前提作者检查变成对MCS的新独立票。
审者没有参与CKG形成，也没有预读其形成稿。
本批[发布采用核对](../work/review-batch-67.md)只检查已接收范围、身份、来源与发布，新增数学票为0，不把同一审查再计票。

原七件 78918 B、1690 LF 以原字节保存；冻结文字中的历史 pending 不重写。
实际审者外门和实际作者外门由[本批来源](../input/batch67-source.json)准确绑定。
MCS直接来源映射到已发布原字节副本；门的精确解析表示与 raw 门文件区分。
AGENTS及problem形成缓存分别比实际canonical原字节多一个终止LF；来源同时绑定两端精确身份与该关系，不改冻结缓存。

## 原任务的下一道缺口与发布范围

组件杀死解决了较早配对停止下的路径平方与最大控制接口，未解决原未停止退出差。
如何在原记录权重和原三维几何中支付该差，仍需新的数学论证。
完整移动 signed-Hessian 余项、原正时间相对四阶预算、无限体积极限以及完整三维非Gaussian共形结论都保持OPEN。
全部正Gaussian源与率没有因本批而被替换。

[第66批真实回执](../input/batch66-publication-receipt.json)记录实际提交 fa6a4517f0388b9d88d52ba7f35d359a0b0b5ff4，14件固定提交raw共419478 B全等。
本批范围是7件原稿副本、前批实际回执、报告、来源、0票采用稿和3个本unit导航，共14条路径。
第66批真实基线的1082个blobs、19个目录、1101项，变为1093个blobs、19个目录、1112项；1079个旧非导航原样保留。其他unit与根共享项沿用实际远端基线；不预记第67批未来提交。
数学为手工证明和真实独审；行政代码仅处理文本、JSON、路径、字节、哈希和Git树，不执行数学程序、模拟、枚举、旧checker或AGENTS2。
