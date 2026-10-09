# 第六批 trace / conformal 分支交接

日期：2026-10-09，Asia/Shanghai。作者 /root/trace_conformal。
阅读基线 b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9。

## 完成状态

主稿 [trace-conformal-response.md](../work/trace-conformal-response.md)
CW1–CW33 已完成，并通过 root 的
[非作者复核](../work/review-trace-conformal-response.md)。
作者已全文读回 review，无必改数学项。双方交流过 M / K stencil，
审查明确是非盲非作者复核，不称对共享 stencil 的独立重发现。

新增有限检查
[trace_conformal_response.py](../check/trace_conformal_response.py) /
[结果](../check/trace_conformal_response.json) 一次通过。
该分支没有提交、没有 Forum 操作，没有改动任何旧稿、root 索引或其他 unit。

另已完成 root 有限时间主稿 FT1–FT29 的
[非作者独审](../work/review-finite-conformal-transport.md)。
FT13–29 的核心证明接受；两个 scope 修订由 root 采纳并读回：
FT1 的统一 Gaussian-factor error 明示 b²a^-3 有界；
FT29 的 vanishing 仅对在 probe 轨迹邻域实现题目 similarity/SCT
的向量场或有限乘积提出，不把一般 compact diffeomorphism 不变性设为目标。

## 最有用的新结论

1. **同一实际 Q⁰ 的全应变接口，CW2–CW11。**
   对任意紧支光滑 v，取
   \(u_{a,i}=v_i-a^2\partial_i^2v_i/24\)，
   \(M_{x,x+e_i}=u_{a,i}(a(x+e_i/2))/(2a)\)，反向取负。
   M 非零行和被保留，H=[M,B] 的局部对角为 2β M1。
   逐配置 \(\frac12\sigma^TH\sigma=T^0(e^a[v])\)。
   源作用是 half-density
   \(v\cdot\nabla+\frac12\operatorname{div}v\)，不是无散度平流。

   对角 strain error O(a⁴)，非对角 O(a²)。
   tracefree 部分用原 D11 得 L² O(√a)，scalar 部分直接用 bounded spins
   得 L∞ O(a)。因此 full strain replacement 无条件为 O(√a)，
   无需新的 scalar susceptibility 或 (M)。
   同时 \(E^a=e^a-\delta\omega_a\) 到 \({\cal C}(v)\) 也是 O(√a)，
   \(\omega_a=\operatorname{tr}e^a/3\) 且 \(\sum_x\omega_a=0\)。

2. **实际 trace 的 raw Gaussian bridge，CW13–CW17。**
   \[
   \Theta_a(w)=T^0(w\delta)
      =\frac{\beta}{4}\sum_{x,i}w(ax)
                   (\sigma_{x+e_i}-\sigma_{x-e_i})^2 .
   \]
   矩阵 \(H_w=(\beta/2)\sum(D_i^\ell)^T w D_i^\ell\)
   保留 spin-square 常数，满足
   \(H_wCf=a^2g_a\)。
   因而其 Gaussian-centered quadratic 也在 raw 应力尺度有
   \(O(|b|a^{-1/2}+b^2a^{-1})\) 的无 (M) 特征比较。
   没有证明 scalar trace response 本身有界。

3. **真实辅助 dilation score 接到原 W，CW18–CW23。**
   令 D=diag(omega_a)，
   \[
   Q_D=\tfrac12\psi^T(DB+BD)\psi-\operatorname{Tr}D,\quad
   V_D=\sum_x\omega_{a,x}\phi_x\tanh\phi_x,\quad A_D=Q_D-V_D.
   \]
   精确 Gaussian 去卷积后
   \[
   e^{q^G/2}E[A_D e^{iY(f)}]
    =\mu[(i\Phi(BDCf)-b^2 f^TDCf)e^{i\Phi(f)}].
   \]
   \([B,D]Cf=a^2g\)，而原 flip score W 的特征源作用为正号
   \(+i\Phi(\omega f)\)。
   所以 A_D 与 W 的比较误差为
   \(O(|b|a^{-1/2}+b^2a^{-3})\)，覆盖全部目标区间。
   热方向 \(E_D=\sigma^TDB\sigma\)、distance-two trace Θ 和 W
   是不同局域算符，不能彼此宣布相等。

4. **完整同 Z conformal response，CW24–CW30。**
   \(\kappa=3/2-\Delta,\ K=M-\kappa D\)；
   K 的实际辅助密度得分为
   \(A_K=Q_M-V_M-\kappa A_D\)，使用准确 infinite C_II 与 outside action。
   定义
   \[
   J^{Z,\Delta}=Z(Q_M-Q_\Theta)-A_K .
   \]
   则
   \[
   e^{q^G/2}E[J^{Z,\Delta}e^{iY(f)}]
   =
   \mu[(Z T^0({\cal C}(v))+i\Phi(L_v^\Delta f))e^{i\Phi(f)}]
   +O(\sqrt a+|b|a^{-1/2}+b^2a^{-3}),
   \]
   \(L_v^\Delta=v\cdot\nabla+(3-\Delta)\omega\)。
   原 retained 条件比较继续接到
   \[
   \nu[(Z\widehat T^0({\cal C}(v))
                +i\Psi(L_v^\Delta f))e^{i\Psi(f)}],
   \]
   误差 \(\gamma_a+|Z|(\epsilon_a+\delta_a)\)，不需 (M)。
   q^G 与 Bernoulli 的 bar q 是两个不同的确定因子，均保留。
   固定 polynomial hierarchy 用明确 Gaussian normal products，在 (M)
   下有 \(O(\sqrt a+a^2+b^2a^{-3})\) 的版本。

5. **实际 SCT stencil，CW31–CW33。**
   v 在 U 内等于 \(2(b\cdot z)z-|z|^2b\) 时，
   修正仅为常向量 \(-a^2b/12\)，所以完整 stencil 留在 U 的每个位置
   都有 \(E^a[v]=0\) 精确成立。
   张量的 gluing 支持因此真正与 probes 分离。
   其有符号响应尚未证明变小；原三分量 normal-stress dipole
   及 canonical contact、共同非零 Z 的义务仍在。
   CW32 的 trace-contact representative 是明确算符定义，
   不是其 divergence 已经 canonical 的定理。

## 有限检查范围

| 新风险 | 精确次数 |
|---|---:|
| 两个 non-row-zero NN 矩阵的 spin-polynomial 系数 | 76 |
| trace 平方差矩阵系数 | 17 |
| scalar fourth-order / half-density 多项式 | 48 |
| 十个共形生成元在真实 staggered centers | 720 |
| M、nonzero-trace D、K 的 Gaussian score normal products | 768 |

Gaussian 校准在一个四点 NN square 的 rational B 上逐配置积分，
外腿为四个 formal labels。V 只在合法条件自旋替换之后进入检查，
不把 arbitrary Gaussian mixture 当成 HS 条件法则的证明。
没有重跑旧 loop 核验或用有限点枚举判断临界 Ward 消失。

## 已采用来源与阅读范围

以下均为 owned 旧稿，基线内容已核查。完整源链及前提留在主稿。

| 文件 | Blob | 本分支阅读范围 |
|---|---|---|
| loop-action-response.md | 8a4c55c3180b3eedf391363de7b120f565fdeb3c | 全文 |
| diagonal-shear-variance.md | 251805bf719fb5d9de50b1a25a3329df548dafd7 | 全文 D1–D12 |
| review-diagonal-shear-variance.md | 89b3c9d45e2462666e45810527a94d16bce9aaaa | 全文 |
| gaussian-loop-bridge.md | f500f69c09611e27964a42f1de1ed35d3384a1eb | 全文 G1–G30 |
| review-gaussian-loop-bridge.md | b1bc9d3f6c4673395b4a38dce3dff6f945cbd384 | 全文 |
| weyl-contact.md | 813f7d9abd2ad4c4772eb0eaa15fc597978fed51 | 全文 |
| special-conformal-flux.md | e6583bfe4d3aec764ac5c3130fcb0c93294122f7 | 全文 |
| auxiliary-chain-response.md | 55d62d59978ddeddc0e8a6ea1eee41e9ab1b55b1 | AC20 完整条件作用量与 disintegration 证明 |
| retained-ward-response.md | eb1466a40246fd14ff3271844fb28494e1737ba8 | RW1–RW16、RW22–RW26，含其实际条件与证明 |

AGENTS、owned ENTRY、input/problem、input/README 全文已读，未读 AGENTS2。
最新 open-estimate §11 全读。

Peer 3.3.9 contact-response（8add85c...）、vacuum-remainder（3123684...）
以及 peer 3.3.7 lattice-ward（62aacd9...）仅筛读初段：
与该 branch 的实际线性/trace 接口无直接可采用依赖，没有借用任何结论。
没有把筛读记录写成全文独审。

## 建议接续

优先估计 CW30 的原 retained 有符号响应，或 root FT29 的目标共形
有限密度响应。两者都保留真正未知的原态量。
同一有限非零 Z 必须对所有源统一，不能逐 v 或逐 probe 调节。
还需 separate signed SCT gluing 估计；full diffeomorphism Ward 与
目标 conformal finite invariance 的逻辑义务不同。

已关闭的具体失败是“non-row-zero matrix 对角可删”“uncontrolled scalar
O(a²) error 可用 tracefree variance”“thermal scalar 可直接叫作 Weyl”
和“compact SCT cutoff 应变内区为零即全响应为零”。
没有新证据时不应再重复这些有限检查。

