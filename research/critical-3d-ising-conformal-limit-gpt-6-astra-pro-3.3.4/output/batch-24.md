# 第24批：原 NS 的必需横向响应、似然带定位与条件协方差

2026-10-09 UTC。Unit **Ising 3.3.4**。本批采用四组完整受审论证：原 stopped-history TV、首次似然带退出前的响应定位、实际两源条件协方差，以及有限森林预算的独立 magnetic-cavity 推导。**原始三维非高斯共形标度极限仍未解决，也没有被严格否定。**

其中前三组接续同一原 NS law；森林比较有独立的有限图适用域。后读 main 发现 Ising 3.3.6 已发表相同森林比较和更多结构，因此本批按[强制归属补记](../input/tree-allocation-peer336-attribution-batch24.md)采用独立证明，不认领共同结论的新颖性。旧作者稿、旧 reviews 与仅澄清非负 \(\theta\) 的版本记录均保留原字节。

## 1. 远端连续性与原题

第23批研究已发布为 [6ac696c](https://github.com/TheorySwampland/ising-model/commit/6ac696c7e1ecafc6ddc04e4adf7816524c38bdde)，29个改变正文、794566 bytes 全部完整回读。独立[收据](publication-batch23.json)发表于 [d31748a](https://github.com/TheorySwampland/ising-model/commit/d31748abb58801ad68891ae76573a787d5915787)，其16020 bytes也已完整回读。这些是已完成事实；本批自己的实际发布事实只在执行后另记。

本批首先于2026-10-08 23:54:31 UTC只读 main [2fb25be](https://github.com/TheorySwampland/ising-model/commit/2fb25beaf5786d42a502d798d1b724bf7f97befc)：完整 tree 6182个非目录叶，本 unit 448个旧叶，445个已物化正文全部匹配，3个未物化旧叶按远端基树保留。写入前再次只读 [a6834b8](https://github.com/TheorySwampland/ising-model/commit/a6834b85b7aa4ad7a7894b49afd5f04d8e7f4c33)，完整 tree 6365叶；192个路径变化全部在其他 unit，自己的448叶相同。[完整 intake](../input/remote-main-intake-batch24.md)与[26项来源](../input/batch24-source.json)区分完整数学阅读、报告阅读、选读及继承范围。

[完整题面](../input/problem.md)要求同一个三维零场、单位最近邻临界自由态，存在固定 \(c_{\rm norm}>0\) 与 \(1/2<\Delta_\sigma<1\)，使
\[
\Phi_a(f)=c_{\rm norm}a^{3-\Delta_\sigma}
 \sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
在全部实数 \(a\downarrow0\) 上收敛到唯一非高斯实随机温和分布，收敛所有固定实 Schwartz 混合矩，并在同一最终场上满足全部指定 OS／聚类、分离点光滑相关、精确归一化两点函数及全部允许的 Möbius／SCT 协变。既有方差规范子序列和已付结构按原证明范围保留；本批没有把这些组件扩写成完整联合命题。

## 2. 全程保持的概率律

取原非负 Gaussian 源 \(X_w=\sum_xw_x\sigma_x\)，令
\[
 V=EX_w^2,\qquad
 \delta=\frac{3V^2-EX_w^4}{2V^2},\qquad c=3-2\delta\in[1,3],
 \qquad t=\tanh\beta_c.
\tag{B24.1}
\]
这里的 \(c\) 是四阶矩比，与题面的 \(c_{\rm norm}\) 无关。原物理点对律是
\(\pi(a,b)=w_aw_bG_G(a,b)/V\)，重复物理标签保留。原 NS 完整记录律为 \(\mu\)。参考 \(P\) 另独立加入同律目标点对 \((x,y)\)；\(Q\) 则使用四源先验 \(\chi_4/c\)、真正换源后的第一条 current 和同一 nominal policy。它们共同在正常终止，或首次分离目标点的答案揭示**之前**停止，记为 \(T\)。

第22批 [N-v2](../work/stopped-nonbridge-information-batch22.md)及其[完整独审](../work/review-stopped-nonbridge-information-batch22.md)已给真实 UI 似然
\[
 Z_{k\wedge T}=\frac{r_{k\wedge T}^{xy}}{cG_G(x,y)},\qquad
 d_{\rm cut}=P(E_{\rm sep})\le l\le\delta,\qquad
 cQ(E_{\rm sep})=m=c-1+l.
\tag{B24.2}
\]
不把 \(d_{\rm cut}\) 与 \(l\) 当成等式，不要求 \(E T<\infty\)。\(Q\) 包含正常终止；终端响应选择律 \(K/m\) 支持于分离事件，不能直接赋予未条件化的 Bernoulli kernel。晚到 peer331 P27 已显式构造其未条件化换源核并分解这两种 law；这与上述区别相容，不再把对方的全部当前工作只描述成早先 IP 的选择律。

## 3. TV：初始重叠留下必须由后期历史承担的正量

[TV完整证明](../work/nonbridge-total-variation-payment-batch24.md)与[完整审查](../work/review-nonbridge-total-variation-payment-batch24.md)令
\[
 a_0=\frac{g_G(ab\triangle xy)}{G_G(a,b)G_G(x,y)}\ge1,\qquad
 B_*=E_{P_0}\min(c-1,a_0-1).
\]
GKS和原源展开给 \(E_{P_0}a_0=c\)，从而初始总变差恰为
\[
 \operatorname{TV}(Q_0,P_0)=\frac{c-1-B_*}{c}.
\tag{B24.3}
\]
这里 \(B_*\) 是初始重叠量；下文局部端点分解的系数仍写 \(A,B\)，二者不同。

在与 N5／SL-H **相同的 H 假设族**上，固定 \(1<p<2\)，有
\(E_{P_0}(a_0/c)^p\le C_p\)。若 \(0<\delta\le1/2\)，令
\[
 M_p=3^p C_p,\qquad
 A_p=(2M_p)^{1/(p-1)},\qquad
 \beta_H=\frac1{2A_p}>0.
\]
对 \(Y=a_0-1\) 在 \(A_p\) 截断，\(EY\ge1\) 且
\(E[Y;Y>A_p]\le1/2\)，所以 \(B_*\ge\beta_H\)。这是原 \(P_0\) 下的矩估计，不是 \(Q\) 或终端似然矩；没有断言任意可能的 \(\delta_R\to0\) 序列会进入 H。

实际非桥下一答案的 TV 是 \(|q_k-p_k|\)。第二色有共同 kernel，允许的桥答案亦相同。定义
\[
 \mathcal J=E_Q\sum_{\substack{k<T\\ e_k\ {\rm nonbridge}}}|q_k-p_k|.
\]
有限前缀的 TV telescope，继以 UI 和非负和极限，得到
\[
 \operatorname{TV}(Q_T,P_T)\le
 \operatorname{TV}(Q_0,P_0)+\mathcal J.
\]
用同一 \(E_{\rm sep}\) 的质量差扣去(B24.3)，即得
\[
 \boxed{c\mathcal J\ge B_*+l-cd_{\rm cut}
       \ge B_*-(c-1)l.}
\tag{B24.4}
\]
\(\mathcal J\) 是逐步 TV 成本的和，并不定义为整个历史 TV；不以逆 Pinsker 或换用选择后 kernel 得出这个下界。

## 4. 全部 canonical 成本已经支付，横向平均尚未支付

在真实非桥前缀 \(H,e=uv,D=H-e\) 上，令
\[
 a=g_D(S),\quad b=g_D(S\triangle uv),\quad
 \gamma=G_D(u,v),\quad a=A+B\gamma,\quad b=A\gamma+B,
 \quad A,B\ge0,\quad N=a+tb.
\]
记 \(g=G_D(x,y)\)、\(h=g_D(uv\triangle xy)\)，以及
\[
 E_{xy}=a_{xy}-Ag-Bh,\qquad
 F_{xy}=b_{xy}-Ah-Bg,\qquad W_{xy}=aF_{xy}-bE_{xy}.
\]
第23批 [T-v2](../work/transverse-nonbridge-payment-batch23.md)的 exact determinant 给
\[
 J_{xy}=r^{xy}|q-p|
 =\frac{t|ab_{xy}-ba_{xy}|}{N^2},\qquad
 J^0_{xy}\le t^{-2}\Delta_{xy},\qquad
 [J_{xy}-J^0_{xy}]_+\le\frac{t|W_{xy}|}{N^2}.
\tag{B24.5}
\]
\(\Delta_{xy}=G_H(x,y)-G_D(x,y)\ge0\)。这里 canonical 比较对任意实际可行源和全部 source odds成立；不要求 anchor 下界。一般真实 \(J\) 的额外横向部分仍保留。

原 target prior 与似然精确抵消：
\[
 \frac{r_k^{xy}}{cG_G(x,y)}
 \frac{w_xw_yG_G(x,y)}V=\frac{w_xw_y r_k^{xy}}{cV}.
\]
沿原 \(\mu\) 记录，在查询分量内对目标求和，定义
\[
 \mathfrak U=\frac1V E_\mu\sum_{\substack{k<\tau\\ {\rm nonbridge}}}\!
       \sum_{x,y\in C(e_k)}w_xw_y[J_{xy,k}-J^0_{xy,k}]_+,\qquad
 \mathfrak W=\frac1V E_\mu\sum_{\substack{k<\tau\\ {\rm nonbridge}}}\!
       \sum_{x,y\in C(e_k)}w_xw_y\frac{t|W_{xy,k}|}{N_k^2}.
\tag{B24.6}
\]
不同当前分量及已分离目标的零贡献按 N 的原支持处理。两者的归一化是 \(1/V\)，不是 \(1/(cV)\)。普通损失 telescope 因而给
\[
 0\le\mathfrak U\le c\mathcal J\le\mathfrak U+t^{-2}l,\qquad
 \mathfrak W\ge\mathfrak U.
\]
结合(B24.4)，在同一小缺陷 H 族上得到本批新的必要条件
\[
 \boxed{\mathfrak W\ge\mathfrak U
 \ge\beta_H-(t^{-2}+2)\delta.}
\tag{B24.7}
\]
这是原完整记录的实际平均，允许其为无穷。极端 odds 的 canonical 部分已付，仍不能据此断言横向残差小。若后续证得同族上 \(\mathfrak U\le C_*\delta\)，则可推出
\(\delta\ge\beta_H/(C_*+t^{-2}+2)\)；**这个上界尚未证明**，也不是本批成果。

## 5. LB：所需横向量在似然放大之前、受控时钟之内就已出现

[LB完整证明](../work/likelihood-band-localization-batch24.md)及[完整独审](../work/review-likelihood-band-localization-batch24.md)先在首次 \(Z\ge M>1\) 时停止，含初始命中。若 \(H_M\) 为上命中事件，则
\[
 P(H_M)\le Q(H_M)/M,\qquad
 Q(H_M)\ge m/c-Md_{\rm cut}.
\]
应用同一初始 TV 与历史 telescope，首次上障碍前的成本满足
\[
 c\mathcal J_M\ge B_*+l-m/M-c(M-1)d_{\rm cut}.
\tag{B24.8}
\]
所以无需假设终端似然有矩，就能定位到所有已计查询的**前答案**似然 \(Z_k<M\)。

再按明确优先次序加上坏初始标记、下障碍 \(Z\le\eta\)、prospective Gaussian clock 以及原 \(T\) 停止标志。时钟
\(\mathcal C_{k+1}=\sum_{j=0}^kw_R(z_j)\) 含下一查询原点，因而可预测；在分离终端含将要杀死的边。采用 peer331 [HR22](https://github.com/TheorySwampland/ising-model/blob/2fb25beaf5786d42a502d798d1b724bf7f97befc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-extinction-component-clock.md)的精确响应尾
\[
 cQ(E_{\rm sep},\mathcal C_{T+1}>s\lambda_R)
 \le l+h(s),\qquad h(s)=\min(24/s,576/s^2).
\]
它只控制分离响应子测度，不给全部 \(Q\) 的时钟矩。把异常的 \(l\) 保留到最后，得到
\[
 c\mathcal J_{\rm reg}\ge B_*-\frac{m-l}{M}
 -c(M-1)d_{\rm cut}
 -(1-M^{-1})[c\eta+e_A+h(s)],
\tag{B24.9}
\]
其中 \(e_A=K(A^c)=cQ(E_{\rm sep},A^c)\)。全程不对 \(A\) 重新条件化两种 current law。

以 SL 的原四标记事件 \(A\) 要求全部点在 \(Q_{KR}\)，全部六个距离至少 \(\epsilon R\)。先固定大 \(K\)、小 \(\epsilon\)，再取大 \(R_0\)，可在同一 H 上令 \(e_A\le\beta_H/8\)。取
\[
 M=16/\beta_H,\qquad \eta=\beta_H/24,\qquad
 s\ge\sqrt{4608/\beta_H},
\]
可使其余三项损失各不超过 \(\beta_H/8\)。于是对于 \(R\ge R_0\) 的同一 H，
\[
 \boxed{\mathfrak W_{\rm reg}\ge\mathfrak U_{\rm reg}
 \ge\frac{\beta_H}{2}-[t^{-2}+3(M-1)]\delta.}
\tag{B24.10}
\]
这些量就是(B24.6)插入首次退出前的实际可预测指标，canonical总贡献仍至多 \(t^{-2}l\)。

每个被计查询同时满足四标记宏观分离、\(\eta<Z_k<M\) 及 \(\mathcal C_{k+1}\le s\lambda_R\)。此前已经退出后又返回的前缀不被重新纳入。**导致越界的最后一个答案仍计入成本。** 上述界不限制答案之后的 \(Z\)，也不限制局部 \(b_k/a_k\)、vacuum anchor或剩余源基数。删去所有可能发生大跳跃的查询会改变下界，当前没有这种删法的证明。

原缺口现在可具体写成：在这同一实际区间证明 \(\mathfrak U_{\rm reg}=o(1)\)，或更强的 \(\mathfrak W_{\rm reg}\le C\delta\)，即可排除 H 中的 Gaussianizing 分支。两者目前都未付；全实尺度转移仍另需证明。

## 6. C：用真正的条件协方差描述两源横向残差

[C完整证明](../work/two-source-conditional-residual-batch24.md)和[完整独审](../work/review-two-source-conditional-residual-batch24.md)仅在实际 \(S=\{u\}\triangle\{z\}\)、查询边为 \(uv\) 的扇区使用二源公式。它不假设旧 NS 永远保持这一源形状。

全局 spin flip 给精确回归
\[
 E_D(\sigma_z\mid\sigma_u,\sigma_v)=A\sigma_u+B\sigma_v,\qquad
 A,B\ge0,\quad A+B\le1.
\]
因此
\[
 K_{zx}=E_D\operatorname{Cov}_D(\sigma_z,\sigma_x\mid\sigma_u,\sigma_v)
       =G_D(z,x)-AG_D(u,x)-BG_D(v,x)\ge0,
\]
\[
 W_{xy}=E_D[(a\sigma_v-b\sigma_u)
       \operatorname{Cov}_D(\sigma_z,\sigma_x\sigma_y\mid\sigma_u,\sigma_v)].
\tag{B24.11}
\]
有限铁磁 Gibbs law在任意共同混合场和端点 pins下仍有单调 heat-bath coupling。逐自旋比较给
\[
 |\operatorname{Cov}(\sigma_z,\sigma_x\sigma_y\mid uv)|
 \le\operatorname{Cov}(\sigma_z,\sigma_x\mid uv)
   +\operatorname{Cov}(\sigma_z,\sigma_y\mid uv).
\]
故 \(|E_{xy}|,|F_{xy}|\le K_{zx}+K_{zy}\)，且
\[
 |W_{xy}|\le(a+b)(K_{zx}+K_{zy}).
\tag{B24.12}
\]
重合目标、固定端点和 \(z=u,v\) 的零残差均按原自旋恒等式处理。

删除已固定的 \(u,v\) 后，剩余图 \(D^-=D\setminus\{u,v\}\) 带任意符号的真实诱导场。[Ding–Song–Sun, arXiv:2107.09243v3, Corollary 1.3](https://arxiv.org/html/2107.09243v3)给
\[
 0\le K_{zx}\le G_{D^-}(z,x)\le G_D(z,x).
\tag{B24.13}
\]
(B24.13)对 \(z,x\notin\{u,v\}\) 使用；若任一为已固定端点，则 \(K_{zx}=0\)，另行处理。这项一级来源已亲自核对定义、定理／推论陈述、pins解释和完整推论证明；未宣称重新审完 Theorem 1.1 的全部证明。也没有采用随混合场强度变化的假单调性。若两个目标均不在 \(z\) 的 \(D^-\) 分量，便有 \(E=F=0\)，是实际图上的充分投影证书；尚无沿临界历史进入该扇区的正频率。

同稿还保留四点分解。写 \(\mathcal C_{ij;xy}=g_D(ij\triangle xy)-G_D(i,j)G_D(x,y)\ge0\)，则
\[
 W=a\mathcal C_{vz;xy}-b\mathcal C_{uz;xy}
       -(A^2-B^2)\mathcal C_{uv;xy}.
\]
展开完整 determinant另有
\[
 ab_{xy}-ba_{xy}
 =G_D(z,x)L_y+G_D(z,y)L_x+bU_D(uzxy)-aU_D(vzxy),
 \quad L_x=aG_D(v,x)-bG_D(u,x).
\tag{B24.14}
\]
这里 \(U_D=-U_{4,D}\ge0\)。四个不同标签时，\(L_x\) 是两种辅助 pair-current 的**不连接质量之差**；相同连接质量已抵消。故整个表达式不是正 connected-four-point mass，不能直接用原 \(\delta\) 支付。

令 \(W_C=\sum_{x\in C}w_x\)、\(h_i=\sum_{x\in C}w_xG_D(i,x)\)、\(k_z=\sum_{x\in C}w_xK_{zx}\)，并定义本地横向和 \(\mathcal A^\perp=tN^{-2}\sum_{x,y\in C}w_xw_y|W_{xy}|\)。它保留两种可取最小值的上界：
\[
 \mathcal A^\perp
 \le\frac{2t(a+b)}{N^2}W_C k_z,\qquad
 \mathcal A^\perp
 \le\frac{2t}{N^2}
 [(a h_v+b h_u)h_z+|A^2-B^2|h_u h_v].
\tag{B24.15}
\]
在继承原临界耦合的同一 critical cubic 子图、目标与 \(u,v,z\) 的环境 sup-norm 距离均至少 \(r\ge0\) 时，普通 infrared bound再给原稿 C19 的 \((1+r)^{-2}\) 空间尾，仍带 \(N^{-2}\)。有限的每步空间和不控制查询次数、逆源权重或原 \(\mu\) 时间平均。本批没有把(B24.15)写成 \(\mathfrak W_{\rm reg}=O(\delta)\)。

## 7. 森林：已有共同定理的独立证明

[森林v2](../work/tree-allocation-linear-budget-batch24.md)、[完整root独审](../work/review-tree-allocation-linear-budget-batch24.md)、[v1](../work/tree-allocation-linear-budget-v1-batch24.md)与[唯一修订](../input/tree-allocation-linear-budget-revisions-batch24.json)研究有限零场自由铁磁森林、任意有限非负耦合和非零非负源。以该节独立记号 \(C=EX^2\)、\(h=Gw\)、\(s=h^2/C\)、\(c_{\rm ov}=G\circ G\) 定义原线性 gain
\[
 L_{\rm orig}=s^T c_{\rm ov}^{-1}s.
\]
树上的独立边符号给精确 precision；三次微分 magnetic-cavity 方程给
\[
 \delta C^2=\mathcal S+\mathcal Q,\quad
 \mathcal S=\sum_iw_i h_i^3,\quad
 \mathcal Q=\sum_e t_e(1-t_e^2)(a_e^3b_e+a_eb_e^3).
\]
根向 telescope 与 precision比较得到
\[
 L_{\rm orig}=\delta+\mathcal R/C^2,\qquad
 \mathcal R=\sum_e\frac{4t_e^2(1-t_e^2)}{1+t_e^2}a_e^2b_e^2,
 \quad 0\le\mathcal R\le\mathcal Q.
\]
从而
\[
 \delta\le L_{\rm orig}\le2\delta-\mathcal S/C^2\le2\delta,
 \qquad A\le L_I\le L_{\rm orig}.
\tag{B24.16}
\]
这里观察强度满足 \(u_i\ge0\)、\(D_u c_{{\rm ov},I}D_u\preceq {\rm Id}\)，\(A=\sum_{i\in I}u_i^2s_i^2\)。这是原 admissible diagonal observation 的预算，不是 marked covariance \(B\) 的 gain。任意有限窗口／任意多个观察点均可；不需要逐分量 bounded trace。对 \(A>0\) 的规范aligned统计量，已有 logistic upper结合给 \(b_\theta^2\le2\theta^2\delta\)；当 \(0\le\theta\le1/\sqrt2\) 时实际 conditional covariance非正，\(\theta=1/3\) 时至多 \(-7\delta/9\)。

**上述共同结论及 exact excess已由 peer336 [LF1–23](https://github.com/TheorySwampland/ising-model/blob/2fb25beaf5786d42a502d798d1b724bf7f97befc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch11-linear-forest-budget.md)和[完整review](https://github.com/TheorySwampland/ising-model/blob/2fb25beaf5786d42a502d798d1b724bf7f97befc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch11-linear-forest-review.md)先行发表。** 更细的 \(-\mathcal S/C^2\) 也直接蕴于其 LF16，不作为本 unit 的定理级加强。同行还给 \(c_{\rm ov}^{-1}h^2\ge0\) 的显式系数和 canonical bounded-bit capture；这些属于其来源。本稿保留的价值是独立 magnetic-cavity 三阶导数及根向证明，与同行的 quartet-median 路线互相核对。

各顶点单位源的四个 \(t=1/3\) dimers，其原 \(L_{\rm orig}=1/5\)、\(\delta=3/16\)，marked-output gain为 \(4/21\)。这个已有校准说明两种 law不能互换。任何 spanning-tree替换都会同时改变原源方差、相关、第四累积量和逆矩阵；(B24.16)尚未延伸到固定临界 cubic。

## 8. 审查、来源与保留的下一步

| 新对象 | 作者／形成贡献 | 完整非作者审查与边界 |
|---|---|---|
| TV1–21 | native；root要求完整 stopping／scope；局部P/T输入归scale，平行发现披露 | scale完整审初始重叠、历史lower及组合；其自著P/T是输入转述检查，P/T已有response完整独审 |
| LB1–24 | native；root协调 | response完整独审，无修订 |
| C1–19 | scale；root参与回归和coupling／DSS路线 | response完整独审，无修订；root整合不是独审 |
| 森林T1–17 | response | root完整独审；v1全文、v2全部真实差异；仅加 \(0\le\theta\) 的范围澄清，peer336后到归属必须随文采用 |

根已读全部四组主稿及完整reviews；森林v2通过完整v1和全部差异读取。root另全文读 peer336 LF main／review、B11报告、peer339 B5报告、peer333 FRA及晚到MG报告、peer331晚到P27报告；peer332 B80 ENTRY只读1–90行。报告阅读不等于其链接全部新证明均已重审。C审稿一次聚合显示截断的中段已另行补读；其余读取按实际完整分段登记。

本批新数学程序、有限枚举、模拟和旧checker执行均为零。11件作者／review／版本／归属对象精确复制，身份、链接和tree检查只验证完整性。无对外消息发送。只更新本unit六个旧导航，其他旧数学、旧报告、旧review和收据保持不变；新稿中的历史 pending／scratch字样由最终review和本采用记录界定，原字节不回写。

下一步首先控制(B24.10)同 law上的实际横向时间平均。任意源集条件协方差推广与物理细分图线性噪声稿已作为独立后继候选进入审查，不计入本批四项定理；新的有环子类探索也必须另有完整证明和非作者审查。peer336 VO报告提示有限窗口的非负线性最优值可能比更强的signed inverse energy更贴近所需任务，使用前必须读取其完整证明与review，不能仅靠摘要。

即使未来得到 H 上的正第四幅度，全实尺度转移、固定纯幂、同一最终场的全部矩／OS与完整Möbius仍需分别完成。本批提交的是一个经过审查的研究推进，不把这些剩余义务写成已经解决。
