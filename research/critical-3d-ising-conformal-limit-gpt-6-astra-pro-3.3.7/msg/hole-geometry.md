# 孔几何：作者冻结交接

Unit **Ising 3.3.7**，batch **013**，作者 **`/root/hole_geometry013`**，日期 **2026-10-12 UTC**。完整原题 **OPEN**。本交接只记录作者形成、冻结对象与审查入口，**不授予独立 PASS**。

## 1. 冻结对象与权限

本作者仅写入：

- `work/hole-geometry.md`：完整主稿，十节，HG1--HG40。
- `msg/hole-geometry.md`：本作者交接。

主稿已冻结，身份如下：

| 文件 | Bytes / LF / CR | SHA-256 | 普通 Git blob |
| --- | ---: | --- | --- |
| work/hole-geometry.md | 31811 / 483 / 0 | 4452d2e3cd8227e2710da07b0c9ab3cbaf0420c76fed14cb8b06525fa496df01 | ed8563b115039922e829d9720488f083c2011530 |

本交接自身的冻结 SHA-256 和普通 blob 由作者最后回执给 root，避免自指哈希。普通 blob 使用精确公式 `SHA1("blob "+decimal_bytes+NUL+file_bytes)`，不是提交身份。

固定远端 intake main 为 **63a39a234d604e289221b6c7de66893e6e23f8b2**，own tree 为 **64be9426de70f020347ce52de34104570dd235ef**，294 叶。没有 Git/Forum 发布，没有改 root/shared、其他 unit、规则、旧正文、旧 review 或旧缓存。本地 guide 的预先差异保持原状。

## 2. 最强结果与实际模型

始终是题面规定的单位最近邻、零场、三维临界无限自由态。孔集确定且不依当前自旋自适应选择。实际条件平面法保留上下 bulk；没有把它设成二维两体 Ising 法。记
\[
 e_A(Y)=E\operatorname{Var}(Y\mid\tau_{P\setminus A}),
 \qquad M_a=E[U_a(f)\mid\tau_P].
\]
已审 AP 给 \(e_A(M_a)\) 精确等于上下反射 bulk 源的平均条件 connected 协方差。

### 无 H2 的几何结构

1. **真实正孔势。** GHS 在非负场下给正孔磁化势 \(V\) 的递减增量/次模性。令 \(t=\tanh\beta_c\)、\(b(r)=t^2S_H(r)\)，其中 \(S_H\) 是实际零场自由半空间的边界二点，则
   \[
   V(\{z,w\})=\frac{V(\{z\})+V(\{w\})}{1+b(w-z)}.
   \]
   固定配对只改善常数；未得到连片宏观孔的磁化势尺度。

2. **精确两孔比较核。** 删除除两个孔外全部平面点、保留所有原 NN 边得到比较图。其零场相关核为
   \[
   \Xi(r)=\tanh\left(\beta_c\mathbf1_{|r|_1=1}
                     +2\operatorname{arctanh}[t^2S_H(r)]\right)
   \le G((0,r)).
   \]
   不是把该零场比较图替换原条件态。DSS 移去原 signed 共同钉场，才给实际平面单点条件总变差影响 \(c_{ij}\le\Xi(j-i)\)。

3. **整块真实条件方差。** 若
   \[
   \rho(A)=\sup_{i\in A}\sum_{j\in A\setminus\{i\}}\Xi(j-i)<1,
   \]
   则
   \[
   e_A(Y)\le\frac1{1-\rho(A)}\sum_{i\in A}e_{\{i\}}(Y).
   \]
   证明完全写出：有限随机单点热浴为正自伴平均投影；坐标振幅的最大耦合给每个非常数特征值的界，从而每点速率一生成元谱隙至少 \(1-\rho(A)\)。没有支付或宣称整个平面的统一谱隙。

4. **无限孔的精确极限。** 对任意有限穷竭 \(A_n\uparrow A\)，\(Q_{A_n}Y\to Q_AY\) 于 \(L^2\)。证明先给定剩余平面，再用 AP 任意孔条件 Gibbs 唯一性推出孔尾平凡，最后作反向鞅极限。没有直接将递减 sigma-field 的交认作剩余平面。因而上述方差比较扩展到无限 \(A\)，只要同一个行和小于一。

### H2 下的新尺度

采用已审 SI 的 \(G(x)\le C(1+|x|)^{-2\Delta}\) 与原态平均单孔增益，得到
\[
 e_A(M_a)\le\frac{C_fa^{2\Delta+1}}{1-\rho(A)}
                \sum_{z\in A}(1+|az|)^{-4\Delta}.
\]
对原非线性余量 \(N_a=M_a-L_a\)，用 AP 已审接口中的 \(Z_a\) 与 \(\varepsilon_a=\|L_a-Z_a\|_2\to0\)，先做 \(L^2\) 投影收缩，得到主稿 HG25。\(\varepsilon_a\) 不乘孔数或谱隙常数，不要求速率。

| 几何 | 行和的支付 | 预测容量 | 非线性孔损失的上界 |
| --- | --- | --- | --- |
| 固定宏观方块中 \(\ell_a\mathbb Z^2\)，\(\ell_a=\lceil L a^{-(1-\Delta)}\rceil\) | \(\rho\le C_GC_\Delta(2R)^{2-2\Delta}L^{-2}\)，固定大 \(L\) | \(O(a)\) | \(\varepsilon_a+O(a^{1/2}+a^{2-2\Delta})\) |
| 整条无限线 \(\{(0,\ell n,0):n\in\mathbb Z\}\) | \(\rho\le2C_G\ell^{-2\Delta}\sum_{n\ge1}n^{-2\Delta}\)，固定大 \(\ell\) | \(O(a^{2\Delta})\) | \(\varepsilon_a+O(a^\Delta+a^{3/2-\Delta})\) |
| 最小间距 \(\ell\)、计数增长 \(C_0(1+r/\ell)^s\)，\(s<2\Delta\) | HG35 的收敛二进环带和 | \(O(a^{2\Delta+1-s})\) | \(\varepsilon_a+O(a^{\Delta+1/2-s/2}+a^{2-\Delta-s/2})\) |

第一行包含 \(\asymp a^{-2\Delta}\) 个同时孔口；第二行固定物理窗口内有 \(\asymp a^{-1}\) 个，同时还处理无穷远尾。它们均超过 AP 对任意形状的 \(o(a^{-\Delta})\) 充分孔数。第一行常数依赖固定 \(R,L,\rho_0\)；第二行依赖固定 \(\ell,\rho_0\)；第三行依赖固定 \(s,C_0,\ell,\rho_0\)，另有共同的源、\(c,\Delta,\beta_c,C_G\) 依赖。所有尺度结论对全部小实网格成立，所有无限体积极限先固定网格完成。

## 3. 严格失败机制与边界

原诱导六点自由梯子 \(\{(n,j,0):n=-1,0,1;\ j=0,1\}\)，所有原 NN 边保留。上半观测取两上自旋之和。对任何有限 \(\beta>0\)，令
\[
 b_\beta=(e^{4\beta}-1)/(e^{4\beta}+3),\qquad
 r_\beta=E\tau_1\tau_2\in(0,1).
\]
精确条件均值 \(M=b_\beta(\tau_1+\tau_2)\)，故
\[
 e_{\{1,2\}}(M)-e_{\{1\}}(M)-e_{\{2\}}(M)
 =2b_\beta^2r_\beta(1+r_\beta)>0.
\]
因此“正场 \(V\) 次模加 \(e_A\le V(A)^2\) 推出孔预测容量次模”的通用机制失败。在此两变量边缘，精确影响为 \(r_\beta\)，方差比恰为 \((1-r_\beta)^{-1}\)，也说明 HG17 类型常数不能一般地删去。这是一个解析的原 NN 有限域接口反例，不是原无限临界命题的反例。

仍未支付：连片宏观孔、实际自由表面可和性、随大量新增孔仍可控制的行和、固定 smooth trace 对微观非线性余量的可测近似，以及原 connected 四点非退化转移。没有从 bulk 包络二维求和发散反推实际 \(\sum\Xi\) 发散。没有将 Newton/随机游走容量、Gaussian 边界公式或猜测表面指数作为 Ising 结论。

完整原题的固定 \(c\)、\(\Delta\in(1/2,1)\)、全实网格无子列强 \(\mathcal S'\) 法则及全部实 Schwartz 混合矩、非 Gaussian、完整 OS/clustering、分离点光滑、精确 Riesz 二点与所有有限像 Möbius/SCT，始终保持为原完成标准，未被本稿证明或严格否定。

## 4. 采用入口、实际阅读与身份

主稿 AP 与其完整正式审查均全文读过。首轮输出中 AP 正文中段被截断，随后补读 LF260--448，填满实际缺段；AP review 全部 193 LF 已读。SI 主稿四个区段 LF1--120、121--159、160--245、246--322 拼合为全文；SI review 全部 155 LF 已读。

关键采用关系是：AP AR1/AR7 支付 canonical 孔核及唯一性；AP AR8 支付真实响应；AP AR26--27 支付正孔势上界；SI4 与 SI22 支付幂包络和单孔增益；SI26--27 支付二值条件方差；AP AR5 及 review §7--8 绑定 LS/NC 的 \(N_a,Z_a,\varepsilon_a\) 接口。新读取 NC 正文仅 LF1--95，另有 SI/NC 关键词定位。没有给未重新阅读全文的 NC/LS/BS/IF 祖先新增审票。

| 采用或读取文件 | Bytes / LF / CR | SHA-256 | 普通 blob |
| --- | ---: | --- | --- |
| work/aperture-response.md | 32384 / 448 / 0 | 26cf8ceaf01961fc95b5e28c2ba08f720e3931e455fbe578fd98b6ab3e07331a | f543fe7e8768325c8f50864c4f9aa7ed6dd97078 |
| work/review-aperture-response.md | 15849 / 193 / 0 | a87fe94847d4c503819351c50810b4a13324818cdc978a73ec73656098777b1e | ff0a926879b1c34f1db86f918ddd685b1a976a09 |
| work/surface-influence.md | 25961 / 322 / 0 | cfd136a6ccbb2139cb4f11c1e441de726d205e89eef0512a1da185874e17794b | 7be21d4a949b699b20478e2002b7da42b05fa3c2 |
| work/review-surface-influence.md | 10949 / 155 / 0 | a2f521b92aed8f3e168e70d1bcad0ac498f12e16a5dfc40585353996633954e0 | 5c73c79851172bd94b9c7669234adc48bd81302b |
| work/nonlinear-channel.md，仅局部新读 | 33012 / 634 / 0 | b1900b8670f9261e2fb0ab09d4a1435ea88205d2767199b35debb97e78b136f7 | 835dfc13605f2354484e61d7594826e51b418dac |

必读规则和题面全部实际读取；还完整读取了 `/tmp/ising337-batch013-inputs.json` 中固定远端 guide 与 inputs。两份 guide 均只读，没有打开 `AGENTS2.md`。

| 输入 | Bytes / LF / CR | SHA-256 | 普通 blob |
| --- | ---: | --- | --- |
| 本地 AGENTS.md | 998 / 31 / 0 | 800d88d9bd8e3b3763e1a6ab16c66efe6aec7b87a923f0382622a5b39a8b0f43 | 7420ad91d0284bae8b03d6ade14b414c04de92a6 |
| 固定远端 AGENTS.md | 817 / 30 / 0 | 49ff520dbef71839bf31dc590e8e94e1795d5ef27eb247341e09a6d159f16e25 | 0f0b092d419aeb62b1cccce22a8c66929b38e05a |
| ENTRY.md | 5979 / 67 / 0 | 0f48c60de105a45a31f733a54a65ca5700bff9055fb0b71f6dab12701e1a1ce8 | 347462557b94dbc2fe74460f361b75fd25f2c179 |
| input/problem.md | 2354 / 18 / 0 | 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634 | 30a1064c0386821a8a3653fa52eb0e8791b92a76 |
| input/README.md | 1567 / 19 / 0 | 3fd0386de280cd236b310f326a26727039022d01bfb79aaa0a317d03d51ae76d | 02994cf624af7409a69c93abdee6c6632034bc06 |

## 5. 原始来源与可供独审的本地原页

**DSS：** J. Ding, J. Song, R. Sun, *A New Correlation Inequality for Ising Models with External Fields*, [arXiv:2107.09243v3 PDF](https://arxiv.org/pdf/2107.09243)。本次新读 renderer LF38--141 的模型、signed 场 Theorem 1.1、Corollary 1.3、Remarks 1.2/1.4，并读到 LF195。完整主定理证明依本次全文读取的 SI/AP 正式审查绑定；没有虚称本批重审全部双归纳。

**GHS：** J. L. Lebowitz, *GHS and other Inequalities*, CMP **35**, 87--92 (1974)，[作者原 PDF](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf)。全部 renderer LF0--201 已读；因公式 OCR 缺失，实际下载并核看 pp.87--91 五张原页，覆盖 GHS (1.8)、(2.3)、(2.5a) 与完整证明到 (2.17)。其 GHS 归属仍为 Griffiths--Hurst--Sherman。网页 screenshot 的文字占位未计作图像读取。

原 PDF 在 `/tmp/hg013-lebowitz-ghs.pdf`，**545349 bytes**，SHA-256 **6a2d4be706b72c7c1a040b27ce95fbc3e65c4fa05cc975909d61801f36e51e20**。已实际查看的图像依次为 `/tmp/hg013-lebowitz-page-1.png` 至 `/tmp/hg013-lebowitz-page-5.png`，对应印刷 pp.87--91；root 或独审可直接读这些原页。

Ising 容量/逆相关矩阵与自由表面可和性的定向检索未找到本稿可采用的对应原始定理；搜索中的均场、级数、数值和高维结果均未进入证明。没有从搜索失败断言文献不存在。

## 6. 形成与独审重点

作者独立形成候选、正场集合公式、两孔核、DSS 条件影响比较、有限振幅谱隙、条件尾极限、各几何计数和六点反例。root 提供范围与已审入口，在作者发送具体候选后要求清楚定位 SI/AP、区分有限/无限投影及常数；没有提供数学推导。一般 GHS、条件影响法及 SI/AP 既有内容的归属在正文保留，不冒称本批首创。

建议非贡献者完整读主稿，不仅检查摘要。较易发生因子或量词错误的点为：

- HG12 的同一半空间因子被上下两侧平方，直平面边只在最近邻孔对存在。
- HG14 的 TV 是均值差的一半；signed 共同场由 DSS 移去后才用零场 GKS。
- HG19 的特征值属于非负自伴平均投影；每点速率一的间隙是 \(1-\rho\)，随机扫描每步则除以孔数。
- HG21 先对固定剩余平面证明尾平凡，再作反向鞅；不跨越未经支付的无穷孔条件极限。
- HG25 保留 \(\varepsilon_a\) 的无速率性质；HG30 孔数/间距变换给 \(L^{-2}\)，HG31 的线性项平方根给 \(a^{2-2\Delta}\)。
- HG40 只否定通用次模接口，不构成原完整临界命题的反例。

## 7. 执行账与最终处置

新数学程序 **0**；旧 checker 重跑 **0**；模拟 **0**。一次 PDF 下载、一次五页 Poppler 渲染为来源阅读。六点公式与两孔权重均解析推导，没有数值校准或新枚举文件。

元数据和定界符检查均按 `uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python ...` 执行；主稿末次作者编辑之前的显示/行内定界符已平衡，最后冻结回执再记录两文件身份。一次长 `apply_patch` 编排调用因 JS 字符串换行语法失败，未执行任何文件写入；拆成两次合法写入后完成，没有数学结果依赖该失败调用。

作者已全文回读主稿初版，再对末次小编辑核对实际补丁；编辑只澄清半空间场下标、有限能量常数、几何常数依赖与两变量取等说明。本作者冻结稿等待独立审查，原题 **OPEN**。
