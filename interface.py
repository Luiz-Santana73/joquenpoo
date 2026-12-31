"""Janela do Joquenpô.

Uso: python interface.py

A versão de terminal continua em ``joquenpo.py``, com a arte em texto.
Aqui a lógica é a mesma (``decidir_vencedor``), só muda a apresentação.
"""

import random
import tkinter as tk
from tkinter import ttk

from icone import aplicar_icone
from joquenpo import decidir_vencedor, ganhar, perder

JOGADAS = {1: ("Pedra", "💎"), 2: ("Papel", "📄"), 3: ("Tesoura", "✂️")}


def jogar(escolha, escolha_pc=None):
    """Uma rodada: retorna vencedor, jogada do PC e a frase da rodada."""
    if escolha_pc is None:
        escolha_pc = random.randint(1, 3)
    vencedor = decidir_vencedor(escolha, escolha_pc)
    if vencedor == "you":
        frase = random.choice(ganhar)
    elif vencedor == "pc":
        frase = random.choice(perder)
    else:
        frase = "Empate. Ninguém sai daqui melhor que ninguém."
    # tira os códigos de cor do terminal, que na janela virariam lixo
    frase = frase.replace("\033[35m", "").replace("\033[m", "")
    return {"vencedor": vencedor, "escolha_pc": escolha_pc, "frase": frase}


class JanelaJoquenpo(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Joquenpô")
        aplicar_icone(self)
        self.geometry("520x420")
        self.minsize(440, 360)
        self.placar = {"you": 0, "pc": 0, "empate": 0}
        self._montar()

    def _montar(self):
        ttk.Label(self, text="VAMOS JOGAR JOKENPÔ",
                  font=("TkDefaultFont", 16, "bold")).pack(pady=(16, 4))
        self.rotulo_placar = ttk.Label(self, text=self._texto_placar())
        self.rotulo_placar.pack()

        botoes = ttk.Frame(self)
        botoes.pack(pady=18)
        for numero, (nome, simbolo) in JOGADAS.items():
            ttk.Button(
                botoes, text=f"{simbolo}\n{nome}", width=12,
                command=lambda n=numero: self.rodada(n),
            ).pack(side="left", padx=6)

        self.rotulo_rodada = ttk.Label(
            self, text="Escolha uma jogada.", font=("TkDefaultFont", 13))
        self.rotulo_rodada.pack(pady=(6, 2))
        self.rotulo_frase = ttk.Label(self, text="", wraplength=460, justify="center")
        self.rotulo_frase.pack(padx=16)

        ttk.Button(self, text="Zerar placar", command=self.zerar).pack(pady=16)

    def _texto_placar(self):
        return (f"Vitórias: {self.placar['you']}   "
                f"Derrotas: {self.placar['pc']}   "
                f"Empates: {self.placar['empate']}")

    def rodada(self, escolha):
        resultado = jogar(escolha)
        self.placar[resultado["vencedor"]] += 1
        nome_voce, simbolo_voce = JOGADAS[escolha]
        nome_pc, simbolo_pc = JOGADAS[resultado["escolha_pc"]]
        self.rotulo_rodada.config(
            text=f"Você: {simbolo_voce} {nome_voce}   ×   PC: {simbolo_pc} {nome_pc}")
        self.rotulo_frase.config(text=resultado["frase"])
        self.rotulo_placar.config(text=self._texto_placar())

    def zerar(self):
        self.placar = {"you": 0, "pc": 0, "empate": 0}
        self.rotulo_placar.config(text=self._texto_placar())
        self.rotulo_rodada.config(text="Escolha uma jogada.")
        self.rotulo_frase.config(text="")


if __name__ == "__main__":
    JanelaJoquenpo().mainloop()
