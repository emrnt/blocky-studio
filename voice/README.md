# Clone a voice and narrate the script on GitHub Actions (no GPU needed)

`.github/workflows/voice.yml` runs `scripts/tts_clone.py` with **XTTS-v2** on a
CPU runner and uploads the finished `narration.wav`.

## Use

1. Put your reference clip here as `voice/ref.wav` (or any path you pass as `ref`).
   - 10–30 s of clean speech, one speaker, little background noise.
   - **Do not commit a clip of your own real voice to this public repo** unless you
     are fine with it being public. Better: make this repo private, or store the
     clip in a private repo and copy it in. The reference is the raw material for
     cloning, so treat it as sensitive.
   - Only clone a voice you have the right to use.
2. Run it: **Actions → Clone voice → Run workflow** (or `gh workflow run voice.yml`).
3. Download the artifact `narration`, or:

   ```
   gh run download --name narration -D out/voice
   ```

4. Feed it back into the normal pipeline:

   ```
   cp out/voice/narration.wav projects/<project>/audio/narration.wav
   .venv/bin/python scripts/align.py projects/<project>/audio/narration.wav projects/<project>/words.json
   npx tsx scripts/build-video.ts projects/<project>
   .venv/bin/python scripts/mix_audio.py projects/<project>/audio/narration.wav \
       projects/<project>/words.json public/audio/<project>.wav --sounds projects/<project>/sounds.json
   ```

## Licence

XTTS-v2 weights use the **Coqui Public Model License (non-commercial)**. For
monetised videos, OpenVoice v2 (MIT) is the drop-in alternative — the script has
an `--engine` switch for it.