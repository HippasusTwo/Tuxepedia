---
title: Raise
item_category:
- Out of Combat Consumable
target:
- player
cost: 10000
usable_in:
- world
consumable: true
spyder_campaign: Raise Melee — Found in Cotton Tunnel (box); Raise Ranged — Found on Route 4 (box)
variants:
- name: Raise Armor
  stat: armour
  description: Learn the hardness of the diamond. Train Armor.
- name: Raise Dodge
  stat: dodge
  description: Learn the iridescence of the opal. Train Dodge.
- name: Raise HP
  stat: hp
  description: Learn the bulk and abundance of quartz. Train HP.
- name: Raise Melee
  stat: melee
  description: Learn the anger of the ruby. Train Melee.
- name: Raise Ranged
  stat: ranged
  description: Learn the aim of the emerald. Train Ranged.
- name: Raise Speed
  stat: speed
  description: Learn the reflexes of the spinel. Train Speed.
effects:
- type: give_tp
  parameters:
  - '{name}'
  - '50'
conditions:
- type: has_tp_room
  parameters:
  - '{name}'
  operator: is
sort: utility
behaviors:
  resellable: true
sources:
- MELLE
- Clint Bellanger
- Sanglorian
- Henrique Lazarini
- Superpowers Asset Packs
source_explanation: 'Raise Armor, Raise Dodge, Raise Ranged: Art by MELLE. Sprite by Clint Bellanger. Raise HP: Adapted by Sanglorian from a sprite by Henrique Lazarini. Raise Melee: Art by MELLE. Sprite adapted by Sanglorian from the Superpowers Asset Packs. Raise Speed: Sprite by Clint Bellanger.'
contributors:
- Jaskrendix
- Sanglorian
- ShadowApex
---

Each raises one stat by 50 Training Points.
