# thermal_localization011 → root：TL 交接与冻结身份

日期：2026-10-11 UTC。完整题面仍 OPEN。本分支不自签独立 PASS；root 预定由未参与形成的 SI 作者独审。

## 1. 本轮完成的最强结果

主稿为 [work/thermal-localization.md](../work/thermal-localization.md)，全文 11 节，TL1–TL42。

设 \(S_R=\mu^{\rm f}_{\Lambda_R,\beta_c}(\sum_{x\in\Lambda_R}\sigma_x)^2\)。对任意外侧配置 \(\eta\)，包括混合正负边界，真实 DLR 核满足

\[
\chi^2(\gamma_{R,\beta_c+\delta}^{\eta}\Vert\gamma_{R,\beta_c}^{\eta})
\le e^{72\delta^2S_R}-1,
\qquad 0\le\delta\sqrt{S_R}\le1/100.
\]

已在上侧完成热力学极限的任意零场 Gibbs 态 \(\nu\) 也有此局部预算，但基准是保留其实际外部环境分布的临界条件核混合 \(\lambda_{R,\nu}\)，不能偷换成临界自由盒。对小集 \(S\) 的原态比较为

\[
\operatorname{TV}(\nu|_S,\mu_c|_S)
\le \tfrac12\varepsilon_{R,\delta}
+\sum_{x\in S}m^+_{\Lambda_R,c}(x),
\quad
\varepsilon_{R,\delta}=\sqrt{e^{72\delta^2S_R}-1}.
\]

全文的场版本使用同一原临界参考方差 \(\Gamma_N\)，条件为

\[
R_N/N\to\infty,\qquad
\delta_N\sqrt{S_{R_N}}\to0,\qquad
\kappa_N=(N^3/\Gamma_N)a_{\lfloor R_N/2\rfloor}\to0.
\]

这里 \(a_r=\mu^+_{\Lambda_r,c}\sigma_0\downarrow0\)，没有输入未知上侧磁化指数。IR 给 \(S_R\le2133C_{\rm IR}R^5\)，所以 \(\delta_N R_N^{5/2}\to0\) 是充分热条件。全文证明了：

- \(\mathcal H_s\) 上 BL 误差至多温度项 \(\varepsilon\) 与 \(\kappa+N/R\) 的线性组合；
- 所有固定阶、全部实 Schwartz 混合矩误差至多 \(C_k[\varepsilon+\kappa^{1/3}+(N/R)^{m-3}]\)，\(m>3\)；
- 真实无限态源尾、一致高矩、较弱加权 Hilbert 紧性、强 \(\mathcal S'\) 场律转移；
- 固定有限探针的整个变换及同一个固定纯幂规范双向继承。

奇矩没有因选择任意 Gibbs 态而被错误置零：它们由比较趋向原临界态的值。窗口也控制可能的相干磁化背景，但未假设其幂律。

## 2. 新证明的核心与依赖

1. Ding–Song–Sun Corollary 1.3 对任意实外场给 \(0\le C_h(x,y)\le G_0(x,y)\)；这是外部既有定理。
2. 若 \(F\) 的各坐标半振幅至多 \(\ell_x\)，则 \(L=\sum\ell_x\sigma_x\) 的 \(L\pm F\) 递增。FKG 直接给 \(\operatorname{Var}F\le\operatorname{Var}L\le\ell^{\mathsf T}G_0\ell\)。
3. TG 只用于零场族，控制自由模型到 \(2\delta\) 的正源方差。任意场模型的 Fisher 路径由上一步支付，再用两倍倾斜的三角积分核推 \(\chi^2\)。
4. 真实最近邻条件能量含全部跨边界边；其半振幅 \(\ell_x=\deg_{\Lambda_R}(x)+|k_x^\eta|\le6\)。
5. \(\chi^2\) 的同环境混合及数据处理留下真实外部环境。随后用临界正负边界共同耦合。
6. DSS 中心化指数界对任意带符号源先取正包络。统一平移块预算通过 Minkowski 支付所有 Schwartz 尾，不假设远块独立或上侧二点由临界二点支配。

原有限 TG 的 \(R,K\) 允许不定，保留 \(T=\operatorname{Tr}(G^{1/2}RG^{1/2})^2\)、\(b=\|G^{1/2}RG^{1/2}\|_{\rm op}\)。一般图条件出现 \(4\delta b<1\)，原因是任意场似然的 \(2\delta\) 端点还要用自由 TG 的双倍估计。

## 3. 原始来源及真实读取范围

DSS 可读 URL：

- 成功：<https://arxiv.org/pdf/2107.09243>。页首确认 arXiv:2107.09243v3 [math.PR]，2022-03-28，13 页。
- 失败：<https://arxiv.org/html/2107.09243v2>，DisabledError。
- 已完整读取模型 (1.1)、Theorem 1.1 / Corollary 1.3、全部 §2 证明含 Lemma 2.1、§3 Corollary 1.3 两个证明。工具提取实际范围覆盖 LF0–941。
- 后续页面返回并读到 Corollary 1.8 与 Appendix A；不采用只在严格高温区的指数混合。
- 可供 root 复核的 web ref：turn404view1、turn407view0、turn408view0。root 已另行成功读取同一 PDF。

ADS 连续性：

- 成功：<https://arxiv.org/pdf/1311.1937>。页首确认 v3，2014-06-29，33 页。
- 实际核读模型/free/plus 约定、C1–C4、主定理语境、§1.4 Corollaries 1.4–1.5 的三维最近邻应用；采用 \(m^+(\beta_c)=0\) 已发表定理。
- 不声称全文读完 ADS 的无限随机流证明。可用 web ref：turn408view1、turn410view0、turn410view1。

本分支全文读当轮 AGENTS、own ENTRY、own 两个 input 文件、TG/TW 两主稿及两完整 review。没有读 AGENTS2，没有读或修改其他 unit。本轮唯一采用的临界参考源预算是 TW7 对一个固定正块探针的二阶界；其来源和已完整读取的 TW 独审关系写在主稿 §6.1、§10，没有虚报祖先原文阅读。

初次误用 repo 根 input 路径的两次 cat 失败，随后改正。一次合并输出截断后，TG、TW、TG-review 已分别全文补读；TW-review 在原合并输出中完整显示。搜索命中的非原始摘要或数值论文未采用。

## 4. 取舍与严格限制

Ghost 嵌入本身正确，但把正边界当作零场额外自旋后，TG 迹出现
\((m^{\mathsf T}Am+2k^{\mathsf T}m)^2\)。独立偏置自旋已使它是 \(O(n^2)\)，实际评分方差却只有 \(O(n)\)。主稿 TL42 保留完整精确分解，有限程序核对。它解释为何采用截断比较，而不把这个代理均值成本误当成原临界物理发散。

在 \(\delta=0\) 把环境混合改掉已有一颗内部自旋的反例；有限支持能量插入则只构造外部仍临界的非均匀模型。以上均是适用边界，未被宣称为原题反证。

TL40 用真实 \(a_r\downarrow0\) 构造一个确定、全实尺度、非空的窗口。但未得到 \(R_N\) 的多项式上界，不能报告无条件纯幂温度宽度。更不能将 TW 的 \(\delta_NN^2\to0\) 窗口直接识别为无限上侧态窗口。没有全体积 TV 断言，没有原题四阶正幅度、完整共形性或纯幂存在性证明。

## 5. 新执行与证据等级

命令：

~~~text
uv run research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/check/thermal_localization.py
~~~

仅执行 1 次；Python 3.12.14；开始 2026-10-11T22:29:12.460919+00:00；结束 22:29:14.470613+00:00；PASS；40146 个 exact assertions。21 个场/边插入案例，加 5 个 ghost 案例及两个混合/观察收缩检查等。所有数学比较用 Fraction；指数通过有理数上界支付。大量断言是逐配置支持与单调振幅检查，不能解释为相同数量的一般定理。

源码及完整 JSON 已读回。没有程序失败或重跑。没有执行旧检查，没有删除旧 pyc。文稿检查修正了几处 LaTeX 转义漏写和一个交叉引用笔误；未因此改变数学论证。

## 6. 冻结字节身份

输入固定 head：10ca00b79a25321da9d5e850f9a72963e11e7dde。该身份由 root 给定 connector 快照；本分支没有调用 Git 或 Forum。未独立审计整个仓库的全部旧文件，实际读取文件身份如下。

| 文件 | bytes | LF | SHA256 |
|---|---:|---:|---|
| 当前 AGENTS 临时副本 | 817 | 30 | 49ff520dbef71839bf31dc590e8e94e1795d5ef27eb247341e09a6d159f16e25 |
| ENTRY.md | 5979 | 67 | 0f48c60de105a45a31f733a54a65ca5700bff9055fb0b71f6dab12701e1a1ce8 |
| input/problem.md | 2354 | 18 | 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634 |
| input/README.md | 1567 | 19 | 3fd0386de280cd236b310f326a26727039022d01bfb79aaa0a317d03d51ae76d |
| work/thermal-geometry.md | 25565 | 425 | 49603eba88b1edb5fd940c194dc008e0278b50793bbbc7ad81aba12b8e744bb4 |
| work/thermal-window.md | 12564 | 272 | 8a6243bdb25601f4f3df31be602e26e43c97565ebcaa3f6a2841e086df37f03d |
| work/review-thermal-geometry.md | 13067 | 226 | 6226eb8b27055409eb45158a4f8a20c707eeb3c8471c00a8671e6da2d46ce452 |
| work/review-thermal-window.md | 17506 | 317 | a1a60501052246b7e73b953a209de53d90fb10d601dcfda43bb8b0ebe5535de2 |

供独审的三个固定成果：

| 文件 | bytes | LF | SHA256 |
|---|---:|---:|---|
| work/thermal-localization.md | 26377 | 487 | d65acb6b94ba5ec3e138dde1d7c4fdd24e95f03d78154687cbe9ec93c5ca89e0 |
| check/thermal_localization.py | 12562 | 286 | 335c5ef0b8fbf87affd7a51c1edd1ced98fde65be38999323fb2a8df8fd09925 |
| check/thermal_localization.json | 13319 | 277 | 2f8810e82d310bb1974a1f7ff993c29b57cb10b2ea086e1e3a7bfdae971fd0a0 |

本交接不自嵌自身哈希；由 root 的 batch manifest 记录最终身份。当前只写本交接、上述主稿及新 py/json 四个授权文件。

## 7. 后续任务

本分支 TL 已冻结交付。root 已安排之后独立审查 nonlinear_channel011 的 NC 全文，包括两个有限图校准；本分支此前未参与 NC 的形成，也未读取其主稿。开始后将按新的授权范围另存审查，不修改 TL 冻结字节，除非独审提出具体修正。

