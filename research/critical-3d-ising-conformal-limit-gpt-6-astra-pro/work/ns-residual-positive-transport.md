# P20 残图正输运：一个有费用的覆盖界及其方法限制

2026-10-08。Ising 3.3.1。协作研究草稿；作者 `p20_residual_geometry`。本稿只作为 P20 的短证明／路线复核输入，不提议单独发布另一个有限拓扑反例。没有修改任何 peer unit。原始 O1–O5 均开放。

结论是一个原始 NS 法律下的定量几何必要条件，以及对一种 diffuse positive transport 的明确方法限制。它们没有证明所需的正原始 active-pool mean。根代理在并行推导中独立得到同一个 surviving-path 的 `t^(8r)` 比较，故不能将根代理对该式称为完全未参与作者的审稿。

## 1. 有限图正输运

先固定任意有限自由、零场、铁磁 Ising 图 `H`，记其协方差为 `G_H`，`V_H(f)=f^T G_H f`。取不交端口 `D_-,D_+`，非负有限 sources `f,g`。不要求这两个端口在图中分离 `f,g` 的支撑。

对每个 `x` 取 `D_-` 上的非负行测度 `pi_x`，对每个 `y` 取 `D_+` 上的非负行测度 `rho_y`。暂不要求行质量为一。写

\[
 m_-(x)=\sum_z\pi_x(z),\qquad
 q_-(x)=\sum_z\pi_x(z)G_H(x,z)^2,
\]

并对正侧类似定义 `m_+,q_+`。定义实际端口正系数

\[
 a_z=\sum_x f_x\pi_x(z)G_H(x,z),\qquad
 b_u=\sum_y g_y\rho_y(u)G_H(y,u).
 \tag{RG1}
\]

连续两次 GKS 给

\[
 G_H(x,z)G_H(z,u)G_H(u,y)\le G_H(x,y),
\qquad
 G_H(z,u)\ge G_H(z,x)G_H(x,y)G_H(y,u).
 \tag{RG2}
\]

因此逐项加总得到

\[
 V_H(a)\le V_H(fm_-),\quad V_H(b)\le V_H(gm_+),\quad
 C_H(a,b)\ge C_H(fq_-,gq_+).
 \tag{RG3}
\]

只要右端 sources 非零，便有

\[
 r_+(H;D_-,D_+)
 \ge
 \frac{C_H(fq_-,gq_+)^2}
 {V_H(fm_-)V_H(gm_+)}.
 \tag{RG4}
\]

零端口／零行／零 source 情形按零下界处理。整个证明只用正系数与实际 `G_H`；没有使用 covariance inverse 的符号、线性 Markov 性或非线性条件期望的代换。

若各行质量至多一，RG1 是范数不增加的正输运。特别，假设每个 `x in supp(f)` 可通过长度至多 `r` 的实际 `H` 路径到达 `D_-`，正侧同样成立，并且每条存活边有 `tanh J_e>=t>0`。先确定性选择一个可达端口，取 `pi_x`、`rho_y` 为相应单点概率。路径 GKS 给 `G_H(x,z)>=t^r`，所以 `q_±>=t^(2r)`，RG4 给

\[
 \boxed{
 r_+(H;D_-,D_+)
 \ge t^{8r}\frac{C_H(f,g)^2}{V_H(f)V_H(g)}.
 }
 \tag{RG5}
\]

这里 `q_-`、`q_+` 各保留 `t^(2r)`，所以 RG3 中的跨协方差保留 `t^(4r)`，再平方成为 `t^(8r)`。行质量为一时，RG3 的两个方差控制本身不再损失任何 `t` 因子。没有声称该常数对 Ising 的所有几何最优。

## 2. 原始 NS 的覆盖量及原始预算

回到 P19 AB 的同一原始两对源实验，uniform `t=tanh beta`、`p=t^2`，完整 source `w>=0` 非零，`V=V_G(w)`，`delta=-kappa_4(M_w)/(2V^2)`。`Q_w` 是 parity stopping record `alpha` 的边缘法；`H_alpha=G\F_alpha` 是实际残图。仍保留所有顶点和原始 source normalizer。

在 `Far={d_alpha>=3}` 上取 AB7 的 `D_±(alpha)`；在其补事件不定义虚构的两个 cores。令 `U_-,U_+` 为两个确定有限窗口，`r>=0` 为实验前固定的整数，设

\[
 B_\pm^r(\alpha)
 =U_\pm\cap\{x:\operatorname{dist}_{H_\alpha}(x,D_\pm)\le r\},
 \qquad f_\alpha=w\mathbf1_{B_-^r},\quad g_\alpha=w\mathbf1_{B_+^r}.
 \tag{RG6}
\]

距离是实际存活边的图距离；空集合距离为无穷。把下面的整个 integrand 在 `Far^c` 上设零：

\[
 X_H(\alpha)=\mathbf1_{\mathrm{Far}}\frac{C_{H_\alpha}(f_\alpha,g_\alpha)}V,
 \quad
 X_G(\alpha)=\mathbf1_{\mathrm{Far}}\frac{C_G(f_\alpha,g_\alpha)}V,
 \quad K_r=E_{Q_w}X_G.
 \tag{RG7}
\]

两者属于 `[0,1]`。注意 `K_r` 使用原始确定协方差 `G`，其余随机性仅来自原始记录的端口与实际图距离；它不含残图 covariance retention 的待证因子。

由于 `f_alpha,g_alpha<=w` 且 `G-G_H` 逐条目非负，即使 probes 随记录变化，逐记录仍有

\[
 0\le X_G-X_H\le1-V_{H_\alpha}(w)/V.
 \tag{RG8}
\]

RC4 的原始预算于是支付全部 loss：`E(X_G-X_H)<=2 delta-s_2`，其中 `s_2` 是 RC1 的原始单 augmented 删除损失平方平均。这里只使用其已经证明的值和范围，不改变 NS law。

另一方面，RG5 与 `V_H(f_alpha),V_H(g_alpha)<=V` 给
`R_alpha>=t^(8r) X_H(alpha)^2`。代入 AB13，并记 `q_near=Q_w(d_alpha<=2)`，得到

\[
 \delta-p^2q_{\rm near}
 \ge\frac{p^2t^{8r}}2E_{Q_w}X_H^2.
 \tag{RG9}
\]

左端因此非负。Cauchy–Schwarz 及 RG8 给有明确联合事件成本的结论

\[
 \boxed{
 K_r\le 2\delta-s_2+
 \frac{t^{-4r}}p\sqrt{2(\delta-p^2q_{\rm near})}
 \le 2\delta-\delta^2+\frac{t^{-4r}}p\sqrt{2\delta}.
 }
 \tag{RG10}
\]

这里没有 `L^4 delta` 的 sparse-witness 放大，因为两边待输运的真实 probes 始终由同一个 `w` 支配。代价转移到了 surviving-path 的 `t^(8r)` 和两侧实际覆盖量，而非被删除。

进一步舍去非负 near 项，可得

\[
 \delta\ge\frac{p^2t^{8r}}2(K_r-2\delta+s_2)_+^2,
 \qquad
 \boxed{\delta\ge\frac{p^2t^{8r}}8K_r^2.}
 \tag{RG11}
\]

后一粗界的直接验证：若 `delta<K_r/4`，则 `K_r-2delta>K_r/2`；否则使用 `0<=K_r<=1` 及 `p^2t^(8r)<=1`。它不是对 `K_r` 正性的证明。

## 3. 临界窗口的具体含义与极限顺序

取 P18 的同一窗口 `U_-=L[-2/5,2/5]^3`、`U_+=3Le_2+U_-`，同一个完整 Gaussian `w_L`，及同一个 regular `R=8L` 集合。设
`b_±=inf_{u in U_±/L} exp(-|u|^2/2)>0`，
`theta_±^r=|B_±^r|/L^3`。

NC3 的窗口相关下界 `G(x-y)>=a_* chi_R/(8^3 L^3)` 和 RC15b 的 `V_L<=p_W^2 L^3 chi_R` 给

\[
 K_r\ge c_{\rm win}
 E_{Q_{w_L}}[\mathbf1_{\mathrm{Far}}\theta_-^r\theta_+^r],
 \qquad c_{\rm win}=\frac{b_-b_+a_*}{8^3p_W^2}>0.
 \tag{RG12}
\]

因此 RG10 对实际 residual-neighborhood 的联合体积分数给一个显式上界。若同一尺度类内 `delta_L->0`，则对固定 `r`，该联合均值趋零；对确定的 `r_L` 只要
`t^(-4r_L) sqrt(delta_L)->0`，结论也成立。例如当 `0<delta_L<1` 时，任取固定 `epsilon>0` 并限制
`r_L <= (1/(8|log t|)-epsilon) log(1/delta_L)`，即可。没有将这些 regular scales 与任意预先指定子列默认为相交。

有限图到原始临界无限图：先固定真实 `L`、两个有限窗口与有限整数 `r`。对固定有限 stopping record，`F,A,D` 有限；RG6 的有界长度路径只读取一个有限邻域，所以在充分大的外盒中几何事件最终稳定。相同固定删边图上的有限自旋 covariance 通过局部正有界 density 收敛。`X_H,X_G` 有统一 `[0,1]` 界，故沿 NS/P17 已采用的 fixed-source complete-record total variation，通过有限记录截断取极限。最后在同一固定 `L` 恢复完整 Gaussian；source law 的 TV 界及 `l1` 尾控制原始 `V`。之后才允许 `L` 或 `r_L` 增长。没有宣称 growing-source localization 的一致率，也没有使用阈值 `R>=epsilon` 的未经证明连续性。

## 4. 实质限制：扩散权重不能免费消除容量费用

RG10 给一个真实必要条件，但目前没有给正 `K_r`。临界核心可能具有非平凡容量且微观体积分数仍趋零；因此固定 `r` 的联合覆盖消失可以与正 Binder 同时发生。若覆盖固定宏观块所需的 `r` 与 `L` 同阶，RG11 的 `t^(8r)` 指数费用使所得下界退化。仅有长路径或端点分离不补这个问题。RG12 也未证明两侧覆盖事件在原始法下具有正的联合质量。

RG1 表明可以用 diffuse positive weights 替换最近端口。然而其证明本身不能获得容量放大。精确地，无论行质量大小，都有

\[
 q_-(x)\le m_-(x)\max_{z\in D_-}G_H(x,z)^2,
 \tag{RG13}
\]

正侧同理。若两个匹配的 bulk／port 支撑在原图的 sup 距离均至少 `cL`，原始三维 critical MMS/IR 上界和 GKS 删除单调性给
`max G_H(x,z)^2 <= epsilon_L=(C_IR/(cL))^2`。于是 RG4 **所提供的证书本身**满足

\[
 \frac{C_H(fq_-,gq_+)^2}
 {V_H(fm_-)V_H(gm_+)}
 \le \epsilon_L^4=O(L^{-8}).
 \tag{RG14}
\]

证明只是 `q_±<=epsilon_L m_±`、非负 covariance 与 Cauchy–Schwarz。该式不声称真正的 `r_+` 有此上界。它说明：对这一连续两次 GKS 的正输运证明，增加锚点数或行总质量不能补偿每个锚点的微小相关；相同质量也进入方差费用。要取得有效的 diffuse transport，必须利用超出 RG2 逐项比较的实际两端口 covariance 能量结构。P18 已明确保留的空间容量及同记录残图保留问题仍在。

## 5. 阅读与归属

本次完整读取 own `ns-active-boundary-padding-interface.md`（P19 frozen SHA256 `6b56cdf259e2988d473d0bbc686895bbc18734183407439c5e9dff74f86bc06c`）及 `ns-residual-covariance-budget.md`（P17 `883b9768a4c08c960cd77edca5dceb545d0fbdef7d672ce531c62928366b386f`）。采用前者 AB7、AB11–AB14 和后者 RC4、RC13、RC15b、固定尺度通过。P18 `ns-critical-transversal-obstruction.md` 的 NC1–NC17、NC18–NC25 和 NC32–NC33 已实际阅读；这里只采用 NC1–NC3 的模型／二点输入与 NC3 的确定窗口下界。未将本次这些读取描述成对所有历史 primary proof 的新审计。

路线复核另完整读 own `source-cluster-capacity-and-deletion.md`，以及 peer 3.3.5 `boundary-markov-audit.md` §§1–2.4 的精确部分并浏览其后续继承讨论。前者已有 augmented occupation capacity 与 deleted-operator stability 的并存、能量拓扑限制和 masked-kernel 负控；后者已有完整 `K_{2,3}` 非线性 separator 与隐藏条件信息反例。因而本次重新想到的 `K_{2,3}` 计算被放弃作为新成果，没有新增相同拓扑枚举。对 covariance inverse M-matrix 的外部检索没有取得可在本模型直接采用的新定理，故不将它作为输入。own `current-colored-variance-capture.md` 仅作探索性部分阅读，未把其不同的 colored-FK law 当成 NS law。

本稿的贡献范围限于 RG1–RG14 的正输运、原始预算组合及其定量限制。没有证明正的 `K_r`、正的 `E_original R_alpha`、正的 P18 `B_L`，没有修复普通折叠或其他独立路线的缺口。后续应优先审阅实际 source-adapted confinement 估计，判断它是否能提供此前缺失的概率性几何输入。
