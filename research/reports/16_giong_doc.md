# Giọng đọc cho kênh hàng không: có giọng nào tốt hơn Kokoro `am_michael` không

Ngày: **28/12/2026**. Tôi và 2 agent Sonnet đọc trang mô hình, bảng giá và bảng xếp hạng. **Chưa nghe thử, chưa tải, chưa cài gì.** Điểm trong bảng xếp hạng là phiếu bình chọn của người nghe trên các câu ngắn, chưa chắc đúng với lời đọc phim tài liệu dài 20 phút.

## 1. Hiện trạng

- Studio dùng Kokoro-82M, giọng `am_michael` (`studio/voice/synthesize.py`). Máy chỉ có file giọng này.
- Bảng [Artificial Analysis](https://artificialanalysis.ai/text-to-speech/leaderboard) (tải ngày 28/12/2026, 116 mô hình):
  - Kokoro hạng khoảng 76, Elo 1062.
  - Chính trang VOICES.md của Kokoro tự chấm giọng nam tốt nhất chỉ được C+ (báo cáo 05).
  - Nên giọng nghe phẳng và giống AI là đúng với số liệu, không chỉ là cảm nhận.
- Máy Windows: i5-10400F, 32 GB RAM, card AMD RX 550. Không có CUDA, nên mô hình chạy trên máy phải chạy được bằng CPU.

## 2. Nhóm đầu bảng (đã tự kiểm trên trang)

Top 5 theo phiếu mù: Qwen-Audio-3.1-TTS-Plus 1367, Mistral Voxtral 3.1 TTS 1349, Fish Audio S3 Pro 1346, Eleven v4 Turbo 1345, Eleven v4 1344.

Top 5 mô hình mở: Fish Audio Drama 3 1285, Drama 3 Preview 1243, Breeze TTS 2 1237, Ming-3.0-tts 1175, Phonon 31M (English) 1107.

## 3. Chạy trên máy, miễn phí

| Mô hình | Giấy phép | Chạy CPU | Cảm xúc | Ghi chú |
|---|---|---|---|---|
| **Phonon 31M (en)**, [model](https://huggingface.co/gradium/phonon-31m-en) | Apache 2.0, cả trọng số và 165 giọng ([giọng](https://huggingface.co/gradium/phonon-voices)) | Có. Thiết kế cho CPU laptop, file 64,5 MB | Không có thẻ cảm xúc; chọn trong 42 giọng tiếng Anh (14 nam, 16 nữ, 12 giọng nhân vật) | Elo 1107, cao hơn Kokoro. Ra ngày 22/12/2026, rất mới. Dựa trên Pocket TTS của Kyutai |
| **Ming-3.0-tts 0.5B**, [model](https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B) | MIT | Chưa kiểm chứng (0,5B, có thể chậm) | Mô tả giọng bằng lời, chỉnh cảm xúc, tốc độ, cao độ; 14 thẻ như hơi thở, thở dài | Elo 1175. Phần lớn số đo trên tiếng Trung. Phải lấy mã từ GitHub |
| Fish Audio Drama 3 | Fish Audio Community License, chưa đọc | **Không**: 35B tham số | Mạnh | Đứng đầu nhóm mở nhưng quá nặng cho máy này |
| Breeze TTS 2 | "other", chưa đọc | Chưa kiểm | Chưa kiểm | Elo 1237 |
| Kokoro giọng khác (`af_heart`, `am_fenrir`, `am_puck`) | Apache 2.0 | Có | Không | Đổi giọng không đổi được độ phẳng của mô hình |
| Chatterbox Turbo | MIT | Chậm, chưa đo | Có thẻ và núm `exaggeration` | Ngừng bảo trì từ 08/2026, có watermark ẩn |

**Loại:**
- Giấy phép cấm thương mại hoặc chỉ cho nghiên cứu: F5-TTS, XTTS v2, Voxtral bản mở, VibeVoice, Fish S2 Pro.
- Cần GPU 12–16 GB: Maya1, Higgs Audio.

Không mô hình nào ở đây cho mốc thời gian từng từ như Kokoro. Phải dùng WhisperX hoặc bộ căn chỉnh để lấy mốc, nghĩa là sửa `synthesize.py`.

## 4. Dịch vụ trả phí

Một tập 20 phút khoảng 22.000 ký tự.

| Dịch vụ | Hạng (Elo) | Giá một tập | Mốc từng từ | Lưu ý |
|---|---|---|---|---|
| ElevenLabs v4 | 5 (1344) | khoảng 1,76 USD theo API; gói Creator 22 USD/tháng | Có (`timestamps=true`) | Thẻ cảm xúc như [whispers]; nhiều giọng người đọc phim tài liệu. Quyền thương mại có ở gói trả phí. [giá](https://elevenlabs.io/pricing/api) |
| Gemini 3.8 Flash TTS | 12 (1289) | khoảng 0,4–0,5 USD | Chưa kiểm | Chỉnh giọng bằng lời nhắc. Giá tăng gấp đôi từ 01/01/2027. Bậc miễn phí cho Google dùng dữ liệu. [giá](https://aistudio.google.com/docs/pricing) |
| Fish Audio S3 Pro, Voxtral 3.1 | 3 và 2 | khoảng 0,3 USD | Chưa kiểm | Chưa đọc điều khoản thương mại |
| OpenAI TTS | ngoài top 25 | | | Đóng ngày 06/01/2027. Loại |

- Theo agent, ElevenLabs bán thêm tính năng đổi giọng: anh/chị tự đọc, AI đổi sang giọng khác mà vẫn giữ cảm xúc. Mức trừ agent tìm được là khoảng 20.000 credit cho 20 phút (chưa kiểm chứng).
- Thuê người đọc thật: khoảng 150–400 USD mỗi tập trên Voice123/Fiverr. Người đọc chuyên nghiệp có thể lên 2.000 USD trở lên. Số này lấy từ bản tóm tắt tìm kiếm, **chưa kiểm chứng**.

## 5. Luật YouTube

- Tháng 7/2026, YouTube nói rõ 3 loại có thể bị tắt kiếm tiền ([TechCrunch](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/)):
  - nội dung chung chung, lặp lại;
  - nội dung gây khó chịu;
  - nhân vật AI nói về chủ đề nhạy cảm (tài chính, sức khỏe, pháp lý).
  
  Lịch sử hàng không không thuộc nhóm nhạy cảm.
- Theo các nguồn phụ, bản thân giọng AI không làm mất kiếm tiền. Thứ gây rủi ro là video trông như làm hàng loạt. Giọng phẳng làm tăng ấn tượng đó, nên đổi giọng tốt hơn cũng là giảm rủi ro.
- Khai báo nội dung AI: luật dự án đã yêu cầu khai báo khi đăng.
- Kênh đối thủ: Real Engineering do chính tác giả đọc. Airspeed và Mustard có vẻ là người đọc thật nhưng **chưa kiểm chứng**.

## 6. Người dùng chốt (28/12/2026): bỏ mọi lựa chọn mất phí, phải chạy được trên máy

Mục 4 và nhánh D bên dưới bị loại. Kiểm máy Windows (chưa tải, chưa chạy thử):
- i5-10400F (6 nhân, 12 luồng), RAM 32 GB (lúc đo còn trống 18,6 GB).
- Ổ C còn 40 GB, D còn 81 GB, E còn 93 GB.
- Card AMD RX 550: không có CUDA, coi như chỉ có CPU.

| Mô hình | Dung lượng tải | Máy chạy được không | Căn cứ |
|---|---|---|---|
| Kokoro (hiện tại) | Đã có | Có | Đang chạy trên máy này |
| **Phonon 31M** | 65 MB (bản q8) và chương trình `ptts` cho Windows 8 MB (bản 0.10.2, 25/12/2026) | **Gần như chắc chắn được.** Làm cho CPU laptop và điện thoại, có sẵn bản Windows | [model](https://huggingface.co/gradium/phonon-31m-en), [bản phát hành](https://github.com/gradium-ai/xn-ptts/releases) |
| **Ming-3.0-tts 0.5B** | Khoảng 3,0 GB trọng số, cộng torch 2.6 (thêm vài trăm MB đến khoảng 1 GB) | **Chưa chắc.** RAM đủ, nhưng tác giả chỉ thử trên card NVIDIA H800/H20. Không có số đo CPU nào. Có phần flow-matching nên có thể chậm hơn thời gian thực nhiều lần | [README](https://github.com/inclusionAI/Ming-3.0-tts) |
| Breeze TTS 2 | 7,7 GB | **Không.** Cần card NVIDIA 12 GB, giấy phép cấm thương mại | [model](https://huggingface.co/BreezeBlue/Breeze-TTS-2) |
| Fish Audio Drama 3 | 35B tham số | Không | |

**Kế hoạch nếu được phép tải:**
1. Phonon trước (khoảng 75 MB): cho 4–5 giọng nam đọc cùng một đoạn và đo thời gian.
2. Chỉ thử Ming nếu Phonon chưa đủ: tải 3 GB vào một môi trường riêng, đo 30 giây âm thanh mất bao lâu. Nếu chậm hơn khoảng 5 lần thời gian thực (20 phút lời đọc thành hơn 1,5 giờ) thì bỏ.

### Nếu nâng card (người dùng hỏi, chưa quyết)

Bo mạch Gigabyte Z490 VISION G, khe PCIe 3.0 x16. Chưa biết công suất nguồn: phải xem nhãn trên nguồn.

| Card | Giá tham khảo VN, 12/2026 | Mở thêm được (chỉ tính giấy phép cho thương mại) |
|---|---|---|
| RTX 3060 12GB cũ | khoảng 7–10 triệu ([cellphones](https://cellphones.com.vn/sforum/rtx-3060-co-con-tot-2026), nguồn phụ) | Ming 0.5B, Qwen3-TTS 1.7B, Orpheus 3B, Dia2 2B; WhisperX nhanh; Blender Cycles |
| RTX 5060 Ti 16GB mới | khoảng 20–27 triệu ([gearvn](https://gearvn.com/blogs/danh-gia-tu-van/rtx-5060-ti-16gb-asus-dual-zotac-twin-edge-msi-ventus-2x)) | Thêm Maya1 (cần 16 GB) |

- Không card phổ thông nào chạy được Fish Audio Drama 3 (35B tham số).
- Tốc độ đọc giọng của từng mô hình trên các card này **chưa kiểm chứng**.
- Nên thử Phonon miễn phí trước rồi mới quyết mua.

### Chạy trên Google Colab miễn phí (người dùng hỏi, chưa quyết)

Theo [FAQ của Colab](https://research.google.com/colaboratory/faq.html) (đọc ngày 28/12/2026):
- Bản miễn phí cho dùng card NVIDIA T4 16 GB. Tài nguyên không được bảo đảm.
- Mỗi phiên tối đa 12 giờ, và bị ngắt nếu để không hoạt động.
- Cấm tạo deepfake. Bản miễn phí còn cấm SSH và cấm dùng giao diện web thay cho notebook, nên không chạy kiểu Gradio; phải chạy bằng ô code.
- Không thấy điều cấm dùng kết quả cho mục đích thương mại.

Những gì T4 có thể mở thêm (**chưa kiểm chứng**):
- Ming 0.5B, Qwen3-TTS 1.7B, Orpheus 3B, Dia2 2B.
- Maya1 có thể vừa sát 16 GB.
- T4 không hỗ trợ tốt bf16, nên có thể phải chạy fp16 hoặc fp32.

Luật dự án: đưa kịch bản lên Colab là gửi nội dung dự án ra dịch vụ ngoài, nên cần người dùng đồng ý. Notebook chạy bằng tài khoản Google của người dùng.

### Notebook Colab (29/12/2026)

`research/scripts/giong_doc/thu_giong_colab.ipynb`, sinh từ `build_notebook.py`.
- Mô hình và giọng thử:
  - Kokoro: 3 giọng.
  - Phonon: 4 giọng nam Mỹ.
  - Qwen3-TTS: 2 giọng tả bằng lời và 2 giọng có sẵn.
  - Ming: 2 giọng.
- Mỗi mô hình chạy trong một môi trường uv riêng.
- File được chỉnh về −16 LUFS và đổi tên ngẫu nhiên. Đáp án và bảng tốc độ chỉ hiện khi người dùng gõ `xem`.
- Đoạn văn mẫu về CID 1984, có bản tiếng Việt để đọc hiểu. Đoạn này chưa kiểm sự thật, không dùng làm kịch bản.
- Codex đã review 2 lượt và đã sửa các lỗi tìm được.
- **Đã chạy thật ngày 29/12/2026**: Claude dùng Chrome của người dùng, tài khoản Colab của người dùng, máy Tesla T4 15 GB, CPU 2 nhân.
  - Kết quả: 13 mẫu, gồm Kokoro 3, Phonon 4, Qwen 4, Ming 2.
  - Hai lỗi Kokoro đã sửa trong `build_notebook.py` và chạy lại bằng tay trên Colab:
    - thiếu mô hình spaCy `en_core_web_sm`;
    - torch 2.16 bỏ `torch.jit.script`, nên ghim torch 2.6.
  - Bản notebook đang nằm trên Drive của người dùng là bản trước khi sửa.
- Tốc độ đo được (RTF = giây tạo ÷ giây âm thanh, không tính nạp mô hình):

| Mô hình | Máy | RTF | 20 phút lời đọc mất khoảng |
|---|---|---|---|
| Phonon | CPU 2 nhân của Colab | 0,40–0,43 | 8–9 phút (máy nhà 6 nhân có lẽ nhanh hơn, chưa đo) |
| Qwen3-TTS 1.7B | T4, float32 | 2,50–2,56 | khoảng 50 phút |
| Ming 0.5B | T4, float32 | 2,14 (1 mẫu đã xem) | khoảng 43 phút |
| Kokoro | CPU 2 nhân của Colab | chưa xem | |

- Gói nghe mù: `C:\Users\issac\Downloads\nghe_mu.zip`, gồm 13 file wav và `cham_diem.csv`.
- Đáp án và bảng tốc độ đầy đủ: `C:\Users\issac\Downloads\dap_an_CHUA_MO.zip`. Claude chưa mở file này, chỉ kiểm mã MD5 khớp.

### Chấm tự động trên 13 mẫu nghe mù (29/12/2026)

Script: `research/scripts/giong_doc/cham_tu_dong.py`, chạy trên Colab T4. Chấm thẳng các file `mau_xx` đã xáo, nên Claude vẫn chưa biết mẫu nào của mô hình nào.

- **WER:** Whisper large-v3-turbo chép lại mẫu, rồi so với đoạn văn gốc.
- **UTMOS:** mô hình utmos22_strong, đoán điểm tự nhiên theo thang 1–5.
- **Độ lệch chuẩn cao độ:** tính bằng semitone. Số càng lớn thì giọng càng lên xuống nhiều.
- **Từ/phút:** lời đọc phim tài liệu thường khoảng 140–160.
- **Chỗ ngừng:** khoảng lặng dài hơn 0,3 giây.

| Mẫu | UTMOS | Cao độ (st) | Từ/phút | Chỗ ngừng | Lỗi chữ |
|---|---:|---:|---:|---:|---|
| 01 | 4,51 | 5,23 | 153 | 14 | 0 |
| 08 | 4,49 | 4,97 | 146 | 11 | 0 |
| 13 | 4,54 | 4,18 | 163 | 12 | 0 |
| 02 | 4,48 | 5,00 | 173 | 5 | 0 |
| 04 | 4,50 | 4,07 | 156 | 6 | 0 |
| 07 | 4,47 | 4,96 | 177 | 6 | 0 |
| 05 | 4,37 | 4,27 | 155 | 9 | 0 |
| 12 | 4,37 | 5,28 | 185 | 12 | 0 |
| 09 | 4,38 | 4,43 | 206 | 7 | 1 chữ thừa |
| 10 | 4,21 | 4,06 | 168 | 13 | 0 |
| 03 | 4,31 | 3,91 | 190 | 12 | 0 |
| 11 | 4,40 | 3,18 | 196 | 13 | 0 |
| 06 | 4,16 | 2,86 | 215 | 3 | 1 chữ sai |

**Giới hạn:**
- UTMOS của cả 13 mẫu chỉ nằm trong khoảng 4,16–4,54, quá sát nhau để phân hạng chắc chắn.
- Giọng lên xuống nhiều chưa chắc là cảm xúc đúng chỗ.
- Không chỉ số nào đo được "nghe ra AI". Vẫn cần người dùng nghe.

**Mở đáp án mẫu 01** (người dùng yêu cầu, 29/12/2026): Qwen3-TTS 1.7B VoiceDesign, mô tả `design_tense`: "An American male history documentary narrator. Low, slightly gravelly voice. Starts matter-of-fact, then grows tense and urgent during the crash, and ends softly." Mẫu dài 55,8 giây, tạo mất 139,5 giây trên T4 float32 (RTF 2,5). Các mẫu khác chưa mở đáp án.

### Giới hạn Colab miễn phí và cách tăng tốc (29/12/2026)

**Giới hạn:**
- Không bảo đảm có GPU. Hạn mức không công bố.
- Mỗi phiên tối đa 12 giờ, bị ngắt khi để không. Mức khoảng 90 phút lấy từ nguồn phụ.
- Tắt máy là mất file.
- Máy đo được: T4 15 GB, 2 nhân CPU, RAM 12,7 GB, ổ khoảng 112 GB.
- Cấm deepfake, dùng nhiều tài khoản, SSH và giao diện web thay notebook.

**Lần chạy đầu chưa dùng hết GPU:** lúc Qwen chạy GPU chỉ làm việc khoảng 3%, lúc Ming khoảng 29%.

**Cách tăng tốc chưa thử:**
- Gom 8–16 câu một lượt, kết hợp tả giọng một lần rồi nhái lại giọng mẫu.
- Dùng float16 thay float32.
- FlashAttention không chạy trên T4.

Người dùng đồng ý đưa lời đọc các tập thật lên Colab. Cách chia việc giữa máy nhà và Colab ghi ở `HANDOFF.md` mục 5.

## 7. Đề xuất ban đầu (trước khi bỏ nhánh mất phí)

Nghe mù trên cùng một đoạn 2 phút của kịch bản tập 1, cùng mức âm lượng:

| Nhánh | Chi phí | Cần xin phép |
|---|---|---|
| A. Kokoro `am_michael` (hiện tại) | 0 | Không |
| B. Phonon 31M, chọn 3–4 giọng nam | 0 | Tải khoảng 70 MB và gói `ptts` |
| C. Ming-3.0-tts 0.5B, mô tả giọng "calm documentary narrator" | 0 | Tải khoảng 1–2 GB, mã GitHub; đo xem CPU có kịp không |
| D. ElevenLabs v4, một giọng phim tài liệu | Bậc miễn phí đủ nghe thử, nhưng **gói miễn phí không cho dùng thương mại**; dùng thật cần gói 22 USD/tháng | Đăng ký tài khoản (gửi email), gửi đoạn kịch bản ra ngoài |

- Nếu B hoặc C nghe đủ tốt thì giữ chạy trên máy, không tốn tiền.
- Nếu chỉ D đạt thì đáng trả khoảng 22 USD mỗi tháng. So với RPM ngách hàng không (báo cáo 14), một video có khoảng 4.000 lượt xem là đủ bù.
- Người nghe cuối cùng phải là anh/chị, vì agent không nghe được.

**Chưa kiểm chứng:**
- Tốc độ thật trên i5-10400F.
- Chất lượng khi đọc đoạn dài và đọc từ chuyên ngành (Mach, NACA, F-102).
- Điều khoản đầy đủ của ElevenLabs, Fish Audio, Breeze TTS.
