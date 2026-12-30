# FC-author-v1：四环原电流组件比较的完整独立非作者审查

Unit：Ising 3.3.5。审查者：`/root/review_source_defect`。审查日期：2026-10-12 UTC。

**判定：PASS，一张新的 FC 完整独立非作者数学审票；没有必须修改冻结稿的项目。** 本票覆盖实际冻结正文 FC1–FC57、全部未编号证明、完整事件枚举、来源和适用域。它不增加 TG、RP、DC、AC 或其祖先的数学票，也不把旧 checkpoint 的部分证明追认为此前已完成的四环定理。

作者为 `/root/review_sixth_curvature`。Root 的路线建议和 FC49 失败锥分解属于已披露的作者侧贡献。本人未参与 FC 的提议、构造、推导或写作；此前完整审过 TG，不因此自动获得 FC 的结论。本次重新建立了四环新增证明，包括所有不同端点、重复端点和零边情形。作者及 root 对本审查的全文接收应另存，不改变票数。

## 1. 冻结对象与亲读范围

本票精确绑定以下对象；文件名均位于 `/workspace/scratch/d781838df207/original_average_extension_research/`。

| 对象 | bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| [four-cycle-current-domination.md](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/four-cycle-current-domination.md) | 36237 / 604 | `f9f819279f162b36b3e9a3c3f66ba55249cd135a7d47b7d801c93be08b6bb1cf` | `738ebd9e701914d40cd3644722b098d3dcb59938` |
| [four-cycle-current-domination-source.json](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/four-cycle-current-domination-source.json) | 20160 / 337 | `1a0da15d1a71f80e62eab0860a4ccd544228bbd34db19ef37fea16bdfe22ee4b` | `1ee4a0bbf7891e6cac6f4db0079606f04bec77a6` |
| [four-cycle-current-domination-author-freeze.json](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/four-cycle-current-domination-author-freeze.json) | 5351 / 87 | `72a321ce11a2b17668c78888f70957a3c7e794ddfa418443092ccc3b090382b4` | `5bae06e4a1163b446be601372173eee8068ea074` |

本轮完整读取正文 1–220、221–445、446–604 LF，之后以同样完整范围再次读回用于正式记录；完整读取并解析来源 337 LF、freeze 87 LF。原始 365 LF checkpoint 全文读取，只用于确认历史状态和本次新增范围，不作为已审定理。根 `AGENTS.md` 在本 FC 审查中全文读取 31 LF；没有读取 `AGENTS2`。原 `input/problem.md` 全部 20 LF 再读，核对原目标的精确量词。

前一轮由本人完成的 TG 独审已亲读 TG 正文 528 LF、source 226 LF、freeze 112 LF、全部相关诊断原文及必要依赖；本人写出的完整 TG review 369 LF 也已实际全文读回。随后完整读取 TG 作者接收 56 LF。当前 FC 又定向读取 TG review 233–369 LF，涵盖 §14 的完整 AC 证明域澄清及后续边界。其余已读依赖在本轮明确复用，不能把来源作者的读取记录冒充本人本轮新读范围。

| 继承对象 | 精确身份及本人实际阅读 | FC 采用范围 |
|---|---|---|
| TG 正文 | 30956 B / 528 LF；SHA `7cf9f21f99c166ccc5096eda6752857f90e7c076c0483ca816e8fb0877b5484f`；前一轮本人全文独审 | 原有限 current 接口、单个 root-escape、TG19–31 对任意两个已满足完整性质的图的单顶点闭合 |
| TG 完整 review | 36107 B / 369 LF；SHA `e09c213ced1c0ae3e2fa00fdca6b993338941085a11b25767b502add3032ad04`；本人先前全文审查及回读，本轮上述定向再读 | 一个已有 TG PASS；特别 §13 初始费用、§14 AC 完整证明域 |
| TG 作者接收 | 8118 B / 56 LF；SHA `6afd89fee24ab4db8ba3e2b87a24a0140501b3c847f5ead8bc273d68e6b3e051`；前序接收核对全文亲读 | 单独作者接收的存在和采用边界；零独立票 |
| RP | 实际本地 15924 B / 267 LF，SHA `1db743cfe0728db9cf90b8f0cd2cf3f209285f8293bb4f354144a8b7dfab4522`；前一 TG 审查全文读 | 原 endpoint/current covariance 接口、原全源和全有序初始张量；NL/NW 祖先显式继承 |
| GL | 实际本地 21138 B / 331 LF，SHA `2d4fcb63a4e3d35714ab5a4a66abdc50dfd18317ccd1db7c1e9fc039eb3aaa70`；更早完整读，TG 时定向重读 1–105 LF | 原 current Gram/实际密度记号；不额外借用 forest theorem 证明四环 |
| DC | 实际本地 9802 B / 154 LF，SHA `ba60668197bb01a5d7296dec1db29d944b7eb3fabd23807cbdb331e4670fd129`；前一 TG 审查全文读 | 原 adaptation 下的初始数值费用；HM/GM/CJN 上游继承 |
| AC-v2 | 21578 B / 431 LF，SHA `4d0f85b02f5d723ef4ae915b8c8581fd2061c619daf3420f0f2aa3f46d450030`；前一 TG 审查全文读并逐步核 AC7–19 | 两个固定 mark 收缩，使用 TG review §14 已明确的证明级范围 |
| MC | 18005 B / 408 LF，SHA `56e7af73395f242df954f30fa9e7b7b1423c5c630826563c02b429c9e0eab0a8`；此前完整独审 | 原实际第三逆幂及未付边界；不采用一般 MC9 或导数号 |

原 DSS 来源是 Ding–Song–Sun 的 [A New Correlation Inequality for Ising models with external fields](https://arxiv.org/html/2107.09243v3)。本人在 TG 审查中通过官方页面亲读模型、Theorem 1.1 与 Corollary 1.3 的相关段落（本人当时工具 ref `turn53view0`，返回显示 0–161，相关 48–81）；本 FC 没有新增网页访问或声称新审整篇论文证明。这里继承任意有限实场 covariance 上界，以及 TG 已独立积分过的非负方向磁化增量定理。它们没有直接声称任意图的原组件随机支配。

## 2. FC1–FC4：原电流、完整组件与次概率

FC1 的 \(2^{-|A|}\) 归一化、诱导外域和空域值均一致。Finite \(J\ge0\)、有限实场保证所有 partition 严格正。零耦合电流只有零占据权；没有把零边赋予新的连接。

FC2 第一 current 的 source 为 \(\{x\}\triangle\{k\}\)，第二为 vacuum；重复根时 source 为空但 root mark 保留。\(W_{xk}(C)\) 对完整 union 根组件求和，外域的两个无源 current 给出 **\(Z_{V\setminus C}(0)^2\)**。此平方不是可省略的 convention。所有 component 都包含两端点，包括 \(x=k\) 的 marked root。

FC3 是 RP/NL 的明确继承接口：raw 总质量为原零场 \(G_{xk}\)，任意实场倾斜后为原 covariance。有限 raw 权非负，所以 \(G_{xk}=0\) 时逐 atom 为零，FC4 自动成立，不定义 \(Q_{xk}\)。\(G_{xk}>0\) 时仅除固定零场 \(G_{xk}\)，没有再除场依赖的倾斜总质量。全部支撑事件由 DSS covariance upper 支付。

有限偏序集上的非负递增函数可分解为非负常数及非负层差乘上水平集 upsets；因此穷尽 upsets 足够证明全部非负递增 mark。完整组件 \(F\) 的 \(R_F^2=\zeta_V^{-2}\le1\)，因为零场全局 spin flip 给零均值，Jensen 给 \(\zeta_V(h)\ge1\)，不要求各场同号。以上不借助任意图完整 stochastic domination。

## 3. FC5–FC10：逐项重建全部原四环权

\(a,b,c,d\in[0,1)\)、\(P=abcd\)、\(D=1+P\) 的范围正确。四环零场高温图只有空图和整环，故 \(Z_V(0)=\prod_e\cosh J_e\,D\)。两端点有两个简单路径，得到 FC6；若其路径乘积为 \(u,v\)，则
\[
 \frac{u+v}{1+uv}-u=\frac{v(1-u^2)}{1+uv}\ge0,
\]
交换 \(u,v\) 得另一路径下界。没有以严格正耦合作前提。

重复根可能的完整 vertex components 正是 \(O,A,B,C,H,E,F\) 七项；不连通的 \(\{0,2\}\) 不在支撑。真空 current 的 edge parity 在环上只能全偶或全奇。两个全偶 current 的每边总权为 \(\cosh^2J\)，union 不占边的相对权为 \(\cosh^{-2}J\)，所以占据率为 \(\tanh^2J\)，边间独立。两个混合 parity sector 和 odd/odd sector 强制四条边全出现，相对权分别 \(P,P,P^2\)。

因此 FC9 是原 double-current 的确切零场混合，分母 \(D^2=1+2P+P^2\)。独立平方 bond 的 full root component 恰为至少三边存在，质量为四个 triple products 之和减 \(3P^2\)。再加完整奇 sector 得 FC8 的 full 系数“四个 triple products \(+2P-2P^2\)”。六个 proper atoms 由相应边开启、边界关闭直接给出 FC8。归一化及所有正环 sector 均保留；此恒等式不识别 field tilt 为 percolation tilt。

不同端点 proper component 为树。第一 current 沿唯一 endpoint path 奇，其余偶；第二 current 全偶。路径边权 \(\sinh J\cosh J\)，非路径但须连接的边权 \(\sinh^2J\)，关闭边权 1；与外域平方相乘、除全图 \(Z(0)^2\)，分别得到 FC10 的三个 \(v\) 和两个 \(z\) proper 系数。Full remainder 由原 covariance 总质量减 proper 权，仍有原 current 非负解释。

独立展开 opposite remainder：
\[
 D^2z_F
 =(ab+cd)D-ab(1-c^2)(1-d^2)-cd(1-a^2)(1-b^2)
 =ab(c^2+d^2)+cd(a^2+b^2).
\]
交叉项 \(abP,cdP\) 与相应四次项精确抵消。Adjacent full remainder 无需用数值判正；它已是未列出的原 full component 电流权。FC5–FC10 全部通过。

## 4. FC11–FC20：两标记场的精确最小化

给定其余实场，四个严格正的 endpoint spin 权可唯一写成正系数乘 \(e^{Kst+\lambda_xs+\lambda_kt}\)。FC11 的 \(1/4\) 与原 normalized partition 一致。Effective fields 为零时两均值为零；凸的 log partition 在此取全局最小，值 \(\alpha\cosh K\)。\(K\) 的符号无需限制。每个 component 外域不含两个 endpoints，因此同一事件的所有 numerator 都与这两个场无关；以最小 denominator 证明上界有效。没有更改实际观测率或实际记录。

对相邻端点，将四权的平方根配对，得到 FC14 的 \(1/2\) 因子。令正文 \(U,V,W,T\) 如定义，则
\[
 \frac{M_{st}}{\sqrt{K_*}}=U+btV+dsW+bdstT,\qquad UT-VW=c.
\]
所以两个 paired products 为共同项
\(U^2-b^2V^2-d^2W^2+b^2d^2T^2\)
加减 \(2bcd\)。此外独立核得
\[
 U^2-V^2=1+(1-c^2)Y,\quad
 U^2-W^2=1+(1-c^2)X,\quad
 U^2-T^2=(1-c^2)(1+X+Y).
\]
代入共同项得到 \(1+L^2+\delta\)，从而 FC13–FC16 的各个常数、平方根、\(D^2\) 分母正确。

用 \(\xi=1+L^2+z\) 展开
\[
 \mathcal F_{a,L}(z)=
 \frac{(1+a^2)\xi+4aL+(1-a^2)\sqrt{\xi^2-4L^2}}{2D^2}.
\]
其导数即 FC17；\(\xi/\sqrt{\xi^2-4L^2}\ge1\)，故导数至少 \(D^{-2}\)。因 \(L<1\)，在 \(z=0\) 也没有零分母。积分给 \(\mathcal F\ge1+z/D^2\)，且 \(\mathcal F(0)=1\)。

由两个平方差式和 \(V^2,W^2\ge0\)，得 \(U^2-1\ge(1-c^2)\max(X,Y)\)。代入 \(\delta\) 后收集 \(X\) 或 \(Y\) 的系数，分别为 \((1-b^2)(1-c^2)\)、\((1-d^2)(1-c^2)\) 的下界，FC18 全部正确。这些 identities 对所有混合符号实场成立。

相对端点 0,2 给定后，1 与 3 条件独立。恒等式
\(\cosh(h+A+B)\cosh(h-A-B)=\cosh^2(A+B)+\sinh^2h\)
连同 \(B\mapsto-B\) 精确给 FC19 的两组 \((1\pm u_i)^2+\eta_i\) 因子和分母 \(4(1+u_1u_3)^2\)。每个 \(\eta_i\) 的增加都使正平方根和增加。固定另一 \(\eta=0\)，分别化为 \(\mathcal F_{u_3,u_1}(\eta_1)\) 与 \(\mathcal F_{u_1,u_3}(\eta_3)\)，用 FC17 得 FC20 两个分别下界。没有把它们相加形成未经证明的和下界。

## 5. FC21–FC26：所有不同端点递增事件

Adjacent 支撑是 diamond \(A<C,H<F\)，五个非空 upsets 正好是 full、两个单 branch、branch union、全部支撑。Full 与总支撑已在 §2 支付。其余逐项如下。

独立展开
\[
 D^2e_C=(ab+cd)(b+acd)=a(b^2+c^2d^2)+(1+a^2)bcd,
\]
\[
 D^2e_H=(ad+bc)(d+abc)=a(d^2+b^2c^2)+(1+a^2)bcd.
\]
因此 FC21 的相关乘积身份和 \(e_C\ge ab^2,e_H\ge ad^2\) 正确。组件 \(C\) 的外域为 \(\{3\}\)，组件 \(H\) 的外域为 \(\{2\}\)，故各自 numerator 增量确为 \(v_CY,v_HX\)。FC17–FC18 的相应项精确支付 FC22，没有交换 \(X,Y\)。

Branch union 的 \(e_*=G_{01}-v_A\) 化为 FC23。固定 \(a,b,d\) 对 \(L\) 求导，所得两项均非负，第一项因 \(a<1\) 严格正，因此 \(e_*\ge a(b^2+d^2-b^2d^2)=ak\)。\(k=0\) 等价于 \(b=d=0\)，该事件原 raw 质量为零，单独处理，不使用 \(1/k\)。

当 \(k>0\)，在 \(X\ge Y\) 区域，令暂时 \(r=b^2,s=d^2\)，正文下界乘 \(k=r+s-rs\) 减目标留下
\(r(1-r)(1-s)[X-(1-s)Y]\ge0\)；\(Y\ge X\) 是完整交换。故 FC24 成立，配合 \(e_*\ge ak\) 和 \(\mathcal F-1\ge\delta/D^2\)，得到 FC25 的两个增量总和。没有除以可能为零的 \(a,e_*,v_C,v_H\)。

Opposite 支撑为 \(C,E<F\)，只有四个非空 upsets。两个中间事件的总权独立因式分解为 FC26 的 \(G_{01}G_{12}\)、\(G_{03}G_{23}\)，下界分别 \(ab,cd\)。其 numerator 增量是 \(ab\eta_3/D^2,cd\eta_1/D^2\)，由 FC20 正好覆盖。端点交换保持同一完整 component，循环重标覆盖每个有序不同端点对。

## 6. FC27–FC32：重复根正组合与完整中心质量

对于包含邻点 1 的所有 proper states，FC8/FC10 逐项给 \(p_T=av_T\)。补集 \(O+B+E\) 的系数乘 \(D^2\) 为 \((1-a^2)(1-b^2c^2d^2)\)，因此邻点事件总质量是 \(G_{01}^2\)。减 \(aG_{01}\)，得
\[
 p_F-av_F=G_{01}(G_{01}-a)
 =D^{-2}bcd(1-a^2)(a+bcd)\ge0.
\]
所以 FC27 真正使用非负 source-upset 倍数加非负 full atom，而非将两条已付不等式相减。反射覆盖邻点 3。

FC28 的 opposite repeated event 总质量来自补集系数 \((1-u_1^2)(1-u_3^2)\)。若 \(u_1\ge u_3\)，正文 FC29 的第一项是全 source-02 支撑，第二项是 source-02 的 \(\{C,F\}\) 事件，系数均非负；其 full remainder
\[
 G_{02}(G_{02}-u_1)+(u_1-u_3)z_E
\]
亦非负。正确匹配 \(p_C=u_1z_C,p_E=u_3z_E,p_F\)。反向大小次序用反射；两条路径乘积均零时不形成任何比值。

全部 repeated 支撑由原根方差至多 1 支付。除 singleton 的 root-escape 采用已审 TG 的单个事件定理。其
\(\Delta(u)=\log Z_{123}(u+b_0)+\log Z_{123}(u-b_0)-2\log Z_{123}(u)\)
确由非负耦合方向 \(b_0\) 的原 DSS 完整磁化增量积分得到 \(\Delta(u)\le\Delta(0)\)。原 escaping mass 是
\(\operatorname{sech}^2(h_0+\lambda(u))[1-e^{-\Delta(u)}]\)。
本稿没有仅从 scalar covariance upper 推出所有 marked 事件。

对最后三个事件，root 求和给
\(Z_V(h_0,u)=\tfrac12[e^{h_0}Z_{123}(u+b_0)+e^{-h_0}Z_{123}(u-b_0)]\)。
最小值平方正是 FC30；中心 \(h_0=-\lambda(u)\) 的 root 均值为零。将原 repeated FC3 乘以正 denominator，得到
\[
 Z_{\min,0}^2/Z_V(0)^2=\sum_Tp_T\zeta_{V\setminus T}(u)^2.
\]
这验证 FC31，包括完整 full-current sector 和所有七个 atoms。质量 1 只属于此辅助中心的 repeated-root 倾斜总质量；没有把任意实际场或不同端点通道的质量设为 1。

设事件及补集的 numerator 增量分别为 \(A_{\mathcal E},B_{\mathcal E}\)，则中心的原总 denominator 是 \(1+A_{\mathcal E}+B_{\mathcal E}\)。其事件比较等价于
\((p_{\mathcal E}+A_{\mathcal E})/(1+A_{\mathcal E}+B_{\mathcal E})\le p_{\mathcal E}\)，即 FC32 的
\(p_{\mathcal E}B_{\mathcal E}\ge(1-p_{\mathcal E})A_{\mathcal E}\)。
不除以 \(p_{\mathcal E}\) 或 \(1-p_{\mathcal E}\)，故零或满质量边界保留。任意其他原 root field 增加 denominator 且不改变 numerator，中心结论因此传回全部物理实场。

## 7. FC33–FC37：保留符号的 path 下界和原质量

本节参数 \(x=a^2,y=d^2,r=b^2,s=c^2\) 与前述 path products 有明确区分。\(1-r,1-s>0\) 来自有限耦合；\(Y_1,Y_2,Y_3\) 全非负，但原场的混合符号未被删除。

Edge 平方差式直接给 \(V_{12}\ge\max(Y_1,Y_2/(1-s))\) 与 \(V_{23}\ge\max(Y_3,Y_2/(1-r))\)。三点 path 的 normalized partition 可写为 \(C_1\zeta_{23}+bS_1W_{23}\)，且 \(\zeta_{23}^2-W_{23}^2=1+Y_3>0\)。因为 \(\zeta_{23}>0\)，其 over-\(h_1\) 最小值是 \(\sqrt{\zeta_{23}^2-rW_{23}^2}\)。平方减 1 得
\[
 U\ge(1-r)V_{23}+rY_3.
\]
反射给另一个下界；再配合两 edge 下界，依次得 \(U\ge Y_1,Y_2,Y_3\)。这些是对任意 signed fields 的解析最小化，不是用绝对值场替换原场。

从 FC8 重算 \(L_0,L_A,L_B\) 及 \(L\)，得
\(1-L=xy+xr(1-y)+ys(1-x)=t_1+t_2+t_3=T\)。
Top event 的真质量乘 \(S\) 是 **\(S-L=T+2P+P^2\)**。其 proper \(E,H,C\) 的外域分别为 1,2,3，因此增量乘 \(S\) 正是 \(t_1Y_1+t_2Y_2+t_3Y_3\)；补集 \(O,A,B\) 的外域分别是 123,23,12，给 \(L_0U+L_AV_{23}+L_BV_{12}\)。FC36–FC37 每个项与原 component 匹配，中间坐标没有消失。

## 8. FC38–FC43：三变量最大值引理的完整独立复核

这是新 top-event 的关键。我没有以有限场抽查或作者的“直接展开”代替证明，而是重新检查整个非负域及每条无界方向。

先用反射交换 \((x,r,Y_1)\) 与 \((y,s,Y_3)\)，可令 \(r\ge s\)。取 \(A_*=(1-r)^{-1}\ge B_*=(1-s)^{-1}\ge1\)。当 \(Y_2>0\)，齐次缩放成 1，得到 FC39 的 \(f(u,v)\)、margin \(m=Tf-L(t_1u+t_2+t_3v)\)。

**两次坐标提升的方向正确。** 若 \(u<\min(B_*,\max(1,v))\)，把 \(u\) 升至该值，两个含 \(u\) 的 max 保持原值，故 \(f\) 不变，减去的 \(Lt_1u\) 只会增大，\(m\) 不会增大。对 \(v\) 作同样操作。第二次提升保留第一次约束：\(u\ge B_*\) 时自动；否则第一次约束已给 \(u\ge\max(1,v_{\rm old})\)，第二次最多升至 \(u\)。

所以原点的 margin 至少为提升后点的 margin，足以在两个约束相交处证明非负。该区域恰为三部分：对角线 \(u=v\ge1\)、上楔 \(v\ge u\ge B_*\)、下楔 \(u\ge v\ge A_*\)。约束迫使 \(u,v\ge1\)；严格 \(u<v\) 迫使 \(u\ge B_*\)，严格 \(v<u\) 迫使 \(v\ge A_*\)，反向包含也直接成立。没有漏掉 \(u\) 或 \(v\) 小于 1 的方向。

| 提升后区域 | 仿射分片的有限端点 | recession directions |
|---|---|---|
| 对角线 | \((1,1),(B_*,B_*),(A_*,A_*)\) | \((1,1)\) |
| 上楔且 \(v\le A_*\) | \((B_*,B_*),(B_*,A_*),(A_*,A_*)\) | 无 |
| 上楔且 \(v\ge A_*\) | \((B_*,A_*),(A_*,A_*)\) | \((0,1),(1,1)\) |
| 下楔 | \((A_*,A_*)\) | \((1,0),(1,1)\) |

每片各 max 的分支固定，margin 仿射。这确实只需四个不同顶点、三种不同无界方向。

三条 recession slopes 的独立化简为
\[
\begin{aligned}
 T(L_0+L_B)-Lt_1&=(1-x)(T-ys)
 =x(1-x)[r+y(1-r-s)],\\
 T(L_0+L_A)-Lt_3&=(1-y)(T-xr)
 =y(1-y)[s+x(1-r-s)],\\
 TL-L(t_1+t_3)&=Lt_2.
\end{aligned}
\]
两个 bracket 在区间端点分别为 \((r,1-s)\) 和 \((s,1-r)\)，均非负。FC40 不要求 \(1-r-s\ge0\)。

三个较易顶点重算如下。\(f(1,1)=1-t_2\)，因此 \(m(1,1)=T(t_1+t_3)\)。又
\((1-s)f(B_*,B_*)=L+x(1-y)(r-s)\)，故
\((1-s)m(B_*,B_*)=Tx(1-y)(r-s)+Lst_2\)。
最后 \(f(A_*,A_*)=LA_*\)，得 \((1-r)m(A_*,A_*)=Lrt_2\)。FC41 三式均正确。

对最难顶点 \((B_*,A_*)\)，沿 \(v=A_*\) 的 \(u\) 方向，margin 系数为
\(TL_B-Lt_1=y(1-x)(T-s)\)。从 \((A_*,A_*)\) 减去长度
\((r-s)/[(1-r)(1-s)]\)，得
\[
 (1-r)(1-s)m(B_*,A_*)
 =Lrt_2(1-s)+(r-s)y(1-x)(s-T)=y\mathcal E.
\]
令 \(H_0=r+y(1-r-s)\)、\(T=ys+xH_0\)。独立核得 \(\mathcal E\) 作为 \(x\) 的二次多项式，其二次系数 \(-H_0s(1-r)\)，两端值分别
\(s(r-s)(1-y)\) 与 \(r(1-s)(1-r)(1-y)\)。据此精确重建
\[
 \mathcal E=(1-x)s(r-s)(1-y)
 +xr(1-s)(1-r)(1-y)
 +x(1-x)H_0s(1-r)\ge0.
\]
端值与二次系数确定整个二次式，所以这里的因式分解不是数值拟合。FC42 的最后一个有限顶点通过。

\(r=s\)、\(s=0\)、\(A_*=B_*=1\) 只使部分片或端点重合；\(x=0,y=0,T=0,t_i=0\) 均未被除去。固定有限参数后，max 表达式连续，取 \(Y_2\downarrow0\) 覆盖其边界。上述分析证明 FC38 对全部允许参数、全部非负 \(Y\) 成立。

实际 FC43 的左系数是 \(S-L\ge T\)，且补集增量非负。先以 \(T\) 作充分下界，再用 FC34–FC35 以及 FC38，即得真实原 current 的 top-event 比较。没有将原 \(S\) 改为 1，也没有从 \(\Pi_0\) 中删去正环 sector。

## 9. FC44–FC48：最后 hit event 的三段引理及反射

事件 \(\{A,C,H,E,F\}\) 的补集为 \(O,B\)，由原权得到
\(L'=(1-x)(1-ys)\)、\(E'=S-L'\)、\(e=1-L'=x+ys(1-x)\le E'\)。FC45 是 FC32 乘 \(S^2\) 后的精确式。

其右侧括号中的 \(L_AV_{23}+t_3Y_3\) 等于
\(x(1-y)[(1-r)V_{23}+rY_3]\le x(1-y)U\)。
以此放大右边、以 \(e\) 缩小左边，只会得到更强的充分条件。除严格正的 \(1-x\) 后，该充分 margin 为
\[
 e[(1-y)U+y(1-s)V_{12}]
 -(1-ys)[x(1-y)U+ys(1-x)Y_1+xyY_2].
\]
利用 \(e-x(1-ys)=ys\)，它精确等于 \(y\) 乘 FC46。没有除以 \(y\)；当 \(y=0\) 该充分 margin 为零，原比较仍成立。有限耦合保证可除 \(1-x>0\)，不含无限耦合端点。

FC46 中 \(U,V_{12}\) 的系数非负，代入下界得到 FC47。对 \(Y_2>0\) 缩放，\(u=Y_1/Y_2\)、\(B_*=(1-s)^{-1}\)。在 \([0,1]\) 左侧常数、右侧非减，所以 minimum 在 1；\([1,B_*]\) 仿射，只需两端；\([B_*,\infty)\) 仿射，只需起点和斜率。

独立代入 \(e=x+ys(1-x)\) 得
\[
 n(1)=sx+ys^2(1-x),\quad
 (1-s)n(B_*)=sx(1-ys),\quad
 n'(u)=x(1-ys)\quad(u>B_*).
\]
也可在末段直接化为 \(n(u)=x(1-ys)(u-1)\)。三量非负，FC48 正确。\(s=0\) 时中段折叠，\(Y_2=0\) 由连续性处理，所有零边或零系数均有效。反射 \(1\leftrightarrow3\) 交换 A/B、C/E，H 固定，支付剩余 \(\{B,C,H,E,F\}\)。

## 10. 全部十四个 repeated upsets 和 FC49 的精确失败范围

严格 inclusion order 是 \(O\) 最小、\(F\) 最大；\(C,H,E\) 两两不可比且均包含于 \(F\)；A 的上方有 C,H，B 的上方有 H,E。每个非空 upset 含 F。不含 A/B 时任选 C/H/E，共 8；只含 A 或只含 B 各有 2；两者都含有 1；含 O 的全部支撑另有 1。因此 \(8+2+2+1+1=14\)。这就是正文表格和证明所用的顺序。

| 全部 repeated 非空 upsets | 完整支付依据 |
|---|---|
| \(\{F\}\) | 原 full atom/Jensen |
| \(\{C,F\}\) | FC27 × adjacent 单 branch |
| \(\{H,F\}\) | FC27 × adjacent 另一 branch |
| \(\{E,F\}\) | 反射 FC27 |
| \(\{C,H,F\}\) | FC27 × adjacent branch union |
| \(\{H,E,F\}\) | 反射 FC27 |
| \(\{C,E,F\}\) | FC28–FC29 正组合 |
| \(\{C,H,E,F\}\) | FC31–FC43 全中心质量及三变量引理 |
| \(\{A,C,H,F\}\) | FC27 × 全 adjacent source 支撑 |
| \(\{A,C,H,E,F\}\) | FC44–FC48 |
| \(\{B,H,E,F\}\) | 反射 FC27 × 全 source 支撑 |
| \(\{B,C,H,E,F\}\) | 反射 FC44–FC48 |
| \(\{A,B,C,H,E,F\}\) | TG 单个 root-escape |
| \(\{O,A,B,C,H,E,F\}\) | 原根方差 \(\le1\) |

零边使某些 atoms 为零时不增加待证事件：实际支撑上的 upset 可取其在完整七点偏序中的向上闭包，增加的都是零权 atoms。空事件平凡，根循环重标覆盖全部 repeated endpoints。连同五个 adjacent、四个 opposite upsets，FC4 的所有 endpoint 情形已穷尽。

FC49 是独立核对的失败路线记录，未被当成成功证明的前提。以 \(u_1=ab,u_3=cd\)、\(u_1+u_3>0\)，三个 source-event 倍数确实逐项匹配 C,H,E 的 proper coefficients。剩余 full 系数乘 \(D^2(u_1+u_3)\) 可重排为
\[
 P\{u_1(1-a^2-d^2-u_3^2)+u_3(1-a^2-d^2-u_1^2)\}
 =P(u_1+u_3)(1-a^2-d^2-P).
\]
除正和得正文表达式。令四边均 \(3/4\)，\(P=81/256\)，bracket 为 \(-113/256\)，\(D^2=113569/65536\)，故残量恰 \(-9153/113569\)。四边趋 1 的代数极限为 \(-1/2\)。该极限用于诊断方法，正文定理仍只涉及有限耦合。它只否定这一个非负组合表示，FC43 已另行证明目标事件。没有浮点或计算机认证被用于此判断。

## 11. 单顶点闭合及 FC50：原 source 与观察集合

TG19–31 的命题确实是任意两个已满足完整 \(\mathsf D\) 的有限图的一顶点拼接闭合，不限于其原先展示的边、三角基块。故本次独立证明 \(\mathsf D(C_4)\) 后，有限 block tree 归纳合法，扩展至非平凡 blocks 为边、三角或 chordless 四环的图，含 isolated vertices、disjoint unions、零边、任意有限图数和度数。

继承的拼接保持原奇偶 current 因子和全部源放置。同侧端点的另一支只在辅助中心的 repeated-root vacuum 通道质量为 1；当根组件不含拼接点与含拼接点时，两个外域因子的消去分别按原 TG 公式处理。跨侧端点有两个局部 source-pair 次概率以及原全局 \(\operatorname{sech}^2\)；不能删该因子或将局部中心质量冒充任意全局通道质量。FC 正文完整保留这些限制，未改原物理场。

FC50 的混合系数为原零场 \(w_xG_{xk}/F_k\)，\(w\ge0\)、\(F_k>0\) 时和为 1；和只对 \(G_{xk}>0\) 写，零 raw channel 不要求定义 \(Q_{xk}\)。重复源 \(x=k\)、原全部非零源和所有非负观察率均保留。没有用 \(qF\le w\) 才能混合；本有限组件比较对任意有限非负 \(q\) 有效。\(F_k=0\) 的根不形成比值，原零通道独立处理。

正 diagonal 的四顶点块不能被称为 \(C_4\) 后套用定理；length \(\ge5\) 的环和一般更大二连通块没有在本稿证明。三维 box 的 plaquettes 分享边，不能按只共享 articulation vertex 的 TG 闭合拼出。本图类限制是数学假设，原源或率选择并不能消除它。

## 12. FC51–FC53：固定 deletion 矩阵和原 current Gram

\(B_C=\sqrt q(G-G^{V\setminus C})\sqrt q\) 中外域相关作零延拓；零场 ferromagnetic domain comparison 给每个条目非负且随 C 增加。该 entrywise 顺序不等于 \(B_C\succeq0\)。对每个条目使用原组件比较，得到 \(0\le U_k(h)\le U_k(0)\) entrywise。

FC51 的 \(T_0=4\sum_kf_k^2\|U_k(0)\|_{\rm HS}^2\) 采用已审 RP 的全有序第四累积量身份，包含三指标全部次序和重复标签。原 \(\Pi_0\) 为其 double-current Gram，未换成 AM 的 source Gram 或初始单 atom。活跃根 \(f_k>0\) 蕴含 \(q_k>0\) 且所有 C,D 含 k，故 \(B_C(k,k)=B_D(k,k)=q_k\)、\(g_k(C,D)\ge q_k^2>0\)。这是后面 ratio 的合法分母。无活跃根时原 channel 为零，不归一化 \(T_0\)；零率行保留为零。

完整双和保持均值在平方内：
\[
 E_{\Pi_0}R_C^2R_D^2
 =\frac4{T_0}\sum_k f_k^2
   \left\|\sum_CQ_k(C)R_C^2B_C\right\|_{\rm HS}^2.
\]
按各非负条目比较其平方可得 FC52；没有逐 pair 的 spectral 或 PSD 推断。

FC53 的精确条件是 \(g_k(C,D)\Phi_k(C,D)\) 分别递增且非负，而非 ratio \(\Phi_k\) 本身递增。先对固定 D 的 C 比较，再对 D 比较；各步未处理的因子非负，有限和合法。原 \(\Pi_0\) 正是用 \(g_k\) 加权，因此得到所述结果。\(C,D\) 保持同一根混合，未丢 source 或交换归一化。

## 13. FC54–FC56：同一个实际输出及第三逆幂

物理实验确为一个原 Ising 样本加独立标准 Gaussian 坐标：
\(Y_i=\sqrt{tq_i}\sigma_i+Z_i\)、\(h_i=\sqrt{tq_i}Y_i\)。
它不是以零中心 Gaussian 直接作为 field 而漏掉 planted Ising 漂移，也没有用两个独立输出分别观察 C,D。零率坐标的实际场始终为零；证明中的 endpoint/root 最小化只是确定性不等式。

在 \(I=\{q_i>0\}\) 上对条件密度求原 spin 平均，指数 \(-t\sum_iq_i/2\) 和 \(\zeta_V(h)\) 给原 \(p_t\)。外域模型保持被删除坐标为纯噪声，给
\(p^0_{C,t}=\varphi_Ie^{-t(Q-M_C)/2}\zeta_{V\setminus C}\)。
所以 \(p^0_{C,t}/p_t=e^{tM_C/2}R_C\)，乘两个平方并用一个原 \(p_t\,dy\) 平均，精确得到
\[
 N_{CD}(t)=e^{-t(M_C+M_D)}
 \int(p^0_{C,t})^2(p^0_{D,t})^2p_t^{-3}\,dy.
\]
第三逆幂、指数系数、同一输出空间均通过。正文此处 \(Q=\sum_iq_i\) 是明确局部定义的标量，不混淆为 \(Q_k\) 电流概率或 rate 对角矩阵。

FC52–FC53 对每个有限实场已成立，直接在同一个 \(P_t\) 下积分就得 FC56，对每个有限 \(t\ge0\) 有效。有限图的 ratio 为有限指数和之比，相关 Gaussian 积分及非负有限组件和合法；上界亦直接支付相应整体系数。\(t=0\) 有 \(h=0,R=N=1\)，有活跃通道时 \(\mathcal L(0)=1\)。

这是原联合平均 \(\mathcal L(t)\le1\) 和整笔 mark 费用的上界。没有推出任一 pair 的 \(N_{CD}\le1\)、同输出因子的独立性、\(\mathcal L'(t)\le0\) 或一般 MC9。固定 t 的实验表达也不自行指定跨 t 的 Brownian/path 耦合或新的完整记录传递。

## 14. FC57 与全部未编号 AC17/AC19 后果

FC57 保留 DC 的附加 \(q_iF_i\le w_i\)、真实 \(\rho=\|\sqrt qG\sqrt q\|_{\rm op}\le1\)。\(M_C,\tau_C,K_2,K_3\) 为既有原 marks，活跃 channel 的 \(g>0\) 保证定义。

乘 \(g\) 后，\(\tau\)、\(M\) 及 \(\langle B_C^j,B_D\rangle\) 的组合都是非负矩阵条目的非负系数多项式，因此分别递增；矩阵的平方或立方包含有限路径 monomials，PSD 并非必要。FC53 可以逐笔传播原初始费用，且原 \(\Pi_0\)、\(N_{CD}\) 对 C,D 对称，交换版本成立。

所继承的三个初始常数分别为 \(c(\rho)=2+4\rho+8\rho^2\)、\(2c(\rho)\)、\(d(\rho)=6+12\rho+18\rho^2\)，在 \(\rho\le1\) 上给 14、28、36。每一式均是 **整笔 \(N_{CD}\) 乘 fee 的同一期望**，没有拆成期望乘积。DC 的 source-active 部分与全观察矩阵之区别按 TG review §13 原说明继承：不含 source 的独立组件对活跃根 B 为零，全 \(\rho\) 至少覆盖相关 block，且 \(c,d\) 非减。本票不重新认证 HM/GM/CJN 全祖先链，不增加其票数。

未编号 AC 推论也已完整核对采用接口。TG review §14 已通过完整 AC7–19 证明确认：只要任意有限非负 q 的真实 \(\rho\) 满足 \(0<t\rho<1/4\)，DSS/domain majorant、势曲率 \(t^{-1}-4\rho>0\)、偶 pair 律/奇 score 以及 resolvent 控制均成立，不使用 adaptation 或 \(\rho\le1\)。FC 明确指向该证明级说明，未把旧 AC 窄 theorem statement 无声删假设。

具体仍须保留
\[
 E_{P_t}\|v_k\|^2
 =\sum_{C,D}Q_k(C)Q_k(D)N_{CD}
  E_{\nu_{CD,t}}[d_C^{\mathsf T}B_CB_Dd_D]
 \le tE_{P_t}\operatorname{tr}(U_k^2H_t)
 \le t\frac{\rho^2}{1-4t\rho}E_{P_t}\|U_k\|_{\rm HS}^2,
\]
其中 \(H_t=A^2(I-4tA)^{-1}\)。第一步使用逐项 score covariance 界后，恢复原 \(N_{CD}\)，在同一实际输出内做完两个原 component 和；只有此后 \(U_k^2\succeq0\) 才能用谱界。不得提前把可能非 PSD 的单 pair \(B_CB_D\) 套用同一迹界。

乘原 \(4f_k^2/T_0\) 并求全根和，再用本 FC56 的 \(\mathcal L\le1\)，给 AC17 的 \(t\rho^2/(1-4t\rho)\)。固定 mark 的 divergence 身份使 AC19 成其四倍，得到 \(4t\rho^2/(1-4t\rho)\)。\(t=0\) 时所有原 score 差为零；\(\rho=0\) 由 \(A_{ii}=q_i\) 知全部率零，不形成活跃 \(T_0\) 比值。两个推论没有支付 AC20 full-gradient trace fee，也不是 moving-Hessian 的完整张量上界。

## 15. 全域边界、原问题和未采用材料

所有主比较的 coupling 参数严格小于 1 是“每个 J 有限”的结果，不是必须严格正；正文逐处允许 J=0。仅有的分母 \(D\)、\(1-r,1-s,1-x\) 在其调用处严格正；\(1/k\) 和 \(1/(u_1+u_3)\) 分别有显式正域；\(G,F,g,T_0\) 的归一化都有活跃条件。FC38 不除 T、\(t_i\)，FC46 不除 y，事件 criterion 不除事件质量。全部零率、零 source、零边、断连、重复 endpoints 和 \(t=0\) 已覆盖。无限耦合、无限图、无限观察集不是本新有限定理的量词。

实际目标矩阵仍是
\[
 H_C(h)=\operatorname{Cov}_h(s,s)
 -\operatorname{Cov}_{V\setminus C,h}(s,s)-2d_Cd_C^{\mathsf T},
\]
实际完整第四张量涉及 \(E_{Q_k}[R_C^2H_C]\)，而本 FC52 支付固定初始 \(B_C\)。均值差外积的系数和负号保持原 RP/AC 接口。移动 covariance/score 组合、full-gradient trace fee 和一般图的全实际第四累积量相对预算没有由固定 mark 上界消失。

本稿没有新增有限到无限 current component、正时间完整记录、尺度窗口交换或对原 R 一致的 moving remainder。此边界不撤销本 unit 先前在其原有假设下建立的 fixed-R passage；准确含义是 FC 本身没有新增把当前有限固定 mark 定理转成目标 moving tensor 的统一传递。

原 lattice \(w_i=e^{-|i|^2/(2R^2)}\)、\(q_i=w_i/\lambda_R\)、原 \(\lambda_R\) 以及全部源/观察坐标保留。一般三维 critical box 不属于这里的单顶点 block 拼接类，不能因局部每个 plaquette 是四环而应用定理。ALB、SU、CHD、CHU、CA/TP 或其他 unit 没有进入本 FC 证明；root 此后研究及其他新批次不倒填冻结来源。

原问题要求固定三维临界自由态的全实尺度 \(a\downarrow0\) 极限、不抽子序列、所有实 Schwartz 测试函数的任意混合矩收敛、非 Gaussian 极限、scalar OS 全套公理、非对角光滑 Schwinger functions、\(\Delta_\sigma\in(1/2,1)\) 和 normalized \(S_2\)，以及包含 special-conformal 有限定义域的 Möbius covariance。当前有限比较没有完成这些要求；原问题保持 **OPEN**。

## 16. FC1–FC57 逐编号覆盖登记

以下是完整覆盖索引，理由已在上述各节给出；不是用打勾表代替证明。

| 编号 | 实际核对内容及结果 |
|---|---|
| FC1 | 归一化 partition、finite 实场、空域；通过 |
| FC2 | 原两 current、source parity、完整组件与外域平方；通过 |
| FC3 | RP/NL 精确继承接口、零 raw channel；继承范围核实 |
| FC4 | 不归一化倾斜质量、全部 upsets 与层分解；通过 |
| FC5 | 四环参数、P/D、零边/有限 J；通过 |
| FC6 | 原零场高温展开、相关与两条 path 下界；通过 |
| FC7 | 七个完整 repeated-root vertex sets；通过 |
| FC8 | 七项原 double-vacuum 权与 full remainder；通过 |
| FC9 | 全偶独立平方 bonds 加三个完整 parity sectors；通过 |
| FC10 | 三个 adjacent、两个 opposite proper raw 权及全部余量；通过 |
| FC11 | 四正权 log 参数化、凸最小值及 numerator 不变；通过 |
| FC12 | adjacent 外域变量及 signed U；通过 |
| FC13 | delta 全部系数及非负性；通过 |
| FC14 | 两标记最小值、配对平方根和 1/2；通过 |
| FC15 | UT−VW、共同项展开及 K_*；通过 |
| FC16 | normalized F、分母 D² 与原 partition 因子；通过 |
| FC17 | 完整导数、正根边界和 D^-2 下界；通过 |
| FC18 | signed edge 平方差及两 delta 下界；通过 |
| FC19 | opposite 条件独立、全部因子和精确最小值；通过 |
| FC20 | 两 eta 分别单调及分别下界；通过 |
| FC21 | 两个 branch 总质量因式分解与路径下界；通过 |
| FC22 | component 外域对应及两 numerator 增量；通过 |
| FC23 | branch union、L 导数和 k=0；通过 |
| FC24 | 两个 X/Y 区域及非负余量；通过 |
| FC25 | branch union 总增量支付、零系数保留；通过 |
| FC26 | opposite 两事件、外域增量及有序端点覆盖；通过 |
| FC27 | 原 proper 倍数、邻点 G² 总质量和 beta≥0；通过 |
| FC28 | opposite repeated 系数及总质量；通过 |
| FC29 | 两大小次序的完整非负组合与 remainder；通过 |
| FC30 | root partition 最小值与中心；通过 |
| FC31 | 原全部七 components 的中心总质量身份；通过 |
| FC32 | 事件/补集精确 criterion、零或满质量和实际 root field；通过 |
| FC33 | squared 参数重命名、scaled Y 与正分母；通过 |
| FC34 | 两 edge 最大值下界；通过 |
| FC35 | signed 三点 path 的 Lorentz 最小化及全部 Y；通过 |
| FC36 | 原 L 系数、T=1−L、非负性；通过 |
| FC37 | top 及 complement 的全部原增量；通过 |
| FC38 | 全非负三变量最大值不等式；完整新审通过 |
| FC39 | 坐标提升、domain 等价与全部仿射分片；通过 |
| FC40 | 三种 recession slopes 与非负性；通过 |
| FC41 | 三个有限顶点的精确值；通过 |
| FC42 | 第四顶点完整二次分解及所有退化边界；通过 |
| FC43 | S−L 原质量、正环 sector 保留与 top-event 支付；通过 |
| FC44 | hit complement 的 L'/E'/e；通过 |
| FC45 | 原事件 criterion 和外域项；通过 |
| FC46 | 放大右端/缩小左端、严格正 1−x、未除 y；通过 |
| FC47 | 二变量最大值引理三段的穷尽；完整新审通过 |
| FC48 | 两端值、末段斜率、s=0/Y2=0 与反射；通过 |
| FC49 | 失败锥 proper 匹配、完整负 remainder、精确有理例；通过 |
| FC50 | 全非负源、原 endpoint 混合、重复根和零 F/G；通过 |
| FC51 | 原 fixed B、全有序 T0/current Pi0、活跃正 g；通过 |
| FC52 | 原双平均保留在平方内、entrywise HS 比较；通过 |
| FC53 | gPhi 分别递增及两次原 component 比较；通过 |
| FC54 | 原 actual sample/noise、所有 rates 和同输出；通过 |
| FC55 | 同空间 deleted 密度、指数、原 p^-3；通过 |
| FC56 | 全有限 t 实际平均、t=0、非导数号/非单 pair；通过 |
| FC57 | 原 DC 假设、完整乘权期望、14/28/36 和交换版；传播通过，初始费用继承 |

所有无编号段亦已实际审查：有限偏序函数扩展；全部五个 adjacent/四个 opposite/十四个 repeated 事件；两次坐标提升不增 margin 的方向；分片的有限顶点与无界方向穷尽；所有 zero-coupling/field 边界；TG 一顶点闭合的真正适用域；固定 Gram 与实际 output 的精确区分；未编号 AC17/19 证明域和零时刻；历史 checkpoint、失败路线、作者身份、外部来源与原 OPEN 边界。

## 17. 来源记录、旧对象保护与最终交接

当前 source/freeze 的 author-pending、FC 数学票数 0 是其冻结时刻状态。本文件提供此后的一张新 FC 票，旧三件不应为更新状态而改字节。Freeze 记录冻结前观测时间 2026-10-12 10:45:37 UTC，不把其当成已发布时间。

Checkpoint 为 16764 B / 365 LF、SHA `7ceb377b60ef5b777a9cca251a5dd318c3f2e353d35f6444fd6893f1f055c16c`、Git `cf646dd9b61538423213c01734177e330a95b734`。它保留十一项 paid、三项 unpaid 及当时 TG 状态的历史文字。本次全文确认这种不完整状态，并且逐项重新审 FC 已重述的旧部分；没有让 checkpoint 充当未审定理或无声修正其历史。

实际重算 source 所绑正文/source 两项、十二个 protected predecessors、根 guide/原问题/历史 baseline 三项和五个内部依赖，共 **22 个 descriptor** 的 bytes/LF/SHA256/Git blob 全部相符；另行核当前 FC freeze 自身与本表一致。十二个 predecessor 包含 TG 八项原 artifacts、TG freeze、完整 review、作者接收和 checkpoint，不仅检查主稿。

RP/GL/DC 实际 local cache 各比 canonical 多一个末尾 LF；去掉恰一个 LF 后的 canonical bytes/SHA/Git 均重新匹配。AC-v2/MC 则逐字是 canonical。Canonical metadata 来自已保存的 immutable commit `3ae914283f6720581d07a0b283e8fe022e4ff2f6` 之 `batch42/baseline.json`，217786 B / 5394 LF、SHA `a77155d59a5bda085b3eb650608cbcb18bb2b7924ab8be5c812cd244d615085a`。它只绑定旧源身份，不表示本轮最新 main 或亲读其他 unit 的新证明。

DSS 全文证明继续是明确外部前提；Aizenman Appendix C 和 correction preview/摘要只是先前筛除记录。没有读到的 correction 公式不成为此票前提，不能从摘要推测一个未核公式。旧 TG 浮点扫描既不作为 FC 数学证据，也未在本次重跑。本人没有运行数学程序、CAS、随机扫描、数值优化或 interval 证书；所有新比较和精确负有理余量由上述解析复核建立。使用 `uv run Python` 仅作 byte/hash/JSON/provenance 核对。

主稿相对链接 `four-cycle-current-domination-source.json` 在当前 scratch 指向本表精确 source；后续若采用到 unit `work/`，应在同目录精确复制同名来源以闭合链接。原始三件、历史 checkpoint 和旧 TG 十余件均保持字节；实际 canonical mapping、采用报告、导航、提交和远端读回属于后续接收步骤，本票不预先宣布完成。

本审查唯一新增写入是本文件。**FC-author-v1 完整独立非作者审查 PASS，一张 FC 票；无必须修订项；显式旧/外部前提继续继承；原三维非高斯共形标度极限问题 OPEN。** 写毕后将全文实际读回、核其前后身份并再次核冻结保护对象，在交接消息提供 bytes、LF、SHA256 和 Git blob；本文件不嵌入自己的最终哈希，避免自引用循环。作者须全文读取实际最终审查并另存接收，root 的读取和采用均不增加 FC 独立票。

