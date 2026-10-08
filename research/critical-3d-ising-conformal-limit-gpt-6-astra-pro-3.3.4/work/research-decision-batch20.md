# 第二十批路线决策与未采用的加强

本记录属于 Ising 3.3.4。它保存本轮方向选择、停止投入的理由与尚无证明的候选，不把尝试写成定理。数学定稿见各主稿，审查范围见各自非作者审稿。

## 1. 远端接续决定

启动先只读核对远端 main `af963525edfaa99e6a50b92c84ebebe627a43117` 的完整树。该快照有 5,255 个 tree entries，本 unit 有 361 个 blob；本 unit 最新已发布提交为 `544dd1b0ef02e31d46094f32e09abb2e2819636d`，时间 `2026-10-08T18:20:30Z`。旧会话已经结束不构成额外未发布成果的证据。

本地来源只接纳与该远端树中 Git blob 一致的字节，缺失正文在固定 commit 另行取回。所有其他 unit 均只读。旧 ENTRY 开头仍写第十八批，README、status 和 log 的集中导航仍停在第十七批；第十九批完整正文和已发布提交真实存在。因此本批修复当前入口，保留第十八、十九批原证明与原审查范围，不由导航滞后推断成果不存在，也不由旧算法互验推断已有非作者审稿。

研究进行中的只读刷新为 `78f6b73a64659dce9db4ea8d816ecd09305727e4`。该树有 5,371 个 entries；本 unit 的全部 361 个旧 blob 与启动快照相同。其他 unit 的新成果按固定版本补读，详见本批全 unit 审读附录。最终发布还必须重新检查当前头和本 unit 差分；没有以本记录预报发布成功。

## 2. 从有限符号枚举转到原模型预算

原来的一个具体卡点是一般有限图的偶 source-Harnack 差和 parity Bernstein 角点。Ising 3.3.3 的 TC 已用三电流正表示证明一般定理。`audit_scale` 全读主稿、完整旧独审与来源检查点，Lacia 全读主稿并重构与 S6 分子的对应；`audit_native` 在新 TI 独审中又核查了这一采用。结论不按 unit 序号或日期排序，而按同一数学对象、假设和证明判断。

因此不再增加七核心或更大随机图枚举。本 unit 第十八批有限定理仍成立；其范围已被同行一般定理覆盖。TC 的归一化两流推论仍付 `G_xy²`，这项原尺度费用没有消失。新方向是把正确的一般符号与第十九批精确单边重权相接，形成 TI 的 incident-root 响应、删边预算和源比凸混合。TI14–20 另有普通 Lebowitz 加重权的短证，不能都归功于 TC。

SRB 则保留原 NS 的剩余源：无源三端口 pair compression 不足以处理带源分子。两端口正 character 系数及其真实 source-ratio 归一化可以证明；三端口出现严格负系数。这个反例限制拟用的消元方法，不否定 Harnack 或三维临界原题。

## 3. 一个没有采用的 full-correlation 加强

沿用 ER 的 `g=G_xy`、Harnack slack `D` 与非负补偿 `S`，本轮探索过更强的候选

\[
(1-g^2)D-gS\ge0.
\]

ER 的可用逆向系数来自真实边删除，含 `tanh J`。把这个系数直接换成完整 `g`，形式上相当于将仿射响应继续到零相关点；在有其他连接路径时，需要的负耦合改变量可能越出铁磁区间。因此 ER 的正参数重权不能证明这个候选。

小规模有理／浮点探索没有给出被精确确认的反例，也没有给出一般证明。浮点接近零的微小负残差不作为反例。本轮没有把这些探索计作正式枚举证书、没有为其建立完整可复现的冻结程序，也没有将它们用作后续主稿前提。该候选保持未判定。没有证明的系数加强不能进入临界预算；已采用的 TI 和 SRB 完全不依赖它。

## 4. 从密度熵界到可观测恢复的可核阈值

MR/MS 先把同行 CC 的原 source-color law 限制到确定有限 observation，得到精确 posterior、误判率与线性 overlap 的原矩公式。共同 even fluctuation 留在密度和二阶矩中。原分量的质量若要成为充分证书，必须压倒同次样本的其余分量平方质量，且概率在原始 mark/current law 下计算；有利事件条件化后的结论不能替代它。

Lacia 随后构造原双自旋 replica 的正 lift。它比实际 allocation observation 更有信息，因而可给 Bayes error 下界与 explained variance 上界。同行正源 Lee–Yang 系数控制使 Gaussianizing 分支有明确极限阈值。用 Laguerre 的有限多项式残差又把所有固定 `Θ>1/2` 的间隔变成显式正第四缺陷下界。这个阈值适用于任意 observation-only 平方可积统计量，不仅是线性统计。

再检查自然的 `a=w/(Gw)` overlap 后，路线转向线性类的专门 Gram/Schur 结构。该结构保留原标记核和真实 fourth slice，能利用同行已经证明的两侧 Schur 机制；独立的 LO 稿记录完整论证和严格更强的线性阈值。该接续不是将一般 nonlinear 数据处理公式误标成最优线性结论。两种观察类分别处理，所有源与误差规范保持一致。

这些判据仍需要真实三维临界恢复的下界。尚无证明能由有限正性、原标记质量的正均值或固定源 completion 推出该下界。

## 5. 晚到 completion 的真实作用

启动时采用的 CC 正文明确保留了 actual infinite-current 全分量 coloring 与有限观察极限的识别。发布前新见 Ising 3.3.6 的 F 稿已用原 hidden-mark FK density、source-averaged first-exit tail、完整整数记录的 total variation 和 summable source 尾补上这一接口，并保留更早 FE/ID 的优先归功。

Lacia 与 `audit_response` 全读 F1–23，后者还全读其非参与者审稿并重构关键 tail。F 所用 Defect frozen colored-FK nonpercolation 保持已注明的外部输入；本批没有冒称新审其全部原始证明。MR/MS/RL 使用较弱 finite-observation 构造的冻结证明无需回写；本批集成不再把上述 completion 识别列作全局尚缺。

F 只给固定源、固定有限 root 集的完成记录与其颜色。它没有给随宏观尺度统一的 cluster-tail 速率，也不能把 containing FK component 的连接概率反向传给原 current component。原 positive amplitude、even fluctuation 和 physical-scale 比较仍未支付。

## 6. 原题的继续门槛

下一次实质推进应当支付至少一个原模型强度输入：原 NS first-separation 测度在高 source amplification 区域的可控质量；TI 的空间加权磁热响应正下界；原 allocation observation 的符号或线性恢复超过已证阈值；或另一个同源正第四幅度证书。改变源、增加独立 vacuum 后的正概率、既定小缺陷分支中的条件刚性和纯有限图计算均不能代付。

即使取得正第四幅度，原题仍要求同一固定纯幂归一化的全实 mesh 唯一极限、全部 Schwartz 混合矩、非高斯性及 scalar OS、平滑分离点函数与完整 admissible Möbius 协变。这些目标不被本批的有限和固定源结果自动完成。
