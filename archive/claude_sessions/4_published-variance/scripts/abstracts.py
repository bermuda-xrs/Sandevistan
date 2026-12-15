"""Fetch Europe PMC records by PMID and print citation + abstract. Usage: python3 -I abstracts.py out.json PMID [PMID...]"""
import sys, json, urllib.request, urllib.parse
out=sys.argv[1]; recs=[]
for pmid in sys.argv[2:]:
    url="https://www.ebi.ac.uk/europepmc/webservices/rest/search?"+urllib.parse.urlencode(dict(query=f"EXT_ID:{pmid} AND SRC:MED",format="json",resultType="core"))
    r=json.loads(urllib.request.urlopen(url,timeout=60).read())["resultList"]["result"][0]; recs.append(r)
    ji=r.get("journalInfo",{})
    print(f"== PMID {pmid} | {r.get('authorString')} ({r.get('pubYear')}) {r.get('title')} {ji.get('journal',{}).get('isoabbreviation')} {ji.get('volume')}:{r.get('pageInfo')} doi:{r.get('doi')} pmcid:{r.get('pmcid')}")
    print("ABSTRACT:", r.get("abstractText")); print()
json.dump(recs,open(out,"w"))
