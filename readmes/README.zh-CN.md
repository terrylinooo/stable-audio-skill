# stable-audio-skill

[English](../README.md) · [繁體中文](README.zh-TW.md) · **简体中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

![stable-audio-skill](../assets/cover.webp)

跟编程助手说一声，就能在自己的电脑上制作游戏音效和背景音乐。这个 skill 适用于 **Claude Code** 和 **OpenAI Codex**，在本地运行 Stability AI 的开放权重模型 **Stable Audio 3**，帮你安装模型、编写提示词、生成多个版本，再把文件整理好。

> 这是非官方工具。它并非由 Stability AI 开发，与 Stability AI 无关联，也未获得其背书。这个 skill 不包含模型权重，需要你自行下载并接受 Stability AI 的许可条款。

## 用这个 skill 生成的声音

测试这个 skill 时生成的文件，没有另外修改（请打开声音）。

**Claude Code** · `/stable-audio music relaxed lo-fi exploration music, 15 seconds` · Intel 核显

https://github.com/user-attachments/assets/8e461b8e-b74e-4d3d-82ff-05ced0b34ee6

**Codex** · `$stable-audio sfx metal treasure chest opening` · Intel 核显

https://github.com/user-attachments/assets/caba3c19-3e8c-4083-a413-00f91a60fed3

**Codex** · `$stable-audio sfx heavy wooden door slammed shut` · CPU

https://github.com/user-attachments/assets/543883de-b236-44f3-811b-64f22fe70c20

**`/stable-audio music`** · Boss 战音乐，30 秒 · Intel 核显

https://github.com/user-attachments/assets/271f4e27-0337-4b54-b98e-449e26f501e3

## 实测与试听

想在安装前先听听效果？两篇文章都提供了实测结果，音频可以直接在文章里播放。

- 音效：[Stable Audio 3 Small SFX 实测](https://terryl.in/zh-cn/blog/stable-audio-3-small-sfx)
- 音乐、人声和歌词、Intel 显卡加速：[Stable Audio 3 音乐生成实测](https://terryl.in/zh-cn/blog/stable-audio-3-music)

## 能做什么

- 生成音效（Small SFX）和音乐（Small，想要更长、层次更丰富的曲目可用 Medium）。
- 可以用任何语言描述想要的声音，编程助手会写成英文提示词，并展示给你看。
- 每次默认生成 3 个版本，并记录各自的随机种子，方便你重新生成同一个版本。
- 自动整理音频文件。音效会去掉静音并加上短淡出，音乐响度会统一到 -16 LUFS。输出 WAV 和 MP3（也可指定 OGG），同时保留模型的原始输出。
- 每个输出文件夹里都有一个简单的 `index.html`，方便你试听和对比各个版本。
- 安装前会先列出下载内容、大小和存放位置，经你确认后才会进行更改。生成时全程离线。

## 安装

Claude Code：
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.claude/skills/stable-audio
```

Codex：
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.agents/skills/stable-audio
```

也可以直接对编程助手说：
```
帮我安装这个 skill：https://github.com/terrylinooo/stable-audio-skill
```

如果只想在某个项目里使用，请克隆到该项目下的 `.claude/skills/stable-audio`（Claude Code）或 `.agents/skills/stable-audio`（Codex）。如果找不到这个 skill，重启编程助手。

需要 Linux x86-64 或搭载 Apple 芯片的 Mac（Windows 通过 WSL2 运行）、Python 3.9 或更高版本、`git`、[`uv`](https://docs.astral.sh/uv/)，以及用于 MP3、OGG 转码和后期处理的 `ffmpeg`。

## 使用方法

第一次调用时会先检查系统，再询问是否安装。只有你同意后才会安装。

Claude Code：
```
/stable-audio doctor
/stable-audio setup
/stable-audio sfx 科幻舱门滑开的声音
/stable-audio sfx 厚重靴子踩在金属地板上的脚步声，5 个版本
/stable-audio music 舒缓的主菜单配乐，60 秒
/stable-audio music 史诗感的 Boss 战配乐，给 Godot 用的 ogg
```

Codex（用 `$` 代替 `/`，也可以用 `/skills` 选择这个 skill）：
```
$stable-audio doctor
$stable-audio setup
$stable-audio sfx 科幻舱门滑开的声音
$stable-audio music 舒缓的主菜单配乐，60 秒
```

### 也可以直接说

不用输入命令。用自己的话描述想要的声音，Claude Code 和 Codex 都会自己判断要用这个 skill：
```
帮我做一个激光枪射击的游戏音效
我要一段 60 秒、轻松的主菜单音乐
捡金币的音效给我 5 个版本，要 ogg 给 Godot 用
```

| 子命令 | 用途 |
|---|---|
| `doctor` | 以只读方式检查硬件、磁盘、工具和已安装的内容 |
| `setup` | 展示安装计划，经你同意后再安装 |
| `sfx` | 生成音效（默认 3 秒、3 个版本） |
| `music` | 生成音乐（默认 30 秒、3 个版本，可指定使用 Medium） |

输出文件保存在项目的 `./stable-audio-output/<time>-<name>/` 下。

## 硬件

| 后端 | 支持情况 | Small 生成 30 秒音乐 |
|---|---|---|
| CPU（官方 LiteRT 版） | 已在 Linux 上测试 | 约 20 秒 |
| Intel 显卡（PyTorch XPU，fp16） | 实验性支持，已在一台 Intel Core Ultra 5 笔记本上测试 | 约 2 秒 |
| 搭载 Apple 芯片的 Mac（官方 MLX 版） | 实验性支持，尚未在此技能中测试 | — |
| Windows（WSL2 + CPU） | 未测试 | — |
| NVIDIA | 暂不支持 | — |

耗时在同一台笔记本上测得，只计生成时间。Intel 显卡后端的下载量更大，还需要在 Hugging Face 上获得受限 PyTorch 权重的访问权限。详见 [references/hardware.md](../references/hardware.md)（英文）。

### Mac

在搭载 Apple 芯片（M1 或更新型号）的 Mac 上，`setup` 会选择 `mlx` 后端，通过 Stability AI 的官方 MLX 版在 Mac 的 GPU 上生成音频。请先安装 `git` 和 `uv`（例如运行 `brew install git uv ffmpeg`）。此技能尚未测试过 `mlx` 后端。如果运行失败，请改用 CPU 后端：
```
/stable-audio setup --backend cpu
```
搭载 Intel 处理器的 Mac 可以尝试使用 CPU 后端（未测试）。

### Windows

暂不支持在 Windows 上原生运行，请使用 WSL2（未测试）：
1. 在 PowerShell 中运行 `wsl --install`，然后重启电脑。该命令会安装 Ubuntu。
2. 在 Ubuntu 中安装所需工具和你的 AI 助手（Claude Code 或 Codex）：
```
sudo apt update && sudo apt install -y git ffmpeg python3
curl -LsSf https://astral.sh/uv/install.sh | sh
```
3. 在 Ubuntu 中运行上面的 Linux `git clone` 命令来安装此技能，然后在 Ubuntu 中启动 AI 助手，使用 CPU 后端。

### 在 Codex 中使用 Intel 显卡

Codex 沙箱无法访问显卡，因此 Intel 显卡后端默认无法在沙箱内运行。你可以在 Codex 请求批准时允许它在沙箱外运行命令，也可以添加一条仅适用于此脚本的 Codex 规则，今后就无需逐次批准。运行以下命令输出规则：
```
python3 ~/.agents/skills/stable-audio/scripts/stable_audio.py codex-rule
```
将输出保存为 `~/.codex/rules/stable-audio.rules`，然后重启 Codex。Claude Code 无需此设置。

## 有哪些限制

- 无法按你提供的歌词演唱。生成的人声听不清字，也不支持中文歌词。
- 模型对非英文提示词的理解有限。官方文档里的提示词用的是英文，所以编程助手会替你编写英文提示词。
- Small 无法生成超过 2 分钟的音乐（Medium 最长为 6 分 20 秒）。
- 无法保证无缝循环。发布前请检查循环衔接处。

## 许可证

- 这个 skill 采用 [MIT](../LICENSE) 许可证。
- Stable Audio 3 模型采用 Stability AI Community License。研究和非商业用途可免费使用。你和关联企业的合计年营收低于 100 万美元时，也可免费商用，但商用必须到 <https://stability.ai/community-license> 登记。在你与 Stability AI 之间，生成内容在法律允许的范围内归你所有。许可摘要见 [references/license.md](../references/license.md)（英文）。以上内容不构成法律意见。

## 作者的其他文章

关于 AI 游戏开发工具的文章，提供 15 种语言版本。<https://terryl.in/zh-cn/blog>
