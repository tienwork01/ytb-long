---
name: colab-voice
description: Make narration (TTS) and word timings on the user's free Google Colab T4 through the user's own Chrome, then bring the files back to the studio. Use whenever a voice model needs an NVIDIA GPU (Qwen3-TTS, Ming, WhisperX), when testing new voices, or when the user says "chạy trên Colab".
---

# Colab voice

Worked end to end on 29/12/2026: 13 samples from Kokoro, Phonon, Qwen3-TTS and Ming in `research/scripts/giong_doc/thu_giong_colab.ipynb` (built by `build_notebook.py`), then automatic scoring with `cham_tu_dong.py`. Results are in `research/reports/16_giong_doc.md`.

## 1. Rules

- The user allowed sending **narration text only** to Colab (`HANDOFF.md` section 2). Do not upload footage, full scripts with sources, names or emails.
- Use the user's Colab account in the user's Chrome (Playwright tools `mcp__playwright-chrome__*`). The tab is already signed in (`authuser=3`). Never sign in, never buy Colab units.
- Colab bans deepfakes. Design a voice or use a built-in one; never clone a real person.
- Only models whose weights allow commercial use: Kokoro, Phonon, Qwen3-TTS, Ming (see report 16). No Breeze, F5, XTTS, VibeVoice.

## 2. Free tier limits

- GPU is a T4 15 GB with compute capability 7.5, so no hardware bf16 and no FlashAttention. The machine has 2 CPU cores, about 12.7 GB RAM and about 112 GB disk.
- GPU time is not guaranteed and the quota is not published. A session lasts at most 12 hours, and an idle session is cut. Everything on the machine is lost when it disconnects.
- **Save each scene as soon as it is made.** Make the voice days before publishing, not on the day.

## 3. Open the notebook

1. Check the tab with `browser_tabs list`.
2. The file chooser is blocked (`Not allowed`). Instead, run `serve_once.py` (next to this file) to serve the folder on localhost with CORS, and push the file into Colab's hidden file input. The JavaScript is in the script's docstring:
   - Start a small `http.server` on `127.0.0.1:8765` that sends `Access-Control-Allow-Origin: *` and `Access-Control-Allow-Private-Network: true`.
   - Click **Upload notebook**, then run `browser_evaluate`: `fetch` the file, wrap it in a `File`, set `input[type=file].files` through a `DataTransfer`, and dispatch `change`.
   - **Stop the server** right after the upload.
3. The notebook's metadata asks for a T4. Start with `Control+F9` (Run all).
4. The upload lands in the user's Drive. If the notebook was rebuilt locally, re-upload it.

## 4. Watch the run

- Cell state:
  - `document.querySelectorAll('.cell.code')`, checking the classes `running` and `pending`, and `.output` `innerText`.
  - Model scripts run as subprocesses, so their output only appears when they finish.
- Progress: open the **Terminal** button at the bottom.
  - Type with `browser_type` on `textarea.xterm-helper-textarea`, `slowly: true`, `submit: true`.
  - Read the screen by walking shadow roots to `.xterm-rows` and joining the children's `textContent`.
  - Check `ls /root/thu_giong/raw | wc -l`, `nvidia-smi` and `timing.jsonl`.
- `browser_wait_for text` also matches the command you just typed. To wait for a done marker, check for an exact line in `.xterm-rows`.
- `Control+b` then `c` opens a second tmux window while a long job runs.

## 5. Environments: one uv venv per model

| Model | Pins that were needed |
|---|---|
| Kokoro 0.9.4 | `torch==2.6.0` (torch 2.16 removed `torch.jit.script`) and the `en_core_web_sm-3.8.0` wheel (uv venvs have no pip, so misaki cannot fetch it) |
| Phonon | `ptts==0.10.2`, CPU only |
| Qwen3-TTS | `qwen-tts==0.1.1` (pins transformers 4.57.3). Use float32 on a T4; bf16 only on compute 8.0+ |
| Ming 0.5B | Repo requirements (torch 2.6, transformers 4.46.3). Replace `torch.bfloat16` with `torch.float32` in the repo copy on a T4. `text_normalization=False` |
| Scoring | `torch==2.6.0`, `openai-whisper` (`large-v3-turbo`), `librosa`, `jiwer`, and SpeechMOS `utmos22_strong` from `torch.hub` |

Speeds measured on 29/12/2026, as RTF (seconds to make ÷ seconds of audio):
- Phonon: about 0.4 on the 2 CPU cores.
- Qwen float32: about 2.5. The GPU sat at only about 3%.
- Ming: about 2.1.

## 6. Bring files back

- `google.colab.files.download` works **once per session**. After that Chrome silently blocks further automatic downloads. So pack everything into **one zip** and download it once; it lands in `C:\Users\issac\Downloads`.
- For a small extra file, such as an answer key, use the terminal:
  1. Print `B64START`, then `base64 -w0 FILE`, then `B64END`, then `md5sum FILE`.
  2. Read the lines between the markers with `browser_evaluate`, using the `filename` option to save under `.playwright-mcp/`.
  3. Decode locally and check the MD5 matches.
  4. Delete the temporary file.
- Keep a blind test blind: score `mau_xx` files, and do not open the answer key until the user asks.

## 7. Production path for an episode (not yet tested)

1. **Voice:** design the voice once with Qwen3-TTS VoiceDesign. Keep a reference clip of about 10 seconds and its text.
   - Then make every scene with Qwen3-TTS **Base** voice cloning from that clip, so the voice stays the same across scenes and episodes.
   - Check by ear whether the emotion survives.
2. **Speed:** send 8–16 sentences per batch, and try float16. Check every file for NaN or silence, as `common.py` in the notebook does.
3. **Word timings:** force-align the **narration text** with WhisperX. Align the known text; do not use ASR. This keeps the words equal to the script.
4. **Output for the studio** (`studio/CONTRACT.md`):
   - `build/<id>/voice/<scene>.wav`, mono 24 kHz, after `loudnorm=I=-16:TP=-4.5:LRA=11:linear=true`.
   - `<scene>.words.json` as `[{"text","start","end"}]`, in seconds inside the WAV.
5. **Check:**
   - Run Whisper WER against the script: any skipped or repeated word sends the scene back.
   - Listen once to every scene before the studio uses it.

Mark anything not yet run as "chưa kiểm chứng" in reports.
