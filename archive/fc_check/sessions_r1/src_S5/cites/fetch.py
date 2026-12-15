import json, urllib.request, urllib.parse, sys
def get(u):
    req = urllib.request.Request(u, headers={'User-Agent': 'fc-check/1.0 (mailto:none@example.com)'})
    return urllib.request.urlopen(req, timeout=60).read()
dois = {'lenzi':'10.1109/TBME.2012.2198821','farrell':'10.1109/TNSRE.2007.891391','smith':'10.1109/TNSRE.2010.2100828',
 'solnik':'10.1007/s00421-010-1521-8','li':'10.1007/s10439-007-9320-z','kaiser':'10.1109/ICASSP.1990.115702',
 'staude2001':'10.1155/S1110865701000191','staudewolf':'10.1016/s1350-4533(99)00067-3','bonato':'10.1109/10.661154',
 'tenan':'10.1371/journal.pone.0177312','carvalho':'10.1186/s12984-023-01268-8','hodges':'10.1016/s0013-4694(96)95190-5',
 'page':'10.1093/biomet/41.1-2.100','lorden':'10.1214/aoms/1177693055','moustakides':'10.1214/aos/1176350164'}
out = {}
for k, d in dois.items():
    r = {}
    try:
        m = json.loads(get('https://api.crossref.org/works/' + urllib.parse.quote(d)))['message']
        r['crossref'] = dict(title=m.get('title'), journal=m.get('container-title'), vol=m.get('volume'), issue=m.get('issue'),
            page=m.get('page'), year=m.get('issued'), authors=[a.get('family') for a in m.get('author', [])], doi=m.get('DOI'))
    except Exception as e: r['crossref'] = 'ERR ' + str(e)
    try:
        q = urllib.parse.quote(f'DOI:"{d}"')
        e = json.loads(get(f'https://www.ebi.ac.uk/europepmc/webservices/rest/search?query={q}&resultType=core&format=json'))
        res = e['resultList']['result']
        if res:
            x = res[0]; r['epmc'] = dict(pmid=x.get('pmid'), pmcid=x.get('pmcid'), abstract=x.get('abstractText'), title=x.get('title'),
                journal=x.get('journalInfo', {}).get('journal', {}).get('title'), jinfo=x.get('journalInfo', {}).get('volume'), pages=x.get('pageInfo'))
        else: r['epmc'] = None
    except Exception as ex: r['epmc'] = 'ERR ' + str(ex)
    out[k] = r; print(k, 'ok', flush=True)
json.dump(out, open('meta.json', 'w'), indent=1)
