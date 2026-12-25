for s in $(seq 0 15); do echo "$s -1 0 2"; echo "$s -1 1 2"; done | xargs -P2 -L1 ./k3; touch done
