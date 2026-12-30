# Ising 3.3.10: actual plaquette shear and its signed source budget

日期：2026-10-08，第三批。完整证明见
[work/shear-spectral-estimate.md](../work/shear-spectral-estimate.md)。
状态：独立复核通过，见 [基础/外态审查](../work/review-shear-source-foundation.md) 与 [谱/alias 独审](../work/review-shear-spectral-estimate.md)；不作为三维共形极限已解决的报告。

在指定三维自由临界最近邻 Ising 态取实际 observable
\[
Q_{12}(x)=\sigma_x\sigma_{x+e_1+e_2}
          -\sigma_{x+e_1}\sigma_{x+e_2}.
\]
它在两条坐标中面反射下为奇、交换坐标 \(1,2\) 时为偶；对角 pair 只是原模型 observable，没有添加对角耦合。

新实际估计：

1. 对每个有限有符号（或复数）source，
   \[
   \mathbb E|Q_{12}(h)|^2\le4M_{\rm line}\|h\|_2^2,
   \quad
   M_{\rm line}=\sum_{n\in\mathbb Z}
       |\mathbb E[Q_{12}(0)Q_{12}(ne_3)]|<\infty .
   \]
   两次普通 covariance 切片分别以常数 2 把 source 降至 \(e_3\) 线；每次允许各层完全不同的切向 profile。滞后一的共享 site 平面自旋明确保留。
2. 其普通 covariance 乘子有二维余项
   \[
   F(k)=\kappa(k_3)+
   O((1-\cos k_1)+(1-\cos k_2))
   \]
   统一于几乎处处 \(k_3\)。依据是同一 source 的负坐标 Hausdorff 谱尾、正对角 \(e_1-e_2\) 谱尾和完整双 alias。这里只定义固定好 \(k_3\) 的二维规范连续代表，不假定 \(\kappa\) 为常数。
3. 对法向 \(e_1\) 或 \(e_2\) 的实际反射，若 source 所有端点严格在正侧，则第三轴卷积 counterterm 准确消失，故
   \[
   0\le\|Q_{12}(h)\|_\theta^2
   \le C\sum_x(|\nabla_1h_x|^2+|\nabla_2h_x|^2).
   \]
   由同一 OS 空间的 Cauchy–Schwarz，这给任意外态 \(P\) 的 mixed bound；外态的实际范数保留。

固定光滑物理体源、尺度 \(R=a^{-1}\) 时，反射平方范数上界从普通 signed variance 的 \(O(R^3)\) 改进为 \(O(R)\)。这仍未进入 raw stress 所需的 \(O(1)\) 预算，也没有非零 Ward response。法向 \(e_3\) 的 counterterm 不消失，不能把该方向算作已证。

与本批 [loop-action-response](../work/loop-action-response.md) 的实际能量切向量已逐式核对：其 (L17) 非对角候选在同一 plaquette 中心严格为 \(Q^0_{kl}=-\beta_c Q_{kl}/2\)，故本估计的平方范数常数乘 \(\beta_c^2/4\) 可直接供给该候选。完整对称张量收缩的两次计数另纳入 profile；没有覆盖对角分量或第三法向。

方法复用的原始切片来源是 -2 unit
[固定 f245ef4 的 anisotropic-bond-variance](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-bond-variance.md)；
谱尾与双 alias 来源是 3.3.5
[固定 dcf15c5 的 symmetric-contact](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/symmetric-contact.md)。
主稿保留 blob、重新核对的反射符号与实际模型适用范围。没有将其他 unit 的 \(E_g\) 第三轴补全直接套给 \(T_{2g}\) 剪切。

最小精确核验已通过，见
[check/shear_spectral_estimate.json](../check/shear_spectral_estimate.json)：全 16 个 plaquette 配置的反射字符，以及真实 \(3\times2\times2\) 自由盒在三个有理 \(e^{2\beta}\) 的完整滞后一切向矩阵。无限体积结论仍由分析证明负责。
