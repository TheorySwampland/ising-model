# 同 unit 第 117 批 TGT / SEP 限定只读接入

Ising 3.3.3；接入者为当前 /root/new_unit_intake；2026-10-09 UTC。此包是来源接入与适用域比较，不是第三份数学独审：新增上游票为 0。原始三维临界最近邻 Ising 非高斯共形标度极限目标仍 OPEN。所有旧冻结包、仓库及远端均未改动。

## 1. 固定版本、编号与真正发生的读取

固定 commit **5347718fe0223d4e4d957537feedf033aec95495**；本轮 fresh Git commit API 直接确认其 commit.tree 为 **9d40c95e61331d256243e56be24ac6e8e060ea99**。此 head 的自身提交是 peer337 batch008，不能把它当作 TGT/SEP 的作者提交。13 次固定 ref 文件 GET 的完整正文均保存；各 blob、mode、size 与 root 已取得的该真树 snapshot 精确匹配。该 snapshot 的 truncated=false；本轮没有重新 GET 整树，也没有审核全仓叶保留。

初始委派称“batch116”，但实际 TGT/SEP 主稿对应报告、审计及两个 JSON 均标 **batch117**。旧 input/publication-batch116.json 是前一 QVL 实际收据的路径；路径号不代表当前数学批编号。root 已收到并确认这一校准。未冻结的工作目录最初也使用 own116 别名，本次第一项身份打包操作把它改名为当前 own117-source-tail-endpoint-intake；取得的 receipt 文件名仍保留原任务别名，不伪造获取历史。

| 完整读取对象 | LF | 当前 canonical Git blob |
|---|---:|---|
| TGT 主稿，TGT1–17 与全部 prose | 209 | f73edda92628f50216e4d677d4c7f65e63d05bee |
| TGT 完整既有审稿 | 209 | d5729e8c8e9069331077ba2a00956de6512235fd |
| SEP 主稿，SEP1–9 与全部 prose | 127 | cde4fb67224797b1b662b7d886634baee90afbc8 |
| SEP 完整既有审稿 | 137 | 06946d19264338083d0512ff6fe35c93d2f9f5a5 |
| 同批报告 | 223 | ca4f9338fe1cf053abd416cdc490d19d91872618 |
| 同批来源审计 | 31 | 3c58be8c958d67f006e64e6b40205b67457b1d50 |

这六件共 **936 LF**，其中四数学正文 682 LF。另外 fresh 全读 LFR 243 LF；LFR-review、QVL 主审、LG 主审及 BW/SX 所用旧范围分别记录在 read-scope.json。fresh 去重语义行数合计 1927 LF，其中完整件 1179 LF、选读 748 LF。精确保留而未全读的 JSON/旧 source 不计入这一数字；相同 raw/canonical 数学串不重复计读。三个巨型来源 JSON 仅做身份、映射、角色、限域和发布状态的有限字段投影，不冒称全文语义阅读。

## 2. 原串、导航与既有角色

八件 archive 对象的完整 UTF-8 字节、LF、SHA256 和 Git blob 全部独立重算相等。四篇 canonical 与 raw 的差别恰为标题后各 2 LF 导航，新增字节分别 404、365、411、372；按记录的 JavaScript UTF-16 偏移 64、93、62、62 重建，四个正向与逆向等式均逐字成立。17、17、13、9 个显示公式块也分别相同。这些是文本身份检查，不是数学程序或额外审票。

raw TGT 主稿/审稿 blob 分别为 bdc8bb33301823221c8627b94fe6f1a5e4b579b2 / d23e52077ff24b29405f9bc33dcad37fe76241f8；raw SEP 主稿/审稿分别为 ec0ea94ae0ea6413ba0e5bcb7232de25ddb3a139 / 569dcb42488597062a8031c07bedb3756ee70abc。其历史 candidate 文字保留不变，既有 PASS 从完整审稿和整合记录读取，不把原稿历史时态改写。

上游记录称 TGT 作者 /root，完整非作者审者 /root/tgt_independent_review，PASS / 0 必修；retained_profile_continuation 已接触冻结前证明，native_query_intake 也在冻结前被动接触工具摘要，两者没有被算作 TGT 新独审。SEP 作者 /root/review_native_initial_cost，审者 /root/native_query_intake，PASS / 0 必修；后者是旧 QVL 作者，前者是旧 QVL 审者。以上是这一并发来源自行保存的角色和时序，不因名称相同而自动合并为本线程代理身份；本轮未亲历那些历史动作，也不继承其底层阅读数量。

本接入者的 FUI/SX/RS/SO/RM/HC/CP 等作者及旧祖先审查角色保持原账；本轮不贡献 TGT/SEP 新证明，不重发 LFR/QVL/BW/LG 的 PASS。publication JSON 明说是 nonforce expected-parent CAS 的预提交清单，不是新 CAS 实际回执；本轮实际 fixed head 的内容读取仅证明这些路径在该 commit 中存在且字节核同。未读取当前三个导航全文，故不另证全仓保存或发布动作。

## 3. TGT 真正新付的几何输入与继承接口

TGT2–7 在原无限、齐次、零场临界态中，对非负源用两槽协方差顺序，再用六个整数平移完整 Gaussian 源的 L² 三角不等式。无须独立性，也不换 Gaussian 宽度或目标方差。对于整数 n≥0、每个实 R>0，
\[
 r_{\Lambda_n}=\operatorname{Var}(X_{w_R1_{\Lambda_n^c}})/V_R
 \le 36e^{-n^2/R^2},\qquad
 I\supset\Lambda_n:\ r_I\le\min(1,36e^{-n^2/R^2}).
\]
尾方差式允许任意确定 I，包括无限 I；它本身不支付无限观察者 UI。对被遗漏正包络控制的 signed 源，绝对值双槽比较也给第二矩上界，但后续 TGT 的完整后验定理仍是原正目标 X_R。

继承 LFR12 的真实 spin-plus-independent-Gaussian 投影估计
\[
 \sup_{t<\infty} E D_{t,I}^{4}/V_R^2\le 6\Theta_I r_I^2,\quad
 \Theta_I=\max(1,H_I/c_{\rm FE}),
\]
以及 BW 的原 infrared 行和 H_I≤C(1+n²)，得到有限、确定、两固定倍数 cube 之间的窗口族。这里 c_FE=½ sech²(6βc)，与下节 edge tilt 常数不同。该无对数矩机制和 signed cumulant / checkerboard 输入归回 LFR 及其祖先，不归为 TGT 新证明。

TGT12–17 选择
\[
 n_R=\left\lceil R\sqrt{\log(e+R)+\tfrac12\log\log(e+R)+\omega_R}\right\rceil,
 \qquad \omega_R\longrightarrow+\infty .
\]
ω_R 可任意确定地快速增长；z↦(1+R²z)e^{-2z} 的单调比较保留了 ceiling，给 ε_R=36(e+R)^{-1}[\log(e+R)]^{-1/2}e^{-ω_R} 和 ζ_R≤C(1+ω_R)e^{-2ω_R}。原完整与原支撑最佳线性预测的 centered squares 的平方 L² 误差 ≤32ℓ_*√ζ_R+2ζ_R，无需 δ-collapse，适用于所有实尺度的大 R 和所有有限强度。

只有后验 Q_{t,I}=E[X_R²−V_R|Z_I] 的完整目标平方逼近才复用旧 NQ/LFR 的 **原 UT/PAT/NC SQ 列表及同一 δ_R→0 假设**，其误差 ≤2a_R(ε_R)+64ℓ_*√ζ_R+4ζ_R。不证明该分支存在，不扩大为全实尺度 posterior 定理，不将 sup_t E 改成 E sup_t，也不引入 t=∞ 或自适应 I。

BW 已支付固定 A>1 的 Gaussian 球窗口和原方差/row-proxy接口；SX 已支付任意 signed |b|≤w 的遗漏预算和行和受控的 countable observer 延拓。TGT 新付的是 cube 的整数平移尾输入以及继承 LFR 后的明确 endpoint 窗口。cube 与同半径 Euclidean ball 不可等同；该充分 log-log 系数没有必要性或最优性主张。TGT 未自动扩大为 SX 全类的同一新后验率，若要组合仍须逐一验证其 signed 归一化和 observer 条件。

## 4. SEP 的实际法则、正局部项和累计付款

SEP1 在真实零场铁磁剩余自由图 H 上、非负完整源 w 中保留 repeated endpoint 项，证明
\[
 \operatorname{Cov}_H(X^2,\sigma_i\sigma_j)
 \ge\min(w_i,w_j)(1-G_H(i,j))(F_H(i)+F_H(j)).
\]
其与既有精确单边 tilt 组合，最大度 6 的常数为
\[
 c_{\rm edge}=
 \frac{\tanh\beta_c[1-\tanh(6\beta_c)]}
 {1-\tanh\beta_c\tanh(6\beta_c)}>0,\quad
 \Delta_eV\ge c_{\rm edge}\min(w_i,w_j)[F_H(i)+F_H(j)].
\]
断图、bridge 和碰撞端点仍在原范围。孤立顶点的源保留；只支持一端点时这个 min 下界为零，故非任意源 sharp 结论。

实际 proper Q 的 ordered marks 权为 w_aw_bw_xw_y g(a△b△x△y)/(cV²)，实际两流源为 (a△b△x△y,0)，而原 NS nominal rule 从 (a△b,0) 起步；c=EX⁴/V²=3−2δ。T 在 target-separating query 前停止，其他上游允许的 overshoot 不自行删掉。H_k 是此前实际已查询边删除后的自由图；其 F_Hk 是该图的 free-spin potential，既非 current record 条件自旋势，也非初始 F_G。w、V 和原 Q 均不重采样。

QVL19 已支付普通 remaining-graph variance loss。SEP6 把上述点态正项压入同一账：
\[
 E_Q\sum_{k<T}
 \frac{\min(w_{i_k},w_{j_k})[F_{H_k}(i_k)+F_{H_k}(j_k)]}{V}
 \le c_{\rm edge}^{-1}\mathcal B(\delta),\quad
 \mathcal B(\delta)=\min\{1,3(2\delta-\delta^2)/(3-2\delta)\}.
\]
早停或 [0,1] mask 只减少非负费用，不是改变 selecting-law 后的导数计算。固定有限删边集的自由外盒与 source cutoff 限序先建立每一步真实 H_k，再用既有 QVL 与单调收敛延伸 actual horizon；不声称随机无限终末孔洞的完整自由态已构造。

每个实 R≥1，对两端点在固定 B_{LR} 中的查询，SEP7 给
\[
 E_Q\sum
 [w_iF_{H_k}(i)+w_jF_{H_k}(j)]/V_R
 \le C_{\beta,L}\mathcal B(\delta_R).
\]
这是新的、与实际查询法则吻合的 remaining-potential 收支，不可把 F_Hk 换成 F_G。SEP8 若改为两端点平方势，只得到 C_{\beta,L} λ_R \mathcal B(δ_R)。旧 SQ 上 δ_R≳λ_R/R³ 与 λ_R≳R^{3/2} 使这个上界证书不能自行趋零；这不是实际平方势总费用的下界。SEP9 的正有限尺度热响应也仅有 c_{\beta,L}/λ_R 量级，没有非零临界幅度。

## 5. 与 QVL / LG、原始问题的边界

QVL 的普通方差损失不是原记录中 measured odd response。其 fresh-spin 转移允许在 current record 产生后，另取与该记录独立的原上场并作条件耦合；不能据此把上场说成给定 current record 的原自旋条件律。本轮 QVL 只读定义、结论/转移/限序所需段落，不重新审其未读取的三 pairing / RC 证明。

LG 处理同一 proper Q 的加权 KL 费用 w_R(z_k)D_k/(1+C_k)，保留原 actual target marginal q_tar，控制以 λ_R log(2+R) 归一化的时钟、位置及高核心尾。LG 的 δ_LG=3−c_R，而 SEP/QVL 的 δ=(3−c_R)/2，故 δ_LG=2δ；不能直接把两个尾式常数混写。LG 另外的 GI guard 结论仍是独立受保护观察，不自动覆盖整个 T。

SEP 的源权×势付款没有消掉 LG 的 core discount、位置权、KL normalization，也没有从普通自由删边损失恢复同记录的非零奇自旋 trial。已知 capacity 下界与 free-deletion 下界之间仍有条件方差修正；peer338 真 spin-query covariance 公式及 peer339 的不同 law 结果不因查询位置相似而转移到本记录。此处只沿 SEP 已明确的归属边界，不冒充重新读取这两 peer 的全文。

本批对四阶矩/窗口 frontier 有实质几何改进，对原 NS 则有实际 Q 下新的局部源端点累计预算；仍未付：任意近完整窗口的取消/UI、平方势 λ 损失、positive native odd response、正 Binder 幅度、原全实网格强场极限的唯一性及共形协变。原非高斯共形标度极限问题不因这两条上界获解。

## 6. 未用卡、执行与可复用性

B15 两张 source/use card 未在本轮 GET 或语义读取。报告和 audit 明确其 §3 有未独审的有限前缀组合，既非 TGT/SEP premise，也不是本次采用结论。本轮没有因来源账出现该路径而读取其 MR/LC 祖先。三个 navigation 的插入记录只保留原 JSON 字段投影，不代替当前正文或完整 Git 发布核查。

本包保存 14 个 fresh GET tool-return（13 file + 1 commit）、19 个精确源正文（含 6 个既有本地比较源）、8 个 raw archive 对象、身份/映射/实际读取范围、执行账与此接入稿。received helper、数学程序、数值 scan、枚举、Forum、仓库/远端写入均为 0。仅两次自写 uv 元数据操作用于构建与最终封存；工具输出截断后已按必要正文分段补齐，定位级巨型 JSON 输出不算语义读取。没有把上游 PASS 或角色时序当成当前新增独审。

