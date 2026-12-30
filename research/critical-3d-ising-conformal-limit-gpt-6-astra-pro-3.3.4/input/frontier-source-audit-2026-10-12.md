# 已发布 frontier 的只读来源核对：2026-10-12

审查者：/root/frontier_review。固定远端 main：**daa9de820bce9fc90b2a2e055a5bd7ec77c19199**。本文件仅整理已发布来源、假设与实际结论范围；未参与本轮新候选的形成，也不签发新的数学 PASS。

## 1. 结论与交接读域

本次分配的 11 个 unit 与上一回执树相比共有 **164 个 leaf 变化**。只有 3.3.10 的 ENTRY 变化；legacy Ising 3、3.3.7、3.3.8、3.3.9 都有新报告或正文而 ENTRY 不变。因此，仅比较 ENTRY 内容会漏掉当前 frontier。

定向全文核对的四组已发布正文及完整复核，给出四项会影响路线判断的来源事实：

1. **LY 已将一个处处正 Schwartz 源的四阶缺陷、整个场的高斯性与实际 EX 历史方差损失接通。** 在其 M0 与实际历史契约内，不能再把“只有一个探针，尚缺全场混合矩或一致可积”当作尚未支付的接口；实际宏观损失幅度仍未证明。
2. **HV 区分了原始无偏 FK 裁边实验与按平方簇质量偏置的历史补全实验。** 后者的合并增益多出方差项，不能直接当作 Binder 缺陷。微观孤立二点桥证书总尺度趋零；这只限制该证书，不证明真实损失趋零。
3. **PK 在 H2＋G 下识别了固定有限离面源的整个微观平面条件核及似然实验。** 隐藏的非线性平面预测信息可以与高斯体场同时存在；原有“固定有限平滑 trace 加固定正噪声”的恢复障碍并未被推翻。
4. **CC 给出单 current、固定可和非负场、有限源下完整物理组件几乎处处有限性。** 它不证明两个 current 的并集有限，也不支付反复出现的宏观组件占据下界。完整奇边条件与完整正支持条件下的偶装饰分布必须分开使用。

上述四项是对**既有直接正文和已发布复核**的范围核对，不是本次另行证明四个新定理。其引用的外部论文和未展开祖先正文，没有在本次被重新全文审查。

**交接给 root 的读域是本备忘录及随附来源账。root 即使将两者全文读完，也不自动继承本审查者的任何 ENTRY、报告、正文、完整复核、handoff 或原始输入阅读。** root 后续若直接采用某份旧正文中的定理，须按自己的实际阅读与所采用的明确假设记录；可以将本备忘录作为有边界的二级来源核对结果引用，不能把它登记成 root 已全文读过直接证明。

在本次实际核对的已发布内容内，未发现完成原始目标的证明。未读正文的 unit 不属于这一证明层面的否定结论；各 unit 只按假设、证明与来源判断，未作模型或编号排序。

## 2. 原始目标

本次全文读取 3.3.10 中保留的原始 input/problem.md（18 LF，blob 30a1064c0386821a8a3653fa52eb0e8791b92a76）及 input/README.md（23 LF）。它与用户所指定的原始目标一致：

在三维最近邻临界、零外场、自由边界无限体积 Ising 测度上，证明存在固定常数 c＞0 和固定指数 Δ∈(1/2,1)，使

\[
 \Phi_a(f)=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]

沿所有正实 mesh \(a\downarrow0\) 收敛为实值温和分布随机场，且具有所有实 Schwartz 混合矩；满足目标中指定的 Osterwalder–Schrader 正则性、欧氏对称、反射正性与聚集；至少一个实探针非高斯；分离点相关函数平滑，二点函数规范化为 \(|x-y|^{-2\Delta}\)，并满足包括特殊共形变换在内的允许 Möbius 变换协变关系。[original-problem]

这里 c、Δ、全 mesh 唯一极限、非高斯性及全共形协变均是**待证明结论**。子列紧性、可变协方差的高斯近似、某个条件 Gaussian experiment、必要查询复杂度，分别只支付相应局部接口。

## 3. 固定状态和每个 unit 的实际读域

当前完整树快照观察于 **2026-10-12 03:53:32 UTC**；main 的父提交为 130f3e61688ddd472afa8d188106836ecd306800，根树为 1ed410f5862841e09106169f87930d63d6b949f2。树来自 parent 提供的当前快照与上一回执 compact tree。本次对分配的所有 leaf 逐一比较 mode/type/SHA；这是 metadata 阅读，不是全仓库正文审查。

下表中的 Ising 3 指目录末尾为 -3 的 legacy unit，**不指 3.3.3**。base、-2、defect 对应其完整目录名；其余 3.3.x 使用共同前缀 critical-3d-ising-conformal-limit-gpt-6-astra-pro-。

| unit | leaf 变化 | ENTRY 变化 | 本次实际内容阅读 | 原假设／结论层级 |
|---|---:|---|---|---|
| base | 0 | 否 | 仅 leaf metadata；未重读 ENTRY/report/main/review | 未重新判断其定理假设 |
| -2 | 0 | 否 | 仅 leaf metadata；未重读 ENTRY/report/main/review | 未重新判断其定理假设 |
| legacy Ising 3 | 24 | 否 | ENTRY 全 60 LF；status 仅 LF 1–750、2073–2126，共 804 LF；另看全篇标题索引 | 导航报告；A_c≥0 分支未选，使用正分支的主张保留 A_c＞0；未新增独审 |
| defect | 0 | 否 | 仅 leaf metadata；未重读 ENTRY/report/main/review | 未重新判断其定理假设 |
| 3.3.2 | 0 | 否 | 仅 leaf metadata；未重读 ENTRY/report/main/review | 未重新判断其定理假设 |
| 3.3.5 | 0 | 否 | 仅 leaf metadata；未重读 ENTRY/report/main/review | 未重新判断其定理假设 |
| 3.3.6 | 0 | 否 | 仅 leaf metadata；未重读 ENTRY/report/main/review | 未重新判断其定理假设 |
| 3.3.7 | 41 | 否 | ENTRY 67 LF；B12 351 LF、B13 280 LF 全读；PK 正文 605 LF＋复核 100 LF 全读 | PK 保留 H2＋G；其他 AP/RO/TS/HG/AF 仅报告范围 |
| 3.3.8 | 48 | 否 | ENTRY 67 LF；B13 368 LF、B14 383 LF 全读；无直接正文／复核阅读 | 报告条件仍包括特定 cooling、固定正噪声、协方差收敛或信息长度输入 |
| 3.3.9 | 19 | 否 | ENTRY 67 LF；B14 364 LF 全读；CC 正文 489 LF＋复核 157 LF 全读 | 单物理 current；固定可和非负场、有限可容许源；MP、ADCS 为所引祖先输入 |
| 3.3.10 | 32 | 是 | ENTRY 472 LF；B13 354 LF、B14 292 LF 全读；LY 584＋598 LF、HV 733＋430 LF 全读 | LY/HV 保留 M0、实际全部查询 EX 历史及自由删边测度契约；幅度下界未付 |

own 3.3.4、plain 3.3.1 和 3.3.3 不在本次分配的正文核对内，由 parent 另行处理。没有因为完整树中出现了它们的 leaf 就把它们算作已读正文。

legacy status 当前为 2126 LF；旧回执版本为 1366 LF。旧版本只作字节核对和文本差异 metadata，没有全文语义阅读。差异核验确认本次实际读取的 804 LF 覆盖全部新增和替换后的行，包括新插入 LF 19–750 与 2073–2090；余下旧段只看标题，没有冒称全文审查。

## 4. LY：四阶缺陷、全场高斯性和实际历史

**来源读域：** current main 584 LF 和完整 review 598 LF；当前数学段与被复核 LY-v2 的数学段逐字一致，冻结恢复见第 9 节。[LY-main] [LY-review]

### 4.1 明确输入

使用原始 Ising 线性场 \(X_a(f)=b_a\sum_x f(ax)\sigma_x\)，M0 为原始 bump 的统一二阶上界，\(q_a=a^3/|b_a|\)。mesh 集合可为子集；定理不先假定协方差已有极限。固定 \(g\in\mathcal S\) 在整个空间**处处为正**，令

\[
 V_a=Q_a(g,g),\qquad d_a(g)=3V_a^2-\mathbb E X_a(g)^4\ge0.
\]

一个紧支撑正源无法直接控制支撑外所有探针；处处正的条件有实际作用。

### 4.2 已发表结论范围

在 M0 下，\(d_a(g)\to0\) 与以下全场表述等价：所有固定实 Schwartz 混合矩趋于同 mesh 协方差的 Wick 配对；所有有限维复源整函数及固定阶导数在紧集上一致趋于其同协方差 Gaussian 表达；在一个固定弱 Hilbert 空间中，场律与同 mesh Gaussian 律的 bounded-Lipschitz 距离趋零；所有聚点场律都是高斯，允许退化。

这里“同 mesh”不能换成已存在的唯一极限协方差。证明使用 nonnegative Lee–Yang 乘积、包含重合坐标的非负四阶缺陷核、正确极化系数、先固定截断再取 mesh 极限的顺序以及具体紧 Hilbert 嵌入。没有额外假定所有带符号高阶混合矩已经收敛，也没有对任意带符号源直接冒用 Lee–Yang 零点定理。

对已存在的非高斯场极限，在 M0 下，每个固定处处正的 g 都有正四阶缺陷极限；常数可以依赖 g。正文还支付局部化误差

\[
0\le d_a(g)-d_a(\chi_Rg)
 \le 12M^2W(g)^3W(g-\chi_Rg),
\]

从而正的全支撑幅度能转到某个固定紧支撑源；不能预先指定任意小支撑。

### 4.3 实际 EX 历史接口及缺口

实际 prior 是源加权有序二源历史

\[
 \nu_a(x,y,h)=\frac{b_a^2g(ax)g(ay)G(x,y)\pi_{x\to y}(h)}{V_a}.
\]

\(K_h\) 保留全部零回答查询；对角源采用空历史；\(V_{a,K}\) 是真正自由删边模型的方差，不是自旋后验方差。正文给出

\[
 d_a(g)=3V_a\,\mathbb E_{\nu_a}(V_a-V_{a,K})+\varepsilon_a,
 \quad 0\le\varepsilon_a=O(q_a^2+a^3),
\]

以及
\[
0\le V_a-V_{a,K}\le \min(V_a,K_gq_a^2N_H).
\]

因此 M0、\(q_a\to0\) 和真实 prior 下 \(q_a^2N_H\to0\) 的概率条件推出全场高斯性，不需要先证明有限的平均查询数，也不需要方差正下界。反向地，非高斯极限强制正的真实平均方差损失及正概率的 \(q_a^{-2}\) 量级查询预算。

目标归一化给出 \(q_a^{-2}=c^2a^{-2\Delta}\)。若另能证明 \(aN_H\) 紧且 Δ＞1/2，就会触发高斯判据；这份正文**没有证明该查询紧性**，也没有证明实际宏观方差损失的正下界，更未证明 M0 在待定目标 Δ 下成立。

**路线含义：** 已支付的是四阶—全场与真实历史表达的接口。剩余输入应明确写成实际 prior 下的损失或查询性质；不能把尚未证明的性质从辅助探索、单独极限曲线或形式长度估计移植过来。

## 5. HV：两种 FK 实验与损失的正项分解

**来源读域：** current main 733 LF、完整 review 430 LF 全读；被复核冻结与当前稿的差异限于状态和来源尾注。[HV-main] [HV-review]

取同一个实际 \(\nu\)，令 \(V\) 为原始方差，\(\Lambda=\mathbb E_\nu(V-V_K)\)。对独立的**原始无偏 FK 配置** \(\omega\)，设 \(S(\omega)=\sum_C M(C)^2\)。发表的恒等式是

\[
 \Lambda
 =\mathbb E_{\nu\otimes\phi}[S(\omega)-S(\omega\setminus K)]
 +\mathbb E_\nu[\phi S(\omega\setminus K)-\phi^K S].
\]

两项都非负。第二项的符号来自条件所有 K 边关闭后的外部随机簇测度比较，未使用未支付的反条件概率上界。若裁断一个质量至少 \(s\sqrt V\) 的原始簇，使每个碎片质量不超过原质量的 \(1-\eta\)，便有 Binder 比至少 \(\eta s^2\) 乘真实事件概率。**该宏观分裂事件的正概率仍未证明。**

逐边恢复真实缺边的耦合，单步增量含两个非负项：原始 FK 中 S 与端点连通指示的协方差，以及不连通时端点两簇的质量乘积。完整恢复和可积，即使未先有有限平均查询数；但由此得到的是有限上界和等价的实际正项预算，没有自动产生正幅度。

另一个实验是：从 \(\phi^K\) 抽样，在奇查询处强制连接，再对零查询以 \(\tanh\beta_c\) 补全。它的上端边缘测度是 **\((S/V)\phi\)**，所以总合并增益满足

\[
 \mathcal M=\Lambda+\frac{\operatorname{Var}_\phi(S)}{V}.
\]

若直接将 \(\mathcal M\) 认作真实损失，会多计方差项。正文用两顶点最近邻模型直接展示两者不同，复核保留了这一反例和符号检查。

孤立二点桥给出合法下界

\[
 \Lambda\ge 2t(1-p)^{10}
 \mathbb E_\nu\!\sum_{e=\{u,v\}\in K} w_uw_v,
\]

但全格最近邻边的可用右端总和至多 \(O(b_a^2a^{-3})\)，目标归一化下是 \(O(a^{3-2\Delta})\to0\)。这是**微观证书的尺度上限**，不是 \(\Lambda\to0\) 的证明。

无限体积极限部分保留固定 mesh、适当固定源历史、临界 FK 有限簇和绝对可和源尾契约；不能由这些固定对象结论直接推出移动端点或全 mesh 的统一速率。HV 没有给出 Ward 恒等式或非高斯幅度。

## 6. PK：隐藏平面信息与体场 Gaussian 假设相容

**来源读域：** positive-kernel current main 605 LF、完整 review 100 LF；review 直接绑定当前 blob。[PK-main] [PK-review]

### 6.1 明确输入和固定对象

H2 假定固定 c、Δ 下所有正实 mesh 的精确 Riesz 二点极限；G 假定所有固定有限体场 Schwartz 源的 Gaussian 极限。这两项都没有由 PK 证明。源 \(f_1,\ldots,f_k\) 为固定有限个、紧支撑于上半空间且与平面有正距离的实函数，允许线性相关与退化协方差。

\(M_a\) 是给定**全部微观平面自旋** B 后，上半空间源向量 U 的随机条件律。其真实二复制恒等式来自反射正的平面条件结构。正 Gaussian exchangeable 混合的刚性调用 Zheng–Zhou 的既有结果；本次只核对 PK 中使用的契约，没有另读原论文，也没有把该一般定理记成本 unit 创见。

### 6.2 已发表结论及范围

在 H2＋G 下，

\[
 M_a\Longrightarrow {\cal N}(G,V-C),
 \qquad G\sim{\cal N}(0,C),\quad C_{ij}=Q(f_i,\theta f_j).
\]

固定有限参数紧集内，平面似然及固定阶导数趋向
\[
 \exp(uG-\tfrac12uCu).
\]
在同一真实平面测度中，实际条件均值 \(m_a=\mathbb E(U\mid B)\) 给出各有限 p 的一致似然逼近，成为这组固定实验的渐近充分统计量。条件协方差趋于 \(V-C\)，固定三阶以上条件累积量趋零。所述 Markov experiment 等价使用参数无关、可以依赖 mesh 与固定紧集的核；没有声称离散与连续分数变量本身直接 TV 收敛。

和固定有限个平滑 trace Y 联合看，未被线性 trace 捕获的条件均值残差，在极限中可以是独立 Gaussian 分量，其正能量为 \(R=C-L\)。正文对特定残差只声称律与二阶矩，而非不经证明地升级成所有高阶矩。

**仍开放：** H2、G、速度、增长参数族、整个微观平面 σ 代数的统一极限，以及能排除 G 的实际量。原有 RO 的“固定有限平滑 trace＋固定正噪声，任意 Borel decoder/Markov kernel 仍有正恢复误差”与 PK 相容：PK 的统计量 \(m_a\) 使用全部微观平面，且随 mesh 改变。

**路线含义：** 不能再单凭隐藏非线性平面预测能量为正就宣布非高斯。PK 已在 Gaussian 假设下构造出相容的实际条件实验极限；这是一个明确条件结论，不是原始目标的反证。

## 7. CC：偶装饰、支持条件与单 current 完整组件

**来源读域：** component-contact current main 489 LF、完整 review 157 LF；review 直接绑定当前 blob。[CC-main] [CC-review]

### 7.1 两种条件分布

研究的是固定可和非负场 \(b\in\ell^1_+\)、有限可容许源 B、正 normalizer 下的物理 current。设 O 为奇边，\(E_{\rm ev}\) 为正偶边，\(F=O\cup E_{\rm ev}\) 为完整正支持。

给定完整 O，正偶装饰是独立参数 \(1-\operatorname{sech}J_e\) 的 Bernoulli 边去掉 O；该表示对正文指定的 O／响应根可测偏置稳定。采用所引 MP 的严格 \(\beta_c<51/200\) 后，路径计数给出统一次临界偶装饰尾及有限期望；在 \(O(N^3)\) 窗内可用 \(O(\log N)\) 的坏路径截止。

给定完整 F 后，偶装饰不再具有前一独立分布。其权重为
\[
 \prod_{e\in\delta}\tanh(J_e/2)\,
 u^{\Theta\triangle\partial\delta},
 \qquad \Theta=\partial F\triangle B.
\]
这是同一外场、**保留非空源 \(\Theta\)** 的半耦合模型。简单路径条件上界可能带 \(1/(u_zu_y)\) 端点代价；小外场下不能删除该代价。正文的单边例子显示，给定边正支持后，该边为偶数的概率可趋一。

### 7.2 接触证书及仍未支付的频率

若一个响应根组件内存在三个奇基数的 \(\Theta\) 组，各组与其余 \(\Theta\) 有足够分离，则除坏偶路径外，真实组件至少含三个 ghost 奇点。这是合法的条件接触证书；**三个分离组几何在真实响应 prior 下的正频率没有证明。**

相反，单 \(\Theta\) 点类的半耦合 susceptibility 上界可控制“三个以上 ghost 奇点”的概率，并在正文明确的 \(T_N^2=o(\chi_N)\) 窗口下使相应项消失。它没有证明所有长支撑、回路或 Eulerian 结构都落在该类。

### 7.3 CC39 的实际范围

对指定临界自由 current、固定可和非负场与有限可容许源，**单 current 的每个完整物理组件几乎处处有限**。证明链明确包含：真空 current 加独立 Bernoulli 边与临界 FK 的耦合；所引临界磁化为零使 FK 簇有限；有限偶源通过有限路径上的计数奇偶切换，支付无界密度的固定边指数一致可积及正 normalizer；可和外场通过可数有限 ghost 计数混合及尾和控制。正文中的响应根混合和奇关联偏置保留几乎处处有限性。

这不覆盖两个 current 的并集、不覆盖不可和的齐次正外场、不提供随 mesh 的统一直径尾，也不支付宏观相遇／接触占据下界。尤其不能用“每条 current 的簇有限”推出“两流并集簇有限”，更不能据此删除本 unit 其他路线上的实际合流估计。

## 8. 其他已读报告中的 frontier：只作导航范围

本节没有对应的本次直接 main＋review 阅读，不能升级为已独立核对的定理。以下每条保留所读报告明确列出的前提。

### 8.1 3.3.7 B12、B13

AP/RO/TS 报告分别把穿孔平面的真实条件协方差、固定正噪声下的任意非线性恢复，以及正边界的 centered Fisher 预算写成具体接口。H2 下，少量孔 \(k=o(a^{-\Delta})\) 稳定；特定小块热浴还有明确的块大小和时间条件。它们未支付连通宏观孔的影响或一般微观平面恢复。

HG 报告给出实际孔影响矩阵与谱半径 \(\rho<1\) 下的总方差控制，可到 H2 下的特定稀疏孔规模，但不等于宏观连通孔已经控制。AF 将三个固定 pin 的非线性预测能量写成四阶累积量平方除以实际分母，并给出分离三点平均能量与带符号四点的条件联系；正能量输入仍未付。TS 的 Fisher 上界为次 \(R^5\) 级，不自动成为 \(\Xi_R/S_R\to0\)，也没有证明预期的三维临界磁化幂律。[u337-b12] [u337-b13]

### 8.2 3.3.8 B13、B14

报告保留原始临界方差尺度 \(A_N^2\asymp N^3\chi_N\)。在 \(h\chi_N\to0\) 的真实 homogeneous cooling 窗口内，原始方差归一化保持且整个场可耦合逼近；固定亚临界 CLT 没有由此自动获得接近临界时所需的联合一致性。

Gaussian 路线的信息长度判据要求协方差收敛与剩余信息长度可积；并不要求将协方差总变差加入条件。报告未证明该实际路径满足这些条件。

NI 在固定正 Gaussian 噪声下将 KL 的大小与正源四阶缺陷的平方相联，若观察实际正坐标则还有下界；源加权真实 EX 损失给出 \(\Delta_N=3L_N+\varepsilon_N\)，从而 KL 与 \(L_N^2\) 的关系仍没有正 \(L_N\) 输入。熵值或能量积分有限不直接给出所需 Cauchy 长度。

SR 的热响应关系、GR 的实际可数单调温度链预算，以及 OE 的 susceptibility 端点逃逸，均保留各自温度／窗口条件。OE 说明特定慢 cooling 窗下的 susceptibility 归一化与临界方差归一化有不同极限行为，没有排除所有其他温度窗口。[u338-b13] [u338-b14]

### 8.3 3.3.9 B14 的非 CC 部分

TA 报告表明线性子格 trace 上的非高斯幅度须由集体条件响应产生；局部条件噪声四阶项较小。线性自旋源的 Lee–Yang 性质不能自动赋给非线性条件均值。

MUI 的两温度磁化比较保留 \(\eta=6\varepsilon m_\beta(h)/h<1\)；相应 magnetization ratio 的严格上界仍未证明。零场线性 susceptibility 不能自动验证该条件。TE 的端点逃逸和特定共同磁性窗口下两温度压力／磁化比趋一，仍未识别共同非高斯幅度。[u339-b14]

### 8.4 3.3.10 B13、B14 的非 LY/HV 部分

GT 报告在 M0 与 MMS 下控制 Ward/SCT Gram 的小谱部分，留下保留谱上带符号伪逆／源 Sobolev 估计 GT27；小谱可删不等于保留谱条件已证。

SP 报告支付真实全查询 EX prior 的四点缺陷接口，PV 报告支付固定有限最近邻参数的二阶响应及真实历史 score，但不能把固定参数估计任意求和到体积量级。RG 报告在其固定有限范围、受控系数和二阶 stencil 条件内排除某类远端 OS 改善项，未改变 GT27，也不覆盖增长范围、发散系数或任意未缩放二阶差分。[u3310-b13] [u3310-b14]

### 8.5 legacy Ising 3：B13–B17 导航

新 status 导航包含经典 \(\Delta=1/2\) Coulomb 幅度 \(A_c\ge0\) 的 Gaussian-or-zero 分支，以及更细的热响应、能量和 fusion 报告。**\(A_c\) 的正负分支未选；条件 \(A_c>0\) 下目标 \(\Delta>1/2\) 不紧的结论，没有成为对原目标的实际反证。**

B17 报告中两种显式 mesoscopic fusion 宽度给出不同二次场极限，正分支上的 Wick 平方结论保留 \(A_c>0\)。全体观测源的有限／缓慢增长 Gaussian experiment 窗口只支付源预测与相应变分问题，不等于完整隐藏偶信息或温度 score 已识别。

缺陷时钟、四电荷 meeting 上界、有限柱体热响应 score 及面积模态预算，仍没有真实 meeting 占据下界或所有模式耗尽。能量方差和微观局部 TV cooling 的改进也没有识别临界能量指数。status 自述本批没有新独立复核，因此本审查只将这些登记为应按直接正文另行判读的导航结果。[u3-status]

## 9. 来源冻结、失败记录与实际执行

四组直接正文和 review 共 **8 个文件、214845 bytes、3696 LF**，均逐段完整语义阅读。精确身份如下：

| ID | 当前 Git blob | LF | 阅读 |
|---|---|---:|---|
| LY | d52eeb0590d7eadca6c9d28e588f1c6ee11d5e0a | 584 | current main 全文 |
| LY_review | 09acccac95c138aa1a1711ad480c4e07e76401fc | 598 | 完整 review 全文 |
| HV | 51bce2bea74aff7f97f0d4ef39ef51636bcf4d54 | 733 | current main 全文 |
| HV_review | 2fcc1b947198bea8b30471a98b8c763f1a782139 | 430 | 完整 review 全文 |
| PK | bd7ecb55c8e1e88e30d93ef7287000d8c5630828 | 605 | current main 全文 |
| PK_review | 4df3db5d1e7ee2f6c1031aeff8b23b70ea9bfb45 | 100 | 完整 review 全文 |
| CC | 346c3ea2404ebf954a6e28aac260766700c41dd2 | 489 | current main 全文 |
| CC_review | 8843993e5d0e4a5e4305b1d14b3bc86c030a7cff | 157 | 完整 review 全文 |

LY/HV review 绑定的数学冻结不是当前状态尾注更新后的 blob。GitHub connector 对 LY-v2、HV 冻结 blob 的两次直接读取返回 404 NOT_FOUND，无正文；失败留账，不解释为数学失败。

随后全文读已发布 scope 107 LF、LY handoff 131 LF、HV handoff 189 LF；对 batch14-source.json 只读顶层键及完整 /reviewed_and_initial_freezes、/resolved_changes 两个结构域。没有把该 JSON 的 642 LF 记成全文语义阅读。按其中明确的逆向行文本数据，逐项检查 expected_original 后，用本审查者编写的文本替换恢复冻结。三份恢复的 bytes/LF/CR/Git blob/SHA-256 **五项全部精确吻合**：

| 冻结 | bytes / LF / CR | Git blob | SHA-256 |
|---|---|---|---|
| HV | 31513 / 719 / 0 | 99b0029106be4eb5947901f1f1bb2f0f85c8b51f | ca652e8bde0df72f7403458ce3c504e7595fde0e0f8de19b44b51c3e04337e27 |
| LY-v1 | 26716 / 555 / 0 | 01a04c341d83dfa1d8ce98e8b84fb78f1316becf | 3060849afa665ff566d590d31aecfb4a5680037045a7b827c307fb7bc43e2353 |
| LY-v2 | 27710 / 575 / 0 | 25483c6fff153f1bc9fcbee25b72687d334b751c | 91810c725867ce5b6c3b1aeed86ff49288b4080c9e9cfed2caeabdf2177f042b |

LY current 从 Section 0 至 EOF 与恢复的 LY-v2 完全一致；HV 从 Section 0 至 Actual source reading 前完全一致，完整逆向编辑仅改变状态及来源记录。没有因此额外宣称三份恢复副本又分别全文读过一次。

29 份成功获取的文件均计算了本地 bytes/LF/CR/Git blob/SHA-256，并与 connector 返回或已登记的 blob 核对一致。26 份当前文件全文读，legacy status 804 LF 分段读，source JSON 为上述结构域读，旧 status 仅 metadata。排除结构域 JSON 和重复恢复副本后的实际语义阅读共 8123 LF。

两次合并展示发生截断，均按受影响范围补读：先前 ENTRY 输出中的 3.3.9 和 3.3.10 前段，及 CC review 与 legacy status 合并输出的边界；精确补读范围见来源账。没有未处理的正文输出截断。

本次执行限于自写的树 metadata 比较、正文文本读取／差异、JSON 解析、精确文本恢复及字节摘要。Python 均用 uv run --no-project python。**没有运行收到的 helper、数学计算、模拟、枚举或形式验证程序；没有修改任何 repo 既有文件、使用 Git CLI、更新 ref 或发送外部消息；未读 AGENTS2。** 新文件仅写在 parent 指定的 scratch frontier 目录。

## 10. 交付文件和继续使用的边界

- 本备忘录：frontier-source-audit-2026-10-12.md。
- 完整来源账：frontier-source-audit-2026-10-12.json。包含每份直接来源的完整路径、固定 ref、五项身份、实际 LF／JSON 结构读域、单位级假设、失败和补读记录、冻结恢复记录。
- 可选 metadata 附件：frontier-leaf-comparison-2026-10-12.json。逐项列出 164 个变化 leaf 的前后 mode/type/SHA；阅读来源账不自动算作已读该附件。
- 冻结恢复结果：reconstructed-freeze-result.json 及三个 reviewed-freeze scratch 副本。

所有路径位于 /workspace/scratch/8e5a123ef71e/resumption-20261012/frontier/。

旧来源核对至此收束，不再扩展读取，也不从以上材料形成本轮新证明。后续若接收作者已冻结的新稿及来源，可另起完整独立复核；届时须把新稿自己的全文读域、实际计算和结论单独登记。

[original-problem]: https://github.com/TheorySwampland/ising-model/blob/daa9de820bce9fc90b2a2e055a5bd7ec77c19199/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/input/problem.md
[LY-main]: https://github.com/TheorySwampland/ising-model/blob/daa9de820bce9fc90b2a2e055a5bd7ec77c19199/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/lee-yang-history-criterion.md
[LY-review]: https://github.com/TheorySwampland/ising-model/blob/daa9de820bce9fc90b2a2e055a5bd7ec77c19199/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/lee-yang-history-criterion-review.md
[HV-main]: https://github.com/TheorySwampland/ising-model/blob/daa9de820bce9fc90b2a2e055a5bd7ec77c19199/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/history-variance-loss.md
[HV-review]: https://github.com/TheorySwampland/ising-model/blob/daa9de820bce9fc90b2a2e055a5bd7ec77c19199/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/history-variance-loss-review.md
[PK-main]: https://github.com/TheorySwampland/ising-model/blob/daa9de820bce9fc90b2a2e055a5bd7ec77c19199/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/positive-kernel.md
[PK-review]: https://github.com/TheorySwampland/ising-model/blob/daa9de820bce9fc90b2a2e055a5bd7ec77c19199/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/review-positive-kernel.md
[CC-main]: https://github.com/TheorySwampland/ising-model/blob/daa9de820bce9fc90b2a2e055a5bd7ec77c19199/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/component-contact.md
[CC-review]: https://github.com/TheorySwampland/ising-model/blob/daa9de820bce9fc90b2a2e055a5bd7ec77c19199/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/component-contact-review.md
[u337-b12]: https://github.com/TheorySwampland/ising-model/blob/daa9de820bce9fc90b2a2e055a5bd7ec77c19199/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/output/batch-012.md
[u337-b13]: https://github.com/TheorySwampland/ising-model/blob/daa9de820bce9fc90b2a2e055a5bd7ec77c19199/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/output/batch-013.md
[u338-b13]: https://github.com/TheorySwampland/ising-model/blob/daa9de820bce9fc90b2a2e055a5bd7ec77c19199/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/output/batch-13.md
[u338-b14]: https://github.com/TheorySwampland/ising-model/blob/daa9de820bce9fc90b2a2e055a5bd7ec77c19199/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/output/batch-14.md
[u339-b14]: https://github.com/TheorySwampland/ising-model/blob/daa9de820bce9fc90b2a2e055a5bd7ec77c19199/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/output/batch-14.md
[u3310-b13]: https://github.com/TheorySwampland/ising-model/blob/daa9de820bce9fc90b2a2e055a5bd7ec77c19199/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/output/batch-13.md
[u3310-b14]: https://github.com/TheorySwampland/ising-model/blob/daa9de820bce9fc90b2a2e055a5bd7ec77c19199/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/output/batch-14.md
[u3-status]: https://github.com/TheorySwampland/ising-model/blob/daa9de820bce9fc90b2a2e055a5bd7ec77c19199/research/critical-3d-ising-conformal-limit-3/output/status.md

