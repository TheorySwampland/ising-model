# 第35批：原模型泡图平方下界与森林上的原 Gram 似然支付

2026-10-09，unit **Ising 3.3.5**。本批采用 Development 44（GL）与 Development 45（RV）的完整稿件及各自完整非作者审稿。各 unit 地位平等；涉及旧 peer Hardy 结果时，采用的是固定来源下的具体假设和证明。

本批有两个不同范围的进展：原始三维模型的初始四阶累积量平方和获得第二个泡图因子，从而放宽已证明的弱观测响应窗口；有限森林上的完整原组件 Gram 似然及初始费用可在任意观测强度下支付。另有一个适用于一般有限有环图的特定根组件标记支付。

本报告已通过完整采用审查；GL 与 RV 各有一份完整非作者数学 PASS，最终来源、冻结复制和导航另行核验。

原始依据见[题目](../input/problem.md)、[本批来源](../input/batch35-source.json)、[最终采用审稿](../work/review-batch-35.md)和[来源绑定审计](../input/batch35-source-binding-audit.json)。后两项及最终来源在相应阶段完成；本报告不预先宣称发布成功。

## 1. 原问题仍完整保留

题目指定的是 \(\mathbb Z^3\) 上最近邻、零外场、临界逆温度的自由极限 Ising 状态。要找固定的 \(\Delta_\sigma\in(1/2,1)\) 与固定 \(c>0\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
在所有实网格 \(a\downarrow0\) 上无须抽子列地依分布收敛为同一个非零随机温和分布。每阶、每组实 Schwartz 函数的混合矩须收敛到有限极限，并满足标量 OS 的正则性、欧氏不变性、置换对称性、反射正性与聚类；至少一个实测试函数下须非高斯。非对角 \(n\) 点函数须光滑，\(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\)，且在所有点及像均有限的定义域上满足全部 Möbius 变换（包括特殊共形变换）的指定协变律。

本批没有证明该全量结论。下面 \(J(R)>0\) 是每个有限原始尺度上的初始响应量；其尺度极限仍可为零。它不等于题目所需的宏观四点缺陷正振幅，也不提供固定纯幂归一化或全实网格唯一极限。

## 2. 原始模型的泡图平方下界

完整证明见 [RV](../work/root-variance-bubble-square.md) §1–6；采用范围包括 RV1–24 及其中的有限到完整观测极限步骤。

写 \(G(z)=E_{\mu_{\beta_c}^{\mathrm f}}\sigma_0\sigma_z\)。对每个实 \(R\ge1\)，保留原来的高斯源、完整方差和标定：
\[
 w_i=e^{-|i|_2^2/(2R^2)},\quad
 X=\sum_iw_i\sigma_i,\quad
 F_k=\sum_iw_iG(i-k),\quad
 \lambda=F_0,\quad q_i=w_i/\lambda,\quad V=E_0X^2.
\]
令 \(s_i=\sqrt{q_i}\sigma_i\)，并定义
\[
 \mathcal B_R=\sum_iw_iG(i)^2,\quad W_p=\sum_iw_i^p,\quad W=W_1,\qquad
 \mathcal T_0=\sum_{k,i,j\in\mathbb Z^3}\kappa_4(X,s_k,s_i,s_j)^2,\quad
 J=\mathcal T_0/(6V).
\]
这里的泡图严格使用所显示的高斯宽度。求和保留有序标签及重复物理顶点，源始终为完整的 \(X\)。

### 2.1 从旧半正定性提取根方向

在任意有限、零初始场、有限非负成对耦合的铁磁图上，对给定完整非负源，Ding–Song–Sun 的混合场比较保留根自旋方差后给出
\[
 0\le \operatorname{Cov}_h(X,\sigma_k)
       \le F_k\operatorname{Var}_h\sigma_k
 \qquad(h\in\mathbb R^\Lambda).
\]
精确保留原 source-plus-vacuum 根组件律 \(Q_{X,k}\)。对有限观测集 \(I\)，令
\[
 \mathsf B_C(i,j)=\sqrt{q_iq_j}
       \bigl(G_{ij}-G^{\Lambda\setminus C}_{ij}\bigr),\quad
 U_k=E_{Q_{X,k}}\mathsf B_C,\quad v_k(i)=\sqrt{q_i}G_{ki}.
\]
删除指标的相关函数延拓为零。对每个 \(F_k>0\) 的通道，
\[
 U_k\succeq v_kv_k^\top,\qquad
 -\kappa_4(X,\sigma_k,s_i,s_j)=2F_k U_k(i,j),
\]
从而
\[
 \mathcal T_{0,I}\ge
 4\sum_{k\in I}q_kF_k^2
      \left(\sum_{i\in I}q_iG_{ki}^2\right)^2.                 \tag{35.1}
\]
零率和零相关通道按 RV8–11 处理，不除以零。一般 \(U_k\succeq0\) 已由旧 PR22 证明；当 \(k\in I,q_k>0\) 时，上述秩一下界也可从旧重复根行及 Schur 补得到。单个 \(\mathsf B_C\) 没有被宣称半正定。

### 2.2 完整高斯求和中的新增因子

旧高斯比较保留 \(F_k\ge\lambda w_k\)、\(V\le\lambda W\) 及 \(W_5\ge5^{-3/2}W\)。同一个偶性及双曲余弦计算对 \(G^2\) 给出
\[
 \sum_iw_iG(i-k)^2\ge w_k\mathcal B_R .
\]
在恢复原始无限状态并完成全部观测求和后，得到
\[
 \boxed{\quad
 \mathcal T_0\ge\frac{4W_5}{\lambda}\mathcal B_R^2,\qquad
 J\ge\frac{2W_5\mathcal B_R^2}{3\lambda V}
      \ge\frac{2}{3\,5^{3/2}}\frac{\mathcal B_R^2}{\lambda^2}.
 \quad}                                                       \tag{35.2}
\]
这是对旧 SL 单泡图下界的明确改进：在同一 \(R,\lambda,V,W_5\) 下多出实际因子 \(\mathcal B_R\ge1\)。它没有重新声称 PR 的矩阵半正定性、重复自旋恒等式或旧高斯比较是新结果。

极限次序是固定 \(R,I\)，先在真正的有限自由自旋盒中截取完整高斯源，再用确定性源尾和有限维相关收敛恢复原始状态；有限维 PSD 锥闭性保留秩一下界。最后耗尽 \(I\)，对两侧非负完整求和取极限。不需要构造无限体积组件概率律。

对任意受限 \(I\)，只能采用 RV16 的受限内和。不能把完整 \(\mathcal B_R\) 塞入任意有限观测子集。

## 3. 已证明响应窗口的实际扩大

在同一个原始模型、原始率及实际联合观测
\[
 Y_i(t)=\sqrt{tq_i}\sigma_i+Z_i
\]
下，令 \(M_t=E[X\mid Y(t)]\)、\(L_t\) 为其最佳线性预测、\(N_t=E|M_t-L_t|^2\)。旧 [CV](../work/cubic-variance-cancellation.md) 已构造完整 \(L^2\) 三次校正预测量 \(\widetilde X_t\)，并证明
\[
 c(t)J\le\frac{N_t}{t^3V}\le J+2t,\qquad
 \frac{E|M_t-\widetilde X_t|^2}{t^3V}
       \le2t+(1-c(t))J,
\]
其中 \(c(t)=(1-t)^2/((1+t)^3+2t^3)\)，\(0<t<1\)，且 \(0\le1-c(t)\le5t\)。

本批只把新下界代入这个已经证明的完整响应桥。设
\[
 A_R=\lambda_R^2/\mathcal B_R^2,\qquad
 1\le A_R\le\min\{\lambda_R^2,W_R/\mathcal B_R\}.
\]
RV20–21 给出
\[
 c(t)\le\frac{N_t}{t^3VJ}\le1+3\,5^{3/2}tA_R,\qquad
 \frac{E|M_t-\widetilde X_t|^2}{t^3VJ}
       \le5t+3\,5^{3/2}tA_R.
\]
因此 \(t_mA_{R_m}\to0\) 时，前一比值趋于一，后一比值趋于零；允许 \(J(R_m)\to0\)。

旧 peer 3.3.3 的 Hardy H2 已被本 unit 采用，证明同一个原始临界自由状态的立方泡图至少按 \(\log(2+R)\) 增长。RV 对该旧命题重新核对固定 commit 下的完整正文、审稿和明确的 Duminil-Copin–Panis/MMS 输入。高斯权在半径 \(R\) 的立方盒中不小于 \(e^{-3/2}\)，故
\[
 \mathcal B_R\ge c\log(2+R),\qquad
 A_R\le C R^3/\log(2+R).
\]
于是对于任意实 \(R\to\infty\)，可采用明确的尺度窗口
\[
 \boxed{\quad t_RR^3/\log(2+R)\longrightarrow0.\quad}          \tag{35.3}
\]
例如 \(t_R=R^{-3}\sqrt{\log(2+R)}\) 满足新窗口而不满足旧 SL25 所显示的 \(t_RR^3\to0\)。这比较的是两个充分条件，不是必要阈值，也没有断言旧稿所有更精细的数据依赖条件都失败。

Hardy 对数泡图本身不是本批新结果；其旧审稿披露了作者侧参与，本批不额外计非作者票。比较协方差中的超对数结果、固定临界指数或严格正宏观振幅均未作为前提。

## 4. 原 Gram 似然的精确演化与森林支付

完整证明见 [GL](../work/gram-likelihood-forest-payment.md) GL1–22 及未编号论证。本节取任意有限、零初始场、有限非负成对耦合的铁磁 Ising 图，以及完整非负源 \(X=\sum_{x\in\Lambda}w_x\sigma_x\)。保留完整 \(V,F\)、给定有限观测集 \(I\)、率 \(q_i\ge0\) 和原根组件混合，令 \(I\) 外的率为零。本节的 \(\mathcal T_0\) 是 \(k,i,j\in I\) 的相同完整有序累积量平方和。

引用下文含 \(\rho\le1\) 的 \(84\) 及 \(14/28/36\) 数值费用时，采用 GL 的标定 \(q_iF_i\le w_i\)，且 \(\rho=\|\operatorname{Cov}_0(s_{I_*})\|_{\rm op}\)，\(I_*=\{i\in I:q_i>0,F_i>0\}\)。GL 的矩阵收缩可限于该 source-active 块：其余与源独立分量的删除差及源累积量为零，完整张量值不变，原输出坐标仍保留。单独的森林标记支配和 \(\mathcal L(t)\le1\) 不需要这一额外标定。

当 \(\mathcal T_0>0\) 时，以初始
\[
 g(C,D)=\langle\mathsf B_C,\mathsf B_D\rangle_{\rm HS}\ge0
\]
定义原 \((k,C,D)\) Gram 概率 \(\Pi\)，权重正比于
\(4q_kF_k^2Q_{X,k}(C)Q_{X,k}(D)g(C,D)\)，总归一化恰为 \(\mathcal T_0\)。均值留在平方内部；零 \(g\) 通道不使用未定义商。

令 \(M_C=\sum_{i\in C}q_i\)、\(R_C\) 为原删除外部配分函数比，\(p_C\) 为在原来全部输出坐标上的删除模型密度。已删除但正率的坐标保留纯高斯输出。因此
\[
 R_C=e^{-tM_C/2}\frac{p_C}{p_{\rm actual}},\qquad
 \mathcal L(t)=E_\Pi E_{\rm actual}[R_C^2R_D^2].
\]
共享密度的被积式保留 \(p_C^2p_D^2/p_{\rm actual}^3\)，没有把两份组件放到独立记录中。

GL7–12 先给一般有限图的精确演化。采用 GL 指定的全部原记录的 Brownian 观测实现，其各定时刻分布与上面的 \(Y(t)\) 一致，\(\mathcal W\) 是该记录过滤下的 innovation Brownian motion。明确取 \(d_C(i)=\sqrt{q_i}(m_i-m_i^{\Lambda\setminus C})\)，删除均值延拓为零，并令 \(\mu=M_C+M_D\)，则
\[
 d(R_C^2R_D^2)
  =-2R_C^2R_D^2(d_C+d_D)\cdot d\mathcal W
   +R_C^2R_D^2(K-\mu)\,dt,
\]
\[
 K=\|d_C\|^2+\|d_D\|^2+4d_C\cdot d_D.
\]
初始 Gram 平均并不使每个 \(K\) 非负。固定根、实际场及折扣 \(v\ge0\)，令
\[
 b_C=Q_{X,k}(C)e^{-vM_C}R_C^2,\quad
 U=\sum_Cb_C\mathsf B_C,\quad
 W=\sum_Cb_C\mathsf B_C\|d_C\|^2,\quad
 V_\ell=\sum_Cb_C\mathsf B_Cd_C(\ell).
\]
GL9–10 将完整两份组件和 \(\sum_{C,D}b_Cb_Dg(C,D)K(C,D)\) 精确写成
\[
 2\langle U,W\rangle_{\rm HS}+4\sum_\ell\|V_\ell\|_{\rm HS}^2\ge0
\]
支付的是完整平均后的该项。GL12 还证明
\(\mathcal L(0)=1\)、\(\mathcal L'(0)=-E_\Pi\mu\) 以及
\(\mathcal L''(0)\le6(2+4\rho+8\rho^2)\le84\)，其中原 source-active 标定给 \(\rho\le1\)。这个二阶喷射没有统一余项或正半径 Taylor 结论。

### 4.1 森林上的全强度标记支配

在有限铁磁森林上，固定端点通道的唯一路径被强制包含。每条路径外边的零场双流开边参数为 \(\theta_e^2\)，\(\theta_e=\tanh J_e\)。GL13–17 对外部树枝的完整配分因子递推后，得到倾斜开边率
\[
 p_e(h)=\frac{\theta_e^2(1-m_e(h)^2)}
                    {1-\theta_e^2m_e(h)^2}\le\theta_e^2 .
\]
原端点混合权重保持不变；可耦合成较小的倾斜组件。倾斜总质量
\(\operatorname{Cov}_h(\sigma_x,\sigma_k)/G_{xk}\le1\) 由旧树上路径回归界支付。故对所有非负、随组件包含关系递增的 \(\phi\)，
\[
 E_{Q_{X,k}}[R_C(h)^2\phi(C)]\le E_{Q_{X,k}}\phi(C)
 \qquad(h\in\mathbb R^\Lambda).                              \tag{35.4}
\]
该森林支配本身不需要 adaptation 假设。正率但与完整源无关的独立分量只按原证明作密度因子消去，不擅自改变实验。

若 \(i,j\) 在同一棵树，初始 \(\mathsf B_C(i,j)\) 是 \(\sqrt{q_iq_j}G_{ij}\) 乘以组件命中其唯一路径的指标；\(i=j\) 时路径为单点，不同树的条目为零。因此 \(g(C,D)\) 非负且对两份组件分别递增，得到
\[
 \boxed{\quad \mathcal L(t)\le1\quad(t\ge0,\ \text{有限森林}).\quad} \tag{35.5}
\]
同理，只要 \(g\Phi\) 是非负且分别递增的实际分子，就可把其似然加权原 \(\Pi\) 平均压回初始平均；不要求商 \(\Phi\) 递增。第34批 DC 的完整多项式分子满足这一条件，故其初始 \(14/28/36\) 费用在这里获得任意正时间似然加权支付。

GL22 进一步给精确折扣分数项的积分支付
\[
 0\le E_\Pi\!\int_0^t
 E_{\rm actual}\!\left[e^{-(t-u)\mu}R_C(u)^2R_D(u)^2K(u)\right]du
 \le1-E_\Pi e^{-t\mu}\le\min\{1,4t\}.
\]
该有限森林结论不扩大为一般有环图的组件支配。多重连接会破坏所用单枝乘积分解。

## 5. 一般有限图上的一个指定根标记

RV25–31 另行证明了有环图也成立的特定命题。设
\(\phi_k(C)=\mathbf1_{\{C\ne\{k\}\}}\)，即原根组件命中根的正耦合邻点，令 \(p_k=Q_{X,k}(\phi_k=1)\)。

利用 DSS 的非负扰动比较沿明确固定的路径积分，再精确分离 \(k,k\) 通道的单点根组件，RV28 给出
\[
 E_{Q_{X,k}}[R_C(h)^2\phi_k(C)]
       \le p_k\operatorname{Var}_h\sigma_k.                  \tag{35.6}
\]
这里 \(p_k=1-(w_k/F_k)p_0\)，且
\(p_0=(Z_{\Lambda\setminus\{k\}}(0)/Z_\Lambda(0))^2\)。零相关通道与孤立根按原稿显式处理。没有把路径替代完整组件，也没有引入混合符号场射线单调性。

在同一个实际有限联合记录下，旧 EQ11–12 的条件方差恒等式支付
\[
 E_{\rm actual}E_Q[R_C(h(t))^2\phi_k(C)]
 \le p_k b(tq_k)\le p_ke^{-tq_k/2},
\quad b(u)=e^{-u/2}E\operatorname{sech}(\sqrt uZ),              \tag{35.7}
\]
其中 \(k\in I\)，\(b(0)=1\)；未观测根只采用上界一，不增加输出。

两侧在零场恰等于同一个 \(p_k\)，比较所有带符号方向的二次项还得到
\[
 \boxed{\quad E_Q[\phi_k(C)\mathsf B_C]\succeq
                   p_k v_kv_k^\top .\quad}                 \tag{35.8}
\]
这保留原事件概率；允许 \(q_k=0\) 或 \(k\notin I\)，不除以根率或 \(p_k\)。此处只支付指定的非单点根标记，未证明任意命中集、任意递增标记或任意带标记删除矩阵的同类结论。

## 6. 仍需突破的准确位置

**固定强度的原模型相对预算。** RV 的 \(A_R\) 仍有尺度依赖；本批没有证明 \(\sup_R A_R<\infty\)。CV28 所需的每个固定 \(0<\tau<1\) 下
\[
 N_t\le C_\tau t^3V_RJ(R)
 \quad(R\ge1,\ 0<t\le\tau)
\]
仍未完成。式35.3属于观测强度随尺度消失的定理。

**一般有环图的完整动态核。** [RP5](../work/root-pair-posterior-budget.md) 的目标还包含两份移动矩阵
\(\mathsf H_C=\mathsf B_{C,h}-2d_Cd_C^\top\) 的带符号内积。GL 的固定初始 Gram 似然支付并未支付这个完整量。有限森林的完整四阶实际预算已由旧 TP5–6 得到，不能把 GL 再登记为一次新的树上全预算解决。一般有环图的共享似然、移动 Hessian 及无限状态通道仍各按原条件保留。

**原始标度极限。** 固定 \(\alpha=2\Delta_\sigma\in(1,2)\) 的全尺度二点上界、非零固定纯幂全实网格极限、宏观非高斯缺陷以及完整高阶共形协变，都没有被本批下界和有限模型支付取代。

## 7. 来源、审稿与发布边界

GL 与 RV 各有独立的 main/source/freeze/review/review-source 五件。作者方的 root、complex_strip_author 及其 child 检查均不计非作者票；两组完整独审由实际非作者 gram_pair_review40 完成。报告的两阶段采用审查不额外增加 GL、RV、Hardy、PR、CV、EQ、TP、DSS 或 DCP 的数学票。

来源文件逐字保留两组六份数学 JSON 原件，并另存各自完整数学稿和完整独审为 canonical 文件；作者冻结、报告阶段审稿、前一实际回执、装配记录与本报告原稿形成有向无环的来源绑定。祖先的旧结论和本人的实际阅读范围分别记录，不以某个 unit 名称替代证明审查。

实际第34批提交为 **727932be17a4a5d79c430e9069c78126ead91eb1**；其完整原文回读及实际并发重基历史已保存。本批继续只写 Ising 3.3.5 前缀。新观察到的其他 unit 提交与目录变化是并发元数据；除 RV 已明确绑定的旧 Hardy 正文和原始来源外，没有因此新采用其他证明。

GL/RV 的旧 checkpoint、UNFROZEN、待审措辞保留其写作时点含义；后续完整独审和本批采用另行记录。RV 旧380行版在 root 阅读期间变动过，root 不为那段阅读虚配一个完整旧版本身份；最终396行正文已重新全文读。数学源还保留其实际来源定位、显示修复及排除过的错误初读归因。

旧会话后台是否停止、未发布内容是否恢复仍为 **UNKNOWN**。发布依据是实际父提交、本 unit 完整基线相等、范围限定的候选树、保留其他子树、非强制 expected-parent 更新及 immutable 原文回读；不会从旧界面空闲推断安全。

本报告及两组采用边界已由非作者 gram_pair_review40 完整审查并给出 PASS；第一阶段审稿为22848 bytes／161 LF，SHA256 c97b26b2c766a6cdb8421c09f94e2944edee7f12fa6c7a19990af675165a2334。最终来源、复制和导航另行核验；报告各阶段不增加 GL、RV 或祖先的数学票。

仅使用手工数学推导与阅读。程序限于 UTF-8 文本、JSON、路径、行数、字节、哈希、链接和 Git 树元数据；未运行数学程序、枚举、数值或符号检查、模拟或旧测试。后续未冻结的探索不纳入本批。**原始问题仍 OPEN。**
