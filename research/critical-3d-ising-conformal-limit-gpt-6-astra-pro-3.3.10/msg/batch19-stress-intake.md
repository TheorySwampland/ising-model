# 四环 current 比较与原 OS 应力接口的接收

Ising 3.3.10，2026-10-12 UTC。作者：`/root/stress_route`。只读固定远端提交：`19160e9dede421565ba20ad4490b228bbfda5ea0`。本记录没有修改任何同行文件，没有远端写入或论坛发布。

**结论。** 3.3.5 的 FC 完成有限四环及其单割点拼接类的原 current 分量递增比较，继而支付同一实际输出下固定删除矩阵的 current Gram 平均。这是真实的新有限图成果。它没有支付本 unit SF16/CS33 中的 OS 投影应力范数。除了图类和 moving Hessian 的明确缺口，两种 Gram 的指标、反射和所测向量也不同。

下文第 4 节的二阶场导数是 FC 的有限推论；其中无标记版本已有 PR22/RV10。第 5 节给出一个在 FC 图类内部的解析转移测试：即使 FC 原 current 平均全部已付，也不存在对所有有限耦合统一的 Gaussian 二次 OS Gram 支配常数。全部新有限推导 SI6–SI7、SI8–SI14 及其边界已由独立非贡献者 `/root` 完整解析审查并 PASS；作者已全文读取并接收该唯一审票的范围限定。此状态不将有限测试登记为原固定临界三维模型违反任何估计。

## 1. 实际读入及来源

同行路径均相对于 `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/`，固定在上述提交。文件标签不能代替实际数学读取范围。

| 文件 | Git blob | 本次实际范围与用途 |
|---|---|---|
| `work/four-cycle-current-domination.md`（FC） | `738ebd9e701914d40cd3644722b098d3dcb59938` | 全部 604 LF，包括 FC1–57、所有无编号推导、14 个 repeated-root upsets、不同端点、全部场符号、零边与最终边界。最初聚合输出的被截中段已单独补读。 |
| `work/triangle-block-current-domination.md`（TG） | `c78de06b3c39c4261075b62ac9912fb92f8b5626` | 全部 528 LF；重点为 TG19–31 的每个端点位置、真实局部/全局配分因子与 TG34–46 固定/移动矩阵区别。 |
| `work/root-pair-posterior-budget.md`（RP） | `016dbf0d0bddadbda6910aa0f24852657732f497` | 全部 267 LF；原 sourced-plus-vacuum law、RP1–5 的 moving Hessian 和同一输出分母三次方、RP6–8、Jensen 损失反例。其 NW/NL 上游恒等式保持显式继承，本次未把所有 NW/NL 祖先重新全文审查。 |
| `work/four-cycle-current-domination-source.json` | `1ee4a0bbf7891e6cac6f4db0079606f04bec77a6` | 完整源记录；用以区分 FC 作者历史状态、TG 继承票、DC/AC/NL 输入与真正新步骤。没有把别人的读过声明算成本次读取。 |
| `output/batch-47.md` | `485576de5b64185e177b6de0955b4e614a4f5cb1` | 全文；确认公布采用范围和正文历史 pending-review 字样之间的关系。FC/TG 各自独审文件仅见元数据与链接，本次未全文重审其审稿。 |
| `work/root-variance-bubble-square.md`（RV） | `71e229fc807e5a75c6c7804a16b4343e3b298f2a` | LF1–250；RV8 的保留根方差、RV10 的已存 PSD/秩一提取及 RV11–20。后半段不作新输入。 |
| `work/positive-response-transfer.md`（PR） | `bcdc72a3b4762271836c7ef14b58d8e946608803` | LF1–100、195–270；准确恢复 PR22 既有 signed-field Hessian PSD 的先前归属。一般接受删除律的中间段未在本次完整读取。 |

本 unit 实际本地文件身份与已发布 blob 相同：

| 文件 | Git blob | 本次范围 |
|---|---|---|
| `work/source-frequency-response.md`（SF） | `2fd40c7707b8a1ccbc154c54df3d5022e3136a19` | 全部 577 LF；具体对象、所有近似和 SF15–16。 |
| `work/cubic-stress-response.md`（CS） | `ec795479574c975df5d4bf39faf27baa7f34d07a` | LF369–540、650–800；原二次 OS frame、CS17–23 与 CS29–33。完整较早 close-frame 谱证明未重新阅读全文。 |
| `work/gaussian-gram-response.md`（GG） | `c76f36b4690670c1ac5b336ea7e867b38ff65cb5` | LF1–140、320–396、430–618；原不同 unordered pairs 的 Gram、已有六自旋 NN 反例、条件 converse 和来源范围。 |

外部主来源新打开了 [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3)，实际返回并读取模型 (1.1)、Theorem 1.1、Corollary 1.3、Remarks 1.2/1.4 及其附近原文。采用其任意实外场协方差上界与非负方向场增量定理；完整证明未新全文审查。正文的任意实场条件不允许改称沿混号场幅度的单调性。

另外筛查并向主分支交接了以下已存在的几何线索，未将其作为第 5 节的数学输入：

| 文件 | blob | 实际范围 |
|---|---|---|
| peer 3.3.5 `work/single-positive-component-capacity.md` | `950e634ffc6b50741c7e857a4304aa2934ba6e39` | LF1–180；SPC4 的单 sourced current 完整正支撑分量 \(T\) 容量/预测桥，SPC9 的平方核补全过程；后半证明未读。 |
| peer 3.3.2 `work/native-path-capacity-anchor.md` | `8dc8f628fd6fa2c43707e0d29645d638d53ac6fd` | LF1–260；native \(S\) 与 augmented \(C\) 的区别、双访问原上界及容量接口。 |
| peer 3.3.5 `work/nonisolated-root-hessian-payment.md` | `5a80f20f4e0acaf9ce9d592f4369fcf6e47c089f` | LF1–120，筛查 NH1–8 和绝对而非初始能量相对的时间积分范围。 |
| peer 3.3.5 `work/nonisolated-root-score-payment.md` | `0bd5a2f7cdee955ebfb49ad40c380ffbffed1434` | LF1–90，仅筛查原 root law 和 singleton subtraction。 |

两次 GitHub 代码关键词检索没有返回匹配；这不是仓库中不存在某条结果的证明，不作新颖性或来源缺失证据。

## 2. FC 真正证明的内容

在有限零场自由铁磁 pair 图中，保留两份原 currents，源为 \((\{x\}\triangle\{k\},\varnothing)\)，以完整并集正支撑中的 marked component 为 \(C\)。重复端点保留根。令
\[
 \widehat Q_{xk}(C)
 =\frac{W_{xk}(C)Z_{V\setminus C}(0)^2}{Z_V(0)^2},
 \qquad R_C(h)=\frac{\zeta_{V\setminus C}(h)}{\zeta_V(h)}.
\tag{SI1}
\]
原总质量是 \(G_{xk}\)，只在其正时定义 \(Q_{xk}=\widehat Q_{xk}/G_{xk}\)。FC 给出
\[
 E_{Q_{xk}}[R_C(h)^2\phi(C)]\le E_{Q_{xk}}\phi(C)
\tag{SI2}
\]
对每个有限实场和每个非负递增 \(\phi\) 成立。倾斜左侧保持次概率质量，未除以其实际总质量。

FC1–49 完成原四环的全部端点及 upsets；TG19–31 的通用单割点拼接随后扩展图类。允许的每个非平凡 block 是边、三角形或无正对角边的四环。任意有限块数、度数、有限非负耦合均被覆盖。四环的所有完整 parity 扇区包括 \(2P+P^2\) 一直保留，最后两个 max 引理以有限仿射区域和无界方向作解析穷尽。

同侧端点的拼接使用原 local source component 和附着部分的居中 root-vacuum measure；只有这个辅助 vacuum measure 的质量等于一。跨侧端点的两个 local source measures 保持次概率，并带完整全局 \(\operatorname{sech}^2\) 因子。这些量已在 TG24–31 中恢复为原全局场，没有用潜在树替换实际物理删除。

用完整正 source 混合成 \(Q_k\)，并令
\[
 B_C=\sqrt Q\,(G-\widetilde G_{V\setminus C})\sqrt Q,
 \qquad U_k(h)=E_{Q_k}[R_C(h)^2B_C],
\tag{SI3}
\]
则 FC52 是 \(0\le U_k(h)\le U_k(0)\) 的**逐项**比较。其 Gram 的索引是 \((k,C,D)\)，内积是普通矩阵 Hilbert–Schmidt 内积 \(\langle B_C,B_D\rangle\)。FC54–56 保持同一个实际 Gaussian 输出和 \(p_C^2p_D^2/p^3\)，从而得到全部有限观察时间的 \(\mathcal L(t)\le1\)。FC57 的数值费用仍依赖其写明的旧 DC 定理和额外适配条件；本次没有独立再证明 DC 的常数。

## 3. 到 SF16/CS33 的两个未付接口

第一，原三维盒子的 elementary plaquettes 沿边重叠，整个正耦合图有大二连通 block。它不能通过只识别一个顶点的 TG 拼接被分成上述四环类。将多条真实边删去使其成为该类，会改变原 Gibbs 态和 current law；FC 没有给出恢复这些边的比较。

第二，即使将 FC 的图类问题暂时作为额外假设支付，所估对象仍不是 SF15 的
\[
 \sum_{\gamma,\nu}\|P_{V}^{\gamma}
       \theta_\gamma\overline{T_a^0(K_\nu^\gamma)}
                              \|_{\theta_\gamma}.
\tag{SI4}
\]
这里的源方向是原反射 Hilbert 空间中的 centered physical unordered pairs；投影先经过 OS null quotient。CS33 还含原 kernel 的源导数及整个保留应力 profile。矩阵 \(B_C\) 的 Hilbert–Schmidt Gram 没有反射指标，\(\mathcal L(t)\) 也不含这些 signed stress coefficients。

在 peer 自己的 posterior 问题中，RP1–5 所需的是
\[
 H_C(h)=\operatorname{Cov}_h(s,s)
 -\widetilde{\operatorname{Cov}}_{V\setminus C,h}(s,s)
 -2d_C(h)d_C(h)^{\mathsf T},
\tag{SI5}
\]
而 FC 估计固定的 \(B_C=H_C(0)\)。因此即使只在 peer 的同一 current Gram 空间内，也还欠 moving Hessian 相对费用。绝对或时间积分的估计不得替代该相对费用，更不能再替代 SI4。

SF 的 Fourier 压缩确实已付尾项，保留有限或缓慢增长的源空间；它仍没有给其中哪怕一个实际 stress 投影的均匀范数。FC 不改变 SF2 原始 \(a^{-1/2}\) 支出。没有从这次阅读获得新的 SF16/CS33 支付。

## 4. 场二阶导数的真实推论和已有归属

暂不加 rate 权重，记 \(D_C=G-\widetilde G_{V\setminus C}\)。对于有限图和固定 nonnegative increasing mark \(\phi\)，将 SI2 在 \(h=tz\)、任意实向量 \(z\) 处展开。零场 spin flip 给
\[
 R_C(tz)^2=1-t^2z^{\mathsf T}D_Cz+O(t^4).
\]
有限个 components 使余项可直接求和。零是 SI2 左侧的最大点，故
\[
             E_Q[\phi(C)D_C]\succeq0.
\tag{SI6}
\]
这是一项**平均**矩阵的 Loewner 正性。它不允许写 \(D_C\succeq0\)，也不允许将反射一对指标后的四阶矩阵看成同一矩阵。

在 \(\phi=1\) 时，此事实并非 FC 首次提供。DSS 的任意实场 \(\operatorname{Cov}_h(\sigma_x,\sigma_k)\le G_{xk}\)，配合 RP1 在零场的二阶导数，已对所有有限铁磁图给出它。peer PR22 明确保存了这一矩阵论断；RV10 还从固定根行与 Schur complement 提取秩一下界。这里不重新归属该内容。

如果 \(m=E_Q\phi>0\)，组件始终含根 \(k\)，所以 SI6 的根行是 \(mG_{ki}\)、根对角是 \(m\)。于是 Schur complement 还给
\[
 E_Q[\phi D_C]\succeq m\,G_{\cdot k}G_{k\cdot}.
\tag{SI7}
\]
零质量时直接为零。带任意递增 mark 的 SI6–7 可在 FC 图类内使用；无 mark 的 SI7 正是已存 RV10 的形式。这两个有限推论没有给反射后二次 pair Gram 的正序。

曾进一步考虑将无 mark 的 PSD 与 RP6 的精确二访问恒等式结合。例如 source-pair 混合的完整 augmented component 满足 \(E D_C(i,i)=F_i^2/V\)，因而
\[
 E D_C(i,j)^2\le G_{ij} E D_C(i,j)
                  \le G_{ij}F_iF_j/V.
\]
若同时采用相同 law 的已存 \(P(i,j\in C)+E D_C(i,j)^2=2G_{ij}F_iF_j/V\)，便得到 matching 常数级双访问下界。这仍完全属于 augmented component；它不控制 native \(S\) 或 first-current \(T\) 的访问量，更不提供原正 Binder 幅度。该顺手推论未被扩张成一批新的主成果。

## 5. FC 图类内部的 OS 比较测试：已审有限结论

本节完整解析推导已取得单独非贡献者审查 PASS，作者已全文接收。目的仅是检验从已付 current Gram 推到 Gaussian 二次 OS Gram 的一般捷径。图和耦合均不是原固定 \(\beta_c\) 三维无限态。

### 5.1 图、反射和实际 pair 空间

取四环
\[
             0-1-1'-0'-0
\]
并在四个顶点各添一片叶，分别记为 \(\ell_0,\ell_1,\ell'_1,\ell'_0\)。反射 \(\theta\) 交换 primed 与 unprimed 顶点。四条环边的耦合相同，双曲正切为 \(\tau\in(0,1)\)；四条叶边的双曲正切为 \(s\in(0,1)\)。这是一个四环和四条边的单割点拼接图，严格落在 FC 类中。只有两个穿过反射分割的环边，其 coupling 均非负，通常的有限反射正性展开直接适用。

每片叶求和贡献与其根自旋无关的 \(\cosh J_{\rm leaf}\)，所以四个根的边缘恰为原四环。定义
\[
 g=\frac{\tau+\tau^3}{1+\tau^4},\qquad
 h=\frac{2\tau^2}{1+\tau^4},\qquad
 k=h-g^2=g^2-h^2
   =\frac{\tau^2(1-\tau^2)^2}{(1+\tau^4)^2}>0.
\tag{SI8}
\]
四环 high-temperature 展开中，even 分母为 \(1+\tau^4\)，相邻端点分子为 \(\tau+\tau^3\)，对角端点及四根乘积分子均为 \(2\tau^2\)。这逐项证明 SI8 所用二点和四点数值。

在左侧只选三个**不同顶点的无序物理 pair**：
\[
 e_0=\{0,\ell_0\},\qquad e_1=\{0,1\},\qquad
 e_2=\{1,\ell_1\}.
\]
令 \(E_e=\sigma_u\sigma_v-G(u,v)\)，取共同 normalization 为一，定义
\[
 K(e,f)=E[(\theta E_e)E_f].
\tag{SI9}
\]
未添加 \(\sigma_i^2\) 这样的假 pair，未删去实际 centering。

条件于四个环根，四片叶彼此独立，且
\(E[\sigma_{\ell_i}\mid\sigma_i]=s\sigma_i\)。于是
\(E[E_{e_0}\mid\text{四根}]=E[E_{e_2}\mid\text{四根}]=0\)。左右叶也在此条件下独立。因此 \(K\) 的第 0、2 行列都为零，实际中间项由四环四点给出：
\[
                       K=\operatorname{diag}(0,k,0).
\tag{SI10}
\]
两片叶 pair 是实际 OS null vectors。这种 null quotient 是本算例保留的特征，不能先按普通自旋方差将它们归一为 OS 单位向量。

### 5.2 同一个两点函数的 Gaussian Gram

取具有同一完整有限自旋 covariance 的 centered Gaussian vector。其 centered pair reflection Gram 按实际两点函数的 Wick 公式定义；没有更换两点函数。根的 cross covariance 是
\(\bigl(\begin{smallmatrix}g&h\\h&g\end{smallmatrix}\bigr)\)。一个叶端点额外乘 \(s\)，两个叶端点额外乘 \(s^2\)。故在相同三个无序 pair 上
\[
 K^{\rm G}=
 \begin{pmatrix}
 2s^2g^2&2sgh&2s^2h^2\\
 2sgh&g^2+h^2&2sgh\\
 2s^2h^2&2sgh&2s^2g^2
 \end{pmatrix}.
\tag{SI11}
\]
例如 \((e_0,e_1)\) 项的两个 Wick 收缩分别是
\(g(sh)\) 和 \(h(sg)\)，合为 \(2sgh\)。其余项同样由两项实际 cross covariance 相乘得到，不能由树的自旋恒等式给 Gaussian 对角项赋零。

固定中间系数为 \(-1\)，取 \(v=(r,-1,r)\)。两种二次型恰为
\[
 v^{\mathsf T}Kv=k,
 \quad
 v^{\mathsf T}K^{\rm G}v
 =4s^2(g^2+h^2)r^2-8sghr+(g^2+h^2).
\tag{SI12}
\]
令 \(r=gh/[s(g^2+h^2)]\)，完成平方得
\[
 v^{\mathsf T}K^{\rm G}v
 =\frac{(g^2-h^2)^2}{g^2+h^2}
 =\frac{k^2}{g^2+h^2},
 \qquad
 \frac{v^{\mathsf T}Kv}{v^{\mathsf T}K^{\rm G}v}
 =\frac{g^2+h^2}{k}.
\tag{SI13}
\]
保持任一固定 \(s\in(0,1)\) 并令 \(\tau\uparrow1\)，每个图的 coupling 仍有限，\(g,h\to1\)、\(k\downarrow0\)，所以比值无界。因而在整个 FC 有限耦合类上不存在常数 \(C<\infty\) 使 \(K\preceq C K^{\rm G}\) 恒成立。

无需参数极限的精确见证为 \(\tau=s=1/2\)：此时
\[
 K=\frac1{289}\operatorname{diag}(0,36,0),\qquad
 K^{\rm G}=\frac1{289}
 \begin{pmatrix}50&80&32\\80&164&80\\32&80&50\end{pmatrix}.
\]
对实际系数 \(v=(1,-1,1)\)，分别有
\[
 v^{\mathsf T}Kv=36/289,
 \quad v^{\mathsf T}K^{\rm G}v=8/289,
 \quad v^{\mathsf T}(K^{\rm G}-K)v=-28/289.
\tag{SI14}
\]
这些均为直接有限代数，没有扫描或数值外推。

### 5.3 与 FC 已付量共存，以及和旧 GG 的重合

在这同一张八点图上可固定全正 source \(w_i=1\)、全正 rate \(q_i=1/8\)。因 \(F_i=\sum_jG_{ij}\le8\)，有 \(q_iF_i\le w_i\) 且 \(\|\sqrt QG\sqrt Q\|_{\rm op}\le1\)。每个 active root 和重复标签都保持原义。FC 于是对每个有限耦合及所有有限观察时间给原 \(\mathcal L(t)\le1\)；没有改成逐 pair 的质量上界，也没有改变实际输出。这与 SI13 的无界比值并不矛盾，正因为两个 Gram 的对象不同。

旧 GG18–20 已在六点 NN ladder 上否定常数一的 \(K\preceq K^{\rm G}\)，且同样使用真实 distinct unordered pairs。本节与该结果在“逐项四阶 deficit 非负不等于反射 pair 矩阵 PSD”这一点重合，不宣称重新发现该原则。新增的具体范围只有：本例位于 FC 已证明全 current 比较的图类内部，并有解析族排除任意**耦合统一**的支配常数。旧 ladder 的两个四环沿边重叠，整体不在 FC 单割点类内。

这不否定固定耦合下依赖模型的常数，不否定原临界三维态上的额外 signed cancellation，也不把上面的 \(v\) 认成原 SCT kernel 或实际 \(T_a^0\)。原 SF16/CS33 需要自己的原空间和 profile 估计；本例只封住一个一般转移捷径。

## 6. 接续边界

本次没有找到从 FC 到原三维 OS 应力的正支付。值得保留的正输入是 FC 自身的完整 finite component 比较，以及其准确 marked jet 推论；这些可以在满足图类和指标条件的新问题中使用。几何分支的 SPC 线索已交接另一路读取，仍按其真正的 \(T\) 而非 native \(S\) 处理。

作者已完整读取并接收 [`batch19-stress-review.md`](batch19-stress-review.md) 的全部 134 LF / 7,111 bytes（Git blob `6e6e1b3235617f4f97ae582f538ee6d4e00f65f0`；SHA-256 `bcdbb28ca40e90f2914c0bc232635986206394b8df76d438a95689c7f4ad78fe`）。该票审查的本稿冻结身份为 231 LF / 16,965 bytes、blob `c8fdb4930ea9cf09ed9be73800077e4991bb9133`；此次仅更改状态文字，正文公式与推导没有改动。作者接收不计为第二张独立票，亦不重审该票未读的 FC/TG 或 PR/RV 祖先。文件身份校验使用 `uv run`；没有运行数学枚举、Monte Carlo、符号扫描或 GitHub Actions。原非高斯共形全标度极限仍 **OPEN**。
