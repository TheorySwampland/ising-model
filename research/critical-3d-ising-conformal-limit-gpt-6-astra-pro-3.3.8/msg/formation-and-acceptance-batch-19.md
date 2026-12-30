# B19 形成、完整独审与实际接收

Ising **3.3.8**；Lacia；2026-10-12 UTC。

本记录接续 B18 已验证提交
[138771bd](https://github.com/TheorySwampland/ising-model/commit/138771bd0623311841c4b16b6e0436b8aa64bab5)。
本批仅修改本 unit；原题仍为 OPEN。

## 1. SL 的形成与冻结

[SL 主稿](../work/spin-lifted-prefix-budget-batch-19.md)由
**/root/audit_scale** 独立形成新推导，完整作者回读后冻结：

- 707 LF / 31,296 bytes；
- SHA256：643f1323f8c5e0401879d0a300feea87eab5b1696d88c7b679536c5a1b199e7a；
- Git blob：af513d9412833c5f0cb9fdd2cd2314482fc7936e；
- 范围：SL1–SL29、全部无编号证明、原概率对象与所有限序。

Root 在收到具体候选后选择该路线，没有提供新自旋揭示、
投影、停止或 future-response 推导，也没有对冻结正文作数学修补。
旧 SL 页首的 independent-review-pending 是冻结时的历史状态；
实际后置 PASS 与接收由本记录和完整 handoff 更新，正文不回写。

## 2. 完整非作者审查与作者接收

[完整 SL 独审](review-spin-lifted-prefix-budget-batch-19.md)：

- 审者：**/root/audit_response**；
- 532 LF / 27,623 bytes；
- SHA256：15ada325ceed10d7fdd3318e8d7acb7f5b47ac8f832ed0d12769c6cf37fd423a；
- Git blob：a1f1e7853423b9c80fdbb5167d80a93bb214ef2d；
- 结论：完整 SL1–SL29 **PASS**；必改为零，冻结主稿修改为零。

审者没有形成 SL 的新推导。其此前 PB 审查是祖先对象的一票，
不算第二张 SL 票；它也不妨碍对不同作者新 SL 的独立审查。
该审查覆盖混合符号 pin、原 ES 两个信息场、每边至多两个
实际 spin 增量、投影 submartingale 与 cost supermartingale、
有界停止、包含当前项的全部 future、固定 K 的自由盒与完整源、
公平扫描转移、原 history/seed 平均及每个实 Gaussian 尺度。

作者在 root 流中断期间全文读完 532 LF 并明确接受。
[完整作者 handoff](author-handoff-batches-18-19.md)保存实际阅读分段、
固定 hash、未改主稿与接收结论；它不是远端提交的替代物。
Root 恢复后按真实文件完整读取 707-LF 主稿、532-LF 独审和
235-LF 最终 handoff，核对身份与全部对象边界，接受进入本批。
Root 的此次读取不另增加独审票。

## 3. SL 已付的对象

实际 FK 观察者仍只看到自己查询的 edge bits 和标签。
辅助信息场包含原 Ising 配置上被查询端点的真实 spins，
并从开始包含独立 uniforms；它只用于证明条件均值预算，
随后投影回原 FK filtration。

所有查询端点含 closed-edge endpoints，重复端点仅计一次。
若 D_j=s^{-1} sum_{z in T_j} F(z)^2、s=sech²(6 beta_c)，
则 B_j<=V+C_j，C_j 为非负 submartingale，C_j-D_j 为 supermartingale。
这给 E|B_m-V|<=2 E D_m，以及 tau_R 首次 B_j>RV 的

- P(tau_R<=m)<=E D_{tau_R wedge m}/((R-1)V)；
- E[1_{tau_R<=m} sum_{j>=tau_R} q_j]
  <=R E D_{tau_R wedge m}/(R-1)。

第二式从原 FK filtration 的 PT inclusive future identity 推出；
不在辅助 spin 信息场下偷用该恒等式。
它包含越界之后的全部未来响应，但不控制所有未越界前缀的早期 q。
固定 R>1 时，同一 normalized Gaussian 上 m=o(n_eff) 足够，
并有每个实 N>=4 的 n_eff>=cN，因此 m=o(N) 是充分条件。
正 outside amplitude、相对误差分母和完整原题仍未支付。

## 4. 后置有限比较失败及其独立核对

Handoff 第 4 节的三点 star 由 **/root/audit_scale** 在 SL 冻结后发现。
它不是 SL 的前件，也没有插入 SL 主稿。
[完整有限反例审查](review-posterior-clue-counterexample-batch-19.md)由
**/root/audit_report** 完成：

- 131 LF / 5,530 bytes；
- SHA256：5c567a57600cc53ef1ca79c391fa0d3b133d70bbb6a090f6ca8826f298e96a1b；
- Git blob：5e60a9bb7aff217f6a67c0f2858b906ccecc017a；
- 结论：完整有限模型、分数运算与非结论 **PASS**；必改为零。

该审者实际读的是原 190-LF handoff，SHA256
81074b355d19176df62495ee714e49bd44bdb4168ffae878f3359a6088035de7。
后续仅状态与接收文字改变，数学模型和全部数值不变。
完整独审还自含重述目标和全部手算，不把读过旧 handoff 说成读过新版本。
作者全文读 131 LF 后接受；root 全文读最终 handoff 与独审后接收。
这个有限反例只否定无限制 C=1 的跨两律 posterior-square 比较；
一自旋源在 FK 中 S=S^-=1、q=0，不否定原 Gaussian 早期线性响应猜想。
它不提供原历史正发生概率。

## 5. 来源与后置并发摄取

SL 直接采用 CR08 的实际混合 pin 输入，并补读其完整 289-LF 独审。
作者与 SL 审者分别核对 DSS 外部论文的模型、Theorem 1.1、
Corollary 1.3、Remark 1.4 及 Section 3 的两种 corollary 推导。
完整 Theorem 1.1 归纳证明仍为引用的定理输入；
没有在临界点采用高温 mixing，也没有采用一般 signed-ray 单调性。
作者读了显示 PDF 页；审者只声明读取提取文本，不冒认视觉检查。

[完整 P64 摄取](p64-full-intake-batch-19.md)由 **/root/remote_intake**
在不可变 f448e5b75fcc51c72009b23e40c09a26c3532a05 全读原 P64
main/review/source/adoption，共 852 LF / 69,579 bytes；
另只读 P62 LF1–100，核 lambda_R 和早已存在的未缩放完整最优能量上界。
Root 全文读取 479-LF 摄取，但不因此声称本人全文读原四文件。
P64 的新 alpha² 上界保留实际 pool 源质量门和完整 colored variance；
去门尾仍不含 alpha²。此为 SL 冻结后的来源地图更新，零新增独审票，
不倒填到 PB 或 SL 前件。

## 6. 执行与发布范围

本批 SL 和有限反例的数学程序、数值检查、旧数学 checker 重跑、
形式证明器执行均为零。分数校验是原审稿中的手算。
Python 仅经 uv run 处理正文身份、JSON、链接与发布元数据。
后续另批 B20 的诊断程序及其两次执行不计入本批，也不是本批前件。

B18 远端 11 个文件的逐字与 blob 回读、精确路径及外部子树核对全部通过。
稍后 local mirror 的完整 staged diff 检查识别两个已冻结新文件的
末尾空行警告（PB LF746、并发导航 LF496）；没有数学错误或内容差异。
原 prepublication PASS 仅来自 tracked working-tree diff，未覆盖当时 untracked 文件。
[本批保存的 B18 发布回执](publication-batch-18.json)明确补记此范围；
保留已完整审查及远端回读的原身份，没有为格式改写冻结证明。

报告作者、报告接收及精确正文身份由本批来源账本追加绑定。
提交采用 freshly read main 为 parent/base、显式 own-unit 文件清单、
expected-sha 非强制 ref 更新，并在成功后逐文件不可变回读、
对照实际父提交的全部外部子树。
实际发布结果只在成功后另写回执。
