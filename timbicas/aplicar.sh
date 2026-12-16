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
  # logo escrita "Timbicas" (amarela) no topo, nas Configurações (assets/logo.png) e na tela de abertura
  cp "$AQUI/logo-escrita.svg" flutter/assets/logo-escrita.svg
  cp "$AQUI/logo.png" flutter/assets/logo.png
  L=flutter/ios/Runner/Assets.xcassets/LaunchImage.imageset
  for s in "" "@2x" "@3x"; do cp "$AQUI/LaunchImage$s.png" "$L/LaunchImage$s.png"; done
  SB=flutter/ios/Runner/Base.lproj/LaunchScreen.storyboard
  sed -i '' -e 's|<color key="backgroundColor" systemColor="systemBackgroundColor"/>|<color key="backgroundColor" red="0" green="0" blue="0" alpha="1" colorSpace="custom" customColorSpace="sRGB"/>|' -e 's|<image name="LaunchImage" width="168" height="185"/>|<image name="LaunchImage" width="240" height="60"/>|' "$SB"
  grep -c 'red="0" green="0" blue="0"' "$SB"

  # (16/12) cara da Timbicas: barras e botões pretos no lugar do azul; logo + "Timbicas Desk" no topo
  python3 - <<'PY'
import pathlib
p = pathlib.Path("flutter/lib/common.dart"); t = p.read_text()
for a, b in [("Color(0xFF0071FF)", "Color(0xFF111111)"), ("Color(0x770071FF)", "Color(0x77111111)"),
             ("Color(0xAA0071FF)", "Color(0xAA111111)"), ("Color(0xFF2C8CFF)", "Color(0xFF111111)"),
             ("primary: Colors.blue", "primary: Color(0xFF111111)")]:
    assert a in t, a
    t = t.replace(a, b)
a = "    appBarTheme: AppBarTheme(\n      shadowColor: Colors.transparent,\n    ),"
assert t.count(a) == 2, "appBarTheme mudou"
t = t.replace(a, "    appBarTheme: AppBarTheme(\n      shadowColor: Colors.transparent,\n      backgroundColor: Color(0xFF000000),\n      foregroundColor: Colors.white,\n    ),")
p.write_text(t); print("ok common.dart: preto no lugar do azul")
p = pathlib.Path("flutter/lib/mobile/pages/home_page.dart"); t = p.read_text()
a = "    return Text(bind.mainGetAppNameSync());\n  }\n}"
assert t.count(a) == 1, "titulo mudou"
t = t.replace(a, "    return Row(mainAxisSize: MainAxisSize.min, children: [\n      SvgPicture.asset('assets/logo-escrita.svg', height: 24),\n      const SizedBox(width: 8),\n      const Text('Desk', style: TextStyle(color: Colors.white)),\n    ]);\n  }\n}")
t = "import 'package:flutter_svg/flutter_svg.dart';\n" + t
p.write_text(t); print("ok home_page.dart: logo e nome")
PY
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
