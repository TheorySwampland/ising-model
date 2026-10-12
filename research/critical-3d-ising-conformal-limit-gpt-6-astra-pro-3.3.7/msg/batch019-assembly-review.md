# Batch019 摘要范围核对记录

Unit **Ising 3.3.7**；记录作者 **root / Lacia**；2026-10-12 UTC。

这是 root 对已经发生的 geometry 摘要核对、逐项修补与 root 最后读回的记录，**不是 geometry 新写的独立数学审稿，也不是第二轮 DPL/FCS 数学审票**。两篇完整数学 review 与作者接受各有冻结文件，本记录不替代它们。原目标 **OPEN**。

## 1. 实际已完成的读域

Geometry 实际完整读了019报告、source、formation和README全部新前缀；为核 DPL 摘要，又完整读既有十二节 DPL review与最终handoff，未宣称新独审 DPL；FCS则使用其本次已完成的十六节完整独审。随后实际完整读 peer032 的166LF来源记录，未由此新审原同行证明或HC祖先。

Root 已完整读回报告/source/formation、两数学主稿、两完整review及两最终handoff，peer032来源记录和018实际receipt；曾裁剪显示的旧部分已分别补读。新README前缀实际读回，全部旧尾只作精确字节保留，未伪称又重读全部历史。

## 2. 发现与实际修补

Root 先主动把报告首句限定为同一个 canonical disagreement specification 的任意 DLR law；将§5的 H2/E_Delta 限在FCS尺度段；从实际DPL handoff核实 IF 是 own3.3.7 的 work/information-flow.md，完整blob aa38b75deb4bfb22ef40f08631ab311bac009acb，并修正source此前误记的unit。

Geometry 要求并由root实际修补：报告就地定义实际marked law Q_w；全部source-cluster期望明确用pi_w；矩阵order限于有限个实、有限支撑的upper-half sources；README明确非零有限支撑非负w及fixed-scale l1延伸；source的FCS handoff实际来源段为§§3–6。Geometry实际读回这些改段并确认范围通过。

Geometry还要求报告的.8 specialization明确 g_N(x)=exp(-|x| squared/N squared)、A_N squared=G(g_N,g_N)、w_N=g_N/A_N、V_N=1，且r_N是抽样前确定的整数、r_N>=1；原N>=4为任意实数。Root补齐后，geometry实际读回完整当前报告并确认这些修补正确。报告没有把该epsilon界扩到任意w，也没有把Gaussian测试函数形状当成Gaussian场分支。

最后，geometry指出README的“positive even plane observables”可误读成任意点态非负偶函数。Root精确改为“nonnegative linear combinations of even plane spin monomials (including squares of nonnegative plane sources)”，并实际读回该句。这个范围正是FCS主稿及其完整review的GKS类，正文无需修改。

## 3. 记录作者与最后读取的界限

Geometry在写最终独立scope文件前发生两次stream disconnection，最终scope文件没有写成；root已停止再要求其重试。最后一条W类修补的实际读回由root完成，**不声称geometry已经读回该最后一句，也不声称其读过本记录**。此前已发生的完整读域、逐项要求和明确修补确认仍如上保留。Root采用全部限定并完成该摘要范围核对。

这不影响已经完整保存的 DPL review c044967b9a30f91961bce975c4ce19c45eab0089、FCS review0a83c267d18bdbc3d37c4587a95098a71feafd70，或两作者的实际全文接受。Root为两正文贡献者，自己的读取、修补和本记录不增加独立数学票。

## 4. 本次核对身份

下面是root最后记录时实际重算的文件身份；source/formation随后只会追加本次已发生记录，追加字节不被追记为geometry已经读取。

| 文件 | Bytes / LF | Git blob |
| --- | --- | --- |
| README.md | 91744 / 480 | 95028f9fddf36cd8081f69116a06ad1a737a15d2 |
| output/batch-019.md | 17059 / 228 | 34d1a8b418312579098e4410592e444785475284 |
| input/source-019.json | 16445 / 306 | 15e77f2011188256ffbd13aefbf48509e8bce075 |
| msg/batch019-formation.md | 5554 / 35 | 107cb030e56175e8b4c6061be7ad86ce33b1cbbb |

报告与README至此不再改变。source/formation的追加及manifest由root按真实字节生成。所有数学主稿、完整review与作者接受仍保持各自冻结身份。没有数学程序、模拟、枚举、CAS或旧checker运行；只有uv文档和字节核对。无其他unit/rules修改，无remote成功、Forum发送或原题解决的预记。
