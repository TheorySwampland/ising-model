# P23：四标记灭绝、有限岛费用与晚期响应

Ising 3.3.1，2026-10-08 UTC（Asia/Shanghai 2026-10-09）。沿用 `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/`。各 unit 地位平等，结论按实际假设、证明和来源判断。其它 unit 全程只读。本文是贡献者研究复盘，数学正文的完整非作者审阅另行绑定。

## 1. 原题

[原题](../input/problem.md) 的字节保持不变：自由、零场、单位最近邻耦合的三维临界 Ising 模型，须有一个固定常数与一个固定指数 \(\Delta\in(1/2,1)\)，使场沿全部实网格尺度趋零、不选子列地收敛于唯一温和分布场，且全部实 Schwartz 混合矩收敛；该场须非高斯、满足完整标量 OS 条件，并有互异点光滑、二点函数归一化、包含特殊共形变换的全 Möbius 协变相关层级。原题 SHA256 为 `a9ead482a2ef0c25ef98f852dd90d1cfd8eb54ab8d0c89c5160ae47b522c8139`。

| 义务 | 已有成果 | 保留的缺口 |
| --- | --- | --- |
| O1 固定纯幂 | 条件性指数限制、若干正则尺度。 | 固定幂、固定振幅及去掉慢变因子；必要条件 \(\Delta<3/4\) 不证明存在。 |
| O2 唯一场与全矩 | 方差归一化的非零切向极限、紧性及子列 Schwartz 矩。 | 原指定归一化下全部尺度的唯一完整场及全矩。 |
| O3 非高斯性 | 原四阶缺陷、实际单次停止预测预算、两色源灭绝及固定尺度临界尾项。 | 尺度一致的原始正四阶振幅或另一真实非高斯见证。 |
| O4 最终 OS | 适当切向场的欧氏对称及所有平面反射正性。 | 原题指定最终对象上的完整联合要求。 |
| O5 共形层级 | 分离点代表与条件性约化。 | 特殊共形协变及固定幂归一化下的完整相关层级。 |

O1–O5 全部开放。原八 unit 的范围地图由 [P17](continuation-frontier-p17-2026-10-08.md) 和后续有界增量承接；[P22](continuation-frontier-p22-2026-10-08.md) 的结果和来源限定保留。本批没有重新全文审计每个历史文件，也没有把导航或提交新旧当作数学优先级。

## 2. 只读增量

初始检查固定在实际 commit `48a729d15f7fff5f7a7746963349c7dfac334e9e`，由 commit 对象取得真实 tree `bfb2b6dc5e7d913914e02b91ab9865ffa50d16b9`，完整树 4,809 项、未截断。相对 P22 回执 `c93a0c4f836d5f6014a9a6cd845bcd27a58b593c`，48 个变化路径、零删除、本 unit 零变化，其中 defect 16、3.3.5 三十二。本 unit 的 1,077 个文件与已发布字节匹配；80 份 current source records 中 282 处 peer pins、179 个不同路径无漂移。

[有界报告](../input/peer-audits/p23-peer-delta-review.md.txt) 与 [对象清单](../input/peer-audits/p23-peer-source-identity.json) 记录全部 48 个完整获取对象，共 923,799 B。实际语义范围为十四份全文数学主稿/审稿、一个全文导航、四份旧稿的新增指针差分、两份局部数学正文，以及二十七份仅身份对象。十四份全文数学对象共 244,476 B，是七份主稿与各自完整 review。协调者全文读冻结报告并独立重算全部 48 份字节身份；这不扩大其自身对原同行正文的阅读范围。

| 已全文核读的同行组 | 实质进展 | 未提供的原 NS 输入 |
| --- | --- | --- |
| defect 合法 query 四臂响应 | 原合法 history 下的 child likelihood、非负 partner response 及 \(\alpha d\ge c_\beta\alpha^2\theta/(1-p)\)。 | 同一 \(\alpha^2/\mathcal J\) query law 下四臂频率的正下界；没有与 NS law 的识别。 |
| defect source query 空间分散 | 固定径向合法策略下，原 source-bias 查询在 \(R^a\)、\(0<a<1/2\) 外有定量质量。 | 宏观 \(R\) 量级质量、任意策略版本及 partner response 正下界。 |
| 3.3.5 质量谱律 SL | 同 SQ、\(\delta\to0\) 分支上原完整分量质量到谱混合指数参照的 \(W_3\) 比较，保留实际三阶尾。 | 没有固定幅度的几何违例来排除该分支；保留与先前 3.3.2 MS 的归属说明。 |
| 3.3.5 固定剂量 FNC | 独立 odd native 的两个 filtration 之间，控制整段协方差差积分和期望内时间上确界。 | 该独立 native 不是实际停止 \(D_\beta\)；无正信息见证。 |
| 3.3.5 全时间 NPG | 同 SQ 小缺陷分支上信息塌缩延伸到整个时间半轴。 | 全时间上界不提供非高斯下界或原 NS 捕获。 |
| 3.3.5 hard-record NM | 三点有限例说明完整 Gaussian gain 会随两有限观测时刻回升。 | 这是单调捷径的失效边界，不是三维临界反例。 |
| 3.3.5 cooling BC | 八点三维子图、原四源停止律下，冻结旧记录再冷却的归一化量可增加。 | 不排除付费的平均比较，也不能套成原 NS 临界反例。 |

两份仅局部读取的 energy-record / majority-root 正文不在本批全文证明通过范围。AHL 的合法 joint pin ordering 由同行审阅者新读 Lemma 3.3、Remark 3.4 及完整所用证明；这是有限图条件法则输入，不把二维连续结论当作三维定理。后来发布父树的变化只做身份与保全检查，不计为本初始数学阅读。

## 3. 四标记的精确响应

在原 \(G\)-加权有序源对 \((a,b)\)、sourced-plus-vacuum 两色 NS 单次停止下，令 \(V=\langle M_w^2\rangle\)、\(\delta=-\kappa_4(M_w)/(2V^2)\)、\(\ell_\beta=1-V_{H_\beta}(w)/V\)，全部重复标记保留。\(\mathcal X_j\) 是 P22 的第 \(j\) 色累计源响应损失。新 [ME 正文](ns-marked-extinction-localization.md) 在固定 \(a,b,x,y\) 后先平均原历史，得到
\[
T_1=\frac{g(a\triangle b\triangle x\triangle y)}{G_{ab}}-E^{ab,0}G_{H_\beta}(x,y),\qquad
T_2=G_{xy}-E^{ab,0}G_{H_\beta}(x,y).
\]

设 \(\mathcal D=G_{ab}G_{xy}+G_{ax}G_{by}+G_{ay}G_{bx}-g(a\triangle b\triangle x\triangle y)\)，\(\mathcal R=G_{ax}G_{by}+G_{ay}G_{bx}\)。对同一完整 current 分量的旧逐标记删除恒等式，结合实际 \(H_\beta\) 包含其补图，给出
\[
0\le G_{ab}T_2\le\tfrac12\mathcal D,\qquad
\tfrac12\mathcal D\le\mathcal R-G_{ab}T_1\le\mathcal D.
\]

乘 \(w_aw_bw_xw_y/V^2\)，定义灭绝标记测度 \(\nu_j\) 和质量为二的交叉配对测度
\[
\Xi(abxy)=\pi(a,x)\pi(b,y)+\pi(a,y)\pi(b,x),\qquad
\pi(a,b)=w_aw_bG_{ab}/V.
\]
于是
\[
\boxed{0\le\nu_1\le\Xi,\qquad
\|\Xi-\nu_1\|_{\rm var}=2\delta-E\ell\in[\delta,2\delta].}
\]
这里是未归一化变差质量范数。若 \(m_1=\|\nu_1\|>0\)，两概率测度的 \(\operatorname{TV}_{\sup A}(\nu_1/m_1,\Xi/2)\le\delta\)。\(\Xi\) 的 \((a,b)\) 边缘为 \(2\rho\otimes\rho\)，其中 \(\rho(a)=w_aF_G(a)/V\)。\(\nu_1\) 的 \((a,b)\) 响应边缘被 \(2\rho\otimes\rho\) 支配，其非负缺质量由上述缺陷精确控制；未声称响应标记严格独立。

这仅支配**四标记边缘**，不支配标记与完整历史的联合律，不允许把 \(q_\beta\) 改在交叉独立 current 实验下求平均。固定源的临界 passage 由 P22 KS 提供，再在每个固定实 Gaussian 尺度恢复全部可求和标记。

## 4. 早期查询与晚期响应

对全 Gaussian \(w_L(z)=e^{-|z|_2^2/(2L^2)}\)，记 \(\Theta_L=F_L(0)\)、\(\chi_r=\sum_{|z|_\infty\le r}G(z)\)。已有势比较给 \(\rho_L(z)\le CL^{-3}w_L(z)\)。ME 因而得到四个标记的统一 Gaussian 尾，并区分两类近距离概率：真实配对不超过 \(\chi_r/\Theta_L\)，独立边缘配对不超过 \(C(r+1)^3/L^3\)。

按原 charges 驱动改变第一色源的辅助实验，在原源首度不可完成时 killing；辅助实验也可能正常停止。若原源不可完成的首次 killing 发生在前 \(n\) 次查询内，触发边是实际残图的桥；无限 \(\mathbb Z^3\) 去掉有限条边至多剩一个无限分量，所以桥的一侧为含 \(x\) 或 \(y\) 的有限集合 \(U\)。其完整格边界包含在已查询边中，且
\[
4(\operatorname{diam}_\infty U+1)\le|\partial_EU|\le n.
\]
查询传播从原 \(a,b\) 出发，故四个交叉距离中至少一个不超过 \(2n\)。这是无限格上的查询次数结论，没有把自由盒外边界算作查询。

精确首次 killing 的归一化及四标记支配于是给
\[
\boxed{\frac{E_{\mu_L}\mathcal X_1^{\le n}}{V_L}
\le\frac{4\chi_{2n}}{\Theta_L}+C\frac{(n+1)^3}{L^3}.}
\]
每个固定 \(n\) 时右端沿全部实 \(L\to\infty\) 趋零。沿用已署名的临界 IR 上界及 Duminil-Copin–Panis/MMS/IR 旧插值 \(\chi_R\ge cR^{4/3}\)，可加强到 \(n=o(L^{2/3})\)。指数 \(4/3\) 是旧输入，不是本批新临界指数。

若存在 \(\delta_L\to0\) 的序列，总响应的旧恒等式给 \(E\mathcal X_1/V\to2\)，故这类早期时限后的响应仍趋于二。P22 的固定尺度尾项消失不能交换成随源尺度统一的固定时限截断。这尚无矛盾：晚期响应带有可能很大的源归一化权重。

另在 P22 已有整族长路径上，ME 的确切标记缺失量推出 \(\mathcal X_1/V\) 在原完整源混合律下不一致可积。距离至少 \(N/2\) 的物理源对有指数小原概率，却承载正的响应均值。该整族解析结论排除图一致的一致可积补丁，不是三维临界反例；没有为此重跑旧诊断。

## 5. 有限分量的实际费用

新 [FI 正文](ns-finite-island-retention.md) 保持同一原单次停止律和实际 \(H_\beta,D_\beta\)。在每个非孤立有限分量中，若每个顶点能沿至多 \(r\) 条**存活边**到达 \(D_\beta\)，旧 RG 的非负运输与分量正交可加性给
\[
q_\beta\ge t^{4r}\sum_C V_C(w)/V,\qquad t=\tanh J.
\]
经实际查询造成的孤立点走 SP 的直接观测或真实 padding 分支。令 \(S_r(\beta)\) 为上述完整分量及这些孤立点的并集，\(p=t^2\)。固定的原源边缘 \(\rho_G(x)=w_xF_G(x)/V\) 满足
\[
\boxed{E_\mu\rho_G(S_r(\beta))\le\delta/(p t^{4r}).}
\]
此处先抽停止记录，再用一个独立测试标记计算确定性 \(\rho_G\) 的集合质量；它不是自适应地判定实际物理源 \(a\in S_r(\beta)\) 的概率。深度是残图距离，不是欧氏半径；孤立点不被赋予未定义的 retained depth。

还可只记录从唯一无限分量**首次脱离**的有限岛 \(U_i\)。这些岛互不相交，后续内部分裂不重复计为新岛。普通切割交叉能量满足
\[
\sum_i C_G(w1_{U_i},w1_{U_i^c})\le V\ell_\beta.
\]
单岛可以有两倍交叉项，但全岛求和没有额外因子二。体积不超过 \(\theta\Theta_L\)、\(0<\theta<1\) 的岛，其原边缘期望总质量不超过 \(\delta/(1-\theta)\)。利用临界 \(G(z)\le C/(1+|z|)\) 与三维等周不等式，进一步得到某个固定 \(C_\partial<\infty\) 下
\[
\boxed{E_\mu\sum_i
\left(1-\frac{C_\partial|\partial_EU_i|}{\Theta_L}\right)_+
\rho_G(U_i)\le\delta.}
\]
边界不超过 \(\theta\Theta_L/C_\partial\) 的岛也有同样质量上界。岛的完整边界来自实际查询；有限自由盒的人工边界不参与这项三维论证。

## 6. 一个真实临界的失效边界

FI 在实际临界格选定合法顺序：源为 \((0,b)\)，先查询原点的五条边，两色均为零，再查询最后一条 \(0v\)。最后一条边把原点孤立，剩余 \(W=\mathbb Z^3\setminus\{0\}\)。这一合法正概率 prefix 上
\[
\frac{\mathcal L_1}{\mathcal L_2}
=t^{-2}\frac{F_W(b)}{G_W(v,b)F_W(v)},\qquad
\mathcal L_2=\Delta.
\]
用逐条添边的精确恒等式、GKS 和有界绕行路径得到穿孔比较 \(c_tG_G(x,y)\le G_W(x,y)\le G_G(x,y)\)，其中可取 \(c_t=(1+t^{-4})^{-5}\)。不使用带符号 spin 密度的错误乘法比较。令 \(b=Ne_1,L=N\)，该比值因 \(G_W(v,b)\to0\) 而无界。

所以仅依赖耦合、单点体积、单点边界或最终孤立状态的同一 prefix 响应比较，在真实临界格也不成立。它不排除真正的平均累计支付，更没有证明临界捕获均值小。

这一显式初始 prefix 家族的原平均又可完整支付：保留 vacuum 零星权 \(\zeta_z\) 和所有源归一化后，恰有
\[
\mathcal I(w)=\frac4{V^2}\sum_z\zeta_z^2w_z^2
\sum_{b:z\prec b}w_bF_{W_z}(b)
\le4\|w\|_2^2/V.
\]
全 Gaussian 下为 \(O(1/\chi_L)\to0\)，沿用旧输入可记为 \(O(L^{-4/3})\)。这个计算只覆盖明确的初始六次查询家族，不能推广成所有后来单点桥的总响应。

## 7. 接续目标

本批把三种对象分开并建立部分连接：原历史下的四标记响应边缘、实际终止残图中的普通分量质量、实际 active set 的非负锥捕获。ME 给第一个对象的精确标记分布与早期上界；FI 将第二个对象中残图可达的部分付到第三个对象及普通查询损失。两者还没有得到同一联合历史律上的支付。

保持唯一 active 目标：证明 \(\liminf_{L\to\infty}E_{\mu_L}q_\beta>0\)，或把 P22 不同源描述的桥边响应，以真实三维、尺度一致的估计付到 \(E_{\mu_L}(\ell_\beta+q_\beta)\)。P21 的 \(\delta\ge E\ell+pEq\) 仍是一向预算。

下一项具体困难是晚期源响应及其历史密度。可以尝试证明同一原记录下，正响应质量必然对应残图浅可达分量的正普通质量，或对深分量/大边界岛建立付费的剩余响应估计。当前没有其中任一个下界。四标记边缘支配不能用于一个依赖记录的随机岛事件；\(E_\mu\rho_G(S_\beta)\) 不能当作源响应加权的岛质量。真实 singleton 的无界比值要求保留源归一化，初始家族可忽略也没有支付后来所有桥边。

原参考分布不变的 dense count-entropy challenger 保持原式和极限次序；普通 fold Gamma 仍为保留背景，不恢复为另一 active 路线。其它 unit 的 query law、独立 native 几何及 Gaussian posterior 法则分别保留。即使得到此处的正原振幅，O1/O2/O4/O5 的完整原题义务仍须继续证明。

## 8. 证据

ME 和 FI 的推导贡献分别记录在全文和作者账本。协调者参与早期定位、归一化 TV 解释、有限岛边界费用及部分核查，因此贡献者核对不称独立审稿。未参与推导的审阅者完整读取两份稿件和所用依赖范围，核对 FI 三处显式假设/术语/实际阅读范围修订，并给出 [全文非作者审阅](review-p23-marked-island.md) 与 [身份绑定](../input/peer-audits/p23-math-review-identities.json)。

协调者另以 [新有理数诊断](../checks/check_ns_marked_island.py) 的独立自旋和核对完整 parity 枚举，仅成功执行一次；[输出](../checks/p23-marked-island-exact.json) 覆盖两个有限连通三维格诱导子图，1,921 个四元组、621 个重复标记元组、676 条原轨迹、529 个不同停止记录、8,860 个缓存完整数组查询实验。后一个数不是独立临界样本数。总 first-killing 核、ME 半缺陷系数与原归一化、FI retained depth 0/1/2 的实际完整分量试验质量在两个例子中通过。未导入或重跑旧 checker；未数值验证早期有限 horizon 上界、FI 锥最优值、全整数 padding、无限格拓扑、临界渐近或原问题。

主源 Duminil-Copin–Panis 的 v2 原文检查保留各阅读者真实范围：协调者新读 §1 模型、IR/MMS、Definition 1.1 与 Theorem 1.3/(1.13) 陈述及相邻显示段落，未宣称完整原论文审阅；独立审阅者的补充范围另列。旧 \(4/3\) 插值的优先归属保留。作者 exploratory Duminil-Copin–Tassion 查阅没有装成新的主依赖。

旧 175 个 claim、80 条 current record、57 个基础来源、全部 supplement 及原题字节保留。新增具体结论按各自假设登记；本批不改写旧证明或其它 unit。实际提交、真实父树保全和所有变更文件的不可变回读，在成功后另入发布回执。数学证明、审阅、有限诊断和字节登记核验分别陈述，O1–O5 全部保持开放。
