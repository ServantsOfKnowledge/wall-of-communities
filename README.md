# Wall of Communities

[![Wall of Communities: a world map of the communities in the guide](assets/og.png)](https://servantsofknowledge.github.io/wall-of-communities/)

**The world’s open-knowledge communities on one wall and one map: Wikimedia chapters and user groups, OpenStreetMap mappers, free and open-source software groups and open-data organisations, with the days to join in. Free, works offline.**

A sister of [Wall of Libraries](https://servantsofknowledge.github.io/wall-of-libraries/), [Wall of Archives](https://servantsofknowledge.github.io/wall-of-archives/), [Wall of Museums](https://servantsofknowledge.github.io/wall-of-museums/) and [Wall of Galleries](https://servantsofknowledge.github.io/wall-of-galleries/), all gathered on the [Grand Wall of GLAM](https://servantsofknowledge.github.io/grand-wall-of-glam/). A free project of [Servants of Knowledge](https://servantsofknowledge.in/). One static site, no account, no ads, works offline after the first visit.

## Three layers

- **The wall** (`data/communities.json`, built by `tools/communities.py`): a hand-picked list, each with what makes it special and how to visit or take part.
- **Wikidata** (`data/world-communities.json`, built by `tools/world.py communities`): every item on Wikidata of this kind with a location, refreshed weekly.
- **OpenStreetMap** (`data/osm-communities.json`, built by `tools/osm.py communities`): places mapped on OpenStreetMap that Wikidata lacks, scouted weekly.

All data work runs in GitHub Actions (`.github/workflows/`): the weekly world refresh (Wikidata, OpenStreetMap, cities and states, photos, logos), a daily news feed and a weekly photo copy. Nothing needs to be run by hand.

## Add one

Add a row to `A` (or an event to `DAYS`) in `tools/communities.py`, run `python3 tools/communities.py`, and open a pull request. Places added on Wikidata or OpenStreetMap reach the map at the next weekly refresh.

## Licence

Code: MIT. Data: see [LICENSE-DATA.md](LICENSE-DATA.md).
