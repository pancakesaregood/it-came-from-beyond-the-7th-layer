/* Read-along for the web edition.

   On a chapter page, adds an optional player for that chapter's narration and
   highlights the paragraph (or list item, heading, table row, or command block)
   being read. Timings come from the audio renderer (build/audio/timing), shipped
   as read/audio/NN.json next to a small web copy of the MP3 (read/audio/NN.mp3).

   Narration text isn't identical to the page (numbers are spelled out, citations
   dropped, tables read row by row), so each spoken segment is matched to a page
   block by shared words, in reading order. Unmatched segments keep the previous
   highlight rather than guessing.

   Failure is quiet: if anything about the narration is missing or broken, the page
   reads exactly as it would without this script. */
(function () {
  "use strict";
  var h1 = document.querySelector("h1[id^='ch-']");
  if (!h1) return;
  var m = /^ch-(\d\d)$/.exec(h1.id);
  if (!m) return;
  var num = m[1];
  var base = "audio/" + num;

  // Browser storage can be disabled, full, or private; never let that break the page.
  var store = {
    get: function (k) { try { return window.localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { window.localStorage.setItem(k, v); } catch (e) { /* not saved */ } },
    del: function (k) { try { window.localStorage.removeItem(k); } catch (e) { /* ignore */ } }
  };

  var probe = document.createElement("audio");
  if (!probe.canPlayType || !probe.canPlayType("audio/mpeg")) return;   // no MP3 support: no player

  fetch(base + ".json").then(function (r) {
    if (!r.ok) throw new Error("no audio");
    return r.json();
  }).then(function (data) {
    if (valid(data)) setup(data);
  }).catch(function () { /* no narration for this page */ });

  function valid(d) {
    if (!d || !isFinite(d.duration) || d.duration <= 0 || !Array.isArray(d.segments) || !d.segments.length) return false;
    var last = -1;
    for (var i = 0; i < d.segments.length; i++) {
      var s = d.segments[i];
      if (!Array.isArray(s) || s.length < 4 || typeof s[1] !== "string" || !isFinite(s[2]) || !isFinite(s[3])) return false;
      if (s[2] < last - 0.01 || s[3] < s[2] || s[3] > d.duration + 1) return false;   // times must run forward
      last = s[2];
    }
    return true;
  }

  // A short fingerprint of the narration, so a saved position from an older recording
  // of this chapter isn't reused after the text and timings change.
  function revision(d) {
    if (d.rev) return String(d.rev);
    var h = 0, s = d.duration + "|" + d.segments.length + "|" + d.segments.map(function (x) { return x[1]; }).join("|");
    for (var i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) | 0;
    return (h >>> 0).toString(36);
  }

  var STOP = {};
  ("the and for that with this you your are was but not have has had they them their its " +
   "from into what when where which who will would can could about there here then than " +
   "been were it's isn't don't doesn't one two three").split(" ").forEach(function (w) { STOP[w] = 1; });

  function words(s) {
    var out = {}, n = 0;
    // The narrator spells acronyms out ("D S C P"); join them back up before comparing.
    (s || "").replace(/(?:[A-Z] )+[A-Z]/g, function (x) { return x.replace(/ /g, ""); }).toLowerCase().replace(/[’']/g, "'").split(/[^a-z']+/).forEach(function (w) {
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
      if (el.closest("nav, .sitenav, .suggest, .back-link, .readalong, .rs-panel")) return false;
      if (el.matches(".callout-label")) return true;
      if (el.closest(".callout-label")) return false;                 // the label's own <p>
      if (el.tagName === "LI" && el.querySelector("p")) return false;  // use the <p> inside
      return (el.textContent || "").trim().length > 0;
    });
  }

  function letters(s) { return (s || "").toLowerCase().replace(/[^a-z]/g, ""); }

  function align(segs, blocks) {
    var bw = blocks.map(function (b) { return words(b.textContent); });
    var cur = 0, map = [], misses = 0;
    for (var i = 0; i < segs.length; i++) {
      var kind = segs[i][0], sw = words(segs[i][1]);
      if (kind === "title" || kind === "subtitle") {                  // chapter title lines go on the h1
        map.push(blocks.indexOf(h1));
        continue;
      }
      var best = -1, score = 0;
      for (var j = cur; j < Math.min(blocks.length, cur + 14); j++) {
        var s = overlap(sw, bw[j]);
        if (s > score + 0.05) { score = s; best = j; }
      }
      // Lost the place (a run of misses usually means an earlier false match jumped ahead):
      // look further, backward too, but demand a stronger match.
      if (!(best >= 0 && score >= 0.45) && misses >= 3) {
        for (var r = Math.max(0, cur - 40); r < Math.min(blocks.length, cur + 40); r++) {
          var rs = overlap(sw, bw[r]);
          if (rs >= 0.6 && rs > score + 0.05) { score = rs; best = r; }
        }
      }
      if (best >= 0 && score >= 0.45) { map.push(best); cur = best; misses = 0; continue; }
      misses++;
      // A heading made only of common words ("What you can do"): match it by its exact text.
      if (kind === "heading") {
        var want = letters(segs[i][1]), hit = -1;
        for (var h = cur; h < Math.min(blocks.length, cur + 14) && hit < 0; h++) {
          if (/^H[1-4]$/.test(blocks[h].tagName) && letters(blocks[h].textContent) === want) hit = h;
        }
        if (hit >= 0) { map.push(hit); cur = hit; continue; }
      }
      // Command and capture-frame lines are read one at a time: once a line has matched a
      // code block, the short lines after it stay on that block.
      var prev = map.length ? map[map.length - 1] : -1;
      if ((kind === "cmdline" || kind === "cmd") && prev >= 0 && blocks[prev].tagName === "PRE") { map.push(prev); continue; }
      map.push(-1);
    }
    return map;
  }

  function fmt(t) {
    t = Math.max(0, Math.floor(isFinite(t) ? t : 0));
    var s = t % 60, mnt = Math.floor(t / 60) % 60, h = Math.floor(t / 3600);
    return (h ? h + ":" + (mnt < 10 ? "0" : "") : "") + mnt + ":" + (s < 10 ? "0" : "") + s;
  }

  function setup(data) {
    var segs = data.segments, blocks = pageBlocks(), map = align(segs, blocks);
    var KEY = "readalong:" + num + ":" + revision(data);
    store.del("readalong:" + num);                                     // position saved before revisions existed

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
      '<button type="button" class="ra-prev" aria-label="Previous paragraph">&#9198;</button>' +
      '<button type="button" class="ra-next" aria-label="Next paragraph">&#9197;</button>' +
      '<span class="ra-time">0:00 / ' + fmt(data.duration) + '</span>' +
      '<input class="ra-seek" type="range" min="0" max="' + Math.round(data.duration) + '" step="1" value="0" aria-label="Position in the narration">' +
      '<select class="ra-speed" aria-label="Speed">' +
      '<option value="0.85">0.85&times;</option><option value="1" selected>1&times;</option>' +
      '<option value="1.15">1.15&times;</option><option value="1.3">1.3&times;</option><option value="1.5">1.5&times;</option></select>' +
      '<label class="ra-follow"><input type="checkbox" checked> Follow along</label>' +
      '<button type="button" class="ra-close" aria-label="Close the player and stop the narration">&times;</button>' +
      '<p class="ra-status" role="status" aria-live="polite"></p>';
    wrap.appendChild(bar);
    var sub = h1.nextElementSibling && h1.nextElementSibling.matches(".subtitle") ? h1.nextElementSibling : h1;
    sub.parentNode.insertBefore(wrap, sub.nextSibling);

    var audio = new Audio();
    audio.preload = "none";
    audio.src = base + ".mp3";
    var play = bar.querySelector(".ra-play"), time = bar.querySelector(".ra-time"),
        seek = bar.querySelector(".ra-seek"), speed = bar.querySelector(".ra-speed"),
        follow = bar.querySelector(".ra-follow input"), status = bar.querySelector(".ra-status");
    var active = null, lastUserScroll = 0, autoScrolling = false, started = false, pending = null;
    var raf = 0, saver = 0, drift = false;

    function say(msg, retry) {
      status.textContent = msg || "";
      if (retry) {
        var b = document.createElement("button");
        b.type = "button";
        b.className = "ra-retry";
        b.textContent = "Retry";
        b.addEventListener("click", function () { say(""); audio.load(); start(); });
        status.appendChild(document.createTextNode(" "));
        status.appendChild(b);
      }
    }

    // The audio isn't fetched until it's needed, and a seek before it has loaded is
    // ignored by browsers, so hold the target and apply it once the metadata arrives.
    function seekTo(t) {
      t = Math.max(0, Math.min(t, data.duration));
      if (audio.readyState >= 1) audio.currentTime = t;
      else { pending = t; if (audio.networkState === 0 || audio.networkState === 3) audio.load(); }
    }
    audio.addEventListener("loadedmetadata", function () {
      if (pending !== null) { audio.currentTime = pending; pending = null; }
      if (isFinite(audio.duration) && Math.abs(audio.duration - data.duration) > 3) {
        drift = true;
        say("The narration and its timings don't match for this chapter, so highlighting is off. The audio still plays.");
        highlight(-1);
      }
    });
    function showPaused() { play.innerHTML = "&#9654; Listen"; play.setAttribute("aria-label", "Play narration"); }
    audio.addEventListener("error", function () {
      stopLoop();
      showPaused();
      say("The narration couldn't be loaded. The text is all here; you can try again.", true);
    });
    audio.addEventListener("waiting", function () { if (!audio.paused) say("Loading the narration…"); });
    audio.addEventListener("playing", function () { if (!drift) say(""); });
    audio.addEventListener("stalled", function () { if (!audio.paused) say("The connection is slow. The narration will continue when it can."); });

    var saved = parseFloat(store.get(KEY) || "0");
    if (!(saved > 5 && saved < data.duration - 10)) saved = 0;
    if (saved) time.textContent = "Resume at " + fmt(saved) + " / " + fmt(data.duration);

    function live() { return document.body.classList.contains("ra-live"); }

    function start() {
      if (!started && saved) seekTo(saved);
      started = true;
      document.body.classList.add("ra-live");
      var p = audio.play();
      if (p && p.catch) p.catch(function (err) {
        showPaused();
        if (audio.error) return;                        // the load error already explained it
        if (err && err.name === "NotAllowedError") say("Press play to start the narration.");
        else if (err && err.name !== "AbortError") say("The narration couldn't start. You can try again.", true);
      });
    }

    open.addEventListener("click", function () {
      open.hidden = true;
      bar.hidden = false;
      document.body.classList.add("ra-live");
      start();
      play.focus();
    });
    bar.querySelector(".ra-close").addEventListener("click", function () {
      audio.pause();
      stopLoop();
      document.body.classList.remove("ra-live");
      highlight(-1);
      say("");
      bar.hidden = true;
      open.hidden = false;
      open.focus();
    });

    play.addEventListener("click", function () { if (audio.paused) start(); else audio.pause(); });
    audio.addEventListener("play", function () {
      play.innerHTML = "&#10074;&#10074; Pause"; play.setAttribute("aria-label", "Pause narration");
      startLoop();
    });
    audio.addEventListener("pause", function () {
      play.innerHTML = "&#9654; Listen"; play.setAttribute("aria-label", "Play narration");
      stopLoop();
      if (audio.currentTime > 5) store.set(KEY, String(audio.currentTime));
    });
    audio.addEventListener("ended", function () { store.del(KEY); highlight(-1); });
    speed.addEventListener("change", function () {
      var r = parseFloat(speed.value);
      if (isFinite(r) && r > 0) audio.playbackRate = r;
    });
    seek.addEventListener("input", function () {
      var t = parseFloat(seek.value);
      seekTo(t); started = true; highlight(segAt(t));
    });

    function segAt(t) {                                       // last segment that has started by time t
      var lo = 0, hi = segs.length - 1, ans = -1;
      while (lo <= hi) {
        var mid = (lo + hi) >> 1;
        if (segs[mid][2] <= t + 0.05) { ans = mid; lo = mid + 1; } else hi = mid - 1;
      }
      return ans;
    }

    function highlight(i) {
      var el = null;
      if (!live() || drift) i = -1;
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
      raf = 0;
      var t = audio.currentTime;
      time.textContent = fmt(t) + " / " + fmt(data.duration);
      if (document.activeElement !== seek) seek.value = Math.round(t);
      highlight(segAt(t));
      if (!audio.paused && live()) raf = requestAnimationFrame(tick);
    }
    function startLoop() {                                    // exactly one animation loop at a time
      if (!raf) raf = requestAnimationFrame(tick);
      if (!saver) saver = setInterval(function () { if (audio.currentTime > 5) store.set(KEY, String(audio.currentTime)); }, 5000);
    }
    function stopLoop() {
      if (raf) { cancelAnimationFrame(raf); raf = 0; }
      if (saver) { clearInterval(saver); saver = 0; }
    }
    audio.addEventListener("seeked", function () { if (!raf) tick(); });

    ["wheel", "touchmove", "keydown"].forEach(function (ev) {
      window.addEventListener(ev, function (e) {
        if (ev === "keydown" && !/^(Arrow|Page|Home|End| )/.test(e.key)) return;
        if (!autoScrolling) lastUserScroll = Date.now();
      }, { passive: true });
    });

    // Jumping by paragraph: by clicking a paragraph (pointer) or with the Previous and
    // Next buttons in the player (keyboard and screen readers), so paragraphs don't
    // need to be tab stops.
    var first = {}, order = [];
    for (var i = segs.length - 1; i >= 0; i--) if (map[i] >= 0) first[map[i]] = i;
    Object.keys(first).map(Number).sort(function (a, b) { return a - b; }).forEach(function (bi) { order.push(bi); });
    function jumpToBlock(bi) {
      seekTo(segs[first[bi]][2]);
      lastUserScroll = 0;
      highlight(first[bi]);
      if (audio.paused) start();
    }
    function step(dir) {
      var curBlock = active ? blocks.indexOf(active) : -1;
      var idx = order.indexOf(curBlock);
      var next = idx < 0 ? (dir > 0 ? 0 : -1) : idx + dir;
      if (next >= 0 && next < order.length) jumpToBlock(order[next]);
    }
    bar.querySelector(".ra-prev").addEventListener("click", function () { step(-1); });
    bar.querySelector(".ra-next").addEventListener("click", function () { step(1); });
    blocks.forEach(function (el, bi) {
      if (first[bi] === undefined) return;
      el.classList.add("ra-seekable");
      el.addEventListener("click", function (e) {
        if (!live() || drift || e.target.closest("a, button, input, select, label, summary")) return;
        if (window.getSelection && String(window.getSelection()).length) return;   // selecting text, not seeking
        jumpToBlock(bi);
      });
    });

    if ("mediaSession" in navigator && window.MediaMetadata) {
      try {
        navigator.mediaSession.metadata = new MediaMetadata({
          title: document.title, artist: "Jarnold B. Poppins", album: "It Came From Beyond the 7th Layer"
        });
      } catch (e) { /* optional */ }
    }
  }
})();
