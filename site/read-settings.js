/* Reading settings for the web edition: an optional panel, off by default.

   Font (the book's default, Atkinson Hyperlegible, OpenDyslexic, or the device's own
   sans-serif), text size, spacing, and plain emphasis. Choices follow the British
   Dyslexia Association's style guidance and are stored on this device only. */
(function () {
  "use strict";
  var KEY = "readsettings";
  var root = document.documentElement;
  var DEFAULTS = { font: "book", size: "100", spacing: "normal", emphasis: "italic" };
  var OPTIONS = {
    font: [["book", "Book (default)"], ["atkinson", "Atkinson Hyperlegible"],
           ["opendyslexic", "OpenDyslexic"], ["sans", "Device sans-serif"]],
    size: [["100", "Normal"], ["115", "Large"], ["130", "Larger"]],
    spacing: [["normal", "Normal"], ["wide", "Wide (letters, words, lines; no hyphenation)"]],
    emphasis: [["italic", "Italics"], ["bold", "Bold instead of italics"]]
  };
  var LABELS = { font: "Font", size: "Text size", spacing: "Spacing", emphasis: "Emphasis" };

  // Storage can be disabled, full, or private, and saved values can be stale or
  // malformed. Every access is guarded, and only known options are accepted.
  var store = {
    get: function (k) { try { return window.localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { window.localStorage.setItem(k, v); return true; } catch (e) { return false; } },
    del: function (k) { try { window.localStorage.removeItem(k); } catch (e) { /* ignore */ } }
  };
  function allowed(k, v) {
    return OPTIONS[k] && OPTIONS[k].some(function (o) { return o[0] === v; });
  }
  function load() {
    var out = {}, raw = null;
    try { raw = JSON.parse(store.get(KEY) || "{}"); } catch (e) { raw = {}; }
    Object.keys(DEFAULTS).forEach(function (k) {
      out[k] = raw && typeof raw === "object" && allowed(k, raw[k]) ? raw[k] : DEFAULTS[k];
    });
    return out;
  }
  function apply(s) {
    Object.keys(DEFAULTS).forEach(function (k) {
      if (s[k] === DEFAULTS[k]) root.removeAttribute("data-rs-" + k);
      else root.setAttribute("data-rs-" + k, s[k]);
    });
  }
  var settings = load();
  apply(settings);

  function build() {
    var host = document.querySelector("p.back-link");
    if (!host) return;
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "rs-open";
    btn.setAttribute("aria-expanded", "false");
    btn.setAttribute("aria-controls", "rs-panel");
    btn.innerHTML = '<span aria-hidden="true">Aa</span> Reading settings';
    host.appendChild(btn);

    var panel = document.createElement("div");
    panel.id = "rs-panel";
    panel.className = "rs-panel";
    panel.hidden = true;
    panel.setAttribute("role", "group");
    panel.setAttribute("aria-label", "Reading settings");
    var html = "";
    Object.keys(OPTIONS).forEach(function (k) {
      html += '<fieldset><legend>' + LABELS[k] + "</legend>";
      OPTIONS[k].forEach(function (o) {
        html += '<label><input type="radio" name="rs-' + k + '" value="' + o[0] + '"' +
                (settings[k] === o[0] ? " checked" : "") + "> " + o[1] + "</label>";
      });
      html += "</fieldset>";
    });
    html += '<p class="rs-note">Research on dyslexia fonts is mixed, so try a few: ' +
            'spacing and size help many readers more than the font does. <span class="rs-saved" role="status" aria-live="polite">Saved on this device.</span></p>' +
            '<div class="rs-actions"><button type="button" class="rs-reset">Reset</button>' +
            '<button type="button" class="rs-done">Done</button></div>';
    panel.innerHTML = html;
    host.parentNode.insertBefore(panel, host.nextSibling);
    var note = panel.querySelector(".rs-saved");

    function toggle(show) {
      panel.hidden = !show;
      btn.setAttribute("aria-expanded", show ? "true" : "false");
      if (show) { var f = panel.querySelector("input:checked"); if (f) f.focus(); } else btn.focus();
    }
    btn.addEventListener("click", function () { toggle(panel.hidden); });
    panel.querySelector(".rs-done").addEventListener("click", function () { toggle(false); });
    panel.addEventListener("keydown", function (e) { if (e.key === "Escape") toggle(false); });
    panel.addEventListener("change", function (e) {
      var m = /^rs-(\w+)$/.exec(e.target.name || "");
      if (!m) return;
      if (!allowed(m[1], e.target.value)) return;
      settings[m[1]] = e.target.value;
      apply(settings);
      var ok = store.set(KEY, JSON.stringify(settings));
      note.textContent = ok ? "Saved on this device." : "Applied to this page. Your browser isn't letting it be saved, so it won't carry to other pages.";
    });
    panel.querySelector(".rs-reset").addEventListener("click", function () {
      settings = Object.assign({}, DEFAULTS);
      apply(settings);
      store.del(KEY);
      Array.prototype.forEach.call(panel.querySelectorAll("input"), function (i) {
        i.checked = settings[i.name.slice(3)] === i.value;
      });
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", build);
  else build();
})();
