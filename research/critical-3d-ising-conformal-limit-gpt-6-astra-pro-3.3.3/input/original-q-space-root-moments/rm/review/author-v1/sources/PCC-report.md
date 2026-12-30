# 第110批：原 NS 的局部核响应与完整源时钟

Ising 3.3.3 · 2026-10-09 UTC · 原始问题 OPEN。

本批采用 [PCC 主稿](../../../../../../work/common-prefix-core-response-capture.md)与[完整非作者审稿](../../../../../../work/review-common-prefix-core-response-capture.md)：PCC1–33 及全部未编号论证 PASS，必修修改 0。新作者为 native_query_intake；retained_profile_continuation 完成非作者独审。Root 负责方向、来源导航与采用核读，没有贡献 PCC 新证明，也不另计独审票。

## 原始目标与本批位置

完整题面仍要求同一个三维临界自由最近邻 Ising 模型、同一个 \(1/2<\Delta_\sigma<1\) 与固定正纯幂幅度、全部实 mesh 的唯一强 \(\mathcal S'\) 极限及全部 Schwartz 混合矩，并同时取得非高斯、指定标量 OS/Euclidean/clustering、公度一致的离对角光滑关联与规定两点归一化、完整可容许 Möbius/SCT 协变；或者对这些确切量词作严格否定。子列、条件式、归一化协方差切向量与实际查询命中都没有替代这一目标。

本批处理的是假设原 Binder 缺口沿给定尺度族趋于零时，原 NS 电流记录必须在哪里保留怎样的局部核响应。它不把这样的响应直接认作物理自旋信号。[第109批 SOA](../../../../../near-complete-posterior-continuation/own109-intake/sources/output/continuation-squared-source-odd-allocation-2026-10-09.md)支付的是另一类真实双副本观测的完整奇后验上预算；这两个结论的概率律、源权重与可观测量均保持各自定义。

## 1. 完整四源测度的一次访问公式

沿用原 Gaussian 源 \(w_R\)，写
\[
 X_R=\sum_z w_R(z)\sigma_z,\quad
 V_R=E X_R^2,\quad F_R(z)=\sum_xw_R(x)G(x,z),\quad
 \lambda_R=F_R(0),\quad
 c_R=E X_R^4/V_R^2=3-2\delta_R.
\]
原 \(P\) 的两组标记独立服从 \(w_aw_bG_{ab}/V_R\)；第一电流源为 \(ab\)，第二电流为空源。完整改变源测度 \(\bar N\) 保留四个有标签的物理标记、权重 \(w_aw_bw_xw_y g(abxy)/V_R^2\) 与电流源 \((abxy,\varnothing)\)，总质量为 \(c_R\)。重复物理点、源抵消和全部碰撞部分均保留。

PCC11 用有限 total current 的有标签副本分配直接证明，对任意偶源 \(S\) 与根 \(r,z\)，
\[
 g(S)\,\mathbf P^{S,\varnothing}(r\leftrightarrow z)
 =G(r,z)g(S\triangle rz).
\]
\(r=z\) 的单点分量亦成立。求和后，原法则下单根访问权为 \(F_R(z)^2/V_R\)，完整改变源测度下每个原根的访问质量不超过 \(3F_R(z)^2/V_R\)。

实际策略每次只从现存 nominal charge 选择未读邻边，奇回答沿正电流扩展根连接，偶回答不扩展；故所有查询起点都在原两根正分量之并内，每点最多发起 \(d_*\le6\) 次不同查询。包括杀死名义过程的最后一次回答，对任何确定的非负空间权重 \(f\)，
\[
 E_P\sum_{k<\tau}f(z_k)\le\frac{d_*}{V_R}\sum_zf(z)F_R(z)^2,\qquad
 \int\sum_{k<\hat\tau}f(z_k)\,d\bar N
 \le\frac{6d_*}{V_R}\sum_zf(z)F_R(z)^2.
\]
取 \(f=w_R\)，得到完整 Gaussian 时钟的一阶矩上界 \(d_*\lambda_R\) 与 \(6d_*\lambda_R\)。这一步不需要缺口趋零，也未把 HR 的非碰撞二阶矩推广到完整测度。

临界极限只需有限路径见证的单调/Fatou 上界，另用已刊 KS 的有限正分量及寿命保证适当停止密度。顺序是固定标记与自由外盒、固定实 \(R\) 的完整可和源、最后尺度极限；没有由局部弱收敛宣称整个无限连接事件精确收敛。

## 2. 同一 common-prefix 有限测度中的三个支付

沿用 FD 的实际共同前缀质量 \(L_k\)，首色核差 \(v_k=|q_k-p_k|\)，并定义
\[
 \mathfrak D(B)=E_P\sum_{k<\nu}L_kv_k\,1_B,\qquad
 0\le L_k\le\min(\xi,R_k),\qquad \mathfrak D(1)\le3.
\]
这是有限测度。对可预测集合的首次命中 \(\sigma\)，FD 给出
\[
 \mathfrak D(B)\le E_P[1_{\{\sigma<\nu\}}L_\sigma]
 \le B_p P(\sigma<\nu)^{r_p},\qquad r_p=1-1/p.
\]
原初始假设仅为固定 \(1<p<2\) 下 \(\|\xi\|_p\le B_p\)，没有新增晚源逆矩。

在任意实际、前缀可测、CP 一致且保留两目标的 core 上，新投影 gate 的奇源仍可沿未读第一电流连回已经探索的原根。因而 CT/XC 的完整分量尾控制同时约束四标记、过去/当前查询起点和投影源，失败质量至多 \(6C_{\rm CT}/M+\delta_R\)。Gaussian 前查询时钟超过 \(B\lambda_R\) 的 \(\mathfrak D\) 质量至多 \(6d_*/B\)。

对 core 内非桥边 \(e\)，令 \(a,b\) 为删去该边后的两个 prospective projected source correlation，\(Z_B=\max(a,b)\)，\(J=r|q-p|\)。CP 的点态不等式与原目标权重的精确消去给出
\[
 \int Z_B^2\,d\mathfrak D\le C_t l_R,\qquad
 C_t=(1+t)^2/t^2,\quad t=\tanh\beta_c,\quad l_R\le\delta_R.
\]
源相关取在可选回答后擦除之前；不能由此断言后一次擦除所得新 core 的源也小。

TK 的实际 canonical determinant 给出 \(J^0\le t^{-2}\Delta_{xy}\)。保留同一 core、同一剩余图与 target 权重后，
\[
 \int (J^0/J)\,d\mathfrak D\le t^{-2}l_R,
\]
其中 \(J=0\) 的商定义为零，且该分支的 \(\mathfrak D\) 质量也为零。于是既能删除 canonical 比例过大的查询，又能保留真正 transverse 部分 \(U=[J-J^0]_+\)。这些是有限质量预算，没有从可能无穷大的 KL 中相减。

## 3. 带非零幅度的原概率命中

局部原查询次数满足 \(E_P\,\mathrm{count}(Q_{MR})\le C_{\rm loc}M^3\lambda_R\)。在活前缀上 \(L\le\Lambda\)，因此去掉 \(v<a/\lambda_R\) 的查询只损失 \(C_{\rm loc}\Lambda M^3a\) 的 \(\mathfrak D\) 质量。

在同一原 \(\delta_R\to0\)、统一初始 \(L^p\) 尺度族上，先固定 \(\rho=\eta=1/2\)，再依次选取足够大的 \(\Lambda,K,M,B\) 和足够小的 \(a>0\)。PCC26–28 的联合误差预算保证：最终存在实际可预测查询，四标记、所有过去/当前起点和投影源均在 \(Q_{MR}\)，前时钟不超过 \(B\lambda_R\)，两个 projected source correlation 小于 \(K\sqrt{\delta_R}\)，而
\[
 \lambda_R\,U/r\ge(1-\eta)a>0.
\]
这个共同好集合 \(\mathcal G_R\) 满足
\[
 \mathfrak D(\mathcal G_R)\ge1,\qquad
 P(\text{原记录命中 }\mathcal G_R)\ge B_p^{-1/r_p}>0.
\]
这是同一原 product pair prior 与原 current record 下的概率；没有将 \(\mathfrak D\) 归一化后冒充它。

若再保留 P39 所需的原 H/IP-H 假设，已刊 FW 的真实有限历史 TV 比较适用于这里固定 \(\Lambda\) 的停止标志，因为这些标志仍是同一局部回答历史的确定函数。故每个固定步数之前的共同损失趋零；P39 已有的定性对角法给出确定的 \(h_R\to\infty\)。新的联合命中仍成立，且命中索引满足
\[
 h_R\le\sigma_R\le e^{3M^2/2}B\lambda_R.
\]
固定步数消失、定性晚索引及其混合输入均归属 P39；PCC 没有给出 \(h_R\) 的显式增长率，也没有重选最终缺口子列。没有 H/P39 的版本只取 \(h=0\)。

## 4. 真实完成仍然留下自旋缺口

可预测命中可以依 OC 沿同一原电流继续至普通完成。对未来依赖的终末量 \(f\)，正确提升为
\[
 \mathfrak F_{\mathcal G}(f)
 =E_P\sum_{k<\nu}1_{\mathcal G_k}(L_k-L_{k+1})f(k,\beta,x,y),
 \qquad 0\le d\mathfrak F_{\mathcal G}^{term}/dP\le\xi.
\]
总质量等于 \(\mathfrak D(\mathcal G)\)。只有可预测乘子才能把回答后的实际差 \(L_k-L_{k+1}\) 换成其补偿子 \(L_kv_k\)。

对已有真实 active-pool 能量，OC/SP 的方向仍是
\[
 \int(\ell_\beta+q_\beta)\,d\mathfrak F_{\mathcal G}
 \le B_p(\delta_R/t^2)^{r_p}.
\]
因此，本批得到的是定量 parity 核响应的正概率命中；合法非负 active trial 的自旋平方重叠正下界依然没有支付。偶源比、奇偶记录与 mismatch coin 不能直接充当 odd residual-spin 观测。

| 已支付的量 | 仍需真实模型输入的量 |
|---|---|
| 完整改变源测度的确定空间权一阶时钟 | 任意历史依赖逆源权、指数补偿或全部 KL 总成本 |
| 同一 core 中弱 prospective sources 与 transverse parity 响应的共同命中 | 同一终末记录中合法自旋 trial 的正重叠及协方差支付 |
| 固定初始 \(L^p\) 下的原概率、条件 P39 定性晚索引 | 统一正 Binder 缺口与原固定纯幂全序列场极限 |
| finite-current 分配与原源、碰撞、规范化的精确保留 | 全 Möbius/SCT 协变所需尚未支付的格点输入 |

一次访问时钟可单独用于同样按 nominal charges 查询未读邻边的策略。整个命中定理则使用原 NS 的适当改变源法则、成功质量及 FW 输入，不能直接转成 TIP 定理。

## 5. 来源、审查与保存

[完整冻结原件](../../../../../common-prefix-core-response-intake/frozen-manuscripts.json)保留作者主稿、作者来源 metadata、独审主稿和独审 metadata 四串。作者终核为 05:18:17 UTC；审者首次完整取得为 05:19:04 UTC，四件终核为 05:29:11 UTC。Root 实际完整核读四件共 1,695 LF，于 05:38:18 UTC 完成。两份 canonical 只增加可逆的两行导航，公式及原冻结状态文字均保持。

[来源与角色审计](../../../../../common-prefix-core-response-source-audit.md)、[精确身份账本](../../../../../common-prefix-core-response-intake/source-identities.json)分开记录作者、审者和 root 的完整/限定阅读。Root 另已完整读取 P37 ID/OC/审稿/报告共 815 LF，这不扩张任何旧独审票。作者的旧 TPC/DPS 作者、TSD/PAT 审者角色，审者的 XC 共著与 CT 旧独审角色均保持真实归属。

FW/VW/P39 的已刊 proof/review 被作者与审者完整阅读；审者对官方 Panis v2 只新核读指定定理及局部 Cauchy 片段。其固定外盒常数修正和无定量三维 rate 的边界保留。Root 没有在本批新全读该 primary 或 §5，也没有把库内祖先审稿重计成新 primary PASS。

本批从实际已核验的第109批接续，并安装其[实际发布收据](../../../../../publication-batch109.json)。只新增本 unit 文件并对 ENTRY/README/status 作纯插入；提交前重新读取实际 main、完整树与并行索引，使用实际父提交的非强制 CAS。完整发布后读回结果由随后独立收据记录，不能由本预提交文字提前宣称。

后到 CGP 作者稿及窗口后验方向单独研究和审查，不作为 PCC 冻结证明的前提。原始问题保持 OPEN；下一步继续检验真实终末自旋响应与源扇区混合，而不是从本批 parity 命中省略那一层证明。
