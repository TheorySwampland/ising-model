# 非作者审查：ME／SL 来源补记与同 H 族的端点局部化界

审查者：Lacia / root，Ising 3.3.4。日期：2026-10-08 UTC。作者：audit_native。

**结论：PASS。** 补记 A1–A10 的来源判断和组合推导成立。ME 已先给真实 first-color response 的四标记边缘、cross-Wick sandwich、精确缺失质量与固定四元组 first-kill 身份。第二十一批 SL 的相应基础机制不能再描述为首次得到；补记明确纠正这一点，并从 ME 和相同 H 包络推出更强的近碰幂 \(3/2\)。旧 SL 数学及其当时的读取记录保持有效；本审查不追改已发表原字节。

本审查者未参与补记 A7–A10 的推导，收到完整稿后才重构证明。曾完整审查旧 SL 的角色不构成此次新组合的作者贡献，也不应以本审查为 ME 再添加一个独立审稿票。本次的新认可仅绑定补记的精确版本及其组合结论。

## 1. 冻结对象和实际读取

| 对象 | bytes / LF / CR | Git blob | SHA256 |
|---|---:|---|---|
| next-batch-me-sl-attribution.md | 11060 / 151 / 0 | 5e7a4f6752d4ee084857079b13f4252520b005b9 | 6d9b08ceba7b0f566f12df0053eb5ab49214e8c10099e8ec8a0d92bc8dfaafb3 |
| peer 3.3.1 work/ns-marked-extinction-localization.md | 24179 / 356 / 0 | f11045beddaf1d943b3d9d513d5c3c92d28e0863 | d030bd204397f08a4d59e4a08c5986859a78fa5f49aaff20aa220757783ba53a |
| peer 3.3.1 work/review-p23-marked-island.md | 34747 / 257 / 0 | e7fb7e01ec6e2609a7018e42b88c36af1bd2b7c0 | 63518c71050d490eda156e6be5195afbcb1512ecb7ffdc5971ed015ffd9da675 |

同行两文件共同前缀为 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/，固定来源 ref 为 dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef。完整原字节重算的 blob 与该快照的真实 recursive tree 对应条目核准。补记、ME 全文 ME1–ME33 与所有归功段落、完整既有 P23 审稿 §§1–11 均已读完。

此前一次聚合显示在 P23 审稿的 FI 段落有截断；本次单独读取实际 LF1–172 和 LF173–257，完整修复该读取缺口。ME 另以 LF1–212、LF213–356 再读，两个返回均完整。补记作者的全文读取与本审查者的此次读取分别成立，不相互替代。

本轮没有打开、导入或执行 ME 的 checker 和 result。P23 审稿含有它的代码／结果审读说明，该说明只按原审稿者的执行边界归功；阅读说明不等于此处独立重放。没有因此重新审计 ME 所有祖先的证明或外部论文。

旧 SL 精确版本为 work/source-prior-localization-batch21.md，blob db2694e4501e952f2ca0040b5a9801267053cbd4，SHA256 5e9c90bb3e6d58fd3e76e1b45ace3b028603f59f6a26406e391f4601239a2616。旧完整 root 审稿为 work/review-source-prior-localization-batch21.md，blob 7ca00e9444124ba0230a46c8c49071e2e08c01dd。本轮复用其已记录的全文数学审查，另外重新读取 SL-H、SL3–SL8 和相关新颖性措辞，未把一次搜索算作旧全文重读。

## 2. A1–A3：同一个四标记 response，且先行结果更强

固定实际原两点 source law \(\pi(a,b)=w_aw_bG_{ab}/V\)。ME 的
\[
 T_1(a,b;x,y)
 =E^{ab,0}\sum_{k<\tau}d_{1,k}^{xy}
\]
是原历史法则下同一 target pair 的 first-color extinction 总响应。SL／FB／SRB 将该总响应重写为首次分离前的 \(r_s^{xy}\)；二者不是不同的实验。乘 \(\theta_{abxy}G_{ab}\)，其中 \(\theta=w_aw_bw_xw_y/V^2\)，得到同一四标记边缘：
\[
 K_{\rm marks}=\nu_1.
\]
原物理 pair、target 索引、完整原历史及其来源没有交换。

ME4 给两色响应之差。用含重复标记的四阶 Lebowitz coefficient
\[
 D_{abxy}=G_{ab}G_{xy}+G_{ax}G_{by}+G_{ay}G_{bx}-g(abxy)
\]
和 \(B_{abxy}=G_{ab}T_2\)，ME6–ME7 的完整组件删除比较给 \(0\le B\le D/2\)。实际终端图较少删除的方向正确：其两点相关大于等于完整组件删除后的零扩展相关。因此
\[
 G_{ab}T_1=G_{ax}G_{by}+G_{ay}G_{bx}-D+B.
\]
原正 source 权相乘即得
\[
 \Xi-K_{\rm marks}=\mathfrak D-\nu_2,\qquad
 \frac12\mathfrak D\le\Xi-K_{\rm marks}\le\mathfrak D,
\]
\[
 \Xi=\pi_{ax}\pi_{by}+\pi_{ay}\pi_{bx},\quad
 \mathfrak D(1)=2\delta,\quad \nu_2(1)=l.
\]
所以补记 A1 的非负缺失质量正是 \(2\delta-l\in[\delta,2\delta]\)，没有丢失系数二。

设 \(m=K_{\rm marks}(1)>0\)。因为 \(\Xi(1)=2\)，
\[
 \frac{\Xi}{2}
 =\frac m2\,\frac{K_{\rm marks}}m
   +\frac{\Xi-K_{\rm marks}}2.
\]
第二项非负且质量 \((2-m)/2=(2\delta-l)/2\)。按概率总变差的 supremum-over-events 约定，A2 的上界 \((2\delta-l)/2\le\delta\) 因此成立。不能把此量与未除二的 signed-measure mass norm 混淆。

ME17 已经精确给出固定四元组的 first-kill 身份：原前缀分母被 shifted-source 分子抵消，初始系数为 \(\theta g(abxy)\)。增加查询上限后，已有固定源 passage 给
\[
 K_{\rm marks}(\mathbf u)
 =\chi_4(\mathbf u)K_{\rm kill}(\mathbf u).
\]
这就是 SL11。HR 的 predictable-prefix 接口是 SL 直接采用的出处，ME／KS 是更早的同一机制。补记对此的归属判断正确。

两个支配式 \(K_{\rm marks}\le\Xi\) 与 \(K_{\rm marks}\le\chi_4\) 不要求 \(\Xi\) 和 \(\chi_4\) 彼此逐点有序。补记所谓“更强”明确落在 cross-Wick 支配额外提供的 \(O(\delta)\) 缺失质量和近似精确的标记法则；没有断言不存在的二者点序。

## 3. 原高斯标记尾部和不同近碰边缘

原 full Gaussian 为 \(w_R(z)=e^{-|z|_2^2/(2R^2)}\)，原势 \(\lambda_R=F_R(0)\)，\(V_R\asymp\lambda_RR^3\)。已有 ME19–ME20 给
\[
 \rho_R(z)=w_R(z)F_R(z)/V_R\le CR^{-3}w_R(z).
\]
\(\Xi\) 的每个单标记边缘均为 \(2\rho_R\)，所以对 \(M\ge1\)，高斯格点尾求和给 A4 的 \(Ce^{-M^2/4}\)。这是任意实 \(R\ge1\) 的已有结论，无 H 假设，也不约束 current 组件的空间直径。

同一组原 pair 的近碰概率为 \(s_R(r)\)。以 displacement \(z\) 求和，高斯自相关满足
\(\sum_a w_R(a)w_R(a+z)\le\sum_a w_R(a)^2\)，而 \(V_R\ge\lambda_R\sum_a w_R(a)^2\)。故
\[
 s_R(r)\le\chi_r/\lambda_R.
\]
独立两边缘的近碰概率 \(h_R(r)\) 由一个边缘的 \(\ell^\infty\) 上界和另一个边缘的总质量得到
\[
 h_R(r)\le C(r+1)^3/R^3.
\]
原 \((a,b)\) 和 target \((x,y)\) 在 \(\Xi\) 下各有独立 \(\rho\otimes\rho\) 边缘，这正是 ME23 的 stronger source-pair diffusion。它不表示四个标记在 \(\Xi\) 下共同独立，更不表示其与历史独立。

## 4. A7–A9：同 H 包络的 \(3/2\) 端点

采用旧 SL 的同一个 H-envelope。其内区为
\[
 G(z)\le A\lambda_RR^{-3/2}(1+|z|_\infty)^{-3/2},
 \qquad |z|_\infty\le R.
\]
对 \(0\le r\le R\) 以整数壳求和，每层至多 \(C(j+1)^2\) 个点，包含原点。于是
\[
 \frac{\chi_r}{\lambda_R}
 \le CR^{-3/2}\sum_{0\le j\le r}(j+1)^{1/2}
 \le C((r+1)/R)^{3/2}.
\]
实半径按 \(\lfloor r\rfloor\) 取整，常数不变。没有添设临界幂或新选 H 子序列。

在 \(\pi_{ax}\pi_{by}\) 这个 mass-one product 下，六个互相距离中的 \(ax,by\) 为原 paired distance，另四个为跨独立 blocks 的 marginal distance。同样的计数适用于 \(\pi_{ay}\pi_{bx}\)。对两个 product 作 union bound 得
\[
 \Xi\{\min_{i<j}|u_i-u_j|_\infty\le r\}
 \le4s_R(r)+8h_R(r).
\]
系数四与八正确；该证明只使用各项边缘，不需要六个事件独立。取 \(r=\epsilon R\)、\(0<\epsilon\le1\)，与尾部估计、\(K_{\rm marks}\le\Xi\) 合并，得到
\[
 \widehat K(\Omega_{M,\epsilon,R}^{\,c})
 \le \frac C m
 \left[e^{-M^2/4}+(\epsilon+R^{-1})^{3/2}
                    +(\epsilon+R^{-1})^3\right].
\]
这里 \(\widehat K=K/m\)，不能遗漏 \(1/m\)。对 \(R\ge1\)，\(\epsilon+R^{-1}\le2\)，故最后一项可吸收到 \(3/2\) 项，常数固定。

这一 endpoint 的确强于旧 SL15 每个固定 \(q<2\) 给出的 \(3(1-1/q)<3/2\)。没有令 \(q\uparrow2\) 而忽视常数发散；端点来自 ME 的 cross-Wick paired-distance 求和。A9 不需要 PR 的逆密度矩，亦不声称真实近碰概率达到该幂。

## 5. A10 的同记录组合及限度

在同一原 first-separation response 上，已付 SRB 给
\[
 K\{r_s/b\le A\}\le A\delta,\qquad
 K\{g_sb\ge\eta\}\le\delta/\eta.
\]
将这两个坏事件与 mark-localization 坏事件取 union，除以 \(m\)，就是 A10。整个式子只使用同一非负有限测度上的加法，不更换 original record law，也不借独立性。

还可以与既有 HR pre-query clock 的坏事件取同样的 union；该组合保留原 HR 的预算和 \(m\) 归一，不能把 clock 估计理解为对末期源比的矩控制。标记支配作用在 mark-projection；只在明确可由标记事件控制的步骤中使用。任何条件于末期历史的 RN 支付仍是新的问题。

若 \(\delta\to0\) 且 \(R\to\infty\) 发生在同一 H 族中，则先固定大 \(M\)、小 \(\epsilon\)、适当 clock threshold，可保留几乎全部响应质量。此陈述既不证明这样的序列存在，也不证明其不可能；还不是普通原历史正捕获或统一非 Gaussian 幅度。

## 6. 两个密度方向的精确字典

补记对旧 SL 的“forward／reverse”沿用 PR 的源换权惯例。为避免不明方向，综合报告应直接写出其真实公式：
\[
 E_{\nu_4}\left(\frac{D_4}{c}\right)^q\le C_q
 \quad(1<q<2),\qquad
 E_{\bar\chi_4}\left(\frac c{D_4}\right)^p\le C_p
 \quad(1<p<\infty),
\]
其中 \(D_4=d\chi_4/d\nu_4\)、\(\bar\chi_4=\chi_4/c\)。因此从 independent reference 到 four-source prior 的密度在参考法则下有 \(q<2\) 矩；其倒数在 four-source prior 下有任意固定有限阶矩。此次补记并未改变这两个方向或得到原 \(q=2\) 的一致界。

## 7. 已发表措辞的明确追加纠正

必须让本补记与旧入口同时可发现，并明确说明以下历史表述应按此收窄：

- 第二十一批报告 B21.2 前的“真正的新原律连接是”，不能用于 claim ME17 已先证明的固定四标记 first-kill 身份。
- 旧 root SL 审稿关于该身份 “main new physical point” 的措辞和其结尾的基础 four-mark localization 新颖性，应读作已知机制的此次组合；原数学审查不撤销。
- 普通高斯窗口标记局部化、原 source-pair／target-pair 的 diffuse response 边缘，已有 ME19–ME23；SL 的新增组合范围按補记 §4 保留。

这不是追改作者当时没读过 ME 的历史记录。已发表 SL、旧 review、报告与 manifest 原字节均应保留，新增入口指向本补记和本审查。当前核查没有争取文献优先权，也没有按 unit 名称或模型排序判正确性。

本稿未写或运行数学 checker。原字节、来源树和链接检查属于文档完整性核验；A1–A10 的认可来自上面的解析重构。批次采用可将补记与本 review 作为新的独立文件冻结。原三维临界固定纯幂、全部实 mesh 唯一非 Gaussian 场及完整 Möbius 协变仍未解决。
