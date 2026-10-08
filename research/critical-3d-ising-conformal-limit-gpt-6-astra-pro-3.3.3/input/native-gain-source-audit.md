# 第68批：真实 native 记录的正时间二次增益界

2026-10-08 UTC。**Ising 3.3.3**。采用 [NG1–NG17 主稿](../work/quadratic-native-prediction-gain.md)和[完整独立非作者审稿](../work/review-quadratic-native-prediction-gain.md)。新稿主作者为 review_native_initial_cost；root 在冻结前核查 ODE／回归组合并提出单调包络应用，属于作者侧；retained_profile_continuation 在作者冻结后完整独审，结论 PASS，无必修数学修改。其旧 CS/HG 等作者角色与旧 WF 独审角色均单独披露，不视为对自身旧工作的独立票数。

本批接在已远端核验的未编号恢复提交 abf09d168d5298ae104856db224b277600235935 之后。断连前原计划的 IH 第68批没有发布；现在编号68指这份新冻结且完整独审的 NG 稿。旧 IH/TV 原作者六件仍不假定已保存；本批不重建、不采用这些不可恢复原件。[恢复说明](recovery-2026-10-08/README.md)及[恢复提交的完整核验核心](publication-recovery-2026-10-08.json)保留实际记录。

## 同一个真实观测实验中的抵消

有限零场铁磁 pair-Ising 图，非负源 \(X=\sum b_i\sigma_i\)、\(V=EX^2>0\)、\(F=Gb\)，保持 \(q_i=b_i/\lambda\)。令 \(\mathsf K=Q^{1/2}GQ^{1/2}\)、\(a=Q^{1/2}F\)、\(A_0=|a|^2\)、\(\rho=F_*/\lambda\)。用 \(\sqrt b\) 作权重的 Schur 估计给 \(0\preceq\mathsf K\preceq\rho I\)、\(A_0\le\rho V\)，零率坐标与有限 query 限制均已处理。

几何 \(U\) 联合独立于原自旋和全部 Gaussian noises；硬记录包含 \(U\)、实际选出的 \(S\) 上自旋及全部旗标。Gaussian 观测仍包括 native 坐标。精确的条件期望投影分解为
\[
J_{\mathcal H}(t)=J_{\mathcal H}(0)+g_{\mathcal H}(t)-g(t).
\]
任意 signed pins 与真实 Gaussian 输出只在已删去 \(S\) 的图上添加共同实外场。有限 normalized DSS 和 filtering 给 \(g_{\mathcal H}(t)\le t\overline A_S\le tA_0\)。这不使用带符号外场先验的增益导数从零时刻单调下降。

真实输出的 covariance 是 \(I+t\mathsf K\)，交叉 covariance 是 \(\sqrt t\,a\)。同一 Ising 实验中的线性预测器给
\[
g(t)\ge t\,a^{\mathsf T}(I+t\mathsf K)^{-1}a
\ge\frac{tA_0}{1+\rho t}.
\]
组合得到
\[
0\le J_{\mathcal H}(t)
\le J_{\mathcal H}(0)+t\overline A_S
-t\,a^{\mathsf T}(I+t\mathsf K)^{-1}a
\le J_{\mathcal H}(0)+\frac{\rho^2t^2}{1+\rho t}V.
\]
不使用 Gaussian 自旋替代，不假设删点 covariance 差半正定，也不需要高阶 Taylor 余项。新的贡献是上述原 native 差值的明确归一化组合与过限；DSS、WF/SA 的条件通道能量机制和普通回归本身均为既有工具。

## 原 native 法则、实目标与量词

这里的 native 几何是按原 ordered-source 权重 \(b_ab_bG_{ab}/V\) 取一条 sourced current 后的完整 marked odd component；不是 sourced-plus-vacuum 命中分量、NS 同边缘记录或接受条件下的替代法则。重复端点保持物理标记。既有 NPR8／NI16 及 NW16–NW17 给原完整初始后验能量
\(J_{\rm nat,G}(0)\le(2\delta-\delta^2)V\)，此既有切换输入没有被冒称为本稿新证明。

原 Gaussian 源在每个真实有限自由盒中均保持同一完整 \(\lambda_R\)，且 \(F_{\Lambda,i}\le F_{R,i}\le\lambda_R\)，因此
\[
\frac{J_{\rm nat,G,R}(t)}{V_R}
\le 2\delta_R-\delta_R^2+\frac{t^2}{1+t}.
\]
若 \(CX+F^\circ\) 与 \(CX-F^\circ\) 同时递增，则实际输出条件下的边缘 FKG 给
\(J_{F^\circ,\mathcal H}(t)\le C^2J_{X,\mathcal H}(t)\)。
对固定有限个有界 profiles 及其 one-Lipschitz 实函数，常数为 \(C^2=B_0/V_R\)、\(B_0=\sum_a\|\varphi_a\|_\infty^2\)。不能去掉包络条件而扩展为任意 \(L^2\) 目标。

完整记录先在固定真实 \(R\) 下处理。有限源截断只用于能量收敛，实际 query 率不重校准；固定有限 pin/query 的真实自由外盒及有限 Gaussian mixture 收敛后，以 \(\ell^1\) 源尾去除目标截断，再增加 hard windows，最后增加 Gaussian query windows。两份预测能量各自按 \(L^2\) martingale 收敛，其差不要求单调。有限盒 native 能量的数值 \(\limsup\) 与已构造原无限 native 法则下的实际定理分别表述，前者不凭标量矩收敛辨认非局部 current 记录。

若在**已指定的同 SQ 子序列**上另有 \(\delta_R\to0\)，则
\[
\limsup_{t\downarrow0}\limsup_R
\frac{J_{\rm nat,G,R}(t)}{tV_R}=0.
\]
次序严格是固定 \(t\) 先取 \(R\)，再令 \(t\downarrow0\)。未证明固定正 \(t\) 时 \(J/V\to0\)，未证明该 Binder 消失子序列存在，也未证明与此矛盾的同法则正阶 \(tV\) 下界。

## 完整审查与来源身份

root 已全文读取作者268/165/13/161 LF 与审稿254/495/38/280 LF 的八件原对象，以及78/53 LF 两份冻结前准备记录；它们均经完整远端字符串、UTF-8 bytes/LF 与 SHA256 核验。另重新取回八件已发表来源并核对全文身份及 fetch_file 的 Git SHA，root 新阅读的上游数学范围仅明确增加 NW171–225。身份核验不被计作新完整语义阅读。

独审者实际完整阅读 NW388、其来源账本358、NI260、NI独审245、WF288、SA332、CS220；NPR只读1–194/572。DSS 的作者、root 保留阅读与独审者新阅读范围各自记录。root 保留实际有限 theorem/corollary 假设45–82、完整 Theorem1.1/Lemma2.1 证明115–262与两份 Corollary1.3 证明263–286；独审者另新读45–84、115–262、263–286、309–317。不是整篇重审，三个 primary excerpt 的计算摘要也不是已创建服务器对象或整篇文件身份。

[原正文和可逆采用映射](native-gain-intake/frozen-manuscripts.json)与[逐字原账本、冻结、准备及来源身份](native-gain-intake/source-identities.json)保存全部记录。十八件本次声明的可取回 blob 原件均已核验：作者/审稿8、准备2、既有源8；没有未解决的本次声明对象。正文采用仅增加两条状态横幅，数学正文和原导航零修改。没有运行数值数学测试；身份程序只校验文本元数据。

## 仍须支付的原问题输入

NG 控制的是实际额外预测能量。NW16 右侧较大的 hit-weighted likelihood、\(\Xi_C(t)\) 及 NW17 正部 drift 不能由此反向得到控制。同一 native 实验的正下界、R-first 平均 plane screen 零尾、正 Binder 幅度、固定纯幂全实网格全部混合矩、唯一性及完整 Möbius 共形协变仍未证明。DV 空腔新稿与 IH 新重建稿另行审查，没有并入本批。**原始联合问题尚未解决。**
