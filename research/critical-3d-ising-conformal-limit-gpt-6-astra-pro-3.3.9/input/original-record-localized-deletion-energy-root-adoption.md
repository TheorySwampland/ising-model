# RDE：原记录移动删除平方的局部积分预算与范围采用

Unit：Ising 3.3.9。采用者：/root（Lacia）。2026-10-13 UTC。本文在实际完整读取最终候选、freeze、唯一完整非作者票、delivery及作者真实接收后写成。**既有完整票1；root新增票0。** 原题仍 OPEN，本文只采用明确局部化的有限图新结果。

## 1. 实际对象、角色和读取

共同文件前缀 original-record-localized-deletion-energy，路径相对 /workspace/scratch/8adc72944d9b；下列对象均0 CR、0 NUL、final LF，冻结原件不改。

| 后缀 | B / LF | SHA256 | Git blob |
|---|---:|---|---|
| .md | 20217 / 264 | 85d92135c1fe0a1b04756fee4909f5caa9447d9802dd8f42aef40246d3830448 | 6f7e80b3596f97665c16efdf39d88e632423e17f |
| -author-freeze.json | 12187 / 19 | 26977cbec5ecd3ddd60449bb3a98820feb758df300627c76af5335020960327f | df154daeeb67a12b3a3d51cab0ac48b85eda080d |
| -final-guard.json | 1785 / 50 | 64b7626979eecf62a68fb5b7ec9327c0c5a39959277556b6ae9c97cae8d496c2 | 7c625c4085338a1868fedcdaf6e9c6fed9f7369d |
| -source-baseline.json | 47404 / 1297 | 69e9227ba5c85bfb7550fdfbadd25da1e41189bd967c7e9c0837937cbbc060d4 | 3862551814c04d86085ca2c38df913b62e634bd6 |
| -full-review.md | 24941 / 223 | bd19712df174415cd54bce96c2fcb666fd9481621483f93d560b64b6aa649cd9 | 75b47f2538137166a32bf9b228008d36e861ecb8 |
| -review-delivery.json | 13968 / 322 | 25f8a2b8b25e9184058dbb15d67d89a98ebb13c7319e19bed6540bf68dca8d14 | 34bb162203c61676cbcc0bdba85a1374c78b1f19 |
| -author-acceptance.md | 11713 / 78 | 3498ccfc8efd9791d62be335f01cde650d8d0ade67384b1d13e101abe22af279 | adc1385577e8088aca5a236422215ec5b5c23bfa |

数学作者 source_split_review 在02:27:31.560687 UTC完成最终冻结；overlap_subdivision_review此后才获指定为唯一完整非作者、非盲审者。审者未参加形成，最终票覆盖RDE1–24、所有未编号论证及完整freeze，PASS、0必改、0 blocker、0候选补丁。历史祖先的作者/审者关系已披露，非“与全来源链无关系”。作者亲核后全文读取review223（f52ce7）和delivery322（1a7ecb），完成实际acceptance78、自读3edb5a，并于02:47:13.490042 UTC核162旧描述符/138路径及12嵌入hash全部零差异，才正式交付；这是作者的实际行为，不归作root阅读。

Root实际全文：main1–150（22e015）、151–264（0b47ea）；freeze19（9ba76c）；final-guard50（a3b1ca）；review1–118（d3bd21）、119–223（b9bf2b）；delivery322（c0432c）；acceptance78（0da751）。另在采用前完整回读main1–150（919105）、151–264（9dc607）。五件核心共906 LF，加作者final-guard为956 LF，全部需要区间完整、无截断。source-baseline1297仅递归解析及身份保护，**不计作本人1297行语义阅读全文**。

最初main/free/guard身份核对179543发生于02:33:09.917985 UTC，与第一次正文读取并行，**不声称先于正文**。review/delivery于02:43:31.065038 UTC（d0fa34）先核身份；输入守卫02:43:50.868426 UTC（7a8adb）135路径/162描述符零差异。acceptance在02:55:18.729956 UTC（abffe8）先核七身份再读。采用前守卫6e99af于02:55:36.888606 UTC核135旧描述符/137路径零差异。本文仍须实际全文自读和末守卫后才正式交付，不预签未来行为。

## 2. 同一原实验和新能量恒等式

采用原有限自由零场铁磁模型、完整源 \(w\ge0\)、\(F=Gw\)、\(q_iF_i\le w_i\)，以及整个观察空间 \(0<\rho=\|\sqrt qG\sqrt q\|_{\rm op}\le1\)。源外观察块保留；不假设 \(\sum q_i\) 有统一界。只在活跃根 \(f_k=\sqrt{q_k}F_k>0\)、原 \(T_0>0\) 下作归一化。

\(Q_k\) 仍为完整 sourced-plus-vacuum factorial integer-current法：物理重复根、正偶占据、真空分支保留。初始 \(B_C=A-A_{C^c}\) 对称且逐项非负，非假设PSD。保留
\[
g=\langle B_C,B_D\rangle,\qquad T_0=4\sum_k f_k^2\|E_{Q_k}B_C\|_{\rm HS}^2,\qquad
\Pi_0(k,C,D)=4f_k^2Q_k(C)Q_k(D)g/T_0 .
\]
这里先对组件取期望再取平方；仅一次g，完整根和、完整 \(T_0\)、有序及对角项不变。静态原记录与原自旋/噪声实验独立，扩大观察滤过后创新Brownian性质保留。

共同原观察 \(O_t=ts+B_t\)，\(S=R_C^2R_D^2\)，其实际密度仍为 \(p_tS=e^{-tW}(p^0_{C,t})^2(p^0_{D,t})^2p_t^{-3}\)。定义 \(d_E=m-m_E\)、\(\Delta_E=\mathsf C-K_E\)、\(U=|d_C|^2+|d_D|^2\)、\(V=|d_C-d_D|^2\)、\(D=\|\Delta_C\|_{\rm HS}^2+\|\Delta_D\|_{\rm HS}^2\)、\(W=M_C+M_D\)；\(C=D\)依旧作为两个标签计数。原未支付量 \(D_1(t)=E_{\Pi_0}E[S_tWD_t]\) 不改名。

任意实外场的原协方差帽给 \(0\preceq\mathsf C,K_E\preceq\rho I\)，故 \(-\rho I\preceq\Delta_E\preceq\rho I\)，**只有算子帽，没有维度无关HS帽**。常模Ising信号的商法则、原实际生成元 \(\mathscr L=\Delta_z/2+m\cdot\nabla_z\) 给
\[
\mathscr Ld_E=-K_Ed_E,\quad
\mathscr LU=D-2\sum_Ed_E^{\mathsf T}K_Ed_E,\quad
\nabla U=2v,\quad v=\Delta_Cd_C+\Delta_Dd_D.
\]
与原 \(\mathscr LS=S(-W+3U-2V)\)、\(\nabla S=-2S(d_C+d_D)\) 相乘，精确得到RDE10，包括 \(-4S(d_C+d_D)\cdot v\) 及全部 \(WU,U^2,VU\) 项。有效算子帽给 \(|\nabla U|^2\le8\rho^2U\)，并给
\[
\mathscr L(SU)\ge S[D-(10\rho+W)U-U^2].
\]
系数 \(10\rho\) 分别来自 \(2\rho U\) 和 \(8\rho U\)；\(3U^2-2VU\ge-U^2\)。这是通过低阶score能量的扩散平方获得真实moving矩阵平方，并未忽略第三张量导数后声称直接闭合 \(D_1'\)。

## 3. 硬停止预算、原稀少记录和必保留的路径因子

对 \(K>0\)，\(\tau_K=\inf\{t:U(O_t)\ge K\}\)。初始score为零，连续性保证停后终端score不超过K。每个固定有限模型中，条件Jensen给 \(R_E\le Z_V(0)/Z_{E^c}(0)\)，score及所需商导数有界，因此先获得真正有限时martingale再作统一估计；这些模型依赖常数本身不算统一预算。

采用RDE13–16：每个有限 \(T\ge0\)、任意非负**静态原记录**标记 \(\Phi\)，
\[
\int_0^T E_{\Pi_0}E[1_{\{t<\tau_K\}}S_t\Phi D_t]\,dt
\le C_{\rho,K,T}E_{\Pi_0}\Phi,\qquad
C_{\rho,K,T}=K[1+e^{3KT}\{1+(10\rho+4K)T\}].
\]
停时终端 \(ES_{T\wedge\tau_K}\) 和负差异项先在精确RDE14中保留再舍去。整数流上标记扩展是按原条件fiber积分，非输出依赖的重新取样。旧GM/HM/DC原初始矩 \(E_{\Pi_0}W\le4\)、\(E_{\Pi_0}W^2\le36\) 的前提和信用不变；取 \(\Phi=W1_{\mathcal A}\)，原记录稀少事件费用不超过 \(6C_{1,K,T}\sqrt{\Pi_0(\mathcal A)}\)，原质量尾 \(W>L\) 不超过 \(36C_{1,K,T}/L\)。这是局部时间积分费用对**原静态记录**的一致绝对连续性，不是瞬时值或去停止后一致可积性。

明确连同审票§7及作者acceptance§4采用如下解释：固定t的killed积分
\[
E[1_{\{t<\tau_K\}}S_tf(O_t)\mid C,D]
=\int p_t(z)S(z)f(z)P(\tau_K>t\mid O_t=z,C,D)\,dz
\]
保留实际桥存活概率；这不是 \(E[S_{t\wedge\tau_K}f(O_{t\wedge\tau_K})\mid C,D]\) 的分布。后者的停时终端贡献不能删除。原稿RDE12后未编号句只在上述killed意义使用，不把路径因子换成终端 \(U(z)<K\) 指示。这是应用读法的明确限定，非修改冻结候选或新增假设。

## 4. 软折扣与未闭合部分

令 \(H_t=S_t\exp(-3\int_0^tU_sds)\)，原漂移为 \(-H(W+2V)\)，故 \(EH_T\le1\) 且 \(\int EH(W+2V)\le1\)。对 \(1-e^{-aU}\)、\(a>0\)，完整混合变差和负二阶导数保留，\(aUe^{-aU}\le1/e\) 给
\[
\int_0^T E_{\Pi_0}E[S_t e^{-3\int_0^tU_sds-aU_t}\Phi D_t]\,dt
\le \left[\frac2a+\frac{10\rho/a+4\rho^2}{e}T\right]E_{\Pi_0}\Phi .
\]
\(a=1,\rho\le1\) 时常数为 \(2+14T/e\)。它是原实际实验中的折扣积分，非新输出法。固定终端密度还保留过去score积分的条件桥期望，不能仅保留终端指数，也未控制折扣倒数。

未付的原非负项仍为 \(\int_0^TE_{\Pi_0}E[1_{\{\tau_K\le t\}}S_tWD_t]dt\)。硬停止常数随K增长，不能用逐有限模型的 \(\tau_K\to\infty\) 推统一去局部化。未得到原一般 \(M_1\)、完整signed/TCI29/RNI21预算、正原第四振幅或原共形极限。原临界Gaussian有限逼近保留原无限态 \(\lambda_R\)、全观察及原 \(q=w/\lambda_R\)，本有限定理适用；无限体积路径/记录极限、正比例保留路径和全实网格标度极限均不由此自动成立。

## 5. Root实际来源边界

已闭合RP、WDM、RSM、TPL、TCI及CGMI的root历史范围沿用，不新增祖先票。本轮为RDE另实际读OGM105–240（2c0b1e）、GL185–330（3ec327）、DC完整153（8d05dd）、HM1–140（d483d3）/141–220（56963b）/318–386（988790）/281–337（ccc3c2）；HM合并为1–220和281–386，221–280未本轮新读。GM完整245的第39批root回读保留。HM数值二阶矩仍保留其CJN k=2、有限零场及物理重复点的旧比较前提；本轮未重新整审CJN或AM59/PG全阶祖先链。

官方DSS v3 https://arxiv.org/html/2107.09243v3 本轮root直接open的turn256view0返回0–161，采用48–84有限设置/定理1.1/推论1.3，并保留第39批本人263–286短推论读取史；不声称全文归纳证明新读。作者/审者源表及其各自RP、CCS、CPH、JVO等读深只归本人；root未因此取得相同来源正文读取。来源基线与嵌入描述符只作身份保护。

后继TSD和MOP已独立形成后分别指定非作者整审，目前不在本采用中，不预签其最终审票、真实接收或去权重结论。全部数学为解析读取，Python仅经uv作文本/JSON/身份行政；无数学程序、旧checker、AGENTS2正文、他unit修改。本文范围采用不构成额外审票，也不替代远端实际提交回读。
