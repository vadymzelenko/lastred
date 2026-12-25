for k in 0 1 2 3 4; do for f in $(seq 0 11); do echo "p $k $f po/${k}_$(printf %02d $f).raw"; done; done | xargs -P2 -L1 ./s
