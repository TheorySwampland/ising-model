# Ising 3.3.10：第八批研究报告

日期：2026-10-09 UTC。负责人：Lacia。研究对象仍为
完整题面指定的三维临界最近邻、单位耦合、零场自由态。

**完整非高斯共形标度极限仍未证明。本批关闭了完整辅助高斯高阶余项的
弱测试缺口，并把包围探针的实际 SCT 应力壳准确转到奇子格线性场；
另外构造了实现原自旋局部得分的正速率概率形变。**
这些结果使剩余工作集中到有符号原态 Ward 主项、同一张量的 SCT 壳层主项，
以及固定纯幂场构造本身。

## 1. 本批成果与复核

| 主证明 | 已证明的新接口 | 不随之成立的结论 |
|---|---|---|
| [完整条件高斯余项 CG1–CG27](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/conditional-gaussian-ward.md)；[独审](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/review-conditional-gaussian-ward.md) | 全部 Gaussian degree ≥2 的准确去卷积相位误差 \(O(b_a^2a^{-4})\)；显式零阶、一阶原自旋系数；(M) 下全部固定 normal products | 零阶或一阶主响应消失；共同非零应力幅度 |
| [一般柱函数 GC1–GC26](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/gaussian-cylinder-response.md)；[独审](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/review-gaussian-cylinder-response.md) | 同一完整余项对 \(C_b^2\) 柱函数的弱小；其条件方差仍 \(\asymp a^{-5}\)；保留低阶热平滑的准确公式 | 原物理场 Gaussian；可删除低阶热平滑；物理应力反项 |
| [原自旋局部响应 SS1–SS38、SS32a–b](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/spin-score-response.md)；[独审](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/review-spin-score-response.md) | 半径二单点居中得分、精确 tan 源恒等式与三阶误差；真实正速率局部过程、消失的鞅噪声与柱函数链式余项 | 几何漂移已匹配；正时间保持原 DLR；该过程等于辅助共形流 |
| [完整 SCT 壳相位 SH1–SH24](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/conformal-shell-phase.md)；[独审](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/review-conformal-shell-phase.md) | 六个光滑坐标帽保留原张量与完整端点；整个包围壳的 \(\Phi,\Psi\to\Xi\) 比较；实际/连续应变及自然限序 | signed 壳主项趋零；重叠源因子可以删除；任意 Schwartz 尾部已付 |

四份主体均有完整非作者解析复核。研究方向和部分候选公式在团队内共享，
作者与审稿人的实际贡献和阅读范围在各份独审及
[来源账本](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/input/batch08-source.json)中披露，不称盲审。
下文 (M) 指原归一化自旋场的全部固定阶、一致且由连续 Schwartz 半范数
控制的矩前提；既有单 bump 二矩接口可推出它，但该前提本身仍未证明。
本批没有运行数学枚举或数值拟合，也没有重跑旧 checker；
新风险均为条件化、实际支撑、Gaussian 接触、局部生成元与极限顺序。

## 2. 完整高阶辅助噪声已经可以去掉

沿用同一原态的精确辅助耦合，固定 \(\lambda>6\beta_c\)：
\[
 B=\lambda I+\beta_cN,\quad C=B^{-1},\quad
 \phi=B\sigma+\xi,\quad \xi\sim N(0,B)\ \text{且独立于 }\sigma,\quad
 \psi=C\phi .
\]
\(K=M-\kappa D\)、\(\kappa=3/2-\Delta\) 是上一批已经实现的真实有限
几何矩阵，\(L_{\rm tf}\) 为同一张量的实际 trace subtraction。
保留完整候选
\[
 \mathcal J=Z_a\mathcal Q_{\rm tf}-\mathcal A_K,\qquad
 \mathcal A_K=(\psi-\tanh\phi)^TK\phi-\operatorname{Tr}K .
\]
\(Z_a\) 是一致有界的实确定性系数；它的物理非零极限没有被选出。

条件于全部原自旋，在相关 Gaussian 场 \(\xi\) 的正确协方差空间中，
\[
 \mathcal J=\mathcal J_0(\sigma)+\ell_J(\sigma)^T\xi
                         +\mathcal R_{\ge2}.
 \tag{B8.1}
\]
这里的余项包含该条件化下的**全部**二阶以上 Gaussian 分量，
不是第七批 GS 的一个特定混合有向对投影。

固定 \(v\in C_c^\infty(\mathbb R^3;\mathbb R^3)\) 与实 Schwartz \(f\)，
写 \(Y_a(f)=b_af_a^T\psi\)、\(q_a(f)=b_a^2f_a^TCf_a\)。
CG 证明，对任意有界原自旋记录 \(|H_a|\le1\)，
\[
 \boxed{
 \left|e^{q_a(f)/2}E[H_a\mathcal R_{\ge2}e^{iY_a(f)}]\right|
 \le Cb_a^2a^{-4}=O(a^{2-2\Delta})\longrightarrow0 .
 }
 \tag{B8.2}
\]
因此
\[
 e^{q_a/2}E[H_a\mathcal J e^{iY_a(f)}]
 =\mu[H_a\{\mathcal J_0+i b_a\mathcal J_1(f)\}e^{i\Phi_a(f)}]
                                      +O(b_a^2a^{-4}),
 \quad \mathcal J_1(f)=\ell_J^Tf_a .
 \tag{B8.3}
\]
特征版本无需 (M)，对全部实网格成立。固定次数 Gaussian normal products
另有准确的 labeled-subset 展开；其余物理矩明确由 (M) 支付。

关键是先准确消除全局 Gaussian 方差，再作局部估计。
令 \(m=B\sigma\)、\(n_x=(Km)_x\)、\(d_x=(KB)_{xx}\)，并定义实积分
\[
 {\cal T}_s[h](m)=e^{s^2/(2\lambda)}
 E_{Z\sim N(0,\lambda)}[h(m+Z)e^{isZ/\lambda}],
 \qquad \partial_s{\cal T}_s[h]=i{\cal T}_s[h'] .
\]
一站回归给
\[
 \begin{split}
 e^{q_a/2}E_\xi[\tanh\phi_x(K\phi)_x e^{i(Y_a-\Phi_a)}\mid\sigma]
 ={}&\{n_x+i b_a(Kf_a)_x\}{\cal T}_{b_af_a(x)}[\tanh](m_x)\\
 &+d_x{\cal T}_{b_af_a(x)}[\operatorname{sech}^2](m_x).
 \end{split}
 \tag{B8.4}
\]
实际 \(d_x=(3\beta_c/2-\kappa\lambda)\omega_{a,x}=O(1)\)。
唯一粗的局部系数 \(n_x\) 是 \(O(a^{-1})\)，乘 \(O(a^{-3})\) 个活动点，
给出所需 \(a^{-4}\)。整个证明不对 tanh 作穿越复极点的形式平移。

### 一般光滑柱函数也成立，但低阶平滑必须保留

GC 用二阶 Gaussian 协方差插值证明，对固定
\(F\in C_b^2(\mathbb R^r)\)、Schwartz \(f_1,\ldots,f_r\) 和任意上述 \(H_a\)，
\[
 |E[H_a\mathcal R_{\ge2}F(Y_a(f_1),\ldots,Y_a(f_r))]|
 \le C b_a^2a^{-4}
       \sum_{p,q}\|f_p\|_\infty\|f_q\|_\infty\|\partial_{pq}F\|_\infty.
 \tag{B8.5}
\]
证明中两条真实源腿经 \(B(Cf)=f\) 收缩，直接作用于完整得分的 Hessian；
没有用总源方差乘以原始得分的普通范数。

对非零固定 \(v\)，同一个余项仍满足
\[
 \boxed{\qquad
 c_va^{-5}\le E_\xi[\mathcal R_{\ge2}^{\,2}\mid\sigma]
                            \le C_va^{-5}
 \quad\text{一致于全部 }\sigma .
 \qquad}
 \tag{B8.6}
\]
下界继承 GS 有向对投影，并核对删去零阶、一阶后投影仍在；
上界由实际梯度及条件 Gaussian Poincaré 公式新证明。
因此已证明强涨落和弱测试消失可在这个完整余项上同时发生。

一般柱函数的低阶项是
\[
 \mu\!\left[H_a\left\{
 \mathcal J_0\,\mathsf P_QF(\boldsymbol\Phi_a)
 +b_a\sum_p\mathcal J_1(f_p)
                  \mathsf P_Q\partial_pF(\boldsymbol\Phi_a)\right\}\right],
 \quad Q_{pq}=b_a^2(f_p)_a^TC(f_q)_a .
 \tag{B8.7}
\]
\(\mathsf P_Q\) 是准确 Gaussian 热平均。\(Q\to0\) 不能与未控的微观系数
相乘后直接删除；指数探针才有 B8.3 的显式去卷积。
这些都是联合耦合中的分析分解，未构造新的物理应力或证明物理场 Gaussian。

## 3. 剩余零阶项成为明确的原自旋局部响应

令 \(T_\lambda(s)=E\tanh(s+N(0,\lambda))\)，则
\[
 A_0:=E_\xi[\mathcal A_K\mid\sigma]=\sum_xa_x,\qquad
 a_x=(\sigma_x-T_\lambda(m_x))(Km)_x-d_xT_\lambda'(m_x).
 \tag{B8.8}
\]
SS 独立推导其单点因式。固定其余原自旋，设
\[
 h_x=\beta_c\sum_{y\sim x}\sigma_y,\quad t_x=\tanh h_x,\quad
 u_x=\sum_{z\ne x}(KB)_{xz}\sigma_z,
\]
\[
 \eta_\lambda(h)
 =1-\tfrac12\{T_\lambda(h+\lambda)-T_\lambda(h-\lambda)\}.
\]
真实单点 Gaussian 通道的 Bayes 公式给
\[
 \boxed{
 a_x=q_x(\sigma_x-t_x),\qquad
 q_x=\eta_\lambda(h_x)u_x+
       d_x\{\eta_\lambda'(h_x)-\eta_\lambda(h_x)t_x\}.
 }
 \tag{B8.9}
\]
\(q_x\) 与 \(\sigma_x\) 无关，整个对象半径二；
\(\eta_\lambda\) 在允许局部场区间上严格正，但 \(q_x\) 有符号。
从而 \(E[a_x\mid\sigma_{\ne x}]=0\)，并有准确 flip divergence
\[
 \mu[A_0G]=\tfrac12\sum_x\mu[a_x(G-G^x)] .
\]

当 \(\sup_x|b_af(ax)|<\pi/2\)，相同完整相位两边保留全部自旋：
\[
 \boxed{
 \mu[A_0e^{i\Phi_a(f)}]
 =i\sum_x\tan(b_af(ax))\,\mu[\sigma_xa_xe^{i\Phi_a(f)}].
 }
 \tag{B8.10}
\]
所以它的一阶源误差为
\[
 \left|\mu[A_0e^{i\Phi_a(f)}]
    -ib_a\mu\!\left[\sum_xf(ax)\sigma_xa_xe^{i\Phi_a(f)}\right]\right|
 \le C|b_a|^3a^{-4}=O(a^{5-3\Delta})\to0 .
 \tag{B8.11}
\]
这里不需要 (M) 或探针分离。任意附加记录 \(H\) 则必须保留
SS23 中的 \(H-H^x\) 项；B8.2 对任意记录的自由度不能被挪用到此处。

### 真正正速率的原自旋形变

显式加入一个原态可逆部分后，得到非负速率
\[
 c_x(\sigma)=\frac{|q_x|-\sigma_xq_x}{2}(1-\sigma_xt_x),\qquad
 \mathscr LG=\sum_xc_x(G^x-G).
 \tag{B8.12}
\]
有限活动集使其在每个网格上定义真实 Markov 半群。
DLR 的准确翻转密度比给
\[
 \mathscr L_\mu^*1=A_0,\qquad
 \left.\frac d{ds}\mu(P_sG)\right|_{s=0}=\mu[A_0G].
 \tag{B8.13}
\]
这实现的是 \(A_0\) 的**初始密度响应**。它不是完整 \(\mathcal A_K\)，
正时间法则也不被假定继续满足原 DLR。

设 \(\mathcal M_s(f)\) 是扣除真实漂移后的字段鞅。对每个固定 \(T\)，
任何初始法则都满足
\[
 E\sup_{s\le T}|\mathcal M_s(f)|^2
                    \le C T b_a^2a^{-4}\to0 .
 \tag{B8.14}
\]
可预测二次变差（跳跃平方的速率积分）逐路径有确定上界；
实际随机跳跃平方和没有被赋予该确定上界。
这还给一般 \(C_b^2\) 柱函数的逐配置链式公式
\[
 \mathscr L F(\boldsymbol\Phi_a)
 =\sum_p\partial_pF(\boldsymbol\Phi_a)\mathscr L\Phi_a(f_p)
                                      +O_F(b_a^2a^{-4}).
 \tag{B8.15}
\]
因此二阶链式余项和鞅噪声已经支付。留下的漂移
\[
 \mathscr L\Phi_a(f)
 =b_a\sum_x f(ax)\sigma_xa_x
  -b_a\sum_x f(ax)|q_x|(\sigma_x-t_x)
\]
未证明等于目标几何输运；小噪声不能替代这份证明。

SS35–SS37 还把 B8.11 的一阶项与 B8.3 中不可删除的第一 Gaussian 项
重新合成既有的线性源
\((Cf_a)^TKB\sigma=\sigma^TBK^TCf_a\)，外加已付的单点居中接触。
这核清了原自旋机制与 CW 的符号、权重一致。
输运本身仍归属既有 CW；没有从这种重组得到应力的非零 Ward 匹配。

## 4. 完整包围壳现在可以使用线性奇场

取 SCT 生成元 \(K_p(z)=2(p\cdot z)z-|z|^2p\)，
\(v_R=\chi(|z|/R)K_p\)，其中 \(\chi=1\) 于 \([0,1]\)，在 \([2,\infty)\) 为零。
连续与实际无迹应变记为
\[
 F_R=\mathcal C(v_R),\qquad
 F_R^a=e^a[v_R]-\delta\omega_a .
\]
实际的第四阶边系数修正保留；在完整模板位于 SCT 内部时，
\(F_R^a=0\) 准确成立。SH 证明
\[
 \operatorname{supp}F_R^a
   \subset\{R-a/2\le|z|\le2R+a/2\},\quad
 \|\partial^\alpha F_R^a\|_\infty\le C_\alpha|p|R^{1-|\alpha|},
\]
\[
 \|T_a^0(F_R^a)-T_a^0(F_R)\|_2\le C|p|\sqrt{aR}.
 \tag{B8.16}
\]
完整应变里的 scalar error 另外以确定性 \(O(|p|a)\) 支付，
没有假设 scalar trace 的 OS 界。

用六个支撑于 \(\pm z_i\ge|z|/3\) 的光滑球面帽准确分割**应力系数**。
每顶点三条对角乘同一个帽，保留逐点无迹；每个非对角仍在真实半格中心。
各帽的系数 Dirichlet 预算为
\[
 \mathscr D(F_{R,\alpha}^a)\le C|p|^2a^{-1}R^3.
 \tag{B8.17}
\]
每帽分别选自己的坐标 site 反射面，与同一个固定中心探针球严格分离，
包括全部自旋端点和条件预测的一层邻居。
各自 OS Cauchy–Schwarz 后只相加标量误差，不混用不同 OS 空间。

设全部探针及奇子格可测记录 \(H_a\) 位于同一固定紧球 \(B_{r_0}\)，
\(|H_a|\le1\)、\(R\ge R_0(r_0)\) 且 \(a\) 充分小，
\(\nu=\mu|_O\)、\(\Pi=E[\cdot\mid O]\)、
\(\Xi_a(f)=2b_a\sum_{x\in O}\sigma_xf(ax)\)。
现在有无需 (M) 的直接原场比较：
\[
 \begin{split}
 &\left|\mu[T_a^0(F_R)H_a e^{i\Phi_a(f)}]
 -\nu[(\Pi T_a^0(F_R^a))H_a e^{i\Xi_a(f)}]\right|\\
 &\hspace{16mm}\le C|p|\{
          |b_a|a^{-2}R^{3/2}+\sqrt{aR}\}.
 \end{split}
 \tag{B8.18}
\]
\(\Psi\to\Xi\) 的版本同样成立；固定乘积版本明确保留 (M)。

因此每个固定 \(R\) 的比较误差趋零，以下两个 signed shell 条件等价：
\[
 \lim_{R\to\infty}\limsup_{a\to0}
 |\mu[T_a^0(F_R)H_a\mathcal P(\Phi_a)]|=0
\]
及其实际投影应力、线性奇场版本。
**两者的消失都仍未证明。** 只是几何单平面障碍和相位误差已经关闭。

显式预算还允许对比较误差取
\[
 R(a)=a^{-\gamma},\qquad 0<\gamma<2(1-\Delta)/3.
\]
该窗口不提供未知 full Ward 或 signed shell 的一致 \(R\) 估计。
任意 Schwartz 探针通常跨过外壳，须另付尾部；本稿覆盖的是共用紧球的探针，
包括 FT/WF 已构造的安全有限 SCT 源轨迹。

## 5. 最值得继续的实际估计

目前应集中在同一个有限非零 \(Z_T\) 的
\[
 \mu[\{Z_TT_a^0(\mathcal C(v))
             +i\Phi_a(L_v^\Delta f)\}e^{i\Phi_a(f)}]\longrightarrow0,
 \quad L_v^\Delta=v\cdot\nabla+(3-\Delta)\operatorname{div}v/3,
 \tag{B8.19}
\]
以及同一张量的 signed SCT 连接区消失。
CG/GC 已付完整条件高阶噪声；SS 给明确低阶原态对象与真实正过程；
SH 允许把连接区转到 \(\Pi T^0,\Xi\)。
这些都给可直接接续的实际式子，但还没有使 B8.19 成立。

对正过程，新的有价值输入应当识别或控制 SS32 中的实际漂移，
并且对其改变后的法则有正确量词。
对原 Ward 路线，应当得到保持符号的物理应力—源匹配，
不能把 \(\eta_\lambda>0\)、普通接触正数或归一化的 RN 当作 \(Z_T\ne0\)。
对壳路线，应当控制 B8.18 转移后的**主项**，不能重复其已经付清的比较误差。

完整原题仍包括一次固定的 \(c>0,\Delta\in(1/2,1)\) 的存在、
所有实网格的 \(\mathcal S'\) 法则与所有 Schwartz 混合矩收敛、
非零非 Gaussian、scalar OS 含 clustering、光滑分离核、
规范 \(S_2(x,y)=|x-y|^{-2\Delta}\)，以及全部有限可容许 Möbius，
包括特殊共形变换。没有严格反例，也没有把任何子结论提升为完整场构造。

## 6. 来源、失败记录与保存

完整 ENTRY、题面、input README 和共享 AGENTS 在本批固定头
\(6f6cab3242b246bdbd5736f7a11e0d06b87800ae\) 核读。
真实递归树无截断；173 个已有 owned 文件与远端逐个 Git blob 一致，
未有待覆盖的本 unit 改动。其他 unit 的更新只读。

本批完整筛读 peer 3.3.9 batch07、peer 3.3.8 batch06 和
peer 3.3.3 spin-operator/pin 报告，只用于判断优先级。
其新定理未在本批作为前提采用，未把报告代替主证明核对。
新的外部数学工具仅是 Gaussian 协方差微分：
作者和 GC 审稿人分别核读 Voigtlaender 的出版社原文 Theorem 1、
Corollary 1 及证明和完整 §4，并在本稿所需范围自足重证。
访问失败和未读的祖先文献亦如实记录。

本批失败边界已落实为证明中的具体限制：全局 Gaussian 方差乘普通范数
丢掉源体积；删除第一 Gaussian 项丢掉输运；任意原态记录不能越过
spin-flip 差；硬角帽或逐对角不同掩码破坏已付 OS 条件；正速率和小噪声
不支付漂移；一般柱函数的低阶热平滑不能随意删除。

接续以 [未闭合估计 §14](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/open-estimate.md)、
[实际来源账本](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/input/batch08-source.json)、
[综合量词审查](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/review-batch08-scope.md)为准。
所有旧正文和并发成果保留。发布会以当时最新真实主树为父，
只叠加本 unit 已声明路径，并对新增提交作不可变完整正文读回核验；
发布动作的实际回执另行记录，不在研究证明中预写成功。
