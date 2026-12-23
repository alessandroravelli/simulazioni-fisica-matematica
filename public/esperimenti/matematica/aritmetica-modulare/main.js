import { leggiIntero, dividi, MAX_CIFRE } from "./modulo.js";

const $ = (id) => document.getElementById(id);
const campi = { a: $("input-a"), n: $("input-n") };

let attivo = "a"; // campo in cui scrive il tastierino
let a = null; // null = i dati inseriti non sono validi
let n = null;

const scrivi = (x) => x.toString().replace("-", "−");
const traParentesi = (x) => (x < 0n ? `(${scrivi(x)})` : scrivi(x));

function attiva(nome) {
  attivo = nome;
  $("campo-attivo").textContent = nome;
  for (const [k, el] of Object.entries(campi)) el.classList.toggle("attivo", k === nome);
}

function controlla() {
  const va = leggiIntero(campi.a.value);
  const vn = leggiIntero(campi.n.value);
  if (!campi.a.value.trim() || !campi.n.value.trim()) return { errore: "Scrivi sia a sia n." };
  if (va === null || vn === null) return { errore: "a e n devono essere numeri interi." };
  if (vn <= 0n) return { errore: "Il modulo n deve essere maggiore di zero." };
  return { va, vn };
}

// Rilegge i due numeri e riparte dal primo passo.
function aggiorna() {
  const { va, vn, errore } = controlla();
  a = errore ? null : va;
  n = errore ? null : vn;
  $("errore").textContent = errore ?? "";
  $("errore").classList.toggle("visibile", Boolean(errore));
  $("problema").textContent = errore ? "a mod n = ?" : `${scrivi(a)} mod ${scrivi(n)} = ?`;
  for (const id of ["svolgimento-quoziente", "svolgimento-resto", "esito"]) $(id).hidden = true;
  $("bottone-quoziente").disabled = Boolean(errore);
  $("bottone-resto").disabled = true;
  $("passo-quoziente").classList.toggle("bloccato", Boolean(errore));
  $("passo-resto").classList.add("bloccato");
}

function mostraQuoziente() {
  const { q } = dividi(a, n);
  const nota =
    a < 0n
      ? "a è negativo: il quoziente si arrotonda per difetto, così il resto non è mai negativo."
      : "È la parte intera della divisione: i decimali non servono.";
  $("svolgimento-quoziente").innerHTML = `${scrivi(a)} ÷ ${scrivi(n)} → q = <b>${scrivi(q)}</b><small>${nota}</small>`;
  $("svolgimento-quoziente").hidden = false;
  $("bottone-quoziente").disabled = true;
  $("bottone-resto").disabled = false;
  $("passo-resto").classList.remove("bloccato");
}

function mostraResto() {
  const { q, r } = dividi(a, n);
  $("svolgimento-resto").innerHTML =
    `${scrivi(a)} − ${traParentesi(q)} × ${scrivi(n)} = ${scrivi(a)} − ${traParentesi(q * n)} = <b>${scrivi(r)}</b>`;
  $("svolgimento-resto").hidden = false;
  $("bottone-resto").disabled = true;
  $("esito").textContent = `${scrivi(a)} mod ${scrivi(n)} = ${scrivi(r)}`;
  $("esito").hidden = false;
}

function scriviNelCampo(testo) {
  if (testo.length > MAX_CIFRE) return;
  campi[attivo].value = testo;
  aggiorna();
}

function premi(tasto) {
  const valore = campi[attivo].value;
  const { cifra, zeri, azione } = tasto.dataset;
  if (cifra) scriviNelCampo(valore === "0" ? cifra : valore + cifra);
  else if (zeri) {
    const x = leggiIntero(valore) ?? 1n; // campo vuoto: scrive direttamente la potenza
    scriviNelCampo((x * 10n ** BigInt(zeri)).toString());
  } else if (azione === "svuota") scriviNelCampo("");
  else if (azione === "indietro") scriviNelCampo(valore.slice(0, -1));
  else if (azione === "segno") scriviNelCampo(/^[-−–]/.test(valore) ? valore.slice(1) : "-" + valore);
}

for (const [nome, el] of Object.entries(campi)) {
  el.maxLength = MAX_CIFRE;
  el.addEventListener("focus", () => attiva(nome));
  el.addEventListener("input", aggiorna);
  // Invio: esegue il prossimo passo
  el.addEventListener("keydown", (e) => {
    if (e.key !== "Enter") return;
    if (!$("bottone-quoziente").disabled) mostraQuoziente();
    else if (!$("bottone-resto").disabled) mostraResto();
  });
}
document.querySelectorAll(".tasto").forEach((t) => t.addEventListener("click", () => premi(t)));
$("bottone-quoziente").addEventListener("click", mostraQuoziente);
$("bottone-resto").addEventListener("click", mostraResto);
$("bottone-casuali").addEventListener("click", () => {
  const vn = 5 + Math.floor(Math.random() * 95);
  campi.n.value = vn;
  campi.a.value = vn + 1 + Math.floor(Math.random() * 9900);
  aggiorna();
});

attiva("a");
aggiorna();
