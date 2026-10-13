# TPL-author-v1：root 的实际全文来源接收与有限范围采用

Ising **3.3.9**；root **Lacia**；2026-10-13 UTC。**采用已经真实闭合的全部 TPL1–27 及未编号证明，新增完整独审票 0 张。** 唯一数学作者是 /root/repeated_sector_bounds；冻结后指定的唯一完整非作者、非盲审者是 /root/overlap_subdivision_review。原三维非高斯共形标度极限仍 **OPEN**。

## 1. 精确闭合对象与 root 实际读取

所有路径以 /workspace/scratch/8adc72944d9b/ 为根；五件均为 0 CR、0 NUL、末尾 LF。

| 对象 | B / LF | SHA256 | Git blob |
|---|---:|---|---|
| two-port-coupling-loss-actual-gram-multiplier.md | 23055 / 528 | 29e665c5509d2a76a5f636bd51012b00ff7e67e92effdbb4a083fd5618c1726f | be30929ede2fbfe69682e872befd50c1dc91a527 |
| two-port-coupling-loss-actual-gram-multiplier-author-freeze.json | 31636 / 525 | 2c4dc637637ecf21232abcfb066f55d8b61348af8c7d9b5fc33de976eb806c29 | 411180d0ae58b4275fef688ec7dc14c87774b8b4 |
| two-port-coupling-loss-actual-gram-multiplier-full-review.md | 25063 / 304 | c1ab6b1ef3570e95d2e9d7ad8a570ea41d15033f56870605eba71f670c92a0bb | 9137ebb3d6ebd46c422266cd842028fd8e4453c1 |
| two-port-coupling-loss-actual-gram-multiplier-review-delivery.json | 23097 / 89 | 795f3a81471f53a8715834a3bc27ad3b8faf948c4363c10bd15b4cc449091d6e | 732a00df1d2dc7eb518c5ec963997acab7d121f4 |
| two-port-coupling-loss-actual-gram-multiplier-author-acceptance.md | 8663 / 90 | fbc70232c91bc082ce6be69be159ba85fd38e75de68af2a6889538596668b0e4 | b2b98cb594a4224df6d6a784048584b114dcfade |

root 于 **2026-10-13T00:01:51.145972+00:00** 核前四件完整七项身份，之后实际全文读取：main1–264（0c420b）、265–528（4d8481）；freeze1–265（9ce742）、266–525（4aad2a）；review1–155（53960b）、156–304（350faa）；delivery89 LF 全文（492d2f）。实际作者接收在其正式最终交付后，先于 **00:02:47.256364 UTC** 核准确身份，再全文读90 LF（94e774）。以上五件合计 **1536 LF**，全部实际返回完整，无未补回截断。

作者的主稿/free 全文自读和 **23:38:54.707992 UTC**、31路径末守卫属于其实际形成史。指定发生在正式冻结之后。审者报告最终票304 LF与delivery89 LF各完整自读、**23:54:48.107970 UTC** 36路径零差异后才交付；实际作者亲读最终票304及delivery89，另写并完整自读接收90 LF，**2026-10-13T00:01:43.358397+00:00** 最终37路径、38描述符和8嵌入hash零差异。root 接收的是这些实际记录及其原字节，不冒称亲历他人操作。

root 未打开形成中的 TPL 候选、未提供公式、证明或修补。root 的旧 TCP 独审、RSM/PLM 来源采用，以及审者/作者在其他稿件中的交叉角色均保留原归属；本件是实际来源采用，既不是另一张 TPL 票，也不是对所有祖先的重新独审。

## 2. 采用的精确新估计

有限原零场铁磁图保留每个原观察率、完整 \(0<\rho=\|\operatorname{Cov}_0(s)\|\le1\) 和实际创新过程。区域 \(B\) 的所有正物理外接边只可接两个指定端点；条件是原物理图上的条件。四权分解中令
\[
\mathsf e_B(z)=K_B(0)-K_B(z),\qquad
\eta_B=\sum_{i\in B}q_i
\left(\frac{G^H(i,a)+G^H(i,b)}{1+G^H(a,b)}\right)^2 .
\]
采用 \(0\le\mathsf e_B\)、\(\eta_B\le2\rho/(1+g)\)、\(\nabla^2\mathsf e_B\preceq(\rho/2)I\)、\(\|\nabla\mathsf e_B\|^2\le\rho\mathsf e_B\)，以及在完整实际输出 drift 下 \(\mathscr L\mathsf e_B\le\eta_B/2\)。平方影响由完整原 covariance 的 Cauchy–Schwarz 支付；共同 trace 与四个条件均值平方按其原符号计算，不要求总观察质量有界或势函数凸。

因此在 \(p>0,\ p\rho T/2<1\) 的严格域，
\[
E_{\rm actual}e^{p\mathsf e_B(O_T)}
\le(1-p\rho T/2)^{-\eta_B/\rho},
\qquad
E_{\rm actual}\mathsf e_B(O_T)\le\eta_B T/2.
\]
固定有限模型的有界势与导数只用于 Ito 合法性，不进入统一系数。取 \(p=1/(\rho t)\) 的指数界适用于每个有限 \(t>0\)；零时间、零内部观察、\(\eta_B=0\) 和 raw-zero 的处理按原稿保留。

再以旧 RSM 实际密度的 LSI/熵机制得到变化测试乘子 \(\alpha_\rho(t)=2\rho t^2/(1-\rho t)\)、\(\beta_\rho(t)=2\rho t\log2\)，此步骤另要求 \(0<\rho t<1\)。原 \(Q_k\) 完整 source-plus-vacuum 正支撑、正偶整数、重复物理根、全部有序矩阵指标、完整 \(T_0\)、一次 \(g(C,D)\) 与共同实际 \(P^{-3}\) 全部保留。

按矩阵条目预先选择合法两端势的 \(\mathcal J_{\rm ent}\)，以及按原初始完整记录预先选择势的 \(\mathcal J_{\rm rec}\)，**各自分别**满足
\[
\int_0^T\mathcal J_*(t)\,dt
\le\alpha_\rho(T)\mathcal L(T)
  +\int_0^T\alpha_\rho(t)\mathcal M_1(t)\,dt,
\qquad 0\le T<1/\rho.
\]
若区域选择依赖原端点或整数计数，保留其给定 \(k,C,D\) 的原条件积分。选择不得依赖已看到的输出。原 likelihood balance 为 \(\mathcal L'=-\mathcal M_1+\mathcal E_{\rm sc}+\mathcal G\)；混合 score 内积只在完整 Gram 求和后成为非负梯度能量。利用 \(\alpha_\rho'\ge\beta_\rho\) 去掉的各项确有正确符号，两种 observable 相加时不沿用一次相同费用。

## 3. 对原有限临界盒的直接应用及其边界

采用旧 GM5 的确定性比较，在任意有限三维临界诱导域上保留原无限 \(\lambda_R\)、全部正 \(q_x=w_R(x)/\lambda_R\) 与所有实 \(R\ge1\)，得到 \(F^\Lambda\le\lambda_R,\ qF^\Lambda\le w_R,\ \rho\le1\)。这是原无限平移谱测度加有限自由域比较；不是有限盒 Fourier 恒等式。

对任意两个不同顶点取 \(B=V\setminus\{a,b\}\)。此时势正是真实二点后验边缘分布的 odds interaction 损失，原端点输出仍在共同实际法中。原直接边耦合在差中取消。统一采用
\[
0\le E_{\rm actual}\mathsf e_{ab}(O_t)\le t,\qquad
E_{\rm actual}e^{\mathsf e_{ab}(O_t)/t}\le4
\quad(t>0).
\]
这个未加 Gram 权的结论适用于任意有限临界盒，不需要单点附着几何。原 Gram 累计式仍含真正的正时间 \(\mathcal M_1(t)\) 与 \(\mathcal L(T)\)。只在已有这些量的类上，TPL27 才给 \(4L_*T^2+(4/3)M_*T^3\)（\(T\le1/2\)）。其中 PLM 的 \(L_*=c_{\rm core}^2d_*^8,\ M_*=4c_{\rm core}^2d_*^9\) 是已闭合旧输入，不能把该有限类充当一般三维穷尽。

没有采用任何“完整带符号 moving contraction 受这两个正势均值控制”的结论；该支配尚未证明。一个两点 interaction coordinate 不控制全部诱导单点场、moving covariance 或 Hessian，也不识别原电流/孔/Gram 的正场消元。一般 actual \(M_1\)、完整 signed 累计和原正第四振幅仍未支付。

## 4. 来源精度、实际读深与未采用的资料

**明确接收审票§9.2及实际作者接收§2。** root 此次直接读 FC main1–115/604（4dfc09），确认 FC11 提供四个正权参数化和端场 centering/minimization。任意两端区域的一般 \(K(z)\le K(0)\) 在 TPL 冻结正文中由该方法加 **Ding–Song–Sun Corollary1.3** 完整证明；不能将 FC11 单独引作一般不等式，也不能将旧方法重计为 TPL 发明。这个澄清不增数学假设、不修补冻结证明，原文件保持不变。

root 另实际读 TS main1–120/327（f915fa）与 TCP main1–95/492（148940），核准旧两端源系数及 TCP 零内部观察率的原适用边界。本阶段三份新增局部来源阅读合计330 LF；未新读它们全部主文或全审接收链，不继承作者/审者的操作。TPL 对 \(c_i\) 与新 drift 的证明本身已完整读到。

root 复用自己此前实际全文读过的 RSM 五件1498 LF及root采用137 LF；复用第36批 PLM 五件1300 LF及root采用76 LF，GM main201和review114 LF。本次显式绑定路径已逐件重核；未把原 RSM freeze/delivery 等未列入此次39路径的旧件说成本次又独立核过。这些旧阅读不重报为本阶段新全文。DSS 官方 arXiv:2107.09243v3 在第36批由 root 直接读到 renderer0–161，有限设置48–52、Theorem1.1 61–66、Corollary1.3 72–78、signed-scaling限制69–81；本阶段复用其准确范围，没有声称重新读取整篇归纳证明。经典 Numdam LSI 原论文未新读；采用的是此前已完整核对的 RSM 专用系数论证。

作者 MP373与review/reception567 LF的只读查重属于其实际阅读；root 此次只核其身份并读来源范围，不打开两个正文、不作新 peer 采用或全球优先性断言。两个 TCL 形成史 checkpoint、审者暂停的 native checkpoint 只作原字节保护和来源重建，不作为本件证明前提，也未被 root 打开正文。NNK 是独立研究链；其角色与身份保护不扩展 TPL 票的范围。

## 5. 守卫、票数与后续

**2026-10-13T00:04:26.924782+00:00**，root 按delivery全部34输入加review/delivery/实际接收、另加已用 RSM/PLM root采用，共 **39不同路径、39描述符，七身份0 mismatch**。记录为 batch37-tpl-root-pre-adoption-guard.json，14070 B /399 LF，SHA256 d99833b6aeb45d50496c5bc04d7ae003fb99593555f8b98b5c657517b27a5091，Git a34879db4624c4434e941d55c3dde830f665dd55。守卫是文本身份行政核验，不把399行元数据称为数学全文阅读。

本件写定后将实际全文读回，并对上述39件、该guard与本件共41路径作最终核验，再记录真实结果。唯一 TPL 新整票仍为 overlap 的1票；作者接受、root采用、旧来源、摘要与发布各增0票。只新写本unit的来源采用记录，不改已冻结材料、其他unit或共享文件。全部数学判断为手工解析，Python仅经 uv 作文字/JSON/hash/时间管理；未运行数学程序、CAS或收到的helper，AGENTS2未读。

本采用不预签发布或后继成果。无限 \(\Pi_0\) 与换序、全实网格唯一场、全部实 Schwartz 混合矩、固定纯幂二点规范、非高斯、完整 scalar OS/clustering、分离点光滑和有限像 Möbius/SCT 的原联合目标继续 **OPEN**。
