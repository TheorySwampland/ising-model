# 形变分支交接

日期：2026-10-09。主稿：[geometric-deformation.md](../work/geometric-deformation.md)。没有自行提交或论坛发帖；没有修改其他 unit 或共享文件。已完整读取本仓库 `AGENTS.md` 与本 unit 的 `ENTRY.md`、`input/problem.md`、`input/README.md`，未读取 `AGENTS2.md`。

## 已证结论

1. 有限 SCT 弦长有精确端点因子 $|g(x)-g(y)|=|x-y|\sqrt{\Omega(x)\Omega(y)}$。二次 CK 向量场的最近邻割线精确等于中点微分；原始纯边长耦合的一阶 Gibbs 源为 $k'(0)\sum_x\lambda_b(x)\mathcal E_x$，是局部热源，不能删掉。
2. 三点局部弦长比例直接读取 $\Omega(x)$，因而可定义有限 SCT 下耦合精确保持 $\beta_c$ 的几何校准。外点之间仅测距离，不添加相互作用边。
3. 若仅用 NN 弦长，incident log-length 平均为 $s=(I+P)u/2$。改用 $\widehat u=(3I-P)s/2$，精确有 $\widehat u=u-(P-I)^2u/4$，固定远离极点区域误差 $O(a^4)$。全部采样仅需半径两步。
4. 简单星形校准沿真实 SCT 的一阶耦合响应为零，二阶长度残差为均匀 $a^2|b|^2/3$；对应真实热 seagull 为 $k'(0)a^2|b|^2\mathcal E/3$。两步修正的前三阶参数响应均精确为零。有限校准误差每边 $O(a^4)$ 在固定宏观有限边支持累积为 $O(a)$，因 $|B_e|=1$ 得完整微观 law 的 TV $O(a)$；不使用临界衰减、热指数或已有指数矩结论。
5. 盒内同密度格点置换若一致以 $o(1)$ 位置误差逼近一个盒到自身的光滑 diffeomorphism，则 Riemann 和强迫后者保体积。cutoff SCT 流在内域不保体积，所以不能由这样的置换实现；定理特别限定同一有界盒，避免无限格远处前像填孔的漏洞。

## 未闭合条件

几何 law 与原 law 的 TV 接近只比较相同自旋标签。移动网格场在原 law 下是 $\Phi_a(U_gf)$，而均匀网格场是 $\Phi_a(f)$。两者相等没有被证明。精确的一阶 moving-source identity 给出原模型仍待控制的

$$
\mathcal D_{a,b}(\mathbf f)=\sum_r\mathbb E_c\left[
\Phi_a\big((v_b\cdot\nabla+2(3-\Delta)b\cdot x)f_r\big)
\prod_{s\ne r}\Phi_a(f_s)\right].
$$

要得到 SCT Ward 仍须证明此量趋零。这个目标与既有源输运残差的目标相同；本稿没有把重写后的定义声称为新动力学估计。固定纯幂、全网格/全矩极限、非高斯性与完整 OS 条件也没有由本文建立。

## 实际核验

已运行 `uv run --no-project python research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/check/geometric_deformation.py`，退出码 0，输出保存在 [geometric_deformation.json](../check/geometric_deformation.json)。仅标准库整数/Fraction；无浮点近似、无新增依赖。

核验包含：28 个有限弦长恒等式、8 个 SCT 群复合、24 个三点尺度尺、24 条边的独立几何形式级数至四阶、20 个低阶多项式在8点的差分，以及八自旋自由立方体 256 配置的独立配分和级数。后者验证简单校准的非零热响应和修正校准的前三阶消去，并保留第四阶非零响应。使用 $\beta_0=(\log2)/2$，不代表临界温度。

## 来源边界

只读基线 `b8490728fd7e6368fde0f9ba0a750b19ee18b92c`。读取 peer `ward-bridge.md`、`lattice-ward-route.md`、`anisotropic-response.md`、`thermal-trace-response.md` 与 `virial-source-audit.md` 作对照。本文主命题均自行推导，未采用临界曲面可微性、非零应力匹配、红外严格改进、virial 排除或 DTW operator matching。主稿第 9 节给固定提交链接和实际采用范围。

root 已完整读主稿并复核 G4/G12/G16/G21/G26/G28 逻辑；其指出 G2 的排字问题已修正。后续按 root 分工独立审查特殊共形通量稿，另存 review 文件。
