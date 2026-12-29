const asked = new URLSearchParams(location.search).get("lang");
const links = [...document.querySelectorAll("[data-es]")].map((a) => ({ a, en: a.href, es: a.dataset.es }));

function show(lang) {
  document.documentElement.lang = lang;
  document.title = lang === "es" ? "Luis Figueroa · Portafolio de análisis de datos" : "Luis Figueroa · Data analytics portfolio";
  document.querySelectorAll("button[data-lang]").forEach((b) => b.setAttribute("aria-pressed", b.dataset.lang === lang));
  links.forEach((l) => (l.a.href = l[lang]));
  document.querySelectorAll("[data-keep]").forEach((a) => (a.search = `lang=${lang}`));
}

document.querySelectorAll("button[data-lang]").forEach((b) => (b.onclick = () => show(b.dataset.lang)));
show(["en", "es"].includes(asked) ? asked : navigator.language.startsWith("es") ? "es" : "en");
