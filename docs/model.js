// The models and formulas behind the game, as pure functions that tests can call.

const sigmoid = (z) => 1 / (1 + Math.exp(-z));

// Same tokens as scikit-learn's TfidfVectorizer: lowercase words of 2+ characters.
export function tokenize(text) {
  return text.toLowerCase().match(/[\p{L}\p{N}_]{2,}/gu) ?? [];
}

// TF-IDF with single words and pairs, then logistic regression.
export function classify(text, model) {
  const words = tokenize(text);
  const terms = [...words, ...words.slice(1).map((w, i) => `${words[i]} ${w}`)];
  const counts = new Map();
  for (const t of terms) if (Object.hasOwn(model.terms, t)) counts.set(t, (counts.get(t) ?? 0) + 1);

  const tfidf = [...counts].map(([t, n]) => [t, n * model.terms[t][0]]);
  const norm = Math.hypot(...tfidf.map(([, v]) => v)) || 1;
  const effects = new Map(tfidf.map(([t, v]) => [t, (v / norm) * model.terms[t][1]]));
  const score = [...effects.values()].reduce((a, b) => a + b, model.intercept);

  // Share each term's effect equally between its words, so every word gets one color.
  const byWord = new Map();
  for (const [term, effect] of effects) {
    const parts = term.split(" ");
    for (const w of parts) byWord.set(w, (byWord.get(w) ?? 0) + effect / parts.length);
  }
  return { probability: sigmoid(score), byWord };
}

// Users per group for a two-sided A/B test (5% significance, 80% power, arcsine effect size).
export function sampleSize(baseRate, relativeReduction) {
  const angle = (p) => 2 * Math.asin(Math.sqrt(p));
  const effect = angle(baseRate) - angle(baseRate * (1 - relativeReduction));
  return Math.ceil((2 * (1.959964 + 0.841621) ** 2) / effect ** 2);
}

// Average distance of a route when the trip we want to predict is one of its n trips.
export const leakyAverage = (own, others, n) => (own + (n - 1) * others) / n;

// Mean squared distance between stated probabilities and what was right (0 is perfect).
export const brier = (answers) =>
  answers.reduce((sum, { p, ship }) => sum + (p - (ship ? 1 : 0)) ** 2, 0) / answers.length;
