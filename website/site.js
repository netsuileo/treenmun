(() => {
  const search = document.getElementById('vocab-search');
  const themes = Array.from(document.querySelectorAll('.vocab-theme'), section => ({
    section,
    cards: section.querySelectorAll('.vocab-card'),
  }));
  const total = themes.reduce((sum, { cards }) => sum + cards.length, 0);
  const count = document.getElementById('vocab-count');
  const empty = document.getElementById('no-results');
  if (!search || !count || !empty) return;

  function filterVocabulary() {
    const query = search.value.trim().toLocaleLowerCase();
    let visibleCount = 0;
    for (const { section, cards } of themes) {
      let matches = 0;
      for (const card of cards) {
        card.hidden = !card.dataset.search.includes(query);
        if (!card.hidden) matches += 1;
      }
      section.hidden = matches === 0;
      visibleCount += matches;
    }

    count.textContent = `${visibleCount} of ${total} roots`;
    empty.hidden = visibleCount !== 0;
  }

  function resetSearch() {
    search.value = '';
    filterVocabulary();
    search.focus();
  }

  search.addEventListener('input', filterVocabulary);
  document.getElementById('reset-search').addEventListener('click', resetSearch);
  filterVocabulary();
})();
