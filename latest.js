/* "आज के एपिसोड" aur episode numbers latest.json se update karta hai.
   Publishing side: sirf latest.json ki ek row badlo, page edit ki zarurat nahi. */
(function () {
  var MONTHS = ["जनवरी","फ़रवरी","मार्च","अप्रैल","मई","जून","जुलाई","अगस्त","सितंबर","अक्टूबर","नवंबर","दिसंबर"];
  function hindiDate(iso) {
    var p = String(iso || "").split("-");
    if (p.length !== 3) return "";
    return parseInt(p[2], 10) + " " + MONTHS[parseInt(p[1], 10) - 1] + " " + p[0];
  }
  function slugFromHref(h) {
    var m = String(h || "").match(/([a-z0-9-]+)\.html/);
    return m ? m[1] : "";
  }
  function setField(card, field, text) {
    if (!text) return;
    var el = card.querySelector('[data-field="' + field + '"]');
    if (el) el.textContent = text;
  }
  fetch("/pocketfm/latest.json", { cache: "no-store" })
    .then(function (r) { return r.ok ? r.json() : null; })
    .then(function (data) {
      if (!data || !data.stories) return;
      var S = data.stories;

      /* 1) story page ka "आज के एपिसोड" card (.ep-card) aur koi .latest-card */
      var pageSlug = "";
      document.querySelectorAll(".ep-card, .latest-card").forEach(function (card) {
        var link = card.querySelector('[data-field="link"]');
        var slug = card.getAttribute("data-story") || slugFromHref(link && link.getAttribute("href"));
        var s = S[slug];
        if (!s) return;
        if (!pageSlug) pageSlug = slug;
        setField(card, "number", s.episode ? String(s.episode) : "");
        setField(card, "date", hindiDate(s.date || data.updated));
        setField(card, "title", s.title || "");
        setField(card, "teaser", s.teaser || "");
        if (link && s.link) link.href = s.link;
      });

      /* 2) index ke "आज के एपिसोड" cards */
      document.querySelectorAll("a.today").forEach(function (a) {
        var s = S[slugFromHref(a.getAttribute("href"))];
        if (!s) return;
        var ep = a.querySelector(".t-ep");
        if (ep) ep.textContent = "एपिसोड " + s.episode + (s.title ? " · " + s.title : "");
        var body = a.querySelector(".t-body");
        if (body && s.teaser && !body.querySelector(".t-teaser")) {
          var t = document.createElement("span");
          t.className = "t-teaser";
          t.textContent = s.teaser;
          t.style.cssText = "display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden;font-size:12.5px;line-height:1.45;opacity:.85;margin-top:5px";
          var go = body.querySelector(".t-go");
          if (go) body.insertBefore(t, go); else body.appendChild(t);
        }
      });

      /* 3) "अब तक N एपिसोड" — index ke cards/hero */
      Object.keys(S).forEach(function (slug) {
        var num = parseInt(S[slug].episode, 10);
        if (!num) return;
        document.querySelectorAll('a[href*="/pocketfm/' + slug + '.html"]').forEach(function (a) {
          var scope = a.closest(".story, .hero-slide");
          if (!scope) return;
          scope.querySelectorAll(".story-meta span, .meta span").forEach(function (sp) {
            if (sp.textContent.indexOf("एपिसोड") !== -1) sp.textContent = "अब तक " + num + " एपिसोड";
          });
        });
      });

      /* 4) story page ki "जानकारी" row */
      if (pageSlug && S[pageSlug]) {
        var s2 = S[pageSlug];
        document.querySelectorAll(".facts div").forEach(function (d) {
          if (/^अब तक\s*\d+/.test(d.textContent.trim())) {
            d.textContent = "अब तक " + s2.episode + " (" + hindiDate(s2.date || data.updated) + " तक)";
          }
        });
      }
    })
    .catch(function () { /* static text stays */ });
})();
