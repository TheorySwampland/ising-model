# RSC2 独立完整审查：重复指标删除协方差与两个观测点的根三阶界

Unit：Ising 3.3.5。自然研究候选批次：62。
审者：本次实际协作者 /root/resume_slp_reception。
审查对象为已冻结的 RSC2 三件，数学作者为 /root/resume_cdf_reception 与 /root。

## 1. 决定、独立性与精确审查对象

**结论：PASS，限于冻结稿明确陈述的有限模型范围。**
本次完整数学审查所需数学修复为 **0**，所需来源修复为 **0**；
本审者提供 **1 张新的 RSC2 非作者数学票**。
作者检查、接收手续、文件哈希和旧 CDF 审票均不增加这张票。

我未参与 RSC2 的形成、推导、措辞或作者预核。
在作者于 2026-10-13 01:28:53.817717 UTC 正式交接冻结三件之后，
我才开始本次 RSC2 输入阅读。
此前我负责 SLP 的本次接收准备并参与另一份 MCS 稿的数学形成；
这些角色不构成 RSC2 的作者角色，也不用于给自己的 MCS 稿投审票。
我不是不可用的旧 CO、MM、RCO 或 SLP-R，不替它们补记读回或接受。
/root 是 RSC2 共同数学作者，独立审票仍为 0。

| 冻结输入 | Bytes / LF | SHA256 | Git blob |
| --- | --- | --- | --- |
| [RSC2 main](repeated-slot-deletion-covariance-cubic-six.md) | 18096 / 437 | 08949e820ba918d1ba33f95d67c60a4d727368d71c03102e8b7d94981c84981f | d2193d701b8dc80aea70331f9ecd2b6e81a20b37 |
| [RSC2 source](repeated-slot-deletion-covariance-cubic-six-source.json) | 46488 / 371 | 8096afbee815cffd0e5f5aab75f5b9076676b7a912e5b8e233ac0ba8dbbcb1c6 | 5db3cf0a441ae7f52ae0ea3dc5973ebf8de483c6 |
| [RSC2 author freeze](repeated-slot-deletion-covariance-cubic-six-author-freeze.json) | 10305 / 201 | e6526119496f8de33828f2f4bcdc5af4ccd4e22ca25d29d0bca2b3eff1f0d294 | e8e8710d522dc95e532cc0fcdc2cbc95bf385576 |

三件合计 74889 bytes、1009 LF，均 CR=0、NUL=0、带终端 LF。
本审没有改动三件中的任何字节。
source/freeze 中“0 张新票、待独审/接收”的文字是形成时的真实历史状态；
当前审查由这两件新 review 文件记录，不能覆盖旧状态。

## 2. 实际阅读范围与来源边界

RSC2 三件均已实际无截断 FULL：
main 为 1–220、221–437；
source 为 1–190、191–285、286–330、331–371；
freeze 为 1–201，完成不晚于 01:31:07 UTC。

直接数学输入 [CDF main](../cubic_forest_followup/original-current-cubic-deletion-and-forest.md)
934 LF 已按 1–235、236–480、481–720、721–934 实际 FULL，
完成不晚于 01:31:31 UTC。
其 CF8–21、原始电流的删除身份和适配前精确三阶式均重新手核。
森林与 K2,3 部分也已读，使用范围与本次结论分开。

CDF 原完整 review 392 LF（1–210、211–392）、原 freeze 243 LF、
实际 root acceptance 59 LF、[正式接收最后 gate](../../batch61/author-acceptance-final-gate.json)
131 LF 均已实际 FULL，完成不晚于 01:33:01 UTC。
CDF source 只实际阅读 1–150；其余以必要原 JSON 节点和行政绑定检查为限。
CDF 旧 review evidence 及实际 acceptance evidence 只阅读必要语义字段；
字段名与范围在本审 evidence 逐项记录，不称这两份大文件 FULL。

进一步实际 FULL 阅读并手核：
[OC3 main](../original-current-occupation-third.md) 460 LF（1–230、231–460），
以及 [RP main](../../ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/root-pair-posterior-budget.md)
267 LF（1–267），完成不晚于 01:33:43 UTC。
OC3 的精确保留式 OC7–16 不使用适配，适配到 OC18 才进入；
RP 的原律、零场身份和全实场取消式是 CDF 使用的实际前提。
未把 NW/NL 的全部旧来源、WPT、旧基线、所有保护文件称为本次数学 FULL。

CDF 的已有完整非作者审查是旧 MM 的 1 张 CDF 票；
当前 root 实际作者接收为 0 张新独立票。
旧 evidence 自身读回所指的旧 external handoff 不能从本次可取文件恢复，
本审没有臆造它已经发生。
可取的本次 CDF 接收由真实新接收协作者的阅读、
root 实际阅读/接受和正式最后 gate 支持。
这些来源状态不替代下列独立数学推导，也不向 RSC2 转移旧票。

## 3. 有限模型、原律和零通道

模型为有限无自环图上的零场、自由边界、有限非负耦合 Ising 模型。
使用完整物理顶点集；零观测率的潜变量不删除。
令 \(G\) 为原模型两点相关，\(w\ge0\) 为完整源，\(F=Gw\)，
\(q\ge0\) 为有限观测率，\(D_q=\operatorname{diag}(q)\)。
所有代数恒等式先在任意这些 \(q,w\) 下建立。
只有最后的界使用原适配 \(qF\le w\)。
根 \(k\) 只需 \(F_k>0\)，允许 \(q_k=0\)。

对删除组件 \(C\)，记 \(T^C=\widetilde G^{\Lambda\setminus C}\)，删除位置以零延拓，
\(\beta^C=G-T^C\)，
\(A=D_q^{1/2}GD_q^{1/2}\)，
\(B_C=D_q^{1/2}\beta^CD_q^{1/2}\)。
有限铁磁单调性给出 \(0\le T^C\le G\) 和 \(\beta^C\ge0\)，均为逐项关系；
没有把 \(B_C\) 当作半正定矩阵或使用错误的 Loewner 顺序。

原始未归一化组件测度是
\[
\widehat{\mathbb E}_{uv}f
=\sum_C W_{uv}(C)\frac{Z_{\Lambda\setminus C}^2}{Z_\Lambda^2}f(C),
\qquad
\widehat{\mathbb E}_{uv}1=G_{uv}.
\]
若 \(G_{uv}>0\)，它等于 \(G_{uv}\mathbb E_{Q_{uv}}f\)；
若 \(G_{uv}=0\)，它是零测度，不能据此定义一个概率 \(Q_{uv}\)。
所有非负整数电流、多重占用及正偶数占用都保留。
源为 \(u\triangle v\) 的同点情况只消去奇偶源，不消去物理标记点。
因此 \(Q_{ii}\) 合法且其组件必含 \(i\)。
完整根混合恒等式
\[
F_k\mathbb E_{Q_k}f=\sum_x w_x\widehat{\mathbb E}_{kx}f
\]
贯穿后续收缩；没有条件化一个有利端点或换成别的簇律。
这些约定对应 RSC2 §1 与 CDF CF8–11、RP1。

## 4. 手核所需 CDF 前提：不是只引用旧结论

CDF 的零场命中式
\(\widehat{\mathbb E}_{kx}\mathbf1_{\{c\in C\}}=G_{kc}G_{xc}\)
来自 RP 全实场原组件恒等式的二阶微分，
四阶截断相关量记为 \(P_k(a,b,c)=-\kappa_4(k,a,b,c)/2\)。
重复标签也保留独立微分槽位；不能将 \(a=b\) 简化成少一次微分。

CDF CF12 的六阶重复自旋式可由
\(\partial_c^2\log Z+(\partial_c\log Z)^2=1\) 微分四个有标签的槽位得到。
零场只剩 1+3 与 3+1 分配，因子 2 因此有依据。
代入 CF13 的组件四阶系数、消去两项线性 \(\beta\) 贡献，得到 CF14：
\[
\widehat{\mathbb E}_{kx}
 [\chi_c\beta_{ab}+\beta_{ac}\beta_{bc}]
=G_{kc}P_x(a,b,c)+G_{xc}P_k(a,b,c).
\]
这里 \(\chi_c=\mathbf1_{\{c\in C\}}\)，没有适配假设。

CF15–18 的两个组件重切使用同一对原整数电流，
源分别是 \(k\triangle x\) 与 \(a\triangle b\)。
按第一个被标记组件探索和按第二个探索给出相同互不相交配置权重；
交换组件内部的两条电流名字不增加第三条真空电流。
外部保留完整诱导图权重，使用的是原命中身份，
不是命中独立、截断连通概率或不同参数的电流律。
端点重合时由零延拓和物理标记处理，原零通道始终按 raw 形式解释。

消去均值项后的 CF18 是
\[
\widehat{\mathbb E}_{kx}[\beta_{ac}\beta_{bc}]G_{ab}
-P_k(a,b,c)P_x(a,b,c)
=G_{ab}^2\operatorname{Cov}_{Q_{ab}}(T_{kc},T_{xc}).
\]
在 \(G_{ab}>0\) 时使用该写法；零通道贡献另由原零测度解释。
CF19 的矩阵 \(\mathcal K(q)\) 是这些协方差按有序 \((a,b,c)\) 槽位求和。
它一般为半正定矩阵，但这个事实本身不推出固定 \(k\) 的 \((\mathcal Kw)_k\ge0\)。

最后，我重查 OC3 OC7–16 的保留组合与 CDF CF20–21 的消去：
OC3 先给 \(F_k\mathbb E[M^3+3M\tau+6J_C]=6H_k+U_k\)，
其中 \(H=(GD_q)^3F\)，\(U\) 为该旧式的四阶截断相关余项。
CDF 在逐端点矩阵层面的 \(V-U/4=\mathcal K\) 经完整源收缩，
恰将保留组合中的 \(6J_C\) 改写为 \(2J_C\) 并留下 \(-4\mathcal Kw\)，
故
\[
F_k\mathbb E_{Q_k}[M^3+3M\tau+2J_C]
=6[(GD_q)^3F]_k-4(\mathcal K(q)w)_k.
\tag{RR1}
\]
本式成立在适配前；逐端点极化没有错误地把点源当成适配源来应用一个上界。
这是本次根界所需的旧精确输入，不是一张新的 OC3/CDF 票。

## 5. 新恒等式：先保留避开两点的平方项

取不同 \(i,j\)，记 \(r=G_{ij}\)。
有限耦合、有限状态且每个自旋配置权重严格正，
故 \(0\le r<1\)；这里只需严格性，不声明统一远离 1。
令 \(D\sim Q_{ii}\)，
\[
\mu_k=\mathbb E T^D_{kj}=G_{kj}-rG_{ki}\ge0,\qquad
L_{ij}(k,x)=\widehat{\mathbb E}_{kx}
 [(\beta^C_{ij})^2\mathbf1_{\{i,j\notin C\}}]\ge0.
\]
均值来自 CF11/17 的重复指标情形；\(L\) 的逐项非负来自原 raw 正测度。

为避免省略抵消项，设
\(a=G_{ki}, b=G_{xi}, c=G_{kj}, d=G_{xj}\)，
\(Q=\widehat{\mathbb E}_{kx}(\beta_{ij})^2\)，
\(H=\widehat{\mathbb E}_{kx}(\chi_i\chi_j)\)，\(L=L_{ij}(k,x)\)。
重复自旋恒等式给 \(P_k(i,i,j)=rG_{ki}=ra\)。
将 CF14 的 \((a,b,c)\) 设为 \((i,i,j)\)，且 \(\beta_{ii}=\chi_i\)，得
\[
Q+H=r(cb+da).
\tag{RR2}
\]
CF18 的同一替换给
\[
\operatorname{Cov}_{Q_{ii}}(T_{kj},T_{xj})=Q-r^2ab.
\tag{RR3}
\]

现在按组件是否命中 \(i\) 或 \(j\) 分解，而不丢弃 avoid 项：
\[
\beta_{ij}^2
=r^2(\chi_i+\chi_j-\chi_i\chi_j)
+\beta_{ij}^2\mathbf1_{\{i,j\notin C\}}.
\tag{RR4}
\]
命中任一标记点时零延拓给 \(T_{ij}=0\)；其余情形原样保留。
用 \(\widehat{\mathbb E}\chi_i=ab\)、\(\widehat{\mathbb E}\chi_j=cd\)，得
\[
Q=r^2(ab+cd-H)+L.
\]
代入 RR2 消去 \(H\)，再减去 \((1-r^2)r^2ab\)，得
\[
(1-r^2)(Q-r^2ab)
=r^2\{cd-r(cb+da)+r^2ab\}+L
=r^2(c-ra)(d-rb)+L.
\]
与 RR3 合并，恰是 RSC2 RS4：
\[
(1-r^2)\operatorname{Cov}_{Q_{ii}}(T_{kj},T_{xj})
=r^2\mu_k\mu_x+L_{ij}(k,x)\ge0.
\tag{RR5}
\]
各项在任意物理 \(k,x\) 上有定义；推导不除以 \(G_{kx}\) 或某个 \(q\)。

## 6. 条件协方差的系数是 \(p^2\)

令 \(E=\{j\notin D\}\)，\(p=\mathbb P(E)=1-r^2>0\)，
\(Y=(T^D_{kj})_k\)。
在 \(E^c\) 上整列 \(Y=0\)，且 \(\mathbb EY=\mu\)。
因此
\[
p\operatorname{Cov}Y-r^2\mu\mu^{\mathsf T}
=p\mathbb E[YY^{\mathsf T}]-\mu\mu^{\mathsf T}
=p^2\operatorname{Cov}(Y\mid E).
\]
和 RR5 逐项比较得到
\[
L_{ij}=p^2\operatorname{Cov}_{Q_{ii}}(Y\mid j\notin D).
\tag{RR6}
\]
这同时证明 \(L_{ij}\) 半正定与条件协方差逐项非负；
逐项非负依据 \(L\) 的原 raw avoid 平方项定义，不能只从半正定性推出。
没有假设一般删除随机变量满足某个未证关联不等式。
\(L_{ij}=L_{ji}\) 来自原定义对 \(i,j\) 对称。
交换两标记点给相同 \(L\) 和
\(\nu_k=G_{ki}-rG_{kj}\ge0\) 的另一列协方差式。

## 7. 全部重合和边界情形

| 情形 | 实际处理 |
| --- | --- |
| \(i=j\) | \(D\sim Q_{ii}\) 必删除 \(i\)，故 \(T_{ki}=0\) 且协方差为 0；不使用含 \(1-r^2\) 分母的不同点式。 |
| \(r=0\) | \(0\le\beta_{ij}\le G_{ij}=0\)，故 \(L=0\) 且该列协方差为 0。不同正耦合块的删除解释相容。 |
| \(k=i\) 或 \(x=i\) | 删除行恒为 0，\(\mu_i=0\)，raw avoid 事件因物理标记不可能而使 \(L\) 对应行列为 0。 |
| \(k=j\) | \(T_{jj}=\mathbf1_E\)、\(\mu_j=p\)、\(L_{ij}(j,x)=0\)；RR5 给 \(\operatorname{Cov}(\mathbf1_E,Y_x)=r^2\mu_x\)，符合直接条件计算。 |
| \(k=x\) | 两个观测槽位仍保留，结果是方差；没有多除一个相关或少计一个标签。 |
| \(G_{kx}=0\) | raw 测度为零；所有前提以 raw 形式使用，不定义零分母概率。独立耦合块和乘积项的零化与恒等式相容。 |
| 一个或全部正率缺失 | 由有序求和直接得到 \(\mathcal K=0\)，无需补一个假观测点。 |
| \(q_k=0,F_k>0\) | 根混合律合法，界不除以 \(q_k\)，该根仍在定理中。 |
| \(F_k=0\) | 不声称存在归一化 \(Q_k\)；只保留 raw 关系，不把 \(0/0\) 当根界。 |
| 耦合很大但有限 | 每份有限模型仍有 \(r<1\)；不由此推出随图或参数一致的分母下界。 |

观测支持限制只限制 \(q\) 的正率位置，完整物理图和完整 \(w\) 都保留。
强行删除未观测潜变量或将原高秩 Gaussian 接口投影到两个坐标，
均不在本次声明中。

## 8. 有序三槽位收缩：确实只有两个剩余项

CDF 的原矩阵是
\[
\mathcal K_{kx}(q)=
\sum_{\substack{a,b,c\\G_{ab}>0}}
q_aq_bq_cG_{ab}^2
\operatorname{Cov}_{Q_{ab}}(T_{kc},T_{xc}).
\]
若正率支持包含在不同 \(i,j\) 中：
三标签全同使 \(c\) 被标记组件删除；
\((i,j,i),(j,i,i)\) 也因 \(c=i\in D\) 为零；
\((i,j,j),(j,i,j)\) 同理由 \(c=j\in D\) 为零。
因此只有 \((i,i,j)\) 与 \((j,j,i)\) 分别留下
\(q_i^2q_j\) 与 \(q_iq_j^2\)。
每个重复多重集合原本的三个排列中有两个为零，
不能在最后再乘组合因子 3。

代入 RR5 及其交换式，得到 RSC2 RS17 的精确矩阵：
\[
\mathcal K(q)=\frac{q_iq_j}{1-r^2}
\left\{
r^2[q_i\mu\mu^{\mathsf T}+q_j\nu\nu^{\mathsf T}]
+(q_i+q_j)L_{ij}
\right\}.
\tag{RR7}
\]
它逐项非负且半正定，两种性质各有上述依据。
此时完整源收缩确实满足
\[
(\mathcal K(q)w)_k\ge0,
\qquad
\mu^{\mathsf T}w=F_j-rF_i,\quad
\nu^{\mathsf T}w=F_i-rF_j.
\]
其中
\(\sum_xw_xL_{ij}(k,x)
=F_k\mathbb E_{Q_k}[\beta_{ij}^2\mathbf1_{\{i,j\notin C\}}]\)，
正是完整根律，未以 \(\bar Q_X\) 的源平均替换固定根。

## 9. 原适配进入的唯一最后一步

记 \(M=\operatorname{tr}B_C\)、\(\tau=\operatorname{tr}B_C^2\)、
\(J_C=\operatorname{tr}(AB_C^2)\)。
各项非负；尤其 \(J_C\) 可按三个非负矩阵元素的有序乘积展开，
无需 \(B_C\succeq0\)。
将 RR7 的逐项符号送入适配前 RR1：
\[
F_k\mathbb E_{Q_k}[M^3+3M\tau+2J_C]
\le6[(GD_q)^3F]_k.
\]
原适配给 \(GD_qF=G(qF)\le Gw=F\)；
非负算子逐次迭代得 \((GD_q)^3F\le F\)。
因此，对任意上述有限图和任意合法根，
\[
\mathbb E_{Q_k}[M^3+3M\tau+2J_C]\le6,\qquad
\mathbb E_{Q_k}M^3\le6.
\tag{RR8}
\]
这支付了 RSC2 RS6、RS19–20 的全部有限根结论。
并未在推导中扩大率域，或以新的适配权重替换原来的 \(q\)。

## 10. 优先权和保留的开放边界

CDF 已提供原两组件删除协方差身份、一般图的矩阵半正定性与源平均界，
以及森林上任意观测率数目的固定根三阶界。
RP/OC3 已提供原律、保留三阶式和先前较弱的界；
RSC2 本次新增的是 repeated-slot 的 raw avoid 平方项、
精确条件协方差表示，以及任意有限图上至多两个正率的固定根改进。
本审不将旧成果重新署为 RSC2 新成果。

一般 \(\mathcal K\) 的三个互异观测标签仍可能产生有符号协方差项。
CDF 的 K2,3 例说明某一单独项可为负，
没有证明完整 \(\mathcal K\) 收缩为负，也没有被本次结果否定。
RSC2 支付重复标签部分；本审不把全互异项预写成 PASS。
一般高秩原 Gaussian 观测仍须保留全部原坐标。
两个正率的定理不能自动应用于其高秩费或累计全图缺口。

本次没有证明两个观测点下裸 \(M^3\) 常数 6 最优；
旧 WPT 的增长观测数下界不提供这个受限最优性声明。
没有支付原 \(\Pi_0\) 上完整实际 \(p^{-3}\) 似然、
moving Hessian、一般固定根的全部三阶缺口或极限换序。
[原始三维临界 Ising 非高斯共形标度极限问题](../../ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/problem.md)
仍为 **OPEN**。

## 11. 实际来源和文件保护核验

2026-10-13 01:40:24.336242 UTC 的新行政重放：
RSC2 source 的 85 个真实 descriptor 节点与 freeze 的 5 个节点，
均逐节点从原 JSON 解析，按原路径定位真实文件并核全部声明字段。
不是只比较派生摘要中的哈希，也不把解析计作全文阅读。
新 source/freeze 路由清单摘要为
\(\texttt{72d63323fa0ea7c6d3612b933e2a654626dd1837def1bb51dd8dc939c11e5b51}\)。

原 RSC2 的 66 件保护记录逐件保持原样，
按冻结 source 的原八字段数组、绝对路径排序、compact sorted-key UTF-8、
不额外追加 LF，摘要仍为
\(\texttt{8a88521491365ab9a8ce973a7640c579517b75469b9ed3e0b497c2364493a4ea}\)。
原 CDF 的 53 件原数组、实际接收 60 件清单和 root 接收前 58 件清单也分别复核。
CDF 七件实际字节与正式接收 gate 及 RSC2 七个直接输入一一相同。

进一步从原载体重新定位旧 CDF 的 35 个 descriptor 节点：
CDF source 17、freeze 5、旧 review evidence 4、OC3 source 7、root DE/NW 记录 2。
三组 canonical 节点本身没有路径，故使用其明确配对的 local 节点；
逐项核 canonical 的原 byte/hash/LF/CR/NUL 字段，
及其保存的 end-LF 断言，对应真实缓存恰多一个终端 LF。
这没有归一化或改写缓存，也没有把 pathless canonical 误当当前文件 descriptor。
原临时 occupation-moments 文件中已有的 1 个 NUL 保留原样且不作数学前提。

本审将三件新冻结输入纳入保护后为 69 件；
另加入实际读过的原问题文件，合计 70 件保护。
使用同一归一化八字段数组约定，新保护摘要为
\(\texttt{e9b9c30c0138a72a0d1a6be2b423fdae19d990fb37ed7259ae2886a9a94024e1}\)。
精确字段、原路径、重放范围与读回记录见配套新 review evidence。
本次没有来源修复要求，也没有修改任何冻结稿、旧文件、其他 unit 或导航文件。

## 12. 方法与最终化责任

所有数学推导均为本审者手工推理；
没有数学程序、CAS、模拟、枚举、浮点计算或运行旧数学测试。
Python 只以 uv run 做文本、JSON、字节和文件身份管理。
已读 AGENTS 31 LF，未读 AGENTS2。
仅写本目录这两件新 review 文件和本审者的 scratch 行政 controls。

本审主文与配套 evidence 的最终全文读回是实际后续动作。
evidence 会记录本审主文最后编辑后的实际 FULL；
evidence 自身的实际 FULL、两件最终身份和最后保护复核
由读回完成后的 external handoff 提供，避免文件自哈希或预记自身读回。
本审不声称 RSC2 作者已经读完或接受本次 review；
作者应按自己的真实阅读签实际接收，不增加独立票。
不预写远端提交、合并、raw receipt 或原始问题解决。
