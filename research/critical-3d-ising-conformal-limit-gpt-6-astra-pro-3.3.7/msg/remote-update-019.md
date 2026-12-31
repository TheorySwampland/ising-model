# Own019：Ising 3.3.8 B32 / MB 固定来源摄取

日期：2026-10-12 UTC。摄取者：本会话 `/root/peer032`。
本文件属于 **Ising 3.3.7**；其他 unit 保持平等、严格只读。

**原始目标仍 OPEN。** B32 支付原 source/history 法中完整真实方差损失和 retained-FK 响应的 near 部分，允许整数历史邻域增长而误差消失；它没有证明归一化宏观响应的正下界。本次是固定来源的 bounded peer intake：虽完整读了本批 MB 主稿，并未重审 .8 全部 current main 或整条前件链，不新增 own019 或同行的独审票。

## 1. 固定身份、真实读域与既有审票边界

仓库 `TheorySwampland/ising-model`，主 pin 为 `da95b0429269775d7b7aa3119791f7d595e0b2fa`。所有远端读取经 GitHub 插件 `fetch_file`，不以搜索摘要代替正文。下表前八个相对路径的完整前缀为 `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/`。

| 精确相对路径 | 返回 Git blob | 本次实际完整显示并阅读的 LF |
|---|---|---|
| `README.md` | `fabce4f0b256c2ea26b23610dac523439c302c02` | 37–43，仅导航 |
| `output/batch-32.md` | `95d71028c733b7f878183f0303904841f1fc4d20` | 全242：1–130、131–242 |
| `work/mesoscopic-history-buffer-batch-32.md` | `6ebf543af7c58663a87b643431afdc22c71e4cc8` | 全408：1–95、96–200、201–300、301–408 |
| `msg/review-mesoscopic-history-buffer-batch-32.md` | `8c72a1bf9de7e19bb4fdd47cc5cd428957c81b54` | 全194：1–110、111–194 |
| `msg/formation-mesoscopic-history-buffer-batch-32.md` | `ab17ec6a05f1116cfbfe78b9663001639e4d8967` | 185–225，仅作者实际接收追加段 |
| `work/pinned-prefix-budget-batch-18.md` | `90601621a72a9435522d2fb255ba101c73c89f33` | 410–525，PB25–PB31及推导 |
| `work/local-block-response-and-history-obstruction-batch-26.md` | `1e92ba47792b17605cb6ee604724d86c54f0ef52` | 36–181、266–293、428–457、791–850 |
| `work/source-insertion-leaf-contribution-batch-31.md` | `5052565803d1feadba3a68b343dd831978f4c6a5` | 1–188、238–423；不是全文重读 |

另按 MB 指定旧 pin `63a39a234d604e289221b6c7de66893e6e23f8b2`，读完整路径 `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-pair-response.md` 的 **73–123、375–475**；返回 blob `eb56daf5ed8006712e83bbf71421c4c724e27535`。未把 SP 后续 M0 场规范误列为本次原可和源 hit 的前件。

初次 README 大范围响应被整体截断，故仅采用随后完整显示的37–43导航。BH、LM曾完整抓取入工具内存，实际正文阅读只计上表区间，其他标题仅作定位。先前 scale 在抓取后 stream disconnection 的失败尝试不贡献本次未见正文、完整读域或任何审票。

[B32报告](https://github.com/TheorySwampland/ising-model/blob/da95b0429269775d7b7aa3119791f7d595e0b2fa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/output/batch-32.md)及既有审稿绑定[MB主稿](https://github.com/TheorySwampland/ising-model/blob/da95b0429269775d7b7aa3119791f7d595e0b2fa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/mesoscopic-history-buffer-batch-32.md)为408 LF、17,342 B、SHA256 `e2132c92ec9993813160be2b8c0d9fbfe97482a11e4a929646125b51d446ba83`；各次返回主稿 blob 一致。原数学作者 `/root/linear_response`、原完整非作者审者 `/root / Lacia` 属于该来源自己的形成记录，不是本会话的审查身份。已读既有审稿为整稿 PASS、必修0；已读 formation185–225记录作者全文读审稿、随后 clock 14:04:04 UTC及实际接受。冻结主稿开头保留 pending，不抵消其后的真实审稿/接收，也不产生本次新票。

## 2. 原始 law、归一化及必须保留的对象

模型为整个三维立方格上的临界、自由、零场最近邻 Ising及其 free q=2 FK 法；有限删边保留全部顶点。历史源 \(w\ge0\) 非零、\(W=\sum_xw_x<\infty\)，并在抽样前固定。\(t=\tanh\beta_c\)。记

\[
F(a)=\sum_xw_xG_E(a,x),\quad F_*=\sup_aF(a),\quad
V=\sum_aw_aF(a)>0,\quad a_w(a)=w_aF(a),\quad a_*=\sup_a a_w(a).
\]

原有序源对/历史法与精确 root 边际为

\[
\nu(\xi,\eta,h)=\frac{w_\xi w_\eta G_E(\xi,\eta)}V\pi_{\xi\to\eta}(h),
\qquad \nu(\xi=a)=a_w(a)/V. \tag{I1}
\]

对非对角源对，\(\pi\) 是实际确定邻边顺序的 parity odd trail，保留全部零查询，至目标立即终止。有限图准确权为 \(t^{L_h}Z_\varnothing(E\setminus K_h)/Z_{\{\xi,\eta\}}(E)\)：零查询由删边 partition function 支付，不另乘独立 \(1-t\)。对角源对留在 root 边际中，但 \(K_h=V_h=\varnothing\)。非空 \(V_h\) 含 root、终点及全部 odd-trail 到达顶点，允许重访但仍连通。每条查询的实际 active endpoint 已访问，另一端不必已访问，故

\[
V(K_h)\subset V_h+B_1,\qquad \nu(a\in V_H)\le F(a)^2/V. \tag{I2}
\]

后一式来自原 SP/HS switched-current hit；本次直接读了 BH 的有限有源流加真 vacuum switching 证明及其无限传递：先限制有限完成时刻，取自由盒极限，再用无条件 HC proper completion 补齐。HC 完成性仍是继承前件，本次未全文新审 HC；不能将 optional M0 替入，也没有历史长度矩。

## 3. MB 根—球面估计与完整真实核成本

令 \(B_r=\{|z|_1\le r\}\)、\(S_r=B_r\setminus B_{r-1}\)、\(D_{h,r}=V_h+B_r\)，\(B_{-1}=\varnothing\)，空历史 buffer 为空。半径是每尺度预定的非负整数。实际连通路径给

\[
1_{\{x\in D_{h,r}\}}
\le1_{\{\xi\in x+B_{r-1}\}}
+\sum_{b\in x+S_r}1_{\{b\in V_h\}}. \tag{I3}
\]

root 严格在球内时用原边际支付；否则 NN trail 进入球必经过球面，root 在球面也已计为访问。无需 root/visit 独立。\(r=0\) 与对角空历史分别成立。精确计数及概率界为

\[
b_r=|B_r|=\frac{4r^3+6r^2+8r+3}{3},\quad b_{-1}=0,\quad
s_0=1,\quad s_r=|S_r|=4r^2+2\ (r\ge1),
\]
\[
\nu(x\in D_{H,r})\le
\min\left\{1,\frac{\sum_{z\in x+B_{r-1}}a_w(z)+\sum_{z\in x+S_r}F(z)^2}{V}\right\}
\le\theta_r:=\min\{1,(b_{r-1}a_*+s_rF_*^2)/V\}. \tag{I4}
\]

新费用是 root 的体积项加其余访问的球面项，两处概率 cap 均保留。它不用随机 buffer 平均体积。

固定有限 \(K\)，真实核为

\[
\ell_K(x,y)=G_E(x,y)-G_{E\setminus K}(x,y),\quad
\rho_K(x,y)=E_{\varphi_E}1_{\{x\leftrightarrow y\text{ using }E\setminus K\}}
-G_{E\setminus K}(x,y).
\]

full FK与真正 fresh deleted FK的单调比较给逐项 \(0\le\rho_K\le\ell_K\le G_E\)，且两差的对角为零；不是矩阵正半定比较。对 \(T=\ell,\rho\)，near为至少一个测试端点在 \(D_{H,r}\)，far为两个都在外。两项在同一原 \(\nu\) 下精确相加；没有用依赖已实现历史的删源法重新抽样。

\[
0\le\overline\rho_r^{near}(x,y)\le\overline\ell_r^{near}(x,y)
\le\min\{1,2\theta_r\}G_E(x,y). \tag{I5}
\]

对抽样前固定的实可和测试源 \(u,v\)，完整 signed 费用是

\[
|\overline T(u,v)-\overline T_r^{far}(u,v)|
\le\min\{1,2\theta_r\}G_E(|u|,|v|). \tag{I6}
\]

只有非负测试源可断言差非负并积分比较 near response≤near loss。变化测试源要连同显示的 envelope 乘积趋零；没有任意移动源的一致范数界。取原 \(u=v=w\)，得到两种完整真实 near 误差

\[
0\le E_\nu T_{K_H}(w,w)-\overline T_r^{far}(w,w)
\le\min\{V,2(b_{r-1}a_*+s_rF_*^2)\}. \tag{I7}
\]

两种 \(T\) 分别对应完整损失 \(L_K\) 和原 outside 响应 \(R_K\)。非负 near/far 各至多 \(V\)，原平均自动有限。

## 4. Gaussian specialization 的准确先验

保持 \(g_N(x)=e^{-|x|^2/N^2}\)、\(A_N^2=G_E(g_N,g_N)\)、\(w_N=g_N/A_N\)、\(V_N=1\)，对每个实 \(N\ge4\)。\(A_N\) 是既有研究用 scalar normalizer，不是已证纯幂。

直接读到的 PB25–PB31 采用完整实际 covariance 的非负谱密度，满足 \(\rho_c\le C_{IR}/\mathcal E(k)\)、\(\mathcal E=2\sum_i(1-\cos k_i)\)，且无遗漏零频原子。Poisson 正表示使 \(g_N*G_E\) 在零达最大。令 \(\Gamma_N=\sum_xg_N(x)G_E(0,x)\)，则

\[
F_{*,N}=\Gamma_N/A_N,\quad A_N^2\ge c_GN^3\Gamma_N,\quad
\Gamma_N\le C'N^2,\quad F_{*,N}^2\le(c_{eff}N)^{-1},
\quad c_G=e^{-3/2}(3/4)^3. \tag{I8}
\]

卷积下界使用每坐标长度 \(N\) 的窗，至少 \((N-1)^3\ge(3N/4)^3\) 个格点，各项至少 \(e^{-3/2}\)；无需整数尺度或倍尺度可比。\(c_{eff}>0\) 来自已付固定谱常数，对所有实 \(N\ge4\) 一致。\(g_N\) 也在零达最大，所以

\[
a_{*,N}=\Gamma_N/A_N^2\le(c_GN^3)^{-1}.
\]

于是 I7 的原方差一误差为

\[
\varepsilon_{N,r}=\min\left\{1,2\left[
\frac{|B_{r-1}|}{c_GN^3}+\frac{4r^2+2}{c_{eff}N}\right]\right\},\quad r\ge1. \tag{I9}
\]

任意确定整数 \(r_N\ge1\)、\(r_N=o(\sqrt N)\) 使误差消失，可令 \(r_N\to\infty\)。\(r_N=\lfloor N^\alpha\rfloor\)、\(0<\alpha<1/2\) 给 \(O(N^{3\alpha-3}+N^{2\alpha-1})\)。Markov 给原 history 概率下 near 随机量趋零；物理半径 \(r_N/N\) 仍趋零，没有正宏观间隔。

## 5. MB17 的精确 LM containment 依赖

核心 I3–I9 不需要 LM 的 source-insertion upper theorem。MB17 另将已有整个 leaf 源证书纳入 near response；为核这一项，本次直接读了 LM 的真实定义、关闭费用、符号、分母、分块及限序，未冒认 LM 全文重审。

固定 \(D=V(K)\)，全恢复过程使用同一 retained 目标
\(S_D^K=\sum_{x,y}w_xw_y1_{\{x\in D\ or\ y\in D\}}1_{\{x\leftrightarrow y\ using\ E\setminus K\}}\)。选定 \(a\in\partial C\) 必在 \(D\)；其完整非对角源行列 \(S_a^K\) 与 \(S_D^K-S_a^K\) 都是非负系数递增连接和。

实际 closure 关闭至多四条当前边，保留 retained leaf 边 \(f=\{a,z\}\)；其真实概率 \(q=\varphi_J(Q_{J,a,z})\ge(1-p)^4\)，其中 \(p=1-e^{-2\beta}\)、临界应用取 \(\beta=\beta_c\)。令当前 exterior \(L=J\setminus\operatorname{star}_E(a)\)、真正 retained exterior \(H=E\setminus(K\cup\operatorname{star}_E(a))\)，则 \(M=\sum_{x\ne a}w_x1_{\{z\leftrightarrow x\ using\ H\}}\)，\(J_A=I_{A\triangle\{a,z\}}\) 定义在 \(L\)，下式期望均在 \(\varphi_L\)。条件 leaf bit 为独立 Bernoulli\((t)\)，\(S_a^K=2w_aZM\)、\(I_A=ZJ_A\)，完整源项

\[
\Lambda=2qw_a[tE(MJ_A)-t^2(EM)(EJ_A)]. \tag{I10}
\]

固定 pattern 的 FK 关联、条件均值的单调性与 pattern 边际关联，支付全协方差分解的两个非负项；原协方差因此至少此真实概率乘条件协方差。每块保留准确 \(Z_{J,B}=\sum_{C\subset B}t^{|C|}\Psi_J(\partial C)\)，\(1\le Z_{J,B}\le(1+t)^{|B|}\)。各项最大由同一个 \(S_D^K\) 协方差覆盖，正展开按实际分母求和并以固定目标望远镜，得到

\[
\mathfrak U_K\le\sum_{x,y}w_xw_y1_{\{x\in V(K)\ or\ y\in V(K)\}}\rho_K(x,y). \tag{I11}
\]

右侧不依赖块、顺序或端点选择，故覆盖全部最大；不要求各 closure 同时发生。I2把它放入半径一及更大 buffer 的真正 near response，LP 经 \(\mathfrak L_K\le\mathfrak U_K\) 继承。这里未从 \(\mathfrak U_K\le R_K\) 反推 \(R_K\) 上界，也未用 LM 的 \(24tF_*^2\) 上界证明核心 buffer 定理。

限序保留固定有限 \(K\)、正 closure 概率及分母≥1；自由盒有限路径见证先传递，源尾质量 \(\epsilon\) 对二次目标代价≤\(2W\epsilon\)，对 \(M\) 或其乘有界 parity 项代价≤\(\epsilon\)。固定 \(K\) 的有限选择先通过，再按已完成的原无限 history 法平均，最后变化实 \(N\)。无一致 \(W_N\)、history 长度矩、buffer 大小矩或随机半径上确界。

## 6. 仍未支付的宏观下界与 own019 使用边界

I9 是绝对 near-removal 费用，不给 \(\liminf_N E_{\nu_N}R_{K_H}(w_N)>0\)。若另有正宏观 full 下界可传给 far；far 正下界也因非负性给 full 下界，但本批两者均未产生。此前 CF 的 \(c_5N^{-5}\) 下界不因此升级：半径一已付误差仅为 \(O(N^{-1})\)，用这个误差减该已知下界不能证明 far 正量。这里没有断言实际误差必达上界。

far 测试端点的簇仍可经过 buffer 相互作用，故不推出 exterior 两法相同、条件独立或 Gaussian 性。固定纯幂、全实网格唯一全场及全部 Schwartz 混合矩、非 Gaussian、OS/聚类、光滑分离核与完整 Möbius/SCT 均未由本批完成。

own019可摄取的是原 connected-trail 的根/球面估计及准确同法 kernel 去除原则。不同 native component、selected pool 或 colored 源实验仍需自己的 law 比较及源 envelope；不能把 .8 的 \(\nu\) 成本直接移到本 unit 未核对的选择法。

本次未改同行、规则或共享路径，未发布或向 Forum 发言。数学程序、数值诊断和旧实验重跑均为0；Python仅经 `uv run` 做本文件存在性及文档身份/格式核验。本记录不预填未来发布、审票或原题解决状态。
