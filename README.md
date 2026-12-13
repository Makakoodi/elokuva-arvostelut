# Elokuva-arvostelut

Käyttäjät jakavat elokuvaesittelyjä ja arvostelevat elokuvia. Pääasiallinen tietokohde on elokuvaesittely ja toissijainen tietokohde on siihen liittyvä arvostelu. Sovellus käyttää Pythonia, Flaskia ja SQLitea.

## Sovelluksen toiminnot

- Käyttäjä voi luoda tunnuksen sekä kirjautua sisään ja ulos.
- Kirjautunut käyttäjä voi lisätä, muokata ja poistaa omia esittelyjään. Esittelyssä näkyvät elokuvan nimi, ohjaaja, julkaisuvuosi ja kuvaus.
- Elokuvalle voi valita useita lajityyppejä ja valmistusmaita tietokannan vaihtoehdoista. Lisäksi voi kirjoittaa yhden muun lajityypin ja yhden muun valmistusmaan (enintään 60 merkkiä kumpikin). Nämä tiedot näkyvät vain kyseisen elokuvan luokissa ja toimivat myös haussa. Elokuvia voi selata ja hakea nimellä, ohjaajalla, kuvauksella, lajityypillä tai maalla.
- Käyttäjä voi arvostella oman tai toisen lisäämän elokuvan tekstillä ja arvosanalla 1–5. Käyttäjällä voi olla yksi arvostelu elokuvaa kohden. Oman arvostelun voi muokata tai poistaa. Elokuvasivulla näkyvät arvostelut ja niiden keskiarvo.
- Käyttäjänimestä avautuva profiili näyttää käyttäjän lisäämät esittelyt sekä esittelyjen ja arvostelujen määrät. Profiilissa näkyvät myös käyttäjän arvostelut suurimmasta arvosanasta pienimpään.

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

Kokeile myös lisätä elokuvalle muu lajityyppi Neo-noir ja muu valmistusmaa Islanti. Hae elokuva sanalla Islanti ja tarkista, että molemmat tiedot näkyvät muokkauslomakkeella. Arvostele kaksi eri elokuvaa arvosanoilla 2 ja 4. Avaa profiilisi toisella tunnuksella. Tarkista, että 4/5 näkyy ensin. Nosta ensimmäisen elokuvan arvosana omalla tunnuksellasi viiteen ja tarkista, että järjestys vaihtui.

### Testaa kahden käyttäjän oikeudet ja tilastot

Avaa sovellus tavalliseen selainikkunaan ja yksityiseen ikkunaan. Käytä kummassakin eri tunnusta, jotta voit pitää molemmat kirjautuneina samaan aikaan.

1. Lisää ensimmäisellä tunnuksella uusi elokuva ja anna sille oma arvostelu arvosanalla 2. Hae sama elokuva toisessa ikkunassa ja anna sille arvosana 4 sekä oma arvosteluteksti. Molempien arvostelujen ja keskiarvon 3,0 pitäisi näkyä.
2. Avaa kummankin käyttäjän profiili elokuvasivun nimilinkeistä. Elokuvan pitäisi näkyä lisääjän profiilissa. Kummankin käyttäjän arvostelumäärän pitäisi kasvaa yhdellä.
3. Kopioi elokuvan Muokkaa-linkin osoite ensimmäisestä ikkunasta ja avaa se toisessa. Sovelluksen pitäisi kertoa, ettei käyttäjällä ole oikeutta toimintoon.
4. Poista toisella tunnuksella oma arvostelu. Päivitä ensimmäinen ikkuna. Ensimmäisen arvostelun pitäisi edelleen näkyä ja keskiarvon olla 2,0.
5. Poista lopuksi luomasi testielokuva ensimmäisellä tunnuksella. Tarkista, että se poistui hausta ja lisääjän profiilista ja että myös siihen liittyvä arvostelu poistui.

## Elokuvalistan testiaineisto

Aja uudessa projektikopiossa ennen tietokannan alustusta `python seed.py database.db`. Komento luo 45 testielokuvaa ja 1000 esimerkkikäyttäjää ja toimii vain uudella tiedostonimellä. Luo kirjautumista varten oma tunnus. Hae sanalla Testielokuva ja selaa kolmea tulossivua. Sivukoko on 20 elokuvaa. Listalla näkyvät arvosanojen keskiarvo ja määrä.

## Suorituskyky

Testasin Flaskin testiasiakkaalla sivua `/users/1` erillisessä SQLite-kannassa, jossa oli 1000 käyttäjää, 100 000 elokuvaa ja 100 elokuvaa profiilia kohden. Arvosteluja ei ollut. Aineiston voi luoda komennolla `python seed.py mittaus.db --movies 100000`. Mittasin koko HTML-vastauksen muodostamisen samassa prosessissa: yksi lämmittelykutsu ja 30 mitattua kutsua kummassakin tilanteessa. Ilman indeksiä mediaani oli 4,50 ms. Kun lisäsin indeksin `movies_by_user` sarakkeelle `movies.user_id`, mediaani oli 1,26 ms. Indeksi auttaa hakemaan yhden käyttäjän elokuvat selaamatta koko elokuvataulua. Ajat ovat testiympäristökohtaisia.

[Pylint-raportti](pylint-report.md)
