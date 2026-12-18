(() => {
  const app = document.querySelector("[data-story-app]");
  if (!app) return;

  const cardButtons = [...app.querySelectorAll("[data-story-card]")];
  const drawAllButton = app.querySelector("[data-draw-all]");
  const newRoundButton = app.querySelector("[data-new-round]");
  const feedback = app.querySelector("[data-story-feedback]");
  const status = app.querySelector("[data-story-status]");
  const errorMessage = app.querySelector("[data-story-error]");
  const randomRange = 0x100000000;
  let decks;
  let currentDraw;

  function randomIndex(length) {
    if (!Number.isSafeInteger(length) || length < 1 || length > randomRange) {
      throw new Error("Dimensione del mazzo non valida.");
    }

    if (!globalThis.crypto?.getRandomValues) {
      throw new Error("Il browser non supporta l'estrazione casuale sicura.");
    }

    const limit = randomRange - (randomRange % length);
    const value = new Uint32Array(1);

    do {
      globalThis.crypto.getRandomValues(value);
    } while (value[0] >= limit);

    return value[0] % length;
  }

  function validateDecks(data) {
    const categories = ["personaggi", "oggetti", "ambienti"];

    if (!data || typeof data !== "object") {
      throw new Error("Il file dei mazzi deve contenere un oggetto JSON.");
    }

    for (const category of categories) {
      if (!Array.isArray(data[category]) || data[category].some((item) => typeof item !== "string" || !item.trim())) {
        throw new Error(`Il mazzo "${category}" deve essere un array di testi non vuoti.`);
      }
    }

    if (new Set(data.personaggi).size < 2 || data.oggetti.length < 1 || data.ambienti.length < 1) {
      throw new Error("I mazzi devono contenere almeno due personaggi, un oggetto e un ambiente.");
    }

    return data;
  }

  function drawFrom(deck) {
    return deck[randomIndex(deck.length)];
  }

  function drawCards() {
    const firstCharacter = drawFrom(decks.personaggi);
    const otherCharacters = decks.personaggi.filter((character) => character !== firstCharacter);

    return [
      firstCharacter,
      drawFrom(otherCharacters),
      drawFrom(decks.oggetti),
      drawFrom(decks.ambienti),
    ];
  }

  function updateCardName(button, value) {
    const number = button.querySelector(".story-app__card-number").textContent;
    const text = value || button.querySelector(".story-app__card-prompt").textContent;
    const state = value ? "scoperta" : "coperta";
    button.setAttribute("aria-label", `${button.dataset.label} ${number} ${text}, carta ${state}`);
  }

  function coverCards() {
    cardButtons.forEach((button) => {
      const value = button.querySelector("[data-card-value]");

      button.classList.remove("is-revealed");
      updateCardName(button);
      button.setAttribute("aria-pressed", "false");
      value.textContent = "";
      value.hidden = true;
      button.disabled = false;
    });

    drawAllButton.disabled = false;
    newRoundButton.disabled = false;
  }

  function showStatus(message, announcement = message) {
    feedback.textContent = message;
    if (status.textContent !== announcement) status.textContent = announcement;
  }

  function describeCard(button, index) {
    return `${button.dataset.label}: ${currentDraw[index]}.`;
  }

  function revealCard(button, index) {
    if (button.classList.contains("is-revealed")) return false;

    const value = currentDraw[index];

    button.classList.add("is-revealed");
    updateCardName(button, value);
    button.setAttribute("aria-pressed", "true");
    button.querySelector("[data-card-value]").textContent = value;
    button.querySelector("[data-card-value]").hidden = false;
    return true;
  }

  function startNewRound() {
    currentDraw = drawCards();
    coverCards();
    showStatus("Nuova estrazione pronta. Scopri una carta o pescale tutte.");
  }

  async function loadDecks() {
    try {
      const response = await fetch(app.dataset.deckUrl, { credentials: "omit" });
      if (!response.ok) {
        throw new Error(`Caricamento dei mazzi non riuscito: ${response.status}`);
      }

      decks = validateDecks(await response.json());
      currentDraw = drawCards();
      coverCards();
      showStatus("Scegli una carta oppure pescale tutte insieme.");
    } catch (error) {
      console.error("Impossibile inizializzare Storie da pescare.", error);
      errorMessage.textContent = "Non è stato possibile caricare i mazzi. Ricarica la pagina per riprovare.";
      errorMessage.hidden = false;
      showStatus("");
    }
  }

  cardButtons.forEach((button, index) => {
    button.addEventListener("click", () => {
      if (revealCard(button, index)) showStatus(describeCard(button, index));
    });
  });

  drawAllButton.addEventListener("click", () => {
    cardButtons.forEach(revealCard);
    showStatus(
      "Hai scoperto tutte e quattro le carte.",
      cardButtons.map(describeCard).join(" "),
    );
  });

  newRoundButton.addEventListener("click", startNewRound);

  loadDecks();
})();
