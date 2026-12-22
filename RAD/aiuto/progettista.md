# Il progettista di finestre

Il progettista ti fa costruire una finestra con il mouse. Non devi scrivere il codice dell'aspetto: PitStudio lo genera, e tu scrivi solo quello che succede quando l'utente fa qualcosa.

![Il progettista](immagini/progettista.png)

## Creare una finestra

*File → Nuova finestra (progettista)…* (o il pulsante nella barra). Scegli un nome (lettere, cifre e `_`, senza parole riservate). Si apre la scheda con tre colonne:

1. **Componenti** (palette): l'elenco di ciò che puoi inserire.
2. **La finestra**: l'area di disegno con la griglia.
3. **Proprietà**: le impostazioni del componente scelto (o della finestra, se non hai scelto niente).

## Inserire e muovere i componenti

- Scegli un componente nella palette e **clicca sulla finestra** per inserirlo (o fai doppio clic nella palette).
- **Trascina** un componente per spostarlo; usa le **otto maniglie** blu per ridimensionarlo. Anche la **finestra stessa** si ridimensiona: trascina le maniglie fuori dal suo bordo destro, dal bordo inferiore o dall'angolo. Con la griglia attiva si allinea a passi di 8 punti.
- **Maiusc+clic** aggiunge alla selezione; **Ctrl+A** seleziona tutto. Le **frecce** spostano di un punto (con Maiusc di dieci).
- **Ctrl+C / Ctrl+V**, **Ctrl+D** copiano e duplicano; **Canc** elimina; **Ctrl+Z / Ctrl+Y** annullano e ripetono.
- Il menu **Allinea** dispone più componenti: a sinistra, a destra, in alto, in basso, centrati, stessa larghezza o altezza, distribuiti in modo uniforme.

## I componenti

| Componente | Per cosa serve |
|---|---|
| **Pulsante** | un pulsante con evento *clic* |
| **Etichetta** | testo fisso, con allineamento |
| **CampoTesto** | una riga di testo (anche nascosta, per le password); evento *Invio*; con **Numero con frecce su/giù** diventa un campo numerico con frecce, rotella e limiti (vedi sotto) |
| **AreaTesto** | testo su più righe |
| **Elenco** | un elenco di voci; evento *selezione* |
| **CasellaSelezione** | una casella da spuntare |
| **PulsanteOpzione** | scelta tra più opzioni dello stesso *gruppo* |
| **Cursore** | un cursore con minimo, massimo e valore; evento *cambio* |
| **CasellaCombinata** | un menu a tendina |
| **BarraProgresso** | una barra di avanzamento |
| **Albero** | una tabella con colonne (anche gerarchica) |
| **Stampa** | stampa o salva in PDF il contenuto di una tabella, un elenco, un testo, un grafico, una tela o un'immagine (non si vede nel programma) |
| **Grafico** | un grafico a barre, a linee o a torta, con i dati scritti o presi da una tabella |
| **Tela** | un'area dove disegnare |
| **Riquadro** | un contenitore decorativo con bordo |
| **Immagine** | un'immagine presa dal progetto, con modo, rotazione, specchio, opacità e clic; anche trasparente |
| **Separatore** | una linea |

## Campo di testo con le frecce su/giù

Se il campo deve contenere un numero (una quantità, un'età, un prezzo), accendi **Numero con frecce su/giù** tra le proprietà del *CampoTesto*: compaiono le frecce, funzionano anche i tasti freccia e la rotella, e si aprono quattro righe:

- **Minimo** e **Massimo**: le frecce si fermano lì; se scrivi a mano un valore fuori limite, uscendo dal campo torna dentro (anche con la virgola: `3,5` diventa `3.5`);
- **Passo**: di quanto salta ogni freccia (anche `0.25`);
- **Cifre decimali**: da 0 a 8 (con 2, il campo mostra sempre `3.50`).

Il campo parte **vuoto** (o con il *Testo iniziale* che scegli) e resta vuoto se non ci scrivi niente: «nessun numero» è un valore valido. Se scrivi lettere, all'uscita torna l'ultimo numero valido. Il componente si usa come prima (`ottieni()`, `inserisci()`, `cancella()`, evento *Invio*, collegamento a un campo del database): il testo che ottieni è sempre testo, quindi per calcolare usa `float(campo.ottieni())`. Nel codice generato diventa un `CampoNumerico` (in Python esportato, uno `Spinbox` di tkinter).

## Le proprietà e gli eventi

I campi numerici (posizione, dimensioni, minimo, massimo, valore…) hanno le **freccette su/giù** (e rotella e tasti freccia) e restano dentro i **limiti naturali**: un componente non esce dalla finestra, il valore di un cursore sta tra il suo minimo e il suo massimo, la barra di avanzamento tra 0 e il suo massimo.

Per l'**albero** il pulsante **Modifica…** accanto a «Colonne» apre la finestra delle colonne: nome, **larghezza in pixel** e **allineamento** di ognuna, con aggiunta, rimozione e riordino.

Cambiando una proprietà (testo, colori, carattere, stato normale/disabilitato…) il componente si aggiorna subito. Il campo **Nome** è il nome con cui lo userai nel codice
(`se_stesso.pulsante1`).

Un campo **Evento** contiene il nome di una funzione. Scrivilo (o premi **⏎**: PitStudio propone `al_clic_pulsante1`) e PitStudio:
1. salva il disegno e rigenera la finestra;
2. aggiunge la funzione vuota nel file della logica;
3. ti porta alla funzione, pronta da riempire. Anche un **doppio clic** sul componente apre il suo gestore.

## I tre file di una finestra

| File | Contenuto | Si modifica? |
|---|---|---|
| `nome.form.json` | il disegno (componenti, posizioni, proprietà) | dal progettista |
| `nome_ui.pit` | il codice che costruisce la finestra | **no**: viene riscritto a ogni salvataggio |
| `nome.pit` | la tua logica: una classe che eredita la finestra e contiene i gestori | **sì**, è tuo |

Quando aggiungi un evento PitStudio aggiunge in `nome.pit` solo la funzione che manca e non tocca il resto. Per provare la finestra: **Prova** nella barra del progettista.

## Esempio

```pit
classe Saluto(SalutoUI):
    definisci __inizializza__(se_stesso, radice):
        se_stesso.costruisci_ui(radice)

    definisci al_clic_saluta(se_stesso, evento=Nessuno):
        nome = se_stesso.campoTesto1.ottieni()
        se_stesso.etichetta1.configura(testo=f"Ciao, {nome}!")
```

> **Nota:** la finestra usa posizioni assolute (in punti): è semplice e prevedibile. Se ti serve una finestra ridimensionabile con componenti che si adattano, scrivi il codice con `impacchetta`/`griglia` nel file della logica.

## Novità: menu, timer, schede, ancoraggio, altre finestre

**Menu.** Ci sono tre componenti: **BarraMenu** (la barra del sistema, si vede come una piccola etichetta gialla nel progettista), **MenuContestuale** (il tasto destro) e **MenuModerno** (disegnato nella finestra, verticale o orizzontale, con hamburger). Nelle proprietà premi **Modifica…**: un albero con voci e sotto-voci a qualsiasi profondità, e per ogni voce testo, gestore, scorciatoia, icona, spunta, opzione e altro. `Etichetta = nome_funzione` si traduce in un gestore (PitStudio crea la funzione nel file della logica), `@NomeFinestra` apre un'altra finestra del progetto. Tutti i dettagli in «Menu: barra, contestuale e moderno».

**Suggerimento, visibile, bloccato e eventi del mouse (ogni componente).** In fondo alle proprietà di ogni componente con un aspetto: *Suggerimento* è il fumetto che compare dopo mezzo secondo tenendo fermo il mouse (lo fa il modulo `comuni.pit`, che PitStudio mette nel progetto solo se serve); *Visibile* tolto, il componente non si vede nel programma (nel progettista si vede sempre; con `se_stesso.nome.posiziona(...)` si può farlo ricomparire, e in una griglia non si rimette al suo posto da solo); *Bloccato* impedisce di spostarlo e ridimensionarlo nel progettista per sbaglio (resta selezionabile, modificabile ed eliminabile; le maniglie diventano grigie). Gli eventi: *il mouse entra*, *il mouse esce*, *clic con il tasto destro* e *doppio clic*: come gli altri eventi, scegli il nome del gestore e PitStudio lo crea nel file della logica con `evento=Nessuno`.

**Immagine: modo, rotazione, specchio, opacità, clic.** Nell'ispettore, oltre al file: *Modo* (**adatta** in proporzione senza ingrandire, **riempi** in proporzione tagliando i bordi, **stira** deformandola, **originale** a misura vera e centrata, **mosaico** ripetuta), *Rotazione* in gradi in senso orario, *Specchio* (orizzontale, verticale, entrambi), *Opacità* da 0 a 100 e l'evento *clic*. Con il pulsante **◌** accanto a *Colore di sfondo* l'immagine diventa **trasparente** come un'etichetta: un PNG con parti trasparenti lascia vedere pulsanti, campi e altre immagini che ha sotto (quello che sta sotto deve stare prima nell'ordine: *Porta in secondo piano* / *in primo piano* dal tasto destro). Il clic su una parte trasparente passa al componente sotto, quello sulla parte colorata scatta l'evento dell'immagine. Si sposta dove vuoi, anche sopra altri componenti. Usa il modulo `trasparenza.pit` (`prepara_immagine`, `ImmagineTrasparente`), che PitStudio mette nel progetto.

**Etichetta, casella e opzione trasparenti.** Il pulsante **◌** accanto a *Colore di sfondo* di un'**Etichetta**, di una **Casella** o di un'**Opzione** la rende trasparente: lascia vedere quello che c'è sotto, cioè il colore della finestra o del riquadro, un'**Immagine** o un altro componente colorato che la copre in parte (conta l'ordine: quello che sta sotto deve essere stato disegnato prima). tkinter non ha componenti trasparenti: PitStudio mette un'etichetta speciale (modulo `trasparenza.pit`) che ci scrive sopra il testo. **Su Windows** (con Pillow, che PitStudio ha) fa una fotografia di quello che c'è davvero sotto, anche pulsanti e campi, e i clic sulla parte che copre passano al componente sotto; se sotto qualcosa cambia (hover, testo digitato) la fotografia non si aggiorna da sola: `aggiorna_sfondo()` la rifà. **Su Linux e macOS** ridisegna soltanto i colori e le immagini che ha sotto. Si usano come i componenti normali (`configura(testo=...)`, e per casella e opzione `select()`, `deselect()`, `toggle()`, `invoke()`, la variabile e il comando); casella e opzione rispondono ai clic e alla barra spaziatrice, l'etichetta lascia passare i clic. Le immagini senza colore prendono il colore di ciò che c'è dietro, ma non lasciano vedere altro.

**Icona in un pulsante.** Il **Pulsante** ha la proprietà *Icona*: scrivi il file oppure premi **☺** per sceglierla dalla galleria di icone di PitStudio (monocromatica o a colori; viene copiata in `risorse/icone`). *Posizione dell'icona* la mette a sinistra, a destra, sopra o sotto il testo, oppure da sola (*solo icona*). Sul tema scuro le icone monocromatiche passano da sole alla versione chiara. Nel programma l'icona si carica con il metodo `carica_icona` del codice generato.

**Dati.** I componenti **FonteDati** e **BarraNavigazione** e le proprietà *Fonte dati* e *Campo* dei campi, delle caselle, degli elenchi e degli alberi collegano la finestra a una tabella SQLite o MySQL: vedi «Dati nelle finestre».

**Timer.** Il componente **Timer** richiama un gestore a intervalli regolari (millisecondi). Può partire da solo; nel codice trovi `timer1_avvia()` e `timer1_ferma()`.

**Schede e riquadri con dentro altri componenti.** Scegli **Schede** (o **Riquadro**) dalla palette e disegnalo. Poi scegli un altro componente e **clicca dentro** la scheda (nella pagina visibile) o dentro il riquadro: il nuovo componente ci entra e le sue coordinate sono relative al contenitore. Le pagine si cambiano dalla proprietà *Pagine* (nomi separati da virgola). Eliminando un contenitore si eliminano anche i suoi componenti (l'annulla li rimette).

**Si aggancia ai bordi.** Ogni componente ha quattro caselle ◀ ▲ ▶ ▼: indicano da quali bordi della finestra resta a distanza fissa. Con ◀ e ▶ insieme si **allarga** quando si allarga la finestra, con ▲ e ▼ si **allunga**; solo ▶ o solo ▼ lo tiene attaccato a destra o in basso. La finestra deve essere *ridimensionabile*. (Dentro schede e riquadri l'ancoraggio non si usa.)

**Aprire un'altra finestra.** Un **Pulsante** ha la proprietà *Apre la finestra*: scegli una finestra del progetto e, al clic, si apre (con *come dialogo* blocca la principale finché non si chiude). Vale anche per le voci di menu con `@Finestra`.

**Ordine di tabulazione.** **⇅ Ordine…** nella barra del progettista cambia l'ordine dei componenti: è l'ordine in cui il tasto Tab passa da uno all'altro.


## Disposizione a griglia

Di solito i componenti stanno dove li metti (**libero**). Con la **griglia** invece ognuno sta in una *cella* (riga, colonna) e la finestra si adatta da sola quando la ridimensioni: i campi si allargano, le etichette restano della loro misura.

**Come si attiva.** Clic su uno spazio vuoto della finestra e scegli *Disposizione → griglia*; vale anche per un **Riquadro** e per le pagine di una **Schede** (proprietà *Disposizione dei componenti*). Passando a griglia, ogni componente va nella cella che corrisponde alla sua posizione; tornando a *libero* ogni componente tiene la posizione che aveva nella griglia.

**Colonne e righe.** Si scrivono come elenco di *pesi*: `0, 1` = due colonne, la prima della misura naturale (la più larga tra i suoi componenti), la seconda si allarga con la finestra. `1, 3` = due colonne che si dividono lo spazio in più nel rapporto 1 a 3. Le colonne e le righe che nessuno occupa e senza peso non prendono spazio. *Margine* e *Spazio tra le celle* sono in pixel.

**Un componente.** Nell'ispettore, al posto di X e Y, trovi *Riga*, *Colonna*, *Righe occupate*, *Colonne occupate* (un componente può occupare più celle) e *Allineamento* (riempie la cella, riempie in larghezza, a sinistra, al centro…). *Larghezza propria* e *Altezza propria* contano quando il componente non riempie la cella, e per stabilire la misura naturale di una colonna o di una riga.

**Con il mouse e la tastiera.** Trascinando un componente si evidenzia la cella di arrivo e, rilasciando, ci va. Oltre l'ultima riga o colonna si crea una riga o colonna nuova. Le frecce spostano di una cella. Un componente nuovo va nella cella sotto il puntatore, se è libera, altrimenti nella prima cella libera.

**Nel programma.** Il codice generato usa il file `griglia.pit` (che PitStudio mette nel progetto) e dispone i componenti con lo stesso calcolo del progettista: quello che vedi è quello che ottieni, anche ridimensionando la finestra. Le finestre già disegnate restano libere finché non scegli la griglia. Nell'esportazione in Python e nell'eseguibile la griglia funziona allo stesso modo.

## Disposizione in riga o in colonna

Oltre a «libero» e «griglia», la **Disposizione** di una finestra, di un Riquadro o di una pagina di Schede può essere **riga** (i componenti uno dopo l'altro, da sinistra a destra) o **colonna** (dall'alto in basso). Non si disegnano le celle: i componenti si mettono nell'ordine in cui compaiono, con il **Margine** e lo **Spazio** scelti. Per ogni componente l'ispettore mostra la **Posizione nella riga** (o colonna), **Si allarga** (prende lo spazio che avanza quando la finestra cambia misura) e l'**Allineamento**. Si cambia l'ordine trascinando il componente su un altro posto, con le frecce o con il numero della posizione. Passando da libero a riga/colonna i componenti si mettono in ordine secondo dove si trovano; passando a libero tengono la posizione che avevano.

## Area scorrevole

Un **Riquadro** può essere scorrevole: nell'ispettore metti **Scorrevole** a sì. Disegna il riquadro grande quanto tutto il contenuto (per esempio 300 × 600) e con **Larghezza visibile** e **Altezza visibile** scegli quanto se ne vede nel programma (per esempio 300 × 200; 0 = tutto). Nel progettista vedi e muovi tutti i componenti; nel programma si vede solo la parte visibile e il resto si raggiunge con le barre di scorrimento (compaiono solo se servono) o con la rotella del mouse (Maiusc + rotella per andare di lato). La disposizione dev'essere **libera**, non la griglia.

Da codice: `se_stesso.riquadro1.scorrimento.mostra(se_stesso.campo5)` porta un componente in vista, `.vai_a(x, y)` scorre a un punto, `.scorri_di(colonne, righe)` di qualche passo. PitStudio copia nel progetto `scorrevole.pit`.

## Stampa e PDF

Il componente **Stampa** (senza aspetto, come il Timer) stampa o salva in **PDF** il contenuto di un altro componente della finestra, senza librerie esterne: la tabella di un **Albero** (anche gerarchico), gli elementi di un **Elenco**, il testo di un'**AreaTesto** o di un'**Etichetta**, un **Grafico**, il disegno di una **Tela** (linee, rettangoli, ovali, poligoni, fette e testi, ridotto per entrare nella pagina) o un'**Immagine**. Nell'ispettore scegli:

- **Cosa stampare**: il componente della finestra;
- **Titolo** del documento, **Intestazione** di ogni pagina (in alto, con la data) e il **numero di pagina** in fondo («Pagina 2 di 5»);
- **Orientamento**: verticale o orizzontale (A4).

### Le impostazioni di stampa

Dall'ispettore (o da codice) si impostano tutte:

| Impostazione | Cosa fa |
|---|---|
| **Stampante** | quella da usare; vuoto = la predefinita del sistema (l'elenco delle stampanti installate si legge aprendo la lista) |
| **Copie** e **Fascicola** | quante copie; sulla stampa da Windows ogni copia è un lavoro intero, quindi esce già fascicolata |
| **Formato della carta** | A4, A3, A5, B5, Letter, Legal |
| **Orientamento** | verticale o orizzontale |
| **Margini** | in millimetri, su ogni lato (in alto e in basso mai meno di 24 punti: ci sono l'intestazione e il numero di pagina) |
| **Dimensione del testo** | in percentuale: 80 per far stare più righe, 150 per leggere meglio |
| **Pagine** | vuoto = tutte, oppure `1-3, 5, 7-` |
| **Fronte-retro** | solo fronte, lato lungo, lato corto |
| **Colore** | a colori o in bianco e nero (tutti i colori diventano grigi, anche nelle immagini) |
| **Qualità** | bozza, normale, alta (la usano i sistemi con CUPS: Linux e macOS) |

**La finestra di stampa.** Con **Mostra la finestra di stampa prima di stampare** acceso, `stampa()` apre una finestra con tutte queste impostazioni (e il numero di pagine che risulta), il pulsante **Preferenze…** per le impostazioni del driver della stampante (cassetti, qualità; su Windows) e i pulsanti **Anteprima**, **Salva come PDF…**, **Stampa** e **Annulla**. Da codice si apre quando vuoi con `se_stesso.stampa1.finestra_stampa()`. Con **Ricorda le impostazioni** le scelte dell'utente restano per la volta dopo.

Da codice:

    s = se_stesso.stampa1
    s.imposta(copie=2, formato="A3", orientamento="orizzontale", pagine="1-3", colore="bianco e nero")
    s.impostazioni.fronte_retro = "lato lungo"    # oppure si cambia direttamente l'attributo
    s.stampanti()                                 # i nomi delle stampanti installate
    s.stampante_predefinita()
    s.preferenze_stampante()                      # apre le preferenze del driver (Windows)
    s.finestra_stampa()                           # la finestra con tutte le impostazioni
    s.stampa(chiedi=False)                        # stampa subito, senza chiedere

**Come arrivano alla stampante.** Il formato, l'orientamento, i margini, la scala, le pagine scelte e il bianco e nero sono scritti nel PDF stesso. La stampante, le copie, il fronte-retro e la qualità li manda PitStudio al sistema: su Linux e macOS con `lp` (tutte le opzioni), su Windows al programma che apre i PDF con il comando di stampa su una stampante precisa; se quel programma non lo supporta (alcuni visualizzatori stampano solo sulla stampante predefinita), il PDF si apre e la stampa si finisce da lì.

Poi, per esempio nel gestore di un pulsante:

    se_stesso.stampa1.anteprima()      # apre il PDF nel programma predefinito: da lì si guarda, si salva e si stampa
    se_stesso.stampa1.salva_pdf()      # chiede dove salvarlo (o salva_pdf("clienti.pdf"))
    se_stesso.stampa1.stampa()         # lo manda alla stampante

Le tabelle lunghe vanno su più pagine con l'intestazione ripetuta, le celle troppo lunghe vanno a capo. In `stampa()` Windows usa il programma che apre i PDF; se non sa stampare il PDF viene aperto e si stampa da lì.

Per un documento fatto a mano (titoli, paragrafi, tabelle e grafici) usa direttamente il file `stampante.pit` che PitStudio mette nel progetto:

    da stampante importa Documento
    d = Documento(titolo="Clienti", intestazione="Studio Rossi")
    d.titolo("Elenco clienti")
    d.tabella(["Nome", "Città"], [["Anna", "Roma"], ["Marco", "Milano"]])
    d.grafico([("Gen", 12), ("Feb", 19)], tipo="barre", titolo="Vendite")
    d.salva("clienti.pdf")

Funziona anche nell'esportazione in Python e nell'eseguibile.

## Il grafico

Il componente **Grafico** disegna **barre** (anche **orizzontali**), **linee**, **torta** o **ciambella** senza librerie esterne, e si ridisegna da solo quando la finestra cambia misura. Nell'ispettore:

- **Tipo di grafico**, **Titolo**, **Mostra i valori**, **Colore** delle barre e della linea, **Sfondo** e **Colore del testo**;
- **Dati**: l'elenco `etichetta=valore` separato da virgole, per esempio `Gen=12, Feb=19, Mar=7` (i decimali con il punto: `15.5`);
- oppure **Fonte dati**: scegli una fonte dati della finestra, poi la **colonna delle etichette** e la **colonna dei valori** della tabella. Il grafico mostra tutti i record e si aggiorna quando i dati cambiano (nuovo record, modifica, eliminazione).

- **Più serie a confronto**: nei dati separa i valori con `;` (`Gen=12;10, Feb=19;14`) e scrivi i **Nomi delle serie** (`2025, 2026`). Con la fonte dati, aggiungi le **Altre colonne di valori**: una serie per colonna.
- **Unità** (`€`, `kg`, `%`), **titoli degli assi**; le migliaia si scrivono `12.500`. Le etichette che non stanno in riga si inclinano.
- **Mouse**: passando su una barra, un punto o una fetta compare il valore. Con **Evento: clic su una voce** il tuo metodo riceve `evento.etichetta`, `evento.valore` e `evento.serie`.
- Per salvare il disegno: `se_stesso.grafico1.salva_immagine("grafico.ps")` (PostScript); per il PDF usa il componente **Stampa**.

Nel codice si cambia con `se_stesso.grafico1.imposta_dati([("Gen", 12), ("Feb", 19)])`, `imposta_tipo("ciambella")` e `imposta_titolo("...")`. PitStudio mette nel progetto il file `grafico.pit`, che si usa anche in finestre scritte a mano e funziona anche nell'esportazione in Python e nell'eseguibile.

## Guide di allineamento

Quando trascini un componente (o più componenti selezionati) compaiono delle **linee rosa** appena un suo bordo o il suo centro coincide con quello di un altro componente dello stesso contenitore, o con i bordi e il centro del contenitore; a quel punto il componente si **aggancia**. Si spegne con la casella **Guide** della barra del progettista; tieni premuto **Alt** mentre trascini per non agganciare solo quella volta. Valgono nel modo libero: in un contenitore a griglia la posizione la decidono le celle.

Per allineare componenti già disposti usa **Allinea ▾** (sinistra, destra, centri, stessa larghezza o altezza, **Distribuisci** in orizzontale e in verticale in modo uniforme).

## Modelli di finestra

**File → Nuova finestra** chiede il nome e un **modello di partenza**:

- **Finestra vuota**: da disegnare come vuoi.
- **Accesso (utente e password)**: titolo, utente, password nascosta, messaggio, Annulla e Accedi. Il gestore `accedi` controlla che i campi siano pieni e saluta: il controllo vero delle credenziali lo scrivi tu.
- **Scheda anagrafica con database**: crea un database SQLite (`<nome>.db`, tabella `persone` con due righe d'esempio) e la maschera collegata, con ricerca, elenco, campi e pulsanti Nuovo, Salva, Elimina.
- **Impostazioni a schede**: due schede (Generale, Aspetto) con caselle, elenchi a scelta e cursore, e i pulsanti OK e Annulla in basso a destra.
- **Ricerca con elenco**: campo, pulsante Cerca, tabella dei risultati e contatore; il gestore `cerca` filtra un elenco d'esempio da sostituire con i tuoi dati.

Le finestre dei modelli sono già **a griglia**: si ridimensionano da sole. I componenti hanno nomi chiari (`campoUtente`, `pulsanteOk`…), e si cambia tutto nel progettista.

## La struttura (albero dei componenti)

Sotto la palette, il pannello **STRUTTURA** mostra la gerarchia della finestra: la finestra, i componenti, i riquadri con quello che contengono e le pagine di ogni scheda. Serve soprattutto quando un componente è coperto da un altro o sta dentro un riquadro: un clic sulla riga lo seleziona, e la selezione resta la stessa nella finestra e nell'albero (anche con Maiusc e Ctrl per più componenti). Doppio clic: vai al gestore dell'evento. Clic destro: lo stesso menu della finestra.

**Si può trascinare una riga**: rilasciata su un riquadro, su una pagina di schede o sulla riga della finestra, il componente passa in quel contenitore (la barra di stato dice dove finirà). Rilasciata su un componente normale, va nel contenitore di quel componente.

## Spostare un componente in un altro contenitore

Trascina il componente e rilascialo dove vuoi: se lo rilasci **dentro un riquadro** (o una pagina di schede) ci entra, se lo rilasci **fuori** torna nella finestra. Mentre trascini, la barra di stato scrive dove finirà («Rilascia per spostarlo dentro «riquadro1»»). Il componente resta dove lo hai rilasciato; se il contenitore è a griglia va nella cella sotto il puntatore (o nella prima cella libera). Un riquadro non può finire dentro se stesso né dentro i suoi componenti. **Annulla** rimette tutto com'era. Vale anche per più componenti selezionati insieme.

## Aspetto moderno

![La stessa finestra con l'aspetto classico e con i temi chiaro, scuro e verde](immagini/aspetto.png)

Le finestre di tkinter hanno un aspetto un po' datato. La proprietà **Aspetto** della finestra (clic su uno spazio vuoto per vederla) lo rinnova con un solo clic:

- **classico**: tkinter com'è;
- **chiaro**, **scuro**, **verde**, **viola**: colori coordinati, caratteri Segoe UI, campi con bordo sottile che si accende quando ci scrivi, pulsanti piatti che si scuriscono al passaggio del mouse, liste, tabelle, schede e barre di avanzamento dello stesso stile.

L'anteprima del progettista mostra subito il risultato. Nel programma vero i **colori e i caratteri che scegli a mano** su un componente hanno la precedenza sul tema (per esempio un pulsante rosso resta rosso).

PitStudio mette nel progetto il file `aspetto.pit` (se non c'è) e le finestre lo usano da sole; il programma chiede anche a Windows di non sfocare i testi sugli schermi ad alta risoluzione. Anche le maschere collegate ai dati e quasi tutti gli esempi della galleria usano l'aspetto moderno. L'aspetto resta quando esporti il progetto come Python o crei l'eseguibile.

Per una finestra scritta a mano basta:

```
da aspetto importa applica_aspetto, abilita_dpi

abilita_dpi()                       # prima di creare la finestra
radice = tk.Finestra()
applica_aspetto(radice, "scuro")    # prima di creare i componenti
```
