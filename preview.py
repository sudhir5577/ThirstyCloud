import csv,json
from pathlib import Path
p=Path(__file__).resolve().parent
rows=list(csv.DictReader((p/'data/final/districts.csv').open()))
for row in rows:
    for key in ('Stage','RH','Tmax','TopTenPct','WinsPct'):
        row[key] = format(float(row[key]),'.6g')
(p/'Dashboard.html').write_text((p/'layout.html').read_text(encoding='utf8').replace('DATA_HERE',json.dumps(rows)),encoding='utf8')
