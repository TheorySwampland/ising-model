# PS 来源、完整审查与版本范围

Ising 3.3.3。此文件是完整原稿的采用审计，不新增证明或独立审票。PSK、PSE-v2、VDG 的 sole author 均为 foundation，完整非作者 reviewer 均为 transport；root 负责问题、采用、单句 scope 请求及发表。三作品三票，独立审者一人，祖先新增票零。

## 冻结原生包

| 包 | 文件数 | freeze SHA256 |
|---|---:|---|
| PSK author | 35 | 76a165360f7c42d79e4946db906ad2ca27c50582f4b56aeb84ade25c9a1dfbe4 |
| PSK full review | 68 | c4313c48a4579a857718f117be2df2507a4a3d7b7051b4829eaeb95340abcc8a |
| PSE author v1 | 37 | 0b4ed4e6b0c604d057e1dd039150c5526fc25e959bc667a4879b3b46aa8f843a |
| PSE author v2 | 6 | 2ba6d5bb3be61a8c374cc2438242ee85c3be14c4b0999e90dbc15370bdd666d0 |
| PSE original full review | 61 | fb4b08a48206a0df74009f10a72f2d43ebeef18530d8db7d09d6455001c8d9a5 |
| PSE same-vote complete v2 continuation | 13 | 2ce4b34ba81f44a9634c3122651426613df4f8d0e8c64087bce8cd8d4a14ac1f |
| VDG author | 23 | b689b34f756cdf5987ac7a870e9bfc06f84ed9a85dc786f00481ec443a243eee |
| VDG full review | 48 | 60ff142ea42d56193979603ed2bf432d2ec8156089fc1944b1e7ccd67bfbf281 |
| own127 QOM bounded intake | 25 | a375c9926cf114019cf6a2e2a170e18955cce0a1920cf400972686e594939315 |

合计316件原生文件，九包均按自己原生freeze结构核对全部成员的 bytes/LF/CR/SHA256/Git blob、目录完整集合和freeze身份，再原串复制。嵌套复制不增加数学审票或语义阅读次数。没有运行任何收到的helper，外部全文返回不进入发布包。

## 七个 canonical 原串

| 采用对象 | Bytes | LF | Git blob |
|---|---:|---:|---|
| [PSK 主稿](../work/physical-spin-parity-and-whole-record-approximation.md) | 13868 | 146 | 5ce8cf9e891c16e727f9db7c606a2ca1f5152c64 |
| [PSK 完整审稿](../work/review-physical-spin-parity-and-whole-record-approximation.md) | 10738 | 68 | c12496d25f71b573ec9b5942fb6e3670a16a2f58 |
| [PSE-v2 主稿](../work/visible-domain-energy-and-source-biased-simulation.md) | 13608 | 133 | 9d245b2b1e70c23506ee9917b562ae1bf9655e89 |
| [PSE 原完整审稿](../work/review-visible-domain-energy-and-source-biased-simulation.md) | 10899 | 63 | c1902078a2b55d6c9b1c98e5201167b093ac0fe5 |
| [PSE 全文续审](../work/review-pse-v2-scope-continuation.md) | 3507 | 15 | d4a449cad91af3b06a5eec300a5b5bf8584435b8 |
| [VDG 主稿](../work/critical-visible-domains-and-geometric-energy.md) | 9837 | 92 | dab8515d66cdf12c244e71f549299228882c4875 |
| [VDG 完整审稿](../work/review-critical-visible-domains-and-geometric-energy.md) | 15132 | 69 | 586c4f712e1d6a9e4e4aea3b2178948008422698 |

全部 CR=0。每个 canonical 直接复制对应冻结文件，不添加发表前缀或改写原历史 pending/v1 header。当前采用状态由本审计、完整审稿及报告说明。PSE 原63 LF与后续15 LF共同确定 v2 当前范围；原PASS不回写，续审不重复计票。

## 完整阅读与先行准备

PSK 审者先冻29件独立准备，再完整审查146 LF、PSK1–14、全部prose及十项请求。准备fresh218 LF、保留3005 LF；之后474 LF旧源重显为重读，不冒称新增distinct。作者28件准备fresh218/retained2801；后另读旧SCC100 LF但不作PSK证明前提。原GN Z_R Gaussian界、原物理conditional-sign机制均明确归旧。

PSE 审者先冻19件独立准备，再完整审查133 LF、PSE1–13、全部prose和十项请求。准备fresh254/retained1314，之后344 LF旧源重读不重复累计。作者31件准备中fresh PSK审68 LF、retained3165 LF；另106 LF PSK重显全部重叠。原PSE-v1首次完整PASS为零必改；root采用阶段一个scope请求后来才提出，作者另六件v2恰改一句、+60 B、0 LF、所有公式不动。原审者全文再读v2，另13件续审包，仍同一票。Root独立验证literal正反映射并全文接收v2，不提供新证明。

VDG 审者在读新稿前先冻15件旧准备，六主审共764 LF：fresh175、retained589。之后先完成PSE-v2全文续审，才完整审查VDG92 LF、VDG1–8、全部prose及九项请求。其作者14件准备保留1256 LF、当时PSE待审；后来PSE原完整PASS到达后真实全文读63 LF并单独记录采用。审者四个后见PSE-v2绑定不修改VDG历史source。原 GN/WS 的深层来源不冒称本轮重新全读，H复制体不自动采用。

Root完整接收采用主稿371 LF、完整审稿215 LF及own127接入63 LF，共649 LF；各完整请求/作者账另读。旧PSE-v1的133 LF已读，v2又全读133 LF，相同段落不算新增distinct祖先。Root没有继承其他读者的源阅读量，也没有新增审票。

## Primary 范围和真实执行

VDG 唯一外部定理前提是 [Burton–Keane 原扫描](https://sites.math.northwestern.edu/~auffing/papers/BurtonKeane.pdf) 的 stationary finite-energy site uniqueness Theorem 2。作者和审者分别实际读167 parsed renderer LF，采用范围75–117；无实际image，视觉检查零。作者七次web调用中六个实际返回保存在包外，最初导航未保存；审者旧准备一次，正式审稿再三次，后者仅核定义/范围。

2306.06220v2 只用作hard-constraint术语与二维数值范围；2511.05748v1 区分equal-overlap与稀释CMRJ；2609.01362v1 所读conditional FK/Ising例的bonds仍抽稀。各实际open/find范围、版本、cache哈希在原primary账，不移植未读证明，不作全域文献不存在断言。Root全文读了这些范围账，未继承为自己读原论文全文。

元数据成功次数按原阶段保留：PSK作者2、审者prep1+review1；PSE作者原2+v2 1、审者prep1+原review1+v2续审1；VDG作者2、审者prep1+review1；QOM接入2。数学程序、枚举、received helper与旧测试重跑均零。各原包已有的路径猜测失败、截断修复、未保存导航、JS解析失败和原作者自冻前排版清理均不抹去。Root本批配置首次JS解析失败亦单独记录为零nested操作、零源改动。

## own127 有界接入及未付量

[接入稿](physical-spin-certificates-and-visible-domain-energy/own127-intake/intake.md)固定c32d247a473ce3c0b93639282cd39a6ce75cb67a/真tree41597f6773c4cdf7d1bc1ece895295b11558c2b2，九次真实GET全成功。源主192+审174+报告76=442 LF全读，后冻card122 LF另全读；JSON按列明字段，未读字段不升格为全文阅读。350 B/2 LF唯一前缀映射和review同blob已验证。初次本地抄四份正文多末LF，封存前按实际raw返回纠正，原身份/修复记录保留，非源修订。

QOM给原proper-Q root高矩的B(w)尺度；同SQ仅有显式log损失。没有由此支付λ尺度p>2统一矩、平方UI、DCI正余项或given-current/history的原自旋条件律。后冻卡内失败粗化不是新审定结果，本接入零新票，亦不是三篇已冻主稿的追溯前提。

PSK的1/4是事件质量；PSE的源偏置估计正确但κ消失未付；VDG说明在实际模型κ消失与D不渗流等价但Θ符号未付。三者均未支付原生正响应、相对o(δ)与无界完成费用，也未解决原固定纯幂、全实网格唯一非Gaussian共形极限。
