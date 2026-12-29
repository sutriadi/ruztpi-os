// Fills the page from data/<language>.json, whose address carries its version (see ci/buat-situs.py).
// The page already holds the same text, so it stays readable without JavaScript or if the load fails.
(function () {
  var self = document.currentScript;
  var root = self.getAttribute('data-akar');

  function appItem(app) {
    var pack = app.paket ? '<span><code>' + app.paket + '</code></span>' : '';
    return '<li><img src="ikon/' + app.ikon + '.png" width="48" height="48" alt=""><div><b>' + app.nama +
      '</b><span>' + app.ket + '</span>' + pack + '</div></li>';
  }

  fetch(self.getAttribute('data-json')).then(function (response) {
    if (!response.ok) throw new Error(response.status);
    return response.json();
  }).then(function (data) {
    function text(key) {
      var part = key.split('.');
      return data[part[0]][part[1]].split('{jumlah}').join(data.bawaan.length);
    }
    // Paths in the JSON are relative to the front page.
    function fix(html) {
      return html.replace(/(src|href)="(?=(ikon|gambar|browser|video)\/)/g, '$1="' + root);
    }
    function each(selector, apply) {
      Array.prototype.forEach.call(document.querySelectorAll(selector), apply);
    }
    each('[data-t]', function (el) { el.innerHTML = fix(text(el.getAttribute('data-t'))); });
    ['alt', 'title', 'aria-label', 'content'].forEach(function (name) {
      each('[data-t-' + name + ']', function (el) { el.setAttribute(name, text(el.getAttribute('data-t-' + name))); });
    });
    each('[data-daftar]', function (el) {
      el.innerHTML = fix(data[el.getAttribute('data-daftar')].map(appItem).join(''));
    });
  }).catch(function (error) {
    console.warn('data halaman tidak termuat', error);
  });
})();
