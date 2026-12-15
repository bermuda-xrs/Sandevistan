"""Europe PMC search helper. Usage: python3 -I epmc.py "<query>" out.json [pageSize]"""
import sys, json, urllib.request, urllib.parse
q, out = sys.argv[1], sys.argv[2]; n = sys.argv[3] if len(sys.argv) > 3 else "15"
url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urllib.parse.urlencode(dict(query=q, format="json", resultType="core", pageSize=n))
raw = urllib.request.urlopen(url, timeout=40).read()
open(out, "wb").write(raw)
for r in json.loads(raw).get("resultList", {}).get("result", []):
    print("*", r.get("pmid"), r.get("doi"), r.get("pmcid"), r.get("isOpenAccess"), "|", (r.get("authorString") or "")[:50], r.get("pubYear"), "|", r.get("title"))
