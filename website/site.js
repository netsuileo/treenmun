(() => {
  const search = document.getElementById('vocab-search');
  const cards = Array.from(document.querySelectorAll('.vocab-card'));
  const count = document.getElementById('vocab-count');
  const empty = document.getElementById('no-results');
  if (!search || !count || !empty) return;

  function filterVocabulary() {
    const query = search.value.trim().toLocaleLowerCase();
    let visibleCount = 0;
    for (const card of cards) {
      card.hidden = !card.dataset.search.includes(query);
      if (!card.hidden) visibleCount += 1;
    }

    count.textContent = `${visibleCount} of ${cards.length} roots`;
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
