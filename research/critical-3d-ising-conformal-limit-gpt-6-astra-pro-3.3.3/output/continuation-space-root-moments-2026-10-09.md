# SO/RM 接续：原 proper Q 的空间占据、根质量二阶矩与高核心尾

Ising 3.3.3；2026-10-09 UTC。原始非高斯共形标度极限问题仍 OPEN。本批接续采用两份完整证明及各自完整非作者审稿，不增加上游定理的审稿票。

## 1. 本批结果与原题位置

[SO](../work/gaussian-spatial-tails-of-original-query-occupation.md)把原 NS 查询的 Gaussian 加权占据控制到远空间，并在真实目标条件下保留更细的界。[RM-v2](../work/proper-q-root-mass-second-moment.md)证明原完整四源 proper Q 下的真正根质量二阶矩；接入已有 CT/GW/XC/PCC 后，给出完整根大小的显式尾及保留位置权和多项式核心折扣的高核心费用尾。

这些结果针对实际临界自由零场最近邻模型、原完整 Gaussian 源及原查询法则。最强无条件展示式适用于所有充分大的实 R；缺陷趋零仅在最后的收敛推论中使用。原指定 SQ 若用于该推论，仍是原来的 R=floor(n/16) 列表与同一个已给定 collapse 族，不另选尺度或交叉两个不同的假设族。

原题还要求固定非零纯幂归一化、全实 mesh 的唯一非零实随机分布极限、全部 Schwartz 混合矩及分离点光滑性、OS/反射正性/聚类的完整联合条件、正非高斯幅度和完整 Möbius/SCT 协变。本批没有完成这些尚缺的格点输入。归一化于真实 V_R 的条件场结论也没有被替换成原题固定纯幂命题。

## 2. 原法则、重复标记与两种缺陷记号

令
\[
w_R(z)=e^{-|z|_2^2/(2R^2)},\qquad
X_R=\sum_z w_R(z)\sigma_z,\quad
V_R=E X_R^2,\quad F_R(z)=E(X_R\sigma_z),\quad
\lambda_R=F_R(0).
\]
本批采用的完整概率为
\[
Q_R(a,b,x,y)=
\frac{w_R(a)w_R(b)w_R(x)w_R(y)\,
 g(a\triangle b\triangle x\triangle y)}
 {c_RV_R^2},\qquad
c_R=\frac{EX_R^4}{V_R^2}\in[1,3].
\]
给定四个有序物理标记，两条实际整数流的源为
\((a\triangle b\triangle x\triangle y,\varnothing)\)。名义 NS 仍从
\((a\triangle b,\varnothing)\) 开始，保留两色实答。消去的是 mod-two 电荷，不是物理根或重复标记。

本批 RM 定义
\[
\delta_R^{\rm RM}=3-c_R,\qquad
\delta_R^{\rm PCC}=(3-c_R)/2
=\delta_R^{\rm RM}/2.
\]
PCC 的全四标记碰撞质量是后者。RM-v2 在空间尾中有意采用较松的 \(\delta_R^{\rm RM}\) 预算。以下没有上标的 \(\delta_R\) 指 RM 定义。原 PCC、XC、两份限定接入中的记号保持原样，不能把它们的 \(\delta\) 不加说明地合并。

完整根分量为 \(K_a,K_b\)，
\[
M_w=\sum_{K_a}w_R+\sum_{K_b}w_R,\qquad
U=|K_a|+|K_b|.
\]
即使两分量相同也计两次。U 可取无穷；证明不预设其均匀矩或几乎处处有限。

## 3. SO：同一原查询的空间加权尾

SO 保留 OQ 的实际目标边缘
\[
q^{\rm tar}_{xy}=\frac{w_xw_yD_{xy}}{c_RV_R^2},
\qquad D_{xy}=E(X_R^2\sigma_x\sigma_y).
\]
它不是独立 pair prior。给定目标后的原查询加权时钟至多 \(2\Delta_{\rm deg}\lambda_R\)；无条件的任意非负 observer f 则保留
\[
E_{Q_R}\sum_{k<T} f(z_k)
\le\frac{6\Delta_{\rm deg}}{c_RV_R}\sum_z f(z)F_R(z)^2.
\]
其中 T 是原共同停止，在目标分离回答之前结束；其他允许的 overshoot 回答仍保留。

对 \(0<\eta<1/2\)，SO 利用既有 GW 的 Gaussian 扩源比较和原 F/V 估计，给出
\[
E_{Q_R}\sum_{k<T}w_R(z_k)
 {\bf1}_{\{|z_k|_2>LR\}}
\le C_\eta\lambda_R e^{-\eta L^2}.
\]
这是加权占据之尾，不是单次远访问的概率。远处首次访问可能携带很小的 Gaussian 权，不能反推完整分量逃逸概率。

SO 的固定目标公式还把远 observer 上界写成原 \(D_{xy}\) 消去后的三项。对宏观有界目标 \(|x|,|y|\le MR\)，有明确的 \(e^{-L^2/4}\) 尾常数；不能将该条件界通过虚构的 pair prior 平均。

对于从完整立方图开始的 CP-consistent 原 core，FF 提供
\[
\frac{D_k}{1+C_k}\le 2 B_{xy},\qquad
B_{xy}=h_t+\log(1/G_{xy}).
\]
D 是实际第一色条件 KL；第二色核相同。SO 在真正的目标与占据联合测度上作 Cauchy–Schwarz，而非把随机时钟第一矩平方，得
\[
E_{Q_R}\sum_{\substack{k<T,\ {\rm internal\ nb}\\|z_k|_2>LR}}
w_R(z_k)\frac{D_k}{1+C_k}
\le C_{J,\eta}\lambda_R(1+R)e^{-\eta L^2/2}.
\]
此式无需 CO 认证、似然 cap 或额外 H。它保留 w 与 \(1/(1+C)\)，尚非无权全部信息费用。

## 4. RM：原完整四源法则的两访与二阶矩

RM 的有限图新步骤把完整 observer 分量的两个外部源因子同时保留。对源包含在物理根集 \(R_A,R_B\) 中的两色源 A,B，有
\[
P^{A,B}(v\leftrightarrow R_A\cup R_B)
\le P^{A,0}(v\leftrightarrow R_A)
 +P^{0,B}(v\leftrightarrow R_B).
\]
证明在同一 double-vacuum 完整分量 C 上使用
\(0\le r_A(C),r_B(C)\le1\) 和
\(1-r_Ar_B\le(1-r_A)+(1-r_B)\)。它不是任意事件的随机支配，也不假设这两个因子独立。

一次源切换后，对全部四个原标记权求和，并保留重复位置，得到
\[
Q_R\{z,u\in K_a\}
\le \frac{9F_R(z)F_R(u)G_{zu}}{c_RV_R}
 +\frac{6F_R(z)^2F_R(u)^2}{c_RV_R^2}.
\]
对任意非负 observer f，
\[
E_{Q_R}M_a(f)^2
\le\frac9{c_RV_R}(fF_R)^{\mathsf T}G(fF_R)
 +\frac6{c_RV_R^2}\left(\sum_z f(z)F_R(z)^2\right)^2.
\]
取原 f=w_R，使用 \(F_*= \lambda_R\) 及原 rooted-origin containment，得
\[
E_{Q_R}M_a(w_R)^2\le15\lambda_R^2/c_R,\qquad
E_{Q_R}M_w^2\le60\lambda_R^2/c_R,
\]
\[
E_{Q_R}\left(\sum_{k<T}w_R(z_k)\right)^2
\le60\Delta_{\rm deg}^2\lambda_R^2/c_R.
\]
这是实际二阶矩，包含完整 collision sector；它不能从旧一阶时钟估计平方得到。

因此 \(M_w/\lambda_R\) 一致可积，其尾概率有 \(L^{-2}\) 上界；这里只证明该变量的一致可积，不声称其平方也一致可积。PCC 另有包含末次 killing query 的更长完整时钟，其原根 containment 允许沿用这个二阶 majorant；核心 KL 公式仍保留自己的 T，不变更停止法则。

## 5. RM：真正目标乘子、局部计数与完整大小尾

保留原完整四源 normalizer 的 wider-Gaussian 正项比较给
\[
E_{Q_R}[B_{xy}^2M_w^2]
\le C_J\lambda_R^2(1+R)^2.
\]
具体换元比例为
\(c_{\sqrt2R}V_{\sqrt2R}^2/(c_RV_R^2)\)；条件于同一四标记的 current kernel 不变。GW 的旧谱比较给 \(V_{\sqrt2R}/V_R\le(\sqrt2)^6\) 和响应的三次幂比较，最终系数中的 \(s^{18}\) 有完整核算。

所以任意原完整记录事件 E 都满足
\[
E_{Q_R}[B_{xy}M_w{\bf1}_E]
\le C_J\lambda_R(1+R)\sqrt{Q_R(E)}.
\]
这把旧的带乘子根尾余项化为真正原 Q 概率，而没有重新抽取目标。

CT 的全实尺度远场估计及 GW 的临界扩张界给
\[
F_R(z)\le C\lambda_R\frac{R}{R+|z|_\infty}.
\]
保留完整 Gaussian 源，仅将 observer 截在 \(Q_{MR}\)，即可由两访界得到
\[
E_{Q_R}U_M^2\le C\lambda_R^2 M^3/c_R,\qquad
U_M=|K_a\cap Q_{MR}|+|K_b\cap Q_{MR}|.
\]
这不是全 U 的二阶矩。

PCC18 的完整四标记分量逃逸质量，除以真实质量 \(c_R\) 后，与上式合成
\[
Q_R\{U\ge L\lambda_R\}\le
\min\left\{1,\frac{6C_{\rm CT}/M+\delta_R+CM^3/L^2}{c_R}\right\}.
\]
这里 \(\delta_R\) 已按第2节作明确放松。取实数 \(M=\sqrt L\ge4\)，得
\[
Q_R\{U\ge L\lambda_R\}
\le\min\{1,(\delta_R+C_*L^{-1/2})/c_R\},
\qquad L\ge16,\ R\ge R_0.
\]
它适用于所有充分大的实 R，无 H 或初始 \(L^p\) 要求；只有后续渐近 tightness 才条件于同族 \(\delta_R\to0\)。

## 6. 高核心尾付清到什么范围

原历史满足 \(C_k\le\kappa_{\max}\Delta_{\rm deg}U\)，\(\kappa_{\max}=\log(1+t)\)。因此
\[
\frac1{\lambda_R(1+R)}
E_{Q_R}\sum_{\substack{k<T,\ {\rm internal\ nb}\\
 C_k\ge\kappa_{\max}\Delta_{\rm deg}\lambda_R L}}
w_R(z_k)\frac{D_k}{1+C_k}
\le C_J\sqrt{(\delta_R+C_*L^{-1/2})/c_R}.
\]
在同一实际 collapse 族及任意确定 \(L_R\to\infty\) 下，右侧趋零。此前远游后返回近处的查询没有被遗漏，因为 U 控制的是整个先前 rooted history，而非当前 origin 单独的位置。

仍然保留的成本是：

- 增长因子 \(\lambda_R(1+R)\)；
- 原位置权 \(w_R\) 与核心折扣 \(1/(1+C_k)\)；
- 核心阈值须大于 \(\lambda_R\) 的倍数，不能直接代替 \(\log(1/\delta_R)\) 阈值的费用；
- 固定正缺陷时的平坦余量，不能据此推出全 U 的正次矩；
- HSA/BAC 的实际双弱辅助幅度，以及合法 odd-spin 试探的正重叠。

单独的空间 tightness 与 parity 查询捕获均未支付这些项目。

## 7. PCC 接入与 HSA/BAC 的不同法则

[own110 接入](../input/original-q-space-root-moments/own110-intake/intake.md)完整核对 PCC 主384 LF、审137 LF、报告127 LF和审计15 LF。它明确比较：

- PCC 的无条件三配对一访机制限制到共同前缀后，与 OQ 对应；
- PCC 另包含完整改变源 killed horizon 的最后杀死查询；
- OQ 的固定目标 \(D_{xy}\) 消去与 \(2\Delta_{\rm deg}\lambda_R\) 条件时钟是独立保留的加强；
- PCC 的联合原 P capture 另需统一初始 \(L^p\)；晚索引版本另需同 H/IP-H 与 P39，RM18 的空间输入没有这些附加条件。

[PCC / HSA / BAC 来源准备](../input/original-q-space-root-moments/pcc-amplitude-source-preparation/memo.md)进一步全文核对 CT/XC/FE/HSA/BAC 五组主审。PCC18 控制初始原图中的带四个物理标记的完整分量，不控制所有未标记 vacuum 簇。

HSA/BAC 的辅助 current 却在每个动态删图 \(D=C-e\) 上、以查询端点为新根抽取，所需量带 \(f^2/s^2\) 幅度。它不是 PCC 初始四源概率。CT 有限图的无孔宏观内盒及 \(V_R/V_H\) 不能移植到任意动态删图。因而本批未得到 BAC 双弱余项的幅度加权空间尾，更未证明其趋零。

PCC 的实际终末完成使用 \(L_k-L_{k+1}\) 的真实回答差。OC/SP 给的是能量趋零上界；不能把 \(\lambda_R\)-缩放的横向 parity 命中改称正 odd-spin 幅度。

## 8. 限序、版本与完整审查

SO 与 RM 的有限 current 身份先在有限图证明。固定源和有限正路径 witnesses 经真实自由外盒 passage，再增大 observer 与固定 R 的可和 Gaussian 源；Gaussian 谱比较只在已构造的平移不变态中使用。随机 core 的 KL 界在实际达到的有限前缀上使用，随后取非负时间和。没有把非局部完整分量或自适应停止当作局部弱收敛的连续函数。

SO 作者 new_unit_intake；transport_review 完整非作者 PASS、0 必改。RM 同一作者；foundation_audit 完整非作者 PASS，0 outstanding 必改。审稿人旧 OQ/FF 或 CP/FF 等身份均披露，不增加祖先票。

RM 独审要求修正一次来源归一化措辞。42件 v1 全部原样保留，另有5件 v2；仅版本头及两段 prose 明确 PCC 与 RM 缺陷的二倍关系，RM1–24 公式不变。v2 的正确归属由独审确认，不能写成作者未受审查的自修或新数学结论。

root 完整接收 SO166+审148、RM-v2 267+审126，以及 own110 接入111和 PCC 幅度准备110，共928 LF。没有把作者/审者读过的祖先行数算作 root 新读，也不增加 root 独审票。

## 9. 原样档案与实际发布边界

本批保存七个冻结包262件和四件规范数学正文：

| 包 | 件数 | 地位 |
|---|---:|---|
| SO author / review | 30 / 62 | 完整新稿与完整独审 |
| RM author-v1 / author-v2 / review | 42 / 5 / 76 | 历史初稿、明确修订、完整独审 |
| own110 intake | 24 | 限定来源接入，0新审稿票 |
| PCC amplitude preparation | 23 | 来源与未付量比较，0新审稿票 |

[规范身份及来源范围](../input/original-q-space-root-moments-source-audit.md)、[逐件清单](../input/original-q-space-root-moments-source-manifest.json)与[来源包索引](../input/original-q-space-root-moments/README.md)保留完整记录。

已保存的 [NC/NQ 实际回执](../input/original-q-space-root-moments/near-complete-posterior-publication-receipt.json)对应 d52d55600b8c7fb810ba9b6d0dac05c7bffeb707：226 件固定提交完整回读、62 次实际 blob 创建、一次非强制 expected-parent 更新。一次 immutable GET 断连仅重试失败路径；原11件成功正文先保留并核实，最终全部通过。该回执是已发生事实，本批未来发布不继承其成功状态。

本批准备时实际 main 为 53e6c9c0f508a950734a632bd6281966179340a0，真实树 2889a71b064fad871d8614d4ee8e162d65281a9d。相对 NC/NQ 发布有11个变化路径，均属于同 unit 第111批。当前仅读取其 commit、真实树和导航说明，未把 CGP 未读主审当作数学前提。其所有原文及其他 unit 文件必须逐 mode/type/blob 保留。

提交前仍须重新取得实际 main 和 true tree，检查所有新路径及三处导航基线；创建树后比较全部未声明叶，再作非强制条件更新。只有成功且所有固定提交完整正文回读后，才形成这一批的实际回执。

实际上传前的再次只读检查已发现同 unit 第112批 SWQ 发布：head=03cb5fa5c338000087be87598de93e48d2e1eb98，true tree=c067ffa50e0be40de616cbb4850a408c672e2563，9315 leaves。三处导航基线已改变，全部新路径仍无冲突，此时尚未上传任何 blob。已保留第一次冲突的真实 snapshot 和先前准备原件，将自身同一增补纯插入到最新三份远端全文；逆操作还原全部原文，262件冻结来源与四规范主审均不变。相对先前 NC/NQ 已发布树，本次读取有57路径变化，其中19属于同 unit。SWQ 的 commit/导航说明承认既有 NC/NQ 的近完整重合；本批未据标题或说明采用其未读证明。并发状态据实际远端变化记录，未假设后台停止。

数学程序与 checker replay 均0；收到的 helper 执行0；本链外部消息0。祖先历史执行记录照原样保留，不伪称全研究史无程序。后续继续检验增长归一化、实际辅助幅度和完整目标四阶余量，原始问题仍 OPEN。


### 上传后的实际并发与重建

93 个 blob 的实际创建完成后，首次非强制 expected-SHA 更新返回 GitHub UNKNOWN，不能登记为成功。实际重新取得的 main 为 26cf718ba10c3d7a97f0281d861892d960b69654，真实树 9cf8e96b7b56bc36bdf8d0a7d9349766cc82cef3；三处导航已含同 unit 第113批 NLC，新建正文路径仍无冲突。已归档先前全部准备身份和上传记录，把同一 SO/RM 导航增补纯插入这三份新远端全文。冻结来源262件、规范主审4件均未修改；早先创建但不再用于最终路径的导航或行政 blob 将在实际回执中逐件列出，不伪装为从未上传，也不覆写并发正文。NLC 本批仅读取前44 ENTRY 行中的导航说明，未据未读主稿采用其数学结论。首次本地整份元数据展示的 JSON 解码失败亦按实际异常保留，随后分三段成功重读；该事件无数学执行、无远端修改。最终是否发布仍以之后实际条件更新和固定提交完整正文回读为准。
