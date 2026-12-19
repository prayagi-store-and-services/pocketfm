/* Updates the "आज के एपिसोड में" block from data/latest.json.
   Publishing side: change one row per story in that file. No page edit needed. */
(function () {
  var MONTHS = ["जनवरी","फ़रवरी","मार्च","अप्रैल","मई","जून","जुलाई","अगस्त","सितंबर","अक्टूबर","नवंबर","दिसंबर"];
  function hindiDate(iso) {
    var p = String(iso || "").split("-");
    if (p.length !== 3) return "";
    return parseInt(p[2], 10) + " " + MONTHS[parseInt(p[1], 10) - 1] + " " + p[0];
  }
  fetch("/pocketfm/latest.json", { cache: "no-store" })
    .then(function (r) { return r.ok ? r.json() : null; })
    .then(function (data) {
      if (!data || !data.stories) return;
      document.querySelectorAll(".latest-card").forEach(function (card) {
        var s = data.stories[card.getAttribute("data-story")];
        if (!s) return;
        var set = function (field, text) {
          if (!text) return;
          var el = card.querySelector('[data-field="' + field + '"]');
          if (el) el.textContent = text;
        };
        set("number", s.episode ? String(s.episode) : "");
        set("date", hindiDate(s.date || data.updated));
        set("title", s.title || "");
        set("teaser", s.teaser || "");
        var link = card.querySelector('[data-field="link"]');
        if (link && s.link) link.href = s.link;
      });
    })
    .catch(function () { /* static text stays */ });
})();
