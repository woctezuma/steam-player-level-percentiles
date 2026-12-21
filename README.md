# Steam Player Level Percentiles

This repository contains Python code to query percentiles of player levels, to infer the total number of Steam players.

![Illustration cover][img-cover]

## Requirements

- Install the latest version of [Python 3.X][python-download-url].
- Install the required packages:

```bash
pip install -r requirements.txt
```

- Set your Steam API access token as an environment variable (recommended):

```bash
export STEAM_ACCESS_TOKEN="your_token_here"
```

Alternatively, store it in `data/access_token.json`:

```json
{
    "access_token": "your_token_here"
}
```

## Usage

To compute the result from cached player level percentiles, run:

```bash
python player_levels.py
```

To refresh the cache from the Steam API first, run:

```bash
python player_levels.py --force-update
```

To apply the method to achievement unlock percentages, run:

```bash
python achievements.py --app-id 788100
```

To visualize the player level distribution:

```bash
python visualize.py --max-level 3000 --output level_distribution.png
```

To run the tests:

```bash
pytest tests/
```

## Assumption

Let us assume that, in order to compute the percentages, Valve:

- divides the total number of players by 100,
- then truncates it.

For instance, with `16,483,473` players at level 1, and `104,857,600` players in total,
then the percentile would be:
```
16,483,473 / 1,048,576 ~ 15.719864845275879
```

which is finally displayed as:

```
https://api.steampowered.com/IPlayerService/GetSteamLevelDistribution/v1/?player_level=1
```

```json
{
  "response": {
    "player_level_percentile": 15.719864845275879
  }
}
```

## Results

The command prints the least common multiple of the denominators calculated from the
cached values and their complements.

## Numerical precision

Earlier versions calculated denominators from the exact rational representation of
binary floats. Because binary floats have power-of-two denominators, the previously
reported value of `1048576` and its power-of-two pattern were artifacts of that
representation, not evidence of truncation by Valve.

The current implementation uses decimal arithmetic and exact decimal fractions.
Cached JSON numbers are parsed directly as `Decimal` values. The result depends on
the precision published by the API, so the LCM alone should not be interpreted as
evidence of Valve's internal number representation.

## References

- [`GetSteamLevelDistribution`][steamdb-api]: API which returns how a given Steam Level compares the user base at large
- Tyler Glaiel, [*Using achievement stats to estimate sales on Steam*][glaiel-medium-blogpost], June 2018
- [`TylerGlaiel/steamsalesestimator`][glaiel-sales-estimator]: C++ code supporting the aforementioned blog post
- Ars Technica's article: [*Valve leaks Steam game player counts; we have the numbers*][article], July 2018
- Ars Technica's supplemental data: [snapshot of "players estimate"][arstechnica18-data] for 13,281 games

<!-- Definitions -->

[img-cover]: <https://github.com/woctezuma/steam-player-level-percentiles/wiki/img/cover.png>
[python-download-url]: <https://www.python.org/downloads/>

[steamdb-api]: <https://steamapi.xpaw.me/#IPlayerService/GetSteamLevelDistribution>
[glaiel-medium-blogpost]: <https://medium.com/@tglaiel/using-achievement-stats-to-estimate-sales-on-steam-d18b4b635d23>
[glaiel-sales-estimator]: <https://github.com/TylerGlaiel/steamsalesestimator>
[article]: <https://arstechnica.com/gaming/2018/07/steam-data-leak-reveals-precise-player-count-for-thousands-of-games/>
[arstechnica18-data]: <http://www.arstechnica.com/wp-content/uploads/2018/07/games_achievements_players_2018-07-01.csv>
