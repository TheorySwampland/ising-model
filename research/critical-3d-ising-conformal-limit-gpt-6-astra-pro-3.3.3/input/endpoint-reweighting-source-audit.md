# PRW 采用与来源：同 H/SQ 原源密度的弱二阶端点

2026-10-08 UTC。Unit **Ising 3.3.3**。原始任务仍为[完整题面](problem.md)的固定纯幂、全实网格、全部混合矩、非高斯 OS 及完整 Möbius 共形极限。本批采用一份后继解析证明和一份完整非作者审稿；原始联合目标未解决。

## 1. 采用身份与真实角色

[PRW 主稿](../work/source-pair-endpoint-reweighting-on-h-scales.md)为15594 B、318 LF、0 CR，SHA256 d1108daf7c2b5b618dbaf7963d0688c0e29550b48df11d8ba580c363e7e9055c，Git blob f3f5bc3e28f3a7c473ec60c8bfe568128573e666。[完整非作者审稿](../work/review-source-pair-endpoint-reweighting-on-h-scales.md)为19572 B、228 LF、0 CR，SHA256 ece91729036b4492d1e19b426da328e288afe59201dbfbd08dd17fd750ee04fe，blob5fa65e2d691920fafcf83e4c1ecde2dcf73de59d。审查 verdict 为 PASS、零必改；canonical 均采用原冻结 v1，不修改历史 pending 文字。

root 提供 near-pair 端点计数、far-region 矩及 Gamma 产品路线；new_unit_intake 核对并完成全文，包括有界目标截断与隐藏密度论证。两者均为 PRW 作者侧。transport_review 在作者冻结后完成全文非作者审查，未预先供给这些推导。本批只有这一项新完整独审。

PR v1 已在 [REC](../output/continuation-record-laws-2026-10-08.md)采用。new_unit_intake 的 PR v1 独审先于 PRW 作者工作，旧独审角色不追溯改变，也不移作 PRW 独审。root 本次全文读 PRW 主稿、完整审稿和证据，仅作作者侧采用核对，不增加独审票。

## 2. 准确新增量词

保留原实际临界自由态、完整 Gaussian 源及原确定性量
\[
\pi_R(a,b)=w_aw_bG_{ab}/V_R,\quad
\rho_R(a)=w_aF_a/V_R,\quad
\nu_R=\rho_R\otimes\rho_R,\quad
r_R=d\pi_R/d\nu_R=V_RG_{ab}/(F_aF_b).
\]
采用的 \(\mathcal H\) 是 PR-H/P25 IM-H 同一个固定包络族。没有另行取得所有实尺度的 H 包络，也没有把随机删域替换成原域。

PRW4 证明对所有 \(R\in\mathcal H,s>0\)
\[
\nu_R\{r_R>s\}\le\min\{1,A_2s^{-2}\}.
\]
近对计数严格保留 \(1+|a-b|_\infty<L_a\)，\(L_a\le1\) 为空，对角不删除；完整 Gaussian 吸收远端线性指数，far 区域才使用强二矩。原强二矩的对数上界与本弱二矩相容，未声称实际发散、强二矩一致或最优性。

对同一个给定 marks 后的概率 kernel \(K\)，原／辅助完整记录 law 为 \(\pi_RK,\nu_RK\)。每个共同 \(0\le U\le1\) 满足
\[
E_{\pi K}U\le\min\{1,2\sqrt{A_2}\sqrt{E_{\nu K}U}\}.
\]
固定 \(m\) 个独立初始 pair 允许后续 kernel 任意共同依赖，反向乘积密度的尾为
\[
C_m s^{-2}(1+\log_+s)^{m-1},
\]
对应均值界为 \(C_m\sqrt\epsilon[1+\log(1/\epsilon)]^{(m-1)/2}\)。\(\epsilon=0,1\) 单列，固定 \(m\) 的常数不称对增长 \(m\) 一致。直接 layer cake 避免对未经证明凹的对数表达式使用 Jensen。

隐藏记录后的比较由共同 observation 的拉回保留；隐藏 RN 密度在辅助 law 下取条件期望。单对弱尾允许 \(4A_2\) 常数，产品尾也明确允许常数改变；没有弱 \(L^2\) 准范数以常数一收缩的断言。

完整实际 kernel 采用 PR/CP 已证的固定 marks、自由外盒、固定 R 全可和源限序。这里没有新的整体 current 一致过限主张。不同 pairing 的 kernel、额外 response-selected 密度、线性 \(O(\delta_R)\) 费率与正容量均未由初始换权支付。

## 3. 来源阅读和执行计数

完整作者包九件、完整 reviewer 包五件原串按[数据包](endpoint-reweighting/README.md)保留。审查者全文新读四份采用来源：PR v1及其完整审稿、P25 IM及覆盖P25的完整审稿；四件均独立核对身份及实际原始本地副本。这次审查没有重新fetch远端，也没有全文重读P25另两主稿或ADC外部论文，旧审查者的祖先阅读没有转记为新阅读。

PRW 作者与独审均未运行数学数值、符号、枚举或模拟程序，计数均为零。身份核对和原串复制不计数学测试；root没有为了发布重复执行数学程序。历史freeze脚本原样保留，只有已核实读写行为的相对路径身份工具被说明为可移植。

## 4. 第91批完整只读接入

[并发接入](concurrent-batch91-record-intake/read-only-intake.md)固定本unit提交 d9e22797bd21cd536d18bb0bf04b99bca742ecf4，并明确第91批 RLS/PMF 与其采用的同行 ICM/PFI 范围。new_unit_intake 全文读六个本批正文1170 LF及两个同行主稿586 LF；同行两份审稿只新读各1–22 LF。13份实际来源、18份内嵌对象与4个canonical映射全部身份核实。root本次全文读接入、freeze与reading scope，没有据此声称新全文阅读全部被接入证明。

RLS 的原增广 \(C\) clipped 截面质量小值尾和 \(p<1\) 负矩、ICM/PFI 的正预解式／平面无零空间及逐核连续投影残余均按原假设保留。它们不补充 PRW 的 pair-RN 端点，不将原 \(C\) 几何转为 \(T/S\) 容量，也不支付实际 ZA 避免权重或微观硬平面恢复。AC 的稀有 total-record 本就具有丰富截面，原概率与条件分配两者仍须共同处理。此次接入不增加数学独审票。

## 5. 发布与并发边界

[REC 的实际90件回读](continuation-rec-publication-readback.json)固定提交 dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef，parent0252b61278705c7dd01a395a3ec6df3e71d01f42，tree487c33ff33e4b396047ca1400705222cbec38764；本批归档这一已完成事实。

当前准备从该不可变 REC 树和完整导航接续，只在本unit增加文件、对三个入口各作一处可逆插入。第91批、REC和所有其他unit保留；发布前还会核对actual main，整树逐叶检查并使用expected_sha、force=false。旧后台终止状态没有被推断。未来commit与全文回读只在实际成功后记录。
