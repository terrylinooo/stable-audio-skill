# stable-audio-skill

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · **日本語** · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

![stable-audio-skill](../assets/cover.webp)

コーディングエージェントに頼むだけで、自分のPCでゲームの効果音やBGMを作れます。**Claude Code** と **OpenAI Codex** 向けのスキルです。Stability AIが重みを公開している **Stable Audio 3** のモデルをローカルで実行し、モデルのインストールからプロンプトの作成、複数パターンの生成、ファイルの整理まで行います。

> 非公式のスキルです。Stability AIによる制作・推奨ではなく、同社との提携関係もありません。モデルの重みは同梱していません。ご自身でダウンロードし、Stability AIのライセンスに同意してください。

## この skill で作ったサンプル

この skill のテストで生成したファイルそのままです（音声をオンにしてください）。

**Claude Code** · `/stable-audio music relaxed lo-fi exploration music, 15 seconds` · Intel 内蔵 GPU

https://github.com/user-attachments/assets/8e461b8e-b74e-4d3d-82ff-05ced0b34ee6

**Codex** · `$stable-audio sfx metal treasure chest opening` · Intel 内蔵 GPU

https://github.com/user-attachments/assets/caba3c19-3e8c-4083-a413-00f91a60fed3

**Codex** · `$stable-audio sfx heavy wooden door slammed shut` · CPU

https://github.com/user-attachments/assets/543883de-b236-44f3-811b-64f22fe70c20

**`/stable-audio music`** · ボス戦 BGM、30 秒 · Intel 内蔵 GPU

https://github.com/user-attachments/assets/271f4e27-0337-4b54-b98e-449e26f501e3

## 検証記事と試聴サンプル

インストール前にどんな音が出るか聴いてみたい方は、以下の記事をご覧ください。どちらも検証結果を掲載しており、音声サンプルは記事内でそのまま再生できます。

- 効果音：[Stable Audio 3 Small SFXを試してみた](https://terryl.in/ja/blog/stable-audio-3-small-sfx)
- 音楽、ボーカルと歌詞、Intel GPUによる高速化：[Stable Audio 3で音楽生成を試してみた](https://terryl.in/ja/blog/stable-audio-3-music)

## できること

- 効果音（Small SFX）と音楽（Small。より長く、厚みのある曲にはMedium）を生成できます。
- 欲しい音はどの言語で説明しても構いません。エージェントが英語のプロンプトを書いて表示します。
- 1回のリクエストで標準では3パターン生成します。各パターンのシード値も記録するので、同じものを再生成できます。
- 効果音は無音部分をカットし、短いフェードアウトを加えます。音楽のラウドネスは -16 LUFS にそろえます。WAVとMP3で出力し、指定すればOGGでも出力できます。モデルが生成した未加工の音声も残ります。
- 出力フォルダーごとに簡単な `index.html` があり、全パターンを聴き比べられます。
- セットアップでは変更を加える前に、ダウンロードする内容、容量、保存先を表示して確認を取ります。生成はオフラインで行います。

## インストール

Claude Code：
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.claude/skills/stable-audio
```

Codex：
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.agents/skills/stable-audio
```

エージェントに直接頼むこともできます。
```
このスキルをインストールして：https://github.com/terrylinooo/stable-audio-skill
```

特定のプロジェクトだけで使う場合は、プロジェクト内の `.claude/skills/stable-audio`（Claude Code）または `.agents/skills/stable-audio`（Codex）にクローンしてください。スキルが表示されない場合は、エージェントを再起動してください。

動作に必要なのは Linux x86-64 または Apple Silicon 搭載の Mac（Windows では WSL2 を使用）、Python 3.9以上、`git`、[`uv`](https://docs.astral.sh/uv/)、MP3・OGGへの変換や後処理に使う `ffmpeg` です。

## 使い方

初回の呼び出しで実行環境を確認し、インストールするか尋ねます。インストールはユーザーの同意を得てから行います。

Claude Code：
```
/stable-audio doctor
/stable-audio setup
/stable-audio sfx 宇宙船の自動ドアがスライドして開く音
/stable-audio sfx 重いブーツで金属の床を歩く足音を5パターン
/stable-audio music 落ち着いたメインメニュー用のBGMを60秒
/stable-audio music 壮大なボス戦のBGMをGodot用にogg形式で
```

Codex（`/` の代わりに `$` を入力するか、`/skills` でスキルを選びます）：
```
$stable-audio doctor
$stable-audio setup
$stable-audio sfx 宇宙船の自動ドアがスライドして開く音
$stable-audio music 落ち着いたメインメニュー用のBGMを60秒
```

### 普通に頼むだけでも OK

コマンドは不要です。欲しい音を自分の言葉で伝えれば、Claude Code でも Codex でもこの skill を自動で使います。
```
ゲーム用にレーザー銃の発射音を作って
メインメニュー用の落ち着いた曲を 60 秒
コイン取得音を 5 パターン、Godot 用に ogg で
```

| サブコマンド | 内容 |
|---|---|
| `doctor` | ハードウェア、ディスク、ツール、インストール済みの項目を読み取り専用で確認する |
| `setup` | インストールの内容を表示し、ユーザーの同意を得てから実行する |
| `sfx` | 効果音を生成する（標準は3秒、3パターン） |
| `music` | 音楽を生成する（標準は30秒、3パターン。指定すればMediumを使用） |

ファイルはプロジェクト内の `./stable-audio-output/<time>-<name>/` に出力されます。

## ハードウェア

| バックエンド | 対応状況 | Smallで30秒の音楽を生成 |
|---|---|---|
| CPU（公式LiteRTビルド） | Linuxで動作確認済み | 約20秒 |
| Intel GPU（PyTorch XPU、fp16） | 実験的対応。Intel Core Ultra 5搭載のノートPC 1台で動作確認済み | 約2秒 |
| Apple Silicon 搭載の Mac（公式 MLX ビルド） | 実験的対応。このスキルでの動作は未確認 | — |
| Windows（WSL2 + CPU） | 動作未確認 | — |
| NVIDIA | 現時点では未対応 | — |

時間は同じノートPCで生成処理だけを計測したものです。Intel GPUバックエンドはダウンロード容量が大きく、Hugging Faceでアクセス制限付きのPyTorchの重みを取得する権限も必要です。詳しくは [references/hardware.md](../references/hardware.md)（英語）をご覧ください。

### Mac

Apple Silicon（M1 以降）を搭載した Mac では、`setup` が `mlx` バックエンドを選択し、Stability AI の公式 MLX ビルドを Mac の GPU で実行します。あらかじめ `git` と `uv` をインストールしてください（例：`brew install git uv ffmpeg`）。このスキルでの `mlx` バックエンドの動作は未確認です。うまく動かない場合は、CPU バックエンドを使ってください。
```
/stable-audio setup --backend cpu
```
Intel 搭載の Mac では、CPU バックエンドを試せます（動作未確認）。

### Windows

Windows でのネイティブ実行には対応していません。WSL2 を使ってください（動作未確認）。
1. PowerShell で `wsl --install` を実行し、PC を再起動します。このコマンドで Ubuntu がインストールされます。
2. Ubuntu 上で必要なツールとエージェント（Claude Code または Codex）をインストールします。
```
sudo apt update && sudo apt install -y git ffmpeg python3
curl -LsSf https://astral.sh/uv/install.sh | sh
```
3. Ubuntu 上で上記の Linux 用の `git clone` コマンドを実行してこのスキルをインストールし、同じく Ubuntu 上でエージェントを起動して、CPU バックエンドを使います。

### Codex で Intel GPU を使う

Codex のサンドボックスからは GPU にアクセスできないため、デフォルトではサンドボックス内で Intel GPU バックエンドが動作しません。Codex に確認を求められたときにサンドボックス外でのコマンド実行を許可するか、このスクリプトにだけ適用される Codex ルールを追加して常に許可できます。以下のコマンドでルールを出力します。
```
python3 ~/.agents/skills/stable-audio/scripts/stable_audio.py codex-rule
```
出力を `~/.codex/rules/stable-audio.rules` に保存して、Codex を再起動してください。Claude Code ではこの設定は不要です。

## できないこと

- 指定した歌詞のとおりに歌わせること。ボーカルを生成しても言葉として聞き取れず、中国語の歌詞にも対応していません。
- 英語以外のプロンプトを十分に理解すること。公式ドキュメントでは英語のプロンプトが使われているため、エージェントが英語で書きます。
- Smallで2分を超える音楽を生成すること（Mediumは最長6分20秒）。
- シームレスなループを保証すること。リリース前にループのつなぎ目を確認してください。

## ライセンス

- このスキルは [MIT](../LICENSE) ライセンスです。
- Stable Audio 3のモデルには Stability AI Community License が適用されます。研究・非商用目的では無料で利用でき、利用者とその関連企業の年間売上高が合計100万米ドル未満であれば、商用でも無料で利用できます。商用利用には <https://stability.ai/community-license> での登録が必要です。利用者とStability AIの間では、法律で認められる範囲で生成物は利用者に帰属します。概要は [references/license.md](../references/license.md)（英語）をご覧ください。この説明は法的助言ではありません。

## 著者のほかの記事

ゲーム開発に使えるAIツールについて、15言語で記事を公開しています。<https://terryl.in/ja/blog>
