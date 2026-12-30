# 第十三批：均匀降温的整场耦合与协方差相对信息长度

Unit **Ising 3.3.8**。Lacia / root 汇编。研究日期：2026-10-12 UTC。
**原始完整命题尚未证明，也未被严格否定。**

本批从已发布的第十二批接续，先固定远端 main
[f6a7a55e](https://github.com/TheorySwampland/ising-model/commit/f6a7a55ef8675b83486f9123b1b1ed530279616f)，
检查全部十四个 unit 的目录身份，再只读摄取八个变化 unit 的当前成果。
不变目录沿用上一批明确的阅读范围；没有把报告阅读说成全部历史证明的重新审查。
本 unit 在初始快照中仍为第十二批发布后的同一子树，旧会话未提交内容不作前提。

本批形成三份主推导及一份新组合：

1. 在原模型的实际易感率尺度上，证明整个无限格点上的均匀降温窗口；
2. 构造两种真实温度的自旋耦合，把相对方差损失提升为整场和固定尺度区间轨迹的均方距离；
3. 将全序列场律的一个充分条件减弱为协方差收敛与相对信息长度有限；
4. 在明确可求和的降温安排下，把此判据等价地转移到一组实际次临界模型，并得到局部频谱比较。

最后一项的比较误差已经付清，次临界一侧的协方差收敛和相对长度本身仍待证明。
“每个温度分别次临界”没有被用来替代温度趋近临界时的一致估计。

## 1. 原始目标保持完整

[完整题面](../input/problem.md)指定三维单位耦合、零磁场、最近邻铁磁 Ising
的无限体积临界自由态。需要同一固定常数 \(c>0\) 和
\(\Delta_\sigma\in(1/2,1)\)，使
\[
 \Phi_a(f)=c a^{3-\Delta_\sigma}
                \sum_{x\in\mathbb Z^3}\sigma_xf(ax)
\]
沿**所有实网格** \(a\downarrow0\) 收敛为强
\(\mathcal S'(\mathbb R^3)\) 中的随机分布；每个有限实 Schwartz 列表的全部
混合矩同时收敛。该同一极限必须有非高斯实探针，满足完整标量 OS 公理，包含聚类；
分离点 Schwinger 函数光滑，二点严格归一化为
\(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\)，并对题面允许的所有有限像 Möbius
变换协变，包括特殊共形变换。

以下采用原 Gaussian **方差规范**，并未假定它等于任何固定纯幂。
所有全场结论都保留这一归一化差别。

## 2. 当前十四个 unit：已知输入和未解接口

各 unit 地位平等。表中“不变”指与第十二批 receipt
[35385685](https://github.com/TheorySwampland/ising-model/commit/353856851d4c0c3c33bf3097b5a50eb81855035d)
相比目录 SHA 不变；这不是对数学内容的评价。“当前”固定于本批初始 main。

| Unit | 已有成果与本批摄取范围 | 仍未付清的原题输入 |
| --- | --- | --- |
| base，不变 | 继承两个互不共度几何网格、正则变化及固定幅度的分层判据。 | 原模型尺度比与有符号幅度级数。 |
| 2，不变 | 继承实际切场的欧氏不变、分离解析性、仿射平面反射正性及相应必要指数约束。 | 全序列选择、非高斯下界和特殊共形协变。 |
| 3，不变 | 重新核对规范轴 Stieltjes、原生逆谱流和实际热比较；原来的经典谱、Coulomb 与 Gaussian/零场分支保留各自祖先。 | 残数正／零分支选择、异常规范与协方差选择。新 HC 不以欧氏切场或经典场结论为前提。 |
| defect，不变 | 重新核对有序耦合的全部偶阶 Wick 增量和重复标号约定。 | 有序耦合不是物理伸缩；没有宏观非高斯体场下界。 |
| 3.3.1 | 完整读 P57 实际第二电流与已查询第一电流的条件投影、原两流并集 split 支付。 | 仍有带真实权重的 hidden-first-current 中段费用。 |
| 3.3.2 | 完整读 B101 EFNT 与 B102 LNR：正经典分支的热窗证书、全删除 normalizer 逆损失及四阶误差预算。 | 证书不等于实际 Binder 下界；所需 row 上界和物理 occupation 仍未建立。 |
| 3.3.3 | 完整读 SSG：原物理自旋、合法 Gaussian 观测及选择密度下的响应。 | selected 二阶质量、实际累计 dose、selection/source 转移。 |
| 3.3.4 | 完整读 GAS/CCL：固定 generating marks 的 split 支付与原有限临界 cell kernel。 | 未被 marks 捕获的部分及真实未来 score 加权 occupation。 |
| 3.3.5，不变 | 沿用 B37 真后验绝对 Hessian 预算、四阶缺陷尺度传播及有限源反例。 | 相对初值分母和实际好尺度相交。 |
| 3.3.6 | 完整读 NB：非负有限磁强下边界比较与真正分母保留；报告中的 SEA/EA 只按报告范围采用。 | 比较半径没有增长率，不能据此获得固定尺度比例比较或 Binder floor。 |
| 3.3.7 | 完整读 TL：保留真实外部自旋分布的热 DLR 局域化。SI/NC 按报告范围，明确其精确 Riesz 二点 H2 是额外前提。 | 无已知多项式边界半径；慢非线性通道不直接给原场非高斯见证。 |
| 3.3.8 | 已有 B12 真联合尺度信息、可积有限记录误差、热谱连续性、一次周期消元和接触项。 | 实际信息长度、协方差稳定、有符号纯幂幅度及原生非高斯量。 |
| 3.3.9 | 完整读 TR/PM：半径零线性真 trace 的指数比较、周期均匀磁压。OSR/TMI 保留报告范围及额外前件。 | 一次真实表示没有给迭代收缩；宏观 escape/meeting 和质量前提仍在。 |
| 3.3.10 | 完整读 B12 报告：实际混合 pin、条件场律、有限源完成历史及应力环带接口。两份新主稿已下载但未完整读，不作为新证明前提。 | growing-volume 统一历史控制、应力 UV 归一化、完整 Ward 及 SCT 界。 |

完整范围见[并发与摄取记录](../msg/concurrent-intake-batch-13.md)、
[base 阅读](../msg/read-only-audit-base-batch-13.md)、
[尺度阅读](../msg/read-only-audit-scale-batch-13.md)、
[几何阅读](../msg/read-only-audit-geometry-batch-13.md)。
初始 compare 返回 300 个文件，不能视为完整差异；目录 SHA 盘点覆盖全部十四个 unit。
发布前新的远端变动另存 receipt，不回填为本批冻结证明的既定前提。

## 3. 原模型的均匀降温窗口

完整推导：[HC1–HC24](../work/homogeneous-cooling-window-batch-13.md)。
完整非作者审查：[HC review](../msg/review-homogeneous-cooling-window-batch-13.md)。

固定 \(\phi(u)=e^{-|u|^2}\)，记
\[
 A_N^2=\operatorname{Var}_{\beta_c}
         \sum_x\phi(x/N)\sigma_x,\qquad
 \chi_j=\sum_{\|x\|_\infty\le j}G_c(x),\qquad
 S_N=S_c(N^{-2}).
\]
\(S_c\) 是实际规范轴谱的 Stieltjes 函数，
\(S_c(\lambda)=a_c+\int(\lambda+s)^{-1}\nu_c(ds)\)。
定义 \(V_{\beta,N}(r)=\operatorname{Var}_\beta\sum_xr(x/N)\sigma_x\)，
\({\cal Q}(r)=\sum_{|\alpha|\le8}\|\partial^\alpha r\|_1\)。
对固定近临界区间 \(0<\beta_*\le\beta_1\le\beta_2\le\beta_c\)、
\(h=\beta_2-\beta_1\)，以及非负光滑且 \({\cal Q}(r)<\infty\) 的源，得到
\[
 \boxed{A_N^2\asymp N^3S_N\asymp N^3\chi_{\lfloor N\rfloor},}
 \tag{B13.1}
\]
\[
 \boxed{
 0\le\frac{V_{\beta_2,N}(r)-V_{\beta_1,N}(r)}{A_N^2}
 \le C{\cal Q}(r)^2
       \min\{1,\sqrt{h\chi_{\lfloor N\rfloor}}\}.}
 \tag{B13.2}
\]
常数对所述温度和所有充分大实 \(N\) 一致；有限紧尺度段可扩大常数处理。
温度改变发生在整个无限格点，不是只在有限查询记录上降温。

核心证明先由 Stieltjes 正性和轴夹逼得到
\(g_\beta(k)\le C S_{\beta,N}\max(1,|Nk|^{-2})\)。
Gaussian 固定频率环带给反向方差界；正的谱密度下界吸收轴夹逼的加性常数。
正源 GKS 于是给 \(S_{\beta,N}\le C S_N\)。
原逆谱流随后控制**正谱损失**
\[
 (g_{\beta_2}-g_{\beta_1})_+
 \le\min\{g_{\beta_2},6h g_{\beta_2}^2\}.
\]
三维径向积分在 \(|Nk|=\sqrt{hS_N}\) 处分段，产生 B13.2 的平方根模。
没有使用逐点 Fourier 温度序；有符号探针的协方差差由正包络和实空间 GKS 控制，
没有声称整个协方差矩阵按温度作 Loewner 单调。

因此，只要
\[
 h_N\chi_{\lfloor N\rfloor}\longrightarrow0,
 \tag{B13.3}
\]
实际均匀冷态与临界态在同一原归一化下的所有固定正包络二点损失趋零。
若另采用 defect 已提交的全偶阶 Wick 增量定理，则固定 \(2m\) 阶混合矩差至多
\(m(2m-1)!!\,d_N H_N^{m-1}\)，其中 \(d_N\) 是 B13.2 左侧，
\(H_N=V_{c,N}(r)/A_N^2\)。固定复幅度向量的变换差至多
\(a^2d_N e^{a^2H_N/2}/2\)，\(a\) 为幅度绝对值之和。
随幅度增长的指数费用明确保留。

在**尚未选择的** \(L_c=0\) 分支，Stieltjes 表示直接给
\(S_N/N^2\to0\)，因而 \(\chi_{\lfloor N\rfloor}=o(N^2)\)。例如
\[
 h_N=\frac1{N\sqrt{\chi_{\lfloor N\rfloor}}}
 \quad\Longrightarrow\quad
 h_N\chi_{\lfloor N\rfloor}\to0,\quad N^2h_N\to\infty.
 \tag{B13.4}
\]
这严格扩大了旧的消失型 \(h_N=o(N^{-2})\) 比较窗口。
它没有选择零残数分支，也没有改善正经典分支已有的有界 \(N^2h_N\) 结果。

## 4. 两种真实温度之间的整场耦合

完整推导：[TC1–TC27](../work/thermal-field-coupling-batch-13.md)。
完整非作者审查：[TC review](../msg/review-thermal-field-coupling-batch-13.md)。

有限零场自由铁磁图上令 \(J^-\le J^+\)，在同一图中耦合两种有序 FK 边配置。
它们的自旋颜色不能任意同步。新构造针对一个固定正源 \(r\)：
在每个粗簇内，按各细簇的 \(r\) 质量比例 \(p_A\) 选择一个细簇，
把该细簇的公平颜色赋给整个粗簇。两个边缘仍分别是确切 Ising 律。
细簇颜色误差的核恰为
\[
 K_{AB}=1-p_A-p_B+\delta_{AB}.
 \tag{B13.5}
\]
该核既正半定又逐项非负，从而同一个耦合对所有 \(|w_x|\le r_x\) 支付
\[
 \boxed{
 E\left|\sum_xw_x(\sigma_x^+-\sigma_x^-)\right|^2
 \le V_+(r)-V_-(r).}
 \tag{B13.6}
\]
对 \(r\) 自身是等号，且
\(E(M_r^+\mid\sigma^-)=M_r^-\)。后一个只是该标量的鞅性质，
没有把全部场声称为鞅。对 Hilbert 系数 \(\|v_x\|\le r_x\)，B13.6
同样控制整个向量平方范数。

通过共同有限自由盒的自旋耦合紧性和 \(\ell^1\) 源尾，可以直接取得实际无限自由态
的同一耦合。这里的体积子序列只用于构造耦合，不是从原问题的物理网格中抽子序列。
证明也不要求先假定临界 FK 的所有簇有限。

令
\(\widehat\Phi_N^\beta=A_N^{-1}\sum_x\sigma_x\delta_{x/N}\)，
两种温度都用原来的 \(A_N\)。在振子 \(1-\Delta+|u|^2\) 的负 Hermite
Hilbert 空间 \(E_s\) 中，约定范数平方使用权重
\((2|\alpha|+4)^{-2s}\)。逐点评价满足
\(\|\delta_u\|_{E_5}\le C(1+|u|^2)^{-4}\)。因此
\[
 \boxed{
 E\|\widehat\Phi_N^c-\widehat\Phi_N^{\beta_c-h}\|_{E_5}^2
 \le C\min\{1,\sqrt{h\chi_{\lfloor N\rfloor}}\},}
 \tag{B13.7}
\]
相应 \(W_2(E_5)\) 距离至多
\(C\min\{1,(h\chi_{\lfloor N\rfloor})^{1/4}\}\)。
统一 \(E_5\) 二阶矩与紧嵌入 \(E_5\to E_6\) 给强 \(\mathcal S'\) 紧性和
已有极限的转移；审查第 8 节写明强拓扑下的紧集论证。

更强地，在固定 \(0\le t\le T\) 上令 \(L=Ne^t\)，
整段保持**同一个冷温度** \(\beta_c-h\)。原 normalizer 的固定阶对数导数界
和一个共同多项式源包络给
\[
 \boxed{
 E\|t\mapsto\widehat\Phi_{Ne^t}^c-
        \widehat\Phi_{Ne^t}^{\beta_c-h}\|_{C^k([0,T];E_{k+6})}^2
 \le C_{k,T}\min\{1,\sqrt{h\chi_{\lfloor N\rfloor}}\}.}
 \tag{B13.8}
\]
所以场和所有固定阶物理尺度导数可以共同转移，固定混合矩也由统一高矩转移。
这比较两种温度下的同一尺度族；没有证明两个不同临界尺度彼此收缩。

## 5. 将协方差总变差减为协方差收敛

完整推导：[RL1–RL39](../work/covariance-relative-length-batch-13.md)。
完整非作者审查：[RL review](../msg/review-covariance-relative-length-batch-13.md)。

设 \(X_t\) 是同一原自旋场上的固定有限实探针向量，\(t=\log N\)，
\(V_t=\partial_tX_t\)。固定正定 Gaussian 噪声 \(D\)，
令 \(p_t\) 为 \(X_t+G_D\) 的真实密度，
\(C_t=EX_tX_t^{\mathsf T}\)，\(\gamma_t\) 为协方差 \(C_t+D\) 的 Gaussian
密度。保留第十二批的实际相对能量
\[
 {\cal R}_D(t)=E_{p_t}
    \left\{\bigl[\partial_t\log(p_t/\gamma_t)\bigr]^2\right\}.
 \tag{B13.9}
\]
这扣除了**同一移动协方差**的 Gaussian score，仍保留全部高阶非 Gaussian 变化。
\(\dot C_t\) 仍在这个 score 内，不能删去。

在统一的正系数包络和固定 \(D\) 下，存在 \(K<\infty\)、\(\alpha>0\)，
当端点协方差差足够小时，
\[
 \boxed{
 H(p_t,p_s)\le K\|C_t-C_s\|
       +K\left(\int_s^t\sqrt{{\cal R}_D(u)}\,du\right)^\alpha.}
 \tag{B13.10}
\]
可取 \(S=m(H_0+d_+)\)、\(\lambda=(4S)^{-1}\)、\(\kappa=d_-/2\)，
\(\alpha=\lambda\kappa/(1+\lambda\kappa)\)。
证明在一个固定 Gaussian 参考权重下控制
\(u_t=\sqrt{p_t/\gamma_t}\)，再用实际 Ising 次 Gaussian 尾重新加权。
协方差只在两个端点比较，未沿中间路径积分它的总变差。

故
\[
 \boxed{
 C_t\to C_\infty,\qquad
 \int^\infty\sqrt{{\cal R}_D(t)}\,dt<\infty}
 \tag{B13.11}
\]
足以给该原向量沿全部实 \(t\) 的唯一**无噪声**极限和全部混合矩。
无噪声识别用固定 Gaussian 卷积的单射性，未让噪声方差趋零。
对一个可数 Schwartz 稠密决定族的每个有限前缀证明 B13.11，结合已有强场紧性，
即可得到整个原方差规范场的全序列极限。

这是对 B12 完整 Fisher 长度判据的严格放宽：原来的
\(\int\|\dot C_t\|dt<\infty\) 不再需要。
RL 给出同一 \(J=0\) 乘积 Ising 空间上的校准族：协方差收敛而总变差无限，
相对信息长度有限，极限还可以保留独立的非高斯自旋分量。
该例验证判据确实更弱，不是原临界立方模型的反例或非高斯见证。

另一个同一乘积自旋空间的两自旋旋转例表明，即使 \(C_t\) 恒定、
\({\cal R}_D(t)\to0\)、\(\int {\cal R}_D(t)dt<\infty\)，四阶矩仍可不收敛。
因此平方根长度不能在没有新结构时换成能量积分；相邻尺度小跳和平方可和也不够。

## 6. 相对信息长度可以转移到实际次临界族

完整推导：[CR1–CR27](../work/cooling-relative-information-batch-13.md)，
其中包含 CR23a–CR23d 的独立谱推论。
完整非作者审查记录：[CR review](../msg/review-cooling-relative-information-batch-13.md)。

对两种实际场及其物理速度，若在某个耦合下
\[
 e(t)=E\{|X_t-Y_t|^2+|V_t-W_t|^2\},
\]
新 Gaussian 混合引理证明
\[
 \boxed{
 |\sqrt{{\cal R}_D^X(t)}-\sqrt{{\cal R}_D^Y(t)}|
 \le K\min\{1,e(t)^\rho\},\quad
 \rho=\frac{d_-}{16m(H_0+d_+)+2d_-}>0.}
 \tag{B13.12}
\]
真正受控的是相对 score 乘以各自实际密度平方根后，在同一 Lebesgue 空间中的距离。
中心区域的混合密度 Jensen 下界与真实后验 score 的远尾估计一起支付小误差。
仅有端点相对熵小不提供这个导数结论；B13.12 使用了速度的共同均方误差。
耦合法则本身从未被微分。

将 B13.8 代入，在固定尺度比例区间上得到
\[
 \sup_{t\in[\log N,\log N+T]}
 |\sqrt{{\cal R}_{D,c}(t)}-
       \sqrt{{\cal R}_{D,\beta_c-h}(t)}|
 \le K\min\{1,(h\chi_{\lfloor N\rfloor})^{\rho/2}\}.
 \tag{B13.13}
\]
双方都使用原 \(A_{e^t}\)；冷侧的 Gaussian 对照取冷侧自己的实际协方差。
同样有全 Fisher 速度比较，以及固定噪声下双向相对熵
\(O(\min(1,\sqrt{h\chi}))\)。

取 \(N_j=e^{t_0+jT}\)，在
\(I_j=[\log N_j,\log N_{j+1})\) 上固定温度 \(\beta_c-h_j\)。若
\[
 \sum_j\min\{1,(h_j\chi_{\lfloor N_j\rfloor})^{\rho/2}\}<\infty,
 \tag{B13.14}
\]
则临界相对长度有限，当且仅当
\[
 \sum_j\int_{I_j}\sqrt{{\cal R}_{D,\beta_c-h_j}(t)}\,dt<\infty.
 \tag{B13.15}
\]
临界协方差的全实时间收敛也等价于该分段次临界协方差的全实时间收敛，极限相同。
由此，B13.11 两项可以精确换成真实次临界模型中的对应两项。
B13.14 可取 \(h_j=\min(\beta_c/2,N_j^{-2-\varepsilon})\)、任意固定
\(\varepsilon>0\) 来付清，不需要已知异常指数。

这个转换没有证明 B13.15 或协方差收敛；它使剩余条件有了可分析的次临界表述。
分段温度不求导，不把温度阶跃的跳跃费用藏在尺度导数中。RL 最终应用在连续可微的
临界族上。零残数分支的更宽 B13.3 窗口也未必支付可求和的 B13.14。

### 局部频谱也随同转移

对 HC 的任意两个有序温度，令
\(H_{i,N}(\xi)=g_{\beta_i}(\xi/N)/S_N\)，定义域为
\([-\pi N,\pi N]^3\)，在其外均延拓为零。正 Gaussian 方差序使加权负谱部分
不超过正谱部分；Gaussian Poisson 零 alias 则给严格的正权下界。
因此
\[
 \boxed{
 \int_{\mathbb R^3}e^{-|\xi|^2/2}|H_{2,N}-H_{1,N}|\,d\xi
 \le K\min\{1,\sqrt{hS_N}\},}
 \tag{B13.16}
\]
以及每个固定 \(R<\infty\) 上
\[
 \int_{|\xi|\le R}|H_{2,N}-H_{1,N}|\,d\xi
 \le K e^{R^2/2}\min\{1,\sqrt{hS_N}\}.
 \tag{B13.17}
\]
该球包含原点，未假定谱差逐点正，也未增加欧氏切场输入。
增长频率球必须保留 \(e^{R^2/2}\) 费用。
两侧局部谱极限如已存在可以传递；临界 rescaled 谱本身是否收敛仍开放。

## 7. 形成、审查与没有计作新定理的路线

| 正文 | 形成责任 | 完整非作者审查 |
| --- | --- | --- |
| HC | audit_base；root 的有限差分扩展建议和原 Gaussian 规范核对属于形成／整合 | audit_scale，匹配冻结主稿 PASS |
| TC | root / Lacia | audit_geometry，匹配冻结主稿 PASS |
| RL | audit_scale | audit_base，匹配冻结主稿 PASS |
| CR | root 的混合 score 与长度组合；audit_base 和 root 共同形成 CR23a–d | audit_geometry，匹配冻结主稿 PASS |

主稿开头的 pending 是作者冻结时点，不会被事后改写成作者自己出具独立票。
准确主稿与审票 SHA256、作者接收和范围解释由
[共同作者核对](../msg/coauthor-check-batch-13.md)与
[来源账本](../input/batch-13-source-ledger.json)绑定。
报告一致性复核单独记录，不增加主定理的独立票数。

[周期尝试](../msg/periodic-attempt-batch-13.md)将真周期条件消元接到完整磁实验，
但主要内容已包含于旧 RE。该路线停止，保留去重和真正剩余的诱导多自旋跨尺度问题，
没有额外主定理。热窗曾使用 \(e^{-|u|^2/2}\) 的草稿定义，在冻结与独立审查前已
改回原来的 \(e^{-|u|^2}\)，Poisson 常数同步修正。

本批没有数值模拟、枚举或证明助手结果充当证明；新数学 checker 和旧 checker 重跑
均为零。文本字节、链接、hash 与远端回读属于元数据检查。
外部原始文献的实际阅读范围是 Edwards–Sokal 出版页摘要，以及
Hansen–Jiang–Klausen 的原始预印本引言和 FK/Ising 耦合定理及其完整证明；
TC 的新质量加权颜色耦合已在正文直接证明，不借文献标题替代论证。

## 8. 当前真正的剩余问题

本批把同一原场、同一物理速度和同一归一化保持到了实际次临界比较中，支付了新的
均方距离、谱距离和信息速度误差。它没有获得让尺度轨道收敛的最终动力学机制。
下一项必须是 B13.15 和次临界协方差的共同近临界估计，或直接控制原临界的同两项；
逐个固定温度的解析性与聚类不足以完成这个联合极限。

固定纯幂的常数幅度仍需第十批实际有符号居中响应原函数收敛。
宏观非高斯实探针仍需原模型的正四阶缺陷或等价高阶见证；新的信息判据允许非高斯，
但不会创造该见证。全序列方差规范场即使得到，也还需将原规范匹配到固定
\(c,\Delta_\sigma\)，并完成同一极限的完整 OS、聚类、精确二点规范和含 SCT 的
Möbius 协变。各项义务保持分开，原始完整问题仍 **OPEN**。
