#!/bin/bash
# usage: fetch.sh URL OUT [maxtries] -- exp. backoff; success only on 200 with nonempty body
url="$1"; out="$2"; n="${3:-8}"; UA="curl/8 (honest default; no browser spoofing)"
d=2; : > "$out.log"
for i in $(seq 1 $n); do
  r=$(curl -sL -A "$UA" -H 'Accept: */*' --max-time 280 -D "$out.hdr" -o "$out.part" -w '%{http_code} %{size_download} %{url_effective}' "$url")
  code=${r%% *}; sz=$(echo "$r"|cut -d' ' -f2)
  echo "try $i: $(date +%T) code=$code bytes=$sz final=$(echo "$r"|cut -d' ' -f3 | sed 's/[?].*//')" >> "$out.log"
  if [[ "$code" == 200 && "$sz" -gt 0 ]]; then mv "$out.part" "$out"; echo "OK" >> "$out.log"; exit 0; fi
  [[ "$code" == 202 ]] && grep -iE '^(retry-after|location|x-)' "$out.hdr" | grep -viE 'amz-(id|request)' >> "$out.log"
  sleep $d; d=$((d*2)); [ $d -gt 120 ] && d=120
done
rm -f "$out.part"; echo "FAIL" >> "$out.log"; exit 1
