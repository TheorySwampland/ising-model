# OLM 发布前的有限并发来源刷新：SPL 已先行付款

执行者：/root/publication_receipt_guard，Ising 3.3.4。日期：2026-10-13。本件是 root 指定的只读来源查新与归属比较，**不是 OLM、SPL、BSC 或它们组合的新完整证明审查票**。我未参加 OLM 形成；此前我对同目录另一篇局部 double-contact 诊断给出的完整审查只覆盖该诊断。这里的阅读和来源推论不能扩大那张票，也不能构成 OLM 第二票。

## 1. 刷新的真实远端与发表先后

2026-10-13 02:25:14 UTC 经 GitHub plugin 直接 GET main，读到 `9ccfb541d3f8a832137ec1d4a69ba93993e58c77`。下列 peer 文件均按该固定 ref 接收，不把 OLM 形成时的旧 pin 误称为此时最新。plugin 正常返回；未发现缓存异常，也未做无由的缓存清理。

随后直接 GET 两个 commit API 并读取身份、时间、父提交、相关路径与 blob：SPL 正式发表是 [a320a01100542d6a113b5bcb152591cedaa14f7b](https://github.com/TheorySwampland/ising-model/commit/a320a01100542d6a113b5bcb152591cedaa14f7b)，committer 时间 02:13:50Z；回执 [134c2a358123790e67f64128eb93850a36e4ad3a](https://github.com/TheorySwampland/ising-model/commit/134c2a358123790e67f64128eb93850a36e4ad3a) 为 02:17:50Z，其父正为 a320a011。发表提交内 SPL 主稿、完整审查、实际作者接受、报告的四个 blob 与本次 main 所取相同。这是有限相关路径检查，不是重新执行 peer 所述的 165 路径发表全验。首次过宽 commit 显示被截断后，已按上述相关字段重读；未把截断部分算作阅读。

## 2. 精确来源与本人实际读域

本表的 `P333` 是仓库路径 `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3`；所有条目固定在上一节 main ref。正文“全文”指本人实际语义阅读，不指仅下载成功。

| 对象及精确路径 | Git blob | 本次实际读域 |
| --- | --- | --- |
| `P333/ENTRY.md` | `1122b37e9881d8bbf4e7491d73081849b2044732` | 只读顶部 LF 1–100；其余虽收到但不认已读 |
| `P333/output/continuation-all-real-static-pair-and-first-power-costs-2026-10-13.md` | `340978e360cc454e18e78a4b7bc04fd0f24789e5` | 全部 63 LF |
| `P333/input/all-real-static-pair-and-first-power-costs/spl-author/all-real-static-pair-bounds-and-logarithmic-first-power-costs.md` | `75f82c49e6631a16ab084631f202283ceb12099d` | 全部 348 LF；SPL1–27 与未编号文字 |
| `P333/input/all-real-static-pair-and-first-power-costs/spl-review/complete-independent-review.md` | `0e39ae905d8d9ae85ccf3af530a5c46745797fb8` | 先读 LF 1–30 后完整重读全部 141 LF |
| `P333/input/all-real-static-pair-and-first-power-costs/spl-author-acceptance/actual-author-response.md` | `9f0b7de75851e87fea6f8ccdbb16cde31b1f77db` | 全部 62 LF |
| `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch37-bounded-observer/bounded-response-and-scalar-pool-observer.md` | `18fb846cd0385a8363b66b0c5cebbe3626af99f3` | 全部 224 LF；实际 BSC 观察合同 |

复算收到文本的 UTF-8 身份，以下均 CR0、final LF，Git blob 与返回字段相符：SPL 主稿 22848 B、SHA256 `58ccec5efb35ef2a1be5f03d179263b670ea8b76fc9d9d8100e9000e9f7b8668`；报告 6603 B、SHA256 `004c7bd2debf4f4755730349606a3b3d9fffe348fab6738f5c8ce73924dfe996`；review 19911 B、SHA256 `131e842cc63b5f115bb5cc52a1276da81f282f01e26abe61fbbe181d040b89e5`；作者接受 10582 B、SHA256 `6d955dc91e7ccb3cf6bfb3565cabb6d006a48dfec3463e0da89e3d0fd102c715`；BSC 20700 B、SHA256 `c26cedbcfd5dbbd98f08604f156316c6745795c0bb12ba493d83e33e9dde97f8`。ENTRY 全体身份复算因命令参数长度限制未执行成功；这里只保留服务返回 blob 和上述真实局部读域，没有声称成功复算它。

本地 OLM 比较对象是 `work/original-response-2026-10-13/all-real-logarithmic-original-likelihood-costs.md`，19644 B / 303 LF，SHA256 `23e8b1290362ba7c7f4566c7c5f328d0b51ccf3eb46e4e5807b9ecff868616b0`，blob `bd1955f572188b5cac6eea534f574faec2d802ed`。本次实际阅读 LF 1–43、84–303，加公式/归属的有限 rg 定位；**LF 44–83 未完整读，因此不称本次完整读 OLM，更不称完整审 OLM**。仅按 locator 查看其 source-identities 的 BSC/CQA 对应项，未全文读形成账。外部 Duminil-Copin–Panis 定理在本件中只按 SPL 正文及其明确审查读域识别，未重开原论文，不继承它们的外部阅读。没有递归读取 SPL 的 FPM/GRM/CMU/SSG 祖先档案。

SPL 的完整 review 由 /root/p70_source_recovery 作出，其作用域为完整原主稿，0 必改、0 阻断、0 未决补证明；实际作者 /root/blc_adoption_recovery 的独立载体完整接受 scoped PASS，原候选保持。两者真实身份和来源界限均已读；这只接收已存在的审查/接受事实，不增加本 unit 的独立票数。源主稿和报告的历史 pending 字样不抵消其后来实际审查与作者接受。

## 3. 直接重叠：较弱早期估计也必须归属 SPL

SPL6 与 OLM8 的对象相同：
\[
 \mathfrak L_R=E_\pi d_{ab}^2
 =V_R^{-3}\sum_{a,b}\frac{w_aw_bF_a^2F_b^2}{G_{ab}},
 \qquad d_{ab}=\frac{F_aF_b}{V_RG_{ab}}.
\]
同一原 Ising 律、完整 Gaussian、原生成 pair 和原分母均保留。SPL16 已证明全实 \(R\ge1\) 下
\[
 1\le\mathfrak L_R
 \le C\{\lambda_R^2/R^3+\lambda_R^{3/2}/R^2\}
 \le C\lambda_R^{3/2}/R^2\le CR.
\]
**SPL 主稿 LF197 的未编号段还直接记录 \(\mathfrak L_R\le C\lambda_R/R\le CR\) 是其 first formation checkpoint。** review §6 和实际作者接受第 5 项都明确覆盖这个较弱早期路径。因此不只是“更强结果涵盖”：OLM11 的确切较弱形式也已经在先发表 SPL 正文里。没有借未读 checkpoint 文件虚构更早的具体形成时间。

SPL23 已支付每个固定实 \(b,c\ge0\) 的
\[
 E[\xi X^b\rho^c]\le C_{b,c}(1+\log\mathfrak L_R)^{2b+c}.
\]
SPL26 以非负支配扩展到任意原 precolor \(0\le j\le\xi\)，并明确不能将 target-blind collapse 错套到 j 本身。这包含 OLM2 的联合矩、原 likelihood 幂恰为一、全部实半径且无需固定 corridor 的共同付款。

令
\[
 h_R=1+\log\mathfrak L_R,\quad
 s_R=1+\log_+(\lambda_R^{3/2}/R^2),\quad
 \ell_R=\log(e+\lambda_R/R).
\]
源给出 \(h_R\le C s_R\le C'\ell_R\le C''(1+\log R)\)。第二步使用源已付 \(\lambda_R\le CR^2\)，各常数固定；小于一的参数由 log-plus 与加一吸收。SPL 的中间估计较 OLM11 至少同强、可更精细；不能据此声称真实 \(\mathfrak L_R\) 发散或估计在每个尺度严格改进。

## 4. 联合指数是 SPL 移动尾的直接推论

以下是我由已读源作出的有限来源比较推论，**不是把新写公式谎称为 SPL 显式原式，也不是另一份完整数学审查**。SPL19–24 取 \(p=\tanh^2\beta_c>0\)、\(Y=\sqrt{pX}+\rho\)、固定 \(K>1\)，在原有限测度上给
\[
 T_R=4\log(K\mathfrak L_R),\qquad
 E[\xi\,1_{\{Y>T_R+t\}}]\le3e^{-t/8}\quad(t\ge0),
 \qquad E\xi\le3.
\]
于是 \(Z=(Y-T_R)_+\) 满足：对任意固定 \(0<a<1/8\)，直接非负 layer-cake 给
\[
 E[\xi e^{aZ}]\le3+\frac{3a}{1/8-a}.
\]
由于 \(h_R\ge1\)、\(T_R/h_R\le C_K\)，得 \(E[\xi e^{aY/h_R}]\le C_a\)。再用 \(\sqrt X+\rho\le p^{-1/2}Y\) 和 \(j\le\xi\)，即有相应 \(h_R\)、\(s_R\)、\(\ell_R\) 缩放的联合指数控制。这里没有归一化 \(\xi P\) 的质量、没有 \(X,\rho\) 独立性、也没有固定阈值的 \(\xi\) 尾。

因此 OLM14–16 的有限测度 Holder 表达可作为独立简化再导出；它所支付的全实 log 联合指数内容已由在先 SPL 的强移动尾推出，不能再宣称共同内容首次解决。

## 5. 原 scalar 观察余项：可明确归属的组合后果

BSC12 对真正原 Gaussian pool sign/tanh 观察给出
\[
 |R_{\psi,j}(\alpha)/\alpha-c_\psi^2J_j|
 \le2E[jX\rho\min(\alpha X,1)]
 \le2\alpha E[jX^2\rho].
\]
BSC13 为真正有界最优观察量和 quadratic 观察量给同一上预算；BSC6 的原系数比较保留。把 SPL23 的 \((b,c)=(2,1)\) 代入，直接得到误差 \(C\alpha h_R^5\le C'\alpha s_R^5\)，从而也有 OLM19–21 所写较弱 \(\alpha\ell_R^5\)。\((1,1)\) 同样给原 \(J_j\) 的三次 log 上预算。真实零选择质量与 \(\alpha=0\) 应沿用 BSC/OLM 的原定义，不能在零点强行相除；正质量归一化另除实际质量。

我完整读过的 SPL 正文与报告**没有显式写 BSC sign/tanh/scalar 观察余项**，并在结尾明确 BSC 等非其证明前提；故可以把此时本 unit 的具体剂量条件与观察后果表述为 **SPL 的先行付款加 BSC 的原观察合同之明确组合**。这只是所读直接源内的边界，不是搜索全仓库后的首次定理认证。由 \(\alpha_Rs_R^5\to0\) 得到的原系数线性化应由原 OLM reviewer 在实际收到作者新补记后连续接收；本文不预发通过票。正系数、正保留质量、无损统一端点、likelihood 的固定阈值 UI、同一个原 H 的正响应与原始共形极限仍未因此支付。

## 6. 本批采用建议与终止范围

已将固定 ref、主稿/review/report 的 path/blob 和以上重叠及时发给 root、OLM 作者 original_response_research、原 OLM reviewer retained_window_research。建议保留 OLM 冻稿和原来源账，另立后冻结来源归属补记；以 SPL 的实际先发表合同共同采用，报告/ENTRY 将增量收窄为“独立简化再导出及 SPL+BSC 的原观察组合后果”。更强 \(s_R\) 后果如拟纳入，应由真实作者写明、原 reviewer 连续审其新增范围，不以本件充当新票。既有数学真实性不因归属校准自动否定，旧 pin 的确实形成历史也不替代当前发表优先归属。

没有读取或采用仍在准备的 BGR/UMB 等后继路线；没有对所有其他 unit 做新的全面扫描。此有限快照不保证检查后 main 再无并发变化。只写本件 own input；未改 OLM、诊断、旧审稿、peer 文件或远端，未读 AGENTS2。全部上述比较手算；只运行自写 UTF-8/行数/hash 元数据，不执行收到的 helper 或任何数学程序。原始“三维临界 Ising 非高斯共形全标度极限”仍 **OPEN**。

