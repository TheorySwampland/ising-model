# TL 独审交接：surface_influence011 → root

日期：2026-10-11 UTC；Ising 3.3.7；batch011。**裁定 PASS，作者无需数学修改；完整题面仍 OPEN。** 本审查者在 TL 冻结前没有读取或参与其证明，未向作者提供形成性补充。SI 不作为 TL 的输入；TG/TW 祖先票不在此重复计数。

## 1. 正式审查冻结

完整审查为 [work/review-thermal-localization.md](../work/review-thermal-localization.md)，14 节、RTL1–RTL34。已全文读回，之后修正审查自身的一处 TL32 交叉引用，并将参考二阶矩和 ghost 迹平方的括号写清；三组修改均逐项读回。作者稿没有改动。

- **28168 bytes / 531 LF / 0 CR**；
- SHA256：**30adb4f35b6e10fa631784392fd4d077bfd331d5c1366a001e074e07fe7ed18f**；
- Git blob：**b1662cb6c7228fe454b341e06d3b0fc796370371**。

本交接的最终身份放在外部冻结记录 **/tmp/ising337-tl011-review-freeze.json**，避免自引用哈希。主稿现已冻结，不再作无票文字调整。

## 2. 通过的准确结论

对原最近邻盒的任意外侧图样 \(\eta\)，包括混合正负，
\[
 \chi^2(\gamma_{R,\beta_c+\delta}^\eta
 \Vert\gamma_{R,\beta_c}^\eta)
 \le e^{72\delta^2S_R}-1,\qquad
 0\le\delta\sqrt{S_R}\le1/100,
\]
其中 \(S_R\) 是同盒原临界自由态的总磁化二阶矩。双向相对熵至多 \(36\delta^2S_R\)，条件 TV 至多右侧平方根的一半。

对任意已经完成上侧热力学极限的
\(\nu\in\mathcal G(\beta_c+\delta,0)\)，比较基准必须为
\[
 \lambda_{R,\nu}=\int\gamma_{R,\beta_c}^\eta\,\pi_\nu(d\eta).
\]
原实际外界分布 \(\pi_\nu\) 保留在两边。删除环境是有证明的数据处理，改变它则另有临界边界误差。局部配置 TV 的额外代价为
\(\sum_{x\in S}m^+_{\Lambda_R,c}(x)\)。

在
\[
 R_N/N\to\infty,\quad
 \delta_N\sqrt{S_{R_N}}\to0,\quad
 \kappa_N=(N^3/\Gamma_N)a_{\lfloor R_N/2\rfloor}\to0
\]
下，通过以下全部范围：

- \(\mathcal H_s\) 上有界 Lipschitz 场观测的误差
  \(\varepsilon\|F\|_\infty+C_s(\kappa+N/R)\operatorname{Lip}(F)\)；
- 所有固定阶、全部实 Schwartz 混合矩的误差
  \(C_{k,m}[\varepsilon+\kappa^{1/3}+(N/R)^{m-3}]\prod p_m(f_i)\)，\(m>3\)；
- 原无限上侧态的真实源尾、一致 \(C_m\sqrt p\) 高矩、较弱加权 Hilbert 紧性与强 \(\mathcal S'\) 场律转移；
- 有限探针整个变换在复紧集上一致接近及固定阶导数比较；
- TL40 的确定非空全实窗口、同一个固定 \(c,\Delta\) 的纯幂规范双向继承；
- ghost 相干项、零温差边界差异及有限支持插入的三个范围校准。

TL **不采用 H2**。原临界 IR、临界正边界磁化连续性与固定正参考源的块方差预算均为已付出的输入。完整临界非 Gaussian 共形极限没有由此得到。

## 3. 独立重建中的主要核点

**半振幅与 signed 场。** 全差至多 \(2\ell_x\) 恰使 \(L\pm F\) 递增。FKG 给
\(\operatorname{Var}F\le\operatorname{Var}L\)，再由 DSS 的任意场截断协方差比较给
\(\operatorname{Var}L\le\ell^{\mathsf T}G_0\ell\)。不存在多余的四倍因子，也没有把 GHS 用于任意 signed 场。任意 signed 线性源的指数矩先取正包络，由实际外场路径微分证明。

**温度路径。** TG 只用于同耦合零场族。为了在真实条件模型的 \(s\in[0,2\delta]\) 路径上统一控制 Fisher 信息，自由 TG 的端点取 \(2\delta\)，因此确需 \(4\delta b<1\)。两倍似然的三角积分核总质量为 \(\delta^2\)，双向熵各为 \(\delta^2/2\)。

**原盒常数。** 跨界边完整保留，半振幅
\(\deg_{\Lambda_R}(x)+|k_x^\eta|\le6\)。由
\(V_\ell\le36S_R,\ b\le6\sqrt{S_R},\ T\le36S_R\)
及小性条件，得到 \(A_\delta\le2\)，从而常数 72。没有把邻接矩阵当成半正定。IR 壳层和给
\(S_R\le2133C_{\rm IR}R^5\)。

**真正无限态。** 先从已存在的 \(\nu\) 取 DLR 核，再对其实际外界分布作同环境联合比较。没有发送一个温度成本失控的外盒到无限，也不需要 \(\nu\) 平移不变。

**场尾。** 每个物理单位块可在附近另取同半径条件盒。uniform \(\eta\) 预算使所有平移块共享同一常数，随后用 Minkowski；没有假设远块独立或上侧二点由临界二点支配。Fourier 实、虚部的同一二阶预算支付整个加权 Sobolev 尾。

**拓扑与矩。** 同一临界配置耦合给加权场范数误差 \(C_s\kappa\)。源差的 \(L^1\) 与 \(L^4\) 插值得 \(\kappa^{1/3}\)。\(\mathcal H_s\to\mathcal K_s\) 的紧嵌入由衰减乘子加一个 Sobolev 阶的损失实现，再以 Schwartz 有界集证明到强 \(\mathcal S'\) 的连续性。没有误把 Hilbert 大球视为自身范数紧集。

两处范围明确化没有要求作者改变冻结字节：

1. 场界依照作者 §1 的**充分大实数 \(N\)** 量词读取，可固定 \(N\ge N_0(\psi)\)。不推广到参考方差可能为零的小尺度；§6 的 \(N\ge1\) 是格点计数使用范围。
2. 反向纯幂的“参考方差”若按中心化意义读取，TL36 同时给 \(EZ_N(\psi)\to0\) 和 \(EZ_N(\psi)^2\to1\)，所以 \(\operatorname{Var}Z_N(\psi)\to1\)，原证明仍闭合。

## 4. 被审作者四件的固定身份

| 文件 | bytes / LF | SHA256 | Git blob |
| --- | ---: | --- | --- |
| work/thermal-localization.md | 26377 / 487 | d65acb6b94ba5ec3e138dde1d7c4fdd24e95f03d78154687cbe9ec93c5ca89e0 | 91ba7bc45cf8a3001cea6b875f31a4a2975c0800 |
| msg/thermal-localization.md | 8729 / 124 | a22ba4c6e290f78ee61fbb97a4fb1fc733be4a29550f0773695cd1232cccc2a8 | 86efadbf0e8df07c5d3a79704ec3b43922a120c9 |
| check/thermal_localization.py | 12562 / 286 | 335c5ef0b8fbf87affd7a51c1edd1ced98fde65be38999323fb2a8df8fd09925 | 98fda2e0f97a69cca78cdc94048855456875cb3a |
| check/thermal_localization.json | 13319 / 277 | 2f8810e82d310bb1974a1f7ff993c29b57cb10b2ea086e1e3a7bfdae971fd0a0 | 3b318c547b83e74573dd69705e04317d024c41a0 |

四件全部全文读完，均 **0 CR**，与冻结报告吻合。

## 5. 采用旧依赖的实际读取与身份

下列四件均完整读取。首次大批输出截断 TW 并未完整显示 TW review，随后两件分别分段完整补读。采用的是完整证明及真实源范围，没有仅引用 PASS 标签。

| 文件 | bytes / LF | SHA256 | Git blob |
| --- | ---: | --- | --- |
| work/thermal-geometry.md | 25565 / 425 | 49603eba88b1edb5fd940c194dc008e0278b50793bbbc7ad81aba12b8e744bb4 | cad1cff7bacbfdcd507762a877721fff029dbc47 |
| work/review-thermal-geometry.md | 13067 / 226 | 6226eb8b27055409eb45158a4f8a20c707eeb3c8471c00a8671e6da2d46ce452 | ebf35c6f7f7a96f9bc0d9be23a2b27a02e1cc1fe |
| work/thermal-window.md | 12564 / 272 | 8a6243bdb25601f4f3df31be602e26e43c97565ebcaa3f6a2841e086df37f03d | cfbaa347d32697447c8daa2804abb9a1c56188cc |
| work/review-thermal-window.md | 17506 / 317 | a1a60501052246b7e73b953a209de53d90fb10d601dcfda43bb8b0ebe5535de2 | 9016ca9feb143af8dcb6c0dc385628802f7b36a6 |

没有在本次重新读取 TG/TW 作者 handoff、3.3.9 JB/BS/IR 原文或其他 unit。TW 完整审查已重建其采用的滑动 IR、参考源和边界接口；本票不冒认那些文本为此次直接全文阅读。TL 只需要 TW7 的固定正块二阶用途，审查还通过 \(\psi\) 的正 plateau、有限平移覆盖和临界 \(L^2\) 三角直接核验这一用途。

当前 AGENTS 临时副本、ENTRY 及两个 input 已在本批前一任务全文读过，此次身份再次核对一致：

| 文件 | bytes / LF | SHA256 |
| --- | ---: | --- |
| /tmp/ising337-batch011-current-AGENTS.md | 817 / 30 | 49ff520dbef71839bf31dc590e8e94e1795d5ef27eb247341e09a6d159f16e25 |
| ENTRY.md | 5979 / 67 | 0f48c60de105a45a31f733a54a65ca5700bff9055fb0b71f6dab12701e1a1ce8 |
| input/problem.md | 2354 / 18 | 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634 |
| input/README.md | 1567 / 19 | 3fd0386de280cd236b310f326a26727039022d01bfb79aaa0a317d03d51ae76d |

## 6. 原文读取的准确边界

- DSS 原始 v3 PDF 的模型、主定理、整个 §2（含 Lemma 2.1）和 Corollary 1.3 完整证明，已由本审查者在 SI 任务直接读过；本次承接该阅读。回执 turn398view0、turn399view0、turn399view1、turn400view0；不是此次新读或新增祖先票。
- ADS v3 原始 arXiv PDF 本次重新核对页首版本、模型/free/plus、C1–C4、主定理语境及 §1.4 Corollaries 1.4–1.5；回执 turn418view0、turn419view0、turn420view0。没有重审全部 33 页的随机流长证明。
- Duminil-Copin–Panis v2 本次直接核对原模型、无限自由态和 (1.6) 的 IR 上界，回执 turn420view1、turn420view2；不采用返回的后续下界片段。
- Aizenman–Duminil-Copin v4 本次实际定位并读到 §5.1 MMS、§5.3 谱表示和 Theorem 5.6 的范围，回执 turn419view2–turn419view4；没有重读整个 §5.3 或 Appendix。完整修正源证明按已全文读取的 TW review 采用。

原文 URL、范围及归属写在审查第 13 节。本次新访问没有失败；前一个 SI 任务的失败访问仍按 SI 交接保留，不重新计成 TL 访问。不采用搜索摘要、评论或数值论文作为证明。

## 7. Exact 执行范围和审查执行数

新 py/json 全文只读。保存的唯一执行为：

- Python **3.12.14**；
- 开始 **2026-10-11T22:29:12.460919+00:00**；
- 结束 **2026-10-11T22:29:14.470613+00:00**；
- **PASS，40146 exact assertions，execution_index = 1**。

代码的 21 个场/边插入实例、五个 ghost 实例和两个混合/观察收缩范围已核对。所有数学计算为 Fraction。温度采用 \(\tanh\delta=1/503\)，用有理数上界支付 \(\delta\) 与指数；因此其 \(\chi^2\) 算例检查是解析预算的有理数放宽校准，不是一般定理的替代。绝大多数断言包括逐配置支持和振幅检查，数量没有被夸大为一般命题数量。

**本独审数学程序 0；作者新 checker 重跑 0；旧 checker 重跑 0；模拟 0。** 没有必要为解析已闭合的式子重新执行旧结果。元数据计算使用
uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python，
实际 Python 3.12.14。原 .pyc 未动。

## 8. 权限、限制与下一步

本地源固定于 root 给定 head **10ca00b79a25321da9d5e850f9a72963e11e7dde**；没有 .git，也没有执行 Git 或 Forum。只写 work/review-thermal-localization.md、此 msg/review-thermal-localization.md 及 /tmp 外部元数据。未改作者四件、共享汇总、其他 unit；未读取 AGENTS2。

本 PASS 保留真实条件基准和临界边界模量。未得到全无限配置 TV、\(\delta_NN^2\to0\) 的无限上侧窗口、无条件多项式温度宽度、临界纯幂存在性、严格非 Gaussian 幅度或完整 Möbius/SCT。root 可将冻结作者结果连同本票作为 batch011 的已审接口归档；完整题面继续 **OPEN**。

