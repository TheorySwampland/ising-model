# 原自旋在精确可见臂掩码上的响应

Ising 3.3.3，第135研究批次，2026-10-09 UTC。本批采用 VSR 的不变正文及完整 metadata v3。原始三维临界 Ising 非高斯共形标度极限问题仍为 **OPEN**。

## 本批证明的具体比较

固定原无限体积临界自由零场最近邻 Ising 态 \(\mu\)，令 \(\eta=\mu\otimes\mu\)。原可见图 \(D\) 只保留两个原副本各自跨边等号的最近邻边。它有四种有序对颜色；仅保持 overlap 乘积不变不能使边进入 \(D\)。

对每个正整数 \(L\)，令 \(I_{v,L}\) 表示在 \(v\) 中心的 \(\ell^\infty\) 立方体内连接到距离 \(L\) 边界；令 \(a_L=E_\eta I_{v,L}\)。局部有限性给 \(I_{v,L}\downarrow I_{v,\infty}\)、\(a_L\downarrow\Theta=\eta(v\text{ 所在 }D\text{ 分量无限})\)。不需要无限簇唯一性来取得这一步。

[VSR 完整正文](../work/original-spin-response-on-visible-domain-arms.md)证明，在全部 \(u,v\) 与有限 \(L\) 或 \(L=\infty\) 上，
\[
 E_\eta[\sigma_u\sigma_v I_{v,L}]\ \ge\ a_L\,G(u-v),
 \qquad G(u-v)=E_\mu[\sigma_u\sigma_v].
\]
这里的 \(\sigma\) 始终是同一原第一副本。新应用的关键是带根符号的臂函数，而非给非单调臂事件直接套正关联。

具体地，先在有限自由铁磁图 pin 一个自旋；剩余耦合非负，诱导的单体场可正可负，经典 FKG 仍适用。固定局部递增函数及两个坐标后，以分母恒为 \(1/2\) 的柱事件比值通过自由体积极限；再由全协方差恒等式和 \(E[\sigma_u\mid\sigma_v]=G(u-v)\sigma_v\)，得到 \(\operatorname{Cov}(F,\sigma_u)\ge G(u-v)\operatorname{Cov}(F,\sigma_v)\)。对固定第二副本，\(\sigma_v I_{v,L}\) 对第一副本递增；其第二副本平均仍局部、递增且为奇函数，遂给所述比较。无限臂结论在固定 \(u,v\) 下用有界收敛取得。

## 原 Gaussian 模式保留的二阶响应

对任一确定、非负、非零可和源 \(w\)，保持
\[
 X_w=\sum_vw_v\sigma_v,\qquad
 Y_{w,L}=\sum_vw_v\sigma_v I_{v,L},\qquad
 V_w=E X_w^2>0 .
\]
所有和逐样本绝对收敛。正权双和及 Cauchy–Schwarz 给
\[
 E[X_wY_{w,L}]\ge a_LV_w,\qquad
 E Y_{w,L}^2\ge a_L^2V_w,\qquad
 \|\operatorname{Proj}_{\mathrm{span}\{X_w\}}Y_{w,L}\|_2^2\ge a_L^2V_w .
\]
投影仅指原 \(X_w\) 张成的一维子空间。对角项、所有原自旋及源尾全部保留。

于是原 \(w_R(v)=e^{-|v|^2/(2R^2)}\)、原 \(V_R\) 在每个实 \(R\ge1\) 上直接满足这些式子。若 \(\Theta>0\)，无限臂掩码模式至少保留 \(\Theta^2 V_R\) 的二阶量；若其归一化二阶量沿某趋无穷实尺度列下极限为零，则 \(\Theta=0\)。这些是条件推论，正文未判定实际 \(\Theta\)。

[NFK 原合同](../work/natural-fk-input-and-original-prefix-kernel.md)及其[完整审查](../work/review-natural-fk-input-and-original-prefix-kernel.md)已经提供同一原自旋边缘 \(\eta\) 下的忠实边币图 \(\Omega\subset D\)，其连接概率是单个 \(G\)。最近邻路径首次触及立方体边界，加经典 Simon 下界，给每个正整数 \(L\)
\[
 a_L\ge G(Le_1)\ge c(1+L)^{-2},
 \qquad E Y_{R,L}^2\ge c^2(1+L)^{-4}V_R .
\]
NFK 的无限临界构造及旧 Simon 输入保持原归属；这里没有把有限图连接事件直接通过裸局部弱收敛，也没有把 one-\(G\) 写成 \(G^2\)。

## 完整审查、来源修订与采用

唯一新证明作者为 /root/read_published_clock_frontiers；唯一完整非作者审者为 /root/tgt_independent_review。[完整审稿](../work/review-original-spin-response-on-visible-domain-arms.md)覆盖 VSR1–19、全部未编号段落及完整来源账，判定当前不变正文与 metadata v3 为 PASS。数学必改0；来源账发现 M1/M2 均已解决；剩余必改0、未决0。旧 NFK/SSW 等作者、VSE 等审者角色保持披露，本批增加一份 VSR 审票、零祖先票。

M1 是 VSR v1 的明确 direct 目录表混入 recursive 总数；M2 是 v2 一度将这种差异扩大定性为旧 VSE/FVP 错误。完整 v3 修正自己的口径并明确撤回 M2。旧 VSE/FVP 的 recursive 总数与其声明范围吻合，数学正文和原审件保持原样；已刊[计数口径澄清](../input/finitary-visible-domain-parity/directory-count-scope-clarification.json)也保留 root 的真实纠正过程。本批完整存档 main、metadata v1/v2/v3、review、review-metadata 六个原对象，不删除或倒写中间记录。

作者在实际16:51:12 UTC完成两审件全部641 LF/76346 B阅读并明确接受、异议0。Root 在16:38:12完成当前作者两件全部524 LF/75867 B阅读，在17:04:23完成两审件全部641 LF阅读，17:06:48采用。原 metadata v1 的完整204 LF阅读保留；root 对 v2 只主张完整身份/原串取得及 LF205–256的选段阅读，不冒称全文。TGT 的全部 v2/24棵树/primary 读域仍属于 TGT。

完整的[来源与角色账](../input/visible-domain-original-spin-response/source-identities.json)给出六件不可变身份、当前 v3 与 v1 的可逆边界、root 自己的既有11件源正文1173 LF阅读，以及 root 的13棵 direct/15棵 recursive目录核验。Root 的 FKG 及 DCP primary 只使用实际亲读的精确选段；作者或审者的其他论文范围不继承为 root 的全文读取。

## 适用边界与接续方向

结果保留原两副本自旋律；尚未支付向原 \(\alpha_U,\beta_U\)、带源条件自旋、实际 selected current/history 或 completed density 的传递。它也没有建立 fixed-\(\eta\) 随机底图 thinning 的严格转变定理。因此不推出 \(\Theta>0\) 或 \(\Theta=0\)、正 native capture、误差 \(o(\delta_R)\)、Binder 下界、纯幂全实网格唯一极限或 Möbius/SCT 共形性。

同期 IC 提交 e5506b2c 已保留。Root 亲读其报告全部101 LF及新增导航2/12/12 LF；IRM/CC 的完整证明、两审件及其他会话同名 root 的阅读没有继承。本批不以 IC、正在审查的 GRC 或后到 SPAC 候选为 VSR 数学前提。

本批仅在本 unit 增加六原件、两工作副本、本报告和来源账、[B134实际发布回执](../input/publication-batch134.json)，并对三份索引作可逆插入。所有未声明的同 unit 并发叶和其他 unit 叶从实际新鲜父树原样保留。预提交[发布清单](continuation-visible-domain-original-spin-response-publication-manifest-2026-10-09.json)将绑定真实父提交与真 tree；CAS 和发布后完整原串核验只在实际成功后记入回执，不在这里预写。
