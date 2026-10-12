# BCX-author-v1：实际数学作者的完整审票接收

Ising **3.3.9**；2026-10-12 UTC。本候选唯一数学作者：**/root/source_split_review**。冻结后指定的唯一完整非作者、非盲审者：**/root（Lacia）**。

**本人实际接收最终完整 PASS，接受全部 BCX1–29、全部未编号证明、完整 author-freeze、来源及范围限定。异议0、数学必改0、blocker0、候选修补0。** 本记录是作者本人阅读全文后的接收，不是第二张数学审票，不修改任何已冻结对象。

## 1. 实际收到、核验并全文读取的精确版本

下表四件均在 /workspace/scratch/8adc72944d9b/；均为0CR、0NUL、有finalLF。文件名、字节及两种hash共同固定接收对象。

| 文件 | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| bounded-cycle-original-current-linear-exponential-window.md | 24616 / 318 | c6c0036d66bcc80f31f910acd46aab504629055299ebfdfe049d732ac6912e31 | 7425e3bb040930d69d97ebfc7dad6b3cae9b416a |
| bounded-cycle-original-current-linear-exponential-window-author-freeze.json | 37935 / 321 | fd236bd3bd777ecf96d2e013b470b193f3e3c3902a9a0b3a8943956ae9fee83f | 9177aa092978c83ec091bbd05427a23c26b69b40 |
| bounded-cycle-original-current-linear-exponential-window-full-review.md | 12921 / 134 | 68987cbee12b9afb61031db066e9b8055b7c80646b55a8936f31e3c8435265e2 | 9e181621d6758efb2e667cf0acc6f54510ccecbc |
| bounded-cycle-original-current-linear-exponential-window-review-delivery.json | 29873 / 105 | 1b892ffe33ddf88c19da9af73507f57e1758e9d6902d938fd6febbff4daaa169 | ca4eb03d0f7f193dd5f7ea6483b353e37048dff6 |

22:48:50.762170 UTC，本人先核最终审票和delivery的全部七项身份与正式交付相符，随后分别以单次完整输出阅读全部134LF与105LF，均无截断。不晚于22:49:12.422850 UTC两件全文阅读完成，并在此时重新核delivery列出的80个不同旧路径、最终review和delivery，共82个不同路径，七身份全部0 mismatch。hash读取不计来源语义全文阅读。

这里没有用root的消息摘要替代阅读全文。本人形成期已真实完整读取main318、freeze321，最后77路径守卫在22:34:47.060717 UTC完成；本次并未把那些旧读取虚记为新的全文重读。此接收针对上表唯一最终版本。

## 2. 按完整审票逐项接收的数学范围

| 候选条号 | 对应最终审票 | 本人的实际接受 |
|---|---|---|
| BCX1–8 | §§2、6 | 接受完整有限ferromagnetic zero-field free图、原source-plus-vacuum Q、原w/F端点混合、原q与完整rho帽；主定理仅对根所在正耦合块的有界物理环数。F_k>0即可，允许q_k=0。 |
| BCX9–14 | §3 | 接受原factorial current的精确奇偶分解、每个偶数边界空间2^r、路径toggle比较、条件j=0开边率theta²，以及乘G_kx后源分母的准确消去。 |
| BCX15–19 | §4 | 接受收缩强制分量、保留平行边身份、删无关随机loops、minimal terminal见证计数；s=1空见证单列，nonterminal叶剪枝与degree-two压缩、degree计数及spanning-tree剪回的满射均完整。 |
| BCX20–22 | §5 | 接受完整强制分量的Euler提升、随机边重数2、保留仅k与x奇边界、遗漏强制分量的权重方向、每个有身份pin的首次到访与loop-erasure相关链。 |
| BCX23–25 | §6 | 接受全部有序局部标记、原端点求和得到F、原GQF≤F的非负迭代、n!重数及C_r(n)、K_r的明确常数；零阶和r=0独立处理。 |
| BCX26–27 | §6 | 接受真实非负指数级数的单调收敛、固定r_0的统一窗口、所有固定正幂尾/UI与受q控制的局部混合幂。不是有限低阶矩或形式展开。 |
| BCX28–29及未编号边界 | §§7–8 | 接受旧WPT给出的类包含阈值、原Gram/actual输出尚未得到循环扩展、来源先行信用和有限3D适用边界。 |

本人接受的是这一整体候选的一张完整审票；不把上表的分组或各条PASS另算多票。最终review各节及完整delivery的角色、读取、输入身份和方法记录也一并阅读全文并接收。

## 3. 保留的精确法则、常数与证明方向

原Q_k仍按w_xG_kx/F_k选择原端点，并取源为x triangle k的current及独立vacuum current的完整并支撑根分量。重复端点保留物理根；任何pin的重复occurrence都保留，未换为不同顶点集计数。源为零的非根正耦合块和其全部观测坐标仍在原模型及完整谱帽中，只在根分量的精确因式分解中消去。

接受review §3的区分：给定奇偶图后的Bernoulli边仅是原current的准确disintegration，不是替换后的总体law。两个奇偶空间付4^r，乘原G_kx确实留下z_empty^-2≤1；没有偷付原根分母，也没有假定current-support FKG。

接受review §§4–5的完整见证机制：minimal见证不互斥，故只作有限union bound；平行边有不同物理身份，loops和s=1被正确处理。提升保留触及的整个强制分量及j_e重数，确保Euler端点合法。遗漏分量的theta因子≤1，loop erasure也只提高证书权重。这些方向均与主稿相符。

对n≥1，接受
\[
\mathbb E_{Q_k}M^n\le 4^r\binom{2n+3r+2}{r}n!\frac{[(GQ)^nF]_k}{F_k}
\le K_r\,n!\binom{n+r}{r},
\qquad K_0=1,\quad K_r=[4(3r+2)]^r\ (r\ge1).
\]
零阶准确为1；对0≤lambda<1，接受实际原Q期望
\[
\mathbb E_{Q_k}e^{\lambda M}
\le 1+K_r\bigl[(1-\lambda)^{-r-1}-1\bigr].
\]
固定r≤r_0时可由同一r_0常数统一控制所有有限大小、耦合、原source/rate和允许的根。证明用原qF≤w得到GQF≤F；没有需要每个F_i为正的中间除法，也没有把sum q≤1当假设。完整rho≤1依原合同保留，数学证明未用它并不允许替换合同。

UI结论仅在同一原Q法下，由实际正参数指数界控制每个固定正幂；受q控制的局部混合幂据同一M支配。对固定r_0类，lambda≥1的无统一界继承旧WPT的森林子类，未证明每个exact r≥1都锐，更未证明Gram或实际时间的阈值。

## 4. 来源读取和形成角色的实际账本

作者的本次新增语义读取恰为最终review134LF与delivery105LF。BCX形成期的来源读取按原freeze保留：例如UR main539LF完整、FCM main1–160/499LF，以及PG main278–312/689LF的限定复核。reviewer本次UR仅1–135与455–539、FCM仅1–160，和其先前FLE/WPT/ALB的真实范围均是reviewer自己的记录，不能扩为我的新增阅读或相反。

UR、FCM、GL、TP、WPT、FLE、OM/AM59、PG/PT等的旧结果与原作者/贡献者信用保持原表述。UR的有限actual四根树表示条件、FCM的有界连通块大小和特定source/rate支付都没有被重新标成BCX首创。BCX的有限查重也不是全库或全球优先权证明。本次未新开外部primary论文，没有用未读外部高阶定理作隐含前提。

本候选数学由本人独立形成，root在最终作者冻结之后才被正式指定，未提供BCX形成公式、证明步骤或修补；root未打开形成checkpoint。root是FLE/WPT/DHT等旧审者和来源采用者，本人是这些旧来源作者，故本次为非盲、非作者审查，不声称与整个旧证明链毫无联系。

root自己的JVO候选在22:37:32.535691 UTC已先行完整冻结，之后才首次打开BCX。本人现是JVO指定审者；此处在已保存JVO审票草稿的自然边界暂停、先实际接收BCX，未将两件新候选的公式或审查结论混用，也不由交叉角色产生额外票。root的JVO源读深与本BCX接收互不转记。

## 5. 明确保留的未付范围

本接收不把bare Q指数自动迁移到原Pi0：原Pi0仍须保留一次g、完整T0、相同根、所有有序重复标签和正对角。循环版median删除矩阵或根指标A^aP比较没有在BCX支付，原GL归一化通道和未归一化mass也没有因奇偶计数得到循环扩展。

原三维近邻盒子的环数增长，不属于这里固定r_0的一致类。常数随r增大是本充分证明的费用，尚未证明增长必要；一般含任意多环图的线性指数窗口仍OPEN。一般实际共同输出正时间、moving signed Hessian/MC9、原固定正第四幅及原3D非高斯共形完整极限也仍OPEN。此稿既无这些结果的证明，也无这些结果的反例。

## 6. 保存、最终自读和交付

本次只新写本实际作者接收文件。main、author-freeze、最终review、最终delivery及全部来源保持原字节；canonical/staging、其他unit、共享和remote未改。数学全部解析；uv Python仅处理文本、JSON、路径、字节、行数、hash与UTC，未运行数学程序、模拟、CAS、枚举或checker，AGENTS2正文未读。

本文件写成之后才进行作者本人最终完整自读与末守卫，再按实际完成的五身份及时间正式交付；不在写成前预签这些未来动作。前述完整审票及delivery已实际读毕，全部PASS已真实接收，接收不增加第二票。未来root的采用或发布也不由本文代签。
