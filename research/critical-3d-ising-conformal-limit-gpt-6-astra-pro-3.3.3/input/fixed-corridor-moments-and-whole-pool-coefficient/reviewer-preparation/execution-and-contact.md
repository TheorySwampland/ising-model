# CMU old-source preparation：实际接触、执行与恢复

Actor `/root/source_response_route`。只写本次新 `cmu-review-preparation/`，其他对象只读。此账属于 FEP 正式冻结交付之后的新阶段，不回填 FEP 或任一旧审稿包。

## 1. 顺序

1. Root 先要求自然完成 FEP，再做 CMU 的纯旧来源准备；当时只提供旧 locator 的路径／身份，不给 CMU 新公式。
2. FEP 于 `2026-10-12T14:38:26.802849+00:00` 冻结：57 bound、13 resident 含 freeze，SHA256 `5a265fbc88ceeb5200ae3d7eff412c4a8dc1ea898d0d7f1e73bffd6ab298ff81`。完成正式 root 交付后才开始本阶段。
3. 新目录不存在检查 `14:39:41.887862+00:00`，建立 `14:39:41.887978+00:00`，真实 opening 记录返回 `42093e`。这两个时间是实际 metadata 取得，不是回忆重建的消息墙钟。
4. 纯旧 locator 的 exact copy 已核身份；完整 593 LF 分三段实际读入：`79e2ab`、`614916`、`b53731`。只打开该单文件及其明确旧对象，没有列出或打开 CMU 新目录其他文件。
5. 现场自写 `receive_old_source_metadata.py` 于 `14:42:35.376759+00:00` 取得 30 个原源、5 个 authority 和 4 个新源副本，69 checks / 0 differences，返回 `d716ca`。字节取得本身不记为全文阅读。
6. BCO main 全 328 LF 实读 `babb90`、`f8f385`；review 全 163 LF 实读 `7b4cda`。QSR main 全 258 LF 实读 `468ccd`；review 全 142 LF 实读 `04c232`。四件合计 891 LF，正文读取没有显示裁剪。
7. 从本人 ACW、FNC review、FNC preparation、FEP source scope 定位并完整理解当前需要的 26 条旧记录。旧正文数学范围只按自己的既有完整读域复用；不会因他人的 metadata 说 “read” 而新增本人的读域。
8. LH／IRM main 与 review 各 1–32 LF 当前定向重读，返回 `9afb2f`；MPC 两件各 1–32 返回 `07cb8e`；RPF 两件各 1–24 返回 `95a3f9`。这 240 LF 是旧完整数学对象的当前重读。
9. 原题面 18 LF 与根 AGENTS 30 LF 又完整读回 `7e98a7`。没有读取 AGENTS2 或 Forum。
10. `build_preparation_metadata.py` 首次执行成功，于 `14:53:57.697794+00:00` 写 source scope、26 条精确投影及 127 项检查记录，0 differences；返回 `e5cced`。70 件 external 只按实际路径去重，未复制祖先包。

各正文首次打开的独立墙钟没有另外仪器化，不从消息次序捏造精确秒数；工具返回和真实已保存 metadata 时间明确区分。最终 readback / freeze 只在实际完成后另记。

## 2. 两次显示裁剪及恢复

**D1，个人旧记录的合并显示。** `ce7e78` 将 13 条 ACW 记录及后续 schema 放入过长输出，命令正常 exit 0，但输出约 10471 tokens 被 10000-token 门限裁剪，外层约 10483 的提示也实际出现。没有用该截断返回声称完整读到全部字段。随后 0/1/2/3 条完整返回 `c3ca16`，6/7/8/9 条完整返回 `633453`，10/11/12/13/14 条完整返回 `76e636`，三次均完整。需要的 13 条记录全部补回。

**D2，过宽旧目录导航。** `7825ac` 的 `rg --files` 对五个本人旧／当前目录返回 487 行路径清单，原 11776 tokens 在 6500-token 输出预算下裁剪；exit 0。它只是导航，没有读取所列数学正文。随后只对当前 CMU 目录重发完整 8 路径清单 `b9eefd`，并直接读取必要 schema / MPC 两条全文记录 `283ba0`、全部 source 路径与 FEP schema `678bf5`。不声称补读无关的 487 行总清单，也不以被裁的路径清单取得数学阅读资格。

此后 FEP 五条旧源记录完整返回 `688337`；精确实际 source／authority／opening schema 返回 `eff053`；五个旧 authority 成员键返回 `a9d83d`。所有采用的非重复语义字段已恢复。D1 与 D2 是两个当前显示事件，不转嫁给 root 或任何旧作者／审者。

## 3. 脚本与失败范围

本目录的 Python 都是本人现场写的 UTF-8 文本、JSON、路径、文件集和 hash metadata。没有执行、import、source 或改编收到的 helper；未用 Python 做数学运算验证、数值枚举、模拟、CAS 或证明检查。旧 package 中出现的 helper 名称仅是身份导航，未执行。

构建脚本首次执行前，我核实初始 schema，改正 `handed_authority` 是路径、opening 的字段名为 `authorized_locator_original_path` 两处静态访问。它们没有触发运行失败，没有候选数学改变，也未修改旧对象。首次执行 `e5cced` 正常完成。

准备正文第一次全文读回发现若干 LaTeX 行内界符被字符串转义写成普通括号；在当前未冻准备内以明确字面替换改成 Markdown 数学界符，公式内容未改，随后完整读回。它是本准备的排版更正，不是收到候选的修补或数学程序。

本阶段实际命令非零退出 **0**；数学程序 **0**；收到 helper 执行／import／source／改编 **0**；远端／primary GET **0**；远端写 **0**；旧对象写 **0**。本人 metadata 总命令次数没有从不完整回忆重造计数，实际各次以工具轨迹和上述保存文件为准。

## 4. 角色与不接触范围

CMU sole new author 是 main_frontier_audit。我是候选前旧来源准备读者，此时没有 CMU 新证明贡献或审查票。只知道宽主题，不称零主题接触。FEP 的个人 source record 只供旧阅读身份；FEP 新证明不进入本次旧数学前提。

SSG 与 PPD 中本人已有的完整非作者审稿角色保留各一张旧票；MPC／RPF／WPV 的 review 不是我写的。locator 的 “own-review” 指 main_frontier 的旧文件名，不赋予我作者身份。历史 peer334 的 `/root`／`explore_activation`／`explore_occupation` 以及历史 LH／IRM roles 也不因字符串相近而继承。

RPF 形成期与本人早期准备 pending 状态，及后来正式全审／接受，均保持原时序。BCO、QSR 作者稿中的 pending 头部不被旧 review 的后来 PASS 改写。根端既有发布状态消息不是本人的 GET 或新审查。

CMU 新 main／formula／formation／roles／request／freeze 尚未接触；不打开它们。没有读取未经本轮正式授权的其他新候选目录。OV／RG 等历史间接接触不会伪装成零既往话题，但本阶段没有从这些新正文引入数学前提。

本次准备完成后先冻结交 root 实际接收，再等待正式全候选交接。后续审查必须另起新目录，不以本准备或任何祖先票预定 verdict。原题 **OPEN**。

最终 source 字段读回期间，root 另通知 CMU 作者候选已冻、根端正在接收；这是顺序协调，未交 CMU 新候选或结论。我回复只确认旧准备的实际范围，不把该消息计为候选接触、作者采用或审查票。

## 5. 最终读回写入前的一次编排语法错误

写 `final-readback.md` 的第一次 functions 调用把 Markdown 反引号放入 JavaScript 模板字符串，工具在解析时返回 `SyntaxError: missing ) after argument list`，尚未调用 apply_patch 或 shell，未生成该文件或修改其他文件。此为当前编排解析失败 1，另计于命令非零退出 0；不是数学程序或候选修补。随后改用普通字符串的 patch 继续。为保留真实顺序，15:01:31 的既有核验原字节移名为 `pre-readback-verification.json`，最终 scope／execution 补记这一事件后重新做 final verification；旧 frozen 对象均不动。
