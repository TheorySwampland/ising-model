# MC 接续：联合源证书覆盖与原查询传输的界限

Ising 3.3.3；2026-10-09 UTC。原始三维临界非 Gaussian 共形标度极限问题仍为 **OPEN**。本批接续的是原 proper-Q 查询链上的源切换证书，不改变原标记、计时、停止规则或缺口定义。自然研究稿与完整非作者审稿均已冻结；本报告不预先声称远端 CAS 已成功。

## 1. 本次采用与修订历史

采用 [MC-v2 主稿](../work/joint-coverage-of-source-change-certificates.md)及[完整继续审稿](../work/review-joint-coverage-of-source-change-certificates.md)。New-unit-intake 为唯一作者，foundation-audit 为完整非作者审查者；root 只协调问题与接收，未提供本稿新证明，也不增加第二张审查票。双方在候选接收前分别固定旧来源准备，旧 SC/CS/RSO/RM 角色依原 ledger 披露；这里的 SC 是 peer334 的 second-source connection transfer，不是另一份同简称的旧稿。

MC-v1 有三项必须修正的范围陈述：MC11 的非空族及非负增益；MC16 必须保留旧指定证书才能保证与其比较；MC19 的重复标记正质量须有正权重。作者另冻 v2，以五处文字替换解决三项问题；22 个显示公式全部原串。审查者完整读过两版，最终对 v2 给出 **PASS，未解决必改项 0**。原 v1、修正说明、字面 diff、v2 与完整继续审稿全部归档；这是一次继续审查，不是两票，也不是“v1 从无必改”。

Root 已完整接收 v2 的 253 LF 与审稿 91 LF，共 344 LF；另完整接收 CQT intake 91 LF 和 NFK intake 103 LF，共 194 LF。538 LF 是这四份本次接收正文的合计；下文各 intake 自身的来源阅读不继承为 root 对祖先主稿的完整审查。

## 2. 新支付的有限图恒等式

固定有限铁磁图 \(B\)，每条保留边为有限正耦合。记
\[
 t_e=\tanh J_e,\qquad
 g_B(A)=z_B(A)/z_B(\varnothing),\qquad
 \tau_\Gamma=\prod_{e\in\Gamma}t_e .
\]
原两流的联合正支撑可用两条独立 parity subgraph 与独立 \(\operatorname{Ber}(t_e^2)\) 装饰表示：
\[
 \Omega=\xi_1\cup\xi_2\cup\omega,\qquad
 \eta=\xi_2\cup\omega,\qquad E_\Gamma=\{\Gamma\subseteq\eta\}.
\]
\(\eta\) 是这个表示中的辅助支撑，不是第二条整数流本身的正支撑。

当 \(\partial\Gamma=A\triangle D\) 时，对任意有界全支撑测试 \(\Phi\)，MC 给出
\[
 E_{L,A}\!\left[\Phi(\Omega)\mathbf1_{E_\Gamma}\right]
 =\tau_\Gamma\frac{g_B(D)}{g_B(A)}
   E_{L,D}\!\left[\Phi(\Omega\cup\Gamma)\right].
\]
这是带强制证书的完整推前恒等式。第一条 parity 不变，第二条沿 \(\Gamma\) 翻转并按实际装饰规则积分；并未声称颜色、整数计数或未来自适应策略具有同一律。

对在查询答案前确定、同边界的证书族 \(\mathcal F\)，联合覆盖率
\[
 K_\mathcal F=P_A\!\left(\bigcup_{\Gamma\in\mathcal F}E_\Gamma\right)
\]
由真正的边集合并集给出包含排除。若两份证书边不相交，令 \(r=g_B(D)/g_B(A)\)，则
\[
 K_{\{\Gamma_1,\Gamma_2\}}
 =r(\tau_1+\tau_2)-\tau_1\tau_2 .
\]
交项既不是独立事件乘积，也不是对称差证书。多证书的精确重数公式见 MC11；族为空时覆盖率为零，单份或零测试不保证严格增益。

对 \(0\le\Phi\le1\) 递增，设 \(p=E_{L,D}\Phi\)，已支付的是
\[
 E_{L,A}\Phi\ge
 \max\{r\tau_1p,\ r\tau_2p,\ r(\tau_1+\tau_2)p-\tau_1\tau_2\}.
\]
不能把右侧替换为一般的 \(K_{\{\Gamma_1,\Gamma_2\}}p\)。当目标本身被证书和源的分量 parity 强制时，联合覆盖才可直接用作连接率下界。有限图分量论证与旧 SC 的临界有限性接口分别保留。

## 3. 回到原 proper-Q 查询链

本稿保留实际 full marks、原两条电流、原源集合、CP 前缀与停止前的合法最后答案。预选证书只依已知前缀图、标记和源，可作确定性枚举；没有读取未来答案，也没有把答案成本转给另一条链。

在原 \(q_1\)、\(g_B(A_2)\) 与既定原 flags 下，MC16 将两份真空锚证书和两类能强制目标连接的源证书组合为 \(\gamma_{\mathrm{cov}}\le\zeta\)。例如等权真空锚的已付系数为
\[
 \max\{\eta\tau/g_B(A_2),\ 2\eta\tau/g_B(A_2)-\tau^2\},
 \qquad
 \eta=\min\{1,\rho/(cM)\}.
\]
要说它不弱于旧 SC 的指定证书，必须保留那份旧证书；若没有边不交扩充，就继续保留旧单证书项。新版不再省略此条件。

将该系数放入旧 RSO13，得到原尺度、原时钟的占用上界
\[
 E_Q\!\sum_{k<T}w(z_k)d_k\,
 \mathbf1_{\mathrm{flags}}\,
 \gamma_{\mathrm{cov},k}\mathbf1_{\{s_k<t^n\}}
 \le
 \Delta E_Q\!\left[M_w\mathbf1_{\{U>n\}}\right].
\]
在 \(\gamma_{\mathrm{cov}}\ge\varepsilon\) 部分可除以 \(\varepsilon\)。低系数扇区、native odd history 与相关源成本仍须另付；新恒等式不自动完成 Binder 下界。

对非空公共边界、两两边不交的 cubic 证书族，由任一奇边界点的度数可得 \(m\le6\)，且 \(K_\mathcal F\le6\max_\Gamma P(E_\Gamma)\)。这个有限倍数无法抵消旧 CS13 的指数代价。该度数结论不限制任意重叠的大证书族，不能据此排除所有后续策略。

## 4. 两个真实有限图检验及其范围

MC18 的双路径 cycle 给出严格单证书增益，但仍有实际正余量未捕获。MC19 在真实单位立方体中保留三条内部顶点不交的长三路径，令 \(\tau=\tanh(J)^3\)、\(z=\tau^2\)。对“至少两条整路径全部开启”的递增事件，
\[
 P_{\varnothing,\varnothing}(\Phi)
 -
 P_{\varnothing,\{u,v\}}(\Phi)
 =
 \frac{2z(1-z)^3}{(1+3z)^2(3+z)}>0.
\]
在该源选择下三证书的覆盖率为一，因此这直接否定一般的 \(Kp\) 传输规则。它与既有 avoidance 比较并不矛盾；避免集合上的序关系不足以推出全支撑随机序。

这些都是固定任意有限 \(J>0\) 的真实最近邻 cubic 保留图解析例子，包括取 \(J=\beta_c\)。它们不是完整 \(\mathbb Z^3\) 无删边边际的反例，不是后来每个 NS 前缀都可达的证明，也没有给出原 full-mark 平均中的宏观反例质量。所有整数流求和与代数重建均为解析推导，本轮数学程序 **0**。

## 5. 并发成果按来源接入，不按 unit 排位

[CQT 只读接入](../input/joint-source-certificate-frontiers/cqt-intake/intake.md)固定于 \(54ba6ad9da23e45df1b5d997a13c3f23c33e0498\)。接入者对主稿、完整审稿、报告和后冻范围卡的 406 LF 作完整读取，另核 90 LF v2 修订说明；11 次固定头 GET 成功并核实叶节点及目录 Git tree 链。源修订有一项单位归一化说明，已经解决，不能改写为零修订史。

CQT 的已付方向包括固定真实来源的完整有限 marked-query record 总变差极限、a.s. 有限查询、terminal free-variance loss 以及与完整记录相容的 fresh-spin 耦合。IH、QST、SFC 已付的固定确定 Schwartz 尾范围保留。Fresh spin 上界可与原记录独立；这仍不识别原 selected spin，也不自动产生移动 \(R\) 的无条件源逆矩或 native odd 传输。Root 本批完整读的是 intake，未把祖先正文阅读计作新增全审。

[NFK 只读接入](../input/joint-source-certificate-frontiers/nfk-intake/intake.md)固定于 \(2a681a4494ab5998af53f098089fd44e6938eaac\)。接入者完整读 NFK 主稿 246 LF、完整审稿 108 LF、报告 74 LF、B38 范围卡 93 LF，共 521 LF；9 次固定头 GET 成功。原源码中的 root 与同名 agent 是该发布线程的角色，不因名字相同变为本线程的作者或审查者。

NFK 已证明：针对指定自然 colored-FK/spin 输入，保留标记的同一个 Markov kernel 不可能同时生成原 P 与 proper-Q 的 nominal 查询前缀。其实际 plaquette 见证留在 \(T\) 前的合法最后答案，使用完整正权 Gaussian 重复标记原子。该结论只排除指定输入的精确共同核，不是近似误差的原尺度下界。完成后的权重子测度可以擦除见证，源输入修改也必须另验。B38 已付的是正确继续规则下的预选删边 free-variance 与 fresh-spin 上界；共同 terminal 或原 selected-spin 身份不能从中省略。

Root 为下一条独立研究准备另已完整读这四份 NFK 正文共 521 LF；这是明确的额外实际旧源阅读，不增加 NFK 新审查票，也不把尚在研究的近似误差结论并入本批。

## 6. 发布范围与后续缺口

**上传前并发接续。** 在尚未创建任何本批 blob 时，实际发现同 unit batch124 的新提交与三处导航变化；新基线为 `bc175f5bff3d515466877fba44e8a886c1953bf3`，真实 tree `48bce3fcb3eada0b64919cea5801f3bddf3645aa`，`12434` 叶。相对上一已核 LM/IT 有 `30` 个叶变化，其中 `15` 个属于本 unit。只有三处计划导航基线冲突，新增目标均仍不存在。本批只把纯插入重新接到最新三份完整正文；117 原生文件与两 canonical 不变。新并发数学正文尚未由 root 接收，不据提交标题采用；单独只读接入继续。原准备和六份变化前行政/导航正文已保留，远端写操作仍为 0。

本批只在 Ising 3.3.3 内声明 128 个路径：117 份原生冻结文件、2 份逐字 canonical、上一 LM/IT 实际发布回执及 root 的报告、审计、清单、归档导航和三处纯插入导航。原始目标、其他 unit 和未声明路径均继续保留其实际远端字节。

上一 LM/IT 发布为 \(e632ef49cece3a9f78ad1ef7002bb90f9c820cd0\)，其 [实际回执](../input/joint-source-certificate-frontiers/iic-local-infinite-meetings-publication-receipt.json)已在本批导航变化前逐字归档。该回执真实记录一次上传后导航冲突、一次成功 CAS、143 份全字节读回及六个因重接导航而未使用的已建 blob；未把这些旧 blob 隐瞒为从未创建。

准备只读头为 \(ef70d6d6ebb4bd091c7ea62b7b658976a15baf22\)，真实 tree 为 \(6ed8c6ca2ebb4ef755224e0f1e6e5dd7a380566e\)，12,420 叶；相对已核 LM/IT 有 12 个 peer 叶变化、0 个本 unit 变化。旧同 unit 后台完全停止仍无法确认。发布前还须重新读取真实父提交和所有声明路径基线；只允许非 force 的 expected-SHA CAS，随后对每份完整正文读回。届时的实际回执才证明发布完成。

继续优先研究两个明确费用：自然输入共同核的近似误差是否在原 Gaussian deficit 尺度可见；原 IIC 局部/全局相遇如何支付原有限源、augmentation 和宏观限序费用。本批没有获得纯幂归一化、全实网格唯一非零场、非 Gaussian 或 Möbius 共形协变。原问题保持 **OPEN**。
