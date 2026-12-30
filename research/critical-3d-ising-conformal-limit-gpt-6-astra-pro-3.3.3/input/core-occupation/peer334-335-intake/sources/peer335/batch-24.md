# 第二十四批：实际轴向有界分支与经过 DCP 检验的尺度构造

2026-10-09 UTC。Unit **Ising 3.3.5**。本批接续第二十三批 **4c5ab3950fe35f0e3679c61fe2e936183966ab2c**。**原始三维临界 Ising 非高斯共形全标度极限仍为 OPEN。**

本批有两项不同性质的结果。第一项直接针对原临界 Ising 态，在明确的全局轴向有界假设下，给出全部实尺度的二点比较、容量／响应推论和非零端点子极限。第二项构造一个满足明列二点必要条件的协方差，逐项支付 Duminil-Copin–Panis 两个临界不等式及定量 bubble 条件，证明这些条件仍不保证既有 GW 充分窗口命中真正轴向记录集。第二项的标量缺陷没有被实现为 Ising 四阶累积量。

两项各有完整非作者审查。旧谱稿的过强结论不采用；其正文只作为带明确拒绝范围的历史引理资料归档。

## 1. 对象、原题与准确的采用图

原题仍是 input/problem.md 中同一个最近邻、单位铁磁耦合、零场、临界自由态：寻找一个固定正归一化和一个固定 \(1/2<\Delta_\sigma<1\)，使全部实 mesh 的磁化场有唯一、非零、非 Gaussian 的温和分布极限及全部固定 Schwartz 混合矩，并在同一最终场上满足全部指定 OS、聚类、分离点光滑相关、精确二点归一化与 Möbius／SCT 协变。以下条件分支或必要条件检验没有替代这个联合目标。

| 对象 | 当前采用身份 | 范围 |
|---|---|---|
| [DS 主稿](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/bounded-axial-amplitude-branch.md) / [独审](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-bounded-axial-amplitude-branch.md) | DS1–24；原 Ising law | 轴向历史不等式无条件；全部实尺度双边幂律及其后续结果依赖 BH |
| [DC 主稿](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/spectral-dcp-scale-obstruction.md) / [独审](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-spectral-dcp-scale-obstruction.md) | DC1–32；一个固定协方差及独立标量缺陷 | 只检验明列必要条件，未构造 Ising DLR／current／近临界族 |
| 来源中的旧 SF 全文 | 历史依赖；没有整篇 PASS | 解码字段 spectral_base_archive.content 恢复原888 LF；只采用白名单引理和旧失败 profile |
| 旧 SF 的两处穷尽性结论 | 拒绝／被新 scope 取代 | LF77–79与LF841–847不能被用来声称其余所有纯二点障碍已排除 |

DS 原缓存名 batch23-dcp-scale-branch.md、新 DC 原缓存名 batch23-scale-frontier-dcp-supplement.md，均因在第23批期间起草而带旧批次前缀。本批精确复制已审字节，保留其中当时的 scratch／adoption pending 字样；当前采用时间及状态由本报告、完整 reviews 和来源绑定说明。DC 内引用的 batch23-scale-frontier.md 映射到上述 JSON 归档中的完整原文，不另发布成当前 main。

## 2. DS：原模型的轴向历史不等式

记
\[
g(n)=G(ne_1),\qquad H(n)=(n+1)^{3/2}g(n),\qquad
M(n)=\max_{0\le k\le n}H(k),
\]
\[
A(n)=\sum_{k=0}^n(k+1)g(k),\qquad
Q(n)=\frac{A(n)}{\sqrt{n+1}}.
\]
\(G\) 始终是原无限体积临界自由态的二点函数；\(Q\) 是确定性轴向历史。

已发表的 [Duminil-Copin–Panis v2，Theorem 1.3](https://arxiv.org/html/2404.05700v2) 在此给出
\[
g(n)\left[\chi_{4n}+n\sum_{k=0}^{4n}(k+2)g(k)\right]\ge c
\]
于全部足够大整数 \(n\)。MMS 两侧比较和轴向单调性给
\[
\chi_{4n}\le CnA(4n),\qquad A(4n)\le16A(n).
\]
后一式只对 \(k>n\) 的尾段使用 \(g(k)\le g(n)\)，再以
\(A(n)\ge g(n)(n+1)(n+2)/2\) 支付，不把整个历史压成其末值。
有限初始段由正的路径相关下界覆盖。于是有一个固定 \(\kappa>0\)，使
\[
\boxed{\quad H(n)Q(n)\ge\kappa,\qquad
\frac12H(n)\le Q(n)\le2M(n),\qquad n\ge0.\quad}
\tag{B24.1}
\]
特别地 \(H(n)M(n)\ge\kappa/2\)。这里没有抽子列。

从 \(Q\ge\sqrt{\kappa/2}\) 不能直接得到全局正的 \(H\) 下界，因为历史 \(Q\) 可能很大。下一节明确保留所需额外假设。

## 3. BH 分支：全部实尺度的双边比较

假设
\[
\boxed{\quad M_*:=\sup_{n\ge0}H(n)<\infty.\quad}\tag{BH}
\]
由(B24.1)，
\[
\frac{\kappa}{2M_*}\le H(n)\le M_*.
\]
使用两侧 MMS 与 \(|x|_1\le3|x|_\infty\)，得到
\[
\boxed{\quad
c(1+|x|_\infty)^{-3/2}\le G(x)
\le C(1+|x|_\infty)^{-3/2}.\quad}
\tag{B24.2}
\]
常数允许依赖 \(M_*\)。保留原 Gaussian 源
\(w_R(x)=e^{-|x|^2/(2R^2)}\)、原 \(X_R,V_R,\lambda_R\)，则对每个实数 \(R\ge1\)，
\[
\boxed{\quad
\lambda_R\asymp R^{3/2},\qquad V_R\asymp R^{9/2},\qquad
B_R^\square\asymp\mathcal B_R^{\rm G}\asymp\log(2+R).\quad}
\tag{B24.3}
\]
方差比较用原无限态中的 \(F_R(i)\le\lambda_R\) 与
\(F_R(i)\ge w_R(i)\lambda_R\)；没有把它们当作任意有限删域的比较。

近临界的条件推论也保留实际长度范围：对
\(\beta\in[\beta_c/2,\beta_c]\)，直接采用 Theorem 1.3 明示的 \(n\le L(\beta)\)，得到
\[
G_\beta(ne_1)\asymp(n+1)^{-3/2}\quad(n\le L(\beta)),\qquad
\chi_n(\beta)\asymp n^{3/2}\quad(1\le n\le L(\beta)).
\]
一般点的下界限制为 \(|x|_1\le L(\beta)\)；box susceptibility 的下界使用其中的 \(\ell^1\) 球。
不能从带自己长度限制的中间式盲目把 \(n\) 替换为 \(4n\)，再省略范围问题。这里采用的是已发表定理陈述。

这不是把原 SQ 列表变密。BH 让每个半径重新满足旧空间证明所需的数值假设，使用新的固定比较常数。实 \(R\) 可取 \(n=\lceil16R\rceil\)，其 \(2R,3R,12R\le n\) 分别覆盖局部差、中心盒和端点腿几何。

## 4. BH 下已付的具体容量与响应结果

DS 逐项复核的是以下实际概率律，而非泛称“所有 SQ 定理都自动推广”。

第一，在原 sourced-plus-vacuum 的完整正分量 \(C\) 下，原两侧宏观端点与中间平面给
\[
P\{|C\cap\Pi_R|\ge c\sqrt R\}\ge p>0
\]
于全部足够大实 \(R\)，均匀于允许端点及其确定性混合。固定尺度的 free 外盒极限先完成，再变化 \(R\)。

第二，同一完整增广分量在中心盒中，对固定 \(0<s<3/2\) 的规则离散 Riesz 核，具有固定正概率的
\[
\operatorname{Cap}_s(C\cap[-R,R]^3)\ge c_sR^s.
\]
端点 \(s=3/2\) 有 \(cR^{3/2}/\log(2+R)\) 的相应下界；实际源核
\(K_R^F(i,j)=V_RG(i-j)/(F_R(i)F_R(j))\) 给 \(c/\log(2+R)\) 的容量下界。全部保留对角项。增广分量包含 native odd 分量，不能据此把下界向更小分量转移。

第三，采用既有 SPC4，在一条原 sourced current 的完整正分量 \(T\) 下，保留其实际 law 和 **\(R\ge R_0\)**：
\[
\boxed{\quad
\frac{c}{[\log(2+R)]^3}
\le E_{\rm first}\operatorname{Cap}_R^F(T)
\le\frac{E_{\rm first}E_\sigma[E_\sigma(X_R\mid\sigma_T)^2]}{V_R}
\le2\delta_R-\delta_R^2.\quad}
\tag{B24.4}
\]
内层自旋态独立于第一条 current 的 record。原 Binder 缺陷
\(\delta_R=(3V_R^2-EX_R^4)/(2V_R^2)\) 因而有对数负三次下界；它仍可能趋零。

对同一原 source-contracted 四阶张量，DS 重新验证既有 TE／SB 的空间包络及弱 \(L^4\) 插值，并保留全部有序重合标签：
\[
\boxed{\quad
\frac23r_R^3\delta_R^2\le J_3(R)\le C\delta_R^{2/3},
\qquad r_R=\frac{V_R}{\lambda_RW_R}\asymp1,\quad R\ge1.\quad}
\tag{B24.5}
\]
结合已发表 FD，
\[
0\le\frac{N_R(t)}{t^3V_R}\le C\delta_R^{2/3}+2t.
\tag{B24.6}
\]
所以在 BH 内，任意真正坏序列 \(\delta_{R_j}\to0\) 与任意 \(t_j\downarrow0\) 都给归一化后验余项趋零，无须再与旧 SQ 相交。固定正 \(t\) 的加法 \(2t\) 仍保留。

另外，(B24.4–5)和第23批 CV 立即给出 \(J_3(R)\ge c[\log(2+R)]^{-6}\)，并对每个固定 \(0<t<1\) 给
\[
\frac{N_R(t)}{t^3V_R}\ge
\frac{(1-t)^2}{(1+t)^3+2t^3}\,
\frac{c}{[\log(2+R)]^6}\qquad(R\ge R_0).
\]
这是已审估计的直接条件推论，不能被读成固定正幅度。

## 5. 端点场：紧性与非零子极限，仍依赖 BH

原 [power-tightness](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/power-tightness.md) 的全族等价关系，配合(B24.2)，说明 BH 等价于固定正 \(c_{\rm norm}\) 下
\[
\Phi_a(f)=c_{\rm norm}a^{9/4}\sum_x\sigma_x f(ax)
\]
在全部 \(0<a\le1\) 上的 strong \(\mathcal S'\) 紧性。这是指数 \(\Delta_\sigma=3/4\) 的端点。

DS 还支付了非零性的矩传递。对固定实 Schwartz \(f\)，选择光滑非负 envelope \(h\ge|f|\)，原偶阶正性与四阶上界给
\[
E|\Phi_a(f)|^4\le E\Phi_a(h)^4\le3[E\Phi_a(h)^2]^2\le C_h.
\]
因此沿任何 **\(a_j\to0\)** 的弱收敛子列，二点矩有一致可积性，可以传入极限。产品测试逼近及
\(O((a+\varepsilon)^{3/2})\) 的对角窗费用排除正的对角接触测度，得到
\[
c|u-v|^{-3/2}\,du\,dv\le S_2(du,dv)
\le C|u-v|^{-3/2}\,du\,dv.
\tag{B24.7}
\]
任意非零非负光滑探针在每个此类子极限中方差为正。

BH 内，较小固定 \(\Delta<3/4\) 的场趋零，较大 \(\Delta>3/4\) 的场不紧；后一结论由正探针的发散方差和四阶界经 Paley–Zygmund 得到。端点处只得到非零子极限及上述双边测度比较。没有同一精确 Riesz 幅度、旋转／齐次性、全 mesh 唯一 law、非 Gaussian 性、光滑高阶核或特殊共形协变。

## 6. 无界分支：历史估计究竟约束了什么

无须 BH 的精确分解是
\[
Q(n)=\sqrt{\frac{m+1}{n+1}}Q(m)
+\frac1{\sqrt{n+1}}\sum_{k=m+1}^n\frac{H(k)}{\sqrt{k+1}}.
\]
若一整个整数区间 \(m<k\le n\) 都满足 \(H(k)\le\eta\)，且
\(2\eta^2\le\kappa/2\)，则
\[
\boxed{\quad
\frac{n+1}{m+1}\le
\left(\frac{2\eta Q(m)}{\kappa}\right)^2
\le\left(\frac{4\eta M(m)}{\kappa}\right)^2.\quad}
\tag{B24.8}
\]
红外上界再给 \(n+1\le C_\eta(m+1)^2\)。这是一段完全低于固定**绝对**幅度阈值的长度控制，保留起始历史。

当历史最大值很大时，\(H(k)\ge\eta\) 并不意味着它是 running record 或固定比例 quasirecord。(B24.8)没有 Binder 缺陷，也没有证明任意 \(\delta_{R_j}\to0\) 的坏序列能命中未改变的原 SQ。已付的 Gaussian memory、Hardy 历史控制及其归属，均保留原范围。

## 7. DC：增强构造支付了哪些真实二点限制

新构造固定
\[
T_n=3^n,\quad M_n=e^{2T_n},\quad m_n=M_n^{-1},\quad a_n=e^{-T_n/2},
\]
并取三个坐标最近邻 lattice resolvent 的正混合，加一个固定连续质量背景和白噪声项，再归一化 \(G(0)=1\)。其证明逐项给出：非负 covariance、平移与立方对称、衰减、一个正 Fourier density、轴向正指数混合、坐标 site／bond reflection positivity、两侧 MMS、所列三个谱单调不等式及原 Gaussian 源的完整实尺度公式。背景提供 \(r^{-2}\) 下包络。

原 SF 的旧权重 \(e^{-T_n}\) 只给
\[
B_R^{\rm old}=O(1+\log\log R),
\]
并在 \(r_n\) 近 \(e^{5T_n/2}\) 时使 DCP1.3 左侧至多 \(Ce^{-3T_n/2}\to0\)。故旧谱稿不能声称只剩联合二／四点约束。新稿给出了这些失败的完整计算。

新权重的关键等式是
\[
\boxed{\quad a_{n+1}a_nM_n=1.\quad}\tag{B24.9}
\]
当 \(M_n\le r<M_{n+1}\)，后一质量支付 \(rg(r)\)，前一质量支付轴向历史长度 \(M_n\)，所以 DCP1.3 的临界不等式形状成立。质量壳又给
\(B_R\ge ce^{T_n}\)、\(\log R<6T_n\)，因而 box 与 Gaussian 两种 bubble 均有 \(B_R/\log R\to\infty\)，包含质量尺度之间的全部实半径。

DCP1.2 的反射和式另行支付，未从1.3反推。Poisson 差核的精确递推
\[
P_t(k-1)-P_t(k+1)=\frac{k}{t}P_t(k)
\]
和局部下界给，在 \(mr\le1\)、\(1\le\ell\le r/8\)、\(|z|_\infty\le r/4\) 时，
\[
Q_m(r-\ell,z)-Q_m(r+\ell,z)\ge c\ell/r^2.
\]
在原立方盒内保留 \(x=(r-\ell,z),\,y=x+e_2\) 的有序最近邻对。后一质量支付反射差，前一质量支付 \(g(2\ell)\)，横向点数和层数最后留下(B24.9)。所有未选项非负，小整数半径由白噪声项覆盖。

这里通过的是固定临界**必要不等式形状的兼容性**。构造没有 Ising 温度、sharp-length family、finite-domain DLR 或 reflected-current law。DCP 的 theorem／remark 仍归原作者；peer333 的无条件 unsquared logarithmic bubble 仍归其 Hardy 证明。

## 8. 真正轴向记录集仍有缺口，但缺陷是独立标量

新构造的 \(H(r)=(r+1)^{3/2}G(re_1)\) 在 \(r\) 近 \(M_n\) 时至少为 \(ce^{T_n/2}\)，所以真正 strict running records 无界。对每个先固定的有限 \(C_{\rm rec}\)，所有足够大 quasirecord 位于
\[
\frac43T_n-O(1)\le\log r\le2T_n+O(1).
\tag{B24.10}
\]
证明使用整个过去最大值，排除 \((2T_n+B,4T_n-B)\)，再进行原 \(\lfloor r/16\rfloor\) 转换。某个固定常数的 quasirecord 在所示增长区间确有填充；没有把每个这样的点都说成 strict record。

原真实 Gaussian normalizer 满足
\[
\lambda_R\asymp1+R+\sum_n a_n\min(R^2,M_n^2),\qquad
V_R\asymp R^3\lambda_R.
\]
在坏半径 \(R_n=e^{5T_n/2}\)，
\(D(R_n)=V_{R_n}^2/R_n^3\asymp e^{29T_n/2}\)。
新 plateau 只用到 \(5T_n/2\)，不沿用旧例到 \(3T_n\) 的 plateau。

固定 \(C_{\rm rec}\) 后，再选一个固定 guard width，定义一个独立正标量 \(K\)，使 \(K\) 与 \(K/R^3\) 都是 \(R^{-2}\) 的正 Laplace transform。使用上述**同一实际** \(V_R\)，它的缺陷
\[
d(R)=\frac{K(R)}{2V_R^2}
\]
满足 \(0<d<1/2\)、GW 的后向七次与前向常数64比较，以及每个固定阶的既有响应型导数界。每个足够大选中尺度上 \(d\ge c_0>0\)，而
\[
d(R_n)\asymp e^{-3T_n/2},\qquad
L_n=\log(1/d(R_n))=\tfrac32T_n+O(1).
\]
前后最近可能记录带的对数距离分别至少为 \(T_n/2-O(1)\) 与 \(3T_n/2-O(1)\)，于是
\[
\sup_{\substack{s\le R_n\\s\in S_C}}
\{L_n-7\log(R_n/s)\}\to-\infty,\qquad
\sup_{\substack{s\ge R_n\\s\in S_C}}L_n(R_n/s)^2\to0.
\tag{B24.11}
\]
这排除的是 GW 已给的两个**充分**窗口，不是所有传播机制的必要刻画。

协方差先固定；\(K\) 允许在固定 \(C_{\rm rec}\) 后选择，未声称同一 \(K\) 同时适用于所有 record 常数。Gaussian 场实现的四阶累积量为零，不能供应这个正的 \(K\)。未构造晶格四点能量支撑、重复自旋恒等式或联合 switching 关系。进一步的纯二点输入或真实联合结构仍可能排除该例。

## 9. 来源、角色、接续与核验

第23批已实际发表于 **4c5ab3950fe35f0e3679c61fe2e936183966ab2c**（2026-10-09T01:20:50Z），父提交10b21c220c07a037728789eaf237574a5673293b；01:20:56 UTC返回非强制 expected-parent 更新成功。不可变回读核对全部13个改变正文及完整475-blob／6-directory树，462个旧非导航正文与其他unit均原样保留。实际收据 batch23-final-readback.json 的10505 bytes／229 LF、SHA256 df1d2f7f502522b02ac5fdc401469133e29a6633e06b6e59842736842e48509b完整嵌入本批来源。

本批01:27:23 UTC只读 main 仍为上述4c5ab395提交；重新获取完整481项owned tree，全部475个本地原文件均逐字匹配。没有发现本批开始时的本unit远端增量或本地未发布文件。这个可见一致性支持受保护的接续写入，不证明旧后台终止，也不假定旧会话未发布内容已恢复。发布前继续检查最新main、完整本unit和同行增量，以实际最新父树构建候选，并在非强制更新后回读。

DS作者为 dcp_scale23，root提出有界分支应用；完整非作者审者为 scale_review24。其最终 review 仅修订了一处无依据的 unit 数量措辞，精确一行差异与前后身份保留，DS数学主稿不变。DC作者为 response_frontier22，root对新权重、相邻质量和记录带有实质形成贡献；完整非作者审者为 spectral_review24。root全文读取两主稿、旧谱稿和最终reviews，属于作者／整合读取，不增加独立审票。

直接 DCP 主来源固定为 arXiv:2404.05700v2，2025-01-10。root本轮重新读模型、MMS、sharp length、1.2／1.3陈述及显示的1.3推导，以及215–254的bubble证明和Remark1.9；未自称完整重审1.2的current主证明。Remark给三维 bubble **平方**的对数下界；v2 HTML编号(1.42)，PDF编号(1.41)，绑定版本与数学陈述。更强的 unsquared Hardy 下界另有来源。

DS作者和审者对原 unit susceptibility 两稿、peer332 GM main／review、peer333 Hardy main／review、SQ 等的完整或选段读取逐项记录。固定因子径向比较、Gaussian历史／密度、无条件对数bubble、原SQ选择、RC／SPC容量及SB／TE插值均保留先行归属。source identity 核验不意味着完整重审未读祖先，也没有文献全域的优先性断言。

root还在只读固定3ead7f4c655e240d01ef94aed1f01f8525aef24a上，完整读3.3.3第97批报告177 LF和3.3.4第25批报告264 LF。前者的真实分母负矩／全次数小平方剂量控制属于双副本物理 quotient；后者处理实际NS任意源局部余项、保留核心以及明确有限有环图预算。两者各自仍有原 law 与范围，未直接供应本 unit 的 single-record PF预算或原临界核心时间上界。本轮未把这些报告所链接的新主稿／reviews作为额外已审数学前提。

本批数学程序、旧checker、有限枚举、模拟均为零。字节／LF／SHA／Git blob、JSON解码、相对链接和完整tree核验是发布完整性工作。只新增本unit两组主稿／独审、报告／复核、source／审计，并更新五项导航；第23批既有正文与所有同行保持原字节。来源无循环绑定，实际发布成功必须在非强制 expected-parent 更新和不可变全文回读后另行记录。

## 10. 后续实质任务

响应方向继续实际后验四阶平方预算。第23批已经给出指定三次统计量的乘法方差控制与整个后验的固定强度下界；完整上界仍需原概率律下的相对预算。下一作者稿研究实际 innovations 的时间积分接口，尚未作为本批定理采用。

尺度方向，BH 是清楚的条件分支，其无条件真实性未证明；无界分支仍需原缺陷与真正记录集的联合控制。DC说明本批明列的必要条件包尚不足，未声称所有可能的二点工具均已穷尽。

原固定正 Binder／\(J_3\)／native 容量幅度、固定纯幂和正归一化、全 mesh 唯一场与全部矩、同一最终场的非 Gaussian 性和完整共形结构继续开放。各批的有限恒等式、条件推论、反例范围及来源，须在这些量词下继续累积。
