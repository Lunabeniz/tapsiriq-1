# Həftə 1 Hesabat — ID 2026201240, n = 819 560 sətir

## (a) Ən səmərəli format
Ölçmələrimə görə [format] ən səmərəlidir: ölçüsü [X] MB ([CSV: Y MB]),
tam oxunma [a] s, yalnız amount sütunu [b] s.
Parquet sütun-orientli olduğundan yalnız bir sütun oxunanda [cəmi sətirin
hissəsi] oxunur; JSON Lines-də bu mümkün deyil, çünki hər sətir ayrılırsa
parse olunmalıdır.

## (b) Vergüllü store dəyəri CSV-də
"Bakı, Nərimanov" dəyəri Python csv modulu tərəfindən dırnaq içində yazılır:
"Bakı, Nərimanov". Düzgün CSV parseri dırnaqlanmış sahəni tək sahə kimi
oxuyur, ona görə sütunlar sürüşmür. Sadə split(",") bunu pozardı — bu, sətir
sayının düzgün olmasına baxmayaraq məlumatın korlanmasının klassik səbəbidir.
[Öz head nəticənizlə dırnaqlanmış sətri göstərin.]

## (c) Çevriləməyən sətirlər
N = [ölç] sətirdə (~0.3%) amount "12,34" formatında idi — float() bunu
rədd edir, çünki vergül onluq ayırıcı deyil. Həll: vergülü nöqtə ilə əvəz
edib dəyəri daxil etdim (alternativ — atmaq — ümumi cəmi ~[0.3]% azaldırdı).
Bununla nəticə dəyişmədi: cəmi toplusu tam hesablandı.

git add .gitignore requirements.txt && git commit -m "chore: mühit, .gitignore, requirements"
git add gen_w1.py docs/data_stats.md && git commit -m "feat: generator işə salındı, sətir sayı və ölçü sənədləşdirildi"
git add src/agg_stream.py && git commit -m "feat: saf Python generatorla aqreqasiya + tracemalloc"
git add src/convert.py src/benchmark.py && git commit -m "feat: JSONL/Parquet dönüşümü və benchmark cədvəli"
git add src/agg_pandas.py src/agg_duck.py && git commit -m "feat: pandas chunksize və DuckDB müqayisəsi"
git add REPORT.md DECISIONS.md AI_USAGE.md && git commit -m "docs: hesabat və qərar jurnalı"
