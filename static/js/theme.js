/* Theme toggle — switches between light and dark mode and saves preference */
(function () {
  var STORAGE_KEY = "portfolio-theme";
  var root = document.documentElement;
  var btn = document.getElementById("theme-toggle");
  if (!btn) return;

  function applyTheme(theme) {
    root.setAttribute("data-theme", theme);
    var isDark = theme === "dark";
    btn.textContent = isDark ? "Light mode" : "Dark mode";
    btn.setAttribute("aria-pressed", String(isDark));
    try {
      localStorage.setItem(STORAGE_KEY, theme);
    } catch (e) {}
  }

  var initial = root.getAttribute("data-theme") === "dark" ? "dark" : "light";
  applyTheme(initial);

  btn.addEventListener("click", function () {
    var current = root.getAttribute("data-theme") === "dark" ? "dark" : "light";
    applyTheme(current === "dark" ? "light" : "dark");
  });
})();
