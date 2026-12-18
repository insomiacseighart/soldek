// Contents dialog
(function () {
  var dlg = document.querySelector("dialog.contents");
  if (!dlg) return;
  document.querySelectorAll("[data-open-contents]").forEach(function (b) {
    b.addEventListener("click", function () { dlg.showModal(); });
  });
  dlg.querySelector(".close").addEventListener("click", function () { dlg.close(); });
  dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
})();

// Math (pandoc --katex output: <span class="math inline|display">TeX</span>)
(function () {
  if (!window.katex) return;
  document.querySelectorAll(".prose span.math").forEach(function (el) {
    try {
      katex.render(el.textContent, el, { displayMode: el.classList.contains("display"), throwOnError: false });
    } catch (e) {}
  });
})();

// Music player
(function () {
  var cards = Array.prototype.slice.call(document.querySelectorAll(".card[data-src]"));
  if (!cards.length) return;
  var audio = new Audio();
  var bar = document.querySelector(".player");
  var pp = bar.querySelector(".pp"), now = bar.querySelector(".now");
  var seek = bar.querySelector("input"), cur = bar.querySelector(".cur"), dur = bar.querySelector(".dur");
  var PLAY = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M7 4.5v15a1 1 0 0 0 1.5.86l12.5-7.5a1 1 0 0 0 0-1.72L8.5 3.64A1 1 0 0 0 7 4.5z"/></svg>';
  var PAUSE = '<svg viewBox="0 0 24 24" fill="currentColor"><rect x="6" y="4" width="4" height="16" rx="1"/><rect x="14" y="4" width="4" height="16" rx="1"/></svg>';
  var active = -1;
  function fmt(s) { if (!isFinite(s)) return "0:00"; s = Math.floor(s); return Math.floor(s / 60) + ":" + ("0" + (s % 60)).slice(-2); }

  // durations on the badges
  cards.forEach(function (c) {
    var b = c.querySelector(".badge[data-dur]");
    if (!b) return;
    var a = new Audio(); a.preload = "metadata"; a.src = c.dataset.src;
    a.addEventListener("loadedmetadata", function () { b.textContent = fmt(a.duration); });
  });

  function select(i) {
    if (i === active) { audio.paused ? audio.play() : audio.pause(); return; }
    if (active >= 0) cards[active].classList.remove("playing");
    active = i; cards[i].classList.add("playing");
    audio.src = cards[i].dataset.src; audio.play();
    now.textContent = cards[i].querySelector(".title").textContent;
    bar.classList.add("on"); document.body.classList.add("has-player");
  }
  cards.forEach(function (c, i) { c.addEventListener("click", function () { select(i); }); });
  pp.addEventListener("click", function () { if (active >= 0) audio.paused ? audio.play() : audio.pause(); });
  audio.addEventListener("play", function () { pp.innerHTML = PAUSE; });
  audio.addEventListener("pause", function () { pp.innerHTML = PLAY; });
  audio.addEventListener("loadedmetadata", function () { dur.textContent = fmt(audio.duration); });
  audio.addEventListener("timeupdate", function () {
    var p = audio.duration ? (audio.currentTime / audio.duration) * 100 : 0;
    seek.value = p; seek.style.setProperty("--p", p + "%"); cur.textContent = fmt(audio.currentTime);
  });
  seek.addEventListener("input", function () {
    if (audio.duration) audio.currentTime = (seek.value / 100) * audio.duration;
  });
  audio.addEventListener("ended", function () { if (active + 1 < cards.length) select(active + 1); });
  pp.innerHTML = PLAY;
})();
