"""Build the OG18 storyboard v1 table from scene definitions and check narration coverage."""
import re
import sys

ROOT = sys.argv[1]
NARRATION = ROOT + "/research/scripts/OG18_narration_v1.md"
OUT = ROOT + "/research/storyboards/OG18_storyboard_v1.md"
WPM = 150
PAD = 0.6  # seconds of breathing room per scene, as on OG22

# (id, first words of the scene's narration, type, picture, on-screen text, asset)
SCENES = [
    ("0-01", "November 20th, 1820.", "G", "Mở bằng hành động: buổi sáng trên boong, Chase cúi vá tấm vải lên chiếc thuyền lật ngửa; ngày và vị trí ghi đè lên hình", "NOV. 20, 1820 · PACIFIC OCEAN · RECONSTRUCTION", "G1"),
    ("0-02", "Owen Chase, first mate", "G", "Tiếp G1, khung gần hơn: tay đóng đinh lên miếng vải; không thấy rõ mặt", "OWEN CHASE · FIRST MATE · RECONSTRUCTION", "G1 (tiếp 0-01)"),
    ("0-03", "when he sees a very large whale", "G", "Xa xa, lưng cá nhà táng nổi trên mặt nước", "RECONSTRUCTION", "G2"),
    ("0-04", "It's lying quietly.", "G", "Gần hơn: đầu vuông hướng về máy quay, phun nước một lần", "RECONSTRUCTION", "G14"),
    ("0-05", "Then it comes at them", "G", "Con vật lao tới, sóng trắng trước đầu. Cắt ở khung đầu tiên đầu cá chạm mạn tàu; khung rung 6 khung hình cùng tiếng gỗ va mạnh; sau đó 0,3 giây im lặng trước cú thứ hai ở 0-06", "RECONSTRUCTION", "G3"),
    ("0-06", "Later it comes back", "G", "Cú thứ hai: mũi tàu vỡ, gỗ bật ra; không thấy cá voi sau cú này", "RECONSTRUCTION", "G5"),
    ("0-07", "Chase survived,", "R", "Trang tên sách 1821, đẩy chậm", "1821 · CREDIT: CHASE 1821, HARVARD LIBRARY VIA WIKIMEDIA COMMONS, PUBLIC DOMAIN", "R1"),
    ("0-08", "About eighty-five feet.", "2D", "Tàu hơn 87 ft nét đặc; cá nhà táng 85 ft nét đứt mọc ra cạnh tàu", "85 FT? · CHASE'S ESTIMATE · SHIP: A LITTLE OVER 87 FT", "lengths A (ship, sperm-whale)"),
    ("0-09", "This is the attack", "R", "Trang tên *Moby-Dick* bản in Mỹ 1851 (tờ 9 của bản scan)", "MOBY-DICK, 1851 · CREDIT: HERMAN MELVILLE, 1851, VIA WIKIMEDIA COMMONS, PUBLIC DOMAIN", "R7"),
    ("0-10", "But here's the problem.", "2D", "Plate lengths A thêm cá nhà táng 79 ft nét đặc; giữ tới hết câu hỏi, vạch 85 sáng nhẹ ở câu cuối", "79 FT · ONE CATCH DATASET · 85 FT?", "lengths B"),
    ("1-01", "Owen Chase was the Essex's first mate.", "R", "Trang tên sách, cận chữ \"FIRST MATE OF SAID VESSEL\" và \"1821\"", "CREDIT: CHASE 1821, HARVARD LIBRARY VIA WIKIMEDIA COMMONS, PUBLIC DOMAIN", "R1"),
    ("1-02", "He gives the whale's size", "R", "Trang chứa câu \"eighty-five feet\" (trang 27 theo Gutenberg, phải đối chiếu tờ trong bản scan); toàn trang rồi cận câu được tô", "\"AS WELL AS I COULD JUDGE\" · CREDIT NHƯ TRÊN", "R2"),
    ("1-03", "He never says how he arrived", "2D", "Thẻ chữ trên nền tối", "NO METHOD GIVEN · NO COMPARISON WITH THE SHIP", "Thẻ chữ"),
    ("1-04", "He did get closer looks.", "2D", "Plate sơ đồ nhìn từ trên: tàu; vị trí con vật lúc đầu và lúc nổi lại cách khoảng một thân tàu", "ABOUT ONE SHIP'S LENGTH · ILLUSTRATION", "P1 (plate Python, qua `shots`)"),
    ("1-05", "Even then, Chase wrote,", "2D", "Plate P1 thêm mũi tên lao vào tàu; câu trích hiện cạnh", "\"GAVE US AT FIRST NO ALARM\" · ILLUSTRATION", "P1"),
    ("1-06", "After that first blow,", "G", "Con vật nằm sát mạn tàu, mặt nước động; đếm tỉ lệ trước khi nhận (tàu hơn 87 ft)", "RECONSTRUCTION", "G13"),
    ("1-07", "So for about a minute,", "2D", "Tàu và lần lượt ba cỡ cá 52, 79, 85 ft đặt cạnh; 85 vẫn nét đứt", "52 · 79 · 85 FT · ILLUSTRATION", "lengths C"),
    ("1-08", "But it wasn't a calm minute.", "G", "Cận lỗ thủng trên chiếc thuyền đang vá (khung khác của G1)", "RECONSTRUCTION", "G1 (lần dùng thứ hai)"),
    ("1-09", "The ship was starting to settle", "G", "Giữa hai cú: tàu thấp dần ở mũi, người ở máy bơm; con vật quẫy ở xa", "BETWEEN THE TWO STRIKES · RECONSTRUCTION", "G4"),
    ("1-10", "So the number we have", "2D", "Thẻ chữ tóm tắt, rồi mờ sang mặt biển", "ONE SIZE ESTIMATE · NO METHOD RECORDED", "Thẻ chữ"),
    ("2-01", "Out on open water,", "3D", "Mặt biển trống từ độ cao boong tàu; không vật mốc", "ILLUSTRATION", "3D-1 (hoặc plate biển sẵn có)"),
    ("2-02", "Try a simple experiment.", "3D", "Cá nhà táng 52 ft nằm ngang, cách khoảng 200 ft", "52 FT · ~200 FT AWAY · ILLUSTRATION", "3D-2 (hoặc plate silhouette)"),
    ("2-03", "Now take an eighty-five-foot whale,", "3D", "Con 85 ft vẽ nét đứt (giả định), cách 330 ft, cùng góc nhìn", "HYPOTHETICAL 85 FT · 330 FT AWAY · ILLUSTRATION", "3D-2 (tiếp 2-02)"),
    ("2-04", "From the same spot,", "3D", "Hai hình chồng gần khít trong khung nhìn", "ALMOST THE SAME APPARENT LENGTH · ILLUSTRATIVE CALCULATION · ILLUSTRATION", "3D-2 (tiếp 2-02)"),
    ("2-05", "That's just geometry.", "2D", "Plate sơ đồ tia nhìn: mắt người, hai con ở 200 ft và 330 ft", "ASSUMES SAME POSE · IGNORES WAVES · ILLUSTRATION", "P2 (plate Python)"),
    ("2-06", "And the distance was an estimate too.", "2D", "Thẻ trích dẫn trên nền tối", "\"ABOUT TWENTY RODS\" · CHASE, 1821", "Thẻ chữ"),
    ("2-07", "So if we can't check his eyes,", "G", "Cá nhà táng sống bơi gần mặt nước, nhìn chéo", "ILLUSTRATION", "G12"),
    ("2-08", "And keep one claim in mind for later.", "2D", "Nền tối; đường nét đứt của một hàm dưới thoáng hiện", "84 FT? · GUINNESS WORLD RECORDS · ILLUSTRATION OF THE CLAIM", "P3 (plate hàm)"),
    ("3-01", "In 2015, a team of researchers", "G", "Cá nhà táng sống bơi (khung khác của G12), thẻ bài báo hiện góc dưới", "\"SIZING OCEAN GIANTS\" · PEERJ, 2015 · ILLUSTRATION", "G12 (lần dùng thứ hai)"),
    ("3-02", "For sperm whales, the size data came", "2D", "Plate sổ ghi kiểu bảng (chữ của mình, không tên người, không con dấu giả)", "IWC WHALING RECORDS · ILLUSTRATION", "P4 (plate sổ)"),
    ("3-03", "In the study's own table,", "2D", "Thanh 95% dừng ở khoảng 52 ft; dòng nhỏ ghi phần chữ của bài cho mức thấp hơn", "95% UNDER ~52 FT (TABLE 3) · TEXT GIVES A LOWER CUTOFF", "bars"),
    ("3-04", "The longest was about seventy-nine feet.", "2D", "Cá nhà táng 79 ft nét đặc trên thước", "79 FT · MALE · SOUTH PACIFIC · 1933", "lengths D"),
    ("3-05", "So Chase's whale would be about six feet longer", "2D", "Thêm 85 ft nét đứt cạnh 79 nét đặc; khoảng chênh sáng lên", "85 VS 79: ABOUT +6 FT", "lengths E"),
    ("3-06", "Six feet doesn't sound like much.", "2D", "Hai khối nặng ghi rõ hai mốc: con 52 ft là 1, con 85 ft là 4,4", "52 FT → 85 FT: ×4.4 · SAME SHAPE AND DENSITY ASSUMED", "bars"),
    ("3-07", "Now, can we trust those records?", "2D", "Plate sổ P4, vài con số bắt đầu rung", "ILLUSTRATION", "P4"),
    ("3-08", "The 2015 team warns", "2D", "Plate sổ P4b: hàng mẫu (không phải hàng 1933) có số con lớn tụt xuống, số con nhỏ nhảy lên vạch tối thiểu", "SOVIET WHALING · LENGTHS MISREPORTED · ILLUSTRATION", "P4b"),
    ("3-09", "A separate study, also from 2015,", "2D", "Thẻ ý kiến có ghi tên: tên bài, tác giả, một câu trích ngắn; không vẽ phân bố", "IVASHCHENKO & CLAPHAM, 2015: JAPANESE LENGTH DATA FOR FEMALE SPERM WHALES \"NOT CREDIBLE\"", "Thẻ chữ"),
    ("3-10", "So some big whales may have gone into the books", "R", "Tranh in đá Currier, đẩy chậm, chèn vào giữa đoạn 2D dài", "SPERM WHALING, C. 1852 · CREDIT: NATHANIEL CURRIER, BROOKLYN MUSEUM, PUBLIC DOMAIN", "R3"),
    ("3-11", "The records don't settle it either way.", "2D", "Chuyển sang đường nét đứt của hàm (gọi lại 2-08)", "", "P3 (tiếp sang 4-01)"),
    ("4-01", "Guinness World Records lists the largest jaw", "2D", "Hàm 16 ft 5 in nét đứt cạnh người 6 ft; thân 84 ft nét đứt mọc ra quanh hàm", "16 FT 5 IN · 84 FT AS LISTED BY GUINNESS · ILLUSTRATION OF THE CLAIM · ASSUMED SCALE: 6 FT PERSON", "P3 (tiếp 3-11)"),
    ("4-02", "That's almost Chase's number.", "2D", "Hai vạch nét đứt cạnh nhau, ghi rõ ai nói số nào", "84 FT · GUINNESS CLAIM · 85 FT · CHASE'S ESTIMATE", "lengths F"),
    ("4-03", "So where does the eighty-four come from?", "2D", "Thẻ nguồn", "GUINNESS: NO SOURCE GIVEN", "Thẻ chữ"),
    ("4-04", "The 2015 study mentions", "2D", "Thẻ nguồn thứ hai", "2015 STUDY: \"PURPORTED\" · CITES A 1995 BOOK", "Thẻ chữ"),
    ("4-05", "The two sources name different museums.", "2D", "Hai tên bảo tàng; dòng thời gian tên đổi năm 1992", "BRITISH MUSEUM (NATURAL HISTORY) → NATURAL HISTORY MUSEUM, 1992", "Thẻ chữ"),
    ("4-06", "We looked for the museum's own record", "R", "Ảnh thật một bộ đầu cá nhà táng ở bảo tàng Đại học Nagoya", "A SPERM WHALE HEAD SPECIMEN, NAGOYA · NOT THE LONDON JAW · PHOTO: KKPCW (KYU3), CC BY-SA 4.0, VIA WIKIMEDIA COMMONS", "R5"),
    ("4-07", "And even if the jaw is exactly as long", "2D", "Plate hàm nét đứt nhân theo tỉ lệ thành thân, ghi tỉ lệ là giả định", "ASSUMED PROPORTIONS · ILLUSTRATION OF THE CLAIM", "P3b"),
    ("4-08", "So the jaw may well be real.", "2D", "Hàm vẫn nét đứt, thân nét đứt mờ đi", "84 FT · UNVERIFIED", "P3b"),
    ("5-01", "So, could the whale that sank the Essex", "2D", "Gọi lại plate lengths A (lần dùng thứ hai)", "85 FT? · CHASE'S ESTIMATE", "lengths A"),
    ("5-02", "Here's what we know.", "G", "Mũi tàu vỡ, khung rộng hơn (lần dùng thứ hai của G5)", "RECONSTRUCTION", "G5"),
    ("5-03", "Here's what we don't.", "2D", "Ba thẻ hiện lần lượt", "CHASE'S ESTIMATE 85 · ONE DATASET 79 · JAW CLAIM 84, UNVERIFIED", "Thẻ chữ"),
    ("5-04", "So could a sperm whale really get that big?", "2D", "Vạch 85 vẫn nét đứt, không đổi sang nét đặc", "OPEN QUESTION", "lengths G"),
    ("5-05", "Chase might have been right.", "G", "Lưng cá voi ở xa (lần dùng thứ hai của G2)", "RECONSTRUCTION", "G2"),
    ("5-06", "He might have been off by a lot.", "G", "Gần hơn: đầu vuông hướng về máy quay (lần dùng thứ hai của G14)", "RECONSTRUCTION", "G14"),
    ("6-01", "And whatever its size,", "G", "Giữa hai cú: tàu thấp mũi, người ở máy bơm (lần dùng thứ hai của G4)", "AFTER THE FIRST HIT · RECONSTRUCTION", "G4"),
    ("6-02", "Then the whale came back.", "2D", "Plate P1b nhìn từ trên: tàu 3 knot, cá voi 6 knot, va vào mũi", "SHIP ~3 KNOTS · WHALE ~6 KNOTS · CHASE'S ESTIMATES · ILLUSTRATION", "P1b"),
    ("6-03", "As the ship filled", "G", "Hai khung: tàu đang nghiêng, người đẩy thuyền từ mạn tàu xuống nước; rồi tàu lật hẳn sang mạn", "RECONSTRUCTION", "G6a, G6b"),
    ("6-04", "The other two boats had been out chasing whales.", "G", "Hai thuyền chèo về, xác tàu nằm nghiêng phía sau; ba thuyền", "RECONSTRUCTION", "G7"),
    ("6-05", "The wreck stayed afloat for two more days.", "G", "Người cắt lỗ qua sàn xác tàu, chuyền bánh mì từ thùng bên dưới lên thuyền", "RECONSTRUCTION", "G8"),
    ("6-06", "It wasn't the only time.", "2D", "Thẻ nguồn tự dựng: tên báo, ngày, câu trích ngắn", "LITTELL'S LIVING AGE, NOV. 29, 1851 · \"A SHIP SUNK BY A WHALE\"", "R4 (thẻ chữ tự dựng)"),
    ("6-07", "Scientists have suggested several jobs", "3D", "Mặt cắt đầu cá nhà táng: túi dầu, phần \"junk\" và các vách mô", "ILLUSTRATION", "3D-3 (hoặc sơ đồ 2D hai trạng thái)"),
    ("6-08", "In 1997, a pilot flying", "G", "Nhìn từ trên cao: hai con đực lao vào nhau và va trán", "ILLUSTRATION", "G9"),
    ("6-09", "And a 2016 computer model", "3D", "Hai trạng thái của cùng mặt cắt, cùng lực va: có vách mô và không có; màu ứng suất trên sọ", "SCHEMATIC · MODELED SKULL STRESS, SAME LOAD · BASED ON A COMPUTER MODEL · ILLUSTRATION", "3D-3"),
    ("6-10", "Chase himself was sure", "2D", "Thẻ trích dẫn trên nền tối", "\"DECIDED, CALCULATING MISCHIEF\" · CHASE'S OPINION", "Thẻ chữ"),
    ("7-01", "[PENDING OG08 SOURCES] Next time:", "G", "**GIỮ LẠI, không dựng** cho tới khi có nguồn OG08. Dự kiến: cá nhà táng lặn xuống bóng tối", "ILLUSTRATION", "G10 (chờ)"),
    ("7-02", "The giant squid.", "G", "**GIỮ LẠI, không dựng** cho tới khi có nguồn OG08. Dự kiến: xúc tu mờ trong ánh sáng yếu", "ILLUSTRATION", "G11 (chờ)"),
]

text = open(NARRATION, encoding="utf-8").read()
paragraphs = [p for p in re.split(r"\n\s*\n", text) if p.strip() and not p.startswith("#")]
spoken = " ".join(paragraphs)
spoken = re.sub(r"\s+", " ", spoken).strip()

# Split the narration at each scene's opening words, in order.
positions = []
cursor = 0
for scene in SCENES:
    at = spoken.find(scene[1], cursor)
    assert at >= 0, f"{scene[0]}: opening words not found after position {cursor}: {scene[1]!r}"
    positions.append(at)
    cursor = at + 1
assert positions[0] == 0, "first scene must start at the first word"
chunks = [spoken[a:b].strip() for a, b in zip(positions, positions[1:] + [len(spoken)])]
assert " ".join(chunks) == spoken, "chunks must rebuild the narration exactly"

def words(chunk):
    return len(re.sub(r"\[[^\]]*\]", "", chunk).split())

rows, start = [], 0.0
for scene, chunk in zip(SCENES, chunks):
    seconds = words(chunk) * 60 / WPM + PAD
    rows.append((scene, chunk, start, seconds))
    start += seconds
total_words = sum(words(c) for c in chunks)

def stamp(seconds):
    return f"{int(seconds // 60)}:{int(seconds % 60):02d}"

def share(kind):
    return sum(r[3] for r in rows if r[0][2] == kind) / start * 100

SHARED = {"Thẻ chữ", "bars", "lengths"}

def ids(asset):
    found = []
    for part in re.sub(r"\([^)]*\)", "", asset).replace(" + ", ", ").split(","):
        token = part.strip()
        if token.startswith("lengths ") and len(token.split()) > 1:
            token = token.split()[0] + " " + token.split()[1]
        if token and token not in SHARED:
            found.append(token)
    return found

def runs():
    counts, previous = {}, set()
    for row in rows:
        current = set(ids(row[0][5]))
        for asset in current - previous:
            counts[asset] = counts.get(asset, 0) + 1
        previous = current
    return counts

CHAPTERS = {"0": "Hook", "1": "The Case for Chase", "2": "The Problem With Distance", "3": "The Longest in One Catch Dataset",
            "4": "The Jaw in London", "5": "So, Could It Be 85 Feet?", "6": "How Do You Sink a Ship?", "7": "Next Time"}

lines = []
for chapter, title in CHAPTERS.items():
    lines += ["", f"### {chapter}. {title}", "",
              "| Cảnh | Bắt đầu | Dài | Loại | Lời bắt đầu bằng | Hình | Chữ trên màn hình | Tài sản |",
              "|---|---:|---:|---|---|---|---|---|"]
    for scene, chunk, at, seconds in rows:
        if scene[0].split("-")[0] != chapter:
            continue
        opening = " ".join(re.sub(r"\[[^\]]*\]\s*", "", chunk).split()[:6])
        lines.append(f"| {scene[0]} | {stamp(at)} | {seconds:.1f} s | {scene[2]} | {opening}… | {scene[3]} | {scene[4] or '—'} | {scene[5]} |")

over = sorted(asset for asset, count in runs().items() if count > 2)
summary = {
    "scenes": len(rows), "words": total_words, "length": stamp(start),
    "2D": round(share("2D")), "3D": round(share("3D")), "R": round(share("R")), "G": round(share("G")), "over_two_uses": over,
}
open(OUT + ".table.md", "w", encoding="utf-8", newline="\n").write("\n".join(lines).lstrip() + "\n")
print(summary)
