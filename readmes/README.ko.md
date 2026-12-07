# stable-audio-skill

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · **한국어** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

![stable-audio-skill](../assets/cover.webp)

코딩 에이전트에 한마디만 하면 내 컴퓨터에서 게임 효과음과 배경 음악을 만들 수 있습니다. **Claude Code**와 **OpenAI Codex**용 스킬로, Stability AI가 가중치를 공개한 **Stable Audio 3** 모델을 로컬에서 실행합니다. 모델 설치부터 프롬프트 작성, 여러 버전 생성, 파일 정리까지 처리합니다.

> 비공식 스킬입니다. Stability AI가 제작하거나 공식적으로 권장하는 도구가 아니며, Stability AI와 제휴 관계도 없습니다. 모델 가중치는 스킬에 포함되어 있지 않습니다. 직접 다운로드하고 Stability AI의 라이선스에 동의해야 합니다.

## 이 skill로 만든 샘플

이 skill을 테스트하며 생성한 파일 그대로입니다(소리를 켜 주세요).

**Claude Code** · `/stable-audio music relaxed lo-fi exploration music, 15 seconds` · Intel 내장 GPU

https://github.com/user-attachments/assets/8e461b8e-b74e-4d3d-82ff-05ced0b34ee6

**Codex** · `$stable-audio sfx metal treasure chest opening` · Intel 내장 GPU

https://github.com/user-attachments/assets/caba3c19-3e8c-4083-a413-00f91a60fed3

**Codex** · `$stable-audio sfx heavy wooden door slammed shut` · CPU

https://github.com/user-attachments/assets/543883de-b236-44f3-811b-64f22fe70c20

**`/stable-audio music`** · 보스전 음악, 30초 · Intel 내장 GPU

https://github.com/user-attachments/assets/271f4e27-0337-4b54-b98e-449e26f501e3

## 테스트 결과와 오디오 샘플

설치하기 전에 어떤 소리가 나는지 궁금하다면 아래 글을 살펴보세요. 두 글 모두 테스트 결과를 담고 있으며, 오디오 샘플은 글에서 바로 재생할 수 있습니다.

- 효과음 [Stable Audio 3 Small SFX 사용기](https://terryl.in/ko/blog/stable-audio-3-small-sfx)
- 음악, 보컬과 가사, Intel GPU 가속을 다룬 [Stable Audio 3 음악 생성 사용기](https://terryl.in/ko/blog/stable-audio-3-music)

## 주요 기능

- 효과음(Small SFX)과 음악(Small)을 생성합니다. 더 길고 풍성한 곡에는 Medium을 쓸 수 있습니다.
- 원하는 소리를 어떤 언어로 설명하든 에이전트가 영어 프롬프트를 작성해 보여 줍니다.
- 요청당 기본 3가지 버전을 생성합니다. 버전별 시드를 기록하므로 같은 결과를 다시 생성할 수 있습니다.
- 효과음의 무음 구간을 잘라 내고 짧은 페이드아웃을 적용합니다. 음악의 라우드니스는 -16 LUFS로 맞춥니다. WAV와 MP3로 출력하며, 요청하면 OGG로도 출력합니다. 모델이 생성한 원본 파일도 보관합니다.
- 출력 폴더마다 간단한 `index.html`이 있어 모든 버전을 들어 보고 비교할 수 있습니다.
- 설치 전에 다운로드할 항목과 용량, 저장 위치를 보여 주고 확인을 받습니다. 생성은 오프라인에서 진행됩니다.

## 설치

Claude Code
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.claude/skills/stable-audio
```

Codex
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.agents/skills/stable-audio
```

에이전트에 바로 설치를 부탁해도 됩니다.
```
이 스킬을 설치해 줘: https://github.com/terrylinooo/stable-audio-skill
```

특정 프로젝트에서만 사용하려면 프로젝트 안의 `.claude/skills/stable-audio`(Claude Code) 또는 `.agents/skills/stable-audio`(Codex) 경로에 복제하세요. 스킬이 표시되지 않으면 에이전트를 다시 시작하세요.

Linux x86-64 또는 Apple Silicon 탑재 Mac(Windows에서는 WSL2 사용), Python 3.9 이상, `git`, [`uv`](https://docs.astral.sh/uv/), MP3·OGG 변환과 후처리에 쓰는 `ffmpeg`가 필요합니다.

## 사용 방법

처음 호출하면 시스템을 확인하고 설치할지 묻습니다. 설치는 사용자가 동의한 뒤에 진행됩니다.

Claude Code
```
/stable-audio doctor
/stable-audio setup
/stable-audio sfx 우주선의 자동문이 옆으로 미끄러지며 열리는 소리
/stable-audio sfx 묵직한 부츠를 신고 금속 바닥을 걷는 발소리, 5가지 버전
/stable-audio music 잔잔한 메인 메뉴 배경 음악, 60초
/stable-audio music 웅장한 보스전 배경 음악, Godot에서 쓸 ogg 형식
```

Codex(`/` 대신 `$`를 입력하거나 `/skills`에서 스킬을 선택하세요)
```
$stable-audio doctor
$stable-audio setup
$stable-audio sfx 우주선의 자동문이 옆으로 미끄러지며 열리는 소리
$stable-audio music 잔잔한 메인 메뉴 배경 음악, 60초
```

### 그냥 말로 해도 됩니다

명령어가 필요 없습니다. 원하는 소리를 평소 말투로 설명하면 Claude Code와 Codex 모두 알아서 이 skill을 사용합니다.
```
게임용 레이저 총 발사 효과음 만들어 줘
메인 메뉴에 쓸 차분한 음악 60초 필요해
코인 획득 효과음 5가지 버전, Godot용 ogg로
```

| 하위 명령 | 기능 |
|---|---|
| `doctor` | 하드웨어, 디스크, 도구, 설치된 항목을 읽기 전용으로 확인 |
| `setup` | 설치 계획을 보여 주고 사용자 동의를 받은 뒤 설치 |
| `sfx` | 효과음 생성(기본 3초, 3가지 버전) |
| `music` | 음악 생성(기본 30초, 3가지 버전. 요청 시 Medium 사용) |

파일은 프로젝트의 `./stable-audio-output/<time>-<name>/`에 저장됩니다.

## 하드웨어

| 백엔드 | 지원 상태 | Small로 30초 음악 생성 |
|---|---|---|
| CPU(공식 LiteRT 빌드) | Linux에서 테스트 완료 | 약 20초 |
| Intel GPU(PyTorch XPU, fp16) | 실험적 지원. Intel Core Ultra 5 노트북 1대에서 테스트 | 약 2초 |
| Apple Silicon 탑재 Mac(공식 MLX 빌드) | 실험적 지원. 이 스킬에서는 아직 테스트하지 않음 | — |
| Windows(WSL2 + CPU) | 테스트하지 않음 | — |
| NVIDIA | 아직 지원하지 않음 | — |

같은 노트북에서 생성에 걸린 시간만 측정했습니다. Intel GPU 백엔드는 다운로드 용량이 더 크며, Hugging Face에서 접근이 제한된 PyTorch 가중치를 받을 권한이 필요합니다. 자세한 내용은 [references/hardware.md](../references/hardware.md)(영어)를 참고하세요.

### Mac

Apple Silicon(M1 이상)을 탑재한 Mac에서는 `setup`이 `mlx` 백엔드를 선택합니다. 이 백엔드는 Stability AI의 공식 MLX 빌드를 Mac의 GPU에서 실행합니다. 먼저 `git`과 `uv`를 설치하세요(예: `brew install git uv ffmpeg`). 이 스킬에서는 아직 `mlx` 백엔드를 테스트하지 않았습니다. 실행에 실패하면 CPU 백엔드를 사용하세요.
```
/stable-audio setup --backend cpu
```
Intel 프로세서가 탑재된 Mac에서는 CPU 백엔드를 시도해 볼 수 있습니다(테스트하지 않음).

### Windows

Windows에서 직접 실행하는 방식은 지원하지 않습니다. WSL2를 사용하세요(테스트하지 않음).
1. PowerShell에서 `wsl --install`을 실행한 뒤 컴퓨터를 다시 시작하세요. 이 명령으로 Ubuntu가 설치됩니다.
2. Ubuntu에서 필요한 도구와 에이전트(Claude Code 또는 Codex)를 설치하세요.
```
sudo apt update && sudo apt install -y git ffmpeg python3
curl -LsSf https://astral.sh/uv/install.sh | sh
```
3. Ubuntu에서 위의 Linux용 `git clone` 명령으로 이 스킬을 설치한 다음, Ubuntu에서 에이전트를 실행하고 CPU 백엔드를 사용하세요.

### Codex에서 Intel GPU 사용하기

Codex의 샌드박스에서는 GPU에 접근할 수 없어 기본 설정으로는 샌드박스 안에서 Intel GPU 백엔드가 작동하지 않습니다. Codex가 승인을 요청할 때 샌드박스 밖에서 명령을 실행하도록 허용하거나, 이 스크립트에만 적용되는 Codex 규칙을 추가해 항상 허용할 수 있습니다. 다음 명령으로 규칙을 출력합니다.
```
python3 ~/.agents/skills/stable-audio/scripts/stable_audio.py codex-rule
```
출력 내용을 `~/.codex/rules/stable-audio.rules`에 저장한 뒤 Codex를 다시 시작하세요. Claude Code에서는 이 설정이 필요하지 않습니다.

## 제한 사항

- 입력한 가사대로 노래를 부를 수 없습니다. 보컬에서 단어를 알아들을 수 없으며, 중국어 가사도 지원하지 않습니다.
- 영어 이외의 언어로 작성한 프롬프트는 잘 이해하지 못합니다. 공식 문서에서 영어 프롬프트를 사용하므로 에이전트가 대신 영어로 작성합니다.
- Small로는 2분이 넘는 음악을 만들 수 없습니다(Medium은 최대 6분 20초).
- 끊김 없는 루프를 보장할 수 없습니다. 출시 전에 반복 구간의 연결 지점을 확인하세요.

## 라이선스

- 이 스킬에는 [MIT](../LICENSE) 라이선스가 적용됩니다.
- Stable Audio 3 모델에는 Stability AI Community License가 적용됩니다. 연구 및 비상업적 용도로는 무료로 사용할 수 있습니다. 사용자와 계열사의 연간 매출을 합산해 100만 달러(USD) 미만이면 상업적 용도로도 무료로 사용할 수 있으며, 상업적으로 사용하려면 <https://stability.ai/community-license>에 등록해야 합니다. 사용자와 Stability AI 사이에서 생성물은 법이 허용하는 범위 내에서 사용자에게 귀속됩니다. 요약은 [references/license.md](../references/license.md)(영어)를 참고하세요. 이 설명은 법률 자문이 아닙니다.

## 작성자의 다른 글

게임 개발에 쓰는 AI 도구에 관한 글을 15개 언어로 읽을 수 있습니다. <https://terryl.in/ko/blog>
