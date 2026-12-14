# 视觉风格蒸馏器 · kv-style-distiller

把客户的参考图和活动需求转成可选的原创主视觉（KV）方案。适用于活动海报、节庆视觉、品牌发布和产品宣传。

上传参考图后，告诉 Codex 哪些内容必须保留、哪些只借鉴质感。默认先选案，确认后再出图。也可以直接要求按推荐方案生成。

## 安装到 Codex

需要 Git 和该仓库的读取权限。已经装有同名技能时请先检查原目录，避免覆盖本地修改。

**Windows PowerShell**

```powershell
git clone https://github.com/397313820/kv-style-distiller.git "$HOME\.codex\skills\kv-style-distiller"
```

**macOS / Linux**

```bash
git clone https://github.com/397313820/kv-style-distiller.git "${CODEX_HOME:-$HOME/.codex}/skills/kv-style-distiller"
```

也可以在 GitHub 点击 **Code → Download ZIP**，解压并将目录改名为 `kv-style-distiller`，放到 Codex 的 `skills` 目录。确认 `kv-style-distiller/SKILL.md` 直接可见。如果设置了 `CODEX_HOME`，请使用该目录下的 `skills`。

重新打开 Codex，输入 `$kv-style-distiller` 调用。如果只想用离线选案页，直接跳到下方的生成命令。

## 第一次使用

**1. 上传参考图，复制以下示例，换成自己的需求。**

```text
$kv-style-distiller 请根据参考图设计一张原创活动主视觉，先给我选案。
主题：山海听风
副标题：夏夜音乐会
用途：舞台主屏，横版 16:9
气质：清透、浪漫、安静
参考图只借鉴纸张肌理和冷暖关系。保留我的标题原文。
不要沿用参考图中的标志、人物、文案和构图。
请生成可交互的离线选案页。
```

**2. 选方案。** 完整提案通常包含 5 个关键词、3 个原创母题、5 组文案、2 种构图和 3 套配色。已经指定的部分会直接锁定。可以按编号回复，也可以用自然语言。

```text
用 A 主 + C 辅，F01 构图，P02 配色。主副标题沿用原文，先看构图。
```

**3. 确认出图。**

```text
按确认的组合直接出图。主标题分两行，右侧主体位置不变，另外保留一张无字底图。
```

想跳过选案时，在第一条需求里加上「按推荐方案直接出图」。正式生图需要当前环境有可用的图像生成工具。没有工具时，技能会提供制作指令和排版参数。

## 生成离线选案页

只需 Python 3 标准库，已用 Python 3.12 测试。在仓库根目录运行以下命令。

```bash
python scripts/board.py assets/example.json board.html
```

如果系统使用 `python3` 或 `py`，替换命令开头的 `python` 即可。双击打开生成的 `board.html`，切换母题、文案、构图和配色，点击「复制出图指令」并粘贴到对话中。页面展示构图示意，不会自动生图。

### 换成自己的项目

复制 [assets/example.json](assets/example.json) 为仓库根目录下的 `project.json`，替换示例内容，再运行 `python scripts/board.py project.json preview.html`。输出文件名请另取，保留原始模板 `assets/board.html`。

| 字段 | 填写方式 |
| --- | --- |
| title / brief / concept / ratio | 项目名、需求、核心创意及比例，如 `16:9` |
| motifs | 母题列表。换项目时替换或清空示例的 shape 路径，避免沿用羊的剪影 |
| words | main 和 sub 分别是主副标题。无字版保留一组，两项都用空字符串 |
| frames | hero 和 type 分别是主体区与标题区，按左、上、宽、高填写 0 到 100 的百分数。line 为动线 SVG 路径 |
| palettes | 每组五色，每色依次为色名、HEX、面积百分数、用途，合计 100% |
| pick | 依次选择主母题、辅助母题、文案、构图、配色，如 `["A","","W01","F01","P02"]`。空字符串表示不加辅助母题 |
| style / typography / avoid | 材质与光影、文字排版、需要避开的元素 |

页面会内嵌项目数据。分享前请检查客户信息、内部备注和未公开文案。

## 文件说明

- [SKILL.md](SKILL.md) 包含完整创意流程、参考图分析和交付检查。
- [agents/openai.yaml](agents/openai.yaml) 定义技能显示名称与默认提示语。
- [scripts/board.py](scripts/board.py) 校验项目数据并生成独立 HTML。
- [assets/board.html](assets/board.html) 是生成器使用的页面模板。
