"""Case-insensitive game/franchise entity recognizer for Romaro FTS5 indexing & per-game lookup."""

from __future__ import annotations

import re
from typing import Dict, List, Tuple

# Canonical Game Name -> tuple of lowercase match aliases (all matching is strictly case-insensitive)
GAME_ALIASES: Dict[str, Tuple[str, ...]] = {
    "Batman: Arkham": ("batman: arkham", "batman arkham", "arkham asylum", "arkham city", "arkham origins", "arkham knight", "rocksteady"),
    "Overwatch": ("overwatch", "overwatch 2"),
    "Team Fortress 2": ("team fortress 2", "team fortress", "tf2"),
    "Deadlock": ("valve deadlock", "deadlock"),
    "League of Legends": ("league of legends",),
    "Valorant": ("valorant",),
    "Dota 2": ("dota 2", "defense of the ancients"),
    "Counter-Strike": ("counter-strike", "counter strike", "cs:go", "csgo", "cs2"),
    "Titanfall": ("titanfall 2", "titanfall"),
    "Apex Legends": ("apex legends",),
    "Halo": ("halo: combat evolved", "halo ce", "halo 2", "halo 3", "halo reach", "halo infinite", "halo"),
    "Destiny": ("destiny 2", "destiny"),
    "DOOM": ("doom eternal", "doom 2016", "doom ii", "doom: the dark ages", "doom"),
    "Quake": ("quake iii", "quake live", "quake champions", "quake"),
    "Left 4 Dead": ("left 4 dead 2", "left 4 dead", "l4d2", "l4d"),
    "Half-Life": ("half-life: alyx", "half-life 2", "half-life"),
    "Portal": ("portal 2", "portal"),
    "Gears of War": ("gears of war 3", "gears of war 2", "gears of war", "gears 5"),
    "Star Wars Battlefront": ("star wars battlefront", "battlefront ii", "battlefront 2"),
    "Battlefield": ("battlefield 2042", "battlefield 1", "battlefield 4", "battlefield 3", "battlefield v", "battlefield"),
    "Call of Duty": ("call of duty", "modern warfare", "warzone", "black ops"),
    "Rainbow Six Siege": ("rainbow six siege", "r6 siege"),
    "Splatoon": ("splatoon 3", "splatoon 2", "splatoon"),
    "Deep Rock Galactic": ("deep rock galactic",),
    "Helldivers": ("helldivers 2", "helldivers"),
    "Sea of Thieves": ("sea of thieves",),
    "Dark Souls": ("dark souls iii", "dark souls ii", "dark souls"),
    "Sekiro": ("sekiro", "shadows die twice"),
    "Bloodborne": ("bloodborne",),
    "Elden Ring": ("elden ring",),
    "Armored Core": ("armored core vi", "armored core"),
    "Devil May Cry": ("devil may cry 5", "devil may cry"),
    "Monster Hunter": ("monster hunter wilds", "monster hunter world", "monster hunter rise", "monster hunter"),
    "Street Fighter": ("street fighter 6", "street fighter v", "street fighter iv", "street fighter"),
    "Guilty Gear": ("guilty gear strive", "guilty gear xrd", "guilty gear"),
    "Mortal Kombat": ("mortal kombat",),
    "Shadow of Mordor": ("shadow of mordor", "shadow of war"),
    "Marvel's Spider-Man": ("spider-man 2", "marvel's spider-man", "insomniac spider-man"),
    "God of War": ("god of war ragnarok", "god of war"),
    "Assassin's Creed": ("assassin's creed", "assassins creed"),
    "The Last of Us": ("the last of us part ii", "the last of us"),
    "Uncharted": ("uncharted 4", "uncharted"),
    "Ghost of Tsushima": ("ghost of tsushima",),
    "Horizon": ("horizon forbidden west", "horizon zero dawn"),
    "Red Dead Redemption": ("red dead redemption 2", "red dead redemption"),
    "Grand Theft Auto": ("grand theft auto", "gta v", "gta iv", "gta online"),
    "Cyberpunk 2077": ("cyberpunk 2077",),
    "The Witcher": ("the witcher 3", "the witcher"),
    "Control": ("remedy control", "control"),
    "Alan Wake": ("alan wake 2", "alan wake"),
    "BioShock": ("bioshock infinite", "bioshock"),
    "Dishonored": ("dishonored 2", "dishonored"),
    "Prey": ("prey (2017)", "arkane prey"),
    "Deus Ex": ("deus ex",),
    "Metal Gear Solid": ("metal gear solid",),
    "Fortnite": ("fortnite",),
    "Rocket League": ("rocket league",),
    "Diablo": ("diablo iv", "diablo iii", "diablo ii", "diablo"),
    "StarCraft": ("starcraft ii", "starcraft"),
    "World of Warcraft": ("world of warcraft",),
    "Heroes of the Storm": ("heroes of the storm",),
    "Hades": ("hades ii", "hades"),
    "Slay the Spire": ("slay the spire",),
    "Factorio": ("factorio",),
    "Celeste": ("celeste",),
    "Hollow Knight": ("hollow knight",),
    "Super Mario": ("super mario", "mario kart", "mario odyssey"),
    "The Legend of Zelda": ("breath of the wild", "tears of the kingdom", "legend of zelda"),
    "PlanetSide 2": ("planetside 2", "planetside"),
    "Company of Heroes": ("company of heroes",),
    "Natural Selection 2": ("natural selection 2", "natural selection"),
    "Magic: The Gathering": ("magic: the gathering", "magic the gathering"),
    "Pacific Rim": ("pacific rim",),
    "Minecraft": ("minecraft",),
    "Roblox": ("roblox",),
    "PUBG": ("playerunknown", "pubg"),
    "Warframe": ("warframe",),
    "Path of Exile": ("path of exile",),
    "Baldur's Gate": ("baldur's gate 3", "baldur's gate"),
    "Mass Effect": ("mass effect",),
    "Dragon Age": ("dragon age",),
    "Skyrim / Elder Scrolls": ("skyrim", "elder scrolls", "morrowind", "oblivion"),
    "Fallout": ("fallout 4", "fallout new vegas", "fallout 3", "fallout"),
    "Borderlands": ("borderlands 3", "borderlands 2", "borderlands"),
    "Payday": ("payday 2", "payday 3"),
    "Killing Floor": ("killing floor 2", "killing floor"),
    "Warhammer Vermintide / Darktide": ("vermintide", "darktide"),
    "Risk of Rain": ("risk of rain 2", "risk of rain"),
    "Dead Space": ("dead space",),
    "Resident Evil": ("resident evil 4", "resident evil 7", "resident evil village", "resident evil"),
    "Silent Hill": ("silent hill",),
    "Metroid Prime": ("metroid prime", "super metroid"),
    "Smash Bros": ("super smash bros", "smash bros"),
    "Tekken": ("tekken 8", "tekken 7", "tekken"),
    "For Honor": ("for honor",),
    "Chivalry / Mordhau": ("chivalry 2", "mordhau"),
    "Escape from Tarkov": ("escape from tarkov",),
    "Hunt: Showdown": ("hunt: showdown", "hunt showdown"),
    "Dead by Daylight": ("dead by daylight",),
    "Among Us": ("among us",),
    "Fall Guys": ("fall guys",),
    "XCOM": ("xcom 2", "xcom"),
    "Civilization": ("civilization vi", "civilization v", "sid meier's civilization"),
    "Age of Empires": ("age of empires",),
    "Total War": ("total war",),
    "Subnautica": ("subnautica",),
    "No Man's Sky": ("no man's sky",),
    "Outer Wilds": ("outer wilds",),
    "Journey": ("thatgamecompany", "journey"),
    "Spider-Man": ("spider-man",),
    "Shadow of the Colossus": ("shadow of the colossus",),
    "Max Payne": ("max payne",),
    "Far Cry": ("far cry",),
    "Splinter Cell": ("splinter cell",),
    "Hitman": ("hitman",),
    "Titanfall 2": ("titanfall 2",),
    "Unreal Tournament": ("unreal tournament",),
    "Tribes": ("tribes ascend", "starsiege: tribes"),
    "Quake III Arena": ("quake iii arena", "quake 3"),
}

# Precompile boundary-aware regexes (case-insensitive)
_COMPILED_PATTERNS: List[Tuple[str, str, re.Pattern[str]]] = []
for _canon, _aliases in GAME_ALIASES.items():
    _slug = re.sub(r"[^a-z0-9]+", "_", _canon.lower()).strip("_")
    # Longest aliases first
    _joined = "|".join(re.escape(a) for a in sorted(_aliases, key=len, reverse=True))
    _pat = re.compile(rf"(?<![a-z0-9])(?:{_joined})(?![a-z0-9])", re.IGNORECASE)
    _COMPILED_PATTERNS.append((_slug, _canon, _pat))


def extract_game_mentions(title: str, body: str) -> List[Tuple[str, str, int, int]]:
    """Return [(game_slug, game_name, mention_count, in_title)] sorted by prominence."""
    title_low = (title or "").lower()
    sample = (title or "") + "\n" + (body or "")[:60000]
    results: List[Tuple[str, str, int, int]] = []
    for slug, canon, pat in _COMPILED_PATTERNS:
        in_title = 1 if pat.search(title_low) else 0
        hits = len(pat.findall(sample))
        if in_title or hits >= 2 or (hits == 1 and len(canon) >= 6):
            # Avoid noisy generic single-word false positives for common English words
            if canon in ("Control", "Journey", "Horizon", "Prey", "Destiny", "Portal", "Deadlock", "Halo") and not in_title and hits < 3:
                continue
            results.append((slug, canon, hits, in_title))
    results.sort(key=lambda x: (-x[3], -x[2], x[1].lower()))
    return results
