# 第41批：原三阶根矩与删除容量余项

Unit仍为 **Ising 3.3.4**。本批采用已冻结并有完整非作者审查的HM1–14、TCM1–20和DCI1–24，三项均 **PASS，零必修**。已付进展是原proper-Q三阶矩的switched接口、真实两观察者交互余项，以及同一双真空联合律下的交叉响应控制。**尺度一致的剩余容量增量尚未支付，原始问题仍为OPEN，既未证明也未反证。** Root全文读回后整合；本报告及来源／转录工作不增加数学审查票。

## 1. 原始目标、实际批次状态和采用范围

完整目标仍按本 unit 的 [原题](../input/problem.md) 保留：对三维最近邻、单位耦合、零场、精确 \(\beta_c\) 的自由边界盒极限 \(\mu_{\beta_c}^{\mathrm f}\)，证明存在 \(\Delta_\sigma\in(1/2,1)\) 与常数 \(c_{\rm norm}>0\)，使
\[
\Phi_a(f)=c_{\rm norm}a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_xf(ax)
\]
在 \(a\downarrow0\) 时无需抽取子列地依分布收敛于 \(\mathcal S'(\mathbb R^3)\) 中的实随机分布 \(\Phi\)；任意 \(n\ge1\) 和有限组实 Schwartz 测试函数的全部混合矩收敛到有限极限；Schwinger 函数满足标量 OS 重建公理，包括正则性、Euclidean 不变性、对称性、反射正性与 clustering；至少有一个实 Schwartz 函数 f 使极限 \(\Phi(f)\) 非高斯。异点 \(n\) 点函数须光滑，且 \(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\)，对每个 \(\mathbb R^3\cup\{\infty\}\) 上的 Möbius 变换，以及变换前后各点均有限的互异元组，在其有限定义域上以 \(g^*\delta=\Omega_g^2\delta\) 定义局部尺度因子，要求
\[
S_n(gx_1,\ldots,gx_n)=\prod_i\Omega_g(x_i)^{-\Delta_\sigma}S_n(x_1,\ldots,x_n).
\]
变换域包括特殊共形变换。指数、固定纯幂归一化、全网格极限与全 Möbius 结论均是待证义务，不能以 Gaussian 窗的相对归一化或条件高矩替代。本稿的 \(c=EX^4/V^2\) 与上式的 \(c_{\rm norm}\) 不同。

第40研究提交 [3866f6dd](https://github.com/TheorySwampland/ising-model/commit/3866f6dde52f3647944781e494ebfe8eb0df1829)，实际父5d2e1726，21个完整原始UTF-8 body共1,909,192 B已逐字节核准；独立回执 [4ee34ccc](https://github.com/TheorySwampland/ising-model/commit/4ee34ccc3c695d7bc0393f943d43f3b81b48608a)，实际父61419cb7，44,185 B／928 LF也完整核准。研究CAS首次成功。回执首次返回UNKNOWN，随后fresh main显示61419直接继承研究提交、仅3条peer3.3.10路径改变、本unit872旧叶不变且回执路径缺失；以该真实新父重建后第二次CAS成功，UNKNOWN原因未推断。两次本地schema断言与一次只读诊断SyntaxError另存原manifest，不与服务端返回混记。Scale前置准备另对缓存22个完整body重核哈希与基线树，不冒称又一次网络回读。

本批只读基线main **4ee34ccc3c695d7bc0393f943d43f3b81b48608a**、tree **5969feb1a47cfcc2eb7556e68bd3a2d2fed74152**，观测于2026-10-09 11:29:00 UTC。[远端地图](../input/remote-main-intake-batch41.md)列13个平等unit、12177非目录叶和本unit873叶。19部分不可变子树组装中1fresh／18按SHA复用cache；root及scale分别核准全部1106个Git tree hash。867旧非导航中864本地逐blob核同，3个remote-only按mode/type/blob保护；六导航before匹配基线。相对第40 intake共298路径变化：272新增、26修改、0删除，本unit22、其他276；元数据不自动采用新证明。

[正式来源](../input/batch41-source.json)保17份原JSON和五处内嵌作者原件的可逆原字节结构，当前旁匹配与旧绑定分开。[采用范围](../input/adoption-scope-batch41.md)、[最终转录](../work/check-batch41-report-transcription.md)和[manifest](../check/batch41-manifest.json)分别记录窄合同、终审与对象。真正的发布父、研究commit、条件更新和回执只能在后续实际执行后记录。

## 2. 三份数学对象、独审与显示版本

| 对象 | 本批可转述内容 | 形成与完整独审 |
|---|---|---|
| [HM](../work/higher-root-moment-closure-checkpoint-batch41.md) | 原 \(cV^2\) 三阶 switching 恒等式、\(\Pi\neq Q\)、两观察者点态比较的有限路径失效 | Native 作者；root 问题与形成阶段范围讨论；[response 完整非作者 PASS](../work/review-higher-root-moment-closure-checkpoint-batch41.md) |
| [TCM显示版v2](../work/two-observer-source-capacity-remainder-v2-batch41.md) | 原源求和后的 \(\Xi\)、两项已付 \(6+60\)、\(66/528\) 附余项界 | Native 作者；root 选题／范围协调且未给新公式；[scale 完整非作者 PASS](../work/review-two-observer-source-capacity-remainder-batch41.md) |
| [DCI](../work/deletion-capacity-increment-payment-batch41.md) | 同一双真空法则的 \(12+12\) 支付、\(Y\le\Xi\le Y+24V^2F_*^3\)、\(90/720\) 附余项界 | Native 作者；root mixed-deletion／first-contact 方向提示；[response 完整非作者 PASS](../work/review-deletion-capacity-increment-payment-batch41.md) |

表中为已原样装配的canonical路径；[TCM v1原件](../work/two-observer-source-capacity-remainder-batch41.md)单独保留。25个研究／审稿／版本原件426475 B，加[来源准备](../work/source-structure-higher-moment-batch41.md)三件574571 B，共28副本1001046 B／19049 LF。Response为整合起草者和既有HM／DCI审者，scale为既有TCM审者；本次形成、整合与来源工作不生成祖先或本稿的新票。原作者历史待审状态与后到完整PASS分开保存，RM、FRA、KS、rooted及primary采用范围不扩大。

TCM 显示版采用另立 v2：只把 v1 的 LF148、150 两处 U+000C 后接 rac 修成字面 LaTeX 分数字符串，共增加 2 B，其余正文逐字不变。v1 主稿／原账／freeze、原完整数学审查三件均保留；v2 四件及 [scale 格式核查](../work/check-tcm-format-v2-batch41.md) 三件另存。格式核查不是第二票数学审查；DCI 的历史来源仍绑定 TCM v1，不倒改为 v2。

## 3. 同一原模型、四物理标记与三个不同法则

有限版先取连通无自环图、有限正铁磁耦合、自由边界零场和非零 \(w\ge0\)。令
\[
X=\sum_z w_z\sigma_z,\quad V=EX^2,\quad F_z=E(X\sigma_z),\quad F_*=\max_zF_z,\quad S_z=E(X^3\sigma_z),\quad c=EX^4/V^2\in[1,3].
\tag{B41.1}
\]
所有正式源按 XOR 化简，所有有序物理标记及权重保留，包括重复、抵消和 singleton 根。\(P^{A,B}\) 指同图两独立整数电流，分量来自完整正支撑并集，包含正的偶数电流装饰。原 proper-Q 为
\[
Q(a,b,x,y)=\frac{w_aw_bw_xw_y\,g(abxy)}{cV^2},\qquad (n_1,n_2)\mid(a,b,x,y)\sim P^{abxy,0}.
\tag{B41.2}
\]
取完整根分量 \(K_a,K_b\)，\(M_a=\sum_{u\in K_a}w_u\)，\(M_w=M_a+M_b\)；两根同分量时仍双计。已审 peer RM-v2 的原法则二阶界为 \(E_QM_a^2\le15F_*^2/c\)、\(E_QM_w^2\le60F_*^2/c\)。它给归一化质量的一致可积性，不自动给其平方的一致可积性。FRA 的全阶矩属于另一 FK 质量偏置法则及 \(\sqrt V\) 尺度，不能直接替用。

## 4. HM：三阶矩精确接口与有限点态失效

在同一总电流、同一根 a 上 switching，令 \(B_z=b\triangle z\triangle x\triangle y\)，得到
\[
cV^2E_QM_a^3=\sum_{a,b,x,y,z}w_aw_bw_xw_yw_zG_{az}g(B_z)\,E^{az,B_z}M_a^2.
\tag{B41.3}
\]
右侧归一质量 \(Z_1=\sum_z w_zF_zS_z=cV^2E_QM_a>0\)。五物理位置按此质量归一、条件电流取 \((az,B_z)\)，定义 switched 概率 \(\Pi\)，所以
\[
E_QM_a^3=E_QM_a\,E_\Pi M_a^2,\qquad E_QM_a\le3F_*/c.
\tag{B41.4}
\]
\(\Pi\neq Q\)，不能在 \(\Pi\) 下调用 RM 的原 Q 二阶界；\(E_\Pi M_a^2\lesssim F_*^2\) 在 HM 中仍未付。该精确等式没有新 NS 停时、没有重新抽取历史，也不取消任何历史旗标。

已有单观察者比较 \(P^{A,B}(u\leftrightarrow R_A\cup R_B)\le P^{A,0}(u\leftrightarrow R_A)+P^{0,B}(u\leftrightarrow R_B)\) 要求物理根集合包含各自源；它不是所有递增事件的支配。HM 的四边路径 \(a-u-z-v-b\)，源 \((az,zb)\)，对正确源根集合或共同根 z 的两观察者概率依次为 \(1,t^2,t^2\)，其中 \(t=\tanh J\)、\(0<t<1/\sqrt2\)。若统一固定根 a，则依次为 \(1,t^2,t^4\)。双偶边并集占据率为 \(t^2\)，完整偶装饰没有丢失。

取正式 \(x=y=z\) 可使该 mixed source 真正出现在 B41.3 的有限图源配置中；正源权重使其有正 Q 标记质量。这只否定所列普遍点态两观察者推广，不否定完整临界 cubic 的退火高矩、不给宏观频率，也不声称原 NS 可达残余图。ADC Appendix A.1–A.2 的已读两观察者结果／更高推广范围及 EGPS 已读选段保持原归属，不作穷尽文献结论。

## 5. TCM：源求和后才取正部的双真空余项

对可行 even 源 A,B 和包含所有物理源位置的 \(R_A,R_B\)，在同一双真空 \(P^{0,0}\) 下取完整 \(C_u,C_v\)。令
\[
r_A(K)=\mathbf1_{\{K\cap R_A=\varnothing\}}\frac{g_{G\setminus K}(A)}{g_G(A)},\qquad j(K)=(1-r_A(K))(1-r_B(K)).
\tag{B41.5}
\]
缺失源位置时整项为零；不在缺失点求相关函数；删域不可行源为零，空源相关为一。由完整整数流分量分解和 inclusion-exclusion，
\[
J_{AB}(u,v)=J_A(u,v)+J_B(u,v)+E^{0,0}[j(C_u\cup C_v)-j(C_u)-j(C_v)].
\tag{B41.6}
\]
这里 \(J_{AB}\) 是各 observer 命中 \(R_A\cup R_B\)，两个单源项命中各自根集合；一般不是强制两个 observer 到同一分量。\(C_u=C_v\) 的修正为 \(-j(C_u)\le0\)，不同分量的修正不能删除。

对诱导子图 H，响应使用限制源 \(w|_H\)，图外为零。写
\[
\Delta_D^HF_z=F_z^H-F_z^{H\setminus D},\quad
\Delta_D^HS_z=S_z^H-S_z^{H\setminus D},\quad
\mathcal J_H(D)=\sum_{z\in H}w_z\Delta_D^HF_z\,\Delta_D^HS_z.
\tag{B41.7}
\]
TCM 将 B41.6 乘原五标记权重与两 observer 权重后**先作完整源求和**。系数 \(G_{az}g(bzxy)\) 消去两个源相关分母，得到 \(\mathcal J_G\)。之后才定义有序分量和
\[
\Xi_G=E^{0,0}\sum_{C\ne D}m(C)m(D)
[\mathcal J_G(C\cup D)-\mathcal J_G(C)-\mathcal J_G(D)]_+,\qquad m(C)=\sum_{u\in C}w_u.
\tag{B41.8}
\]
两个分量来自同一双真空配置，不能当独立样本；在源求和前逐元组取正部是另一、更弱的上余项。辅助 \(P^{0,0}\) 不等于 proper Q，也不等于 \(\Pi\)。

两个单源项分别支付 \(6V^2F_*^3\) 与 \(60V^2F_*^3\)：前者用既有 pair-source-plus-vacuum 两观察者链；后者先把原 a 求和所得 \(F_z\) 上界为 \(F_*\)，余下 \((b,z,x,y)\) 才是正确归一前的原 proper-Q 四标记律。每个命中分量含偶数个物理位置，故至多两个分量，质量平方受四物理根平方和控制。没有将 RM 偷用在 \(\Pi\) 下。于是
\[
E_QM_a^3\le\frac{66}{c}F_*^3+\frac{\Xi_G}{cV^2},\qquad
E_QM_w^3\le\frac{528}{c}F_*^3+\frac{8\Xi_G}{cV^2}.
\tag{B41.9}
\]

## 6. DCI：同一联合法则的 24 支付和更窄的 Y

条件于实际完整真空分量 \(C_u=C\) 后，两色跨越其边界的整数计数均为零，内部受限 factorial 权只给共同因子。因此外部恰服从 \(P^{0,0}_{G\setminus C}\)，不是独立的全 G 第二分量。原 G 中连接 C,D 的自旋耦合并未因观察到零计数就消失，删域必须明写。

对不交 C,D，令
\[
\mathcal X_G(C,D)=\sum_z w_z[\Delta_C^GF_z\,\Delta_D^{G\setminus C}S_z+\Delta_C^GS_z\,\Delta_D^{G\setminus C}F_z]\ge0.
\tag{B41.10}
\]
逐响应 telescoping 给精确恒等式
\[
\mathcal J_G(C\cup D)-\mathcal J_G(C)-\mathcal J_G(D)
=\mathcal X_G(C,D)+\mathcal J_{G\setminus C}(D)-\mathcal J_G(D).
\tag{B41.11}
\]
定义同一双真空有序分量和
\[
Y_G=E^{0,0}\sum_{C\ne D}m(C)m(D)[\mathcal J_{G\setminus C}(D)-\mathcal J_G(D)]_+.
\tag{B41.12}
\]
单分量 one-hit switching 给 \(E_H^{0,0}\Delta_{C_v}^HF_z=F_v^HG_{vz}^H\)，四物理位置 union bound 与 Lebowitz 给
\[
\sum_vw_vE_H^{0,0}\Delta_{C_v}^HF_z\le F_*F_z,\qquad
\sum_vw_vE_H^{0,0}\Delta_{C_v}^HS_z\le12VF_*F_z.
\tag{B41.13}
\]
重复物理标记、断开 H、零限制源均按未除以零相关函数的式子处理。先条件首分量，在真实外部 H 应用一条，再在 G 应用另一条，\(\mathcal X\) 两项各付 \(12V^2F_*^3\)。对 \(x\ge0\)，\(d_+\le(x+d)_+\le x+d_+\)，所以
\[
Y_G\le\Xi_G\le Y_G+24V^2F_*^3,
\quad E_QM_a^3\le\frac{90}{c}F_*^3+\frac{Y_G}{cV^2},
\quad E_QM_w^3\le\frac{720}{c}F_*^3+\frac{8Y_G}{cV^2}.
\tag{B41.14}
\]
有序和两朝向均已计入，不能再添加或删除一个 2。\(Y_G=O(V^2F_*^3)\) 与 \(\Xi_G=O(V^2F_*^3)\) 的付款任务由此等价到已付常数，但两者的尺度一致上界都仍未证。

## 7. 容量增量不能逐点删去，亦非宏观反例

DCI 取等耦合 square \(a-c-z-d-a\)、\(C=\{c\}\)、\(D=\{d\}\)，先取 \(w_a=w_z=1,w_c=w_d=0\)。\(g=G_{az}=2t^2/(1+t^4)\)、\(X^3=4X\) 给
\[
\mathcal J_G(D)=8(g-t^2)^2,\qquad
\mathcal J_{G\setminus C}(D)=8t^4,\qquad
\mathcal J_{G\setminus C}(D)-\mathcal J_G(D)=\frac{32t^8}{(1+t^4)^2}>0.
\tag{B41.15}
\]
初始 \(m(C)m(D)=0\)，故须再取 \(w_c=w_d=\epsilon>0\)。对每个固定 \(t\in(0,1)\)，有限权重多项式连续性保持足够小 \(\epsilon\) 的严格正增量。两整数流在所有边都为零的事件有概率 \((Z_G^0)^{-2}>0\)，其上 C,D 真为完整单点分量且质量积为 \(\epsilon^2>0\)。这证明有限图点态容量单调性失效和该有限 Y 的正贡献；不证明临界完整 cubic 的宏观正下界、NS 频率或 desired annealed bound 失效。

## 8. 固定实 R 临界全 Gaussian 合同与剩余义务

三稿均从固定有限源与 observer 出发，采用已审 KS §2／rooted §§3–4：精确临界自由电流的有限源奇偶 tilt、全部正支撑装饰、相关完整根资料 a.s. 有限，以及可数有限 atom 的 TV 收敛。该 TV 只针对固定有限根支撑资料，不是整套无限电流法则。任意有限删除域的自旋相关由有界局部 tilt 过限；不需要源位置一致的路径常数。固定正质量分量数据的条件外部律也依此通过，未在零概率事件上定义条件分母。

随后对每个固定实 \(R\ge1\) 恢复完整 \(w_R(z)=e^{-|z|^2/(2R^2)}\)，\(W_R=\sum w_R<\infty\)、\(M_a\le W_R\)。七权重和可由固定倍数 \(W_R^7\) 控制，足以通过 signed correction、正部和原四标记混合；不假定 Y 对截断单调。原 normalizer 始终为正的 \(c_RV_R^2\)。利用已建立 Gaussian 卷积最大值，在有限盒／截断源的常数中先以 \(F_{R,z}\le\lambda_R=\sum_z w_R(z)G_{0z}\) 控制，再过限，得到
\[
Y_R\le\Xi_R\le Y_R+24V_R^2\lambda_R^3,\qquad
E_{Q_R}M_a^3\le\frac{90}{c_R}\lambda_R^3+\frac{Y_R}{c_RV_R^2},
\quad E_{Q_R}M_w^3\le\frac{720}{c_R}\lambda_R^3+\frac{8Y_R}{c_RV_R^2}.
\tag{B41.16}
\]
所有盒极限和源截断极限在每个 R 分别完成后，才允许研究 \(R\to\infty\)。此合同无需 H/SQ、预设指数、regular variation、固定外盒／源尺度比或已存在的 deficit-collapse family；但也不提供随 R 一致的 \(W_R^7\) 控制。

明确未付项是同一临界双真空联合律下 \(Y_R\le C V_R^2\lambda_R^3\)，其中 C 与 R 无关。若另证该界，才得到原 proper-Q 三阶质量一致界及 \((M_w/\lambda_R)^2\) 的一致可积性；仍须另付 inverse-source 历史权、NS 旗标和宏观捕获，不能直接推出原非高斯幅度。本批没有这些推论的前提，也没有原题的纯幂归一化、唯一全标度极限或全 Möbius 协变证明。

## 9. 本批读取、来源与执行边界

冻结草稿及companion保留response的实际阅读史。Root完整读HM177／审87、TCM v1 185／审131、DCI264／审131及六数学freeze；另完整读TCM v2 185、修订146／freeze118、格式核查13／freeze163。六数学来源账全部48条及角色／阅读范围字段已读；来源准备memo29／freeze389、转录前置memo15／freeze377、冻结draft166及companion非inventory说明已读，清单按元数据核准。不声称又全文读遍所有祖先证明。17份原JSON、五处内嵌作者、TCM两处字节双向恢复与原source ledger恢复由root独立核验，首次物化运行通过。

六数学作者／审者账48条＝42本地occurrence／11不同blob＋6个primary URL occurrence／2个URL。V2只重复8条（7本地＋1URL），不增加阅读或票；七顶层数组共56条，10存储数组80条含24嵌入重复。17原JSON递归358完整身份声明／40路径／40blob，与25原件合并为42blob。历史83个ref/blob声明解析为7个ref/path/blob三元组、同一399c3ff0历史ref；原44处null、8处含pending字符串原样。当前4ee34旁匹配另列：六数学账34个occurrence有匹配，7blob／51路径；连同v2后39个occurrence、仍7／51，不回填原作者null。

Root后到primary选段阅读单列：完整读[ADC v4 Appendix A.1–A.2](https://arxiv.org/html/1912.07973v4)，其更高访问限制只针对该证明；完整读[EGPS v1 §6.2](https://arxiv.org/html/2510.23423v1)，保持两次访问和d>4的范围，§6.1未完整读证的引理不新增采用。[Part III v1 Lemma4.2](https://arxiv.org/html/2509.02850v1)及证明只供后续重叠图switching导航，不推出删域平均容量单调，也不是本批新前提。三项均不冒称整篇全文或本地raw全文身份，新root阅读不回写旧账。

Root三次元数据显示截断已补读必要部分：HM审者头、DCI两来源账、旧导航helper中段；实际数学主稿与冻结draft全读无缺段。Scale来源准备首次wrapper读取失败后另立修正版；转录前置首次tuple／JSON array比较失败的脚本与三未完成草稿保留，规范字节比较后通过，不采旧草稿预写PASS。Root本批整合helper第一次apply_patch因无加号空行被拒，发生在创建文件和Python运行之前；只读确认文件不存在后按每行自动加前缀重建，原事件另存。各作者／审者执行史、旧准备六件、B40准备事件与UNKNOWN恢复分开绑定。数学程序、枚举、模拟、符号计算、收到helper与旧数学checker执行0；root仅自写uv元数据工具。

冻结draft未改，本报告九项显式替换和六导航九操作均可逆。Signed余项、删域平均漂移以及任何高矩后继不作本批前提。提交前再只读核main、完整树、本unit与AGENTS，保每一未选叶mode/type/blob，以真实父作非强制条件更新；随后逐个完整raw回读并另交回执。原始全部联合义务继续OPEN。
