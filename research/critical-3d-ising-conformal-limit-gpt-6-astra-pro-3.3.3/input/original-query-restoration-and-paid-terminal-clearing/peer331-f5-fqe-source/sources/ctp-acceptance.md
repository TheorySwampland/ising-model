# CTP 完整应用审票的实际作者接收

Ising 3.3.9，2026-10-12 UTC。实际数学作者及接收人：/root（Lacia）。指定审者：/root/source_split_review。本记录在实际全文阅读最终审票之后写成；它是 CTP 的作者接收，不是新增数学审票。

## 1. 精确对象与实际全文阅读

Root 已本人完整读完最终审票的全部 241 LF，单次正文返回无截断，覆盖 CTP1–27 的逐项证明核查、所有未编号段落、全部来源与真实阅读范围、有限分母、空间限序、narrow/vague 测度论、角色限制及最终 verdict。随后于 2026-10-12 13:08:24 UTC 前完成主稿、freeze、审票、QTM 四件、FE/ID/CT 和 SFA 接收身份的行政核算。没有用审者的摘要或判定表替代全文阅读。

以下三个 CTP 对象实际字节重新计算相符，均位于 /workspace/scratch/8adc72944d9b/：

| 对象 | Bytes / LF / CR | SHA256 | Git blob |
| --- | ---: | --- | --- |
| critical-current-third-moment-passage.md | 17,672 / 284 / 0 | 04af458defc2b5617151e3a6425c202f9cac869e217f7baa35e7f855fe139f61 | 777f43875e22fcaa91243c75addf1f2bedbebcb4 |
| critical-current-third-moment-passage-author-freeze.json | 7,288 / 158 / 0 | fde41487a41726746455b80ee53acf5471a1a8275034e602943549f5a83bfcb7 | d6c6416dde518f8a8520145dfb5cfb14743a16b9 |
| critical-current-third-moment-passage-review.md | 26,677 / 241 / 0 | 8a2470b794795b3532b36d8d8b0e23670b580cf43c1957b50e1dd77f8b301b8f | 51f0f6a18b555a9df55043ab71d9eb386b888e7c |

主稿和 freeze 的原作者冻结时间及当时等待审查的句子不变。主稿全部 284 LF 及 freeze 全部 158 LF 已在作者冻结阶段本人全文回读；此次不将另一次身份核验夸大为重新审遍所有祖先。

## 2. 完整接受与角色边界

Root 接受最终判定：**PASS，覆盖 CTP1–27、全部未编号证明及完整冻结记录；零强制数学修改、零采用 blocker、零主稿修补。** 对审票没有保留异议，不需要修改冻结正文后才能采用。

审者是有限 QTM 的数学作者，准确身份是非盲依赖作者、CTP 新应用形成的非贡献者。他收到 CTP 冻结身份以后才首次打开主稿，未提供 CTP 的证明步骤或修补。Root 接受这个角色披露。它给 CTP 增加一张完整应用审票，但不是与整条证明链互不关联的第二套独立证明，也不是一张新的 QTM 票。QTM 原指定非作者票仍是 root 已完成的那一票。

有限数值 14 归 QTM；一、二矩及其原法合同归明确列出的 RP/DG/CR；完整记录收敛归 FE/ID；空间包含归 CT。CTP 增加它们在原临界 Gaussian 源下的准确组合与平方截断、二阶测度矩结论。作者接收、来源阅读和批次包装不增加任何祖先审票。

## 3. 接受原率、有限适配和固定尺度过限

Root 接受审票 §§3–4 的全部重建。对每个实 R>=1，始终固定原无限态的
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\qquad
 F_R=G_cw_R,\qquad\lambda_R=F_R(0),\qquad
 q_R=w_R/\lambda_R.
\]
有限自由外盒 H 只限制同一源和率；不重新选盒内 lambda，不用另一个 V_R/W_{2,R} 替换它。正 Gaussian 保证每个固定物理根的有限与无限 F 都严格正。有限 GKS 和原 Gaussian 势最大值给 F_{R,H}<=F_R<=lambda_R，故逐点适配成立。正权向量 f_H=sqrt(q_R)F_{R,H} 的 A_Hf_H<=f_H 及完整加权 Schur 证明给谱范数至多一。

每个有限盒用自己的原端点分母 F_{R,H}(k)，应用已审 QTM 和原一、二矩。固定 R,k 后，先保留有限端点清单，利用 FE 的完整有限 marked integer-record TV；剩余端点以可和 w_R 尾控制，再让原分母趋向正的 F_R(k)。这不是两条无限 current 配置的全局 TV，也不把固定源的路径常数对所有端点求和。

固定 R 的质量有确定上界
\[
 0\le M_R(C)\le\lambda_R^{-1}\sum_xw_R(x)<\infty.
\]
因此同一个集合函数的一至三次幂可直接由完整记录 TV 传到原无限律。这个上界允许随 R 增长，因为外盒极限先在固定 R 完成。无需预先假设第三矩的尺度一致可积性。逐个 R,k 过限后的数值 1、2、14 仍相同。

原两端点法由根边缘 w_R(k)F_R(k)/V_R 与条件端点 w_R(a)G_c(a,k)/F_R(k) 准确相乘得到；F 因子相消，而条件 current kernels 保持相同。正混合和 Tonelli 给同一原 pair 法的前三矩界，不把端点改为独立抽样。重复端点只抵消奇源，物理根和 vacuum 通道仍保留。

## 4. 接受三集合的同记录控制和二阶尾

Root 接受审票 §5。完整 C 的两色整数记录确定第一色 odd marked component S、第一色 positive marked component T，逐样本有 S subset T subset C。重复 marks 的空 odd graph 仍有 marked singleton。这个确定 pushforward 给三者的联合原法；没有声明三种边缘法相等，也没有对 native 补域擅加 vacuum。

对 E 属于 S,T,C，非负质量的单调性和第三矩给
\[
 E M_R(E)^3\le14,\qquad
 E[M_R(E)^2{\bf1}_{M_R(E)>K}]\le14/K.
\]
使用同一个较大 C 的截断也合法：
\[
 E[M_R(E)^p{\bf1}_{M_R(C)>K}]
 \le14K^{p-3},\qquad 0<p<3.
\]
二、三矩 Hölder 插值的权重为 3-p 与 p-2，故
\[
 E M_R(E)^p\le2^{3-p}14^{p-2},\qquad2\le p\le3.
\]
Root 接受所有 endpoint、正率及根法/pair 法的范围。特别是，第三矩有界只给严格低于三阶的一致可积性；没有证明第三矩本身的一致可积或其增长尺度矩极限。

## 5. 接受原空间尾、平方误差与实际测度矩过限

CT 的空间尾只用于原两端点法。有限 screen 不等式的左侧保留
\[
 (V_{R,H}/V_R)\,\mathcal Q_R^H(C\not\subset Q_{MR}).
\]
先固定 R,M，再令 V_{R,H}->V_R>0 并通过原记录 TV，才得到无限概率的 C_CT/M 上界。不要求 finite variance ratio 对任意外盒有一致下界，不把空间概率推广到任意遥远固定根。CT 的远距 G 上界仅用于其规定的距离至少 R 的范围。

对 p<3，第三矩与该同法 escape 事件的 Hölder 估计是
\[
 E[M_R(E)^p{\bf1}_{C\not\subset Q_{MR}}]
 \le14^{p/3}(C_{\rm CT}/M)^{1-p/3}.
\]
p=2 给 M^{-1/3}，不需要质量和逃逸事件独立。Root 接受这个常数、指数及 R>=R_0、M>=4 的范围。

对实际有限正电流测度 mu_R^E=sum_{x in E}q_R(x)delta_{x/R}，有界 Borel f 的空间截断误差逐样本至多 ||f|| M_R(C) 乘 escape 指示。两个积分乘积的截断差由两个乘积项给常数 2。因此同一原法上每种 E,D 及有符号 f,g 都有原稿所列二阶平方/乘积误差。这里仅是同样本不等式，不把不连续 cube cutoff 直接当作弱收敛测试。

对于已经存在的三测度联合 narrow 分布极限，bounded continuous 测试向量分布收敛，而乘积的 L^{3/2} 界由 E M_R(C)^3<=14 支付，故一、二阶混合期望真正收敛。总质量第三矩在极限中至多 14 由截断/Fatou 给出，不能据之声称第三矩期望收敛。

Root 接受审者对 vague 段落的完整补充核查。旧空间尾加旧一阶质量界已经使三测度 laws narrow 紧；固定 compact 支持及总质量界构成紧集。若同一序列有 vague 极限，该紧性与有限测度法的唯一确定性给相应 narrow 过限；也可用连续空间 cutoff，先作 compact 测试，再用已付二阶尾去除截断。两种说明均核准原短论证，无需修补。紧性是旧输入的标准推论，不是全实尺度唯一极限，也没有把三种正电流测度认作 signed spin field。

## 6. 接受未付接口与来源深度

Root 接受 NSR 已有 native 局部化质量分位的限定：概率虽有固定正下界，其质量门槛仍为 b_0/B_R，既有容量门槛仍含 lambda_R^2/(R^3B_R^3)，不等于固定正容量或 Binder 振幅。新三阶上尾不能控制随机 |S|^{-2} 的近距能量；S subset C 也不能使含随机逆分母的比值单调。

QTM 所用有限符号来自重复四针恒等式及普通 GKS；CTP 不依赖 CJN 的一般高阶 Ursell 单调性。尚未冻结的后继第四阶/全阶探索与另件 NE 条件候选均不是本证明前提。已知 fixed-pair、原 Gram tilted 平均、actual p^{-3} 似然、moving tensor、FK 磁化量与本原 Q_R 电流质量没有被混作一物。

审者实际全文读 FE215、ID260，并完整读 CT1–145 所需证明；没有把 CT 后半平面部分或这些源各自完整审票/接收写为已读。其 NSR、OE 只是指定范围核对；root 自己此前完整 NSR/审票/scope/source 与 OE 的读取不移交成审者的阅读。旧源路径、历史冻结、原作者和审者身份都保持。原主稿中 root 实际来源范围没有因收到新票而扩大。

此次审票之后得到的远端新批次导航属于另件 postfreeze intake，不倒写为 CTP 或 QTM 的前提。本接收保留原全部实 R 的量词，同时不把当前正 Gaussian 探针缩减为原问题的全部测试类。

## 7. 最终处置

CTP 的实际作者现已完整接受这一张准确限定角色的应用审票，零异议、零修订。主稿、freeze、审票和所有直接输入保持原字节；仅新增本接收文件。可在原已授权的自然批次中发布准确闭环，但发布不是新的证明或审票。

原三维临界 Ising 的固定纯幂、所有正实网格唯一场、全部实 Schwartz 混合矩、非 Gaussian、完整 scalar OS/clustering、分离点光滑 Schwinger kernels、规范二点函数及全部有限定义域 Möbius/SCT 协变仍作为合取目标 OPEN，未被证明也未被否定。

没有运行数学模拟、枚举、数值积分、CAS 或旧检查程序。Python 仅通过 uv run --no-project python 用于文件身份核算；工具另用于来源/正文读取和本新记录写入。不改 peer unit、共享规则、旧证明或远端 ref。本接收将在全文回读后单独报告身份，不嵌入循环自身 hash。
