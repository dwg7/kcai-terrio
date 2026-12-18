#!/usr/bin/env python3
"""drafts/upstream/ の下書きから、状態の一覧と、GitHub の「新しい issue」リンクを作る。

使い方: python3 scripts/upstream_index.py > drafts/upstream/README.md
投稿は hfu が確認して行う（AGENTS.md）。リンクはタイトルと本文を埋めた新規 issue の画面を開くだけで、投稿はしない。
標準ライブラリのみ。
"""
import re
import sys
from pathlib import Path
from urllib.parse import quote

REPO = "opengeos/terrio"
D = Path(__file__).resolve().parent.parent / "drafts" / "upstream"
# ファイル名 -> (状態, 補足)。状態: posted / obsolete / ready
STATUS = {
    "2026-10-21-geojson-panic-on-multibyte-strings.md": ("posted", "hfu が #159 として投稿。作者が #161（baf4768）で修正。0.4.0 の配布版に入った（0.4.2 で確認）"),
    "2026-10-21-comment-on-159-csv-same-code.md": ("obsolete", "CSV も #161 で直ったので不要"),
    "2026-10-21-zarr-parse-name-panic-on-multibyte-path.md": ("obsolete", "不要。0.14.2 で直った（日本語の相対パスで通る。0.10.0 までは panic）"),
    "2026-10-21-shapefile-cp932-not-decoded.md": ("obsolete", "取り下げ。0.7.0 で .cpg=CP932 の属性を読めるようになった（#406）"),
    "2026-10-21-jgd2011-geoid-heights-unchanged.md": ("obsolete", "取り下げ。2 次元の EPSG:6668 を使った誤り。3 次元の 6667 なら適用される（GDAL とも一致）"),
    "2026-10-21-web-mercator-fails-at-south-pole.md": ("obsolete", "取り下げ。0.7.0 で直った（GDAL と同じ値）"),
    "2026-10-21-translate-ot-int16-leaves-out-of-range-nodata.md": ("obsolete", "取り下げ。GDAL 3.13.3 は terrio と同じく範囲外の nodata を残す（3.8.4 だけ丸める）"),
    "2026-10-21-cog-tiling-scheme-ignored-and-dstalpha.md": ("ready", "要望（GDAL 3.8.4・3.13.3 と比較済み）。**0.14.2 では `--dstalpha` は入り、`TILING_SCHEME` は警告が出る**。残りは `TILING_SCHEME` の対応の要望だけ（書き直してから投稿）"),
    "2026-10-24-rust-docs-dependency-version-does-not-resolve.md": ("obsolete", "取り下げ。0.7.0 で docs/rust.md が直った"),
    "2026-11-19-terrio-js-openurl-large-raster-pmtiles-panics.md": ("ready", "terrio-js 0.9.0 の退行: 大きなラスタの PMTiles（30 GB）の openUrl が capacity overflow で panic。0.7.0・0.8.0 は開く。CLI は影響なし。再現手順つき。**最優先**"),
    "2026-10-21-cli-range-reads-for-flatgeobuf-and-geoparquet.md": ("obsolete", "不要。GeoParquet は 0.9.0、FlatGeobuf は 0.14.0 で、CLI も範囲読み込みになった（0.14.2 で確認）"),
}
LIMIT = 7000  # GitHub の URL 長の実用的な上限の目安（超えたら貼り付けで投稿）


def split(text):
    m = re.search(r"^\*\*Title:\*\*\s*(.+)$", text, re.M)
    title = m.group(1).strip() if m else ""
    body = text[m.end():].lstrip("\n") if m else text
    return title, body.rstrip() + "\n"


def main():
    out = ["# 上流（opengeos/terrio）への報告の下書き", "",
           "投稿は **hfu が確認して行う**（`AGENTS.md`）。このファイルは `scripts/upstream_index.py` で作る。",
           "リンクは、タイトルと本文を埋めた「新しい issue」の画面を開く（開くだけで、投稿はされない）。URL が長すぎるものは、下書きの本文を貼り付ける。", "",
           "| 状態 | 下書き | タイトル | 補足 | 投稿用 |", "|---|---|---|---|---|"]
    for name, (st, note) in STATUS.items():
        p = D / name
        title, body = split(p.read_text(encoding="utf-8"))
        link = ""
        if st == "ready":
            url = f"https://github.com/{REPO}/issues/new?title={quote(title)}&body={quote(body)}"
            link = f"[新しい issue]({url})" if len(url) <= LIMIT else f"（長いので貼り付け: [空の issue](https://github.com/{REPO}/issues/new)）"
        out.append(f"| {st} | [{name}]({name}) | {title} | {note} | {link} |")
    out += ["", "状態: `posted` 投稿済み、`ready` 投稿待ち、`obsolete` 不要になった。",
            "投稿したら、`STATUS` の状態と補足（issue 番号）を直して、このファイルを作り直す。", ""]
    sys.stdout.write("\n".join(out))


if __name__ == "__main__":
    main()
