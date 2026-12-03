/* Read-along for the web edition.

   On a chapter page, adds a player for that chapter's narration and highlights the
   paragraph (or list item, heading, table row, or command block) being read.
   Timings come from the audio renderer (build/audio/timing), shipped as
   read/audio/NN.json next to a small web copy of the MP3 (read/audio/NN.mp3).

   Narration text isn't identical to the page (numbers are spelled out, citations
   dropped, tables read row by row), so each spoken segment is matched to a page
   block by shared words, in reading order. Unmatched segments keep the previous
   highlight rather than guessing. */
(function () {
  "use strict";
  var h1 = document.querySelector("h1[id^='ch-']");
  if (!h1) return;
  var m = /^ch-(\d\d)$/.exec(h1.id);
  if (!m) return;
  var num = m[1];
  var base = "audio/" + num;
  var KEY = "readalong:" + num;

  fetch(base + ".json").then(function (r) {
    if (!r.ok) throw new Error("no audio");
    return r.json();
  }).then(setup).catch(function () { /* no narration for this page */ });

  var STOP = {};
  ("the and for that with this you your are was but not have has had they them their its " +
   "from into what when where which who will would can could about there here then than " +
   "been were it's isn't don't doesn't one two three").split(" ").forEach(function (w) { STOP[w] = 1; });

  function words(s) {
    var out = {}, n = 0;
    (s || "").toLowerCase().replace(/[’']/g, "'").split(/[^a-z']+/).forEach(function (w) {
      w = w.replace(/^'+|'+$/g, "");
      if (w.length > 2 && !STOP[w] && !out[w]) { out[w] = 1; n++; }
    });
    out.__n = n;
    return out;
  }

  function overlap(a, b) {
    if (!a.__n || !b.__n) return 0;
    var hit = 0;
    for (var w in a) if (w !== "__n" && b[w]) hit++;
    return hit / Math.min(a.__n, b.__n);
  }

  // Page blocks in reading order: the smallest elements that hold a spoken unit.
  function pageBlocks() {
    var sel = "h1, .subtitle, h2, h3, h4, p, li, tr, pre, .callout-label";
    var all = Array.prototype.slice.call(document.querySelectorAll(sel));
    return all.filter(function (el) {
      if (el.closest("nav, .sitenav, .suggest, .back-link, .readalong")) return false;
      if (el.matches(".callout-label") ) return true;
      if (el.closest(".callout-label")) return false;          // the label's own <p>
      if (el.tagName === "LI" && el.querySelector("p")) return false;  // use the <p> inside
      return (el.textContent || "").trim().length > 0;
    });
  }

  function align(segs, blocks) {
    var bw = blocks.map(function (b) { return words(b.textContent); });
    var cur = 0, map = [];
    for (var i = 0; i < segs.length; i++) {
      var kind = segs[i][0], sw = words(segs[i][1]);
      if (kind === "title" || kind === "subtitle") {           // chapter title lines go on the h1
        map.push(blocks.indexOf(h1) >= 0 ? blocks.indexOf(h1) : -1);
        continue;
      }
      var best = -1, score = 0;
      for (var j = cur; j < Math.min(blocks.length, cur + 14); j++) {
        var s = overlap(sw, bw[j]);
        if (s > score + 0.05) { score = s; best = j; }
      }
      if (best >= 0 && score >= 0.45) { map.push(best); cur = best; }
      else map.push(-1);
    }
    return map;
  }

  function fmt(t) {
    t = Math.max(0, Math.floor(t));
    var s = t % 60, mnt = Math.floor(t / 60) % 60, h = Math.floor(t / 3600);
    return (h ? h + ":" + (mnt < 10 ? "0" : "") : "") + mnt + ":" + (s < 10 ? "0" : "") + s;
  }

  function setup(data) {
    var segs = data.segments, blocks = pageBlocks(), map = align(segs, blocks);

    // Reading comes first: the page shows one small "Listen along" button, and the
    // player (with highlighting) only appears when someone asks for it.
    var wrap = document.createElement("div");
    wrap.className = "readalong-wrap";
    var open = document.createElement("button");
    open.type = "button";
    open.className = "ra-open";
    open.innerHTML = "&#127911; Listen along <span>(" + Math.round(data.duration / 60) + " min audio)</span>";
    wrap.appendChild(open);
    var bar = document.createElement("div");
    bar.className = "readalong";
    bar.hidden = true;
    bar.setAttribute("role", "region");
    bar.setAttribute("aria-label", "Listen to this chapter");
    bar.innerHTML =
      '<button type="button" class="ra-play" aria-label="Play narration">&#9654; Listen</button>' +
      '<span class="ra-time" aria-live="off">0:00 / ' + fmt(data.duration) + '</span>' +
      '<input class="ra-seek" type="range" min="0" max="' + Math.round(data.duration) + '" step="1" value="0" aria-label="Position">' +
      '<select class="ra-speed" aria-label="Speed">' +
      '<option value="0.85">0.85&times;</option><option value="1" selected>1&times;</option>' +
      '<option value="1.15">1.15&times;</option><option value="1.3">1.3&times;</option><option value="1.5">1.5&times;</option></select>' +
      '<label class="ra-follow"><input type="checkbox" checked> Follow along</label>' +
      '<button type="button" class="ra-close" aria-label="Close the player and stop the narration">&times;</button>';
    wrap.appendChild(bar);
    var sub = h1.nextElementSibling && h1.nextElementSibling.matches(".subtitle") ? h1.nextElementSibling : h1;
    sub.parentNode.insertBefore(wrap, sub.nextSibling);

    var audio = new Audio();
    audio.preload = "none";
    audio.src = base + ".mp3";
    var play = bar.querySelector(".ra-play"), time = bar.querySelector(".ra-time"),
        seek = bar.querySelector(".ra-seek"), speed = bar.querySelector(".ra-speed"),
        follow = bar.querySelector(".ra-follow input");
    var active = null, lastUserScroll = 0, autoScrolling = false, started = false, pending = null;

    // The audio isn't fetched until it's needed, and a seek before it has loaded is
    // ignored by browsers, so hold the target and apply it once the metadata arrives.
    function seekTo(t) {
      if (audio.readyState >= 1) audio.currentTime = t;
      else { pending = t; audio.load(); }
    }
    audio.addEventListener("loadedmetadata", function () {
      if (pending !== null) { audio.currentTime = pending; pending = null; }
    });

    var saved = parseFloat(localStorage.getItem(KEY) || "0");
    if (saved > 5 && saved < data.duration - 10) {
      time.textContent = "Resume at " + fmt(saved) + " / " + fmt(data.duration);
    }

    function live() { return document.body.classList.contains("ra-live"); }
    open.addEventListener("click", function () {
      open.hidden = true;
      bar.hidden = false;
      document.body.classList.add("ra-live");
      play.click();
      play.focus();
    });
    bar.querySelector(".ra-close").addEventListener("click", function () {
      audio.pause();
      document.body.classList.remove("ra-live");
      highlight(-1);
      bar.hidden = true;
      open.hidden = false;
      open.focus();
    });

    play.addEventListener("click", function () {
      if (audio.paused) {
        if (!started && saved > 5 && saved < data.duration - 10) seekTo(saved);
        started = true;
        document.body.classList.add("ra-live");
        audio.play();
      } else audio.pause();
    });
    audio.addEventListener("play", function () { play.innerHTML = "&#10074;&#10074; Pause"; play.setAttribute("aria-label", "Pause narration"); });
    audio.addEventListener("pause", function () {
      play.innerHTML = "&#9654; Listen"; play.setAttribute("aria-label", "Play narration");
      localStorage.setItem(KEY, String(audio.currentTime));
    });
    audio.addEventListener("ended", function () { localStorage.removeItem(KEY); highlight(-1); });
    speed.addEventListener("change", function () { audio.playbackRate = parseFloat(speed.value); });
    seek.addEventListener("input", function () { seekTo(parseFloat(seek.value)); started = true; highlight(segAt(parseFloat(seek.value))); });

    function segAt(t) {                       // last segment that has started by time t
      var lo = 0, hi = segs.length - 1, ans = -1;
      while (lo <= hi) {
        var mid = (lo + hi) >> 1;
        if (segs[mid][2] <= t + 0.05) { ans = mid; lo = mid + 1; } else hi = mid - 1;
      }
      return ans;
    }

    function highlight(i) {
      var el = null;
      if (!live()) i = -1;
      for (var k = i; k >= 0; k--) if (map[k] >= 0) { el = blocks[map[k]]; break; }
      if (el === active) return;
      if (active) active.classList.remove("ra-on");
      active = el;
      if (!el) return;
      el.classList.add("ra-on");
      if (follow.checked && Date.now() - lastUserScroll > 4000) {
        var r = el.getBoundingClientRect(), vh = window.innerHeight;
        if (r.top < vh * 0.15 || r.bottom > vh * 0.85) {
          autoScrolling = true;
          var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
          el.scrollIntoView({ block: "center", behavior: reduce ? "auto" : "smooth" });
          setTimeout(function () { autoScrolling = false; }, 800);
        }
      }
    }

    function tick() {
      var t = audio.currentTime;
      time.textContent = fmt(t) + " / " + fmt(data.duration);
      if (document.activeElement !== seek) seek.value = Math.round(t);
      highlight(segAt(t));
      if (!audio.paused) requestAnimationFrame(tick);
    }
    audio.addEventListener("play", function () { requestAnimationFrame(tick); });
    audio.addEventListener("seeked", tick);
    setInterval(function () { if (!audio.paused) localStorage.setItem(KEY, String(audio.currentTime)); }, 5000);

    ["wheel", "touchmove", "keydown"].forEach(function (ev) {
      window.addEventListener(ev, function (e) {
        if (ev === "keydown" && !/^(Arrow|Page|Home|End| )/.test(e.key)) return;
        if (!autoScrolling) lastUserScroll = Date.now();
      }, { passive: true });
    });

    // Once listening has started, clicking a paragraph jumps the narration there.
    var first = {};
    for (var i = segs.length - 1; i >= 0; i--) if (map[i] >= 0) first[map[i]] = i;
    blocks.forEach(function (el, bi) {
      if (first[bi] === undefined) return;
      el.classList.add("ra-seekable");
      el.addEventListener("click", function (e) {
        if (!live() || e.target.closest("a, button, input, select, label")) return;
        if (window.getSelection && String(window.getSelection()).length) return;
        seekTo(segs[first[bi]][2]);
        lastUserScroll = 0;
        if (audio.paused) audio.play();
      });
    });

    if ("mediaSession" in navigator) {
      navigator.mediaSession.metadata = new MediaMetadata({
        title: document.title, artist: "Jarnold B. Poppins", album: "It Came From Beyond the 7th Layer"
      });
    }
  }
})();
