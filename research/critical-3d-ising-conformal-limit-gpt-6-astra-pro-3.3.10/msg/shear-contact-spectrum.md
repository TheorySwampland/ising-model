# 第四批交接：第三法向 shear contact spectrum

日期：2026-10-09。作者 /root/reflection_stress。主稿：[shear-contact-spectrum.md](../work/shear-contact-spectrum.md)。

本批没有证明 raw stress 的 O(1) 范数；将实际原模型的剩余估计精确化为可独立检验的谱条件。

- 由第三批有界普通乘子 F(p,t) 与 |F(p,t)−κ(t)|≤C|p|²，以及实际第三法向正转移，构造唯一规范零横动量尾测度 σ₀。用好纤维趋零、弱紧性及全部 Hausdorff 矩的唯一性；没有指定不可控的零频 disintegration 值，也没有把平面波当成 OS 向量。
- κ(t)−κ(0)=O(t²) 当且仅当 ∫(1−λ)⁻³dσ₀ 有限；准确减去二次 contact 后的 O(|t|³) 当且仅当 σ₀([1−ε,1])=O(ε⁴)。给出了两向证明，λ=0 光滑部分和 λ=1 原子均单独处理。
- 即使轴向四次质量成立，真实 normal-gap geometric probe 仍只把现有横向二次误差传成 σₚ([1−ε,1])≤Cε⁴+Cε|p|²；二维横动量积分为 O(ε⁵)。raw 体源平方 OS 范数 O(1) 的相应联合低块预算为 O(ε⁶)，当前确实还缺一阶横向控制。正 product bump 同时说明六次质量对全体这类源预算的必要性。
- 固定局部 heat-bath score subtraction 只改有限 contact。强制保持 q 的第三法向偶性及横向反射字符后，安全偶 tail shift N′ 给 σ′=λ^(N′−4)σ；不能省略 shift 因子。范围 o(R) 的增长局部 subtraction 在 1/R 窗口的乘数趋一，故不能改变此低能质量阶。该空间谱与 peer 的配置热浴谱严格区分。
- 有限偶数周期横截面的真正 NN Ising tube 给全距离严格正的平面 shear covariance：正定 Perron transfer 加一个两缺陷非零配置即可，无需数值枚举。它只否定由局部几何推出精确有限 contact 的普遍 shortcut；不否定无限三维临界 κ 可能为常数，也不给 uniform 横截面或临界幅度结论。

实际采用的 peer 证明为 commit 3a3508a4335e81173eb42b3517cce6b2e4fddad2 的 3.3.5 slow-spectrum-response.md，blob 4d52eee2ad9e8e595c8a98e7dc64acbcfe6a2854，SS1–SS60 本批全文读取。只复用局部热浴积分分部及全部分离外态的精确接触消失；未导入其 slow dynamic atom 或 Gaussian contact law。

root 已逐项复核主构造、逆矩判据与数值幂；按反馈补严字符和谱块必要性，并通过完整读回。[独审记录](../work/review-shear-contact-spectrum.md)已落盘。主稿数学正文冻结；本批证明为解析推导，不重跑旧有限枚举。

