# SFC 完整非作者审查：同一全停止耦合的 Schwartz 尾补全

2026-10-09 UTC；Ising 3.3.4；审者 /root/audit_response。结论：**PASS，无必修改请求**。完整核查 SFC1–15、全部条件、归属与限序；本票只审这一窄的应用范围补全，不给 QST、MC、FT 或其他祖先增加数学独审票，也不宣称原非高斯共形极限问题得到解决。

## 1. 对象、真实角色与阅读

作者主稿 next-batch-schwartz-fresh-spin-completion.md，14101 B /152 LF /0 CR，blob d5b1ae4c0908a5590bd312edca85df9307376d95，SHA256 4e8889db97ca34edf6fd9dd56c4dc167c4811828b101c9dc43b16e9b2fd81ab4；作者 sources 20512 B /445 LF /0 CR，blob ae6d1b698ea8a8a1f038b3c81ed0f32c357db3d0，SHA256 5d5fdcd3ebd5a62544caf58364f81428f8a30145976d3df752b373d6665b3cff；作者 freeze 2396 B /58 LF /0 CR，blob e56d3e82d1a304a85599e23bd9ea14b7810cc787，SHA256 3ed377e870874b322b8c39d4386c22bb09fae0e69622f43822d438e2d83beffb。三件均完整读取，原字节未改。

Root 提出了平移 Gaussian 分块及尾收敛的具体证明步骤，native 验算、发展并成稿，两人均为形成贡献者。Response 在三件冻结后才读取此证明，未提供 SFC 公式、证明步骤、修补或形成建议，具备真正非作者审查身份。本人已是 QST、FMV、TH、MPK 的先前完整非作者审者，并完整读过 RSO 主审作后继研究与 B35 转录；这些均如实披露，不制造第二张祖先审票。

本轮另新全文读 QST 主稿95 LF、其既有本人审稿91 LF、FT 主稿172 LF、MC/FT 的 SELF review19 LF，共377 LF。这十九行明确自审，不能充当非作者认证。MC 全199 LF、FMV 主171 LF/审111 LF、TH 主288 LF、MPK 主154 LF、RSO 主211 LF共1134 LF沿已完成真实读域复用，不改报为本轮 fresh。只读核了相应旧阅读记录的定位段。QVL/OQ/KS 等在本新证明中沿 QST 已审接口继承，没有借本次来源整理扩大其 primary 或祖先读取。

十个作者 source objects、八条 supporting metadata、三条399c历史 canonical绑定及作者三件均以实际字节重核。来源账完整保留原 author JSON，含全部 reading/roles/use/null；另列审者实际范围。七条 scratch 来源的原 null binding 不倒填未来发表路径。仅沿保存的399c完整树核三条既有绑定，不宣称新的 live intake。

## 2. SFC1–4：法则、全共同停止与唯一核

固定实 \(R\ge1\)，原 Gaussian 权重可和，\(V_R>0\) 且有限；\(0\le\delta_R\le1\)、\(c_R=EX_R^4/V_R^2=3-2\delta_R\in[1,3]\)。故 \(\mathcal B_R=\min\{1,3(2\delta_R-\delta_R^2)/c_R\}\) 为非负损失预算并随 deficit 消失而趋零。

Q 的四物理标记先按 \(w_aw_bw_xw_yg_G(abxy)/(c_RV_R^2)\) 取样，再取真实源 \((abxy,\varnothing)\) 两整数流；只有 source 集合做 XOR，物理重标仍保留。名义源从 \((ab,\varnothing)\) 起步，两色实际回答及旧顺序不变。T 是消源或下一条目标分离边回答之前的共同停止；分离边既未读也未删。\(H_T\) 只含实际已答 physical edge deletions，绝非 CP 额外擦除后的 core。\(a=b\)、\(x=y\)、\(T=0\) 沿 QST 约定均合法。

QST 已用原 OQ/KS 得 \(T<\infty\) a.s.，不是 \(E_QT<\infty\)。其原 QVL 损失级数在此有限停止作准确 telescope，给 SFC3。对每个有限边集 F，已选的一套全自旋核 \(K_{R,F}\) 同时适用全部确定性 \(|h|\le Aw_R\)；不能为每个新探针或每个截断重新选择不相容极限核。QST 主文与完整审稿明确支持该同时性，临界核通过 fixed-F 有限盒紧性、可和源及同一极限 joint law 构成。

先取完整 \(\Gamma\sim Q_R\)，再用 \(K_{R,F_T}\)，得到精确的同一上边际 \(\mu_G\)，故上自旋与全部 \(\Gamma\) 独立；下边际条件于 \(\Gamma\) 是 \(\mu_{H_T}\)。新命题在此 joint law 内工作，不从已有 currents 生成条件 replica，也不重建从 spin 到 \(\Gamma\) 的共同核。SFC4 是原 source-adapted MC/QST 费用界，非 covariance difference 的 Loewner 支配。更早实际共同停止可同样使用已选可数核和普通损失的路径支配；没有同时控制全部随机停止的期望 supremum。

## 3. SFC5–9：所有实 R 的确定性边际尾界

半开单位立方体 \(C_j\) 给每个 \(z/R\) 唯一标签，边界无重复计数。按坐标把 Rj 舍入到整格 q，每坐标误差至多1/2；立方体内 \(z\) 到 Rj 每坐标至多 R/2。于是
\[
|z-q|_2\le\frac{\sqrt3}{2}(R+1)\le\sqrt3 R,
\qquad e^{3/2}w_R(z-q)\ge1.
\]
这准确给 SFC5 的常数，使用的是 \(R\ge1\)，不需要 R 或 Rj 整数。q 是格点，确保下面平移的是原格点自由态的对称操作。

固定实 Schwartz f 在各半开 cube 的绝对 supremum \(a_j(f)\) 有限，不要求最大值达到。Schwartz 衰减给任意 \(N>3\) 的 \(a_j\le C_{f,N}(1+|j|_\infty)^{-N}\)。立方壳格点数为二次阶，求和给 \(S_f(M)\le C'_{f,N}(1+M)^{3-N}\)，从而 block norms 可和且尾趋零。这一步只用函数值衰减，未偷加导数或 covariance 衰减指数。

自由零场铁磁态的 two-point entries 满足 \(0\le G_H(u,v)\le G_G(u,v)\)，适用于任何固定有限边删除。对 signed block coefficient \(h_j\)，先逐项取绝对系数，再用这些非负 entries 与 SFC5：
\[
E_H M_{h_j}^2
\le e^3a_j(f)^2\sum_{u,v}w_R(u-q)w_R(v-q)G_G(u,v)
=e^3a_j(f)^2V_R.
\]
最后等号只用完整上态的格点平移不变性；下图 H 不需要平移不变。逐 entries 的正性允许此 signed 上界，但没有声称 \(G_G-G_H\) 是 PSD。开方给两边际相同的 \(e^{3/2}a_j\sqrt{V_R}\)。

先有限多个 blocks 用 Minkowski，再以 block norms 绝对可和取得 \(L^2\) 尾和。固定 R 时 Schwartz 还保证 \(\sum_z|f(z/R)|<\infty\)，故该极限就是所写的真正 spin functional，不需靠一个未定义分布配对。所得 SFC9 对所有有限 F、所有 \(R\ge1\) 一致；在随机 \(H_T(\Gamma)\) 上先条件取边际范数，再平均，常数不变。

此处平移 Gaussian 仅用于两个**边际**的 norm comparison。没有换成平移源下的 proper Q、平移 deficit、平移耦合或 source change。有限外盒本身未必平移不变；作者先使用已构造的 full critical law 再作边际分析，避免了把有限盒当全态的漏洞。

## 4. SFC10–12：原核内拼接，不从小 L² 推平方

若 compact truncation 非零，则三个坐标都落在 \([-M-1/2,M+1/2]\)，故
\[
|f_{R,M}(z)|\le\|f\|_\infty
e^{(3/2)(M+1/2)^2}w_R(z)=A_f(M)w_R(z).
\]
SFC10 的常数与维度三、Gaussian 指数完全匹配。每个固定 M 的 \(A_f(M)\) 有限；它可随 M 很快增长，证明未要求统一 envelope。

在原已选核内，compact 部分的归一化 \(L^2\) cost 至多 \(A_f(M)\sqrt{E_Q\ell_T}\)，于是至多 \(A_f(M)\sqrt{\mathcal B_R}\)。两个尾分别在上、下边际用 SFC9，每项至多 \(e^{3/2}S_f(M)\)；同一 joint law 的 Minkowski 给 SFC11 的系数2。没有假设两个尾独立，没有丢掉 core-tail 交叉，也没有把小的单个 \(L^2\) 差提升为平方 predictor 的 \(L^2\) 差。

对有限确定 family，逐坐标上界的 Euclidean 范数满足
\[
\Big(\sum_i(A_i\sqrt b+2e^{3/2}S_i)^2\Big)^{1/2}
\le A_*(M)\sqrt b+2e^{3/2}S_*(M).
\]
所有 M 与所有坐标使用同一个 joint law，故可以对这个确定上界取 infimum，未通过 M 选择不同耦合。M=0 已给每个 \(b\ge0\) 有限上界；当 \(b=0\) 时 infimum 为零。先定 M 使 \(S_*(M)\) 小，再令 b 小使 compact 项小，准确证明 \(\omega_{\mathbf f}(b)\to0\)。零 profile 或全零 family 无需另除零量。

## 5. SFC13–15：向量、记录与精确归一

有限向量的两个边际均有有限二阶矩；甚至 block bound 对全部 blocks 求和后，除 \(\sqrt{V_R}\) 的边际二阶范数由固定 profiles 的可和 \(a_j\) 统一控制。上述同一 joint cost 因此既给 SFC14 的 \(L^2(\ell_2^d)\) 界，也给其 \(W_2\) 界。这里写的是距离本身而非距离平方，右侧 \(\omega\) 的指数正确。

对任意有界完整记录变量 \(Z_R(\Gamma)\)，上自旋独立性给
\[
E[Z_R\Phi(Y_G^{(R)})]
=E_{Q_R}Z_R\,E_G\Phi(Y_G^{(R)}).
\]
在此 joint law 中减去该项，Lipschitz 与 Cauchy–Schwarz 给 SFC15。无界 Lipschitz \(\Phi\) 也合法，因为至多线性增长，而两边际二阶矩已存在。零 Lipschitz 常数或 \(Z_R=0\) 亦无例外。

proper Q 已归一为概率，因此没有新 \(c_R\)、mismatch 质量 m 或 completion-selection 分母。该费用是 Q 平均界，不是任意固定 marks/history 条件下都可原样使用同一 \(\mathcal B_R\)。Z 可读全物理标记和全整数流，但 f_i 必须是预先固定、确定性的 profiles；不能凭 Z 的任意性把 profiles 改成依记录或随机 marks 平移的函数。

## 6. 限序、去重与原目标

准确限序是每固定 R 先取得原全 Gaussian 临界法则与全停止核，固定 M 后沿实际 \(R_n\to\infty,\delta_{R_n}\to0\) 序列取 limsup，最后 M 趋无穷。证明不要求或推出这样序列存在，也不推出未删向量自身收敛。没有 H/SQ 选择、指数输入、统一期望寿命或不合法源截断/大 R 交换。归一始终是原 \(\sqrt{V_R}\)，并非原问题尚未证明的固定纯幂。

FT 的完整正文和十九行 self-review 已给其自身正 plateau/源与删除 law 下更强的局部场拓扑，并对扩大 compact 另列 envelope 条件；\(s>3/2\) 的“无 envelope”分支仍保留正 plateau 和方差前提。因此不能因标题相近便把该旧定理当作本 proper-Q 全 Gaussian Schwartz-tail 命题。SFC 是在现有 QST 一核与全停止合同之上的解析尾补全，不是新耦合、拓扑、停止定理，也不是全仓库首创结论。

FMV 的原 P first-mismatch 完成、选取图与质量分母没有被移除；TH 的目标洞预测上界、MPK 的 spin-to-marked-record 障碍、RSO 的 CP/source 费用也都不被此 fresh-spin 完成支付。Z 可编码 CP 信息不意味着 lower graph 变成额外擦除的 CP core。当前结果不触及随机中心、record-adaptive probes、无限 probe supremum、Schwartz distribution/Sobolev tightness、正捕获、逆源预算、非高斯幅度、全尺度唯一性或共形协变。

## 7. 最终读取、来源和执行

审稿附账完整可逆保留作者445 LF账及其十条 source、八条 supporting metadata、历史 null 与各 actor reading，不将作者1511 LF fresh reading转抄为本人本轮fresh。本人四份fresh共377 LF，六份保留共1134 LF，各自以真实旧审/转录记录绑定；选段重读旧角色记录只作定位。没有新 primary 检索或全读，未执行外部来源程序。

所有身份和三条历史树绑定通过 metadata 核验。数学程序、枚举、模拟、符号程序、旧 checker、收到的 helper 执行均为0；Python 只用 uv run --no-project python 作元数据。未改作者三件、其他 frozen 包、仓库或 peer。本轮没有失败读取或失败数学执行。完成审稿/来源账全部读回及原件身份复核后，以三件最终冻结身份交付；只增加本 SFC 一票完整非作者审查。
