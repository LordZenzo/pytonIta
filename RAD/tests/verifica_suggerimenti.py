"""Prova: ogni pulsante di KotlinStudio deve avere un suggerimento (fumetto).

Uso (dalla cartella del progetto):   pitonit.exe tests\\verifica_suggerimenti.py
Apre l'IDE con un progetto di prova, apre i dialoghi principali e controlla ogni widget che si comporta da pulsante
(Button, Checkbutton, Radiobutton, Menubutton, PulsanteIcona e le etichette con un clic collegato). Elenca quelli senza suggerimento
e termina con codice 1 se ce n'è almeno uno: da eseguire dopo aver aggiunto una finestra o un pulsante.
"""
import os
import sys
import tempfile
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import tkinter as tk
from tkinter import ttk

from rad import stile
from rad.config import Configurazione
from rad.finestra import Applicazione
from rad.progetto import Progetto

TIPI = (tk.Button, ttk.Button, tk.Checkbutton, ttk.Checkbutton, tk.Radiobutton, ttk.Radiobutton, tk.Menubutton, ttk.Menubutton, stile.PulsanteIcona)


def cammina(w):
    yield w
    for c in w.winfo_children():
        yield from cammina(c)


def ha_suggerimento(w):
    while w is not None:
        if getattr(w, "_suggerimento", None) or getattr(w, "suggerimento", None):
            return True
        w = w.master
    return False


def controlla(nome, radice_widget, mancanti):
    n = 0
    for w in cammina(radice_widget):
        cliccabile = w.bind("<Button-1>") or w.bind("<ButtonRelease-1>") or w.bind("<ButtonPress-1>")
        if isinstance(w, TIPI) or (isinstance(w, tk.Label) and cliccabile):
            n += 1
            if not ha_suggerimento(w):
                try:
                    testo = w.cget("text")
                except tk.TclError:
                    testo = ""
                mancanti.append(f"{nome}: {type(w).__name__} «{testo}» {w}")
    return n


def main():
    cfg = Configurazione(os.path.join(tempfile.mkdtemp(), "config.json"))
    radice = tk.Tk()
    app = Applicazione(radice, cfg, chiedi_avvio=False)
    cartella = os.path.join(tempfile.mkdtemp(), "Prova")
    Progetto.nuovo(cartella, "Prova", "console")
    app.apri_progetto(cartella)

    def pompa(s):
        t = time.time()
        while time.time() - t < s:
            radice.update()
            time.sleep(0.02)

    pompa(1.5)
    mancanti = []
    totale = controlla("finestra principale", radice, mancanti)
    from rad import galleria_icone, impostazioni
    dlg = galleria_icone.DialogoIcone(radice, app.colori, "")
    pompa(0.5)
    totale += controlla("galleria icone", dlg, mancanti)
    dlg.destroy()
    impostazioni.Impostazioni.mostra = lambda se: (pompa(0.5), mancanti.extend([]), controlla("impostazioni", se, mancanti), se.destroy())
    impostazioni.Impostazioni(radice, cfg, app.colori, None).mostra()
    radice.destroy()
    print(f"controllati {totale}+ pulsanti")
    for m in mancanti:
        print("SENZA SUGGERIMENTO:", m)
    print("OK: tutti hanno il suggerimento" if not mancanti else f"{len(mancanti)} senza suggerimento")
    return 1 if mancanti else 0


if __name__ == "__main__":
    sys.exit(main())
