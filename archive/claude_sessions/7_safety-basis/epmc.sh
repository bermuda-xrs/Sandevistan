#!/bin/bash
# usage: epmc.sh <urlencoded query> <outname> [n]
n=${3:-4}
curl -s -A "research-client/0.1" --max-time 40 -G "https://www.ebi.ac.uk/europepmc/webservices/rest/search" --data-urlencode "query=$1" --data-urlencode "resultType=core" --data-urlencode "format=json" --data-urlencode "pageSize=$n" -o "$2.json"
python3 -I -c "
import json,sys
d=json.load(open('$2.json'))
print('hits',d.get('hitCount'))
for r in d.get('resultList',{}).get('result',[]):
  print('##',r.get('authorString'),'|',r.get('pubYear'),'|',r.get('title'),'|',r.get('journalInfo',{}).get('journal',{}).get('isoabbreviation'),r.get('journalInfo',{}).get('volume'),r.get('pageInfo'),'| doi',r.get('doi'),'| pmid',r.get('pmid'),'| pmcid',r.get('pmcid'))
  print(r.get('abstractText','NO ABSTRACT')[:2500]);print()
"
