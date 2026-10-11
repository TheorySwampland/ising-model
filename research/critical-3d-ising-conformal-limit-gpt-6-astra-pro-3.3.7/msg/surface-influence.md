# Surface influence：作者冻结交接

Ising **3.3.7**，batch **011**。作者：**surface_influence011**。日期：**2026-10-11 UTC**。已完成本分支完整解析证明，**待 root 非贡献者独审**；完整题面保持 **OPEN**。

## 1. 冻结作者稿

[work/surface-influence.md](../work/surface-influence.md)：

- **25961 bytes / 322 LF / 0 CR**；
- SHA256：**cfd136a6ccbb2139cb4f11c1e441de726d205e89eef0512a1da185874e17794b**；
- Git blob：**7be21d4a949b699b20478e2002b7da42b05fa3c2**。

正文完整读回后，另作并完整核读三处精度修订：把局部一般 increasing observable 限定为实际需要的 bounded increasing cylinder；用 \(\tau_{\ne z}\) 明确其余平面数据；明确实际读的是 IF handoff 与 LS review handoff。上述身份对应这些修订后的 v1。主稿现在冻结，不再作无票文字改动。本交接本身的身份在外部冻结记录中给出，避免自引用哈希。

源快照为 Owner/root 指定的 **10ca00b79a25321da9d5e850f9a72963e11e7dde**。本地无 .git，本作者未重建或操作 Git；所写 blob 身份仅由标准 blob header 加字节的 SHA1 算得。采用祖先正文的实算身份吻合其已冻结身份。

## 2. 新结果的准确量词

令 \(P=\{0\}\times\mathbb Z^2\)，\(H=\{1,2,\dots\}\times\mathbb Z^2\)，\(\mu=\mu_{\beta_c}^{\mathrm f}\)，\(\pi=\mu|_P\)。对固定
\(f\in C_c^\infty((0,\infty)\times\mathbb R^2;\mathbb R)\)，保持原归一化
\[
 U_a(f)=ca^{3-\Delta}\sum_x f(ax)\sigma_x,\qquad
 M_a(f)=E_\mu[U_a(f)\mid\sigma_P].
\]
\(c>0\)、\(1/2<\Delta<1\) 固定，源支撑离面有固定正距离；网格是所有充分小实 \(a>0\)。定义**全差**
\[
 D_zM_a(f)=M_a(f)(\tau^{z,+})-M_a(f)(\tau^{z,-}).
\]
canonical half-space kernel 使这个差对每个边界图样有定义。

**SI1 / SI25：**
\[
 E_\pi\sum_z |D_zM_a(f)|^2\le C_fa^{2\Delta-1}\to0,
\]
并且对所有 \(R\ge1\)，
\[
 E_\pi\sum_{|az|>R}|D_zM_a(f)|^2
 \le C_fa^{2\Delta-1}(1+R)^{2-4\Delta}.
\]
这是全微观平面影响的实际边界分布平均，不是有限观测窗口结果，也不是 \(\sup_\tau\) 平均的交换。SI1 仅用 H2 已证推出的 BS16 幂包络；SI29–SI30 的细化才需要 H2 的 BS7–BS8 离对角局部一致极限。H2 本身未证；没有 Gaussian 法则假设。

**SI28：** 同一证明对每个固定 \(p>1/\Delta\) 给
\[
 E_\pi\sum_z|D_zM_a(f)|^p\le C_{f,p}a^{p\Delta-1}.
\]

**SI27：** 原平面 marginal 的单点条件重采样型 quadratic form 满足
\[
 \mathcal E_P(M_a,M_a)
 :=\sum_zE_\pi\operatorname{Var}_\pi(M_a\mid\tau_{\ne z})
 \le\frac14C_fa^{2\Delta-1}.
\]
如果其他正文采用半差 \(\delta_z=D_z/2\)，平方影响式相应除以四，常数可吸收。这里没有建立所需的低频 Poincare 界；无限闭形式、谱投影及记忆时间的后续 NC 结果由 nonlinear_channel011 与 root 另行形成和独审，不是本证明的输入。

## 3. 完整证明的关键链

**任意 signed 半空间。** 主稿 SI6 重建 IF 的 uniform fixed-target 比较，并将底面场扩到 \(b_z\in[-\beta_c,\beta_c]\)，使某一个底面场为零的中间模型也有唯一 kernel。DSS 移除共同 signed 场，之后才用 GKS；最后的 plus 磁化趋零用原三维最近邻临界连续性。唯一性保证单场的有限 Radon–Nikodym tilt 恰等于想要的另一 half-space kernel。无限体积始终先于网格极限；没有选择一个未经支付的 \(N(a)\)。

**全边界一致的单点翻转界。** 对每个边界图样，
\[
 0\le D_z\nu^\tau(\sigma_x)
 \le 2\tanh(\beta_c)G_H^{\mathrm f}(x,v_z)
 \le 2\tanh(\beta_c)G(x-v_z),\qquad v_z=(1,z).
\]
对非负固定平滑源 \(F\)，记 \(d_{a,z}=D_zM_a(F)\ge0\)，由 BS16 得
\[
 \sup_\tau d_{a,z}(\tau)
 \le C_Fa^\Delta(1+|az|)^{-2\Delta}.
\]
这一步容许任意 \(\pm\) 背景；没有把 GHS 用到有符号外场。

**真正平均响应。** 去掉 \(z\) 对应的局部场，以 \(m=\nu_0\sigma_{v_z}\)、\(C_0=\operatorname{Cov}_{\nu_0}(U_a(F),\sigma_{v_z})\)、\(t=\tanh\beta_c\) 表示，主稿 SI11–SI13 完整证明
\[
 d_{a,z}=\frac{2tC_0}{1-t^2m^2},\qquad
 C_s=\frac{(1-t^2)C_0}{(1+stm)^2},
\]
故对真实端点 \(s=\tau_z\)，
\[
 k_-C_s\le d_{a,z}\le k_+C_s,\qquad
 k_\pm=e^{\pm2\beta_c}\sinh(2\beta_c).
\]
\(C_0=0\) 时不除以它，所有分母一致正。

原平面条件乘积则给
\[
 J_a(F,z):=E_\pi C_{\tau_z}
 =ca^{3-\Delta}\sum_xF(ax)
       [G(x-v_z)-G(x-\theta v_z)].
\]
于是 \(k_-J_a\le E_\pi d_{a,z}\le k_+J_a\)。这一步依赖实际 \(\pi\)，未声称对任意确定边界有镜像恒等式。

**一格法向差移给光滑源。** 在全格点上合法重编号：
\[
 J_a(F,z)=ca^{3-\Delta}\sum_{n,w}
 [F(a(n+1),aw)-F(a(n-1),aw)]G(n,w-z).
\]
差分除以 \(a\) 后是一个一致有界、共同紧支撑、仍严格离面的函数族。因此
\[
 E_\pi d_{a,z}\le C_Fa^{\Delta+1}(1+|az|)^{-2\Delta}.
\]
这没有从无速率的二点收敛偷出 lattice derivative；额外 \(a\) 完全来自源差分。

**最大值乘均值。**
\[
 E_\pi d_{a,z}^2
 \le(\sup_\tau d_{a,z})E_\pi d_{a,z}
 \le C_Fa^{2\Delta+1}(1+|az|)^{-4\Delta}.
\]
二维尾和为 \(O(a^{-2})\)，因为 \(4\Delta>2\)，得到 SI1。signed \(f\) 先选固定正平滑 \(F\ge|f|\)，逐点用 \(|D_zM_a(f)|\le D_zM_a(F)\)；没有对可能不光滑的 \(|f|\) 作差分。

## 4. 平均单点影响确有尺度内容

对固定非零 \(F\ge0\) 与 \(az_a\to r\)，BS7–BS8 和源差分给 SI29：
\[
 a^{-\Delta-1}J_a(F,z_a)\longrightarrow
 \mathcal J_F(r)
 =\frac{4\Delta}{c}
   \int\frac{tF(t,w)}{(t^2+|w-r|^2)^{\Delta+1}}\,dt\,dw>0.
\]
因此实际 \(E_\pi d_{a,z_a}\) 位于
\(a^{\Delta+1}k_-\mathcal J_F(r)\) 和
\(a^{\Delta+1}k_+\mathcal J_F(r)\) 的相应 liminf/limsup 包络中。确切系数属于平均 conditional covariance，有限翻转只证明两个界；没有假造一个普通表面指数或 finite-flip 极限系数。

## 5. 排除的捷径与剩余问题

只平方 DSS/bulk 的一致界，会得到 \(O(a^{2\Delta-2})\)，不趋零。SI1 的新增量是保留真实平均 conditional covariance 的镜像差。尚未证明
\(\sup_\tau\sum_z|D_zM_a|^2\to0\)。

主稿 SI31 还在原模型精确否证了系数一的 free-half-space 镜像上界：
在 \(x=y=(1,0)\)，free variance 为 \(1\)，而镜像差为
\(1-G(2e_1)<1\)，其中 \(G(2e_1)\ge(\tanh\beta_c)^2>0\)。
有效方向是
\[
 G(x-y)-G(x-\theta y)
 =E_\pi\operatorname{Cov}_{\nu^\tau}(\sigma_x,\sigma_y)
 \le G_H^{\mathrm f}(x,y).
\]
此处仅否证原声称的全点系数一不等式；没有排除另一条有额外常数的离对角估计。

未找到可直接采用的 ordinary-surface susceptibility 原始定理，也未得到它的证明。针对性原始来源搜索的失败如实保留，没有把“没有检索到”写成全领域不存在定理。有限图、自由半空间和真正随机 signed 条件半空间没有互相替换。

SI1 与 LS 严格正非线性余量相容。平面局部更新能量小，说明该宏观预测对局部重采样很稳定；它没有排除 collective slow modes，也不是所有确定高频边界图样的 Fourier 压低。还没有把预测近似为固定 smooth trace 有限函数，或取得原 bulk 四阶 cumulant 下界。完整题面的 H2、本征纯幂/全实网格场律与全部混合矩、非 Gaussian、完整 OS/clustering、分离点光滑性及全部 Möbius/SCT 均未因此解决。

## 6. 实际全文读取的本地身份

所有下表正文及题面均已全文读取。大批输出出现截断时，随后分段补读完整；没有把截断当成完整来源。元数据仅用
uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python
独立计算；实际 Python **3.12.14**，全部文件 **0 CR**。

| 文件 | bytes | LF | SHA256 | Git blob |
| --- | ---: | ---: | --- | --- |
| /tmp/ising337-batch011-current-AGENTS.md | 817 | 30 | 49ff520dbef71839bf31dc590e8e94e1795d5ef27eb247341e09a6d159f16e25 | 0f0b092d419aeb62b1cccce22a8c66929b38e05a |
| ENTRY.md | 5979 | 67 | 0f48c60de105a45a31f733a54a65ca5700bff9055fb0b71f6dab12701e1a1ce8 | 347462557b94dbc2fe74460f361b75fd25f2c179 |
| input/problem.md | 2354 | 18 | 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634 | 30a1064c0386821a8a3653fa52eb0e8791b92a76 |
| input/README.md | 1567 | 19 | 3fd0386de280cd236b310f326a26727039022d01bfb79aaa0a317d03d51ae76d | 02994cf624af7409a69c93abdee6c6632034bc06 |
| work/linear-screening.md | 26713 | 483 | 9aa370fcbf174892058b41223413fcf587b4ffeffb76ef80769e2ac2efd562c5 | 9dbe56fbf0fde5fbff8b3551bb11c09a4d7d6f53 |
| work/review-linear-screening.md | 19940 | 325 | 5c497a86ebe5909e8f027897d638d3b5b0f834e09ea7b5203e7441649b174eca | 4a8fdb22872e26d593208c3f983fbf2d0e1bc1c4 |
| work/boundary-screening.md | 28267 | 359 | 2b75d5d9168e4a0e15c7cfbe31fa00be44566e3c9f2ba0de9699c2fdc3b849e2 | 3add37a3caf73287c6cd0a1f293e3382412204d6 |
| work/review-boundary-screening.md | 9796 | 107 | 1187d324829da4922f114a13f3980483a10e531b59a3fdbaa8d9e9621c581aff | ab372cbba364da1d1064ab5fc91ca874175e9196 |
| work/information-flow.md | 12473 | 159 | 6297624f8f8a45a6cef0ebcf642ee2eb132f8da2e3ed48fae54f75de584361ae | aa38b75deb4bfb22ef40f08631ab311bac009acb |
| msg/information-flow.md | 7071 | 51 | afac79dec34e59f45e7ede7256861174cfd58ecaa048c1aaf1c8445f8bd7fc29 | d3c9057dc41fdbb75568293f43604de13a937b3b |
| msg/plane-projection-review.md | 21097 | 373 | 5cbc0a9fea6b15d1a48f83ac9b51a23ef99c885eb83dde71ef524679a75ab097 | 5086ba8f706a4bd0a88da039ca9d9be0dc91bad3 |
| msg/review-linear-screening.md | 11028 | 117 | 795653a407900899e9ce711f4d19c10b2aedbd62667b0cb22e8b006771ea4608 | 14d7255a828260f832e99841a6141d98ea10b86d |

SI 主稿的身份在第 1 节。LS author handoff、BS author handoff、完整 output/plane-rank.md 和其他 unit 的原始全文不在本次新增全文阅读清单中；它们的名字出现于已读来源的祖先目录，不因此被计作本次审读或公理。已读的 plane-projection review 明确不审 IF 的无限半空间；该入口采用的是已经全文读取的 LS review §9 加 IF 主稿。root 已确认不另有必须寻找的 IF 专审。

## 7. 原始来源阅读的精确边界

### DSS：原版 PDF，13 页

[Jian Ding, Jian Song, Rongfeng Sun, arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243)，PDF 首行版本 **2022-03-28**。本次实际新读：

- 模型定义和 signed-field/boundary 设定、Theorem 1.1、Corollary 1.3、Remarks 1.2/1.4；PDF renderer LF 0–235 范围完整可见并已读。
- **整个 §2**，LF 259–889：双归纳、单点基例、Lemma 2.1 的混合权重构造和最终代数论证完整读到结尾。
- Corollary 1.3 的完整证明，LF 890–941；Appendix A 的两个 signed-ray 反例，LF 1097–1119。
- 定位/内容回执：turn398view0、turn399view0、turn399view1、turn400view0 连续覆盖上述采用范围。附带可见的 §3 Corollary 1.8 证明也读过，但不采用其仅亚临界的指数衰减作为临界输入。

采用内容为有限图的任意 signed-field 比较。无限 kernel、有限场代数、镜像平均与新尺度估计都在本稿重建，未归为该原文已写出的结论。

### ADS：作者公开 PDF，33 页

[Random Currents and Continuity of Ising Model's Spontaneous Magnetization](https://www.unige.ch/~duminil/publi/Ising3d.pdf)。作者 PDF 显示日期 **2014-02-20**；本次没有重下载文件，故不捏造该 PDF 的全文件 SHA。

本次回执 turn406view0 显示并读取了 renderer LF 0–454：包括原 Hamiltonian、free/plus 定义、C1–C4、Theorem 1.2，以及完整 §1.4 的 Corollaries 1.4–1.5 和最近邻 \(d=3\) 范围。采用的只是 SI6 终点的临界 plus 磁化趋零；没有新审整个随机流长证明，也没有引入表面或微观影响的临界速率。

### BS 的原始祖先范围

BS 主稿及其独审的完整证明已读并以实算身份冻结。其 MMS 输入仍按原文已记录来源继承；本分支没有新读历史 MMS 全文，也没有把别人的“新鲜读取”冒写成本次自己的新鲜读取。此次新结果没有额外反射正谱密度、ordinary surface exponent 或随机流输入。

## 8. 搜索失败、写入失败、执行数和权限边界

三次失败的原文访问明确记录：

1. https://arxiv.org/html/2107.09243v3 ：DisabledError，回执 turn397view0；之后原 DSS PDF 成功读取。
2. https://arxiv.org/html/2609.10528v1 ：Internal Error，回执 turn398view1。
3. https://arxiv.org/html/2609.08980v1 ：Internal Error，回执 turn398view2。

后两篇只作为搜索候选，原文不可读，**零采用**。几批 surface susceptibility / half-space / ordinary-boundary 查询返回的大量数值、series、mean-field、review 或 high-dimensional percolation 条目也没有转为证明输入。

首个作者稿 apply_patch 因 JS 普通字符串将 LaTeX 反斜线转义而被格式校验拒绝，**没有文件改动**；改为 raw string 后成功写入并全文读回。此为写入格式失败，不是数学 checker 失败。没有隐藏失败结果。

**新数学程序运行 = 0；旧 checker 重跑 = 0；模拟 = 0。** 没有建立 surface_influence.py 或数学 JSON，因为所需不等式、常数、差分和尾和都已解析支付。元数据脚本只计算 bytes、LF/CR、SHA256、Git blob 和版本；它不是数学检验。旧 pyc 未动。

仅写本作者的 work/surface-influence.md、此 msg/surface-influence.md，以及 /tmp 下的外部元数据冻结记录。未改共享汇总、manifest、其他 unit、Git 或 Forum；未读 AGENTS2。完整组装和发布仍由 root 负责。

## 9. 作者归属与独审请求

最初的 DSS/free-H 单点界由本分支独立形成，同时 root 发现 nonlinear_channel011 也在考虑 DSS 并划分了任务。关键的**真实平均 conditional covariance → 镜像差 → 光滑源差分 → \(a^{2\Delta-1}\)** 链由本分支独立形成并先行发给 root 和该分支；root 没有提供本链证明。root 可以担任此次 SI 的非贡献者完整独审。

nonlinear_channel011 后续的慢谱/记忆结果以及 root 提供的线性闭包 form 控制，都未作为本稿前提，也不由本稿作者冒认其证明归属。SI 冻结后可将它作为 NC 的明确条件输入；两条后续审查范围仍需分别标明。

需要独审重点：所有 signed 场 kernel 的唯一性和 local tilt 识别；全差的 \(k_\pm\) 系数；真实 \(\pi\) 平均的镜像因子化；离面源的无边界项重新编号；signed \(f\) 的正光滑包络；二维全尾及 real-mesh 量词；SI29 的 \(4\Delta/c\) 常数。没有必要无新疑点重跑旧数值检查。

