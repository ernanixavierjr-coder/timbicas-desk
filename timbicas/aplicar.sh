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

  # (16/12) link rustdesk://connection/new/ID com o app FECHADO: espera a tela ficar pronta antes de conectar
  python3 - <<'PY'
import pathlib
p = pathlib.Path("flutter/lib/main.dart"); t = p.read_text()
a = "  runApp(App());\n  await initUniLinks();\n}"
assert t.count(a) == 1, "trecho do runMobileApp mudou"
t = t.replace(a, "  runApp(App());\n  for (var i = 0; i < 60 && Get.context == null; i++) { await Future.delayed(const Duration(milliseconds: 100)); }\n  await Future.delayed(const Duration(milliseconds: 1200));\n  await initUniLinks();\n}")
p.write_text(t); print("ok main.dart: espera a tela")
PY
  cp "$AQUI/timbicas-desk.svg" flutter/assets/icon.svg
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
