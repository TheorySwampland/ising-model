# 第42批：原根分量的平方一致可积性与次三阶矩

Unit仍为 **Ising 3.3.4**。本批正式采用CRB1–22与RUI1–23，各有一份完整非作者审查，均PASS、零必修。新进展是在原proper-\(Q\)根质量中分离静态bubble成本，并在同一个固定 \(H_A\) 族上证明平方一致可积性和每个固定 \(2<p<3\) 矩。原始非Gaussian共形标度极限问题仍 **OPEN，既未证明也未反证**。作者、审者、来源准备与root整合的角色分开；本报告不新增数学票。后继晚时钟候选不作为本批前提。

## 1. 本批结论与原题地位

本批得到原 proper-\(Q\) 四标记整数电流实验的真实第三根矩上界，其额外成本是显式静态平方相关和 \(\mathfrak B_G(w)\)。它使用同一支持并集的辅助 fair component colors，经原源求和得到六点与四点相关函数之积，再把普通 Wick 上包络的45项分为36个开路径项和9个 bubble 项。这个“36＋9”是配对上包络的精确分类，不是把真实第三根矩等同于45项。

任意固定实数 \(R\ge1\) 的原三维临界 full-Gaussian 法则满足同一上界；无需先限制到 \(\mathcal H_A\)。CRB单独给出的尺度一致三矩仍取决于 \(\mathfrak B_R/\lambda_R^2\) 的一致控制。既有固定 \(A\) 的 \(\mathcal H_A\) 包络目前仅给 \(O_A(1+\log R)\)，没有消去这个损失。新采用的RUI通过同根近对／分离三元组分解，另外证明每个固定 \(\mathcal H_A\) 上normalized root squares的统一尾界和所有固定 \(2<p<3\) 矩；它不需要先付完整bubble，也不证明三阶端点。

原题仍 **OPEN**，且目标不削弱：在原零场、单位耦合、free-box 极限临界 \(\mathbb Z^3\) Ising 状态中，须证明存在 \(\Delta_\sigma\in(1/2,1)\) 及一个固定正常数，使固定纯幂归一后的随机温和分布沿全部 \(a\downarrow0\) 在 \(\mathcal S'(\mathbb R^3)\) 中收敛，无子列提取；所有有限组实 Schwartz 测试函数的各阶混合矩同时收敛。极限须非 Gaussian，满足包括 regularity、Euclidean invariance、symmetry、reflection positivity、clustering 的标量 OS 公理；非对角各阶点函数须光滑，二点函数规范为 \(|x-y|^{-2\Delta_\sigma}\)，并在每个 Möbius 变换使所有像点仍为有限不同点的定义域上满足指定共形权重变换律，包括特殊共形变换。本批不证明其中任何完整闭合链条。

明确地，所需场为 \(\Phi_a(f)=c_{\rm norm}a^{3-\Delta_\sigma}\sum_x\sigma_xf(ax)\)，其中一个固定 \(c_{\rm norm}>0\) 与指数均须由结论给出；对所有允许的 \(g\)，须有 \(S_n(gx_1,\ldots,gx_n)=\prod_i\Omega_g(x_i)^{-\Delta_\sigma}S_n(x_1,\ldots,x_n)\)，\(g^*\delta=\Omega_g^2\delta\)。非 Gaussian 要求至少一个实 Schwartz \(f\) 的极限 \(\Phi(f)\) 非 Gaussian。

## 2. 采用对象、角色与历史状态

已原样装配的canonical数学件为 [CRB主稿](../work/colored-root-bubble-third-moment-batch42.md)、[CRB完整审稿](../work/review-colored-root-bubble-third-moment-batch42.md)、[RUI主稿](../work/subcubic-proper-root-moments-batch42.md)和[RUI完整审稿](../work/review-subcubic-proper-root-moments-batch42.md)。[来源](../input/batch42-source.json)保留十二原件、[来源结构](../input/source-structure-subcubic-batch42.json)、两组同行范围与全部历史角色；[采用范围](../input/adoption-scope-batch42.md)列明本批的窄结论。

| 对象 | 本轮作用 | 形成／审查角色 |
|---|---|---|
| native 冻结 CRB 主稿、sources、freeze | 第一数学作者包 | native 形成新颜色三矩应用、源收缩、配对分类与界 |
| native 冻结 RUI 主稿、sources、freeze | 第二数学作者包 | native 独立形成同根近对／分离三元组、small-R空尾及subcubic结论 |
| response 两组 review、sources、freeze | CRB一票＋RUI一票 | 两篇均在形成后首次接收并完整非作者审查；逐项重构，无必修改 |
| root | 研究方向、成稿路由与范围要求 | 不是这两篇候选独立审者；没有提供 CRB/RUI 新恒等式或证明修补 |
| scale 来源结构准备 | 已冻结的纯元数据整合 | root完整读memo／freeze及新增语义字段，独立恢复原结构；新增数学票0 |
| 本报告 | 转述已冻结成果与边界 | response起草、root正式整合；新增数学票0，不重复CRB/RUI票或祖先票 |

各作者三件中的“独立审查 pending”与历史 null 均保留原字节；后到 response 完整 PASS 另行绑定，不回写作者历史。Response 是旧 MR 作者及 HS/HM/DCI 既有审者，但未参与 CRB 或 RUI 形成；TCM 是已读前提，不是 response 的新独审。源账保留原 source records、actual_reading、角色及固定历史 refs，不能转记为 root 或 scale 的全文阅读。

## 3. 原 proper-Q 的有限模型与归一化

令 \(G\) 为有限无自环图，有限非负铁磁耦合、零场 free boundary；允许断开图，零耦合边可删。取非零 \(w\ge0\)，记
\[
X=\sum_zw_z\sigma_z,\quad V=E_GX^2>0,\quad G_{uv}=E_G\sigma_u\sigma_v,\quad F_u=\sum_vw_vG_{uv},\quad F_* =\max_uF_u>0,
\quad c=E_GX^4/V^2\in[1,3],\quad \mathfrak B_G(w)=\sum_{u,v}w_uw_vG_{uv}^2.\tag{B42.1}
\]
这里的 \(c\) 是四阶矩比值，和原题尚待证明存在的固定场归一常数无关。\(\mathfrak B\) 也不是旧 \(\mathcal B(\delta)\)、ordinary deletion loss、Binder remainder 或历史预算。

写 \(g_G(A)=Z_G^A/Z_G^0\)，源边界按 XOR；原实验先抽四个 ordered physical marks，再抽同图整数电流：
\[
Q(a,b,x,y)=\frac{w_aw_bw_xw_y\,g_G(a\triangle b\triangle x\triangle y)}{cV^2},\qquad (n_1,n_2)\mid(a,b,x,y)\sim P_G^{abxy,0}.\tag{B42.2}
\]
零质量 tuple 不抽取不存在的条件 sourced law；后续无除法恒等式仍纳入这些零项。源抵消不删除物理标记、权重或 roots。令 \(C_z\) 是这两条原整数电流正支持并集的完整分量，包含 singleton，\(M_a=\sum_{z\in C_a}w_z\)、\(M_b=\sum_{z\in C_b}w_z\)、\(M_w=M_a+M_b\)。共同分量故意重复计数。法则没有改成 pair-pair、pair-vacuum、五标 switched \(\Pi\) 或 FK。

## 4. 同一支持并集上的 exact color/source 接口

条件于原 marks 与两 currents，给每个完整 union component 一个独立 fair sign \(\epsilon_C\)，令 \(\eta_z=\epsilon_{C_z}\)、\(Y_{\rm col}=\sum_zw_z\eta_z\)。这是保留原边际的辅助随机化；它不是新 Ising spin，也不增加原 NS 可见资料。

对 even formal list \(B\)，色矩等于“每个分量含偶数次 \(B\) 出现”的可行事件 \(\mathcal F_B\)。普通 switching 在同一 total integer multigraph 上给
\[
E_{\rm col}\prod_{z\in B}\eta_z=\mathbf1_{\mathcal F_B},\qquad
g_G(A)E_G^{A,0}\mathbf1_{\mathcal F_B}=g_G(A\triangle B)g_G(B).\tag{B42.3}
\]
右式采用无除法形式，因此不可行 \(A\)、空 \(B\)、全部源抵消及物理标签重复都包括在内。完整整数支持中的正偶数 counts 不可略去。一般 switching 与 fair-component coloring 保留旧来源归属。

对每个固定 current realization，真正非负式在颜色平均之后成立：
\[
E_{\rm col}[\eta_aY_{\rm col}^3]
=M_a^3+3M_a\sum_{C\ne C_a}\Big(\sum_{z\in C}w_z\Big)^2\ge M_a^3.\tag{B42.4}
\]
这项非负性不能前移到逐色样本。取 \(A=(a,b,x,y)\)、\(B=(a,u,v,z)\)，按原四标 prior 求和准确取消 \(g_G(A)\)，得到
\[
cV^2E_QE_{\rm col}[\eta_aY_{\rm col}^3]
=\sum_{a,b,x,y,u,v,z}w_aw_bw_xw_yw_uw_vw_z\,g_G(b\triangle x\triangle y\triangle u\triangle v\triangle z)g_G(a\triangle u\triangle v\triangle z).\tag{B42.5}
\]
这是同原 law、同 \(cV^2\) 的七物理位置和；\(a\) 的 parity 在第一个 factor 消去，\(w_a\) 仍在。非负交叉项可以为上界舍弃，但不因此取得 signed-drift 抵消或预算。

## 5. 普通 Wick 上包络的36＋9分类

只用修复后普通有标号 Wick domination，不用已撤销的“实际 Ising spectator 高阶 defect”界。六点 factor 有15配对，四点 factor有3配对。把七个形式位置画为45个配对并图：\(a,b,x,y\) 度1，\(u,v,z\) 度2。即便若干物理位置重合，形式位置及其独立源和仍保留。

固定四点配对，它把 \(a\) 连到 observer \(i\)，另两个 observers \(j,k\) 相连。闭圈只能是两色都取 \(j-k\) 的双边。六点配对的余下 \(i\) 可连 \(b,x,y\) 中任一位置，故每个四点配对有3个 bubble 项，合9项；其余36项是两条 open paths。

定义含 \(k\) 个内部 observer 的源权路径和 \(P_k\)。逐端点求和给 \(P_0=V\)、\(P_k\le F_*^kV\)。9项各准确因子化为 \(P_1P_0\mathfrak B_G(w)\)，36项各为某个 \(P_kP_{3-k}\)。于是
\[
E_QM_a^3\le\frac{36F_*^3+9F_*\mathfrak B_G(w)}c,
\qquad E_QM_w^3\le\frac{288F_*^3+72F_*\mathfrak B_G(w)}c.\tag{B42.6}
\]
第二式用 \((s+t)^3\le4(s^3+t^3)\) 与原 ordered \(a,b\) 对称，合计系数8；相同 root/component 也成立。此分类为纸笔论证，未做程序枚举。

## 6. 原临界 full-Gaussian 的每个实尺度

先在原 \(\mathbb Z^3\) 临界 free-box exhaustion 中固定 even sources 与有限 observers。既有 KS／critical-rooted 给实际 sourced currents、完整 rooted support a.s.有限及有限组完整 rooted-support data 的 TV；加 fair colors 是 Markov kernel。只需要该支持资料与 connectivity partition，不宣称全无限 integer-array TV，也不要求随 marks 一致的源倾斜常数。

然后固定任意实数 \(R\ge1\)，使用未截断的
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad W_R=\sum_xw_R(x)<\infty,\quad
\lambda_R=\sum_xw_R(x)G(0,x),\quad \mathfrak B_R=\sum_{u,v}w_R(u)w_R(v)G(u,v)^2.\tag{B42.7}
\]
在 fixed-source 外盒过限之后移除 observer/source cutoffs：每个单根质量与绝对颜色和各不超过 \(W_R\)，四标 prior 的未归一分子由四重源积支配，B42.5 的七位置和由 \(W_R^7\) 支配，\(c_RV_R^2>0\)。因此是原 proper-\(Q_R\) 的真实矩传递，不是一个未识别盒极限。

平移不变原相关函数的正谱测度与离散 Gaussian 正 Fourier transform 给 \(F_{R,u}\le F_{R,0}=\lambda_R\)；截断 free-box 的响应由 full 原响应支配。故对每个实 \(R\ge1\)，
\[
E_{Q_R}M_a^3\le\frac{36\lambda_R^3+9\lambda_R\mathfrak B_R}{c_R},\quad
E_{Q_R}M_w^3\le\frac{288\lambda_R^3+72\lambda_R\mathfrak B_R}{c_R},\quad c_R=3-2\delta_R\in[1,3].\tag{B42.8}
\]
这里 \(\delta_R=(3V_R^2-E X_R^4)/(2V_R^2)\)。这是逐个 fixed-R 的陈述，不是无条件 uniform-R 三矩或 growing-R/外盒联合误差界，也未将任意删图赋予同一个平移谱结论。

## 7. 已有 H 包络只给对数

对一个固定有限 \(A\)，严格使用 HS 的原 \(\mathcal H_A\)：内区 \(|d|_\infty\le R\) 有 \(G(d)\le A\lambda_RR^{-3/2}(1+|d|_\infty)^{-3/2}\)，外区有 \(G(d)\le A\lambda_RR^{-3}\)。不主张所有大尺度落入同一个 \(\mathcal H_A\)，也不允许无控制地逐 \(R\) 改选 \(A\)。非空族本身迫使 \(A>0\)。

完成平方给 \(\sum_uw_R(u)w_R(u-d)\le CR^3e^{-|d|^2/(4R^2)}\)，常数对 half-lattice shift 与所有实 \(R\ge1\) 一致。内区平方相关的临界 shell 和为 \(\sum_{n\le R}(1+n)^{-1}\)，外区完整 Gaussian 尾仍保留。因此
\[
\mathfrak B_R\le CA^2\lambda_R^2(1+\log R),\qquad R\in\mathcal H_A.\tag{B42.9}
\]
这个式子只给 normalized third root moments 的 \(O_A(1+\log R)\)。\(\mathcal H_A\) 无界本身不足以去掉 log。

## 8. CRB 单独的原事件界与条件 UI

本节单独记 \(b_R=\mathfrak B_R/\lambda_R^2\)。对原 proper marked-current 实验的任意事件 \(E\)，Hölder 与旧 RM 二矩分别给
\[
\frac{E_{Q_R}[M_w\mathbf1_E]}{\lambda_R}
\le\min\left\{\left(\frac{288+72b_R}{c_R}\right)^{1/3}Q_R(E)^{2/3},\ \sqrt{60/c_R}\,Q_R(E)^{1/2}\right\}.\tag{B42.10}
\]
允许 \(E\) 含同一原 nominal history 或 retained flags；不能先删掉这些 flags 改法则后引用。特定 time cost 若要使用此式，还需其已有的同-law root-domination 定理，不是本批自动取得 occupation 预算。

就CRB这一条上界单独而言，在一个明示的实际 scale family 上，若额外知道 \(\sup_Rb_R<\infty\)，则 B42.8 给 normalized root 的统一三矩，并给 \((M_w/\lambda_R)^2\) 的一致可积性。此前二矩仅自动给 \(M_w/\lambda_R\) 本身的 UI。仅用 B42.9 时，事件界保留 \((1+\log R)^{1/3}\)；无额外速率关系不得在 scale/tail 两参数极限中删除。

HM 的有限树 two-visit 失效例、TCM 源和后正部 \(\Xi\)、DCI 的已付交叉项及剩余 \(Y\) 都保持既有边界。CRB 从同原 union 的颜色矩给另一条上界，不声称因此付清 \(\Xi\)、\(Y\)、\(L_H-L_G\) 或低尾/capture。CRB与本批新增RUI均没有证明静态 bubble 比率一致有界，也没有证明其不可能有界。RUI将以独立分解补上固定H_A内的平方UI，不能倒述为CRB已独自给出该无bubble前提结论。

## 9. RUI：原同根近对的已付质量

以下严格保留原 \(Q_R\)、完整Gaussian源、原 roots及同一个固定有限 \(A>0\) 的 \(\mathcal H_A\)。不另假设 \(\delta_R\to0\)，不改变目标分布，不先条件化marks或history。记 \(Z_a=M_a/\lambda_R\)、\(Z_w=M_w/\lambda_R\)。Gaussian完成平方与原齐次谱比较给
\[
c_0R^3\lambda_R\le V_R\le C_1R^3\lambda_R,\qquad W_R\le C_1R^3,
\qquad Z_a\le K_AR^{3/2}\quad(R\in\mathcal H_A),\quad K_A\ge1.\tag{B42.11}
\]
最后一式使用H_A在d=0处的 \(1\le A\lambda_RR^{-3/2}\)，是每个样本的确定性界。常数与R、L、history无关；不将这些齐次响应比较套到随机删图上。

取 \(0<\varepsilon\le1\)、实际实数 \(r=\varepsilon R\)，在同一已抽 \(K_a=C_a\) 上定义含对角的近对质量
\[
P_\varepsilon=\sum_{u,v}w_R(u)w_R(v)\mathbf1_{\{u,v\in K_a\}}\mathbf1_{\{|u-v|_\infty\le r\}}.\tag{B42.12}
\]
已审的原proper-Q两访输入RM10是 \(Q_R\{u,v\in K_a\}\le9F_{R,u}F_{R,v}G(u,v)/(c_RV_R)+6F_{R,u}^2F_{R,v}^2/(c_RV_R^2)\)，包含重复位置。将它乘两observer源权并保留距离限制，由H_A内区的 \(\sum_{|d|_\infty\le r}G(d)\le CA\lambda_RR^{-3/2}(1+r)^{3/2}\) 与B42.11得到
\[
E_{Q_R}P_\varepsilon\le C_A\lambda_R^2(\varepsilon+R^{-1})^{3/2}.\tag{B42.13}
\]
这是原同root的annealed和，不是新抽pair的条件概率。\(r<1\) 只剩对角时仍合法；不能提前丢掉 \(R^{-3/2}\) 的lattice误差。

## 10. 分离三元组和截断 bubble

令 \(S_\varepsilon\) 为 \(\sum_{u,v,z}w_R(u)w_R(v)w_R(z)\mathbf1_{\{u,v,z\in K_a\}}\) 在每个求和项中再乘三对observer的sup-distance均严格大于r的指标。平均颜色后的 \(\mathbf1_{\{u,v,z\in K_a\}}\le E_{\rm col}[\eta_a\eta_u\eta_v\eta_z]\) 允许在B42.5的原源收缩中保留这个确定性observer指标。

36个open diagrams去掉距离限制；每个bubble双边连接两名observers，所以9项的该双边都真正满足距离>r。仅去掉其他限制后，得到
\[
\mathfrak B_R^{>r}=\sum_{u,v:\,|u-v|_\infty>r}w_R(u)w_R(v)G(u,v)^2,
\qquad E_{Q_R}S_\varepsilon\le\frac{36\lambda_R^3+9\lambda_R\mathfrak B_R^{>r}}{c_R}
\le C_A\lambda_R^3[1+\log(1/\varepsilon)].\tag{B42.14}
\]
内区shell和从r而非0起算；r≥1时为 \(O(1+\log(R/r))\)，r<1时零位移已排除且 \(\log R\le\log(1/\varepsilon)\)。外区完整Gaussian尾贡献有界。因此此对数只依赖相对距离ε，不依赖未限的R。这未证明完整 \(\mathfrak B_R/\lambda_R^2\) 一致有界，也没有排除observer与任一原mark重合；observer互撞只使分离指标为0。

## 11. 同一分量的分解、小尺度空尾与统一平方尾

每个ordered triple要么分离，要么三对之中至少一对在距离r内。固定close pair后，第三个observer仍在同一个K_a求和。因此有如下逐样本分解及对任意L>0的期望界：
\[
M_a^3\le S_\varepsilon+3M_aP_\varepsilon,
\qquad E_{Q_R}[Z_a^2\mathbf1_{\{Z_a>L\}}]
\le C_A\left\{\frac{1+\log(1/\varepsilon)}L+(\varepsilon+R^{-1})^{3/2}\right\}.\tag{B42.15}
\]
第二式在 \(M_a>L\lambda_R\) 上除以正M_a，再使用B42.13–14；没有把 \(E[M_aP_\varepsilon]\) 拆成独立乘积，也不以小L²直接推平方近似。

固定L≥1，若 \(R<(L/K_A)^{2/3}\)，由B42.11得尾事件为空。其余R有 \(R^{-3/2}\le K_A/L\)。选择 \(\varepsilon=L^{-2/3}\)，便有 \((\varepsilon+R^{-1})^{3/2}\le\sqrt2(1+K_A)/L\)。这一步保留并支付对角项，同时覆盖所有有界或无界实半径。继而用 \((s+t)^2\mathbf1_{s+t>L}\le4s^2\mathbf1_{s>L/2}+4t^2\mathbf1_{t>L/2}\)、原ordered-root对称及L<2时旧RM二矩，得到
\[
\sup_{R\in\mathcal H_A}E_{Q_R}[Z_a^2\mathbf1_{\{Z_a>L\}}]
\le C_A\frac{\log(eL)}L,\qquad
\sup_{R\in\mathcal H_A}E_{Q_R}[Z_w^2\mathbf1_{\{Z_w>L\}}]
\le C_A\frac{\log(eL)}L,\quad L\ge1.\tag{B42.16}
\]
空H_A族无应用；非空族全程只使用一个固定A。该结论不需要选定R→∞的子列、δcollapse或δ的收敛速率。共同root component仍被计两次，未用两根独立。

## 12. 已付次三阶矩与原事件界，未付端点与费用

对每个固定 \(2<p<3\)，Tonelli的精确式 \(E Z_w^p=(p-2)\int_0^\infty t^{p-3}E[Z_w^2\mathbf1_{Z_w>t}]dt\) 与B42.16给
\[
\sup_{R\in\mathcal H_A}E_{Q_R}Z_w^p\le C_{A,p}<\infty,\qquad
\{Z_w^2:R\in\mathcal H_A\}\text{ 一致可积}.\tag{B42.17}
\]
尾积分为 \(\int_1^\infty t^{p-4}(1+\log t)dt=(3-p)^{-1}+(3-p)^{-2}\)，所以常数可在p↑3时发散，p=3并未付。平方UI也可直接由B42.16取L=√K得到。

对同一原proper marked-current record的任意事件E，Hölder给
\[
\frac{E_{Q_R}[M_w\mathbf1_E]}{\lambda_R}\le C_{A,p}^{1/p}Q_R(E)^{1-1/p},\qquad
\frac{E_{Q_R}[M_w^2\mathbf1_E]}{\lambda_R^2}\le C_{A,p}^{2/p}Q_R(E)^{1-2/p},\qquad R\in\mathcal H_A.\tag{B42.18}
\]
这是同原法则的annealed事件界，不是给定target pair／history后的条件矩界。任意NS时钟或信息费用只有先有自己的同-law路径支配才能调用；RUI并未自动支付inverse source、target factor \(B_{xy}\)、unweighted clock或CP erasure。

RUI的critical passage先沿CRB/RM既有顺序：固定有限物理labels和observers，过free outer boxes，利用finite positive witnesses或完整rooted-support TV；确定性距离指标不依赖盒或current颜色。每个fixedR用单根≤W_R、近对≤W_R²、三元组≤W_R³和七标签≤W_R⁷，再移full-Gaussian source/observer cuts；最后才在已构造的law族上变动R与L。无uniform-mark source tilt、无growing-R外盒交换，也不需要把不连续的随机stop一起过限。原完整record及其共同stop可以保持附着。

本批因此将固定H_A内平方UI从CRB单独的“需另付完整bubble”条件中解除，却没有消除其他范围边界：p=3一致矩、完整bubble比率、无H的全实尺度、任意collapse序列与固定H_A的交会、signed deletion-capacity drift及occupation正幅度仍未证明。旧all-real RM二矩保持；H_A上的更高矩不得被改写成无H的all-real结论。原始非Gaussian共形标度极限目标仍OPEN。

## 13. 实际接续、来源与阅读范围

第41研究提交 [6904452e](https://github.com/TheorySwampland/ising-model/commit/6904452e7c50699bd66910a004b2993146ef6688)已完成：40个完整原始UTF-8 body共3,042,451 B逐字节及五身份核准；单独回执 [dc7add03](https://github.com/TheorySwampland/ising-model/commit/dc7add036307a15c3763c9aebf2e491e6cc3dc23)的62,541 B／1,306 LF同样完整核准。两次CAS均首次成功。其实际父、树和完整raw记录保存在本批来源，旧B40 UNKNOWN与恢复留在原历史中，不因本次成功而删除。

[本批只读地图](../input/remote-main-intake-batch42.md)固定main dc7add036307a15c3763c9aebf2e491e6cc3dc23、tree43e0759599e2cf8b9775fc7063eedb904f358748，12,594非目录叶、13个平等unit、本unit908叶。19部分不可变子树组装采用1fresh／18按SHA复用cache；root和scale分别核准全部1,157个Git tree hash。本unit902旧非导航中899本地逐blob核同，3个remote-only保原mode/type/blob；六导航before匹配基线。相对第41 intake有439路径变化：417新增、22修改、0删除；本unit41、其他398。后续只读main e5b463fdab81ad0e6de160d8142e42d6b302229d已有其他unit138路径变化，本unit908叶及AGENTS仍全同；它是保护核查，不替换数学采用基线或预设发布父。

十二数学／审稿原件267,046 B／3,490 LF，加三件来源元数据、三件旧同行范围和三件本批root同行范围，共21个原样副本862,362 B／14,470 LF。八份原JSON与四个内嵌作者UTF-8字符串可逐byte恢复；RUI的六处prior provenance和六处内嵌重复另列。四份顶层作者／审者账42条、15不同本地blob，原32绑定／10null不改。递归身份stored126＋decoded84＝210次／38路径；与十二原件合39blob。历史绑定47＋22次归十个ref/path/blob三元组、同一399c3ff0固定ref。Null32＋17和含pending字符串8＋6分层保存。当前旁匹配38/42条、13blob／45路径含mirror，不统称canonical，不回填原null。

Root已完整读CRB224／审119、RUI244／审99及两组作者账、各完整freeze、审者所有非内嵌源记录；四个内嵌原作者字符串与已读原件逐byte恢复。来源结构memo19／freeze324及计划新增语义字段完整读，210身份指针逐项重解析并重核；旧actor阅读不转记为root。CRB审查的1046 fresh LF＋1107 retained-disjoint、RUI审查的373＋1097各保原口径，不相加冒称不同论文或新票。Scale随后完整读四数学正文及combined草稿两件共1173 LF，仅为转录准备，没有提前对正式版给PASS。

原CRB草稿两件及新combined201-LF草稿／286-LF companion均冻结不改；本报告用六处可逆文本替换加入实际事实，B42.1–18显示块逐字保持。Root两次早期错误元数据文件名、一次架构文件名误写均为只读定位失败，随后按真实路径补读；RUI source7小段与combined聚合显示截断均补全。同行339报告一次显示缺段另完整补读LF145–210。所有原作者、审者、来源准备、root执行史与pending/null原样；数学程序、枚举、模拟、符号计算、收到helper和旧数学checker执行为0。本批root仅自写uv元数据与文本装配。

## 14. 各unit的相关前沿与后继范围

[Root同行范围](../work/peer-report-scope-batch42.md)严格限固定dc7add的九份完整报告，共143,026 B／2,125 LF，不继承其所链接底稿或独审阅读。[前批后到范围](../work/previous-peer-scope-batch42.md)则保response此前六报告及EH主稿／审稿的原读域；root仅完整读该memo与两个JSON，不转记那八份正文。它们均不因unit编号获得优先地位，也不作为CRB／RUI的新增数学前提。

最直接相关的是3.3.1 P46的原加权断连事件目标球局部化，以及3.3.3 CD-v2的截断失配完成终端方差预算。前者保原辅助源法则、\(s_2/s'\)和四个外域partition因子；后者保同一个 \(J_g\) 及可测范围，不能用未来 \(P\) 完成记录直接换成 \(Q\) 完成。3.3.3的IIC无限相交仍区别固定半径与随尺度增长窗口，其MC／NFK反例只排除各自明示的指定共同核。3.3.2固定margin仍需原FK／场响应预算；3.3.7的Lee–Yang倾斜属于改变的法则；3.3.8的积分score路径长度和3.3.9的原始pin／响应预算仍未支付。具体假设和报告身份见同行范围，不由报告名称扩张采用。

本批接下来可将原事件尾界与已审的同-law路径支配结合，但任何晚／早时钟或source-inverse结论均须另有完整证明和非作者审查。B42没有自动支付这些费用。固定 \(H_A\) 内平方UI现已支付；\(p=3\)、完整bubble一致界、无H的全实尺度高矩、任意collapse族与固定 \(H_A\) 的交会，以及原始完整共形极限仍需继续证明。

[最终转录](../work/check-batch42-report-transcription.md)与[manifest](../check/batch42-manifest.json)记录正式送审和发布对象。实际提交前再次读取fresh main与完整树，核本unit／AGENTS并保每个未选叶mode/type/blob；使用实际父和非强制条件更新。实际研究commit、所有完整raw字节回读及独立回执只在执行之后记录。
