# ============================================
# 节点类型：（系统文件，非剧本节点）
# 文件名：SC00_03_transitions.rpy
# 章节：系统 · 通用 · 转场效果定义
# ============================================

# ==== 通用转场 ====
define TR00_dissolve = Dissolve(0.5)
define TR00_dissolve_slow = Dissolve(1.5)
define TR00_fade = Fade(0.5, 0.0, 0.5)
define TR00_fade_long = Fade(1.0, 0.5, 1.5)
define TR00_pixellate = Pixellate(1.0, 5)
define TR00_flash_white = Fade(0.1, 0.1, 0.3, color="#FFFFFF")
define TR00_flash_black = Fade(0.1, 0.1, 0.3, color="#000000")

# ==== 共通线 · 第1章专用转场 ====
define TR01_glitch = MoveTransition(0.3)
define TR01_memory_flash = Fade(0.2, 0.3, 0.8, color="#FFFFFF")
