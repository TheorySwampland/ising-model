# 第二十八批：一般适配树的实际后验四阶预算与一致三阶响应

2026-10-09 UTC。Unit **Ising 3.3.5**。接续已实际发表的第27批0e618aac9bc9d9567b46f627d9ea60d309b55c55；实际父提交为6fb14be0eb785d12b05c69701c805ce665f4586e，11份变更文件共1,005,760 UTF-8字节全部完成不可变精确回读。source保留真实收据；本批不假定任何旧会话未发布内容已经恢复。

原目标仍是 [input/problem.md](../input/problem.md) 中原三维临界最近邻 Ising 模型的非高斯共形全标度极限，**尚未解决**。本批证明一项规模一致的有限图结果：对任意有限适配铁磁树，完整后验四阶平方预算被原初始预算线性控制。保留中位点的局部观测平方相关和，使树上不同深度的源费用得到完整支付。

[TM主稿](../work/posterior-tree-median-budget.md) / [完整独审](../work/review-posterior-tree-median-budget.md) 先给出中位点公式与一个粗几何费用障碍；[TP主稿](../work/tree-path-source-payment.md) / [完整独审](../work/review-tree-path-source-payment.md) 证明一般树的新路径支付。本报告另将TP与已证CV组合，写出一致小强度响应及实际立方预测器的相对误差推论。

## 1. 一般有限树上的完整预算

固定任意有限物理树，零初场，有限非负耦合 \(J_e\)，并记
\[
 G(x,y)=E_0\sigma_x\sigma_y
       =\prod_{e\in[x,y]}\tanh J_e,\qquad G(x,x)=1.
\]
取确定性有限非负源 \(w\) 和率 \(q\)，要求
\[
 X_w=\sum_xw_x\sigma_x,\qquad
 F_x=(Gw)_x,\qquad q_xF_x\le w_x .
 \tag{B28.1}
\]
源 \(X_a=\sum_xa_x\sigma_x\) 可取任意确定性的 \(0\le a\le w\)，无须 \(a\) 自身满足适配。观测仍是原先验下的真实通道
\[
 s_x=\sqrt{q_x}\sigma_x,\qquad
 Y_x(u)=\sqrt u\,s_x+Z_x ,
\]
其中 \(Z\) 是独立于自旋的标准Gaussian噪声。后验场恰为
\(h_x(u)=\sqrt{uq_x}\,Y_x(u)\)，未换后验分布。

对全部有序物理三元组，包括重复标签，定义
\[
 \mathcal T_q(h;a)
 =\sum_{i,j,k}q_iq_jq_k
   \kappa_{4,h}(X_a,\sigma_i,\sigma_j,\sigma_k)^2.
\]
TP5证明
\[
 \boxed{\quad
 E\,\mathcal T_q(h(Y(u));a)
 \le(1+6\sqrt u)^2\mathcal T_q(0;w),
 \qquad u\ge0\text{ 有限},\quad0\le a\le w .
 \quad}
 \tag{B28.2}
\]
这个张量不等式不要求谱上界或小时间。常数与树的规模、深度、度数、耦合、非负源和不等速率无关；它是在**实际输出律下的平均**，不是所有确定性外场的逐点断言。

若原方差 \(V_w=E_0X_w^2>0\)，所有量都除以同一个 \(6V_w\)，得到
\[
 \mathcal Q_4(a;u\mid w,q)\le(1+6\sqrt u)^2J_3(w,q),
 \qquad J_3(w,q)=\frac{\mathcal T_q(0;w)}{6V_w}.
 \tag{B28.3}
\]
不以有效源的方差重新归一化。零源的非归一化陈述直接为零；不写 \(0/0\)。

## 2. TM的粗费用障碍究竟排除了什么

TM在每个实场证明了树回归、三阶中位点以及完整源导数公式。若把中位点的后验偏置直接界成1，会产生几何费用 \(E_{\rm geom}\)。TM构造一族深度 \(L=4N\) 的二叉树，每条边 \(\tanh J=1/\sqrt2\)，共同率
\[
 q=\frac1{(L+1)(L+4)},
\]
并取
\[
 w=(1-qG)^{-1}e_o,\qquad
 F=(1-qG)^{-1}G(\,\cdot\,,o),\qquad w=e_o+qF.
\]
这是真实有限铁磁树；\(qF\le w\)、\(\rho\le1/4\)，且 \(1\le V_w<2\)。其源不是原三维Gaussian源，率也不是 \(w/\lambda_R\)。

在这族上，TM的完整构造和后验分析证明
\[
 \frac{E_{\rm geom}}{\mathcal T_q(0;w)}\longrightarrow\infty,
 \qquad J_3(w,q)\asymp L^{-2}.
\]
但保留实际后验平均时，TM已经得到
\[
 \mathcal Q_4(u)\le(4+120000u)J_3.
\]
因此发散的是一个过粗的确定性支付，不能反向推出实际后验预算反例。TP在本批进一步把这族的实际预算改进为(B28.2)，并将范围推广到任意满足(B28.1)的有限树。

## 3. 精确中位点张量与源腿

对观测三元组 \((i,j,k)\)，令 \(b=\operatorname{med}(i,j,k)\)。在任意有限实场写
\[
 E_h[\sigma_x\mid\sigma_b]
 =\alpha_{x\mid b}+\beta_{x\mid b}\sigma_b .
\]
树条件独立性给
\[
 0\le\beta_{x\mid b}\le G(x,b),\qquad
 0\le\operatorname{Cov}_h(\sigma_x,\sigma_b)\le G(x,b).
\]
记 \(m_b=E_h\sigma_b\)、\(B_r(b)=\kappa_{r,h}(\sigma_b,\ldots,\sigma_b)\)，
\(c_b^a=\sum_xa_x\beta_{x\mid b}\)，以及沿源方向的导数
\(v^a_{i\mid b}=D_a\beta_{i\mid b}\)。TM给出
\[
 \kappa_{4,h}(X_a,\sigma_i,\sigma_j,\sigma_k)
 =c_b^a\beta_{i\mid b}\beta_{j\mid b}\beta_{k\mid b}B_4(b)
 +B_3(b)\sum_{\text{三个出现位置}}
       v^a_{i\mid b}\beta_{j\mid b}\beta_{k\mid b}.
 \tag{B28.4}
\]
其中 \(v^a_{b\mid b}=0\)，且
\[
 0\le c_b^a\le F_b,\qquad
 |v^a_{i\mid b}|\le2\sqrt{F_bF_iG(b,i)},\qquad
 |B_4(b)|\le2,\quad |B_3(b)|\le2|m_b|.
\]
所有重复标签保留。重复观测顶点必是对应中位点，源位置导数是否为零由(B28.4)逐位置决定。

零场 \(B_3=0\)、\(B_4=-2\)，所以
\[
 \mathcal T_q(0;w)=4Z,\qquad
 Z=\sum_{i,j,k}q_iq_jq_k
       F_b^2G(b,i)^2G(b,j)^2G(b,k)^2 .
 \tag{B28.5}
\]
这是精确初始张量，不是对它的树图上界。

## 4. 新路径支付：保留局部观测平方相关和

保留中位点依赖的
\[
 B_b^{\rm obs}=\sum_\ell q_\ell G(b,\ell)^2
\]
并定义
\[
 E_B=\sum_{i,j,k:\ i\ne b}q_iq_jq_k
       B_b^{\rm obs}F_bF_iG(b,i)G(b,j)^2G(b,k)^2.
\]
TP13的新增确定性结论是
\[
 \boxed{E_B\le Z.}
 \tag{B28.6}
\]

证明固定有序 \((j,k)\)，取唯一路径 \(P=[j,k]\)。若 \(b\in P\)，令 \(D_b(P)\) 为路径外、投影到 \(b\) 的顶点。它们互不相交，且
\[
 \{i:\operatorname{med}(i,j,k)=b,\ i\ne b\}=D_b(P).
\]
设 \(W_b(P)=\sum_{i\in D_b(P)}w_iG(b,i)\)。适配条件恰好支付原指标i：
\[
 \sum_{i\in D_b(P)}q_iF_iG(b,i)\le W_b(P).
\]
展开 \(B_b^{\rm obs}\)，令 \(a_0=\operatorname{med}(\ell,j,k)\)。路径乘积恒等式把固定 \((j,k,\ell)\) 的费用化为
\[
 G(j,k)^2G(a_0,\ell)^2
 \sum_{b\in P}F_bW_b(P)G(a_0,b)^2 .
\]
以下两次源支付均无需除法：
\[
 G(a_0,b)F_b\le F_{a_0},\qquad
 \sum_{b\in P}G(a_0,b)W_b(P)
 =\sum_{i\notin P}w_iG(a_0,i)\le F_{a_0}.
\]
因此内层和至多 \(F_{a_0}^2\)。余下对有序 \((\ell,j,k)\) 的求和恰等于完整Z，没有残余的 \(i\ne b\) 限制或额外计数因子。这也包括单点路径 \(j=k\)、零耦合、零率和零F。

## 5. 从局部实际偏置到总张量

真实有限Gaussian观测的归一化innovations给
\[
 E\,m_b(u)^2
 =\int_0^u E\sum_\ell q_\ell
    \operatorname{Cov}(\sigma_b,\sigma_\ell\mid Y(v))^2\,dv
 \le uB_b^{\rm obs}.
 \tag{B28.7}
\]
这里从零初场的 \(m_b(0)=0\) 出发；无须假设不同中位点后验量独立。

在实际 \(L^2(\Omega;\ell^2)\) 中，将(B28.4)分成中心项和三个源位置项。中心项的范数至多 \(2\sqrt Z\)。每个源位置项平方范数至多
\[
 16\sum_{i,j,k:\ i\ne b}q_iq_jq_k
 E m_b(u)^2 F_bF_iG(b,i)G(b,j)^2G(b,k)^2
 \le16uE_B\le16uZ.
\]
先逐点约束其余场依赖系数，再取平均，未拆分相关乘积。三个完整有序求和的置换保留各物理标签的不等速率。Minkowski于是给
\[
 \sqrt{E\mathcal T_q(h(Y(u));a)}
 \le2\sqrt Z+12\sqrt{uZ}
 =(1+6\sqrt u)\sqrt{\mathcal T_q(0;w)}.
\]
这完成(B28.2)。若 \(Z=0\)，四项范数直接全为零，仍无除法。

## 6. 移动源、累计预算及响应

任意观测集I均通过把I外速率置零处理，完整树与原源w保留。为应用PM／PP响应转换，再要求 \(V_w>0\)、\(\rho=\|\sqrt{D_q}G\sqrt{D_q}\|_{\rm op}\le1\)。

对 \(0<T<1\)，适配条件给 \(Af\le f\)，分组Neumann级数给
\[
 0\le b_{T,I}=(1+TA_I)^{-1}f_I\le f_I.
\]
因此PM的确定性有效源系数满足
\[
 (1-T+u)w_x\le a_{T,u,I,x}\le w_x,\qquad0\le u\le T.
\]
TP直接以原w/q/V应用(B28.3)，不另要求有效源适配。对时间权重 \(3u^2/T^3\) 积分得
\[
 \overline{\mathcal Q}_4(T;I)
 \le\left(1+\frac{72}{7}\sqrt T+27T\right)J_{3,I}.
 \tag{B28.8}
\]
原始非线性优势 \(N_I\) 的两个已付转换于是成为
\[
 \frac{N_I(T)}{T^3V_w}
 \le\frac{e^{T^2/2}}{(1-T)^2}
      \left(1+\frac{72}{7}\sqrt T+27T\right)J_{3,I},
\]
\[
 \frac{N_I(t)}{t^3V_w}
 \le U(t)J_{3,I},\qquad
 U(t)=\frac{(1+6\sqrt t)^2}{(1-t)^3},\quad0<t<1 .
 \tag{B28.9}
\]
前者来自PM，后者来自PP。无谱限制、全部有限时间的张量定理不被误说成全部时间的响应定理。

## 7. 新组合推论：一致三阶响应与相对立方预测器

这一节是root对TP与既有[CV](../work/cubic-variance-cancellation.md) / [CV完整独审](../work/review-cubic-variance-cancellation.md)的新组合推论，须由非作者单独核查，不由TP的审稿自动覆盖。下述模型始终是第6节满足两项适配条件的有限树和任意观测限制。

记 \(V=V_w\)、\(J=J_{3,I}\)，并取
\[
 B(t)=(1+t)^3+2t^3,\qquad
 c(t)=\frac{(1-t)^2}{B(t)},\qquad
 \alpha_t=\frac{1-t}{B(t)}.
\]
CV22的有限图下界与(B28.9)合起来给
\[
 \boxed{\quad c(t)J\le\frac{N_I(t)}{t^3V}\le U(t)J,
                   \qquad0<t<1.\quad}
 \tag{B28.10}
\]
两个常数只依赖t，且都趋于1。因此对所有这些有限树、源、率和观测集，只要 \(J>0\)，
\[
 \left|\frac{N_I(t)}{t^3VJ}-1\right|
 \le\max\{1-c(t),\,U(t)-1\}\longrightarrow0.
\]
此收敛对整个模型类一致，即使沿树规模增大的序列 \(J\to0\)。它不是先固定每张有限图再得到的非一致Taylor余项。

还可得到真实可观测立方预测器的相对误差。令
\[
 d_{ijk}=-\kappa_4(X_w,s_i,s_j,s_k),\qquad C_t=1+tA_I,
\]
\[
 H_t=\frac16\sum_{i,j,k\in I}d_{ijk}
 [Y_iY_jY_k-(C_t)_{ij}Y_k-(C_t)_{ik}Y_j-(C_t)_{jk}Y_i].
\]
这些是CV的实际协方差正规排序，不把Y当Gaussian。令 \(M_t=E[X_w\mid Y]\)，\(L_t\) 为同一实验的精确最优线性预测器。CV16、CV21证明
\[
 EH_t^2\le B(t)VJ,\qquad
 E[(M_t-L_t)H_t]\le-(1-t)t^{3/2}VJ.
\]
第二式使用H的可观测性，将CV中 \(X_w-L_t\) 的相关转为后验残差的相关。

以同一个已证可观测校准
\[
 \widetilde X_t=L_t-\alpha_t t^{3/2}H_t
\]
展开平方，并使用新的(B28.9)，便得
\[
 \begin{aligned}
 \frac{E|M_t-\widetilde X_t|^2}{t^3V}
 &\le[U(t)+\alpha_t^2B(t)-2\alpha_t(1-t)]J\\
 &=[U(t)-c(t)]J .
 \end{aligned}
\]
即
\[
 \boxed{\quad
 E|M_t-\widetilde X_t|^2
 \le[U(t)-c(t)]t^3VJ,\qquad0<t<1.
 \quad}
 \tag{B28.11}
\]
这次误差完全相对J，去掉了旧CV25的加性 \(2t\) 费用；限制在已付TP的有限树范围。由标量公式 \(U(t)-c(t)\to0\)；更具体地，对每个固定 \(\tau\in(0,1)\)，它在 \(0<t\le\tau\) 上为 \(O_\tau(\sqrt t)\)。在 \(J=0\) 时(B28.9)强制 \(N_I(t)=0\)，同时 \(d=0\)、\(H_t=0\)，所以(B28.11)直接为零，不需除J。时间零只解释未归一化的零误差。

在原自旋／噪声联合律中，令 \(H_Z\) 为把上述H公式的 \(Y,C_t\) 换成 \(Z,1\) 所得的纯噪声三阶Hermite多项式。CV17–19给
\[
 EH_Z^2=VJ,\qquad \|H_t-H_Z\|_2\le\sqrt{B(t)-1}\sqrt{VJ}.
\]
三角不等式进一步给 \(J>0\) 时
\[
 \boxed{\quad
 \frac{\|t^{-3/2}(M_t-L_t)+H_Z\|_2}{\sqrt{VJ}}
 \le \sqrt{U(t)-c(t)}
      +\alpha_t\sqrt{B(t)-1}+|1-\alpha_t|
 \longrightarrow0 .
 \quad}
 \tag{B28.12}
\]
因为先以(B28.11)比较 \(-\alpha_tH_t\)，再写
\(H_Z-\alpha_tH_t=\alpha_t(H_Z-H_t)+(1-\alpha_t)H_Z\)，故这是实际联合律中的范数比较。\(H_Z\)不能由Y单独观测，不作为估计器；它随有限模型改变，这里没有宣称产生一个固定的极限分布。

## 8. 当前边界、角色与并发

TM作者为posterior_budget25，root对其实际后验均方窗口有作者贡献；TP及本报告第7节作者为root。非作者scale_review24完整独立审阅TM1–34和TP1–30以及各自全部未编号论证，均PASS且无必须修正项；两个独审分别419 LF、421 LF，root均已完整读取。报告新增第7节由非作者batch22_report_review单独完整核查B28.10–12及未编号推论，174 LF短审给出PASS且无必须修正项；不把这一票计作额外TM／TP／CV整稿审阅。最终报告／来源／导航仍由该报告审者另作phase 2复核。主稿历史pending-review文本保持原字节，由独立冻结审稿给出当前数学处置。

TM的粗几何障碍、其特殊树上的实际支付、TP的一般树预算以及本报告的CV组合形成同一自然第28批。TP保留development cache29的历史文件头，未另增一个unit或把它重复发表为另一批。两篇主稿与两篇数学独审按精确冻结字节采用。

本轮root完整重读CV主稿494 LF及完整独审；采用CV16、CV19、CV21–22及其校准定义作为第7节的直接有限图输入。此前CV的无限观测构造不是本批树上小强度推论的极限步骤。无新primary定理、SQ假设、数值指数或模拟前提。

03:25:39 UTC只读main仍为第27批实际0e618aac；04:30:01 UTC再查为3b9e1c32f0f16780ef15d6362e03fcaba241851e，领先23个同行提交。两次完整owned树均为beae7875265ce3030aba72bb989f3d34ea45f03e，共509项、503个blob，且与本地基线精确一致。后一次compare返回300条路径，已达上限，不能据它声称完整路径检查；完整owned树与实际父root／research各子树的身份控制发布隔离。本批计划新增本unit八个文件、更新五个导航，保护498个旧非导航正文；发布前仍重取新鲜父树并作非强制expected_sha更新。

另只读核查同行3.3.3在6fb14be0eb785d12b05c69701c805ce665f4586e的[PAT主稿](https://github.com/TheorySwampland/ising-model/blob/6fb14be0eb785d12b05c69701c805ce665f4586e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/posterior-appell-transfer-and-all-strength-tensors.md)、完整独审和报告。PAT6给出原模型全有限强度的绝对预算上界864；PAT5／7的趋零结论保留既定SQ缺陷零分支与UT输入，且全强度趋零限于完整观测记录。它们没有给出相对J3线性上界。本批完整读取的是这三份PAT正文，没有重新完整读取UT及祖先链；PAT不作为TM、TP或第7节的数学前提。其余新同行提交本轮仅核对提交元数据，不作正文采用。

[来源](../input/batch28-source.json)、[报告复核](../work/review-batch-28.md)与[资料审计](../input/batch28-source-binding-audit.json)将区分完整数学独审、报告新增短推论核查、来源阅读和发布完整性。旧后台终止及旧未发布工作恢复仍未知；各unit等地位并只读参考。

目前树证明仍使用唯一路径、精确中位点初始张量和不交侧分支。原立方格点有环，尚未得到替代支付或已付的迁移定理。第27批的原模型完整预算和相对观测截断没有改变这个事实。原Gaussian源PF18／PM22相对上界、原固定正非高斯幅度、固定纯幂及正归一化下的唯一全实mesh场、全部混合Schwartz矩、同一场的OS／聚类／非高斯性和完整Möbius／SCT协变仍需证明。

