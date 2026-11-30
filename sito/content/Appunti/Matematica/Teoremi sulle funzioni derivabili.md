---
title: Teoremi sulle funzioni derivabili
description: Massimi e minimi, teoremi di Fermat, Rolle e Lagrange con i corollari, crescenza e decrescenza con il segno di f′, concavità e flessi con il segno di f″, teorema di De l'Hôpital.
tags:
  - matematica
  - analisi
  - 5SCI
---
> [!info] Collegamenti
> Qui usiamo tutto quello che abbiamo visto nelle [[Derivate]]: definizione, regole di derivazione e [[Derivate#Punti di non derivabilità|punti di non derivabilità]]. L'analogia con la fisica (posizione, velocità, accelerazione) è la stessa del [[Onde suono e luce#Moto armonico|moto armonico]].

## Massimi e minimi

Abbiamo visto come le derivate geometricamente rappresentino il coefficiente angolare della retta tangente a una curva in un dato punto. Questa caratteristica però in analisi matematica viene utilizzata per dedurre il comportamento di alcune caratteristiche delle funzioni che sono molto più interessanti.

- **minimo locale** in $x_0$ se $\;f(x) \geq f(x_0) \quad \forall x \in I(x_0)$
- **massimo locale** in $x_0$ se $\;f(x) \leq f(x_0) \quad \forall x \in I(x_0)$
- **minimo globale** in $x_0$ se $\;f(x) \geq f(x_0) \quad \forall x \in D_f$
- **massimo globale** in $x_0$ se $\;f(x) \leq f(x_0) \quad \forall x \in D_f$

Locale vuol dire che il confronto lo faccio solo con i punti **vicini** a $x_0$ (in un intorno $I(x_0)$), globale vuol dire che lo faccio con **tutti** i punti del dominio.

![Una funzione con un massimo locale, un minimo globale, un massimo globale e un minimo locale](teoremi-estremi.svg)

La caratteristica cruciale di questi punti di massimo e minimo è che si verificano quando c'è un'**inversione della crescita** della funzione: per un massimo, che sia locale o globale, la funzione prima cresce e poi decresce; viceversa succede per un minimo. Questa inversione si traduce esattamente nella condizione di avere la **derivata prima nulla** nei punti di massimo e minimo.

Questo comportamento si vede geometricamente: la derivata è il coefficiente angolare della retta tangente alla funzione ed esprime quanto la funzione sta crescendo. Se la funzione ha un massimo, dovrà crescere fino a un certo punto e poi comincerà a decrescere: in questo passaggio da crescita a decrescita la pendenza passa da positiva a negativa, quindi deve passare per forza per lo zero.

> [!warning] Solo se la funzione è derivabile
> Tutto questo vale nei punti in cui $f$ è **derivabile**. Una funzione può avere un minimo anche in un [[Derivate#Punto angoloso|punto angoloso]] o in una [[Derivate#Cuspide|cuspide]]: per esempio $f(x) = |x|$ ha un minimo in $x = 0$, ma lì la derivata non esiste. Quando cerco massimi e minimi devo quindi guardare anche i punti di non derivabilità.

## Teorema di Fermat

> [!tip] Teorema di Fermat
> $f$ definita in $[a, b]$ e $c \in (a, b)$ punto **interno** in cui $f$ è derivabile:
> $$
> c \text{ è un estremo locale} \quad\Longrightarrow\quad f'(c) = 0
> $$

Questo teorema ci sta dicendo che se una funzione in un intervallo presenta un massimo o un minimo nel punto $c$, allora la sua derivata in quel punto è nulla.

> [!note] Perché $c$ deve essere interno
> Negli estremi dell'intervallo il teorema non vale: $f(x) = x$ in $[0, 1]$ ha il massimo in $x = 1$, ma $f'(1) = 1 \neq 0$. Lì la funzione non deve "girare": l'intervallo semplicemente finisce.

> [!warning] Attenzione
> Nella scrittura del teorema la freccia di implicazione ($\Rightarrow$) ha **intenzionalmente un solo verso**. È vero che se c'è un massimo o un minimo la derivata deve essere nulla, ma **non** è vero che se la derivata è nulla allora ci sarà sempre un massimo o un minimo.

> [!example] Esempio: $f(x) = x^3$
> $$
> f'(x) = 3x^2 \qquad f'(x) = 0 \;\longrightarrow\; 3x^2 = 0 \;\longrightarrow\; x = 0 \;\longrightarrow\; \text{max o min?}
> $$
> ![Grafico di x³: in x = 0 la tangente è orizzontale ma la funzione continua a crescere](teoremi-fermat-cubica.svg)
>
> In $x = 0$ la tangente è orizzontale, ma la funzione cresce prima e continua a crescere dopo: **non è né massimo né minimo**.

> [!tip] Punti stazionari
> Tutti i punti in cui $f'(x_0) = 0$ si chiamano **punti stazionari**, ma **non tutti** sono massimi o minimi.

## Teorema di Rolle

> [!tip] Teorema di Rolle
> **Ipotesi:**
> - $f$ continua in $[a, b]$
> - $f$ derivabile in $(a, b)$
> - $f(a) = f(b)$
>
> **Tesi:**
> $$
> \exists\, c \in (a, b) \ / \ f'(c) = 0
> $$

![Funzione con f(a) = f(b): tra a e b c'è un punto c con tangente orizzontale](teoremi-rolle.svg)

Geometricamente: se la funzione parte e arriva alla stessa altezza senza "salti" e senza "punte", da qualche parte in mezzo deve girare, e lì la tangente è **orizzontale**.

## Teorema di Lagrange

> [!tip] Teorema di Lagrange (o del valor medio)
> **Ipotesi:**
> - $f$ continua in $[a, b]$
> - $f$ derivabile in $(a, b)$
>
> **Tesi:**
> $$
> \exists\, c \in (a, b) \ / \ f'(c) = \frac{f(b) - f(a)}{b - a}
> $$

Cosa rappresenta $\dfrac{f(b) - f(a)}{b - a}$?

![I punti A = (a, f(a)) e B = (b, f(b)), la retta AB e i cateti b − a e f(b) − f(a)](teoremi-lagrange-secante.svg)

$$
\frac{f(b) - f(a)}{b - a} = \frac{\Delta y}{\Delta x} \quad\longrightarrow\quad \text{coefficiente angolare della retta che passa per } A \text{ e } B
$$

![La tangente in c è parallela alla retta AB](teoremi-lagrange-tangente.svg)

Il teorema di Lagrange ci garantisce che, una volta che sappiamo calcolare il coefficiente angolare della retta che passa per $A$ e $B$, siamo sicuri che ci sarà un punto $c$ della nostra funzione in cui la retta tangente ha **lo stesso coefficiente angolare** che abbiamo calcolato poco fa. Questo significa che la derivata prima nel punto $c$ sarà proprio uguale al coefficiente angolare della retta passante per i punti $A$ e $B$: la tangente in $c$ è **parallela** alla retta $AB$.

> [!note] Rolle è un caso particolare di Lagrange
> Se $f(a) = f(b)$ la retta $AB$ è orizzontale, $\dfrac{f(b) - f(a)}{b - a} = 0$ e la tesi di Lagrange diventa $f'(c) = 0$: è proprio il teorema di Rolle.

> [!example] In fisica
> Se $f(t)$ è la posizione, $\dfrac{f(b) - f(a)}{b - a}$ è la **velocità media** tra gli istanti $a$ e $b$ e $f'(c)$ è la **velocità istantanea** in $c$. Lagrange dice che c'è almeno un istante in cui la velocità istantanea è uguale a quella media: se faccio 120 km in un'ora, almeno in un istante il tachimetro ha segnato 120 km/h.

### Corollario 1

> [!tip] Corollario 1
> Se $f'(x) = 0$ per ogni $x \in (a, b)$ $\quad\Longrightarrow\quad$ $f$ è **costante** in $[a, b]$.

Applico Lagrange:

$$
f'(c) = \frac{f(b) - f(a)}{b - a} \qquad \text{ma } f'(c) = 0 \quad\Longrightarrow\quad f(b) - f(a) = 0 \quad\longrightarrow\quad f(b) = f(a)
$$

Noi abbiamo preso come punti $a$ e $b$ e abbiamo trovato che la funzione assume lo stesso valore agli estremi dell'intervallo. Però avremmo potuto prendere **qualunque coppia di punti** $x_1 < x_2$ interna all'intervallo, applicare Lagrange in $[x_1, x_2]$ e avremmo ottenuto sempre $f(x_1) = f(x_2)$: la funzione è quindi costante in tutto l'intervallo.

### Corollario 2

> [!tip] Corollario 2
> Se in un intervallo $I$ vale $f'(x) = g'(x)$ per ogni $x \in I$ $\quad\Longrightarrow\quad$ $f(x) = g(x) + c$ per ogni $x \in I$.

Chiamo $F(x) = f(x) - g(x)$:

$$
F'(x) = f'(x) - g'(x) = 0 \quad \text{e applico il corollario 1}
$$

$$
\longrightarrow\quad F(x) \text{ è costante} \quad\Longrightarrow\quad f(x) - g(x) = c \quad\Longrightarrow\quad f(x) = g(x) + c
$$

Due funzioni con la stessa derivata differiscono per una **costante**: i loro grafici sono uno la traslazione verticale dell'altro.

## Funzioni crescenti e decrescenti con le derivate

Abbiamo visto che c'è un forte legame tra il valore della derivata di una funzione in un punto e come essa si comporta: può crescere, decrescere, avere un massimo o un minimo o essere costante. In questa sezione vediamo come collegare il comportamento della derivata con quello della funzione.

![Pendenza positiva: f cresce; pendenza negativa: f decresce; pendenza nulla: f né cresce né decresce](teoremi-pendenze.svg)

In un intervallo $I$:

$$
f'(x) > 0 \;\Longrightarrow\; f \text{ cresce} \qquad\qquad f'(x) < 0 \;\Longrightarrow\; f \text{ decresce} \qquad\qquad f'(x) = 0 \;\Longrightarrow\; f \text{ è costante}
$$

> [!note] Perché funziona (con Lagrange)
> Prendo due punti qualsiasi $x_1 < x_2$ in $I$. Per Lagrange esiste $c$ tra $x_1$ e $x_2$ con
> $$
> f(x_2) - f(x_1) = f'(c)\,(x_2 - x_1)
> $$
> Siccome $x_2 - x_1 > 0$, il segno di $f(x_2) - f(x_1)$ è il segno di $f'(c)$: se $f' > 0$ allora $f(x_2) > f(x_1)$ e la funzione cresce; se $f' < 0$ decresce.

Avendo capito il legame che c'è tra la crescita o la decrescita della funzione e il segno della derivata, è chiaro che dobbiamo studiare gli **zeri** e il **segno** della derivata:

1. **studio gli zeri:** $\quad f(x) \longrightarrow f'(x) \longrightarrow f'(x) \overset{?}{=} 0 \longrightarrow x = \dots$
2. **studio il segno:** $\quad f(x) \longrightarrow f'(x) \longrightarrow f'(x) > 0 \longrightarrow x < \dots \ \vee \ x > \dots$

In un punto stazionario $x_0$ ho **4 possibilità**:

![I quattro casi del segno di f′ intorno a x₀: + 0 − massimo, − 0 + minimo, + 0 + e − 0 − né massimo né minimo](teoremi-segno-derivata.svg)

In base al segno della derivata prima e al suo cambiamento sappiamo subito se la funzione, prima e dopo il punto in cui la derivata è nulla, cresce o decresce. In due casi c'è un passaggio da crescita a decrescita o viceversa e abbiamo un **massimo** o un **minimo**; negli altri due casi la funzione passa per un punto in cui la derivata è nulla, ma continua a crescere sia prima che dopo oppure continua a decrescere: è un **flesso a tangente orizzontale**.

### Esempi

> [!example] $f(x) = x^2$
> $$
> f'(x) = 2x
> $$
> $$
> f'(x) = 0 \;\longrightarrow\; 2x = 0 \;\longrightarrow\; x = 0 \quad \text{punto stazionario}
> $$
> $$
> f'(x) > 0 \;\longrightarrow\; 2x > 0 \;\longrightarrow\; x > 0
> $$
> ![Grafico di x² e schema del segno di f′: − prima di 0, + dopo: minimo](teoremi-esempio-parabola.svg)
>
> $x = 0$ è un **minimo**!

> [!example] $f(x) = x^3$
> $$
> f'(x) = 3x^2
> $$
> $$
> f'(x) = 0 \;\longrightarrow\; 3x^2 = 0 \;\longrightarrow\; x = 0 \quad \text{punto stazionario}
> $$
> $$
> f'(x) > 0 \;\longrightarrow\; 3x^2 > 0 \quad \forall x \neq 0
> $$
> ![Grafico di x³ e schema del segno di f′: + prima e dopo 0: né massimo né minimo](teoremi-esempio-cubica.svg)
>
> $x = 0$ **non è né minimo né massimo**.

## Concavità e convessità

Abbiamo visto che la derivata prima è una funzione come qualunque altra, perciò nulla ci vieta di calcolare la **derivata seconda** $f''(x)$, ottenuta dalla prima derivandola ancora una volta. Tutte le considerazioni fatte sulla derivata prima si ripetono allo stesso identico modo per la derivata seconda. Se la derivata prima ci diceva quanto rapidamente la nostra funzione cresce o decresce, la derivata seconda ci dà un'altra tipologia di informazione.

![Tre funzioni crescenti: una retta (f′ costante, f″ = 0), una curva che sale sempre più ripida (f′ cresce, f″ > 0) e una che sale sempre meno (f′ decresce, f″ < 0)](teoremi-concavita.svg)

Possiamo osservare che tutte e tre le funzioni sono crescenti nell'intervallo in cui sono disegnate: questo significa che in tutti e tre i casi la derivata prima sarà positiva in quell'intervallo. Però è evidente che le tre funzioni sono profondamente diverse.

In analogia con la fisica possiamo supporre che sull'asse $x$ rappresentiamo il tempo e su quello delle $y$ lo spazio:

- il **primo** grafico rappresenta un **moto rettilineo uniforme**: c'è una retta, quindi la sua derivata (la velocità) sarà costante ed esattamente uguale alla pendenza della retta;
- il **secondo** grafico potrebbe rappresentare un **moto accelerato**: col passare del tempo lo spazio percorso aumenta sempre più rapidamente, quindi la derivata prima non è più costante ma aumenta nel tempo;
- nel **terzo** grafico possiamo immaginare un **moto decelerato**, in cui la velocità, rappresentata dalla derivata prima, diminuisce nel tempo.

In questa analogia fisica la derivata seconda rappresenta proprio l'**accelerazione**, che ci dice quanto rapidamente varia la velocità, che a sua volta ci dice quanto rapidamente varia lo spazio. Il comportamento della derivata seconda è strettamente legato alla **concavità** oppure **convessità** della funzione.

$$
f''(x) > 0 \;\Longrightarrow\; f' \text{ cresce} \qquad\qquad f''(x) < 0 \;\Longrightarrow\; f' \text{ decresce}
$$

esattamente come succedeva per $f$ e $f'$.

### Segno di $f''$

> [!tip] Come ricordarlo
> - funzione **conVessa** $\;\cup\;$ → la V somiglia a $\cup$, come la U di **piÙ** → $f''(x) > 0$
> - funzione **concAva** $\;\cap\;$ → la A somiglia a $\cap$, come la N di **meNo** → $f''(x) < 0$

Quando studio il **segno di $f''(x)$** scopro la **concavità** della funzione. I punti in cui la concavità **cambia** si chiamano **punti di flesso**.

![Schema del segno di f″: + + − + con ∪ ∪ ∩ ∪; in x₁ la concavità non cambia, in x₂ e x₃ sì: sono flessi](teoremi-segno-derivata-seconda.svg)

> [!warning] Non basta $f''(x_0) = 0$
> Come per massimi e minimi, conta il **cambio di segno**: in $x_1$ la derivata seconda si annulla ma resta positiva prima e dopo, quindi la concavità non cambia e $x_1$ **non** è un flesso.

> [!example] Esempio: $f(x) = x^3$
> $$
> f'(x) = 3x^2 \qquad f'(x) = 0 \;\to\; x = 0 \qquad f'(x) > 0 \;\to\; \forall x \neq 0 \qquad \text{no max o min}
> $$
> $$
> f''(x) = 6x \qquad f''(x) > 0 \;\longrightarrow\; x > 0
> $$
> ![Grafico di x³: concava (rossa) per x < 0, convessa (verde) per x > 0, flesso in 0](teoremi-flesso-cubica.svg)
>
> Per $x < 0$ la funzione è **concava**, per $x > 0$ è **convessa**: in $x = 0$ c'è un **flesso** (a tangente orizzontale, perché anche $f'(0) = 0$).

## Teorema di De l'Hôpital

Abbiamo compreso come le derivate ci permettono di dedurre comportamenti e caratteristiche delle funzioni quando dobbiamo fare uno studio di funzione. Abbiamo anche compreso il significato geometrico e fisico delle derivate prime e seconde. L'ultimo tassello che manca è un altro importante utilizzo delle derivate: il **calcolo di alcuni limiti** particolari, le forme indeterminate $\dfrac{0}{0}$ e $\dfrac{\infty}{\infty}$.

> [!tip] Teorema di De l'Hôpital
> Siano $f(x)$ e $g(x)$ due funzioni derivabili in un intorno $I$ di $x_0$ (escluso al più $x_0$), con $g'(x) \neq 0$ per ogni $x \in I$, $x \neq x_0$.
>
> Se
> $$
> \lim_{x \to x_0} f(x) = \lim_{x \to x_0} g(x) = 0 \qquad \text{oppure} \qquad \lim_{x \to x_0} f(x) = \pm\infty \ \text{ e } \ \lim_{x \to x_0} g(x) = \pm\infty
> $$
> e **se esiste**
> $$
> \lim_{x \to x_0} \frac{f'(x)}{g'(x)} \quad\Longrightarrow\quad \lim_{x \to x_0} \frac{f(x)}{g(x)} = \lim_{x \to x_0} \frac{f'(x)}{g'(x)}
> $$

> [!warning] Attenzione
> - Si derivano **separatamente** numeratore e denominatore: **non** è la derivata del quoziente.
> - Prima di applicarlo controllo che sia davvero una forma $\frac{0}{0}$ o $\frac{\infty}{\infty}$.
> - Vale anche per $x \to \pm\infty$, e se dopo averlo applicato ottengo di nuovo una forma indeterminata posso **riapplicarlo**.

> [!example] Esempi
> Forma $\frac{0}{0}$, applicato due volte:
> $$
> \lim_{x \to 0} \frac{1 - \cos x}{x^2} \overset{H}{=} \lim_{x \to 0} \frac{\sin x}{2x} \overset{H}{=} \lim_{x \to 0} \frac{\cos x}{2} = \frac{1}{2}
> $$
> Forma $\frac{\infty}{\infty}$:
> $$
> \lim_{x \to +\infty} \frac{\ln x}{x} \overset{H}{=} \lim_{x \to +\infty} \frac{1/x}{1} = 0 \qquad\qquad \lim_{x \to +\infty} \frac{x^2}{e^x} \overset{H}{=} \lim_{x \to +\infty} \frac{2x}{e^x} \overset{H}{=} \lim_{x \to +\infty} \frac{2}{e^x} = 0
> $$
> Questi ultimi due confermano la **gerarchia degli infiniti**: l'esponenziale va all'infinito più velocemente di qualunque potenza, e qualunque potenza più velocemente del logaritmo.
