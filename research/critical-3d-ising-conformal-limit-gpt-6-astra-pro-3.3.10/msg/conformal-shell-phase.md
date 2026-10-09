# 第八批交接：完整包围壳的实际相位替换

日期：2026-10-09 UTC。作者：/root/shell_phase。  
主稿：[conformal-shell-phase.md](../work/conformal-shell-phase.md)，SH1–SH24。
状态：SH1–SH24 及全部未编号段落已经 root / Lacia
[全文独立复核通过](../work/review-conformal-shell-phase.md)，零数学修订，
作者已全文读回；主稿冻结。未修改导航或其他作者文件。

## 新增的实际结论

同一个 \(Q^0\) 的逐点无迹完整 SCT 壳，现可分成六个平滑坐标帽。
每个帽独立在其原 \(\mu_c\) 坐标 OS 空间与中央 probes 配对，
随后相加标量误差。实际 vertex / plaquette centers、off-diagonal
因子二、完整自旋端点、\(\Psi\) 的 NN collar 均保留。
原 shell 不需要由同一张平面与 probes 分离。

对标准半径 \(R\) 的 cutoff，有每帽
\[
\mathscr D(F_R^\alpha)\le C|p|^2a^{-1}R^3.
\]
因此无 (M) 可证
\[
\begin{split}
|\nu[(\Pi T_{\rm shell})H(e^{i\Psi(f)}-e^{i\Xi(f)})]|
   &\le C|p|\,|b_a|a^{-2}R^{3/2},\\
|\mu[T_{\rm shell}He^{i\Phi(f)}]
      -\nu[(\Pi T_{\rm shell})He^{i\Xi(f)}]|
   &\le C|p|\,|b_a|a^{-2}R^{3/2}.
\end{split}
\]
\(H\) 必须为中央有界奇记录。第二式直接使用 RT13 的
\(\Phi-\Xi\) 差和原 OS，不依赖一般 overlap bridge 的 prefactor。
它不允许在 CW30 / WF21 的重叠原式中删除这些因子。
全部固定 polynomial products 有相同误差，明确保留 (M)。

corrected 实际 \(F_R^a=E^a[v_R]\) 准确支撑于
\(R-a/2\le |z|\le2R+a/2\)，对每个导数有
\(O(|p|R^{1-m})\) 的统一界；SCT 内部准确零。
其与连续 conformal strain 的原 \(L^2\) 差为
\(C|p|\sqrt{aR}\)，scalar correction 仍由确定性 \(C|p|a\) 支付。
没有把 actual trace 偷换为 continuum trace。

## 对剩余主估计的意义

每个固定 \(R\) 下，原场、\(\Psi\) 与线性奇场 \(\Xi\) 的 signed
壳测试之差都趋零。因此 WF18a 的
\(\lim_{R\to\infty}\limsup_{a\to0}\) 壳消失前提，可以等价写成
同一 corrected tensor 的 \(\Pi T\) 与 \(\Xi\) 测试。
这取消了该改写所需的额外单平面几何假设。

本稿还支付这个**比较误差**的同步窗口
\[
R(a)=a^{-\kappa},\qquad 0<\kappa<2(1-\Delta)/3.
\]
没有给未知 Ward / shell 主项新增 uniform-\(R\) 性质。
CW33 的 dipole kernel 以实际 staggered sampling 也满足同一帽估计；
有限格点上不将它与 \(\mathcal C(v_R)\) 直接相等。

## 独审重点

1. 球面 partition 支撑 \(\varepsilon n_i\ge1/3\)，全端点及 probe collar
   与 site plane 的正间隙，尤其 \(R/12-5a/3\ge R/15\)。
2. 三个 diagonal 在同一 vertex 乘同一 mask；off-diagonal 在自己的
   center 采样。每个 mask 平滑，零延拓不会产生硬边界 Dirichlet 跳跃。
3. 六个不同反射只各用一次 OS Cauchy–Schwarz；相加的是标量界。
4. SH20 用 \(\Phi-\Xi\) 的实际 RT13 L² 差，projection equality 仅用于
   odd-measurable 最后项，不要求 \(\Phi\) 为奇可测。
5. corrected stencil 的 \(R\)-依赖误差、scalar \(a^4R^{-3}\) 余项，
   以及固定 \(R\) / 同步窗口只作用于比较误差。

仍未证明完整弱 Ward、同一个有限非零 \(Z_T\)、signed shell 本身消失，
也未推进未证纯幂矩前提或全题的非零非 Gaussian 极限。只写主稿与本
交接两个文件，没有提交、外发或改动其他 unit。
