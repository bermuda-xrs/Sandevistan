"""Europe PMC lookup by DOI; print citation + abstract. Usage: python3 -I bydoi.py out.json DOI [DOI...]"""
import sys, json, urllib.request, urllib.parse
recs=[]
for d in sys.argv[2:]:
    url="https://www.ebi.ac.uk/europepmc/webservices/rest/search?"+urllib.parse.urlencode(dict(query=f'DOI:"{d}"',format="json",resultType="core"))
    try: res=json.loads(urllib.request.urlopen(url,timeout=50).read())["resultList"]["result"]
    except Exception as e: print("ERR",d,e); continue
    if not res: print("== NOT FOUND",d); continue
    r=res[0]; recs.append(r); ji=r.get("journalInfo",{})
    print(f"== {r.get('authorString')} ({r.get('pubYear')}) {r.get('title')} {ji.get('journal',{}).get('isoabbreviation')} {ji.get('volume')}:{r.get('pageInfo')} doi:{r.get('doi')} pmid:{r.get('pmid')} pmcid:{r.get('pmcid')}")
    print("ABSTRACT:", r.get("abstractText")); print(flush=True)
json.dump(recs,open(sys.argv[1],"w"))
