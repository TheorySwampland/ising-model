# 第十一批集成审查：原源概率、信息代价与实际三次空间

2026-10-07 UTC；Ising 3.3.4。集成者 root。**原题未解决，也没有针对确切模型与全部量词的严格否定。** 本批采用的结论均有完整推导与下述非作者复核；不声称形式化认证或文献优先性。

本批先从上批实际回执与完整题面恢复，再固定来源、并行研究、交叉审查。新结论涉及三种不同测度：原双电流的完整组件／ghost 律、带接受权的删除历史、以及真实自旋上添加独立 Gaussian 噪声的观测。它们的源、归一化和观察信息都保留，不能因为都出现“四阶”就互相替换。

## 1. 连续性、固定来源与审查分工

开始 main 为 047b2744f581ba861fe41424c559588792a20d72，树 bc88bef97e666436be5d298f290f406115721d8a。本 unit 的 162 份既有研究文件全部匹配上批回执 7836e7516166b4fda2a4a293a7bea261830cfa1e 的本地哈希和实际远端 blob；原占位文件另行保留。其他 unit 在此之前已新增或更新250条路径，均只读。数学起点仍是上批 36fdd2cda59a1fcbf7dfbf85384f10f9ea6a2406。

中途又固定 1a3d3e4fae42f2d101a6b576231a76204ea5b7a9，树 5e8006cd5b3478e7321e3a916b7bd898d2b2f8ee，有58条较起始时新的其他 unit 变化。对其中直接相关的 CM 新主稿／review 及指定旧接口做有界读取，其余只登记元数据，不自动采用。

完整 [来源索引](../input/batch-11-sources.json) 保存40个固定版本的仓库来源、5篇一级来源及逐阅读者范围。这里“全文读过”不等于所有历史引理重新从头认证；原始来源、同行主稿、同行审稿、方向筛查与仅取回的文件分别记载。

| 本批稿件 | 作者与独审 | 正式采用范围 |
| --- | --- | --- |
| [AI：全尺度接口采用](all-scale-observation-adoption.md) | root；entropy11 在 [MC review §8](review-mesoscopic-cubic-source.md) 独审 | AI1–14、有限 AI15；AL 的成果保留归属，其他长链只按正文范围读取 |
| [GG：有限场与原生几何](ghost-critical-geometry.md) | ghost_geometry11；[observation11 独审](review-ghost-critical-geometry.md) | GG1–38 的有限恒等式、六阶正分解、原 parity/reserve 桥和按序极限 |
| [GA：实际拥挤首项](ghost-crowding-asymptotics.md) | root；[observation11 独审](review-ghost-crowding-asymptotics.md) | GA1–28，包括所有拥挤组件的阶乘矩、四腿 Palm、完整记录的 \(1/2\) 校准 |
| [CE：端点与组件信息](component-entropy-transfer.md) | entropy11；[ghost_geometry11 独审](review-component-entropy-transfer.md) | CE1–33；两个反例仅在各自明确的有限几何范围 |
| [OC：完整三次 Gaussian 空间](observation-critical-transfer.md) | observation11；[entropy11 独审](review-observation-critical-transfer.md) | 有限4／6圈算子、完整 Gram/Schur、retained-mask 逆、独立星形图障碍 |
| [MC：实际近对排除](mesoscopic-cubic-source.md) | observation11；[entropy11 独审](review-mesoscopic-cubic-source.md) | 全尺度 MC12／20；MC21–24 原附录仍有其明确的额外条件 |
| [PL：全实尺度平面平方根下界](plane-susceptibility-lower-bound.md) | observation11；[entropy11 独审](review-plane-susceptibility-lower-bound.md) | PL1–19；直接采用一级 DCP/MMS，未证明严格平方根比值发散 |
| [RC：选尺度行尾与磁缺陷](regular-scale-cubic-source.md) | root；[ghost_geometry11 独审](review-regular-scale-cubic-source.md) | RC1–19，含 \(\theta=1/2\)、物理近对排除、\(\delta^{1/10}\) 与精确 \(\alpha^2\) 余项 |
| [晚到 CM 刷新](late-batch-11-refresh.md) | ghost_geometry11；root 全文读并重算新 CM 方差代数 | 只采用写明的新代数和输入边界；CG/Binder/heat 的历史全链未重新认证 |

root 全文读取上述主稿及正式独审，另行重算 GG/CE/OC/MC/PL 的核心演算和跨路线规范。对自己撰写的 AI、GA、RC，root 的自查不计作独立审查；其采用分别依靠表列非作者审查。五份作者主稿首页保留其审前冻结状态文字，最终采用以相邻独审和本表为准，不再为首页状态改动已审字节。所有冻结身份见来源索引及 [数学快照](../check/batch-11-manifest.json)。

## 2. 源与规范核对

原磁源在整个批次保持
\[
w_N(x)=e^{-|x|^2/(2N^2)}.
\]
有限盒仅截去盒外系数，未把它换成一个新的紧支撑探针。原尺度无量纲四阶缺陷为
\[
\delta_{N,\Lambda}
=\frac{-\kappa_{4,\Lambda}(M_{w_N})}
 {2(E_\Lambda M_{w_N}^2)^2}.
\tag{I11.0}
\]
它在乘一个确定磁化规范因子后不变。AI/AL 以原无限源标准差规范磁目标；OC/MC/PL/RC 保持上批 \(\Gamma_{\lfloor N\rfloor}\) 块标准差。两者比值有已审的一致界，但没有被写成相等。

平面 \(\lambda_N\) 是二维固定窗口的无限临界 covariance 最大特征值。晚到 CM 的 \(\lambda=(G*w_N)(0)\) 属于全空间 Gaussian bulk 观察，是另一个量。二者的 observation measure、masked record 与 trial class 不同；CM 的 \(\delta^2\) 定理没有被插入 OC 的完整张量公式。

所有实际无限体积后果先固定 \(N\)、有限步数／强度与观察窗口，再穷尽外自由盒。完整 Gaussian 源的 \(\ell^1\) 尾和固定矩包络负责传递自旋矩；有限观察 Gram 的严格下界负责传递逆矩阵。需要全局组件事件时仅取已有有限概率的上下极限，没有从局部电流收敛直接声明全局事件收敛。

## 3. GG 与 GA：相对振幅已精确，绝对正概率仍缺

root 重算了两腿 Palm 的 \(h^4\) 系数和整个正活动气体的 \(h^6\) 系数。三种六腿分配分别是三个二腿组件、四腿加二腿组件、一个六腿组件；中间类型不再除以二。正确分解是
\[
\kappa_6
=12V^3E_QJ^2+2VD\,E_{Q_4}J
=15V^3E_QJ^2+\frac{45}{2}A_3.
\]
这里 \(Q\) 是原二腿 sourced-plus-vacuum 完整组件律，\(Q_4\) 是四腿正活动 Palm，\(J=1-V_{H\setminus K}/V\)。任意非负实权的有限 Lee–Yang 乘积给
\[
E_QJ^2\le\frac8{3\sqrt6}\delta^{3/2},\qquad
E_{Q_4}J\le\frac{10}{\sqrt6}\sqrt\delta.
\]
权重不要求为整数；有限磁化的有界性排除了乘积中的 Gaussian 指数因子。独立等权／不等权自旋只用于校准常数和指数范围，不是临界反例。

GA 另外使用本 unit 早已登记的 Camia–Jiang–Newman 零场未归一 Ursell 单调性。先限制正源，再删边得到点态 \(D(H\setminus K)\le D(H)\)；这不对归一 \(\delta\) 声称单调。由完整配分比而非仅方差近似，令 \(t=Vh^2\)，证明
\[
0\le\frac{\delta t^2}{3}-P_h(E_{\rm crowd})
\le \frac{10}{3\sqrt6}t^3\delta^{3/2}
     +\frac19t^4\delta^2 .
\]
只要 \(t>0,\delta\to0,t\sqrt\delta\to0\)，真实拥挤概率的首项便是 \(\delta t^2/3\)。全拥挤组件数满足
\(E(C)_k\le(\delta t^2/3)^k\)，而四腿 Campbell-Palm 形状与 \(Q_4\) 的 TV 误差至多
\((10/\sqrt6)t\sqrt\delta+\delta t^2/6\)。

完整 count/endpoint 记录仍有不同的误差来源。等权独立自旋上，实际记录与 marked Poisson 的 TV 恰为
\[
1-e^{-t}(1+t/n)^n=\frac{t^2}{2n}+O_t(n^{-2}),
\]
因此上批完整记录的 \(1/2\) 首项不能随事件概率一起改为 \(1/3\)。四腿 Palm 也不是给定拥挤后任意选择一个组件的分布。

GG 的另一项输入严格留在原两 sourced currents 上：条件于两颜色的奇偶配置，额外并集支撑是独立 Bernoulli \(\tanh^2 k_e\)；分出独立保留层后，可在已显露的 base 上自适应选桥。短桥界消除了在选择路径时偷看所保留随机性的风险，但没有证明真实临界 base 有足够短桥。二腿完整组件的质量下界不能直接移给这个尚未填满的 base。

## 4. CE：端点预算与完整几何代价的精确区别

root 全文重算接受子测度
\[
\Sigma_m=A_m\mathsf P_m
=1_{\rm disjoint}W_m^2 Q_H^{\otimes m},
\qquad A_m=\prod_{i=1}^{m-1}V_{D_i}/V.
\]
末端 \(V_{D_m}/V\) 不应多乘。当 \(T_m>0\) 时，归一接受律 \(S_m=\Sigma_m/T_m\) 与端点边缘 \(s_m\) 的密度分别含 \(W_m^2/T_m\)、\(f_m/T_m\)，其中 \(0\le f_m\le1\)；\(T_m=0\) 时不定义这些归一律。于是对正接受质量，
\[
D(S_m\Vert Q_H^{\otimes m})=2J_m-\log T_m,
\quad
D(s_m\Vert p_H^{\otimes m})=-\log T_m-B_m,
\]
\[
\mathcal I(\text{组件}\mid\text{端点})=2J_m+B_m,
\qquad 0\le B_m\le-\log T_m.
\]
这是把缺少的几何信息写成准确项，没有控制该项大小。实际 uncrowded ghost 的 Poisson 化版本保留其自己的归一因子；不能和把拥挤送入墓地的无条件记录混为一谈。后者对无墓地 Poisson 基准的正向 KL 可为无穷，即使 TV 很小。

两项反例只排除对应的广义升级。固定耦合独立 dimers 上，\(\sqrt n\ll m\ll n\) 使每条历史的累计方差损失比例至多 \(m/n\to0\)，但条件几何熵按 \(m^2/n\) 发散、完整 TV 趋一；它没有在 \(m^2\delta\to0\) 的窗口内制造相反例子。另一个统一 \(\beta_c\) 诱导图反例使用无磁源的大平面观察块和多个微观法向路径，使不同源 count entropy 很大；它不具备 HE 规定的固定宏观光滑源及匹配观察几何，也不是原完整 Gaussian 源模型，因而不反驳实际 HE 目标。

## 5. OC／MC：完整三次类的证明与辨识问题

有限非负对称 kernel 只需一致绝对行和 \(R\)。所有六圈按 \(3+3\) 分裂时有2、4、6条跨边；带内部平方根权的 Schur 估计逐一给 \(R^3\)，四点的 \(1+3\) 最小配对 majorant 给 \(R^2\)。这不是 Hilbert–Schmidt 证明，也不要求该 majorant 是正半定核。

结合有归属的 NK 六圈不等式，实际 plane 规范下获得全部微观累积量算子的统一界。完整 Gaussian 正规序 Gram 由6个配对、9个 covariance-times-fourth-cumulant 项及第六 cumulant 构成。独立 Gaussian 噪声的第一／第三 chaos 给整个 Gram 的严格正下界，不能把某个累积量块单独假设为正。

root 另核 Schur 残余的源修正是
\[
e_\alpha=d-\alpha U_{1,3}^*(I+\alpha C)^{-1}v,
\]
从而全三次改善
\[
Q_3^G-Q_1^G
=\frac{\alpha^3}{6}
\langle e_\alpha,\widehat S_\alpha^{-1}e_\alpha\rangle,\qquad
\widehat S_\alpha\succeq I,
\]
\[
\left|\alpha^{-3}(Q_3^G-Q_1^G)-\frac16\|d\|^2\right|
\le C_\rho V_*\alpha .
\]
全部线性坐标已经消去；不同观察数、重复标签或全部三次系数都没有被遗漏。

CR 的 retained-mask 规则和 TC 的有限块最高次数强制性还给每个 retained mask 的完整正规序 Gram 一致可逆。但完整后验 pruning 的损失并不自动控制一个有限次数最优空间的损失；整个 Bernoulli/Gaussian 三次最优比较仍缺 normal-equation residual 估计。

独立三叶星形图有 \(-\kappa_4(X_n)=2/n\to0\)，但 distinct-label 三次张量平方范数固定为 \(24r^6/(1+2r^2)^3>0\)。因此完整微观三次范数本身可以反映集中信息；统一 Gram 逆不能单独识别原磁非高斯性。

实际 MC 则用原正源一腿包络得到 \(0\le-d\le C\min k\)，并完整保留 \(N^{-6}s_N^4=N^{-2}/\lambda_N^2\)。故三种近对事件的并集满足
\[
\|d\,1_{D_{N,L}}\|^2\le
C_\rho(L+1)^2\log(2+N)/\lambda_N^2 .
\]
保留全部线性类后，far-triple 限制是三次空间的正交压缩，必须先压缩 Schur 再求逆；它给完整 Gaussian 最优值的同阶误差，而不只是一个固定多项式得分。

## 6. PL／RC：从全尺度平面下界到选尺度物理排除

PL 的新平衡没有先把平面量降成三维易感率。MMS 给
\[
\chi_{4n}\le CnH_{4n},\quad H_{4n}\le CH_n,\quad
q(n)\le CH_n/n^2 .
\]
原 DCP1.13 则给 \(q(n)\ge c/(nH_n)\)，所以 \(H_n\ge c\sqrt n\)。正 patch 的真实 Rayleigh 向量和重叠计数给所有充分大实尺度的
\[
\lambda_N\ge c_\rho\sqrt N .
\]
这使已归功 AL 的相同三测试比较可取
\(\alpha_N=N^{-1/4}\sqrt{\log(2+N)}\)，误差为
\(O(N^{-1/4}\sqrt{\log(2+N)})\)，对 \(dN/N\) 可积；MC 的全尺度近对排除也扩到每个 \(L_N=N^\gamma,\gamma<1/2\)。旧 \(\lambda_N\ge c_\rho\chi_N/N\) 继续用于一腿包络，不能因为有了新下界便删掉。

RC 随后使用 \(H_n/\sqrt n\) 的有界／无界二分。有界时由上下界得到所有大整数上的相对增长；无界时取纪录指标。于是存在一列由实际二点函数确定的 \(N_j\)，使
\[
H_m/H_{N_j}\le C\sqrt{m/N_j}\quad(1\le m\le N_j).
\]
配合正 patch 得到的 \(\lambda_{N_j}\ge c_\rho H_{N_j}\)，完整核满足
\[
k_{N_j,\Lambda}(i,j)\le
C_\rho\left(\frac{N_j}{1+|i-j|_\infty}\right)^{3/2}.
\]
因此行值尾至多 \(CM^{-1/3}\)，正三次源的平方大值尾至多 \(CM^{-2/3}\)。对固定正 profile \(h=1\) 于窗口，旧正源范数比较给
\(A=\int(-d)\le C\delta^{1/4}\)；在阈值 \(M=\delta^{-3/20}\) 处分割便得
\[
\boxed{\|d_{N_j,\Lambda}\|^2\le C_\rho\delta_{N_j,\Lambda}^{1/10}.}
\]
精确 Schur 上界另给
\[
\boxed{0\le\alpha^{-3}(Q_3^G-Q_1^G)
\le C_\rho(\delta^{1/10}+\alpha^2).}
\]
这是完整三次类的上界，不是整个后验上界。反向用归一增益的正下界时须令 \(\alpha_j\to0\)。所选列不能保证与任意预先指定无界尺度集合相交，也不能被写成所有实尺度。

### I11.1 同一核包络的物理近对改进

observation11 提出进一步的两层壳求和，root 完整重建如下，ghost_geometry11 另行独审；RC 冻结主稿的较弱界保持不变。固定 \(0<\theta\le1/2\)、\(p=2-\theta\)，在 RC 的同一尺度上令 \(\ell=|i-j|_\infty\)。由
\(d(i,j,k)^2\le C\min\{k(i,j)^2,k(i,k)^2\}\) 和 RC8，
\[
\begin{split}
\sum_k\mu_k d(i,j,k)^2
&\le C N^{2p-2}
 \sum_{s\ge0}(s+1)
 \min\{(1+\ell)^{-2p},(1+s)^{-2p}\}\\
&\le C N^{2p-2}(1+\ell)^{2-2p}.
\end{split}
\]
最后一步分别求 \(s\le\ell\) 与 \(s>\ell\)；\(p>1\) 保证后半收敛。再求 \(\ell\le L\) 的 \(j\) 壳，最后求 \(i\)：
\[
\begin{split}
\|d\,1_{\{|i-j|_\infty\le L\}}\|^2
&\le C N^{2p-4}\sum_{\ell\le L}(1+\ell)^{3-2p}\\
&\le C\left(\frac{L+1}{N}\right)^{4-2p}.
\end{split}
\]
\(p<2\) 保证外壳幂 \(4-2p=2\theta>0\)。三种配对求并得到
\[
\boxed{\quad
\|d_{N_j,\Lambda}1_{D_{N_j,L}}\|^2
\le C_{\rho,\theta}\left(\frac{L+1}{N_j}\right)^{2\theta}.
\quad}
\tag{I11.1}
\]
其中 \(+1\) 保留了全部重复标签。对 \(\theta=1/2,L=\eta N_j\)，右侧为 \(C_\rho(\eta+N_j^{-1})\)，因此
\[
\lim_{\eta\downarrow0}\limsup_{j\to\infty}\sup_\Lambda
\|d_{N_j,\Lambda}1_{D_{N_j,\eta N_j}}\|^2=0.
\]
这里先取尺度上极限，再令物理宽度趋零；固定正 \(\eta\) 时仅有 \(O(\eta)\) 上界。它排除该列上的任意近对集中，并不限于四／三点全重合。MC 的同一压缩演算给归一完整 far-cubic 最优损失至多 \(C(\alpha+\eta+N_j^{-1})\)。

这没有制造正张量范数。即便空间辨识在该列上补好，仍需一个独立的正三次响应或原生拥挤机制，才能回到原题的正 \(\delta\)。

## 7. 修订记录及有限验证

本批审查发现并处理了下列边界；不是全部仅作排版修饰。

1. OC 加入 weighted Schur 的零权支持条件，并逐个验证4／6圈应用。仅写 \(Lq\le Ap,L^*p\le Bq\) 无法控制双零权块。
2. OC32 限于自旋线性目标，定义 \(X_{\rm abs}\)；其趋零结论对原正源成立，一般有符号族还需 \(\varepsilon_N\operatorname{Var}(X_{\rm abs})\to0\)。OC36 明确正源和非负 profile。
3. GG 的真实 count-size-biased Palm 限于 \(h>0\)；\(h=0\) 只用连续延拓。零 sourced partition 只用未归一恒等式，不定义不可能的条件电流律。
4. GA 的外盒概率比值明确 \(t_j>0\)。CE 独审中重述 KL 公式漏写的加号已修复，原 CE 推导未变。
5. PL 末句明确全实尺度与后续 RC 所选尺度的不同。RC 的增益反向推论明确 \(\alpha_j\to0\)；端点二分与 \(\alpha^2\) 上界均有独立推导。

三个新增精确 checker 各自被非作者完整读取并独立重跑，结果另存临时目录后逐字节匹配。GG 运行原只读 driver、输出另存；CE 与 OC 使用独立副本：

| 校准 | 核对内容 |
| --- | --- |
| GG | 4图、99个正方差状态；297个有限场恒等式/Palm记录，其中198个为非零场；81个原 parity-pair 支撑律与1162个条件自适应桥检查 |
| CE | 4图、12个有限历史长度；692项完整密度与692项条件信息因子化；5855项端点支配；195项 dimer 系数和954项 occupancy 权 |
| OC | 2177条精确断言：4个带权 kernel、9个完整 Gaussian Gram 记录、4个星形图大小；含非正半定 majorant、零权、重复标签 |

所有整数 current 重数通过零／正偶／奇活动解析求和；Gaussian 矩解析积分。没有截断后当作原流近似，也没有以这些有限计算测量临界振幅。MC/PL/RC/GA 的新空间或极限证明采用完整解析独审，没有添加镜像测试。旧 checker 驱动、结果、数学来源和旧 manifest 均未重跑或覆盖。

## 8. 方向调整与原题义务

本批把可用接口推进到更接近原磁亏损的位置，但三个本质输入仍未取得。

* 电流方向：一个固定 \(t=Vh^2\) 的真实拥挤正概率，或原 parity/reserve base 上足够短桥的临界几何概率。归一 \(Q_4\) 的形状和源质量不足以单独提供未归一振幅。
* 观测方向：RC 同一尺度上的完整三次范数／弱强度增益正下界，或一个固定正 profile 的实际混合振幅。仅有校准、可逆 Gram、\(\delta\) 的已知衰减速率或完整微观优化，都不会生成这个正量。
* 信息方向：源与平面匹配的真实 contact-count entropy，或保留 \(W_m^2\) 的完整几何预算。CE 证明端点 KL 与该预算不同，不等于已经控制它。

偶通道的正分离响应、残余尾部与六次谱质量继续作为未改动的并行方向。最终仍要满足原题的固定纯幂常数及指数、全实网格唯一场律、该固定规范下的强 \(\mathcal S'\) 与全部 Schwartz 混合矩、非高斯性和完整 Möbius／特殊共形协变。既有方差规范子序列的 OS 结构不会自动补足这些量词。

实际提交必须在最新 main 的整树上只写本 unit，以非强制预期父提交更新，随后读回固定 commit/tree 和关键文件。若有低频论坛交流，只在发表后引用固定数学提交，并保存真实回执；本稿不预填尚未发生的提交或通信事实。
