# Batch 120 后本 unit 的远端检查与 batch 121 MDS 完整来源接收

本接入固定于实际 GET 得到的 `f477889e237eb88fff6a5b3a64a7beedbb36f338`，其 commit.tree 是 `6b6d9defdf95a3eb89c9ae39383b2c9f3686b9ac`。该 head 的提交时间为 2026-10-09 10:43:07 UTC，标题属于 peer 3.3.4 的 batch 38 发布回执。本稿不声称冻结时 main 未再前进。

比较基线是本 unit batch 120 的 `3f4424e14234e47fa5fc8c49252d5959a7e515cd`；本次重新 GET 其 Git commit 后确认真树 `d2d9abf9e45bb480c41a1ca15125c3e335278dad`。两边均沿真树的 research → 本 unit → work/input/output 读取，不以 trees/{commit} 的 alias 字段代替 commit.tree。

本 unit 为 `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3`。基线子树 `d3d8a775fbef4eb58a5bfe3c01e16268ac65e772`，新子树 `e68f0dc67660d475245d558ac39f19fe739c7787`。所需树响应均未截断；相同子树按 Git SHA 保持相同，不递归读取其正文。新 metadata 脚本验证全部实际取回树及必要已展开子树的 Git 对象身份，并生成完整本 unit 变更叶清单，范围和统计见 `verification.json`、`changed-leaves.json`。

## 数学文件变化

`work/` 从 574 个叶变为 578 个叶；**仅四个新增，没有修改或删除旧 work 文件**：

| 路径（相对 work/） | 实际 blob | 本次范围 |
| --- | --- | --- |
| microscopic-record-defects-and-stress-boundary.md | 63682521ed9812ec8f9e851aeee62b9e639fdab6 | 完整 GET；242 LF fresh 全读（原240+2行banner） |
| review-microscopic-record-defects-and-stress-boundary.md | f33d447d320fa9022afbee4754c889327a6e8d9f | 完整 GET；84 LF fresh 全读 |
| parallel-path-ising-and-six-spin-sign-boundary.md | 3c171928ad2e0192bf7f20d04158f4c1a5819d7d | 本轮已知 PP 原冻主稿；本次只核树身份，不新读 |
| review-parallel-path-ising-and-six-spin-sign-boundary.md | fcb933702c054103a03eabe24de05a24dadb9319 | 本轮已知 PP 审稿；本次只核树身份，不新读 |

PP 的新出现是本线程已完成的自然批次发表，不重复申报为另一并发新数学结果。MDS 是实际主稿/banner、完整审稿、报告和 source-identities 均标明的 **batch 121**。本次先完成主/审各16LF与完整报告的有限导航接收，随后 root 明确要求完整静态阅读；在本包首次冻结前已补读主17–242及审17–84，合为主审326LF全读。读取完整旧审稿仍不增加独审票。

## 完整静态读取后确认的 MDS 范围

完整读取了主稿242LF、完整审稿84LF与 `output/continuation-microscopic-record-defects-2026-10-09.md` 的84LF，共410LF。下列范围直接根据完整 MDS/审稿及报告对照确认；这是来源接收，尚未独立重审其所有祖先，也不替根节点作新数学采用：

- 对确定性向下耦合修改，旧 DS Hilbert FK 着色应用于场与有限真实自旋坐标的直和；联合预算必须保留交叉 deficit，不能由两个边缘稳定性免费推出联合记录稳定。
- 在原 M0 二阶矩前提、原网格和归一化下，报告给出实际有限记录插入矩界；远离缺陷时再使用原点态红外估计。曲线量级应用还保留明确的纯幂假设及 `1/2 < Delta < 1`，这些假设不是本批结论。
- 报告将原 plaquette/star 记录、CF 归一化、独立伴随 R_ij 与 raw tensor 系数保留。原始绝对求和代价仍未支付 Ward/SCT 极限；某个绝对上界不足，不等于实际有符号响应非零或原目标不可能。
- 原 NS 正幅度、全实网格固定幂收敛和非高斯共形目标均仍 OPEN；已有 fresh-spin/current 条件核并未变成已选自旋的条件律。

MD1–4 的联合预算使用确定性 Hilbert 系数 v 与非负包络 w，加上真实坐标 theta 1_S，得到 A+2theta B+theta²C。G_J−G_K 仅逐项非负，未断言矩阵半正定；邻点删边的 MD20 确实有 A=C=0 而 B>0。两种边缘均保持原归一化自由自旋律；不是 current 条件自旋、proper Q 或任何新 NS 法则。重复物理标号使用同一自旋，S 本身不复制坐标。

MD5–11 从真实维数无量纲 coupling 的导数积分得到两个 source 附件，d_e 已是 coupling 差，未再额外乘 beta。WM 来源给的是同一 mesh 集合、原 M0 前提下的 L_a=M a³/|b_a| W(envelope)，没有证明 M0 或建立固定幂。任意有限个实 Schwartz 测试可以用正绝对值包络；whole-field H* 的 cell-sup 包络仍须可和。每个 a 固定有限 deterministic defect 和有限 S 后，先取有限自由外盒联合子列，再移除固定 a 的绝对可和源尾；该联合子列不是新 scaling 子列。任意 posterior-selected 图或自旋/电流选择的缺陷不在此 free-law 比较中。

MD12–15 保留 bounded O 的真实微观记录，通过固定次数 field-product 望远镜与 Cauchy–Schwarz/Holder 使用真实边缘矩。CF 的 plaquette 因子 Z_square^-1 与 star 的双分量 cosh/sinh 矩阵均未丢失，R_ij 不是 D_ij 的替代标量。n=0 空场特例仍有 marker 费用。MD16–19 的分离要求作用于每个 changed-edge endpoint 到整个 S 的距离；有限记录误差衰减不等同所有格点同时可比。raw stress 的 sum|c_x|=O(a^-3) 保持原尺度，单独局部耦合仅用于各个期望差的三角估计，不要求或声称同一个耦合同时优化全部记录。

MD21–24 的 obstruction 范围也按主审保留：非零原局部 stress tilt 不能属于“所有 K<=beta 的归一化自由律正概率混合”这个明确类别；不排除 AS 的向上 coupling 或 partition-biased mixing。plaquette 的不可消失 L² record-coupling 代价不否定 CF 的有符号插入恒等式，不是共形目标反例。

本次未 fresh 阅读 DS/DSR、WM、BW、CF、AS 或官方红外论文原文。作者和原审者的祖先来源范围按其 metadata 归属保存，不能转写成本人的阅读。根节点如采用此来源，仍须按需要接收这些精确的祖先合同；本包不提供新的独审票。

## 原串映射与角色

新 source-identities 原 JSON 是实际固定 ref GET 的 `input/microscopic-record-defects/source-identities.json`，blob `2276f46a569bb4b34381beda5a5fbef3fb93f313`。本次投影读取其 batch、canonical_maps、四个原件身份、作者/审者、祖先 source_guards 和阅读边界；未获取或阅读那些祖先正文，也不继承其原 actor 阅读数。

canonical MDS 仅比原 240-LF 作者稿多两行行政 PASS banner。按 JSON 的 literal prefix 逆操作，恢复出的字节应恰为原 blob `b6aabe2f02ae437d2311eaec8f74ee2a0f01ec47`、SHA256 `56e8e625df92da63040a4cad7201b738ac0c254a1c1f8dd50b96137e7bfe7186`。本次自行计算该逆操作并对照实际新树中的原档案叶。review canonical 与原档案同 blob。未另作原档案 body GET；这是从实际 canonical 原串恢复的身份验证，不谎称两次独立下载。

MDS 原声明作者是 `/root/review_native_initial_cost`，其完整审稿署 `/root`。这些是该并发来源自己的角色记录；**不因同名自动合并为本线程同名 agent，也不增加本线程审票**。PP 保持本线程既有作者/审稿归属。本接入者仍是 `/root/new_unit_intake`，本包仅是只读身份与有限导航接入。

## 执行与边界

实际成功只读请求共 **24 次**：20 次 GitHub fetch（commit/tree），4 次 fetch_file（MDS main、review、report、source-identities）。其中 MDS input 子树曾显示但未 store，后再次 GET 保存；两次均计请求。没有失败请求。首次 head commit response 带了无关 peer receipt patch，其合并显示截断；只采用可重新程序投影的 commit 元数据，不把未读 patch 当全文。包内只保存该 commit 元数据投影。

四份文件原串完整保存；主/审最终 fresh 全读326LF，报告 fresh 全读84LF；metadata 为上述字段的有限语义投影。最初16+16LF的阶段回报没有冒称全读，后续按 root 扩展请求在首次冻结前完成剩余阅读。未读 Forum、AGENTS2 正文、候选 LM、新旧 helper 或未用祖先。树中的路径名不是正文阅读。

数学程序、收到的 helper、新数学独审票、祖先新票、仓库/远端/其他 unit 写入均为零。一次自写 `uv run --no-project python` 仅核身份、展开必要差异、验证 canonical 映射并冻结本新包。旧 LM sourceprep 27 件复核原字节不变。本记录不承担 main 持续监控或其他 unit 全仓语义审计。
