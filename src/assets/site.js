/* People's Welfare Foundation — small site script (menu, dropdowns, gallery filter, lightbox) */
(function () {
  "use strict";

  // Mobile menu
  var menuBtn = document.querySelector(".menu-btn");
  var nav = document.getElementById("site-nav");
  if (menuBtn && nav) {
    menuBtn.addEventListener("click", function () {
      var open = menuBtn.getAttribute("aria-expanded") === "true";
      menuBtn.setAttribute("aria-expanded", String(!open));
      nav.classList.toggle("open", !open);
    });
  }

  // Dropdowns
  var toggles = Array.prototype.slice.call(document.querySelectorAll(".nav-toggle"));
  function closeAll(except) {
    toggles.forEach(function (t) { if (t !== except) t.setAttribute("aria-expanded", "false"); });
  }
  toggles.forEach(function (t) {
    t.addEventListener("click", function (ev) {
      ev.stopPropagation();
      var open = t.getAttribute("aria-expanded") === "true";
      closeAll(t);
      t.setAttribute("aria-expanded", String(!open));
    });
  });
  document.addEventListener("click", function (ev) {
    if (!ev.target.closest(".has-sub")) closeAll();
  });
  document.addEventListener("keydown", function (ev) {
    if (ev.key === "Escape") {
      var openT = toggles.filter(function (t) { return t.getAttribute("aria-expanded") === "true"; })[0];
      closeAll();
      if (openT) openT.focus();
    }
  });

  // Remember language choice
  Array.prototype.forEach.call(document.querySelectorAll(".lang-switch"), function (a) {
    a.addEventListener("click", function () {
      try { localStorage.setItem("pwf-lang", a.getAttribute("data-lang")); } catch (e) { /* storage unavailable */ }
    });
  });

  // Gallery filter
  var chips = Array.prototype.slice.call(document.querySelectorAll(".chip-btn[data-filter]"));
  var albums = Array.prototype.slice.call(document.querySelectorAll(".album"));
  chips.forEach(function (chip) {
    chip.addEventListener("click", function () {
      var f = chip.getAttribute("data-filter");
      chips.forEach(function (c) { c.setAttribute("aria-pressed", String(c === chip)); });
      albums.forEach(function (a) { a.hidden = !(f === "all" || a.getAttribute("data-album") === f); });
    });
  });

  // Lightbox
  var dlg = document.querySelector("dialog.lightbox");
  if (!dlg || typeof dlg.showModal !== "function") return;
  var img = dlg.querySelector("img");
  var cap = dlg.querySelector("figcaption");
  var list = [];
  var idx = 0;

  function visibleLinks(group) {
    return Array.prototype.slice.call(document.querySelectorAll('a[data-lightbox="' + group + '"]')).filter(function (a) {
      var album = a.closest(".album");
      return !(album && album.hidden);
    });
  }
  function show(i) {
    idx = (i + list.length) % list.length;
    var a = list[idx];
    img.src = a.getAttribute("href");
    img.alt = a.getAttribute("data-caption") || "";
    cap.textContent = (a.getAttribute("data-caption") || "") + (list.length > 1 ? "  (" + (idx + 1) + " / " + list.length + ")" : "");
    var multi = list.length > 1;
    dlg.querySelector(".lb-prev").hidden = !multi;
    dlg.querySelector(".lb-next").hidden = !multi;
  }
  document.addEventListener("click", function (ev) {
    var a = ev.target.closest("a[data-lightbox]");
    if (!a || ev.metaKey || ev.ctrlKey || ev.shiftKey) return;
    ev.preventDefault();
    list = visibleLinks(a.getAttribute("data-lightbox"));
    dlg.showModal();
    show(list.indexOf(a));
  });
  dlg.querySelector(".lb-close").addEventListener("click", function () { dlg.close(); });
  dlg.querySelector(".lb-prev").addEventListener("click", function () { show(idx - 1); });
  dlg.querySelector(".lb-next").addEventListener("click", function () { show(idx + 1); });
  dlg.addEventListener("click", function (ev) { if (ev.target === dlg) dlg.close(); });
  dlg.addEventListener("keydown", function (ev) {
    if (ev.key === "ArrowLeft") show(idx - 1);
    if (ev.key === "ArrowRight") show(idx + 1);
  });
  dlg.addEventListener("close", function () { img.removeAttribute("src"); });

  // Swipe on touch screens
  var x0 = null;
  dlg.addEventListener("touchstart", function (ev) { x0 = ev.touches[0].clientX; }, { passive: true });
  dlg.addEventListener("touchend", function (ev) {
    if (x0 === null) return;
    var dx = ev.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 50) show(idx + (dx < 0 ? 1 : -1));
    x0 = null;
  });
})();
