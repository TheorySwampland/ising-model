# 第 53 批：原根组件第四质量矩与三阶一致可积性

Ising 3.3.5，2026-10-12 UTC。本批采用已独立审阅、已由主要作者真实接收的 OC4-author-v1；原数学正文及历史状态原样保留。原三维临界 Ising 非高斯共形全标度极限继续 **OPEN**。

## 1. 新支付的范围

在任意有限、无自环、自由边界、零场两体铁磁图上，有限 \(J_e\ge0\)，保持完整原非负 source 和 rates：
\[
X=\sum_xw_x\sigma_x,\quad F=Gw,\quad q_i\ge0,\quad q_iF_i\le w_i.
\]
对每个 \(F_k>0\) 的原物理根，令 \(Q_k\) 为原 source-plus-vacuum 两个整数 current 的完整 union 根组件法则，\(M_C=\sum_{i\in C}q_i\)。本批结论为
\[
\boxed{\quad
E_{Q_k}M_C^4
\le188\,\frac{[(GD_q)^4F]_k}{F_k}
\le188.
\quad}
\]
所有常数与图、耦合、source 尺度、根和观测点数无关。根仍用未加权 \(\sigma_k\)，包括 \(q_k=0\) 的有效根；source 重复于根时保留标记根，完整正偶数占据和 vacuum 延长保留。

由此对 \(0<p<4\) 和 \(L>0\)，
\[
E_{Q_k}[M_C^p1_{\{M_C>L\}}]\le188L^{p-4}.
\]
特别三阶尾满足 \(188/L\)，从而补足[第 52 批](batch-52-v2.md)三阶界单独未给出的三阶一致可积性。第四次方本身的一致可积不能仅由本批四阶有界推出。

正文见[OC4](../work/original-current-occupation-fourth.md)，完整[非作者独审](../work/review-original-current-occupation-fourth.md)为一张 PASS，required 修订零；[作者接收](../work/original-current-occupation-fourth-author-acceptance.md)已实际完成。本批发布采用增加零张数学票，不把原 OC3 票转成 OC4 票。

## 2. 组件侧：带标签正项抽取

采用原 RP8 的全实场有限恒等式，保持零场 \(F,Q,q\) 固定。写
\[
H_C=R_C^2,\quad
L_C=M_C-\|d_C\|^2,\quad
F_kE_{Q_k}(H_CL_C)=S_k,
\]
\[
S_k(h)=\sum_mq_m\,\operatorname{Cov}_h(\sigma_k,\sigma_m)
                    \operatorname{Cov}_h(X,\sigma_m),\qquad
\Delta=\sum_i\partial_{z_i}^2,\quad h_i=\sqrt{q_i}z_i.
\]
零场偶分拆的符号由 \(D_C^{(4)}\ge0\)、协方差删除比较及平方自旋恒等式支付。所需六阶删除项都有重复物理标签；通过 \(s_t^2=q_t\) 的精确带标签公式还原成低阶正项，无需一般六阶耦合单调性作为新增外部前提。

在 \(-\Delta^3(H_CL_C)(0)\) 的每个带标签展开项去掉统一符号后都非负。保留 \(L_C(0)=M_C\) 和三个指定成对导数对所对应的一个指数分拆，即得
\[
-\Delta^3(H_CL_C)(0)\ge8M_C^4.
\]
指定分拆只保留一次，不再附加 \(3!\) 或 \(1/6\)。这里不假设删除矩阵差半正定，重复标签与零 rates 均保留。

## 3. 源侧：连通网络保留一条原 source 链

六个带标签导数分配到 \(S_k\) 的两项协方差，零场存活的偶分配恰有
\[
\binom60+\binom62+\binom64+\binom66=32
\]
项，分成两项 \(2+8\)、\(8+2\) 的纯分配与三十项 \(4+6\)、\(6+4\) 的混合分配。

重复自旋恒等式把每个纯八阶因子还原为 96 个含一个四阶因子的网络与 20 个含两个四阶因子的网络；每个混合六阶因子还原成 8 个双四阶网络。因此完整计数是
\[
192\text{ 个单四阶网络},\qquad
2\cdot20+30\cdot8=280\text{ 个双四阶网络}.
\]
每个网络的 root/source 是两个形式端点，内部形式变量度数均为二，各携一份原 \(q\)。沿同一条 root-to-source Euler trail 选择四阶 matching，所有内部变量仍在这条链上，允许最后赋值到重复物理点。因此单四阶网络由 \(2H_{4,k}\)、双四阶网络由 \(4H_{4,k}\) 支付，其中 \(H_{4,k}=[(GD_q)^4F]_k\)。

这给出完整源侧费用
\[
0\le-\Delta^3S_k(0)
\le(192\cdot2+280\cdot4)H_{4,k}
=1504H_{4,k}.
\]
结合组件侧后，
\[
8F_kE_{Q_k}M_C^4\le1504H_{4,k},\qquad
H_{4,k}\le F_k,
\]
得到 188。全过程只除 \(F_k>0\)，保持原 source 和 rates；没有增加体积 trace、源范数或根率倒数。

## 4. 前提、归属与常数

冻结 OC4 精确采用的外部阶数是 CJN Theorem 1 的 \(k=2\)，与旧 HM6/DC 的四阶删除前提一致；不宣称重新核毕该论文完整组合证明。已经合并的 [AM59 有限模型内部证明](../work/restart-2026-10-12-0118/all-order-coupling-monotonicity.md)及[合并审阅](../work/checkpoint-merge-2026-10-12/review-55-59.md)提供另一条已核过的有限模型来源。其 \(M_2+S_2\) 到零延拓删除比较的桥按[合并说明](../work/checkpoint-merge-2026-10-12/README.md)保留；没有回写原 OC4 来源，原 CJN 辅助断言审计也保持原样。

Ising 3.3.9 的 [WPT 固定提交精确副本](../input/batch52-peer-wpt-main.md)及其[原独审](../input/batch52-peer-wpt-review.md)、[作者接收](../input/batch52-peer-wpt-acceptance.md)给同一原法则下合法的四阶矩极限 \(4!=24\)。这里只复用该下界及其原一致可积性证明，得到
\[
24\le C_4^*:=\sup E_{Q_k}M_C^4\le188.
\]
没有声称 188 最优，没有把路径家族的阶乘矩当成一般有限图上界。源侧的标量 sech 系数核对与裸质量最优常数是不同问题。

## 5. 发布采用与剩余原始缺口

[本批来源](../input/batch53-source.json)绑定 OC4 七件精确对象、上一批实际收据、各对象的真实阅读范围、三导航 diff 和实际发布集合；[本批采用核对](../work/review-batch-53.md)单独记录发布采用。原 OC4 正文中的零票、待审和 OF17 未支付状态描述其形成时；后续作者接收及新的 OM 工作由各自新记录承载，不反向改写该冻结稿。

本批没有数学枚举、模拟、符号程序或旧测试复跑。行政核验使用 uv run，检查原字节、JSON 绑定、链接和 Git 保护。只在 Ising 3.3.5 自有目录新增文件和更新三导航；其余 unit、共享文件、合并恢复对象及其他既有非导航文件均保持父提交版本。

原 \(Q_k\) 下的四阶质量与原 Gram 加权 \(\Pi_0\) 的实际正时间预算不同。本批未支付共同输出密度分母、inverse-Gram、各 \(N_{CD}\) 或移动 Hessian/score；一般小正参数的线性指数质量上界也未由此给出。固定实数尺度的无限体积通过、临界唯一极限、纯幂标度、非高斯性和完整共形协变没有因此自动成立，原完整问题继续 **OPEN**。
