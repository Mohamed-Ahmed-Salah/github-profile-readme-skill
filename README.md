<p align="center">
  <img src="docs/banner.svg" alt="Pixel-art banner: a samurai under a moon cuts the air with a crescent slash." width="100%">
</p>

# github-profile-readme

A [Claude Code](https://claude.com/claude-code) skill that builds and maintains a pixel-art GitHub profile README. Python scripts draw all the art as animated SVG files: a samurai banner, link chips, a downloads counter, app icons and an on-call dashboard.

The live result is on my profile: [github.com/Mohamed-Ahmed-Salah](https://github.com/Mohamed-Ahmed-Salah).

<p align="center">
  <img src="docs/ops.svg" alt="On-call loop: a crash spike shows in monitoring and logs. Claude Code finds the cause and patches it. The fix goes through build, test and ship, and the crash-free rate recovers." width="100%">
</p>

## What the skill does

- Clones the profile repo and edits the generator scripts, not the SVG files.
- Saves a fallback copy to `~/Downloads` before a large change.
- Renders single frames and a full GitHub-style preview in Chrome, so you can check each change visually.
- Keeps a list of design decisions, so a later session does not undo them.
- Explains the GitHub limits: no hover, no JavaScript, one link for each image, and the light theme.
- Commits and pushes only when you say so.

## Install

```bash
git clone https://github.com/Mohamed-Ahmed-Salah/github-profile-readme-skill ~/.claude/skills/github-profile-readme
```

Claude Code finds the skill on the next start. Start it with `/github-profile-readme`, or ask Claude to change your GitHub profile.

I wrote the skill for my own profile: names, app links and account details are in `SKILL.md`. To use it for your own profile, change those facts first.

## Files

| File | Function |
|---|---|
| `SKILL.md` | The instructions for Claude: procedure, current page, design decisions, GitHub limits and push steps. |
| `scripts/gen.py <out-dir>` | Writes the banner, the divider, the link chips, the downloads counter and the app icons. |
| `scripts/ops.py <out-dir>` | Writes the on-call dashboard loop. |
| `scripts/preview.sh <profile-dir> [--png]` | Shows the README as GitHub shows it, in Chrome. |
| `scripts/frame.sh <svg> <seconds> <out.png> <w> <h>` | Saves one frame of an animation as PNG. |
| `scripts/apps/` | The app icons that the scripts put into the SVG files. |

## Make the art by hand

```bash
python3 scripts/gen.py path/to/profile/assets
python3 scripts/ops.py path/to/profile/assets
scripts/preview.sh path/to/profile
```

The scripts need Python 3 only. `preview.sh` and `frame.sh` need Google Chrome on macOS and the GitHub CLI (`gh`).

## How the art works

- Every sprite and letter is a grid of squares. The 5x7 pixel font is in `gen.py`.
- CSS animations inside each SVG move the art. GitHub keeps these animations, but it removes hover effects and JavaScript.
- `steps()` timing gives the blocky movement of pixel art.
- Images inside an SVG are base64 data URIs, because an SVG in an `<img>` cannot load other files.
