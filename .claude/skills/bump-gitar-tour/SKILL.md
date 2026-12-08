---
name: bump-gitar-tour
description: Pull the latest gitar-tour submodule commits, regenerate the embedded GITAR_TOUR in index.html so the page stays one self-contained file, verify it, and commit as "Bump gitar-tour: ...". Use when asked to update, bump or refresh the Gitar tour.
---

# Bump gitar-tour

`gitar-tour/` is a git submodule and the source of the Gitar tour; `index.html` carries
an embedded copy in `GITAR_TOUR` (base64) built by `tools/embed-gitar-tour.py`. Never
edit `GITAR_TOUR` by hand.

## Steps

1. **Start clean.** `git status --short` must show nothing staged or modified in
   `index.html` or `gitar-tour`. If it does, stop and ask the user. Record the current
   pointer: `old=$(git -C gitar-tour rev-parse --short HEAD)`.

2. **Pull the latest submodule commits.**
   ```bash
   git submodule update --init --remote gitar-tour
   new=$(git -C gitar-tour rev-parse --short HEAD)
   ```
   If `old == new`, tell the user gitar-tour is already up to date and stop (no commit).

3. **List what changed**, to write the commit message:
   ```bash
   git -C gitar-tour log --oneline --no-merges "$old..$new"
   ```

4. **Regenerate the embed.**
   ```bash
   python3 tools/embed-gitar-tour.py
   ```
   If it exits with an error (e.g. the tour now links a new local stylesheet, image or
   font that the script does not inline), update `tools/embed-gitar-tour.py` to inline
   it as a `<style>` block or data URI, and rerun. Do not hotlink submodule files.

5. **Verify self-containment.**
   ```bash
   python3 .claude/skills/bump-gitar-tour/check-embed.py
   ```
   It fails if `GITAR_TOUR` doesn't match the submodule or if the embedded tour or
   `index.html` still references a local file. Fix and rerun until it prints `ok`.
   Optionally serve the page (`python3 -m http.server`) and open `#2.3`, then the tour
   button, to confirm it loads.

6. **Commit** only the submodule pointer and `index.html` (plus the embed script if
   step 4 changed it), in English:
   ```bash
   git add gitar-tour index.html
   git commit -F - <<'MSG'
   Bump gitar-tour: <short summary of the tour changes>

   Bump the gitar-tour submodule (<old> -> <new>: <the commits from step 3,
   summarized>) and regenerate GITAR_TOUR with tools/embed-gitar-tour.py.

   Co-Authored-By: <attribution line from the session, if any>
   MSG
   ```
   The subject must start with `Bump gitar-tour: `. Don't push unless asked.

7. **Report** old → new hashes, the summarized changes, the check result and the commit hash.
