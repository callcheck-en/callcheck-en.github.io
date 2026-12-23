(function () {
  "use strict";

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  function norm(value) {
    return (value || "").toLowerCase().replace(/[\s\-().+]/g, "");
  }

  function digitsOnly(value) {
    return (value || "").replace(/\D/g, "");
  }

  // 1-800-829-1040 and 8008291040 are the same line.
  function national(value) {
    var d = digitsOnly(value);
    return d.length === 11 && d.charAt(0) === "1" ? d.slice(1) : d;
  }

  function formatNumber(value) {
    var d = national(value);
    return d.length === 10 ? d.slice(0, 3) + "-" + d.slice(3, 6) + "-" + d.slice(6) : d;
  }

  function looksNumeric(q) {
    return /^\d{7,15}$/.test(q);
  }

  var grid = document.getElementById("num-grid");
  var input = document.getElementById("q");
  var resultLine = document.getElementById("result-line");
  var empty = document.getElementById("empty");
  var emptyLead = document.getElementById("empty-lead");
  var unlisted = document.getElementById("unlisted");
  var suggestBtn = document.getElementById("suggest-btn");
  var lookalike = document.getElementById("lookalike");
  var lookalikeTitle = document.getElementById("lookalike-title");
  var lookalikeBody = document.getElementById("lookalike-body");
  var lookalikeOfficial = document.getElementById("lookalike-official");
  var catChips = Array.prototype.slice.call(document.querySelectorAll(".chip-cat"));
  var countryChips = Array.prototype.slice.call(document.querySelectorAll(".chip-country"));
  var currentCat = "all";
  var currentCountry = "all";

  var cards = grid ? Array.prototype.slice.call(grid.querySelectorAll(".num-card")) : [];
  // Cards for the "Other numbers" on a detail page belong to that page's listing,
  // so they answer a search but stay out of the browse grid.
  var listed = cards.filter(function (c) { return !c.hasAttribute("data-other"); });
  var total = listed.length;

  function labelFor(list) {
    var active = list.filter(function (c) { return c.classList.contains("is-active"); })[0];
    return active ? active.textContent.replace(/\s+\d+$/, "").trim() : "";
  }

  function clearLookalike() {
    if (lookalike) lookalike.hidden = true;
  }

  // A number that is one digit away from a published line is the scam pattern, not a tantrum.
  function showLookalike(q) {
    if (!lookalike) return;
    var nd = national(q);
    if (nd.length !== 10) { clearLookalike(); return; }
    var hit = null;
    for (var i = 0; i < cards.length; i += 1) {
      var d = cards[i].getAttribute("data-digits") || "";
      if (d.length !== nd.length || d === nd) continue;
      var diffs = 0;
      for (var j = 0; j < d.length; j += 1) {
        if (d.charAt(j) !== nd.charAt(j)) {
          diffs += 1;
          if (diffs > 1) break;
        }
      }
      if (diffs === 1) { hit = cards[i]; break; }
    }
    if (!hit) { clearLookalike(); return; }
    var brand = hit.getAttribute("data-name") || "an official line";
    var official = hit.getAttribute("data-phone") || "";
    if (lookalikeTitle) {
      lookalikeTitle.innerHTML = "Close to " + esc(brand) + " (" + esc(official) +
        "), but not the same — likely a lookalike scam.";
    }
    if (lookalikeBody) {
      lookalikeBody.textContent = "You searched " + formatNumber(q) +
        ". One digit differs from the number " + brand + " publishes. Scam operations buy numbers like this on purpose, " +
        "and caller ID shows exactly what they paid for. Do not call it back or reply to its text: open the official entry " +
        "and dial the published number yourself.";
    }
    if (lookalikeOfficial) {
      lookalikeOfficial.setAttribute("href", hit.getAttribute("href"));
      lookalikeOfficial.textContent = "Open the " + brand + " entry";
    }
    lookalike.hidden = false;
  }

  function filter() {
    if (!grid) return;
    var raw = input ? input.value.trim() : "";
    var q = norm(raw);
    var shown = 0;
    cards.forEach(function (card) {
      var isOther = card.hasAttribute("data-other");
      var hay = norm(card.getAttribute("data-search"));
      var okCat = currentCat === "all" || card.getAttribute("data-cat") === currentCat;
      var okCountry = currentCountry === "all" || card.getAttribute("data-country") === currentCountry;
      var okText = !q || hay.indexOf(q) !== -1;
      // Other numbers only surface while a search is running.
      var show = okCat && okCountry && okText && (!!q || !isOther);
      card.hidden = !show;
      if (show) shown += 1;
    });

    var numeric = looksNumeric(q);
    if (empty) empty.hidden = shown !== 0;

    if (resultLine) {
      if (q) {
        resultLine.innerHTML = "<b>" + shown + "</b> result" + (shown === 1 ? "" : "s") +
          " for &ldquo;" + esc(raw) + "&rdquo;";
      } else if (currentCat !== "all" || currentCountry !== "all") {
        var parts = [];
        if (currentCountry !== "all") parts.push(esc(labelFor(countryChips)));
        if (currentCat !== "all") parts.push(esc(labelFor(catChips)));
        resultLine.innerHTML = parts.join(" &middot; ") + " &mdash; <b>" + shown + "</b> number" + (shown === 1 ? "" : "s");
      } else {
        resultLine.innerHTML = "Showing all <b>" + total + "</b> numbers";
      }
    }

    if (!q) {
      clearLookalike();
      if (emptyLead) emptyLead.hidden = false;
      if (unlisted) unlisted.hidden = true;
      return;
    }

    if (shown === 0 && numeric) {
      showLookalike(q);
      if (emptyLead) emptyLead.hidden = true;
      if (unlisted) unlisted.hidden = false;
      if (suggestBtn) suggestBtn.setAttribute("href", "./contact.html?number=" + national(q));
    } else {
      clearLookalike();
      if (emptyLead) emptyLead.hidden = false;
      if (unlisted) unlisted.hidden = true;
    }
  }

  catChips.forEach(function (chip) {
    chip.addEventListener("click", function () {
      catChips.forEach(function (c) { c.classList.remove("is-active"); });
      chip.classList.add("is-active");
      currentCat = chip.getAttribute("data-cat") || "all";
      filter();
    });
  });

  countryChips.forEach(function (chip) {
    chip.addEventListener("click", function () {
      countryChips.forEach(function (c) { c.classList.remove("is-active"); });
      chip.classList.add("is-active");
      currentCountry = chip.getAttribute("data-country") || "all";
      filter();
    });
  });

  if (input) {
    input.addEventListener("input", filter);
    var form = document.getElementById("search-form");
    if (form) {
      form.addEventListener("submit", function (e) {
        e.preventDefault();
        filter();
        var first = grid && grid.querySelector(".num-card:not([hidden])");
        if (lookalike && !lookalike.hidden) {
          lookalike.scrollIntoView({ behavior: "smooth", block: "center" });
        } else if (first) {
          first.scrollIntoView({ behavior: "smooth", block: "center" });
        }
      });
    }
    var params = new URLSearchParams(window.location.search);
    var q = params.get("q");
    if (q) {
      input.value = q;
      filter();
    }
    var country = params.get("country");
    if (country === "US" || country === "CA") {
      countryChips.forEach(function (c) {
        c.classList.toggle("is-active", c.getAttribute("data-country") === country);
      });
      currentCountry = country;
    }
    // Draw the starting state: one card per listed number, "other numbers" wait for a search.
    filter();
  }

  // A number offered from the lookup arrives here so the mail it opens already names it.
  var suggest = document.getElementById("suggest");
  if (suggest) {
    var wanted = new URLSearchParams(window.location.search).get("number");
    var digits = national(wanted || "");
    if (digits.length >= 7) {
      var pretty = formatNumber(digits);
      var label = document.getElementById("suggest-number");
      if (label) label.textContent = pretty;
      var mail = document.getElementById("suggest-mail");
      if (mail) {
        mail.setAttribute("href", "mailto:hello@harutest.com" +
          "?subject=" + encodeURIComponent("[Number] " + pretty) +
          "&body=" + encodeURIComponent(
            "Number: " + pretty + "\n\nWho it belongs to:\nThe page on their own site that prints it:\n\n"));
      }
      suggest.hidden = false;
    }
  }

  // number copy
  Array.prototype.forEach.call(document.querySelectorAll("[data-copy]"), function (btn) {
    btn.addEventListener("click", function () {
      var value = btn.getAttribute("data-copy");
      var done = function () {
        btn.classList.add("is-copied");
        btn.setAttribute("aria-label", "Copied");
        setTimeout(function () {
          btn.classList.remove("is-copied");
          btn.setAttribute("aria-label", "Copy phone number");
        }, 1600);
      };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(value).then(done, function () {});
      } else {
        var ta = document.createElement("textarea");
        ta.value = value;
        document.body.appendChild(ta);
        ta.select();
        try { document.execCommand("copy"); done(); } catch (err) {}
        document.body.removeChild(ta);
      }
    });
  });
  // ------------------------------------------------------------- directory page
  // The directory lists every organisation once. These controls filter that same
  // list in place; the form still points at the home lookup when JavaScript is off.
  var dirListing = document.getElementById("dir-listing");
  if (dirListing) {
    var dirRows = Array.prototype.slice.call(dirListing.querySelectorAll(".dir-row[data-search]"));
    var dirBlocks = Array.prototype.slice.call(dirListing.querySelectorAll(".dir-block"));
    var dirInput = document.getElementById("dir-q");
    var dirForm = document.getElementById("dir-search-form");
    var dirResult = document.getElementById("dir-result-line");
    var dirEmpty = document.getElementById("dir-empty");
    var dirCatChips = Array.prototype.slice.call(document.querySelectorAll(".dir-chip-cat"));
    var dirCountryChips = Array.prototype.slice.call(document.querySelectorAll(".dir-chip-country"));
    var dirCat = "all";
    var dirCountry = "all";
    var dirTotal = dirRows.length;

    var dirFilter = function () {
      var raw = dirInput ? dirInput.value.trim() : "";
      var q = norm(raw);
      var shown = 0;

      dirRows.forEach(function (row) {
        var okCat = dirCat === "all" || row.getAttribute("data-cat") === dirCat;
        var okCountry = dirCountry === "all" || row.getAttribute("data-country") === dirCountry;
        var okText = !q || norm(row.getAttribute("data-search")).indexOf(q) !== -1;
        var show = okCat && okCountry && okText;
        row.hidden = !show;
        if (show) shown += 1;
      });

      dirBlocks.forEach(function (block) {
        var rows = Array.prototype.slice.call(block.querySelectorAll(".dir-row[data-search]"));
        var visible = rows.filter(function (r) { return !r.hidden; }).length;
        block.hidden = visible === 0;
        var count = block.querySelector(".dir-count");
        if (count) {
          var full = Number(block.getAttribute("data-count")) || rows.length;
          count.textContent = visible === full ? full + " numbers" : visible + " of " + full;
        }
      });

      if (dirEmpty) dirEmpty.hidden = shown !== 0;

      if (dirResult) {
        var activeParts = [];
        if (dirCountry !== "all") {
          var cc = dirCountryChips.filter(function (c) { return c.classList.contains("is-active"); })[0];
          if (cc) activeParts.push(esc(cc.textContent.replace(/\s+\d+$/, "").trim()));
        }
        if (dirCat !== "all") {
          var ac = dirCatChips.filter(function (c) { return c.classList.contains("is-active"); })[0];
          if (ac) activeParts.push(esc(ac.textContent.replace(/\s+\d+$/, "").trim()));
        }
        var prefix = activeParts.length ? activeParts.join(" &middot; ") + " &mdash; " : "";
        if (q) {
          dirResult.innerHTML = prefix + "<b>" + shown + "</b> of " + dirTotal + " numbers match &ldquo;" + esc(raw) + "&rdquo;";
        } else if (activeParts.length) {
          dirResult.innerHTML = prefix + "<b>" + shown + "</b> of " + dirTotal + " numbers";
        } else {
          dirResult.innerHTML = "Showing all <b>" + dirTotal + "</b> numbers";
        }
      }
    };

    dirCatChips.forEach(function (chip) {
      chip.addEventListener("click", function () {
        dirCatChips.forEach(function (c) { c.classList.remove("is-active"); });
        chip.classList.add("is-active");
        dirCat = chip.getAttribute("data-cat") || "all";
        dirFilter();
      });
    });

    dirCountryChips.forEach(function (chip) {
      chip.addEventListener("click", function () {
        dirCountryChips.forEach(function (c) { c.classList.remove("is-active"); });
        chip.classList.add("is-active");
        dirCountry = chip.getAttribute("data-country") || "all";
        dirFilter();
      });
    });

    if (dirInput) {
      dirInput.addEventListener("input", dirFilter);
    }
    if (dirForm) {
      dirForm.addEventListener("submit", function (e) {
        e.preventDefault();
        dirFilter();
      });
    }

    var dirParams = new URLSearchParams(window.location.search);
    var dirQ = dirParams.get("q");
    if (dirQ && dirInput) dirInput.value = dirQ;
    var dirCatParam = dirParams.get("cat");
    if (dirCatParam) {
      dirCatChips.forEach(function (c) {
        c.classList.toggle("is-active", c.getAttribute("data-cat") === dirCatParam);
      });
      dirCat = dirCatParam;
    }
    var dirCountryParam = dirParams.get("country");
    if (dirCountryParam === "US" || dirCountryParam === "CA") {
      dirCountryChips.forEach(function (c) {
        c.classList.toggle("is-active", c.getAttribute("data-country") === dirCountryParam);
      });
      dirCountry = dirCountryParam;
    }
    dirFilter();
  }

})();
