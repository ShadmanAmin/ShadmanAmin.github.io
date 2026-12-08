/* Render the math kramdown leaves as \( ... \) (inline) and \[ ... \] (display).
   Loaded only on pages with `math: true`, after the vendored KaTeX scripts. */
document.addEventListener('DOMContentLoaded', function () {
  if (typeof renderMathInElement !== 'function') return;
  renderMathInElement(document.querySelector('.post-content') || document.body, {
    delimiters: [
      { left: '\\[', right: '\\]', display: true },
      { left: '\\(', right: '\\)', display: false }
    ],
    throwOnError: false,
    strict: 'ignore'
  });
});
