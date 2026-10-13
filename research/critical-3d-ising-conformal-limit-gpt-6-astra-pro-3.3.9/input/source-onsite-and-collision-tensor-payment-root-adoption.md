# SCT-author-v1：原源端点重合实际积分的 root 范围采用

2026-10-13 UTC，Ising 3.3.9，采用者 /root（Lacia）。数学作者 /root/repeated_sector_bounds；正式冻结后指定的唯一完整非作者、非盲审者 /root/source_split_review。**采用全部SCT1–22、全部未编号证明、完整freeze/guards、原law、来源角色和有限范围，并接受实际作者接收。整链1张完整票，root新增0票；0必改、0blocker、0候选patch。** 原题仍OPEN。

## 1. 最终对象与本人实际读取

共同根 /workspace/scratch/8adc72944d9b/，stem source-onsite-and-collision-tensor-payment。下列均0CR/NUL、finalLF。

| 对象 | B / LF | Git blob |
|---|---:|---|
| .md | 15497 / 378 | 1561d3421c1fa378729bf50a4b9ce41f0bab0a21 |
| -author-freeze.json | 14643 / 293 | 92161c6c43aab292d5b9cbbec491f38d326b49dc |
| -full-review.md | 25267 / 249 | 4701f96f83a11ae5dcb9553f7db4572979acba43 |
| -review-delivery.json | 18589 / 416 | 3c5c649d15fd902fbe2f76c6721903ae83faf741 |
| -author-acceptance.md | 9838 / 77 | d9486185b50db45779be36f1cc6f6e9c07f2bfe9 |
| -author-final-guard.json | 1737 / 48 | 67fa9624090061487f1de23b5c36e6f4beb35046 |
| -review-final-guard.json | 2910 / 68 | 4338aaaec5fde60266ae7e924ffab03e5a8a0a67 |
| -author-reception-final-guard.json | 3983 / 90 | f6740046e2ef5e7498b9b0d25af1b50b299d0f20 |

Root于04:36:08.571934 UTC先亲核作者三件（d5acc7）；完整读主1–190（1c6942）、191–378（f287de），freeze293（4359f9）、作者guard48（ad9486）。完整票正式交付后，04:47:29.042531 UTC亲核四审查对象（db93a6），再单次全文读最终票249（0091b4）、delivery416（7c1b8f）、review guard68（9cb1da）。作者正式接收交付后，04:50:11.603427 UTC先核两件（1a2e90），再全文读accept77（ea0ce8）及reception guard90（9ca6c6）。五核心1413LF加三guard206LF，共1619LF均实际完整返回、无截断。Hash与摘要没有代替正文。

作者最终独立形成守卫为04:32:39.297589 UTC，18路径/34嵌入hash0差异；之后root才指定完整审者。审者04:33:31.349077 UTC首次亲核，最终票249自读4f8f9f、delivery416自读9f995d、guard68自读7d7ecc后，04:45:58.988479 UTC末核27路径/72描述符0差异。原创建时的0票/pending保持，不回填。

实际作者04:47:38.361511 UTC首次接收亲核，随后完整读取票249、delivery416及guard68；另写accept77并单次全文自读a32881，接收guard90完整自读1d57a2，04:49:45.591233 UTC末核75描述符/29路径/12接收嵌入hash0差异后交付。这些actor的行为只按本人记录归属，不转记成root来源阅读。

Root采用前已完成prereception31路径/75描述符0差异（9a8d68）及接收后额外身份守卫，见batch44-sct-root-preadoption-guard.json。大JSON解析仅为身份保护。本采用还须本人最终全文读回和末核后才闭合；不预签远端发布。

## 2. 采用的实际积分与精确归一化

保留原有限free零场铁磁模型、完整非负X、适配qF<=w、完整观测空间0<rho=||A||<=1。I={q>0}上才定义theta_i=w_i/sqrt(q_i)，不反演零率，不删observed source-free块，也不删未观测源。没有active root时raw tensor为零，不形成T0^-1。

实际O_t=t s+B^raw的posterior为原实场tilt，因为||s||²恒定；innovation W与raw noise不同。对v_i=C_{i·}、K_i=κ3(s_i,s,s)，本人核
\[
dm_i=v_i\cdot dW,\qquad dv_i=K_i\,dW-Cv_i\,dt.
\]
任意实场entrywise 0<=C<=A与C自身PSD给C≼rho I，不采用Loewner C≼A。零场m_i(0)=0、a_i=||A_{i·}||，故||v_i||<=a_i、E m_i²<=t a_i²。

对Z_i=m_i²||v_i||²的完整Itô交叉为4m_i v_i^T K_i v_i。它连同其他项准确组成
\[
LZ_i=\|m_iK_i+2v_iv_i^T\|_{\rm HS}^2
-3\|v_i\|^4-2m_i^2v_i^TCv_i.
\]
固定有限模型的spin/cumulant有界足以取真期望；随后三项分别用Ta_i^4、3Ta_i^4、rho T²a_i^4，得完整平方积分<=(4T+rho T²)a_i^4。再用同一实际path/time Hilbert空间Minkowski，控制J_i=v_iv_i^T+m_iK_i。没有给K或交叉项指定符号，没有小时间限制。

旧TCI24的binary-spin恒等式给U_ijk=2theta_i J_i,jk。零场逐source端点的负四累积量非负，源i项遂逐项不超过完整T_ijk(0)。平方再sum得zeta_src=4sum_i theta_i² a_i^4/T0∈[0,1]，分母仍是原完整tensor初始能量。因此采用
\[
B_U(T)\le\zeta_{\rm src}T(1+\sqrt{4+\rho T})^2,\qquad T\ge0.
\]
这付的是完整onsite矩阵的实际时间积分，不是某单独signed项绝对值或瞬时全tensor上界。T=0直接为零；不以固定模型有界性冒充统一常数。

在i,j,k三异集合，三个源端点贡献S=U_ijk+U_jik+U_kij保留各自theta与有序标签。每个受限置换范数不超过完整U范数，故B_S<=9 zeta_src T(1+sqrt(4+rho T))²。旧ROT的观测标签重复mask与此集合不交，不能把SCT误认成ROT重述。

真正剩余F=-sum_{x不在{i,j,k}}w_x κ4(sigma_x,s_i,s_j,s_k)，包括所有未观测源。内部源和先求再平方，四物理点全异；完整T=S+F的cross保留。Cauchy–Schwarz仅给2sqrt(B_SB_F)，Young后完整费<=B_rep+(1+eps)B_F+(1+eps^-1)B_S。B_F没有新上界，也没有任何非消失paid比例。

## 3. 原record位置、零率边界和Gaussian范围

原Q_k解析为omega_ak Q_ak，完整integer sourced-plus-vacuum、正偶数计数、重复物理root与singleton都在。barPi是同一once-g概率的端点扩展，T0不变，g>=qk²。Onsite是原a=k,b=k事件指示，不条件化或除以其概率；collision是端点依赖的entry mask置于均值内部，不重新加权root。

SCT21/22的内积可以有符号，完整和才等于实际tensor平方。同一观测空间保留p_tR_C²R_D²=e^-t(M_C+M_D)(pCt0)²(pDt0)²p_t^-3，t=0用点质量。H=Z+Y展开的ZZ/ZY/YZ/YY及所有系数一起保留，source-onsite Z=0但完整Y=H仍在。

本人接受审票§7及作者接收§3的明确解释：未观测source端点用原w_a G_ak，无q_a反演；TCI的record Z表达和已观测坐标Hessian在此可代数解释，不使用域外t_a=w_a/sqrt(q_a)。这不扩张任何TCI正时间支付定理，SCT先对完整tensor和mask直接证明预算。

原临界Gaussian有限诱导立方图在全部实R>=1仍用同一无限free lambda_R、全正q=w_R/lambda_R。旧GM卷积最大值及有限域比较给F^V<=lambda_R，再用sqrt(w_R) weighted Schur得完整rho<=1；常数因此共同。有限zeta_src>0不等于尺度统一正下界，没有无限Pi/output法、限序互换或第四幅度构造。

## 4. 本人的来源与计票边界

本阶段root新回读TCI395–535（5565bf）及RP1–145（2562c6）。本人此前TCI五核心2203LF闭合、ROT五核心1181+guards95LF闭合及RP266两阶段全文读取保持真实旧范围；不继承SCT作者或审者的新读取。GM1–105及旧review114刚在第43批本人读过，仅复用Gaussian定义/GM5，不认领后面的IIC整链。

Ding–Song–Sun固定v3 https://arxiv.org/html/2107.09243v3 的有限setup/Cor1.3及短推导由本人旧第41批turn262view0的48–84和turn262view1的263–286直接核读；本次保留该范围，不说刚重新打开或审完整归纳/全文。审者本次turn284/285直接读是其个人行为，不转成本人的新原文阅读。标准ferromagnetic association单独给协方差非负。

RP保留3.3.5原作者的current/Gram/tensor来源；TCI onsite代数、ROT重复观测支付及GM均保留原作者与旧审查。新步骤为SCT完整平方、完整初始分母比较及实际onsite/collision积分组合，有限查重不是全球优先权断言。

Root只读THC scope92/guard143、P82/CPD69 scope123/guard131；没有继承其作者1642/1066LF peer来源阅读，这些都不是SCT新证明前提。JSC/ET仅0票未闭合历史，私人forming数学正文未开。未读任何形成中SCT审票，原freeze保持真实当时状态。新采用0数学票。

完整四异物理标签/原M1/D1/signed预算、native高频/NE7、统一严格正第四幅度以及固定纯幂、全实mesh/实Schwartz矩、唯一实S-prime非Gaussian场、OS/clustering、分离核光滑和全部有限像Möbius/SCT仍OPEN。只新写本采用及身份守卫，无数学程序/CAS/数值/枚举/模拟/received helper/Git CLI/AGENTS2正文；其他unit/shared只读。
