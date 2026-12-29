"""Build thu_giong_colab.ipynb: a blind listening test of open TTS models on Colab.

Run: python build_notebook.py  (writes the notebook next to this file)
"""

import json
from pathlib import Path

HERE = Path(__file__).parent


def md(text):
    return {"cell_type": "markdown", "metadata": {}, "source": text.strip("\n")}


def code(text):
    return {
        "cell_type": "code",
        "metadata": {},
        "execution_count": None,
        "outputs": [],
        "source": text.strip("\n"),
    }


SAMPLE_EN = """\
On the morning of December 1, 1984, a Boeing 720 airliner took off from Edwards Air Force Base with no pilot on board. A NASA pilot flew it from a cockpit on the ground. The plan, a joint test by NASA and the FAA, was simple, and brutal: crash it on purpose.

Its tanks held a new kind of fuel, called anti-misting kerosene. In a normal crash, jet fuel sprays into a fine mist and ignites in a fireball. The new fuel was supposed to stay in clumps, and give passengers time to get out.

Seconds before impact, the airliner drifted off its line. A wing struck steel cutters planted in the desert floor, and an engine was torn open.

What happened next took less than a second. And the engineers watching would spend years working out why."""

SAMPLE_VI = """\
Sáng ngày 1 tháng 12 năm 1984, một chiếc máy bay chở khách Boeing 720 cất cánh từ Căn cứ Không quân Edwards mà không có phi công nào trên khoang. Một phi công NASA điều khiển nó từ một buồng lái đặt dưới mặt đất. Kế hoạch, một cuộc thử chung của NASA và Cục Hàng không Liên bang Mỹ (FAA), vừa đơn giản vừa tàn nhẫn: cố tình cho nó rơi.

Bình nhiên liệu của nó chứa một loại nhiên liệu mới, gọi là dầu hỏa chống phun sương. Trong một vụ rơi bình thường, nhiên liệu phản lực phun thành màn sương mịn và bùng thành quả cầu lửa. Nhiên liệu mới được kỳ vọng sẽ đóng thành cục, cho hành khách thời gian thoát ra.

Vài giây trước khi chạm đất, chiếc máy bay lệch khỏi đường bay. Một bên cánh đâm vào hàng dao thép cắm trên nền sa mạc, và một động cơ bị xé toạc.

Những gì xảy ra tiếp theo chỉ kéo dài chưa đầy một giây. Và các kỹ sư chứng kiến đã mất nhiều năm để tìm ra lý do."""


CELLS = [
    md("""
# Thử giọng đọc mã nguồn mở trên Colab, nghe mù

Notebook này cho 4 mô hình giọng đọc cùng một đoạn văn mẫu tiếng Anh, đo tốc độ, chỉnh cùng mức âm lượng, rồi đổi tên file ngẫu nhiên để anh/chị nghe mà không biết file nào của mô hình nào.

| Mô hình | Giấy phép | Ghi chú |
|---|---|---|
| Kokoro-82M | Apache 2.0 | Giọng đang dùng, để so |
| Phonon 31M | Apache 2.0 | Chạy CPU, có thể chạy trên máy nhà |
| Qwen3-TTS 1.7B | Apache 2.0 | Mô tả giọng bằng lời; cần GPU |
| Ming-3.0-tts 0.5B | MIT | Mô tả giọng bằng lời; cần GPU |

**Cách chạy**
1. Menu **Runtime → Change runtime type → T4 GPU**, bấm Save.
2. Menu **Runtime → Run all**. Mất khoảng 20–40 phút, chủ yếu là tải thư viện và mô hình. Đừng đóng tab.
3. Ô gần cuối tự tải file `nghe_mu.zip` về máy (trình duyệt có thể hỏi cho phép tải nhiều file). Nghe, chấm điểm vào `cham_diem.csv` trong file zip.
4. **Chỉ sau khi chấm xong** mới làm theo ô cuối để xem file nào của mô hình nào và tốc độ của từng mô hình. Trước đó đừng mở thư mục `/root/thu_giong`.

Một mô hình lỗi thì các mô hình khác vẫn chạy tiếp; bảng kết quả sẽ ghi lỗi.

**Lưu ý:** đoạn văn mẫu chỉ để thử giọng, chưa kiểm sự thật, không phải kịch bản. Không dùng notebook để nhái giọng người thật (Colab cấm deepfake).
"""),
    md("## 1. Đoạn văn mẫu\n\nBản tiếng Việt chỉ để đọc hiểu. Video của kênh là tiếng Anh Mỹ nên các mô hình chỉ đọc bản tiếng Anh."),
    code(
        "SAMPLE_EN = " + json.dumps(SAMPLE_EN, ensure_ascii=False) + "\n\n"
        "SAMPLE_VI = " + json.dumps(SAMPLE_VI, ensure_ascii=False) + "\n\n"
        "print(SAMPLE_EN)\nprint()\nprint(SAMPLE_VI)\nprint()\nprint(len(SAMPLE_EN.split()), 'words')"
    ),
    md("## 2. Chuẩn bị máy"),
    code(r'''
import json, os, subprocess, sys, time
from pathlib import Path

import shutil

# Thư mục làm việc nằm ngoài /content để file có tên mô hình không hiện sẵn trong khung Files.
ROOT = Path("/root/thu_giong")
RAW = ROOT / "raw"      # file gốc từng mô hình, tên có tên mô hình: đừng mở trước khi chấm
ENVS = ROOT / "envs"    # mỗi mô hình một môi trường Python riêng, giữ lại khi chạy lại
shutil.rmtree(RAW, ignore_errors=True)
for old in (ROOT / "timing.jsonl", ROOT / "dap_an.csv", Path("/content/dap_an.csv"), Path("/content/toc_do.jsonl")):
    old.unlink(missing_ok=True)  # đáp án của lượt trước
for folder in (RAW, ENVS):
    folder.mkdir(parents=True, exist_ok=True)
(ROOT / "sample_en.txt").write_text(SAMPLE_EN, encoding="utf-8")

GPU = shutil.which("nvidia-smi") and subprocess.run(
    ["nvidia-smi", "--query-gpu=name,memory.total,compute_cap", "--format=csv,noheader"],
    capture_output=True, text=True).stdout.strip()
print("GPU:", GPU or "KHÔNG CÓ GPU: Qwen và Ming sẽ rất chậm hoặc lỗi. Đổi runtime sang T4 rồi chạy lại.")
# T4 là compute 7.5: không có bf16 phần cứng.
NATIVE_BF16 = bool(GPU) and float(GPU.split(",")[-1]) >= 8.0
print("CPU cores:", os.cpu_count())

STATUS = {}  # model -> "ok" hoặc lỗi

subprocess.run([sys.executable, "-m", "pip", "install", "-q", "uv"], check=True)
# espeak-ng giúp Kokoro đọc từ lạ; ffmpeg thường có sẵn trên Colab. Lỗi apt không dừng notebook.
if subprocess.run(["apt-get", "-qq", "update"], stdout=subprocess.DEVNULL).returncode != 0 or         subprocess.run(["apt-get", "-qq", "install", "-y", "espeak-ng", "ffmpeg"],
                       stdout=subprocess.DEVNULL).returncode != 0:
    print("Cảnh báo: apt-get lỗi; Kokoro có thể đọc sai từ lạ.")


def make_env(name, python, packages, extra_args=()):
    """Create an isolated venv so pinned versions of one model cannot break another."""
    env = ENVS / name
    if not (env / "bin" / "python").exists():
        subprocess.run(["uv", "venv", "-q", str(env), "--python", python], check=True)
    subprocess.run(["uv", "pip", "install", "-q", "--python", str(env / "bin" / "python"),
                    *extra_args, *packages], check=True)
    return env / "bin" / "python"


def attempt(name, prepare):
    """Install a model's environment; on failure record it and let the next model run."""
    try:
        return prepare()
    except Exception as error:  # noqa: BLE001 - one model must not stop the others
        STATUS[name] = f"LỖI khi cài: {error}"
        print(STATUS[name])
        return None


def run_model(name, python, script, cwd=None):
    """Run one model's script in its own process; record failure instead of stopping the notebook."""
    if python is None:
        return 1
    path = ROOT / f"run_{name}.py"
    path.write_text(script, encoding="utf-8")
    started = time.time()
    result = subprocess.run([str(python), str(path), str(ROOT)], cwd=cwd,
                            capture_output=True, text=True)
    if result.returncode != 0:
        print(result.stdout[-3000:])
        print(result.stderr[-4000:])
        STATUS[name] = "LỖI, xem log phía trên"
    else:
        STATUS[name] = "ok"
    print(f"{name}: {STATUS[name]} ({time.time() - started:.0f} s tính cả nạp mô hình)")
    return result.returncode
'''),
    md("""
Mỗi mô hình ghi file vào `raw/` và một dòng đo tốc độ. Bảng tốc độ chỉ hiện sau khi chấm, vì độ dài file có thể làm lộ giọng nào là giọng nào.
**RTF** = thời gian tạo ÷ độ dài âm thanh. RTF 0,5 nghĩa là 1 phút lời đọc mất 30 giây để tạo.
"""),
    code(r'''
# Shared helper that each model script imports: save audio and timing.
(ROOT / "common.py").write_text(r"""
import json, sys, time
from pathlib import Path
import numpy as np
import soundfile as sf

ROOT = Path(sys.argv[1])
TEXT = (ROOT / "sample_en.txt").read_text(encoding="utf-8")


def save(model, voice, audio, sample_rate, seconds, device):
    audio = np.asarray(audio, dtype=np.float32).reshape(-1)
    if audio.size == 0 or not np.isfinite(audio).all() or np.abs(audio).max() < 1e-4:
        raise RuntimeError(f"{model}/{voice}: audio is empty or contains NaN")
    name = f"{model}__{voice}.wav"
    sf.write(ROOT / "raw" / name, audio, sample_rate, subtype="FLOAT")
    duration = len(audio) / sample_rate
    row = {"model": model, "voice": voice, "file": name, "device": device,
           "audio_s": round(duration, 1), "gen_s": round(seconds, 1),
           "rtf": round(seconds / duration, 3)}
    with open(ROOT / "timing.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(row) + "\n")
    print("đã tạo 1 mẫu", flush=True)
""", encoding="utf-8")
print("ok")
'''),
    md("## 3. Kokoro (giọng đang dùng)\n\nChạy trên CPU cho giống máy nhà."),
    code(r'''
KOKORO_VOICES = ["am_michael", "am_fenrir", "am_puck"]
# misaki cần mô hình spaCy; venv của uv không có pip nên misaki không tự tải được.
# torch 2.16 (mới nhất 12/2026) bỏ torch.jit.script mà thư viện của Kokoro còn dùng, nên ghim 2.6.
SPACY_EN = ("https://github.com/explosion/spacy-models/releases/download/"
            "en_core_web_sm-3.8.0/en_core_web_sm-3.8.0-py3-none-any.whl")

py = attempt("kokoro", lambda: make_env("kokoro", "3.11", ["kokoro==0.9.4", "torch==2.6.0", "soundfile", "numpy", SPACY_EN]))
run_model("kokoro", py, r"""
import sys, time
sys.path.insert(0, sys.argv[1])
import numpy as np
from common import TEXT, save
from kokoro import KPipeline

pipeline = KPipeline(lang_code="a", repo_id="hexgrad/Kokoro-82M", device="cpu")
for voice in %r:
    list(pipeline("Warm up.", voice=voice))  # nạp file giọng, không tính giờ
    started = time.perf_counter()
    chunks = [r.audio.numpy() for r in pipeline(TEXT, voice=voice)]
    save("kokoro", voice, np.concatenate(chunks), 24000, time.perf_counter() - started, "cpu")
""" % (KOKORO_VOICES,))
'''),
    md("## 4. Phonon 31M\n\nChạy trên CPU. Đây là ứng viên có thể chạy trên máy nhà. Colab chỉ có 2 nhân CPU, máy nhà có 6 nhân, nên tốc độ ở nhà có lẽ nhanh hơn số đo ở đây."),
    code(r'''
PHONON_VOICES = ["Easton", "Trevor", "Russell", "Sterling"]  # giọng nam Mỹ; còn Micah, Preston, Miles

py = attempt("phonon", lambda: make_env("phonon", "3.11", ["ptts==0.10.2", "soundfile", "numpy"]))
run_model("phonon", py, r"""
import sys, time
sys.path.insert(0, sys.argv[1])
import numpy as np
import ptts
from common import TEXT, save


def speak(text, voice):
    with tts.stream(text, voice=voice) as audio:
        chunks = [np.asarray(pcm, dtype=np.float32).reshape(-1) for pcm in audio]
        rate = audio.sample_rate
    if not chunks:
        raise RuntimeError(f"phonon/{voice}: no audio")
    return np.concatenate(chunks), rate


tts = ptts.TTS("hf://gradium/phonon-31m-en", lang="en", quant="q8")
for voice in %r:
    speak("Warm up.", voice)
    started = time.perf_counter()
    audio, rate = speak(TEXT, voice)
    save("phonon", voice, audio, rate, time.perf_counter() - started, "cpu")
""" % (PHONON_VOICES,))
'''),
    md("""
## 5. Qwen3-TTS 1.7B

Hai cách: **VoiceDesign** (tả giọng bằng lời) và **CustomVoice** (giọng có sẵn Aiden, Ryan kèm lời dặn cách đọc).
T4 không có bf16 phần cứng, nên notebook dùng float32 trên T4 (chậm hơn nhưng ít lỗi hơn).
"""),
    code(r'''
QWEN_DESIGN = {
    "design_baritone": "A mature American male documentary narrator in his fifties. Deep, warm baritone. "
                       "Calm, measured pace with natural pauses, quiet gravitas that builds tension toward the end. "
                       "Clear diction, no theatrical exaggeration.",
    "design_tense": "An American male history documentary narrator. Low, slightly gravelly voice. "
                    "Starts matter-of-fact, then grows tense and urgent during the crash, and ends softly.",
}
QWEN_CUSTOM = {
    "Aiden": "Narrate like a serious, calm history documentary. Build tension slowly.",
    "Ryan": "Narrate like a serious, calm history documentary. Build tension slowly.",
}

py = attempt("qwen", lambda: make_env("qwen", "3.12", ["qwen-tts==0.1.1", "soundfile", "numpy"]))
run_model("qwen", py, r"""
import gc, sys, time
sys.path.insert(0, sys.argv[1])
import torch
from common import TEXT, save
from qwen_tts import Qwen3TTSModel

native_bf16 = torch.cuda.is_available() and torch.cuda.get_device_capability()[0] >= 8
dtype = torch.bfloat16 if native_bf16 else torch.float32
device = "cuda:0" if torch.cuda.is_available() else "cpu"
torch.manual_seed(1234)


def timed(call):
    started = time.perf_counter()
    wavs, rate = call()
    if torch.cuda.is_available():
        torch.cuda.synchronize()
    return wavs[0], rate, time.perf_counter() - started


model = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map=device, dtype=dtype)
model.generate_voice_design(text="Warm up.", language="English", instruct="A calm male voice.")
for voice, instruct in %r.items():
    audio, rate, seconds = timed(lambda: model.generate_voice_design(
        text=TEXT, language="English", instruct=instruct, max_new_tokens=4096))
    save("qwen", voice, audio, rate, seconds, device)
del model; gc.collect(); torch.cuda.empty_cache()

model = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice", device_map=device, dtype=dtype)
model.generate_custom_voice(text="Warm up.", language="English", speaker="Aiden")
for speaker, instruct in %r.items():
    audio, rate, seconds = timed(lambda: model.generate_custom_voice(
        text=TEXT, language="English", speaker=speaker, instruct=instruct, max_new_tokens=4096))
    save("qwen", "custom_" + speaker, audio, rate, seconds, device)
""" % (QWEN_DESIGN, QWEN_CUSTOM))
'''),
    md("""
## 6. Ming-3.0-tts 0.5B

Mã của Ming ép kiểu bf16. Trên T4 (không có bf16 phần cứng), notebook đổi sang float32 trong bản sao mã trên Colab trước khi chạy.
"""),
    code(r'''
MING_FREEFORM = {
    "freeform_narrator": "Speak as a calm, authoritative American male documentary narrator with a deep voice. "
                         "Measured pace, natural pauses, and tension that builds toward the end.",
}
MING_DESIGN = {
    "design_baritone": "Mature American male documentary narrator, deep warm baritone, clear diction, "
                       "slow and steady pace, serious and thoughtful tone.",
}
MING_REPO = ROOT / "Ming-3.0-tts"


def prepare_ming():
    if not MING_REPO.exists():
        subprocess.run(["git", "clone", "-q", "--depth", "1",
                        "https://github.com/inclusionAI/Ming-3.0-tts.git", str(MING_REPO)], check=True)
    commit = subprocess.run(["git", "-C", str(MING_REPO), "rev-parse", "--short", "HEAD"],
                            capture_output=True, text=True).stdout.strip()
    print("Ming commit", commit)
    if not NATIVE_BF16:
        for file in MING_REPO.rglob("*.py"):
            text = file.read_text(encoding="utf-8")
            if "torch.bfloat16" in text:
                file.write_text(text.replace("torch.bfloat16", "torch.float32"), encoding="utf-8")
    return make_env("ming", "3.11", ["-r", str(MING_REPO / "requirements.txt")])


py = attempt("ming", prepare_ming)
run_model("ming", py, r"""
import sys, time
sys.path.insert(0, sys.argv[1])
sys.path.insert(0, %r)
import torch
from common import TEXT, save
from ming_tts import MingTTS

device = "cuda:0" if torch.cuda.is_available() else "cpu"
model = MingTTS("inclusionAI/Ming-3.0-tts-0.5B", device=device, text_normalization=False)


def timed(**kwargs):
    started = time.perf_counter()
    wav = model.synthesize(text=TEXT, use_zero_spk_emb=True, **kwargs)
    audio = wav.float().cpu().numpy()
    return audio, time.perf_counter() - started


model.synthesize(task="FREEFORM", text="Warm up.", instruction="A calm male voice.", use_zero_spk_emb=True)
for voice, instruction in %r.items():
    audio, seconds = timed(task="FREEFORM", instruction=instruction)
    save("ming", voice, audio, model.sample_rate, seconds, device)
for voice, style in %r.items():
    audio, seconds = timed(task="VOICE_DESIGN", controls={"style": style})
    save("ming", voice, audio, model.sample_rate, seconds, device)
""" % (str(MING_REPO), MING_FREEFORM, MING_DESIGN), cwd=MING_REPO)
'''),
    md("""
## 7. Đóng gói để nghe mù

Mọi file được chỉnh về cùng mức âm lượng (−16 LUFS, đỉnh dưới −1,5 dBTP), cùng 48 kHz mono, rồi đổi tên ngẫu nhiên thành `mau_01.wav`, `mau_02.wav`...
Ô này tự tải `nghe_mu.zip` về máy. Đáp án và bảng tốc độ chỉ hiện ở ô cuối.
"""),
    code(r'''
import csv, random
from google.colab import files

for name in ("kokoro", "phonon", "qwen", "ming"):
    print(f"{name:8} {STATUS.get(name, 'chưa chạy')}")

BLIND = Path("/content/nghe_mu")
shutil.rmtree(BLIND, ignore_errors=True)
BLIND.mkdir()
sources = sorted(RAW.glob("*.wav"))
if not sources:
    raise SystemExit("Không có mẫu nào. Xem lỗi ở các ô mô hình phía trên.")
random.shuffle(sources)
key = []
for index, source in enumerate(sources, 1):
    target = BLIND / f"mau_{index:02d}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(source),
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "1", str(target)], check=True)
    key.append((target.name, source.stem))

with open(BLIND / "cham_diem.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(["file", "tu_nhien_1_5", "cam_xuc_1_5", "nghe_ra_AI_co_khong",
                     "doc_sai_thieu_lap_chu", "ghi_chu"])
    for name, _ in key:
        writer.writerow([name, "", "", "", "", ""])
with open(ROOT / "dap_an.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows([("file", "model__voice"), *key])

archive = shutil.make_archive("/content/nghe_mu", "zip", BLIND)
print(len(key), "mẫu. Đang tải nghe_mu.zip về máy...")
files.download(archive)
'''),
    md("""
## 8. Đáp án và bảng tốc độ

**Chỉ làm sau khi đã chấm xong.** Khi chạy tới đây, ô này hiện một ô nhập chữ và chờ. Chấm xong thì gõ `xem` rồi Enter. Gõ gì khác (hoặc để trống) thì không in gì.

**RTF** = thời gian tạo ÷ độ dài âm thanh. RTF 0,5 nghĩa là 1 phút lời đọc mất 30 giây để tạo. Lời đọc 20 phút mất khoảng 20 × RTF phút trên đúng loại máy đã đo.
"""),
    code(r'''
if input("Đã chấm xong? Gõ 'xem' để hiện đáp án: ").strip().lower() != "xem":
    print("Chưa in đáp án. Chấm xong thì chạy lại ô này.")
else:
    print((ROOT / "dap_an.csv").read_text(encoding="utf-8"))
    rows = [json.loads(line) for line in (ROOT / "timing.jsonl").read_text().splitlines()]
    print(f"{'model':8} {'voice':20} {'device':7} {'audio_s':>8} {'gen_s':>7} {'rtf':>6}")
    for r in rows:
        print(f"{r['model']:8} {r['voice']:20} {r['device']:7} {r['audio_s']:8} {r['gen_s']:7} {r['rtf']:6}")
    shutil.copy(ROOT / "dap_an.csv", "/content/dap_an.csv")
    shutil.copy(ROOT / "timing.jsonl", "/content/toc_do.jsonl")
    files.download("/content/dap_an.csv")
    files.download("/content/toc_do.jsonl")
'''),
]


def main():
    notebook = {
        "cells": CELLS,
        "metadata": {
            "accelerator": "GPU",
            "colab": {"provenance": [], "gpuType": "T4"},
            "kernelspec": {"name": "python3", "display_name": "Python 3"},
            "language_info": {"name": "python"},
        },
        "nbformat": 4,
        "nbformat_minor": 0,
    }
    out = HERE / "thu_giong_colab.ipynb"
    out.write_text(json.dumps(notebook, ensure_ascii=False, indent=1), encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
