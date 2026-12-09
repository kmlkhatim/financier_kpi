"""Graphiques Python (matplotlib) du dashboard Recettes/Dépenses. Usage : python graphiques.py
Lit data/*.xlsx -> écrit graphiques/*.png + graphiques/animation.gif   (pip install pandas openpyxl matplotlib pillow)"""
import os, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
os.makedirs("graphiques", exist_ok=True)
BG, PANEL, TX = "#0a1a44", "#12338a", "#ffffff"
C = dict(rec="#38bdf8", dep="#fb923c", solde="#22c55e", treso="#06b6d4", dso="#facc15", dpo="#a78bfa")
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": PANEL, "axes.edgecolor": "#3b5bb5", "axes.labelcolor": TX, "text.color": TX,
                     "xtick.color": "#cfe0ff", "ytick.color": "#cfe0ff", "axes.grid": True, "grid.color": "#2b4ba8", "grid.alpha": .5,
                     "font.family": "DejaVu Sans", "axes.spines.top": False, "axes.spines.right": False})
flux = pd.read_excel("data/flux_mensuels.xlsx", sheet_name="Flux"); dep = pd.read_excel("data/depenses_detail.xlsx"); rec = pd.read_excel("data/recettes_detail.xlsx")
M = flux.groupby("Mois").sum(numeric_only=True) / 1e6
lab = [m[5:] for m in M.index]; lab = ["Janv", "Févr", "Mars", "Avr", "Mai", "Juin", "Juil", "Août", "Sept", "Oct", "Nov", "Déc"][:len(M)]
solde = M.Recettes_facturees - M.Depenses_reelles; treso = M.Banque_fin + M.Caisse_fin
dso = M.Creances_fin / M.Recettes_facturees * 30; dpo = M.Dettes_fin / M.Achats * 30
x = np.arange(len(M))

def combo(ax, upto=None):
    n = len(M) if upto is None else upto
    ax.bar(x[:n] - .2, M.Recettes_facturees[:n], .4, color=C["rec"], label="Recettes"); ax.bar(x[:n] + .2, M.Depenses_reelles[:n], .4, color=C["dep"], label="Dépenses")
    ax.plot(x[:n], solde[:n], color=C["solde"], lw=3, marker="o", label="Solde net")
    ax.set_xticks(x, lab); ax.set_xlim(-.7, len(M) - .3); ax.set_ylim(0, M.Recettes_facturees.max() * 1.2)
    ax.set_title("Recettes vs dépenses et solde net (M MAD)", loc="left", fontweight="bold"); ax.legend(frameon=False, ncol=3, loc="upper left")
def tre(ax, upto=None):
    n = len(M) if upto is None else upto
    ax.plot(x[:n], treso[:n], color=C["treso"], lw=3, marker="o"); ax.fill_between(x[:n], treso[:n], treso.min() * .9, color=C["treso"], alpha=.3)
    ax.set_xticks(x, lab); ax.set_xlim(-.3, len(M) - .7); ax.set_ylim(treso.min() * .9, treso.max() * 1.05)
    ax.set_title("Trésorerie nette (M MAD)", loc="left", fontweight="bold")
def donut(ax):
    d = dep.groupby("Poste").Reel_MAD.sum().sort_values(ascending=False)
    w, _ = ax.pie(d, colors=plt.cm.Set2(np.linspace(0, 1, len(d))), wedgeprops=dict(width=.38, edgecolor=BG, linewidth=2), startangle=90, counterclock=False)
    ax.text(0, 0, f"{d.sum()/1e6:.1f}\nM MAD", ha="center", va="center", fontsize=14, fontweight="bold")
    ax.legend(w, [f"{k} ({v/d.sum()*100:.0f}%)" for k, v in d.items()], loc="center left", bbox_to_anchor=(1, .5), frameon=False, fontsize=8)
    ax.set_title("Dépenses par poste", loc="left", fontweight="bold"); ax.grid(False)
def budget(ax):
    g = dep.groupby("Poste")[["Reel_MAD", "Budget_MAD"]].sum(); e = ((g.Reel_MAD / g.Budget_MAD - 1) * 100).sort_values()
    ax.barh(e.index, e, color=["#16a34a" if v <= 0 else "#f59e0b" if v <= 5 else "#dc2626" for v in e], height=.55)
    for i, v in enumerate(e): ax.text(v + (.1 if v >= 0 else -.1), i, f"{v:+.1f} %", va="center", ha="left" if v >= 0 else "right", fontsize=9)
    lim = max(3, e.abs().max() * 1.4); ax.set_xlim(-lim, lim); ax.axvline(0, color="white", lw=1.2)
    ax.set_title("Écart réel vs budget par poste (%)", loc="left", fontweight="bold"); ax.grid(axis="y", visible=False)
def delais(ax):
    ax.plot(x, dso, color=C["dso"], lw=3, marker="o", label="DSO (clients)"); ax.plot(x, dpo, color=C["dpo"], lw=3, marker="o", label="DPO (fournisseurs)")
    ax.axhline(40, color="white", ls="--", lw=1); ax.set_xticks(x, lab); ax.set_title("DSO et DPO (jours)", loc="left", fontweight="bold"); ax.legend(frameon=False)
def source(ax):
    s = rec.groupby("Source").Facture_MAD.sum().sort_values() / 1e6
    ax.barh(s.index, s, color=C["rec"], height=.55)
    for i, v in enumerate(s): ax.text(v + .3, i, f"{v:.1f}", va="center", fontsize=9)
    ax.set_title("Recettes par source (M MAD)", loc="left", fontweight="bold"); ax.grid(axis="y", visible=False); ax.set_xlim(0, s.max() * 1.15)
def save(fn, f, size=(9, 4.6)):
    fig, ax = plt.subplots(figsize=size); f(ax); fig.tight_layout(); fig.savefig(f"graphiques/{fn}.png", dpi=150, bbox_inches="tight", facecolor=BG); plt.close(fig)
for fn, f in [("1_recettes_depenses", combo), ("2_tresorerie", tre), ("3_depenses_par_poste", donut), ("4_budget_par_poste", budget), ("5_dso_dpo", delais), ("6_recettes_par_source", source)]:
    save(fn, f, (8, 4.6) if fn == "3_depenses_par_poste" else (9, 4.6))
# Panneau complet 2x3
fig, axs = plt.subplots(2, 3, figsize=(20, 9)); fig.suptitle("Tableau de bord Recettes / Dépenses – 2026", fontsize=20, fontweight="bold", x=.02, ha="left")
for a, f in zip(axs.flat, [combo, tre, donut, budget, delais, source]): f(a)
fig.tight_layout(rect=(0, 0, 1, .94)); fig.savefig("graphiques/0_panneau_complet.png", dpi=110, bbox_inches="tight", facecolor=BG); plt.close(fig)
# Animation GIF : les barres et courbes se dessinent mois par mois
fig, (a1, a2) = plt.subplots(1, 2, figsize=(14, 4.8))
def frame(i):
    a1.clear(); a2.clear(); combo(a1, i + 1); tre(a2, i + 1)
    for a in (a1, a2): a.grid(True, color="#2b4ba8", alpha=.5)
    fig.tight_layout()
FuncAnimation(fig, frame, frames=len(M), interval=450).save("graphiques/animation.gif", writer=PillowWriter(fps=2), dpi=80, savefig_kwargs={"facecolor": BG}); plt.close(fig)
print("Graphiques écrits dans graphiques/")
