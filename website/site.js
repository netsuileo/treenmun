(() => {
  const search = document.getElementById('vocab-search');

  const cards = Array.from(document.querySelectorAll('.vocab-card'));
  const count = document.getElementById('vocab-count');
  const empty = document.getElementById('no-results');
  if (!search || !count || !empty) return;

  function filterVocabulary() {
    const query = search.value.trim().toLocaleLowerCase();
    let visible = 0;
    cards.forEach(card => {
      card.hidden = !card.dataset.search.includes(query);
      if (!card.hidden) visible += 1;
    });
    count.textContent = `${visible} of ${cards.length} roots`;
    empty.hidden = visible !== 0;
  }

  search.addEventListener('input', filterVocabulary);

  document.getElementById('reset-search').addEventListener('click', () => {
    search.value = '';

    filterVocabulary();
    search.focus();
  });
  filterVocabulary();
})();
