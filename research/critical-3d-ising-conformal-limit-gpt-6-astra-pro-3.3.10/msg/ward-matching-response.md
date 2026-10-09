# 原应力两腿响应的 Wick 消去与必需连通融合

Unit：Ising 3.3.10，第九批。作者：/root/ward_match。  
读取基线：96ba7624f113684ccb593facf70e3261f019304d。  
主稿：[WM1–WM30](../work/ward-matching-response.md)。  
首次 WM1–WM30 审查冻结 blob：9938152aa84e2c00e06f40b2ca6fae4f2fb65a5c。  
状态：WM1–WM30 全文及 WM31 单独补充均经 shell 分支非作者复核通过；
作者已全文读回原审查和完整补充 §8，数学内容冻结。

## 1. 已证明的归约

只在原 mesh 集假设一个非负 bump 的归一化二阶矩界 \(\mathfrak M\)，同一 actual \(Q^0\) 对两条物理平滑外腿的所有 Wick 收缩满足

\[
 |\mathsf W_a(E;f,g)|\le C\mathfrak M^2 a^5/b_a^2.
\]

对原题 \(b_a=c a^{3-\Delta}\)，其为 \(O(a^{2\Delta-1})\to0\)。不换 mesh、不借点值纯幂、不借连续各向同性，也不使用 CG/SS 的已付重组。

完整 source-convolution 证明在 WM3–WM8：取整数盒 \(I_a\)，正二点函数与单 bump 给每个整数平移盒和的二阶界。两个平移盒之间做 Cauchy–Schwarz，正项逐位移计数得到

\[
 \sup_{w\in\mathbb Z^3}
 \sum_{|u-w|_\infty\le\lfloor1/a\rfloor}G(u)
 \le \mathfrak M a^3/b_a^2.
\]

这使连续确定性卷积

\[
 F_{a,f}(z)=b_a\sum_u G(u)f(z-au)
\]

的每个固定 \(C_b^k\) 范数统一于全空间 \(z\) 控为
\(C_{k,f}\mathfrak M a^3/|b_a|\)，原题为 \(O(a^\Delta)\)。该插值只作用于平滑源，不在非格点处定义自旋。

## 2. 精确剩余矩阵

WM12–WM17 把物理第四矩准确拆成真空、Wick 和连通部分，重复标签没有删去：

\[
 C_a(r,s;f,g)=\operatorname{Cum}_\mu
   (\sigma_r,\sigma_s,\Phi_a(f),\Phi_a(g)).
\]

真空项由 vertex 上的逐点 trace zero 与原格点 cubic symmetry 消去。对角连通矩阵为

\[
 -\frac\beta2\left[
 C_a(x-e_i,x+e_i)-\frac13\sum_k C_a(x-e_k,x+e_k)\right],
\]

非对角为

\[
 \frac\beta2[
 C_a(x+e_i,x+e_j)-C_a(x,x+e_i+e_j)].
\]

对角保持原 vertex；非对角保持原 plaquette center，后者的两对 endpoints 具有同一 midpoint。Wick 对应项中对称函数
\(F_f(z+h)F_g(z-h)+F_g(z+h)F_f(z-h)\) 的一阶相对导数为零，故真实 \(O(a^2)\) Taylor 余项配合两腿 \(O(a^\Delta)\) 给出原 raw 求和尺度 \(a^{2\Delta-1}\)。

没有把这个中心取消解释为自旋差分的微观 Taylor 展开。

## 3. 一个具体非零 Ward witness

在另假设题面 \(S_2=|x-y|^{-2\Delta}\) 的两点矩极限与同一个有限非零二腿 Ward 幅度 \(Z_T\) 后，WM22 必迫使上述连通矩阵的有符号配对收敛到 \(-\mathcal B_v/Z_T\)。

取非负非零 \(f\) 支持于 \(B_{1/8}(0)\)，\(g\) 支持于 \(B_{1/8}(4e_1)\)，令 \(v=e_1\chi\)，\(\chi=1\) 于 \(B_{1/4}(0)\)，零于 \(B_{1/2}(0)\) 外。于是

\[
 \mathcal B_v(f,g)
 =2\Delta\iint f(x)g(y)(x_1-y_1)|x-y|^{-2\Delta-2}\,dx\,dy<0
\]

且 WM25 有明确严格下界。实际 strain 位于与两探针分离的 annulus。非零源响应由目标两点核计算，未借普通应力接触正数。

对应规范化连通差分 \(a^{-2\Delta}\mathfrak C_a\) 在该 annulus 的角向通道必须至少具有 \(a^{3-2\Delta}\) 的绝对积分和 supremum 预算；其有符号配对的目标值仍是共同 \(Z_T\) 所约束的未知量。

WM29–WM30 给一个排除准则：若该相对位移的规范化连通核有统一偶 \(C^2\) 延伸，或偶 \(C^{1,\alpha}\) 且 \(\alpha>2-2\Delta\)，则该通道也趋零，与上述条件 Ward witness 不相容。plaquette midpoint 上的 \(h=0\) 仅是延伸的值，不是非格点自旋。

## 4. 接续边界

- 单 bump 界本身仍未证；全实 mesh 的两点矩收敛如果建立，则在充分小 mesh 自动给该界。
- 连通融合非零需要上文的目标两点极限与二腿 Ward；当前并未证明其中任何一个。
- \(a\)-依赖近对角融合非零不自动给某个固定 Schwartz 测试的极限非 Gaussian；还须控制融合与场极限的交换。
- 原题只要求远离 coincidence 的光滑性，不包含 WM29。排除过强近对角闭合不是原题反例。
- root 告知 shell 分支已独立发现相关两腿机制后，任务分为：本稿保留任意 mesh 的完整两腿证明及非零 witness；shell 分支推进全固定外腿和 SCT \(R\) 预算。首次告知前两支未互读。后续交叉复核应披露这一互通，按完整推导重建。
- 已全文读 AGENTS、ENTRY、input/problem、input/README、open-estimate §14、CW、CG、SS 和 moment-transfer；完整截断显示已补读。未读 AGENTS2 或其他 unit，未采用新的外部论文。
- 没有新增数值试验或重跑旧 checker。仅核对新稿 WM 标签、Markdown 相对链接和数学 display delimiter 的完整性，不能把这些结构检查当解析复核。

建议独审集中核对：WM5 任意平移盒计数与原 mesh 保持；WM7 全空间卷积；WM11 真空；WM15–WM16 两种实际中心及因子二；WM25 源积分符号与下界；WM28–WM30 融合规范化及非 Gaussian 边界。

## 5. WM31 独立追加与审查边界

原冻结 WM1–WM30 版本 9938152aa84e2c00e06f40b2ca6fae4f2fb65a5c 已获
[shell 分支全文非作者复核](../work/review-ward-matching-response.md)通过，
无数学修订；作者已全文读回。

root 授权后单独追加 WM31：规范化连通 pair kernel 可先减去任意径向项
\(S_a(z,|h|)\)，该项允许随 mesh 与 source 变化，无任何统一幅度或径向
正则性要求。实际 diagonal 三对半距均为 \(a\)，plaquette 两对半距均为
\(a/\sqrt2\)，故径向部分在 WM16 每个真实中心准确取消。只有余项的角向
正则性需要满足原阈值，因而可以允许粗糙 scalar 融合同时严格定位
anisotropic Ward 义务。

WM31 不是原冻结版本的一部分，已在 45778c235dd7a2cd8ead7876758f9acd9ed07f2c
版本获得审稿人明确追加复核通过。按审稿意见，scalar 项仅需在实际正半距定义，
不要求 S_a(z,0) 或 U_a(z,0)，仅 V_a 的零点余项有界。作者已完整读回补审，
随后只更新状态和来源段落。它不改变物理张量、不假设原核各向同性，也不借
scalar trace 消去未知 spin-2 融合。

最终主稿冻结 blob：e1ae97ef5265ca174a2da040232b3f767c233050。


## 6. SC 非作者复核交付

已完成 [SC 全文及补充独审](../work/review-shell-cancellation-response.md)。
原 SC1–SC30 显示证明通过，随后 SC31 采用 WM 平移盒论证，去掉核心
SC9–SC27 的 MMS 依赖。补审发现 arbitrary-bump transfer 不应给粗网格
统一界；作者已改为固定充分小原 mesh 子集 A1，并应 root 要求同步
SC2 后说明。该量词修订如实保留，所有渐近幂次和分区因子不变。

独审为核实原 SC 历史证明与可选 SC28–29，独立打开
https://arxiv.org/html/2404.05700v2 的模型 (1.1)–(1.3)、norm convention、
footnote 1；MMS 确为原 NN 模型在所有 β>0 的不等式。另全文读
bubble-from-spin-normalization，读 SH1–SH13、WF§5、special-conformal-flux
§§1–6 的实际采用范围。该 MMS 来源不成为 WM 主证明的新前提。

SC31 是本作者先前 WM 论证的明确复用；本次补审检查的是其适用范围。
WM 的独立数学重建由 SC 作者及 root 另行完成，未将本人的应用读回
伪装成新的独立发现。
