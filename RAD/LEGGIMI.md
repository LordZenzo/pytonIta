# PitStudio — ambiente di sviluppo per pytonIta

PitStudio è scritto in pytonIta (file `.pit`) e gira con l'interprete `pitonit`. Avvio: doppio clic su `PitStudio.cmd`
(oppure `..\pitonit\installazione\pitonit.exe rad.pit [cartella-progetto]`).

## Cosa contiene
| Parte | Cosa fa |
|---|---|
| **Editor** | colori per parole chiave italiane, funzioni predefinite, stringhe, commenti; numeri di riga; rientro automatico; chiusura di parentesi e virgolette; Trova/Sostituisci (Ctrl+F); commenta (Ctrl+/); duplica/sposta riga; segnalazione degli errori di sintassi mentre scrivi |
| **Suggerimenti** | dopo 2 lettere (o Ctrl+Spazio): parole chiave, funzioni predefinite, nomi del file, moduli dopo `importa`/`da`, membri dopo il punto (`tk.` → `Finestra`, `Percorso.` → `leggi_testo`…), frammenti (`se`, `per`, `definisci`, `classe`, `prova`, `finestra`… + Tab) |
| **Progetti** | cartella con `progetto.rad.json`; modelli *console*, *finestra*, *libreria*, *vuoto*; albero con nuovo file/cartella, rinomina, elimina, file principale ★; progetti recenti; sessione (schede aperte) ripristinata |
| **Risorse** | immagini (zoom), JSON (testo + albero con modifica e validazione), CSV/TSV (tabella), file binari (esadecimale); "Aggiungi risorse…" le copia in `risorse/` |
| **Progettista** | palette di 15 componenti, trascinamento e ridimensionamento con maniglie, griglia, selezione multipla, allinea/distribuisci, annulla/ripeti, ispettore delle proprietà, eventi → gestori; genera `nome.form.json`, `nome_ui.pit` (rigenerato) e `nome.pit` (la tua logica: PitStudio aggiunge solo i gestori mancanti) |
| **Programmi a mattonelle** | secondo modo di programmare, stile Scratch: *Nuovo programma a mattonelle* (barra 🧱, File o menu dell'albero). Ogni **funzione** ha la sua finestra di lavoro (anche staccabile in una finestra separata: clic destro sulla scheda) e il **flusso principale** ha la sua; le funzioni create compaiono come mattonelle nella categoria *Funzioni* (come istruzione e come valore). Forme e colori per i comandi: cappello giallo (inizio), blocchi arancioni a C (se, per ogni, ripeti, mentre, prova…), istruzioni (variabili rosse, scrivi/chiedi verdi, funzioni magenta), valori a pillola e condizioni a esagono (operatori azzurri, testo verde acqua, liste viola). Variabili: mattonelle *imposta*, *cambia*, *variabile* con elenco dei nomi e «Nuova variabile…» (locale o globale). **Collegamenti staccabili e spostabili**: afferra una mattonella e portala via (con le seguenti; Alt = solo lei, un valore esce dal suo ingresso), lasciala vicino a un punto di aggancio (evidenziato in giallo) per ricollegarla; sulla tavolozza = cestino. Annulla/ripeti, zoom, codice pytonIta generato in tempo reale con avvisi (ingressi vuoti, pile non collegate), Esegui. File: `nome.mattonelle.json` + `nome.pit` generato. **Conversione inversa**: clic destro su un `.pit` nell'albero (o File → «Converti il file corrente in mattonelle…», o lo strumento AI `converti_in_mattonelle`) lo trasforma in un programma a mattonelle `nome_mattonelle` senza toccare l'originale: le funzioni diventano finestre di lavoro, il codice libero diventa il flusso principale, `chiama`/`scrivi`/`imposta`/`se`/`per ogni`/… diventano mattonelle; classi e costanti restano come *codice di modulo* («⚙ Modulo»), le parti senza equivalente restano mattonelle di testo («codice», «espressione»); i commenti sopra le istruzioni sono conservati. Provato su un modulo vero di 677 righe (30 funzioni, 818 mattonelle): i suoi 28 test passano sul codice rigenerato |
| **Esecuzione** | F5 esegue il file principale con pitonit; console con colori, input per il programma, link dagli errori alla riga; Maiusc+F5 ferma |
| **Assistente AI** | chat con Claude che *usa l'ambiente*: legge e scrive file, modifica il codice, controlla la sintassi, esegue i programmi, apre file, disegna finestre nel progettista, esplora le librerie italiane. Conferme configurabili prima di scrivere/eseguire |
| **Impostazioni** | tutto è configurabile (Strumenti → Impostazioni): editor, tema (scuro/chiaro + colori personalizzati), esecuzione, AI, scorciatoie. Salvate in `~\.rad\config.json` |

## Novità della 2.55

- **Funzioni e classi si chiudono su una riga sola:** triangolino accanto al numero di riga (▾ chiude, ▸ riapre) o tasto destro: *Chiudi / apri questa funzione*, *Chiudi tutte le funzioni*, *Apri tutto*. Il file non cambia; il blocco si riapre da solo quando ci arrivi con un errore, la ricerca o il debugger.

## Novità della 2.54

- **Progettista, componente Immagine:** modo (adatta, riempi, stira, originale, mosaico), rotazione, specchio, opacità ed evento clic. Con lo sfondo trasparente (◌) un PNG lascia vedere pulsanti, campi e altre immagini che ha sotto.
- **Ogni componente** ha suggerimento (fumetto), visibile, bloccato (nel progettista non si sposta per sbaglio) e gli eventi del mouse: entra, esce, tasto destro, doppio clic.
- **Barra degli strumenti:** ogni pulsante ha il suo fumetto e in «Personalizza barra» si sceglie l'icona di ogni pulsante.
- **I fumetti non restano più aperti** quando la finestra si sposta o perde il fuoco, né in PitStudio né nei programmi creati.

## Novità della 2.53

- **Un file con una riga lunghissima non blocca più PitStudio:** un JSON da mezzo mega su una sola riga piantava l'editor (la ricerca della parentesi compagna era lentissima). Ora è immediata.
- **JSON con un'estensione tutta loro** (per esempio `.casi`): se il contenuto è un JSON valido, si apre nel visualizzatore JSON con l'albero, non nell'editor di testo.

## Novità della 2.52

- **«Crea l'eseguibile» con la percentuale:** la barra mostra l'avanzamento (indicativo) e la fase in corso; è piena solo se la costruzione riesce, vuota se fallisce o la fermi. Dalla seconda volta la stima usa le durate misurate.
- **PyInstaller condiviso:** si installa una volta sola per tutti i progetti (in `~\.rad\costruzione\pyinstaller`); le librerie del progetto si reinstallano solo se `requirements.txt` cambia. Spariscono i WARNING di pip.

## Novità della 2.51

- **Chat dell'assistente:** nell'intestazione c'è la casella del **fornitore** (Claude, Gemini, DeepSeek, OpenAI, OpenRouter, Ollama), prima di quella del modello. La scelta si salva e resta alla riapertura.
- Il messaggio «inserisci la chiave API di Claude» è sostituito da una **striscia gialla** che dice a quale fornitore manca la chiave, apre le Impostazioni sulla pagina giusta e si aggiorna da sola.
- «⌨ Terminale Claude Code» compare solo col fornitore Claude. Lo stato in basso dice quando la chiave arriva da una variabile di sistema.

## Novità della 2.50

- **PitStudio anche per Python classico.** All'avvio (e in Impostazioni e in «Nuovo progetto») si sceglie fra pytonIta e Python; ogni progetto ricorda il suo linguaggio.
- In un progetto Python modelli, esempi, progettista delle finestre, mattonelle e assistente AI producono file `.py`. Non serve installare un altro Python.
- **File di progetto `Nome.pitprog`**: con un doppio clic il progetto si apre in PitStudio. Si apre anche il singolo file con «Modifica con PitStudio» (prima si apriva solo PitStudio, senza il file).
- Lezioni, quiz ed esercizi guidati restano per ora in pytonIta (in Python in una prossima versione).

## Novità della 2.46

- **Grafico**: più serie a confronto, valore al passaggio del mouse ed evento clic, barre orizzontali e ciambella, unità e titoli degli assi, etichette inclinate, salvataggio in PostScript.
- **Correzione (esportazione in Python ed eseguibili)**: un parametro chiamato `testo` (o come un'altra opzione) non lascia più `testo=` in italiano nei componenti, che faceva chiudere il programma con «unknown option "-testo"».

## Novità della 2.45

- **Campo di testo con le frecce su/giù.** Nel progettista il *CampoTesto* ha la proprietà **Numero con frecce su/giù**: accesa, il campo diventa numerico con frecce, tasti freccia e rotella, e compaiono **Minimo**, **Massimo**, **Passo** e **Cifre decimali**. Le frecce si fermano ai limiti; un valore scritto a mano fuori limite, uscendo dal campo, torna dentro (la virgola è accettata); con delle lettere torna l'ultimo numero valido; il campo parte vuoto. Nel codice generato è un `CampoNumerico` (uno `Spinbox` in Python esportato); `ottieni()` restituisce sempre testo. Funziona anche dentro riquadri e schede.

## Novità della 2.44

- **File cambiati da un altro programma.** Se un altro editor, `git`, uno script o Claude Code cambia o cancella un file aperto, PitStudio se ne accorge entro un paio di secondi (guarda data e dimensione). Senza modifiche tue non salvate il file si rilegge da solo, con una striscia sottile sopra l'editor e una riga nella barra di stato. Con modifiche non salvate **non si tocca niente**: la striscia offre *Ricarica dal disco*, *Tieni la mia versione* e *Confronta* (le due versioni affiancate). Finché il conflitto resta, il salvataggio automatico e *Salva tutto* saltano il file e *Salva* chiede conferma. File cancellati o spostati: la scheda resta aperta e lo dice. Si spegne in Impostazioni → Editor.

## Novità della 2.43

- **`server_web` adatto al web pubblico.** `app.avvia_produzione()` serve il sito con **waitress** (ora incluso in PitStudio, Windows e Linux), dopo un **controllo prima di pubblicare** (`app.controlla_produzione()`: chiave, host, CSRF, cookie, limiti… con la correzione per ogni voce). Modalità produzione (`configura(produzione=Vero)`): gli errori mostrano un **codice** invece dei dettagli, `/docs` si spegne, HSTS su HTTPS. **Dietro un proxy**: `proxy_fidato` legge `X-Forwarded-*`; `host_ammessi`, `forza_https`, `csp`, `cors`. **Limiti**: `@app.limita(5, 60)`, `limite_globale`, blocco degli accessi (`accesso_fallito` / `accesso_bloccato`). **File statici veri**: a pezzi, `ETag` e 304, `Range`, gzip, `invia_file` e `invia_da_cartella`; i file nascosti non si servono. **Operatività**: registri su file con rotazione e codice della richiesta, `/salute`, `configura_da_ambiente` (variabili e `.env`), arresto pulito con SIGTERM. Il server integrato ha timeout, limite di connessioni (503) e rifiuta il trasferimento a pezzi.
- **Progetto → Prepara per la pubblicazione (sito web)…**: scrive la cartella `pubblicazione/` con `Dockerfile`, `docker-compose.yml` con **Caddy** (HTTPS automatico), `Caddyfile`, un `.env` con una chiave segreta casuale (mai sovrascritto), `sito.service` per systemd, `avvio_produzione.py` e le istruzioni passo passo. Provato avviando davvero il sito preparato con waitress; Docker e Caddy non sono stati provati.
- Il modello **Sito web o API** ha `/salute` e legge la cartella dei dati da `SITO_CARTELLA_DATI`. Nuova **lezione 29** «Pubblicare un sito» con quiz ed esercizi.

## Novità della 2.42

- **Gli eseguibili si costruiscono con l'interprete di PitStudio: non serve più installare Python.** *Crea l'eseguibile* usa pitonit (con il suo `pip`) per installare PyInstaller e le librerie del progetto; chi vuole può ancora scegliere *il Python 3 installato sul computer* dal nuovo menu «Costruisci con». Provato costruendo programmi con tkinter, numpy, SQLite e FastAPI.
- **Gli errori dei programmi costruiti restano registrati.** Ogni eseguibile parte da un piccolo avvio che scrive gli errori non gestiti (anche nei fili e nei pulsanti delle finestre) in `errori.log`, con data, versione e traceback, e nei programmi senza finestra nera mostra un avviso invece di chiudersi in silenzio. Non cambia il comportamento del programma; `sys.exit(codice)` resta un'uscita normale. Guida: «Creare un eseguibile».
- **La costruzione vera di un eseguibile fa parte della verifica di rilascio**: `verifica_tutto.py` costruisce due eseguibili (interprete di PitStudio e Python del computer), li avvia e controlla anche il registro degli errori (`--senza-exe` per saltare).
- **`server_web` diventa un piccolo framework**: parametri con tipo e modelli di dati con errori 422 (come FastAPI), gruppi di rotte, **sessioni firmate**, **accesso con password cifrate** (`cifra_password`, `@richiede_accesso`, ruoli), **protezione CSRF**, intestazioni di sicurezza, **modelli di pagina** con cicli, condizioni, `estende`/`includi` e filtri (sicuri: le espressioni sono controllate), **file inviati** con i moduli, **documentazione automatica** (`/docs` e `/openapi.json`), funzioni asincrone, avvio e chiusura, HTTPS, e per la produzione **WSGI** (`waitress.serve(app)`) e **ASGI** (`uvicorn.run(app.asgi)`). `app.cliente()` è un browser finto per provare accessi e sessioni nei test.
- **`fastapi_it`: FastAPI con i nomi italiani** (richiede i pacchetti `fastapi` e `uvicorn`, da installare dal pannello Pacchetti): rotte, `Modello` (pydantic), `ErroreWeb`, gruppi, file, dipendenze; documentazione Swagger automatica; un'applicazione `server_web` si può montare dentro (`app.monta`) e viceversa servire con uvicorn.
- Il modello di progetto **Sito web o API** usa i modelli di dati, il gruppo `/api` e la documentazione in `/docs`.
- **Due lezioni nuove** (27 «Un'API come i professionisti», 28 «Accessi e sicurezza») con quiz ed esercizi, e le guide «Siti web e API con server_web» (riscritta) e «FastAPI in italiano».

## Novità della 2.41

- **Il web con pytonIta: `server_web`.** Un modulo nuovo per creare un server web con poche righe: rotte con pezzi variabili (`/utente/<nome>`, `/articolo/<n:numero>`), risposte in HTML o JSON, moduli (`richiesta.form`) e dati JSON (`richiesta.json`), cookie, file statici, pagine con segnaposti rese innocue (`pagina`, `carica_pagina`), pagine d'errore tue, filtri prima di ogni richiesta. `app.simula(...)` prova le rotte senza rete (utile per i test). Il server ascolta solo su 127.0.0.1; un errore nel programma dà 500 e il server continua. Guida: «Siti web e API con server_web».
- **Nuovo progetto → «Sito web o API (server)»**: un sito completo da guardare e cambiare (pagina, API di note con SQLite, stili e script).
- **L'indirizzo di un sito nella console è un link**: un clic lo apre nel browser; *Esegui → Apri il sito nel browser* apre l'ultimo indirizzo scritto dal programma.
- **Due lezioni nuove** (25 «Il web: il tuo primo server», 26 «Un sito con i dati») con quiz ed esercizi, e due esempi nella galleria (categoria «Web»): *Il mio primo sito* e *Libro degli ospiti*.
- Il modulo si esporta in Python come `suono`, `multimedia`, `ffmpeg` e `lettore`: viene copiato accanto al programma.

## Novità della 2.40

- **Verifica di compatibilità Windows / Linux** (*Esegui → Verifica compatibilità Windows / Linux…*): sceglie il sistema di arrivo e controlla ogni file `.pit` e `.py` del progetto senza eseguirlo. Segnala i moduli e le funzioni di un solo sistema (`winreg`, `os.startfile`, `ctypes.windll`, `os.fork`...), i comandi di shell (`cls`, `taskkill`, `ls`, `sudo`...), i percorsi scritti a mano (`C:\...`, `/home/...`), le opzioni delle finestre e i moduli di PitStudio solo-Windows; per ogni voce c'è il suggerimento per rimediare e un doppio clic apre il file alla riga. Il codice dentro `se sys.platform == "win32":` (anche negato, o con ritorno anticipato) non si segnala; dentro `prova … eccetto` è solo una nota.
- **Prova su Linux** (*Esegui → Prova su Linux (WSL)*): esegue il programma nel Linux di Windows con l'interprete pitonit di Linux e mostra l'output nella console, con i link agli errori. Le finestre grafiche compaiono sul desktop di Windows grazie a WSLg.
- **Linux di Windows: stato e guida** (*Esegui → Linux di Windows: stato e guida…*): controlla se ci sono WSL, una distribuzione e pytonIta dentro Linux; se manca qualcosa mostra i comandi da copiare (`wsl --install -d Ubuntu`, gli strumenti per compilare, `installa.sh`). Non installa nulla da solo.
- **Eseguire un programma apre la console se è chiusa** (dalla 2.39 la console parte chiusa e l'esecuzione non la apriva).
- Guida nuova: «Compatibilità Windows / Linux e «Prova su Linux»».

## Novità della 2.39

- **Schede di PitStudio: una finestra con le schede, oppure una finestra per scheda.** Si sceglie da *Visualizza → Ogni scheda in una finestra separata* o *Impostazioni → Finestre*; ogni file (editor, disegno di finestra, visore, database) si apre nella sua finestra, con la barra dei menu di PitStudio, le scorciatoie, il titolo col pallino delle modifiche e la posizione ricordata. *Stacca in una finestra* (tasto destro sulla linguetta) e *Riporta nella finestra principale* spostano una scheda; si possono mescolare schede e finestre.
- **Console e assistente partono chiusi**: si aprono dai pulsanti della barra o da *Visualizza*.
- **Ubuntu recente (Wayland): «Nuovo progetto» non creava il progetto.** I dialoghi di PitStudio bloccavano le altre finestre prima che fossero visibili (`grab failed: window not viewable`) e il dialogo restava aperto senza risultato; ora aspettano che compaiano e, se non ci riescono, restano aperti senza bloccare, senza errore.
- **Esportazione in Python con i moduli trasparenza e menu**: parametri con nomi come `testo`, `stato` o `comando` nei moduli del progetto facevano non convertire le stesse opzioni nelle altre chiamate (`TclError: unknown option "-testo"`); i moduli di PitStudio non li usano più.

## Novità della 2.38

- **Menu rifatti.** La barra dei menu ha ora sotto-menu a **qualsiasi profondità**, voci con **scorciatoia da tastiera**, **icona**, **spunta** e **opzioni** (una per gruppo), voci spente e `@Finestra`. Le voci si scrivono in **JSON con più valori per voce** e si modificano in un **editor ad albero** (ma si può anche scrivere il JSON a mano); i menu scritti a rientri dei progetti vecchi si aprono come prima. Nuovi componenti: **MenuContestuale** (il tasto destro su un componente o sulla finestra) e **MenuModerno**, disegnato nella finestra, **verticale o orizzontale**, con **hamburger** (esteso, solo icone, chiuso), sotto-menu a fisarmonica o a cascata, **riduzione automatica** sotto una certa larghezza, ricerca dei comandi, tastiera e scorrimento. Il tutto usa il modulo `menu_moderno.pit`, che PitStudio mette nel progetto (e che l'esportazione in Python converte). Guida: «Menu: barra, contestuale e moderno».
- **Colori di sfondo sistemati**: campi, aree di testo, elenchi, caselle, opzioni, cursori, immagini, caselle combinate e barre di avanzamento mostrano ora nell'anteprima e nel programma lo stesso sfondo e lo stesso colore del testo scelti (prima molti li ignoravano). Etichette, caselle, opzioni e immagini senza colore prendono il colore di ciò che c'è dietro (la finestra o il riquadro), così non compare un rettangolo grigio su una finestra colorata. Inoltre **Etichetta, Casella e Opzione** possono essere davvero **trasparenti** (pulsante **◌** accanto al colore): lascia vedere quello che c'è sotto, cioè il colore della finestra o di un riquadro, un'immagine o un altro componente colorato; usa il nuovo modulo `trasparenza.pit`.
- **Icona nei pulsanti**: il Pulsante ha le proprietà *Icona* (file o galleria) e *Posizione dell'icona* (sinistra, destra, sopra, sotto, solo icona); sul tema scuro usa da sola la versione chiara.
- **Galleria di icone di PitStudio**: 146 icone originali, **monocromatiche (scure e chiare) e a colori** (una scelta *Stile* nella finestra) con ricerca e categorie, da scegliere per le voci di menu (*Galleria…*) e per il componente Immagine; riusabile dai programmi con `rad.galleria_icone`. Il menu moderno ha il **rientro delle sotto-voci** configurabile e le sotto-voci di ogni livello si distinguono ora davvero; il clic e il trascinamento sul menu moderno nel progettista funzionano anche sulle sue voci.
- **Audio e video su Linux e macOS.** I messaggi e le finestre dei moduli `ffmpeg`, `multimedia`, `lettore` e `suono` ora spiegano come installare ffmpeg e VLC con il gestore di pacchetti del sistema (apt, dnf, pacman, brew) invece di rimandare a winget; il download automatico di ffmpeg e il pulsante «Installa VLC» restano solo per Windows. Il clic sul video del lettore ha un meccanismo anche per X11 (non ancora provato con VLC vero). Provato su Ubuntu 24.10 in una macchina virtuale, senza ffmpeg né VLC.
- **`suono` su Linux**: il lettore di sistema non scrive più messaggi a video e un errore chiaro dice quando manca la scheda audio.
- **Comandi da copiare per installare ffmpeg, VLC e mpv** (Linux e macOS): le finestre *ffmpeg* e *Lettore* mostrano i comandi `sudo ...` giusti per la tua distribuzione (apt, dnf, pacman, zypper, brew) in campi selezionabili con il pulsante **Copia**; per ffmpeg ci sono la versione *Completo* e quella *Essenziale* (su Ubuntu 24.10 sono uguali: la distribuzione offre una sola build). `multimedia.comandi_installazione("ffmpeg"|"vlc"|"mpv")` li dà anche ai programmi, e i messaggi di errore li riportano.
- **I moduli multimediali nel pannello Librerie e nel completamento di `importa` anche su Linux e macOS**, dove l'interprete li ignorava.

## Novità della 2.37

- **Pannello Librerie: la versione accanto al nome.** Ogni libreria mostra la sua versione tra parentesi, per esempio `ffmpeg (1.0)`; se online ce n'è una più recente, `(1.1 → 1.2)`. Le versioni incluse nell'installazione stanno in `RAD/rad/versioni_librerie.json` (lo scrive `librerie/costruisci_indice.py`) e quelle scaricate dal pannello vengono ricordate in `~/.rad/librerie/versioni.json`.
- **I moduli multimediali nel pannello e nel completamento.** `suono`, `multimedia`, `ffmpeg` e `lettore` (scritti a mano, non alias di una libreria) ora compaiono nel pannello Librerie, nella categoria nuova **Audio e video**, e nel completamento di `importa`; sono anche nell'indice online (versione 1.0) e si aggiornano come le altre librerie. In 2.36 mancavano.
- **Galleria di esempi** anche nel menu **File**, oltre a Aiuto e alla schermata iniziale.
- **Errori chiari**: `ffmpeg` dice quando la cartella di destinazione non esiste.
- **Scrittura prudente dei file.** Per impostazione predefinita le librerie `ffmpeg` e `multimedia` non sostituiscono un file di uscita che esiste già (errore chiaro, il file resta com'era) e non lasciano mai che l'uscita sia lo stesso file dell'ingresso, comunque venga scritto il percorso. Per sostituire: `.sovrascrivi()`, `salva(..., sovrascrivi=Vero)`, `sovrascrivi=Vero` nelle ricette e in `multimedia`, o `ffmpeg.sovrascrivi_per_impostazione = True`. Un errore dice anche se la cartella di destinazione non esiste. **Cambia il comportamento della 2.36**, che sostituiva senza chiedere.
- **ffmpeg: due versioni a scelta.** La finestra *Strumenti → ffmpeg: audio e video…* e `multimedia.scarica_ffmpeg(variante=...)` permettono di scaricare la versione **essenziale** (circa 115 MB, da gyan.dev) o la **completa** (circa 200 MB, l'ultima versione stabile compilata da BtbN, con più librerie). Quella scelta sostituisce la precedente; `multimedia.variante_installata()` dice quale è installata. Se ffmpeg è già nel `PATH`, PitStudio usa quello e la finestra lo dice.

## Novità della 2.36

- **Il modulo `suono`**: suona i file `.wav` (`suono.riproduci`, in sottofondo con `attendi=Falso`, `suono.ferma`), fa dei beep, crea toni e melodie da note scritte a parole (`suono.suona([("do4", 1), ("mi4", 1)])`, `suono.crea_melodia`) e dice la durata di un file. Su Windows usa `winsound`. È scritto a mano, non è un alias: se esporti il progetto come Python, `suono.py` viene copiato accanto al programma.
- **Il modulo `multimedia` e ffmpeg**: converte, taglia, estrae l'audio, salva un fotogramma, riduce i video e dice cosa c'è dentro un file (`multimedia.info`), tutto con ffmpeg e con una barra di avanzamento facoltativa. ffmpeg non è incluso: **Strumenti → ffmpeg: audio e video…** lo cerca e, solo con il tuo consenso, lo scarica (circa 115 MB, con controllo SHA-256) in `~/.rad/ffmpeg`. Con ffmpeg `suono` suona anche mp3 e ogg.
- **La libreria `ffmpeg`**: avvolge ffmpeg e ffprobe (senza includerli) e ne espone tutto in italiano. Un comando si costruisce a catena (`ffmpeg.apri("a.mp4").ridimensiona(larghezza=640).velocita(2).salva("b.mp4")`), con un metodo per ogni opzione (`codec_video`, `qualita`, `bitrate_audio`, …) e per 34 filtri; qualunque altro filtro o opzione si raggiunge con `.video.nome(...)`, `.audio.nome(...)`, `.opzione(...)`, `.filtro_complesso(...)` ed `esegui_argomenti(...)`. Ci sono la sonda (`ffmpeg.sonda`), l'avanzamento, i processi in sottofondo che si possono fermare, i cataloghi di filtri, codec, formati e pixel letti dalla build installata (con le opzioni di ogni filtro) e 20 ricette (GIF, concatena, taglia, filigrana, silenzi, miniature, …). Pagina «ffmpeg: audio e video» nella guida.
- **Strumenti → Esplora ffmpeg… e Informazioni su un file audio o video…**: il primo sfoglia filtri, codec, formati e altro della build di ffmpeg installata (con le opzioni di ciascuno e un esempio di codice da copiare); il secondo mostra cosa c'è dentro un file (flussi, tag, capitoli, miniatura o forma d'onda).
- **Il modulo `lettore` e Strumenti → Lettore audio e video…**: riproduce audio e video comandando VLC (senza includerlo, via `ctypes`), con gli stessi comandi pensati per tutti i motori: `apri`, `pausa`, `posizione`, `volume`, `velocita`, tracce audio e sottotitoli, istantanee, eventi e `attendi_fine`. Il video si disegna dentro una finestra tkinter (i clic sul video arrivano a tkinter: clic = pausa, doppio clic = schermo intero, rotella = volume) e `PannelloLettore` è un riquadro completo coi controlli. Il motore si sceglie (`Lettore(motore=…)`, `imposta_motore_predefinito`, o dal menu della finestra); mpv è previsto come alternativa e per ora compare come «in arrivo». Se VLC manca, installazione guidata con winget solo dopo conferma.
- **Esempio nuovo nella galleria**: «Suoni e melodie» (Fra Martino, la scala di do, un beep, il salvataggio in `.wav`). Gli esempi sono 12.
- **Guida**: nella pagina delle librerie c'è la sezione «Il modulo suono». Immagini di «Conversione» e «Aspetto» rifatte senza dati personali.

## Novità della 2.35

- **Il percorso di lezioni passa da 16 a 24.** Otto lezioni nuove, prima del progetto finale (che diventa la lezione 24): tuple e insiemi; comprehension, `lambda` e ricorsione; generatori e iteratori; gli oggetti più a fondo (metodi speciali, attributi di classe, composizione); i database con SQLite; provare il proprio codice (`asserisci`, `test_unitari`); moduli e pacchetti; programmare a mattonelle.
- **Quiz**: 48 domande nuove (8 lezioni da 6 domande, 25 del tipo «Che cosa stampa?» con il codice eseguito e verificato). Ogni errore ha il suo indizio.
- **Esercizi guidati**: da 13 a 23, con prove automatiche (insiemi, comprehension, ricorsione, generatore, classe che eredita, metodi speciali, SQLite, test).
- **Attenzione**: il «Progetto finale» passa dal numero 16 al 24; i progressi salvati con il vecchio numero 16 restano legati alla lezione 16 (Tuple e insiemi).

## Novità della 2.34

- **I moduli di PitStudio nei progetti hanno una versione** (aspetto, fonte_dati, griglia, grafico, scorrevole, stampante). Nel pannello Progetto compare accanto al nome: «stampante.pit (ver 2)»; se c'è una versione più nuova «(ver 1 → 2)», se l'hai modificato a mano «(ver 2, modificato)».
- **Controllo all'apertura del progetto**: se un modulo è più vecchio di quello di PitStudio ti avvisa e propone di prendere l'ultima versione (la vecchia resta come `.bak`). «No» ricorda la scelta fino alla prossima versione; dal menu Progetto → «Aggiorna i moduli di PitStudio del progetto…» si può fare quando vuoi. Un modulo modificato a mano o più recente non si tocca mai da solo.
- **Salvando una finestra** i moduli si rinnovano con le stesse regole (prima aspetto.pit non si aggiornava mai e gli altri si sovrascrivevano anche se modificati a mano).
- **La stampante si sceglie una volta sola**: se la finestra di stampa di PitStudio ha già chiesto, il ripiego per Windows stampa subito, senza la seconda finestra di Windows.
- Per chi modifica i moduli in `modelli_codice`: alza `VERSIONE_MODULO` e lancia `pitonit -m rad.moduli_modelli --registra` dalla cartella RAD (un test controlla che non si dimentichi).

## Novità della 2.33

- **Avviso per le funzioni definite due volte** nello stesso ambito (per esempio due «al_clic_stampa» nella stessa classe): la seconda cancella la prima e il pulsante sembra non fare niente. Ora il controllo lo segnala, con la riga dell'altra definizione.

## Novità della 2.32

- **Stampa su Windows quando il programma dei PDF non sa stampare** (ONLYOFFICE e altri lettori senza il comando «print»): prima il PDF si apriva e non succedeva altro. Ora Windows disegna le pagine e si apre la finestra di stampa del sistema, già con stampante, copie e fronte-retro scelti.

## Novità della 2.31

- **`ordinato_di`, `massimo_di`, `minimo_di`, `somma_di` accettano di nuovo le opzioni in italiano** (`chiave=`, `inverso=`, `predefinito=`, `inizio=`): dopo il cambio dei nomi della 1.51 la tabella non li riconosceva più e la guida prometteva qualcosa che non funzionava.
- **`asincronia.pausa(...)`**, come `tempo.pausa(...)` (`aspetta` resta valido).
- Lo strumento che prova gli esempi delle lezioni (`lezioni.py --verifica`) riconosce `leggi_tastiera` e fa parte della verifica completa: 131 esempi, 0 problemi.

## Novità della 2.30

- **Debug: il valore per intero.** Un clic sul valore di una variabile o di una espressione osservata apre la finestra «Valore di …» con il valore completo: liste e dizionari su più righe con i rientri, i testi com'è (con gli a capo veri), tipo e numero di elementi, «Copia tutto». La finestra resta aperta e si aggiorna a ogni passo; si chiude da sola alla fine del debug. Il doppio clic sul 👁 funziona come prima. I valori molto grandi (oltre 200.000 caratteri) si accorciano con una nota. Una struttura che contiene se stessa non mostra più l'indirizzo interno: dice a quale oggetto torna, con il nome della variabile o il percorso (`<torna a «a»>`, `«b[0]»`). Le strutture enormi, o con moltissimi elementi ripetuti (per esempio `x = [x, x]` annidato 40 volte, che scritto per intero avrebbe 2**40 elementi), si mostrano in sintesi: prima il debugger si bloccava a scriverle (anche la tabella delle variabili e il disegno della memoria).

## Novità della 2.29

- **Memoria del debugger riprogettata per capirci qualcosa.** (1) Ogni scatola dice di chi è: il nome della variabile (anche più nomi: «a, b») oppure il percorso (`a[2]`, `c['x']`, `persona.indirizzo`). (2) Le frecce vanno solo da sinistra a destra, ognuna con il colore del suo punto di partenza; i rimandi a un oggetto già disegnato (anche cicli) non hanno più una freccia che si intreccia: sulla riga c'è scritto «↩ nome». (3) Una legenda sotto il disegno spiega i simboli. (4) Correzione: una lista raggiunta per prima passando da altri oggetti restava vuota e «troncata» anche quando era una variabile; ora gli oggetti si riempiono dal più vicino ai nomi.

## Novità della 2.28

- **La chat dell'assistente è del progetto.** Cambiando progetto la chat si rinnova da sola (contatori di token e costo compresi), e riaprendo un progetto si ritrova la sua conversazione. Se l'assistente sta ancora lavorando, PitStudio chiede se fermarlo prima di aprire l'altro progetto, e la sua risposta non finisce più nella chat (né nel file) del progetto nuovo.
- **Il professore non cancella la chat del progetto:** la lezione non viene salvata, e uscendo dal professore si ritrova la conversazione del progetto.
- **File della chat più leggero:** `.rad/chat.json` non contiene più le immagini (pesavano megabyte), accorcia i risultati di strumento molto lunghi e, oltre i 3 MB, tiene solo i messaggi più recenti.

## Novità della 2.27

- **Moduli di PitStudio in un solo nodo.** Nel pannello Progetto i moduli che PitStudio copia nel progetto (aspetto, fonte_dati, griglia, grafico, scorrevole, stampante) e le loro copie `.bak` stanno sotto un nodo «⚙ Moduli di PitStudio (n)», che si apre e si chiude. Il nodo non si rinomina né si elimina; i file dentro si aprono come sempre. I tuoi file e le cartelle restano dove sono.

## Novità della 2.26

- **Editor affiancato.** Due gruppi di schede uno accanto all'altro: tasto destro su una scheda → «Apri a fianco» (o Visualizza → «Dividi l'editor», Ctrl+\). Il secondo gruppo compare quando serve e sparisce quando si svuota; «Unisci i gruppi di schede» riporta tutto nel primo. Una riga colorata in cima dice in quale gruppo si scrive; salva, F5, il debug e l'assistente lavorano sulla scheda del gruppo attivo. I gruppi si ricordano alla riapertura del progetto. Un file ha una sola scheda: «apri a fianco» la sposta.
- **Linguette che scorrono.** Le linguette non scendono sotto una larghezza minima (il pulsante di chiusura resta sempre visibile): se non ci stanno tutte, scorrono con le frecce ◀ ▶ o con la rotella, e la scheda scelta viene portata in vista. I titoli molto lunghi si accorciano con «…».

## Novità della 2.25

- **`tempo.pausa(secondi)`** è il nome italiano di `time.sleep` (prima solo `tempo.aspetta`, che continua a funzionare). Aggiornati lezione 14, guida delle librerie, mattonella «aspetta» e l'indice delle librerie (tempo 1.1). Il nome `aspetta` resta in `asincronia`.

## Novità della 2.24

- **Debug con la console chiusa:** il debug partiva solo la prima volta, e solo con la console aperta. Con la console chiusa il pannello del debug dava un errore interno e non accadeva nulla. Ora parte sempre.
- **Ferma e riavvia subito:** la fine del vecchio processo poteva arrivare dopo l'avvio del nuovo e fermarlo (o scrivere «terminato con codice 1» nella console). Ora ogni avvio ha il suo numero e gli eventi di un processo vecchio vengono scartati; «Ferma» aspetta davvero la fine del processo.

## Novità della 2.23

- **L'assistente non si ferma più in silenzio.** Se il modello (di solito uno «ragionante» come gpt-oss) chiude senza scrivere nessuna risposta, anche dopo aver usato strumenti, PitStudio gli chiede di rispondere (al massimo due volte) e lo scrive nella chat; se continua a tacere lo dice all'utente invece di lasciare la chat ferma.

## Novità della 2.22

- **Barra di stato con Ollama:** non dice più «manca la chiave» (il modello locale non ne vuole).
- **Modelli locali senza strumenti:** il prompt di sistema è compatto (regole del linguaggio e librerie, circa un terzo del manuale), per lasciare spazio ai file allegati. Se il modello sembra non vedere la fine dei file, Ollama usa di norma una finestra di contesto di soli 4.096 token: alzala (per esempio variabile d'ambiente `OLLAMA_CONTEXT_LENGTH=16384`, poi riavvia Ollama) oppure riduci «caratteri di file da allegare» nelle Impostazioni.

## Novità della 2.21

- **Correzione nelle Impostazioni → Assistente AI:** i campi (chiave, modello, scelta del fornitore) risultavano schiacciati a pochi pixel. Il collegamento «Ottieni la chiave» e il pulsante «Cerca i modelli disponibili» ora stanno sotto il campo, nella stessa cella, invece che in una colonna a destra che allargava troppo la tabella.

## Novità della 2.20

- **Correzione:** dopo «Aggiorna dalla versione 1.x» (e dopo ogni cambio dei file sul disco: Git, assistente) le schede aperte dei programmi a mattonelle, delle finestre disegnate e dei visori si rileggono, non solo gli editor di testo. Prima la scheda delle mattonelle restava con il nome vecchio, e salvandola il `.pit` tornava sbagliato.

## Novità della 2.19

- **Strumento per i nomi di una lettera.** `pitonit.exe pitonit/tools/lettere_singole.py RAD` elenca per ogni file quante volte compare ogni lettera (esclusi i,j,k,n,x,y,z), dal file più pieno al meno pieno; `--file nome.pit` mostra le righe, `--lettera c` una lettera sola. Non cambia nulla: serve a ripulire il codice a poco a poco (oggi 3.600 casi in 193 file, quasi tutti `c`, `r`, `m`, `f`, `p`). Gli avvisi arancioni nell'editor restano gli stessi.

## Novità della 2.18

- **Frecce della memoria più ordinate.** Nel debugger le frecce tra variabili e oggetti ora girano ad angoli retti in corsie proprie negli spazi tra le colonne e non attraversano più le scatole; se saltano una colonna o tornano indietro (liste che si contengono) passano sopra il disegno.

## Novità della 2.17

- **Gemini e DeepSeek vedono le immagini.** Lo strumento `vedi_anteprima` (l'assistente guarda la finestra che stai disegnando) ora funziona anche con Gemini e con i modelli «flash» di DeepSeek (non con `deepseek-chat`, che non legge immagini). Con Gemini, se l'API rifiuta la richiesta con l'immagine, PitStudio riprova da solo senza e non le manda più finché resta aperto. Provato solo con server finti: la forma delle immagini non è confermata dalle API vere.

## Novità della 2.16

- **Modelli locali piccoli (Ollama) senza strumenti.** Molti modelli che girano sul PC non sanno chiamare strumenti. In Impostazioni → Assistente AI spegni «Il modello locale sa usare gli strumenti»: l'assistente non offre più strumenti, allega a ogni domanda il testo del file attivo, delle schede aperte e dei file che nomini (fino a un tetto di caratteri, anche se non salvati), e il modello risponde con codice da copiare. I file di una domanda non restano nelle successive. Il modello non può modificare file da solo. Nuova opzione anche per i modelli che leggono le immagini.

## Novità della 2.15

- **Migrazione 1.x: nomi vecchi dentro le mattonelle.** Anche il codice scritto a mano nelle mattonelle (espressioni, mattonelle «codice», ingressi di valore, codice iniziale) viene aggiornato (`lunghezza(` → `lunghezza_di(`, ecc.), poi il `.pit` si rigenera. Non si toccano i nomi che il programma usa come variabili proprie e le frasi degli ingressi di testo.

## Novità della 2.14

- **Le versioni nei progetti.** L'interprete ora dichiara la sua *generazione* (`sys.pitonit_generazione`: 1 = nomi vecchi come `lunghezza`, `testo`, `leggi`; 2 = nomi attuali). Il `progetto.rad.json` registra `"pitstudio"` e `"interprete": {"generazione", "python"}` (nei progetti nuovi, dopo un aggiornamento dalla 1.x, o appena PitStudio vede che un progetto è già a posto). I file generati (finestre e mattonelle) portano nell'intestazione solo la generazione dell'interprete (es. «interprete 2.x»), non la versione di PitStudio, così non risultano modificati a ogni release. All'apertura un progetto che dichiara già la generazione giusta non viene più scansionato; gli altri sì. L'assistente vede le versioni in `stato_ide`. **Serve ricompilare l'interprete** (il programma d'installazione lo fa da solo); `pitonit/patch/INTERPRETE` e il numero in `Python/sysmodule.c` vanno alzati insieme.

- **Progetti 1.x a mattonelle:** «Aggiorna dalla versione 1.x» (e lo strumento dell'assistente) ora rigenera anche il `.pit` dei programmi a mattonelle col generatore nuovo, invece di lasciare nomi vecchi come `leggi(`. Inoltre `stato_ide` (la prima cosa che l'assistente legge) ora avvisa in testa, con «ATTENZIONE», quando il progetto è da aggiornare e dice di usare `aggiorna_da_1x`: così anche i modelli economici non provano a correggere a mano o a rifare le mattonelle.

## Novità della 2.13

- **Linux e macOS: l'aggiornamento non rompe più PitStudio**. Passando dalla 1.x alla 2.x l'aggiornamento senza ricompilare lasciava PitStudio nuovo sopra l'interprete vecchio, e non partiva più. Ora `installa.sh --solo-pitstudio` controlla la generazione dell'interprete (file `pitonit/patch/INTERPRETE`): se è troppo vecchio non cambia nulla e dice di rilanciare `sh installatore/linux/installa.sh` per intero. PitStudio stesso, avviato con un interprete 1.x, mostra lo stesso messaggio invece di un errore incomprensibile.

## Novità della 2.12

- **Aggiorna dalla versione 1.x**: i progetti scritti con la 1.x non partono più (funzioni predefinite con il nome vecchio, `e`/`o`/`l`/`I` usate come nomi, finestre generate col generatore vecchio). Aprendo un progetto così PitStudio lo propone da solo; c'è anche il comando Progetto → «Aggiorna questo progetto dalla versione 1.x…». Rinomina i nomi in tutto il progetto senza toccare le tue variabili, rigenera le finestre disegnate, rinnova i moduli copiati da PitStudio ed elenca ciò che resta da sistemare a mano. Si può annullare con «Annulla».
- **L'assistente lo conosce**: ha lo strumento `aggiorna_da_1x` e sa che, quando gli errori sono di questo tipo, deve guardare il file indicato dalla console e proporre l'aggiornamento invece di correggere a mano.

## Novità della 2.11

- **Cerca i modelli disponibili**: accanto al campo del modello, nelle impostazioni dell'assistente, il pulsante «🔍 Cerca i modelli disponibili» chiede al fornitore (con la chiave appena scritta, anche non ancora salvata) quali modelli offre *adesso*, così non si sceglie un modello vecchio o chiuso. Con OpenRouter si vedono anche i prezzi per milione di token; gli altri fornitori non li danno nell'API, e c'è il pulsante verso la loro pagina dei prezzi. Si sceglie con doppio clic o «Usa come modello / economico», e l'elenco trovato diventa quello della casella dei modelli nella chat.

## Novità della 2.10

- **Dove prendere la chiave API**: nelle impostazioni dell'assistente, accanto a ogni chiave (Claude, Gemini, DeepSeek, OpenAI, OpenRouter) c'è il collegamento alla pagina della piattaforma dove crearla; per Ollama il collegamento al download e ai modelli.

## Novità della 2.9

- **La memoria nel debugger**: il pulsante «🧠 Memoria» mostra i nomi e gli oggetti come scatole con le frecce; quando due nomi sono lo stesso oggetto lo si vede subito (frecce arancioni nella stessa scatola). Pensato per chi impara: l'alias di una lista è l'errore più comune.

## Novità della 2.8

- **Modalità insegnante**: *Esercizi → Classe →* **Crea un pacchetto con i miei esercizi…** (un file `.pitesercizi` da dare agli allievi) e **Importa un pacchetto di esercizi…**; i file dei progressi comprendono anche i quiz delle lezioni e il report della classe mostra le lezioni superate da ogni allievo.

## Novità della 2.7

- **Server MCP**: gli strumenti di PitStudio (leggere e scrivere file con il controllo di sintassi e degli errori gravi, ottenere e impostare le finestre, cercare, esplorare i moduli) per altri agenti — Claude Code, Cursor… — senza che PitStudio sia aperto. *Strumenti → Collega altri agenti (MCP)…* mostra i comandi da copiare. Non cancella file e non esegue programmi (salvo `--consenti-esecuzione`). Provato con un cliente finto e con il processo vero su stdin/stdout, non con Claude Code o Cursor.

## Novità della 2.6

- **Professore a indizi**: il pulsante «💡 Indizio» nella chat del professore chiede un aiuto alla volta, sempre più preciso (da 1 a 4); la soluzione intera solo se l'allievo si arrende.
- **L'assistente vede la finestra**: strumento `vedi_anteprima` (schermata del form nel progettista) per Claude, OpenAI e OpenRouter (Ollama solo con un modello «vision» e `ai.immagini_ollama`); le immagini vecchie si tolgono dalla conversazione.

## Novità della 2.5

- **Altri fornitori per l'assistente AI**: OpenAI, OpenRouter (una chiave per molti modelli) e **modelli sul tuo computer con Ollama** (nessuna chiave, nessun costo, i dati non escono dal PC; PitStudio legge da Ollama l'elenco dei modelli scaricati). Si scelgono in Impostazioni → Assistente AI. Provati con server finti: non con i servizi veri.

## Novità della 2.4

- **Disposizione in riga e in colonna** (finestra, Riquadro, pagina di Schede): i componenti uno dopo l'altro, con «Si allarga» per chi deve prendere lo spazio che avanza. Si riordinano trascinando, con le frecce o dall'ispettore. Il programma usa lo stesso calcolo della griglia, quindi quello che vedi è quello che ottieni.

## Novità della 2.3

- **PostgreSQL**: *Database → Collegati a PostgreSQL…* (driver `psycopg2`, installabile dal menu), tabelle e viste dello schema `public`, creazione e modifica di tabelle e colonne, e il tipo di database `postgres` nelle fonti dati dei programmi (la password si chiede all'avvio e non si salva). Provato con un driver finto: non c'è stato modo di provarlo con un server vero.
- **Trigger e testi tra dollari nel pannello SQL**: `CREATE TRIGGER … BEGIN …; …; END;` e `$$ … $$` non si spezzano più sui «;».

## Novità della 2.2

- **Area scorrevole**: un Riquadro con «Scorrevole» a sì mostra nel programma solo la parte «visibile» e si scorre con le barre o la rotella. Nel progettista si disegna grande quanto tutto il contenuto. Pagina «Area scorrevole» nella guida del progettista; `scorrevole.pit` viene copiato nel progetto.
- **Guida verticale nell'editor**: Impostazioni → Editor → «Guida verticale alla colonna» (0 = nessuna).

## Novità della 2.1

- **Nomi di una lettera**: `l` e `I` non si possono usare come nomi (si confondono con il numero 1: errore grave). Le altre lettere sole ricevono un avviso arancione nell'editor, tranne `i`, `j`, `k`, `n`, `x`, `y`, `z`.

## Novità della 2.0 (controllo prima dell'esecuzione e nuovi nomi)

> **Attenzione: la 2.0 non è compatibile con i programmi scritti con la 1.x.** Cambiano i nomi delle funzioni predefinite (`testo`→`tipo_testo`, `lunghezza`→`lunghezza_di`, `leggi`→`leggi_tastiera`, `genitore`→`classe_base`…), `e` e `o` non sono più ammessi come nomi di variabile e il controllo blocca i programmi con errori gravi. L'elenco completo dei nomi è in `pitonit/NOMI.md`.

- L'interprete controlla ogni programma `.pit` (e ogni modulo `.pit` importato) **prima di eseguirlo** e lo blocca se trova un errore grave: una parola chiave usata come nome (`pass`, `classe = ...`, `definisci f(da, a)`) oppure una funzione predefinita nascosta da una variabile e poi richiamata (`testo = "a"` ... `testo(5)`).
- `pitonit -m _controlla programma.pit` mostra anche gli avvisi (nomi inglesi come `print`, nomi non definiti). `# controlla: ok` salta una riga, `# controlla: ignora-file` un file, `PITONIT_SENZA_CONTROLLO=1` il controllo.
- Anche `e` e `o` non si possono usare come nomi di variabile (sono gli operatori «and» e «or»): al loro posto `evento`, `errore`, `elemento`… Tutto il codice, gli esempi e le lezioni di PitStudio sono stati aggiornati.
- **Nuovi nomi delle funzioni predefinite.** I nomi italiani più comuni, che chiunque darebbe a una variabile, ora hanno un trattino basso e non si confondono più: `tipo_testo`, `tipo_lista`, `tipo_intero`, `tipo_decimale`, `tipo_dizionario`, `tipo_insieme`, `tipo_tupla`, `lunghezza_di`, `somma_di`, `massimo_di`, `minimo_di`, `intervallo_di`, `tipo_di`, `leggi_tastiera`, `classe_base` (era `genitore`), `valore_assoluto`, `ordinato_di`, `inverso_di`, `mappa_funzione`, `tutti_veri`, `almeno_uno_vero`, `prossimo_elemento` e altri. Le parole `testo`, `lista`, `lunghezza`, `somma`, `tipo`, `genitore`… sono ora libere come nomi di variabile. Codice, esempi, lezioni ed esercizi sono stati aggiornati.
- **Il controllo si vede mentre scrivi**: nell'editor gli errori gravi sono sottolineati in rosso, gli avvisi in arancione, con il motivo nel suggerimento sul mouse e il primo errore nella barra di stato (Impostazioni → Editor → «Sottolinea gli errori gravi»). L'assistente AI riceve gli stessi errori da `controlla_sintassi` e le sue scritture con errori gravi nuovi gli vengono rimandate da correggere. Nuova pagina di aiuto «I trabocchetti più comuni».
- I messaggi d'errore spiegano le parole inglesi (`pass` → `passa`) e «Forse intendevi» è in italiano.
- `pitonit/tools/verifica_tutto.py` esegue tutte le verifiche prima di una release.

## Novità della 1.50

- **Stampa e PDF**: il componente **Stampa** produce un PDF (A4, verticale o orizzontale) con il contenuto di un Albero, un Elenco, un'AreaTesto, un'Etichetta, un Grafico, una Tela (il disegno) o un'Immagine, con titolo, intestazione, data e «Pagina X di Y»; si può guardare (`anteprima()`), salvare (`salva_pdf()`) e stampare (`stampa()`). Le tabelle lunghe vanno su più pagine con l'intestazione ripetuta. Il PDF è scritto da PitStudio, senza librerie esterne (file `stampante.pit` nel progetto, con la classe `Documento` per i documenti fatti a mano); funziona anche nell'esportazione in Python e nell'eseguibile.

## Novità della 1.50 (impostazioni di stampa)

- **Tutte le impostazioni di stampa**: stampante (elenco di quelle installate), copie e fascicola, formato della carta (A3, A4, A5, B5, Letter, Legal), orientamento, margini sui quattro lati, dimensione del testo in %, pagine da stampare (`1-3, 5, 7-`), fronte-retro, colore o bianco e nero, qualità. Si scelgono nelle proprietà del componente Stampa o da codice (`imposta(...)`), e una **finestra di stampa** (anche con il pulsante **Preferenze…** del driver, su Windows) si apre da codice con `finestra_stampa()` o prima di ogni stampa con la proprietà «Mostra la finestra di stampa prima di stampare». Le scelte dell'utente si possono ricordare. Funziona anche nell'esportazione in Python.

## Novità della 1.49

- **Componente Grafico**: barre, linee e torta disegnati con tkinter (nessuna libreria esterna), con titolo, valori, colore e legenda della torta. I dati si scrivono nell'ispettore (`etichetta=valore`) oppure arrivano da una tabella tramite la fonte dati (colonna delle etichette e colonna dei valori) e il grafico si aggiorna quando cambiano. Funziona nel progettista, nel programma, nell'esportazione in Python e nell'eseguibile.

## Novità della 1.48

- **Guide di allineamento** nel progettista: trascinando un componente compaiono linee rosa quando un bordo o il centro coincide con quello di un altro componente (o del contenitore) e il componente si aggancia; casella **Guide** nella barra, Alt per non agganciare. («Distribuisci in modo uniforme» c'era già nel menu Allinea.)

## Novità della 1.47

- **Controllo delle variabili omonime**: l'editor evidenzia con uno sfondo colorato la parola dove un nome ne nasconde un altro (parametro o variabile locale con lo stesso nome di una del modulo o della funzione che la contiene, variabile con lo stesso nome di una funzione o classe, nome di una funzione del linguaggio che poi chiami). Il suggerimento al passaggio del mouse dice cosa nasconde. Non blocca nulla e si spegne in Impostazioni → Editor. **F2** avvisa quando rinomini un nome omonimo.

## Novità della 1.46

- **Salvataggio di sicurezza**: ogni 30 secondi PitStudio copia in `~\.rad
ecupero` i file con modifiche non salvate (editor e finestre del progettista, senza toccare i file). Dopo una chiusura improvvisa, alla riapertura propone di ripristinarli. Le copie spariscono quando salvi o chiudi la scheda. Si regola in Impostazioni → Editor.

## Novità della 1.45

- **Modelli di finestra** in *Nuova finestra*: finestra vuota, **accesso**, **scheda anagrafica con database** (crea il database SQLite e la maschera), **impostazioni a schede**, **ricerca con elenco**. Sono già a griglia, con i gestori degli eventi e un codice d'esempio che funziona; si cambiano nel progettista.

## Novità della 1.44

- **Albero dei componenti** nel progettista (pannello STRUTTURA sotto la palette): la gerarchia di finestra, riquadri e pagine di schede; si seleziona un componente anche se è coperto da altri, la selezione è la stessa nei due posti e si trascinano le righe per spostare un componente in un altro contenitore.
- La lista dei componenti ha ora la barra di scorrimento.
- **Corretto**: una casella di spunta cambiava colore da spuntata se un'altra parte del programma ne impostava `selectcolor`.

## Novità della 1.43

- **Rettangolo di selezione**: trascinando il mouse su uno spazio vuoto si selezionano i componenti toccati (Maiusc = aggiungi), utile per allinearli.
- **Spostare dentro e fuori da un riquadro** (o da una pagina di schede) trascinando il componente; la barra di stato dice dove finirà.
- **Caselle di spunta e pulsanti di scelta leggibili in ogni tema** (in PitStudio, nei programmi e nell'anteprima): disegnati da PitStudio, sfondo scuro con scritta e spunta bianche nel tema scuro, chiaro con scritta nera nel tema chiaro.
- **Disposizione a griglia** nel progettista: la finestra, un **Riquadro** o una pagina di **Schede** possono disporre i componenti in celle (riga, colonna, anche su più celle) con colonne e righe che si allargano con la finestra (*pesi*), margine, spazio e allineamento per ogni componente. Nell'ispettore si scelgono le celle; trascinando un componente si evidenzia la cella di arrivo, le frecce lo spostano di una cella. Si passa da *libero* a *griglia* e viceversa senza perdere le posizioni.
- Il programma generato usa `griglia.pit` (messo nel progetto da PitStudio) con lo stesso calcolo del progettista: ciò che vedi è ciò che ottieni, anche ridimensionando. Funziona nell'esportazione in Python e nell'eseguibile. Le finestre esistenti restano libere.

## Novità della 1.42

- **Corretto**: «Crea l'eseguibile» e «Esporta come Python» da PitStudio.exe si fermavano subito con «module 'os' has no attribute '__file__'» (l'interprete incorporato non ha quel dato): ora usano `sysconfig`. L'autotest di PitStudio.exe prova anche l'esportazione, e con `RAD_PROVA_EXE=1` la costruzione vera dell'exe e del Setup.
- **Corretto**: l'esportazione in Python scambiava per l'operatore «e» (and) una variabile che si chiama `e` scritta dopo `in` (`per x in e["a"]`), e il programma non si convertiva.
- **Database negli exe**: un programma costruito con una fonte dati SQLite perdeva le modifiche alla chiusura (con l'exe a file singolo il database sta in una cartella temporanea). Ora alla prima apertura il database si copia in `%APPDATA%\<nome del programma>` e si usa la copia: le modifiche restano. Prima di costruire, PitStudio rinnova una vecchia `fonte_dati.pit` del progetto.
- **Dati di un programma costruito**: la barra di navigazione ha, nell'exe, il menu **Dati ▾**: mostra dove sta il database, **apre la cartella dei dati**, fa una **copia di sicurezza** e **ripristina da una copia** (con controllo del file e copia automatica dei dati di prima). In *Crea l'eseguibile* si sceglie dove tenere il database: nella cartella dell'utente (consigliato) o accanto al programma (versione portatile).
- **Database spostato**: se il file `.db` non sta dove la finestra lo cerca, il programma lo trova in `risorse/` o nelle sottocartelle; prima di costruire l'exe, PitStudio scrive dove lo ha trovato o avvisa se manca.
- **Spunte e pulsanti di scelta nel tema scuro**: prima la spunta ✓ era quasi invisibile (grigio chiaro su grigio chiaro), adesso si vede in tutta l'applicazione.
- **Distribuzione dei programmi** (*Crea l'eseguibile*): le **informazioni di versione** (nome, versione, autore, descrizione, © autore) finiscono nell'`.exe` e si vedono in *Proprietà → Dettagli*; la spunta **Crea anche il programma di installazione** produce `Setup_<nome>.exe` (scelta della cartella, collegamenti, voce in *App* di Windows e disinstallazione, senza permessi di amministratore, fatto con PyInstaller: nessuno strumento esterno); la **firma facoltativa** con signtool (certificato `.pfx`, password mai salvata né scritta nel registro, marca temporale). La guida spiega anche i limiti dei certificati e l'avviso SmartScreen.

## Novità della 1.41

- **Barra**: chi aveva già una barra personalizzata riceve una volta sola il pulsante «Console» accanto all'assistente (se poi lo toglie, non ricompare).
- **Debug didattico**: quando il programma è fermo, il pannello mostra in blu **come si calcola la riga** che sta per essere eseguita, un passo alla volta (`a + b * 2 → 3 + 8 → 11`, con Vero/Falso in italiano), senza eseguire le tue funzioni. Variabili ed espressioni **cambiate dall'ultima sosta** sono in arancione.
- **Watchpoint**: doppio clic su una espressione osservata (compare 👁) e **Continua** si ferma appena il suo valore cambia («totale è cambiata: 0 → 10 (dopo la riga 4)»), anche quando la variabile viene creata o la funzione finisce. I punti di arresto valgono comunque.

## Novità della 1.40

- **Finestra d'avvio**: all'apertura di PitStudio compare «Che cosa vuoi fare?»: aprire l'ultimo lavoro, iniziare un nuovo progetto o iniziare una lezione di apprendimento, più l'elenco dei progetti recenti. La casella «Non chiedere più» riporta il comportamento di prima (si riapre subito l'ultimo lavoro); la finestra si riapre da *File → Finestra di avvio…*. Con una cartella sulla riga di comando si apre quella e basta.
- **Lezioni con quiz**: *Aiuto → Lezioni (con quiz e professore)…* mostra le 24 lezioni con i progressi (✔ con almeno l'80%). Ogni lezione ha un quiz a risposte multiple (141 domande in tutto, 76 del tipo «Che cosa stampa?» con il codice verificato eseguendolo) con un indizio per ogni errore e la sezione da rileggere. Funziona anche senza AI.
- **Barra**: nuovo pulsante «Console» accanto all'assistente, per mostrare e nascondere la console; come l'assistente è verde quando il pannello è aperto.
- **Corretto**: «Mostra in Esplora risorse» nel menu del pannello Progetto dava un errore (modulo non importato).
- **Quiz**: ogni risposta è un pulsante e quella scelta si colora per intero (prima il pallino, nel tema scuro, non si vedeva); la giusta diventa verde e la sbagliata scelta rossa. Le risposte si scelgono anche da tastiera (tasti 1-9, frecce su/giù, Invio per controllare).
- **Professore AI**: con l'AI configurata (Claude, Gemini o DeepSeek) la chat può fare da professore della lezione: spiega, fa domande, legge il codice dell'allievo e dà indizi, ma non scrive né modifica file. Senza AI la finestra delle lezioni porta alle Impostazioni → Assistente AI (si apre sulla pagina giusta).

## Novità della 1.39

- **Assistente AI con più fornitori**: oltre a Claude (che resta il predefinito) si possono usare **Gemini** (Google) e **DeepSeek**. In *Impostazioni → Assistente AI* si sceglie il fornitore e si mette la sua chiave API (o la variabile `GEMINI_API_KEY` / `DEEPSEEK_API_KEY`). Ogni fornitore ha il suo modello e il suo modello economico; la casella dei modelli nella chat segue il fornitore. L'assistente usa gli stessi strumenti con tutti e tre. La cache dei prompt è solo di Claude, e la stima dei costi si calcola solo per i modelli di cui si conosce il prezzo.
- **Chat**: a ogni richiesta mostra sempre il modello usato, «(modello: …)» o «(modello economico: …)».
- **Cambio di fornitore a metà chat**: si può passare da Gemini o DeepSeek a Claude senza errore (le firme di Gemini e il ragionamento di DeepSeek non vengono più inviati a Claude).
- **Gemini**: modelli aggiornati a `gemini-3.6-flash` (economico `gemini-3.5-flash-lite`), perché i 2.5 non sono più disponibili per i nuovi utenti. Chi li aveva già salvati passa in automatico ai successori.
- **Impostazioni**: le pagine ora scorrono (rotella e barra a destra) quando le voci non ci stanno, così si raggiungono tutte le opzioni dell'Assistente AI.
- **Chat**: la casella «⚡ economico» parte attiva.
- **Barra**: il pulsante dell'assistente è verde quando la chat è aperta e del colore normale (nero nel tema chiaro) quando è chiusa.

## Novità della 1.38

- **Progetto**: una finestra disegnata è un solo nodo dell'albero (🪟 nome) che si apre sui suoi tre file (`<nome>.form.json`, `<nome>_ui.pit`, `<nome>.pit`). Doppio clic sul nodo apre il progettista. *Elimina* sul nodo mostra una finestra con tre spunte (tutte attive) per scegliere quali file togliere; *Rinomina* sul nodo rinomina i tre file e aggiorna il nome della finestra, le classi e le importazioni. Su un singolo file dentro il nodo, Elimina e Rinomina agiscono solo su quel file.
- **Progettista › Proprietà**: il carattere non è più un testo libero. Un elenco con i caratteri installati nel sistema, la dimensione, e le caselle G (grassetto), C (corsivo), S (sottolineato), B (barrato). I file già salvati restano validi.
- **Editor**: nei file di una finestra disegnata, `se_stesso.` propone i componenti con il loro tipo; dopo il nome del componente propone i suoi metodi; dentro le parentesi propone gli argomenti (`se_stesso.etichetta1.configura(` → `testo=`, `sfondo=`, `stato=`…). Per cambiare un componente si scrive `se_stesso.<nome>.configura(testo="Ciao")`; `radice.elementi` non serve.
- **Dati › Struttura**: «✎ Modifica colonna…» (anche con il doppio clic su una riga) cambia nome, tipo, «non nulla» e valore predefinito di una colonna esistente. L'anteprima mostra le istruzioni SQL; in SQLite la tabella si ricostruisce in una transazione (se qualcosa non va, tutto torna com'era; indici, trigger, viste e chiavi esterne restano). Le tabelle con CHECK, COLLATE o unicità su più colonne si rifiutano con un messaggio che manda alla scheda SQL.

## Novità della 1.37

- **Aggiornamento su Linux e macOS**: a fine aggiornamento si tolgono le cartelle temporanee (i sorgenti scompattati e il file scaricato), che prima restavano in `/tmp`.

## Novità della 1.36

- **Correzione all'avvio**: l'elenco delle librerie online cercava `os.__file__`, che nell'interprete incorporato in `PitStudio.exe` non esiste: PitStudio si apriva e si chiudeva subito. Ora usa `sysconfig`.
- **Finestre con i dati**: la copia di `fonte_dati.pit` nel progetto si aggiorna da sola al salvataggio quando è più vecchia di quella di PitStudio (la vecchia resta come `fonte_dati.pit.bak`): prima «Prova» non mostrava Conferma, Annulla tutto e il contatore. L'anteprima della barra di navigazione nel progettista ora è uguale a quella in esecuzione (ricerca a destra con «Tutti»).
- **Anteprima dal vivo**: se una finestra è in prova (▶ Prova) e cambi qualcosa nel progettista (o annulli/ripeti), la prova si riavvia da sola dopo 0,8 secondi, con le modifiche salvate, e la finestra riappare nello stesso punto dello schermo (la finestra provata ricorda dove l'hai messa, anche tra una prova e l'altra).
- La barra di navigazione nel progettista ha le stesse larghezze di quella in esecuzione (misurate sui pulsanti veri).
- **Linux (Debian/Ubuntu)**: `installa.sh` controlla le dipendenze di compilazione e, se mancano, le installa da solo con `sudo apt` (chiede conferma e la password); prima si limitava a stamparti il comando.
- **Linux e macOS**: `sh installa.sh --disinstalla` toglie pytonIta (cartella di installazione e voce nel menu, con conferma; non serve il repository); con `--tutto` anche le impostazioni in `~/.rad`. I progetti non si toccano mai.

## Novità della 1.35

- **Linux (e, da provare, macOS)**: l'interprete pitonit compila con `./configure && make` (la patch aveva una sola chiamata solo Windows, `_wcsicmp`, ora corretta) e **PitStudio gira su Linux**: provato su Ubuntu 24.10 con tutti i 62 test. Nuovo `installatore/linux/installa.sh`: scarica CPython, applica la patch, compila, installa PitStudio e le librerie italiane, crea il comando `pitstudio` e la voce nel menu (opzioni `--prefisso`, `--scientifiche`, `--solo-pitstudio`). Istruzioni in `installatore/linux/LEGGIMI.md` e nella pagina della guida «pytonIta su Linux e macOS».
- **Nuovo modulo `rad/piattaforma.pit`**: caratteri per sistema (al posto di «Segoe UI» e «Consolas» scritti a mano), apertura di file e cartelle, terminale, cursori di ridimensionamento, rotella del mouse (X11), arresto dell'albero di processi.
- I limiti di memoria ai programmi funzionano anche su Linux; il pulsante *Controlla aggiornamenti* su Linux e Mac riscrive PitStudio dai sorgenti della Release senza ricompilare l'interprete.
- Gli strumenti di conversione (`py2pit`, `pit2py`) trovano da soli la `Lib` dell'interprete in uso.

## Novità della 1.34

- **Zona `librerie/` nel repository**: i moduli italiani attuali (108 librerie, 152 file) con un indice (`librerie/indice.json`, con versione e impronta SHA-256 di ogni file) e lo script `librerie/costruisci_indice.py` che lo ricostruisce. Istruzioni in `librerie/LEGGIMI.md`.
- **Librerie online** nel pannello Librerie: **⟳ Novità** legge l'indice e segna ⬆ (versione diversa) e ✚ (nuova); **Installa / Aggiorna**, **Aggiorna tutte** e **Ripristina**. Le copie scaricate vanno in `~/.rad/librerie`, che pitonit cerca *prima* della sua `Lib` (nuovo `sitecustomize.py`); ogni file è verificato con la sua impronta. Logica in `rad/librerie_online.pit`; test: `tests/prova_librerie_online.pit`, `tests/prova_librerie_pannello.pit`.
- **Aggiornamenti di PitStudio**: *Aiuto → Controlla aggiornamenti…* legge l'ultima Release su GitHub, mostra le novità e scarica l'installatore (solo da GitHub, impronta verificata), poi chiude PitStudio e lo avvia dopo la tua conferma. Una volta al giorno, all'avvio, un controllo silenzioso (si disattiva in *Impostazioni → Aggiornamenti*). Logica in `rad/aggiornamenti.pit`; test: `tests/prova_aggiornamenti.pit`, `tests/prova_aggiornamenti_ui.pit`.
- Nuova pagina della guida «Aggiornamenti e librerie online».

## Novità della 1.33

- **Debugger più completo**: punti di arresto **con condizione** (`i > 10`), **dal passaggio N** e **punti di registrazione** (scrivono un messaggio con `{variabili}` senza fermarsi), da un clic destro sul margine; scegliendo una riga della **pila delle chiamate** si vedono le variabili e le espressioni osservate di quella funzione; le espressioni osservate e i punti con condizione restano salvati con il progetto. Test: `tests/prova_debug_condizioni.pit`.
- **Pannello Test**: trova da solo `test_*`, `prova_*`, `*_test` e i file in `tests/`, li esegue (tutti, i selezionati o solo i falliti) con limite di tempo e mostra ✔/✘/⏱ e l'output, con link alle righe degli errori. Test: `tests/prova_pannelli.pit`.
- **Pannello Git**: stato, prepara/togli/annulla, commit (con differenze colorate), storia, rami, pull e push; `git init` con `.gitignore`. Logica in `rad/git_uso.pit` (test: `tests/prova_git.pit`).
- **Pannello Pacchetti (pip)**: installa, aggiorna e toglie i pacchetti di PyPI nell'**ambiente del progetto** (`.pacchetti`, visto da tutti i programmi lanciati da PitStudio tramite `PITONIT_PERCORSI` e il nuovo `sitecustomize.py` del runtime) o nel runtime di pitonit; cerca gli aggiornamenti; scrive e installa `requirements.txt`. Test: `tests/prova_pacchetti.pit`.
- Quattro nuove pagine della guida (debugger aggiornato, «I test del progetto», «Git», «I pacchetti Python»).

## Novità della 1.32

- **Commit e rollback** per le finestre con i dati: la proprietà **Modifiche in sospeso** (`transazione`) della fonte dati lascia ogni salvataggio ed eliminazione in una transazione del database. Diventano definitivi solo con **Conferma** (`fonte1.conferma()`), si cancellano tutti con **Annulla tutto** (`fonte1.annulla_tutto()`); `fonte1.modifiche_in_sospeso()` dice quante ce ne sono. Nuovi pulsanti opzionali della barra (*Conferma*, *Annulla tutto*) e la scritta «3 / 25 · 2 non confermate»; chiudendo la finestra con modifiche in sospeso chiede se confermare, annullare o restare. SQLite e MySQL.
- **Albero modificabile** (proprietà *Modificabile*): doppio clic (o F2) su una cella per scriverci, Invio/Tab confermano, Insert aggiunge una riga da compilare, Canc elimina. Le righe cambiate e non confermate sono evidenziate in giallo: si possono modificare molti record e poi confermarli o annullarli in blocco. Test: `tests/prova_transazione.pit`.

## Novità della 1.31

- **Salvataggio automatico** dei campi legati ai dati: prima si salvava solo con il pulsante «Salva» della barra, quindi un campo legato senza barra non scriveva nulla nel database. Ora la fonte dati salva da sola le modifiche cambiando record, cercando, aggiungendo un record nuovo e chiudendo la finestra (proprietà **Salva da solo** della fonte dati, accesa di default). Un record nuovo lasciato vuoto non viene aggiunto.

## Novità della 1.30

- **Dati nelle finestre**: due nuovi componenti nel progettista, **FonteDati** (database SQLite o MySQL, tabella, filtro, ordine; le tabelle e le colonne si scelgono da elenchi presi dal database vero) e **BarraNavigazione** (primo, precedente, successivo, ultimo, nuovo, salva, elimina, annulla, ricerca e «3 / 25», con i pulsanti scelti uno per uno). Campi, caselle, aree di testo, cursori, caselle combinate, etichette, elenchi e alberi hanno le proprietà **Fonte dati** e **Campo**: mostrano il record corrente e lo salvano senza scrivere codice. Le maschere automatiche (*Database → Crea una maschera dalla tabella…*) ora sono costruite con questi componenti e si modificano nel progettista. Funziona con l'esportazione in Python e la creazione dell'eseguibile. Guida: «Dati nelle finestre». Test: `tests/prova_dati_form.pit`.
- **Caselle di spunta leggibili**: nel tema scuro la spunta era nera su grigio scuro e non si capiva se la casella fosse attiva; ora la casella è chiara (proprietà del progettista, impostazioni, esportazione e altre finestre).

## Novità della 1.29

- **Aspetto moderno** delle finestre che crei: la proprietà **Aspetto** della finestra (classico, chiaro, scuro, verde, viola) dà colori coordinati, caratteri Segoe UI, campi con bordo sottile, pulsanti piatti, tabelle, schede e barre nello stesso stile, con anteprima fedele nel progettista. I colori scelti a mano hanno la precedenza. Nessuna libreria esterna: PitStudio aggiunge al progetto il file `aspetto.pit`. Le maschere e gli esempi della galleria lo usano.

## Novità della 1.28

- **Per chi impara**: la **Galleria di esempi** (11 progetti pronti: console, finestre, database; si copiano in un nuovo progetto e si provano) e gli **Esercizi guidati** (23 esercizi con controllo automatico del codice, suggerimenti, soluzione e progressi). Per le classi: gli allievi **esportano i progressi** in un file, l'insegnante ne ottiene il **report della classe** e può aggiungere **esercizi propri** (file `.json`). Entrambi si aprono dal menu *Aiuto* e dalla schermata di benvenuto.
- Corretto: un carattere scritto come «Segoe UI 14 bold» nel progettista faceva fallire la finestra generata.

## Novità della 1.27

- **Editor: navigazione nel codice**: *Vai alla definizione* (F12 o Ctrl+clic), *Trova gli usi* (Maiusc+F12), *Rinomina in tutto il progetto* (F2, anche nei gestori dei form), **documentazione al passaggio del mouse** su funzioni del progetto e parole del linguaggio, *Ripulisci il codice* (Ctrl+Maiusc+L) e **menu con il clic destro**. Lavora sui file `.pit` e `.py` leggendo i «token»: non confonde i nomi con testi e commenti.

## Novità della 1.26

- **Progettista più completo**: **barra dei menu** (voci collegate ai gestori, separatori, apertura di altre finestre), **timer**, **Schede** e **Riquadri con componenti dentro**, **ancoraggio ai bordi** (i componenti si allargano o restano attaccati quando si ridimensiona la finestra), **pulsanti che aprono altre finestre** (anche come dialogo) e **ordine di tabulazione**. Il codice generato funziona anche dopo l'esportazione in Python.

## Novità della 1.25

- **Maschere collegate ai dati**: dalla scheda di un database, **▤ Maschera…** (o *Database → Crea una maschera dalla tabella…*) crea nel progetto una finestra del progettista già collegata alla tabella: ricerca, elenco dei record, campi, **Nuovo / Salva / Elimina / Annulla** con controlli (campi obbligatori, numeri). Funziona con SQLite e MySQL (la password è chiesta all'avvio, mai salvata), si modifica nel progettista e si esporta in Python. Il collegamento sta in `fonte_dati.pit` (`FonteDati`, `MascheraDati`), usabile anche con finestre disegnate a mano.

## Novità della 1.24

- **MySQL provato su un server vero** (MySQL 9.1 di WAMP): collegamento, tabelle, viste, chiavi esterne, modifica dei dati, CSV, SQL a più comandi, creazione guidata di tabelle e installazione del driver `pymysql` dal programma. Corretto un errore che impediva i comandi SQL con il segno `%` (per esempio `LIKE 'P%'`) su MySQL. Nuovo test `prova_database_mysql.pit` (si attiva con `RAD_PROVA_MYSQL=1`).

## Novità della 1.23

- **Crea l'eseguibile (.exe)** (*File → Crea l'eseguibile (.exe)…*): converte il progetto in Python e lo impacchetta con PyInstaller in un ambiente separato dentro `.rad/build`, mostrando l'avanzamento. Opzioni: nome, icona, un solo file o cartella, con o senza finestra nera. Il risultato è in `dist`; chi lo riceve non ha bisogno di Python. Serve Python 3 sul computer di chi costruisce e internet la prima volta. Immagini, `.json`, database e altri file del progetto sono inclusi.

## Novità della 1.22

- **Gestore di database** (menu *Database*): SQLite come predefinito (un file `.db` nel progetto, apribile anche con doppio clic) e MySQL/MariaDB come alternativa (driver `pymysql`, installabile dal programma; la password non viene salvata). Una scheda per database con l'elenco di tabelle e viste, **dati modificabili** (doppio clic sulla cella, filtro SQL, ordinamento, pagine, nuova riga, elimina righe), **struttura** delle tabelle, **creazione guidata di tabelle e colonne** con l'istruzione SQL in anteprima, **importazione ed esportazione CSV** e un **editor SQL** con più comandi, risultati in tabella, storia e suggerimenti.

## Novità della 1.21

- **Esporta il progetto come Python** (*File → Esporta il progetto come Python…*): crea una cartella di `.py` che gira con un Python normale, senza pytonIta. Dentro ci sono anche `requirements.txt` con le librerie scientifiche usate (e le versioni provate), gli script `installa_librerie.bat` / `.sh` e un `LEGGIMI.txt` per chi riceve il programma. Il convertitore (`pitonit/tools/pit2py.py`) traduce parole chiave, funzioni predefinite, moduli italiani e i loro nomi, metodi e opzioni; non tocca i nomi scelti dall'utente. Verificato: le parole chiave coincidono con quelle lette da `pitonit` su tutto il codice del progetto e su 152 moduli della libreria standard (andata e ritorno).

## Novità della 1.20

- **Campi numerici con freccette** nell'ispettore del progettista (su/giù, rotella, tasti freccia), con i limiti naturali di ogni valore: un componente resta dentro la finestra, il cursore tra il suo minimo e massimo, la barra tra 0 e il suo massimo.
- **Albero: gestione delle colonne**: finestra «Modifica…» con nome, larghezza in pixel e allineamento di ogni colonna, aggiunta, rimozione, ordine. Anteprima e codice generato le rispettano.
- **La finestra si ridimensiona trascinando** le maniglie fuori dal bordo destro, da quello inferiore e dall'angolo.
- **Suggerimenti vicino al mouse anche con più monitor** (prima finivano su un altro schermo).
- **Pannello Librerie**: le librerie già importate dal file aperto risultano spuntate; spuntarne una aggiunge `importa …` al codice, togliendo la spunta la riga sparisce.
- **Programmi a mattonelle con una finestra**: nuovo modello di progetto «Mattonelle a finestra» con un esempio pronto (etichetta, campo, pulsante) e la nuova categoria di mattonelle **Finestre** (16 mattonelle).
- **Modello «Libreria» spiegato**: pacchetto completo con funzione, classe, prova e `LEGGIMI.md` che spiega come funziona e come si riusa.
- **Barra degli strumenti personalizzabile**: *Visualizza → Personalizza la barra degli strumenti…* (o clic destro sulla barra) permette di mettere e togliere come pulsanti **qualsiasi comando dei menu**, riordinarli, aggiungere separatori e uno spazio che porta i pulsanti a destra; c'è «Predefinita» per tornare all'inizio. La scelta si salva.
- **Suggerimento su ogni pulsante** dell'interfaccia principale (barra, linguette dei pannelli, X delle schede, barra di stato, mattonelle, schermata di benvenuto).
- Il pulsante **Debug** della barra ora avvia il debug **passo passo** dalla prima riga (il menu Esegui resta com'era).
- **Rotella del mouse** nei campi numerici dell'ispettore.
- **Pannello Librerie**: se una libreria resta spuntata perché il file aperto la importa in una forma che non cancello da solo (per esempio `da interfaccia importa …`), il pannello lo spiega e indica le righe.
- Nella scelta del modello di nuovo progetto si vedono i nomi **«Mattonelle a console»** e **«Mattonelle a finestra»** al posto degli identificativi interni.

## Novità della 1.19

- **Ridimensionamento con le maniglie nel progettista**: con il mouse vero la maniglia afferrata veniva distrutta e ricreata a ogni movimento, e Windows smetteva di mandarle i movimenti: la dimensione cambiava di un solo passo e poi si fermava. Ora contorno e maniglie vengono solo spostati. Provato anche con il mouse reale (`tests/prova_maniglie.pit`).

## Novità della 1.18

- **Anteprima del progettista fedele alla finestra vera**: prima i componenti ereditavano i colori scuri di PitStudio (pulsanti piatti, campi scuri, barra di avanzamento blu) e si discostavano molto dal programma in esecuzione. Ora l'anteprima ha l'aspetto predefinito di Windows, uguale alla finestra generata. Misurato confrontando le schermate: i pixel diversi sono scesi dal 58,8 % allo 0,3 % (restano piccole differenze nelle frecce della casella combinata, nella barra di avanzamento e nelle intestazioni dell'albero, che nel programma vero usano il tema nativo di Windows). Test: `tests/prova_anteprima.pit`.
- **Caselle e opzioni**: nella finestra vera ora sono allineate a sinistra come nell'anteprima (prima erano centrate). Le caselle già spuntate all'avvio restano spuntate anche se nessuno conserva l'oggetto della finestra (errore dell'avvio generato).
- Il bordo della finestra in anteprima non sposta più i componenti di un pixel.

## Novità della 1.17

- **Suggerimenti (tooltip) su tutti i pulsanti**: oltre alla barra principale, ora li hanno anche la barra delle mattonelle, il progettista (compresi «Griglia» e «Allinea»), la console, il debug (con i tasti rapidi), la ricerca nell'editor, l'albero del progetto, le barre di immagini e JSON e la chat con l'assistente. Il fumetto compare dopo mezzo secondo e resta sempre dentro lo schermo. Per i programmatori: `rad.stile.suggerisci(widget, testo)`.

## Novità della 1.16

- **Quasi tutto il linguaggio a mattonelle**: frasi (f-string), `con … come …`, `solleva`, generatori (`produci`), `elimina`, `cambia … op= …`, dizionari con coppie, insiemi, `*args`/`**kwargs`, operatori `| & ^ << >>`, `per … altrimenti`, `mentre … altrimenti`, `da … importa …`, comprensioni di dizionario, tuple/liste fino a 12 elementi. Gli ingressi facoltativi vuoti non occupano più spazio.
- **Prova di fedeltà**: le ~1.700 funzioni e metodi di PitStudio stesso, convertiti in mattonelle e rigenerati, hanno lo **stesso albero sintattico** degli originali (`tests/prova_mattonelle_fedelta.pit`); restano come testo circa lo 0,25 % delle istruzioni.
- **Interprete**: `per w, in x:` (virgola finale prima di `in`) ora è accettato. `py2pit` traduce anche i `case (` con il pattern tra parentesi su più righe (249 moduli della libreria standard tradotti con struttura identica).

## Novità della 1.15

- **Programmi a oggetti interamente a mattonelle**: classi con una pagina per metodo (＋ Classe, ＋ Metodo), categoria *Oggetti* (attributi, imposta su attributi/tuple, chiamata di metodi, opzioni `nome=valore`, tupla, lambda), comprensioni, `a se c altrimenti b`, catene di confronti, `è`, fette, dizionari, `eccetto Tipo come nome`.
- **La conversione in mattonelle ora porta con sé le classi**: su un programma reale con interfaccia grafica (modfile_gui, 1.100 righe) restano come testo meno dell'1% delle istruzioni; il programma rigenerato dalle mattonelle supera gli stessi test e la stessa prova dell'interfaccia.

## Novità della 1.14

- **Mattonelle**: il testo su più righe o molto lungo (codice, espressione…) non esce più dalla mattonella: si vede su una riga con «⏎» al posto degli a capo e «…» se è lungo; il testo completo si legge e si modifica nella finestra.

## Novità della 1.13

- **Finestra del testo nelle mattonelle**: casella «A capo automatico» per andare a capo o no (per il codice parte spento, per i testi acceso; la scelta è ricordata).

## Novità della 1.12

- **Mattonelle: testo e codice in una finestra**. Codice, espressione, commento e testo si scrivono in una finestra media, ridimensionabile e che ricorda la misura; il codice può avere più righe (prima si apriva una sola riga).

## Novità della 1.11

- **Conversione di un intero progetto Python in pytonIta** (*File → Converti un progetto Python in pytonIta…*): crea una nuova cartella con tutti i `.py` tradotti in `.pit` (pacchetti compresi), copia gli altri file, verifica ogni traduzione e produce il rapporto `CONVERSIONE.md`. L'originale non viene toccato; i file non convertibili restano `.py`. Provata su un progetto reale con interfaccia grafica e test.
- `py2pit` ora funziona anche su un'installazione pulita (non dipende più dai percorsi di sviluppo).

## Novità della 1.10

- **Selezione vista dall'assistente**: il contesto indica le righe del codice selezionato e, se la selezione sparisce passando alla chat, ricorda l'ultima fatta; se non ce n'è, lo dice esplicitamente invece di lasciare l'assistente a indovinare.

## Novità della 1.9

- **Stima dei costi** dell'assistente a chiave API: in dollari, nello stato della chat e in *Statistiche dell'assistente* (totale, per richiesta, per modello); prezzi modificabili in `config.json` (`ai.prezzi`).

## Novità della 1.8

- Corretto: la disinstallazione toglieva dal desktop qualsiasi collegamento chiamato «PitStudio»; ora lo toglie solo se punta all'installazione che si sta rimuovendo.

## Novità della 1.7

- **Claude Code con l'abbonamento**: *Strumenti → Apri Claude Code nel progetto* (o il pulsante «⌨ Claude Code» nella chat) apre il Claude Code ufficiale nella cartella del progetto. PitStudio prepara `CLAUDE.md` e `.claude/settings.local.json` (hook locali: copia di sicurezza per «Annulla», controllo sintassi dopo ogni scrittura, registro). L'accesso lo fa l'utente nel programma di Anthropic; PitStudio non tocca credenziali. Vedi la guida, pagina «Claude Code con l'abbonamento».
- Corretto: due richieste dell'assistente nello stesso secondo potevano sovrascrivere il gruppo di modifiche.

## Novità della 1.6

- **Prima / dopo**: ogni modifica proposta dall'assistente si vede affiancata (righe tolte e aggiunte, con il «perché»).
- **Annulla le modifiche dell'assistente** (pulsante ↶ nella chat, cronologia delle ultime 50 richieste), senza git: copie in `.rad/storia`.
- **Limiti ai programmi** (memoria, processi) con i Job Object di Windows: 1024 MB / 20 processi per quelli dell'assistente.
- **Modello economico** (⚡ nella chat) e **compattazione** delle conversazioni lunghe.
- Interprete: `elimina(x)` attaccato alla parentesi è una chiamata, non `del (x)`.

## Novità della 1.5

- **Codice dell'assistente sempre controllato**: la sintassi dei `.pit`/`.py` si verifica prima di scrivere; gli errori tornano all'assistente (2 correzioni automatiche), poi decide l'utente.
- **Registro dell'assistente** (`.rad/ai_registro.jsonl`, locale) e *Strumenti → Statistiche dell'assistente*: token, codice valido al primo tentativo, esecuzioni.
- **Cache della conversazione**: a ogni passo si paga solo il nuovo (impostazione *Risparmia token*).

## Novità della 1.4

- **Pannello Librerie** (scheda a sinistra): elenco spuntabile con descrizione, per progetto.
- **Parole riservate come nomi** (`classe`, `con`, `da`, `prova`…) e **opzioni in italiano** (`chiave=`, `inverso=`, `codifica=`…): vedi `pitonit\NOMI.md`.
- **Scheda dei comandi** in una pagina nella guida; screenshot della guida aggiornati; finestra «Informazioni» con logo.
- L'**installatore** aggiorna una installazione esistente e chiede di chiudere PitStudio se è aperto.

## Imparare e correggere (v1.2)

- **Lezioni**: 24 lezioni con esercizi e soluzioni nella guida (gruppo «Imparare a programmare»); ogni esempio è verificato da `pitonit	ools\lezioni.py --verifica`.
- **Debugger**: punti di arresto (clic sul margine o F9), F6 per avviare, passo/entra/esci (F10/F11/Maiusc+F11), variabili, pila ed espressioni osservate. Funziona con `.pit` e `.py` (`rad\debug_runner.py`).
- **Errori con suggerimenti** 💡: la console e l'editor spiegano come correggere gli errori più comuni (`rad\diagnosi.pit`).

## Guida e Python classico

- **Guida integrata** (F1, Aiuto → Guida): 15 argomenti, ricerca, scheda per ogni parola chiave/funzione (F1 sulla parola nell'editor), esportabile in HTML (`aiuto\html\index.html`).
- **Python classico**: i file `.py` si aprono, colorano, controllano ed eseguono (F5) in inglese; clic destro → *Traduci in pytonIta* crea il `.pit`. Modello di progetto «Programma Python classico».

## Assistente AI: configurazione
1. Strumenti → Impostazioni → *Assistente AI* → inserisci la **chiave API Anthropic** (oppure imposta la variabile `ANTHROPIC_API_KEY`).
2. Scegli il modello (predefinito `claude-sonnet-5-5`), i limiti e se vuoi le conferme.
3. Apri un progetto e scrivi nella chat. *Invio* invia, *Maiusc+Invio* va a capo.
La chiave resta solo nel tuo `config.json`; la conversazione di ogni progetto è in `<progetto>\.rad\chat.json`.
Strumenti a disposizione dell'AI: `stato_ide`, `elenca_file`, `leggi_file`, `scrivi_file`, `modifica_file`, `cerca_nel_progetto`,
`controlla_sintassi`, `esegui_programma`, `apri_file`, `elimina_file`, `ottieni_form`, `imposta_form`, `tipi_mattonelle`, `ottieni_mattonelle`, `imposta_mattonelle`, `membri_modulo`.
Il suo "manuale" del linguaggio è `rad\manuale.md` (lo puoi leggere da Strumenti → Manuale pytonIta).

## Scorciatoie (modificabili)
Ctrl+S salva · Ctrl+Maiusc+S salva tutto · Ctrl+O apri progetto · Ctrl+N nuovo file · F5 esegui · Maiusc+F5 ferma ·
Ctrl+F trova · Ctrl+G vai a riga · Ctrl+/ commenta · Ctrl+Spazio suggerimenti · Ctrl+J chat · Ctrl+W chiudi scheda ·
Ctrl++/− dimensione del testo · Alt+↑/↓ sposta riga · Ctrl+D duplica.

## Progettista: come si usa
1. *Nuova finestra* (barra o clic destro nell'albero). 2. Scegli un componente e clicca sulla finestra (o doppio clic nella palette).
3. Trascina, ridimensiona, modifica le proprietà a destra. Nel campo *Evento* premi ⏎ per creare il gestore e saltare al codice.
4. **Salva** genera i file; **Prova** esegue la finestra. Doppio clic su un componente apre il suo gestore.

## Struttura del codice (`rad\`)
`config` impostazioni · `tema` colori · `parole` suggerimenti · `editor` · `progetto` (modello + pannello) · `risorse` (visualizzatori) ·
`esecuzione` (processi + console) · `form_modello` (finestre e generazione del codice, senza grafica) · `progettista` · `ai` (client + strumenti + agente) ·
`mattonelle_modello` (programma a mattonelle, collegamenti, funzioni, generatore di codice) · `mattonelle_disegno` (forme, colori, aggancio) · `mattonelle_ui` (area di lavoro, tavolozza, editor) · `mattonelle_converti` (da .pit a mattonelle) · `chat` · `ponte_ui` (thread → interfaccia) · `dialoghi` · `impostazioni` · `finestra` (assemblaggio).

## Prove
`..\pitonit\installazione\pitonit.exe tests\prova_xxx.pit` — `prova_parole`, `prova_editor`, `prova_form`, `prova_progetto`,
`prova_esecuzione`, `prova_risorse`, `prova_progettista`, `prova_mattonelle` (modello e codice), `prova_disegno`, `prova_mattonelle_ui` (trascinamento simulato), `prova_converti`, `prova_converti_reale`, `prova_converti_app`, `prova_mattonelle_app`, `prova_app` (avvio completo, esecuzione, AI con un server API simulato).
`tests\schermata.pit [scuro|chiaro]` salva schermate in `docs\`.
