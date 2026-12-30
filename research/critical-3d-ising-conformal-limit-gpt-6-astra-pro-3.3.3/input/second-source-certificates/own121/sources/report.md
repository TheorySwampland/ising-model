# 第121批：缺陷下的真实微观记录与应力边界

Unit：**Ising 3.3.3**。日期：2026-10-09。原始固定三维临界自由最近邻 Ising 的非高斯共形标度极限问题仍为 **OPEN**。

本批接入一组完成非作者全文审查的研究结果 [MDS](../../../../work/microscopic-record-defects-and-stress-boundary.md) 及其 [完整审查](../../../../work/review-microscopic-record-defects-and-stress-boundary.md)。NI 独立撰写新证明，root 只提供研究方向与范围要求，并在真实冻结后完成审查；必改项为零。主稿及来源账本共624 LF，审查84 LF及其来源账本165 LF均完整读取。旧 DS、WM、BW、CF、AS 的成果保留原有署名与适用条件，不增加祖先审查票。

## 1. 已推进的正面估计

对原自由律与确定性向下耦合修改 K<=beta 的自由律，记
\[
 \mathcal D(p,q)=\sum_{u,v}p_uq_v[G_\beta(u,v)-G_K(u,v)].
\]
固定一个场向量 Y、非负包络 w、有限真实自旋集合 S 与 theta>0。MDS 保留已有 DS 的 Hilbert FK 着色构造，应用到场与微观坐标的直和，得到具有正确完整自旋边缘的联合耦合：
\[
 E\|Y^\beta-Y^K\|^2+
 \theta^2 E\sum_{z\in S}(\sigma_z^\beta-\sigma_z^K)^2
 \le \mathcal D(w,w)+2\theta\mathcal D(w,1_S)+
       \theta^2\mathcal D(1_S,1_S).                         \tag{121.1}
\]
这里没有把协方差的逐项差误认为半正定矩阵。交叉代价必须保留。

设 d_e=beta-K_e，h_S(u)=sum_(z in S)G(u,z)。在原来的同一组网格、同一个 M0 二阶矩前提下，场包络的附件满足 L_a=M a³/|b_a| times W(envelope)，于是联合误差受
\[
 Q_{a,S,\theta}=2\sum_{e=\{u,v\}}d_e
                 [L_a+\theta h_S(u)][L_a+\theta h_S(v)]     \tag{121.2}
\]
控制。所有极限首先在固定 a、有限缺陷、有限记录下取真实自由外体积极限，再移除固定 a 的可和源尾部。它没有改用后验选出的图条件律，也没有选择新的标度子列。

对有界微观记录 O 及固定次数的真实场乘积 F_a，原 Ising 配对矩估计、望远镜分解与 Cauchy–Schwarz 给出
\[
 |\mu_K(OF_a)-\mu(OF_a)|
 \le C\bigl(\|O\|_\infty+\operatorname{osc}(O)/(2\theta)\bigr)
          \sqrt{Q_{a,S,\theta}}.                           \tag{121.3}
\]
O 可以是原 plaquette 的 D_x、star 的 D_ij 或独立伴随 R_ij。实际 beta/2 系数、对角符号、重复物理自旋、CF 的归一化因子及二维混合矩阵均保留。

## 2. 空间分离改善了有限记录估计

若缺陷全部端点离 S 至少 ell，|S|<=k，则
\[
 Q_{a,S,1}\le2D_a[L_a+k\,g(\ell)]^2,\qquad
 g(\ell)=\sup_{\|x\|_\infty\ge\ell}G(x),\quad D_a=\sum_e d_e.
\]
使用原模型的经典点态红外界 G(x)<=C/|x|，并明确额外假设目标纯幂 b_a=c a^(3-Delta)，在 ell>=r_0/a 时有
\[
 |\mu_K(OF_a)-\mu(OF_a)|
 \le C\sqrt{D_a}\,(a^\Delta+a/r_0).                         \tag{121.4}
\]
所以曲线量级 D_a=O(a^-1)、1/2<Delta<1 时，固定且保持物理距离的微观记录与场乘积稳定。M0 与纯幂仍是条件，不是本批的结论。红外界的固定版本与实际阅读范围见 [审查来源账本](../../../peer-audits/microscopic-defect-records-2026-10-09/review-source-and-freeze.json)。

## 3. 两类不能省略的原模型代价

第一，删去一条原立方晶格边 uv，取 Y=sigma_u、S={v}。两个单自旋方差始终为1，因此式121.1的两个纯项都为零；但交叉项严格为正：
\[
 \mathcal D(1_u,1_v)=\int_0^\beta
              \operatorname{Var}_{K+t1_{uv}}(\sigma_u\sigma_v)\,dt
 \ge4\beta\epsilon_\beta(1-\epsilon_\beta)>0,\quad
 \epsilon_\beta=(1+e^{12\beta})^{-1}.
\]
这直接说明单独的场或单自旋边缘稳定，不能代替联合记录控制。

第二，非零真实局部 shear 或 tracefree diagonal 应力倾斜，不能表示成所有 K<=beta 的归一化自由律的正概率混合。原来的两个对称二点乘积 A、B 在倾斜 exp(theta(A-B)) 下，必有其中一个相关超过其原值；向下自由律及其正混合的两点相关都不超过原值。这只排除这一明确的比较类别；AS 已有的向上耦合及带配分函数偏置的混合不在排除范围内。

同一 plaquette 还提供了更直接的记录检验。利用 CF 的精确恢复恒等式，MDS 进一步估计
\[
 \mu D_x^2=Z_\square^{-1}\nu_0D_x^2,\qquad
 Z_\square\ge\cosh^4\beta>1.
\]
因此任意两律耦合的 D_x 的 L2 误差都有固定正下界。即使只把删边记录乘以 Z_square^-1，也不能使这个耦合误差消失。这与 CF 的有符号插入恒等式完全相容；它不构成原始共形目标的反例。

## 4. 原问题的缺口仍在实际有符号应力求和

上述有限记录界保留了整个原始 raw tensor 的尺度。对固定物理支撑上的实际系数，
\[
 |\mu_K((\sum_xc_xO_x)F_a)-\mu((\sum_xc_xO_x)F_a)|
 \le C\sum_x|c_x|\sqrt{Q_{a,S_x,1}}.
\]
一般 sum|c_x|=O(a^-3)，没有人为添入 a³。即使所有记录都满足同样的分离条件，式121.4的绝对求和界也变成 O(a^-3 sqrt(D_a)(a^Delta+a/r_0))，不足以支付 Ward／SCT 所需的极限。这是该上界不足，不是实际响应的非零下界。仍需控制原来的近对角连通四点应力插入及其有符号角向抵消、共同归一化和源尾部。

非高斯方向的实际原 NS 通道、正振幅与所有实网格的固定幂收敛也没有由 MDS 得到。已有临界电流核与 IIC 外部条件律继续按其原来源使用；本批没有把它们改写成已选自旋的条件律。

## 5. 保存与接续

原始冻结两件、完整审查两件均原样保存于 input/peer-audits/microscopic-defect-records-2026-10-09/。work 主稿仅在原冻结正文前增加明确的审查通过记录，映射与可逆性在 [本批身份账本](../../../microscopic-record-defects/source-identities.json) 中给出；work 审查与原审查字节完全相同。本批安装 [第120批实际发布回执](../../../publication-batch120.json)，只插入本 unit 的三个索引。实际新 tree 必须保留所有未声明的同 unit 与其他 unit 叶子，再以非强制 expected-parent CAS 提交；未来发布事件不在本报告中预先声称完成。
