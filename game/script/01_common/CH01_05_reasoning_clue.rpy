# ============================================
# 节点类型：CH（关键选项节点 / 推理判定）
# 文件名：CH01_05_reasoning_clue.rpy
# 章节：共通线 · 第1章 · 第5场 · 推理：叶岑今晚去哪里
# ----- 上下文 -----
# 上一节点：SC01_04_marriage_agency
# ----- 选项与跳转 -----
# 选项 A：「她今晚会去双修宴会」（错误推理）
# 选项 B：「她今晚会去另一个地方——某个被修士长期收下的"养所"」（正确推理）
# 选项 C：「线索不足，等明天再查」（错误推理 + 进入 BAD END 路径）
# ----- 影响 -----
# 正确：reasoning_correct +1，进入 SC01_06_aoshe_infiltration
# 错误（A 或 C）：reasoning_failed +1
#   - 失败次数 < 3：返回本节点，给玩家提示后重试
#   - 失败次数 ≥ 3：跳转 ED00_BD_case_failed
# ----- 资源 -----
# 出场角色：林阙
# 主要场景：南门街夜雨中（巷子深处）
# 涉及 BGM：BM00_tension（推理过程）
# 涉及 UI：UI00_reasoning_board_bg, UI00_clue_card_bg
# ----- 元数据 -----
# 文本量预估：约 2000 字（含分支）
# 推理判定：是
# 已收集线索（玩家可调用）：
#   - clue_box_was_pink（叶遥确认妹妹的盒子是粉色）
#   - clue_yecen_left_time（叶岑三周前周五晚离开）
#   - clue_salon_owner_lying（老板娘试图收买林阙）
#   - clue_huanrongfen_box_color（粉色 = 普通 / 金色 = VIP）
#   - clue_marriage_agency_list（今晚名单上有叶岑）
# 作者：[项目策划]
# 最后修改：2026-XX-XX
# ============================================

label CH01_05_reasoning_clue:

    play music "audio/bgm/BM00_tension.ogg" fadein 1.0
    play ambient "audio/ambience/AM00_rain.ogg" fadein 2.0

    # ==== 林阙在雨中的小巷里推理 ====
    scene bg nanmen_night with TR00_dissolve
    show ef rain_overlay
    show mc coat serious at center
    pause 1.0

    mc_mono "现在——"
    mc_mono "我把所有线索摆在桌上。"

    pause 1.0

    # ==== 推理板 UI 模拟 ====
    # 实际开发中会用 screen 实现一个完整的推理板 UI
    # 当前用文本模拟其逻辑

    "{i}{color=#FFD700}【推理板】{/color}{/i}"
    pause 0.3

    "{i}{color=#A8C4F0}线索 1：叶岑桌上的盒子是粉色（叶遥确认）{/color}{/i}"
    "{i}{color=#A8C4F0}线索 2：叶岑三周前周五晚离开锦容轩，说"再也不回来"{/color}{/i}"
    "{i}{color=#A8C4F0}线索 3：锦容轩老板娘试图用十倍报酬收买林阙{/color}{/i}"
    "{i}{color=#A8C4F0}线索 4：幻容粉盒子分粉色（普通客户）/ 金色（被修士长期收下的VIP）{/color}{/i}"
    "{i}{color=#A8C4F0}线索 5：婚介所今晚名单上有叶岑——她将出席今晚的"双修宴会"{/color}{/i}"
    pause 1.5

    mc_mono "我必须用这五条，得出一个判断："

    pause 0.8

    mc_mono "叶岑今晚去的——到底是不是双修宴会？"

    pause 1.5

    # ==== 选项菜单 ====
    menu:
        "「她今晚会去双修宴会」":
            jump CH01_05_branch_a

        "「她今晚去的，不是双修宴会，是某个修士的'养所'」":
            jump CH01_05_branch_b

        "「线索不足，等明天再查」":
            jump CH01_05_branch_c


# ====================================
# 分支 A：错误推理
# ====================================
label CH01_05_branch_a:

    show mc thinking

    mc_mono "今晚的名单写着她要参加双修宴会。"
    mc_mono "婚介所是组织方。"
    mc_mono "我去双修宴会等她。"

    pause 1.5

    # 推理失败提示
    play sound "audle/se/SE00_buzzer_wrong.ogg"

    show mc surprise

    mc_mono "——等一下。"

    pause 0.8

    mc_mono "如果她真的去赴双修宴会——"
    mc_mono "她"今晚"才去——"
    mc_mono "那她"前两个礼拜"在哪里？"

    pause 1.0

    mc_mono "她三周前周五晚就离开了锦容轩。"
    mc_mono "她带走了一瓶幻容粉。"
    mc_mono "她说"再也不回来"。"

    pause 0.5

    mc_mono "如果只是去赴双修宴会——"
    mc_mono "她不需要带"一瓶"幻容粉。"
    mc_mono "她不需要"再也不回来"。"

    pause 1.0

    mc_mono "她已经在某个地方住了三个礼拜了。"
    mc_mono "今晚的"双修宴会"——"
    mc_mono "只是她每周一次的"陪赴"。"

    pause 1.0

    $ reasoning_failed += 1

    "{i}{color=#FF6B6B}【推理错误】容错次数 [reasoning_failed] / [reasoning_max_fail]{/color}{/i}"
    pause 1.5

    if reasoning_failed >= reasoning_max_fail:
        jump CH01_05_fail_out
    else:
        mc_mono "我不能这么早下结论。"
        mc_mono "重新想——"
        pause 1.0
        jump CH01_05_reasoning_clue


# ====================================
# 分支 B：正确推理
# ====================================
label CH01_05_branch_b:

    show mc serious

    mc_mono "她"住"在某个地方。"

    pause 1.0

    mc_mono "线索 1：她桌上的盒子是粉色——意味着她还在"普通客户"阶段。"
    mc_mono "线索 4：粉色盒子的女孩，还没被某个固定的修士长期收下。"

    pause 0.5

    mc_mono "但是——"

    pause 0.5

    mc_mono "线索 2：她三周前离开时带了一瓶幻容粉，说"再也不回来"。"
    mc_mono "线索 5：今晚她还要"赴约"。"

    pause 0.5

    mc_mono "如果她还在普通客户阶段，她不会"再也不回来"。"
    mc_mono "如果她已经被长期收下，她的盒子会换成金色。"

    pause 1.0

    mc_mono "答案只有一个——"

    pause 0.8

    mc_mono "她正在"被试用"。"

    pause 1.0

    mc_mono "她被某个修士看上了。"
    mc_mono "那个修士还没决定"长期收下"她，所以盒子还是粉色。"
    mc_mono "但那个修士已经把她安置在了一个"养所"——"
    mc_mono "一个介于"双修宴会"和"长期养护"之间的、试用期的住所。"

    pause 1.5

    mc_mono "她每周从"养所"被送出来一次，"
    mc_mono "去"双修宴会"——"
    mc_mono "向那个修士证明她还能取悦他。"

    pause 1.0

    mc_mono "等到那个修士彻底决定收下她——"
    mc_mono "她的盒子会换成金色。"
    mc_mono "她会从"养所"被搬到"长期养护所"。"

    pause 1.0

    mc_mono "再之后——"

    pause 0.5

    mc_mono "再之后，她会消失在双生宗的"双修资源采集系统"里。"

    pause 1.5

    show mc thinking

    mc_mono "线索 3：老板娘试图用十倍报酬收买。"
    mc_mono "意味着这条产业链每一个环节都拿提成。"
    mc_mono "她是分销商。"
    mc_mono "婚介所是中介。"
    mc_mono "今晚的"双修宴会"——"
    mc_mono "是验收会。"

    pause 1.5

    mc_mono "我今晚去"双修宴会"会找到她。"
    mc_mono "但找到她的那一刻——"
    mc_mono "如果那个修士在场，"
    mc_mono "我把她带走，意味着我跟那个修士正面冲突。"

    pause 1.0

    mc_mono "我打不过任何修士。"

    pause 1.0

    mc_mono "所以——"
    mc_mono "我不能在双修宴会上把她带走。"

    pause 0.8

    mc_mono "我必须找到那个"养所"。"
    mc_mono "在双修宴会之前。"
    mc_mono "趁她和那个修士都不在的时候，把她从"养所"接走。"

    pause 2.0

    play sound "audio/se/SE00_correct.ogg"

    "{i}{color=#7BFF8E}【推理正确】{/color}{/i}"
    pause 1.5

    $ reasoning_correct += 1
    $ reasoning_failed = 0  # 重置失败次数

    show mc serious

    mc_mono "现在的问题是——"
    mc_mono "怎么找到那个"养所"。"

    pause 1.0

    mc_mono "婚介所今晚把她从"养所"接出来，送到"双修宴会"。"
    mc_mono "我只要在他们接她的路上拦住接送车，就能找到"养所"位置。"

    pause 0.8

    mc_mono "婚介所的接送车——"
    mc_mono "我三个月前在巷子对面看了三个小时——"
    mc_mono "他们用同一辆深绿色的飞舟。"
    mc_mono "停在缘合婚介所后门。"

    pause 1.5

    mc_mono "今晚七点之前，我必须回到那个后门。"

    pause 1.5

    stop music fadeout 1.5
    stop ambient fadeout 2.0

    scene black with TR00_fade_long
    pause 1.5

    show text "{size=40}—— 当晚 · 七点零五分 ——{/size}\n\n{size=30}地点：缘合婚介所后门 · 监视位{/size}" at truecenter with TR00_dissolve
    pause 3.0
    hide text with TR00_dissolve

    scene black
    pause 0.5

    # 跳转下一节点
    jump SC01_06_aoshe_infiltration


# ====================================
# 分支 C：错误推理（保守）
# ====================================
label CH01_05_branch_c:

    show mc thinking

    mc_mono "线索不足。"
    mc_mono "我等明天再问问叶遥更多细节，明晚再行动。"

    pause 1.5

    play sound "audio/se/SE00_buzzer_wrong.ogg"

    show mc surprise

    mc_mono "——等一下。"

    pause 0.5

    mc_mono "今晚的名单上有她。"
    mc_mono "如果今晚她在双修宴会上被某个修士最终决定"收下"——"
    mc_mono "明天的她，已经不是今晚的她了。"

    pause 1.0

    mc_mono "明天的她，盒子会变成金色。"
    mc_mono "明天的她，会从"养所"被搬走。"
    mc_mono "明天的她，可能就再也找不到了。"

    pause 1.0

    mc_mono "我没有"明天"这个选项。"
    mc_mono "我只有今晚。"

    pause 1.0

    $ reasoning_failed += 1

    "{i}{color=#FF6B6B}【推理错误】容错次数 [reasoning_failed] / [reasoning_max_fail]{/color}{/i}"
    pause 1.5

    if reasoning_failed >= reasoning_max_fail:
        jump CH01_05_fail_out
    else:
        mc_mono "重新想——"
        pause 1.0
        jump CH01_05_reasoning_clue


# ====================================
# 容错耗尽：进入 BAD END
# ====================================
label CH01_05_fail_out:

    show mc tired

    mc_mono "我想错了。"
    mc_mono "我想了太久。"

    pause 1.0

    mc_mono "时间不会等我。"

    pause 1.5

    stop music fadeout 1.5
    stop ambient fadeout 2.0

    scene black with TR00_fade_long
    pause 2.0

    # 跳转共通 BAD END
    jump ED00_BD_case_failed
