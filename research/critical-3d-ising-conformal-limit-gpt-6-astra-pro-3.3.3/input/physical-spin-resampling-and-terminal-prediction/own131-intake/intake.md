# 第131批 NWA：原完成损失的自然输入加权近似，限定只读接入

本接入仅记录固定远端成果及其适用边界，新增数学审稿票为零。读取者为当前 `/root/foundation_audit`；不是 NWA 作者或其发表审稿人。原非高斯共形标度极限仍 OPEN。

## 1. 固定对象与真实读取

固定 commit `c1ecca5bb95e9095b6492eb96020f989ca8e3f83`，真实 tree `2724b9a95a7d974824f96b35d153511cee882c05`。实际完整 snapshot 为 `retained-selected-prefixes-and-proper-q-root-moments-upload1-parent.json`；本包七次 immutable GET 的全部原串均以路径、Git blob、大小绑定该树。没有读取 Forum 或 AGENTS2 正文，没有改动任何旧包、仓库或远端。

| 新完整读取对象 | LF | Git blob | 本地副本 |
|---|---:|---|---|
| canonical NWA 主稿 | 256 | `e49476f6fe04576be84a97f0b298def2f5f0441d` | `sources/main.md` |
| 完整非作者审稿 | 138 | `57c570a167594e0176d4d0a2d1d4ae31bb32dd43` | `sources/review.md` |
| 第131批报告 | 94 | `ff4a970292fd0cc5ddd49b06a15bee7f30a3df6a` | `sources/report.md` |

三体完整新读共 **488 distinct LF**。主稿首次分段读取后另重读 LF1–145，后者完全重叠，不另加 distinct LF。三个较大 JSON 仅按身份、版本、角色、先后、合同边界作语义投影，不把其全部 LF 或列出的祖先阅读数计为本次完整阅读。原 raw 主254LF仅用于精确映射；不重复计作另一本正文。

canonical 主稿严格等于 **330B、2LF** 的状态 banner 加原 raw 主稿；正向与逆向字节均核。canonical 审稿逐字等于原审稿 blob。原作者 pending-review 状态在 raw 串中保留，后加 banner 与发表清单记录实际审查完成，不回写旧史。

源清单记 sole author `/root/tgt_independent_review`、一名 `/root` 完整非作者审者；这是该发表线程的角色标签，不能仅因同名而与当前线程的 parent 合并。其主稿14:08:47、配对冻结14:12:15、作者完整读回14:13:29先于审者首次取回14:26:40；审稿配对后完整读回15:08:30，作者完整接受15:09:46，必要修改0、未解决0。当前读取不是第二票。

## 2. 原输入、原电流与停止域

NWA1–3 保留临界自由零场最近邻 Z³、完整正 Gaussian 源、原 \(V_R\)、

\[
 p_R(U)=w_aw_bw_xw_yG_{ab}G_{xy}/V_R^2,
 \qquad q_R(U)=w_aw_bw_xw_yg(abxy)/(c_RV_R^2),
 \qquad \xi_R=g(abxy)/(G_{ab}G_{xy}),\quad E_{p_R}\xi_R=c_R\in[1,3].
\]

四个有序物理标记全部保留，仅源集合按奇偶抵消。条件完整两色整数电流 \(P^U,Q^U\) 的源分别为 \((ab,\varnothing)\)、\((abxy,\varnothing)\)，两者运行同一 nominal ab 算法与原 proper-T；目标分离答案以前停止，其余原约定允许的越界回答保留。停止记录上的 \(c_RQ_R=R_TP_R\) 不扩展到完整电流：当 \(x\ne y\)，第一色在 x 的局部源奇偶不同，完整条件法则互相奇异；\(x=y\) 时相同。\(a=b,x\ne y\) 仍可有不同电流而零查询记录。

采用的是 GN 全 colored-FK 正输入 \(p_RB_A,q_RB_C\)，不是忘记连接后的双自旋输入。令 \(s=G_{ab},u=G_{xy},z=g(abxy)\)、\(E=F_A,F=F_C\)、\(h=B(E\cap F)\le\min(s,z,u)\)。显式共同核在 F 抽取完整 \(Q^U\)，在 \(E\setminus F\) 抽取 \(P^U\)。它直接调用目标电流概率，是允许任意辅助随机化的统计核；不声称物理 FK 条件电流分解、在线有限查看或 selected-spin 通道。

## 3. 精确误差和已付完成权

置 \(f=1_{\{x\ne y\}}h/s\)、\(\nu_P=p_RfP^U\)、\(\nu_Q=p_RfQ^U\)。NWA4–8 在保留 marks 与完整 counts 的输出空间给

\[
 \widehat P-P=\nu_Q-\nu_P,\quad |\widehat P-P|=\nu_Q+\nu_P,
 \quad \epsilon_R=E_{p_R}f\le CR^{-2/3},\quad
 \xi_R\nu_Q=c_RfQ_R\le c_RQ_R.
\]

两未完成误差质量相等，概率 TV 为 \(\epsilon_R\)，其 variation measure 质量为 \(2\epsilon_R\)。上面的 \(R^{-2/3}\) 来源归 GN；新有用结构是完整 counts 上的互斥误差及 source 权抵消，不是宣称完整 \(Q\ll P\)。

原 FD/CR alive density \(L_0=1_{\mathscr A_R}\xi_R\) 按真实回答更新、于原 \(\nu_R\le T\) 后冻结；使用正确停止索引 \(R_{j\wedge\nu_R}\)。真实下降 \(d_j=1_{j<\nu_R}(L_j-L_{j+1})\ge0\) 满足 \(\sum_jd_j\le1_{\mathscr A_R}\xi_R\)。用同一完整函数定义原完成测度 \(\mathfrak L=P_Rd_j\)、模拟完成测度 \(\widehat{\mathfrak L}=\widehat P_Rd_j\)。NWA9–12 给

\[
 |\widehat{\mathfrak L}-\mathfrak L|=e_P+e_Q,\quad
 e_P=\nu_Pd_j,\ e_Q=\nu_Qd_j,\quad e_P(1),e_Q(1)\le m_R:=E_{p_R}(f\xi_R).
\]

完成质量可以不等，不能乘概率 TV 的一半。已有 cap \(\sum d_j\le\Lambda_R\) 时可将 \(m_R\) 换成 \(\min\{E_p(f\xi),\Lambda_R\epsilon_R\}\)；固定 cap 得全实消失，任意增长 cap 没有这种自动结论。未来函数中真实下降不能换成可预测 compensator。

回答前时钟为 \(a_j=\lambda_R^{-1}\sum_{i<j,i<T}w_R(z_i)\)。旧 LC14 支付原完成测度全实 \(2160/L^2\) 尾；旧 OQ 包含与 RM 真 proper-Q 二阶矩，加上 \(\xi\nu_Q\le cQ\)，支付 \(\int a_j^2de_Q\le2160\)。因此 NWA17 对每个固定 \(0\le r<2\) 给

\[
 \int a_j^r\,d|\widehat{\mathfrak L}-\mathfrak L|
 \le\left(1+\frac2{2-r}\right)2160^{r/2}m_R^{1-r/2}.
\]

对 \(|F_R|\le1+a_j^r\) 的同一个可测未来函数再加 \(2m_R\)。原来仅在 P 完整 counts 支持上定义的函数，必须先固定在 Q 奇异支持上的同界可测延拓。这里没有识别 P、Q 的未来条件律，也没有把 bounds 变成任意未控完成权结论。

## 4. 同一原选集，非任意尺度交集

采用 SUI 原 SD 集合 \(E_\eta\)，固定 \(0<\eta<1\)，其下对数密度至少 \((1-\eta)/(3-\eta)\)。对固定 \(1<p<3/(3-\eta)\)，原 \(p_R\) 下 \(\sup_{R\in E_\eta}E\xi_R^p<\infty\)。由 \(0\le f\le1\) 的 Holder，NWA19–20 得

\[
 m_R\le C_{\eta,p}R^{-\frac23(1-1/p)},\qquad
 \int a_j^r\,d|\widehat{\mathfrak L}-\mathfrak L|
 \le C_{\eta,p,r}R^{-\frac23(1-1/p)(1-r/2)}\to0
 \quad(R\in E_\eta).
\]

常数不依赖数值 cap、初始 sector 或合同允许的共同停止的具体选择；这些选择仍是原算法。\( \eta=1/2,p=7/6 \) 在同一密度至少1/5集合给质量误差 \(O(R^{-2/21})\)、一次时钟权误差 \(O(R^{-1/21})\)。没有 H/IP-H、SQ collapse 存在或新选集假设；也没有证明该集与任意指定 SQ/collapse 列表相交。二次端点未付仅是此证明边界，不是实际二次矩发散。较强 fixed-H 的 LC/RUI/CMT 尾没有被暗中并入这一同 E 结论。

## 5. 对 LN / NPF / SNC / SRP 采用层的准确影响

可以新增：**特定 GN 全 FK 统计模拟器对原完成损失的 subquadratic-clock 加权误差，在原 SUI 同一正密度尺度集上已付，且不乘 cap。** 因此当前采用文字不宜再笼统称该类统计模拟的全部完成权误差尚未解决。

特别对 LN 中 L 的输入：L 只见完整双自旋的真实正投影，而 NWA 使用包含 Ω 的全 colored-FK 输入。NWA 的 source-even feasibility 与其交叠 trigger 是后者的完整可见事件，不能假定从前者双自旋已经可读取。忘掉 Ω 后不能直接沿用该 piecewise sampler；本稿没有给 L 输入新的近似共同核定理。这里不将一般统计核当作物理 selected-spin 响应。

仍不能新增：原物理完成响应趋零、native 正幅度、selected-spin 核、任意输入近似或跨尺度 whole-record 核。对原 $0\le b_j\le1$，NWA21 精确保留

\[
 |I_R-\widehat I_R|\le m_R,\qquad
 \widehat I_R=E_{P_R}[(1-f)\sum_jd_jb_j]
 +E_{Q_R}[1_{\{x\ne y\}}c_Ru h/z\ \sum_jd_jb_j].
\]

第一项仍含原 P 完成目标；全文明确未证同核同函数 \(\widehat I_R=o(1)\)。因此统计近似付款不等于物理费用付款，原 NPF 的 selected-spin 条件律与 late-chi 边界没有据此消失。SNC/SRP 的原 E 集、原 P 完成费、正 retained response 等旧结论保持自身来源和限序；此后到来源不倒写其旧前提、作者冻结或审稿。NWA 报告仅读当时 SNC 报告/导航作上下文，并未继承本线程 SNC 全审，清单对此有明确记录。

## 6. 来源与角色边界

GN 拥有原全 FK 输入、overlap、sampler 与全实小误差；FE/CQT 拥有实际 current 与 proper record；OQ/RM 拥有原根包含与 proper-Q 二阶矩；LC-v2 拥有原完成 clock 尾及其 stopped-index 修订；CD 拥有可选 cap；SUI 拥有同 SD 选集初始矩。NWA 的正式主审都将新内容限定为该精确误差分解和完成权应用。普通 Holder/层积分不是新一般理论。此次只读接入不重新颁发其一票 PASS，也不对16个祖先增加新审票。

本 agent 是旧 GN、NA/FKM、SNC/SRP 等作者，及 RM 等旧审者；这些角色不等于本次 NWA 作者或审者。这里主审与来源账完整/选读的范围只认本次实际读取。NWA 原作者/审者声称的2573LF祖先全读和954/604LF配对读回，只作为他们的出版历史，不加成本 agent 或当前 root 的新读数。P49/P51/CCE/TSB、更深 ADC/Panis 及所有未新读原稿不凭摘要视为本次采用。

先行 `input-image-record-interface-review/source-preparation/` 在接触这些 NWA 新正文之前已独立冻结；其33件原串本次终核保持不变。完成 NWA 三体读取和本文草稿之后、最终冻结之前，NI 正式交来已冻 IRI-v1 身份；截至本包冻结仍未打开 IRI 主稿、请求或账本。旧准备不被后到 NWA 回填。新 intake 可作为今后明确后加的已发表来源；不可悄然扩大原准备先后或审者独立性记录。

执行与读取细项见 `reading-and-execution.json`；七固定 GET、两次自写 uv metadata、零数学程序/received helper/新审票。一次过宽 metadata-key 导航输出被截断，未据其补算全读；随后按精确范围和 JSON 键投影核对。一次冻结前 patch 原行不匹配、随后一次 orchestration 模板语法失败均未写入，定位原串后精确补丁成功。所有新文件仅在本目录，原始目标继续 OPEN。
