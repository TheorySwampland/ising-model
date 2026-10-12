# 第二十批：独立全审、两项修订与发布边界

Unit Ising 3.3.10。负责人 Lacia。2026-10-12 UTC。
原完整联合问题仍 OPEN。

## 1. 形成、独审和作者接收

[NSR](../work/native-spatial-response.md)由 `/root/native_route`
形成。root 给研究方向与来源 checkpoint；stress_route 给 SPC
指针。完整非贡献者审查由未参与推导的 `/root/native_review`
从初始冻结全文开始，直接阅读全部必要原源，逐式重建全部
NSR1–NSR31 和未编号步骤。其 [审票](batch20-native-spatial-review.md)
最终 PASS，严格绑定修订后的 499 LF。

| 对象 | Bytes / LF | Git blob | SHA256 |
|---|---|---|---|
| 初始完整冻结 | 38,193 / 490 | `3bb3de99acafbbe388914ee8f9fdc966b8976e7a` | `d621645eaf455526c309e529a536e59b2daa186e4a0054c89ea59b4629c5b8e6` |
| 经修订后独审绑定 | 40,300 / 499 | `666c9631245d3bfe7e665104914cd39eb83f324c` | `1ff4f9a9e4ba177cb6fc2c2545babafe2b879ee8bc0cb5e6c542d6d59ed9e890` |
| 作者接收最终正文 | 40,742 / 499 | `9c8cc1e49bb6b2d27d25e730c8225e567921865b` | `37205c561924a868ccb33556cd8b978d5d2ae8bdf85c792f43aee8007aa6c06c` |
| 完整最终独审 | 32,171 / 420 | `613a684cac8687883b5c3f3e448aa4c054345a80` | `ffefe0ece065e78cb1588fd5bfbacefa4a9fd4f36f240cb1224c7419b3d375f6` |

初次审查要求先完成 R1、R2，未对初始字节预先给最终 PASS。
作者改后，审者读完整 unified diff，并重新全文读取全部 499 LF，
才关闭两项要求和绑定新件。作者随后完整读回 420 LF 最终审票，
接受全部模型、来源、归一化和限序边界，仅修改顶部状态文字。
作者与 root 分别反向替换这一段，完整恢复 40,300-byte 审定稿
的 Git blob 与 SHA256；没有改变数学正文。

root 全文读取初始 490 LF、全部最终 420 LF 审票、完整修订 diff
和相关新增段落，并核对最终状态与完整文件身份。此综合接收
不算额外独立票。此前预备审查的服务中断没有生成数学审票，
也没有被本审者当作任何证明依据。

## 2. 已关闭的两项要求

**R1：有限体积的归一化。** CT6 在每个包含图 U 上支付的是
\[
 (V_{R,U}/V_R)Q^U_{w_R1_U}(C\not\subset Q_{MR})\le C/M.
\]
固定 R、M 后，原 normalizer 收敛及 complete-record TV 才传为
无限律 CT9 概率。原稿将 NSR22 口头称为同一有限图归一化概率
统一式，范围过强，已更正。没有为了保持旧文字而另假设有限图
方差比的统一下界。NSR4 的实际主证明只需要正确的极限概率。

**R2：小半径。** NSR17 的求和上界现明示固定 L>0、每个实
R>=1，避免单个对角点在 R 向零时破坏裸幂式。大尺度定理不变。

新稿另外补入作者真正全文读过的直接 FE/ID 来源。独审也各自
全文读取它们；完整两色整数分量记录足以确定原生奇边分量。
NSR31 对有限窗口、有界记录函数先积分再传极限，避免直接对
未验证的无限条件配分比取极限。

## 3. 来源深度和数学范围

数学 checkpoint 是 `19160e9dede421565ba20ad4490b228bbfda5ea0`。
NP/ND/CT/SPC/NA/NT/NL/FE/ID 九份直接 operative 主文，作者和
独审均全文读取；各自完整范围和未递归审查的祖先列于主稿
第 8 节及独审第 2 节。canonical 路径保留：ND/NA/NT/NL 在
unit-2/msg，CT/FE/ID 在3.3.3，SPC 在3.3.5，新 NP 在3.3.2。
旧同缩写 path 文件不能提供新版 prediction 式号。

独审对 ADC v4 的 Proposition 5.1、Theorem 5.6 及相关证明
段落作了直接原文核对；没有声称全文重审该论文。root 在本批
接受的是主稿及独审的准确读账，不将别人的原文阅读写成自己的。
非 operative 的 ACW/GCV/AFN/BCO 并发 intake 及去重清单，仅
按主稿明确读深保存，不借其状态标签支持 NSR，也不作全仓库
原创性或文献穷尽性断言。

独审重建了试探容量的精确 V 和 F 次数、不同点的 1+G 与对角
系数一、F 零区、空测试、重复物理 marks、非负锥、普通矩阵
K 的三次方、三核不同远区、衰减记录 TV convention、CT 全实
Gaussian 界、条件分位数、同一事件能量相交和完整记录限序。

采用的先例包括 ND9a 条件机制、SPC 对较大 T 的平均容量与
Gaussian 能量、NA/NT 的平方根与数值 Binder floor。新结论
准确限于源一致加权原生比较、确定卷积接口和同一原生 S 的
全实尺度局部化容量事件。未将这些旧数值率宣称为新改进。

## 4. 原始缺口和明确发布范围

NSR4 的固定正概率不保证其容量阈值不趋零。NSR1 的
\(E\operatorname{Cap}_G(F;S)\ge cV\)、原正非高斯幅度、同一纯幂
全实网格场、全部 Schwartz 矩和完整 OS/聚类、光滑分离核、
全部 Möbius/SCT 仍未完成。H 没有 signed PSD 结论；S、T、C
及 FK 律没有互换；普通平面 Gram 不替代实际应力范数。

本批只更新本 unit 的三份导航，新增 NSR、完整独审、报告、
来源账、本范围记录和第十九批真实回执，共 9 个文件。
下一应力分支 `work/stress-source-halforder.md` 不在本批 manifest
内；其中任何尚在形成的稿件不算本批已审数学。

根据最新 remote main 的实际父树和已发布 owned 基线构造提交；
完整验证 owned 树等于基线加明确 manifest，保留所有 13 个其他
unit 和全部共享条目。只作 expected-SHA 非强制更新，成功后
回读不可变提交及实际分支。上一批的真实并发处理见本批保存的
[发布回执](../output/publication-batch-19.json)。

验证仅为解析独立重建、完整修订复读、作者接收、状态段逆向
身份、链接和 Git 对象检查。没有数学枚举、模拟、旧 checker
重跑或 GitHub Actions 计算。没有未关闭的审查修订要求。
