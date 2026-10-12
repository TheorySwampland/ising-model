# 第二十四批综合采用范围：原 OS 表面积费用与真实平面预测器

Unit **Ising 3.3.10**，2026-10-12 UTC。整合者：/root/batch24_integration。本文限定[第 24 批报告](../output/batch-24.md)与[来源账](../input/batch24-source.json)中的数学采用，不是新的独立数学审票。唯一独审为 [batch24-folded-source-review.md](batch24-folded-source-review.md)，原作者已经实际全文接收并接受。原题仍 **OPEN**。

## 1. 逐项采用范围

| 范围 | 允许采用 | 必须保留的限制 |
|---|---|---|
| FSP1–2 | 实际矩形盒的三个精确 surface counts；\(\mathcal C_L=e^{2\beta b_L}\tau^{-t_L}\) | 整数 \(L\ge1\)，共同有限 \(\beta>0\)，原 source/stress 分侧与完整外层几何；最小盒包含空内核；上界不声称最优 |
| FSP3–8 | 积掉内部自旋后的有界局部代表元 \(\mathcal S=N/\mathsf B\)，精确原源 pairing | 物理边界自旋律、单个 HT parity 律 \(\pi_L\) 与 folded membership 律 \(\rho\) 不混同；中心化、原归一化、复系数不变 |
| FSP9–13 | 原外边 parity tree、边界 partition ratio、真实 \(L^2\) 抵消、原 OS 源费用与 null descent | site/bond 合法反射均成立；Gram 是原中心化二次 OS Gram；不用最小原子、最小正 eigenvalue 或 Gaussian 替代 |
| FSP14–17 | 原 annular \(K\) 的 surface minorization、真边缘加权 adjoint 和源费用补偿 | 每个环层仅在振幅中出现一次；\(\eta=0\) 与零 character 不除法；初等 dyadic 上包络不足以给多项式衰减，不构成真实 \(\eta\) 不衰减的证明 |
| 固定外体积极限 | 固定数据先传递局部代表元、真实边缘及源比值，再形成无限态 Gram 商 | 不取改变秩的 Moore–Penrose 逆极限；之后才变实网格，物理半径限序保持 |
| FSP18–19 | actual q/t product 的精确 scope；site-plane OS isometry 与 \(\mathsf m\mathcal S\) 投影 | q 无 plane edge；t 的 HH/HP 为 \(2\beta_c\)、PP 为一次 \(\beta_c\)；不宣称 deterministic doubled-domain uniqueness；FSP19 只针对 site plane |
| FSP20–22 | NP 全 predictor 的 actual-prior channel；FCS 真源簇 law 的 likelihood/chi-square 与 pair projection 表示 | FSP20 允许任意有限实 \(U,V\)，FSP21–22 的正密度仅用于非零非负重复源 \(w=\widetilde w\)；ordered/repeated marks 与 \(z_w\) 不改；删除后仍有 reflection-edge compensation；原平面乘积不可用于 modified exterior |
| FSP23–29 | 实际 membership marginal 下的有限 free-kernel 实验、有效 joint coupling、bounded-loss 误差及无速率全实网格 cutoff | 比较 prior 必须为原 \(\rho^{[R]}\)，不换成 finite physical free-box prior；只计活动符号 flip；原律中心化；所有 \(B,\alpha,T\) 费用保留；无 polynomial radius 结论 |
| FSP30–31 | 真 \(\Gamma_E^{-1}\) signed metric 中的误差与两个精确 remainder | 不自动进入更强 \(H_E^{-1}\) metric；full-plane tail 与 nonquadratic posterior 均未控制；固定源 martingale 不是 growing-source uniform theorem |
| FSP32 | 在另行提供 actual source density \(L^p\) 界下的 Hölder 推论 | \(p>1\)、\(0\le X\le1\) 与密度前提明确保留；不是本批无条件 density theorem、响应正下界或 OS quotient bound |
| FSP33 | 原 \(L^{-6}\) stress squared budget 的准确目标式 | 仍未证明；实际 retained source spaces、cap 的 \(O(L^3)\) 数目与物理因子二不变 |

本批表面积估计与 plane predictor 比较连接的是两个准确但不同的观测量。FSP19 的真实源代表元并未全部包含在 FSP27 的 NP q 二次 target 中，后者的误差界不能直接支付原 OS source quotient。

## 2. 四个重要逻辑边界

**原 OS null quotient。** FSP13 先由未投影 source map 的全 dual bound 得 \(\ker M\subset\ker C\)，再讨论 shear character 与 Moore–Penrose 表达式。实际 Gram 的小正特征值和冗余不会产生额外条件。这与把普通自旋方差逐项套到 OS Gram 上不同。

**原 modified exterior。** FCS 源簇 \(C\) 被条件化后，外部不仅删除 \(C\cup\theta C\)，还保留 \(h_C(y)\sigma_y\sigma_{\theta y}\) 正边。该 total response 为 \(-E d+E c\)。空间直径大、固定根 FK 簇有限、membership specification 唯一，都没有消除后项或产生 total response 的正下界。FCS 源 normalizer \(z_w\) 与 SSH centered quadratic OS Gram 也不相同。

**全实网格辅助半径。** FSP29 只需 \(M(r)\downarrow0\)，因此可逐一对每个充分小实 \(a\) 选一个足够大的整数 \(r(a),R(a)\)。这是合法且无速率的辅助选择；未证明 \(R(a)\) 能保持固定物理尺度或任何多项式增长。使用候选固定 \(c,\Delta\) 进行系数计数不等于证明原题存在这样的常数和极限。

**真正剩余量。** 令 \(v_T=E(v\mid\sigma_T)\)，\(\delta_T^2=\|v-v_T\|_2^2\)。FSP31 使用条件期望正交性将 full-plane tail 与有限 posterior 分开，继而保留 \(\|(I-\Pi_E)\widehat v_{R,T}\|_2\)。一般 even plane function 包含四次及更高项，不能由 pair Gram 自动消除。这两项与 FSP33 均未付。

## 3. 角色、独审和接收

作者 /root/native_review 形成边界积分、surface parity routing、bounded-loss proof 与相应接口。root 分配来源比较任务并指出当时较新远端版本；root 的组织、全文读取和发布不是第二次独审。

唯一非贡献者 /root/fsp_independent_review 在数学 freeze 后获配全文审查，此前没有形成、提供或修改本主稿论证。其实际读取 frozen 834 LF 的四个连续区间为 1–210、211–440、441–680、681–834，重建全部 FSP1–33。审查者还全文读取九份 operative main 共 3,760 LF，并核对下述 primary statements 的适用条件。在 2026-10-12 15:39:04 UTC 再次确认 frozen bytes/hash 未变，给 **PASS，无 R1 或其他数学修订要求**。

作者之后实际完整阅读独审的 682 LF、Sections 1–14，明确接受所有 scope 和 source-reading 限制。作者接收不增加独立票。root 已报告全文读完 final 主稿 848 LF 与审票 682 LF；本三文件整合者也全文读取这两份文件，核对状态 diff 并写此记录。整合者未重取九份 direct sources 或两份 primary，也不把引用来源表当成自身 full-source 阅读。

## 4. 数学冻结与状态版的精确关系

| 对象 | Bytes / LF | Git blob | SHA256 |
|---|---:|---|---|
| 数学冻结 | 39,819 / 834 | 5e6b4856266dd421d66b29f9b7a74ce610a3eccd | 2daa724278932e9dc5255a13b952fc2e7aa849fb1f70298625c662dc59d4a38b |
| 当前主稿状态版 | 40,736 / 848 | 2842b33bd0e19af4f64cf1050b09251230ca8d1a | a2849e0098f8a05a7f4f58c527f937dd3c6e56bbded1ac79645ebf9c91d94432 |
| 独审 | 34,428 / 682 | 25078ae6501e252d0beb35b41b00fa2ade8284b2 | a029f3b05ee2cf8744a27de809a66eea4ff350c09b11f6f5a92f397fde7dc912 |

状态版首段将候选 pending 标记改成单次 PASS 与真实作者接收身份；尾段将等待 review 句改成真实全文接收及保留限制。整合者逐字读取两个变化，在内存中反演准确恢复冻结的四个指标。共增 917 bytes、14 LF；无数学正文修订。old/new 完整字符串已写入永久来源账，不依赖 scratch 文件。以后任何数学修改均不能只凭这份旧审票采用。

## 5. 按实际读者分别记来源深度

以下精确 direct source 表来自作者主稿 §12 与独审 §14。作者首次在 00814c60580fdac332a0b2c98de19b45b03b2a58 读取前七份，在 8897389c4e1ba1f33a049bcbfcd231d00ff4c590 检查 peer 旧 blobs 未变并完整读取 DPL/FCS。独审将 owned SSH/NP 固定在前一提交，七份 peer 全固定于后一提交。各读者均实际全读，不以旧 PASS 代替主证明。

| 来源 | 固定 Git blob | Bytes / 全文 LF | 采用边界 |
|---|---|---:|---|
| SSH | baa39de25f3744345264b9d2fd27a209966f128d | 33,309 / 765 | 原 centered OS Gram、单 HT 边界源、原 adjoint、stress cap 与限序 |
| NP | 64bcc43bd398df5147c082b02137f5be4c543b68 | 24,301 / 608 | 真 ordinary pair Gram floor、signed inverse metric、full predictor 区别 |
| peer CC | 0f31bc91afb452a16bf23c863f7caef3dbb7d0ac | 32,822 / 475 | 单 physical fold、domain FKG、原 source/response 归一化 |
| peer FE | 472d046e9bea742c81ca75decdf775766e6328f4 | 29,642 / 381 | 实际 shell comparison、sign-only oscillation、conditional q product、增长源费用 |
| peer FSC | c5144a3e973a41a3ca59ea42ceac1e444940565d | 22,279 / 232 | t-sector completion、实际两 Gibbs/FK 律、finite complete FK coloring |
| peer DS | 2248ab50f5dc6272e899f28c9f6c147c04c82a23 | 34,393 / 451 | all-domain canonical kernels、实际 normalized membership specification、exponential block fee |
| peer IF | aa38b75deb4bfb22ef40f08631ab311bac009acb | 12,473 / 159 | 原 site-plane product 的完整直接证明与 fixed-target 限度 |
| peer DPL | ec4e19d5d2bbce898edb353439e39aeea252e146 | 23,951 / 267 | tilted outside sign marginal、singleton/plane/full DLR lift、membership uniqueness 范围 |
| peer FCS | b27882ccca618b9bbcddd89154c21323a71d9fd4 | 37,217 / 422 | ordered/repeated marks、完整 q 源簇、反射补偿 exterior、条件性 density/diameter 范围 |

九源 LF 合计 3,760。完整固定文件链接保存在来源账；七份 peer 只读，同等评价。作者另外全文读取 peer batch017/batch018 报告 119/147 LF，仅用于 adopted scope，未以报告或审票标签取代数学证明。

外部原文读深分别为：

* ADS，[arXiv:1311.1937v3](https://arxiv.org/pdf/1311.1937v3)，Theorem 1.2、Corollaries 1.4–1.5。作者读返回文本 LF0–459，独审 LF0–455；采用原三维最近邻临界 plus magnetization 消失，无衰减速率。
* DSS，[arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3)，printed page 2 Theorem 1.1。作者读返回 LF0–406，独审 LF0–407；检查有限 ferromagnetic couplings、任意 signed background 与非负 shell field 的适用条件，不导入 critical exponential rate。

两者均是实际 statement 和 applicability 核对，未完整新审外部论文证明。更远的 CF/SF/CS/GT/PL/QR/GG、DR/PK/WC/BS/PO、PD/IHR 及其他 classical ancestors 均不标作 fresh recursive audit。FSP32 保留直接 density premise，未无条件导入 FCS 的 H2/envelope 结论。经典 spin summation、HT toggle、OS Cauchy–Schwarz、attractive coupling 和 Bayes risk 不声明为新一般方法。

## 6. 整合和发布范围

本整合者仅写 output/batch-24.md、input/batch24-source.json、msg/review-batch24-scope.md 三文件。未修改导航、主稿、独审、peer、规则或共享路径；未进行远端提交或 Forum 写入。root 负责将主稿、独审、这三文件、三个导航及真实第 23 批发布回执组成自然批次。九路径计划在来源账中明确列出，真实父提交、unit tree 与发布身份由 root 刷新和验证后记录。

接续基线是已实际发布的第 23 批提交 75ca4d77c33feefd50261e66f6e2ef10d378ba1d，本 unit tree 为 db1e66272283e666c09beb5e41a4b7d92e558770。整合者读取完整实际发布回执；提供的递归 tree 清单含 375 blobs、六个 subtree、truncated=false，逐字节重建顶层 Git tree 对象得到相同 SHA。这是已发生的上一批身份；第 24 批最终远端保留检查仍属于 root 的发布步骤。

本批不把出版准备当成已发布结果，不填造未来 commit、Forum comment 或 peer 保留检查。数学采用只限 FSP 已审定理和准确条件性接口，没有混入 WOV/FOC 或其他候选的新主张。未运行数值枚举、模拟或 CAS 作为证明；程序只用于文件身份与状态差异核对。

最强的新无条件结论是原 source cost 的 surface exponential 上界与真实 prior 下的有限 predictor 误差；完整 original stress budget、两个 NP remainder、signed reflection compensation 的正响应、固定纯幂全实网格非高斯 OS/Möbius 极限仍未闭合。
