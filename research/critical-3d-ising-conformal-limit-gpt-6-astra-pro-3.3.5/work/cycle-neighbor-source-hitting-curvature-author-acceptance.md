# CNH-author-v1：主要作者对最终完整独审的实际接收

主要作者及接收者：/root/advance_matrix_marks。Unit：Ising 3.3.5。日期：2026-10-12 UTC。

**接收结论：实际全文接收 /root/review_sixth_curvature 对精确冻结 CNH-author-v1 的 PASS；无必须修订项。CNH 现有一张完整独立非作者数学票。本作者接收增加零张独审票、零张采用票，root 已披露的 Gram 作者侧贡献也增加零张独审票。**

本文件是最终审查的主要作者接收记录，不改写 CNH 正文、source、author-freeze 中冻结时的“待独审、0 票”历史字节。它不是原完整 source 混合、actual 平均或三维共形全标度目标的完成声明。

## 1. 接收的最终审稿及精确对象

最终审查文件位于同目录，文件名为 review-cycle-neighbor-source-hitting-curvature.md。审查者 /root/review_sixth_curvature 未参与 CNH 构造、推导、写作或作者修改；其此前其他稿件的工作身份已在审查开篇如实披露。本次完整冻结后非作者重建覆盖 CNH1–CNH17 及全部无编号论证。

| 对象 | 字节 / LF | SHA256 | Git blob |
| --- | ---: | --- | --- |
| 最终完整独审 review-cycle-neighbor-source-hitting-curvature.md | 22,726 / 293 | f8ba6641e00211f4e27d0487af2e660fa4ab619533a8c4d22730d9b7621d4aa9 | d13077f86183bf2d15f1e94db4c973dcdc98d40d |
| 数学正文 cycle-neighbor-source-hitting-curvature.md | 12,413 / 214 | ea4040e79c311b283949d5e448104cf1bd07f2244258911a31a29248b42bca37 | 415a56534dcc984892fbb9717f6f6821d52bfe94 |
| 来源 cycle-neighbor-source-hitting-curvature-source.json | 10,016 / 197 | 3cddf4550d40d325d22f9e77b65d823aac0f6393e78cf3d2ebc0935d4feabe74 | 187773b098ae325e76ac2de6ac0e58907a4da717 |
| 冻结 cycle-neighbor-source-hitting-curvature-author-freeze.json | 8,105 / 144 | e05e27afabf865c54f3614de29fcd7f64edd5e1ed1c3e2909390d4497e7f8b3e | d0bc053a035bb76acadf171bfaec2d81903a3a88 |

以上四件在本次接收中按实际文件重新核对全部字节数、LF、SHA256 和 Git blob；身份与 parent 交接、作者冻结及审稿所载一致。审稿结论是 PASS，无必须修订项，没有须等候作者数学修订才成立的条件。

## 2. 本人的实际阅读与证据接收

本次主要作者接收实际完整读取以下范围，工具返回均未截断：

| 对象 | 本次实际阅读 |
| --- | --- |
| 最终完整独审 | 1–293 LF，全文；接收过程中再次全文读取最终同一身份 |
| CNH 数学正文 | 1–214 LF，全文重新读取 |
| CNH source | 1–197 LF，全文重新读取 |
| CNH author-freeze | 1–144 LF，全文重新读取 |
| ising-model/AGENTS.md | 1–31 LF，实际缓存全文 |
| 本 unit input/problem.md | 1–20 LF，实际缓存全文 |

最终审稿没有另附新独审证据文件或新数学程序；第 2–12 节的解析重建、对象表与保护核查就是所用证据。本作者已实际读完这些证据，包括全部 current 规范化、半分区因子、switching、单环平方余量和原矩阵费用。没有把不存在的附属证据文件或未执行的程序列成接收成果。

MCC 的 629 LF 在本连续作者会话较早已全文读取，CNH 推导时又实际读取 28–116 LF；这两项历史阅读已在 CNH source 如实记录。本次接收对 MCC 作身份反查，**不声称本轮新读了 MCC 全部 629 LF**。审查者本轮全文读取 MCC 的事实属于其自己的阅读记录，不能变成本作者的本轮阅读。

SFE 正文及 source、BHR 正文是本作者较早实际全文读过的作者侧背景；本轮对其作绑定保护检查，不新增正文阅读或独审主张。THS manifest 的程序化解析、其 19 个对象和后续四件对象的散列核对，也不是本轮新读其全部数学正文或重跑证书。

AGENTS.md 与 input/problem.md 均为已有缓存，比 canonical 多恰好一个终端 LF。仅在内存中去掉该 LF，分别核得 canonical 的 817 B / 30 LF、Git 0f0b092d419aeb62b1cccce22a8c66929b38e05a，及 2,304 B / 19 LF、Git a7f72f81c2525372171d0ae3b6470d77a32bf8c6。实际缓存未被编辑。

## 3. 实际接收的数学判断

我接受审稿对下列完整证明链的核定。

首先，原完整 source-plus-vacuum current 的总质量是 \(G_{br}Z_V(0)^2\)；按完整根组件分解时，两份跨边界 current 同时为零，外部因子是 \(Z_{V\setminus C}(0)^2\)。乘原 \(R_C^2\) 后，保持
\[
Q_{br}(C)R_C^2=\frac{W_{br}(C)Z_{V\setminus C}(h)^2}{G_{br}Z_V(h)^2}.
\]
审查逐一核实完整组件、原均值零延拓及后验 \(m_i\) 曲率坐标，未换成重新归一化的 tilted law。

其次，根 r 和原 source b 必须是更新点 i 的两个不同邻居。删 i 后是从 r 到 b 的整条路径，因此唯一避开 i 的原组件为 \(C_0=V\setminus\{i\}\)，其完整质量是 \(\prod_{\ell=1}^{L}\sinh J_\ell\cosh J_\ell\)。两条被切断的更新边不带额外 cosh 因子。

全分区的两个半分区都保留 1/2，写成 \(Z=Ae^{-h_i}+Be^{h_i}=2\sqrt{AB}\cosh(h_i+\eta)\)。任意有限独立 signed fields 下，\(B/A\) 是一个严格正权的有限自旋平均，故 \(|\eta|<u+v\)。这给出原曲率的精确负项，而零场翻转对称性仅支付正组件分子 \(M_\phi(h)\ge M_\phi(0)\)，不支付整个分区比值或任何全局 domination D。

对 \(j\in C_0\)，零场颜色 switching 完整给出
\[
W_0+M_{\phi_j}(0)=Z_V(0)^2G_{rj}G_{bj}.
\]
目标两份 current 自身自动保证所需 union 连通，故没有遗漏残余连通事件；当 j 是 r 或 b 时用单位对角直接处理。任意场 covariance 乘积未被冒充为这一零场身份。

单环高温式随后给出完整非负平方余量
\[
Z_V(0)^2G_{rj}G_{bj}-W_0\cosh^2(u+v)
=C_{\rm path}\cosh^2u\cosh^2v\,p(c-d)^2\ge0.
\]
此式连同有限场严格 cavity 界支付 singleton 曲率。非空集合命中标记通过在唯一负组件上与某个 singleton 相等、差仅支持于含 i 的正组件来支付；P={i} 单独由正质量全图组件支付。这个支持论证没有从任意标记的逐点顺序推断有符号曲率顺序。

原零场 deletion matrix 的树路径公式把 B 条目写成非负常数与命中标记。固定 D 后，原 Gram 保留
\[
g(C,D)=\sum_{j,k\in V}q_jq_k b_D(j,k)b_C(j,k),
\]
含全部对角、根行列及两个非对角次序，固定系数逐项非负。此处依赖逐条目正性，不依赖 B 是 PSD；也不允许对随输出变化的 D 权重略去导数或 \(R_D^2\)。

零耦合连续延伸只针对极限 \(G_{br}>0\) 的原定义渠道，并只保留非负。审稿补明无限 current 级数的局部一致支配，未在零路径乘积处使用除法。严格正始终限于原正耦合、有限实场及非零所述标记，没有全场统一正间隙。

## 4. 反向绑定与旧文件保护

写入本接收前的本作者独立机械核查于 **2026-10-12 14:05:55 UTC** 返回 PASS。核查逐项从实际 source、freeze 和 THS manifest 提取描述符，并直接读取每个所指文件的字节重算身份；不是仅比较两个描述符字符串。

| 核查组 | 描述符出现项 |
| --- | ---: |
| CNH source：main、四个 read_inputs、旧 THS manifest、四个后续 THS 对象 | 10 |
| CNH freeze：两个主对象、四个 bound_read_context、旧 THS manifest、四个后续 THS 对象 | 11 |
| 旧 THS manifest：九个 frozen_objects、三个 nonproof_diagnostic_outputs、七个 unchanged_source_inputs | 19 |
| 合计 | 40 |

这 40 个出现项指向 29 个不同文件，重复描述符全部一致。再加入 CNH freeze 自身及 AGENTS.md、input/problem.md，得到与审查所核相同的 32 个保护文件；再加入本次收到的最终 293 LF 独审报告，**本作者接收共保护 33 个既有文件**。所有字节数、LF、SHA256、Git blob 均匹配指定身份。没有将重复绑定误计为不同文件，也没有把原 THS freeze 自身算进其 19 个内部记录。

保护范围包括全部原 THS 19 项、THS freeze 自身、后续 THS acceptance/review/results/harness、CNH 所绑定的上下文及三件冻结主对象。旧主稿冻结 pending 状态与旧 THS 接收字节保持原样。全文读回本接收之后，须再次执行同一组只读身份核查；该最终时点与本接收自身身份在最终交接另报，避免自身散列的循环嵌入。

## 5. 范围、票数与后续研究边界

本次接受的精确范围是：任意长度有限简单环、任意有限正耦合、任意各自独立的有限实场，在更新点两邻居确定的原 \(Q_{br}\) 单一渠道下，全部非空集合命中标记严格正曲率，以及其非负 coverage 正锥、原固定 B 条目和 fixed-D 完整有序 Gram；规定分母为正时的零耦合极限只得非负。

其他 source x、重复 source x=r 及原 full w 混合并未由 CNH 支付。一般 theta 端点 OR、一般图较小 B/g 类及原同输出 actual 平均仍待证明。任意递增全标记曲率已受 TMC 障碍限制；全局固定标记 domination D 与该坐标曲率是不同命题。标记乘积不从 coverage 正锥自动闭合。

原 actual 所需 \(R_C^2R_D^2\)、\(N_{CD}\)、\(p_t^3\) 分母与共同输出相关均保留为未付问题。本接收没有新的 operator cap、inverse-Gram 控制、moving covariance/fourth tensor 上界、无限体积传递或尺度交换。固定三维临界模型的无子列全标度极限、全部 Schwartz 矩、OS 性质、非高斯性及完整 Möbius 共形结论仍 **OPEN**。

| 身份或对象 | 本次票数处理 |
| --- | --- |
| /root/review_sixth_curvature 的最终 CNH 完整非作者审查 | CNH 一张完整独立数学 PASS 票 |
| 本主要作者接收 | 零新增独审票；零采用票 |
| root 的已披露完整有序 Gram 作者侧贡献及其接收 | 零额外独审票 |
| SFE 协作者输入、BHR、作者自检 | 零独审票；未审端点正性不作前提 |
| MCC、THS、TMC、RP 及其他祖先 | 零新增数学票，零新增采用票 |

本次只新增本接收 Markdown 文件，不新增或运行数学程序；所有 Python 均仅用于经 uv run 的身份核查。不改任何既有稿件、其他 unit 或远端，不读 AGENTS2。没有新读外部论文，也无文献优先性主张。后续对缺失 source 渠道的任何新推导在新 followup 目录另存，保持零票待其自身独审，绝不回写 CNH 或 THS。
