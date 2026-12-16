---
title: Environment
category: Environment
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Category:Environment
---

An environment is what a battle is fought on: a background, and an island under each side's monsters. A map sets it with an event (see <a href="Event_Reference" class="wikilink" title="Event Reference">Event Reference</a>).

Every environment in the game is listed below, with its pictures. They are files that illustrate the environment, of kind **Background**, **Island 1** (the back island) or **Island 2** (the front island). Backgrounds have a size: **256px** for the game's current ones, **280px** for the older ones from the wiki. An environment can have both; the list shows the 256px one when there is one. Each environment's islands come from an [island sheet](/island-sheets/).

## Proposed Tag Field

add a field *tag* to the environment files to simplify bonus/malus and other mechanics

## File YAML

Environments in Tuxemon are created by adding a YAML file to the `mods/tuxemon/db/environment` directory. Each environment below is one of these files; its **slug** is the file's name. On this wiki, each is a file in `src/content/environments/`.

- `slug`: the environment's name, e.g. `grass`.
- `battle_music`: the music for the battle (`battle`), for winning (`victory_music`) and for losing (`defeat_music`).

`battle_graphics` is the main category. It contains **hud** and **icons**, and it sets the background and the islands (the terrain below the monsters):

- `background`: e.g. `gfx/ui/combat/grass_background.png` (256 × 108 pixels; older versions were 280 × 112).
- `island_sheet`: e.g. `gfx/ui/island_sheet/grass_island_sheet.png`. One picture holding both islands side by side, each 96 × 57 pixels: the back island (the opponent's, **Island 1** here) on the left, the front island (the player's, **Island 2** here) on the right.
- `menu` (optional): the combat menu, e.g. `MainParkMenuState` for the park.

The subcategory `battle_graphics` \> `hud`:

- `hud_player`: `gfx/ui/combat/hp_player_nohp.png` -\> **Pairagrin Symbol lv 3**
- `hud_opponent`: `gfx/ui/combat/hp_opponent_nohp.png` -\> **Aardorn Symbol lv 3**
- `tray_player`: `gfx/ui/combat/player_party_tray.png`
- `tray_opponent`: `gfx/ui/combat/opponent_party_tray.png`

The subcategory `battle_graphics` \> `icons`: this manages the small tuxeball icons below the hud (see image below).

- `icon_alive`: `gfx/ui/icons/party/party_icon01.png`
- `icon_status`: `gfx/ui/icons/party/party_icon02.png`
- `icon_faint`: `gfx/ui/icons/party/party_icon03.png`
- `icon_empty`: `gfx/ui/icons/party/party_empty.png`

<figure>
<img src="/files/Battle%20screen.png" title="Battle_screen.png" />
<figcaption>Battle_screen.png</figcaption>
</figure>

Here is an example of what an environment file might look like:

`mods/tuxemon/db/environment/grass.yaml`

```yaml
battle_graphics:
  background: gfx/ui/combat/grass_background.png
  hud:
    hud_opponent: gfx/ui/combat/hp_opponent_nohp.png
    hud_player: gfx/ui/combat/hp_player_nohp.png
    tray_opponent: gfx/ui/combat/opponent_party_tray.png
    tray_player: gfx/ui/combat/player_party_tray.png
  icons:
    icon_alive: gfx/ui/icons/party/party_icon01.png
    icon_empty: gfx/ui/icons/party/party_empty.png
    icon_faint: gfx/ui/icons/party/party_icon03.png
    icon_status: gfx/ui/icons/party/party_icon02.png
  island_sheet: gfx/ui/island_sheet/grass_island_sheet.png
battle_music:
  battle:
    music: music_battle_loop
  victory_music:
    music: music_win_battle_boss
  defeat_music:
    music: music_gameover
slug: grass
```

## Set background

How do I set up the environment? It depends on your "taste". A map sets it with an event.

### Dynamic background

It changes depending on the time. Day:

```xml
<properties>
  <property name="act1" value="set_environment grass"/>
  <property name="cond1" value="not time_is stage_of_day,equals,night"/>
  <property name="cond2" value="not environment_is grass"/>
</properties>
```

Night:

```xml
<properties>
  <property name="act1" value="set_environment night_grass"/>
  <property name="cond1" value="is time_is stage_of_day,equals,night"/>
  <property name="cond2" value="not environment_is night_grass"/>
</properties>
```

You need to replace **grass** and **night_grass**.

### Fixed background

It doesn't change.

```xml
<properties>
  <property name="act1" value="set_environment interior"/>
  <property name="cond1" value="not environment_is interior"/>
</properties>
```
