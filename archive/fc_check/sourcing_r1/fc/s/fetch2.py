import requests,re,sys,json
def get(url,**k):
    try: return requests.get(url,timeout=40,headers={"User-Agent":"Mozilla/5.0"},**k)
    except Exception as e: print("ERR",url,e); return None
def epmc_search(q):
    r=get("https://www.ebi.ac.uk/europepmc/webservices/rest/search",params={"query":q,"format":"json","resultType":"core","pageSize":3})
    if r is None: return []
    return r.json()["resultList"]["result"]
def epmc_ft(pmcid,out):
    r=get(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML")
    if r is not None and r.status_code==200:
        t=re.sub(r'<[^>]+>',' ',r.text); t=re.sub(r'\s+',' ',t); open(out,'w').write(t); print("FT ok",pmcid,len(t))
    else: print("FT fail",pmcid,None if r is None else r.status_code)
# Shemmell
for x in epmc_search('DOI:"10.1523/jneurosci.0892-09.2009"'):
    print("Shemmell:",x.get("pmid"),x.get("pmcid"),x.get("title")[:100],x.get("authorString")[:60],x.get("pubYear"))
    print("ABS",re.sub('<[^>]+>','',x.get("abstractText","")))
    if x.get("pmcid"): epmc_ft(x["pmcid"],"shemmell.txt")
epmc_ft("PMC2932821","pmc2932821.txt")
for x in epmc_search('EXT_ID:PMC2932821'):
    print("PMC2932821:",x.get("title"),x.get("authorString")[:80],x.get("journalTitle"),x.get("pubYear"))
for x in epmc_search('DOI:"10.1016/j.neulet.2006.10.058"'): print(x.get("pmcid"))
# Pires, Nassour via EPMC? check PMC for Pires 2025
for q in ['DOI:"10.3390/machines13080642"','TITLE:"cuff pressure" AND AUTH:"Reezigt"','EXT_ID:PMC8679953','EXT_ID:PMC8276500','EXT_ID:PMC12121322','EXT_ID:PMC5960876']:
    for x in epmc_search(q):
        print(q,"->",x.get("pmcid"),x.get("doi"),"|",x.get("title")[:100],"|",x.get("authorString")[:50],x.get("pubYear"))
