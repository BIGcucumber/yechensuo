# ============================================
# 节点类型：SC（直线剧情）
# 文件名：SC01_04_marriage_agency.rpy
# 章节：共通线 · 第1章 · 第4场 · 婚介所调查
# ----- 上下文 -----
# 上一节点：SC01_03_jinrongxuan
# 下一节点：CH01_05_reasoning_clue（关键推理选项）
# 路线：共通线
# ----- 资源 -----
# 出场角色：林阙、缘合婚介所接待员
# 主要场景：南门街十二巷 · 缘合婚介所（黄昏）
# 涉及 BGM：BM00_tension, BM00_investigation
# ----- 元数据 -----
# 文本量预估：约 2500 字
# 玩家好感度变化：（无）
# 推理判定：无
# 线索收集：clue_marriage_agency_list（今晚名单照片）
# 作者：[项目策划]
# 最后修改：2026-XX-XX
# ============================================

label SC01_04_marriage_agency:

    # ==== 缘合婚介所外 · 黄昏 ====
    play ambient "audio/ambience/AM00_street_dusk.ogg" fadein 2.0
    play music "audio/bgm/BM00_tension.ogg" fadein 1.5

    scene bg agency_dusk with TR00_dissolve_slow
    pause 1.5

    "南门街十二巷，缘合婚介所。"
    "店面藏在一条窄巷的深处。"
    "招牌不亮——这是这种生意的规矩。"
    "招牌不亮，意味着只接熟客。"
    "意味着不欢迎"找上门"的访客。"

    show mc coat serious at center

    pause 0.5

    mc_mono "三个月前我来过一次。"
    mc_mono "那次我没进门——我只是在巷子对面，看了三个小时。"

    pause 0.8

    mc_mono "三个小时里，进出这家店的人——"
    mc_mono "进去的全是凡人女孩。"
    mc_mono "出来的全是男修士。"

    pause 0.5

    mc_mono "进去和出来的方向，从不重合。"
    mc_mono "店里有一道后门。"

    pause 1.0

    mc_mono "今晚我要从前门进。"

    pause 1.5

    "他推门进去。"

    play sound "audio/se/SE00_door_chime.ogg"


    # ==== 缘合婚介所内部 ====
    scene bg agency_dusk with TR00_dissolve
    show mc coat neutral at center
    pause 1.0

    "门内的格局比外面看起来紧凑得多。"
    "三张沙发，呈品字形摆放。"
    "墙上挂着十几张"成功客户"的合照——"
    "每张照片里都是一对修士男和凡人女孩。"
    "凡人女孩的脸上，泛着浅浅的、廉价的灵气光晕。"

    pause 1.0

    mc_mono "幻容粉。"
    mc_mono "全部都是用了幻容粉的。"

    pause 1.0

    "前台后面坐着一个二十多岁的女孩。"
    "她戴着耳麦，手里拿着一支电子笔，正在一块灵能屏上滑动什么。"
    "她抬眼看了林阙一秒。"

    show mc neutral

    agency_clerk "先生，您好。"
    agency_clerk "请问您是来匹配的吗？"

    pause 0.5

    "她问得很职业。"
    "但她的眼神在林阙身上停留的时间比锦容轩老板娘还短——"
    "因为她也立刻判断出来了。"

    show mc thinking

    mc_mono "她判断我没钱、不是修士、不是来匹配的。"
    mc_mono "她准备打发我走。"

    pause 0.5

    show mc neutral

    mc "我是来确认一份名单的。"

    pause 0.3

    agency_clerk "什么名单？"

    mc "今晚的双修宴会名单。"

    pause 1.0

    "前台女孩的表情没有变。"
    "但她的右手——拿着电子笔的那只手——很轻地动了一下。"
    "她按下了桌下的某个东西。"

    pause 0.5

    show mc serious

    mc_mono "她按了警铃。"
    mc_mono "我有不到三分钟。"

    pause 0.5

    agency_clerk "先生，"
    agency_clerk "我们这里没有"双修宴会名单"这种东西。"
    agency_clerk "我们是合法婚介机构。"

    mc "我知道你们是合法的。"
    mc "九霄阁律法部第七十四号文件，《修凡通婚管理条例》第三条。"
    mc "你们有合法资质。"

    pause 0.3

    mc "但是——同一份文件，第十二条："
    mc "婚介机构在介绍修凡婚配时，必须将一方资料提供给另一方查阅，"
    mc "查阅期不少于三个工作日。"

    pause 0.5

    mc "你们这里——"
    mc "凡人女孩当晚就被带走了。"

    pause 0.8

    "前台女孩的脸有点白。"

    pause 0.5

    agency_clerk "先生，您要是没有匹配需求，请您离开。"

    pause 0.3

    mc "我可以走。"
    mc "但我走之前，要确认一件事。"

    pause 0.5

    mc "三周前的周五晚上——"
    mc "你们这里，是不是有一个叫叶岑的女孩，被人带走了？"

    pause 1.0

    "前台女孩的眼睛很快地往左下方瞥了一下。"
    "那是一个人在回忆某段记忆时，眼球的标准方向。"

    pause 0.5

    mc_mono "她记得叶岑。"

    pause 1.0

    show mc serious

    mc "她现在在哪里？"

    pause 0.5

    agency_clerk "我不能告诉您。"

    mc "她还活着吗？"

    pause 1.5

    "前台女孩没回答。"
    "但她的呼吸——很轻地，颤了一下。"

    pause 1.0

    mc_mono "她还活着。"
    mc_mono "至少，三周前的那个周五，她活着离开了这家店。"

    pause 1.5

    # ==== 关键时刻：林阙偷拍今晚名单 ====
    "门外传来脚步声。"
    "脚步声很重。"
    "至少两个人。"

    pause 0.5

    show mc thinking

    mc_mono "保安到了。"

    pause 0.3

    "前台女孩的手机响了。"
    "她拿起来，听了一秒，然后看着林阙。"

    agency_clerk "先生，请您配合我们的安保——"

    pause 0.3

    "林阙的视线已经离开她。"
    "他在看前台后面那块灵能屏。"
    "前台女孩刚才一直在滑动那块屏，屏上显示的——"
    "是一份正在被她打勾的、有十几个人名的名单。"

    pause 0.5

    mc_mono "今晚的名单。"
    mc_mono "她在做最后确认。"

    pause 0.8

    "林阙的右手已经在风衣口袋里了。"
    "他从口袋里拿出一台老旧的、纸质的、二手的、没有任何电子追踪功能的——"
    "拍立得相机。"

    pause 0.5

    "他抬手，按下了快门。"

    play sound "audio/se/SE00_camera_shutter.ogg"

    pause 0.5

    "闪光灯亮起。"

    show ef flash_white at truecenter with TR00_flash_white
    hide ef
    pause 0.3

    show agency_clerk = Character("接待员", color="#999999")
    agency_clerk "您！"

    pause 0.3

    "前台女孩猛地站起来。"
    "门外的保安冲了进来。"

    pause 0.3

    show mc smile

    "林阙已经把照片塞进了风衣内袋，转身跑向后门——"
    "对，前门进，后门出。"
    "他从一开始就计划好了。"

    pause 0.5

    "他从那道他三个月前就观察过的、只有"修士男"才会用的后门——"
    "一头扎进了南门街十二巷的雨夜里。"

    pause 1.5

    play sound "audio/se/SE00_running_footsteps.ogg"

    scene black with TR00_fade
    pause 1.5

    # 叠加雨声
    play ambient "audio/ambience/AM00_rain.ogg" fadein 2.0

    # ==== 巷子深处 ====
    scene bg nanmen_night with TR00_dissolve_slow
    show ef rain_overlay
    show mc coat serious at center
    pause 1.5

    "雨。"
    "重明市的雨永远是浅灰色的——因为空气里飘着青原集团合成厂的废气。"
    "灰雨砸在风衣上，留下一点点淡淡的、青色的痕迹。"

    pause 1.0

    "林阙在巷子深处停下。"
    "他靠在墙上，喘了三秒。"

    pause 0.5

    mc_mono "我跑得不快。"
    mc_mono "我从来跑不快。"
    mc_mono "因为我没有灵根，没有炼气，没有任何让我跑得比他们快的东西。"

    pause 0.5

    mc_mono "但我有——"

    pause 0.3

    "他从风衣内袋里掏出那张拍立得照片。"
    "照片正在显影。"

    pause 1.0

    show doc agency_list at truecenter with TR00_dissolve_slow
    pause 3.0

    "照片上是那块灵能屏。"
    "屏上是今晚的名单。"
    "十二个名字。"

    pause 1.0

    "第七个名字——"

    pause 0.5

    mc_mono "叶岑。"

    pause 1.5

    mc_mono "她还活着。"
    mc_mono "她今晚——还要去赴一次约。"

    pause 1.5

    hide doc with TR00_dissolve

    # ==== 关键线索 4：今晚名单 ====
    $ clue_marriage_agency_list = True

    "{i}{color=#FFD700}【线索收集】今晚的婚介所名单上有叶岑——她将在今晚出席双修宴会{/color}{/i}"
    pause 1.5

    show mc serious

    mc_mono "现在我需要做的——"
    mc_mono "是把这条线索，"
    mc_mono "和我手上其他的线索，"
    mc_mono "拼成一个完整的判断。"

    pause 1.0

    mc_mono "她今晚去的——"
    mc_mono "是双修宴会？"
    mc_mono "还是另一个地方？"

    pause 0.5

    mc_mono "我手上有四条线索。"
    mc_mono "我必须用这四条，得出一个我能下注的结论。"

    pause 0.5

    mc_mono "因为今晚——"

    pause 0.3

    mc_mono "我不能去错地方。"

    pause 2.0

    stop music fadeout 1.5
    stop ambient fadeout 2.0

    scene black with TR00_fade_long
    pause 1.5

    # ==== 节点结尾：跳转推理选项节点 ====
    jump CH01_05_reasoning_clue
