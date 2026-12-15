import requests,re
def epmc(q):
    r=requests.get("https://www.ebi.ac.uk/europepmc/webservices/rest/search",params={"query":q,"format":"json","resultType":"core","pageSize":3},timeout=40).json()
    for x in r["resultList"]["result"][:2]:
        print("  ",x.get("pmid"),x.get("pmcid"),x.get("doi"),"|",x.get("title"),"|",x.get("authorString"),"|",x.get("journalTitle"),x.get("pubYear"))
        print("   ABS:",re.sub('<[^>]+>','',x.get("abstractText","(none)")),flush=True)
for q in ['EXT_ID:7240327 AND SRC:MED','DOI:"10.1155/2009/829219"','DOI:"10.4271/2004-22-0007"','EXT_ID:978238 AND SRC:MED']:
    print("===",q,flush=True)
    try: epmc(q)
    except Exception as e: print("ERR",e,flush=True)
try:
    m=requests.get("https://api.crossref.org/works/10.4271/2004-22-0007",timeout=30).json()["message"]
    print("CROSSREF SAE abstract:",re.sub('<[^>]+>','',m.get("abstract","(none)")),flush=True)
except Exception as e: print("ERR",e)
