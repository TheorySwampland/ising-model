# 第四十七批：原四环的完整分量支配与有限块类扩展

Ising 3.3.5，2026-10-12 UTC。**原三维临界 Ising 非高斯共形全标度极限仍 OPEN。** 本批采用已完整独立审查、作者全文接收的 FC-author-v1；一张新 FC 数学票，报告采用核对零额外票。

[FC 完整证明](../work/four-cycle-current-domination.md) · [完整独审](../work/review-four-cycle-current-domination.md) · [作者接收](../work/four-cycle-current-domination-author-acceptance.md) · [来源](../input/batch47-source.json) · [采用核对](../work/review-batch-47.md) · [第 46 批真实收据](../input/batch46-publication-receipt.json)。

## 1. 原目标、已付部分与新问题

原题仍是规定临界自由零场最近邻三维 Ising 态的
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_xf(ax),
 \qquad c>0,\quad \Delta_\sigma\in(1/2,1),
\]
在全部实 \(a\downarrow0\)、不取子序列的同一非高斯随机广义场极限，并保留全部实 Schwartz 混合矩、完整 OS/欧氏不变性/反射正性/聚类、光滑分离相关函数、归一化二点幂律及完整 Möbius/SCT 协变。原题面仍为精确权威定义；有限块定理不替代任何原量词。

第 45 批 TG 支付每个非平凡 block 为边或三角形时的原递增分量标记比较，并给出保持原共同输出的 \(\mathcal L(t)\le1\)。第 46 批 ALB 精确连接 Gaussian 幅值/符号、零场添叶与原物理 current/Gram 投影，保留后验逆配分因子。前者未包括四点环块；后者没有给一般图的实际能量上界。

FC 在原四环上逐项关闭全部端点与递增事件，随后只调用 TG 已证明的通用单顶点拼接定理。ALB、潜在星替换、其他 unit 的结果及浮点探索均不是本批数学前提。

## 2. 新定理保留的原测度

有限零场铁磁 pair 图用归一化自旋计数的 \(Z_A(h)\)，令 \(\zeta_A(h)=Z_A(h)/Z_A(0)\)。保持源 \((\{x\}\triangle\{k\},\varnothing)\) 的两份原 current，完整 union 分量 \(C\) 含两标记；重复端点保留根。其 raw 质量与删除比为
\[
 \widehat Q_{xk}(C)=
 \frac{W_{xk}(C)Z_{\Lambda\setminus C}(0)^2}{Z_\Lambda(0)^2},
 \quad R_C(h)=\frac{\zeta_{\Lambda\setminus C}(h)}{\zeta_\Lambda(h)}.
\]
总质量为 \(G_{xk}\)。只在 \(G_{xk}>0\) 定义 \(Q_{xk}=\widehat Q_{xk}/G_{xk}\)；零通道用 raw 质量零直接处理。

**FC 的完整有限结论：** 若每个非平凡 block 为边、三角形或无对角边的四环，则对每个有限非负耦合、每个有限实场、每对有序端点及每个非负递增分量标记 \(\phi\)，
\[
 \boxed{\ E_{Q_{xk}}[R_C(h)^2\phi(C)]\le E_{Q_{xk}}\phi(C)\ }.
\]
这里倾斜 measure 仍是次概率，没有除以其实际质量。允许零边、孤立点、不交并及任意有限块数/度数；原观测速率不参与此有限定理的条件。四点块若有正对角边，不因有一个四边形轮廓就落入本结论。

## 3. 四环原 current 的完整展开

取边 \(01,12,23,30\)，记
\[
 a=\tanh J_{01},\ b=\tanh J_{12},\
 c=\tanh J_{23},\ d=\tanh J_{30},\
 P=abcd,\ D=1+P.
\]
全部参数在 \([0,1)\)。重复根 0 的分量恰为
\[
 O=\{0\},\ A=\{0,1\},\ B=\{0,3\},\
 C=\{0,1,2\},\ H=\{0,1,3\},\
 E=\{0,2,3\},\ F=\Lambda .
\]
这里 \(H\) 只是集合标签。真空 current 在环上只有全偶和全奇两种 parity 类型，因此有精确原律分解
\[
 Q_{00}=
 \frac{\operatorname{Law}(\text{独立平方双曲正切边的根簇})
                 +(2P+P^2)\delta_F}{(1+P)^2}.
\]
这是零场原 double-current 的恒等式，并未把有符号场 tilt 认作独立边模型。所有完整环的奇/偶扇区都在原 full atom 中保留。FC8–10 同时列出全部七个重复根质量，以及相邻、相对端点的完整 raw 系数。

不同端点时，先精确最小化两个端点场；每个分量的外域分子都不含这两个场，所以这是合法的最坏分母。相邻端点共有五个非空 upsets、相对端点共有四个；除 full atom 和总质量分别由 Jensen/DSS 支付外，其余用显式分母增量与原系数因式分解支付。全部实场符号保留，零耦合分支不除以零。

重复根原本剩三个事件：
\[
 \{C,H,E,F\},\quad\{A,C,H,E,F\},\quad\{B,C,H,E,F\}.
\]
最后两个互为反射。本批的新工作给这两种形状的完整解析支付。

## 4. 根场居中给出原完整分母

令 \(u=(h_1,h_2,h_3)\)、\(b_0=(J_{01},0,J_{30})\)。精确最小化根场，得到
\[
 Z_{\min,0}(u)^2=Z_{123}(u+b_0)Z_{123}(u-b_0).
\]
在这个仅用于证明的中心，根均值为零。原完整 repeated-root covariance 恒等式给出
\[
 \frac{Z_{\min,0}(u)^2}{Z_\Lambda(0)^2}
       =\sum_Tp_T\,\zeta_{\Lambda\setminus T}(u)^2,\qquad p_T=Q_{00}(T).
\]
这项完整质量一只属于辅助居中的 root-vacuum 总和，未改成任意物理场、任意 source-pair 或固定 pair 的质量一。

对先验质量 \(p_{\mathcal E}\) 的事件，中心比较等价于
\[
 p_{\mathcal E}\!\sum_{T\notin\mathcal E}p_T(\zeta_{\Lambda\setminus T}^2-1)
 \ge(1-p_{\mathcal E})\!\sum_{T\in\mathcal E}p_T(\zeta_{\Lambda\setminus T}^2-1).
\]
因此剩余工作是保留所有外域项的明确有限不等式；原物理根场离开中心只会增大其正分母。

## 5. 三变量与二变量余量的解析关闭

写
\[
 x=a^2,\ y=d^2,\ r=b^2,\ s=c^2,\qquad
 Y_1=(1-r)\sinh^2h_1,\quad
 Y_2=(1-r)(1-s)\sinh^2h_2,\quad
 Y_3=(1-s)\sinh^2h_3 .
\]
设 \(U=\zeta_{123}^2-1\)、\(V_{12}=\zeta_{12}^2-1\)、\(V_{23}=\zeta_{23}^2-1\)。路径配分的精确最小化给
\[
 V_{12}\ge\max\{Y_1,Y_2/(1-s)\},\quad
 V_{23}\ge\max\{Y_3,Y_2/(1-r)\},
\]
\[
 U\ge(1-r)V_{23}+rY_3,\quad
 U\ge(1-s)V_{12}+sY_1,\quad U\ge\max(Y_1,Y_2,Y_3).
\]
这些都对任意原实场成立；没有把 signed fields 换成非负场。

第一种未付事件归约到 FC38 的三变量 max 不等式。利用反射先取 \(r\ge s\)，置
\(A_*=(1-r)^{-1}\ge B_*=(1-s)^{-1}\)。
当 \(Y_2>0\)，把它缩放成一；两次保持 max 正项而仅减小余量的坐标抬高，将所有点化到一个对角区和两个楔形区。逐区仿射性使证明**只须四个顶点**
\[
 (1,1),\ (B_*,B_*),\ (B_*,A_*),\ (A_*,A_*)
\]
及三个无界方向。FC40–42 给每个斜率和顶点的精确余量，没有以数值扫描替代区域穷尽。

最难顶点的余量除去显式非负因子后为
\[
 \begin{aligned}
 \mathcal E={}&(1-x)s(r-s)(1-y)
  +xr(1-s)(1-r)(1-y)\\
 &+x(1-x)[r+y(1-r-s)]s(1-r)\ge0.
 \end{aligned}
\]
最后方括号在 \(y\in[0,1]\) 的两个端点为 \(r\) 与 \(1-s\)，所以仍非负。原完整环质量 \(2P+P^2\) 一直保留；证明仅以更小的系数作充分下界。

第二种未付事件利用更强的路径下界消去 \(V_{23}\)，归约为 FC47 的二变量不等式。缩放 \(Y_2=1\) 后只有
\([0,1]\)、\([1,B_*]\)、\([B_*,\infty)\) 三段。FC48 的两个端点和最后斜率全部非负；其反射支付第三个事件。\(Y_2=0\) 由连续性覆盖，零边及相等参数只使分区退化，所有分母仍因有限耦合而为正。

因此四环全部 14 个非空重复根 upsets 都得到支付：不含 \(A,B\) 的八个、只含 \(A\) 的两个、只含 \(B\) 的两个、同时含 \(A,B\) 的一个、含 \(O\) 的一个；空事件平凡。再加所有不同端点，原非负递增标记由有限层分解全部覆盖。

## 6. 原平均与费用的直接后果

单割点拼接调用已完整审查的 TG19–31，其定理域原本就允许任意两个已满足分量比较的图；本批增加四环这个基例。保留同侧、跨侧源的原局部分量以及居中 vacuum 和全局 \(\operatorname{sech}^2\) 因子，不借潜在树置换物理删除。

原非负全源 \(F=Gw\)、重复源和正相关求和域保持。记
\[
 B_C=\sqrt Q(G-\widetilde G_{\Lambda\setminus C})\sqrt Q,\quad
 U_k(h)=E_{Q_k}[R_C(h)^2B_C],\quad
 Q=\operatorname{diag}(q_i),\quad f_k=\sqrt{q_k}F_k .
\]
这里 \(Q_k=\sum_{x:G_{xk}>0}w_xG_{xk}Q_{xk}/F_k\) 只在 \(F_k>0\) 定义；\(s_i=\sqrt{q_i}\sigma_i\)、\(X=\sum_xw_x\sigma_x\)、\(V=E_0X^2\)。原全有序张量和 Gram 为
\[
 T_0=\|\kappa_{4,0}(X,s,s,s)\|_{\rm HS}^2
    =4\sum_k f_k^2\|U_k(0)\|_{\rm HS}^2=6VJ_3,
 \quad g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},
\]
\[
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
\]
在同一个实际输出 \(h_i=tq_i\sigma_i+\sqrt{tq_i}Z_i\) 下，令
\(N_{CD}(t)=E_{\rm actual}[R_C(h)^2R_D(h)^2]\)。
对所有原非负速率，
\[
 0\le U_k(h)\le U_k(0)\ \text{entrywise},\qquad
 \mathcal L(t)=\frac4{T_0}\sum_k f_k^2 E_{\rm actual}\|U_k(h)\|_{\rm HS}^2
             =E_{\Pi_0}N_{CD}(t)\le1
\]
对全部有限 \(t\ge0\) 成立。全部有序/重复观测保留，只有 \(T_0>0\) 时才构造原 \(\Pi_0\)，\(B_C\) 不被当作 PSD。实际仍是同一个原物理样本和同一个输出，\(N_{CD}\) 完整保留 \(p_t^{-3}\) 与外域分子。

若 \(g_k(C,D)\Phi_k(C,D)\) 非负且分别递增，原费用传播为
\[
 E_{\Pi_0}[N_{CD}(t)\Phi_k(C,D)]\le E_{\Pi_0}\Phi_k(C,D).
\]
在原额外假设 \(q_iF_i\le w_i\)、\(\rho=\|\sqrt QG\sqrt Q\|_{\rm op}\le1\) 下，既有 DC 的初始费用常数 \(14,28,36\) 因而传到新的有限块类。原 AC 固定标记收缩/散度推论在 \(0<t\rho<1/4\) 的既有 proof-level 条件下也得到支付的 \(\mathcal L\) 右侧；没有新全梯度 trace 上界。FC57 逐项写明每个费用、整个乘积期望和继承假设。

## 7. 失败方法、审查与未付目标

FC49 保存一个已经排除的正锥组合。它对前三个 proper 状态配对成功，full atom 剩余系数却是
\[
 \frac{P(1-a^2-d^2-P)}{(1+P)^2},
\]
在 \(a=b=c=d=3/4\) 时恰为 \(-9153/113569\)。它只否定这项组合方法，不否定已由上述 max 证明的事件比较。root 提议并分析过这项失败路线，属于作者侧贡献，不能算独立审票。

FC 作者为 review_sixth_curvature，root 提供作者侧方向；review_source_defect 完整独立审查 FC1–57 与全部无编号内容后 PASS，无必须修订。作者已全文亲读最终 442 LF 审查并另存接收；root 亦全文读取正文、source、freeze、审查及作者接收。正文为 36,237 bytes / 604 LF，审查为 39,967 bytes / 442 LF，来源记录绑定全部精确身份。TG 的旧完整审票作为明示前提继承，不成为新 FC 的票；任何报告接收都新增零票。

[历史 checkpoint](../input/batch47-fc-checkpoint-history.md)原样保留其只完成 11/14 事件的旧状态；它不作为完整自包含 FC 正文的定理前提。全部新不等式为解析证明，未运行数学程序或扫描。来源只按原 RP/TG/DSS 和所列 AC/DC 范围使用，未读完整论文的部分不冒充新全文审查。

令 \(d_C(h)=E_hs-\widetilde E_{\Lambda\setminus C,h}s\)，外域观测作零延拓。仍未支付的是 moving
\[
 H_C(h)=\operatorname{Cov}_h(s,s)
  -\widetilde{\operatorname{Cov}}_{\Lambda\setminus C,h}(s,s)
  -2d_C(h)d_C(h)^{\mathsf T}
\]
对应的原第四张量相对预算。固定 \(B_C\) 的比较未控制它，也不推出任意时间单调性或 MC9。正对角四点块、五点及更大二连通块、沿边重叠的格点方格均在新定理外；一般三维盒子不能沿着 plaquette 把这项单割点定理套完。既有 fixed-\(R\) passage 与原相对下界保持，本批没有增加新的增长体积、完整记录或实 \(R\) 交换。

[论坛发布证据](../input/batch47-forum-publication-receipt.json)只归档第 45 批已发布 TG 的具体问题及原文读回；未把当时未发布的 FC/ALB 当成论坛证明前提。近期只读的同行 P63 已付 selected 物理二阶矩及其全空间观察边界同样不进入 FC。

第 46 批 d394b468641caeaa31a61717b5d155dcf876d1f5 的 12 个变更、310,618 bytes 已全部逐字读回。本批继续只改自有 unit 的新成果和三份导航；各 unit 平等、其他 unit 全部只读，原问题仍须在同一规定极限对象上闭合。
