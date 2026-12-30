# 完整非作者独立审查：MPC-v1 mixed source、同池物理预测与原 current 证书衰减

审查者：/root/main_frontier_audit。日期：2026-10-12 UTC。候选新证明作者：当前 /root/selected_spin_route。本文覆盖完整 MPC1–36、全部未编号证明、十组请求、来源与人员记录及所有有限图／临界态／源／观测／尺度通行。本文是本轮一张完整 MPC 非作者审查票；不增加任何祖先、TPG 或其他候选的票。

**最终数学结论：PASS within stated scope。必须修订 0，阻塞或未解决数学／来源缺口 0。** 下文 N1 记录一个已核明的引用定位细化：SSG31 的显式下界与原正谱 Gaussian 卷积给出的上界分别来自何处。这不要求修改候选公式，也不以我的证明修补候选。未提供任何作者修补；冻结 MPC-v1 原字节不变。

接受的两个实质结果是：固定实际 current 核的 mixed 四次源矩下界，及其在同一真实终端池中给出的合法 Gaussian 预测试验；此外，原临界三维 Gaussian 家族中的 full-current square certificate 在固定有界原 completion 密度下趋零，并有显式全实尺度上界。后一结果限制这个下界证书的支付能力，不上界真正的 selected spin moment 或预测能量。原非 Gaussian 共形标度极限问题仍 **OPEN**。

## 1. 精确对象、独立准备与本人的实际范围

| 本次候选对象 | UTF-8 bytes / LF / CR | SHA256 | Git blob |
| --- | ---: | --- | --- |
| 完整 main | 35224 / 390 / 0 | 9872a0964316f3ec0c58a83824c70b9fc2e930f4880533144520e4aa0fb8a9f7 | 9944565c63581cc78e7e9cae5fb3650603d08706 |
| 作者 freeze | 23509 / 581 / 0 | b5e847045fc7deebac854a9e8352cd2219c644747f5702ba22db4bbf7d4af192 | 4911615e137336aeff8538132aee2b420c2a7ec1 |

本人旧 fresh-terminal preparation 的 39 件绑定冻结保持不变；其后 same-pool supplemental preparation 的 18 件绑定于 2026-10-12T00:56:13.209630+00:00 冻结，freeze SHA256 bd075f88d568a618c6c393041740f070c30c5702c7d4623bc7c07dff624e9e82。MPC 作者先前已于 00:53:43.865535+00:00 冻结自己的候选，这不改变本人接触顺序：我只在自己的补充准备冻结、root 正式交付后读取 MPC 正文。话题已知，绝不宣称 topic blindness。

正式交付的消息墙钟没有另行仪器记录。本人完整 main、roles、request 和 author freeze 首轮读毕后，于 01:02:31.327497+00:00 独立复制并核定全部 52 个绝对路径绑定及 freeze，所有 bytes、LF、CR、final-LF、SHA256、Git blob 相符。复制不冒充语义阅读。第二遍 main 按 1–130、131–260、261–390 完整读回，全部 36 个公式和未编号论证重新核对。

55 LF roles、27 LF 十组请求、13 LF author readback、663 LF source manifest、581 LF author freeze、191 LF received helper 的文本及五件 acquisition JSON 共 187 LF 均已完整读。该 helper 从未执行。逐件 52 项的当前全文／本人此前全文／当前选读／仅字节身份区别见 source-object-coverage.json，不继承作者或 root 的阅读。

本次新全文阅读 GM 201/114、FRA 207/123、peer335 RM 404/176、GRC 369/137，共八件 1731 LF；TPG-v1 context 主文 371 LF 也完整读，仅核比较字段和不作为前提的边界。SWQ、PT、SG 的六件 1307 LF、CMS 233/207 和其他旧核合同复用我本人刚冻结或更早已记载的完整阅读。CFK main 155–350、review 105–211 本次再次选读；SSG main 333–395 本次再次选读，其完整 421/261 早已本人读过。

本人随后在作者指定的 fixed f6a7a55ef8675b83486f9123b1b1ed530279616f 实做 15 GET：1 commit、6 direct trees、8 whole mathematical bodies；0 failure、0 retry。八件完整 UTF-8 均与我已全文读的收到副本逐字相同，也与实际 work tree 的 blob/size 相符。真 commit.tree 为 7f90d6685c347e66bc527063b15898b531af7b3c，parent 为 43b2ffad1475c090ffcb5bae8252c2fbd3900af4。这不是当前 main 全仓库重新审计。

## 2. MPC1–3：同一原测度、真实 j 与保留的整数核

原实验先按 \(\pi_w(a,b)=w_aw_bG_{ab}/V\) 取有序 generating pair，再取独立 sourced current 与 vacuum current；另一个有序 target pair 独立同分布。两个 prior 都是原完整图的 prior，均保留对角与碰撞标签。源的 symmetric difference 只控制边界奇偶，不删除物理 marks。\(V>0\) 由非零非负源及 on-site covariance 保证；零 prior sector 不制造未定义 conditional law。

普通完成后，给定完整整数 record \(\beta\)，未额外选择的两条剩余 current 在 \(H_\beta=\mathcal G\setminus F_\beta\) 上确为空源且独立。但物理核仍是
\[
 K_{\mathcal G}(z_1+z_2+m_1+m_2).
\]
所有 exposed 正整数、正偶数边、全部顶点及 isolates 都保留。这是本人已读 IH／OC／NFK／SSG 的原合同，不是把 physical spins 变成剩余图的两份 fresh Ising spins。

一般 pre-color current-measurable \(j\) 可依未观察 currents；此时给定 \(\beta\) 的物理 posterior 是
\[
 \frac{E_{\mathbf P}[jK_{\mathcal G}(N;\cdot)\mid\beta]}
      {E_{\mathbf P}[j\mid\beta]}.
\]
只在 record-measurable \(j\) 时，j 才能从这个 ratio 中约去。MPC 后续固定-data 证明和 \(j\le B\) domination 都允许一般 j；没有把普通 residual-vacuum 的原条件律误用到这种选后 posterior。

MPC3 的 completed subclass 保持真正的 answered decreases \(L_k-L_{k+1}\)、原 proper stop、原普通 future 和实际 \(0\le g_k\le1\)。规范化 auxiliary hit 核只能贡献它实际的条件概率，不能把 future 因子搬入 predictable compensator。原界为 \(j\le1_A\xi\)，只有已经指定的 bounded sector 才给本轮 B。文稿没有证明全局 \(\xi\) 有界，也没有把 LH hit 等同于 \(\mathsf C_N(w,v)^2\)。

## 3. MPC4–6：固定 coins 后的 signed connectivity 真正单调

条件于完整实际 N，将其每个完整正支撑分量收缩；isolates 也是分量。抽原独立 Bernoulli coins 并固定后，q 仍是各 current 分量上独立的 fair signs。成功 coin 只有在两个端点同 q 时才加入 \(\Omega\)。先抽 coins 是相同 kernel 的重新排序；既无新的 joint，也没有把条件于 \(\Omega\) 的 q 说成独立。

对 \(f_{ij}=q_i1_{\{i\leftrightarrow j\}}\)，固定 root q 为 plus 时，其他坐标从 minus 改 plus 只会增加 plus paths；root q 为 minus 时只会减少 minus paths，所以数值只能从 −1 升到 0。改变 root 本身时，旧值属于 \(\{-1,0\}\)，新值属于 \(\{0,1\}\)。这同时覆盖另一个 endpoint。\(i=j\) 时就是 q_i。整体颜色翻转保持 connection 并反号，因此均值为零。

有限独立 fair-sign 的 association 在文稿中有完整归纳。条件于最后一色，两个条件协方差非负；两条件均值的协方差为
\[
 \tfrac14(E[f\mid+]-E[f\mid-])
          (E[g\mid+]-E[g\mid-])\ge0.
\]
条件均值也沿最后坐标单调，故归纳闭合。于是每个固定原 coin configuration 都有 \(E_q f_{ij}f_{kl}\ge0\)。这不是 current-support FKG，也不是 higher Walsh coefficient 的未证明符号主张。

## 4. MPC7–12：mixed 展开、系数与损失抵消

给定 q、coins 和 N，在 complete augmented components 上用独立 \(\epsilon_D\)。直接展开
\[
 M_a^1M_a^2=B_a+
   \sum_{D<E}(q_D+q_E)A_DA_E\epsilon_D\epsilon_E.
\]
不同无序 pair 的 \(\epsilon_D\epsilon_E\) 正交，同一 pair 的系数平方为 \(4\,1_{\{q_D=q_E\}}\)。与 b 的展开相乘便得到 MPC8 的精确恒等式，包括空类、零质量和重复指标。

\(B_a=\sum_{i,j}a_ia_jf_{ij}\)，故经 q 平均后 \(E B_aB_b\) 的每个源单项式系数非负。保留 i=j=k=l 的项给 \(\sum_i a_i^2b_i^2\)。对于 i<j，两个方向在每个二次和各出现一次，因此保留同无序 pair 的系数恰是 \(4p_{ij}a_ia_jb_ib_j\)，不是 2 或 8。\(p_{ij}\le1/2\) 因 connection 必须同色。

精确 \(\epsilon\) 方差中，用 \(A_DB_D\ge\sum_{K_i\subset D}a_ib_i\) 后，每个 i<j 的保留概率是“同色且位于不同 augmented components”，恰为 \(1/2-p_{ij}\)。因此两部分相加是
\[
 \sum_i a_i^2b_i^2+
 4\sum_{i<j}[p_{ij}+(1/2-p_{ij})]a_ia_jb_ib_j
 =\left(\sum_i a_ib_i\right)^2.
\]
这证明 MPC11 的 mixed 下界，既不使用对 CMS diagonal 的非法 polarization，也不相乘两个 Bessel 下界。

同样的非负系数论证给 fully averaged mixed 源多项式的坐标单调性。令两源同为 v、再逐坐标增至 w，得到 MPC12。对一个 replica 的偶矩，给定 q、\(\Omega\) 后其符号为独立 fair signs；\(\epsilon\) 或 \(q\epsilon\) 均如此，偶矩的源系数非负。条件于 pre-color data 后随机 v 是固定源，因此可先应用该单调性，再积分真实 j。文稿没有声称 augmentation edge 加入时 \(U^2\) 路径单调。

## 5. 第 3 节与 MPC26：无限图完整连接事件的通行已支付

这里是独立审查的关键，而非引用 PASS。本人实际回查 CFK main 第 5–10 节和完整 review 的相应证明。F15–16 只构造有限边整数分布：局部 PGF、fixed-source 正 correlation 分母和有限计数 tightness。仅这两式不足以传递 \(x\leftrightarrow y\)。

CFK 第 5 节明确采用该 critical free 两自旋 colored-FK base 的局部极限及 typed clusters 非渗流。其所需 chain 是 integrated color-bond 的有限能量、Burton–Keane 唯一性、先用局部 path 事件给 connection 上界、再由 critical decay 排除唯一无限 cluster，最后在可数有限 complete-cluster 空间上得 TV。MPC 不新增该 primary 定理；我不宣称本轮重审全部上游论文。

所采用的具体后续步骤确在 CFK 正文内：F17 将**原 current mixture** 的 endpoint component exit 控制为 base FK exit 概率的平方根乘至多 \(\sqrt3\) 的 density 常数；F18 同时控制 fixed-L 的 infinite limit 和 finite-volume limsup，之后 L 才增大。临界 base FK components 有限，故这些 tails 消失。完整 component 加完整边界零与指定 internal integer counts 是有限 cylinder 事件；它们在可数 record 空间上的极限质量总和为一，因此得 F19 的 **marks 与任意固定有限 T 上完整 record 的联合 TV**。这比 cylinder 收敛强，且不是 full infinite-current configuration 的 TV。

MPC 的 fixed generating-sector 提取合法。选择辅助有限源在 a,b 上正，令有限 T 包含所需 x,y，必要时也包含源支撑。F19 中 generating marks 恰为 (a,b) 的事件概率趋向
\[
 \frac{\widetilde w_a\widetilde w_bG_{ab}}
      {\mu(M_{\widetilde w}^2)}>0.
\]
\(a=b\) 用 \(G_{aa}=1\)；不同固定标签用一条有限正耦合 path 得正下界。对联合 TV 限制到此正概率事件并除以其收敛概率，得到原 \(P^{a\triangle b,\varnothing}\) 下的 complete-record TV。该 conditional current law 不依辅助源系数，所以这一步没有替换实际 prior。

\(x\leftrightarrow y\) 是上述完整 endpoint components 的有界函数，故有限 MPC26 左边真正收敛。等价的局部 path 近似，其遗漏由 endpoint component exit 控制，F17–18 已给足 finite-volume limsup。右边只含局部二点／四点 spin correlations，无须新建无限 four-source current joint。所有标签先固定，不能让其随 outer box 或 R 移动。

CFK F21–23 再按原 mark event 恢复每个固定 summable source：固定背景上
\[
 \|\mathcal Q_w-\mathcal Q_{w1_A}\|_{\rm TV}
 =1-V_A/V\longrightarrow0.
\]
其比较保留 conditional current law 和原 ordered pair；附相同核不增 TV。两个独立 pair prior 可逐个恢复，target prior 在不使用它的无选积分中仍恰为一。不同 outer volumes 的完整配置不被宣称 TV 收敛。

Countable q 的 association 则是另一、正确分开的极限。连接是 finite-path witness 的并；相应 f 有界收敛。负 root 的 f 可以向 −1 下降，所以采用的是 bounded convergence，不是误称 f 自身单调收敛。源和 \(\epsilon\) 展开以 \(\|a\|_1^2\|b\|_1^2\) 绝对控制。current critical law 构造、完整 component kernel 与 fixed-R Gaussian 恢复之后，才在该真实法上定义 adaptive record 和 j，不要求一个新 stop 从未证明的有限盒弱极限通行。

## 6. MPC13–17：原强度、双侧比较和随机源矩

始终使用实际完整 \(w_R=e^{-|z|^2/(2R^2)}\)、原 \(\lambda_R=\sum w_RG\)、\(V_R\)、\(W_R\) 与 \(s_z=\alpha w_z/\lambda_R\)。有限盒、删除图、选择后均不重新定义 \(\lambda\)。每个 real R≥1，SSG31 的乘积 Gaussian、配对 shift 和一维积分比较给明确
\[
 c_G=e^{-3/4}
 \left(\frac{\sqrt\pi-1}{1+\sqrt{2\pi}}\right)^3>0,
 \qquad V\ge c_G\lambda W.
\]
上界另用原正定 Gaussian 卷积 \(0\le F_x\le F_0=\lambda\)，从 \(V=\sum w_xF_x\) 得 \(V\le\lambda W\)。这是 MPC28 已明写的旧输入。其原正谱证明也在本次完整读的 GM GM5 中：positive covariance measure 乘正 Gaussian Fourier weight 后仍正，中心 Fourier coefficient 控制所有位移。

**N1：引用定位细化，已核明、非必改。** MPC14 把双侧比较一起简称为 SSG31；该显示式本身只写下界与 \(\mathcal A/V\) 上界。审查采用上述两个实际合同分别支付两边，绝不从下界反推上界或把旧正谱上界认领为 SSG 的新增结果。MPC28 已陈述这个上界输入，收到的完整旧源也证明它，因此没有缺失的数学前提、常数修订或未解决归属问题。

自然双自旋密度仍是 \(h_w\,d\eta\)、\(\eta=\mu\otimes\mu\)、\(\|h_w\|_2\le\sqrt3\)。把独立 target marks 也放进条件期望后，一般 \(j\le B\) 给选后未归一密度 \(h_{\mathfrak F}\le Bh_w\)。真实选后两自旋无需、也没有被当作独立。

原非负源 Wick ceiling 对全部重复标签成立。Cauchy 的具体费用为
\[
 \int U^2d\mathfrak F\le B\sqrt3\sqrt{E_\eta U^4}
       \le3\sqrt3B;
 \qquad
 \int (M_w^r)^2d\mathfrak F\le3BV;
\]
\[
 \int(M_w^r)^6d\mathfrak F
 \le B\sqrt3\sqrt{\mu M_w^{12}}
 \le\sqrt{3\cdot11!!}\,BV^3
 =\sqrt{31185}\,BV^3.
\]
第六矩常数是本稿所需 single-replica sixth moment ceiling，不与 SSG 另一 degree-six 混合矩常数 \(3\sqrt{105}\) 混淆。随机 pre-color \(v\le w\) 先用固定 N 的偶矩单调性，才接上述固定 w 密度估计。

## 7. MPC16–20：真正同池、可观察且归一正确的双线性试验

\(v_\beta\) 必须由 observer 拿到的 record 决定，且 \(0\le v_\beta\le w1_{E_\beta}\)。虽然 g_R 含 latent N，试验的系数并不含 N。实际 Gaussian 输出中的系数为 \(v_\beta(z)/\sqrt{w_zW}\)，故
\[
 \rho_\beta=\sum_z\frac{v_\beta(z)^2}{w_zW}
 \le\sum_z\frac{w_z}{W}=1,\qquad
 S_r=M_v^r/\sqrt{\mathcal A}+\sqrt{\rho_\beta}Z_r.
\]
critical Gaussian 的每个 w_z>0；有限非负源零项按零系数处理而不做 0/0。rho=0 时 v=0、S=0。两个归一 noise 在正 rho 下条件于 pre-color data 独立标准，rho=0 无需定义其 quotient。

合法 observer 是 \((\beta,Y_{E_\beta}^1,Y_{E_\beta}^2)\)，包含相同原 marks／整数 record 给两种物理核比较，不凭空给出未观察 current values、q、\(\Omega\) 或域外 spins。基本 v=w1_E 的系数只需 coordinate mask。该试验使用 partial source \(M_v\)，没有伪装使用完整 \(M_w\)。

整体 q reversal 在固定 pre-color data 下反转第二 replica，同时保留该 kernel，故 U、U_v 均中心化。独立 noise 平均与 MPC11 给
\[
 \int UT\,d\mathfrak F=k\int UU_v\,d\mathfrak F\ge kg_R,
 \quad k=V/\mathcal A,\quad T=S_1S_2.
\]
平方 noise 平均的四项分别是 \(U_v^2k^2\)、两份 single-source second moment 的 \(\rho/\mathcal A\) 项和 \(\rho^2\)。用 MPC12、rho≤1、两份 \(3BV\) 得
\[
 \int T^2d\mathfrak F\le C_2Bk^2+6Bk+m.
\]
这没有漏掉 mixed noise，也没有使用选后 replica independence。

在有限测度 \(\mathfrak F\) 下，以 normalized \(\mathfrak F/m\) 定义 conditional expectation。投影正交性给
\[
 \mathscr E_{\rm nat,pool}\ge
 \frac{(\int UTd\mathfrak F)^2}{\int T^2d\mathfrak F}.
\]
把合法上分母代入，再用 \(c_G\alpha\le k\le\alpha\)，即 MPC20 两个下界。未归一 energy 已含 m，故不额外乘除 m。真实 T 方差为零时也可用正的上分母；m=0 的全部积分和 energy 定为零，不应用 quotient。

## 8. MPC21–23：正且有界的 sine 试验、条件符号和余项

\(F_t=(1+\sin(tS_1)\sin(tS_2))/2\) 的值域为 [0,1]。各 coefficient vector 的 \(\ell^2\) 范数≤1，两个 partial gradients 各≤t/2，合范数≤t/√2，正是文稿给出的合法上界。它不必空间单调；Lipschitz 只对给定 record 的 Gaussian coordinates 声明。

\(\int U=0\) 使 \(r_t=\int U\sin(tS_1)\sin(tS_2)d\mathfrak F\)。独立 Gaussian 平均的两因子各给 \(e^{-t^2\rho/2}\)，乘成 \(e^{-t^2\rho}\)。signed leading moment 必须先给定 pre-color data 积分物理核，MPC11 才保证非负；之后用 rho≤1 将 damping 下放到 \(e^{-t^2}\)。逐 spin sample 上的 integrand 可有符号，不能在那里先降 damping；本稿顺序正确。

余项由
\[
 \sin x\sin y-xy=(\sin x-x)\sin y+x(\sin y-y),
 \quad |\sin x-x|\le|x|^3/6,\quad|\sin y|\le|y|
\]
给出。每个 \(|M_w^1M_w^2||M_v^1|^3|M_v^2|\) 型乘积共有六次幂；以 \(1/6,1/6,3/6,1/6\) 的权重作 AM–GM，积分由 \(C_6BV^3\) 控制。两对称项乘 \(1/(6V\mathcal A^2)\)，恰得
\[
 r_t\ge e^{-t^2}t^2kg_R-(C_6/3)Bt^4k^2.
\]
该 remainder 与不同源的 clipped/tanh 符号定理无关。

若假定 \(g_R\ge g_0>0\)、固定 B、\(0<\alpha\le\alpha_0\)，令文稿中的确定 t² 同时≤1 及 \(3e^{-1}c_Gg_0/(2C_6B\alpha_0)\)，二次误差最多是 leading lower bound 的一半。得到 MPC23 的常数，且 bounded trial squared integral≤m 给 energy≥r_t²/m。g0>0 强制有非零密度和 m；没有在 B=0 或 m=0 时除法。

这是条件性 sufficient interface。本稿自己下一步证明其固定正 g0 前提不能在原 critical bounded-j 家族上成立。TPG 的 fresh-pool bound 只作独立条件比较；MPC 上述证明没有调用 TPG、FFB、QAC、ACM 或一个 full-bulk predictor。

## 9. MPC24–28：完整整数 switching 与两个原 prior

固定 finite total multigraph，并把每条 current link 看作可区分对象。选择只依 total graph 的 canonical x-to-y path，将此路径上 link 的 current ownership 翻转。两种 source splits 从 \((a\triangle b,\varnothing)\) 变成 \((a\triangle b\triangle x\triangle y,x\triangle y)\)，再次操作返回原 split。total 不变，路径选择也不变，所以是 involution。

factorial current 权重在固定 total 下对应所有 link-coloring 的 multiplicity。上述双射保持每个 total 的权重。在右边，x≠y 的第二条 current 本身有 x,y 两源，必强制一条有限 connecting path；因而右边无需另留 connection indicator。x=y 用 empty path、certain event；a=b、跨 pair 碰撞、四点全同都由相同 parity calculation 覆盖。零 sector 用 raw partition identity，而不除零 correlation。

这证明 MPC25，归一后为
\[
 P^{a\triangle b,\varnothing}(x\leftrightarrow y)
 =G_{xy}\mu(\sigma_a\sigma_b\sigma_x\sigma_y)/G_{ab}
\]
在 supported sector 成立。其 critical 非局部 passage 已由第 5 节的实际 F19 核定，不再次假设无限 four-source switching law。

乘**原** generating prior 恰消去 G_ab；对全部有序 a,b 求和得到 \(\mu(M_w^2\sigma_x\sigma_y)\)。独立 target (c,d) 仍按完整原 prior 积分为一。因此
\[
 E_{\mathbf P}\mathsf C_N
 =V^{-1}\sum_{x,y}w_xw_yG_{xy}\mu(M_w^2\sigma_x\sigma_y).
\]
这是无选原期望；直到 MPC34 才以 j≤B 控制有选量。没有把 j 移出一个含 j 的等式。

全部重复标签下 Wick 上配对给
\[
 \mu(M_w^2\sigma_x\sigma_y)\le VG_{xy}+2F_xF_y.
\]
除以外面的第二个 V 后，第一项是 \(\mathcal B_G(w)/V\)，两个 crossed terms 用 \(F_x,F_y\le\lambda\) 与 \(\sum w_xw_yG_{xy}=V\) 给 \(2\lambda^2/V\)。MPC28 保留了这个额外项；只估 bubble 不足以证明所需 d_R 衰减。

## 10. MPC29–34：两个分别支付的 critical 比值、Jensen 与 Hölder

SG 的 \(\chi_N\) 是同一 infinite critical free state 的空间截断和，不是换着盒子的 Gibbs susceptibility。本人补充准备已完整读 SG202 与 peer332 review164，并实际打开 DCP v2 指定 setup/MMS-IR/Definition 1.1/Theorem 1.3 及其至 (1.19) 的推导。这里仅采用原 SG 明列的
\[
 G(z)\le C/(1+|z|_\infty),\qquad \chi_N\ge cN^{4/3}
 \quad(N\in\mathbb N,\ N\ge1).
\]
不采用未读的 strict-growth main，也不把 broader review 的 extra proof 代替该 main。MPC 作者没有新读 primary；本人的上述 bounded primary 阅读属于本人的 pre-candidate preparation。

对 real R≥2，\(\lfloor R\rfloor\ge R/2\)，其立方盒内 w≥e^{-3/2}。故 \(\lambda_R\ge cR^{4/3}\to\infty\)，且 W_R→∞，全实尺度成立。fixed L 下的短 displacement bubble 用 \(\sum_xw_xw_{x+z}\le W\) 和 G≤1 给 \(|B_L|W/V\le|B_L|/(c_G\lambda)\)；长 displacement 用 \(G^2\le\varepsilon_LG\) 恰给 \(\varepsilon_L\)。因此 MPC30 正确。

另一条独立分解是 \(\lambda/W\le |B_L|/W+\varepsilon_L\)，再用 \(V\ge c_G\lambda W\) 得 \(\lambda^2/V\le\lambda/(c_GW)\to0\)。两式都是先固定 L、令全实 R→∞、再 L→∞；单独 \(V/W^2\to0\) 并不能推出第二个比值。故 d_R 的两项均已支付。

令 \(X_N=\mathsf C_N/V\ge0\)。CMS diagonal 或 MPC11 给 \(X_N^2\le E_NU^2\)，再在**同一 kernel** 下 conditional Jensen：
\[
 X_N^4\le(E_NU^2)^2\le E_NU^4.
\]
按原无选 \(\mathbf P\) 平均，利用自然 \(h_w\eta\) 密度及 \(\mu M_w^8/V^4\le7!!=105\)，得到
\[
 E_{\mathbf P}X_N^4
 \le\sqrt3\,(E_\eta U^8)^{1/2}\le105\sqrt3.
\]
并未认为 X_N 与 U 同分布。eta 下 replica independence 只用来算 \(E_\eta U^8=(\mu M_w^8/V^4)^2\)。

对 \(X^2=X^{2/3}X^{4/3}\) 以 exponents 3/2、3 作 Hölder，恰得
\[
 E_{\mathbf P}X_N^2
 \le (E_{\mathbf P}X_N)^{2/3}
      (E_{\mathbf P}X_N^4)^{1/3}
 \le(105\sqrt3)^{1/3}d_R^{2/3}.
\]
再用路径上的 \(\mathsf C_N(w,v_\beta)\le\mathsf C_N\) 与真正 j≤B，就有 MPC34 对所有池规则、一般 current-only j 的上界。这一步不使用 record-only residual-vacuum contraction。CMS ordinary-bubble 的更窄 record-measurable 合同没有混入。

\(\sum_KW_K^4\le(\sum_KW_K^2)^2\) 同时覆盖旧 CW 证书。该 upper estimate 没有控制 CMS／MPC 精确分解中额外 augmentation terms，更没有控制在证书**之上**的 \(U^2\) 或 energy。下界证书趋零和 QAC／ACM 在另一个完整 collapse premise 下的 positive selected moment 可以同时成立。

## 11. MPC35–36：离散、全实 R 的 rate 与增长 B

一维平移 unimodal Gaussian sum 不超过 one maximum term 加全实积分，对任意 shift 成立，包括 half-integer。三坐标乘积及精确 square completion 得
\[
 \sum_x w_xw_{x+z}
 \le(1+\sqrt\pi R)^3e^{-|z|^2/(4R^2)}.
\]
这不是把 lattice sum 换成 continuum equality。作为核对，其 shift lower bound 没有在此冒用；这里只需要 uniform upper bound。

\(\ell^\infty\) 第 n 壳有 \(O((n+1)^2)\) 点，IR² 的 \((n+1)^{-2}\) 正好抵消壳数。Euclidean \(|z|^2\ge n^2\)，故其 Gaussian 加权和为 \(O(R)\)。同样一次 IR 给 \(\lambda\le CR^2\)，且立方盒保留及 product Gaussian sum 给 \(cR^3\le W\le CR^3\)。

于是 \(\mathcal B_G(w)\le CR^4\le CWR\)，原 \(V\ge c_G\lambda W\) 和全实 \(\lambda\ge cR^{4/3}\) 给
\[
 \mathcal B_G(w)/V\le CR^{-1/3},\qquad
 \lambda^2/V\le CR^{-1},\qquad
 d_R\le CR^{-1/3},\qquad
 g_R\le CB R^{-2/9}.
\]
bounded interval [1,2] 由正 on-site \(V,\lambda\) 和 bounded Gaussian sums 吸收到常数。常数可依固定模型，不依 R、池规则或选择。

对增长 B_R，实际证明保留 \(B_Rd_R^{2/3}\)；由所示统一 rate 可推出 \(B_R=o(R^{2/9})\) 时消失。这是 sufficient condition，不宣称临界增长阈值、最佳 exponent 或对所有增长 B 都趋零。也没有把 qualitative CLT 用在变密度上。alpha 并不进入证书衰减，因此规定 alpha_R 趋零不需要额外 current convergence rate。

## 12. 新读比较来源、角色和执行历史

GM 的原 pair-plus-vacuum IIC 先作 distant-source limit，再对 deterministic Gaussian root mass 求矩，使用 AR return control 和完整 two-hit identity。其 \(\lambda^2\le EM_R^2\le2\lambda^2\) 不支付 adaptive completed pool 的 g_R；其 limiting deletion-square defect 也不能随意读成 infinite-complement random covariance 的已构造期望。FRA 则是 root-mass-biased physical FK，single-current complete positive component 的 attachment 因子用 \(1-e^{-J}\)，不是本稿 two-current equal-q 的 \(1-e^{-2J}\) kernel。MPC 对两者的区分准确。

SWQ 把 source 与 observation support 在原 \(\mu\) 实验前固定；PT/SCPP 给 single current 的 positive component 配一份 independently fresh original spin。两者都没有识别一般 selected \(E[jK_{\mathcal G}(N)\mid\beta]\)。peer335 RM 的实际 current root law 为 \(w_xG_{xk}/F_k\)，被用于同一原 Gaussian output 上的 likelihood / mean-before-square score；其 finite-R full-path passage 和时间积分费用不等于本稿 selected two-spin posterior 的同池估计。RM 的新完整主文／review 我已读，但没有重审其全部 FE/ID/primary 祖先。

GRC 原 canonical main 为 369 LF，包含两行 publication prefix；其 review 的 author object 为 367 LF，两者身份不合并。GRC 的 positive upper/lower logarithmic-density 选择集、proper-Q root moments 及 completed approximation clock estimates 未用于 MPC。MPC 所用 all-integer 弱 SG 已在直接旧源核定。AE273/112 本次只是被 52 项包绑定且 byte-verified；未读、未采用、未作比较。

TPG-v1 371 LF 本次完整读的目的，仅确认它所述 fresh-pool observer 也有共同 \(\beta\) 与两份同池原强度 Gaussian coordinates；其 proof 尚有自己的 review／attribution 路径，不获得本轮票。其冻结旧措辞把 SSG／QAC 一并称为 coauthored 的问题，MPC roles 已明确留给 TPG 单独处理。本人实际全文读的 SSG 原 ledger 36 LF 明确 selected_spin_route 是 SSG sole author；CMS 则有 root 与 selected 的共同贡献。本稿没有重复 TPG 的错误归属。

当前 root 在 MPC 前只提供旧源 locator、研究方向与作者侧 completeness checks，并在形成后接触候选，不能充本轮独立票。本人自己曾完整审 MSB、QAC、ACM，已完整读 SSG/CMS review；这些是真实旧 source roles，不使我成为 MPC 作者，也不增加 MPC 票数。我未向作者提供 MPC 新证明、常数修补或 candidate repair。其他 agent 的接触史不变成本人的行为。

工具仅用于只读 retrieval、文本展示/search、自己的 JSON/UTF-8/hash metadata 及本隔离目录新文本写入。所有 Python 均通过 uv run --no-project python。没有 mathematical program、graph enumeration、symbolic checker、simulation 或 received helper 运行。两个本次组合展示出现 clipping：GRC review，及后来的 roles/request/readback 再读组合；随后分别小范围完整显示并补齐。一次工具说明条目因组合结果大小未显示，随后重新完整读取。具体记录在 contact-and-execution.md；不把作者的 404、LF aggregate 初次错误或旧 prep 的失败冒记成本人的新失败。

## 13. 最终 disposition 与原问题边界

全稿没有发现 mandatory correction 或 unresolved blocker。N1 是已支付合同的引用定位细化，不形成新的作者证明，不改变本次候选身份。所有边界：zero measure、zero source coefficients、rho=0、empty pool、isolates、on-site／cross collisions、current-only selection、fixed B 与 growing B、countable Gaussian sources、fixed-source outer limits及 real-R limits，都在以上相应论证中处理。

接受 MPC 的 mixed theorem、同池合法下界和 raw current certificate 衰减／rate。不能将其扩写为实际 terminal prediction 消失，不能将 conditional positive-g interface 当作已经支付，不能把 full-bulk 正 Gaussian 预测当 native surplus，也不能把 QAC／ACM 的 conditional selected moment 改作无条件原题结论。

原题仍要求同一个 prescribed critical free nearest-neighbor \(\mathbb Z^3\) state、固定 \(\Delta_\sigma\in(1/2,1)\) 与 c>0、无 subsequence 的全部 real mesh \(\mathcal S'\) 极限、每个 real Schwartz mixed moment、scalar OS 与 clustering、至少一个 non-Gaussian test、光滑规范化 off-diagonal correlators，以及包括 special conformal transformations 的完整 Möbius covariance。MPC 不证明其中尚未支付的这些主要求。

本完整审查及 coverage／source／execution 是新独立结果；收到的 MPC-v1、作者 52 项、旧 39 件 fresh prep 与 18 件 supplemental prep 均保持原字节。最终 self-read、实际 freeze 时刻、每件精确身份和 preservation check 由本目录 review-freeze.json 及交付记录给出，不在这里预填未发生的动作。

### 直接采用的固定来源入口

- [CFK main](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-fk-completion.md)，blob bcbf5e6f78a4c0690b70fbdae0c89cd13d2d329a；[完整 review](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/current-fk-completion-review.md)，blob 07bd84d90ebf07038b6f313ba83ec99fc6174f55。
- [SG main](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md)，blob 4e52753101323f8d104c95965d2e9829aebdff97；[peer332 完整 adoption review](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-susceptibility-growth-adoption.md)，blob 22771a99697143861cf82558d14db4f56ecc305f。
- [GM main](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-root-mass-in-the-original-current-iic.md)，blob 6f15078051f2ec33aea6da8f1c5ada7d7790233f，GM5 的原 Gaussian 正谱合同。
- [Duminil-Copin–Panis v2](https://arxiv.org/html/2404.05700v2)，仅本人 frozen supplement 实际记录的 setup/MMS-IR/Definition 1.1/Theorem 1.3–(1.19) 范围；没有新增 whole-paper 审计，也没有复制其全文或页图。
- SSG exact main blob b2be1b6e26c1d06df062bf8b198a75efac35821f、完整 review 73f402f612cca607eded085a40a31e9600db883c；CMS exact main b751da2f3e8f6d27a6cdde3df8d01a06be11a5ed、完整 review 1c36a6318d4cf39d91bd36fb48ebcbc53fd76ef8。完整路径、own prior reading、candidate byte identities 与其余 NFK／NPF／LH／IH 来源见 companion records。
