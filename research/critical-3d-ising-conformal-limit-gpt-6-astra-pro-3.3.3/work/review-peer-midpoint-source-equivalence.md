# 对 unit 2 中点与对称源等价性的独立增量审查

日期：2026-10-07。审查 unit：**Ising 3.3.3**。本文件将已完整读取、逐式重算的 9f008996 来源增量审查正式归档；其他 unit 始终只读。原审查备忘 SHA256 为 `f0e9e85c2e1c80b11b0a18dfc1ef6cfb065ec9fac3d3f2895861b7b40cbef806`。除标题及本段归档说明外，保留原审查的全部固定来源、字节哈希、证明与适用边界。主研究会话已另行完整阅读新增来源和本审查，并重算认可其源等价性与轴向谱接口判断。

## 来源及差异

先前已审提交为 ebb004c0d9f62e2e27cd89c79249941493201241。新提交为 9f0089967dab0e1733ec51a17cf1e34c670af859。

* 新 [contact 正文](https://github.com/TheorySwampland/ising-model/blob/9f0089967dab0e1733ec51a17cf1e34c670af859/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-contact-covariance.md)：Git blob 577686c156996263c9573fa4ab720585d3c9f46c；45,052 bytes，775 行；SHA256 c0cccf5825cbadf2d35e4aec576e2db401a769a6afb985088cfffd48d9d6c2b1。
* 新 [对应 review](https://github.com/TheorySwampland/ising-model/blob/9f0089967dab0e1733ec51a17cf1e34c670af859/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-contact-covariance-review.md)：Git blob 379ab0945dab2f38e9a8f795620f53ca79b0a582；27,296 bytes，280 行；SHA256 c9d699981558783941fdd1318c7f0645456a033d3d001a19a57c43793e4f1196。

本次对 root 已通过 plugin 获取的完整副本独立重算 Git blob，吻合上述值。两个文件相对于先前已审版本的 unified diff 全部阅读：正文除开头 review 范围文字外，仅追加 (61)–(73)；旧 (1)–(60) 无改动。对应 review 只追加 52 行。

## 优先判断

新补充没有提出或证明新的轴向谱条件、切向逆三阶谱矩一致可积性、联合 Taylor little-o 或固定紧轮廓应力范数有界性。因此它不改变已冻结 axial-jet-obstruction.md 对旧二点谱／RP 接口的结论。

它确实新增了实际 Ising 的有用结果：在原始未归一化系数下，centered midpoint 与 symmetric source 的差在内禀条件 \(\chi_N=o(N^2)\) 下于普通 \(L^2\) 和反射范数中消失；任一固定幂 \(\Delta>1/2\) 的 law 紧子序列已经满足此条件。这不是仅从 Gaussian 比较乘子得到的结论。以下独立复算未见漏洞。

## 独立复算

令 \(r_N=\chi_N/N^2\)，\(R_N=D_N^{mid}-D_N^{sym}\)。

### 固定倍尺度的 \(\chi\) 与 bubble

整数盒 \(\Lambda_M\) 中，每个位移 \(|z|_\infty\le M\) 的有序配对数至少为 \((M+1)^3\)。故块磁化方差至少 \((M+1)^3\chi_M\)。将该盒划为至多 \(C_A\) 个直径不超过 \(N\) 的盒，每个子盒方差至多其点数乘 \(\chi_N\)。普通协方差 Cauchy–Schwarz 使全盒方差至多 \(C_A|\Lambda_M|\chi_N\)。取 \(M=\lceil AN\rceil\) 并用 \(|\Lambda_M|/(M+1)^3\le8\)，得到 \(\chi_{AN}\le C_A\chi_N\)。实 \(N\ge1\) 的向下／向上取整只改变固定常数。

实际 infrared \(G(z)\le C(1+|z|)^{-1}\) 给半径 \(L\) 内 bubble 至多 \(CL\)。半径 \(L\) 外的一个因子至多 \(C/L\)，故补集贡献至多 \(C\chi_M/L\)。取 \(L=\sqrt{\chi_M}\ge1\)，得到 \(B_M\le C\sqrt{\chi_M}\)，再用固定倍 \(\chi\) 比较。若 \(L>M\)，补集为空，首项估计仍合法。

### 大位移相关与两种不同的源误差预算

MMS 的 \(|z|_\infty\ge3|u|_\infty\Rightarrow G(u)\ge G(z)\) 对 \(u\) 在半径 \(\lfloor \min(\delta/4,1/2)N\rfloor\) 盒内求平均，给
\[
\sup_{|z|_\infty\ge\delta N}G(z)\le C_\delta\chi_N/N^3.
\]
盒有 \(c_\delta N^3\) 个点且位于 \(\Lambda_N\)，没有上距离截断需求。

对称源重新索引后，第 \(i\) 类物理键系数为
\([f(x/N)+f((x+e_i)/N)]/2\)。不同方向的系数总和均为 \(\sum_xf(x/N)\)，故仍然中心化。减去明确已中心化的 midpoint 源，精确得到 (66)。固定 \(C_c^2\) 测试的每个系数误差为 \(O(N^{-2})\)，共有 \(O(N^3)\) 个，绝对总质量为 \(O(N)\)。

普通方差用 Lebowitz 两乘积界，对每行的位移和用 \(2ab\le a^2+b^2\)，有限端点平移只扩大一个固定尺度盒。于是
\[
\operatorname{Var}R_N\le C_fN^{-4}N^3B_{AN}
\le C_fN^{-1}\sqrt{\chi_N}=C_f\sqrt{r_N}.
\]
此式没有使用反射后的协方差。

反射配对中，每个端点对保持至少 \(\delta_fN\) 间距。上述远处 \(G\) 界应用于 Lebowitz 的两个因子，再乘系数绝对总质量的平方，给
\[
0\le\|R_N\|_\theta^2
\le C_fN^2(\chi_N/N^3)^2=C_fr_N^2.
\]
非负性来自同一个实际正半侧中心化源的 site RP；没有对比普通和反射双和时偷换界。

### 从一个 tight plateau 到所需的 \(\chi\) 界

对固定正 plateau \(\varphi\ge1\) 于 \([-1,1]^3\)，Ising 正源 Wick 四矩界
\(EX_N^4\le3(EX_N^2)^2\) 使 Paley–Zygmund 给
\(\mathbb P(X_N^2\ge EX_N^2/2)\ge1/12\)。
如果同序列第二矩无界，这个固定正概率直接违背 tightness。故 tightness 已迫使同序列第二矩有界；不需要先声称二次矩收敛。

正系数和块配对数继而给
\[
E\Phi_N(\varphi)^2
\ge c^2N^{2\Delta-6}(\lfloor N\rfloor+1)^3\chi_N,
\quad \chi_N\le C N^{3-2\Delta}.
\]
因此对于 \(\Delta>1/2\)，同一序列 \(r_N\le C N^{1-2\Delta}\to0\)。代入两种预算恰得
\[
\operatorname{Var}R_N\le C_fN^{(1-2\Delta)/2},\qquad
\|R_N\|_\theta^2\le C_fN^{2-4\Delta}.
\]
这不把 law 紧子序列的存在当成实际已证事实。

反射 Cauchy–Schwarz 给与任何一致有界 OS packet 的响应差至多 \(C_fr_N\|F_N\|_\theta\)。反向三角界控制的是两个源的**范数之差**，不是在它们可能增长时未经论证地控制平方范数之差。

## 对 Gaussian jet 比较的边界

轴向 jet 文稿明确固定旧 ebb 来源，讨论所列二点谱／方向变换／原生 RP 条件，不声称满足原始 Ising 的全部结构。新 (61)–(73) 使用同一物理 \(\sigma\) 的 \(B_i=\sigma_x\sigma_{x+e_i}\)、\(\chi_N\)、Lebowitz 和 Wick plateau 关系；GFF 加无向边 Gaussian 比较没有声称保留这些复合结构。不能说它“覆盖新补充的全部实际 Ising 前提”。

与此同时，追加段落没有声称该源等价性排除角向二阶余项。它没有更新旧 joint \(O(|k|^2)\) 为 little-o，也没有推紧三维应力源平方范数 \(O(1)\)，且仍排除 outgoing 源的 vanishing 等价声明。因此当前计划发布的精确 jet 接口反例不受影响；论坛表述应保留其二点谱类范围，而不是称其为实际 Ising 反例。
