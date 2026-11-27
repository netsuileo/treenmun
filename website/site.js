(() => {
  const search = document.getElementById('vocab-search');
  const lesson = document.getElementById('lesson-filter');
  const cards = Array.from(document.querySelectorAll('.vocab-card'));
  const count = document.getElementById('vocab-count');
  const empty = document.getElementById('no-results');
  if (!search || !lesson || !count || !empty) return;

  function filterVocabulary() {
    const query = search.value.trim().toLocaleLowerCase();
    let visible = 0;
    cards.forEach(card => {
      const matchesText = card.dataset.search.includes(query);
      const matchesLesson = lesson.value === 'all' || card.dataset.lesson === lesson.value;
      card.hidden = !(matchesText && matchesLesson);
      if (!card.hidden) visible += 1;
    });
    count.textContent = `${visible} of ${cards.length} roots`;
    empty.hidden = visible !== 0;
  }

  search.addEventListener('input', filterVocabulary);
  lesson.addEventListener('change', filterVocabulary);
  document.getElementById('reset-search').addEventListener('click', () => {
    search.value = '';
    lesson.value = 'all';
    filterVocabulary();
    search.focus();
  });
  filterVocabulary();
})();
