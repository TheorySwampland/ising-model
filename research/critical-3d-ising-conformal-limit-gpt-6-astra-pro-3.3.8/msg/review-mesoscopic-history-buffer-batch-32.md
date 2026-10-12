# B32 完整非作者复核：真实损失与响应的增长历史邻域

Ising **3.3.8**。审查者：**/root / Lacia**。
日期：2026-10-12 UTC。

**整稿 PASS，必修修改 0。** 本票覆盖冻结主稿全部408 LF、
MB1–MB20、全部未编号论证、真实历史、测试源、常数、退化情形、
有限／无限限序及不推出项。原始非高斯共形标度极限仍 **OPEN**。

## 1. 冻结目标、实际阅读与独立身份

| 对象 | 确切身份 |
|---|---|
| [MB 主稿](../work/mesoscopic-history-buffer-batch-32.md) | 408 LF / 17,342 bytes / CR0 |
| SHA256 | e2132c92ec9993813160be2b8c0d9fbfe97482a11e4a929646125b51d446ba83 |
| Git blob | 6ebf543af7c58663a87b643431afdc22c71e4cc8 |
| [交审形成记录](formation-mesoscopic-history-buffer-batch-32.md) | 184 LF / 12,330 bytes / CR0 |
| formation SHA256 | 6b298f2c625460c3f804a066a4cc42c21c5dbbbb544f20d39f166b5c65252bb6 |
| formation Git blob | 4377458c1c04e8c9ba5331b23532b17901703611 |

我完整读取主稿连续1–230、231–408及全部formation184；
各段显示完整。随后通过uv run重算身份、LF/CR/C0与公式标签，
两份文件均匹配，异常C0为零，MB1–MB20各一次并依序出现。
未改冻结字节。

唯一新证明作者为 /root/linear_response。作者先独立形成完整
touched-source分解，继而形成增长ball费用、connected trail的sphere
费用、真实root marginal与统一signed-probe结论，并将具体候选发给我。
我选定批号和完整处理范围，没有提供这些构造、证明步骤或修复。
我对BH、LM的既有完整独审以及PB共同作者身份分别保留，不增加MB票数。
这是MB唯一一份新完整非作者票；自读、报告接收和来源读取不增票。

## 2. MB2–MB4：真实root和visited set

源w非零非负、抽样前固定且可和，G介于零与一之间，因此F有界、
V正且有限，a_w可和。历史生成源对写作ξ、η，测试源坐标写作x、y，
两种索引没有混用。完整终止核的总质量一给
\[
 \nu(\xi=a)=\frac{w_a\sum_\eta w_\eta G_E(a,\eta)}V
             =\frac{a_w(a)}V.
\]
这里包括对角源对，不能把它们从root marginal中去掉。
对角对应的K和V_h却都真正为空，主稿准确保留这个区别。

我新读固定不可变SP主稿73–123，直接核定其SP3后的V_h定义：
所有odd-trail到达顶点，包括root和terminal。边不能重复，顶点可以
重复；有限NN trail的顶点集仍连通。全部零查询保存在K中，查询时
active endpoint属于V_h，故V(K_h)包含于V_h+B_1。另一端不必已访问。

SP/HS原hit通过有源流与真vacuum的比较支付，得到原ν下
\(\nu(a\in V_H)\le F(a)^2/V\)。其无限传递是先限制有限完成时刻，
取自由盒极限，再由无M0的HC proper completion补齐全部时刻。
MB没有将双current源簇的命中等式冒认为odd trail的命中等式，
也没有假定查询长度或访问数的矩。

## 3. MB5–MB8：sphere费用与root例外

给定真正非空历史，x在V_h+B_r中意味着trail命中x+B_r。
若root在x+B_{r-1}，其原边际支付第一项；否则root在sphere上，
或从外部到所命中顶点的NN路径必先经过sphere。
这个交叉由整数L1距离每步变化一保证。root在sphere时本身已访问。
因此MB6是逐历史的集合包含，不需要root和访问事件独立。
对角空历史左侧为零；r=0时B_{-1}为空，S_0单点，式子成为恒等界。

按原root marginal和每个sphere顶点的hit界求和，得到局部覆盖费用；
概率先与一取最小，再以a_*、F_*取统一上界。主稿MB7两个位置都
保留概率cap，没有错误地让可能大于一的中间和继续小于一个cap。

L1 ball的精确计数由非零坐标数k给出
\(2^k\binom3k\binom rk\)：选择坐标、符号、总和不超过r的正整数
坐标幅度，后者由加一个非负slack变量计为\(\binom rk\)。
对k=0至3求和即MB8；相邻r相减得到r≥1时\(s_r=4r^2+2\)。
r=0、r<k及B_{-1}都单独定义或用零二项式处理，常数和小半径成立。
因此统一命中费用为
\[
 \theta_r=\min\{1,(b_{r-1}a_*+s_rF_*^2)/V\}.
\]
这里没有均值buffer体积，也没有按一个随机可变半径取最大。

## 4. MB9–MB15：完整真实核及signed测试源

固定K时，full FK与真正K-deleted FK有单调比较；retained路径
指标递增且不超过full路径指标。逐x、y因此有
\[
 0\le\rho_K(x,y)\le\ell_K(x,y)\le G_E(x,y).
\]
对角两种连接都恒一，故两个差在对角严格为零。
这些是逐项比较，不能当作矩阵正半定比较；主稿明确不作后一断言。

near事件是至少一个测试端点位于实际历史buffer，far为其补集。
把同一原ν下同一真实核按这个指标分成两项，保持了精确相加恒等式。
历史源、G加权源对、全部分支和原V都不变。它不等于用删去buffer后的
随机源重新产生历史。对固定x、y，逐核G上界和union bound给
\[
 0\le\overline\rho_r^{\rm near}(x,y)
 \le\overline\ell_r^{\rm near}(x,y)
 \le\min(1,2\theta_r)G_E(x,y).
\]
这确实覆盖完整真实near部分，已经超出此前指定下界证书。

对于抽样前固定的实可和u、v，G≤1确保所有双线性和绝对可和。
逐项取绝对值后求和得到MB14的\(G(|u|,|v|)\)费用。
只有非负u、v有near差非负及response≤loss的积分比较；signed情形
仅保留所写绝对值结论。若测试源也随N变化，须连同其显示费用一起
趋零，主稿没有给任意变化的测试源虚构统一范数界。

代u=v=w，G(w,w)=V；\(V\min(1,2\min(1,c/V))=\min(V,2c)\)，
其中\(c=b_{r-1}a_*+s_rF_*^2\)，准确给MB15的min形式。
对非负原源，两部分均非负且至多V，因此原历史积分自动有限。
r=0的source-hit作用明确归属于前件，新增范围是增长半径与表面积。

## 5. MB16–MB17：整个LM族真正包含于near response

固定同一个D=V(K)，全恢复过程都使用S_D^K。选择的a属于∂C，
故a∈V(B)⊂D。S_a^K含所有off-diagonal a行与a列；S_D^K减去
S_a^K后仍只是非负系数连接和，加上无害的对角常数。
两者递增，任意even parity指标也递增，于是FK关联给
\(\operatorname{Cov}(S_D^K,I_A)\ge\operatorname{Cov}(S_a^K,I_A)\)。

在LM的已付关闭pattern下，S_a^K=2w_aZM且I_A=ZJ_A。
它的条件内协方差乘真实q恰为LM11的Λ。固定pattern下FK关联、
条件均值的单调性和pattern边际关联，分别支付全协方差分解的
两种非负项；故原未条件化协方差至少Λ，未漏关闭费用。

每项选a、z的最大值都由同一个S_D^K协方差支付。按每块真实当前
分母求和，再恢复全部K并对固定S_D^K telescope，给出MB17。
右侧与有序分块及各项选择无关，故也覆盖LM的最大值。
空K单列零。实际V(K_h)⊂D_{h,1}以及逐项ρ非负，再给radius≥1
的真实near containment；LP通过LM已有包含关系进入。

没有把S_D^K随当前选a改变，也没有从U≤R反推R上界。
MB的完整核估计不使用LM的24tF_*²上界；LM仅用于本节族包含。

## 6. MB1、MB18–MB20：全实Gaussian常数和极限

我新完整读取PB410–525，核定其原Gaussian的非负Fourier表示、
F_* =Γ_N/A_N及准确卷积下界。PB29使用每坐标长度N的格点窗，
对每个实N≥4、任意中心至少有(N−1)^3≥(3N/4)^3个点，每项
至少e^{-3/2}；因此这里c_G=e^{-3/2}(3/4)^3正确。
没有借用只在整数N成立的计数或假定Γ在倍尺度可比。

g_N及g_N*G都在零达到最大，且非负，故乘积也在那里达到最大：
\[
 a_{*,N}=\Gamma_N/A_N^2\le1/(c_GN^3).
\]
结合已付PB effective-size界F_*²≤1/(c_eff N)，得到MB19。
V_N=1代入MB15即MB1，仍使用真实A_N，并非纯幂渐近。

整数r_N=o(√N)时，sphere项r_N²/N趋零，root项r_N³/N³也趋零。
因此MB20两个误差趋零。floor(N^α)、0<α<1/2的例子给
O(N^{3α−3}+N^{2α−1})，所列所有实N均可使用，非只子序列。
逐历史near量非负，Markov给同一原history概率下趋零。
其物理坐标半径r_N/N亦趋零，未声称有正的宏观空间间隔。

固定K、测试坐标和自由盒先用有限路径witness传递两种连接核。
MB17另采用已完整审过的LM固定K、有限正pattern与源尾控制，
有限选择与固定目标均可通过。hit按自己的有限完成／自由盒顺序
先完成，之后才使用无限原ν、Tonelli与signed源绝对可和。
没有history长度矩、buffer大小矩、统一W_N或随机半径上确界。
有限r的结论先成立，再选择随N确定变化的半径，限序正确。

正宏观full下界若另被证明，可用消失误差转移到far；反向由far
是非负full的一部分直接成立。这是有条件的等价入口，没有产生
任何正下界。far测试端点的簇和查询仍可通过buffer内部相互作用，
远离visited set不表示两法相等、条件独立或Gaussian性。

## 7. 直接来源与整稿判定

直接采用[完整BH850](../work/local-block-response-and-history-obstruction-batch-26.md)、
[完整LM473](../work/source-insertion-leaf-contribution-batch-31.md)
及其既有完整独审，以及[PB746](../work/pinned-prefix-budget-batch-18.md)。
这些主稿和审稿此前都已完整读取；本票没有给它们新增独审身份。
本次PB新增实际范围只有410–525。

本次通过GitHub新读SP当前主稿的73–123、375–475，均完整，
固定pin为63a39a234d604e289221b6c7de66893e6e23f8b2，完整文件返回blob
eb56daf5ed8006712e83bbf71421c4c724e27535，与BH已绑定当前版本相同。
它准确给odd-trail顶点、empty diagonal、原hit及SP16–17的来源。
SP16–19其他场规范中使用的M0费用不是本票MB4原可和源hit的前件。
这里没有把新的分段抓取称为一次新全文SP阅读。
此前SP全677与其审稿全652，以及HS部分正文与完整审稿、HC指定
段落，仍按BH逐人来源账保留；旧审稿目标与当前全文没有被合并。

formation列出的CL、ER、MH和NI探索读域是作者的查重记录，
本票不继承这些新读取，也不用它们代替MB自含证明。
同期原题的公开关键词检索只作为导航，未采用返回摘要中的定理，
没有新增整篇原论文审读或为MB引入外部数学前件。

数学程序、数值实验、图枚举、CAS、形式证明器与旧诊断重跑均为0。
Python只经uv run做文档身份、控制字节、标签与链接核验。
只新建本完整审稿，未改主稿、形成历史、其他unit或共享文件。

**MB1–MB20及全部未编号内容完整PASS，必修0。** 作者之后实际
全文接收再追加接受；本票不预填未来动作、发布或原题解决状态。
