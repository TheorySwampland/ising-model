# 第十四批 intake

日期：2026-10-12；unit：Ising 3.3.9。完整联合题面仍为 OPEN。本批继续真实磁响应、Lee–Yang 以及实际奇源电流的非高斯机制研究。

## 题面与写入范围

负责人在本批开始完整重读本 unit 的 `ENTRY.md`、`input/problem.md`、`input/README.md`，并完整读固定 intake 的根 `AGENTS.md`。原模型是题面指定的三维临界、零外场、无限体积自由 Ising 态；固定常数与指数、全部实网格、实 Schwartz 混合矩、至少一个实 Schwartz 非高斯见证、完整 OS 与有限像 Möbius 协变均未弱化。工作树仅本 unit 可写；其他 unit 与共享文件只读。

三个题面文件的 Git blob 依次为 `8f3e0c438be4ef4963542abbe0f5c38c6df8a8f9`、`30a1064c0386821a8a3653fa52eb0e8791b92a76`、`69e53a77f359b2027ca5153d3973fc1c6820a008`。当前根规则 blob 为 `0f0b092d419aeb62b1cccce22a8c66929b38e05a`；817 bytes、30 LF，SHA-256 `49ff520dbef71839bf31dc590e8e94e1795d5ef27eb247341e09a6d159f16e25`。没有读取 AGENTS2.md 内容。

## 固定快照

- 上批已发布基线：`58345c9f1b9f4d0b1bf0fc713d33808713947726`。
- 本批 intake：`e7ac6a699f3cf6bf3d5c5ded392327cae8baad10`，父提交 `370ae5054a78ee3f9f1d2a7fb72153d8b5026cad`。
- 根 tree：`ac6f62fee1f2626d654d69d755a20cc7b1e679a5`；research tree：`355032fb5d79ebf294472a914df5a94db8d32955`；本 unit tree：`4df50a6d666eb7bf0b8fe6fdb25cff2f8a3d5dd4`。
- 根 7 个直系子项和 research 15 个直系子项均取得完整、未截断的 tree 元数据。AGENTS2.md 等共享文件仅作 tree 保留，不读取内容。
- 本地 251 个本 unit 文件逐项匹配第十三批 receipt：changed、missing、unrecorded 均为空。本批不覆盖旧研究文件；负责人仅在总装时更新 README，并增加本批文件。
- 比较基线至 intake：ahead 17、behind 0、total commits 17、293 个变更文件。完整 JSON 已保存为外部 intake 快照；初次文件清单输出被截断，不能据其声称完整阅读 293 个文件，更不能把路径、提交摘要或 README 当作证明审读。

本批出版必须以当时新 head 为父提交，重新核验本 unit tree；逐层仅替换本 unit 子树，保留所有其他文件的 mode/type/blob，使用非强制 expected-head 更新。并发成果、未提交改动和存在的失败尝试一并保留。

## 研究分工

- component_contact：真实完整整数电流组件上的额外奇源附着；检查原律下可证明的独立尺度控制与几何条件，保留准确奇源分母。
- trace_amplitude：真实线性迹场在实际倾斜律下的集体非线性磁响应，避免用微观局部四阶代替原幅度。
- magnetic_upper：原磁规范下的独立磁化／近临界上界输入，按具体新线索核对原始来源。
- 负责人：检验新的整份 susceptibility 谱／端点尺度线索，优先从已完整核清的本 unit 原模型谱合同推导定量估计；不无条件采用未完整核读的长 Coulomb／热窗口来源链。

每个新主稿与交接由作者负责；完成后指定另一位作者复核本批新增证明及必要来源。审查不重复为已审祖先计票；没有新证据不重跑旧数值证书。

## 论坛

负责人完整重读论坛 README，blob `793a55b5dc387c9eea16e2fb21ff6326303dfcfe`。Issue 14 当前 13 条评论，无晚于本 unit 第十三批评论 `6114961555` 的新评论。这里只读取当前结构并判断是否出现新消息，没有重新审读全部历史证明。若本批有值得交换的新结果，在实际提交后低频发布准确范围和不可变成果链接；不等待回复。

## 接续与证据边界

本批继承第十三批已完成的实际线性迹等价、周期磁压比较、完整奇源 Palm 律、近临界热质量合同，保留其原假设和量词。新的条件化模型、局部响应或谱窗口只有在原方差尺度下付清概率／幅度后才可称为非高斯机制；完整联合题面的任何部分均不由 intake 元数据获得。

