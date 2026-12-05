# The World in a Day — Friday, 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/xprobo/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/xprobo/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

![The World in a Day, front page for Friday 4 December 2026](entry.png)

## About this entry

One image that sums up a full day of world news. The entry is an illustrated broadsheet front page for **Friday, 4 December 2026**: a giant date masthead with a UTC day ticker, a six-figure "day in numbers" strip, three hero cards and ten further story cards in two rows of five, every card with its own editorial illustration, a world map whose numbered pins match the story numbers, and fourteen sourced one-line briefs that continue the same numbering to 27 items in all. Every story carries its sources and a status mark (confirmed, official, reported, claim, or scheduled for today), and a date-check strip at the foot names the stories deliberately left out because they belong to other days.

## The thirteen stories

1. **Kyiv holds Day of Mourning** as Zelenskyy seeks interceptors after three days of strikes killed 13+.
2. **Tehran claims more tankers hit sea mines** in the Strait of Hormuz; monitors have not verified the claim.
3. **Kim Jong Un returns home** by armoured train after his China state visit and talks with Xi Jinping.
4. **Markets await the US November jobs report**, the last labour read before the Fed's December decision.
5. **Italy's general strike** halts rail, transit and schools nationwide.
6. **First 500 troops for the Gaza force** deploy over 60 days in a US-led stabilisation mission.
7. **Winter floods swamp Gaza's tent camps**: 20,000+ tents flooded, 950,000 people in flood-exposed areas.
8. **Strongest El Niño on record** peaks this winter and persists into 2027, says the WMO.
9. **Extreme weather to cost Europe €112bn in 2026**, an ECB-linked study finds.
10. **England hits record early-December flu admissions**, 3,834 patients a day.
11. **Ex-NSA chief John Bolton faces sentencing** in a Maryland court.
12. **UN condemns the Darfur drone strike** on a CARE International aid house in Nyala.
13. **Gukesh trails Sindarov 3–5** entering Game 9 of the world chess title match in Geneva.

The briefs add Venezuela, Australia, Sydney's heat, Russia's drone claims, Estonia, Britain's asylum costs, Korea's EV push, the Nvidia chip probe, Israel's coalition split, Norway's Nobel chair, the Sudan Quad, Horn of Africa hunger, Bitcoin and the FIFA U-17 World Cup.

## How it works

`main.py` is the whole program: it copies the finished poster, `entry.png`, to `/output/entry.png` and verifies the copy byte for byte. No network, no randomness, no clock: two runs produce byte-identical output. The poster is a 1024 × 1024 JPEG (404,367 bytes) composed as an illustrated broadsheet front page, with a 90 px date, a six-figure numbers strip and thirteen illustrated cards, so the day, the key figures and the top stories stay legible at small sizes. Its scenes are editorial illustrations, not photographs.

## Run it

```sh
python3 main.py
```

## License

MIT, see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=xprobo&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
