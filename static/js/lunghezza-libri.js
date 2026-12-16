(() => {
  const form = document.querySelector('.book-length');
  const { direction, amount, publisher } = form.elements;
  const label = amount.labels[0].querySelector('span');
  const error = form.querySelector('[role="alert"]');
  const result = form.querySelector('[role="status"]');
  const format = new Intl.NumberFormat('it-IT').format;
  const collator = new Intl.Collator('it');
  const options = Array.from(publisher.options).slice(1);
  publisher.append(...options.sort((a, b) => collator.compare(a.text, b.text)));

  function clear() {
    amount.removeAttribute('aria-invalid');
    error.textContent = '';
    result.replaceChildren();
  }

  function calculate(submitted = false) {
    clear();
    const raw = amount.value.trim();
    const valid = /^(?:\d+|\d{1,3}([. ])\d{3}(?:\1\d{3})*)$/.test(raw);
    const value = Number(raw.replace(/[. ]/g, ''));
    if (!valid || value <= 0 || !Number.isSafeInteger(value)) {
      if (!submitted) return;
      amount.setAttribute('aria-invalid', 'true');
      error.textContent = !valid || value <= 0
        ? 'Inserisci un numero intero positivo, per esempio 50000, 50.000 o 50 000.'
        : 'Il numero massimo consentito è ' + format(Number.MAX_SAFE_INTEGER) + '.';
      return;
    }

    const { n, words_per_page: density } = JSON.parse(publisher.selectedOptions[0].dataset.sample);
    const pages = direction.value === 'pages';
    const estimate = Math.round(pages ? value / density.median : value * density.median);
    const low = Math.floor(pages ? value / density.p75 : value * density.p25);
    const high = Math.ceil(pages ? value / density.p25 : value * density.p75);
    const unit = pages ? (estimate === 1 ? 'pagina' : 'pagine') : (estimate === 1 ? 'parola' : 'parole');
    const headline = document.createElement('strong');
    headline.textContent = pages && !estimate ? 'Meno di una pagina' : `Circa ${format(estimate)} ${unit}`;
    result.append(headline, ` Intervallo indicativo: ${format(low)}–${format(high)}. Campione: ${format(n)} libri.`);
  }

  function changeDirection() {
    const pages = direction.value === 'pages';
    label.textContent = pages ? 'Numero di parole' : 'Numero di pagine';
    amount.value = pages ? '50.000' : '200';
    calculate();
  }

  form.addEventListener('submit', event => {
    event.preventDefault();
    calculate(true);
  });
  form.querySelectorAll('[name="direction"]').forEach(radio => radio.addEventListener('change', changeDirection));
  amount.addEventListener('input', clear);
  publisher.addEventListener('change', () => calculate());
  changeDirection();
  form.hidden = false;
})();
