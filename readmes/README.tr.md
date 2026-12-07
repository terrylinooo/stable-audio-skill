# stable-audio-skill

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · **Türkçe** · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

![stable-audio-skill](../assets/cover.webp)

Kodlama ajanından isteyerek kendi bilgisayarında oyunlar için ses efektleri ve arka plan müziği oluştur. **Claude Code** ve **OpenAI Codex** için hazırlanan bu beceri, Stability AI’ın açık ağırlıklı **Stable Audio 3** modellerini yerel olarak çalıştırır. Modelleri kurar, istemi yazar, birkaç farklı sürüm üretir ve dosyaları düzenler.

> Bu, bağımsız olarak geliştirilmiş, resmî olmayan bir beceridir. Stability AI ile bağlantısı yoktur ve şirket tarafından onaylanmamıştır. Model ağırlıklarını kendin indirir ve Stability AI’ın lisans koşullarını kabul edersin.

## Bu skill ile üretilen örnekler

Bu skill test edilirken üretildi, kaydedildiği gibi (sesi açın).

**Claude Code** · `/stable-audio music relaxed lo-fi exploration music, 15 seconds` · Intel GPU

https://github.com/user-attachments/assets/8e461b8e-b74e-4d3d-82ff-05ced0b34ee6

**Codex** · `$stable-audio sfx metal treasure chest opening` · Intel GPU

https://github.com/user-attachments/assets/caba3c19-3e8c-4083-a413-00f91a60fed3

**Codex** · `$stable-audio sfx heavy wooden door slammed shut` · CPU

https://github.com/user-attachments/assets/543883de-b236-44f3-811b-64f22fe70c20

**`/stable-audio music`** · boss savaşı müziği, 30 sn · Intel GPU

https://github.com/user-attachments/assets/271f4e27-0337-4b54-b98e-449e26f501e3

## Deneme sonuçları ve ses örnekleri

Kurulumdan önce nasıl bir sonuç verdiğini duymak ister misin? Her iki yazıda da deneme sonuçları ve doğrudan sayfada dinleyebileceğin ses örnekleri var.

- Ses efektleri · [Stable Audio 3 Small SFX denemesi](https://terryl.in/tr/blog/stable-audio-3-small-sfx)
- Müzik, vokal ve şarkı sözleri, Intel GPU ile hızlandırma · [Stable Audio 3 ile müzik üretimi denemesi](https://terryl.in/tr/blog/stable-audio-3-music)

## Neler yapar?

- Ses efekti (Small SFX) ve müzik (Small, daha uzun ve zengin parçalar için Medium) üretir.
- İstediğin sesi dilediğin dilde tarif et. Ajan istemi İngilizce yazar ve sana gösterir.
- Varsayılan olarak her istek için 3 sürüm üretir. Aynı sürümü yeniden üretebilmen için her birinin tohum değerini (seed) kaydeder.
- Ses efektlerindeki sessiz kısımları kırpar ve sona kısa bir sönümleme ekler. Müziğin algılanan ses düzeyini -16 LUFS’a getirir. Çıktıyı WAV ve MP3 olarak kaydeder (istersen OGG de ekler) ve modelin ham çıktısını da saklar.
- Her çıktı klasörüne küçük bir `index.html` dosyası ekler. Tüm sürümleri buradan dinleyip karşılaştırabilirsin.
- Kurulumdan önce neyin indirileceğini, dosyaların boyutunu ve nereye kaydedileceğini gösterip onay ister. Üretim çevrimdışı çalışır.

## Kurulum

Claude Code için
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.claude/skills/stable-audio
```

Codex için
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.agents/skills/stable-audio
```

İstersen doğrudan ajanına söyle.
```
Bu beceriyi kur: https://github.com/terrylinooo/stable-audio-skill
```

Beceriyi yalnızca bir projede kullanacaksan depoyu proje içindeki `.claude/skills/stable-audio` (Claude Code) veya `.agents/skills/stable-audio` (Codex) klasörüne klonla. Beceri görünmüyorsa ajanı yeniden başlat.

Linux x86-64, Python 3.9 veya üzeri, `git`, [`uv`](https://docs.astral.sh/uv/) ve MP3/OGG ile son işleme için `ffmpeg` gerekir.

## Kullanım

Beceri ilk çağrıldığında sistemini kontrol eder ve kurulum önerir. Kurulum ancak onay verirsen başlar.

Claude Code için
```
/stable-audio doctor
/stable-audio setup
/stable-audio sfx bilim kurgu tarzı sürgülü kapının açılma sesi
/stable-audio sfx metal zeminde ağır bir botla atılan adımın sesi, 5 sürüm
/stable-audio music sakin ana menü müziği, 60 saniye
/stable-audio music epik bölüm sonu savaşı müziği, Godot için ogg
```

Codex’te `/` yerine `$` yaz veya `/skills` ile beceriyi seç.
```
$stable-audio doctor
$stable-audio setup
$stable-audio sfx bilim kurgu tarzı sürgülü kapının açılma sesi
$stable-audio music sakin ana menü müziği, 60 saniye
```

“Bana bir patlama efekti yap” demen de yeterli. Ajan bu beceriyi kullanır.

| Alt komut | İşlevi |
|---|---|
| `doctor` | Donanımı, diski, araçları ve kurulu bileşenleri değişiklik yapmadan kontrol eder |
| `setup` | Kurulum planını gösterir ve onaydan sonra kurulumu yapar |
| `sfx` | Ses efektleri üretir (varsayılan olarak 3 sn ve 3 sürüm) |
| `music` | Müzik üretir (varsayılan olarak 30 sn ve 3 sürüm, istek üzerine Medium) |

Çıktılar proje içindeki `./stable-audio-output/<time>-<name>/` klasörüne kaydedilir.

## Donanım

| Arka uç | Durum | Small ile 30 sn müzik |
|---|---|---|
| CPU (resmî LiteRT derlemesi) | Linux’ta denendi | ~20 sn |
| Intel GPU (PyTorch XPU, fp16) | Deneysel, bir Intel Core Ultra 5 dizüstü bilgisayarda denendi | ~2 sn |
| NVIDIA, Apple Silicon, Windows | Henüz desteklenmiyor | — |

Süreler tek bir dizüstü bilgisayarda ölçüldü ve yalnızca üretim süresini kapsıyor. Intel GPU arka ucu için daha fazla veri indirmen ve Hugging Face’teki PyTorch ağırlıklarına erişim izni alman gerekir. Ayrıntılar için [references/hardware.md](../references/hardware.md) (İngilizce) dosyasına bakabilirsin.

### Codex’te Intel GPU kullanımı

Codex’in korumalı alanı GPU’ya erişimi engellediği için Intel GPU arka ucu varsayılan olarak bu ortamda çalışmaz. Codex onay istediğinde komutun korumalı alan dışında çalıştırılmasına izin verebilir veya yalnızca bu betik için geçerli bir Codex kuralıyla kalıcı izin verebilirsiniz. Kuralı görüntülemek için şu komutu çalıştırın:
```
python3 ~/.agents/skills/stable-audio/scripts/stable_audio.py codex-rule
```
Çıktıyı `~/.codex/rules/stable-audio.rules` dosyasına kaydedip Codex’i yeniden başlatın. Claude Code’da bu ayar gerekmez.

## Sınırlamalar

- Verdiğin şarkı sözlerini söyleyemez. Üretilen vokalde kelimeler anlaşılmaz. Çince şarkı sözleriyle çalışmaz.
- İngilizce dışındaki istemleri iyi anlayamaz. Model belgelerinde İngilizce istemler kullanıldığı için ajan istemleri senin adına İngilizce yazar.
- Small ile 2 dakikadan uzun müzik üretilemez (Medium ile üst sınır 6 dk 20 sn).
- Kesintisiz döngüler garanti edilmez. Yayımlamadan önce döngünün başa sardığı noktayı kontrol et.

## Lisans

- Bu beceri [MIT](../LICENSE) lisansıyla sunulur.
- Stable Audio 3 modelleri Stability AI Community License kapsamındadır. Araştırma ve ticari olmayan kullanım ücretsizdir. Senin ve bağlı kuruluşlarının toplam yıllık geliri 1 milyon ABD dolarının altındaysa ticari kullanım da ücretsizdir. Ticari kullanım için <https://stability.ai/community-license> adresinden kayıt yaptırmak zorunludur. Seninle Stability AI arasındaki ilişkide, yasaların izin verdiği ölçüde ürettiğin çıktılar sana aittir. Özet için [references/license.md](../references/license.md) (İngilizce) dosyasına bakabilirsin. Bu bilgiler hukuki tavsiye niteliği taşımaz.

## Yazarın diğer yazıları

Oyun geliştirmeye yönelik yapay zekâ araçları hakkındaki yazılar 15 dilde yayımlanıyor. <https://terryl.in/tr/blog>
