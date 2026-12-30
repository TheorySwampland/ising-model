# B16 冻结后摄取：原 Gaussian 源空间观测与完整反射层级

Unit **Ising 3.3.8**，2026-10-12 UTC。
摄取人：**Lacia / /root/audit_report**。

本记录完整读取 3.3.6 B25 的 GS/RH 新稿、对应完整独审及下列形成和来源文件，
用于下一自然批选路；不形成 GS/RH 的新独审票，不回填 PT、CM、AX、SJ、ER
或任何已冻结主稿的前件。只写本 unit 本文件，没有修改其他 unit、报告或
主稿，没有发帖或提交。原固定纯幂、全实网格非高斯共形极限联合命题仍 OPEN。

**核心结论。** GS 在原临界 Ising 的完整 Gaussian 源磁场实验里，按原零场
方差给出空间揭示残余的定量上界；它支付了此前 PF8 没有支付的原源规范，
但仍需有用的移动尺度蓝簇几何或正揭示响应。RH 则把 HS 的固定谱层级实现为
真实空间协方差，并直接证明完整反射二点函数的所有整数尺度下界。其同一
辅助协方差仍有 susceptibility 峰谷，所以旧的“尚未检验完整空间不等式”
限制在 RH 中已被推进；原最近邻 Ising、温度族和更高阶结构的限制继续保留。

## 1. 固定来源、完整读取与冻结身份

所有本轮远端读取均通过 GitHub plugin 固定在
[caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c][pin]。
负责人已交接 B16 数学提交为
[ca654c912fd184e6dacb18fa0ef2a2eeaf971501][b16-commit]、实际父为该 pin。
本次不重复负责人的发布核对。来源虽已在该父提交中，实际摄取发生在
B16 数学冻结后；因此不能倒写为 PT/CM 的形成输入。

本轮完整读取以下九份远端文件。GS 按 1–183、184–366，RH 按 1–221、
222–442 连续读取；GS 独审按 1–112、113–224，RH 独审按 1–127、128–254
连续读取，均无未补回的截断。其余文件全文读取；形成 JSON 的全部顶层信息
及六份内嵌原始 freeze、review receipt、author acceptance 也全部展开读取。

| 来源 | 完整读取 bytes / LF | 本轮重算且匹配远端的 Git blob |
|---|---:|---|
| [B25 报告][report] | 11,969 / 166 | b7834d045726acc4b3c349d554d8cae7b408022c |
| [GS1–31 主稿][GS] | 23,923 / 366 | dc26c44fdff95b5c325edf3e6a3b2cbfaa74887a |
| [RH1–28 主稿][RH] | 29,208 / 442 | bf16196fb19e02fa97240cf058cc056be4ea5622 |
| [GS 完整独审][GS-review] | 27,791 / 224 | 8bcdfa867da68e2745340174b73ee2b22fa293b6 |
| [RH 完整独审][RH-review] | 27,164 / 254 | 09b256fce81f13099d8f6f6842e1c75443513bc0 |
| [B25 形成与采用][intake] | 11,232 / 64 | 118e5878abaffdb87f717965091aa57c2e682a3f |
| [完整形成记录][formation] | 35,714 / 67 | 060813e0e2e4119c5850304a3f522f17d037fb38 |
| [GS 来源账本][GS-ledger] | 12,525 / 44 | f5a18e3cdfd3e971fe15f3f28ca16ddd6e13b897 |
| [RH 来源账本][RH-ledger] | 8,620 / 63 | 101e97541b50b45529c4017b2eac2517248b935f |

九份 UTF-8 bytes 的 SHA256、LF 和普通 Git blob 均由本轮重新计算；
六份内嵌形成记录也逐项重算并匹配其保存的 bytes、LF、SHA256。
两份远端主稿就是独审与作者接收所绑定的原冻结字节：

- GS 主稿：93963c69f8b71656c94bc2c5230947496636eeea9f053ee584dddfbdb3bd98c0。
- GS 独审：24e17c316cc14b51f2b5f4cc9b5e991c9373af54ebffdff4cf291fe83078c26c。
- RH 主稿：05a19695dbb7ea67b34bd47ec0bbcbeda8bb8acb3a5d38838c467ddafa1121f9。
- RH 独审：e3e6b8c923e4b1110bb81141dd2b1dea41cfcfd4fdeb0be53c065957202cabb8。

本次没有另行取得两份 canonical source manifest 的完整文件，也没有重新
打开其十二项 GS、四项 RH 祖先正文或相关 primary 论文。完整审查、账本及
回执记载的那些读取是原作者／审查人的读取，不能变为本人的新完整祖先审计。
本 unit 的比较基线为此前已完整读过且冻结不变的
[PF8 摄取](postfreeze-concurrent-intake-batch-15.md)、
[PT](../work/prefix-variance-localization-batch-16.md)及其
[完整独审](review-prefix-variance-localization-batch-16.md)，和
[B15 AX/SJ 报告与审查](review-batch-15-report.md)。

## 2. GS 的实际实验与原方差

GS 固定原最近邻临界自由态，在每个实 \(R\ge1\) 取
\[
 g_R(x)=e^{-|x|^2/(2R^2)},\quad X_R=\sum_xg_R(x)\sigma_x,\quad
 C_R=E_0X_R^2,\quad W_R=\sum_xg_R(x),\quad q_R=C_R/W_R^2.
\]
实际磁场态为
\[
 d\mu_h=\frac{e^{hX_R}}{E_0e^{hX_R}}d\mu_0,\qquad
 h=u/\sqrt{C_R},\quad u\ge0.
\]
“Gaussian”在此指源权重形状，物理自旋仍是原 Ising。\(C_R\) 是原零场
完整源的方差，不是倾斜态方差、随机域方差或 susceptibility。
源尾没有删去，格点场 \(hg_R(x)\) 没有全空间严格正下界。[GS1–2][GS]

与本 unit 源的记号对照是精确的：在共有尺度范围令 \(N=\sqrt2R\ge4\)，
则 \(g_R(x)=e^{-|x|^2/N^2}\)、\(C_R=A_N^2\)，且
\[
 X_R/\sqrt{C_R}=X_N^{\mathrm{NI}},\qquad hX_R=uX_N^{\mathrm{NI}}.
\]
这只识别同一个原源与标量规范，不识别后面不同的概率实验。

GS 另抽两份独立实际 \(\mu_h\) 复制，定义
\[
 q_x=(\sigma_x-\sigma'_x)/2,\quad
 t_x=(\sigma_x+\sigma'_x)/2,\quad D=\{q_x\ne0\}.
\]
这里 \(\rho_h=\operatorname{Law}(D)\) **不作 root conditioning**，也没有
source-current、source-pair 或 source-completion 倾斜。加蓝币后的实际 law
仍由这两物理复制产生，币参数为 \(1-e^{-4\beta_c}\)。[GS7–10][GS]

完整条件法的支付顺序是实质内容。先在原零场用已有 typed-blue 非渗流和
完整 marked-partition 边界耦合，识别所有有限 \(q\) 单项式：保留重复标签、
缺席标签、奇数 parity 和空 parity。由单项式张成有限坐标函数，得到
\(q\mid(D,t)\) 的完整 free \(2\beta_c\) law。零场翻转第二复制，再识别
complementary sector 及其条件独立性。随后在固定 \(R,h\) 使用有界密度
\[
 \mathcal L_h=e^{h(X_R+X'_R)}/Z(h)^2=e^{2hT}/Z(h)^2,
 \qquad T=\sum_xg_R(x)t_x.
\]
它只依赖 \(t\)，故保持已识别的 \(q\) 条件法；\(t\) sector 则成为已指定
free 零场状态的可和源倾斜。没有把随机顶点域 D 说成有限，也没有假设任意
诱导域上双倍耦合 Gibbs 态唯一。[GS §2 与完整独审 §2][GS-review]

这比 DR/PF8 的齐次正场局部处理多支付了一项条件法：GS 可和源在固定尺度
是有界 transform，因而能够先由零场识别两个完整 sector，再倾斜。它没有
把 DR 齐次正场指数核搬到趋零的 Gaussian 场尾。

## 3. GS 新支付的空间残余与仍未支付的量

令 F 为 free D-sector 的完整 Gaussian 源方差，\(T_h(D)=E_h(T\mid D)\)。
两复制独立性、条件 sector 及 domain FKG 给
\[
 C_R(h)=2E_{\rho_h}F,\qquad
 -C_R'(h)=4A_R(h),\qquad
 A_R(h)=-\operatorname{Cov}_{\rho_h}(F,T_h)\ge0.
\]
F 随 D 增大，\(T_h\) 随 D 减小，所有有限 membership-pinned law 保留所需
association。全 D 的有界 martingale 完成给完整非负 Doob 等式；
揭示 \(D\cap B_L\) 后的有限贡献 \(A_{R,L}\) 满足
\(0\le A_{R,L}\le A_R\)，不是凭有限 prefix 下界推断穷尽等式。[GS15–16][GS]

其主误差保留两个明确部分。对整数 \(1\le m<L\)，令 \(a_{m,L}\) 为**原零场
普通两复制／本地蓝币 law**下从 \(B_m\) 到 \(B_L\) 内边界的 disagreement-blue
连接概率。令 \(C_{R,m}\) 为原全晶格零场中截断源的方差，不能换成孤立自由
内盒方差。定义
\[
 \Theta(a,u)=e^{-(\sqrt{\log(1/a)}-u)_+^2},\quad \Theta(0,u)=0,
 \qquad
 e_{m,L}(u)=\frac{C_R-C_{R,m}}{2C_R}
           +\frac{\sqrt3}{2}\Theta(a_{m,L},u)^{1/2}.
\]
则每个实 \(R\ge1\)、\(u\ge0\)、\(0\le v\le u\) 都有
\[
 0\le
 \frac{4[A_R(v/\sqrt{C_R})-A_{R,L}(v/\sqrt{C_R})]}{C_R^{3/2}}
 \le2\sqrt2\left(\frac{15e_{m,L}(u)}8\right)^{1/4},
 \qquad
 \frac{C_R-C_{R,m}}{2C_R}\le2\sqrt2e^{-m^2/(4R^2)}.
\]
这不是只给“某个足够大有限列表存在”；它给定了具体原 law 的几何概率和
按原方差计算的误差函数。但 \(a_{m,L}\) 的有效移动尺度估计仍未取得。
[GS3–6、17–22][GS]

三个步骤防止规范损失，均在主稿及完整独审中明确支付：

1. **真实磁场密度。** GHS 给 \(0\le(\log Z)''\le C_R\)，保留归一化
   transform 的抵消后得到
   \(\|\mathcal L_h\|_p\le e^{(p-1)u^2}\) 及
   \(P_h(E)\le\Theta(P_0(E),u)\)。两个方向的完整 pair 相对熵均至多 \(u^2\)。
   没有使用会引入 \(hW_R=u/\sqrt{q_R}\) 的密度 supremum。
2. **真正的簇质量。** 内 free／外 full FK 的已付边界耦合把加权 pair
   误差控制为 \(S_{2,m}1_E\)，而非 \(W_R^2 1_E\)；其符号和根分区在同一
   实际上方样本保留。domain law 随 h 下降，加上原零场重复标签 Wick 界，
   给 \(E_hS_{2,m}^2\le3C_R^2/4\) 和 \(E_{\rho_h}F^3\le15C_R^3/8\)。
   这不假设一般正场 Wick 或所有高阶 Ursell 的符号。
3. **残余 covariance。** 对 \(H=F-F_{m,L}\ge0\)，L1/L3 插值得
   \(\|H\|_2\le C_R(15e/8)^{1/4}\)；真正 complementary source 的方差
   至多 \(C_R/2\)。两者相乘正好给上式，没有 inverse-\(q_R\) 因子。
   源尾则由每个 torus frequency 上的完整 Poisson 比较
   \(C_{\sqrt2R}\le8C_R\) 支付，不要求有限临界 susceptibility。

在固定非零 normalized field 处，双积分及既有 FC reciprocal-response
结论给有限观测值
\[
 E_{R,L}(u)=\int_0^u(u-v)
       \frac{4A_{R,L}(v/\sqrt{C_R})}{C_R^{3/2}}\,dv,\qquad
 0\le\mathcal C_{R,L}(u)
 =\frac{3E_{R,L}(u)}{u^2[u-E_{R,L}(u)]}\le\delta_R,
\]
其中 \(\delta_R=(3C_R^2-E_0X_R^4)/(2C_R^2)\)。
从完整 FC 值到该观测值的误差至多
\[
 \frac{3\sqrt2(1+u^2/3)^2}{u}
       \left(\frac{15e_{m,L}(u)}8\right)^{1/4}.
\]
分母由实际 Lee–Yang/Jensen 下响应保护；这些有限 membership 条件均值仍在
真实无限态中计算，不能称为已经完成的、具有尺度资源界的有限数值算法。
[GS23–27 与独审 §9][GS-review]

可选 FC 网格推论也准确保留：最大 \(U_R\le\sqrt2q_R^{-1/4}\)，先取源尾
小于 \(q_R^7/2\)，再要求
\[
 a_{m_R,L_R}\le
 \exp\!\left[-\left(
 U_R+\sqrt{2\log(\sqrt3/q_R^7)}
 \right)^2\right].
\]
固定 R 的非渗流保证某个有限 \(L_R\) 能做到，未给 \(L_R/R\) 的上界。
误差 \(O(q_R)\) 与已有 MR 的 \(\delta_R/q_R\to\infty\)、FC 网格恢复组合，
使该有限观测网格**相对恢复原 \(\delta_R\)**。这与 \(\delta_R\to0\) 完全
相容，不是正 Binder floor；旧 FC exterior compression 也没有被说成由
GS 首次发现或改善。[GS28–30][GS]

固定 R 再令 \(u\downarrow0\)，回到已有
\(-\operatorname{Cov}(F,V(D^c))=\delta_RC_R^2/4\) 的 query-bridge 恒等式。
这个端点不产生新的正量。GS 当前仍需有用的蓝簇空间尾，或直接给一个合适
非零 normalized field 下的正 finite-reveal covariance。[GS31][GS]

## 4. PF8、PT、AX 的哪些边界改变了

| 比较对象 | 实际概率实验／参数 | 与 GS 的关系及未付转换 |
|---|---|---|
| 旧 PF8 | 齐次严格正磁场，condition on root disagreement，固定局部 pair/probe 的 D-membership reveal | GS 新支付原可和 Gaussian 源、无 root 的完整质量与原 C 规范；不是把 PF8 的 \(2/v\) 和正场指数核重命名。 |
| PT | 原零场有序 source-pair/history 后，另抽独立普通单复制 FK；在其 outside marginal 扫边 | 同一个 Gaussian 源可以对齐，但 GS 的磁场两复制 D-law、顶点 membership 与 PT 的实际 upper/lower FK edge law 不同；没有自动给 PT 的外部反馈正量。 |
| PT26 的 \(\delta\) | 指定尺度族上外部反馈 \(\mathcal R_N\) 的统一正下界，仍为条件 | GS 的 \(\delta_R\) 是尺度依赖 half-Binder deficit，可能趋零；相对恢复它不能直接支付 PT26 的前件，尤其完整损失还含 fragmentation。 |
| AX/SJ | 零外场、温度 \(\beta_c-h\) 的实际轴谱与冷却窗口 | GS 的 h 是固定 \(\beta_c\) 的外磁场幅度，AX 的 h 是温差；两个参数不能互换，GS 不支付 AX 的 schedule 温度导数或临界谱形状选择。 |

GS 的 pair 磁场 likelihood 熵与 AX 的 susceptibility-bias／observation-bias
谱相对熵也不同。后者的严格次临界条件及正形状指标前件没有因 GS 的
\(D(P_h\Vert P_0)\le u^2\) 而被支付或反驳。

正向可借鉴的是证明组织：GS 与 PT 都先保持实际 law，利用原簇质量条件矩，
再支付整个未揭示残余，而不对所有条件图强加原态逐态方差界。这种方法上的
共性不等于新的 law-change 恒等式；本记录没有提出 GS 到 PT 的新组合定理。
CM 也继续提醒，两端点单独均值或方差截断不足以代替同样本两簇质量。

## 5. RH：完整空间反射不等式也允许同一辅助模型的低谷

RH 固定最近邻格点 resolvent
\[
 K_m=(-\Delta+m^2)^{-1}(0,\cdot),\quad
 w_j=2^{-3^j},\quad L_j=w_j^{-4},\quad m_j=L_j^{-1},\quad
 G(x)=Z^{-1}\sum_{j\ge0}w_jK_{m_j}(x),
 \quad Z=\sum_jw_jK_{m_j}(0).
\]
所有权重、质量和 \(Z\) 一次选定；不是每个观察尺度换一个模型。
\(G(0)=1\)，\(0<Z<\infty\)。[RH1–2][RH]

它直接检验的量是完整 ordered internal-edge、closed-cube、保留 onsite 的
数值反射函数：
\[
 \mathcal F_R(G)=
 \sum_{\substack{x,y\in[-R,R]^3\cap\mathbb Z^3\\y\sim x}}
 [G(x)-G(2R-x_1,x_2,x_3)]G(2(R-y_1)e_1).
\]
两个端点都在闭盒，两个有序方向均属原定义，\(y_1=R\) 时第二因子为一。
RH 不对辅助 G 应用 DCP 的 Ising 定理，而是自己证明同一几何量
\(\inf_{R\in\mathbb N,\ R\ge1}\mathcal F_R(G)>0\)。
一个固定正 prefactor 只能并入常数，不能变成温度族或 sharp-length
量词。[RH3–4 与独审 RHR2][RH-review]

新空间工作有明确内容。相同 Poisson 生成元约定给精确
\[
 p_t(n-1)-p_t(n+1)=\frac n t p_t(n).
\]
正项 telescope 先在 integrand 中完成，才保留 \(t\in[R^2,2R^2]\)，得到
\[
 K_m(R-k,z)-K_m(R+k,z)\ge ck/R^2
\]
在整数 \(R\ge16,\ 1\le k\le R/2\)、\(mR\le1,\ |z_i|\le R/4\) 的统一
范围成立。
没有相减两个未控误差的 Green 渐近，也没有假定 off-axis 标量谱测度为正。
[RH5–8][RH]

当 \(L_j\le R<L_{j+1}\)，取实际内部边 \(x_1=R-k\)、\(y=x+e_2\)，
\(L_j/4\le k\le L_j/2\)。长质量 \(j+1\) 支付第一反射差，短质量 j
支付轴向第二因子；横向面积和厚度给
\[
 \mathcal F_R(G)\ge cZ^{-2}w_{j+1}w_jL_j=cZ^{-2}>0.
\]
所有舍弃边和质量项都已有非负号，因此这是完整原函数的下界。
有限的 \(R<16\) 用一条真内部边及严格正定性补齐，没有数值枚举。
[RH14–15][RH]

统一 occupation-time 估计把 HS 的标量 sum 接到了实际空间 susceptibility：
\[
 \chi_G(R)\asymp\sum_j w_j\min(R^2,L_j^2),
 \qquad
 \chi_G(R)\asymp w_j^{-7}+w_j^3R^2
 \quad(L_j\le R<L_{j+1}).
\]
于是同一 G 中，整数峰 \(L_j\) 与谷 \(N_j=w_j^{-5}\) 满足
\[
 \frac{\chi_G(L_j)}{L_j^{3/2}}\asymp w_j^{-1}\to\infty,\qquad
 \frac{\chi_G(N_j)}{N_j^{3/2}}\asymp w_j^{1/2}=N_j^{-1/10}\to0.
\]
对 \(\lfloor R\rfloor\) 的统一比较把 susceptibility 结论保留为全实半径
的 limsup/liminf；反射函数本身仍明确只在整数 R 定义并证明。
谷值击破所有固定 logarithmic repair。与此同时，
\(\chi_G(R)/R^{4/3}\to\infty\)、\(\chi_G(R)\le CR^{7/4}\)、
固定常数的 exponent-two sliding、\(B_G(R)/\log(2+R)\to\infty\)
都保持。[RH16–23][RH]

RH 因而真正推进了旧 HS 的限制：从标量层级到单一空间 covariance，并支付
此前未检验的完整反射不等式。HS 的权重／峰谷记账、SC 的 resolvent RP、
MMS、Gaussian/sign 生成等仍有明确归因。这里没有重新发现那些构造。
该例处于 limsup 无限的分支，没有反驳 B23 SL 在额外 finite-limsup 前提下
推出正 liminf 的条件性结论。

## 6. RH 实际构造了什么 law，又没有构造什么

对 G，正文支付严格有限集正定、正项、平移和 cubic 对称、real MMS、
coordinate site/bond covariance RP，以及列明的 Fourier 比较和 IR 上界。
随后单独构造 centered Gaussian law，并用 characters 的正核与 L2 延拓
证明有界 cylinder 函数的 law-level RP。[RH9–13、24][RH]

标准 Gaussian association 与逐点 sign 映射给真正有界 spin law，
\[
 S(x)=E[\operatorname{sign}X_0\,\operatorname{sign}X_x]
     =(2/\pi)\arcsin G(x),\qquad (2/\pi)G\le S\le G.
\]
它有 full finite-pattern support、association、coordinate law-level RP，
保留上述 real-space 峰谷和完整 reflected 下界。arcsine 差的单调比较给
\(\mathcal F_R(S)\ge(2/\pi)^2\mathcal F_R(G)\)。[RH25–27][RH]

精确 Fourier 单调性**只给 G**。对 S，\(S-(2/\pi)G=O(G^3)\in\ell^1\)
给有界谱扰动，从而证明 IR 上界；它没有将 G 的坐标／轴 Fourier
单调性自动移给 S。[RH28 与独审 RHR11][RH-review]

这两种实际辅助 law 都没有被证明是原最近邻 Ising Gibbs law，也没有
random-current switching、完整 GKS 层级、uniform conditional finite
energy 或随温度变化的 sharpness 结构。每个有限 pattern 概率为正，不等于
统一 conditional finite energy。其结论只排除从所列二点／positivity 条件
到最终 \(R^{3/2}\) susceptibility 下界的推理；不证明原晶格有这些低谷。

对 AX/SJ，RH 的 G 虽有明确正格点 resolvent 混合，仍没有构造本 unit
所用的原 Ising 冷却温度族。不能由它替换实际轴谱，也不能把它的
susceptibility 谷值直接当作实际 Gaussian 方差、AX 形状指标或其谱导数的
结论。静态正谱和完整反射条件的局限如今有更强例子；实际谱形／振幅的
稳定性仍须原模型的额外结构支付。

## 7. 审查身份、来源边界与执行

以下形成角色均属于来源 unit 3.3.6；本 unit 只作摄取。
GS 由 peer_survey_recent 与该 unit 的 root 共同发展，完整非作者票来自
peer_survey_early；后者披露其早期 FC 形成角色，不把 FC 输入冒称为自己的
新独立审查。RH 由 conformal_os_bridge 与 root 共同发展，完整非作者票
来自未形成 RH 的 peer_survey_recent。两项原票均 PASS、mandatory 0；
作者随后完整读取相应审查／回执并接受。协调者阅读及作者接收不增票。
[形成与采用][intake]

本轮检查到主稿、账本、完整审查与作者接收之间的字节和范围相合。
主稿保留形成时 candidate/pending 字样，不据此无视随后绑定同一 hash 的
完整 PASS；也不反过来仅凭 PASS 标签省略本次全文读取。

GS 的 typed-blue 非渗流、Wick pairing remainder 与其已采用 clock 输入，
query/current-FK completion、FC/MR 等仍有原来源范围；RH 的 RF/SC/HS
采用与 RM 仅去重范围也保留。DCP、Burton–Keane、Lebowitz primary 的读取
是原作者／审查人所记的范围，本次没有重新发行其 primary 票。
原 source manifest/checkpoint 虽在回执中有 hash，本人没有取回其未内嵌正文，
不能将元数据列表说成那些文件的本人全文阅读。

除第 1 节已列出的两份主稿与两份独审外，其余五份文件 SHA256 为：

- B25 报告：5dec38dc3e16a50d1c7318188903fd4ebf35e6d7ec3c90322e316e18d70cb928。
- 形成／采用：48a0c3821daa748f8b239825f35c430e3451999c51ecbab752869f4daf48c8c1。
- 完整形成 JSON：af5f891520e9e255e80f578f07ec90a9ed77ec4b96114bdfe4688856448474dd。
- GS 来源账本：21f998ad3f1695914c61aa32f51e4aa7cbba76913a12c915919e5eee242022a4。
- RH 来源账本：76182be1711ab4363be12c049c84f58fec9bf7c7200a90c039d35a154f79f197。

本次 Python 仅通过 uv run 核对 UTF-8 bytes、LF、SHA256、Git blob 和
内嵌记录身份。原工具返回文本留在 scratch 来源档；没有数学程序、模拟、
拟合、枚举或旧 checker 重跑，没有新外部定理查询。未修改任何冻结主稿、
报告或其他 unit，未提交、未发论坛。

## 8. 下一自然批可用的确切接口

GS 提供原 Gaussian 源磁场路线的具体误差入口：以真实零场蓝簇边界概率和
原 C 规范度量未揭示 covariance。若后续选此路，首先应付有用的移动尺度
几何或正 covariance，并保留其磁场 law；只对其正 Doob 项命名不会产生量。
这与 PT 下一步所需的原 history 加权两簇正量是两个明确接口。

RH 使“补上完整空间反射不等式就能排除 HS 峰谷”的选路依据失效；后续
实际 Ising susceptibility 论证须使用其未覆盖的模型结构或更强估计。
它不解决原态谱形、固定幂振幅或非高斯场的联合问题。
上述两点均是来源摄取后的选路判断，不作为已冻结 PT/CM 的新前件，
也没有在本记录另行发行新的组合定理或数学独审票。

[pin]: https://github.com/TheorySwampland/ising-model/commit/caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c
[b16-commit]: https://github.com/TheorySwampland/ising-model/commit/ca654c912fd184e6dacb18fa0ef2a2eeaf971501
[report]: https://github.com/TheorySwampland/ising-model/blob/caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/output/batch-25.md
[GS]: https://github.com/TheorySwampland/ising-model/blob/caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch25-gaussian-domain-reveal.md
[RH]: https://github.com/TheorySwampland/ising-model/blob/caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch25-spatial-reflected-hierarchy.md
[GS-review]: https://github.com/TheorySwampland/ising-model/blob/caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch25-review-gaussian-domain-reveal.md
[RH-review]: https://github.com/TheorySwampland/ising-model/blob/caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch25-review-spatial-reflected-hierarchy.md
[intake]: https://github.com/TheorySwampland/ising-model/blob/caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/input/batch25-intake.md
[formation]: https://github.com/TheorySwampland/ising-model/blob/caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/input/batch25-review-and-formation.json
[GS-ledger]: https://github.com/TheorySwampland/ising-model/blob/caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/input/batch25-gaussian-source-ledger.md
[RH-ledger]: https://github.com/TheorySwampland/ising-model/blob/caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/input/batch25-reflected-hierarchy-ledger.md
