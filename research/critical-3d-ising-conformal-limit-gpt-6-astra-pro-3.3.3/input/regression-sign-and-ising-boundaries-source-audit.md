# RS / FM / P5 来源与采用审计

本文件只记录本批已发生的读取、冻结与准备，不预置远端写入成功。研究 unit Ising 3.3.3；原问题 OPEN。

## 冻结包

| 包 | 件数 | native freeze SHA256 |
|---|---:|---|
| RS author | 23 | 4d86f4f94cdccb71c06429b7aafa39d8267a18c7ac1622af379525474c8d2bf0 |
| RS complete review | 55 | 7e1f2097faea98dce8817d01da051b7cc18305a6305ece6e467df6b775a9363f |
| FM author | 16 | 6d4070d85534341b917105d1c4bc406a330743b3f43078e9b812874abc51f949 |
| FM complete review | 35 | 7a9f0ff67c114af8b43868ea820c98d121a080cd7bd176aeea810d9a7c026fdc |
| P5 author | 22 | 0b14d0de65f0ad79759c2d71179b804b3d2330b016b9546d2696e63564af24ad |
| P5 complete review | 49 | 60b3515c39fcd77b94a28372d246dfc3ce5e991863f7bf77063c80b80f42378e |
| IM author source | 24 | 668ddfbb8e8d9494035170cd096f8452352578e8507ff6726f29faa0c45a8b1c |
| Own LFR / QVL bounded intake | 52 | 0320b7bad68972812282826fb346dd3312848954c68080af9e5c9357c316ac2f |

八个原包276件均已本地完整核验；本批远端归档其中268件，另8份外部论文全文/PDF页面图像以external-primary-source-index.json记录原URL、版本及精确身份，不转载全文。每份原 native freeze 的真实字段保留；所有绑定对象、目录完整性、bytes、LF、CR、SHA256、Git blob 经 root 自写 metadata 核验。数学 helper 未执行。六规范文件是对应主稿及完整审稿原串，不加头尾导航或修改冻结时状态；采用状态由本报告给出。

## 完整采用与角色

| 候选 | 完整主稿 LF | 完整审稿 LF | 作者 → 完整非作者审者 |
|---|---:|---:|---|
| RS1–8 | 113 | 95 | new_unit_intake → foundation_audit |
| FM1–15 | 174 | 99 | root → transport_review |
| P5.1–18 | 201 | 84 | foundation_audit → new_unit_intake |

三个独立旧源准备分别先冻结，再收到候选；审稿覆盖全部正文及请求，三项 PASS、必改数学项零。root 完整数学主审766 LF、intake110 LF，共876 LF，root独审票零。root 是 FM 作者，RS/P5 仅方向与接入协调；祖先角色和原帮助/交流时间按各自真实账本保留。

IM 主文116 LF和原准备27 LF曾完整读，整篇没有本批新完整审票。FM/P5 用到的 Schur、低维条件均值与真实消元都在各自新稿中完整重述、由非作者全审。不给旧 IM 倒填 PASS，也不以既有审者身份新增祖先票。

## primary 和并发来源

FM root 实际 primary 选读：AOS1478 解析45–51、119–130、214–236、254–260、276–282，共56行；ADC 1912.07973v4 解析286–346，共61行。完整 retained tool response 身份和采用范围在 FM source-reading.json 中逐项记录。root没有声称全文阅读这些论文、取得原 PDF 字节或做 PDF 视觉检查。FM 独审者另有自身实际 Lebowitz PDF 页面视觉读取，与 root 范围不同，不相加或继承。

RS 作者16查询、9打开（含真实失败/iframe）、5find的范围及初始来源恢复披露按原包保留；root不将搜索结果当全文。RS 审查的新旧源1247 LF retained227按其完整账本区分，候选113另计。P5 的 Strecka 原 star-polygon 来源采用实际版本和自旋 convention，不作优先性判断；审稿者来源定位在旧准备冻结后才到达，不倒填为旧准备阅读。

Own LFR / QVL intake 固定632d3f605c360a20b414d7b67dc3151c57e766d4 / 真tree360e87d085e0b42a38bc40d5496a8d487b38c7d8，十二个实际 GET，八份 prose1153 LF全文，四个大JSON有限语义投影，八个内嵌冻结原件逐字提取。四个 canonical 的 inserted_exact/UTF-16 offset 可逆绑定不猜原串。接入者零新增审票，零新深层primary阅读。该包自身五次uv仅metadata；其一次patch组装失败和一次JS预执行语法失败照实保留。

当前报告只校准该冻结intake §5的历史RM费用：后来的LG已支付更强的 \(\lambda\ell_R\) 费用。冻结intake没有修改。LFR去对数及LI直接组合保留实际 \(B_{\rm abs}\)、signed方差、fixed-target限序与SQ假设，不新增审票。

## 实际非数学执行和事故

本批各候选与接入数学程序为零、收到的helper执行为零；自写uv metadata 不算数学测试。后续独立PP探索已有一次精确数学程序，与本批严格分开，后续如实归档。

FM冻结前：第一草稿JS普通字符串导致TeX控制字符/定界符损坏；整段context patch被拒且未修改，之后作者仅替换未冻结草稿为raw字符串，检查通过后才冻结。来源行marker首次正则不接受跨页@P4-5，写出前停止；实际行存在，随后修正marker并核实。原冻结主文和freeze始终不改；自写metadata实际一次成功回执在root保存，草稿中未来式执行说明没有冒作已执行事实。

本批新准备阶段：一次在scratch根读取AGENTS.md返回不存在，随后rg定位并实际读取ising-model/AGENTS.md；未读AGENTS2。一次猜测FM execution-ledger.json不存在，source-reading.json部分已正确返回，随后rg定位execution-ledger.md并实际读取。另一次猜测上一AR的聚合blob-results.json不存在，随后rg定位并实际读取blob-result-0.json。三次均只读、零远端和冻结对象写入。它们不是数学失败、来源不存在或完成阅读不存在文件的证据。

Root staging采用既有自写v2，实际一次成功，283个稳定文件=276冻结+6规范+上一实际回执；此时零导航/远端变更。随后在零blob创建时，从发布集移出8份原论文缓存、加入1份来源身份映射；原稳定准备记录不改，实际转换另存，最终计划284件。后续最终化、条件CAS、回读仅在实际发生后记入真实回执，不在此文件预置成功计数。

## 远端、范围与上一实际回执

本地最终化后、任何blob创建前，另一次fixed-ref GET实际显示TGT/SEP报告标题为第117批；root采用标题及范围第1–8 LF，不声称全文采用。此前由路径推定的batch116昵称已在root编辑材料校准，原文件路径、并发正文及276冻结对象未改。上传/回读I/O已支持实际二进制保真；随后确定这8份外部原论文缓存不入远端发布集，保留本地原冻结包及精确引用映射；没有借编码转载全文。

准备parent5347718fe0223d4e4d957537feedf033aec95495，真实tree9d40c95e61331d256243e56be24ac6e8e060ea99，2026-10-09 08:38:43 UTC，10614 leaves。相对AR成功版本，41 changed / 37 added / 0 removed，同unit15、peer3.3.7为26。metadata和名字观察不等于完整采用TGT/SEP新正文（实际报告编号117）或peer337证明。

上一AR实际回执177275B/3835LF/0CR，SHA256 77177814d4eb3a61b7e738177ad791d51d544872c605f01998d4bd4edbe67514，blob d5631e538ba1601e64638fc2300aaa7ae0d1c8b1。对应成功commit9f7235e8a95a757cba67f6eb201b43ddcd9e910a：113件113实际GET，全正文一致；两实际CAS，首个UNKNOWN、第二success，不推断首个错误原因。

本批只在本unit增加新路径和三个导航纯插入；每个未声明叶子的mode/type/blob保持原样。旧后台完全停止、没有未发布并发工作均未确认。发布前刷新真实parent和三导航baseline；non-force expected-SHA CAS后，对固定commit逐一实际GET并核bytes/LF/CR/SHA/blob与本地，才能生成本批完成回执。
