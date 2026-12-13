# Pylint

Ajoin Pylintin versiolla 4.2.0 projektin juuressa komennolla `python -m pylint --reports=n --persistent=n *.py`. Pylint on kehitystyökalu. Sovelluksen käynnistämiseen riittää Flask.

- C0114 ja C0116: moduulit ja lyhyet reitti- ja tietokantafunktiot on nimetty niiden tehtävän mukaan. Säilytin kurssimateriaalin tiiviin rakenteen. Testiaineiston luonti on dokumentoitu, koska sen tiedostokäsittelyllä on käyttäjälle merkitystä.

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
app.py:77:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:96:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:113:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:132:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:165:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:186:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:192:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:203:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:208:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:230:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:240:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:265:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:298:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:313:0: C0116: Missing function or method docstring (missing-function-docstring)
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
movies.py:30:0: C0116: Missing function or method docstring (missing-function-docstring)
movies.py:41:0: C0116: Missing function or method docstring (missing-function-docstring)
movies.py:54:0: C0116: Missing function or method docstring (missing-function-docstring)
movies.py:70:0: C0116: Missing function or method docstring (missing-function-docstring)
movies.py:75:0: C0116: Missing function or method docstring (missing-function-docstring)
movies.py:85:0: C0116: Missing function or method docstring (missing-function-docstring)
movies.py:96:0: C0116: Missing function or method docstring (missing-function-docstring)
movies.py:100:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module reviews
reviews.py:1:0: C0114: Missing module docstring (missing-module-docstring)
reviews.py:4:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:15:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:25:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:30:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module users
users.py:1:0: C0114: Missing module docstring (missing-module-docstring)
users.py:6:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:11:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:17:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:25:0: C0116: Missing function or method docstring (missing-function-docstring)

----------------------------------------------------------------------
Your code has been rated at 8.55/10 -- below fail-under threshold (10)
```
