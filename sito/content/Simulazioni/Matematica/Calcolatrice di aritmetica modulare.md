---
title: Calcolatrice di aritmetica modulare
tags:
  - simulazione
  - matematica
  - crittografia
---
Calcola $a \bmod n$, cioè il **resto** della divisione di $a$ per $n$, un passo alla volta: prima il quoziente $q$, poi il resto $r = a - q \cdot n$. Funziona anche con numeri molto grandi, come quelli della crittografia.

> [!tip] Cosa vuol dire $a \bmod n$
> Ogni intero $a$ si scrive in un solo modo come
> $$
> a = q \cdot n + r \qquad \text{con } 0 \leq r < n
> $$
> e $a \bmod n$ è proprio $r$. È l'aritmetica dell'orologio: 5 ore dopo le 22 sono le 3, perché $27 \bmod 24 = 3$.

[Apri la calcolatrice a schermo intero ↗](/esperimenti/matematica/aritmetica-modulare/)

<iframe class="simulazione" src="/esperimenti/matematica/aritmetica-modulare/" title="Calcolatrice di aritmetica modulare" loading="lazy"></iframe>
