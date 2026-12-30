from pathlib import Path
import pandas as pd
import numpy as np
p=Path(__file__).resolve().parent
d=pd.read_csv(p/'data/final/districts.csv')
assert d.shape==(51,23) and d.State.nunique()==6 and not d.isna().any().any()
assert not d.duplicated(['State','District']).any()
assert np.allclose(d.Score,.5*d.Water+.3*d.Heat+.2*d.Power)
assert d.Score.is_monotonic_decreasing and d.Risk.nunique()==4
assert np.isclose(d.WinsPct.sum(),100) and np.isclose(d.TopTenPct.sum(),1000)
assert d.District.iloc[:2].tolist()==['Hassan','Mysuru']
assert (d.Stage>100).sum()==14
assert 'DATA_HERE' not in (p/'Dashboard.html').read_text(encoding='utf8')
print('Verified 51 scores, coverage, ranks, clusters and sensitivity totals.')
