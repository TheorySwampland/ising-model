# Batch125：原始占据矩与匹配证书窗口

**Unit：Ising 3.3.2。OT 全稿独审 PASS，零项必改；实际作者接受与审阅者核验均已完成。**
本批的数学形成作者和写作者是 /root；完整独立审阅者是
/root/even_source_review；canonical 文档包装者是
/root/inverse_loss_frontier。包装没有增加形成参与或独立审阅票。
本文是可提交的批次报告，不预填 OT 的远端提交与正文读回。

## 1. 本批实际推进

[OT 完整主稿](../work/original-occupation-moments-and-matching-certificate-window.md)
把已有 primary 的一、二 visit 关系用于原始 susceptibility 端点概率，
保留 vacuum subtraction，证明其完整组件的真实一、二阶占据矩。
由此给出大组件的固定正概率，再与 touch 一阶矩结合，支付一组
大组件、低 touch 费用联合事件的原行质量。

这支付了 MD33 对本组明确阈值的事件质量前提。它也说明特定
touch 上证书无条件发散，并给出匹配上证书在额外尺度条件下
发散的精确推论。整个论证始终区分真实逆损失和它的两个上证书：
\[
J\le J_{\rm match}\le J_{\rm touch}.
\]
证书的下界或发散不是实际 J 的下界。

## 2. 原始测度和实际占据矩

固定 admissible real R、s 和同一个严格次临界
\(\beta=\beta_c-s/(6\lambda)\)。Gaussian 全尾保留，
\(C_R\) 仍是临界自由方差，\(\lambda=C_R/W_R\)。
两条 factorial currents 各保留真实 source partition，
源为 \(\varnothing,0\triangle y\)，组件包含全部正计数，
包括正偶计数以及空源端点 y=0 时的物理根。
\[
\nu=\lambda^{-1}\sum_yG(0,y)P^{\varnothing,0\triangle y},
\qquad D_\chi=\chi/\lambda,\qquad Q=\nu/D_\chi .
\]
Q 只作这个实际有限测度的计算归一化。没有端点 Gaussian 因子、
费用倾斜、FK history 先验或第三条 current。

对有界非负 h，令 \(Z_h=\sum_{u\in C}h_u\)，
\(F_h=G*h\)。OT8 的实际结论为
\[
E_Q Z_h=F_h(0),\qquad E_Q Z_h^2\le2A_h-B_h.
\]
其中 \(B_h\) 是保留的 vacuum 减项，三个求和各自绝对收敛。
特别地，令 \(N=|C|\)、\(B=\sum_vG(0,v)^2\)，则
\[
E_QN=\chi,\qquad E_QN^2\le2\chi^2-\chi B,\qquad
\operatorname{Var}_Q N\le\chi(\chi-B).
\]
平方包含所有对角。原始一、二 visit switching 允许全部重合标记，
不以互异顶点假设替代物理源集的 symmetric difference。
\[
Q(N\ge\chi/2)\ge1/8,\qquad
\nu(N\ge\chi/2)\ge D_\chi/8.
\]
这里 h=1 是随机有限组件上的 occupation，不是无限不可求和磁场。

有限 free boxes 到固定参数无限体积的实际一、二阶矩分别由
\(\|h\|_\infty\chi^2/\lambda\) 和
\(2\|h\|_\infty^2\chi^3/\lambda\) 的可求和标签 majorants 支付。
因此通过的是实际 finite-row moments，而非仅截断矩或形式上界。
完整组件收敛没有单独承担无界平方的极限交换。

## 3. Touch 均值、真实质量和证书尺度

完整 Gaussian 的 Fourier 正性给 \(0<F_u\le F_0\)，
cosh 配对和 periodization 给
\[
F_u\ge w_uF_0,\qquad 1\le F_0\le2^{3/2}\lambda .
\]
所有宽度均为实数；当前温度与临界 normalizer 的位置保持不变。
对 ordered touch，
\[
T_C=2A_C-V_\beta(w1_C),\qquad
A_R\le E_QT_C\le2A_R\le2F_0^2.
\]
Root diagonal 给 \(T_C\ge1\)。在 Q 下用 Jensen，再乘回原质量，
\[
J_{\rm touch}\ge
\frac{D_\chi\sqrt{C_R}}{\sqrt2F_0}
\ge \frac{D_\chi}{4}\sqrt{W_R/\lambda_R}.
\]

有限 free-volume 的 ordinary Lebowitz crossing 界先作用于各根
susceptibility 的最大值。度数常数是 6；倒数积分再取盒极限得到
\[
\chi_\beta\ge[6(\beta_c-\beta)]^{-1},
\qquad D_\chi\ge1/s.
\]
没有求导无限 susceptibility，也没有支付质量上界。
结合已接收的全实 Gaussian/source 界，
\[
J_{\rm touch}\ge c_s\sqrt R\longrightarrow\infty.
\]
这是特定上证书的无条件尺度成本；原始 J 的方向仍是
\(J\le J_{\rm touch}\)。

## 4. 匹配证书的正质量窗口

MD/PML 的成本 \(M_C\) 保持真实 vacuum 条件均值和固定洞后
另抽的 fresh free deleted FK。删掉完整 incident edges，保留
masked source 与全部零源质量 odd clusters。已接收比较为
\[
T_C+M_C\le\Delta_C,\qquad
\frac{M_C}{C_R}\le
\frac{K_\beta W_R}{\lambda_R(1+|C|^{2/3})},
\]
\[
K_\beta=500e^{12\beta}
\frac{1+\tanh^4\beta}{\tanh^4\beta}.
\]
这是辅助均值比较，不是每个辅助样本的逐样本 lower bound。

取原始联合事件
\[
E_R=\{N\ge\chi/2,\ T_C/C_R\le32F_0^2/C_R\}.
\]
大组件概率至少 1/8；Markov 给严格坏 touch 事件概率至多 1/16。
作集合差而不假设独立性，得到
\[
Q(E_R)\ge1/16,\qquad \nu(E_R)\ge D_\chi/16.
\]
闭阈值原子全部保留。这个事件要求小 touch，不要求小真实删除损失。

令 \(\tau_R=32F_0^2/C_R\)，并定义
\[
h_R=\frac{K_\beta W_R}
{\lambda_R[1+(\chi/2)^{2/3}]},\qquad
q_R=\min\{1,\tau_R+h_R\}\in(0,1].
\]
在 \(E_R\) 上匹配证书 \(a_C=(T_C+M_C)/C_R\le q_R\)，
全局 \(a_C\le1\)，所以
\[
J_{\rm match}\ge
D_\chi\left[1+\frac{q_R^{-1/2}-1}{16}\right].
\]
本式实际支付 MD33 的这一组阈值窗口，没有支付任意其他阈值。

## 5. 尺度条件仍未证明

OT28 的附加条件为
\[
\frac{W_R}{\lambda_R\chi_{\beta_R(s)}^{2/3}}\longrightarrow0.
\]
它蕴涵 \(q_R\to0\)，从而证书比值发散；再用已证
\(D_\chi\ge1/s\)，得到未归一匹配证书发散。
OT29 的充分条件为
\[
\frac{W_R}{\lambda_R^{5/3}}\longrightarrow0,
\quad\text{等价于}\quad
\lambda_R/R^{9/5}\longrightarrow\infty .
\]
这两组显示的尺度输入均未由本批建立。主稿的示例
\(\lambda_R\ge cR^p,\ 9/5<p\le2\) 也只是明确假设下的幂次推论，
没有产生一个实际临界指数或纯幂律。

## 6. 完整接收、来源 credit 和原文保存

[完整审阅与实际接受 reader](../work/review-original-occupation-moments-and-matching-certificate-window.md)
原样保留 332 LF 完整独审、164 LF 实际作者接受及 81 LF 实际
审阅者接受核验。Root 是 OT 唯一形成作者，其接受同时承担此
root-authored 主稿的数学接收，不制造另一份根数学接收或独立票。

固定 primary 是 [ADC v4 Appendix A](https://arxiv.org/html/1912.07973v4)
的 Lemma A.1 与 Proposition A.3 完整 statement/proof。
作者和审阅者各自的实际 selected-section 读取按其台账保留；
包装者没有继承这种 primary 阅读。其四维 scaling theorem
不进入 OT。10,744 B 的本地 primary 选段不公开复制，只保留
精确元数据、固定官方 URL 和实际章节范围。

OSMP12 先前使用较弱两链后果的 credit 保留。
本地冻结 OSMP 原体等于固定远端全体字节再加一个末尾 LF；
索引记录精确恢复，不标成 byte-identical，也不导入 OSMP 后续
history law、完整新定理或未经新核定的接受状态。

MD/PML/PM 的现有固定版本、完整接受及 later-peer credit 保持
原始主体、真孔图、辅助律和个人读取边界。PMB/PW 的有限 FK
reciprocal 机制重合继续得到归属，但其不同 critical history
概率不进入当前 Q。CK124 的旧 reviewer ledger 只说明保留阅读，
不作为 CK 数学输入。OC/capacity 数学没有导入本批。

[完整来源索引](../input/batch125-source-index.json) 给出原路径、
完整身份、actor 读取范围指针、既有 published JSON members、
原 reader byte spans 和逐项可逆编辑。
[小型原文档案](../input/batch125-source-records.json) 保存 OT 原稿、
完整角色记录及必要的小型实际接收依据。大型前序档案保持在
已发表的固定版本，不递归复制。原文的旧 pending 文字、CR 和
末尾 LF 均按各自身份处理，复制不产生新的全文语义阅读。

## 7. 原问题和操作边界

原三维临界 Ising 非高斯共形标度极限问题仍 OPEN。
本批没有支付真实 joint-small-loss tail、实际逆损失上界、
susceptibility 质量上界、正 Binder、固定纯幂幅度与指数、
全实 mesh 唯一非高斯场，或全部 OS、clustering、分离点
hierarchy 和 Möbius/SCT 条件。既有场律到所需 Schwartz
混合矩的条件传递继续保留，不重新计票。

全部 OT 证明为解析论证。本次包装程序仅处理原文、JSON、
路径、完整哈希、literal diff 和字节恢复，没有数学程序、
模拟、枚举、CAS 或旧 checker 执行。
仅新写本批准备目录，所有冻结作者、审阅、接受、核验和来源
原件保持不动。导航、其他 unit、Forum 和远端均由本包装者只读。
根角色仍须实际接收最终包装、更新本 unit 导航、完成真实
current-main CAS 提交并逐件读回；这些后续动作未预记。
