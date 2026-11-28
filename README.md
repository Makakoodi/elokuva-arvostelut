# Elokuva-arvostelut

Käyttäjät jakavat elokuvaesittelyjä ja arvostelevat elokuvia. Pääasiallinen tietokohde on elokuvaesittely ja toissijainen tietokohde on siihen liittyvä arvostelu. Sovellus käyttää Pythonia, Flaskia ja SQLitea.

## Sovelluksen toiminnot

- Käyttäjä voi luoda tunnuksen sekä kirjautua sisään ja ulos.
- Kirjautunut käyttäjä voi lisätä, muokata ja poistaa omia esittelyjään. Esittelyssä näkyvät elokuvan nimi, ohjaaja, julkaisuvuosi ja kuvaus.
- Elokuvalle voi valita useita lajityyppejä ja valmistusmaita tietokannan vaihtoehdoista. Elokuvia voi selata ja hakea nimellä, ohjaajalla, kuvauksella, lajityypillä tai maalla.
- Käyttäjä voi arvostella oman tai toisen lisäämän elokuvan tekstillä ja arvosanalla 1–5. Käyttäjällä voi olla yksi arvostelu elokuvaa kohden. Oman arvostelun voi muokata tai poistaa. Elokuvasivulla näkyvät arvostelut ja niiden keskiarvo.
- Käyttäjänimestä avautuva profiili näyttää käyttäjän lisäämät esittelyt sekä esittelyjen ja arvostelujen määrät.

## Käynnistä omalla koneella

Tarvitset Python 3.12:n ja Gitin. Aja komennot Windowsissa Git Bashissa. Jos olet jo kloonannut repositorion, siirry projektikansioon ja jatka virtuaaliympäristön luomisesta.

```bash
git clone https://github.com/Makakoodi/elokuva-arvostelut.git
cd elokuva-arvostelut
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
python -m flask --app app init-db
python -m flask --app app run
```

Linuxissa ja macOS:ssä käytä virtuaaliympäristön luomiseen `python3 -m venv .venv` ja aktivointiin `source .venv/bin/activate`. Muut komennot ovat samat.

Avaa selaimessa [http://127.0.0.1:5000](http://127.0.0.1:5000). `init-db` luo paikallisen `database.db`-tiedoston `schema.sql`-tiedostosta. Jos päivität aiempaa versiota, aja sama init-db-komento kerran. Se säilyttää vanhat tunnukset ja elokuvat sekä lisää uudet taulut ja luokitteluvaihtoehdot. Uudessa tietokannassa käyttäjien sisältö on aluksi tyhjä ja säilyy, kun pysäytät palvelimen. Seuraavalla käynnistyskerralla aktivoi virtuaaliympäristö ja aja `python -m flask --app app run`.

## Kokeile toimintoja

1. Luo tunnus ja lisää elokuva. Valitse esimerkiksi lajityypit Draama ja Komedia sekä valmistusmaa Suomi. Avaa esittely, tarkista valinnat ja hae elokuvaa sanalla Komedia.
2. Avaa lisääjän profiili käyttäjänimestä. Tarkista esittelyjen määrä ja linkki elokuvaan.
3. Kirjaudu toisella tunnuksella ja arvostele ensimmäisen käyttäjän elokuva. Kokeile ensin tyhjää lomaketta ja anna sitten teksti ja arvosana 4. Tarkista elokuvasivun keskiarvo ja arvostelijan profiilin laskuri.
4. Muuta arvosanaksi 5 ja poista sitten oma arvostelusi. Tarkista keskiarvo ja profiilin laskuri uudelleen.
5. Kirjaudu ensimmäisellä tunnuksella, muokkaa elokuvan luokitteluja ja poista lopuksi esittely. Tarkista, että se poistuu myös profiilista ja hakutuloksista.

## To do

- Käyttökokemuksen optimointi ja tehdä sivusta vähän intuitiivisempi
