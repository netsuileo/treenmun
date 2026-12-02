(() => {
  'use strict';

  function shuffle(values) {
    const result = [...values];
    for (let i = result.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [result[i], result[j]] = [result[j], result[i]];
    }
    return result;
  }

  const text = value => typeof value === 'string' ? value.trim() : '';
  const kinds = ['root', 'compound', 'selector', 'suffix', 'marker'];

  function makeDeck(data) {
    const items = (data.items || []).map(row => ({
      form: text(row.form), meaning: text(row.meaning), kind: row.kind,
      sign: text(row.sign),
    })).filter(item => item.form && item.meaning && kinds.includes(item.kind));
    for (const item of items) {
      // Accept relative artwork paths only, including when opened via file://.
      if (/^[/:]|[:\\\u0000-\u001f]/.test(item.sign) || !/\.svg$/i.test(item.sign)) item.sign = '';
    }
    const questions = new Map();
    const answers = new Map();
    function add(question) {
      const cue = JSON.stringify([question.prompt, question.glyph || '']);
      const key = JSON.stringify([cue, question.answer]);
      if (!answers.has(cue)) answers.set(cue, new Set());
      answers.get(cue).add(question.answer);
      if (!questions.has(key)) questions.set(key, { ...question, cue });
    }

    for (const item of items) {
      const { kind, form, meaning, sign } = item;
      add({ item, group: kind, prompt: `Which ${kind} means “${meaning}”?`, field: 'form', answer: form });
      add({ item, group: kind, prompt: `What does the ${kind} “${form}” mean?`, field: 'meaning', answer: meaning });
      if (sign) {
        add({ item, group: 'sign', glyph: sign, prompt: 'How is this sign read?', field: 'form', answer: form });
        add({ item, group: 'sign', glyph: sign, prompt: 'What does this sign mean?', field: 'meaning', answer: meaning });
      }
    }
    for (const row of data.grammar || []) {
      const prompt = text(row.prompt);
      const answer = text(row.answer);
      if (!prompt || !answer) continue;
      add({
        group: 'grammar',
        topic: row.topic,
        prompt,
        answer,
        explanation: text(row.explanation),
        distractors: Array.isArray(row.distractors) ? row.distractors.map(text) : [],
      });
    }

    for (const q of questions.values()) {
      // Prefer plausible same-kind alternatives, never another valid answer to this cue.
      const pool = q.item ? items.filter(item => item.kind === q.item.kind).map(item => item[q.field]) : q.distractors;
      q.distractors = [...new Set(pool)].filter(option => option && !answers.get(q.cue).has(option));
    }
    return [...questions.values()];
  }

  function matchesMode(question, mode) {
    if (mode === 'mixed' || question.group === mode) return true;
    return mode === 'selector' && (question.item?.kind === mode || question.topic === mode);
  }

  function selectRound(deck, mode, length) {
    const pool = shuffle(deck.filter(question => matchesMode(question, mode)));
    if (length === 'all') return pool;
    const limit = length === '25' ? 25 : 10;
    if (pool.length <= limit || (mode !== 'mixed' && mode !== 'selector')) return pool.slice(0, limit);
    const groups = mode === 'selector' ? ['selector', 'sign', 'grammar'] : [...kinds, 'sign', 'grammar'];
    const buckets = groups.map(group => pool.filter(q => q.group === group));
    const round = [];
    while (round.length < limit) {
      for (const bucket of shuffle(buckets.filter(bucket => bucket.length))) {
        round.push(bucket.pop());
        if (round.length === limit) break;
      }
    }
    return shuffle(round);
  }

  function init() {
    const byId = id => document.getElementById(id);
    const [mode, length, start, exercise, status, prompt, symbol, choices, feedback, next, retry] =
      ['practice-mode', 'practice-length', 'start', 'exercise', 'status', 'prompt', 'symbol', 'choices', 'feedback', 'next', 'retry'].map(byId);
    if (![mode, length, start, exercise, status, prompt, symbol, choices, feedback, next, retry].every(Boolean)) return;

    status.setAttribute('role', 'status');
    feedback.setAttribute('role', 'status');
    prompt.tabIndex = -1;
    for (const button of [start, next, retry]) button.type = 'button';
    let deck;
    try {
      deck = makeDeck(JSON.parse(byId('training-data').textContent));
    } catch {
      deck = [];
    }
    let round = [];
        let misses = [];
        let index = 0;
        let phase = 'idle';
        let review = false;

    function showSymbol(src, alt) {
      symbol.hidden = !src;
      symbol.alt = src ? alt : '';
      if (src) symbol.setAttribute('src', src);
      else symbol.removeAttribute('src');
    }

    function finishRound() {
      phase = 'done';
      status.textContent = round.length
        ? `${review ? 'Review' : 'Practice'} complete: ${round.length - misses.length} of ${round.length} correct.`
        : 'No questions available.';
      prompt.textContent = misses.length
        ? `Review ${misses.length} missed question${misses.length === 1 ? '' : 's'}, or start a new round.`
        : 'Start a new round to practice again.';
      retry.hidden = retry.disabled = !misses.length;
      (misses.length ? retry : start).focus();
    }

    function answerQuestion(question, option, activeRound) {
      if (phase !== 'asking' || round !== activeRound || round[index] !== question) return;
      phase = 'answered';
      const correct = option === question.answer;
      if (!correct) misses.push(question);
      for (const choice of choices.children) choice.disabled = true;

      const detail = question.item
        ? `${question.item.form} — ${question.item.meaning}.`
        : [question.answer, question.explanation].filter(Boolean).join(' ');
      feedback.textContent = `${correct ? 'Correct.' : 'Incorrect.'} ${detail}`;
      if (question.item) showSymbol(question.item.sign, `Sign for ${question.item.form}`);
      next.hidden = next.disabled = false;
      next.focus();
    }

    function render() {
      choices.replaceChildren();
      feedback.textContent = '';
      next.hidden = next.disabled = retry.hidden = retry.disabled = true;
      showSymbol('', '');
      const q = round[index];
      if (!q) {
        finishRound();
        return;
      }
      phase = 'asking';
      status.textContent = `${review ? 'Review' : 'Practice'}: question ${index + 1} of ${round.length}.`;
      prompt.textContent = q.prompt;
      showSymbol(q.glyph, 'Sign to identify');
      const activeRound = round;
      for (const option of shuffle([q.answer, ...shuffle(q.distractors).slice(0, 3)])) {
        const button = document.createElement('button');
        button.type = 'button';
        button.textContent = option;
        button.addEventListener('click', () => answerQuestion(q, option, activeRound));
        choices.append(button);
      }
      prompt.focus();
    }

    function begin(questions, isReview) {
      round = questions;
      misses = [];
      index = 0;
      review = isReview;
      exercise.hidden = false;
      render();
    }
    start.addEventListener('click', () => begin(selectRound(deck, mode.value, length.value), false));
    next.addEventListener('click', () => {
      if (phase !== 'answered') return;
      index++;
      render();
    });
    retry.addEventListener('click', () => {
      if (phase === 'done' && misses.length) begin(shuffle(misses), true);
    });
    next.hidden = next.disabled = retry.hidden = retry.disabled = true;
    exercise.hidden = !!deck.length;
    if (!deck.length) {
      status.textContent = 'Training data is missing or contains no usable questions.';
      start.disabled = true;
    }
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init, { once: true });
  else init();
})();
