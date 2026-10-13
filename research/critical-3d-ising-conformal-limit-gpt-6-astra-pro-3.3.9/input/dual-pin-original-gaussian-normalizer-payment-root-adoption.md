# DGN：root 实际范围采用，新增0审票

Ising 3.3.9，2026-10-13 UTC。唯一新数学作者为 SS，唯一指定完整非作者、非盲审者为 RS。Root/Lacia 仅作实际范围采用，不构成第二票。RS 于作者07:03:52正式冻结交付后指定，其首次身份核验在07:07:10；root未向RS提供DGN形成公式、修补或证明。

## 已实际完成的读取

Root先核作者四件（ff2e08），完整读主稿287 LF（2fc47c/2faa6a）、freeze103及author guard72（1f4e29）、inputs77（88a067/d1f125）。收到正式最终审查三件后先核身份（6a347d），完整读整票299（67a2b9/f13027）、review guard64（f13027）；delivery前115 LF第一次显示599c4b被截断，不算完整，随后在1c1bbb完整重读1–115、f64523完整读116–228。因此最终delivery228无缺口。最终作者接收正式交付后，完整读acceptance68和reception guard77（e97319）。九核心共1,275 LF均已实际读完。

SS本人此前完整读最终review299、delivery228、guard64，实际接受全部范围且0异议、0必改、0blocker、0patch；其终核时间为07:33:32.988955 UTC。RS完整票覆盖DGN1–24、全部未编号、四作者件、全部来源及原law/限序。DGN全链仅1张完整非作者票，作者接收和root采用各新增0票，祖先新增0票。私有形成及旧交叉审查角色依最终原记录保留。

## 实际采用的数学范围

旧PSR31的plus-pin恒等式与GHS符号适用于重复标记及pin处常数。将源点作为pin并保持非负source/source交叉，得同一完整初始观察三张量范数 \(T_0\ge4\sum_{x,y}w_xw_yH_{xy}^3\ge4S^3/W^4\)。将观察点作为pin，得 \(T_0\ge4\sum_vq_vF_v^2H_{vv}^2\)。两者约束同一 \(T_0\)，可以取最大值或几何平均；没有把重叠下界相加。

原Gaussian \(w_R(x)=e^{-|x|^2/(2R^2)}\)、无限和 \(\lambda_R\)、\(q=w_R/\lambda_R\) 不改。对 \(G\) 和 \(G^2\) 的正定Gaussian卷积上下包络给 \(\lambda w\le F\le\lambda\)、\(Bw\le G^2*w\le B\)、完整观察谱帽 \(\rho\le1\)。令 \(W_p=\sum_xw_x^p\)，则
\[
T_{0,R}\ge4\lambda_R^3W_3^3/W_1^4,\qquad
T_{0,R}\ge4B_R^2W_5/\lambda_R,\qquad
T_{0,R}\ge c_R\lambda_RB_R,\quad
c_R=4W_3^{3/2}W_5^{1/2}/W_1^2\ge c_*>0.
\]
最后常数对所有实 \(R>0\) 一致，不假设临界指数。每个诱导参考域的 \(F_A\le\lambda,\rho_A\le1,a_A^2\le B/\lambda\)，故两项物理port系数合计不超过 \(2/c_*\)。这是原格点完整零场normalizer的确定性支付，不是临界非高斯幅度下界。

固定 \(R\) 后，先源截断，再自由盒有限维过限，再去Gaussian源尾，并以显式可求和三重cumulant平方上界作支配收敛。得到完整 \(T_{0,R,H}\to T_{0,R}\)，不声称张量单调；充分大盒的阈值依赖 \(R\)，其中所有参考域/port系数同时不超过 \(4/c_*\)。没有交换尺度与体积，也没有构造无限current/Pi0。

另一个明确有限类是两个相同顶点传递铁磁块，以唯一弱边 \(\varepsilon\le1/4\) 连接，\(w=1,q=1/[(1+\varepsilon)\chi]\)。块边缘不变；同块条件完整源为 \(X_A+\varepsilon\chi\sigma_u\)。all-A与all-B有序三标记支持互不重叠，因此完整 \(T_0\ge8\chi B/(1+\varepsilon)^3\)，实际桥系数 \(\Gamma\le(1+\varepsilon)/4\le5/16\)。这一步允许port观察率趋零。完整图增长示例只是有限类的解析例证，不是三维临界模型替身。

将该有限类系数代入已闭合ABT，采用其完整实际balanced-sector费用、512/800常数、三个有序singleton位置及SCT源现场碰撞补偿。小时间改进只减少二次桥驱动的时间阶；四次桥项和源碰撞未消失。原根/源混合、两个完整整数current及外部因子、一次 \(g\)、完整 \(T_0\)、共同实际 \(p^{-3}\)、ZZ/ZY/YZ/YY合并核及balanced/unbalanced非正交性保持。

## 来源、边界及保存

Root本轮新鲜仅重读PSR360–405和475–520（83f5e5），加上root自身历史完整审查；新鲜范围不冒充新全文。ABT九核心1,747 LF为第48批root实际全读历史，本轮另读main65–190（b7678d）。RS实际原文GHS/DSS窄读及其PSR/PC/SFA/RP/SCT读深不转移给root；SS的来源账与后来的MGT intake也不回填DGN。两当前OR私有native形成及root私有Hessian形成均排除；DGN作者最终绑定的旧形成记录只能作raw custody，root未作其正文语义采用。字节核验不等于阅读或独立证明。

原立方格点的多接口分解、完整移动/有符号张量、3+1及4+0补 sector与交叉、完整 \(M_1\)、单独逆 \(g\) 控制和无限完整current/output过限仍OPEN。本结果不支付SFA另一个 \(R^3B/\lambda^2\) 费用。正归一化第四幅度、唯一全实mesh非高斯分布场及全部Schwartz矩、OS和完整共形目标均未解决。

本采用写成后须实际完整自读与末核，随后才能记录闭合。所有旧冻结字节不改；仅本unit后续自然批次发表。只使用自写uv文字/JSON/hash行政步骤，无数学程序、CAS、模拟/枚举、外来helper、GitCLI或AGENTS2正文；不预签发表。
