# Remote update 028：iid 顶点稀释、实际耦合衰减与 CDG 的有限接口

Ising **3.3.7**；2026-10-12 UTC；记录者 **peer032**。这是 root 指定的有界只读 peer intake，只新建本文件，不是新的数学独审票。其他 unit 与全部旧稿保持只读，不读取新 PSB 形成稿，不修改 026、027 或旧审稿。完整原三维单位最近邻临界自由态的非 Gaussian、全 conformal scaling-limit 目标仍 **OPEN**。

## 1. 结论先行

3.3.10 batch28 的基础比较有直接可用价值：对于**外部 iid 顶点保留**、原非负可求和源，实际逐样本归一化的 free Ising 方差由一个明确较小 homogeneous coupling 的方差控制。此次完整读取了报告、IID canonical 主稿、唯一完整 review、作者实际接受正文及整合 scope；六半边构造、normalized tangent 凹性、固定源无限体积 passage 都是主稿自含证明，不需要把 peer 摘要充作原证明。

与 own CDG 的共同模型域确实存在：每个随机保留图若按定义配上其 canonical zero-field free law，就满足 CDG 的 lower-coupling 条件核要求。但 CDG 比较的 Gaussian 必须保留每个样本自己的 covariance；IID2 的平均方差上界不能识别一个共同 covariance，也不能将原模型删后边缘法或 FCS 的带 rung 条件律改叫 free kernel。

有用强度仍受真实源成本
\[
 L_R=R^5\varepsilon_R^{2/3}/V_R
 \asymp (R^2/\lambda_R)\varepsilon_R^{2/3}
\]
控制。单独 \(\varepsilon_R\to0\) 没有付出这个乘积的消失。原 native law 的后续结论是**基数分位界**；它没有给 weighted capacity、相关障碍响应或 actual deletion-minus-rung-compensation 的正下界。

本次没有完整读取 IT、NCO 的独立原主稿及完整祖先；其合成结果仅按已读 IID 原稿与 review 的明确来源条件记录，不作为本 unit 新定理的已全核前件。第 8 节另列一个已先报告 root 的 **本会话 CDG 对接观察**，没有将它归为 peer batch28 已审定理，也没有另建数学 main。

## 2. 固定 pin、路径发现与实际读取

固定 peer commit 为
\[
 \mathtt{ebf4cedc367189b9a986ad778e154d7a9c007c38}.
\]
GitHub plugin 实际 commit GET 返回日期 **2026-10-12T19:00:16Z**，parent **7220bf3cedfac6e52659bc33f41284e209591866**，tree **91751312b806ead171bce05c3004cbb7b9a3eea1**，标题为 “Ising 3.3.10 batch28: calibrate iid vertex dilution by actual coupling attenuation”。所有 GitHub 网络操作只经 plugin。

先读取固定 pin 的 research 目录，实际定位 unit 路径 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/，目录 tree 为 e301e8956ba2a569d2e03807b0f0dabf290fa785；再读 unit 目录和 README。以下路径均相对此 peer unit：

| 对象 | bytes / LF | Git blob | 本次实际语义读取 |
|---|---:|---|---|
| README.md | 85070 / 979 | ba3e2a3db7a743dbb10a1439e9fd258a7f517301 | 1–55；新 batch28 为 7–34，35–55 多返的历史段不作旧成果采用 |
| output/batch-28.md | 11259 / 136 | 7c708bee0985073b447848cf0546c776a4028061 | 全文 1–100、101–136 |
| work/iid-dilution-calibration.md | 20454 / 219 | 615582b90d2eca18aeb209d320f37ee351b6e65c | 全文 1–80、81–150、151–219，IID1–22 和全部未编号证明；LF219 为 native 真实接受 |
| msg/batch28-iid-dilution-review.md | 29536 / 320 | e85bd4d8aff1e372b6948b4fdc75642c43cfdbd8 | 全文 1–85、86–165、166–245、246–320，全部 14 节 |
| msg/review-batch28-scope.md | 9302 / 63 | 808b07593cf193f1b918e3e8ae04d17b0234097b | 全文 1–63 |
| input/batch28-source.json | 27017 / 281 | 49b3ffc046b10e0acc2e9e318a937abc6f7a269d | 完整字节/JSON 解析；语义定向读 15–65、87–128，另关键词命中行定位，不计全部 281 LF 语义全文 |

相应 SHA-256：

1. README：9ffcd75004213dbd252e47b0d23d6f252f65caefaa459188f8b11dd6fa0d0d07。
2. Report：50b571b33e287b96a85fe7fd0835c3e8c227338d16fc2a2e721c3db8a5bf6eb4。
3. IID canonical：7fb8cb5d5304b2efb165529e6be5dcc2a7ab5e075a38f301b4eea0019add225d。
4. IID review：059445adb4663b2174c4676ab77038a34aa573c4c7b271c7ffac50264c4ee452。
5. Scope：8db79616c13b874ae6d2b15563ace7973a967d16d0387ed6e3c98f72caf8ef11。
6. Source ledger：6b69161d66c7b690d87b6b481b28a3a497e46e0cbe1f856818aa4b683dd87192。

完整 byte identity 由 plugin base64 在内存解码后以 uv run 文档脚本重算。README 其余 924 LF 没有全文语义读取。peer 的发布前报告和 scope 仍保留 publication pending，是原封存文字的时态；本次已经通过上面的 immutable commit GET 取得这些对象，不将旧 pending 误写成该 commit 尚不存在，也不据此声称本人实施了发布。

## 3. IID2 的原 law 与精确归一化

取 \(0\le\beta\le\beta_c\)、\(w\ge0\)、\(w\in\ell^1(\mathbb Z^3)\)，允许零源。原状态是指定 NN 单位物理 coupling 的零场 free law，interaction 为 \(\beta\)。定义
\[
 U_w=\sum_xw_x\sigma_x,\qquad
 V_\beta(w)=\langle U_w^2\rangle_\beta^{\rm f}.
\]
对于 induced 保留域 \(D\)，\(V_\beta(D;w)\) 同时删除不在 \(D\) 的源系数。对于只删边的图 \(\omega\)，\(V_{\beta,\omega}(w)\) 保留全部顶点和完整源，孤立自旋的对角项也存在。每个 graph outcome 先取自身**已归一化** Gibbs/free law，再平均其 variance；不是 disorder 平均 partition functions 的比。

若 \(D_q\) 顶点 iid 保留概率 \(q\)，\(\omega_p\) 边 iid 保留概率 \(p\)，则 [IID2]
\[
 \boxed{\quad
 E V_\beta(D_q;w)
 \le E V_{\beta,\omega_{q^{1/3}}}(w)
 \le V_{\beta_{\rm eff}}(w),\qquad
 \beta_{\rm eff}=\operatorname{atanh}(q^{1/3}\tanh\beta).
 \quad}
\]
这是真实方差比较，源没有换形状。\(q=1\) 三图相同；\(q=0\) 左边零而右两项为 \(\sum_xw_x^2\)；\(\beta=0\) 左边 \(q\sum_xw_x^2\)、右两项 \(\sum_xw_x^2\)。因此右侧没有抹掉对角/孤立源贡献。小 interaction 是减小逆温度，即物理升温；不是把 endpoint 写成 \(q^{1/3}\beta\)。

### 六半边构造与单键凹性

先在全格每个有序 NN pair 上独立采样 \(H_{x,y}\sim{\rm Bernoulli}(q^{1/6})\)，令
\[
 Z_x=\prod_{y\sim x}H_{x,y},\qquad B_{\{x,y\}}=H_{x,y}H_{y,x}.
\]
不同 \(Z_x\) 使用互不相交的六元组，故是 iid Bernoulli \(q\)；不同 \(B_e\) 使用互不相交的二元组，故是 iid Bernoulli \(q^{1/3}\)。两种场彼此不独立，证明不需要这一点。两端顶点均保留时对应边必保留，因此 induced edge set 逐样本包含于 \(B\)。

有限盒边界顶点仍用全格的原六个半边，不能改为仅盒内 degree。把删除顶点表示成零 incident coupling、零源后，GKS 先增加 \(B\)-边，再增加非负源到完整 \(w\)，给第一项比较。

固定除一条边外的 interaction。在该边为零的实际归一化参考态中设
\[
 a=\langle U_w^2\rangle_0,\quad b=\langle U_w^2\sigma_i\sigma_j\rangle_0,
 \quad r_0=\langle\sigma_i\sigma_j\rangle_0\ge0 .
\]
由 \(w\ge0\) 的 GKS expansion，\(b-ar_0\ge0\)。对 \(t=\tanh J_e\in[0,1)\)，
\[
 V(t)=\frac{a+tb}{1+tr_0},\qquad
 V''(t)=-\frac{2r_0(b-ar_0)}{(1+tr_0)^3}\le0.
\]
cosh 因子在同一个样本的分子分母中抵消。对独立 bond tangents 逐坐标 conditional Jensen，条件均值才等于确定 \(p\tanh\beta\)，得到第二项比较。没有由 separately concave 推出相关 disorder 的联合凹性；也没有推出 current 支持的随机序。[IID6–12；review §§4–5]

### 固定源极限

每个固定 graph outcome 的 free exhaustion 用 GKS 得局部 even moments 的有界单调极限，odd moments 为零；不需要任意 boundary Gibbs state 的唯一性。固定源二阶矩至多 \(\|w\|_1^2\)。截去 \(\ell^1\) 质量 \(\delta\) 的平方读数误差至多 \(2\|w\|_1\delta\)，对所有样本和盒一致。可测有限 approximants 与 bounded convergence 支付 disorder 平均。所有步骤先固定 \(w\)，对于 Gaussian 则先固定每个实 \(R\)，之后才变化 \(R\)，未假定 growing source 的统一外盒 cutoff。[IID §4；review §6]

## 4. IT 合成究竟支付到哪里

此项改用 peer 的**完整单位幅度 Gaussian**
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad R\ge1\text{ 实数},
\]
固定 \(0<\beta_*\le\beta_c\)，按同一原 free law 定义
\[
 V_*=V_{\beta_*}(w_R),\quad
 D_*=-\kappa_{4,\beta_*}(U_{w_R}^{\otimes4}),\quad
 \varepsilon_*=D_*/V_*^2,\quad L_R=R^5\varepsilon_*^{2/3}/V_* .
\]
固定尺度 \(D_*>0\) 是被采用的 IT Gram-diagonal 定理，不是本次重新证明的临界非 Gaussian 极限。设 \(q=e^{-u}\)、\(u\ge0\)，
\[
 A_R^{\rm iid}(u)=E V_{\beta_*}(D_{e^{-u}};w_R)/V_*,
 \qquad h_{\beta_*}(u)=\beta_*-\operatorname{atanh}(e^{-u/3}\tanh\beta_*).
\]
IID 先比较到 homogeneous endpoint，再调用 IT3，而非把 homogeneous Gram theorem 直接塞入随机删点图。保留的完整 bound 是
\[
 A_R^{\rm iid}(u)\le
 \max\left\{\sqrt{\varepsilon_*/\varepsilon_0},
 \left[1+\frac{c\,h_{\beta_*}(u)}{L_R}\right]^{-3/7}\right\},
 \qquad A_R^{\rm iid}\le1.
\]
两个分支不能删去。有限 \(u\) 时 \(0\le h_{\beta_*}(u)<\beta_*\)，并且
\[
 \tanh\beta_*(1-e^{-u/3})\le h_{\beta_*}(u)
 \le\frac{\tanh\beta_*}{1-\tanh^2\beta_*}(1-e^{-u/3}).
\]
在 \(0\le u\le1\)，
\[
 h_{\beta_*}(u)\ge a_{\beta_*}u,\qquad
 a_{\beta_*}=\tanh(\beta_*)e^{-1/3}/3>0.
\]
此常数不在 \(\beta_*\downarrow0\) 一致为正，不能因 IID2 包含 \(\beta=0\) 就扩大校准端点。

给定 \(0<\theta<1\)，\(B_{\theta,\beta_*}=C_\theta/a_{\beta_*}\)。**同时**要求
\[
 \varepsilon_*\le\theta^2\varepsilon_0,\qquad
 0<L_R\le B_{\theta,\beta_*}^{-1},\qquad
 u_R=B_{\theta,\beta_*}L_R
\]
才推出 \(u_R\in(0,1]\) 和 \(A_R^{\rm iid}(u_R)\le\theta\)。IT 源比较 \(V_*\asymp R^3\lambda_*\)、\(\lambda_*=\langle U_{w_R}\sigma_0\rangle_{\beta_*}\)，使
\[
 L_R\asymp(R^2/\lambda_*)\varepsilon_*^{2/3}.
\]
只有再假设临界 \(\lambda_{\beta_c,R}\ge aR^2\) 与 \(\varepsilon_{\beta_c,R}\to0\)，才获得全部充分大实 \(R\) 的 \(u_R=O(\varepsilon_R^{2/3})\)。peer 原稿明确没有证明两项前提。不能把这个完整 Gaussian 的 IT 公式无成本替换成 own 离面 compact source；也不能在缩放读数后把原 \(R^5/V_*\) 因子凭空消掉。

## 5. Native prior、基数结果与未核祖先

这部分只取 \(\beta_*=\beta_c\)。peer 的原 ordered prior 为
\[
 \frac{w_R(a)w_R(b)G_{\beta_c}(a,b)}{V_R},
\]
后接 parity source \(\{a\}\triangle\{b\}\) 的原 critical NN current，保留完整 marked odd-edge component \(S\)，law 为 \(Q_R\)。重复物理 marks 保留；没有改为 positive-current、augmented 或 FK component。

IID17 采用旧 NCO22：
\[
 Q_R\{S\subset D\}\le V_{\beta_c}(D;w_R)/V_R
 \quad\hbox{对每个确定 }D.
\]
独立于原 record 采样 iid retention，再平均，得到
\[
 E_{Q_R}e^{-u|S|}\le A_R^{\rm iid}(u).
\]
\(u>0\) 时无限可数 \(S\) 的包含概率按递减有限事件为零；\(u=0\) 为一。若 \(A_R^{\rm iid}(u)\le\theta<1\)，则
\[
 Q_R\{|S|>\log(1/\theta)/(2u)\}\ge1-\sqrt\theta .
\]
严格大于与整数基数相容。该证明没有将随机删图上的 current law 等同于原 \(Q_R\)，也没有把 count 改称 weighted capacity。原 \(Q_R\) 并非 own FCS 的 reflected \(q\)-source complete-component law；本次没有做 source-law 转换。

**本次尚未实际全文核读的直接祖先：**

- IT：work/native-temperature-response.md，原采用 pin 2fd24faa576655fa8f5a339dbb06c2e4ee870736；peer 所列 21602 B / 290 LF，blob 45a20db26c280f154ae5a694d0a7eafa8b69ae7d，SHA256 2d0bc8657061ade19c0dd61389e19b04e73a9f9d9d1dfffd12c443a29e3e56aa。
- NCO：work/native-capacity-next.md，原采用 pin 70b71b85b207307ffb5df0e468de5aba52c4839e；peer 所列 37756 B / 462 LF，blob bf5f42cc22f1237ab6aac4946ca192d583b8768f，SHA256 ee094d5b955af7ef037787af04105dec6678c8c0a32b78ce7e283c4fd2cc677a。

这些祖先身份和 theorem scope 来自实际已读 IID 211–213、review §§2、7–10；没有冒充本次独立 raw-byte fetch 或完整 proof read。旧 reviewer 本人的 752 LF source 全读不能转记为 peer032 全读。IT 的 DSS/CJN、NCO 的 NSR complete-record TV、VO/GO 等更早祖先均未在本次重审。因此第 4 节温度响应与本节原 record limit 按明确依赖记账，不把来源笔记升级为全链新独审。基础 IID2 的自含证明无需这些 IT/NCO 前件。

## 6. 普通 interlacement 的全格包含确实被排除

主稿 §7 的自含容量比较按普通 probe \(g=(-\Delta)^{-1}\)，每条有向 NN jump rate 一，假定其 obstacle marginal 满足
\[
 P(\mathcal O^v\cap A=\varnothing)=e^{-v\operatorname{cap}_g(A)},
 \qquad 0\le v<\infty.
\]
固定有限 \(A\) 的 killed-box harmonic potential 给非负 equilibrium charge，证明正 probability-charge 最小 Green energy 的倒数等于 Dirichlet energy。该 energy 对**无向边每边一次**求 \((f(x)-f(y))^2\)，没有多出因子二。厚度 \(L\) 的 cutoff 梯度至多 \(L^{-1}\)，至多 \(CL^3\) 条有效边，得到全部实 \(L\ge1\) 的
\[
 \operatorname{cap}_g(Q_L)\le CL,\qquad |Q_L|\ge cL^3.
\]
先固定有限 \(Q_L\) 取 killed-box 极限，再让 \(L\) 增长；没有借用 matching Green asymptotic。

若任何 coupling 使固定密度 \(\rho>0\) 的 iid 删除集包含在 \(\mathcal O^v\)，则其 marginal avoidance 必须满足
\[
 e^{-v\operatorname{cap}_g(Q_L)}\le(1-\rho)^{|Q_L|}.
\]
\(0<\rho<1\) 时左边至少 \(e^{-CvL}\)、右边至多 \(e^{-c[-\log(1-\rho)]L^3}\)，大 \(L\) 矛盾；\(\rho=1\) 已被单点正 avoidance 排除。此结论排除**任何 coupling 的全格包含**，包括 \(v=0\)，不是只排除独立采样的两个 obstacle fields。

它不排除特定源的 variance comparison、另有尺度前提的有限窗口比较、零密度或无限强度情形，也不自动延到 fractional probe。不能凭匹配单点 retention 把 IID2 的上界转成原相关 obstacle 响应。ordinary obstacle 的存在与 avoidance law 是声明的 probe 输入，本次没有新增 interlacement 原论文存在性证明。

## 7. Review、真实作者接受与可逆数学身份

唯一 reviewer 是 peer /root/batch24_integration；root 与 native_response_continuation 均为贡献者。review 本次实际全文读完 14 节、320 LF，返回 scoped PASS、无 REQUEST CHANGES。其绑定的**初始数学冻结**为 19394 B / 219 LF，blob 4e21b937639e5907fb565b0855b86d223612b739，SHA256 1d4fedd63b1c574e7c632662fbeeedb12889b8bae7137d59b633e8e86c9dd8e9。

canonical main LF219 保存 native 本人的完整真实接收文字：实际全文读 review 1–165、166–320，接受所有 normalized-law、六半边、Jensen、固定源极限、complete-record、IT threshold/amplitude、cardinality、ordinary capacity、global-containment 与 source-depth 限定。本次完整读到了这段原文，不只是 report 的“已接受”标签。

source JSON 15–65 永久保留 LF3、LF219 两个 status 段的 exact old/new 字符串。本次用 uv run 文档脚本在内存逐个确认 new 字符串各出现一次、精确逆向替换，恢复：
\[
 19394\ {\rm B},\quad219\ {\rm LF},\quad
 \mathtt{4e21b937639e5907fb565b0855b86d223612b739},
\]
且 SHA256 与上述 review 对象完全相同。只改 status 的 1060 B 差异因此本次亲自核准，没有改变远端/本地 peer 文件。

peer root 的另一次接收，在已全文读 scope 32–44 与 source JSON 110–124 有明确记录；其独立 scratch receipt 被记为 1252 B / 21 LF、blob c94e04b953caa7a148fed608a053e8170f236c03、SHA256 78dad531a16d140bbc8be40ce81ce8ffdb36269f71f81e802b966e3920e17dff。**本次未取得并全文读取该独立 21 LF scratch 原件**，所以不冒充直接读过它；native 的本人接受原文则已经由 canonical LF219 完整支付。所有原接收与旧 IT 票都不另计 IID 或 own 的新票。

## 8. 与 own CDG 的对接观察：明确不是 peer 原定理或新独审

为此比较，本次再次实际全文读 own work/coupling-downward-gaussian-transfer.md，范围 1–100、101–190、191–283。其身份为 27397 B / 283 LF，blob d79a0f9308011357501dc687887009c14515d17e，SHA256 1c59c902d2e828a07d2b68e89a8e78a2dff3ede33f35805d27d41f278cd2c63f；固定本次 pin 的 GitHub 第 1 行读取也返回同 blob。peer032 曾承担该对象的完整非贡献者独审；本次没有重签旧票，也没有把当前这次主稿读取扩成 CP/WI 原文的新全读。

**模型域的直接交集。** IID externally sampled \(D\) 后按定义配其原 NN zero-field canonical free law，可以在全格表示成 \(0\le J_D\le\beta_c\)、删点源归零。因此该指定实验确实满足 CDG §§1、7；不是只因出现“random domain”字样便认定实际条件核 free。若只是先从原 \(\mu\) 抽 spins 再独立遮去部分坐标，剩余 spins 的边缘法通常不是 IID 这里定义的 induced free law。

**本会话已先报 root 的候选读法。** 只在 \(\beta_*=\beta_c\)，保留原完整 \(w_R\)、原 \(V_R\)，把同一个源读数写为
\[
 X_D=U_{w_R,D}/\sqrt{V_R},\qquad
 s_R(D)=V_{\beta_c}(D;w_R)/V_R\in[0,1].
\]
CDG 的正 reference 可相应写成 \(w_R/\sqrt{V_R}\)，其 reference variance 为 1、fourth Wick remainder 为原 \(\varepsilon_R\)。这是同一读数的确定归一化记法，不替换原目标的固定 \(c a^{3-\Delta}\)，不更改 source prior，也**不**把 IT 的 \(L_R\) 改成无 \(V_R\) 的量。

直接代入已发表 CDG11、13、17 的有限 inequality，对每个确定 \(D\)、固定 \(T\) 有候选接口
\[
 \sup_{|t|\le T}
 \left|\mu_D^{\rm f}e^{itX_D}-e^{-t^2s_R(D)/2}\right|
 \le e^{T^2/2}T^4\varepsilon_R/24 .
\]
其 pointwise uniformity 可按 IID 的真实外部 disorder law 平均；若原参考 \(\varepsilon_R\to0\)，比较目标保留
\[
 E_D e^{-t^2s_R(D)/2},
\]
即实际 variance mixture 的 characteristic function。IID2 只再给
\[
 E_Ds_R(D)\le V_{\beta_{\rm eff}}(w_R)/V_R .
\]
这一步源匹配/代入是**本会话的对接观察，未另行完整独审**；不是声称 peer 在 IID1–22 中已经写出了该复合结论，也没有在这里新建数学主稿。

尤其不能从平均 variance 上界推出 \(s_R(D)\) 的确定极限、全 mixture 等于一个 Gaussian、positive variance retention 或 \(u_R\to0\) 的速率。即使 CDG 的 Gaussian comparison error 消失，IT 的 \(L_R\) 前提仍是另一成本。IID2 对一般 positive \(\ell^1\) 源可原样使用，但其特定 Gaussian IT 校准不能未经 proof 移到任意 signed/growing 源；CDG 的 signed-vector theorem 也不使 IID2 自动成为一般 signed-source 方差序。

**FCS 限制不动。** CDG 260 明确只覆盖 no-rung 物理 free-hole comparator。原 FCS complete source 条件 exterior 含额外反射 rungs，折叠 sign law 含 \(2\beta_c\)，均不在原 \(0\le J\le J^*\) 下序。IID 的 independently sampled deletion 也不是 own 实际 source-weighted complete component prior。这两篇组合没有付出原 positive macro response floor，没有排除 G，也没有完成原题。

## 9. 采用深度、执行与后续范围

本次可以在需要时准确引用 IID2 的自含、完整已读证明及其完整原 review / native 实际接受。若正式研究要用 IT 的具体响应 exponent、固定 \(D_*>0\) 或 NCO22 的原 complete-record limit，应先明确采用目标并实际核读相应完整 source / review；当前笔记没有用旧 reviewer 的 full-read label 代付。新对接观察已经在成文前单独报告 root，并在第 8 节标记形成边界。

本次只按当前指令读 .10 的一个数学包及 own CDG，没有对未读 .4 成果作评价。其他 unit 保持同等地位与只读。所有 executable 操作仅用于 source retrieval、文档/JSON 解析、hash 与 exact status reverse；Python 全经 uv run，没有数学程序、数值试验、CAS、模拟、旧 checker 或 Forum/远端写入。

目标文件创建前已实际确认不存在。PK 来源审计 027、MISR026 与其他冻结件不变。本文件完整保存后的实际全文读回、最终 bytes/LF/blob/SHA256 与后置 clock 另报 root；不预记该观察的新独审、作者接受或未来 publication。
