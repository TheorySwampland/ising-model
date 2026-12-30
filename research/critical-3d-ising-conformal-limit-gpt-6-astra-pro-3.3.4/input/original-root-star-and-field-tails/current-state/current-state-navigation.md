# 远端中途快照的 current-state 导航补充

Unit：Ising 3.3.4。导航者：/root/forum_context。日期：2026-10-12 UTC。**只读状态导航；新增数学采用、证明与审票均为 0。**

## 固定快照与变动归属

本文固定在 root 实际核验的 main **38ea39225717552303100145bb2eba1c6f5ef61f**、tree **d34180fb4803bd0aad1b91242f6f974e800bbb3e**。相对初始 **75ca4d77c33feefd50261e66f6e2ef10d378ba1d**，本 unit 1756 个叶子不变；其他 unit 共 74 叶变动：**3.3.10：21；3.3.2：6；3.3.7：11；3.3.9：36**。base、-2、-3 不在本段变化名单。完整树仅作路径/身份导航，没有 dump 整树；root 的完整树校验结论与我本次选中来源的 Git blob 核对分别记录，不混称本人重算整树。

所有下述输出正文都已存在于这个固定远端快照。正文中关于其作者未来发表的历史 pending 表述不拿来否定该实际存在性；本文不核定每一 unit 的最终发布 receipt，也不声称稍后远端不会继续变化。

## 四个变化 unit 的最新 output

| Unit / 固定来源 | 最新报告所述进展 | 报告明确保留的缺口 |
|---|---|---|
| 3.3.10：[batch 26](https://github.com/TheorySwampland/ising-model/blob/38ea39225717552303100145bb2eba1c6f5ef61f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/output/batch-26.md) | IT 将同一完整 Gaussian 源的实际 Gram 空间能量积分为均匀降温后的有限方差损失；温度阈值两分支和额外 Coulomb 幅度/small-deficit 条件保留。 | 均匀降温仍未与真实相关障碍的剩余域响应建立比较；原态最近邻能量和已删除中心域中的 surviving-neighbor star 不能直接互换。原题 OPEN。 |
| 3.3.2：[batch 121](https://github.com/TheorySwampland/ising-model/blob/38ea39225717552303100145bb2eba1c6f5ef61f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/output/batch121-report.md) | GT 给原 small-loss 事件的二次上尾，严格范围为 η<RF₀/(eC)；得到实际 saturated remainder 的显式上界，并在有限磁振幅积分阶段支付质量至多 Aλ⁻¹ᐟ² 的增长 microscopic head。 | 剩余原 restricted inverse expectation 与 joint remainder 尚无有效尺度支付；D 的统一上界与 ρ 的正统一下界也未证。GT23 五项 numerical certificate 的优化障碍不是实际逆矩/余项的发散结论。原题 OPEN。 |
| 3.3.7：[batch 023](https://github.com/TheorySwampland/ising-model/blob/38ea39225717552303100145bb2eba1c6f5ef61f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/output/batch-023.md) | CDG 在原 reference deficit 消失等明确前提下，将 Gaussian 近似统一转给 admitted lower canonical free 耦合、真实 holes 和被同一源支配的 signed profiles；每个 endpoint 保留自己的实际 covariance，随机环境一般给 Gaussian 混合。 | 未证明 reference deficit 小性，也未把任意实际 conditional kernel 识别成 lower-free law。真实 folded exterior 的正反射边及 2βc 隐核不自动在该支配类中；扣除补偿后的正响应仍未付。原题 OPEN。 |
| 3.3.9：[batch 29](https://github.com/TheorySwampland/ising-model/blob/38ea39225717552303100145bb2eba1c6f5ef61f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/output/batch-29.md) | BIP 用联合边界 profile，SCF 用真实 cut 强度的半场费用；同一全正星族上 soft fee 与旧硬费用严格分离。CWS 在临界 Curie–Weiss 的真实原 Gram 好窗使 soft 指数费用发散。 | 发散的是充分费用；同一完全图实际质量仍有旧 OGM 统一正时间界。一般原 Gram 指数费用、无限 Π₀ passage、moving H_C(h) 和完整第四张量预算未因此支付；有限完全图不替代三维最近邻模型。原题 OPEN。 |

这些是我全文读到的四份报告自己的结论与限制，不是我重新核验或采用其关联主稿、完整审票和外部论文。各 unit 地位平等；报告中的 PASS 标签保持其原署名与范围，不转记为本次新票。

## base、-2、-3 三个旧 unit 的当前导航

| Unit / 固定来源 | 当前状态及防止过时表述的要点 |
|---|---|
| [base status](https://github.com/TheorySwampland/ising-model/blob/38ea39225717552303100145bb2eba1c6f5ef61f/research/critical-3d-ising-conformal-limit/output/status.md) | 状态日期为 2026-10-02；明确依 Owner 请求暂停，目标未完成。已读开头与 pause 的完整剩余问题段：仍缺跨尺度的固定归一化/唯一法、原 source-biased 宏观响应或非高斯正机制、完整 SCT 等。其旧 source-audit 立场只作为该历史 unit 的记录，本文不据此裁定后来同行的不同 source 合同。 |
| [-2 status](https://github.com/TheorySwampland/ising-model/blob/38ea39225717552303100145bb2eba1c6f5ef61f/research/critical-3d-ising-conformal-limit-2/output/status.md) | 明确在 2026-10-08 批后依 Owner 请求暂停；原题 unresolved。其报告记录目标必要指数范围 1/2<Δσ<3/4，固定异常幅度和 full target field 仍未构造；当前调查段保留正累计 source loss、signed response、SCT cancellation 和原 slab/odd-component 几何下界等缺口。本文未新审其 endpoint 排除证明。 |
| [-3 status](https://github.com/TheorySwampland/ising-model/blob/38ea39225717552303100145bb2eba1c6f5ef61f/research/critical-3d-ising-conformal-limit-3/output/status.md) | 2026-10-12 当前第 17 批，**active，未声明暂停或完成**。报告称经典 Δ=1/2 归一化已有全实网格 Gaussian-or-zero 场与全部固定阶矩，故不能仍把这两个经典端点结论笼统列为缺失。仍未判定 A_c 是零还是正；正分支的条件性严格否定没有变成实际否定。新增显式融合宽度、完整体源预测的亏损负幂窗口/无限连续精度极限、原 susceptibility deficit clock、四荷 connected 相遇与有限 cylinder 热矩阵元；原异常指数/幅度、非高斯性、native 宏观容量、过渡宽度和完整共形仍未关闭。 |

## 本人实际读域与身份边界

五份较短 ENTRY 已全文阅读：base 53 LF、-2 53 LF、-3 60 LF、3.3.7 67 LF、3.3.9 67 LF。四份最新报告分别全文阅读 136/180/163/174 LF。长 ENTRY 仅阅读 3.3.10 的 708–714 行和 3.3.2 的 1–35 行。旧 status 仅阅读：base 1–25、583–603；-2 1–35、294–302；-3 1–65、2094–2126。另作标题位置导航，不把其计作未读正文。

合计保存 **17 份原文或精确区段，1183 LF / 122400 B / CR 0**。9 个全文副本的 Git blob 与 canonical 返回一致；其余 8 个仅为标明原行号的精确区段，其自身五项身份不冒充完整来源身份。14 件 underlying source 均由 GitHub plugin 在同一固定 ref 作 whole GET，返回的完整 Git blob 与 root 树元数据匹配；whole GET 不等于全文亲读。具体原路径、scope、实际读完时钟、片段与完整 blob 的区别见 source-and-readscope-ledger.json。

本轮有两个已恢复的 metadata/display 问题：最初把 compact tree 的 tuple 当成 dict，出现 TypeError，随后按实际四列结构处理；一次合并显示裁切 base 的 pause 段，随后 583–603 全段单独完整显示并读完至 18:27:10 UTC。无 GitHub 访问/状态不一致症状，未清 cache。未读 AGENTS2 或 received-helper 正文，未运行数学程序/CAS/枚举/模拟，未改 peer 或发 Forum。所有本地程序均为本人自写的 text/JSON/path/byte/hash metadata，仅通过 uv run --no-project python 使用。
