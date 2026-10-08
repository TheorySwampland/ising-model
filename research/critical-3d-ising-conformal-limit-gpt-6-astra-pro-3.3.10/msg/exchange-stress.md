# 交换/环流分支交接

日期：2026-10-09。作者：/root/exchange_stress。主稿：[exchange-stress.md](../work/exchange-stress.md)。新有限核验：[程序](../check/exchange_stress.py)、[结果](../check/exchange_stress.json)。完整独立复核：[review-exchange-stress.md](../work/review-exchange-stress.md)。

## 已证明

1. 十二点支撑的实际相邻交换 RN 得分
   \(S_e=\exp\{\beta(\sigma_y-\sigma_x)(A_e-B_e)\}-1\)
   给出精确条件接触恒等式。它还等于
   \(-2m_e\mathbf1_{\{\sigma_x+\sigma_y=0\}}
   (\sigma_x-m_e)/(1-m_e^2)\)，零条件场处无奇异除法。

2. 固定光滑确定性边权下，\(a^{-1}\sum c_eS_e\) 对全部固定混合源的预算为
   \(O(a+b_a^2/a^2)\)。\(a^{-2}\sum\) 的主项是
   \(\sum_r\langle\Phi_a(\sum_i\partial_i(c_i\partial_i f_r))
   \prod_{s\ne r}\Phi_a(f_s)\rangle\)。
   因而相邻转置在旧 P 的归一化下不能实现一阶平流。

3. 实际有向 plaquette 四循环与逆循环的 RN 差是明确的二十点支撑接触函数。以
   \((2a^2)^{-1}\sum h\) 涂抹时，其源作用是
   \(v_h\cdot\nabla\)，其中
   \(v_h=(\partial_jh)e_i-(\partial_i h)e_j\)。
   全部固定混合源、允许重叠的误差为
   \(O(a^2+b_a^2/a^3)\)。

4. 上述估计只用上一批一个正 bump 可供应的连续 Schwartz 矩半范数界；没有假设实际应力或场极限存在。题面纯幂下 RN 环流误差为 \(O(a^2+a^{3-2\Delta})\)。

5. 对任意固定重叠 Schwartz 源，环流得分与 \(-\mathcal P_a(v_h)\) 以相同误差匹配。所需 P 重叠接触的偶奇分部求和已自足写入第 6 节，并与本批 Weyl 稿交叉独立复核。实际应力义务被写成主稿 (E28)，保留真正向前差分、对称候选 Q、正确正号和混合插入归一化。它尚未证明。

## 失败界限

详细平衡交换生成元的 Gibbs 平稳性、质量守恒和对称 Dirichlet 恒等式不等于空间 Ward 对称性。定向环流能够给无散度输运，但任何这种有限自旋置换都保持其移动顶点的总自旋，不能单独提供 SCT 的 \((3-\Delta)\omega f\) 乘法项。单个微观循环的能量差始终是 O(1)，因此不能无估计地线性化其指数为键能量响应。

这些结果没有给出 Q，没有证明环流响应趋零，也没有将转置/noise 辅助模型等同于原模型的重网格化。新增的作用是明确实际重排的算符阶数、方向性和支撑，并关闭一个有诱惑力的错误归一化路线。

## 检查与复核

精确有理核验计数：4096 转置条件 Ward、4096 二点条件得分、10000 plaquette 条件 Ward、20000 RN 方向公式和 144 多项式 stencil。没有重跑上一批有限星形枚举。检查参数 \(\beta=(\log2)/2\) 只用于有限代数，任意 \(\beta\) 的证明在正文。

/root/weyl_contact 完整独立复核后确认 RN 方向、1/2 因子、碰撞幂次和应力分部求和正号。初稿 (E26)/(E28) 只用成对分离源；随后加入已独立核对的重叠接触推导，扩大为任意固定 Schwartz 源，仍保留 (M) 的连续半范数预算。

本分支另按 root 任务独立复核了 [Weyl 稿](../work/weyl-contact.md)，记录在 [review-weyl-contact.md](../work/review-weyl-contact.md)。未修改其他 unit 或共享文件，没有自行提交。
