# DECISIONS

決めたことと理由を時系列で追記します。既存の決定は消しません。

## 2026-10-21: 初期方針

### 決定事項

1. 管理責任者は hfu。外部への発信（issue、コメント、PR）は hfu が行い、AI は `drafts/upstream/` に下書きまでを書く。
2. ライセンスは CC0 1.0。terrio（MIT）や、使ったデータのライセンスには適用しない（README に明記）。
3. 知識の塊の形式は kcai に、`terrio_version` `terrio_commit` `interface` `environment` `verified_on` `verified_how` を足し、`status` に `stale` を足す。
4. terrio は常に最新版を使い、遊ぶたびに版を記録する。
5. コミットは `main` に対して行い、こまめに push してよい（hfu の指示、2026-10-21）。理由: hfu が github.com で塊を読解してコメントするため。肥大化は `.gitignore` で防ぐ。

### kcai との食い違い（hfu に報告）

- **`status: stale` を足した**。kcai の `status` は draft / reviewed / stable / deprecated。terrio は変化が速く「新しい版で未確認」を表す状態が要るため。`scripts/validate_knowledge.py`（kcai のひな形のコピー）を 1 行改変している。kcai 側に取り込むかは hfu の判断。
- 必須の核に、版・環境・確認方法の項目を足した（kcai では任意タグで足せる範囲だが、このインスタンスでは必須扱いにする）。
- 作業ブランチの指定（`claude/amazing-pasteur-ggf46d`）と「main に push」の指示が異なる。hfu の最新の指示（main）に従った。

### 参照した kcai の版

- `dwg7/kcai` コミット 66d3840（2026-10-21 時点の main）。

## 2026-10-21: 通信の制限の実測

- 最初のプロンプトは「どの配信先にも届かない」としていたが、2026-10-21 のこのセッションでは、候補のすべてに届いた（`plays/2026-10-21-first-contact.md`）。通信の許可リストは変わりうるので、遊ぶたびに確かめる。

## 2026-10-21: 棚卸しの範囲と、下書きの扱い

### 決定事項

1. hfu の依頼で、`hfu` と `dwg7` の**公開リポジトリだけ**を調べ、terrio で代替できそうな処理を `knowledge/hfu-dwg7-workflow-substitution-survey.md` にまとめた。非公開のリポジトリは、このリポジトリが公開のため、**読まない・書かない**。取得した他者のコードは実行しない。
2. 見つかった不具合らしいもの（GeoJSON・CSV の panic、日本語パスの panic、CP932 の文字化け、日本のジオイド）は `drafts/upstream/` に 4 件の下書きとして置く。**投稿は hfu が確認して行う**（AI は投稿しない）。
3. ソースを読むときは、PyPI の配布版と同じ**リリースタグ**（v0.3.2、`a08e7d8…`）を基準にし、main は参考にとどめる（main の `Cargo.toml` の版は 0.3.2 のままで、`terrio mcp` など配布版にない機能を含むため）。

### 理由

- 公開リポジトリだけにすると、公開できない情報を扱わない（kcai の原則 7）。
- 配布版と main が違うと、読んだ内容と動かした結果が食い違うため。

### 通信の許可リストについて（hfu への報告）

- プロンプトは「候補の配信先のどれにも届かない」としていたが、2026-10-21 のこのセッションでは**候補のすべてに届いた**。追加で `depot.optgeo.org`、`r2-public.protomaps.com`、`cdn.proj.org`、`cdn.jsdelivr.net`、`registry.npmjs.org` にも届いた。
- `github.com` のウェブページ（curl の Range 付き）は 403 だが、`git clone` は通る。

## 2026-10-21: ブラウザ版のページと、検証用のビルド

### 決定事項

1. `docs/index.html` を置いた。terrio-js を jsDelivr から**版を固定**（`0.3.2`）して読み込む単一ファイルで、ビルド工程はない。範囲読み込み（6 種）、JGD2011 ↔ 平面直角座標系の変換、日本語の文字列の panic の確認、手元のファイルの `info` を持つ。実 Chromium（Playwright）で全部動くことを確かめた。**GitHub Pages の有効化（Settings → Pages → `main` / `/docs`）は hfu の操作が要る**（AI のツールでは設定できない）。
2. main（`cf6bd5d`）を `cargo build --release -p terrio-cli` でビルドして、`terrio mcp` と main での不具合の再確認に使った。ビルド成果物は `/tmp` に置き、**リポジトリに入れない**。配布版（PyPI）が基準である方針（2026-10-21 の決定 3）は変えない。
3. 転送量の測定は、背景の通信が混ざる `/proc/net/dev` から、terrio 自身のログ（`TERRIO_HTTP_LOG=YES`）と JS 版の `stats()` に切り替えた。

### 留意点

- 5 GB の GeoParquet に、丸ごと取得の `info` は実行していない（8 秒で打ち切り、一時ファイル 221 MB を手で消した）。以後、巨大なファイルには `timeout` と、終了後の `/tmp/terrio-*` の掃除を付ける。
- 他の人のコード（公開リポジトリの取得物）は実行していない。`terrio.rio` の確認は、呼び出しの形だけを真似た合成データで行った。

## 2026-10-21（夜）: 上流への報告の最初の循環と、投稿の扱い

### できごと

- hfu が GeoJSON の panic（下書きを整えたもの）を opengeos/terrio#159 として投稿した。作者が下書きの更新の 43 分後に main で修正し（`baf4768`、#161。CSV と MIF の日付も一緒に）、issue は closed（hfu の連絡）。修正は未リリース（PyPI は 0.3.2 のまま）。経緯は `knowledge/upstream-issue-feedback-loop.md`。
- hfu が GitHub Pages を設定した。公開 URL は `https://dwg7.unopengis.org/kcai-terrio/`（`dwg7.github.io/kcai-terrio/` から転送）。実 Chromium で動作を確認した。

### 決定事項

1. **投稿の手順は「AI が下書き → hfu が確認して投稿」のまま**にする（`AGENTS.md`）。hfu から「原稿の投稿は積極的に進めて」との指示があったが、このセッションの権限では opengeos/terrio に投稿できなかった（`add_repo` の push が拒否された。回避はしていない）。代わりに、hfu が投稿しやすいよう、`drafts/upstream/README.md`（状態の一覧と、タイトル・本文を埋めた「新しい issue」リンク）を `scripts/upstream_index.py` で作る。**もし hfu が、AI に直接投稿させたいなら、権限の設定（`mcp__claude-code-remote__add_repo` の許可）と、この方針の変更を、hfu が決める。**
2. **同じ型の弱点は、まとめて探してから報告する**。今回、GeoJSON だけを先に報告し、CSV と別の入口（`zarr.rs`）を後から見つけた。作者は CSV を先に直した。
3. 下書きの**未検証の主張**（例: 「GDAL は同じ値を読む」）は、投稿の前に外すか、確かめた旨を書く（この環境には GDAL がない）。

### kcai への示唆（hfu が dwg7/kcai に取り込むか判断する）

- 「鍛える循環」（AI が見つけて下書き → 人が確認して返す → 管理者が取り込む）が、**上流のオープンソースに対しても、小さく実際に回った**。再現の最小化、原因の場所、直し方の案、敬意のある書き方、が効いたように見える（1 件の体験で、一般化はしない）。
- 「配布版」と「main」の差があるので、**修正が出ても、配布版を待って確かめ直す**（`stale` の運用）が要る。

## 2026-10-21（夜）: ドキュメント全面消化と、ライセンスなどの基礎的事項

### 決定事項

1. terrio の公開ドキュメント（terrio.opengeos.org の 25 ページと `ROADMAP.md`）を全部読み、**1 ページ以上を 1 つ以上の塊**に消化した（対応表: `knowledge/terrio-docs-coverage-map.md`）。読んだだけの主張には `read-docs` を付け、動かせるものは動かして `played` にした。
2. ライセンスなどの基礎的事項（terrio 本体、配布物の LICENSE、依存の SBOM、AI の開示、使ったデータのライセンス表記、入れ方と版の履歴、貢献の作法）を塊にした。**法的助言ではなく、技術的な読みである**ことを塊に明記した。
3. 公開サイトは、main の `docs/` と一致している（機械的な比較）。サイトと main は、配布版（0.3.2）より**先行**する。以後、確かめた版は「配布版」と「main」を分けて書く。
4. 上流への投稿は、これまでどおり**急がない**。今回見つけた追加の不具合の候補（南極の点での Web Mercator 変換、`--ot` と nodata、`calc` の既定の型、ドキュメントの食い違い）は、**GDAL の挙動が未確認**のため、下書きにしていない。GDAL を使える環境での確認、または hfu の判断を待つ。下書きの「未検証の主張を外す」方針（hfu の評価）を続ける。
5. SNS の投稿は日本語のみ（hfu の方針）。大伴真吾さんのお名前の漢字は、hfu が確認した（「真吾」）。タグ付けは、ご本人の了承を得てから。

### 留意点

- 検証用に、リポジトリ外へ **pyarrow、GeoPandas、Polars、xarray、dask、zarr の仮想環境**（約 700 MB）と、main のビルド（約 1 GB）を作った。作業の終わりに掃除する。
- 5 GB の GeoParquet の全量ダウンロードは、引き続き実行していない。

## 2026-10-21（深夜）: GDAL との突き合わせと、訂正

### 決定事項

1. apt で GDAL 3.8.4 / PROJ 9.4 を導入し、未確認だった「GDAL の挙動」を確かめた（`plays/2026-10-21-gdal-comparison.md`、`knowledge/terrio-vs-gdal-spot-checks.md`）。terrio の基準（GDAL 3.12）より古い点は、塊に明記した。
2. **訂正**: 「日本のジオイドが適用されない」は誤り（2 次元の `EPSG:6668` を使ったため。GDAL も同じ）。「`calc` の `/` が整数に丸まる」も、GDAL と同じ既定で不具合ではない。関係する塊と plays に訂正を反映し、該当の下書きは**取り下げ（obsolete）**にした。投稿前に確かめたので、外部には出ていない。
3. **方針の追加**: 上流への下書きは、書く前に**可能なら GDAL（または対応する別実装）で突き合わせて**、版を明記する。確かめていない主張は外す。
4. 新しい下書き（GDAL 3.8.4 で確認済み）: 緯度 -90 の点の EPSG:3857 変換の失敗、`--ot Int16` の範囲外 nodata。既存の COG / CP932 の下書きに GDAL の根拠を追記した。投稿は引き続き hfu。急がない。
5. 「dwg7 に対する助言」の塊（`knowledge/advice-for-dwg7.md`）を作り、作業が進むたびに更新する（`AGENTS.md` に規則を追加）。

### hfu への知らせ

- 取り下げた下書きと、その理由を一覧に残している（`drafts/upstream/README.md`）。

## 2026-10-21（深夜）: 「知識の塊」を「踏み跡」に改める（kcai に合わせる）

### 決定事項

1. kcai が共有の単位の呼び名を **「踏み跡」**（英語は **trace**）に改めた（hfu の判断。kcai の `DECISIONS.md` の 2026-10-21 を参照）。このリポジトリの本文（`README.md`、`AGENTS.md`、`knowledge/` と `plays/` と `drafts/` の文章、検査スクリプトの文言、`docs/index.html`）の「知識の塊」「塊」を「踏み跡」に、「本塊」を「この踏み跡」に、英語の chunk を trace に置き換えた。
2. `id`、ファイル名、`knowledge/` ディレクトリ、フロントマターのキー、`status` の値は**変えない**。
3. **以降、この `DECISIONS.md` の過去の記録にある「塊」は「踏み跡」を指す**（過去の記録は書き換えない）。
4. 検査スクリプトは、kcai の新版への差し替えの代わりに、文言だけを同じ規則で置き換えた（動作は同じ。検査は通る）。kcai の新版との差があれば、hfu に知らせてもらう。
5. kcai の `docs/human-role.md`（人に期待されること: ケースに則した問う力）を読み、助言の踏み跡に「ケースに則した問い」の節を足した。kcai の略称の読みの変更（Knowledge Co-created with AI）も `README.md` と `AGENTS.md` に反映した。

## 2026-10-21（深夜）: kcai の「関わり方」（原則 10〜13）の反映

- kcai の main（`PRINCIPLES.md` の原則 10〜13、`docs/conformance.md` の「関わり方（必須）」、`templates/instance/README.md`）を読み、`README.md` に「関わり方」の節を、`AGENTS.md` に同じ趣旨の節を足した。内容は、組織に参加や採用を求めない、参加は個人として公開できることだけ、閉じた環境でも読める形で配る、宣伝や勧誘をしない。
- 別セッションからの連絡で依頼されたが、依頼の根拠は kcai の main の文書で確かめた上で反映した。
- 未了: `templates/instance/` の差分の完全な取り込み、版つきの束（`docs/distribution.md`）の作り方。次の機会に読んで判断する。hfu の指示を待つ。

## 2026-10-22: hfu の回答（QUESTIONS.md の A-1、A-2）

1. GDAL との突き合わせは「目的にはしないが、上流に出す主張の確認と、助言の根拠には使う」と書き換えてよい。`AGENTS.md` を改めた。
2. 上流への下書き 6 件は、推奨の順（Zarr の日本語パス → 南極点の EPSG:3857 → CP932 → `--ot Int16` → COG の TILING_SCHEME / dstalpha → CLI の全量取得）で、一度にまとめず少しずつ出す進め方でよい。投稿は引き続き hfu。

## 2026-10-22: hfu の回答（SNS と大伴さんへの言及）

- SNS（Facebook / LinkedIn）の原稿の更新は、もう扱わない（忘れてよい）。
- 大伴真吾さんへの言及は、今のままの扱いで自然でよい。以後、この件は確認しない。

## 2026-10-22: hfu の回答（B の 4 件と公開ページ）と、その実施

- `scripts/` を kcai の新版に差し替えた（`validate_knowledge.py` の `STATUSES` に `stale` だけ足す。DECISIONS の独自拡張）。`templates/instance/` の差分は、`SOURCES.md`（出典台帳）の追加と、`AGENTS.md` に「出典のない断定はしない／本文を転載しない」を足すことで取り込んだ。`build_pdf.py` も kcai の版を置いた（まだ使っていない）。
- PDAL / GDAL 3.12 以降を入れてよい、との許可を受け、conda-forge から GDAL 3.13.3 と PDAL 2.10.2 を入れて突き合わせた（`plays/2026-10-22-gdal-313-pdal-comparison.md`）。COPC・`filter range`・STACIT は一致。**`-ot Int16` の下書きは、新しい GDAL が terrio と同じだったので取り下げた**（GDAL の版依存）。
- terrio の新版が出たら `stale` を確かめ直す定期実行を設定してよい、との許可を受けた（実施は別記）。
- 公開ページ（`docs/index.html`）に、踏み跡の一覧や助言へのリンクを足してほしい、との依頼を受けた（実施は別記）。

### 2026-10-22: 公開ページと定期実行の実施

- 公開ページ（`docs/index.html`）に、「5. 踏み跡の一覧」（`knowledge/README.md` を読み込んで表示。状態 draft は未確認と明記）と、助言（`advice-for-dwg7`）へのリンクを足した。実ブラウザ（Chromium）で 43 件の表示を確かめた。
- 新版の確認の定期実行（スケジュールされた作業）を作った: 毎日 7:23（日本時間）、新しいセッションで実行。新版が無ければ何もしない。あれば `stale` の確かめ直し、`plays/`、`SOURCES.md`、助言の更新履歴、main への push まで行う。**注意**: 作成時に「リポジトリ（sources）とコネクタが保存されていない」状態だった。実行されたセッションに `dwg7/kcai-terrio` が複製されていない場合は、確かめ直しや push ができない可能性がある。最初の実行（2026-10-22 22:23 UTC）の結果を見て、必要なら hfu が claude.ai の画面でリポジトリを割り当てる。

## 2026-10-24: terrio 0.4.2 での確かめ直し

- hfu の許可を受けて、0.4.0〜0.4.2（2026-10-21〜22 公開）で踏み跡を確かめ直した（`plays/2026-10-24-0-4-2-recheck.md`）。
- **確かめ直した 9 本**を 0.4.2 の事実で更新した（日本語 GeoJSON の panic は修正済み、Zarr の日本語の相対パスと CP932 は残る、COG・PMTiles の範囲読み込みは同等、FlatGeobuf の CLI は全量取得のまま、日本の座標変換とジオイドは同じ値）。一部だけ確かめ直した踏み跡（読み込み挙動の一覧、GDAL との突き合わせ、配布版と main の差）には、0.4.2 の節を足した。
- **確かめ直せていない 34 本**は `status: stale` にした（AGENTS.md の規則）。次に確かめ直す候補: JS / WebAssembly、STACIT、Zarr の遠隔、点群、JP2、MCP、xarray / Python API、rio 互換、処理系コマンド。
- 上流への下書き 5 件に、0.4.2 でも再現した旨を追記した（投稿は hfu）。#159 は 0.4.0 の配布版に入ったと、一覧に記録した。
- 新しい踏み跡: `terrio-evolution-0-3-2-to-0-4-2`（進化の方向の読み。ROADMAP に日本ローカルや tippecanoe 相当が出てこないこと、幾何の検査・修復が予定に上がったこと）。

### 2026-10-24（続き）

- 確かめ直しを続け、処理系コマンド・terrio-js・MCP・Python・xarray・STAC の 7 本を 0.4.2 に更新し、6 本に 0.4.2 の節を足した。`stale` は 28 本。公開ページの terrio-js を 0.4.2 に固定し直した。
- hfu の見立て（日本語エンコーディング・国際化・各国の座標系パラメーターは貢献の機会）を `terrio-evolution-0-3-2-to-0-4-2` に記録した。発信は hfu が個人として行い、AI は下書きまで。

## 2026-10-24（続き 2）: 0.5.0 での確かめ直しと、残りの stale の解消

- 0.5.0（2026-10-24 04:05 UTC）が出ていたので、残りの `stale` 28 本をすべて 0.5.0 基準で確かめ直した（動かしたもの、ドキュメントとソースの差分を読んだもの）。`stale` は 0 本。動かさず読んだだけの項目は、各踏み跡と `plays/2026-10-24-0-5-0-recheck.md` に「未確認」と書いた。
- 既知の穴を新版で確かめる `scripts/recheck_known_issues.sh` を追加した（定期実行でも使える）。
- 下書きを 1 件追加（docs/rust.md の依存の書き方。cargo で確認済み。小さく、最初の投稿に向く）。有効な下書きは 6 件。
- 公開ページを terrio-js 0.5.0 に固定し直した。

## 2026-11-04: terrio 0.7.0 での確かめ直し（hfu の「起きて」を受けて）

- 0.5.0 から 0.7.0 まで 11 日あき、**定期実行は毎日動いていたが、そのセッションにリポジトリが入っておらず push が拒否され、更新が届いていなかった**。迂回せず、手元で 0.7.0 を確かめ直して反映した（`plays/2026-11-04-0-7-0-recheck.md`）。定期実行の設定の直し方は `QUESTIONS.md`。
- 直った: 南極点の EPSG:3857、CP932（`.cpg` あり）、docs/rust.md の版。該当する下書き 3 件を取り下げ（obsolete）にした。**この遊びは投稿しない方針だったので、別の人が先に直した**ことになる。有効な下書きは 3 件。
- 動かして 0.7.0 に更新した踏み跡 23 本。確かめ直せていない 21 本は `stale`。
- ライセンスが MIT AND MPL-2.0 に変わったこと（古い版は古い表記）を踏み跡に記録した。

### 2026-11-04（続き）

- 残りの `stale` 21 本を 0.7.0 で確かめ直した。動かせたもの: 概観からの縮小、幾何の GEOS 一致。**動かさず、見出しと CHANGELOG を読んだだけ**のものが多い（各踏み跡に明記）。細部の再読は、必要になったときに行う。
- 新しい踏み跡: `terrio-geometry-provenance-and-clean-room`（幾何の出所の整理）。
- ドキュメントのサイトが **terrio.dev** に移ったため、`AGENTS.md` と `SOURCES.md` を直した。

## 2026-11-05: kcaim 化の検討（hfu の依頼）

- dwg7/kcaim の `CONCEPT.md`（2026-11-04、a9bfc83）を読み、kcai-terrio の木を 1 つの kcaim ファイルにするのがよいかを検討した（`kcaim/ASSESSMENT.md`）。
- **結論（提案。判断は hfu）**: 木（`knowledge/`）を正本に残し、`kcaim/terrio.md` を**蒸留した携帯版として並置**する（案 C）。木の全結合は約 33 万字で携帯に向かず（案 B）、木をやめる案 D は今はしない。
- **試作**: `kcaim/terrio.md`（290 行・48 見出し・受け入れテスト 14 本。結果はすべて `untested`）と、最小の検査 `scripts/check_kcaim.py`（CI にも追加。警告つき）。内容は AI の蒸留で、人の確認は未了。
- 次: 盲検の実行（別のエージェントに、テストの節と結果を除いたコピーを渡す）で効きを見る。同期の手順を決める。

## 2026-11-07: dwg7/kcaim の名前の変更（miso）を確認

- `dwg7/kcaim` の main（8f85cd6）が、呼び名を **miso**（旧称 kcaim / KCAIM）に改める途中（段階 2〜5。`BRAND.md`、`MIGRATION.md`）。形式（CONCEPT）は変わらず、名前だけが変わる。`kcai-*` の名前は変えない方針。
- この木の `kcaim/terrio.md` の `concept-version` を更新し、旧称のままであることを書いた。ファイル名・ディレクトリ名は、hfu の決定まで変えない（`QUESTIONS.md` D3）。
- 新版の確認: terrio は 0.7.0 のまま（PyPI・crates.io、2026-11-07）。定期実行は毎日動いて、新版なしで終わっている（11-06 の実行は 35 秒）。

## 2026-11-07: 正本を miso/terrio.md に移す（hfu の案）

- `dwg7/miso`（旧 `dwg7/kcaim`、2026-11-07 に改名）の CONCEPT・BRAND・MIGRATION を読み、hfu の案どおり、kcai の木（`knowledge/` 46 本）を **`miso/terrio.md` に移植し、これを正本**とした。`knowledge/` は凍結（terrio 0.7.0、2026-11-04 の確認が最後）。消さない。`plays/` と `drafts/upstream/` は続ける。
- `dwg7/miso` の方針（遡らず、新陳代謝で塗り替える）に従い、木は名前・中身を変えない。新しいもの（`miso/terrio.md`、`scripts/check_miso.py`）は miso の名前。`kcai-terrio` の名前は `kcai-*` なので変えない。
- `kcaim/` は `miso/` に改め、`check_kcaim.py` は `check_miso.py` に改めた（11-05 に作ったばかりで、公開した参照は無い）。`AGENTS.md`、README、公開ページ、CI を直した。
- 前の提案（案 C）からの変更理由: hfu が移植と正本化を望み、`dwg7/miso` の方針が「古いものは凍結、新しいものを miso に」であり、木の同期という最大の欠点が、木の凍結で消えるため。残る危うさは `miso/ASSESSMENT.md` §8。
- 定期実行の指示も、正本の移動に合わせて更新した。

## 2026-11-07（続き）: terrio のキャッチアップ

- 新しい版は出ていない（0.7.0）。0.7.0 で動かしていなかった領域を動かして確かめ（GRIB・遠隔 Zarr・OGC API Features・WFS・STAC POST・等高線・SQL・`terrio.dev/web`）、`miso/terrio.md` に反映した。main は 0.7.0 から 55 コミット先で、次の版が出たら確かめる（`plays/2026-11-07-catch-up.md`）。
- 受け入れテストを 21 本にした。

## 2026-11-08: 機能の理解を深める（hfu の問い）

- 「機能への理解を深めていけるか」に対し、機能を**参照実装と、利用者が置き換えたい別の道具の両方**と比べる進め方で、最初に dwg7 の判断に効くタイル生成を掘り下げた（`plays/2026-11-08-tile-generation.md`）。結論: 多角形は tippecanoe・GDAL と一致、密な点の間引きは無い。`miso/terrio.md` の `/assets/processing-and-geometry`、受け入れテスト、`/inventory/feature-depth`（深さの一覧と次の候補）に反映した。

## 2026-11-19: 作業の再開と、terrio 0.8.0・0.9.0 への追随

- 11 日ぶりに再開。terrio は 0.9.0（0.7.0 から 295 コミット）。手元で 0.9.0 の確認を行い、`miso/terrio.md` を更新した（`plays/2026-11-19-0-9-0-catch-up.md`）。
- 変わったこと: **GeoParquet が CLI でも範囲読み込みに**（最初の大きな発見が解消）、**`warp` の既定が GDAL と画素一致しない**（`--grid-invariant false` で一致）、**terrio-js 0.9.0 が大きなラスタ PMTiles で panic**（新しい下書き。最優先）、STAC の資格情報つきアセットの拒否。残る: Zarr の日本語の相対パス、`--dstalpha`、`TILING_SCHEME`、FlatGeobuf の CLI。
- 有効な下書きは 4 件（terrio-js の退行、Zarr の日本語パス、COG の `TILING_SCHEME` と `--dstalpha`、FlatGeobuf）。FlatGeobuf の下書きは、GeoParquet の部分が解決したので、FlatGeobuf だけに絞る注記を付けた。
- 公開ページの terrio-js の固定は 0.7.0 のまま。
- 定期実行は毎日動いているが、リポジトリが環境のソースに入っておらず、push できない状態が続いている（`QUESTIONS.md`）。

## 2026-11-19（続き）: MapLibre での見え方

- terrio・tippecanoe・GDAL のベクタタイルを MapLibre で描いて比べた（`plays/2026-11-19-maplibre-rendering.md`）。多角形と線は同じ見え方、点だけ間引きの差。`miso/terrio.md` の `/assets/processing-and-geometry`、`/open-questions/tile-generation`、`/inventory/feature-depth` に反映した。次の候補は `terrio tile`（ラスタタイル）。

## 2026-11-27: terrio 0.10.0 への追随（hfu の指示、11:00 JST 以降）

- 0.10.0（0.9.0 から 205 コミット）を確認（`plays/2026-11-27-0-10-0-catch-up.md`）。ジオイドが GDAL 3.13.3 と同じ値になった（要 `TERRIO_NETWORK=ON`）、terrio-js の退行は残る。GeoParquet・`warp` の既定の差は 0.9.0 と同じ。
- 作業用ファイルが環境の掃除で消えたので、確認用のスクリプト 3 本を `scripts/` に足した。

### 2026-11-27（続き）: 3 つの候補の実行

- hfu の指示で、`terrio tile`（gdal2tiles と比較）、GRIB・Zarr の値（GDAL と比較）、`viewshed` と `zonal-stats`（GDAL と比較）を実行した（`plays/2026-11-27-raster-tiles.md`、`plays/2026-11-27-grib-zarr-viewshed-zonal.md`）。値は一致、`terrio tile` は最大ズームが一致で低ズームに小さな差、Zarr は行の向きが違う。`miso/terrio.md` の `/assets/raster-tiles`、`/assets/cloud-native-reads`、`/assets/processing-and-geometry`、受け入れテスト（24 本に）、`/inventory/feature-depth` に反映した。

## 2026-11-27: ブランチを main に一本化（hfu の指示）

- 作業は `main` だけで行う。環境が用意した作業ブランチ `claude/amazing-pasteur-ggf46d` は、`main` と同じ内容（`main` にない独自のコミットは 0 件）だったので、ローカルのブランチを削除し、`main` に切り替えた。
- **リモートのブランチ `claude/amazing-pasteur-ggf46d` は、まだ残っている**: この環境の git プロキシが、ブランチの削除の push を拒否する（`git push origin --delete` が切断される。迂回しない）。hfu が GitHub の画面（Branches）から削除する。削除しても、`main` の内容は変わらない。

### 2026-11-27（続き 2）: 等高線と SQL の空間関数

- 等高線は `gdal_contour` と完全一致、SQL の空間関数は SpatiaLite と 1e-9 以内で一致。`ST_GeomFromText` と、リテラルの幾何を取る `ST_Intersects` は未対応（`plays/2026-11-27-contour-and-sql.md`）。`miso/terrio.md` に反映（受け入れテスト 25 本）。

### 2026-11-27（続き 3）: 点群フィルタ

- 点群フィルタ 7 種が PDAL と一致。`filter crop` の箱は `--crop-bounds`、追加の次元の名前の違いを記録した（`plays/2026-11-27-pointcloud-filters.md`）。受け入れテスト 26 本。

### 2026-11-27（続き 4）: 点群フィルタの残り

- 点群フィルタ 21 種を PDAL と比べるスクリプトを作り、すべて一致（前回の 7 種と合わせて 28 種）。`zsmooth` は未比較（`plays/2026-11-27-pointcloud-filters-21.md`）。

## 2026-11-27: 引き継ぎのための整理（コンテキストの圧縮の前）

- `AGENTS.md` に「再開の手順」（環境の作り方、比較用の GDAL・PDAL、確認用のスクリプト、終わりの手順）を足した。`QUESTIONS.md` を現状に合わせて書き直した（A: reviewed、版つきの束、盲検。B: 定期実行、移行表、下書きの投稿）。`miso/terrio.md` の `/inventory/next-actions` と、動かしていない領域の一覧を更新した。
- 現状: terrio 0.10.0 まで追随済み。`miso/terrio.md` は約 600 行・受け入れテスト 26 本。GDAL・PDAL・tippecanoe との比較で、dwg7 の工程に関わる範囲は一致（例外は `warp` の既定、`terrio tile` の低ズーム、Zarr の行の向き、点のタイルの間引きがない）。terrio-js の退行と Zarr の日本語パスなどが残る。ブランチは `main` のみ。

## 2026-12-18: terrio 0.14.2 への追随（再開後の最初の作業）

- 0.10.0 から 6 版（0.11.0〜0.14.2）進んでいたので、OGC API の比較より追随を優先した（`plays/2026-12-18-0-14-2-catch-up.md`）。`opengeos/terrio` は読み取りだけの浅いクローンで CHANGELOG を読んだ（投稿・PR はしていない）。
- 直った: 日本語の相対パスの panic、`warp --dstalpha`、FlatGeobuf の CLI の範囲読み込み。残る: terrio-js の大きなラスタ PMTiles の panic（最優先の下書き）、`TILING_SCHEME`（警告つきで未対応）。上流の下書き 2 件（Zarr、FlatGeobuf）は不要（`obsolete`）にした。
- 画素 19 項目・点群 21 種は 0.10.0 と同じ結果。0.11〜0.14 の新機能の大半は未確認。次の候補は、公式ノートブック・MCP・GeoParquet・Zarr/GRIB の再実行と、OGC API Features・WFS の比較。

## 2026-12-26: リポジトリを miso-terrio に改称（hfu の決定）

- `dwg7/kcai-terrio` を `dwg7/miso-terrio` に改称する。2026-11-07 の「名前は変えない」を改める（`dwg7/miso` の「`kcai-*` は変えない」の例外）。
- GitHub 上の改名は hfu が行う（この環境のプロキシは、リポジトリ設定の変更を拒否する）。`README.md`・`AGENTS.md`・`QUESTIONS.md`・`miso/terrio.md`・`scripts/` の名前と、定期実行の指示を直した。`docs/index.html` の URL は、先に直すとリンクが切れるので、改名の後に直す。
- 過去の記録（`knowledge/`、`plays/`、この文書、`miso/ASSESSMENT.md`）は旧名のまま残す。GitHub の旧 URL は転送されるが、**GitHub Pages の旧 URL（`https://dwg7.unopengis.org/kcai-terrio/`）は転送されない**。新しい URL は `https://dwg7.unopengis.org/miso-terrio/`。
- （追記）hfu が GitHub 上の改名を済ませた。`docs/index.html` の URL と `README.md` の注記を直した。

## 2026-12-26: 定期実行を、週 1 回・専用セッション方式に変更

- hfu の指示（確実に実行されるように、頻度も見直す）。毎日の実行は、毎回新しいセッションで、リポジトリが割り当てられず、push できなかった（2026-12-25 の実行も、0.15.0 の確認を終えたが push で拒否された）。
- `dwg7/miso-terrio` を割り当てたセッション「miso-terrio 定期追随」を作り、毎週月曜 7:23 JST に起こす。最初に push の可否を確かめ、駄目なら重い作業をせずに報告する。
- 頻度の根拠: terrio-js の公開は 10 月に 10 回以上、11 月は 5 回、12 月は 19 日までに 8 回で、数日おき。週 1 回なら、数版をまとめて追える。旧い毎日の定期実行は停止した（削除はしていない）。

## 2026-12-26: terrio 0.15.0 への追随（週 1 回の定期実行の初回）

- 専用セッションから `main` に push できることを確かめた（`QUESTIONS.md` の 4 は解決）。
- 0.14.2 から 0.15.0 は、確かめた範囲で退行なし（`plays/2026-12-26-0-15-0-catch-up.md`）。残るのは terrio-js の大きなラスタ PMTiles の panic、`warp` の既定、COG の `TILING_SCHEME`。公開ページ（`docs/`）の terrio-js は 0.7.0 に固定したままにする（0.15.0 でも 1 つの試料が動かないため）。
- 候補に挙げていた OGC API Features・WFS の値を GDAL と比べた。一致。壊れた GML では、GDAL は止まり、terrio は警告なしで読み進める。
- 上流の下書き 2 件を 0.15.0 の結果で更新した。`TILING_SCHEME` の下書きは、解決した `--dstalpha` を外して要望だけに書き直した（元の文は git の履歴にある）。
- 受け入れテストのうち、「範囲外の新しい版」の質問を 0.8 から 0.16 に改めた（0.8〜0.15 は範囲内になったため）。
