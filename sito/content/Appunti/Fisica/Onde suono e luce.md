---
title: Onde suono e luce
description: Moto armonico, moto ondulatorio, interferenza, il suono (velocità, eco, caratteristiche, note musicali, decibel, battimenti, effetto Doppler) e la luce (riflessione, rifrazione, angolo limite, Young, pellicole sottili, diffrazione, colori).
tags:
  - fisica
  - onde
  - luce
  - 4SCI
---
Nello studio della [[Goniometria|goniometria]] abbiamo visto come le funzioni seno e coseno ci permettono di rappresentare dei fenomeni periodici. Il fenomeno periodico per eccellenza è quello delle onde che viene descritto in fisica dal moto armonico.

## Moto armonico

![Vettore r sulla circonferenza e sua proiezione r cos phi sull'asse x](onde-proiezione.svg)

$$
x = r\cos\varphi \quad\longrightarrow\quad \text{è la legge oraria del moto armonico}
$$

Se $\varphi$ dipende dal tempo?

$$
\varphi = \omega t + \varphi_0 \quad\longrightarrow\quad x = r\cos(\omega t + \varphi_0)
$$

Qui vediamo che la legge oraria del moto armonico è semplicemente un coseno che può avere ampiezza dipendente da $r$, periodo dipendente da $\omega$ ed eventualmente può avere una traslazione.

> [!info] Collegamenti
> Guarda il punto che ruota e la sua proiezione diventare il grafico di $x(t)$ nella simulazione [[Moto armonico e onde meccaniche]].

### Terminologia

| Simbolo     | Significato                     | Unità di misura |
| ----------- | ------------------------------- | --------------- |
| $r$         | Ampiezza oscillazione           | $[\text{m}]$    |
| $\omega$    | Pulsazione / frequenza angolare | $[\text{rad/s}]$ |
| $\varphi_0$ | Fase iniziale o traslazione     | $[\text{rad}]$  |

Già visto chiaramente seno e coseno, non sono due funzioni indipendenti, ma una è generata dalla traslazione dell'altra. Questo significa che tutta la trattazione può essere rifatta in maniera identica con il seno.

$$
x = r\cos(\omega t + \varphi_0) = r\sin\left(\omega t + \varphi_0 + \frac{\pi}{2}\right) = r\sin(\omega t + \varphi_0')
$$

> [!info] Collegamenti
> Lo sfasamento di $\frac{\pi}{2}$ tra seno e coseno è quello visto in [[Goniometria#Modifico φ → sfasamento dell'onda|goniometria]].

### Periodo

Se ho $x = r\cos(\omega t + \varphi_0)$ il tempo che impiego a percorrere un'oscillazione completa è

$$
T = \frac{2\pi}{\omega} \quad\longrightarrow\quad \text{frequenza} \;\Rightarrow\; f = \frac{1}{T}
$$

### Velocità

In questo caso vogliamo studiare come varia la velocità della proiezione del punto sull'asse delle x. In pratica vogliamo vedere come varia la lunghezza del segmento $\textbf{\textcolor{RoyalBlue}{BLU}}$

![Velocità tangenziale e sua componente lungo l'asse x](onde-velocita.svg)
> [!info] 
>  Ricordiamo la formula della velocità tangenziale vista nello studio del moto circolare: 
>  
> $$
> \longrightarrow\quad v = \omega r
> $$


Sfruttando le proprietà della [[trigonometria ]] si ottiene la velocità sull'asse $x$:

$$
v = -\omega r\sin\varphi = -\omega r\sin(\omega t + \varphi_0)
$$

$x$ è descritto da cos e $v$ da sin $\;\longrightarrow\;$ sono sfasati di $\frac{\pi}{2}$!

### Accelerazione

![Accelerazione centripeta e sua componente lungo l'asse x](onde-accelerazione.svg)
>[!info]
>Ricordiamo la formula dell' [[accelerazione centripeta]] :
>$$
>\longrightarrow\quad a_c = \omega^2 r
>$$


Sfruttando le proprietà della [[trigonometria ]] si ottiene l'accelerazione sull'asse $x$:

$$
a = -\omega^2 r\cos\varphi = -\omega^2 r\cos(\omega t + \varphi_0)
$$

$$
a(t) = -\omega^2 x(t) \quad\longrightarrow\quad \omega = \sqrt{-\frac{a(t)}{x(t)}}
$$

### Energia di un moto armonico

**Cinetica**

$$
E_k = \frac{1}{2} m v^2 = \frac{1}{2} m\omega^2 A^2 \sin^2(\omega t + \varphi_0)
$$

**Potenziale**

In questo caso, ricordiamo che un sistema formato da una molla e da un oggetto ad essa collegato si muovono di moto armonico, quindi utilizziamo l'energia potenziale elastica.

$$
U = \frac{1}{2} m\omega^2 x^2 = \frac{1}{2} m\omega^2 A^2 \cos^2(\omega t + \varphi_0)
$$

**Totale**

$$
E = E_k + U = \frac{1}{2} m\omega^2 A^2
$$

Come vediamo l'energia totale di un corpo che si muove di moto armonico è direttamente proporzionale all'ampiezza di oscillazione dell'onda stessa al quadrato. Quindi, quanto più grande l'ampiezza dell'onda tanto più porta energia.

## Moto ondulatorio

> [!example] Simulazioni
> Le onde trasversali e longitudinali si vedono propagare nella seconda parte di [[Moto armonico e onde meccaniche]]; per un'onda che dipende insieme da spazio e tempo c'è [[Onda progressiva in 3D]].

Un'onda è una perturbazione che si propaga trasportando energia e quantità di moto, ma non materia.

| Onde trasversali                                   | Onde longitudinali                                     |
| -------------------------------------------------- | ------------------------------------------------------ |
| oscillazione avviene $\perp$ al verso di propagazione | oscillazione $\parallel$ al verso di propagazione  |

### Fronte d'onda

È un luogo di punti in cui la grandezza variabile descritta dall'onda rimane costante nel tempo.

### Onde armoniche

Fenomeno periodico + semplice che ha la forma di una delle funzioni viste in [[goniometria]].

![Onda armonica y = A cos(omega t + phi0) tra -A e A](onde-onda-armonica-cos.svg)

Vediamo subito che un onda armonica è caratterizzata da delle grandezze fondamentali: l'ampiezza A, ovvero la distanza tra il punto più alto dell'onda e lo zero e la lunghezza d'onda $\lambda$ che ci dice qual è la distanza che intercorre tra due picchi o due valli dell'onda

### Velocità di propagazione

Un'onda si propaga nello spazio ad una determinata velocità che è strettamente legata alle caratteristiche dell'onda, viste poco sopra in [[#Moto ondulatorio]]. In particolare, dal momento che la velocità è definita come spazio fratto tempo possiamo sfruttare due caratteristiche di un moto armonico legate allo spazio e al tempo: 
$$
\text{lunghezza d'onda}\rightarrow\lambda \: [m] \: \qquad \text{frequenza} \rightarrow T \: [s]
$$
La velocità con cui si propaga un'onda, quindi si può andare a definire in questa maniera:
$$
v = \frac{\lambda}{T}
$$

In maniera pratica rappresenta il fatto che l'onda percorre uno spazio pari alla sua lunghezza d'onda nel tempo in cui completa l'oscillazione.

<span style="color:#ef4444"> La velocità di propagazione però dipende dal materiale in cui l'onda si propaga</span>

Se fino ad ora abbiamo visto che la velocità è determinata dalle caratteristiche dell'onda, è vero anche che questa velocità si può ricavare direttamente dalle proprietà del materiale in cui questa si propaga. Siccome un'onda interagisce col materiale che attraversa è ragionevole pensare che le proprietà di questo materiale determinino, quanto veloce l'onda stessa può attraversarlo. 
In particolare, la velocità dipende dalle forze di tensione generata all'interno del materiale e dalla densità lineare dell'oggetto. 
$$
v = \sqrt{\dfrac{F_T}{d_L}}
$$
 >[!warning]
 > per quello che dobbiamo studiare, noi non è importante che ricordiate questa formula, ma semplicemente comprendiate che la velocità di un'onda dipende dalle caratteristiche ondulatoria che però derivano completamente dalle proprietà del materiale in cui l'onda si propaga.
 > 


### Funzione d'onda Armonica

Fino ad ora abbiamo parlato di [[#Moto armonico]] e abbiamo sempre descritto l'oscillazione solo tramite una variabile temporale: il tempo $t$. 
Le onde si propagano sia nello spazio e nel tempo, quindi è necessario utilizzare una funzione d'onda che sia più completa e comprenda anche un'informazione sullo spazio. 

In una corda che oscilla un punto generico di ascissa $x$  inizierà ad oscillare dall'istante $t = x/v$ in cui l'onda lo raggiungerà perciò la funzione d'onda completa ha l'aspetto di una funzione goniometrica traslata: 
$$
y(x,t)=A \cos\left[\omega\left(t-\frac{x}{v}\right)+\varphi_0\right]
$$
Se ricordiamo la definizione di $\omega$ vista nello studio del [[#Periodo]]  e gli archi associati della [[Goniometria]] possiamo scrivere: 

$$
y(x,t) = A \cos\left[\frac{2 \pi}{\lambda}\left(x-vt\right)+\varphi_0\right]  = A \cos\left[\frac{2 \pi}{\lambda}x- \frac{2 \pi}{T}t+\varphi_0\right]
$$

>[!warning]
>Queste diverse formulazioni della funzione d'onda armonica sono esattamente equivalenti e vengono utilizzate in funzione della richiesta del problema in cui può essere più utile conoscere alcuni dati piuttosto di altri.


## Interferenza Costruttiva e Distruttiva

> [!example] Simulazione
> Interferenza costruttiva e distruttiva, e i massimi e minimi tra due altoparlanti: [[Interferenza tra onde]].

### Principio di sovrapposizione

Due o più onde che si propagano nello spazio e nel tempo possono sovrapporsi in uno o più punti. La perturbazione totale provocata è data dalla <font color="#f59e0b">SOMMA</font> delle singole perturbazioni.

> [!tip] Principio di sovrapposizione
> Se due o più onde si propagano nello stesso mezzo, in ogni punto la perturbazione totale è la somma delle perturbazioni che ciascuna onda produrrebbe da sola.

>[!warning]
>Come facciamo a sommare delle funzioni generiche tipo:
>$$
>y_1(x,t) = A \cos{\omega(t-\frac{x}{v})} \quad \text{ e } \quad y_2(x,t) = A \cos{\omega(t-\frac{x}{v})}
>$$
>In generale si usa prostaferesi che però noi non vediamo!

![sovrapposizione-impulsi](sovrapposizione-impulsi.svg)

Due impulsi che si incontrano su una corda: se gli spostamenti sono uguali e nello stesso verso, nel punto di incontro lo spostamento è **doppio**; se sono uguali e opposti, lo spostamento è **nullo**. Dopo l'incontro ciascuna onda prosegue invariata, come se l'altra non ci fosse mai stata.

### Interferenza costruttiva e distruttiva

Quando due o più onde si sovrappongono si ha **interferenza**:

- è **costruttiva** se la perturbazione risultante è **maggiore** di quella delle singole onde;
- è **distruttiva** se la perturbazione risultante è **minore**.

Per due onde periodiche conta come oscillano in un punto fissato:

- sono **in fase** se in quel punto raggiungono insieme i massimi (e insieme i minimi);
- sono **in opposizione di fase** se quando una è al massimo l'altra è al minimo.

Due onde che oscillano in fase generano uno spostamento doppio nel punto in cui si incontrano. Due onde che oscillano in opposizione di fase generano uno spostamento nullo nel punto in cui si incontrano.

![Due onde in fase di ampiezze A1 e A2: la somma ha ampiezza A1 + A2](interferenza-in-fase.svg)

**In fase** $\longrightarrow$ massima interferenza costruttiva: l'onda risultante ha ampiezza $A_1 + A_2$.

![Due onde in opposizione di fase di ampiezze A1 e A2: la somma ha ampiezza |A1 − A2|](interferenza-opposizione.svg)

**In opposizione di fase** $\longrightarrow$ massima interferenza distruttiva: l'onda risultante ha ampiezza $|A_1 - A_2|$.

Se le due onde hanno la stessa ampiezza $A$, nel primo caso l'onda risultante ha ampiezza $2A$, nel secondo ampiezza $0$: le due onde si cancellano completamente.

> [!note]
> Se le due onde non sono né in fase né in opposizione di fase, l'interferenza è **in parte costruttiva o in parte distruttiva**, a seconda di quanto sono sfasate.

### Sorgenti coerenti

Per osservare un'interferenza stabile servono sorgenti che oscillano "d'accordo" tra loro.

> [!tip] Sorgenti coerenti
> Due sorgenti sono **coerenti** se oscillano con la stessa frequenza e con una **differenza di fase costante nel tempo**: raggiungono insieme i loro massimi (sorgenti in fase), oppure una li raggiunge sempre con lo stesso ritardo rispetto all'altra.

Esempi: due punte che oscillano insieme sulla superficie dell'acqua, oppure due altoparlanti collegati allo stesso amplificatore. Le onde circolari prodotte dalle due punte formano una **figura di interferenza** stabile: ci sono linee lungo le quali l'acqua è molto agitata (i massimi delle due onde arrivano sempre insieme: interferenza costruttiva) e linee lungo le quali è quasi ferma (a un massimo dell'una corrisponde un minimo dell'altra: interferenza distruttiva).

### Condizioni per l'interferenza costruttiva e distruttiva

Consideriamo due sorgenti $S_1$ e $S_2$ **in fase**, che emettono onde con la stessa lunghezza d'onda $\lambda$ e la stessa ampiezza. Che cosa succede in un punto dipende solo dalla **differenza tra le distanze** del punto dalle due sorgenti.

![Il punto P dista 4λ da S1 e 3λ da S2: le onde arrivano in fase](interferenza-cammini-costruttiva.svg)

Il punto $P$ dista $4\lambda$ da $S_1$ e $3\lambda$ da $S_2$. Le distanze differiscono di $\lambda$: lungo i due cammini "stanno" un numero intero di lunghezze d'onda, quindi le due onde arrivano in $P$ **in fase** e l'interferenza in $P$ è **costruttiva**.

![Il punto Q dista 4λ da S1 e 7λ/2 da S2: le onde arrivano in opposizione di fase](interferenza-cammini-distruttiva.svg)

Il punto $Q$ dista $4\lambda$ da $S_1$ e $\frac{7}{2}\lambda$ da $S_2$. Le distanze differiscono di $\frac{\lambda}{2}$: le due onde arrivano in $Q$ **in opposizione di fase**, il massimo dell'una insieme al minimo dell'altra, e l'interferenza in $Q$ è **distruttiva**.

In generale, per due sorgenti che oscillano in fase:

> [!success] Interferenza costruttiva
> Si ha nei punti $P$ in cui la differenza delle distanze dalle sorgenti è un **multiplo intero** della lunghezza d'onda:
> $$
> \overline{S_1P} - \overline{S_2P} = k\lambda \qquad k = 0, \pm 1, \pm 2, \dots
> $$

> [!failure] Interferenza distruttiva
> Si ha nei punti $Q$ in cui la differenza delle distanze dalle sorgenti è un **multiplo dispari di mezza** lunghezza d'onda:
> $$
> \overline{S_1Q} - \overline{S_2Q} = (2k+1)\frac{\lambda}{2} \qquad k = 0, \pm 1, \pm 2, \dots
> $$

Queste condizioni valgono anche per onde che si propagano nello spazio tridimensionale, per esempio le onde sonore.

> [!warning] Sorgenti in opposizione di fase
> Se le due sorgenti oscillano **in opposizione di fase** (per esempio due altoparlanti con i fili invertiti), partono già sfasate di mezza lunghezza d'onda e le due condizioni si **scambiano**:
> - $\Delta d = k\lambda$ $\longrightarrow$ interferenza **distruttiva**;
> - $\Delta d = (2k+1)\dfrac{\lambda}{2}$ $\longrightarrow$ interferenza **costruttiva**.

## Il suono

### Produzione e propagazione

Ogni suono nasce da un **corpo che vibra**: le membrane e i piatti di una batteria, le corde di una chitarra, le corde vocali nella laringe, la membrana di un altoparlante.

Pensiamo a una lamina che oscilla avanti e indietro nell'aria. Quando si sposta verso destra spinge l'aria davanti a sé (la **comprime**) e lascia dietro di sé aria meno densa (la **rarefà**); quando torna indietro succede il contrario. Le zone di compressione e di rarefazione si trasmettono agli strati d'aria via via più lontani: ogni volumetto d'aria oscilla avanti e indietro **lungo la stessa direzione** in cui l'onda si propaga, senza spostarsi complessivamente.

> [!tip] Il suono è un'onda meccanica longitudinale di pressione
> - **meccanica**: per propagarsi ha bisogno di un mezzo materiale (aria, acqua, solidi). Nel **vuoto il suono non si propaga**: un campanello che suona sotto una campana di vetro si sente sempre meno man mano che si aspira l'aria;
> - **longitudinale**: le particelle del mezzo oscillano parallelamente alla direzione di propagazione;
> - **di pressione**: quello che si propaga è un'alternanza di compressioni (pressione più alta) e rarefazioni (pressione più bassa) del mezzo.

![Strato d'aria con compressioni e rarefazioni; sotto, la variazione di pressione e lo spostamento dei volumetti d'aria lungo la direzione di propagazione](suono-compressioni.svg)

Un'onda sonora si può descrivere in due modi equivalenti:

- con la **variazione di pressione**: è massima nelle compressioni e minima nelle rarefazioni;
- con lo **spostamento dei volumetti d'aria**: è nullo proprio nelle compressioni e nelle rarefazioni, dove l'aria arriva da entrambi i lati (o se ne va da entrambi i lati).

Le due curve sono due funzioni armoniche **sfasate di $\frac{\pi}{2}$**: dove una ha un massimo o un minimo, l'altra passa per lo zero.

> [!info] Collegamenti
> Un'onda longitudinale in movimento, con le sue compressioni e rarefazioni, si vede nella seconda parte della simulazione [[Moto armonico e onde meccaniche]].

Quando un'onda sonora arriva all'orecchio mette in vibrazione il **timpano**, una sottile membrana; le vibrazioni passano agli **ossicini** e poi al liquido della **coclea**, dove vengono trasformate in segnali nervosi che il nervo acustico porta al cervello. Un microfono funziona in modo simile: il suono fa vibrare una membrana e il suo movimento diventa un segnale elettrico. L'altoparlante fa il percorso inverso.

### La velocità del suono

La velocità del suono dipende dal **mezzo** in cui si propaga, in particolare da quanto è **comprimibile** (elastico) e da quanto è **denso**:

- a parità di densità, il suono è più veloce nel mezzo **meno comprimibile**;
- a parità di comprimibilità, è più veloce nel mezzo **meno denso** (che ha meno inerzia).

Per questo nei solidi e nei liquidi il suono è in genere molto più veloce che nei gas. Nei gas la velocità dipende soprattutto dalla **temperatura**. In aria secca:

$$
v \approx 332\ \text{m/s} \ \text{a}\ 0\,^\circ\text{C} \qquad\qquad v \approx 340\ \text{m/s} \ \text{a}\ 20\,^\circ\text{C}
$$

![Velocità del suono a 20 °C in diversi mezzi, in m/s: aria 340, elio 965, acqua 1482, gomma vulcanizzata 60, piombo 1230, bronzo 3150, nichel 4970, ferro 5130](suono-velocita.svg)

> [!example] Tuoni e fulmini
> La luce viaggia a circa $300\,000\ \text{km/s}$: su distanze terrestri arriva praticamente subito. Il suono invece percorre circa $340\ \text{m}$ ogni secondo. Se tra il lampo e il tuono passano $3\ \text{s}$, il temporale è a circa $3 \cdot 340\ \text{m} \approx 1\ \text{km}$.

### L'eco

Come tutte le onde, anche il suono si **riflette** quando incontra il confine del mezzo in cui si propaga, per esempio una parete. La riflessione di un'onda sonora produce l'**eco**.

![Una persona a distanza d da una parete: l'onda emessa raggiunge la parete e torna indietro come onda riflessa](suono-eco.svg)

La voce va fino alla parete e torna indietro: percorre $2d$. Alla velocità $v$ impiega il tempo

$$
\Delta t = \frac{2d}{v}
$$

Per esempio, con $d = 20\ \text{m}$:

$$
\Delta t = \frac{2 \cdot 20\ \text{m}}{340\ \text{m/s}} \approx 0{,}12\ \text{s}
$$

L'orecchio distingue due suoni solo se arrivano a distanza di almeno $0{,}1\ \text{s}$ l'uno dall'altro: in questo tempo il suono percorre $34\ \text{m}$, quindi per sentire l'eco della propria voce bisogna stare ad almeno $17\ \text{m}$ dalla parete.

> [!info] Applicazioni
> Sullo stesso principio funzionano l'**ecografia** (onde sonore ad alta frequenza riflesse dagli organi interni ricostruiscono un'immagine del corpo) e il **sonar** delle navi (dal ritardo dell'eco si ricava la profondità del fondale).

### Le caratteristiche del suono

Un **rumore** è un'onda sonora **non periodica**, che varia in modo irregolare; un **suono** propriamente detto è un'onda sonora **periodica**.

![A sinistra un rumore, onda irregolare non periodica; a destra un suono, onda che si ripete uguale](suono-rumore-suono.svg)

Ogni suono ha tre caratteristiche, ciascuna legata a una grandezza dell'onda:

| Caratteristica | | Grandezza dell'onda |
| :---: | :---: | :---: |
| **Altezza**: suono acuto o grave | $\longrightarrow$ | **frequenza** $f$ |
| **Intensità**: suono forte o debole | $\longrightarrow$ | **ampiezza** (e quindi energia trasportata) |
| **Timbro**: "voce" dello strumento | $\longrightarrow$ | **forma dell'onda** |

**Altezza $\longrightarrow$ frequenza.** Più la frequenza è alta, più il suono è acuto.

![Due onde: quella grave ha frequenza bassa, quella acuta frequenza alta](suono-altezza.svg)

**Intensità $\longrightarrow$ ampiezza.** Un'onda di ampiezza maggiore produce compressioni e rarefazioni più marcate, trasporta più energia e il suono si sente più forte.

![Due onde con la stessa frequenza: quella debole ha ampiezza piccola, quella forte ampiezza grande](suono-intensita.svg)

**Timbro $\longrightarrow$ forma dell'onda.** La stessa nota (stessa frequenza) suonata da strumenti diversi ha forme d'onda diverse: è per questo che distinguiamo un violino da un pianoforte.

![Stessa nota con forme diverse: il diapason dà un'onda sinusoidale pura, uno strumento un'onda periodica più complessa](suono-timbro.svg)

**Limiti di udibilità.** L'orecchio umano percepisce suoni con frequenza compresa tra circa $20\ \text{Hz}$ e $20\,000\ \text{Hz}$. Le onde sonore con frequenza minore di $20\ \text{Hz}$ sono **infrasuoni**, quelle con frequenza maggiore di $20\,000\ \text{Hz}$ sono **ultrasuoni**: alcuni animali li sentono.

![Intervalli di frequenze udibili, in scala logaritmica: uomo da 20 a 20 000 Hz, cane da 65 a 45 000 Hz, pipistrello da 11 a 120 000 Hz](suono-udibilita.svg)

### Le note musicali

Ogni **nota** è un suono con una precisa frequenza. Quello che conta in musica non è la differenza tra le frequenze, ma il loro **rapporto**:

> [!tip] Intervallo e ottava
> - l'**intervallo** tra due note è il **rapporto** tra le loro frequenze;
> - un'**ottava** è l'intervallo di valore $2$: un *do* ha frequenza doppia del *do* precedente (e lo stesso vale per ogni altra nota).

Sulla tastiera di un pianoforte, partendo dal *la* a $440\ \text{Hz}$, nella **scala naturale** le note consecutive hanno questi rapporti:

![Un'ottava di pianoforte da do 264 Hz a do 528 Hz: tra i tasti bianchi vicini i rapporti sono 9/8, 10/9, 16/15, 9/8, 10/9, 9/8, 16/15; il do in alto ha frequenza doppia di quello in basso](suono-pianoforte.svg)

I rapporti tra note vicine **non sono tutti uguali**: quelli grandi ($\frac{9}{8}$ e $\frac{10}{9}$) sono **toni**, quelli piccoli ($\frac{16}{15}$, tra *mi* e *fa* e tra *si* e *do*, dove infatti non c'è il tasto nero) sono **semitoni**. Un'ottava contiene 5 toni e 2 semitoni, cioè 12 semitoni: sono i 12 tasti, bianchi e neri, di un'ottava.

### Percepiamo in scala logaritmica

I nostri sensi non misurano gli stimoli in modo lineare. Se l'intensità di un suono raddoppia non lo sentiamo "forte il doppio": la sensazione cresce molto meno. Vale in buona approssimazione la **legge di Weber-Fechner**:

> [!tip] Legge di Weber-Fechner
> La sensazione è proporzionale al **logaritmo** dello stimolo: quello che percepiamo non è la variazione assoluta di uno stimolo, ma la sua **variazione relativa** (di quante volte è aumentato).

Lo stesso succede con la luce (la vista), con il peso degli oggetti, perfino con i numeri grandi: la differenza tra 1 e 2 ci sembra enorme, quella tra 1001 e 1002 trascurabile.

![Sensazione in funzione dell'intensità su scala lineare: la curva sale molto all'inizio e poi si appiattisce](suono-percezione-lineare.svg)

Se mettiamo l'intensità su un asse **logaritmico**, in cui ogni tacca vale 10 volte la precedente, la stessa curva diventa una **retta**: a ogni moltiplicazione per 10 dell'intensità corrisponde lo stesso "gradino" di sensazione.

![Sensazione in funzione dell'intensità su scala logaritmica, da 10^-12 a 1 W/m²: la curva diventa una retta](suono-percezione-log.svg)

**Vantaggi.**
- Possiamo sentire suoni di intensità **enormemente diverse**: dalla soglia di udibilità ($10^{-12}\ \text{W/m}^2$) alla soglia del dolore ($10\ \text{W/m}^2$) ci sono **13 ordini di grandezza**. Con una risposta lineare dovremmo scegliere: o sentiamo un bisbiglio, o sopportiamo un concerto.
- Siamo molto sensibili ai **piccoli cambiamenti relativi**: un suono che aumenta del 25% lo notiamo sia in una stanza silenziosa sia in mezzo al traffico.

**Svantaggi.**
- A intensità alte **sottovalutiamo gli aumenti**: passare da $80$ a $90\ \text{dB}$ ci sembra "un po' più forte", ma l'energia che colpisce il timpano è diventata **10 volte** maggiore. È per questo che il volume alto è pericoloso: il danno all'udito arriva prima che il suono ci sembri insopportabile.
- Non sappiamo stimare le differenze assolute: aggiungere la stessa potenza sonora si sente moltissimo in una stanza silenziosa e quasi per niente a un concerto.

> [!warning] Perché l'intensità sonora si misura con un logaritmo
> 1. Gli **intervalli di valori** sono enormi ($10^{-12}$–$10\ \text{W/m}^2$): con il logaritmo diventano numeri comodi, da $0$ a circa $130$.
> 2. Una scala logaritmica **somiglia a quello che sentiamo**: passi uguali sulla scala corrispondono a passi (circa) uguali di sensazione.

### Livello di intensità sonora e decibel

Si definisce allora il **livello di intensità sonora** $L_s$, misurato in **decibel** ($\text{dB}$):

$$
L_s = 10 \log_{10} \frac{I}{I_0} \qquad\qquad I_0 = 10^{-12}\ \text{W/m}^2
$$

dove $I$ è l'intensità dell'onda che arriva all'orecchio e $I_0$ è la minima intensità percepibile. $L_s$ è un numero puro.

Grazie alle proprietà dei logaritmi:

- per $I = I_0$ si ha $L_s = 10\log_{10} 1 = 0\ \text{dB}$: è la **soglia di udibilità**;
- se l'intensità **raddoppia**, il livello aumenta di circa $3\ \text{dB}$:

$$
L_{s,1} = 10 \log_{10} \frac{2I}{I_0} = 10\log_{10} 2 + 10 \log_{10} \frac{I}{I_0} \approx 3{,}01\ \text{dB} + L_s
$$

- se l'intensità diventa **10 volte** più grande, il livello aumenta di $10\ \text{dB}$; 100 volte, di $20\ \text{dB}$, e così via.

![Scala dei decibel da 0 a 180 dB con le intensità corrispondenti, da 10^-12 a 10^6 W/m²: soglia di udibilità 0, bisbiglio 30, conversazione 60, traffico 75, rischio per esposizioni prolungate 85, discoteca 100, soglia del dolore 130, aereo in decollo 140](suono-decibel.svg)

Il valore di $130\ \text{dB}$ è la **soglia del dolore**. In generale bisogna evitare di esporsi a lungo a livelli superiori a $85\ \text{dB}$, che possono danneggiare l'udito in modo permanente.

> [!example] Esempio
> Il fischietto di un allenatore arriva all'orecchio di un'atleta con intensità $I = 3{,}47 \times 10^{-3}\ \text{W/m}^2$. Il livello di intensità sonora è
> $$
> L_s = 10 \log_{10} \frac{3{,}47 \times 10^{-3}\ \text{W/m}^2}{10^{-12}\ \text{W/m}^2} = 10 \log_{10}\left(3{,}47 \times 10^{9}\right) \approx 10 \cdot 9{,}54 = 95{,}4\ \text{dB}
> $$

### I battimenti

Quando si sovrappongono due suoni con frequenze $f_1$ e $f_2$ **molto vicine**, le due onde passano periodicamente dall'essere in fase (interferenza costruttiva) all'essere in opposizione di fase (interferenza distruttiva). Si sente un suono di frequenza intermedia il cui volume **cresce e cala** regolarmente: sono i **battimenti**.

![Due onde di frequenze vicine f1 e f2 e la loro somma, la cui ampiezza aumenta e diminuisce periodicamente](suono-battimenti.svg)

La frequenza con cui il volume oscilla è la differenza tra le due frequenze:

$$
f_b = |f_1 - f_2|
$$

> [!info]
> I musicisti usano i battimenti per **accordare** gli strumenti: suonano la stessa nota insieme a un riferimento e regolano la corda finché i battimenti rallentano e spariscono, cioè finché $f_1 = f_2$.

### L'effetto Doppler

Il suono della sirena di un'ambulanza è più acuto quando si avvicina e più grave quando si allontana.

> [!tip] Effetto Doppler
> La frequenza rilevata da un ricevitore dipende dal **moto della sorgente** e dal **moto del ricevitore** rispetto al mezzo in cui l'onda si propaga.

Vale per tutte le onde: sull'effetto Doppler si basano, per esempio, i sensori che aprono le porte automatiche e l'**ecodoppler**, che misura la velocità del sangue nei vasi. Per il suono descriviamo tutto nel sistema di riferimento **dell'aria**: $v$ è la velocità del suono, $f$ la frequenza emessa dalla sorgente, $f'$ quella rilevata.

#### Sorgente ferma e ricevitore in movimento

I fronti di compressione sono distanti $\lambda$ l'uno dall'altro. Se il ricevitore va **verso** la sorgente con velocità $v_r$, li incontra con velocità relativa $v + v_r$, quindi ne incontra uno ogni

$$
\Delta t = \frac{\lambda}{v + v_r} \quad\longrightarrow\quad f' = \frac{1}{\Delta t} = \frac{v + v_r}{\lambda} = \frac{v + v_r}{v}\,f
$$

Se si allontana cambia solo il segno. In generale:

$$
f' = \frac{v \pm v_r}{v}\,f \qquad \begin{cases} + & \text{ricevitore che si avvicina} \;\Rightarrow\; f' > f \\ - & \text{ricevitore che si allontana} \;\Rightarrow\; f' < f \end{cases}
$$

#### Sorgente in movimento e ricevitore fermo

Se è la sorgente a muoversi con velocità $v_s$, i fronti sono sfere che si allargano con velocità $v$ ma hanno i centri che si spostano insieme alla sorgente: **davanti** alla sorgente si addensano, **dietro** si diradano.

![Sorgente che si muove verso destra: i fronti d'onda circolari sono ravvicinati davanti (suono più acuto) e distanziati dietro (suono più grave)](suono-doppler.svg)

In un periodo $T = \frac{1}{f}$ un fronte percorre $\frac{v}{f}$, ma intanto la sorgente avanza di $\frac{v_s}{f}$ prima di emettere il fronte successivo. Davanti alla sorgente la lunghezza d'onda diventa

$$
\lambda' = \frac{v}{f} - \frac{v_s}{f} = \frac{v - v_s}{f} \quad\longrightarrow\quad f' = \frac{v}{\lambda'} = \frac{v}{v - v_s}\,f
$$

In generale:

$$
f' = \frac{v}{v \mp v_s}\,f \qquad \begin{cases} - & \text{sorgente che si avvicina} \;\Rightarrow\; f' > f \\ + & \text{sorgente che si allontana} \;\Rightarrow\; f' < f \end{cases}
$$

> [!warning]
> Le due formule sono **diverse**: l'effetto non dipende solo dalla velocità relativa tra sorgente e ricevitore, ma da **chi** si muove rispetto all'aria.

#### Sorgente e ricevitore entrambi in movimento

Mettendo insieme i due casi:

$$
f' = \frac{v \pm v_r}{v \mp v_s}\,f
$$

con i segni superiori quando ricevitore e sorgente si muovono **uno verso l'altro**. Qui i segni da soli non bastano a dire se $f'$ è maggiore o minore di $f$: dipende da quale dei due effetti prevale.

> [!example] Esempio: suono riflesso da un furgone
> Un altoparlante fermo emette un suono di $f = 740\ \text{Hz}$; un furgone si allontana a $v_F = 83\ \text{km/h} \approx 23\ \text{m/s}$ e riflette il suono verso un microfono vicino all'altoparlante.
> 1. Il furgone è un **ricevitore che si allontana**: $f' = \dfrac{v - v_F}{v}\,f$.
> 2. Il retro del furgone rimanda indietro il suono: ora è una **sorgente che si allontana**: $f_M = \dfrac{v}{v + v_F}\,f'$.
>
> $$
> f_M = \frac{v - v_F}{v + v_F}\,f = \frac{(340 - 23)\ \text{m/s}}{(340 + 23)\ \text{m/s}} \cdot 740\ \text{Hz} \approx 646\ \text{Hz}
> $$
> Il suono riflesso è più grave di quello emesso.

#### Una sorgente più veloce dell'onda

Più la sorgente è veloce, più i fronti davanti a lei sono ravvicinati. Se $v_s = v$ la formula perde significato (il denominatore si annulla): i fronti si accumulano uno sull'altro e formano una barriera di aria compressa, l'**onda d'urto**, che viaggia insieme alla sorgente. Se $v_s > v$ l'onda d'urto prende la forma di un **cono** con la sorgente nel vertice.

![Sorgente più veloce del suono: i fronti circolari emessi restano indietro e il loro inviluppo è un cono, l'onda d'urto](suono-onda-urto.svg)

Quando un aereo supera la velocità del suono, l'onda d'urto arriva fino a terra e si sente come un forte boato, il **bang supersonico**. La scia a forma di V di una nave che va più veloce delle onde sull'acqua è lo stesso fenomeno.

## La luce

Di che colore è una bolla di sapone illuminata dal Sole? La sua superficie mostra tanti colori che cambiano di continuo. I colori non sono una proprietà degli oggetti, ma nascono dall'interazione tra la luce e la materia: la luce solare è una miscela di onde elettromagnetiche armoniche con lunghezze d'onda comprese tra circa $380\ \text{nm}$ e $750\ \text{nm}$, che il sistema occhio-cervello percepisce come colori diversi. Un oggetto ci appare colorato perché **assorbe** alcune lunghezze d'onda e **diffonde** le altre. Nelle bolle di sapone i colori nascono invece da un fenomeno tipico delle onde, l'**interferenza** tra la luce riflessa dalle due superfici della pellicola: lo vediamo in [[#Interferenza per doppia riflessione]]. Ai colori è dedicata l'ultima parte, [[#I colori]].

> [!info] Collegamenti
> Che la luce sia un'onda elettromagnetica lo mostrano le equazioni di Maxwell, in [[Elettromagnetismo e Maxwell]]. Che a volte si comporti anche come un insieme di particelle (i fotoni) lo vediamo in [[Crisi della fisica classica]]. Simulazioni: [[Interferenza tra onde]] e [[Polarizzazione della luce]].

### Riflessione e rifrazione

#### Il modello dei raggi

Nei mezzi omogenei la luce si propaga in **linea retta**. Il suo cammino dalla sorgente ai punti illuminati si rappresenta con dei **raggi**: semirette che indicano la direzione di propagazione. Un raggio è sempre **perpendicolare ai fronti d'onda**.

#### La riflessione

Quando la luce incontra la superficie che separa due mezzi (uno specchio, la superficie dell'acqua, il vetro di una finestra), una parte "rimbalza" e torna nel mezzo di provenienza: è la **riflessione**.

Gli angoli si misurano sempre rispetto alla **perpendicolare** alla superficie nel punto di incidenza, non rispetto alla superficie stessa.

![Raggio incidente, raggio riflesso e perpendicolare alla superficie; l'angolo di incidenza è uguale a quello di riflessione](luce-riflessione.svg)

> [!tip] Leggi della riflessione
> 1. Il raggio incidente, il raggio riflesso e la perpendicolare alla superficie nel punto di incidenza stanno **sullo stesso piano**.
> 2. L'angolo di incidenza è uguale all'angolo di riflessione: $\hat{\imath} = \hat{r}$.

Se la superficie è **scabra** (non levigata), ogni piccola porzione è inclinata in modo diverso: ogni raggio rispetta le leggi della riflessione, ma i raggi riflessi si sparpagliano in tutte le direzioni. È la **diffusione**, ed è il motivo per cui vediamo gli oggetti illuminati da qualunque direzione li guardiamo.

#### La velocità della luce e l'indice di rifrazione

Nel vuoto la luce viaggia alla velocità

$$
c = 299\,792\,458\ \text{m/s} \approx 3{,}00 \times 10^8\ \text{m/s}
$$

In ogni altro mezzo trasparente la sua velocità $v$ è **minore** di $c$. Il rapporto tra le due velocità definisce l'**indice di rifrazione** del mezzo:

$$
n = \frac{c}{v} \qquad\longrightarrow\qquad v = \frac{c}{n}
$$

Il vuoto ha $n = 1$ e tutti i mezzi materiali hanno $n > 1$. L'aria ha $n \approx 1{,}0003$, così vicino a 1 che nei calcoli si usa $n_{\text{aria}} = 1$. Nell'acqua, per esempio, $v = \dfrac{3{,}00 \times 10^8\ \text{m/s}}{1{,}33} = 2{,}26 \times 10^8\ \text{m/s}$.

| Mezzo | $n$ |
| --- | --- |
| Ghiaccio | 1,31 |
| Acqua | 1,33 |
| Alcol etilico | 1,36 |
| Glicerina | 1,47 |
| Plexiglas | 1,49 |
| Vetro | 1,50 – 1,90 |
| Sale (NaCl) | 1,54 |
| Diamante | 2,42 |

> [!note]
> Il materiale più denso non ha sempre l'indice di rifrazione maggiore: il ghiaccio è più denso dell'alcol etilico, ma ha un indice di rifrazione minore.

**Cosa cambia e cosa no passando da un mezzo all'altro.** La **frequenza** $f$ dell'onda è decisa dalla sorgente e **non cambia**. Cambia invece la velocità, e quindi anche la lunghezza d'onda: da $v = \lambda f$ si ottiene

$$
\lambda = \frac{v}{f} = \frac{c}{n f} = \frac{\lambda_0}{n}
$$

dove $\lambda_0 = \dfrac{c}{f}$ è la lunghezza d'onda nel vuoto (o in aria). In un mezzo con indice $n$ la lunghezza d'onda è $n$ volte **più corta**. Questo risultato ci servirà di continuo.

#### La rifrazione e la legge di Snell

Quando un raggio passa da un mezzo trasparente a un altro, una parte viene riflessa e una parte **entra nel secondo mezzo cambiando direzione**: è la **rifrazione**. Il raggio rifratto compare sempre insieme a un raggio riflesso.

![Un raggio passa da un mezzo con indice n1 a uno con indice n2 maggiore: una parte si riflette, una parte si rifrange avvicinandosi alla perpendicolare](luce-rifrazione.svg)

> [!tip] Leggi della rifrazione
> 1. Il raggio incidente, il raggio rifratto e la perpendicolare alla superficie nel punto di incidenza stanno **sullo stesso piano**.
> 2. **Legge di Snell**: il rapporto tra il seno dell'angolo di incidenza e il seno dell'angolo di rifrazione è uguale al rapporto tra gli indici di rifrazione del secondo e del primo mezzo, cioè tra le velocità nel primo e nel secondo:
> $$
> \frac{\sin \hat{\imath}}{\sin \hat{r}} = \frac{n_2}{n_1} = \frac{v_1}{v_2}
> $$

Spesso si scrive nella forma, più facile da ricordare,

$$
n_1 \sin \hat{\imath} = n_2 \sin \hat{r}
$$

Da qui si capisce subito come si piega il raggio:

- se la luce passa in un mezzo con indice **maggiore** ($n_2 > n_1$, per esempio dall'aria all'acqua), $\sin \hat{r} < \sin \hat{\imath}$: il raggio rifratto **si avvicina alla perpendicolare** ($\hat{r} < \hat{\imath}$);
- se la luce passa in un mezzo con indice **minore** ($n_2 < n_1$, per esempio dall'acqua all'aria), il raggio rifratto **si allontana dalla perpendicolare** ($\hat{r} > \hat{\imath}$);
- se il raggio arriva perpendicolare alla superficie ($\hat{\imath} = 0$), prosegue senza deviare.

**Perché vale la legge di Snell? (dimostrazione con il principio di Huygens).** Consideriamo un'onda piana che arriva obliqua sulla superficie di separazione: nel primo mezzo viaggia con velocità $v_1$, nel secondo con $v_2 < v_1$.

![Costruzione di Huygens: il fronte d'onda AB arriva sulla superficie; nel tempo in cui B raggiunge D, l'onda secondaria nata in A percorre AE nel secondo mezzo; il nuovo fronte è ED](luce-snell-huygens.svg)

1. All'istante iniziale il fronte d'onda $AB$ tocca la superficie nel punto $A$. Il fronte è perpendicolare ai raggi.
2. Nel tempo $\Delta t$ il punto $B$ del fronte, che si trova ancora nel primo mezzo, percorre il tratto $\overline{BD} = v_1\,\Delta t$ e arriva sulla superficie in $D$.
3. Nello stesso tempo, per il principio di Huygens, il punto $A$ è diventato sorgente di un'onda secondaria che si propaga nel **secondo** mezzo: dopo $\Delta t$ ha raggio $\overline{AE} = v_2\,\Delta t$.
4. Il nuovo fronte d'onda è la retta $ED$, tangente all'onda secondaria: quindi $ED \perp AE$.
5. L'angolo tra il fronte $AB$ e la superficie è uguale all'angolo di incidenza $\hat{\imath}$, perché il fronte è perpendicolare al raggio e la superficie è perpendicolare alla normale: due rette formano lo stesso angolo delle loro perpendicolari. Per lo stesso motivo l'angolo tra il fronte $ED$ e la superficie è uguale a $\hat{r}$.
6. I triangoli $ABD$ (retto in $B$) e $AED$ (retto in $E$) hanno la stessa ipotenusa $\overline{AD}$:

$$
\sin \hat{\imath} = \frac{\overline{BD}}{\overline{AD}} = \frac{v_1\,\Delta t}{\overline{AD}} \qquad\qquad \sin \hat{r} = \frac{\overline{AE}}{\overline{AD}} = \frac{v_2\,\Delta t}{\overline{AD}}
$$

7. Dividendo membro a membro, $\overline{AD}$ e $\Delta t$ si semplificano:

$$
\frac{\sin \hat{\imath}}{\sin \hat{r}} = \frac{v_1}{v_2} = \frac{c/n_1}{c/n_2} = \frac{n_2}{n_1}
$$

Il raggio si piega perché la parte del fronte che entra per prima nel mezzo più lento "frena", mentre il resto del fronte continua più veloce.

> [!example] Esempio
> Un raggio di luce passa dall'aria ($n_1 = 1{,}00$) all'acqua ($n_2 = 1{,}33$) con un angolo di incidenza di $40{,}0^\circ$. Qual è l'angolo di rifrazione?
> $$
> \sin \hat{r} = \frac{n_1}{n_2} \sin \hat{\imath} = \frac{1{,}00}{1{,}33} \sin 40{,}0^\circ = 0{,}483 \qquad\longrightarrow\qquad \hat{r} = \arcsin(0{,}483) = 28{,}9^\circ
> $$
> Il raggio si avvicina alla perpendicolare, come previsto.

#### L'angolo limite e la riflessione totale

Consideriamo ora la luce che passa da un mezzo con indice **maggiore** a uno con indice **minore** ($n_1 > n_2$), per esempio da una sorgente sott'acqua verso l'aria. Dalla legge di Snell

$$
\sin \hat{r} = \frac{n_1}{n_2} \sin \hat{\imath} \qquad \text{con} \quad \frac{n_1}{n_2} > 1
$$

quindi $\hat{r}$ è sempre **maggiore** di $\hat{\imath}$: il raggio rifratto si allontana dalla perpendicolare.

![Raggi che partono da una sorgente sott'acqua con angoli crescenti: per i = 0 passano diritti, per i minore dell'angolo limite si rifrangono, per i uguale all'angolo limite escono radenti alla superficie, oltre si riflettono totalmente](luce-angolo-limite.svg)

Facciamo crescere l'angolo di incidenza:

1. per $\hat{\imath} = 0$ la luce in parte si riflette e in parte passa nell'aria senza deviare;
2. per $0 < \hat{\imath} < \hat{\imath}_L$ la luce in parte si riflette e in parte si rifrange, con $\hat{r} > \hat{\imath}$; più cresce $\hat{\imath}$, più il raggio rifratto si piega verso la superficie;
3. esiste un angolo di incidenza, l'**angolo limite** $\hat{\imath}_L$, per cui il raggio rifratto diventa **radente** alla superficie: $\hat{r} = 90^\circ$;
4. per $\hat{\imath} > \hat{\imath}_L$ non c'è più nessun raggio rifratto: la luce si riflette tutta, come su uno specchio. È la **riflessione totale**.

**Come si calcola l'angolo limite.** Basta imporre $\hat{r} = 90^\circ$ nella legge di Snell e ricordare che $\sin 90^\circ = 1$:

$$
n_1 \sin \hat{\imath}_L = n_2 \sin 90^\circ = n_2 \qquad\longrightarrow\qquad \sin \hat{\imath}_L = \frac{n_2}{n_1}
$$

**Perché oltre l'angolo limite non c'è rifrazione.** Se $\hat{\imath} > \hat{\imath}_L$, la legge di Snell richiederebbe

$$
\sin \hat{r} = \frac{n_1}{n_2} \sin \hat{\imath} > \frac{n_1}{n_2} \sin \hat{\imath}_L = 1
$$

ma il seno di un angolo non può superare 1: **non esiste** nessun angolo di rifrazione e la luce non può uscire.

> [!warning] Attenzione
> L'angolo limite esiste **solo** quando la luce passa verso un mezzo con indice di rifrazione **minore** ($n_2 < n_1$). Nel caso opposto $\dfrac{n_2}{n_1} > 1$ e l'equazione $\sin \hat{\imath}_L = \dfrac{n_2}{n_1}$ non ha soluzione: dall'aria la luce entra sempre nell'acqua.

> [!example] Esempio
> - **Acqua → aria**: $\sin \hat{\imath}_L = \dfrac{1{,}00}{1{,}33} = 0{,}752 \;\longrightarrow\; \hat{\imath}_L = 48{,}8^\circ$. Un sub che guarda verso la superficie con un angolo maggiore di $48{,}8^\circ$ dalla verticale la vede come uno specchio.
> - **Diamante → aria**: $\sin \hat{\imath}_L = \dfrac{1{,}00}{2{,}42} = 0{,}413 \;\longrightarrow\; \hat{\imath}_L = 24{,}4^\circ$. L'angolo limite è piccolissimo: la luce entrata in un diamante tagliato bene si riflette totalmente molte volte prima di uscire, ed è per questo che "brilla".

Sulla riflessione totale funzionano le **fibre ottiche**: la luce viaggia dentro un filo di vetro sottilissimo colpendo le pareti con angoli maggiori dell'angolo limite, e quindi resta intrappolata anche se la fibra si piega.

### Corpuscoli e onde

Nel Seicento Isaac Newton e Christiaan Huygens proposero due modelli opposti:

- secondo il **modello corpuscolare** di Newton la luce è un flusso di particelle microscopiche (corpuscoli) emesse dalle sorgenti;
- secondo il **modello ondulatorio** di Huygens la luce è un'onda.

All'inizio il modello ondulatorio sembrava poco convincente, perché non si capiva quale mezzo trasportasse le onde luminose. Il modello corpuscolare invece spiegava bene:

- le **ombre**: c'è luce dove arrivano i corpuscoli e ombra dietro gli ostacoli che li bloccano;
- la **riflessione**: un corpuscolo che rimbalza su una superficie con un urto elastico segue proprio le leggi della riflessione.

**La rifrazione secondo il modello corpuscolare.** Per spiegare la rifrazione, Newton immaginò che ogni corpuscolo, attraversando la superficie, subisse per un brevissimo tempo una forza perpendicolare alla superficie e rivolta verso il mezzo più denso. Questa forza aumenta solo la componente della velocità perpendicolare alla superficie: il corpuscolo si piega verso la perpendicolare, ma la sua velocità **aumenta**. Il modello corpuscolare prevede quindi che

> [!warning]
> se la luce fosse fatta di corpuscoli, la sua velocità sarebbe **maggiore** nell'acqua o nel vetro che nell'aria.

Il modello ondulatorio prevede il contrario: abbiamo visto con la costruzione di Huygens che il raggio si piega verso la perpendicolare proprio perché nel secondo mezzo l'onda è **più lenta**. Verso il 1850 Léon Foucault misurò la velocità della luce nell'acqua e trovò che è **minore** che nell'aria: il modello corpuscolare era sbagliato.

Negli stessi anni il modello ondulatorio si era già affermato per un altro motivo: la luce produce **interferenza** e **diffrazione**, fenomeni tipici delle onde (l'esperimento di Young è del 1801). Alla fine dell'Ottocento la teoria di Maxwell mostrò che

> [!tip]
> la luce è un'**onda elettromagnetica**: un'onda che si propaga anche nel vuoto e in cui variano nel tempo e nello spazio il campo elettrico e il campo magnetico.

**Il principio di Huygens.** Il modello ondulatorio si basa su questo principio, che vale per tutti i tipi di onde:

> [!tip] Principio di Huygens
> - Ogni punto di un fronte d'onda è sorgente di un'**onda sferica secondaria**, che ha la stessa frequenza dell'onda originaria e, come fase iniziale, la fase del fronte d'onda in quel punto.
> - I fronti d'onda secondari si sovrappongono e formano un nuovo fronte d'onda, a essi tangente.

Così com'è, il principio prevederebbe anche onde che tornano indietro, verso la sorgente. Augustin Fresnel risolse il problema ipotizzando che l'ampiezza delle onde secondarie dipenda dalla direzione: massima in avanti e nulla all'indietro.

**Onde e fotoni.** La discussione si riaprì nel 1905, quando Albert Einstein spiegò l'**effetto fotoelettrico** (l'emissione di elettroni da parte di metalli illuminati) ammettendo che la luce si comporti come un insieme di particelle, i **fotoni**. Oggi si ritiene che entrambi i modelli descrivano un aspetto della realtà: in alcuni fenomeni la luce mostra le proprietà di un'onda, in altri quelle di un flusso di particelle.

### Lo sfasamento tra due onde

Prima di studiare l'interferenza della luce dobbiamo imparare a calcolare **di quanto sono sfasate** due onde. È il passaggio che useremo in tutti i fenomeni che seguono: l'esperimento di Young, le pellicole sottili, la diffrazione.

**L'idea.** Lungo la direzione di propagazione, la fase di un'onda armonica cambia da un punto all'altro: quando l'onda percorre **una lunghezza d'onda** $\lambda$, la sua fase cambia di **un angolo giro**, $2\pi$. La variazione di fase è direttamente proporzionale al cammino percorso, quindi basta una proporzione:

$$
\Delta\phi : \Delta x = 2\pi : \lambda \qquad\longrightarrow\qquad \Delta\phi = \frac{2\pi}{\lambda}\,\Delta x
$$

> [!tip] Come si calcola uno sfasamento
> 1. **Trovo la differenza di cammino** $\Delta x$ tra le due onde: quanto spazio in più percorre una rispetto all'altra. Quasi sempre serve un po' di geometria (un triangolo rettangolo).
> 2. **Controllo in che mezzo** avviene quel cammino: se non è aria o vuoto uso $\lambda = \dfrac{\lambda_0}{n}$.
> 3. **Applico la proporzione**: $\Delta\phi = 2\pi\,\dfrac{\Delta x}{\lambda}$. Il rapporto $\dfrac{\Delta x}{\lambda}$ dice "quante lunghezze d'onda" di differenza ci sono, e ognuna vale $2\pi$.
> 4. **Interpreto il risultato**:
>    - $\Delta\phi = 2k\pi$ (cioè $\Delta x = k\lambda$) → onde **in fase**: interferenza costruttiva;
>    - $\Delta\phi = (2k + 1)\pi$ (cioè $\Delta x = (2k+1)\frac{\lambda}{2}$) → onde **in opposizione di fase**: interferenza distruttiva;
>    - qualunque altro valore → interferenza parziale.

> [!example] Esercizio modello: sfasamento tra due onde
> I fronti di un'onda luminosa piana sono inclinati di $\alpha = 24{,}2^\circ$ rispetto a uno schermo, che li interseca. Sullo schermo ci sono due aperture $A$ e $B$ distanti $d = 376\ \text{nm}$. La lunghezza d'onda della luce è $\lambda = 484\ \text{nm}$.
>
> **Determina lo sfasamento $\Delta\phi$ tra le due onde sferiche secondarie** generate dall'onda piana in corrispondenza delle due aperture.
>
> **Dati**: $\alpha = 24{,}2^\circ$, $\quad d = 376\ \text{nm}$, $\quad \lambda = 484\ \text{nm}$. **Incognita**: $\Delta\phi$.

![Lo schermo con le aperture A e B a distanza d; il fronte d'onda che passa per A è inclinato di α rispetto allo schermo; dal punto B si traccia la perpendicolare CB al fronte: il triangolo ABC è rettangolo in C](luce-sfasamento.svg)

**1. Cosa succede, a parole.** Il fronte d'onda arriva sullo schermo inclinato, quindi **non tocca le due aperture nello stesso istante**. Nella figura il fronte tocca prima $A$ (fronte d'onda per $A$); per arrivare in $B$ deve ancora avanzare. Per il principio di Huygens, ogni apertura diventa sorgente di un'onda secondaria che parte con la fase che il fronte ha **in quel punto**. L'onda in $B$ nasce "in ritardo" rispetto a quella in $A$: lo sfasamento è proprio questo ritardo.

**2. Il triangolo giusto.** Tracciamo il fronte d'onda che passa per $A$, e dal punto $B$ la perpendicolare $CB$ a questo fronte.

- Il segmento $CB$ è perpendicolare al fronte, quindi è **parallelo alla direzione di propagazione**: $\overline{CB}$ è proprio lo spazio che il fronte deve ancora percorrere, dopo aver toccato $A$, per arrivare in $B$. È la **differenza di cammino** $\Delta x$.
- Il triangolo $ABC$ è **rettangolo in $C$**, e la sua ipotenusa è $\overline{AB} = d$, la distanza tra le aperture.
- L'angolo in $A$ è l'angolo tra $AC$ (che sta sul fronte d'onda) e $AB$ (che sta sullo schermo): è proprio l'angolo $\alpha$ tra i fronti e lo schermo.

**3. La differenza di cammino.** In un triangolo rettangolo, il cateto opposto a un angolo è uguale all'ipotenusa per il seno di quell'angolo:

$$
\Delta x = \overline{CB} = \overline{AB}\,\sin \alpha = d \sin \alpha = (376\ \text{nm}) \sin 24{,}2^\circ = (376\ \text{nm})(0{,}410) = 154\ \text{nm}
$$

**4. Dalla differenza di cammino allo sfasamento.** La luce si propaga in aria, quindi uso direttamente $\lambda$. La proporzione "$\lambda$ sta a $2\pi$ come $\overline{CB}$ sta a $\Delta\phi$" dà

$$
\Delta\phi : \overline{CB} = 2\pi : \lambda \qquad\longrightarrow\qquad \Delta\phi = 2\pi\,\frac{\overline{CB}}{\lambda} = 2\pi \cdot \frac{154\ \text{nm}}{484\ \text{nm}} = 2\pi \cdot 0{,}318 = 2{,}00\ \text{rad}
$$

**5. Interpretazione.** La differenza di cammino è circa un terzo di lunghezza d'onda ($0{,}318\,\lambda$), quindi lo sfasamento è circa un terzo di angolo giro: $2{,}00\ \text{rad} \approx 115^\circ$. Non è un multiplo di $2\pi$ né un multiplo dispari di $\pi$: le due onde secondarie **non sono né in fase né in opposizione di fase**.

> [!note] La formula da ricordare
> Mettendo insieme i passaggi 3 e 4 si ottiene, in generale,
> $$
> \Delta\phi = \frac{2\pi\, d \sin\alpha}{\lambda}
> $$
> La stessa geometria, con la differenza di cammino $d \sin\alpha$ tra due punti a distanza $d$, la ritroveremo nell'esperimento di Young, nella diffrazione e nel reticolo.

### L'energia della luce

La luce trasporta energia e può compiere lavoro sulla materia: il taglio laser, per esempio, sfrutta l'energia di un fascio di luce per tagliare, forare e incidere i metalli.

#### L'irradianza

La grandezza che misura l'energia con cui un'onda luminosa investe una superficie è l'**irradianza**.

> [!tip] Irradianza
> L'irradianza $E_R$ su una superficie di area $S$ perpendicolare alla direzione di propagazione è l'energia $E$ che la luce trasporta sulla superficie nel tempo $\Delta t$, divisa per $S$ e per $\Delta t$:
> $$
> E_R = \frac{E}{S\,\Delta t} \qquad [\text{W/m}^2]
> $$

L'irradianza ha per la luce lo stesso significato dell'[[#Livello di intensità sonora e decibel|intensità]] $I$ per il suono, e la stessa unità di misura. Allo stesso modo, se una sorgente puntiforme emette la potenza luminosa $P_s$ in tutte le direzioni, l'energia si distribuisce su sfere sempre più grandi e a distanza $r$ si ha

$$
E_R = \frac{P_s}{4\pi r^2}
$$

> [!example] Esempio
> Un fascio luminoso perpendicolare a un foglio quadrato di lato $l = 17{,}3\ \text{cm}$ gli trasporta $0{,}209\ \text{J}$ di energia in $34{,}1\ \text{s}$. L'irradianza sul foglio è
> $$
> E_R = \frac{E}{l^2\,\Delta t} = \frac{0{,}209\ \text{J}}{(0{,}173\ \text{m})^2 (34{,}1\ \text{s})} = 0{,}205\ \frac{\text{W}}{\text{m}^2}
> $$

#### L'angolo solido e l'intensità radiante

Consideriamo un fascio di semirette che escono da uno stesso punto $V$. La parte di spazio interna al fascio è l'analogo tridimensionale di un angolo piano e si chiama **angolo solido**.

![Una sfera di centro V e raggio r: l'angolo solido Ω individua sulla sfera la superficie S](luce-angolo-solido.svg)

Su una sfera di centro $V$ e raggio $r$, un angolo solido individua un'area $S$. La sua ampiezza è

$$
\Omega = \frac{S}{r^2}
$$

come per l'angolo piano in radianti, dove si fa arco diviso raggio. $\Omega$ è un numero puro, ma la sua unità si chiama **steradiante** ($\text{sr}$). L'angolo solido **completo**, che comprende tutto lo spazio (l'analogo dell'angolo giro), si ottiene con tutta la superficie della sfera:

$$
\Omega_c = \frac{4\pi r^2}{r^2} = 4\pi \approx 12{,}6\ \text{sr}
$$

Per dire quanta energia una sorgente manda in una certa direzione si usa l'**intensità radiante**: l'energia $E$ emessa in un angolo solido $\Omega$ nel tempo $\Delta t$, divisa per $\Omega$ e per $\Delta t$:

$$
I_R = \frac{E}{\Omega\,\Delta t} \qquad [\text{W/sr}]
$$

> [!example] Esercizio modello: l'irradianza e i pannelli fotovoltaici
> Il fabbisogno energetico medio annuo di un italiano è $5{,}5\ \text{MWh}$. Un pannello fotovoltaico converte in energia elettrica il $18{,}0\%$ dell'energia solare che riceve ($\eta = 0{,}180$). L'irradianza media è $700\ \text{W/m}^2$ e l'esposizione media è di 10 ore al giorno.
>
> **Quale area deve avere un pannello, sempre perpendicolare alla radiazione solare, per soddisfare il fabbisogno annuo di un italiano?**
>
> **1. Irradianza effettiva.** Il pannello trasforma solo il $18\%$ dell'energia che riceve:
> $$
> E_{R,\text{eff}} = \eta\,E_R = 0{,}180 \cdot 700\ \frac{\text{W}}{\text{m}^2} = 126\ \frac{\text{W}}{\text{m}^2}
> $$
> **2. Tempo di esposizione in un anno**, in secondi:
> $$
> \Delta t = 365 \cdot 10\ \text{h} \cdot 3600\ \frac{\text{s}}{\text{h}} = 1{,}3 \times 10^7\ \text{s}
> $$
> **3. Fabbisogno in joule**:
> $$
> E = 5{,}5\ \text{MWh} = 5{,}5 \times 10^6\ \text{W} \cdot 3600\ \text{s} = 2{,}0 \times 10^{10}\ \text{J}
> $$
> **4. Area**, invertendo la formula dell'irradianza:
> $$
> S = \frac{E}{E_{R,\text{eff}}\,\Delta t} = \frac{2{,}0 \times 10^{10}\ \text{J}}{(126\ \text{W/m}^2)(1{,}3 \times 10^7\ \text{s})} = 12\ \text{m}^2
> $$

### L'esperimento di Young

Nel 1801 il fisico e medico britannico **Thomas Young** illuminò con una sorgente di luce monocromatica uno schermo con due sottili fenditure parallele. Su un secondo schermo, dietro il primo, comparve una **figura di interferenza**: una serie di frange luminose (interferenza costruttiva) alternate a frange scure (interferenza distruttiva). Da quel momento fu chiaro che la luce ha un comportamento ondulatorio.

> [!info] Collegamenti
> Le condizioni di interferenza sono le stesse viste per le onde meccaniche in [[#Condizioni per l'interferenza costruttiva e distruttiva]]. Le vedi in movimento nella simulazione [[Interferenza tra onde]].

**Perché servono due fenditure.** Due onde producono un'interferenza stabile solo se provengono da **sorgenti coerenti** (vedi [[#Sorgenti coerenti]]). Le sorgenti di luce ordinarie, come lampade e fiamme, non sono coerenti tra loro. Il trucco di Young è far passare la luce di **una sola** sorgente attraverso due fenditure: per il principio di Huygens ciascuna fenditura diventa sorgente di un'onda secondaria, e dato che sono colpite dallo stesso fronte d'onda, le due onde secondarie partono **in fase**. Uno schermo con due fenditure usato in questo modo si chiama **interferometro di Young**.

#### Dove si formano le frange: la dimostrazione

Chiamiamo $S_1$ ed $S_2$ le due fenditure, $d$ la loro distanza, $O$ il punto medio tra le due, $l$ la distanza dello schermo e $C$ il punto dello schermo davanti a $O$.

![Le fenditure S1 e S2 a distanza d, lo schermo a distanza l; il punto Bk sullo schermo, a distanza yk dal centro C, è visto da O con l'angolo αk; sul raggio S1Bk il segmento S1Mk misura kλ](luce-young.svg)

**1. La frangia centrale.** Il punto $C$ è alla stessa distanza da $S_1$ e da $S_2$. Le due onde partono in fase e percorrono la stessa distanza, quindi arrivano in $C$ **in fase**: in $C$ c'è la **frangia luminosa centrale**. La figura è simmetrica rispetto a questa frangia.

**2. La condizione per le frange luminose.** Un punto $B_k$ dello schermo è luminoso se le due onde vi arrivano in fase, cioè se le distanze da $S_1$ e da $S_2$ differiscono di un numero intero di lunghezze d'onda:

$$
\overline{S_1 B_k} - \overline{S_2 B_k} = k\lambda \qquad k = 0, 1, 2, \dots
$$

Vogliamo trovare dove si trova $B_k$, cioè l'angolo $\alpha_k$ tra $OC$ e $OB_k$.

**3. Il punto $M_k$.** Sul raggio $S_1 B_k$, il più lungo dei due, prendiamo il punto $M_k$ tale che

$$
\overline{S_1 M_k} = \overline{S_1 B_k} - \overline{S_2 B_k} = k\lambda
$$

In questo modo il tratto rimanente $\overline{M_k B_k}$ è lungo esattamente quanto $\overline{S_2 B_k}$: tutta la differenza di cammino è concentrata nel segmento $S_1 M_k$.

**4. L'approssimazione decisiva: lo schermo è lontanissimo.** La figura non è in scala. Negli esperimenti veri la distanza dello schermo è migliaia di volte più grande della distanza tra le fenditure: per esempio $d = 0{,}3\ \text{mm}$ e $l = 1\ \text{m}$, cioè $l \approx 3000\,d$. Allora, con un errore trascurabile:

- i raggi $S_1 B_k$, $S_2 B_k$ e $O B_k$ sono **paralleli** tra loro;
- il triangolo $S_2 M_k B_k$, che è isoscele ($\overline{M_k B_k} = \overline{S_2 B_k}$) con un angolo al vertice piccolissimo, ha gli angoli alla base praticamente retti: il segmento $S_2 M_k$ è **perpendicolare** ai raggi.

Guardiamo quindi da vicino la zona delle fenditure:

![Ingrandimento vicino alle fenditure: i raggi che partono da S1 e S2 sono paralleli; la perpendicolare da S2 al raggio di S1 individua Mk; il triangolo S1MkS2 è rettangolo in Mk, con l'angolo αk in S2](luce-young-dettaglio.svg)

**5. Il triangolo rettangolo $S_1 M_k S_2$.** È rettangolo in $M_k$ e ha ipotenusa $\overline{S_1 S_2} = d$.

**6. L'angolo in $S_2$ è proprio $\alpha_k$.** Il segmento $S_1 S_2$ è perpendicolare a $OC$, e il segmento $S_2 M_k$ è perpendicolare a $OB_k$ (perché è perpendicolare ai raggi). Due angoli che hanno i lati rispettivamente perpendicolari sono uguali: l'angolo in $S_2$ è uguale all'angolo $\alpha_k$ tra $OC$ e $OB_k$.

**7. La formula delle frange luminose.** Nel triangolo rettangolo, il seno di $\alpha_k$ è il cateto opposto diviso per l'ipotenusa:

$$
\sin\alpha_k = \frac{\overline{S_1 M_k}}{\overline{S_1 S_2}} = \frac{k\lambda}{d}
$$

> [!tip] Posizione angolare della $k$-esima frangia luminosa
> $$
> \sin\alpha_k = k\,\frac{\lambda}{d} \qquad k = 0, 1, 2, \dots
> $$
> $k = 0$ è la frangia centrale, $k = 1$ la prima frangia luminosa laterale, e così via. Per ogni $k$ ci sono due frange, una per parte.

**8. La posizione sullo schermo.** Chiamiamo $y_k = \overline{C B_k}$ la distanza della frangia dal centro dello schermo. Nel triangolo rettangolo $O C B_k$ si ha $\tan\alpha_k = \dfrac{y_k}{l}$. Le frange osservate sono vicine al centro, quindi gli angoli sono piccoli, e per angoli piccoli **seno e tangente sono praticamente uguali** ($\overline{OB_k} \approx l$). Allora

$$
\sin\alpha_k \approx \frac{y_k}{l} \qquad\longrightarrow\qquad \frac{y_k}{l} = k\,\frac{\lambda}{d} \qquad\longrightarrow\qquad y_k = k\,\frac{\lambda l}{d}
$$

**9. Le frange sono equidistanti.** La distanza tra due frange luminose consecutive è

$$
\Delta y = y_{k+1} - y_k = (k + 1)\frac{\lambda l}{d} - k\,\frac{\lambda l}{d} = \frac{\lambda l}{d}
$$

e non dipende da $k$: le frange luminose sono (con questa approssimazione) **equidistanti**. Invertendo la formula si ottiene un modo per **misurare la lunghezza d'onda** della luce con l'interferometro di Young:

> [!tip] Lunghezza d'onda misurata con l'interferometro di Young
> $$
> \lambda = \frac{d\,\Delta y}{l}
> $$

**10. Le frange scure.** Un punto è buio se le due onde vi arrivano in opposizione di fase, cioè se la differenza di cammino è un multiplo dispari di mezza lunghezza d'onda. Ripetendo lo stesso ragionamento con $\overline{S_1 M} = \left(m + \frac{1}{2}\right)\lambda$ si ottiene

$$
\sin\alpha_m = \left(m + \frac{1}{2}\right)\frac{\lambda}{d} \qquad m = 0, 1, 2, \dots
$$

$m = 0$ corrisponde alle due prime frange scure accanto alla frangia centrale.

> [!example] Esempio
> Un esperimento di interferenza è eseguito con due fenditure a distanza $d = 0{,}350\ \text{mm}$; lo schermo è a $l = 6{,}00\ \text{m}$ e la distanza tra due frange luminose successive è $\Delta y = 1{,}27\ \text{cm}$. Qual è la frequenza della luce?
> $$
> \lambda = \frac{d\,\Delta y}{l} = \frac{(3{,}50 \times 10^{-4}\ \text{m})(0{,}0127\ \text{m})}{6{,}00\ \text{m}} = 7{,}41 \times 10^{-7}\ \text{m}
> $$
> $$
> f = \frac{c}{\lambda} = \frac{3{,}00 \times 10^8\ \text{m/s}}{7{,}41 \times 10^{-7}\ \text{m}} = 4{,}05 \times 10^{14}\ \text{Hz}
> $$

> [!example] Esercizio modello: l'esperimento di Young in acqua
> In una vasca piena di acqua distillata ($n = 1{,}33$) la luce attraversa una doppia fenditura con $d = 0{,}270\ \text{mm}$. Il terzo massimo di luminosità accanto a quello centrale ($k = 3$) si trova a $\alpha_3 = 0{,}278^\circ$.
>
> **Calcola la frequenza della luce e la sua lunghezza d'onda in aria.**
>
> **1. Lunghezza d'onda nell'acqua.** L'esperimento avviene in acqua, quindi la formula di Young dà la lunghezza d'onda **nell'acqua**:
> $$
> \lambda_{\text{acqua}} = \frac{d \sin\alpha_3}{k} = \frac{(2{,}70 \times 10^{-4}\ \text{m}) \sin 0{,}278^\circ}{3} = 4{,}37 \times 10^{-7}\ \text{m}
> $$
> **2. Frequenza.** Nell'acqua la luce ha velocità $v = \dfrac{c}{n}$:
> $$
> f = \frac{v}{\lambda_{\text{acqua}}} = \frac{c}{n\,\lambda_{\text{acqua}}} = \frac{3{,}00 \times 10^8\ \text{m/s}}{1{,}33 \cdot 4{,}37 \times 10^{-7}\ \text{m}} = 5{,}16 \times 10^{14}\ \text{Hz}
> $$
> **3. Lunghezza d'onda in aria.** La frequenza è decisa dalla sorgente e non cambia passando dall'acqua all'aria:
> $$
> \lambda_{\text{aria}} = \frac{c}{f} = \frac{3{,}00 \times 10^8\ \text{m/s}}{5{,}16 \times 10^{14}\ \text{Hz}} = 5{,}81 \times 10^{-7}\ \text{m}
> $$
> Come previsto, $\lambda_{\text{aria}} = n\,\lambda_{\text{acqua}}$: in aria la lunghezza d'onda è più lunga.

### Interferenza per doppia riflessione

I colori delle bolle di sapone si spiegano così: ogni componente monocromatica della luce bianca, con una certa lunghezza d'onda, produce **due onde riflesse**, una dalla superficie **anteriore** della pellicola e una da quella **posteriore**. Le due onde riflesse sono coerenti, perché nascono dalla stessa onda incidente, e interferiscono tra loro.

![Pellicola di spessore h e indice n in aria: l'onda 1 si riflette sulla superficie superiore ed è sfasata di π; l'onda 2 entra, si riflette sulla superficie inferiore senza salto di fase e percorre 2h in più](luce-pellicola.svg)

#### La riflessione che cambia la fase e quella che la conserva

Lungo una corda, un'onda che si riflette a un'**estremità fissa** torna indietro capovolta, mentre a un'**estremità libera** torna indietro diritta. Per un'onda armonica capovolgere il profilo significa trasformare ogni massimo in un minimo, cioè aggiungere $\pi$ alla fase, perché

$$
\cos(\phi + \pi) = -\cos\phi
$$

Le onde luminose si comportano in modo analogo:

> [!tip] Sfasamento per riflessione
> - se la luce arriva da un mezzo con indice di rifrazione **minore** e si riflette su un mezzo con indice **maggiore**, l'onda riflessa è **sfasata di $\pi$** rispetto a quella incidente (come l'estremità fissa);
> - se il primo mezzo ha indice **maggiore** del secondo, la riflessione avviene **senza** cambiamento di fase (come l'estremità libera).

**Onda 1**, riflessa dalla superficie anteriore. L'acqua saponata ha indice maggiore dell'aria, quindi l'onda si sfasa di $\pi$. Se $\phi_0$ è la fase dell'onda incidente:

$$
\phi_1 = \phi_0 + \pi
$$

**Onda 2**, riflessa dalla superficie posteriore. Lì la pellicola confina di nuovo con l'aria, che ha indice minore: la riflessione **non** cambia la fase. In compenso l'onda attraversa lo spessore $h$ due volte, all'andata e al ritorno.

#### La fase in funzione del cammino

Supponiamo che la luce arrivi perpendicolare, o quasi, alla pellicola. L'onda 2 percorre in più un cammino $\Delta x = 2h$ dentro la pellicola, dove la lunghezza d'onda è $\lambda = \dfrac{\lambda_0}{n}$. Usiamo lo [[#Lo sfasamento tra due onde|stesso metodo]] visto prima:

$$
\Delta\phi = \frac{2\pi}{\lambda}\,\Delta x = \frac{2\pi n}{\lambda_0}\,(2h) = \frac{4\pi n h}{\lambda_0}
\qquad\longrightarrow\qquad
\phi_2 = \phi_0 + \frac{4\pi n h}{\lambda_0}
$$

#### Le condizioni per l'interferenza costruttiva e distruttiva

La differenza di fase tra le due onde riflesse è

$$
\phi_2 - \phi_1 = \phi_0 + \frac{4\pi n h}{\lambda_0} - (\phi_0 + \pi) = \frac{4\pi n h}{\lambda_0} - \pi
$$

**Interferenza costruttiva**: la differenza di fase è un numero intero di angoli giro.

$$
\frac{4\pi n h}{\lambda_0} - \pi = 2k\pi \qquad\longrightarrow\qquad \frac{2nh}{\lambda_0} = k + \frac{1}{2} \qquad k = 0, 1, 2, \dots
$$

($k$ non può essere negativo, perché il primo membro è sempre positivo.)

**Interferenza distruttiva**: la differenza di fase è un numero dispari di angoli piatti.

$$
\frac{4\pi n h}{\lambda_0} - \pi = (2k + 1)\pi \qquad\longrightarrow\qquad \frac{2nh}{\lambda_0} = k + 1
$$

e chiamando $m = k + 1$:

$$
\frac{2nh}{\lambda_0} = m \qquad m = 0, 1, 2, \dots
$$

> [!tip]
> Fissato il colore della luce (cioè la sua lunghezza d'onda $\lambda_0$ nel vuoto), il fatto che una pellicola di indice $n$ sia luminosa o scura dipende **solo dal suo spessore** $h$. Nelle bolle lo spessore cambia da punto a punto, e così il colore che vediamo.

> [!warning] Attenzione
> - Queste due formule valgono solo se la pellicola separa due mezzi con indice di rifrazione **minore** del suo, come una bolla in aria. Negli altri casi bisogna ripetere il ragionamento: calcolare le fasi delle due onde riflesse con i criteri generali, poi imporre che la differenza sia un multiplo di $2\pi$ (costruttiva) o un multiplo dispari di $\pi$ (distruttiva).
> - La pellicola deve essere **sottile**: altrimenti, nel tempo in cui la seconda onda va avanti e indietro, la fase della luce incidente potrebbe cambiare e le due onde non sarebbero più coerenti.

L'interferenza per doppia riflessione si sfrutta nei **trattamenti antiriflesso** degli occhiali: una pellicola trasparente sulla lente fa sì che, in un certo intervallo di lunghezze d'onda, la luce riflessa dalle due superfici si cancelli per interferenza distruttiva. Riducendo i riflessi, aumenta la luce trasmessa e si vede meglio.

> [!example] Esempio
> Un fascio di luce arancione, con lunghezza d'onda in aria $\lambda_0 = 600\ \text{nm}$, entra in un vetro con $n = 1{,}48$. Dopo quale distanza $d$, nel vetro, la sua fase è cambiata di $\Delta\phi = \frac{5}{4}\pi$?
>
> Nel vetro $\lambda = \dfrac{\lambda_0}{n}$, quindi $\Delta\phi = \dfrac{2\pi n d}{\lambda_0}$. Invertendo:
> $$
> d = \frac{\Delta\phi\,\lambda_0}{2\pi n} = \frac{\frac{5}{4}\pi\,(6{,}00 \times 10^{-7}\ \text{m})}{2\pi \cdot 1{,}48} = 2{,}53 \times 10^{-7}\ \text{m}
> $$

> [!example] Esercizio modello: il riflesso di una bolla
> Un fascio luminoso contiene luce blu ($\lambda_1 = 450\ \text{nm}$) e luce arancione ($\lambda_2 = 600\ \text{nm}$) e incide quasi perpendicolarmente su una bolla di sapone ($n = 1{,}33$).
>
> **Qual è lo spessore minimo della bolla per cui la luce riflessa è di un intenso colore arancione?**
>
> **1. Le condizioni.** Perché la bolla appaia arancione, la luce arancione deve dare interferenza **costruttiva** e la luce blu interferenza **distruttiva**:
> $$
> \begin{cases} \dfrac{2nh}{\lambda_2} = k + \dfrac{1}{2} \\[8pt] \dfrac{2nh}{\lambda_1} = m \end{cases}
> $$
> **2. Divido membro a membro** la prima equazione per la seconda: $2nh$ si semplifica.
> $$
> \frac{\lambda_1}{\lambda_2} = \frac{k + 1/2}{m} \qquad\longrightarrow\qquad m\,\frac{450\ \text{nm}}{600\ \text{nm}} = k + \frac{1}{2} \qquad\longrightarrow\qquad \frac{3}{4}\,m = k + \frac{1}{2}
> $$
> **3. Cerco i numeri naturali più piccoli.** Per $m = 0$ e $m = 1$ non c'è nessun $k$ naturale che funzioni. Per $m = 2$: $\dfrac{3}{2} = k + \dfrac{1}{2}$, cioè $k = 1$. ✓
>
> **4. Spessore**, dalla seconda equazione:
> $$
> h = m\,\frac{\lambda_1}{2n} = 2 \cdot \frac{450\ \text{nm}}{2 \cdot 1{,}33} = 338\ \text{nm}
> $$

### La diffrazione

Nell'esperienza quotidiana la luce disegna ombre nette. In certe condizioni, però, la luce si **diffrange**: invade la zona d'ombra geometrica, dove non potrebbe arrivare se si propagasse secondo il modello dei raggi.

Facciamo passare un fascio di luce attraverso una fenditura e guardiamo su un secondo schermo:

- se la fenditura è **larga** rispetto alla lunghezza d'onda, la luce proietta un'unica striscia luminosa, come prevede il modello dei raggi;
- se la fenditura è **poco più grande** della lunghezza d'onda, la striscia luminosa è più larga ed è affiancata da una serie di **frange luminose e scure**;
- se la fenditura è larga circa quanto la lunghezza d'onda, dall'altra parte l'onda ha fronti sferici, come se partisse da una sorgente puntiforme.

**La spiegazione con il principio di Huygens.** Ogni punto del fronte d'onda piano che entra nella fenditura è sorgente di un'onda sferica secondaria. Tutte queste onde partono con la stessa fase, quella del fronte d'onda incidente: sovrapponendosi interferiscono e creano una **figura di diffrazione**, fatta di frange luminose e scure.

> [!example] Prova tu
> Guarda una lampada o una finestra illuminata attraverso due dita tenute molto vicine e parallele: tra le dita compaiono alcune linee scure. Sono frange di diffrazione.

#### La frangia luminosa centrale

Osserviamo la figura su uno schermo molto lontano dalla fenditura. I raggi che arrivano nel punto centrale $C$ dello schermo sono quasi paralleli tra loro e all'asse della fenditura, e hanno tutti, all'incirca, la stessa lunghezza. Le onde di Huygens arrivano quindi in $C$ **in fase** e producono la **frangia luminosa centrale**.

#### La prima frangia scura: la dimostrazione

Chiamiamo $w$ la larghezza della fenditura e $\lambda$ la lunghezza d'onda della luce (monocromatica). Studiamo i raggi che escono dalla fenditura formando un angolo $\beta$ con l'asse: vanno tutti verso lo stesso punto, molto lontano, dello schermo.

**1. La differenza di cammino tra i raggi estremi.** È la stessa geometria dell'esperimento di Young: tra due raggi paralleli che partono da due punti a distanza $w$, la differenza di cammino è $w \sin\beta$ (il cateto di un triangolo rettangolo con ipotenusa $w$). Scegliamo l'angolo $\beta_1$ per cui il raggio che esce dal bordo superiore e quello che esce dal bordo inferiore differiscono **esattamente di $\lambda$**:

$$
w \sin\beta_1 = \lambda
$$

**2. Divido la fenditura in due metà.**

![La fenditura di larghezza w divisa in due parti; i raggi escono con l'angolo β: tra i raggi estremi c'è una differenza di cammino λ, tra un raggio della prima metà e quello corrispondente della seconda metà c'è λ/2](luce-diffrazione-2-parti.svg)

Il raggio $2a$, che parte dal punto di mezzo, si trova a distanza $\frac{w}{2}$ dal raggio $1a$, che parte dal bordo superiore. La differenza di cammino è proporzionale alla distanza tra i punti di partenza, quindi tra $1a$ e $2a$ è la metà di quella tra i raggi estremi:

$$
\frac{w}{2}\,\sin\beta_1 = \frac{\lambda}{2}
$$

Le onde descritte dai raggi $1a$ e $2a$ arrivano in **opposizione di fase**: interferiscono distruttivamente e si cancellano.

**3. Le coppie si cancellano tutte.** Lo stesso succede per il raggio $1b$, che esce da un certo punto della prima metà, e per il raggio $2b$, che esce dal punto corrispondente della seconda metà, sempre a distanza $\frac{w}{2}$: anche loro differiscono di $\frac{\lambda}{2}$ e si cancellano. Così per $1c$ e $2c$, e via così. Ogni raggio della prima metà trova un "compagno" nella seconda metà che lo annulla.

**4. Conclusione.** Tutti i raggi si annullano a coppie e nessuno illumina lo schermo: nella direzione $\beta_1$ c'è la **prima frangia scura**.

$$
\sin\beta_1 = \frac{\lambda}{w}
$$

#### Le altre frange scure

Se scegliamo un angolo $\beta_2$ per cui i raggi estremi differiscono di $2\lambda$, dividiamo la fenditura in **quattro** parti uguali: tra due parti vicine c'è di nuovo una differenza di $\frac{\lambda}{2}$, quindi la parte 1 si cancella con la parte 2 e la parte 3 con la parte 4. Anche in questa direzione c'è buio: è la seconda frangia scura.

In generale, per la $m$-esima frangia scura si divide la fenditura in $2m$ parti, ognuna larga $\frac{w}{2m}$, e si impone che le parti vicine differiscano di $\frac{\lambda}{2}$:

$$
\frac{w}{2m}\,\sin\beta_m = \frac{\lambda}{2} \qquad\longrightarrow\qquad \sin\beta_m = m\,\frac{\lambda}{w}
$$

> [!tip] Posizione angolare della $m$-esima frangia scura nella diffrazione da una fenditura
> $$
> \sin\beta_m = m\,\frac{\lambda}{w} \qquad m = 1, 2, 3, \dots
> $$

> [!warning] Attenzione a non confondere
> La formula **sembra** quella delle frange luminose di Young, $\sin\alpha_k = k\,\dfrac{\lambda}{d}$, ma qui dà le frange **scure**, e la distanza è la larghezza $w$ della fenditura, non la distanza $d$ tra due fenditure. La differenza sta nel ragionamento: in Young due sole onde sono in fase se differiscono di $\lambda$; qui, con infinite onde lungo la fenditura, una differenza di $\lambda$ tra i bordi le fa cancellare tutte a coppie.

La figura di diffrazione è **simmetrica**: per ogni frangia scura da un lato della frangia centrale ce n'è una equidistante dall'altro lato. Gli effetti della diffrazione dipendono dal rapporto $\frac{\lambda}{w}$: quando la lunghezza d'onda è paragonabile alla larghezza della fenditura, la figura è molto allargata, perché le frange si formano a grandi angoli.

> [!example] Esempio
> Un fascio di luce rossa con $\lambda = 660\ \text{nm}$ arriva su una fenditura larga $w = 7{,}50\ \mu\text{m}$. A quale angolo si forma la seconda frangia scura?
> $$
> \sin\beta_2 = 2\,\frac{\lambda}{w} = 2 \cdot \frac{6{,}60 \times 10^{-7}\ \text{m}}{7{,}50 \times 10^{-6}\ \text{m}} = 0{,}176 \qquad\longrightarrow\qquad \beta_2 = \arcsin(0{,}176) = 10{,}1^\circ
> $$

#### Le frange luminose laterali

Ora dividiamo la fenditura in **tre** parti uguali e consideriamo i raggi emessi all'angolo $\beta$ per cui i raggi estremi differiscono di $\frac{3}{2}\lambda$:

$$
\sin\beta = \frac{3\lambda}{2w}
$$

![La fenditura divisa in tre parti: tra i raggi estremi la differenza di cammino è 3λ/2, tra due parti vicine è λ/2; le parti 1 e 2 si cancellano, la parte 3 sopravvive](luce-diffrazione-3-parti.svg)

- Ogni parte è larga $\frac{w}{3}$, quindi tra due parti vicine la differenza di cammino è $\frac{1}{3} \cdot \frac{3}{2}\lambda = \frac{\lambda}{2}$.
- I raggi della parte 1 e della parte 2 si cancellano a coppie, come prima: $1a$ con $2a$, $1b$ con $2b$.
- I raggi della **parte 3** invece non hanno nessun compagno con cui cancellarsi: sopravvivono e formano sullo schermo la **prima frangia luminosa laterale**.

Questa frangia è prodotta solo dalla luce che esce da un terzo della fenditura: per questo è **molto meno luminosa** della frangia centrale.

#### L'intensità luminosa delle frange

Il metodo delle parti determina con precisione le frange scure: lo schermo è certamente illuminato agli angoli il cui seno è a metà tra $\sin\beta_m$ e $\sin\beta_{m+1}$, perché lì alcuni raggi si cancellano e altri sopravvivono. Per sapere come varia la luminosità delle frange in funzione dell'angolo servono calcoli più complessi: si divide la fenditura in $n$ parti, si sommano gli effetti delle onde di Huygens di ciascuna parte e si calcola il limite per $n \to \infty$. Il risultato, per una fenditura con $w = 20\lambda$, è questo:

![Intensità luminosa relativa della figura di diffrazione in funzione dell'angolo, per w = 20λ: un massimo centrale molto alto e massimi laterali piccolissimi](luce-diffrazione-intensita.svg)

> [!tip]
> L'intensità luminosa della figura di diffrazione diminuisce **rapidamente** passando dal massimo centrale alle frange laterali.

#### L'ampiezza della figura di diffrazione

La distanza angolare tra la prima frangia scura da un lato del massimo centrale e quella simmetrica dall'altro lato misura l'ampiezza $\Delta\beta$ della frangia luminosa centrale, e quindi di tutta la figura di diffrazione: $\Delta\beta = 2\beta_1$. Per angoli piccoli (in radianti) vale $\sin\beta \approx \beta$, quindi da $\sin\beta_1 = \dfrac{\lambda}{w}$:

> [!tip] Ampiezza angolare della figura di diffrazione
> $$
> \Delta\beta = 2\beta_1 \approx \frac{2\lambda}{w} \qquad (\text{in radianti})
> $$

Fissata $\lambda$, l'ampiezza è inversamente proporzionale a $w$: **una fenditura più stretta produce una figura di diffrazione più ampia**.

> [!example] Esercizio modello: diffrazione con un laser elio-neon
> La luce rossa di un laser He-Ne ($\lambda = 633\ \text{nm}$) passa per una fenditura larga $w = 5{,}00\ \mu\text{m}$. La figura di diffrazione si forma su uno schermo distante $l = 0{,}310\ \text{m}$.
>
> 1. **Calcola la larghezza della frangia luminosa centrale sullo schermo.**
> 2. **Quante frange scure si formano da ciascun lato della frangia centrale?**
>
> **1a. Ampiezza angolare.**
> $$
> \Delta\beta = \frac{2\lambda}{w} = \frac{2\,(6{,}33 \times 10^{-7}\ \text{m})}{5{,}00 \times 10^{-6}\ \text{m}} = 0{,}253\ \text{rad}
> $$
> È una formula approssimata, ottenuta imponendo $\sin\frac{\Delta\beta}{2} \approx \frac{\Delta\beta}{2}$. Bisogna controllare che qui l'approssimazione regga: $\sin(0{,}1266) = 0{,}1263$, cioè l'uguaglianza vale fino alla terza cifra decimale. Va bene.
>
> **1b. Larghezza sullo schermo.** Per la definizione di radiante, l'angolo $\Delta\beta$ sottende a distanza $l$ un arco lungo $l\,\Delta\beta$. Un arco così piccolo è praticamente uguale alla corda, cioè alla larghezza della frangia:
> $$
> D = l\,\Delta\beta = (0{,}310\ \text{m})(0{,}253\ \text{rad}) \approx 0{,}078\ \text{m}
> $$
> **2. Numero di frange scure.** Cerco il valore più grande di $m$ per cui la condizione $\sin\beta_m = m\,\frac{\lambda}{w}$ può essere soddisfatta. Un seno non può superare 1, quindi l'angolo più grande possibile è $\beta_m = 90^\circ$:
> $$
> m\,\frac{\lambda}{w} \le 1 \qquad\longrightarrow\qquad m \le \frac{w}{\lambda} = \frac{5{,}00 \times 10^{-6}\ \text{m}}{6{,}33 \times 10^{-7}\ \text{m}} = 7{,}90
> $$
> $m$ è un intero, quindi $m = 7$: ci sono **7 frange scure** da ciascun lato della frangia centrale, 14 in totale.

#### Il reticolo di diffrazione

Un **reticolo di diffrazione** è uno schermo su cui sono incise moltissime fenditure sottili, spaziate in modo regolare. La distanza $d$ tra due fenditure successive si chiama **passo reticolare**.

![Reticolo: fenditure A1, A2, … a distanza d; i raggi escono con l'angolo α e quelli di fenditure vicine differiscono di λ](luce-reticolo.svg)

Supponiamo che il reticolo sia colpito perpendicolarmente da un'onda piana di lunghezza d'onda $\lambda$: come nell'esperimento di Young, le onde che escono dalle fenditure sono inizialmente in fase. Consideriamo i raggi che formano un angolo $\alpha$ con la perpendicolare al reticolo. Tra due fenditure vicine la differenza di cammino è $d \sin\alpha$ (sempre lo stesso triangolo rettangolo). Se

$$
d \sin\alpha = \lambda
$$

il raggio di $A_2$ percorre $\lambda$ in meno di quello di $A_1$, quello di $A_3$ ne percorre $2\lambda$ in meno, e così via: **tutti** i raggi arrivano in fase e interferiscono costruttivamente. In generale:

> [!tip] Posizione angolare della $k$-esima frangia luminosa per un reticolo
> $$
> \sin\alpha_k = k\,\frac{\lambda}{d} \qquad k = 0, 1, 2, \dots
> $$

È la stessa formula della doppia fenditura: fissati $\lambda$ e $d$, le frange luminose del reticolo sono nelle stesse posizioni di quelle di Young. All'aumentare del numero di fenditure, però, la figura diventa più nitida: le frange luminose restano nelle stesse posizioni ma diventano **più strette e distinte**.

Lunghezze d'onda diverse hanno i massimi ad angoli diversi: un reticolo **separa i colori** della luce, come un [[#La dispersione della luce|prisma]], ma in modo più efficace. Anche la faccia incisa di un CD o di un DVD funziona da reticolo, in riflessione: per questo mostra colori diversi che cambiano con il punto da cui la guardiamo.

### I colori

Onde sonore di frequenza diversa sono percepite dall'orecchio come suoni di [[#Le caratteristiche del suono|altezza]] diversa. Con la luce succede la stessa cosa:

> [!tip]
> onde luminose di **frequenza** diversa (e quindi di lunghezza d'onda diversa) sono percepite dall'occhio come luci di **colore** diverso.

A decidere il colore è la frequenza, perché non cambia passando da un mezzo all'altro: una luce rossa resta rossa anche nell'acqua, dove la sua lunghezza d'onda è più corta. Quando associamo un colore a una lunghezza d'onda, intendiamo sempre quella **nel vuoto**.

#### La dispersione della luce

Facciamo passare un fascio di luce solare bianca attraverso un **prisma** di vetro, a sezione triangolare. Dal prisma esce un ventaglio di colori che sfumano l'uno nell'altro, dal rosso al violetto.

![Un raggio di luce bianca entra in un prisma e si rifrange due volte, entrando e uscendo; dal prisma esce un ventaglio di colori in cui il rosso è il meno deviato e il violetto il più deviato](colori-prisma.svg)

- A ogni colore corrisponde un'onda elettromagnetica con la sua frequenza: è una **componente monocromatica** della luce.
- L'insieme delle componenti è lo **spettro** della luce.
- I colori sfumano senza interruzioni: lo spettro è **continuo**. Dal rosso al violetto la frequenza aumenta e la lunghezza d'onda diminuisce.

**Perché i colori si separano?** La luce si rifrange due volte, entrando nel vetro e uscendo. La [[#La rifrazione e la legge di Snell|legge di Snell]] dice che la deviazione dipende dall'indice di rifrazione $n$, e $n$ non è uguale per tutti i colori: cresce con la frequenza. Questi sono i valori per un tipo di vetro:

| Colore | $n$ |
| --- | --- |
| Violetto | 1,522 |
| Blu | 1,516 |
| Giallo | 1,510 |
| Rosso | 1,507 |

Il violetto ha l'indice maggiore, quindi è deviato di più; il rosso ha l'indice minore, quindi è deviato di meno.

> [!tip] Dispersione
> La **dispersione** è la separazione delle componenti monocromatiche della luce causata dalla rifrazione. Avviene perché l'indice di rifrazione dei mezzi trasparenti **dipende dalla frequenza** della luce.

> [!example] Esempio
> Un raggio di luce bianca arriva dall'aria su questo vetro con un angolo di incidenza $\hat{\imath} = 60{,}0^\circ$. Da $\sin\hat{r} = \dfrac{\sin\hat{\imath}}{n}$:
> $$
> \text{rosso:}\quad \sin\hat{r} = \frac{0{,}866}{1{,}507} = 0{,}575 \;\longrightarrow\; \hat{r} = 35{,}1^\circ \qquad\qquad \text{violetto:}\quad \sin\hat{r} = \frac{0{,}866}{1{,}522} = 0{,}569 \;\longrightarrow\; \hat{r} = 34{,}7^\circ
> $$
> La differenza è di soli $0{,}4^\circ$, ma la seconda rifrazione la aumenta e, allontanandosi dal prisma, i colori si separano sempre di più. Nelle figure l'effetto è esagerato per renderlo visibile.

**Ricomporre la luce bianca.** Se raccogliamo tutto lo spettro con una lente convergente e lo concentriamo in un punto, otteniamo di nuovo luce bianca.

![La luce bianca attraversa un prisma e si separa nei colori; una lente li fa convergere in un punto dello schermo, che appare di nuovo bianco](colori-ricomposizione.svg)

Se invece blocchiamo una parte dello spettro, quello che resta dà una luce **colorata**: senza il rosso la luce tende al blu, senza il blu e il violetto tende al rosso.

![A sinistra un ostacolo blocca il rosso e sullo schermo arriva una luce che tende al blu; a destra è bloccato il blu-violetto e la luce tende al rosso](colori-blocco.svg)

> [!tip]
> La **luce bianca**, come quella del Sole, è una **miscela** di onde elettromagnetiche con frequenze diverse. Il bianco è la sensazione che proviamo quando l'occhio riceve insieme tutte le componenti.

> [!info] La spettroscopia
> Gli atomi di un gas assorbono solo alcune lunghezze d'onda ben precise, diverse per ogni elemento. Lo spettro della luce di una stella è quindi interrotto da **righe scure**, nelle posizioni delle componenti assorbite dai gas del suo strato superficiale. Le righe sono come un'impronta digitale: misurando la loro lunghezza d'onda con uno **spettrometro** si scopre di quali elementi è fatta la stella, senza andarci. Perché gli atomi assorbano solo certe lunghezze d'onda lo spiega la fisica moderna: [[Crisi della fisica classica]].

#### Lo spettro visibile

Le onde elettromagnetiche hanno frequenze che vanno da poche decine di hertz fino a circa $10^{28}\ \text{Hz}$. I nostri occhi ne vedono solo una parte piccolissima.

> [!tip] Spettro visibile
> È l'insieme delle onde elettromagnetiche che percepiamo come colori. Nel vuoto hanno lunghezza d'onda compresa tra circa $380\ \text{nm}$ (violetto) e $750\ \text{nm}$ (rosso).

![Lo spettro visibile da 750 nm, rosso, a 380 nm, violetto, con i nomi dei colori; prima del rosso c'è l'infrarosso, dopo il violetto l'ultravioletto](colori-spettro.svg)

Le frequenze corrispondenti si ricavano da $f = \dfrac{c}{\lambda}$:

$$
f_{\text{rosso}} = \frac{3{,}00 \times 10^8\ \text{m/s}}{750 \times 10^{-9}\ \text{m}} = 4{,}0 \times 10^{14}\ \text{Hz} \qquad\qquad f_{\text{violetto}} = \frac{3{,}00 \times 10^8\ \text{m/s}}{380 \times 10^{-9}\ \text{m}} = 7{,}9 \times 10^{14}\ \text{Hz}
$$

Fuori da questo intervallo la luce c'è, ma non la vediamo:

- con $\lambda > 750\ \text{nm}$ ci sono gli **infrarossi**, le microonde e le onde radio;
- con $\lambda < 380\ \text{nm}$ ci sono gli **ultravioletti**, i raggi X e i raggi gamma.

> [!example] Esempio: le lampade al sodio
> Le lampade al sodio emettono luce di frequenza $f = 5{,}09 \times 10^{14}\ \text{Hz}$. Qual è la sua lunghezza d'onda, e di che colore è?
> $$
> \lambda = \frac{c}{f} = \frac{3{,}00 \times 10^8\ \text{m/s}}{5{,}09 \times 10^{14}\ \text{Hz}} = 5{,}89 \times 10^{-7}\ \text{m} = 589\ \text{nm}
> $$
> Nello spettro, $589\ \text{nm}$ corrisponde a un **giallo che tende all'arancione**.

> [!question] Prova tu
> Metti in ordine di frequenza crescente la luce verde, quella arancione e quella violetta.
>
> **Risposta**: arancione, verde, violetta. È l'ordine inverso delle lunghezze d'onda.

#### L'arcobaleno

Per vedere un arcobaleno bisogna avere il **Sole alle spalle** e guardare verso una zona in cui piove. Ogni goccia d'acqua si comporta come un piccolo prisma:

1. la luce solare si **rifrange** entrando nella goccia, e i colori cominciano a separarsi;
2. si **riflette** sulla parete opposta;
3. si **rifrange** di nuovo uscendo, e i colori si separano ancora di più.

![Due gocce di pioggia colpite dalla luce solare: in ognuna la luce si rifrange, si riflette e si rifrange di nuovo; all'osservatore arriva il rosso dalla goccia più alta e il violetto da quella più bassa](colori-arcobaleno.svg)

Da ogni goccia, quindi, i colori escono in direzioni diverse e all'occhio ne arriva **uno solo**. Il rosso, che è deviato di meno rispetto alla direzione dei raggi solari, ci arriva dalle gocce **più in alto**; il violetto da quelle **più in basso**. Per questo l'arcobaleno è rosso sul bordo esterno, in alto, e violetto su quello interno, in basso.

A volte, intorno all'arcobaleno principale, se ne vede un secondo. Nasce dalla luce che si riflette **due volte** dentro le gocce: ha i **colori invertiti** ed è **più tenue**, perché a ogni riflessione una parte della luce si rifrange ed esce dalla goccia.

#### I colori dei corpi illuminati

I corpi che non si lasciano attraversare dalla luce si dicono **opachi**. Quasi tutti compiono un **assorbimento selettivo**: assorbono solo alcune lunghezze d'onda e diffondono le altre, che arrivano ai nostri occhi.

> [!tip] Il colore di un corpo opaco
> Il colore che vediamo è dato dalle componenti che il corpo **diffonde**. Se è illuminato da luce bianca, un corpo **bianco** le diffonde tutte e un corpo **nero** le assorbe tutte.

Quali lunghezze d'onda vengono assorbite dipende dalla composizione chimica e dalla superficie del materiale. Il colore che vediamo, però, dipende anche dalla **luce che illumina il corpo**: un oggetto non può diffondere una componente che non riceve.

> [!example] Esempio: un uovo al tegamino
> - **Alla luce del Sole** l'albume è bianco, perché diffonde tutti i colori; il tuorlo è giallo-arancione, perché diffonde soprattutto le lunghezze d'onda maggiori e assorbe le altre.
> - **Con una luce rossa** albume e tuorlo appaiono **tutti e due rossi**: il rosso è l'unica componente che ricevono, e la diffondono entrambi.

> [!question] Prova tu: la clorofilla
> La clorofilla è il pigmento che rende verdi le foglie. Assorbe la componente verde della luce o la diffonde? E perché una foglia illuminata da una luce rossa appare nera?
>
> **Risposta**: la **diffonde**, ed è per questo che la vediamo verde. La componente rossa invece viene assorbita: se la foglia riceve solo luce rossa, non ha nulla da diffondere e appare nera.

#### Il colore del cielo

L'aria è trasparente, cioè assorbe pochissima luce: il colore del cielo non può nascere da un assorbimento selettivo. Nasce dalla **diffusione selettiva**, o **diffusione di Rayleigh**. Quando la luce incontra particelle molto più piccole della sua lunghezza d'onda, come le molecole dell'aria, viene sparpagliata in tutte le direzioni, ma non tutta allo stesso modo: **più la lunghezza d'onda è corta, più la luce è diffusa**. Il violetto e l'azzurro sono diffusi molto, l'arancione e il rosso poco.

- **Perché il cielo è azzurro.** Se guardiamo il cielo lontano dal Sole, vediamo la luce **diffusa** dall'aria, ricca di violetto e di azzurro. Il nostro occhio è più sensibile all'azzurro che al violetto, e quindi il cielo ci appare azzurro.
- **Perché il tramonto è rosso.** Se guardiamo verso il Sole, vediamo la luce **trasmessa**, quella che ha attraversato l'aria senza essere diffusa. Al tramonto i raggi sono radenti al suolo e fanno nell'atmosfera un cammino molto più lungo che a mezzogiorno. Lungo la strada perdono il violetto e l'azzurro, e a noi arrivano soprattutto l'arancione e il rosso.

![A mezzogiorno la luce del Sole attraversa un tratto breve di atmosfera; al tramonto arriva radente, fa un cammino molto più lungo e all'osservatore arrivano soprattutto arancione e rosso](colori-cielo.svg)

#### La visione tricromatica e la sintesi additiva

Nella retina ci sono tre tipi di cellule sensibili ai colori, i **coni**:

| Tipo di cono | Colore che ci fa vedere |
| --- | --- |
| sensibile alle frequenze più basse | rosso |
| sensibile alle frequenze intermedie | verde |
| sensibile alle frequenze più alte | blu |

Se i tre tipi di coni sono stimolati insieme vediamo il **bianco**. Tutti gli altri colori nascono da combinazioni diverse dei tre stimoli: luce rossa e luce verde della stessa intensità, per esempio, ci fanno vedere il **giallo**. Se una delle due è più intensa, vediamo un giallo che tende verso quel colore.

> [!tip] Sintesi additiva
> Rosso, verde e blu sono i **colori primari** della luce: sommando luci rosse, verdi e blu di intensità diversa si ottengono gli altri colori.

![Tre luci, rossa, verde e blu, che si sovrappongono su uno sfondo buio: rosso più verde dà giallo, rosso più blu dà magenta, verde più blu dà ciano, tutte e tre insieme danno bianco](colori-additiva.svg)

Funzionano così gli schermi di televisori, computer e smartphone: ogni **pixel** è formato da minuscole sorgenti che emettono solo rosso, solo verde o solo blu. È il metodo **RGB** (*red*, *green*, *blue*). Di solito ogni colore ha $256$ livelli di intensità, quindi i colori possibili sono

$$
256 \cdot 256 \cdot 256 = 256^3 \approx 16{,}8 \text{ milioni}
$$

#### I pigmenti e la sintesi sottrattiva

Mescolando una vernice rossa e una verde non si ottiene il giallo, e aggiungendo il blu non si ottiene certo il bianco. I pigmenti, infatti, **non sono sorgenti di luce**: sono sostanze che **assorbono** alcune componenti della luce che ricevono. Mescolandoli non si aggiunge luce, se ne **toglie**.

Un pigmento magenta illuminato da luce bianca, per esempio, assorbe il verde e diffonde il resto. Agli occhi arrivano il rosso e il blu, che insieme ci fanno vedere il magenta.

![La luce bianca, cioè rosso più verde più blu, colpisce un pigmento magenta: il verde è assorbito, il rosso e il blu tornano indietro e insieme danno il magenta](colori-pigmento.svg)

> [!tip] Sintesi sottrattiva
> I colori fondamentali dei pigmenti sono **ciano**, **magenta** e **giallo**: ognuno assorbe uno dei tre colori primari della luce, il suo **complementare**.

| Pigmento | Assorbe | Diffonde |
| --- | --- | --- |
| **Ciano** | rosso | verde + blu |
| **Magenta** | verde | rosso + blu |
| **Giallo** | blu | rosso + verde |

![Tre pigmenti, magenta, ciano e giallo, che si sovrappongono su un foglio bianco: magenta più ciano dà blu, magenta più giallo dà rosso, ciano più giallo dà verde, tutti e tre insieme danno nero](colori-sottrattiva.svg)

Con la tabella si prevede ogni mescolanza: ciano e giallo insieme assorbono il rosso e il blu, quindi resta solo il **verde**. Tutti e tre insieme assorbono tutto e danno il **nero**.

Le stampanti usano questo metodo, che si chiama **CMYK** (*cyan*, *magenta*, *yellow*, *key* o *black*): sovrappongono strati di inchiostro ciano, magenta e giallo. Il nero si potrebbe ottenere dai tre insieme, ma per comodità si usa un quarto inchiostro.

> [!warning] Attenzione a non confondere
> | | Sintesi additiva | Sintesi sottrattiva |
> | --- | --- | --- |
> | Si mescolano | **luci** | **pigmenti** |
> | Colori di partenza | rosso, verde, blu (RGB) | ciano, magenta, giallo (CMY) |
> | Tutti e tre insieme | bianco | nero |
> | Dove si usa | schermi | stampa, pittura |

### In sintesi

| Fenomeno | Formula |
| --- | --- |
| Indice di rifrazione | $n = \dfrac{c}{v}$, $\quad \lambda = \dfrac{\lambda_0}{n}$ |
| Legge di Snell | $n_1 \sin\hat{\imath} = n_2 \sin\hat{r}$ |
| Angolo limite ($n_1 > n_2$) | $\sin\hat{\imath}_L = \dfrac{n_2}{n_1}$ |
| Sfasamento | $\Delta\phi = \dfrac{2\pi}{\lambda}\,\Delta x$ |
| Irradianza | $E_R = \dfrac{E}{S\,\Delta t}$ |
| Young: frange luminose | $\sin\alpha_k = k\,\dfrac{\lambda}{d}$, $\quad \lambda = \dfrac{d\,\Delta y}{l}$ |
| Young: frange scure | $\sin\alpha_m = \left(m + \frac{1}{2}\right)\dfrac{\lambda}{d}$ |
| Pellicola sottile in aria | costruttiva $\dfrac{2nh}{\lambda_0} = k + \dfrac{1}{2}$, $\quad$ distruttiva $\dfrac{2nh}{\lambda_0} = m$ |
| Diffrazione: frange scure | $\sin\beta_m = m\,\dfrac{\lambda}{w}$, $\quad \Delta\beta \approx \dfrac{2\lambda}{w}$ |
| Reticolo: frange luminose | $\sin\alpha_k = k\,\dfrac{\lambda}{d}$ |
| Spettro visibile (nel vuoto) | $380\ \text{nm} \le \lambda \le 750\ \text{nm}$, $\quad f = \dfrac{c}{\lambda}$ |
