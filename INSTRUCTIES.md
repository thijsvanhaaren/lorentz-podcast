# Wekelijkse aflevering maken

1. **Mail zoeken.** Gmail: `from:no-reply@somtoday.nl subject:Nieuwsupdate newer_than:8d`. Sla over als het weeknummer al in episodes.json staat.

2. **Inhoud ophalen.** Mailtekst lezen en alle PDF-bijlagen downloaden.
   - Tekst: `pdftotext -layout`.
   - Links achter linkteksten: met pypdf (`/Annots` → `/A` → `/URI`). Ook posters kunnen links bevatten die niet in de tekst staan.

3. **Luistertekst schrijven** in `scripts/<jaar>-wk<NN>.txt`, in dezelfde stijl als `scripts/2026-wk49.txt`:
   - Opening: "Lorentz Lyceum. Nieuwsupdate week ..., verstuurd op ...".
   - Dan: "Eerst: wat moet je doen deze week." met de concrete acties voor ouders/leerlingen (ophalen, aanmelden, meenemen, inleveren, met datum), als "Ten eerste ... Ten tweede ...". Geen acties: "Deze week hoef je niets te doen." Hoort er een link bij, zeg dat die in de beschrijving van de aflevering staat.
   - Dan het overzicht van onderwerpen, genummerd, en de onderwerpen zelf.
   - Alles uit mail én bijlagen meenemen; tabellen omzetten naar zinnen; getallen, data en tijden voluit (drieëntwintig november, half twee); e-mailadressen als "info at lorentzlyceum punt n l".
   - Aanspreekvorm: "je".
   - Geen namen van leerlingen of leerlingnummers. Niets verzinnen. Tegenstrijdigheden (tussen mail en bijlage, of met eerdere updates) benoemen.
   - Afsluiten met "Einde van de nieuwsupdate."

4. **episodes.json** — nieuwe entry:
   - `id`: `JJJJ-wkNN`
   - `title`: "Nieuwsupdate week NN-JJJJ"
   - `date`: moment van publiceren (nu), ISO met tijdzone Europe/Amsterdam, zodat de aflevering bovenaan in de podcast-app staat. De verzenddatum van de mail staat alleen in de luistertekst.
   - `summary`: één regel
   - `actions`: dezelfde actiepunten als in de luistertekst, als korte zinnen
   - `links`: lijst `{label, url}` met alle links uit mail en bijlagen (mailto mag)

5. **dates.json** (agenda-feed) — alle concrete data uit mail en bijlagen, zie bestaande entries:
   - `id`: `JJJJ-MM-DD-kort-onderwerp`
   - `date`; optioneel `end` (laatste dag, bij meerdaags) of `start`/`stop` (HH:MM, Nederlandse tijd)
   - `title` kort; `description` met wat je moet doen/meenemen en eventuele tegenstrijdigheden; optioneel `location`; `source` = afleverings-id
   - Bestaat de afspraak al: bijwerken, geen dubbele. Datum gewijzigd: aanpassen en in de description vermelden.
   - Geen namen van leerlingen.

6. **Bouwen en publiceren.** `./make_episode.sh <id>` (maakt mp3, feed.xml en agenda.ics), daarna commit + push naar main.

## Wat er in de repo staat

- `feed.xml` — podcastfeed: https://thijsvanhaaren.github.io/lorentz-podcast/feed.xml
- `agenda.ics` — agenda-feed: https://thijsvanhaaren.github.io/lorentz-podcast/agenda.ics
- Stem: Vlaamse piper-stem `nl-rdh-medium`. Staat er een `.onnx` + `.onnx.json` in `voices/`, dan wordt die gebruikt.
- Audio-URL's in de feed krijgen `?v=<hash>`, zodat apps een herziene aflevering opnieuw ophalen.
