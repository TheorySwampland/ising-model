# 第十六批最终集成独立核对：采用范围、限序与冻结差分

2026-10-08 UTC。复核者：native16。**结论：PASS，限于本文件绑定的报告 v2、五份新主稿／完整审稿之间的转录与组合，以及六导航的实际完整差分。** 这个结论不证明原始非消失四点振幅，也不证明完整题面。尚待 root 组装的总源索引、manifest 与后续 Git／Forum 动作不在已完成内容审计内。

我完整阅读了本批五份新主稿和五份完整审稿，并独立检查报告与导航有无更换概率律、线性基准或极限次序。CP 是我的作者稿，不能由本集成再取得一票非作者独审；该票来自 fusion16。CV 是我已经完成的非作者审稿，本集成不再把同一人算作第二票。FC、MD、LR 的新推导在其冻结前均无我的形成参与；本次读取它们仍是组合审，不冒充三份新的原作者级祖先链审计。

## 1. 精确主／审对象与实际读取

以下是当前采用的十份全文对象。表中 SHA-256、Git blob 均由实际 UTF-8 字节重算；十份当前正文逐字等于我完整阅读时保存的快照。主稿中保留的历史“待审”标签不被回写；本次采用依据是绑定同一版本的完整最终审稿。

| 对象 | B / LF | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| [CP v3 主稿](complete-parity-native-cost-batch16.md) | 29048 /288 | 7c30eb18be1278dd9dec3d92429c45af0ad5c1bcd182b0d05a8cf5336208a3e3 | 0e0cd0918e89ce1b61bff5107103c41e500e6051 |
| [CP 完整审稿](review-complete-parity-native-cost-batch16.md) | 34669 /182 | 2dfd35d6e476596bba493392e4319a54275f1aed96ce6f1a37507e27cec20387 | 825e382bd9fa37809e142dfba4e31ab93dbb6a34 |
| [CV v3 主稿](three-port-component-cloud-variance-batch16.md) | 21931 /210 | 867a0c20763485e8798526b5438f32e38a514f72abe8750767e3ec47d8503908 | b46907b3e2baa16abb9cfb7f235995104081256d |
| [CV 完整审稿与 v3 绑定](review-three-port-component-cloud-variance-batch16.md) | 29813 /176 | e144c1a8e65a77cdcccc780ce83aa6ef8401d14db7e51933a182a28efc4500f4 | 5e5a9a1fcfb19c4ab9960892b2967cbfe2c90a57 |
| [FC v1 主稿](even-source-flow-corners-batch16.md) | 21333 /247 | 298a56e79d8e9ac8626008308cffbadb7348750eb4314253914bd5baf588b56c | 1568d70553e045b15f1fdcd54c519542d0d99d2d |
| [FC 完整审稿](review-even-source-flow-corners-batch16.md) | 17941 /96 | fb894e899502dd318d0e3301c00c28038a153e285178e54357dda4b5655140bb | 8bad6c3059c8dc6c15a8eeff03547626f2677cc3 |
| [LR v1 主稿](plane-output-linear-response-budget-batch16.md) | 25519 /329 | 1d1ec7d5b18261b812bd3db0a626be4cbca9e38d0628437e35c4430ed493b5e2 | 5fea82be8f215901e9b72fb593cdf442ea06b95b |
| [LR 完整审稿](review-plane-output-linear-response-budget-batch16.md) | 19277 /113 | 034ce2bda0cf1b4e284f14fa8e2d3f9f7eb8768484e86e0c6abe83a1ab310991 | e4722abe0b42249b2f356c0a92b4d0e89500ab6f |
| [MD v2 主稿](plane-local-information-decoupling-batch16.md) | 21119 /294 | e079cabd2f337b63fca287e0d064b407db69d9a8bea83eeee4d19b99b976c338 | 27a4d51347d7a26d81faa8c1a2ec03e69b7fbe42 |
| [MD 完整审稿](review-plane-local-information-decoupling-batch16.md) | 32180 /265 | 87bf5e48bba6a195173965904ecefcf70fc3df6d1630d0b3add7a5da91b3b95b | 60ba217378d44a898daf291aa3e960b7e0dfe581 |

实际完整分段读取为：CP 主 1–110、111–215、216–288；CP 审 1–70、71–140、141–182；CV 主 1–110、111–210，审 1–85、86–176；FC 主 1–125、126–247，审 1–50、51–96；LR 主 1–115、116–225、226–329，审 1–60、61–113；MD 主 1–130、131–245、246–294，审 1–95、96–185、186–265。CP 审的这次全文读取发生在紧邻集成任务之前的作者最终绑定阶段；我沿用同一已读原字节，没有声称又读了一遍。初始集成快照时 MD 审尚未出现，其缺席记录保留；正式冻结后已补足全文读取与单独快照。

CV v2→v3 的“可能只删除一个端口”措辞建议来自我的 CV 审稿阶段；它不更改原证明。root 对 CP 的 TOTAL-support 局部化和 fixed-tuple 一致可积性两次校正则是有效的作者侧数学范围贡献，不能把 root 算作 CP 的额外独审。LR 审稿者 root 的旧 QT 作者、PC 审稿者身份已明示；这些旧参与不再计算新独立票。

## 2. 报告 v1→v2：唯一建议及精确复核

[最终报告](review-batch-16.md) v1 已完整读 1–105、106–205 行。其身份为 **23410 B /205 LF，SHA-256 f2a7fbf6cadc60bf3aeba179163229db470e17eaca275f9ba51744a5f45f9472，blob d81f4a830f4a3b199c892999bc752763443b52b6**。阅读后，我指出 §8 的“需要真正改变这一原始归一化”可能被理解成更换原始源律分母。

root 保留完整 v1 后，将该处唯一替换为“需要在这一原始归一化下取得不随尺度消失的下界”。这是保持既有定义的范围澄清；原始分母仍为 \(V_f^2\)，没有提出另一种概率律。最终 v2 为 **23437 B /205 LF，SHA-256 e41b096c7b1c82fbf78e5f0ce395290c1a728072627c1125930084c5a0e5d6d6，blob df0636cd64bb92571339bb5c318d3ef87a10dc40**。

我完整读取实际映射和 unified diff，另从完整两版原文独立重算：唯一短语各出现一次，正向替换精确得到 v2，逆向替换精确恢复 v1；13 个完整显示数学块逐字相同。变化仅在第 198 行，其余全文相同，六导航亦未再变。映射文件 root16-report-v2-change.json 为 **2405 B /21 LF，SHA-256 00563c170939bb64aca392bef9eed01e597d93582b04310b708cacdf8284a998，blob 2d406b81eba4036252662b66b32a13b6471e6c2c**。本审稿披露该建议，不将文字澄清包装为新证明。

## 3. 五项新结果的转录与接口核对

### 3.1 CP：新成本、原始律与正确的平均顺序

报告 B16.1–2、ENTRY、README 与状态 §71 都保留同一非负源的两个原始有序二点抽样，\(\delta_f=Q_f(\mathcal E_4)=-\kappa_4/(2V_f^2)\)。三配对 \(2/3\) 来自 unit 2／PB，既没有归功本批，也没有先条件于碰撞再忘记乘回 \(\delta_f\)。

新的 complete marked odd-union 记录是两条**各自奇支撑的并集**，包含两色均奇的边，保留重复物理标记、每条被查边的两色 parity 和全部零记录。它不是 total-XOR。完整闭合使每色已读限制已经携带原 prescribed boundary，故剩余两色的补全在真实余图上独立真空；被查 00 边另外保持正确 \(t_e^2\) padding。先将已合并分支成本置一，再在未合并分支运行 FH 首命中，得到新的 \(\mathcal C^{cp}\)、初始条件均值 \(L^{cp}\) 和真实成功概率 \(h\)。

归功来源的相交事件落在新已合并分支；其概率 \(\gamma\in[2\delta/3,\delta]\)，未合并成功均值至多 \(\delta-\gamma\)。据此，主稿全固定整数阶矩与报告相符：

\[
 \frac23\delta\le E(\mathcal C^{cp})^k
 \le\gamma+k!(\delta-\gamma)
 \le\frac{k!+2}{3}\delta,\qquad
 \frac23\delta\le E(L^{cp})^k\le\delta,\quad k\ge1.
\]

实现的 \(\mathcal C^{cp}\) 可以超过一，只有 \(0\le L^{cp}\le h\le1\)。这一区别在报告和状态保留。PB/JW 五元窗口仍携带旧 full-cloud cost 和原来的两个条件均值；独立 compatible lift 后添加相交及新成本一，不会把旧均值变成相交条件下重新定义的核。窗口的原始质量仍至少 \((2p/3)\delta_R\)，尚不足给原始正下限。

无限体积／完整 Gaussian 源的先后顺序亦未被缩写破坏。固定物理 tuple 时，局部化对象是 TOTAL 正支撑中包含标记的至多两个完整分量，带两色全部整数记录与零 crossing；各色单独 rooted component 一般不足。此阶段用通用 \(E(\mathcal C^{cp})^{2k}\le(2k)!\) 支付一致可积性。完成有限同源混合后才使用 \(2/3\) 加强，固定实 \(R\) 后移除完整 Gaussian 源尾，最后再改变 \(R\)。不存在用已经源平均的常数先证明每个 tuple 界的量词循环。

因此这里只闭合“新成本原始均值与 \(\delta_R\) 双向可比”。旧 NS 成本不自动继承下界；一般真实余图的 \(p\le Cq\)、新均值的尺度无关正值、任意碰撞条件量去条件后仍有正质量均未取得。双 corridor 的纤维常数和孤立自旋的 \(1/N\) 检验支持这些限制，并非原题反例。

### 3.2 CV：实际删分量比较与未支付的记录均值

报告 B16.3–4 与状态 §72 正确保留两类分开的充分条件。第一类是任意内部结构、每 cell 至多三 junction 的 cell/junction incidence forest，所有 seed 和非零 observer 在 junction；第二类是任意有限图上的**实际** seed 集至多两点，此时 observer 可任意非负。后者不允许将一个实际多端口集合选出两个代表后仍称控制原 cloud。

第一类证明只对真正 rooted component 的 admissible 删除作比较：从 junction 进入被触及 cell 必经过一个 junction，所以该 cell 至多余两个终端。两点 terminal partition 的连通参数为原始双真空 \(G^2\)，GKS 给较小真实图上的参数不增；独立 cell coupling 后取 join。比较发生在各自无条件真空 law 之间，实际完整分量条件化只用于识别新的真空余图；没有声称 conditioned support 与未条件原支撑直接单调耦合。

有序分量展开把不同分量项控制为 \(\mu^2\)，从而 \(\operatorname{Var}M\le S\)。继承且在 CV 独审中重构的三点同分量／Gram 预算给 \(S\le2\Lambda\mu\)。补偿鞅 \(M-A\) 的二阶恒等式与三角估计给 \(\operatorname{Var}A\le8\Lambda\mu\)，没有假装 \(A\) 与 \(M-A\) 正交。forest 的一、四常数及 CF/BT/ST 上游机制的归属完整。

第一类的 cell 证明不适用于有环 incidence 商图、一般 private observer 或保留全部终端的任意 private 删除；实际至多两 seed 的第二类推论保持其任意有限图／任意非负 observer 范围。条件方差控制也不等于外层停止记录上的 \(E[\mu(\text{record})^2]\) 控制；报告、导航均明确保留此项。故 CV 与 CP 的正确组合仍需要真实几何及外层均值预算，不是无条件的三维临界二阶预算。

### 3.3 MD：微观目标、原始输出与空位校准

MD 的 \(b_R(x)\) 界只在同 SQ 的自然精度下采用。当前尺度 QT 包络与一个固定旧 SQ 半径给出的全距离 \(G(u)\le C/(1+|u|)\) 相乘，保留距离 \(d\) 的整个二维初始圆盘，得到报告 B16.5 的近、远两区界及 \(\sup_xb_R(x)\le CR^{-1/2}\)。这不证明 full-plane 平方双和趋零，也不扩成新的全实尺度定理。

完整 Gaussian／erasure 输出含原 failure flags；DSS 半跳用于真实 hybrid 与任意固定硬 pin pattern。有限能量下界 \(\nu\) 是加入软渠道前、给定硬 prefix 的 prior 自旋方差下界；不能施加到任意 Gaussian 后验。二元 KL 与逐硬 prefix 的信息链给 B16.6，从而对预定集合 \(K_R\) 的充分窗口为 \(\alpha_R|K_R|=o(\sqrt R)\)；全距平面至少 \(\epsilon R\) 时改善为 \(o(R)\)。输出后挑选成功 site 和固定宏观 smear 均不在此断言内。

固定尺度先有限原自旋原子／观察窗口，再耗尽完整输出；只有之后才沿 \(R\) 变化。原点例的硬能量一、固定强度软能量趋零确给 scale-first 损失一，反序为零；它并不反驳固定宏观目标的可测迹充分性。

DV 的 receiving-activity influence、实际 normalized partition-tilted mask 和校准均值接口按来源归属。MD 只代入新的无 log 行界：annealed 方差估计要求分母 \(1-C\alpha R^{-1/2}>0\)，独立 mask 方差无该分母；校准均值差 \(\le C\alpha^2R^{-1/2}\)，在预定 \(A_R=o(R^{1/4})\) 区间一致消失。方差集中与两个均值接近，均不证明共同均值零；也没有从逐剂量方差升级为随机路径 supremum 集中。

### 3.4 LR：确定系数线性空间及剩余正时间预算

报告 B16.8 的

\[
 L_R(\alpha)=\alpha\langle v_R,(I+\alpha\mathsf K_R)^{-1}v_R\rangle
\]

是所有原始 Gaussian 或规范 erasure 坐标、以及中心化 flags 的**无条件确定系数闭线性 span**最优值。flags 由自旋翻转对称性与目标／其他坐标正交。这里不是 EC／EL 中允许系数依赖整个 mask 的 \(Q_{1,E}\)，后者属于不同预测类；“完整线性”只表示此处指定的原始坐标全部取尽。报告、ENTRY、README、状态和日志均已明确该区别。

同一已选 bulk-law 序列上，PC 算子收敛加 LR 完整目标向量收敛给 \(L_R\to L\)，保留 strict-half-space 源距、cell 面积与 Gaussian 尾。两种完整非线性输出只有共同小强度首阶及显式 \(O(\alpha^2)\) excess 上界，没有由此证明固定正强度下完整 posterior 收敛。\(L(\infty)\le P_T\)，只有联合 Gaussian 候选才可令两者相等。

真实 Gaussian 余项恒等式保留终端最优系数 \(r_t\)、中间时刻 \((t-s)m_\xi\) 修正，以及有符号目标 \(Z-(t-s)r_t\cdot\xi\)。B16.10 的平方积分在原输出 law 下；既不是零场协方差平方的直接积分，也不是 current／escort 倾斜。固定 \(R,t\) 先过自由外体积，再耗尽观察窗口，只传递两种能量差所确定的整项非负积分；积分核点态收敛和时间／临界限序交换均未声明。

B16.11? 保留一般候选的 trace 非线性允许量 \(P_T-L(\infty)\)。JD 的标准 innovation 重合和不同的 current-weighted 删除矩阵预算已归属，初始非正导数不被当作正时间控制。MD 的微观集合信息小也没有支付这个宏观向量积分。

PD 只对完整微观分隔平面给实际条件乘积；它将此固定半空间线性目标的硬能量化成反射二点并取得真实极限。B16.12 的 \(X=H-P_T\ge0\) 是平均条件 covariance，未声称逐 trace pattern 的符号或 \(X=0\)；compact patch 不是完整 separator。PC28 即使成立也只识别 soft/hard 的共同残差为 \(X\)，仍需另证其零值。

### 3.5 FC：精确恒等式、有限屏幕与开放符号

报告 B16.13 保留强边收缩的 \(4^{r(A)}\)、弱 loops／平行边、四个物理标记重复，以及关键的兼容边界 \(\partial E(W)=y\triangle b\triangle c\triangle d\)。\(\Delta_W=2(\mathcal A_W-\mathcal C_W)\) 中两个 first-color 和的边界不同，权 \(2^{r(E\setminus F)}\) 和相应四标记连通条件都保留。把有权和改成裸路径计数会破坏该等式。

weak forest 的唯一通路给 \(\Delta_W\in\{0,2\}\)；一般有环符号仍未知，角点非负只是原高温多项式非负的一种充分证书。报告正确保留三种失败的区别：不兼容 degree 的负值不属定理；合法 forest 加异色限制可变负，反对过强受限归纳；theta 例虽 \(\mathcal A_W=\mathcal C_W=7\)，朴素删路径却将权六压入容量四，因此不是注入。没有一个被用来否定原 source Harnack。

928 项精确三路校准与 2,129,920 个简单弱图 screen 是不同范围。后者为七点 32,768、八点 2,097,152，五标记不同、\(A=\varnothing\) 的 square-free 弱图子族；不是 \(K_7/K_8\) 的全耦合全角点证书。即使一般组合符号成立，已知归一化传递仍有 \(G_{xy}^2\) 损失；本批未建立不消失的跨尺度振幅。

## 4. 跨批次来源与“均值已闭合”的边界

为核对报告／状态 §76 的组合判断，我在集成阶段另完整读四份 peer 文本，均与 dd00d5d 起始完整树的 blob／size 相符。它们在我此前 CV 审稿时只是 identity-only；旧 CV 源账保持该历史范围，未追写成早先已读。

| 实际全文来源 | B / LF | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| 3.3.2 spatial-collision-occupation-and-mean-collapse 主稿 | 24072 /193 | bef60fbae94c2cba47a9ac47aa5a07780f7be38dff9b15b7246170beae5ffa6d | cbbf0c0813361691976d3af43d9387f3dbaae21b |
| 上项完整 review | 41592 /212 | f1b71c1c80b0261bc28f3602c840b6588473019a2897365f49a0723cd0209048 | 1011676ee2a2534a6dbcdc0b40b4e0c8b4084977 |
| 3.3.3 annealed-vacancy-comparison-and-variance-collapse 主稿 | 19794 /286 | f38f4a6c39368b651704878afd965ef2f4d91bf9cb9c10456f6c48b39946303e | 0819f991611865a3a6d9f8f2086784db15abb018 |
| 上项完整 review | 17092 /150 | 81bb11c0fa3c32e9474cb1bfe7675891248769fb2f52e42f01998bd51b7acf54 | 7c95952a960ff6eeb1d7338eb2edd0f0f5e8a496 |

第一对分别读 1–105、106–193 和 1–100、101–212；第二对分别读 1–145、146–286 和 1–80、81–150。所采用的具体判断是：在该碰撞条件律中，optional-seed 两层均值**之差**满足 \(E(\nu-\mu)^2\le C\chi^{3/2}=o(\chi^2)\)，不支付 \(E\mu^2/\chi^2\) 或正剩余 covariance。标量 bubble 上界也不是 covariance 算子范数上界。总分量 occupation、物理端点边缘和 conditioned coarse lift 不可互相替换；报告没有如此替换。

AV 的真实独立 rational mask 与 normalized partition-tilted annealed mask 是不同 law；其 twin 表示中的 activity 条件及源系数适用范围仍在。假设某序列 \(\delta_R\to0\) 后的 annealed 方差消失不证明该序列存在，更不证明平均删除屏趋零。后续 DV／MD 可以补新的方差和均值校准，但目前仍不能将未知均值升级为零。导航恰按此边界采用。

为核对线性基准，我实际定位并连续读旧 EC 主稿 1–42/351、EL 主稿 1–42/259，以及 GB 主稿 290–311/311；没有重读三份完整旧证明。EC/EL 明确允许系数依赖完整 mask，GB 末节亦解释 Gaussian 下界不能自动迁到 mask-adaptive erasure。三个精确文件身份、读取范围均保存在实际读取账中。

我没有在集成阶段重新打开所有 OS/OI、CK/LQ、PD、DSS／ADS 等上游证明；五份主／审引用的已核准接口仍按其原来源和实际读者记录。CF/BT/ST 六篇主／审的完整读取属于此前 CV 独审，CP 的 PB/unit 2/NS/FH 完整依据属于 CP 形成及 fusion16 非作者重构。晚到 NR 保持实际 main 全文 166 LF、review 仅 1–100/153 的范围，不是 CP/CV 的新前提。

## 5. 晚到 IHR 接续：全文读接续，不冒称再审全部源

[晚到平面接续](../input/batch-16-late-plane-intake.md)我完整读 1–90、91–160；身份为 **14170 B /160 LF，SHA-256 3155ab6879b17374933b8a7a8441514005addfcd88a76cd7afbace9de03eddda，blob d5c2c42b1ca2c725854545d6c0314ad8da50c063**。其实际 source ledger 全 189 LF 也完整读取：**9551 B，SHA-256 45ce8fbaabaa5cca60de76d912d8e9c2a6e12e6fa05ba561877354cb4c3bbd7f，blob da4f50eba185127a50f6435c79ebc1404b7d8178**。

plane16 在固定 main 7404060d9785cf63ea89bda20f6b87b621e46131、tree d06d87cc0e6ef25fa82b10ec5494388c10f259ff 下全读 IHR 主 650 LF、完整审 331 LF、采用层 audit 101 LF。其三份 cache 的 bytes／LF／SHA-256／blob 我另逐项机械复核，但**我没有新读这三份 peer 数学正文**，不把 plane16 的完整读取转记成自己的独审。

接续与报告都保留新的重构／非作者角色以及较早 FE/ID、RS/HP/D/PD 的归属。canonical 两行采用说明的去除可恢复的是新 IHR 冻件，而非旧失佚 IH 作者原文。正文对 fixed-source 路径常数、原始正归一化、完整分量尾和 fixed-positive-summable-profile 的依赖没有通过“完整”一词被消去。

可采用的固定实验机制是：原平方平面权重下的尾平均不等式，结合固定目标全盒分量尾，支付 \(\kappa_P=0\)；继而得到增广 current-component Hilbert 向量的强收敛，保留因子二；真实 rational clocks 的 hazard 是 \(q_i/(1+s q_i)\)，目标与删除似然的 gain 积分分别保留。不是逐个任意 signed plane pattern 的尾界，也不是无条件 current FKG。

这套空间包含硬目标条件均值和分量删除似然，与 LR 的原始 spin／channel 确定系数线性空间不同。\(\kappa_P=0\) 消除固定实验分量展开逃逸质量，\(X=0\) 则要求宏观迹充分性；两者既不相等，也没有已证蕴含。似然残差 \(\mathcal L_Z^{IHR}\) 不是 LR 线性能量 \(L_R\)。

完整 Hilbert residual 分成非负的目标 hard-minus-soft 项与似然残差。因此它的 scale-first 尾为零是目标尾零的**充分条件**，未证明等价。IHR42? 的硬—软恢复与 PC28 的软—迹上界也是不同条件。固定 \(R\) 的可和正 profile 终端恢复没有提供这两者需要的 \(R\)-一致率；报告、状态和接续均保持此方向，不更改五份冻结主稿。

## 6. 六导航完整差分与旧 292 文件保护

我从 batch15_final_publication.json 的 298 个研究文件逐项复核旧基线，而非仅核文件数。全部 292 份非导航当前原字节的 size、SHA-256、Git blob 与上一批最终回执相符，也与 dd00d5d 起始完整树的 size/blob 相符。六份旧导航先验快照同样与该回执一致。此为字节保全检查，不是重新阅读 292 份历史证明。

对六导航，我完整读了每条实际 unified diff 的删除、新增和上下文内容；另由 before/after 原字节重新生成完整 diff，逐字等于 root 的 batch16-navigation-changes.json。独立按编辑块重建新全文与恢复旧全文均精确成功。最终采用的当前身份为：

| 导航 | B / LF | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| ENTRY.md | 7655 /69 | 9f9bcbf6b0f1113c7c484276cc5b5ee8205eea2fc4e0602e1cc24d1f0cff255e | b971a76366bcf4fc881b4ed854f19ee2e763d0da |
| README.md | 46260 /380 | fce9885441e5f0470df07fcbf295c731c6155dc4678b443a8cb1b5c82d34d992 | a2075a73714d41c7c12312dbfcd8855f263ffbaf |
| input/README.md | 19588 /119 | f1f6ca40c076d0bac7c46114defb740de3748b972ec0e1c6ea61077d1379ad94 | 868150b277f852f5a9fb3fb9683fdcdd9910f258 |
| check/README.md | 40114 /270 | 02be2ab431c4bb1bd339bf08644cef664ebc6264ee0e8bd084985ff616862f29 | 4c6836400784e7ebb3f7d74f45e5f84a3ac632ed |
| output/status.md | 154680 /1833 | 6b74be13bb318bb202c42a865ff45a537151001654189700a7c0b870dbfca215 | 3a3853d5fdc3ca8a69adc6cf39150f0f7156b4ff |
| work/research-log.md | 110543 /533 | 5a1ae610ec6cde6d6f0a3e32bce6699df8e5e20c22243bdeaf883fb84c5cf2e6 | 65a17a61ca3248752fdba1aed2c981546cc64f15 |

实际编辑范围是 ENTRY 当前成果段第 43、45、47、49、51–53 行；README 第 10–41 行，新入口加旧标题改作历史；input/README 追加 108–119；check/README 追加 260–270；status 当前前言第 3 行和追加 1725–1833（§71–78）；research-log 追加 516–533。除这些精确编辑块外所有旧导航字节原样恢复，没有借导航更新改写历史证明或其失败记录。

逐条检查的核心边界均留在当前入口：CP 是新停止成本而非旧 NS；CV 有实际结构／两 seed 限制；MD 只给确定微观配置及同 SQ 窗口；LR 确定系数 span 不替换 mask-adaptive 基准；IHR fixed-profile 无缺陷不支付宏观 \(X\)；FC finite screen 不当作一般全耦合证书。旧 LQ 已证明的碰撞条件窗口没有退回未证，但它也未被升级成原始正质量。

导航将固定纯幂、全部实 mesh 唯一非高斯场、所需同一对象上的完整 Möbius 协变继续列为开放，保留既有实际方差规范子序列与 scalar OS 的原适用范围。未见将新的有限图定理、条件窗口或固定实验极限升级为原题结论的表述。

## 7. 一次复跑的真实范围与本集成做过的检查

我没有在集成阶段执行 CP 或 FC 数学检查器，也没有新增第三次意义不明的旧枚举。完整主／审已经提供解析依据与一次最终非作者重跑；本次只独立比较已保存的完整作者结果和已保存的 reviewer 结果字节。

| 结果 | B / LF | SHA-256 | 实际核对 |
| --- | ---: | --- | --- |
| CP 最终结果 | 6572 /334 | 1857b493f515b01f1f55be9f53f3a437c06054f78ad97605a869de2db7b62c04 | 作者结果与 fusion16-cp-rerun.json 逐字相同 |
| FC 最终结果 | 5969 /381 | 3b17e2b526001e33b1c79ec6659f103fcb061f75da386c501d0a86fa7e31ead4 | 作者结果与 root16-fc-independent-replay.json 逐字相同 |

CP 的 5,160 physical-parity states、5,112 cylinders、14,739 padding atoms 和 16 个含未查询非平凡真空 parity 空间的 lollipop cylinders，均按原审稿范围记录。该程序解析求和整数 current magnitudes，没有次数截断；但所列 \(\mathcal C,L\) 矩相同，不构成对一般非平凡 adaptive 成本波动的广泛测试。一般矩依赖完整 FH 解析证明。

FC 最终有符号版本、已知负／零／正预检和上述 928／2,129,920 两种范围已在完整 FC 审稿重构；早期 unsigned 分母可能掩盖负值，其无效输出不采用。root 的一次最终完整重跑是实际执行行为；我在此的字节比较不构成另一执行，更不是独立重写实现。CV、MD、LR 没有用数值样本认证临界渐近。

新增机械审计均经 uv run，只检查全文 bytes/hash、完整可逆差分、快照身份及当前新增引用路径。这些不是数学数值证据。首个过大的合并输出曾在工具展示层截断；随后将六份完整 diff 分两次有界输出重新读完，并以独立生成的完整字符串核准。另一次较早的旧基准 rg 查询误将花括号当正则而退出，已用固定字符串查询恢复；未因此遗漏待审正文或改写任何源。

## 8. 读取账、冻结证据及尚未发生的操作

实际完整读取、有限定位读取、只核身份、未新审祖先及角色分开保存在以下 scratch 冻结证据中；root 后续源索引可按原字节收录，不得把其中有界范围抹去。

| 证据 | B / LF | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| native16-integration-read-ledger.json | 34271 /911 | 6eb79c206c7a27ff4f2eec60f124d5fea184911312e62d1efbbfe478aa2994eb | e0a2b4a6ce5bbf350f96dd19fe0e1087bf47ab7a |
| native16-integration-mechanical-audit.json | 174284 /3044 | c19d9be4927ed38440fe610549d4ac90f0f57f8ac52821133ef8b1cdc3b27633 | 42530117560029cca1d15dc7f6ba6d1522ba12ad |
| native16-integration-final-binding.json | 17956 /519 | 25eba89f80b8a13d57b0d9319a512fefa65b9f3e07f66642b3de9eacb541b2bd | 31decbfa25908c69a479ce0a9488fe2c8774badd |

机械账保存全部 292 项实际身份、六份完整原文差分与正逆范围、十份冻结主／审匹配；最终绑定保存报告唯一修改、13 显示块身份、六导航不变以及新增文本中 78 个本地链接出现项。扫描时，本审稿尚待写入，另有 input/batch-16-sources.json、check/batch-16-manifest.json 两个预期未来对象；其余新增文本所指本地对象均存在。旧历史导航链接没有被伪称全部重审。

本审稿现在完成的 PASS 不覆盖尚未组装的源索引／manifest 最终内容，也不预告未来 Git 提交、main ref 更新、完整远端其他 leaf 保护或 Forum 回帖成功。它们应由实际组装与读回结果分别绑定；本审稿、作者稿及旧材料的冻结字节不应为追写后来操作而改变。

本轮唯一请求的报告范围澄清已经完成，并通过完整可逆映射核准；没有发现需要改动五份新主稿、其完整审稿或六导航的其余转录／组合问题。已证结果提供新成本比较、有限结构方差、同 SQ 信息／线性界与精确组合接口。原始正均值、宏观非线性／屏均值尾、一般有环计数与无累积损失传递仍是明确未支付的工作；原完整非高斯共形标度极限问题仍开放。
