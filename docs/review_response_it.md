# Risposta alla review e stato della ricerca

6 dicembre 2026.

La review individua correttamente il ruolo delle relazioni modulari e l'importanza di contabilizzare il controllo classico. Occorre però distinguere ciò che segue dai calcoli da ciò che richiederebbe un ulteriore teorema. La nota matematica collegata ricostruisce esplicitamente le ipotesi e le dimostrazioni.

## 1. La correzione principale: esistenza non significa estrazione classica

Per un blocco di qubit di fase con etichette note, abbiamo dimostrato:

$$
\text{le due parità sono distinguibili}
\iff
\exists\delta\in\{-1,0,1\}^m:
\sum_j\delta_jk_j=N/2\pmod N.
$$

Questo non dimostra che ogni circuito guidato dalle etichette debba avere un compilatore classico che trovi esplicitamente tale vettore. Un circuito potrebbe sfruttare collettivamente più relazioni. Per escluderlo servirebbe una riduzione che trasformi il circuito o il suo compilatore in un algoritmo di estrazione, con una stima del costo e della probabilità di successo.

Il lavoro di Bacon–Childs–van Dam tratta collegamenti tra certe implementazioni delle misure ottimali e il campionamento quantistico di soluzioni Subset Sum. Le restrizioni dell'implementazione e la natura quantistica dell'algoritmo ottenuto sono essenziali. Il riferimento non autorizza la conclusione più generale sul controllo classico di qualunque circuito. Inoltre la nostra distribuzione di etichette casuali e il bersaglio specifico non sono automaticamente intercambiabili con il caso peggiore di un problema NP-completo.

## 2. La seconda correzione: una relazione può dare pochissimo segnale

Indichiamo con $c[u]$ il numero di assegnazioni binarie la cui somma vale $u$ modulo $N$. Abbiamo ricavato la formula esatta

$$
P_{\rm opt}=\frac12+\beta,\qquad
\beta=2^{-m}\sum_{u=0}^{N/2-1}\sqrt{c[u]c[u+N/2]}.
$$

La dimostrazione consiste nel decomporre la differenza delle due matrici densità in blocchi associati a coppie di residui distanti $N/2$, e nel calcolarne gli autovalori. La nota espone tutti i passaggi. Questa è una caratterizzazione informativa; non costruisce un circuito efficiente.

Per $N=64$ e $\mathbf k=(1,2,4,8,17)$ esiste una relazione evidente, perché la somma è 32. Eppure il successo ottimale è soltanto $17/32$, cioè **53,125%**. La nota presenta anche una famiglia crescente con bias $2^{-h}$, esponenzialmente piccolo nel supporto $h$.

Un singolo testimone noto consente una misura che, quando accettata, legge perfettamente la parità; ma la probabilità di accettazione è $2^{1-h}$. Scartare questo costo trasformerebbe un risultato corretto di postselezione in una falsa accelerazione.

## 3. Esperimenti svolti

Il primo programma trova esattamente il supporto minimo con meet-in-the-middle. Sono state risolte **2.000 istanze** fino a $n=24$ e $m=22$. Il risultato contiene **1.792 testimoni** e **208 istanze senza relazione**; queste ultime sono conclusioni esaustive, non timeout. Il solver è confrontato con enumerazione indipendente su 100 casi piccoli e con sei esempi fissi.

Il secondo programma calcola i conteggi delle somme binarie e il bias ottimale su **300 istanze**. Diciotto piccoli casi sono confrontati con le matrici densità costruite direttamente, e un ulteriore controllo usa l'esempio analitico.

Per $n=16$, con 20 prove per riga:

| Numero di etichette | Successo ottimale mediano | Interpretazione |
| ---: | ---: | --- |
| 8 | 50,0000% | In queste prove nessuna informazione sulla parità |
| 12 | 53,3213% | Relazione presente in tutte le prove, segnale debole |
| 16 | 80,6236% | Segnale informativo sostanziale |
| 20 | 99,3348% | Misura ottimale quasi perfetta |
| 24 | 99,9646% | Misura ottimale quasi perfetta |

Il calcolo dei conteggi è esatto con interi; le radici quadrate sono valutate in virgola mobile. La DP costa $O(m2^n)$ e non realizza la misura. Le mediane descrivono questi campioni, non una garanzia per tutte le istanze né un teorema asintotico.

## 4. Il limite shallow resta valido nel suo modello

Una sola uscita di un circuito unitario a porte a due qubit e profondità $d$ dipende da al più $2^d$ qubit di ingresso. Se quel sottoinsieme non contiene una relazione, non porta informazione sulla parità.

L'union bound su tutte le relazioni corte gestisce anche la scelta del cono in funzione delle etichette. Si può migliorare la costante contando insieme $\delta$ e $-\delta$, che per il bersaglio $N/2$ descrivono lo stesso evento.

Con un numero polinomiale di etichette si ottiene la condizione necessaria $d\ge\log_2n-\log_2\log n-O(1)$ per un bias medio inversamente polinomiale. Con $m=\Theta(n)$ si rafforza a $d\ge\log_2n-O(1)$.

Il teorema non include misure intermedie con feedforward generale né la decodifica classica congiunta di molte uscite. La parola “adattivo” va quindi precisata: la scelta del circuito dalle etichette è coperta; un protocollo adattivo basato sugli esiti quantistici richiede un altro modello.

Abbiamo inoltre ricavato una maggiorazione più forte, che considera l'intensità del segnale. Per un blocco di al più $r$ qubit scelto usando tutte le etichette, il bias medio soddisfa

$$
\mathbb E\beta_J\le\min\left(\frac12,\frac1{2N}\sum_{j=1}^{r}\binom mj\right).
$$

La prova conta le relazioni attribuendo a ciascuna un peso $2^{-j}$, giustificato dalla formula del bias; non assume indipendenza tra eventi. Per tutti gli $m$ qubit ne segue $\mathbb E\beta\le(2^m-1)/(2N)$. Quindi sotto una frazione fissa di $n$ campioni, il segnale medio è esponenzialmente piccolo anche concedendo una misura collettiva arbitraria. È coerente con la soglia già nota in letteratura; non rivendichiamo novità per questa osservazione.

## 5. X/Y: campioni pochi, decodifica costosa

Il limite $M\ge72\ln(2N/\eta)$ è confermato dalla dimostrazione di concentrazione riportata nella nota. Il decodificatore esaustivo resta esponenziale in $n=\log_2N$. Questo è il vero costo non risolto.

Il protocollo deve registrare sia la base X/Y sia l'esito. Parlare soltanto di bit con bias coseno perde il ruolo del seno e l'ambiguità tra $s$ e $-s$. Dopo la misura la coerenza originale è perduta, ma un decodificatore classico migliore migliorerebbe comunque l'algoritmo ibrido. Non è quindi dimostrato che ogni progresso debba necessariamente avvenire prima della misura.

## 6. Lean: cosa aggiunge e cosa non certifica

Il nome corretto è **Lean 4**. Abbiamo preparato un progetto compilabile con versioni fissate e un inventario delle proposizioni controllate. Esso formalizza il nucleo di somme finite di caratteri, la differenza dei kernel di parità e l'equivalenza con l'esistenza di un testimone con coefficienti $-1,0,1$.

Il file non formalizza il modello completo dei circuiti quantistici, il calcolo della norma traccia, Hoeffding, l'union bound o l'esecuzione Python. Questi elementi sono separatamente dimostrati o verificati. Non si può scrivere “Lean ha certificato tutto l'articolo”.

Una dimostrazione matematica ordinaria, completa e controllabile, è sufficiente come fondamento di un articolo. Lean aggiunge un controllo delle parti formalizzate; non dimostra la novità del risultato, la correttezza della traduzione fisica o una complessità che non compare nel teorema.

## 7. Riferimenti e direzione successiva

La cronologia arXiv di Brakerski–Kirshanova–Stehlé–Wen conferma la versione del **26 novembre 2026**. Per Cao–Eisert, la pubblicazione PRL del **23 febbraio 2026** e la revisione arXiv del marzo 2026 sono eventi distinti: una data non smentisce l'altra. La [scheda bibliografica](bibliography.md) contiene i collegamenti primari.

La domanda utile per il prossimo passo è: **riusciamo a realizzare una misura che sfrutti una quota significativa del bias disponibile, contando tutte le risorse necessarie?** Cercare soltanto una relazione corta non risponde a questa domanda. Il progetto fornisce ora una metrica, esempi verificabili e una base formale con cui valutare una proposta concreta. La superiorità quantistica e la riduzione dal problema 0–1 ILP generale rimangono obiettivi da dimostrare, non risultati di questo repository.
