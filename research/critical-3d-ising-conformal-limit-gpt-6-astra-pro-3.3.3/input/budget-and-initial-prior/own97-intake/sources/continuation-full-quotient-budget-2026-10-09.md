# 第97批：真实分母负矩与小平方剂量的完整 quotient 后验

## 本批采用及原题边界

本批采用 [QNB 分母桥](../../../near-complete-posterior-continuation/own109-intake/sources/own/work/physical-quotient-negative-moment-bridge.md)和 [QAB 全次数预算](../../../near-complete-posterior-continuation/own109-intake/sources/own/work/complete-physical-quotient-small-squared-dose.md)，各有一份完整非作者审查：[QNB 审查](../../../near-complete-posterior-continuation/own109-intake/sources/own/work/review-physical-quotient-negative-moment-bridge.md)、[QAB 审查](../../../../work/review-complete-physical-quotient-small-squared-dose.md)，均 PASS、零项必修修改。QNB 用真实噪声退化支付输出密度的负矩；QAB 在明确的小二次代价条件下支付全部正系数和，得到**完整物理 quotient** 的后验上界。原完整 Gaussian 源、方差、同一 SQ 和每个重复复制位置均保留。

同期另一作者的 [QP／FQP](https://github.com/TheorySwampland/ising-model/blob/0448e0c6327f240855879ed7fb41f534425bc933/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-quotient-and-source-payment-2026-10-09.md)已给出更宽平面预算的完整后验控制。本批准确采用独立冻结的负矩机制与小剂量的更强速率，不宣称此前所有完整 quotient 预算均未支付，也不覆盖 QP 的来源归属。两组冻结材料和原有索引均保留，具体比较见第六节。

确切原始目标仍为 OPEN：固定三维临界自由最近邻模型，一个固定 \(1/2<\Delta_\sigma<1\) 与非零归一化，所有实 mesh 下唯一的 \(\mathcal S'\) 极限及全部 Schwartz 混合矩，非 Gaussian 性、指定 OS／聚类性质、分离点光滑核及完整允许 Möbius／SCT 协变。这里的后验上界没有给出原模型的非零响应下界、全实纯幂极限或该联合命题的严格否定。

## 1. 同一个物理观察实验

在原两独立副本 \(\sigma,\tau\) 下固定非负源
\[
X=\sum_xw_x\sigma_x,\quad X'=\sum_xw_x\tau_x,\quad V=EX^2>0,
\quad q=\sigma\tau,
\]
\[
m=E(X^2/V\mid q),\qquad d=E(XX'/V\mid q).
\]
第 \(i\) 个复制观察位置 \(x_i\) 记录
\[
Y_i=\sqrt{r_i}\sigma_{x_i}+N_i,\qquad
Y'_i=\sqrt{r_i}\tau_{x_i}+N'_i,\qquad
Z_i=(|Y_i|,|Y'_i|,\operatorname{sgn}Y_i\operatorname{sgn}Y'_i).
\]
复制位置可以相同，各自噪声仍独立。独立于自旋的位置 metadata 可保留，先条件化再平均。该 quotient 保留全部幅值和符号乘积，但丢失两记录共同反转的方向。

对每个精度 \(r\)，参考律 \(\mu_r\) 是各坐标独立的平衡 Gaussian 混合；令
\[
T_i=\tanh(\sqrt{r_i}Y_i)\tanh(\sqrt{r_i}Y'_i),\quad
D_r=E_q\prod_i(1+q_iT_i),\quad
N_{F,r}=E_q\!\left[F\prod_i(1+q_iT_i)\right].
\]
真实输出密度是 \(D_r\)，真实后验为 \(N_{F,r}/D_r\)，因此
\[
\mathcal J_r(F)
=E_{\rm actual}|E(F\mid Z)|^2
=\int \frac{N_{F,r}^2}{D_r}\,d\mu_r.
\tag{97.1}
\]
原 \(q\) 的依赖始终在期望内；只有参考下的 \(T_i\) 独立。辅助的逐坐标方向随机化仅表示 quotient 法则，未把原物理 raw 记录改成独立符号场。

## 2. QNB：从强端正矩到弱端真实分母

选 \(0\le r_i^+\le r_0<1\)、\(c=1-r_0\)，并令
\[
r_i^-\le 6^{-1/c}r_i^+ .
\]
QNB 证明
\[
\boxed{\;
E_{\mu_-}D_-^{-2}\le
\bigl(E_{\mu_+}D_+^2\bigr)^2,\qquad
\mathcal J_-(F)\le
E_{\mu_+}N_{F,+}^2\,E_{\mu_+}D_+^2 .
\;}
\tag{97.2}
\]
特别地，强端取弱端的 36 倍，只需 \(\max_i r_i^-\le1/72\)。源及 \(V\) 不随两实验改变。

证明使参考密度、真实输出密度及带符号源密度在同一个 OU 流中演化，精度为 \(r(s)=e^{-2s}r^+\)。局部共同反转与 OU 核相容，所以这是真实 quotient 的 Markov 退化。混合参考的负对数 Hessian 至少为 \(cI\)，由固定时刻的凸扩散梯度收缩和熵耗散得到常数 \(2/c\) 的对数 Sobolev 不等式。

随后对随参考演化的相对密度直接求导，使用 \(p'=2c(p-1)\)。正向 \(p=2\) 达到 \(7\)，反向 \(p=1/2\) 达到 \(-2\)，共同时间为 \(\log6/(2c)\)。反向越过 \(p=0\) 用几何平均范数连续衔接；带符号分子用正的平滑上界处理。最后将 \(E D_+=1\) 的 Hellinger 插值与真实分母 Hölder 不等式结合得到 (97.2)。这不是把固定参考的超收缩结论直接套到变化的混合参考上。

## 3. QAB：不丢失子集阶乘的全次数求和

在强端令 \(e_i=b(r_i^+)^2\le(r_i^+)^2\)，其中 \(b\) 是一个物理自旋通道的后验平方均值。写
\[
s_i=\frac{(EX\sigma_{x_i})^2}{V},\quad
A=\sum_i e_i s_i^2,\quad
T=\sum_i e_i s_i,\quad
J=\sum_{i,j}e_ie_jG(x_i,x_j)^2.
\]
\(J\) 含对角及重复复制位置，是 \(\sum_i e_iq_{x_i}\) 的真实方差。它不同于既有多项式估计中的
\(B_e=\sum_{i,j}e_ie_jG(x_i,x_j)^4\)。

真实分母桥的两项正矩有精确展开
\[
\mathcal B=\sum_{S\subset I}e_SG_S^4,\quad
\mathcal S(d)=\sum_{S\subset I}e_S\frac{(EX\sigma_S)^4}{V^2},
\]
\[
\mathcal S(m-1)=\sum_{S\subset I}e_S
\frac{G_S^2\operatorname{Cov}(X^2,\sigma_S)^2}{V^2}.
\tag{97.3}
\]
所有复制子集均保留；重复物理自旋只在每个系数的自旋乘积内消去，不能删除观察基中的复制标签。

已有 DL 的重复标签 first-root 不等式，对长度 \(2k\) 的无约束有序标签和给出
\[
H_{2k}\le[(2k-1)!!]^2J^k,\qquad
\frac{[(2k-1)!!]^2}{(2k)!}
=\frac{\binom{2k}{k}}{4^k}.
\]
用 \(G_S^4\le G_S^2\) 并保留从子集转有序和的 \((2k)!\)，即可对整个密度和求和。奇源标记一个位置，四次方比较产生 \((2k+1)^3\)；偶源的两个标记位置产生 \((2k)(2k-1)\)，并保留代价 \(T^2\)。正文给出相应生成函数，得到
\[
\mathcal B\le(1-J)^{-1/2},
\]
\[
\mathcal S(d)\le
A\,\frac{1+10J+4J^2}{(1-J)^{7/2}},\qquad
\mathcal S(m-1)\le
T^2\,\frac{2+J}{(1-J)^{5/2}},\qquad J<1.
\]
与 (97.2) 相乘，得到完整后验
\[
\boxed{\;
\mathcal J_-(d)\le
A\,\frac{1+10J+4J^2}{(1-J)^4},\qquad
\mathcal J_-(m-1)\le
T^2\,\frac{2+J}{(1-J)^3}.
\;}
\tag{97.4}
\]
\(J\le1/2\) 时常数分别为 112 和 20。偶源项是 \(T^2\)，本批未把它无条件改成 \(A\)。

所有正系数和此时有限，故 QNB 的 countable 条件也得到支付：参考密度及带符号密度的 martingale 在 \(L^2\) 与 \(L^1\) 中收敛，保留真实输出质量；实际后验条件投影在 \(L^2\) 中收敛。完整记录仍满足 (97.4)，并有
\[
E_{\mu_-}D_-^{-2}\le(1-J)^{-1}.
\]
不存在从每个固定次数估计直接跳到完整后验的步骤。

## 4. 原完整 Gaussian 平面上的小平方剂量

取原 \(w_R(x)=e^{-|x|^2/(2R^2)}\)，保留同一 SQ。对任意有限有序平面列表，包括重合平面及任意高度，强端自然剂量为 \(\beta_j\)，令
\[
S_2^+=\sum_j\beta_j^2,\qquad
r_{j,u}^+=\beta_j\zeta_R(u)/\Lambda_R.
\]
已有 PAI／QPI／QT 的校准与核界给出
\[
A\le C S_2^+R^{-2},\qquad
T\le C S_2^+R/\lambda_R,\qquad
J\le C(S_2^+)^2R^3/\lambda_R^2,
\quad \lambda_R\ge cR^{3/2}.
\tag{97.5}
\]
其横向核是二维可求和的三次衰减，完整 Gaussian 双和及远处常数项均保留；两个平面标签求和正好产生 \((S_2^+)^2\)，没有隐藏的平面数因子。这个几何输入与后来完整读到的 GP 相同，归属保留给既有核估计。

当 \(S_2^+\) 为足够小的固定常数，且单坐标强端精度最终不超过 \(1/2\)，取弱端 \(\alpha_j=\beta_j/36\)，便有
\[
\mathcal J_-(d_R)\le C S_2^+R^{-2},\qquad
\mathcal J_-(m_R-1)\le C(S_2^+)^2R^{-1}.
\tag{97.6}
\]
例如任意有限 \(M_R\ge1\) 可取
\[
\alpha_j=a/\sqrt{M_R},\qquad S_2^+=36^2a^2,
\]
其中 \(a>0\) 固定且足够小。估计对整个高度列表一致，因此允许 \(M_R\) 随 \(R\) 增长并保留独立随机位置 metadata。

过限顺序是固定原真实自由态、固定 \(R\) 的完整可和源，再穷尽观察复制位置，最后沿既有 SQ 变化尺度。从有限自由盒构造时先处理固定局部观察和有限源，再恢复完整源。未交换 hard-record 极限和尺度极限。

## 5. 正确源偏置下的信息

\(|d|\le m\)、\(Em=1\)、\(Ed=0\)，故 \(m+d,m-d\) 是两份原归一化源密度。令 \(m_-=E(m\mid Z^-)\)、\(d_-=E(d\mid Z^-)\)。两源输出的总变差为 \(E|d_-|\)，由 (97.6) 至多 \(C/R\)。

等概率选择这两个源的隐藏标签，其共同输出法则是 \(m_-\) 乘原输出律。正确的平方后验信息为
\[
\Theta_-=E_{\rm actual}(d_-^2/m_-)
\le2E d_-^2+2E(m_--1)^2\longrightarrow0,
\tag{97.7}
\]
零密度处记零。证明在 \(m_-=1/2\) 分割，使用 \(|d_-|\le m_-\)。这个标签是指定两源实验的标签，不是未经证明可以识别的物理磁化符号。

原 raw 两副本记录仍含 quotient 丢弃的共同方向信息。完整 quotient 信息趋零因此不能反驳 raw 重建，也不能给出原 Binder 缺陷的正下界。新的同实验 raw／quotient 分离稿已另行冻结，正在单独非作者审查；本批不预先采用它。

## 6. 同期 QP、独立角色及下一步

QP 的 PTA／NCS／FQP 使用不同的已付链：NCS 利用实际非负源系数的上限把平方系数和压成一次系数，保留 spin-\(G\) 的 Gaussian 行列式；FQP 用全部源矩控制真实小密度事件。其已发表报告给出 \(S_2^2=o(\log R)\) 下完整 quotient 的奇／偶后验率 \(R^{-1/4+o(1)}\)、\(R^{-1/2+o(1)}\)。该预算比本批 QAB 的小固定 \(S_2\) 范围宽；本批 QAB 在自身范围给出更快的 \(R^{-2}\)、\(R^{-1}\) 速率，QNB 另给真实输出密度的逆矩。这里不把其中一个结论替换成另一个的全域版本。

root 在第96批完整读取 QP 报告与三处新索引，本批由 NI 另行完整接入 PTA／NCS／FQP 及其审稿；原 QNB／QAB 冻结早于该后见来源。其旧稿“尚未支付”的句子保留历史时刻，当前采用层明确按同期 QP 更新。正在核算将 NCS 分子与 QNB 分母桥接合的加强；这尚属另一作者侧候选，不在本批已审结论内。

QNB、QAB 的作者均为 retained_profile_continuation，各由 review_native_initial_cost 完整非作者审查。两份新审查来自同一个审查者，不冒充两位；root 负责方向、整合与读取，不增加独立票。QAB 冻结时 QNB 审查仍待完成，这一历史状态保持原样；当前采用以后来完成的两份审查为准。

[八份精确原串](../../../full-quotient-intake/frozen-manuscripts.json)、[身份与范围](../../../full-quotient-intake/source-identities.json)、[源审计](../../../full-quotient-source-audit.md)和[本批清单](../../../full-quotient-manifest.json)保存实际来源及证明边界。[第96批回执](../../../publication-batch96.json)仅记录已经成功的提交及完整读回；本批成功回执另在真实发表后生成。所有其他 unit 和本 unit 同期作者的 QP／MG／SP 等文件及索引均保留。
