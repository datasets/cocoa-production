# Fact sheet (excluded from DataHub sync)
Print everything below with one paste, from the dataset folder:

```
python3 - <<'E'
import csv
L=lambda n:list(csv.DictReader(open('data/'+n)))
R=L('countries.csv'); S={r['iso3']:r for r in L('summary.csv')}; w={int(r['year']):float(r['production_tonnes']) for r in L('regions.csv') if r['region']=='World'}
P={}; Yd={}; F={}
for r in R:
    k=(r['iso3'],int(r['year']))
    if r['production_tonnes']: P.setdefault(k[0],{})[k[1]]=float(r['production_tonnes']); F[k]=r['status']
    if r['yield_kg_per_ha']: Yd[k]=float(r['yield_kg_per_ha'])/1000
rank=lambda c,y:1+sum(v.get(y,0)>P[c][y] for v in P.values())
g=P['GHA']; print('Ghana',{y:(g[y],F['GHA',y]) for y in (2003,2011,2014,2015,2016,2020,2021,2022,2023,2024)},'; largest',max((v,y) for y,v in g.items()),'; last year at or below 2024:',max(y for y in g if y<2024 and g[y]<=g[2024]),'; smallest',min((v,y) for y,v in g.items()))
print('Ghana 2021-24: fall',g[2021]-g[2024],'%',round(100*(1-g[2024]/g[2021]),1),'; world',w[2021],w[2024],'fall',w[2021]-w[2024],'; largest falls',sorted((round(v[2024]-v[2021]),c) for c,v in P.items() if 2021 in v and 2024 in v)[:3])
c=P['CIV']; print('Ivory Coast 2022, 2024',c[2022],c[2024],'; share %',S['CIV']['share_of_world_percent'],'; first every year since 1977:',all(rank('CIV',y)==1 for y in range(1977,2025)),'; Ghana first 1961-1976:',all(rank('GHA',y)==1 for y in range(1961,1977)))
e=P['ECU']; print('Ecuador 2010, 2024',e[2010],e[2024],round(e[2024]/e[2010],2),'; ranks',{y:rank('ECU',y) for y in range(2016,2025)},'; yield',Yd['ECU',2010],Yd['ECU',2024])
print('Malaysia 1990, 2024',P['MYS'][1990],P['MYS'][2024],'; rank 1990',rank('MYS',1990),'; peak',max((v,y) for y,v in P['MYS'].items()))
print('Top 10, 2024',[(r['country'],r['production_tonnes'],r['share_of_world_percent'],r['status']) for r in list(S.values())[:10]])
E
```

Printed on 23 December 2026:

```
Ghana {2003: (497000.0, 'external'), 2011: (700020.0, 'official'), 2014: (858720.0, 'official'), 2015: (858720.0, 'official'), 2016: (858720.0, 'external'), 2020: (800000.0, 'official'), 2021: (1047385.0, 'official'), 2022: (683300.0, 'external'), 2023: (653700.0, 'external'), 2024: (530000.0, 'external')} ; largest (1047385.0, 2021) ; last year at or below 2024: 2003 ; smallest (166700.0, 1984)
Ghana 2021-24: fall 517385.0 % 49.4 ; world 5771232.95 5233245.33 fall 537987.6200000001 ; largest falls [(-517385, 'GHA'), (-338017, 'CIV'), (-17910, 'IDN')]
Ivory Coast 2022, 2024 2358991.0 1890442.0 ; share % 36.12 ; first every year since 1977: True ; Ghana first 1961-1976: True
Ecuador 2010, 2024 132099.0 403698.83 3.06 ; ranks {2016: 7, 2017: 7, 2018: 7, 2019: 5, 2020: 5, 2021: 5, 2022: 4, 2023: 4, 2024: 4} ; yield 0.3669 0.7454
Malaysia 1990, 2024 247000.0 445.0 ; rank 1990 4 ; peak (247000.0, 1990)
Top 10, 2024 [("Côte d'Ivoire", '1890442', '36.12', 'official'), ('Indonesia', '632702', '12.09', 'official'), ('Ghana', '530000', '10.13', 'external'), ('Ecuador', '403698.83', '7.71', 'official'), ('Nigeria', '350000', '6.69', 'external'), ('Cameroon', '320000', '6.11', 'external'), ('Brazil', '297509', '5.68', 'official'), ('Peru', '157252.5', '3.00', 'official'), ('Sierra Leone', '93749.6', '1.79', 'official'), ('Colombia', '67678', '1.29', 'official')]
```

Not from the data:

- International Cocoa Organization (ICCO), thousand tonnes by season. Ghana: 2020/21 1,047 and 2021/22 683 (Quarterly Bulletin XLIX no. 2); 2022/23 654 and 2023/24 530 (LI no. 1, 28 February 2025); 2023/24 cut to 449 (LI no. 2, 30 May 2025). Same May bulletin, 2023/24: Ivory Coast 1,674, Ecuador 419, Indonesia 180, world 4,368. In February 2026 ICCO had the world at 4,362 for 2023/24 and 4,728 for 2024/25.
- Ghana's cocoa board (Cocobod): 1,045,500 tonnes in 2020/21, "breaking the 10-year-old record of 1,024,526mt set in the 2010/2011 crop year", https://cocobod.gh/news/chief-executives-cocoa-day-message .
- Smuggling: "Conservatively, I will say we lost 160,000 tonnes", a Cocobod director to Reuters, September 2024.
- US Department of Agriculture, Accra, report GH2025-0048 (copy at agriexchange.apeda.gov.in): Ghana 683,269 tonnes in 2021/22, 655,808 in 2022/23, 530,873 in 2023/24.
- 2026/27: Cocobod expects a fall of at least 16%, Reuters via SABC News, 30 July 2026.
- 2025/26: about 771,000 tonnes, Reuters, 23 September 2026. Two sentences of the report were readable; the figure is not in FAO's data.
