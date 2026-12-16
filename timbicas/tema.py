# Tema Timbicas (preto e amarelo) no RustDesk: rodar dentro da pasta do RustDesk. Serve para iPhone e Windows.
# - azul vira amarelo Timbicas (#FFD041), com letra preta nos botões
# - barras pretas; modo escuro é o padrão
# - "Powered by RustDesk" some e no lugar aparece a logo Timbicas (assets/logo.png)
import sys, pathlib, shutil
AQUI = pathlib.Path(__file__).resolve().parent
AM = "0xFFFFD041"

def troca(arq, pares):
    p = pathlib.Path(arq)
    if not p.exists(): print("pulei (nao existe)", arq); return
    t = p.read_text(encoding="utf-8")
    for antes, depois, n in pares:
        achou = t.count(antes)
        if achou != n: sys.exit(f"ERRO tema: '{antes[:60]}' em {arq}: achei {achou}, esperava {n}")
        t = t.replace(antes, depois)
    p.write_text(t, encoding="utf-8"); print("ok tema", arq)

troca("flutter/lib/common.dart", [
    ("Color(0xFF0071FF)", f"Color({AM})", 1),
    ("Color(0x770071FF)", "Color(0x77FFD041)", 1),
    ("Color(0xAA0071FF)", "Color(0xAAFFD041)", 1),
    ("Color(0xFF2C8CFF)", f"Color({AM})", 2),
    ("primary: Colors.blue,", f"primary: Color({AM}), onPrimary: Colors.black,", 2),
    ("    appBarTheme: AppBarTheme(\n      shadowColor: Colors.transparent,\n    ),",
     "    appBarTheme: AppBarTheme(\n      shadowColor: Colors.transparent,\n      backgroundColor: Color(0xFF000000),\n      foregroundColor: Colors.white,\n    ),", 2),
    # botão amarelo com letra preta
    ("        backgroundColor: MyTheme.accent,\n        shape:", "        backgroundColor: MyTheme.accent,\n        foregroundColor: Colors.black,\n        shape:", 1),
    ("        backgroundColor: MyTheme.accent,\n        foregroundColor: Colors.white,", "        backgroundColor: MyTheme.accent,\n        foregroundColor: Colors.black,", 1),
    # modo escuro padrão (quem escolher "claro" nas configurações continua podendo)
    ("      default:\n        return ThemeMode.system;\n    }\n  }\n}", "      default:\n        return ThemeMode.dark;\n    }\n  }\n}", 1),
    # tira o "Powered by RustDesk" (a logo Timbicas aparece logo abaixo, pelo loadLogo)
    ("  if (bind.mainGetBuildinOption(key: \"hide-powered-by-me\") == 'Y') {", "  if (true) {", 1),
])
# computador: barra de cima preta, abas sempre no estilo escuro, ícone da aba amarelo
troca("flutter/lib/desktop/pages/desktop_tab_page.dart", [
    ("backgroundColor: Theme.of(context).colorScheme.background,", "backgroundColor: Color(0xFF000000),", 1),
])
troca("flutter/lib/desktop/widgets/tabbar_widget.dart", [
    ("  static const light = TabbarTheme(", "  static const light = dark;\n  static const lightOriginal = TabbarTheme(", 1),
    ("unSelectedTabIconColor: Color.fromARGB(255, 30, 65, 98),", "unSelectedTabIconColor: Color(0x99FFD041),", 1),
])
for nome in ["logo.png", "logo-escrita.svg"]:
    shutil.copy(AQUI / nome, pathlib.Path("flutter/assets") / nome); print("ok", nome)
