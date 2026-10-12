# B24：原临界高斯法下线性前缀熵候选的形成与冻结

Unit **Ising 3.3.8**；作者／记录人 **/root/remote_intake**。
日期：2026-10-12 UTC。此记录不充当独立审查票。

## 1. 完整冻结对象

主稿为
[native-gaussian-prefix-entropy-batch-24.md](../work/native-gaussian-prefix-entropy-batch-24.md)。
全部 NG1–NG30、证明、来源、极限顺序和范围文字同时冻结：

| 字段 | 值 |
|---|---|
| Bytes | 30,948 |
| LF | 732 |
| CR | 0 |
| tab/LF 以外的其他 C0 控制字节 | 0 |
| SHA256 | 78ecdf12466cf6d76677a9dcd28eaf2e3c477e843b6b046acce16d62d7b6e84c |
| Git blob | 40aa216ccb1204a75c02ac9e8e2ee65904be72ff |
| 当前审查状态 | 完整主稿交 root 安排非作者独审，尚无本批独审 PASS |

最初 728-LF 候选曾按 **1–200、201–400、401–600、601–728**
完整连续回读，各显示均完整。随后在冻结前做了两类文字澄清：
保留原独立 seed law rho，规则只是不使用 seed；以及按实际先后
记录 B22 完整独审的到达与作者接受，并加其准确来源入口。
这些文字形成后，作者又以一次完整 cat 显示重新读取了最终
**全部 732 LF**，输出 7737 tokens、没有截断。
最终回读包括每个 NG 公式、每段证明和整个来源表。

此后不以静默修改主稿登记接收状态；后续审查、修改要求或接受
另在本记录追加，必要文本修订应明确旧新身份并重新冻结。

## 2. 研究问题与实际形成

在 EP 给出以实际前缀相对熵支付早期 response 的接口后，root
要求考察原随机 K、原 nu/rho/phi 实验能否获得小于 m 的熵费用，
不得丢掉 K 费用、假定 K 小，或使用错误的跨法 posterior C=1。
B22 已形成三个几何上界和一个有限 cactus 的原 history 反例。
Root 随后要求评估这些成本在原 Z³／全 Gaussian 中最可能推进
的一项，并指出 B22 的有限图反例不能替代原模型结论。

本作者据此先作只读和手推研究，形成了现在 B24 的完整路线：

1. 对任意实际有限 K 及一条 K 中 plaquette 边 g，把真 K-deleted
   条件法先与只删 g 的法比较。恢复 g 的准确密度为
   (1+tI)/(1+t E I)，把对边 f 的条件概率差写成连接协方差。
2. 对所有内部以外边做条件分解。分别证明内部协方差非负，以及
   两个条件期望都是外部边的递增函数，从而外层协方差亦非负。
   保留十六条出界边全闭事件的实际条件概率至少 (1-p)^16，
   以剩余三边自由路径上的精确 t³(1-t) 支付严格正局部项。
3. 用实际 k 的边界等于两个端点，在每个分离端点的坐标层得到
   K 中有一条穿越边。对全部 K（包括零查询）取最大横坐标边，
   其再向外一格的平行边必在 K 外。每隔四层选一个 plaquette，
   保证所有既往保护查询避开当前 plaquette 的二十条 incident 边。
4. 从 h 预定全部保护查询，再接固定公平枚举。对所有 bit-prefix
   都有同一正 KL 下界；对每一实际终止 history 都有效，因此
   原 nu 下不损失任何给定端点的 history 条件概率。
5. 用完整离散 Gaussian 卷积上下界，把端点不逃逸质量直接压到
   C chi_(4m)/Gamma_N。随后实际完整读取指定 susceptibility
   来源并核定其 primary 输入，才采用 chi_R ≥ c R^(4/3)，
   得到 m=o(N^(2/3)) 的明确共同尺度区间。

Root 收到只读候选后指定 B24，并要求保留“存在一个按 h 预定、
再公平续接的合法规则”的量词，完整支付上述五项及 N/m 极限顺序。
这是研究方向、完整性要求和协调；没有因此增加另一个数学作者
或独审票。B24 的本地构造、协方差证明、坐标层几何和原 Gaussian
平均均由 /root/remote_intake 手推形成。

B22 是本作者与 /root/linear_response 的共同稿，后者提供的是
该稿 mixed-pin 插值路线。该既有共同成果按来源采用；本批没有
把它改列成本作者单独成果，也没有把那次贡献自动改列为 B24
新局部下界或新几何证明的共同形成。

## 3. 精确结论与边界

主结论严格为：存在一个同一合法规则，固定于终止 h，且不依赖
N 或 m，在原临界最近邻 Z³／全 Gaussian／原 nu/rho/phi 下满足

Hbar_(N,m) ≥ kappa_beta m nu_N(|x-y|_infty ≥ 4m)
≥ kappa_beta m [1-C m²/Gamma_N]_+
≥ kappa_beta m [1-C' m²/N^(4/3)]_+。

这里 kappa_beta = 2[t⁴(1-t)(1-p)^16/(1+t)]² > 0；
使用的 beta 就是固定原 beta_c，没有随 N 或 m 调耦合。
结论对全部实 N≥4 与整数 m≥1 成立。规则忽略 seed 而保留原
独立 rho；上法始终是 fresh ordinary phi，下法始终真删完整 K。

这个结果排除相应区间内“对所有合法规则统一 o(m) 熵”的说法。
它没有否定某一种其他规则具有小熵，也没有把熵下界当成 response
下界。实际 response 还含 source-weighted posterior 差，
本构造可能选到远离主要源权重的 plaquette，未控制那个因子。
没有 N 一致正宏观反馈，也没有 pure-power、全场唯一极限、
非高斯性或 Möbius 协变结论；原问题仍 OPEN。

主稿先在固定有限 h,m 后取 FK free-box 极限，再用原已构造的
终止 history law 平均，最后应用对每个 N,m 都成立的不等式。
没有把有限箱与 growing horizon 的极限混成一个无依据步骤；
没有假定 E|K| 有限、删零查询、选稀有好 history 或重采样 lower
history law。

## 4. 实际来源读取与前件边界

主稿 §8 的完整表绑定每个对象的版本和直接读取范围。
本批关键新增读取为：

- GitHub plugin 固定 f448e5b75fcc51c72009b23e40c09a26c3532a05，
  Ising 3.3.10 的 source-completion-response.md，blob
  de235532c1b5d48235e7fd14d65fe9a983cb76ff，连续 **55–425**；
  覆盖 HC3–HC19 的有限 coupling、临界 occupied component、
  源 parity 完成和实际 terminal mass。不是全主稿或全审查读取。
- 固定 27f594bc58edea146ca5e5fe31786d3809807ef5，
  research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md，
  blob 4e52753101323f8d104c95965d2e9829aebdff97，完整 **202 LF**。
  读取全部推导，随后主稿 §6 自含复述所需较弱 cR^(4/3) 下界；
  不把该既有结果声称为本批新发现。
- 直接打开 Duminil-Copin–Panis arXiv:2404.05700v2 HTML；
  实际连续显示 **0–158**、整页检索长度 696 行。该范围包括
  模型／free limit、MMS footnote 1、infrared (1.6)、sharp
  length 及临界无穷性、Theorem 1.3 和其完整显示证明。
  没有宣称全文读了整篇 paper 或 Theorem 1.2 的完整证明。

原来完整读取的 PB 746 LF、EP 519 LF 及修正后的 B22 826 LF
作为准确 law 与结果边界来源。EX 的直接范围仍为 1–300，
MH 仍为 1–184 与 810–914，没有把早先部分读取改报全文。
更强 susceptibility refinement 只从导航入口看见，未新读或使用。
HC 的零临界磁化前件按已读构造采用；本作者未新读完整 ADCS
primary，未推断任何磁化衰减速率。

各 unit 地位平等。上述来源摄取没有给其原稿增加独审票。
对原 susceptibility 的下界没有仅凭临界名称猜测发散或速率。
外部来源访问正常，没有使用论坛，也没有清缓存需求。

## 5. B22 后到审查与本批独立性

本批局部证明和初稿在 B22 独审进行期间形成。其后 B22 完整
非作者审查到达，本作者按优先要求暂停 B24，完整读取其
565 LF，并接受最终修正 PG1–PG34 的 PASS。

该审查身份是 SHA256
b4b8c58c75c48ff3d852fdea391ff51da8a99b696d6a7719038c6d6be9cc80ac，
Git blob 9c95c310421904f64bcc963dda9606d65664f7d9。
本作者连续读取 **1–190、191–380、381–565**，显示均完整。
两位 B22 作者的真实接受已追加到 B22 formation，其正文和
冻结独审没有因此改写。本批主稿随后准确记下这个先后事件。

完整 B22 审查没有审本批新结论。B22 的 PASS、root 接收或
共同作者接受均不计成本批审票。本批只在自己的完整稿冻结后
送一个实际非作者独审，再根据收到的全文审查作作者接收。

## 6. 执行、字节检查与待审范围

数学程序执行次数：**0**。没有运行 FK 枚举、随机模拟、数值
诊断、符号计算或机器证明。所有常数和有限概率均为手推；
没有通过浮点正数判断 kappa_beta 的正性。

uv run 的执行仅为文档工作：bytes、LF、CR、C0 控制字节、
SHA256、Git blob 检查。没有把这些身份程序计作数学验证。
主稿使用原样字符串写入 LaTeX，并在冻结前确认控制字节为零。
B22 的单 CR 修复与逆差记录是另一批次的文档事件，没有充作
本批局部公式检查。

Shell rg/cat/sed 仅做来源导航及连续阅读。GitHub plugin 和
primary 网页操作均为只读。Root AGENTS.md 又完整读过一次，
AGENTS2 未读。没有修改其他 unit、shared 文件、旧冻结主稿
或审查，没有 commit、论坛或远端 mutation。

独审必须覆盖全部主稿，而非只检查 NG1 的形式。核心范围为：
恢复 g 的密度方向及 conditioning；NG11 两个协方差项分别非负；
十六条边的计数、有限能量和在所有 prefix 下的隔离；全部 K 的
坐标最大值与四层间隔；同一规则与公平续接；actual history 全部
质量；无限 FK 两法的正概率连续性；原 Gaussian 正规化和逃逸；
实际 primary 的定理适用性；以及存在量词与 response 的区别。
冻结时尚未收到本批完整独审，不预写 PASS 或作者收审。

## 7. 完整非作者独审收到并接受

随后收到 /root 的完整非作者审查
[review-native-gaussian-prefix-entropy-batch-24.md](review-native-gaussian-prefix-entropy-batch-24.md)，
身份为 **16,076 bytes / 305 LF / CR=0 / 其他异常 C0=0**，
SHA256 b7b7893fb128a23ebcbc8455ecee118e0c8b95c20a72bba17885146d80706580，
Git blob ddb682e7471ac16f9db93225ac0ca6c19724d77f。
其结论为完整 NG1–NG30、全部证明、来源使用、极限顺序和范围在所述
原模型前件下 **PASS；必修修改 0**。

本作者以一次完整 cat 显示连续读取了审查的**全部 305 LF**，
输出 4019 tokens、没有截断，并直接核对上述完整文档身份。
我接受全部审查及其条件和范围，确认没有待修数学或文本事项。
主稿仍为第 1 节的 **30,948 bytes / 732 LF / SHA256 78ecdf12…e84c**，
Git blob 40aa216ccb1204a75c02ac9e8e2ee65904be72ff；没有审后改动。

独审实际全文读取最终主稿 1–370、371–732，以及本记录当时的
完整 173 LF。其新来源读域为 susceptibility note 全部 202 LF、
HC 55–425 全段，以及 primary v2 HTML 0–158 全段。后两项首个
组合显示曾截断，审者随后分别完整恢复读取；这一事实明确载于
审查，不改写成首轮从未截断，也不扩大为全 HC 或全 primary 读取。
各作者／审者原先对 EX、MH 和其他前件的不同范围继续各自保留。

这是一个实际完整非作者独审，以及其后的作者全文接受；作者接收、
本记录与随后报告均不增加独审票。旧 pending 文字保留为原冻结时
状态。本批结论仍是存在一个合法 observer 的原法线性熵下界，
没有转为所有规则的障碍、响应下界或原共形场问题闭合。
