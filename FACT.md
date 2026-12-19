# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
r=list(csv.DictReader(open('data/canada-unemployment-by-province.csv'))); u=lambda x:float(x['unemployment_rate'])
S=lambda a:{x['month']:u(x) for x in r if x['area']==a}
ca,q,o,nl=S('Canada'),S('Quebec'),S('Ontario'),S('Newfoundland and Labrador'); ms=sorted(ca)
print('first ON>CA:',[m for m in ms if o[m]>ca[m]][0],'; last ON<=CA:',[m for m in ms if o[m]<=ca[m]][-1])
print('QC>CA share 1976-2019:',sum(q[m]>ca[m] for m in ms if m<'2020')/sum(m<'2020' for m in ms),'; last QC>=CA:',[m for m in ms if q[m]>=ca[m]][-1])
print('CA max',max(ca,key=ca.get),max(ca.values()),'min',min(ca,key=ca.get),min(ca.values()),'1982-12',ca['1982-12'],'1992-11',ca['1992-11'])
print('NL max',max(nl,key=nl.get),max(nl.values()))
print([(x['area'],x['unemployment_rate']) for x in r if x['month']==ms[-1]])
PY
```

Expected: Ontario first above Canada in 2005-05 (tied at 11.6 in 1992-09); last month Ontario <= Canada 2023-04 (so above since May 2023). Quebec above Canada in 90% of months 1976-2019; last Quebec >= Canada 2020-05 (below since June 2020). Canada max 2020-05 14.2, min 2022-07 4.8; 1982-12 13.1; 1992-11 12.1. NL max 1984-09 22.7; NL highest province in all but 7 months. Nov 2026: Canada 6.4, Ontario 7.2, Quebec 5.3, NL 9.1, Manitoba 4.6 (lowest). PEI labour force 104.5 thousand.
