---
title: Battle Terrain
section: rules
subsection: battle
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Battle Terrain
---

Battle backgrounds are an important component during the fight.

## Proposed Tag Field

add a field *tag* to the JSONs to simplify bonus/malus and other mechanics

## File JSON

Battle Terrains in Tuxemon can be created by adding a JSON file to the `mods/tuxemon/db/environment` directory.

- "slug": "grass",
- "battle_music": "music_battle_loop",

the category: "battle_graphics": this is the main category which contains **hud** and **icons** and it manages the islands (terrain below the monsters) as well as the background. You can see many examples below (islands and backgrounds).

- "island_back": "gfx/ui/combat/grass_island.png",
- "island_front": "gfx/ui/combat/grass_island.png",
- "background": "gfx/ui/combat/grass_background.png",

the subcategory "battle_graphics" \> "hud"

- "hud_player": "gfx/ui/combat/hp_player_nohp.png", -\> **Pairagrin Symbol lv 3**
- "hud_opponent": "gfx/ui/combat/hp_opponent_nohp.png", -\> **Aardorn Symbol lv 3**
- "tray_player": "gfx/ui/combat/player_party_tray.png",
- "tray_opponent": "gfx/ui/combat/opponent_party_tray.png"

the subcategory "battle_graphics" \> "icons": this manages the small tuxeball icons below the hud (see image below).

- "icon_alive": "gfx/ui/icons/party/party_icon01.png",
- "icon_status": "gfx/ui/icons/party/party_icon02.png",
- "icon_faint": "gfx/ui/icons/party/party_icon03.png",
- "icon_empty": "gfx/ui/icons/party/party_empty.png"

<figure>
<img src="/files/Battle%20screen.png" title="Battle_screen.png" />
<figcaption>Battle_screen.png</figcaption>
</figure>

Here is an example of what an environment file might look like:

\`mods/tuxemon/db/environment/grass.json\`

` json`  
` {`  
` "slug": "grass",`  
` "battle_graphics": {`  
`   "island_back": "gfx/ui/combat/grass_island.png",`  
`   "island_front": "gfx/ui/combat/grass_island.png",`  
`   "background": "gfx/ui/combat/grass_background.png",`  
`   "hud": {`  
`     "hud_player": "gfx/ui/combat/hp_player_nohp.png",`  
`     "hud_opponent": "gfx/ui/combat/hp_opponent_nohp.png",`  
`     "tray_player": "gfx/ui/combat/player_party_tray.png",`  
`     "tray_opponent": "gfx/ui/combat/opponent_party_tray.png"`  
`   },`  
`   "icons": {`  
`     "icon_alive": "gfx/ui/icons/party/party_icon01.png",`  
`     "icon_status": "gfx/ui/icons/party/party_icon02.png",`  
`     "icon_faint": "gfx/ui/icons/party/party_icon03.png",`  
`     "icon_empty": "gfx/ui/icons/party/party_empty.png"`  
`   }`  
` },`  
` "battle_music": "music_battle_loop"`  
` }`

## Set background

How do I set up the battle terrain? It depends on your "taste".

### Dynamic background

It changes depending the time. Day:

`  `<properties>  
`   `<property name="act1" value="set_variable environment:grass"/>  
`   `<property name="cond1" value="not variable_set stage_of_day:night"/>  
`   `<property name="cond2" value="not variable_set environment:grass"/>  
`  `</properties>

Night:

`  `<properties>  
`   `<property name="act1" value="set_variable environment:night_grass"/>  
`   `<property name="cond1" value="is variable_set stage_of_day:night"/>  
`   `<property name="cond2" value="not variable_set environment:night_grass"/>  
`  `</properties>

You need to replace **grass** and **night_grass**.

### Fixed background

It doesn't change.

`  `<properties>  
`   `<property name="act1" value="set_variable environment:interior"/>  
`   `<property name="cond1" value="not variable_set environment:interior"/>  
`  `</properties>

## Arid Background - "arid"

![](/files/Arid%20background.png "Arid_background.png") - ![](/files/Dried%20mud%20front%20island.png "Dried_mud_front_island.png") - ![](/files/Dried%20mud%20back%20island.png "Dried_mud_back_island.png")

## Beach Background - "beach"

![](/files/Beach%20background.png "Beach_background.png") - ![](/files/Sand%20front%20island.png "Sand_front_island.png") - ![](/files/Sand%20front%20island.png "Sand_front_island.png")

## Bridge Background - "bridge"

![](/files/Bridge%20background.png "Bridge_background.png") - ![](/files/Cobble%20front%20island.png "Cobble_front_island.png") - ![](/files/Cobble%20front%20island.png "Cobble_front_island.png")

## Canyon Background - "canyon"

![](/files/Canyon%20background.png "Canyon_background.png") - ![](/files/Dried%20mud%20front%20island.png "Dried_mud_front_island.png") - ![](/files/Dried%20mud%20back%20island.png "Dried_mud_back_island.png")

## Cave Background - "cave"

![](/files/Cave%20background.png "Cave_background.png") - ![](/files/Cave%20front%20island.png "Cave_front_island.png") - ![](/files/Cave%20front%20island.png "Cave_front_island.png")

## Cliff Background - "cliff"

![](/files/Cliff%20background.png "Cliff_background.png") - ![](/files/Grass%20front%20island.png "Grass_front_island.png") - ![](/files/Grass%20front%20island.png "Grass_front_island.png")

## Clouds Background - "clouds"

![](/files/Clouds%20background.png "Clouds_background.png") - ![](/files/Sky%20front%20island.png "Sky_front_island.png") - ![](/files/Sky%20back%20island.png "Sky_back_island.png")

## Desert Background - "desert"

![](/files/Desert%20background.png "Desert_background.png") - ![](/files/Sand%20front%20island.png "Sand_front_island.png") - ![](/files/Sand%20front%20island.png "Sand_front_island.png")

## Grass Background - "grass

![](/files/Grass%20background.png "Grass_background.png") - ![](/files/Grass%20front%20island.png "Grass_front_island.png") - ![](/files/Grass%20front%20island.png "Grass_front_island.png")

## Interior Background - "interior"

![](/files/Battle%20bg03.png "Battle_bg03.png") - ![](/files/Cobble%20front%20island.png "Cobble_front_island.png") - ![](/files/Cobble%20front%20island.png "Cobble_front_island.png")

## Night Arid Background - "night_arid"

![](/files/Night%20arid%20background.png "Night_arid_background.png") - ![](/files/Dried%20mud%20front%20island.png "Dried_mud_front_island.png") - ![](/files/Dried%20mud%20back%20island.png "Dried_mud_back_island.png")

## Night Beach Background - "night_beach"

![](/files/Night%20beach%20background.png "Night_beach_background.png") - ![](/files/Water%20front%20island.png "Water_front_island.png") - ![](/files/Water%20front%20island.png "Water_front_island.png")

## Night Bridge Background - "night_bridge"

![](/files/Night%20bridge%20background.png "Night_bridge_background.png") - ![](/files/Cobble%20front%20island.png "Cobble_front_island.png") - ![](/files/Cobble%20front%20island.png "Cobble_front_island.png")

## Night Canyon Background - "night_canyon"

![](/files/Night%20canyon%20background.png "Night_canyon_background.png") - ![](/files/Dried%20mud%20front%20island.png "Dried_mud_front_island.png") - ![](/files/Dried%20mud%20back%20island.png "Dried_mud_back_island.png")

## Night Cliff Background - "night_cliff"

![](/files/Night%20cliff%20background.png "Night_cliff_background.png") - ![](/files/Grass%20front%20island.png "Grass_front_island.png") - ![](/files/Grass%20front%20island.png "Grass_front_island.png")

## Night Desert Background - "night_desert"

![](/files/Night%20desert%20background.png "Night_desert_background.png") - ![](/files/Sand%20front%20island.png "Sand_front_island.png") - ![](/files/Sand%20front%20island.png "Sand_front_island.png")

## Night Grass Background - "night_grass"

![](/files/Night%20grass%20background.png "Night_grass_background.png") - ![](/files/Night%20grass%20island%20front.png "Night_grass_island_front.png") - ![](/files/Night%20grass%20island%20front.png "Night_grass_island_front.png")

## Night Ocean Background - "night_ocean"

![](/files/Night%20ocean%20background.png "Night_ocean_background.png") - ![](/files/Water%20front%20island.png "Water_front_island.png") - ![](/files/Water%20front%20island.png "Water_front_island.png")

## Night Plain Background - "night_plain"

![](/files/Night%20plain%20background.png "Night_plain_background.png") - ![](/files/Night%20grass%20island%20front.png "Night_grass_island_front.png") - ![](/files/Night%20grass%20island%20front.png "Night_grass_island_front.png")

## Night Sea Background - "night_sea"

![](/files/Night%20sea%20background.png "Night_sea_background.png") - ![](/files/Water%20front%20island.png "Water_front_island.png") - ![](/files/Water%20front%20island.png "Water_front_island.png")

## Night Snowplain Background - "night_snowplain"

![](/files/Night%20snowplain%20background.png "Night_snowplain_background.png") - ![](/files/Snow%20front%20island.png "Snow_front_island.png") - ![](/files/Snow%20front%20island.png "Snow_front_island.png")

## Night Valley Background - "night_valley"

![](/files/Night%20valley%20background.png "Night_valley_background.png") - ![](/files/Night%20grass%20island%20front.png "Night_grass_island_front.png") - ![](/files/Night%20grass%20island%20front.png "Night_grass_island_front.png")

## Ocean Background - "ocean"

![](/files/Ocean%20background.png "Ocean_background.png") - ![](/files/Water%20front%20island.png "Water_front_island.png") - ![](/files/Water%20front%20island.png "Water_front_island.png")

## Plain Background - "plain"

![](/files/Plain%20background.png "Plain_background.png") - ![](/files/Night%20grass%20island%20front.png "Night_grass_island_front.png") - ![](/files/Night%20grass%20island%20front.png "Night_grass_island_front.png")

## Sea Background - "sea"

![](/files/Sea%20background.png "Sea_background.png") - ![](/files/Water%20front%20island.png "Water_front_island.png") - ![](/files/Water%20front%20island.png "Water_front_island.png")

## Snowplain Background - "snowplain"

![](/files/Snowplain%20background.png "Snowplain_background.png") - ![](/files/Snow%20front%20island.png "Snow_front_island.png") - ![](/files/Snow%20front%20island.png "Snow_front_island.png")

## Stadium Background - "stadium"

![](/files/Stadium%20background.png "Stadium_background.png") - ![](/files/Stadium%20front%20island.png "Stadium_front_island.png") - ![](/files/Stadium%20back%20island.png "Stadium_back_island.png")

## Sunset Background - "sunset"

![](/files/Sunset%20background.png "Sunset_background.png") - ![](/files/Terra%20front%20island.png "Terra_front_island.png") - ![](/files/Terra%20back%20island.png "Terra_back_island.png")

## Valley Background - "valley"

![](/files/Valley%20background.png "Valley_background.png") - ![](/files/Greengrass%20front%20island.png "Greengrass_front_island.png") - ![](/files/Greengrass%20front%20island.png "Greengrass_front_island.png")

## Unused Terrain

### Cavern Background - "cavern"

![](/files/Cavern%20background.png "Cavern_background.png") - ![](/files/Cave%20front%20island.png "Cave_front_island.png") - ![](/files/Cave%20front%20island.png "Cave_front_island.png")

### Forest Background - "forest"

![](/files/Forest%20background.png "Forest_background.png") - ![](/files/Woodland.png "Woodland.png") - ![](/files/Woodland.png "Woodland.png")

### Night Forest Background - "night_forest"

![](/files/Night%20forest%20background.png "Night_forest_background.png") - ![](/files/Woodland.png "Woodland.png") - ![](/files/Woodland.png "Woodland.png")

### Night Sand Background - "night_sand"

![](/files/Night%20sand%20background.png "Night_sand_background.png") - ![](/files/Sand%20front%20island.png "Sand_front_island.png") - ![](/files/Sand%20front%20island.png "Sand_front_island.png")

### Sand Background - "sand"

![](/files/Sand%20background.png "Sand_background.png") - ![](/files/Sand%20front%20island.png "Sand_front_island.png") - ![](/files/Sand%20front%20island.png "Sand_front_island.png")

### Night Snow Background - "night_snow"

![](/files/Night%20snow%20background.png "Night_snow_background.png") - ![](/files/Snow%20front%20island.png "Snow_front_island.png") - ![](/files/Snow%20front%20island.png "Snow_front_island.png")

### Snow Background - "snow"

![](/files/Snow%20background.png "Snow_background.png") - ![](/files/Snow%20front%20island.png "Snow_front_island.png") - ![](/files/Snow%20front%20island.png "Snow_front_island.png")

### Underwater Background - "underwater"

![](/files/Underwater%20background.png "Underwater_background.png") - ![](/files/Big%20blue%20front%20island.png "Big_blue_front_island.png") - ![](/files/Big%20blue%20front%20island.png "Big_blue_front_island.png")

## Unused Terrain islands

![](/files/Warning%20front%20island.png "Warning_front_island.png") - ![](/files/Warning%20back%20island.png "Warning_back_island.png") ![](/files/Leather%20front%20island.png "Leather_front_island.png") - ![](/files/Leather%20back%20island.png "Leather_back_island.png") ![](/files/Parque%20front%20island.png "Parque_front_island.png") - ![](/files/Parque%20back%20island.png "Parque_back_island.png") ![](/files/Ice%20front%20island.png "Ice_front_island.png") - ![](/files/Ice%20back%20island.png "Ice_back_island.png") ![](/files/Rain%20front%20island.png "Rain_front_island.png") - ![](/files/Rain%20back%20island.png "Rain_back_island.png") ![](/files/Paper%20front%20island.png "Paper_front_island.png") - ![](/files/Paper%20back%20island.png "Paper_back_island.png")
