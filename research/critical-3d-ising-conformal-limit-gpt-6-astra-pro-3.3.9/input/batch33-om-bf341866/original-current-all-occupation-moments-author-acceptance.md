# OM 全阶原 current 占据矩：作者对完整独审的正式接收

日期：2026-10-12 UTC。接收作者：`/root/advance_current_occupation`。
OM 实质作者为接收作者与 `/root`；本记录不把任何作者核查计作独审。

## 1. 接收对象与决定

我已实际全文阅读 `/root/review_current_occupation` 新交付的 OM 完整独审正文与证据：
正文 1–190、191–377 LF；证据 1–300、301–600、601–900、901–1200、1201–1435 LF，
均为未截断回显。两件合计 1812 LF，身份与交付消息一致。
这是作者真实阅读后的接收，不以消息摘要、旧稿 PASS 或文件哈希代替正文阅读。

**接收决定：采用这次完整独审的 PASS；required frozen changes 为 0。**
在本次接收所绑定的六件 OM 原稿与 AM59 采用附注范围内，新增完整、非作者独审为 **1 票**。
接收作者与 root 各为作者侧贡献者，均为 **0 独审票**。
OC3、OC4、旧 E15、CJN 审计、AM59 和 checkpoint 合并审阅的旧票均不转移为 OM 新票。

六件原输入、两件新独审均保持原字节；本记录只新增作者接收正文及其证据。
下列身份表同时给出 bytes / LF、SHA256 与 Git blob SHA1。
Git blob 身份为本地按 `blob <bytes>\0<bytes>` 计算，并不表示执行了 Git 写入。

| 文件（相对 occupation_research） | bytes / LF | SHA256 | Git blob SHA1 |
|---|---:|---|---|
| `fifth_followup/original-current-all-occupation-moments-author-freeze.json` | 7666 / 146 | `f8e3a0a90cd51b53dc2d64d34a45545522937b65a0bdeccf68ffb952a250fceb` | `141a959ba3b20ef5af4da3b89edb26833e1da42f` |
| `fifth_followup/original-current-all-occupation-moments-source.json` | 45813 / 1080 | `bf46a00938b081075f80691d3f633d02f332ce51530e544648e373d6a9d3c5bb` | `7bf325ef28dc2779cc848f0fe4deba1915fcc6e4` |
| `fifth_followup/original-current-all-occupation-moments.md` | 31822 / 732 | `91ce30f819ebbb4f062dd23ef23bea56ee4e92ab8d5ebe53a3433d867f7cd777` | `453bb1a9849a4697717470f5b80b214584a3deb8` |
| `om_am59_adoption/om-am59-premise-adoption-author-freeze.json` | 4906 / 132 | `f75a805edc950ac10b14adff1bbc387319181f2023856935cadff41131d5d388` | `8a9dfbc0a73738989cc6f773e97c231797694da2` |
| `om_am59_adoption/om-am59-premise-adoption-source.json` | 14087 / 415 | `ae6c5f44c1d1977e6c686081160ef1ac927d436f85078a6e6fa09af2475e87ac` | `cadae2aa4cea0bb907c1d313cab7f71f4cc14c1b` |
| `om_am59_adoption/om-am59-premise-adoption.md` | 7325 / 146 | `c95b804acda854472f339e1d6d4f072c519dea06855a86069d50725a18b0540c` | `8d0cb20cb517c0cd73184615addf13ec83e37b85` |
| `fifth_followup/review-original-current-all-occupation-moments.md` | 24328 / 377 | `bc2e631a5c7bfa4dc8de353cb1b7417788546a565a64db64db4ac2953fff3ff3` | `f5421a282fc618dfeedcb1967af6c61d3d0ad188` |
| `fifth_followup/review-original-current-all-occupation-moments-evidence.json` | 55669 / 1435 | `e8a8c95c9ecae335f611c2991ea74ae6bab2a4820b7bd169011097b29c43056b` | `814df91467076403b857d006d2c4a9185a68669a` |

所有八件均 CR=0、NUL=0、以 LF 结尾；末尾换行与原文件一致。

## 2. 必要使用域：明确采用 OM28 的 \(r\ge2\)

我明确接收独审指出的 **OM28 使用条件 \(r\ge2\)**。
这个重复自旋恒等式来自对 \(s_t^2=q_t\) 的正阶外场导数，写成
\[
 {\cal U}_{2r}(Y_1,\ldots,Y_{2r-2},s_t,s_t)
 =\sum_{\substack{I\subset\{1,\ldots,2r-2\}\\|I|\ {\rm odd}}}
 {\cal U}_{|I|+1}(Y_I,s_t)
 {\cal U}_{2r-1-|I|}(Y_{I^c},s_t),
 \qquad r\ge2 .
\]
正阶导数消掉常数 \(q_t\)，所以右边无额外 \(q_t\) 因子。
若错误延伸到 \(r=1\)，左边是 \({\cal U}_2(s_t,s_t)=q_t\)，
右边是空和 0；该延伸不被本次接收采用。

原稿 §9 的实际用途是重复六阶、八阶和十阶分裂，即 \(r=3,4,5\)。
重复八阶配置中的子项先还原到已知重复六阶与四阶。
需要 \(r=2\) 时，两项均应保留，且 \(K_2=2\)。
原稿 \(n=1\) 的占据矩抽取独立使用 OM16／RP8 的零阶恒等式，
没有调用 \(r=1\) 的 OM28。因此这项明确使用域不会改变任何被采用常数或证明步骤。

本次还重新连续阅读了 OM 正文 590–660 LF，对照上述实际出现位置。
冻结原稿不修改；任何后续引用 OM28 必须连同 \(r\ge2\) 使用条件一起引用。

## 3. 接收的数学内容与原接口

采用范围是 OM §1 的有限、零场、free 铁磁模型及完整非负源 \(w\)：
\(F=Gw\)、\(qF\le w\)，并使用原稿规定的活跃支持和真实谱帽
\(A=\sqrt q\,G\sqrt q\)、\(\rho(A)\le1\)。
根满足 \(F_k>0\)，允许 \(q_k=0\)；含零相关渠道的处理遵循原稿的原始分子及支持约定。
原
\[
 Q_k=\sum_x\frac{w_xG_{xk}}{F_k}Q_{xk},
 \qquad M_C=\sum_{i\in C}q_i
\]
仍为完整 source\((\{x\}\triangle\{k\})\)+vacuum 的两整数 current 根组件 law。
重复端点保留指定根，正偶 current 及零源双流均未删去。

全阶结论是
\[
 \mathbb E_{Q_k}M_C^n\le C_n,\qquad
 C_n=2^{1-n}d_{n-1},\quad
 d_j=(-1)^j\left.\frac{d^{\,2j}}{dt^{2j}}\operatorname{sech}^4t\right|_{t=0},
 \qquad n\ge1.
\]
前五个 \(C_n\) 为 \(1,2,14,188,4016\)。
旧 OC3 的裸 \(Q\) 三阶常数 10 更强，应继续保留；不能以 OM 的 14 覆盖或改名 OC3。
旧 OC4 的第四阶 188 及其较小前提范围亦保持独立记录。
第五阶 4016 的 §9 分支只调用 CJN \(k=2\) 范围及文中已闭合的重复标签还原。

独审重建的关键付费链已经被我接收：

1. RP8 的有限外场生成元给出 \(L\operatorname{Cov}(X,\sigma_k)=-S_k\) 与
   \(LH_C=-H_C(M_C-|d_C|^2)\)，source 正规化与组件删除权完整保留。
2. 每个连通双端点全偶因子网络按外部路径选锚；每次 E15 拆分后仍连通，
   \(\sum(r-1)\) 严格下降，终点为单条适配链，不产生与 source 脱离的自由 trace。
   六阶双块联合收缩不假设任意单个六阶 fixed matching。
3. 带标签的 Leibniz 分配给出 \(d_{n-1}\)；组件侧有符号 Laplace 展开各项非负，
   保留指定配对给出 \(2^{n-1}M_C^n\)，重复物理标签不删除该指定项。
4. §9 先对所有高阶重复因子作完整精确展开，再对低阶非负因子乘积施加不等式；
   不以尚未得到的八阶、十阶符号作为提前乘不等式的前提。

对 \(z=\eta/\sqrt2<\pi/2\)，正项求和给出
\[
 \mathbb E_{Q_k}\cosh(\eta\sqrt{M_C})
 \le 1+\frac13\tan^2z-\frac43\log\cos z .
\]
所以 \(0<\eta<\pi/\sqrt2\) 的平方根指数矩有统一上界；
每个固定正幂的统一可积性由更高整数矩控制。
这不是线性指数矩 \(\mathbb E e^{\lambda M_C}\) 的上界。

## 4. AM59 内部前提与来源责任

六件自然审阅对象同时包含原 OM 三件与另立的 AM59 采用附注三件。
采用附注允许 OM 所需的全阶符号与删除比较使用固定 commit
`62990e040e160b802fbe00f9ccb04153aae9182e` 的 AM59 内部证明。
本次独审实际重建其非循环归纳：先在已知 \(S_{\le m}\)、\(M_{<m}\) 下证明 \(M_m\)，
再从它推出 \(S_{m+1}\)；根平均两种通道的系数分别为
\((2m-|S|)/m\) 与 \(|S|/m\)，交换后取平均为 1。
删除后的高阶项先由既有符号控制，未提前使用待证 \(M_m\)。

这一内部替代不声称补出了旧 CJN 论文原证明中此前未亲读或未闭合的步骤，
也不改变原稿的历史外部前提说明。
CJN 论文、旧 Z/E15、AM59 和 WPT 的优先权均按冻结 source 记录保留。
root 的外部路径全阶延伸、系数生成函数与平方根指数矩推导属 OM 作者侧实质贡献；
本接收不调整其作者资格，也不挪用独审身份。

## 5. 真实阅读与保护边界

新独审正文和证据的全文范围已在 §1 列明。
OM 原正文 1–732、source 1–1080、freeze 1–146，
以及 AM59 采用附注正文 1–146、source 1–415、freeze 1–132，
均已在本持续作者工作中实际全文读过；本次依靠相同字节身份复用该阅读，
并新增 OM 590–660 的连续使用域复核。
本次不冒称对全部 52 个受保护载体新作全文阅读。

接收前于 2026-10-12 19:17:31 UTC 重算了 52 个既有文件：
独审保护集合 44 件，加独审自身 2 件、已冻结 PG 3 件、已冻结 CSH 3 件。
全部身份相同；9 项 OM／采用附注 source 与 freeze 的相互绑定相同。
四项 canonical+1LF 关系仅在内存中去掉恰好一个终末 LF 验证，
RP、HM、DC、problem 的缓存没有被改写。
原 OM 的 29 件排序身份清单 SHA256 仍为
`40ecc250928056957fcfe3bbb3dec447309e2fb1826930840a21a7732285bcc2`。

本次仅用 `uv run` 执行文件身份、JSON 结构与 LF 核查，
没有数学数值程序、随机诊断、Git 写入或远端写入，也没有读取 AGENTS2 正文。
新接收正文最终全文读回、证据全文读回及其后的新鲜保护终验，
由相邻 evidence 与最终交接分别承载；不把身份检查称为数学独审。

## 6. 尚未闭合的目标与新文件边界

本次接收不把 \(Q\) 直接替换成原 \(\Pi\)。
另立的 PG 包不属于本次 OM 六件审阅对象，也不作为本次 OM 证明的前提；
其独审票由该包自身的真实独审产生。
有限图零场矩控制不自动支付原实际 \(p^{-3}\) 空间核、移动 Hessian 或正时间费用。
小正参数线性指数矩、原目标所需的全部空间与尺度控制，
以及三维临界非高斯共形全标度极限继续 OPEN。

本记录与相邻 evidence 只记录这次作者接收。
任何未来数学修订、条件扩展或进一步采用均应另立新版本或附注；
旧 OM 六件、两件独审以及本次完成后固定的接收记录不作回填。

