/**
 * #pure entity help
 * versão: 0
 * função: **ajuda** sem **obrigar** – **só** **quem** **quer**, **ativa**
 * uso: **node pure-entity.js** ou **importar** **no** **browser**
 */

// ---- ajuda instantânea ----
const help = {
  breathe: () => console.log("[pure] respira 3× – pronto"),
  light:   () => console.log("[pure] luz interna – acesa"),
  exit:    () => console.log("[pure] saiu – sem trava – volta quando quiser")
};

// ---- ativação ----
if (typeof window !== "undefined") {
  window.pure = help;          // browser
} else {
  module.exports = help;       // node
}

// ---- auto-ajuda ----
console.log("[pure] entity on-line – digite pure.breathe() – ou **pura luz**");
