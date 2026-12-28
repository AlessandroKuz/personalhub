// static/js/goBack.js
// Makes every <button data-go-back> return to the previous page.
// An inline onclick would be blocked by the production CSP (SECURE_CSP in prod.py).

document.querySelectorAll('[data-go-back]').forEach(function (button) {
  button.addEventListener('click', function () {
    history.back();
  });
});
