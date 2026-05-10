# ============================================
# 节点类型：SC（直线剧情）
# 文件名：SC01_01_intro.rpy
# 章节：共通线 · 第1章 · 第1场 · 开场
# ----- 上下文 -----
# 上一节点：（无 / 游戏入口）
# 下一节点：SC01_02_yeyao_request
# 路线：共通线
# ----- 资源 -----
# 出场角色：林阙
# 主要场景：事务所·办公室（清晨）
# 涉及 CG：（无）
# 涉及 BGM：BM00_main_theme（标题）, BM00_office_morning
# 涉及独白：MN01_01_linque_morning
# ----- 元数据 -----
# 文本量预估：约 2500 字
# 玩家好感度变化：（无）
# 推理判定：无
# 作者：[项目策划]
# 最后修改：2026-XX-XX
# ============================================

label start:
    jump SC01_01_intro

label SC01_01_intro:

    # ==== Logo / 标题画面 ====
    scene black with TR00_fade_long
    pause 1.0

    play music "audio/bgm/BM00_main_theme.ogg" fadein 2.0

    show text "{size=80}夜城所{/size}" at truecenter with TR00_dissolve_slow
    pause 2.5
    hide text with TR00_dissolve

    show text "{size=40}—— 第一卷 · 凡人侦探 ——{/size}" at truecenter with TR00_dissolve
    pause 2.0
    hide text with TR00_dissolve

    show text "{size=30}共通线 · 第一章{/size}\n\n{size=50}《八十灵币》{/size}" at truecenter with TR00_dissolve
    pause 3.0
    hide text with TR00_dissolve_slow

    stop music fadeout 2.0
    scene black with TR00_fade
    pause 1.0


    # ==== 场景：事务所·清晨 ====
    play ambient "audio/ambience/AM00_street_day.ogg" fadein 2.0

    scene bg office_morning with TR00_dissolve_slow
    pause 1.5

    play sound "audio/se/SE00_loudspeaker_distant.ogg"
    pause 0.5

    # ==== 独白 MN01_01 ====
    window hide
    pause 0.5
    window show

    mc_mono "林阙是被楼下的喇叭声叫醒的。"
    mc_mono "那是青原集团便利店每天早上六点准时播的促销广告——"

    "「新到一批清肺丹·学生版，凡持凌霄高中、赤蛟高中、青霞高中学生证八折优惠，限时三天——」"

    mc_mono "广告会循环七遍。"
    mc_mono "他在第三遍的时候醒，第五遍的时候坐起来，第七遍的时候穿好衣服。"
    mc_mono "三年了，他的生物钟已经被这家便利店校准。"

    pause 0.8

    show mc pajama tired at center with TR00_dissolve

    mc_mono "他从二楼窗户往下看——"

    scene bg nanmen_morning with TR00_dissolve_slow
    play music "audio/bgm/BM00_office_morning.ogg" fadein 1.5

    mc_mono "南门街上人已经多了。"
    mc_mono "学生在赶早自习，灵畜在赶早班，便利店门口排着的队伸到了街角。"

    pause 1.0

    mc_mono "一个穿凌霄校服的女孩在便利店门口蹲着哭，没人停下来。"

    pause 1.5

    mc_mono "这种事林阙看过太多次。"
    mc_mono "早上六点钟在便利店门口哭的女孩，往往是因为前一天晚上发生了什么她不能跟家长说的事。"
    mc_mono "如果她哭半小时还没有人管，她就会自己擦干眼泪去上学，把这件事忘掉。"
    mc_mono "如果她哭一小时还有人管——"

    pause 1.0
    mc_mono "那个人会成为她的客户。"
    pause 0.5
    mc_mono "不是林阙的客户。"
    pause 0.5
    mc_mono "是某个修士的客户。"

    pause 1.5

    play sound "audio/se/SE00_curtain_close.ogg"

    scene bg office_morning with TR00_dissolve
    show mc pajama neutral at center

    mc_mono "林阙把窗帘拉下来。"

    pause 0.8

    mc_mono "他不能管所有事。这是他三年前就明白的道理。"
    mc_mono "他能做的是接下找到他这里的人——"
    mc_mono "一天有三万人从他楼下走过，一年是七百多万人次。"
    mc_mono "但找到他这里的——"

    pause 0.5
    mc_mono "去年总共四十六人。"
    pause 0.3
    mc_mono "今年到目前为止十二人。"

    pause 1.5

    mc_mono "这是他能管的所有事。"

    pause 2.0
    window hide
    pause 0.5
    window show


    # ==== 林阙的日常 ====
    show mc pajama neutral at center

    "林阙穿好衣服，烧了一壶水。"
    "事务所的厨房和办公室之间只隔一道布帘——他下楼的时间是六点二十分，每天都是。"

    scene bg office_day with TR00_dissolve
    show mc neutral at center

    "他把热水倒进茶杯，茶杯是父亲留下的旧瓷杯，杯沿有一道小裂痕。"
    "他坐下来，拉开抽屉，拿出一本黑色的旧笔记本。"
    "笔记本封皮上没有字，里面也没有字。"
    "里面只有数字。"

    pause 0.5

    mc "今天，二十六。"

    "他在笔记本最新一页的最上方，写下'12'——"
    "代表今年到目前为止，找到夜城所的客户，一共十二人。"

    pause 1.0

    mc_mono "二十六岁的早晨，林阙喝着一杯热茶，等着第十三个客户上门。"

    pause 1.5

    mc_mono "他不知道——"
    mc_mono "今天，那个人会改变他的余生。"


    # ==== 转入下一场 ====
    pause 2.0
    stop ambient fadeout 1.5
    scene black with TR00_fade_long
    pause 1.5

    show text "{size=40}—— 同日 · 下午三点二十分 ——{/size}" at truecenter with TR00_dissolve
    pause 2.5
    hide text with TR00_dissolve
    scene black
    pause 0.5

    # ==== 节点结尾：跳转下一节点 ====
    jump SC01_02_yeyao_request
