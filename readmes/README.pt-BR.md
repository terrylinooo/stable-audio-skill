# stable-audio-skill

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · **Português** · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

![stable-audio-skill](../assets/cover.webp)

Crie efeitos sonoros e músicas de fundo para seus jogos no seu próprio computador. É só pedir ao seu assistente de programação. Esta skill para **Claude Code** e **OpenAI Codex** roda localmente os modelos de pesos abertos **Stable Audio 3**, da Stability AI. Ela instala os modelos, escreve o prompt, gera várias versões e prepara os arquivos de áudio.

> Ferramenta não oficial. A Stability AI não criou nem endossou esta skill e não tem vínculo com ela. Os pesos dos modelos não vêm com a skill. Você baixa os pesos por conta própria e aceita a licença da Stability AI.

## Amostras feitas com este skill

Geradas nos testes deste skill, do jeito que ele salvou (ative o som).

**Claude Code** · `/stable-audio music relaxed lo-fi exploration music, 15 seconds` · GPU Intel

https://github.com/user-attachments/assets/8e461b8e-b74e-4d3d-82ff-05ced0b34ee6

**Codex** · `$stable-audio sfx metal treasure chest opening` · GPU Intel

https://github.com/user-attachments/assets/caba3c19-3e8c-4083-a413-00f91a60fed3

**Codex** · `$stable-audio sfx heavy wooden door slammed shut` · CPU

https://github.com/user-attachments/assets/543883de-b236-44f3-811b-64f22fe70c20

**`/stable-audio music`** · música de chefe, 30 s · GPU Intel

https://github.com/user-attachments/assets/271f4e27-0337-4b54-b98e-449e26f501e3

## Testes e amostras de áudio

Quer ouvir o resultado antes de instalar? Os dois artigos trazem os resultados dos testes e amostras de áudio que você pode reproduzir na própria página.

- Efeitos sonoros — [Stable Audio 3 Small SFX na prática](https://terryl.in/pt/blog/stable-audio-3-small-sfx)
- Música, vocais e letras, aceleração com GPU Intel — [Geração de música com Stable Audio 3 na prática](https://terryl.in/pt/blog/stable-audio-3-music)

## O que faz

- Gera efeitos sonoros com Small SFX e música com Small ou com Medium, para faixas mais longas e elaboradas.
- Descreva o som no idioma que quiser. O assistente escreve o prompt em inglês e mostra o texto para você.
- Por padrão, cada pedido gera 3 versões. A seed de cada uma fica registrada para que você possa gerá-la novamente.
- Nos efeitos sonoros, corta os trechos de silêncio e aplica um fade-out curto. Na música, normaliza a sonoridade para -16 LUFS. Exporta em WAV e MP3 (OGG se você pedir) e também mantém a saída original do modelo.
- Cada pasta de saída tem um pequeno arquivo `index.html` para ouvir e comparar todas as versões.
- Antes de fazer qualquer alteração, a configuração mostra o que será baixado, o tamanho dos downloads e onde os arquivos serão salvos, e pede sua confirmação. A geração funciona offline.

## Instalação

No Claude Code
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.claude/skills/stable-audio
```

No Codex
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.agents/skills/stable-audio
```

Você também pode pedir a instalação ao assistente.
```
Instale esta skill: https://github.com/terrylinooo/stable-audio-skill
```

Para usar a skill em um só projeto, clone o repositório em `.claude/skills/stable-audio` (Claude Code) ou `.agents/skills/stable-audio` (Codex) dentro do projeto. Se a skill não aparecer, reinicie o assistente.

Você precisa de Linux x86-64, Python 3.9 ou superior, `git`, [`uv`](https://docs.astral.sh/uv/) e `ffmpeg` para MP3, OGG e pós-processamento.

## Como usar

Na primeira vez que você chama a skill, ela verifica seu sistema e oferece a instalação. A instalação só acontece com a sua autorização.

No Claude Code
```
/stable-audio doctor
/stable-audio setup
/stable-audio sfx som de uma porta de correr futurista abrindo
/stable-audio sfx som de uma bota pesada pisando num piso de metal, 5 versões
/stable-audio music música tranquila para o menu principal, 60 segundos
/stable-audio music música épica para uma luta contra um chefe, em OGG para Godot
```

No Codex (digite `$` no lugar de `/` ou selecione a skill com `/skills`)
```
$stable-audio doctor
$stable-audio setup
$stable-audio sfx som de uma porta de correr futurista abrindo
$stable-audio music música tranquila para o menu principal, 60 segundos
```

Você também pode dizer “crie um efeito sonoro de explosão” e o assistente vai usar a skill.

| Subcomando | O que faz |
|---|---|
| `doctor` | Verifica o hardware, o disco, as ferramentas e o que já está instalado, sem fazer alterações |
| `setup` | Mostra o plano de instalação e instala depois que você autoriza |
| `sfx` | Gera efeitos sonoros (3 s e 3 versões por padrão) |
| `music` | Gera música (30 s e 3 versões por padrão, com Medium se você pedir) |

Os arquivos são salvos em `./stable-audio-output/<time>-<name>/` dentro do projeto.

## Hardware

| Backend | Status | 30 s de música com Small |
|---|---|---|
| CPU (versão oficial do LiteRT) | Testado no Linux | ~20 s |
| GPU Intel (PyTorch XPU, fp16) | Experimental, testado em um notebook com Intel Core Ultra 5 | ~2 s |
| NVIDIA, Apple Silicon, Windows | Ainda sem suporte | — |

Os tempos medem apenas a geração em um único notebook. O backend para GPU Intel exige downloads maiores e acesso aos pesos restritos do PyTorch no Hugging Face. Veja os detalhes em [references/hardware.md](../references/hardware.md) (em inglês).

### Como usar uma GPU Intel no Codex

O ambiente isolado do Codex bloqueia o acesso à GPU. Por isso, o backend para GPU Intel não funciona nesse ambiente com a configuração padrão. Você pode autorizar a execução do comando fora do ambiente isolado quando o Codex pedir ou permitir a execução de forma permanente com uma regra do Codex que se aplica apenas a este script. Para exibir a regra, execute:
```
python3 ~/.agents/skills/stable-audio/scripts/stable_audio.py codex-rule
```
Salve a saída em `~/.codex/rules/stable-audio.rules` e reinicie o Codex. No Claude Code, essa configuração não é necessária.

## Limitações

- O modelo não consegue cantar a letra que você fornece. Os vocais saem como texturas sonoras ininteligíveis, e letras em chinês não funcionam.
- O modelo tem dificuldade para interpretar prompts em outros idiomas. A documentação dos modelos usa prompts em inglês, por isso o assistente os escreve em inglês para você.
- Com Small, a música pode ter até 2 minutos. Com Medium, até 6 min 20 s.
- Uma repetição sem cortes perceptíveis não é garantida. Confira o ponto de transição do loop antes de publicar o jogo.

## Licença

- Esta skill é distribuída sob a licença [MIT](../LICENSE).
- Os modelos Stable Audio 3 são regidos pela Stability AI Community License. O uso é gratuito para pesquisa, fins não comerciais e fins comerciais se a sua receita anual somada à das suas empresas afiliadas for inferior a 1 milhão de dólares americanos. Para uso comercial, é obrigatório se cadastrar em <https://stability.ai/community-license>. Entre você e a Stability AI, o conteúdo que você gera pertence a você, na medida permitida por lei. Veja o resumo em [references/license.md](../references/license.md) (em inglês). Isto não constitui aconselhamento jurídico.

## Mais artigos do autor

Artigos sobre ferramentas de IA para desenvolvimento de jogos, disponíveis em 15 idiomas em <https://terryl.in/pt/blog>.
