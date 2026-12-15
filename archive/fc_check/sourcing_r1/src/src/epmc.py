import sys,json,urllib.parse,urllib.request
q=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 3
u="https://www.ebi.ac.uk/europepmc/webservices/rest/search?query="+urllib.parse.quote(q)+"&format=json&resultType=core&pageSize=%d"%n
d=json.load(urllib.request.urlopen(u,timeout=60))
for r in d['resultList']['result']:
    print('##',r['title'],'|',r.get('journalTitle'),r.get('pubYear'),'| PMID',r.get('pmid'),'PMCID',r.get('pmcid'),'DOI',r.get('doi'))
    print((r.get('abstractText') or '')[:1800]);print()
