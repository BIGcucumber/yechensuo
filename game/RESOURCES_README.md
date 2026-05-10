# 资源目录说明

本目录及所有子目录在 MVP 阶段几乎完全是空的。这是正常的——剧本和设计先行，美术/音频资源会陆续补入。

## 命名格式（必读）

所有资源文件必须遵循 `[Type][Chapter]_[Sep]_[Slug].[ext]` 格式。

详见 `/docs/design/04_开发规范_v3.md`。

## 当前已建立的子目录

```
game/
├── images/
│   ├── bg/          ← 背景图（BG##_##_*.png/.jpg）
│   ├── cg/          ← CG（CG##_##_*.png）
│   ├── chara/       ← 立绘（CR00_*简称*_*.png，按角色分子目录）
│   │   ├── linque/
│   │   ├── yeyao/
│   │   ├── wenzhi/
│   │   ├── zhuangcen/
│   │   ├── qiaoyuan/
│   │   ├── yecen/
│   │   ├── linmo/
│   │   ├── yanzi/
│   │   ├── yingzhen/
│   │   └── yuanyan/
│   ├── ui/          ← UI 元素（UI00_*.png）
│   ├── effect/      ← 特效（EF00_*.png）
│   ├── document/    ← 剧情中出现的图片文档（DC##_##_*.png）
│   └── logo/        ← Logo / 标题（LG00_*.png）
├── audio/
│   ├── bgm/         ← BGM（BM##_##_*.ogg）
│   ├── se/          ← 音效（SE00_*.ogg）
│   ├── ambience/    ← 环境音（AM00_*.ogg）
│   └── voice/       ← 语音（VO##_##_*.ogg，首作预留未启用）
├── gui/             ← Ren'Py UI 配置
├── fonts/           ← 字体文件（FN00_*.ttf/.otf）
└── tl/              ← 翻译文件（日文化/英文化时使用）
```

## 测试期建议

在拿到正式美术资源之前，可以用以下方式让剧本跑起来：

1. **占位立绘**：用纯色矩形（带角色名字）代替
2. **占位背景**：用纯色或者从素材网站找免费图临时用
3. **占位 BGM**：用免费 BGM 素材库（如 Pixabay、FreePD）

注意：**所有占位资源必须按规范命名**，正式资源到位后直接覆盖即可。
