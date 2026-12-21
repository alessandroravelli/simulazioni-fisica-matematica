---
title: Trigonometria
description: Notazione canonica del triangolo, primo e secondo teorema sui triangoli rettangoli, risoluzione dei triangoli rettangoli, area di un triangolo, teorema della corda, teorema dei seni e teorema del coseno.
tags:
  - matematica
  - trigonometria
  - 4SCI
---
La trigonometria è una branca della matematica che si preoccupa di studiare le relazioni geometriche tra gli **angoli** e i **lati** di un triangolo.

> [!info] Collegamenti
> Qui usiamo le funzioni seno, coseno e tangente, i valori notevoli e la relazione fondamentale della [[Goniometria]]. In fisica la trigonometria serve ogni volta che scomponi un vettore, per esempio nel [[Onde suono e luce#Moto armonico|moto armonico]] o nello [[Onde suono e luce#Lo sfasamento tra due onde|sfasamento tra due onde]].

## Definizione canonica di un triangolo

![Triangolo ABC con i lati a, b, c e gli angoli α, β, γ](trig-triangolo-canonico.svg)

Tutte le lettere canonicamente vengono assegnate in ordine **antiorario** come segue:

- **MAIUSCOLE**: vertici $A$, $B$, $C$;
- **minuscole**: lati $a$, $b$, $c$;
- **greche**: angoli $\alpha$, $\beta$, $\gamma$.

Il lato $a$ è **opposto** al vertice $A$ e l'angolo $\alpha$ è quello che si trova **in** $A$; allo stesso modo $b$ è opposto a $B$ e $\beta$ è in $B$, $c$ è opposto a $C$ e $\gamma$ è in $C$.

## Primo teorema sui triangoli rettangoli

> [!tip] Primo teorema
> In un triangolo rettangolo la misura di un cateto è uguale a quella dell'ipotenusa moltiplicata per il **seno dell'angolo opposto** al cateto, oppure moltiplicata per il **coseno dell'angolo adiacente** al cateto.
> $$
> \text{cateto} = \text{ipotenusa} \cdot \sin(\text{angolo opposto}) = \text{ipotenusa} \cdot \cos(\text{angolo adiacente})
> $$

![Triangolo rettangolo in A: ipotenusa a, cateti b e c, angoli acuti β e γ](trig-rettangolo.svg)

Con l'angolo retto in $A$, cioè $\alpha = \dfrac{\pi}{2}$, l'ipotenusa è $a$ e i cateti sono $b$ e $c$:

$$
c = a \sin\gamma = a \cos\beta \qquad\qquad b = a \sin\beta = a \cos\gamma
$$

> [!note] Da dove viene
> È la definizione di seno e coseno sulla [[Goniometria#Funzioni goniometriche|circonferenza goniometrica]]: se metto il vertice $B$ nell'origine e il lato $c$ sull'asse $x$, l'ipotenusa fa da raggio e i cateti sono le sue proiezioni sugli assi. Sulla circonferenza di raggio 1 le proiezioni valgono $\cos\beta$ e $\sin\beta$; con raggio $a$ tutto si moltiplica per $a$.

> [!example] Esempio: ipotenusa e un cateto
> ![Triangolo rettangolo con ipotenusa 5 e cateto 3: c = ?](trig-esempio-ipotenusa-5.svg)
>
> Dati $a = 5$, $b = 3$, $\alpha = \dfrac{\pi}{2}$, trovo $c$, $\sin\gamma$ e $\sin\beta$.
>
> Con il teorema di Pitagora:
> $$
> c = \sqrt{5^2 - 3^2} = 4
> $$
> Con il primo teorema:
> $$
> c = a \sin\gamma \;\longrightarrow\; \sin\gamma = \frac{c}{a} = \frac{4}{5} \qquad\qquad b = a \sin\beta \;\longrightarrow\; \sin\beta = \frac{b}{a} = \frac{3}{5}
> $$
> $$
> \gamma = \arcsin\frac{4}{5} \simeq 53° \qquad\qquad \beta = \arcsin\frac{3}{5} \simeq 37°
> $$
> Controllo: $\beta + \gamma = 90°$, come deve essere per i due angoli acuti di un triangolo rettangolo.

## Secondo teorema sui triangoli rettangoli

> [!tip] Secondo teorema
> In un triangolo rettangolo la misura di un cateto è uguale a quella dell'altro cateto moltiplicata per la **tangente dell'angolo opposto** al primo cateto, oppure moltiplicata per la **cotangente dell'angolo adiacente** al primo cateto.
> $$
> b = c \cdot \tan\beta \qquad\qquad b = c \cdot \cot\gamma
> $$

**Dimostrazione.** Dal primo teorema:

$$
b = a \sin\beta \qquad\qquad c = a \cos\beta \;\longrightarrow\; a = \frac{c}{\cos\beta}
$$

e sostituendo nella prima:

$$
b = \frac{c}{\cos\beta} \cdot \sin\beta = c \cdot \tan\beta
$$

La seconda forma segue perché $\beta$ e $\gamma$ sono complementari: $\tan\beta = \cot\left(\dfrac{\pi}{2} - \beta\right) = \cot\gamma$.

> [!example] Esempio: un cateto e un angolo
> ![Triangolo rettangolo con c = √3 e angolo π/6 in B: a e b incognite](trig-esempio-pi6.svg)
>
> Dati $\alpha = \dfrac{\pi}{2}$, $\beta = \dfrac{\pi}{6}$ (quindi $\gamma = \dfrac{\pi}{3}$) e $c = \sqrt3$, trovo $b$ e $a$.
>
> Con il secondo teorema:
> $$
> \frac{b}{c} = \tan\frac{\pi}{6} = \frac{\sqrt3}{3} \;\longrightarrow\; b = \frac{\sqrt3}{3} \cdot \sqrt3 = 1
> $$
> Con Pitagora:
> $$
> a = \sqrt{1 + 3} = 2
> $$

## Risolvere un triangolo rettangolo

**Risolvere** un triangolo vuol dire trovare tutti i lati e tutti gli angoli. In un triangolo rettangolo, oltre all'angolo retto, bastano **due** dati, di cui almeno un lato. Gli strumenti sono sempre gli stessi: Pitagora, i due teoremi e il fatto che $\beta + \gamma = \dfrac{\pi}{2}$.

> [!example] Dati i due cateti: $b = 6$, $c = 8$
> Con Pitagora: $a = \sqrt{36 + 64} = 10$.
>
> Dalle relazioni $b = a \sin\beta$ e $c = a\sin\gamma$:
> $$
> \sin\beta = \frac{b}{a} = \frac{6}{10} = \frac{3}{5} \qquad\qquad \sin\gamma = \frac{c}{a} = \frac{8}{10} = \frac{4}{5}
> $$
> $$
> \beta = \arcsin\frac{3}{5} \simeq 37° \qquad\qquad \gamma = \arcsin\frac{4}{5} \simeq 53°
> $$
> (con la calcolatrice, arrotondando a meno di un grado).

> [!example] Dati un cateto e un angolo acuto: $b = 4$, $\beta = \arcsin\dfrac{2\sqrt5}{5}$
> Con la calcolatrice $\beta \simeq 63°$, e siccome gli angoli acuti sono complementari:
> $$
> \gamma = 90° - \beta \simeq 90° - 63° \simeq 27°
> $$
> Per il cateto $c$ uso il secondo teorema, $c = b \cot\beta$. Non serve la calcolatrice: conosco $\sin\beta$, e $\beta$ è acuto, quindi $\cos\beta > 0$:
> $$
> \cos\beta = +\sqrt{1 - \sin^2\beta} = \sqrt{1 - \frac{4}{5}} = \frac{1}{\sqrt5} \qquad\qquad \cot\beta = \frac{\cos\beta}{\sin\beta} = \frac{1}{\sqrt5} \cdot \frac{5}{2\sqrt5} = \frac{1}{2}
> $$
> $$
> c = b \cot\beta = 4 \cdot \frac{1}{2} = 2 \qquad\qquad a = \sqrt{b^2 + c^2} = \sqrt{16 + 4} = 2\sqrt5
> $$
> In alternativa l'ipotenusa si trova con il primo teorema: $a = \dfrac{b}{\sin\beta}$.

> [!example] Dati l'ipotenusa e un angolo acuto: $a = 6$, $\beta = 35°$
> $$
> \gamma = 90° - 35° = 55°
> $$
> I valori di seno e coseno di $35°$ non sono notevoli, quindi servono i valori approssimati della calcolatrice:
> $$
> c = a \cos\beta = 6 \cos 35° \simeq 4{,}91 \qquad\qquad b = a \sin\beta = 6 \sin 35° \simeq 3{,}44
> $$

## Area di un triangolo

Sappiamo in generale che l'area di un triangolo si misura con la formula nota "un mezzo base per altezza":

$$
S = \frac{1}{2}\, b \cdot h
$$

In trigonometria, però, è possibile generalizzare questa formula utilizzando il primo teorema sui triangoli rettangoli.

![Triangolo ABC con l'altezza CH relativa al lato AB](trig-area.svg)

$$
S = \frac{1}{2}\, \overline{AB} \cdot \overline{CH}
$$

Il triangolo $AHC$ è rettangolo in $H$, con ipotenusa $\overline{AC} = b$ e il cateto $CH$ opposto all'angolo $\alpha$:

$$
\overline{AB} = c \qquad\qquad \overline{CH} = \overline{AC} \cdot \sin\alpha = b \sin\alpha
$$

$$
\longrightarrow\quad S = \frac{1}{2}\, bc \cdot \sin\alpha
$$

> [!tip] Area di un triangolo
> L'area di un triangolo è un mezzo per il prodotto di **due lati** per il **seno dell'angolo compreso** tra essi:
> $$
> S = \frac{1}{2}\, bc \sin\alpha = \frac{1}{2}\, ac \sin\beta = \frac{1}{2}\, ab \sin\gamma
> $$
> Indipendentemente da quale coppia di lati prendiamo, la formula è sempre vera.

> [!note] E se l'angolo è ottuso?
> Se $\alpha$ è ottuso il piede $H$ dell'altezza cade fuori dal lato $AB$, sul suo prolungamento. Nel triangolo rettangolo $AHC$ l'angolo in $A$ diventa $\pi - \alpha$, ma $\sin(\pi - \alpha) = \sin\alpha$ ([[Goniometria#Archi associati|archi associati]]): la formula resta la stessa.

> [!example] Esempio
> Triangolo con $\overline{AB} = 4\,\text{m}$, $\overline{AC} = 3\,\text{m}$, $B\hat{A}C = \dfrac{2\pi}{3}$:
> $$
> S = \frac{1}{2}\, \overline{AB} \cdot \overline{AC} \cdot \sin B\hat{A}C = \frac{1}{2} \cdot 4\,\text{m} \cdot 3\,\text{m} \cdot \sin\frac{2\pi}{3} = \frac{1}{2} \cdot 12\,\text{m}^2 \cdot \frac{\sqrt3}{2} = 3\sqrt3\ \text{m}^2
> $$

## Teorema della corda

### Corde, angoli al centro e alla circonferenza

Quando si considera una circonferenza, la **corda** è definita come un segmento con entrambi gli estremi appartenenti alla circonferenza stessa. Tra tutte le corde una è particolarmente speciale: il **diametro**, la corda che passa per il centro (ed è la più lunga).

![Circonferenza di centro O con una corda AB e un diametro](trig-corda.svg)

Una volta disegnata una corda $AB$ possiamo definire due angoli:

- l'**angolo al centro**, che si ottiene collegando gli estremi della corda con il centro $O$;
- l'**angolo alla circonferenza**, che si ottiene collegando gli estremi della corda con un punto $V$ qualsiasi della circonferenza.

![L'angolo al centro AOB vale 2α, l'angolo alla circonferenza AVB vale α](trig-angolo-centro.svg)

> [!tip] Angolo al centro e angolo alla circonferenza
> L'angolo al centro è il **doppio** dell'angolo alla circonferenza che insiste sullo stesso arco.

Una corda divide la circonferenza in **due archi**. Tutti gli angoli alla circonferenza che insistono sullo **stesso arco** sono **uguali** (sono tutti la metà dello stesso angolo al centro). Quelli che stanno dall'altra parte, cioè che insistono sull'altro arco, sono i loro **supplementari**:

$$
\beta = \pi - \alpha
$$

![Angoli alla circonferenza sulla corda AB: quelli da una parte valgono tutti α, quelli dall'altra tutti β = π − α](trig-stesso-arco.svg)

### Il teorema

> [!tip] Teorema della corda
> La misura di una corda di una circonferenza è uguale al prodotto della misura del **diametro** per il **seno** di uno qualunque degli angoli alla circonferenza che insistono su uno dei due archi sottesi alla corda.
> $$
> \overline{AB} = 2r \sin\alpha = 2r \sin(\pi - \alpha) = 2r \sin\beta
> $$

![Teorema della corda: il diametro AC, il triangolo ABC rettangolo in B, l'angolo α in C e in D, l'angolo β in E](trig-teorema-corda.svg)

**Dimostrazione** (con il primo teorema sui triangoli rettangoli).

1. Traccio il diametro $AC$ che parte da un estremo della corda: $\overline{AC} = 2r$.
2. Il triangolo $ABC$ è **rettangolo in $B$**, perché l'angolo $A\hat{B}C$ insiste su una semicirconferenza: è la metà dell'angolo al centro piatto, cioè $\dfrac{\pi}{2}$.
3. L'angolo $A\hat{C}B$ insiste sullo stesso arco $AB$ dell'angolo $\alpha$ in $D$, quindi **vale $\alpha$**.
4. Nel triangolo rettangolo $ABC$ l'ipotenusa è $AC$ e il cateto $AB$ è opposto all'angolo in $C$. Per il primo teorema:
$$
\overline{AB} = \overline{AC} \cdot \sin\alpha = 2r \sin\alpha
$$
5. Gli angoli sull'altro arco valgono $\beta = \pi - \alpha$ e $\sin(\pi - \alpha) = \sin\alpha$: la formula vale anche con $\beta$.

> [!example] Esempio: la misura di una corda
> In una circonferenza di raggio $r$ trovo la corda $AB$ sapendo che $\cos\alpha = \dfrac{3}{5}$, con $\alpha$ uno degli angoli alla circonferenza che insistono su uno degli archi $AB$.
>
> Mi serve il seno. $\alpha$ è un angolo alla circonferenza, quindi $0 < \alpha < \pi$ e il seno è **positivo**:
> $$
> \sin\alpha = +\sqrt{1 - \cos^2\alpha} = \sqrt{1 - \frac{9}{25}} = \frac{4}{5}
> $$
> $$
> \overline{AB} = 2r \sin\alpha = 2r \cdot \frac{4}{5} = \frac{8}{5}\, r
> $$

> [!example] Esempio: gli angoli, data la corda
> Il teorema si può usare anche al contrario. In una circonferenza di raggio $r$ una corda misura $\overline{AB} = r\sqrt3$. Quanto valgono gli angoli alla circonferenza che insistono sugli archi $AB$?
> $$
> r\sqrt3 = 2r \sin\alpha \;\longrightarrow\; \sin\alpha = \frac{\sqrt3}{2}
> $$
> Le soluzioni con $0 < \alpha < \pi$ sono:
> $$
> \alpha = \frac{\pi}{3} \qquad \text{e} \qquad \alpha = \frac{2\pi}{3}
> $$
> Gli angoli che insistono sull'arco **minore** misurano $\dfrac{\pi}{3}$, quelli sull'arco **maggiore** $\dfrac{2\pi}{3}$ (sono supplementari, come deve essere). Ritroviamo un risultato della geometria euclidea: una corda lunga $r\sqrt3$ è il lato del **triangolo equilatero** inscritto nella circonferenza.

> [!example] Esercizio guidato: area con due corde
> In una circonferenza di centro $O$ e raggio $r$ considero due corde $\overline{AB} = r\sqrt2$ e $\overline{BC} = \dfrac{8}{5}\, r$, con $B\hat{A}C = \alpha$ acuto. Trovo l'area del triangolo $ABC$.
>
> ![Circonferenza di centro O con il triangolo ABC: AB = r√2, BC = 8/5 r, angolo α in A, π/4 in C, angolo retto AOB e angolo 2α in BOC](trig-esercizio-corde.svg)
>
> **1. L'angolo in $C$.** Teorema della corda sulla corda $AB$:
> $$
> r\sqrt2 = 2r \sin A\hat{C}B \;\longrightarrow\; \sin A\hat{C}B = \frac{\sqrt2}{2} \;\longrightarrow\; A\hat{C}B = \frac{\pi}{4}
> $$
> (nella figura $C$ è sull'arco maggiore). Quindi l'angolo al centro è $A\hat{O}B = \dfrac{\pi}{2}$.
>
> **2. Seno e coseno di $\alpha$.** Teorema della corda sulla corda $BC$:
> $$
> \frac{8}{5}\, r = 2r \sin\alpha \;\longrightarrow\; \sin\alpha = \frac{4}{5} \qquad \alpha \text{ acuto} \;\longrightarrow\; \cos\alpha = +\sqrt{1 - \frac{16}{25}} = \frac{3}{5}
> $$
> **3. L'angolo in $B$.** La somma degli angoli interni è $\pi$:
> $$
> A\hat{B}C = \pi - \alpha - \frac{\pi}{4} = \frac{3\pi}{4} - \alpha
> $$
> **4. L'area**, con la formula dei due lati e dell'angolo compreso:
> $$
> S = \frac{1}{2} \cdot r\sqrt2 \cdot \frac{8}{5}\, r \cdot \sin\left(\frac{3\pi}{4} - \alpha\right)
> $$
> Con la [[Goniometria#Formule di addizione e sottrazione|formula di sottrazione]] del seno:
> $$
> \sin\left(\frac{3\pi}{4} - \alpha\right) = \sin\frac{3\pi}{4}\cos\alpha - \cos\frac{3\pi}{4}\sin\alpha = \frac{\sqrt2}{2} \cdot \frac{3}{5} + \frac{\sqrt2}{2} \cdot \frac{4}{5} = \frac{7\sqrt2}{10}
> $$
> $$
> S = \frac{1}{2} \cdot \frac{8\sqrt2}{5}\, r^2 \cdot \frac{7\sqrt2}{10} = \frac{1}{2} \cdot \frac{112}{50}\, r^2 = \frac{28}{25}\, r^2
> $$

> [!question] Prova tu
> 1. Due corde consecutive di una circonferenza di raggio $r$ sono tali che $\overline{AB} = \dfrac{r}{2}$, $\overline{BC} = \dfrac{3}{2}\, r$ e $A\hat{B}C$ è ottuso. Calcola l'area del triangolo $ABC$. $\quad\left[\dfrac{3(3\sqrt{15} + \sqrt7)}{128}\, r^2\right]$
> 2. In una circonferenza di raggio $r$ considera due corde $\overline{AB} = r\sqrt2$ e $\overline{BC} = \dfrac{6}{5}\, r$, tali che $A\hat{C}B$ sia acuto. Determina la misura della corda $AC$. Come cambierebbe la risposta se $A\hat{C}B$ fosse ottuso? $\quad\left[\dfrac{7\sqrt2}{5}\, r;\ \dfrac{\sqrt2}{5}\, r\right]$

## Teoremi sui triangoli qualunque

### Teorema dei seni

> [!tip] Teorema dei seni
> In un qualunque triangolo il rapporto fra la misura di ciascun lato e il seno dell'angolo opposto è **costante** ed è esattamente uguale al **diametro** della circonferenza in cui il triangolo è inscritto.
> $$
> \frac{a}{\sin\alpha} = \frac{b}{\sin\beta} = \frac{c}{\sin\gamma} = 2r
> $$

![Triangolo ABC inscritto in una circonferenza di raggio r](trig-teorema-seni.svg)

**Dimostrazione.** Ogni lato è una corda della circonferenza circoscritta, e l'angolo opposto è un angolo alla circonferenza che insiste su quella corda. Per il teorema della corda:

$$
\left.
\begin{aligned}
a &= 2r \sin\alpha \\
b &= 2r \sin\beta \\
c &= 2r \sin\gamma
\end{aligned}
\right\}
\quad\Longrightarrow\quad
\frac{a}{\sin\alpha} = \frac{b}{\sin\beta} = \frac{c}{\sin\gamma} = 2r
$$

> [!note] Corollari
> 1. Il raggio della circonferenza circoscritta:
> $$
> r = \frac{a}{2\sin\alpha} = \frac{b}{2\sin\beta} = \frac{c}{2\sin\gamma}
> $$
> 2. Il rapporto tra due lati è uguale al rapporto tra i seni degli angoli opposti:
> $$
> \frac{a}{b} = \frac{\sin\alpha}{\sin\beta}
> $$
> 3. Il rapporto $\dfrac{a}{\sin\alpha}$ è **invariante** per un triangolo, ma dipende da triangolo a triangolo (è il diametro della sua circonferenza circoscritta).
> 4. Se $\alpha = 90°$ allora $a = 2r$ è un diametro (l'ipotenusa) e $b = a\sin\beta$: ottengo il **primo teorema sui triangoli rettangoli**.

> [!example] Esempio
> In un triangolo $ABC$: $B\hat{A}C = 60°$, $A\hat{B}C = 45°$ e $\overline{BC} = 5\,\text{m}$. Trovo $\overline{AC}$.
>
> $BC$ è opposto all'angolo in $A$ e $AC$ è opposto all'angolo in $B$:
> $$
> \frac{\overline{BC}}{\sin 60°} = \frac{\overline{AC}}{\sin 45°}
> \;\longrightarrow\;
> \overline{AC} = \overline{BC} \cdot \frac{\sin 45°}{\sin 60°} = 5\,\text{m} \cdot \frac{\frac{\sqrt2}{2}}{\frac{\sqrt3}{2}} = \frac{5\sqrt6}{3}\ \text{m}
> $$

### Teorema del coseno

Il teorema del coseno (o di **Carnot**) è una **generalizzazione del teorema di Pitagora**.

> [!tip] Teorema del coseno
> In un triangolo il quadrato della misura di un lato è uguale alla somma dei quadrati delle misure degli altri due, diminuita del doppio prodotto delle misure di questi due lati per il coseno dell'angolo fra essi compreso.
> $$
> a^2 = b^2 + c^2 - 2bc\cos\alpha
> $$
> $$
> b^2 = a^2 + c^2 - 2ac\cos\beta \qquad\qquad c^2 = a^2 + b^2 - 2ab\cos\gamma
> $$

![Triangolo con l'altezza CH: AH = b cos α, HB = c − b cos α, CH = b sin α](trig-coseno.svg)

**Dimostrazione.** Traccio l'altezza $CH$. Nel triangolo rettangolo $AHC$, per il primo teorema:

$$
\overline{CH} = b \sin\alpha \qquad\qquad \overline{AH} = b\cos\alpha \qquad\longrightarrow\qquad \overline{BH} = c - b\cos\alpha
$$

Nel triangolo rettangolo $BHC$ applico Pitagora:

$$
\overline{BC}^2 = \overline{CH}^2 + \overline{BH}^2
$$

$$
a^2 = b^2\sin^2\alpha + (c - b\cos\alpha)^2 = b^2\sin^2\alpha + c^2 - 2bc\cos\alpha + b^2\cos^2\alpha
$$

Raccolgo $b^2$ e uso la relazione fondamentale $\sin^2\alpha + \cos^2\alpha = 1$:

$$
a^2 = b^2(\sin^2\alpha + \cos^2\alpha) + c^2 - 2bc\cos\alpha \quad\longrightarrow\quad a^2 = b^2 + c^2 - 2bc\cos\alpha
$$

> [!note] Perché generalizza Pitagora
> Se $\alpha = 90°$ allora $\cos\alpha = 0$ e resta $a^2 = b^2 + c^2$: è proprio il teorema di Pitagora. Il termine $-2bc\cos\alpha$ è la "correzione" quando l'angolo non è retto: se $\alpha$ è acuto il coseno è positivo e $a^2 < b^2 + c^2$, se è ottuso il coseno è negativo e $a^2 > b^2 + c^2$.

> [!example] Esempio: trovare un lato
> Triangolo con $\overline{AB} = 4\,\text{m}$, $\overline{AC} = 3\,\text{m}$, $B\hat{A}C = 120°$. Trovo $\overline{BC}$:
> $$
> \overline{BC}^2 = \overline{AB}^2 + \overline{AC}^2 - 2\,\overline{AB}\cdot\overline{AC}\cos B\hat{A}C = 16\,\text{m}^2 + 9\,\text{m}^2 - 2 \cdot 4\,\text{m} \cdot 3\,\text{m}\cdot\left(-\frac{1}{2}\right) = 37\,\text{m}^2
> $$
> $$
> \overline{BC} = \sqrt{37}\ \text{m}
> $$

Il teorema del coseno si può usare anche per trovare i **coseni degli angoli** quando si conoscono i tre lati, e risalire quindi alla misura degli angoli. L'angolo è determinato in modo unico, perché tra $0$ e $\pi$ c'è un solo angolo con un dato coseno.

> [!example] Esempio: trovare un angolo
> Triangolo con $\overline{AB} = 8\,\text{m}$, $\overline{BC} = 6\,\text{m}$, $\overline{AC} = 5\,\text{m}$. Trovo $A\hat{C}B$, l'angolo opposto ad $AB$:
> $$
> \overline{AB}^2 = \overline{AC}^2 + \overline{BC}^2 - 2\,\overline{AC}\cdot\overline{BC}\cos A\hat{C}B
> $$
> $$
> \cos A\hat{C}B = \frac{\overline{AC}^2 + \overline{BC}^2 - \overline{AB}^2}{2\,\overline{AC}\cdot\overline{BC}} = \frac{25 + 36 - 64}{2 \cdot 5 \cdot 6} = -\frac{1}{20}
> $$
> Il coseno è negativo, quindi $A\hat{C}B$ è **ottuso**. Con la calcolatrice:
> $$
> A\hat{C}B = \arccos\left(-\frac{1}{20}\right) \simeq 93°
> $$

> [!tip] Quale teorema uso?
> - Conosco **due angoli e un lato**, oppure due lati e un angolo **opposto** a uno di essi → **teorema dei seni**.
> - Conosco **due lati e l'angolo compreso**, oppure **tre lati** → **teorema del coseno**.
