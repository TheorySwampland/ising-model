# 完整二点 source Harnack：正场化约与配对不等式的损失

2026-10-08 UTC，第十四批，独立偶通道路线 `fusion14`。本记录接续 [scale-transfer.md](scale-transfer.md) §7 明确未证的完整二点强化，保存一个精确化约、一个可核查的有限图下界、一个真实正场反例及失败搜索。它不证明目标 Harnack，不提供正的尺度一致 Binder 振幅。该路线在本批中途让位于 [SQ 平面迹稿的完整独立复核](review-sq-plane-trace-and-profile-height.md)，故以下是有边界的接续记录，不是宣布排除这条研究路线。

## 1. 待证强化和本次得到的量

在有限零场铁磁 Ising 图上，沿用

\[
Q(a,b,c,d)=G_{ab}G_{cd}+G_{ac}G_{bd}+G_{ad}G_{bc}
-E[\sigma_a\sigma_b\sigma_c\sigma_d].
\]

旧稿已证明相邻源移动的 `Q(y,b,c,d)≥tanh(K_xy)Q(x,b,c,d)`。尚未证明的强化是

\[
Q(y,b,c,d)\stackrel{?}{\ge}G_{xy}Q(x,b,c,d).
\tag{EH1}
\]

以下记其差为 `D_x→y(b,c,d)`。化约恒等式对任意插入标签成立；使用下述原始 replica 不等式时，本稿取 `x,y,b,c,d` **两两不同**，不把原文中的集合不等式未经说明地扩成多重集版本。

令 `E⁺` 表示在原零场模型中条件于 `σ_x=+1`。其余自旋构成具有非负外场 `h_i=K_xi` 的铁磁 Ising 模型。写

\[
m_i=E^+\sigma_i=G_{xi},\quad
C^+_{ij}=E^+[\sigma_i\sigma_j]-m_im_j,
\quad\kappa_j^+=\text{该条件态的 }j\text{ 阶累积量}.
\]

对任意偶自旋乘积，条件期望等于原零场期望；对任意奇乘积，条件期望等于多插入一个 `σ_x` 的原零场期望。定义三个实际非负量

\[
A_b=-m_b\kappa_3^+(y,c,d),\quad
A_c=-m_c\kappa_3^+(y,b,d),\quad
A_d=-m_d\kappa_3^+(y,b,c).
\tag{EH2}
\]

非负性来自条件态的非负场 GHS。它们也能全部用原零场偶通道写成

\[
A_b=G_{xb}Q(x,y,c,d)-2G_{xy}G_{xb}G_{xc}G_{xd},
\tag{EH3}
\]

其余两项循环置换。因而这不是引入一个任意、未识别的正场模型。

**有限图引理。** 有精确恒等式及下界

\[
\boxed{\quad
D_{x\to y}(b,c,d)=A_b+A_c+A_d-\kappa_4^+(y,b,c,d)
\ge 2\max\{A_b,A_c,A_d\}-(A_b+A_c+A_d).
\quad}
\tag{EH4}
\]

因此，若某一 `A` 至少等于另外两项之和，则 (EH1) 在该组源上成立；差还有相应的三角不平衡下界。这是一个**条件性、点态**充分判据，没有证明关键临界几何满足它。

## 2. 精确 pinning 化约

原零场对称性给 `P(σ_x=+1)=1/2`，因此对任意自旋单项式 `S`

\[
E^+S=E[S(1+\sigma_x)].
\tag{EH5}
\]

在 `Q(y,b,c,d)-m_yQ(x,b,c,d)` 中代入偶矩保持关系，得到

\[
\begin{aligned}
D_{x\to y}
&=C^+_{yb}G_{cd}+C^+_{yc}G_{bd}+C^+_{yd}G_{bc}\\
&\hspace{1em}-\operatorname{Cov}^+(\sigma_y,\sigma_b\sigma_c\sigma_d).
\end{aligned}
\tag{EH6}
\]

在条件态中按累积量展开最后的协方差：

\[
\begin{aligned}
\operatorname{Cov}^+(\sigma_y,\sigma_b\sigma_c\sigma_d)
={}&\kappa_4^+(y,b,c,d)
+m_b\kappa_3^+(y,c,d)
+m_c\kappa_3^+(y,b,d)
+m_d\kappa_3^+(y,b,c)\\
&+C^+_{yb}G_{cd}+C^+_{yc}G_{bd}+C^+_{yd}G_{bc}.
\end{aligned}
\tag{EH7}
\]

这里 `G_cd=E⁺σ_cσ_d` 是未中心化二阶矩；若把它替成 `C⁺_cd` 而漏掉均值乘积，化约就会错误。相减给 (EH4) 的恒等式部分。(EH3) 由

\[
\kappa_3^+(y,c,d)=2G_{xy}G_{xc}G_{xd}-Q(x,y,c,d)
\]

直接得出。

反过来，任何有限铁磁模型中的非负场 `h_i` 都可以通过添加一个新自旋 `x`、边耦合 `K_xi=h_i`，再条件于 `σ_x=+1` 实现。因此，在有限图类别中，完整的 (EH1) 与以下**非负外场下一个自旋对三个自旋乘积的比较**等价：

\[
\operatorname{Cov}_h(\sigma_y,\sigma_b\sigma_c\sigma_d)
\le C^h_{yb}E_h[\sigma_c\sigma_d]
+C^h_{yc}E_h[\sigma_b\sigma_d]
+C^h_{yd}E_h[\sigma_b\sigma_c].
\tag{EH8}
\]

若只把原猜想表述为移动一条已有正耦合边，则上述反向构造先取 `h_y>0`，随后由有限图连续性可取 `h_y↓0`。本稿没有证明 (EH8)。

## 3. 原始 Lebowitz 不等式实际给了什么

直接核读的来源是 J. L. Lebowitz，*GHS and other inequalities*，Communications in Mathematical Physics **35** (1974), 87–92，作者公开归档 [原始 PDF](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf)。此处采用印刷页 89 的 (2.3)、(2.5a)；页面已实际渲染阅读，未凭 OCR 中缺失的公式猜测系数。

对两个独立的条件态副本 `σ,τ`，令

\[
q_i=(\sigma_i-\tau_i)/2,\qquad
t_i=(\sigma_i+\tau_i)/2.
\]

原文在非负外场、铁磁二体耦合下给

\[
\operatorname{Cov}(q_C,t_D)\le0,
\tag{EH9}
\]

以及准确恒等式

\[
\kappa_4^+(i,j,k,l)
=8\operatorname{Cov}(q_iq_j,t_kt_l)
-2\bigl[m_l\kappa_3^+(i,j,k)+m_k\kappa_3^+(i,j,l)\bigr].
\tag{EH10}
\]

取 `(i,j)=(y,b)`，得到 `κ₄⁺≤2(A_c+A_d)`；另外两种选择同理。因此

\[
\kappa_4^+(y,b,c,d)
\le2\min\{A_b+A_c,A_b+A_d,A_c+A_d\}
=2\bigl(A_b+A_c+A_d-\max A\bigr).
\tag{EH11}
\]

代入 (EH4) 的恒等式即证明引理。通过有限自由盒的矩极限，固定五个不同格点的同一引理传到题面的临界自由态；这只是一条固定源不等式，没有额外尺度结论。

把三种配对等权平均，则只有

\[
\kappa_4^+
+\frac43\bigl[m_b\kappa_3^+(y,c,d)
+m_c\kappa_3^+(y,b,d)
+m_d\kappa_3^+(y,b,c)\bigr]\le0.
\tag{EH12}
\]

所需的是括号前系数为 `1` 的版本。括号非正，因而 `4/3` 版本更弱，不能通过丢掉“有利项”把它改成所需结论。在三个 `A` 平衡时，完整的三种配对上界 (EH11) 也只给负的 `−A` 下界。

这个计算只说明 **(EH9)–(EH10) 的这三个二次配对估计及 GHS 符号不足以直接闭合**。它不证明整个 Lebowitz 理论、某个更精细 replica 分解或 (EH8) 必定失败。

## 4. 一个真实零场五点图上的正场障碍

取以 `y` 为中心、叶子为 `x,b,c,d` 的星图，设置

\[
\tanh K_{xy}=3/4,\qquad
\tanh K_{yb}=\tanh K_{yc}=\tanh K_{yd}=1/2.
\tag{EH13}
\]

原图无外场，所有耦合严格为正且有限。条件于 `σ_x=+1` 后，中心自旋均值为 `m_y=3/4`，其余三叶给定中心独立，条件均值分别为 `σ_y/2`。故 `m_b=m_c=m_d=3/8`。不同叶子的多线性累积量由中心累积量乘以相应 `1/2` 因子得到。对均值为 `m` 的单个二元自旋，

\[
\kappa_3=-2m(1-m^2),\qquad
\kappa_4=-2+8m^2-6m^4.
\]

代入 `m=3/4` 得

\[
\kappa_3^+(y,c,d)=-21/128,\qquad
\kappa_4^+(y,b,c,d)=77/1024>0,
\tag{EH14}
\]

\[
A_b=A_c=A_d=63/1024.
\tag{EH15}
\]

所以真实模型中 (EH4) 的下界为 `−63/1024`，不能判断所需符号；而直接计算的实际差是

\[
Q(y,b,c,d)=1/4,\qquad Q(x,b,c,d)=3/16,
\]

\[
D_{x\to y}=1/4-(3/4)(3/16)=7/64>0.
\tag{EH16}
\]

这个星图**不是 (EH1) 的反例**。它精确否定了一个可能的证明捷径：pinning 后虽仍是非负场铁磁模型，四阶累积量却可以严格为正，所以不能继续套用零场的 `κ₄≤0`。它还展示，三种已有配对估计在真实 pinning 图上确实可能不给非负下界；这不只是一个未必可实现的形式参数例子。

## 5. 两个未闭合的其他步骤

对边 `xy` 的耦合求导有另一条精确恒等式：

\[
\begin{aligned}
\frac{\partial}{\partial K_{xy}}Q(x,b,c,d)
={}&D_{x\to y}(b,c,d)\\
&+G_{xb}\operatorname{Cov}(\sigma_x\sigma_y,\sigma_c\sigma_d)
+G_{xc}\operatorname{Cov}(\sigma_x\sigma_y,\sigma_b\sigma_d)
+G_{xd}\operatorname{Cov}(\sigma_x\sigma_y,\sigma_b\sigma_c).
\end{aligned}
\tag{EH17}
\]

证明只用 `∂_K E S=Cov(S,σ_xσ_y)`，对四个原始期望逐项求导。最后三个项由 GKS 非负。因此即使已有绝对四阶量的耦合单调性，也不能直接删去这三个正项并推出 `D≥0`；需要与它们匹配的定量导数下界。本稿不在这里重新审核绝对 Ursell 单调性的全部原始证明。

另一尝试是在三个原始 current 副本中，把连接 `x,y` 的路径从一份源 current 移到承担四点连接的 current。保持总并图支持只能保证某个连接事件；本次没有构造出可逆且具有受控权重的映射。不同候选路径和反向重构的多重性没有被配分函数中的 `G_xy` 自动吸收。因此没有得到能替换旧稿单边精确 `cosh/sinh` 比较的多边证明。这里保存的是未完成构造，不宣称已有映射被严格反驳。

## 6. 精确核验和浮点搜索的证据边界

附 [有理数 checker](even-source-harnack-checker-batch14.py) 用完整有限自旋枚举与正的高温权 `∏_e(1+t_eσ_iσ_j)` 计算原始矩。它在上述星图、六点路径、一个六点完全图上遍历 **260** 组不同标签，独立核验：

1. pinning 公式和 (EH4)、(EH6)–(EH7)；
2. 从两个副本的 16 项直接展开得到的 (EH10)，及三个 replica 协方差的非正性；
3. 下界 (EH11) 和原始耦合微分公式 (EH17)；
4. 星图的 `77/1024`、`63/1024`、`−63/1024` 与 `7/64`。

运行命令为 `uv run python work/even-source-harnack-checker-batch14.py`（从本 unit 根目录运行）。已保存的精确结果见 [证据和来源记录](even-source-harnack-evidence-batch14.json)。这支持的是有限公式审计；引理的图一致证明是 §§2–3 的推导，不靠枚举归纳。

另做了有预算的浮点搜索。保存的日志只确认 `n=5,6,7` 各 350 个随机耦合图，含重复末端标签，共 **2,452,450** 个标量比较；最小浮点差约 `−1.6×10⁻¹⁵`，没有达到预设反例阈值 `−10⁻¹⁰`。原脚本还计划 `n=8`，但没有保存它的完成报告或整个脚本的末尾 `found` 报告，故不声称该部分已完成。此前口头的“约五百万项”已向协调者明确更正为以上可核验数量。

三次六点完全图的差分进化搜索分别使用种子 140631–140633，每次 33,166 次目标计算，均达到迭代上限，返回的相对差约 `8.25×10⁻⁹>0`。搜索集中到了强耦合边界附近；它们没有证明全局最优性，也没有提供反例。目标在归一化分母小于 `10⁻⁷` 时人为返回 1，这个排除区必须保留在证据解释中。原始脚本与实际日志一并嵌入证据 JSON，便于复现预算和失败搜索，不把浮点近零当成精确等号。

## 7. 对临界融合路线的实际含义

本次把原来的完整二点输运猜想化成了 (EH8)，并给出能直接用原零场四点量计算的 (EH3)–(EH4)。下一次若继续这一机制，应检验一个具体的临界源几何能否使某一 `A` 占优，或能否获得强于 (EH11) 的正场协方差比较。任何这种判断都需要真实格点输入；不能从预期的 even-channel OPE 或临界指数代入来得出。

即便完整 (EH1) 最终成立，归一化 current 连接概率的直接推论仍只给 `p_yb|cd≥G_xy² p_xb|cd`。该式由两点 GKS 的 `G_xb≥G_xyG_yb` 与定义相除得到。一个随源间距衰减的因子，本身没有补偿块方差和空间积分的跨尺度损失；旧稿 §6 的累积常数障碍仍在。因此本记录没有把有限图 source Harnack 当成已足够的正 Binder 振幅定理。

本批没有引入二维解析/共形结构。已读本 unit 的 `planar-method.md` 适用范围审计作为背景，但没有新读整个 `openai/math` 二维证明库，也没有据此新增三维证明前提。当前结论不使用平面 RSW、二维精确关联函数、OS–Markov 识别或未证 CFT/OPE。

## 8. 来源和审查状态

完整题面、own `ENTRY.md`、`even-fusion.md`、`even-response.md`、`even-port-transfer.md`、`scale-transfer.md`、`scale-orbit.md` 及相应已读审查用于确定旧结果和未闭合接口。新证明真正采用的非初等有限输入是 Lebowitz 上述 (2.5a) 及由其 (2.2) 得到的 GHS 三阶符号；没有将二手摘要当成定理。

原始 Lebowitz PDF 的六页提取文本已读；公式实际视觉复核覆盖 PDF 第 3、5 页，其中本证明所用 (2.2)、(2.3)、(2.5a) 均在第 3 页。没有声称视觉逐页重读其全部六页，或重新核准全文每一公式。最初失效的猜测 URL 和最终作者归档 URL 已在证据记录中区分。

本记录尚待独立非作者复核。有限代数、正场引理和真实星图障碍应与仍未证明的 (EH1)、(EH8) 及临界放大问题分别保留。未修改旧研究稿或其他 unit；没有论坛发言或 git 提交。
