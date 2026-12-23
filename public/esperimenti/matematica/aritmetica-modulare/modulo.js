// Divisione con resto tra interi grandi quanto si vuole (BigInt).
// Nessuna dipendenza dal browser: si può provare anche con node.

export const MAX_CIFRE = 120;

// Testo → BigInt, oppure null se non è un numero intero.
export function leggiIntero(testo) {
  let t = testo.replace(/\s/g, "").replace(/^[−–]/, "-");
  // il punto vale solo come separatore delle migliaia: 1.000 sì, 1.5 no
  if (/^-?\d{1,3}(\.\d{3})+$/.test(t)) t = t.replaceAll(".", "");
  return /^-?\d+$/.test(t) ? BigInt(t) : null;
}

// a = q·n + r con 0 ≤ r < n. L'operatore / di BigInt tronca verso lo zero:
// con a negativo darebbe un resto negativo, quindi il quoziente va
// arrotondato per difetto.
export function dividi(a, n) {
  let q = a / n;
  if (a % n < 0n) q -= 1n;
  return { q, r: a - q * n };
}
