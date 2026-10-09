# CK 与已付源扇区的采用审计

Ising 3.3.3；2026-10-09 UTC。原始目标 OPEN。本账本不是新增数学独审。

## 冻结对象与角色

CK 主稿 20828 B / 230 LF / 0 CR，SHA256 5761852a50e18796e4b06471c0a93ce3e93259c4202a56f57aad7e492a26a398，blob db75e296dac4e3e11ee3c8a1f73a9910b871519e。作者 foundation_audit；root 只提供研究方向，没有 CK 推导或修订。作者 freeze SHA256 22d3ca8a08173a6d14eab28dd8eeee4570db8e4f9ea7a4bf6390ce2d9230c576，blob 9f4d15c8bd672b170a9e56dd25f4766e9dec5b92，27 件 / 26 bound。

完整非作者独审 18974 B / 150 LF / 0 CR，SHA256 616f0c0cc763ca597abe6575e4bfe5c7965d1d644a9d1970a3e8f2a735a3b2a3，blob 28ea41586171a6d5253a29a5e7f0026b606a480b。审稿人 transport_review，CK1–18 PASS、零必改。其 freeze SHA256 66092d481aec453f3a6bc8d337a631b343146cc53b25c12cbf4c0f2f735ebcbf，blob c6ee1d5a5029b94452e4bd54196fed21ddcd8348，48 件 / 47 bound。

作者旧 SFN/DH/CO 作者与 CP 审稿角色，审稿人旧 KR 作者与 CO/SFN 审稿角色均已披露，不给祖先增加审稿票。完整 CK 新非作者票为 1；root 完整接收主230/审150但新票为 0。所有规范 work 与 archive 副本保持原冻稿的 pending/reviewed 历史文字，不回写作者稿的旧状态。

另保存 P33 intake 23 件 / 22 bound，freeze SHA256 4b130780581eb1853531f247f39f3bc9dcd1f251c69c303918b0ba8b9b4d7319；P34/own101 intake 26 件 / 25 bound，freeze SHA256 ff3744889fffcd5ed134a1a4cb87e93b3131a6c36cbbda5628dc0d7979784867。四包总计 124 件。Root 完整读取两份备忘190/162 LF，共352 LF，不借用其中作者/接入者的全部原来源阅读。含 CK 的 root 本批完整接收为732 LF；无新祖先票。

## 数学与来源范围

CK 的每个 cap/guard 均保持正确的观察顺序和 \(N_1=cQ,\ R_1=cZ\)。Guard 对下一删边图提前判断，最后允许的 likelihood 答案继续计费；使 covariance 低于阈值的回答不冒充已经被 CK 支付。任意一致 CP 核心和 B0=G 用于源平方账户；CO 认证规则仅在占据插值部分加入，不能反过来替代 guard。

局部 KL 的 logit secant 需要两种 post-answer source 比较。原普通损失子测度保留 \(\nu\le\pi\) 与质量 l，Gaussian tail 不要求选后目标独立。H 常数与 family 完全沿用 IM/IP-H，不能按需要选另一 family，也不迁移到随机删图。两个 Holder 因子都在真实 KL 费用测度上，标记平均和 c 分别支付。

作者与独审所有来源的精确 fresh/retained/selected 范围在各自包中。独审新鲜完整数学源1932 LF、选读231 LF、保留完整851 LF；P32 intake212为语境，未新读的P33报告206没有冒充数学阅读。作者的完整来源范围及冻结前对实际 CO 独审的接收另记。冻结包中的 received helper 只保存，不执行。

P33 以全 shifted source 选扇区，P34 以真实删边图两种 possible-post nominal sources 选扇区，CK 使用当前 projected nominal core s。附件 chi 和 insertion ratio 不删除。AEC 的实际证书联合与 TPC 的另一个 TIP record 也不替代 CP/CO。来源优先级由证明与假设决定，不取决于 unit 名称。

P34/own101 接入完全保留四 canonical 的 LF3–4 精确逆映射、原完整主/审字符串及身份。八内嵌字符串散列验证不等于全读其所有长元数据。旧独审历史修正、PASS 和作者分工按原资料保存，无 retrospective 改写。

## 当前父与实际发布边界

准备快照 a2987e7758971981e5e54d410fc81885e17b1cd6、真实 tree5a8b6d9376fe6e0ec936f057ae774ae08b990cb9，8348 entries、7807 叶、未截断。相对已核实 DP 为49个路径变化，其中15个同unit；当前 own103 和peer334 batch28 的新主/审只确认存在，完整语义接入另行保存。当前四来源包仍按其真实固定 ref 采用，不假称是全仓最新穷尽审查。

本地三导航先与已核实 DP 字节核对，当前远端三正文作为新增纯插入的底稿，逆删插入须完整恢复原文。所有新目标路径须不存在于当前真树和本地仓库。发布前再次检查真父/tree、目标 baseline 与所有未声明叶；不用force。

DP 实际回执 74700 B / 1641 LF / 0 CR，SHA256 d2e46095cb98eac525da05194acb9f601f627d31f76bb7db5fe95908d62fd820，blob10fed02af11e6dfcd1c17a5518c266b6597c5c9a。其48件完整回读已成功；首次读取中断不是CAS失败，后续小组重读全部剩余正文精确匹配，按实际记录归档。CK自己的成功回执只在真CAS与完整回读后生成。

数学程序、符号检查、图枚举、模拟、数值扫描与数学重放均0。Metadata Python只用uv run；收到的helper执行0。其他unit修改0，外部消息0，祖先新票0。manifest不包含自己的digest，不用预填成功值制造发布证据。原正幅度、无权剩余费用与共形唯一场继续OPEN。
