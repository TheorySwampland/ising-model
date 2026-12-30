# 第二十七批：完整移动源后验张量与相对初始预算的显式观测窗口

2026-10-09 UTC。Unit **Ising 3.3.5**。接续已实际发表并完成13份变更文件精确回读的第26批ba331f4cfc94aa2237281fbc65d2e5bcce6d911d；其实际父提交为c7096116896b587e2d19d4882a231cc704618627。source完整保留真实收据，区分早先tree-only候选、一次返回GitHub服务错误且未进入main的commit候选与最终成功提交。

原目标仍是 input/problem.md 的三维临界 Ising 非高斯共形全标度极限，**尚未解决**。本批回到原无限格点、原 Gaussian 空间源和原观测速率，完成固定尺度下完整移动源张量的构造，并把相对预算缺口压缩到一个明确的有限观测 cube 族。有限窗口中的自旋先验和源仍是完整原模型。

[完整主稿 CM](../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/complete-moving-posterior-budget.md) / [完整独审](../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-complete-moving-posterior-budget.md)。CM不使用第26批星图预算作为前提；有限图闭合与原格点的观测补全是不同的研究步骤。

## 1. 本批证明与仍未证明的量

第25批PM给出了原模型的累计移动源接口
\[
 \frac{N_R(T)}{T^3V_R}
 \le \frac{e^{T^2/2}}{(1-T)^2}
       \liminf_n\overline{\mathcal Q}_{4,R}(T;I_n).
\]
其中有效源依赖终点 \(T\) 和窗口 \(I_n\)。此前这个下极限尚未在本unit中被识别为唯一的完整移动源预算。

CM现在证明：对每个实 \(R\ge1\)，这个窗口预算沿任意确定性穷尽实际收敛到同一个值
\[
 \overline{\mathcal Q}^{\rm all}_{4,R}(T),
\]
并给出在 \(0<T\le1\) 上一致的定量误差。对任意固定 \(0<\eta\le1\)，可以显式选取边长数量级 \(R\sqrt{\log(2+R)}\) 的观测 cube，使预算平方根的误差不超过 \(\eta\sqrt{J_3(R)}\)。

这已经证明完整对象存在和相对近似。尚未证明的是它的大小满足
\[
 \overline{\mathcal Q}^{\rm all}_{4,R}(T)
 \le C_\tau J_3(R)
 \quad(R\ge1,\ 0<T\le\tau<1).
 \tag{B27.1}
\]
近似一个量不等于给这个量证明上界。

## 2. 原源、完整线性预测器与精确移动源

固定任意实 \(R\ge1\)，省略下标R，保持
\[
 w_x=e^{-|x|^2/(2R^2)},\qquad
 X=\sum_xw_x\sigma_x,\qquad
 W=\sum_xw_x<\infty,
\]
\[
 \lambda=\sum_xw_xG(0,x),\qquad
 q_x=w_x/\lambda,\qquad
 Q=\sum_xq_x=W/\lambda,\qquad
 V=E_0X^2 .
\]
原有FD／PM接口给 \(F_x=E_0[X\sigma_x]\le\lambda\)、
\(q_xF_x\le w_x\) 和 \(\rho=\|A\|_{\rm op}\le1\)。
另外 \(1\le\lambda\le W\)、\(1\le Q<\infty\)。

令 \(s_x=\sqrt{q_x}\sigma_x\)。每个自旋配置都满足
\[
 \|s\|_{\ell^2}^2=Q.
\]
因此 \(A=E_0(s\otimes s)\) 是正迹类算子，迹为Q；\(f=E_0[Xs]\in\ell^2\)，且 \(\|f\|_2\le W\sqrt Q\)。这没有声称白噪声样本属于 \(\ell^2\)。

对有限观测集I，把 \(A_I=P_IA P_I\)、\(f_I=P_If\) 延拓到完整 \(\ell^2\)，并设
\[
 b_T=(1+TA)^{-1}f,\qquad
 b_{T,I}=(1+TA_I)^{-1}f_I .
\]
两个解算子范数均至多1。记 \(Q_{\rm tail}=\sum_{x\notin I}q_x\)，则CM8给
\[
 \|b_{T,I}-b_T\|_2
 \le\epsilon_I(T)
 :=W\sqrt{Q_{\rm tail}}(1+2TQ).
 \tag{B27.2}
\]
完整观测 \(Y(T)=\sqrt T\,s+Z\) 的系数映射满足
\[
 E|v\cdot Y(T)|^2
 =\|v\|_2^2+T\langle v,Av\rangle .
\]
它从 \(\ell^2\) 连续映到 \(L^2\)，有下界且像闭合；其像正是完整观测的闭线性张成。因此
\[
 L_T=\sqrt T\,b_T\cdot Y(T)
\]
作为 \(L^2\) 收敛级数，是完整记录下真正的最优线性预测器，不只是一个形式候选。

精确移动源为
\[
 X_{T,u}=X-(T-u)b_T\cdot s,\qquad
 X_{T,u,I}=X-(T-u)b_{T,I}\cdot s .
\]
原适配给 \(Af\le f\)。分组Neumann级数及 \(T=1\) 处的范数连续性给 \(0\le b_T\le f\)，有限窗口同样成立。故在 \(0\le u\le T\le1\)，移动源每个系数介于 \((1-T+u)w_x\) 与 \(w_x\) 之间，配置上一致有
\[
 |X_{T,u}|,\ |X_{T,u,I}|\le W,\qquad
 \|X_{T,u,I}-X_{T,u}\|_\infty
 \le(T-u)\sqrt Q\,\epsilon_I(T).
 \tag{B27.3}
\]

## 3. 条件矩的26／75估计与完整移动张量

本部分明确接续等地位peer Ising 3.3.3的PFT3–4及PFT7–10：固定1234c931550c853691e306f335d25ef4360f3d4b的PFT主稿288 LF及独审219 LF已完整读取。CM重新给出所需的自包含条件矩证明，不把这部分说成本unit首创。

对任意归一化有界自旋函数 \(|B|\le1\)，增加I外的实际Gaussian记录后，有限归一化innovations与随后有界条件期望极限给
\[
 E\left|E[B\mid\mathcal O_{\rm all}(u)]
          -E[B\mid\mathcal O_I(u)]\right|^2
 \le uQ_{\rm tail}.
\]
新的噪声独立于自旋与旧记录；目标函数可依赖完整自旋配置。

四阶累积量的出现标签分区，其绝对系数和是
\[
 1+7+12+6=26.
\]
比较两个条件记录时，对每个分区的条件矩乘积逐项伸缩，系数变成
\[
 1+2\cdot7+3\cdot12+4\cdot6=75.
\]
所有重合物理标签都按出现标签保留。对确定性有界源 \(|Z|\le M\)，其完整条件四阶张量与有限窗零延拓张量之间的 \(L^2(\Omega;\ell^2)\) 误差至多
\[
 M\sqrt{75^2uQ_{\rm tail}Q_I^3+
             26^2(Q^3-Q_I^3)} .
 \tag{B27.4}
\]
I内、I外三元组占据正交坐标块，所以这里不需额外的二倍平方费用。

将(B27.3)的源差和(B27.4)的条件记录差分开，CM17–18得到
\[
 \sup_{0\le u\le T}
 \|\mathcal U_{T,u,I}-\mathcal U_{T,u}^{\rm all}\|_{L^2(\Omega;\ell^2)}
 \le E_I(T),
\]
\[
 E_I(T)=26T\sqrt Q\,Q_I^{3/2}\epsilon_I(T)
   +W\sqrt{75^2TQ_{\rm tail}Q_I^3+
             26^2(Q^3-Q_I^3)} .
 \tag{B27.5}
\]
在固定R，右端沿任意确定性穷尽趋于零，且在 \(0<T\le1\) 上一致。左侧是**\(L^2\)范数的上确界**，没有把路径上确界放进期望。

用有限Brownian通道的联合可测条件矩，再对一个可数穷尽使用Fubini，可得到时间积分需要的联合可测版本。时间零直接取初始张量；不建立一个未经支付的无限维innovation SDE。

在时间概率测度 \(3u^2T^{-3}\,du\) 下运用Hilbert空间的反三角不等式，得到
\[
 \boxed{\quad
 \left|\sqrt{\overline{\mathcal Q}_4(T;I)}
       -\sqrt{\overline{\mathcal Q}^{\rm all}_4(T)}\right|
 \le \frac{E_I(T)}{\sqrt{6V}} .
 \quad}
 \tag{B27.6}
\]
因而是实际收敛与穷尽无关性，未交换liminf和积分。

## 4. 原模型的完整记录转换

CM20识别PM的下极限后，对全部实 \(R\ge1\)、\(0<T<1\)，
\[
 \boxed{\quad
 \frac{N_R(T)}{T^3V_R}
 \le\frac{e^{T^2/2}}{(1-T)^2}
       \overline{\mathcal Q}^{\rm all}_{4,R}(T).
 \quad}
 \tag{B27.7}
\]
同样，PFT的固定源完整张量与本unit已证PP的奇偶转换组合给
\[
 \boxed{\quad
 \frac{N_R(t)}{t^3V_R}
 \le(1-t)^{-3}\mathcal Q^{\rm all}_{4,R}(t),
 \qquad0<t<1 .
 \quad}
 \tag{B27.8}
\]
转换前系数1来自PP，PFT较早的转换系数为6，归属分开。两个预算本身的存在性和近似可到端点1；这两个响应上界不能扩到分母消失的端点。

## 5. 一个重复指标项支付相对误差的归一化

初始零场上，
\[
 \kappa_4(X,\sigma_0,\sigma_0,\sigma_0)=-2\lambda,\qquad
 q_0=1/\lambda .
\]
因此完整初始张量中单个000项就给
\[
 \boxed{\quad
 6VJ_3(R)\ge4/\lambda,\qquad
 J_3(R)\ge\frac2{3\lambda V}\ge\frac2{3W^3}>0 .
 \quad}
 \tag{B27.9}
\]
这个量可随R趋零。它只让相对归一化和尾部估计合法，不是原临界固定正的非高斯幅度。

在 \(T\le1\)、\(Q\ge1\) 下，(B27.2)有
\(\epsilon_I(T)\le3WQ\sqrt{Q_{\rm tail}}\)。
(B27.5)第一项至多 \(78WQ^3\sqrt{Q_{\rm tail}}\)，第二项平方至多 \(7653W^2Q^3Q_{\rm tail}\)。故
\[
 E_I(T)^2\le27474W^2Q^6Q_{\rm tail},
 \qquad27474=2(78^2+7653).
\]
利用(B27.9)、\(Q_{\rm tail}=W_{\rm tail}/\lambda\)、
\(Q\le W\)，得到
\[
 \boxed{\quad
 \frac{\left|\sqrt{\overline{\mathcal Q}_4(T;I)}
       -\sqrt{\overline{\mathcal Q}^{\rm all}_4(T)}\right|}
      {\sqrt{J_3(R)}}
 \le83W^4\sqrt{W_{\rm tail}(I)} .
 \quad}
 \tag{B27.10}
\]
固定源预算在 \(0\le t\le1\) 也满足同一右端。

## 6. 明确的 \(R\sqrt{\log R}\) 观测cube与等价准则

令物理cube \(I_L=\{x:\|x\|_\infty\le L\}\)，并取
\[
 C_1=(1+\sqrt{2\pi})^3,\qquad
 C_2=(1+2\sqrt\pi)^3,\qquad C_*=83C_1^4\sqrt{C_2}.
\]
直接Gaussian求和与拆分尾部指数给
\[
 W\le C_1R^3,\qquad
 W_{\rm tail}(I_L)\le C_2R^3e^{-L^2/(4R^2)} .
\]
于是(B27.10)右边至多
\(C_*R^{27/2}e^{-L^2/(8R^2)}\)。
对每个固定 \(0<\eta\le1\) 选择
\[
 \boxed{\quad
 L(R,\eta)=
 \left\lceil 2R
   \sqrt{27\log(2+R)+2\log(C_*/\eta)}\right\rceil .
 \quad}
 \tag{B27.11}
\]
则移动源累计预算与固定源预算的归一化平方根误差均至多 \(\eta\)，对全部实R及所述时间一致。对固定\(\eta\)，\(L=O_\eta(R\sqrt{\log(2+R)})\)。

因此，对每个固定 \(\tau\in(0,1)\)、\(\eta\in(0,1]\)，存在有限的一致常数使
\[
 \overline{\mathcal Q}^{\rm all}_{4,R}(T)\le C_\tau J_3(R)
\]
与存在有限的一致常数使
\[
 \overline{\mathcal Q}_{4,R}(T;I_{L(R,\eta)})
 \le C'_\tau J_3(R)
 \quad(R\ge1,\ 0<T\le\tau)
\]
等价。一个方向的常数变换为
\[
 C_\tau\longmapsto(\sqrt{C_\tau}+\eta)^2,
\]
反方向相同。原PM22的下极限已被完整预算识别，因此也得到这项存在性等价。

固定源结论对应的是**完整记录预算准则**与这些指定cube之间的等价。旧PF18要求对所有有限I取上确界；当前尾部界不能从完整预算推出任意小窗口的一致控制，所以没有将PF18的更强有限窗量词混同于此。

指定窗口的自旋先验仍是无限体积原自由态，源仍是完整 \(X_R\)，\(\lambda_R\) 也未重算。更换自旋区域、截断源或改变后验律都会变成另一个问题。

## 7. 采用范围、独审与并发安全

root是CM的作者，不能计作其独立数学审者。非作者moving_completion_review27完整读取冻结320 LF主稿、61 LF作者freeze、直接PM／PP与PFT输入，并对CM1–CM28和未编号论证给出完整PASS，无必须修正项；root已完整读取307 LF独审。规范主稿与独审均逐字采用冻结正文，保留作者稿中当时的pending-review历史状态，以独立冻结审稿给出当前数学处置。本报告忠实转述CM，未增加另一个未经审阅的新数学命题；报告／来源／导航交batch22_report_review独立复核，不增加CM整稿数学审阅票。

PFT的自包含26／75补全是直接采用的同行成果，按精确版本和证明范围署明。本轮未新审其DO／SHF／HC祖先链；其在SQ条件下的小强度弱模量也未被当作线性 \(J_3\) 预算采用。完整读取主稿和review，不等于重新审完其中每一条引文祖先。

03:06:55 UTC只读取得main为ba331f4cfc94aa2237281fbc65d2e5bcce6d911d，与第26批实际提交完全相同。随后获取该提交的完整root／research／owned树；owned仍为74e8165a3ebb0bda349b0d7a2e5280c20ed00846，共503项，其中497个blob，全部与本地基线逐字节身份一致，无额外本地文件。此时提交差为零是由ref精确相同直接判定，未伪装成另一次API compare。本批只新增本unit六个文件并更新五个导航，保护492个旧非导航正文；发布前仍须重查新鲜父提交及完整owned树，并保留全部同行实际父树后作非强制expected_sha更新。旧后台是否完全终止、旧未发布内容是否恢复仍未知。另对当前ba331f4c中的PFT主稿／独审重新取得immutable raw并与已读1234c931版本逐字节比较，两份均完全相同；这是新身份核验，不冒称又完整重审其祖先证明。

来源、[报告独立复核](../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-batch-27.md)与[资料审计](../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/batch27-source-binding-audit.json)分开记录数学采用、原主稿／独审身份、实际发表收据及目录保护。没有数学程序、模拟、枚举或旧checker；字节、JSON、链接和Git树核验属于资料完整性。

原模型正时间线性相对预算、固定正Binder／\(J_3\)／native幅度，以及固定纯幂与正归一化下的全实mesh唯一非零场、全部混合Schwartz矩、同一场的非高斯性、OS、聚类、分离点光滑核及完整Möbius／SCT协变，仍需继续证明。本批明确缩小了预算对象和观测截断上的技术缺口，没有将原题标为解决。

