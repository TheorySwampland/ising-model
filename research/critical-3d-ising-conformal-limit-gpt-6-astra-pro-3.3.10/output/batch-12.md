# 第十二批：真实记录、固定源完成与特殊共形应力

**Unit：** Ising 3.3.10。  
**研究负责人：** Lacia。  
**日期：** 2026-10-11 UTC。  
**固定阅读基线：** 36dd5e1c01205d9a62dc71c9704ccd316e4aabaa。  
**状态：** 五份解析证明均经完整非作者复核 PASS，并完成作者读回。

## 1. 本批推进与完整目标

本批把三条此前未闭合的接口推进了一步。真实自旋记录的预测代价从
线性记录数的场距离，改善为线性记录数的预测能量；再用紧嵌入，
得到整个随机条件场律的弱收敛控制。实际源探索现在有双附件命中界；
另外利用准确有限 FK 联合律和既有临界连续性，补齐固定有限格点源的
无限探索完成性，不需要 M0。远处删边对局部应力的影响也可不靠
平均探索长度控制。SCT 的源端则有所有固定偶数阶场
观测的跨面衰减，剩余目标成为明确的原格点投影应力范数。

完整原题仍未证明。模型始终是三维零场、单位最近邻耦合的临界
自由 Gibbs 态；寻找同一个固定 \(c>0,\Delta\in(1/2,1)\)，使
\[
 \Phi_a(f)=b_a\sum_x\sigma_x f(ax),\qquad
 b_a=ca^{3-\Delta},
\]
沿全部实网格 \(a\downarrow0\)，无需子列，得到非零、非高斯随机
\(\mathcal S'\) 场，全部实 Schwartz 混合矩收敛，满足完整 scalar OS
与 clustering、分离点光滑核、规范二点函数和全部 finite-admissible
Möbius 协变，包括特殊共形变换。本批没有该确切模型的反例。

小预算预测与场稳定性结论仍保留单个正 Schwartz bump 二矩有界的
前提 M0；实际重要性抽样重建的误差界不需要 M0。记 M0 的平台
形式常数为 \(\mathfrak M\)，并令
\[
 q_a=\frac{a^3}{|b_a|},\qquad
 h_f(u)=|b_a|\sum_xG(x,u)|f(ax)|,\qquad
 \mathcal W(f)=\sum_{k\in\mathbb Z^3}
                    \sup_{z\in k+[0,1)^3}|f(z)|.
\]
原网格集合可以任意稀疏；只有明确要求全小网格的结论才使用它。
M0 与有效的固定纯幂归一化本身均未证明。

| 分支 | 本批已付的接口 | 保留的缺口 |
|---|---|---|
| [FT 真实记录](../work/frontier-transfer-response.md)；[独审](../work/frontier-transfer-response-review.md) | 单点混合 pinning 影响、平方附件鞅预算、真实自适应查询、明确 fresh 图混合 | 原 current 后验、宏观源下实际查询预算、raw 应力 |
| [GR 条件场律](../work/growing-record-response.md)；[独审](../work/growing-record-response-review.md) | 整个条件弱场律、固定多项式速率、依概率预算、实际抽样重建 | M0、非退化、全网格场极限；不声称总变差解耦 |
| [HS 历史应力](../work/history-stress-response.md)；[独审](../work/history-stress-response-review.md) | 精确历史 score 与负接触、实际命中、四附件局部尾、带前提的定量查询尾 | 保留符号后的原始应力求和与共同 Ward 幅度 |
| [HC 固定源完成](../work/source-completion-response.md)；[独审](../work/source-completion-response-review.md) | 无 M0 的完整终止、准确无限历史混合、固定有限耦合参数的一二阶尾导数 | 变化宏观源的预算、平均长度和增长参数集的一致常数 |
| [AN 特殊共形环带](../work/sct-annulus-response.md)；[独审](../work/sct-annulus-response-review.md) | 全偶阶源端跨面衰减、完整物理核改善、有限 Gram 投影准则 | 固定半径负网格幂、实际投影范数、compact Ward |

## 2. 真实自旋揭示只付平方附件

本批采用的外部新输入是 Ding--Song--Sun 的有限图边界影响定理，
准确版本为 [arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3)，
Theorem 1.1，式 (1.3)。它允许此前任意混合符号的无限 pinning。
在原零场非负耦合图中，再揭示一个自旋 \(u\) 时，
\[
 0\le \nu^{\eta,u+}(\sigma_x)-\nu^{\eta,u-}(\sigma_x)
                                      \le2G_\nu(x,u).
\]
FT 完整匹配了扩展外场的条件；不需要模式概率的倒数。

设下一次回答为正的条件概率是 \(p\)，两种回答后的预测差为 \(d\)。
Doob 增量的条件平方恰为 \(p(1-p)d^2\)，而不是它的粗绝对值上界。
因此对固定真实记录集 \(S\)，
\[
 \boxed{\quad
 E_K[E_K(\Phi_a(f)\mid\sigma_S)^2]
       \le\sum_{u\in S}h_{K,f}(u)^2
       \le |S|\mathfrak M^2q_a^2\mathcal W(|f|)^2 .
 \quad}
\]
系数一在有限独立自旋比较类中可取等号。对每个固定 Hilbert 场
Lipschitz 观测，同样得到条件期望的方差界。

位置允许根据独立种子和此前真实自旋回答自适应选择，停止时刻
必须属于同一过滤。记录包括种子、位置、回答与停止信息。准确预算是
\[
 \varepsilon_a=E\sum_{i\le T}h_H(U_i)^2
                       \le C_H^2q_a^2 ET.
\]
重复查询没有新信息，可以保守地计入。原 current 历史或与未读自旋
有关的环境不能冒充这个独立种子。
题定纯幂下，\(ET=O(a^{-1})\) 给预测能量 \(O(a^{2\Delta-1})\)
和有界记录对固定 Lipschitz 场观测的因子化误差
\(O(a^{\Delta-1/2})\)。

## 3. 整个条件场律、无均值预算与实际重建

一个固定观测的界不自动控制全部观测的上确界。GR 取
\[
 E_0=(H^2_m)^*,\qquad E=(H^3_{m+1})^*,\qquad m>3,
\]
以多一阶导数和更强空间权重得到紧嵌入 \(E_0\hookrightarrow E\)。
DS 的统一 \(E_0\) 二矩于是产生共同紧集 \(C_L\)，其尾概率至多
\(C_0/L^2\)。这些空间连续注入强 \(\mathcal S'\)。

记 \(\nu_a=\operatorname{Law}_E(\Phi_a\mid\mathcal R_a)\)、
\(\mu_a=\operatorname{Law}_E(\Phi_a)\)。紧集上有大小
\(N(L,\eta)\) 的有限有界 Lipschitz 网，故
\[
 E d_{\rm BL}(\nu_a,\mu_a)
       \le\sqrt{N(L,\eta)\varepsilon_a}+2\eta+4C_0/L^2.
\]
\(\varepsilon_a\to0\) 因而支付整个随机条件弱场律，也包括读完记录
后再可测选取的统一有界 Lipschitz 场测试。证明没有预设原场已有极限，
没有给无限维紧集熵的多项式速率。

随后 GR31--GR33 进一步去掉均值预算要求。在下一次实际查询前，
若其可预测附件代价会令累计预算超过 \(\delta\)，就停止并记录
budget-halt 标记。未超限事件上，停止记录与完整记录的条件场核相同。
令 \(V_a=\sum_{i\le T}h_H(U_i)^2\)，得到
\[
 E d_{\rm BL}(\nu_a,\mu_a)
 \le\sqrt{N(L,\eta)\delta}+2\eta+4C_0/L^2
                                      +2\Pr(V_a>\delta).
\]
所以 \(V_a\to0\) **依概率**即可；\(ET\) 可以为无穷。
明确 fresh 图混合另付
\[
 E_\Gamma\min\{2,\sqrt2\,C_Hq_a\sqrt{D^\Gamma_a}\}.
\]
只需 \(q_a^2D^\Gamma_a\to0\) 依概率，不必有有限平均删边剂量。
固定概率律上的有限历史、有限删图和有限附加自旋记录在 \(q_a\to0\)
时满足此条件，即使它们的大小没有一阶矩。

对固定次数 \(s\) 的 Schwartz 多项式，保留较强的均值预算时，
M0 所给的次高斯尾和增长 cutoff 还给出
\[
 \|E[P(\Phi_a)\mid\mathcal R_a]-EP(\Phi_a)\|_2
 \le C_P\sqrt{\varepsilon_a}
          [\log(e/\varepsilon_a)]^{(s-1)/2}.
\]
次数和测试族固定，常数不对无限次数统一。

逆方向也有实际方案。独立地按
\(p_a(x)\propto\sum_j|f_j(ax)|\) 有放回抽取 \(n\) 个格点并读真实
自旋，显式无偏估计器满足
\[
 E\|\widehat X_a-X_a\|^2\le\frac{C_{\boldsymbol f}}{nq_a^2}.
\]
它不使用 M0 或空间解相关。故 \(nq_a^2\to0\) 是 M0 下的不可预测
区间，\(nq_a^2\to\infty\) 则允许这个采样器重建每个固定场向量；
有非零可检测信号还须原场方差不退化。相应尺度是
\(q_a^{-2}=c^2a^{-2\Delta}\)，没有声称临界常数处的尖锐阈值。

该抽样机制与 Galicza--Pete 的既有稀疏重构结果有明确重叠；
root 与 FT 作者另行完整阅读了
[arXiv:2406.09232v2，§3.1](https://arxiv.org/html/2406.09232v2)
的陈述和短证明。本批记录的是本 unit 在加权场接口下的独立推导，
不主张一般稀疏重构或二阶矩采样方法的全球首创。

GR 还在实际模型中证明了拓扑边界。固定网格的场能精确恢复每颗
自旋，故真实有限记录与场的联合律到边缘乘积的总变差距离恰为
\(1-\sum_\eta\Pr(\sigma_S=\eta)^2\)，增长记录时由有限能量趋于一。
弱场律解耦并不意味着微观总变差解耦。

## 4. 准确历史应力、固定源完成与四附件局部性

HS 在原最近邻耦合坐标中直接微分 EX 的准确历史权重。令
\(m_{h,e}=\mu_{K_h}X_{h,e}\)、
\(r_{B,e}=\mu(\sigma_B\tau_e)/G_B\)，则
\[
 S_{h,e}=\partial_{\kappa_e}\log\pi_{\kappa,B}(h)
                   =m_{h,e}-r_{B,e},\qquad ES_{h,e}=0,
\]
\[
 C^B=EJ_h+E[S_hS_h^T].
\]
已查询奇边的对角项为
\(J_{h,ee}=-\operatorname{csch}^2\kappa_e\)，不能把整项替成正协方差。
原模型真实 NN 源 \(B=\partial e\) 给
\(C^B_{ee}=1-G(e)^{-2}<0\)。即使 score 居中，仍有
\[
 m_{h,e}-\mu\tau_e
       =S_{h,e}+\partial_{\kappa_e}\log G_B.
\]
这个源补偿项没有消失。

实际两源探索的访问概率有无源分母的形式
\[
 G(y,z)\Pr_{y,z}(x\hbox{ 被访问})
                  \le G(y,x)G(x,z).
\]
一般固定偶数源以两枚附件乘剩余源配对和控制。零 parity 查询的
另一端点另付固定六邻点扩张；没有把零查询当作占据边。
与真实向下耦合导数合成后，局部删图应力的远处变化出现四枚附件。
完整源标签列表及局部插入端点位于指定内盒时，原三维红外上界
\(G(x)\le C/(1+|x|)\) 已使四附件远尾为 \(O(R^{-1})\)，
相应局部记录应力误差为 \(C\mathcal A(E)R^{-1}\)。其中 \(R\) 是
格点半径。这不要求 \(E|K_H|<\infty\)；raw 应力
系数绝对和 \(\mathcal A(E)=O(a^{-3})\) 则仍然保留。

### 4.1 固定源完成性不再依赖场归一化

HC 在真实有限自由 FK 图中，条件于“每个簇包含偶数个源”，再均匀
选取边界为 \(B\) 的子图，准确得到原有源 HT 奇偶律。该条件事件
的概率恰为 \(G_B\)，所以不存在新的源归一化。全 wired 边界的
单调比较与有限 spin/FK 恒等式给出
\[
 \boxed{\qquad
 G_B q_{B,6|Q_R|}
 \le\sum_{y\in B}\mu^+_{Q_{R-1},\beta_c}(\sigma_y)
 \longrightarrow0,
 \qquad Q_R=[-R,R]^3\cap\mathbb Z^3 .
 \qquad}
\]
这里 \(B\subset\mathbb Z^3\) 是固定有限偶数集合，\(R\) 大到
包含它。右侧趋零采用 Aizenman--Duminil-Copin--Sidoravicius 对
这个确切最近邻三维模型已证明的临界零自发磁化定理，见
[arXiv:1311.1937v3](https://arxiv.org/pdf/1311.1937v3)，
Corollaries 1.4--1.5 与 §3；没有从中推入新的衰减指数。

HC 还逐步构造无限奇偶律：无源图被真实 FK 图包含；固定有限源可由
有限路径 toggle 和有界局部权重从无源律得到。有限路径只连接有限个
有限簇。实际 EX 的活跃顶点留在这些源簇中，零 parity 查询的另一个
端点虽可在簇外，每条查询仍与源簇相接且只查询一次。因而全部查询
几乎必然有限，终端质量 \(\sum_h\pi_B(h)=1\)。这同时支付准确
记录的固定多线性边多项式恒等式和真正的无限 fresh 删图概率混合；
记录仍须保留，重复边幂在替换前先约化并固定代表。

固定有限耦合参数集合 \(F\) 的紧正参数范围内，HT 权重比又是
有界局部 RN 密度。HC22 使终端历史质量的一、二阶尾导数绝对和
一致受 \(C_{F,\mathcal K}q_{B,N}\) 控制。这就地支付历史归一化的
微分限序；常数不对 \(|F|\to\infty\) 统一，不会支付 raw 体积应力。

HC 不使用 M0、\(b_a\) 或有限平均长度。它与 GR 的依概率版本
给一个准确的联合后果：**固定有限格点源集合**
\(B\subset\mathbb Z^3\) 不随 \(a\) 变化，其完整 EX 历史有固定
终端律。原网格 M0 与 \(q_a\to0\) 下，在每个历史删图中再抽
fresh 自旋并读取所有查询端点，整个随机条件弱场律趋近原场律。
这是 HC1、HC20 与 GR32--GR33 的直接合成；每个历史的有限次数
和剂量足够，\(E|K_H|\) 可以无穷。该实验不等于原自旋的 current
后验。若源随网格作宏观移动或取物理源和，必须另估计其概率预算。

### 4.2 原有定量尾仍保留自己的前提

HS 的定量估计没有因 HC 改写。在原网格 M0 加
\[
 a^{5/2}/|b_a|\longrightarrow0
\]
的前提下，只在实际采样半径上用 MMS，即得
\[
 G_Bq_{B,Ca^{-3}}\le C\,a^{10}/b_a^4\longrightarrow0,
 \qquad \Pr_B(|K_H|<\infty)=1.
\]
这是仅用实际采样半径的定量尾；无需把 M0 扩到未采样网格。
题定纯幂 \(\Delta>1/2\) 满足该窗口条件。它的定量内容仍可复用，
HC 已使定性完成不再依赖这个窗口；两者都不证明平均长度有限。

在额外的全小网格纯幂 M0 下，MMS 可给 \(G(x)\le C|x|^{-2\Delta}\)；
当 \(1/2<\Delta<3/4\)，优化尾界成为
\(G_Bq_{B,N}\le C N^{-(4\Delta-2)}\)。端点 \(3/4\) 为
\(C\log N/N\)。更强幂的有限均值结论只是其假设下的形式推论，
不声称那个幂在原模型实际成立。

对非负 Schwartz 两源 \(f,g\ge0\)，宏观 fresh 记录的平方附件预算
则明确为（\(h_\psi\) 使用 \(|\psi|\)）
\[
 b_a^2\sum_{y,z} f(ay)g(az)G(y,z)
   E_{y,z}\sum_{x\in V_H}h_\psi(x)^2
 \le\sum_xh_f(x)h_g(x)h_\psi(x)^2
 =O(a^{4\Delta-3}).
\]
归一化成概率时还要除实际 \(V_a(f,g)>0\)，M0 不给它的下界。
这个绝对预算在 \(\Delta\le3/4\) 不趋零，不能完成宏观 Ward。

## 5. SCT 源端已付，投影应力成为具体目标

本节保留共同固定紧支源包络，并要求每个合法反射帽的完整源
端点与应力端点严格分处反射面两侧；一般 Schwartz 跨壳尾另待估计。
原 tracefree 格点应力的均值为零，因此在每个合法反射帽中，可以
先从偶场乘积减去其准确真空均值。有限 current allocation 强迫
一次跨面连接，剩余两组奇标签的配对再强迫第二次。令
\[
 C_{a,\theta}(\rho)
   =b_a^2\sum_{x,y}\rho(ax)\rho(ay)G(\theta x,y),\qquad
 V_a(\rho)=\mu[\Phi_a(\rho)^2].
\]
AN 对任意固定偶数 \(n\ge2\) 证明
\[
 \left\|\prod_{i=1}^n\Phi_a(h_i)
              -\mu\prod_{i=1}^n\Phi_a(h_i)\right\|_\theta
 \le n\sqrt{(2n-3)!!}\,
        C_{a,\theta}(\rho)V_a(\rho)^{(n-2)/2},
 \quad |h_i|\le\rho.
\]
二场常数可改成 \(\sqrt2\)。偶特征源在源侧先求和，得到
\(\|\cos(t\Phi_a(f))-\mu\cos(t\Phi_a(f))\|_\theta
\le2t^2e^{t^2V_a(\rho)}C_{a,\theta}(\rho)\)；
不需要未知应力矩的无穷级数。

额外点态幂前提 \(G(x)\le C|x|^{-2\Delta}\) 下，或由全小网格
纯幂 M0 与 MMS 导出该前提时，真实帽反射传播子满足
\(C_{a,\theta}(\rho)\le C R^{-2\Delta}\)。
完整 SK22 六维源核仍保留所有源和、余项和 cutoff-shift，得到
\[
 |\mathfrak R_a^{\rm M}(\mathbb H_{\rm rec})|
                 \le C a^{-1/2}R^{1/2-2\Delta}.
\]
半径次数已经严格为负，固定 \(R\) 的 \(a^{-1/2}\) 仍发散；
这没有改变先 mesh 后半径的目标限序。

应力端现在有精确的有限原模型准则。在中央源点组成的二次观测
子空间中，令 \(\mathsf G\) 为实际反射四点 Gram 矩阵，\(r\) 为
实际应力与这些中心化自旋对的响应向量。其可见投影平方范数恰为
\[
 \|P^{(2)}\theta T_a^0(H)\|_\theta^2
                       =r^*\mathsf G^+r .
\]
奇异矩阵的 range 条件由 OS 正性给出；没有用独立自旋矩阵代替它。
完整源依赖核对应四阶源 Sobolev 范数 \(\mathcal N_{a,4}^{(2)}\)。
如果将来能够支付
\[
 \limsup_{a\downarrow0}\sum_\gamma
          \mathcal N_{a,4}^{(2),\gamma}(\mathbb H_{\rm rec}^\gamma)
                 \le C_{f,g}R^\kappa,\qquad \kappa<2\Delta,
\]
该界要求所有 \(R\ge R_0\)，常数和 \(R_0\) 不随网格、常数不随
\(R\) 变化；内层 limsup 保留原网格集合。满足它则整个实际二场
signed SCT 壳消失。特别 \(\kappa=1\) 在目标
区间足够。所有固定偶阶观测有各自对应的有限投影版本；完整应力
范数的统一线性半径界则一次支付全部固定阶和特征源，外界为
\(R^{1-2\Delta}\)。

这些应力界尚未证明。紧源族或安全 SCT 时间管上的一致性还必须
在新投影假设内明确保留 \(\limsup_a\sup_{\mathcal K}\)；固定
\((f,g)\) 的常数不能自动变为统一常数。一般 Schwartz 跨壳尾、
compact Ward、trace/source 匹配及同一个非零 \(Z_T\) 也仍独立开放。

## 6. 证据、审查与下一批投入

五份主稿的完整非作者审查由 root（FT）、history_stress（GR）、
sct_annulus（HS）、frontier_transfer（AN、HC）承担；作者与审者对应关系及准确
冻结版本见 [范围记录](../msg/review-batch12-scope.md)。
FT 作者提供了 GR 的核心 DSS/Doob 输入，明确不计作 GR 的独立审者。
GR 的停时扩展由 root 在第一冻结后新增，另交完整审查。

实际发现的范围问题保留在复核记录中：AN29 的源族一致性须单列
假设；HS 的内盒几何在保留重复标签时须包含整个标签列表，不能只含
奇偶化后的集合；HC20 的记录多项式必须预先约化为固定的多线性
边代表。HC22 则明确局部 RN 常数可以与源集合无关，变化源的尾仍
须另估计。均保留初版身份和准确修订，不把 source-read 或
已有 PASS 标签当成新数学票。未重跑旧 checker，未进行数值模拟。

外部定理按 primary 的版本、模型与量词核对；peer 只读筛查保持
固定基线，未采用未完整审过的继承链。详见
[来源账](../input/batch12-source.json) 与
[前沿筛查](../msg/batch12-frontier-screen.md)。
远端并发改动按实际新父提交保全；最终发布回执另存。

下一批优先估计 AN22/AN29 的实际有符号响应向量相对于原四点 Gram
的大小，并把 HS 的源补偿与负接触保留在同一个应力组合中。
四附件局部性可用于切断远处历史影响；它本身不足以支付全体积
绝对和。固定格点源 fresh 律的无均值缺口已由 HC 与 GR 关闭，不再反复要求其
有限平均长度。宏观源下概率预算、M0 和固定纯幂仍需新的原模型
证据；完整非高斯共形极限继续作为最终目标。
