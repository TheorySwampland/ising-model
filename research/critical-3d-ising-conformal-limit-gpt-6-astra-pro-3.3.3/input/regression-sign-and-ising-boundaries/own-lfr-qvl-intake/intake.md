# LFR / QVL：实际同源矩预算与 proper Q 普通方差接入

2026-10-09 UTC，Ising 3.3.3。接入者 foundation_audit。本包是固定远端版本的完整正文接入与接口比较，**零新增独立审稿票**；不改任何并发原文、旧包或仓库。原始非高斯共形问题仍 OPEN。以下 QVL 是正文自身缩写，对应任务中的 VQ。

## 1. 本轮真实来源与范围

实际 GET 固定在 632d3f605c360a20b414d7b67dc3151c57e766d4，真 tree 360e87d085e0b42a38bc40d5496a8d487b38c7d8。使用 root 已实际取得的 iic-regression-preparation-parent.json 作 commit/tree/path 绑定，另对指定十二个文件逐一执行本轮 GitHub fixed-ref GET；不把默认分支或本地 repo 字节冒作这次取得。

| 已全文读的 canonical 对象 | LF | 远端 blob |
|---|---:|---|
| LFR 主稿 | 243 | b6228d64033604b2784212071e0da7997999467b |
| LFR 完整审稿 | 153 | bfb389deff5f778426f05d61b2c40d161523b8e0 |
| QVL 主稿 | 283 | 92af75752b294649c1f3054d5feccca2a93c0e18 |
| QVL 完整审稿 | 124 | c415b983e0ea8c2d0ed2e74e1c2ab47b619851ac |
| LFR 报告 / 来源审计 | 138 / 25 | ec59246c… / d0a648a8… |
| QVL 报告 / 来源审计 | 158 / 29 | 8f67abe2… / 52ccc216… |

合计 **1153 LF** 全文。四个较大 JSON 仅按 canonical_maps、身份/角色/阅读范围、定理范围和原串对象作语义投影读取，不声称全文语义阅读全部嵌套来源。保存十二份 GET 返回和十二份精确原串，按实际 inserted_exact / UTF-16 offset 对四个 canonical 数学正文作可逆导航检查；八个内嵌冻结原件逐字提取核验，不猜原串、不修改 canonical。

LFR 新作者为 retained_profile_continuation，完整非作者审者 native_query_intake；QVL 新作者 native_query_intake，完整非作者审者 review_native_initial_cost。两份实际审稿均 PASS、零必修。正文“待审”状态是冻结时历史，后续采用状态由审稿/报告给出。别支 NI 收到 LFR 未冻概要的披露按原账保留，不能仅据名称与本线程 agent 自动合并身份；那也不构成 QVL 预读。

接入者是 AE/NQ/BW 作者、NC 共同作者及 FUI/SX/RM-v2/RS 的既有完整审者，未参与此次 LFR/QVL 推导或独审。旧角色不转成新票。本轮不继承并发作者/审者的深层 LOM/DSS、RC/XC/KS/MC/FT 阅读，只按本轮实际全文正文核接口；相关旧阅读另记 retained。没有做这些祖先的新完整独审。

## 2. LFR 的无对数 signed spin/noise 四阶界

有限零场铁磁模型里，旧 LOM 从 DSS 的任意实场逐项协方差最大值推出
\[
\kappa_4(A,A,\sigma_i,\sigma_j)\le0
\]
对任意实线性 \(A\) 及重复物理标记成立。LFR1保留旧来源，未从固定 entrywise 比较直接推出 Loewner 顺序，也未把该符号推广到任意观察后混合外场。

对同一个实际自旋和独立 Gaussian 噪声 \(D=a\cdot\sigma+c\cdot N=P-M\)，正负系数拆分后，LFR4–6给
\[
ED^4\le6v A_{\rm split}\le6v B_{\rm abs},\qquad
v=ED^2,\quad
B_{\rm abs}=|a|^\top G|a|+\|c\|^2
=v+4a_+^\top Ga_- .
\]
理由是 \(ED^2P^2\le3v\,EP^2\) 及对应的 \(M\) 界，再乘 \(D^2\le2(P^2+M^2)\)。噪声联合四累积量全为零，不需要 \(D,P,M\) 互相独立。这个混合矩步骤是新增内容；它不假定回归系数非负，也不支付 RS3。

在原无限临界自由态、完整 Gaussian \(w_R\)、原 \(V,\lambda,q=w/\lambda\) 和同一个确定记录 \(Z_I=\sqrt{tq}\sigma+N\) 下，
\[
D=L^{\rm full}-L^{\rm in}=P_{\operatorname{lin}(Z_I)}X_o,\quad
ED^2\le r_IV,\quad
\Theta_I=\max\{1,H_I/c_\beta\},\quad
H_I=\sup_{i\in I}\sum_{j\in I}G_{ij}.
\]
旧 checkerboard floor 与行和比较给 \(B_{\rm abs}\le\Theta_I ED^2\)。LFR12于是支付
\[
\sup_{t<\infty} ED^4/V^2\le6\Theta_I r_I^2 .
\]
它去掉 FUI/BW/FWQ 空间预算的 \(\log(e\Theta_I)\)，是无缺陷假设、每个实际实尺度的矩界；可数 \(I\) 的空间使用仍需 \(H_I<\infty\)。

另有一个既有接口的直接代入，**不另立新定理或审票**：FUI8–10和SX12–15对同一实际 signed 遗漏目标给 \(B_{\rm abs}\le rV(1+t)\)，有限行和时又给 \(B_{\rm abs}\le\Theta_IrV\)，且 \(ED^2\le rV\)。代入已发表 LFR5得
\[
ED^4/V^2\le6r^2\min\{1+t,\Theta_I\}. \tag{LI}
\]
signed 的 \(r=EB_o^2/V\) 是实际方差，不偷换为正绝对包络。信号/噪声系数直接满足 \(B_{\rm abs}\le t(t+1)\|b\|^2\le rV(1+t)\)，所以不是只把一个 MGF proxy 当成 \(B_{\rm abs}\) 上界。固定 \(R,t\) 的 \(\ell^1\) spin / \(\ell^2\) noise 完成与 SX/LFR 相同。这同步改善旧强度及 signed 空间预算，但仍保留增长因子；没有仅由 \(r\to0\) 推出全强度 UI。

后验随机平方则严格保留原 NQ 的同一 SQ、指定 \(R=\lfloor n/16\rfloor\)、原 \(\delta_R=-\kappa_4(X)/(2V^2)\to0\) 假设。LFR16在 \(r_I\le\epsilon_R\to0,\ 6\Theta_Ir_I^2\le\zeta_R\to0\) 下给
\[
\sup E|Q_{t,I}-[(L^{\rm full}_{t,I})^2-p^{\rm full}_{t,I}]|^2/V^2
\le2a_R(\epsilon_R)+64\ell_*\sqrt{\zeta_R}+4\zeta_R\to0.
\]
没有构造 collapse 分支。SX的signed后验合成还要保留SWQ支撑源合同及 \(\theta=\min(r_{\rm abs},r+2\delta/3)\) 误差；(LI)只替换投影四阶预算，不删除mixed源项。

## 3. 窗口比较与 RS 边界

LFR18–20的向上取整立方窗 \(\lceil R\sqrt{2\log R+\omega_R}\rceil\)、任意预定 \(\omega_R\to\infty\)，是正确充分类，却不是相对所有旧 BW 几何的更小阈值。较晚 QVL 报告 §8和来源审计已明确补记：BW17双槽尾比较及BW18–20早已支付任意固定 \(A>1\) 的 \(R\sqrt{A\log(e+R)}\) 球窗、外层有界倍率和非径向加点。SX20–23还保留该尺度并允许指定dyadic远端可数观察子集。旧范围不能被LFR较粗的单槽窗口例子抹掉。

LFR能改善相同几何的充分矩预算，但仍保留真实抵消成本 \(a_+^\top Ga_-\)。RS的条件 inverse-M 路线若成立，会给正遗漏源 \(ED^4\le3(ED^2)^2\)，没有强度/行和代价；LFR没有证明或反驳那个符号前提。P5只是五总顶点真实 Ising 结论，不是LFR/QVL前提，也不应用于无限 cubic 窗口。本接入开始时P5待审，冻结前收到NI完整独审PASS/零必改的通知；此消息不算本轮对该审稿正文的新完整阅读。

## 4. QVL：proper 四源 Q 的普通方差损失

这里 \(\delta=(3-c)/2,\ c=EX^4/V^2\)。三个法则严格不同：\(\mu\)是一对源加真空；\(P_{\rm phys}\)是两独立pair先验配两条pair-source流；proper \(Q\) 的四有序物理标记先验为 \(w_aw_bw_xw_yg(abxy)/(cV^2)\)，实际两流源是 \((abxy,\varnothing)\)。所有重复根保留，只有边界模二化。

有限图上，\(K_*\)是全部四物理根的完整总流分量之并，\(\ell(S)=1-V_w(G\setminus S)/V\)，\(s_2=E_\mu\ell(C)^2\)，\(e_1=E_\mu[D_{G\setminus C}(w)/(2V^2)]\)。QVL12精确为
\[
cE_Q\ell(K_*)=4\delta-3s_2+2e_1,\qquad
\delta/c\le E_Q\ell(K_*)\le
\mathcal B(\delta):=\min\{1,3(2\delta-\delta^2)/c\}\le6\delta/c.
\]
XC三配对身份在四物理标记加总整数流的色盲空间成立；\(\ell(K_*)\)正是颜色无关、标记置换不变的函数，故RC的两个pair分量损失/meeting项可代入。没有对颜色特定的NS历史直接switch，余图源系数及分母仍是原 \(w,V\)，未用未证的删图四累积量单调性。

原 proper Q 下 nominal 源仍从 \((ab,\varnothing)\) 起步，实际源为 \((abxy,\varnothing)\)。原NS每条查询边接触 \(K_a\cup K_b\subset K_*\)，所以对实际删边图 \(H_k\) 有
\[
E_Q\sum_{k<T}\frac{V_w(H_k)-V_w(H_{k+1})}{V}
\le\mathcal B(\delta). \tag{VQI}
\]
\(T\)排除target-separating query的答案；更早停止及 \([0,1]\) 掩码由非负增量支配。完整根并的有限下界不是查询损失下界，不能制造正缺陷。

临界无限体积只经过有限源/有限horizon、真实自由外盒、固定实尺度恢复完整 \(\ell^1\) 源、最后增horizon，传递(VQI)上界。局部emergency majorant避免把target separation当cylinder事件；完整Q cutoff重叠严格为 \(EX_{\rm cut}^4/EX^4\)，损失函数另有统一截断误差。没有传递无限完整 \(K_*\) 精确等式、假设有限寿命，或为任意无限终末孔洞指定唯一自由律。每个实际 \(R>0\) 完整Gaussian可用，无需SQ；在任何真正给定的 \(\delta_R\to0\) 家族，普通查询损失便趋零。

## 5. RM / PCC / NC：共同法则与不同被控量

RM-v2和QVL用相同proper \(cV^2\) 法则及原四根流；RM12–13控制 \(M_w/\lambda\) 二阶矩和加权clock尾，QVL控制普通 \(V_w\) 删边损失，不能互相重命名。尤其 **RM-v2 §6使用 \(\delta_R^{RM}=3-c\)，PCC/QVL使用 \(\delta_R=(3-c)/2\)**；比较RM23/24必须写 \(\delta_R^{RM}=2\delta_R\)。

PCC空间逃逸经RM给 \(U/\lambda\) 的collapse条件tightness，以及仍带 \(\lambda(1+R)\)、\(w/(1+C)\) 的高core费用。QVL没有消掉这些归一化或支付原KL、反源势、绝对occupation。NC/NQ控制同一未删原态的确定Gaussian记录下后验；QVL是随机原NS删图的普通自由协方差损失，观察窗口和条件场不能等同。

QVL20–23复用旧MC/FT按源质量继承颜色的嵌套FK耦合。先抽整个Q record，上侧是与该record独立的原自由自旋，下侧是每个实际有限删边图上**新抽的自由自旋**。对有限 \(|f_j|\le A_jw\) 族，归一化向量有
\[
W_2^2\le\Big(\sum_j A_j^2\Big)\mathcal B(\delta),
\]
并给bounded record test与Lipschitz函数的 \(O(\sqrt{\mathcal B})\) 因子化误差。这不是先前current条件自旋的恢复，不把parity kernel response变成实测odd spin，不给capacity到loss的反向界。仍缺合法正终末奇试探或同law容量转换；原正幅度、固定纯幂和完整非Gaussian共形结论未成立。

## 6. 接入结论与执行边界

后续矩工作应使用LFR无对数预算及其旧接口直接代入，避免重做已付正负拆分；原RS符号问题仍有独立价值。后续native工作应使用(VQI)这个实际Q普通方差上界，保留fresh-field与query-conditional-field区别，集中研究可检验的同法则反向支付，不能把loss小性直接当odd响应小性。

本轮无新数学审票、无数学程序、无枚举、无received-helper执行，不读Forum/AGENTS2。一次新包apply_patch结尾组装失败后仅按已保存GET响应重新保存；一次含Markdown反引号的工具编排语法失败在执行前退出。均未改远端或既有包。自写uv元数据只做JSON投影、字节/导航/路径绑定和冻结，不运行收到的helper。精确读取范围及身份另列。
