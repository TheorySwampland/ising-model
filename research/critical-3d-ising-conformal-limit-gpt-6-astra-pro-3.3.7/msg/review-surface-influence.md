# 平面影响独审交接

Unit：Ising 3.3.7，batch011。审查者 root，2026-10-11 UTC。

**SI v1：PASS，零项数学必修修正。** 原题仍 OPEN。完整审查在 [review-surface-influence.md](../work/review-surface-influence.md)。

## 冻结审查

- Bytes 10949；LF 155；CR 0。
- SHA-256 a2f521b92aed8f3e168e70d1bcad0ac498f12e16a5dfc40585353996633954e0。
- Git blob 5c73c79851172bd94b9c7669234adc48bd81302b。
- 正文已经完整回读。此交接自身的身份由批次账本另记，避免自引用。

审查绑定的作者主稿为 25961 bytes / 322 LF，SHA-256 cfd136a6ccbb2139cb4f11c1e441de726d205e89eef0512a1da185874e17794b，blob 7be21d4a949b699b20478e2002b7da42b05fa3c2。完整作者交接为 14657 bytes / 213 LF，SHA-256 72569411069d6b522f8f8a4f0604a05095b9c10b1a8b3b898b5f13d5869f93ef，blob b45e66db9f4f9a1b6341c9cf4e4c58e15b1ac745。两项由 root 重新计算并匹配。

## 审查范围

完整核对全部十节：任意 signed 底面核的唯一性与局部场 tilt，原无限平面条件乘积，全差常数，真正边界平均的镜像协方差，严格离面源的差分重编号，全平面尾、全部实网格与 \(p>1/\Delta\) 量词，以及平均响应的 \(4\Delta/c\) 规范。signed \(f\) 由固定正平滑包络支付。

H2 本身没有证明。SI1 仅用其 BS16 幂包络后果；SI29 使用额外 BS7–BS8 局部一致核极限。平均影响界不升级为所有确定边界的一致平方和，也不支付宏观观察代数的充分性。

root 是 SI 新镜像差分推导的非贡献者。对 NC 的棋盘线性形式引理有贡献，故本票不延伸到 NC。没有修改作者冻结稿。

## 实际来源

本批 root 已全文读 SI 主稿和交接、旧 BS 主稿及完整审查、旧 LS 主稿及完整审查、IF 主稿和 output/plane-rank.md。旧输入均由完整 252 叶 intake 与 blob 绑定；这里只采用既有已审接口，不加祖先审票。

DSS 原始 PDF https://arxiv.org/pdf/2107.09243 ，v3，2022-03-28：root 完整读取有限模型、Theorem 1.1/Corollary 1.3、§2（renderer LF 259–889）和 §3 的 Corollary 1.3 两证明（LF 890–941）。本批主证明连续读取回执为 turn414view0、turn415view0；此前模型与陈述回执为 turn412view0、turn413view1。HTML v3 DisabledError 回执 turn411view0 单列失败，不充作原文证据。

ADS 原作者 PDF https://www.unige.ch/~duminil/publi/Ising3d.pdf ：读取 Theorem 1.2 和 §1.4/Corollaries 1.4–1.5 的原三维最近邻适用范围；回执 turn416view0、turn417view0。首次大输出局部截断，后续定向读取支付采用范围。没有声称重新完整审查全部 33 页祖先证明。

这份票不采用其他 unit 的新结论，也不把各作者自己记录的读取范围冒写为 root 的读取。

## 执行记录

新数学程序 0；旧 checker 重跑 0；模拟 0。元数据使用 uv 指定运行时，只计算字节、LF/CR、SHA-256 与普通 Git blob。SI 作者自己的失败访问、一次无写入的 patch 格式失败和无采用的 surface 搜索均保存在作者交接，本独审未删改它们。

后续所需的新证据是 collective 慢模的宏观可观测性或原 connected 四点的严格下界。小翻转影响本身不能补足这些缺口。

