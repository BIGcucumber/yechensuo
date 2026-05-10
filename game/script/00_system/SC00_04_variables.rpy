# ============================================
# 节点类型：（系统文件，非剧本节点）
# 文件名：SC00_04_variables.rpy
# 章节：系统 · 通用 · 全局变量定义
# 用途：定义所有跨章节使用的变量
# ============================================

default route_chosen = None         # 当前路线："yy"/"wz"/"zc"/"qy"/"true"/None

# ==== 女主好感度 ====
default yy_affection = 0
default wz_affection = 0
default zc_affection = 0
default qy_affection = 0

# ==== 推理系统 ====
default reasoning_correct = 0       # 总正确推理次数
default reasoning_failed = 0        # 当前推理累计失败次数（每个推理节点重置）
default reasoning_max_fail = 3      # 单次推理最大容错次数

# ==== 共通线第1章 · 线索收集 ====
default clue_yecen_left_time = False         # 叶岑离开时间
default clue_salon_owner_lying = False       # 锦容轩老板娘试图收买
default clue_huanrongfen_box_color = False   # 幻容粉盒子分粉色/金色
default clue_marriage_agency_list = False    # 婚介所今晚名单
default clue_box_was_pink = False            # 叶遥确认妹妹的盒子是粉色

# ==== 永久数据（跨周目保留） ====
default persistent.cg_unlocked = set()       # 已解锁 CG 列表
default persistent.endings_seen = set()      # 已通关结局列表
default persistent.achievements = set()      # 成就列表

# ==== 推理板用 ====
default selected_clues = []                  # 推理板上玩家选中的线索
