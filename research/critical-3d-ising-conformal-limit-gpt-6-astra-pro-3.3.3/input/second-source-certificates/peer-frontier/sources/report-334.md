# 第36批：真实第二源的连接证书与指定源扇区占据

2026-10-09 UTC；Unit **Ising 3.3.4**。接续第35批。本批新数学为 SC1–20：在同一实际两色前缀上，以有限换源证书给出连接概率下界，再接入原 Gaussian 起点加权的 unsigned 占据估计。audit_response 独立形成，audit_native 完整非作者审查 PASS，无必修。Root 负责题目／采用范围和整合；本报告及最终转录检查不增加数学独审票。

**原始问题仍 OPEN，既未证明也未反驳。** 新结果保留证书代价、原法则、原停时和源尾门槛；不将有限证书扇区解释为全部历史已获支付。后继三维绕行与首次失配图研究不进入本批前提。

## 1. 原始联合目标与接续状态

原题面固定零场、单位最近邻耦合、三维临界自由态，要求存在固定 \(c_{\rm norm}>0\)、\(\Delta_\sigma\in(1/2,1)\)，使
\[
 \Phi_a(f)=c_{\rm norm}a^{3-\Delta_\sigma}
            \sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
沿全部实 \(a\downarrow0\) 无抽子列地在 \(\mathcal S'(\mathbb R^3)\) 收敛；每组固定实 Schwartz 测试的所有混合矩同时收敛。同一极限场必须非高斯，满足完整标量 OS 条件，包括欧氏不变性、反射正性和聚类；分离点核光滑，二点归一为 \(|x-y|^{-2\Delta_\sigma}\)，并满足全部有限有效 Möbius 变换，包括 SCT 的协变律。本文 \(c=EX^4/V^2=3-2\delta\) 是四阶比值，不是题面的 \(c_{\rm norm}\)。

第35研究实际提交为 [9e3c4db3](https://github.com/TheorySwampland/ising-model/commit/9e3c4db3b879bb5690167c51f7c30336b57948de)，实际父 a5e4a5118f81f0ed28e674a1a84bed1549aa22c9；31份完整 raw 原文合1703890 B，逐字及 bytes/LF/CR/Git blob/SHA256 全同。独立收据 [bff9c505](https://github.com/TheorySwampland/ising-model/commit/bff9c50526343056072c624a5748893f97f8d364) 的41425 B、932 LF也完整回读一致，实际父3574fcc6。两次 CAS 均无重试；研究保10630未选旧叶，收据保10661全部旧叶。第一次研究正文整组回读曾因一份结果缺失／报错而中断，未保存正文、不计核验；随后只读重取31份成功，详细事件保于[已执行收据](../../../publication-batch35.json)。

本批内容接续快照为2026-10-09 09:01:03 UTC的 main bff9c50526343056072c624a5748893f97f8d364，完整未截断 tree ed92f34f460362ad2f3f0f65df33856ae4ccdccc，10662非目录叶、13平等unit、own775。Own精确匹配第35实际研究／收据；769旧非导航中766本地核同，另3项只在原远端树保留。AGENTS.md保持 a25aef365903faa0f4faed1f8b6255385620b25d；未读 AGENTS2。真正发表另用新鲜父树与 CAS，不能用这里的内容快照覆盖后来改动。

所有unit地位平等。下文引用按原假设、证明、实际阅读及来源判断；[完整地图](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/remote-main-intake-batch36.md)分开当前全树元数据和固定0f69的五份新前沿报告。目录大小与编号不构成数学权威。

## 2. 原实验、实际核心与需要支付的量

采用[SC原稿](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/second-source-connection-transfer-batch36.md)及其[完整独立审稿](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-second-source-connection-transfer-batch36.md)。最初 \(\mu\) 按 \(w_aw_bG_G(a,b)/V\) 抽有序生成标记并抽源为 \((a\triangle b,\varnothing)\) 的两流。P再加入独立原目标对；proper Q 的四物理标记先验为
\[
 Q_0(a,b,x,y)=\frac{w_aw_bw_xw_y\,g_G(a\triangle b\triangle x\triangle y)}
                    {cV^2},
 \qquad\text{实际流源 }(a\triangle b\triangle x\triangle y,\varnothing).
\]
名义 NS 仍从 \((a\triangle b,\varnothing)\) 出发。四有序物理标签保重复，仅源集合模二化；记录保留分别两色回答。T在目标分离删除的答案揭示前停止，该答案不计；其他允许退出答案仍计其回答前一步。原更早停时、所有原好旗标可留在可预测掩码中，没有未来成功条件化。

在正质量活前缀上选实际可预测 CP 核心B：同时保两目标，外部只有规定的真实单顶点附件。投影名义源为 \(A_1,A_2\)，实际未读核心两流源为
\[
 (L,A_2),\quad L=A_1\triangle xy,\qquad
 s=g_B(A_1),\quad r=g_B(L)/s,\quad
 G_B=G_B(x,y)=G_H(x,y),\quad b_0=G_G(x,y),\quad Z=r/(cb_0).
\]
附件因子在这些比值中按CP原条件消去；不允许任意删核。可行性保证所有分母正。

对不同目标，\(\zeta=Q(x\leftrightarrow y\text{ 于实际剩余核心并支撑}\mid\mathcal F_k)\) 是原条件概率，未被算法额外揭示。BK量 \(b_F=\mathcal A_F/r\in[0,1]\) 已对其真实辅助根法则积分，是可预测数；它的辅助分离事件在 \(B-e\)，不能与这里的实际连接事件或第二色混同。若F来自更大合法片，保原真实反积分，不跨根空间挪用原始filter。重复目标、外部查询及既定允许桥的零费用分支仍按原约定排除。

## 3. 新的有限换源比较及其证明理由

先在有限图、正有限无量纲边耦合 \(J_e\) 上令 \(t_e=\tanh J_e\)。给定可行偶源 \(L,D,A\) 和有限边集
\[
 \partial\Gamma=A\triangle D,\qquad \tau_\Gamma=\prod_{e\in\Gamma}t_e,
\]
对每个仅依赖**两流并支撑**的非负递增函数 \(\Psi\)，SC6证明
\[
 \boxed{\quad E_B^{L,A}\Psi\ge
       \tau_\Gamma\frac{g_B(D)}{g_B(A)}E_B^{L,D}\Psi.\quad} \tag{36.1}
\]
系数属于 \((0,1]\)。这是保真实源归一化的比较，不是任意带源流以常数1支配真空流的断言。

关键机制是两色奇偶支撑 \(\xi_1,\xi_2\) 外加独立 Bernoulli-\(t_e^2\) 装饰，精确恢复全部整数电流的并支撑。第二色翻转 \(\Gamma\) 的权重为
\[
 T_\Gamma=\prod_{e\in\Gamma}t_e^{\,1-2\xi_{2,e}},
 \qquad E_D T_\Gamma=g_B(A)/g_B(D).
\]
最需处理的情况是该边原来仅第二色为奇：翻转后失去强制占据，保留新装饰为开的概率 \(t_e^2\)，再乘权重 \(t_e^{-1}\)，恰留下 \(t_e\)。其余两种情形同样至少留下 \(t_e\)。逐边相乘并用真实归一化，得到(36.1)；GKS给系数上界1。

因此，(36.1)不覆盖分色标签、整数大小、带符号函数或非递增辅助 pivotal filter。不能沿用全部旧装饰后声称同样本支配。KS的有限奇偶翻转和既有双偶装饰是继承输入，新推导是付装饰损失后的并支撑比较及其实际源归一化；不作全仓库穷尽首创声明。

## 4. 同一真实前缀的三个证书

选实际核心内可预测有限T-join \(\Gamma_0,\Gamma_t,\Gamma_m\)，边界分别为 \(A_2,A_2\triangle xy,A_2\triangle A_1\)，定义
\[
 \kappa_0=\frac{\tau_{\Gamma_0}}{g_B(A_2)},\qquad
 \kappa_t=\tau_{\Gamma_t}\frac{G_B}{g_B(A_2)},\qquad
 \kappa_m=\tau_{\Gamma_m}\frac{s}{g_B(A_2)}.
\]
比较锚点分别是真空第二源、目标pair第二源、与第一投影名义源相同的第二源。(36.1)及原switching／有限分量奇偶约束给
\[
 \boxed{\quad\zeta\ge
       \max\{\kappa_0G_B/r,\ \kappa_t,\ \kappa_m\}.\quad} \tag{36.2}
\]
三个系数都在 \((0,1]\)。\(A_2=\varnothing,xy,A_1\) 的精确强迫机制保持先行归属；本批增加的是绕这些锚点的显式有限换源代价。在临界无穷图上，强迫连接需要已声明固定有限源分量有限性，不能只凭边界奇偶将源配到无穷远。

共同耦合 \(t\in(0,1)\) 时，长度不超过m给 \(\kappa_0\ge t^m\)，另两种给 \(\kappa_t,\kappa_m\ge t^{2m}\)。后两项用反向GKS，并非漏掉一个t因子。长度只是充分条件；真正比较损失 \(h_0=\log g_B(A_2)-\log\tau_{\Gamma_0}=\log(1/\kappa_0)\ge0\)，长证书不必有大损失。

若保原旗标 \(Z\le M,\ G_H\ge\rho b_0\)，其中 \(M>0,\ 0<\rho\le1\)，令
\[
 \eta=\min\{1,\rho/(cM)\},\qquad
 \gamma=\max\{\eta\kappa_0,\kappa_t,\kappa_m\}\le\zeta. \tag{36.3}
\]
未用项可省略，两个非真空证书本身不需这两个旗标。证书由已记录源及核心选取；可在实际可数前缀树上以固定枚举选择最短有限T-join，不能偷看未来电流路径，也不把有限盒优化器通过未经证明的连续性换到极限。

## 5. 指定扇区的原 unsigned 占据预算

令 \(U=|K_a|+|K_b|\)、\(M_w\) 为RSO原proper Q完整双根大小与带权质量，保重合／singleton双计。对原回答前掩码 \(0\le m_k\le1\)、内部非桥计费以及固定 \(0<\varepsilon\le1,n\ge0\)，原根时钟和 \(\gamma\le\zeta\) 给
\[
 E_Q\sum_{k<T}w(z_k)m_kb_{F,k}
        1_{\{\gamma_k\ge\varepsilon,\ s_k<t^n\}}
 \le \frac{\Delta_{\rm deg}}{\varepsilon}
              E_Q[M_w1_{\{U>n\}}]. \tag{36.4}
\]
其中三类证书的并集只经最大值计一次。两投影名义源 \(A_1,A_2\) 相差固定m条边的配置、或第二源与目标pair相差固定m条边的配置，可取 \(\varepsilon=t^{2m}\)；第二源自身短证书在原旗标下可取 \(\varepsilon=\eta t^m\)。不宣称这些配置与既定宏观好事件的交集有统一正质量。

把(36.4)左边乘c，原 \(\mu/Q\) 变换精确给
\[
 \frac1V E_\mu\sum_k\sum_{x,y}w_xw_yw(z_k)m_k^{xy}\mathcal A_{F,k}^{xy}
  1_{\{\gamma_k^{xy}\ge\varepsilon,\ s_k^{xy}<t^n\}}. \tag{36.5}
\]
每目标自身的停时、两源、核心、证书、filter与掩码都在该求和项内。原目标概率 \(w_xw_yb_0/V\)、密度 \(r/(cb_0)\)、unsigned归一化 \(\mathcal A_F/r\) 的消去保c、V准确，没有重抽目标或重定四源先验。

真正临界、完整Gaussian源、全部实 \(R\ge R_0\)、\(L\ge16\) 上，已审RSO/RM输入使
\[
 \frac1{\lambda_R}E_{Q_R}\sum_{k<T}w_R(z_k)m_kb_{F,k}
 1_{\{\gamma_k\ge\varepsilon,\ 
 s_k<\exp[-\log(1/t)L\lambda_R]\}}
 \le \frac{\Delta_{\rm deg}\sqrt{60/c_R}}{\varepsilon}
 \sqrt{\min\{1,(2\delta_R+C_*L^{-1/2})/c_R\}}. \tag{36.6}
\]
这里 \(c_R=3-2\delta_R\)，\(\lambda_R=\sum_z w_R(z)G(0,z)\) 是原同一Gaussian源的一点加权响应，RM的缺陷记号为本unit的两倍。固定 \(\varepsilon>0\)，沿实际存在的 \(R_j\to\infty,\delta_{R_j}\to0\)，先取j上极限再令 \(L\to\infty\)，所示占据消失。用长度设定ε时m也必须固定；上界不构造collapse族，不自动与下界需要的H族相交。

## 6. 非空扇区校准与临界限序

SC19–20给真实有限三维晶格子图的两格梯形例：七边 \(ab,au,bv,uv,uz,vw,zw\)，生成标记(a,z)、目标(u,w)。正proper Q前缀依次回答 \(ab:(0,1),au:(1,1),bv:(0,1)\)，剩余右方块的名义源 \(A_1=uz,A_2=uv\)，实际第一源zw，下一查询uv为非桥。因此 \(A_2\) 不属于上述三个精确锚点，却有一边真空证书。直接树奇偶计算给
\[
 p=q=\frac{t^2}{1+t^2},\qquad
 b_1=\frac{2t^2(1-t^2)}{(1+t^2)^2}>0.
\]
有符号响应抵消而unsigned量不为零，说明比较对象选对。原前缀上可取固定 \(\rho=t^2,M=3t^{-4}\) 保似然／协方差旗标；附加时钟和标记条件只在其参数容纳该圆柱时成立。这不是任意预定宏观常数下的频率下界，也未证该例的极小源部分有正质量。把有限图耦合设为 \(\beta_c\) 仍不等于无穷临界边缘。

临界构造先固定物理标记、正质量有限前缀、实际CP核心及有限证书。有限坐标奇偶翻转的精确有界密度和双偶装饰在该真实无穷法则上成立；连接事件由递增有限路径见证处理，源强迫锚点使用已继承的固定有限源分量有限性。随后在实际前缀树选择证书，先有限horizon、再非负Tonelli；每固定实R恢复完整可和Gaussian的原四标记混合，最后才变R。没有增长证书一致盒率、未来存活条件化、有限无权寿命或终末逆源UI假设的偷渡。

## 7. 固定0f69五份前沿报告：只采用已读层级

[固定前沿备忘](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/frontier-fixed-0f69-batch36.md)只比较2b63与0f69：排除本unit后303路径变化，直接output候选7件中排除2个status，得到5份新报告，58549 B／747 LF由scale全文读；18个链接主稿／审稿仅核metadata。后来的QVL全文接入另属下一批，不能回填这份报告级来源。以下均是固定报告陈列的结论及范围。

| 来源 | 报告陈列的已付内容 | 仍需保留的条件或缺口 |
|---|---|---|
| 3.3.2 B85 HLE | 同H/IP-H、统一初始 \(1<p<2\) 矩、保留上穿质量下，晚期两回答源弱且原P实际Hellinger累积量有正概率下界 | 不给晚索引速率、不覆盖所有坏尺度，也不转成合法终末odd-spin正能量 |
| 3.3.2 B85 BMQ | 排除用特定FBR17确定粗上界J支付固定大c的FK根成本；给J低尾／Laplace趋零 | \(L\le J\) 不能反推真实L发散；全支持直接触边项、固定c和原SQ保留 |
| 3.3.3 LFR | 实际signed预测差四阶界 \(ED^4/V^2\le6\Theta_Ir_I^2\)，去掉旧对数 | 保负系数抵消能量、原SQ同族、有限或明确有限行和可数域；其窗口不是优于既有BW的最小窗口 |
| 3.3.3 QVL | 原proper Q普通查询方差上界 \(B(\delta)=\min\{1,3(2\delta-\delta^2)/(3-2\delta)\}\)，有限horizon fresh删图自旋耦合／记录因子化 | 实际physical H、原T；不是P完成测度，不额外删除CP核心，不扩展任意无穷终末场；本批仅报告读取 |
| 3.3.3 SX | \(\lvert b_x\rvert\le w_R(x)\) signed源和指定可数确定观察，保原V比较分母与真实遗漏抵消 | raw平方仍需明确 \(r^2Q\log(eQ)\to0\)、同SQ缺陷族；不含随机NS或无预算一般可数集 |
| 3.3.3 STA | 原P实际回答损失完成测度、指定ST切片试探给含 \(\lambda_R/R^2\) 的捕获上界 | 额外衰减未证；不排除全部odd trial，OT映射不能冒用ST计数；支撑数量不付响应／非对角协方差 |
| 3.3.5 B32 SB／端点／EQ | 整个单点实验的正Laplace谱；固定阶端点余项；整个平衡双点实验指数预算 | 单点有全右导数但Taylor半径0；EQ需两点、正相等响应／率及 \(0<\theta<1\)；不能嵌入大记录逐块相加或任意联合换限 |

这些报告使若干“全部预测器四阶预算未付”之类旧说法不再准确；已付的确定观测子类与普通查询预算应保留。同时，报告提及的self-review不变成独审，本批也不继承所链接主审或primary的全文阅读。已有切线欧氏性、固定律后的矩UI等条件成果不抹去，原联合目标不因此闭合。

## 8. 来源、角色、执行与下一接口

[来源主索引](../../../whole-record-natural-input-kernels/peer335-b36-intake/sources/input/batch36-source.json)保存SC作者3件、完整审稿3件、前沿3件，共9原件165890 B／2786 LF；另3件独立来源结构元数据203547 B，12份原样副本合369437 B。三账26顶层occ／17唯一source blob；22occ原有绑定，4个RSO原occ保持当时未绑定。25次原行绑定对应18唯一三元组、15路径、3refs；外置准备另有2个不在行内的三元组，合20，不能改记成新增top sources。

三原账及外置六项准备记录均逐字节重建；原header、键序、reading、role、pending和null完整保留。原六JSON含71完整身份声明，外置准备另6，共31实际路径；SC六件自身的56声明／23路径是另一口径。0f69旧旁表15source blobs／40路径保持；本批bff9新旁绑定为17／42，包括现在确已发表的RSO两正文，不能回写旧账历史。18个前沿linked proof metadata、8次RSO header元数据及2次context-only FC均分开记。

Root完整读SC229 LF及审稿116 LF、两freeze75／128 LF，完整读前沿memo98 LF、其freeze145 LF、来源memo77 LF／freeze111 LF，完整解析三账及全部角色／读取字段；不继承scale的五报告证明阅读或任何未读祖先。采用记录与[采用边界](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/adoption-scope-batch36.md)固定这些范围。同步后继的primary／QVL进一步阅读不作为本批SC前提。整组[转录检查](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/check-batch36-report-transcription.md)只有零新数学票的转述／范围／身份作用；[manifest](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/check/batch36-manifest.json)记录实际冻结及发表保护。

所有新Python只用于身份、JSON和树／文本元数据，并经uv；数学程序、符号／数值／枚举／模拟、旧checker、其他unit写入均0。SC审稿第一次保存的JS解析错误发生于工具执行前、无写；原CP显示截断已补全。前沿初次fetch参数名错误和缓存store key错误均按原记录保留。Root首个B36副本helper因多余括号在Python解析阶段失败、无任何执行或写入，修正root helper后完整metadata一次通过，原件不变。历史B32／B33 launcher偏离、B34报告修订和B35显式参数域修订均继续保留。

本批实际剩余接口是原 \(\{\gamma<\varepsilon\}\) 的 \(b_F\) 加权占据、正逆源幂及其积分、空间权与target/core费用、同H上合法正odd-spin捕获。SC本身没有证明通用 \(b_F\le C\zeta\)，也没有反驳这种更强可能性；有限证书扇区不能消除这些义务。后继应直接研究原两色历史的证书分布与三维删边几何、普通查询损失和完成测度的真实接口。无尺度一致非高斯幅度、固定纯幂归一化、全实mesh唯一同场及全部矩、光滑OS／Möbius-SCT联合证明，原题仍OPEN。

