# 第三批交接：真实环流的裸双线性张量与非线性余项

日期：2026-10-09。分支 /root/exchange_stress。
主稿：[work/loop-action-response.md](../work/loop-action-response.md)。
独立主体复核：[review-loop-action-response.md](../work/review-loop-action-response.md)。
新有限核验：[脚本](../check/loop_action_response.py)、[精确结果](../check/loop_action_response.json)。

## 本批新闭合的实际模型结论

1. **真实铁磁参数积分。** 正反 plaquette 置换的对数 RN 差
   \(D_p=\Delta_p^+-\Delta_p^-\) 是两条实际 pairwise ferromagnetic 路径
   \(K+s\Delta_p^\pm\) 的零参数切向量之差。完整 RN 响应等于两条缺陷态路径上的协方差积分 (L4)。
   中间态的外部边缘乘以 \(z_{s,\pm}/\mathbb Ez_{s,\pm}\)，不能用端点边缘不变删去它。
2. **严格的局域非线性障碍。** 固定这个 core 条件路径并保留原外部边缘，
   唯一外部反项为 \(-\log z_{s,\pm}(A)\)，模参数常数。
   其正反切向差含反射奇、循环偶的非零外壳函数 \(C(A)\)，不可能只为外壳双自旋作用；
   Walsh 展开必含至少四次的偶项。
   对实际可实现外场 \(A=(4,2,0,0)\)，
   \[
   C(A)=\frac{8\beta(e^{2\beta}-e^{-2\beta})^3}
   {4e^{-6\beta}+5e^{-2\beta}+3e^{2\beta}+3e^{6\beta}+e^{10\beta}}>0.
   \]
   有限能量给实际原态中 \(\|S_p-D_p\|_2\ge\kappa_\beta p_\beta^8\)，
   以及一个明确外壳事件的非零配对。这对每个有限 \(\beta>0\) 成立，包含 \(\beta_c\)。
3. **明确的裸双线性候选。** (L17) 定义
   \(Q^0_{ii}=\beta[1-\sigma_{x-e_i}\sigma_{x+e_i}]/2\)，
   非对角在真实 plaquette 中心取
   \(Q^0_{ij}=\beta(\sigma_{x+e_i}\sigma_{x+e_j}-\sigma_x\sigma_{x+e_i+e_j})/2\)。
   对任意紧支撑 smooth 流函数 \(h\)，真实能量切向量准确满足
   \(\mathcal D_a(h)+T_a^0(e^a[h])=0\)，逐配置成立。
   对角顶点、非对角半格中心、完整对称收缩的二重计数和 \(1/(2a^2)\) 均已单独核对。
4. **无条件应变一致性。** 本批 root/reflection 的
   [对角补充](../work/diagonal-shear-variance.md) 与
   [独立复核](../work/review-diagonal-shear-variance.md) 给全部逐点无迹 signed tensor 的方差预算。
   两个应变的迹分别为离散与连续散度，逐顶点都准确为零；差分系数平方和为 \(O(a)\)。
   因而 (L21a) 为实际原态中的无条件 \(L^2\) 界 \(C_h\sqrt a\)。
   旧 (L21) 的 bubble 预算作为历史路径保留，其未支付 bump 前提现已不再阻碍应变替换。

## 现在唯一明确剩余的混合项

设 \(S_p=e^{\Delta_p^+}-e^{\Delta_p^-}\)，
\[
\mathcal N_a(h)=\frac1{2a^2}\sum_p h(ap_{\rm center})(S_p-D_p).
\]
则准确有 \(\mathcal A_a(h)+T_a^0(e^a[h])=\mathcal N_a(h)\)。
在第二批统一连续 Schwartz 矩条件 M 下，对任意固定重叠源乘积 \(F_a\)，
\[
\left\langle[\mathcal P_a(v_h)-T_a^0(e(v_h))]F_a\right\rangle
=-\langle\mathcal N_a(h)F_a\rangle
+O\!\left(a^2+b_a^2a^{-3}+\sqrt a\right).
\]
所以本分支真正未闭合的是原模型上这个**已给出具体函数**的宏观混合估计，
或其不消失部分及明确的重整化。局部外壳下界不能证明宏观固定源下不消失；
无条件 \(L^2\) 应变小量也不证明归一化源的矩条件 M。
没有取得完整 Ward、SCT、应力非零性、极限唯一性或非高斯性。

## 复核、来源和接续

有限脚本已通过：625 个条件外场、1875 个对称性检查、10 个二次循环轨道、10 个中间配分函数，
以及 24 个周期五格代数配置与 3000 个离散散度检查。
它们检查公式和因子；临界量化结论由正文的解析式、有限能量及所链接实际方差定理承担。
没有从有限温度点枚举外推临界 Ward。

本分支另完成 [shear §§4–6 独立审查](../work/review-shear-spectral-estimate.md)，
确认正负 Hausdorff 尾、固定好第三频率后的联合代表、双 alias 与两个指定法向的接触消失。
主稿已补明 \(H\) 的偶性来自交换坐标，审查闭合。

接续应优先针对 \(\langle\mathcal N_a(h)F_a\rangle\) 寻找混合估计：
若用参数积分，保留实际缺陷态；若固定外壳，保留多自旋反项。
不要把平稳性、外壳端点不变或逐点形式线性化当作这一步的证明。
本分支没有发布、提交或改动其他 unit；本批文件交 root 合并，至此冻结。
