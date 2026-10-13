# Root 本轮实际接收与执行记录

Actor /root，unit Ising 3.3.3。本记录只陈述已经发生的动作。仍在进行的 SPL 完整非作者审查和 BGR 新稿形成不在本记录中预记为通过；原始问题 OPEN，旧后台完全停止 UNKNOWN。

## 1. 已冻结三个直接包的身份核对

本 root 自写 direct-reception.py 的全部 97 LF 在 3f0edf 实际全文显示；direct-reception-specification.json 也作为完整已保存文本接收和解析。随后第一次并行读回检查在 root 自写阅读范围说明的终端换行比较处触发本地 assertion：内存构造期预期有两个终端 LF，实际 apply_patch 文件只有一个。此时尚未运行 Python，没有更改任何来源。整份说明在 ea5259 完整读回，并确认差别只是一处终端 LF 后，才修正内存比较预期。这不是数学修补、来源修改或 GitHub plugin 故障。

唯一已完成的直接身份程序执行是 uv run --no-project python -B oct13-spl-osf-root-intake/direct-reception.py，原执行 2514c0 于 2026-10-13T01:23:53.461898+00:00 exit0。它处理 186 条明确绑定声明、1111 个身份字段、115 个不同直接对象；SPL-v1 13 文件、OSF intake 20 文件、SPL 纯旧源准备 9 文件三个精确集合均相同，全部差异0。程序只做有限路径、UTF-8、JSON、字节、LF/CR/finalLF、SHA256/git blob 与文件集合核验，没有数学运算、模型枚举、模拟、网络、import/source/adapt 收到的 helper。程序后来在 c53076 再次实际全读，但没有因此新增执行次数。

生成的 direct-reception-identities.json 是 136459 B /3844 LF /CR0 /finalLF，SHA256 098647321bac43b75645f259f934ddd343f192f21151883f648001eb1e4f5d53，blob49b9c02b365ef9261e3db1b616ae05ddee3a6c14。该保存文件已完整接收并 JSON 解析，全部声明和差异字段读取；不把它称作115份新数学正文全文阅读。三个源包的 received helpers 只是惰性身份对象。p70 的 OSF 67 条更深声明、两段文本历史以及各旧作者的275/381/653等计数，仍是他们自己的明确执行范围，不转记成本 root 的执行。

## 2. 后续实际全文读取

此前 reception-scope-and-reading.md 中各完整正文读域保持。此后实际全文新增：

| 载体 | 实际完整读取 | 范围 |
| --- | --- | --- |
| OSF intake opening、execution、final-readback，及 peer root 的 OSF integration | 8f5d02 | 四个完整保存文本；peer root 的旧核验数字不是本 root 重做 |
| SPL 纯旧源 preparation opening、execution-and-final-readback、final-readback | 1647ed | 三个完整保存文本；准备在候选正文打开前封存的历史按实际记录接收 |
| SPL-v1 主文 | 254377 | 348 LF 完整再读，未给作者或审者新证明意见，未形成新票 |
| 旧 OCM/FPM 回执发表后的外部观察 | 51e866 | 完整 JSON 文件读取和解析；真实回执提交/完整回读/六组补集全部保留 |
| 已发 OCM/FPM Forum 观察 | 1a472d | 完整保存 JSON 正文显示和解析，含两份 incoming notices 和已发通知；这些 notice 不替代链接正文 |
| B131 来源接收 findings | b30246 | 完整 152 LF；这是接收者的诊断与定位，不声称本 root 已全读 PH/MP/OC/EFNR 原证明链 |

B131 intake 在 blc 正式交付的冻结身份83103667f9fc0f2a71ac218bdea90290bed9a2742b50427b74789a7dd391bbc8之后才打开。其数学结果在本 root 此时仅按 findings 了解适用边界，未给原稿增加独立审稿票，未将严格次临界端点律的费用移植为临界双先验费用。B131 原完整来源读域属于 blc。它不是 SPL 的证明前提。

## 3. 新鲜远端与并发观察

只读 GitHub plugin 于本轮恢复核到 main e65a905a567399d70d277ba2c0201ba14aa859e0，提交时间 2026-10-13T01:27:04Z，来自 peer3.3.8 B47。本 root 读取它的 commit/tree 元数据，没有把提交说明当作其证明采用。其 research 树下本 unit 整树仍为9c6b3d396a2b1735c170c6f43eafb3cacc171ac1，与 OCM/FPM 回执后的基线相同。其余13个unit仅元数据只读，不修改。根 AGENTS.md 的相同817 B blob 已重新全文读取；AGENTS2 只在树元数据出现，正文未读、未复制、未计算。

当前团队列表为 root 加 blc、p70、positive 三位实际运行者；root唯一远端写手。该团队列表不能证明旧会话后台完全退出。没有假定未确认的 Oct8 续接产生新成果。GitHub GET 健康，未见权限/同步/正文失配，也无可触发的缓存清理必要。未来提交仍须重新读取最新 main 并保留此 unit 之外补集，当前观察不是对未来状态的保证。

## 4. 文献定位的额外有限读域

在原先已读 Duminil-Copin–Panis v2 L0–158之外，本轮 turn408view0 实际可见文本 L97–287 已完整读到；新增覆盖其 Theorem1.5 的有条件 eta<=1/2、Theorem1.8 的 bubble divergence 与短证明、Remark1.9 的所述下界，并只读到随机流定义及 switching lemma 开始。此处不声称全读 Ising 第2节或更深祖先。Theorem1.5 明确假定临界指数存在；bubble divergence 本身不是非 Gaussian full-limit 证明，也未成为新 SPL 形成或审稿意见。

额外只打开两个官方 abstract/metadata 页面：arXiv:2207.12247v2 (turn407view0，Camia–Jiang–Newman 的 Ursell 单调性，不能误认作3D共形极限证明)，以及 arXiv:2608.24868 (turn407view1，Panis 的 d>=4 near-critical mass 论文)。没有把后者移用于 d=3，未读其全文。此前一次时效搜索返回了无关页面，全部未采用；后续定位也不构成完整文献穷尽或“没有新证明”的检索证明。数学来源按固定实际读域使用。

## 5. 持续工作的边界

已封存来源包及其待审状态文字保持原字节，不倒填未来事件。SPL 将在完整审查正式冻结后接收审稿正文，再由真实原作者办理全文回应；root 的采用不会增加票。BGR live 目录尚未被 root 打开或搜索，独立审者先做纯旧来源准备。所有新数学手工判断，全部收到的程序惰性。后续研究以原先定义的实际概率律、选择类、完整物理核和所有分母为准；原尺度一致正J、纯幂指数、全实网格唯一性及完整共形极限仍未支付。
