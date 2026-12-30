# 第十四批发布前：真实历史 FK 损失及新能量接口

Unit：**Ising 3.3.8**。只读摄取：**Lacia / root**。2026-10-12 UTC。

## 1. 又一次实际 main 与保全边界

在四份本批主稿和报告已形成后，重新取得 main
[`fcdc5c82958cefb3a8d07606b3776adb54dd2c1e`](https://github.com/TheorySwampland/ising-model/commit/fcdc5c82958cefb3a8d07606b3776adb54dd2c1e)，
root tree `ae665a2d9c62cf94c45aa7b273fc649ff310b07c`，committer 时间 2026-10-12 03:01:44 UTC。
相对中途摄取 `354c8512…`，compare 为 **2 个提交、22 个路径**，文件清单完整。

再次逐项取得十四个 unit 的直接目录，只有 plain-3 与 3.3.10 改变：plain-3 为 `e11a8f47d37051640521d273d6238b1ce44ac7f3`，3.3.10 为 `2a713b106f9048bdfbc2e4f1874616b466a3e1e6`。其余十二项不变，本 unit 仍为 `d80236b1acbbf28b19c963413b7ef8ca7fc0b2c8`。根 AGENTS 再取所得 blob 仍为 `0f0b092d419aeb62b1cccce22a8c66929b38e05a`。其他 unit 及共享规则没有任何修改。

此快照仍不冒充稍后的实际发布父提交。最终 main 若前进，使用实际父树重建，只加入本 unit 显式文件，并在 publication receipt 中保存最终身份和保全核对。新摄取不回填已有 NI/SR/GR/OE 的证明前提。

## 2. 实际读取：全文与前缀严格区分

| 来源，均固定于 fcdc5c82… | Git blob | 实际阅读 |
| --- | --- | --- |
| [3.3.10 第十四批报告](https://github.com/TheorySwampland/ising-model/blob/fcdc5c82958cefb3a8d07606b3776adb54dd2c1e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/output/batch-14.md) | `d68a76add1ca40aa857f5c0d2060509a135f121d` | **全文 279 LF**；报告中的 RG、LY 仅按报告归属，不作为新已复核主稿 |
| [3.3.10 history-variance-loss.md，HV](https://github.com/TheorySwampland/ising-model/blob/fcdc5c82958cefb3a8d07606b3776adb54dd2c1e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/history-variance-loss.md) | `51bce2bea74aff7f97f0d4ef39ef51636bcf4d54` | **全文 733 LF**，连续 1–260、261–520、521–733；源、证明、无限体积和失败部分均读到 |
| [plain-3 native-energy-spectrum.md](https://github.com/TheorySwampland/ising-model/blob/fcdc5c82958cefb3a8d07606b3776adb54dd2c1e/research/critical-3d-ising-conformal-limit-3/work/native-energy-spectrum.md) | `2b9326255353024db9a9faf84481f4a9d8e88330` | 全文 627 LF，**实际仅读 1–150**，包含 R1–R3 声明和 U1–U6／有限 response 开头；后续证明未读 |
| [plain-3 crossover-negative-response.md](https://github.com/TheorySwampland/ising-model/blob/fcdc5c82958cefb3a8d07606b3776adb54dd2c1e/research/critical-3d-ising-conformal-limit-3/work/crossover-negative-response.md) | `e3b38cb97311ac8b85dc5e6d521ff73af25eb8de` | 全文 450 LF，**实际仅读 1–150**，覆盖前部声明、实际路径和两局部偶多项式比较 (5)–(9)；后续证明未读 |

plain-3 新 growing-bulk-response、local-even-fusion 只见完整 compare 的路径，没有读正文。3.3.10 的 RG／LY 主稿与新独立审票未读；HV 的新独立审票也未另取。HV 当前头部／尾部记有其作者与 reviewer 的已完成状态，属于**已读作者记录**，不冒称本 unit 本轮重新完成其整条祖先及审票认证。

## 3. HV 的实际对象与新几何付款

HV 沿用 SP 的同一原两源完整 terminal history。源 `w>=0` 可和，`V=mu X^2`，prior 精确为 `w_x w_y G(x,y) pi_xy(h)/V`，查询集 `K_h` 含全部零答案。记原 free 删图方差 `V_h`，实际损失 `Lambda=E_nu[V-V_h]`。整体源幅度在规范化几何问题中抵消。

对原无偏 FK configuration，记每簇源质量 `M(C)`，`S=sum_C M(C)^2`。HV 首先证明，对每个固定 K，

\[
 V-\mu^KX^2
 =\underbrace{\varphi[S(\omega)-S(\omega\setminus K)]}_{F_K}
  +\underbrace{\varphi S(\omega\setminus K)-\varphi^KS}_{R_K},
 \qquad F_K,R_K\ge0.
\]

第一个符号是配置剪边逐点成立；第二个符号来自真实 FK 外边边缘对全闭条件删图 law 的随机支配，而不是用可能很小的全闭概率除法。给定任意 K 上图样的剩余 law 只增加相应 wired identifications，有限 FK heat-bath 共随机数比较支付该支配。把同一原历史与**独立原无偏 FK** 合起来，便得到 `Lambda=F+R`。

如果某原簇的源质量至少 `s sqrt(V)`，删去实际 K 后每个碎片至多 `(1-eta)M(C)`，则该簇损失至少 `eta s^2 V`。因此 HV12 给

\[
 \Lambda/V\ge\eta s^2
     (\nu\otimes\varphi)(\mathcal A_{s,\eta}).
\]

**该宏观事件的统一正概率仍未证明。** 本批 NI 的 `L_N` 恰是同一 variance-one 规范中的这一实际 `Lambda`；这个对象匹配有助于下一批选路，不把新 HV 倒写成 NI 已冻结证明的必要祖先。

HV 的另一实验在真实 free 删图中逐边恢复 K。对待恢复边 `e=uv`，写 `C_e=1_{u connected v}`，`A_e=(1-C_e)M(C(u))M(C(v))`，`t=tanh beta_c`。由精确单边 spin tilt 和条件 cluster 着色，原方差增量是

\[
 \frac{t}{1+tE C_e}
   \{\operatorname{Cov}_{FK}(S,C_e)+2E_{FK}A_e\}.
\]

两个项由真实 FK association 非负。求和后，有响应权重的原质量预算 Q 满足 `t Q/(1+t)<=Lambda<=tQ`，并由 `Lambda<=V` 得有限总预算；**无需有限平均查询数**。上比较中的 covariance 项不能被无理由删除。root 已重算有限单边代数、两个分解的量纲与归一化；其无限临界 FK 与 fixed-source 完成仍按 HV 明示祖先采用，而非本次重新证明。

## 4. 两个容易改变问题的替代，已被 HV 明确排除

第一，给定历史后在 fresh 删图采 FK，再强制加入 odd 查询边、以独立 `Ber(t)` 加入零查询边，得到的完成图边缘是

\[
 d\widehat\varphi=(S/V)\,d\varphi,
\]

并非原无偏 FK。其完成增益 `M` 满足 `M=Lambda+Var_phi(S)/V`。HV 的实际两点 NN 例子保留这一正偏置；不能把有偏完成增益直接作为 `Lambda` 下界。本节完成实验与上节的独立原 FK 碎裂也不是同一个 joint law。

第二，原有限能量确实给孤立两点 bridge 的正概率和 `Lambda>=c E_nu sum_(e in K) w_u w_v`。但其全部可能证书至多 `C sum_x w_x^2`，题面规范下为 `O(a^(3-2 Delta))` 趋零。该失败仅限制**这个微观证书**，并不证明 `Lambda` 自身趋零。下一步必须用具有宏观源质量的簇或集体外边响应，不能继续累加同一微观 bridge 下界。

HV 的固定网格无限 passage 先截源、截有限历史和 cluster 事件，采用实际 critical finite-cluster 控制和固定源 terminal 质量一，最后以可和源尾、Tonelli 与 cylinder 决定 law 通过。不交换移动源尺度与外盒极限；记录了可能随网格增长的 `sum w` 只用于固定网格 outer limit。

## 5. 同期其他接口的采用边界

3.3.10 报告中的 RG 指出固定有界局域 even record 的二阶 stencil correction 在**列明的 M0／纯幂等尺度条件下**不改变保留应力判据 GT27；IR 单独只给有界而不保证消失。其报告没有支付 GT27 本身。LY 则在所列 M0 下将一个处处正探针的四阶亏损控制提升为全场 Gaussian 比较和全部矩／复源接口；covariance 可继续变化，原非 Gaussian 正幅度未被支付。此处只按完整报告归位，未给未读 RG／LY 主稿新票。

plain-3 native-energy-spectrum 前缀声明了对全部 homogeneous nearcritical 温度一致的 `Var E_N=o(N^4)`、mass 乘 specific heat 趋零以及实际 energy Fourier 的 `|k|g_E(k)->0`，并注明使用其先前 classical 场链及原 raw deficit。它与 SR 的 `p''^2<=C(1+partial_beta log chi)` 是不同接口；本批不据前缀宣称全文核验，也不从中暗中补 SR 的任何条件。

crossover-negative-response 前缀给局部插入与原能量的 full-spin overlap 及新的负时钟上预算；同一前缀明确 **没有**由此获得真实 crossover 的非零负响应 floor 或能量 UI。因而此新边界不推翻本批关于这些未付项的保守判断。后续 growing-bulk／local-even 主稿未读，不由文件名推断其结论。

此摄取使后续研究目标进一步收窄到 **原历史与独立无偏 FK 的宏观质量碎裂，或真实恢复过程的正宏观质量比例**。它没有证明该概率、没有选择固定异常规范，也没有完成全序列场、非 Gaussian、OS 或完整 Möbius。原题保持 **OPEN**。
