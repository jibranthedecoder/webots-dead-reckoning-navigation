# Webots-laskelmasuunnistus

Webots-robotiikan case study, jossa e-puck-robotti käyttää pyöräodometriaa, suuntakorjausta ja tilakonetta siirtyäkseen kohdepisteisiin ja palatakseen origoon puoliympyräreittiä pitkin.

## Portfolio case study

Portfolio-sivu lisätään tähän, kun projekti on yhdistetty pääportfolioon:

- Portfolio-sivu: `https://www.jibranhussain.com/projects/dead-reckoning-navigation/`
- English README: [`README.md`](README.md)

## Projektin yhteenveto

Tehtävänä oli siirtää robotti lähtöasennosta `(0, 0, 0)` kolmen kohdeneliön kautta ja lopuksi takaisin punaiselta neliöltä origoon puoliympyrän muotoista reittiä pitkin.

Reittijärjestys:

1. Origo → vihreä neliö
2. Vihreä neliö → sininen neliö
3. Sininen neliö → punainen neliö
4. Punainen neliö → origo puoliympyräreittiä pitkin

Ratkaisu perustuu maksimaalisen tarkkuuden lähestymistapaan. Robotti arvioi sijaintinsa pyöräenkooderien perusteella ja käyttää suuntakorjausta, toleransseja ja tilakonetta navigointivirheen pienentämiseen.

## Kohdepisteet

| Kohde | Koordinaatti |
|---|---:|
| Vihreä neliö | `(-0.15, 0.20)` |
| Sininen neliö | `(0.30, 0.35)` |
| Punainen neliö | `(0.20, -0.10)` |
| Origo | `(0.00, 0.00)` |

## Mitatut päätepisteet

| Siirtymä | Mitattu päätepiste |
|---|---:|
| Origo → Vihreä | `(-0.1440, 0.1921)` |
| Vihreä → Sininen | `(0.2909, 0.3468)` |
| Sininen → Punainen | `(0.2020, -0.0903)` |
| Punainen → Origo | `(-0.0075, -0.0181)` |

Lopullinen etäisyys origosta:

```text
sqrt((-0.0075)^2 + (-0.0181)^2) ≈ 0.0196 m
```

## Järjestelmä

- Simulaatioympäristö: Webots
- Robottimalli: e-puck
- Ohjauskieli: Python
- Anturit: vasen ja oikea pyöräenkooderi
- Toimilaitteet: vasen ja oikea pyörämoottori
- Ohjaustapa: laskelmasuunnistus, suuntakorjaus, tilakone ja puoliympyräradan ohjaus

## Insinööriongelma

Laskelmasuunnistus on herkkä pyörän säteen virheelle, luistolle, malliepätarkkuuksille ja kertyvälle suuntavirheelle. Robotin täytyy arvioida sijaintinsa pelkän pyöräliikkeen perusteella ja silti päästä kohdepisteisiin riittävän tarkasti.

## Säätöidea

Ohjain päivittää robotin asennon pyöräenkooderien muutoksista:

```text
Δs_left  = Δφ_left  * wheel_radius
Δs_right = Δφ_right * wheel_radius
Δs       = (Δs_left + Δs_right) / 2
Δθ       = (Δs_right - Δs_left) / wheel_base
```

Suorilla siirtymillä robotti kääntyy ensin kohdepisteen suuntaan ja ajaa sen jälkeen eteenpäin samalla korjaten suuntavirhettä:

```text
error = wrap(target_angle - robot_heading)
left_speed  = drive_speed - correction
right_speed = drive_speed + correction
```

Paluuosuudella halkaisija määritetään punaisen neliön ja origon väliseksi janaksi. Robotti suuntautuu tangentin suuntaan ja ajaa puoliympyrän eri vasemman ja oikean pyörän nopeuksilla.

## Tilakone

Ohjain on rakennettu tilakoneena:

```text
ROTATE1 → LINEAR1 → ROTATE2 → LINEAR2 → ROTATE3 → LINEAR3 → ROTATE_TANGENT → CIRCULAR → STOP
```

Tämä tekee navigointilogiikasta luettavan ja helpottaa jokaisen liikevaiheen testaamista.

## Todisteaineisto

| Todiste | Tiedosto |
|---|---|
| Python-ohjain | [`dead_reckoning.py`](dead_reckoning.py) |
| Tekninen raportti | [`Tehtävä3.Jibran.pdf`](Teht%C3%A4v%C3%A43.Jibran.pdf) |
| Simulaatiovideo | [`dead_reckoning.vid.Jibran.mp4`](dead_reckoning.vid.Jibran.mp4) |

## Tiedostonimihuomio

Simulaatiovideo on tällä hetkellä nimellä `dead_reckoning.vid.Jibran.mp4`. Jos haluat repositoriosta vielä siistimmän, sen voi nimetä GitHubissa käsin muotoon `dead_reckoning_simulation.mp4`.

## Mitä projekti osoittaa

- pyöräenkooderipohjainen odometria
- laskelmasuunnistus
- sijainnin arviointi
- suuntavirheen korjaus
- tilakoneohjaus
- puoliympyräradan suunnittelu
- simulaatiopohjainen testaus
- tekninen dokumentointi

## Lisenssihuomio

Lähdekoodi on julkaistu MIT-lisenssillä. Raportti ja mediatiedostot ovat mukana portfolio-todisteina ja opetuksellisena demonstraationa.
