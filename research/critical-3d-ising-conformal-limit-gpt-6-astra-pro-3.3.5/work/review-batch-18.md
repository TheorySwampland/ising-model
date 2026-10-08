# 第十八批报告的完整范围审查

2026-10-08 UTC。Ising 3.3.5。报告作者 root；本次报告审稿人
peer_survey_b。**结论：PASS，初次四处范围修订、晚到 P23 归属和 SH
查询编号/双极限量词均已完成，无待改项。**

审查对象为 [output/batch-18.md](../output/batch-18.md)，最终
27,562 bytes，SHA256
`4fff0fb047a3bf353676eb976d635c5846a40d0bab4b7d49f8496d1811a0674c`，
Git blob `69e9f6850f4e7cbb6691a0adae53eafc9f7f4ce4`。审稿人完整读取初次
报告 §§1–8、回读四处范围修订，又完整读取晚到 P23/SH 整合后的
全部报告，最后回读查询编号和双极限修订并核实际最终身份；未编辑报告。

本审查独立于报告作者，但不是盲审，也不是四篇主稿各自新增的一票
数学独审：本人是 ES 作者、RC 非作者审稿人，MF/TI 在本轮作全文背景
及报告范围阅读，其完整数学独审分别由 C/A 承担。四稿自身的审查
分工如报告所述，未将共同讨论或已保存 PASS 字样代替指定独审。

## 1. 最终主稿与实际审查存在性

| 主稿 | 本次核对的最终 SHA256 | 范围核对结果 |
| --- | --- | --- |
| RC | `14d38bba92010b8840d4bf2ddeedd5c7ce51a0b39abd4e94099b25118a88772f` | 原三维、完整 C、同一既有 SQ、固定 s 与端点对数均保留。 |
| MF | `040679c3fbb5cd93313e2ab46d016a845315ffe6cadcbe0b517fe854f07fb88a` | 完整图有限 pair-Ising 族、两档 epsilon 条件与原 source 规范均保留。 |
| ES | `747423b7d7a5b0bb23a84773360f56cbf6713eab0f66fecd58ee05bbc25e0cb8` | 两个不同 source 法则、同 coloured experiment 内条件 TV 及 fixed-R passage 均保留。 |
| TI | `1aad7c6c22bd7e43002181ee8cf00ea44dd5d0e00bd77b54af6e8db2ad0b3875` | 原 native 微观 trace、独立自旋有限基准与有界源目标的积分界限均保留。 |
| 晚期 SH | `744e28f9d211bec222ee56ec4d2cf1dbb1a5d580a4f526ac21f29cc64b1b42e2` | P23 先有 early-query 界与同一 SQ 包络相接，查询概率仍在 extinction 加权法则下。 |

RC 状态行更新已在其独审中做唯一逆替换：最终 16,021 bytes 精确
逆回已审数学冻结的 15,926 bytes 与旧 SHA256，数学逐字未改。
本次也实际回读了 ES/TI 独审的冻结绑定与结论范围。

初次查看时 MF 正式独审尚在写入，本报告没有在那时取得最终 PASS。
最终核对时该独审已实际存在：21,025 bytes，SHA256
`9b3c08b9a60d9e9963d95bfb0725b6b17202fad572a55bfcadab56b669ade70b`；
其开头明确完整非作者 PASS，绑定上述最终 MF 与实际有限程序。
本审查核对其存在和范围，不宣称重新完整审过 C 的 21,025-byte 独审。

## 2. 定量、模型与归属

**RC。** 报告的 \(E m\ge a_0\)、\(E m^2\le2\)、
\(p_0=a_0^2/8\) 与能量小事件花费 \(p_0/2\) 一致。实际幂数为
\(R^{s-3/2}\sum_{r\le2R}(1+r)^{1/2-s}\)，故固定 \(s<3/2\) 得
\(R^s\) 容量正事件，端点保留 \(\log(2+R)\)。对角没有丢弃。
同一个占据试测度在实际 F 核下使 \(F_iF_j,V\) 抵消，得到的是
\(2\lambda^{-2}\sum w_iw_jG_{ij}^2\)，不能把一次 G 的较弱核界
移给它。报告没有把容量下界提升成 native 下界或极限集合维数。
SQ 仍是先前确定的选定列表，不是任意坏尺度的保持性提取。

**MF。** 两种质量的 W3、Gaussian 全矩和 \(P(S=C)\to1\) 使用
\(\varepsilon_n\to0,\ n\varepsilon_n^2\to\infty\)；全过程另要求
\(n\varepsilon_n^3\to\infty\)。\(q_i=1/\chi_n\)、\(V_n=n\chi_n\)
和 source spectral reference 等于 Exp(1) 的归一化正确。报告准确
保留 \(\kappa_n=8/(n\varepsilon_n^3)\)、后验 W1 平方在期望内的
全时间 supremum，以及无权 source covariance 积分
\(\kappa_n+6\sqrt{\kappa_n}\)。第三矩由 DE 正项与显式
\(J_3\to0\) 支付，而非仅凭第三矩有界。发散熵仍是该模型族的
microscopic 熵。3.3.4 先有的固定耦合路径质量反例保留归属；
完整图不被称为原三维临界 SQ 反例。

**ES。** 原正 response 恒等式归于 3.3.1 SE/KS。新扇区结论的
\(c_4=3-2\delta\)、\(\mathsf Q_4(K)=(2-2\delta+l)/c_4\)、
\(\mathsf Q_4(K\cap\mathcal A)=l/c_4\) 及条件 TV 比值均与主稿一致。
正常 stop 的路径与另一分量未查询路径分别支付两向 sector 排除。
报告不对 coloured K 直接使用只适用于 total record 的 switching。
\(\delta<1\) 的条件化范围、\(\delta\to0\) 才有的极限、
extinction 加权原桥 law 中的比例逃逸与未加权 law 的区别均保留。
这些正 response 不被包装成正 original native collision。

**TI。** 两倍条件熵中的因子二、自然对数以及允许无穷值正确。
\(\int\sum q_i(m_i^+-m_i)^2\) 与 NPG 的
\(\int\sum q_i(a_i^F-c_i^F)^2\) 明确分开。源倾斜只作用于 fresh spin，
几何 law 不随参数重抽；真实两-filtration 漂移和负的初始项
\(-J_F(0)\) 均保留。独立自旋例的 \(1/n\)、\(4/n\) 与
\(2\log2\) 常数是解析端点结论，未伪装成数值时间积分。

NPG/AS、MS/SL、NW/DE、SQ、SE/KS、SR 和 PC 的先有结果在报告中
作为已注明输入；本批没有因重新组合而重新申领其原定理。原题的
固定纯幂、全实 mesh 唯一场、严格非 Gaussian 幅度及完整特殊共形
量词没有被四份较窄定理替代。

## 3. 四处已支付的报告修订

初次完整审查要求并已回读确认：

1. §3.2 补上 \(\operatorname{Cap}_s(\varnothing)=0\)，覆盖可能为空的
   \(C\cap B_R\)。
2. §3.3 的 Rayleigh supremum 明确 \(b\ne0\)，排除零向量的 0/0。
3. §6 的源 Fisher/端点段限定固定 R、与 U 无关的有界自旋目标 F，
   对应 TI7–12 的实际范围。
4. 将“有效的一般下界仅为”改成“这里得到的一般下界为”，没有
   声称展示的 reverse-triangle bound 是唯一可能下界。

这些是报告自含范围及定义修订，没有改变任何已冻结主稿。

## 4. 实际计算与安全叙述

读回三个已保存 stdout 并核其报告计数：MF 为 6 fixture、140 spin
atoms、33,930 parity candidates、31,375 五类 candidates；ES 为
4 fixture、756 compressed candidates、3,912 合法四标记 atoms；
TI 为 4 个 n、12 posterior fixture、1,410 有理等式。候选枚举数
没有被改写成全部合法 records。MF/TI 各一次作者运行，ES 两次作者
运行，共三程序、四次作者执行；RC 纯解析。身份计算和本次静态
stdout 阅读均不增加数学运行数，本报告审查未复跑程序。

另全文读回 `input/batch18-restart-audit.json`，核对报告中的 main、
root/research/owned tree、411 blob/6 目录、旧 385 文件与可见活动
范围。此处核的是已记录只读审计与报告一致，不是本审稿人重新
执行一轮并发审计。报告明确旧后台停止没有得到证明，旧未发表
内容没有恢复；同 unit 树门控和 expected-parent 更新才是写入
保护。报告亦不预先声称 commit 或发布成功。

本次检查不替代 root 随后的最终来源整合、链接、兄弟树保护与远端
CAS/读回；这些操作若尚未执行，不能从此报告 PASS 推断已经成功。
在本文绑定的最终文本中，没有发现剩余的公式、假设、归属或成果
范围夸大。

## 5. 提交前晚到 P23、SH 与最后量词的检查

初次报告范围核对之后，root 刷新发现 3.3.1 的 P23 已在
`4825e9fab40d862f52de04ed085cb2b318fd624c` 发表。本审稿人随即暂停
原范围审稿的最终采用，完整读取 `ns-marked-extinction-localization.md`
ME1–33，blob `f11045beddaf1d943b3d9d513d5c3c92d28e0863`，并核读
`review-p23-marked-island.md` 的 marked 主证审查 §§1–5 及最终 §11。
其 FI 部分仅作关联背景，没有新读 FI 主稿或独立采用其定理。
这一区分不妨碍报告另按实际 FI 读者的记录引用；该完整阅读不
归到本审稿人名下。没有执行 P23 checker。

ME10–12a 已先发表 expected-extinction 的四标记边缘对 cross-Wick
测度的 domination、精确缺失质量 \(2\delta-l\) 及归一化边缘 TV
上界 \((2\delta-l)/2\)。ME17 已写明 KS first-killing kernel。
报告 §5.1 正确将一般渐近替代配对解释归为同行先发与本批同期独立
推导的重合部分，没有倒填成 ES 起草前已读输入。ES 保留的精确
joint coloured sector 分解与条件 TV 值属于不同完整记录结论；
其参照 \(\mathsf Q_4\mid B\) 不等于 ME 的四标记参照 \(\Xi/2\)。
逐桥响应比逃逸也没有与 ME 的 query-horizon 逃逸混为一谈。
ES 作者稿数学未改，其独审新增 §7 的晚到归属已回读。

本审稿人完整读取并复算 SH1–7，作者对象 7,890 bytes，SHA256 为
表中 `744e28f9…`。ME28 给原 \(\mu_R\) 的早期响应预算；同 SQ 的
\(G(z)\le C\lambda_RR^{-3/2}(1+|z|_\infty)^{-3/2}\) 在
\(|z|_\infty\le2R\) 有效。对 \(1\le n\le R\) 逐壳求和，含
\(z=0\)，独立得到
\[
 \chi_{2n}/\lambda_R\le C((n+1)/R)^{3/2}.
\]
这精确支付报告新增的同 SQ \(n_R=o(R)\) 窗口；不需要
\(\delta_R\to0\)。后者仅在将预算除以
\(m_R=2-2\delta_R+l_R\to2\) 以及推出晚期总响应趋二时使用。
P23 的 all-real \(o(R^{2/3})\) 与 SH 的 restricted-SQ \(o(R)\)
在报告中并列保留，没有交换全尺度量词。

报告最后修订已明确选中查询的一基编号 \(j=k+1\)，并写出
\[
 \lim_{u\downarrow0}\limsup_{R\to\infty\text{ 沿指定缺陷趋零 SQ 子列}}
 \widehat\mu_{1,R}\{j/R\le u\}=0.
\]
这个量词不是 \(j/R\to\infty\)，不是其紧性或极限存在性，也不是
原未加权停止时间的概率下界。原报告的笼统近零表述已被这项
精确双极限取代。

正式 SH 非作者独审现已实际存在，SHA256
`20973d299c9503f02e2d9a888dc50e4e982c6fa05889921e7111eb06fddd7b0d`；
回读其开头完整 PASS、作者绑定及实际来源范围，确认它是 C 的
独立审查，没有将本文对报告新增推论的核对再计作主稿独审票。
SH 未添数学程序或执行，报告的三程序/四作者执行总数继续准确。
晚期数学 intake 截止上述 P23 commit；本审查不要求继续追踪新 peer
发表。随后的远端刷新只承担既定并发保全和发布读回责任。
