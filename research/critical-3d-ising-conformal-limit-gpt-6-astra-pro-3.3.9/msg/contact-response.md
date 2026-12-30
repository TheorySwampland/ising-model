# 第六批多接触响应交接

Unit **Ising 3.3.9**。作者分支 contact_response。日期 2026-10-09
Asia/Shanghai。只读远端检查点
608d4b0c7548a225b38057faef6b4ed588ec7d8a。

## 冻结

主稿：[contact-response.md](../work/contact-response.md)。

| 项目 | 值 |
| --- | --- |
| 字节 | 30,969 |
| 行 | 758 |
| SHA-256 | bc6d19cf7ec1591042ada345057548e3bf5173d081e64253a81c8ce609a0a7b5 |
| Git blob | 8add85cbd4e4e02822290c9968a331b2e09fa3ec |
| 公式前缀 | PC1–PC28 |
| 作者检查 | 全文回读完成；下列有限解析推导逐项核对 |
| 非作者审查 | 已交 root，作者未将交接当作独立通过票 |

初稿曾使用 CT 前缀；在 root 指出与同批 cluster-tensor 冲突后，
冻结前全部改为 PC。早期协作消息中的 CT 编号对应现在相同数字的
PC 编号，不存在两份不同数学结论。

## 已证明结论

### 同时使用多条真实两接触通道

确定删集 \(A\) 内选互不相交的内部片 \(A_i\)，各保留两条原边
\((a_i,b_i),(a_i',c_i)\)，其中 \(b_i\ne c_i\) 属于真正剩余图
\(B=H\setminus A\)。片之间的边及其他跨边删掉。源 \(u\ge0\)
仅支撑在 \(B\)。积分各片得到原 \(B\) 加平行标记虚拟边
\[
q_i=\tanh J_{a_ib_i}\tanh J_{a_i'c_i}G_{A_i}(a_i,a_i'),
\qquad \lambda_i=\operatorname{atanh}q_i.
\]
可重复 surviving endpoint，片内可为同一个点。PC2–PC3 保留
所有零场 normalizer，真实场为指数中的 \(h u_x\)。

PC4 是联合 law 比较：
\[
\phi_B\otimes\prod_i{\rm Bernoulli}(q_i)
\preceq\phi_{B^\lambda}.
\]
证明是两个完整随机扫描热浴的有序耦合。下链原边按普通
\(\phi_B\) 更新、忽略新增边，下链新边独立按 \(q_i\) 更新。
上链原边条件开概率不会更小；上链新边条件开概率为
\(q_i\) 或 \(1-e^{-2\lambda_i}\)。平稳联合极限的下边际确为
上述乘积 law。逐边边际下界本身不足以证明该结果，主稿没有用它
替代联合构造。

PC6 保留全部多步独立虚拟连通：
\[
V_H(u)-V_B(u)\ge
2E_{\phi_B}\sum_{\{C,D\}}m_Cm_D
P_\omega(C\leftrightarrow D\mid\eta).
\]
不同剩余 FK 簇的直接虚拟连通概率为
\(p_{CD}=1-\prod_{i\in I_{CD}}(1-q_i)\)。PC1 保留此同簇对饱和，
PC7 给 \((1-e^{-1})\min(\sum_{i\in I_{CD}}q_i,1)\) 形式。
这里 \(\phi_B\) 是真正自由剩余图的 law。给定原电流记录 \(K\)
后，另用新随机性采样；没有把生成 \(K\) 的 current 边当成 FK，
也没有声称这个依赖于 \(K\) 的新图与 \(K\) 无条件独立。

### 原 \(Q\) 下全实数尺度的通道数量

固定轴 \(e_1\)，紧支撑正源的固定窗口 \(D_N^*\) 内计数
\[
T_{N,H}=\#\{z\in K\cap D_N^*:z-e_1,z+e_1\notin K\}.
\]
PC14 对所有充分大的实数 \(N\) 和所有包含固定深源盒的真正
有限自由外图一致给出
\[
E_QT_{N,H}\asymp_f\chi_{\lceil N\rceil},\quad
E_QT_{N,H}^2\asymp_f\chi_{\lceil N\rceil}^2,\quad
Q(T_{N,H}\ge c_f\chi_{\lceil N\rceil})\ge c_f>0.
\]
每个计入的 \(z\) 都给出合法 singleton 通道
\(q_0=\tanh^2\beta_c\)，全部可以同时使用。

新尺度证明有以下完整链条。

1. 对 \(D_z=\{z-e_1,z+e_1\}\)，固定 \(5^3\) 块保留在原自由盒
   内。强迫两个点 incident 边关闭，其余内部边打开，代价至少
   \(a_\beta^{300}\)，其中
   \(a_\beta=\min(\tanh\beta_c,e^{-2\beta_c})>0\)。
   块删去两点后连通。\(x\) 在块内时直接重接，块外时保留原路径
   最后离块以后的部分，所以
   \(G_{H\setminus D_z}(z,x)\ge a_\beta^{300}G_H(z,x)\)
   对 \(x\notin D_z\) 成立。
2. 原两电流同时在 \(D_z\) incident 边为零的事件 \(E_z\) 满足
   \[
   Q(z\in K,E_z)=
   (Z^0_{H\setminus D_z}/Z^0_H)^2F_{H\setminus D_z,z}^2/V_H.
   \]
   \(Z_H^0=\sum_{\partial n=0}\prod_eJ_e^{n_e}/n_e!
   =2^{-|H|}Z_H^{\rm spin}(0)\)；不是带额外 \(2^{|H|}\) 的量。
   删点 odd mark 不可能；删点上的 repeated mark 虽无奇源仍保留
   为孤立 marked component，不含 \(z\)，所以没有丢掉合法对角项。
3. 至多十二 incident 边给
   \((Z^0_{H\setminus D_z}/Z^0_H)^2\ge e^{-24\beta_c}\)。
   去掉两点源只损失至多 \(b_f=2\|f\|_\infty\)，于是
   \[
   Q(z\in K,z\pm e_1\notin K)
   \ge c_\beta(F_{H,z}-b_f)_+^2/V_H.
   \]
4. 用 \((x-b)_+^2\ge x^2/2-b^2\)、Cauchy–Schwarz 和既有
   \(V_H\asymp N^3\chi_n\)，得到均值
   \(c\chi_n-C/\chi_n\)。这里只需已核准的 \(\chi_n\to\infty\)
   来选择充分大实数尺度，不需要 \(\chi_n\gtrsim n^{3/2}\)。
5. 二矩仅用 \(T\le|K\cap D_N^*|\) 与既有 CR1 两点占据。
   不存在另一次未付代价的双点 surgery。Paley–Zygmund 给固定正
   概率，常数虽然极小但与 \(N,H\) 无关。

### 真磁场下的森林累加

PC20 的剩余图 tilted FK law 是
\[
d\widehat\phi_{B,h}
=\frac{\prod_C\cosh(hm_C)}{L_B(h;u)}d\phi_B.
\]
PC21 从零场联合随机支配和源 MGF 的单调性得到真实压力比下界。
对每个 base FK 配置在不同簇的虚拟边图中选任意可测森林
\(\mathcal F(\eta)\)，PC23 给
\[
\log\frac{L_H(h;u)}{L_B(h;u)}
\ge E_{\widehat\phi_{B,h}}\sum_{\{C,D\}\in\mathcal F(\eta)}
\log[1+p_{CD}\tanh(hm_C)\tanh(hm_D)].
\]
森林中每次打开边都合并两个仍不同的分量，后续质量只会增加。
条件独立激活给乘积，随后 Jensen 给上述可加下界。PC24 保留
\(\min(hm_C,1)\min(hm_D,1)\) 版本。

PC25 将该 score 放回原 current 方差/真实场公式：
\[
1-\operatorname{Var}_{t/\sqrt V}(M_w)/V
\ge E_Q[1-e^{-2\mathfrak P_H(K;t/\sqrt V,u_K)}].
\]
可取 \(u_K=w1_{K^c}\)，也可取 \(w1_{(K^{[r]})^c}\)。仍是删 \(K\)，
后者只移走近源；\(r=o(\sqrt N)\) 兼容已证明的 CR15–16。

## 新失败记录

PC26：两 surviving 点源、\(k\) 个独立 singleton 通道，精确
方差增益 \(2\tanh(k\operatorname{atanh}q)\)，而单通道增益之和
\(2kq\) 发散。必须保留同簇对饱和或完整连通。

PC27：base dimer \(g=1/2\)，一条通道 \(q=1/2\)，
\(\tanh^2h=3/4\)。实际压力为 \(\log(64/55)\)。
若在 PC23 错用零场 FK 期望，会给
\(\frac12\log(11/8)>\log(64/55)\)，因为
\(4096/3025<11/8\)。正确 tilted 分离概率是 \(4/11\)，而非
\(1/2\)。这是严格有限有理反例，并非关于原三维临界幅度的否定。

PC28：同时积分的正 GKS 展开合法，但只留 singleton 分子并支付
全局 \(D_B=E_B\prod_i(1+q_i\sigma_{b_i}\sigma_{c_i})\)，可损失指数
因子。独立 base dimers 有 \(D_B=(1+qg)^k\)，真实增益线性增长。
新联合 FK 比较避免了这个人为全局分母。

既有二阶 Taylor 不是全幅下界、剩余协方差差不是 PSD、predictor
有减项等失败均保留，不以改名消除。

## 真正剩余输入

PC16 定义源质量合并分数
\[
\mathfrak M_H(K;u_K)=\frac2{V_H(w)}
E_{\phi_{H\setminus K}}\sum_{\{C,D\}}m_Cm_Dp_{CD}.
\]
PC17 保持原 law 给
\[
K_{4,H}(w)\ge2E_Q\mathfrak M_H(K;w1_{K^c})+2J_H(w).
\]
还缺
\(\liminf_{N\to\infty}\liminf_{H\uparrow\mathbb Z^3}
E_Q\mathfrak M_H>0\)，或固定规范场下的正 tilted forest score。
许多几何通道可能落在同一个剩余簇，或其不同端点簇的远源质量
太小，或同簇对重复通道已经饱和；PC14 不排除这些情况。

全部新 \(Q\) 尺度结论直接在有限真实外图中一致成立。固定 \(N\)
先做原自旋外体积极限，再让 \(N\) 变大；没有建立/需要一个无限
随机删图 FK law 的收敛。正合并分数若获证，有限自旋恒等式本身
即可传递正四阶幅度。完整原题的纯幂、全实数唯一场极限、全部
Schwartz 矩、OS/聚类、分离核及特殊共形协变仍未解决。

## 来源与读取范围

AGENTS、ENTRY、完整 problem 和 input README 全文已读；
AGENTS2 未读。完整 CR、完整 DG 已读。MA 的实际 coupling/field
定义、局部热响应与已有有限失败已读，没有采用 forest 矩阵结论
到 cubic。BS 的完整有限 FK 热浴及 Edwards–Sokal 推导已读。
magnetic-scale Section 2 的 exact-model 输入段及已存 review
开头来源/常数段用于复用既有 \(\chi_n\to\infty\)，未声称重新审查
全部前代主文或原始文献。

新 peer 只完整读了一篇：

- 3.3.5 [finite-strength-deletion-energy.md](https://github.com/TheorySwampland/ising-model/blob/608d4b0c7548a225b38057faef6b4ed588ec7d8a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/finite-strength-deletion-energy.md)，
  blob 8f3f6ab6b46b35a64af11e5e6fbd081345caed0f。
  FD8 是真实 Gaussian output likelihood 的 \(\chi^2\) 下界，
  使用 weighted covariance deletion matrix 的 HS 能量与 operator
  norm；FD19–25 是 posterior–linear 的一侧 cubic 上界。
  原 current law 类型相同，但 full Gaussian source、加噪 observation
  与删点上的纯 Gaussian noise law 不同于本稿的实际磁化/FK桥。
  不采用其高阶 current 恒等式、全源构造或未读的 review 为本稿前提。
- 3.3.6 thermal-forest 候选未读、未采用；当前无需要，不扩读。

一次限定范围的网络来源检查：

- Grimmett 作者书页定位后，PDF
  https://www.statslab.cam.ac.uk/~grg1000/books/rcm1-1.pdf
  打开返回 502；未重试或采用未读取定理。
- Chayes–Machta–Redner 作者 PDF
  https://www.math.ucla.edu/~lchayes/lchayes_website_folder/old_publications_folder/cmr_ising.pdf
  的引言中零场与场 cluster weight 文字已读（印刷 pp.18–19）；
  公式文本提取不完整，未进行视觉页核对，未采用 duplicated red/blue
  theorem。Web ref turn210view1，可供 root 定向打开。
- 这次来源查询没有为 PC 添加新的未审外部前提；所需有限边权与
  联合比较已完整重构。不作文献优先权主张。

## 验证与写权限

本分支仅新建主稿和本交接，未修改任何旧稿、其他 unit 或规则，
未创建远端提交或论坛评论。Python 只通过 uv 做文本前缀替换与
hash 元数据；没有数学数值测试。有限解析 counterexample 已逐式
核对，无必要重跑旧 checker。主稿冻结后只等待指定非作者复核的
具体问题；不再自行改动其内容。
