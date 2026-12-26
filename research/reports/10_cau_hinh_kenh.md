# 10. Cấu hình kênh YouTube

Ngày đọc nguồn: 26/12/2026, trang trợ giúp chính thức của YouTube (`https://support.google.com/youtube/answer/<số>?hl=en`, số ghi trong ngoặc vuông).
Nhãn: **[số]** là quy định đọc từ trang gốc; **[ĐỀ XUẤT]** là lựa chọn cho kênh này, không phải quy định của YouTube.
Tên kênh: **True Fathoms**, người dùng chốt ngày 26/12/2026. Tìm trên web không thấy nhãn hiệu, kênh hay công ty nào trùng đúng tên; chưa tra trực tiếp trong hệ thống USPTO và chưa kiểm @handle.

## 1. Thứ tự làm

1. Người dùng kiểm @truefathoms khi tạo kênh và tra tên ở USPTO.
2. Người dùng tạo kênh, bật xác minh 2 bước. YPP bắt buộc có xác minh 2 bước [72851].
3. Xác minh số điện thoại. Phải có trước khi đăng: tập 1 dài 14:54, tập 2 dài 13:14 nên chưa vướng mốc 15 phút, nhưng **thumbnail riêng cần bước này** [9890437].
4. Xin quyền nâng cao bằng giấy tờ hoặc video, thường duyệt trong 24 giờ; không phải kênh nào cũng có lựa chọn này. Cách khác là chờ đủ lịch sử kênh [9891124]. **Chapters, link bấm được trong mô tả, ghim bình luận và A/B test đều cần quyền nâng cao** [9890437]; nộp hồ sơ YPP cũng cần [72851].
5. Điền các mục bên dưới, rồi mới đăng tập 1.

## 2. Ảnh và nhận diện

| Mục | Quy định | Đề xuất |
|---|---|---|
| Ảnh đại diện | JPG, PNG, BMP hoặc GIF tĩnh; tối đa 15 MB; hiện ở 98×98 px [10456525] | Làm 800×800, cá voi và vạch thước, không chữ |
| Banner | Tối thiểu 2048×1152; khuyên 2560×1440; tối đa 6 MB; vùng an toàn 1235×338 ở cỡ tối thiểu [10456525] | Làm 2560×1440. Vùng an toàn quy đổi khoảng 1544×423 ở giữa. Chữ: tên kênh và "How do we know?" |
| Watermark | Vuông, từ 150×150, dưới 1 MB; chọn 15 giây cuối, từ một mốc, hoặc cả video [10456525] | 15 giây cuối hoặc từ một mốc, để không đè nhãn nguồn. Bị ẩn khi end screen hiện [6388789] |
| Handle | 3 đến 30 ký tự; chữ, số, gạch dưới, gạch ngang, chấm; đổi tối đa 2 lần trong 14 ngày [11585688] | Trùng tên kênh, không số |
| Tên kênh | Đổi tối đa 2 lần trong 14 ngày [2657964] | Chốt trước khi đăng |
| Link hồ sơ | Tối đa 14 link [2657964] | Chưa cần |

Ảnh đã làm: `studio/out/brand/` (`avatar-800.png`, `banner-2560x1440.jpg`, `watermark-300.png`). Mã nguồn: `studio/brand/`. Vẽ lại: `npx remotion still brand/index.ts Avatar|Banner|Watermark <file>`; bản watermark 300 px thu nhỏ từ bản 800 px.

## 3. Studio, Settings

| Mục | Chọn | Lý do |
|---|---|---|
| Country of residence | Nước cư trú thật (Việt Nam nếu đúng) | YPP xét theo mục này [2976814]; Việt Nam có trong danh sách [7101720]. Không đặt United States để kéo khán giả Mỹ |
| Keywords | blue whale, megalodon, whale size, prehistoric ocean, marine biology, ocean documentary, sea creatures | [ĐỀ XUẤT] |
| Audience | **No, not made for kids** | Phim cho người lớn. Chọn nhầm "for kids" sẽ mất bình luận, end screen, card, watermark và quảng cáo cá nhân hóa [9527654] |
| Automatic captions | Luôn tải .srt của mình lên | Phụ đề tự động do YouTube tự tạo; ô trong Channel settings chỉ để ẩn từ có thể không phù hợp [6373554]. .srt phải là UTF-8 thuần, không định dạng [2734698]. Dự án đã xuất sẵn file này |
| Automatic dubbing | Bật **Manually review dubs before publishing**, hoặc bỏ chọn **Allow automatic dubbing** để tắt | Mặc định bật cho kênh đủ điều kiện, bản lồng tiếng không sửa được [15569972]. Tên khoa học và số đo dễ sai |
| Third-party AI training | Tắt | [ĐỀ XUẤT]; mục có trong Advanced settings [2976814] |
| Clips | Bật | [ĐỀ XUẤT], giúp người xem chia sẻ |
| Comments | Bật; giữ lại để duyệt bình luận có link | Có mục giữ bình luận chứa hashtag hoặc URL [16622701] |
| Permissions | Mời người khác bằng quyền Editor, không đưa mật khẩu | Editor đăng được video, nhưng không xóa được video đã đăng và không quản lý quyền [9481328] |

## 4. Chữ để dán

### Mô tả kênh

```
How big was megalodon, really? Could anything get bigger than a blue whale? And how would we even know?

True Fathoms looks at the ocean's biggest animals through the evidence: a piece of fossil backbone, a whale's neck bone, old whaling records, and how a length changes depending on where you put the tape. Each episode takes one big claim and follows it back to where the number came from.

We tell you what's measured, what's estimated, and what nobody knows yet. Sources are in the video descriptions.

Look for the ILLUSTRATION and RECONSTRUCTION labels on screen. Some of those visuals were made with AI tools.
```

### Mô tả mặc định khi tải lên (Upload defaults)

```
[Hai câu đầu: câu hỏi của tập, có 1 đến 2 từ khóa chính]

CHAPTERS
00:00 

SOURCES

IMAGE AND FOOTAGE CREDITS

Scenes marked ILLUSTRATION or RECONSTRUCTION are visual interpretations, not real footage.
This episode includes AI-generated visuals.
```

Đây là khung, không đăng nguyên. Mỗi tập phải thay dòng tiếng Việt, điền ít nhất 3 chapter, nguồn và credit. Bỏ câu "This episode includes AI-generated visuals." nếu tập đó không có hình AI.

## 5. Cho mỗi video

- **AI use: chọn Yes** cho tập 1 và tập 2. Phải khai khi có cảnh trông như thật mà không có thật; khai báo không làm giảm người xem hay kiếm tiền [14328491]. Nhãn ILLUSTRATION trên hình không thay được mục này.
- Mô tả tối đa 5.000 ký tự; ý chính ở những dòng đầu; dùng 1 đến 2 từ chính ở cả tiêu đề và mô tả [12948449].
- Tag chỉ có vai trò rất nhỏ, chủ yếu cho từ hay viết sai [146402]. Đặt ít: megalodon, megaladon, blue whale.
- Tối đa 3 hashtag hiện cạnh tiêu đề; quá 60 thì bị bỏ qua hết [6390658]. [ĐỀ XUẤT] dùng 2 đến 3 cái.
- Chapters: mốc đầu 00:00, ít nhất 3 mốc, mỗi đoạn từ 10 giây [9884579].
- End screen: 5 đến 20 giây cuối, tối đa 4 phần tử ở khung 16:9 [6388789]. Tập 1: 10 giây cuối còn trống ở nửa phải phía dưới, đủ cho một nút video và nút đăng ký, nhưng sẽ đè một phần đuôi cá voi. Tập 2: đoạn cá nhà táng cuối phim, đặt nút ở góc phải phía dưới. Cả hai chưa thử trong Studio.
- Card: tối đa 5 [6140493]. [ĐỀ XUẤT] 1 đến 2 cái, trỏ sang tập liên quan.
- A/B test: tối đa 3 tiêu đề hoặc thumbnail, chọn theo thời gian xem, tối đa 2 tuần; mọi thumbnail nên từ 1280×720 [16391400].

## 6. Trang chủ kênh

- Trailer cho người chưa đăng ký; video nổi bật cho người đã đăng ký; tối đa 12 mục [3219384].
- [ĐỀ XUẤT] Lúc đầu dùng tập 1 làm trailer, sau này cắt bản riêng 45 đến 60 giây.
- [ĐỀ XUẤT] Hai playlist: "How Big, Really?" (OG16, OG22) và "The Real Story" (OG18). Chỉ mở playlist khi có ít nhất hai video.

## 7. Kiếm tiền: mốc cần nhớ

| | Đến 31/01/2027 | Từ 01/02/2027, kênh mới |
|---|---|---|
| Chia doanh thu quảng cáo và Premium | 1.000 sub, cộng 4.000 giờ trong 12 tháng hoặc 10 triệu lượt xem Shorts/90 ngày [72851] | 1.000 sub, cộng **8.000 giờ** trong 365 ngày hoặc **20 triệu** lượt xem Shorts/90 ngày [12843009] |
| Bậc sớm: hội viên, Super Chat, Super Thanks, Shopping; chưa được chia doanh thu quảng cáo | 500 sub, 3 lần đăng công khai trong 90 ngày, cộng 3.000 giờ trong 12 tháng hoặc 3 triệu lượt xem Shorts/90 ngày [13429240] | Không đổi [12843009] |

- Từ 01/02/2027, kênh đã vào YPP phải đạt một trong ba để được tính là đang hoạt động: 1.000 giờ xem/365 ngày, 1 triệu lượt xem Shorts/90 ngày, hoặc 2 video dài hay 5 Shorts mỗi 90 ngày. Nếu tụt dưới chuẩn thì có thêm 90 ngày để phục hồi bằng mốc giờ xem hoặc mốc lượt xem Shorts [12843009].
- Mọi giờ xem và lượt xem trong bảng đều là loại hợp lệ, công khai; giờ xem từ Shorts Feed không tính vào mốc giờ xem [72851]. Mỗi tính năng của bậc sớm có điều kiện riêng [13429240].
- Nội dung làm hàng loạt, lặp lại, theo khuôn mẫu, ít giá trị thì không được kiếm tiền, dù dùng công cụ nào; nội dung nghiên cứu nguyên gốc có dùng AI thì có thể đủ điều kiện nếu đạt các chính sách khác [1311392]. Người duyệt xem cả phần giới thiệu kênh, tiêu đề và thumbnail.
- Thuế Mỹ và chi tiết khác: báo cáo 06.

## 8. Skill

- Đã tìm bằng `npx skills find` với bốn từ khóa. Skill về kênh YouTube và nhận diện đều dưới 200 lượt cài và chưa rõ uy tín, nên **không cài**.
- Đủ dùng với skill có sẵn: `titles-and-thumbnails` cho tiêu đề, `humanizer` cho chữ tiếng Anh, Remotion cho ảnh đại diện và banner.

## 9. Chưa xác minh

- Giới hạn ký tự của tên kênh. Mô tả kênh: tài liệu YouTube Data API ghi 1.000 ký tự (Codex đọc, tôi chưa mở lại).
- Kiểm chéo: Codex mở lại các trang được dẫn ngày 26/12/2026; các lỗi tìm được đã sửa vào bản này.
- Danh sách đầy đủ các ô trong Upload defaults, và điều kiện "official series playlist".
- Tra trực tiếp USPTO và @handle của True Fathoms.
- Hồ sơ YPP nộp trước 01/02/2027 nhưng chưa duyệt xong sẽ tính theo ngưỡng nào.
