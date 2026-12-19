# CODEMAP

Agents: read this file first; update it in the same PR when files move (`python check_codemap.py` fails on stale paths).

Framer code components (React/TSX) for the geonq homepage. Each folder holds components pasted into Framer as code overrides or components; there is no build, package.json, tests or CI here. Live data comes from Cloudflare Workers, which are not part of this repo. Checked by `python check_codemap.py`. Paths inside folders with spaces are named in words, since the checker reads only space-free spans.

## Layout

| Dir | Purpose |
| --- | --- |
| `Background/` | Animated Greek-letter particle backgrounds |
| `CS2/` | Counter-Strike 2 Premier rank card and shared data store |
| `Finder Back-Forth/` | Back/forward navigation overrides |
| `Goodreads/` | Current and last book from a Goodreads Worker |
| `Lightmode Toggle/` | Light/dark theme switch |
| `Spotify/` | Spotify now-playing embed |

## Features

| Feature | Code | Entry point | Tests | Verify |
| --- | --- | --- | --- | --- |
| Particle background | `Background/Greeks.tsx`, `Background/mobileGreeks.tsx` | default exports `ParticleSymbols`, `MobileGreeks` | none | paste into Framer, preview desktop and mobile |
| CS2 rank | `CS2/CS2Rank.tsx`, `CS2/CS2Store.tsx`, `CS2/CS2Text.tsx` | default export `CS2PremierRank`; hook `useCS2Data` | none | Framer preview; Worker URL in `CS2/CS2Store.tsx` |
| Back/forward navigation | backnforth.tsx in `Finder Back-Forth/` | overrides `withContent`, `withContentMobile`, `withExtra` | none | Framer preview |
| Goodreads | `Goodreads/GoodreadsFetch.tsx` | hook `useGoodreadsData` | none | Framer preview; polls every 30 min |
| Theme toggle | Switch.tsx in `Lightmode Toggle/` | `ThemeToggle` | none | Framer preview |
| Spotify now playing | `Spotify/SpotifyEmbed.tsx` | default export `SpotifyNowPlaying` | none | Framer preview with a Worker URL property |

## Where to fix X

| Bug class | Look here first |
| --- | --- |
| Rank, book or track not loading | the `WORKER_URL` constant in that component, then the Worker itself (outside this repo) |
| CS2 data shape changed | `CS2/CS2Store.tsx` |
| Particles slow on phones | `Background/mobileGreeks.tsx` |

## Commands

| Task | Command |
| --- | --- |
| Codemap | `python check_codemap.py` |
| Deploy | copy the component into the Framer project and publish |
