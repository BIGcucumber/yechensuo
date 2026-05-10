# ============================================
# 节点类型：SC（直线剧情）
# 文件名：SC01_07_rescue_yecen.rpy
# 章节：共通线 · 第1章 · 第7场 · 救出叶岑
# ----- 上下文 -----
# 上一节点：SC01_06_aoshe_tracking
# 下一节点：SC01_08_aftermath
# 路线：共通线
# ----- 资源 -----
# 出场角色:林阙、叶岑
# 主要场景：听潮苑·三楼·七号房
# 涉及 CG：CG01_08_yecen_rescue（救出叶岑的关键 CG）
# 涉及 BGM：BM00_tension, BM00_revelation（揭露 BGM）
# ----- 元数据 -----
# 文本量预估：约 4500 字
# 玩家好感度变化：（无）
# 推理判定：无
# 关键设计：叶岑"不愿意被救"——这是对林阙信念的第一次重大冲击
# 作者：[项目策划]
# 最后修改：2026-XX-XX
# ============================================

label SC01_07_rescue_yecen:

    # ==== 听潮苑三楼走廊 ====
    play music "audio/bgm/BM00_tension.ogg" fadein 1.5

    scene black with TR00_dissolve_slow
    pause 1.5

    show mc coat serious at center
    scene bg agency_dusk with TR00_dissolve  # 暂用婚介所背景代替走廊
    show mc coat serious at center
    pause 1.5

    "林阙顺利混进来了。"
    "送货员制服 + 一箱"高级膏粮" + 听潮苑后门那本登记本上画的"今晚膏粮配送"勾——"
    "他甚至不需要装，只需要把帽檐压低，把腰弯下来——"
    "他就是一个真正的、青原集团的送货员。"

    pause 1.0

    mc_mono "听潮苑的保安没有扫描神识。"
    mc_mono "因为他们觉得没必要。"
    mc_mono "因为来这里的都是凡人。"
    mc_mono "因为凡人不可能藏着任何修士能威胁的东西。"

    pause 0.8

    mc_mono "他们以为这是他们的安全。"
    mc_mono "但其实——"
    mc_mono "这是他们的盲点。"

    pause 1.5

    "三楼走廊很安静。"
    "走廊两侧每隔几步有一扇门，每扇门上有一个数字。"
    "一号、二号、三号——"
    "每一扇门后，都是一个像叶岑这样的"凡人女孩"。"

    pause 1.0

    mc_mono "这一层有几个房间。"
    mc_mono "我数过——十二号房。"
    mc_mono "这一栋楼三层——"
    mc_mono "三十六个房间。"

    pause 0.5

    mc_mono "三十六个像叶岑这样的女孩。"

    pause 1.5

    mc_mono "我今晚——"
    mc_mono "只能救一个。"

    pause 2.0

    mc_mono "对不起，剩下的三十五个。"

    pause 1.5

    mc_mono "我一个个找——"
    mc_mono "找到她，再说。"

    pause 1.5

    # 走到 7 号房
    "林阙走到第七号房门前。"
    "门是木质的，挂着一块小牌子——"
    "牌子上是一行手写的字："

    pause 0.5

    "{i}『叶岑 · 试用期 · 第三周』{/i}"

    pause 2.0

    show mc serious

    mc_mono "她在。"
    mc_mono "她还在。"

    pause 1.5

    mc_mono "深呼吸——"

    pause 0.5

    "他敲了敲门。"

    play sound "audio/se/SE00_door_knock_soft.ogg"

    pause 1.0

    "门后传来一个女孩的声音——"

    pause 0.5

    define yc_v = Character("叶岑", color="#FFE0B8")

    yc_v "（门内）请进，门没锁。"

    pause 1.0

    "门没锁。"

    pause 0.5

    mc_mono "这种地方的房间，门不上锁——"
    mc_mono "因为里面的女孩"自愿"住在这里。"
    mc_mono "她们不会跑。"
    mc_mono "她们以为自己"飞起来了"。"

    pause 1.5

    "林阙握住门把。"
    "深吸一口气。"
    "推门进去。"

    play sound "audio/se/SE00_door_open.ogg"


    # ==== 进入七号房 - 关键 CG ====
    scene cg yecen_rescue with TR00_dissolve_slow
    play music "audio/bgm/BM00_revelation.ogg" fadein 2.0

    # 解锁 CG
    $ persistent.cg_unlocked.add("CG01_08_yecen_rescue")

    pause 3.0

    "房间不大。"
    "墙是淡粉色的——和锦容轩一模一样的色调。"
    "窗户外面是城北的夜景，被雨拉成一片模糊的光晕。"
    "窗台上摆着一束鲜花——是真的鲜花，不是合成的，这意味着这间房的主人有人定期来看望。"

    pause 1.5

    "床边的椅子上坐着一个女孩。"
    "她穿着一件浅粉色的长裙——"
    "她的脸上化了淡淡的妆——"
    "她的皮肤泛着浅浅的、廉价的灵气光晕——"
    "幻容粉。"

    pause 1.0

    "她和叶遥递给林阙的那张照片上的女孩——只有眉眼相似。"
    "其他都不一样。"
    "她的头发短了。"
    "她的衣服换了。"
    "她的眼神——"

    pause 0.5

    mc_mono "她的眼神是空的。"

    pause 1.5

    "女孩看见门口有人，抬起头。"
    "她以为来的是送膏粮的。"

    pause 0.5

    yc_v "送货员？放在桌上就行。"

    pause 0.5

    "她的声音很温柔。"
    "温柔到林阙第一秒以为这不是叶岑。"
    "但他确认过——是她。"

    pause 1.5

    show mc neutral

    "林阙把那个空膏粮箱放在桌上。"
    "他没把帽檐抬起来。"
    "他先做一件事——"

    pause 0.5

    "他用最快的速度，把房间扫了一遍——"
    "墙角有一个小型的灵能监控。"
    "天花板上没有。"
    "床头有一个紧急呼叫按钮——"
    "如果叶岑按下去，三十秒之内会有人到达。"

    pause 1.0

    mc_mono "我有大概三分钟。"

    pause 1.5

    "他抬起帽檐。"

    pause 1.0

    yc_v "你不是送货员。"

    pause 0.5

    "叶岑站起来。"
    "她没有害怕——这一点让林阙吃惊。"
    "她的表情是——"
    "好奇。"

    pause 1.0

    show mc serious

    mc "叶岑。"

    pause 0.5

    mc "你姐姐叶遥，请我来找你。"

    pause 1.5

    "叶岑愣了一下。"

    pause 1.0

    yc_v "……我姐姐？"

    pause 0.5

    yc_v "我姐姐请你来找我？"

    pause 0.8

    "她笑了。"
    "她笑得很奇怪——不是高兴，不是讽刺，是一种"我姐姐怎么会做这种事"的、平静的笑。"

    pause 1.0

    yc_v "那她付了你多少钱？"

    pause 1.0

    mc "八十灵币。"

    pause 1.5

    "叶岑笑得更明显了。"

    yc_v "八十灵币？"

    pause 0.3

    yc_v "我姐姐——"
    yc_v "她那么穷，付了你八十灵币？"

    pause 0.8

    yc_v "她真是个傻瓜。"

    pause 1.5

    show mc serious

    mc "我现在带你走。"

    pause 0.5

    mc "下楼有出租车。"
    mc "我送你回家。"

    pause 1.0

    "叶岑摇了摇头。"

    pause 0.5

    yc_v "你不懂。"

    pause 0.3

    yc_v "我不能走。"

    pause 1.5

    show mc surprise

    mc_mono "她说"不能走"。"
    mc_mono "不是"不想走"。"

    pause 1.0

    show mc serious

    mc "为什么？"

    pause 1.0

    "叶岑走到窗边。"
    "她看着窗外——城北雨夜的灯光。"

    pause 1.5

    yc_v "侦探先生——"
    yc_v "你知道我以前是什么样吗？"

    pause 0.8

    yc_v "我十岁的时候，我爸死了。"
    yc_v "我十二岁的时候，我妈死了。"
    yc_v "我十六岁，我姐姐辍学供我上学。"
    yc_v "我十八岁，我考不上修仙类高中。"
    yc_v "我去美容院当学徒，一个月一千二百灵币。"

    pause 0.8

    yc_v "一千二百灵币——"
    yc_v "够我和我姐两个人，每天吃膏粮，住四十平米的廉租房。"

    pause 0.5

    yc_v "我们这辈子都这样。"

    pause 1.5

    yc_v "直到——"

    pause 0.5

    yc_v "三个月前，老板娘给了我一瓶幻容粉。"

    pause 1.0

    yc_v "她说这是我的机会。"
    yc_v "她说，如果有一个修士——"
    yc_v "随便哪一个修士——"
    yc_v "看上了我——"

    pause 0.5

    yc_v "我这辈子就完了。"

    pause 0.5

    yc_v "不是完蛋的完。"
    yc_v "是完成的完。"

    pause 1.5

    "她转过身。"
    "她的眼睛里有一种林阙看着很难受的东西——"
    "那不是希望。"
    "那是"我已经选好了"的、平静的认命。"

    pause 1.5

    yc_v "我有了一个修士男朋友。"
    yc_v "他是筑基中期。"
    yc_v "他每周三、周五晚上来看我。"
    yc_v "他给我买衣服、买鲜花、给我钱。"

    pause 0.5

    yc_v "他说，下个月，他要决定——"
    yc_v "是不是把我"长期收下"。"

    pause 0.5

    yc_v "如果他收下我——"
    yc_v "我的盒子会换成金色。"
    yc_v "我会被搬到"长期养护所"。"
    yc_v "我会有一辈子的膏粮。"

    pause 0.5

    yc_v "我姐姐会有一辈子的膏粮。"

    pause 1.5

    yc_v "我们再也不会饿。"

    pause 2.0

    show mc serious

    mc_mono "她不知道。"
    mc_mono "她不知道"长期收下"之后会发生什么。"
    mc_mono "她不知道"双修资源采集"。"
    mc_mono "她不知道她的情感能量会被慢慢抽走。"
    mc_mono "她不知道她会变成乔鸢——"

    pause 0.5

    mc_mono "或者更糟。"

    pause 2.0

    show mc neutral

    mc "叶岑。"

    pause 0.5

    mc "我不是来跟你讲道理的。"
    mc "我也不是来跟你说"修仙危险"的。"
    mc "因为这些话你听过——"
    mc "你听了之后还是来了这里。"

    pause 1.0

    mc "我只问你一件事。"

    pause 0.5

    mc "你姐姐，"
    mc "三周前给你打电话——"
    mc "你接了吗？"

    pause 1.5

    "叶岑的脸色变了。"

    pause 0.5

    yc_v "……我接了。"

    mc "她说什么？"

    pause 1.0

    yc_v "她……她让我回家。"

    mc "你回了什么？"

    pause 1.5

    yc_v "我说……"
    yc_v "我说我很好。"
    yc_v "我说我"飞起来了"。"
    yc_v "我说我下个月就能给她寄钱。"

    pause 0.5

    yc_v "她哭了。"
    yc_v "她哭得很厉害。"
    yc_v "她说——"

    pause 0.8

    yc_v "她说，'叶岑，我不要钱。我要你回家。'"

    pause 1.5

    yc_v "我把电话挂了。"

    pause 1.5

    yc_v "我之后不再接她电话。"

    pause 2.0

    show mc serious

    mc "她今天用八十灵币——"
    mc "她全部的积蓄——"
    mc "请我来找你。"

    pause 0.5

    mc "她不是要救你。"
    mc "她不是觉得你"被骗了"。"
    mc "她是——"

    pause 0.5

    mc "她是想让你知道——"
    mc "你姐姐，宁愿这个月吃不饱饭，"
    mc "也要让你回家。"

    pause 1.0

    mc "你回不回家是你的事。"
    mc "但她想让你知道这件事——"
    mc "是我的事。"

    pause 1.5

    "叶岑站在那里。"
    "她的手紧紧地抓着窗台。"

    pause 1.0

    yc_v "如果我现在跟你走——"

    pause 0.5

    yc_v "他会找我。"

    mc "谁？"

    yc_v "我那个——"
    yc_v "我那个修士男朋友。"

    pause 0.5

    yc_v "他会找我。"
    yc_v "他会找到我。"
    yc_v "他会——"

    pause 0.8

    yc_v "他会让我姐姐没饭吃。"
    yc_v "他会让我以后再也找不到工作。"
    yc_v "他会——"

    pause 1.0

    mc "他不会。"

    pause 0.5

    show mc neutral

    mc "他不会，因为——"
    mc "他根本不在乎你。"

    pause 0.8

    mc "他下周三还会来。"
    mc "他会发现你不在了——"
    mc "他会跟听潮苑要"下一个"。"

    pause 0.5

    mc "听潮苑会给他下一个。"
    mc "因为听潮苑这一栋楼里——"

    pause 0.3

    mc "你不是唯一的一个。"

    pause 1.5

    "叶岑的脸——"
    "在那一秒钟——"
    "塌了。"

    pause 1.5

    mc_mono "她可能有过一万次怀疑。"
    mc_mono "但她从来没让自己想过这件事。"
    mc_mono "因为想过就活不下去。"

    pause 1.5

    show mc serious

    mc "我现在下楼有出租车。"
    mc "你要不要走？"

    pause 0.5

    mc "你说不走，我现在转身离开。"
    mc "你说走——"

    pause 0.3

    mc "我们三十秒内出门。"

    pause 1.5

    "叶岑站在那里。"
    "她看着窗外。"
    "她的呼吸——很急。"

    pause 2.0

    "雨下得很大。"

    pause 2.0

    yc_v "……"

    pause 1.5

    yc_v "……我走。"

    pause 1.5

    show mc neutral

    mc "好。"

    pause 0.3

    mc "把幻容粉留下。"
    mc "化妆水擦干净。"
    mc "你能换的衣服都换上——你穿粉色裙子下楼，保安会拦你。"

    pause 0.5

    yc_v "好。"

    pause 0.5

    "叶岑跑去衣柜——"
    "她从衣柜最里面掏出一件灰色的、看起来很旧的卫衣——"
    "那是她进听潮苑那天穿的衣服。"
    "她还留着。"

    pause 1.0

    mc_mono "她一直留着。"

    pause 0.5

    mc_mono "她在心里，也许从来没真的相信过自己"飞起来了"。"

    pause 1.5

    "她换衣服。"
    "她擦掉妆。"
    "她从洗手间出来的时候——"
    "她还是叶遥认识的那个妹妹。"

    pause 1.5

    show mc neutral

    mc "走。"

    pause 0.5

    "他们出门。"
    "他没有让她走前门——"
    "她跟着他走员工通道。"

    pause 1.0

    "出员工通道的时候，叶岑回头看了一眼听潮苑——"
    "三层楼。"
    "三十六个房间。"
    "三十五个像她一样的女孩。"

    pause 1.0

    yc_v "……我们能不能——"

    pause 0.3

    mc "不能。"

    pause 0.5

    mc "今晚我只能救你。"
    mc "我没有那个本事救别人。"

    pause 1.0

    mc "等以后。"

    pause 1.0

    "叶岑看着林阙。"

    pause 0.5

    yc_v "你叫什么？"

    mc "林阙。"

    yc_v "夜城所那个？"

    mc "嗯。"

    pause 1.0

    yc_v "我姐姐——"
    yc_v "她真的只付了你八十灵币？"

    mc "嗯。"

    pause 0.5

    yc_v "你为什么——"

    pause 0.3

    show mc smile

    mc "因为——"

    pause 0.3

    mc "我也没几个客户。"

    pause 1.5

    "叶岑笑了。"
    "笑得很疲惫，但是真的笑了。"
    "笑的时候，她左边脸颊有一个酒窝——"
    "和叶遥一模一样。"

    pause 1.5

    mc_mono "姐妹俩。"
    mc_mono "都有这个酒窝。"

    pause 1.5

    stop music fadeout 1.5

    play sound "audio/se/SE00_running_footsteps.ogg"

    "他们跑出听潮苑。"
    "雨把他们浇成两只灰色的湿鸟。"
    "林阙在路口拦下另一辆出租车。"
    "他给的依然是四倍的价钱。"

    pause 1.0

    "出租车开走的时候——"
    "听潮苑里——"
    "三十五个房间——"
    "依然亮着粉色的灯。"

    pause 2.5

    scene black with TR00_fade_long
    pause 2.0

    show text "{size=40}—— 当晚 · 八点四十五分 ——{/size}\n\n{size=30}地点：叶遥家 · 城东旧居民区{/size}" at truecenter with TR00_dissolve
    pause 3.0
    hide text with TR00_dissolve_slow

    scene black
    pause 1.0

    # ==== 节点结尾：跳转下一节点 ====
    jump SC01_08_aftermath
