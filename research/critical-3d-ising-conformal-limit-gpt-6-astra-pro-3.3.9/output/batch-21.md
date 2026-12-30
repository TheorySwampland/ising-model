# 第二十一批：四异源连接的直接增长下界

**Ising 3.3.9；2026-10-12 UTC。** 接续 [第二十批](batch-20.md)，其发布提交为 [e20a83bc](https://github.com/TheorySwampland/ising-model/commit/e20a83bce859ae5f700cf39fd66c99092a9c25fd)。本批完整原作是 [SSG1–SSG28](../work/source-split-contact-growth.md)，配套 [指定非作者完整审查](../work/source-split-contact-growth-review.md) 与 [实际作者接收](../work/source-split-contact-growth-acceptance.md)。实际采用身份与字节见 [source-21.json](../input/source-21.json)。

全部 SSG1–SSG28 已获指定非作者全文审查 PASS，实际作者已全文接收，无数学修订。**原三维临界非高斯共形标度极限仍为 OPEN，未被否定。** 本批把已有的二源真实连接转成四个不同物理源的真实单流连接，并在原磁响应 law 内重新计算全部权重。四异源项得到与先前重复根项相同的增长因子；六个两两距离同时超过一个增长的对数晶格半径后，仍有显式增长下界。所选子事件同时具有趋零上界，因而没有得到非消失四点振幅。

## 1. 场论意义与准确对象

始终使用原题指定的三维最近邻临界零场自由无限态。固定耦合 \(\beta_c\) 和完整 Gaussian 探针

\[
w_N(x)=e^{-|x|_2^2/(2N^2)},\qquad
M_N=\sum_xw_N(x)\sigma_x,\qquad
V_N=EM_N^2,\qquad L_N(u)=Ee^{uM_N/\sqrt{V_N}}.
\]

Gaussian 是这条路线选择的非负 Schwartz 探针；原题仍要求全部实 Schwartz 混合矩，并未缩减。辅助量为

\[
W_{2,N}=\sum_xw_N(x)^2,\qquad
\lambda_N=V_N/W_{2,N},\qquad
\kappa=\coth(\beta_c/2)>1.
\]

已采用的原临界 susceptibility 输入给出 \(\lambda_N\to\infty\)，且沿全部实 \(N\to\infty\)，无需子列。没有假定其幂律增长率。

对四个互异源组成的集合 \(A\)，定义

\[
c(A)=G(A)P_0^A(A\text{ 的四个源同属一个完整物理流簇}),\qquad
G(A)=E\prod_{x\in A}\sigma_x.
\]

\(P_0^A\) 是 CC 已构造的实际无限体积固定源 current law；正偶计数也属于物理支撑。引入有序四点收缩

\[
\mathfrak c_{N,>h}
=V_N^{-2}\!
\sum_{\substack{x_1,x_2,x_3,x_4\\
|x_i-x_j|_1>h\;(i<j)}}
\left(\prod_{i=1}^4w_N(x_i)\right)c(\{x_1,x_2,x_3,x_4\}).
\]

在 CTR 的原完整 response-root Palm law 中，令 \(q_{N,4,>h}(u)\) 表示接触、完整计数 \(J=4\)、六个距离均超过 \(h\) 的概率。DCR 的精确系数在这里是

\[
\boxed{\quad q_{N,4,>h}(u)
=\frac{u^4}{6uL_N'(u)}\mathfrak c_{N,>h}.\quad}
\]

第一个标记 slot 始终保留，故分母为 \(3!=6\)。它是实际完整接触 \(q_N(u)\) 的子事件，不把高计数项删除后重新归一化。

这一四点单流连接项是四阶非高斯亏损中的非负部分。DCR 已证明还存在额外 vacuum 连接项；本批没有证明单流项占据固定比例。

## 2. 主要结论

设

\[
c_{\beta_c}=\frac{e^{-36}}{16\kappa\,108^{1/3}}.
\]

首先，所有四个物理位置互异，即 \(h=0\)，当 \(\lambda_N\ge55296\) 时有

\[
\boxed{\quad
q_{N,4,>0}(u)\ge
c_{\beta_c}e^{-u^2/2}
\frac{u^2\lambda_N^{1/3}}{V_N},
\qquad u>0.\quad}
\]

这支付了一个先前未支付的直接四异源下界。RSC 的碰撞剥离是加性误差估计，不能单独从稀有的 CPG 重复根项推出这一结论；本批使用新的实际源分裂。

其次，选择

\[
h_N^{\mathrm{split}}
=\left\lfloor\frac{\log\lambda_N}{6\log\kappa}\right\rfloor.
\]

则 \(h_N^{\mathrm{split}}\to\infty\)，且 \(h_N^{\mathrm{split}}/N\to0\)。对所有充分大的实 \(N\)，同一个尺度阈值适用于每个 \(u>0\)，并且

\[
\boxed{\quad
q_{N,4,>h_N^{\mathrm{split}}}(u)
\ge c_{\beta_c}e^{-u^2/2}
\frac{u^2\lambda_N^{1/6}}{V_N}.\quad}
\]

因此对每个固定 \(U>0\)，

\[
\inf_{0<u\le U}
\frac{V_Nq_{N,4,>h_N^{\mathrm{split}}}(u)}{u^2}
\ge c_{\beta_c}e^{-U^2/2}\lambda_N^{1/6}
\longrightarrow\infty,
\]

\[
V_N\int_0^Uq_{N,4,>h_N^{\mathrm{split}}}(u)\frac{du}{u}
\ge c_{\beta_c}(1-e^{-U^2/2})\lambda_N^{1/6}
\longrightarrow\infty.
\]

这里发散的是乘上 \(V_N\) 后的量。没有证明未乘 \(V_N\) 的概率或场积分保留正极限。

## 3. 有限路径改变源，成本保留在实际 law 中

第二十批的 SSS 核沿确定的有限简单路径 \(P:r\to t\) 改变边 parity，保留全部旧正边，并使整条 \(P\) 为正。其完整无限 law 有有限测度支配

\[
(K_P)_*\bigl(G(y,z)P_0^{\{y,z\}}\bigr)
\le\kappa^{|P|}
G(\{y,z,r,t\})P_0^{\{y,z,r,t\}}.
\]

相关函数 \(G\) 因子不能约掉。四个顶点及有限路径先固定，再使用已接受的完整 sigma-field 支配；没有从有限边弱收敛直接推断非局部连接。

在原二源 current 中，\(y,z\) 属于同一个有限完整组件。若 \(r\in C_y\)，新核的输出支撑包含旧组件及 \(P\)，从而把 \(r,t,y,z\) 连成同一组件。这给出

\[
\boxed{\quad
c(\{r,t,y,z\})
\ge\kappa^{-|P|}G(y,z)
P_0^{\{y,z\}}(r\in C_y).\quad}
\]

原稿 SSG8 的这一下界是新应用的关键。它从真实二源事件产生真实四源事件，没有反用磁响应接触不等式。原晶格的物理边和耦合没有删除或调整。

## 4. 一个具体子事件及其三个有序位置

取整数 \(1\le m\le N\)、\(0\le h\le m\)，实数 \(A_0>0\)，令

\[
d=(h+1)e_1,\qquad v_h=|B_1(0,h)|.
\]

所选实际事件 \(\mathcal F\) 满足：完整计数为四，第一 slot 是根 \(r\)；唯一一个 residual slot 位于 \(r+d\)；删去它之后，其他两个 residual slots 按原顺序记为 \(y,z\)；要求

\[
|y|_2\le A_0N,\qquad |y-z|_2>m,\qquad |r-y|_2\le m,
\]

且四个源两两距离均超过 \(h\)，同时属于同一物理流簇。

对固定的 \(r,y,z\)，残余位置中的 \(r+d\) 恰有三种选择；删去该唯一值后可以恢复有序 \(y,z\)，故三个像互不相交。第一标记位置不参与置换。这使源级数中的系数成为

\[
\widehat Q_{N,u}(\mathcal F)
=\frac{3a^4}{6uL_N'(u)}\,T_N
=\frac{a^4}{2uL_N'(u)}\,T_N,\qquad
a=u/\sqrt{V_N},
\]

其中 \(T_N\) 是原稿 SSG10 的非负有序源和。这里的辅助 \(a\) 不是原题最终场的网格参数。

这条等式按实际记录重新计算重数，并不假设新事件与 CPG 旧重复根事件具有相等概率。

## 5. 一条真实连接路径提供许多可分裂位置

使用原二点 prior

\[
\pi_N(y,z)=w_N(y)w_N(z)G(y,z)/V_N.
\]

CPG 已支付

\[
\pi_N\{|Y|_2\le A_0N,\ |Y-Z|_2>m\}
\ge
\left[1-3e^{-A_0^2/4}
-\frac{\chi^{(2)}(m)}{\lambda_N}\right]_+,
\qquad
\chi^{(2)}(m)=\sum_{|x|_2\le m}G(0,x).
\]

对于这样的源对，真实二源连接路径在离开起点后的前 \(m\) 个顶点互异，并位于 \(B_2(y,m)\) 内。四个源的距离条件至多排除

\[
B_1(y,h)\cup B_1(z,h)
\cup B_1(y-d,h)\cup B_1(z-d,h)
\]

中的 \(4v_h\) 个顶点。其余至少 \((m-4v_h)_+\) 个顶点可作为 \(r\)。不需要约束路径之后的远距离绕行。

两个原 Gaussian 权重在选定区域满足

\[
w_N(r)w_N(r+d)\ge e^{-E_N},\qquad
E_N=\tfrac12(A_0+m/N)^2+
\tfrac12(A_0+(m+h+1)/N)^2.
\]

每个 \(r\) 的插入路径是长度 \(h+1\) 的确定直路。结合上述路径计数、核成本和精确有序系数，得到完整参数式

\[
\boxed{\quad
\frac{V_Nq_{N,4,>h}(u)}{u^2}
\ge\frac{V_N\widehat Q_{N,u}(\mathcal F)}{u^2}
\ge\frac{\kappa^{-(h+1)}}2
(m-4v_h)_+e^{-u^2/2-E_N}
\left[1-3e^{-A_0^2/4}
-\frac{\chi^{(2)}(m)}{\lambda_N}\right]_+.\quad}
\]

这里用的是 coefficient-wise Wick 界 \(uL_N'(u)\le u^2e^{u^2/2}\)，没有对 MGF 的点态不等式求导。

取 \(m=\lfloor(\lambda_N/108)^{1/3}\rfloor\)、\(A_0=4\)。已有 \(\lambda_N<108N^3\) 保证 \(m\le N\)，而 \(\chi^{(2)}(m)\le27m^3\) 保证方括号至少 \(1/2\)。当 \(m\ge8v_h\)、\(h+1\le N\)、\(\lambda_N\ge864\) 时，原稿给出

\[
q_{N,4,>h}(u)\ge
\frac{e^{-36-u^2/2}}{16\,108^{1/3}}
\kappa^{-(h+1)}
\frac{u^2\lambda_N^{1/3}}{V_N}.
\]

对数 \(h_N^{\mathrm{split}}\) 满足这些条件，因为其球体积为 \(O_{\beta_c}((\log\lambda_N)^3)=o(\lambda_N^{1/3})\)。所有取整和阈值均适用于全部实尺度。

## 6. 同时存在的上界限定了这次推进

事件 \(\mathcal F_N\) 指定了一个 residual occurrence 位于根的确定偏移 \(d_N=(h_N^{\mathrm{split}}+1)e_1\)。SSS 的实际 displaced-root 上界因而给出

\[
\widehat Q_{N,u}(\mathcal F_N)
\le\kappa^{h_N^{\mathrm{split}}+1}
\frac{u^2e^{u^2/2}}{2W_{2,N}}.
\]

再用

\[
\kappa^{h_N^{\mathrm{split}}+1}\le\kappa\lambda_N^{1/6},
\qquad
\lambda_N/W_{2,N}\le C_G=256/\pi^3,
\]

得到

\[
\boxed{\quad
\widehat Q_{N,u}(\mathcal F_N)
\le\frac{\kappa C_G}{2}
u^2e^{u^2/2}\lambda_N^{-5/6}\longrightarrow0.\quad}
\]

该收敛在 \(0<u\le U\) 一致，且相应 \(du/u\) 积分也趋零。这个上界只针对明确选中的 \(\mathcal F_N\)，不能扩展成整个四异源事件、更大分离事件或完整 \(q_N\) 的上界。

SSS 的更大半径 \(\lfloor\lambda_N^{1/6}\rfloor\) 提供加性分离归约；本批在较小的对数半径上直接构造下界。没有证明这些稀有事件在前者半径上仍有相同下界。

## 7. 新旧结果的关系与后续瓶颈

| 已建立内容 | 本批增加的内容 | 仍未支付 |
| --- | --- | --- |
| CPG：原响应 law 中重复根的初始路径增长 | 把二源连接直接映到四异源连接，保留所有相关函数和源系数 | 正的极限四点振幅 |
| RSC：重复源接触与全互异接触之差趋零 | 不依赖从加性误差中相减，另建稀有四异源下界 | 任意稀有接触的相对保留 |
| SSS：保支撑路径核、全记录增长距离分离 | 核的下界用途、四球剔除、三个残余位置系数 | 在宏观分离尺度上的振幅 |
| DCR：单流四点项与完整四阶亏损之间的非负 vacuum 项 | 直接给出单流收缩的一部分正质量 | 控制额外 vacuum 成本或得到固定比例 |

因此，继续增加这类局部选定事件的计数改善，不能自动消除已经证明的趋零上界。正振幅路线仍需要原完整 law 中新的宏观连接或互作用估计。并行的同源重叠研究正在检验 vacuum 增大造成的成本，属于另一组明确有限图命题，尚不作为本批证明输入。

即使将来支付一个非消失的原探针四阶亏损，原题还要求固定 \(c>0\)、\(\Delta_\sigma\in(1/2,1)\) 的纯幂归一化，全部实网格唯一场极限、全部实 Schwartz 混合矩、同一个场的完整 OS／聚类，以及离对角光滑核和全部有限像 Möbius／SCT 协变。当前均未由本批推出。

## 8. 形成、审查与来源

SSG 作者是 Lacia /root。根此前参与 CPG、SSS 的形成；这些贡献不被重算为独立审查。新的指定审查者是 /root/source_split_review，未参与 SSG 的推导。原指定审查者 /root/batch18_prepare 的两次任务因 stream 错误结束，未留下完整审票；没有采用其未保存的判断。

主稿完整保留冻结时“待审”状态，随后实际审查和作者接收在配套文件记录。主稿、审票和接收都以精确字节绑定，形成历史不被回写。SSG 使用的是已完整读过并接受的 SSS、CPG、DCR 合同及其明确的原态来源；没有把 CPG 审票中的可选 infrared 升级当成已采用前提。

本批没有运行数学程序、模拟、枚举或数值拟合。管理检查只涉及字节身份、文本控制字符、相对链接、原文件保留和远端树差异。所有其他 unit 和共享文件只读，原题与规则不变。
