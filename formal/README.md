# Nucleo formale del criterio di parità DCP

Questo progetto contiene una dimostrazione effettivamente compilata in **Lean 4.19.0**, con **Mathlib v4.19.0** fissata al commit `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

La verifica riguarda identità esatte di analisi di Fourier finita e un criterio esistenziale di distinguibilità. Non costituisce una dimostrazione di vantaggio quantistico, di difficoltà computazionale o dell'esistenza di un nuovo algoritmo efficiente.

## Enunciato principale

Siano $N>0$, $h\in\mathbb Z_N$ con $h+h=0$, e $f:B\to\mathbb Z_N$, dove $B$ è finito e non vuoto. Sia

$$\chi(a)=\exp(2\pi i a/N).$$

Il file usa il carattere canonico `ZMod.stdAddChar` di Mathlib. Definiamo direttamente tramite somme di Fourier i due kernel

$$
K_\pm(x,y)=\frac1{N|B|}\sum_{s\in\mathbb Z_N}
[1\pm\chi(sh)]\chi(s(f(x)-f(y))).
$$

La dimostrazione formale stabilisce

$$
K_+(x,y)-K_-(x,y)=
\begin{cases}
2/|B| & \text{se } f(x)-f(y)=h,\\
0 & \text{altrimenti}.
\end{cases}
$$

Ne segue l'equivalenza esatta

$$K_+\ne K_-\iff\exists x,y\in B:\ f(x)-f(y)=h.$$

Quando $h\ne0$, è inoltre verificato che $\chi(sh)=(-1)^{\operatorname{val}(s)}$. Pertanto i pesi $1\pm\chi(sh)$ sono precisamente due volte gli indicatori della parità del rappresentante canonico. Le formule `evenKernel_eq_parity_sum` e `oddKernel_eq_parity_sum` rendono esplicito il collegamento alle somme condizionate sulla parità. L'identità `phase_outer` verifica il fattore di fase di ogni elemento del proiettore esterno.

Per il cubo booleano $B=\{0,1\}^r$ e

$$f(x)=\sum_j k_jx_j,$$

il risultato è ulteriormente specializzato e dimostrato in entrambe le direzioni:

$$
K_+\ne K_-\iff
\exists\delta\in\{-1,0,1\}^r:\quad
\sum_j\delta_jk_j=h\pmod N.
$$

Per la direzione verso il testimone si pone $\delta=x-y$. Per il viceversa, ogni vettore con coefficienti $-1,0,1$ viene costruito come differenza di due stringhe booleane. Le proprietà $q+q=0$ e $q\ne0$ in $\mathbb Z_{2q}$, per $q>0$, sono anch'esse verificate. Si può dunque usare $h=N/2$ nel caso di modulo pari.

**La parola “esiste” è essenziale.** Il teorema non fornisce un algoritmo classico efficiente per estrarre $\delta$ dalla descrizione di un circuito. Non consente di dedurre che ogni circuito distinguitore debba prima risolvere esplicitamente un subset sum nel proprio controllo classico.

## Cosa viene verificato

| Enunciato Lean | Contenuto |
| --- | --- |
| `phase_sum` | Ortogonalità esatta dei caratteri di $\mathbb Z_N$. |
| `phase_conj`, `phase_outer` | Coniugazione complessa e fattore di fase del prodotto esterno. |
| `spectral_peak` | Correlazione normalizzata uguale a 1 alla frequenza corretta e 0 altrove. |
| `phase_of_nonzero_involution` | Il carattere di un elemento non nullo di ordine due vale $-1$. |
| `phase_mul_involution` | Identità di parità $\chi(sh)=(-1)^{\operatorname{val}(s)}$. |
| `even_weight`, `odd_weight` | Identificazione dei pesi di parità con indicatori. |
| `evenKernel_eq_parity_sum`, `oddKernel_eq_parity_sum` | Espressione esplicita come somme di Fourier sui settori di parità. |
| `kernel_difference` | Formula esatta, elemento per elemento, della differenza dei kernel. |
| `kernels_ne_iff_relation` | Criterio esistenziale necessario e sufficiente per un generico insieme di frequenze. |
| `signedDifference_values`, `cubeFrequency_sub` | Costruzione del vettore firmato e identità sulla frequenza del cubo. |
| `signed_relation_of_cube_kernels_ne` | Necessità della relazione firmata. |
| `cube_kernels_ne_iff_signed_relation` | Equivalenza esatta con la relazione firmata sul cubo booleano. |
| `half_add_half`, `half_ne_zero` | Proprietà del semiperiodo in $\mathbb Z_{2q}$. |

## Limiti della formalizzazione

Le matrici sono rappresentate come funzioni `B → B → ℂ`; non viene usata una libreria di oggetti fisici “stato quantistico”. L'identità sulle loro entrate è verificata. Non sono formalizzati separatamente positività, traccia unitaria o un'interfaccia generale alle operazioni di misura.

Restano fuori da questo progetto:

- la rappresentazione completa del DCP e della preparazione degli stati;
- le probabilità di misura X/Y, il limite di Hoeffding e il relativo union bound;
- la norma di traccia e il teorema di Helstrom;
- il modello di circuito e la crescita del cono causale;
- il conteggio probabilistico delle relazioni e il limite asintotico sulla profondità;
- un algoritmo per trovare i testimoni, la sua complessità e qualsiasi separazione quantistica/classica;
- una rivendicazione di novità bibliografica.

L'eventuale uso del nucleo formale in una dimostrazione più ampia richiede di verificare le ipotesi e questi ulteriori passaggi. Un'identità corretta non certifica automaticamente tutte le conclusioni informali costruite attorno ad essa.

## Riprodurre la verifica

Prerequisiti: Git e `elan`/Lean. Il file `lean-toolchain` seleziona la versione esatta di Lean. Il manifest blocca anche le dipendenze transitive.

Dalla directory `formal`:

```bash
lake update
lake exe cache get Mathlib/Analysis/SpecialFunctions/Complex/CircleAddChar.lean Mathlib/Tactic.lean
lake build
lake env lean DCPParity.lean
```

Il secondo comando scarica gli oggetti compilati di Mathlib richiesti dal progetto. Senza cache, Lake può compilare le dipendenze, con un costo di tempo e memoria maggiore.

L'ultimo comando controlla nuovamente il file e stampa le dipendenze assiomatiche dei teoremi principali. La prima verifica in questo workspace ha usato il binario ufficiale Lean 4.19.0 e la stessa Mathlib; il comando esatto e l'output sono conservati in `verification.log`.

## Audit della prova

`DCPParity.lean` non introduce assiomi e non contiene prove ammesse. I comandi `#print axioms` dichiarano soltanto assiomi standard di Lean/Mathlib:

```text
propext, Classical.choice, Quot.sound
```

Non compare `sorryAx`. Le proprietà elementari del semiperiodo usano un sottoinsieme di questi assiomi. Questa è una prova controllata dal kernel nel quadro fondazionale standard di Lean; non una pretesa di dimostrazione priva di qualunque assioma.

`verification.log` riporta anche l'hash SHA-256 del sorgente controllato. Le directory di toolchain, Mathlib e `.lake` sono escluse dal materiale del progetto.
