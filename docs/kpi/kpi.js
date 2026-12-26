const TEXT = {
  en: {
    title: "How will the month end?",
    lead: "Pick a day of the month. The page shows only what was known that day, and projects where each campaign is heading.",
    back: "Back to the portfolio",
    month: "Month", segment: "Segment", day: "Data up to day",
    soFar: "Gain so far", projected: "Projected month end", against: "Against a usual month",
    conversions: (n) => `${n} conversions registered`,
    range: (a, b) => `Likely between ${a} and ${b}`,
    usual: (x) => `A usual month: ${x}`,
    chart: "The road to the end of the month",
    legend: ["Gain so far", "Projection of each day", "Usual shortcut (run rate)"],
    byGoal: "By type of campaign",
    head: ["Campaign", "So far", "Projection", "Against usual", "Status"],
    status: "Behind: the projection is more than 10% below a usual month. Ahead: more than 10% above. A usual month is the average of the last three.",
    states: { bad: "Behind", ok: "On track", good: "Ahead" },
    show: "Show how the month really ended", hide: "Hide the real end",
    truth: (real, p, r) => `The month ended at ${real}. The projection of this day missed by ${p}, and the usual shortcut by ${r}.`,
    note: "Simulated data from an invented phone company. It shows how the method works, not the results of any real company. The likely range covers about 8 of every 10 months.",
    names: { All: "All", Prepaid: "Prepaid", Postpaid: "Postpaid", "Family plan": "Family plan", "Small business": "Small business", Acquisition: "Acquisition", Maintenance: "Maintenance", Upgrade: "Upgrade", Retention: "Retention" },
  },
  es: {
    title: "¿Cómo va a cerrar el mes?",
    lead: "Elige un día del mes. La página muestra solo lo que se sabía ese día y proyecta hacia dónde va cada campaña.",
    back: "Volver al portafolio",
    month: "Mes", segment: "Segmento", day: "Datos hasta el día",
    soFar: "Ganancia hasta hoy", projected: "Cierre proyectado", against: "Frente a un mes normal",
    conversions: (n) => `${n} conversiones registradas`,
    range: (a, b) => `Probablemente entre ${a} y ${b}`,
    usual: (x) => `Un mes normal: ${x}`,
    chart: "El camino hasta el cierre",
    legend: ["Ganancia hasta hoy", "Proyección de cada día", "Atajo habitual (regla de tres)"],
    byGoal: "Por tipo de campaña",
    head: ["Campaña", "Hasta hoy", "Proyección", "Frente a lo normal", "Estado"],
    status: "Atrasada: la proyección está más de 10% por debajo de un mes normal. Adelantada: más de 10% por encima. Un mes normal es el promedio de los últimos tres.",
    states: { bad: "Atrasada", ok: "En camino", good: "Adelantada" },
    show: "Ver cómo cerró el mes de verdad", hide: "Ocultar el cierre real",
    truth: (real, p, r) => `El mes cerró en ${real}. La proyección de este día falló por ${p}, y el atajo habitual por ${r}.`,
    note: "Datos simulados de una empresa de telefonía inventada. Muestran cómo funciona el método, no los resultados de una empresa real. El rango probable cubre cerca de 8 de cada 10 meses.",
    names: { All: "Todos", Prepaid: "Prepago", Postpaid: "Pospago", "Family plan": "Plan familiar", "Small business": "Pequeñas empresas", Acquisition: "Captación", Maintenance: "Mantenimiento", Upgrade: "Upgrade", Retention: "Retención" },
  },
};

const $ = (id) => document.getElementById(id);
const data = await (await fetch("data.json")).json();
const asked = new URLSearchParams(location.search).get("lang");
let lang = asked in TEXT ? asked : navigator.language.startsWith("es") ? "es" : "en";
const state = { month: Object.keys(data.months).at(-1), segment: "All", day: 10, open: false };

const locale = () => (lang === "es" ? "es-EC" : "en-US");
const money = (x) => new Intl.NumberFormat(locale(), { style: "currency", currency: "USD", maximumFractionDigits: 0 }).format(x);
const percent = (x) => `${x > 0 ? "+" : x < 0 ? "−" : ""}${Math.abs(x)}%`;
const change = (value, usual) => Math.round(100 * (value / usual - 1));
const status = (c) => (c < -10 ? "bad" : c > 10 ? "good" : "ok");
const view = (goal = "All") => data.months[state.month][`${state.segment}|${goal}`];
const monthName = (m) => new Intl.DateTimeFormat(lang, { month: "long", year: "numeric", timeZone: "UTC" }).format(new Date(`${m}-01T00:00Z`));

const option = (value, label, chosen) => new Option(label, value, false, value === chosen);

function translate() {
  const t = TEXT[lang];
  document.documentElement.lang = lang;
  document.title = t.title;
  document.querySelectorAll("[data-t]").forEach((el) => (el.textContent = t[el.dataset.t]));
  document.querySelectorAll("[data-lang]").forEach((b) => b.setAttribute("aria-pressed", b.dataset.lang === lang));
  $("month").replaceChildren(...Object.keys(data.months).map((m) => option(m, monthName(m), state.month)));
  $("segment").replaceChildren(...["All", ...data.segments].map((s) => option(s, t.names[s], state.segment)));
  $("chart-title").textContent = t.chart;
  $("legend").replaceChildren(
    ...t.legend.map((label, i) => {
      const el = document.createElement("span");
      el.textContent = label;
      el.style.setProperty("--c", ["var(--ink)", "var(--ship-mark)", "var(--stop-mark)"][i]);
      return el;
    }),
  );
  $("head").innerHTML = `<tr>${t.head.map((h) => `<th scope="col">${h}</th>`).join("")}</tr>`;
}

function chart(v) {
  const small = matchMedia("(max-width: 640px)").matches;
  const W = small ? 480 : 960, H = small ? 330 : 380, left = 56, right = 12, top = 16, bottom = 32;
  const seen = v.days.slice(0, state.day), last = v.days.length;
  const max = 1.12 * Math.max(v.real, v.usual, ...v.days.slice(2).flatMap((d) => [d[3], d[4]]));
  const x = (day) => left + ((day - 1) / (last - 1)) * (W - left - right);
  const y = (value) => H - bottom - (Math.min(value, max) / max) * (H - top - bottom);
  const line = (k) => seen.map((d, i) => `${i ? "L" : "M"}${x(i + 1).toFixed(1)} ${y(d[k]).toFixed(1)}`).join("");
  const step = [5, 10, 20, 25, 50, 100, 200].find((s) => max / 1000 / s <= 6) * 1000;
  let grid = "";
  for (let g = 0; g < max; g += step) grid += `<line x1="${left}" x2="${W - right}" y1="${y(g)}" y2="${y(g)}" stroke="var(--line)"/><text x="${left - 8}" y="${y(g) + 4}" text-anchor="end">${g ? `$${g / 1000}k` : "$0"}</text>`;
  const ticks = [1, 5, 10, 15, 20, 25, last].map((d) => `<text x="${x(d)}" y="${H - 8}" text-anchor="${d === last ? "end" : "middle"}">${d}</text>`).join("");
  const now = v.days[state.day - 1];
  const spread = `<line x1="${x(last)}" x2="${x(last)}" y1="${y(now[2])}" y2="${y(now[3])}" stroke="var(--ship-mark)" stroke-width="8" opacity=".35"/>`;
  const ahead = `<path d="M${x(state.day)} ${y(now[0])}L${x(last)} ${y(now[1])}" stroke="var(--ship-mark)" stroke-dasharray="4 6" stroke-width="2" fill="none"/>`;
  const real = state.open ? `<line x1="${left}" x2="${W - right}" y1="${y(v.real)}" y2="${y(v.real)}" stroke="var(--ink)" stroke-dasharray="2 5" stroke-width="2"/>` : "";
  const paths = [[4, "var(--stop-mark)"], [1, "var(--ship-mark)"], [0, "var(--ink)"]].map(([k, c]) => `<path d="${line(k)}" fill="none" stroke="${c}" stroke-width="${2.5}"/><circle cx="${x(state.day)}" cy="${y(now[k])}" r="${5}" fill="${c}"/>`).join("");
  $("chart").innerHTML = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${TEXT[lang].chart}">${grid}${ticks}${spread}${ahead}${real}${paths}</svg>`;
}

function render() {
  const t = TEXT[lang], v = view(), length = v.days.length;
  state.day = Math.min(state.day, length);
  $("day").max = length;
  $("day").value = state.day;
  const [soFar, projection, low, high, runRate, conversions] = v.days[state.day - 1];
  $("day-label").textContent = `${t.day} ${state.day}`;
  $("so-far").textContent = money(soFar);
  $("conversions").textContent = t.conversions(new Intl.NumberFormat(locale()).format(conversions));
  $("projected").textContent = money(projection);
  $("range").textContent = t.range(money(low), money(high));
  $("against").textContent = percent(change(projection, v.usual));
  $("usual").textContent = t.usual(money(v.usual));
  chart(v);
  $("body").innerHTML = data.goals
    .map((goal) => {
      const g = view(goal), d = g.days[state.day - 1], c = change(d[1], g.usual), s = status(c);
      return `<tr><th scope="row">${t.names[goal]}</th><td>${money(d[0])}</td><td>${money(d[1])}</td><td>${percent(c)}</td><td class="${s}">${t.states[s]}</td></tr>`;
    })
    .join("");
  $("reveal").textContent = state.open ? t.hide : t.show;
  $("reveal").setAttribute("aria-expanded", state.open);
  $("truth").textContent = state.open ? t.truth(money(v.real), money(Math.abs(projection - v.real)), money(Math.abs(runRate - v.real))) : "";
}

$("month").onchange = (e) => ((state.month = e.target.value), (state.open = false), render());
$("segment").onchange = (e) => ((state.segment = e.target.value), render());
$("day").oninput = (e) => ((state.day = Number(e.target.value)), render());
$("reveal").onclick = () => ((state.open = !state.open), render());
document.querySelector("form").onsubmit = (e) => e.preventDefault();
document.querySelectorAll("[data-lang]").forEach((b) => (b.onclick = () => ((lang = b.dataset.lang), translate(), render())));
matchMedia("(max-width: 640px)").onchange = render;
translate();
render();
