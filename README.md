# CALIPER · versione di scorta

Copia di CALIPER (rilievi forestali da telefono) che funziona **anche senza campo**.
CALIPER vero e proprio vive dentro Claude: se si chiude l'app di Claude in bosco, senza rete non si riapre.
Questa copia, una volta aggiunta alla schermata Home, si apre sempre.

## Installazione sul telefono (una volta sola, con la rete)
1. Apri `https://pgafsrl.github.io/caliper-scorta/`.
2. iPhone: Safari → Condividi → **Aggiungi a Home**. Android: Chrome → menu ⋮ → **Installa app**.
3. Prova: modalità aereo, chiudi tutto, apri l'icona **CALIPER** dalla Home.

Usa sempre l'icona sulla Home, non la pagina nel browser: i dati delle due sono separati.

## Scambio dei dati con CALIPER
- **Prima di partire (facoltativo):** in CALIPER «Prepara per la scorta», qui «Importa da CALIPER»
  (lavori già iniziati, curve, provvigioni).
- **A fine giornata, con la rete:** qui «Esporta per CALIPER», in CALIPER «Importa dalla scorta».
  Se un'area c'è in tutti e due, vince la versione modificata per ultima.

I dati restano solo sul telefono finché non li importi in CALIPER: questo sito contiene solo il programma.

## Per aggiornare
`strumenti/build_scorta.py` rigenera `index.html` e `sw.js` dal file di CALIPER:
`python3 strumenti/build_scorta.py <index.html di CALIPER> .`
