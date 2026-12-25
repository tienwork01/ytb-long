# Làm cảnh 3D dưới nước thật hơn (24/12/2026)

Cảnh thử: `studio/out/look-test/before.mp4` và `after.mp4` (4 giây, 720p), mã `look_test.py` cùng thư mục. Đây là bản thử đầu; bản chính thức ở mục "Đã đưa vào mã chung".

| Lỗi trong mã cũ | Chỗ | Cách sửa trong cảnh thử |
|---|---|---|
| Nền nước và tia nắng vẽ theo tọa độ màn hình, máy quay đi mà nền đứng yên | `ocean/water.py` `water_colour` | Màu nước theo hướng nhìn; tia nắng là 4 lớp ở độ sâu khác nhau |
| Mọi màu mờ đi như nhau theo khoảng cách | `fade_into_water` | Đỏ tắt nhanh hơn lục và lam |
| Ánh sáng nền đều, con vật phẳng | `water_world`, `light_whale` | Nắng mạnh từ trên, bụng tối |
| Máy quay giảm về 0 ở mỗi mốc rồi tăng lại | `stage.py` `camera_state` | Đi đều, đung đưa nhẹ |
| Con vật bơi tại chỗ, bụi nước gần như đứng yên | `shots/whales.py` | Bụi và tia nắng trôi ngược, thân nghiêng nhẹ |
| Không nhòe chuyển động | `render_shot.py` | Trộn 4 khung con mỗi khung hình |
| Nét đều từ gần đến xa | `Stage` | Có độ sâu trường ảnh, hạt nhiễu nhẹ |

## Đã đưa vào mã chung (24/12/2026)

- Kiểu `natural` cho cảnh dưới nước, kiểu `classic` giữ nguyên cho hóa thạch và để đối chiếu: ba cảnh so với bản sao lưu lệch 0 đến 1 mức xám trên 255.
- Da: sẹo, nếp nhăn, vết loang, độ nhám không đều. Vây: cong, đưa nhẹ, gốc vây chìm vào thân. Cá voi: hết đường nối họng.
- Quy trình: skill `ocean-shot-look`; lệnh `pipeline/shots3d/sample.py`; vẽ đủ chỉ khi mẫu đã được duyệt.
- Độ động của nền: cảnh nước cũ 0,02 đến 0,09 (riêng `xray-close` 0,76), mới 0,39 đến 0,56, phim thật từ 0,80. Ngưỡng 0,30.
- Lần chấm mù đầu (4 cặp, trước khi sửa gốc vây): độ giống thật từ 2–3 lên 3–5 trên 10. Kết quả duyệt cuối ở mục dưới.
- Codex soát mã, tìm 9 lỗi, đã sửa; chưa soát lại sau khi sửa. Riêng bộ đo nền vẫn có thể cho đạt nhầm khi con vật chiếm gần hết khung. Cổng duyệt chưa có bài thử tự động.
- Tốc độ Full HD: khoảng 3 đến 4 giây mỗi khung.

## Duyệt mù thay người dùng (24/12/2026)

Người dùng giao việc duyệt mẫu cho Codex và một agent độc lập; cả hai cùng chọn bản mới mới được vẽ đủ.

| Vòng | xray-swim | body-fades | Lỗi chính |
|---|---|---|---|
| 1 | Loại | Loại | Đuôi bị cắt khỏi khung |
| 2 | Đạt | Loại | Vây ngực như dán vào thân |
| 3 | Đạt | Đạt | Hai bên chọn bản mới nhưng agent chấm thật kém bản cũ; tiếp tục sửa ánh sáng và thân trong suốt |
| 4 | Đạt, 6 và 7/10 | Đạt, 6 và 7/10 | Bản cũ 5/10 (xray), 4 và 5/10 (body) |
| 5 | | Đạt, 6 và 7/10 | Sau vòng 4 phát hiện mảng tối ở gốc vây lúc mờ dần, có cả ở bản cũ; sửa bằng `shots/cross_fade.py` rồi duyệt lại kèm ảnh đoạn chuyển |

Còn yếu: thân cá mập trơn và đơn giản, cột sống nhìn nhỏ như một vạch, tia vây kết thúc thành đường thẳng, có vệt xanh nhỏ dưới miệng ở đầu đoạn mờ dần.

Đã loại: Wan VACE (bản nhỏ khoảng 7 GB, máy có 4 GB VRAM); Deepreef (trả phí); skill `randroids-dojo/blender-production` (không đọc được phần kỹ thuật hình, chưa cài).
