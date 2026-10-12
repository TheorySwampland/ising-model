# TG-author-v1 的完整独立非作者数学审查

Ising 3.3.5。审查者：`/root/review_source_defect`。日期：2026-10-12 UTC。对象为 `TG-author-v1` 冻结正文及其来源、冻结和诊断身份；此文件是新的 scratch 审查记录，不是数学正文、作者接收、批次采用记录或发布收据。

## 1. 结论、角色及票数

**PASS：本审查覆盖冻结正文全部 528 LF、TG1–TG46、全部无编号论证与推论，以及其来源和明确的采用边界；没有必须修订项。可计一张新的 TG 独立非作者数学审票。**

作者是 `/root/review_sixth_curvature`；root 的原始分量/Gram 保留及拼接讨论属于作者侧指导。审查者没有参与 TG 的提议、推导或写作。本轮对 AC 适用域提出的核对问题，最终通过完整既有证明逐步核清：这是对冻结稿既有量词和依赖的审查，不是为 TG 新增证明路线或作者贡献。

通过的内容是：任意有限铁磁图上的单个重复根逃逸事件比较；边、三角形基块上的完整原电流分量次概率比较及其单顶点拼接闭合；在所得图类上，原完整源混合、固定删除矩阵、原 current Gram、真实共同输出似然质量和指定初始费用的传播；以及所述 AC 收缩推论。一般较大二连通块、移动后验第四张量费用和三维原目标不在本次已证结论内。

本票不增加 RP、GL、DC、AC、MC、DSS、CJN 或其他旧依赖的独立票。既往审过的 CHD/CHU 不是 TG 的证明前提；不以审查者熟悉它们为 TG 补证。作者全文接收本审查应另存，作者读回和 root 接收均不是新增非作者票。

## 2. 被审冻结对象的精确身份

以下是本轮实际读取并计算的身份；正文没有修订，仍为 `TG-author-v1`。表中 LF 指字节中的换行符数量，不按屏幕折行计数。

| 对象，均在 `original_average_extension_research/` | bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| `triangle-block-current-domination.md` | 30,956 / 528 | `7cf9f21f99c166ccc5096eda6752857f90e7c076c0483ca816e8fb0877b5484f` | `c78de06b3c39c4261075b62ac9912fb92f8b5626` |
| `triangle-block-current-domination-source.json` | 12,837 / 226 | `c77994f61e5fa28ae6e1fd0b9d47d23c633573fa3761f56ea5ffd227eeb97253` | `98f481b3cc49aed26b48e93d3c79afab4345db10` |
| `triangle-block-current-domination-author-freeze.json` | 6,250 / 112 | `ee2be705a6f163a648908e1f6455a1f5c520adce966ec652d513c4b82e8a1f4c` | `9d0ba518dba33d7f37af71c74b589c06cb1fcf23` |
| `triangle-block-diagnostic-record.json` | 3,412 / 65 | `5dd9fe30d3fe535eeb0da5472f133401b6b76c5dc9af675556842c239c6f9c57` | `a8b875960472a0dbf6eebbbe8863566f04db0d5e` |
| `prepare-tg-provenance.py` | 13,191 / 198 | `4d0ec80da18e012a52079fb3735d1a1bb333b580e86cbb46fc66872c41483e0c` | `0effa38825d485d3a3540446b72dfe27fa17d21d` |
| `explore_cluster_tilt.py` | 6,620 / 158 | `c5b334a94daf9fc3e552f65a0e206a9cac3da156e676712e5bdbf6e88d368e49` | `b034d2ab04d85e9544ce4f0a1b91c2048f0179c0` |
| `explore_cluster_tilt_larger.py` | 2,926 / 58 | `8ee36fcb0722cd0297e070d12d678f5c10616813fe4702294f9283b88081af13` | `f185c7ee563d648b79fe9f618ca28b7225d034c8` |
| `explore-cluster-tilt-stdout.jsonl` | 90 / 1 | `d82d5153b70902a039f39537cb822abdafb49cb51671f28b777fcf3d2ee61f9b` | `681f0e4baf6e18d891605c0b6dddd0459f431545` |
| `explore-cluster-tilt-larger-stdout.jsonl` | 112 / 2 | `e9d8f5622caba49f5c07b24894ed4f890deaf4aca86e34a0058e2edfed468fd2` | `81065a5a6c9a9cf93e02ab1629497e7444b49011` |

作者 freeze 的八件对象绑定与实际字节相符；freeze 自身另行核身份。其冻结前时钟记录 `2026-10-12 09:54:17 UTC` 和“独立审票待完成”的状态是作者冻结时的历史事实，不能把本审查倒写成冻结前已存在的票。

## 3. 实际阅读范围和继承前提

本轮连续审查完整读了 root `AGENTS.md`，31 LF；没有读 `AGENTS2`。root guide 的实际 SHA256 为 `146f5a47e93f9dd0211e0f20a4b670cbebf694ac12c00a6583cb0f1156fcb333`，818 bytes，Git blob `2307fb700e652810a5d9f9ca85c3753a826bf24f`。

本轮完整读 TG 正文 1–528、source 1–226、freeze 1–112、诊断记录 1–65；完整读两个诊断脚本 1–158、1–58、两份 stdout 的全部 1 / 2 LF 和 provenance 脚本 1–198。正文最后又分 1–180、181–365、366–528 读回，以实际冻结稿为准。本轮没有执行这些数学诊断程序，没有新增抽样、浮点扫描或数值证书。

| 依赖 | 本审查者的实际正文阅读范围 | 本次采用方式 |
|---|---|---|
| RP，`root-pair-posterior-budget.md` | 本轮完整 1–267 LF | 核对完整原分量、外域平方、RP1–3 张量/Gram、RP3–5 实际似然接口；NL/NW 祖先身份所代表的有限原电流恒等式仍是明确继承前提 |
| DC，`gram-deletion-covariance-fee.md` | 本轮完整 1–154 LF | 核对 DC5–7 的量词、常数和原 Gram；本轮不重新审 HM/GM 及 CJN 原始高阶不等式证明 |
| AC-v2，`actual-pair-score-contraction-v2.md` | 本轮完整 1–431 LF，重点 AC7–19 又实际重读 | 完整检查本稿所用曲率、entrywise resolvent、原双和收缩与散度；旧 AC 票不增加 |
| GL，`gram-likelihood-forest-payment.md` | 本轮新读 1–105 LF；全稿曾在本连续工作链较早审查中读过 | 本轮核原实际密度与 Gram 记号；旧森林结论只作背景，TG 自行证明边基块和原电流拼接 |
| MC，`mass-curl-likelihood-interface.md` | 本轮核身份；此前已完整审过 408 LF 并出具独审 | 仅定位旧一般图条件接口及未证边界，本轮不重新声称全读 MC，不使用 MC9 为 TG 前提 |
| DSS 官方 v3 | 本轮直接打开官方 HTML，返回 0–161 行；其中模型及定理/推论 48–81 行完整读取 | 继承 Theorem 1.1 与 Corollary 1.3；没有声称完整重读或重证 DSS 全文证明 |
| Aizenman Appendix C、correction | 本审查未新读相关正文/完整修正公式 | source 中作者的访问历史只按历史核对，全部排除为 TG 数学前提 |
| CHD、CHU、CA、TP 等新旧包 | 本次 TG 未调用 | 不把它们引入 TG 的证明链 |

内部文件实际 bytes / LF / SHA256 / Git 与 canonical 的关系如下，均作了只读身份核对。前三个本地 cache 恰比 canonical 多一个终端 LF；不把 cache 的哈希冒充远端原 blob。

| 依赖 | 实际 cache bytes / LF；SHA256；Git blob | canonical bytes；SHA256；Git blob |
|---|---|---|
| RP | 15,924 / 267；`1db743cfe0728db9cf90b8f0cd2cf3f209285f8293bb4f354144a8b7dfab4522`；`27a05bdaafafd6ee72c9e401e6d8c465f30edc1a` | 15,923；`58a07c1d99e17b5ab0afa396c79b827fa08987cefa3ac94c9b82f77ca62c5bcf`；`016dbf0d0bddadbda6910aa0f24852657732f497` |
| GL | 21,138 / 331；`2d4fcb63a4e3d35714ab5a4a66abdc50dfd18317ccd1db7c1e9fc039eb3aaa70`；`2eba53a39e7cfeb65d7c9bfd7dff624fc635de0b` | 21,137；`dc9e2fcbc454e4f38090eb37d77bf210d470fa53bd3bd6ee7408d2e7a7a6d5c2`；`3fbd1217a482f7cbcdcbcf95e5a30b98ee68906b` |
| DC | 9,802 / 154；`ba60668197bb01a5d7296dec1db29d944b7eb3fabd23807cbdb331e4670fd129`；`5be051823c055845dfde726d6a2f99f5968196ac` | 9,801；`e11771d63b5d502a4e991028a33268e1ad06250091d52770a6f098c48e4891fb`；`bc23af8ab7624d2dcd305065830ca404554a6f73` |
| AC-v2 | 21,578 / 431；`4d0f85b02f5d723ef4ae915b8c8581fd2061c619daf3420f0f2aa3f46d450030`；`2f6aa32af5e703565a1f52d4289a52457f8b2341` | 与实际 cache 逐字相同 |
| MC | 18,005 / 408；`56e7af73395f242df954f30fa9e7b7b1423c5c630826563c02b429c9e0eab0a8`；`e821fff6a3d7b041b8aca91b6af6fc36631125f3` | 与实际 cache 逐字相同 |

canonical 元数据来自实际完整解析的 `batch42/baseline.json`：217,786 bytes / 5,394 LF，SHA256 `a77155d59a5bda085b3eb650608cbcb18bb2b7924ab8be5c812cd244d615085a`，Git blob `bcffd666cc55939a415b42924800499c751131ac`；其不可变 commit 为 `3ae914283f6720581d07a0b283e8fe022e4ff2f6`。这是指定旧基线中的身份核对，不是最新 main 全树/同行证明亲读或本次发布确认。

DSS 的直接官方来源是 [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3)，Theorem 1.1 的场增量比较及 Corollary 1.3 的任意实场协方差上界。TG 的归一化 \(2^{-|A|}\) 与原文分区函数只差场无关常数，磁化、协方差和本次积分均不受影响。原定理允许的模型足以覆盖所有本稿有限诱导铁磁图及有限有符号基场。该外部定理的正确性是显式前提，不能由本次有限算式核对宣称重新证明。

## 4. TG1–TG5：原电流、端点及次概率量词

TG1 的有限 \(J_e\ge0\)、诱导域、有限实场、空域 \(Z=1\) 一致。按 \(2^{-|A|}\) 约定展开高温/随机电流后，真空源的总权恰为 \(Z_A(0)\)，源 \(\{x\}\triangle\{k\}\) 的总权为 \(Z_A(0)G_{xk}\)，没有额外 \(2^{|A|}\) 因子。

TG2 所取 \(W_{xk}(C)\) 是两条原电流的完整并分量，第一条的奇源和第二条的真空通道都保留；两条外部真空配分函数给 \(Z_{V\setminus C}(0)^2\)。当 \(x=k\) 时奇源抵消但标记根不消失，故 \(W_{kk}(\{k\})=1\)。零耦合只使正电流权为零，不破坏有限正权分解。

TG3 的两条等式依照 RP/NL 的原有限 polarized covariance identity 继承，而不是把待证的 marked domination 当成前提。任意有符号场上的 \(R_C^2\) 使用同一给定集合的原外域。若 \(G_{xk}=0\)，原系数非负且总和为零，所以每个 raw channel 都为零；不构造无定义的归一化。

TG4 的归一化 \(Q_{xk}=\widehat Q_{xk}/G_{xk}\) 只在正端点相关时形成。倾斜后的总质量为 \(\operatorname{Cov}_h(\sigma_x,\sigma_k)/G_{xk}\)，一般小于一；非负 increasing marks 的比较不能在事后除以该质量。有限偏序上的层析展开足以把所有 upsets 的比较扩展到全部非负递增函数。

TG5 分别用 DSS 完整场增量定理和协方差推论。后者加上铁磁 FKG 给非负性及总质量界；前者在 TG7 有不可省略的使用。本稿没有把一般有符号场的缩放称为单调过程。

## 5. TG6–TG11：任意有限图的单个 root-escape 事件

记 \(D=V\setminus\{v\}\)、\(L=\log Z_D\)、非负方向 \(b_i=J_{vi}\)。TG6 的 \(\lambda,\Delta_b\) 定义以及空域约定均一致。令 \(F(s)=L(u+sb)+L(u-sb)-2L(u)\)，则

\[
F'(s)=\sum_i b_i[m_i(u+sb)-m_i(u-sb)],\qquad F(0)=0.
\]

积分得到 TG7 首等式，没有缺少二倍因子。对每个 \(s\ge0\) 用 DSS Theorem 1.1 的增量 \(sb\ge0\)，再乘非负 \(b_i\) 并求和积分，得到 \(\Delta_b(u)\le\Delta_b(0)\)。对数配分函数凸性给 \(\Delta_b(u)\ge0\)；协方差单点上界本身没有被用来代替上述完整增量定理。

直接求根自旋的两项和给

\[
Z_V(h)=\tfrac12\{e^{h_v}Z_D(u+b)+e^{-h_v}Z_D(u-b)\}
=\alpha(u)\cosh(h_v+\lambda(u)).
\]

所以 TG8 的方差是 \(\operatorname{sech}^2(h_v+\lambda)\)。TG9 的 singleton raw mass 和倾斜后质量分别为 \(Z_D(0)^2/Z_V(0)^2\) 与 \(Z_D(u)^2/Z_V(h)^2\)，原外域平方未漏掉。

从总方差减去 singleton 得
\(\operatorname{sech}^2(h_v+\lambda)[1-e^{-\Delta_b(u)}]\)。
两因子非负，分别用 \(\operatorname{sech}^2\le1\) 与 TG7 即得 TG10。零场自旋翻转给 \(\lambda(0)=0\)，也给零场右端的原逃逸概率。\(b=0\)、空域和孤立根都给零逃逸质量，不出现极限除法。

这确是任意有限图上的一个 up-set \(C\ne\{v\}\)，没有穷尽一般图全部 increasing events。TG11 由零场各自旋均值零及 Jensen 得 \(\zeta_V(h)\ge1\)，从而全分量 \(R_V^2\le1\)；不要求 \(h\) 各坐标同号，也不要求 \(\zeta\) 的域单调性。

## 6. TG12–TG18 及三角形全部 upsets

TG12–13 的 \(a,b,c\in[0,1)\)、\(d=1+abc>0\)、\(Z_V(0)=\cosh J_{01}\cosh J_{02}\cosh J_{12}d\) 与 \(G_{01}=(a+bc)/d\) 由三角形有限高温展开直接得到。

不同端点 \(0,1\) 的可能分量只有 \(\{0,1\}\) 与 \(V\)。比较全分量用 TG11，比较整个 support 的总质量用 TG3/TG5，已穷尽该二点链。零端点相关按 raw mass 全零处理。

对于重复根 0，我重算了 TG14–15 全四项。singleton 的外域为边 12；大小二的根分量要求两条偶电流并集非空，权为 \(\cosh^2J-1=\sinh^2J\)。所得前三项分别是
\((1-a^2)(1-b^2)/d^2\)、\(a^2(1-b^2)(1-c^2)/d^2\)、\(b^2(1-a^2)(1-c^2)/d^2\)。由总质量一取剩余项，展开分子恰为
\(a^2b^2+a^2c^2+b^2c^2+2abc-a^2b^2c^2\)。
这是两条原真空电流的分量，不是一个单电流 odd cluster。

TG16 的大小二不同端点权使用 \(\sinh J_{01}\cosh J_{01}\)。因此
\(v_{01}=a(1-b^2)(1-c^2)/d^2\)，
\(v_V=G_{01}-v_{01}=[bc(1+a^2)+a(b^2+c^2)]/d^2\)，且 \(p_{01}=av_{01}\)。TG17 的差独立展开为

\[
p_V-av_V=\frac{bc(1-a^2)(a+bc)}{d^2}\ge0.
\]

于是邻居事件 \(1\in C\) 的整个倾斜质量是
\(a\,\operatorname{Cov}_h(\sigma_0,\sigma_1)+\beta_{01}\zeta_V(h)^{-2}\)。
两个系数非负，DSS 和 TG11 分别支付后得到原事件概率。交换 1、2 同样成立。没有除以 \(a,b,c\)，故零耦合边界包含在同一个证明中。

四个根集合形成菱形偏序，其非空 upsets 恰好五个：仅全分量；包含邻居 1；包含邻居 2；非 singleton；全部根集合。分别由 TG11、TG18、交换的 TG18、TG10、总方差至多一证明。空事件平凡，层析给全部非负递增函数。即使某些系数为零，仍可在这同一四点偏序检查，零权不会产生未覆盖的事件。

单边的重复端点有两点链、不同端点只可能全分量；单点图倾斜质量 \(\operatorname{sech}^2h\le1\)。这些未编号基块论证完整，故 gluing 的初始输入不是数值猜测。

## 7. TG19–TG23：单顶点拼接的电流与真实场因子

两图只共享 \(v\)，没有额外跨边。若第一电流两个源都在 \(V_1\)，其在 \(V_2\setminus\{v\}\) 的各点均偶；奇点总数为偶迫使该部分的 \(v\) 也偶，因此在 \(V_2\) 是真空，在 \(V_1\) 保留原源。跨侧两个源则分别变成局部源 \(\{x,v\},\{v,k\}\)。第二条真空电流始终在两侧都真空。

边权乘积和源约束因而独立分解，零场 partition/两点相关给 TG19。归一化后的局部电流对独立，不是宣称两个实际后验输出独立。同侧端点使用 \(Q^1_{xk}\) 与 \(Q^2_{vv}\)，是否并入 \(C_2\) 取决于 \(v\in C_1\)；跨侧则两个局部分量都含 \(v\)，取其并集。全局正端点相关通过 TG19 保证需归一化的局部相关也正。端点等于 \(v\)、重复端点在 \(v\) 或离开 \(v\) 都属于同侧情形。

TG20–22 的 \(\alpha_j,\lambda_j,\alpha_j^0\) 由根自旋求和精确导出。零场 \(\alpha_j^0=Z_{D_j}(b^j)=Z_{\mathcal G_j}(0)\)，辅助根场 \(-\lambda_j\) 恰使局部磁化为零、局部 partition 为 \(\alpha_j\)。空的 \(D_j\) 取 \(\alpha_j=1,\lambda_j=0\) 也成立。

再次只求一次共享根自旋给 TG23：
\(Z_{\mathcal G}=\alpha_1\alpha_2\cosh(H+\lambda_1+\lambda_2)\)。
两侧 root normalization 没有重复生成因子二。辅助场是全实场命题中的确定性代数工具；即使实际 \(q_v=0\)，引入非零辅助根场也没有增加实际观测，最终公式仍回到原全局 \(h\)。

## 8. TG24–TG29：同侧端点，两种外域都核清

积分第二部分得到 \(h'_1(v)=H+\lambda_2\)，原全局 \(\zeta_{\mathcal G}=(\alpha_2/\alpha_2^0)\zeta_{\mathcal G_1}(h'_1)\)，即 TG24。

当 \(v\notin C_1\)，全局外域还含 \(v\) 及完整第二部分。外域分区函数也出现同一 \(\alpha_2/\alpha_2^0\) 因子，且第一部分中的有效根场仍是 \(H+\lambda_2\)；这在 \(C_1\) 删除第一部分若干根邻居时也成立。与全域分母相消得到 TG25；局部 \(C_2\) 在此情形被完整求和掉。

当 \(v\in C_1\)，全局分量是 \(C_1\cup C_2\)，两侧外域真正不交；删除根后的外域已无根场，因而 TG26 第二因子正好是局部辅助中心场下的 \(R_{C_2}^{\mathcal G_2}(h_2^*)^2\)。我核对了 \((\alpha_2^0/\alpha_2)^2\) 的方向和平方，未把它换成原局部场或漏掉。

TG27 的质量一仅限该**重复根真空通道**：TG3 总质量为根方差，中心场根磁化为零使方差恰等于一。它同时受局部 \(\mathsf D\) 支配。不同端点即使根场中心化也不能推出相同的质量一结论。

TG28 的 \(\Psi_0\) 在两条分支内部递增；从“不含 \(v\)”增加到“含 \(v\)”时，第二行的每一个并集都包含旧集合，再用 \(Q^2_{vv}\) 质量一，也给递增。固定 \(C_1\ni v\) 后先用第二部分的 \(\mathsf D\)，随后对非负递增 \(\Psi_0\) 用第一部分的 \(\mathsf D\)，得到 TG29。全过程未除以任何全局或第一部分倾斜质量，原分量分布被保留。

## 9. TG30–TG31：跨侧端点的次概率和全局因子

跨侧两个局部分量都含 \(v\)。外域分区函数的不交乘积除以 TG23，直接给

\[
R_{C_1\cup C_2}^{\mathcal G}(h)^2
=\operatorname{sech}^2(H+\lambda_1+\lambda_2)
R_{C_1}^{\mathcal G_1}(h_1^*)^2R_{C_2}^{\mathcal G_2}(h_2^*)^2.
\]

TG30 的全局 \(\operatorname{sech}^2\) 因子在原等式中完整保留。两局部不同端点倾斜律按 TG3/TG5 是次概率；中心化一个根不使它们归一化为一。

\(\phi(C_1\cup C_2)\) 非负且分别递增。先对一侧倾斜律、再对另一侧倾斜律使用 \(\mathsf D\)，最后用全局因子至多一，得 TG31。中间积分仍为非负递增函数，所以两个次概率比较合法串接。此步没有重采样实际场或将两个 component 的输出分开。

结合上一节覆盖所有端点配置，完整 \(\mathsf D\) 在一个共享顶点的拼接下闭合。这是新证明的核心，不能只靠“树上独立”一句替代。

## 10. 图类、零耦合和 TG32–TG33 原源混合

由单点、边、三角形依次在单顶点拼接，得到所有非平凡 blocks 为边或三角形的有限图；即各环皆为三角形的有限 cactus，允许孤立点和不交并。三角形数量、铰接点次数及有限耦合大小均不限。

不交的其他连通部分在 \(R_C\) 的分子分母中相消，其真空电流已被求和；跨连通部分端点相关为零而不归一化。删除零耦合边不改变自旋律和正权电流；在原允许拼接表示中保留它们也不改变本证明。一般含正耦合较大二连通块的图不由此归纳覆盖。

TG32 保留原有限非负全源 \(X=\sum_xw_x\sigma_x\) 及 \(F_k=\sum_xw_xG_{xk}\)。在 \(F_k>0\) 时权 \(w_xG_{xk}/F_k\) 非负且总和一；重复端点权 \(w_k/F_k\) 保留，零权源无需人为加正。\(G_{xk}=0\) 的 raw channel 为零；\(F_k=0\) 时整个 raw 源通道为零，不形成比值。

在每个端点通道先应用已证 \(\mathsf D\)，再按上述固定零场权求和，就是 TG33。没有场依赖的端点混合、删掉源项或重新定义 \(F_k\)。

## 11. TG34–TG38：固定删除矩阵及原 current Gram

TG34 采用给定任意有限非负 \(q_i\)，\(A=\sqrt q\,G\sqrt q\) 和删除外域相关的零延拓。零场铁磁域比较给每个 \(B_C(i,j)\ge0\)，且随 \(C\) 增大递增；删除某个指标后，其外域相关直接变成零，也满足同一比较。该事实是 entrywise 的，未证明或使用 \(B_C\succeq0\)。

对每个原有序条目应用 TG33 得 TG35。非负条目逐项变小便推出 HS 平方比较；重复指标和两个顺序的非对角指标都在该平方中。

RP 的零场恒等式 \(-\kappa_{4,0}(X,s_k,s_i,s_j)=2f_kE_{Q_k}B_C(i,j)\) 给 TG36 的 \(T_0\)。这是原第四张量全有序三重和，而不是固定单个 root 或未平方分量总能量。若 \(f_k^2=q_kF_k^2>0\)，则 \(q_k>0\)，而支持中的 \(C,D\) 含根 \(k\)，有 \(B_C(k,k)=B_D(k,k)=q_k\) 和 \(g_k(C,D)\ge q_k^2>0\)。于是存在活跃根就有 \(T_0>0\)；无活跃根的零源张量通道不定义归一化 \(\Pi_0,\mathcal L\)。

对原 \(Q_k\otimes Q_k\) 全部双和展开内积，TG37 左边恰为 \((4/T_0)\sum_k f_k^2\|U_k(h)\|_{\rm HS}^2\)。两个 component 在该先验双和独立，但使用同一个确定 \(h\)。没有 Jensen 地把均值内的平方换成平均平方，也没有对可能非对称/非 PSD 的 \(B_CB_D\) 逐 pair 做谱界。

TG38 的准确假设是 \(\Psi_k=g_k\Phi_k\) 非负且分别递增。固定 \(C\) 先对 \(D\) 用 TG33，再对所得先验 \(D\) 平均关于 \(C\) 用 TG33，即得原 Gram 中的结论。\(g_k\) 本身分别递增，故 \(\Phi_k\) 递增是充分而非必要条件；并不要求后面的带比值费用本身递增。

## 12. TG39–TG41：同一个实际输出、第三次幂密度和全部有限时间

对观测坐标 \(I=\{i:q_i>0\}\)，原实际实验的密度可直接求出：

\[
p_t(y)=\varphi_I(y)e^{-t\sum_iq_i/2}\zeta_V(\sqrt{tq}\,y),\qquad
p^0_{C,t}(y)=\varphi_I(y)e^{-t(\sum_iq_i-M_C)/2}
             \zeta_{V\setminus C}(\sqrt{tq}\,y).
\]

删除坐标仍留在原输出空间，只把其信号置零。\(q_i=0\) 的物理场是零；这与证明中曾用过的辅助 root field 没有混淆。上式给
\(p^0_{C,t}/p_t=e^{tM_C/2}R_C\)，所以

\[
E_{P_t}R_C^2R_D^2
=e^{-t(M_C+M_D)}\int (p^0_{C,t})^2(p^0_{D,t})^2p_t^{-3}\,dy.
\]

因此 TG40 的指数、两个外域平方及分母三次幂全部正确。它是同一实际 \(Y\) 下的联合质量 \(N_{CD}\)，不能把两 pair outputs 独立化、把 \(P_t\) 换成高斯参考律或把该质量设为一。

TG37–38 已逐确定实场成立，故对原 \(P_t\) 取期望直接得 TG41，所有 finite \(t\ge0\) 都可用，不需要微分或小时间展开。有限非负分量和允许 Tonelli；固定有限模型的似然比也由 RP 中有限配分比控制保证良定义。\(t=0\) 时所有 \(R_C=1,N_{CD}=1\)，在 \(T_0>0\) 的定义域上 \(\mathcal L(0)=1\)。

这里只支付原 Gram 平均；单 pair 的 \(N_{CD}\le1\) 没有被推出。上界 \(\mathcal L(t)\le1\) 不给任意两个时刻之间的单调性，更不等价于 \(\mathcal L'(t)\le0\) 或 MC9。

TG39 是固定时刻 Gaussian channel 的表示。随后 AC 中 \(z=\sqrt t\,Y\) 在每个固定时刻与 \(ts+\sqrt t Z\) 同律；不能把所有 \(t\) 共用一个 \(Z\) 的这组随机变量直接称作连续 Brownian path。TG 的证明没有进行这种错误识别。

## 13. TG42–TG45：DC 费用、原观察集和常数继承

数值费用从这一处才施加原 adaptation \(q_iF_i\le w_i\) 及 \(\rho=\|A\|_{\rm op}\le1\)。TG42 的 \(\tau_C=\|B_C\|_{\rm HS}^2=\operatorname{tr}(B_C^2)\)、\(K_2,K_3\) 在活跃 pair 上分母 \(g_k>0\)；由于各矩阵条目非负，两个分子也非负，但比值不必分别递增。

TG44 正好是第一行费用乘 \(g_k\) 后的多项式：

\[
g_k(M_C^2+\tau_C)+3M_C\langle B_C^2,B_D\rangle_{\rm HS}
+4\langle B_C^3,B_D\rangle_{\rm HS}.
\]

普通矩阵乘法按指标展开后全部系数非负；每个 \(B_C,B_D\) 条目以及 \(M_C\) 都分别递增，所以整个式子分别递增。这里没有使用 PSD Loewner order 或断言 \(K_2,K_3\) 单调。另两行费用本身已非负递增，乘 \(g_k\) 后满足 TG38。

因此 TG41 把这三笔实际 \(N_{CD}\) 加权费用各自界到原零场期望。DC5–7 的既有初始界分别是 \(c(\rho)=2+4\rho+8\rho^2\)、\(2c(\rho)\)、\(d(\rho)=6+12\rho+18\rho^2\)，给 TG43/45 的 14、28、36。交换 \(C,D\) 保留原 Gram 对称性，第一笔交换版也成立。每个式子一直是整项乘积的一次期望，没有拆成 \(EN\) 与费用均值的乘积。

我还核了 DC 的源活跃观察块与 TG 全观察 \(A\) 的差异。若原 component 有正权，它和某个 \(w_x>0\) 的源处在同一正耦合连通部分；其中每个顶点都有 \(F_i>0\)。源完全为零的其他连通部分不可能进入该 component，并在删除差 \(B_C\) 中给零行列；\(q_i=0\) 行列同样为零。因此旧费用在原活跃块计算与这里完整原观察坐标的费用相同，未删改实际实验。旧活跃块范数至多全 \(\rho\)，而 \(c,d\) 非减，故 TG 引用全 \(\rho\) 的界合法。

DC 费用的 HM/GM/CJN 上游仍按旧稿的证明谱系继承。此次完整读 DC 并核传播，不能宣称亲读了所有祖先的完整证明，不能把本票计作新 DC 或 CJN 票。

## 14. 全部无编号 AC17/AC19 推论：适用域已独立核清

本节是审查中专门核过的量词接口。AC-v2 的建模段带有 adaptation 和 \(\rho\le1\)；TG §12 却明确只有 DC 数值后果使用这两条，而 AC 推论按任意有限 \(q\)、真实 \(\rho\)、\(0<t\rho<1/4\) 表述。直接引用较窄 theorem statement 而忽略假设是不够的；本次通过**完整逐步检查 AC7–19 的证明**，确认其有效域确实覆盖 TG 所述范围。

作者在审查问题后确认：TG 意图就是复用 AC 完整证明在该更一般参数域的有效性，不是删除一项仍被证明使用的假设。以下给出本审查的独立核算；结论不依赖作者确认本身，也没有改动冻结正文。

第一步，任意有限非负 \(q\) 下，DSS、FKG、诱导域零场比较给
\(0\le C,C_C,C_D\le A\) entrywise；这些 covariance 分别 PSD，于是各自 \(\preceq\rho I\)。该推理没有 \(qF\le w\) 或 \(\rho\le1\)。也没有宣称 \(C\preceq A\) 或两后验域 covariance 的 PSD 顺序。

第二步，实际归一化 pair 输出律的势满足
\(\nabla^2V=t^{-1}I+3C-2C_C-2C_D\)，故下界
\((t^{-1}-4\rho)I\)，且 entrywise
\(|\nabla^2V-t^{-1}I|\le4A\)。
系数四来自每项范围 \([-4A_{ij},3A_{ij}]\)，不是把三个绝对值相加。只要 \(0<t\rho<1/4\) 就有足够正曲率；有限 \(q\) 确保所需全局光滑及有界 Hessian。

第三步，\(|\nabla d_C|\le A\) entrywise，pair 律在全局 \(z\mapsto-z\) 下偶，score 奇，故其均值零。Langevin Jacobian 的非负确定 majorant
\(\exp[-u(t^{-1}I-4A)]\) 来自积分方程逐次比较，不需要随机 Hessian 彼此交换。对可逆协方差表示积分给 AC13 的 resolvent；再用两 score 梯度界，得

\[
\left|E_{\nu_{CD,t}}(d_C)_i(d_D)_j\right|
\le t(H_t)_{ij},\qquad H_t=A^2(I-4tA)^{-1},\quad
\|H_t\|_{\rm op}=\eta_t=\frac{\rho^2}{1-4t\rho}.
\]

\(A\) 是原零场 covariance 的非负对称 PSD 矩阵，Neumann 展开及谱函数单调性分别给 resolvent 的 entrywise 正性和上式范数。这一步仍只要求有限真实 \(\rho\) 及 \(4t\rho<1\)。

第四步，原 \(v_k=E_Q[R_C^2B_Cd_C]\) 的完整平方展开是

\[
E_{P_t}\|v_k\|^2
=\sum_{C,D}Q_k(C)Q_k(D)N_{CD}
 E_{\nu_{CD,t}}[d_C^{\mathsf T}B_CB_Dd_D]
\le tE_{P_t}\operatorname{tr}(U_k^2H_t)
\le t\eta_t E_{P_t}\|U_k\|_{\rm HS}^2.
\]

第一不等式先用 \(B_CB_D\) 的 entrywise 非负性配合 score covariance 的逐项界，然后恢复**原 \(N_{CD}=E_{P_t}R_C^2R_D^2\)**，在**同一个实际输出**中做完两个原 \(Q_k\) 和，才得到 \(U_k^2\)。\(U_k\) 对称，所以 \(U_k^2\succeq0\)，这时才能使用谱界。不能提前逐 pair 写 \(\operatorname{tr}(B_CB_DH_t)\le\eta_tg_k(C,D)\)，本稿也没有这么做。

乘原 \(4f_k^2/T_0\) 求全根和，得到 AC17 的 \(t\eta_t\mathcal L(t)\)；再代已证 TG41 的 \(\mathcal L(t)\le1\) 即为 TG 未编号第一推论。原 source、观察集、初始 \(T_0\) 与共同输出均不变；此推导不需要 adaptation 或 \(\rho\le1\)，因此正文 §12 的量词通过。

最后，固定 mark \(B_C\) 使 \(\partial_{z_j}R_C^2=-2R_C^2(d_C)_j\)，所以
\((\operatorname{div}\mathfrak A)_{ki}=-4f_k(v_k)_i\)。
平方给 \(16\sum_k f_k^2E\|v_k\|^2\)，除 \(T_0\) 为第一推论左边的四倍，得到第二推论常数 \(4t\rho^2/(1-4t\rho)\)。\(t=0\) 时 \(d_C(0)=0\)，两量为零；若 \(\rho=0\)，因 \(A_{ii}=q_i\) 全部 \(q_i=0\)，属没有活跃归一化通道的退化情形，不形成 \(T_0\) 比值。

本段证明级适用域说明是**非阻断的审查澄清**，不要求修改 v1。它记录为什么实际更一般的 TG corollaries 有完整证明，不把旧 AC theorem 的窄陈述本身当成已经声明更广，也不增加旧 AC 独立票。

## 15. TG46、剩余费用和原问题边界

TG46 的 \(d_C\) 为加权全域与外域均值差；外域均值、covariance 仍作零延拓。实际 Hessian 差为
\(\operatorname{Cov}_h(s,s)-\operatorname{Cov}_{V\setminus C,h}(s,s)-2d_Cd_C^{\mathsf T}\)，其系数、负号与 RP/AC21 一致。原实际第四张量需要 \(2f_kE_Q[R_C^2H_C]\)，不能把移动 \(H_C\) 替换成 TG35 的初始固定 \(B_C\)。

AC 散度收缩只支付特定一次矩阵收缩。全梯度仍携带 AC20 的 trace fee，随观察规模的控制没有由本稿自动消失。移动 covariance 差和 score 的剩余组合、原全实际第四张量相对上界、一般 connected 图上的 MC9 或 \(\mathcal L'\) 号均没有因此解决。

完整组件比较目前在边/三角块拼接类已证。较大二连通块缺少三角五个 upsets 的穷尽步骤，单个 root-escape 事件和标量 DSS 不足以代替它。正文没有从浮点未发现违例推断较大块的数学定理。

任意 finite \(t\) 的点态场及实际平均结论也不等于无限非局域分量极限、完整记录极限、时间/尺度交换或对 \(R\) 统一的移动后验余项。本审查不撤销本 unit 此前已经在其原有假设下建立的 fixed-\(R\) passage；只是 TG 没有新增把本固定 mark 结果转成目标 moving tensor 的统一传递。

原格点若用 \(w_i=e^{-|i|^2/(2R^2)}\)、\(q_i=w_i/\lambda_R\)，本稿保留其原 \(\lambda_R\)、源和所有观察坐标；一般三维 cubic boxes 具有本类之外的二连通块，不能因这些参数形式一致而套用本定理。三维临界 Ising 非高斯共形标度极限的原目标仍为 **OPEN**。

## 16. 逐编号覆盖登记

此表用于确认没有只审拼接主式而遗漏其余编号；详细理由见以上各节。

| 正文编号 | 独立核对内容与结论 |
|---|---|
| TG1 | 有限图、诱导域、归一化与空域；通过 |
| TG2 | 原 source-plus-vacuum 权、完整 component、外域平方；通过 |
| TG3 | RP/NL 继承接口、raw 总和与任意实场 covariance；核对通过，祖先显式继承 |
| TG4 | 正相关条件、次概率及所有非负递增 marks；通过 |
| TG5 | DSS 官方增量定理与 covariance 推论的实际适用域；继承声明准确 |
| TG6 | \(\Delta_b,\lambda\)、非负根耦合及空域；通过 |
| TG7 | 全 DSS 定理的独立积分、因子和凸性；通过 |
| TG8 | 根求和及 \(\operatorname{sech}^2\) 方差；通过 |
| TG9 | 重复根 singleton 两种质量；通过 |
| TG10 | 单个 root-escape、零场右端及任意有限图边界；通过 |
| TG11 | 全局 spin flip/Jensen 的全分量界；通过 |
| TG12 | 三角参数与零耦合范围；通过 |
| TG13 | 三角 partition 和两点相关展开；通过 |
| TG14 | 四个完整重复根集合；通过 |
| TG15 | 四项 double-vacuum 权与 remainder 展开；通过 |
| TG16 | distinct-source raw 系数与 \(p_{01}=av_{01}\)；通过 |
| TG17 | \(\beta\) 完整展开及非负性；通过 |
| TG18 | 邻居事件、非负系数与对称交换；通过 |
| TG19 | 电流奇偶限制、零场独立归一化及所有端点放置；通过 |
| TG20 | 两局部 \(\alpha,\lambda,\alpha^0\)；通过 |
| TG21 | 局部真实 partition 因子；通过 |
| TG22 | 辅助中心 root field 的定义及其非观察性质；通过 |
| TG23 | 全局 shared-root partition、无多余二倍因子；通过 |
| TG24 | 同侧 effective field 与全域因子；通过 |
| TG25 | 同侧 \(v\notin C_1\) 外域因子消去；通过 |
| TG26 | 同侧 \(v\in C_1\) 双外域及辅助第二因子；通过 |
| TG27 | 仅中心重复根 vacuum channel 质量恰一；通过 |
| TG28 | \(\Psi_0\) 两分支及跨分支单调性；通过 |
| TG29 | 同侧完整比较、原局部和与不除质量；通过 |
| TG30 | 跨侧全局 \(\operatorname{sech}^2\) 及两个 local factors；通过 |
| TG31 | 两次概率的顺次比较和全局因子；通过 |
| TG32 | 原全非负源混合、重复根、零 \(F/G\)；通过 |
| TG33 | 按原零场端点权继承完整比较；通过 |
| TG34 | 原 \(q,A,B,f,U\)、零延拓和 entrywise 域比较；通过 |
| TG35 | 所有原矩阵条目与 HS 平方；通过 |
| TG36 | 原全有序 \(T_0\)、current \(\Pi_0\)、正分母及零通道；通过 |
| TG37 | 原两 component 均值内平方与点态场 Gram 界；通过 |
| TG38 | 精确 \(g\Phi\) 分别递增条件；通过 |
| TG39 | 原实际单输出信号、零 rate 物理场；通过 |
| TG40 | 同空间 deleted 密度、指数和原 \(p^{-3}\)；通过 |
| TG41 | 全有限时间平均及原联合 normalizer；通过 |
| TG42 | DC mark/ratio 定义、正分母、非 PSD 边界；通过 |
| TG43 | \(c,d\) 作为既有初始常数的继承；准确 |
| TG44 | Gram 乘权后的非负多项式分别递增；通过 |
| TG45 | 三笔费用传播、14/28/36、交换版及完整期望；通过 |
| TG46 | 真实 moving Hessian、score 系数及未付边界；通过 |

无编号内容也完整核查：不同端点二点链；三角全部五个非空 upsets；单点/边基块；零边与不交并；单顶点归纳图类；原 source/observer 坐标完整性；AC17/19 两个正时间推论和 \(t=0\)；全梯度 trace fee；有限与原三维问题之间的边界；来源、诊断及非作者审票状态。

## 17. 诊断和来源真实性：不作为证明证书

两个诊断脚本及记录均已全文读。脚本通过有限 partition 递归恢复完整 component 权，
\(W_{xk}(C)=Z_C(0)^2G^C_{xk}-\sum_{D\subsetneq C}W_{xk}(D)Z_{C\setminus D}(0)^2\)，有明显浮点容差和小负数截断。它们不是精确有理计算、认证 interval 计算或任意场的证明。

首脚本采用有限样本的严格正全源和原 common-normalizer \(q=w/\max F\)，3/4 点图共 19,440 个场；它检查的 mixed \(Q_k\) 及有限源样本不能当成所有 endpoint \(Q_{xk}\)/所有源的穷尽。初始 fixed-matrix 最大比值记为 1，stdout 的 1.0 也不是全参数最优常数证明。

第二脚本 5/6 点共 7,680 个场；五点检查全部 upsets、六点只检查 principal upsets。实际保存 stdout 是首轮 19,440、五点累计 3,840、六点累计 7,680 的无候选记录。其场扫描不是实际 Gaussian output 的认证积分，也不是一般较大块的完整随机支配证书。

diagnostic record 明确保留的是先前 exec stdout 的转录及脚本身份，provenance 脚本写出的这些历史文本不冒充本轮重跑。本审查没有执行这两段程序；只对脚本、记录、字节身份和语义作核对。TG7–45 的本次通过依据是上面的解析证明和明确继承定理。

source 中 Aizenman Appendix C 与公开 correction preview/摘要的阅读描述，范围已经写明；完整 correction 公式未取得，故不进入证明前提。不能用摘要所称缺少 mixed-sign factor 来推演任何未亲读公式。本票只采用直接核过的原 DSS 定理接口，不采用该 Appendix 的未修补结论。

主稿相对链接 `triangle-block-current-domination-source.json` 在此 scratch 目录已指向本表同一来源对象；如将正文原字节采用到 unit 的 `work/`，应把同名 source 精确复制到同目录以闭合它。具体 published canonical mapping、批次来源和导航是后续采用工作，不由本票预先声明完成。

## 18. 交接与最终采用范围

本审查的唯一新增写入是本文件；没有改 TG 正文、source、freeze、诊断对象、任何旧 unit 文件、其他 unit 或 remote。冻结稿无需数学修订，保持上表身份。作者侧 clarification、作者接收和后续采用报告都应另存，不能倒填冻结正文或给旧依赖增票。

**最终判定：TG-author-v1 完整独立非作者审查 PASS，一张 TG 票；所有明确列出的外部及旧内部前提继续继承；原问题 OPEN。** 当前文件需在写毕后全文实际读回，并在交接消息给出 bytes、LF、SHA256 与 Git blob；不在文件内部写其自己的哈希以形成自引用循环。作者应全文接收实际最终审查对象，root 随后按本限定范围决定采用和提交。

