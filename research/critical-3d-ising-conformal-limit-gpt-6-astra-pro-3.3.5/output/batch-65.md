# 第六十五批：原 Gram 支持记录上的条件退出费用可任意放大

日期：2026-10-13 UTC。Unit：**Ising 3.3.5**。

## 本批结论

本批采用已经完整独审并由真实共同作者接收的有限定理 CEA：
**对每个预先固定的正时间和每个有限目标，都存在一个有限连通铁磁树模型及原 Gram 法则支持的初始记录，使两种原始未停止退出费用同时超过该目标。**
所有最终边耦合与观测率严格为正；完整观测协方差范数、适配条件、删除质量及真实物理两端损失均满足统一上界。
同一模型的 MCS 停止二阶矩与 STPL 停止损失估计仍然成立。

这确定了现有停止路线的一条边界：仅凭这些有限上界，不能对每个支持记录给出统一的条件退出费用上界。
本批没有估计被选记录的原始概率，因此**没有证明原一次 Gram 平均发散**，也没有给出固定 Gaussian 率或三维临界格点的反例。
原始三维临界非 Gaussian 共形标度极限问题仍为 **OPEN**。

## 精确已接受命题

采用原始有限零场、自由边界铁磁实验，所有观测保留同一个实际输出。
设原支持扩展记录为 \(U=(k,C,C,i,j)\)，

\[
K_t=R_C(O_t)^2R_C(O_t)^2,
\quad
\sigma=\inf\{v>0:J(v)-\mathfrak m v/7\ge0\},
\quad\theta(v)=v\wedge\sigma.
\]

这里的 \(\sigma\) 是 MCS 的首次正时回返；不是时间零的普通命中。
每个固定最终模型中 \(0<\sigma<\infty\) 几乎处处成立。
对任意固定 \(t>0\)、有限 \(L\ge0\)，可选一个最终模型，满足

\[
w_x=1,\quad qF\le w,\quad 0<\rho\le3/4,
\quad q_k=1/12,\quad0<\mathfrak m\le1/3,
\]

且原记录概率与原有序标签概率都严格为正，同时

\[
E[K_t\mathbf1_{\{\sigma\le t\}}\mid U]>L,
\qquad
E[K_t\mathsf e(O_t)\mathbf1_{\{\sigma\le t\}}\mid U]>L.
\]

两项严格下界在**同一模型、同一记录**成立；模型可依赖已固定的 \(t,L\)。
真实物理两端损失满足 \(0\le\mathsf e\le\kappa_0\)，其中
\(\kappa_0=\frac12\log\cosh(2J)\) 可随整个构造族固定。
与此同时，对每个有限 \(v\ge0\)，已有停止结论给出

\[
E[K_{\theta(v)}^2\mid U]\le1,
\qquad
E[K_{\theta(v)}\mathsf e(O_{\theta(v)})\mid U]
\le\frac{\sqrt6}{2}\rho v.
\]

退出项始终保留确定时间 \(t\) 的 \(K_t\)，没有用 \(K_\sigma\) 替换；等号事件 \(\sigma=t\) 属于退出。

## 证明为什么能产生这个边界

构造由三点星形块组成：每个中心连接两片叶，中心之间再用正耦合连成链。
树上相关函数等于唯一路径上的 \(\tanh J_e\) 乘积，因此全图行和控制完整 \(F\) 与全部观测协方差；没有隐藏的未受控观测块。
在完整整数电流中选择重合源根通道，中心链边占据数为2、叶边为0，可得到严格正概率的全中心组件。
物理根不会因源根重合而消失。原 Gram 因子及同一星形块的两个不同叶端标签也都为正，原一次 Gram 归一化及完整 \(T_0\) 不变。

将其余内点积分后，真实两端相互作用由四个正钉扎权重给出：

\[
\kappa(H)=\frac14\log\!\left(1+\frac{\sinh^2(2J)}{\cosh^2H}\right),
\qquad \mathsf e=\kappa(0)-\kappa(H).
\]

辅助的解耦极限只用于每个固定有限块数的端点积分。
后续星形块只有叶端被观测，此时删除/实际输出密度比方向精确，实际均值为1且非恒定。
严格凸性给出其四阶矩 \(b_t>1\)，独立块乘积使两个端点费用分别含因子 \(b_t^{n-1}\)。
第一块中心仍被观测，真实两端损失几乎处处为正；这里不错误赋予其裸分配比“均值1”。

先选择有限块数，再以确定性的分配比上界和有界损失进行支配收敛，选取严格正的链耦合及中心观测率。
因此最终模型连通且所有参数为正；不要求辅助极限的中心子集已受原电流法则支持，也不要求停止时间连续。
最后从放大的完整确定时刻费用中减去已支付的非负存活费用，分别得到两项退出下界。
完整证明与独审见下表；本报告没有新增证明票。

## 已保存的完整七件与真实接收

| 文件 | 地位 |
|---|---|
| [CEA 主文](../work/original-gram-conditional-exit-amplification.md) | 完整 CEA1–18 与未编号条件、证明和边界 |
| [形成来源](../work/original-gram-conditional-exit-amplification-source.json) | 14项直接前提与形成时真实读深 |
| [作者冻结](../work/original-gram-conditional-exit-amplification-author-freeze.json) | 原主文和来源身份 |
| [完整非作者独审](../work/review-original-gram-conditional-exit-amplification.md) | 全范围 PASS，0必要修正，1张新 CEA 票 |
| [独审证据](../work/review-original-gram-conditional-exit-amplification-evidence.json) | 手工核对、读深及直接来源核验 |
| [真实共同作者接收](../work/original-gram-conditional-exit-amplification-author-acceptance.md) | root 实际收到并读完审查后接受，0独立票 |
| [接收证据](../work/original-gram-conditional-exit-amplification-author-acceptance-evidence.json) | 真实审者外门的精确解析内容与接收范围 |

数学作者是 `/root` 与 `/root/batch59_adoption_resume`；独审者是 `/root/resume_cdf_reception`。
独审是同一研究协作内的非盲、非作者审查；此前 MCS/STPL 审查、RSC2/THC 作者身份及另稿互审关系已披露，不增加或转移票数。
本批发布采用员 `/root/resume_slp_reception` 未参与 CEA 形成，本次负责已接收范围、身份和发布核对，**0张新数学票**。
发布核对不是第二次独立数学审查，也不代签 root 的作者接收。

原七件共 **89958 B、1917 LF**，以原字节复制，不修改冻结时的 pending 记载。
后续真实审者与作者外门分别关闭其实际读回步骤，并在[本批来源](../input/batch65-source.json)中绑定。
形成时 STPL 作者接收尚待完成这一历史事实保留；STPL 后来实际接受并已在第64批发布。
原 MCS/STPL 文件明确映射到已发布的第63/64批原字节副本；外门映射为已有来源中的精确解析表示，不声称另有同字节 raw 门文件。

## 本批采用与原目标的缺口

采用范围是已完整接受的有限条件退出放大命题，详见[0票采用核对](../work/review-batch-65.md)。
停止矩与停止前两端损失依然有效；本批说明如何把它们逐记录提升成统一退出费用上界的设想会失败。
下一步仍须研究原记录稀有度、原一次 Gram 权重与放大费用之间的共同控制，或利用原三维几何和固定率的更多信息。
这里仅指出剩余数学任务，不把候选研究路线写成已完成定理。

原 Gram 平均退出费用、移动 signed-Hessian 余项、正时间闭合、完整 \(H/g\)、无限体积极限及原三维非 Gaussian 共形结论均未支付。
本批的树模型族不替换原任务的全部正 Gaussian 权和率，也不给固定原实验改率。
所有数学证明均为手工；行政程序只处理文本、JSON、路径、字节、哈希和 Git 树，没有数学程序、模拟、枚举或旧 checker 执行。

## 发布基线与文件范围

[第64批真实回执](../input/batch64-publication-receipt.json)记录提交
`b0dfa8af985169ae0d6778efae1a2425518dc6b0`，14条固定提交 raw 共469923 B 全部相等。
本批以该真实 main/own 树为基线：11个新文件加3个本 unit 导航，共14条路径。
原1060个 blobs、19目录、1079项变为1071个 blobs、19目录、1090项；1057个旧非导航文件原样保留。
其他 unit、根共享文件与已恢复的历史成果继承实际远端基线。
当前材料不预记第65批提交或 raw 回执；最终采用读回与门通过后，由 root 刷新 main/own、非强制 CAS 并按实际提交验证 raw。
