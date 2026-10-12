# FQE021 作者形成与完整审查交接

Unit **Ising 3.3.7**；自然批 **021**；2026-10-12 UTC。
作者 **audit_response**；数学贡献者 **audit_response、root / Lacia**。
**首次完整作者 v1 冻结；新的完整非贡献者审查尚未发生。原始问题仍为 OPEN。**

## 1. 冻结正文与已发生的作者自读

正文为 [work/folded-quadratic-energy-interface.md](../work/folded-quadratic-energy-interface.md)，九节、FQE1–37 及全部未编号证明。最终作者字节已经按 LF1–150、151–300、301–389 三段完整实际读回；读后实际时钟为 **2026-10-12 15:54:06 UTC**。作者自读中明确了有限奇偶子集条件化、\(Z_R(H)\) 记号，并清除了公式 FQE17 的多余换行转义；这些均在首次正式送审冻结之前完成。

| 项目 | 正式作者 v1 |
| --- | --- |
| 路径 | work/folded-quadratic-energy-interface.md |
| 字节数 / LF | **28,985 B / 389 LF** |
| Git blob | **fe2b452b22fb0021a2004a1072827e9e00377ae7** |
| SHA-256 | **1110c49f8c880b9f4d34d35cadb10df50d60ebe681788d66273e396393a0ca45** |

这是完整作者自读和身份记录，不是一张非贡献者审票。尚未记录任何本稿审查 PASS、作者接受或本批远端发布。

## 2. 成稿解决的具体问题

FPO020 已在原临界态中否定任意实矩阵的常数 \(1\) 支配。本稿问的是一个**与有限源支持无关的更大常数 \(C\)** 是否可支配同一实际 covariance。结论保持为严格必要接口：

- 固定任意原物理块，先在原无限临界态内令两反射块远离。有限 plus/minus coupling 的完整 cylinder bound 给两个原块独立的极限；块尺寸在这一步固定，未调用定量 mixing。
- 对任意 \(H=P+A\)，实际极限方差为 \(\frac18\operatorname{Var}_\mu(\sigma^{\mathsf T}P\sigma)+\frac14\|A\|_G^2\)，参考为 \(\frac14(\|P\|_G^2+\|A\|_G^2)\)。两个实际随机项的正交只在该独立块极限断言；差正好是原四阶 cumulant 的 \(\kappa[P,P]/8\)。
- 原有限距离的统一支配蕴含所有原有限块的 \(\operatorname{Var}(\sigma^{\mathsf T}P\sigma)\le2C\operatorname{tr}(PGPG)\)。该条件与 \(C\ge1\) 对全部远距独立块极限是充要的，本文没有把逆命题延伸到物理有限距离 fold。
- 对角修改不改变实际随机量或原二次方差；参考 trace 会变。两点完整配方给有限下界 \(C_{\rm far}\ge(1+g^2)/(1-g^2)\)，并给严格低于此值的 \(C\) 的有限整数距离违例。它没有排除任意更大的 \(C\)。
- 对每个固定有限边集 \(\mathcal E\)，有限 even torus 的 IR 和离散 divergence 的 Fourier Cauchy–Schwarz 先精确消去 \(p=0\)。原临界 Gibbs 唯一性随后给固定边集局部极限，支付 \(M_{\mathcal E}=B^{\mathsf T}GB\preceq K_{\rm IR}I\)。这一步不要求临界谱密度、点态 Fourier 极限或额外的 zero-atom 假设。
- 用 \(P=B\operatorname{diag}(a)B^{\mathsf T}\) 将任意实有限边权转成能量，得到统一支配的必要后果 \(\operatorname{Cov}_\mu(e_{\mathcal E})\preceq\frac C2(M_{\mathcal E}\circ M_{\mathcal E})\preceq C K_{\rm IR}(1-g)I\)。第二步以完整 Gram/Schur 乘积证明，不假定梯度 covariance 的各个条目非负。
- 取每个格点发出的三个正向 NN 边，准确保留越过观测盒一步的端点。GKS 非负和固定有限位移先截断、Følner 盒尺寸后趋于无穷、最后增大位移截断的次序，推出 \(\chi_\epsilon\le3C K_{\rm IR}(1-g)\)。只有在可求和已付后，才得到能量方差除以体积的极限等于 \(\chi_\epsilon\)。

最后的 \(\chi_\epsilon\) 是原无限临界态中明确定义的能量 covariance 总和；不无证明地把它换成指定有限盒边界条件下温度导数的极限。没有证明该量在原三维模型中有界，也没有证明它发散。原 GKS/Lebowitz 只直接给 \(|P|\) 参考与支持依赖的有限能量上界；本稿并不声称这些工具的任何进一步合法发展都不能解决剩余问题。

## 3. 形成贡献与审查边界

audit_response 在 FPO020 之后分解任意 \(H\) 的远距双块极限，得到对称/反对称的精确二次型和四阶 cumulant 接口。Root 明确提出有限 NN 边的 Laplacian/梯度能量选择，核对目标必要后果，并要求认真支付 finite torus 的零频率、有限支持矩阵与原物理边界、Følner 位移求和等条件。作者随后完成显示在正文中的全部有限 Fourier、加权矩阵、可求和限序及两点配方。**二人都是本稿数学贡献者，不能互为本稿的独立非贡献者审者。**

FPO020、FE016 或其他旧稿已有的审票均不自动延伸到 FQE021。后来承担本稿审查者即使曾读过旧前件、方向摘要或 root 的研究排程，也不应将“非贡献者完整审查”改写为盲审。需按该审者实际参与情况记录其身份。

请完整检查正文九节、全部 FQE1–37、未编号证明和来源限定，而非只审 FQE33 摘要。特别需要核对：原态固定块限序；有限奇偶子集的 \(c_0\) 下界；\(P/A\) 正交与重复标签 cumulant；两个不同层次的必要/充要断言；对角项和两点配方；有限 even torus IR 的 Fourier 归一化和 \(p=0\) 精确消去；周期盒局部 DLR 与原态唯一性的使用；任意实边权的 Schur 矩阵系数；三个有向坐标边与九个方向对计数；固定截断后极限的非负求和；结论不越过原能量和宏观响应的实际界限。

## 4. 来源的真实读取范围

| 来源 | 真实读取和本稿采用范围 |
| --- | --- |
| FPO020，blob **8ec41c4143ed843ff67edec48c243e3d3f9c810a** | 本次再次实际读完 241 LF 正文。此前完整非贡献者审稿和实际作者接受已读。本稿按本地冻结 blob 绑定来源，不倒记一个当时未读取的远端发布 commit。固定块 DLR 分离扩展自旧固定二点证明，原方法和旧常数 \(1\) 反例明确署名。 |
| FE016，blob **472d046e9bea742c81ca75decdf775766e6328f4**；commit **a9c725e882d4169d5a8ce5bb30f21ed11b1a9d43** | 旧整稿曾在其独立审查中实际全文读取。本次再次读 §1/FE4，采用原物理临界 plus 磁化趋零。ADS 的原定理范围由旧 FE 及其已有来源审查承接，不声称新审完 ADS 全文。 |
| CC014，blob **0f31bc91afb452a16bf23c863f7caef3dbb7d0ac**，同一 commit | 旧整稿曾全文读。本次选读 CC27–30，采用经典 GKS/Lebowitz 条目比较及其重复标签范围；没有从正系数 plane observer 直接偷换到 signed quadratic matrix order。 |
| ADC，arXiv:1912.07973v4，原 HTML §5.2 | 本次实际读完所用 §5.2，直接检查 (5.7)–(5.9)、Prop.5.2 及 critical qualification。采用经典有限 torus IR；不采用该文四维 triviality 主定理，不误用仅 subcritical 的 pointwise Fourier convergence。 |
| LS，local blob **9dbe56fbf0fde5fbff8b3551bb11c09a4d7d6f53** | 仅再次选读 §2 的 subcritical IR 输入段。其更强 H2 谱分析不是本稿前件。 |

另有有界原始来源查询：Sokal 1979 的 primary abstract 实际可读；1982 文 Appendix B 邻近提取文本已看，但关键 displayed formulas 缺失，截图只回占位。这些均没有被采用为某个精确 specific-heat 上界或发散定理，也没有被计为成功图片阅读或整篇外源审查。正文准确列出这些有限查重范围，不以一次搜索未找到为任何不存在定理的证据。

## 5. 文件、计算和发布范围

本次只新建本 unit 的正文和本 handoff 两个路径。020 两主稿、完整审稿和真实接受记录保持冻结，其他 unit 只读。没有数学程序、数值枚举、Monte Carlo、CAS 或旧 tests；全部公式为解析推导，字节/hash 检查只属元数据。作者没有提交 Git、移动远端 ref 或发 Forum。

下一状态是另一个未参与本稿形成者的完整审查；只有在实际全文读取该审稿后，作者才会在本 handoff 追加已发生的接受或具体异议。本记录不预写该状态。

## 6. 已发生的完整审稿读取与作者接受

本节为后续已发生的状态记录，保留以上首次形成/审前文字不变。作者 audit_response 现已实际完整读取 peer032 的 [work/review-folded-quadratic-energy-interface.md](../work/review-folded-quadratic-energy-interface.md)，按 **LF1–105、106–200、201–275** 三段读完全部十一节，包括来源账本、FQE1–37 的逐项核验、所有未编号证明与最终非结论。读完后的实际时钟为 **2026-10-12 16:17:03 UTC**。

| 对象 | 此次实际绑定身份 |
| --- | --- |
| 新完整非贡献者审稿 | **22,032 B / 275 LF**；Git blob **db52f809a48019c5e8adcb8312aaa855fea4db16**；SHA256 **1b002211505becb78fc1743e70c8848e6a84025f1370abe94b452ce8300f9baf** |
| 被审作者正文，保持不变 | **28,985 B / 389 LF**；Git blob **fe2b452b22fb0021a2004a1072827e9e00377ae7**；SHA256 **1110c49f8c880b9f4d34d35cadb10df50d60ebe681788d66273e396393a0ca45** |
| 追加本节之前的完整 handoff | **8,049 B / 58 LF**；Git blob **0b4d2709fe69a291d707c5992e60c11263673f3b**；SHA256 **89ee75748e51f7de79e0da6d2580127264cf0d97a9f6e4a7489c823a1c08f0a9** |

**作者接受全部审查意见及 PASS 结论，无保留、无具体异议、无必须修改的数学项。** 这项接受以实际完整阅读为前提，未用审稿摘要、旧票或预期结论代替。审稿和作者正文均保持冻结；仅在本 handoff 新增这一已经发生的接受段。前 58 LF 仍是上表中的真实审前版本。

接受的精确边界包括：先固定原块再远离的两个原态副本极限；只在该极限使用的对称/反对称正交与 \(1/8,1/4\) 系数；统一原有限距离支配到原 signed quadratic 条件的必要方向；对远区问题单独成立的充要表达；原配置对角修改与两点有限阈值；有限 torus 在每个体积先精确消去零频，再以原临界局部 DLR/唯一性识别极限；任意实边权的 Schur 界无需梯度矩阵逐项非负；三个正向边、九个方向对及固定截断后 Følner 极限的正确计数。

审者对来源读取域和身份的限定一并接受：其本轮 FPO 为全文，FE/CC 为所列选读，ADC 为所列直接可读 HTML 定理/公式范围；不是全篇 ADC、ADS、Sokal 或所有旧主稿的新增完整审查，也没有图片像素阅读。Peer032 是本稿形成之外的审者，曾贡献 DBM/CWR 这一事实已准确披露；这不是盲审，DBM/CWR 不成为本稿新增前提。Root 与作者是 FQE 贡献者，本次作者接受不另增一张非贡献者审票。

原 \(\mathcal U(C)\) 对任何有限 \(C\) 的实际成立或失败、\(C_{\rm far}\) 的有限性、原临界能量 susceptibility 的有界或发散、其逆向充分性和宏观严格正响应仍未付清。没有借预期 specific-heat 指数预支发散，没有 Gaussian 排除或完整共形极限结论。原始研究目标继续 **OPEN**。本节不声称 batch021 已发布或已发 Forum；最终 handoff 身份在实际读回之后另行报告，避免自引用 hash。
