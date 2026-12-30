# Overwatch (1 & 2) Character & Class Balance Architecture

> **Scope & Purpose:** Game design reference dossier synthesizing Overwatch's (6v6 and 5v5) role taxonomy, macro composition rock-paper-scissors, hero power-budget tradeoffs, and temporal combat economy (cooldown windows, telegraphs, and ultimate charge).

---

## 1. Role & Sub-Role Taxonomy

Overwatch partitions its roster so that teammates sharing a broad role slot occupy **complementary, non-overlapping functional niches** rather than competing for the same mechanics or engagement ranges.

### A. Tank (Space Creation & Engagement Dictation)
In 6v6, Tank responsibilities were split between two players; in Overwatch 2 (5v5), the single solo Tank must synthesize both halves depending on the chosen archetype.

| Sub-Role | Core Design Responsibility | Archetypal Examples | 5v5 Evolution |
| :--- | :--- | :--- | :--- |
| **Main / Anchor Tank** | Initiates fights, claims frontline geometry, absorbs primary spam, sets team engagement tempo. | Reinhardt, Winston, Orisa (OW1), Wrecking Ball | Solo Tanks inherit the primary initiation and space-holding burden. |
| **Off / Peel / Enabler Tank** | Controls secondary angles/off-lanes, peels flankers off Supports, protects the Main Tank with reactive mitigation (matrices, bubbles). | D.Va, Zarya, Roadhog, Sigma | Off-Tank kits were reworked into durable solo brawlers/pokers (e.g., Zarya dual-bubble flexibility, Orisa rework away from static bunker). |

**Key Structural Principle (5v5):** With one Tank slot, **the Tank pick unilaterally defines the team's macro identity** (e.g., Winston = Dive, Sigma = Poke, Reinhardt/Junker Queen = Brawl).

### B. Damage / DPS (Threat Vectors & Range Envelopes)
Competitive architecture splits DPS horizontally into **Hitscan** and **Flex DPS** so every team covers both long-range sightline control and close-range/projectile/flank pressure. Functionally, DPS heroes map into four tactical sub-roles:

| Sub-Role | Mechanical & Range Profile | Primary Job in Team Economy | Examples |
| :--- | :--- | :--- | :--- |
| **Hitscan / Poke** | Instant-register shots, precision tracking/flicking, mid-to-long range. | Hold high grounds, contest aerial threats, apply steady sightline pressure, punish exposed targets. | Widowmaker, Ashe, Cassidy, Soldier: 76, Sojourn |
| **Flanker / Dive** | High burst mobility (blinks, dashes, stealth), short effective range, small hitboxes. | Bypass chokes, isolate backline Supports, force defensive cooldowns, clean up low-HP targets. | Tracer, Genji, Sombra, Echo |
| **Brawl / Close-Quarters** | High sustained close-range DPS, bonus HP/self-sustain or space-splitting utility. | Win point-blank attrition fights, punish overextended divers, lock down choke geometry. | Reaper, Mei, Venture, Symmetra |
| **Siege / Spam Projectile** | Arced/slow projectiles, splash damage, deployables, indirect fire. | Shred barriers, deny narrow corridors and bunkers, force defenders off static cover without peeking hitscan. | Junkrat, Pharah, Hanzo, Torbjörn |

### C. Support (Throughput vs. Utility & Tempo)
Note the crucial distinction between **competitive roster taxonomy** (division of mechanical labor) and **colloquial healing output**:

* **Competitive Taxonomy (Division of Labor):**
  * **Main Support:** Prioritizes macro game sense, ultimate tracking, positional discipline, peel, and team-wide tempo utility (speed boost, resurrection, knockback/anti-dive). *Heroes:* Lúcio, Mercy, Brigitte, Lifeweaver.
  * **Flex Support:** Prioritizes high mechanical aim (hitscan/projectile damage-healing hybrids), precision offensive/defensive cooldowns, and burst throughput. *Heroes:* Ana, Zenyatta, Baptiste, Kiriko, Illari, Moira.
* **Functional Healing Axis (Main Healer vs. Utility/Off-Support):**
  * **Main Healers** (Ana, Baptiste, Moira, Kiriko) anchor Tank sustain with high raw HPS.
  * **Utility Supports** (Lúcio, Zenyatta, Mercy, Brigitte) trade raw healing throughput for multiplicative team value: Speed Boost, Discord/Damage Boost, anti-dive peel, or defensive fight-reset ultimates.

---

## 2. The Macro Team-Comp Triangle & Degenerate Stalemates

Overwatch balances macro strategy around a **Rock-Paper-Scissors composition triangle**. Matches break down when players "fight their own comp" by mixing contradictory engagement ranges (e.g., a deep-diving Winston paired with a stationary Widowmaker and a close-range Moira).

```text
          POKE / BUNKER (Long Range)
                 /\
      beats     /  \     loses to
    (kites)    /    \    (bypassed)
              /      \
             /________\
   BRAWL / RUSH  --->  DIVE
  (Close Sustain)     (Mobility / Isolation)
            beats (shreds isolated divers)
```

### How the Triangle Resolves
1. **Poke (Sigma, Orisa, Widowmaker, Ashe, Hanzo, Ana, Baptiste):**
   * *Win Condition:* Control long sightlines and chip down enemy resources/HP before an engagement occurs.
   * *Beats Brawl:* Kites and burns through Brawl's defensive cooldowns across open space before Brawl enters lethal range.
   * *Loses to Dive:* Mobility cooldowns skip the poke phase entirely, collapsing onto fragile backline anchors.
2. **Dive (Winston, D.Va, Doomfist, Genji, Tracer, Sombra, Lúcio, Kiriko):**
   * *Win Condition:* Synchronize mobility cooldowns to bypass chokes, isolate one vulnerable target, and secure an opening pick.
   * *Beats Poke:* Closes distance faster than long-range poke can build attrition value.
   * *Loses to Brawl:* If Dive fails to get an immediate kill, Brawl's superior close-range sustained damage, area denial, and crowd control shred isolated divers.
3. **Brawl / Rush (Reinhardt, Junker Queen, Ramattra, Reaper, Mei, Lúcio, Brigitte):**
   * *Win Condition:* Move as a tight deathball (especially **Rush**, leveraging Lúcio's Speed Boost down a lane) to force unavoidable close-quarters attrition.
   * *Beats Dive:* Turns the objective or backline into a meat-grinder that punishes committed divers.
   * *Loses to Poke:* Suffers resource depletion and picks while crossing sightlines.

### Breaking Degenerate Stalemates (Developer Interventions)
When defensive stacking allowed a single archetype to ignore its counter on the triangle, Blizzard intervened structurally rather than relying solely on minor number tweaks:

| Degenerate Meta | Root Design Failure | Structural Fix |
| :--- | :--- | :--- |
| **GOATS (3 Tanks, 3 Supports)** | Stacked Tank HP pools + AoE Support healing + Brigitte anti-dive completely invalidated the Damage role and negated Poke/Dive burst. | **Role Queue (2-2-2 Lock):** Enforced mandatory role diversity at the matchmaking/rules layer. |
| **Double Shield (Sigma + Orisa)** | Overlapping barrier uptime created massive effective HP walls that shut down Poke sightlines and stalled fights into tedious attrition. | **5v5 Transition (1 Tank) & Hero Reworks:** Eliminated dual-tank barrier stacking outright and reworked static shield tanks (e.g., Orisa) into active brawlers. |
| **Bunker / Pirate Ship (Bastion + Shields + Immortality)** | Static fortified positions (payload + barriers + turrets + Baptiste Immortality Field) turned single angles into high-DPS meat-grinders with zero downtime. | **Barrier/Hero Reworks & Mobility/Off-Angle Tools:** Reduced static barrier uptime, reworked Bastion out of immobile turret-camp loops, and emphasized high-ground/flank routes. |

---

## 3. Power Budgets & Hitbox / Mobility / Lethality Tradeoffs

Every hero's **power budget** allocates finite strength across **Effective HP (pool + armor/shields), Hitbox Size, Mobility, Defensive Cooldowns, and Effective Range/Lethality**. Over-indexing in one axis requires strict taxes in the others.

### A. Health Pools, Hitboxes, and Mobility Taxes
* **Hyper-Mobile Flankers (e.g., Tracer):** Paid for extreme horizontal mobility and tiny hurtboxes with the lowest base HP pools and strict close-range falloff.
* **High-HP Tanks (e.g., Reinhardt, Winston, Roadhog):** Large hurtboxes make them easy to hit and farm ultimate charge on; compensated with massive HP pools, armor/shield mitigation, and active defensive cooldowns.
* **Glass-Cannon Poke (e.g., Widowmaker, Zenyatta):** High long-range lethality or team damage amplification is taxed via low mobility, vulnerability in close quarters, and reliance on positioning/peel.

### B. The Season 9 Power-Budget Overhaul (Overwatch 2)
Prior to Season 9 (*Champions*), Blizzard identified a structural imbalance: **high baseline healing output** made sustained primary-fire damage feel unrewarding, forcing developers to pack hero power budgets into **instantaneous one-shots or extreme burst combos** just to secure kills.

Blizzard resolved this with four coupled systemic adjustments:
1. **Global HP Pool Scaling (+15%–20%):** Low-HP heroes gained +25 HP, standard 200–300 HP heroes gained +50 HP, and Tanks gained +75 to +100 HP (with armor and shields scaled proportionally). This lengthened baseline Time-to-Kill (TTK) and stripped reliability from cheap one-shot thresholds.
2. **Global Projectile & Attack Hitbox Expansion:** To prevent higher HP pools + fast movement mechanics from making aiming frustrating, Blizzard increased projectile/hitscan/beam attack sizes across the roster—shifting skill expression toward consistent tracking rather than burst lotteries.
3. **DPS Role Passive (20% Healing Reduction):** Damage heroes apply a 20% healing reduction debuff on damaged targets, directly breaking the "unkillable pocketed target" stalemate and rewarding coordinated focus fire.
4. **Universal Out-of-Combat Regeneration:** All roles gained a delayed passive health regen (weaker/slower than the Support role passive), freeing Support power budgets from constant out-of-combat top-off chores.

---

## 4. Cooldown Windows, Telegraphs & Ultimate Economy

Overwatch converts raw shooter mechanics into a tactical push-and-pull through three interlocking temporal systems.

### A. Cooldown Windows (Micro-Rhythm)
* Rather than continuous symmetrical firefights, combat alternates between **windows of safety** (shields intact, immortality/cleanse available, mobility off cooldown) and **windows of vulnerability**.
* High-level engagements revolve around **cooldown baiting**: forcing a Tank to drop/break a barrier, compelling a Support to spend an emergency save (e.g., Immortality Field, Suzu), or punishing a flanker the instant their escape cooldown is spent.

### B. Telegraph Design Philosophy (Readability vs. Counterplay)
Because team fights generate dense visual/audio clutter, Blizzard enforces strict **counterplay telegraphs** on high-impact abilities and ultimates so deaths rarely feel unpreventable:
* **Audio Differentiation:** Ultimates broadcast distinct, high-priority global voicelines that immediately encode **team allegiance** without requiring HUD inspection—for example, friendly Zenyatta ("Experience tranquility") vs. enemy Zenyatta ("Pass into the iris"), or enemy native-language cues (e.g., Genji's *"Ryūjin no ken o kurae!"*).
* **Visual Wind-Ups & Animation Locks:** Lethal abilities incorporate deliberate startup delays, silhouette/stance shifts, or mobility locks (e.g., Cassidy slowing down during *Deadeye*, D.Va's *"Nerf this!"* fuse timer), giving defenders an explicit reaction window to break line-of-sight, raise a barrier, use an escape, or stun the caster.

### C. Ultimate Economy (Macro Pacing & Investment)
Ultimate abilities operate as a **match-wide resource economy** across consecutive team fights:
* **Three Charge Vectors:**
  1. **Passive Generation:** Baseline automatic tick over time (historically 5 points/sec).
  2. **Damage Dealt:** Generally 1 point of damage = 1 point of ultimate charge.
  3. **Healing Done:** Generally 1 point of healing = 1 point of ultimate charge (with targeted exceptions for self-healing or damage-amplification beams like Mercy's).
* **Asymmetric Cost Calibration:** Ultimate point thresholds vary sharply by impact class—fast-charging tempo/pick ultimates (e.g., Tracer) cycle frequently to swing skirmishes, while high-cost fight-resetting ultimates (e.g., Lúcio's *Sound Barrier*, Zenyatta's *Transcendence*) require extended investment and act as strategic counters.
* **Investment Strategy (Spend vs. Hold):** Tuning charge rates prevents matches from devolving into unreadable ult-spam or stalling indefinitely. Teams track enemy ultimate percentages to decide when to **invest** ultimates to guarantee a fight win versus when to run a **"dry push"** (committing no ultimates) to bait enemy ultimates and carry an economy advantage into the next engagement.
