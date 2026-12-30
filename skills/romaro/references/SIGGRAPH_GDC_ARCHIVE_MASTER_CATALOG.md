# Master SIGGRAPH & GDC Game Talk Index Catalog (Archive Reference Directory)

> **Companion Volumes:** Vol 1 (`02_helium_assembled_design_doc.md`) · Vol 2 (`02b_helium_assembled_action_asymmetric_objectives.md`) · Vol 3 (`02c_helium_game_design_theory_and_economies.md`) · Vol 4 (`02d_helium_team_fortress_2_item_creep.md`) · Vol 5 (`02e_helium_siggraph_romero_gdc_canon.md`) · Vol 6 (`02f_helium_gdc_multiplayer_social_and_live_balance.md`)  
> **Purpose:** Fast-lookup catalog preserving all verified SIGGRAPH papers/courses, GDC Vault talks, and companion engineering publications (~194 indexed references across studio tables), paired with open archive retrieval paths including **Internet Archive (`archive.org`)** full-text collections and **`kesen.realtimerendering.com`**.  
> **Verification Policy:** Every title, speaker, studio, and venue below reflects search-verified records. Companion venues (QuakeCon, Evo, AIIDE, Digital Dragons, *Ray Tracing Gems II*, Steam Dev Days, Riot Tech Blog) are explicitly tagged where deep-dives occurred outside GDC/SIGGRAPH main tracks.

---

## 1. SIGGRAPH Game Presentations & Technical Papers Index

### 1A. Foundational Graphics, Crowd, Physics & Animation Papers

| Game / Franchise | Studio / Institution | Venue & Year | Verified Talk/Paper Title & Speaker(s) | Core Systems / Mechanics Covered |
| :--- | :--- | :--- | :--- | :--- |
| Foundational Crowd / AI Simulation | Symbolics Graphics Division | SIGGRAPH 1987 | *Flocks, Herds, and Schools: A Distributed Behavioral Model* — Craig Reynolds | Boids distributed behavioral model; local rules (collision avoidance, velocity matching, flock centering) for coordinated swarms and crowds |
| Foundational Crowd Navigation | University of Washington | SIGGRAPH 2006 | *Continuum Crowds* — Adrien Treuille, Seth Cooper, Zoran Popović | Real-time crowd locomotion treating large crowds as continuous fluids via dynamic potential fields without per-agent O(N²) collision checks |
| Foundational Real-Time Physics | AGEIA / ETH Zurich | VRIPHYS / Real-Time Physics 2006 | *Position Based Dynamics* — Matthias Müller, Bruno Heidelberger, Marcus Hennix, John Ratcliff | Direct position constraint projection bypassing force integration; fast, stable cloth, soft-body, and game physics simulation |
| Foundational Real-Time Physics | NVIDIA | MIG / Real-Time Physics 2016 | *XPBD: Position-Based Simulation of Compliant Constrained Dynamics* — Miles Macklin, Matthias Müller, Nuttapong Chentanez | Extended Position-Based Dynamics; compliance formulation making constraint stiffness independent of iteration count and timestep |
| Foundational Character Animation | University of Edinburgh | SIGGRAPH 2017 | *Phase-Functioned Neural Networks for Character Control (PFNN)* — Daniel Holden, Taku Komura, Jun Saito | Neural-network locomotion synthesis conditioned on a phase variable for continuous terrain-adaptive character control |
| Foundational Character Animation | Ubisoft / Independent | nucl.ai / GDC 2015–2016 | *Motion Matching and The Road to Next-Gen Animation* — Simon Clavet (GDC 2016); Motion Matching pioneered with Michael Büttner | Real-time pose-and-trajectory search over raw motion-capture databases replacing complex animation state machines |

---

### 1B. Valve, Bungie & id Software (SIGGRAPH)

| Game / Franchise | Studio | Venue & Year | Verified Talk/Paper Title & Speaker(s) | Core Systems / Mechanics Covered |
| :--- | :--- | :--- | :--- | :--- |
| Source Engine / *Half-Life 2* | Valve | SIGGRAPH 2006 (Advances in Real-Time Rendering) | *Shading in Valve's Source Engine* — Jason L. Mitchell | Half-Lambert diffuse, radiosity normal mapping, and stylized shading foundations in Source |
| *Team Fortress 2* | Valve | SIGGRAPH 2007 (Advances in Real-Time Rendering) | *Illustrative Rendering in Team Fortress 2* — Jason L. Mitchell | Non-photorealistic illustrative shading, silhouette rim lighting, and combat readability |
| *Team Fortress 2* / Source Engine | Valve | SIGGRAPH 2007 (Advances in Real-Time Rendering) | *Surface Detail Maps with Soft Self-Shadowing / Efficient Self-Shadowed Radiosity Normal Mapping* — Chris Green | Self-shadowed radiosity normal mapping for rich surface depth and indirect bounce cues |
| *Team Fortress 2* / Source Engine | Valve | SIGGRAPH 2007 (Advances in Real-Time Rendering) | *Simple, Fast Vector Texture Maps on GPU / Improved Alpha-Tested Magnification for Vector Textures and Special Effects* — Chris Green | Signed Distance Field (SDF) textures for crisp decals, HUD icons, signage, and fonts at low memory cost |
| *Half-Life: Alyx* | Valve | SIGGRAPH 2021 | *Character Locomotion in Half-Life: Alyx* — Joe van den Heuvel | VR player movement mechanics, comfort systems, and spatial world interaction |
| *Halo 3* | Bungie | SIGGRAPH 2008 (Advances in Real-Time Rendering) | *Lighting and Material of Halo 3* — Hao Chen | Spherical harmonic lighting, HDR encoding, and unified material shading on Xbox 360 |
| *Halo* / Bungie Engine | Bungie | SIGGRAPH 2009 (Advances in Real-Time Rendering) | *Lighting Research at Bungie* — Hao Chen, Natalya Tatarchuk | Precomputed radiance transfer and real-time indirect lighting research |
| *Halo: Reach* / *Destiny* | Bungie / Umbra | SIGGRAPH 2011 (Advances in Real-Time Rendering) | *Making Game Worlds from Polygon Soup: Visibility, Spatial Hierarchy and Rendering Challenges* — Hao Chen, Ari Silvennoinen, Natalya Tatarchuk | Large-world visibility culling, spatial hierarchies, and Umbra-backed occlusion |
| *Destiny* | Bungie | SIGGRAPH 2013 (Advances in Real-Time Rendering) | *Mythic Science Fiction in Real-Time: Destiny Rendering Engine* — Natalya Tatarchuk | Cross-generation shared-world renderer architecture and TFX shader system foundations |
| *Destiny* | Bungie | SIGGRAPH 2014 (Course) | *Destiny Character-Animation System and Lessons Learned* — Yongjoon Lee, Joe Stapataro, Tam Armstrong | Runtime animation rigs, action systems, and networked animation under strict CPU/memory budgets |
| *Destiny* | Bungie | SIGGRAPH 2014 (Course) | *Creating Content to Deliver Destiny's Investment Game: One Solution to Rule Them All* — Bungie Team | Scalable asset and investment-content pipelines for shared-world shooters |
| *Destiny* | Bungie | SIGGRAPH 2014 (Course) | *Character Heads Creation Pipeline and Rendering in Destiny* — Bungie Team | Modular customizable character head production and skin/hair rendering |
| *Destiny* / *Destiny 2* | Bungie | SIGGRAPH 2017 (Advances in Real-Time Rendering) | *The Destiny Particle Architecture* — Brandon Whitley | Scalable cross-platform GPU/CPU particle systems and artist-facing VFX workflows |
| *DOOM* (2016) | id Software | SIGGRAPH 2016 (Advances in Real-Time Rendering) | *The Devil Is in the Details: idTech 666* — Tiago Sousa, Jean Geffroy | Forward+ clustered shading, megatextures, physical lighting, and 60Hz console optimization in idTech 6 |
| *DOOM Eternal* | id Software | SIGGRAPH 2020 (Advances in Real-Time Rendering) | *Rendering the Hellscape of DOOM Eternal* — Jean Geffroy, Axel Gneiting, Yixin Wang | idTech 7 GPU-driven pipelines, virtual texturing updates, decal systems, and high-framerate performance |
| *DOOM: The Dark Ages* | id Software | SIGGRAPH 2025 (Advances in Real-Time Rendering) | *Fast as Hell: idTech 8 Global Illumination (DOOM: The Dark Ages)* — Tiago Sousa | idTech 8 real-time global illumination, GPU triangle culling, and hybrid binning at 60Hz+ |
| *Indiana Jones and the Great Circle* | MachineGames / id Software | SIGGRAPH 2025 (Advances in Real-Time Rendering) | *Strand-Based Hair and Fur in "Indiana Jones and the Great Circle"* — MachineGames & id Software Engineering Teams | Real-time strand-based hair and fur simulation/rendering in idTech |

---

### 1C. Activision (*Call of Duty*), EA DICE (Frostbite), Blizzard & Ubisoft (SIGGRAPH)

| Game / Franchise | Studio | Venue & Year | Verified Talk/Paper Title & Speaker(s) | Core Systems / Mechanics Covered |
| :--- | :--- | :--- | :--- | :--- |
| *Call of Duty: Black Ops* | Treyarch | SIGGRAPH 2011 (Advances in Real-Time Rendering) | *Physically-Based Lighting in Call of Duty: Black Ops* — Dimitar Lazarov | Early console physically based specular/diffuse lighting pipeline at 60 fps |
| *Call of Duty: Advanced Warfare* | Sledgehammer / Activision | SIGGRAPH 2014 (Advances in Real-Time Rendering) | *Next Generation Post Processing in Call of Duty: Advanced Warfare* — Jorge Jimenez | Filmic bloom, depth of field, motion blur, and temporal/spatial post-processing |
| *Call of Duty: Infinite Warfare* | Infinity Ward / Activision | SIGGRAPH 2017 (Advances in Real-Time Rendering) | *Improved Culling for Tiled and Clustered Rendering in Call of Duty: Infinite Warfare* — Michal Drobot | High-efficiency tiled/clustered light culling and bandwidth reduction |
| *Call of Duty: Infinite Warfare* | Infinity Ward / Activision | SIGGRAPH 2017 (Advances in Real-Time Rendering) | *Dynamic Temporal Antialiasing in Call of Duty: Infinite Warfare* — Jorge Jimenez | Dynamic TAA stability, ghosting mitigation, and sub-pixel reconstruction |
| *Call of Duty: WWII* | Sledgehammer Games | SIGGRAPH 2018 (Advances in Real-Time Rendering) | *Material Advances in Call of Duty: WWII* — Danny Chan | Surface occlusion models and normal-to-gloss mipmapping for anti-aliased materials |
| *Call of Duty: Modern Warfare* | Infinity Ward / Activision | SIGGRAPH 2020 (Advances in Real-Time Rendering) | *Software-based Variable Rate Shading in Call of Duty: Modern Warfare* — Michal Drobot | Software VRS, shading rate heuristics, and frame-time scaling across platforms |
| *Call of Duty* | Activision | SIGGRAPH 2023 (Advances in Real-Time Rendering) | *Ask Me Anything: Super Terrain (Call of Duty)* — Activision Engineering | Large-scale open-world terrain representation, streaming, and shading |
| *Call of Duty* | Activision | SIGGRAPH 2024 (Advances in Real-Time Rendering) | *Neural Light Grid: Modernizing Irradiance Volumes with Machine Learning* — Michał Iwanicki | Machine-learning compression and evaluation of dynamic irradiance volumes |
| *Call of Duty* | Activision | SIGGRAPH 2024 (Advances in Real-Time Rendering) | *Hemispherical Lighting Insights from Call of Duty Production Lessons* — Thomas Roughton, Peter-Pike Sloan, Ari Silvennoinen, Peter Shirley | Lightmap blending and cone-occlusion models for spherical harmonic lighting grids |
| *Call of Duty* | Activision | SIGGRAPH 2025 (Advances in Real-Time Rendering) | *Adaptive Voxel-Based Order-Independent Transparency (AVBOIT)* — Michal Drobot | Production OIT for complex layered foliage, smoke, and VFX |
| *Battlefield* / Frostbite | EA DICE | SIGGRAPH 2007 (Advances in Real-Time Rendering) | *Frostbite Rendering Architecture and Case Study: Terrain Rendering* — Johan Andersson | Procedural/clipmapped terrain architecture and early Frostbite pipeline |
| *Battlefield: Bad Company 2* / Frostbite | Geomerics / EA DICE | SIGGRAPH 2010 (Advances in Real-Time Rendering) | *A Real-Time Radiosity Architecture for Video Games* — Sam Martin, Per Einarsson | Real-time precomputed radiosity (Enlighten) integration for destructible environments |
| *Battlefield 3* & *Need for Speed: The Run* | EA Black Box / EA Montreal | SIGGRAPH 2011 (Advances in Real-Time Rendering) | *More Performance! Five Rendering Ideas from Battlefield 3 and Need For Speed: The Run* — John White, Colin Barré-Brisebois | Console frame-budget optimizations, deferred shading, and post-processing tricks |
| *Star Wars Battlefront* | EA DICE | SIGGRAPH 2016 (Advances in Real-Time Rendering) | *Rendering Inside Star Wars Battlefront* — Johan Andersson, Anders Egleus | Photogrammetry pipelines, Frostbite PBR, and large-scale atmospheric environments |
| *Battlefield* / Frostbite | EA DICE | SIGGRAPH 2019 (Advances in Real-Time Rendering) | *Strand-based Hair Rendering and Simulation in Frostbite* — Sebastian Tafuri | High-performance GPU hair strand simulation and shading |
| *Madden NFL 21* / Frostbite | EA SEED | SIGGRAPH 2021 (Talk) | *Swish: Neural Network Cloth Simulation on 'Madden NFL 21'* — Christopher Lewin, James Cobb, James Power | Neural-network-accelerated real-time jersey/cloth simulation |
| Frostbite Engine | EA | SIGGRAPH 2024 (Advances in Real-Time Rendering) | *Flexible and Extensible Shader Authoring in Frostbite with Serac* — Simon Taylor | Node-based shader authoring and multi-platform shader compilation |
| EA Sports / Frostbite | EA Sports / Frostbite | SIGGRAPH 2024 (Advances in Real-Time Rendering) | *An update on the Global Illumination Based on Surfels (GIBS) lighting system* — EA Sports / Frostbite Team | Dynamic diffuse surfel-based global illumination without baked lightmaps |
| *StarCraft II* | Blizzard Entertainment | SIGGRAPH 2008 (Advances in Real-Time Rendering) | *Rendering Techniques From StarCraft II* — Dominic Filion, Rob McNaughton | Deferred lighting, unit readability, and terrain/VFX rendering for RTS scale |
| *Overwatch 2* | Blizzard Entertainment | SIGGRAPH (Advances in Real-Time Rendering) | *Evolving Global Illumination in Overwatch 2* — Blizzard Engineering | Modernizing legacy GI into a low-friction artist workflow preserving stylized readability |
| *Far Cry 3* / Ubisoft | Ubisoft Montreal | SIGGRAPH 2012 (Advances in Real-Time Rendering) | *Rock-Solid Shading: Image Stability Without Sacrificing Detail* — Stephen Hill | Specular anti-aliasing and normal-map variance filtering for shimmer-free rendering |
| *Assassin's Creed IV* / Anvil | Ubisoft Montreal | SIGGRAPH 2014 (Advances in Real-Time Rendering) | *Volumetric Fog: Unified Compute Shader-Based Solution to Atmospheric Scattering* — Bartłomiej ("Piotr") Wronski | Froxel-grid compute-shader volumetric fog (industry-standard atmospheric pipeline) |
| Area Lighting / *Unreal* & *Ubisoft* | Epic Games / Ubisoft | SIGGRAPH 2016 (Advances in Real-Time Rendering) | *Real-Time Area Lighting: A Journey from Research to Production* — Eric Heitz, Stephen Hill | Linearly Transformed Cosines (LTC) for real-time polygonal area lights |
| *Assassin's Creed Shadows* | Ubisoft Montréal | SIGGRAPH 2025 (Advances in Real-Time Rendering) | *Ray Tracing the World of Assassin's Creed Shadows* — Melino Conte, Luc Leblanc | Open-world ray-traced global illumination and reflections for dynamic seasons/time-of-day |

---

### 1D. Sony Studios (Naughty Dog, Guerrilla, Santa Monica, Sucker Punch, Insomniac, Media Molecule, Polyphony)

| Game / Franchise | Studio | Venue & Year | Verified Talk/Paper Title & Speaker(s) | Core Systems / Mechanics Covered |
| :--- | :--- | :--- | :--- | :--- |
| *Uncharted 4: A Thief's End* | Naughty Dog | SIGGRAPH 2016 (Advances in Real-Time Rendering) | *The Technical Art of Uncharted 4* — Waylon Brinck, Andrew Maximov | PBR asset pipelines, skin/eye shading, micro-shadowing, and PS4 material authoring |
| *The Last of Us Part II* | Naughty Dog | SIGGRAPH 2020 (Advances in Real-Time Rendering / Talks) | *GPU Driven Effects of The Last of Us Part II* — Artem Kovalovs | Compute-shader particle systems (blood, snow, rain) interacting with world geometry |
| *The Last of Us Part II* | Naughty Dog | SIGGRAPH 2020 | *Low-Level Optimizations in The Last of Us Part II* — Parikshit Saraswat | PS4 shader, alpha-geometry, and frame-time profiling optimizations |
| *The Last of Us Part II* | Naughty Dog | SIGGRAPH 2020 | *Volumetric Fog of The Last of Us Part II* — Artem Kovalovs | View-space frustum voxel (froxel) fog blending seamlessly with transparents and particles |
| *The Last of Us Part II* | Naughty Dog | SIGGRAPH 2020 | *The Technical Art of The Last of Us Part II* — Waylon Brinck, Steven Tang | Wetness/rain surface shaders, eye rendering, and technical art pipelines |
| *The Last of Us Part II* | Naughty Dog | SIGGRAPH 2020 | *Lighting Technology of The Last of Us Part II* — Hawar Doghramachi | Ambient lighting architecture across dense, contrasting environments |
| *The Last of Us Part II* | Naughty Dog | SIGGRAPH Asia 2020 | *Advances in Real-time Cinematics in The Last of Us Part II* — Mari Wang, Abhishek Arora | Real-time cinematic lighting, camera, and character fidelity workflows |
| *Killzone Shadow Fall* | Guerrilla Games | SIGGRAPH 2014 (Advances in Real-Time Rendering) | *Reflections and Volumetrics of Killzone Shadow Fall* — Michal Valient | Screen-space reflections, volumetric lighting, and early PS4 compute pipelines |
| *Horizon Zero Dawn* | Guerrilla Games | SIGGRAPH 2017 (Advances in Real-Time Rendering) | *Nubis: Authoring Real-Time Volumetric Cloudscapes with the Decima Engine* — Andrew Schneider | Ray-marched procedural volumetric cloudscapes and weather authoring |
| *Horizon Forbidden West* | Guerrilla Games | SIGGRAPH 2022 (Advances in Real-Time Rendering) | *Nubis, Evolved: Real-Time Volumetric Clouds for Skies, Environments, and VFX* — Andrew Schneider | Next-gen volumetric clouds, environmental haze, and VFX integration in Decima |
| *Horizon Forbidden West* | Guerrilla Games | SIGGRAPH 2022 (Advances in Real-Time Rendering) | *Rendering Water in Horizon Forbidden West* — Hugh Malan | Large-scale ocean waves, shoreline interaction, and underwater rendering |
| *God of War III* | Sony Santa Monica | SIGGRAPH 2011 (Advances in Real-Time Rendering) | *Dynamic Lighting in God of War 3* — Vassily Filippov | Deferred/dynamic lighting architecture on PlayStation 3 SPU/RSX |
| *God of War* (2018) | Sony Santa Monica | SIGGRAPH 2019 (Advances in Real-Time Rendering) | *Interactive Wind and Vegetation in 'God of War'* — Sean Feeley | Dynamic wind field simulation driving foliage and cloth interaction |
| *Ghost of Tsushima* | Sucker Punch Productions | SIGGRAPH 2021 (Advances in Real-Time Rendering) | *Real-Time Samurai Cinema: Lighting, Atmosphere, and Tonemapping in Ghost of Tsushima* — Jasmin Patry | Sky-visibility SH irradiance probes, multi-scattering Rayleigh atmosphere, SGGX microflake materials, stylized tonemapping |
| *Resistance* / Insomniac Engine | Insomniac Games | SIGGRAPH 2012 (Advances in Real-Time Rendering) | *CSM Scrolling, an Acceleration Technique for the Rendering of Cascaded Shadow Maps* — Mike Acton | Temporal cache scrolling for Cascaded Shadow Maps to slash shadow-pass draw calls |
| *LittleBigPlanet* | Media Molecule | SIGGRAPH 2009 (Advances in Real-Time Rendering) | *Graphics Engine Postmortem from LittleBigPlanet* — Alex Evans | PS3 SPU/GPU architecture and tactile material rendering |
| *LittleBigPlanet 2* | Media Molecule | SIGGRAPH 2011 (Advances in Real-Time Rendering) | *Two Uses of Voxels in LittleBigPlanet 2's Graphics Engine* — Alex Evans, Anton Kirczenow | Voxel-based lighting and global illumination approximations |
| *Gran Turismo Sport* | Polyphony Digital | SIGGRAPH 2017 (Advances in Real-Time Rendering) | *Approaches to Real-Time Photorealism in Gran Turismo Sport* — Yuki Kihara | Wide-gamut/HDR rendering and physically based automotive paint shaders |

---

### 1E. Epic (*Unreal Engine*), Rockstar, Remedy, CDPR, Crytek, Thatgamecompany, Unity & Multi-Studio (SIGGRAPH)

| Game / Franchise | Studio | Venue & Year | Verified Talk/Paper Title & Speaker(s) | Core Systems / Mechanics Covered |
| :--- | :--- | :--- | :--- | :--- |
| *Unreal Engine 4* | Epic Games | SIGGRAPH 2012 (Advances in Real-Time Rendering) | *The Technology Behind the "Unreal Engine 4 Elemental Demo"* — Martin Mittring | Early UE4 deferred PBR, SVOGI/voxel cone tracing experiments, and GPU particles |
| *Unreal Engine 4* | Epic Games | SIGGRAPH 2013 (Physically Based Shading Course) | *Real Shading in Unreal Engine 4* — Brian Karis | Landmark PBR formulation: GGX specular, Schlick Fresnel, metallic-roughness workflow |
| *Unreal Engine 4* | Epic Games | SIGGRAPH 2014 (Advances in Real-Time Rendering) | *High-Quality Temporal Supersampling* — Brian Karis | Temporal Anti-Aliasing (TAA) architecture adopted industry-wide |
| *Unreal Engine 4* / *Fortnite* | Epic Games | SIGGRAPH 2015 (Advances in Real-Time Rendering) | *Dynamic Occlusion with Signed Distance Fields* — Daniel Wright | Distance-field ambient occlusion and soft shadows for dynamic worlds |
| *Unreal Engine 5* | Epic Games | SIGGRAPH 2021 (Advances in Real-Time Rendering) | *A Deep Dive into Nanite Virtualized Geometry* — Brian Karis | Virtualized micropolygon geometry, software/hardware hybrid rasterization, cluster LODs |
| *Unreal Engine 5* (*The Matrix Awakens*) | Epic Games | SIGGRAPH 2022 (Advances in Real-Time Rendering) | *Ray Tracing Open Worlds in Unreal Engine 5* — Patrick Kelly, Aleksander Netzel, Tiago Costa | Hardware ray tracing and Lumen scaling across dense open-world cities |
| *Unreal Engine 5* | Epic Games | SIGGRAPH 2023 (Advances in Real-Time Rendering) | *Layered Materials in Unreal Engine 5* — Sébastien Hillaire, Charles de Rousiers | Substrate unified layered material and shading system |
| *Unreal Engine 5* | Epic Games / NVIDIA | SIGGRAPH 2025 (Advances in Real-Time Rendering) | *MegaLights: Stochastic Direct Lighting in Unreal Engine 5* — Krzysztof Narkowicz, Tiago Costa | Reservoir-sampled stochastic direct lighting with hundreds of shadow-casting lights |
| *Red Dead Redemption 2* | Rockstar North | SIGGRAPH 2019 (Advances in Real-Time Rendering) | *Creating the Atmospheric World of Red Dead Redemption 2: A Complete and Integrated Solution* — Fabian Bauer | Unified volumetric clouds, multi-scattering atmosphere, fog, and dynamic weather lighting |
| *Rockstar Advanced Game Engine (RAGE)* | Rockstar Games | SIGGRAPH 2009 (Advances in Real-Time Rendering) | *The Light Pre-Pass Renderer: Renderer Design for Efficient Support of Multiple Lights* — Wolfgang Engel | Deferred lighting / light pre-pass architecture for multi-light scenes |
| *Quantum Break* | Remedy Entertainment | SIGGRAPH 2015 (Advances in Real-Time Rendering) | *Multi-Scale Global Illumination in Quantum Break* — Ville Timonen, Mikko Haikonen | Voxel-based and screen-space multi-scale global illumination |
| *Control* | NVIDIA / Remedy | *Ray Tracing Gems II* (2021 Companion) | *Ray Tracing in Control* — Juha Sjöholm, Paula Jukarainen, Tatu Aalto | Production DXR reflections, diffuse GI, and contact shadows in Northlight *(published in RTG II rather than SIGGRAPH)* |
| *Alan Wake 2* | Remedy Entertainment | Digital Dragons 2024 *(Companion)* | *GPU-driven Rendering with Mesh Shaders in Alan Wake 2* — Erik Jansson | Northlight meshlet/mesh-shader GPU-driven culling for dense forests *(presented at Digital Dragons rather than SIGGRAPH)* |
| *The Witcher 3* / REDengine 3 | CD Projekt RED | SIGGRAPH 2013 (Advances in Real-Time Rendering) | *The REDengine 3 Character Pipeline* — Balazs Torok, Krzysztof Krzyścin | Next-gen character skin, hair, and authoring pipeline for open-world RPGs |
| *Cyberpunk 2077* | CD Projekt RED | SIGGRAPH 2021 | *Cyberspaces and Braindances in 'Cyberpunk 2077'* — Krzysztof Krzyścin, Oskar Świerad, Peter Ankermann | Point-cloud/volumetric spatial reconstruction and stylized shader effects |
| *Journey* | thatgamecompany | SIGGRAPH 2012 (Advances in Real-Time Rendering) | *Dynamic Sand Simulation and Rendering in Journey* — John Edwards | Sparkle/glint BRDFs, normal-mapped heightfield sand deformation, and desert shading |
| *The Order: 1886* | Ready at Dawn | SIGGRAPH 2015 (Advances in Real-Time Rendering) | *Rendering the Alternate History of The Order: 1886* — Matt Pettineo | Filmic post-processing, anisotropic cloth/metal PBR, and area light approximations |
| *CryEngine 2 / 3* & *Ryse* | Crytek | SIGGRAPH 2007–2014 (Advances in Real-Time Rendering) | *Finding Next Gen – CryEngine 2* (Martin Mittring, 2007); *Light Propagation Volumes* (Anton Kaplanyan, 2009); *Secrets of CryENGINE 3* (Tiago Sousa et al., 2011); *Rendering Techniques in Ryse* (Nicolas Schulz, Theodor Mader, 2014) | Screen-space AO, Light Propagation Volumes (LPV), physically based shading, and order-independent/AA pipelines |
| *Just Cause* / Avalanche Engine | Avalanche Studios | SIGGRAPH 2012–2013 (Advances in Real-Time Rendering) | *Graphics Gems for Games* (Emil Persson, 2012); *Practical Clustered Deferred and Forward Shading* (Ola Olsson, Emil Persson, 2013) | Clustered shading data structures and open-world GPU optimizations |
| *The Callisto Protocol* | Striking Distance Studios | SIGGRAPH 2023 (Advances in Real-Time Rendering) | *The Character Rendering Art of 'The Callisto Protocol'* — Jorge Jimenez et al. | Photorealistic skin, eye, hair, and gore/wetness material rendering in UE4 |
| Unity *Enemies* Demo | Unity Technologies | SIGGRAPH 2022 (Advances in Real-Time Rendering) | *Probe-based Lighting, Strand-Based Hair System, and Physical Hair Shading in Unity's 'Enemies'* — Francesco Cifariello Ciardi | Adaptive probe volumes and strand-based digital human hair |
| Mobile Cluster Rendering | Tencent Games | SIGGRAPH 2024 (Advances in Real-Time Rendering) | *Seamless Rendering on Mobile: The Magic of Adaptive LOD Pipeline* — Shun Cao | Cluster-based adaptive LOD geometry pipeline scaled for mobile GPUs |
| *HypeHype* | HypeHype | SIGGRAPH 2025 (Advances in Real-Time Rendering) | *Stochastic Tile-Based Lighting in HypeHype* — Jarkko Lempiäinen | Stochastic tile-based direct lighting for mobile/UGC sandboxes |
| *Capcom RE Engine* | Capcom | GDC 2026 *(see GDC section)* | *(Note: Capcom's recent RE Engine path-tracing/meshlet talks were presented at GDC 2026 and CEDEC rather than SIGGRAPH main courses)* | Meshlets and real-time path tracing in RE Engine |

---

## 2. GDC Multiplayer, Combat, AI, Level Design, Netcode & Economy Hall-of-Fame Catalog

### 2A. Shooters, Multiplayer Netcode, Matchmaking & Co-op AI

| Game / Franchise | Studio | Venue & Year | Verified Talk/Paper Title & Speaker(s) | Core Systems / Mechanics Covered |
| :--- | :--- | :--- | :--- | :--- |
| *DOOM* (1993) | id Software | GDC 2011 | *Classic Game Postmortem: DOOM* — John Romero, Tom Hall | Level design rules, pacing, engine constraints, and birth of deathmatch |
| *DOOM* (2016) | id Software | GDC 2017 | *Bringing Hell to Life: AI and Full Body Animation in 'DOOM'* — Jake Campbell | Push-forward combat AI behavior, dynamic traversal, and full-body combat animation |
| *DOOM* (2016) | id Software | GDC 2017 | *DOOM: Behind the Music* — Mick Gordon | Adaptive interactive combat music routing and dynamic intensity stems |
| *DOOM Eternal* | id Software | QuakeCon 2018–2019 *(Companion)* | *DOOM Eternal Gameplay Reveal & BATTLEMODE Deep Dives* / *Embracing Push Forward Combat in DOOM* — Hugo Martin *(Note: Hugo Martin's combat design deep-dives were at QuakeCon/keynotes rather than GDC Vault)* | Resource-loop combat ("push-forward" chainsaw/glory kill/flame belch), enemy weak points, asymmetrical multiplayer |
| *Halo: Combat Evolved* | Bungie | GDC 2002 | *The Illusion of Intelligence: The Integration and Level Design in Halo* — Jaime Griesemer, Chris Butcher | AI behavior trees/combat dialog, encounter scripting, and "30 seconds of fun" loop |
| *Halo: Combat Evolved* | Bungie | GDC 2003 | *Halo: Development Evolved* — Jaime Griesemer, Mat Noguchi, Marty O'Donnell | Core combat sandbox tuning, AI/engine tradeoffs, and adaptive audio |
| *Halo 2* | Bungie | GDC 2005 | *Audio Production for Halo 2* — Marty O'Donnell, Jay Weinland | Combat audio feedback, interactive score, and Xbox spatial mixing |
| *Halo 3* | Bungie | GDC 2008 | *Environment Design in HALO 3* — Mike Zak | Sightlines, traversal readability, and multiplayer/campaign arena construction |
| *Halo 3* | Bungie | GDC 2008 | *E Pluribus Unum: Matchmaking in HALO 3* — Chris Butcher | Skill-based matchmaking (TrueSkill), party balancing, and playlist architecture |
| *Halo 3* | Bungie | GDC 2010 | *Design in Detail: Changing the Time Between Shots for the Sniper Rifle from 0.5 to 0.7 Seconds for Halo 3* — Jaime Griesemer | Micro-tuning weapon feel, cadence, and counterplay through millisecond changes |
| *Halo* | Bungie | GDC 2011 | *Design in Detail: Changing the Muzzle Velocity of the Plasma Rifle Bolt on Legendary Difficulty in HALO* — Jaime Griesemer | Difficulty tuning, projectile dodgeability, and risk-reward combat pacing |
| *Halo: Reach* | Bungie | GDC 2011 | *HALO: REACH Effects Tech* — Chris Tchou | GPU-driven colliding particles and low-res transparency tricks |
| *Destiny* | Bungie | GDC 2013 | *Brave New World: New Bungie IP* — Christopher Barrett, Joe Staten | World-building pillars and transitioning from *Halo* to a shared-world shooter |
| *Destiny* | Bungie | GDC 2015 | *Shared World Shooter: Destiny's Networked Mission Architecture* — Justin Truman | Hybrid client-host/dedicated server topology for seamless public spaces and instances |
| *Destiny* | Bungie | GDC 2015 | *Multithreading the Entire Destiny Engine* — Barry Genova | Job-graph engine architecture for multi-core simulation and rendering |
| *Destiny 2* | Bungie | GDC 2022 | *From Box Products to Live Service: How 'Destiny 2' Transformed Bungie* — Justin Truman | Live-service cadence, seasonal pipelines, and player-retention architecture |
| *Destiny 2* | Bungie | GDC 2022 | *Design Sandbox: Analog vs. Digital* — Greg Peng | Action-game sandbox systems design and systemic interactions |
| *Half-Life* & *Team Fortress* | Valve | GDC 2000 | *Half-Life and Team Fortress Networking* — Yahn Bernier | Client-side prediction, lag compensation (entity interpolation & hit-rewind), snapshot delta compression |
| *Half-Life 2* | Valve | GDC 2006 | *Valve's Design Process for Creating Half-Life 2* — Brian Jacobson, David Speyrer | Iterative playtesting ("cabal" process), pacing, and physics-driven puzzle/combat spaces |
| *Portal* | Valve | GDC 2008 | *A PORTAL Post-Mortem: Integrating Writing and Design* — Kim Swift, Erik Wolpaw *(Jeep Barnett co-authored the companion 2008 Game Developer magazine feature)* | Puzzle onboarding, spatial mechanics, and integrating comedy/narrative into level progression |
| *Team Fortress 2* | Valve | GDC 2008 | *Stylization with a Purpose: The Illustrative World of TEAM FORTRESS 2* — Jason Mitchell | Class silhouette readability, value contrast, and illustrative art direction |
| *Left 4 Dead* | Valve / Turtle Rock | GDC 2009 | *From COUNTER-STRIKE to LEFT 4 DEAD: Creating Replayable Cooperative Experiences* — Michael Booth | Mandatory co-op design, special infected synergies, and dynamic pacing |
| *Left 4 Dead* | Valve / Turtle Rock | AIIDE 2009 *(Companion)* | *The AI Systems of Left 4 Dead* — Michael Booth | The AI Director: pacing intensity metrics, procedural mob/boss spawning, and item placement |
| *Portal 2* / *L4D2* | Valve | GDC 2011 | *Biofeedback in Gameplay: How Valve Measures Physiology to Enhance Gaming Experience* — Mike Ambinder | Biometric playtesting (skin conductance, heart rate, eye tracking) to tune arousal and pacing |
| *Portal 2* | Valve | GDC 2012 | *Creating a Sequel to a Game That Doesn't Need One* — Chet Faliszek, Erik Wolpaw | Expanding mechanics without bloat, co-op communication, and narrative structure |
| SteamVR / Valve VR | Valve | GDC 2015–2016 | *Advanced VR Rendering* (2015) & *Advanced VR Rendering Performance* (2016) — Alex Vlachos | Fixed-foveated rendering, adaptive quality, and sub-pixel MSAA for 90Hz VR |
| *Overwatch* | Blizzard Entertainment | GDC 2016 | *Overwatch: How a Hero Is Mei'd* — David Anthony Gibson | Hero silhouette/animation language, weight, and personality under FPS gameplay constraints |
| *Overwatch* | Blizzard Entertainment | GDC 2016 | *Overwatch - The Elusive Goal: Play by Sound* — Scott Lawlor, Tomas Neumann | Threat-prioritized mix, directional weapon/ultimate cues, and audio-first combat awareness |
| *Overwatch* | Blizzard Entertainment | GDC 2017 | *'Overwatch' Gameplay Architecture and Netcode* — Timothy Ford | ECS architecture, deterministic simulation, "favor the shooter" reconciliation, and input buffering |
| *Overwatch* | Blizzard Entertainment | GDC 2017 | *Networking Scripted Weapons and Abilities in Overwatch* — Dan Reed | Statescript visual state-machine language with automatic client prediction and rollback |
| *Overwatch* | Blizzard Entertainment | GDC 2017 | *Thinking Globally: Building the Optimistic Future of Overwatch* — Michael Chu | Transmedia world-building and embedding hero identity into kit design |
| *Overwatch* | Blizzard Entertainment | GDC 2017 | *Animation Bootcamp: The First Person Animation of Overwatch* — Matthew Boehm | First-person viewmodel personality, recoil feel, and readability |
| *League of Legends* | Riot Games | GDC 2013 | *Research-Informed Measures for Managing Toxic Behavior in Online Games* — Jeffrey Lin | Player-behavior psychology, Tribunal/chat interventions, and positive-reinforcement loops |
| *League of Legends* | Riot Games | GDC 2017 | *Creating League of Legends Champions: Our Production Framework Revealed* — Jeremy Lee | Champion ideation, kit cohesion, counterplay pillars, and cross-disciplinary pods |
| *League of Legends* | Riot Games | GDC 2018 | *The Engineering Journey of Riot Esports* — Steve Martin | Tournament realm stability, broadcast observers, and competitive netcode/tooling |
| *VALORANT* | Riot Games | Riot Tech Blog *(Companion)* | *Peeking into VALORANT's Netcode* — Matt deWet, David Straily *(Note: published on Riot Tech Blog rather than GDC Vault)* | 128-tick server pipeline, peeker's advantage mitigation, and packet buffering |
| *Titanfall* & *Titanfall 2* | Respawn Entertainment | GDC 2017 | *The Evolution of Rodeo in 'Titanfall'* (Chin Xiang Chong); *Solving Titan Sized Problems: Evolving Titan Combat in 'Titanfall 2'* (Carlos Pineda); *Designing Unforgettable Titanfall Single Player Levels with Action Blocks* (Chris Dionne) | Pilot-vs-Titan asymmetry, rodeo counterplay, and modular "action block" level design ("Effect and Cause") |
| *Apex Legends* | Respawn Entertainment | GDC 2024–2026 | *The Evolution of Matchmaking in Apex Legends* (Christopher Pierse, Samy Duc, GDC 2024); *'Apex Legends': Preventing Exploits...* (Ian Holstead, GDC 2025) *(Note: Respawn has no dedicated GDC talk solely on the ping system)* | Skill/engagement matchmaking modeling and live-service anti-exploit hardening |
| *Deep Rock Galactic* | Ghost Ship Games | GDC 2023 | *Developing a Live Game That Never Truly Left Early Access* — Mikhail Akopyan | Co-op class synergy, procedural cave design, and community-driven Early Access cadence |
| *Helldivers 2* | Arrowhead Game Studios | GDC 2025 | *'Helldivers 2': Capturing Lightning in a Bottle* — Johan Pilestedt | Friendly-fire slapstick co-op, Galactic War metagame, and live-service scaling |
| *Splatoon* & *Splatoon 2* | Nintendo | GDC 2018 | *Splatoon and Splatoon 2: How to Invent a Stylish Franchise with Global Appeal* — Hisashi Nogami | Territory-control ink mechanics replacing kill-focused scoring, mobility/stealth loop, street-style identity |
| *Rainbow Six Siege* | Ubisoft Montreal | GDC 2016 | *Rendering 'Rainbow Six \| Siege'* — Jalal El Mansouri | Dynamic destruction lighting and tactical interior visibility |
| *Rainbow Six Siege* | Ubisoft Montreal | GDC 2018 | *Intelligent Game Design on 'Rainbow Six Siege'* — Leroy Athanassoff, Geoffroy Mouret | Asymmetric operator gadgets, destructible-wall sightlines, and tactical information warfare |
| *Sea of Thieves* | Rare | GDC 2018–2019 | *Visual Adventures on 'Sea of Thieves'* (Ryan Stevenson, 2018); *Adopting Continuous Delivery* (Jafar Soltani, 2018); *Automated Testing of Gameplay Features in 'Sea of Thieves'* (Robert Masella, 2019) | Stylized pirate world-building, continuous live-ops deployment, and automated multiplayer bot testing |
| *Rocket League* | Psyonix | GDC 2018 | *It IS Rocket Science! The Physics of 'Rocket League' Detailed* — Jared Cone | Fixed-timestep Bullet physics tuning, car hitbox standardization, and client-predicted ball/car netcode |

---

### 2B. Fighting Games, Action Combat, Open World & Narrative Systems (GDC)

| Game / Franchise | Studio | Venue & Year | Verified Talk/Paper Title & Speaker(s) | Core Systems / Mechanics Covered |
| :--- | :--- | :--- | :--- | :--- |
| *Guilty Gear Xrd* | Arc System Works | GDC 2015 | *GuiltyGearXrd's Art Style: The X Factor Between 2D and 3D* — Junya C. Motomura | Limited-frame animation timing, per-vertex shadow thresholds, and 3D-to-2D anime fidelity |
| *Street Fighter V* | Capcom | GDC 2017 | *Art Direction of 'Street Fighter V': The Role of Art in Fighting Games* — Toshiyuki Kamei | Hitbox/hurtbox readability, pose exaggeration, and frame-data visual clarity |
| *Mortal Kombat* & *Injustice 2* | NetherRealm Studios | GDC 2018 | *8 Frames in 16ms: Rollback Networking in Mortal Kombat and Injustice 2* — Michael Stallone | Deterministic state save/restore, multi-frame resimulation within 16ms budget |
| *GGPO* (Rollback Middleware) | Radiant / GGPO | Game Developer Mag 2012 / Evo 2017 *(Companion)* | *Fight the Lag! The Trick Behind GGPO's Low-Latency Netcode* — Tony Cannon *(Note: GDM/Evo rather than GDC)* | Speculative input prediction and deterministic state rollback for fighting games |
| *Devil May Cry 5* | Capcom | GDC 2019 | *Devil May Cry 5: Creating a Standout Action Game* — Hideaki Itsuno, Michiteru Okabe, Matt Walker | Stylish-action combat feel, cancel windows, camera framing, and enemy telegraphing |
| *Bloodborne* | Sony / FromSoftware | GDC 2016 | *The Gothic Horror Music of 'Bloodborne'* — Peter Scaturro, Jim Fowler, Penka Kouneva | Adaptive gothic orchestral scoring *(Note: Hidetaka Miyazaki & FromSoftware have not presented Dark Souls/Sekiro design talks at GDC)* |
| *Shadow of the Colossus* (PS4) | Bluepoint Games | GDC 2019 | *Beyond the Remake of 'Shadow of the Colossus': A Technical Perspective* — Peter Dalton | Modernizing legacy PS2 colossus physics/climbing feel while preserving original timing |
| *Monster Hunter 4 Ultimate* & *World* | Capcom | GDC 2016 & GDC 2018 | *Taking Monster Hunter Worldwide* (Andrew Alfonso, 2016); *'Monster Hunter World' Postmortem: Designing Game Concept Through Developing Prototype* (Yuya Tokuda, Peter Fabiano, 2018) | Ecosystem-driven monster AI, seamless open-zone hunting loop, and global onboarding |
| *Resident Evil 7* / *Village* / *Requiem* | Capcom | GDC 2017, 2021, 2026 | *Reliving the Horror: Taking Resident Evil 7 Forward by Looking Back* (Koshi Nakanishi, Peter Fabiano, 2017); *Resident Evil Village* (Hitoshi Mishima, 2021); *Real-Time Path Tracing in RE ENGINE* (Capcom, 2026) | Horror pacing, camera perspective shifts, and RE Engine path-tracing architecture |
| *God of War* (2018) | Sony Santa Monica | GDC 2019 | *Reinventing God of War* (Cory Barlog); *The Level Design of God of War* (Rob Davis); *Creating a Deeper Emotional Connection: The Cinematography of God of War* (Dori Arazi); *The Indirect Lighting Pipeline of 'God of War'* (Josh Hobson); *The Future of Scene Description on 'God of War'* (Koray Hagen) | One-shot no-cut camera in combat/narrative, metroidvania-adjacent hub level design, and reboot direction |
| *Marvel's Spider-Man* | Insomniac Games | GDC 2019 | *'Marvel's Spider-Man': A Technical Postmortem* (Elan Ruskin); *Concrete Jungle Gym: Building Traversal in 'Marvel's Spider-Man'* (Doug Sheahan); *Marvel's Spider-Man AI Postmortem* (Adam Noonchester); *Conquering the Creative Challenges* (Bryan Intihar) | Pendulum web-swinging traversal physics, urban streaming, traffic/crowd/combat AI |
| *Ratchet & Clank: Rift Apart* | Insomniac Games | GDC 2011 & GDC 2022 | *Creating Satisfying Combat Experiences* (Joel Goodsell, 2011); *Recalibrating Our Limits: Lighting on 'Ratchet and Clank: Rift Apart'* (Anna Roan, Brian Mullen, 2022) | Weapon variety/juiciness design and PS5 lighting workflows |
| *Horizon Zero Dawn* & *Forbidden West* | Guerrilla Games | GDC 2017–2023 | *Building Non-Linear Narratives in HZD* (Leszek Szczepanski, 2017); *Horizon Zero Dawn: A Game Design Postmortem* (Eric Boltjes, 2018); *Beyond 'Killzone': Creating New AI Systems for 'HZD'* (Julian Berteling, 2018); *Architecting Jolt Physics for HFW* (Jorrit Rouwe, 2022); *Creating a Living World in HFW* (Espen Sogn, 2023); *Designing Cauldrons for HFW* (Dennis Micka, 2023) | Machine-component tactical combat AI, Jolt open-world physics, living-world ecosystems, Cauldron level design |
| *Control* & *Alan Wake 2* | Remedy Entertainment | GDC 2019, 2024, 2025 | *Costume In Games* (Heli Salomaa, 2019); *Making Linear Story Playable: The Narrative Design of 'Alan Wake 2'* (Molly Maloney, Simon Wasselin, 2024); *The Player vs Dream Logic: Developing the Mission Structures for 'Alan Wake 2'* (Anne-Marie Grönroos, 2024); *Large Scale GPU-Based Skinning for Vegetation* (Kiyavash Kandar, 2024); *Playtests, Pivots, and Gravity: A 'CONTROL: Resonant' Design Postmortem* (Sergey Mohov, 2025) | Mind Place/Plot Board narrative mechanics, dream-logic level structure, and playtest-driven gravity combat |
| *Journey* & *Abzû* | thatgamecompany / Giant Squid | GDC 2013 & GDC 2017 | *Designing Journey* (Jenova Chen, 2013); *Sand Rendering in Journey* (John Edwards, 2013); *Creating the Art of 'ABZU'* (Matt Nava, 2017) | Wordless anonymous co-op bonding, emotional arc pacing, and stylized underwater/desert worlds |
| *Cyberpunk 2077* | CD Projekt RED | GDC 2021 & GDC 2023 | *Building Night City: The Technology of 'Cyberpunk 2077'* (Charles Tremblay, 2021); *Populating the World With an Acoustic Graph in 'Cyberpunk 2077'* (Marek Bielawski, 2023) | Dense vertical city streaming and automated acoustic geometry graphs |
| *Genshin Impact* | miHoYo / HoYoverse | GDC 2021 | *'Genshin Impact': Crafting an Anime Style Open World* — Haoyu "Hugh" Cai | Elemental reaction combat world-building and cross-platform anime open-world pipeline |

---

### 2C. Game Design Theory, Systems, Economy, UX & Live Ops (GDC Hall of Fame)

| Game / Domain | Studio / Affiliation | Venue & Year | Verified Talk/Paper Title & Speaker(s) | Core Systems / Mechanics Covered |
| :--- | :--- | :--- | :--- | :--- |
| *Magic: The Gathering* / Metagames | Wizards of the Coast / Three Donkeys | GDC 2000 | *Metagames* — Richard Garfield | Defining the outer game around the core rules: deckbuilding, social context, and tournament ecosystems |
| *Magic: The Gathering* | Wizards of the Coast | GDC 2016 | *'Magic: the Gathering': 20 Years, 20 Lessons Learned* — Mark Rosewater | 20 foundational design principles ("Restrictions breed creativity", "Fighting human nature is a losing battle") |
| Machinations / Game Economies | Ludomotion / Amsterdam | GDC Europe 2012 | *Machinations: A New Way to Design Game Mechanics* — Ernest Adams, Joris Dormans | Visual node-and-edge grammars for modeling feedback loops, resource sinks/faucets, and internal economies |
| *Fortnite* / Epic UX | Epic Games | GDC 2016 & GDC UX Summit (2019) | *How We Introduced UX to Epic Games' Production Pipeline* (Celia Hodent, Heather Chandler, 2016); *Developing a UX Mindset on Fortnite* (Celia Hodent) | Cognitive psychology, onboarding usability, player affordances, and friction elimination |
| Live Ops & Microtransaction Economies | Nexon / Microsoft | GDC Vault | *Good Design Makes Happy Customers: A Microtransaction Design Primer*; *Live Game Disasters: How to Prepare for the Worst Before It Happens*; *Beyond Games as a Service with Live Ops* — Crystin Cox | Ethical F2P monetization, virtual economy inflation/crash mitigation, and live-ops crisis playbooks |
| *Team Fortress 2* Economy | Valve | Steam Dev Days *(Companion)* | *(Note: Robin Walker & Valve's TF2/Steam economy talks were primarily delivered at Steam Dev Days rather than GDC Vault)* | Hat/cosmetic drops, crafting sinks, and community-authored workshop economics |
| *Civilization* & Player Psychology | Firaxis Games | GDC Vault | *Classic Game Postmortem: Sid Meier's Civilization* (Sid Meier, Bruce Shelley); *The Psychology of Game Design (Everything You Know Is Wrong)* (Sid Meier); *Interesting Decisions* (Sid Meier) | Risk-reward decision architecture, player ego/perception vs. raw probability |
| *Braid* & Design Truth | Thekla, Inc. | GDC Vault | *Truth in Game Design* (Jonathan Blow); *The Implementation of Rewind in Braid* (Jonathan Blow) | Mechanic-first puzzle discovery and deterministic memory-snapshot time-rewind architecture |
| *Far Cry 2* / *Splinter Cell* | Ubisoft / LucasArts | GDC Vault | *Designing to Promote Intentional Play* — Clint Hocking | Emergent systemic sandboxes, goal formulation, and ludonarrative alignment |
| *Ultima Online* / Virtual Worlds | Origin / Playable Worlds | GDC Vault | *Games are Math: 10 Core Mechanics That Drive Compelling Gameplay*; *Practical Creativity* — Raph Koster | Mathematical pattern-recognition fun theory and systemic MMO economies |
| *MUD* / Player Taxonomy | University of Essex | GDC Vault | *MUD: Messrs Bartle and Trubshaw's Astonishing Contrivance*; *Chaos in Motion* — Richard Bartle | Birth of persistent virtual worlds and Bartle's Achiever/Explorer/Socializer/Killer dynamics |

---

## 3. Open Archive Retrieval Guide

When pulling deep technical details, formulas, frame budgets, printed papers, or original lead-designer postmortems for any indexed talk or franchise above, query these primary open archives in priority order:

### 3A. Graphics, Preprints & Real-Time Rendering Archives (Full Slide Decks & PDFs)
1. **Advances in Real-Time Rendering in Games (SIGGRAPH Course Archive)**
   - **URL:** `https://advances.realtimerendering.com/`
   - **Structure:** Yearly subdirectories (`/s2006/`–`/s2025/`). Direct PDF/PPTX slide decks, shader code, and abstracts for Activision, id Software, Guerrilla, Bungie, Naughty Dog, Rockstar, Sucker Punch, Epic, Crytek, and EA DICE.
   - **Search pattern:** `site:advances.realtimerendering.com "<game or speaker or technique>"`
2. **Ke-Sen Huang's SIGGRAPH Paper Preprint Index**
   - **URL:** `https://kesen.realtimerendering.com`
   - **Contents:** Year-by-year curated index with direct author preprint PDF links across SIGGRAPH, SIGGRAPH Asia, Eurographics, and I3D.
   - **Search pattern:** `site:kesen.realtimerendering.com "<paper title or author>"`
3. **Self Shadow (Stephen Hill's Shading & Rendering Compendium)**
   - **URL:** `https://blog.selfshadow.com/publications/`
   - **Contents:** Full archives for *Physically Based Shading in Theory and Practice* SIGGRAPH courses (Brian Karis UE4 PBR, Activision, Disney, Frostbite, Bungie).
   - **Search pattern:** `site:selfshadow.com "<speaker or paper title>"`
4. **Valve Official Publications**
   - **URL:** `https://www.valvesoftware.com/en/publications`
   - **Contents:** Open PDFs/slides for Source/Source 2, TF2 illustrative shading, SDF textures, VR rendering, *Half-Life: Alyx* locomotion, *Left 4 Dead* AI Director, and Mike Ambinder biofeedback talks.
   - **Search pattern:** `site:valvesoftware.com "<talk title or game>"`
5. **Bungie Developer & Tech Archives**
   - **URL:** `https://www.bungie.net` (historical `publications.bungie.com` mirrors & `advances.realtimerendering.com`).
   - **Search pattern:** `"<Halo or Destiny talk title>" site:bungie.net OR site:realtimerendering.com`
6. **Studio Engineering Blogs & Paper Hubs**
   - **Activision Research:** `https://research.activision.com/` (Drobot, Jimenez, Iwanicki, Tatarchuk PDFs)
   - **Guerrilla Games Tech:** `https://www.guerrilla-games.com/read` (Decima, Nubis, Jolt Physics, Horizon slides)
   - **Naughty Dog News / Tech:** `https://www.naughtydog.com/` (SIGGRAPH 2020 TLOU2 talks)
   - **Remedy Entertainment:** `https://www.remedygames.com/` (GDC talk roundups)
   - **Riot Games Technology Blog:** `https://technology.riotgames.com/` (*VALORANT* 128-tick netcode, *League* infra)

### 3B. Internet Archive (`archive.org`) Full-Text Historical Collections
1. ***Game Developer* Magazine Complete Run (1994–2013 on `archive.org`)**
   - **Search:** `"Game Developer Magazine"` under **Texts** on `https://archive.org/`
   - **Contents:** Full OCR-searchable monthly issues including hundreds of original *"What Went Right / What Went Wrong"* lead-designer Postmortems (*Quake, Half-Life, Unreal Tournament, Halo, Diablo II, Left 4 Dead*, etc.).
2. **CGDC / Vintage GDC Printed Proceedings & Companion CD-ROMs (~1994–2003 on `archive.org`)**
   - **Search:** `"Game Developers Conference proceedings"` or `"Computer Game Developers Conference"` on `https://archive.org/`
   - **Contents:** Full written technical & design papers authored before GDC transitioned primarily to video-only Vault passes.
3. **ACM SIGGRAPH Course Notes & Conference Proceedings Binders/CD-ROMs (1980s–2000s+ on `archive.org`)**
   - **Search:** `"SIGGRAPH course notes"` or `"SIGGRAPH conference proceedings"` on `https://archive.org/`
   - **Contents:** Scanned/OCR course binders, conference proceedings volumes, and companion CD-ROM archives covering foundational rendering, animation, physics, and simulation techniques.

### 3C. GDC Vault, Academic Preprints & Video Mirrors
1. **GDC Vault (Free Tracks & Postmortems)**
   - **URL:** `https://www.gdcvault.com/free`
   - **Contents:** Thousands of free GDC videos & slide PDFs (Classic Postmortems, Indie Summit, Sponsored/Engine tracks, older main-track talks).
   - **Search pattern:** `site:gdcvault.com "<exact talk title>"` or `site:gdcvault.com "<speaker name>" "<game>"`
2. **Official GDC YouTube Channel**
   - **URL:** `https://www.youtube.com/@Gdconf`
   - **Contents:** Full-length recordings of landmark talks (Timothy Ford *Overwatch* Netcode, Jared Cone *Rocket League*, Mark Rosewater *20 Years 20 Lessons*, Jaime Griesemer *Halo*, Junya Motomura *Guilty Gear Xrd*, Hideaki Itsuno *DMC5*, etc.).
   - **Search pattern:** `site:youtube.com "GDC" "<exact talk title>"`
3. **ACM SIGGRAPH & arXiv Preprints**
   - **URLs:** `https://arxiv.org/` & `https://dl.acm.org/`
   - **Contents:** Foundational animation/physics/crowd papers (Holden PFNN, Learned Motion Matching, Macklin XPBD, Reynolds Boids at `red3d.com/cwr/boids/`, Treuille Continuum Crowds).
   - **Search pattern:** `site:arxiv.org "<paper title or author>"`
4. **Speaker Personal Slide & Code Repositories**
   - **Known Author Hubs:** `theorangeduck.com` (Daniel Holden — Motion Matching / PFNN), `mmacklin.com` (Miles Macklin — XPBD), `celiahodent.com` (Celia Hodent — Game UX), `humus.name` (Emil Persson — Avalanche / Clustered Shading), `colinbarrebrisebois.com` (Colin Barré-Brisebois — Frostbite / AMD), `ggpo.net` (Tony Cannon — GGPO).
