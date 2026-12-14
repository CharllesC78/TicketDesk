# TicketDesk
# TicketDesk

**TicketDesk** on interaktiivinen, tekstipohjainen IT-tukipyyntöjen (tikettien) hallintasovellus, joka toimii komentorivillä. Sovelluksen avulla käyttäjä voi luoda uusia tukipyyntöjä, listata ne kiireellisyysjärjestyksessä, päivittää niiden tilaa, hakea tikettejä hakusanalla, poistaa niitä sekä tarkastella yhteenvetotilastoja.

Tiketit tallennetaan automaattisesti paikalliseen `tickets.json`-tiedostoon, jolloin tiedot säilyvät ohjelman ajokertojen välillä.

## Ominaisuudet
* **Tiketin luonti:** Lisää uusi tukipyyntö otsikolla, asiakkaan nimellä, prioriteetilla (`low`, `medium`, `high`) ja aikaleimalla.
* **Listaus kiireellisyyden mukaan:** Näyttää tiketit siten, että kiireellisimmät (`high`) näkyvät ensin.
* **Tilan päivitys:** Mahdollistaa tiketin tilan vaihtamisen (`open`, `in progress`, `closed`) tiketin tunnisteen perusteella.
* **Haku:** Etsii tikettejä hakusanalla otsikosta tai asiakkaan nimestä (kirjainkoosta riippumatta).
* **Poisto:** Poistaa valitun tiketin varmistuksen jälkeen.
* **Tilastot:** Laskee tikettien kokonaismäärän sekä määrät tiloittain ja prioriteeteittain.

## Toteutus ja rakenne
Sovellus on toteutettu Pythonilla ja jaettu selkeisiin, yksittäistä vastuuta hoitaviin funktioihin sekä apufunktioihin:

* **Tiedostonhallinta ja tunnisteet:** `load_tickets()`, `save_tickets()` ja `next_id()` huolehtivat JSON-tallennuksesta, virhetilanteista sekä seuraavan vapaan juoksevan ID:n muodostamisesta.
* **Syötteiden validointi ja tulostus:** `ask_choice()`, `ask_id()` ja `print_ticket()` varmistavat kelvolliset valinnat ja ID-syötteet sekä muotoilevat tikettirivit siististi.
* **Toiminnallisuudet:** `add_ticket()`, `list_tickets()`, `update_status()`, `search_tickets()`, `delete_ticket()` ja `show_stats()` toteuttavat valikon päätoiminnot.
* **Pääsilmukka:** `print_menu()` ja `main()` ohjaavat sovelluksen valikkoluuppia ja yhdistävät valinnat vastaaviin funktioihin.

Tietorakenteina käytetään listoja (`PRIORITIES`, `STATUSES`, tikettikokoelma) ja sanakirjoja (yksittäiset tiketit sekä valikon `actions`-kuvaus). Koodissa on hyödynnetty `while`- ja `for`-silmukoita, ehtolauseita sekä docstring-kommentteja.

## Vuokaavio
Alla on kaavio sovelluksen toimintalogiikasta ja valikkopolusta:

![TicketDesk-vuokaavio](docs/flowchart.png)

*(Korvaa yllä oleva polku tarvittaessa omalla vuokaaviotiedostollasi, esim. `flowchart.png`.)*

## Käynnistysohje
1. Varmista, että koneelle on asennettu **Python 3** (sekä halutessasi Visual Studio Code ja Git).
2. Kloonaa projekti GitHubista omalle koneellesi:
   ```bash
   git clone <REPOSITORION_URL>
   cd <PROJEKTIKANSION_NIMI>
   ```
3. Käynnistä sovellus terminaalissa tai VS Coden päätteessä:
   ```bash
   python main.py
   ```
   *(Joissakin ympäristöissä komento voi olla `python3 main.py`.)*
4. Seuraa ruudulla näkyvää valikkoa ja syötä haluamasi toiminnon numero (`1–6` tai `0` lopettamiseen). Sovellus luo `tickets.json`-tiedoston automaattisesti, kun ensimmäinen tiketti tallennetaan.

## Dokumentaatio (PyDoc)
Ohjelmakoodin docstring-kommenteista voi generoida HTML-muotoisen PyDoc-dokumentin komennolla:
```bash
python -m pydoc -w main
```

## Demovideo
Katso esittelyvideo, jossa käydään läpi sovelluksen toiminta ja ohjelmakoodin rakenne:

* **YouTube-demovideo:** [TicketDesk – Esittely ja koodin läpikäynti](https://www.youtube.com/watch?v=ESIMERKKI)

## Tekijät ja kurssi
* **Tekijät:** Charlles Costa ja Durgam Kharal
* **Kurssi:** Ohjelmoinnin perusteet ND00CC06-3005 
