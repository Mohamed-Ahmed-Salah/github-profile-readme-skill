---
name: github-profile-readme
description: Change, restyle or extend the user's GitHub profile README (github.com/Mohamed-Ahmed-Salah, repo Mohamed-Ahmed-Salah/Mohamed-Ahmed-Salah). The profile is pixel art with a samurai. Python scripts make all its art as animated SVG files. Use this skill when the user asks to change the GitHub profile or its README. This includes the banner, the samurai, the slash, the shipped apps, the downloads counter, the on-call dashboard, the stack icons and the link chips. Also use it to add a new section in the same style, or to make a new profile README in this style.
---

# GitHub profile README (pixel art with a samurai)

The live profile is `https://github.com/Mohamed-Ahmed-Salah`.

The Python scripts in `scripts/` make all the art as animated SVG files. Do not edit an SVG file by hand. Change the script, then run the script again.

## Writing

Load the `asd-ste100` skill before you write English text for this task.

- Use Strict mode for instructions to agents and for changes to this file.
- Use STE-flavored mode for replies, status reports and commit messages.
- Do not apply STE to the text on the profile page. The voice of that text is part of the design.

## Files in this skill

| File | Function |
|---|---|
| `scripts/gen.py <out-dir>` | Writes `banner.svg`, `divider.svg`, `chip-*.svg`, `stats.svg` and `app-*.svg`. Contains the palette, the 5x7 pixel font (`FONT`), the samurai sprite, the sword swing and the app list (`APPS`). |
| `scripts/ops.py <out-dir>` | Writes `ops.svg`, the on-call loop. Uses the palette, the font and the helpers from `gen.py`. |
| `scripts/apps/` | Contains the app icons (256 px). The scripts put each icon into its SVG file as base64. The icons come from `public/apps/` in the portfolio repo. |
| `scripts/preview.sh <profile-dir> [--png]` | Shows the README as GitHub shows it (dark theme), in Chrome. With `--png`, writes a screenshot. |
| `scripts/frame.sh <svg> <seconds> <out.png> <w> <h>` | Stops an animation at a given time and saves that frame as PNG. Use it to examine one moment of an animation. |

## Procedure

1. Clone the repo into the session scratchpad:
   `gh repo clone Mohamed-Ahmed-Salah/Mohamed-Ahmed-Salah <scratchpad>/profile`
2. Before a large change, save a fallback copy. Copy the clone and `scripts/` to `~/Downloads/github-profile-readme-<label>/`. The user compares new versions with old versions.
3. Edit `scripts/gen.py` or `scripts/ops.py` in this skill folder. These scripts are the source of truth.
4. Run the scripts:
   `python3 scripts/gen.py <profile>/assets && python3 scripts/ops.py <profile>/assets`
5. Examine single frames with `frame.sh`.
6. Open the full page with `preview.sh <profile>`. Tell the user to reload the Chrome tab.
7. Make one small change at a time, then show it. The user examines each change visually.
8. Commit and push only when the user tells you to. Refer to "Push" below.

## Current page, from top to bottom

1. `banner.svg` (1280x320). It contains:
   - `// MOBILE ENGINEER · RIYADH`
   - `MOHAMED AHMED` with a red cursor that blinks
   - `FLUTTER · SWIFTUI · SPRING BOOT · REACT`
   - the tagline `SCREEN TO SERVER. ONE BLADE.`
   - a pixel moon, falling petals and the samurai on the ground.
2. Link chips, 30 px tall: `VIEW PORTFOLIO` (red), `LINKEDIN` and `EMAIL` (cream). There is no X or Twitter chip.
3. The section `> shipped`:
   - `stats.svg` counts from 000K to 100K+ one time and shows `8+ APPS SHIPPED`. It has its own dark panel.
   - Six app icons follow. Each icon links to its store page and has a `title` tooltip.
4. The section `> whoami`: four short bullets (mobile, backend with Spring Boot and NestJS, training).
5. The section `> on-call`: `ops.svg`, a loop of 14 seconds. The sequence is:
   1. The monitoring graph drops and a crash alert starts.
   2. Red error lines show in the logs.
   3. Claude Code finds the cause and makes a patch. 48 tests pass. The user says "ship it".
   4. The stages BUILD, TEST and SHIP complete.
   5. The graph recovers and the status changes to RESOLVED.

   The incident is an example. It is not a real incident.
6. The section `> stack`: skillicons rows.
   - Row 1: flutter, dart, swift, firebase.
   - Row 2: java, spring, nestjs.
   - Row 3: js, react, aws, docker, sentry, grafana.
7. `divider.svg` (a pixel katana) is between the sections.

## Decisions of the user

Do not change these decisions.

**Samurai and slash**

- The swing starts at the guard pose and goes down in 11 fast frames. A faint copy of the last two blade positions follows the blade.
- Do not add a wind-up. The blade does not go up before the swing.
- The slash sends a crescent "air blade" to the left across the text. The crescent is thin at the two ends. Two faint copies and wind streaks follow it.
- Shake only the samurai. Do not shake the full scene.
- Do not add a white flash on the full scene.
- The petals fall at a constant speed. The slash does not move them.
- The tagline glitch has an exact specification:
  - one red copy of the tagline, 6 px to the right
  - clipped to the top 14 px of the letters
  - visible for approximately 0.18 seconds (80% to 85% of the loop of 3.6 seconds).
- The user tried stronger glitches and rejected them: split halves, a color split, two flickers, and offsets of 8 px and 10 px.
- Keep the samurai original. Do not copy a character or an effect from an anime or from a game.

**Layout and style**

- Keep the link chips slim. The user said that the large pixel buttons were "too big and ugly".
- The app icons are 56 px and straight. They have no tilt and no idle movement.
- The app icons fade in one time when the page loads, 0.08 seconds apart. After that, they do not move.
- The app labels use the system sans font at 11.5 px, in normal case. Do not use the pixel font for these labels.
- Do not add a projects table. Most of the user's work is private. The pinned repos show the open-source work.
- Do not add a footer note that tells how the scripts make the art.
- Do not add github-readme-stats cards. That public server often stops requests and shows broken images.
- The stack shows React and NestJS. The user removed C# and .NET.

## GitHub limits

Explain these limits when the user asks for something that GitHub does not allow.

- **No hover effects and no JavaScript.** GitHub removes CSS and JavaScript from a README. GitHub shows each SVG file as a plain `<img>`. The CSS animations in the SVG file run, but hover effects do not. The `title` tooltip is the only hover effect.
- **One link for each image.** GitHub removes `<map>` and `usemap`. Icons that link to different pages must be separate images. Overlap and negative margins are not possible.
- **No video in the page.** Use animated SVG, not MP4.
- **Light theme.** Text on a transparent background is not visible on the light theme. Give each SVG file with cream text its own dark backing (`#0d0d14`).
- **No external files.** An SVG file in an `<img>` cannot load external files. Put each image into the SVG file as a base64 data URI.
- **Icon names.** Before you use a skillicons.dev icon, make sure that it exists. An unknown name returns approximately 256 bytes.

## Style system

- Palette:
  - background `#0d0d14`
  - cream `#f4ecd8`
  - dim `#8a8597`
  - red `#e5484d`
  - petals `#f4a6b8`
  - green `#3fb950`
  - amber `#e0a93b`
- Pixel font: 5x7 glyphs. It has upper case letters, digits and `· . - / _ > + % ! : & ↑`.
- Each glyph string must have 35 characters. The function `text()` stops with an error if a string has a different length.
- Pixel art uses `shape-rendering="crispEdges"` and `steps()` timing. This gives a blocky movement.
- Logs and terminal text use the system monospace font. Labels below the icons use the system sans font.

## Facts

- **Downloads.** The README shows 100K+. The portfolio (`mohamed-ahmed-salah.github.io/portfolio`) showed 80,000+. If the user asks about the numbers, tell the user that the two numbers are different.
- **App links:**
  - Clean Life: `https://apps.apple.com/sa/app/id6762178871`
  - Oriflame SA: `https://apps.apple.com/sa/app/oriflame-sa/id6800407415`
  - Marcom Attend: `https://apps.apple.com/sa/app/marcom-attend/id6756225584`
  - Esri MENA: `https://apps.apple.com/sa/app/esri-mena-user-conference-2026/id6754825295`
  - Fushati: `https://fushati.com/`
  - SaladBar: `https://saladbar.sa`
- **Email.** The README shows `mohamedA249@hotmail.com`. The old README also showed this address.

## Push

Git on this Mac uses the account **m-salah-sa**. That account cannot push to this repo (HTTP 403). The GitHub CLI also has the account **Mohamed-Ahmed-Salah**.

When the user tells you to push, push with the account Mohamed-Ahmed-Salah for this one command only. Then the active account stays m-salah-sa.

```bash
TOKEN=$(gh auth token --user Mohamed-Ahmed-Salah)
AUTH=$(printf 'x-access-token:%s' "$TOKEN" | base64)
git -c credential.helper= -c http.https://github.com/.extraheader="AUTHORIZATION: basic $AUTH" push -q origin main
```

- Use this author for commits: `Mohamed Ahmed <90526765+Mohamed-Ahmed-Salah@users.noreply.github.com>`.
- Do not add a Claude session link.
- Do not show the token.
