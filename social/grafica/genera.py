#!/usr/bin/env python3
"""Genera le immagini dei post Facebook di Gatebill (social/img/NN.png, 1080x1350).

Uso: python3 social/grafica/genera.py   (dalla cartella del repo; serve Google Chrome)
Le immagini e i testi stanno in post.json accanto a questo file: titolo, visual, didascalia.
Il testo nelle immagini usa solo cose che il sito dice gia' (gatebill.it).
"""
import json, os, subprocess, html, pathlib

QUI = pathlib.Path(__file__).resolve().parent
OUT = QUI.parent / "img"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
LOGO = """<svg viewBox="0 0 32 32" fill="none"><rect width="32" height="32" rx="7" fill="#060a11"/>
<path d="M6 11V7h4M26 11V7h-4M6 21v4h4M26 21v4h-4" stroke="#3fd8ff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M14 13a5 5 0 0 1 0 6M17 10.5a8.5 8.5 0 0 1 0 11M20 8a12 12 0 0 1 0 16" stroke="#e8eef6" stroke-width="2.2" stroke-linecap="round"/>
<circle cx="11.5" cy="16" r="1.6" fill="#3fd8ff"/></svg>"""

# Badge ufficiali di Apple e Google (assets/store/, mai ritoccati), solo nei post con "store": true:
# non in quelli per gli esercenti, perche' l'app degli store e' quella dei clienti.
STORE = '<div class="st">' + "".join(f'<img src="{(QUI.parent.parent / "assets/store" / n).as_uri()}">' for n in ("app-store-it.svg", "google-play-it.svg")) + "</div>"

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;background:#0a0c11;color:#f3f5f8;font-family:Geist,Inter,-apple-system,Helvetica,Arial,sans-serif;overflow:hidden}
.c{position:relative;width:1080px;height:1350px;padding:90px 84px 80px;display:flex;flex-direction:column}
.glow{position:absolute;inset:0;background:radial-gradient(900px 600px at 85% -10%,rgba(91,140,255,.28),transparent 60%),radial-gradient(700px 500px at -10% 110%,rgba(56,226,210,.16),transparent 60%);pointer-events:none}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:54px 54px;mask-image:linear-gradient(#000,transparent 70%)}
.k{position:relative;display:inline-flex;align-self:flex-start;gap:12px;align-items:center;font:500 26px 'Geist Mono',monospace;letter-spacing:.08em;text-transform:uppercase;color:#38e2d2;border:1px solid rgba(56,226,210,.35);background:rgba(56,226,210,.08);padding:12px 22px;border-radius:999px}
h1{position:relative;margin-top:44px;font-weight:700;font-size:86px;line-height:1.03;letter-spacing:-.035em}
.g{background:linear-gradient(92deg,#5b8cff,#38e2d2);-webkit-background-clip:text;background-clip:text;color:transparent}
.v{position:relative;flex:1;display:flex;flex-direction:column;justify-content:center;gap:22px;margin:40px 0}
.f{position:relative;display:flex;align-items:center;justify-content:space-between;border-top:1px solid rgba(255,255,255,.12);padding-top:34px}
.brand{display:flex;align-items:center;gap:18px;font-weight:700;font-size:40px;letter-spacing:-.02em}.brand svg{width:62px;height:62px}
.url{font:500 30px 'Geist Mono',monospace;color:#aab3c0}
.st{position:absolute;left:84px;bottom:214px;display:flex;gap:20px}.st img{display:block;height:72px}
.card{background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.12);border-radius:28px;padding:34px 38px}
.row{display:flex;align-items:center;justify-content:space-between;gap:24px;font-size:36px}
.mut{color:#aab3c0}.sm{font-size:28px}.mono{font-family:'Geist Mono',monospace}
.ok{color:#34d399}.no{color:#f87171}.warn{color:#fbbf24}
.badge{font:600 26px 'Geist Mono',monospace;padding:10px 18px;border-radius:14px;white-space:nowrap}
.b-ok{background:rgba(52,211,153,.14);color:#34d399}.b-no{background:rgba(248,113,113,.14);color:#f87171}.b-w{background:rgba(251,191,36,.14);color:#fbbf24}.b-a{background:rgba(91,140,255,.16);color:#8fb0ff}
.big{font-weight:700;font-size:210px;line-height:.95;letter-spacing:-.05em}
.arrow{align-self:center;font-size:54px;color:#5b8cff;line-height:1}
.n{width:78px;height:78px;border-radius:22px;display:grid;place-items:center;font-weight:700;font-size:40px;background:linear-gradient(135deg,#5b8cff,#38e2d2);color:#0a0c11;flex:none}
.step{display:flex;gap:30px;align-items:center;font-size:38px;line-height:1.2}
.chips{display:flex;flex-wrap:wrap;gap:18px}.chip{font-size:34px;padding:18px 28px;border-radius:999px;border:1px solid rgba(255,255,255,.16);background:rgba(255,255,255,.05)}
.btn{display:inline-block;margin-top:24px;font-weight:600;font-size:32px;padding:18px 34px;border-radius:16px;background:linear-gradient(92deg,#5b8cff,#38e2d2);color:#0a0c11}
"""

def visual(v):
    t = v["tipo"]
    if t == "pos":
        return """<div class="card"><div class="row"><span class="mut sm mono">POS · carta aziendale</span><span class="badge b-ok">APPROVATO</span></div>
<div class="row" style="margin-top:18px"><span>Pranzo di lavoro</span><b style="font-size:54px">€ 24,50</b></div></div>
<div class="arrow">↓</div>
<div class="card" style="border-color:rgba(52,211,153,.4)"><div class="row"><span>Fattura elettronica</span><span class="badge b-ok">✓ INVIATA AL SdI</span></div>
<div class="row mut sm" style="margin-top:14px"><span>Intestata alla tua impresa</span><span class="mono">subito</span></div></div>"""
    if t == "numero":
        return """<div class="big g">1,5 mld €</div><div style="font-size:44px;line-height:1.25">di IVA l'anno restano allo Stato<br>solo perché manca una fattura.</div>
<div class="mut sm">Stima Gatebill · il calcolo è sul sito</div>"""
    if t == "tre":
        r = [("Scontrino", "prova l'acquisto", "IVA ✗", "b-no"), ("Fattura", "documento per l'impresa", "IVA ✓", "b-ok"), ("Ricevuta banca", "prova il pagamento", "non fiscale", "b-w")]
        return "".join(f'<div class="card row"><div><div style="font-weight:600">{a}</div><div class="mut sm">{b}</div></div><span class="badge {d}">{c}</span></div>' for a, b, c, d in r)
    if t == "chips":
        return '<div class="chips">' + "".join(f'<span class="chip">{html.escape(x)}</span>' for x in v["voci"]) + "</div>"
    if t == "passi":
        return "".join(f'<div class="step"><span class="n">{i}</span><span>{html.escape(x)}</span></div>' for i, x in enumerate(v["voci"], 1))
    if t == "estratto":
        r = [("Bar Centrale", "€ 4,50", "FATTURA ✓", "b-ok"), ("Taxi", "€ 18,00", "FATTURA ✓", "b-ok"), ("Commissione banca", "€ 2,00", "NON DOVUTA", "b-a"), ("Parcheggio", "€ 3,00", "MANCA ✗", "b-w")]
        return '<div class="card" style="display:flex;flex-direction:column;gap:26px"><div class="mut sm mono">ESTRATTO CONTO · CARTA AZIENDALE</div>' + "".join(
            f'<div class="row"><span>{a}</span><span style="display:flex;gap:20px;align-items:center"><span class="mono mut">{b}</span><span class="badge {d}">{c}</span></span></div>' for a, b, c, d in r) + "</div>"
    if t == "telefono":
        return """<div class="card" style="max-width:760px;align-self:center;width:100%"><div class="row sm mut"><span class="mono">GATEBILL · ORA</span><span>📱</span></div>
<div style="font-size:40px;font-weight:600;margin-top:18px">Vuoi la fattura per questo pagamento?</div>
<div class="mut" style="font-size:32px;margin-top:10px">Trattoria da Gino · € 38,00</div><span class="btn">Conferma</span></div>
<div class="mut" style="font-size:34px;text-align:center">Nessuna partita IVA dettata alla cassa.</div>"""
    if t == "doppio":
        return """<div class="card row"><span>IVA detratta</span><span class="badge b-no">✗ PERSA</span></div>
<div class="card row"><span>Costo dedotto</span><span class="badge b-no">✗ PERSO</span></div>
<div style="font-size:38px;margin-top:10px">Con Gatebill ogni movimento dice se il documento <b class="g">c'è, non è dovuto o manca.</b></div>"""
    if t == "privati":
        return """<div class="card"><div class="row sm mut"><span class="mono">GATEBILL · ORA</span><span class="badge b-ok">SALVATO</span></div>
<div style="font-size:42px;font-weight:600;margin-top:16px">Scontrino · Libreria</div><div class="row" style="margin-top:8px"><span class="mut">Pagato con carta</span><b>€ 24,90</b></div></div>
<div class="chips"><span class="chip">Garanzie</span><span class="chip">Resi</span><span class="chip">Spese da detrarre</span><span class="chip">Gratis</span></div>"""
    if t == "sicurezza":
        return """<div class="card"><div class="mut sm mono">ALL'ESERCENTE ARRIVANO SOLO</div>
<div class="row" style="margin-top:20px"><span>Importo · ora</span><span class="mono">€ 12,40 · 13:02</span></div>
<div class="row" style="margin-top:14px"><span>Carta</span><span class="mono" style="font-size:44px">•••• 4821</span></div>
<div class="row" style="margin-top:14px"><span>Autorizzazione</span><span class="mono">A7F3K2</span></div></div>
<div class="chips"><span class="chip">🔒 Numero carta mai conservato</span><span class="chip">🇪🇺 Dati in UE</span></div>"""
    if t == "sezionale":
        return """<div class="card"><div class="row"><span class="mut sm mono">FATTURA ELETTRONICA</span><span class="badge b-a">SEZIONALE GB</span></div>
<div class="mono" style="font-size:72px;font-weight:500;margin-top:16px">N. 0001/<span class="g" style="font-weight:700">GB</span></div></div>
<div class="card row"><span>La tua numerazione</span><span class="badge b-ok">RESTA COM'È</span></div>"""
    if t == "pilota":
        return """<div class="big g" style="font-size:180px">Gratis</div><div style="font-size:52px;font-weight:600">fino al 30 giugno 2027.</div>
<div class="chips"><span class="chip">Aziende</span><span class="chip">Negozi</span><span class="chip">Locali</span></div>"""
    raise ValueError(t)

def pagina(p):
    return f"""<!doctype html><html lang="it"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&family=Geist+Mono:wght@400;500;600&display=block" rel="stylesheet">
<style>{CSS}</style></head><body><div class="c"><div class="glow"></div><div class="grid"></div>
<span class="k">{html.escape(p['etichetta'])}</span><h1>{p['titolo']}</h1>
<div class="v">{visual(p['visual'])}</div>{STORE if p.get('store') else ''}
<div class="f"><span class="brand">{LOGO}Gatebill</span><span class="url">gatebill.it</span></div></div></body></html>"""

def main():
    posts = json.loads((QUI / "post.json").read_text())
    OUT.mkdir(exist_ok=True)
    tmp = QUI / ".tmp"; tmp.mkdir(exist_ok=True)
    for i, p in enumerate(posts):
        f = tmp / f"{i:02d}.html"; f.write_text(pagina(p))
        png = OUT / f"{i:02d}.png"
        subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", "--force-device-scale-factor=1", "--window-size=1080,1350",
                        "--virtual-time-budget=8000", f"--screenshot={png}", f.as_uri()], check=True, capture_output=True)
        print(png)

if __name__ == "__main__":
    main()
