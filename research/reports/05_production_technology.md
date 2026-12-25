# 05. Công nghệ sản xuất video dài "Ocean Giants" và khả năng tự động hóa

Ngày lấy dữ liệu: 22/12/2026 (áp dụng cho mọi URL bên dưới, trừ khi ghi khác). Chỉ nghiên cứu: không render, không tạo clip, không tiêu credit, không tải model.

**Nhãn bằng chứng**
- **[ĐÃ MỞ NGUỒN GỐC]**: trang chính chủ đã mở qua WebFetch hoặc API công khai. WebFetch trả nội dung trang qua một mô hình tóm tắt, nên cần mở lại trang trước khi trả tiền hoặc ký điều khoản.
- **[NGUỒN THỨ CẤP]**: bên thứ ba.
- **[CHƯA XÁC MINH]**: chưa đọc được nguồn hoặc nguồn mâu thuẫn.
- **[ĐO TẠI MÁY]**: lệnh đã chạy trên máy này.
- **[ƯỚC TÍNH]**: tính từ công thức và giả định nêu rõ.

## 1. Kết luận

1. **Chọn phương án lai (D)**: tư liệu thật có quyền + đồ họa 2D Remotion + 3D Blender cho so sánh kích thước, giải phẫu + khoảng 15% cảnh AI tái dựng. Đây là đánh giá biên tập, chưa benchmark.
2. **Video AI phải chạy trên cloud.** Không tìm thấy mô hình nào công bố chạy được ở 4 GB VRAM. Yêu cầu thấp nhất đọc được là 6 GB (FramePack).
3. **Gói Flow PRO đủ cho khoảng 1 video lai 20 phút hoặc 2 video lai 12 phút mỗi tháng**, không đủ cho video toàn AI (mục 5).
4. **Watermark là vấn đề cần quyết sớm.** Google tự gắn watermark nhìn thấy được cho người dùng ở Việt Nam, trừ gói Ultra 20x. Ghi chú dự án cũng thấy nút tắt bị khóa.
5. **Sora không còn là lựa chọn API**: đã đóng ngày 24/09/2026.
6. **Chi phí tiền mặt không phải nút thắt của phương án lai.** Nút thắt là công người: kiểm chứng, duyệt giải phẫu, dựng nhịp và quản lý quyền.

## 2. Máy hiện có

[ĐO TẠI MÁY] bằng `nvidia-smi`, `free -h`, `lscpu`, `df -h`, `node -v`, `snap list blender`:

| Hạng mục | Giá trị | Hệ quả |
|---|---|---|
| GPU | GTX 1650 Ti, 4096 MiB | Hợp EEVEE và preview; không hợp diffusion video |
| CPU | i5-10300H, 4 nhân 8 luồng | Nút thắt khi Remotion render và TTS chạy CPU |
| RAM | 15 GiB; lúc đo còn khả dụng 6,7 GiB | Đóng bớt ứng dụng khi render; tránh mesh hàng triệu mặt |
| Ổ đĩa | còn 236 GB | Đủ thử nghiệm; ProRes 1080p tốn chỗ nhanh |
| Phần mềm | Blender 5.3.1 snap, Node 22.23.2, OBS | Có sẵn |
| Thiếu trong PATH | `ffmpeg`, `ffprobe`, `kdenlive` | Có một bản ffmpeg-static ở `/home/acer/Desktop/work/game/node_modules/ffmpeg-static/ffmpeg`; dự án nên có bản riêng |

**Đính chính dossier:** mục 6.2 của dossier ghi máy là Dell Latitude 5420, GPU chưa xác minh. Máy đo được hôm nay có GTX 1650 Ti; dùng số trong bảng này.

Chưa đo tốc độ render. Mọi giờ render bên dưới là ước tính.

## 3. Mô hình video AI

### 3.1. Dịch vụ cloud

| Mô hình | Độ dài clip | Độ phân giải | Giá | Quyền, watermark | Nhãn và nguồn |
|---|---|---|---|---|---|
| Omni Flash 1.2 trong Flow | 3-10 s; 3-15 s với Plus/Pro/Ultra; nối thêm 3-10 s | 360p, 720p; upscale 1080p, 4K chỉ Ultra | 360p: 1 credit/s; 720p: 3 credit/s; giây 11-15 giá gấp đôi; upscale 1080p 0 credit cho clip 1-10 s | SynthID ẩn; watermark nhìn thấy ở Việt Nam trừ Ultra 20x | [ĐÃ MỞ NGUỒN GỐC] [credit](https://support.google.com/flow/answer/16526234), [tính năng](https://support.google.com/flow/answer/16352836?hl=en), [watermark](https://support.google.com/flow/answer/16353333) |
| Veo 3.1 Lite trong Flow | 4, 6, 8 s; không extend | 720p | 10 credit/lượt; Ultra 5 | như trên | [ĐÃ MỞ NGUỒN GỐC] cùng ba trang |
| Gemini Omni 1.2 Flash (API) | 3-15 s | 360p đến 4K (1080p, 4K là upsample) | 0,023 / ~0,07 / 0,104 / 0,209 USD mỗi giây; không có bậc miễn phí | Google không nhận quyền sở hữu nội dung | [ĐÃ MỞ NGUỒN GỐC] [giá](https://aistudio.google.com/docs/pricing), [mô hình](https://aistudio.google.com/docs/video), [điều khoản](https://aistudio.google.com/docs/terms) |
| Veo 3.1 (API) | 4, 6, 8 s | 720p, 1080p; bản chuẩn có 4K | Lite có âm thanh 720p 0,05 USD; bản chuẩn 0,40 USD. Trang ghi "/ 1 count", không định nghĩa đơn vị | Bản preview trên Gemini API đã đóng 22/10/2026; bản GA còn trên nền tảng Cloud | [ĐÃ MỞ NGUỒN GỐC] [giá Cloud](https://cloud.google.com/vertex-ai/generative-ai/pricing), [vòng đời](https://docs.cloud.google.com/gemini/platform/models/veo/3-1-generate). Đơn vị giá: [CHƯA XÁC MINH] |
| Sora 2 | không áp dụng | không áp dụng | không áp dụng | Models và Videos API đóng 24/09/2026, không có API thay thế tương đương | [ĐÃ MỞ NGUỒN GỐC] [OpenAI](https://developers.openai.com/api/docs/guides/video-generation) |
| Muse Video 2 | 4-30 s | chỉ 720p, 24 fps | 0,08 USD/s đầu ra; video đầu vào cũng tính 0,08 USD/s | Bên dùng sở hữu output; Content Seal ẩn trong ứng dụng Muse/Meta AI. Việt Nam không nằm trong danh sách cấm, nhưng trang cũng không xác nhận được phép | [ĐÃ MỞ NGUỒN GỐC] [giá](https://dev.meta.ai/docs/pricing-rate-limits), [thông số](https://dev.meta.ai/docs/muse-video), [điều khoản](https://dev.meta.ai/legal/terms-of-service), [địa lý](https://dev.meta.ai/legal/geographic-use-policy), [thông báo](https://about.fb.com/news/2026/12/introducing-muse-image-2-muse-video-2-new-ai-features/) |
| Runway Gen-4.5 | 2-10 s (theo dossier, không mở lại lượt này) | 720p (như trên) | 12 credit/s = 0,12 USD/s qua API; gói Standard 15 USD/tháng có 625 credit | Không hạn chế dùng output cho thương mại; Runway được dùng output để huấn luyện | [ĐÃ MỞ NGUỒN GỐC] [giá API](https://docs.dev.runwayml.com/guides/pricing/), [gói](https://runway.com/pricing), [điều khoản](https://runway.com/terms-of-use) |
| Kling 4.5 | chưa đọc được | 480p nháp, 1080p | qua Runway: 0,066 (480p) / 0,246 (1080p) USD/s | Xem cảnh báo dưới bảng | Giá: [ĐÃ MỞ NGUỒN GỐC] của Runway. Giá trực tiếp từ Kling: [CHƯA XÁC MINH], [trang giá](https://kling.ai/dev/pricing) không hiện số |
| Seedance 2.6 | 4-30 s | 720p, 1080p, 4K | qua Runway: 0,32 / 0,72 / 1,17 USD/s. BytePlus: khoảng 0,244-0,253 USD/s ở 720p | Chưa đọc được điều khoản BytePlus | Runway: [ĐÃ MỞ NGUỒN GỐC]. BytePlus và độ dài: [NGUỒN THỨ CẤP] [json2video](https://json2video.com/video-models/seedance-2.6/), [Yotta Labs](https://www.yottalabs.ai/post/seedance-2-6-pricing-cost-per-second-flagship-vs-flash) |

**Cảnh báo điều khoản Kling.** [Điều khoản người dùng](https://kling.ai/docs/user-policy) (18/12/2026) cấm dùng output cho mục đích thương mại khi chưa có văn bản cho phép và đòi gắn nhãn Kling. [Điều khoản API trả phí](https://kling.ai/document-api/guides/protocols/paid-service.md) (21/04/2026) lại không hạn chế dùng thương mại. Điều khoản riêng cho hội viên web không đọc được. Kết luận: không dùng Kling bản web cho kênh kiếm tiền khi chưa đọc được điều khoản đó.

**Quyền thương mại của Flow.** Trang trợ giúp không trả lời thẳng câu hỏi thương mại mà dẫn sang Terms of Service. Google nói không nhận quyền sở hữu nội dung. Cần người dùng đọc điều khoản áp dụng cho tài khoản mình. [Chính sách dùng AI](https://policies.google.com/terms/generative-ai/use-policy) cấm nói nội dung tạo sinh là do con người làm nhằm lừa dối.

### 3.2. Mã nguồn mở

| Mô hình | License | VRAM công bố | Chạy trên 4 GB? | Nguồn [ĐÃ MỞ NGUỒN GỐC] |
|---|---|---|---|---|
| Wan2.2 TI2V-5B | Apache 2.0 | ≥24 GB; bản 14B ≥80 GB | Không theo công bố | [GitHub](https://github.com/Wan-Video/Wan2.2) |
| Wan2.1 T2V-1.3B | Apache 2.0 | 8,19 GB, 480p | Không theo công bố | [GitHub](https://github.com/Wan-Video/Wan2.1) |
| LTX-2.5 | Cộng đồng LTX-2.x: miễn phí nếu doanh thu dưới 10 triệu USD/năm; không được gỡ watermark, phải công bố nội dung máy tạo | Không nêu số; bộ tải khoảng 66 GiB | Không thực tế với RAM 16 GB [ƯỚC TÍNH] | [GitHub](https://github.com/Lightricks/LTX-2), [license](https://raw.githubusercontent.com/Lightricks/LTX-2/main/LICENSE-2_x), [model](https://huggingface.co/Lightricks/LTX-2.5) |
| HunyuanVideo 1.5 | License Tencent; **không áp dụng ở EU, Anh, Hàn Quốc** | 14 GB khi đã offload | Không | [GitHub](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5), [license](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5/blob/main/LICENSE) |
| FramePack | Apache 2.0 | ≥6 GB, RTX 30/40/50; GTX 10/20 chưa thử | Không theo công bố | [GitHub](https://github.com/lllyasviel/FramePack) |

- Có người trong cộng đồng nói đã chạy bản nén trên card 4 GB. [Bài tổng hợp ngày 29/11/2026](https://www.ssdnodes.com/learn/lang/vi/ai-video-on-a-4gb-laptop-gpu) [NGUỒN THỨ CẤP] dẫn con số khoảng 30 phút cho 6 giây trên RTX 3050 4 GB và nói rõ tác giả không tự đo.
- Cùng bài đó dẫn README của ComfyUI nói model lớn có thể chạy với 4 GB VRAM + 8 GB RAM nhờ offload. Đây là tuyên bố chung, không kèm số đo cho Wan hay LTX; tôi chưa mở README gốc.
- Không tìm thấy benchmark cho GTX 1650 Ti. Nếu thử, coi là thí nghiệm học hỏi, không phải nền tảng sản xuất.
- Trang tổ chức [Wan-Video trên GitHub](https://github.com/Wan-Video) chỉ hiện tới Wan2.2; Wan 3 có trong bảng giá Runway nhưng chưa thấy trọng số mở ở đó.

## 4. Giọng đọc, đồ họa, asset

### 4.1. TTS tiếng Anh Mỹ

| Dịch vụ | Giá | Thương mại | Lưu ý | Nguồn |
|---|---|---|---|---|
| ElevenLabs | Starter 6 USD (30k credit), Creator 22 USD (121k credit); 1 credit/ký tự với v4, v3, Multilingual v2. API 0,08 USD/1k ký tự | Có ở gói trả phí; **gói Free không**; dịch vụ Beta không | Changelog nói v4 đã có, không ghi rõ còn beta hay không. Trang giá và trang API ghi số ký tự kèm gói khác nhau | [ĐÃ MỞ NGUỒN GỐC] [giá](https://elevenlabs.io/pricing), [API](https://elevenlabs.io/pricing/api), [quyền](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform), [điều khoản](https://elevenlabs.io/terms-of-use), [v4](https://elevenlabs.io/docs/changelog/2026/9/28) |
| Google Chirp 3 HD | Miễn phí 1 triệu ký tự/tháng, sau đó 30 USD/1 triệu | Điều khoản Cloud chưa mở riêng | Phải bật billing, tự trừ tiền khi vượt | [ĐÃ MỞ NGUỒN GỐC] [giá](https://cloud.google.com/text-to-speech/pricing) |
| Gemini 3.8 Flash TTS | 9 USD/1 triệu token âm thanh (25 token/giây); tăng lên 18 USD từ 01/01/2027. Có bậc miễn phí | Google không nhận quyền sở hữu | Bậc miễn phí: Google dùng dữ liệu để cải tiến, có người duyệt | [ĐÃ MỞ NGUỒN GỐC] [giá](https://aistudio.google.com/docs/pricing), [điều khoản](https://aistudio.google.com/docs/terms) |
| OpenAI TTS | tts-1 15 USD, tts-1-hd 30 USD/1 triệu ký tự | Phải báo người nghe đây là giọng AI | **Cả ba model đóng 06/01/2027.** Loại | [ĐÃ MỞ NGUỒN GỐC] [hướng dẫn](https://developers.openai.com/api/docs/guides/text-to-speech), [giá](https://developers.openai.com/api/docs/pricing) |
| Kokoro-82M | 0 USD, chạy máy | Apache 2.0 | 20 giọng Mỹ; điểm tự chấm cao nhất là af_heart (A), af_bella (A-). Giọng nam cao nhất chỉ C+ | [ĐÃ MỞ NGUỒN GỐC] [model](https://huggingface.co/hexgrad/Kokoro-82M), [giọng](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md) |
| Pocket TTS (Kyutai) | 0 USD, chạy CPU | Code MIT; **license từng giọng riêng**, chưa kiểm tra | Công bố khoảng 6 lần thời gian thực trên MacBook Air M4 | [ĐÃ MỞ NGUỒN GỐC] [GitHub](https://github.com/kyutai-labs/pocket-tts) |
| Chatterbox | 0 USD | MIT; mọi file có watermark ẩn Perth | **Ngừng bảo trì từ 08/2026.** Không chọn làm nền | [ĐÃ MỞ NGUỒN GỐC] [GitHub](https://github.com/resemble-ai/chatterbox) |

**Đề xuất:** dùng Kokoro cho bản nháp và đo nhịp. Bản phát hành chọn qua nghe mù giữa người đọc thật, ElevenLabs trả phí và Gemini TTS. Tên khoa học cần bảng phát âm và người nghe lại.

### 4.2. Remotion, Blender, web 3D

- **Remotion** [ĐÃ MỞ NGUỒN GỐC]: miễn phí cho cá nhân và công ty tối đa 3 người, gồm dùng thương mại và render tự động. Từ 4 người: Creators 25 USD/ghế/tháng, hoặc Automators 0,01 USD/render, tối thiểu 100 USD/tháng. Freelancer hay agency cùng vận hành dự án được cộng vào số người. Nguồn: [giá](https://www.remotion.dev/docs/license/pricing), [FAQ](https://www.remotion.dev/docs/license/faq).
- **GPU trong Remotion** [ĐÃ MỞ NGUỒN GỐC]: chế độ headless tắt GPU mặc định; nội dung Three.js cần `gl: angle`. Nguồn: [GPU](https://www.remotion.dev/docs/gpu), [three](https://www.remotion.dev/docs/three).
- **Blender**: phần mềm GPL. Tôi chưa mở được trang license và manual của blender.org (403), cũng chưa mở được FAQ của GNU (429). Dossier trước ghi output tự làm được dùng thương mại; lượt này [CHƯA XÁC MINH] lại.
- **Mặt nước**: three.js có [ví dụ ocean](https://threejs.org/examples/webgl_shaders_ocean.html) và file `Water.js`, `WaterMesh.js` trong `examples/jsm/objects` ([repo MIT](https://github.com/mrdoob/three.js), kiểm tra bằng GitHub API). Blender có Ocean modifier, nhưng manual bị 403 nên chưa trích thông số.
- **Cảnh dưới nước** [đánh giá kỹ thuật, chưa test]: phần lớn cảnh nằm dưới mặt nước nên không cần mô phỏng sóng. Sương theo độ sâu, hạt trôi, vệt sáng giả và caustics dạng texture nhẹ hơn nhiều so với volumetric thật.

### 4.3. Model 3D đã kiểm tra license

Nguồn: [Sketchfab API công khai](https://api.sketchfab.com/v3/models/99b1a34bcde94d94a432d257c405dab9), gọi từng model bằng `curl` không đăng nhập ngày 22/12/2026. [ĐÃ MỞ NGUỒN GỐC] cho nhãn license và mô tả; **chưa tải, chưa mở lưới, chưa kiểm giải phẫu**. CC BY cho phép thương mại và bắt buộc ghi công.

| Loài | Model | Tác giả | License | Số mặt / số animation | Đánh giá |
|---|---|---|---|---|---|
| Cá voi xanh | [Blue Whale - Rigged, 5 Realistic Animations](https://sketchfab.com/3d-models/blue-whale-rigged-5-realistic-animations-99b1a34bcde94d94a432d257c405dab9) | Animal Animator | CC BY | 324,072 / 5 | Ứng viên chính: có rig. Trang tác giả nói quy trình có công cụ AI hỗ trợ; cần đối chiếu giải phẫu |
| Cá voi xanh | [Blue whale Balaenoptera musculus](https://sketchfab.com/3d-models/blue-whale-balaenoptera-musculus-5d1470323d884f769152ee685bdebf8b) | Museo [UV] Historia Natural | CC BY | 1,358,962 / 0 | Bảo tàng; scan tượng đất sét tỉ lệ 1:65, hợp làm tham chiếu hình khối |
| Cá voi xanh (xương) | [Blue whale skeleton](https://sketchfab.com/3d-models/blue-whale-skeleton-8502dbef80ed4aa688c13c90cb14de73) | NHM_Imaging | CC BY-NC-SA | 123,650 / 0 | **LOẠI**: cấm thương mại. Chỉ để xem |
| Cá nhà táng (xương) | [マッコウクジラ　Sperm whale](https://sketchfab.com/3d-models/sperm-whale-f2b70b53eaad4f7fa807827ab68cbe2f) | 大阪市立自然史博物館　Osaka Museum of Natural History | CC BY | 899,874 / 0 | Bảo tàng; con cái 9,1 m theo mô tả, không dùng làm cỡ con đực |
| Cá nhà táng | [sperm whale (Physeter macrocephalus)](https://sketchfab.com/3d-models/sperm-whale-physeter-macrocephalus-c9b08c2d31d64b1abc4146903a99bd1c) | Museo [UV] Historia Natural | CC BY | 1,897,676 / 0 | Bảo tàng; tượng tỉ lệ 1:55 |
| Cá nhà táng | [Animated Sperm Whale](https://sketchfab.com/3d-models/animated-sperm-whale-3076676b30294c119ec2065c3bf3dc47) | Anees Animates | CC BY | 83,986 / 2 | Có rig theo mô tả tác giả |
| Cá nhà táng (nội tạng) | [sperm whale interior](https://sketchfab.com/3d-models/sperm-whale-interior-1361795d2b7d4338a253bb91d6d77b14) | Exmoor beast | CC BY | 64,898 / 1 | Hợp tập về áp suất; phải đối chiếu tài liệu giải phẫu |
| Cá voi lưng gù (xương) | [ザトウクジラ　Humpback whale](https://sketchfab.com/3d-models/humpback-whale-9a35c91babc947909a633d83222e8031) | 大阪市立自然史博物館　Osaka Museum of Natural History | CC BY | 889,916 / 0 | Bảo tàng |
| Whale fall | [Whale Fall at the Davidson Octopus Gardens](https://sketchfab.com/3d-models/whale-fall-at-the-davidson-octopus-gardens-1f3e23b319734019a3d5f251ea43975a) | MBARI | CC BY | 4,999,999 / 0 | MBARI đăng; photogrammetry thật dưới đáy biển. Loài chưa xác định. Rất nặng |
| Cá voi đầu bò Bắc Đại Tây Dương (xương) | [Skeleton - North Atlantic Right Whale](https://sketchfab.com/3d-models/skeleton-north-atlantic-right-whale-5c8664c56f9a4cf3ae6d9b8ec33b8dba) | Ingenium Canada | CC BY | 722,548 / 0 | Bảo tàng; từ bản scan xương thật |
| Mực colossal | [Colossal squid full](https://sketchfab.com/3d-models/colossal-squid-full-903030ef4c214268b7f49e45e8aa8790) | frojidas | CC BY | 123,972 / 0 | Không phải nguồn bảo tàng; kiểm tra móc xúc tu, vây, tỉ lệ mantle |
| Mực giant | [Giant Squid](https://sketchfab.com/3d-models/giant-squid-51b3061645964e51af6ba724fa5fcdc1) | 3XH6R | CC BY | 600 / 0 | Quá thô; coi như **chưa có** model Architeuthis dùng được |
| Megalodon (răng) | [Vertebrate: Carcharocles megalodon (PRI 55188)](https://sketchfab.com/3d-models/vertebrate-carcharocles-megalodon-pri-55188-06e0bef4795840b4b21d17e5f51f3140) | Digital Atlas of Ancient Life | CC0 | 584,740 / 0 | Mẫu hóa thạch thật, dài khoảng 16 cm. Tốt nhất trong nhóm |
| Megalodon (thân) | [Megalodon](https://sketchfab.com/3d-models/megalodon-dc2b75f091964c26b05544f6a990e7ac) | Sealife Fan 3 | CC BY | 30,100 / 4 | Tác giả ghi là dựng lại từ model khác: rủi ro phái sinh. Chỉ tham khảo |
| Mosasaur (xương hàm) | [Mosasaurus jaw (marine reptile fossil)](https://sketchfab.com/3d-models/mosasaurus-jaw-marine-reptile-fossil-fba8fb473bd348729dbd24e310b8a2e1) | Museo [UV] Historia Natural | CC BY | 7,000,100 / 0 | Bảo tàng; hóa thạch vỡ, cần giảm lưới |
| Tylosaurus | [Tylosaurus](https://sketchfab.com/3d-models/tylosaurus-17a0332ed82b4383ae9fda9fa32b1080) | Julian Johnson-Mortimer | CC BY | 195,940 / 0 | Tác giả nói model khoảng 15 năm tuổi, có thể lỗi thời |
| Pliosaur | [Pliosaur (Jurassic Sea Predator) - Animated](https://sketchfab.com/3d-models/pliosaur-jurassic-sea-predator-animated-01dfc9e28ce5494181caec4b7d8baa3b) | Animal Animator | CC BY | 114,774 / 4 | Có rig 44 xương theo mô tả; mô tả là P. kevani 10 m |
| Ichthyosaur (hóa thạch) | [Stenopterygius quadriscissus TU664](https://sketchfab.com/3d-models/stenopterygius-quadriscissus-tu664-1dc0a7826fdd4279b8041fab6c370d07) | Musée national d'histoire naturelle Luxembourg | CC BY | 499,929 / 0 | Bảo tàng |
| Livyatan | [Lyviatan melvillei](https://sketchfab.com/3d-models/lyviatan-melvillei-06930476386a44e4877a8622fe76c0c1) | Marcel Schanz | CC BY | 486,298 / 0 | Mô tả sơ sài; kiểm tra nguồn |
| Basilosaurus | [Basilosaurus](https://sketchfab.com/3d-models/basilosaurus-a0bfac88574b4c778f9ad5ebac28d544) | Tim | CC BY | 42,729 / 0 | **LOẠI**: mô tả ghi lấy từ game Ark; nhãn CC BY không đáng tin |
| Leedsichthys | [Leedsichthys](https://sketchfab.com/3d-models/leedsichthys-280de67538a6446facfc0b62638a6c2f) | Tim | CC BY | 13,222 / 0 | **LOẠI**: mô tả ghi lấy từ game Ark |

- **Nhãn CC trên Sketchfab không chứng minh người đăng có quyền.** Hai model ghi lấy từ game Ark vẫn mang nhãn CC BY. Kết quả tìm kiếm còn có model mang tên Sea of Thieves và Dino Crisis. Ưu tiên bảo tàng và viện nghiên cứu, rồi đến tác giả có quy trình rõ.
- Model trên 500.000 mặt cần giảm lưới trước khi vào cảnh trên GPU 4 GB.
- **Khoảng trống:** chưa có mực khổng lồ (Architeuthis) và thân megalodon đạt chuẩn khoa học. Với megalodon, nên dùng răng thật + bóng dáng có dải sai số thay vì một cơ thể "chắc chắn".
- Silhouette 2D: [PhyloPic](https://www.phylopic.org/articles/image-usage) có CC0, CC BY, nhưng cũng có NC. Lọc license theo từng hình.
- Smithsonian Open Access và 3D: 403, [CHƯA XÁC MINH].

### 4.4. Bản đồ, dữ liệu biển, footage

| Nguồn | Quyền | Dùng thế nào |
|---|---|---|
| [GEBCO_2026](https://www.gebco.net/data-products/gridded-bathymetry-data) | Public domain, lưới 15 giây cung, xin ghi nguồn | **Chọn chính** cho bản đồ độ sâu, đưa vào Blender hoặc Remotion |
| [NOAA ETOPO 2022](https://www.ncei.noaa.gov/products/etopo-global-relief-model) | 15/30/60 giây cung; trang có cách trích dẫn, không nêu license | Dự phòng, đối chiếu |
| [Cesium World Bathymetry](https://cesium.com/platform/cesium-ion/content/cesium-world-bathymetry/) | Dữ liệu qua Cesium ion; [gói miễn phí](https://cesium.com/platform/cesium-ion/pricing/) không dành cho công ty có doanh thu hoặc vốn trên 50.000 USD; gói thương mại từ 149 USD/tháng; [điều khoản](https://cesium.com/legal/terms-of-service/) đòi hiện logo và hạn chế dùng dữ liệu sau khi hết hạn | Chỉ dùng làm tham khảo; tránh làm nền video |
| [NOAA Ocean Exploration](https://oceanexplorer.noaa.gov/about/media-kit/) | Video trên portal là public domain, ghi công; ảnh có chữ "copyright" phải xin phép | Nguồn footage biển sâu chính; phần lớn 1920×1080 |
| [NOAA Fisheries](https://www.fisheries.noaa.gov/website-policies-and-disclaimers) | Ảnh NOAA tự chụp không có bản quyền tại Mỹ; ảnh của bên khác phải xin | Kiểm từng credit; trang không nói riêng về video |
| [NASA](https://www.nasa.gov/nasa-brand-center/images-and-media/) và [Perpetual Ocean](https://science.nasa.gov/svs/perpetual-ocean) | Nhìn chung không có bản quyền tại Mỹ; ghi nguồn, không ngụ ý NASA bảo trợ | Dòng hải lưu 1080p, still 7680×4320 |
| [MBARI](https://www.mbari.org/about/for-media/media-request/) | Có thể thu phí, không nhận yêu cầu kiểu stock, video cần ít nhất 4 tuần | Không tính vào kế hoạch. Model whale fall CC BY ở trên là ngoại lệ |
| [Pexels](https://www.pexels.com/license/) | Miễn phí, không bắt buộc ghi công; không bán bản chưa sửa | Cảnh phụ; tự kiểm đúng loài |
| [YouTube Audio Library](https://support.google.com/youtube/answer/3376882) | Kiếm tiền được; bài CC phải ghi công | Nhạc và hiệu ứng mặc định |

## 5. So sánh phương án và chi phí

### 5.1. Công thức và giả định

- Giây AI phải tạo: `G = T × p × k / u`. T là thời lượng, p là tỉ lệ cảnh AI, k là số lượt tạo cho mỗi clip đạt, u là phần dùng được của clip.
- **Ca cơ sở: k = 2, u = 0,6.** u dựa trên quan sát dự án cũ: hai clip Veo 8 giây chỉ dùng được khoảng 4,45 và 4,6 giây (55-58%). Mẫu rất nhỏ và là cảnh người, không phải cá voi. k = 2 là giả định.
- Ca lạc quan: k = 1,5, u = 0,8. Ca xấu: k = 3, u = 0,55.
- Lời đọc: 150 từ/phút, 6 ký tự/từ. 12 phút ≈ 10.800 ký tự, 20 phút ≈ 18.000 ký tự. Nhân 1,5 cho phần đọc lại.
- Chưa tính: thuế, điện, tạo ảnh, công người, làm tròn clip, giá thay đổi.

### 5.2. Chi phí video AI [ƯỚC TÍNH từ giá gốc ở mục 3]

| Trường hợp | Giây phải tạo (lạc quan / cơ sở / xấu) | Veo Lite Flow, credit | Omni 360p + upscale, credit | Omni 720p, credit | Omni API 720p, USD | Muse Video 2, USD |
|---|---:|---:|---:|---:|---:|---:|
| 12 phút, 15% AI | 203 / 360 / 589 | 253 / 450 / 736 | 203 / 360 / 589 | 608 / 1.080 / 1.767 | 14 / 25 / 41 | 16 / 29 / 47 |
| 20 phút, 15% AI | 338 / 600 / 982 | 422 / 750 / 1.227 | 338 / 600 / 982 | 1.013 / 1.800 / 2.945 | 24 / 42 / 69 | 27 / 48 / 79 |
| 12 phút, 100% AI | 1.350 / 2.400 / 3.927 | 1.688 / 3.000 / 4.909 | 1.350 / 2.400 / 3.927 | 4.050 / 7.200 / 11.782 | 95 / 168 / 275 | 108 / 192 / 314 |
| 20 phút, 100% AI | 2.250 / 4.000 / 6.545 | 2.813 / 5.000 / 8.182 | 2.250 / 4.000 / 6.545 | 6.750 / 12.000 / 19.636 | 158 / 280 / 458 | 180 / 320 / 524 |

Ca cơ sở, 100% AI, với mô hình đắt hơn: 12 phút tốn khoảng 288 USD (Gen-4.5), 590 USD (Kling 4.5 1080p), 768 USD (Seedance 2.6 720p qua Runway). 20 phút: 480 / 984 / 1.280 USD.

**So với gói đang có:** Google AI Pro có [1.000 credit Flow/tháng](https://one.google.com/about/google-ai-plans/), giá [19,99 USD/tháng tại Mỹ](https://one.google.com/intl/en_us/about/google-ai-plans/). Ở ca cơ sở với Veo Lite, đó là 2 video lai 12 phút hoặc 1 video lai 20 phút. Một video 12 phút toàn AI cần khoảng 3 tháng credit. Số dư 950 credit là số xác minh ngày 17/12/2026, ghi chú cũ sau đó còn ghi 930; lượt này không kiểm tra lại.

### 5.3. Chi phí giọng đọc [ƯỚC TÍNH]

| Lựa chọn | 12 phút (16.200 ký tự) | 20 phút (27.000 ký tự) |
|---|---|---|
| Kokoro | 0 USD | 0 USD |
| Chirp 3 HD | 0 USD nếu còn trong 1 triệu ký tự/tháng | như trái |
| Gemini 3.8 Flash TTS, giá đến 31/12/2026 | khoảng 0,24 USD | khoảng 0,41 USD |
| ElevenLabs API | khoảng 1,30 USD | khoảng 2,16 USD |
| ElevenLabs gói | vừa Starter 6 USD | sát trần Starter 30k credit |

### 5.4. Thời gian máy render Blender [ƯỚC TÍNH, chưa đo]

Công thức: `T × tỉ lệ 3D × 24 fps × giây mỗi khung / 3600`.

| Cảnh 3D | 1 giây/khung | 3 giây/khung | 10 giây/khung |
|---|---:|---:|---:|
| 12 phút, 20% 3D | 1,0 giờ | 2,9 giờ | 9,6 giờ |
| 20 phút, 20% 3D | 1,6 giờ | 4,8 giờ | 16 giờ |
| 12 phút, 50% 3D | 2,4 giờ | 7,2 giờ | 24 giờ |
| 20 phút, 50% 3D | 4 giờ | 12 giờ | 40 giờ |

### 5.5. Năm phương án

Chi phí là tiền biến đổi mỗi video, ca cơ sở, chưa gồm công người và phí gói tháng. Các cột còn lại là đánh giá biên tập.

| Phương án | 12 phút | 20 phút | Công sức | Chất lượng kỳ vọng | Rủi ro chính sách | Giải phẫu |
|---|---:|---:|---|---|---|---|
| A. Tư liệu thật + 2D motion | 0-2 USD | 0-3 USD | Trung bình; nặng ở tìm footage và quyền | Đáng tin; thiếu cảnh loài tuyệt chủng | Trung bình: "reused" nếu chỉ ghép clip | Cao nhất, nếu nhận đúng loài |
| B. 3D Blender so sánh kích thước | 0-2 USD + giờ máy | 0-3 USD + giờ máy | Cao ở tập đầu; giảm khi có thư viện | Rõ, riêng; CG trung bình trên máy này | Thấp-trung bình; tránh lặp một template | Cao nếu model và số đo được duyệt |
| C. Toàn AI video | khoảng 170-190 USD (Omni/Muse) | khoảng 280-320 USD | Trung bình; nặng ở lọc lỗi | Đẹp từng cảnh, khó nhất quán | **Cao**: dễ bị xem là sản xuất hàng loạt; phải khai báo | **Thấp nhất**: sai vây, tỉ lệ, số chi |
| **D. Lai: 40% footage, 25% 2D, 20% 3D, 15% AI** | khoảng 450 credit Flow, hoặc 25-29 USD API | khoảng 750 credit, hoặc 42-48 USD | Cao | Cân bằng nhất | Thấp-trung bình nếu có phân tích riêng và nhãn | Cao; AI không làm bằng chứng |
| E. Tranh tĩnh + 2.5D parallax + bản đồ | 0-2 USD, chưa tính tạo ảnh | 0-3 USD | Thấp-trung bình | Dễ đơn điệu quá vài phút | Trung bình-cao: dễ giống slideshow | Trung bình; duyệt từng tranh |

Tỉ lệ của D là điểm khởi đầu để thử, không phải công thức cố định. D thắng vì mỗi loại hình làm đúng việc: footage làm bằng chứng, 2D giải thích số liệu, 3D cho kích thước, AI cho cảnh không thể quay.

### 5.6. Ràng buộc chính sách [ĐÃ MỞ NGUỒN GỐC]

- [Chính sách kiếm tiền](https://support.google.com/youtube/answer/1311392): không chấp nhận nội dung "mass-produced, generic, repetitive, or manipulative", gồm slideshow và cốt truyện theo khuôn. Dùng lại nội dung mà không thêm giá trị đáng kể có thể làm **cả kênh** mất kiếm tiền, kể cả khi đã được phép.
- [Khai báo AI](https://support.google.com/youtube/answer/14328491): phải khai báo cảnh trông thật nhưng không xảy ra. Khai báo không tự làm giảm phân phối hay quyền kiếm tiền; liên tục không khai báo có thể bị phạt.
- Quy tắc nội bộ đề xuất: mọi cảnh AI hoặc 3D trông thật có nhãn trên hình "Reconstruction" hoặc "AI illustration".
- Không cắt, che hay xóa watermark bắt buộc. Nếu watermark không chấp nhận được thì đổi công cụ hoặc gói.

## 6. Tự động hóa

| Khâu | Mức tự động | Bắt buộc người duyệt |
|---|---|---|
| Thu thập metadata, nguồn, transcript | Cao | Chọn chủ đề và góc kể |
| Bảng fact: claim, nguồn, độ chắc chắn | AI soạn nháp | **Có**: mở nguồn, duyệt từng con số |
| Kịch bản | AI hỗ trợ | **Có**: luận điểm, giọng, hook |
| Shot list, manifest JSON | Cao | Duyệt loại hình cho từng cảnh |
| Kiểm license asset | Tự lấy nhãn, tự chặn NC và ND | **Có**: xác minh người đăng thật sự có quyền |
| Biểu đồ, bản đồ, thước tỉ lệ | Cao: Remotion đọc JSON | Duyệt số và đơn vị |
| Render Blender | Cao: headless, chạy đêm | **Có**: silhouette, vây, tỉ lệ trước khi render cuối |
| Clip AI qua Flow | Thấp: thao tác giao diện | **Có**: duyệt trước khi tiêu credit, duyệt từng clip |
| Clip AI qua API | Kỹ thuật cho phép | **Có**: trần ngân sách và duyệt chi tiêu |
| TTS, phụ đề | Cao | **Có**: nghe hết, tên khoa học |
| QA kỹ thuật (LUFS, khung đen, thiếu audio, thiếu credit) | Cao | Xem trọn video một lần ở tốc độ thường |
| Khai báo AI, tiêu đề, thumbnail, xuất bản | Chỉ soạn nháp | **Có, luôn luôn** |

Nguyên tắc: tự động hóa dữ liệu, render và kiểm lỗi; không tự động hóa phán đoán khoa học, quyền và xuất bản. Bài học cũ áp dụng ngay: kiểm track audio của từng MP4, vì Veo từng trả file không có âm thanh.

## 7. Thử nghiệm kỹ thuật cho giai đoạn sau

Chưa chạy thử nghiệm nào. T1-T6 không tốn tiền; T7 tiêu credit nên cần người dùng duyệt riêng. Ngưỡng là đề xuất.

| # | Thử nghiệm | Đo gì | Đạt khi |
|---|---|---|---|
| T1 | Blender EEVEE 1080p, 240 khung: cá voi xanh rig + thợ lặn + sương nước, chạy bản headless riêng | giây/khung, VRAM đỉnh, số lần hết bộ nhớ | trung vị ≤3 giây/khung, VRAM <3,6 GB, 0 lỗi |
| T2 | Kiểm giải phẫu 5 model: cá voi xanh, cá nhà táng, mực colossal, pliosaur, răng megalodon | sai lệch tỉ lệ dài/vây/đầu so với tài liệu; checklist đặc điểm loài | sai lệch ≤5%, 0 lỗi đặc điểm; không đạt thì loại |
| T3 | Remotion: đoạn 60 giây 1080p từ JSON gồm thước kích thước, đồ thị độ sâu, bản đồ GEBCO | thời gian render/giây video, RAM đỉnh, lỗi số | ≤10 giây render cho 1 giây video, 0 số sai |
| T4 | Giọng: 90 giây cùng kịch bản, Kokoro af_heart, af_bella, am_michael và bậc miễn phí Gemini TTS | điểm nghe mù 1-5 của ít nhất 5 người nghe tiếng Anh Mỹ, lỗi phát âm/100 từ, tốc độ | trung bình ≥4,0, ≤1 lỗi/100 từ |
| T5 | Quyền: lập sổ cho 20 clip NOAA/NASA | % clip có nguồn, credit, license, URL; phút/clip | 100% đủ trường; ít nhất 15/20 dùng được |
| T6 | Animatic 60 giây ghép A + B + 2D, chưa có AI | người xem thử kể lại ý chính, chỗ mất chú ý, số phút công thật | ≥4/5 người kể đúng ý chính |
| T7 (cần duyệt) | Cùng 3 cảnh, Omni 360p + upscale so với Veo Lite; trần 100 credit | k và u thực, lỗi giải phẫu, credit/giây đạt, watermark | k ≤2, u ≥0,6, 0 lỗi giải phẫu nặng |

Thứ tự: T5 và T2 trước, vì asset hỏng quyền hoặc sai giải phẫu sẽ làm các bước sau vô nghĩa. Sau đó T1, T3, T4, T6. Thay k, u và giây/khung đo được vào mục 5.

T4 gửi kịch bản lên Google nếu dùng Gemini TTS và cần API key của người dùng; bỏ phần này nếu chỉ muốn chạy cục bộ.

## 8. Điểm chưa xác minh

1. Điều khoản thương mại cụ thể cho output Flow của tài khoản đang dùng, và số dư credit hiện tại.
2. Điều khoản hội viên web và giá trực tiếp của Kling; điều khoản BytePlus cho Seedance.
3. Muse Video 2 có mở cho tài khoản ở Việt Nam hay không.
4. Đơn vị "count" trong bảng giá Veo trên Cloud.
5. ElevenLabs v4 có thuộc Beta Services hay không; hạn mức ký tự đúng của từng gói.
6. License từng giọng Pocket TTS.
7. Tốc độ render thật, tốc độ TTS thật và chất lượng hình trên máy này.
8. Độ chính xác giải phẫu của mọi model 3D trong bảng.
9. Các trang bị chặn: blender.org, docs.blender.org, opendata.blender.org, si.edu, 3d.si.edu (403); gnu.org, pixabay.com (429); civitai.com (403).

## 9. Tài liệu nội bộ đã đọc

- `/home/acer/Desktop/short/research/3d_video_skills_2026-12-20.md`
- `/home/acer/Desktop/short/knowledge/`: FAILURE_PATTERNS.md, QA_RUBRIC.md, VEO_PRODUCTION_PLAYBOOK.md, WORKING_PROMPT_PATTERNS.md
- `/home/acer/Desktop/youtube-long/Ocean_Giants_Research_Dossier_2026-12-22.md`, mục 5-7
