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

/* Home page slideshow: swipe or scroll, Previous/Next, arrow keys, autoplay that pauses on hover, focus or the pause button */
(function () {
  "use strict";
  var box = document.querySelector(".slideshow");
  if (!box) return;
  var track = box.querySelector(".slides");
  var slides = track.children;
  var now = box.querySelector(".ss-now");
  var playBtn = box.querySelector(".ss-play");
  var digits = document.documentElement.lang === "bn" ? "০১২৩৪৫৬৭৮৯" : null;
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var delay = parseInt(box.getAttribute("data-autoplay"), 10) || 6000;
  var timer = null, userPaused = reduce, hovering = false, target = 0;

  function num(n) { var s = String(n); return digits ? s.replace(/\d/g, function (d) { return digits[d]; }) : s; }
  function current() { return Math.round(track.scrollLeft / track.clientWidth); }
  function go(i) {
    var n = slides.length;
    i = (i + n) % n;
    target = i;
    now.textContent = num(i + 1);
    track.scrollTo({ left: i * track.clientWidth, behavior: reduce ? "auto" : "smooth" });
  }
  function update() { target = current(); now.textContent = num(target + 1); }
  function stop() { if (timer) { clearInterval(timer); timer = null; } }
  function start() {
    stop();
    if (userPaused || hovering || document.hidden) return;
    timer = setInterval(function () { go(target + 1); }, delay);
  }
  function setPaused(p) {
    userPaused = p;
    box.classList.toggle("paused", p);
    playBtn.setAttribute("aria-label", playBtn.getAttribute(p ? "data-label-play" : "data-label-pause"));
    if (p) stop(); else start();
  }

  box.querySelector(".ss-prev").addEventListener("click", function () { go(target - 1); start(); });
  box.querySelector(".ss-next").addEventListener("click", function () { go(target + 1); start(); });
  playBtn.addEventListener("click", function () { setPaused(!userPaused); });
  track.addEventListener("keydown", function (ev) {
    if (ev.key === "ArrowLeft") { ev.preventDefault(); go(target - 1); }
    if (ev.key === "ArrowRight") { ev.preventDefault(); go(target + 1); }
  });
  var t;
  track.addEventListener("scroll", function () { clearTimeout(t); t = setTimeout(update, 80); }, { passive: true });
  box.addEventListener("mouseenter", function () { hovering = true; stop(); });
  box.addEventListener("mouseleave", function () { hovering = false; start(); });
  box.addEventListener("focusin", function () { hovering = true; stop(); });
  box.addEventListener("focusout", function () { hovering = false; start(); });
  track.addEventListener("touchstart", function () { stop(); }, { passive: true });
  track.addEventListener("touchend", function () { start(); }, { passive: true });
  document.addEventListener("visibilitychange", start);
  window.addEventListener("resize", function () { go(target); });

  // Load the next photo early so it is ready when the slide moves
  track.addEventListener("scroll", function () {
    var nxt = slides[current() + 1];
    var img = nxt && nxt.querySelector("img[loading='lazy']");
    if (img) img.loading = "eager";
  }, { passive: true });

  if (reduce) box.classList.add("paused");
  start();
})();
