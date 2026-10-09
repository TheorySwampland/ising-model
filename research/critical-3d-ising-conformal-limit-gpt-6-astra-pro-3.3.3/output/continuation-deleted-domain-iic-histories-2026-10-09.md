# DV/EH 接续：任意删除图真空分量与实际 IIC 历史

Ising 3.3.3；2026-10-09 UTC。原三维临界 Ising 非 Gaussian 共形标度极限仍 **OPEN**。本批采用 [DV 主稿](../work/boundary-pinning-and-deleted-domain-vacuum-finiteness.md)/[完整独审](../work/review-boundary-pinning-and-deleted-domain-vacuum-finiteness.md)和 [EH 主稿](../work/actual-iic-interior-conditioning-and-component-histories.md)/[完整独审](../work/review-actual-iic-interior-conditioning-and-component-histories.md)。两项都在原固定格距临界模型中工作，不假设 deficit collapse、Gaussian 源幂律或标度极限。

## 1. DV：确定任意删除图上的全部双真空分量有限

令 \(H\) 是任意确定的 \(\mathbb Z^3\) 顶点/边子图，保留边的耦合仍为 \(\beta_c\)，洞边界自由；允许无限多洞、断图和孤立物理根。\(Q_H^{00}\) 是两份独立、按自由盒极限构造的空源整数流。若 \(C_x\) 是正支持并集的完整根分量，则 DV 得到
\[
Q_H^{00}(C_x\not\subset\Lambda_L)
\le m_L(x)^2,\qquad
m_L(x)=\langle\sigma_x\rangle_{\Lambda_L}^{+}\longrightarrow0
\]
对每个固定保留根 \(x\) 成立。右边使用完整环境立方体的原 plus 磁化，定性地统一控制任意内部删除几何。该界也在包含相应内层几何的每个有限自由外图中成立。

有限图的新机制是
\[
Q_G^{00}(x\longleftrightarrow B)
\le \bigl(m_G^{B+}(x)\bigr)^2.
\]
只给边界集合 \(B\) 到 ghost 的边增加耦合 \(h\)。完整分量避免 \(B\) 的展开系数不随 \(h\) 改变；外部/全图配分函数比的导数由真实自旋 GKS 控制。两色中任一指定 ghost 边同时为零的概率至多 \(\operatorname{sech}^2h\)，因此总误差至多 \(|B|\operatorname{sech}^2h\)。有限切换给平方二点式，最后在有限自旋图上令 \(h\to\infty\)，得到上述 pinning 界。没有使用任意 current support 随机序或 current FKG。

固定 \(B\) 为内图的外邻点并将其自旋固定为 plus，内图与更远区域分离。随后只在自旋侧恢复缺失的正边与 plus 边界场，由 GKS 控制在环境 \(m_L(x)\) 下。UC 的临界磁化消失是旧输入，DV 没有证明其速率。

整数流的有限边 count 概率由原自旋期望表示，结合每边平均计数 \(\le\beta_c\) 得到局部 count TV 极限。固定立方体的首次逃逸由有限边决定，故可先传递逃逸界，再令 \(L\to\infty\)。按可数顶点取并，得到每个确定 \(H\) 上所有分量同时几乎处处有限。对固定有限物理标记，其完整两色分量记录也在自由外盒下 TV 收敛；证明先截在固定 \(L\)，再移除截断，保留重复标记和孤立根。

这里没有构造所有图掩码的共同样本，也没有证明任意无限 current Gibbs 规范的唯一性、全无限计数数组的 TV 收敛、三个以上真空颜色的有限性，或移动源/窗口的统一速率。

## 2. EH：真正扩大到完整内部计数的条件律

在原 pair-plus-vacuum IIC \(\mathsf I=P^{0\infty,\varnothing}\) 中，令 \(C_0\) 为完整正支持并集的原根分量，\(H_0=\mathbb Z^3\setminus C_0\)，并令
\[
Y_0=(C_0,n_1^{\rm in},n_2^{\rm in}),\qquad
K_H=(Q_H^\varnothing)^{\otimes2}.
\]
\(Y_0\) 保留根分量的全部顶点与两份内部整数计数。EH2 证明原先已经采样的外部计数满足
\[
\mathcal L_{\mathsf I}(n_1^{\rm out},n_2^{\rm out}\mid Y_0)=K_{H_0}
\quad\text{a.s.}
\]
这比 CK17 只条件于顶点掩码的信息更多，不能单纯用 tower property 获得。

实际证明先在原完整 Gaussian pair 先验 \(\pi_s\) 的有限源流中保留每个完整有限分量的全部内部计数，做无除法的 component factorization。固定源自由极限后恢复原归一化 pair 混合，再使用 CK 的完整掩码与原局部计数联合收敛。两个 erasure 是有限坐标函数；CK 的外部核统一有限盒近似支付右侧条件核的极限。最后通过可数生成类和 monotone class 得到整个内部 sigma 域下的外部条件测度。没有将两个分离的边缘极限当作联合极限，也没有条件于普通真空流的无限零边事件。

## 3. 实际未暴露流的有限分量历史

对每个确定 \(H\)，查询固定顶点并记录其整个有限分量 \(r\)，包括两色内部整数计数及全部零 crossing counts。令 \(S(r)\) 为被移除顶点集合，\(p_H^z(r)\) 为记录概率。EH7 的原无除法形式是
\[
E_{K_H}\!\left[1_{\{\mathcal R_z=r\}}b(n^{\rm rem})\right]
=p_H^z(r)\,K_{H\setminus S(r)}(b).
\]
固定记录的事件由有限 incident edges 决定，有限图因子化和 CK 局部 count TV 支付自由极限；零概率原子也保留等式，不做除法。有效记录、删图映射和完整核对 \(H\) 都是 Borel，因此该确定图恒等式可以合法对随机 \(H\) 积分，不需要对不可数图族交叠例外零集。

在独立随机 tape、\(Y_0\) 与已揭示的完整分量记录所生成的原历史中，允许可预测地选择下一查询顶点。对每个有限步，以及该离散历史中每个几乎处处有限的 stopping time，
\[
\mathcal L(n^{\rm remaining}\mid\mathscr F)=K_{H_{\rm remaining}}
\quad\text{a.s.}
\]
数组仍是原 IIC 的未暴露计数；各步未重采样。DV 只负责每次查询的完整分量有限，EH 的无除法/Borel 恒等式负责历史条件律。与逐步 fresh kernel 过程相同的是规定 query/record 的有限历史分布。

固定确定、可和的 Poisson 提案强度在有限时间内产生有限次提案，因而也在此范围。先将整个独立 tape 放入较强信息域，再在剩余图可测时 coarsen 到有效跳时和记录，可以保留等待与跳时信息。任意看见未暴露外部计数、任意 current-dependent clock、无限 stopping index 或依赖全初始分量的政策之有限源到 IIC history TV，都不由这里推出。

## 4. 对原问题的意义与尚未支付部分

本批支付的是原模型中可复用的实际条件流结构：任意 free 删除图的双真空全分量有限，及原 IIC 全内部记录后、规定有限分量历史后的精确外部核。它使后续随机图论证能使用真正条件律，不必把 fresh-spin 比较或一时边缘相等混入原记录。

尚无 \(m_L\) 的定量速率，不能把固定图/固定标记记录 TV 当作原 Gaussian 源尺度的宏观传递。普通原自旋场在给定已选 current record 后的条件律仍未被识别为 \(\mu_H\)。MI 的 \(\Omega/E/\Gamma\)、原 proper \(Q\) native 奇响应、正 Binder 幅度、固定纯幂的全实网格唯一非零极限及完整 Möbius 协变仍未支付。

IT 的新尾事件/无限交集候选尚在独审，本批不提前采用其结论；LM 已有完整独审，仍按其实际原件另批接入。各 unit 的地位相等，任何接口都不能因来源身份被扩大。

## 5. 原作者、完整独审与来源范围

Foundation 分别是 DV 与 EH 的唯一新作者；root 仅提出方向、协调并核读采用，0 新证明贡献。NI 在每个候选出现前分别冻结21件、22件独立旧准备，然后完整重建 DV155LF/DV1–15/十请求与 EH150LF/EH1–11/十一请求。两篇全审分别91LF、95LF，均 PASS、必改0。此批有两票独立的新结论审稿，审者为同一名；不因此计算两个不同审者，也不重发其 UC/CK/AR/GM 或自身旧作者祖先票。

Root 完整接收四篇共 **491 LF**，不继承作者和审者的底层 primary 阅读数量。DV 的三篇 modern primary 核查只支持限定归属，整篇工具缓存留在包外，URL/版本/范围/hash 在原包；未把其他图类结果引入任意 \(H\) 的证明。EH 的 late DV PASS、旧准备中 four-versus-six 的文字澄清，以及全部 freeze 时序都保留原样。

四个 native 包149件，四份 canonical 主审副本，逐对象身份全部相等。数学程序、收到 helper 执行及重放均0。DV 审者的 primary-response metadata 分组失败、EH 审者两次进程创建前断连及恢复读取分别按原账保存，不算数学失败或未发生的 Python 执行；原冻结包未因这些记录被改动。

## 6. 实际准备及并发保留

**上传前并发更新。** 后续 fresh main 为 `21277f0b6d197d5035ccc7b6703dc06f89cfd48e`，真 tree `2afd7d5cd21a1bdc0c3b0ac397454b30125de32f`，实际闭包 11973 叶；相对已全文回读的 CS 共 108 个叶变化，其中本 unit 17 个。首次上传前观察中的三份导航基线发生冲突，其余全部本批新路径仍空闲。当时尚未创建本批 blob；原准备版与首次冲突记录完整保留，三份导航按新远端原文重新纯插入，未声明的新旧文件 mode/type/blob 全部保留。冻结/新 canonical 正文不因并发改写。下文初始准备 SHA 是历史观察，不冒充当前发布父提交。另一次 root 路径差异显示将字符串误当对象，在任何嵌套工具调用前抛出 TypeError；按实际字符串结构修正，仅属只读元数据显示，无数学或原件影响，实际失败记录保留。

准备 main 为 `d150a9c13c7186bcfa5a9043fd15b62ff15396e9`，实际 commit.tree 为 `1bcbee3de2997ca3d8f272c96c86e9837dcdcc77`，2026-10-09 11:08:50 UTC；实际闭包11,917叶，相对已全文回读的 CS 共44个叶变化，本 unit 0。三份固定 ref 导航均已读取。树闭包使用实际 root/research/变化子树与完全同 SHA/type/mode 的旧闭包，不声称本次完成整仓 recursive GET。

[上一 CS 实际回执](../input/deleted-domain-iic-histories/second-source-certificates-publication-receipt.json)已在导航改动前归档。计划162件，159个新路径、三份导航纯插入；其他 unit 和未声明同 unit 叶的 mode/type/blob 必须完全保持。旧并发后台全停和未发布工作仍未知。发布须 fresh parent/路径基线、非 force expected-SHA CAS、实际整树验证和固定提交全文回读；此准备稿不预先声称成功。

[完整来源清单](../input/deleted-domain-iic-histories-source-manifest.json)、[审计](../input/deleted-domain-iic-histories-source-audit.md)、[原件索引](../input/deleted-domain-iic-histories/README.md)。原非 Gaussian 共形场目标仍待解决。
