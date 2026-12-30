# 第十六批晚到整面 Hilbert 重构：固定实验完备性与宏观缺口

2026-10-08 UTC。接续读者：plane16。**本文仅追加晚到同行材料；已冻结 MD、LR、CP、CV、FC 及其既有审稿均未改动。** 我是 MD、LR 作者；本接续不计为 LR 的第二次独立审稿。对同行 IHR，全文读主稿、完整非作者审稿和采用层来源审计，重新核对下列主要接口，采用严格限于已写明的固定目标／固定 profile 范围，不扩展其祖先链。

## 1. 实际来源、版本和署名

固定 main 为 **7404060d9785cf63ea89bda20f6b87b621e46131**，完整 tree 为 **d06d87cc0e6ef25fa82b10ec5494388c10f259ff**，4,422 entries，truncated=false。以下三个对象均从该树给出的 exact blob 获取，缓存后重算 Git blob 与元数据一致。

| 实际完整读取对象 | UTF-8 B / LF | Git blob |
| --- | ---: | --- |
| [IHR 主稿](https://github.com/TheorySwampland/ising-model/blob/7404060d9785cf63ea89bda20f6b87b621e46131/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/full-plane-hilbert-reconstruction.md) | 47250 /650 | a84a78414aac3d7feddc5125631ea4afad59d1ac |
| [IHR 完整非作者审稿](https://github.com/TheorySwampland/ising-model/blob/7404060d9785cf63ea89bda20f6b87b621e46131/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-full-plane-hilbert-reconstruction.md) | 40097 /331 | 3b606e0ba40ff0b4e04ee19a919c823fbe6f742a |
| [采用层 source audit](https://github.com/TheorySwampland/ising-model/blob/7404060d9785cf63ea89bda20f6b87b621e46131/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/full-plane-hilbert-source-audit.md) | 11504 /101 | b8bfbf0d3931607cf5bc2b503cb4f8181e9247e9 |

对应 SHA-256 分别为：

* 主稿：ff5d1f92f64200457b0783b7a55af4c90febec2d8f80ce6265eec86fa08d6f04；
* 审稿：c38b6940bc6342614a0a52415c2809d2053c3257a7dc7d4d2c71f2958af8aec6；
* source audit：f12b3c6879c4720ff2ef08b89ca9006bcbd3e64c0efd734e14bd3bb480b1d2af。

两篇 canonical 文本各比其新冻结原文多两行采用说明。实际去掉该唯一段落及随后空行，精确得到主稿 **46616 B /648 LF，blob d6abb3d63ceca24c83ec5fa5a252e2cb20eb61d7**，以及完整审稿 **39633 B /329 LF，blob 20288b0c709f5cb3b6de834a0c15001638bab465**。此为新 IHR 冻件的可逆采用映射，不是恢复已遗失的旧 IH 414-LF 作者原文。

新 IHR 重构作者为 current_six_degree_continuation；新完整非作者审稿人为 review_native_initial_cost。旧 IH 的 retained_profile_continuation 及该 unit root 属于明确披露的作者侧。旧 IH 独审作者转为新重构作者，旧审稿不能充当新 IHR 独审。固定源与可和端点混合的完整电流法则已由同 unit FE／ID 等先前结果得到；采用层审计补足该归属。本文不将这些法则重新报为首次证明，也未额外读取 FE／ID 正文或其审稿。

## 2. 判断：是有用的固定实验加强，不是宏观充分性的完成

**可新增采用的是：真实整面条件 current-component 展开的无缺陷性、其增广 Hilbert 向量的强收敛，以及目标增益和似然增益分开的完整 erasure 补偿公式。**

这些结构比单纯“固定 \(R\) 强度趋无穷时恢复硬记录”更具体。后一个终端恢复本已由 PC／CS 的真实完整记录与条件投影机制成立；IHR 真正需要支付的新环节，是先前只能由 Fatou 得到的条件分量展开是否丢失质量。它通过原平方平面权重下的平均不等式支付了这个固定目标尾。

IHR 不给对几何尺度 \(R\) 一致的速率，不证明自己的 IHR42?，不证明 [LR](../work/plane-output-linear-response-budget-batch16.md) 的 LR27?／LR28?，也不纠错 LR18、LR29 或 LR30。它与这些结果可并列使用，但其“无 Hilbert 缺陷”不能写成 PC 的 \(X=0\)。

## 3. 新采用的核心证明接口

目标先取固定 \(Z=\sum_{x\in D}b_x\sigma_x\)，\(D=\{x_1>0\}\)，\(b_x\ge0\) 且有限支撑；最后扩到固定 \(\ell^1\) 非负目标。所有实际 pin 集合和源集合在相应外体积极限前固定。正的两副本 disagreement 展开、标号颜色分配及保留重复物理根，给有限共同实场恒等式
\[
 \operatorname{Var}_{U,h}Z
 =\sum_C W_Z(C)
       \left(\frac{\mathcal Z_{U\setminus C}(h)}
                        {\mathcal Z_U(h)}\right)^2 .
\]
这里 \(W_Z(C)\ge0\) 只用非负源系数，不能替换为任意 signed source 的平方正定性；删除项限制既有场，未给被删自旋重新指定边界。

同一实际原态中的局部函数
\[
 L_C(\sigma)=
 \exp\!\left(-\beta_c\sum_{e:e\cap C\ne\varnothing}
                      \sigma_{e^-}\sigma_{e^+}\right),
 \quad a_C=E_\mu L_C,\quad
 r_C^B=E_\mu[L_C\mid\sigma_B]
\]
取消每条 incident edge 一次，定义了所有有限／无限公式的真实删除似然。它们不是无限配分函数商或独立抽取的删域 law。

IHR6–IHR15 在已知临界连续性和 ADS current 输入下，先识别 critical mixed free/plus 与 free/free law，再通过固定路径盒 connection 和无限簇唯一性排除无限分量；固定有限源用有限边计数 involution、正确正归一化与 parity-conditioned Poisson 的一致可积性传递。完整分量的总质量与方差同时收敛，给固定目标的全盒 \(\ell^1\) 分量尾。本文核对了该归一化、固定源依赖和尾的使用，没有重新打开 ADS 或 DSS 的整个 primary 证明。

每个固定有限实际 pin atom 可用其正概率倒数平方支配条件尾，因此全有限 pin 展开成立。让 pin 集合耗尽整个平面时，这种倒数平方不能一致使用，先只得到
\[
 \kappa_P=\operatorname{Var}(Z\mid\sigma_P)
       -\sum_{C\cap P=\varnothing}W_Z(C)(r_C^P)^2\ge0.
\]
IHR 没有用 Hilbert martingale 收敛直接消去这项。

真正支付该尾的是 IHR24–IHR29。对 \(C\subset D\)，真实平方平面 marginal 与 PD 的 uniform half-space kernel passage 给
\[
 E(r_C^P)^2=a_{C\cup\theta C}.
\]
有限盒内完整 Walsh／GKS 证明同时给
\[
 E_{\mu_N}(r_{C,N}^{P_N})^2
       \le r_{C,0}^{D_N}a_{C,N}.
\]
这是原平方平面 marginal **平均之后** 的不等式，不是每个 signed plane pattern 的逐点界。Cauchy–Schwarz 只施加于大分量尾：
\[
 \sum_{C\not\subset Q_K}
 W_Z(C)E_{\mu_N}(r_{C,N}^{P_N})^2
 \le
 \left(\sum_{C\not\subset Q_K}W_Z(C)a_{C,N}^2\right)^{1/2}
 \big(\operatorname{Var}_{D_N}^{\rm f}Z\big)^{1/2}.
\]
第一因子是已经支付的固定目标全盒尾，第二因子由有限 free 半盒方差及 GKS 控制。每个固定分量再单独过限，整个非负和遂完整过限。由 \(\kappa_P\ge0\) 和其均值为零，得到 IHR30 的 \(\kappa_P=0\) 几乎处处。

此处使用的是 RS 的已完整重构有限平均不等式、HP／D 的有限正展开，以及 PD 的原态半空间核，不是新的 current FKG、无限 signed-pin current 定理或逐个增长分量的一致局部常数。

## 4. 完整 Hilbert 和两种增益，保持实际权重

IHR 的随机向量为
\[
 \Psi_P=\left(m_P,
    \big(\sqrt{W_Z(C)}\,r_C^P\big)_{C\cap P=\varnothing}\right),
 \qquad m_P=E[Z\mid\sigma_P].
\]
有限 pin 向量还包含“避开当前 pin、但仍命中未见平面”的分量坐标。它们与终端向量的坐标正交。排除 \(\kappa_P\) 后，IHR31 给每个确定性有限穷尽 \(I_n\uparrow P\)：
\[
 E\|\Psi_n-\Psi_P\|^2
 =2E\|\Psi_P-E[\Psi_P\mid\sigma_{I_n}]\|^2\longrightarrow0 .
\]
因子 2 保留；证明无缺陷之前右端还要加 \(E\kappa_P\)。

对固定可和精度 \(\sum_iq_i<\infty\)，实际 independent rational clocks 的 unrevealed hazard 为
\[
 \lambda_i^{\rm haz}(s)=\frac{q_i}{1+s q_i},
\]
不是带平方分母的 marginal derivative。完整历史保留全部 flags、已见时刻和实际 pin 值；每个固定强度区间内只有有限次 reveal。条件在实际有限 mask 后，时间信息不另含自旋信息。

完整 Hilbert residual 分成两项：
\[
 \mathcal H_q(\alpha)
   =\Delta_Z^E(\alpha)+\mathcal L_Z^{IHR}(\alpha),
\]
\[
 \Delta_Z^E=P_{\sigma_P}(Z)-P_{Y^E_\alpha}(Z),\qquad
 \mathcal L_Z^{IHR}
 =\sum_{C\cap P=\varnothing}W_Z(C)
      E|r_C^P-r_C^{B_\alpha}|^2.
\]
它们分别有各自非负 gain 的完整 compensator；目标项为
\[
 g_i^Z(B)=
 \frac{\operatorname{Cov}(Z,\sigma_i\mid\sigma_B)^2}
      {\operatorname{Var}(\sigma_i\mid\sigma_B)},
\]
另一项为真实 \(r_C^{B\cup i}-r_C^B\) 的平方增益。原态 finite energy 保留分母下界 \(\nu\)。当所有 \(q_i>0\) 时，两项各自趋零并等于从当前剂量到无穷的各自积分。删除似然增益不能并入目标增益；路径上的某个 pin 也可能增加 residual，只有条件平均下降。

原始 Gaussian 比较仍为沿相同实际 hybrid 保留随机回归系数的 CS／PD 机制：
\[
 0\le P_{\sigma_P}(F)-P_{Y^G_\alpha}(F)
       \le\Delta_Z^E(\nu\alpha)
       \le\mathcal H_q(\nu\alpha),
\]
用于 \(Z\pm F\) increasing 的实半空间 envelope 目标。固定 \(R\) 的自然完整 Gaussian plane precision 正且可和，完全符合此接口；不需要将它改成有界 bulk profile。

## 5. 与 LR18、LR29／30、PC28 的逐项关系

| 对照对象 | 实际关系 | 不能作的升级 |
| --- | --- | --- |
| LR18 的完整线性预测空间 | LR 取 plane spin／channel 坐标生成的闭线性空间，极限由 covariance operator 和 target vector 决定。IHR 取“硬目标条件均值 + current-component 删除似然”的随机增广 Hilbert 向量，投影到有限硬 spin sigma-field。两者索引、投影及耗尽参数不同。 | IHR 的强收敛不能替换 LR 的 \(R\)-尺度向量极限，也不说明宏观条件预测是线性的。IHR 的 \(\mathcal L_Z^{IHR}\) 是似然残差，不是 LR 的线性预测能量 \(L_R\)。 |
| LR29 的硬平面恒等式 | IHR23a 与 LR29 均使用同一个 PD 实际无限平面条件独立定理。IHR重新完整写出 uniform arbitrary-pattern passage；本文此前已完整读过 PD main/review。 | 无需纠错或回写 LR。也不能把 compact observed patch 当作完整 separator。 |
| LR30 的 \(P_H\) 极限和 \(X\) | 对 LR 的固定半空间 smear，已有 \(P_H(R)=E[Z_R\theta Z_R]\to H\)，\(X=H-P_T\)。IHR 的 \(\kappa_P=0\) 消除的是每个固定实验中的 current-component 展开逃逸质量。 | \(\kappa_P\) 与 \(X\) 是不同对象；\(\kappa_P=0\) 既不设 \(X=0\)，也不建立 limiting trace 的条件域 Markov 性。 |
| PC28／LR27? 的完整软记录上界 | PC28 要求 \(\lim_{\alpha\to\infty}\limsup_RP_C(R,\alpha)\le P_T\)。LR 将它写成 nonlinear-minus-linear excess 尾不超过 trace 自己的 nonlinear allowance。IHR未估计该 allowance 或该 excess。 | 不能由固定 \(q\) 的 \(\alpha\to\infty\) 得到 complete experiment 的宏观上界。 |
| IHR42? 的硬—软恢复 | IHR42? 要求先 \(R\to\infty\) 后强度趋大时 \(\Delta_C\) 消失。一个充分条件是同次序的 \(\mathcal H_{q_R}\) 尾消失。 | 这个硬—软条件不同于 PC28 的软—迹上界；两者同时成立才结合已知反向界推出 \(X=0\)。 |

特别地，IHR 主稿把 \(\lim_{M\to\infty}\limsup_R\mathcal H_{q_R}(M)=0\) 明确列为**充分的额外预算**；其采用层审计对 “IHR42? 所需” 的简写在本接续中按这一严谨方向理解。因为 \(\mathcal H_q=\Delta_Z^E+\mathcal L_Z^{IHR}\) 且第二项非负，未证明它与目标 hard-minus-soft 尾零等价。

## 6. 对当前研究的可用加强和仍未支付的部分

现在可以在每个固定 \(R\) 的正可和半空间目标和完整自然 profile 下，使用已经完整证明的真实整面条件 component 展开、无缺陷 Hilbert residual 和两组 gain 积分。不必在新推导中额外假设固定实验的 \(\kappa_P=0\) 或借不受控的无限 signed-pin current 论断来补它。这是值得保留的 rigor 加强，归功同行 IHR 重构及其完整审稿、RS／HP／D／PD 已有接口。

但以下量的必要 \(R\)-一致估计仍未取得：固定源 paths 与 \(G_A^{-1}\)、全盒 complete-component tail、每个 component 的核支持和 \(L_C\) 常数、目标 supremum norm、总 precision \(Q_R\)。IHR 的尾 Cauchy–Schwarz 是固定目标下有效的真实付费；不能把“对每个固定目标先选足够大盒”交换成“对全部增长目标统一选盒”。

因此投入方向仍应是原始宏观目标下的正时间响应或目标／似然 gain 的有效比较，而非重复证明固定 profile terminal recovery。MD 的小确定性微观配置互信息界、DV 的真实空位协方差集中与校准、IHR 的固定实验完备性，各自提供不同控制量；目前没有被证明的组合把这些量转为 LR27? 或 IHR42? 的所需一致尾。

本文不新增正四点振幅结论，不把有限或平均无符号响应称为 Binder 正下限，也不扩展固定纯幂、全实网格唯一极限、全部原题矩／OS 与 Möbius 协变的已有范围。

## 7. 本次接续的边界

主稿 1—330、331—650 行；完整审稿 1—170、171—331 行；source audit 1—101 行，均实际完整读取，没有按 PASS 标签跳过证明。重构重点为正展开系数、fixed-source 密度与归一化、全盒／条件尾、平方平面权重、factor-two Hilbert identity、真实 hazard 和双 gain，以及全部限序。

没有额外抓取 FE／ID、旧失佚 IH 原稿、IHR 大型嵌套档案，亦没有重新打开 ADS／DSS primary。其已知输入按 IHR完整正文和原完整审稿的实际范围采用；本文不声称完整祖先链的新独审。源码审计的旧文优先归属已阅读并保留。

精确 cache、读取范围、canonical／新冻件可逆身份、工具中的一次 banner 标点断言修正和新 intake 冻结绑定记录在 scratch 的 plane16-late-hilbert-source-ledger.json。该断言只因主稿采用行用逗号而审稿采用行用句号，首次检查中止；修正检查匹配范围后，两个 raw body 的 exact blob 均核准，任何源文件都未改写。没有数值实验、远端写入、Forum动作、五篇冻结主稿修改或六导航编辑。
