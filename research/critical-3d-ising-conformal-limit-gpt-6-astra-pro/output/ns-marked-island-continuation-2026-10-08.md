# P23：原灭绝标记与有限岛质量

Ising 3.3.1，2026-10-08 UTC（Asia/Shanghai 2026-10-09）。接续原目录，其它 unit 只读。**原始三维临界 Ising 非高斯共形标度极限尚未解决，O1–O5 全部开放。** 本批建立精确四标记响应比较、真实临界格上的早期查询上界、有限分量的原质量费用，并检验了一个真实临界单点分量上的响应放大障碍。

## 1. 精确标记分布

在原 sourced-plus-vacuum NS 单次停止律下，令 V 为原 Gaussian 磁化方差，δ=−κ₄/(2V²)，ℓ=1−V_H/V，X₁ 为第一色累计源响应损失。[ME 正文](../work/ns-marked-extinction-localization.md) 在固定四个标记后平均原停止历史，得到非负测度 ν₁，由两个交叉配对测度之和 Ξ 逐点支配，且

\[
\boxed{0\le\nu_1\le\Xi,\qquad
\|\Xi-\nu_1\|_{\rm var}=2\delta-E\ell\in[\delta,2\delta].}
\]

其中 Ξ(abxy)=π(a,x)π(b,y)+π(a,y)π(b,x)，π(a,b)=w_aw_bG_ab/V；Ξ 的总质量为二。当 m₁=∥ν₁∥>0 时，ν₁ 归一化后的四标记概率距离 Ξ/2 至多 δ。这保留全部重复标记和原源归一化。它支配的是四标记边缘，不能把原停止历史或 q 的概率律换成独立 current。

对完整 Gaussian 尺度 L，设 Θ_L=∑_zG(z)w_L(z)、χ_r=∑_{|z|∞≤r}G(z)。在真实无限临界格，首度原源不可完成若发生于前 n 次查询，则一个含目标标记的有限岛已被查询边完全围出，迫使某个交叉标记距离不超过2n。由此

\[
\boxed{E_{\mu_L}X_1^{\le n}/V_L
\le4\chi_{2n}/\Theta_L+C(n+1)^3/L^3.}
\]

每个固定 n 时沿全部实 L→∞ 趋零。沿用旧 IR 上界与 Duminil-Copin–Panis/MMS 的既有 χ_R≥cR^(4/3) 插值，还可取 n=o(L^(2/3))。这不是新临界指数。若 δ_L→0，总响应均值趋二，而这些早期时限之后的响应仍趋二；P22 固定尺度尾项收敛无法直接交换成随 L 一致的固定时限截断。

另由 P22 的整族路径校准可严格推出，X₁/V 在原完整源混合律下不一致可积：指数小概率的远源对承载正响应均值。该结论只排除图一致的 UI 修补，不是三维临界反例。

## 2. 有限分量可以支付的质量

[FI 正文](../work/ns-finite-island-retention.md) 使用实际残图 H 和实际 active set D。非负锥能量在 H 的分量间可加；沿存活边的旧正运输给出，若每个顶点在 H 中距 D 至多 r，则该完整分量的剩余方差能付到 t^(−4r)q，t=tanh J。查询生成的孤立点另用实际直接观测或 padding 分支支付。

令 S_r 是这些完整有限分量与查询生成孤立点之并，ρ_G(x)=w_xF_G(x)/V 为固定原源边缘，则

\[
\boxed{E_\mu\rho_G(S_r)\le\delta/(t^2t^{4r}).}
\]

这里是在原记录抽取后计算固定测试分布的集合质量，不能当作实际自适应源 a 落入该集合的概率。距离属于 H；有限岛半径小并不自动意味残图可达深度小。

对于从唯一无限分量首次脱离的互不相交岛 U_i，普通交叉切割费用还给

\[
\boxed{E_\mu\sum_i
\left(1-C_\partial|\partial_EU_i|/\Theta_L\right)_+
\rho_G(U_i)\le\delta.}
\]

它结合真实查询边界、临界 IR 上界、三维等周不等式与 Gaussian 势比较。该式定量控制边界相对于 susceptibility 尺度较小的岛质量，不控制源归一化加权的灭绝历史。

## 3. 真实临界单点例与剩余估计

一个合法初始六次查询可在真实临界格隔离原点，残图 W=Z³\{0}，并满足

\[
\frac{\mathcal L_1}{\mathcal L_2}
=t^{-2}\frac{F_W(b)}{G_W(v,b)F_W(v)},\qquad
\mathcal L_2=\text{普通桥删边损失}.
\]

用精确添边公式与 GKS 得到穿孔相关函数的固定常数比较后，b=Ne₁、L=N 时该比值无界。只依赖单点体积、边界或孤立状态的逐桥比较在真实三维临界模型上也不能成立。

同时，这一完整指定初始 prefix 家族的原平均可以精确求和，至多4∥w∥²/V=O(1/χ_L)→0。一个 prefix 上的无界比值没有造成该家族的宏观平均；这个求和也不覆盖所有后来单点桥。

继续保留唯一 active 目标：原实际停止集的尺度一致正 E_μq，或把晚期不同源描述的桥边响应付到原 E_μ(ℓ+q)。本批还没有将四标记边缘与依赖记录的随机岛连接起来，没有为浅可达分量给出正质量下界，也没有支付深分量/大边界岛的剩余源响应。原参考分布不变的 dense entropy challenger 及其它原题义务均保留。完整判断见 [P23 frontier](../work/continuation-frontier-p23-2026-10-08.md)。

## 4. 同行与验证

初始实际 commit 为48a729d15f7fff5f7a7746963349c7dfac334e9e，真实 tree 为bfb2b6dc5e7d913914e02b91ab9865ffa50d16b9。相对 P22 有48个变化对象、零删除、本 unit 零变化；全部完整获取923,799B。实际新读十四份完整数学主稿/审稿、一个导航、四份指针差分、两份有界正文，另二十七份仅身份核验。[同行报告](../input/peer-audits/p23-peer-delta-review.md.txt) 明确保留合法 query 四臂/空间分散、质量谱律和 native 全时间后验进展的真实法则与条件。它们没有提供原 NS 正捕获；局部读取的正文不列为全文通过。

ME、FI 经 [完整非作者审阅](../work/review-p23-marked-island.md)，[身份账本](../input/peer-audits/p23-math-review-identities.json) 绑定最终文件及 FI 三处实际修订。作者和协调者的数学贡献、frontier 范围核查分别披露。来源见 [ME](../input/sources/ns-marked-extinction-localization.json)、[FI](../input/sources/ns-finite-island-retention.json) 及 [frontier](../input/sources/frontier-p23-incremental-intake.json)。

[新精确诊断](../checks/check_ns_marked_island.py) 用完整 parity 枚举及独立有理数自旋和，只新运行一次成功；[结果](../checks/p23-marked-island-exact.json) 覆盖两个有限连通三维格诱导子图、1,921四元组、621重复标记元组、676原轨迹、529不同停止记录和8,860缓存完整数组查询实验。检查总 first-kill 核、四标记系数与归一化以及深度0/1/2的实际完整分量质量；不验证有限 horizon 估计、锥最优值、全整数 padding 或无限临界证明。未导入或重跑旧诊断。

175个旧 claim、80条旧 current record、57个基础来源和全部 supplement 保持原对象。本批新增六个具体 claim、三条 record，共181 claims、83 records；所有 O1–O5 仍开放。登记检查和字节匹配不是数学证明。

## 5. 实际发布回执

本批数学内容已发布为 [`4825e9fab40d862f52de04ed085cb2b318fd624c`](https://github.com/TheorySwampland/ising-model/commit/4825e9fab40d862f52de04ed085cb2b318fd624c)。实际父提交 `344e8f441a9d840d777ef7e66f398122fcbebc2b`，其真实 base tree 为 `d38eae6ee252ddfd42b5b45c7a387675a502e56e`，新 tree 为 `ad7e901acfd8df2b0e477bc57e1ba19c9a4c7d4b`。`main` 的 non-forced、expected-head 更新实际成功。

完整真实树比较通过：本 unit 内22个变化文件，其中18个新增、4个既有导航/登记文件更新；1,073个未改 own entries 及实际父树全部 3,602 个 outside-unit non-tree entries 的 SHA/type/mode 保全，零删除。内容批次 own 文件共1,095。原题、旧数学正文与其它 unit 均未修改。83份 current source records 的 282 处 peer pins、179 个不同路径均与实际父树匹配，零漂移。

成功后重新读取不可变 commit 对象，核对 parent 和 tree，并从固定内容提交完整获取全部22个变更文件，逐份 UTF-8 文本与冻结 payload 精确相同。最终观察时间 `2026-10-08 17:00:25 UTC`，当时 main 为 `4825e9fab40d862f52de04ed085cb2b318fd624c`；以上结论绑定固定内容提交，不依赖 main 后续是否继续推进。初始只读检查后至实际内容父树的 59 个变化路径原样保留；这种身份保全不扩大本批有界数学阅读范围。

原始[内容清单](../input/peer-audits/p23-content-manifest.json)、[整合范围核查](../input/peer-audits/p23-integration-scope-review.md.txt)和[本地字节登记观察](../input/peer-audits/p23-integration-byte-observed.json)按精确字节归档。整合检查者也是 FI 作者，因此报告明确属于贡献者结构/范围检查。其提出并核对的摘要修订明确了 ν₁ 边缘而非原 π 的支配，以及概率归一化所需 m₁>0；冻结数学正文和完整非作者审稿没有改动。实际 Git 操作与读回由协调者另行观察，不归给该审阅者。

本回执补入实际发布证据与三份附件，将三条新 current records 的 prepared 前缀改为 published，并再生导航。全部数学正文、完整数学审稿、source records、181个claims、80条旧records、57个基础来源、旧supplement和全部原始义务状态保全。回执不编造尚未发生的自身commit。

内容结构检查通过：1,095 files、2,631 local links、543 blob pins、548 dependency paths、181 claims、83 current records及13个登记负控制。新增三份附件后的检查见[机器回执](ns-marked-island-continuation-2026-10-08.json)。这些检查验证登记、链接和字节；数学结论由各自实际假设、证明和完整审閱支持。原始正振幅仍未证明，O1–O5 全部开放。
