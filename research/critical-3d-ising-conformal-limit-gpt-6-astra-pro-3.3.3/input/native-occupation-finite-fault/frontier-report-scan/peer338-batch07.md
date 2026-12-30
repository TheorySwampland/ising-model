# 第七批：真实稀疏记录、磁源实验与完整零点密度

Unit：**Ising 3.3.8**。日期：2026-10-09 UTC。

**完整联合命题仍未证明，也未被严格否定。** 本批在指定的原临界最近邻自由态中，建立可精确复合的调和网格重建、单点块采样的上下匹配误差、真实有限磁源实验的保留与重建，以及完整裸源 Lee--Yang 零点密度的全序列唯一性。另证明独立自由块的磁源信息损失不能由不知道源符号的任何后处理修复。这些是本 unit 相对既有归约的新结果，不是对三维共形标度极限已经存在或唯一的宣告，也不声称穷尽文献后的优先权。

本文为自然批次的聚合说明。完整推导、作者角色、正式非作者评审和最终文件身份分别保存在所链正文、评审与来源账本。下文区分已证原模型估计、显式条件结论、不同模型的比较障碍，以及仍需支付的临界输入。

## 1. 原题与继续保留的量词

原题始终是三维、单位最近邻耦合、零外场、临界无限体积自由态。需要一次固定的
\(\Delta_\sigma\in(1/2,1)\) 和 \(c>0\)，使

\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}
                 \sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]

对每一个实数网格序列 \(a\downarrow0\) 收敛，不选取子列；同时满足强
\(\mathcal S'\) 上的场律收敛、每个固定有限组实 Schwartz 探针的全部有限混合矩、非高斯性、完整标量 OS 公理（包括聚类与 Euclidean 对称）、分离点光滑核、标准二点核
\(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\)，以及所有像点有限的 Möbius 变换，包括特殊共形变换。

本批继续使用已经固定的非负紧支撑参考 \(\psi\)：

\[
 S(a)=\sum_xa_x\sigma_x,\qquad
 \Gamma_L^2=E_0S(\psi(\cdot/L))^2
       \asymp_\psi L^3\chi_{\lfloor L\rfloor},\qquad
 \chi_n=\sum_{|z|_\infty\le n}G(z).
 \tag{B7.1}
\]

这里 \(L\ge2\) 是真实尺度，不先取整再采样探针。已审计的原模型界
\(c n^{4/3}\le\chi_n\le Cn^2\) 仅作既有输入，不在本批重复证明，也没有替换成数值临界指数。记
\(X_L(f)=\Gamma_L^{-1}S(f(\cdot/L))\)。这个逐尺度方差参考仍是研究工具；原题要求的固定纯幂归一化尚未由它导出。

## 2. 调和网格：实际自旋上的线性重建与精确复合

完整证明见 [HG：harmonic-grid-response-batch-07.md](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/harmonic-grid-response-batch-07.md)。

令 \(\Sigma_{r,\tau}\) 是间距 \(r\) 的三个方向坐标平面网格。其补集是边长
\(r-1\) 的格胞。采用 \(\mathscr L=6I-\mathrm{Adj}\)，每条无向边的 Dirichlet 能量只计一次。对实可和源 \(a\)，逐胞解

\[
 u_r|_{\Sigma_{r,\tau}}=0,\qquad
 \mathscr L u_r=a\quad\text{于格胞内部},\qquad
 R_{r,\tau}a=a-\mathscr L u_r.
 \tag{B7.2}
\]

全部边界通量保留在 \(R_ra\) 内。这是正、保质量、\(\ell^1\) 收缩的源算子，权重等于简单随机游走的首次出口调和测度；所得统计量仍使用原来的相关 Ising 自旋。

由偶周期有限环面的 Gaussian domination，再借已采用的临界态唯一性传到规定自由态，得到所有实 \(t\) 的原态估计

\[
 E_0e^{t[S(a)-S(R_ra)]}
 \le\exp\left\{\frac{t^2}{2\beta_c}
           \langle a_I,\mathscr L_{D,r}^{-1}a_I\rangle\right\},
 \qquad
 \|\mathscr L_{D,r}^{-1}\|
 =\frac1{12\sin^2(\pi/(2r))}\le\frac{r^2}{12}.
 \tag{B7.3}
\]

支配估计仅在原零场态使用；没有假设混合边界态或磁倾斜态也有同一个矩阵支配。真实差值的指数界支付所有固定阶矩；格胞 Dirichlet 矩阵在内边界的对角仍为六，不能误用 Neumann 图拉普拉斯。

同相位且 \(r\mid s\) 时，首次出口与离散调和唯一性给出

\[
 R_sR_r=R_rR_s=R_s.
 \tag{B7.4}
\]

对应 Dirichlet 解是能量内积的嵌套投影。对于任意有限链
\(1=r_0\mid r_1\mid\cdots\mid r_J\)，若
\(e_j=\mathcal E_{r_j}(a)-\mathcal E_{r_{j-1}}(a)\)，则真实增量
\(Y_j=S((R_{r_{j-1}}-R_{r_j})a)\) 满足

\[
 E_0\exp\Bigl(\sum_jt_jY_j\Bigr)
 \le\exp\left\{\frac1{2\beta_c}\sum_je_jt_j^2\right\},
 \qquad \sum_jE_0Y_j^2\le\beta_c^{-1}\mathcal E_{r_J}(a).
 \tag{B7.5}
\]

这是没有层数损失的联合上界，不意味着真实增量独立、正交或 Gaussian。HG22a 进一步控制每层把上一层的显式重建源送入下一层后产生的非线性预测增益之和；左侧的输入随层变化，不能改成原始同一源在各层的非线性增益之和。

对任意固定实 Schwartz 探针、所有真实 \(L\)、所有整数相位和间距，设
\(\varepsilon_{L,r}=r^2/\chi_{\lfloor L\rfloor}\)，则

\[
 \|X_L(f)-\Gamma_L^{-1}S(R_rf(\cdot/L))\|_q
       \le C_{q,f}\sqrt{\varepsilon_{L,r}},\qquad
 N_r(\Gamma_L^{-1}f(\cdot/L))\le C_f\varepsilon_{L,r}.
 \tag{B7.6}
\]

\(N_r\) 是完整真实网格条件均值相对于全网格闭线性自旋空间的非线性预测增益。因而在
\(r=o(\sqrt{\chi_L})\)，特别是 \(r=o(L^{2/3})\) 时，**整个**归一化非线性增益趋零。上一批只有一个趋零的局部下界，本批补出了上界；对固定非零实 Schwartz 探针，间距二时上下界匹配为
\(N_2\asymp L^3/\Gamma_L^2\)。较大间距上的正增益下界仍未建立。

同一样本上的重建还支付全部固定混合矩误差，以及加权负 Sobolev 范数

\[
 E\|\rho(X_L-Z_{L,r})\|_{H^{-h}}^2\le C\varepsilon_{L,r},
 \quad \rho(x)=(1+|x|^2)^{-m},\quad m,h>3/2.
 \tag{B7.7}
\]

这蕴含差值在强 \(\mathcal S'\) 中依概率趋零。它转移极限律与矩的选择问题，没有独自证明任一方的极限存在。

二点比较还有额外抵消：由协方差的谱表示，拉普拉斯通量杀掉零频贡献，得到
\(|\operatorname{Cov}(S(a),S(\mathscr Lu))|\le\beta_c^{-1}\|a\|_2\|u\|_2\)。因此协方差与参考方差的相对误差是 \(O(\varepsilon)\)，优于一般矩误差的
\(O(\sqrt\varepsilon)\)。定义真实调和网格参考 \(\Gamma^{\rm H}_{L,r}\)，当两个端点的相对误差都足够小时，

\[
 \left|\log\frac{\Gamma^{\rm H}_{bL,r(bL)}}{\Gamma^{\rm H}_{L,r(L)}}
       -\log\frac{\Gamma_{bL}}{\Gamma_L}\right|
 \le C\{\varepsilon_{L,r(L)}+\varepsilon_{bL,r(bL)}\}.
 \tag{B7.8}
\]

这里比较的是**对数**归一化比。在 \(L_j=2^j\)、
\(r_j\approx2^{2j/3}/(1+j)^p\) 上，协方差和对数比误差在 \(p>1/2\) 时可和，范数与一般矩误差在 \(p>1\) 时可和。这些间距无需构成整除链；不能把此例与 B7.5 的额外层级假设混用。原来可能存在的缓慢振幅漂移仍由网格参考完整承接。

## 3. 单点块采样：具体方案的精确密度阈值

完整证明见 [SP：sparse-point-reconstruction-batch-07.md](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/sparse-point-reconstruction-batch-07.md)。

每个边长 \(r\ge2\) 的块只保留角点 \(o_z=\tau+rz\)，定义
\((B_ra)_{o_z}=\sum_{x\in Q_{r,z}}a_x\)，其余权重为零。辅助 Neumann 立方图只用于构造确定性边流，不赋予新的 Ising 法则。显式余弦谱与壳层求和给出任意两点间单位流能量小于 56；在偶环面上作 Hodge 投影后，原态 Gaussian domination 对任意有限边流同样有效。由此

\[
 \log E_0e^{t[S(a)-S(B_ra)]}
 \le\frac{28t^2r^3}{\beta_c}\|a\|_2^2.
 \tag{B7.9}
\]

稀疏角点之间没有最近邻边。给定其真实补集，自旋条件独立，单点条件方差至少为
\(\operatorname{sech}^2(6\beta_c)\)。这给出实际下界

\[
 \operatorname{Var}[S(a)-S(B_ra)]
 \ge\operatorname{sech}^2(6\beta_c)
       \sum_z\left(\sum_{x\in Q_{r,z}\setminus\{o_z\}}a_x\right)^2.
 \tag{B7.10}
\]

对固定非零实 Schwartz 函数、所有真实尺度和任意随尺度变化的整数相位，只要
\(r=o(L)\)，移位 Riemann 和与梯度余项给出上下匹配：

\[
 \boxed{\operatorname{Var}[X_L(f)-\Gamma_L^{-1}S(B_rf(\cdot/L))]
          \asymp_f\frac{r^3}{\chi_{\lfloor L\rfloor}}.}
 \tag{B7.11}
\]

因此这一确定的块质量加权重建均方误差趋零，当且仅当
\(r^3/\chi_L\to0\)。观测密度恰为 \(\rho_r=r^{-3}\)，条件等价于
\(\rho_r\chi_L\to\infty\)；已付出的显式充分窗口是 \(r=o(L^{4/9})\)。同相位整除时也有
\(B_sB_r=B_rB_s=B_s\)，全部固定混合矩可随误差一起转移。

这个必要条件只针对 B7.9 的具体权重方案；没有证明同一稀疏点记录的所有非线性统计量都必须满足它。点记录的无条件自旋仍有原来的临界依赖。

| 真实保留记录／统计量 | 已证误差预算 | 显式充分间距 | 范围 |
| --- | --- | --- | --- |
| 坐标平面网格的调和线性重建 | 方差、协方差比较 \(O(r^2/\chi_L)\) | \(r=o(L^{2/3})\) | 全部固定矩与强 \(\mathcal S'\) 差值；无匹配一般下界 |
| 每块一个角点的块质量加权重建 | 方差 \(\asymp r^3/\chi_L\)，当 \(r=o(L)\) | \(r=o(L^{4/9})\) | 该具体方案的均方充要阈值；全部固定矩转移 |
| 完整网格的非线性条件均值 | 磁源信息亏损 \(O(\chi_r/\chi_L)\) | \(r=o(L^{2/3})\) | 下一节的真实有界磁参数实验；常数保留参数范围 |

## 4. 原磁源实验：有限统计量、原条件重建与实际自由块障碍

完整证明见 [RE：retained-magnetic-experiment-batch-07.md](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/retained-magnetic-experiment-batch-07.md)，线性版本的推导另保存在 [root contribution](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/root-linear-experiment-contribution-batch-07.md)。

对原零场态作真实可和外源倾斜
\(d\mu_h=e^{S(h)-p(h)}d\mu_0\)。固定真实网格后，DSS 的任意实场逐项协方差比较和格胞 DLR 结构给出
\(\operatorname{Var}_{\mu_h}(S(v)\mid\Sigma_r)\le B_r(v)\)，其中
\(B_r(v)=\chi_r\sum_{x\notin\Sigma_r}v_x^2\)。没有用混号场下不适用的正场 GHS，也没有假设整个协方差亏损为正半定。

设 \(X=(X_1,\ldots,X_m)\) 是固定有限探针向量，
\(T=E_0[X\mid\Sigma_r]\)，
\(A_{ij}=\chi_r\sum_{x\notin\Sigma_r}a_{i,x}a_{j,x}\)。真实 \(\theta\) 磁倾斜下，即使只观测有限维的 \(T\)，仍有

\[
 E_{\mu_\theta}[\operatorname{Cov}_{\mu_\theta}(X\mid T)]
 \preceq(1+\theta^{\mathsf T}A\theta)A,
 \tag{B7.12}
\]

以及所有实 \(\theta,\eta\) 的相对熵亏损

\[
 0\le D(\mu_\theta\Vert\mu_\eta)
       -D(\pi_\theta^T\Vert\pi_\eta^T)
 \le\frac12(\theta-\eta)^{\mathsf T}A(\theta-\eta)
       [1+\max\{\theta^{\mathsf T}A\theta,\eta^{\mathsf T}A\eta\}].
 \tag{B7.13}
\]

混合不同真实边界后产生的条件均值波动已经支付。原态内两个间距二隐藏点还给出精确反例：同一个 \(T=0\) 原子中，条件三阶矩可以相反且非零。因此有限尺度的条件均值不是精确充分统计量，误差项不能删除。

取同一个、与磁参数无关的原零场条件核
\(K_0(T,d\omega)=\mu_0(d\omega\mid T)\)。若
\(b=\theta^{\mathsf T}A\theta\)，则

\[
 D(\mu_\theta\Vert K_0\pi_\theta^T)\le b/2+b^2/32,
 \qquad
 D(K_0\pi_\theta^T\Vert\mu_\theta)\le b/2,
 \qquad
 \|\mu_\theta-K_0\pi_\theta^T\|_{\rm TV}\le\sqrt b/2.
 \tag{B7.14}
\]

对归一化 Schwartz 探针，\(\|A\|\le C\chi_r/\chi_L\)。这在有界实磁参数集上一致地保存整个有限参数实验，重建核保留原相互作用。对这里所用、归一化方差有统一正下界的 Gaussian 单源，原实验对非零固定标量磁参数有正信息，不以非高斯性为前提；没有对可能线性相关的任意探针向量断言正定信息。

线性版本不把 \(T\) 偷换成条件均值：只需真实联合 Laplace 界
\(X\) 的代理矩阵为 \(V\)，\(X-Z\) 的代理矩阵为 \(E\)，其中线性统计量
\(Z\) 对标准 Borel 记录 \(U\) 可测。正文证明交叉参数不等式

\[
 E_{\pi_\theta^U}\operatorname{Cov}_{\mu_s}(X\mid U)
 \preceq C_0
 e^{\frac32\theta^{\mathsf T}V\theta+6\theta^{\mathsf T}E\theta
      +12s^{\mathsf T}Es}E,
 \quad C_0=4(92160)^{1/6}.
 \tag{B7.15}
\]

外层 \(\theta\) 与内层 \(s\) 不必相同；这一点支付两个方向的条件熵插值。HG 的实际 Dirichlet 能量矩阵满足所需联合残差界，所以有限维调和线性统计量在
\(r^2/\chi_L\to0\) 时也保留有界磁实验。对角化一个普通协方差上界不足以替代这里的完整联合指数矩前提。

本批还把比较放到固定物理比例的连续路径：对
\(L_t=Re^t\)、\(0\le t\le\log b_0\)，固定同一真实网格，保留整条预测路径及其导数。两端源的熵亏损保留
\((|\theta-\eta|+\min(|\theta|,|\eta|)|t-s|)^2\)，没有额外固定端点误差底。真实熵导数的差另付条件协方差项；不能从熵差很小直接微分。取足够小的增长网格间距时，这些导数误差与跨区间记录切换成本可在对数尺度上求和。不过保留实验自身的物理漂移仍没有可积性结论。

### 独立自由块无法经未知符号后处理恢复

新短证明见 [FB contribution](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/retained-free-block-testing-contribution-batch-07.md)。原 Gaussian 源归一化方差
\(v_L\in[v_*,v^*]\)。全局翻转与真实指数矩界给出，对每个固定
\(0<|\theta|\le A<\infty\)，

\[
 \|\mu_{L,\theta}-\mu_{L,-\theta}\|_{\rm TV}
 =\frac{E_0|\sinh(\theta X_L)|}{E_0e^{\theta X_L}}
 \ge c_A|\theta|,\qquad
 c_A=\frac{\sqrt{v_*}}4e^{-v^*A^2/2}>0.
 \tag{B7.16}
\]

这是先证总变差下界，不是错误地由 KL 下界反推总变差。B7.14 的同一个重建核使原网格或 \(T\) 边缘仍保留这个区分度，误差最多
\(|\theta|\sqrt B\)，其中
\(B=\chi_r\Gamma_L^{-2}\sum_xe^{-2|x|^2/L^2}\le C\chi_r/\chi_L\)。

另一个模型 \(\lambda_{L,\theta}\) 明确删除不同侧长 \(r\) 块间的边，并相对于自己的自由块乘积零场律倾斜。其全部配置的 Fisher 信息不超过 \(B\)，故
\(\|\lambda_{L,\theta}-\lambda_{L,-\theta}\|_{\rm TV}\le|\theta|\sqrt B\)。对任何同用于正负两个符号的 Markov 核 \(Q_L\)，数据处理给出

\[
 \max_{\epsilon=\pm1}
 \|Q_L\lambda_{L,\epsilon\theta}-\pi_{L,\epsilon\theta}\|_{\rm TV}
 \ge\frac{|\theta|}{2}(c_A-2\sqrt B).
 \tag{B7.17}
\]

若 \(B\to0\)，右端有严格正的下极限，并且对所有这样的核一致。核可以知道尺度、源形状、耦合与 \(|\theta|\)，但不能知道待区分的符号。此结果把上一批真实自由块压力损失升级为统计实验障碍；它与 Gaussian 或非 Gaussian 的可能场极限都相容。

## 5. 磁响应与完整 Lee--Yang 零点密度

完整证明见 [MR：magnetic-root-measure-batch-07.md](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/magnetic-root-measure-batch-07.md)，Gaussian 变换及反演保存在 [root contribution](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/root-measure-contribution-batch-07.md)。

### 5.1 原有限源的严格缺陷与临界窗口

对非零非负可和源 \(Y=S(a)\)，令
\(B=\sum_xa_x\)、\(V=\operatorname{Var}Y\)、\(D=-\kappa_4(Y)\)。固定有界源的 Lee--Yang 分解已排除二次 Gaussian 漂移，记正根坐标 \(\lambda_j\)，则
\(V=2\sum_j\lambda_j\)、\(D=12\sum_j\lambda_j^2\)。Cauchy 不等式和
\(p'_Y(u)\le B\) 给出

\[
 p'_Y(u)\ge\frac{uV}{1+u^2D/(6V)},\qquad
 \boxed{D\ge\frac32\frac{V^3}{B^2}.}
 \tag{B7.18}
\]

所有更高偶累积量也有相应带符号下界，首个虚零点有显式有限尺度上下界。对原 Gaussian 源作既定 \(\Gamma_L\) 归一化后，记 \(\delta_L=-\kappa_4(\Gamma_L^{-1}S(g_L))\)，其四阶缺陷至少为

\[
 \delta_L\ge c\frac{\chi_{\lfloor L\rfloor}}{L^3}
            \ge c L^{-5/3}.
 \tag{B7.19}
\]

这改进了本 unit 先前保留的微观下界，但仍可趋零，不能代替宏观非高斯正底。在 \(0\le a_x\le1\)（包括这里的 Gaussian 源）时，保留实际均匀场磁化包络还得到
\(D\ge(6V/u^2)[uV/(BM(u))-1]_+\)，使有限场与临界归一化的接口保留四阶缺陷依赖。

**显式条件后果。** 若另有原模型小场上界
\(M(u)\le Au^{r-1}\)（\(1<r<2\)，\(0<u\le u_0\)），则
\(\delta_L\ge c\chi_L^{r/(2-r)}/L^3\)。只有再付匹配的
\(\chi_L\ge cL^{3(2-r)/r}\) 下界，才能从这里取得宏观正底。两项新临界输入都未证明；没有引入未经核查的三维磁化指数或 hyperscaling。

### 5.2 全测度、端点无逃逸与真实磁导数

对实正定形状 \(Q\) 与中心 \(c\)，取裸 Gaussian 源
\(g_{Q,c}(x)=e^{-(x-c)^{\mathsf T}Q^{-1}(x-c)}\)，定义按体积计的零点测度

\[
 \nu_{Q,c}=\frac1{\sqrt{\det Q}}\sum_j\delta_{\lambda_j(Q,c)}.
 \tag{B7.20}
\]

本批从上一批各分数阶矩的极限推进到完整测度。单位立方积分比较证明，最短半轴
\(\ell(Q)=\sqrt{\lambda_{\min}(Q)}\) 趋于无穷时，单个中心与中心平均的相对压力误差是 \(O(1/\ell)\)，常数无需形状轴比上界，也不要求主轴与晶格对齐。

令 \(x=\lambda/(1+\lambda)\)。对权重
\(\lambda/(1+\lambda)\) 与 \(\log(1+\lambda)\) 后推至 \([0,1]\) 的有限测度，原压力给出两个端点的统一尾界。凹函数的割线夹逼支付导数收敛，正 resolvent 决定全部 Hausdorff 矩，因而得到唯一局部有限正测度 \(\nu_g\)：

\[
 P(u)=\int\log(1+u^2\lambda)\,\nu_g(d\lambda),\qquad
 P(u)=\int_{\mathbb R^3}\phi(ue^{-|y|^2})\,dy.
 \tag{B7.21}
\]

裸测度在 \((0,\infty)\) 上沿所有形状序列模糊收敛，两个加权有限测度在紧区间上弱收敛并有总质量收敛；对中心一致。没有端点原子、隐藏 Gaussian 漂移或零高度常数逃逸。这不是总变差收敛，也不是归一化随机场的唯一性。

第六批付出的联合窗口 \(\chi_{\rm eff}(u)=M(u)/u=o(L)\) 还可从相对压力传到真正的磁化导数。具体使用 MR33：在 \(t\in[1/2,3/2]\) 的全部邻近场 \(u\sqrt t\) 上，以同一 \(P(u)\) 为分母的压力误差一致不超过 \(\varepsilon\le1/4\)。在这个条件下，

\[
 \left|\frac{u\partial_up_{L,c}(u)}{L^3P(u)}
             -\frac{uP'(u)}{P(u)}\right|\le8\sqrt\varepsilon,
 \qquad
 \frac{\partial_up_{L,c}(u(L))}{L^3P'(u(L))}\longrightarrow1.
 \tag{B7.22}
\]

真实尺度、中心与任意满足窗口的正函数 \(u(L)\) 都在范围内。没有未经分母下界支付的 \(p''\) 相对误差。此前已证的临界归一化磁源
\(u=\theta/\Gamma_L\) 不落在这个充分窗口中。

若**另假设** \(\phi\) 在零场正则变化，指数为 \(r\in(1,2)\)，令
\(q=r/2\)，则在同一有效联合窗口内，按真实积分磁响应加权的坐标
\(u^2\lambda/(1+u^2\lambda)\) 收敛到 \(\operatorname{Beta}(1-q,q)\)。假设允许缓慢变化因子；该条件结论没有固定振幅，也没有进入被排除的临界归一化窗口。

### 5.3 零点密度的 Gaussian 变换、反演与剩余移动尾

对真实有限自由立方体的均匀磁场作同样的紧化和唯一性论证，得到热力学根测度
\(\nu_{\rm th}\)，其势为 \(\phi(u)\)。Tonelli 与 B7.21 给出精确变换

\[
 \frac{d\nu_g}{d\lambda}(\lambda)
 =\frac{\pi}{\sqrt2\lambda}\int_{[\lambda,\infty)}
       \sqrt{\log(t/\lambda)}\,\nu_{\rm th}(dt).
 \tag{B7.23}
\]

因此 \(\nu_g\) 有规范的局部 Hölder-\(1/2\) 连续密度，即使
\(\nu_{\rm th}\) 有原子。两次 Abel 积分给出包含左右导数及原子端点约定的逆变换；压力层面更有

\[
 \phi(e^x)=\frac1{\pi^2}\frac{d^2}{dx^2}
       \int_{-\infty}^x\frac{P(e^y)}{\sqrt{x-y}}\,dy.
 \tag{B7.24}
\]

积分端点与两次导数由 \(\phi(u)\le u\) 及正场连续性支付。它恢复完整均匀场方程状态，没有提供对未受控有限尺度误差求导的稳定性。

原临界模型中 \(M(u)/u\to\infty\)，由本批有限源响应界和
\(\chi_L\to\infty\) 直接得到；于是
\(\int\lambda\,\nu_g(d\lambda)=\infty\)。更具体地，有限尺度方差中来自裸根
\(0<\lambda\le R\) 的比例至多为
\(C\sqrt R/\chi_L\)，因此当 \(R(L)=o(\chi_L^2)\) 时该比例趋零。

原归一化根恰为 \(\lambda_j/\Gamma_L^2\)，其计数满足

\[
 \sum_j\delta_{\lambda_j/\Gamma_L^2}(E)
       =L^3\nu_{L,c}(\Gamma_L^2 E).
 \tag{B7.25}
\]

场选择所需的是 \(\lambda\asymp\Gamma_L^2\) 的移动尾，并保留右侧的
\(L^3\) 因子。B7.21 的固定尺度测度唯一性和 B7.24 的精确反演均未控制这部分。这给出了本路线下一步具体需要的新原模型估计。

## 6. 固定纯幂、跨尺度一致性与全序列选择还差什么

三种问题现在有更明确的接口。

**固定振幅。** 若原题成立，对同一个固定参考 \(\psi\)，必须有
\(\Gamma_L\sim A_\psi L^{3-\Delta_\sigma}\)，其中
\(A_\psi>0\) 是常数。B7.8 把这个问题转给真实调和网格参考，转移误差可以在对数尺度上求和；但没有证明保留参考的对数弹性趋于常数，更没有控制其累计偏离。一个可用的充分输入仍是某个固定 \(p\) 下
\(\int^\infty|d\log\Gamma_L/d\log L-p|\,d\log L<\infty\)，或能直接支付相同振幅选择的更弱有符号收敛机制。本批没有把该充分条件列为已证。

**跨尺度一致性。** B7.4、B7.5 与点源复合关系是相同原样本上改变观察网格的精确结构。RE 的物理路径比较另外保留真正的源变化、\(\Gamma_L\) 比和磁倾斜边缘。两者不能互相替代；小的观察误差不会自动给出物理膨胀方向的收缩。

**全序列与非高斯。** 已选择的完整裸根密度是确定性、按体积计的对象。原场还需联合协方差与全部有限探针的选择，以及至少一个宏观非 Gaussian 观测。微观非线性、有限源严格累积量和磁源信息正底都不足以完成后者。B7.19 的衰减下界没有排除 Gaussian 子列。原相互作用网格信息不能由小自由块恢复，因而继续研究必须保留这部分相关法则。

下一批优先沿两个相互联系的缺项推进：真实保留磁实验的物理尺度有符号响应能否产生可积漂移或确定性选择；裸根在 \(\lambda\asymp\Gamma_L^2\) 移动尾是否存在同时约束归一化振幅和四阶缺陷的新比较。固定间距的局部非线性叠加、未付条件的 Loewner 正性，以及仅从固定磁强热力学极限进入临界窗口的路线不再重复投入。

## 7. 证明、来源、复核与失败记录

本批源提交固定为
`3b9e1c32f0f16780ef15d6362e03fcaba241851e`，对应 Git 树
`1a95d13f176e68b42e29f5660b0551a36da7642e`；其完整非截断树有 8,865 个条目。相对上批发布回执有 227 个非树路径改变；本 unit 和根规则文件没有改变。其他 unit 始终只读且地位平等。四份同伴稿仅作各自前 115 行的范围接收，没有采用其中未经本批完整审核的定理，也没有把复制的审阅包增加为独立数学证据。

作者与完整非作者复核分工如下；相关前件的共同作者角色在各评审中另外披露。

| 对象 | 新证明作者／贡献者 | 完整非作者复核 | 不增加独立票的部分 |
| --- | --- | --- | --- |
| HG | interface07、root | [magnetic07](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-harmonic-grid-response-batch-07.md) | root 对共同构造的重算；HG 作者的自查 |
| RE | retained07、root | [interface07](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-retained-magnetic-experiment-batch-07.md) | root 的线性统计量贡献与 retained07 重算；HG 应用须依赖另行完成的 HG 评审 |
| MR | magnetic07、root | [retained07](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-magnetic-root-measure-batch-07.md) | root 的测度变换及反演贡献与 magnetic07 重算 |
| SP | interface07 | [root](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-sparse-point-reconstruction-batch-07.md) | root 是 HG 前件共同作者；本次非作者票只针对新边流、立方谱、上下界与实尺度渐近 |
| FB | retained07 | [root](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-free-block-testing-batch-07.md) | root 是 RE／FW 前件共同贡献者；本次非作者票只针对新的双符号测试与任意核障碍 |

正式版本、角色、实际阅读范围及最终结论以
[第七批来源账本](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/input/batch-07-source-ledger.json)、各完整评审和
[尝试与来源接收记录](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/batch-07-attempts-and-source-intake.md) 为准。
[共同作者检查](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/coauthor-check-batch-07.md) 与
[聚合报告范围审阅](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-batch-07-report.md) 分别保存；两者都不等于再次独立证明每个底层命题。

新用到的经典定理按原文核对了对象与假设：FILS 的有限偶环面 Gaussian domination、ADS 的原临界状态唯一性／自由态边界范围、DSS 的任意实场逐项协方差界，以及 Newman 的 Lee--Yang 分解。目标仅是所用定理及相应证明段，不声称重新证明全部经典论文。Beta 与 Abel 常数既按适用范围核查，也在正文用正积分重新计算。具体阅读者、正文位置、失败请求及未采用片段都单列记录。

本批全部新增数学结论依靠解析证明与正式非作者复核。**新数学程序执行为零，旧 checker 重跑为零。** 文件哈希、行数、相对链接、提交树与不可变内容的检查属于发布元数据核对，不计为数学证据。

保留的失败包括：整簇质量不能无条件替换为与网格面接触的质量；均值统计量有限尺度并非精确充分；真实熵差的小量不能直接求导；独立自由块即使允许任意未知符号后处理也无法修复原磁实验；裸根固定尾控制不足以进入移动临界根窗。HG28 的实际差值引用、HG33 的对数比与两端条件、RE 记录空间的标准 Borel 条件、MR19 的排版勘误，以及 MR24 后用紧化 resolvent 支付中心根测度可测性的补充，分别保留修订记录，没有用旧哈希代表修订后证明。

最终提交与逐文件回读另由发布回执记录；本报告的数学判断不依赖随后生成的提交哈希。完整原题的固定纯幂、宏观非高斯锚点、场律全序列选择及共形协变仍待新的原模型估计。
