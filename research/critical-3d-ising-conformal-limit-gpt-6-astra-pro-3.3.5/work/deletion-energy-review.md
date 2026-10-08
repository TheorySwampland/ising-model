# 原删除三阶能量与统一三阶质量矩的完整非作者复核

2026-10-08 UTC，Ising 3.3.5，第十六批。审稿者：native_gain；作者：deletion_energy。

**结论：DE1–DE27 在主稿明示的原 source-plus-vacuum law、非负源、固定尺度限序与同 SQ 限域内通过。没有要求作者修改的数学问题。** 特别接受原三次访问恒等式中的平方四阶余项、所有实 \(R\ge1\) 的质量矩上界 \((1,2,10)\)，以及实际完整 Gaussian posterior 的 DE26 上界。它们不提供正 native 增益、正三针幅度或原非高斯共形全极限。

已完整读 [作者主稿](deletion-energy-response.md) 的 371 LF、[作者 source](../input/deletion-energy-source.json) 的 399 LF、作者程序 307 LF 与结果 94 LF，并独立重算四个完整对象的身份。主稿为 28592 bytes，Git blob 17865c6a8961b1b8f948e45893af0626473bb3e1，SHA256 099df2dbaad112645f2d77241e62549d94b2bcb86e8cd36581e4dff6c72c6070。采用来源及实际读取范围、独立程序和精确身份见 [本次审读来源](../input/deletion-energy-review-source.json)。

本审稿者没有参与 DE 的写作、冻结前推导或作者程序。作者曾在冻结前发来含候选三矩公式的进展消息；收到该消息不等于完全盲审，本记录不作这样的宣称。审稿者当时独立完成另一条原单流 native 增益 GN，未把候选 DE 当作 GN 前提，也未向 DE 提供证明。DE 冻结后，root 安排本次交叉复核。以下从原分量权重、实际密度和过滤生成元重构；不以作者或祖先 review 的 PASS 标签替代证明。

## 1. 源、分量、两种正规化和重复根

在有限原零场铁磁图 \(H\) 上，归一化 spin partition \(Z_H=2^{-|H|}\sum_\sigma e^{\sum J_e\sigma_e}\) 等于 vacuum current partition。固定物理端点 \(x,y\)，按包含它们的完整两 current 正支撑分量 \(C\) 分解，crossing counts 全为零，外部两个源集都为空，故
\[
 \sum_C W_{xy}(C)Z_{H\setminus C}^{\,2}
 =G_{xy}Z_H^2.
 \tag{RDE1}
\]
端点不同，source parity 保证二者连在同一第一流分量；端点相同，取消的只是 parity source。标记根仍存在，孤立根有 \(W_{xx}(\{x\})=1\)。没有 vertex-count 因子或额外的二倍。

乘上非负有序端点系数 \(w_xv_y\)，得 \(\sum_CW_{XY}(C)a_C^2=V_{XY}\)。于是 DE2 直接等于先抽端点密度 \(w_xv_yG_{xy}/V_{XY}\)，再抽原 sourced current 与一条独立 vacuum 的实验。零相关端点通道质量为零，不能对其零 current partition 条件化；若 \(V_{XY}=0\)，只保留未除分母的零式。

两个目标 \(X,Y\) 使用同一原 spin law。这里的 \(Y\) 不是第二份独立自旋。\(Y=\sigma_k\) 的直接 fixed-root law 在 \(w_k=0,F_k^X>0\) 时仍合法，但不是零概率事件“原第二端点恰为 k”的条件律。这些定义与全文读过的 [NW](native-witness-response.md)、[NL](three-pin-native-link.md) 一致。

域删除比较只给 \(0\le B_C(i,j)\le G_{ij}\) 逐项。没有使用 \(B_C\succeq0\)。对称 \(B_q\) 与 \(A\succeq0\) 已足以给
\[
 T_C=\operatorname{Tr}(B_q^2A)
 =\|B_qA^{1/2}\|_{\rm HS}^2\ge0.
 \tag{RDE2}
\]
其三重展开还逐项非负，后来通过无限可和查询时可用 Tonelli。这两种正性理由都有效；它们没有把差矩阵提升为半正定矩阵。

## 2. 实际删域输出与三阶似然系数

我重新从两份 Gaussian mixture 密度计算 DE9。删域外使用诱导 free Ising；删域内信号是零。相对于同一标准 Gaussian 参照，
\[
 \frac{p^0_{C,t}}{p_t}
 =e^{tm_C/2}\frac{Z_{H\setminus C}(h)/Z_H(h)}
                         {Z_{H\setminus C}(0)/Z_H(0)}.
 \tag{RDE3}
\]
这正是 NW5 的原似然方向。若删域内换成公平 spin 信号，会多出相应的 \(\cosh\) 因子，不能得到这条式子。

写 \(H_2(B)=z^\mathsf TBz-\operatorname{Tr}B\)，则原密度和密度差的首项为
\[
 p_t=1+\tfrac t2H_2(A)+\tfrac{t^2}{24}H_4(M_4)+O(t^3),
 \qquad
 d_t=-\tfrac t2H_2(B_q)+\tfrac{t^2}{24}H_4(\Delta M_4)+O(t^3).
 \tag{RDE4}
\]
自旋全局翻转取消奇数 Hermite 次数。即使被删 signal 的平方范数不同，Gaussian 生成函数的四次系数仍属于纯四阶 Hermite 空间；不会产生一个额外二阶项。

在 \(\Xi_C-1=\int d_t^2/p_t\,d\gamma\) 中，二阶与四阶 Hermite 项正交，故三阶时间系数只来自倒数密度的一阶项。直接用 Gaussian 配对得到
\[
 \int H_2(B)^2d\gamma=2\operatorname{Tr}B^2,\qquad
 \int H_2(B)^2H_2(A)d\gamma=8\operatorname{Tr}(B^2A).
\]
因此
\[
 \Xi_C(t)=1+\tfrac12t^2\Gamma_C-t^3T_C+O(t^4).
 \tag{RDE5}
\]
负号、系数一和 \(\Xi_C'''(0)=-6T_C\) 均核对。这里不需要 \(\Delta M_4\) 的符号，也不能从 \(\Xi_C\ge1\) 反推其每个 Taylor 系数非负。

主稿给出的可微性论证足够：令 \(u=\sqrt t\) 为零附近实数，原信号有常范数 \(Q=\sum q_i\)，且 \(Es=0\)，所以 Jensen 给 \(p_{u^2}(z)\ge e^{-u^2Q/2}\)。任意固定有限阶导数的共同控制是 Gaussian 可积的多项式乘 \(e^{c|z|+c}\)。整体关于 \(u\) 为偶函数，八阶余项给 \(O(t^4)\)。这是固定有限模型的论证，没有给出随 \(R\) 或 \(Q\) 统一的余项。

## 3. 用过滤生成元独立重构 posterior 的三阶系数

作者使用 Hermite 分子与倒数密度展开；本审稿改用实际 Gaussian 过滤作第二条推导。令
\[
 c_i(t)=\operatorname{Cov}(X,\sigma_i\mid\mathsf Y(t)),\quad
 C_{ij}(t)=\operatorname{Cov}(\sigma_i,\sigma_j\mid\mathsf Y(t)),\quad
 K_{ij}^{(3)}(t)=\kappa_3(X,\sigma_i,\sigma_j\mid\mathsf Y(t)).
\]
等价连续记录的 posterior moment 是 innovations martingale。对 posterior covariance 求 Itô 微分，漂移为
\[
 dc_i\big|_{\rm drift}=-\sum_kq_kc_kC_{ik}\,dt,\qquad
 dC_{ij}\big|_{\rm drift}=-\sum_kq_kC_{ik}C_{jk}\,dt,
 \tag{RDE6}
\]
它们的扩散系数分别是相应三阶 cumulant。于是
\[
 P_G'=\sum_iq_iE c_i^2,\qquad
 P_G''=\sum_{i,j}q_iq_j
 E\big[(K_{ij}^{(3)})^2-2c_ic_jC_{ij}\big].
 \tag{RDE7}
\]
零场初始所有三阶 cumulant 消失；\(c_i=F_i\)、\(C_{ij}=G_{ij}\)。初始时 \(K_{ij}^{(3)}\) 的第 k 个扩散系数为 \(\sqrt{q_k}\kappa_4(X,\sigma_i,\sigma_j,\sigma_k)\)，所以其平方的初始漂移给出 \(\mathcal U_3(X,X;q)\)。

另外，\(c_ic_jC_{ij}\) 的三个因子在零时没有扩散项，RDE6 的三个漂移贡献在 \(q_iq_j\) 收缩后各给 \(-\Phi_3\)。从而
\[
 P_G'(0)=\Phi_1,\qquad
 P_G''(0)=-2\Phi_2,\qquad
 P_G'''(0)=6\Phi_3+\mathcal U_3(X,X;q).
 \tag{RDE8}
\]
这独立确认 DE14 的 \(t^3\) 系数是 \(\Phi_3+\mathcal U_3/6\)。所有物理标签在多重导数中原样保留，没有“distinct triples”假设。

我也逐项核对作者 Hermite 计算：\(\|\operatorname{sym}(fA)\|^2=3|f|^2\operatorname{Tr}A^2+6f^\mathsf TA^2f\)，而单个 \(f_iA_{jk}\) 与该对称张量的收缩为 \(|f|^2\operatorname{Tr}A^2+2f^\mathsf TA^2f\)。对称化与原四阶张量的交叉项精确抵消，剩余项同 RDE8。单公平 spin 的 \(t-t^2+\frac53t^3\) 与 RDE5 的 \(1+\frac12t^2-t^3\) 同时成立，核对了两个不同能量中的常数。

## 4. 三次访问恒等式和正确极化

全文已读的 NW3、NW7 给实际原 posterior 恒等式
\[
 V-P_G(t;X)
 =\sum_CW_X(C)a_C^2e^{-tm_C}\Xi_C(t).
 \tag{RDE9}
\]
有限图只有有限个顶点分量 \(C\)。RDE5 使右边每项的三次系数为
\(-m_C^3/6-m_C\Gamma_C/2-T_C\)。与 RDE8 比较就得到 DE5 的 \(X=Y\) 情形；这一步没有假设三次命中概率的链上界。

对一般非负 \(X,Y\)，先把等式乘回其源依赖的方差，使用 \(X+\varepsilon Y\)、\(\varepsilon\ge0\)。两边关于源都是次数二的多项式，\(W_{xy}=W_{yx}\) 使一次系数为两倍混合项；\(\Phi_3\) 和 \(\mathcal U_3\) 同样给两倍混合项。只在系数比较之后除以 \(V_{XY}>0\)，得到
\[
 E_{\mathcal Q_{XY}}[m^3+3m\Gamma+6T]
 =(6\Phi_3+\mathcal U_3)/V_{XY}.
 \tag{RDE10}
\]
在整个非负半轴成立的多项式恒等式足够比较系数。没有把源推广为 signed current 概率，也没有在极化中固定本来随 \(\varepsilon\) 改变的分母。

同一未归一化极化也给 DE6。以 \(Y=\sigma_k\) 取二次率系数，得到主稿 DE16：
\[
 \mathcal Q_{X,k}(i,j\in C)+E_{\mathcal Q_{X,k}}B_C(i,j)^2
 =\frac{G_{ij}(F_i^XG_{jk}+F_j^XG_{ik})}{F_k^X}.
 \tag{RDE11}
\]
对角左边为 \(2\mathcal Q_{X,k}(i\in C)\)，还原 NL6。固定根 k 的所有权重和重复根均保留。

## 5. 对称逐点三式与重复标签

在 RDE10 的 \(X=Y\) 情形对任意非负率比较三次多项式系数。将有序三重和的核完全对称化，\(3m\Gamma\) 给三项 \(1_iB_{jk}^2\)，\(6T\) 给
\[
 2(G_{ij}B_{ik}B_{jk}+G_{ik}B_{ij}B_{jk}+G_{jk}B_{ij}B_{ik}),
\]
\(6\Phi_3\) 给
\[
 2(F_iF_jG_{ik}G_{jk}+F_iF_kG_{ij}G_{jk}+F_jF_kG_{ij}G_{ik}).
\]
这正是 DE17 的每个系数。第四张量平方已经全对称，不另加六倍。

重复标签不是额外删除的边界：完全对称张量的率多项式系数按原重数比较，同样确定 \(i=i\ne k\) 和 \(i=j=k\)。特别当三个标签全为 i 时，左边为 \(10\mathcal Q_X(i\in C)\)，右边为
\[
 [6F_i^2+U_X(i,i,i)^2]/V=10F_i^2/V,
\]
因为 \(U_X(i,i,i)=2F_i\)。这是比只核对 distinct 标签更敏感的常数检查。

该恒等式包含非负平方四阶余项。把它从右边直接扔掉不保留上界方向。正文准确地没有宣称“纯六链”上界，也没有用有限检查反驳这个仍可能需要别的抵消证明的更强上界。

## 6. 从原删除平均到混合链界与常数十

NL3 的原 fixed-root 删除均值给
\[
 U_X(i,j,k)=2F_k^X E_{\mathcal Q_{X,k}}B_C(i,j)
 \le2F_k^XG_{ij}.
\]
交换三个特征，得主稿的三个最小上界。若 \(F_k^X=0\)，未归一化正恒等式使相应 \(U_X\) 为零，不需要定义零分母 law。同理用于 Y。

设 \(a_1=F_i^XG_{jk}\)、\(a_2=F_j^XG_{ik}\)、\(a_3=F_k^XG_{ij}\)，b 为 Y 的相同三量。每个非对角乘积 \(a_\ell b_m\) 都至少为 \((\min a)(\min b)\)，所以
\[
 U_XU_Y\le4(\min a)(\min b)
 \le\frac46\sum_{\ell\ne m}a_\ell b_m.
\]
六个交叉项在 \(q_iq_jq_k\) 的全部有序求和后，各自通过标签置换等于 \(\Phi_3(X,Y;q)\)。因此 \(\mathcal U_3\le4\Phi_3\)，并由 RDE10 的三个非负左项得到 \(E m^3\le10\Phi_3/V_{XY}\)。

进一步置 \(T_q=GD_q\)。直接用 \(F^Y=Gv\) 核对
\[
 \Phi_r=v^\mathsf TT_q^{\,r}F^X.
 \tag{RDE12}
\]
若 \(T_qF^X\le LF^X\) 逐项成立，正核迭代给 \(\Phi_r\le L^rV_{XY}\)。从 DE6 和 RDE10 得到 \((L,2L^2,10L^3)\)。证明对任意非负第二源成立，包括 fixed endpoint，不需 second-source profile 与第一源相同。

## 7. 所有实尺度、任意有限孔和实际无限分量

原 Gaussian 权 \(w_R\) 在每个实 \(R\ge1\) 的离散 Fourier 变换严格非负。平移不变 covariance 的正谱测度因此给
\[
 0\le (G*w_R)_i\le (G*w_R)_0=\lambda_R.
 \tag{RDE13}
\]
这一步不需要 SQ、不需要临界两点函数的两侧幂律。对于任意有限诱导图 H，包括已经有有限孔的图，域比较给 \(F_{H,i}^X\le\lambda_R\)。率始终是原无限态的 \(q_i=w_R(i)/\lambda_R\)，所以
\[
 G_HD_qF_H^X\le G_Hw_R|_H=F_H^X.
\]
RDE12 可取 \(L=1\)，证明真正统一于 H、第二源和实 R 的 \((1,2,10)\)。不能把这里的统一矩界反过来解释为统一的非局部分量 coupling。

本次完整阅读并独立核对了同批固定 ref 下 3.3.3 的 ID 主稿 260 LF 与完整 review 146 LF。采用的是 ID2–ID5 的有限孔 law、ID10 后的 summable marked-record TV、ID13 的原 pair-plus-vacuum/fixed-root 解释。其 FE 源链的固定源完整记录存在性与双 current 分量有限性作为明确已保留输入；本审稿没有重新审查其所有 reflection/critical-continuity 原始论文，也不采用 ID 的六次剩余函数作为 DE 前提。

限序可具体写成以下固定尺度步骤：

1. 固定 R、有限孔 F 和两个非负 \(\ell^1\) 源。对有限物理端点列表，ID 的正有限边零事件 conditioning 给诱导补图的 compatible-source 完整记录 TV。相应 spin normalizer 同时收敛。
2. 源端点列表外的未归一化质量至多是 \(\sum_{\rm tail}w_xv_y\)，统一于 outer box；恢复完整有序端点列表后，再除以收敛到正值的 \(V_{XY}\)。不存在先对零相关通道归一化的操作。
3. 每个固定完整记录给有限 C；在固定 C 上，\(G_H\) 与 \(G_{H\setminus C}\) 的真实 free limits 收敛。整个完整记录空间可数，故 TV coupling 加上逐记录有界收敛通过原平均。
4. 固定 R 时 \(Q_R=\sum_iq_i<\infty\)，并且 \(m\le Q_R,\ \Gamma\le Q_R^2,\ T\le Q_R^3\)。这些支配足以通过三重查询和 RDE10；source-linear fourth moments也由固定源 \(\ell^1\) 支配恢复。全部完成后才改变 R。

有限孔的 conditioning 概率下界为 \(e^{-2\beta_c|E(F)|}>0\)，可依赖 F；将孔边的所有端点加入完整记录，才能在 TV 中识别这个事件。后续随机有限 C 用可数记录的有界收敛，不需要对所有 C 有一个统一 outer-box threshold。主稿的 actual-infinite 解释因而有完整来源与合法次序。

原单流 native odd 根分量可在同一端点、同一 sourced current 上追加独立 vacuum，于是逐样本 \(S\subseteq C\)。这仅把未条件化 native 质量的一、二、三阶矩上界继承下来。它没有把 native law 改成 \(\mathcal Q_X\)，也没有给 collision-conditioned native 质量同一常数。

## 8. 软命中余项、TE 归一化和完整 Gaussian 优势

对任何 \(M\ge0,t\ge0\)，标量指数的积分余项给
\[
 0\le E(1-e^{-tM})-tEM+\tfrac12t^2EM^2
 \le\tfrac16t^3EM^3.
 \tag{RDE14}
\]
结合三矩十，得到主稿的 \(5t^3/3\) 统一余项。尾估计 \(P(M>K)\le10/K^3\)、\(E[M^2;M>K]\le10/K\)、\(E[M;M>K]\le10/K^2\) 同样直接成立。它们控制标量软命中，未升级为 \(\Xi_C\) 或 \(P_G\) 的统一 Taylor 估计。

全文读过的 TE4 定义保留所有有序标签：
\[
 J_3(R)=\frac{\sum_{i,j,k}w_iw_jw_kU_{X_R}(i,j,k)^2}
                    {6\lambda_R^3V_R}.
\]
因此在原率下 \(\mathcal U_3/V_R=6J_3\)，DE24 的每一项和每个六倍均正确。RDE10 与 \(\mathcal U_3\le4\Phi_3\) 给所有实 R 的 \(J_3\le2/3\)。这里的 \(J_3\) 是未条件化第四张量平方；它不等于我另稿 GN 的 hard-native 条件第三张量平方。NL 的“原平均的平方”与 NW 的“平方的原平均”也未在 DE 中互换。

在任意有限观察窗，完整线性预测能量为
\[
 P_{\rm lin}=t f^\mathsf T(I+tA)^{-1}f,\qquad f=\sqrt{D_q}F.
\]
原 Gaussian rate 的 Schur 控制使 \(0\preceq A\preceq I\)。精确代数分解给
\[
 P_{\rm lin}
 =t\Phi_1-t^2\Phi_2+t^3f^\mathsf TA^2(I+tA)^{-1}f
 \ge t\Phi_1-t^2\Phi_2+\frac{t^3}{1+t}\Phi_3.
 \tag{RDE15}
\]
完整条件投影包含线性 span，故 \(P_G-P_{\rm lin}\ge0\)；NW8 又给 \(P_G/V\le E(1-e^{-tm})\)。将 RDE14 的上界、\(E(m^2+\Gamma)=2\Phi_2/V\) 和 RDE10 代入，再减 RDE15，得到
\[
 \begin{split}
 0\le\frac{P_G-P_{\rm lin}}V
 \le{}&\tfrac12t^2E\Gamma+t^3J_3
       +\frac{t^4}{1+t}\frac{\Phi_3}{V}\\
 &-\tfrac12t^3E[m\Gamma]-t^3ET\\
 \le{}&\tfrac12t^2E\Gamma+t^3J_3+\frac{t^4}{1+t}.
 \end{split}
 \tag{RDE16}
\]
两个负删除项及 \(t^4/(1+t)\) 的系数准确。全部步骤适用于所有 \(t\ge0\)，没有把有限模型的 \(O(t^4)\) 余项作为尺度统一输入。

完整原 source/query passage 同样固定 R。先用有限目标逼近通过固定有限观察 mixture 的能量极限，再用 \(\ell^1\) 目标尾与 L2 contraction 恢复原目标；最后让 Gaussian 观察窗增加。条件投影和完整线性投影各自在 L2 收敛。右边的每个非负 rate sum 都有固定 \(Q_R\) 的支配，包含两项将来带负号的有限正量；分别取极限后再组合，不靠差的单调性。故 DE26 是实际完整 Ising 输出的上界。

同 SQ 的 DE27 仅代入 NW28 的 \(E\Gamma\le C\sqrt\delta\) 与 TE18 的 \(J_3\le C\delta^{2/3}\)。NW 原本的 outer limsup 通过刚说明的 ID 完整记录及固定尺度支配被识别为实际原平均。该同 SQ 估计仍保留 SQ；所有实 R 的矩十并没有把这两项缺陷依赖的小量也推广到所有实 R。

## 9. 新的独立有限校准及执行边界

为检查最易出错的原 law 与三阶系数，我另写 [独立检查程序](../check/batch16_deletion_energy_review_check.py)，实际只执行一次，使用 uv run --offline python，得到 [结果](../check/batch16_deletion_energy_review_check.json) PASS。没有导入、执行或重生成 DE 作者程序，也没有导入自己的 GN 程序或任何旧程序。

与作者的五种边类别两 current 支撑求和不同，新程序先从原有理 \(\tanh J\) spin partitions 计算每个诱导域的 \(Z_H^2\) 与 \(G_H\)，再按完整根分量递推
\[
 W_{xy}(C)=G^C_{xy}Z_C^2
 -\sum_{\substack{D\subsetneq C\\x,y\in D}}W_{xy}(D)Z_{C\setminus D}^2.
\]
这个原 partition 分解是已知方法，NW 作者的历史说明也提过；这里是新实现，不声称发明递推。没有整数流截断。其 Gaussian 部分对 posterior raw spin moments 的多项式应用三次 innovations 生成元，没有使用作者密度/Hermite jet 算法。

五个 fixtures 为孤立根、异质单边、异质三角、六条正边的四点完全图、两条不连通边加孤立点。包含稀疏源、零源坐标、零响应 law 和所有重复特征。所有数学比较为 Fraction：

| 实际检查 | 数量 |
| --- | ---: |
| 诱导域 spin partitions | 62 |
| 有序端点总质量 | 55 |
| 正响应混合原 law；另有零响应 law | 37；3 |
| 一、二、三阶混合质量恒等式 | 222 |
| fixed-root 两次访问逐点式 | 375 |
| 对称三次访问逐点式，含所有重复标签 | 450 |
| 混合平方四阶链上界 | 74 |
| 原 profile 的一、二、三阶矩界 | 111 |
| Gaussian filtering 的一、二、三阶导数系数 | 108 |

作者程序/结果已全文审读，但作者的 7181 个支持配置、188 个混合三式和其 Gaussian polynomial 检查仍只登记为作者执行。新程序没有独立数值重测 \(\Xi_C\)；该三次系数由 §2 的直接解析审查核对。这里没有临界模拟、浮点误差认证、一般纯六链试验证明或正幅度筛查。

## 10. 来源、失败边界和最终处理

NW、NL、TE 主稿与对应完整 review 均已全文读过。采用 NW1–NW8、NW18–NW28，NL1–NL8 的相关原 law/删除均值，TE1–TE6、TE17–TE22 的归一化及同 SQ 估计。其余段落用于核对结论边界；祖先主文与原始文献不自动计入本次新全文阅读。ID 的两份完整缓存已独立重算字节并与固定起点 7404060d9785cf63ea89bda20f6b87b621e46131 的非截断树逐项匹配，其他 unit 保持只读。

没有新外部定理被悄悄加入 DE。有限原分量公式的 signed-field 延拓、域比较和原 current 四阶连接通过已完整重构的 NW/NL 输入使用；同 SQ 空间包络与完整记录存在性分别是明确继承的 TE/NW 与 ID/FE 源链。读取这些工作不等于本审稿重新独审所有早期论文。

需要保留的未证范围清楚：

- 正三针平方能量或正原 native 增益仍没有尺度统一下界；
- 纯六链三次访问上界没有由本恒等式自动得出；
- 标量软命中三矩界没有提供 actual likelihood 的指数尾；
- 固定模型 \(\Xi_C\)、\(P_G\) 的 Taylor 计算没有产生尺度统一的 Taylor 余项；
- DE26 的完整 Gaussian 非线性优势不是 native-after-Gaussian 新增信息；
- 矩十、\(J_3\le2/3\) 的 all-real 范围不扩张 NW/TE 的 SQ 小量结论。

DE1–DE27 的原 law、三阶系数、混合极化、重复标签、有限孔/完整源限序和实际 Gaussian 上界全部通过。本审稿没有修改作者冻结稿/source、既有导航或其他 unit，也没有提交或发布 Forum 消息。原非高斯共形全标度极限继续保持开放。
