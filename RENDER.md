# Rendering on GitHub (free, nothing runs on this machine)

`out/` is produced by `.github/workflows/render.yml`. It renders the `Final`
composition from `projects/<project>/render.json`, split across up to 20
GitHub machines in parallel, then joins the pieces and adds the audio.

## One-time setup

Install the GitHub CLI and sign in:

```
# Linux (Fedora/RHEL):  sudo dnf install gh
# Linux (Debian/Ubuntu): sudo apt install gh
gh auth login
```

Create the repository and push (a **public** repo gets unlimited free minutes;
use `--private` if you would rather hide the story, but then each parallel
worker counts against the 2,000 min/month free tier):

```
git remote add origin git@github.com:<your-user>/blocky-studio.git
git push -u origin main
```

## Render

Either from the **Actions** tab → *Render video* → **Run workflow**, or:

```
gh workflow run render.yml -f project=rain-knows -f chunks=20
gh run watch
```

Download the finished file:

```
gh run download --name rain-knows-video -D out/cloud
```

## Things worth knowing

- The scenes are three.js/WebGL. The runners have **no GPU**, so WebGL is drawn
  on the CPU (`--gl=swangle`) and is slower per frame than this machine. That is
  why the frame range is split across many workers; raise `chunks` if the wall
  time is too long, lower it to spend fewer free minutes.
- Each worker runs `npm ci` (about 1-2 min) before it renders, so short videos
  are still faster locally. This workflow pays off for long ones.
- The audio is a single pre-mixed file; workers render **video only** and the
  whole soundtrack is added once at the stitch step, so the joins stay in sync.
- `render.json` must be committed for a render. `final.json` stays ignored.
