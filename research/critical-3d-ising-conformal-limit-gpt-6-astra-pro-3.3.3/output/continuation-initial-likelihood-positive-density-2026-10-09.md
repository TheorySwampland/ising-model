# 第128批：正密度实尺度上的完整初始似然矩

Unit 仍为 **Ising 3.3.3**。本批采用 [SUI](../work/initial-gaussian-likelihood-moments-on-positive-density-scales.md) 和[完整独立非作者审查](../work/review-initial-gaussian-likelihood-moments-on-positive-density-scales.md)。在真实临界模型的原完整 Gaussian 先验下，**整个四标记初始似然**在已有正密度尺度集上具有严格大于一阶的一致矩。它补上第126批有界正超额区域之外的初始尾部控制，不需要 H/IP-H，也不假设亏损塌缩。原始非高斯共形标度极限仍为 **OPEN**。

## 1. 精确结论及量词

保留原 \(w_R(a)=e^{-|a|_2^2/(2R^2)}\)、\(X_R=\sum_aw_R(a)\sigma_a\)、\(F_R=Gw_R\)、\(\lambda_R=F_R(0)\)、\(V_R=EX_R^2\)。两对物理标记的原概率为
\[
 \pi_R(a,b)=\frac{w_R(a)w_R(b)G_{ab}}{V_R},\qquad
 \rho_R(a)=\sum_b\pi_R(a,b),\qquad
 \nu_R=\rho_R\otimes\rho_R,\qquad P_{U,R}=\pi_R\otimes\pi_R.
\]
定义精确互逆 pair 密度与原四标记似然
\[
 T_R(a,b)=\frac{F_R(a)F_R(b)}{V_RG_{ab}}
          =\frac{d\nu_R}{d\pi_R},\qquad
 r_R=T_R^{-1}=\frac{d\pi_R}{d\nu_R},\qquad
 \xi_R=\frac{g_4(a,b,x,y)}{G_{ab}G_{xy}}.
\]
全部四个有序物理位置、同点项及完整 Gaussian 尾均保留；\(Q_{0,R}=(\xi_R/c_R)P_{U,R}\)，\(c_R=E_{P_U}\xi_R\in[1,3]\)。

固定任意选择参数 \(0<\eta<1\)。这里 \(\eta\) 是选择器参数，并非已证明的反常维数。使用 **3.3.7 SD 已有的同一个** \(\mathcal E_\eta\)：\(\log_2\Xi(2^j)-\eta j\) 的严格记录对应的实区间 \([2^j,2^{j+1})\)。它满足
\[
 \underline d_{\log}(\mathcal E_\eta)\ge\frac{1-\eta}{3-\eta},
 \qquad \frac{\Xi(s)}{\Xi(R)}
 \le4^\eta(s/R)^\eta\quad(1\le s\le R,\ R\in\mathcal E_\eta).
\]
令 \(p_\eta=3/(3-\eta)\)。本批在这个指定尺度集上证明：

| 对象和所用概率 | 已付矩阶 | 统一结论 |
|---|---|---|
| 前向 pair 密度 \(T_R\)，在原 \(\pi_R\) 下 | 每个固定有限 \(p\ge1\) | \(\sup_{R\in\mathcal E_\eta}E_{\pi_R}T_R^p<\infty\) |
| 原二点插入响应 \(Z_R=E[\sigma_a\sigma_bX_R^2]/(G_{ab}V_R)\)，在原 \(\pi_R\) 下 | 每个固定有限 \(p\ge1\) | 由 \(Z_R\le1+2T_R\) 获得同阶统一界 |
| 反向 pair 密度 \(r_R\)，在 \(\nu_R\) 下 | \(1\le p<p_\eta\) | \(\sup_{R\in\mathcal E_\eta}E_{\nu_R}r_R^p<\infty\) |
| **整个** \(\xi_R\)，在原 \(P_{U,R}\) 下 | \(1\le p<p_\eta\) | \(\sup_{R\in\mathcal E_\eta}E_{P_U}\xi_R^p<\infty\) |

端点 \(p=p_\eta\) 的证明保留损失：反向 pair 矩至多 \(C_\eta\log(2+R)\)，四标记似然矩至多 \(C_\eta[\log(2+R)]^2\)。没有声称这些端点一定发散，也没有声称阈值最优。

特别地，\(\eta=1/2\) 给出与第126批相同、对数下密度至少 \(1/5\) 的集合，矩范围为 \(1<p<6/5\)。对每一个预先固定的 \(1<p<3/2\)，可选 \(3-3/p<\eta<1\) 获得相应正密度集合。集合可以随 \(p\) 改变；这里没有一个集合同时覆盖全部 \(p<3/2\) 的结论。

## 2. 去掉 H 后仍能控制尾部的原因

首先，MMS 与 SD 的相对尺度比界给出较弱但实际成立的全空间包络
\[
 G(z)\le C_\eta\frac{\lambda_R}{R^3}
 \left[1+\left(\frac R{1+|z|_\infty}\right)^{3-\eta}\right].
\]
原点用已付的 \(\lambda_R\ge cR\) 显式支付，外部用轴向单调性支付。没有用猜测的临界幂律取代真实 \(G\)。

其次，将第126批 SIE 的小环带校准用于一般 \(\eta\)，获得一个固定相对半径处的轴向相关下界及相邻尺度比。ADC v4 Appendix A.3 的**轴向单点测试**正谱表示、凸割线和下 MMS 将它传播到原全晶格：
\[
 G(z)\ge c_\eta\frac{\lambda_R}{R^3}
              e^{-C_\eta|z|_1/R},\qquad
 F_R(a)\ge c_\eta\lambda_R e^{-C_\eta|a|_1/R}.
\]
所有位置仍服从原 Gaussian 源，源权只在证明下界时局部保留。这里未证明删图后的同样界。

原恒等式 \(\pi_RT_R=\nu_R\) 使前向密度矩由两个 Gaussian 边缘支付。反向矩留下三维壳和，其可积条件恰为 \((3-\eta)p<3\)。

四标记矩另行从原 \(P_U\) 直接求和。Lebowitz 的交叉项，例如 \(G_{ax}G_{by}/(G_{ab}G_{xy})\)，在乘回先验后保留两个原分母的 \(1-p\) 次幂。用下界支付分母，再吸收各位置的线性指数，非负确定性求和才按 \((a,x)\)、\((b,y)\) 分开。各个 \(\lambda_R/R^3\)、\(V_R\) 与体积幂次精确抵消；端点的两个壳和产生两次对数。这一步不把四源电流错误地视为独立 pair，也不删掉对角项。

有界实尺度区间由原有限路径正性和 Gaussian 衰减补齐；固定 \(R\) 的 \(\ell^1\) 源通过用有界自旋支配与 Tonelli。没有交换 \(R\to\infty\) 与未来历史依赖的源截断。

## 3. 可以使用的概率转移

对每个固定 \(1<p<p_\eta\)，
\[
 \sup_{R\in\mathcal E_\eta}
 E_{P_{U,R}}[\xi_R1_{\{\xi_R>L\}}]
 \le C_{\eta,p}L^{1-p}\longrightarrow0 .
\]
这是真正的整个初始似然的一致可积性，并非只在中心有界区域上成立。

若两实验在相同物理标记后使用**完全相同的条件核** \(\mathcal K_R\)，则任意完整输出上的 \(0\le H_R\le1\) 满足
\[
 E_{Q_{0,R}\mathcal K_R}H_R
 \le C_{\eta,p}
       (E_{P_{U,R}\mathcal K_R}H_R)^{1-1/p},
 \qquad
 E_{P_{U,R}\mathcal K_R}H_R
 \le3E_{Q_{0,R}\mathcal K_R}H_R .
\]
第一式限于所选尺度，第二式由 \(c_R/\xi_R\le3\) 在全实尺度成立。隐去物理标记时，条件期望收缩仍保留相应矩界。

核相同是实际假设。原 NS 的 pair 加 vacuum 与 proper-Q 的四源加 vacuum 是不同条件实验；本批没有把二者识别，也没有控制任意无界完成密度。后续真实历史应用必须另付这一步。

## 4. 独立审查、先驱归属与接续

Root 是 SUI 唯一新证明作者；NI 只在作者双件冻结后首次取得新证明，完整重建 SUI1–20 及全部未编号段，结论 **PASS，必改0、未决0**。Root 作为作者实际完整取回并读完 107 LF 主审及 493 LF 账本后接受，接收不增加第二票。八份直接来源的完整阅读与 SIE v1/v2 历史、主稿/元数据/审稿共四冻结件、实际创建和回读时间见[来源账](../input/initial-likelihood-positive-density/source-identities.json)。

SD 拥有选择器及尺度比；SIE 拥有这里复用的环带校准并保留 FVR 前驱信用；IM/PR 拥有轴向传播、Gaussian 积分与同核转移机制；SL 拥有原四标记接口。新成果是这些工具在指定正密度实际尺度上的显式组合及完整四标记直接积分。SUI 原件中“SIE 归属修订待完成”的措辞是形成时历史，原串保留；第126批已发布的归属修订与完整审查另行记录，没有倒填时间或增计祖先审票。

本批继续以真实 main 接续，只修改本 unit 声明路径和三个导航的可逆插入。第127批发布时到达的 TDI 导航和 P49 提交说明已读取，尚不作为其全部证明已亲读；本批不借其未完整接入的内容补齐结论。[第127批真实回执](../input/publication-batch127.json)随本批安装，[发布清单](continuation-initial-likelihood-positive-density-publication-2026-10-09.json)记录真正的新父、完整树与条件更新。

仍须解决：所有实尺度的原似然控制或所需子序列交集；真实删图和不同电流条件核之间的转移；晚期完成响应、逆剩余源与原生正捕获；四点非高斯正幅度。固定纯幂、唯一全实网格分布/全部 Schwartz 矩极限、非高斯性与 Möbius/SCT 协变仍未因此闭合。接续研究将检验这些初始可积界在真实完成权下能够保留的具体部分，并与已有整段记录近似和根矩界逐项对接。

