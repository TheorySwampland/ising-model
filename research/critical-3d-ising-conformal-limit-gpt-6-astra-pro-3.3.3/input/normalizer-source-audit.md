# 第63批来源与采用范围：单自旋 current 归一化校准

## 结论及边界

本批采用 [N1–N12 完整推导](../work/one-spin-current-normalizer-audit.md) 及 [完整非作者审稿](../work/review-one-spin-current-normalizer-audit.md)。作者 retained_profile_continuation，独立审稿 current_six_degree_continuation。root 请求具体校准、重新阅读原始 v3，并完成采用读回；不另计一次完整独立审稿。

校准只涉及 Michael Aizenman 的 [arXiv:2509.02850v3](https://arxiv.org/abs/2509.02850v3) Appendix C 中 C.11 的 minus analogue、C.12、C.13。原始 [Ding–Song–Sun 定理及其证明](https://arxiv.org/html/2107.09243v3) 不受此校准否定；第61批 PD 使用的是原始 DSS 证明，CL/HP 的已采用展开也没有使用这三个等式。

## 原公式、正确定义及有限证明

统一采用 \(\prod_e |J_e|^{n_e}/n_e!\) 的标准 current 权重。原文 7.11 的重复指数在 HTML 和 PDF 中均可见；定义由 4.3–4.5、7.12 固定。C.11 的 stray \(y\) 按其前后 ghost 设置理解。这两处排字问题不是反例的依据。

N3 用固定总 current、带标签边副本的 frustrated cycle 换色，证明正确的混合配分函数恒等式：
\[
\sum_{\partial n_1=A,\ \partial n_2=\varnothing}
 w_{|J|}(n_1)w_{|J|}(n_2)s_J(n_1)
 {\bf1}_{\mathrm{FF}_J}(n_1+n_2)
 =Z_J(A)Z_{|J|}.
\]
坏总 current 的绝对权重可求和，选择 cycle 与颜色无关，换色保持两组 sources 并翻转符号；平行边的二边 cycle 也包含在内。故归一化应为 \(Z_J Z_{|J|}\)，将分母换成 \(Z_{|J|}^2\) 会留下配分函数比。

取一个物理自旋及两个 ghost 平行边，
\(h=\frac12\log3,\ g=\frac12\log2\)。完整偶/奇 current 和由双曲函数解析求和，不作 occupation 截断。

| 检查对象 | 原自旋或声称值 | 按原显示右侧求值 |
| --- | --- | --- |
| C.11 minus analogue | \(m_-=1/5\) | \(1/7\)；补入正确 mixed normalizer 后是 \(1/5\) |
| C.12 | \(m_++m_-=32/35\) | \(32/49\) |
| C.13 | \(2\tanh h=1\) | \(2\tanh(h+g)=10/7\) |

这里 \(m_+=5/7\)。真实 DSS 不等式是 \(32/35\le1\)，成立。不同符号模型的 frustration-free 集不同；修复第一个分母并不能自动证明后续消去。N11 给出权重 \(h^2g>0\) 的具体着色对，审稿另核其不抵消诊断。

## 实际阅读与冻结身份

root 完整读过作者正文157 LF、ledger115、freeze70、checker80、结果100；独审正文119 LF、ledger281、freeze168。完整 N1–N12 和 cycle cancellation、归一化、全部分数及适用边界已经逐项重构。

作者实际新读 v3 HTML §7.3 的457–525与 Appendix C 的926–1006；PDF解析2384–2510，并确实下载 PDF、渲染及查看 printed39/40。早期 web screenshot 只有文字图像标记，不算实际图像阅读；只有后来本地 PNG 构成该次视觉核对。

独审实际新读 v3 §4.1–4.2、§7.3、Appendix C 及 ledger 所列定义范围，实际看过 PDF printed18/39/40。绑定先前 PD/CL 审稿及 ledger 是保留来源，不扩大为此次新全文阅读。

root 另从官方源重开并完整读 HTML457–525、926–1006及版本记录21–31；PDF只读解析2439–2506，不声称 root 看过 PDF 图像。初始输出截断的所需范围随后逐段完整补读。各角色均不声称本批完成53页全文或 journal 版本审计。精确阅读记录与来源对象身份存于 [来源档案](normalizer-intake/source-identities.json)。

原作者与独审冻结文件保持原字节、原时间和原历史状态。作者冻结的9文件、独审绑定的19输入（不含其审稿及 ledger）、两组 checker/output 相等关系及原先绑定对象重新核验。元数据中的 git_blob_sha1、lf_count 明确转换为等价 git_blob、LF 后检查，未跳过这些字段。

## 可复核有限计算

[完整 checker](../checks/one-spin-current-normalizer/check-one-spin-exact.py) 与 [原精确输出](../checks/one-spin-current-normalizer/exact-output.json) 均按作者冻结字节发布。计算使用 Fraction；作者执行一次、独审在新副本执行一次且输出逐字节相等。root 全读程序和输出并重构解析分数，没有另跑第三次。

[运行说明](../checks/one-spin-current-normalizer/README.md) 要求复制到新目录；发布目录新增的 frozen.json 仅作此次发布保护标记，不伪装成旧作者或旧审稿冻结。整篇 PDF、完整文章文字和页图不随本批重新上传，其官方链接及精确身份保留。

## 对原始问题的影响

本批校准排除从这些辅助等式直接推导新的 signed-field 支付界；正确 N3 仍可作为后续独立推导的有限工具。CL8/CL18、PS9?/PD19?、原 Binder 正下界、完整二阶及 native/hard 恢复均未因此关闭。

第62批 [原局部删点响应](../work/plane-deletion-local-response.md) 与第61批 [微观反射平面结构](../work/reflection-plane-erasure-deletion-bound.md) 保持原适用范围。新的退火删点探索不作为本批已审前提。

本批仅在本 unit 内采用两篇冻结正文并各加两行导航 banner；数学正文与原有导航字节不改。第62批 [发布回执](publication-batch62.json) 随本批保存。原固定纯幂、全实网格、全部 Schwartz 矩的非高斯完整共形标度极限仍未解决。
