# ============================================
# 节点类型：SC（直线剧情）
# 文件名：SC01_06_aoshe_tracking.rpy
# 章节：共通线 · 第1章 · 第6场 · 跟踪飞舟，找到养所
# ----- 上下文 -----
# 上一节点：CH01_05_reasoning_clue（推理正确分支）
# 下一节点：SC01_07_rescue_yecen
# 路线：共通线
# ----- 资源 -----
# 出场角色:林阙、出租车司机
# 主要场景：缘合婚介所后门（夜雨）→ 重明市街道 → 城北郊区"听潮苑"
# 涉及 BGM：BM00_tension, BM00_chase（追踪 BGM）
# 涉及 SE：雨声、飞舟引擎、汽车启动、紧急刹车
# ----- 元数据 -----
# 文本量预估：约 3000 字
# 玩家好感度变化：（无）
# 推理判定：无
# 线索收集：clue_aoshe_location（养所"听潮苑"位置）
# 作者：[项目策划]
# 最后修改：2026-XX-XX
# ============================================

label SC01_06_aoshe_tracking:

    # ==== 当晚七点零五分 · 缘合婚介所后门监视位 ====
    play ambient "audio/ambience/AM00_rain.ogg" fadein 2.0
    play music "audio/bgm/BM00_tension.ogg" fadein 1.5

    scene bg nanmen_night with TR00_dissolve_slow
    show ef rain_overlay
    pause 1.5

    show mc coat serious at center

    "晚上七点零五分。"
    "雨没停。"
    "重明市的雨从来不会因为时间而停——它只会因为青原集团合成厂排废气的节奏而变。"
    "现在是周五晚上的高峰排放。"
    "雨更灰了。"

    pause 1.0

    "林阙站在缘合婚介所后门对面的一根电线杆下。"
    "电线杆挡住了他的半个身子。"
    "另外半个身子——他穿着一件最普通的、灰色的、没有任何标识的雨衣。"

    pause 0.8

    mc_mono "在重明市，"
    mc_mono "一件灰雨衣是最好的伪装。"
    mc_mono "因为这座城市里，有八成的人在下雨天穿灰雨衣。"
    mc_mono "我穿这件衣服站在这里——"
    mc_mono "我就是路人甲。"

    pause 1.0

    mc_mono "如果我穿西装站在这里——"
    mc_mono "我就是侦探。"

    pause 1.5

    mc_mono "三个月前我在这里站过三个小时。"
    mc_mono "那次我看见的——"
    mc_mono "是凡人女孩进，男修士出。"

    pause 0.5

    mc_mono "今晚我要看的——"
    mc_mono "是一辆深绿色的飞舟，从这道门口起飞，往哪里去。"

    pause 2.0

    # 后门有人出来
    play sound "audio/se/SE00_door_open.ogg"
    pause 0.3

    "婚介所的后门开了。"

    pause 0.5

    "出来一个男人。"
    "他穿着深色制服，看起来像保安——但他走路的姿势告诉林阙——"

    show mc thinking

    mc_mono "那不是保安。"
    mc_mono "那是司机。"

    pause 1.0

    "司机看了看天，把帽檐压低，往巷子尽头走。"
    "他走到一辆停在巷尾的——"

    pause 0.5

    mc_mono "深绿色飞舟。"

    pause 1.5

    "司机打开飞舟的后舱门。"
    "舱门内部亮起来——是淡粉色的灯。"
    "粉色的灯，这种灯是给"还没正式入会的"凡人女孩坐的——"
    "用来让她们觉得自己在赴一场"被捧着的"约会。"

    pause 1.0

    mc_mono "如果是金色灯——意味着舱里坐的是已经入会的VIP。"
    mc_mono "粉色灯——意味着舱里要接的是还在试用期的女孩。"

    pause 0.5

    mc_mono "和叶岑桌上的盒子颜色一致。"
    mc_mono "和我推断的——一致。"

    pause 1.5

    "司机回到驾驶座。"
    "飞舟的引擎"嗡"地启动了。"

    play sound "audio/se/SE00_aircraft_engine_start.ogg"

    pause 0.5

    show mc serious

    mc_mono "三十秒后它会起飞。"
    mc_mono "我必须在它起飞前——"
    mc_mono "找到一辆能跟得上的车。"

    pause 1.0


    # ==== 林阙拦出租车 ====
    "林阙转身，跑出巷子。"
    "雨大到他每跑一步，雨衣下都"啪"一声。"

    play sound "audio/se/SE00_running_footsteps.ogg"

    pause 0.8

    scene bg nanmen_night with TR00_dissolve
    show ef rain_overlay
    show mc coat serious at center
    pause 1.0

    "南门街主路上，他抬手——"
    "三辆出租车从他身边开过去。"
    "都没停。"

    pause 0.5

    mc_mono "重明市的出租车，雨夜不接没修为的客人。"
    mc_mono "因为没修为的客人付不起加价费。"

    pause 0.8

    "第四辆出租车。"
    "林阙做了一件他平时不会做的事——"
    "他把风衣解开，露出里面别在内袋的——"

    pause 0.5

    mc_mono "千辰集团的旧员工证。"

    pause 1.0

    "千辰集团的员工证——即使是离职两年的——"
    "在重明市的出租车司机眼里，依然意味着"这个客人后面有人付钱"。"

    pause 0.5

    "第四辆车停了。"

    play sound "audio/se/SE00_car_brake.ogg"

    pause 0.5

    define driver = Character("司机", color="#A89878")

    driver "上车上车——这雨大的——"

    pause 0.3

    "林阙拉开车门，钻进去。"

    play sound "audio/se/SE00_car_door.ogg"

    pause 0.5

    show bg nanmen_night
    show ef rain_overlay

    mc "前面那辆深绿色的飞舟——"
    mc "看见没？"

    pause 0.3

    driver "看见了。怎么——"

    mc "跟着它。"
    mc "保持五百米距离。"
    mc "别开远光灯。"

    pause 0.5

    driver "兄弟——你知道这种活儿加价多少吗？"

    pause 0.3

    mc "三倍。"

    driver "五倍。"

    mc "四倍，下车前付。"

    pause 0.5

    driver "成。"

    pause 0.3

    "司机踩下油门。"

    play sound "audio/se/SE00_car_acceleration.ogg"

    stop music fadeout 1.0
    play music "audio/bgm/BM00_chase.ogg" fadein 1.5


    # ==== 跟踪过程 ====
    scene bg nanmen_night with TR00_dissolve
    show ef rain_overlay
    show mc coat serious at center
    pause 1.0

    "深绿色飞舟。"
    "灰雨。"
    "重明市的霓虹灯在雨里被拉成一条条彩色的线。"

    pause 1.0

    "飞舟从南门街出发，沿着主干道往北飞。"
    "经过青原集团总部大楼——"
    "经过千辰集团的"信息塔"——"
    "经过凌霄高中——"
    "在城北的一个路口拐了个弯——"

    pause 1.0

    mc_mono "城北。"

    pause 0.5

    mc_mono "城北有什么？"

    pause 0.5

    mc_mono "城北是重明市的"养护区"。"
    mc_mono "重明市所有的"养老院"、"康复中心"、"私人疗养院"——"
    mc_mono "都在城北。"

    pause 0.8

    mc_mono "因为城北的灵气最浓。"
    mc_mono "因为城北靠近九霄阁的"灵气供给塔"。"

    pause 1.0

    mc_mono "那里也是——"
    mc_mono "重明市最贵的"养所"集群。"

    pause 1.5

    "飞舟在一栋三层的、外表看起来像高级公寓的建筑前停下。"
    "建筑门口挂着一块铜牌。"
    "雨太大，林阙看不清铜牌上的字。"

    pause 0.5

    mc "停车。"
    mc "在前面那个路口左侧停下。"

    pause 0.3

    driver "成。"

    play sound "audio/se/SE00_car_brake.ogg"

    pause 0.5

    "出租车在路口停下。"
    "林阙下车。"
    "他给了司机四倍的车费——"
    "他这一晚上的车费，等于他半个月的伙食费。"

    pause 0.5

    mc "你回去。"

    driver "兄弟——你确定你不需要我等？"

    pause 0.3

    mc "我自己回得去。"

    pause 0.3

    "司机看了林阙一眼。"

    driver "你这件事——"
    driver "我没载过你。"
    driver "我没看见你下车。"
    driver "我什么都不知道。"

    pause 0.5

    show mc smile

    mc "这就对了。"

    pause 0.5

    "出租车开走了。"

    play sound "audio/se/SE00_car_drive_away.ogg"

    pause 1.0


    # ==== 林阙走近养所 ====
    show mc coat serious

    "林阙在路口站了三十秒。"
    "他用三十秒做两件事——"
    "第一，确认自己没有被深绿色飞舟的司机注意到。"
    "第二，让自己的呼吸慢下来。"

    pause 1.0

    mc_mono "我没有修为。"
    mc_mono "我没有任何法力侦测能力。"
    mc_mono "我能依靠的只有——"
    mc_mono "我看到的，我听到的，我推理的。"

    pause 0.5

    mc_mono "这是我对修士的优势——"
    mc_mono "他们看不见我。"
    mc_mono "他们的探查神识扫过我的时候——"
    mc_mono "我是一片"凡人甲"。"
    mc_mono "我在他们的世界里，没有标签。"

    pause 1.0

    "他往那栋三层公寓走过去。"

    pause 0.5

    "走到铜牌前——"
    "雨小了一点。"
    "他终于看清楚铜牌上的字——"

    pause 1.0

    show doc business_card at truecenter with TR00_dissolve
    pause 1.5

    "{i}{color=#FFD700}听潮苑 · 高级养护公寓{/color}{/i}"
    "{i}（双生宗一层办事处特许经营）{/i}"
    pause 2.5

    hide doc with TR00_dissolve

    show mc serious

    pause 1.0

    mc_mono "听潮苑。"

    pause 0.5

    mc_mono "三个月前我在档案里见过这个名字。"
    mc_mono "重明市市政厅的"特许经营登记表"上——"
    mc_mono "听潮苑登记的法人是一家叫"听潮文化"的小公司。"
    mc_mono "听潮文化的母公司——是双生宗一层办事处。"

    pause 1.0

    mc_mono "我当时把这条记下来了。"
    mc_mono "但我没想到——"
    mc_mono "三个月后我会站在它门口。"

    pause 1.5

    # ==== 关键线索 6 ====
    $ clue_aoshe_location = True

    "{i}{color=#FFD700}【线索收集】养所"听潮苑"位于城北 · 双生宗一层办事处特许经营{/color}{/i}"
    pause 1.5

    show mc thinking

    mc_mono "进去——"
    mc_mono "怎么进去？"

    pause 1.0

    mc_mono "前门有保安。"
    mc_mono "侧门——按双生宗这种宗门的标准——会有炼气期以上的修士守卫。"
    mc_mono "我硬闯，三秒之内死。"

    pause 1.0

    mc_mono "我必须找另一条路。"

    pause 1.0

    "他绕到听潮苑的后面。"
    "后面是一个废弃的、堆满了空膏粮箱的小院。"
    "膏粮箱上印着青原集团的标志。"

    pause 0.8

    mc_mono "听潮苑用青原集团供应的"高级膏粮"。"
    mc_mono "这种膏粮每天送一次，由专门的送货员送进来。"

    pause 0.5

    mc_mono "送货员——是凡人。"

    pause 1.0

    mc_mono "送货员的工作服——是青原集团统一的灰色制服。"

    pause 1.0

    mc_mono "我穿的就是灰色雨衣。"

    pause 1.5

    "林阙看了看自己的雨衣。"
    "他笑了一下。"

    show mc smile

    mc_mono "重明市还有第二个穿灰雨衣的人——"
    mc_mono "今晚没回家。"

    pause 0.5

    mc_mono "他大概是真的没回家。"
    mc_mono "我借用他一个小时。"

    pause 1.5

    "他从院子角落捡起一个空膏粮箱。"
    "箱子上贴着今晚的送货单——"

    pause 0.5

    "{i}今晚送货员：青原集团送货组 · 唐桐{/i}"
    pause 1.0

    mc_mono "唐桐。"
    mc_mono "对不起。"

    pause 0.5

    "他把那个空膏粮箱——"
    "斜过来，假装是装满了的——"
    "扛在肩上。"

    show mc coat serious

    "他往听潮苑的——"
    "送货专用通道——"
    "走过去。"

    pause 1.5

    stop music fadeout 1.5
    stop ambient fadeout 2.0

    scene black with TR00_fade_long
    pause 2.0

    show text "{size=40}—— 当晚 · 七点四十分 ——{/size}\n\n{size=30}地点：听潮苑 · 三楼 · 七号房{/size}" at truecenter with TR00_dissolve
    pause 3.0
    hide text with TR00_dissolve_slow

    scene black
    pause 1.0

    # ==== 节点结尾：跳转下一节点 ====
    jump SC01_07_rescue_yecen
