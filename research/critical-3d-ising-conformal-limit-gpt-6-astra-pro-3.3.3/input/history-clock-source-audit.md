# DH/THP/HC 采用与来源审计

Unit：Ising 3.3.3。2026-10-09 UTC。本文件记录真实采用、角色和装配边界，不增加独立数学审稿票。原始问题 OPEN。

## 原件、作者与完整审稿

DH 作者 foundation_audit，完整非作者审稿 new_unit_intake；THP 作者 transport_review，完整非作者审稿 foundation_audit；HC 作者 new_unit_intake，完整非作者审稿 root。三份完整审稿均 PASS、0 必改。Root 未提供 HC 新推导；root 的旧 FQP 作者、BQ 审稿及另一个 Gaussian 分支作者角色明确保留，不是 HC 作者。HC 作者的旧 DH 审稿不计为自己的 HC 非作者票。六包作者/审稿链和所有逐字节对象见 [manifest](history-clock-source-manifest.json)。

| 包 | 全部文件 / freeze 绑定数 | 规范正文 |
|---|---:|---|
| DH 作者 | 16 / 15 | reciprocal-source-potentials-and-history-cost.md |
| DH 审稿 | 20 / 19 | review-reciprocal-source-potentials-and-history-cost.md |
| THP 作者 | 11 / 10 | transverse-feasibility-and-history-obstruction.md |
| THP 审稿 | 18 / 17 | review-transverse-feasibility-and-history-obstruction.md |
| HC 作者 | 23 / 22 | core-source-and-clock-history-comparison.md |
| HC 审稿 | 33 / 32 | review-core-source-and-clock-history-comparison.md |

规范正文全部复制冻结原字节，无额外题头、导航段或公式改写。每个审稿包完整保留其作者包。重复副本不增加证明或审稿数。所有子包对象以 bytes/LF/CR/SHA256/Git blob 同时核验；相等关系不被当作语义阅读。

## Root 实际语义读取

DH 主稿 208 LF、DH 完整审稿 199 LF，THP 主稿 151 LF、完整审稿 190 LF，本次均完整阅读并重建采用接口；不因此给 DH/THP 第二份审稿票。HC 266 LF 的全文及 HC1–18 由 root 完整非作者审查。本次 HC source fresh 1958 LF，包括上述 DH/THP 四件、RB286/完整审稿230、P31 AC233/CR323/完整组合审稿138。此前完整的 SFN206/审稿117、LB241/审稿239、TV273/审稿196、GS240/审稿178 保留，共1690 LF。补读工具截断的部分不重复计数。

作者 ledger、review request、read scope 和 source manifest 完整阅读；P31 报告184 LF及 intake19 LF只被原样绑定，不在 root 本次全读范围。没有冒称新审完整 NS/SE/N22/KS/AD/IP/IH/UF/TK 祖先或新外部论文。原来源的已付结论按实际完整接口采用；各 unit 地位相同。

本批另完整读入固定 1234c931550c853691e306f335d25ef4360f3d4b 的同 unit PFT 输出报告和采用审计，具体 LF 与 blob 见 remote-observation。Root 不将 transport 在另一分支完成的 PFT 主稿288 LF和审稿219 LF阅读写成自己完成，也不以 PFT 报告当 HC 定理前提。PFT 作者文中的“root”是该并发会话角色，不是本接续对其作者贡献的新增主张。

## 精确采用边界

DH 保留全局源、初始 \(\alpha=W_0^2/V\)、桥 killing、原 Q 与共同被杀参考之间的区别；固定 N 的上界保留其指数和尺度成本。THP 的解析圈图只否定图上一致的逐点比较，不否定实际临界三维平均定理。HC 保留真实 core 的源平方、已付 RB 路由常数、末次 overshoot、实际可预测时钟和未付 \(\Xi/a\)；HC18 是精确剩余 tilt，不能当平均已支付。

P31 AC 及 CR 的时钟、proper N1、crossing response、不同停止相和 KL/core-tail 义务保持原来源。RB 已付附件 mismatch 不重新列为缺口；GS 的实际 core/source/time 余项不被删除。固定 R 的完整源与历史极限先完成，H/SQ/IP-H 各自保持原范围；不将 SQ 改为全部实尺度。

本批不采用正在审查的 target-core CP 或 Gaussian RH 候选为定理，不把已审 RG/BS 混进本历史费用包。先前 BP 和更早 SMC 等结果的前沿保持，局部或衰减费用界不是固定正 Binder 振幅。

## 并发、发布与真实回执

初始只读父提交为 1234c931550c853691e306f335d25ef4360f3d4b，真树 21388647015c1a4a3ca0147616c6c7c677d0d123，7395 个完整树条目、6961 个叶。与已验证 BP 真树相比，同 unit 的并发新增 PFT 正文、审稿、原串、source metadata、batch99 回执和既有通信归档均完整保留。Root 只在自己的 unit 新增明确文件，并对 ENTRY/README/status 作纯插入；其他 unit 无修改。

发布前重新取得 main→commit→真树，拒绝 truncated tree。对每个已存在目标校验实际父 blob；新目标必须不存在。三导航的新增片段必须可精确逆删回实际父正文，原同 unit 未发布本地改动不能被覆盖。远端若前进先重基装配，再用 expected_sha、force=false；不用强推。完整树核验覆盖全部未修改叶的 mode/type/SHA，随后在实际提交固定 ref 下逐个读回完整正文。

已发生的 BP 实际回执 163276 B / 3389 LF / 0 CR，SHA256 161a68ceac1400c667fe3b5e0999434fc6f299a3ceff87778530e87435b79c70，blob 40ef5b3677fc89c578a1cbef2d1128ac64915875，原字节安装到本包。它记录 123 件全部完整读回，不被改写为本批回执。本批自己的 commit/CAS/回读结果只有实际完成后才单独生成。未发送 Forum、邮件或其他外部消息；既有归档内容不授予本接续额外通信动作。

## 执行

本批新的数学程序、有限枚举、符号运算、数值扫描、模拟及测试重放均为0。原 SFN 包中的历史执行证据保留，但没有重新运行。元数据脚本仅做复制、正文解码、manifest、路径/链接/身份核验和发布证据，所有 Python 通过 uv run。

HC 审稿冻结前的一个错文件名只读尝试与一次 JavaScript 反引号语法失败如实记在其 ledger；都未写作者文件、未执行数学或远端 mutation。发布准备的实际失败和修复若有，将进入最终真实回执，不能预称没有发生。
