# Tema Timbicas (preto e amarelo) no RustDesk: rodar dentro da pasta do RustDesk. Serve para iPhone e Windows.
# - azul vira amarelo Timbicas (#FFD041), com letra preta nos botões
# - barras pretas; tema CLARO é o padrão
# - logo Timbicas + DESK: preta no tema claro (logo_light.png), amarela no escuro (logo_dark.png)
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
    # (16/12) tema CLARO padrão, a pedido do dono (quem escolher outro nas configurações continua podendo)
    ("      default:\n        return ThemeMode.system;\n    }\n  }\n}", "      default:\n        return ThemeMode.light;\n    }\n  }\n}", 1),
    # tira o "Powered by RustDesk" (a logo Timbicas aparece logo abaixo, pelo loadLogo)
    ("  if (bind.mainGetBuildinOption(key: \"hide-powered-by-me\") == 'Y') {", "  if (true) {", 1),
])
# iPhone: barra de baixo da tela remota preta (ícones brancos) e botão redondo amarelo com seta preta
troca("flutter/lib/mobile/pages/remote_page.dart", [
    ("    return BottomAppBar(\n      elevation: 10,\n      color: MyTheme.accent,", "    return BottomAppBar(\n      elevation: 10,\n      color: Color(0xFF000000),", 1),
    ("                    color: Colors.white,\n                  ),\n                  backgroundColor: MyTheme.accent,", "                    color: Colors.black,\n                  ),\n                  backgroundColor: MyTheme.accent,", 1),
])
# iPhone: número do ID que se digita na tela Conexão sem o azul (usa a cor normal do texto: preto no claro, branco no escuro)
troca("flutter/lib/mobile/pages/connection_page.dart", [
    ("                          fontSize: 30,\n                          color: MyTheme.idColor,\n", "                          fontSize: 30,\n", 1),
])
# computador: barra de cima preta, abas sempre no estilo escuro, ícone da aba amarelo
troca("flutter/lib/desktop/pages/desktop_tab_page.dart", [
    ("backgroundColor: Theme.of(context).colorScheme.background,", "backgroundColor: Color(0xFF000000),", 1),
])
troca("flutter/lib/desktop/widgets/tabbar_widget.dart", [
    ("  static const light = TabbarTheme(", "  static const light = dark;\n  static const lightOriginal = TabbarTheme(", 1),
    ("unSelectedTabIconColor: Color.fromARGB(255, 30, 65, 98),", "unSelectedTabIconColor: Color(0x99FFD041),", 1),
])
for nome in ["logo.png", "logo_light.png", "logo_dark.png", "logo-escrita.svg"]:
    shutil.copy(AQUI / nome, pathlib.Path("flutter/assets") / nome); print("ok", nome)
