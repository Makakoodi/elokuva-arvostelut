# Pylint

Ajoin Pylintin versiolla 4.2.0 projektin juuressa komennolla `python -m pylint --reports=n --persistent=n *.py`. Pylint on kehitystyökalu. Sovelluksen käynnistämiseen riittää Flask.

- C0114 ja C0116: moduulit ja lyhyet reitti- ja tietokantafunktiot on nimetty niiden tehtävän mukaan. Säilytin kurssimateriaalin tiiviin rakenteen. Testiaineiston luonti on dokumentoitu, koska sen tiedostokäsittelyllä on käyttäjälle merkitystä.
- R0913 ja R0917: elokuvan lisäys ja muokkaus saavat yksittäiset tallennettavat tiedot sekä omistajan tunnisteen. Nykyiset kutsujat välittävät kentät suoraan. Erillinen tietorakenne lisäisi tähän versioon uuden rajapinnan.

## Tuloste

```text
************* Module app
app.py:1:0: C0114: Missing module docstring (missing-module-docstring)
app.py:22:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:28:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:38:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:43:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:50:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:55:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:65:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:81:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:98:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:117:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:150:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:171:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:177:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:185:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:190:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:212:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:222:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:250:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:283:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:298:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module db
db.py:1:0: C0114: Missing module docstring (missing-module-docstring)
db.py:7:0: C0116: Missing function or method docstring (missing-function-docstring)
db.py:17:0: C0116: Missing function or method docstring (missing-function-docstring)
db.py:23:0: C0116: Missing function or method docstring (missing-function-docstring)
db.py:28:0: C0116: Missing function or method docstring (missing-function-docstring)
db.py:32:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module movies
movies.py:1:0: C0114: Missing module docstring (missing-module-docstring)
movies.py:4:0: C0116: Missing function or method docstring (missing-function-docstring)
movies.py:26:0: C0116: Missing function or method docstring (missing-function-docstring)
movies.py:37:0: C0116: Missing function or method docstring (missing-function-docstring)
movies.py:37:0: R0913: Too many arguments (6/5) (too-many-arguments)
movies.py:37:0: R0917: Too many positional arguments (6/5) (too-many-positional-arguments)
movies.py:49:0: C0116: Missing function or method docstring (missing-function-docstring)
movies.py:49:0: R0913: Too many arguments (7/5) (too-many-arguments)
movies.py:49:0: R0917: Too many positional arguments (7/5) (too-many-positional-arguments)
movies.py:63:0: C0116: Missing function or method docstring (missing-function-docstring)
movies.py:68:0: C0116: Missing function or method docstring (missing-function-docstring)
movies.py:78:0: C0116: Missing function or method docstring (missing-function-docstring)
movies.py:85:0: C0116: Missing function or method docstring (missing-function-docstring)
movies.py:89:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module reviews
reviews.py:1:0: C0114: Missing module docstring (missing-module-docstring)
reviews.py:4:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:15:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:25:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module users
users.py:1:0: C0114: Missing module docstring (missing-module-docstring)
users.py:6:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:11:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:17:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:25:0: C0116: Missing function or method docstring (missing-function-docstring)

----------------------------------------------------------------------
Your code has been rated at 8.37/10 -- below fail-under threshold (10)
```
