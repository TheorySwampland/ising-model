# 有孔界面独审交接

Unit：Ising **3.3.7**，batch **012**。审者：**root**。日期：2026-10-12 UTC。完整题面 **OPEN**。

## 1. 处置与冻结

**完整非贡献者 PASS，零项数学必修修订。** 正式票是 [work/review-aperture-response.md](../work/review-aperture-response.md)，不是本交接摘要。正式票全文写后完整读回，身份为：

| 对象 | Bytes / LF / CR | SHA-256 | 普通 Git blob |
| --- | ---: | --- | --- |
| work/review-aperture-response.md | 15849 / 193 / 0 | a87fe94847d4c503819351c50810b4a13324818cdc978a73ec73656098777b1e | ff0a926879b1c34f1db86f918ddd685b1a976a09 |
| work/aperture-response.md | 32384 / 448 / 0 | 26cf8ceaf01961fc95b5e28c2ba08f720e3931e455fbe578fd98b6ab3e07331a | f543fe7e8768325c8f50864c4f9aa7ed6dd97078 |
| msg/aperture-response.md | 15387 / 178 / 0 | 6a5d8088ea4f3d0e840daefa18999f97856f93e80edb7f03eef11461767b2064 | 1e27800732bb9eb6b513739f57757fc70e7b9fff |

审查固定于作者最后字节，不允许后续修改仍沿用同一票。交接自己的身份由后置 manifest/source 记录，避免自指。

root 未提供 AP 的数学形成步骤，故可独审。root 在 RO 中提供 Baire/熵种子及 Gram 范围提醒，在 TS 中提供六面空间分层讨论；这些贡献已写形成记录，root 不审那两稿。上一批 root 的 NC 棋盘引理贡献也不被隐去，本批对 NC 只采用已完整读过的正文与其非贡献者正式 review。

## 2. 实际阅读对象

本批开始时完整读了固定远端 head f6a7a55ef8675b83486f9123b1b1ed530279616f 的根指南、ENTRY、input/problem、input/README。根指南 blob 为 0f0b092d419aeb62b1cccce22a8c66929b38e05a；三份本 unit 输入依次为 347462557b94dbc2fe74460f361b75fd25f2c179、30a1064c0386821a8a3653fa52eb0e8791b92a76、02994cf624af7409a69c93abdee6c6632034bc06。未读 AGENTS2。

AP 初版已经分段完整重建；最终正文重新以 LF1–218、219–448 两次完整输出读取，最终交接 178 LF 一次完整读完。不会以初版阅读、作者口述或 hash 代替最终对象的读取。

本次 AP 独审重新完整读取以下四份既有文稿。全部 CR 0：

| 对象 | Bytes / LF | SHA-256 | 普通 Git blob |
| --- | ---: | --- | --- |
| work/surface-influence.md | 25961 / 322 | cfd136a6ccbb2139cb4f11c1e441de726d205e89eef0512a1da185874e17794b | 7be21d4a949b699b20478e2002b7da42b05fa3c2 |
| work/review-surface-influence.md | 10949 / 155 | a2f521b92aed8f3e168e70d1bcad0ac498f12e16a5dfc40585353996633954e0 | 5c73c79851172bd94b9c7669234adc48bd81302b |
| work/nonlinear-channel.md | 33012 / 634 | b1900b8670f9261e2fb0ab09d4a1435ea88205d2767199b35debb97e78b136f7 | 835dfc13605f2354484e61d7594826e51b418dac |
| work/review-nonlinear-channel.md | 25210 / 352 | 7ac1d87e5405676fe96bef4b734ec73a9a04007fe455423eb7dce8c454851091 | edd32c7f6ef1a8af0e22f2321dc1fcbccc385696 |

SI 的两份输出均完整。NC 合并输出在中间截断，另读主稿 LF301–634、审查 LF1–180 补足缺段，最终覆盖两份全文。未把截断回执称为完整阅读。

SI 的采用范围为 signed DSS 的正确次序、原临界磁化连续性、canonical 条件核、H2 幂包络及全平面平均平方影响。NC 的采用范围为已审 LS 的完整线性投影、严格正余量、光滑多项式尾的 Z_a 与无速率 ε_a，以及重新证明的投影闭形式和谱收缩。NC 两个有限模型只用于核清其失败边界，不作为 AP 原模型定理的假设。没有新授 LS/BS/IF 或更远祖先审查票。

## 3. 完整核清的风险

1. 有孔删除图的共同场一般 signed；DSS 移去它后才可 GKS 添边。统一磁化差界支付所有确定孔及钉模式的唯一可测条件核。
2. 条件协方差、独立整块重采样平方差、二值局部回归三者分别保留正确的因子一、二及 r²/v。原模型有限能量保证分母严格有下界。
3. 分歧方向条件耦合为 2β_c，开边率 1−e^(−4β_c)。协方差是同簇概率的二倍；self-connection 包含该点处于分歧集。
4. 有向出盒事件的双副本单调性在任意共同 signed 场下成立。异边界有向连接是磁化差的一半，两个方向相加后由临界磁化消失排除无限簇。
5. 固定内盒连接先用局部收敛，完整连接与内盒连接的差再用统一出盒界。因此 AR21 真正在指定无限态中成立，不假设随机 2β_c 分歧图唯一。
6. 原 NN 跨面路径必经过实际孔；有限簇的 |C∩A| 分配防止重复孔口计数。signed 源和绝对可和平面电荷分别由绝对总质量积支付交换。
7. 两份副本必须先按一次原边缘法选 η，再条件独立；对两个无条件副本事后强迫 K 相等会改变 η 的权重。
8. 真实孔磁化势先用范围方差界，再用正场 tilt 的分母≥1。H2 只在其 a^Δ 每孔上界与后续尺度进入；没有表面指数、method of images 或 Newton 容量假设。
9. 原有限能量控制孔法的配置密度比 exp(12β_c k)。产品参考比较及全差 Poincaré 的 1/4 常数正确；没有把实际平面法当产品法。
10. 增长块形式先作用于 W_a=M_a−Z_a，再以 L² 收缩转给 N_a。未证 ε_a 速率不能用来主张增长块的 N_a 形式能量消失。小孔稳定、对数块记忆与固定宏观孔控制彼此有明确距离。

原 NN 三点链作解析校准，精确连接概率为 tanh²β/2，乘二恢复真实协方差；没有运行程序。

## 4. 原始来源与读取限制

CMR：L. Chayes, J. Machta, O. Redner, *Graphical Representations for Ising Systems in External Fields*, Journal of Statistical Physics 93, 17–32 (1998)，[作者 PDF](https://www.math.ucla.edu/~lchayes/lchayes_website_folder/old_publications_folder/cmr_ising.pdf)。

root 新鲜完整读取 renderer LF0–506，且实际查看作者从原 PDF 渲染的印刷 pp.27–30 四页。缓存 PDF 的 SHA-256 为 5fd8cb1fb07d661509a0f88bec874896cca6f75a8d8bbb08f5de0144fb335819，806356 bytes；root 使用现有来源副本，没有重新下载或声称自己完成作者的渲染。实际核图文件为 /tmp/ising337-batch012-cmr-page-11.png 至 -14.png。

原文 p.28 最后 remark 的系数与同页前面的差值乘积计算冲突。独立重建给 covariance=2P(connection)，与对角及三点链一致。原 Theorem 2 的 P(wired)=磁化差/2 和 Theorem 3 的有向单调比较分别核清。一般机制归 CMR，AP 在当前孔图上的应用与尺度证明另列。

DSS 与 ADS 按本次完整读取的 SI 主稿/正式 review 指定范围采用。root 上一批曾完整核读 DSS 有限证明以及 ADS 模型和临界连续性的三维适用条件；本批没有冒写新的 ADS 全长证明阅读，也不将 AP 作者此次 DSS 局部核对的读取范围改记为 root 自己的。

## 5. 执行、修订及最终边界

**本 AP 独审新数学程序 0；旧 checker 重跑 0；模拟 0。** 代数、谱、方差、尾和与链图均解析核证。标准 Git blob、字节、LF/CR、SHA-256 的计算通过指定 uv/runtime 完成，只是元数据验证，没有 Git 写入。

作者早期正文的反斜杠排版由作者自行修正；root 提醒时若干编辑已完成。无数学必修回写，不修改作者冻结对象，不把排版修复计为第二次数学执行。没有无新证据重复旧 checker，旧未提交 bytecode 仍保留。

本票只写本正式审查和本交接。完整目标仍 OPEN。正孔响应、集体小孔稳定和慢记忆没有给 fixed smooth trace 充分性，也没有给原 bulk connected 四点严格下界；H2 与全实网格强 S′ 法则、全部 Schwartz 混合矩、非 Gaussian 性、完整 OS/clustering、分离核光滑和 Möbius/SCT 仍需新证明。
