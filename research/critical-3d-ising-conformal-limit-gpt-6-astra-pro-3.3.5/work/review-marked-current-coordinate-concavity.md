# MCC-author-v1：原组件坐标凹性与完整固定矩阵梯度的独立审查

Unit：Ising 3.3.5。审查者：/root/review_sixth_curvature。日期：2026-10-12 UTC。

**判定：PASS；一张覆盖 MCC1–MCC47 及全部无编号正文、来源和边界的完整独立非作者数学审票。没有必须修订项。** 本票不增加 TG、RP、DC、GL、AC、MC、ALB 或其祖先的票数，不把诊断结果升级为一般图证明，也不宣称原三维问题或 moving tensor 上界已经解决。

作者是 /root/advance_actual_average；root 的完整梯度方向提示、§10 的积分论证及 likelihood 下界是已披露的作者侧贡献。本人没有参与 MCC 的提议、构造、推导或写作。本人是既有 TG 的作者，但 TG 在本次只作为已经获得独立完整 PASS 的明确旧依赖；该依赖身份不构成本稿新推导的作者身份。收到 MCC 冻结后，本人从实际全文重新建立了它的坐标凹性、三角、全部拼接情况和后续原平均证明。

## 1. 精确冻结身份和实际读取范围

以下四字段在读取前实际重算，与作者及 root 交接一致。三个新对象都位于 /workspace/scratch/d781838df207/actual_average_research/。

| 对象 | bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| [MCC 正文](marked-current-coordinate-concavity.md) | 34611 / 629 | 10f92a7c18e0d88577fe187853f7ee8f339df5696cd9fdd7f6d316a39c09240f | 86d0f16336222865464e8bca02c16ef1ad3c6186 |
| [MCC 来源](marked-current-coordinate-concavity-source.json) | 18331 / 247 | 9ac5ceb0818b7872b633ae2d6ee02ec1e55c87ca1b55d7fcd4883e588958be88 | a1f2ad1ee26e2fbb693c1a7e78c7e7569b6fff5d |
| [MCC 作者冻结](marked-current-coordinate-concavity-author-freeze.json) | 8256 / 128 | 9149fb6e07f7f725cf4ba86011535c5e0a2f736fdc4e6cfda8b85809063cf1a7 | ca6e480b30f9ee21d5ca7031cd3376eabf79d67c |

实际完整读取正文 1–200、201–420、421–629 LF，完整 source 247 LF、freeze 128 LF；各次输出均未截断。本轮还全文读取原 problem 20 LF，根 AGENTS 31 LF 刚在本连续回合重新全文读取；没有读取 AGENTS2。

| 实際依赖 | 本人亲读范围与使用边界 |
|---|---|
| RP，root-pair-posterior-budget.md，15924 B / 267 LF，SHA 1db743cfe0728db9cf90b8f0cd2cf3f209285f8293bb4f354144a8b7dfab4522 | 本 MCC 审查全文重新读取 1–267。采用原 complete-union current covariance、RP1–3 全源/全有序张量与 current Gram、RP5 moving kernel 的精确定义；NL/NW 祖先明确继承。 |
| DC，gram-deletion-covariance-fee.md，9802 B / 154 LF，SHA ba60668197bb01a5d7296dec1db29d944b7eb3fabd23807cbdb331e4670fd129 | 本 MCC 审查全文重新读取 1–154。采用 DC7 原 adaptation 下的初始整笔费用；HM/GM 与 CJN 的既有外部前提不重新计票。 |
| TG 正文，30956 B / 528 LF，SHA 7cf9f21f99c166ccc5096eda6752857f90e7c076c0483ca816e8fb0877b5484f | 本人此前作者侧全文读回全部 528 LF，精确字节未变。本次 MCC16–27 的所有新调用和变场情况重新推导；不以自己旧作者身份代替 TG 的独立票。 |
| TG 完整独审，36107 B / 369 LF，SHA e09c213ced1c0ae3e2fa00fdca6b993338941085a11b25767b502add3032ad04 | 本人此前实际全文亲读 1–130、131–260、261–369 并单独作者接收；该冻结身份本次重核。只继承这张 /root/review_source_defect 的 TG 票和其已明确适用范围。 |
| GL，21138 B / 331 LF，SHA 2d4fcb63a4e3d35714ab5a4a66abdc50dfd18317ccd1db7c1e9fc039eb3aaa70 | 本连续回合在 MCC 到来前又全文读取 1–180、181–331。仅作原 likelihood/score 记号背景；GL18 不是新凹性的证明。 |
| AC-v2、MC、ALB | 此前本连续任务已分别全文读取并审查或接收；本次仅重核 source 中精确身份和使用边界。MCC 的新证明不依赖 AC pair covariance 定理、MC9 或 ALB 的 annealed law。没有把旧全文阅读冒充本轮新全文审查。 |

Source 中其余 SU、NW、NW review、PI、posterior-cubic-energy 是作者的历史读取快照。本 MCC 审查只对这些条目读取 metadata 及对应字节用于 hash，不新增正文阅读，不采用它们的未显示定理。特别没有将 source 的作者阅读范围冒充本人亲读范围。

五件绑定诊断文件也实际全文只读：浮点程序 154 LF、其 JSON 输出 573 LF、被加载的 FiniteModel 程序 228 LF、有理程序 125 LF、其 JSON 输出 98 LF。没有运行其中任何程序，也没有运行新的数学程序、CAS、模拟、随机扫描或数值证书；本次 Python 仅经 uv run 作字节、hash、JSON 和 canonical 关系核对。

## 2. MCC1–MCC6：结论量词和原组件归一化

新核心性质的图类是有限单点、边、三角的一顶点拼接及不交并；耦合有限、非负，物理场可任意混合符号。坐标凹性及原组件 score 比较本身没有 rate adaptation 假设。MCC1–2 的数值常数则同时调用 §7 的原 \(q_iF_i\le w_i\)、真实 \(\rho\le1\) 以及已审 TG/DC；不能把引言中的 12 或 \(3t\) 脱离这些数值假设。

MCC3 的 \(2^{-|D|}\) 与空域值 1 保持原归一化。有限 partition 严格正。平行边合并的说明正确：固定总 current 占据数 \(m\) 时，factorial 卷积给 \((J_1+J_2)^m/m!\)，总奇偶及边是否占据均保留，因此完整 vertex component 不变。

MCC4 中两 current 的 sources 分别为 \(\{x\}\triangle\{r\}\) 和空集；重复端点不移除 marked root。根组件之外两个无源 current 正好给外域 partition 的平方，而不是一次方。所有 \(Q,\widehat Q,W\) 在变场时固定。

MCC5 明确继承 RP/NL 的原有限 polarized covariance 接口。正通道只除原零场 \(G_{xr}\)；零 \(G_{xr}\) 时每个非负 raw atom 都为零，不定义 \(Q_{xr}\)。倾斜后不再归一化为概率。该接口也给有限任意实场 covariance 非负性；这里不需要把 scalar DSS 扩成 marked theorem。

MCC6 的 \(\delta_i^C=m_i-m_i^C\) 使用零延拓。当 \(i\in C\) 时 \(m_i^C=0\)，故 \(\delta_i^C=m_i\)；当 \(i\notin C\) 时两个模型都含同一 \(\pm1\) spin。标记始终是固定、非负、按顶点集合包含递增的函数；相同标记和相同 full-model mean 用于所有端点及源项。

## 3. MCC7–MCC9：每个坐标的完整二次式

固定其他场后，单个 spin 求和给
\[
 Z_V(h)=\alpha\cosh(h_i+\eta),\qquad
 m_i=\tanh(h_i+\eta),
\]
其中 \(\alpha>0,\eta\) 与 \(h_i\) 无关。若 \(i\in C\)，外域没有该场，\(R_C^2\) 正好是固定非负系数乘 \(1-m_i^2\)。若 \(i\notin C\)，两个 cosh 相除：
\[
 \frac{\cosh(h_i+\eta_C)}{\cosh(h_i+\eta)}
 =\cosh(\eta_C-\eta)+m_i\sinh(\eta_C-\eta).
\]
加上固定零场归一化即 MCC7，故每个 \(R_C^2\) 及固定标记平均都是 \(m_i\) 的精确二次多项式；没有截断任何 Taylor 余项。

独立微分得
\[
 \partial_iR_C^2=-2\delta_i^CR_C^2,\qquad
 \partial_i\delta_i^C=I_i^C-m_i^2+(m_i^C)^2.
\]
因此
\[
 (\partial_i^2+2m_i\partial_i)R_C^2
 =R_C^2\{4(\delta_i^C)^2-2\partial_i\delta_i^C
                         -4m_i\delta_i^C\}
 =-2R_C^2\{I_i^C-(\delta_i^C)^2\}.
\]
另一方面 \(\partial_i=(1-m_i^2)\partial_{m_i}\)，两个一次导数项完全抵消，得到
\[
 (\partial_i^2+2m_i\partial_i)U
 =(1-m_i^2)^2 U_{m_im_i}.
\]
这重建 MCC8 的负号、因子 \(1/2\) 和 \((1-m_i^2)^2\)。若 \(U=a+bm_i+cm_i^2\)，则 \(\mathcal G=-(1-m_i^2)^2c\)。性质 \(\mathsf C\) 是关于 posterior mean 的凹性，绝非关于物理场的凹性。

MCC9 可直接由条件均值重算。令
\[
 E[\sigma_x\mid\sigma_i]=a_x+b_x\sigma_i,\qquad
 E[\sigma_r\mid\sigma_i]=a_r+b_r\sigma_i.
\]
所有 \(a,b\) 与 \(h_i\) 无关，且 \(E(\sigma_x\sigma_r)\) 关于 \(m_i\) 仿射。于是 covariance 的二次系数为 \(-b_xb_r\)，并且
\[
 \operatorname{Cov}_h(\sigma_x,\sigma_i)=b_x(1-m_i^2).
\]
除固定 \(G_{xr}\) 后正好得 MCC9，包括 \(x=r\)、\(x=i\)、\(r=i\)。两 covariance 非负由 MCC5 保证。若事件内每个组件都含 \(i\)，则其 \(\mathcal G\) 是非负倾斜质量乘 \(1-m_i^2\)。这同时核完 singleton、edge、zero-coupling edge 的全部 base cases。

## 4. MCC10–MCC15：三角五个 upsets 与原权

更新坐标若为 root，所有组件都含它，上一段直接支付。否则以三角顶点 \(r,i,b\) 标号，根组件偏序是
\(\{r\}<\{r,i\},\{r,b\}<V\)。
五个非空 upsets 为 full、两条单支、两支并、全部支撑。Full 和含 \(i\) 的支直接支付，全部支撑用 MCC9，两支并等于待证含 \(b\) 事件加非负 \(\{r,i\}\) 项。因此只剩 \(\{\{r,b\},V\}\)。源不在某个组件时该 atom 为零，不新增支撑。

MCC10 的 \(P=A+x_iB\) 保留 \(2^{-3}\)，且
\(Z=e^{-h_r-h_i-h_b}P\)。两个贡献独立代入如下：
\[
 1-m_i^2=\frac{4x_iAB}{P^2},\qquad
 m_i-m_i^{\{r,b\}}
 =\frac{2x_i(B-A)}{P(x_i+1)}.
\]
Full 的外域是空集，小组件的外域为单 spin，partition 是
\((x_i+1)/(2\sqrt{x_i})\)。将它们各自的原
\(W(C)Z_{V\setminus C}(h)^2/(G_{xr}Z_V(h)^2)\)
乘以相应 \(I-\delta^2\)，得到
\[
 \frac{4x_i^2x_rx_b}{G_{xr}P^4}
 \left[W_{xr}(V)AB-\frac14W_{xr}(\{r,b\})(B-A)^2\right].
\]
所以 MCC11 的 \(P^4\)、外侧 4 和括号内 \(1/4\) 均正确。

\(B/A\) 是正 \(A\)-权下 \(e^{2(u\sigma_r+v\sigma_b)}\) 的平均，故落在 \(e^{\pm2(u+v)}\) 之间。MCC12 随即成立，适用于任意 signed \(h_r,h_b\)，没有用绝对值场替换模型。

重复端点时 root singleton 的外域是边 \(ib\)，权为 \(c_v^2\)，其余两个 proper root components 的权为 \(s_u^2,s_w^2\)。从
\(Z_V(0)^2=(c_uc_vc_w+s_us_vs_w)^2\)
减去三项，得
\[
 W_{rr}(V)=Z_V(0)^2-1-s_u^2-s_v^2-s_w^2,
\]
完整展开就是 MCC13。再减去
\[
 s_w^2(s_uc_v+c_us_v)^2
 =s_w^2(s_u^2+s_v^2+2s_u^2s_v^2)
   +2s_uc_us_vc_vs_w^2
\]
后，余量恰
\[
 s_u^2s_v^2+2s_uc_us_vc_vs_w(c_w-s_w)
 =s_u^2s_v^2+2s_uc_us_vc_vs_we^{-w}\ge0.
\]
这重建 MCC14，没有漏掉外域 \(c_v^2\)。

当 source 为 \(b\)，总 source-plus-vacuum 权为
\[
 (c_uc_vc_w+s_us_vs_w)(s_us_vc_w+c_uc_vs_w).
\]
减 proper \(s_wc_w\)，得到 MCC15 的 full 权；再减
\(s_wc_w\sinh^2(u+v)\)，只剩
\[
 s_uc_us_vc_v(c_w^2+s_w^2-2s_wc_w)
 =s_uc_us_vc_ve^{-2w}\ge0.
\]
当 source 为 \(i\)，小组件遗漏 source、权为零。所有 endpoint placements 至此覆盖。所有计算未除以 coupling，零边及零 raw channel 按 MCC5 合法处理；有限 layer-cake 把五个 upsets 扩展至所有允许标记。三角的新性质 \(\mathsf C\) 通过。

## 5. MCC16–MCC21：精确单割点因子

两图仅交于 \(v\) 时，同侧 first-current 在另一侧无源，因 odd-vertex 总数为偶，另一侧 \(v\) 的 parity 也为空；跨侧 first-current 的 local sources 正是 \(xv\)、\(vr\)。第二 current 两侧均 vacuum。原 edge weights 乘法与零场 shared-spin 求和给 MCC16，且正 global channel 保证所使用的 local source channels 为正。

同侧组件若不含 \(v\)，另一侧原 vacuum current 全部被求和、global component 就是 \(C_A\)；若含 \(v\)，要并上另一侧 \(v\) 的完整 root component。跨侧则两个原 source components 都含 \(v\)，取并。端点等于 \(v\) 以及 \(v,v\) 的重复对均归入同侧情况，不遗漏或重置 source。

由
\[
 Z_j(u_j,\eta)=\tfrac12
 \{e^\eta Z_{D_j}(u_j+b^j)+e^{-\eta}Z_{D_j}(u_j-b^j)\}
\]
得到 MCC17 的 \(\alpha_j,\lambda_j\)。零场 spin flip 给
\(\alpha_j^0=Z_j(0)\)，空域给 1 和 0。两侧乘积再求 shared spin 得 MCC18，实际 marginal 的 root field 分别为 \(H+\lambda_B,H+\lambda_A\)。

MCC19 的三式分别核对如下。\(v\notin C_A\) 时，完整 \(B\) 部分在全域和外域中提供同一个 \(\alpha_B/\alpha_B^0\)，其余就是 \(A\) 模型中的同一个固定 shift \(\lambda_B\)，故比值完全抵消。删除 \(v\) 时两个外域不再相交，partition 乘法保留。局部组件都含 \(v\)，numerator 不含 root field，局部实际 root field 与中心 root field 的 denominator 平方比恰为全局
\(V_v=\operatorname{sech}^2(H+\lambda_A+\lambda_B)\)，即 MCC20。

MCC21 的总质量 1 只来自 \(Q^B_{vv}\) 和辅助中心处 \(m_v=0\)，由 MCC5 的 repeated-root covariance 精确得出。Distinct-endpoint 的 centered mass 在下面不被设为 1，也没有把辅助中心质量冒充原全局 actual pair 的质量。

## 6. MCC22–MCC23：同侧更新的凹性

对 \(x,r,i\in A\)，\(\theta_B\) 只依赖 \(B\setminus\{v\}\) 的固定场，包括更新 \(i=v\) 时也固定。MCC22 的诱导标记有三个 inclusion cases：两集合都不含 \(v\) 时是原 \(\phi\)；都含 \(v\) 时是同一非负 measure 下的 union-mark 比较；从不含到含 \(v\) 时，每个 union 都包含原较小集合，且 measure 的精确质量 1 保持标记下界。这证明全部单调性。

MCC23 由上一节原 current 和 likelihood 因子直接求和。若更新非割点，只有 local 同一坐标改变；若更新割点，local field 加固定 \(\lambda_B\)。Global 与 local 的 \(m_i\) 相同，因此 \(\mathsf C(A)\) 的 mean 凹性真正作用于所需的 full mean。这里没有隐含依赖更新坐标的 mark。

## 7. MCC24–MCC25：另一侧更新且有效场变化

这一情况不能把 MCC22 的 \(\theta_B\) 固定后直接微分。正文采取的分解是正确修复该链式依赖的方法，我独立逐项检查如下。

当 \(C_A\ni v\)，写
\(\phi(C_A\cup C_B)=\phi(C_A)+\psi_{C_A}(C_B)\)；
\(\psi_{C_A}\) 固定、非负、递增。Base 项利用 centered vacuum 的精确质量 1，连同 \(v\notin C_A\) 的项给整个
\(U_{A,xr}^{\phi_A}(h'_A)\)。
Increment 项原本含 \(R_A(h'_A)^2R_B(h_B^*)^2\)；将前者写成 \(V_vR_A(h_A^*)^2\)，再将 \(V_v\) 吸收回 \(R_B(h'_B)^2\)，就得到 MCC24：
\[
 U_{\mathcal G,xr}^{\phi}
 =U_{A,xr}^{\phi_A}(h'_A)
 +\sum_{C_A\ni v}Q^A_{xr}(C_A)R_A(h_A^*)^2
                  U_{B,vv}^{\psi_{C_A}}(h'_B).
\]
没有丢掉任何 partition 或 \(\operatorname{sech}^2\) 因子。

更新 \(i\in B\setminus\{v\}\) 时，和式里的 coefficients、marks、effective root field \(h'_B(v)=H+\lambda_A\) 都固定。各 local \(m_i\) 是同一个 global \(m_i\)，所以第二项为非负系数的凹二次式之和。

第一项确实仍通过 \(h'_A(v)=H+\lambda_B(h_i)\) 变化。其余 \(A\) 场固定，故 \(\mathsf C(A)\) 给一个固定的凹二次多项式，以实际全局 \(m_v\) 为变量。完整模型中，条件 \(\sigma_i=\pm1\) 之后，因子 \(e^{h_i\sigma_i}\) 抵消，两个条件均值与 \(h_i\) 无关，因而
\[
 m_v=a+b\,m_i
\]
在整个允许 \(m_i\) 区间精确成立。复合后的二次系数是原非正二次系数乘 \(b^2\)，仍非正；甚至不必使用 \(b\) 的符号。这样保留了变化的 \(\lambda_B\)，没有忽略 effective-field derivative 或假定 chain term 为正。MCC24–25 通过。

## 8. MCC26–MCC27：跨侧端点和闭合的全部情况

跨侧 endpoints 时两个 local components 都含 \(v\)。若更新在 \(B\setminus\{v\}\)，MCC26 把 \(A\) 的 centered source weight留作固定非负 coefficient，将 global \(V_v\) 完整吸收到 \(B\) 的实际 field ratio；\(\phi(C_A\cup C_B)\) 是固定非负递增 mark。系数总质量无需为 1。Local \(B\) 的 \(m_i\) 等于 global mean，故凹性成立。交换两侧支付另一种更新；更新 \(i=v\) 时每个 global component 都含它，直接用 \(I-\delta^2=1-m_v^2\)。

加上 §§6–7，端点和更新的每一种位置均覆盖，证明 MCC27 对任意两个已具有完整 \(\mathsf C\) 的图成立。这个新闭合没有借用旧零场端点支配的导数号。由 singleton、edge、triangle bases 做有限归纳，得到正文图类；任意 block 个数和度数均允许。

不交图中，与 root component 无关的 partition 在 \(R_C\) 中完全抵消，该块上的 \(\delta_i^C=I_i^C=0\)。跨不交块的 source raw channel 为零。删除零边不会产生新正 current，退化情况因此完整处理。

## 9. MCC28–MCC31：全源、全观察标签和 current Gram

MCC28 的 weights 是原 \(w_xG_{xk}/F_k\)，和为 1，且与 field 无关。包含 \(x=k\)、全部非零 source 和未观察的 source 端点；没有要求 \(q_x>0\)。所有分量使用同一个 full-model \(m_i\)，因此非负 source 混合保持凹性和 \(\mathcal G\ge0\)。零 \(F_k\) 的 raw channel 按原 RP 约定为零，不造比值。

数值部分读取 MCC29 的 \(Q\) 为原 \(\operatorname{diag}(q_i)\)，与 MCC30 的 \(s_i=\sqrt{q_i}\sigma_i\) 完全一致；这是下述非阻断记号说明之一。矩阵覆盖全部 \(I=\{q_i>0\}\)，零率坐标等价于保留零行、零列和零场，并未截短 full source。

在一个 positive-coupling connected graph component 中，只要有正 source，就对该块每个点有 \(F_i>0\)；无正 source 的块对 root/source 通道不贡献，且它的 \(B_C,d_C\) 条目为零。于是 source-free 观察可以留在实验中，同时使用 DC 原 source-active 费用。Active norm 不超过本文 full \(I\) 的 \(\rho\)，而 \(d(\rho)\) 的系数非负。

零场 domain comparison 给每个 \(B_C\) 条目非负、随 C 增加，不是 Loewner 删除顺序。对角条目为 \(q_iI_i^C\)，故 \(M_C=\operatorname{tr}B_C\)。MCC30 中 \(d_C\) 是加权 mean difference，与后续 \(z\)-导数一致。

原 RP identity 给
\[
 \mathfrak A_{kij}(0)=2f_kE_{Q_k}B_C(i,j)
 =-\kappa_{4,0}(X,s_k,s_i,s_j),\qquad
 T_0=4\sum_kf_k^2\|E_{Q_k}B_C\|_{\rm HS}^2 .
\]
所有 \(k,i,j\) 有序，所有重复 physical labels 保留，未乘或除对称阶乘。正活跃 root 给 \(q_k>0\)、\(g_k(C,D)\ge q_k^2>0\)，所以 MCC31 的 current \(\Pi_0\) 是合法原概率。无活跃 root 的 tensor 为零，所有 \(T_0^{-1}\) 结论明确不造定义。这里没有替换成 source-column Gram 或每个原 atom 的最坏方向。

## 10. MCC32–MCC36：完成原双和以后支付完整梯度

对每个固定允许 mark，把 \(\mathcal G_{k,i}^{\phi}\ge0\) 乘原 \(q_i\) 并求和，得到 MCC32 的精确 score-square 支付。它是 \(Q_k R_C^2\phi(C)\) 下的整个期望，不是 componentwise bound。

固定 \(k,D\) 时，\(g_k(C,D)=\sum_{ij}B_C(i,j)B_D(i,j)\) 是不依赖 field 的非负递增 C-mark。先用 MCC32，再乘非负 \(Q_k(D)R_D^2\)，再做 D 和所有 root 的原权求和，正好得到 MCC33 第一式。C/D 交换给第二式。一个重要点是：\(R_D^2\) 没有被放进待微分的 fixed mark。

旧 TG 的另一个已审结论此时才进入：\(g\)、\(g(M_C+M_D)^2\)、\(g(\tau_C+\tau_D)\) 都是非负条目的非负系数多项式，分别递增。两次 component comparison 和原 DC7 给 MCC34，保留整笔 fee 的同一期望，不需要商 mark 自己单调：
\[
 \ell=\frac4{T_0}\sum_kf_k^2
       \left\|\sum_CQ_k(C)R_C^2B_C\right\|_{\rm HS}^2\le1,\qquad
 E_{\Pi_0}S\{(M_C+M_D)^2+\tau_C+\tau_D\}\le d(\rho).
\]

在质量为 \(\ell\) 的正 measure \(S\Pi_0\) 上使用 Cauchy–Schwarz：
\[
 E_{\Pi_0}S(M_C+M_D)
 \le\sqrt{\ell\,E_{\Pi_0}S(M_C+M_D)^2}
 \le\sqrt{d(\rho)\ell}.
\]
结合 MCC33 得 MCC35，没有重新归一化 pair measure。

完整梯度的系数独立展开为
\[
 \partial_{z_\ell}\mathfrak A_{kij}
 =-4f_k\sum_CQ_k(C)R_C^2B_C(i,j)(d_C)_\ell,
\]
\[
 \frac{\|\nabla_z\mathfrak A\|_{\rm HS}^2}{T_0}
 =\frac{16}{T_0}\sum_{k,C,D}f_k^2Q_k(C)Q_k(D)S\,g_k(C,D)
                      \langle d_C,d_D\rangle
 =4E_{\Pi_0}S\langle d_C,d_D\rangle .
\]
这说明 MCC36 中的 4 没有漏掉 root 或 ordered derivative 标签。该双和非负因为它等于完整平方，单个 dot product 可以为负。之后逐 pair 只用
\(2\langle d_C,d_D\rangle\le\|d_C\|^2+\|d_D\|^2\)，给因子 2，再接 MCC35，得
\[
 0\le\|\nabla_z\mathfrak A(z)\|_{\rm HS}^2/T_0
 \le2\sqrt{d(\rho)\ell(z)}\le12.
\]
这里没有对一般非 PSD 的 \(B_CB_D\) 做谱迹比较，没有把两个 component 的均值平方改成单 component 二阶矩。这是原完整固定矩阵梯度的支付，证明不需要 AC 的 \(4t\rho<1\) 假设。

## 11. MCC37–MCC39：一个实际输出和完整 \(N_{CD}\)

对固定原 spin，\(O_t\) 的 Gaussian density 比 \(\varphi_t\) 多因子
\(\exp(s\cdot z-t\|s\|^2/2)\)。因每个 spin 平方为 1，\(\|s\|^2=q_\Sigma\) 与 spin 配置无关，平均后得到 MCC37。删除模型的信号在 C 上为零，其他坐标仍来自 induced-complement prior，故其 signal norm square 是 \(q_\Sigma-M_C\)，density 如正文。

四个 deleted quotient 乘同一个 actual density，精确给
\[
 p_tS_{CD}
 =\varphi_t e^{-tq_\Sigma/2}
    \zeta_{V\setminus C}^2\zeta_{V\setminus D}^2\zeta_V^{-3}
 =e^{-t(M_C+M_D)}
   (p^0_{C,t})^2(p^0_{D,t})^2p_t^{-3}.
\]
第三逆幂、指数、full output space 和同一 original sample 均保留。Finite positive partitions 保证 \(N_{CD}>0\)；有限 spin sums 给所需 Gaussian integrability。C 和 D 只在初始 \(Q_k\otimes Q_k\) 下先独立，不能据此拆开 actual output。

直接在 \(S\,dP_t\,d\Pi_0\) 下应用上一节的 Cauchy–Schwarz，或先平均 pointwise bound 再用平方根凹性，得到 MCC39。凡写 normalized \(\nu_{CD,t}\) 的项，都乘回相同 \(N_{CD}(t)\)；没有得到 per-pair score bound。MCC1 是其完整梯度部分的概括。

\(t=0\) 时零场 mean 和所有 \(d_C\) 为零，gradient 也为零；不定义一个虚构的 positive Lebesgue density \(\nu_{CD,0}\)。\(\mathcal L(0)=1\) 在非平凡原 \(\Pi_0\) 情形成立。

## 12. MCC40–MCC41：实际 innovation 漂移的符号和界

有限原 signal 有固定平方范数，所以整个 Brownian record 的 posterior 只通过 \(O_t\) 进入，正是 field \(\sqrt q\,O_t\)。条件均值给
\[
 dO_t=m^s(O_t)dt+dW_t,\qquad
 \mathscr L=\tfrac12\Delta_z+m^s\cdot\nabla_z .
\]
这里 \(W_t=O_t-\int_0^tm^s(O_s)ds\) 是 observation filtration 中的连续 martingale，quadratic variation 为 \(tI\)，故是 innovation Brownian；不能把 raw Brownian 宣称为条件后仍独立的 noise。

由 MCC8，
\[
 \mathscr LR_C^2
 =\sum_iq_i(\tfrac12\partial_i^2+m_i\partial_i)R_C^2
 =-R_C^2(M_C-\|d_C\|^2).
\]
乘 \(2f_kB_C\) 并做固定 Q 平均，正好是 MCC40 的漂移 \(-b\)，没有额外因子 2。用新凹性逐条目应用 mark \(B_C(i,j)\)，得 \(b\ge0\)。仅靠丢掉负 score 项不能证明这个下界；正文的先后顺序正确。

有了下界，去掉 score 项提供上界，再用 TG 于递增 mark \(B_CM_C\)，得 \(b\le b_0\)。TG 另给 \(0\le\mathfrak A(z)\le\mathfrak A(0)\) entrywise。这些都是各有序 tensor 条目的比较，不是矩阵 Loewner order，也不要求正时间 \(\mathfrak A\) 对三个标签完全对称。

## 13. MCC42–MCC44：两个 \(3t\) 和 likelihood 下界

设 \(\mathscr D_t=\mathfrak A(0)-\mathfrak A(O_t)\)。上一节给 \(0\le\mathscr D_t\le\mathfrak A(0)\) 以及
\[
 d\mathscr D_t=b(O_t)dt-\nabla_z\mathfrak A(O_t)dW_t,\qquad
 E\mathscr D_t=\int_0^tEb(O_s)ds\le tb_0 .
\]
MCC36 的全域 gradient bound 和固定有限 tensor 的有界差值足以使使用的 martingale 在每个有限区间 square integrable；Itô 期望合法。

Itô 的 quadratic variation 符号是正号，故
\[
 E\|\mathscr D_t\|^2
 =2E\int_0^t\langle\mathscr D_s,b(O_s)\rangle ds
  +E\int_0^t\|\nabla_z\mathfrak A(O_s)\|^2ds.
\]
两个 drift 因子逐条目非负，所以 integrated gradient 不超过左边。另一方面，
\((\mathscr D_t)_{kij}^2\le\mathfrak A_{kij}(0)(\mathscr D_t)_{kij}\)
逐个有序条目成立，给
\[
 E\|\mathscr D_t\|^2
 \le\langle\mathfrak A(0),E\mathscr D_t\rangle
 \le t\langle\mathfrak A(0),b_0\rangle .
\]
没有交换所需的不等式方向。

重新展开两个原 component 均值，
\[
 \langle\mathfrak A(0),b_0\rangle/T_0
 =E_{\Pi_0}M_D
 =E_{\Pi_0}M_C
 =\tfrac12E_{\Pi_0}(M_C+M_D)
 \le\tfrac12\sqrt{d(\rho)}.
\]
原 \(\Pi_0\) 的 C/D 对称性给中间等号，DC7 的初始 mass square 给最后一项。因此 MCC2 两式和 MCC43 都是 \(t\sqrt{d}/2\le3t\)，不是 \(6t\) 或缺少 root 权的表达式。

最后
\[
 \mathcal L(t)
 =1-\frac{2\langle\mathfrak A(0),E\mathscr D_t\rangle}{T_0}
     +\frac{E\|\mathscr D_t\|^2}{T_0}
 \ge1-t\sqrt{d(\rho)}.
\]
再用 squared norm 非负及旧 TG 上界，得到 MCC44 的
\(\max(0,1-t\sqrt d)\le\mathcal L(t)\le1\)。该推导没有给 \(\mathcal L'\) 的符号。Integrated gradient 界也不表示在每个给定 t 的 gradient 是 \(O(t)\)。

## 14. MCC45–MCC46：真实有偏 sign 和方差平方

这里 u、原 \(q_i\) 固定。给定完整 spin 与旧 record，Gaussian 增量 \(\Delta h_i=v\sigma_i+\sqrt v Z\) 的绝对值对两种 \(\sigma_i\) 有完全相同的 folded law；故该幅值与旧 record 及原整个 spin configuration 独立。对正 v，两个符号的 likelihood 为 \(e^{ea\sigma_i}\) 乘同一个正因子，得到
\[
 p_e=\Pr(\varepsilon=e\mid h,a)=\frac{1+e\theta m}{2},\qquad
 m_e=\frac{m+e\theta}{1+e\theta m}.
\]
它们不是 uniform sign 权。有限场与有限 a 给 \(|m|<1,\theta<1\)，所以全部分母正。零 v 或零率时 \(\theta=0\)，不需要指定一个无意义的 sign。

直接核
\[
 E_\varepsilon m_\varepsilon=m,\qquad
 \operatorname{Var}_\varepsilon(m_\varepsilon)
 =\frac{\theta^2(1-m^2)^2}{1-\theta^2m^2}
 =\lambda(1-m^2)^2.
\]
将精确 quadratic \(U=a_0+b_0m+c_0m^2\) 代入，得到 MCC45 的等式
\(E_\varepsilon U=U-\lambda\mathcal G_i^\phi\)。
其 \(\le\) 使用前述固定非负递增 mark 的约定；等式本身不要求该 sign 条件。

Ratio update 可分两种原子直接检查。若 \(i\notin C\)，比值为
\((1+e\theta m_i^C)^2/(1+e\theta m)^2\)；若 \(i\in C\)，为
\((1-\theta^2)/(1+e\theta m)^2\)。
两者均化成正文统一式。对固定矩阵平均，令两个更新值为 \(U_+,U_-\)，其差恰为
\[
 U_+-U_-=-\frac{4\theta}{1-\theta^2m^2}
                 (D_i-\lambda m\mathbf G_i),
\]
而 \(p_+p_-=(1-\theta^2m^2)/4\)。因此两点分布的 Hilbert-space 方差为
\[
 4\lambda\|D_i-\lambda m\mathbf G_i\|_{\rm HS}^2,
\]
平均为 \(U-\lambda\mathbf G_i\)，重建 MCC46 的所有系数。两个正 square 都必须保留；新 entrywise \(\mathbf G_i\ge0\) 不推出 conditional second-moment contraction 或 MC9。

## 15. MCC47 和所有结果的边界

原 RP1 给全部 ordered/repeated labels 的 moving tensor：
\[
 -\kappa_{4,h}(X,s_k,s_i,s_j)
 =2f_kE_{Q_k}[R_C^2
   \{\operatorname{Cov}_h(s)-\widetilde{\operatorname{Cov}}_{V\setminus C,h}(s)
                         -2d_Cd_C^{\mathsf T}\}_{ij}].
\]
均值差的 \(z\)-Jacobian 是这里的 moving covariance difference。MCC36–42 控制的则是 fixed \(B_C(0)\) likelihood average 的 gradient，两者没有被识别。原 moving pair kernel 中的 inverse \(g_k\) 也没有被已付的 \(g_k\)-weighted score 自动抵消。

新凹性只在边/三角 block 图上证明。有限 C4、K4 的诊断不扩展此图类；另一个 FC 包没有被采用为 MCC 前提，更不能将其零场端点 domination 直接求导来填凹性。沿边重叠或一般较大二连通块仍未在本稿闭合。

原全源和给定 rates 没有重新校准；原 lattice 的 \(q_i=w_i/\lambda_R\) 及 Gaussian source 选择不因采用有限通用记号而改变。Full observation/source、同一个 actual sample 和完整 ordered tensor 均保留。无 active root、zero \(q\)、zero \(F/G\)、zero coupling、断连、更新 root、重复 source、\(t=0\) 都在各调用处有合法处理；\(\rho=0\) 时全 \(q=0\)，不形成 normalized 非平凡比值。

本次没有新增无限体积、完整记录、fixed-R、尺度窗口或对原尺度一致的 moving remainder passage，也不撤销本 unit 此前在原假设下建立的相应有限/完整记录结果。原 problem 的固定三维临界自由态、全实 \(a\downarrow0\) 极限、不抽子序列、所有实 Schwartz 测试函数的任意混合矩、非 Gaussian、完整 scalar OS 公理、非对角光滑 Schwinger functions、\(\Delta_\sigma\in(1/2,1)\)、规定 \(S_2\)，以及含 special conformal finite domain 的 Möbius covariance 仍是未完成目标。

## 16. 非阻断记号说明与作者确认

本次没有提出数学修订请求。两个轻微记号范围以实际全文给出的约定解读即可：

1. MCC29 的 \(\sqrt Q\) 采用原 \(\operatorname{diag}(q_i)\)；MCC30 的 \(s_i\) 和后面 \(\sqrt q\,z\) 已唯一确定这个含义，不是 \(Q_k\) 的平方根。
2. MCC45 的 exact equality 对任意固定 scalar mark 成立；其 inequality 限于 §2 已定义的固定非负递增 mark。没有对任意有符号或非单调 mark 宣称 \(\mathcal G\ge0\)。

作者已在交接通信中确认这两个含义与原意一致，并保持全部冻结字节。该确认不增加证明前提、不是事后改公式，也不增加 review 票；正文的定义及上述重建已足以支持这两个解读。

## 17. MCC1–MCC47 完整覆盖索引

以下登记供定位，上面各节的完整理由才是审查内容，不以打勾代替推导。

| 编号 | 核对内容与结论 |
|---|---|
| MCC1 | 原 full-gradient actual bound、2 与 12、数值假设；通过 |
| MCC2 | fixed-B 差值和 integrated gradient 两个 \(t\sqrt d/2\)；通过 |
| MCC3 | normalized finite partitions、空域、平行边 factorial 卷积；通过 |
| MCC4 | 原 complete-union 两 current、外域平方、重复 root；通过 |
| MCC5 | RP/NL 明确继承 covariance、零 raw channel 与固定 G；继承范围通过 |
| MCC6 | 原 fixed mark、零延拓、\(\delta,I\) 和 \(\mathcal G\)；通过 |
| MCC7 | 两 cosh 之比及完整 coordinate quadratic；通过 |
| MCC8 | 导数恒等式、生成元负号、\(1/2\) 及 variance square；通过 |
| MCC9 | 条件均值 affine slopes、constant mark 与所有 coincident endpoints；通过 |
| MCC10 | 三 spin polynomial、\(2^{-3}\) 和 \(Z=e^{-\sum h}P\)；通过 |
| MCC11 | Full/small 两原子、外域单 spin 和完整 \(P^4\)；通过 |
| MCC12 | 正 cavity 平均、任意 signed field 与 sinh 上界；通过 |
| MCC13 | Double-vacuum 三角 full weight、root singleton 外域；通过 |
| MCC14 | 重复端点完整非负余量；通过 |
| MCC15 | Distinct endpoint full weight、\(e^{-2w}\) 余量、第三 endpoint；通过 |
| MCC16 | Same/opposite side parity、partition 与 G 因子、端点为割点；通过 |
| MCC17 | 两 root spin 权、\(\alpha,\lambda,\alpha^0\)、空侧；通过 |
| MCC18 | Global denominator、实际 local marginals 和完整 \(V_v\)；通过 |
| MCC19 | 三个 likelihood 分解的每个外域与 cosh 因子；通过 |
| MCC20 | 删除 root 时 center/actual ratio 的精确 \(V_v\)；通过 |
| MCC21 | 仅 centered \(Q_{vv}\) 的质量 1；通过 |
| MCC22 | 诱导 mark 三种 inclusion cases 及 update independence；通过 |
| MCC23 | Same-side exact expectation、局部/全局更新 mean 相同；通过 |
| MCC24 | 另一侧更新的 base/increment 完整分解、所有固定系数；通过 |
| MCC25 | 全模型条件均值与 affine \(m_v(m_i)\)、变化 \(\lambda_B\) 保留；通过 |
| MCC26 | Opposite-side centered source coefficients、未归一化质量；通过 |
| MCC27 | 全 endpoint/update cases、任意一顶点闭合及 block 归纳；通过 |
| MCC28 | 原全非负 source 混合、重复源、同一 full mean；通过 |
| MCC29 | 原 adaptation、full rate block、真实 \(\rho\)；通过 |
| MCC30 | Fixed B、weighted d、component mass、original f 和 tensor；通过 |
| MCC31 | 全有序初始 RP norm、original current Pi、active 正 g；通过 |
| MCC32 | 原 Q 下每坐标加权 score-square 支付；通过 |
| MCC33 | 先固定 D 的 g mark、再乘 \(Q_D R_D^2\)、原 root 和交换；通过 |
| MCC34 | TG/DC 整笔 mark 传播、\(\ell\) 的原均值平方；继承与使用通过 |
| MCC35 | 未归一化正 measure 下 Cauchy–Schwarz、\(\sqrt{d\ell}\)；通过 |
| MCC36 | 完整 gradient 的 4、pair elementary 2 和 12；通过 |
| MCC37 | 一次原 spin sample、Brownian actual density、constant signal norm；通过 |
| MCC38 | 同一 full space、deleted coordinates 纯噪声、\(p^{-3}\) 与指数；通过 |
| MCC39 | 所有 N 保留、actual 平均、\(t=0\) 不造 density；通过 |
| MCC40 | Innovation 生成元、exact drift \(-b\) 与原 weights；通过 |
| MCC41 | 新 curvature 给 b 下界、TG 给 b 上界及 fixed tensor order；通过 |
| MCC42 | 有界差值、平方可积、Itô 正漂移及逐条目平方界；通过 |
| MCC43 | 原 double-Q 配对、\(E M_C\) 和 \(\sqrt d/2\)；通过 |
| MCC44 | 原 likelihood 双侧界、无时间单调号；通过 |
| MCC45 | 真实 folded magnitude/偏置 sign、exact mean variance 和 mark 范围；通过 |
| MCC46 | 两种 component update、两点方差与正 square；通过 |
| MCC47 | 原 moving kernel、Jacobian 及未付 inverse-Gram 范围；通过 |

全部无编号论证亦已读审：layer-cake 和三角全部五 events；edge/singleton/zero channel；三种 gluing 更新位置及 disjoint/source-free 情况；entrywise 与 PSD 区别；全部 ordered/repeated labels；真实 innovation 和 finite integrability；fixed mark/normalized pair/原 actual law 的区别；\(t=0\)、\(\rho=0\)；诊断和来源限制；旧 passage 不被撤销及原 OPEN 目标。

## 18. 来源核对、诊断用途和最终交接

实际解析 source 的 19 个 file snapshots 和 freeze 的 11 个绑定对象，逐个 bytes/LF/SHA256/Git blob 全部匹配；其中 freeze 绑定是 main/source、四个数学输入、五个诊断文件。Freeze 自身另按 §1 身份重核。RP 与 DC 的实际 cache 各比 canonical 多一个末尾 LF，去掉恰一个 LF 后同时匹配 source 记录的 canonical bytes、SHA 和 Git：

| Canonical 身份 | bytes | SHA256 | Git blob |
|---|---:|---|---|
| RP | 15923 | 58a07c1d99e17b5ab0afa396c79b827fa08987cefa3ac94c9b82f77ca62c5bcf | 016dbf0d0bddadbda6910aa0f24852657732f497 |
| DC | 9801 | e11771d63b5d502a4e991028a33268e1ad06250091d52770a6f098c48e4891fb | bc23af8ab7624d2dcd305065830ca404554a6f73 |

这些是明确历史 immutable 身份及当前本地字节关系，不是本轮重新拉取或宣称最新 main。MCC source/freeze 的 pending 和零票是其作者冻结时刻状态，保留原字节；本文件是在其后新增的一张 MCC 票。

完整只读的浮点程序确实以 library_only 加载 FiniteModel，没有执行其 main；模型原零场 current recursion 带 roundoff clipping，flow 使用浮点容量和 \(10^{-14}\) 阈值。程序安排 24 个 4–7 点图、每图 120 个 signed fields，每第四场做一个 distinct root/update 最大闭包，共 720 次；实际 JSON 如此记录，empty upset 给最小值零。它们不是 certified actual Gaussian averages、全 source 穷尽或一般图证明，审查没有重跑这些计算。

完整有理程序使用 Fraction、每条存在边 \(J=\log2\) 及 source 全 1；记录的三角 54 个 B/54 个 upset、四环和 K4 各 160 个 B/320 个 upset 与程序 loops 和实际 JSON 对应。这里包含 empty upset，记录无负系数仅是这些固定样本的程序输出；没有把四环、K4 纳入本 theorem。没有读取或运行新广泛扫描去支持已经完成的解析 proof。

新坐标、三角、gluing 证明没有新增外部定理。TG 所用 [Ding–Song–Sun 官方论文](https://arxiv.org/html/2107.09243v3) 的模型、Theorem 1.1/Corollary 1.3 本人此前已按实际范围亲读，本轮不新增网页访问或复核整篇证明；这里只继承已审 TG 的支配结果。DC 所用 CJN \(k=2\)、重复 pins 和既有 HM/GM 费用按 DC 明示范围继承，不新审其全祖先链。Aizenman Appendix C、未读 correction 公式、搜索摘要或未冻结 SU 的猜想都不是 MCC 数学前提。

本次唯一新增写入是本审查文件，MCC 三件、十一项绑定、其他历史快照、TG/FC 与旧 review、仓库、其他 unit、远端均不修改。写毕后须全文实际读回此审查、重核其前后身份及冻结保护对象，并在最终交接提供本文件 bytes/LF/SHA256/Git；本文不嵌入自身最终 hash。

**MCC-author-v1 全文独立非作者 PASS，一张新 MCC 数学票，无必须修订项。旧定理和外部前提的范围明确继承；固定矩阵结果与原 moving tensor 区分；原三维非 Gaussian 共形标度极限问题仍 OPEN。** 作者和 root 应实际全文接收本最终审查，各自接收和采用检查均不增加数学票。
