# ============================================
# 节点类型：SC（直线剧情）
# 文件名：SC01_02_yeyao_request.rpy
# 章节：共通线 · 第1章 · 第2场 · 叶遥求助
# ----- 上下文 -----
# 上一节点：SC01_01_intro
# 下一节点：SC01_03_jinrongxuan
# 路线：共通线
# ----- 资源 -----
# 出场角色：林阙、叶遥
# 主要场景：事务所·办公室（下午）
# 涉及 CG：CG01_03_yeyao_first_visit
# 涉及 BGM：BM00_office_day, BM00_yy_theme
# 涉及独白：MN01_05_yeyao_request
# ----- 元数据 -----
# 文本量预估：约 4000 字
# 玩家好感度变化：yy_affection +1
# 推理判定：无（仅线索收集）
# 作者：[项目策划]
# 最后修改：2026-XX-XX
# ============================================

label SC01_02_yeyao_request:

    play ambient "audio/ambience/AM00_street_day.ogg" fadein 2.0
    play music "audio/bgm/BM00_office_day.ogg" fadein 1.5

    scene bg office_day with TR00_dissolve_slow
    show mc neutral at center
    pause 1.0

    "下午三点二十分，林阙在档案室里。"
    "他在整理上周一个学生家长付的二十灵币——为查一个根本不存在的失踪案。"
    "钱已经退回去了，但档案要做完，因为那位母亲哭着求他不要让那张纸消失。"

    pause 0.5

    mc_mono "重明市的母亲都很迷信纸。"
    mc_mono "纸是会被人看见的。"
    mc_mono "纸是不会自己飞走的。"
    mc_mono "他们觉得，至少纸会留下来。"

    pause 1.0

    play sound "audio/se/SE00_footsteps_stair.ogg"

    "楼下传来脚步声。"
    "脚步声很轻，每一步都像是在确认楼梯能不能踩。"
    "上到第五级时停了一下，第八级时又停了一下。"

    pause 0.5

    mc_mono "新客户。"
    mc_mono "如果是熟客，会一口气走上来。"
    mc_mono "如果是修士，脚步会很重。"
    mc_mono "如果是巡察部的，他们会大声敲门。"

    pause 0.8

    mc_mono "这位客户——是一个第一次走上来、并且没钱的凡人。"

    pause 1.0

    play sound "audio/se/SE00_door_knock_soft.ogg"
    pause 0.3
    play sound "audio/se/SE00_door_knock_soft.ogg"

    "敲门声。"
    "三下，第三下比前两下轻一点——犹豫。"

    pause 0.5

    mc "进来。"

    pause 0.8

    play sound "audio/se/SE00_door_open.ogg"
    pause 0.3

    # ==== 叶遥首次出现 ====
    scene cg yeyao_first_visit with TR00_dissolve_slow
    play music "audio/bgm/BM00_yy_theme.ogg" fadein 2.0

    # 解锁 CG
    $ persistent.cg_unlocked.add("CG01_03_yeyao_first_visit")

    pause 2.5

    "门开了。"
    "门口站着一个二十出头的女孩。"
    "马尾，白色衬衫上有一块洗不掉的油渍，手里攥着一只布钱包，钱包的拉链没拉。"
    "她的眼睛是浅棕色的——林阙第一次注意到一个人的眼睛是因为它的颜色，而不是因为它在看他。"

    pause 1.5

    yy "请问……您是夜城所的所长？"

    pause 0.8

    mc "嗯。"

    yy "我能……进来说话吗？"

    mc "进来吧，关上门。"

    pause 1.0

    play sound "audio/se/SE00_door_close.ogg"

    scene bg office_day with TR00_dissolve
    show mc neutral at right
    show yy neutral at left with TR00_dissolve

    pause 1.0

    "她坐在沙发上。"
    "坐的时候，她的膝盖紧紧地并拢，背挺得很直，像在面试。"
    "她的手依然攥着那只布钱包。"

    pause 1.0

    mc "你叫什么名字？"

    show yy serious

    yy "叶遥。"

    mc "工作？"

    yy "凌霄高中食堂的厨房杂工。"

    show mc thinking

    mc_mono "凌霄高中。"
    mc_mono "重明市最贵的高中之一。"
    mc_mono "时薪二十灵币，一周六天。"

    pause 0.5

    mc "你想找的人是？"

    show yy sad
    show mc neutral

    pause 1.0

    yy "我妹妹。"
    yy "她叫叶岑。"
    yy "十八岁。"

    show yy cry

    yy "她已经三个礼拜没回家了。"

    pause 1.5

    show mc serious

    mc "派出所立案了吗？"

    show yy sad

    yy "不立。"
    yy "他们说……凡人女孩自己离家出走，不算失踪。"

    pause 0.5

    yy "我去过青霞高中，她以前的学校。"
    yy "他们说没有这位毕业生的去向跟踪服务。"

    yy "我去过她现在工作的美容院——"
    yy "美容院老板说，他也想找她，因为她带着一瓶他们最贵的产品跑了。"

    pause 1.0

    show mc thinking

    mc_mono "美容院。"
    mc_mono "南门街的美容院最近三年遍地开花。"

    pause 0.5

    mc "美容院叫什么？"

    show yy neutral

    yy "南门街七十三号，'锦容轩'。"

    pause 0.3

    show mc serious

    mc "她带跑的那瓶产品叫什么？"

    pause 0.8

    show yy sad

    yy "她带的那瓶产品……"

    pause 0.5

    play sound "audio/se/SE00_heart_beat.ogg" volume 0.6

    yy "叫——幻容粉。"

    pause 1.5

    show mc surprise

    "林阙的手停了一下。"

    pause 0.5

    show mc serious

    mc_mono "幻容粉。"
    mc_mono "三个月前，他在夜市夜报上写过一篇匿名专栏，写过这个东西。"
    mc_mono "那篇专栏发表的第二周，编辑就被青原集团约谈了。"
    mc_mono "从那之后，'幻容粉'三个字就再没在重明市的任何媒体上出现过。"

    pause 1.0

    show mc thinking

    mc "你妹妹用幻容粉用了多久？"

    show yy neutral

    yy "我也不知道……"
    yy "我发现的时候，已经是她辞职那天。"
    yy "她回家收拾行李，桌上放着一个粉色的小盒子。"

    pause 0.5

    # ==== 关键线索：盒子是粉色 ====
    $ clue_box_was_pink = True

    "{i}{color=#FFD700}【线索收集】叶岑桌上的盒子是粉色（叶遥确认）{/color}{/i}"
    pause 1.0

    show yy sad

    yy "我问她那是什么，她说——"

    pause 0.5

    yy "她说她'终于'找到了一个修士男朋友。"
    yy "她说她要去赴一个'高级双修宴会'。"
    yy "她说……以后她不用再回家了，她'飞起来了'。"

    pause 1.5

    yy "那天之后，她再没回家。"

    pause 2.0

    show mc serious

    mc_mono "高级双修宴会。"
    mc_mono "粉色盒子。"
    mc_mono "幻容粉。"
    mc_mono "三个礼拜没回家。"

    pause 0.5

    mc_mono "这条线，他三个月前就拼了一半。"
    mc_mono "拼到一半就被掐断了。"
    mc_mono "他以为这条线已经凉了——"

    pause 0.8

    mc_mono "原来只是在等下一个上门的客户。"

    pause 1.5

    show mc neutral

    mc "费用，"
    mc "你能拿出多少？"

    pause 0.5

    "叶遥把那只布钱包打开。"
    "她把里面所有的钱倒在沙发上。"

    pause 0.8

    show yy cry

    yy "八十灵币。"
    yy "我所有的积蓄。"

    pause 0.5

    yy "我知道这个钱不够请侦探，"
    yy "但是……"

    show yy sad

    yy "派出所不立案，学校不管，美容院也不管……"
    yy "我妈两年前就走了，我爸三年前就没了。"
    yy "叶岑是我唯一的人。"

    pause 1.0

    yy "求您。"
    yy "求您先收下这八十灵币。"
    yy "找到她之后，我用我下个月工资再补——"

    pause 1.0

    show mc neutral

    mc "够了。"

    pause 0.8

    show yy surprise

    mc "八十灵币够了。"

    pause 0.3

    show mc smile

    mc "你下个月工资留着自己吃饭。"

    pause 0.8

    "叶遥的眼泪掉得更厉害了。"
    "但她笑了一下。"
    "笑的时候，她左边脸颊出现一个酒窝。"

    pause 1.5

    # ==== 好感度变化 ====
    $ yy_affection += 1

    show yy shy

    yy "谢谢您……"

    pause 1.0

    show mc serious

    mc "先别谢。"
    mc "我现在收钱不代表我能找到她。"
    mc "我只能保证我会去找。"

    pause 0.5

    mc "你妹妹的照片，有没有？"

    show yy neutral

    "叶遥从布钱包的最底层，掏出一张已经被翻得起毛的照片。"

    pause 0.5

    show doc missing_photo at truecenter with TR00_dissolve
    pause 2.5
    hide doc with TR00_dissolve

    "照片上是一个十六七岁的女孩，扎着两个小辫子。"
    "笑得很灿烂——但林阙一眼看出来，这张照片至少是两年前的。"

    pause 0.8

    mc_mono "现在的叶岑——已经不是这张照片上的人了。"

    pause 1.5

    show mc neutral

    mc "照片我留着。"
    mc "下午我会去一趟锦容轩，今晚之前给你回话。"

    mc "你回去等。"
    mc "如果今晚有人来问你妹妹的事——"

    show mc serious

    mc "不要开门。"
    mc "不要回话。"
    mc "假装家里没人。"

    pause 0.8

    show yy surprise

    yy "为什么……？"

    pause 0.5

    show mc neutral

    mc "因为，"
    mc "如果你妹妹真的'飞起来了'，"
    mc "那么有人会来确认你不会去找她。"

    pause 1.5

    show yy serious

    yy "好。"
    yy "我不开门。"

    show yy neutral

    yy "我可以走了吗？"

    mc "去吧。"

    pause 0.5

    "叶遥站起来，转身往门口走。"
    "走到门口，她回过头。"

    show yy shy

    yy "所长——"

    mc "嗯？"

    yy "您……您是修士吗？"

    pause 1.0

    show mc smile

    mc "不是。"
    mc "我连灵根都没有。"

    pause 0.8

    show yy surprise

    "叶遥呆了一下。"
    "然后她笑了。"

    pause 0.5

    show yy smile

    yy "那真的太好了。"

    mc "为什么？"

    yy "因为……"
    yy "我妹妹就是相信了一个修士才不见的。"
    yy "我现在不太敢相信修士。"

    pause 1.5

    "她转身，下楼。"

    pause 1.0

    play sound "audio/se/SE00_door_close.ogg"

    hide yy with TR00_dissolve
    pause 0.5


    # ==== 林阙独自一人 ====
    show mc serious at center

    "林阙在沙发上坐了很久。"
    "他没动那八十灵币。"
    "他没动那张照片。"

    pause 1.0

    mc_mono "三个月前，他拼到一半的那条线——"
    mc_mono "美容院推销幻容粉。"
    mc_mono "婚介所介绍修士。"
    mc_mono "双修宴会失联。"
    mc_mono "之后——空白。"

    pause 0.5

    mc_mono "今天，第一个不愿意相信"飞起来了"的人，"
    mc_mono "走上了夜城所的二楼。"

    pause 1.5

    mc_mono "她付了八十灵币。"
    mc_mono "买了重明市三个月里第一个真正的线索。"

    pause 1.5

    mc_mono "便宜得可怕。"

    pause 2.0

    show mc serious

    "林阙把照片折好，放进风衣内袋。"
    "他把那八十灵币——叶遥的全部积蓄——"
    "原封不动地放进了抽屉最底层。"

    pause 1.0

    mc_mono "等找到她妹妹再说。"
    mc_mono "如果找不到——这八十灵币要还回去。"

    pause 1.5

    hide mc
    show mc coat serious at center with TR00_dissolve

    "他穿上风衣。"
    "下午四点零五分。"
    "他锁上门。"

    pause 0.8

    play sound "audio/se/SE00_door_lock.ogg"

    "他往南门街七十三号——锦容轩——走。"

    pause 1.5

    stop music fadeout 1.5
    stop ambient fadeout 2.0

    scene black with TR00_fade_long
    pause 2.0

    # ==== 节点结尾：跳转下一节点 ====
    jump SC01_03_jinrongxuan
