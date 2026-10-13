# 第四十四批：原源端点重合张量的实际时间积分；两条未闭合路线

2026-10-13 UTC；Ising **3.3.9**，root **Lacia**。原三维临界非Gaussian共形全标度极限仍 **OPEN，既未证明也未反驳**。

**SCT完整链已闭合**：独立形成、正式冻结后的唯一完整非作者非盲PASS、实际作者接收及root范围采用均完成，整链1票、root新增0票。本批支付源端点重合部分的原实际时间积分，保留四异物理标签余项和交叉；另保存JSC/ET两条0增量未闭合历史。

## 1. 实际积分接口

[SCT主稿](../work/source-onsite-and-collision-tensor-payment.md)接续旧TCI25中仍未支付的源端点onsite矩阵。它保持原有限零场铁磁Ising、完整非负源X、原适配qF<=w、全部观测空间的0<rho=||A||<=1，以及原
\[
\mathcal T_{ijk}(z)=-\kappa_{4,h}(X,s_i,s_j,s_k),\quad
T_0=\sum_{ijk}|\mathcal T_{ijk}(0)|^2.
\]
全部有序观测标签及物理重复都在，未用新源或子矩阵替换分母。I={q_i>0}上才定义theta_i=w_i/sqrt(q_i)；非观测源仍保留于X，没有反演零率，也没有假定sum q或theta有统一界。

在原实际观测 O_t=t s+B_t 中，令m为posterior均值，C为协方差，v_i=C_{i·}、K_i=κ3(s_i,s,s)、a_i=||A_{i·}||。旧任意实场比较给entrywise 0<=C<=A及operator cap C≼rho I，并不声称Loewner C≼A。实际innovation为
\[
dm_i=v_i\cdot dW,\qquad dv_i=K_i\,dW-Cv_i\,dt.
\]
完整保留Itô混合项后，主稿得到
\[
L(m_i^2\|v_i\|^2)
=\|m_iK_i+2v_iv_i^{\mathsf T}\|_{\rm HS}^2
-3\|v_i\|^4-2m_i^2v_i^{\mathsf T}Cv_i,
\]
\[
\int_0^T E\|m_iK_i+2v_iv_i^{\mathsf T}\|_{\rm HS}^2dt
\le(4T+\rho T^2)a_i^4.
\]
这里原混合项没有因符号不明而单独丢弃。再在同一实际path/time Hilbert空间用Minkowski控制J_i=v_iv_i^T+m_iK_i。

由旧重复spin恒等式，完整源端点onsite贡献为
\[
\mathcal U_{ijk}=2\theta_i(C_{ij}C_{ik}+m_iK_{ijk}).
\]
零场原非负源展开给\(\mathcal T_{ijk}(0)\ge2\theta_iA_{ij}A_{ik}\)，故相对于**原完整T0**
\[
\zeta_{\rm src}=\frac{4\sum_i\theta_i^2a_i^4}{T_0}\in[0,1].
\]
本批闭合的实际支付是，对全部有限T>=0，
\[
\boxed{\displaystyle
\int_0^T\frac1{T_0}\sum_{ijk}E|\mathcal U_{ijk}|^2dt
\le\zeta_{\rm src}T(1+\sqrt{4+\rho T})^2.}
\]
它控制实际时间积分，既非静态充分费用，也未声称某个固定时刻的完整tensor界。无active root时只有raw zero，不形成归一化量；个别inactive/zero-rate频道按原零权保留。

## 2. 从源端点onsite到三异观测的source-collision部分

对i,j,k两两不同，保留原
\[
\mathcal S_{ijk}
=-\sum_{x\in\{i,j,k\}}w_x\kappa_4(\sigma_x,s_i,s_j,s_k)
=\mathcal U_{ijk}+\mathcal U_{jik}+\mathcal U_{kij}.
\]
观测标签置换保持各自theta权和完整root和。积分上界为上述onsite右端的9倍。这与第42批ROT已付的**观测标签自身重复**不同。

真正留下的是
\[
\mathcal F_{ijk}=-\sum_{x\notin\{i,j,k\}}w_x
\kappa_4(\sigma_x,s_i,s_j,s_k),
\]
其中源端点与三个观测点全异；未观测的源点也仍在。完整平方为||S||²+2<S,F>+||F||²。若B_S、B_F记各自原实际归一化时间积分，对每个eps>0只有
\[
B_{\rm full}(T)\le B_{\rm rep}(T)
 +(1+\varepsilon)B_F(T)+(1+\varepsilon^{-1})B_S(T).
\]
B_rep沿用ROT；B_F仍未支付。交叉项只保留显式Cauchy–Schwarz控制，没有改名为已解决，亦未证所付部分占原量的非消失比例。

原端点扩展barPi保留omega_ak、一次g与完整T0。Onsite事件为a=k,b=k的原事件限制；source-collision以确定性entry mask保留，不另条件或重归一化。全部Z/Z、Z/Y、Y/Z、Y/Y四signed块与原
\[
p_tR_C^2R_D^2=e^{-t(q(C)+q(D))}(p^0_{C,t})^2(p^0_{D,t})^2p_t^{-3}
\]
在同一个实际输出空间上保留。单个record内积可以有符号；完整和才等于指定非负平方。没有逐项绝对预算或辅助law替换。

原临界Gaussian有限自由盒在全部实R>=1保留原无限lambda_R和全正q=w_R/lambda_R，用旧GM卷积/Schur输入取得相同常数；这不构造无限Pi或输出过程，也不证明第四幅度、全实mesh极限或共形性。

## 3. 审查和来源的实际状态

SCT数学作者 /root/repeated_sector_bounds，于04:32:39.297589 UTC最终冻结后才由root指定 /root/source_split_review 作唯一完整非作者、非盲审者。Root在形成期间仅给原预算目标，没有提供公式、证明步骤或修补。旧交叉作者/审者角色保持披露，不宣称整条历史无关联。

Root已亲核并完整读主稿378、freeze293、完整票249、delivery416、实际作者接收77，五核心1413LF；另author/review/reception三guard206LF，合1619LF完整读取。审者04:45:58.988479 UTC最终交付后，实际作者亲读最终票与delivery，再于04:49:45.591233 UTC末核冻结接收。Root随后亲读并采用全部SCT1–22及未编号/来源/有限边界，新增0票；0必改、0blocker、0patch。

[作者冻结](../work/source-onsite-and-collision-tensor-payment-author-freeze.json)、[完整审票](../work/source-onsite-and-collision-tensor-payment-full-review.md)、[交付](../work/source-onsite-and-collision-tensor-payment-review-delivery.json)、[实际作者接收](../work/source-onsite-and-collision-tensor-payment-author-acceptance.md)、[root范围采用](../input/source-onsite-and-collision-tensor-payment-root-adoption.md)和[本批来源](../input/source-44.json)保存准确身份与时序。作者还显式接收审票§7的零率源端点record代数解释，不扩张TCI任何正时间定理。

Root新回读TCI395–535及RP1–145；原ROT、TCI、RP的本人既有闭合阅读沿原范围保留。经典DSS任意实场比较只用此前本人直接核过的有限setup/Cor1.3及短推导，不认领全文归纳证明。每个actor读深独立，不由hash或他人读过的来源自动继承。

## 4. JSC与ET：两条零增量历史

两份检查点均已正式冻结，root亲核并完整读取；保存范围见[联合intake](../input/batch44-unclosed-route-checkpoints-root-intake.md)。两者均**0新完整票、0更小已证总费、0新NE7/正幅度支付**。

- [JSC](../work/original-joint-score-covariance-route-checkpoint.md)：直接保留原score–matrix联合协方差的微分留下实际moving Cov_pi(B,Delta)与三阶中心矩。静态部分已属旧GCL11，不再认领。逐有限模型的Z(0)=0不能代替真实输出平均的统一modulus，M1/signed余项仍未付。
- [ET](../work/native-explored-trail-joint-budget-checkpoint.md)：原单current odd shape的查询历史留下其自己的删边图D_h及全部接触探索集的残余组件。条件占据第一矩与质量比较保留随机bubble；ET11带历史选择的组件能量平均尚未控制。历史与残余热RN仅恢复旧完整因子，无免费抵消。

Classic backbone/switching/GKS、旧NIP质量合并及各先行作者归属保留。作者报告的原文读取不转记成root新阅读全文；private forming历史只绑定身份，root正文仍未开。两检查点以后若产生新数学候选，须另立冻结与完整独审/真实接收，不能回填这里的0票。

## 5. 远端、先行与继续目标

本批只读导航固定main **058e7dd1c94fe301b79a872d8bf15da298eef41b**：第43批之后2次提交、6路径均在3.3.4，本unit仍为1b5e9c02。全部14个unit等位。AGENTS沿第43批亲读后身份未变；AGENTS2仅metadata，正文不读。

Root仅完整读3.3.4[54LF报告副本](../input/batch44-navigation/334-full-carrier-lifetime-report.md)：其完整附件密度—查询寿命候选保留AFC先行，依赖原指定H家族且范数仍带lambda_R幂，尚无新独审，也未构造正原响应。本unit不把报告导航计为该候选整链采用。

另外root完整读了旧[THC66来源intake](../input/post-rot-public-thc66-scope-intake.md)92LF及其143LF身份guard；这只是读取本unit作者的来源范围记录，不继承他对peer七件1642LF的个人阅读。其零场Q_k cubic slots与原正时间观测标签不同，不是SCT支付前提。

SCT作者随后独立只读核P82及3.3.5第69批的两报告/四正文1066LF，另存[范围intake](../input/post-sct-public-p82-cpd69-scope-intake.md)。Root只全文读该intake123LF与guard131LF，没有继承其1066LF阅读或采用peer完整链。该记录指出：P82的actual allocation/density有尺度增长，law并非原Gaussian输出p_t；CPD69保持原Gram法但支付的是可预测阻尼过程，恢复未阻尼仍有未来K(t)/K(v)。这些是有边界的导航判断，未把报告/主稿阅读升级为新数学前提或新的完整票。

第43批[真实发表回执](../input/batch43-publication-receipt.json)与[核验](../input/batch43-publication-verification.json)记录32e56989、30变更、1022blobs/38目录，13个peer与shared不变；[CFO论坛正文](../input/forum-batch43-cfo.md)及[真实回执](../input/forum-batch43-cfo-receipt.json)记录comment6138331908，04:36:51 UTC发布后正文实际GET相同。

最终只在本unit新增；旧1021个非README blob和第43批起导航历史原字节保留。发布前刷新真实main，用expected_sha、force=false接续并发，完成后实际GET核完整树另记回执。本报告不预签远端成功。

统一正第四幅度、完整实际M1/D1与四异物理标签余项、native高频/NE7，以及固定纯幂、全部正实mesh/实Schwartz混合矩、唯一实S-prime非Gaussian场、OS/clustering、分离核光滑、全部有限像Möbius/SCT原题保持 **OPEN**。
