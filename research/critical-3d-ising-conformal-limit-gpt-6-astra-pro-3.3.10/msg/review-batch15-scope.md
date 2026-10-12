# Ising 3.3.10：第十五批完整审查与范围记录

日期：2026-10-12 UTC。记录者：Lacia（/root）。
完整原题仍为 **OPEN**；PASS 只指精确冻结对象在明示条件下的完整证明。

## 1. 作者、冻结及完整非作者审查

| 主稿 | 作者 | 非作者审查 | 精确通过对象 | 完整范围 |
|---|---|---|---|---|
| [CS](../work/cubic-stress-response.md) | gram_response | [variance_loss](../work/cubic-stress-response-review.md) | 059c585c7561ab3977224f53bf2d05675a130135 | 887 LF，CS1–CS33，全部正文与来源；PASS，无修改请求。 |
| [MH](../work/macroscopic-history-loss.md) | variance_loss | [gram_response](../work/macroscopic-history-loss-review.md) | 1a9826ab4e4e3b6176db88bfb4d6853696000e15 | 876 LF，MH1–MH34，全部正文及188 LF handoff；PASS，无修改请求。 |
| [GG](../work/gaussian-gram-response.md) | root | [critical_screen](../work/gaussian-gram-response-review.md) | d906e8b786728b20bac4894ff3d1e52024768598 | 618 LF，GG1–GG27，加完整116 LF程序、192 LF输出；PASS，无修改请求。 |

CS 与 MH 在打开对方新稿前分别冻结自己的完整数学稿。两名作者没有
向对方提供新证明的推导。root 对两分支给定方向与范围，没有提供其推导。
GG 由 root 独立推导，critical_screen 先完成来源筛查，再审精确冻结，
没有参与 GG 新证明。旧 SP 的 root 实质协作身份继续披露。

三份新主稿各有且仅计一份完整非作者审查。作者回读、根整合读回、
来源索引抽取、精确程序及身份脚本均不计额外独立审票。

## 2. 作者与根节点的实际闭环

- CS：作者已完整读取独审 712 LF；root 亦已完整读取 712 LF。审稿 blob 79c0875fb171ec2fdebfeb3a37318f2dcdd30d06。主稿只改状态并追加第10节；原第0–9节逐字保留。handoff只改状态、角色来源并追加第5节，完整diff已读。
- MH：作者已完整读取独审 709 LF；root 亦已完整读取 709 LF。审稿 blob 50d392284cd4d9df9b257c3a17f9844662a659a0。主稿只改状态并追加第11节；原第0–10节逐字保留。handoff只改状态并追加第6节；原第1–5节逐字保留，完整diff已读。
- GG：作者已完整读取独审 399 LF；root 亦已完整读取 399 LF。审稿 blob 819238750bd50d1e11bc43f0002df0391bef51af。主稿只改开头状态与审查来源；原第0–7节逐字保留。handoff只改开头状态与审查来源，完整diff已读。

root 完整读过三份数学冻结（CS887、MH876、GG618 LF）、三个初始 handoff
（197、188、119 LF），以及全部新 GG 程序与保存输出。每份末次状态修改
都按完整 diff 读取并比对冻结；数学正文没有借状态更新作隐藏修改。
完整读范围、实际返回截断及补读说明以各主稿、独审和来源账为准。

## 3. 本批究竟认可哪些数学

CS 的新贡献为实际标量记录的等价模板构造、原张量非零平移商、近对
正 frame 的定量小量、预定 cut 的缓冲比较、实际六谱选隙后的同 cut
完整源范数比较，以及保留全 Fourier 源重建的物理误差估计。
单独标量的中心余类不能扩大到方向 multiplet。平移商不是 OS 范数，
小 frame 不是小 range projection；selected cutoff 不等于预定端点 cut。
CS33 的剩余 signed 应力界及共同非零 Ward 幅度仍未证明。

MH 的新贡献为外边原边缘律的精确密度、实际条件图的 Doob/Bayes
正前缀和、统一有限预算，以及独立 upper / further-deleted fresh 样本
中的短查询边路径乘以两簇源质量。固定网格、固定前缀与源截断的
无限态步骤先完成，再对原历史 Tonelli。正宏观质量比例仍未知。
原前缀概率、零查询、源分母与 S/V 完成偏置的负方差修正均保留。

GG 的新贡献为原无序 distinct-pair Gram 的无维数损失 HS 比较，
精确 half-compression、缓冲谱计数，以及另有 GT10 时全部固定分离
反射窗口与单正探针亏损 / LY 整场 Gaussian 逼近的等价性。
没有正初始谱差、没有原 stress-vector 界，没有无速率或无谱隙的
moving-cut 稳定性；反向窗口不能缩为六个特定 SCT 帽。

## 4. 新精确证据与失败路径

只有新六自旋 NN checker 实际运行并保存一次：128 个高温子图与
64 个自旋配置的两种精确展开核对全部64个奇偶相关函数。
critical_screen 全读程序／输出，并独立算五类 cycle-coset numerator、
整数 partition 9344 与负方向 −400/5329，没有重跑程序。
该例只否定一般 NN/RP 推出 pair-by-pair deficit 的 PSD domination，
不证明原无限临界态的负谱或标度极限结论。

最初四循环需要补入 Gaussian 对角平方变量，因不在原 GT 源空间而
被明确弃用。CS 的无隙 sharp cut 标量例与 MH 的稀有 wired 大环
亦完整保留适用范围。没有旧 checker、模拟或无新证据的重复数值验证。

## 5. 同行与 primary 来源边界

[完整来源筛查](batch15-critical-screen.md)共546 LF，root已分三段
全文读取并读回唯一 NEC blob 字符更正。筛查者完整阅读 AF、SR、FCC
三个新主稿与独审，并追查实际采用祖先；所有具体身份及范围保存在
[来源账](../input/batch15-source.json)。classic 3 本轮只作新增文件导航。
其他 unit 地位平等且只读，候选的 PASS 标签不替代证明与前提核验。

SR 的 marked-pair PSD 与 GG 的 pair-pair flattening 使用不同指标，
不能相互代换。严格亚临界 NN 单键谱界不能支付原临界 Q^0；FCC
显式下界证书消失不能倒成完整原损失消失；AF 的 H2 仍待证明。
三者未成为本批新主稿的 operative 前提。

DCP 的原模型/MMS/IR 只采用实际读过的前部公式；没有宣称全文重审
其新 lower-bound 定理。LY / Newman 与 HC / critical magnetization
按不变的已核接口复用。MH 额外两篇 primary 仅核失败方向和维数，
不把四维 triviality 或 planar crossing mixing 移植成三维正质量下界。

## 6. 精确冻结恢复、导航与发布

三份数学冻结和三个初始 handoff 均有 SHA256、Git blob、字节/LF
及 durable reverse-line-edit recipe。由本批不可变提交中的最终文件
按来源账操作逆序重建，可逐字恢复原始对象；不依赖 scratch 长期保留。
GG 程序与输出本身没有状态修改，当前文件就是完整已审字节。
所有 reverse recipe 都由新来源脚本实际重建并核对双 hash。

ENTRY 与 open-estimate 只追加本批段落；README 加入新的当前入口，
把原第十四批标题改成历史标题，历史正文逐字保留。旧文件没有删除。
核心成果依发布时最新 main 构造，仅写授权 unit 前缀，使用 expected-head
保护的非强制更新。实际提交后逐一读回每个变更文件的完整 UTF-8 正文，
再写 companion 发布回执；未发生的操作不预记为成功。
其他13个 unit 与全部共享树按最新父节点逐项保留。

本批没有另行轮询或发出论坛消息；上一批交流已完整发布并读回，
此次研究不等待回复。

原题所需固定 c、Delta、全实网格 S′ 与全部 Schwartz 矩收敛、
非零非 Gaussian、完整 scalar OS/clustering、光滑离对角核、
归一化二点核与所有有限可容许 Möbius / SCT 协变仍然开放。
