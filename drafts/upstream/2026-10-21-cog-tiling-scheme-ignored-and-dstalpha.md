# Draft question/request for opengeos/terrio (not posted; hfu will review and post)

**Title:** COG creation option `TILING_SCHEME=GoogleMapsCompatible` is silently ignored (and `warp` has no `--dstalpha`)

Hello, and thank you for terrio. I am replacing a GDAL pipeline that makes web-map-friendly COGs, and I found two small gaps. I am not sure whether they are planned, so I write them as a question.

## Version

terrio 0.3.2 (PyPI wheel, Linux x86_64) and main at `6779102` (2026-10-21, built from source). Both behave the same.

**Rechecked 2026-12-18 (0.14.2):** `warp --dstalpha` exists since 0.12.0 and matches `gdalwarp -dstalpha -r bilinear` (GDAL 3.13.4) pixel for pixel with `--grid-invariant false` (2 bands, 520x522). `TILING_SCHEME` is still not supported, but terrio now prints `warning: driver COG does not support creation option TILING_SCHEME` (pixel size stays 12.33 m; GDAL gives 9.55 m). So only part 1 remains, and only as a request for support; the silent ignore is gone.

**Rechecked 2026-11-27 (0.10.0):** terrio 0.10.0 (PyPI wheel): `TILING_SCHEME` is still ignored (12.32 m) and `warp` still has no `--dstalpha`.

**Rechecked 2026-11-04 (0.7.0):** terrio 0.7.0 (PyPI wheel): `TILING_SCHEME` is still ignored (12.32 m) and `warp` still has no `--dstalpha`.

**Rechecked 2026-10-24 (0.5.0):** terrio 0.5.0 (PyPI wheel): `warp` still has no `--dstalpha` (`TILING_SCHEME` was last checked on 0.4.2).

**Rechecked 2026-10-24 (0.4.2):** terrio 0.4.2 (PyPI wheel): `TILING_SCHEME` is still ignored (12.32 m) and `warp` still has no `--dstalpha`.

## 1. `TILING_SCHEME` is ignored without a message

```sh
terrio warp --t-srs EPSG:3857 B04.tif w3857.tif -r bilinear
terrio convert w3857.tif cog.tif -f COG --co TILING_SCHEME=GoogleMapsCompatible
terrio info cog.tif    # Pixel size: (12.32192258630899, -12.32192258630899), 1 overview
```

Checked with GDAL 3.8.4 (Ubuntu apt) and GDAL 3.13.3 (conda-forge; pixel size 9.5546 m) on the same input: the COG driver with `TILING_SCHEME=GoogleMapsCompatible` gives pixel size 9.5546 m aligned to a 1024x1024 tile grid, and `gdalwarp -dstalpha` writes a 2-band file with alpha.

GDAL's COG driver would reproject/align to the Web Mercator tile grid (pixel size from a zoom level, and `ZOOM_LEVEL_STRATEGY`, `ALIGNED_LEVELS`). terrio accepts the option and writes a normal COG with the source pixel size.
It would help to either support it or print a warning/error for unsupported COG creation options, because the result looks valid.

## 2. `warp` has no `--dstalpha`

```sh
terrio warp --t-srs EPSG:3857 B04.tif wa.tif --dstalpha
# error: unexpected argument '--dstalpha' found
```

`gdalwarp -dstalpha` is common when reprojecting to Web Mercator (the area outside the source becomes transparent).

Thank you for your work. I hope this is useful.
