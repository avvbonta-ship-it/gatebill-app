/* Percorso anonimo del visitatore (vista, clic verso la app) in funnel_events: un identificativo casuale
   per browser, nessun dato personale. Il seguito (modulo, invio, esito) lo scrive la app.
   Da dove arriva il visitatore: utm_* del link, fbclid (Facebook) o il sito di provenienza.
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
    var sid = null;
    try { sid = localStorage.getItem("gb.sid"); if (!sid) { sid = Math.random().toString(36).slice(2, 10) + Date.now().toString(36); localStorage.setItem("gb.sid", sid); } } catch (e) {}
    var track = function (event, detail) {
      if (!sid) return;
      try {
        fetch("https://makvfibtygcgaboldnur.supabase.co/rest/v1/funnel_events", { method: "POST", keepalive: true,
          headers: { "Content-Type": "application/json", apikey: "sb_publishable_bl0nCFHXdm-EJoTlRHTTeA_Gpe03hIV", Prefer: "return=minimal" },
          body: JSON.stringify({ sid: sid, event: event, page: location.pathname.slice(0, 80), detail: detail ? String(detail).slice(0, 160) : null,
            source: saved && saved.utm_source || (saved && saved.ref) || null, campaign: saved && saved.utm_campaign || null, mobile: /Mobi|Android|iPhone/i.test(navigator.userAgent) }) });
      } catch (e) {}
    };
    track("view", document.referrer ? "da " + new URL(document.referrer).hostname : null);
    document.addEventListener("click", function (ev) {
      var a = ev.target.closest && ev.target.closest("a[href]");
      if (!a) return;
      var u = new URL(a.href, location.href);
      if (u.hostname === "app.gatebill.it" || /^\/app\//.test(u.pathname)) track("click", (u.hash || u.pathname) + " · " + (a.innerText || "").trim().slice(0, 60));
      else if (u.hostname === "apps.apple.com" || u.hostname === "play.google.com") track("click", "store · " + u.hostname);
    }, true);
    var decorate = function () {
      document.querySelectorAll("a[href]").forEach(function (el) {
        try {
          var u = new URL(el.getAttribute("href"), location.href);
          if (!(u.hostname === "app.gatebill.it" || (u.hostname === location.hostname && /^\/app\//.test(u.pathname)))) return;
          keys.forEach(function (k) { if (saved && saved[k]) u.searchParams.set(k, saved[k]); });
          if (saved && saved.ref) u.searchParams.set("utm_ref", saved.ref);
          if (sid) u.searchParams.set("gb_sid", sid);
          el.href = u.href;
        } catch (e) {}
      });
    };
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", decorate); else decorate();
  } catch (e) {}
})();
