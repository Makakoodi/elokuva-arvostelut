# Elokuva-arvostelut

Sovelluksessa käyttäjät jakavat elokuvaesittelyjä. Esittelyssä näkyvät elokuvan nimi, ohjaaja, julkaisuvuosi ja kuvaus. Sovellus käyttää Pythonia, Flaskia ja SQLitea.

## Välipalautus 2

- Käyttäjä voi luoda tunnuksen sekä kirjautua sisään ja ulos.
- Kirjautunut käyttäjä voi lisätä esittelyjä sekä muokata ja poistaa omiaan.
- Kaikki voivat selata elokuvaesittelyjä ja hakea niitä nimen, ohjaajan tai kuvauksen perusteella.

Käyttäjäsivut, lajityyppi- ja valmistusmaaluokittelut sekä elokuvien arvostelut lisätään myöhemmin.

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

Avaa selaimessa [http://127.0.0.1:5000](http://127.0.0.1:5000). `init-db` luo paikallisen `database.db`-tiedoston `schema.sql`-tiedostosta. Tietokanta on aluksi tyhjä ja säilyy, kun pysäytät palvelimen. Seuraavalla käynnistyskerralla aktivoi virtuaaliympäristö ja aja `python -m flask --app app run`.

## Kokeile toimintoja

1. Luo tunnus ja kirjaudu sisään. Salasanassa pitää olla vähintään kahdeksan merkkiä.
2. Lisää elokuva lomakkeella. Valitse vuosi väliltä 1800–2100. Tallennuksen jälkeen elokuva näkyy omalla sivullaan ja etusivun listalla.
3. Hae elokuvaa esimerkiksi ohjaajan nimellä. Avaa esittely ja muuta sen kuvausta.
4. Kirjaudu ulos ja luo toinen tunnus. Tarkista, että voit edelleen nähdä ensimmäisen tunnuksen elokuvan ja että muokkaus- ja poistopainikkeet näkyvät vain esittelyn lisääjälle.
5. Palaa ensimmäiselle tunnukselle ja poista esittely. Tarkista, että se poistuu myös hakutuloksista.
