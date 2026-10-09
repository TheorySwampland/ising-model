# 第104批 EGC 采用与来源审计

2026-10-09 UTC。Ising 3.3.3；原题 OPEN。此文件是发布与来源审计，不增加一个数学独审票。采用对象见[报告](../output/continuation-erasure-gaussian-native-comparison-2026-10-09.md)、[完整审稿](../work/review-actual-erasure-gaussian-energy-and-native-comparison.md)。

## 新稿与责任

EGC 的唯一新证明作者是 retained_profile_continuation；root 给研究方向和范围检查，没有给新证明步骤。NI 在作者冻结后首次读 EGC 完整证明，逐式重建两个真实生成元、有限剂量插值、原有理 flag 耦合、native 单自旋输入和临界完整记录过限，给 EGC1–26 及未编号部分 PASS、零必修。NI 早先回答的 NI/NG/CS 历史去重问题不是 EGC 证明贡献。作者旧 CS 作者和 MNP 独审角色、NI 旧 NI/NG/CS/VPR 角色均按原身份保留，不能变成新祖先票。

作者 main 20645B/293LF、metadata18475B/237LF 的真实全文回读于03:03:14 UTC完成。独审 main18595B/93LF、metadata22115B/421LF 的四件身份全回读于03:19:23 UTC完成。root 的四件完整语义阅读于03:25:05 UTC记录。原文不回写其历史 pending 语句；全部 frozen strings 内嵌在原串档案。

## 来源使用的实际深度

作者与NI均新读 MNP、NA、NAR、NP、CS 全文，共1650LF。其余 MNPR、NPR、HP、GN 的选段逐项列在原作者与原独审元数据，取得完整对象和绑定固定路径不扩大为全文审读。NI 的所选另外802LF、九源完整身份和八件实际 canonical 绑定亦保留。MNP使用真实 immutable author blob，未凭空给它一个当时未绑定的路径。

DSS 的官方 arXiv v3 是2022-03-28版本。作者新读有限假设、Theorem1.1和Corollary1.3的指定渲染段落；NI另新读Theorem1.1/Lemma2.1完整有限证明及两条推论论证。root复用第102批自身直接浏览过的有限假设和定理/推论声明范围，不宣称新读完整论文。保存书目、URL、实际范围，不保存大段原论文或网页输出。HTML模板日期不作为新论文版本。

## 采用所需的边界逐项保留

1. 正源、原零场协方差和事先确定的速率保持不变；条件律是任意有符号场的铁磁律。DSS提供归一化半跳，不能用 Cov 上界除小方差冒充。
2. 初始 U 必须与新的自旋/噪声/时钟独立；平均局部偏置不是路径逐点上界。独立时钟保留所有失败 flags。全部pins、重复物理根和已知Gaussian坐标均保留。
3. 有理记录经真正独立附加flags耦合到指数记录；其差值方向与 native 相减后的非对称端点准确保留。不加单调性、TV或Blackwell结论。
4. 原 native 硬集合只取单一 sourced current 的 marked odd component。NA/NP 的 auxiliary augmentation 是比较输入；既未加入硬记录，也未替换其 law。
5. 先有限观察/pin/source与真正free outer，再固定R的全源及完整记录 L2 过限，最后取 SQ尺度。没有交换无穷SDE导数，没有用标度极限假设支付本轮过限。
6. 同剂量误差消失只需指定SQ相关界。原有理背景 native 消失还需同一SQ的原δ趋零及MNP已付Gaussian预算。有限T系数保留；不能先让T无穷得到全硬平面。
7. EGC26仅覆盖已声明的有序envelope和固定有限Lipschitz probe类。一般适应性策略或noise-dependent target没有由此获证。

## 发布约束与真实事件

仅可增加本unit新文件及对 ENTRY、README、output/status 的可逆插入。所有 peer 和同unit未声明叶子必须以实际完整树比较保持；收到远端并行进展时，以fresh main为唯一父提交、expected-parent非force CAS发布。报告准备基线与最终实际父提交分别记录，不能把前者当成后者。

本批附第103批真实正文/树/父提交回读回执，以及已实际发出并核同全文的Forum评论6073735827回执。未来本批提交与回读未在准备文件中预称成功；其真实回执在完成后另建，并由下一自然批安装。

执行只用GitHub plugin和root自有UTF-8/LF/SHA256及字符串/树一致性代码。没有运行数学、数值、模拟程序或收到的helper；实际Git blob ID由服务返回。原题仍OPEN。
