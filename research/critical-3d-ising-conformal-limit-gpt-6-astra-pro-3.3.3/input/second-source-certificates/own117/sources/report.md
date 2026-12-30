# 第117批：平移源尾界与实际查询的端点费用

Ising 3.3.3 · 2026-10-09 UTC · 原始三维临界非Gaussian共形标度极限：**OPEN**。

本批推进两个实际原模型接口。[TGT主稿](../../../../work/integer-translation-gaussian-tails-and-cube-windows.md)及[完整非作者审稿](../../../../work/review-integer-translation-gaussian-tails-and-cube-windows.md)处理同一完整Gaussian源的空间尾和预测器窗口；[SEP主稿](../../../../work/source-endpoint-payment-for-actual-remaining-graph-queries.md)及[完整非作者审稿](../../../../work/review-source-endpoint-payment-for-actual-remaining-graph-queries.md)处理原proper-\(Q\)查询中真实剩余自由图上的单边响应。TGT1–17与SEP1–9连同各自全部未编号论证均已完成真冻结后的完整非作者审查，**两项均PASS、零必修**。

TGT新增的是六个整数平移整源给出的双槽方差尾界。LFR的无对数四阶矩、BW的空间行和、NQ的原条件支路均保留旧归属。SEP新增的是普通删边损失中一个明确的非负端点贡献；单边tilt及QVL普通损失预算均为已发表输入。这两个增量不提供正Binder幅度或原完整共形极限的结论。

## 1. 六个完整平移源控制立方体外尾

使用原无限临界自由自旋态，
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad
X_R=\sum_xw_R(x)\sigma_x,\quad V_R=EX_R^2,\quad
\Lambda_n=[-n,n]^3\cap\mathbb Z^3 .
\]
这里\(R>0\)为实数，\(n\ge0\)为整数。全源绝对可和，所有固定尺度矩都已定义。

对正面\(x_i>n\)，
\[
\frac{w_R(x)}{w_R(x-ne_i)}
=\exp\!\left[-\frac{2nx_i-n^2}{2R^2}\right]
\le e^{-n^2/(2R^2)};
\]
负面使用平移\(-ne_i\)。六面覆盖立方体外部，所以
\[
w_R1_{\Lambda_n^c}
\le e^{-n^2/(2R^2)}
\sum_{i=1}^3[w_R(\cdot-ne_i)+w_R(\cdot+ne_i)].
\]
原\(G(x,y)\ge0\)允许在方差的两个源槽内比较非负系数。每个整数平移整源在同一个原平移不变态中的\(L^2\)范数都是\(\sqrt{V_R}\)；三角不等式不要求这六个随机量独立。于是
\[
\boxed{\quad
r_{\Lambda_n}:=
\frac{E(\sum_{x\notin\Lambda_n}w_R(x)\sigma_x)^2}{V_R}
\le36e^{-n^2/R^2}.
\quad}
\]
任意确定\(I\supset\Lambda_n\)也满足
\(r_I\le\min\{1,36e^{-n^2/R^2}\}\)。对\(|b|\le w_R1_{I^c}\)，同一包络还控制\(b\)源的二阶矩。

这里比较的是非负源系数的方差，不能把它写成随机自旋和的逐样本大小关系。平移用于原无限齐次态；有限自由外盒或随机删图没有被假定平移不变。几何对象是立方体，不是同半径Euclidean球。所有分母始终是同一个原\(V_R\)。

## 2. 插入已有LFR，得到更紧的显式立方体窗口

从本节起\(R\ge1\)。保留原
\(\lambda_R=(G*w_R)_0,\ q_R=w_R/\lambda_R\)，实际观测为
\[
Z_i=\sqrt{tq_R(i)}\,\sigma_i+N_i,\qquad i\in I,\quad0\le t<\infty.
\]
\(I\)是有限确定集合；Gaussian噪声相互独立并独立于原自旋。令\(L^{\rm full},L^{\rm in}\)为完整源和支撑源\(X_{R,I}\)在同一真实输出线性空间上的投影，\(D=L^{\rm full}-L^{\rm in}\)。

为区分本批两种常数，记
\[
c_{\rm FE}=\tfrac12\operatorname{sech}^2(6\beta_c),\qquad
\Theta_I=\max\!\left\{1,\frac{\sup_{i\in I}\sum_{j\in I}G(i,j)}
{c_{\rm FE}}\right\}.
\]
[LFR12](../../../../work/log-free-fourth-moments-and-near-critical-windows.md)已经给
\[
\sup_{t<\infty}\frac{ED^4}{V_R^2}\le6\Theta_Ir_I^2.
\]
固定\(C_0\ge1\)，取
\[
\mathscr C_{R,n}(C_0)=
\{I:\Lambda_n\subset I\subset\Lambda_{\lfloor C_0n\rfloor}\}.
\]
该类始终非空，外壳内可有任意确定增补或空洞。[BW16](../../../../work/spatial-budget-for-full-target-predictor.md)的原红外行和给
\[
\sup_{I\in\mathscr C_{R,n}(C_0)}6\Theta_Ir_I^2
\le C_{\beta,\mathrm{IR},C_0}(1+n^2)e^{-2n^2/R^2}.
\]
因此对任意预定实函数\(\omega_R\to+\infty\)，在充分大\(R\)上可取
\[
h_R=\log(e+R),\qquad
n_R=\left\lceil R\sqrt{h_R+\tfrac12\log h_R+\omega_R}\right\rceil .
\]
有
\[
r_I\le\epsilon_R=
36(e+R)^{-1}h_R^{-1/2}e^{-\omega_R}\to0,\qquad
6\Theta_Ir_I^2\le\zeta_R=
C(1+\omega_R)e^{-2\omega_R}\to0
\]
对整类\(I\)一致成立。没有对\(\omega_R\)设增长上限。证明不从上面粗估ceiling；而是在
\(z=n_R^2/R^2\ge h_R+\frac12\log h_R+\omega_R\)
上使用\((1+R^2z)e^{-2z}\)在\(z\ge1\)递减，因此即使\(\omega_R\)极快增长也没有新的舍入误差。

这些尾界和真实四阶矩界通过所有实数尺度成立，无需缺陷趋零。LFR已有平方比较进一步给
\[
\sup_{I,t}
\frac{E|[(L^{\rm full})^2-p^{\rm full}]
       -[(L^{\rm in})^2-p^{\rm in}]|^2}{V_R^2}
\le32\ell_*\sqrt{\zeta_R}+2\zeta_R\to0,
\]
其中\(p^{\rm full/in}=E(L^{\rm full/in})^2\)，上确界限于所述确定窗口和所有有限强度，\(\ell_*\)是原校准常数。

## 3. 后验平方结论保持原SQ条件

只有在引用NQ/LFR的完整后验平方接口时，才保留原UT/PAT/NC指定SQ半径及同一假设分支
\(\delta_R=-\kappa_4(X_R)/(2V_R^2)\to0\)。
这个分支的存在没有被证明。记
\(\mathcal Q_{t,I}=E[X_R^2-V_R\mid Z_I]\)，则
\[
\sup_{I,t}
\frac{E|\mathcal Q_{t,I}-[(L^{\rm full})^2-p^{\rm full}]|^2}{V_R^2}
\le2a_R(\epsilon_R)+64\ell_*\sqrt{\zeta_R}+4\zeta_R\to0 .
\]
\(a_R\)是原NQ支持源平方误差，所有源、精度、概率和分母均保持原样。先完成固定\(R,I,t\)的真实自由盒与可和源限序，再取确定期望的数值上确界和既定尺度极限；没有把上确界放入期望，也没有引入\(t=\infty\)或自适应窗口。

BW17–20早已由双槽dilation支付任意固定\(A>1\)的
\(R\sqrt{A\log(e+R)}\)球窗。第115批LFR的\(2\log R+\omega_R\)例子不是当时最小的已知窗口。本批六平移输入去掉的是立方体尾估计里的dilation多项式损耗，随后复用LFR。这里的\(\frac12\log\log\)是本法的充分项，没有最优阈值或同半径球的声称。一般仅\(r_I\to0\)下的真实回归负系数能量与全强度四阶一致可积性仍未解决。

## 4. 实际剩余图上的端点删边下界

令\(H\)为有限零场铁磁图，\(w\ge0\)，
\[
X=\sum_zw_z\sigma_z,\quad
F_H(i)=E_H[X\sigma_i],\quad V_H=E_HX^2.
\]
对保留正耦合边\(e=ij\)，SEP逐项展开\(X^2\)，保留两个端点源贡献并使用重合标记也适用的GKS，证明
\[
\boxed{\quad
\operatorname{Cov}_H(X^2,\sigma_i\sigma_j)
\ge\min(w_i,w_j)(1-G_H(i,j))[F_H(i)+F_H(j)].
\quad}
\]
具体地，写\(X=w_i\sigma_i+w_j\sigma_j+Y\)，端点交叉项为
\(2w_iw_j(1-G_H(i,j)^2)\)；其余端点项中的
\(G_H(j,z)-G_H(i,j)G_H(i,z)\)及交换式均非负。令
\(O=\sum_{z\ne i,j}w_z[G_H(i,z)+G_H(j,z)]\)，得到
\(\min(w_i,w_j)(1-G_{ij})[(w_i+w_j)(1+G_{ij})+2O]\)，它支配上式。\(Y^2\)项是非负余项，没有以四阶缺陷绝对值替代它。

已有精确单边tilt给
\[
V_H-V_{H\setminus e}
=\frac{\tanh J_e}{1-\tanh J_e\,G_H(i,j)}
 \operatorname{Cov}_H(X^2,\sigma_i\sigma_j).
\]
对原立方图的真实删边剩余图，所有保留耦合仍为\(\beta_c\)，度至多六，有限能量给\(G_H(i,j)\le g_*=\tanh(6\beta_c)\)。记
\[
t_\beta=\tanh\beta_c,\qquad
c_{\rm edge}=\frac{t_\beta(1-g_*)}{1-t_\beta g_*}>0 ,
\]
便有
\[
\boxed{\quad
V_H-V_{H\setminus e}
\ge c_{\rm edge}\min(w_i,w_j)[F_H(i)+F_H(j)].
\quad}
\]
\(c_{\rm edge}\)与前节\(c_{\rm FE}\)是不同常数。这里每个\(H\)都有自己的真正自由自旋律；边为桥、图不连通、源为零或只在一端时的退化情形均保留。单边tilt本身继续归于已有删除响应工作。

## 5. 在原proper-\(Q\)查询法则下付清端点费用

采用[QVL](../../../mixed-source-pool-current-decay/review/preparation-fresh-terminal/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/proper-q-ordinary-variance-loss-and-fresh-spin-transfer.md)的同一四物理标记概率
\[
\mathsf Q(a,b,x,y)=
\frac{w_aw_bw_xw_y\,g_G(abxy)}{(3-2\delta)V^2},
\qquad (n_1,n_2)\sim P_G^{abxy,\varnothing}.
\]
原nominal NS仍从\((ab,\varnothing)\)开始，在target-separating query之前停止；重复物理根不删除。\(H_k\)只删去前\(k\)条真实查询边，\(F_{H_k}\)取真实剩余自由图，原\(w,V\)始终不变。

逐项使用SEP下界和QVL的总普通方差损失上界，得到
\[
\boxed{\quad
E_{\mathsf Q}\sum_{k<T}
\frac{\min(w_{i_k},w_{j_k})
[F_{H_k}(i_k)+F_{H_k}(j_k)]}{V}
\le\frac{\mathcal B(\delta)}{c_{\rm edge}},
\quad
\mathcal B(\delta)=
\min\!\left\{1,\frac{3(2\delta-\delta^2)}{3-2\delta}\right\}.
\quad}
\]
更早停止与\([0,1]\)掩码直接由非负支配得到。这里没有对选择查询的概率律求导，没有替换成单对源、原\(P\)、TIP或真正自旋pinning法则。

固定有限删边集的自旋律由有限正tilt和原临界自由盒极限处理；固定可和源再以确定尾界恢复，故单边式在每个有限前缀成立。QVL原有限源、有限horizon、自由外盒、全源、非负时域顺序给相同无限体积预算，无需随机终末无限删图的指定状态。完整Gaussian源对每个固定实数\(R\ge1\)有效。

## 6. 平方源势和局部响应仍有明确损失

在固定中央Euclidean窗\(B_{LR}\)内，Gaussian相邻源系数可比较，故还可收费
\[
E_{\mathsf Q}\sum_{k<T,\ i_k,j_k\in B_{LR}}
\frac{w_{i_k}F_{H_k}(i_k)+w_{j_k}F_{H_k}(j_k)}{V}
\le C_{\beta,L}\mathcal B(\delta).
\]
但用\(F_{H_k}\le F_G\le\lambda_R\)转成平方时，得到的是
\[
E_{\mathsf Q}\sum_{k<T,\ i_k,j_k\in B_{LR}}
\frac{F_{H_k}(i_k)^2+F_{H_k}(j_k)^2}{V}
\le C_{\beta,L}\lambda_R\mathcal B(\delta_R).
\]
这个\(\lambda_R\)没有消失。原SQ已知
\(\delta_R\ge c\lambda_R/R^3\)及\(\lambda_R\ge cR^{3/2}\)，所以右侧这一上界证书本身不能趋零。它不是实际平方费用的下界，也不证明该费用非消失。

同一剩余图的根条件kernel
\(c_w(i,j)=-\kappa_4(X,X,\sigma_i,\sigma_j)/(2F_H(i)F_H(j))\)
在正分母范围内满足
\[
1-c_w(i,j)\ge
\frac{(1-G_H(i,j))\min(w_i,w_j)}2
\left[\frac1{F_H(i)}+\frac1{F_H(j)}\right].
\]
中央完整Gaussian源给有限尺度正下界\(c_{\beta,L}/\lambda_R\)。该量仍可趋零，不能作为正native幅度。所有自由剩余图场与原current记录下的条件自旋严格区分。

## 7. B15新磁化来源的兼容性记录

原样安装[NI的B15来源与使用卡](../../../peer-audits/batch15-magnetic-intake-2026-10-09/b15-magnetic-response-and-actual-query-scope.md)及[精确来源账](../../../peer-audits/batch15-magnetic-intake-2026-10-09/source-and-freeze.json)。NI实际读了3.3.6 MR/LC两篇主稿及两完整审稿共1419 LF，以及两份来源记录309 LF；root只完整读这两张213 LF卡，不继承底层阅读。它们也不改写SEP冻结时的来源。

卡中记录MR/LC已发表的磁化缺陷下尺度和准确场单位，并检查它与QVL保留方差事件的接口。卡§3的“整条有限查询前缀”组合仍明确为**尚未独立审查的探索**；本批不将它作为TGT或SEP前提，不给新增独审票。§4关于SEP上界证书发散的后续计算保留为该卡记录，未转写成实际查询费用下界。

仍缺的桥是：在同一实际current实验中，付出下一条边的原源响应减量、合法终末odd trial的正响应，或容量到自由删除损失的正向比较。各个剩余图自身的磁响应界不能相减后自动得到这个减量。既有DG的“预测方差减去非负条件协方差抑制”身份、原完成密度\(L_k-L_{k+1}\)及各条不同记录律继续保留。

## 8. 原件、完整审查和发布

TGT新证明作者为root；retained对root已经提供的六平移与端点计算作了核算和有界查重，无新证明步骤。retained在作者冻结前已接触；native也因工具返回的他人摘要发生被动预曝光。两者均未被算作TGT的首次冻结后独审。新审者tgt_independent_review以空历史任务在作者207+263 LF全部远端回读和语义重读完成（08:07:01）后开始工作。审者首个实钟08:07:40、首次取得原件08:07:56，完整审稿与元数据08:16:27/08:18:40创建，四件08:18:55逐字终核、08:19:22完成1154 LF全文语义重读；结论PASS、零必修。root随后完整读完四件1154 LF，完成时刻08:20:03。

SEP作者为NI，root仅任务与来源导航。native在07:53:27作者冻结后，于07:56:03首次实际取得125+404 LF原件；135+773 LF完整审稿及元数据08:08:25/28创建，08:08:38四件终核，08:08:51完成两审件全文回读，PASS、零必修。native原QVL作者身份与NI原QVL审者身份均披露，祖先不增加票。root已全文读SEP四件1437 LF，未修改其任一证明段。

[八件冻结原稿与元数据](../../../source-tail-endpoint-intake/frozen-manuscripts.json)、[来源审计](../../../source-tail-endpoint-source-audit.md)、[身份与精确读取账](../../../source-tail-endpoint-intake/source-identities.json)保存证据。[第116批实际收据](../../../publication-batch116.json)记实际提交7eda925…、13个正文完整回读以及10371个未声明叶保留；不会预写本批尚未发生的CAS或回读。

本批仅向本unit增加声明文件，三个旧索引插入新段，其余并行同unit与peer叶逐项保留最新真实父树。作者、审者只执行自写身份与Git行政核验，未运行数学程序、枚举、收到的helper或shell，未读AGENTS2。固定纯幂、全实网格全律/Schwartz矩唯一、正非Gaussian幅度与完整共形协变的原始联合目标仍OPEN；既有切线Euclidean与解析结论保留。
