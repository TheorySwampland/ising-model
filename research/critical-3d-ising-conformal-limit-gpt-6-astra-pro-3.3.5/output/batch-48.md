# 第四十八批：带标记原 current 的坐标凹性与实际梯度费用

Ising 3.3.5，2026-10-12 UTC。**原三维临界 Ising 非高斯共形全标度极限仍 OPEN。** 本批采用已完成完整独立非作者 PASS 及作者全文接收的 MCC-author-v1；新增一张 MCC 数学审票，报告接收不增加票数。

[MCC 完整证明](../work/marked-current-coordinate-concavity.md) · [完整独审](../work/review-marked-current-coordinate-concavity.md) · [作者接收](../work/marked-current-coordinate-concavity-author-acceptance.md) · [来源](../input/batch48-source.json) · [报告核对](../work/review-batch-48.md) · [第 47 批真实收据](../input/batch47-publication-receipt.json)。

## 1. 原问题与本批推进位置

完整目标仍为指定三维临界自由零场最近邻 Ising 态中
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax),
 \qquad c>0,\quad \Delta_\sigma\in(1/2,1),
\]
在全部实网格 \(a\downarrow0\)、不抽子序列的同一非高斯随机广义场极限。全部实 Schwartz 混合矩、完整 OS/欧氏/反射正性/聚类、分离点光滑相关函数、归一化二点幂律及完整 Möbius/SCT 协变都属于原题量词。本批没有完成该合取命题。

已有 TG/FC 支付特定有限块图的固定分量标记比较及原实际平均 \(\mathcal L(t)\le1\)。原 AC 的 score 收缩要先完成原双分量和，完整梯度估计则带有全局 trace 费用。MCC 直接证明带标记的单坐标曲率，在边/三角块图上支付实际删除 score 后，再以原 Gram 求和，消去这项新梯度界对图大小的依赖。

MCC 的核心结论只覆盖边与三角块经单割点拼接的有限图。FC 的四环标记支配是另一项已付命题，不能由其零场比较直接求导获得 MCC 的曲率。MCC 未采用四环作为新基例。

## 2. 保持原分量及其未归一化倾斜

以归一化自旋计数定义有限铁磁图的 \(Z_D(h)\)，\(\zeta_D(h)=Z_D(h)/Z_D(0)\)。原源加真空双 current 的完整根分量 raw 权为
\[
 \widehat Q_{xr}(C)
 =W_{xr}(C)\frac{Z_{V\setminus C}(0)^2}{Z_V(0)^2},
 \qquad R_C(h)=\frac{\zeta_{V\setminus C}(h)}{\zeta_V(h)}.
\]
继承原 RP 的完整分量恒等式
\[
 \sum_C\widehat Q_{xr}(C)=G_{xr},\qquad
 \sum_C\widehat Q_{xr}(C)R_C(h)^2
       =\operatorname{Cov}_h(\sigma_x,\sigma_r).
\]
仅在 \(G_{xr}>0\) 定义 \(Q_{xr}=\widehat Q_{xr}/G_{xr}\)；零 raw 通道直接处理，重复端点仍保留根。源、分量和场依赖的倾斜质量都不重新选择。

对固定非负递增 mark \(\phi(C)\)，令
\[
 U_{xr}^{\phi}(h)=E_{Q_{xr}}[R_C(h)^2\phi(C)],\quad
 m_i=E_h\sigma_i,\quad m_i^C=\widetilde E_{V\setminus C,h}\sigma_i,\quad
 \delta_i^C=m_i-m_i^C,\quad I_i^C=\mathbf1_{\{i\in C\}},
\]
其中删除域均值在删除位置延拓为零。

## 3. 精确坐标二次式与新的凹性命题

固定其余物理场，对坐标 \(i\) 求和有
\[
 Z_V(h)=\alpha\cosh(h_i+\eta),\qquad
 m_i=\tanh(h_i+\eta),
\]
\(\alpha,\eta\) 与 \(h_i\) 无关。若 \(i\in C\)，\(R_C^2\) 是常数乘 \(1-m_i^2\)；否则 \(R_C\) 是 \(m_i\) 的仿射函数。因此 \(U^\phi\) 恰为
\(a+b m_i+c m_i^2\)，没有使用局部 Taylor 展开。

MCC8 在任何有限图上给精确恒等式
\[
 \mathcal G_{xr,i}^{\phi}
 :=E_{Q_{xr}}[R_C^2\phi(C)\{I_i^C-(\delta_i^C)^2\}]
 =-\frac12(1-m_i^2)^2\frac{d^2U^\phi}{dm_i^2}.
\]
MCC 的新几何命题是：**在边/三角块图上，对任意有限非负耦合、任意有限混合符号实场、全部端点、坐标及非负递增 \(\phi\)，\(\mathcal G_{xr,i}^\phi\ge0\)。**

这是对后验均值 \(m_i\) 的坐标凹性。恒等式本身不保证一般图上的符号；它也不是对原场 \(h_i\) 的凹性。

常数 mark 的曲率由原条件协方差分解给
\[
 \mathcal G_{xr,i}^{1}
 =\frac{\operatorname{Cov}_h(\sigma_x,\sigma_i)
         \operatorname{Cov}_h(\sigma_r,\sigma_i)}{G_{xr}}\ge0.
\]
加入递增 mark 后仍需新证明，不能直接将这项无标记消去插入矩阵平均。

## 4. 三角基例与单割点闭合

三角顶点为 \(r,i,b\)，边耦合 \(u=J_{ri},v=J_{ib},w=J_{rb}\)。五个非空 upsets 中只有“分量含 \(b\)”需额外支付。以 \(x_j=e^{2h_j}\) 写原三自旋配分多项式 \(P=A+x_iB\)，其曲率清分母后保留
\[
 W_{xr}(V)AB-\frac14W_{xr}(\{r,b\})(B-A)^2.
\]
正自旋权给
\[
 \frac{(B-A)^2}{4AB}
 \le \sinh^2(u+v).
\]
对重复根及另一端点，原 current 权的剩余项分别精确等于
\[
 W_{rr}(V)-\sinh^2w\,\sinh^2(u+v)
 =\sinh^2u\,\sinh^2v
 +2\sinh u\cosh u\,\sinh v\cosh v\,\sinh w\,e^{-w}\ge0,
\]
\[
 W_{br}(V)-\sinh w\cosh w\,\sinh^2(u+v)
 =\sinh u\cosh u\,\sinh v\cosh v\,e^{-2w}\ge0.
\]
更新坐标为源端点时，负项对应的分量本来没有该源，权为零。由此关闭所有三角端点、事件和零耦合边界；有限层分解覆盖任意非负递增 mark。

单割点拼接保留原 current 奇偶分解及全部外域配分。源在一侧而更新在另一侧时，居中后的另一支分量 law 随更新变化，不能将其固定。本稿将 mark 分成原侧基础值与非负增量，精确分解为原侧平均加另一侧真空根平均的非负组合。

第一项随有效根场变化，但其完整根均值满足
\[
 m_v=a+b\,m_i,
\]
两个系数是固定其余场后条件于 \(\sigma_i=\pm1\) 的均值组合。凹二次式与该仿射函数复合仍凹。第二项的系数和 marks 真正独立于更新坐标，可调用另一侧凹性。跨侧源的居中权只作为非负系数使用，其总质量不被设成一；只有居中 \(Q_{vv}\) 真空通道有已证明的质量一。

这给任意两个已满足该曲率性质的有限图的单割点闭合，包含不交并、孤立点、零边及任意有限块数和度数。没有引入一般较大二连通块的结论。

## 5. 先支付原分量 score，再恢复原 Gram 双和

保留 \(X=\sum_xw_x\sigma_x\)、\(w\ge0\)、\(F=Gw\) 与原
\[
 Q_k=\sum_{x:G_{xk}>0}\frac{w_xG_{xk}}{F_k}Q_{xk},\qquad
 s_i=\sqrt{q_i}\sigma_i,\quad f_k=\sqrt{q_k}F_k .
\]
只在正通道形成该混合。令
\[
 A=\sqrt QG\sqrt Q,\quad
 B_C=A-\widetilde{\operatorname{Cov}}_{V\setminus C,0}(s),\quad
 M_C=\sum_{i\in C}q_i,\quad (d_C)_i=\sqrt{q_i}\delta_i^C,
 \qquad Q=\operatorname{diag}(q_i).
\]
逐坐标曲率乘原 \(q_i\) 后求和，得到每个实场下
\[
 E_{Q_k}[R_C^2\phi(C)\|d_C\|^2]
 \le E_{Q_k}[R_C^2\phi(C)M_C].
\]
这个结论在原组件平均以后成立。

保持全有序与重复观察标签，
\[
 \mathfrak A_k(z)=2f_k E_{Q_k}[R_C(\sqrt q\,z)^2B_C],\quad
 T_0=\|\mathfrak A(0)\|_{\rm HS}^2
 =\|\kappa_{4,0}(X,s,s,s)\|_{\rm HS}^2,
\]
\[
 g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},\qquad
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
\]
活跃根给 \(g\ge q_k^2>0\)，无活跃通道不造归一化。\(B_C\) 只用 entrywise 非负/递增，不视为 PSD。

固定 \(D\)，先以 \(\phi(C)=g_k(C,D)\) 应用曲率，再乘
\(Q_k(D)R_D(h)^2\) 并求和。这保留同一个场，且不把变化的 \(R_D^2\) 塞进被求导的固定 mark。交换两组件后，
\[
 E_{\Pi_0}[R_C^2R_D^2(\|d_C\|^2+\|d_D\|^2)]
 \le E_{\Pi_0}[R_C^2R_D^2(M_C+M_D)].
\]

## 6. 原实际密度与不带全局 trace 的梯度界

实际输出为 \(O_t=t s+B_t^{\rm raw}\)，\(h(t)=\sqrt q\,O_t\)，来自同一个原 Ising 样本。对 \(t>0\) 保留
\[
 N_{CD}(t)=E_{\rm actual}[R_C^2R_D^2],\qquad
 \nu_{CD,t}(dz)=N_{CD}(t)^{-1}p_t(z)R_C^2R_D^2\,dz.
\]
MCC38 写出同一完整输出空间上的确切密度
\[
 p_tR_C^2R_D^2
 =e^{-t(M_C+M_D)}
       \frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3}.
\]
外域分子、第三逆幂及每个 \(N_{CD}\) 全部保留。零时刻输出为零、score 和梯度为零，不使用正密度形式定义 \(\nu_{CD,0}\)。

数值费用附加原 \(q_iF_i\le w_i\) 与真实
\(\rho=\|A\|_{\rm op}\le1\)。既有 TG/DC 支付原
\((M_C+M_D)^2+\|B_C\|_{\rm HS}^2+\|B_D\|_{\rm HS}^2\)
整笔费用 \(d(\rho)=6+12\rho+18\rho^2\le36\)。因而
\[
 E_{\Pi_0}\!\left[N_{CD}E_{\nu_{CD,t}}
                    (\|d_C\|^2+\|d_D\|^2)\right]
 \le E_{\Pi_0}[N_{CD}(M_C+M_D)]
 \le\sqrt{d(\rho)\mathcal L(t)}\le6.
\]
直接对固定矩阵平均求导并保留原双分量和，得
\[
 \frac{\|\nabla_z\mathfrak A(z)\|_{\rm HS}^2}{T_0}
 =4E_{\Pi_0}[R_C^2R_D^2\langle d_C,d_D\rangle]
 \le2\sqrt{d(\rho)\ell(z)}\le12,
 \qquad \ell(z)=\|\mathfrak A(z)\|_{\rm HS}^2/T_0.
\]
再在原实际输出平均，仍有右侧
\(2\sqrt{d(\rho)\mathcal L(t)}\le12\)。常数不随有限图大小、块数或度数增长，对全部有限时间成立。它不是指定时间的 \(O(t)\) 梯度界。

## 7. 固定初始矩阵的 \(3t\) 连续性与积分费用

在实际观测 filtration 中使用 innovation Brownian \(W_t\)，
\[
 d\mathfrak A(O_t)=-b(O_t)\,dt
                         +\nabla\mathfrak A(O_t)\,dW_t,
\quad b_k=2f_kE_{Q_k}[R_C^2B_C(M_C-\|d_C\|^2)].
\]
新曲率先给 \(b\ge0\) entrywise；随后 TG 传播递增 mark \(B_CM_C\)，得
\[
 0\le b\le b_0,\quad (b_0)_k=2f_kE_{Q_k}[B_CM_C],\qquad
 0\le\mathfrak A(O_t)\le\mathfrak A(0).
\]
设 \(\mathscr D_t=\mathfrak A(0)-\mathfrak A(O_t)\)。Ito 与
\(\langle\mathscr D,b\rangle\ge0\) 给积分梯度不超过
\(E\|\mathscr D_t\|^2\)；逐项
\(\mathscr D^2\le\mathfrak A(0)\mathscr D\) 及
\(E\mathscr D_t\le tb_0\) 再给
\[
 E\int_0^t\|\nabla\mathfrak A(O_s)\|_{\rm HS}^2\,ds
 \le E\|\mathscr D_t\|_{\rm HS}^2
 \le t\langle\mathfrak A(0),b_0\rangle
 =\frac t2T_0 E_{\Pi_0}(M_C+M_D)
 \le3tT_0 .
\]
同一展开还给
\[
 \max\{0,1-t\sqrt{d(\rho)}\}\le\mathcal L(t)\le1.
\]
这些都是固定初始 \(B_C\) 对应量的界。积分梯度界不能改写成每个指定时间的线性小量，\(\mathcal L\) 下界也不是时间单调性。

## 8. 完整实际第四张量及仍未付的步骤

原目标仍使用
\[
 -\kappa_{4,h}(X,s_k,s_i,s_j)
 =2f_k E_{Q_k}[R_C(h)^2(H_C(h))_{ij}],
\]
\[
 H_C(h)=\operatorname{Cov}_h(s)
 -\widetilde{\operatorname{Cov}}_{V\setminus C,h}(s)
 -2d_C(h)d_C(h)^{\mathsf T}.
\]
新界控制 \(\nabla E_Q[R_C^2B_C(0)]\)，未控制
\(\nabla d_C\) 的移动 covariance 差，也未消去原 moving pair kernel 中的逆 \(g\)。原实际第四能量的相对上界仍需这一步。

MCC46 还保留精确单坐标实际符号更新中的两个平方：
\[
 E_\varepsilon\|U_{\rm new}\|^2
 =\|U-\lambda\mathbf G_i\|^2
      +4\lambda\|D_i-\lambda m_i\mathbf G_i\|^2.
\]
条件符号权为 \((1+\varepsilon\tanh(a)m_i)/2\)，
\(\lambda=\tanh^2(a)/(1-\tanh^2(a)m_i^2)\)；\(\mathbf G_i\) 和 \(D_i\) 在主文 MCC45–46 精确定义。新 \(\mathbf G_i\ge0\) 不删除正方差项，因而未推出条件二阶收缩或 MC9。

## 9. 审查、来源及继续方向

MCC 作者为 advance_actual_average；root 提供原测度保留指导、完整梯度应用方向及第 7 节积分论证与下界，均为作者侧。独立审查由未参与 MCC 构造的 review_sixth_curvature 完整重建 MCC1–47 及全部无编号正文、来源和边界后给出 PASS，无必须修订项；其 TG 作者身份只属于明确旧前提，不给 MCC 免审或额外票。最终 480 LF 审查已经作者及 root 全文接收，作者另保存 76 LF 接收记录，均为零额外票。

审查的两项非阻断记号范围明确保留：\(Q=\operatorname{diag}(q_i)\)；MCC45 的等式可用于一般固定标量 mark，而其不等号限于本稿规定的非负递增 mark。冻结主文的 pending 是原作者冻结时刻的真实状态，后来的审查与接收单独保存，不倒填或改写原字节。

浮点及精确有理探针只记录路线选择。有限样本没有给四环、K4、所有耦合或所有源的曲率定理；本批正文的三角/单割点论证为解析证明。原记录及程序按精确身份保存，不重新运行并包装为独审。

近期对其他 unit 的只读进展用于路线选择；普通零场双副本 blue 关联、原池成本约束等使用各自的概率 law，未进入 MCC 冻结前提。任意旧混合符号场和实际后验第三逆幂仍须在下一步保留。

本批不修改任何其他 unit 或既有冻结成果，不新增实 \(R\)、增长体积或完整记录的极限交换，也不撤销已付 fixed-\(R\) 与原相对下界。后续核心工作是一般图的原带标记曲率/分量比较，以及把固定初始标记控制连接到实际移动第四张量。
