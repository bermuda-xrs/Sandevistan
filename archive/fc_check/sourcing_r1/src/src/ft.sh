#!/bin/bash
# usage: ft.sh PMCID -> text file via Europe PMC
id=$1
curl -sL "https://www.ebi.ac.uk/europepmc/webservices/rest/$id/fullTextXML" -o $id.xml
python3 - "$id" <<'P'
import sys,re,html
id=sys.argv[1]
t=open(id+'.xml',encoding='utf8',errors='ignore').read()
t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s+',' ',t)
open(id+'.txt','w').write(t); print(id,len(t))
P
