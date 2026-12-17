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