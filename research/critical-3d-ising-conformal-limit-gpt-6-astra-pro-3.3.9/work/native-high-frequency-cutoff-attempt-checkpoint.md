# 原 native 高频截断尝试：本节点没有降低总费用

2026-10-13 UTC，Ising 3.3.9；独立形成者 /root/overlap_subdivision_review。本件接续本人 NGL 实际作者接受之后的解析工作，单独保存一个有限尝试。**0 新审票，0 新的 NE7 支付定理，0 更小的已确立总费用。** 基本频率优化重新得到旧 NSM 空间排布量级；保留真实二点函数剖面后的一个看似更细的界，也被旧 CT 输入的直接空间分割控制。本件据实保存这个计算与不能据此作出的推论，不把它改名为新的高频定理或静态费用反例。

## 1. 原记录、中心及限序没有更换

沿用原临界三维最近邻自由态，全部充分大实 R 上
\[
w_R(x)=e^{-|x|_2^2/(2R^2)},\quad F_R=G_c*w_R,\quad
\lambda_R=F_R(0),\quad V_R=w_R^{\mathsf T}G_cw_R,\quad
\mathcal B_R=\sum_z e^{-|z|_2^2/(4R^2)}G_c(z)^2,\quad
n_R=b_0\lambda_R/\mathcal B_R .
\]
Q_R 先以 w_R(a)w_R(b)G_c(a-b)/V_R 抽有序物理 marks，再抽原单条 sourced current，保留其完整 odd 根组件 S 及奇边记录 xi。N=|S|、M=|xi|，mu=1_S/N。重复 marks 仍保留物理根，singleton 和非空偶组件均按原合同处理。没有添加 vacuum、改成正支持组件、大小偏置或另选两个独立记录。

保持原事件 E=A_R={S⊂Q_{M_0R}, Σ_{x∈S}w_R(x)>n_R}，p=Q_R(E)≥eta_0>0，m=E_{Q_R}[1_E mu]/p。以下 q_1=E_{Q_R}[1_E/N] 是这个原法的实际量，不是新的采样分布。原目标及完整中心化量为
\[
\Theta_R(E)=\frac{R^3}{\lambda_R}E_{Q_R}
\left[\frac{1_E}{N^2}\sum_{\substack{x,y\in S\\|x-y|_\infty<R}}G_c(x-y)\right],
\qquad
\mathcal V_R(E)=\frac{R^3}{\lambda_R}E_{Q_R}[1_E\|\mu-m\|_{G_c}^2].
\tag{HF1}
\]
所有有序点对及 x=y 保留。旧 NGP/NGL 给 Theta=V+b-t，0≤b≤C_G、0≤t≤C_Mp；本件不重新认领该桥梁。硬截断核没有被称为 PSD。

下述谱核是原临界 G_c 的分析分解。先固定 R 及其他确定参数，使用已经闭合的完整记录自由盒 TV 极限；只在这个原无限记录法上作空间／谱估计，最后才变 R。临界谱量没有被移植成有限自由盒的 Fourier 对角化，也没有以某个亚临界法替换最终期望。

## 2. 检查过的谱截断计算

这里使用的标准红外输入是临界正谱测度 nu 对归一化 Haar 测度 dk/(2pi)^3 的支配
\[
\nu(dk)\le C|k|_2^{-2}\frac{dk}{(2\pi)^3}.
\tag{HF2 — 旧经典输入的用途}
\]
这不是本节点新证明的红外定理。新读 peer OC 主稿 1–220 LF 时，直接看到 OC19 的严格亚临界 Fourier 界及其适用域；NMT 的既有临界左连续合同已在本阶段回读。由这些旧输入，可核对所需临界通过：固定 beta≥beta_c/2，亚临界正谱密度受同一个可积 C|k|^{-2} 支配；有限 Fourier 系数 G_beta(x) 随 beta↑beta_c 收敛到原 G_c(x)，正谱测度弱收敛；对非负连续测试函数取极限仍保留这个支配，故得到 HF2。没有另加原点原子，也不把点态 Fourier 级数绝对收敛当作前提。本阶段没有新全文读红外定理的原始论文证明；peer OC 不同的 susceptibility-endpoint/two-current 法不是本件可移用的 native 结论。

取任意确定的实 s≥2，定义与物理源无关的分析用 Gaussian
\[
g_s(x)=\frac{e^{-|x|_2^2/(2s^2)}}{W_s},\quad
\mathsf L_s=g_s*G_c,\quad \mathsf H_s=G_c-\mathsf L_s,\quad
W_s=\sum_xe^{-|x|_2^2/(2s^2)},\quad\lambda_s=(G_c*w_s)(0).
\tag{HF3}
\]
这些正谱核及 0<hat g_s≤1 都是 NGL 的旧确定性构造，尺度 s 不改变 Q_R 或 E。旧源势界使 0≤L_s(x)≤lambda_s/W_s。另一方面，偶性及 1-cos t≤t^2/2 给
\[
0\le1-\widehat g_s(k)\le
\frac{|k|_2^2}{2}\sum_zg_s(z)|z|_2^2
\le Cs^2|k|_2^2.
\tag{HF4}
\]
最后一步只用 Gaussian 壳求和的分子 O(s^5) 与 W_s≥cs^3，均对实 s≥2 一致；同时 1-hat g_s≤1。HF2、Parseval 因此给任意实 l^1∩l^2 电荷 v
\[
0\le\|v\|_{\mathsf H_s}^2
\le Cs^2\int|\widehat v(k)|^2\frac{dk}{(2\pi)^3}
=Cs^2\|v\|_2^2 .
\tag{HF5}
\]
零频的可去界以测度意义解释，不在 k=0 除以零。m 是概率电荷，属于 l^1∩l^2，故可取 v=mu-m。原法的均值—方差恒等式给
\[
E[1_E\|\mu-m\|_2^2]=q_1-p\|m\|_2^2\le q_1,
\]
\[
\mathcal V_R(E)\le\frac{R^3}{\lambda_R}
\left(\frac{p\lambda_s}{W_s}+Cs^2q_1\right).
\tag{HF6}
\]
低谱部分只复用 NGL；高谱部分只使用 1/N 的 l^2 总质量及粗红外谱帽，没有使用 native shape 的额外随机几何。随机 N^{-2} 在 HF1 中未改；HF6 的 q_1 是计算同一记录的平方后才出现的精确 l^2 对角质量。

## 3. 为什么这次优化不是新的支付

若仅代入旧 lambda_s≤Cs^2、W_s≥cs^3，HF6 右侧成为
\[
C\frac{R^3}{\lambda_R}(p/s+s^2q_1).
\tag{HF7}
\]
q_1>0，且 q_1≤p。取 s=max{2,(p/q_1)^{1/3}}，两分支都给常数倍
\[
\frac{R^3}{\lambda_R}p^{2/3}q_1^{1/3}.
\tag{HF8}
\]
E 上 N>n_R，所以 q_1≤p/n_R。这只回到 C p R^3/(lambda_R n_R^{1/3}) 的旧空间排布尺度。更精确地，NSM 的逐样本原完整核排布已给
\[
\mathcal V_R(E)\le\frac{CR^3}{\lambda_R}E[1_E N^{-1/3}]
\le\frac{CR^3}{\lambda_R}p^{2/3}q_1^{1/3}.
\tag{HF9}
\]
第一步先减掉非负的中心能量；NSM 的排布本来适用于完整 G_c 和任意有限 S。第二步是原事件上的 Jensen，方向如写。因而固定频率截断的基本优化甚至没有超过这个已有随机负矩版本。不能用“高频”一词把 HF8 记成新费用。

保留 HF6 中的实际 lambda_s 也不足以据此申报新随机估计。直接用旧 CT2–3，把每个样本的完整点对分成 |x-y|_infty≤s 与 >s。近项按每个 x 求和至多 chi_s≤C lambda_s；远项有 G_c(x-y)≤C lambda_s/s^3。因此旧输入已经逐样本给
\[
\|\mu\|_{G_c}^2\le C\lambda_s(N^{-1}+s^{-3}),\qquad
E[1_E\|\mu\|_{G_c}^2]\le C\lambda_s(q_1+ps^{-3}).
\tag{HF10}
\]
CT 原断言要求充分大 s；有限 s∈[2,s_0] 由 G_c≤1、lambda_s≥1 吸收入模型常数。因为 lambda_s≤Cs^2，HF10 的已知空间分割费用至多 HF6 的粗谱费用的固定倍。若改为每样本 s=max{2,N^{1/3}}，还只是旧排布保留真实二点函数剖面的形式 C lambda_s/N。本节点没有证明这个剖面在实际模型下比 NOM 已保留的最优总费用小一个趋零因子；也没有假定 lambda_s/s^2→0、临界纯幂或严格正的 eta 指数。

NOM 的原总均值界保持原样，尤其其 B_R、1+log B_R 及其他旧最小费用都没有因本计算而消失。原标记距离 N≥1+|a-b|_infty、NSM13–18 的原小质量尾和负矩也已经存在，不能再作为本节点的新 source-uniform 支付。

## 4. 原 RN 与 near-window 仍完整保留

即使继续把 HF5 用到热积分，也必须先保留 NKA 的整个原记录密度。对固定 u>0，
\[
\tanh\beta(u)=e^{-u}\tanh\beta_c,\quad
\frac{dQ_R}{dQ_{R,u}}=\frac{V_{R,u}}{V_R}e^{uM}\kappa_u(S),
\quad\kappa_u(S)=d_{\beta_c}(S)/d_{\beta(u)}(S)>0 .
\tag{HF11}
\]
Q_{R,u} 使用同一完整 w_R，但其 marks 边际是自己的 G_u、V_{R,u}；kernel、m、E 和 n_R 均仍为原临界定义。对 K=L_s 或 H_s，记 Z_K=||1_S-Nm||_K^2≥0，则精确旧 RN 与 N^{-2}=9∫_0^infinity u e^{-3uN}du 给
\[
\frac{R^3}{\lambda_R}E_{Q_R}[1_E Z_K/N^2]
=\frac{9R^3}{\lambda_RV_R}\int_0^\infty
uV_{R,u}E_{Q_{R,u}}
[1_EZ_K e^{-u(3N-M)}\kappa_u(S)]\,du.
\tag{HF12}
\]
这是 NKA/NGL 的旧方式在固定分析尺度 s 上的使用，未列为新增。核满足 0≼K≼G_c；0≤Z_K≤4N^2，使固定 R 的原量有限。非负 Tonelli 以及固定 R,u 的完整记录通过承载该式。不能只把辅助法中的 1/N 或谱帽拿出来，而删除 V_{R,u}、kappa、事件或 critical center。旧 far-u 尾支付保持，near-window 的联合平均没有新增上界。

## 5. 本次实际阅读、形成和下一步边界

本阶段新实际阅读范围：NOM 1–286/390 LF；NSM 1–282/398 LF；NMT 65–330/596 LF（含重叠回读 190–310）；NGL 1–206/291 LF；NKA-v2 50–194/340 LF；CT 1–105/243 LF；peer OC 1–220/477 LF；旧 local-chain checkpoint 1–75/157 LF。末两份及 CT 的审票／实际接收没有在本阶段新全文读取。已有作者／审者历史不扩写成这一次的全文阅读。本段对若干旧文件的关键词结果有截断，只记导航，未据此作全库无重复断言。

我本段没有读任何其他人的形成中候选，没有向未来审者发送本节公式或求修补；parent 只收到范围状态，未提供本候选公式。NGL 实际接收先闭合，才开始本次后继；本件不得倒填其来源。ROT 已交最终票并收到作者接收的元身份，本阶段未新全文读该接收正文，不把摘要记作本人回读。全程仅解析，工具只读文本和作身份管理，没有数学程序、枚举、模拟或 CAS。

结论是一个准确的 0 增量节点：单独加强确定性频率截断／调节平滑尺度，尚未给原同记录几何的新联合信息。下一条路线必须真正约束原 normalized occupation 与其高频／局部成团的共同分布；仅有 l^2 总质量、源距离下尾、一次平移平均或全局改耦合 RN 都不能在本记录中算作该控制。这里没有把这句话包装成一个新的等价充分条件或反例定理。

原中心化高频一致界、NE7 原总均值、正第四振幅，以及原临界固定纯幂、全部实网格／实 Schwartz 矩、非 Gaussian、OS/cluster 和完整 Möbius/SCT 目标全部保持 OPEN。主稿与来源冻结之后仍为未闭合研究记录，0 完整独审票；任何未来正式审查另行指定。
