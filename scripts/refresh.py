"""Build a complete numeric overlay from public bulk files. No API or third-party packages."""
import csv, datetime as dt, gzip, io, json, re, sys
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import quote
from decimal import Decimal

WPP = 'https://population.un.org/wpp/assets/Excel%20Files/1_Indicator%20(Standard)/CSV_FILES/WPP2024_Demographic_Indicators_Medium.csv.gz'
INDEX = 'https://data.un.org/Default.aspx'
ROOT = Path(__file__).resolve().parents[1]
today = dt.datetime.now(dt.timezone.utc).date()

def get(url):
    with urlopen(url, timeout=100) as res:
        data = res.read(42000001)
    if len(data)>42000000:
        raise ValueError('Unexpected file size')
    return data

def build(atlas, archive, index, download):
    ids = {c['iso3']:c for c in atlas}
    numeric = {int(c['isoNumeric']):c['iso3'] for c in atlas}
    if len(atlas)!=197 or len(ids)!=197 or len(numeric)!=197:
        raise ValueError('Check country identifiers')
    years=range(2026,max(2031,today.year+4))
    rows={code:{} for code in ids}
    with gzip.open(io.BytesIO(archive),'rt',encoding='utf-8-sig') as f:
        for r in csv.DictReader(f):
            k=r['ISO3_code']
            if k not in ids or int(r['Time']) not in years or r['Variant']!='Medium':
                continue
            year=r['Time']
            pop=int(Decimal(r['TPopulation1July'])*1000)
            density, life, age = (round(float(r[key]),2) for key in ['PopDensity','LEx','MedianAgePop'])
            if (r['ISO2_code']!=ids[k]['iso2'] or year in rows[k] or not 0<pop<2e9
                or not 0<density<1e5 or not 20<life<110 or not 5<age<85):
                raise ValueError(k+' '+year)
            rows[k][year]=[pop,density,life,age]
    for y in map(str,years):
        ordered=sorted(rows,key=lambda code:-rows[code][y][0])
        for rank,k in enumerate(ordered,1):
            rows[k][y].append(rank)
    files=re.findall(r'_Docs/SYB/CSV/SYB\d+_230_\d+_GDP and GDP Per Capita\.csv',index)
    url='https://data.un.org/'+quote(max(files))
    gdp={}
    for r in csv.reader(io.StringIO(download(url).decode('latin-1'))):
        if len(r)<5 or not r[0].isdigit() or int(r[0]) not in numeric:continue
        if r[3]!='GDP in current prices (millions of US dollars)':continue
        k=numeric[int(r[0])]
        if k in ('XKX','TWN'):continue
        yr=int(r[2])
        if yr<2019:continue
        value=float(r[4].replace(',',''))
        if not 0<value<1e8 or yr>today.year:raise ValueError(k)
        if yr>gdp.get(k,[0])[0]:gdp[k]=[yr,value]
    if len(gdp)<180:raise ValueError('Incomplete GDP data')
    return dict(checked=str(today),wpp=WPP,gdpSource=url,series=rows,gdp=gdp)

if __name__=='__main__':
    atlas=json.loads((ROOT/'countries.json').read_text())
    if len(sys.argv)==4:
        data=build(atlas,Path(sys.argv[1]).read_bytes(),Path(sys.argv[2]).read_text(),lambda _:Path(sys.argv[3]).read_bytes())
    else:
        data=build(atlas,get(WPP),get(INDEX).decode(),get)
    target=ROOT/'indicators.json'
    if target.exists():
        old=json.loads(target.read_text())
        for k,v in old['gdp'].items():
            if data['gdp'][k][0]<v[0]:raise ValueError('GDP regression '+k)
        for k,series in old['series'].items():
            for year,v in series.items():
                if abs(data['series'][k][year][0]/v[0]-1)>.05:raise ValueError('Review large revision '+k)
    temp=target.with_suffix('.tmp')
    temp.write_text(json.dumps(data,sort_keys=True,separators=(',',':'))+'\n')
    temp.replace(target)
    print(len(data['series']),'population series,',len(data['gdp']),'GDP records')
