<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/cover-dark.svg">
    <img src="assets/cover-light.svg" width="100%" alt="Small software, made nearby. Ximanta Bhuyan, Kaziranga, Assam. Android apps, Go backends, Python bots and developer tools.">
  </picture>
</div>

<p align="center">
  <a href="https://www.ximanta.xyz"><b>Portfolio</b></a> &nbsp;·&nbsp;
  <a href="https://himanta.cv"><b>Résumé</b></a> &nbsp;·&nbsp;
  <a href="https://x.com/realximanta">X</a> &nbsp;·&nbsp;
  <a href="https://instagram.com/iximanta">Instagram</a> &nbsp;·&nbsp;
  <a href="mailto:realximanta@gmail.com">Email</a>
</p>

I'm **Ximanta Bhuyan**, a self-taught developer and student from **Kaziranga, Assam**. I started learning on a smartphone in 2021. I build Android apps, Go backends, Python bots and tools that make everyday tasks a little easier.

Almost everything starts with someone nearby. My brother asked for a music player. My college had a timetable problem. I wanted a journal that treated my days as mine. I try to build the whole thing, publish it when it is ready, and open the source in case you have the same problem.

## 01 · Started nearby

### Xurify — for my brother

My brother asked whether we could make a personal music player. That was 5 December 2026, in a rice field. I started that day; after two consecutive nights there was a first substantial version.

**Xurify** is a native Android player for a private Google Drive library. You pick the account and the folder; it reads only that. No shared catalogue, no backend, no ads. Kotlin and Compose on the surface. Underneath: Media3 playback with range streaming, a bounded cache, offline downloads, playlists, favourites, search, a sleep timer and a queue. A Windows companion in C# and WPF is in progress.

`Kotlin` `Jetpack Compose` `Media3` `Room` `Google Drive API` `C# / .NET 10` · `v1.0.1`
**[Repository](https://github.com/realximanta/xurify)** · **[xurify.ximanta.xyz](https://xurify.ximanta.xyz)**

### JDSG College Portal — for my college

Checking the day's class routine was slow and confusing. That small irritation became the digital community I wanted for JDSG College, Bokakhat.

One repository: a native Jetpack Compose app with Google sign-in, a Go API gateway, and a Python scraper that turns the college website into cached notices. Profiles and avatars live in Cloudflare KV and R2. The earlier HS site brings the daily routine, gallery and notices into one place.

`Kotlin` `Go` `Python` `Cloudflare KV & R2` `JWT` · `v2.0.3`
**[Portal repository](https://github.com/realximanta/jdsg-college)** · **[HS website repository](https://github.com/realximanta/jdsg-hs-website)**

### Daymark — for my own days

A journal built around my own daily routines. Nine categories, from *what I ate* to *what I regret*, stored locally in SQLite, with reminders and an offline-first flow. When I want an entry somewhere safer, an Express backend formats it with Groq and commits it as dated Markdown to a GitHub repository through a GitHub App.

`Kotlin` `SQLite` `Node.js` `Express` `Groq` `GitHub App` · `v4.2.0`
**[Daymark](https://github.com/realximanta/daymark)** · **[Backend](https://github.com/realximanta/daymark-app)**

## 02 · The rest of the shelf

<details>
<summary>Explore more apps, backends and experiments</summary>


### On the phone

- **[Pluck](https://github.com/realximanta/Pluck)** `v3.0.2` — choose a format and a quality, get the media. A Compose app and a self-hosted Go backend wrapping yt-dlp and ffmpeg, with API keys issued after a UPI payment and guarded against SSRF and argument injection.
- **[PDF Helper](https://github.com/realximanta/PDF-helper)** `v1.1.1` — 13 PDF tools that never see the internet. Merge, split, rotate, reorder, convert, watermark, number, protect. Its manifest does not request internet access.
- **[ReelVault](https://github.com/realximanta/reelvault)** `v1.2.0` — paste a public Instagram reel link, check the decoded frame, then save the MP4 locally.
- **[Daybell](https://github.com/realximanta/daybell)** `v2.0.0` — offline task reminders with exact alarms, snooze, recurring schedules and local JSON backup. No account, no cloud; Android's auto-backup is explicitly disabled.
- **[Ximanta GitFetcher](https://github.com/realximanta/ximanta-gitfetcher)** `v2.0.1` — paste a GitHub URL; walk the tree recursively, flatten every file and download one or all of them to your phone.
- **[XppStore](https://github.com/realximanta/xppstore)** `v1.0.0` — a tiny app store for my own APKs. APK-bearing release catalogue, SHA-256 and signature checks, then Android's own installer.
- **[vivo WireLink](https://github.com/realximanta/vivo-wirelink)** — two Android roles (Keeper and Admin) and a Go WebSocket broker: ask one phone for a location or a camera frame from another.
- **[Origin Guard](https://github.com/realximanta/origin-guard)** `v1.0.0` — a prototype app locker for vivo OriginOS that puts chosen apps behind Android's own credential prompt. No network permission, no password database.
- **[RelayX](https://github.com/realximanta/relayx)** — an independent TDLib Telegram client. Authentication and account management are under development; messaging is not implemented in the audited snapshot.

### Behind the glass

- **[FamPay Autopay](https://github.com/realximanta/fampay-autopay)** `v1.0.3` — payment verification without a gateway: a tiny randomized paise offset fingerprints each QR, a Cloudflare email Worker validates the FamApp notification, and a Go backend reconciles it. HMAC-signed and replay-protected.
- **[Cloudflare DNS Bot](https://github.com/realximanta/cf-telegram-bot)** — create, browse, proxy-toggle and delete DNS records from Telegram. Paginated, allowlisted by chat, confirmation-gated and built for metered data.
- **[MorningByte](https://github.com/realximanta/MorningByte)** — a 7:00 and 20:00 Telegram briefing with weather, headlines and a Wikipedia fact, scheduled entirely by GitHub Actions. No server, no database.
- **[Portcullis](https://github.com/realximanta/portcullis-bot)** — a Telegram gate bot: members of group A must join group B before they can speak in A. One Python file.
- **[anger-log](https://github.com/realximanta/anger-log)** — a Termux shortcut that commits every angry moment to a dated Markdown file. The most honest repository I own.

### Tools and pages

- **[Bannerforge](https://github.com/realximanta/bannerforge)** `v0.3.0` — colorful terminal banners in one line of Python, on PyPI.
- **[DeepSeek Backup](https://github.com/realximanta/deepseek-backup)** — export every DeepSeek chat to its own timestamped text file by calling the API directly. It took six iterations to stop scraping the DOM.
- **[ximanta.xyz](https://github.com/realximanta/portfolio)** — the portfolio: React, TypeScript and Vite; nine project cards covering ten repositories.
- **[himanta.cv](https://github.com/realximanta/himanta.cv)** — a bilingual English/Hindi CV and project journal, generated as static TypeScript pages with no runtime dependencies.
- **[Ximanta On Record](https://github.com/realximanta/ximanta-on-record)** — a cassette-themed portfolio with a six-second Three.js opening and twelve projects.

<sub>Smaller experiments, early prototypes and placeholders are in the full index below.</sub>


</details>

## 03 · The ledger

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/ledger-dark.svg">
    <img src="assets/ledger-light.svg" width="100%" alt="The ledger: live counts of public repositories, Android apps, repositories shipping, published releases and historical lines of source.">
  </picture>
</div>

Counted across my non-fork public repositories. *Android apps* means repositories with an `AndroidManifest.xml`; *lines of source* is a historical local count across 32 cloned repositories, recorded on 17 December 2026. It is not refreshed by the daily workflow. Release totals include prereleases; a release does not necessarily include an installable artifact.

**Tools across these repositories:** Kotlin · Java · Python · Go · TypeScript · JavaScript · C# and a little shell.
**And:** Jetpack Compose · Media3 · Room · PDFBox · React · Vite · Node.js / Express · Go `net/http` · Cloudflare Workers, KV and R2 · GitHub Actions · Docker · Render · Vercel.

## 04 · Recently shipped

<!-- SHIPPED:START -->

- **[xppstore · v1.0.0](https://github.com/realximanta/xppstore/releases/tag/v1.0.0)** <sub>12 Dec 2026</sub>
- **[reelvault · v1.2.0](https://github.com/realximanta/reelvault/releases/tag/v1.2.0)** <sub>12 Dec 2026</sub>
- **[xurify · v1.0.1](https://github.com/realximanta/xurify/releases/tag/v1.0.1)** <sub>11 Dec 2026</sub>
- **[origin-guard · v1.0.0](https://github.com/realximanta/origin-guard/releases/tag/v1.0.0)** <sub>8 Dec 2026</sub>
- **[daymark · v4.2.0](https://github.com/realximanta/daymark/releases/tag/v4.2.0)** <sub>26 Nov 2026</sub>
- **[jdsg-college · v2.0.3](https://github.com/realximanta/jdsg-college/releases/tag/v2.0.3)** <sub>11 Nov 2026</sub>

<!-- SHIPPED:END -->

## 05 · How I build

- **Local first.** If it is your journal, your PDFs, your music or your tasks, it stays on your device unless you choose otherwise. PDF Helper has no `INTERNET` permission. Daybell never asks for network permission. Xurify indexes the Drive folder you select using read-only access.
- **A whole product, not a demo.** Screens, errors, empty states, backup, update checks, CI. Several apps use tag-triggered GitHub Actions builds with tests, signing and release uploads; some also publish SHA-256 checksums.
- **One person, full stack.** I move between Compose screens, Go handlers, Telegram callbacks and SVG illustrations in the same day. I use several AI tools for front-end work, back-end implementation and independent review, then compare their feedback before changing code.
- **Keep infrastructure small.** Many projects use GitHub Actions, Cloudflare Workers or lightweight hosted services. Where a project can work entirely on-device, I prefer that approach.

## 06 · Find me

<p align="center">
  <a href="https://www.ximanta.xyz"><b>ximanta.xyz</b></a> &nbsp;·&nbsp;
  <a href="https://himanta.cv">himanta.cv</a> &nbsp;·&nbsp;
  <a href="https://x.com/realximanta">X</a> &nbsp;·&nbsp;
  <a href="https://instagram.com/iximanta">Instagram</a> &nbsp;·&nbsp;
  <a href="mailto:realximanta@gmail.com">realximanta@gmail.com</a>
</p>

---

<details>
<summary><b>The full index — 35 repositories in the December 2026 snapshot</b></summary>

<br>

**Repositories with releases (snapshot)**

| Repository | What it is | Snapshot release |
|:--|:--|:--|
| [xurify](https://github.com/realximanta/xurify) | Private Google Drive music player for Android; Windows companion in progress | `v1.0.1` |
| [daymark](https://github.com/realximanta/daymark) | Offline-first journal for Android, with optional AI-formatted GitHub sync | `v4.2.0` |
| [daybell](https://github.com/realximanta/daybell) | Offline task reminders with exact alarms, snooze and local backup | `v2.0.0` |
| [PDF-helper](https://github.com/realximanta/PDF-helper) | 13 offline PDF tools in one Android app | `v1.1.1` |
| [Pluck](https://github.com/realximanta/Pluck) | Media downloader: Compose app plus a self-hosted Go backend | `v3.0.2` |
| [reelvault](https://github.com/realximanta/reelvault) | Public Instagram reel downloader for Android | `v1.2.0` |
| [ximanta-gitfetcher](https://github.com/realximanta/ximanta-gitfetcher) | Fetch a GitHub repository's files onto an Android phone | `v2.0.1` |
| [xppstore](https://github.com/realximanta/xppstore) | Release-catalogue app store for my own APKs | `v1.0.0` |
| [origin-guard](https://github.com/realximanta/origin-guard) | Prototype app locker for vivo OriginOS | `v1.0.0` |
| [vivo-wirelink](https://github.com/realximanta/vivo-wirelink) | Keeper/Admin Android pair plus a Go WebSocket broker | `v1.4` |
| [jdsg-college](https://github.com/realximanta/jdsg-college) | College portal: Android app, Go API, Python scraper | `v2.0.3` |
| [fampay-autopay](https://github.com/realximanta/fampay-autopay) | UPI verification: Go backend, Cloudflare Worker, Android client | `v1.0.3` |
| [cf-telegram-bot](https://github.com/realximanta/cf-telegram-bot) | Cloudflare DNS management from Telegram | `cloudflare-dns` |
| [bannerforge](https://github.com/realximanta/bannerforge) | Colorful terminal banner generator, published to PyPI | `v0.3.0` |
| [MorningByte](https://github.com/realximanta/MorningByte) | Weather, headlines and a Wikipedia fact via Telegram, twice a day | `v1.0.0` pre-release |
| [ThoughtVault](https://github.com/realximanta/ThoughtVault) | Notes bot prototype — needs fixing | `v3.0.0` |

**Other repositories (snapshot)**

| Repository | What it is | State |
|:--|:--|:--|
| [relayx](https://github.com/realximanta/relayx) | Independent TDLib Telegram client | authentication under development |
| [daymark-app](https://github.com/realximanta/daymark-app) | Express backend for Daymark | working |
| [portfolio](https://github.com/realximanta/portfolio) | ximanta.xyz: React, TypeScript, Vite | live |
| [himanta.cv](https://github.com/realximanta/himanta.cv) | Bilingual English/Hindi CV and project site | live |
| [ximanta-on-record](https://github.com/realximanta/ximanta-on-record) | Cassette-themed Three.js portfolio | live |
| [jdsg-hs-website](https://github.com/realximanta/jdsg-hs-website) | HS routine, gallery and notices | live |
| [deepseek-backup](https://github.com/realximanta/deepseek-backup) | DeepSeek conversation exporter | working |
| [portcullis-bot](https://github.com/realximanta/portcullis-bot) | Telegram join-gate bot | working |
| [ximanta-portfolio](https://github.com/realximanta/ximanta-portfolio) | GitHub Pages teaching demo for a friend | demo |
| [Code-Repo](https://github.com/realximanta/Code-Repo) | Static page of code links | page |
| [user-to-num-api](https://github.com/realximanta/user-to-num-api) | Flask proxy for an upstream number lookup | service |
| [render-vps-ai-bridge](https://github.com/realximanta/render-vps-ai-bridge) | Telegram-controlled bridge for hosted scripts and AI jobs | experiment |
| [xenon-exe-bot](https://github.com/realximanta/xenon-exe-bot) | Telethon broadcast bot with FloodWait handling | experiment |
| [anger-log](https://github.com/realximanta/anger-log) | Termux anger tracker committed to git | personal log |
| [Hostly](https://github.com/realximanta/Hostly) | Concept notes for a Telegram bot hosting platform | notes |
| [tgc](https://github.com/realximanta/tgc) | "The Goal Challenge" weekly goals idea | README only |
| [the-task](https://github.com/realximanta/the-task) | Placeholder | README only |
| [remindx](https://github.com/realximanta/remindx) | Empty repository | empty |
| [realximanta](https://github.com/realximanta/realximanta) | This profile README and its generated artwork | you are here |

</details>

---

<sub>Built from the 17 December 2026 repository research snapshot. The index and project descriptions are editorial and may lag repository changes. Set in Instrument Serif, Instrument Sans and IBM Plex Mono (SIL Open Font License; licences in [`assets/fonts`](assets/fonts)). All artwork is generated SVG in [`scripts/build_profile.py`](scripts/build_profile.py). No third-party widgets, stock images or trackers. Repository and release counts and the release feed refresh through GitHub Actions; the source-line count is historical.</sub>
