# Wekelijkse aflevering maken

1. Zoek in Gmail: `from:no-reply@somtoday.nl subject:Nieuwsupdate newer_than:8d`. Sla over als het weeknummer al in episodes.json staat.
2. Haal de mailtekst op en download alle PDF-bijlagen; extraheer tekst met `pdftotext -layout`.
3. Schrijf `scripts/<jaar>-wk<NN>.txt`: een Nederlandse luistertekst in dezelfde stijl als `scripts/2026-wk47.txt`:
   - Opening: "Lorentz Lyceum. Nieuwsupdate week ..., verstuurd op ...". Daarna "Eerst: wat moet je doen deze week." met de concrete acties voor ouders/leerlingen (ophalen, aanmelden, meenemen, inleveren, met datum), als "Ten eerste ... Ten tweede ...". Geen acties: zeg "Deze week hoef je niets te doen." Noemt het actiepunt een link, zeg dat die in de beschrijving van de aflevering staat. Daarna overzicht van onderwerpen, genummerd.
   - Alles uit mail én bijlagen meenemen; tabellen omzetten naar zinnen; getallen, data en tijden voluit schrijven (drieëntwintig november, half twee); e-mailadressen als "info at lorentzlyceum punt n l".
   - Geen namen van leerlingen of leerlingnummers. Niets verzinnen. Tegenstrijdigheden tussen mail en bijlage benoemen.
   - Afsluiten met "Einde van de nieuwsupdate."
4. Voeg een entry toe aan episodes.json (id, title "Nieuwsupdate week NN-JJJJ", date = moment van publiceren, nu, in ISO met tijdzone Europe/Amsterdam, zodat de aflevering bovenaan in de podcast-app staat; de verzenddatum van de mail staat alleen in de luistertekst, summary één regel, `actions` = lijst met dezelfde actiepunten als korte zinnen, `links` = lijst {label, url} met alle links uit mail en bijlagen; haal ook de links achter linkteksten uit de PDF's (bv. met pypdf: /Annots → /A → /URI), mailto-links mogen).
5. Voeg alle concrete data uit mail én bijlagen toe aan `dates.json` (agenda-feed, zie bestaande entries): id `JJJJ-MM-DD-kort-onderwerp`, `date`, optioneel `end` (laatste dag, meerdaags) of `start`/`stop` (HH:MM, Nederlandse tijd), `title` kort, `description` met wat je moet doen/meenemen en eventuele tegenstrijdigheden, optioneel `location`, `source` = afleverings-id. Bestaat een afspraak al (zelfde onderwerp), werk die bij in plaats van een dubbele toe te voegen; is een datum gewijzigd, pas hem aan en noem het in de description. Geen namen van leerlingen.
6. `./make_episode.sh <id>` (bouwt ook agenda.ics) en daarna commit + push naar main.
