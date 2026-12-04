#!/bin/bash
# usage: fetch.sh id url ; tries url, then PDF/iframe/download links found in returned HTML
id=$1; url=$2; out=fulltext/$id.pdf; jar=$(mktemp)
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"
get(){ curl -sL --max-time 60 -A "$UA" -b $jar -c $jar -H "Accept: text/html,application/pdf,*/*" -e "$2" -o "$3" "$1"; }
get "$url" "$url" /tmp/f_$id
if file -b /tmp/f_$id | grep -q '^PDF'; then mv /tmp/f_$id $out; echo "$id PDF direct"; exit; fi
base=$(echo "$url" | sed -E 's#(https?://[^/]+).*#\1#')
for l in $(grep -oE '(href|src)="[^"]+"' /tmp/f_$id | sed -E 's/^(href|src)="//; s/"$//; s/&amp;/\&/g' | grep -iE 'pdf|download|viewFile' | head -8); do
  case $l in http*) u=$l;; /*) u=$base$l;; *) continue;; esac
  get "$u" "$url" /tmp/g_$id
  if file -b /tmp/g_$id | grep -q '^PDF'; then mv /tmp/g_$id $out; echo "$id PDF via $u"; exit; fi
done
echo "$id FAIL ($(file -b /tmp/f_$id | cut -c1-30))"
