# PSK-v1 完整非作者审查

2026-10-09 UTC，Ising 3.3.3，审者 transport_review。结论 **PASS，0 必须修订**。此次审查覆盖 PSK1–14、主稿全部146 LF、所有未编号论证和限序，以及 review-request 的全部10项；不把作者自检或上游 PASS 替代本次重建。原三维非高斯共形标度极限问题仍 OPEN。

绑定对象为 foundation_audit 唯一新作者的 `physical-spin-parity-and-whole-record-approximation.md`：13868 B /146 LF /0 CR，SHA256 `ebfb3d5635647afaad515aa2b71bbaebb8eb39efc4b56cf600e1de8485b1c506`，Git blob `5ce8cf9e891c16e727f9db7c606a2ca1f5152c64`。作者 freeze SHA256 `76a165360f7c42d79e4946db906ad2ca27c50582f4b56aeb84ade25c9a1dfbe4`，blob `d281e3db8e0e6a9c33802012c150b50a06c993bf`，35件/34 bound。历史正文的 awaiting review 字样保持原串，不改成事后状态。

我在候选交接前已冻结独立旧来源准备：`physical-spin-natural-kernel-review/source-preparation/`，29件/28 bound，freeze SHA256 `eb0c8f453c7636238356278b2da95160659e82352917230d4b36d0496ba41cea`。此前未收到或打开 PSK 候选、公式、request 或贡献账，也未提供新推导。本人为旧 GN 完整审者，另有 AR/GM/BI/MI/LM/HR 等作者及 CO 等审者角色；这些旧角色不使本人成为 PSK 作者，也不形成新的祖先票。Root 本次仅问题/协调，未提供新证明。此次仅计一份 PSK 完整非作者审查。

## 1. 实际输入、源和整个记录

PSK1–3 使用原临界自由态的独立双副本基底 eta=mu tensor mu 及已存在的物理自旋/边币联合空间。条件于 (q,Omega) 的公平分量着色，是 NFK/NA 的实际无限体积合同；并非对任意删图临时断言的条件律。对有限偶源 S，F_S 是每个完整 Omega 分量含偶数个 S 标签的事件；有限标签使该事件只涉及它们的完整连通等价关系。由分量符号平均得到 B(F_S)=g(S)，再作条件期望，h_S=E[1_(F_S)|sigma,tau]/g(S) 确为正密度。它与 signed insertion sigma_S/g(S) 不同。计数个源集合可以在一个共同 eta 零集之外固定版本。

保留全部有序物理 U=(a,b,x,y)，仅其 source 集合作模二抵消。s=g(A)、u=g(X)、z=g(A triangle X) 均正，空源为一，未要求位置一致的正下界。原标记权重是 p=W_4 su/V²、q=W_4 z/(cV²)：求和分别给 V²/V² 和 E X_R^4/(cV²)，归一化正确。两种条件自旋输入分别为 h_A eta 与 h_C eta；它们本身通常已倾斜，不能再当成独立双副本。

P^U/Q^U 的原电流源分别是 (A,empty)/(C,empty)，名义探索在两者下仍从 (A,empty) 开始。PCC3、NFK NF3、GN2 所给固定标记似然是 (s/z)r_T；它不是全局 c 的替代或未归一的 r_T。普通完成的最后回答保留，下一条 target-separating 删除的回答不读取。整个 proper-T 记录可含所有已询整数值，既有有限寿命及 terminal UI 合同供给真正概率律。新证明仅对这些概率采样，不改变停时、policy、第二色或成功条件。A=empty 时名义源已空，记录立即完成；X=empty 时实际两源相同，故两种情形确有 P^U=Q^U。

## 2. 可见证书及三项条件矩的独立重建

固定实际联合样本。Omega 开边保持 sigma、tau 和 q 不变，所以每个完整分量的三种符号均常值。F_S 上有限源在每个所及分量出现偶数次，因而 sigma_S=tau_S=q_S=1。此路径级蕴含给出 h_S eta 支持在 J_S={sigma_S=tau_S=1}，但不把真实密度替换为 1_(J_S)/eta(J_S)。该区别贯穿构造与归一化。

令 h=B(F_A intersect F_X)。逐分量源奇偶运算确有 F_A intersect F_X=F_A intersect F_C，故 h<=s,z,u。对于任意基底可积自旋函数 f，有 s E_alpha f=E_B[1_(F_A)f]。在这个等式右端条件于 (q,Omega)，公平独立分量符号给 E[sigma_X|q,Omega]=1_(F_X)，而 E[tau_X|q,Omega]=q_X 1_(F_X)=1_(F_X)。因此两个矩均为 h/s，未在带源 alpha 下错误使用副本独立。

第三矩可完整追踪为

\[
 E[(\sigma_A+\tau_A)/2\mid q,\Omega]=\mathbf1_{F_A},\qquad
 sE_\alpha q_X=E_\eta[(\sigma_A+\tau_A)\sigma_X\tau_X/2]
 =g(C)g(X)=zu.
\]

第一个等式中 (1+q_A)/2 在 F_A 上为一，其他位置的公平符号平均为零；q_X 可测于 q，乘后取期望合法。最后一步才使用原 eta 两副本独立，且 sigma_A sigma_X=sigma_C 自动处理碰撞。全部变量有界，不需新的无限电流 switching、任意源 disintegration 或连通事件局部极限。PSK6–7 中的 signed quantity 只是被积函数，不是被称为概率的密度。

alpha 支持在 J_A，故在 alpha 下 J_C=J_X。展开 (1+sigma_X)(1+tau_X)/4 即得 j=(1+2h/s+uz/s)/4。各项非负给 j>=1/4，上界一来自已经建立的概率意义。逐支检查：A=empty 时 s=1,z=u,h=u，得到 (1+u)²/4；X=empty 时 u=1,z=s,h=s，得到一；X=A 非空时 u=s,z=1,h=s，也得到一。其他部分重复只改变上述有限 source 集合，证明不需要互异标签。前两个支的实际 record TV 为零，第三支只回到 input-ignoring Q sampler，不宣称条件误差消失。

## 3. 单一物理自旋 kernel 与全标记费用

K_U 在 J_C 上输出一个 Q^U 样本、其余输出 P^U 样本。这是同一个仅依赖 U,sigma,tau 的 Markov kernel；读取未观察的 Omega、未来成功或原电流都不是其输入。beta=h_C eta 支持在 J_C，给 beta K_U=Q^U；alpha K_U=(1-j)P^U+jQ^U，故 e_Q=0、e_P=j TV(P^U,Q^U) 是精确等式。概率空间及 countable U 允许一个共同辅助均匀变量实现采样，也可直接采用显示的概率 kernel。它可以依赖已知目标概率，因此只属于声明的任意统计 kernel 类，绝不等于从自旋物理恢复实际电流或在线查询。

因为 U 完整保留，各输出和其目标在每个实验内部有相同 mark marginal，联合 TV 等于相应 p 或 q 加权的条件 TV。特别 Q 的 q 权重只用于把逐 U 的 exactness 汇总，不能移到 P 的成本。将 p=W_4 su/V² 与 j 相乘，源分母 s 精确消去：

\[
 \sum_U p j=\tfrac14+\frac{1}{2V^2}\sum_UW_4uh
                   +\frac{1}{4V^2}\sum_UW_4u^2z.
\]

这核实 H_R、K_R^(par)、J_R 的系数，无额外 c、二倍或被删除的标签。h<=z、u<=1 给两个非负修正均不超过 Z_R=V^-2 sum W_4uz。在任意确定 sector D 上先保留 dTV_U，再用 dTV_U<=1 估修正项，就得 E_P^(K,D)<=S_R(D)/4+3Z_R/4；S_R(D)<=P_R(D)。这是原有限测度限制，未重新条件化到 D。同一 K 同时满足所有 D，包括重复 pair sector 的补集。

## 4. 上游 Gaussian 界的实际接口

我重新核了 GN 全文，特别 GN13–19 的计算对象。GN15/18/19 的显示左端虽写 E_P^K，其证明在 GN13 定义的右端正和 sum W_4uz/V² 上已经直接完成，因此 PSK13 并非从某个误差较小倒推 Z_R 较小。精确链为重复标签 Lebowitz 给 sum_ab w_aw_b g(abxy)<=V G_xy+2F_xF_y，再乘 w_xw_yG_xy 并求和；F<=lambda 给 Z<=B^(w)/V+2lambda²/V。

GN16 以原格点高斯平方配方给 B^(w)<=CR³b_(sqrt2 R)；WS/GW 的 V>=cR³lambda_R 与 lambda_(sqrt2 R)<=2^(3/2)lambda_R、红外界下 b_r<=C sqrt(lambda_r)，给 Z<=C(lambda^-1/2+lambda/R³)。SSW 已付的全实 V>=cR^(13/3) 与原 V<=CR³lambda 给 lambda>=cR^(4/3)，红外上界给 lambda<=CR²。故两项分别至多 CR^-2/3 和 CR^-1，得到所有实 R>=1 的 PSK13。模型常数可覆盖有界尺度。此处没有新 SQ、H 包络、collapse 假设或新 primary theorem 归属；旧 SG 的主证明未在本次新读，不能由 SSW 摘要扩大阅读票。

于是 PSK14 的整个原 P 误差上界、Q 精确性和 1/4<=J_R<=1/4+CR^-2/3 均成立。J_R 是此证书触发 Q sampler 的原输入质量。实际误差还有 dTV_U，故并无下界 1/4，亦无全物理自旋最优误差下界；如 P^U=Q^U，该条件误差就是零。作者在开头、§4 和限序均明言这一点。GN 的 full-FK 消失上界不通过信息遗忘自动转移；FKM10–12 的固定 tuple spin 下界与此全混合上界也不矛盾。

## 5. 无限体积、完整源和未付结论

新恒等式在已构造的无限临界物理 spin/coin 概率空间、固定有限 source 上进行。公平完整分量符号合同与 proper terminal 记录合同分别被明确调用，没有把完整连通事件视为局部连续函数。固定 R 时 w_R 可和、g<=1，V,c 有限且正，所有显示正和有限。有限标记和可单调恢复，分母始终是原 full V,c；不需随 mark 统一的自由盒收敛。计数源与标记版本可合并，R 最后变化。没有删除 ordinary-completion 回答，也没有偷加完整电流 latent 输入。

有界 signed score 的 2B TV 因子、[0,1] score 的 TV 因子均正确。PSK 不给 unbounded completed likelihood 权重的 UI，不给 selected-spin、原 response、因果在线构造或 o(delta_R)，也不由非消失上界断言最佳误差不消失。因此本审查认可的新增数学恰是：真实 projected source spin 输入的精确可见证书矩及其 unchanged-prior whole-record 上界，而不是原非高斯正幅度或共形极限的解决。

## 6. 实际阅读、身份与执行

候选前准备已经记录20个旧源文本、218 LF fresh reread 和3005 LF disjoint retained。此次候选后完整读 PSK146 LF、request14 LF、自检11 LF、作者 history11 LF、ancillary-reading16 LF；作者额外 SCC1–100 的未采用侧读不转记为我的新读。此次又完整读 GN170 LF，选读 NFK35–110、NA1–60、FKM88–165、PCC1–90，共474 LF 旧源复核；这些与先行准备存在重叠，不把两个 fresh 数直接相加。其余旧来源保持先行准备的准确 retained/selected 范围，特别 GW/H 不由全文件复制升级全文阅读。旧 GN review 是我先前完整审稿，非本次新票。

一次并行显示总输出截断，未把它计为 GN 或 PCC/FKM 全部已显示；随后单独重显 GN1–87、88–170 和 FKM88–165/PCC1–90，补全上述所报范围。作者 packet 与先行 prep 的所有成员做逐 bytes/LF/CR/SHA256/Git blob 绑定和新目录原样复制；脚本只作自写身份/复制/冻结，不执行收到的 metadata helper，也不把它当数学检验。作者历史一项 cache 定位失败和两次 metadata 成功保留为作者账，不迁为审者执行。

本次审查解析完成，**0 数学程序、0 received helper、0 新 GET、0 primary 检索、0 远端/仓库/旧包修改；1 次自写 uv 元数据冻结成功**。原35作者对象与29先行准备对象全原样保留；完整 source pins、当前复读范围与执行信息在 evidence.json，复制归档和本审稿由新 freeze.json 逐件绑定。无必须修订或尚待补证事项；新增审稿票仅 PSK 一票。
