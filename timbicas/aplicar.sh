#!/bin/bash
# Coloca a cara da Timbicas no RustDesk oficial (rodar dentro da pasta do código do RustDesk).
set -euo pipefail
AQUI="$(cd "$(dirname "$0")" && pwd)"
SRV="100.109.106.37"
KEY="JTsIY+YcLZiGJhvFur6NRTe0WfEUH9nz62lo9La7TEU="
C=libs/hbb_common/src/config.rs
sed -i.bak -E "s|^pub const RENDEZVOUS_SERVERS: .*|pub const RENDEZVOUS_SERVERS: \&[\&str] = \&[\"$SRV\"];|; s|^pub const RS_PUB_KEY: .*|pub const RS_PUB_KEY: \&str = \"$KEY\";|" "$C"
grep -n -E "RENDEZVOUS_SERVERS|RS_PUB_KEY" "$C" | head -2
grep -q "$KEY" "$C" || { echo "chave nao entrou"; exit 1; }
if [[ "${1:-}" == "ios" ]]; then
  P=flutter/ios/Runner/Info.plist
  /usr/libexec/PlistBuddy -c "Set :CFBundleDisplayName Timbicas Desk" "$P"
  /usr/libexec/PlistBuddy -c "Set :CFBundleName Timbicas Desk" "$P"
  I=flutter/ios/Runner/Assets.xcassets/AppIcon.appiconset
  # sem transparência (a Apple recusa ícone com alpha)
  sips -s format jpeg "$AQUI/icone-1024.png" --out /tmp/ic.jpg >/dev/null
  for f in "$I"/Icon-App-*.png; do
    n=$(basename "$f" .png); tam=${n#Icon-App-}; base=${tam%%x*}; mult=${tam##*@}; mult=${mult%x}
    px=$(python3 -c "print(round(float('$base')*int('$mult')))")
    sips -s format png -z $px $px /tmp/ic.jpg --out "$f" >/dev/null
    echo "icone $n -> $px px"
  done
fi
