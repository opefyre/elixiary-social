#!/bin/zsh
# dl.sh name=hf_file_stem ... : fetch Higgsfield web-UI results into full/img/<name>.png (free Unlimited generations)
cd "$(dirname "$0")/../img"
for pair in "$@"; do n=${pair%%=*}; f=${pair#*=}; curl -s -o "$n.png" "https://d8j0ntlcm91z4.cloudfront.net/user_3BadpT2B8HVfdAolVB8IOFd11X1/$f.png" && echo "$n $(file -b $n.png | cut -c1-30)"; done
