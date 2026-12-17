# Clone a voice and narrate the script on GitHub Actions (no GPU needed)

`.github/workflows/voice.yml` runs `scripts/tts_clone.py` with **XTTS-v2** on a
CPU runner and uploads the finished `narration.wav`.

## Use

1. Keep the reference clip **out of the public repo**. It is stored encrypted:
   - 10–30 s of clean speech, one speaker, little background noise (5 s can work but a longer clip clones better).
   - Encrypt it and store the key as a repo secret (raw `*.wav`/`*.mp3` here are git-ignored):

     ```
     openssl enc -aes-256-cbc -pbkdf2 -salt -in /path/to/sample.wav -out voice/ref.wav.enc -pass pass:<passphrase>
     gh secret set VOICE_REF_KEY --body "<passphrase>"
     ```

   - The workflow decrypts `voice/ref.wav.enc` with `VOICE_REF_KEY` into `/tmp/ref.wav`;
     only the encrypted blob is ever committed. To use a plain committed clip instead,
     remove `voice/ref.wav.enc` and pass `-f ref=<path>`.
   - Only clone a voice you have the right to use.
2. Run it: **Actions → Clone voice → Run workflow** (or `gh workflow run voice.yml`).
3. Download the artifact `narration`, or:

   ```
   gh run download --name narration -D out/voice
   ```

4. Feed it back into the normal pipeline. Generated voices come out **slow with long
   pauses**, so check and tighten before building (the skill's rule): align, check, and
   if the median pause is well over 0.36 s run `tighten_pauses.py` (removes silence only),
   then align again on the tightened file.

   ```
   cp out/voice/narration.wav projects/<project>/audio/narration.wav
   .venv/bin/python scripts/align.py       projects/<project>/audio/narration.wav projects/<project>/script.txt projects/<project>/words.json
   .venv/bin/python scripts/voice_check.py projects/<project>/audio/narration.wav projects/<project>/words.json
   .venv/bin/python scripts/tighten_pauses.py projects/<project>/audio/narration.wav \
       projects/<project>/words.json out/voice/narration_tight.wav      # if pauses are long
   cp out/voice/narration_tight.wav projects/<project>/audio/narration.wav
   .venv/bin/python scripts/align.py       projects/<project>/audio/narration.wav projects/<project>/script.txt projects/<project>/words.json
   npx tsx scripts/build-video.ts projects/<project>
   .venv/bin/python scripts/mix_audio.py   projects/<project>/audio/narration.wav \
       projects/<project>/words.json public/audio/<project>.wav --sounds projects/<project>/sounds.json --sfx-dir sfx
   # commit "render.json" = final.json + "scale": 1, then cloud-render
   ```

   `render.json` (committed) is exactly `final.json` plus `"scale": 1`; `final.json`
   itself is git-ignored.

   To skip the manual tighten on the next run, ask the cloner for the pace directly:
   `gh workflow run voice.yml -f project=<project> -f max_chars=0 -f speed=1.23` — it
   generates, then applies the same pitch-preserving `atempo` (~190 wpm from ~129).

## Known-good runner versions (why the workflow pins them)

coqui-tts's metadata is loose, and the newest of each package does not fit together
on the CPU runner. The workflow installs this set, verified working 2026-12-17
(run `50056581620`, 19.6 s sample at 24 kHz):

| Package | Pin | Why |
|---|---|---|
| `torch` / `torchaudio` | **2.8.0** | From 2.9, torchaudio loads audio via `torchcodec`, which needs FFmpeg 7; the runner has FFmpeg 6, so torchcodec's `.so` fails to load. 2.8 loads audio natively. |
| `transformers` | **4.57.6** | coqui-tts requires `>=4.57`; pinning the 4.57 line stops the newest transformers from outrunning torch 2.8 (`ImportError: TransformGetItemToIndex`). |
| `six`, `inflect` | latest | coqui-tts does not declare them but imports them (`ModuleNotFoundError: six`). |
| system | `ffmpeg`, `libsndfile1`, `espeak-ng` | audio IO and phonemisation. |

Output is 24 kHz mono PCM; the normal pipeline resamples, so no change is needed there.

## Licence

XTTS-v2 weights use the **Coqui Public Model License (non-commercial)**. For
monetised videos, OpenVoice v2 (MIT) is the drop-in alternative — the script has
an `--engine` switch for it.