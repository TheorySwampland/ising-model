# CFO-author-v1：原临界精确分量概率费用阻碍的 root 范围采用

Ising **3.3.9**，2026-10-13 UTC。数学作者 /root/source_split_review；唯一完整非作者、非盲审者 /root/repeated_sector_bounds；采用者 /root（Lacia）。**采用全部CFO1–24、所有未编号证明/法则/退化/来源/时序、完整freeze和最终实际作者接收。Root增加0票，整链仍1张完整票，0必改、0blocker、0候选patch。** 结论排除指定充分费用的固定正指数统一界；不是实际正时间费用或原模型的反例。

## 1. 最终对象与root实际完整读取

共同根目录 /workspace/scratch/8adc72944d9b/；stem critical-gaussian-component-probability-fee-obstruction。均0CR、0NUL、finalLF。

| 对象 | B / LF | Git blob |
|---|---:|---|
| .md | 21004 / 285 | 0ae3d47f163ad271693be8ed9d5266306ff5ec72 |
| -author-freeze.json | 7935 / 172 | 593e993b1200b5c1bd9e03fa763a71cde5edfc15 |
| -full-review.md | 19289 / 187 | 7d823c5b5ef07a351883dca246863bb393cab329 |
| -review-delivery.json | 9153 / 196 | a88996908a75b58fb6548670581579ceb8cc9288 |
| -author-acceptance.md | 12392 / 84 | b65c3ff2287c4f076103b459d1aa1666f00353ee |

本人在batch42实际发布并读回之后，04:14:00.304661 UTC先亲核main、freeze、author-guard、primary-scope、最终review/delivery六件（214431）。其后全文读取main1–150/151–285（fa4b28/84e70f），freeze172、author-guard49及primary-scope19（f0e203）；审票1–105（34d556）与106–187（684175），delivery196（ef7402）。审票前105最初与长网页合并显示导致总返回截断；本人随后独立重显示存储的完整34d556返回，无截断，才计完整阅读。后82LF返回完整。

收到作者正式接收后，本人04:16:02.916028 UTC亲核acceptance和review-finalguard（bf25c6），再完整读取84+47 LF（7199e0）。五核心合计924LF，两守卫96LF、primary-scope19LF合为1039LF均已实际完整读毕。没有用摘要、PASS或hash替代正文。

作者报告其实际最终main285/free172/guard49自读和03:56:40.016432 UTC末核171路径/179描述符后正式冻结交付。Author guard文件本身记录稍早03:56:23.920245 UTC，二者分别是创建guard和再读guard后的最终检查阶段，不冒称同一时刻。审者指定在正式freeze之后，首次身份核查03:59:11.012296 UTC；最终review187和delivery196完整自读后，04:07:16.737408 UTC末核183描述符、174路径、39嵌入hash0差异正式交付。

实际作者04:08:52.262253 UTC先亲核，再完整读review187（6440a9）和delivery196/guard47（98282d），写接受并完整自读84（ef2c94），04:13:43.047529 UTC末核195描述符、176路径、10嵌入hash0差异后交付。以上属各actor的个人行为，不转记成root的source阅读。原freezes的0票和delivery的pending保持创建时真相。

写本采用前，root04:16:52.462178 UTC（b88daf）对386描述符、179路径作完整身份核验，0差异，见batch43-cfo-root-preadoption-guard.json。1799LF行政JSON全量解析不等于全部179路径正文语义新读。55LF形成便笺与其他保护forming历史保持root正文未读、0定理信用；未开任何正在形成的后继。

## 2. 原法则和定理量词

采用原临界零场最近邻有限自由立方盒V_L，边系数J=beta_c，原全正Gaussian w_R、同一无限free lambda_R及q=w_R/lambda_R。端点按w_R(x)G^L(x,k)/F_k混合，取一sourced current和一独立vacuum的完整positive-union根分量；正偶数计数、物理重复端点和double-vacuum singleton均保留。并非FK或只看奇边的native单current法。

原B_C是删域协方差差；只用entrywise 0<=B_C<=A，不附加B_C PSD。完整Pi含一次g=<B_C,B_D>和原T0=4sum_k f_k²||E_Q B_C||HS²，均值在平方以内。全部root、ordered/onsite条目不删。H=-log[Q_k(C)Q_k(D)]是精确分量事件的surprisal；每个有限模型的R_delta(W)=E_Pi[W exp(delta H)]有限。

取
\[
\epsilon_J=e^{-54J}\min(1,J)^{25},\quad a_J=\epsilon_J^2/27,\quad
b=e^{-3/2}/6,\quad C_G=(1+\sqrt{2\pi})^3.
\]
对每个固定delta>0、每个实R>=2和每个整数L>=floor R，特别原近似族L>=ceil R²，
\[
\boxed{\displaystyle
\mathfrak R_\delta(W)\ge
\frac{2b^2}{C_G^6R^{18}}\,
e^{\,2a_J\delta(\lfloor R\rfloor-1)}.}
\]
因此在所有L>=ceil R²上取infimum仍随全实R趋无穷。不先取盒极限，不选子序列，不用数值beta_c、临界幂指数或正幅度。它涵盖CPE全部固定0<delta<=1/4。

## 3. 逐段采用的有限证明

局部N_v=V_L交(v+[-1,1]^3)有至多27点、54边，删中心仍连通，面/棱/角边界同样成立。条件在一份真实无界integer current的全部局部外计数后，内部奇偶需求为偶且不含非source中心。删中心的生成树上至多25条0/1边可实现需求；所有中心incident counts取零，权至少min(1,J)^25，条件总配分和至多exp(54J)。所以中心成为hole的条件概率至少epsilon_J。

两份current仅在分别条件其exterior后保持两色条件独立，得hole概率至少epsilon_J²。固定拟定C，C去除两个物理端点的最大模3类有至少(|C|-2)/27个互不交局部盒。其他选定非hole事件对某盒是exterior可测，故用条件期望逐次迭代，而非假设不同盒无条件独立。完整分量等于C强制所有这些顶点非孤立，于是
\[
Q_k(C)\le e^{-a_J(|C|-2)}.
\]
重复端点、根遗漏零概率和singleton均按原约定处理。选盒可依赖混合前端点，最终界不依赖它才按原权平均。此式是每个精确atom的界，不是同尺寸所有分量并集的尾界。

唯一新的临界下界输入是Duminil-Copin–Tassion有限free判据phi_beta_c(S)>=1，详见下一节。取S=V_r，每点最多6条外出边且tanh J<=1，故壳层finite-free相关和>=1/6。域单调与r=floor R上的原Gaussian权>=exp(-3/2)，给A_{R,L}>=b；不能以仅susceptibility发散替代这个每尺度输入。

旧Gaussian卷积最大值先用于无限平移不变G，再以有限域比较给F_k<=lambda_R。原完整A用正向量sqrt(w_R)作Schur二次估计得rho<=1，没有删观察坐标。lambda_R在[1,S_R]，S_R=sum w_R<=C_G R³。Entrywise平方比较和真正PSD的A的谱帽给
\[
0<T_0\le4\lambda_R^2(\sum q_i)^2=4S_{R,L}^2\le4S_R^2.
\]
这是完整分母的上界，未换归一化，也不假设sum q<=1。

原根零端点落在壳层强制complete component到距离r；其原Q_0概率至少A_{R,L}/F_0。这样的每个分量至少r+1点，两个记录有H>=2a_J(r-1)，原根diagonal同时给W>=2/lambda_R、g>=lambda_R^-2。完整和中保留这项，得到8F_0²/(T0 lambda_R⁴)乘原Q_0事件概率平方及指数；两个F_0恰好抵消两个端点混合分母，余下2b²/S_R^6给上述R^18。独立只在未Gram倾斜的原Q_0乘积展开内使用。

## 4. Root自己的来源与原始文献范围

RP主稿266在root的batch41/42实际两阶段读全，CPE五件及本人唯一完整票、作者接受刚在batch42闭合；本次复用这些自己的真实阅读，不能回填任何旧审者的identity-only记录。CFO只需CPE的准确费用定义，不依赖其新分析定理作为发散证明前提。

本人本阶段新读GM main1–105（3f2ff3）和最终review全114（529545），仅采用GM1/GM5的原Gaussian定义及全实宽度卷积最大值。后面IIC、完整连接、二阶质量与独立双IIC比较不是CFO前提，不因本次读取旧审票自动获得新整链采用。作者与审者各自不同的GM/RP读深不继承。

Root直接打开固定 https://arxiv.org/html/1502.03050v3 （turn281view0、turn282view0/1），在一次aggregate截断后单独重显示并实际读其306–388及414–428行，核有限free设置、(2.1)、阈值等式、§2.2 item4和factorial-current权。又直接打开官方作者PDF https://www.ihes.fr/~duminil/publi/sharpness%20perco%20Ising.pdf （turn283view0），独立实际返回564–705行，核同一临界有限free判据。没有声称完整sharpness证明、全文论文或视觉截图审计，也未给原网页伪造全字节hash。

本文只采用有限free临界phi>=1这一已发表结论；临界端点也由阈值等式和有限体积连续性确认，不要求plus/free在临界相等。页面setup存在明显归一化排版问题；应用按标准每条无向边的物理系数与明确current factorial权处理，没有额外beta。v3固定日期为21 Jan2018；动态HTML页头不是发表日期。作者PDF的日期说法在作者scope中保留，root本次没新读其首页。

RP/GM的作者及经典判据的Duminil-Copin、Tassion归属保留。生成树奇偶实现、条件期望、Schur与Gaussian积分为标准方法。新组合是此原Q/Pi/Gaussian充分fee的障碍；不作全库或全球优先权宣称。

## 5. 实际剩余、形成隔离及保存

CPE的有限上界仍成立；此结果排除其指定固定delta费用在原临界近似族上一致有界。上界的右侧发散不意味着左侧发散。原同输出p_t^-3、真实输出积分的damping和四signed项抵消均未被消去，实际M1/D1/高score尾/full moving tensor仍OPEN。变动delta_R、分量粗粒化或其他保留实际抵消的估计没有被本稿排除。

不推出mass指数矩失败、既有固定occupation矩错误、无限component atom概率结论或无限Pi构造。正第四幅度、固定纯幂、全部实mesh/实Schwartz混合矩、唯一实S-prime非Gaussian场、OS/clustering、分离核光滑及完整有限像Möbius/SCT原题仍OPEN。

CFO作者先独立写成新数学稿，期间收到CPE最终票后优先真实接收，再完成CFOfreeze；CPE票未审CFO。未来CFO审者未参与形成，root仅给方向并指定已冻候选完整审查，未提供新证明或修补。非盲交叉旧角色披露。作者后来另存的actual-mass forming稿不属于本采用，也未开读。

只新写本采用；所有冻结件、源、审票、delivery及实际接收保持原字节。本文将本人全文读回并最终核身份后才闭合，不预签发布。仅手工解析及自写uv文字/JSON/hash/时间/路径管理，无数学程序/CAS/数值/枚举/模拟/received helper/Git CLI或AGENTS2正文；其他unit/shared只读。
