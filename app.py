import streamlit as st
import random

st.set_page_config(page_title="Vadnyugati Párbaj – Bang! Szimulátor", page_icon="🤠", layout="wide")

st.title("🤠 Vadnyugati Párbaj (Bang! Kártyajáték)")
st.markdown(
    "Lépj a **⭐ Seriff** csizmájába! A többi 4 játékos szerepe **titkos** (1 Seriffhelyettes, 2 Bandita, 1 Renegát). "
    "Figyeld, ki kire lő, használd a fegyvereidet és a Sör kártyákat, és iktasd ki az összes Banditát és a Renegátot!"
)

with st.expander("📖 Gyors játékszabály (Ha most játszol először Bang!-et)", expanded=False):
    st.markdown(
        "- **Célod (Seriffként):** Öld meg a **2 Banditát** és az **1 Renegátot**! Vigyázz: a **Seriffhelyettes** neked segít (ha véletlenül őt ölöd meg, büntetésből eldobod minden lapodat!).\n"
        "- **Távolság:** Alapból csak a szomszédaidra (1-es távolság) lőhetsz. Fegyverekkel növelheted a lőtávodat, a **Musztáng** ló pedig +1 távolságra tesz téged az ellenfelektől.\n"
        "- **Kártyák:** **BANG!** = Lövés (körönként max. 1, kivéve *Volcanic* fegyverrel) | **NEM TALÁLT!** = Automatikusan kivédi a lövést, ha rád lőnek | **SÖR** = +1 életpont | **PÁNIK!** = Laphúzás 1-es távolságon belül lévő játékostól | **CAT BALOU** = Lap eldobatása bárkitől | **POSTAKOCSI** = +2 lap húzása | **INDIÁNOK! / GÉPPUSKA** = Mindenki másra ható támadás | **HORDÓ** = 50% eséllyel kivédi a lövést."
    )

# ==========================================
# JÁTÉK INICIALIZÁLÁSA ÉS PAKLI GENERÁLÁS
# ==========================================
def letrehoz_pakli():
    lapok = []
    lapok += [{"nev": "BANG!", "tipus": "akcio", "ikon": "💥", "leiras": "Lövés egy lőtávon belüli játékosra (körönként max. 1)."}] * 22
    lapok += [{"nev": "NEM TALÁLT!", "tipus": "vedekezes", "ikon": "🛡️", "leiras": "Automatikusan kivéd egy beérkező BANG! vagy Géppuska lövést."}] * 12
    lapok += [{"nev": "SÖR", "tipus": "akcio", "ikon": "🍺", "leiras": "+1 életpontot gyógyít (max. a kezdő életerődig)."}] * 6
    lapok += [{"nev": "POSTAKOCSI", "tipus": "akcio", "ikon": "🐎", "leiras": "Húzz azonnal 2 új lapot a pakliból!"}] * 3
    lapok += [{"nev": "PÁNIK!", "tipus": "akcio", "ikon": "🤏", "leiras": "Húzz el egy véletlen lapot egy 1-es távolságra lévő játékostól!"}] * 4
    lapok += [{"nev": "CAT BALOU", "tipus": "akcio", "ikon": "💣", "leiras": "Dobass el egy lapot BÁRMELYIK játékossal (távolságtól függetlenül)!"}] * 4
    lapok += [{"nev": "GÉPPUSKA", "tipus": "akcio", "ikon": "🔫", "leiras": "MINDEN más játékosra lő egyszerre (nem számít BANG!-nek)!"}] * 2
    lapok += [{"nev": "INDIÁNOK!", "tipus": "akcio", "ikon": "🪶", "leiras": "Minden más játékos veszít 1 életpontot, ha nincs nála BANG! lap!"}] * 2
    lapok += [{"nev": "KOCSMA", "tipus": "akcio", "ikon": "🍻", "leiras": "Minden játékos (te is!) gyógyul 1 életpontot!"}] * 1
    # Felszerelések (Fegyverek, Hordó, Musztáng)
    lapok += [{"nev": "Volcanic (Fegyver: 1 táv, végtelen BANG!)", "tipus": "fegyver", "tav": 1, "ikon": "🔥", "leiras": "Lőtáv: 1, de bármennyi BANG! lapot kijátszhatsz egy körben!"}] * 2
    lapok += [{"nev": "Schofield (Fegyver: 2 táv)", "tipus": "fegyver", "tav": 2, "ikon": "🔫", "leiras": "Megnöveli a lőtávodat 2-re."}] * 3
    lapok += [{"nev": "Remington (Fegyver: 3 táv)", "tipus": "fegyver", "tav": 3, "ikon": "🎯", "leiras": "Megnöveli a lőtávodat 3-ra."}] * 2
    lapok += [{"nev": "Winchester (Fegyver: 5 táv)", "tipus": "fegyver", "tav": 5, "ikon": "🔭", "leiras": "Mindenkit elérsz az asztalnál (lőtáv: 5)!"}] * 1
    lapok += [{"nev": "HORDÓ (Felszerelés)", "tipus": "felszereles", "ikon": "🛢️", "leiras": "Ha rád lőnek, 50% eséllyel automatikusan kivédi a lövést!"}] * 2
    lapok += [{"nev": "MUSZTÁNG (Felszerelés)", "tipus": "felszereles", "ikon": "🐴", "leiras": "Mindenki +1 távolságra lát téged (nehezebb eltalálni)."}] * 2
    random.shuffle(lapok)
    return lapok

def uj_jatek():
    pakli = letrehoz_pakli()
    bot_szerepek = ["Seriffhelyettes", "Bandita", "Bandita", "Renegát"]
    random.shuffle(bot_szerepek)

    jatekosok = [
        {"id": 0, "nev": "Te (Seriff)", "szerep": "Seriff", "hp": 5, "max_hp": 5, "kez": [], "fegyver": None, "felszerelesek": [], "felfedve": True, "ember": True},
        {"id": 1, "nev": "Billy a Kölyök", "szerep": bot_szerepek[0], "hp": 4, "max_hp": 4, "kez": [], "fegyver": None, "felszerelesek": [], "felfedve": False, "ember": False},
        {"id": 2, "nev": "Calamity Jane", "szerep": bot_szerepek[1], "hp": 4, "max_hp": 4, "kez": [], "fegyver": None, "felszerelesek": [], "felfedve": False, "ember": False},
        {"id": 3, "nev": "Jesse James", "szerep": bot_szerepek[2], "hp": 4, "max_hp": 4, "kez": [], "fegyver": None, "felszerelesek": [], "felfedve": False, "ember": False},
        {"id": 4, "nev": "Butch Cassidy", "szerep": bot_szerepek[3], "hp": 4, "max_hp": 4, "kez": [], "fegyver": None, "felszerelesek": [], "felfedve": False, "ember": False},
    ]

    for j in jatekosok:
        for _ in range(j["hp"]):
            j["kez"].append(pakli.pop())

    # A Seriff (Te) kezd, és már megkapja a kör eleji 2 húzott lapját
    for _ in range(2):
        jatekosok[0]["kez"].append(pakli.pop())

    st.session_state["pakli"] = pakli
    st.session_state["dobopakli"] = []
    st.session_state["jatekosok"] = jatekosok
    st.session_state["bang_kijatszva"] = 0
    st.session_state["kor_szam"] = 1
    st.session_state["naplo"] = ["🌅 **1. kör:** A játék elkezdődött! Te vagy a **⭐ Seriff**, és már felhúztad a kör eleji 2 lapodat."]
    st.session_state["jatek_vege"] = None

if "jatekosok" not in st.session_state:
    uj_jatek()

def huz_lapot(jatekos, db=1):
    for _ in range(db):
        if not st.session_state["pakli"]:
            st.session_state["pakli"] = st.session_state["dobopakli"]
            st.session_state["dobopakli"] = []
            random.shuffle(st.session_state["pakli"])
        if st.session_state["pakli"]:
            jatekos["kez"].append(st.session_state["pakli"].pop())

def tavolsag_szamitas(tamado_id, celpont_id):
    elok = [j["id"] for j in st.session_state["jatekosok"] if j["hp"] > 0]
    if tamado_id not in elok or celpont_id not in elok:
        return 99
    idx1 = elok.index(tamado_id)
    idx2 = elok.index(celpont_id)
    n = len(elok)
    alap_tav = min(abs(idx1 - idx2), n - abs(idx1 - idx2))
    celpont = st.session_state["jatekosok"][celpont_id]
    if "MUSZTÁNG (Felszerelés)" in celpont["felszerelesek"]:
        alap_tav += 1
    return alap_tav

def ellenoriz_gyozelem():
    j_lista = st.session_state["jatekosok"]
    seriff_el = j_lista[0]["hp"] > 0
    elok = [j for j in j_lista if j["hp"] > 0]
    banditak_elnek = any(j["szerep"] == "Bandita" for j in elok)
    renegat_el = any(j["szerep"] == "Renegát" for j in elok)

    if not seriff_el:
        for j in j_lista:
            j["felfedve"] = True
        if len(elok) == 1 and elok[0]["szerep"] == "Renegát":
            st.session_state["jatek_vege"] = "🎭 **A RENEGÁT NYERT!** Utolsóként maradt életben, és legyőzte a Seriffet."
        else:
            st.session_state["jatek_vege"] = "🤠 **A BANDITÁK NYERTEK!** A Seriff elesett a tűzpárbajban."
    elif not banditak_elnek and not renegat_el:
        for j in j_lista:
            j["felfedve"] = True
        st.session_state["jatek_vege"] = "🏆 **GYŐZELEM! A TÖRVÉNY OLDALA NYERT!** Minden Banditát és a Renegátot is kiiktattad!"
# ==========================================
# HARC, VÉDEKEZÉS ÉS AI ELLENFELEK LOGIKÁJA
# ==========================================
def naploz(szoveg):
    st.session_state["naplo"].insert(0, szoveg)

def sebez_jatekos(tamado, celpont, indok="lövés"):
    # Hordó ellenőrzése (50% esély kivédésre)
    if indok in ["BANG!", "GÉPPUSKA"] and "HORDÓ (Felszerelés)" in celpont["felszerelesek"]:
        if random.random() < 0.5:
            naploz(f"🛢️ **{celpont['nev']}** hordója felfogta **{tamado['nev']}** lövését!")
            return

    # Védekező lap keresése (NEM TALÁLT! vagy INDIÁNOK! esetén BANG!)
    vedekezes_lap = "BANG!" if indok == "INDIÁNOK!" else "NEM TALÁLT!"
    van_vedekezes = next((i for i, l in enumerate(celpont["kez"]) if l["nev"] == vedekezes_lap), None)

    if van_vedekezes is not None:
        elhasznalt = celpont["kez"].pop(van_vedekezes)
        st.session_state["dobopakli"].append(elhasznalt)
        naploz(f"🛡️ **{celpont['nev']}** kivédte **{tamado['nev']}** támadását egy **{vedekezes_lap}** lappal!")
        return

    # Találat! Életpont levonása
    celpont["hp"] -= 1
    naploz(f"🩸 **TALÁLAT!** **{tamado['nev']}** megsebezte **{celpont['nev']}** játékost ({indok})! Maradt élete: **{celpont['hp']} ❤️**")

    # Halál esetének kezelése (Sör mentés vagy kiesés)
    if celpont["hp"] <= 0:
        sor_idx = next((i for i, l in enumerate(celpont["kez"]) if l["nev"] == "SÖR"), None)
        elok_szama = sum(1 for j in st.session_state["jatekosok"] if j["hp"] > 0)
        if sor_idx is not None and elok_szama > 2:
            sor_lap = celpont["kez"].pop(sor_idx)
            st.session_state["dobopakli"].append(sor_lap)
            celpont["hp"] = 1
            naploz(f"🍺 **{celpont['nev']}** az utolsó pillanatban megivott egy **SÖRT**, és 1 élettel túlélte!")
        else:
            celpont["hp"] = 0
            celpont["felfedve"] = True
            st.session_state["dobopakli"].extend(celpont["kez"])
            celpont["kez"] = []
            naploz(f"💀 **{celpont['nev']} KIESETT!** Szerepe felfedve: **{celpont['szerep']}**!")

            # Seriffhelyettes megölésének büntetése
            if tamado["szerep"] == "Seriff" and celpont["szerep"] == "Seriffhelyettes":
                st.session_state["dobopakli"].extend(tamado["kez"])
                tamado["kez"] = []
                tamado["fegyver"] = None
                tamado["felszerelesek"] = []
                naploz("⚠️ **BÜNTETÉS!** Megölted a saját Seriffhelyettesedet, ezért minden lapodat eldobtad!")
            # Bandita megölésének jutalma (+3 lap húzása)
            elif celpont["szerep"] == "Bandita" and tamado["hp"] > 0:
                huz_lapot(tamado, 3)
                naploz(f"💰 **FEJPÉNZ!** **{tamado['nev']}** kiiktatott egy Banditát, jutalma **+3 lap**!")

            ellenoriz_gyozelem()
def bot_kor_futtatasa(bot):
    if bot["hp"] <= 0 or st.session_state["jatek_vege"]:
        return

    huz_lapot(bot, 2)
    elok = [j for j in st.session_state["jatekosok"] if j["hp"] > 0 and j["id"] != bot["id"]]
    if not elok:
        return

    seriff = st.session_state["jatekosok"][0]
    if bot["szerep"] == "Bandita":
        celpontok = [seriff] + [j for j in elok if j["id"] != 0]
    elif bot["szerep"] == "Seriffhelyettes":
        celpontok = [j for j in elok if j["id"] != 0]
    else:  # Renegát: előbb a többieket támadja, csak 1v1-ben a Seriffet
        nem_seriffek = [j for j in elok if j["id"] != 0]
        celpontok = nem_seriffek if nem_seriffek else [seriff]

    # 1. Felszerelések és Sör/Postakocsi kijátszása
    uj_kez = []
    for lap in bot["kez"]:
        if lap["tipus"] == "fegyver":
            if bot["fegyver"]:
                st.session_state["dobopakli"].append(bot["fegyver"])
            bot["fegyver"] = lap
            naploz(f"🔫 **{bot['nev']}** felszerelte: **{lap['nev']}**")
        elif lap["tipus"] == "felszereles" and lap["nev"] not in bot["felszerelesek"]:
            bot["felszerelesek"].append(lap["nev"])
            naploz(f"🎒 **{bot['nev']}** kijátszotta: **{lap['nev']}**")
        elif lap["nev"] == "SÖR" and bot["hp"] < bot["max_hp"]:
            bot["hp"] += 1
            st.session_state["dobopakli"].append(lap)
            naploz(f"🍺 **{bot['nev']}** ivott egy SÖRT (+1 ❤️).")
        elif lap["nev"] == "POSTAKOCSI":
            st.session_state["dobopakli"].append(lap)
            huz_lapot(bot, 2)
            naploz(f"🐎 **{bot['nev']}** kijátszotta a POSTAKOCSIT (+2 lap).")
        else:
            uj_kez.append(lap)
    bot["kez"] = uj_kez

    # 2. Támadó lapok kijátszása
    lotav = bot["fegyver"]["tav"] if bot["fegyver"] else 1
    volt_bang = False
    maradek_kez = []

    for lap in bot["kez"]:
        if st.session_state["jatek_vege"]:
            maradek_kez.append(lap)
            continue

        if lap["nev"] == "BANG!" and not volt_bang:
            elérheto = [c for c in celpontok if c["hp"] > 0 and tavolsag_szamitas(bot["id"], c["id"]) <= lotav]
            if elérheto:
                cel = elérheto[0]
                volt_bang = True
                st.session_state["dobopakli"].append(lap)
                naploz(f"💥 **{bot['nev']}** rálőtt **{cel['nev']}** játékosra!")
                sebez_jatekos(bot, cel, "BANG!")
                continue
        elif lap["nev"] in ["GÉPPUSKA", "INDIÁNOK!"]:
            st.session_state["dobopakli"].append(lap)
            naploz(f"{lap['ikon']} **{bot['nev']}** kijátszotta a **{lap['nev']}** lapot mindenkire!")
            for c in [j for j in st.session_state["jatekosok"] if j["hp"] > 0 and j["id"] != bot["id"]]:
                if not st.session_state["jatek_vege"]:
                    sebez_jatekos(bot, c, lap["nev"])
            continue
        elif lap["nev"] == "CAT BALOU" and celpontok:
            cel = next((c for c in celpontok if c["hp"] > 0 and c["kez"]), None)
            if cel:
                st.session_state["dobopakli"].append(lap)
                eldobott = cel["kez"].pop(random.randrange(len(cel["kez"])))
                st.session_state["dobopakli"].append(eldobott)
                naploz(f"💣 **{bot['nev']}** Cat Balou-val eldobatott egy **{eldobott['nev']}** lapot **{cel['nev']}** kezéből!")
                continue

        maradek_kez.append(lap)

    bot["kez"] = maradek_kez
    while len(bot["kez"]) > bot["hp"]:
        st.session_state["dobopakli"].append(bot["kez"].pop())

def kor_vege_es_botok():
    jatekos = st.session_state["jatekosok"][0]
    while len(jatekos["kez"]) > jatekos["hp"]:
        st.session_state["dobopakli"].append(jatekos["kez"].pop())

    for i in range(1, 5):
        if not st.session_state["jatek_vege"]:
            bot_kor_futtatasa(st.session_state["jatekosok"][i])

    if not st.session_state["jatek_vege"]:
        st.session_state["kor_szam"] += 1
        st.session_state["bang_kijatszva"] = 0
        huz_lapot(jatekos, 2)
        naploz(f"🌅 **{st.session_state['kor_szam']}. kör:** Újra te következel! Felhúztál 2 új lapot.")
# ==========================================
# VIZUÁLIS JÁTÉKTÁBLA ÉS VEZÉRLÉS
# ==========================================
if st.button("🔄 Új játék indítása (Új szereposztás)", type="secondary"):
    uj_jatek()
    st.rerun()

if st.session_state["jatek_vege"]:
    st.success(st.session_state["jatek_vege"])

# 1. ELLENFELEK ÁLLAPOTA (FELSŐ SOR)
st.subheader("🏜️ Vadnyugati Asztal (Játékosok állapota)")
cols = st.columns(5)
for idx, j in enumerate(st.session_state["jatekosok"]):
    with cols[idx]:
        szerep_txt = f"⭐ {j['szerep']}" if j["felfedve"] else "❓ Titkos szerep"
        elet_txt = "❤️" * j["hp"] if j["hp"] > 0 else "💀 KIESETT"
        tav_txt = "Te vagy" if idx == 0 else f"Távolság tőled: {tavolsag_szamitas(0, idx)}"

        with st.container(border=True):
            st.markdown(f"**{j['nev']}**")
            st.caption(f"{szerep_txt} | {tav_txt}")
            st.write(f"Élet: {elet_txt} ({j['hp']}/{j['max_hp']})")
            st.write(f"Kézben lévő lapok: **{len(j['kez'])} db**")
            fegyver_nev = j["fegyver"]["nev"].split(" (")[0] if j["fegyver"] else "Colt .45 (1 táv)"
            st.caption(f"🔫 Fegyver: {fegyver_nev}")
            if j["felszerelesek"]:
                st.caption(f"🎒 {', '.join(f.split(' (')[0] for f in j['felszerelesek'])}")

st.markdown("---")

# 2. SAJÁT KEZED ÉS AKCIÓK + ESEMÉNYNAPLÓ
col_kez, col_naplo = st.columns([1.4, 1])

with col_kez:
    jatekos = st.session_state["jatekosok"][0]
    lotav_most = jatekos["fegyver"]["tav"] if jatekos["fegyver"] else 1
    van_volcanic = jatekos["fegyver"] and "Volcanic" in jatekos["fegyver"]["nev"]

    st.subheader(f"🃏 A Te Kezed ({len(jatekos['kez'])} lap | Lőtávod: {lotav_most})")

    if not st.session_state["jatek_vege"] and jatekos["hp"] > 0:
        elok_masok = [j for j in st.session_state["jatekosok"] if j["hp"] > 0 and j["id"] != 0]
        celpont_nevek = [f"{j['nev']} (Táv: {tavolsag_szamitas(0, j['id'])}, Élet: {j['hp']}❤️, Lap: {len(j['kez'])})" for j in elok_masok]
        valasztott_cel_str = st.selectbox("🎯 Válassz célpontot (támadáshoz / Pánikhoz / Cat Balou-hoz):", celpont_nevek)
        cel_id = elok_masok[celpont_nevek.index(valasztott_cel_str)]["id"] if elok_masok else None

        if not jatekos["kez"]:
            st.info("Nincs több kijátszható lapod a kezedben.")
        else:
            for i, lap in enumerate(jatekos["kez"]):
                c_l1, c_l2 = st.columns([3, 1])
                c_l1.markdown(f"**{lap['ikon']} {lap['nev']}** — *{lap['leiras']}*")
                if c_l2.button("Kijátszás", key=f"play_{st.session_state['kor_szam']}_{i}_{lap['nev']}", use_container_width=True):
                    if lap["nev"] == "NEM TALÁLT!":
                        st.warning("A NEM TALÁLT! lapot nem kell külön kijátszani – automatikusan aktiválódik, amikor rád lőnek!")
                    elif lap["nev"] == "BANG!":
                        if st.session_state["bang_kijatszva"] >= 1 and not van_volcanic:
                            st.error("Körönként csak 1 BANG! lapot lőhetsz el (kivéve Volcanic ismétlőpuskával)!")
                        elif cel_id is None or tavolsag_szamitas(0, cel_id) > lotav_most:
                            st.error(f"A célpont túl messze van! (Távolság: {tavolsag_szamitas(0, cel_id)}, Lőtávod: {lotav_most})")
                        else:
                            kijatszott = jatekos["kez"].pop(i)
                            st.session_state["dobopakli"].append(kijatszott)
                            st.session_state["bang_kijatszva"] += 1
                            cel_obj = st.session_state["jatekosok"][cel_id]
                            naploz(f"💥 **Te (Seriff)** rálőttél **{cel_obj['nev']}** játékosra!")
                            sebez_jatekos(jatekos, cel_obj, "BANG!")
                            st.rerun()
                    elif lap["nev"] == "SÖR":
                        if jatekos["hp"] >= jatekos["max_hp"]:
                            st.warning("Maximumon van az életerőd (5 ❤️)!")
                        else:
                            kijatszott = jatekos["kez"].pop(i)
                            st.session_state["dobopakli"].append(kijatszott)
                            jatekos["hp"] += 1
                            naploz("🍺 **Te (Seriff)** megittál egy SÖRT (+1 ❤️).")
                            st.rerun()
                    elif lap["nev"] == "POSTAKOCSI":
                        kijatszott = jatekos["kez"].pop(i)
                        st.session_state["dobopakli"].append(kijatszott)
                        huz_lapot(jatekos, 2)
                        naploz("🐎 **Te (Seriff)** kijátszottad a POSTAKOCSIT (+2 új lap).")
                        st.rerun()
                    elif lap["nev"] == "KOCSMA":
                        kijatszott = jatekos["kez"].pop(i)
                        st.session_state["dobopakli"].append(kijatszott)
                        for j in st.session_state["jatekosok"]:
                            if j["hp"] > 0 and j["hp"] < j["max_hp"]:
                                j["hp"] += 1
                        naploz("🍻 **KOCSMA!** Minden élő játékos gyógyult +1 életpontot!")
                        st.rerun()
                    elif lap["nev"] in ["GÉPPUSKA", "INDIÁNOK!"]:
                        kijatszott = jatekos["kez"].pop(i)
                        st.session_state["dobopakli"].append(kijatszott)
                        naploz(f"{lap['ikon']} **Te (Seriff)** kijátszottad a **{lap['nev']}** lapot mindenkire!")
                        for c in [j for j in st.session_state["jatekosok"] if j["hp"] > 0 and j["id"] != 0]:
                            if not st.session_state["jatek_vege"]:
                                sebez_jatekos(jatekos, c, lap["nev"])
                        st.rerun()
                    elif lap["nev"] == "PÁNIK!":
                        cel_obj = st.session_state["jatekosok"][cel_id]
                        if tavolsag_szamitas(0, cel_id) > 1:
                            st.error("A PÁNIK! csak 1-es távolságon belül működik!")
                        elif not cel_obj["kez"]:
                            st.warning("A célpontnak nincs lap a kezében!")
                        else:
                            kijatszott = jatekos["kez"].pop(i)
                            st.session_state["dobopakli"].append(kijatszott)
                            lopott = cel_obj["kez"].pop(random.randrange(len(cel_obj["kez"])))
                            jatekos["kez"].append(lopott)
                            naploz(f"🤏 **PÁNIK!** Elhúztál egy **{lopott['nev']}** lapot **{cel_obj['nev']}** kezéből!")
                            st.rerun()
                    elif lap["nev"] == "CAT BALOU":
                        cel_obj = st.session_state["jatekosok"][cel_id]
                        if not cel_obj["kez"]:
                            st.warning("A célpontnak nincs lap a kezében!")
                        else:
                            kijatszott = jatekos["kez"].pop(i)
                            st.session_state["dobopakli"].append(kijatszott)
                            eldobott = cel_obj["kez"].pop(random.randrange(len(cel_obj["kez"])))
                            st.session_state["dobopakli"].append(eldobott)
                            naploz(f"💣 **CAT BALOU!** Eldobattál egy **{eldobott['nev']}** lapot **{cel_obj['nev']}** kezéből!")
                            st.rerun()
                    elif lap["tipus"] == "fegyver":
                        kijatszott = jatekos["kez"].pop(i)
                        if jatekos["fegyver"]:
                            st.session_state["dobopakli"].append(jatekos["fegyver"])
                        jatekos["fegyver"] = kijatszott
                        naploz(f"🔫 Felszerelted az új fegyvert: **{kijatszott['nev']}**!")
                        st.rerun()
                    elif lap["tipus"] == "felszereles":
                        if lap["nev"] in jatekos["felszerelesek"]:
                            st.warning("Ilyen felszerelésed már van kint az asztalon!")
                        else:
                            kijatszott = jatekos["kez"].pop(i)
                            jatekos["felszerelesek"].append(kijatszott["nev"])
                            naploz(f"🎒 Kitetted az asztalra: **{kijatszott['nev']}**!")
                            st.rerun()

        st.markdown("---")
        if len(jatekos["kez"]) > jatekos["hp"]:
            st.warning(f"⚠️ A kör végén legfeljebb **{jatekos['hp']} lap** maradhat nálad (most {len(jatekos['kez'])} van) – a felesleg automatikusan eldobásra kerül!")
        if st.button("⏭️ Kör befejezése (Ellenfelek lépnek)", type="primary", use_container_width=True):
            kor_vege_es_botok()
            st.rerun()

with col_naplo:
    st.subheader("📜 Párbaj Eseménynapló")
    with st.container(height=420):
        for bejegyzes in st.session_state["naplo"]:
            st.markdown(bejegyzes)
