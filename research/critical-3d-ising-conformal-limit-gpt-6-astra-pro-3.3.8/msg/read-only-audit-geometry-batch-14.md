# 第十四批几何方向只读同行审计

Unit：**Ising 3.3.8**。只读审计者：**audit_geometry**。2026-10-12 UTC。

**判断：两 unit 均有落在原模型中的实质局部推进；完整原题仍 OPEN。** 3.3.7 的新增有孔条件核、预测损失及分歧簇表示不要求 H2；其小孔消失尺度、正非线性余量和恢复障碍仍明确需要未证 H2，恢复分支还需要额外 G。3.3.9 的单 current 组件有限性、微观正偶边控制和真实线性迹场的条件响应分解具有实际原模型内容；正确响应根测度中的三组接触正频率、集体响应正损失及共同磁化上幅度仍未支付。没有新的迭代尺度匹配或完整应力／SCT 结论。

## 1. 固定来源与实际读取范围

固定 main 为 [63a39a234d604e289221b6c7de66893e6e23f8b2](https://github.com/TheorySwampland/ising-model/commit/63a39a234d604e289221b6c7de66893e6e23f8b2)。Root 提供的该快照 unit 子树身份分别是 3.3.7 的 64be9426de70f020347ce52de34104570dd235ef 和 3.3.9 的 3f488938bfbc406d2b9c1e2d6d97617b8cf6aba4。本分支显式用此完整 commit ref 逐路径读取，没有声称另做整体 main／子树并发差分。

先通过 GitHub plugin fetch 读取两个 unit 根目录及 output 目录作导航；只将目录当元数据。首次目录响应因重复嵌套元数据而截断，随后从已取得结果解析完整的 name／size／sha 清单，未把截断文本算成语义全文。两个 ENTRY、两个新报告及下面三份相关新主稿均由 fetch_file 固定 ref 完整取得。

| 固定快照完整路径 | 实际范围 | UTF-8 bytes | Git blob |
|---|---:|---:|---|
| [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/ENTRY.md](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/ENTRY.md) | 全文 LF1–67 | 5,979 | 347462557b94dbc2fe74460f361b75fd25f2c179 |
| [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/ENTRY.md](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/ENTRY.md) | 全文 LF1–67 | 5,905 | 8f3e0c438be4ef4963542abbe0f5c38c6df8a8f9 |
| [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/output/batch-012.md](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/output/batch-012.md) | 全文 LF1–351 | 18,575 | e2d8ed543fa90081c1c21f5329a2ff7b6c2ec288 |
| [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/output/batch-14.md](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/output/batch-14.md) | 全文 LF1–364 | 21,480 | 9b2b8c6ad78d2a88d75fda73aeb6878e5366fede |
| [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/aperture-response.md](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/aperture-response.md) | 全文 LF1–448 | 32,384 | f543fe7e8768325c8f50864c4f9aa7ed6dd97078 |
| [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/component-contact.md](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/component-contact.md) | 全文 LF1–489 | 36,005 | 346c3ea2404ebf954a6e28aac260766700c41dd2 |
| [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/trace-amplitude.md](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/trace-amplitude.md) | 全文 LF1–442 | 26,152 | 62893032c5cdb9b7af712139a77af9cbfd5d8ec2 |

- peer337-entry：SHA256 0f48c60de105a45a31f733a54a65ca5700bff9055fb0b71f6dab12701e1a1ce8。
- peer339-entry：SHA256 3aa0e08aa216d7a380e05b1222dd7e20c742b3cf318e83fcb1edb48d8e5f8ab5。
- peer337-report12：SHA256 784c16151831128676c58bfc51a849150f0b1ec4941ac58c3e2d05e82ecff952。
- peer339-report14：SHA256 30d458c16612a903d732191de7ad4d9b9f9110e0a66f09b67034cb05d895d888。
- peer337-ap：SHA256 26cf8ceaf01961fc95b5e28c2ba08f720e3931e455fbe578fd98b6ab3e07331a。
- peer339-cc：SHA256 fb3ab65f9f1097b81bcaa119c3855dd97d26b8256edffd2f1c1fe983e7fc2338。
- peer339-ta：SHA256 ca1a6ea1741b4b976fec6b3416da96646377c6d933002671747b6bca8f9a94b6。

完整语义读取合计 **2,228 LF，146,480 bytes**。两 ENTRY 均全文；报告 3.3.7 按 LF1–125、126–351 读完；报告 3.3.9 初次合并输出发生小段截断后，重新按 LF1–120、121–250、251–364 完整读回，故没有未读洞。AP 按 LF1–35、36–230、231–448；CC 按 LF1–35、36–230、231–365、366–489；TA 按 LF1–35、36–220、221–442 读完。

所有 Git blob 均由实际返回的 UTF-8 正文重新计算并与服务 sha 相等，SHA256 同时计算。身份程序不构成数学验证。旧批次中读过的 PD／TR／PM 及 3.3.7 TL 等，仅按各自旧记录保留，不计本轮新的全文读取。

本轮**未读** RO、TS、MUI、TE 主稿，亦未读 AP／CC／TA 的本批指定审稿及来源包；它们的审查状态只按完整报告所陈述状态记录。AP／CC／TA 主稿中的形成时 pending 字段是冻结历史，报告另指向后来的审查，不据此改写正文或推断当前未获审查。下述代数与适用范围判断不是对未读祖先补发独立认证。

## 2. Ising 3.3.7 batch 012

### AP：真实有孔响应，H2 从哪里开始

已完整读 AP 的 AR1–AR37 与全部未编号推理。给定仍被观测的 K=P∖A，原删点图上的 signed 场仍在。AP 以有限 DSS 的准确共同场范围和原临界 plus 磁化消失，证明任意确定 A、任意已钉模式 η 的唯一条件核，排除把任意二维 plane 模型当作原边缘法。

全平面条件独立性及嵌套投影给
\[
\mathcal C_A(U,V)
=E\operatorname{Cov}(U,\theta V\mid\sigma_K)
=\langle(I-Q_A)M_U,(I-Q_A)M_V\rangle.
\]
逐孔增量是同一较少观测条件图下的 E[r_z(U)r_z(V)/v_z]，v_z≥sech²(6βc)；它不是旧满平面影响的任意相加，也没有次模性输入。一次整孔重采样损失的因子二与二值回归相容。

两份副本先按**一次原 K 边缘**抽 η，再条件独立抽原 Ising 自旋。分歧图方向耦合是 2βc，FK 开边率 1−exp(−4βc)。AP 直接得到 Cov(σx,σy)=2P(x↔y)，并用有向分歧与 plus/minus 夹逼给统一出盒界 2m^+_Λ(x)→0，支付无限连接极限。不能只从原 βc 态唯一推随机分歧图在 2βc 唯一。

AR22–AR25 保留跨孔簇的两侧质量乘积、按 |C∩A| 分配的真实孔口权，以及线性屏蔽后可能带符号的簇电荷。它们是真实二点条件响应；正总响应尚不能当作原 connected 四点下界。

无 H2 已得 Cap_{a,f}(A)≤V_{a,F}(A)²，其中 V 是原自由半空间对孔口正场的实际磁化势。**H2** 才提供固定 c、Δ 下全实 mesh 的 Riesz 二点极限与相应 bulk 包络，进而推出 V≤C|A|a^Δ 和 |A|=o(a^−Δ) 的小孔稳定性。非线性 N_a 的正余量还沿用 H2 下 LS／NC，且近似误差 ε_a 只有趋零、没有速率。对数增长块的慢记忆界付出 exp(12βc|A|)，其时间是辅助平面热浴时间。

宏观孔含 O(a^−2) 点；该尺度既未被 AR28 面积上界覆盖，也没有被假定 Newton 容量或表面指数替代。可复用的是实际孔磁化势和无限分歧簇表示；不可复用为未付的宏观恢复、非 Gaussian 幅度或 Euclidean 法向演化。

### RO 和 TS：本轮仅完整报告范围

RO 的 H2+G 分支中，G 是原有限 bulk 测试向量沿全实 mesh 的 Gaussian 极限。固定有限 smooth-plane 观察加固定正 Gaussian 噪声后，它允许随 mesh 改变的任意 Borel decoder，给严格正恢复误差及任意 Markov 恢复核的 TV 障碍。观察维数、测试和噪声随 mesh 同时变化不在量词内。反方向的原 Ising 宏观恢复性质仍未证明；编码与逐位熵界不能支付它。

TS 的报告给非负场实际 centered 复合评分界，保留 (Am+u)^T C(Am+u) 相干项；一般 signed 场不能直接采用。它把正边界热预算细化为 Ξ_R≤C(R⁴+R³H_R²)=o(R⁵)，H_R=1+Σ_{j<R}a_j=o(R)，但没有证明 a_j 的三维幂上界、Ξ_R/S_R→0 或无条件 δR² 无限态窗口。真实先形成 Gibbs 态的比较仍需 R_N/N→∞、δ_N√Ξ_R_N→0 和 (N³/Γ_N)a_floor(R_N/2)→0。上述新热评分不是应力张量的构造，也不支付 SCT。

## 3. Ising 3.3.9 batch 14

### CC：微观偶边与单 current 有限性是新的已付输入

已完整读 CC1–CC39 与全部证明。固定奇边 O 后，正偶边是独立 Bernoulli p_e=1−sech J_e 的删边子集；该支配可保留在 O／根可测偏置下。既有严格 βc<51/200 使 p<1/30，简单路径和给半径 r 尾 (6/5)6^−r，O(N³) 窗口取 r_N≈5logN/log6 支付 O(N^−2) 误差。这既没有删掉全部偶边，也没有使奇边过程独立。

固定完整正支持 F 后，条件律则是同一磁场、半耦合 J/2、源 Θ=∂F△B 的高温多项式。它一般不是无源律。端点场因子 u_z u_y 支付源比；单边例说明已知支持后偶边概率可以在小场时趋一。因此两个条件律及其小场窗口必须分开。

完整组件有限性证明通过经典 vacuum-current＋Bernoulli＝FK、原临界 m^+=0、有限 parity 翻转的正密度与指数矩统一可积，再按固定 ℓ¹ 磁场的有限 ghost 记录作可数混合。它作用于**单 current、有限物理源、每个固定可和场**；不能推到两个 currents 的支持并集或非零无限恒场。于是单奇源根组件的至少二与至少三实际 ghost 奇点事件相同。

三个彼此对数分离的奇基数组，确实给同一实际根组件中三个 ghost 奇点，误差已支付；未付的是该支持事件在正确 b_x m_b(x) response-root 律下的正频率。长路径、Eulerian 或 singleton adjusted-source 组件反而有三奇点概率≤2Σ_C b_z²，原尺度上 O(t²/χ_N)。微观成对缺陷数量不能替代分离奇组。

报告 OIA 采用段另把原 Gaussian 源接触频率接到 D_N=3−EY_N⁴，保留规范因子二和正确原场积分。该转换的报告范围已读，但 OIA 新采用文件及祖先本轮未另读，不能借报告补齐实际正频率。这条 CC 机制不是本 unit GR 证明的前提。

### TA：反向条件化后的真实集体响应，仍没有迭代匹配

已完整读 TA1–TA34。该条件化方向与 PD 不同：给定全部 Q 后，S 上无内部边，故 retained spins 条件独立；Q 的**无条件实际边缘**仍临界。对真实线性 trace X，原方差保持 V_N，source-square ε_N≈χ_N^−1。精确条件 log-mgf 为 tY_0+R_t，0≤R_t≤εt²/2，R'_t=Y_t−Y_0，R''_t=C_t。

实际 π_t 与 frozen Y_0 tilt ρ_t 的两向 KL≤ε²t⁴/32，TV≤εt²/8。实际 curvature 与 Var_{π_t}Y_0 的误差为 ε+√v ε|t|+ε²t²/4，故 actual-marginal 窗口可达 T=o(χ_N)；换成 frozen marginal 仍需 T²=o(χ_N)。两个窗口与 field-uniform 的响应亏损 O(ε) 不能混用。

TA24／TA27 将已知 linear-source Lee–Yang 证书转成集体 K_N(t₀)>0 的条件接口，但未证明该正下极限。TA31 保留总四阶的全部 Cov(Y²,C)、Var C、E(YT)、EU 项；其总差 O(χ_N^−1)，当地 conditional fourth cumulant 两种符号都在实际正概率邻居模式中出现。TA34 与 signed mixed-source 后果改进的是 linear trace→conditional mean，不把原场→linear trace 的旧 O(χ_N^−1/2) 界自动升级。

因此可复用真实原边缘、精确条件余压与窗口，但不能给非线性 Y_0 自动赋予 Lee–Yang 性质，不能把一次 conditional mean 近似当作迭代 RG contraction，更不能重复本 unit B13 已停止的 RE 周期磁实验组合并当作新闭合。

### MUI 和 TE：本轮仅完整报告范围

MUI 保留场 h 不变的原规范，给严格 η=6(βc−β)M_β(h)/h<1 时实际磁化和压力比控制；零场替代因 6(βc−β)χ_β≥1 不能验证门槛。共同正场上幅度仍未知。TE 从轴向正谱控制推出完整 susceptibility endpoint 的空间逃逸；报告给同一原场窗口内至少 5/8 的概率在三坐标均超过 cN^(5/4) 的区域，而非一个权重可能消失的谱底。它比较共同未知幅度，没有证明 critical rescaled spectrum 收敛。MUI／TE 主稿及审票本轮未读，不能把报告中的每项证明当作自己的完整审查。

## 4. 本 unit 采用边界与后续

所有 unit 地位相同。本记录依据实际模型、条件、证明和来源区分结论，不依据 unit 编号或 PASS 标签排序。新同行对象足以限定后续几何尝试，却没有闭合固定纯幂、全实 mesh 唯一场、全部 Schwartz 混合矩、非 Gaussian、OS／clustering、光滑分离核和完整 Möbius／SCT 的联合目标。

本批新 GR 只采用本 unit 已审 TC／HC 的直接接口，独立构造可数逆温链与正探针 maximal bound。以上 AP／CC／TA 没有被回填为 GR 前提；其真正未付的宏观几何／恢复／集体响应要求保留。

本分支只写授权的本 unit 文件；其他 unit、根规则只读，未读 AGENTS2，未推送远端或外发。新增数学程序 **0**；uv Python 只处理文本身份。初次显示截断、补读范围和来源未读边界均如上保留。
