"""Rebuild the district table from archived source excerpts."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
KEY = ['State','District']

def require(ok, reason):
    if not ok:
        raise ValueError(reason)

def load(name, key):
    table = pd.read_csv(ROOT/'data/raw'/f'{name}.csv')
    for col in table.select_dtypes(include=['object','string']):
        table[col] = table[col].str.strip()
    require(not table.duplicated(key).any(), f'Duplicate key in {name}')
    require(not table[key].isna().any().any(), f'Null key in {name}')
    return table

def groups(x):
    """Four Euclidean clusters. Resolve local minima with 64 starts."""
    rng = np.random.default_rng(17)
    best = np.inf
    for _ in range(64):
        centers = x[rng.choice(len(x),4,replace=False)]
        for step in range(150):
            labels = ((x[:,None,:]-centers)**2).sum(axis=2).argmin(axis=1)
            if len(set(labels)) != 4:
                break
            means = np.stack([x[labels==i].mean(0) for i in range(4)])
            if np.allclose(means,centers):
                cost = ((x-means[labels])**2).sum()
                if cost < best:
                    best, result = cost, labels.copy()
                break
            centers = means
    require(np.isfinite(best),'K-means failed')
    return result

def build():
    water = load('groundwater', KEY)
    climate = load('imd',['State','Station'])
    power = load('cea',['State'])
    markets = load('locations',['City','Operator'])
    require(markets.Source.str.startswith('https://').all(),'Missing evidence')
    climate['District'] = climate.Station.replace({'Bengaluru':'Bengaluru (Urban)',
        'Yavatmal':'Yawatmal','Kozhikode':'Kozhikkode','Mysore':'Mysuru','Tiruchirapalli':'Tiruchirappalli'})
    d = water.merge(climate,on=KEY,how='outer',indicator=True,validate='1:1')
    unmatched = d.loc[d._merge!='both',KEY]
    require(unmatched.empty, unmatched.to_dict('records'))
    require(np.allclose(power.Total,power.Thermal+power.Nuclear+power.Renewable,atol=.02),'MW total')
    require(np.allclose(power.Renewable,power.Hydro+power.OtherRE,atol=.02),'Renewable sum')
    d = d.drop(columns='_merge').merge(power,on='State',how='left',validate='m:1')
    d.Stage = pd.to_numeric(d.Stage.replace('Saline',np.nan))
    missing = {k:sorted(d.loc[d[k].isna(),'District']) for k in d if d[k].isna().any()}
    require(missing=={'Stage':['Nagapattinam'],'RH':['Madurai']},missing)
    audit = load('cgwb_check',KEY).merge(d[KEY+['Stage']],on=KEY,validate='1:1')
    require(len(audit)==35 and np.allclose(audit.Extraction/audit.Extractable*100,audit.Stage,atol=.02),'CGWB ratio')
    d = d.dropna().sort_values(KEY).reset_index(drop=True)
    d['Lat'] = d.LatD+d.LatM/60
    d['Lon'] = d.LonD+d.LonM/60
    require(d.Lat.between(8,30).all() and d.Lon.between(69,83).all() and
        d.RH.between(0,100).all() and d.Stage.ge(0).all(),'Range error')
    d['Market'] = np.where(d.Station.isin(markets.City),'STT market listed','Unknown')
    for k,target in [('Stage','Water'),('Tmax','Heat')]:
        d[target] = 100*(d[k].max()-d[k])/(d[k].max()-d[k].min())
    d['Power'] = 100*d.Renewable/d.Total
    x = d[['Water','Heat','Power']].to_numpy()
    require(((x>=0)&(x<=100.0001)).all(),'Invalid components')
    d['Score'] = x @ [.50,.30,.20]
    d['Position'] = d.Score.rank(method='first',ascending=False).astype(int)
    trials = np.random.default_rng(42).dirichlet([1,1,1],1000) @ x.T
    ranks = (-trials).argsort(kind='stable').argsort()
    d['TopTenPct'] = (ranks<10).sum(0)/10
    d['WinsPct'] = (ranks==0).sum(0)/10
    require(np.isclose(d.TopTenPct.sum(),1000) and np.isclose(d.WinsPct.sum(),100),'Trials')
    clusters = groups(x)
    stage = d.Stage.groupby(clusters).transform('mean')
    temp = d.Tmax.groupby(clusters).transform('mean')
    d['Risk'] = np.select([stage>=150,temp<31,temp>=33],['Extreme extraction','Cooler / higher renewable share','Hot / moderate extraction'],default='Lower extraction / lower renewable share')
    require(d.Risk.nunique()==4,'Review cluster labels')
    final = d.drop(columns=['LatD','LatM','LonD','LonM']).sort_values('Position')
    target = ROOT/'data/final/districts.csv'
    target.parent.mkdir(exist_ok=True)
    content = final.to_csv(index=False,float_format='%.8f',lineterminator='\n')
    if not target.exists() or target.read_text()!=content:
        target.write_text(content,encoding='utf8')
    print(len(final),'districts. Exclusions',missing)
    print(final[['District','Score','TopTenPct','WinsPct']].head(3).round(2))
    return final

if __name__=='__main__':
    build()
