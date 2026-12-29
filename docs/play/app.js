import { brier, classify, leakyAverage, sampleSize, tokenize } from "./model.js";
import { TEXT } from "./text.js";

const REPO = "https://github.com/luisan4473-oss/advanced-data-analytics-portfolio";
// `ship` is the verdict that the evidence supports for the proposal as it is written.
const CASES = [
  { id: "tiktok", ship: false, folder: "03-tiktok-claims" },
  { id: "waze", ship: true, folder: "02-waze-churn" },
  { id: "leak", ship: false, folder: "04-nyc-taxi-fares" },
  { id: "rules", ship: true, folder: "01-employee-retention" },
  { id: "range", ship: false, folder: "04-nyc-taxi-fares" },
];

const data = await fetch("data.json").then((r) => r.json());
const app = document.getElementById("app");
const params = new URLSearchParams(location.search);
const state = {
  lang: params.get("lang") ?? (navigator.language.startsWith("es") ? "es" : "en"),
  step: -1, // -1 is the cover, CASES.length is the result
  answers: [], // one probability of shipping per decided case
};
if (!TEXT[state.lang]) state.lang = "en";

// ---------- small DOM helpers ----------

function el(tag, props = {}, ...children) {
  const node = document.createElement(tag);
  for (const [key, value] of Object.entries(props)) {
    if (key === "class") node.className = value;
    else if (key.startsWith("on")) node.addEventListener(key.slice(2), value);
    else if (key in node && key !== "list") node[key] = value;
    else node.setAttribute(key, value);
  }
  node.append(...children.flat().filter((c) => c != null));
  return node;
}

const percent = (x) => `${Math.round(x * 100)}%`;
const number = (x) => x.toLocaleString("en-US");

function bar(label, { alt = false, goal } = {}) {
  const value = el("b");
  const fill = el("div", { class: "fill" });
  const track = el("div", { class: "track" }, fill);
  if (goal != null) track.append(el("div", { class: "goal", style: `left:${goal * 100}%` }));
  const node = el("div", { class: `bar${alt ? " alt" : ""}` }, el("div", { class: "row" }, el("span", {}, label), value), track);
  return {
    node,
    set(share, text) {
      fill.style.width = `${Math.min(1, share) * 100}%`;
      value.textContent = text;
    },
  };
}

function fixedBar(label, share, text, options) {
  const b = bar(label, options);
  b.set(share, text);
  return b.node;
}

let nextId = 0;
function slider(label, { min, max, step = 1, value, format }, onChange) {
  const id = `s${nextId++}`;
  const out = el("output", { htmlFor: id });
  const input = el("input", { type: "range", id, min, max, step });
  input.value = value;
  const update = () => {
    out.textContent = format(+input.value);
    input.setAttribute("aria-valuetext", out.textContent);
    onChange(+input.value);
  };
  input.addEventListener("input", update);
  update();
  return el("div", { class: "slider" }, el("div", { class: "row" }, el("label", { htmlFor: id }, label), out), input);
}

const panel = (title, text, ...content) =>
  el("section", { class: "panel" }, el("h3", {}, title), text ? el("p", {}, text) : null, ...content);

// ---------- evidence for each case ----------

const EVIDENCE = {
  tiktok(t) {
    const words = el("div", { class: "words" });
    const result = bar("", { alt: true });
    const label = result.node.querySelector("span");
    const input = el("textarea", { id: "video-text", maxLength: 300, spellcheck: false });
    const run = () => {
      const { probability: p, byWord } = classify(input.value, data.tiktok);
      const isClaim = p >= 0.5;
      const shown = isClaim ? p : 1 - p;
      label.textContent = isClaim ? t.claim : t.opinion;
      result.node.classList.toggle("alt", isClaim);
      result.set(shown, shown > 0.99 ? "> 99%" : percent(shown));
      words.replaceChildren(
        ...tokenize(input.value).map((w) => {
          const effect = byWord.get(w) ?? 0;
          const side = Math.abs(effect) < 0.15 ? "" : effect > 0 ? "w-claim" : "w-opinion";
          return el("span", { class: side }, w);
        }),
      );
    };
    const pick = (text) => {
      input.value = text;
      run();
    };
    input.addEventListener("input", run);
    pick(t.examples[0]);
    return [
      panel(
        t.aTitle,
        t.aText,
        el("div", { class: "slider" }, el("label", { htmlFor: "video-text" }, t.input), input),
        el("div", { class: "chips" }, t.examples.map((x) => el("button", { type: "button", onclick: () => pick(x) }, x))),
        el("div", { "aria-live": "polite" }, result.node),
        words,
        el("div", { class: "key" }, ["w-claim", "w-opinion"].map((c, i) => el("span", {}, el("i", { class: c }), t.wordKey[i]))),
      ),
      panel(
        t.bTitle,
        t.bText,
        el("div", { class: "bars" }, fixedBar(t.bBars[0], 1, "1.00", { goal: 0.5 }), fixedBar(t.bBars[1], 0.5, "0.50", { alt: true, goal: 0.5 })),
      ),
    ];
  },

  waze(t) {
    const { users, churners, hits_by_percent: hits } = data.waze;
    const big = el("b");
    const model = bar(t.ranked);
    const random = bar(t.random, { alt: true });
    const contact = slider(t.slider, { min: 0, max: 100, value: 10, format: (v) => `${v}%` }, (v) => {
      const reached = hits[v] / churners;
      big.textContent = percent(reached);
      model.set(reached, percent(reached));
      random.set(v / 100, `${v}%`);
    });
    const all = bar(t.all, { alt: true });
    const top = bar(t.top);
    const base = churners / users;
    const topRate = hits[20] / Math.round(users * 0.2);
    const design = slider(t.slider2, { min: 5, max: 30, value: 10, format: (v) => `${v}%` }, (v) => {
      const nAll = sampleSize(base, v / 100);
      const nTop = sampleSize(topRate, v / 100);
      all.set(1, number(nAll));
      top.set(nTop / nAll, number(nTop));
    });
    return [
      panel(t.aTitle, t.aText, contact, el("div", { class: "big" }, big, el("span", {}, t.reached)), el("div", { class: "bars" }, model.node, random.node)),
      panel(t.bTitle, t.bText, design, el("div", { class: "bars" }, all.node, top.node)),
    ];
  },

  leak(t) {
    const own = 9;
    const others = 3;
    const feature = bar(t.feature, { alt: true });
    const otherBar = bar(t.others);
    const note = el("p", {});
    const trips = slider(t.slider, { min: 1, max: 30, value: 30, format: number }, (n) => {
      const avg = leakyAverage(own, others, n);
      feature.set(avg / 10, avg.toFixed(1));
      if (n === 1) otherBar.set(0, "–");
      else otherBar.set(others / 10, others.toFixed(1));
      note.textContent = t.note(n);
    });
    return [
      panel(t.aTitle, t.aText, trips, el("div", { class: "bars" }, fixedBar(t.actual, own / 10, own.toFixed(1)), otherBar.node, feature.node), note),
      panel(t.bTitle, t.bText, el("div", { class: "bars" }, fixedBar(t.bBars[0], 0.073, "7%"), fixedBar(t.bBars[1], 0.219, "22%"))),
    ];
  },

  rules(t) {
    const { leavers, ratios, model_cost: model, rules_cost: rules } = data.retention;
    const bars = [bar(t.bars[0]), bar(t.bars[1], { alt: true })];
    // The bars share a 0 to 15% scale, because both options are far below 100%.
    const cost = slider(t.slider, { min: 1, max: 50, value: 10, format: t.times }, (r) => {
      const nothing = r * leavers;
      const i = ratios.indexOf(r);
      [rules[i], model[i]].forEach((c, k) => bars[k].set(c / nothing / 0.15, `${((100 * c) / nothing).toFixed(1)}%`));
    });
    return [
      panel(t.aTitle, t.aText, cost, el("p", {}, t.unit), el("div", { class: "bars" }, bars.map((b) => b.node))),
      panel(t.bTitle, null, el("ol", { class: "rules" }, t.bRules.map(([name, rule]) => el("li", {}, el("b", {}, name), rule)))),
    ];
  },

  range(t) {
    const values = [0.896, 0.917, 0.662];
    const make = (i) => fixedBar(t.bars[i], values[i], percent(values[i]), { alt: i === 2, goal: 0.9 });
    const bars = el("div", { class: "bars", "aria-live": "polite" });
    const buttons = [t.whole, t.split].map((label, i) => el("button", { type: "button", onclick: () => show(i) }, label));
    const show = (split) => {
      buttons.forEach((b, i) => b.setAttribute("aria-pressed", String(i === split)));
      bars.replaceChildren(...(split ? [make(1), make(2)] : [make(0)]));
    };
    show(0);
    return [
      panel(t.aTitle, t.aText, el("div", { class: "toggle" }, buttons), bars, el("p", {}, `| ${t.target}: 90%`)),
      panel(t.bTitle, t.bText, el("div", { class: "bars" }, fixedBar(t.bBars[0], 2.22 / 10, "$2.22"), fixedBar(t.bBars[1], 9.45 / 10, "$9.45", { alt: true }))),
    ];
  },
};

// ---------- screens ----------

function cover(L) {
  return el(
    "div",
    { class: "home" },
    el("h1", {}, L.title),
    el("div", { class: "copy" }, el("p", {}, L.intro), el("p", {}, L.twist)),
    el("button", { class: "primary", type: "button", onclick: () => go(0) }, L.start),
    el("p", { class: "foot" }, L.by, el("a", { href: REPO }, L.repo)),
  );
}

function decision(L, c) {
  const readout = el("output", {});
  const input = el("input", { type: "range", min: 0, max: 100, step: 5, "aria-label": `${L.decide}: ${L.stop} / ${L.ship}` });
  input.value = 50;
  const update = () => {
    const v = +input.value;
    readout.textContent = v === 50 ? L.unsure : L.sure(Math.max(v, 100 - v), v > 50);
    input.setAttribute("aria-valuetext", readout.textContent);
  };
  input.addEventListener("input", update);
  update();
  const box = el(
    "section",
    { class: "decision" },
    el("h3", {}, L.decide),
    el("div", {}, el("div", { class: "ends", "aria-hidden": "true" }, el("span", {}, L.stop), el("span", {}, L.ship)), input),
    el(
      "div",
      { class: "foot" },
      readout,
      el("button", { class: "primary", type: "button", onclick: () => {
        state.answers[state.step] = +input.value / 100;
        const v = verdict(L, c);
        box.replaceWith(v);
        v.focus({ preventScroll: true });
        v.scrollIntoView({ block: "nearest" });
      } }, L.lock),
    ),
  );
  return box;
}

function verdict(L, c) {
  const p = state.answers[state.step];
  const reaction = p === 0.5 ? L.neutral : p > 0.5 === c.ship ? L.right : L.wrong;
  const last = state.step === CASES.length - 1;
  return el(
    "section",
    { class: "decision verdict", tabIndex: -1 },
    el("div", { class: `stamp ${c.ship ? "t-ship" : "t-stop"}` }, c.ship ? L.stampShip : L.stampStop),
    el("div", { class: "say" }, el("h3", {}, reaction), el("p", {}, L.cases[c.id].verdict)),
    el(
      "div",
      { class: "foot" },
      el("a", { href: `${REPO}/tree/main/projects/${c.folder}`, target: "_blank", rel: "noopener" }, L.details),
      el("button", { class: "primary", type: "button", onclick: () => go(state.step + 1) }, last ? L.finish : L.next),
    ),
  );
}

function caseView(L, c) {
  const t = L.cases[c.id];
  return el(
    "article",
    { class: "case" },
    el(
      "div",
      { class: "brief" },
      el("div", {}, el("p", { class: "metric" }, t.metric), el("p", { class: "muted" }, t.metricLabel)),
      el(
        "div",
        {},
        el("p", { class: "muted" }, L.of(state.step + 1, CASES.length)),
        el("h2", {}, t.name),
        el("p", {}, t.context),
        el("div", { class: "proposal" }, el("h3", {}, L.proposal), el("p", {}, t.proposal)),
      ),
    ),
    el("section", {}, el("h3", {}, L.evidence), el("div", { class: "panels" }, EVIDENCE[c.id](t))),
    state.answers[state.step] == null ? decision(L, c) : verdict(L, c),
  );
}

function profile(score, right) {
  if (score <= 0.1) return "sharp";
  if (score < 0.22) return "careful";
  return score <= 0.3 || right >= 4 ? "coin" : "bold";
}

function result(L) {
  const answers = CASES.map((c, i) => ({ p: state.answers[i], ship: c.ship }));
  const score = brier(answers);
  const right = answers.filter(({ p, ship }) => p !== 0.5 && p > 0.5 === ship).length;
  const [name, text] = L.profiles[profile(score, right)];
  const rows = CASES.map((c, i) => {
    const p = state.answers[i] * 100;
    const truth = c.ship ? 100 : 0;
    return el(
      "div",
      { class: "item" },
      el("span", {}, L.cases[c.id].name),
      el(
        "div",
        { class: "line", role: "img", "aria-label": `${p}%, ${c.ship ? L.stampShip : L.stampStop}` },
        el("div", { class: "gap", style: `left:${Math.min(p, truth)}%;width:${Math.abs(p - truth)}%` }),
        el("div", { class: `truth ${c.ship ? "t-ship" : "t-stop"}`, style: `left:${truth}%` }),
        el("div", { class: "you", style: `left:${p}%` }),
      ),
    );
  });
  return el(
    "div",
    { class: "end" },
    el(
      "div",
      { class: "score" },
      el("div", {}, el("p", { class: "metric" }, score.toFixed(2)), el("p", { class: "muted" }, L.calls(right, CASES.length))),
      el("div", { class: "text" }, el("p", { class: "muted" }, L.endTitle), el("h2", {}, name), el("p", {}, text), el("p", { class: "muted" }, L.brierHelp)),
    ),
    el(
      "section",
      { class: "panel strip" },
      el("h3", {}, L.chart),
      el("div", { class: "item head" }, el("span"), el("div", { class: "axis muted" }, el("span", {}, L.stop), el("span", {}, L.ship))),
      rows,
    ),
    el("section", { class: "home copy", style: "padding:0;gap:12px;max-width:65ch" }, el("h3", {}, L.lesson), el("p", {}, L.lessonText)),
    el(
      "div",
      { class: "actions" },
      el("a", { href: REPO }, L.repo),
      el("button", { class: "primary", type: "button", onclick: () => { state.answers = []; go(0); } }, L.again),
    ),
  );
}

function render() {
  const L = TEXT[state.lang];
  document.documentElement.lang = state.lang;
  const home = document.querySelector("header > a");
  home.textContent = state.lang === "es" ? "Portafolio" : "Portfolio";
  home.search = `lang=${state.lang}`;
  document.title = L.title;
  for (const b of document.querySelectorAll("[data-lang]")) b.setAttribute("aria-pressed", String(b.dataset.lang === state.lang));
  document.getElementById("progress").replaceChildren(
    ...(state.step < 0 ? [] : CASES.map((_, i) => el("li", { class: i === state.step ? "now" : i < state.step ? "done" : "" }))),
  );
  const view = state.step < 0 ? cover(L) : state.step < CASES.length ? caseView(L, CASES[state.step]) : result(L);
  app.replaceChildren(view);
}

function go(step) {
  state.step = step;
  render();
  window.scrollTo(0, 0);
  app.focus({ preventScroll: true });
}

for (const b of document.querySelectorAll("[data-lang]")) {
  b.addEventListener("click", () => {
    state.lang = b.dataset.lang;
    params.set("lang", state.lang);
    history.replaceState(null, "", `?${params}`);
    render();
  });
}
render();
