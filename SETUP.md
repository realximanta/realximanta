# XIMANTA V4 — Install

1. Back up the existing `realximanta/realximanta` README (and any conflicting assets or workflows).
2. Extract this ZIP and copy its contents, including the hidden `.github` directory, into the root of the profile repository. Merge rather than deleting unrelated existing files.
3. Commit to the profile repository's default branch (`main` is assumed; adjust the workflow push filter if necessary).
4. Go to Settings → Actions → General and allow workflow write permissions if required. The workflow explicitly requests `contents: write`; organization or branch protection rules can still prevent pushes.
5. Open Actions → Refresh profile → Run workflow. Review logs and the resulting README. It runs daily afterward.

The hero GIF is committed and does not need a workflow, is 64 frames at 80 ms/frame (1200 × 434, 256 colors), and loops continuously. The animation is intentionally subtle. To regenerate offline, install Pillow and CairoSVG (`pip install pillow cairosvg`; Cairo may require system libraries) and run `python scripts/make_hero.py`. The normal sync uses Python's standard library only.

The workflow reads the public GitHub calendar (no personal access token required) and updates the 26-week contribution graph and up to six latest stable releases from the existing release watchlist (including projects not featured in Selected work). Public REST calls are unauthenticated (subject to GitHub's rate limits); failures preserve the previous data and report a failed run. A repo returning 404 is skipped. The contribution graph is not fabricated while sync is pending.

The dark hero stays dark on both themes as a brand panel; featured project graphics and the contribution chart have light/dark alternatives. The preview shown in chat uses HTML/CSS unavailable in GitHub Markdown; the actual README uses supported Markdown, images, picture tags and native details, so spacing and typography will differ. Native project descriptions and descriptive image alt text are retained for accessibility. Toolkit icons use locally stored Simple Icons glyph outlines, with the OpenJDK mark representing Java and custom symbols for technologies without a matching glyph.

Project descriptions are derived from the previously retrieved README, not independently revalidated against every repository. Review project status and the earlier planned January 2027 account migration before publishing: V4 does not present a future archive date as a completed event. No GitHub files have been changed by generating this package.
