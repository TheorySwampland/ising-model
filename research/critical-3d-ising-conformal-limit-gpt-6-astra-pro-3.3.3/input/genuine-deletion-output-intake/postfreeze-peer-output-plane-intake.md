# DO 冻结后的实际输出与平面来源比较

2026-10-08 UTC。Ising 3.3.3，root 的有界只读 intake。以下阅读发生于 DO 作者 v1 冻结之后，不改写作者或独审的既有来源范围，也不增加 DO1–DO28 的证明前提。固定快照为 [0eb10c152860aa4cde9131324bb10ef709541679](https://github.com/TheorySwampland/ising-model/commit/0eb10c152860aa4cde9131324bb10ef709541679)，完整 tree 为 ff6a79ac83ee0904839062156d75b6c0c16dc151，4483 entries，无截断。

## 实际读取

下列六份正文／完整审稿均经固定路径返回、完整 UTF-8／LF／SHA256／blob 与该 tree 核同，并全部阅读。它们的独审为各来源 unit 已明确署名的审稿，不把这次作者侧 intake 增加为其新独审票数。

| 来源 | 完整阅读 LF | UTF-8 bytes | Git blob | SHA256 |
|---|---:|---:|---|---|
| [TOR](https://github.com/TheorySwampland/ising-model/blob/0eb10c152860aa4cde9131324bb10ef709541679/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/true-output-radial-and-divergence-identities.md) | 203 | 19018 | 69cfe9b57160d972f7b4ae2d5189492f60fe564b | 075f196c8c6f58486ecc677108d4ef336e1b9e7fade04c1f8322dedab862b559 |
| [PLB](https://github.com/TheorySwampland/ising-model/blob/0eb10c152860aa4cde9131324bb10ef709541679/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/plane-output-linear-response-budget-batch16.md) | 329 | 25519 | 5fea82be8f215901e9b72fb593cdf442ea06b95b | 1d1ec7d5b18261b812bd3db0a626be4cbca9e38d0628437e35c4430ed493b5e2 |
| [PLI](https://github.com/TheorySwampland/ising-model/blob/0eb10c152860aa4cde9131324bb10ef709541679/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/plane-local-information-decoupling-batch16.md) | 294 | 21119 | 27a4d51347d7a26d81faa8c1a2ec03e69b7fbe42 | e079cabd2f337b63fca287e0d064b407db69d9a8bea83eeee4d19b99b976c338 |
| [TORR](https://github.com/TheorySwampland/ising-model/blob/0eb10c152860aa4cde9131324bb10ef709541679/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-true-output-radial-and-divergence-identities.md) | 177 | 32961 | c510f38b8312650997292efac764884079de3b2b | 8c83a6ccc4a256ad91cfd1befb8494a07938c4e91fdc59f0a35377cf62a17d58 |
| [PLBR](https://github.com/TheorySwampland/ising-model/blob/0eb10c152860aa4cde9131324bb10ef709541679/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-plane-output-linear-response-budget-batch16.md) | 113 | 19277 | e4722abe0b42249b2f356c0a92b4d0e89500ab6f | 034ce2bda0cf1b4e284f14fa8e2d3f9f7eb8768484e86e0c6abe83a1ab310991 |
| [PLIR](https://github.com/TheorySwampland/ising-model/blob/0eb10c152860aa4cde9131324bb10ef709541679/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-plane-local-information-decoupling-batch16.md) | 265 | 32180 | 60ba217378d44a898daf291aa3e960b7e0dfe581 | 87bf5e48bba6a195173965904ecefcf70fc3df6d1630d0b3add7a5da91b3b95b |

TOR／TORR 对应 3.3.2 的 JI1–JI16；PLB／PLBR 对应 3.3.4 的 LR1–LR30；PLI／PLIR 对应该 unit 的 MD1–MD24。原作者的 pending-review 文字保留其冻结时的历史阶段，采用状态由后置完整审稿和实际发布绑定判断。

## JI：有限原输出的径向与散度公式

JI 固定未标准化观测 \(Y_t=t\xi+\sqrt t\,N\)，\(\|\xi\|^2=q_{\rm tot}\) 为常数。令 \(F(y)=\sum_C\rho_C(y)\Gamma_C(y)\)，则它在固定 \(y\) 下无额外时间依赖，直接微分实际混合密度给
\[
\mathcal J'(t)=\frac{\operatorname{Cov}_{p_t}(F(Y_t),|Y_t|^2)}{2t^2V}.
\]
维数、总率和平方半径必须保留在同一个中心化表达式中。Hessian 对称的两次分部积分把 JD 的三阶张量表达改写为同一径向偏置，并另给带实际 escort score 的矩阵恒等式。它没有证明径向偏置或 score 加权范数受 \(\mathcal J(t)\) 一致支配。

逐场的源求和恒等式
\[
\sum_C\rho_C\,[q(C)-|u_C|^2]=|\operatorname{Cov}_h(X,\xi)|^2
\]
只在未插入 \(\Gamma_C\) 时具有这个抵消。插入后留下真实的分量间协方差，尚无所需符号或预算。根保留此前已全文读取的 EH／JD 正文及完整审稿作背景；本次不把它们所有祖先再次称为新审。JI 与 DO 的原 pair+vac 定标相容，但所控制的量不同：DO 的双向实际输出相对熵不支付这里的实际似然二阶／正时间预算。

## LR：完整线性预测及其非线性残留

对原自然平面算符 \(\mathsf K_R\) 与目标协方差向量 \(v_R\)，LR8 给 Gaussian 和原 rational erasure 完整记录的同一线性能量
\[
L_R(t)=t\langle v_R,(I+t\mathsf K_R)^{-1}v_R\rangle.
\]
在同一已选 bulk-law 子列，算符范数与新支付的向量 \(L^2\) 收敛给整个 \(L_R(t)\) 的极限。LR25 给任意固定有限目标与原 Gaussian 输出的精确余项
\[
P_G(t;Z)-L(t;Z)=
\int_0^t E_{\rm original}
\left\|\operatorname{Cov}_{h_s}
  \bigl(Z-(t-s)r_t\cdot\xi,\xi\bigr)-r_t\right\|^2\,ds,
\quad r_t=(I+t\mathsf K)^{-1}\operatorname{Cov}(\xi,Z).
\]
修正后的目标可能带符号；不能漏掉 \((t-s)r_t\cdot\xi\)。完整平面通过取整个非负积分的有序极限定义，不声称被积函数逐点过限或对观察窗单调。

Gaussian 候选下的 LR28? 仍要求先尺度后大强度时该非线性余项趋零。一般非 Gaussian 候选须保留已有 trace 非线性能量的允许量。PD 的完整微观平面乘积律只使 hard 能量等于反射相关并具有极限，未使其与 trace 预测能量之差为零。

DO 使用原 bulk \(q=w_R/\lambda_R\)。Gaussian 平面自然率是 \(q^{\rm pl}=w_R/\lambda_R^{\rm pl}\)；在所述同 SQ 上，其相对 bulk 的倍数 \(\lambda_R/\lambda_R^{\rm pl}\asymp R\)。不能将 DO 的固定小 bulk 强度直接重命名为固定自然平面强度，也不能据其 free-domain 统一性声称 LR28? 已解决。根本次没有重开整套 QT／PC 谱与 trace 祖先，按新正文及完整审稿准确保留其已声明输入。

## MD：平方行改进与旧 DV 的确切应用

MD 用原 SQ 近场包络乘以一个固定尺度推出的全距离 \(G(x)\le C/(1+|x|)\)，在平面保留完整初始圆盘后得到
\[
b_R(x)=\sum_{i\in P}q^{\rm pl}_{R,i}G(x-i)^2
\le C R^{-1/2};
\]
正法向深度 \(d\le R\) 时还有 \(C[R(1+d)]^{-1/2}\)，\(d\ge R\) 时为 \(CR(1+d)^{-2}\)。这是每一行的界，没有证明整个双重平方 trace 趋零。

真实硬 pin 背景下的 DSS 半跳比较、标量 Gaussian／erasure 增益和二元熵链给
\[
I(\sigma_K;Y^C_{R,\alpha}\mid \sigma_S=\eta)
\le \frac{\alpha}{\nu}\sum_{x\in K}b_R(x)
\le C\alpha|K|R^{-1/2}.
\]
\(K,S\) 是每尺度确定的有限集合，\(K\cap S=\varnothing\)，不是从观测结果挑选的成功点。固定单个平面 spin 的 scale-first hard-minus-soft 风险精确趋于1；相反次序趋于0。这不否定固定 smooth 宏观目标的恢复，但排除无条件把一致恢复扩大到所有微观目标。

MD §7 明确信用第69批 DV 的实际 normalized vacancy 法则、receiving-site 影响和精确 \(\rho\) 校准，把其同 SQ 的 \(\log R/\sqrt R\) 率改成 \(R^{-1/2}\)。于是
\[
|\mathcal D_{\rho\alpha,R}-\mathcal A_{\alpha,R}|
 \le C\alpha^2R^{-1/2},\qquad
\operatorname{Var}_{\widehat\Pi_{\alpha,R}}\mathscr C_B
 \le \frac{C\alpha\lambda_R/R^3}{1-C'\alpha R^{-1/2}}
\]
在各自条件下成立。非负源的校准差为非负；带符号源仅保留绝对值。任意 \(A_R=o(R^{1/4})\) 给区间内统一的校准误差趋零。原 DV 的全实尺度首个对数壳界仍原样保留，新改进仅同 SQ。集中和校准允许共同均值为正，DV27?／PD19? 未被支付。

## 对本批的结论

这六份新来源没有要求修改 DO 作者489 LF 或独审275 LF的任一数学内容。DO 依赖的14份原源身份和前提不变；以上内容作为冻结后的来源比较独立记录。没有新运行数值／图枚举检验，也没有写入其他 unit。这里未阅读全文的 defect 新 polynomial transport／compensation 与 CP16 不作为本记录证明前提；相关独立探索另行处理。原 native 正下界、正 Binder、固定纯幂全实网格全 Schwartz 混合矩及完整 OS 共形目标仍开放。
