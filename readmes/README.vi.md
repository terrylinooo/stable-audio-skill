# stable-audio-skill

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · **Tiếng Việt** · [Bahasa Indonesia](README.id.md)

![stable-audio-skill](../assets/cover.webp)

Chỉ cần nhờ trợ lý lập trình, bạn có thể tạo hiệu ứng âm thanh và nhạc nền cho game trên máy tính của mình. Skill này dành cho **Claude Code** và **OpenAI Codex**, giúp chạy các mô hình **Stable Audio 3** có trọng số mở của Stability AI ngay trên máy. Skill lo việc cài đặt mô hình, viết prompt, tạo nhiều phiên bản và xử lý các tệp âm thanh.

> Đây là skill không chính thức. Stability AI không phát triển, không liên kết và không bảo chứng cho skill này. Skill không kèm trọng số mô hình. Bạn tự tải trọng số xuống và chấp nhận điều khoản giấy phép của Stability AI.

## Mẫu tạo bằng skill này

Tạo ra khi thử skill này, giữ nguyên như khi lưu (hãy bật âm thanh).

**Claude Code** · `/stable-audio music relaxed lo-fi exploration music, 15 seconds` · GPU Intel

https://github.com/user-attachments/assets/8e461b8e-b74e-4d3d-82ff-05ced0b34ee6

**Codex** · `$stable-audio sfx metal treasure chest opening` · GPU Intel

https://github.com/user-attachments/assets/caba3c19-3e8c-4083-a413-00f91a60fed3

**Codex** · `$stable-audio sfx heavy wooden door slammed shut` · CPU

https://github.com/user-attachments/assets/543883de-b236-44f3-811b-64f22fe70c20

**`/stable-audio music`** · nhạc đánh trùm, 30 giây · GPU Intel

https://github.com/user-attachments/assets/271f4e27-0337-4b54-b98e-449e26f501e3

## Thử nghiệm thực tế và mẫu âm thanh

Muốn nghe thử trước khi cài đặt? Cả hai bài viết đều có kết quả thử nghiệm và mẫu âm thanh có thể phát ngay trong bài.

- Hiệu ứng âm thanh — [Thử nghiệm Stable Audio 3 Small SFX](https://terryl.in/vi/blog/stable-audio-3-small-sfx)
- Nhạc, giọng hát, lời bài hát và tăng tốc bằng GPU Intel — [Thử nghiệm tạo nhạc với Stable Audio 3](https://terryl.in/vi/blog/stable-audio-3-music)

## Tính năng

- Tạo hiệu ứng âm thanh bằng Small SFX và tạo nhạc bằng Small. Dùng Medium nếu muốn bản nhạc dài và phong phú hơn.
- Bạn có thể mô tả âm thanh bằng bất kỳ ngôn ngữ nào. Trợ lý sẽ viết prompt bằng tiếng Anh và cho bạn xem.
- Mặc định tạo 3 phiên bản cho mỗi yêu cầu. Seed của từng phiên bản được lưu lại để bạn có thể tạo lại đúng phiên bản đó.
- Cắt khoảng lặng và thêm đoạn giảm âm ngắn ở cuối hiệu ứng âm thanh, chuẩn hóa độ lớn của nhạc ở mức -16 LUFS. Xuất WAV và MP3 (thêm OGG nếu yêu cầu), đồng thời giữ nguyên đầu ra gốc của mô hình.
- Mỗi thư mục đầu ra có một tệp `index.html` nhỏ để bạn nghe và so sánh các phiên bản.
- Trước khi thay đổi bất cứ thứ gì, skill cho biết sẽ tải gì, dung lượng bao nhiêu và lưu ở đâu, rồi hỏi ý kiến bạn. Quá trình tạo âm thanh chạy ngoại tuyến.

## Cài đặt

Với Claude Code
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.claude/skills/stable-audio
```

Với Codex
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.agents/skills/stable-audio
```

Hoặc nhờ trợ lý cài trực tiếp
```
Cài giúp tôi skill này: https://github.com/terrylinooo/stable-audio-skill
```

Nếu chỉ dùng cho một dự án, hãy clone kho mã vào `.claude/skills/stable-audio` (Claude Code) hoặc `.agents/skills/stable-audio` (Codex) trong thư mục dự án. Nếu chưa thấy skill, hãy khởi động lại trợ lý.

Bạn cần Linux x86-64 hoặc máy Mac dùng chip Apple Silicon (trên Windows, chạy qua WSL2), Python 3.9 trở lên, `git`, [`uv`](https://docs.astral.sh/uv/) và `ffmpeg` để xuất MP3/OGG và xử lý hậu kỳ.

## Cách dùng

Ở lần chạy đầu tiên, trợ lý sẽ kiểm tra hệ thống và hỏi bạn có muốn cài đặt hay không. Quá trình cài đặt chỉ bắt đầu khi bạn đồng ý.

Với Claude Code
```
/stable-audio doctor
/stable-audio setup
/stable-audio sfx tiếng cửa trượt mở theo phong cách khoa học viễn tưởng
/stable-audio sfx tiếng bước chân của đôi ủng nặng trên sàn kim loại, 5 phiên bản
/stable-audio music nhạc nhẹ nhàng cho menu chính, 60 giây
/stable-audio music nhạc hoành tráng cho trận đấu trùm, định dạng ogg cho Godot
```

Với Codex, gõ `$` thay cho `/` hoặc chọn skill qua `/skills`.
```
$stable-audio doctor
$stable-audio setup
$stable-audio sfx tiếng cửa trượt mở theo phong cách khoa học viễn tưởng
$stable-audio music nhạc nhẹ nhàng cho menu chính, 60 giây
```

### Hoặc chỉ cần nói

Không cần lệnh. Mô tả âm thanh bằng lời của bạn, cả Claude Code và Codex đều tự chọn skill này.
```
Làm cho tôi hiệu ứng âm thanh bắn súng laser cho game
Tôi cần 60 giây nhạc nhẹ nhàng cho menu chính
Cho tôi 5 phiên bản âm thanh nhặt xu, dạng ogg cho Godot
```

| Lệnh con | Chức năng |
|---|---|
| `doctor` | Kiểm tra phần cứng, ổ đĩa, công cụ và những gì đã cài mà không thay đổi hệ thống |
| `setup` | Hiển thị kế hoạch cài đặt rồi tiến hành khi bạn đồng ý |
| `sfx` | Tạo hiệu ứng âm thanh (mặc định 3 giây, 3 phiên bản) |
| `music` | Tạo nhạc (mặc định 30 giây, 3 phiên bản, dùng Medium khi được yêu cầu) |

Kết quả được lưu vào `./stable-audio-output/<time>-<name>/` trong dự án của bạn.

## Phần cứng

| Backend | Tình trạng | Tạo 30 giây nhạc với Small |
|---|---|---|
| CPU (bản LiteRT chính thức) | Đã thử nghiệm trên Linux | Khoảng 20 giây |
| GPU Intel (PyTorch XPU, fp16) | Tính năng thử nghiệm, đã chạy thử trên một laptop dùng Intel Core Ultra 5 | Khoảng 2 giây |
| Mac dùng chip Apple Silicon (bản MLX chính thức) | Đang thử nghiệm, chưa kiểm thử với skill này | — |
| Windows (WSL2 + CPU) | Chưa kiểm thử | — |
| NVIDIA | Chưa được hỗ trợ | — |

Thời gian trên chỉ tính khâu tạo nhạc và được đo trên một laptop. Backend dùng GPU Intel cần tải các tệp lớn hơn và cần quyền truy cập trọng số PyTorch bị giới hạn trên Hugging Face. Xem chi tiết trong [references/hardware.md](../references/hardware.md) (tiếng Anh).

### Mac

Trên máy Mac dùng chip Apple Silicon (M1 trở lên), `setup` chọn backend `mlx` để chạy bản MLX chính thức của Stability AI trên GPU của máy. Hãy cài `git` và `uv` trước (ví dụ bằng lệnh `brew install git uv ffmpeg`). Backend `mlx` chưa được kiểm thử với skill này. Nếu gặp lỗi, hãy dùng backend CPU:
```
/stable-audio setup --backend cpu
```
Trên máy Mac dùng chip Intel, bạn có thể thử backend CPU (chưa kiểm thử).

### Windows

Skill này không hỗ trợ chạy trực tiếp trên Windows. Hãy dùng WSL2 (chưa kiểm thử):
1. Chạy `wsl --install` trong PowerShell rồi khởi động lại máy. Lệnh này sẽ cài Ubuntu.
2. Trong Ubuntu, cài các công cụ cần thiết và trợ lý của bạn (Claude Code hoặc Codex):
```
sudo apt update && sudo apt install -y git ffmpeg python3
curl -LsSf https://astral.sh/uv/install.sh | sh
```
3. Trong Ubuntu, dùng lệnh `git clone` dành cho Linux ở trên để cài skill này. Sau đó khởi chạy trợ lý trong Ubuntu và dùng backend CPU.

### Dùng GPU Intel trong Codex

Môi trường cách ly của Codex chặn quyền truy cập GPU, nên mặc định backend dành cho GPU Intel không chạy được trong đó. Khi Codex hỏi, bạn có thể cho phép chạy lệnh bên ngoài môi trường cách ly. Nếu muốn cấp quyền lâu dài, hãy thêm một quy tắc Codex chỉ áp dụng cho tập lệnh này. Chạy lệnh sau để in quy tắc:
```
python3 ~/.agents/skills/stable-audio/scripts/stable_audio.py codex-rule
```
Lưu kết quả vào `~/.codex/rules/stable-audio.rules` rồi khởi động lại Codex. Claude Code không cần thiết lập này.

## Những việc skill chưa làm được

- Hát theo lời bạn đưa. Giọng hát tạo ra chỉ là âm thanh không rõ lời. Lời bài hát tiếng Trung không dùng được.
- Hiểu tốt prompt bằng ngôn ngữ khác tiếng Anh. Tài liệu của các mô hình dùng prompt tiếng Anh, nên trợ lý sẽ viết prompt bằng tiếng Anh giúp bạn.
- Tạo nhạc dài hơn 2 phút bằng Small (Medium tạo được tối đa 6 phút 20 giây).
- Đảm bảo đoạn âm thanh lặp liền mạch. Hãy kiểm tra điểm nối vòng lặp trước khi phát hành.

## Giấy phép

- Skill này dùng giấy phép [MIT](../LICENSE).
- Các mô hình Stable Audio 3 dùng Stability AI Community License. Bạn có thể dùng miễn phí cho nghiên cứu và mục đích phi thương mại. Bạn cũng có thể dùng miễn phí cho mục đích thương mại nếu tổng doanh thu hằng năm của bạn và các bên liên kết dưới 1 triệu USD. Người dùng cho mục đích thương mại phải đăng ký tại <https://stability.ai/community-license>. Trong quan hệ giữa bạn và Stability AI, bạn sở hữu nội dung tạo ra trong phạm vi pháp luật cho phép. Xem tóm tắt trong [references/license.md](../references/license.md) (tiếng Anh). Nội dung này không phải là tư vấn pháp lý.

## Bài viết khác của tác giả

Các bài viết về công cụ AI cho phát triển game có bằng 15 ngôn ngữ tại <https://terryl.in/vi/blog>.
