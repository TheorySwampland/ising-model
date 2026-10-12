# PSB027 v2：完整非贡献者数学审查

Unit **Ising 3.3.7**，2026-10-12 UTC。审查作者：**audit_020**。被审对象的数学贡献者为 **root / Lacia 与 audit_response**。本记录是对正式冻结 PSB027 v2 的一次完整、非盲、非贡献者数学审查，覆盖主稿十节、PSB1–43、全部未编号证明及完整审前交接；不是摘要检查、来源表检查，也不是给任何旧稿重新增加独立票。

**结论：PASS。v1 中一处未归一化响应的幅度条件已由作者修正；对下列完整重读的 v2，无剩余必须修改项。** 本结论不支付 H2、原模型正响应下界或非 Gaussian 性；完整原题保持 **OPEN**。正文、作者交接和任何旧对象均未由审者修改。

## 1. 被审冻结身份、真实修订和完整再读

| 本次最终被审对象 | Bytes / LF | Git blob | SHA-256 |
| --- | ---: | --- | --- |
| [PSB main v2](plane-source-bayes-score.md) | 35,648 / 486 | 84eea3e0c63918bf4d0e652444211a74d2337c6c | 2e56c63a7f62103a8aaf1642e2a375ec0eacac7a70afb15c7a798f17a7205d68 |
| [PSB v2 审前 handoff](../msg/plane-source-bayes-score.md) | 22,525 / 153 | 649e8888c72c9fae3cfbb5f974ab6146730e1980 | 72d44293f46baf898b1e0cf6f3fff5dcf8ed2af952e1390b46d10929ffbe6d1c |

两件均为 UTF-8、CR=0、末尾有 LF。上述身份来自实际读取字节后的 Git blob 算法与 SHA-256 运算，不是抄录作者表格。审者在 v2 冻结后重新实际完整阅读 main **1–170、171–335、336–486**，handoff **1–80、81–153**；随后再次检查两件完整身份，独立 clock 返回 **2026-10-12 19:47:47 UTC**。这不是只重读改动句的局部复核。

最初收到并已完整读过的 v1 main 是 **35,637 B / 486 LF**，blob **dd33b46a7d56e5f7077a17c175da834f713ecf07**，SHA-256 **7bb7256c4d4065d271a0410289471cbf7815f8e15ea1d9c62e0d61186a2151e3**；原 prehandoff 是 **19,226 B / 119 LF**，blob **6a963affd2cb8506b26184527f2a5956b6bb0c9d**，SHA-256 **5eaa338decbc6f49aa59ffbda361a1eeafe9a681600e90128eb2c50b243c9b90**。v1 main 的实际全文分段同为 1–170、171–335、336–486，原 handoff 为 1–60、61–119。本轮完整 v1 与来源核查后，独立时钟曾返回 **19:45:59 UTC**；该时刻属于修订反馈完成后的观察，不是 v2 最终票的时间。

审者指出 v1 LF275 的解释句应把 \(z\) 双侧有界条件同时附在未归一化最优响应的两个方向上：PSB17 的 \(\sup B_W=2zd\) 随源幅度平方变化，而 \(\kappa,R,d,J\) 不变。作者在 v2 把条件置于整句开头，保留周围的 \(\kappa\le K\) 假设；PSB17、PSB26、PSB35 及其他公式均不变。审者实际在内存中仅逆转“v2→v1”版本行与 handoff §7 明示的这一句替换，严格恢复 v1 main 的全部上述字节身份。当前 handoff 的前 119 LF 也实际恢复原 prehandoff 身份。修订由作者完成，审者没有提供新证明或修改候选。v1 反馈与 v2 全文终审属于同一次独立审查过程，不计成两票。

## 2. 审者角色、当前实际读域与未延伸的票

audit_020 曾与 root 共同形成 MSC021、MSIL022，曾完整独立审查 FPO020、MIO022、AMJ025，也曾承担若干批次的 assembly/scope 检查与 remote-update-023 摄取记录。那些角色与实际旧读域保留；它们既不成为 PSB 作者身份，也不自动提供 PSB 的独立证明票。PSB 在正式 v1 冻结交付前保持未读，审者未参与其候选形成；正式交付后的一处审查反馈如 §1 如实记录。

当前任务开始时完整读取 root AGENTS.md；本轮亦完整重读本 unit ENTRY.md 与 input/problem.md。AGENTS2.md 未读。其他 unit 只读。下表的“全文/范围”仅指本次实际进入正文的读域；取得整份文件的 metadata 不等于全文阅读，原作者记录的阅读不等于审者阅读。

| 本次直接读取的仓库前件 | 全文件 Bytes / LF；实际 blob 与 SHA-256 | 本次正文读域与采用边界 |
| --- | --- | --- |
| [IF](information-flow.md) | 12,473 / 159；aa38b75deb4bfb22ef40f08631ab311bac009acb；6297624f8f8a45a6cef0ebcf642ee2eb132f8da2e3ed48fae54f75de584361ae | GitHub plugin 固定 pin e1b8039a7b5697e417034656ee580833b81ded1d，全文 1–159；核实际全平面反射条件 iid 的完整证明。 |
| [PK main](positive-kernel.md) | 35,888 / 605；bd7ecb55c8e1e88e30d93ef7287000d8c5630828；19dbc0d738cb83221d864d0d72de4a7b1bb6dbddd0719b392ffcd09feb962548 | 全文 1–210、211–420、421–605；新用途限抽象正概率核刚性、随机核紧性、PK33 的 H2/G 方差结论。全文读到的其他统计试验定理没有变成本次新票。 |
| [PK 既有完整 review](review-positive-kernel.md) | 12,288 / 100；4df3db5d1e7ee2f6c1031aeff8b23b70ea9bfb45；7c4f71e26eb8f168ba4ef52dad9b94a09379b5a0b415b80953d54b1e4fe3c5db | 同一 e1b8039… pin，全文 1–100／十二节；包括 §4 给出的 iid 差为 Gaussian 时所需 Cramér 特例证明。该旧 PASS 属于旧审者。 |
| [RO](recovery-obstruction.md) | 32,670 / 602；a7580a807418bf1527201e280ba9179c1637d3f7；dcfef3e9944b2c26d2af620de03d4d247f5af26f0a53bc15f1d0110ff59bbc10 | 本地无该文件后改用同一固定 plugin pin，实际 1–182；核 RO9–14 的正包络指数尾、固定参数与真实两半空间接口。未称全读 602 LF。 |
| [WC](weak-channel.md) | 38,221 / 593；d180a5478cda0df5ca1f3f59d9f7151a3be67430；05d464a9cac61b3d0a8a08f5d9da76ca26aed58c1aae4ccc618f31917062eb30 | 94–161，含完整 §3；仅采用实际有限 signed-field 与原 free-state passage。 |
| [FCS](folded-cluster-source-law.md) | 37,217 / 422；b27882ccca618b9bbcddd89154c21323a71d9fd4；1f9809d26e2a380bf40b3a95272726d56a9a2747ee71f256e12ca0b8cf33b1be | 1–151、152–224、225–290、339–422；实际源法、全 component passage、FCS20–24 和已付/未付源成本边界。291–338 不计本次新读。 |
| [CC](conditional-cumulant.md) | 32,822 / 475；0f31bc91afb452a16bf23c863f7caef3dbb7d0ac；f15e3df6d24a65f4d1de1518dfb9f7153486c3bc19f7d40345af33b695c2b838 | 1–94、305–404；physical fold、CC31–33 与反对称四阶取消边界。条件 iid 自 IF 原证明核实，未把未新读的 CC 中段记成新全读。 |
| [BS](boundary-screening.md) | 28,267 / 359；3add37a3caf73287c6cd0a1f293e3382412204d6；2b75d5d9168e4a0e15c7cfbe31fa00be44566e3c9f2ba0de9699c2fdc3b849e2 | 296–359；BS29–30 的完整 current pairing recovery、重复标记及 free/summable passage。后续 trace 范围读到但不是 PSB 的额外假设。 |
| [CDG](coupling-downward-gaussian-transfer.md) | 27,397 / 283；d79a0f9308011357501dc687887009c14515d17e；1c59c902d2e828a07d2b68e89a8e78a2dff3ede33f35805d27d41f278cd2c63f | 全文 1–145、146–283；直接核 CDG5、10–13 及完整 fixed-source/free-exhaustion 证明。 |
| [PK source audit 027](../msg/positive-kernel-source-audit-027.md) | 21,821 / 236；37ef07789635a57e7b88a2f462e0ff8c6cf79e85；b834f9da24f4cbb2a40e622b334eceb41fd3ff69be1db2e727cafdd23d072065 | 全文 1–125、126–236；核其真实读取与归属界限。它不是 PSB 完整 review，也未代替上列 PK/IF 原证明阅读。 |

上列本地字节均实际重新计算；IF、PK review、RO 另以固定 plugin pin 的完整 base64 内容在内存解码核对 bytes/LF/CR/blob/SHA，匹配 tool 的 advertised blob。本次未新读 PO/LPR 的整个主证明，未新读 MB 主证明或 remote-update-027 全文，亦未将它们当 PSB 的数学前提。FE/FSC 作为已发布源法前件的历史读取保留，不冒充本轮重新全读。早前作者/审者已读的 CDG review、CP/WI review wrappers 与行政接受记录也不自动计入本轮新读域。

## 3. CP/WI 的实际源头和外部原文边界

以下 peer 证明从已有确切 fixed-pin 缓存只读，整文件身份均实际重核，未修改或重新发表。缓存文件名只用于当前审查定位；采用的持久来源是所列 unit 路径与 pin。

| 前件与固定 pin | 全文件身份 | 本次实际读取、采用范围 |
| --- | --- | --- |
| 3.3.2 work/clock-positive-integral-scalar-deletion-bound.md；e723ef71713ae8484b56ef911fda5ffdca3ded3a | 21,406 B / 522 LF；afc00bb9a1d5d7a8c0d76261ff0f61f71360d2af；SHA 9868cb623cd8eefd704508da32bf23d764f56bd3986da64ecb2c5a991b6c70ed | 缓存 cp-e723ef71.md，读 1–260、261–370。完整 CP1–15 及 fixed-summable passage 位于 1–328；读到的 §6 开头不是本次应用。未称全读 522 LF。 |
| Defect work/wick-increment-comparison.md；070dcdf05c3784093e896738009e50a0c6670f56 | 17,165 B / 305 LF；8adf595f9eb316e9908855e0260afdfddfed08c1；SHA 7b5ba93b5eca62cfcf38e7c35c34d876277e7de94e107fab28d1a7bae787ad3c | 缓存 wi-070dcdf0.md，全文 1–165、166–305；全部十九式及未编号证明实际读到，采用其全部阶 labeled pairing remainder 和 passage。 |
| Defect work/signed-energy-product.md；同一 070dcdf0… pin | 11,241 B / 303 LF，CR=1；4b31d0e121b4678328a042b8ca4518afc62bb4b0；SHA 2a3c6eef0db2f492692cfa6b7361482433ebbaad7b013b422488c223f8add4f5 | 缓存 root-clock-070dcdf0.md，实际 1–180；完整 finite-group positivity、normalized arbitrary-charge comparison 与真实 two-replica clock identity。未称全读其后 signed-energy 应用。 |
| 3.3.6 work/batch15-spatial-magnetic-response.md；bc175f5bff3d515466877fba44e8a886c1953bf3 | 24,531 B / 398 LF；656b67288e43c8fc86d6941276f735e669c8e25b；SHA 0325b79f5b61f358f6d1fdab30d575b72dff853bc34b4a6fc194c36474a3cb16 | 缓存 root-mr-bc175f5b.md，实际 1–180；采用 Lemma 2.1 完整 arbitrary-positive-real-weight disk-contraction/paired Hadamard proof，未采用后续 magnetic/current-domain 结果。 |

CP 的正积分确实由单个 \(b(s)=s-\log(1+s)\) 的非负 Tonelli 积分得到。MR 的有限 real-positive source 产品没有二次 Gaussian exponential 因子，且 \(K_{\rm ref}=12\sum_j\alpha_j^2\)；积分界因而是 \(B_{\rm ref}(T)\le T^4K_{\rm ref}/24\)。零系数的有限扰动及固定源 free exhaustion 都有实际证明。WI 的 residue filter 对 labeled positions 求和，重复物理点只合并整数 charges；正递归里的 \(c_m=2^{m-1}-1\) 与 pairing count 匹配。其 normalized clock 证明保留两份实际 normalizer。这里没有把普通 GKS 单独说成全部阶余项单调，也未把第四阶以上 pairing remainder 说成单个高阶 cumulant。

**DSS 原文。** 实际通过 web 工具读取 [arXiv:2107.09243v3 PDF](https://arxiv.org/pdf/2107.09243v3) 的模型约定、Theorem 1.1、Corollary 1.3，以及完整 §2 证明（renderer **259–889**）和完整 Corollary 1.3 证明（**891–941**）。各次返回覆盖 0–401、331–618、539–874、696–1166，故所需证明没有未补的行缺口；末次多返的 subcritical mixing/附录部分不是 PSB 的新输入。仅为 PDF text 阅读，未作截图/像素或全 13 页视觉审查声明。签名外场范围与场项无额外 \(\beta\) 的约定已直接核到。

**原 critical 条件乘积的已知物理输入。** [ADS 原作者 PDF](https://www.unige.ch/~duminil/publi/Ising3d.pdf) 实际针对 renderer **293–446** 阅读 Theorem 1.2、Corollaries 1.4–1.5 及 NN/RP/\(d>2\) 范围（工具相邻返回覆盖 227–456）。采用原 NN \(\mathbb Z^3\) 的 critical magnetization continuity；未宣称重新全读该 33 页论文证明。IF 的完整本地数学论证以该已知结论与 DSS 控制有限半盒的外边界影响，再完成原无限态的全平面条件乘积；没有仅凭 finite DLR 直接越过无限极限。

**ZZ/Hardy 原文。** 本次官方 [ZZ HTML](https://arxiv.org/html/2606.25976v1) web open 返回 InternalError，没有把该失败当作读到原文。随后实际全文读取已有官方 HTML 派生的公式保真文本 /tmp/ising337-positive-kernel-zheng-zhou.txt，**1–125、126–250、251–370**，含全部四节与参考文献：**25,723 B / 370 LF**，blob **73cf7181d152baf091d7b91b9768e2dfd562e72a**，SHA **596683cf2f6f5ca04c7913cd5d658e28b0da3d19ec67a66d31fc23c50ef73847**。缓存来源由 source-audit-027 记载；本次自己的动作是读取与核字节，不是重做 peer032 的 HTTP 获取。对应 HTML 仅核完整 metadata：**241,770 B / 1,349 LF**，blob **443dfb497da98d26ac7fa348c6a18065e661a15f**，SHA **4851bd6bf4a87909034fdbba5d47db30ccca002f3a607920d2b63233ddba7900**；没有称其原始 HTML 全文/视觉读完。

另实际读 [Fernández-Bertolin–Vega 2507.08370v1](https://arxiv.org/html/2507.08370v1) renderer **25–76** 的 Fourier convention、Theorem 2、Remark 1，以核 Hardy 匹配常数。采用的是明确署名的经典 Hardy equality theorem；1933 原刊全文及 1936 Cramér 原刊没有在本轮全读。所需 Cramér 特例的实际证明已在完整 PK review §4 核到。de Finetti/Prokhorov、条件期望、FKG、DLR、Hadamard、Borel–Carathéodory 和特征函数唯一性等标准定理仍是具名一般输入，未伪称逐一全读历史原刊。

**Pairing 原文。** [ADC 1912.07973v4](https://arxiv.org/html/1912.07973v4) renderer **1215–1220** 的 §6.3／(6.44) 左侧 dimension-independent Gaussian pairing 上界已实际读取；BS29 的短 switching recovery 亦直接核读。工具多返的 4D tree/log 改进没有采用到三维 PSB。以上原文读域是本审者的实际读域；原作者与 source auditor 更早的读域不相互冒充。

## 4. PSB1–4：原 physical fold、全平面 RN 与真正源法

PSB1 的 \(V\) 是原 source 二阶矩，\(C=E(U\theta U)\)，不能与 CC 中第二个随机源的同名字母混淆。因原态 flip 对称，上半源中心化。IF 的真实条件 iid 给两个条件均值都为 \(m\)、条件交叉二阶矩为 \(m^2\)，所以
\[
 E(Q^2\mid\mathcal B)=\tfrac14(2E(U^2\mid\mathcal B)-2m^2)=v/2,\qquad
 2z=V-C=Ev.
\]
这些恒等式在固定源、原无限态中先成立；H2/G 不参与。PSB10–11 后续确实给 \(Ev>0\)，故定义密度没有未付的零分母。

对任何 bounded plane test \(F\)，\(E_{\mu_w}F=E_\pi[vF/(2z)]\)，这恰是 plane Radon–Nikodym identity，而不只是二点 matching。全 spin tilt \(Q^2/z\) 可为零，主稿只对其 plane marginal 宣称严格正下界和互相绝对连续，范围正确。

FCS 原法中的 q/t 边按实际 \(\rho\) 共同采样；仅 conditional on geometry 的 fair q colors 消去 \(Q^2\) 交叉项，留下 \(M_w=\sum_KW_K^2\)。t colors 携带原 plane spins，其在这一步与 q colors 条件独立，故 PSB4 给与原 \(Q^2\) tilt 相同的 plane marginal。ordered marks 的总质量是 \(E M_w/z=1\)，对重合 marks 仍要求 activity 和同一 complete q component。既没有换成 independent-replica prior，也没有以 \(M_w\)、\(A_w(D)\) 或 \(v(\tau)\) 代替全局 normalizer \(z\)。FCS 的 complete finite-component 原态 passage 已在所读 §4 核到；主稿不凭局部 FK convergence 另行假定远程连接。PSB4 不保留全 spin tilt 后的 fair q-color law，此项关键限定准确。

**判断：PSB1–4 全部成立；是被明确归属到 IF/FCS 的原模型恒等式及其本次 plane 观测。**

## 5. PSB5–9：signed fields、有限硬钉扎、全平面与共同 a.s. 集

DSS 上界允许任意有限 real signed base field；PSB 采用非负 one-site perturbation 的对称差商推导 covariance，不声称任意 signed field 的倍数单调。有限场的 FKG 下界成立，因为线性场不改变 ferromagnetic lattice condition。原 free box 通过 bounded cylinder density ratio 到 \(\mu^h\) 的极限有严格正分母，故 covariance 与 cylinder FKG 同时通过；这里没有一般无限 signed-field uniqueness 假设。

固定 \(A,\tau\) 时，依次揭示坐标并用 tower property 继承 one-site probability lower bound，得到 \(\mu(B_\tau)\ge\epsilon_\beta^{|A|}\)。场 \(K\tau\) 在 pattern 内指数相同，在其外至少损失 \(2K\)，从而 PSB7 的条件法相同、TV 恰为外部质量，以及 \(e^{-2K}/\mu(B_\tau)\) 上界都正确。这个小概率成本只服务固定 pattern 的 \(K\to\infty\)，没有在 growing window 中被宣称 uniform。先 infinite free exhaustion 到固定 finite tilt，再固定 pattern 的 hard-pin limit，最后 \(A_N\uparrow P\)，次序没有颠倒。

每个 spin first/second moment 都是 bounded martingale。对可数 lattice pairs 取共同 full-measure set 后，conditional covariance 的差乘运算保持 PSB8 区间，得到 PSB9。对 FKG，所需任意 increasing cylinder 可在其有限 spin cube 上由有理值 increasing functions 一致逼近；该可数 family 的各 \(F,G,FG\) 条件矩一起取共同集合即可。主稿没有把不可数所有任意 measurable increasing functions 直接塞进一次 countable intersection。后文所有 finite coefficient vectors 只调用已同时成立的逐对恒等式，无需再对每个实系数向量取 null-set intersection。

**判断：PSB5–9 与未编号共同集合/条件 FKG 证明完整；不要求 H2、G 或 high temperature。**

## 6. PSB10–12：单点 finite energy、双侧区间与正源限制

原 NN 三维每个 site 恰有六个邻居，exponent coupling 是 \(\beta_c\)。给完整 complement 的 variance 为 \(\operatorname{sech}^2(\beta_c\sum_{y\sim x}\sigma_y)\)，最小至少 \(\nu_\beta=\operatorname{sech}^2(6\beta_c)\)。\(\mathcal B\) 不含 upper \(x\)，故 conditional total variance 给 PSB10 的方向，不能反转。该 argument 只用原 state 的 DLR，未假定 plane 上额外噪声或 product spins。

以 \(w_xw_y\ge0\) 收缩 PSB9 给 \(v\le V\)；对角用 PSB10、非对角用 conditional FKG，给 \(v\ge\nu_\beta\sum_xw_x^2>0\)。因此 \(z>0\) 已付。除以 \(2z=Ev\) 并取均值，得到 \(0<\ell\le R\le\kappa\) 与 \(\ell\le1\le\kappa\)，两端的依赖均为已定义的确定性源量。

此处仅 entrywise covariance domination 支持 nonnegative source contraction；不能无条件推出 arbitrary signed source 的 Loewner domination。PO 的 signed plane-pair response theorem 指数位置和对象不同，未被偷换。把全 spin 的 flip 图像也加入可数共同集合，再取 flip-covariant conditional versions，足以得到 \(R(-\tau)=R(\tau)\) 与有限窗口的 even versions。区间是 \(\pi\)-a.s. 的 statement，不需要给每个零概率 plane configuration 指定物理后验。

**判断：PSB10–12 全部成立；固定源 mutual absolute continuity 只在 plane marginal 层级。**

## 7. PSB13–15：所有实阶上界和指数预算

由 \(R^p\le\kappa^{p-1}R\) 直接得到每个实 \(p\ge1\) 的 PSB13。凸函数 \(e^{tr}\) 在 \([0,\kappa]\) 上低于端点 chord，对负、零、正 \(t\) 都成立；代入 \(ER=1\) 得 PSB14。该结论不需要 moment determinacy，也不需要对负指数的级数作正项交换。

弱版 PSB15 用 \(v\le E(U^2\mid\mathcal B)\) 和 conditional Jensen，故适用的 \(p\) 在此是整数；正源 BS29 给 \((2p-1)!!\kappa^p\)。对 \(t\ge0\) 的 Tonelli 再给 radius \(t<(2\kappa)^{-1}\) 内的 Gaussian square exponential series，含 \(p=0\) 的常数项。BS 的 repeated-label recovery 没把重复 pair 丢掉，源展开保持所有物理 coincidence。主稿明确 PSB13–14 才是后来使用的更强结果，未把 PSB15 的局部指数半径错误延到所有实 \(t\)。

**判断：PSB13–15 的常数、参数范围与证明均正确。**

## 8. PSB16–20：Bayes optimum、真实响应与固定窗口

TV 采用 \(\sup_A|\pi_w(A)-\pi(A)|=\frac12E|R-1|\) 约定。对 \(0\le W\le1\) 最大化 \(E[(1-R)W]\) 得 \(W_*=\mathbf1_{\{R<1\}}\)，正负部分均值相同才给系数 \(1/2\)。因此正向 supremum 与 absolute supremum 一样；并不是把 \(|W|\le1\) 的不同 normalization 混入。even likelihood version 使 \(W_*\) even，但一般既非 local、spin-monotone，也不保证 Walsh even coefficients 非负。

PSB17 是对任意 bounded \(W\) 的精确恒等式。FCS20 的响应恒等式因此可以使用；FCS21 的两个分别 nonnegative deletion/repair effects 却只对其小得多的 positive coefficient cone 成立，不能随 even 性迁移给此 Bayes optimizer。也没有声称每个 arbitrary bounded \(W\) 的 \(B_W\) 都非负。主稿与 handoff 都明确守住这一点。

在有限 \(\mathcal B_N\) 上以 test identity 核 RN，得到 \(r_N=E(R\mid\mathcal B_N)\) 和同一区间。Jensen 使 \(d_N\) 非递减，bounded martingale/\(L^p\) cylinder-density argument 使其极限恰为 \(d\)，不是仅有上界。正交投影给 \(J-J_N=E(R-r_N)^2\)，triangle inequality 给 TV residual。\(r\log r\) 的 convexity 与固定 \([\ell,\kappa]\) boundedness 给 entropy 的单调极限。这里的 \(L^p\) 是每个固定有限 \(p\)，source 先固定；这些 qualitative martingale statements 没有付 arbitrary \(N(a)\) 与 growing source 的 uniform rate。

**判断：PSB16–20 及 observer/cone 与 limit-order 界限全部通过。**

## 9. PSB21–27：全部 divergence 常数与修后的幅度条件

\(\chi^2(\pi_w\|\pi)=E(R-1)^2=\operatorname{Var}(v)/(2z)^2\) 的 denominator 正确。forward KL 的 \(R\) 权重与 reverse KL 的无 \(R\) 权重不同，PSB21 未混用；fixed-source \(\ell>0\) 使二者有限。

设 \(A=(R-1)_+\)、\(B=(1-R)_+\)，则 \(EA=EB=d\)，\(A\le\kappa-1\)、\(B\le1-\ell\)。由 \(E|R-1|=2d\) 的 Cauchy–Schwarz 得 \(4d^2\le J\)；分别控制 \(EA^2,EB^2\) 得 \(J\le(\kappa-\ell)d\)。展开 \(E[(R-\ell)(\kappa-R)]\ge0\) 给另一上界 \((\kappa-1)(1-\ell)\)。同样的两部分估计给实 \(p>1\) 的 PSB23，\(p=1\) 单独写等号，避免端点 \(0^0\) 歧义。

\(\log r\le r-1\) 给 \(\mathcal H\le J\)，\(R\log R\le R\log\kappa\) 给 \(\mathcal H\le\log\kappa\)。下界的 binary partition 实际保留两法的 \(p,q\)，\(p-q=d\)；binary KL 在 \(p=q\) 零值零一阶导、二阶导至少 4，所以常数是 \(2d^2\)。\(d=0\) 独立处理，mutual absolute continuity 也处理其余 endpoint。无需另借未核的 entropy 定理。

当 \(\kappa\le K\)，\(J/K\le d\le\sqrt J/2\) 与 PSB23/24 确实使 TV、chi-square、forward KL 和任一固定有限 \(L^p\) error 的趋零等价。关于未归一化 \(\sup B_W\) 的解释句在 v2 现在同时要求 \(z\) 有上界且远离零，正确：分别支付 \(\sup B=2zd\) 的两向换算。该修补不改变 normalized \(d/J\) comparison 本身，也不增加一个 positive floor。

对 reverse KL，在 \(r\in[\ell,1]\) 用 \(-\log r\) 的 endpoint chord，在 \(r>1\) 丢掉非正项，给 \([-\log\ell/(1-\ell)]d\)。交换概率法重复 binary argument 给下界 \(2d^2\)。\(\ell=1\) 时 \(R=1\)；若没有 uniform positive \(\ell\)，不能把 reverse KL 填进 PSB26 的 vanishing equivalence。主稿没有这样做。

**判断：PSB21–27 全部常数成立；LF275 必要修补已解决，无剩余 required change。**

## 10. PSB28–32：H2-only、全部实网格、\(\kappa\) 与衰减的 \(\ell\)

H2 的确是同一 fixed \(c>0,\Delta\in(1/2,1)\)、全部 real mesh、每对 fixed real compact smooth bulk tests 的二点极限。fixed \(f\ge0\) 的 compact support 严格在 upper half，故反射 test 也合法；\(f>0\) 的一个球保证所有充分小实网格都有非零 source，不是只在一个好子列。

核差满足 \(|u-\theta v|^2-|u-v|^2=4u_1v_1>0\)。compact source 与 \(2\Delta<3\) 控制近对角，plane gap 控制 reflected term；正球给 \(A_*>0\)。H2 因而同时给 \(V_a,C_a,2z_a,\kappa_a\) 的 PSB30 全网格极限。这里 \(\mathcal Q\) 已含 fixed lattice normalization 的选择，不能再乘 \(c^2\)。

另一方面，one-site lower budget 的普通 Riemann sum 确实保留
\[
 \sum_xw_{a,x}^2=c^2a^{3-2\Delta}
       \left[a^3\sum_x f(ax)^2\right],
\]
所以 PSB31 的 numerator 有 \(c^2\)，与上一段无 extra \(c^2\) 不矛盾。它刻画的是已证明的下界 \(\ell_a\) 衰减，不是 \(R_a\) 本身趋零。取 \(K>\kappa_*\) 后直接在 \([0,K]\) 用 chord 给 PSB32，对负 \(t\) 也成立。H2-only 足够，无需 \(E_\Delta\)、plane trace 或 G。

\(-\log\ell_a=(3-2\Delta)\log(1/a)+O(1)\)，且 \(1/(1-\ell_a)\) 的修正乘上对数仍是 bounded error；故 reverse-KL upper fee 的写法正确。单有 \(d_a\to0\) 未给出 \(d_a\log(1/a)\to0\)。主稿既未宣称 uniform positive lower RN bound，也未宣称 qualitative G 自动给 reverse entropy convergence。

**判断：PSB28–32 在明示 H2 下全部成立，不是无条件原模型标度定理。**

## 11. PSB33–35：旧 PK/CC 全平面结论的准确采用

所读 PK 原证明的条件对象是 actual probability measure \(\mathsf M_a=\operatorname{Law}(U_a\mid\mathcal B)\)。IF 给整个二页 law 的平均乘积恒等式，G 给整个 fixed bulk pair 的 Gaussian law，H2 与正包络 Wick 指数尾支付条件矩的 UI；abstract rigidity 再使 limiting conditional variance 为确定的 \(V_*-C_*\)。PK 的 arbitrary-sequence/subsubsequence argument 是全实网格结论。CC31 只是准确重述既有 PK33，不是另行给 PSB 加票。

因此 PSB33 的 entire-plane \(v_a\to A_*\) 在每个固定有限 \(L^p\) 的确已是旧定理；无需新 plane trace convergence、conditional infinite divisibility、four-page Gaussianity 或 arbitrary-kernel premise。该旧 theorem 没被缩窄成 fixed smooth observers，也没被改名后计作新 PSB rigidity。

除以 \(2z_a\to A_*>0\) 后，PSB34 的 \(R_a\to1\) 与 exact Bayes equality 支付每个 mesh 上对全部 bounded measurable plane observers 的 supremum。这允许 \(W_a\) 随 mesh 任意变，而不是从逐个 fixed \(W\) weak convergence 擅自交换 supremum。结论仍没有 \(L^\infty\) convergence、rate 或 reverse entropy rate。PSB35 两侧恰为 \(2z_aJ_a/K\) 与 \(z_a\sqrt{J_a}\)，常数吻合。

原 exponential magnetic tilt 的 likelihood 观察随机 conditional mean；当前 antisymmetric square tilt 的 likelihood 观察 conditional variance。旧 PK 的非平凡磁源极限与本节 \(R_a\to1\) 完全相容。新稿并未把这两种试验合并。若另行证明适当 normalized fluctuation/response floor，才可用旧 PK 排除 G；PSB 本身没有该证明。

**判断：PSB33–35 属于准确、已核原证明范围的条件推论；旧成果归属完整。**

## 12. PSB36–38：无 H2/G 的 positive-envelope 归一化与全复变换

本节 source class 是同一个原 \(\mu\) 中所有 nonzero finite \(w\ge0\) supported in \(H\)，没有 fixed shape、cardinality、uniform \(\ell^1\) 或 mesh 假设。每个 source 的 \(z>0\) 已由 §6 核实，按自身 \(\sqrt{2z}\) 归一化合法。由 \(C=V-2z\) 得
\[
 EX^2=EY^2=\kappa,\quad EXY=\kappa-1,\quad
 \Gamma_\kappa=
 \begin{pmatrix}\kappa&\kappa-1\\\kappa-1&\kappa\end{pmatrix},
 \quad ES^2=4\kappa-2.
\]
矩阵特征值为 \(1,2\kappa-1\)，在 \(\kappa\ge1\) 范围内合法。\(b_w\) 是 \(S=X+Y\) 的 fourth deficit，确实等于 \(-\kappa_4(U+\theta U)/(2z)^2\)，而标准 variance-squared normalization 另除 \((4\kappa-2)^2\)。

\(S\) 的 source coefficients 在两个 disjoint open halves 上均非负，同时逐点 dominate \(X\)、\(Y\)。CDG 两 endpoint 都取同一个 original \(J^*\)，reference variance 与 quartic quantity 正是 \(4\kappa-2,b_w\)。因此全部复参数 \(t_1,t_2\) 的 error 先由 CDG11 给 \(e^{T^2(4\kappa-2)/2}(1-e^{-B_{\rm ref}(T)})\)，再由 CP/初等 \(1-e^{-u}\le u\) 给 PSB38 的 \(T^4b_w/24\)。转置无 conjugation；\(T=0\) 单独等于一，没有用复 logarithm 的分支。把 variance 上界换为 \(4K-2\) 方向正确。

CDG13 的正係数 pairing-remainder series 给每个 even coordinate list 的 \((2j)!T_0^{4-2j}e^{T_0^2(4K-2)/2}b_w/24\)；不是仅由四阶矩估计高阶矩。odd total degree 由 flip symmetry 消失，重复物理 marks 被保留。固定 finite source 的原 free-state passage 在 CDG 已完整付清，未把 actual conditioned half-space 说成零场 lower-coupling graph。

CC33 的 signed \(U-\theta U\) 四阶项含 conditional fourth cumulant 与 conditional variance fluctuation 的相消，原有限例子不能用于这里的 positive envelope；同样，本节也没有从任意随机二页的四矩吻合直接断言 Gaussian。真正先支付的是完整 Ising pair transform。

**判断：PSB36–38 与所有未编号 source contraction、moment 和 covariance 计算成立；无 H2/G 前提。**

## 13. PSB39：真实随机 kernel 的紧性和 abstract rigidity

给任意 source sequence \(b_n\to0,\kappa_n\le K\)，在任意子列中先取 \(\kappa_n\to\kappa_0\in[1,K]\)。second moments 给 pair laws tightness，PSB38 的 imaginary arguments 给全 characteristic function 极限 \(N(0,\Gamma_{\kappa_0})\)。这里确实先得到整个二页法，不只得到 its covariance。

原 plane 空间是 countable-spin standard Borel space，\(\mathsf M_n=\operatorname{Law}(X_n\mid\mathcal B)\) 可选为真实 measurable probability kernel。IF 的 equal conditional independent halves 对所有 bounded Borel source tests 给 PSB39 的 probability-measure equalities，故其平均 marginals 与平均 self-products 都是实际原模型 law。

随机 measure laws 的紧性证明没有遗漏外层概率：取 \(j\ge1\)，由 \(EX_n^2\le K\) 选 compact intervals \(I_j\) 使 \(E\mathsf M_n(I_j^c)\le\delta4^{-j}\)。Markov 后 violation probabilities 可求和为至多 \(\delta\)。各 sublevel set \(\{\eta:\eta(I_j^c)\le2^{-j}\}\) closed，因为 open-set mass 是 lower semicontinuous；交集 uniformly tight，Prokhorov 给其 compactness。这才得到 \(\operatorname{Law}(\mathsf M_n)\) 的 tightness。

沿 kernel-law subsequence，\(\eta\mapsto\widehat\eta(t_1)\widehat\eta(t_2)\) bounded continuous；取极限后的 char identity 唯一决定 \(E(\mathsf M\otimes\mathsf M)=N(0,\Gamma_{\kappa_0})\)。这是弱 law statement，不假定各 mesh 的 conditional kernels 几乎处处路径收敛，也没有把 unbounded conditional moments 直接当 continuous functions。

实际读过的 PK/ZZ abstract argument 在此适用：把 \(\mathsf M*\widetilde{\mathsf M}\) 对任意 kernel-measurable event 局部化，所得正 measure 同时受其 Gaussian average 的空间与非负 Fourier 侧支配；Hardy equality 使每个局部化只是同一 Gaussian 的标量倍数。可数 determining class 给 difference law a.s. 固定。所需 iid Gaussian-difference decomposition 的完整特例论证亦在旧 PK review §4：entire mgf 的零点排除、entire logarithm 的二次增长与中心化给 conditional Gaussian。主稿据此得到 \(\mathsf M=N(G_0,1)\)、\(G_0\sim N(0,\kappa_0-1)\)，noise variance 是 \(\kappa_0-(\kappa_0-1)=1\)。\(\kappa_0=1\) 时随机均值退化为零，不产生分母或非退化假设。

上述使用的是旧 abstract lemma，不是把 PK33 的 H2/G specialization 假定给任意 source sequence。常见的单 marginal Gaussian 或任意 mixtures 与此不同；证明依赖 actual iid self-product 的 positivity 结构，主稿保留了它。

**判断：PSB39 周围的 tightness、Borel/characteristic passage 与 rigidity 应用均完整。**

## 14. PSB40–41：cutoff 的两项误差、两次限序与 \(L^2\) 升级

\(c_L(x)\) 是连续 clipped coordinate，\(T_L(\eta)=\eta(c_L^2)-\eta(c_L)^2\) 才是 bounded continuous weak-measure functional。原 positive source 的 \(EX_n^4\le3\kappa_n^2\le3K^2\) 来自已读 pairing bound，不需 H2/G。

把 conditional variance 差拆成 raw second moment 和 squared conditional mean 两项。第一项的平均 absolute error 至多
\[
 E[X_n^2\mathbf1_{\{|X_n|>L\}}]\le EX_n^4/L^2\le\xi_L,
 \qquad \xi_L=3K^2/L^2.
\]
第二项用 conditional Jensen 与 Cauchy–Schwarz：
\[
 \|E(X_n-c_L(X_n)\mid\mathcal B)\|_2
 \|E(X_n+c_L(X_n)\mid\mathcal B)\|_2
 \le \sqrt{\xi_L}\,2\sqrt K .
\]
其中 \((x-c_L(x))^2\le x^2\mathbf1_{\{|x|>L\}}\)，\(|x+c_L(x)|\le2|x|\)，故 factor 2 和各次方都正确。PSB40 两项同时保留；只控制 raw second moment 不足以控制 variance 的问题已避免。

limit kernel 的 averaged marginal 为 \(N(0,\kappa_0)\)，所以同样有 fourth moment 至多 \(3K^2\)，且其 conditional variance 是一；同一 cutoff estimate 可用。对任意 bounded Lipschitz scalar test，先用 PSB40 替换 \(R_n\) 为 \(T_L(\mathsf M_n)\)，固定 \(L\) 通过 kernel law convergence，再控制 limit kernel 的 cutoff error，最后 \(L\to\infty\)。这严格给 \(R_n\Rightarrow1\)。极限是常数才可转为在实际 \(\pi\) 空间中 convergence in probability；并未人为耦合 \(\mathsf M_n\) 的路径。

直到这时才使用 \(0\le R_n\le K\) 升至 \(L^2\) 乃至每个固定有限 \(L^p\)，再由 PSB22–26 得 \(d_n,J_n,\mathcal H_n\to0\)。任意原子列都有上述进一步子列，故整个 arbitrary-source sequence 的趋零成立，不能只说存在一个好子列。reverse entropy、\(L^\infty\) convergence 和有效速度都不在 PSB41 内。

**判断：PSB40–41 的 UI、两次极限和完整 sequence quantifier 正确。**

## 15. PSB42–43：统一任意源 modulus、空类与尚未支付的 floor

\(\omega_K(\varepsilon)\) 是实际 scalar supremum，不需要其 maximizer measurable 或 attained。允许 source support 与 coefficients 任意变化；class 为空时按定义为零。随 \(\varepsilon\) 增大 class 变大，因此 \(\omega_K\) 非递减；式中随 \(\varepsilon\downarrow0\) 递减到零的方向一致，且始终不超过一。

如果右极限正，则取 \(\varepsilon_n\downarrow0\) 并逐次选实际 source，其 \(d_w\) 超过某固定正水平的一半；这种选择的每个 class 必非空，且 \(b_{w_n}\le\varepsilon_n\)、\(\kappa_{w_n}\le K\)。PSB41 给矛盾。这是真正 uniform quantifier 的证明，不是把每个 fixed source 的点态极限当作 uniform。\(b_w=0\) 的边界也由同一类定义或 constant sequence 覆盖。

\(J_w\le Kd_w\)、\(\mathcal H_w\le J_w\) 给后续 modulus estimates。对任意 \(t>0\)，取 \(\omega_K(\varepsilon)<t\) 得 \(d_w\ge t\Rightarrow b_w>\varepsilon\)；strict sign 对。再用 \(4\kappa_w-2\le4K-2\) 支付 variance-squared Binder normalization 的下界；\(J_w\ge s\) 给 \(d_w\ge s/K\)。当 premise class 为空（例如过大的 \(t\)），结论按通常 implication 真，未凭空选 source。

该 theorem 不需 H2/G，但需要实际 \(w\) 和 uniform \(\kappa\le K\)。H2 只为 specified fixed smooth scaling family 支付后一个 budget，并不提供 \(d\) 或 \(J\) 的正下界。PSB 没有 \(\varepsilon(K,t)\) 的显式公式、rate 或原几何 witness；未把 Bayes optimum 的 even 性补成 FCS positive-cone 性，也未由此支付 deletion-minus-reflection-compensation 的正值。

**判断：PSB42–43 成立，为 qualitative uniform implication；不能报告成已证原非 Gaussian floor。**

## 16. 完整 handoff、源头接收记录与新旧成果归属

153 LF handoff 的 proof map 与十节 main 相符，正源/反对称源、真实 single physical fold/independent comparison、plane density/hidden density、fixed-window/all-source 与 H2-only/G 分支等区别均保留。其 §7 准确记录本轮唯一 v1 意见、作者两处修改、原 119 LF 保存和完整 v2 重读；所列 main v2 identity 与本轮实际核字节一致。作者随后消息报其两件完整读回及 metadata 后独立 clock **19:46:50 UTC**；审者区分该作者回执与本次自身 **19:47:47 UTC** 的实际全对象再读后观察。

PK 既有 100 LF 完整 review 是实际存在且本轮全读的 PASS，审查源证明不能用“未找到作者 ACCEPT”一句替代。另一方面，PSB main/handoff 和 peer032 source audit 明确说在其所读有限档案域没有找到旧 PK 作者完整读取 review 后 ACCEPT 的记录。当前审者未独立穷尽搜索旧 author handoff 或 batch013 全档案，故这里只确认这项有界来源陈述与已读 source audit 相容；没有伪造接受，也没有给出全仓库不存在性结论。旧 author reception 空缺不自动证明其数学错；当前用到的 PK 原证明、完整旧 review 与必要 primary argument 均已实际核读。

CDG 作者曾实际读取并接受旧 258 LF review 的历史由其既有记录承载；PSB 的新 36–43 仍需要本票，不能由那份旧接受或 peer032 的 PK source audit 代替。FCS 源 law、DSS inequality、PK/CC concentration、CP scalar positive integral、WI all-order comparison 的 prior ownership 均准确。审者读了旧源并不重新署名那些定理，也不把原作者报告级 MB 对比升级成 MB full-proof adoption。所读前件范围内的有限 overlap check 不构成全仓库 priority 声明。

**判断：完整交接的科学摘要、真实修订与角色/来源界限通过；未预记新作者接受或新发布。**

## 17. 最终完整结论与交付边界

本次逐项审查覆盖 **PSB1–4、5–9、10–12、13–15、16–20、21–27、28–32、33–35、36–38、39、40–41、42–43**；共同 a.s. 集、conditional FKG、有限 source 的正 normalizer、Bayes observer cone、全部未编号限序/紧性/cutoff/supremum 证明与完整 handoff 均已实际检查。v1 的必要幅度条件修补完成后，重新整读冻结 v2，而非只审其 patch。**最终 PASS，无剩余必须修改项。**

可采用的新增结论是：actual singly q-sourced plane marginal 有精确 RN \(v/(2z)\) 及确定性双侧区间；Bayes、TV、chi-square、KL 的常数与所需 asymptotic budgets 已付；在 uniform variance ratio 的 actual finite nonnegative source class 中，positive-envelope fourth deficit 趋零使 entire-plane likelihood 在每个 finite \(L^p\)、TV/chi-square/forward KL 趋零。H2-only 与 H2+G 的各自范围和旧 PK/CC 归属保持原样。原 field 的 common pure-power all-real-mesh non-Gaussian \(\mathcal S'\) limit、全部 Schwartz mixed moments、OS/clustering、smooth separated kernels、Riesz normalization 的存在性及 full Möbius/SCT 联合目标仍 **OPEN**；本票既非该目标证明，也非其否定。

本任务只新建此 review；没有改 main、handoff、旧源、其他 unit、root/shared 文件，没有运行数学程序、CAS、simulation、enumeration、数值测试或旧 checker。Python 仅以 uv run 做文档/字节操作；网络仓库读取仅用 GitHub plugin，外部文献用公开 primary retrieval。保存后的自身完整 readback、最终 bytes/blob/SHA 与随后独立 clock 将在真实完成后另行报告，避免文件自引用 hash 及预记未来作者接受、组装、Forum 或发布。该后续读回动作本身不再增加一张数学票。
