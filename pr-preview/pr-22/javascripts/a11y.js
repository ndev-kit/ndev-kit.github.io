// Wide tables scroll sideways; let keyboard users reach and scroll them too
// (WCAG 2.1.1). Runs on every page, instant navigation included.
function focusableScrollers() {
  const wide = (e) => e.scrollWidth > e.clientWidth && !e.hasAttribute("tabindex");
  // the theme's wrapper around Markdown tables
  for (const wrap of document.querySelectorAll(".md-typeset__scrollwrap")) {
    if (wide(wrap)) {
      wrap.setAttribute("tabindex", "0");
      wrap.setAttribute("role", "region");
      wrap.setAttribute("aria-label", "Table (scrolls sideways)");
    }
  }
  // notebook tables scroll themselves (see extra.css); a role here would hide
  // the table's structure from screen readers, so only make them focusable
  for (const table of document.querySelectorAll(".md-typeset table.dataframe")) {
    if (wide(table)) table.setAttribute("tabindex", "0");
  }
}

if (typeof document$ !== "undefined") {
  document$.subscribe(focusableScrollers);
} else {
  document.addEventListener("DOMContentLoaded", focusableScrollers);
}
