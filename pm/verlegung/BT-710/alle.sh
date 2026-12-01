#!/bin/bash
cd "$(dirname "$(readlink -f "$0")")"
for L in A B C; do rm -f schaltbox_$L.ses; MP=3 bash lauf.sh $L; done
echo alle_fertig > alle.log
