import requests,sys,re,json
def abs_doi(d):
    r=requests.get("https://api.crossref.org/works/"+d,timeout=20).json()["message"]
    return re.sub('<[^>]+>','',r.get("abstract","(no crossref abstract)"))
def epmc(q):
    r=requests.get("https://www.ebi.ac.uk/europepmc/webservices/rest/search",params={"query":q,"format":"json","resultType":"core","pageSize":5},timeout=25).json()
    for x in r["resultList"]["result"][:5]:
        print("  ",x.get("pmid"),x.get("pmcid"),x.get("doi"),"|",x.get("title"),"|",x.get("authorString"),"|",x.get("journalTitle"),x.get("pubYear"))
        print("   ABS:",re.sub('<[^>]+>','',x.get("abstractText","(none)")))
for d in ["10.1089/soro.2017.0046","10.1089/soro.2017.0088","10.1016/j.apergo.2022.103706","10.1016/j.neulet.2006.10.058","10.1152/jn.1976.39.5.925"]:
    print("=== EPMC DOI",d); 
    try: epmc('DOI:"%s"'%d)
    except Exception as e: print("ERR",e)
for q in ['EXT_ID:4054275 AND SRC:MED','EXT_ID:7240327 AND SRC:MED','EXT_ID:978238 AND SRC:MED','AUTH:"Hugon M" AND PUB_YEAR:1982']:
    print("=== EPMC",q)
    try: epmc(q)
    except Exception as e: print("ERR",e)
