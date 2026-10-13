# SPL 之前的纯旧来源合同：FPM 与必要 GRM／CMU

Actor /root/p70_source_recovery，Ising 3.3.3。这个包是旧来源准备，0 新数学、0 新独立票、0 SPL 判断。进入本包时未读 FPM 新证明；现在已完整读 FPM 原稿335 LF、全部28式及未编号推导、完整请求与自检、完整非作者审查210 LF、覆盖与真实形成／来源／执行、实际作者接受87 LF。身份见 source-identities.json。SPL 冻结交付消息在本包准备期间收到，但正文及其支持件截至本包冻结尚未打开。

## 1. 接收对象、角色和时间

FPM 原作者是 /root/blc_adoption_recovery；完整非作者 reviewer 是 /root/positive_response_recovery。前者有旧 BLC 接续接受和 QRC/CQA/ARB 审查角色，后者有旧 QRC/WMJ/APQ/OCM 作者角色。各角色在实际正文中披露，不叫主题盲审；旧来源角色没有变成 FPM 新证明共同作者。当前接收者本人是 CQA 作者、WMJ/APQ/OCM 整审者，既未形成 FPM 新证明，也不在这里补投 FPM 票。

| 固定对象 | 实际冻结及状态 | 身份 |
| --- | --- | --- |
| FPM main335 LF | 原稿冻结2026-10-13 00:07:10.071013 UTC；历史 pending 字样保留 | SHA256 1b70a356e6b1f56f57cb439e928b40534f74e12b0446b89a4633a01bee4116f0；blob9fb6acb4dc20a1d331c080716a76b84195cdf99d |
| FPM整审210 LF | 00:25:48.672377 冻结；1完整票，0必改／阻断／修补 | SHA2567ef8265881aa2ac5c2a83d08d3abddf826f3b0999b5c170daad0eadbe14a5fce；blobfa328db34954ab72862bb6360838e978e0cd371f |
| 实际原作者接受87 LF | 00:33:56.392399 冻结；全文接受原稿与审稿原范围，0额外票 | SHA256802a794231eed173cc8d5def22153e66180f0ab40d64a7263d1106d476ea9d47；bloba8cb1c619011b068e31c9cd4d3d38d5745299717 |

原形成从23:28:45的未证 \((2,2)\) 费用开始，parent批准收窄到 \((1,1)\)；23:46记录已有双预算约化，23:58后续记录保存单对 \(\mathfrak L\) 路线。初稿排版与若干量词说明在冻结前由作者改正，不是本次整审修补。原更强 \((2,2)\) 费用没有追认已证。实际作者在接受时暂停了未来 static-pair-sum；新路线不作为 FPM 的前提。

## 2. 原模型、原分母、原终止及原观察

FPM1–5沿用最近邻临界自由零场 \(\mathbb Z^3\)；每个实 \(R\geq1\) 的完整 Gaussian 权 \(w\)，\(W=\sum w\)，\(F_a=\sum_zG(a-z)w_z\)，\(\lambda=F_0\)，\(V=\sum_aw_aF_a\)。\(0<F_a\leq\lambda\)，\(V\geq c_GW\lambda\)。这些是齐次未删图两点函数，不能施于随机终端删图。

两个独立**有序原 prior** 均为 \(\pi(a,b)=w_aw_bG_{ab}/V\)。在其条件下是真正第一源 \(a\triangle b\) 的整数 current 加真正第二真空 current，全部物理重合保留。原 likelihood
\[
\xi=\frac{g(a\triangle b\triangle x\triangle y)}{G_{ab}G_{xy}},
\qquad
\xi\geq1,\quad E\xi=3-2\delta\leq3.
\]
普通 SP policy 仅用生成对与 parity 的固定次序，完整普通池不由独立 target \(x,y\) 决定。池 \(E\) 保留所有实际查询零边端点与生成根，\(W_E>0\)；完整 raw 根 \(K\) 与 \(E\) 不同。任意隐藏 \(j\) 或 proper 提早终止的池不自动 target-blind。

原完整整数记录、raw-component第二色、真实零边 augmentation、第一色决定同一 full physical field；不把它换成终端删图 H 的自旋场。令 \(X=W_E/\lambda\)，\(\rho=\sum_CW_C^2/V\)。同一 CMU/PPD 物理观察的实际系数满足
\[
0\leq J_j=E\!\left[\frac{jT_N}{\lambda VW_E}\right]
\leq3E_{\overline P}[jX\rho]\leq3E_{\overline P}[\xi X\rho]
\quad(0\leq j\leq\xi),
\]
其中 \(j\) 是原 precolor 变量；这是 full-kernel 成本上界及原有非负性，不支付正 \(J\)。不能把固定第二色的有符号第一色项改成逐项正值；不能读第一色后选 \(j\)。原 observer／Gaussian seed 未作任何更换；本准备没有加观察通道定理。

## 3. 已支付的旧矩与准确条件域

GRM10/13 原固定正整数阶 \(n\)，所有实 \(R\geq1\)，原 sourced-plus-vacuum 混合：
\[
E(W_K/\lambda)^n\leq C_n,\qquad EX^n\leq p^{-n}C_n,\qquad
p=\tanh^2\beta_c,\quad C_2=2,\ C_4=188.
\]
CMU 原 vacuum colored-FK 场律 \(B\) 满足 \(E_B\rho^k\leq k!\)，完整物理 field marginal 是 \(\rho B\)，所以 \(E_{\overline P}\rho^2\leq6,\ E_{\overline P}\rho^4\leq120\)。后者是 field-only 密度，不是完整隐藏 current 空间的密度。不得把 \(j\)、\(\xi\) 或 record 任意消去。

原 parity conditioning \(\mathcal H_{\rm par}\) 含生成／target marks，故 \(\xi\) 可测；\(\rho\) 不在其中。真实 padding 经 Jensen 和 tower 给
\[
E[\xi X^n]\leq p^{-n}E[\xi(W_K/\lambda)^n].
\]
这里不能免费再乘 \(\rho^2\) 后塞回条件期望；FPM用加权 Cauchy 而非这种不合法抽出。

## 4. FPM 的精确 first-power 约化

以下均为已完整读的 FPM7–22 原结果，不是本准备的新推导。对非负 target-blind \(Z\)，令
\[
\Phi_{ab}=\langle\sigma_a\sigma_bM_w^2\rangle,\quad
r_{ab}=\frac{\Phi_{ab}}{VG_{ab}},\quad
\mu(a)=\frac{w_aF_a}{V},\quad d_{ab}=\frac{F_aF_b}{VG_{ab}}.
\]
真实 target sum 是 \(E[\xi Z]=E[r_{ab}Z]\)；条件 current 律仍保留 \(1/G_{ab}\)。有 \(\pi d=\mu\otimes\mu\)，\(\max(1,d)\leq r\leq1+2d\)。这是从原律导出的确定比较权，没有建立一个可以替换原实验的 prior。

根平方成本 \(C_2=\sum_{ab}\mu(a)\mu(b)E^{ab,0}(W_K/\lambda)^2\)。原 GM6 fixed-source deletion-square 给 \(C_2+D_2=T_2\)，\(D_2\geq0\)，其中
\[
T_2=\frac2{V^2\lambda^2}\sum_{a,b,u,v}
\frac{w_aw_bF_aF_bw_uw_vG_{uv}G_{au}G_{bv}}{G_{ab}}.
\]
真正删除平方是 \(G-G_{\mathbb Z^3\setminus K}\) 的平方；不得把其扔掉后宣称 \(C_2\) 与 \(T_2\) 一致有界等价。\(C_2\leq E[\xi(W_K/\lambda)^2]\leq2+2C_2\) 才是原平方成本的比较。

原 \(\xi\)-weighted field marginal 为
\[
\Xi B,\quad
\Xi=\frac1{V^2}\sum_{ab}\frac{w_aw_b\Phi_{ab}}{G_{ab}}1_{\{a\leftrightarrow b\}}.
\]
令 \(L=V^{-2}\sum_{ab}w_aw_bF_aF_b\,1_{\{a\leftrightarrow b\}}/G_{ab}\)，则 \(E_BL=1\)，\(\max(\rho,L)\leq\Xi\leq\rho+2L\)。令 \(F_2=E_B[L\rho^2]\)，有 \(F_2\leq E[\xi\rho^2]\leq6+2F_2\)。

第一色的同／不同完整分量展开与有限 switching 配对（包括所有标签重合）给出
\[
F_2\leq3+12\mathfrak L,\qquad
\mathfrak L=\frac1{V^3}\sum_{ab}\frac{w_aw_bF_a^2F_b^2}{G_{ab}}
=E_\pi d^2\geq1.
\]
原场选择密度只有一个 \(G_{ab}^{-1}\)；\(\mathfrak L\) 不是 \(E\xi^2\)。所有这些非负和在固定 \(R\) 由正路径下界和 Gaussian 衰减有限，但这不产生尺度一致常数。

FPM20及22的两个合法充分上界为
\[
E[\xi X\rho]\leq
p^{-1}\sqrt{(2+2C_2)(6+2F_2)}
\leq p^{-1}\sqrt{(2+2T_2)(12+24\mathfrak L)},
\]
\[
E[\xi X\rho]\leq p^{-1}
\left(\sqrt{12}+2(188\cdot120)^{1/4}\sqrt{\mathfrak L}\right).
\]
有限测度 \(\xi\overline P\) 的 Cauchy 不另乘 \(E\xi\)。后式应用于真实普通 target-blind \(X\rho\)，只留下单个静态对成本的充分测试。矩之间允许相关，不假定独立。没有声称这些充分测试是 positive \(J\) 或 all-real 端点的必要条件。

## 5. 有条件的费用支付与明确未付项

FPM23要求一族尺度上有固定 \(a_0>0,b_0\geq0\)：
\[
G(z)\geq a_0\lambda_R R^{-3}e^{-b_0|z|_1/R}.
\]
FPM24–27的 Gaussian dilation／卷积核算在此**明列条件**下使 \(T_2,\mathfrak L\) 一致有界。使用 \(K_{b_0}=2\sqrt2e^{3b_0^2}\)、\(W\geq w_0R^3\)、\(V\geq c_GW\lambda\)；这些所有原归一量保留。CMU16已在同一固定 corridor 的充分大尺度给该类下界， bounded remainder 用原路径和 Gaussian 处理。CMU既有更强 corridor成果保留优先；FPM没有第一次创造 corridor payment，也没有为所有实 \(R\) 证明FPM23。

FPM28在原模型给不同源点的插入矩阵 \(S_{ab}=F_aF_b/G_{ab}\) 的二阶主子式严格负，因为 \(0<G_{ab}\leq\tanh(6\beta_c)<1\)。这阻止无根据的 PSD trace 延伸；不证明 \(T_2\) 发散或希望的标量上界不可能。原 \(A=\sqrt w\,G\,\sqrt w\) 的正算子收缩不能直接在含逆源插入后继续使用。省掉原混合权、用三角相关不等式留 \(W/\lambda\)，或把 \(\theta<1\) 当 \(\theta=1\)，都没有补掉原费用。

原有限图 fixed-source／完整分量构造先取临界自由无限体积极限；然后对固定 \(R\) 的非负 Gaussian 和用 Tonelli／已经证实的固定 \(R\) 支配；尺度变化最后处理。不能以局部 weak convergence 直接控制完整根或尾部，不能先停止为有限图再悄悄换尺度。

Theorem1.3原来源的这次个人接收单列 primary-dcp-theorem13-reception.md。FPM 原稿不以它支付 all-real 端点；这里没有在纯准备中把二者组合成新定理。

## 6. 真正来源深度

FPM完整主文、整篇审稿及原作者接受是本次新全文读的直接合同。GRM/ATR和CMU main、完整审稿、真实作者接受采用**本actor**已完整读过且这次当前字节重新匹配的版本；SP/PPD/CFK完整旧读域也按本人的已冻结账保留。三份 received helper 仅作身份字节绑定，未作语义全文读，更未执行。

FPM所列 SSG main/review 与 GM main/review 在本纯准备中是**元数据及 FPM 已读正文中的明确转引合同**；没有把 FPM作者或reviewer的完整读域继承为本人对这四份来源的新全文读。若下一候选真正依赖其独立证明，届时按该候选实际用途完成必要深度。本准备不展开全部 OM/AM59/CT/BFV/WPV 等祖先，也不把未读原论文当作已读。

SP存在的作者integration不等于全稿作者接受；CFK未找到的native接受和早版本body缺口按本人的旧有限来源账保留。FPM这次自身的原作者接受原件真实在场且已全文亲读，不能混成上述历史缺口。所有unit按实际假设、证明和来源判断。原 positive J、全尺度 first-power 一致费、likelihood尾、adaptive累计转移与原非Gaussian共形full-limit目标均保持未付的实际边界。
