# stable-audio-skill

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Français** · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

![stable-audio-skill](../assets/cover.webp)

Créez des effets sonores et des musiques de fond pour vos jeux directement sur votre ordinateur, sur simple demande à votre assistant de programmation. Ce skill pour **Claude Code** et **OpenAI Codex** exécute en local les modèles à poids ouverts **Stable Audio 3** de Stability AI. Il installe les modèles, rédige le prompt, génère plusieurs variantes et prépare les fichiers audio.

> Outil non officiel. Stability AI n'a ni créé ni approuvé ce skill et n'y est pas associée. Le skill ne fournit pas les poids des modèles. Vous les téléchargez vous-même et acceptez la licence de Stability AI.

## Exemples créés avec ce skill

Générés pendant les tests de ce skill, tels quels (activez le son).

**Claude Code** · `/stable-audio music relaxed lo-fi exploration music, 15 seconds` · GPU Intel

https://github.com/user-attachments/assets/8e461b8e-b74e-4d3d-82ff-05ced0b34ee6

**Codex** · `$stable-audio sfx metal treasure chest opening` · GPU Intel

https://github.com/user-attachments/assets/caba3c19-3e8c-4083-a413-00f91a60fed3

**Codex** · `$stable-audio sfx heavy wooden door slammed shut` · CPU

https://github.com/user-attachments/assets/543883de-b236-44f3-811b-64f22fe70c20

**`/stable-audio music`** · musique de boss, 30 s · GPU Intel

https://github.com/user-attachments/assets/271f4e27-0337-4b54-b98e-449e26f501e3

## Essais et extraits audio

Vous voulez entendre le résultat avant l'installation ? Les deux articles présentent les résultats des essais et permettent d'écouter les extraits audio directement sur la page.

- Effets sonores — [Stable Audio 3 Small SFX à l'essai](https://terryl.in/fr/blog/stable-audio-3-small-sfx)
- Musique, voix et paroles, accélération sur GPU Intel — [La génération musicale avec Stable Audio 3 à l'essai](https://terryl.in/fr/blog/stable-audio-3-music)

## Fonctionnalités

- Générez des effets sonores avec Small SFX et de la musique avec Small, ou avec Medium pour des morceaux plus longs et plus riches.
- Décrivez le son dans la langue de votre choix. L'assistant rédige le prompt en anglais et vous le montre.
- Chaque demande produit par défaut 3 variantes. La graine de chacune est enregistrée pour pouvoir la reproduire.
- Les silences des effets sonores sont coupés et un court fondu de sortie est appliqué. Le niveau sonore de la musique est normalisé à -16 LUFS. Les fichiers sont exportés en WAV et MP3 (OGG sur demande) et les fichiers bruts du modèle sont aussi conservés.
- Un petit fichier `index.html` dans chaque dossier de sortie permet d'écouter et de comparer les variantes.
- Avant toute modification, le programme d'installation vous demande confirmation et indique les éléments à télécharger, leur taille et leur emplacement. La génération se fait hors ligne.

## Installation

Pour Claude Code
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.claude/skills/stable-audio
```

Pour Codex
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.agents/skills/stable-audio
```

Vous pouvez aussi le demander directement à votre assistant.
```
Installe ce skill : https://github.com/terrylinooo/stable-audio-skill
```

Pour limiter l'installation à un projet, clonez le dépôt dans `.claude/skills/stable-audio` (Claude Code) ou dans `.agents/skills/stable-audio` (Codex), à l'intérieur du projet. Si le skill n'apparaît pas, redémarrez l'assistant.

Il vous faut Linux x86-64 ou un Mac avec puce Apple Silicon (sous Windows, via WSL2), Python 3.9 ou supérieur, `git`, [`uv`](https://docs.astral.sh/uv/) et `ffmpeg` pour le MP3, l'OGG et le post-traitement.

## Utilisation

Au premier appel, le skill vérifie votre système et vous propose l'installation. Rien ne s'installe sans votre accord.

Dans Claude Code
```
/stable-audio doctor
/stable-audio setup
/stable-audio sfx bruit d'une porte coulissante futuriste qui s'ouvre
/stable-audio sfx bruit d'un pas de botte lourde sur un sol métallique, 5 variantes
/stable-audio music musique calme pour le menu principal, 60 secondes
/stable-audio music musique épique pour un combat de boss, en OGG pour Godot
```

Dans Codex (saisissez `$` à la place de `/`, ou sélectionnez le skill avec `/skills`)
```
$stable-audio doctor
$stable-audio setup
$stable-audio sfx bruit d'une porte coulissante futuriste qui s'ouvre
$stable-audio music musique calme pour le menu principal, 60 secondes
```

### Ou demandez simplement

Pas besoin de commande. Décrivez le son avec vos mots : Claude Code comme Codex choisissent le skill tout seuls.
```
Fais-moi un bruit de tir de pistolet laser pour mon jeu
Il me faut 60 secondes de musique calme pour le menu principal
5 versions d'un son de pièce ramassée, en ogg pour Godot
```

| Sous-commande | Fonction |
|---|---|
| `doctor` | Vérifie le matériel, le disque, les outils et les éléments déjà installés, en lecture seule |
| `setup` | Présente le plan d'installation et installe après votre accord |
| `sfx` | Génère des effets sonores (3 s et 3 variantes par défaut) |
| `music` | Génère de la musique (30 s et 3 variantes par défaut, modèle Medium sur demande) |

Les fichiers sont enregistrés dans `./stable-audio-output/<time>-<name>/`, dans votre projet.

## Matériel

| Backend | État | 30 s de musique avec Small |
|---|---|---|
| CPU (version officielle LiteRT) | Testé sous Linux | ~20 s |
| GPU Intel (PyTorch XPU, fp16) | Expérimental, testé sur un ordinateur portable Intel Core Ultra 5 | ~2 s |
| Mac avec puce Apple Silicon (version officielle MLX) | Expérimental, pas encore testé avec ce skill | — |
| Windows (WSL2 + CPU) | Non testé | — |
| NVIDIA | Pas encore pris en charge | — |

Ces temps couvrent uniquement la génération et ont été mesurés sur un seul ordinateur portable. Le backend GPU Intel nécessite de télécharger des fichiers plus volumineux et d'obtenir l'autorisation d'accéder aux poids PyTorch sur Hugging Face. Consultez [references/hardware.md](../references/hardware.md) (en anglais) pour les détails.

### Mac

Sur un Mac avec puce Apple Silicon (M1 ou ultérieure), `setup` sélectionne le backend `mlx`, qui exécute la version officielle MLX de Stability AI sur le GPU du Mac. Installez d’abord `git` et `uv` (par exemple avec `brew install git uv ffmpeg`). Le backend `mlx` n’a pas encore été testé avec ce skill. En cas d’échec, utilisez le backend CPU :
```
/stable-audio setup --backend cpu
```
Sur un Mac Intel, vous pouvez essayer le backend CPU (non testé).

### Windows

L’exécution native sous Windows n’est pas prise en charge. Utilisez WSL2 (non testé) :
1. Dans PowerShell, exécutez `wsl --install`, puis redémarrez votre ordinateur. Cette commande installe Ubuntu.
2. Dans Ubuntu, installez les outils et votre agent (Claude Code ou Codex) :
```
sudo apt update && sudo apt install -y git ffmpeg python3
curl -LsSf https://astral.sh/uv/install.sh | sh
```
3. Dans Ubuntu, installez ce skill avec la commande `git clone` pour Linux indiquée plus haut, puis lancez votre agent dans Ubuntu et utilisez le backend CPU.

### Utiliser un GPU Intel dans Codex

Le bac à sable de Codex empêche l’accès au GPU. Par défaut, le backend Intel GPU ne peut donc pas y fonctionner. Vous pouvez autoriser l’exécution de la commande hors du bac à sable quand Codex vous le demande, ou l’autoriser une fois pour toutes avec une règle Codex qui s’applique uniquement à ce script. Pour afficher la règle :
```
python3 ~/.agents/skills/stable-audio/scripts/stable_audio.py codex-rule
```
Enregistrez la sortie dans `~/.codex/rules/stable-audio.rules`, puis redémarrez Codex. Cette configuration est inutile avec Claude Code.

## Limites

- Le modèle ne sait pas chanter les paroles que vous lui donnez. Les voix produites ressemblent à des textures sonores inintelligibles et les paroles en chinois ne fonctionnent pas.
- Le modèle comprend mal les prompts dans d'autres langues que l'anglais. La documentation des modèles utilise des prompts en anglais, c'est donc dans cette langue que l'assistant les rédige pour vous.
- Small ne peut pas générer de musique de plus de 2 minutes. Medium peut aller jusqu'à 6 min 20 s.
- Les boucles sans raccord audible ne sont pas garanties. Vérifiez le point de bouclage avant de publier votre jeu.

## Licence

- Ce skill est sous licence [MIT](../LICENSE).
- Les modèles Stable Audio 3 sont régis par la Stability AI Community License. Leur utilisation est gratuite pour la recherche, les usages non commerciaux et les usages commerciaux si le total de vos revenus annuels et de ceux de vos entités affiliées est inférieur à 1 million de dollars américains. Pour tout usage commercial, vous devez vous inscrire sur <https://stability.ai/community-license>. Entre vous et Stability AI, les contenus que vous générez vous appartiennent dans la mesure permise par la loi. Pour un résumé, consultez [references/license.md](../references/license.md) (en anglais). Ces informations ne constituent pas un avis juridique.

## Autres articles de l'auteur

Retrouvez des articles sur les outils d'IA pour le développement de jeux, disponibles en 15 langues sur <https://terryl.in/fr/blog>.
