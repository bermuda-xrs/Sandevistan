import requests,sys
dois="""10.3389/fnhum.2015.00131
10.1523/jneurosci.0892-09.2009
10.1155/2009/829219
10.3389/frobt.2021.667818
10.1177/1758573217748643
10.1038/s41598-021-91702-5
10.1152/jn.1976.39.5.925
10.1016/j.neulet.2006.10.058
10.1089/soro.2017.0046
10.1089/soro.2017.0088
10.1016/j.apergo.2022.103706
10.1080/01691864.2017.1318716
10.4271/2004-22-0007""".split()
for d in dois:
    try:
        r=requests.get("https://api.crossref.org/works/"+d,timeout=20)
        if r.status_code!=200: print(d,"HTTP",r.status_code); continue
        m=r.json()["message"]
        print(d,"|",m.get("title",[""])[0][:110],"|",[a.get("family") for a in m.get("author",[])][:3],"|",m.get("issued",{}).get("date-parts"),"|",(m.get("container-title") or [""])[0])
    except Exception as e: print(d,"ERR",e)
