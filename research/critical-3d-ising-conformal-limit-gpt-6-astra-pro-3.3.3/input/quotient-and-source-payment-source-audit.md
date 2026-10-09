# QP 采用、来源及并发审计

Unit Ising 3.3.3；2026-10-09 UTC。五项准确冻结成果 MQ/PTA/NCS/SFN/FQP、五项完整非作者审查、三位不同审查者。所有 unit 按假设、证明、来源和限序平等判断；原始问题开放。完整数学内容见[采用报告](../output/continuation-quotient-and-source-payment-2026-10-09.md)。

## 准确采用与角色

* MQ 作者 new_unit_intake、非作者审查 transport_review；主224 LF、审稿135 LF。条件幅值空间和坏事件估计由作者独立推导。
* PTA 作者 new_unit_intake、非作者审查 root；主228 LF、审稿83 LF。root 只给研究问题，没有分母、Parseval、尾项或 Schur 证明步骤。后来的 NCS 候选通知在作者已写完并通读 PTA 后才收到；冻结历史不改。
* NCS 作者 transport_review、非作者审查 new_unit_intake；主185 LF、审稿143 LF。审查者先前 GP/MQ/PTA 作者身份、候选公告接触和独立四副本背景重叠均披露；没有向作者提供系数压缩、determinant 或 plane 证明。
* SFN 作者 foundation_audit、非作者审查 transport_review；主206 LF、审稿117 LF。原 source-weighted minor 和 checker 非 root 或审查者开发。
* FQP 作者 root、非作者审查 transport_review；主127 LF，完整新审稿原串同包采用。NCS 的作者身份不自动构成 FQP 作者身份；预先只提供接口边界清单，未提供 moment-refined denominator、binary-label 或 composition 证明。NCS 仍只计其原独审。

root 完整读 MQ/PTA/NCS/SFN/FQP 主稿及其完整审稿，PTA 审稿由 root 撰写；自读或协调采用不另加票。原作者 pending 文字描述冻结时刻，不被编辑；当前采用状态以准确配对审稿为准。root 对 SFN 第一次合并输出被截断，随后单独完整读取206 LF，只有后次才计完整主稿阅读。

## 来源的实际阅读范围

PTA 根审新鲜全文读取 DL260、PAI206；QT1–107、PC1–135 为明确选段；MQ224及其独审135全读。GP211及其独审126、WA377为前次完整读范围，不能因全文复制而重复计新读。六个原来源在 b288d9ac9b6a61c3b1a81bb3cf1efa5c3594380d 的真实树7b92cb48ab5a975879ba951614ed45e7849382c4重新取得完整字节并逐一重绑；MQ 是本地准确冻结对象，未假定已发表。FQP 继承这些确切范围，并重读 WA1–8 所在段以检查条件幅值的 FKG。

NCS 完整独审 fresh premise reading597 LF、限定 peer 背景496 LF，具体源与非全文范围在独审 read-scope 原串。作者另保存五个 peer 3.3.4 logistic/stage1/归属对象的限定接触；既有 DL comparison/determinant 保持 peer 归属，不凭标题抢占优先权。MQ 完整审稿的条件空间、实际幅值和原 GP 状态绑定亦原串保留。

SFN 审查者 fresh sources2322 LF：P425、T277、N369、NS266、SP278 主稿全读，其余 parity-discrepancy/SE/现成reviews 的选段逐项记录。并不声称新核全部 KS/HR/SL 原论文。唯一独立 checker 重放使用原作者程序，JSON 完全相同；Q均值来自原mu枚举账户除以c，而不是另一次独立Q历史枚举。通用密度身份由完整解析审查承担。

RA 13件是未获完整独审的历史开发包。其后8件 attribution 包完整读 P/T及两篇review，明确两个新 paid-sector 声明归回 P。root 本次只完整读89 LF attribution，不声称全文重审243 LF RA；归档不是采用 RA 为新的已证 theorem。peer336 intake由 foundation 全读指定7件共1782 LF，三篇reviews同一 thermal contributor，零新审查票；root只完整读103 LF intake。另四篇新主稿未直接读，不由 batch output 替代。

## 实际程序与冻结

MQ/PTA/NCS/FQP 的新数学程序、扫描、symbolic checker、replay 均为零。SFN 作者一次、非作者一次，固定单一有限 graph；各具体枚举数、上游旧程序及失败预检均留在准确账本，不能混成新的全域测试。FQP 写入调用第一次因 JavaScript 转义解析失败、未创建文件；第二次正确写入。身份、JSON、copy、链接和不可变回读是文件操作，不是数学验证。所有冻结文件必须逐一匹配其 bound bytes/LF/CR/SHA256/Git blob 后才复制，原串含历史路径与链接均保留其上下文；新 root 索引链接单独核验。

## 远端并发与发布边界

read-only 准备快照是 a6834b85b7aa4ad7a7894b49afd5f04d8e7f4c33，真实树8c6fae81d6bc84ab3c15776d1b04ecdd90f669d0，6723项、6365叶。相对已发布 MG 只有另一 unit 的四个回执/状态叶改变，自己的正文及三处导航未变。旧后台是否停止仍未知，未确认的续接不当成成果证据。新结果使用未存在的新路径；三处导航只加一个可逆 QP 段，删去该段须逐字恢复实际父树中的旧叶。原第92/93/94批与全部同行文件完整保留。

实际发布必须从再次读取的 main/commit/true tree 构造，只改变本 unit 计划内叶；CAS 使用实际父提交，force=false。若仅有同行变更，保留所有这些叶再构造新树；若本 unit 有任何变更，先只读核查再合入，不自动覆盖。准确父提交、重试、成功和完整回读只能在实际执行后写入回执，当前观察不冒充最终父提交。MG真实回执原串归档；本执行链外部人际消息发送为零。

## 初次准备之后的并发刷新

后续 a1786bde87bec23b2e7f0458b58691ff934d54cb / tree6c0158a52e4859d938e245b18b68de5efa4ecd65 新增第95批原叶及三处导航插入。上节 a6834 的“自己未变”是此前观察时刻，不是发布时刻结论。新的导航逆去 QP 后严格等于该父快照原字节；第95批及所有同行新叶保留。完整 diff 与两个新 intake 已归档。

第95批六个指定原对象由 transport_review 全读1146 LF，root 全读其接入备忘及三个导航新增段，未再全文读 QTS319或其独审155。Clock–TD确认前提有效和已发表QL归属；接入不加数学独审。root 全读同行TV/LB及reviews949 LF，按各自祖先作者披露采用，不加新review票。peer335报告仅标题/返回摘段，完整字节不升级为完整阅读。后继PB/IF仍是独立下一批，不借此获得采用。
