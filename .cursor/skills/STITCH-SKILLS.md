# Stitch skills (Cursor)

Copied from https://github.com/google-labs-code/stitch-skills
(commit 93bfff7ba3f654acc5c1ef227e62477b6926b260, Apache-2.0) — all 16 skills
from the stitch-design, stitch-build and stitch-utilities plugins.

`npx plugins add ... --target cursor` only supports user scope for Cursor, so the
skill folders were copied here by hand. Skills whose upstream `name` was
`stitch::<x>` were renamed to `<x>` so the name matches the folder, as Cursor expects.

The skills need the Stitch MCP server: see https://stitch.withgoogle.com/docs/mcp/setup/
and add it to `.cursor/mcp.json` (or your global Cursor MCP settings).

To update: re-clone the upstream repo and copy `plugins/*/skills/*` over these folders.
