# stable-audio-skill

[English](../README.md) · **繁體中文** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

![stable-audio-skill](../assets/cover.webp)

對 AI 程式助手說一句話，就在自己的電腦上做出遊戲音效和背景音樂。這是給 **Claude Code** 和 **OpenAI Codex** 用的 skill，在本機執行 Stability AI 開放權重的 **Stable Audio 3** 模型：幫你安裝、寫提示詞、一次生成好幾個版本，再把檔案整理好。

> 非官方工具，不是 Stability AI 製作，也和 Stability AI 沒有合作或背書關係。這個 skill 不附模型權重，權重由你自己下載，並同意 Stability AI 的授權條款。

## 用這個 skill 做出來的聲音

測試這個 skill 時生成的檔案，沒有另外修改（請開聲音）。

**Claude Code** · `/stable-audio music relaxed lo-fi exploration music, 15 seconds` · Intel 內顯

https://github.com/user-attachments/assets/8e461b8e-b74e-4d3d-82ff-05ced0b34ee6

**Codex** · `$stable-audio sfx metal treasure chest opening` · Intel 內顯

https://github.com/user-attachments/assets/caba3c19-3e8c-4083-a413-00f91a60fed3

**Codex** · `$stable-audio sfx heavy wooden door slammed shut` · CPU

https://github.com/user-attachments/assets/543883de-b236-44f3-811b-64f22fe70c20

**`/stable-audio music`** · 頭目戰音樂，30 秒 · Intel 內顯

https://github.com/user-attachments/assets/271f4e27-0337-4b54-b98e-449e26f501e3

## 實測文章與試聽

想先聽聽看效果？兩篇文章都有實測結果，音檔可以直接在文章裡播放：

- 音效：[Stable Audio 3 Small SFX 實測](https://terryl.in/zh-tw/blog/stable-audio-3-small-sfx)
- 音樂、人聲與歌詞、Intel 內顯加速：[Stable Audio 3 音樂生成實測](https://terryl.in/zh-tw/blog/stable-audio-3-music)

## 可以做什麼

- 音效（Small SFX）和音樂（Small；要更長、更豐富的曲子用 Medium）。
- 用任何語言描述想要的聲音，AI 會寫成英文提示詞，並把提示詞給你看。
- 每次預設生成 3 個版本，每個版本都記下種子，之後可以重新生成同一個。
- 檔案整理好：音效剪掉頭尾靜音、加短淡出；音樂統一響度到 -16 LUFS；輸出 WAV 和 MP3（要的話加 OGG），模型的原始輸出也會保留。
- 每個輸出資料夾都有一個 `index.html`，可以把幾個版本放在一起比較著聽。
- 安裝前會先問你：先列出要下載什麼、多大、放在哪裡，你同意才安裝。生成時完全離線。

## 安裝

Claude Code：
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.claude/skills/stable-audio
```

Codex：
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.agents/skills/stable-audio
```

或直接跟 AI 說：
```
請幫我安裝這個 skill：https://github.com/terrylinooo/stable-audio-skill
```

只想在某個專案裡用的話，clone 到專案裡的 `.claude/skills/stable-audio`（Claude Code）或 `.agents/skills/stable-audio`（Codex）。如果沒看到這個 skill，重新啟動 AI 程式助手。

需要：Linux x86-64 或 Apple Silicon 的 Mac（Windows 透過 WSL2）、Python 3.9 以上、`git`、[`uv`](https://docs.astral.sh/uv/)，以及轉 MP3／OGG 和後製用的 `ffmpeg`。

## 使用

第一次使用時會先檢查你的電腦，再問你要不要安裝，你沒同意就不會裝任何東西。

Claude Code：
```
/stable-audio doctor
/stable-audio setup
/stable-audio sfx 科幻自動門打開的聲音
/stable-audio sfx 太空靴踩在金屬地板上的腳步聲，5 個版本
/stable-audio music 安靜的主選單音樂，60 秒
/stable-audio music 史詩感的頭目戰音樂，要給 Godot 用的 ogg
```

Codex（把 `/` 換成 `$`，或用 `/skills` 選這個 skill）：
```
$stable-audio doctor
$stable-audio setup
$stable-audio sfx 科幻自動門打開的聲音
$stable-audio music 安靜的主選單音樂，60 秒
```

### 也可以直接用說的

不用打指令。用自己的話描述想要的聲音，Claude Code 和 Codex 都會自己判斷要用這個 skill：
```
幫我做一個雷射槍射擊的遊戲音效
我要一段 60 秒、輕鬆的主選單音樂
撿金幣的音效給我 5 個版本，要 ogg 給 Godot 用
```

| 子指令 | 做什麼 |
|---|---|
| `doctor` | 只檢查不改東西：硬體、磁碟、工具、已安裝的內容 |
| `setup` | 先列出安裝計畫，你同意後才安裝 |
| `sfx` | 生成音效（預設 3 秒、3 個版本） |
| `music` | 生成音樂（預設 30 秒、3 個版本；指定時才用 Medium） |

檔案會放在專案裡的 `./stable-audio-output/<時間>-<名稱>/`。

## 硬體

| 後端 | 狀態 | Small 生成 30 秒音樂 |
|---|---|---|
| CPU（官方 LiteRT 版） | Linux 實測過 | 約 20 秒 |
| Intel 內顯（PyTorch XPU，fp16） | 實驗功能，在一台 Intel Core Ultra 5 筆電上測過 | 約 2 秒 |
| Apple Silicon Mac（官方 MLX 版） | 實驗功能，尚未用這個 skill 實測 | — |
| Windows（WSL2 + CPU） | 未實測 | — |
| NVIDIA | 尚未支援 | — |

時間只算生成，是在同一台筆電上量的。Intel 內顯版下載量比較大，而且要先在 Hugging Face 取得 PyTorch 權重的存取權限。詳細說明：[references/hardware.md](../references/hardware.md)（英文）。

### Mac

Apple Silicon 的 Mac（M1 以後）執行 `setup` 時會選 `mlx` 後端，用 Stability AI 官方的 MLX 版在 Mac 的 GPU 上生成。請先裝好 `git` 和 `uv`（例如 `brew install git uv ffmpeg`）。`mlx` 後端還沒用這個 skill 實測過，如果失敗，改用 CPU 版：
```
/stable-audio setup --backend cpu
```
Intel 的 Mac 可以試試 CPU 版（未實測）。

### Windows

不支援直接在 Windows 上安裝，請用 WSL2（未實測）：
1. 在 PowerShell 執行 `wsl --install`，重新開機後就會裝好 Ubuntu。
2. 在 Ubuntu 裡安裝工具和你的 AI 助手（Claude Code 或 Codex）：
```
sudo apt update && sudo apt install -y git ffmpeg python3
curl -LsSf https://astral.sh/uv/install.sh | sh
```
3. 在 Ubuntu 裡用上面 Linux 的 `git clone` 指令安裝這個 skill，在 Ubuntu 裡啟動 AI 助手，使用 CPU 版。

### 在 Codex 裡用 Intel 內顯

Codex 的沙盒會把顯示卡藏起來，所以預設情況下，內顯版在 Codex 裡會失敗。有兩種解法：Codex 詢問時，同意在沙盒外執行；或是加一條只適用這個程式的 Codex 規則，之後就不用每次同意。印出規則：
```
python3 ~/.agents/skills/stable-audio/scripts/stable_audio.py codex-rule
```
把輸出存成 `~/.codex/rules/stable-audio.rules`，再重新啟動 Codex。Claude Code 不需要這個步驟。

## 做不到的事

- 照你給的歌詞唱。人聲會是聽不出字的聲音質感，中文歌詞不能用。
- 保證看得懂非英文的提示詞。官方的提示詞範例都是英文，所以由 AI 幫你寫成英文。
- 用 Small 生成超過 2 分鐘的音樂（Medium 最長 6 分 20 秒）。
- 保證能無縫循環。放進遊戲前，請先確認循環接點。

## 授權

- 這個 skill：[MIT](../LICENSE)。
- Stable Audio 3 模型：Stability AI Community License。研究、非商業用途可以免費使用；你和關係企業合計年營收低於 100 萬美元時，也可以免費商用，但商用前必須到 <https://stability.ai/community-license> 登記。在你和 Stability AI 之間，生成的內容在法律允許的範圍內歸你所有。重點整理：[references/license.md](../references/license.md)（英文）。以上不是法律意見。

## 作者的其他文章

AI 遊戲開發工具的實測文章，有 15 種語言：<https://terryl.in/zh-tw/blog>
