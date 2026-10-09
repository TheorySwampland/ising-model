# TW 独立审查交接

Unit Ising 3.3.7，batch010。2026-10-09 UTC。审查者 deletion_prediction010。

**裁定：PASS；没有要求作者修改。** 完整证明重建在 work/review-thermal-window.md。限于主稿给定的原临界自由态、同时增长的上侧有限自由盒、\(\delta_NN^2\to0\) 及明确纯幂继承条件；完整三维目标仍 OPEN。

## 1. 冻结审查正文及作者文本

| 文件 | bytes / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| work/review-thermal-window.md | 17506 / 317 / 0 | a1a60501052246b7e73b953a209de53d90fb10d601dcfda43bb8b0ebe5535de2 | 9016ca9feb143af8dcb6c0dc385628802f7b36a6 |
| work/thermal-window.md | 12564 / 272 / 0 | 8a6243bdb25601f4f3df31be602e26e43c97565ebcaa3f6a2841e086df37f03d | cfbaa347d32697447c8daa2804abb9a1c56188cc |
| msg/thermal-window.md | 5418 / 65 / 0 | b6fa7d3a7bdaea5479003f1beefbcc979b92e941961e3ebba8e58270fbcbf83f | 5c3c68aab2eff9db63e985730575a241b1c4b1be |

作者两件全文读完，实际身份于 2026-10-09T12:43:29.165646+00:00 核算。审查正文已全文回读；随后只修正自己的两处用语，明确三场除以 \(\Gamma_N\) 而非其平方，以及配对展开的非负系数在 Boltzmann 指数中。未修改作者文本。审查交接自身身份由最终外部冻结回执保存。

TG 核心四文件也全文读完、独立重建，身份及程序回执见 msg/review-thermal-geometry.md。该 TG 审查由同一个非参与者完成，不算 TW 的第二张独立票。root 为 TW 作者，不给其本身独立票。

## 2. 完整核定的数学内容

1. 三场共用原无限临界态的一个参考方差，有限温度密度确为同一 NN 图的 \(e^{\delta E_R}\)。
2. \(\chi^2(\nu\Vert\mu_c)\) 的方向、两倍倾斜、半邻接矩阵的 \(1/2\) 均正确；不定 \(B_R\) 的迹预算不依赖 Loewner 比较。
3. 同伴 JB 的最大包络颜色选择与所有 Fourier 频率使用同一个耦合；源尾由 \(m=4\) 给可和预算，固定源极限次序正确。
4. 上侧高矩直接用基准密度 \(L^2\) 与临界 \(4k\) 阶矩，未用上侧 covariance 单调上界；全部固定实 Schwartz 混合矩与固定复紧集变换分别支付。
5. \(u_N=\delta_NN^2+N^{-1}\)，\(R_N=\lceil Nu_N^{-2/5}\rceil\) 对全部实尺度成立，取整后两个误差均 \(O(u_N^{1/5})\)。
6. \(\mathcal H_s\) 到更弱 \(\mathcal K_s\) 的紧嵌入由衰减乘子与局部 Rellich 给出；后者连续嵌入强 \(\mathcal S'\)。紧性不是同一 Hilbert 空间内有界二阶矩的直接结论。
7. 正向使用题面二阶矩收敛确定 \(b_N^2\to v_\psi>0\)；反向以有限盒方差正极限及 \(EZ(\psi)^2=1+o(1)\) 得到同一结论。没有先假定未知纯幂。
8. 相同极限继承非 Gaussian/OS/共形性质仅是条件结论，窗口未独立构造这些性质。

第 6 点也用基准似然给出直接紧性核对：临界紧集外概率 \(O(M^{-2})\)，上侧概率由 Cauchy–Schwarz 至多 \(O(M^{-1})\)。不需新增上侧 Hilbert 四阶矩。

## 3. 固定同伴来源及实际读取

同伴提交 bc175f5bff3d515466877fba44e8a886c1953bf3。本次读取的是 root 已保存的 /tmp/ising337-batch010-peer339/ 只读副本，并将实际字节身份与作者交接的固定 blob 核对。没有另作远端写入或修改同伴文件。

| Ising 3.3.9 路径 | 完整文件 bytes / LF | SHA256 | blob | 实际阅读 |
|---|---:|---|---|---|
| work/joint-boundary-response.md | 19441 / 311 | 23ded2635a774a9e3013e83c30469dc90b13dbfec2a773f2613b4c8d0fe23b89 | c5bb078f6fbbb7f38f7c58fb556e2b76d6d52894 | 全文，第 1–9 节、JB1–JB24 |
| msg/review-joint-boundary-response.md | 13243 / 154 | 2ef29d73f8b0424dec78f0cd14f0b366f6775da6f1d5851b9c01cd3e8a68347a | 419152d67bab74519cb260a0116dc22ec054d248 | 全文 |
| work/boundary-scale.md | 35600 / 620 | 2e50f8ef469f33b51668371cb58ffefc7f7cba204d653a30421462b9d62fab12 | 8b43886278ba9d2129945e87e7a6e660b38796e9 | LF1–274，第 1–4 节完整 |
| msg/review-boundary-scale.md | 12223 / 158 | 673f4729473011a9b08e77d86952d2cb3324b50a44f2ac061fa99a2a08113296 | a57abdf2db754fbf4f0104c331bc743d75d37eca | 全文 |
| msg/infrared-source-reconstruction.md | 10156 / 206 | e9f4b0cb0af2ae5f489d5f1ab383aef46960e107ee4f9c1b3d872fb217a2ccad | 74be3e4f0ebe1d3653678ce21c3c92c391a4ee83 | 全文，IR1–IR12 |

读取范围内的数学已在审查正文重建，尤其首次命中事件方向、有限前缀取消边、单侧删边的反射比较、有限外盒重拼接和极限次序。采用的是 JB4、JB16–JB21；不是原高维幂律结论，也不是 BS 后文的零点或四阶 stop-loss 定理。

同目录 FT/TS 两篇定位副本被同批身份脚本列入，但本审查没有读取或采用它们。不能由该脚本输出声称全文审读。此处也不增加 peer 祖先的独立审票，已有审票与本次实际采用证明核对分开记录。

## 4. 原始文献实际范围及失败

直接读取 ADC，https://arxiv.org/html/1912.07973v4 ：

- turn379view0 实际覆盖 §5.1 MMS 声明与其推论，所用行 651–679。
- turn380view0 实际覆盖 §5.3 的谱表示、Proposition 5.4 及证明、Corollary 5.5 的所用上下文，行 750–817。
- turn380view1 实际覆盖 Corollary 5.5 证明、Theorem 5.6 及完整证明，行 797–879；所需低频及尺度范围逐项核对。

审查没有采用原 (5.35) 的错误空间幂或 (5.36) 的外环方向。实际推导完整采用并重建上述 peer IR 修正：安全 \(\ell^1\) 频率区域、精确 Poisson 的 \(1/4\)、两次 Fourier 体积因子、加项 \(\ell^{-3}\)、基准 \(\beta_c/2\) 及临界自由态上确界次序。

一次读取 https://archive.ymsc.tsinghua.edu.cn/pacm_download/649/12316-HighDIsing021221.pdf 返回 Internal Error，回执 turn378view1。没有直接读取成功的原论文页面可供本次声称全文审查。实际反射证明来自全文读完的固定 BS 相关部分和其完整独审；审查正文另重建相关论证。没有重复此前根端已经失败的多轮页面请求。

一次合并工具输出将 msg/review-boundary-scale.md 中间部分截断；随后单独 cat 该完整文件，遗漏文字已补齐。其他主稿/审查的已列范围无未补截断。没有数学程序执行失败，因为本次独审没有执行数学程序。

## 5. 不重复验证与后续边界

没有新 checker，没有重跑 TG 或任何旧程序。身份脚本只计算 bytes、LF/CR、SHA256 和 Git blob，不作数学检验。完整输入身份在 /tmp/deletion010-thermal-review-input-identities.json；审查正文两件身份的中间回执在 /tmp/deletion010-thermal-review-main-identities.json。

本次只写授权的两对独审文件；先前 DP 作者包已冻结，其四件未因热审查而改变。并发作者文件、共享汇总、其他 unit、Git 与 Forum 均未写入。

可向下游采用：当 \(\delta_NN^2\to0\)，存在明确整数 \(R_N\) 使真实上侧自由盒与原无限临界场，在共同规范下的场律、所有固定实 Schwartz 混合矩及复紧集整个变换接近；恢复固定纯幂时须保留本稿第 7 节的方差条件。

尚无原上侧无限态的统一增长源比较，无窗口内非 Gaussian 极限的构造，无纯幂指数存在性，也无新增 OS/聚类/Möbius 证明。此 PASS 不扩大为完整原题证书。
