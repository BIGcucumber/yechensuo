# ============================================
# 节点类型：ED（结局节点）
# 文件名：ED00_BD_case_failed.rpy
# 路线：共通线
# 结局类型：BAD END · 推理失败
# ----- 上下文 -----
# 上一节点：CH01_05_reasoning_clue（容错耗尽）
# 触发条件：reasoning_failed >= reasoning_max_fail
# ----- 解锁 -----
# 成就：「来不及了」（首次共通线 BAD END）
# CG 解锁：（无）
# ----- 资源 -----
# 出场角色：林阙、叶遥（电话语音）
# 主要场景：事务所·深夜
# 涉及 BGM：BM00_bad_end（哀伤变奏）
# ----- 元数据 -----
# 文本量预估：约 1500 字
# 作者：[项目策划]
# 最后修改：2026-XX-XX
# ============================================

label ED00_BD_case_failed:

    play music "audio/bgm/BM00_bad_end.ogg" fadein 2.0

    # ==== 深夜，事务所 ====
    scene bg office_night with TR00_dissolve_slow
    pause 2.0

    show mc tired at center

    pause 1.0

    "深夜十一点。"
    "林阙坐在事务所的办公桌前。"
    "桌上是那张没显影完全的拍立得照片。"
    "桌上是叶遥留下的八十灵币。"
    "桌上是叶岑的旧照片。"

    pause 1.5

    mc_mono "我想错了方向。"
    mc_mono "我想了太久。"

    pause 1.0

    mc_mono "等我反应过来要去缘合婚介所后门蹲点的时候——"
    mc_mono "深绿色的飞舟已经走了。"

    pause 1.0

    mc_mono "我没追上。"

    pause 2.0

    # 电话铃声
    play sound "audio/se/SE00_phone_ring.ogg"
    pause 1.0
    play sound "audio/se/SE00_phone_ring.ogg"
    pause 0.5

    "桌上的旧式座机响了。"
    "林阙拿起电话。"

    pause 0.5

    mc "喂。"

    pause 1.0

    "电话那头是叶遥。"
    "她在哭。"

    pause 0.5

    yy "（电话）所长……"
    yy "（电话）刚才有人来敲我家门……"
    yy "（电话）我没开。但他们站在门外站了一个小时……"
    yy "（电话）他们走的时候，从门缝塞进来一封信……"

    pause 1.0

    mc "信上写什么？"

    pause 1.5

    yy "（电话）……"
    yy "（电话）他们说我妹妹"飞起来了"。"
    yy "（电话）他们说她已经"自愿"离开重明市了。"
    yy "（电话）他们说我以后不要再找她。"

    pause 0.5

    yy "（电话）他们随信附了一份…文件。"
    yy "（电话）是我妹妹亲手签的"自愿离家声明"。"

    pause 1.0

    yy "（电话）所长……"
    yy "（电话）那真的是她的字。"

    pause 2.0

    show mc serious

    mc_mono "他们今晚找到她了。"
    mc_mono "他们让她签了字。"
    mc_mono "他们用那份文件"合法地"消除了她的存在。"

    pause 1.0

    mc_mono "我没去成。"

    pause 1.5

    show mc tired

    yy "（电话）所长……"
    yy "（电话）我妹妹是不是……"
    yy "（电话）我妹妹是不是真的不想要我了……"

    pause 1.5

    mc "……"

    pause 1.0

    mc "叶遥。"
    mc "你妹妹永远爱你。"

    pause 0.5

    mc "但是——"

    pause 1.0

    mc "我没找到她。"

    pause 0.5

    mc "对不起。"

    pause 2.0

    # 电话挂断声
    play sound "audio/se/SE00_phone_hangup.ogg"

    pause 2.0

    show mc tired

    "林阙把电话挂上。"
    "他没说"我会再去找"，"
    "他没说"再等等"，"
    "他没说"她会回来"。"

    pause 1.0

    mc_mono "重明市每年消失七千个女孩。"
    mc_mono "我能找回来的，每年最多——三个。"

    pause 1.0

    mc_mono "今年的第一个，"
    mc_mono "我没找回来。"

    pause 2.0

    "他把那张照片、那八十灵币、那份拍立得——"
    "全部装进档案室最深处的一个铁盒里。"
    "铁盒上写着两个字——"

    pause 1.5

    mc_mono "未结。"

    pause 2.0

    "他锁上铁盒。"
    "他锁上档案室。"
    "他在沙发上坐了一夜。"

    pause 2.0

    # ==== 结局画面 ====
    scene black with TR00_fade_long
    pause 2.5

    show text "{size=80}{i}来不及了{/i}{/size}\n\n{size=40}—— 共通线 · BAD END ——{/size}" at truecenter with TR00_dissolve_slow
    pause 5.0
    hide text with TR00_dissolve_slow

    pause 1.0

    show text "{size=30}{i}重明市的每一个女孩，{/i}{/size}\n\n{size=30}{i}都有一个等不到她回来的姐姐。{/i}{/size}" at truecenter with TR00_dissolve_slow
    pause 5.0
    hide text with TR00_dissolve_slow

    pause 2.0

    # ==== 触发成就与永久数据 ====
    $ persistent.endings_seen = persistent.endings_seen | {"ED00_BD_case_failed"}
    $ persistent.achievements = persistent.achievements | {"first_bad_end"}

    # ==== 提示玩家 ====
    show text "{size=30}成就解锁：「来不及了」{/size}\n\n{size=24}（请读取最近的存档，重新尝试推理。）{/size}" at truecenter with TR00_dissolve
    pause 5.0
    hide text with TR00_dissolve

    pause 1.0

    stop music fadeout 2.0

    scene black
    pause 2.0

    # ==== 返回主菜单 ====
    return
