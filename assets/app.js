(function () {
  "use strict";

  function norm(value) {
    return (value || "").toLowerCase().replace(/[\s\-().+]/g, "");
  }

  var grid = document.getElementById("num-grid");
  var input = document.getElementById("q");
  var resultLine = document.getElementById("result-line");
  var empty = document.getElementById("empty");
  var catChips = Array.prototype.slice.call(document.querySelectorAll(".chip-cat"));
  var countryChips = Array.prototype.slice.call(document.querySelectorAll(".chip-country"));
  var currentCat = "all";
  var currentCountry = "all";
  var total = grid ? grid.querySelectorAll(".num-card").length : 0;

  function escapeHtml(s) {
    return s.replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  function labelFor(list) {
    var active = list.filter(function (c) { return c.classList.contains("is-active"); })[0];
    return active ? active.textContent.replace(/\s+\d+$/, "").trim() : "";
  }

  function filter() {
    if (!grid) return;
    var q = norm(input ? input.value : "");
    var shown = 0;
    var cards = grid.querySelectorAll(".num-card");
    Array.prototype.forEach.call(cards, function (card) {
      var hay = norm(card.getAttribute("data-search"));
      var okCat = currentCat === "all" || card.getAttribute("data-cat") === currentCat;
      var okCountry = currentCountry === "all" || card.getAttribute("data-country") === currentCountry;
      var okText = !q || hay.indexOf(q) !== -1;
      var show = okCat && okCountry && okText;
      card.hidden = !show;
      if (show) shown += 1;
    });
    if (empty) empty.hidden = shown !== 0;

    if (resultLine) {
      if (q) {
        resultLine.innerHTML = "<b>" + shown + "</b> result" + (shown === 1 ? "" : "s") +
          " for &ldquo;" + escapeHtml(input.value.trim()) + "&rdquo;";
      } else if (currentCat !== "all" || currentCountry !== "all") {
        var parts = [];
        if (currentCountry !== "all") parts.push(escapeHtml(labelFor(countryChips)));
        if (currentCat !== "all") parts.push(escapeHtml(labelFor(catChips)));
        resultLine.innerHTML = parts.join(" &middot; ") + " &mdash; <b>" + shown + "</b> number" + (shown === 1 ? "" : "s");
      } else {
        resultLine.innerHTML = "Showing all <b>" + total + "</b> numbers";
      }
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
        if (first) first.scrollIntoView({ behavior: "smooth", block: "center" });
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
      filter();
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
})();
