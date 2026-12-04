/* Da dove arriva il visitatore: utm_* del link, fbclid (Facebook) o il sito di provenienza.
   Si tiene il primo contatto (localStorage, solo su questo browser) e si aggiunge ai link verso la app,
   che lo salva con la registrazione. Nessun cookie, nessun servizio esterno. */
(function () {
  try {
    var q = new URLSearchParams(location.search), a = {}, keys = ["utm_source", "utm_medium", "utm_campaign", "utm_content"];
    keys.forEach(function (k) { if (q.get(k)) a[k] = q.get(k).slice(0, 60); });
    if (!a.utm_source && q.get("fbclid")) a.utm_source = "facebook";
    if (!a.utm_source && document.referrer) {
      var h = new URL(document.referrer).hostname;
      if (!/(^|\.)gatebill\.it$/.test(h)) a.ref = h;
    }
    var saved = null;
    try { saved = JSON.parse(localStorage.getItem("gb.attrib") || "null"); } catch (e) {}
    if (!saved && Object.keys(a).length) {
      a.at = new Date().toISOString(); a.landing = location.pathname; saved = a;
      try { localStorage.setItem("gb.attrib", JSON.stringify(a)); } catch (e) {}
    }
    if (!saved) return;
    var decorate = function () {
      document.querySelectorAll("a[href]").forEach(function (el) {
        try {
          var u = new URL(el.getAttribute("href"), location.href);
          if (!(u.hostname === "app.gatebill.it" || (u.hostname === location.hostname && /^\/app\//.test(u.pathname)))) return;
          keys.forEach(function (k) { if (saved[k]) u.searchParams.set(k, saved[k]); });
          if (saved.ref) u.searchParams.set("utm_ref", saved.ref);
          el.href = u.href;
        } catch (e) {}
      });
    };
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", decorate); else decorate();
  } catch (e) {}
})();
