# Draft issue for opengeos/terrio (not posted; hfu will review and post)

**Title:** terrio-js 0.9.0 to 0.15.0: `openUrl` of a large raster PMTiles panics (`capacity overflow`); 0.7.0 and 0.8.0 open it at once

Hello, and thank you for terrio. While re-running my small browser test page with terrio-js 0.9.0, one of my six examples stopped working. It worked in 0.7.0 and 0.8.0, so I write what I saw in case it is a regression.

## Versions

terrio-js 0.7.0, 0.8.0 and 0.9.0 from npm (installed one by one with `npm install terrio-js@X`), Node.js 22 on Linux x86_64. The same panic appears in Chromium 1194 with terrio-js 0.9.0 loaded from jsDelivr. The terrio 0.9.0 CLI (PyPI wheel) is not affected. The latest version I checked is 0.15.0 (see below); it behaves the same.

## Reproduction

`t.mjs` (Node 22; I use `NODE_USE_ENV_PROXY=1` only because my network needs a proxy):

```js
import fs from 'node:fs';
const T = await import('./node_modules/terrio-js/terrio.js');
await T.default({ module_or_path: fs.readFileSync('./node_modules/terrio-js/terrio_bg.wasm') });
console.log(T.version());
const d = await T.openUrl('https://r2-public.protomaps.com/protomaps-sample-datasets/terrarium_z9.pmtiles', {});
console.log(JSON.stringify(d.info()).slice(0, 200));
```

| terrio-js | result |
|---|---|
| 0.7.0, 0.8.0 | opens at once; `info()` gives `{"type":"raster","driver":"PMTiles","size":[131072,130644],"band_count":3,...}` |
| 0.9.0 | no result for about 88 s, then `capacity overflow` (a Rust panic from `alloc/raw_vec`); in the browser the panic is followed by `unreachable` |

The file is a 30.5 GB raster PMTiles (Terrarium z9). A small vector PMTiles (`https://depot.optgeo.org/ksj_n03_hkd.pmtiles`) still opens in 0.9.0. The CLI, `terrio info <same url>`, takes 3.5 s and 12 requests with 0.9.0.

**Rechecked 2026-12-26 (0.15.0):** terrio-js 0.15.0 still panics with `capacity overflow` on the same URL, in Node 22 (after about 30 s) and in Chromium 159. 0.8.0 opens it in 2.9 s on the same machine. The CLI 0.15.0 takes 2.6 s, 12 requests and 0.77 MiB for `terrio info`. The small vector PMTiles, `UScounties.fgb` and a 5 GB GeoParquet file still open. `terrio-js-memory64` 0.15.0 in Chromium 159 does not panic, but it did not finish in 50 s and the memory of the tab grew to about 12 GiB.

**Rechecked 2026-12-18 (0.14.2):** terrio-js 0.14.2 (npm, Node 22) still panics with `capacity overflow` on the same URL (the process exits). The small vector PMTiles and `UScounties.fgb` still open (0.9 s, 0.7 s). Note that 0.14.1 moved the threads and memory64 modules into separate npm packages; the default build behaves the same.

**Rechecked 2026-11-27 (0.10.0):** terrio-js 0.10.0 still panics with `capacity overflow` on the same URL. The `core` and `threads` builds in the npm package behave the same. In Node the panic ends the process (the error cannot be caught with `try/catch`), so run each URL in its own process. 0.8.0 still opens it in 4.1 s.

## What I do not know

I did not find the cause in the source. The raster is 131072 x 130644 x 3 bands, about 51 GB when decoded, so the memory growth of the `memory64` build makes me guess that `openUrl` prepares the whole image in memory. This is only a guess. (The `memory64` build does not load in my Node 22, so I tried it only in Chromium.)

Thank you for your work. I hope this is useful.
