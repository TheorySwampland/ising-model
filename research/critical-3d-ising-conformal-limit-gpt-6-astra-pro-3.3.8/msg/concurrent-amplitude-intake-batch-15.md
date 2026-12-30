# 并发增量接入：3.3.6 的 susceptibility amplitude 与固定标量边界

Unit **Ising 3.3.8**，batch **15**，2026-10-12 UTC。
只读接入作者：**/root/audit_response**。本记录不是 SL/HS 的形成贡献，也不把阅读已有审查再计为一次新的独立审查票。所有 unit 按实际假设、证明与来源等地位判断。

## 1. 固定远端比较与本轮范围

通过 GitHub plugin 比较：

- 初始 pin：`e2b23524f92a8807ac1993f75d6ca8f174e81fa8`；
- 新 pin：[`2a9b9ecdc6beac08f1381fe39676c4357a057a30`](https://github.com/TheorySwampland/ising-model/commit/2a9b9ecdc6beac08f1381fe39676c4357a057a30)；
- 比较结果：新 pin 在初始 pin 之后 **2 commits**，behind 为 **0**，merge base 即初始 pin；
- 共 **12 个变动路径**：3.3.4 的一个 publication JSON，以及 3.3.6 的 11 个路径。前者仅核对路径级变动，不计为本次重新审查其数学结果。

3.3.6 的新提交题为 `research(ising-3.3.6): prove susceptibility amplitude limsup and fixed scalar scale boundary`。其变动包括两篇新证明、两份分别对应的审查、B23 报告、intake/source manifest、B22 publication receipt，以及 README/status/continuation 的导航增量。两篇数学正文均为新增文件，没有替换初始 pin 下的旧证明。

本轮在新 pin 逐文件取得并**完整读取**下表六份文本。对 GitHub 返回的正文在内存中重算 UTF-8 bytes、LF、Git blob 和 SHA256；六份 Git blob 均与远端返回值精确一致。两篇正文及两份审查也与 intake 所记 SHA256 精确一致。

| 新 pin 下的 3.3.6 文件 | 完整读取的 LF / bytes | 精确 Git blob |
| --- | --- | --- |
| [SL 正文](https://github.com/TheorySwampland/ising-model/blob/2a9b9ecdc6beac08f1381fe39676c4357a057a30/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch23-susceptibility-amplitude.md) | 184 / 9726 | `4c07254cf43c0dc68876a9886b0e13eb44384773` |
| [SL 独立审查](https://github.com/TheorySwampland/ising-model/blob/2a9b9ecdc6beac08f1381fe39676c4357a057a30/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch23-review-susceptibility-amplitude.md) | 172 / 14084 | `57ee42333b3d64cb4b6cf251c0f5ccc30b3c725f` |
| [HS 正文](https://github.com/TheorySwampland/ising-model/blob/2a9b9ecdc6beac08f1381fe39676c4357a057a30/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch23-fixed-hierarchy.md) | 205 / 9465 | `8a23ea07903d39eade6b06b5e652b42b88d74487` |
| [HS 独立审查](https://github.com/TheorySwampland/ising-model/blob/2a9b9ecdc6beac08f1381fe39676c4357a057a30/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch23-review-fixed-hierarchy.md) | 197 / 14000 | `522e91ec5b7506ca07d8fa9370a576998b66f5ec` |
| [B23 报告](https://github.com/TheorySwampland/ising-model/blob/2a9b9ecdc6beac08f1381fe39676c4357a057a30/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/output/batch-23.md) | 137 / 9723 | `46a1a395e0f83000b39354701bccd001f2253906` |
| [B23 intake](https://github.com/TheorySwampland/ising-model/blob/2a9b9ecdc6beac08f1381fe39676c4357a057a30/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/input/batch23-intake.md) | 77 / 10721 | `3ef6f74ff0db3a37cd21dce03b7c954602e6efcb` |

四个数学正文/审查的 SHA256 依次为：

1. SL：`709d558ec8061d9d61437b94a4accce293b1b2fa901195ff900142d0f1c06682`；
2. SL review：`09b12d5bc1eadac6061ce95eef443c49645ec906b7f75171adf938934617259b`；
3. HS：`893bbaded221639de7f71d4294482dff872578713b974270ed9e13804c24e1e7`；
4. HS review：`7786fbec311672b83a83b960a590c651d587c526ce0b127b5fec532f5be8722b`。

两份已有审查由未参与对应形成的 conformal_os_bridge 分别作出 PASS；当前 intake 明确采用这两个范围。正文遗留的 development 标签是形成历史，不覆盖其后的审查和采用记录。本轮没有逐项重审 source-manifest JSON，也没有把提交 diff 中收到但未专门读完的材料列入完整读取范围。

此外直接打开 [Duminil-Copin–Panis v2](https://arxiv.org/html/2404.05700v2)，核对模型/自由体积极限、MMS 脚注、sharp length 定义及临界值、Theorem 1.2–1.3 与 (1.12)–(1.19) 的完整推导、带指数存在前提的 Theorem 1.5，以及 bubble Theorem 1.8/Remark 1.9。未重新审查该论文 §2 的反射流主定理证明，也未重新读完 SL 所列的所有旧 peer 祖先。

## 2. SL：原模型的正 limsup，及额外有限分支

这里的

\[
\chi(R)=\sum_{\|x\|_\infty\le R}G_c(x)
\]

是**同一个指定无限临界自由态**的空间截断和。其 Gibbs 态不随 R 改变；它不是半径 R 的有限盒 susceptibility。SL 的轴量 g(n)=G_c(ne_1) 是实空间相关，亦不是 AX 中的 Fourier density。

令

\[
L=\limsup_{R\to\infty}\frac{\chi(R)}{R^{3/2}},\qquad
\ell=\liminf_{R\to\infty}\frac{\chi(R)}{R^{3/2}}.
\]

SL5 无条件地给出一个模型常数 c_*>0，使 L>=sqrt(c_*)。若**额外**有 L<infinity，SL6 才给出 0<ell<=L<infinity 及 ell L>=c_*。后一分支并没有被证明是实际模型所在的分支。

关键演算确实支持这个范围。DCP 分母不等式和 MMS 给

\[
g(n)[\chi_{4n}+nH_{4n}]\ge c_D,
\qquad g(n)\le K_M\chi_n/n^3,
\quad H_N=\sum_{k=0}^N(k+2)g(k).
\]

在 L<infinity 时，先固定 M>L，再固定满足尾部上界的 K。完整保留
A_K=sum_(k<K)(k+2)g(k)，尾部估计为
H_(4n)<=A_K+12K_M M sqrt(n)，从而

\[
c_D\le K_M\frac{\chi_n}{n^{3/2}}
\left[(8+12K_M)M+\frac{A_K}{\sqrt n}\right].
\]

先令 n 趋无穷，后令 M 下降至 L，便得到所述乘积界。这个顺序没有要求 A_K 随 M 一致有界。L=infinity 时正 limsup 自动成立，而上述上控制不存在，不能继续推出正 liminf。使用 floor(R)/R 趋一的乘子，结论保持所有实半径的相同 limsup/liminf。

因此它排除了全尺度 chi(R)=o(R^(3/2)) 上行为，实质加强了旧的对数增长指数 limsup 结论。但它没有证明 chi(R)/R^(3/2) 有极限；即使在有限分支也只有两侧常数界，没有振荡消失。

SL11–SL15 正确保留未付的 Hardy 项：

\[
H_N\asymp\frac{\chi_N}{N+1}
 +\sum_{k<N}\frac{\chi_k}{(k+1)^2}.
\]

额外的全尺度吸收 sum_(k<N) chi_k/(k+1)^2 <= C chi_N/(N+1) 足以支付全尺度 3/2 下界。已知 sliding 比较对较小尺度质量给的是下界，方向不能替代这里所需的上界。该 Hardy 条件没有作为原模型定理获得。

SL 标题中的 amplitude 是上述 susceptibility 商的 limsup，不是原问题场
c a^(3-Delta_sigma) sum_x f(ax) sigma_x 中的固定常数 c。它不选择 Delta_sigma，不建立该 c，不建立混合矩、全网格极限或非高斯性。

## 3. HS：固定一次的标量构造，仍无空间 Ising 实现

HS 全部权重和长度在选测试尺度前已固定：

\[
w_j=2^{-3^j},\quad L_j=w_j^{-4},\quad W=\sum_jw_j,
\qquad
g(n)=\frac{\sum_jw_j e^{-n/L_j}}{W(n+1)}.
\]

它将旧的两质量参数族扩展为**一个**固定剖面。正求和给出

\[
F_N\asymp W^{-1}\sum_jw_j\min\{(N+1)^2,L_j^2\},\qquad
H_N\asymp W^{-1}\sum_jw_j\min\{N+1,L_j\}.
\]

跨层恒等式 w_(j+1) w_j L_j=1 支持其全尺度标量分母不等式。峰值尺度 L_j 有 F_(L_j)/L_j^(3/2)>=c w_j^-1 趋无穷；谷值尺度 N_j=w_j^-5 有

\[
F_{N_j}\asymp w_j^{-7},\quad H_{N_j}\asymp w_j^{-3},
\qquad
F_{N_j}/N_j^{3/2}\asymp w_j^{1/2}\to0,
\quad N_jH_{N_j}/F_{N_j}\asymp w_j^{-1}\to\infty.
\]

归一化、单调性、完全单调的单变量矩表示、精确 sliding、严格全尺度 4/3 增长及标量 bubble divergence 都在同一剖面中保留。其 limsup 为 infinity，故不违反 SL 的有限-limsup 分支。谷值还排除了用固定对数损失挽救这个**标量推理**。

没有空间函数 G(x)、空间反射正性、Gibbs 结构或 nearest-neighbor Ising 实现；DCP 的较强反射几何式 (1.12) 没有在该对象上成立的证明。这个 Hausdorff 矩序列也没有被识别为 AX 的实际 Fourier-axis Stieltjes transform。因此不能用 HS 反驳 AX/SJ、原模型全尺度 3/2 下界或原始共形目标。

## 4. 与本批 AX/SJ 的去重和实际对接

作为比较对象，本轮完整读取已冻结的 [SJ](../work/spectral-jet-transfer-batch-15.md)，SHA256 `0f1d33e3cba1b67bbf0222b8ce3b9d03c94a0120a28925b0027f7dc9eb52b505`。先前已完整独立审查 [AX](../work/axis-cooling-batch-15.md)，其 SHA256 仍为 `0bb9b4fa25ced7ae96b0f01bb9168dd984330e7e6e0e8aad355958ae64236a10`。本次读取 SJ 为比较范围，不另冒充其独立审查。

| 结果 | 实际控制对象 | 对别项的关系 |
| --- | --- | --- |
| SL5–SL6 | 固定临界态的绝对 susceptibility 增长幅度 | 新的绝对尺度约束；没有比较两个温度 |
| HS1–HS18 | 单个辅助标量序列的峰谷和 Hardy 吸收失败 | 细化标量方法边界；没有构造实际 Fourier 谱或冷却态 |
| AX17–AX30 | 原模型 canonical Fourier-axis 在 h_N S_N->0 下的相对热稳定；两种谱偏置 | SL/HS 没有给出这个估计，也未使其失效 |
| SJ14–SJ20 | 同一窗口内每个固定谱矩与固定温度对数导数的定量转移 | SL/HS 没有给出导数转移或消去日程的温度响应项 |

通过已审查的 [HC11](../work/homogeneous-cooling-window-batch-13.md)，S_N=S_c(N^-2) 与 chi(N) 按固定常数比较。因此 SL5 还给 limsup S_N/N^(3/2)>0；若该归一化量的 limsup 有限，则 SL6 和 HC11 给其正 liminf。常数比较不能转移一个未经证明的 amplitude limit，也不能视为 Gaussian variance 与 S_N 的对数导数相等。

无条件地，SL 不允许把 AX/SJ 的 h_N S_N->0 改写成已付的充分条件 h_N N^(3/2)->0；那需要全尺度 S_N 上界，而 SL5 只给任意大好尺度上的下信息。SL 也没有无条件支付 AX 的正 b_N 形状条件：正经典 residue 的 S_N~L_c N^2 与 SL 的无限-limsup 分支相容。

## 5. 一个额外有限分支下的条件性加强

下段是本次接入的**作者演算**，没有写入或改变 AX/SJ 冻结正文，也不是对自身演算的独立审查票。

若另外采用 SL 的**未选定有限分支** L<infinity，则 HC11 给某 c,C>0 和所有充分大实 N：

\[
cN^{3/2}\le S_N\le CN^{3/2}.
\]

等价地，对所有充分小 lambda>0，有 c lambda^(-3/4)<=S_c(lambda)<=C lambda^(-3/4)。取 K=C/c>=1，固定 delta=(4K)^(-4)。用 AX22 的 y 坐标概率律及 AX23：

\[
\frac{\mu_{c,\lambda}([0,\delta])}{2\delta}
\le\int\frac{d\mu_{c,\lambda}(y)}{\delta+(1-\delta)y}
=\frac{S_c(\delta\lambda)}{S_c(\lambda)}
\le K\delta^{-3/4}.
\]

因此 mu_crit([0,delta])<=1/2，而

\[
b_N=\int\frac{y}{2-y}\,d\mu_{c,N^{-2}}(y)
\ge\frac{\delta}{2(2-\delta)}>0
\]

在该分支的所有充分大实尺度一致成立。这把 AX 的正形状假设支付为 SL 的额外有限-limsup 分支，而没有假设谱形状存在极限或 regular variation。

在同一额外分支下，窗口 h_N S_N->0 与 h_N N^(3/2)->0 等价，AX/SJ 的 zeta_N 可由
C[(h_N N^(3/2))^(1/8)+N^(-3/2)] 上界；对 h_N>0，AX30 于是给所有充分大尺度上的 c' log(1/(h_N N^(3/2)))-C' 熵下界。这是**条件性组合**，没有选择该分支，不能列作本批新增的无条件原模型幅度或指数定理。

## 6. 可用于本批报告的简短结论

并发接入 3.3.6 B23：原模型新增正 susceptibility amplitude limsup；有限 limsup 这一额外分支才给全尺度两侧 3/2 常数界，仍无 amplitude limit。其固定标量峰谷构造只限制已列的标量控制，没有空间 Ising 实现。新结果与 AX/SJ 的实际热转移互补，不重复或替代它们；有限分支还可条件性支付 AX 的正谱形状假设。原始固定幂归一化、全实网格唯一性、非高斯性及完整 OS/Moebius 共形目标仍为 **OPEN**。

本轮只写本 unit 此 msg 文件。其他 unit、AX/SJ 冻结正文与既有独立审查均未修改；没有提交或发帖。`uv run --no-project python` 只作正文身份计算，没有数学数值试验或模拟。
