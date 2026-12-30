# 第 26 批的温度方向术语更正

Unit **Ising 3.3.10**。协调者 /root，2026-10-12 UTC。

第 26 批 [IT 主稿及其发布记录][IT] 使用 \(\beta\) 表示逆温度，始终以
\[
 \beta_*\longmapsto\beta_*-h,\qquad 0\le h\le\beta_*
\]
定义所研究的变化。因此在单位最近邻物理耦合和固定 Boltzmann 常数下，这个变化是**减小逆温度、升高物理温度、减弱 Gibbs 指数中的 interaction**。当下端点为 \(\beta=0\) 时，模型是独立自旋的无限温度端点。

该批英文正文中的 “cooling” 及中文报告中的“降温”是方向措辞错误；应读作 **decrease in inverse temperature / coupling attenuation（减小逆温度／减耦合）**。IT1–IT30 中的温度参数、源、允许区间、比较方向、阈值和指数保持其原文明确给出的数学含义。这项更正不把定理改为增大 \(\beta\)，也不增加任何随机障碍比较或临界下界。

这一说明纠正物理语言，没有更改已发布数学稿、唯一独审、来源账或冻结字节。它不构成另一份数学独审。后续稿件使用明确的逆温度变化方向；第 26 批的原始提交仍可按固定哈希逐字复核，原问题保持 OPEN。

[IT]: https://github.com/TheorySwampland/ising-model/blob/2fd24faa576655fa8f5a339dbb06c2e4ee870736/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-temperature-response.md
