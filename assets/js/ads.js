/* Gulf Settlement Wire — ad loader. Adsterra wired 5 Dec 2026 (site 6255168).
   page-top = 728x90 banner · page-bottom = 300x250 banner + Native banner
   (below content). Empty slots remove themselves — nothing shows.
   Per-placement invoke keys wired 11 Dec 2026 (9 Dec harvest 32674861/63/64): Native key was wrongly reused for banners before. */
window.ADS_CONFIG = {
  slots: {
    "page-top": "<script>atOptions={'key':'05d2c4a420a9b96dc4e5eec82e2d0223','format':'iframe','height':90,'width':728,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/05d2c4a420a9b96dc4e5eec82e2d0223/invoke.js\"></script>",
    "in-content": "<script>atOptions={'key':'02e4076739a48298639453ae11aa361d','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/02e4076739a48298639453ae11aa361d/invoke.js\"></script>",
    "page-bottom": "<script>atOptions={'key':'02e4076739a48298639453ae11aa361d','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/02e4076739a48298639453ae11aa361d/invoke.js\"></script><script async fetchpriority=\"high\" data-cfasync=\"false\" src=\"https://bauval.org/21/d7efeacaa437f87a54b8346e24cb149d/invoke.js\"></script><div id=\"container-d7efeacaa437f87a54b8346e24cb149d\"></div>"
  }
};
(function () {
  var cfg = window.ADS_CONFIG || { slots: {} };
  function fill(slot) {
    var code = cfg.slots[slot.getAttribute("data-slot")];
    if (!code) return false;
    var label = document.createElement("div");
    label.className = "ad-label";
    label.textContent = "Advertisement";
    slot.appendChild(label);
    var box = document.createElement("div");
    box.innerHTML = code;
    slot.appendChild(box);
    /* Adsterra codes are script tags — re-run them so they execute */
    box.querySelectorAll("script").forEach(function (old) {
      var s = document.createElement("script");
      for (var i = 0; i < old.attributes.length; i++) {
        s.setAttribute(old.attributes[i].name, old.attributes[i].value);
      }
      s.textContent = old.textContent;
      old.replaceWith(s);
    });
    slot.classList.add("filled");
    return true;
  }
  function run() {
    document.querySelectorAll(".ad-slot[data-slot]").forEach(function (slot) {
      if (!fill(slot)) {
        /* No code yet: remove the empty slot so no blank box ever shows */
        setTimeout(function () { slot.remove(); }, 4500);
      }
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else { run(); }
})();
