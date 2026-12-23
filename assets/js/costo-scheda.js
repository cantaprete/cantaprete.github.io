(() => {
  const form = document.querySelector('[data-tariffa]');
  const tariffa = JSON.parse(form.dataset.tariffa);
  const { unit, amount } = form.elements;
  const label = amount.labels[0].querySelector('span');
  const error = form.querySelector('[role="alert"]');
  const result = form.querySelector('[role="status"]');
  const request = form.querySelector('[data-request]');
  const euro = new Intl.NumberFormat('it-IT', { style: 'currency', currency: 'EUR' });

  function clear() {
    amount.removeAttribute('aria-invalid');
    error.textContent = '';
    result.replaceChildren();
    request.hidden = true;
  }

  amount.addEventListener('input', clear);
  for (const radio of unit) {
    radio.addEventListener('change', () => {
      clear();
      amount.value = '';
      const battute = unit.value === 'battute';
      amount.inputMode = battute ? 'numeric' : 'decimal';
      label.textContent = battute ? 'Numero di battute, spazi inclusi' : 'Numero di cartelle editoriali';
    });
  }

  form.addEventListener('submit', event => {
    event.preventDefault();
    clear();
    const battute = unit.value === 'battute';
    const raw = amount.value.trim();
    const valid = /^(?:\d+|\d{1,3}([. ])\d{3}(?:\1\d{3})*)(?:,\d+)?$/.test(raw);
    const value = Number(raw.replace(/[. ]/g, '').replace(',', '.'));
    if (!valid || !(value > 0) || value > Number.MAX_SAFE_INTEGER || (battute && raw.includes(','))) {
      amount.setAttribute('aria-invalid', 'true');
      error.textContent = battute
        ? 'Inserisci un numero intero positivo di battute, per esempio 600.000.'
        : 'Inserisci un numero positivo di cartelle, per esempio 120 o 120,5.';
      amount.focus();
      return;
    }

    const cartelle = battute ? value / tariffa.battute : value;
    const settimane = cartelle <= tariffa.soglia ? tariffa.settimane : tariffa.settimane_oltre;
    const price = document.createElement('strong');
    price.textContent = 'Costo stimato: ' + euro.format(tariffa.fissa + tariffa.per_cartella * cartelle);
    result.append(price, `Consegna entro ${settimane} settimane dalla presa in carico.`);
    request.hidden = false;
  });

  form.hidden = false;
})();
