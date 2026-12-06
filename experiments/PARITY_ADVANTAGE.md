# Informazione sulla parità: esistenza e intensità del segnale

Questo secondo esperimento è separato dalla ricerca del supporto minimo. Misura il **vantaggio ottimale informativo** nel distinguere un segreto uniforme pari da un segreto uniforme dispari, per etichette fissate.

## Formula valutata

Sia `c[u]` il numero di vettori binari `x` con `k·x = u mod N`, con `N=2^n`. Poniamo

$$
\beta(\mathbf k)=2^{-m}\sum_{u=0}^{N/2-1}\sqrt{c[u]c[u+N/2]}.
$$

La probabilità ottimale è

$$
P_{\rm opt}=\frac12+\beta(\mathbf k).
$$

La derivazione teorica usa la decomposizione in coppie di residui opposti e il limite di Helstrom. Il programma controlla inoltre la formula su 18 piccole istanze costruendo direttamente le matrici densità dei segreti pari e dispari e confrontando il risultato con un calcolo dei loro autovalori. Un diciannovesimo controllo usa l'esempio analitico riportato sotto.

## Come vengono calcolati i dati

I conteggi sono calcolati tramite programmazione dinamica:

$$
c_0[0]=1,\qquad
c_{j+1}[u]=c_j[u]+c_j[u-k_{j+1}].
$$

Tutti i conteggi sono interi esatti `int64`; nell'esperimento il totale non supera `2^24`. Le radici quadrate e la somma finale sono valutate in `float64`, quindi il valore di `beta` è numerico e non un certificato formale con aritmetica esatta.

I controlli su `n`, etichette, griglia, seed e numero di prove sono condivisi con il primo script. Inoltre il limite `m<63` viene verificato **prima** di allocare la tabella e avviare la DP, così che il totale `2^m` resti rappresentabile in `int64`. Il metadato `count_arithmetic` riporta il massimo `m` della griglia effettivamente richiesta, anche con argomenti personalizzati.

Il costo della DP è `O(m 2^n)` in tempo e `O(2^n)` in memoria: **il calcolo è esponenziale in n**. Il programma valuta la prestazione della misura ottimale, senza costruire un circuito efficiente che la realizzi.

## Riproduzione e file

```bash
python parity_advantage.py --seed 2026120602 --trials 20
```

- `parity_advantage.py`: script autonomo, che importa il solver locale `signed_relations.py`.
- `parity_advantage_raw.csv`: 300 istanze con etichette, bias e probabilità ottimale.
- `parity_advantage_summary.json`: metadati, risultati aggregati e esempio analitico.

Griglia: `n=8,12,16`; `m=8,12,16,20,24`; 20 prove per coppia. Durata registrata nell'ultima esecuzione: **0,828 secondi**. Il supporto minimo è calcolato anche in questa griglia per `m≤20`; per `m=24` viene marcato `not_computed`, senza confonderlo con assenza di relazione.

## Risultato illustrativo per n=16

| m | Prove | Prove con bias zero | Bias mediano | Probabilità ottimale mediana | Supporto minimo mediano, dove calcolato e se esiste |
|---:|---:|---:|---:|---:|---:|
| 8 | 20 | 20 | 0 | 0,500000 | Nessuna relazione |
| 12 | 20 | 0 | 0,033213 | 0,533213 | 6 |
| 16 | 20 | 0 | 0,306236 | 0,806236 | 5 |
| 20 | 20 | 0 | 0,493348 | 0,993348 | 4 |
| 24 | 20 | 0 | 0,499646 | 0,999646 | Non calcolato |

Queste sono frequenze e mediane su un campione finito, non garanzie asintotiche. Le etichette sono nuove rispetto alla prima griglia sperimentale; le mediane di supporto non devono coincidere esattamente fra esperimenti indipendenti.

## Un controesempio alla sufficienza della sola esistenza

Per `N=64` e

$$
\mathbf k=(1,2,4,8,17),
$$

la somma di tutte le etichette è 32, e il supporto minimo di una relazione con bersaglio 32 è 5. Le somme binarie possibili sono gli interi `0,…,15` e `17,…,32`, ognuno una sola volta. L'unica coppia di residui distante 32 è quindi `(0,32)`:

$$
\beta=\frac1{32},\qquad
P_{\rm opt}=\frac{17}{32}=0{,}53125.
$$

La relazione esiste, ma l'accuratezza ottimale su questo blocco è solo di poco superiore al caso. Questo rende concreta la distinzione tra:

1. esistenza di una relazione;
2. quantità di informazione utile;
3. costo per trovare la relazione;
4. costo per realizzare la misura.

La metrica `r_min` affronta soprattutto il primo punto. `beta` affronta il secondo; nessuna delle due, da sola, risolve il terzo o il quarto.
