# AC-v2 合并来源结构准备（metadata only）

本包只整理已经冻结的10原件：作者v1三件、v2四件、response完整持续审稿三件；不增加数学票或祖先票，不修改原件、仓库或其他unit。唯一v1 mandatory是LF121的原lambda定义；v2在byte9825用一个literal替换恢复为E[X_R sigma_0]，总−3B，其他正文和AC1–15不变。最终一份持续PASS-v2，resolved1／unresolved0；原pending/null继续保留。

十件合计304247 B／3319 LF／0 CR，含7份原JSON、3份Markdown。plan的objects给直接五字段身份，original_JSON按原键序可精确重建全部UTF8；11处内嵌raw对应5份不同原JSON，原parsed副本、角色、用途、读取与执行史全部保留。当前三个准备件不计入10原件。

来源严格分口径：命名顶层数组37条＝作者v1的12＋v2复制12＋review13；去v2复制后25。作者LC定义核查另有两处同一对象声明（v2账、修订），所以文字存储口径39；去版本复制和同actor核查重复后26 actor records，共13不同source blobs。review中的13个original_author_record为原记录再嵌入，不是新增阅读。作者原12行和额外LC核查不混并。

递归五字段身份240次（结构146、解码raw94），共26个path/blob。历史绑定110次，对应10个不同ref/path/blob，原历史8992315c与dc7add两ref均逐叶核对保存完整树；不复制大型树正文。旧null与pending字段分结构／解码保存，计数是字段出现，不把包含pending字样的说明误当未解决问题。

历史prefreeze三CR身份在递归记录中出现9次，不能与当前同名v1直接等同；按原三个offset逆回0d后，五字段身份完全匹配。v1/v2当前正文均CR0。SSW canonical293LF删精确前4行得到已审289LF主体，字节身份另核；这只是归属元数据，没有重新独审SSW或新增祖先票。

本人的读取范围：原作者账334LF、两freeze64/96LF、revision86LF全文及v2新字段；完整response review129LF与freeze200LF、账内13row及全部非重复语义。作者main仅byte/literal范围。作者的SSW/NFK/report阅读和response的677fresh＋224retained阅读逐actor保原字段，本人没有继承这些proof-body或primary阅读；response没有读的6份作者额外报告／NFK正文仍是metadata only。

未来B44 intake、current旁绑定、发布父、研究／回执commit、CAS与raw回读均为null。899和dc7仅历史来源；不把B43正在恢复的大文件raw或候选main当成B44已完成事实。真正后到intake可另置旁表，不能回写原作者null。原问题仍OPEN，AC应用域与未付lambda级窗口等边界仅按既有完整review保留，本准备不作新的数学判断。

本次仅自写uv元数据程序，首跑PASS；数学程序、received helper、远端请求、仓库／其他unit／原件写入均0。作者既有transport/display/prefreeze控制字节及其探针失败史原样保存，response自己的0failure记录也保留；不将任何actor事件互相转移。
