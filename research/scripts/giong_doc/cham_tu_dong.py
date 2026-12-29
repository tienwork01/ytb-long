"""Automatic proxy scores for the blind voice samples (run on Colab T4).

Usage: python cham_tu_dong.py /content/nghe_mu /root/thu_giong/sample_en.txt
Prints one JSON line per sample and writes auto_score.json next to the samples.
These are proxies only: they cannot judge emotion or "sounds like AI".
"""
import glob, json, os, re, sys
import jiwer, librosa, numpy as np, torch, whisper

folder, ref_path = sys.argv[1], sys.argv[2]
NUM = {"1984": "nineteen eighty four", "720": "seven twenty", "1": "one"}


def norm(text):
    text = text.lower().replace("-", " ")
    text = re.sub(r"\b(1st|first)\b", "one", text)
    words = re.sub(r"[^a-z0-9' ]", " ", text).split()
    return " ".join(NUM.get(w, w) for w in words)


ref = norm(open(ref_path, encoding="utf-8").read())
asr = whisper.load_model("large-v3-turbo", device="cuda")
mos = torch.hub.load("tarepan/SpeechMOS:v1.2.0", "utmos22_strong", trust_repo=True).cuda().eval()
rows = []
for path in sorted(glob.glob(os.path.join(folder, "*.wav"))):
    y, sr = librosa.load(path, sr=16000)
    result = asr.transcribe(path, language="en", word_timestamps=True, temperature=0)
    words = [w for s in result["segments"] for w in s["words"]]
    hyp = norm(result["text"])
    measures = jiwer.process_words(ref, hyp)
    with torch.no_grad():
        utmos = float(mos(torch.from_numpy(y).unsqueeze(0).cuda(), 16000).item())
    f0, voiced, _ = librosa.pyin(y, fmin=60, fmax=320, sr=16000)
    f0 = f0[~np.isnan(f0)]
    semitones = 12 * np.log2(f0 / np.median(f0))
    gaps = [b["start"] - a["end"] for a, b in zip(words, words[1:])]
    seconds = len(y) / 16000
    rows.append({
        "file": os.path.basename(path),
        "wer": round(measures.wer, 3),
        "sai_thieu_them": [measures.substitutions, measures.deletions, measures.insertions],
        "utmos": round(utmos, 2),
        "cao_do_lech_chuan_semitone": round(float(semitones.std()), 2),
        "tu_moi_phut": round(len(hyp.split()) / seconds * 60),
        "cho_ngung_tren_0_3s": sum(g > 0.3 for g in gaps),
        "giay": round(seconds, 1),
    })
    print(json.dumps(rows[-1], default=lambda o: o.item()), flush=True)
json.dump(rows, open(os.path.join(folder, "auto_score.json"), "w"), indent=1, default=lambda o: o.item())
print("SCORE_DONE")
