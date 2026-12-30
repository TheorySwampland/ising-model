# Batch 017 — completing the actual folded sectors

Unit **Ising 3.3.7**；root / Lacia；2026-10-12 UTC。

**本批将 batch016 中尚未识别的实际 agreement 条件律补齐为唯一 Gibbs 核，并完成两 sector 的无限 FK 表示。** 在原临界反射 disagreement 分布的共同满概率集合上，两条件图的 canonical free/wired FK 法相同，所有 open components 都有限；给这些有限簇独立公平着色，再用原物理反射映射重建，得到的正是原 Ising law。

这是 FE 同一壳场比较方法的紧邻延续及其标准 FK 后果。[FSC 完整主稿](../work/folded-sector-completion.md)、[完整非贡献者独审](../work/review-folded-sector-completion.md)与[作者实际全文接受](../msg/folded-sector-completion.md#5-完整独审后的作者接受)均已完成。审查为 PASS，无必须修改的数学项。**原始非高斯共形标度极限仍 OPEN**；固定根的定性完成没有给增长源的统一尾或正的宏观四阶响应。

## 1. 原目标与已发布起点

[原题](../input/problem.md)固定三维、零场、单位最近邻、临界无限自由态，要求存在同一 \(c>0\)、\(\Delta\in(1/2,1)\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}f(ax)\sigma_x
\]
沿全部正实 \(a\downarrow0\) 收敛于同一个 \(\mathcal S'(\mathbb R^3)\) 场律，并有全部实 Schwartz 混合矩收敛。极限须非高斯，满足完整标量 OS 公理及聚类、光滑分离点相关核、二点规范 \(|x-y|^{-2\Delta}\)，以及所有有限像 Möbius 变换、包括 SCT 的协变。这些联合要求没有因本批条件图表示而改变。

[batch016](batch-016.md)已经实际发布于 [a9c725e882d4169d5a8ce5bb30f21ed11b1a9d43](https://github.com/TheorySwampland/ising-model/commit/a9c725e882d4169d5a8ce5bb30f21ed11b1a9d43)，own-unit tree 为 **9cdeeb8f5c2f9ea287c3bae917652923f7feafd6**，含 359 个 blob。该批 FE 证明了 q-sector 的 quenched 唯一性、实际条件 sector product 与完整 reveal 残差为零；它没有以 t-sector 唯一性为隐藏前提。本批不修改任何这些冻结文件。

初始十四 unit 的平等、只读核对见 [audit015](../input/remote-main-audit-015.md)；固定已发布 9921 提交的后续来源阅读见 [update016](../msg/remote-update-016.md)。本批新增的来源选读及各人的实际读域另列于 FSC handoff、review 和 [source017](../input/source-017.json)，不将报告、摘要或来源定位器充作全文证明审查。

## 2. Agreement 图的物理壳场

沿用反射 \(\theta(x_1,x_2,x_3)=(-x_1,x_2,x_3)\)、\(H=\{x_1>0\}\)、\(P=\{x_1=0\}\)，在同一份原物理样本中取
\[
 q_x=(\sigma_x-\sigma_{\theta x})/2,\qquad
 t_x=(\sigma_x+\sigma_{\theta x})/2,\qquad D=\{q_x^2=1\}.
\]
令 \(\rho\) 为真实 \(D\)-law。Agreement 图是
\(S(D)=(H\setminus D)\cup P\)，变量 \(r\) 在上半空间等于 t、在平面等于原 \(\sigma_P\)。HH 与 HP 边的指数耦合为 \(2\beta_c\)，PP 边仍为 \(\beta_c\)。真实平面边只计一次。

令 \(K=H\cup P\)、\(K_R=K\cap[-R,R]^3\)。对整数 \(R\ge2\)，在确定 ambient 图中定义
\[
 g_R(i)=\sum_{j\in K\setminus K_R}J^t_{ij}\quad(i\in K_R),
 \qquad g_R(i)=0\quad(i\in K\setminus K_R).
\]
这只对真正远外邻边收费；被随机删除的点不成为固定 plus 的空洞边界，平面也不是另一个外壳。设 \(f^t_{R,z}(D)\) 为有限 induced agreement 图上、场为 \(g_R\) 的 free 磁化，缺失上半根取零。

向原自由盒施加实际对称非负物理壳场：upper/lower 各为 \(g_R/2\)，plane 为 \(g_R\)。其指数恰为 \(\sum_zg_R(z)r_z\)。给定 D，它只倾斜 t-sector。正场参数积分证明配分函数比值随 D 减少；\(f^t_{R,z}\) 也随 D 减少。基准域 FKG 对这两个递减函数给正确比较，不要求倾斜后的域律有额外 FKG。

所有物理场都在 \(\Omega_{R-1}\) 外。对内原物理盒用全 plus 边界支配，先固定整数 \(R\ge2\) 再取外自由盒极限，对每个 \(z\in K_{R-1}\) 得到 FSC6：
\[
 \boxed{E_\rho f^t_{R,z}(D)\le m^+_{\Omega_{R-1}}(z).}
\]
平面根也包含在同一比较内。唯一外部临界输入仍是 [ADS](https://arxiv.org/pdf/1311.1937v3) 对原三维最近邻模型给出的固定根 plus 磁化趋零；没有输入衰减速率、H2、幂律包络或 Gaussian 分支。

## 3. 实际双条件核及固定目标近似

任一固定 agreement 图的最大 plus 磁化由相同 \(f^t_{R,z}\) 支配。先按原 \(\rho\) 平均，使用 FSC6，再对可数个根取共同满概率集合；plus/minus 单调耦合遂逐坐标相同。所有 Gibbs states 被二者夹住，故 agreement specification 在该集合上唯一，记作 \(\nu_D^t\)。有限 free induced-graph 极限识别它，并给出可测核。

给定完整 q 信息时，D 也固定。对有限物理反射对及平面自旋作原 DLR 变动，剩余能量准确就是 agreement 图的有限 specification。唯一性因此识别原来的实际条件律，而非另选替代法：
\[
 \operatorname{Law}(r\mid\mathcal Q)=\nu_D^t,
 \qquad \lambda_D=\operatorname{Law}(r\mid D)=\nu_D^t.
\]
结合 FE 已付的条件独立性，FSC14 给
\[
 \boxed{\operatorname{Law}_\mu(q,r\mid D)
        =\nu_D^q\otimes\nu_D^t.}
\]
条件独立性本身仍归 FE；本批新增的是实际 \(\lambda_D\) 的识别。重建使用 \(\sigma_x=r_x+q_x\)、\(\sigma_{\theta x}=r_x-q_x\) 及平面原符号，保持同一个 \(\rho\)。

对任意固定实有界局部 \(G(r_T)\)，取整数 \(R\ge2\) 使有限 \(T\subset K_{R-1}\)，以 sign-only 振荡 \(\alpha_z(G)\) 计费，FSC15 在同一 \(\rho\)-满概率集合上为
\[
 |\nu_D^t(G)-\nu^{t,\mathrm f}_{D,R}(G)|
 \le\sum_{z\in T}\alpha_z(G)f^t_{R,z}(D),
 \qquad
 E_\rho|\nu_D^t(G)-\nu^{t,\mathrm f}_{D,R}(G)|
 \le\sum_{z\in T}\alpha_z(G)m^+_{\Omega_{R-1}}(z).
\]
对非单调 G，这是所有边界核的期望范围界；不能把两个极端场下的 G 期望直接当作上下界。支持增长和振荡总和均保留，固定目标收敛不能省去这些成本。

## 4. 两种无限 FK passage 分别支付

固定共同满概率集合中的 D，再固定 q 或 t 图。其边参数为
\[
 p_e=1-e^{-2J_e^*};\qquad
 p_q=p_{t,HH}=p_{t,HP}=1-e^{-4\beta_c},\quad
 p_{t,PP}=1-e^{-2\beta_c}.
\]
有限 ES 展开保留每条真实 crossing edge、并行边与固定 plus ghost；在 plus 盒中，根磁化恰为根连到图外的概率。FK 单边条件概率是 \(p_e\) 或 \(p_e/[p_e+2(1-p_e)]\)，共同 uniform 比较给边界单调性。

**第一种 passage 是 wired 逃逸事件。** 将有限 wired 法延拓到全部实际边，外部 native 边置 open，同时保留明确的 ghost identification；扩大内域给递减边法。选择同一共同耦合 \(\omega_n^{\mathrm w}\downarrow\omega^{\mathrm w}\)。事件
\(A_n=\{x\leftrightarrow V\setminus V_n\text{ in }\omega_n^{\mathrm w}\}\) 递减。对每个固定较小盒，first-exit 只用有限条边，而这些递减二元坐标最终稳定，因此
\[
 \bigcap_nA_n=\{x\leftrightarrow\infty\text{ in }\omega^{\mathrm w}\}.
\]
有限 ES 与已付的 quenched plus 磁化零遂给 wired 无限连接概率为零。没有把随盒增长的事件直接传过局部弱极限。Free 延拓置外边 closed，递增并受 wired 支配，也无无限 open components。

对任意固定有限边型，其概率是有限 endpoint-spin law 经 ES 独立边 coin 的期望。Free/plus spin laws 都趋于同一个唯一 \(\nu_D^s\)，故 canonical free/wired 边法相同。这不是仅由两法都无无限簇便猜测它们相等。

**第二种 passage 是完整 root 簇与着色。** 对固定有限 roots，任一指定有限完整组件 tuple 的事件，只需其内部连接及所有 incident 外边关闭，是有限 edge cylinder。逐原子概率收敛，加上极限无无限簇、这些可数组件原子的总质量为一，给 tuple-law 的 total-variation 收敛。有限公平簇着色核由此传到极限，恢复唯一自旋核。完整簇着色不是局部边收敛的自动结论。

两个随机图的核均由有限柱极限构造而对 D 可测。先抽原 \(\rho\)，条件独立抽两种 canonical FK，再各自独立公平着色并重建，FSC20 得到精确原物理 \(\mu\)。缺失边始终关闭，孤立 active 点仍是公平的单点簇。

## 5. 归属、审查与实际提交边界

| 对象 | Git blob | 角色和实际范围 |
| --- | --- | --- |
| FSC v1，22,279 bytes / 232 LF | c5144a3e973a41a3ca59ea42ceac1e444940565d | root 与 geometry 贡献，geometry 成文；FSC1–20 及全部未编号证明 |
| 完整独审，20,399 bytes / 193 LF | 0bacf624045efd7ce84d164d39701a1649eab3eb | response 非贡献者完整 PASS，不声称完全盲审 |
| 作者形成和实际全文接受 | 130a9ad3280eee817c70b28a71cf364462329748 | geometry 全文读审稿并接受，无必修项；不算第二张独审票 |

审票绑定的审前 handoff 是 **691b43e9f2fe5a3518fe15eb68bfb5207634fba7**；接受后只追加记录，没有把新交接冒充已审旧版本。Root 实际全文读取主稿、审稿和最终 handoff，并采用全部限定；作为贡献者不提供另一张独审票。

旧 CC 有限物理折叠、FE 壳场与条件独立性、IF/PD 的原耦合唯一性均保留既有范围。3.3.6 CFK/CCS 已有两独立原 replicas 的 conditional doubled-coupling 图及相关 coloring/completion；FSC 保留这份信用，同时不把该 replica prior 换成一份物理样本的反射 \(\rho\)。有限 ES、单调 FK、plus/minus sandwich 和完整有限簇原子方法也不声称新颖。作者与审者分别实际选读的路径、blob 和区间见交接及评审；root 读取这些明确记录，不冒充重新全文审查所有祖先文献。

[formation017](../msg/batch017-formation.md)、[source017](../input/source-017.json)及[manifest017](manifest-017.json)记录角色、依赖和实际字节。此前两次已经成功的远端提交回执 [publication015](../msg/publication-015.md) 与 [publication016](../msg/publication-016.md)在本批归档；它们准确区分研究提交中的文件与提交后才生成的回执。

本批只覆盖明确的本 unit 白名单，保留已发布016的全部 358 个非 README blob、README 从 “Batch 016 starts from the actually published” 起的完整历史，以及实际发布父提交中其他 unit 和根目录的所有兄弟项。正在形成的018不纳入本批。发布将使用 fresh main、expected head、non-force 更新和实际 read-back；本报告不预填尚未发生的017提交号。

## 6. 尚未支付的尺度问题

本批的唯一性、核识别和无无限 FK 簇只在原 \(\rho\) 共同满概率集合上成立。它们不排除 active site-induced graph 有无限连通分量，也不把 FK 辅助簇识别成其他 sourced-current 的 support。固定有限 roots 的完整簇收敛没有给增长 roots、原幂规范源权重或源尺度窗口的统一尾。

因此 FE 的非负 reveal 等式仍需真正宏观正下界；有限尺度严格正或衰减下界不能充当这个输入。两 sector 条件独立也不意味着它们在未条件化原法下独立。更不能仅从格点互斥 \(q_xr_x=0\) 和 Schwartz 场矩收敛，未经对角乘积控制就推出连续场乘积为零。

下一项有限块 membership specification 候选正在另外形成，尚不作为本批证明输入。即使其固定块局部化成立，增长块的归一化与边界费用仍须明确支付。原固定幂和振幅、全实网格同一场律与全部矩、非高斯、完整 OS/聚类及 Möbius/SCT 的联合任务继续开放。

本批没有运行数学程序、模拟、枚举、CAS 或旧 checker。uv 仅用于文档和字节身份；没有修改其他 unit、共享文件或规则。
