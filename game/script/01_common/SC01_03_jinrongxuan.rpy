# ============================================
# 节点类型：SC（直线剧情）
# 文件名：SC01_03_jinrongxuan.rpy
# 章节：共通线 · 第1章 · 第3场 · 锦容轩调查
# ----- 上下文 -----
# 上一节点：SC01_02_yeyao_request
# 下一节点：SC01_04_marriage_agency
# 路线：共通线
# ----- 资源 -----
# 出场角色：林阙、锦容轩老板娘
# 主要场景：南门街、锦容轩美容院
# 涉及 BGM：BM00_investigation, BM00_tension
# ----- 元数据 -----
# 文本量预估：约 3000 字
# 玩家好感度变化：（无）
# 推理判定：无（仅线索收集）
# 线索收集：clue_yecen_left_time, clue_salon_owner_lying, clue_huanrongfen_box_color
# 作者：[项目策划]
# 最后修改：2026-XX-XX
# ============================================

label SC01_03_jinrongxuan:

    # ==== 南门街 · 下午四点 ====
    play ambient "audio/ambience/AM00_street_day.ogg" fadein 2.0
    play music "audio/bgm/BM00_investigation.ogg" fadein 1.5

    scene bg nanmen_day with TR00_dissolve_slow
    pause 1.5

    "南门街七十三号在街尾。"
    "锦容轩——三个金色的字立在一栋三层小楼的顶上。"
    "招牌是新刷的，但底下的墙已经有点脱漆。"

    show mc coat serious at center
    pause 0.5

    mc_mono "凡人女孩开美容院的地方，都长这样。"
    mc_mono "门面光鲜，但出不起重新粉刷的钱。"

    pause 1.0

    "他推门进去。"

    play sound "audio/se/SE00_door_chime.ogg"

    # ==== 锦容轩内部 ====
    scene bg salon_day with TR00_dissolve
    show mc coat neutral at center
    pause 1.0

    "锦容轩内部比外面看起来体面一点。"
    "墙是淡粉色的。"
    "三排化妆台，每张前面都有一面看起来很贵的镜子。"
    "店内没有客人。"
    "只有一个看起来五十岁、烫着卷发的女人坐在收银台后看灵能屏。"

    pause 1.0

    "看见林阙进来，女人抬起头。"
    "她的眼神在林阙身上停了零点五秒——"
    "这种零点五秒，是美容院老板娘判断"这个客人有没有钱"的标准时长。"

    show mc thinking

    mc_mono "她已经判断完了。"
    mc_mono "她判断我没钱。"

    pause 0.5

    show mc neutral

    salon_owner "先生，我们这里只接待女客户。"

    pause 0.5

    mc "我不是来做美容的。"
    mc "我是来找一个学徒。"
    mc "她叫叶岑。"

    pause 1.0

    "老板娘的眼神变了。"
    "变得很微妙——"
    "不是惊讶，不是慌张，是一种"又来一个"的疲惫。"

    salon_owner "您是她姐姐请来的？"

    mc "嗯。"

    salon_owner "侦探？"

    mc "嗯。"

    pause 0.5

    "老板娘叹了口气。"
    "她从抽屉里拿出一支烟，在烟盒上敲了敲，但没点。"

    salon_owner "我已经跟她姐姐说过——她带跑了我们最贵的产品。"
    salon_owner "我才是真正的受害人。"

    pause 0.5

    mc "什么产品？"

    salon_owner "幻容粉。"
    salon_owner "一瓶八千灵币。"

    pause 0.5

    show mc serious

    mc_mono "八千灵币。"
    mc_mono "一个食堂厨房杂工的姐姐——她妹妹偷了一瓶八千灵币的产品。"
    mc_mono "如果是真偷，老板娘第一时间会报警，不会等三周。"
    mc_mono "如果不是真偷——"
    mc_mono "那她为什么要这么说？"

    pause 1.0

    mc "我可以看一下她的工作记录吗？"

    salon_owner "记录？"

    mc "考勤、薪资、客户接待记录。"

    pause 0.5

    "老板娘犹豫了一下。"
    "然后她从抽屉里拿出一本薄薄的本子，翻到中间。"

    salon_owner "她在我们这里干了三个月。"
    salon_owner "前两个月没出问题。"
    salon_owner "第三个月开始，她每天下班晚上都不回家——"
    salon_owner "她说她去赴约。"

    pause 0.5

    mc "赴谁的约？"

    salon_owner "她不告诉我。"

    pause 0.3

    salon_owner "但我知道是哪一类。"

    pause 0.8

    salon_owner "您懂的。"

    pause 1.0

    show mc thinking

    mc_mono "美容院的学徒晚上不回家——重明市的人都知道是什么意思。"

    pause 1.0

    show mc neutral

    mc "最后一次见到她，是什么时候？"

    pause 0.5

    salon_owner "三个礼拜前。"
    salon_owner "周五晚上。"
    salon_owner "她下班的时候，化了一个我从来没见过的妆。"

    salon_owner "她跟我说——"

    pause 0.5

    salon_owner "'老板，我今晚不回来了。我可能再也不回来了。'"

    pause 0.5

    salon_owner "然后她就走了。"
    salon_owner "走的时候，她带走了一瓶幻容粉。"

    pause 1.0

    # ==== 关键线索 1：叶岑离开时间 ====
    $ clue_yecen_left_time = True

    "{i}{color=#FFD700}【线索收集】叶岑三周前周五晚离开，去赴"再也不回来"的约{/color}{/i}"
    pause 1.0

    show mc serious

    mc_mono "她带了一瓶。"
    mc_mono "如果她真的"飞起来了"赴双修宴会——"
    mc_mono "她不需要带"一瓶"回去。"
    mc_mono "她带"一瓶"——意味着她准备用很多次。"
    mc_mono "意味着她去的，不是双修宴会。"
    mc_mono "是——某个她需要持续显出灵根光晕的地方。"

    pause 1.0

    show mc neutral

    mc "你卖给她那瓶幻容粉了？"

    pause 0.3

    "老板娘的眼神又微妙了一下。"

    salon_owner "她……带走了。"

    mc "带走和卖给她，不是一回事。"

    salon_owner "她付了钱。"

    mc "付了多少？"

    pause 0.5

    "老板娘没回答。"

    pause 0.5

    mc "八千灵币？"

    salon_owner "……"

    mc "一个时薪二十灵币的学徒，怎么付得起八千灵币？"

    pause 1.0

    "老板娘沉默了。"

    pause 0.5

    mc "或者，"

    show mc serious

    mc "她没付钱。"
    mc "那瓶幻容粉，是你"送"她的。"

    pause 0.8

    "老板娘的脸色明显变了。"

    pause 1.0

    salon_owner "侦探先生——"
    salon_owner "您还是不要管这件事。"

    salon_owner "她姐姐付您多少钱？"
    salon_owner "我加倍——"
    salon_owner "不，我十倍。"

    pause 0.5

    salon_owner "您回去，告诉她姐姐，她妹妹"飞起来了"。"
    salon_owner "结案。"

    pause 1.5

    # ==== 关键线索 2：老板娘试图收买 ====
    $ clue_salon_owner_lying = True

    "{i}{color=#FFD700}【线索收集】锦容轩老板娘试图收买林阙——她在隐瞒重要情报{/color}{/i}"
    pause 1.0

    show mc neutral

    mc "你给我十倍报酬，"
    mc "意味着这件事远不止八千灵币。"

    mc "我接你的钱，叶遥的妹妹就回不来了。"
    mc "我不接——我会查到底。"

    pause 0.8

    mc "你选。"

    pause 1.5

    salon_owner "您不知道您在跟什么作对。"

    mc "我知道。"
    mc "我跟它们作对了三年。"

    pause 1.5

    "老板娘看了林阙很久。"
    "她最后只是叹了口气。"

    salon_owner "您走吧。"
    salon_owner "我什么都不会再说。"

    pause 0.5

    mc "我再问一个问题。"

    salon_owner "……"

    mc "她带走的那瓶幻容粉——盒子是什么颜色？"

    pause 1.0

    "老板娘愣了一下。"

    salon_owner "粉色。"
    salon_owner "我们所有的盒子都是粉色的。"

    pause 0.5

    show mc serious

    mc "你们这里所有的幻容粉盒子，都是粉色？"

    salon_owner "嗯。"

    mc "包括给VIP客户的？"

    pause 1.0

    "老板娘僵了一下。"

    salon_owner "VIP……"
    salon_owner "VIP的是别的颜色。"

    mc "什么颜色？"

    pause 1.0

    salon_owner "金色。"

    pause 0.5

    show mc thinking

    mc_mono "金色。"

    pause 1.0

    mc "你们的VIP，是什么级别才有资格用金色盒子？"

    salon_owner "至少是筑基修士。"
    salon_owner "或者——跟筑基修士有"长期关系"的凡人女性。"

    pause 1.5

    show mc serious

    mc "叶岑桌上的那个盒子，"
    mc "如果是粉色——她还在普通客户阶段。"
    mc "如果是金色——她已经被某个筑基修士长期收下。"

    mc "你来告诉我——"
    mc "她带走的那瓶，到底是粉色还是金色？"

    pause 1.5

    salon_owner "您回去问她姐姐。"
    salon_owner "她姐姐如果亲眼见过她妹妹桌上的盒子——"
    salon_owner "她姐姐自己会知道。"

    pause 1.0

    # ==== 关键线索 3：盒子颜色分级 ====
    $ clue_huanrongfen_box_color = True

    "{i}{color=#FFD700}【线索收集】幻容粉盒子分等级：粉色（普通）、金色（VIP·已被修士长期收下）{/color}{/i}"
    pause 1.0

    show mc neutral

    mc "好。"
    mc "谢谢。"

    pause 0.5

    "林阙转身，往店外走。"
    "走到门口，他停下来。"

    show mc serious

    mc "再问一句——"
    mc "你最近三年，送出去多少瓶幻容粉？"

    pause 1.5

    "老板娘没回答。"

    pause 0.5

    mc "二十瓶？三十瓶？五十瓶？"

    pause 1.5

    "老板娘抬起头，看着林阙。"

    salon_owner "您出去之后，请把门关上。"
    salon_owner "外面风大。"

    pause 1.5


    # ==== 林阙离开 ====
    play sound "audio/se/SE00_door_chime.ogg"

    scene bg nanmen_day with TR00_dissolve
    show mc coat serious at center

    pause 1.0

    stop music fadeout 1.5
    play music "audio/bgm/BM00_tension.ogg" fadein 1.5

    mc_mono "她没回答。"
    mc_mono "因为答案不是二十、三十、五十。"
    mc_mono "答案是——数不清。"

    pause 1.5

    mc_mono "锦容轩开了三年。"
    mc_mono "她送出去的幻容粉，可能比她卖出去的还要多。"
    mc_mono "她送给"想要飞起来"的女孩。"
    mc_mono "她用幻容粉换走的，是这些女孩的"未来"。"

    pause 1.0

    mc_mono "但她不是真正的受益者。"
    mc_mono "她只是一个分销商。"
    mc_mono "她拿一份小小的提成。"
    mc_mono "她的提成大到能开一家美容院，"
    mc_mono "但小到她不敢真正知道——"
    mc_mono "那些"飞起来"的女孩，到底飞到了哪里。"

    pause 2.0

    mc_mono "我现在手上有三条线索。"
    mc_mono "但我还需要更多。"

    pause 1.0

    mc_mono "南门街十二巷有一家叫"缘合"的婚介所。"
    mc_mono "三个月前我查过这条街，那家婚介所的"客户名单"里——"
    mc_mono "全是即将"飞起来"的凡人女孩。"

    pause 1.0

    mc_mono "今晚他们一定有一份新名单。"

    pause 0.5

    mc_mono "我必须在天黑之前到。"

    pause 2.0

    stop music fadeout 1.5
    stop ambient fadeout 2.0

    scene black with TR00_fade_long
    pause 1.5

    show text "{size=40}—— 同日 · 黄昏六点 ——{/size}\n\n{size=30}地点：南门街十二巷 · 缘合婚介所{/size}" at truecenter with TR00_dissolve
    pause 3.0
    hide text with TR00_dissolve_slow

    scene black
    pause 1.0

    # ==== 节点结尾：跳转下一节点 ====
    jump SC01_04_marriage_agency
