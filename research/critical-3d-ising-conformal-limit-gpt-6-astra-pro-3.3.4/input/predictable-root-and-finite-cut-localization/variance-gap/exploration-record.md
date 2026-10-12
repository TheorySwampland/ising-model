# 原 colored-FK 方差缺口：一次收束的手工探索

Ising 3.3.4；记录者 /root/explore_activation；2026-10-12 UTC。状态：**探索记录，不形成新候选，不产生独立审票，原题 OPEN**。本轮在已冻结 P64/RPC/QSR 及旧来源之后进行，不回填其证明、形成史或读域。Parent 只提出方差缺口问题并要求保留原法；本文手工分析先形成、后报告，随后按 parent 要求收束。此记录没有接受过新的独立数学审查。

## 1. 结论与所选接口

现有输入没有在本轮支付同一原 family 上的 \(\delta_R\to0\Rightarrow\upsilon_R\to0\)。最具体的失败处是：原电流根簇 \(K\) 的二阶质量预算，不能通过包含关系给完整物理增广根簇的二阶质量上界。后者在原输出测度下恰好等于 \(V_R(\delta_R+\tfrac32\upsilon_R)\)。

EIV 已有更强于逐点四次质量的实际下界；这一成果完全归原 EIV 作者。本文还记录一个简单的全质量插值下界，以免漏掉合法手工不等式，但不将它单列成新成果：它没有给新的尺度一致方差下界，也没有改善同一固定 H 家族上已有的 EIV 接口。原实际 selector 的正质量不能自动替代其中缺失的增广质量或连接协方差估计。

本记录的直接数学来源只有已亲自完整读过且本轮重新完整读的 WPV、EIV、GM 三份主文及各自匹配完整审稿。GM 使用的是其有限源 GM6，绝不调用 IIC GM13 替代原 \(P\)。P64/BCR/RPC/AFN/PPD 的旧读域留在原账，本轮没有重开其祖先审计；本记录不需要采用任何新后继候选。

## 2. 原测度、原完整增广及精确根质量

先取所述有限连通、无自环、自由、零场、共同有限耦合 J>0 的图与非零 \(w\ge0\)。记 \(W=\sum_z w_z\)、\(V=\mu M_w^2>0\)。原 \(P\) 用两份独立 ordered pair priors
\[
 \pi(a,b)=w_aw_bG(a,b)/V,\qquad \pi(x,y)=w_xw_yG(x,y)/V,
\]
以及生成源 \(a\triangle b\) 与空源的完整整数 currents。所有重复 physical marks 保留。\(K\) 是包含 generating \(a\) 的完整 raw positive-union component；它也包含 physical \(b\)，包括 \(a=b\) 时的真实根约定。

在同一个样本上施加原完整 physical kernel：先对 complete raw components 着公平 \(q\)，再按原 \(1-e^{-2J}\) 规则增广，最后给完整 \(\Omega\) components 着物理符号。令 \(\overline P\) 为这个扩张概率，\(\mathcal B\) 为原两独立 Ising replicas 的 base colored-FK law。Base 在给定 \(q\) 后的 FK 参数为 \(1-e^{-4J}\)，不能与原 current augmentation 参数互换。

令
\[
 a_C=W_C,\quad
 \rho=\frac{\sum_Ca_C^2}{V},\quad
 T_4=\frac{\sum_Ca_C^4}{V^2},\quad
 t=E_{\mathcal B}T_4,\quad
 \upsilon=\operatorname{Var}_{\mathcal B}\rho.
\]
WPV12、14–16 的已付合同为
\[
 \overline P_{a,b,q,\Omega}
   =\frac{w_aw_b}{V}1_{\{a\leftrightarrow_\Omega b\}}\mathcal B(dq,d\Omega),
 \quad E_{\mathcal B}\rho=1,\quad
 t=\delta+\tfrac32\upsilon,\quad
 E_{\mathcal B}\rho^k\le k!.
\]
这只是在没有插入 completion weight 的输出边际；不是 full integer space 的 RN 公式。第二 target prior 在这里才可因未选积分归一为一。

记 \(A_\Omega=W_{C_\Omega(a)}\)，仍用同一原全局 \(w\)。直接按完整 components 求和：
\[
 E_{\overline P}A_\Omega^2
 =\frac1V E_{\mathcal B}
       \sum_{a,b}w_aw_b1_{\{a\leftrightarrow_\Omega b\}}
                        W_{C_\Omega(a)}^2
 =\frac1V E_{\mathcal B}\sum_Ca_C^4
 =V\bigl(\delta+\tfrac32\upsilon\bigr).
 \tag{D1}
\]
所有 summands 非负，重复标签包含在每个 \(W_C^2\) 中。并且 \(K\subseteq C_\Omega(a)\)，所以 \(W_K\le A_\Omega\)。这一步给的是增广质量的下界方向。

## 3. 有限源 GM6 真正控制了什么

GM6 在 \(u=v\) 时，因 \(B_K(u,u)=1_{\{u\in K\}}\)，两左项相等；保留右边的因子二，得到
\[
 P^{ab,\varnothing}(u\in K)
      =\frac{G(a,u)G(b,u)}{G(a,b)}.
\]
先在固定 physical tuple 证明，再乘原 \(\pi(a,b)\) 并求和，第二 prior 此时仍未选：
\[
 P(u\in K)=\frac{F_u^2}{V},\qquad
 E_PW_K=\frac1V\sum_u w_uF_u^2
       \ge\frac{V}{W},
 \quad F_u=\sum_a w_aG(a,u).
 \tag{D2}
\]
末步是 \((\sum_u w_uF_u)^2\le W\sum_u w_uF_u^2\) 和 \(\sum_u w_uF_u=V\)。没有移动观察原点或令 source radius 趋于无穷以取得 IIC。

完整 GM6 乘原 prior 后给
\[
 P(u,v\in K)\le\frac{2G(u,v)F_uF_v}{V}.
\]
只在实际 homogeneous critical Gaussian 图上使用已付 \(0\le F_u\le\lambda_B\)，才有
\[
 E_PW_K^2\le2\lambda_B^2.
 \tag{D3}
\]
这正是 WPV24–26/PPD 路线中的原根二阶输入。它不是任意有限删图上的 Fourier 断言，不是 proper \(c_RQ\)，也不是移根后的 IIC law。

因此定义原样本上非负的增广超出质量
\[
 \mathfrak A_R=
 \frac1{V_R}E_{\overline P_R}
       \bigl[A_{\Omega,R}^2-W_{K,R}^2\bigr]\ge0,\qquad
 r_R=\frac{E_{P_R}W_{K,R}^2}{V_R}.
\]
式 D1 精确成为
\[
 \delta_R+\tfrac32\upsilon_R=\mathfrak A_R+r_R,
 \qquad 0\le r_R\le2\lambda_{B,R}^2/V_R.
 \tag{D4}
\]
若所用原 family 另保有 \(\lambda_{B,R}^2/V_R\to0\)，则在同一 \(\delta_R\to0\) family 上，
\(\upsilon_R-\tfrac23\mathfrak A_R=\tfrac23(r_R-\delta_R)\to0\)。
这只定位未付量，不证明它消失。在实际 Gaussian 归一 \(V_R\asymp R^3\lambda_{B,R}\) 下，相关小参数是 \(\lambda_{B,R}/R^3\)；任何使用其消失的论证必须保留所用原两点衰减合同。

尝试在 D3 后直接写 \(E_{\overline P}A_\Omega^2\le2\lambda_B^2\) 是失败步骤：包含关系恰好相反。PPD 的真实 parity padding 支付 raw-root 与 terminal pool 的预算；它没有在此给一个控制完整 \(\Omega\)-root 的反向比较。原 augmented component 可能融合多个 raw components，此处没有给它们的总质量二阶估计。没有以假想或别种模型的反例代替这项原模型检查。

## 4. 合法但未升级的全质量下界

每个完整 partition 上，Hölder 给
\[
 \Bigl(\sum_Ca_C^2\Bigr)^3
    \le\Bigl(\sum_Ca_C\Bigr)^2\sum_Ca_C^4
    =W^2\sum_Ca_C^4.
\]
所以 \(T_4\ge(V/W^2)\rho^3\)。再由
\(E\rho^3\,E\rho\ge(E\rho^2)^2\) 及 \(E\rho=1\)，得到
\[
 \delta+\tfrac32\upsilon
    \ge\frac{V}{W^2}(1+\upsilon)^2,
 \qquad
 \upsilon\ge\tfrac23\bigl(V/W^2-\delta\bigr)_+.
 \tag{D5}
\]
固定 Gaussian 源上所有 sums 有界，所需矩亦由 WPV14 支付。D1–D2 结合 Jensen 另给较弱的 \(t\ge V/W^2\)，方向一致。

在原 Gaussian 行和比较下，\(V_R/W_R^2\asymp\lambda_{B,R}/R^3\)；逐点四次质量项 \(\sum_z w_R(z)^4/V_R^2\asymp1/(R^3\lambda_{B,R}^2)\)，两表达式之比为常数范围内的 \(\lambda_{B,R}^3\)。这只是说明未漏掉比逐点项更大的合法下界，不支付固定正幅度。若没有 \(\delta_R=o(V_R/W_R^2)\) 一类额外率，D5 甚至不给正的 \(\upsilon_R\) 下界。

相比之下，已完整接入的 EIV8、22–24 在同一固定 H family 上已经证明
\[
 \upsilon_R\ge\operatorname{Var}_{\mu_q}m_R
 \ge c_A(1-\delta_R)^2/\mathcal Q_R^2
 \ge c'_A(1-\delta_R)^2/\log^2(2+R),
 \quad
 \mathcal Q_R=R^3\mathcal B(R)/\lambda_{B,R}^2.
 \tag{D6}
\]
这是来源已付成果，不是本轮发现；本文不将 D5 与它另行组合成新候选。EIV 的精确全双 prior 成本为
\(\mathfrak C_R=E_{\pi_R\otimes\pi_R}\xi_R^2\)，
\(\operatorname{Var}(m_R)(\mathfrak C_R-1)\ge4(1-\delta_R)^2\)。
其有界 \(\mathfrak C_R\) / 有界 \(\mathcal Q_R\) criterion 也已经写明。固定初始 \(\xi\) cap 不会限制这个未选全局成本。

## 5. 四标记与实际选择留下的独立变量

另一种同等准确的定位是直接展开原 complete connection：
\[
 \upsilon_R=\frac1{V_R^2}\sum_{a,b,x,y}w_aw_bw_xw_y
 \left[\mathcal B_R(a\leftrightarrow b,\ x\leftrightarrow y)
                   -G_{ab}G_{xy}\right].
 \tag{D7}
\]
原边际 \(\mathcal B(a\leftrightarrow b)=G_{ab}\) 来自同一完整 component-sign 合同。这里的 joint two-connection 不是 \(\mu(\sigma_a\sigma_b\sigma_x\sigma_y)\)；固定 signs 的四点展开把三种 pairing 与 all-four-in-one-component 项共同计数。以普通四点函数替换 D7 的 joint event 会丢掉该分量分配信息，平均后正是 WPV 的 \(t-\tfrac32\upsilon=\delta\) 抵消关系。本轮没有给 D7 的连接协方差和一个 \(o(V_R^2)\) 上界。

EIV3 还给准确的嵌套分解
\(\upsilon_R=\operatorname{Var}_{\mu_q}m_R+
 E_{\mu_q}\operatorname{Var}_{\mathcal B(\cdot\mid q)}\rho_R\)。
即使只控制较小 \(q\) 字段，也不能将其方差上界搬给完整 \((q,\Omega)\) 字段。本文未将这个全方差恒等式称作新研究成果。

插回实际非负 pre-color density \(j_R\) 后，目标是原 \(j_R\overline P_R\)，原 source priors 与所有真实记录保留。EIV25 的准确 overlap density 为
\(h_{j,R}=m_R E_{\overline P_R}[j_R\mid q]\)，不是 \(m_R\)，且 \(0\le h_{j,R}\le B_Rm_R\) 只给单向 cap。固定实际正质量不评估它与有符号 centered test 的相关性，也不限制 \(\mathfrak A_R\)。更不能在 D1 中将 \(j_R\) 消掉后声称已支付 selected \(J_R\)、native response 或 \(\kappa\)。

## 6. 实际读域、来源信用与执行

本轮首次可定位时钟为 13:03:18 UTC。WPV 主文 393 LF 在 13:07:07 前完整重新读入，完整 review 143 LF 在 13:07:07–13:07:12 读入。EIV 主文 324 LF 与 review 116 LF 的一次合并输出在 13:07:12 遭总输出预算裁剪；随后主文按 1–165、166–324 全部重新显示，完成于 13:07:24 前，review 再完整 1–116 显示，完成于 13:10:29 前。没有以被裁剪的片段代替全读。

GM 主文 201 LF 在 13:10:29–13:11:28 完整重读，matching review 114 LF 在 13:12:51 前完整重读。六件本轮实际完整读域共 1,291 个不同 LF。13:13:46 前自写 uv 对六源五项字节身份重新核对，均与旧固定 canonical 身份相同。三份旧本人来源账只用 rg 读取返回的来源身份、canonical cut、旧读域、角色与历史定位行，不称本轮全文重读这些账。精确返回行号与六源身份列于本包 freeze。

WPV 来源作者为 peer 3.3.3 的 root 与 selected，原完整审者为 main_frontier_audit；EIV 来源 sole author 为 peer selected、审者为 source_response_route；GM 来源作者为 transport_review、审者为 new_unit_intake。这里的 peer root 不是我方 parent。三份旧审各自的 stated-scope PASS 只作为来源状态，本轮新增祖先票和候选票均为零。作者主文 pending 语句是历史，未被改写。

本人旧 MWA/ICT/RGT/RRC/BCO/RPC 作者或共作者、AGO/RADM/AFN 完整审者角色仍按原对象保留；这些身份不使本记录成为独立票。Parent 正安排另一作者未来的历史质量/attachment 候选；本轮只收到存在与日后送审状态，没有接触其未冻结正文或公式，不将本文与它协作形成。未读取该候选目录。

本轮没有新远端请求；六源是此前经 GitHub connector 在各自不可变 cut 取得、已核 canonical 的本地原字节副本，不能称当前 main 最新审计。只进行了自写文本/路径/UTF-8/hash 元数据和普通文本显示。数学程序、CAS、枚举、模拟、received-helper 内容读取/执行/import、Git CLI、远端写入、同行/旧冻结修改均为零。

除了上述已完整恢复的显示裁剪，一次窄文件名搜索未匹配后扩大了文件名模式；没有源正文丢失或源身份不匹配。本文未复现旧来源作者/审者的程序、深层阅读或执行行为，不作全库优先权或数学不可能性断言。记录全文自读、最终 freeze 和守卫只在实际完成后报告。
