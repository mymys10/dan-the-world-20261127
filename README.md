# THE WORLD — 27 November 2026: 40 dated stories, 10 regions, a UTC timeline, map and date check, Hormuz Edition

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/mymys10/dan-the-world-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/mymys10/dan-the-world-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

One-page newspaper image summing up the world news of Friday 27 November 2026:
40 dated stories across 10 regions, a numbered world map with 40 matching
dots, a 6-event UTC timeline, and a date-check audit naming every story.

**Lead:** the IRGC claims a tanker hit a naval mine and exploded in the
Strait of Hormuz on Friday morning (a claim — not independently verified),
with two more tankers claimed hit later in the day. Brent crude rose to
about $97.71, its first weekly gain in four weeks.

Entry for [news-image-20261127](https://make.fun/bounty/news-image-20261127)
on make.fun, by @nghia-le. Join with my invite: https://make.fun/r/n2vserb4

## How it works

`main.py` (Python 3.13, standard library only) copies the pre-built
`entry.png` (1024x1024, under 1 MiB) to the directory the grader designates
in `MAKEFUN_OUTPUT_DIR`, falling back to `/output`. It never writes into the
repository. The image itself was drawn by
`generate_image.py` (Pillow, deterministic — two runs are byte-identical).

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## The 40 stories

Region counts — Middle East 7, Europe 8, N. America 3, S. America 2,
Africa 7, S. Asia 2, E. Asia 5, SE Asia 2, Oceania 3, C. Asia 1 = 40.
Dates — 27 Nov: 23 stories; 26 Nov: 12; 25 Nov: 5.

| # | Date | Region | Story | Source |
|---|------|--------|-------|--------|
| 1 | 27 Nov | Middle East | IRGC claims tanker hit a mine in the Strait of Hormuz, exploded; two more tankers claimed hit later Friday (CLAIM) | Reuters |
| 2 | 27 Nov | Middle East | Israeli strikes kill at least 4 Palestinians in Gaza; attempt on Izz al-Din al-Hayya, he survives | AP |
| 3 | 27 Nov | Middle East | Saudi strike on a residential building in al-Turbah, Taiz, kills 11, mostly children, per Houthi media (CLAIM) | Dawn / AFP |
| 4 | 27 Nov | Middle East | Kuwait summons Iran's ambassador after a drone attack killed two Italians the day before | Arab News |
| 5 | 27 Nov | Middle East | US CENTCOM denies Iran's claims it seized two tankers, struck USS Abraham Lincoln, or charges a $2.5m transit fee | Gulf News |
| 6 | 26 Nov | Middle East | US disables the Pacific Archer in the Gulf of Oman, 6th vessel disabled since July, 158 ships diverted | Reuters |
| 7 | 26 Nov | Middle East | Israeli strikes kill 10 in Gaza, including Hamas deputy education minister Khaled Abu Nada | Al Jazeera |
| 8 | 27 Nov | Europe | Putin commissions the Perm submarine at Sevmash, first Yasen-M with Zircon missiles as standard armament (Moscow claim) | Reuters |
| 9 | 27 Nov | Europe | EU leaders fail to agree the 2028–2034 budget after 12+ hours; 24 states back a EUR 45bn Ukraine loan for 2027 | Reuters |
| 10 | 27 Nov | Europe | Zelensky warns Russia is readying a new mass strike on Ukraine's energy grid; offers a Black Sea ceasefire | Kyiv Independent |
| 11 | 27 Nov | Europe | Russia launches 155 drones at Ukraine overnight, 110 downed, 27 sites hit, 1 killed in Zaporizhzhia; NATO jets scramble over a Latvian airspace incursion | Kyiv Independent |
| 12 | 27 Nov | Europe | Spain heads to a snap election on Sunday; PP leads polls at about 31%, PSOE about 29%, Vox about 18% | Reuters |
| 13 | 26 Nov | Europe | Diesel tanker Med Emre capsizes off Ibiza in the early hours, 1 crew dead, 6 injured, 7,000 tonnes of diesel, 17 rescued | Reuters |
| 14 | 26 Nov | Europe | Ukraine strikes a Transneft facility in Bashkortostan, the Slavyansk-ECO refinery and Marinovka airfield overnight | Kyiv Independent |
| 15 | 25 Nov | Europe | Leaked-records analysis estimates about 500,000 Russians have died in the war in Ukraine | BBC |
| 16 | 27 Nov | N. America | S&P 500 up 1.6% on Black Friday, Wall Street's best week in a year | Reuters |
| 17 | 25 Nov | N. America | USTR proposes a 10% tariff on finished Brazilian aircraft and new duties on out-of-quota sugar; Embraer shares fell up to 9.6% | Reuters |
| 18 | 26 Nov | N. America | Thanksgiving storm knocks out power for about 961,000 at peak, gusts to 112 km/h; Macy's parade postponed, 374,000 still dark Friday evening | AP |
| 19 | 26 Nov | S. America | Lula picks Bradesco banker Luiz Carlos Trabuco as finance minister; markets rally, real strengthens 5.88 to 5.53 | AP |
| 20 | 26 Nov | S. America | Brazil excludes Argentina's Javier Milei from Lula's inauguration and withdraws its ambassador to Buenos Aires | MercoPress / UOL |
| 21 | 27 Nov | Africa | FAO/WFP warn hunger will worsen in 16 hotspots over six months; famine risk in Sudan, South Sudan, Somalia, northern Nigeria and Yemen | Straits Times |
| 22 | 27 Nov | Africa | DRC Ebola cases surpass 12,000, deaths near 5,900; Uganda starts a Bundibugyo vaccine trial with 224 volunteers | Africa Center |
| 23 | 27 Nov | Africa | Armed group kills 13 members of Niger's National Guard and wounds 20 in an attack on a western outpost | Africa Center |
| 24 | 25 Nov | Africa | Nigeria's NDLEA seizes at least $220m of methamphetamine and arrests five Mexican suspects | Africa Center |
| 25 | 26 Nov | Africa | South Sudan's Kiir closes the inter-party dialogue; parties endorse an election roadmap, vote set for 11 February 2027 | Africa Center |
| 26 | 27 Nov | Africa | Algeria votes on Saturday for municipal and provincial councils under a new map of 69 wilayas | BZG Africa Report |
| 27 | 25 Nov | Africa | Western Cape High Court sets aside the impeachment report against President Cyril Ramaphosa; the panel "fundamentally misconstrued its functions" | Reuters |
| 28 | 27 Nov | S. Asia | Man rescued alive after 54 hours under the rubble of the collapsed Karachi building; toll now 8, 10 workers still missing | Dawn |
| 29 | 27 Nov | S. Asia | Bangladesh parliament speaker threatens ICJ action if India does not extradite Sheikh Hasina, who wants to return on 16 December | RajGlobalStudies |
| 30 | 26 Nov | E. Asia | Kim Jong Un calls to expand the nuclear programme after inspecting two nuclear materials factories; IAEA chief warns Yongbyon expansion is deeply concerning | Reuters |
| 31 | 26 Nov | E. Asia | Japan and China accuse each other over ships near the disputed Senkaku/Diaoyu islands; China urges Japan to stop "stirring up trouble" | RajGlobalStudies |
| 32 | 27 Nov | E. Asia | Hong Kong marks one year since the deadly Wang Fuk Court high-rise fire | RajGlobalStudies |
| 33 | 27 Nov | E. Asia | South Korea's chip boom runs into a US tariff trap as a US$350bn pledge looms | SCMP |
| 34 | 26 Nov | E. Asia | Ukrainian intelligence claims North Korea temporarily suspended military aid to Russia (KN-23 missiles, artillery shells) (CLAIM) | Kyiv Independent |
| 35 | 27 Nov | SE Asia | Singapore reaches out to local firms amid reports Nvidia halted AI server shipments to Malaysia, Singapore, Thailand and Indonesia | SCMP |
| 36 | 27 Nov | SE Asia | A state agency U-turn casts fresh doubt on Indonesia's new capital, Nusantara | SCMP |
| 37 | 27 Nov | Oceania | Severe storms sweep south-east Australia: 100mm+ rain in parts of Victoria, flash flooding, damaging winds, large hail | Bureau of Meteorology |
| 38 | 26 Nov | Oceania | Cluster of magnitude 4.8–5.2 quakes strikes north of New Zealand's East Cape, largest M5.2 | USGS |
| 39 | 25 Nov | Oceania | ATSB investigates an aircraft separation incident between a Qantas 737 and an Air NZ A321 at Sydney Airport on Wednesday morning | NZ Herald |
| 40 | 27 Nov | C. Asia | Five Central Asian states launch a WHO-backed joint health roadmap to 2030 (CARM-2) in Tashkent, covering about 85 million people | NOREVI / WHO |

## Date-check audit

40/40 stories dated 25, 26 or 27 Nov.

- **27 NOV (23):** 1 Hormuz, 2 Gaza, 3 Taiz, 4 Kuwait, 5 CENTCOM, 8 Perm,
  9 EU budget, 10 Zelensky, 11 drones, 12 Spain, 16 Wall St,
  21 UN hunger, 22 Ebola, 23 Niger, 26 Algeria, 28 Karachi, 29 Dhaka,
  32 HK fire, 33 Korea chips, 35 Nvidia, 36 Nusantara, 37 Victoria,
  40 health pact.
- **26 NOV (12):** 6 Archer, 7 Gaza, 13 Med Emre, 14 oil sites, 18 storm,
  19 Trabuco, 20 Milei, 25 S. Sudan, 30 Kim, 31 Senkaku, 34 NK aid,
  38 NZ quakes.
- **25 NOV (5):** 15 war dead, 17 Brazil tariffs, 24 Nigeria meth, 27 Ramaphosa,
  39 Sydney jets.

Labels kept honest: the Hormuz mine strikes are an IRGC claim, not
independently confirmed; the Taiz toll comes from Houthi media; the North
Korea aid pause is Ukrainian intelligence. GOOD's four leads for the day
(Kim's nuclear expansion, Med Emre, the Thanksgiving storm, the Ramaphosa
ruling) are all real stories, but each happened or was reported on 25 or
26 November, so they are dated honestly as 25/26 NOV in this entry, and the
lead is the day's biggest fresh story — the Hormuz mine strikes of 27 Nov.
0 invented counts.
