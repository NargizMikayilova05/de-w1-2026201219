# DECISIONS

1. CSV formatını ilkin məlumat mənbəyi kimi saxladım.
2. Parquet Snappy və Zstd formatlarını sıxılma baxımından müqayisə etdim.
3. Böyük faylı emal etmək üçün Pandas chunksize və DuckDB üsullarını seçdim.