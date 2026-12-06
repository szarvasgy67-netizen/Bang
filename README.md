# 🤠 Vadnyugati Párbaj (Bang! Kártyajáték Szimulátor)

A klasszikus **Bang!** vadnyugati kártyajáték logikájára épülő, böngészőben futó interaktív stratégiai játék **Python** és **Streamlit** alapokon. Lépj a **Seriff** csizmájába, figyeld a többi játékos lépéseit, és derítsd ki, ki a szövetségesed és ki az ellenséged!

---

## 🎯 Játékmenet és Szerepek (5 fős felállás)

A játékban te irányítod a **⭐ Seriffet**, míg a másik 4 vadnyugati karaktert mesterséges intelligencia vezérli **titkos szerepekkel**:

* **⭐ Seriff (Te – 5 ❤️):** Felfedett szerep. Célod: minden Banditát és a Renegátot is kiiktatni. *(Vigyázat: ha véletlenül a saját Seriffhelyettesedet lövöd le, büntetésből eldobod az összes lapodat!)*
* **🛡️ Seriffhelyettes (1 fő – 4 ❤️):** Titkos szerep. Segít neked a Banditák és a Renegát elleni harcban.
* **🤠 Bandita (2 fő – 4 ❤️):** Titkos szerep. Céljuk, hogy közös erővel likvidálják a Seriffet.
* **🎭 Renegát (1 fő – 4 ❤️):** Titkos szerep. Célja utolsóként életben maradni – előbb segít kiiktatni a Banditákat, majd a végjátékban ellened fordul.

---

## 🃏 Kártyák és Felszerelések

* **💥 BANG!:** Lövés egy lőtávon belüli célpontra (körönként legfeljebb 1 db játszható ki, kivéve *Volcanic* ismétlőpuskával).
* **🛡️ NEM TALÁLT!:** Automatikusan aktiválódik, és kivéd egy beérkező lövést.
* **🍺 SÖR / 🍻 KOCSMA:** Életpontot gyógyít (a Sör halálos találatnál is automatikusan megment!).
* **🐎 POSTAKOCSI:** +2 lap húzása azonnal.
* **🤏 PÁNIK! / 💣 CAT BALOU:** Laphúzás (1-es távolságon belül) vagy lap eldobatása bármelyik ellenféltől.
* **🔫 GÉPPUSKA / 🪶 INDIÁNOK!:** Minden más játékost egyszerre érő támadás.
* **🎯 Fegyverek (*Volcanic, Schofield, Remington, Winchester*):** Megnövelik a lőtávodat (1-től 5-ig) vagy feloldják a körönkénti lövéskorlátot.
* **🛢️ HORDÓ / 🐴 MUSZTÁNG:** Védelmi felszerelések (50%-os kitérés, illetve +1 távolsági védelem).

---

## 🚀 Telepítés és Futtatás helyben

1. Klónozd a repót:
   ```bash
   git clone https://github.com
   cd vadnyugati-parbaj-bang
   ```
2. Telepítsd a függőséget:
   ```bash
   pip install -r requirements.txt
   ```
3. Indítsd el az alkalmazást:
   ```bash
   streamlit run app.py
   ```

---

## 📁 Fájlstruktúra

* `app.py` – A teljes játéklogika, az AI ellenfelek döntési algoritmusa és a Streamlit felület.
* `requirements.txt` – A futtatáshoz szükséges Python csomag (`streamlit`).
* `README.md` – Projekt dokumentáció és játékszabályzat.
# Bang
Bank játék szimulációja
