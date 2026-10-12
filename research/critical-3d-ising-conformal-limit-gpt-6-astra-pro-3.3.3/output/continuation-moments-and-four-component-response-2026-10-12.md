# Ising 3.3.3：矩、密度成本与四分量响应接续

2026-10-12 UTC。原始三维临界非 Gaussian 共形标度极限问题保持 **OPEN**。本批采用两个分别完成全文独审的精确对象：root 作者的 **MCE-v1** 与 selected_spin_route 作者的 **FCC-v1**。source_response_route 与 main_frontier_audit 分别完成一个独立非作者审查，均为 PASS within stated scope，0 必改、0 阻塞、0 候选修补；这两票不合并为第三票，也不升级各自来源的旧结论。

完整证明、全部来源、候选前准备、独审逐公式记录和作者接收均由[本批证据包](../input/moments-and-four-component-response/README.md)定位。本报告是采用与接续说明，不代替任何原证明或独审。

## 1. 原目标与本批实际位置

模型始终是零场、最近邻、临界自由态的原 \(\mathbb Z^3\) Ising。原题要求固定 \(c>0\)、\(\Delta\in(1/2,1)\)，使 \(c a^{3-\Delta}\sum_x\sigma_x f(ax)\) 在全部正实 mesh \(a\downarrow0\) 下收敛到唯一完整 \(\mathcal S'\) 律，具有全部 Schwartz 混合矩、OS/clustering、非 Gaussian 性、分离点光滑核与完整 Möbius/special-conformal 协变。子序列、经典 \(\Delta=1/2\)、更换核或另加一个未支付的响应假设，都没有替代该目标。[原始问题](../input/problem.md)

上一批 MPC 已在保留两条原有序源先验、真实整数电流、原普通完成及原 \(K_G\) 的条件下，证明合法同池 Gaussian 试验，以及原 raw-current 证书的一阶衰减 \(d_R\le C R^{-1/3}\)。本批研究这个证书能控制到什么程度，以及实际混合矩中哪些分量项仍可能承载响应。[MPC 完整证明](../work/mixed-source-pool-prediction-and-current-certificate-decay.md)；[MPC 完整独审](../work/review-mixed-source-pool-prediction-and-current-certificate-decay.md)

## 2. MCE：原测度下的指数矩及密度成本

固定原完整整数电流 \(N\)，令 \(C_N\) 是 raw components 的非负质量平方和，\(A_N=E_N(M_w^1)^2\) 是同一个真实物理核下的条件二阶矩，\(V=E_\mu M_w^2\)。记

\[
X=C_N/V,\qquad Y=A_N/V,\qquad d=E_{\mathbf P}X.
\]

这里 \(\mathbf P\) 保留两原 ordered pair priors，所有物理标签碰撞及原 pair-source-plus-vacuum current；物理边际仍按 SSG 的 \(h_w(\mu\otimes\mu)\) 处理。副本独立仅在未偏置的 \(\mu\otimes\mu\) 中使用，不在 selected 或记录条件物理律中假设。[MCE 全文及来源](../input/moments-and-four-component-response/mce/author/current-certificate-exponential-tail-and-density-cost.md)

MCE1–9 从 CMS 的条件下界和原非负源 Wick 上界得到

\[
E_{\mathbf P}e^{X/4}\le3.
\]

对于 \(0<d\le1\)、\(\ell=\log(e/d)\)、任意实数 \(p\ge2\)，MCE9–12 给出显式估计

\[
E_{\mathbf P}X^p\le A_p d\ell^{p-1},\qquad
A_p=(4p)^{p-1}+3(4p)^pe^{-p}.
\]

零 \(d\) 分支单独为零；\(d>1\) 时使用原有限指数矩，不能使用这个对数公式。已有 CFK/FRA 的矩、指数尾和阈值分割方法被明确归属；这里采用的是本模型、原核与上述 score/密度成本的完整具体证明，不申报这些方法的首次发现。[MCE 独审第 2–5 节](../work/review-current-certificate-exponential-tail-and-density-cost.md)

对真实非负完成密度 \(j\le B\)，以及原 pre-color \(0\le v\le w\) 的混合 raw score，MCE13–18 推出

\[
g_R(v):=E_{\mathbf P}\!\left[j\frac{C_N(w,v)^2}{V^2}\right]
\le A_2 B d_R\log(e/d_R)
\le C B R^{-1/3}\log R
\]

（最后一个式子是全部实数 \(R\) 的最终范围）。因此 \(B_R=o(R^{1/3}/\log R)\) 足以使这个证书消失。若改用原 \(L^q(\mathbf P)\) 范数 \(J_q\)、\(q>1\)、\(q'=q/(q-1)\)，则

\[
g_R(v)\le A_{2q'}^{1/q'}J_q
d_R^{1/q'}\ell_R^{2-1/q'}.
\]

所有范数成本都须在实际原测度和所声称的 sector 中支付；未归一化密度不能自动改成归一化 selected 概率。[MCE13–18 及完整审查](../work/review-current-certificate-exponential-tail-and-density-cost.md)

MCE19–27 还证明

\[
E e^{Y/8}\le1+\sqrt3<3,\qquad
E e^{(X+Y)/16}\le3,
\]

及任意实数 \(r\ge1\) 的

\[
E(XY)^r\le D_r d\ell^{2r-1},\qquad
D_r=(32r)^{2r-1}+3\,4^{-r}(32r)^{2r}e^{-2r}.
\]

同一估计适用于 \(\bar X=E[X\mid\mathscr H]\)、\(\bar Y=E[Y\mid\mathscr J]\)，其中两个 pre-color 条件字段无需相同或嵌套。真实密度 \(j\) 在原 \(\mathbf P\) 上通过 Hölder 处理，不被移入较粗的条件平均。将这些估计用于一个新的实际 pool domination，仍必须先证明那项 domination。[MCE19–27](../input/moments-and-four-component-response/mce/author/current-certificate-exponential-tail-and-density-cost.md)

## 3. FCC：整个 CMS 下界证书与四分量余项

CMS 的显式下界右侧是 \(\mathcal L_N=C_N^2+4J_N+4T_N\)，它满足 \(\mathcal L_N\le V^2E_NU^2\)。FCC5–7 对这个**整个显式右侧**证明

\[
0\le\mathcal L_N\le8C_NA_N-3C_N^2\le8C_NA_N.
\]

令 \(e_R=E_{\mathbf P}(C_NA_N)/V^2\)。FCC8–12 通过真实物理密度和 MPC 的原 critical 输入得到 \(e_R\to0\)，进而对固定 \(B\) 有 \(E[j\mathcal L_N]/V^2\le8B e_R\to0\)。这是全部实数尺度上的结论；没有 Binder-collapse 或正完成质量前提。这个上界不能逆转 CMS 的不等式去上界实际 selected \(U^2\)。[FCC 全文](../work/augmentation-certificate-decay-and-four-component-pool-response.md)；[完整独审第 2–4 节](../work/review-augmentation-certificate-decay-and-four-component-pool-response.md)

对同一个原 \(N\) 和 \(0\le v\le w\)，写真实混合矩

\[
\mathscr T_N(w,v)=E_N[M_w^1M_w^2M_v^1M_v^2].
\]

FCC17 定义了由四个不同 raw-current 分量组成的非负项 \(\mathcal R_N(w,v)\)。其中的四个测试位置来自质量展开，不是另抽的四源先验，也不自动等于 LH 的辅助 hit 标记。其余所有碰撞项的三个成本分别是 \(2C_NA_N\)、\(4C_NA_N\)、\(4C_NA_N\)，因此

\[
0\le\mathscr T_N(w,v)-\mathcal R_N(w,v)\le10C_NA_N.
\]

非负性在规定的原 \(q\) 平均之后成立；没有假定一次增广 realization 的所有符号为正。[FCC13–21 及独审第 5–7 节](../work/review-augmentation-certificate-decay-and-four-component-pool-response.md)

对于实际记录可测的同池 \(v_\beta\le w\mathbf1_{E_\beta}\)，令 \(\kappa_R=E[j\mathscr T_N]/V^2\)、\(r_R^{(4)}=E[j\mathcal R_N]/V^2\)。FCC25 保留真实完成律并给出

\[
0\le\kappa_R-r_R^{(4)}\le10B e_R\to0.
\]

观察者仍只见完整原记录与许可池内 Gaussian 坐标，原 profile 为 \(s_R(z)=\alpha_Rw_R(z)/\lambda_R\)。其合法试验的能量下界是

\[
\mathscr E_{\mathrm{nat,pool}}
\ge\frac{k_R^2(r_R^{(4)})^2}
{m_R+6Bk_R+3\sqrt3 Bk_R^2},\qquad
c_G\alpha_R\le k_R\le\alpha_R.
\]

完整有界 sine 试验、六阶余项、零质量/零源分支和 \(\alpha_R\to0\) 的缩放范围均在原稿及全审中给出。这里仍未证明正的池内 \(r_R^{(4)}\)。[FCC22–27](../input/moments-and-four-component-response/fcc/author/augmentation-certificate-decay-and-four-component-pool-response.md)；[独审第 8–10 节](../work/review-augmentation-certificate-decay-and-four-component-pool-response.md)

FCC29 的 bulk 结论另有完整假设：原给定的 fixed-\(B\)、正质量、Binder-collapse 族才可调用 QAC 的有限估计。正 bulk 四分量量不能由池的上侧比较推出正 pool 量；假定族的存在也没有由 FCC 支付。[FCC28–29 与独审第 11 节](../work/review-augmentation-certificate-decay-and-four-component-pool-response.md)

## 4. 来源、独审与远端保护

MCE 的新证明作者是 root；完整非作者 reviewer 是 source_response_route。FCC 的新证明作者是 selected_spin_route；完整非作者 reviewer 是 main_frontier_audit。Root 对 FCC 只做协调、来源接收和发布。两名作者都已实际完整接收对应审稿并签署接受。两份新候选保持原冻结字节，旧 pending 文字保留其当时时点；实际当前采用另由本批完整审查和接收记录确定。[MCE 作者接收](../input/moments-and-four-component-response/root/mce-author-acceptance.md)；[FCC 作者接收](../input/moments-and-four-component-response/fcc/author-acceptance/selected-author-acceptance.md)；[root 接收记录](../input/moments-and-four-component-response/root/editorial-acceptance.md)

Root 已完整接收 MCE 的 307-LF 主文和 231-LF 全审，以及 FCC 的 301-LF 主文和 288-LF 全审；全部公式与请求覆盖、逐来源实际阅读范围、执行记录和冻结绑定另列。Hash 检查仅证明对象身份，不代替数学阅读。其他 13 个 unit 平等、只读，结论按各自假设、证明和来源判断。[来源与并发核对](../input/moments-and-four-component-response/root/source-audit.md)

上一批 MPC 主提交为 `d20a569c88909c883ca150962e7702fa50651779`，212 个声明路径均已逐件按固定提交完整 UTF-8 与返回 Git SHA 核回；回执提交为 `95d5852857c6943327f23e65faa16b970acc07b1`。随后只读观察到其他 unit 的 `354c85128888d7f3209c3daeb93a1d005400b5ff`；本 unit 子树仍为 `aff1fd55b3f9519fa1dd13a6b1fa75b5c3cee849`。本批实际发布必须继续以届时最新真实根树为父、非强推 expected-parent CAS，并另作完整固定提交读回；本报告不预记这些未来操作已成功。

## 5. 尚未闭合的研究方向

PPD 的 genuine-padding、原生成分量质量和单位噪声池响应稿，以及 LPO 的原 LH 完成记录点态例子，都在单独的完整审查流程中；它们不是 MCE 或 FCC 票的自动推论。Root 另在核查真实单位响应的池质量尾部控制，尚未以本批名义采用。新候选中的条件结果、点态边界和实际固定正总质量平均必须分开。

原路线的实质剩余任务是：在同一个真实完成测度、相同原 \(K_G\)、相同原 profile 下，支付可与确切 native functional 比较的正平均响应；然后仍须完成原非 Gaussian、固定纯幂、全实 mesh 唯一极限和共形/SCT 链。现有证书衰减与分量分解没有完成这些环节。原问题保持 **OPEN**。
