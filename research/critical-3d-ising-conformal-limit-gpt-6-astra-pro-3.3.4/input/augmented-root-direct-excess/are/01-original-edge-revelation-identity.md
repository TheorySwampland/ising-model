# 原补边揭示的精确增量恒等式

本轮 sole exploration author：/root/explore_activation。未独审的纸笔证明段；尚非已采用候选，新增票 0，原题 OPEN。直接输入为本人本次完整重读的 WPV 主文 §2–4、§10 及匹配完整审稿。

## 原空间与记号

取 WPV 的原有限 free 图，或其已构造的实际 critical countable 图；共同有限耦合 J>0，p=1−exp(−2J)。固定同一原 w≥0，0<W=Σw<∞，V>0。原 P 保留 generating 与 target 两份 ordered priors、两份完整整数 current 及原 pre-color record。K 是 generating a 的完整 raw positive-union component，x0=W_K。

原 kernel 先给完整 raw components 独立公平颜色 q，再以独立 p coins 在等色边增广，最后按原规则给 augmented components 物理符号。以下只是不依赖最后符号的函数；完整物理核未更换。给每条原边添独立 Uniform(0,1) 变量 U_e，实现原补边 coin。

取任意固定原边枚举 e1,e2,…；这只是证明中的补边揭示次序，不是原 NS query、停止或观察者的新信息。令 H0=supp(n1+n2)，Hi=H0∪{ej:j≤i，q 在 ej 两端相同且 U_ej≤p}。记 Ci 为 Hi 中 a 的 component，Ai=W_Ci。原增强根质量为 AΩ。

## 逐步精确式

令 Fi−1 包含完整原 pre-color 数据、全部 raw q、此前 U_ej（j<i）。如果 ei 恰有一个端点在 Ci−1，令 Di 为 Hi−1 中另一端点的完整 component；否则下面的 Qi 定为零。设
\[
 Q_i=1_{\{e_i\text{ 的两端等色且恰一端在 }C_{i-1}\}}
       (2A_{i-1}W_{D_i}+W_{D_i}^2).
 \tag{ER1}
\]
所有质量均来自同一个 Hi−1 partition；Qi 在 Fi−1 下可测。边已在 raw support、两端已连通、两端均在根外或异色时，贡献为零。根外 component 的重量不是 raw root 的另一个副本。

直接按是否发生这次融合，
\[
 A_i^2-A_{i-1}^2=1_{\{U_{e_i}\le p\}}Q_i,\qquad
 E[A_i^2-A_{i-1}^2\mid F_{i-1}]=pQ_i .
 \tag{ER2}
\]
这里 U_ei 对 Fi−1 的独立性来自原物理补边核；没有宣称 raw q 在给定最终 Ω 后仍独立。

有限 n 求和后，A0=x0。任意最终连接路径只用有限多原边，故 An↑AΩ；0≤An≤W。非负 Tonelli 与有界收敛给出
\[
 \boxed{\quad
 A_{\rm gap}
 =\frac1V E_{\overline P}[A_\Omega^2-W_K^2]
 =\frac pV\sum_{i\ge1}E_{\overline P}Q_i .
 \quad} \tag{ER3}
\]
有限图的和当然有限。Countable 情形不需要从局部 current 收敛重新推出连接，也不需要另假设未加权簇大小或补边步数可积；原完整 law 已由 WPV 输入构造，W<∞ 足以通过上式的质量极限。各项依赖枚举，总和不依赖枚举。

## 已定位与未支付

ER3 是同一原空间上非负的预测补边费用表达。它既不含 δ、υ，也不使用目标四点重加权；target prior 在原 P 中保留。它明确显示缺项包含根外 Di 的质量及与已增强根的乘积，原 E W_K² 上界没有给这些项的上界。

ER3 本身没有支付这个原 P 费用的尺度衰减。把 ΣE Qi=o(V) 另行当作假设只是在这个精确界面提出输入，不是已解方差结论。下一段将检查能否用纯 raw partition 的显式路径级数上界这些未知增强量，避免仅将 A_gap 改名。

原 pre-color 非负密度 j 若乘入，条件式仍保留 j：E[j(AΩ²−W_K²)]=pΣE[jQi]。没有把 j 设为有界、独立或消去；该加权量不能直接替换 WPV 未选 base 方差恒等式。
