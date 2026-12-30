# 第 28 批：固定 H 尺度族的边界与原联合前缀的 affinity 振幅

2026-10-09 UTC。Unit：Ising 3.3.4。此批接续第 27 批已发布研究及独立回执，只在本 unit 内新增和维护导航。完整新证明为 HS v2 与 JPA；两件分别已有完整非作者复核。原稿、版本、来源账、独审及失败记录均保留。

**本批得到两个精确接口。** HS 将已有尺度包络的适用半径扩大到同一个固定常数允许的最大集合，给出其有界尺度比稳定性，并明确已有亏损传播定理还缺的交会条件；必要条件校准即使改用这个最大集合，仍不能补出交会。JPA 在真实源、目标和完整合法前缀的联合概率中写出 affinity 成本，消去第一色的两个归一化分母，保留全部其他权重，并把局部差异写成辅助电流的源可行性偏差。总历史付款仍未证明。

原始目标仍为 **OPEN，既未证明也未反驳**。题目的固定临界 free 最近邻单位耦合零场状态、一个固定纯幂与常数、全部实 mesh 的唯一随机温和分布极限及全部固定实 Schwartz 混合矩、同一最终场的非 Gaussian 性、完整标量 OS/欧氏对称/聚类、光滑分离点相关和规范二点函数，以及包括 SCT 的全部有限可容许 Möbius 协变，全部按原题保留。此批的子族接口、有限/临界前缀恒等式和非 Ising 校准均没有替换这个合取命题。

## 1. 当前远端、已完成批次与采用层级

第 27 批研究为 [c70b7574](https://github.com/TheorySwampland/ising-model/commit/c70b75741b7c07cd559acbfcfb434bf24c40c240)，实际父提交 54c00422ec49feb9ffc016ab7e60c7b707b82b2d；35 件改动共 1,269,758 字节全部逐字读回一致。独立回执已在 [c7096116](https://github.com/TheorySwampland/ising-model/commit/c7096116896b587e2d19d4882a231cc704618627)发布并完整读回，33,005 字节、blob 8ac6f0f961ad4c92fba4933e1000246073f0e0b5。回执实际父提交是并发推进后的 ed22ecdeca7b5bc0ad36ad5cde4c2b12efe612e0，与其准备时父提交分开记载。

本批只读 intake 固定在 c7096116896b587e2d19d4882a231cc704618627，完整非截断 tree c1c89942cf83c679827e43ea863d083e3d840b15，共 7,487 个非目录叶，本 unit 536 个。组装前，本地 533 件旧文件的原始 blob 全匹配，另三件只在远端，由最新 base tree 原样保留。发表还须重新取当时 main，不把 intake 当作未来不变的父提交。

较早的 cce9 固定前沿由 response 完整读取七个变化 unit 的报告或接续报告；native 另完整读取 3.3.1、3.3.3 两报告。root 完整读取[206 LF 前沿备忘](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/frontier-cce9-batch28.md)，没有把这七份报告或其二十一件链接底稿都记为自己的新全文独审。cce9 到当前 c709 的后续差异又由 native 固定读取 3.3.1、3.3.3、3.3.7 三份最新报告，root 完整读取其[108 LF 补充备忘](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/frontier-c709-batch28.md)和 56 LF 来源账。该前沿、当前 intake 与实际发表父提交是三个不同层次；详见[远端地图](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/remote-main-intake-batch28.md)和[采用边界](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/adoption-scope-batch28.md)。

| 对象 | 本批采用 | 不由它推出 |
|---|---|---|
| [HS v2](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/h-family-scale-interface-batch28.md)及[完整独审](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-h-family-scale-interface-batch28.md) | 固定包络族的显式增厚；旧 GW/RC/DS 的准确接口；最大包络族的必要条件校准 | 原模型处于有界分支；任意坏尺度必交 H；实际 Ising 反例 |
| [JPA](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/joint-prefix-affinity-amplitude-batch28.md)及[完整独审](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-joint-prefix-affinity-amplitude-batch28.md) | 原联合前缀的精确 affinity 振幅、辅助源偏差与严格限序 | 原线性成本所有分母消失；参考律质量一；总成本为 \(O(\delta)\) |
| 七份新前沿报告 | 更新全局缺口措辞和下一步读源顺序 | 自动采用其新底稿、改动同行文件或增加独审票 |

## 2. 一个固定包络常数对应的最大 H 族

在原临界态上，对每个实 \(R\ge1\) 保留完整 Gaussian 源
\[
w_R(z)=e^{-|z|^2/(2R^2)},\quad
X_R=\sum_z w_R(z)\sigma_z,\quad
\lambda_R=\sum_z w_R(z)G(z),\quad V_R=EX_R^2,\quad
\delta_R=-\frac{\kappa_4(X_R)}{2V_R^2}.
\tag{B28.1}
\]
先取固定有限源的 free 自旋极限，再用绝对可和的完整源；此后才改变 \(R\)。这里的 \(\delta_R\) 与采用其他参考方差的 unit 中的未标准化四阶亏损不自动相同。

对每个固定有限 \(A\)，令
\[
\mathcal H_A=\left\{R\ge1:\ 
G(z)\le
\begin{cases}
A\lambda_RR^{-3/2}(1+|z|_\infty)^{-3/2},&|z|_\infty\le R,\\
A\lambda_RR^{-3},&|z|_\infty>R
\end{cases}
\quad\text{对全部 }z\in\mathbb Z^3\right\}.
\tag{B28.2}
\]
这正是已采用的 SL-H、IM-H、PR-H。以前证明对包含于同一个 \(\mathcal H_A\) 的任意尺度族成立，因此使用最大 \(\mathcal H_A\) 合法；令 \(A=A_R\to\infty\) 后仍保留旧统一常数则不合法。

已证的原协方差谱正性和 Gaussian Poisson 表达给
\[
\lambda_R\le\lambda_{bR}\le b^3\lambda_R,\qquad b\ge1.
\]
HS4 对内区、跨边界区和外区分别比较，得到新的显式增厚规则
\[
R\in\mathcal H_A,\quad B^{-1}R\le S\le BR,\quad R,S\ge1
\quad\Longrightarrow\quad
S\in\mathcal H_{2^{3/2}AB^3},
\qquad B\ge1\text{ 固定}.
\tag{B28.3}
\]
原点、非整数半径和 \(1+|z|_\infty\) 均保留。这个规则只改变一个固定常数，不提供任意增长尺度比的无损比较。

令 \(J_n=\sum_{k=0}^n(k+2)G(ke_1)\)。旧 PL/RC 的下界和记录选择已经给出：若 \(\sup_nJ_n/\sqrt n<\infty\)，全部大整数满足统一包络；若无界，得到一个无界的记录子族。由 (B28.3)，有界分支的全部大实半径也进入某个固定 \(\mathcal H_{A'}\)。

这里必须保留 peer 3.3.5 的 DS 优先成果：其相同条件分支已证明更强的 \(G(z)\asymp(1+|z|_\infty)^{-3/2}\)、全部实宽度的 Gaussian 归一化和 \(c/\log^3(2+R)\) 的条件 Binder 下界。轴向单调性和求和分别给
\[
(n+1)^{3/2}G(ne_1)\lesssim J_n/\sqrt{n+1},
\qquad
\sup_m(m+1)^{3/2}G(me_1)<\infty
\ \Longrightarrow\ J_n\lesssim\sqrt{n+1}.
\]
所以 HS 的有界分支段落是把旧 RC/DS 接到 SL/N/AF/RA，未重新认领 DS 的全实结论。DS 的对数下界仍可趋零，也没有支付 NS 的剩余 occupation。

## 3. 已有亏损传播还需要什么交会

peer 3.3.5 的 GW 已在相同原亏损约定下证明
\[
\delta_r\le C_7(R/r)^7\delta_R
\quad(R\ge r\ge R_0),\qquad
\delta_{bR}\le64\,\delta_R^{1/(2b^2-1)}
\quad(b\ge1,\ R\ge1).
\tag{B28.4}
\]
第一式的七次幂已利用真实临界 sliding 方差比较以及四个位置的共同平移体积，第二式允许 \(b\) 增长。HS 没有用更弱的十次幂替换它，也没有把这两式作为本批新发现。

任取 \(R_n\to\infty\)、\(\delta_{R_n}\to0\)，记 \(L_n=\log(1/\delta_{R_n})\)。从 (B28.4) 已经足够的条件是：同一个固定 \(A\) 上有 \(s_n\in\mathcal H_A\)、\(s_n\to\infty\)，并在相应侧满足
\[
\begin{cases}
L_n-7\log(R_n/s_n)\longrightarrow+\infty,&s_n\le R_n,\\
L_n(R_n/s_n)^2\longrightarrow+\infty,&s_n\ge R_n.
\end{cases}
\tag{B28.5}
\]
交替选边时分别作用于两侧的无限子序列。等价的方便充分窗口要求存在 \(0<\omega_n<L_n\)、\(\omega_n\to\infty\) 及发散的
\[
s_n\in\mathcal H_A\cap
\left[\max\{R_0,R_ne^{-(L_n-\omega_n)/7}\},
R_n\sqrt{L_n/\omega_n}\right].
\tag{B28.6}
\]
这会给 \(\delta_{s_n}\to0\)。它只是一个充分接口，未声称是所有尺度方法的必要条件。原实验在 \(s_n\) 重新使用该尺度自己的原源和先验，不运输 \(R_n\) 的电流历史。

无界记录族不保证 (B28.5) 或 (B28.6)。不同 unit 的轴振幅 SQ、积分记录和易感度记录也不能只凭都称“好尺度”就当作同一个集合。目前未证实际模型满足所需交会，亦未证明实际模型不满足。

## 4. 最大 H 族仍不足的必要条件校准

HS11–14 的新部分扩展的是经过完整复核的 peer335 DC 修订协方差。它具有所列谱、轴向、反射、MMS/sliding 和固定临界 DCP 形状约束，配有另行指定的标量正变换。它没有被实现为最近邻 Ising 协方差与四阶张量、DLR 法则、有限域族或电流法则。

该固定协方差采用
\[
T_n=3^n,\quad M_n=e^{2T_n},\quad a_n=e^{-T_n/2},\qquad
\lambda_R\asymp1+R+\sum_n a_n\min\{R^2,M_n^2\},\quad
V_R\asymp R^3\lambda_R.
\tag{B28.7}
\]
其 \(m_n=\lfloor M_n\rfloor\) 轴振幅至少 \(c e^{T_n/2}\)。直接把这个点代入 (B28.2)，对每个固定有限 \(A\) 得到某个 \(B_A<\infty\)，使
\[
\mathcal H_A\cap
\{R:2T_n+B_A<\log R<4T_n-B_A\}=\varnothing
\tag{B28.8}
\]
对所有充分大 \(n\) 成立。这是整个最大允许族的空窗。另一方面，一个固定 \(A_0\) 已允许所有充分大的 \(M_n\)，所以 \(A\ge A_0\) 时族确实无界。

先固定协方差，再固定这样的 \(A\) 和 \(P>B_A+3\)。令标量 mask \(p(t)\) 在 \((2T_n+P,4T_n-P)\) 为零、其余为一，保留原 DC 允许的小常数 \(c_*>0\)，定义
\[
D(R)=V_R^2/R^3,\quad
F(R)=2+c_*\int_1^\infty e^{-v/R^2}
D(\sqrt v)p(\tfrac12\log v)\,\frac{dv}{v},
\qquad d(R)=\frac{F(R)}{2D(R)}.
\tag{B28.9}
\]
则所有充分大的 \(s\in\mathcal H_A\) 上 \(d(s)\ge c_A>0\)，而在 \(R_n=e^{5T_n/2}\) 上
\[
d(R_n)\asymp e^{-3T_n/2},\qquad
\log(1/d(R_n))=\tfrac32T_n+O_A(1).
\tag{B28.10}
\]
最近的前侧、后侧 H 半径分别至少隔开 \(\tfrac12T_n-O_A(1)\)、\(\tfrac32T_n-O_A(1)\) 的对数距离，因此 (B28.5) 两个充分量分别至多 \(-2T_n+O_A(1)\) 和 \(K_AT_ne^{-3T_n}\)。

结论严格限于所测必要条件与该充分窗口推论：把旧 SQ 列表改成最大 \(\mathcal H_A\) 仍不能自动补洞。mask 在固定 \(A\) 后才选择，没有声称一个标量 \(d\) 同时适配全部 \(A\)。Gaussian 实现的真正四阶累积量为零，并不是 (B28.9) 的非零标量；更多真实 Ising 二点约束或联合信息仍可能排除这个校准。

## 5. JPA：原四标记与完整前缀一起记账

现在回到实际 NS 源加真空实验。有限连通无自环图先固定共同微观 \(t\in(0,1)\)，一般有限图式取非负且非零的源权重，故 \(V>0\)；临界立方模型取 \(t=\tanh\beta_c\) 和上述完整 Gaussian 源。对有限图写
\[
Z_A(G)=\sum_{\partial\eta=A}t^{|\eta|},\qquad
g_G(A)=Z_A(G)/Z_\varnothing(G).
\]
这是精确奇偶多项式；整数电流的公共 \(\cosh\) 因子已经相消。源集均按对称差处理，四个物理标签的重复、顺序全部保留。

给定四标记 \(\boldsymbol z=(a,b,x,y)\)，令 \(b_0=g_G(x\triangle y)\)、\(c=3-2\delta\)。原 \(P\) 先以 \(\pi(a,b)\pi(x,y)\) 取标记，第一色源为 \(a\triangle b\)，第二色真空；proper \(Q\) 以真实四源相关除以 \(cV^2\) 取标记，第一色再切换 \(x\triangle y\)。两者使用相同 nominal \((a\triangle b,\varnothing)\) 查询规则和同一个正常/预分离停时 \(T\)。

在一个合法前缀 \(\omega\) 上，剩余图为 \(H\)，真实残余源为 \(S_1,S_2\)，所读奇偶答案因子为 \(T_\omega=t^{\sum_i(\xi_{1,i}+\xi_{2,i})}\)。直接乘原初始质量与实际条件前缀概率，得到
\[
\begin{aligned}
P[\boldsymbol z,\omega]
&=\frac{w_aw_bw_xw_y\,b_0}{V^2Z_\varnothing(G)^2}
T_\omega Z_{S_1}(H)Z_{S_2}(H),\\
cQ[\boldsymbol z,\omega]
&=\frac{w_aw_bw_xw_y}{V^2Z_\varnothing(G)^2}
T_\omega Z_{S_1\triangle xy}(H)Z_{S_2}(H).
\end{aligned}
\tag{B28.11}
\]
所有源依然属于这条实际前缀；不存在把其改成独立真空观察的步骤。

令
\[
\mathscr R_\omega
=\prod_{i<|\omega|}
\frac{t^{\xi_{1,i}+\xi_{2,i}}}{(1+t\gamma_i)^2}
=T_\omega\frac{Z_\varnothing(H)^2}{Z_\varnothing(G)^2},
\qquad
\mathfrak a_\omega=\frac{cQ[\boldsymbol z,\omega]}{P[\boldsymbol z,\omega]}.
\tag{B28.12}
\]
\(\mathscr R_\omega\) 只是振幅，未被宣布为概率律。有限图中的 \(Z_\varnothing\) 比只用于证明恒等式；临界式使用有限前缀的乘积定义，不写无限图配分函数。

## 6. 非桥一步的平方根振幅

在下一条非桥边 \(e=uv\) 删除后的 \(D=H-e\)，暂用全剩余域相关定义
\[
\begin{gathered}
\alpha=g_D(S_1),\quad\beta=g_D(S_1\triangle uv),\quad
\alpha'=g_D(S_1\triangle xy),\quad
\beta'=g_D(S_1\triangle uv\triangle xy),\\
A_2=g_D(S_2),\quad B_2=g_D(S_2\triangle uv),\\
N=\alpha+t\beta,\quad N'=\alpha'+t\beta',\quad
N_2=A_2+tB_2,\quad d=1+t\gamma,\quad
\gamma=g_D(u\triangle v).
\end{gathered}
\]
令 \(p=t\beta/N,\ q=t\beta'/N'\)，并使用 \(h_1^2=(\sqrt p-\sqrt q)^2+(\sqrt{1-p}-\sqrt{1-q})^2\)。非负 Gram 差为
\[
\mathcal F=\sqrt{NN'}-\sqrt{\alpha\alpha'}-t\sqrt{\beta\beta'},
\qquad \sqrt{NN'}\,h_1^2=2\mathcal F.
\tag{B28.13}
\]
JPA10 的精确联合身份是
\[
\boxed{\ 
P[\boldsymbol z,\omega]\sqrt{\mathfrak a_\omega}\,h_1^2
=\frac{2w_aw_bw_xw_y\sqrt{b_0}}{V^2}\,
\mathscr R_\omega\frac{N_2}{d^2}\,\mathcal F.\ }
\tag{B28.14}
\]
第一色的两个归一化分母在这条联合式中相消。第二色 \(N_2\)、原目标 \(\sqrt{b_0}\)、前缀振幅和求和域全部留下。NC 的线性 TV 形式仍有其 \(N_2/N\)，故不能把 (B28.14) 改述为所有原成本都没有源分母。

若把查询分量 \(C\) 之外的相关积记为 \(u_1,u_2\)，则 \(\mathcal F=u_1\mathcal F_C\)、\(N_2=u_2N_{2,C}\)；外部分量积 \(u_1u_2\) 留在精确式中。非分离桥的强制答案相同，成本为零；分离边在答案前停止。重复目标或目标不在同一查询分量时，对应局部差异也为零。

## 7. 辅助电流把局部差异定位为源可行性偏差

先限制到上述非零查询分量 \(C\)，并将外部因子照原式提出。本节明确取 \(D=C-e\)、\(S=S_1\cap C\)，其中右侧 \(S_1\) 是原全剩余域残余源；令 \(\alpha,\beta,\alpha',\beta'\) 指由该局部 \(S\) 得到的对应四个相关。定义
\[
h=g_D(uv\triangle xy),\quad g=g_D(x\triangle y),\quad
C_{uv,xy}=h-\gamma g\ge0.
\]
在有限辅助双电流 \(\mathbb P_D^{uv\triangle xy,\varnothing}\) 下，令 \(E=\{u\not\leftrightarrow v\}\)，\(\mathcal F_A\) 表示每个总支持分量与 \(A\) 相交的点数均为偶数。SFN 的带标签 fibre 计数给
\[
h\,\mathbb P(E)=C_{uv,xy},\qquad
\alpha\beta'-\beta\alpha'
=h\,\mathbb E\!\left[
1_E(1_{\mathcal F_{S}}-1_{\mathcal F_{S\triangle uv}})
\right].
\tag{B28.15}
\]
在 \(E\) 上两个可行性事件互斥，在 \(E^c\) 上相同。若 \(C_{uv,xy}>0\)，写其条件概率为 \(\theta_+,\theta_-\)，则 \(\theta_++\theta_-\le1\)，局部 minor 恰为 \(C_{uv,xy}(\theta_+-\theta_-)\)；若 \(C_{uv,xy}=0\)，直接使用 minor 为零，不对零概率事件条件化。

有理化 (B28.13) 得
\[
\mathcal F_C=
\frac{tC_{uv,xy}^{\,2}(\theta_+-\theta_-)^2}
{(\sqrt{\alpha\beta'}+\sqrt{\beta\alpha'})^2
(\sqrt{NN'}+\sqrt{\alpha\alpha'}+t\sqrt{\beta\beta'})}.
\tag{B28.16}
\]
相应粗界为
\[
0\le\mathcal F_C\le
\min\{\sqrt{NN'},\sqrt{tC_{uv,xy}|\theta_+-\theta_-|}\}.
\]
这些式子保留源配置相对于目标电流的偏差，没有用一个初始源先验取代它。此辅助双电流不是原 NS 前缀条件律；本批的辅助事件推导在有限图完成，JPA 的临界身份通过固定源多项式极限获得，未在这里附加新的无限辅助事件结论。

## 8. 临界通过、有限 affinity 与仍未支付的总和

在共同前缀树上取允许的停时 \(\sigma\le T\)，先截在 \(\sigma\wedge n\)；下文的 \(m_k\) 为同一树上可预测且 \(0\le m_k\le1\) 的 mask。JPA 的限序有三层。首先固定四个标记和有限合法前缀，桥、源可行性、名义查询和正常/预分离状态有有限见证，使用 free 自旋与固定奇偶源极限逐项通过。随后固定实 \(R\) 和查询上界 \(n\)；完整 Gaussian 标记尾的每层平方根质量由 Cauchy–Schwarz 控制，尾部总成本至多
\[
2n\sqrt c\,\sqrt{P_0(A)Q_0(A)}.
\tag{B28.17}
\]
有界相关、源可和和正常化下界使这个控制对 free 盒一致，故可以完成标记求和。额外不连续 flags 在实际临界前缀树上定义，不声称其盒指标自动收敛。

最后才令 \(n\uparrow\infty\)。proper \(P,Q\) 的实际共同停时有限，有限时刻 \(E_P\mathfrak a_{\sigma\wedge n}=c\)，从而
\[
E_P[\sqrt{\mathfrak a_{\sigma\wedge n}}\,
1_{\{\sqrt{\mathfrak a_{\sigma\wedge n}}>K\}}]\le c/K.
\]
平方根一致可积及已有 AF telescope 给任意允许非负 mask 的
\[
\mathcal H^\sigma_{1,m}
=E_P\sum_{k<\sigma}m_k\sqrt{\mathfrak a_k}\,h_{1,k}^2
\le2\{E_P\sqrt{\mathfrak a_0}-E_P\sqrt{\mathfrak a_\sigma}\}
\le2\sqrt c.
\tag{B28.18}
\]
这里 \(0\le m_k\le1\)；全成本取 \(m=1\) 时第一处为等号。求和只用非负单调通过，没有假设有限平均查询次数。这个论证是原 proper 概率律下的平方根一致可积，不是 NC 被杀参考律的终点质量一。

把 (B28.14) 右侧去掉 \(2/V^2\) 后在真实合法标记前缀与 mask 上求和，记为 \(\mathscr A_R(m)\)。待证的 JPA20 正是形如
\[
\mathscr A_R(m)\le\tfrac12 C V_R^2 l_R,
\qquad\text{等价于}\qquad
\mathcal H^\sigma_{1,m}\le C l_R,
\tag{B28.19}
\]
其中常数和 mask/stop 适用域必须另行证明。现有恒等式和 \(2\sqrt c\) 上界未给 (B28.19)，也未使其随 \(\delta_R\to0\) 消失。

peer333 IF 的全初始负矩及 \(p<1\) 正矩已经完整复核；其 \(p=1\) 界保留空间 bubble 比，不能自动变成常数。更直接相关的是 IF22–23：由源平方加权成本正规化得到的“成本选中历史”概率与原初始标记边缘不同。初始可积性、参考次概率总质量和有限时长上界都不能直接支付这条历史下的逆源权重。本批保留这一区别。

## 9. 七个 unit 的新前沿如何改变缺口地图

下表仅转述 cce9 下已完整读取的报告，并按其报告中的假设保留成果。新底稿尚未作为此批数学前提；精确路径、blob 和读取层级见[前沿来源账](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/frontier-cce9-sources-batch28.json)。

| Unit | 应保留的报告成果 | 仍需的实际输入 |
|---|---|---|
| 3.3.1 | 受指定普通协方差保护的 CR 阶段，完整 KL 在每个固定 \(R\) 已可积；同 H 有保留尺度对数的上界 | 更小增长率及真实 tail 控制；不能把 guard 去掉或推出 JPA20 |
| 3.3.2 | 合法一顶点剥离后的 core 源平方可付，允许外枝源因子很小；原 P 与枝保留 Q 各有其条件 | 必要费用的 core 子类捕获及到当前 affinity 权重的真实转换 |
| 3.3.3 | 原 core 源平方、被杀参考与可预测 clock 给出明确带权历史付款 | 有效因子与 clock 比值、好扇区覆盖、补集成本和必要 secant |
| 3.3.5 | 固定终点残差鞅、奇偶转换常数和真实后验平方预算接口推进 | 完整正时间平方预算；逐项反例不反驳完整张量预算 |
| 3.3.6 | 一般有限初始 M4 已由先行 Defect 证明闭合；单环图原线性预算推进 | 正时间、多圈临界图及空间正幅度；不能继续把一般初始 M4 全局列为未证 |
| 3.3.8 | 固定有限磁强下有任意实 \(M\ge L\) 的跨尺度比较，中心误差已控制 | 未知归一化的四次比值和长期抵消；不由全实比较直接得到固定幅度 |
| 3.3.10 | 一般应变/Weyl/有限共形输运接口扩大；第三法向 OS 不再需要逆三次谱矩有限这一过强前置 | 实际 Ward 消失、同一非零归一化及完整共形性 |

例如 HC 报告给出的一个去权充分率仍含原先验质量 \(\alpha_R=W_R^2/V_R\)：
\[
\delta_R\alpha_R^2 A_R^2L_R^2\longrightarrow0.
\]
与已审 NCS 的实际 \(\delta_R\alpha_R\ge1\) 比较，若 \(A_RL_R\) 有固定正下界，则亏损坍缩分支不满足这个充分率。这是对明列标量条件的校准，不否定 HC 已报告的带权定理；允许阈值缩小仍需实际费用捕获。没有据此给 HC 新底稿增加独审结论。

当前 c709 的三报告补充还要求更精确地描述历史余区。P33 报告已支付指定 CR 观察下的高原始目标相关完整历史及移位源湮灭类；同 H 的相应选定阈值给消失上界。peer333 AEC 报告已把匹配/端点互补证书的小系数部分转换为全部实际 KL 的消失付款，大系数尾仍包括有证书和无证书查询。它重建的 TIP 阶段属于新的优先查询法则，不能与原同步 NS 记录互换。peer337 的原 force/radial/FK 全实接口仍保留未知非 Gaussian 幅度。上述新底稿均只按完整报告深度记录，没有给 HS、JPA 或后继 DRC 补写隐含前提；尤其不能把小 KL 成本自动改述为全部线性 TV 或放大余量的上界。

## 10. 本批采用、执行与下一步

初次十九件原始对象共 278,995 字节，含十五件 HS/JPA 主稿、来源、版本或审稿对象以及四件前沿读取记录；随后补充 c709 原始备忘和来源账两件 16,902 字节。合计二十一件 295,897 字节均逐字复制到本 unit。HS 原 v1、v2 与完整差分保留；十六条原输入不变，另加 DS 及独审两条。JPA 没有作者修订。主体来源索引有四十个不同内容身份，c709 三报告另账，合计四十三个不同来源正文身份；各自分开记作者、非作者 reviewer、root 及 report-only 深度，没有把下载、hash 匹配或收到 PASS 消息称为全文独审。

root 完整读取两个新主稿、两个完整独审及所列来源账/版本，IF 主稿与完整独审新全文读入；root 为 HS 选题和 JPA 范围检查提出问题，没有供给两稿的证明步骤。HS 独审由 response 完成，JPA 独审由 native 完成；native 的上游 N/AF/NC/NCS 作者身份另行披露，不增加这些旧结果的独立票数。

本批新数学程序、图枚举、数值模拟和旧 checker 重跑均为零。复制、身份、完整树、来源/版本与后续逐字读回检查只属于材料核验。前沿枚举的一次纯元数据断言失败及其无写入范围保存在原 memo。正式送审前，汇总读者提示显式写出 \(\sigma\le T\) 的共同停时域，并修正主体源账四条 NC/NCS 对象误套的 HS 模板阅读描述；仅换成 root 在第 27 批的真实完整读取，原作者/独审/source 身份与数学未变，旧源账及四项精确改动记录保留。后续汇总转录复核和实际发布结果分别记入[转录检查](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/check-batch28-report-transcription.md)、[清单](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/check/batch28-manifest.json)和发表后的独立回执。

下一步同时保留两条真正未付的任务：在同一个固定 \(\mathcal H_A\) 上支付原实际历史的总成本，以及给任意坏尺度一个适用接口或找到不依赖 H 的初始律替代。后续 DRC 双根簇几何及其命中集支付候选另批形成、审查和采用，不作为本批未写明的前提。固定纯幂、全序列唯一性、同一最终场非 Gaussian、完整 OS 与 Möbius/SCT 的其他义务仍逐项开放。
