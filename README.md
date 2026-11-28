# gatebill.it — sito e app web

Pagine statiche servite da GitHub Pages con il dominio **gatebill.it**.

* `/` — il sito pubblico (`index.html`, `condizioni.html`, `privacy.html`, `mandato.html`, `assets/`), scritto a mano qui.
* `/app/` — la app Gatebill: è `dist/index.html` del repository privato `gatebill`, generata con
  `node tools/build-app.mjs <chiave pubblicabile>`. Non modificarla qui: rigenerare là e copiare.
* `/f.html` e `/app/f.html` — la copia di cortesia della fattura (`f.html#<token>`), in entrambi i posti così i link già stampati restano validi.

Non contiene segreti: solo la chiave pubblicabile del progetto Supabase; i dati sono protetti dalle policy RLS lato database.
I vecchi link della app alla radice (`/#/registrati`, `/#/pag/…`) vengono rimandati a `/app/` dalla pagina iniziale.
