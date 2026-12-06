# Relazioni modulari con segni: esperimento esatto

## Domanda misurata

Per etichette indipendenti uniformi `k_i` in `Z/(2^n Z)`, si cerca il supporto minimo di un vettore

\[
\delta\in\{-1,0,1\}^m,\qquad
\sum_i\delta_i k_i\equiv 2^{n-1}\pmod{2^n}.
\]

Il supporto è il numero di coefficienti non nulli. Se nessuna relazione esiste, il risultato è `no_relation`, non un limite inferiore dovuto a interruzione della ricerca.

## File

- `signed_relations.py`: algoritmo e procedura di verifica/riproduzione.
- `signed_relations_raw.csv`: tutte le 2.000 istanze, comprese etichette, supporto minimo, testimone e tempo del solver.
- `signed_relations_summary.json`: istogrammi, seed, versioni, piattaforma, durata e hash SHA256 del sorgente usato.
- `signed_relations_cdf.csv`: frequenze cumulative empiriche e maggiorazione teorica di unione per ogni supporto.

## Riproduzione

Richiede Python 3 e NumPy. Il calcolo registrato ha usato Python 3.12.16 e NumPy 2.3.5.

```bash
python signed_relations.py --seed 2026120601 --trials 100
```

Le impostazioni predefinite sono `n = 8, 12, 16, 20, 24` e `m = 12, 16, 20, 22`. Le etichette sono estratte con `numpy.random.default_rng`, generatore PCG64. I risultati combinatori sono riproducibili; i tempi dipendono dalla macchina.

Il programma rifiuta input non interi, etichette fuori da `[0,2^n)`, `n<1`, `n>62`, griglie con `m≤0`, `trials≤0` e seed negativi. Il limite superiore di `m` controlla la rappresentabilità degli indici ternari (`m≤78` su questa piattaforma a 64 bit); non significa che le griglie vicine a tale limite siano materialmente eseguibili. Il certificato della congruenza usa interi Python per evitare overflow nel prodotto scalare finale.

## Perché il solver è esatto

Si divide l'insieme delle variabili in due metà. Per ogni metà vengono enumerate **tutte** le assegnazioni in `{-1,0,1}`. Per ogni residuo si conserva un'assegnazione di peso minimo. Questo non elimina una soluzione migliore: a parità di residuo, un'assegnazione più pesante non può migliorare alcun accoppiamento con l'altra metà. Si cercano quindi tutti gli accoppiamenti di residui la cui somma vale il bersaglio, e si minimizza la somma dei pesi.

Il solver ricostruisce un testimone per ogni soluzione trovata e ne verifica sia il peso sia la congruenza. La complessità delle tabelle è esponenziale nel numero di etichette: circa `3^(m/2)` assegnazioni per metà, più l'ordinamento. Non è un algoritmo polinomiale per il problema generale.

Prima dell'esperimento vengono eseguiti 106 controlli: 100 istanze confrontate con enumerazione indipendente di tutte le `3^m` assegnazioni, e 6 esempi fissi. I controlli comprendono casi privi di relazione, etichette nulle e ripetute, e congruenze che richiedono più variabili.

## Risultati

Durata complessiva registrata nell'ultima esecuzione: **21,97 secondi**. Ogni riga rappresenta 100 istanze indipendenti. La mediana e l'intervallo sono calcolati **soltanto sulle istanze con una relazione**.

| n | m | Relazione trovata | Nessuna relazione | Supporto mediano, se esiste | Intervallo, se esiste |
|---:|---:|---:|---:|---:|---:|
| 8 | 12 | 100 | 0 | 3 | 1–4 |
| 8 | 16 | 100 | 0 | 2 | 1–3 |
| 8 | 20 | 100 | 0 | 2 | 1–3 |
| 8 | 22 | 100 | 0 | 2 | 1–3 |
| 12 | 12 | 100 | 0 | 4 | 2–6 |
| 12 | 16 | 100 | 0 | 4 | 1–5 |
| 12 | 20 | 100 | 0 | 3 | 2–4 |
| 12 | 22 | 100 | 0 | 3 | 2–4 |
| 16 | 12 | 100 | 0 | 6 | 2–9 |
| 16 | 16 | 100 | 0 | 5 | 2–6 |
| 16 | 20 | 100 | 0 | 5 | 3–6 |
| 16 | 22 | 100 | 0 | 4 | 2–5 |
| 20 | 12 | 20 | 80 | 8,5 | 4–10 |
| 20 | 16 | 100 | 0 | 7 | 4–9 |
| 20 | 20 | 100 | 0 | 6 | 4–7 |
| 20 | 22 | 100 | 0 | 6 | 4–7 |
| 24 | 12 | 1 | 99 | 8 | 8–8 |
| 24 | 16 | 71 | 29 | 10 | 6–14 |
| 24 | 20 | 100 | 0 | 8 | 4–10 |
| 24 | 22 | 100 | 0 | 7 | 4–9 |

Le mediane condizionate per impostazioni con molte istanze insolubili non descrivono una garanzia sull'insieme delle istanze. In particolare, la mediana 8 per `n=24,m=12` proviene da **una sola** istanza su 100.

## Confronto con il limite probabilistico

Per ogni vettore non nullo con coefficienti `-1,0,1`, la somma modulare è uniforme: almeno un coefficiente è `+1` oppure `-1`, invertibile modulo `2^n`. Inoltre `delta` e `-delta` individuano lo stesso evento, poiché il bersaglio `2^(n-1)` è il proprio opposto modulo `2^n`. Quindi

\[
\Pr[r_{\min}\le r]
\le
\min\!\left\{1,\frac1{2^n}\sum_{j=1}^{\min(r,m)}\binom mj2^{j-1}\right\}.
\]

Non occorre assumere indipendenza fra questi eventi. Il file CDF riporta questa maggiorazione e la frequenza empirica. Una frequenza empirica su 100 prove può superare la maggiorazione della **probabilità vera** a causa della fluttuazione statistica: non costituirebbe una confutazione del teorema.

## Interpretazione corretta

1. Aumentare il numero di etichette rende più frequenti relazioni e supporti piccoli.
2. Esistenza di una relazione, ricerca efficiente della relazione e costruzione di una misura quantistica efficace sono tre questioni diverse.
3. Il supporto minimo fornisce una condizione necessaria sul numero di qubit che devono entrare nel cono causale di una singola uscita, nel modello unitario a porte a due qubit. Non prova da solo che una misura con quella profondità abbia una probabilità di successo utile.
4. I dati fino a `n=24` non stabiliscono la strettezza asintotica del limite di profondità. Il solver qui impiegato è esponenziale in `m`.
5. Nessun circuito quantistico è stato simulato da questo esperimento: vengono studiate esattamente le relazioni combinatorie sulle etichette.

Per esempio, per `n=24,m=22`, il supporto mediano 7 implica soltanto una condizione necessaria di almeno `ceil(log2(7))=3` strati di porte a due qubit per una singola uscita. Non fornisce un circuito a tre strati, né una garanzia sulla sua accuratezza.

## Grafico riproducibile

```bash
python generate_figures.py
```

Il comando usa i due file di riepilogo JSON già presenti e produce `dcp_relations_parity.png` e `dcp_relations_parity.svg`. Il pannello A riporta la CDF del supporto minimo a `n=24`, mantenendo nel denominatore anche le istanze senza relazione. Il pannello B riporta la mediana della probabilità ottimale per `n=8,12,16`; le bande rappresentano il minimo e il massimo **osservati**, non intervalli di confidenza. `figures_metadata.json` registra Matplotlib 3.10.8 e gli hash di sorgente, dati e immagini.
