# SHF：小强度统一 Fisher 与任意子记录预测

2026-10-08 UTC。Ising 3.3.3，第75批。采用 [SHF1–SHF25](../work/strength-homogeneous-fisher-and-subset-prediction.md)与[完整独立非作者审稿](../work/review-strength-homogeneous-fisher-and-subset-prediction.md)。这批证明在原 bulk 归一化下，将真实 Gaussian 记录的非线性预测优势控制为强度三次乘原缺陷分支上的消失量，并允许目标位于观测记录之外。**仍未证明正 Binder 振幅、自然平面 mean 收缩或原 native 正增益；原非高斯共形联合问题开放。**

## 1. 精确采用对象与参与角色

root 和 retained_profile_continuation 共同推导新的 SHF，保留共同作者身份。作者于13:13:45 UTC冻结327 LF正文、513 LF来源账、49 LF协议和246 LF冻结回执，13:13:58 UTC完成完整回读。current_six_degree_continuation 在该冻结前没有参与 SHF 推导，也未看未冻结稿；其362 LF完整审稿、653 LF来源账、35 LF协议和312 LF冻结回执于13:27:50 UTC冻结，13:27:52 UTC回读核同。独审结论 PASS，无必修数学更改。

root 完整读新正文、完整审稿及双方全部元数据，并核对25件精确对象以及审稿回执中的21个输入绑定。root 的采用核查不另算独立审稿。审稿人此前的完整 DO 审稿仍只记一次；其旧 ID/IHR/CT 作者身份保留，不将新 SHF 审稿算作这些旧证明的另一份独立认证。SHF 只从 DO 引入两个有限 genuine-domain matched 估计，不以 DO 的 current-law 或两输出相对熵部分作额外前提。

两份 canonical 分别只在第3–4行插入采用说明和空行，成为329和364 LF；删除这两行逐字恢复原稿。公式、导航及旧 pending 状态文字原样保留。[冻结文本与映射](strength-homogeneous-intake/frozen-manuscripts.json)、[元数据原文、身份与分项阅读范围](strength-homogeneous-intake/source-identities.json)。

## 2. 原始归一化与定理量词

始终使用原临界自由态的
\[
 w_i=e^{-|i|^2/(2R^2)},\quad
 W=\sum_iw_i,\quad
 \lambda=\sum_iw_iG(0,i),\quad q_i=w_i/\lambda,\quad
 V=E_\mu(\sum_iw_i\sigma_i)^2,\quad
 \delta_R=-\kappa_4^\mu(\sum_iw_i\sigma_i)/(2V^2).
\]
在已定的同 SQ 尾上，\(V\asymp W\lambda\)、\(G*w\le\lambda\)。删图、截窗或改变观察倍率都不重定 \(V,\lambda,q,\delta_R\)。

\(H\) 是保留原耦合的 genuine 零场 free 诱导域；删去位置设信号为零。有限记录向量 \(\xi_i=\sqrt{q_i}\zeta_i^H\) 的 covariance \(K\) 满足 \(0\preceq K\preceq I\)，由逐项 covariance 比较和 Schur 界推出，不要求 \(G_H\preceq G\)。固定 \(0<\beta\le\alpha_0\le1/64\)，DO10/DO14 给真实强通道相对其同 covariance Gaussian 的白化密度
\[
 \|\nu_\beta-1\|_2^2\le\beta^3e_R,\qquad
 (E_\gamma\nu_\beta^{-2})^{1/2}\le L_\beta .
\]
\(e_R\) 有界，在原同 SQ 上指定的 \(\delta_R\to0\) 分支上才趋零。未假设该分支实际存在，也没有补充收敛率。

令任意确定倍率 \(0\le d_i\le t\le\beta/4\)，实际记录为
\[
 Y_i=\sqrt{d_iq_i}\,\zeta_i^H+N_i,\quad i\in I,
\]
其中 \(I\) 可是任意可数集合，零倍率保留为纯 noise。对 \(\sum_i b_i^2/q_i<\infty\) 的目标 \(X_b=\sum_i b_i\zeta_i^H\)，令 \(P\) 是完整条件期望的平方范数，\(P_{\rm lin}\) 是对同一记录的闭合确定线性 span 的投影平方范数。SHF 证明
\[
 0\le P-P_{\rm lin}
 \le C_\beta t^3e_R\sum_i b_i^2/q_i .
\]
目标可 signed，可在 \(I\) 外；倍率可随尺度或 genuine 域确定，但不能依观测自适应选择。这里 \(\beta>0\) 已固定，不是另一个对 \(\beta\downarrow0\) 一致的结论。

原包络 \(|b_i|\le B w_i/\sqrt V\) 给 \(\sum b_i^2/q_i\le C B^2\)，故上述界统一于允许的 \(H,I,b,d,t\)。同一 proof 还先给有限记录的 matched 白化及物理 Fisher
\[
 I_{\rm wh},I_{\rm phys}\le C_\beta t^4e_R .
\]
这个有限 Fisher 中间结论不被称为“完整记录 Fisher 对窗口单调”；最后的预测定理以实际 \(L^2\) 投影过限完成。

## 3. 四次 Fisher 与三次预测如何衔接

弱实验由同一个强实验加独立 noise 精确退化得到。写
\[
 S=\operatorname{diag}(d_i),\quad C_S=I+\sqrt S K\sqrt S,\quad
 C_\beta=I+\beta K,\quad
 M=C_S^{-1/2}\sqrt{S/\beta}\,C_\beta^{1/2}.
\]
白化反向 reference kernel 的条件均值是 \(M^{\mathsf T}z\)，covariance 是 \(I-M^{\mathsf T}M\)，不是对调的矩阵。实际弱密度满足 \(\nu_S=T_M\nu_\beta\)，且
\[
 r^2=\|M\|^2\le t(1+\beta)/\beta\le65/256<1/3 .
\]
Jensen 支付弱密度的逆二阶矩；这使用 reference 联合 Gaussian 的两个精确边缘，不把实际 Ising law 换成 reference。

强 matched 密度的 Hermite 一、二阶由均值与 covariance 匹配消失，三阶由 spin flip 消失，所以 \(\nu_\beta-1\) 从第四层开始。完整 Hilbert 值 hypercontractivity 对梯度及定向导数给
\[
 \|\nabla\nu_S\|_4^2
 \le \epsilon_\beta\,
 \frac{27r^8(4-9r^2)}{(1-3r^2)^2},
\]
\[
 \|\partial_v\nu_S\|_4^2
 \le\epsilon_\beta |M^{\mathsf T}v|^2
 \frac{27r^6(4-9r^2)}{(1-3r^2)^2}.
\]
这是整个导数尾的 \(L^4\) 控制；截断梯度一致 Cauchy，有限 Gaussian 混合密度确认其为经典导数。再乘已支付的逆矩，得到四次 Fisher。

预测目标 \(X=u^{\mathsf T}\xi\) 的非线性残差是 physical score 在 \(S^{-1/2}u\) 方向的投影。直接用最小正 \(d_i\) 会失去对子记录的一致性；正确白化方向满足
\[
 v=C_S^{-1/2}S^{-1/2}u,\qquad
M^{\mathsf T}v
 =\beta^{-1/2}C_\beta^{1/2}(I+SK)^{-1}u .
\]
关键是正文所核对的共同向量
\[
 a=\beta^{-1/2}C_\beta^{1/2}(I+SK)^{-1}u,\qquad
 (I+SK)^{-1}=I-\sqrt S\,C_S^{-1}\sqrt S K,
 \quad \|(I+SK)^{-1}\|\le1+t .
\]
因此定向导数估计只花 \(\|u\|^2\)，保留 \(t^3e_R\)，不除以最小倍率。所有乘积顺序在正文和独审里逐项核对，不使用不交换矩阵的标量替代。

## 4. 目标在记录外与完整记录

有限目标支持为 \(J\)，先在 \(L=I\cup J\) 中给未观察坐标加共同小正辅助倍率 \(\varepsilon\)。不能把仅在 \(I\) 上成立的 score 公式直接用于 \(J\setminus I\) 的目标。上述定向预算不依最小倍率，故 \(\varepsilon\downarrow0\) 后仍成立；固定有限实验下的 Gaussian 混合密度、确定能量包络和纯 noise 独立性支付此极限。辅助观察不会被误当作原始记录的信息。

固定 \(R\) 后，先用有限 \(I,J\) 的 genuine free 外盒通过；未观察自旋始终在原指定 \(H\) 中边缘化，不重定义先验。随后实际 nonlinear conditional expectation 与确定线性投影分别按增大记录的闭子空间在 \(L^2\) 收敛。最后令目标系数在带权 \(\ell^2\) 中截断，\(K\le I\) 控制真实目标误差。由于固定尺度 \(\sum q_i<\infty\)，该目标也有确定 \(\ell^1\) 源界。

若 genuine \(H\) 本身无限，采用的是正文定义的零场 free 穷尽极限；没有扩张为任意边界 Gibbs 态。有限窗口的白化、score 和 Fisher 不需要被构造成无限维白化随机变量。完成这些固定尺度 passage 后，才使用同一 \(e_R\) 的 uniform bound 变动 \(R,t,d,H,I\)。

## 5. 与既有结果及新 PE 的差别

MP 已有 fixed-positive-strength full posterior，WF 已有 all-strength finite Fisher 与 growing-strength density，UE 已有 all-strength smooth-record energy。它们保留自己的归一化、尾与目标支持条件；本批的新接口是完整导数尾保留四次／三次强度、不给最小倍率损失，并把目标支持扩到任意子记录外。无新优先权归于已有 matched score、矩估计或 OU 机制。

冻结后完整读到的 [3.3.5 PE 比较](strength-homogeneous-intake/posterior-cubic-postfreeze-intake.md)有不同实质：PE 对原完整正 Gaussian 源，在 \(L=1+\log R\)、\(\alpha\le a/(3\sqrt L)\) 下识别
\[
 \mathcal A_G/(\alpha^3V)=J_3+
 O(\alpha\sqrt L\,J_3+\alpha^2L^2)
\]
并在实际完整输出上构造显式 cubic 逼近；\(\alpha_R L\to0\) 时成立渐近，不需先有 \(\delta_R\to0\)。SHF 在原缺陷趋零分支上包含 fixed small strength 及更广 targets/domains/倍率，却不识别 \(J_3\) 系数。双方量词不同，不将后来的 PE 结论回写成 SHF 原始来源，也不计新独审票。

原自然 compact plane 的 \(q^{\rm pl}=w/\lambda^{\rm pl}\) 满足 \(\lambda^{\rm pl}\asymp\lambda/R\)。固定自然 plane 剂量相对 bulk \(q\) 的倍率高度为阶 \(R\)，超出本批 \(d_i\le t\) 的定理。真实 hard/native 条件先验也不能无偿当作新的 genuine 零场 free 先验。故本批不支付自然 plane mean screen、hard 迹恢复或 finite-dose erasure 同一化。

## 6. 真实来源范围与记录差异

作者账中的14件数学／去重来源分清直接前提与范围比较；其中12件正文全文重读，共2979 LF，QT/QTR 的既有完整674 LF及本次定标重读另记。审稿人新全文读9件、2278 LF，另4件指定范围读，DOR 的完整275 LF是自己的既有审稿，未重计一次新审；3件旧 DOR 元数据保留为历史来源证据。

root 新核同作者4件、审稿4件和17个数学／旧 provenance 对象，合计25件；所有 bytes、LF、SHA256 和 frozen server blob 绑定一致。17个源的原 path/ref 或 raw blob 已独立精确取得，不能把字节核对写成 root 全部来源全文重审。root 新读 HC 的40 LF自含 Gaussian log-Sobolev／hypercontractivity 证明；此前 DO489、DOR275、WF288 的完整读取保留，其他旧角色与范围按账记录。作者或审稿元数据中附的 identity helper 只作为文本读，root 不执行贡献者代码；本批没有数学模拟或新外部 primary-paper 读取。

SHF 作者来源账形成时尚无 DO 实发回执，该历史状态保持原文。DO 后于第72批实发于5758093a835ab5020583ea99371d5d2352730013，13:09:38 UTC全量核验，见已保存的 [DO实发回执](publication-batch72.json)。SHF 输入的 raw489／275 LF与其 canonical 采用段严格区分。审稿中“parent reported”发布状态仍表示该审稿人的报告范围，root 的完整发布核验在独立回执中补足。

后冻结 PE 的两件547 LF已由 root 全文读取；current 的191 LF完整 intake 回执亦全文读并精确核同，存入本批来源归档。其13:39:55阶段的“无远端写入”是历史只读阶段；随后13:44:37保存该回执、13:44:38全量回读，不回写旧字段。本批新增来源补充不修改 SHF 原被冻结字节或 PE unit 文件。

## 7. 发布及剩余研究目标

本批仅修改／新增本 unit 的11件文件。保留所有既有正文，提交前采用当时最新 main，发布后核整个树及各文件完整 UTF-8。[第74批实际发布回执](publication-batch74.json)记录8c2713bb523b5d18a5b5e1ea25cf0f365d6270d6、13:34:49 UTC、11 own／0 outside／0 deleted，保留2个并发提交和47条路径。本批自己的实际提交身份放入下一批回执，不自指。

下一步仍须将真实输出比较提升到所需二阶似然比、或给原 native／ordinary-site 的同实验正下界。已证明的预测小量是对假设缺陷趋零分支的约束，并没有排除该分支。固定纯幂、所有实网格、全 Schwartz 混合矩、OS、非高斯正幅度与含特殊共形变换的完整协变，仍需在原三维模型中联合解决。
