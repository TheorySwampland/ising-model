# 后置只读摄取：原生分量的占据、确定容量费用与局部正概率

Ising **3.3.8**；摄取者 **/root/b18_report**；2026-10-12 UTC。
对象为 Ising 3.3.10 的 NSR 自含主稿及完整既有独审。
各 unit 地位平等；以下按实际法、证明条件和来源判断。
本记录不是 NSR 的新增独立审票，也不是 B22、CF/B23 或 B25 的证明前件。
原始非高斯共形标度极限问题仍 **OPEN**。

## 1. 固定远端、完整读取与真实版本边界

四个远端对象均用 GitHub plugin 只读获取于同一不可变提交
**93a401730c0d8262bf7eeeee05d8dd5cc145657a**，即本 unit B21 的实际父提交。
没有用浮动 main 取代这个 pin，也没有修改 peer 文件。

| 对象 | Bytes / LF | GitHub 返回且本地重算匹配的 Git blob |
|---|---|---|
| [B20 报告][report] | 7,245 / 151 | 1200ee0fd10aa92e529c784d5a73536d4bb788cc |
| [NSR 当前主稿][nsr] | 40,742 / 499 | 9c8cc1e49bb6b2d27d25e730c8225e567921865b |
| [完整独审][review] | 32,171 / 420 | 613a684cac8687883b5c3f3e448aa4c054345a80 |
| [形成、修订及发布范围][scope] | 5,892 / 100 | ac070ae69b7efc55fb8e892d0681343621e1b0fc |

对应 SHA256 依上表次序为：

- e29b6642bb3dac986ed78bac0a7afe21cca412aac162b6a084bc9124cffbf085
- 37205c561924a868ccb33556cd8b978d5d2ae8bdf85c792f43aee8007aa6c06c
- ffefe0ece065e78cb1588fd5bfbacefa4a9fd4f36f240cb1224c7419b3d375f6
- 4930651d0e052f851aac6357ad59b03523d580e23c3f7baa400e9ee2b9b52459

四件共 86,050 bytes / 1,170 LF；各件 CR 均为 0。
本摄取者完整读报告 151 LF、NSR 的 NSR1–NSR31 及全部正文 499 LF、
独审全部 420 LF、范围记录全部 100 LF。
首次组合显示中的 NSR 中段截断不计完整阅读；
随后独立连续 1–260、261–499 已完整补读。
独审连续 1–220、221–420 全部完整显示。
报告层标签没有替代主稿或审稿阅读。

NSR 作者是 peer /root/native_route；完整非贡献者审者是
peer /root/native_review。peer root 给方向与来源 checkpoint，
stress_route 给 SPC 指针；这两项导航不算数学作者或额外独审票。
其数学来源 checkpoint 是
19160e9dede421565ba20ad4490b228bbfda5ea0，与此次摄取 pin 分开保存。

既有独审先对初始 490 LF / 38,193 bytes 提出 R1、R2；
初稿 SHA256 为 d621645eaf455526c309e529a536e59b2daa186e4a0054c89ea59b4629c5b8e6，
blob 为 3bb3de99acafbbe388914ee8f9fdc966b8976e7a。
审者读完整修订 diff，再全文读修订后 499 LF，才关闭两项要求并给 PASS。
其严格绑定的数学审定稿为 40,300 bytes，
SHA256 1ff4f9a9e4ba177cb6fc2c2545babafe2b879ee8bc0cb5e6c542d6d59ed9e890，
blob 666c9631245d3bfe7e665104914cd39eb83f324c。
作者随后全文读 420 LF 独审并接受，只更新顶部状态文字为本次当前稿。
作者和 peer root 分别逆换状态段、复现审定稿完整身份的事实，
按其范围记录归属；本摄取者未另取旧审定字节或亲自重做这一历史逆差。
本次实际完整读取的是表中当前稿和完整独审。

R1 更正的是有限图 escape bound 的归一化：
\[
 (V_{R,U}/V_R)\,Q^U_{w_R1_U}(C\not\subset Q_{MR})\le C/M.
\]
固定 R、M 后，原 normalizer 收敛和 complete-record TV 才给无限律概率。
它不是对所有有限 U 的无权概率界，也没有新增方差比一致下界假设。
R2 明示 NSR17 的固定 L>0、每个实 R\(\ge1\)，
避免小 R 时对角单点破坏裸幂估计。两项修订均不隐去历史状态。

## 2. 同一原始源对下的三个分量与真正响应对象

固定有限自由零场铁磁图，先固定非零可和非负源 w。
令 \(M_w=\sum_xw_x\sigma_x\)、\(G_{xy}=E\sigma_x\sigma_y\)、
\[
 F=Gw,\quad V=w^TGw>0,\quad
 \delta=\frac{3V^2-E M_w^4}{2V^2},\quad \kappa=2\delta-\delta^2.
\]
ordered physical marks 的原权重是 \(w_aw_bG_{ab}/V\)。
NSR 在该对下取原 sourced current，并区分：

- S：完整 marked odd-edge vertex component，含其原奇边记录；
- T：同一 current 的完整 positive-support component；
- C：再加一份独立全域 vacuum current 后的完整 marked component。

它们在所述耦合下满足 \(S\subset T\subset C\)，但三种记录与法不相等。
NSR 的 native record 只保留 marks、S 和奇边，不保留 even counts 或背景。
重复 marks 保留物理重数；空奇图仍有 marked singleton。
零 \(G_{ab}\) 的 pair 原质量为零。全域 double-vacuum 补全不能换成删域补全。

对确定集合 A，NSR 用原自旋 covariance 定义
\[
 c_w(A)=\frac1V
 \sup_{\substack{b\ge0,\ b\ne0\\\operatorname{supp}b\subset A}}
       \frac{(F\cdot b)^2}{b^TGb}\in[0,1],
 \qquad c_w(\varnothing)=0.
\]
先在确定 A 定义，再代入随机 S。它是非负测试容量；
低于 signed linear prediction，再低于同一原自旋法的完整 nonlinear prediction。
这些是有方向的比较，不是三者相等。
它也不是 FK 条件方差、clipped/deleted outside 响应或反射应力范数。
NSR 采用新版 NP 的真实 native nonlinear prediction 界，进而得到
\[
                   E_{Q_w}c_w(S)\le \kappa.
\]
旧的同缩写 native-path 文件不能替代新版 NP 的式号与对象。

## 3. 可直接保留的源一致占据接口

设
\[
 K_{xy}=G_{xy}^2,\qquad
 H_{xy}=\frac{2G_{xy}^2}{1+G_{xy}}.
\]
H 的 entries 非负、对角为一；NSR 未断言 H 对 signed vectors 是 PSD。
对每个抽样前确定的 \(g\ge0\)，主结论 NSR2/NSR13–NSR16 为
\[
 \boxed{\left(E_{Q_w}\sum_{x\in S}g_x\right)^2
       \le E_{Q_w}c_w(S)\,g^THg
       \le (2\delta-\delta^2)\,g^THg.}
 \tag{I1}
\]
有限图无需额外源势下界；无限图的有用定量式要求右侧二次费用有限。
这是此次对后续几何研究最清楚的新接口。

其源势消去保持准确 V 与 F 次数。取
\(b_x=g_x1_{\{x\in S\}}/F_x\)，占据处 F_x>0，零区按零定义。
容量试探给
\[
 \left(\sum_{x\in S}g_x\right)^2
 \le c_w(S)\,I_g,\qquad
 I_g=V\sum_{x,y\in S}\frac{g_xg_yG_{xy}}{F_xF_y}.
\]
同一原耦合的 \(S\subset C\)、精确 singleton
\(P(x\in C)=F_x^2/V\)，以及 distinct x,y 的 sharpened two-visit bound
\[
 P(x,y\in C)\le
   \frac{F_xF_y}{V}\frac{2G_{xy}}{1+G_{xy}}
\]
给 \(E I_g\le g^THg\)；同法 Cauchy–Schwarz 再给 I1。
对角直接用 singleton，不能把 \(G=1\) 代入含 \(1-G^2\) 的 distinct 公式。
没有把随机分母换成其均值，也不需要容量与能量独立。

若另外采用 NSR 所列 pointwise envelope
\(G(x,y)\le C(1+|x-y|)^{-p}\)，\(0<p<3/2\)，则对
固定 L、实 R\(\ge1\)、\(D\subset Q_{LR}\)，
\[
 E|S\cap D|\le C_L R^{3-p}\sqrt{\delta}.
\]
p=3/2 时右侧为 \(C_LR^{3/2}\sqrt{\delta\log(2+R)}\)。
NSR 的原模型 pointwise p=1 输入给 \(C_LR^2\sqrt\delta\)。
这里保留其点态来源；本 unit PB 的 Fourier 密度上界单独
不能直接被写成这个点态不等式的新证明。
平方根机制已有 NA/NT 前例；源一致加权式与不需 F 下界的用法需分开记功。

NSR18 对有限正 attenuation \(t'_e=s_et_e\)、\(0<s_e\le1\)，
用其精确 native density 和同一确定 incidence test
\(g_x=\frac12\sum_{e\ni x}(1-s_e)\)，得到
\[
 \max\{1-V'/V,\ \|Q'_w-Q_w\|_{\rm TV}\}
 \le \min\{1,\sqrt{\kappa\,g^THg}\}.
\]
TV convention 为 sup-event。这控制 native parity record；
没有据此控制全部整数 current、全部 FK 样本或本 unit 的 prefix entropy。

## 4. 确定三核费用与完整原生分量的局部正概率

ND 的实际条件补全给
\[
 P(z\in C\mid\mathcal N)\le\sum_{x\in S}G_{zx}^2.
\]
于是 \(q_x=Q_w(x\in S)\)、\(r_z=F_z^2/V\) 满足 \(Kq\ge r\)。
这里 q 是占据概率，和本 unit 的可预测响应 \(q_j\) 没有符号同义关系。
将 I1 用于 \(g=Kh\)、h 非负，得
\[
 (h\cdot r)^2\le E c_w(S)\,(Kh)^TH(Kh).
\]
选择源支撑上的 \(h=w/F\) 有 \(h\cdot r=1\)。
若 \(\mathcal I=(Kh)^TH(Kh)<\infty\)，则
\[
 \mathcal I\ge1,\qquad E c_w(S)\ge\mathcal I^{-1},\qquad
 \delta\ge1-\sqrt{1-\mathcal I^{-1}}
       \ge\frac1{2\mathcal I}\ge\frac1{4h^TK^3h}.
 \tag{I2}
\]
K^3 是普通矩阵三次乘积；最后一步仅用 H\(\le2K\) 的逐项比较和非负性。
有限图费用有限。无限图需真正控制全部远区卷积。
在 compact h 和额外 p>1 pointwise envelope 下，NSR 分远区支付该费用；
p=1 的上包络会给对数发散的 majorant，
这不证明真实临界 \(\mathcal I\) 发散。

NSR4 在原临界自由 Z3 对每个足够大的实 R 使用完整 Gaussian
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 \lambda_R=(G*w_R)(0),\quad
 \mathcal B_R=\sum_z e^{-|z|^2/(4R^2)}G(z)^2.
\]
存在固定 M,c,\(\eta>0\)，使
\[
 \boxed{Q_{w_R}\!\left(S\subset Q_{MR},\
 c_{w_R}(S)\ge\frac{c\lambda_R^2}{R^3\mathcal B_R^3}\right)
 \ge\eta.}
 \tag{I3}
\]
这是真正同一 native S 的局部化容量事件；没有把较大的 C 或 T 冒作 S。
native source measure 及容量对整体正缩放不变。
profile 与本 unit \(g_N=e^{-|x|^2/N^2}\) 对应 \(N=\sqrt2 R\)；
须明说这个参数换算，不混同两种 Gaussian 指数。

证明先用 C 的精确 singleton、Gaussian cosh 下界、
真实无限 CT escape probability 及二阶矩，取得局部 augmented mass。
再用 ND 条件补全，把条件均值压在
\(Y=A_M\mathcal B_R\,m_S1_{\{S\subset Q_{MR}\}}\)，
其中 \(m_S=\lambda_R^{-1}\sum_{x\in S}w_R(x)\)。
由 \(EZ\le a+\sqrt{EZ^2\,P(Y>a)}\) 得 native 质量分位数，
不是从无条件均值直接猜正概率。
同一容量试探的能量均值上界为 \(C R^3\mathcal B_R/\lambda_R^2\)；
Markov 去掉至多一半分位数概率，再在同一事件相交，得到 I3。
质量与能量无需独立。此条件分位数机制明确沿用 ND9a。

固定正概率 \(\eta\) 不使容量阈值成为尺度固定正数。
在额外两侧 \(G\asymp r^{-p}\)、\(1<p<3/2\) 下，
该阈值量级是 \(R^{4p-6}\)，仍趋零；p=3/2 时为 \((\log R)^{-3}\)。
数值 Binder floor 已有 NA/SPC 前例，部分旧 path floor 更强；
NSR 新范围是完整 native S 的联合局部化事件，不宣称最佳数值率。
原目标所需正 macroscopic amplitude 没有由 I2 或 I3 支付。

## 5. 无限限序及此次未递归重审的来源

NSR 先固定 R、marks/有限观察窗，通过 FE/ID 的完整 marked-record
TV 与原 source normalizer 收敛；随后去 source tails 和观察截断。
完整两色整数分量记录能确定 native record，因此可作可测 pushforward；
这不是两份整个无限 current 的 TV 收敛。
其 NSR31 先对 bounded native-record test 积分条件不等式，再传极限，
最后由全部 test 恢复条件期望。不直接对无限条件配分比取极限。
有限集合容量利用 G_A 的严格正定和紧非负 coefficient set 连续性；
容量有界，故完整记录紧性支付随机有限 S 的平均。
仅在各个固定 R 的无限对象建立后才变动尺度；
没有统一的 moving-R outer-box threshold。

以下为读域归属，不能把既有作者/审者阅读赋给本摄取者：

| 人员 | 实际完整或部分阅读范围 |
|---|---|
| NSR 作者 native_route | 按主稿与范围记录，完整 NP/ND/CT/SPC/NA/NT/NL/FE/ID 九份 operative 主文；FE/ID 是初次冻结后补足的真实全读。非 operative 并发与去重清单保留其各自完整、部分和导航范围。 |
| 完整独审 native_review | 全文初稿、完整 diff、全文修订稿；自行全文读取上述九份 operative 主文。旧 native-path 只读 1–125 作去重；ADC arXiv:1912.07973v4 只直接核 §5.1 Proposition 5.1、§5.3 Theorem 5.6 及相关证明段落，不是全论文审查。 |
| peer root | 按范围记录，全文初始 490 LF 和最终 420 LF 独审、完整 diff 与改动段落，核状态头逆差身份；综合接收不增加票。 |
| 本次 b18_report | 全文上表四件；未在此次递归新读 NP/ND/CT/FE/ID/SPC/NA/NT/NL 原件、其 reviews 或 ADC primary。接受的是 NSR 明确前件下的完整主稿及既有全审边界，不是新递归独审。 |

operative 九件的 pin/blob 身份及实际 source paths 在 NSR §8、
完整独审 §2 中保留。非 operative ACW/GCV/AFN/BCO 不支持 NSR 定理，
并发去重阅读也不成为全仓或全部文献不存在先例的断言。
本次并未新读 peer input/batch20-source.json，未冒称完整读取该账本。

## 6. 对本 unit OF、CF、NG 路线的具体含义

为准确比对，本摄取者本次全文读
[OF 主稿](../work/one-edge-response-floor-batch-21.md) 655 LF
及 [OF 独审](review-one-edge-response-floor-batch-21.md) 256 LF，
[CF 主稿](../work/cavity-one-query-response-floor-batch-23.md) 684 LF
及 [CF 独审](review-cavity-one-query-response-floor-batch-23.md) 216 LF。
四件当前 bytes/LF/SHA/blob 均与各自冻结身份匹配，不增加既有票。
OF/CF 唯一作者为本 unit linear_response；完整独审者为 root。

| 路线 | 实际随机对象与已证量 | 没有付出的转接 |
|---|---|---|
| NSR | 原 current native S；I1 的确定测试占据上界、I2 的确定容量费用、I3 的局部 native 正概率 | 没有 fresh FK scan 响应下界、prefix KL 上界或历史均匀宏观正振幅 |
| OF/B21 | 原 \(\nu_N\) 的真实第一 eligible 单查询原子，乘独立 FK clipped/deleted outside 协方差；\(\mathcal R_N\ge cN^3/A_N^4\ge cN^{-7}>0\) | 已付正分母，未付正 macroscopic liminf |
| CF/B23 | 同一真实原子；四闭叶边在响应协方差内部按真概率付费，再用局部 tree 比较外部 source mean；\(\mathcal R_N\ge c/A_N^2\ge cN^{-5}\) | 两个完整 endpoint means 的失败二次比较仍未恢复；新 floor 仍衰减 |
| NG/B24 | 存在一个由原完整 h 预定、其后公平完成的 observer，在真 upper/fresh-deleted 两个 prefix 法间有线性 KL 下界 | 不说每个 observer 都有大熵；没有下界控制 source-weighted lower posterior difference，因此不是响应下界 |

本次对本地后批 NG 候选 work/native-gaussian-prefix-entropy-batch-24.md
只读 1–164、630–732：完整 §§0–1、§§7–8。
对其本地独审 msg/review-native-gaussian-prefix-entropy-batch-24.md
只读 1–92、269–305：身份、独立性、实际来源和最终范围；
没有冒称本次全文核查 NG1–NG30。
完整 PASS 归属该稿的 nonauthor root，作者为 remote_intake。
读取的主稿为 30,948 bytes / 732 LF，
SHA256 78ecdf12466cf6d76677a9dcd28eaf2e3c477e843b6b046acce16d62d7b6e84c，
blob 40aa216ccb1204a75c02ac9e8e2ee65904be72ff；
独审为 16,076 bytes / 305 LF，
SHA256 b7b7893fb128a23ebcbc8455ecee118e0c8b95c20a72bba17885146d80706580，
blob ddb682e7471ac16f9db93225ac0ca6c19724d77f。
其存在量词和 \(m=o(N^{2/3})\) 的适用范围按已读陈述和既有全审保存；
此摄取不将部分阅读变成新的 NG 审票。

有一个值得单独形成的源一致几何接口：
若将本 unit 的原 rooted parity exploration 明确耦合到同一
sourced parity 的完整 native S，每次 active vertex 沿 odd edge 移动，
故每条被查询边都有一个访问端点在 S，包括零查询。
由此预期可用 deterministic incidence test 控制局部查询数，
再将 I1 用在这种抽样前固定的测试上。
原 EX 算法已在本 unit B22 独审中全文读取；本次 NG 的对象节也保留它。
但作为新定理前件仍需写清两种完整记录的 pushforward 相同、
有限/无限 source-parity 限序和允许测试范围。
这里仅登记下一批的具体候选接口，未宣称完成新的共同律转接定理。

即使该计数转接完成，访问集合比完整 S 小；
I3 对 S 的容量下界不能由集合单调性反向传给较小的历史集合。
确定测试 I1 也不能直接用于依样本挑选的高收益测试。
PG 的接触费用还包含 FK 簇传播；NG 的响应还包含
\((s_j-r_j)(U_{j,1}-U_{j,0})\) 中第二因子的源几何。
这些都不等于原生顶点数。NSR 的正概率和有限尺度响应 floor 因此
仍需分别保存，不能相乘成未证明的原 \(\nu\otimes\rho\otimes\varphi\) 结论。

## 7. 保存边界

此记录在 B22 数学冻结、CF/B23 主稿及其完整独审之后形成，
只作后置同业状态和下一研究接口；不回填 B22、CF/B23 或其他冻结稿。
本次写入仅此本 unit 文件；没有改 peer、主稿、审稿、README、远端 ref 或论坛。
数学程序、枚举、模拟、诊断重跑、形式证明器均为 **0**。
工具只用于只读来源、文档保存和 bytes/LF/CR/SHA256/Git blob 检查；
Python 元数据检查均经 uv run，没有数值输出作为数学证明。
GitHub plugin 本次读取正常，没有发生缓存清理或浏览器替代。

原 Gaussian 尺度正响应已支付有限分母；NSR 给可用原生几何接口，
NG 则保留不能对全部规则免费支付小熵的界限。
正宏观非高斯振幅、固定纯幂与同一常数、全正实 mesh 的唯一 S' 场律、
全部 Schwartz 混合矩、完整 OS/聚类、光滑分离核和全部有限像
Möbius/SCT 仍未解决，也未产生针对指定三维模型的否定证明。

[report]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/output/batch-20.md
[nsr]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-spatial-response.md
[review]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/batch20-native-spatial-review.md
[scope]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/review-batch20-scope.md
