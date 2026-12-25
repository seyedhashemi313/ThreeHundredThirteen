(function () {
  "use strict";
  const selector = document.getElementById("languageSelect");
  if (!selector) return;
  const allowed = new Set(["en", "fa", "ar", "ur"]);
  const body = document.body;
  const base = (body.dataset.baseUrl || "/ThreeHundredThirteen").replace(/\/$/, "");
  const pageType = body.dataset.pageType || "documentation";
  const destinations = {
    landing: {
      en: base + "/landing/en.html",
      fa: base + "/",
      ar: base + "/landing/ar.html",
      ur: base + "/landing/ur.html"
    },
    startHere: {
      en: base + "/start-here/en.html",
      fa: base + "/start-here/fa.html",
      ar: base + "/start-here/ar.html",
      ur: base + "/start-here/ur.html"
    },
    why313: {
      en: base + "/why-313/en.html",
      fa: base + "/why-313/fa.html",
      ar: base + "/why-313/ar.html",
      ur: base + "/why-313/ur.html"
    },
    documentation: {
      en: base + "/requirements/en/index.html",
      fa: base + "/requirements/fa/index.html",
      ar: base + "/requirements/ar/index.html",
      ur: base + "/requirements/ur/index.html"
    }
  };
  selector.addEventListener("change", function () {
    const language = selector.value;
    if (!allowed.has(language)) return;
    const route = destinations[pageType] || destinations.documentation;
    window.location.assign(route[language]);
  });
})();