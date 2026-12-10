# Planering

Planera innan du skriver kod. Här bestämmer du vad ditt spel ska vara, hur kampen fungerar och
vilka kort du bygger det med. Visa planen och korten för läraren innan du börjar koda.

## Mitt spel

Kraven är samma för alla. Vad gör ditt spel till ditt? Vem är du, vem slåss du mot, och var? Vad
kan spelaren välja mellan varje tur? Finns det en regel som bara ditt spel har?

Skriv några meningar. Idén får ändras längs vägen, och då skriver du vad du ändrade i faser.md.

## Fyra frågor planen ska svara på

Tänk igenom dessa steg på samma sätt som vi har gjort spårningen tillsammans på tavlan. Vilka variabler behöver du? Vilka villkor? Vad ska de göra? Vad sker i nästa steg/rad?

1. Var börjar programmet, och vad finns innan första turen?
Programmet frågar efter namnet och sedan frågar om man vill ha en genomgång/tutorial om hur spelet funkar.
2. Vad händer inuti en tur, i vilken ordning?
Spelaren kan slå eller heala och efter det kan fienden antingen attackera eller heala.
3. Vad avgör om det blir en tur till?
Hela spelets logik är i en while true loop så det fortsätter tills någons hp är 0 eller under som då kallar en funktion som slutar programmet och visar vem som van.
4. Vad händer efter sista turen?
Det skrivs ut vem som van eller möjligtvis en lite animation.

## Min plan

Rita ett flödesschema på papper och lägg in ett foto här, eller skriv pseudokod: programmets steg
med vanliga ord, en rad per steg, utan att bry dig om Python.


[Start] --> [input: namn] --> while hp > 0 ([spelare attackerar eller healar] --> [fiende attackerar eller healar]) --> [slutanimation eller en simple print om vem som vann]


(Foto av flödesschemat, eller pseudokoden.)

## Mönster jag tror att jag behöver

Gå igenom Mönsterkortet med planen framför dig. Vilka mönster känner du igen?

-

## Mina kort

Kravkorten på brädet säger _vad_ spelet ska klara. De är för stora med flit, och du gör om dem till
dina egna kort, de som säger _hur_ du bygger det. Två sorters kort:

- **Delar av kraven.** Varje kravkort blir några mindre kort.
- **Mitt spel.** Minst två kort med dina egna idéer från första rubriken.

Ett bra kort ryms i en lektion, slutar med något du kan köra och se, och har ett namn som duger som
commitmeddelande. Exempel:

> **Slumpad skada:** spelarens skada slumpas mellan 5 och 15. Kör fem gånger, skadan ska variera.

"Gör kampen" är inget kort, det är fem. Vet du inte hur du ska dela upp kampen, titta på stegen på
kurswebben och gör dem till dina kort.

Skriv listan här och skapa korten efteråt, eller direkt som kort.

- a
- b
