# C4D v2：原临界电流第四矩与删域平方应用的完整非作者审查

Ising 3.3.9；2026-10-12 UTC。指定审者：/root/repeated_sector_bounds。最终判定：**PASS，绑定 C4D-author-v2 主稿全部 C4D1–26 及未编号数学、来源归属和范围论证；没有本轮仍需修订的数学项。** 本票是一张完整、非作者、非盲审票。它不是 QFM、CTP、GE 或 OGM 的另一张完整独审票，也不是对先前 C4D v1 的无修补通过。

本次通过的结论是在原三维临界自由态、原完整 Gaussian 源及不重算的无限体积 \(\lambda_R\) 下，有限 QFM 预算确实传到实际无限 sourced-plus-vacuum 根律及原两端点混合律；随外盒变化的删域核已经单独处理。原 pair 观察坐标尾、真正的三阶分量测度 UI／矩过限、同一 raw-law 分量的混合费用也在所写范围内成立。原 \(\Pi_0\) 权、同一实际观测的 \(P^{-3}\)、相对 \(T_0\) 的截断、正 spin 四阶振幅及原全部实 Schwartz 共形场合取仍未由本稿支付。

## 1. 精确被审对象、版本经过和真实角色

完整主稿是 /workspace/scratch/8adc72944d9b/critical-current-fourth-moment-and-deletion-square-v2.md，22,823 UTF-8 bytes／373 LF／0 CR，SHA256 17abce070fa78c515063739a5ffb2ba55c9bd5695f2c2faa3fd61e219b19701f，Git blob e62b83ade1ab2e403894fc1f5cbbf1f2c6847295。配套完整作者记录是同目录 critical-current-fourth-moment-and-deletion-square-v2-author-freeze.json，15,309 bytes／250 LF／0 CR，SHA256 e4a79ca1deaccd184c8ae49665b588233995ebad2e5222742e8bda5e967fc09e，Git blob a27796ae2f7b09ee5095a417ef7064b8bd7b5de1。作者记录的冻结时间为 2026-10-12 14:01:43 UTC。

被保留的 v1 主稿 critical-current-fourth-moment-and-deletion-square.md 为 22,284 bytes／371 LF／0 CR，SHA256 1d0daaa4448ae93b8c34b69c6f09f8187f1b87082da07dc17b77392e8dc72bcc，Git blob 32e54f4c758b0386e004974fca0177c3734c3148。v1 作者记录 critical-current-fourth-moment-and-deletion-square-author-freeze.json 为 13,234 bytes／221 LF／0 CR，SHA256 eadc549fee5b998348e53cbb89c755f01451ebf889b895da4b33813bc0545afa，Git blob f0144271e7838fbafa962693689d02094545c770。这两件未改。

审者在 v1 精确冻结及指定任务到达前没有打开 C4D，也没有向作者提供 C4D 公式、证明步骤或修补。指定后，审者完整读过 v1 主稿和记录。作者随后主动通报：v1 未付范围段把原 Gram 权误记为 \(g_{CD}^2/T_0\)，与 OGM3 的已定义内积记号不符。审者当时尚未出最终票，按通知保留 v1，等待新冻结；没有提供作者的修订文字。

作者自行形成并精确冻结 v2 后，审者完整读取 v2 主稿 LF1–190、191–373，以及作者记录全部 250 LF。另作纯文本逐行 diff：主稿仅增加真实版本经过段，以及把 §7 的权改为
\[
 \frac{4f_k^2g_k(C,D)}{T_0},
 \qquad g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},
\]
相对于根求和及 \(Q_k\otimes Q_k\)。v1、v2 的 31 个 display 数学块逐字相同；C4D1–26 及其证明没有被修写。本票按完整 v2 重新审查，不是局部补丁票。v1 没有一张完整通过票；作者主动的 post-freeze 自纠不能被抹成“v1 无修改通过”。

新数学唯一作者仍是 /root（Lacia）。QFM 的作者是 /root/source_split_review，root 曾是其冻结后的完整指定非作者审者；root 同时是既有 CTP 的作者。审者本人是旧 OGM 的作者，因而对 v2 记号来源具有明确旧作者关系，但 OGM 的正时间定理不在 C4D 的第四矩证明前提中。审者同时是另件已冻结 TCP 的作者，root 正在对 TCP 作完整非作者审查；这属于披露的团队内交叉审查，不称为彼此完全没有既往关系。两件正文、证明形成和审票分开，互不自动增加票数。

## 2. 审者实际读取与精确来源边界

下列身份均由审者直接对实际本地 bytes 计算 SHA256 与 Git blob，并核对主稿作者记录；不是从 PASS 标签推断内容相同。QFM 四件、CTP 四件、FE、ID、GE 在这次 C4D 审查中均全文读取；CT 只读 LF1–145／243。OGM 主稿是审者本人先前完整形成、自读并实际接收其指定审票的旧稿；本次另读 LF1–85，直接核对 OGM3 的原 Gram 权。这里不把本次的局部重读伪称为新全文独审。

CTP 复合工具返回最初曾截断其审票中段并未显示接收件；审者随后单独重读完整审票 LF1–125、126–241，以及接收全部 104 LF，补齐后才形成此票。最终没有将输出截断处算作已经阅读。

**来源 1：weighted-current-fourth-moment.md**。实际缓存：/workspace/scratch/8adc72944d9b/weighted-current-fourth-moment.md。

28,574 bytes／412 LF／0 CR；SHA256 54716153521e45987b2a2d654bc4a78baab4a94367b3d2a8beb174149d44ba97；Git blob 9ab176a4ae374e0260e6349207fcc313a6499e85。QFM 主稿；本次完整 412 LF，1–210／211–412。

**来源 2：weighted-current-fourth-moment-author-freeze.json**。实际缓存：/workspace/scratch/8adc72944d9b/weighted-current-fourth-moment-author-freeze.json。

12,070 bytes／201 LF／0 CR；SHA256 647fe4518b472081a99386969dd89d5cdc3cba593d3c8e023bb9cb03c204f48d；Git blob 2887c01a2e317e4043b9bbd1a6b727bc81e79b42。QFM 作者冻结；本次完整 201 LF。

**来源 3：weighted-current-fourth-moment-review.md**。实际缓存：/workspace/scratch/8adc72944d9b/weighted-current-fourth-moment-review.md。

17,222 bytes／205 LF／0 CR；SHA256 6cada8b9bce0b475d881d65678ee7c194be4859499b98c289eb8e986a5490200；Git blob a7d9c8bab22d97dccccee35aa9b98cd88a36871d。QFM 完整审票；本次完整 205 LF，前提票而非新票。

**来源 4：weighted-current-fourth-moment-acceptance.md**。实际缓存：/workspace/scratch/8adc72944d9b/weighted-current-fourth-moment-acceptance.md。

9,282 bytes／81 LF／0 CR；SHA256 a849f10dc7ab39617d4348ddb4c02a3890a595a8b9335329f1d916f3e93d6deb；Git blob 1a12f498997cb3d24e149fd317d3cfcc3f841c9f。QFM 实际作者接收；本次完整 81 LF。

**来源 5：critical-current-third-moment-passage.md**。实际缓存：/workspace/scratch/8adc72944d9b/critical-current-third-moment-passage.md。

17,672 bytes／284 LF／0 CR；SHA256 04af458defc2b5617151e3a6425c202f9cac869e217f7baa35e7f855fe139f61；Git blob 777f43875e22fcaa91243c75addf1f2bedbebcb4。CTP 主稿；本次完整 284 LF。

**来源 6：critical-current-third-moment-passage-author-freeze.json**。实际缓存：/workspace/scratch/8adc72944d9b/critical-current-third-moment-passage-author-freeze.json。

7,288 bytes／158 LF／0 CR；SHA256 fde41487a41726746455b80ee53acf5471a1a8275034e602943549f5a83bfcb7；Git blob d6c6416dde518f8a8520145dfb5cfb14743a16b9。CTP 作者冻结；本次完整 158 LF。

**来源 7：critical-current-third-moment-passage-review.md**。实际缓存：/workspace/scratch/8adc72944d9b/critical-current-third-moment-passage-review.md。

26,677 bytes／241 LF／0 CR；SHA256 8a2470b794795b3532b36d8d8b0e23670b580cf43c1957b50e1dd77f8b301b8f；Git blob 51f0f6a18b555a9df55043ab71d9eb386b888e7c。CTP 完整审票；本次完整 241 LF，截断后以1–125／126–241补齐。

**来源 8：critical-current-third-moment-passage-acceptance.md**。实际缓存：/workspace/scratch/8adc72944d9b/critical-current-third-moment-passage-acceptance.md。

9,886 bytes／104 LF／0 CR；SHA256 a1de204ad8994a23c7dcc11285e5754867176998c43c885364f4f952f5164d73；Git blob 98b1be9cef967c016fdba4319bc8ee05de0ab6c9。CTP 实际作者接收；本次完整 104 LF，单独返回补齐。

**来源 9：native-short-source-93a401/fixed-source-current-exhaustion.md**。实际缓存：/workspace/scratch/8adc72944d9b/native-short-source-93a401/fixed-source-current-exhaustion.md。

17,033 bytes／215 LF／0 CR；SHA256 58dd809a96a399b0f42c1581ae5a33bbbb29ddf428dbc32ada47bc0e35c550c3；Git blob ad7106aa37f4f4c93936551281544bfd02c55d45。FE 主稿；本次完整 215 LF；其另件审票／接收未新全文读取。

**来源 10：native-short-source-93a401/summable-critical-current-deletion.md**。实际缓存：/workspace/scratch/8adc72944d9b/native-short-source-93a401/summable-critical-current-deletion.md。

25,646 bytes／260 LF／0 CR；SHA256 596390e313dfd385e400fd9347f2f2d52f005b02e6d2b34d7a4739b959383ede；Git blob 51b5f5bd5bd6abdff94a53ffdcde40e1b77c54e3。ID 主稿；本次完整 260 LF，1–140／141–260。

**来源 11：native-short-source-93a401/component-containment-and-reflected-hilbert-tails.md**。实际缓存：/workspace/scratch/8adc72944d9b/native-short-source-93a401/component-containment-and-reflected-hilbert-tails.md。

20,968 bytes／243 LF／0 CR；SHA256 af683cb597eceaf8fd0f9831100f8cd7b74166b2605d811bdd69bd948ba1336c；Git blob 2b6493be12992cd915ec327625fee959b443fab1。CT 主稿；本次仅 LF1–145／243，含全部采用的 CT1–9 和 escape 证明。

**来源 12：occupation-reference-static-exponential-covariance-deletion-tails.md**。实际缓存：/workspace/scratch/8adc72944d9b/occupation-reference-static-exponential-covariance-deletion-tails.md。

21,545 bytes／241 LF／0 CR；SHA256 2fe9e24b93d681657cb3edd9ac7948951f224e97cd9e1817dfefb68430089f95；Git blob b46d023fd437fdfb7aa6296ef3307d62131252c1。GE 主稿；本次完整 241 LF，1–130／131–241；GE 审票及 NW 两件未新全文读取。

**来源 13：off-diagonal-gram-mass-payment.md**。实际缓存：/workspace/scratch/8adc72944d9b/off-diagonal-gram-mass-payment.md。

33,458 bytes／470 LF／0 CR；SHA256 010fbe8794ed4482507d10467ee5faf95a454bd8a61b2f6954ecf5236b098172；Git blob 83b12715ebba64c18abbe823cb5ba09babc3a01c。OGM 主稿；本审者旧作者已完整形成／自读；本次另读 LF1–85 核 OGM3，只作未付接口记号来源。

QFM 主稿的全文读取包括原有限模型、重复钉点处的精确代数、QFM17 响应界、QFM26／28 的强预算及其未付全阶范围。其完整作者记录、root 审票和实际作者接收用于确定闭合前提与真实角色。审者在本应用中采用这个已经完整证明、完整审查并由作者接收的有限结果，另行核对本模型满足全部条件；不因此宣称自己新增了一张 QFM 票。

CTP 四件的全文读取用于核对同一 \(w_R,\lambda_R,q_R\)、原根及 pair normalizer、完整整数记录 TV、\(S\subset T\subset C\)、既有三阶常数与空间包含合同。FE、ID 主稿的全文读取补核构造和有限洞，而不是仅引用 CTP 的结论。CT 已读的 1–145 LF 包括 CT1–9 及其完整 escape 证明；其余平面部分、本次没有全文读的各件审票或接收不在本票新读范围内。

GE 主稿的 241 LF 分 LF1–130、131–241 完整读取。GE2 的原 pair 均值响应及 GKS 上界确实先行；GE7–18 还给指定 Gaussian／SQ、有限外盒及观察窗口合同下更强的静态指数尾和高矩。C4D 已明确保留这些旧成果；本应用不使用 GE 的 SQ envelope 来证明其全实尺度四矩和空间尾。GE 完整审票、NW 主稿及其审票没有在本次全文读取，不继承 GE 作者的读取记录。

本次没有新做 ADC、MMS、反射比较、临界态构造、CJN 或 BCS 的整篇原始文献审查。FE／ID／CT 采用的原临界自由态、已证明的反射／红外输入及其范围仍是明确的上游前提。QFM 审票对 CJN／BCS 的实际阅读及受限命题风险属于那张旧票；不能写成本审者完成了那些原文阅读。C4D 的新过限不使用一般高阶 Ursell 单调性，QFM 的已读有限重复钉点推导也不以该未闭合一般命题作前提。

## 3. 原法、完整记录与不变的适配率

固定实 \(R\ge1\)。\(w_R>0\) 是全格点 Gaussian，\(G_c\) 是原临界零场自由二点函数。由于 \(0\le G_c(i,j)\le1\) 且 \(\sum_xw_R(x)<\infty\)，\(F_R,\lambda_R,V_R\) 有限；自旋对角项给 \(F_R(k)\ge w_R(k)>0\)，\(\lambda_R\ge1\)，\(V_R\ge\sum_xw_R(x)^2>0\)。不存在归一化分母为零的隐藏通道。

已读 CT4 给每个实尺度的 Gaussian 势最大值 \(F_R(i)\le\lambda_R\)。这一结论使用平移不变正定协方差及 Gaussian 源的正 Fourier 性，没有改选 SQ。直接的适配是
\[
 q_R(i)F_R(i)=w_R(i)F_R(i)/\lambda_R\le w_R(i).
\]
固定 \(R\) 有 \(Q_1(R)=W_R/\lambda_R<\infty\)，这里无需、也没有假定 \(\sup_RQ_1(R)<\infty\)。

原根律先以 \(w_R(a)G_c(a,k)/F_R(k)\) 取另一有序端点，再取边界为 \(\{a\}\triangle\{k\}\) 的一个 sourced current 与一份独立、全域 vacuum。记录保留正偶数、支路、颜色、整数重数和物理 marks。若 \(a=k\)，只取消奇源，不取消物理根；singleton 仍在支持中。\(C\) 是完整正占据并集的根分量。审查中没有改成单 current、native odd graph、另外两个 vacuum 的并集、碰撞条件律或场依赖 posterior 几何。

原 pair 权 \(\rho_R(k)=w_R(k)F_R(k)/V_R\) 的和为一，与先选有序端点 \(\pi_R(k,a)=w_R(k)w_R(a)G_c(k,a)/V_R\) 完全相同。此混合从未加入 \(g_k(C,D)\)，所以不是 \(\Pi_0\)。有界和可和源也保证所用 \(X_{w_R}\) 在每个固定 \(R\) 是真正的有界随机变量。

删域核使用原自由诱导补域 \(G_{\mathbb Z^3\setminus C}\)，删除坐标零延拓。GKS 删边比较给条目上的
\[
 0\le B_{R,C}(i,j)\le A_R(i,j)\le\sqrt{q_R(i)q_R(j)}.
\]
不需要 \(B_{R,C}\succeq0\)。未删顶点的对角协方差仍为一，删顶点零延拓，因此 \(B_{R,C}(i,i)=q_R(i)1_C(i)\) 精确成立。对称性足以把 \(\tau\) 写成 Hilbert–Schmidt 平方／\(\operatorname{Tr}B^2\)，无需把其矩阵差误认为 PSD。

## 4. 有限 QFM 输入适用性的完整核对

固定 \(R,k\)，取自由外盒 \(H\) 最终包含 \(k\)。有限源是原 \(w_R1_H\)，有限率是原 \(q_R1_H\)；\(\lambda_R\) 没有换成 \((G_Hw_{R,H})(0)\)。有限端点概率必须用实际 \(F_{R,H}(k)\)，pair 则用该盒自己的 \(V_{R,H}\)，而不是强行让有限概率沿用无限分母。C4D 正文正确区分了“率的无限固定分母”与“概率的实际有限 normalizer”。

自由单调性和源非负给 \(0<F_{R,H}(i)\le F_R(i)\le\lambda_R\)。于是 \(q_iF_{R,H}(i)\le w_i\)。用 \(f_H(i)=\sqrt{q_i}F_{R,H}(i)>0\)，逐项
\[
 (A_Hf_H)(i)
 =\sqrt{q_i}\sum_{j\in H}G_H(i,j)q_jF_{R,H}(j)
 \le\sqrt{q_i}\sum_{j\in H}G_H(i,j)w_R(j)=f_H(i).
\]
有限非负对称矩阵的正权 Schur 界给 \(\|A_H\|_{\rm op}\le1\)。这是对所有原观察坐标的真实算子合同；没有把一般含 source-free 观察分量时的适配不等式误当成自动谱界。在此 Gaussian 限制源严格为正，权向量的每一坐标也严格为正。

令 \(v_{H,k}(i)=\sqrt{q_i}G_H(k,i)\)。适配还直接给
\[
 v_{H,k}^{\mathsf T}f_H
 =\sum_iG_H(k,i)q_iF_{R,H}(i)\le F_{R,H}(k).
\]
因为 \(A_H\) 条目非负且 \(A_Hf_H\le f_H\)，所有所用 \(r=0,1,3\) 都有 \(0\le v_{H,k}^{\mathsf T}A_H^rf_H/F_{R,H}(k)\le1\)。不需要负次幂或逆 Gram，也不要求 \(f_H\) 是本征向量。

QFM 主稿和完整审票所证明的是这个精确有限零场 ferromagnet、非负源、实际 \(Q_k\)、适配率和谱合同下的 QFM26／28；其中
\[
 E[M^2+\tau]=2\theta_1
\]
是 QFM 明确归给旧 RP8 的一次迹恒等式。它既没有被 C4D 重计为发现，也没有改概率。QFM 的完成平方预算和上式给 C4D7 全三行。尤其第一行展开为
\[
 E[M^4+6\tau^2]\le200\theta_3+24E\tau;
\]
再加 \(24EM^2\) 并用迹恒等式，正好得到第二行的 \(200\theta_3+48\theta_1\)。因此后续 \(248/6=124/3\) 的常数没有漏掉中心化项或错误使用 \(\tau-2\) 的符号。

此节是在新应用中核对闭合有限定理的条件及常数流向。它没有把 QFM 的作者推导、有限高阶展开或重复钉点收缩归给 C4D 作者或本审者，也不扩展为一般全阶指数矩。

## 5. 为什么无限分量律及有限洞能承载本次过限

已完整读取的 FE 先在固定有限源和固定物理 marks 下构造真实两色记录。其方法把有限奇偶路径的改权限制在有限边集，并保留每条边的实际正偶数占据；比较律只用来给 tightness／escape，不被当成结论中的原律。固定源的密度常数可以依赖所选路径，FE 并未承诺对所有远端点统一。

FE 的有限边整数记录局部 TV 来自真实有限自旋重权及正源配分下界；完整根分量的逃逸控制让局部记录连同 cemetery 截取恢复完整、几乎处处有限的记录。由此得到的是包含 marks 的完整有限分量整数记录空间上的 TV，**不是全无限 current 配置空间上的 TV**。C4D 使用的正是前者；忘掉整数与颜色只会进一步降低 TV。

ID 对有限洞通过边占据为零的正概率事件及真实有限相互作用删除构造补域，并证明相同的原记录过限。它的可和端点处理先取有限端点集合，剩余未归一化质量由源系数的可和尾控制，再用正的实际 normalizer 归一化。C4D 的根系数 \(w_R(a)\) 和 pair 系数 \(w_R(k)w_R(a)\) 在固定 \(R\) 完全属于该类；没有从固定端点结论直接跳到无限源概率。

CTP13 已把这些来源实例化到本稿的原 \(q_R,\lambda_R\)，并明确得到 \(\mathcal Q_{R,k}^H\to\mathcal Q_{R,k}\) 的完整记录 TV。CTP 的完整审票和实际作者接收均已读。这里的调用保留固定 \(R,k\) 再令外盒增大的顺序；不要求外盒阈值统一于 \(R,k\)，也不将有限律误认成无限律条件于 \(C\subset H\)。

ID9 已经写有“可数有限删域记录的 TV，加上随外盒变化、逐点收敛且有共同界的函数”这一一般过限原则。C4D8–10 的新用途是证明本次无限观察坐标的 weighted HS 核满足该原则。通过本稿不意味着把这一基础 TV 分解本身重新主张为首次定理。稿中对 FE／ID 的调用及“应用”表述与这一先行范围相容。

## 6. 随 \(H\) 变化的 Hilbert–Schmidt 核与期望：逐步重建

对任意固定有限记录 \(C\)，在有限盒外也定义 \(B_{H,C}\)：先删去 \(H\cap C\)，再在 \(\mathbb Z^3\) 零延拓。即使 \(C\not\subset H\)，它仍是合法的比较函数；不在有限律支持上的那些取值无需满足有限 current 恒等式。

固定 \(i,j,C\)，原自由全域与固定洞穷尽给
\[
 G_H(i,j)\to G_c(i,j),\qquad
 \widetilde G_{H\setminus C}(i,j)\to
 \widetilde G_{\mathbb Z^3\setminus C}(i,j).
\]
两个 \(B\) 条目都落在 \([0,\sqrt{q_iq_j}]\)，故差的平方至多 \(q_iq_j\)，而
\[
 \sum_{i,j}q_iq_j=Q_1(R)^2<\infty .
\]
对这个固定 \(R\) 的可数求和使用 dominated convergence，就得到 C4D8 的 HS 收敛。它比逐点收敛强，证明中确实给了共同可和主控。没有声称 \(\sup_C\|B_{H,C}-B_{R,C}\|_{\rm HS}\to0\)。

同样的逐项主控给 \(A_H\to A_R\) 于 HS，继而于算子范数。有限 \(A_H\) 是 PSD 收缩，所以 \(A_R\) 也为 PSD 收缩；该论证对 \(A\) 合法，不把这个结论传给差核 \(B\)。

向量的零延拓也被处理。每项 \(f_H(i)\to f_R(i)\)，共同平方界是 \(\lambda_R^2q_R(i)\)；\(v_{H,k}(i)\to v_{R,k}(i)\)，共同平方界是 \(q_R(i)\)。差平方可用四倍这些可和界，因此两向量在 \(\ell^2\) 收敛。\(F_{R,H}(k)\to F_R(k)>0\)。有限次算子乘积连续性给 C4D9，且正性及 \(\theta\le1\) 沿限保留。还可直接由适配求和核验 \(A_Rf_R\le f_R\)。

需要过限的不仅是 \(C\) 的律，还有 \(\tau_H(C)\)。C4D8 给每个固定有限 \(C\) 的 \(\tau_H(C)\to\tau_R(C)\)。对 C4D7 的多项式 \(g_H\)，共同界仅依赖固定 \(R\)：\(0\le M_R(C)\le Q_1(R)\)、\(0\le\tau_H(C)\le Q_1(R)^2\)。例如第一行的绝对值至多
\[
 Q_1(R)^4+6\bigl(Q_1(R)^2+2\bigr)^2.
\]
因此比较实际两个期望时，先在同一记录空间上写
\[
 \left|\int g_H\,dQ_H-\int g\,dQ\right|
 \le2\|g_H\|_\infty\,d_{\rm TV}(Q_H,Q)
       +\int|g_H-g|\,dQ.
\]
第一项用真正的完整记录 TV；第二项在实际无限原律下，以 \(C\) 几乎处处有限及 bounded convergence 收敛。TV 的质量／概率距离两种约定只影响无关的系数 2。

这证明 C4D10，而不是用一个形式无限配分比来“定义”核导数。没有无穷阶场导数交换，没有把 \(Q_1(R)\) 的增长隐藏进最后常数，也没有先交换 \(R\to\infty\) 与外盒极限。每个 \(R,k\) 先获得 C4D11；常数 224、248 来自对所有有限输入成立的 QFM，然后才允许对全部实 \(R\) 取上确界。

## 7. 原根预算、原 pair 系数和混合归一化

C4D11 全三行由上述同一方式过限。第一行的非负平方项给 \(EM^4\le224\)；第二行丢掉非负 \(M^4,24M^2\) 给 \(E\tau^2\le248/6=124/3\)。并没有由第一行错误地断言 \(E\tau^2\le224/6\)。这些是每个物理根 \(k\) 的一致 moment bounds；它们不自动附带相对原点的空间 tail。

原根混合保留 \(V_R\) 的核对是
\[
 \begin{split}
 \sum_k\rho_R(k)\theta_{r,R,k}
 &=\frac1{V_R}\sum_kw_R(k)\,v_{R,k}^{\mathsf T}A_R^rf_R\\
 &=\frac{f_R^{\mathsf T}A_R^rf_R}{V_R}=\psi_{r,R},
 \end{split}
\]
因为逐项 \(\sum_kw_R(k)v_{R,k}=f_R\)。所有和非负；Tonelli 没有偷偷要求对根 \(k\) 的一致外盒收敛。

其有限性可直接检查：
\[
 \|f_R\|_2^2=\sum_iq_R(i)F_R(i)^2
 \le\sum_iw_R(i)F_R(i)=V_R.
\]
结合 \(A_R\) PSD 收缩，\(0\le\psi_{r,R}\le1\)。对每个根的已得无限不等式作正混合，得到 C4D13 的 \(200\psi_3+24\)、\(200\psi_3+48\psi_1\)、\(2\psi_1\)，没有额外根标记因子、重复标签除数或不正确的有限 \(V_{R,H}/V_R\) 置换。

本稿保留 \(\psi_r\) 是准确的信息；其正下界、衰减或与原 spin Binder 缺陷的相对关系未在本稿证明，也没有在结论中被暗用。

## 8. 旧 GE2／NW18 均值响应的正确实现和归属

已读 QFM17 的有限根身份给
\[
 E_{Q_k^H} B_{H,C}(i,j)
 =-\frac{\kappa_{4,H}(X_{w_{R,H}},\sigma_k,s_i,s_j)}
          {2F_{R,H}(k)}
 \le\frac{f_H(i)v_{H,k}(j)}{F_{R,H}(k)}.
\]
上界中不对称的写法合法：有限四点 switching 给负四阶 cumulant 的每一个指定配对上界，对非负源求和后可选择显示的 \(i\) 与 \(j\) 配置；不能把它误读为只有两个配对之和的较弱界。QFM 的主稿及完整审票均明确采用这一原根响应。

左端按 §6 固定条目过限；右端向量和 normalizer 已经收敛。源 cumulant 的实际无限极限也成立：固定 \(R\) 时源的 \(\ell^1\) 尾对所有有限外盒给共同有界 spin-product 误差，先截有限源再用有限自旋矩收敛，最后去截断。这里没有非零场极限或新高阶单调性。

将该恒等式按 \(\rho_R\) 混合，\(F_R(k)\) 约去，源线性性给 C4D14：
\[
 E_{\mathcal Q_R}B_{R,C}(i,j)
 =-\frac{\kappa_{4,c}(X_{w_R},X_{w_R},s_i,s_j)}{2V_R}
 \le\frac{f_R(i)f_R(j)}{V_R}.
\]
这正是 GE2／NW18 的原 pair 公式加上本稿的率权。重复端点及 \(i=j\) 没有被排除。

为独立核上界，零场的 cumulant 展开给
\[
 -\frac{\kappa_4(X,X,\sigma_i,\sigma_j)}2
 =\frac{VG_{ij}+2F_iF_j-E[X^2\sigma_i\sigma_j]}2.
\]
由于 \(w\ge0\)，\(X^2\) 是非负系数偶 spin-products 的和；GKS 给 \(E[X^2\sigma_i\sigma_j]\ge VG_{ij}\)。相等标签只产生常数或低阶项，不破坏该不等式。乘 \(\sqrt{q_iq_j}/V\) 即上界。删域均值身份仍来自原完整 current 响应；GKS 本身没有被用来编造该身份。

本票确认 C4D 的新用途是该旧身份的实际无限实现和空间应用，不把旧均值响应、Gaussian 分母比较或基础 current 构造重新计为原创。GE 的更强 SQ 静态概率尾由其自己的弱 \(L^2\) envelope 和逐点均值输入支付；C4D 没有声称那些旧高矩未付。

## 9. 观察坐标尾：与分量 escape 不同的空间量

在 HS 坐标下，\(B-PBP\) 的条目恰是至少一个观察指标位于 \(Q_{MR}\) 外的原 \(B_{ij}\)。所以 C4D15 没有交叉项残留。这个量可以在 \(C\) 自身完全位于盒内时仍然非零，因为远处补域二点函数会感受删域；其定义与 \(1_{\{C\not\subset Q_{MR}\}}\) 不同。

逐项 \(B^2\le AB\)，再用 C4D14 及矩阵对称性，两部分坐标尾的 union bound 给
\[
 E\tau^{\rm out}
 \le\frac1V\sum_{i\ {\rm out}\ {\rm or}\ j\ {\rm out}}A_{ij}f_if_j
 \le\frac2V\sum_{i\ {\rm out}}f_i(Af)_i
 \le\frac2V\sum_{i\ {\rm out}}f_i^2.
\]
这个系数 2 允许重复数到两坐标都在外的项；上界有效，对角项没有删除。末和有限，且 \(\sum_{\rm out}f_i^2\le\lambda_R\sum_{\rm out}w_R(i)\)。所有换和由非负性和固定 \(R\) 的可和性支付。

分母比较可以直接重建而不用 SQ：平移不变、反射对称的 \(G_c(z)\ge0\) 与
\[
 w_R(x-z)=w_R(x)w_R(z)e^{x\cdot z/R^2}
\]
给 \(F_R(x)=w_R(x)\sum_zG_c(z)w_R(z)\cosh(x\cdot z/R^2)\ge\lambda_Rw_R(x)\)。绝对收敛可由原 \(F_R(x)\le W_R\) 或配对正项直接看出。故 \(V_R\ge\lambda_RW_{2,R}\)，\(W_{2,R}\asymp R^3\) 对全部实 \(R\ge1\) 成立。

若 \(|x|_\infty>MR\)，则 \(|x|_2^2>M^2R^2\)；把 Gaussian 指数平分，得到
\[
 \sum_{\rm out}w_R(x)
 \le e^{-M^2/4}\sum_xe^{-|x|_2^2/(4R^2)}
 \le C R^3e^{-M^2/4}.
\]
一维积分／格点计数给常数一致于实 \(R\ge1\)。因而 C4D18 的 all-real 原 pair 上界确实为 \(Ce^{-M^2/4}\)，不是以未证临界指数代入得来。

对 \(1\le p<2\)，非负变量的 \(L^1\)–\(L^2\) 插值是
\[
 E(\tau^{\rm out})^p
 \le(E\tau^{\rm out})^{2-p}(E(\tau^{\rm out})^2)^{p-1};
\]
用 \(\tau^{\rm out}\le\tau\) 和 \(E\tau^2\le124/3\)，正好给 C4D19。\(p=1\) 端点直接回到首矩，\(p=2\) 只剩统一界而无空间趋零。此票不把二阶 boundedness 误当成 \(\tau^2\) UI，也不认为观察坐标尾单独给删域核在连续坐标下的强紧性或局部正则性。

GE 原合同内的 \(\Gamma^2\) UI 和指数尾是真正更强的旧静态结果；其 SQ envelope／有限外盒及观察窗口的顺序仍需保留。C4D 本次 all-real 结论没有把 GE 的这些限定假设偷偷换成已经对所有实尺度证明的 envelope。

## 10. 四矩如何实际支付三阶 UI、空间截断和测度矩过限

同一完整两色记录里，第一色 marked odd component \(S\)、第一色完整正分量 \(T\) 和并集完整正分量 \(C\) 满足 \(S\subset T\subset C\)。这是 CTP 的既有耦合，重复 mark 时 singleton 也保留。以相同 \(q_R\) 计质量，\(M_R(S),M_R(T)\le M_R(C)\)。它不是把两种概率的期望不等式作无根据比较。

对 \(0<p<4\)、\(K>0\)，在 \(\{M(C)>K\}\) 上 \(M(C)^p\le K^{p-4}M(C)^4\)，因此 C4D20 的真实质量尾是 \(224K^{p-4}\)。特别 \(p=3\) 为 \(224/K\)。有限统一四矩足以给三阶 UI，而不足以给四阶自身 UI。末行的 \(3\le p\le4\) 插值由
\[
 M^p=(M^3)^{4-p}(M^4)^{p-3},
\]
配合已闭合 CTP／QTM 三矩常数 14 及本稿 224 得到；指数之和为一，两个端点正确。

CT9／CTP22 的 escape 是原 pair 法在固定 \(R\) 外盒过限后的
\[
 \mathcal Q_R(C\not\subset Q_{MR})\le C_{\rm CT}/M
 \quad(R\ge R_0,\ M\ge4).
\]
读过的 CT 证明从 finite outer graph 的未归一化质量开始，保留 \(V_{R,H}/V_R\)，用正 Gaussian 源内外分解、原反射 screen 和真实两点包支付，再按 ID 的固定尺度 TV 过限。C4D 没有声称远端固定根的 normalized escape 也满足这个 all-root 界，或有限 outer graph 的 normalized 概率可无条件直接使用同一常数。

在原 pair 法上对事件和 \(M^p\) 用 Hölder，指数为 \(4/p\) 与 \(4/(4-p)\)，即
\[
 E[M(E)^p1_{\rm escape}]
 \le224^{p/4}(C_{\rm CT}/M)^{1-p/4}.
\]
因此平方误差的 \(M^{-1/2}\) 和三阶误差的 \(M^{-1/4}\) 均正确，分别改善／扩展 CTP 的三矩输入用途。概率界可能在小 \(M\) 时大于一，不影响作为上界；这里没有需要裁剪而未裁剪的数学问题。

对有界 Borel 测试 \(f\)，测度截断误差逐样本至多 \(\|f\|_\infty M(C)1_{\rm escape}\)。对 \(m\le3\) 个因子依次替换，每个中间积的绝对值至多 \((\prod\|f_\ell\|_\infty)M(C)^m\)。相加给 C4D23 的准确 \(m\) 因子，无需在各 \(E_\ell\) 间引入独立副本。硬盒 cutoff 用于此确定误差合法；讨论 vague／narrow 连续映射时改用连续紧支撑 cutoff，稿件已单列这一区别。

若已有 joint narrow 分布极限，三个有限正测度的有界连续积分及其有限乘积是连续函数。对总次数 \(m=1,2,3\)，
\[
 E\left|\prod_{\ell=1}^m\mu_R^{E_\ell}(f_\ell)\right|^{4/m}
 \le224\prod_{\ell=1}^m\|f_\ell\|_\infty^{4/m},
\]
而 \(4/m>1\)。这是真正的统一 \(L^r\) 控制；连续映射给分布收敛，再用截断和 UI 得到 C4D24 的期望收敛，极限也有相应可积性。没有使用“同阶矩有界即同阶矩收敛”的错误命题。

vague 情形的补充说明同样可落实。在原 pair 耦合下，给定 \(K,M\)，事件 \(M(C)\le K,\ C\subset Q_{MR}\) 使三个缩放测度同时支撑在固定紧盒且总质量不超过 \(K\)，形成有限测度 narrow 拓扑下的紧族。其补概率由质量界及 CT escape 一致趋小，所以获得 joint narrow tightness。已有 vague limit 与任意 further narrow limit 的紧支撑测试一致；有限测度上的这些测试识别极限，故不会产生额外的无穷远质量。也可先对连续紧支撑 cutoff 证明混合矩收敛，再以 C4D23 对原族和极限去 cutoff。此处仅把已知 tightness 与新的三阶 UI 结合；不宣称全实 \(R\) 的唯一极限。

在 joint narrow limit 下，总质量是连续非负函数。对其四次方先作有界连续截断，Portmanteau／Fatou 给极限四矩至多 224；没有理由由本稿再得四阶期望收敛。原 \(S,T,C\) 的正分量测度也不等于原有符号 Ising spin 分布场，故其矩过限不能替代全部实 Schwartz 的原场结论。

## 11. 同一分量混合费用与正确的未付 Gram 接口

确定不等式 \((M^2-\sqrt6\,\tau)^2\ge0\) 给 \(2\sqrt6\,M^2\tau\le M^4+6\tau^2\)。C4D11／13 第二行右端至多 248，丢掉 \(24M^2\) 后即
\[
 E[M^2\tau]\le248/(2\sqrt6)=124/\sqrt6.
\]
此常数来自共同预算，不是把两项分别粗界后误加出的更小常数。

一般 \(a,b\ge0,\ a+2b\le4\)，分别对 \(M^4\)、\(\tau^2\) 和常数 1 用 Hölder，权指数为 \(a/4,b/2,1-a/4-b/2\)，得到 C4D26。零指数按 1 处理，边界某指数为零时只省去那个因子，无需额外 positivity。严格不等式 \(a+2b<4\) 时可取 \(r>1\) 仍有 \(r(a+2b)\le4\)，因而混合费用族有真正的统一 \(L^r\) 和 UI；在边界只得到期望上界。

同样对 \(0<p<2\)，\(\tau^p1_{\{\tau>K\}}\le K^{p-2}\tau^2\)，给稿末所写尾界。它不推出 \(\tau^2\) 本身 UI。所有这些费用都是同一个原 \(Q_{R,k}\) 或 \(\mathcal Q_R\) 下的 raw expectations，没有换成两次几何或原 Gram 概率。

v2 修正后的 Gram 权与实际已读 OGM3 完全一致：
\[
 T_0=\sum_{kij}a_{kij}^2,\quad
 a_{kij}=2f_kE_{Q_k}(B_C)_{ij},\quad
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)
                  \langle B_C,B_D\rangle_{\rm HS}.
\]
平方位于外部完整 tensor／component mean，展开之后只出现一次 HS 内积 \(g_k\)。所以 v1 的 \(g^2/T_0\) 确是错误记号，v2 的修正是实质必要的范围准确性修正。OGM3 此处是有限原接口的记号参照；C4D 没有由 raw 无限矩界另外证明一般无限 \(\Pi_0\) 的可归一化或正时间构造。

即便 C4D 的 absolute raw-law tails 趋零，若 \(T_0\) 同时趋零，它们也不能直接成为相对 \(T_0\) 的张量余项。实际同一输出 \(P^{-3}\)、moving covariance／inverse-Gram／mean-inside-square 配置仍是不同费用。特别没有把静态 \(E\tau^2\) 当成一个统一正时间 likelihood bound，或把两份独立 current 分量的先验换成实际 posterior 分量律。

native 能量中原随机 \(|S|^{-2}\) 与短距几何也未被四阶质量上尾消除。正文对另件 native 下尾候选的历史提及不作数学前提；NMT 与 TCP 均未进入本应用证明。原非 Gaussian 共形标度极限的各项合取仍保持 OPEN。

## 12. 全部编号及未编号内容的覆盖清单

| 被审项 | 完整核查结果 |
|---|---|
| C4D1 | 全实 \(R\)、原 full Gaussian／\(\lambda_R\)、有限性及 \(F_R\) 势最大值；PASS |
| C4D2 | 实际根概率与原 ordered-pair 混合、重复 marks、\(F_R,V_R\) 归一化；PASS |
| C4D3 | 真正自由诱导删域、零延拓、entrywise 非负及 HS／对角恒等式；PASS |
| C4D4 | 从强有限预算经实际过限所得 224 与 \(124/3\)，root／pair 范围；PASS |
| C4D5 | 限制源和不变率分母、真实有限 \(F_{R,H}\)、正权 Schur；PASS |
| C4D6 | \(v,\theta\) 定义及 \(r=0,1,3\) 的逐项适配界；PASS |
| C4D7 | 闭合 QFM26／28 与旧 RP8 的合同和三行系数；PASS |
| C4D8 | 任意固定有限 \(C\) 的真实补域穷尽及 HS dominated convergence；PASS |
| C4D9 | \(\ell^2\) 向量、算子范数和正 normalizer 的有限乘积极限；PASS |
| C4D10 | 实际完整记录 TV 加随盒变化被积函数，固定 \(R\) 共同界；PASS |
| C4D11 | 无限原根全部共同预算、非负丢项和精确常数；PASS |
| C4D12 | 原 pair 的 \(f^{\mathsf T}A^rf/V\) 系数与 Tonelli／谱界；PASS |
| C4D13 | 原 pair 强预算、\(\psi_1,\psi_3\) 保留及无额外因子；PASS |
| C4D14 | 旧 NW18／GE2 响应及其实际无限实现、重复指标、GKS 上界；PASS |
| C4D15 | 观察坐标投影尾的精确 HS 身份及与 component escape 的区分；PASS |
| C4D16 | 条目平方吸收、pair mean、union factor 2、\(Af\le f\)；PASS |
| C4D17 | cosh Gaussian 分母下界与 all-real \(W_{2,R}\asymp R^3\)；PASS |
| C4D18 | 原 pair 全实尺度 Gaussian 观察尾，固定根与正时间 exclusions；PASS |
| C4D19 | \(1\le p<2\) 插值及 \(p=2\)、强核紧性边界；PASS |
| C4D20 | 同记录 \(S\subset T\subset C\)、真实质量 tail 与三／四阶插值；PASS |
| C4D21 | 仅原 pair 的 CT escape 合同、Hölder 指数与原 finite normalization 历史；PASS |
| C4D22 | 原率下三种有限正分量测度，非 spin 场替代；PASS |
| C4D23 | 同一样本的 Borel／连续 cutoff 与次数至多三的 telescope 常数；PASS |
| C4D24 | 已有 joint narrow／vague 极限的三阶混合矩 UI 过限，第四阶边界；PASS |
| C4D25 | 共同预算给 \(E[M^2\tau]\le124/\sqrt6\)；PASS |
| C4D26 | 加权次数 \(\le4\) 的混合 Hölder、严格内部 UI 与边界 exclusions；PASS |
| 未编号数学 | Gaussian 尾、根 TV 使用、有限洞、cumulant 源尾、极限矩截断均已逐项重建；PASS |
| 未编号范围 | GE／QFM／CTP／ID 先行范围、v2 正确 Gram 接口、all-Schwartz 原题 OPEN；PASS |
| 版本及角色说明 | 保留 v1 自纠历史、最终仅 v2 一张票、作者及旧来源关系如实；符合采用范围 |

本票没有列出必须数学修订。表中的 PASS 指该稿实际写出的合同及上述明确来源，不是去掉上游临界自由态／CT 反射输入后的新无条件定理，也不是替每个来源的全祖先补票。作者的旧阅读历史按其精确记录披露；本审者的阅读只按 §2 的实际工具返回计算，不把别人的声明转换成自己全文读过。

## 13. 自读、保护范围和后续接收

本票只写新的 scratch 审查文件，没有修改 C4D v1／v2 两套原件、13 件来源、其他 unit、共享规则、仓库 snapshot 或 remote。没有读取 AGENTS2.md。没有运行数学枚举、浮点搜索、CAS、current cutoff 或检验样本；仅以 uv run --no-project python 做 bytes／LF／CR／SHA256／Git blob、31 个 display 文本同一性和文稿身份管理。这里没有发明一般数学程序禁令。

审查文字形成之后，审者必须实际完整回读最终保存的本票，并再核被审主稿、作者记录及各来源身份；最终回读段落、是否存在未补齐截断、本票 bytes／LF／CR／SHA256／Git blob 随冻结交接另报，不能以本句预写已经完成。审票冻结后不得在原文件补写改变其身份。root 仍须亲自完整读取这张最终票，并以真实 C4D 作者身份另存实际接收；本票和消息摘要均不代写该接收。

最终采用范围为 C4D v2 的完整有限到实际无限应用及所写静态／三阶用途。正时间原 Gram 相对费用、native inverse-mass 能量、正非 Gaussian spin 振幅和原无子序列共形场合取继续 OPEN。
