# Cara da Timbicas no RustDesk para Windows: servidor, nome (TimbicasDesk) e ícones. Rodar dentro da pasta do RustDesk.
import re, sys, pathlib, shutil
from PIL import Image
AQUI = pathlib.Path(__file__).resolve().parent
SRV, KEY, NOME, NOME_BONITO = "100.109.106.37", "JTsIY+YcLZiGJhvFur6NRTe0WfEUH9nz62lo9La7TEU=", "TimbicasDesk", "Timbicas Desk"

def troca(arq, antes, depois, n_min=1, regex=True):
    p = pathlib.Path(arq); t = p.read_text(encoding="utf-8")
    novo, n = (re.subn(antes, depois, t, flags=re.M) if regex else (t.replace(antes, depois), t.count(antes)))
    if n < n_min: sys.exit(f"ERRO: nao achei '{antes}' em {arq}")
    p.write_text(novo, encoding="utf-8"); print(f"ok {arq}: {n}x")

c = "libs/hbb_common/src/config.rs"
troca(c, r'^pub const RENDEZVOUS_SERVERS: .*$', f'pub const RENDEZVOUS_SERVERS: &[&str] = &["{SRV}"];')
troca(c, r'^pub const RS_PUB_KEY: .*$', f'pub const RS_PUB_KEY: &str = "{KEY}";')
troca(c, 'RwLock::new("RustDesk".to_owned())', f'RwLock::new("{NOME}".to_owned())', regex=False)
troca("flutter/windows/runner/Runner.rc", '"RustDesk Remote Desktop"', f'"{NOME_BONITO}"', regex=False)
troca("flutter/windows/runner/Runner.rc", 'VALUE "ProductName", "RustDesk"', f'VALUE "ProductName", "{NOME_BONITO}"', regex=False)
troca("Cargo.toml", 'ProductName = "RustDesk"', f'ProductName = "{NOME_BONITO}"', regex=False)
troca("libs/portable/Cargo.toml", 'ProductName = "RustDesk"', f'ProductName = "{NOME_BONITO}"', regex=False)
troca("libs/portable/Cargo.toml", 'FileDescription = "RustDesk Remote Desktop"', f'FileDescription = "{NOME_BONITO}"', regex=False)
troca("Cargo.toml", 'FileDescription = "RustDesk Remote Desktop"', f'FileDescription = "{NOME_BONITO}"', regex=False)

# ícones
img = Image.open(AQUI / "icone-1024.png").convert("RGBA")
# cantos arredondados como no ícone aprovado (o PNG do iPhone é quadrado)
from PIL import ImageDraw
m = Image.new("L", img.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, img.size[0]-1, img.size[1]-1], radius=int(img.size[0]*56/256), fill=255)
red = img.copy(); red.putalpha(m)
ico_tam = [(16,16),(24,24),(32,32),(48,48),(64,64),(128,128),(256,256)]
for ico in ["res/icon.ico", "flutter/windows/runner/resources/app_icon.ico"]:
    red.save(ico, sizes=ico_tam); print("ok", ico)
red.save("res/tray-icon.ico", sizes=[(16,16),(24,24),(32,32),(48,48)]); print("ok res/tray-icon.ico")
for arq, px in [("res/icon.png",512),("res/32x32.png",32),("res/64x64.png",64),("res/128x128.png",128),("res/128x128@2x.png",256),("res/mac-icon.png",512)]:
    red.resize((px,px), Image.LANCZOS).save(arq); print("ok", arq)
for svg in ["flutter/assets/icon.svg", "res/logo.svg", "res/scalable.svg"]:
    shutil.copy(AQUI / "timbicas-desk.svg", svg); print("ok", svg)

# tema preto e amarelo, barra preta, modo escuro padrão, logo no lugar do "Powered by RustDesk"
import runpy; runpy.run_path(str(AQUI / "tema.py"))
