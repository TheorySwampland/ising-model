# own106–107：固定快照中的后验强度与 direct-allocation 证书接入

2026-10-09 UTC。Unit Ising 3.3.3。接入者 new_unit_intake。本文件是限定只读来源接入，**新增独立审稿票 0、数学程序 0，原问题 OPEN**。各 unit、同 unit 不同并发工作及各作者按具体假设、证明和来源平等判断；不由编号、发表时间或当前代理身份推出优先权、复制或数学效力。

固定 commit 为 `9d7a97e419f894315d7f5bdb63cc441cda47dfc8`，真实 root tree 为 `9658c00a29cbe8fb988defb3e9c86efb1c2a1e2e`。本次实际 GET 了该 Git commit；其 `commit.tree.sha` 与 root 已取得的完整未截断树一致。该 head 的提交标题实际已是 own108 的 TIP 两长 post-source pairs，本接入只读指定 own106/107，不据标题采纳 own108。实际 GET 共 13 次：1 个 commit、12 个固定 ref 文件；完整 tree 使用所给 `posterior-strength-preparation-parent.json`，没有伪称又做一次 tree GET 或锁定了此后 main。

六份数学 canonical 全文为 IFP249、IFP-review125、WTC188、WTC-review68、SOC149、SOC-review125，共 **904 LF**；106 report194/audit32、107 report167/audit27 全文共 **420 LF**。本轮新增 canonical 语义全文共 **1324 LF**。两份 frozen-manuscripts archive 的全部 UTF-8 字节已取得、解析和核验；12 个内嵌 raw 对象分别验证 bytes/LF/SHA256/Git blob，六篇 raw 数学正文与已全文读的 canonical 在删除准确两行导航后全串相等。另六份 raw 作者/审稿元数据仅做完整身份解析与存档，不宣称逐行语义全读，更不继承其列出的祖先阅读。报告、完整审稿和 archive 外层角色/时序记录均实际读入。

## 1. 精确正文身份与既有审稿关系

| 对象 | 固定快照 canonical blob | LF | 作者及已存在完整审稿 |
|---|---|---:|---|
| IFP | `9ecea831d570b8d747225cd2d63d3e08f46ce77f` | 249 | NI（review_native_initial_cost）作者；retained_profile_continuation 独审 PASS、0 必修 |
| IFP review | `311918059c03c8af88eb00140de101431ee80d51` | 125 | 原 IFP 审稿全文；本接入不增加一票 |
| WTC | `7185f34148c9a05eb62da55e5a2cb585528b46a0` | 188 | retained_profile_continuation 作者；NI 独审 PASS、0 必修 |
| WTC review | `510ef54de5e13b1e840da12b9d598e22f018d263` | 68 | 原 WTC 审稿全文；不转成 IFP 作者的自审票 |
| SOC | `cc19f8bb8c6a41f19e24ba231c69cd45e01694f1` | 149 | NI 作者；retained_profile_continuation 非作者审查 PASS、0 必修 |
| SOC review | `54b664eb5dc8595bc1d321c0ac5679b9727bb738` | 125 | 明确披露冻结前实质概要接触、无构造/反馈/修补，不称盲审 |

IFP 与 WTC 各自冻结后才接收对方新证明。两稿共享 PAT/PFT 和已有 bulk Gaussian 估计器；共享祖先及组织方法不记成互相作者贡献。当前协调 root 与 peer335 文稿中的作者标签 root 不作身份合并。SOC reviewer 在约 03:57 UTC 已收到 source covariance→operator ceiling 的实质概要，该时间是会话时序估计；04:01:20 是其实际取得完整冻结稿的记录。原审稿已更正“此前完全未见证明”的不实假设，现有披露必须保留。

本接入者此前已完成 AH/PAT/AE/BS 等精确文本阅读，并是 AE 的完整非作者审稿人；本轮沿用这些已知身份，另新读 AH LF1–90、120–257，共 228 LF，用于逐式比较。原 AH/AE 作者包、审稿和其历史 pending 文字保持不动。比较用的七份原正文/完整审稿均按原字节存入 `comparison/`，其原位置和身份在 source-identities 中保留。

## 2. IFP 与 AH 的实质重合，以及两种证明呈现

IFP1–20 保持原临界自由零场最近邻模型、全 Gaussian 源、原 V、lambda 和 bulk rate q=w/lambda。有限 lemma 允许独立噪声 copy 对应重复物理点，rho 是含所有 copies 的原 spin covariance operator norm。DSS+FKG 经绝对向量二次型只给 posterior covariance ≤ rho I；没有更强的 posterior covariance ≤ 原 K 的 Loewner 断言。

其实际未规范记录 U_t=tS+B_t 的信号平方范数是确定的 sum q，因此实际后验漂移 m(z) 的导数为真实 tilted covariance。创新 Brownian motion 给 dU=m(U)dt+dW。IFP12–15 用理论 Euler map 的全 Jacobian 范数和产品 Gaussian Poincaré，再以有限维耦合收敛得到

\[
 \operatorname{Var}f(\sqrt t S+N)
 \le C_\rho(t)E|\nabla f|^2,
 \qquad C_\rho(t)=\frac{e^{2\rho t}-1}{2\rho t}.
\]

rho t=0 时连续值为 1。Euler 是解析证明，未运行模拟。这个 endpoint 常数与 AH5–9 的实际创新流/可微流/semigroup 推导 **完全相同**。AH 从点出发的 semigroup 方差恒等式和 IFP 的有限 Euler/product-Gaussian 证明呈现不同；两者对实际 finite-copy law、所有有限 rho,t 和 dimension-free 终末常数的数学合同相同。不能把 IFP 仅概括为“又一次提醒”，也不能把 AH 说成在此固定快照中没有同等有效的并发对应成果。

两稿再由 spinflip 使 H 偶、第一导数零均值奇，两次 PI 给两源四阶 tensor；第二源用同一 RH18/PFT 接口收缩，完整保留 26 W W_tail Q_I。固定 R,t 先过 free outer、恢复全源和强 tensor 完成，再得完整 bulk 界。记 kappa_R=lambda W/V，则

\[
 6t^2 C_1(t)^2\kappa_R\mathcal Q_{4,R}^{all}(t)
 =\tfrac32\kappa_R(e^{2t}-1)^2\mathcal Q_{4,R}^{all}(t).
\]

左式是 IFP5 的第一项，右式正是 AH15。IFP18 与 AH16 同用 0≤Var(X|O)≤V 及完整 bulk 的真实 Gaussian trial estimator，支付 kappa_R/t 尾；IFP 另显式放入平凡上界 1。IFP19 与 AH17 同按固定 T 先取原 SQ、delta_R→0 的尺度极限，再 T→∞，得到 IFP6=AH18 的全有限强度 **centered** H 消失。IFP7/20 对应 AH19 的 Q−(mu²−P) 近似，均保留 EH=−P 与非零 mean contribution。

因此后续采用应把 IFP/AH 作为实质重合的两份证明及各自既有独审记录并列，不能把两份同结论当两项不同的数学进展或累加成额外审票。AH 的 WS 接口另明确给 all-real kappa_R≤L_*；IFP 的固定半径不等式本身不需 SQ，而其文字仅在 SQ 渐近中调用 kappa_R bounded。本接入不改写任何原文量词，也不以此较窄调用否定其论证。

## 3. WTC 的确切新范围：同一 partial record 下的源尾付款

WTC3 的目标可以是任意绝对可和的确定实系数 b，分母始终是原 V，观察率仍为原 q。PAT 的反向核/source correction 被完整重构；以 h=1/2 的转移常数 384，结合目标范数因子 (3/2)²，得到

\[
 \mathcal Q_b(t;I)\le864\operatorname{Var}(X_b)/V.
\]

当 b **实际支于所观察 I** 时，合法 Gaussian estimator 另给

\[
 \mathcal Q_b(t;I)
 \le\frac{864\sum_{i\in I}b_i^2/q_i}{V(t+1/2)}.
\]

现在只在同一个 O_I(t) 下按第一 source slot 的线性性分 X=X_(w1_I)+X_(w1_Ic)，用 L²(Omega;ell²) tensor 范数的三角不等式，而不是假设 tensor 随不同观察集单调，得到 WTC5：

\[
 \sqrt{\mathcal Q_w(t;I)}\le\sqrt{864}
 \left[\sqrt{\frac{\lambda\sum_{i\in I}w_i}{V(t+1/2)}}
             +\sqrt{r_R(I)}\right],
 \qquad r_R(I)=\operatorname{Var}(X_{w1_{I^c}})/V.
\]

这是所有实 R、全部有限 t 的原-law 不等式，尚不需要小 defect。正源与 G≥0 另给 r_R(I)≤kappa_R sum_(Ic)w/W。PFT 的 26/75 条件矩增量机制对确定可数 I 给强完成；它没有把有限观察的条件 spin prior 误换成 I 上的自由模型。

PAT5 已经给任意有限窗口的固定强度区间 tensor 消失。WTC6–7 将该紧区间输入与上式组合，扩成 **遗漏原 source 方差 r_R(I)≤epsilon_R→0 的确定窗口全类** 的全强度绝对 tensor 消失，仍只在原指定 SQ、delta_R→0 分支。任意预定 L_R/R→∞ 的 Gaussian cube 足够；无需把其增长速度与 defect 速度绑定。固定宏观 A 的窗口只给 Ce^(−A²/4) 极限余项，还需单独 A→∞。

这比 PAT 的 complete-bulk tail 确有不同适用域；不是对完整 bulk 同结论的重新命名。它仍未付 PF18/CM27 相对 J3 的预算。CM moving-source、t≤1 和定量 cutoff 的归属按 WTC/完整审稿保留，但本接入未额外打开 CM 全文，不能继承两位作者的 CM 全读。自然 microscopic plane 的遗漏方差不趋零，hard/native pins、观察值选择窗口、一般 adaptive records 和改成 natural-plane rate 都不在 WTC 域内。

## 4. 对 AE 的影响：已有 Hessian 输入可并列，平方/能量新步骤仍分开

AE6 的 h_R 可在今后的新采用文字中注明 IFP6 与 AH18 的同一已付数学合同；这不要求也不允许改写 AE 已冻结的历史前提。IFP7 保留的是 **实际 posterior mean** 的中心化平方 mu²−P。AE8 进一步用实际 best linear predictor L_t、统一第六矩和 Cauchy–Schwarz，支付替换为 L_t²−p_t 的 normalized L² error。AE15–23 还用 PAT polynomial、全物理重复标签的零场 Lebowitz 符号、同噪声比较及完整 bulk 大 t MMSE，支付 Var(L_t²)≈2p_t² 的全强度校准。这些不是 IFP6/7 自身的同义改写。

WTC 给 near-complete partial-window **tensor** 合同，并不在所读文本中陈述 AE 的全 partial-window centered-square/energy 定理。把 WTC 接到两源收缩时尚有原 26 W W_tail Q_I 及后验源平方误差等具体费用；只知 r_R(I)→0 不能不加推导就宣布原逐项 crude tail 全消失。本接入没有创造或采用这样的新组合定理。

三者都不能删除 physical quotient 上的真实条件二次投影。IFP 的 contraction 留下 E[(mu²−P)/V|O]；AE26 留下 E[(L²−p)/V|O]。共同 orientation、非对角 terms 和实际 q prior 均不能按独立 bit 处理。全强度 raw even 本来也不趋零：fixed-R 强观察恢复 X²−V，normalized energy 为 2−2delta_R。

## 5. SOC 只封住指定 direct-allocation 线性证书

SOC 原 actual source/spin covariance block 给 cc^T/C≤K_a，从而 sum a_i s_i≤rho_a，A_a=sum a_i s_i²≤s_I rho_a，其中 s_i=F_i²/C、K_a=D_sqrt(a) G D_sqrt(a)。这是 spin G operator；direct overlap 输出的 covariance 则是 I+D_sqrt(a) G^(circ2) D_sqrt(a)。两者不互换。

对真正 direct Gaussian channel Y_i=sqrt(a_i)q_i+N_i，原 odd source d 的线性投影精确为

\[
 L_a=v^T(I+M_a)^{-1}v\le A_a\le s_I\rho_a,
 \quad v_i=\sqrt{a_i}s_i,
 \quad M_a=D_{\sqrt a}G^{\circ2}D_{\sqrt a}.
\]

完整 odd posterior 能量 **大于等于** L_a。若 U_a 是同法则 even 上界，则线性证书 [L_a−U_a]_+ 至多 L_a；因此 SOC 不是物理 delta_R 或完整 odd 信息的上界。已有 BS7/NCS 等源码中的 rank-one source-covariance 机制与 SOC3 的线性代数一致；SOC 本稿的具体用途是把该 spin norm 与 peer336 PS 的 direct applicability domain 精确相接。本接入不作全仓首次引理判断。

PS23 必要域 36t rho<1 给 L_(tu²)≤s_I/36，不声称该一个条件足够使用全部 PS23。SOC9–13 对 direct PS6 的精确强弱域使用 c0=6^(−1/(1−r0))、e_i=b(r_i^+) 与真实 balanced-bit regression b(r)≥r/(1+r)，得到

\[
 \rho_{r^-}\le c_0(1+r_0)\kappa,
 \qquad L_{r^-}\le s_Ic_0(1+r_0)\kappa\le s_I/3,
 \qquad\kappa=\|D_{\sqrt e}GD_{\sqrt e}\|<1.
\]

zero-rate 坐标、重复物理点、奇异 covariance 都保留；归一化始终要求原非零源 C>0，不能把 audit 的简略“零 source”措辞解释成允许除以零方差。真实 even posterior theorem 的其余 strict margin/determinant/countable 条件没有被 SOC 取消。所读 SOC/完整审稿完整陈述并重构该 PS 接口，但本轮没有另抓 PS/CB/GA 全文，故采用深度止于这些有明确合同的引用接口。

WS/CB 的 full Gaussian 原源及已引用临界 infrared 界给 s_*(R)=lambda_R²/V_R≤C/R，对全部实 R≥1，不加 SQ 或 delta→0。因此整个上述线性证书在这两个 direct 域内至多 O(R^−1)，不能靠位置、重复次数、trace 比例或许可时间优化得到常数幅度。外部红外 primary 没有在本轮重读；其来源保留于所读稿件而不冒充本人的全文核验。

**这一限制不迁移到 AE 的 physical quotient。** direct e=b(r)，physical quotient e=b(r)²，观察坐标也不同；SOC 自身明确不把 diagonal domination 或该 raw linear span 公式搬到 quotient。它既不支付 AE26 的 conditional quadratic，也不排除 quotient 的 nonlinear odd 路线、其他 operator 域或原 native 正机制。

107 report 还转述历史 fixed-patch/single-pin 接入卡及待付正响应。本轮只读到 report/audit 对该卡的表述，没有取得卡本身或其 peer339/Defect 祖先正文，故不作为新的原-law正幅度结果或完整卡审查采用。108 的新 TIP 正文同样不在此次源范围。

## 6. 保存、风险与实际执行

`acquisition.json` 保存真实 13 GET 的 commit 返回和 12 个文件原串；`snapshot-binding.json` 保留真实 commit→tree 与该完整树的指定 leaves，未把 trees/{commit} 的 alias 当真实 tree。`sources/` 是12份逐blob验证的固定 canonical；`raw/` 是两 archive 的12份原串；`comparison/` 是7份历史比较源码。完整身份、精确 two-LF 映射及 source-read scope 另列 JSON。

六个 canonical 数学稿的导航之外与各 raw 原件逐字相等；因此历史 pending、作者/审者角色、proof 首次取得时序与所有数学显示串均未被重写。原 archive 中有历史身份 helper 的代码字符串，仅作为数据保存和显示，**没有执行**。本轮 Python 仅 `uv run --no-project python` 自写 metadata：JSON、字节、哈希、复制和范围计数；无数学程序、数值测试、received helper、仓库写入或远端写入。

最需保留的风险边界是：IFP/AH 重合不加票；WTC partial-window 的遗漏方差条件不丢；AE square/energy 的 complete-bulk 限制不自动扩大；SOC 的 linear certificate 上界不反向为完整后验/deficit 上界，也不从 direct 输出迁到 physical quotient；既有 source/metadata 读取不代替本人未读的 primary 或祖先。所有已冻包保持原字节，当前同 unit 后台仍在提交的事实不被假定停止。原统一正幅度与完整非高斯共形极限继续 OPEN。
