# ============================================
# 节点类型：（系统文件，非剧本节点）
# 文件名：SC00_01_characters.rpy
# 章节：系统 · 通用 · 角色定义
# ============================================

# ==== 主角 · 林阙 ====
define mc = Character(
    "林阙",
    color="#7BA7FF",
    what_prefix='"',
    what_suffix='"'
)
define mc_mono = Character(
    None,
    what_color="#A8C4F0",
    what_italic=True
)

# ==== 女主 ====
define yy = Character("叶遥", color="#FFD8A8")
define wz = Character("闻知", color="#A8D8FF")
define zc = Character("庄岑", color="#C4C4C4")
define qy = Character("乔鸢", color="#E8D5FF")

# ==== 配角与反派 ====
define yc = Character("叶岑", color="#FFE0B8")
define lm = Character("林漠", color="#FFC0CB")
define yz = Character("严姿", color="#D8A8C4")
define yj = Character("莺真君", color="#C4A8D8")
define yyan = Character("袁砚", color="#A8C4D8")

# ==== 通用 ====
define narrator = Character(None, what_italic=True)
define unknown = Character("???", color="#888888")
define salon_owner = Character("老板娘", color="#B89E8E")
define agency_clerk = Character("接待员", color="#999999")
