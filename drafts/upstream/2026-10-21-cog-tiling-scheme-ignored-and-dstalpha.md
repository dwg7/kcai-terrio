# Draft request for opengeos/terrio (not posted; hfu will review and post)

**Title:** Request: support `TILING_SCHEME=GoogleMapsCompatible` in the COG driver

Hello, and thank you for terrio. I am replacing a GDAL pipeline that makes web-map-friendly COGs. One small gap remains for me, so I write it as a request. I am not sure whether it is planned.

## Version

terrio 0.15.0 (PyPI wheel, Linux x86_64), compared with GDAL 3.13.4 (conda-forge).

## What happens

`w3857.tif` is a small raster in EPSG:3857 (a 512x512 window of a Sentinel-2 band, warped).

```sh
terrio convert w3857.tif cog.tif -f COG --co TILING_SCHEME=GoogleMapsCompatible
# terrio: warning: driver COG does not support creation option TILING_SCHEME
terrio info cog.tif        # Pixel size: (12.32..., -12.32...), the same as the source

gdal_translate -of COG -co TILING_SCHEME=GoogleMapsCompatible w3857.tif g.tif
gdalinfo g.tif             # Pixel Size = (9.554628535647032,-9.554628535647032), a zoom level of the Web Mercator grid
```

The warning is clear, thank you. (Older versions ignored the option silently.)

## Request

GDAL's COG driver aligns the output to the Web Mercator tile grid, so each internal tile is one web map tile. It would help to have the same in terrio, even with `GoogleMapsCompatible` only.

Thank you for your work. I hope this is useful.
