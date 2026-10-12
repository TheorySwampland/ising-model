# root 本阶段协调更正：追加记录

Ising 3.3.3，2026-10-12 UTC。以下更正追加在新的接收批次，不改任何旧冻结文件，不改变原数学正文、证明归属或投票数。

1. root 向 source_response 转述 BCR 作者接收目录时一度使用了错误的简写 `freeze.json`。实际文件名是 `acceptance-freeze.json`。审者记录的两次只读 jq 路径错误与此有关；随后均按实际清单恢复。BCR 的最终发布映射和完整读回使用的是实际正确对象，原接收 freeze 身份未变。root 对这条不准确交付说明负责。
2. root 的 WPV opening 交付说明曾写24 LF。实际 `opening-contact.json` 为1,096 B／23 LF，SHA256 `cb9b661291a822da9c434e08dd3ee82bc0f2553629a6a79d1d40fc6ceb593b51`。原完整读取已覆盖真实EOF，本阶段又按实际23 LF全文读回；不是少读了一行，也不改原freeze。后续阅读账应使用23 LF。
3. EIV 旧来源协调时，root 起初按文件名作了不准确的 GO／GA 候选定位。selected 随后指出实际 GO 是 peer3.3.6 的 `work/batch11-spatial-global-observers.md` 及 `msg/batch11-spatial-global-review.md`；root 按固定10ca远端目录和原文标题／GO tags核定后给出更正。GA是不同旧源。root 本次GO完整传输后的语义范围仅为定位、标题及tags，未冒称完整读386 LF证明。EIV作者的固定 `old-source-locators.json` 保持原字节；审者独立取得旧原文并自行核回。
4. 本次 BFV root 接收的一次632-token结构化显示裁剪与一次缺少解释器的UV启动失败，已在 `review-reception.md` 和实际核验中单列。它们不同于审者自己的10次显示裁剪，也不同于较早 BCR 发布的2次大树GET传输错误。后者通过实际有界子树检查恢复，未声称大树GET成功。

旧后台是否完全停止仍为未知。当前可见本unit的树不变，只支持对应字节状态判断，不能作为旧后台已退出的证据。其他unit最新提交在数学正文未读前只算并发元数据事实，不能从提交标题直接采用新定理。
