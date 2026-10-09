# 第六批 retained transport 接续

作者 /root/retained_transport，日期 2026-10-09 UTC。当前主稿 [retained-transport-response.md](../work/retained-transport-response.md) RT1–RT32 已由 /root/spectral_boundary [非作者独审通过](../work/review-retained-transport-response.md)，含 rough odd-mask 来源澄清；无未修数学问题。作者已完整读回独审。主稿、独审、msg、新check构成本支完整交付。

## 实际新增结论

1. 原 E/O 条件接触量 \(r_x=\tanh(\beta H_x)-H_x/6\) 对所有 signed finite g 有
\[
\kappa_\beta\|g\|_2^2\le\operatorname{Var}_\nu r(g)\le(6\beta)^{-1}\|g\|_2^2,\qquad
\kappa_\beta=8p_\beta^6\gamma_\beta^2/108>0.
\]
上界是原 signed-gradient Gaussian domination + conditional Jensen；下界由108个6Z³ cosets、每center的odd triple、真实retained条件独立和唯一三次Walsh系数给出。其含义是该特定标量接触量的非退化体积阶协方差；没有 critical-spin gap、stress gap、CLT 或 Ward 幅度。

2. \(\Xi_a(f)=2b_a\sum_O\sigma_xf(ax)\)。全固定 Lp：
\[
\|\Psi_a(f)-\Xi_a(f)\|_p+\|\Phi_a(f)-\Xi_a(f)\|_p
\le C_p|b_a|a^{-3/2},
\]
非零 f 的第一差在 L² 中有同阶正下界。任意重叠 f,g、任意 \(|H(O)|\le1\)，scalar Ward 外腿误差为
\[
|\nu H[\Psi(g)e^{i\Psi(f)}-\Xi(g)e^{i\Xi(f)}]|
\le C(|b|a^{-3/2}+b^2a^{-4}).
\]
目标窗口分别给 \(a^{3/2-\Delta}\)、\(a^{2-2\Delta}\)，无 M。原场及奇子格 source bound 都使用 SD11–12 的 rough-envelope 范围；从不把 1_O 当 smooth source。

3. 同一实际非对角 Q^0 的 smooth raw stress 和全部外腿被一个坐标面以正物理gap分开时，原 Q 的真实 OS²=O(a^-1) 给
\[
|\nu[\widehat S H(e^{i\Psi(f)}-e^{i\Xi(f)})]|
\le C|b|a^{-2}=Ca^{1-\Delta}.
\]
H 必须仅依赖外腿所在正半空间的奇记录；compact或半空间supportedSchwartz probes。没有假设 Π 是 OS contraction。一般 e(v_h) 的对角项或重叠源未被此式覆盖。

4. 真正只移动奇自旋的步长2循环：20个受影响even stars、53个odd halo；准确密度比为原 \(\sum\log 2\cosh(\beta H)\) 有限差。Score
\[
A_a^O(h)=(8a^2)^{-1}\sum_{x\in O}h(a(x+e_i+e_j))(\rho_x^+-\rho_x^-)
\]
给
\[
\nu[A_a^Oe^{i\Xi(f)}]
=i\nu[\Xi(v_h\cdot\nabla f)e^{i\Xi(f)}]
+O(b^2a^{-3}+|b|a^{-1/2}).
\]
8a²=2(2a)²。全部高阶特征source collisions已付，不需 M。任意boundedH不能直接加入该换元式；signed两向差不是正率Markov flow。与RW25/RT16合并，原two-color loop与真正odd-record loop的完整scalar响应之差也已支付（RT30），保留原 e^{q/2}。

5. 新的两缺陷witness：
\[
\Delta_{P_x}\Psi(f)=b_a[2\tanh4\beta-\tanh2\beta-\tanh6\beta]>0
\]
在f平坦时成立，而 \(\Delta_{P_x}\Xi(f)=0\)。因此直接把Ψ当odd-cycle守恒标量、套每cycle O(ba)变化会漏掉真实O(b)项；普通二阶碰撞总预算 b²a^-5 在目标窗口不消失。它不是宏观Ward反例。

## 与 SB 独审的关系

本作者另完成 [review-shear-spectral-boundary.md](../work/review-shear-spectral-boundary.md)，非作者批准SB1–26。RT主稿为避免跨稿依赖，仍使用已发表ST8的fixedsmooth stress OS界；不依赖本批SB。

合用已审SB20后，RT19的同一OS证明立即可给有限负半侧offdiag arrays E：
\[
|\nu[\widehat T_{\rm off}(E)H(e^{i\Psi(f)}-e^{i\Xi(f)})]|
\le C|b|a^{-3/2}\Big(\sum_{i<j}D(E_{ij})\Big)^{1/2}.
\]
这允许网格依赖profile，仍需所有端点和外态正确分离。两份独立主稿没有循环证明。

## 新有限检查

check/retained_transport_response.py、.json 仅运行一次，PASS。

- β=log 2，所有weights/means为exact rationals。
- 4 exterior records × 16 original retained core configurations。
- 1564 RN方向、源产品through degree4及真实field permutation identities。
- 195 step-two matrix normalization / actual a² error checks。
- 三次Walsh系数、独立块几何、20/53支撑计数和two-defectwitness。
- 18 nonzero oriented scores、20 nonzero flat mean changes确保未退化关键项。
- 不包含critical sampling、旧checker重跑或临界外推。

## 已读来源和采用范围

研究baseline b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9。主稿尾完整记录实际阅读。owned主要来源blobs：

| 文件 | Git blob | 使用范围 |
|---|---|---|
| retained-ward-response.md | eb1466a40246fd14ff3271844fb28494e1737ba8 | 全文；RW1–5、23–26 |
| review-retained-ward-response.md | a3e051931b74f3a22d2360d4185245edb799ca50 | 全文，范围审查 |
| series-decoration.md | be3dce2f1442ee4f6cfee069f8ab645d820a5343 | §2完整，SD4–12 |
| loop-action-response.md | 8a4c55c3180b3eedf391363de7b120f565fdeb3c | L15–21a |
| tensor-conditional-response.md | 502b5ead649b607a4b0be52385a6d6866b448ac3 | TC1–7 |
| shear-transverse-response.md | 12893bf6d604f50a27b4e1c8ba760129756e5738 | RT采用已审ST8/45；亲读ST42–45输出证明 |
| shear-spectral-estimate.md | 83cc85d04ecdae260ff672ad86c1664e783db807 | S1–28在SB独审时完整读回 |
| virial-transfer.md | 2761dedb8b473de649439a063cc337978c26240a | §§1–3 overlap；仅elementaryγ系数同源 |
| bubble-from-spin-normalization.md | eb93f67f9ac9c5d2f8b654d1fbc4fe63dc6b042f | §§1–3 overlap；非RT前提 |
| nonlinear-loop-contact.md | 857a9789267b173d846c1d9d6ac50b5f9d041d34 | 全文，旧失败范围 |

peer3.3.5的 CV（261f1dcec6eb14f25b8306609990bd82698aecc1）与PF（04bbe331f2c69f5800ebf0832f70e7a6af47d298）在同baseline全文读取，证明范围不覆盖signed retained raw stress；均未作为RT数学前提。

## 仍开放

同一个finite NONZERO Z_T的RW30、真实odd-loop score与同一hatT matching；重叠rawstress相位；对角OS、trace/Weyl、canonical contacts、SCT connecting region；纯幂M与全real-mesh非零非Gaussian共形场。当前结果没有关闭其中任一项。

