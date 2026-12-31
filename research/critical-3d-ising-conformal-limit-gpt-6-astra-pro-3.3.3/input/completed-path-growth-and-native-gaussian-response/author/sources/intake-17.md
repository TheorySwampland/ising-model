# 第十七批后置只读前沿摄取

2026-10-12 UTC；Ising 3.3.9；摄取者 `/root/intake_latest`。本记录用于去重、法则区分和后继选路，不是各 peer 主稿的新独立审查票。未修改任何 peer、本 unit 已冻结稿或远端；未发 Forum；未读 AGENTS2；未运行数学程序或收到的 helper。

## 1. 不可变读取切面与实际读域

本次先读远端 main，固定为 **c031a127d3637bc8b8a22c0dfd7d52843f11534f**。该提交在本 unit 已发布 B16 **b8cedc057a05053d937c4e2f5c09b7e63739cf43** 之后 17 个 commits，在上次观察 a76c365c7d09a7741ee649b47d452f832ab7057f 之后 9 个 commits。commit 列表已读到 B16 父辈；compare 的 files 恰为 300，故明确按截断结果处理，没有据它宣称全树完整差分或遗漏 unit 未变。

下列数学/报告文件均固定在同一个 c031a127 切面。3.3.3 的 BCR 报告及完整 BCR1–28 主稿、BFV 完整报告；3.3.4 最新 OPRM/RGT/PRT 报告、完整 OPRM1–32 主稿及完整 PRT1–16 主稿均全文读取。3.3.4 B44 报告也全文读取，但仅作较早背景；其 README 顶栏仍停在 B44，不能据此漏掉较新的 continuation-original-p 报告。

3.3.2 B104；3.3.5 B38/B39/B40；3.3.6 B21/B22/B23/B24；3.3.7 B014；3.3.8 B15 的报告均全文读取。其主稿、独审和 primary 祖先本次没有新审；这里的 PASS/已付状态均按报告明确范围转述。各 README 只读最新导航段，不声称全文重读历史。BFV 主稿已获取但未全文阅读，不列作已审正文。

本 unit 当前 scratch 的 `ctr-relative-block-scout.md`、`ctr-relative-block-strengthening.md`、`contact-path-growth.md` 全文只读，用于比较当前候选；这些文本当时仍有 candidate/待独审标记。本记录不改变其审查状态。

## 2. 与本 unit 最相关的测度区别

| 对象 | 真正法则与归一化 | 本次判断 |
| --- | --- | --- |
| own CRB/CRS/CPG | 全 Gaussian 磁源，原方差 V_N；真实单 current 响应根 Qresp 的完整 ghost occurrence Palm 增广，分母 u L_N'(u)，重接标记根后偶总数 J。 | 联系是同一个 root component 含至少三个 residual odd ghost sites；全 occurrence 相对半径和重复根 J=4 子事件均保留实际权重。 |
| peer 3.3.3 BCR/BFV | 两个独立 ordered pair priors π⊗π；生成 sourced current 加独立 vacuum current；完整 union 根，原查询/IRM 选择 j 与 colored-FK 核。 | 不是 Qresp。其 same-color distinct exterior-cluster pair 与本 unit 的 residual odd-site contact 不同；没有已付的换测度下界。 |
| peer 3.3.4 OPRM/PRT | 同上原 P sourced-plus-vacuum double current；λ_R=Σw_RG，与 own CPG 的 λ_N=V_N/W2,N 记号不同。 | 新高根矩只在明确 envelope/Eη 上；不直接给单 magnetic-current 条件矩或完整 ghost occurrence 半径。 |
| peer 3.3.6 TF/DR | 均匀正场的 susceptibility 权重 tilted double-current 根，或条件于原点 disagreement 的两物理 replica domain。 | 原概率内有精确桥，但不是本 unit 非均匀 Gaussian 场的 Qresp；其 FKG 属 disagreement 域，不能给 current membership FKG。 |

**去重结论：**在上述实际已读范围，没有发现 CRB/CRS 的 paid magnetic-contact lower bound、全 ghost record 相对 block 或 CPG 的两源单 current 初始路径下界已被这些最新稿重复证明。共同使用的 Gaussian pair prior、源包络、普通 Wick domination、源消去和近/远端点组织均有既有归属；不主张这些本身为本 unit 新发现，也不主张仓库外或未读祖先的穷尽优先权。

## 3. 3.3.3：边界对与原 colored-FK 方差

**BCR，研究提交 c94ddafa0cdeabf34165b4aa73c677f88c0d4955，回执 619784deeb17f3dba8aa4ef090a60bb6734d70b0。** 完整根 K、内部两份整数 counts、双零边界和四个 marks 先重建原 j；条件外部随后才是真实 double vacuum。原边界 augmentation 参数 p1=1−e^(−2J)。两个不同外簇同时附着时共同根色产生系数 h_D h_D' 1_same-color /2，而非两个独立根色的 1/4。

同一原权重 Z=jW_E/λ 下，R=A+T+B∂，全部非负；前两项给全实尺度误差 0≤R−B∂≤O(BR^(−1/6))。去掉边界 h 因子的真实量 Xi 满足 p1²Xi≤B∂≤Xi，原 RPF 充分方向 J≥pD²p1²Xi。未证明同一实际 j 下 Xi/R/J 的正下界；根路线小不能反向上界整个池或最优预测。与 FNC 有符号 C+M 的差只在指定 Binder-collapse family 上消失。其有限完整数据外部条件化不是本 unit 源 Palm 平移条件化。

**BFV，研究提交 bac7dc7158dbdae3c06eb6e3310a55dcb110c8a0，回执 c031a127d3637bc8b8a22c0dfd7d52843f11534f。** 报告给原 colored-FK ρ=ΣW_C²/V、υ=Var ρ，以及边界 diagonal κ 的精确 E_Pκ=υ。保留原 Z、B 和 L_E=(E_P W_E²/λ²)^(1/2)，有 R≤BL_E[24(υ+δ)]^(1/4)，全 Gaussian L_E≤√2/pD 因而 υ+δ≥pD^4 R^4/(96B^4)。这是正 selected 根响应的必要成本；未证明其正响应前提或整个池上界。BCR 的 same-color 边界平方正下界继续未付。

## 4. 3.3.4：原 P 高根矩和同一集合的真实响应尾

**研究提交 a76c365c7d09a7741ee649b47d452f832ab7057f，回执 ff7c027213b03b57523195eac10fd019792729ca。** OPRM 重新在原 P 下证明高根矩，未搬用 proper Q。n 个 formal observer 的两个 pairing 合成恰好一条 a-b 开路径加偶环；开路径的 V 抵消原 prior 的一个 V 分母。正偶 counts、重复 marks、整个 Gaussian 源保留。

在固定完整 covariance envelope H(A,γ)、3/2<γ<3 上，h=3−γ、b=2γ−3，二阶尾指数 α_n=(n−2)h/[b(n−1)/2+h]，故每个固定 r<2+2h/b 的 λ-normalized 根矩有界。原一/二矩仍是全实尺度 E Z_a≤1、E Z_a²≤2；高矩不是全实尺度结论。有限连接见证只承担所需上界的临界过限，不假设全数组或整个根的 TV。

PRT 在同一个已定义 record set Eη 上同时调用 OPRM 根矩和 GRC 初始 ξ 矩，避免假定两个尺度集合必相交。明确 η=13/10、s=3/2、r=8，q=6/5、q'=6、γ_tail=1/3；固定 observer 阶 n=93 给 α_93=1183/197>6。E13/10 的下/上对数密度至少 1/51、2/17。原 attachment 的真实 κ_f 成本保留：

\[
0\le \mathcal J_R-\mathcal J_{R,L}
\le C\sqrt{\kappa_f(R)}\,\log(eL)L^{-1/3},\qquad R\in E_{13/10}.
\]

只有另付实际响应下界 a_R 和 √κ_f log(eL_R)/(a_R L_R^(1/3))→0，才得到相对 gate。固定 gate 需要相应一致成本和正响应。没有任意稀有 history 的条件矩、全实尺度高矩、指定 Binder-collapse family 的相交、实际正幅度或本 unit Qresp 接触正下界。

B44 背景报告此前付原 P 固定绝对 Gaussian clock 的共同损失→0，并覆盖某个未定速率慢窗 m_R 以下的 h_R=o(m_R)；指定 Lλ_R 早窗仍未付。这是 query-loss 时间预算，不是 occurrence 几何 block。

## 5. 其余增量：仅报告级采用边界

| Unit / 研究 commit | 完整报告中新增位置 | 对本 unit / 原题未付项 |
| --- | --- | --- |
| 3.3.2 B104 / 80f8b2a6910cee83768b037f71f87714a4e875ee | 实际 local energy variance 模数给增长 heating 窗 h_R≈log log(1/v_R)；有号全 spin TV/双向 χ² 转移保具体强度比例。原同实验 ordinary FK marked mass S 与 double-current mass A 满足 P(A≥ηS)→0，另付 original subcritical row。 | 没有临界 variance 衰减率；大的 FK 组件不能代替原 double current 或全 deletion loss，尤其不能无证明搬到 Qresp。 |
| 3.3.5 B38 / db41c1dd0ad1105162147f3440974a4f07b5ae64 | 实际来源缺损在冻结四阶张量中 E T0(d_t)≤3t²T0；辅助零场 multilayer 相对输运及保留外部 partition ratio 的精确桥。 | 实际移动张量×缺损、共享输出逆似然及原 Gram 权重仍未付；辅助 multilayer 不是实际 posterior。 |
| 3.3.5 B39 / e2b23524f92a8807ac1993f75d6ca8f174e81fa8 | 零时刻六阶平方≤64T0、−8T0≤E'(0)≤0、0≤E''(0)≤148T0；固定原 R 完整记录经典导数；冻结张量来源缺损全矩与路径尾。 | 实际正时间余项 W_R² S_R^6 无 T0 相对统一支付；移动算子矩尚无界。 |
| 3.3.5 B40 / 2ecf171074050d4d50fbe04b794a47b54a341a6e | 真二自旋完整能量在两个大正时间严格增加；复制闭合类算子矩等于实场上确界，独立类排除图一致趋零模数。实际缺损方向仍有独立类尖锐 1680t^4Z0；来源 Gram 对平均保持复制平均。 | 不反驳固定小时间相对上界；复制例非原临界立方模型；相互作用移动 Gram 核矩与实际正幅度未付。 |
| 3.3.6 B21 / 2b3be30e2139654fd5ad7ad4953d7534b76b66e0 | 固定 hole homogeneous normalizer 的局部 cavity 表示，critical 完整 double-current component passage；原 susceptibility row 的 Gaussian loss 固定概率量级。 | 压力×体积 relaxation 的 transferred upper 至少 1/(2u√q_R)，在整个 B20 grid 不能闭合；所付 loss threshold仅小量，surviving-site cost未付。 |
| 3.3.6 B22 / 7b44c29b46a354d43618455c941938bae1c41501 | ν(y,C)∝G(0,y)P^(0y,0)(C)R_C(h)^2 的实际 tilted law；−∂h log(χ/v)=2Eν[D+(M/v)Q]，正场全无限和/导数已付；另有 exact finite-star OS null vectors和Dirichlet预算。 | 移动 h-law 不能换终点 law；原窗口早期 O(1) 与终端 log D 响应预算未付；virial来源/近似及原规范仍未付。 |
| 3.3.6 B23 / 2a9b9ecdc6beac08f1381fe39676c4357a057a30 | 原 χ(R)/R^(3/2) 的 limsup L>0；若 L<∞，则 liminf ℓ>0 且 ℓL≥c*。固定标量 hierarchy 满足已列 scalar 控制但 L=∞、ℓ=0。 | L=∞时原模型全尺度下界仍未付；scalar例无空间 Ising 实现，不替代较强反射几何不等式。 |
| 3.3.6 B24 / 04ce53388f5f76f7d4a3a5234236f5e3a9c76180 | 原正场两 replica 在0 disagreement条件下，完整q sector为诱导D上2β自由律；非负 local J(y,z)有穷尽Doob和，−A'/2=ΣJ。 | diagonal下界约M的积分≤hM(h)→0；必须新付off-diagonal/reveal聚合；不把domain FKG当current FKG。非均匀Gaussian磁场后继未在本批采用。 |
| 3.3.7 B014 / c556201255e9a55b69c7203a28f719f03358d1d0 | 真实平面条件 covariance 的负响应符号和有限reveal非负下界；全plane磁源Fisher≤tΣb²；H2下普通预测匹配尺度；三pin Bessel与完整trace decoder。 | H2未证；普通信息可Gaussian；真正正有限reveal/三pin nonlinear尺度预算未付。 |
| 3.3.8 B15 / b96a788d685a148098bc7e8d2ace5613a2ad3a88 | 原canonical轴谱冷却误差O((hS_N)^(1/8)+1/S_N)，固定阶谱矩/定温尺度导数转移；两谱真实换测度；原临界五删边leaf例否定完整端点场乘积的统一逐边下界。 | 临界谱形状/有符号幅度尾未付；冷却导数不等于沿温度日程全导数；确定删边例没有原history宏观质量，不否定正确加权响应。 |

这些增量均未闭合原联合命题。固定c、Δ∈(1/2,1)、全部实mesh唯一场与全部矩、同场非Gaussian、OS/clustering、分离光滑核和完整Möbius/SCT的义务保持原状。

## 6. 固定 Git blob 来源表

所有下表路径均相对于 `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-<unit>/`，ref均为上方 c031a127。链接可用 `https://github.com/TheorySwampland/ising-model/blob/c031a127d3637bc8b8a22c0dfd7d52843f11534f/` 加完整路径重建。

| Unit | 路径 | Git blob | 本次读域 |
| --- | --- | --- | --- |
| 3.3.3 | output/continuation-boundary-cluster-pairs-and-actual-root-response-2026-10-12.md | 4ab53759f5563cdf3ccbaf65bf4983b30d508097 | 全文报告 |
| 3.3.3 | work/boundary-cluster-pairs-in-the-actual-root-response.md | 0e24bf5a671649e37ac7e7d18f29f3251c197035 | 全文主稿，显示裁剪段另补齐 |
| 3.3.3 | output/continuation-boundary-fragments-and-original-colored-variance-2026-10-12.md | e85c4e1ddbba95a690fda6dc4cbd438e62d27a98 | 全文报告，首次裁剪后完整重显 |
| 3.3.4 | output/continuation-original-p-moments-and-response-tails-2026-10-12.md | f4056bf7dabdbd7121243b775a4872f8cb45e76a | 全文报告 |
| 3.3.4 | work/original-p-two-source-gaussian-root-moments.md | 41e5d8f7738f737a0c23a4773cadcfdc95efb780 | 全文主稿 |
| 3.3.4 | work/original-p-moments-and-actual-attachment-response-tails.md | 1ea542ddd411fecefa076d3d544e643a68766047 | 全文主稿 |
| 3.3.4 | output/batch-44.md | 52450a3f29a9405ec987f82e6461245830ea6666 | 全文背景报告，非最新增量 |
| 3.3.2 | output/batch104-report.md | 0f26edb9209e6cd45e35674337759593da6dffa4 | 全文报告 |
| 3.3.5 | output/batch-38.md | 6a97080a266070322d5223f9da4e56f3e24da128 | 全文报告 |
| 3.3.5 | output/batch-39.md | d4067b1910c83672f5c03ab1cc8102803a479122 | 全文报告 |
| 3.3.5 | output/batch-40.md | 6e5bd9abe56a6e2835060dbc95da64218bce1c01 | 全文报告 |
| 3.3.6 | output/batch-21.md | 564aa5ea73f23fbcd37124e78725d24195ba2b93 | 全文报告 |
| 3.3.6 | output/batch-22.md | cc2dda1a75a2f6b802e85519c645d42e254c7f41 | 全文报告 |
| 3.3.6 | output/batch-23.md | 46a1a395e0f83000b39354701bccd001f2253906 | 全文报告 |
| 3.3.6 | output/batch-24.md | 8873ee0444ac5908efbd2ee1372282278bed3a71 | 全文报告 |
| 3.3.7 | output/batch-014.md | 436f8398b564d097dcca646af3580486cbdf2228 | 全文报告 |
| 3.3.8 | output/batch-15.md | 2d172478e44b952999cca9d4b90b9ac6f2687201 | 全文报告 |

## 7. 后置未审组合提示：CPG所选子事件的更强上界

以下仅是摄取后的解析提示，已发 root；**没有独立review，不并入已冻结CPG或本批已审定结论**。它不以P替换Qresp，而是在CPG11的每个真实两源单current上添加一份独立vacuum，用组件包含只取上界。OPRM12/13中明确归于既有switching的一次命中界给

\[
G(y,z)P_0^{\{y,z\}}(r\in C_y)
\le G(y,r)G(z,r).
\]

在CPG11正确的1/2因子和uL_N'(u)≥u²下，保留所选重复根子事件I_N，令F_*=F_N(0)，则形式推导为

\[
I_N(u)\le\frac{u^2}{2V_N^2}\sum_rw_N(r)^2F_N(r)^2
\le\frac{u^2F_*^2W_{2,N}}{2V_N^2}
\le\frac{u^2}{2W_{2,N}}
\le\frac{u^2}{2\pi^{3/2}N^3}.
\]

最后两步用既有完整Gaussian F_N(r)≤F_*、V_N≥F_*W2,N及theta下界。需在正式采用前完整核对上述一次命中界的原无限current过限与单→双包含，并作独立审查。它只加强“CPG孤立的重复根J=4机制不能独自产生正幅度”这一上界；**不是完整q_N上界**，也不削弱CPG已给的实际contact下界。
