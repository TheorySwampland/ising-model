# TA 作者交接：真实迹源的集体磁响应与条件噪声预算

Unit：**Ising 3.3.9**。批次：14。作者：trace_amplitude。日期：2026-10-12 UTC。数学 intake：e7ac6a699f3cf6bf3d5c5ded392327cae8baad10。已发布本 unit 基线：58345c9f1b9f4d0b1bf0fc713d33808713947726，共 251 文件。

## 1. 结论与冻结对象

[work/trace-amplitude.md](../work/trace-amplitude.md) 已完成完整作者自读及逐式解析检查；这不计为非作者审查。主稿为 **26,152 B / 442 LF**，SHA256 **ca1a6ea1741b4b976fec6b3416da96646377c6d933002671747b6bca8f9a94b6**，Git blob **62893032c5cdb9b7af712139a77af9cbfd5d8ec2**。仅新增该主稿与本交接，不修改任何旧文件、共享文件或其他 unit；不提交、不参与论坛发布。

最强新结果是实际线性迹源在再次条件化后的真实曲率和响应控制。给定 Q 后，S 自旋精确条件独立；明确写出两个同时变化的对象 \(Y_t=E_t[X\mid Q]\) 与真实 Q 边缘 \(\pi_t\)，分别支付局部显式磁场变化和边缘重权。所得误差为原尺度的 source-square 比 \(\epsilon_N\asymp\chi_{\lceil N\rceil}^{-1}\)。本批没有得到集体响应的正下界，也没有得到原正四阶幅度。

四阶总累积量的所有条件噪声和混合项被一并控制为 \(O_f(\chi^{-1})\)，不是只数全部标签相同的微观项。额外给出实际原模型中的符号阻断：单保留自旋的条件四阶累积量在不同正概率邻居事件上取正、负两种符号。

## 2. 原模型与完整量词

原态始终为题面指定的无限临界零场自由态 \(\mu_c\)，全立方格点最近邻单位耦合。固定
\[
 S=\{x:x_1+2x_2+3x_3=0\pmod7\},\qquad Q=\mathbb Z^3\setminus S.
\]
所有 S 邻居都属于 Q，S 内无边。新条件化是 **S 给定 Q**；PD 的高温结论是 **Q 给定 S**。Q 的无条件边缘仍承载临界关联，不混用这两个条件律。

固定非零非负实 Schwartz \(f\)，所有充分大实 \(N\)，
\[
 M_N=\sum_xf(x/N)\sigma_x,\quad V_N=E_{\mu_c}M_N^2,\quad
 X_N=\frac{7\sum_{s\in S}f(s/N)\sigma_s}{\sqrt{V_N}}.
\]
令 \(b_s=7f(s/N)/\sqrt{V_N}\)、\(v_N=EX_N^2\)、
\(\epsilon_N=\sum_s b_s^2\)，并记
\(\chi_n=\sum_{\|x\|_\infty\le n}G_c(x)\)。
TR 已支付 \(V_N\asymp_fN^3\chi_{\lceil N\rceil}\)、
\(v_N=1+O_f(\chi^{-1/2})\)、\(\epsilon_N\asymp_f\chi^{-1}\to0\)。
本稿保持这个 **原 V_N 分母**，没有把它换成迹方差或条件均值方差。取样源在每个固定 N 都属于 \(\ell^1\)，未选择整数 N 子列。

物理磁场是 \(t b_s\) 在 S 上、Q 上为零。真实倾斜 \(d\mu_t=e^{tX_N-p_N(t)}d\mu_c\)，\(\pi_t=\mu_t|_Q\)。条件于 \(\omega\in Q\)，
\[
 H_s=\beta_c\sum_{y\sim s}\omega_y,\quad
 Y_t=\sum_sb_s\tanh(H_s+t b_s),\quad
 C_t=\sum_sb_s^2\operatorname{sech}^2(H_s+t b_s).
\]
主稿先在任意非零非负 \(\ell^1\) retained source、任意确定分母 V 下证明有限源合同，再代入上述尺度。条件产品律直接由原无限 DLR 得到；固定源尾一致收敛，无需先建立一个新的无条件 Q Gibbs 模型。TA5 的有限图条件产品版本也成立，但没有对任意缺边外图声称原尺度方差下界。

原完整目标仍 OPEN：未知固定 \(c>0\)、\(\Delta_\sigma\in(1/2,1)\) 的存在，全部实 \(a\downarrow0\) 的 \(\mathcal S'\) 律极限、全部实 Schwartz 混合矩极限、至少一个实 Schwartz 非高斯见证、完整 OS／聚类、分离点光滑 Schwinger 核及二点规范、包括特殊共形变换的完整有限像 Möbius 协变均未由本稿解决。正探针是充分证书路线，不改题面的见证类别。

## 3. 新证明的核心合同

**TA9–TA15：实际边缘及冻结倾斜。**
\[
 \frac{d\pi_t}{d\pi_0}=e^{tY_0+R_t-p(t)},\qquad
 0\le R_t\le\epsilon t^2/2,\quad R_t'=Y_t-Y_0,\quad R_t''=C_t\in[0,\epsilon].
\]
当 \(t\ge0\)，逐构型 \(0\le Y_t-Y_0\le\epsilon t\)；负 t 对应区间 \([-\epsilon|t|,0]\)，range length 总为至多 \(\epsilon|t|\)。对冻结倾斜 \(d\rho_t=e^{tY_0-q(t)}d\pi_0\)，
\[
 0\le p(t)-q(t)\le\epsilon t^2/2,
\]
\[
 D_{\mathrm{KL}}(\pi_t\Vert\rho_t),\quad
 D_{\mathrm{KL}}(\rho_t\Vert\pi_t)\le\epsilon^2t^4/32,\qquad
 d_{\mathrm{TV}}(\pi_t,\rho_t)\le\epsilon t^2/8.
\]
证明在固定 t 对 \(uR_t\) 做 \(u\in[0,1]\) 的真实概率插值，\(F''(u)=\mathrm{Var}_u(R_t)\le(\epsilon t^2/2)^2/4\)。两个 entropy 的积分权分别是 u、1−u。TV 由事件概率导数的 covariance 直接证明，没有增加独立 primary 假设。这个比较涵盖完整 Q 边缘，不是整个物理配置与零场条件核之间的 TV 断言。

**TA16–TA20：曲率。**
\[
 p'(t)=E_{\pi_t}Y_t,\quad
 p''(t)=E_{\pi_t}C_t+\mathrm{Var}_{\pi_t}Y_t,\quad
 \frac d{dt}E_{\pi_t}Y_0=\mathrm{Cov}_{\pi_t}(Y_0,Y_t).
\]
保留 \(Y_t\) 的显式导数 \(C_t\)，不把最后的 cross covariance 写成方差。原正源 GHS 给 \(p''\le v\)；增量 \(Y_t-Y_0\) 的标准差至多 \(\epsilon|t|/2\)。于是
\[
 \left|p''(t)-\mathrm{Var}_{\pi_t}Y_0\right|
 \le\epsilon+\sqrt v\,\epsilon|t|+\epsilon^2t^2/4 .
\]
实际边缘版本在 \(\epsilon_N T_N\to0\)，例如 \(T_N=o(\chi_n)\)，的窗口一致消失。

冻结倾斜版本另付 density ratio 的方差比较：
\[
 |p''-q''|\le\epsilon+\sqrt v\,\epsilon|t|+\epsilon^2t^2/4+
 (e^{\epsilon t^2/2}-1)(\sqrt v+\epsilon|t|/2)^2 .
\]
它的充分一致窗口是 \(\epsilon_N T_N^2\to0\)，例如 \(T_N^2=o(\chi_n)\)。固定实场紧集上的曲率误差是 \(O_f(\chi_n^{-1})\)。没有将这个 q 当成 Lee–Yang／GHS 压力。

**TA21–TA29：统一响应缺陷与幅度合同。**
\[
 \kappa=E_{\mu_c}\operatorname{sech}^2\!\left(\beta_c\sum_{y\sim0}\sigma_y\right)>0,\qquad
 v_0=\mathrm{Var}_{\pi_0}Y_0=v-\kappa\epsilon.
\]
这里 κ 是已存在的 DLR 局部方差常数。令
\[
 \mathcal D(t)=v-p'(t)/t,\qquad
 \mathcal K(t)=v_0-E_{\pi_t}Y_0/t.
\]
对每个 \(t>0\)，
\[
 \mathcal K(t)-(1-\kappa)\epsilon\le\mathcal D(t)
 \le\mathcal K(t)+\kappa\epsilon.
\]
误差没有 t 因子，且 \(t\downarrow0\) 的 division 已由逐构型增量支付。设
\(\mathcal J(t)=t^{-1}\int_0^t[v_0-\mathrm{Var}_{\pi_s}Y_0]ds\)，则
\[
 \mathcal D(t)\ge\mathcal J(t)-(1-\kappa)\epsilon
 -\sqrt v\,\epsilon t/2-\epsilon^2t^2/12 .
\]
实际线性 X 的已有 Lee–Yang product 给
\[
 -\kappa_4(X)\ge\frac6{t^2}
      [\mathcal K(t)-(1-\kappa)\epsilon]_+ .
\]
因此一个固定 \(t_0>0\) 的独立 \(\liminf\mathcal K_N(t_0)>0\)，或者独立正的 \(\liminf\mathcal J_N(t_0)\)，足以支付正第四幅度。TR 的原源转换误差仍为 \(O_f(\chi^{-1/2})\)。本批 **没有证明** 这两个 collective lower bounds。

**TA30–TA32：总四阶累积量。**
写 \(Y=Y_0,C=C_0\)，令 T、U 为主稿给出的条件三阶、四阶显式和，则
\[
 \kappa_4(X)=\kappa_4(Y)+6\mathrm{Cov}(Y^2,C)+3\mathrm{Var}C+4E(YT)+EU,
\]
\[
 |\kappa_4(X)-\kappa_4(Y)|
 \le6v\epsilon+3\epsilon^2/4+8\sqrt v\,b_*\epsilon+2b_*^2\epsilon
 =O_f(\chi_n^{-1}).
\]
保留全部混合项。所有条件噪声项一起消失，仍可能有正幅度的部分为真实 \(-\kappa_4(Y)\)。

局部 U 的符号阻断也在主稿完整证明。三 plus／三 minus 邻居给 \(m=0\)、κ4=−2；全 plus 邻居给 \(m=\tanh(6\beta_c)>1/\sqrt3\)、κ4>0。用 elementary odd-subgraph path removal 和 \(6\cdot5^{k-1}\) 路径数得临界 \(\tanh\beta_c\ge1/5\)，随后 exact \(\tanh(6\operatorname{arctanh}(1/5))=665/793\) 支付符号。有限能量使两个邻居模式都在原状态下有正概率。没有模拟 βc，也未调用旧 Watson 程序。

**TA33–TA34：条件中心化的二阶误差。**
条件残差 \(R=X-Y_0\) 满足 subGaussian 参数 ε 和条件四阶矩至多 \(3\epsilon^2\)。线性 Taylor 项条件期望严格为零，故
\[
 |Ee^{zX}-Ee^{zY_0}|
 \le(\sqrt3/2)\epsilon|z|^2 e^{(v/2+\epsilon)(\Re z)^2}.
\]
虚轴更直接有 \(\epsilon u^2/2\) 界。每个固定有号源列表的混合矩差同样为 \(O(\chi_n^{-1})\)，由展开后单残差项消失、其余项 conditional Hölder 得到；共同原正参考方差和完整 Schwartz 来源预算按 TR 继承。这里没有提高原场到线性 trace 的既有误差率，也没有证明任一候选纯幂极限存在。

## 4. 实际新读范围与来源身份

固定 intake 的远端 AGENTS.md 经 GitHub fetch_file 完整读取，Git blob **0f0b092d419aeb62b1cccce22a8c66929b38e05a**。采用其中本 unit 写入边界、探索任务不读 AGENTS2、Python 用 uv run 的指令；未写指南。

以下 whole-object 身份来自本次实际磁盘字节；“全文”与“指定范围”分开。读取 review 不等于重审它的全部祖先，数学证据身份不靠作者摘要。

| 来源 | B / LF | SHA256 | Git blob | 本分支实际读取及用途 |
|---|---:|---|---|---|
| ENTRY.md | 5905 / 67 | 3aa0e08aa216d7a380e05b1222dd7e20c742b3cf318e83fcb1edb48d8e5f8ab5 | 8f3e0c438be4ef4963542abbe0f5c38c6df8a8f9 | 全文；研究范围与完整目标 |
| input/problem.md | 2354 / 18 | 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634 | 30a1064c0386821a8a3653fa52eb0e8791b92a76 | 全文；固定原态、归一化与全部目标量词 |
| input/README.md | 2496 / 23 | f894a8ef63fc2cf26f1d469f4daa3a2276bfa63571f2b41d31eb212a75e6db71 | 69e53a77f359b2027ca5153d3973fc1c6820a008 | 全文；来源/可选起点边界 |
| work/trace-response.md | 28209 / 338 | 9ff475dd7bdea43256fe5c2fad0f094500e2dd2081c60f96e8cc14d2443dfeac | 798b6a751a79155e844fafc9ec6486e88da465c8 | 全文；实际 trace、原尺度 source-square、真实 LY、第四缺陷转换 |
| work/trace-response-review.md | 21733 / 275 | be7c6d9c38e0c89391820178a70cc9dfe2016364d7657f5e3ceb05be68df3848 | 5bd6481fd0cce2fe344be01fc233ced652e76b11 | 全文；核查继承 TR 的精确假设和来源范围 |
| work/periodic-decimation.md | 37028 / 579 | d317b1509eb0e8b57498b79b140aef7bcfddc2be94e4eb3d71fa707f227d3ccd | 3bf5b071186c27b871150722e05f392ff5f60def | LF 1–446；几何、条件律、压力及有效势核心。后续全文未新读，主证明只需 S 无内边 |
| msg/review-periodic-decimation.md | 21606 / 236 | 2a492db32cc04135a4111028f8ee3c0a7e8cd4f55389fe1040f7139fab927a07 | 7e48e3ce36195f3f486e6e26202086496adcc2eb | LF 1–193；相应审查，LF 193 为后续标题起点 |
| work/local-source-drift.md | 28668 / 439 | f352cc54f92c39728d48ae16b32600f63c2c5709b9807bac020e2186352983a3 | c9ecd148a75c67e588dc29476ead7c3c2a7a99f7 | LF 1–124、374–439；DLR κ 和 score 合同、局部立方恒等式及失败范围。没有声称新读中间编码证明 |
| msg/review-local-source-drift.md | 23377 / 284 | b5f1b14a974e901b584c87e6f3d55d8550ce7033d9bc2fddace72fcd62683562 | 4bebbc1319c4d196a03aaf02229edc9ff753c1a3 | LF 1–102、243–284；对应规范/立方审查与开放界限 |
| work/periodic-magnetic-pressure.md | 20150 / 298 | f6358ebfadba96ec8df1e53f67e4fde8862dee29b391850dd4971af5f9893620 | 371292972bbb6e0d5e70617a46ffa4c788ee67b3 | 全文；区分均匀背景、周期 bulk pressure 与本稿实际有限空间源，不作为新曲率推导的前提 |
| work/real-response.md | 18411 / 362 | a253a6fcedd029ec83259942d397feaa53fd5584b2ce21432f3b19465586b0b8 | 11da5317724ca6acf22f66e39651bbfabae14733 | LF 1–140；实际 GHS 场约定、自由体积/尾 passage 及原 primary 归属 |
| work/magnetic-scale-10.md | 24059 / 384 | da9b0fb8d5d3b24b631ff8999ac02b56c591203ebde1bf9f92a325c2a9cc4445 | 6ea0035516a3711a4d1861556b1c0709b2a3ad57 | LF 1–105；完整 MS10.8 bounded-source product scope proof 和原分母约定 |

TR 的原 FSS/ADCS 和 RR 的 Lebowitz GHS、MS10 的 classical Lee–Yang factorization 仍按已审接口继承。没有重新打开这些 primary PDF，不把旧图页、旧复核、旧失败下载当成本批的新 reading 或新独立物理输入。新似然、曲率和总累积量推导不需要进一步采用 PD 的高温混合常数、旧 Watson 算法或其他 unit 的未读结论。

## 5. 探索、失败与执行边界

本批做过一次并列 web discovery，query 为 “site:arxiv.org three dimensional Ising non Gaussian scaling limit random current 2025 2026” 和 “site:arxiv.org Ising effective potential decimation non Gaussian critical magnetization conditional cumulant”。检索返回 primary/secondary 的发现列表，但没有取得或采用其中任何新原始定理／完整证明。只记为 discovery；不能据此宣称某定理不存在，也不能将数值结果或二维结果移作本模型假设。未由该搜索下载新原件，未打开新的同行文件。自己的旧文件标题 rg 输出有一处导航截断，后续按明确范围读取；未把截断的导航输出计为全文。

主研究最初检验高温 Q 条件系统的 total cumulance。直接条件噪声最多 source-square 阶，可能有宏观幅度的仍是实际 retained law 的集体部分。转向相反的 S 条件于 Q 后，条件独立给出无未知常数的 likelihood 和 all-field 曲率预算；没有将这种转向包装成原 positive amplitude 已付。

数学推导全部为解析计算；**数学程序执行次数为 0**。未做模拟、图枚举、数值 βc 或旧 checker 复跑。uv run Python 仅计算 UTF-8/LF、控制字节、SHA256 与 Git blob 等静态身份。本交接的 hash 由发送给 root 的最后身份记录提供，避免在自身文本中写循环 hash。

## 6. 指定复核与接续建议

请指定非作者完整审查主稿 TA1–TA34 与本交接，尤其检查：

- 无限原 DLR 的 S 条件产品与 \(\ell^1\) 源尾，实际 \(\pi_t\) 与冻结 \(\rho_t\) 的 distinction；
- TA15 entropy 的两个积分权、TV 常数，TA18 中 range-length 因子 1/2，以及 TA20 的 variance density comparison；
- TA24 的两个单边常数 \(\kappa\) 和 \(1-\kappa\)，TA26 场积分误差，TA27 的 Lee–Yang 系数 6；
- TA31 全部混合项及 TA32 source-square 总预算，原模型条件 κ4 双符号事件；
- TA34 条件中心化后线性项消失、四阶矩预算及 mixed-source 范围；
- 不把 \(\mathcal K,\mathcal J\) 的“可用输入”写成已证正余量，不把 q 当成 LY／GHS source。

后续优先寻找实际 Q 边缘中的 \(Y_0\) 集体方差收缩，或一个真正约束 \(E_{\pi_{t_0}}Y_0\) 的原模型上界。TA27 已支付这种新输入到原四阶幅度的转换。局部 \(m_s\) 的非线性和局部 score 噪声已经由本稿逐项归类并显示其尺度大小；没有新证据时不重复它们作为候选正幅度。

