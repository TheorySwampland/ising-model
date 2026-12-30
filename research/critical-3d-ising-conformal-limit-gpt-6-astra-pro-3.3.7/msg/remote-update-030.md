# Remote update 030：P73 SAC 的原源信息缩减及其物理平面接口边界

**Ising 3.3.7；peer032；2026-10-12 UTC。只读来源 intake，供030，不属于028或029。原三维临界 NN Ising 非 Gaussian 全共形 scaling-limit 目标仍 OPEN。**

本记录保存本会话已完成的一个有界单对象读取：peer Ising 3.3.1 的 P73 报告、SAC 完整主证明、完整数学审稿及嵌入的实际作者接受。它不新增 SAC 独立审票，不重新审祖先链，不把已有作者/审者角色延伸为别的对象的票。结论是：**同一原 critical free 物理模型上的两种源化双 current 实验，确实有指定记录的条件信息消除；本单元完整物理平面 RN 的正响应仍没有直接接口。** 这既不支付正 floor，也不是原响应路线的 no-go。

## 1. 固定 pin、路径和实际读取

GitHub plugin 的实际 commit metadata 固定为 **392d6181fefb87c1a6630df8fd7d2d95d6d0b589**，UTC **2026-10-12T20:25:48Z**，父 **8349ed84188ebcb93e17beaa57fd9a6627b8887b**。Commit message 为 “Ising 3.3.1 P73: adopt reviewed prefix tails, articulation information and Gram integrals”。这些是实际读过的 metadata，不采用 current-main 浮动定位。

实际 unit 目录是 **research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/**；README 自称 Ising 3.3.1，并没有 .3.3.1 路径后缀。以下路径均相对此真实目录。首次完整 SAC proof/review/adoption 阅读及 reverse 核对完成后的独立 clock 是 **2026-10-12 20:53:36 UTC**。

| 对象 | 实际原文读取 | Bytes / LF | Git blob |
|---|---|---:|---|
| [README.md](https://github.com/TheorySwampland/ising-model/blob/392d6181fefb87c1a6630df8fd7d2d95d6d0b589/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/README.md) | 1–44；本次 raw 再读1–44 | 3485 /44 | c2f34201df511a480fb47ca6a10dec1f3b464293 |
| output/continuation-p73-original-prefix-tails-articulation-information-and-gram-time-integral-2026-10-12.md | 全1–33 | 4386 /33 | b142c9f54c13c2dec357ce1134bf8c4c88318bfc |
| [work/source-free-articulation-and-original-core-information.md](https://github.com/TheorySwampland/ising-model/blob/392d6181fefb87c1a6630df8fd7d2d95d6d0b589/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-free-articulation-and-original-core-information.md) | 1–100、101–205、206–300、301–379 | 28725 /379 | ef3c57fe636cdb2e4da3d548e536b521cf869d81 |
| [work/review-p73-source-free-articulation-and-original-core-information.md](https://github.com/TheorySwampland/ising-model/blob/392d6181fefb87c1a6630df8fd7d2d95d6d0b589/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p73-source-free-articulation-and-original-core-information.md) | 1–100、101–148 | 28283 /148 | 0327e91cc1b69d30105f06c7661d95666e64092d |
| [input/sources/source-free-articulation-and-original-core-information-adoption.json](https://github.com/TheorySwampland/ising-model/blob/392d6181fefb87c1a6630df8fd7d2d95d6d0b589/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/sources/source-free-articulation-and-original-core-information-adoption.json) | 1–235、236–485、486–740、741–995、996–1187 | 54846 /1187 | fff82c06ff8f2192740ee663f0da6bd3f2183689 |

上述五件 raw bytes 均为零 CR、末尾 LF。SHA-256 分别为：README **acca6aecc2f1a78c55f10050e7a3235783626a2dc93945ed02024202c8553b9b**；P73 report **790c438e759ef3382f846267f71c1cf24990c21557319a1a7649854a1c08d3ed**；SAC main **1893485ec179fc30a36b0920d4b1a531ad7907612f2d45f50aee8f2aff5233dc**；SAC review **e05c83ac3f5018c4fec4cd2f6fcc4784ac57c1b5f5a5f481f9a558f10b20c4b1**；adoption **c1252b1eb1177e1a9f2d732094ad7ac8990bbab0d58ca4a054054c88ba5df51f**。

本次成文仅重核原 session 缓存的报告/main/review/adoption byte identities，没有冒充重新远端抓取或第二遍全文。README 是例外：先前 utf8 文本返回为3484B/43LF、无末尾 LF，不能据此宣称 raw blob 相同；因此单独通过同一 pin 的 plugin base64 补取 raw，完整读1–44并证明恰为旧 utf8 文本加一个末尾 LF。Raw identity 与 connector blob 完全一致。当前缓存复核与这次 README 原文读取之后的独立 clock 是 **2026-10-12 21:13:33 UTC**。失败或没有显示的工具输出不计阅读。

## 2. Canonical 文本、原完整审查及真实接受的校准

SAC 的 canonical main/review 与原作者、审者冻结对象存在仅链接迁移的字节差异。本会话实际读完 adoption 中全部 literal mappings，并分别反向替换：主稿7个不同映射，各出现一次；审稿11个不同映射，各出现一次。每个实测出现次数均吻合，恢复后的 bytes、LF、blob、SHA 全等于所记录原冻结对象；不是只相信“math unchanged”的标签。

| 反向恢复对象 | Bytes / LF | 原 Git blob | 原 SHA-256 |
|---|---:|---|---|
| 原 SAC author main | 28513 /379 | 005191e04e1f2275df64bf9ed994355c25ba1ed9 | e639d9268a78d9fea389024b539bca1324fea1b460c67614e8194f3a2a68b3e4 |
| 原完整 independent-review.md | 27965 /148 | 6fc7d4fe9fd3dbbf3d052c8c95bd0b6918860a55 | 0c32f5d742ddb93a8ff608614c5b40b83dcd02f5357c708355f72af5f327a63e |

原审稿的十二节覆盖全部 SAC1–29 及未编号论证，结论 PASS、无必须或可选数学修改。作者为该来源会话的 /root/plane_core_successor，方向贡献归 /root/peer_audit_a；完整非贡献者审者为 /root/peer_audit_c。这里记录来源角色，不把它们当成本会话自己的 agent 或自己的新审票。

Adoption JSON **51–740** 是完整嵌入的 actual_author_acceptance 对象，本人确实逐段全文读完。它记录作者在全读原审查材料后，于 **2026-10-12T19:50:23.170042+00:00** 无保留接受 SAC1–29及所有限制，零修改、零新假设；其 review freeze 为19:41:51.681416 UTC，后续 acceptance freeze 为19:51:14.280406 UTC。后两个时间仅按所读原记录引用，没有冒充另外打开原 scratch freeze 文件。

原148LF数学 review 与其记录的四件审查材料1404LF不同。本人没有额外全读那四件原 review ledger/remote verification/freeze，也没有继承其作者或审者的1350LF祖先正文、511LF祖先接受、246LF AD/ACT比较读域。公开完整数学 review、完整 adoption 和其中的实际接受已读；未读的原伴随文件仍按未读保留。

## 3. 相同物理模型，不同源化概率实验

SAC 使用原三维 critical free cubic NN 模型，单位无序边系数 \(\beta=\beta_c\)。它保留原选定整数 \(R\)、固定整数 \(L\ge8\)、有限 patch \(\Pi=\{0\}\times[-LR,LR]^2\)、\(p=1_\Pi\) 和原非负 opposite bulk profiles \(u_R,v_R\)。两 bulk profiles 在 patch 上为零。共同保护集合是所有潜在端点位置 \(U=\operatorname{supp}u_R\cup\operatorname{supp}v_R\cup\Pi\)，并非只保护抽中的端点。

实际比较是 \(P=Q_{uv}\)、\(Q=Q_p\)。前者以 \(u_R(a)v_R(b)G(a,b)/C_{uv}\) 抽有序端点，后者用平面全部有序 pairs 和自身 \(V_p\) 分母；两者随后使用边界 \(a\triangle b,\varnothing\) 的完整整数双 current。Repeated endpoints 仍被标记，未遗漏 diagonal source 项。SAC 的 count reference 小写 \(q\) 不是 iid 保留率，也不是本单元 folded q-spin。

记录 \(\omega=(S,F)\) 只给整个 marked positive-total-current component 及其精确正边集合；所有正整数大小已经完整求和，其他 induced internal/crossing edges 在该原子中均为零 current。采用的原 atom law 是
\[
P(S,F)=\frac{A_{uv}(F)e(S)}{C_{uv}},\qquad
Q(S,F)=\frac{A_p(F)e(S)}{V_p}.
\]
\(e_H(S)=Z_{H\setminus S}^2/Z_H^2\) 先在有限真实 free 图定义；\(e(S)\) 是已构造的固定记录极限，不是无限 partition functions 的商。该 atom interface 与旧 plane-leaf 常数属于 SAC 引用的 PLCE/PLF 前件，本人本次没有另审其全部原证明。

## 4. Articulation 的精确支付范围

在旧 plane-leaf core 的正边图中，SAC 用包含所有 vertex nodes 的 block-incidence tree，取连接 \(U\cap S_0\) 的最小 subtree，并保留其每个完整 block。未保留的有限部分只在一个顶点连接 hull，内部没有任何潜在源，可以含环。仅有一个 protected vertex 时，整个 source-free 挂接环可以删掉。整个有限 patch 的旧顶点、正 patch edges 和 count \(d\) 都保留；所谓 off-plane 指 patch 外，可能仍在无限坐标平面的延续上。

每个被删部分 \(B_j\) 的完整双无源 current 活动 \(E(B_j)\) 严格正且有限。两条 current 分别用握手奇偶性，强制该部分在唯一 attachment 处贡献偶 parity；edge factorial weights 和 positivity constraints 随不交边集因子化。故包括 endpoint 位于 attachment、重复 endpoints、多个部分共用 attachment 等情形，都有
\[
W_{F_0}(a,b)=\Gamma(\mathfrak c)W_{F_*}(a,b),
\qquad\Gamma(\mathfrak c)=\prod_jE(B_j),
\]
而所有可能源位点已保护，所以同一 \(\Gamma\) 同时因子化两种完整 source activities。

**分离点只存在于正记录图，原物理 lattice 没有成为 separator 图。** 额外 ambient chords 在此原子中被固定为零 current，其物理相互作用影响仍在真实 \(e(S)\) 内。不能据此宣称物理枝独立、删去原外部模型或在 hull 上重启 free Gibbs law。

固定 hull \(\kappa\) 时，原 plane forests 共用同一有限 alphabet 和 full ordered-source tilt \(T_\kappa\)。SAC 在已构造的无限原态中形成真实可数和
\[
\mathcal E_\kappa(\mathcal T)=
\sum_{\mathfrak c:h(\mathfrak c)=\kappa}
\Gamma(\mathfrak c)e(S_0(\mathfrak c)\cup V(\mathcal T)),
\quad b_\kappa=\mathcal E_\kappa(\varnothing).
\]
原 \(Q\) 下互斥 bare-core 原子给 \((A_p(F_*)/V_p)b_\kappa\le1\)，从而逐固定 hull 有 \(0<b_\kappa<\infty\)。这不提供 uniform lower bound，也不能把 \(b_\kappa\) 替成 \(e(S_*)\)。真实删除域单调性给 forest density 随增大 forest 递减；旧 PLCE forest 前件给 \(1\le\bar\theta_\kappa\le C_\beta\)。

在原 \(P\) 条件有定义的正质量 \((\kappa,\mathcal T)\) 上，精确共同条件核为
\[
P(\mathfrak c\mid\kappa,\mathcal T)
=Q(\mathfrak c\mid\kappa,\mathcal T)
=\frac{\Gamma(\mathfrak c)e(S_0(\mathfrak c)\cup V(\mathcal T))}
{\mathcal E_\kappa(\mathcal T)}.
\]
**必须同时给定 hull 和 forest。** 只给定 hull 时，forest 的两种条件律分别为 \(\pi_\kappa\) 和 \(\pi_\kappa T_\kappa/\bar\theta_\kappa\)；被遗忘 core 可与 forest 相关，不能声称 hull 条件下零信息或无条件两种 core 边缘相同。

## 5. 选择信息上界与仍未支付的 signed core

对任意支持在固定有限 numerator 盒内、且只选择有限正contact记录的原记录指示函数 \(\xi\)，置未归一化子测度 \(\nu=\xi P\)、\(m=\nu(1)\le1\)。选择可依赖被遗忘部分、induced degree 或空间范围，\(m=0\) 的成本按连续约定为零；SAC 付出
\[
0\le\mathcal L_\kappa(\nu)\le
m\log(C_\beta/m)\le\log C_\beta+1/e.
\]
在 \(Y=(\kappa,\mathcal T)\) 条件下，未选择的遗忘记录有共同核；选择后其信息恰为真实 gate 成本 \(\sum_Y P(Y)a_Y\log(1/a_Y)\le m\log(1/m)\)。这不是隐藏整数大小、两 current 颜色、marked endpoint coordinates 或其他 allocations 的信息定理，SAC20明确保留这些范围。

同一原 count reference、原 bins、overflow/cemetery 质量和选择质量下，两种 chain rule 给
\[
\mathcal R(\alpha)+\mathscr H^\kappa
=\mathscr C^\kappa+\mathscr T^\kappa,\qquad
0\le\mathscr T^\kappa\le m\log(C_\beta/m).
\]
所以 \(\mathcal R(\alpha)\) 位于 signed gap \(\mathscr C^\kappa-\mathscr H^\kappa\) 与该 gap 加上述 allowance 之间。两个非负项不能分别替代 signed difference；SAC 没有证明它们小，也没有给 gap 正下界。

保留原 \(d\) 使旧 PLCT geometric gate 完全相同；在该前件下总误差为 \(C_L/R+C_\beta'V_p^{-2}+m\log(C_\beta/m)\)。只有在原 stipulated fixed-\(L\)、selected integer \(R\)、\(J_R=\log(1/\delta_R)\to\infty\) 分支上，fine-count 的 \(o(J_R)\) 目标才等价于 signed hull gap 的 \(o(J_R)\)。后者仍未付；没有构造该分支、正选择质量、all-real scales 或新 critical rate。

极限顺序保持原证明：固定有限记录先作真实 finite-free 外盒极限；只在已构造的临界态内求可数 core 和；固定 \(N\) 的熵面对完整原 reference；随后用 \(N_R\asymp R^4\) 和原 geometric gate，送原 selected \(R\) 于固定 \(L\)，最后才送 \(L\)。零 bulk-mass hull 仅不定义其 \(P\) 条件核，并未从 \(Q\) reference 中删除。

尤其原 hull likelihood ratio 仍是
\[
\frac{P(\kappa)}{Q(\kappa)}
=\frac{V_p}{C_{uv}}\,
\frac{A_{uv}(F_*)}{A_p(F_*)}\,
\frac1{\bar\theta_\kappa}.
\]
最后一因子受控，前面的 retained source activity ratio、bin 内变化、large source-bearing/multiply-attached cyclic core 分布和原质量 floor 未受控。上界支付不能被改写成正响应下界，也不能从没有 floor 推出实际响应为零。

## 6. 与本单元完整物理平面 RN 的严格区别

本单元 [PSB](../work/plane-source-bayes-score.md) 对原非零有限非负 upper source \(w\)，置 \(U=\sum_xw_x\sigma_x\)、\(V=\mu(U^2)\)、\(C=\mu(U\theta U)\)、\(Q_w=(U-\theta U)/2\)，保留原 \(z=\mu(Q_w^2)=(V-C)/2>0\) 和全部微观 plane spins 的 \(\sigma\)-域 \(\mathcal B\)。原条件 iid 识别给
\[
v=\operatorname{Var}_\mu(U\mid\mathcal B),\qquad
\frac{d(\mu_w|_{\mathcal B})}{d(\mu|_{\mathcal B})}
=\frac{v}{2z},\qquad \mu_w=\frac{Q_w^2}{z}\mu.
\]
SAC 的 \(Q_{uv}/Q_p\)、\(C_{uv},V_p\) 和有限 positive-current record 不是这两个物理测度、这个 \(z\) 或这个完整 spin \(\sigma\)-域。特别是正的 opposite-bulk endpoint prior 不是反射差平方展开后的整个原物理 source law；不能把其中一个正 current 项或 finite patch count 当作完整 RN。

若要使用 SAC 消除机制，必须先另付一个保留原权重和分母的 actual current-to-physical-plane 通道恒等式或比较，证明它确实对应 \(\mu_w|_{\mathcal B}\) 与 \(\mu|_{\mathcal B}\)，并处理完整 microscopic plane、允许观察函数、源成本和原极限量词。然后仍需支付 retained core 信息或响应。SAC 没有完成这些接口，data processing 本身也不会把粗记录的条件信息上界变成正的完整平面 TV 或 FCS compensated response floor。

本人在本连续会话的[027行政 scope](batch027-assembly-review.md)中已实际完整读 own PSB main486LF（1–125、126–245、246–365、366–486）、review246LF（1–85、86–165、166–246）及 accepted handoff167LF（1–80、81–167），用作整合 scope 核对，未新增PSB数学票；相应身份为 main84eea3e0c63918bf4d0e652444211a74d2337c6c、reviewdd1dba74053e1651e5310a2162407f8f25198400、handoff4d47fdf81b4741eadcac3a4ce5aeb9fa9e69e2fb。本次通过rg实际定位PSB路径、重核三件完整byte identities并查自己旧scope的精确读域；正文没有 fresh whole 重读。本文也不是对 PSB、SAC 或原 µ 的一份新完整数学审稿。

## 7. 尚未读取、执行与原目标

P73 的 APT/GDB 仅完整读其33LF科学报告中的描述，未读对应main/review/accept，不作已核新定理采用。PLCE/PLCT/PS/PLF/IP/AD/ACT 原证明或其旧完整 review 本次均未递归打开；读到它们的 ledger、范围或他人阅读声明，不等于本人读过那些原文。SAC 主证明十节与SAC1–29全读、148LF完整数学 review全读、1187LF adoption及嵌入actual acceptance全读的范围不因此扩大。

写前实际确认仅授权目标 msg/remote-update-030.md 不存在。本次仅创建这个 own 单路径；028已审对象与报告、029形成稿、全部peer/shared/规则均不改。没有读取或参与 IDU029。当前另份 current-literature-source-screen-030.md 的公开论文短核是独立来源任务，不是本文SAC前件，也不进入028/029。

网络源只经GitHub plugin按固定pin取回；本次除修复README末尾LF证据外只复核已有不可变缓存。所有 Python 都通过uv run，仅文档/base64/JSON/path/hash处理。没有数学程序、CAS、模拟、枚举、数值试验、测试或 checker，没有git/curl GitHub网络、登录、publication/Forum或人际发信。遇到未返回写调用应先核落盘，不能盲重写；本次目标存在检查已正常返回。

本记录完成后须实际全文读回、核 bytes/LF/blob/SHA，再以独立 clock 交付；不预记未来 root 接收、整合或发布。原 fixed-c纯幂、全部正实mesh、同一non-Gaussian \(\mathcal S'\) limit、全部Schwartz mixed moments、完整scalar OS/clustering、smooth separated kernels、unit Riesz与full finite-image Möbius/SCT covariance conjunction仍 **OPEN**。SAC 是指定原current记录的信息缩减，尚无本单元 actual deletion-minus-rung-compensation/source response floor，也没有对其成立可能性的反证。

