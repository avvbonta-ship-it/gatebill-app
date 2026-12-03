# Post della pagina Facebook Gatebill

`coda.json`: un post per elemento, con `quando` (UTC). La funzione Supabase `feed-social`
(progetto gatebill) mostra a Zapier solo i post con `quando` già passato; lo Zap
«Gatebill social» li pubblica sulla pagina Facebook. Per aggiungere post: nuovi elementi
con una data futura, sempre martedì e giovedì.

Immagini (3/12/2026): ogni post ha `immagine` (social/img/NN.png, 1080x1350). Si rigenerano
con `python3 social/grafica/genera.py` da social/grafica/post.json (titolo, visual, didascalia).
Lo Zap pubblica una FOTO con la didascalia (Facebook Pages «Create Page Photo»).
