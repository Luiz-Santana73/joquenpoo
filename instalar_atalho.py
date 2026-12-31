"""Cria o atalho do Joquenpô no menu de aplicativos, com o ícone do projeto.

Uso: python instalar_atalho.py
"""

import sys
from pathlib import Path

PASTA = Path(__file__).resolve().parent


def main():
    destino = Path.home() / ".local/share/applications/joquenpoo.desktop"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(
        "[Desktop Entry]\n"
        "Type=Application\n"
        "Name=Joquenpô\n"
        "Comment=Jogo de pedra, papel e tesoura\n"
        f"Exec={sys.executable} {PASTA / 'interface.py'}\n"
        f"Path={PASTA}\n"
        f"Icon={PASTA / 'icone.svg'}\n"
        "Terminal=false\n"
        "Categories=Utility;\n",
        encoding="utf-8",
    )
    print(f"Atalho criado: {destino}")
    print("Ele aparece no menu de aplicativos com o ícone do projeto.")


if __name__ == "__main__":
    main()
