# 52d694c8：新热核证书、边界剩余量与实际键源的定向只读核查

日期：2026-10-07。读取固定在 main 提交 [52d694c8b02206c991d8d7483f129b8eeddcbb41](https://github.com/TheorySwampland/ising-model/commit/52d694c8b02206c991d8d7483f129b8eeddcbb41)，tree 为 26904c06ece3cefc0dfe868f48223c363ff3e292。新增数学批次为 3.3.4 的 [7fee7cce76e27214e326c8f4589b62c7c5a0d832](https://github.com/TheorySwampland/ising-model/commit/7fee7cce76e27214e326c8f4589b62c7c5a0d832)；其后续记录提交是本次固定头。相对本 unit 最后数学提交 3cbe7cc46e65b8c0efa3aa0413e632a5ba999472，完整树有 32 个变化文件，均在 3.3.4；没有本 unit、根规则或删除变化。

本次针对可能影响已有 LP／LCF、Gaussian 源预算和 AJ 的内容分工阅读全文。其他 unit 仍只读，结论按实际推导和前提判断。本记录不整体认证这 32 个文件，也不将新状态中的全部引文自动视为已经审查。

## 1. 固定来源与实际阅读范围

下表所有路径均位于该提交的 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/。通过 GitHub plugin 获取原文并核对 Git blob。root、audit_old_unit、audit_native_reflection 指本 unit 本轮的三个审读角色；peer 原稿自身的作者／reviewer 另保留原归属。

| 文件 | 固定 Git blob | 本次实际范围 |
|---|---|---|
| output/status.md | 8c1dcfa757c9fc0bf16d0cb1fd3d05b87b972617 | root 读第 1–160 行及完整 §§15–19；只作导引，不替代正文 |
| work/deletion-clock-bridge.md | 7d90327b580c73606c0e26f1eb117a8def5c0706 | root 全文 357 行；独立重算矩阵与热核步骤 |
| work/review-deletion-clock-bridge.md | 4c00ed82b57cb98faa34b4aee96f63d3133eb000 | root 全文；历史来源重建的范围按本记录 §2 限定 |
| work/gaussian-linear-heat.md | 69d3fdd2268db928b815f1b003e0f630e01c5d3d | audit_old_unit 全文；独立重算 §§2–6 的新完整 Gaussian 源证书 |
| work/review-gaussian-linear-heat.md | c4191e076ea3fecee0afc8f92a068d372736a71d | audit_old_unit 全文；未另行追认 §7 的历史 lifetime 来源链 |
| work/boundary-quadratic.md | 680d75e9ec0f6112f7c2bdabb0d48bf55a497f6a | audit_old_unit 全文；重算低消元度类别、树身份及复制预算 |
| work/late-boundary-refresh.md | b59b3e00ab4e84298649a11f9ba4a9ff4bf0d0c7 | audit_old_unit 全文；重算真实边缘权、signed Gram 差和增广接触量 |
| work/review-late-boundary-refresh.md | c18a456213d0b0d85b5d758801a11274823d96fb | audit_old_unit 全文 |
| work/bond-reflection.md | 9250bef99e6f643d1383f02c151a04bd655f815d | audit_native_reflection 新旧全文 diff；数学正文逐字节未变 |
| work/hq-audit.md | a23aaaf5cb9f570ecd89b10fbfd34eeb1c19eab7 | audit_native_reflection 全文并重算 H21 等新源步骤 |
| work/late-hq-refresh.md | be85acb313594a3706b1e57b9877c7eabec54c76 | audit_native_reflection 全文；中点增量范围另核实际来源 |
| work/bond-source-limit.md | b8e7e4b9bc294fa1e0ec56ccbea4bb8d33601277 | audit_native_reflection 全文并重算实际协方差与谱质量界 |
| work/review-hq-audit.md | bd1847844f1d4ac5b59374c0ec1dfb45111e2fab | audit_native_reflection 全文；该 review 自身仅独审 H21–H26 |
| work/review-bond-source-limit.md | f43388556f15b5828309d4459555a691eb23d8bb | audit_native_reflection 全文 |

旧 bond-reflection 固定于 ebb004c0d9f62e2e27cd89c79249941493201241，blob 为 73ad69adb4c941fdcd623bc95f6d8df875e08a27。完整比较只有标题后的 620 bytes 后继说明，行数由 460 增至 462；GFF Hessian 构造、反射正性及旧切片障碍正文完全相同。因此本 unit 已发布 [AJ](../../../../../../work/axial-jet-obstruction.md) 的固定来源没有被一个未审数学改稿替代。

实际键源所需 [3.3.5 Dirichlet 传递 DF1–DF29](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/dirichlet-fusion-transfer.md)，blob a51e8ffcc5823000693a74635c7f653fd8845463，本次由 audit_native_reflection 直接全文读取、重建 547 行，未以新 peer review 标签替代该传递。midpoint 增量的 [unit 2 固定来源](https://github.com/TheorySwampland/ising-model/blob/db4d44703309c9d88a38273b44e4dd55c9b21060/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-contact-covariance.md) blob 577686c156996263c9573fa4ab720585d3c9f46c，与 ebb 旧 blob b40f98171767a6d13992d307873b901de4184b8b 作完整 diff；原 (1)–(60) 正文未变，新增 (61)–(73) 直接全文读取并复算。这里没有再次全文审定全部旧 HQ 主稿和底层原始论文；已采用的早期实际输入按本轮既有审查归属。

Gaussian 热核 review 的绑定对象是较早的 17,854-byte 主稿 blob 027717836a25ecb834505be9463d38d9f2bd3f38。本次没有假定该旧未发布对象已经保存，也没有把它的 review 标签直接套到新正文；采用的是表中当前 18,052-byte 主稿的独立全文重算。Ding–Song–Sun v3 的 Corollary 1.3、式 (1.4) 及 Remarks 1.2/1.4 亦由该审读分支直接打开核对，所用为任意混合场相对零场的协方差上界，不是两组混合场之间的单调比较。

## 2. 新的线性热核证书：实际改进与仍缺的正缺口

### 2.1 静态证书的对象

对原非负磁源 w，记 V=⟨w,Gw⟩、F_x=(Gw)_x、u_x=√(w_xF_x)、ψ=u/√V，以及

\[
\delta=\frac{-\kappa_4(M(w))}{2V^2}.
\]

原源两电流删除的平均响应矩阵 A 是半正定且逐项非负的，满足 ⟨ψ,Aψ⟩=δ。这里 ψ 是完整原源向量；不能把带 cutoff 的 Rayleigh 商无条件等同于 δ。取辅助有限域上的正空间热核及非负 cutoff χ，令 P_t=χe^{-tH_N}χ。在 cutoff 支撑中 ψ_x²≥cN^{-3}，热核逐项上界给

\[
0\le(P_t)_{xy}\le Ct^{-3/2}\psi_x\psi_y,
\quad
0\le h_{N,\chi}(t):=\operatorname{Tr}(P_tA)
\le Ct^{-3/2}\delta_N.
\tag{52-H1}
\]

这是逐项正性比较，不是对 A 仅用 Hilbert–Schmidt 范数的平方根估计。

以原 F_xF_y 作为二点归一化，η_{xy}=Cov(M(w)²,σ_xσ_y)/(F_xF_y)，准确分解为

\[
h_{N,\chi}(t)=b_{N,\chi}(t)-\tfrac12\mathcal F_{N,\chi}(t),
\quad b_{N,\chi}(t)=V^{-1}\langle\chi u,e^{-tH_N}\chi u\rangle.
\]

其中 𝔽 是以 χ_xχ_y(e^{-tH_N})_{xy}u_xu_y/V 加权的 η。原几何 Dirichlet 预算给 b≥μ−Ct，μ=||χu||²/V≥c>0。因此

\[
\delta_N\ge c\,t^{3/2}
\left[\mu_{N,\chi}-Ct-\tfrac12\mathcal F_{N,\chi}(t)\right]_+.
\tag{52-H2}
\]

证书取 0<t≤1。缺口项是一次幂，确实改进了先经 purity 得到的平方型证书。deletion-clock-bridge 处理固定紧支撑原磁源及严格正平台；gaussian-linear-heat 将静态界扩展到完整 Gaussian 磁源及任意实 N。后者保持整个原 Gaussian 归一化，另直接控制完整尾部 Dirichlet 能量，不丢弃 Gaussian 尾后悄然更换 V 或 ψ。

这两个新证书均**未证明**某个固定 t>0 的括号在所有大 N 上有统一正下界。若得到该正下界，便可排除相应 Gaussian Γ 切线；若仅沿某子列得到，就只有相应子列结论。原稿清楚保留了全尺度与子列差别，也没有从热核局部界推出固定纯幂 F。

若 δ_{N_j}→0，固定 t 下饱和误差为 O(t^{-3/2}δ_{N_j})，随后 t↓0 才给 𝔽/μ 的极限 2。固定 N 先取 t↓0 时，η_{xx}=0 却给极限 0。这是保留次序的融合缺口，不是已经证明可交换的两个极限。

### 2.2 原源时钟中新重算的矩阵部分

deletion-clock-bridge 中初始源、D=diag√(w/F_0)、ψ 和 V_0 均保持固定。剩余协方差 B_j=DG_{A_j}D 满足 0⪯B_j⪯I；逐步差 R_j=B_j−B_{j+1} 逐项非负，**没有**被假定为半正定。其条件均值 S_j=E[R_j|𝔽_j] 才是 DSS 保证的半正定矩阵。准确压缩给 v_j、归一化跃迁 J_j 及其 drift，且 v_j≤Tr S_j≤1。B_k+Σ_{j<k}S_j 是正矩阵 martingale。

对满足 (P_t)_{xy}≤Kψ_xψ_y 的正平滑算子，逐项四指标展开给

\[
\|P_t^{1/2}R_jP_t^{1/2}\|_{\mathrm{HS}}^2\le K^2J_j^2.
\]

它允许 R_j 不定，并且没有维数损失。root 重算了这一步、trace 关系、矩阵 visit 重写，以及由已归属的 scalar lifetime 界推出的 Hilbert 空间 martingale 控制。对于 scalar lifetime 的原始退火第四缺陷 supermartingale、六阶 replica 身份和既有 visit exchange，本轮没有重新全文审定全部历史上游；保留 peer 正文和全文独审中的来源范围，不将读取独审等同于完成所有原始文献审读。

固定有限源的外盒极限先取，源灭绝步数统一有界；历史过程结论按原稿保持 finite-box limsup 形式。静态 (52-H1)–(52-H2) 由收敛的原自旋矩直接获得。矩阵正性、累计损失或平滑控制都没有证明原源下一步出现宏观损失的正概率。

## 3. 边界更新没有补齐宏观非线性预测

boundary-quadratic 在具体低消元度的双端类别及树上给出准确表达，并给一般复制图的面积指数预算。它没有把三维临界立方区域归入这些精确可解类别；多端区域仍是明确未证输入。

late-boundary-refresh 正确保留一般边界的剩余配分函数权 V_O/V_D，复算反射第四截断相关的 signed Gram 差，并将两个独立增广组件的交叠量联系到 R²h²。它没有把这种增广实验自动压缩成两条原物理电流的正缺陷，也没有省去 gluing 中的完整 V。所引用本 unit 的平方根接触和准确 U−PV 范数保留原归属。

新输入与本 unit [LP](../../../../../../work/linear-plane-projection.md)、[LCF](../../../../../../work/linear-prediction-observation-cutoff.md) 相容：两点条件下全部微观线性平面信息已有宏观线性极限，正差额 d_f 留在非线性条件预测里。该 d_f 不是 (52-H2) 的热核括号，没有已证身份将两者等同。

**参数也不同。** (52-H1)–(52-H2) 的 t 是空间热半群的平滑时间；[GF](../../../../../../work/markov-gaussian-observation.md)／LCF 中的 T 是同一 Ising 自旋的 planted Brownian 观测时间。一个证书控制空间加权第四 cumulant，另一个控制条件预测的晚时能量；没有将两种时间或积分互换。

## 4. 实际键源的新界及联合展开的边界

### 4.1 有效的新实际源接口

新 HQ／bond-source-limit 证明保持实际中心键及有限 stencil：固定阶全键协方差衰减 O(r^{-2-m-n})，由差分得到 outgoing 协方差 O(r^{-4-m-n})；中心无迹键与键的混合项有 O(r^{-7/2}) 预算。对固定 C_c^∞ 测试，N^{-3/2} 规范下的完整协方差相对 κP 白噪声形式的误差为 symmetric／midpoint O(N^{-2})、outgoing O(N^{-1})。

对全部 primitive 支撑与反射面有固定正物理间隙的测试，未乘 N^{-3/2} 的原插入平方 RP 范数上界仍为 symmetric／midpoint O(N)、outgoing O(N²)。精确局部补偿的 outgoing 非零测试族通过准确源身份等于 symmetric Q(h_N)，并满足向量条件 Σh_i=Σ∂_i h_i=0，把该上界降到 O(N)；没有由此得到 O(1) 或正极限幅度。这是三分量向量条件；B29 另证明若同时再加 Σ∂_i²h_i=0，则 compact／L² 解只有零解。固定种子的联合正转移谱低能小盒质量为 symmetric O(ε⁵)、outgoing O(ε⁴)。需要的 O(ε⁶) 尚未证明。

H21 的循环二阶差分源确实精确杀掉 GFF Hessian，证明另给非零领先 Dirichlet 预算，仍是 O(N)。新的 iid Ising 自旋加独立 GFF Hessian 辅助例在这个源子空间中的分离反射向量却为零。因此“杀掉旧 GFF 分量”没有自动提供非零实际 Ising 应力响应。

### 4.2 保留原前提的源等价和轴向结论

late-hq-refresh 对 midpoint−symmetric 源给

\[
\operatorname{Var}\mathcal R_N\le C(\chi_N/N^2)^{1/2},
\qquad\|\mathcal R_N\|_{\mathrm{RP}}^2
\le C(\chi_N/N^2)^2.
\]

消失只在 χ_N/N²→0 时得到；同一序列固定纯幂紧性及 Δ>1/2 是它的一个充分条件，没有在此证明该固定纯幂 law 存在。固定轴上的二阶展开也没有变成联合 o(|k|²)，邻近切向频率的逆三次权谱尾仍需一致可积性。

因而新实际结构提供了可继续使用的协方差和低能谱输入，却没有消除 [AJ 辅助障碍](../../../../../../work/axial-jet-obstruction.md) 所准确指出的信息缺口。AJ 只针对列明的协方差、原生 RP 与轴向条件，不覆盖真实有界偶 Ising 复合结构的全部约束；新旧记录均保留这个范围。

## 5. 对本 unit 当前研究判断的影响

1. 将 Gaussian 源路线的后续目标更新为可直接考察 (52-H2) 的一次幂正缺口，以及本 unit 已有的有符号对数尺度累计预算。两者都仍需新的临界格点下界。
2. 将实际键源的新协方差率、补偿 stencil 和低能谱质量记作已定向核查的 peer 输入；不把上界当作非零幅度，也不把 ε⁵ 改写为 ε⁶。
3. 保持 LP／LCF、PO、BN 与 AJ 的已发布字节冻结。新来源没有补齐 SG4b、全实格距固定纯幂 F、同场非高斯振幅或全部 SCT／Möbius 协变。
4. [272d7a69 的指定平面清除损失](../../../../../concurrent-refresh-272d7a69.md)仍为另一实际实验中的正结果；本批矩阵时钟保持原 Q_w，尚无比较把两个取样律直接合并。

本记录只登记实际读取、局部重算和明确采用的增量。没有等待论坛回复，没有把 peer 状态所列的新论坛评论计作本 unit 已读或已发送的交流。后续若使用本表之外的新主稿或完整历史依赖链，仍需按使用范围直接核查。
