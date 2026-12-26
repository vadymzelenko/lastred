rm -f m/1[0-7]_*.raw
for s in 10 11 12 13 14 15 16 17; do echo "$s -1 0 2"; echo "$s -1 1 2"; done | xargs -P2 -L1 ./m3
for q in 0 1; do echo "4 -1 $q 2"; done | xargs -P2 -L1 ./mm
python3 sp3.py
echo done > n3/ok
