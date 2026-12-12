# Sculpt Coach – release rule

This repo hosts the public copy of the **Sculpt Coach** claude.ai artifact
(slug `6898e5af-f06e-47eb-a504-250bb8903057`, https://claude.ai/artifact/Dv8p239jBHbJqjTXDZZFFt)
on GitHub Pages: https://callbiruk.github.io/sculpt/

**Every time the artifact is updated, push the same version here** so users get it:
0. Bump `APP_VERSION` / `APP_BUILD` and add a line to `CHANGES` in the HTML (Settings → About shows them).
1. Save the artifact's HTML (read_file with `paths: ["index.html"]`).
2. `python3 tools/build.py <that file>` → writes `index.html` (icon/manifest/iOS tags) and `version.json`,
   which the Pages app checks to offer "Update to x.y.z".
3. Commit and push to `main`. Pages redeploys in 1–2 minutes.

Never change the storage keys (`localStorage` key `sc1`, IndexedDB database `sculpt`)
or remove stores: users' workouts live there. Data changes must migrate, never reset.
