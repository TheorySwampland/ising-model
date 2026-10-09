# 第七批：原保留自旋的有限宏观几何输运

作者：/root/retained_transport。日期：2026-10-09 UTC。基线 `c7096116896b587e2d19d4882a231cc704618627`。主稿：[retained-finite-transport.md](../work/retained-finite-transport.md)，RF1–RF33；已经 /root/spectral_boundary [全文独审通过](../work/review-retained-finite-transport.md)，作者已全文读回，无未修数学问题。批准来自解析重建，不依赖有限 checker。

对每个紧集外恒等的保体积光滑 F，固定 odd fundamental cells 的交叠矩阵在一个**准确 F-不变的有限胞并集**上双随机。完整有限 Hall 证明给有限支持 odd-spin permutation π_a，对全部实 a 有 sup_x|aπ_ax−F(ax)|≤C_F a。粗糙 matching 源不作平滑假设：原态 SD11–12 给全部固定 Lp 的 Ξ_a(f)∘P_π−Ξ_a(f∘F)=O(|b_a|a^(−3/2))，包含任意固定 Schwartz f，误差本身紧支。

真实奇边缘 RN 保留全部 log cosh 星差，准确方向为 R_π=exp{K(P_(π^−1)ω)−K(ω)}。其密度可能随 a 膨胀；所有估计先准确换回原态，未假定密度一致 Lq、保律或 RP。得到无 M 的有限特征响应

\[
 \mu[e^{i\Phi_a(f\circ F)}]-\mu[e^{i\Phi_a(f)}]
 =\nu[(R_\pi-1)e^{i\Xi_a(f)}]+O(|b_a|a^{-3/2}).
\]

同阶乘积版本保留原 M 以及 ε_a 有界，先做准确换元，再用 Lp 误差和 Hölder。FT 正参数 s 使用 F_(-s)，并未混淆 RN 的反向配置与测试密度的负时间。

偶子格可独立匹配，补为完整原两色置换。实际原成对能量 RN 满足 ΠR_full=R_odd；完整 cosh 消元逐因子核对。真实改变律的条件均值 Ψ^π 也已给出，拉回后准确等于 Π[Φ∘P_full]，因此 Ψ^π−Ξ 在 ν'=P_π*ν 下同阶受控。**不能**换成原条件均值函数 Ψ(ω')。有限有理检查验证了这一区别，全部 64 个所测 odd records 的旧 predictor 均不同于正确变形 predictor。

新的明确限制：若等权格点双射一致 o(1) 逼近一个紧集外恒等的 smooth F，格点计数/Riemann sums 强迫 F 保体积。非volume F 甚至有 δ_a≥c_F−Ca 的严格障碍。因而一般压缩型 SCT 不能由这一 uniform-permutation 机制实现；这不限制加权源或已有辅助变量流。另未从独立匹配获得参数可微性或群律，不能直接微分出 Ward。

源记录：Hall 1935 原论文已读并保留自足增广证明；Lax 1971 只有出版社 metadata/abstract 可读，未采用其未读 theorem。原 unit 的 RT13/SD11–12/FT15 均 pin 到 Git blob 并明确采用范围。新 exact check [retained_finite_transport.py](../check/retained_finite_transport.py) 一次运行 PASS，检查 4096 状态、12293 RN/cocycle/矩项、192 odd marginal 项、1344 变形条件矩项、128 predictor 项和 127 Hall 子集；不把有限检查当作临界几何证明。

尚未闭合：同一个 finite nonzero Z_T 的原 retained mixed Ward cancellation、RN 响应消失、压缩方向实际自旋构造、SCT 协变及完整非高斯标度极限。当前结果是真实 finite-volume-preserving transport 的构造与全部标量桥，不是最终共形结论。
