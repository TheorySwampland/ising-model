# 第十批核心响应分支交接

Unit：Ising 3.3.9。作者：cycle_scale。日期：2026-10-09 UTC。

本批完整重读 AGENTS.md、ENTRY.md、input/problem.md、input/README.md，没有读 AGENTS2.md。既有 SR/TP 和其他冻结稿保持不变；没有修改其他 unit、README 或提交。只读来源前沿为 1b13e762a9e22e6ad3301324844fcd07a5fa73c1，本批没有采用新的其他 unit 定理。

## 研究选择与得到的结果

完整稿：work/core-response.md。

按 root 要求，重点转向真实跨边破坏 TP 条件独立后的情况。纯多通道并联未扩张为本批主线。同时把新有限结果放回原尺度，明确其能否贡献独立正响应。

### CR-A / CR-B：任意共享核心的源块提升

任何 core 上已证的全偶源 EF13，可经任意单顶点附着铁磁源块提升到原实际源。允许 source blocks 内部有任意多环、任意多源。每块条件源矩是非负幅度乘根自旋的奇偶幂；对 core 每个源对分别用普通零场 pairing bound 回填真实源对。不同 core pair 分配的实际 pair 不重叠，零幅度不除法处理。

因此只要允许的物理源区域经至多五个 core 根进入，core 本身可以任意大、含任意共享顶点和真实跨边。每个偶奇偶投影至多四点，已审 FT 四源式足够支付所有实际偶源阶数。这里不是把 core 限制成五个顶点，也不是把实际非线性 source law 替成新的线性源。

这给任意正源支撑的真实全场比较：保持 source blocks 和实际源固定，可任意增加 core couplings，并有
\[
0\le p_+(h)-p_-(h)\le\tfrac12h^2(V_+-V_-).
\]
压力完整分母保留，未由压力上界对 h 求导得磁化。

### CR-C：实际单位立方体 cross-edge 的参数证书

采用 Gray-cycle 顺序
\[
000,001,011,010,110,111,101,100
\]
标为 0,...,7。八条环边传输统一为 \(t\in[0,1)\)，真实 cross-edge 为 \(f=\{1,6\}\)，传输 \(s\in[0,1)\)，response edge 为 \(e=\{0,3\}\)。另外两条 cube 边 \(\{2,5\},\{4,7\}\) 删除。e 先置零；它把两条长度 3 与 5 的通道闭合。cross-edge 确实破坏原 TP 的条件独立。

精确高温分母和响应二点分子为
\[
Z=1+s(t^3+t^5)+t^8,\qquad Z_e=t^3+2st^4+t^5.
\]
对任何偶源 A，正文 CR10 用排序源的路径长度 \(\ell(A)\) 给出其全部四项高温分子：
\[
\mathcal Z_A=t^{\ell(A)}+t^{8-\ell(A)}
+s\bigl(t^{\ell(A\triangle f)}+t^{8-\ell(A\triangle f)}\bigr).
\]

全部 13 个非平凡六源摆放（无或恰一个 response 端点）满足精确因式分解
\[
Z^3(\mathrm{RHS}-\mathrm{LHS})
=c_A t^{m_A}(1-t^2)^2
\left[P_0(t)+sP_1(t)+s^2P_2(t)+s^3P_3(t)
+s(1-s^2)D(t)\right],
\]
其中 \(c_A>0\)，所有 P 和 D 都有非负整数系数。正文 CR13 两张表保留全部系数，因而不需要运行脚本才能读取完整证书。这覆盖整个参数矩形，不是有限点“未见反例”。

其余六源是双端点 GKS 已证类，零/二/四源用既有接口，八源也含双端点。因此整个八顶点 core 的全部偶源 EF13 成立。共同消边因子把 response edge 提升到任意有限非负强度。反射 \(i\mapsto1-i\bmod8\) 交换 e 和 f，故两个 chord 均可依次增加，环上的统一 t 固定。

再由 CR-A，可在全部八个根附着任意铁磁源块，保留所有实际偶源和任意实际正场结论。本族含原模型 \(t=\tanh\beta_c\) 及两 chord 强度不超过 \(\beta_c\) 的情况，无需数值估计 \(\beta_c\)。

### CR24--CR28：原尺度的活跃源端口预算

这一部分不假设 EF13，对任意 core 成立。把同一 source block 分解保持固定，块内实际非负源为 \(M_s\)，令
\[
a_s=E_{B_s}(\sigma_s M_s),\qquad
c_s=E_{B_s}M_s^2-a_s^2.
\]
它们在 core 变化下不变，且
\[
V_H=V_\Gamma(a)+\sum_s c_s,\qquad
\Delta V=\sum_s a_s\Delta F_{\Gamma,a}(s).
\]

对固定实际 \(f\ge0\)、全部充分大实数 N、任意有限自由原晶格删边图及任意外层深度，保留
\(0\le w_N(x)\le f(x/N)\)、原无限态方差
\(V_N\asymp_fN^3\chi_{\lceil N\rceil}\)。
已有全空间 source-potential 界给
\(a_s,\Delta F_s\le C_f\chi_{\lceil N\rceil}\)。
于是实际传输源质量
\(A_{\Gamma,N}=\sum_s a_s\)
和活跃根数
\(m_{\Gamma,N}=\#\{s:a_s>0\}\)
满足
\[
0\le\delta_N:=\Delta V/V_N
\le\min\{1,C_fA_{\Gamma,N}/N^3,
             C_fm_{\Gamma,N}\chi_{\lceil N\rceil}/N^3\}.
\]
原源只计一次，所以 \(A_{\Gamma,N}\le\sum_xw_N(x)\le C_fN^3\)。weighted 版本避免远处零源或极弱源根虚增计数。P 是允许源区域的根集合；m 按实际加权传输定义，二者在稿中明确区分。

已审 FT 进一步给整个四阶增量
\[
0\le(D_+-D_-)/V_N^2\le6\delta_N.
\]
这与 multi_terminal 的完整 branch-curvature correction 预算不同：这里直接控制改变 core 造成的**整个**四阶增量，在少活跃端口的情形不要求 core 小或低环复杂度。

固定根数时，\(\delta_N\le C_f\chi_n/N^3\le C_f/N\to0\)，新的 crossed-cube primitive 也不例外。原尺度正 variance 或 fourth-response gain 必须有
\[
A_{\Gamma,N}\gtrsim N^3,\qquad
m_{\Gamma,N}\gtrsim N^3/\chi_n.
\]
这只是必要条件，不是正幅度证明。未变的大 source block 可以继续携带原方差或四阶量，因此没有声称所有带附着块的比较图自身方差都消失。

在新 EF13 合法结构上，还可在原方差规范的真实场窗口中用
\[
0\le\widehat p_+(z)-\widehat p_-(z)
\le z^2\delta_N/2.
\]
因此 \(T_N^2m_{\Gamma,N}\chi_n/N^3\to0\) 的整个窗口比较成立；固定根数时可取任意 \(T_N=o(\sqrt N)\)。没有推广为一般 ordered-graph 全场定理。

## 唯一新计算与失败记录

事先向 root 说明并保留的文件：

- tools/core-response-crosslink.py；
- output/core-response-crosslink.json。

脚本一次建立 512 个 edge subsets 的完整精确奇偶高温多项式，处理 13 个非平凡六源集合，和旧 3500/1600 随机探针不同。符号分子整体因式分解后，最先得到全非负 Bernstein 证书，再增补更简短的 \(P+s(1-s^2)D\) 非负整系数分解；结果保存两种精确证书及全部参数分子。没有用浮点或采样网格。

初版依赖 SymPy，在 import 即停止，未做数学计算；成功版本全部用 Python 标准库整数/Fraction，经 uv run 执行。初步 4+4 通道方案在计算前被排除，因为加入 uv 会形成奇环，不能直接属于原最近邻立方格；实际计算是修正后的 3+5 cubic 几何。

针对 cross 强度中间值寻找反例的尝试在该模型失败：得到的是整个矩形的正证书。没有据此推广到八条环边独立变强度或补齐另两条 cube 边。

## 非作者复核建议

重点独立检查：

1. CR9 对每个 core pair 的实际源分配及零幅度；
2. CR10 四项闭式与脚本独立的 edge-subset 枚举是否一致；
3. CR12 的统一 Z³ 分母及 CR13 两表全部 13 行，可直接用 CR10 作另一种独立代数校验，避免重跑同一程序冒充复核；
4. 十三行加旧接口确实穷尽八顶点 core 的全部偶源；e/f 交换对称只允许两 chord 变化，统一 t 是真实假设；
5. CR19 中条件方差确实固定，CR22 的 source potential 是全空间界；
6. 原实 N、ceil N、原无限态方差、实际 source restriction、任意 free outer graph 和源不重复的量词；
7. CR25 只控制 coupling increment，不误报整个原模型四阶幅度消失。

本分支没有得到原临界正幅度、normalized Lee--Yang 首零界、固定纯幂全标度极限或共形协变。下一关口仍是源传输质量达到原体积阶的、真实共享与跨边 core 的独立正非线性响应。
