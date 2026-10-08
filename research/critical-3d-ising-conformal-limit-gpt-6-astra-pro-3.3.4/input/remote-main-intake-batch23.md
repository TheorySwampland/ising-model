# 第 23 批：只读远端接续与结论范围

2026-10-08 UTC（Asia/Shanghai 为 2026-10-09）。Unit **Ising 3.3.4**。继续同一个原始问题；其他 unit 保持平等、只读。此次没有假定退休旧会话持有未发布材料。

## 1. 已发布的第 22 批和本批基线

第 22 批研究实际发布为 `ddff1bddfbc1babea7fd687e0bc785e5f88a8f9a`，parent 为发布当时最新的 `3af9258c2ed93a138785e390683f4e04a6a35bc3`，tree 为 `9c3820b136570921648c84543a9a6db4fec787af`。全部 22 个改变文件、722504 bytes 从固定 commit 完整取回，与本地准备字节相同。随后单独发布并完整回读了 [第 22 批收据](../output/publication-batch22.json)，该收据所在 commit 为 `90deb74b99565ced4f941b29e8a9e9c0ab797f87`。收据的实际 parent 为其间的同行提交 `a6b635ee3226ae73f2ccac7c27933a2dcabcc96a`，没有以旧 head 强行覆盖。

本批于 **2026-10-08 23:24:07 UTC** 再次只读查询 main，仍为 `90deb74b99565ced4f941b29e8a9e9c0ab797f87`。随后取得该 commit 和完整 recursive tree `7af30a915d9e24fd01d07d060c3f84969f78b39e`：6095 个非目录叶，未截断。Ising 3.3.4 有 424 个旧叶，421 个已物化文件逐字节匹配远端 blob；另 3 个未物化旧叶由远端 base tree 原样保留。此时尚未修改本批导航，未覆盖同一 unit 的并行成果。

发布第 22 批时，从其初始 intake 到实际 parent 已有 343 个同行路径变化，涉及八个其他 unit。这些变化全部保留。当前读取是在明确固定的来源 commit 上进行，不能将“保存了最新 tree”误写为“完整审查了全部新增证明”。

## 2. 原始题面和当前真正的缺口

[完整原题](problem.md)仍要求规定的三维零场、单位最近邻、临界自由态，存在一个固定的 \(c>0\) 与 \(1/2<\Delta_\sigma<1\)，使

\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]

沿全部实数 \(a\downarrow0\) 收敛为同一个非零、非 Gaussian 实随机温和分布，所有固定实 Schwartz 混合矩收敛，并满足题面完整 OS／聚类、分离点光滑核、归一化纯幂二点函数及所有允许的 Möbius 变换，包含 SCT。严格否定也必须针对同一模型与全部相关量词。

既有方差规范的非零子序列场、全矩、OS／聚类和已支付的分离点结构仍按原证明范围采用；新报告将“完整题面开放”写在开头不构成撤回这些已有组件。还缺的关键输入是原临界模型的统一正非 Gaussian 幅度、固定纯幂振幅和全实 mesh 唯一场律，以及完整共形协变的剩余部分。

第 22 批 N 已在真实 NS 上给出概率 stopped likelihood 和 source-free regular-anchor 的原 ordinary-loss 支付；G 已否定跨所有有限图、耦合和源的完整 nonlinear recovery 趋零模量。G 不能替代 fixed cubic 的反例，也不能否定专属 linear 或弱 observation 比较。本批 P 接续 N 的实际 law；LC 只接续原 allocation 的特定弱 binary channel。

## 3. 全部现有 unit 的只读位置

下表计数来自本批固定完整 tree，不含 `research/` 自身的保留叶。此表是研究地图，证明采用仍以逐项 source ledger 和独审范围为准。

| unit 路径尾部 | 非目录叶 | 此次接入范围及保留前沿 |
|---|---:|---|
| `critical-3d-ising-conformal-limit` | 327 | 旧场／OS／结构结果沿用此前完整 intake；没有新读全目录。 |
| `critical-3d-ising-conformal-limit-2` | 174 | 旧临界与动力学接口沿用既有来源；未改任何文件。 |
| `critical-3d-ising-conformal-limit-defect` | 661 | 旧 defect／不同 query-entropy 法则保持来源与不同实验的边界；本批没有新增全文审查。 |
| `…gpt-6-astra-pro`（3.3.1） | 1195 | 完整读 P26 报告、IP 主稿，以及总审稿 LF194–250 的 IP 部分；AN 仅报告与身份接入，不采用未读全证明。 |
| `…-3.3.2` | 966 | ENTRY LF1–80，含当前 batch78 与其明确的原 law／辅助 law／线性范围；没有冒称整份 1332 LF 导航或三份新证明全文已读。 |
| `…-3.3.3` | 1369 | ENTRY LF1–29、SP 与第93批完整报告；只作 frontier，不将 T3／FSR／FD／NDT／PAI／QPI／MPC 主稿列为本批已独审前提。 |
| `…-3.3.4` | 424 | 本 unit；所有旧叶受保护，P／LC 的完整冻结包和非作者 reviews 分别保存。 |
| `…-3.3.5` | 457 | 既有应力、Ward 与原 native 接口沿用先前读取范围，本批此阶段没有新增全文采用。 |
| `…-3.3.6` | 129 | 第10批报告全文；LD 全稿及 LC 新主稿、reviews 的实际作者／审查者读取逐项登记。LC 的同式上界必须归功。 |
| `…-3.3.7` | 90 | 第004批完整报告；原热浴 scale density、ordinary-FK concentration、pulse 与 force 是各自原实验，未改写为 NS 预算。 |
| `…-3.3.8` | 103 | 第04批完整报告；固定比例 defect 传播与联合尺度 Gaussian 分支未提供 H 的有界间隙或统一正幅度。 |
| `…-3.3.9` | 75 | 第04批完整报告；原双流的删除损失定位与 Lee–Yang／磁化接口，不把源占据小量倒用为剩余协方差损失小量。 |
| `…-3.3.10` | 112 | 第04批完整报告；同一无迹应力的接触已付，实际保留预测源、低能与 trace／SCT 仍分别开放。 |

多数后继报告先在 `2911734ca52016ba281a9bffcff7610f74f48825` 固定；P26 和 3.3.3 的两个完整报告另在 `90deb74b99565ced4f941b29e8a9e9c0ab797f87` 固定。完整字节身份及读取者在 [本批来源索引](batch23-source.json) 中。一个早期聚合输出截断了 3.3.3 的长 ENTRY，随后只对本次真正需要的 LF1–29 单独完整读取；未把该截断输出计作全导航审计。其余所列完整报告均按未截断分段或单独全文补齐。

## 4. 两个不能混合的 NS 选择律

同行 3.3.1 的 IP 使用原 completed NS 加独立原 target pair 的参考 P，将第一分离响应归一化为 \(Q_{\rm IP}=K/m\)。其密度为 \(\mathbf1_{E_{\rm sep}}r_s/(m b)\)，故该 Q 支持在分离事件上。IP 对相同 H 族，在扣除初始四标记信息后证明前缀 conditional entropy 至少为 \(\log(1/\delta)-C\)，并给 mark-equalized reference 的 TV 下界。根完整读取 IP1–IP27?，未将最后的待证一致上界 IP27? 列为已付。

本 unit N 的 Q 则是初始 \(\chi_4/c\)、实际 shifted first current、沿原 nominal policy 在分离 answer 揭示前停止的**完整概率 law**，同时包含正常结束部分；\(c=3-2\delta\)，\(Q(E_{\rm sep})=m/c\)。这一 construction 允许逐步计算未作未来事件条件化的真实 Bernoulli kernels，P 的 ordinary-loss 支付针对的正是它们。IP 和 N 都将必要成本定位到后期历史，但两个 Q 的归一化、支持和 conditional transition 不同。不得直接把 N 的非桥 KL 和写成 IP 条件选择后的 KL chain rule。

这是对两个完整文本及现有 review 的范围接入，不声称首次发明 conditional entropy 或从 IP 得到新的一致上界。ME 的先行 first-kill、四标记支配及 A 的归属纠正继续有效；旧 SL 和第21批原字节没有回写。

## 5. Logistic 接入确实改变了归属与筛查评价

LC 初始只采用 peer336 的 LD。后读第10批 LC 全稿后，确认双方的 \(0\le b_\theta\le\theta\sqrt A\) 全强度上界和 FKG odd-tail 证明完全重合。新增 [后冻结归属补记](../work/logistic-source-covariance-batch23/post-freeze-peer336-attribution.md) 将其保留为独立再推导，明确不认领为相对于该同行文本的新结果。单点 \(s_i^2\le\delta\) 也保持 LD 的既有来源。

本包“至多两个观测坐标”的任意强度结论允许源跨很多点；同行“至多两个源坐标”属于 dominant-source 定理，允许任意 bounded odd observation。这两种量词不能替换。同行实际长 path 的强 nonlinear-bit 反例没有否定固定弱 aligned statistic。

保存的 gate screen 有一次作者执行、没有独立重跑。所有 fixtures 的每个 connected component 至多六点，解析上早已有 \(A\le6\delta\)，因此 4890 个设计不可能越过 \(A>9\delta\)。零 gate-pass 是校准与失败路线记录，不是一般符号的新证据。部分行 \(A=0\) 只能作为 gate 数据，不能代入归一化 T；补记明确了这点。

## 6. 后续工作与发布约束

本批的自然对象是原 NS 上更大的已支付源扇区及可显式估计的剩余量，以及真实 weak observation 的已付子类。正在 scratch 中探索的改政策和 trace-free 比较，必须另有完整证明和审查后才能采用；不得把预测可行当作已发生的成果。

本批发布仍须再次读取当时的 main、完整 tree 与本 unit 旧叶，保留全部并发修改；只对所属路径构建 overlay，使用 expected head、force=false。实际成功和全部改变文件的完整正文回读另存收据。身份、链接和 tree 核对均不是数学 checker。
