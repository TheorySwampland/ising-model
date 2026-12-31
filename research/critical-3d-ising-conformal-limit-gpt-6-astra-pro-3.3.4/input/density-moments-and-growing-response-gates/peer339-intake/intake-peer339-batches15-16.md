# Ising 3.3.9 batch 15/16：后置只读来源接入

**接入者：/root/frontier_review；所属 unit：Ising 3.3.4。** 固定仓库 TheorySwampland/ising-model，main 截面 **2b3be30e2139654fd5ad7ad4953d7534b76b66e0**。这是在本人 PRT-v1 完整独审交付之后开始的独立 source-only 阶段；没有形成本 unit 新候选，没有产生新的定理审票或祖先审票。首次接触前实际时钟为 **2026-10-12 07:00:09 UTC**。

## 1. 对当前路线的结论

本次接入确认一个直接针对原无限临界模型的空间截取进展，以及一个严格有限图的首零进展：

- **CTR：** 原磁响应根 Palm current 的完整鬼点 occurrence 重心，在给定相对 occurrence 几何和完整有根物理 current 后，具有精确格点 coset Gaussian 律。由此可在固定宏观球内保留实际接触概率的固定比例。它支付共同平移坐标，仍没有给实际接触正幅度或内部相对几何。
- **GZ＋CU：** GZ 把有限连通铁磁图的首零协方差锥残差精确展开为一组 amputated cumulant 向量的正标量组合。CU 用全区间整数证书支付自由八顶点均匀 cube 所需的四、六、八阶向量符号，从而覆盖该固定图的全部非负非零源、全部有限共同耦合 \(J>0\)。一般图向量符号、增长图统一性和无限临界态的相应结论仍未支付。
- **PR：** 3.3.9 正式接入 3.3.2 已有的同尺度正 Schwartz 探针四阶亏损比较，并与 CTR/OIA 接合。这是有用的采用接口；旧比较的归属保持在原来源，正概率前提仍需另证。

这些结果都没有直接支付本 unit 原双 pair 实验下的实际 \(\kappa_f\)、宏观响应正下界或 native variance 比较。两条实验共享原零场自旋态的来源，但概率律、根权、current 数量和归一化不同；接入记录不把它们相互替换。本文的“确认”指下述实际阅读和书面范围核对；尤其 CU 的整数全行验算仍属于其已有作者及指定审者记录，本人未复算。

## 2. 原始目标没有变化

本次完整读到的同行 [原题](https://github.com/TheorySwampland/ising-model/blob/2b3be30e2139654fd5ad7ad4953d7534b76b66e0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/input/problem.md) 指定临界最近邻单位耦合、零场、自由盒极限态 \(\mu_{\beta_c}^{\mathrm f}\)，要求存在固定 \(\Delta_\sigma\in(1/2,1)\)、\(c>0\)，使
\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_x f(ax)
\]
沿全部正实网格 \(a\downarrow0\)、不抽子列，在 \(\mathcal S'(\mathbb R^3)\) 收敛到唯一随机场；同时有每阶、每组实 Schwartz 测试的混合矩收敛、同一目标场的完整 scalar OS 条件与聚类、至少一个非高斯 smear、分离点光滑核、精确规范化的二点幂律及全部合法有限像 Möbius 协变，包含特殊共形变换。

固定源实际方差规范化、有条件正幅度转换、有限自由 cube 的正性或 defect-normalized 第四核，都没有代替这项合取命题。两份批次报告及当前 README 均明确标为 **OPEN，未被否定**。已经支付的条件性矩传递等旧接口不因原题尚未闭合而被重新算作新的独立缺口。

## 3. 本人实际读取边界

本次从固定提交通过 GitHub connector 取得 **25 个完整字节对象**并逐件核对 Bytes、LF、CR、Git blob、SHA256。语义读取为 **23 件全文，共 4544 LF**；另有 README 的 LF1–54 和全部标题定位，以及证书的 LF1–75、LF15570–15619。这两件均未记为全文。

| 对象组 | 本人实际完整阅读 |
|---|---|
| 新批报告 | batch-15：110 LF；batch-16：96 LF |
| CTR | main：179 LF；完整指定 review：110 LF |
| GZ/CU | GZ main：100 LF；CU main：231 LF；共同完整 review：200 LF |
| 新批来源账 | source-15：130 LF；source-16：117 LF |
| PR 与原题 | PR main：127 LF；完整 review：27 LF；problem：18 LF |
| 原律直接依赖 | OSR：417 LF＋review 391 LF；CC：489 LF＋review 157 LF |
| 接触／探针依赖 | OIA：366 LF＋review 204 LF；SD：294 LF＋review 108 LF |
| 首零直接依赖 | base first-zero-covariance-cone：281 LF；local-lee-yang-response：218 LF；cube-zero-response：174 LF |

同行文件中的祖先阅读列表、程序运行或其他 review 不转移为本人阅读。本次没有递归打开所有 ADCS、Lupu–Werner、Ott、DSS、Newman、Lee–Yang 等原始论文；它们保持所读直接证明明确引用的旧合同身份。SD 的后续全阶与第四核部分虽然全文读到，本接入实际采用的探针转换范围是 SD1–SD8，不将后面的 conditional extraction 改写为原题解答。

base 三篇正文记载了此前完整书面审查，但本次未取得那些独立审稿的单独正文。寻找 base msg 目录的一次只读请求返回 404；这不是“全部独立审稿不存在”的证据。GZ/CU 的新共同指定 review 已完整读取。完整来源账逐个列出以上界线，不能将这一表或本接入的阅读继承为 root 的直接来源阅读。

## 4. CTR 的实际概率空间与分母

[CTR 正文](https://github.com/TheorySwampland/ising-model/blob/2b3be30e2139654fd5ad7ad4953d7534b76b66e0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/current-center.md) 先固定每个实 \(N\ge1\)、\(u>0\)，使用完整 Gaussian \(w_N(x)=e^{-|x|^2/(2N^2)}\)、原态方差 \(V_N=E M_N^2\)、实际 exponent field \(b_x=u w_N(x)/\sqrt{V_N}\)。其归一化为
\[
L_N(u)=Ee^{uM_N/\sqrt{V_N}},\qquad
P_N(u)=\log L_N(u),\qquad
M_1=uP_N'(u)=\sum_x b_xm_b(x)>0.
\]

CTR2 保留全部鬼点出现次数 \(J\) 及其均匀排序的 tuple \(X_1,\ldots,X_J\)。相同站点的重复 occurrence 不删掉；只有形成物理源集合 \(S(X)\) 时按奇偶抵消。每个 tuple 的核是实际零场有限偶源的完整物理 current \(\mathbb P_0^{S(X)}\)，权重包含 \(G(S(X))\)、\(1/J!\) 和 \(L_N\)。

以真实总次数 \(J\) 作大小偏置、均匀标记并删除一次 occurrence，给出
\[
\mathsf Q^{\rm resp}_{N,u}(d\omega,r)
=\frac{b_rm_b(r)}{M_1}\,\mathbb R_b^{\{r\}}(d\omega).
\]
这与完整读取的 OSR11–OSR19、CC38 及 OIA2 一致：根有真实磁化权，条件 current 有真实一源归一化；没有丢掉 \(m_b(r)\) 或 \(L_N\)，也不是“先条件 ghost 非空再均匀选根”。

该增广的重心重新计入被删除的 occurrence，总计 \(J\) 个，残余记录有 \(J-1\) 个。把它换成残余重心会改变命题。物理组件始终保留所有正 current 边，包括正偶数边。

## 5. CTR 真正支付了哪一种空间尾

令 \(r=X_1\)、\(R_i=X_i-r\)、\(\bar R=J^{-1}\sum_iR_i\)、\(C=r+\bar R\)，并条件于
\[
\mathcal S=\sigma\!\left(J,(R_i),\tau_{-r}\omega\right).
\]
这里保留完整有根 current，可涉及任意远边；只忘掉共同整数平移。形状事件不能额外依赖一个固定绝对窗口或绝对位置上的 Gaussian 权值。

固定源 current 的平移协变性及完整 Gaussian 乘积的平方配方，给 CTR8 的精确条件律
\[
\widehat{\mathsf Q}_{N,u}(C=z+\bar R\mid\mathcal S)
=\frac{e^{-J|z+\bar R|^2/(2N^2)}}{\sum_{y\in\mathbb Z^3}e^{-J|y+\bar R|^2/(2N^2)}}.
\]
coset 可依赖形状；这不是连续 Gaussian，也不要求 coset 独立。

CTR9–CTR12 先在同一 coset 上把任意 \(J\ge j_0\) 与固定 \(j_0\in\{2,4\}\) 比较，再用 Gaussian Fourier 系数控制 theta 比。这样得到统一小于 3 的指数矩界，即使 \(J\gg N^2\) 仍成立。它没有将一个连续方差 \(N^2/J\) 尾直接套到可能非常窄的格点分布。

对任意 \(\mathcal S\)-可测的 \(H\subseteq\{J\ge j_0\}\)，CTR13 得
\[
\widehat{\mathsf Q}(H,|C|>RN)
\le3e^{-j_0R^2/4}\widehat{\mathsf Q}(H).
\]
实际根组件含至少三个 residual ghost 奇点的 \(H_{\rm con}\) 必有 \(J\ge4\)，故
\[
(1-3e^{-R^2})_+q_N(u)\le q_{N,R}(u)\le q_N(u).
\]
这是对原接触概率的相对损失，不除以 \(q_N\)，因此零概率与稀有事件也覆盖。固定 \(R>\sqrt{\log3}\) 时，两者正下极限等价；常数与 \(u\) 无关，故也可按任意非负确定场权、特别是 \(du/u\) 积分。

这个界不控制 \(\max_i|X_i-C|\)、根与重心距离、三个接触点的位置、完整组件直径或其宏观体积。它也不制造 \(q_N\) 的正下限。共同平移和内部相对几何是此处两项不同的待估量。

## 6. 无限 current 的付款来自什么旧输入

完整读取 [OSR](https://github.com/TheorySwampland/ising-model/blob/2b3be30e2139654fd5ad7ad4953d7534b76b66e0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/odd-source-response.md) 及其完整 review 后，可以明确其固定 \(\ell^1\) field 构造顺序：先完成每个固定 \(N,u\) 的有限边生成函数、正一源分母、可和 ghost 尾和真实根混合，再使用最终律上的逐点参数不等式。没有从有限边收敛推出全部无限边 TV 收敛。旧 OSR 的完整 current TV 比较只连接实际响应 Palm 与真实 odd-incidence Palm，不能拿来比较本 unit 的双 pair 实验。

完整读取 [CC](https://github.com/TheorySwampland/ising-model/blob/2b3be30e2139654fd5ad7ad4953d7534b76b66e0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/component-contact.md) 及其完整 review 后，CTR 所需 CC35–CC39 的范围也可确定。真空 current 加独立 Bernoulli 给 free FK；已采用的临界 \(m^+(\beta_c)=0\) 合同使该 FK 无无限组件。有限偶源由有限边奇偶 involution 和其已支付一致可积的权重改变取得；固定可和外场再是有限 ghost 记录的正可数混合。由此，每一条实际物理 current 的每个完整组件有限。

因此一源根组件上的 residual 奇点数为正奇数，CTR 的“至少三”可与 OIA 的“至少二”事件相认。该 finite-component 合同不适用于两条独立 current 的并集，也不适用于整格上的非零均匀场。各条 current 单独有限并不能使并集组件自动有限。

CC 的另一条实际条件附着机制要求完整支持的 root-adjusted 奇度集具有三个彼此分开的奇数组。即使正偶数装饰已有微观尾，实际支持律出现该几何的频率仍未支付。长路径、许多局部成对缺陷或 singleton-adjusted-source 组件都不能代替这个频率；CTR 没有改变这一限制。

## 7. OIA 与 PR 的方向和实际正探针范围

完整读取的 [OIA](https://github.com/TheorySwampland/ising-model/blob/2b3be30e2139654fd5ad7ad4953d7534b76b66e0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/odd-incidence-aggregation-and-radial-response.md) 使用同一原 Gaussian 源，\(\delta_N=(3-EY_N^4)/2\)。其源切换保留两个 even-ghost 因子，并用
\[
\frac{b}{\tanh b}\operatorname{sech}^2 b=\frac{2b}{\sinh(2b)}\le1
\]
支付切换权。实际结论是
\[
q_N(u)\le \frac{D_{g,N}u^2}{3}\left(1+\frac{D_{g,N}u^2}{6}\right),
\qquad
\int_0^Uq_N(u)\frac{du}{u}\le\log(1+D_{g,N}U^2/6),
\]
其中 \(D_{g,N}=2\delta_N\)。从零开始的积分与其有限性已由原有响应界支付，没有去掉小场区间。OIA 先用阈值二的有限路径见证作单向无限体积极限；CC 的后来有限组件输入才允许阈值三的额外识别，不能回写成 OIA 当时已经证明全组件有限。

[PR](https://github.com/TheorySwampland/ising-model/blob/2b3be30e2139654fd5ad7ad4953d7534b76b66e0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/msg/probe-adoption-15.md) 所用 SD6–SD8 已由本人完整读取的 SD main/review 支持：每个固定非零非负实 Schwartz \(f\)，在同一充分大实 \(N\) 上，使用各自实际方差，有 \(a_fD_{g,N}\le D_{f,N}\le A_fD_{g,N}\)。正向 Gaussian 平移包络与反向正平台小 cube 平移包络不同；PR 既有审稿要求的来源叙述修正已关闭，并且 PR 当前 canonical SHA 与受审 SHA 精确相同。

于是 PR8/PR10 的实际推论为
\[
D_{f,N}\ge\frac{3a_f}{u^2}\left(\sqrt{1+2q_{N,R}(u)}-1\right),\qquad
D_{f,N}\ge\frac{6a_f}{U^2}\left(e^{\int_0^Uq_{N,R}(u)\,du/u}-1\right).
\]
这些是给定真实接触输入后的正幅度转换。正 \(D\) 不会从同一单向不等式反推正 \(q\)。常数可依赖固定正探针；没有对退化探针族一致、对 signed 标准化亏损比较或对不同 current 律的替换。

PR4–PR6 另以正源 Lee–Yang 零谱把 \(D_{f,N}\) 与固定真实磁场响应损失 \(\rho_{f,N}(v)=1-p'_{f,N}(v)/v\) 作显式双侧比较。这仍没有给 \(\rho\) 正下极限，也没有支付 MUI 的实际磁性上裕度。

## 8. GZ：通用恒等式与仍未支付的符号

[GZ](https://github.com/TheorySwampland/ising-model/blob/2b3be30e2139654fd5ad7ad4953d7534b76b66e0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/first-zero-general-expansion.md) 的图是有限连通、零场、free pair-Ising 铁磁图，各边有限正耦合；使用整个图的 \(G\) 和 \(Q=G^{-1}\)。有限正耦合给全自旋支持，故 \(G\) 正定。这里的 \(Q\) 是协方差逆矩阵，不能与 CTR 的概率 \(\mathsf Q\) 混淆。

对至少两点的非负 source 首零，已完整读到的 base local Lee–Yang 证明给所有 site derivative 同号非零、首零简单、严格删源比较，进而 \(0<\theta_i<\pi/2\)。删掉测试源只是把相应 \(\theta_i\) 置零；图、边、自旋律和协方差都未删除或条件化。

按包含 distinguished free occurrence 的唯一 cumulant 分拆块整理，GZ6 是
\[
Qb-\operatorname{diag}(\sin^2\theta)b
=C\!\!\sum_{\substack{B\subseteq S\\ |B|\ge3\ {\rm odd}}}
(-1)^{(|B|-1)/2}
QU_{|B|+1}(\cdot,B)t_BP_{S\setminus B}(t).
\]
自由指标即使与 source 站点重合，仍是两个位置标签；无遗漏组合系数。\(QG=I\) 消去 singleton block，首零方程恰给对角项。一源 \(C=0\) 情况单独处理；离开零点有额外的 \(F(\theta)(\sin\theta_i\cos\theta_i)_i\)。

第一正零点与严格删源比较给每个标量 \(Ct_BP_{S\setminus B}>0\)。一般图各向量 \((-1)^{m-1}QU_{2m}\) 的逐坐标非负性仍是额外条件，不能由标量 cumulant 交替、\(G\) 正定或 \(Q\) 的某种未经证明的符号推出。某个张量符号失败只会阻断这个逐项充分条件，未必否定总和的首零锥。

## 9. CU：自由八点 cube 的实际增量与证据类型

[CU](https://github.com/TheorySwampland/ising-model/blob/2b3be30e2139654fd5ad7ad4953d7534b76b66e0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/cube-all-source-cone.md) 用自由最近邻 \(\{0,1\}^3\) 的 8 点、12 边、共同有限 \(J>0\)。此图只需三族：\(-QU_4\) 的 448 个坐标、\(QU_6\) 的 448 个坐标、\(-QU_8\) 的 64 个坐标。四阶张量结果保留 base 来源；新增六、八阶及 GZ 归约取消旧 cube“至多三源”的限制。

书面正文给出原始矩多项式、Walsh 逆、含 distinguished position 的 cumulant 递归、正分母 \(E(q)Z(q)^{m-1}\) 和区间变换，\(q=e^{-2J}\in(0,1)\)。\(E\) 是四个不同 raw 特征值的乘积作为公共分母，不是按谱重数构成的 determinant。有限全支持证明其正性；重复 occurrence 仅在矩乘积里抵消，在 cumulant 分拆中继续区分。

以 \(q=s/(1+s)\) 变换后各整数系数非负且非全零，是整个开区间的充分正性证书。正文及其完整指定审稿记载 35 个不同分子、共 960 个坐标均通过；相同分子仅作存储去重。结合 GZ，得到全部非负非零 cube source 的
\[
Qb\ge\operatorname{diag}(\sin^2\theta)b\ge0.
\]
至少三点正 source 时残差每个坐标严格正；一、二源为等式。没有 source 比例限制，亦无温度数值网格限制；端点 \(J=0,\infty\) 不在声明内。

**本人的证书阅读界线：** 全件 certificate 的 238493 B、15619 LF、CR0、blob a7c2b84424bd8d64616b1725bfac9ea4cd7a78da、SHA256 ff4dcd5863c9b3a496ea89cd4065a3b331abf73cc1adef7ee4534a5d33c8be53 与 source-16 和完整 review 精确相符。但本人只实际显示并读了 LF1–75 和 LF15570–15619，未人工逐行读全部系数/坐标，未用程序重建或复算任何多项式、符号、组合覆盖。文件的 PASS 字段不是本人独立验算。

共同 review 明确记录其指定审者完整读程序后仅重跑全区间证书一次，结果逐字节一致；其早期大 JSON 显示截断也明确保留。这些是既有来源的验证记录，不是本人运行或新增票。本人未抓取、未读任何 .py/helper 代码体，只在 Markdown 和目录元数据中遇到它们的名字及运行记录。

## 10. 为什么这还不接成本 unit 的原实验结论

| 比较项 | CTR／OIA／PR | 本 unit 既有实际 attachment 链 | 本次可接入的结论 |
|---|---|---|---|
| 基础概率 | summable 磁场下一源 current 的真实响应根 Palm，根权含 \(b_rm_b(r)\) | 原双 pair 标记先验与 sourced-plus-vacuum 双 current \(P\)，再有实际 \(j_F\) 密度 | 两者不是同一测度；没有可直接代入的 RN／TV 成本 |
| 定位对象 | 全 Palm occurrence 的共同平移重心 | 已有真实 pool、full physical component、选择密度和原观察者 | 重心界没有支付 hit、内部相对几何或 density cost |
| 正幅度 | OIA 上界及其反解需要额外正 \(q\)／积分 | 实际宏观 \(J\) 下界与 \(\kappa_f\) 或其允许增长条件 | 没有新增可无条件代入的正下界 |
| native 比较 | 当前两批没有同一选择实验的 native variance 等式／不等式 | 既有观察者、信号强度、有限测度质量及共同损失合同 | 无新已付 native 输入 |
| 首零对象 | 固定有限图的 \(G^{-1}\) 与首零导数 | 原无限态／增长尺度响应目标 | cube 张量符号没有已证图操作传递或无限算子替代 |

此比较沿用本人此前完整审过的 PRT 原对象与审稿读域；本阶段只重核六个旧身份锚，不新读形成中的 occupation/activation 目录，不追加 PRT 票。同行同名 /root 或其他角色标签不与本会话同名角色自动同一化，署名和贡献史按各 unit 的实际对象保留。

CU 允许把这个自由 cube 的共同 \(J\) 取为 \(\beta_c\)，但所得八自旋律不是无限临界态的八点边缘。加外围自旋或改变图后，完整协方差逆及 amputated cumulant 的符号不随普通二点单调性传递。即使未来得到更广图的首零锥，base 正文仍明确需要另外控制归一化零点的 centered drift 和宏观响应；第一零点亦不控制所有后续零点。

## 11. 出版身份与旧审稿绑定的精确程度

所有当前 canonical 对象均由固定提交的 GitHub connector 全件取得，本地 Git blob 按原始字节直接计算并与返回 sha 一致。source-15/source-16 所列四个当前 published main SHA 均核同；PR、OSR、CC、OIA、SD 的当前 main SHA 可直接在其完整 review 中绑定。

CTR、GZ、CU 的完整当前正文和完整当前 review 均已读，旧 scratch 核心与 publication 变动的身份由 source-15/source-16 及 review 明列。**本次未单独取得这三份旧 scratch 核心，故不声称自己已逐字节复原其 raw 核心或独立验证每个 publication 差异。** 对其有限数学范围的核对使用当前完整解析正文；旧核审查与有限改动桥是所读来源记录的声明，界线保留在账中。

共同 GZ/CU review 的出版勘误之前的原始前缀，经仅去掉附加段分隔 LF 的字节检查，得到 12170 B /185 LF /CR0、blob 2d3b05a0332dafbad6bddbd589bb1855333e1f98、SHA256 78910778ed6fbc304e1be81437cdd7e88318bb1e7801edbce699ce5d607fcab0，与原 review 身份一致。GZ 的五个旧 CR 修复由该后附有界勘误记录说明；当前正文确为 CR0。此操作只查文本身份，不执行数学。

本接入没有为任何旧作者或审者重新投票。读取其 review 不继承其中的程序运行、primary paper 页码或其他直接读取；root 后续只读本 intake、ledger、freeze 同样不会继承本人的直接来源读取。

## 12. 当前仍开放的输入与收束

对实际磁响应路线，剩余是原 Palm 律下内部相对几何、额外奇源接触／场积分的正下限，以及实际磁性上裕度。对本 unit 的 attachment 路线，真实 joint hit、allocation／剩余分母、\(\kappa_f\) 成本、宏观响应正下界、选中质量以及 native/common-loss 合同仍须在原 \(P\) 下支付。此处不把两套未知量的相似名称当成已证等价。

对首零路线，当前结果严格增加了一个固定有限图上的源支撑覆盖；一般图符号、非均匀／增长图保持性、规范化零点控制与原态磁响应的统一转换仍开放。它不构成原临界模型正非高斯幅度的证明或反证。

完整原题的固定纯幂及正振幅、全部实网格唯一场律、同一场的非高斯见证、所有指定矩／OS／聚类／光滑核与完整 Möbius 合取要求继续 OPEN。各 unit 的地位平等；本判断以实际假设、证明形式、概率规范与来源记录为依据。

新主要正文与 PR 来源读完的实际围定时钟为 07:03:21 UTC；OSR/CC main 与完整 review 至 07:05:05；全部选定旧正文／审稿至 07:05:53；certificate 所述首尾范围至 07:06:29；出版身份检查于 07:09:04。没有把元数据读取称为数学全文。完整 ledger 与本报告将在实际全文自读后另行冻结；此句不预记未来的自读、root 接收、作者采用或发布。

**执行边界：** 全部远端访问使用 GitHub connector，只读。程序仅为本人现写的 uv 文本／JSON／路径／字节身份处理；零数学程序、模拟、枚举、CAS、证书重算、received helper 执行或 import、Git CLI、远端写入或对外人际消息。所有新文件仅写入本 source-only 独立目录；已有 PRT 包、root 报告、其他 unit 和全部原件未改。

