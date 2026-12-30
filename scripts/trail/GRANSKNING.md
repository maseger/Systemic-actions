# Granskning av quizbilderna

Mattias bad 2026-12-30 om att alla äldre quiz gås igenom, med 2–3 förlagor och en detaljerad beskrivning till varje ny bild.

## Så här görs ett quiz
1. Titta på alla 20 bilder i `assets/<slug>/bild/`.
2. Samla foton av den verkliga platsen med `scripts/trail/forlagor.py` (sökning, `Category:Namn` eller `sv:artik=Artikelnamn`). Välj 2–3 per bild som visar samma motiv, helst från olika håll. Kontrollera att fotot verkligen visar platsen: samma namn finns ofta på flera ställen. Finns inga på Commons: kommunens, länsstyrelsens eller platsens egen sajt.
3. Bedöm varje bild: form, antal torn, våningar och fönsterrader, tak, material, färg, läge mot vatten, berg och omgivning. Rätt plats till rätt del. Inget påhittat. Stämmer bilden behålls den, och förlagorna skrivs in i `motiv.json` ändå.
4. Avviker den: skriv en detaljerad beskrivning på engelska av det fotona visar (vy, form, antal, material, färg, omgivning, och vad som inte ska vara med) och gör en ny bild. Jämför den med förlagorna. Högst tre försök, sedan en annan vy av samma plats.
5. `scripts/trail/nya_bilder.py <slug> <mapp> <motiv.json>`, `scripts/trail/prov.py <slug> grupp`, och `kort.py` + `VERSION` i `startsidor.py` om delningsbilden är bytt.
6. Bocka av quizet nedan, i samma PR.

Bilder av djur, växter, inredning och hantverk räknas också: rätt art, rätt föremål, rätt rum. Finns det inget foto av ett motiv, byt till ett motiv på platsen som går att belägga. Återge inte konstverk: måla platsen.

## Läge
- [x] chicago-trail (2026-12-30, 19 nya bilder; floddelen har egna ledtrådsbilder)
- [x] detroit-trail (2026-12-30, 17 nya bilder)
- [ ] uppsalasparet (påbörjad 2026-12-30: 18 nya bilder är beställda, 17 ligger på Google Drive. Motiv, förlagor och Drive-id står i `scripts/trail/granskning/uppsalasparet.json`. Kvar: domkyrkan-a görs om, tornen blev för låga (ny beskrivning finns, sök `uppsalasparet-domkyrkan-a2` på Drive); ekebybruk-a och -f behöver en andra förlaga var; hämta och jämför alla 17 med förlagorna en sista gång, lägg in, prova. kungsangen-a och -f är kvar från förr: granska mot foton av kungsängsliljan)
- [ ] solnasparet
- [ ] norrmalmssparet
- [ ] sodersparet
- [ ] ostermalmssparet
- [ ] nackasparet
- [ ] lidingosparet
- [ ] ekerosparet
- [ ] sigtunasparet
- [ ] danderydssparet (elva platser)
- [ ] gotlandssparet
- [ ] gavlesparet
- [ ] varmdosparet
- [ ] tyresosparet
- [ ] siljanssparet
- [ ] vallentunasparet
- [ ] fagerstasparet
- [ ] saterhedemorasparet
- [ ] adalssparet
- [ ] vaddosparet
- [ ] vretasparet
- [ ] boston-trail (17 av 20 är redan gjorda efter foton; kontrollera constitution-f, fenway-f och gardner-f)
- [ ] seattle-trail (gasworks och locks bygger på få foton)
- [ ] los-angeles-trail (gjord efter foton; stickprov)
- [ ] san-diego-trail (midway-f är inte jämförd)
