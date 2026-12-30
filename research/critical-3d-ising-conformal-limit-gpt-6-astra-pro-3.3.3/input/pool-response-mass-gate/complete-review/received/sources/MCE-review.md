# MCE-v1 完整独立非作者审查

审查人：当前 /root/source_response_route。当前唯一 MCE 新证明作者：/root。单位 Ising 3.3.3；日期 2026-10-12 UTC。本报告针对正式交付后的整个冻结对象，不是来源准备、作者自查、祖先审查或摘要核对。

## 0. 对象、独立性与正式结论

本次主对象为 [current-certificate-exponential-tail-and-density-cost.md](../../../../moments-and-four-component-response/mce/complete-review/received/current-certificate-exponential-tail-and-density-cost.md)，19,265 B / 307 LF / 0 CR，SHA256 04728bad8bc36dcbaed97a38f002a5a3137fdd429533d7f0724e6d2595e99daa，Git blob a9f7d7894a63cdb9e1a93a2b29c556be119ec767。作者 [candidate-freeze.json](../candidate-freeze.json) 为 9,763 B / 327 LF，SHA256 b1b391a65894ba51647f2bceeda66cc4818e8a095812f3c4a04e5376814b1d88，Git blob 94d9a008777d090f293d8010a35a7050a8d38684，实际冻结时间 2026-10-12T02:01:25.241994+00:00，绑定 30 件。

我的独立旧来源准备已先于新公式接触冻结于 2026-10-12T01:53:22.213950+00:00，147 bound，SHA256 6ff609126103a349ddf1ddd028fa466219f5f8a86eec72d1095c36dcd43dcdf5。Root 接收该准备后才正式交付 MCE。新审查目录先核不存在；本地完整接收记录实际时间为 2026-10-12T02:02:57.905182+00:00。这个阶段我已知道高矩／选择密度的宽主题；不声称主题盲读，也不把收到正文后的工作倒填进准备。

**正式结论：PASS within the exact stated scope。必改 0，未解审查阻塞 0，候选修补 0。** 我完整审查了主文 307 LF、MCE1–27、全部未编号论证、来源角色账 44 LF、十组请求 25 LF、最终来源清单 250 LF、作者回读记录 13 LF，以及整个 30 件 + freeze 的身份与实际阅读分类。完整数学核对先于这个结论；接收记录中的空 verdict 保持历史原样。

这个结论只形成当前 MCE-v1 的一份完整独立非作者审查。我的 MSB 作者、SSG/CMS/FFB 审查者、TPG continuing 审查者和 QAC/MPC 来源读者身份全部保留；它们不使我成为 MCE 共同作者，也不为本次增加祖先票。Root 的 MCE 自读与来源核对不计非作者票。本审没有给作者补造前提、改写证明或修改任何冻结对象。

获核实的新增结果是原概率 \(P\) 下 \(X_N=C_N/V\) 的全整数高矩和统一指数尾，由 \(d_R=E_PX_N\) 导出的显式对数矩界、实际 \(L^q(P)\) 密度成本，条件物理方差 \(Y_N\) 的指数矩，以及 \(X_NY_N\) 和两个普通条件平均乘积的同类界。采用已正式完整审查的 MPC 首矩输入后，指定原模型上得到主文的全实数半径速率。它们控制证书和明确的混合成本；没有推导实际被选 \(U^2\) 或其高斯预测的上界。

## 1. 请求第 1 组：原对象与精确输入，MCE1–5

主文保持 \(w_R(z)=\exp(-|z|^2/(2R^2))\)、\(W=\sum w\)、\(M=\sum w\sigma\)、原方差 \(V=\mu M^2\) 和原有序 \(\pi(a,b)=w_aw_bG_{ab}/V\)。生成端点与独立目标端点都取这个原 \(\pi\)；端点重复仍是物理重复，只有 current boundary 使用对称差。MCE5 的 \(\lambda_R\) 按其明确采用的 MPC13 解释为 \(\sum_z w_R(z)G_{0z}\)，没有换成剩余图归一化。

在固定实数 \(R\) 下，\(W<\infty\)，且由对角项 \(V\ge\sum_z w_z^2>0\)。完整总整数流 \(N=n_1+n_2\) 给出包含孤立顶点的正支撑分区，故 \(0\le C_N\le W^2\)。普通完成记录是这个原空间上的数据；它不删除 \(N\) 中已答出的正偶数或奇数边。原目标 prior 积分为一，只在 integrand 确实不使用目标时才可先积分掉。

MCE3 的第一项是 CMS10–11 的完整条件平方下界。原 \(K_G(N)\) 先给完整 \(N\)-分量独立公平 \(q\) 色，加入原 \(1-e^{-2J_e}\) 同色 augmentation，再给完整 augmented 分量公平第一自旋符号。CMS 保留第一自旋方差及非负交叉项后得到 \(V^2E_NU^2\ge C_N^2\)。这不是把 \(U^2\) 当成 augmentation 边的单调函数。MPC11 等源特例提供相同接口；本稿不需要其混合有限引理作为另一条新增前提。

条件化到所有 pre-color 原 marks/current/普通记录数据仍使用这个固定 \(K_G(N)\)。额外原数据不改变已规定的附加物理核。因此该条件下界可用于依赖未查询原流的密度；不需要假设密度只依赖完成记录。普通终止后两残流的真空积分律并不把物理核变成 \(K_{H_\beta}\)。SSG5–11 的原后验区分、MPC1–3 的完成密度合同保持不变。

MCE3 的第二项准确使用 SSG3–4：隐藏生成 marks 后的实际物理边缘为 \(h_w\,d\eta\)，\(\eta=\mu\otimes\mu\)，\(E_\eta h_w=1\)，\(\|h_w\|_2\le\sqrt3\)。这里 \(h_w=E_{\mathcal B}[\rho\mid \sigma^1,\sigma^2]\)，\(\rho=V^{-1}\sum_DW_D^2\)。旧 [CFK F11–14](../../../../moments-and-four-component-response/mce/complete-review/source-reuse/CFK.md) 和条件 Jensen 支付该上界。实际自然或被选两个 replicas 没有独立性断言，也没有配置逐点 \(h_w\le\sqrt3\) 的错误提升。

我重新检查了 MCE4 的全部阶系数论证。按 [QAC2–3](../../../../moments-and-four-component-response/mce/complete-review/received/sources/qac-main.md) 的方差一标量表示，
\[
\mathbb E e^{zZ}=e^{bz^2}\prod_j(1+\gamma_jz^2),
\qquad b,\gamma_j\ge0,\qquad b+\sum_j\gamma_j=\tfrac12.
\]
每个有限乘积的非负系数被 \(e^{(b+\sum_{j\le m}\gamma_j)z^2}\) 的对应系数上界；后者再被 \(e^{z^2/2}\) 的系数上界。有限乘积系数单调增加，局部一致乘积极限识别其极限为真实 MGF 系数。因此
\[
\frac{\mu M^{2n}}{(2n)!\,V^n}\le\frac{1}{2^n n!},
\qquad \mu M^{2n}\le(2n-1)!!\,V^n.
\]
这对每个整数 \(n\ge1\) 成立，允许重复物理标签和非负实源权。固定有限源先取原 free-volume 极限，再以固定 \(R\) 的确定性 \(\ell^1\) 源尾恢复全 Gaussian，各固定阶矩和正方差都收敛。没有采用已撤回的 actual-spectator 高阶式、带符号源延伸、高阶 cumulant 符号或未证 Ursell 单调性。

MCE5 准确导入 MPC27–28、MPC35–36。原生成 prior 消去其自己的 \(G_{ab}\) 后，
\[
E_PC_N=V^{-1}\sum_{x,y}w_xw_yG_{xy}\,\mu(M^2\sigma_x\sigma_y).
\]
非负源四点上配对给 \(\mu(M^2\sigma_x\sigma_y)\le VG_{xy}+2F_xF_y\)；原齐次 Gaussian 卷积合同给 \(0\le F_x\le\lambda_R\)，于是两项 \(\mathcal B_G(w)/V+2\lambda_R^2/V\) 都保留。SSG31 供应 \(V\ge c_GW\lambda\)；上界 \(F_x\le\lambda\) 的精确来源是 [GM5 及完整审查](../../../../moments-and-four-component-response/mce/complete-review/source-reuse/GM-review.md)，不是单独 SSG31。

旧 SG 的每个整数尺度 \(\chi_N\ge cN^{4/3}\)、MMS/IR 的 \(G(z)\le C/(1+|z|_\infty)\)、原 Gaussian 离散包络，按 MPC 的原论证给 \(\lambda_R\ge cR^{4/3}\)、\(W_R\asymp R^3\)、bubble 比 \(O(R^{-1/3})\)、第二比 \(O(R^{-1})\)。此处采用的是完整 MPC 源结果；旧固定源完整分量 passage 由 CFK F19 支付，不用 cylinder convergence 擅自传全局连接。MCE 的抽象 \(d_R\) 矩结论先不需要该速率或 Binder collapse；这个依赖分层在主文中正确。

## 2. 请求第 2 组：每个整数矩，MCE6–7

对整数 \(n\ge2\)，\(t^{n/2}\) 在非负轴凸且递增。因此
\[
X_N^n\le (E_NU^2)^{n/2}\le E_N|U|^n.
\]
固定 \(R\) 时 \(|U|\le W^2/V\)，所以这一步条件可积性已经成立；无需预先假设任何统一高矩。\(n\) 为奇数时只使 Jensen 指数非整数，不使论证失效。没有把不凸的 \(n=1\) 步骤偷用于首矩。

在同一个 \(P\) 积分，再换到准确的物理边缘，
\[
E_PX_N^n\le E_\eta[h_w|U|^n]
\le\sqrt3\,(E_\eta|U|^{2n})^{1/2}
=\sqrt3\,\frac{\mu M^{2n}}{V^n}
\le\sqrt3(2n-1)!!.
\]
等号只使用 \(\eta\) 下两个原自旋副本独立和偶数 \(2n\)。分母是原 \(V^n\)，不是条件方差或选后矩。由 \(n=2\)，\(d_R^2\le E_PX_N^2\le3\sqrt3\)，故主文的 \(d_R\le(3\sqrt3)^{1/2}\le3\) 正确。

## 3. 请求第 3 组：指数积分与尾，MCE8–9

非负部分幂级数单调增加。先逐个有限部分和取期望，用 MCE7 控制 \(n\ge2\)，保留真实常数项 1 和线性项 \(td_R\)，再以单调收敛得到
\[
E_Pe^{tX_N}\le1+td_R+\sqrt3\big[(1-2t)^{-1/2}-1-t\big],
\qquad 0\le t<\tfrac12.
\]
\((1-2t)^{-1/2}=\sum_{n\ge0}(2n-1)!!\,t^n/n!\) 的常数／线性项正是 \(1+t\)。有限上界建立指数可积性，没有循环假设其存在。

粗阶乘比较 \((2n-1)!!\le2^n n!\) 给 \(t=1/4\) 时尾部 \(n\ge2\) 的总和至多 \(\sqrt3\sum_{n\ge2}2^{-n}=\sqrt3/2\)。另外 \(1+d_R/4\le7/4\)，两者之和小于 3。因此 \(E_Pe^{X_N/4}\le3\)，Markov 直接给 \(P(X_N>x)\le3e^{-x/4}\)；\(x\ge0\) 时右边允许大于 1。常数不依赖实半径、marks、record 或 pool。此尾是原 \(X_N\) 的尾，不是 \(U\)、源 hit 或 \(\xi\) 的尾。

## 4. 请求第 4 组：对数插值，MCE10–12

在 \(0<d=d_R\le1\)，取 \(L=\log(e/d)\ge1\)、固定实数 \(p\ge2\)、\(T=4pL\)。小部 \(X_N\le T\) 满足 \(X_N^p\le T^{p-1}X_N\)。大部的 \(x^pe^{-x/4}\) 在 \(x\ge T\ge4p\) 上不增，故
\[
E_P[X_N^p1_{\{X_N>T\}}]
\le T^pe^{-T/4}E_Pe^{X_N/4}
\le3(4p)^pL^p(d/e)^p.
\]
将此项除以 \(dL^{p-1}\) 留下 \(3(4p)^pe^{-p}d^{p-1}L\)。因 \(d^{p-1}L\le dL\le1\)，合并小部准确得到
\[
E_PX_N^p\le A_p dL^{p-1},\qquad
A_p=(4p)^{p-1}+3(4p)^pe^{-p}.
\]
特别 \(A_2=8+192/e^2\)，MCE12 的 \(d\log(e/d)\) 与常数都正确。这是每个固定实 \(p\ge2\)，不只整数，也没有允许 \(p\) 随尺度增长且常数不变的断言。

\(d=0\) 时非负 \(X_N\) 几乎处处为零，所有相关矩为零，不计算 \(\log(e/0)\)。\(d>1\) 时只保留全局整数矩／指数矩，上面对数公式没有越域使用。若 \(d_R\to0\)，\(p\ge2\) 的右边趋零；\(0<p<2\) 用 \(E X^p\le(E X^2)^{p/2}\) 即得每个固定有限正矩趋零。该结论依赖统一尾，绝非一般 \(L^1\) 收敛的无条件提升。

## 5. 请求第 5 组：实际密度与归一化，MCE13–15

对所有 pre-color 的非负 \(v_\beta\le w\)，每个完整原 current 分量有 \(0\le v_\beta(K)\le W_K\)，于是
\[
0\le \sum_KW_Kv_\beta(K)\le C_N,
\qquad
g_R\le E_P[j_RX_N^2].
\]
同时 \(\sum_KW_K^4\le(\sum_KW_K^2)^2\)。这些逐点不等式无须剩余真空流重抽或完成记录可测性；一般完整原 current-dependent \(j_R,v_\beta\) 仍适用。若作为实际 pool 观测源使用，旧 MPC 所要求的 observation measurability 另须满足，代数上界没有赋予潜在分量可观测性。

\(0\le j_R\le B_R\) 直接给 MCE14。固定 \(1<q<\infty\)、\(q'=q/(q-1)\)，原概率上 Hölder 给
\[
E_P[j_RX_N^2]\le
\|j_R\|_{L^q(P)}(E_PX_N^{2q'})^{1/q'}
\le A_{2q'}^{1/q'}J_R d_R^{1/q'}
L^{\,2-1/q'}.
\]
\(2q'\ge2\) 在 MCE11 的有效实指数范围内，log 次幂 \((2q'-1)/q'=2-1/q'=1+1/q\) 正确。\(q=\infty,q'=1\) 返回 \(A_2B_Rd_RL\)。没有 \(q=1\) 的延伸，也没有在 \(q\downarrow1\) 时统一常数的声称。

所有范数在原 \(P\) 下；\(\|j\|_q<\infty\) 本身保证 \(E_Pj<\infty\)，却不提供质量下界。原完成投影仍是 \(\sum_{k<\nu}(L_k-L_{k+1})g_k\le1_A\xi\)，只在已支付 sector 上才有实际 \(B_R\)。本稿没有为 unrestricted \(\xi\) 支付任何 \(L^q\) 范数、改变真实第二残源、外部平方、proper-\(T\) 限定或普通未来。

主文始终估计未归一化积分。\(m_R=E_Pj_R>0\) 后才可谈 \(g_R/m_R\)，一致结论需要真实 \(m_R\) 下界。\(m_R=0\) 由非负性给 \(j_R=0\) 几乎处处和零积分，不能作比例。这个区分与一般 current-dependent 选择的选后 Bayes 分母一致。

## 6. 请求第 6 组：全实数速率与必要成本，MCE16–18

MCE5 给 \(d_R\le CR^{-1/3}\)，并且最终该上界小于 1。函数 \(f(d)=d\log(e/d)\) 在 \((0,1]\) 单调增加；应代入整个函数，不能单独以 \(\log R\) 上界 \(\log(e/d_R)\)。因此 MCE16 的
\[
g_R\le C B_R R^{-1/3}\log R
\]
对所有充分大实 \(R\) 有效，即使 \(d_R\) 远小于其上界。\(B_R=o(R^{1/3}/\log R)\) 确实充分，包括原有固定有界 sector。

固定 \(q\) 时令 \(a=1/q'>0\)、\(b=2-1/q'\)。函数 \(d^a[\log(e/d)]^b\) 的导数为正当且仅当 \(a-b/\log(e/d)>0\)，所以最终在整个需要的小 \(d\) 区间单调。代入同一个 \(d_R\) 上界得到
\[
g_R\le C_qJ_R R^{-1/(3q')}(\log R)^{2-1/q'}.
\]
充分增长范围及 \(q\) 固定的量词正确。常数可依赖固定 \(q\) 和固定临界模型，不能随 record 或 pool 选择改变。此处无新的 SQ 子列、collapse 假设或 \(\alpha_R\) 关系。

若这个同一证书 \(g_R\ge g_0>0\)，把 MCE16 重排给 \(B_R\ge cg_0R^{1/3}/\log R\)，MCE18 方向正确。这只是必要的 density allowance；没有构造达到它的原完成密度，没有宣称阈值最优或足够，也没有把证书正值转为同池物理响应。

## 7. 请求第 7 组：条件物理方差，MCE19–21

MCE19 的 \(A_N=E[(M_w^1)^2\mid\text{pre-color}]\) 确实是条件方差：在相同原核里，固定 \(N,q,\Omega\) 后各第一自旋符号公平，故 \(E[M_w^1\mid N,q,\Omega]=0\)，再作塔式条件期望仍为零。固定该分区时条件二阶矩是 \(\sum_DW_D^2\)，再在原 \(q,\Omega\) 核平均正是主文说明的 \(A_N\)。这只是验证已有核的中心化和定义，没有引入新 FK law 或令 latent partition 可观察。

对整数 \(n\ge1\)，条件 Jensen、真实 \(h_w\eta\) 边缘和 Cauchy 连续给
\[
E_PY_N^n
\le E_{\rm nat}(M_w^1)^{2n}/V^n
\le\sqrt3\,(\mu M^{4n}/V^{2n})^{1/2}
\le\sqrt3\sqrt{(4n-1)!!}.
\]
在 \(\eta\) 积分时未使用的第二自旋只贡献 1。原 \(M_w^1\) 的自然边缘没有被当成 \(\mu\)，也没有丢弃 \(h_w\)。

最后 \((4n-1)!!\le2^{2n}(2n)!\)，且 \((2n)!\le4^n(n!)^2\)，故 \(\sqrt{(4n-1)!!}\le4^nn!\)。以非负级数求和，在 \(t=1/8\) 得 \(E_Pe^{Y_N/8}\le1+\sqrt3<3\)。又由 \(X_N\ge0\) 和 MCE9，\(E_Pe^{X_N/8}\le3\)。

因此在同一原概率上 Cauchy 给
\[
E_Pe^{(X_N+Y_N)/16}
\le\sqrt{E_Pe^{X_N/8}\,E_Pe^{Y_N/8}}\le3.
\]
这不是 \(X_N,Y_N\) 独立性。\(E_PY_N\) 或两者和的首矩无须趋零，主文也没有如此推断。

## 8. 请求第 8 组：混合矩与成本，MCE22–24

取固定实 \(r\ge1\)、\(0<d_R\le1\)、\(L=\log(e/d_R)\)、\(T=32rL\) 和 \(Z_N=X_N+Y_N\)。在 \(Z_N\le T\)，
\[
(X_NY_N)^r=X_NX_N^{r-1}Y_N^r\le X_NT^{2r-1};
\]
\(r=1,X_N=0\) 的边界直接按零乘积读，不需要除以 \(X_N\)。在大部用 \(X_NY_N\le Z_N^2/4\)，且 \(z^{2r}e^{-z/16}\) 在 \(z\ge T\ge32r\) 不增。故
\[
E_P[(X_NY_N)^r1_{\{Z_N>T\}}]
\le3\,4^{-r}T^{2r}e^{-T/16}
=3\,4^{-r}(32r)^{2r}L^{2r}(d_R/e)^{2r}.
\]
因 \(d_R^{2r-1}L\le d_RL\le1\)，合并小部得到精确的
\[
E_P(X_NY_N)^r\le D_rd_RL^{2r-1},\qquad
D_r=(32r)^{2r-1}+3\,4^{-r}(32r)^{2r}e^{-2r}.
\]
实数 \(r\ge1\)、常数与全部指数都正确。零 \(d_R\) 给零乘积；\(d_R>1\) 仍有和的指数矩供应每个固定混合矩，不越用对数式。特别不需要一个独立的 \(Y_N\) 首矩小量。

有界密度用 \(r=1\)，\(L^q(P)\) 密度用 \(r=q'\) 和同一概率上的 Hölder，所得 \(d_R^{1/q'}L^{2-1/q'}\) 与 MCE24 一致。速率代入复用第 6 组对完整函数的单调性，得到相同的充分 density growth 范围，常数改为对应 \(D_r\)。

若要用于某个物理 remainder，必须先另证其在准确归一化下被 \(C_NA_N\) 支配；除以原 \(V^2\) 才是 \(X_NY_N\)。MCE 没有使用或默认 FCC 的有限分解，未上界整个条件物理四矩。这项额外应用义务被主文明确保留，故不是 MCE 未补齐的证明步骤。

## 9. 请求第 9 组：两个普通条件平均，MCE25–27

\(\mathcal H,\mathcal J\) 是同一个原 pre-color 空间的任意两个子 \(\sigma\)-代数，不必相同或嵌套。普通原法条件平均 \(\bar X=E_P[X_N\mid\mathcal H]\)、\(\bar Y=E_P[Y_N\mid\mathcal J]\) 非负；塔式性质给 \(E_P\bar X=d_R\)。

分别应用条件 Jensen 后，\(E_Pe^{\bar X/4}\le3\)、\(E_Pe^{\bar Y/8}\le3\)。在共同原概率上作 Cauchy 便有 \(E_Pe^{(\bar X+\bar Y)/16}\le3\)，不需两个条件分布相等或条件平均独立。\(\mathcal J\) 取完整 pre-color 信息时可以直接保留 \(Y_N\)。

第 8 组的阈值证明只使用两个变量非负、第一变量首矩为 \(d_R\)、以及和的统一指数矩。这三个条件此时逐项保留，所以全部固定实 \(r\ge1\) 的同一 \(D_r d_RL^{2r-1}\) 界成立。这核实了 MCE27 的全部常数与量词，而非以单一信息集特例替代任意两信息集。

密度 \(j_R\) 留在共同 \(P\) 上的最终 Hölder 积分中；不把它移进任一条件期望，因而无须 \(j_R\) 对 \(\mathcal H\) 或 \(\mathcal J\) 可测。这里不是选后概率的条件平均，也不能用选后 Bayes 分母的消去代替普通条件期望。

主文末尾的附加应用只在另有真实逐点 \(0\le Z_R\le a_R\bar X\)、确定性 \(a_R\ge0\) 时成立：先逐点乘 \(j_R\bar Y\ge0\)，再取原积分。需要的 padding、几何或信息支配必须由另一个适用定理支付。本稿未生成这类定理、新的辅助核或共享随机性的重抽方式。\(d_R=0\) 时 \(\bar X=0\) 几乎处处，零分支仍闭合。

## 10. 请求第 10 组：完整来源、去重、历史与执行

我独立取得作者 freeze 列出的全部 30 件并核回六项身份；没有只接收主文摘要。最终清单的 21 件来源也逐件核到其原路径，全部零差异。其中 17 件与本人已完整读过的 147-bound 准备中的对象同字节；它们是本人既有完整阅读的复用，不是假称此次重新全文阅读。4 件 MPC 接受／澄清正文和 freeze 是正式候选之后的新来源接触，现已全文读取。

接受／澄清的两个外部二件 freeze 又分别核回两件原对象；补充元数据 54 LF 与 93 LF 全文读取。只读了这些说明和元数据，没有打开 FCC main、FCC 41-object package 或其完整证明；元数据中的 FCC 身份及作者自查陈述不被当成我的 FCC 阅读。初始 11-source inventory 与最终 21-source inventory 按其实际阶段保留，没有倒填 MPC 当时 pending 状态。

MPC 完整最终 review 的结论确为 stated-scope PASS、必改／阻塞／repair 均零，当前唯一票属于 /root/main_frontier_audit；其 main 298 LF、source 100 LF、execution 60 LF、formula/request 364 LF、source coverage 908 LF 在我的独立旧准备里已实际全文读过。MPC 作者接受不另增加票。源澄清支付的是定位：SSG31 直接供 Gaussian 下界，GM5 供 \(F_x\le\lambda\) 上界；CFK review 实际 211 LF。它们不改变冻结 MPC 的数学。

历史 SSG 的唯一作者仍是 selected-spin；root 的原任务方向和出处核对不回写为 SSG 证明。CMS、QAC 的既有共同作者记录各保留各自时代和分工。当前 MCE1–18、19–24、25–27 的新证明均归 root；selected-spin 的 FCC 有限估计被报告为后续动机，不是 MCE 前提。我的后续核算和本审不变成作者共同推导，也没有继承同名旧角色。

去重限于本次真实读过的来源，结论如下。

| 来源 | 已有结果／具体概率 | 对 MCE 的归属边界 |
| --- | --- | --- |
| CFK F11–14 | 隐藏 marks/current 后的 base colored-FK \(\mathcal B\) 上，\(\rho,\rho_\pm\) 已有所有整数矩及 \((1-2t)^{-1/2}\) 指数矩 ceiling | 全阶 Wick、条件 Jensen 和非负级数机制不是 MCE 首创；本稿明确处理原 \(P\) 下 raw \(C_N/V\) 及其 density costs |
| CMS10–11 | 原完整 \(K_G(N)\) 条件平方下界，以及真实原完成积分 | MCE 从这个下界推 raw 高矩，未再领取 CMS 的有限平方证明或 ordinary bubble 归属 |
| MPC28、32–36 | 原 \(d_R\) 的两项首矩上界和全实数速率；raw 四阶矩与 \(d_R^{2/3}\) 平方插值 | MCE 的全阶／指数尾／\(d_R\log(e/d_R)\) 是后续显式加强，未修改旧 MPC 或把首矩速率重新署名 |
| QAC2–3、8 | 原非负源 scalar Lee–Yang 表示与自然密度 ceiling | 只复用精确源合同；QAC 的 small-ball 和 collapse 下被选正矩不是这里衰减证明的前提 |
| FRA3–7 | \(d\nu_w^o=(W_o/F_o)d\phi\) 的实际 root-mass-biased physical FK；已有 \((2n+1)!!\) 高矩、指数尾及 event logarithmic splitting | 既有指数尾／分割方法有明确先例；该 mass-biased FK 和单流 \(1-e^{-J}\) augmentation 不等于 MCE 的源对加真空双流原 \(P\) |
| GM main/review | 原 current IIC 下确定 Gaussian root-mass 的矩与固定顺序极限；GM5 原齐次 Fourier 卷积合同 | 只使用适用的原 Gaussian envelope，不把 IIC／不同 root bias 或其量词移给适应性完成密度 |

因而本审不作全仓库或全领域“最早高矩／指数矩方法”的断言，也不要求把旧 CFK/FRA 改成新 MCE。被确认的是本稿写出的原法对象、显式常数和后续推论。上述 source-contract 核查没有引入未读的 ACM、FCC 或后续 pool 主稿作为前提。

所有新证明及本审数学均为解析推导。收到的三个 metadata helper 仅全文读过，未 execute/import；我自己的 Python 只经 uv run --no-project 作复制、字节／LF／CR／SHA256／blob／JSON／标签及覆盖 bookkeeping。没有枚举、模拟、CAS、数值或数学程序。实际发生的显示 clipping 及补读、脚本执行和身份记录在 [execution-and-contact.md](../../prior-preparation/execution-and-contact.md)；不把未显示部分当成完整阅读，也不继承作者或其他审者的执行历史。

原 AGENTS 与原 problem 的本人完整阅读、固定 tree/blob 身份、旧 16 对象读取和十个明确未读来源的边界均由先冻准备保存。本阶段不重复无关 GET，不读 AGENTS2／Forum，不改 repository、他人 unit 或旧 scratch/freeze。当前 review 之外没有新增写入；唯一 publisher 仍是 root。

## 11. 限序、适用边界与未解原问题

MCE 的新分析在每个固定实 \(R\) 的既有实际无穷 current/physical-spin 概率上进行。固定 \(R\) 的 \(W<\infty\)、原 \(V>0\) 支付条件可积性；旧 CFK/MPC 先有固定 labels／有限源的 free-volume 和完整分量 passage，再恢复全原 Gaussian 与两个 priors。主文没有在增长 \(R\) 之前交换一个未证全局连接极限，也没有把随机停时的阈值通过 cylinder weak convergence。

有界或 \(L^q(P)\) 密度在这个实际原空间上定义；没有重选生成源、改 \(w/\lambda/\pi\)、加 query、观察潜在分量、延续 proper law 越过 \(T\)、或删去普通未来。只有在这些固定法构造之后，MPC 速率才允许全充分大实 \(R\) 的推论。DSS 在本审旧来源史中存在，但 MCE 没有使用它，尤其没有 Loewner 序或 signed-source 推广。

对原被选物理矩，CMS 的方向是
\[
E_P[j_RE_NU^2]\ \ge\ E_P[j_RX_N^2].
\]
右边衰减不推左边衰减；正的 selected \(U^2\) 与本稿完全相容。要利用 MCE24／27 上界某个实际观测项，仍须另付该项的逐点支配、可观测性、原源系数、实际 density norm、正质量及所有 Gaussian-strength 分母。MCE 既不构造这种 domination，也不支付 augmentation 增量或 native prediction surplus。

这些是主文明确保留的研究边界，不是本次未审完的项目或潜藏必改。本次完整对象没有发现错误公式、非法归一化、隐藏独立性、循环来源或需要审者修补的证明。原临界最近邻自由零场 Z³ 固定纯幂、全正实 mesh、所有 Schwartz 矩、唯一非 Gaussian 共形极限目标仍为 **OPEN**。

**最终处分：本冻结 MCE-v1 可按上述精确范围采用，完整非作者审查 PASS；必改 0，阻塞 0，repair 0。候选及所有来源原字节保持；本票不替代任何后续有限 remainder 或原物理比较的独立证明与审查。**
