(() => {
  const form = document.querySelector('[data-costo-editing]');
  const { battute, dimensione, tariffa } = form.elements;
  const error = form.querySelector('[role="alert"]');
  const result = form.querySelector('[role="status"]');
  const number = new Intl.NumberFormat('it-IT', { useGrouping: 'always', maximumFractionDigits: 2 });
  const euro = new Intl.NumberFormat('it-IT', {
    style: 'currency', currency: 'EUR', useGrouping: 'always', minimumFractionDigits: 0, maximumFractionDigits: 2
  });

  function clear() {
    for (const field of [battute, tariffa]) {
      field.removeAttribute('aria-invalid');
      field.removeAttribute('aria-describedby');
    }
    error.textContent = '';
    result.replaceChildren();
  }

  function invalid(field, message) {
    field.setAttribute('aria-invalid', 'true');
    field.setAttribute('aria-describedby', error.id);
    error.textContent = message;
    field.focus();
  }

  form.addEventListener('input', clear);
  form.addEventListener('submit', event => {
    event.preventDefault();
    clear();
    const raw = battute.value.trim().replace(/[\u00a0\u202f]/g, ' ');
    const count = Number(raw.replace(/[. ]/g, ''));
    if (!/^(?:\d+|\d{1,3}([. ])\d{3}(?:\1\d{3})*)$/.test(raw) || !Number.isSafeInteger(count) || count <= 0) {
      return invalid(battute, 'Inserisci un numero intero positivo di battute, per esempio 400.000.');
    }

    const price = tariffa.value.trim();
    const rate = Number(price.replace(',', '.'));
    const sheets = count / Number(dimensione.value);
    const total = sheets * rate;
    if (!/^\d+(?:[,.]\d+)?$/.test(price) || !(rate > 0) || rate > Number.MAX_SAFE_INTEGER || total > Number.MAX_SAFE_INTEGER) {
      return invalid(tariffa, 'Inserisci una tariffa positiva in euro, per esempio 6,50.');
    }

    const amount = document.createElement('strong');
    amount.textContent = 'Totale indicativo: ' + euro.format(total);
    result.append('Cartelle: ' + number.format(sheets), amount);
  });

  form.hidden = false;
})();
