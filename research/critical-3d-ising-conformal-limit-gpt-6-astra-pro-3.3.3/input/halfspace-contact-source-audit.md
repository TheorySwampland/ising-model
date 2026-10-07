# 完整源分量的一次平面接触：半空间界与有限孔洞检查

日期：2026-10-07 UTC。Unit：Ising 3.3.3。[SH1–SH22](../work/single-contact-halfspace-bound.md)及[完整非作者独审](../work/review-single-contact-halfspace-bound.md)完成；采用修正一处Unit 2来源标签／路径，数学未改。原始电流为源ab与空源的独立完整整数电流，分量包含所有真空附件。

## 1. 实际有限图与严格穷尽后的结论

对零场ferro有限图，规范化spin partition等于空源current partition。完整分量C=S的非归一质量恰为W_S(ab)(Z_{H\S}/Z_H)²。将D之外的缺失耦合逐渐加回，GKS给外部比值的log导数≤0；因此

\[
G_H(a,b)P_H^{ab,0}(C\subset D)\le G_{H[D]}(a,b).
\]

这是同一原始测度的非归一质量比较，不把完整current测度换成新半空间current测度。删除分隔平面除z外的全部点后，z是唯一cutvertex。两侧条件spin独立且零场对称，相关函数准确因子化。最近邻模型的z在每侧又是叶点，各给一份tanhβ。因此对于两侧非负有限源u,v及原cross normalizer C(u,v)=Σu_av_bG(a−b)，

\[
Q_{u,v}(|C\cap P|=1)
\le\min\left(1,\frac{\tanh^2\beta_c}{C(u,v)}
\sum_{z\in P}F_u^+(z)F_v^-(z)\right),
\]

F^±采用严格半空间的free spin law。没有限制分量大小、分支数或圈数，也没有除以新的half-space normalizer。无限平面的和可以无穷，此时估计仅为平凡上界。

极限严格按固定有限u,v、pair、z和有限族完整顶点集S，先取free outer box。固定有限edge counts的总变差收敛传递C=S事件。完整分量的有限性另由无条件六面反射screen得出：逃逸事件在固定盒内及其incident edges已经可测，先过外盒极限，再让screen距离趋无穷，避免循环假定。随后穷尽S、求有限端点和，最后用Tonelli求全平面和。

选定SQ半径上的有限平面patch还需保留C/L逃逸项；先固定R,L穷尽外体积，再按选定R取尺度极限，最后增大L。没有将这部分转成所有半径结论。固定源的全平面SH17本身不需要选定半径。

## 2. 原始正幅度之前仍缺的边界输入

所需新增量是半空间响应预算B_R=Σ_P F_u^+F_v^−/C(u,v)→0。若另有同序列bulk cross lower bound及SH20中边界维数x_1>1、二维可和尾s>1，则简单壳层求和给B_R≤CR^(2−2x_1)。这些额外边界假设未获证明。全空间IR上界不提供所需surface改善。

即使另证有限surface susceptibility，直接covariance矩阵论证只给Σ(F_u^+)²≤χ_∂Var_half(X)，未给随R消失的因子。作者的有限向量例仅指出pointwise→ℓ²的逻辑缺口，不是实际Ising反例。单接触消失也不控制2,3,…,o(a_R^−1)接触，因而仍不足以证明归一contact lower tail或原完整分量的likelihood entropy。

## 3. 已完成的有限孔洞尝试与准确失败步骤

[FH检查点](halfspace-contact/finite-hole-parity-checkpoint.md)以原β、原两侧free图和保留孔集合A给出全部奇偶端口的精确partition商。分子与分母各项均非负；分母不能移出平均。无相邻孔时，逐个积分平面spin等价于两半空间之间有效coupling arctanh(tanh²β)的matching bonds，包含两侧全部圈。

两处非相邻孔z,w的相关函数恰为

\[
f(\{z,w\})=\frac{t^2(f_zg_z+f_wg_w)}{1+t^4c_+c_-},\quad t=\tanh\beta.
\]

其二阶集合差分为−t⁶c_+c_−(f_zg_z+f_wg_w)/(1+t⁴c_+c_−)，严格为负；对应原完整分量质量K(A)=G_HP(C∩P⊂A)的同一差分是非负且在适当原临界有限盒内严格正的恰好两接触质量。故已有逐集合上界K(A)≤f(A)不能经过Möbius差分直接提取接触概率上界。这是实际有限图内的明确比较失败，不是对临界非Gaussian性的否定。

合法的正权subset求和仍有增长的搭配数成本；独立概率q保留平面点给G_HE[q^{|C∩P|}]≤E_A G_{D_A}，须保留每个partition商。归一接触a_R|C∩P|的固定λ Laplace对应q=e^(−λa_R)→1，而非q→0稀疏孔。接续须保留更多原始vacuum／exterior平均，或证明足以支付正subset和的边界响应预算。

root完整读取FH160行，独立重算一般奇偶端口公式、一／二／三孔、相邻二孔、严格负差分以及原事件正权构造。归档为已检查的有限计算与失败步骤；没有声称它另有一份未实际完成的外部独审。

## 4. 同行全局分支结果的实际影响

同批归档[固定10173的只读BN核查](halfspace-contact/peer-10173/intake.md)与[精确四源身份](halfspace-contact/peer-10173/verified-source-metadata.json)。root完整读取同行333行正文、182行独审和234行补充，重算在credited AI2和WC输入下的结论；四份缓存含source-index均校验原blob。没有将source-index读取等同于新审全部上游文献。

BN给原Gaussian全源完整分量的诱导分支数量高概率下界、分数负矩／对数预算、真实零分支原子的正确成本，且在所有实尺度明确源截断和外盒顺序。用primary critical bubble发散还可得每个固定N的分量体积及分支数均值无穷，分量仍几乎必然有限。全局分支数不定位分支，不等于occupied-current分叉，也没有给平面contact或两源分量相交的正幅度。BN不是SH或DS的数学前提。

root直接检查Duminil-Copin–Panis 2404.05700v2模型定义、Theorem1.3陈述和完整Theorem1.8证明；Theorem1.3本身作为既有primary输入，未声称重审其整个Section2或历史梯度修复。AI、WC及IP仍保持其原始来源与审查边界。

## 5. 精确来源与采用差异

SH作者215行、非作者审稿124行、FH160行与BN intake79行均由root完整读取。SH所用普通unit white-source-occupation的无条件(7)–(11)、Unit2 plane-vacuum-clearing的(1)–(4)、(31)–(36)及ordered passage、(53)–(54)被直接重读。共用torus反射定理、MMS、IR及既有SQ选定尺度输入保持已建立来源，不冒称本批重证全部历史结果。

SH作者和非作者均全文读取3.3.1 fixed-count比较失败证明，仅作路线范围比较，不是SH前提。该缓存多一终止LF；在内存移去该LF得到精确远端blob，缓存保持原样。root本批未重新全文读取该308行peer证明。两份1980s primary文献的具体部分由作者读取；root与非作者没有新全文复审，它们只支持有界检索报告，不作为SH1–SH22前提。

采用仅改作者首段状态、一处Unit 2的来源名称／路径及末尾采用记录，审稿只加发表说明；全部冻结作者／审稿／缓存不变。FH及BN归档为精确字节副本。完整hash和逐份读取范围见[manifest](halfspace-contact-source-manifest.json)。[第34批发布回读](publication-batch34.json)同时固定DS已经发表的真实commit/tree。

准备main d8e193435e166080505cf25d84a2390e8a26f89d较第34批增加1个同行提交、6个同行路径，均在本unit外。最新同行控制平面和localization等另行只读核查；未读的新标签不并入本批证明。发表前再次读取main并以其完整树非强推接续，只改变本unit路径。

实际严格非Gaussian幅度、固定纯幂全实格距随机场及全部Schwartz混合矩、完整OS／Möbius与SCT仍未解决。
