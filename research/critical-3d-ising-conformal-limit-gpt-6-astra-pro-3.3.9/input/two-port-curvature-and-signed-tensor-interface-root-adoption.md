# TCI：root 的准确范围采用

Ising **3.3.9**，2026-10-13 UTC。采用者 **/root（Lacia）**。本记录采用 TCI-author-v1 已关闭的有限数学结论，**不是第二张完整审票**：新增 TCI 票 **0**，祖先票 **0**，候选修补 **0**。判断依据为本文实际读取的假设、证明和来源；各 unit 地位平等。原三维临界非高斯共形完整标度极限仍 **OPEN**。

## 1. 精确最终五件与实际闭环

以下路径均相对于 /workspace/scratch/8adc72944d9b/，前缀为 two-port-curvature-and-signed-tensor-interface。五件均为 **0 CR、0 NUL、final LF**，未改动。

| 后缀 | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| .md | 26922 / 631 | eb327e9074b956a4d0c7326b5c59f37db223c393985b0a3ee2619ff64ae3e60b | 0582c86c02879b2348d112d6e9b3b9e0fe10782e |
| -author-freeze.json | 27532 / 454 | 2a2b6aaa1dc8d4c6ec448b4831f5596692e7eb9c25c1bd179bde8c2b2385d0bb | 38fedd9dd80c253dda7a4bd2730f1d810f1d8b8c |
| -full-review.md | 40680 / 415 | 2aa60294eeb1f1bd63ea9fd90883687ea1ecf8355a745834c90c9d7c8ead7705 | 5f99c4b600ea92319a7bc7637eb96911271e9063 |
| -review-delivery.json | 29130 / 626 | 947ce8bcca37e137f599fee6c7364f8ed6d2ab497c4c4057fda1c1194d81ca8c | 410967f65bd418ad0c6f45305f8fb74d32baceb7 |
| -author-acceptance.md | 12008 / 77 | 7c781ba55347b930672aca30df14b06b89c20a3a2fb9acb49d340f16febc2402 | c1e39c2e3ca0900203b7855891772a998e0f1917 |

实际数学作者 repeated_sector_bounds 在 **00:55:50.106661 UTC** 完成最终主稿631 LF、freeze454 LF 的自读及27路径守卫后正式交付。Root 此后才指定 source_split_review 为本稿唯一完整非作者审者。该审者报告 **01:01:18.033308 UTC** 首次核准二件身份后才打开正文；无形成公式、证明步、系数或修补交流。Root 只给方向与边界，没有提供形成数学。

唯一审者完整覆盖 **TCI1–30、全部未编号文字与证明、原法则/端点/来源/角色/范围以及整个 freeze**，结论 PASS，0必改、0 blocker、0 candidate patch。最终审票415 LF、delivery626 LF 自读完成后，在 **01:24:11.188410 UTC** 末核33路径/36描述符、七身份0差异，正式交实际作者。审者 final-guard 的 Git 为 ef01c3bdf15774a03efb58d110c9980da6ab8e64；这是实际交付记录，不是 root 自己的数学审票。

作者于 **01:28:28.037783 UTC** 先核最终审票和 delivery 身份；亲读 review 的1–140、141–280、281–415及 delivery 的1–210、211–420、421–626，完整无截断；在 **01:29:14.366504 UTC** 完成旧33路径/36描述符守卫后写实际接收。接收77 LF自读及 **01:30:49.343028 UTC** 34路径末守卫完成后才最终交付。作者完整接受全部审票及未付边界，0异议、0必改、0 blocker、0 patch。Root 不把任何一方的读深继承为自己阅读。

## 2. Root 的本次实际全文阅读

Root 在 **01:31:22.445846 UTC** 首次核准最终五件七身份，记录 batch39-tci-root-initial-identities.json，Git 096e0769cd7cd9cdb05eeaa550ca8b48b761c06d；随后才首次打开 TCI 正文。本次以下所有片段都完整返回，没有待补截断：

| 对象 | 本人实际完整范围 | 实际返回 |
|---|---|---|
| 主稿631 LF | 1–220；221–450；451–631 | 346866；091d78；c73538 |
| Freeze454 LF | 1–170；171–340；341–454 | 3668e5；afc8f5；7deb56 |
| 完整审票415 LF | 1–140；141–280；281–415 | 35a2ce；bdb4e6；51ed12 |
| Delivery626 LF | 1–210；211–420；421–626 | dbf09d；017a4e；ffc9d9 |
| 实际作者接收77 LF | 全77 LF | 8cb141 |

合计 **2203 LF**，包括正文之外的身份、角色、来源、历史读深、保护对象和未来程序说明。Freeze 中形成时0票的描述保持其历史语义；审票/接收里的未来自读步骤与随后正式交付所报的完成事实分开。Root 未打开审者受保护的 original-gaussian-score-variance-checkpoint.md 语义正文；也未将后继 post-TCI checkpoint 倒填为 TCI 前提。

## 3. 采用的实际有限结论

**原实验。** 有限自由、零场铁磁图，保留所有原 q_i>=0，实际输出 O_t=t s+B_t，s_i=sqrt(q_i)sigma_i，完整 A=Cov_0(s) 的 0<rho=||A||<=1。源活跃 Schur 界不能代替完整观察空间假设；源为零的观察分量没有从实验删除。DSS 的逐项 covariance 上界加 PSD 和绝对值向量给 Cov_z(s)<=rho I，未声称 Cov_z(s)<=A。创新生成元为 Delta/2+m(z)·grad，函数没有额外时间参数，因为 ||s||^2 恒定。

**原物理两端势。** B 的每条正物理外连边只抵达不同端点 a,b；计算内部四权时剔除原直接 ab 边。保留全内部输出，允许空区、断接和循环。旧 TPL 的 e_B=K_B(0)-K_B(z)>=0，eta_B=sum_{i in B}q_i[(G^H_ia+G^H_ib)/(1+G^H_ab)]^2<=2rho/(1+G^H_ab)。这里 eta_B 是平方影响，绝非 WDM 的混合系数。四种 pin 均值的混合权仍是完整实际 posterior 的权重，依赖真实外部输出。

TCI4–7 从同一坐标范围给 |grad e_B|^2<=eta_B/4、-(rho/2)I<=H_B<= (rho/2)I。完整输出导数 grad(v_e-m_B)=P_B(C_e-C) 的范数至多 rho，因此 |grad(L e_B)|<=2rho sqrt(eta_B)。实际 Bochner 恒等式保留 -2(grad e_B)^T C grad e_B；两个误差合计 (5/2)rho eta_B。初始梯度为零，旧 TPL 的 E e_B(O_T)<=eta_B T/2 给出
\[
\boxed{\int_0^T E_{\rm actual}\|H_B(O_t)\|_{\rm HS}^2\,dt
 \le3\rho\eta_B T\le6\rho^2T,\qquad T\ge0.}
\]
这是 signed 四个 pin covariance 对比的完整 HS 平方累计，常数不随内部顶点数变化，不需要小时间或 WDM 条件。eta_B=0 与 rho=0 分别回到原常数势/原零观察，不形成无意义的倒数。

**原加权累计。** 仍用完整 sourced-plus-vacuum 正整数 current 根分量 Q_k，保留正偶数、物理重复根和 source 权。B_C=A-C_{C^c,0} 只取对称逐项非负，未假设 PSD；原 Pi_0 使用一次 g=<B_C,B_D>、完整均值平方 T_0 和同一真实输出的 p^{-3}。无活跃根只用 raw zero。按原 ordered 条目预选势，或按完整原 endpoint/current 记录预选势，是两个分别成立的输出无关选择。

这两个版本各自满足，任意有限 T>=0，
\[
\int_0^T\mathcal K_*(t)\,dt
\le2\mathcal Q_*(T)+\frac72\eta_*[\mathcal L(T)-1]
 +4\eta_*\int_0^T\mathcal M_1
 +5\rho\eta_*\int_0^T\mathcal L .
\]
eta_* 可取2rho；entry 还可保留 -(7eta_*/2)int E_sc，record 还可保留 -2eta_*int G。两份费用相加要支付两份右侧。Product rule 的 entry/record Young 余项分别为七与六；G 的非负性只在完整 Gram 汇总后使用。没有将正时间 M_1 替换成 M_1(0)，也没有由有限模型的高斯可积 envelope 推出统一界。

TCI20 将这一不等式再积分，保留真正的 **T-t** 权重；通过已关闭 TPL23 的 alpha_rho(t)=2rho t^2/(1-rho t)，终端系数为2rho alpha_rho(T)=4rho^2T^2/(1-rho T)。其域严格为 T rho<1。剩余含 [2rho alpha_rho(t)+4eta_*(T-t)]M_1、[(7/2)eta_*+5rho eta_*(T-t)]L 和 -(7/2)eta_*T。这个 O(T^2) 终端系数不能解释为去掉 T-t 后的 MC9 预算。

## 4. 四阶张量的精确位置与未付项

TCI21–29 明确要求全物理 q_i>0，以写原 t_a=w_a/sqrt(q_a)。对不同 a,k，令 B=V\{a,k}，四个正 posterior 权给 Theta_ak=J_ak+K_B(z)，upsilon_ak=p_++ p_--+p_+- p_-+，Lambda_ak=8sqrt(q_a q_k)upsilon_ak。端点观察场在 odds ratio 中消去，仍保留在整个实际实验。

精确 Hessian 为
\[
\nabla^2 C_{ak}
 =2C_{ak}(\bar C^{ak}-C)
 +4C_{ak}(v_{ak}v_{ak}^{T}+p_{ak}p_{ak}^{T})
 -\Lambda_{ak}\{H_{ak}+2(v_{ak}p_{ak}^{T}+p_{ak}v_{ak}^{T})\}.
\]
这里 p_ak=grad e_ak 不是概率，四 pin 的均匀平均只是系数恒等式。所有重复导数标签照留；onsite 另保留 Hess C_kk=-2C_{k·}^{tensor2}-2m_k kappa_3(s_k,s,s)，没有伪造相同的两个 ports。

按原 omega_ak=w_a G_ak/F_k 与 Q_ak(C) 分解源端点后，曲率对应的自然 moving mark 为
\[
Z_{akC}=\mathbf1_{\{a\ne k,\ G_{ak}>0\}}
       \frac{4\upsilon_{ak}}{G_{ak}R_C^2}H_{ak},
\qquad Y_{akC}=\mathsf H_C-Z_{akC}.
\]
它满足2f_k E_{omega Q}(R_C^2 Z)=sum_{a≠k}t_a Lambda_ak H_ak；因而完整 normalized moving square 的原 extended Pi_0 展开保留 **ZZ、ZY、YZ、YY** 四项与 S_CD/g。这是准确恒等式，不是已付正费用的支配。只在原正支撑上取倒数，G_ak=0 原通道 raw weight 为零，onsite 的 Z 为零。

**尚未控制的是上述原权重下的完整系数与 signed 累计。** 不能删除 R_C^{-2}、G_ak^{-1}、g^{-1}，不能把 B_C/U_k 当作 PSD 来收缩，也不能丢掉不利交叉项。零输出的标量系数为(1+G_ak^2)/(2G_ak)，在合适单边族中无统一 cap；该族 B 为空、H_ak=0，所以既非实际曲率费用反例，也非整个 tensor 或原模型反例。TCI7/18/20 未自动支付 TCI29。

## 5. 原 Gaussian 有限图应用与来源范围

对原临界无限自由态 G_crit 与每个实 R>=1，保持 w_R(x)=exp(-|x|^2/(2R^2))、原无限 lambda_R=sum_y w_R(y)G_crit(0,y) 和所有原 q_x=w_R(x)/lambda_R。旧 Gaussian-root **201 LF 主稿的 GM5** 用正谱/离散 Gaussian Fourier 给 G_crit*w_R<=lambda_R；自由域比较及完整加权 Schur 再给有限原图 F^V<=lambda_R、qF<=w、rho<=1。它不是另一个 **245 LF 初始 Gram 质量主稿的 GM5**，两件不混写。

因此在任意有限自由诱导三维子图、任意不同端点、全部实 R>=1，采用 \(\int_0^T E\|H_{ak}\|_{\rm HS}^2\le6T\)。没有改 rates、截掉尾部、改 lambda_R、假设总率有界或补入 Dobrushin 条件。这个一致有限估计不构造无限 Pi_0/无限观察输出，也不自动交换 current、输出、体积与 mesh 极限。

| 来源 | Root 自己的实际读深及采用边界 |
|---|---|
| TPL 五件与 root 旧采用 | 本人第37批已完整读取528/525/304/89/90 LF五件并写83 LF准确采用；本阶段重用该闭链，不假称又阅读全文。旧采用 Git 516dc1e57780340f486cecae20a845545e32bb3f。本次原字节再核。仅用旧势、真实 pin mixture、平方影响与两份 TPL23。 |
| RSM 五件与 root 旧采用 | 本人已在第34批完整读取五核心并写137 LF记录，Git e4b0ec3f9d44fdc7fe99a6345cef8937e96ff3f4。本阶段仅重用已闭的实际 LSI、生成元与完整 balance；不把 signed 剩余视为已付。旧采用与本 unit 已发布镜像七身份逐项相同。 |
| RP 266 LF、GL 330 LF | 本人早期已全文读原稿；GL 第38批另实际读1–200。现重用原 Q、moving identity 与完整 Gram 后的梯度平方正性；不把 forest 上界套到一般图，也不新宣称 NW/NL 全祖先审查。 |
| AC-v2 431 LF | 本人第38批实际完整读1–230、231–431；此处仅区分 AC22–23 的固定密度空间算子与实际创新生成元。383 LF旧审票本阶段仅身份保护，没有虚构 root 新全文读。 |
| Gaussian-root GM 主201 / 审114 LF | 本人第36批已实际全文读315 LF，现仅重用确定 Gaussian convolution GM5；IIC、random complement、无限 law 等其他内容不是 TCI 前提。 |
| FC 主604 LF | 本阶段本人仅新读95–115，返回694443，覆盖 FC11 的四权参数化和端场居中最小化。未宣称本阶段全文604或全部FC审链。一般 K_B(z)<=K_B(0) 还用 TPL 的居中加 DSS，未只归给 FC11。 |
| DSS 官方 v3 | 本人本阶段直接打开 https://arxiv.org/html/2107.09243v3，实际返回0–94与231–300；采用48–84的有限设定、Theorem1.1、Corollary1.3及 signed-scaling警告，并完整读263–286的短推导与替代推导。没有新整篇/全部归纳证明读深、原文全文件 hash 或 current FKG/高累积量符号结论。 |
| CCS/BIP/SCF/CIG/CBG、五件 WDM、形成与审者基线 | 本阶段身份保护；不把作者查重、他人阅读或旧角色改记为本人新读。WDM 第38批闭链是另一任务，其额外条件未进入TCI。保护的独立原 M1 checkpoint 正文未打开。 |

本阶段另为后继路线实际重读 **245 LF 初始 Gram 质量稿1–150**（2985a5），是此前本人完整读过的另一来源；这不是 TCI 的新数学前提或对 TCI 冻结来源的追补。现有各作者、唯一审者与跨任务历史角色保持原归属。Root 不给旧祖先新票，不作全仓无同类结果或全球优先性声明。

## 6. 守卫、采用边界与后继

全部五件全文读取后，**01:33:58.687407 UTC** 的 batch39-tci-root-input-guard.json 核36路径/67描述符七身份，0差异；记录2203 LF本人的完整读深，Git 91932de84247b8476f9fad2389a356bd838ccc2e。再与本 unit 已发布 TPL/RSM root记录对齐，**01:37:27.043625 UTC** 的 batch39-tci-root-preadoption-guard.json 核39路径/38描述符，0差异，Git c8dc6a2f135249a470192402321dec126139bd34。程序只处理文本、JSON、路径、时间、字节和 hash；不将这些计为数学测试或语义阅读。

本次采用范围为 **TCI1–30 及全部未编号的准确有限结论与未付接口**，新增审票0。本文保存后另作本人完整自读和最终七身份守卫，再报实际完成；未预签发布。只有本 unit 会接入原字节档案，其他 unit 与共享文件只读。

**仍须推进：** 原一般 native 同记录随机 N^{-2} 费用；原临界完整正率下的正时间 M_1/实际 Gram 控制；完整 signed TCI29 和 MC9；正归一化第四振幅；原全实 mesh、全实 Schwartz、唯一非高斯场、OS/聚类和全部有限像 Möbius 共形标度极限。本文有限曲率结论不等于这些原目标已经解决。
