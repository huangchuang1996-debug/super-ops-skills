# Prompt Lexicon — Material and Culturally Specific Noun Banks

Detail file for [prompt-lexicon.md](prompt-lexicon.md). Open when dressing a set, choosing material/light phrases, or setting a period or contemporary-Chinese scene.

## Material, light and texture vocabulary

A material word does more work than a style word because it constrains reflectance, roughness, and how light behaves on the surface, and those constraints show up in the output. "Cinematic" comes back as an average; "wet asphalt" comes back with a specific specular response. Material words also smuggle in era, class, weather, and wealth for free: "waxed cotton" says period, outdoor, and money without a single adjective.

| Family | Phrases that survive generation |
|---|---|
| Wet and weather | wet asphalt, rain-slicked cobblestone, standing water on concrete, damp plaster, water-darkened timber, salt-crusted stone, frost on the pane, mud churned to slick |
| Fabric | rough-woven hemp, waxed cotton, coarse linen, raw silk, worn corduroy, felted wool, starched cotton, oiled canvas, threadbare velvet, unbleached muslin |
| Metal | patinated brass, cold-rolled steel, pitted iron, tarnished silver, brushed aluminium, blued gunmetal, hammered copper, galvanised sheet |
| Glass and ceramic | hazed glass, wired safety glass, chipped enamel, crazed glaze, frosted pane, smoked glass, unglazed terracotta |
| Wood, stone, earth | split oak, lacquered rosewood, sun-bleached pine, limewashed brick, rough granite, packed earth, cracked screed |
| Skin and hair | wind-chapped cheeks, oiled hair, sweat-flattened hair, sunburnt forearms, powdered face, stubble catching the sidelight, wet hair stuck to the temple |
| Air and atmosphere | mist between the trunks, smoke hanging at chest height, dust in the light shaft, heat shimmer off the road, steam off the pot, cold breath in the air |

Light itself is a material problem. Name the source and the surface it lands on, never the mood: "a single gas-mantle lamp behind him throws a hard rim on his wet shoulders" beats "moody backlight". Full lighting design lives in [lighting-and-color.md](lighting-and-color.md).

The families above are deliberately generic, which also makes them culturally neutral to a fault. A setting that is specific to a place and a period needs its own nouns; those are in the next section.

## Culturally specific noun banks

### Why a noun and not an adjective

"民国风", "period accurate", "old Shanghai vibe" and "traditional" are labels for a research task, not descriptions. The model cannot resolve them, so it falls back on its default dressing for the location type — which is contemporary — and you get a 1930s costume in a room with a flush ceiling panel and a lever door handle. That is cause 1 of F8 in [failure-modes.md](failure-modes.md).

A culturally specific noun arrives already resolved. 石库门 fixes a stone lintel, a pair of black-lacquered doors, a brass ring, a courtyard and a grey brick, all at once. 阴丹士林蓝布 fixes a dye, a weave, a fade pattern and a social class. 煤油灯 fixes a colour temperature, a fall-off, a flicker and a soot line on the glass. Three named objects lock an era harder than any adjective, and they do it in the *positive* prompt, where naming things is safe — the negative list can only say what is absent, and the category negatives people reach for instead ("no modern objects") are unresolvable, which is F8's third cause.

Two working rules. Lead with a light source: lighting technology dates a frame faster than costume does, and it is the element models most reliably default to the present day. And name the material as well as the object — the same cut in 香云纱 and in 呢子 reads as a southern summer and a northern winter, and as two different kinds of money.

On language: where the tool takes Chinese, send the 中文 term. Where it is English-first, send the English gloss plus one material rather than the transliteration, because "shikumen" alone is not reliably resolved while "stone-gate lane house doorway, black-lacquered timber doors, brass ring knocker" is. Which language a given tool wants is a per-tool decision — see [ai-video-tool-adapters.md](ai-video-tool-adapters.md).

### 民国 / 1930s China, urban

Shanghai-weighted, because the skill's running example and its F8 worked example both live there. Everything below is a thing you can point at.

| Family | 中文 nouns and materials | English gloss for an English-first tool |
|---|---|---|
| 服装 costume | 长衫、马褂、高领贴身旗袍（开衩及膝）、中山装（立领四贴袋）、学生装、对襟短褂、盘扣、绑腿、千层底布鞋、皮鞋、礼帽、瓜皮帽、学生帽、邮差帽、圆框眼镜、铜纽扣、帆布邮包 | ankle-length men's gown; short riding jacket; high-collar close-cut cheongsam slit to the knee; stand-collar four-pocket tunic; frog-button closures; cloth puttees; layered cloth-soled shoes; felt homburg; round wire spectacles; canvas mail satchel |
| 面料 fabric | 阴丹士林蓝布、香云纱、竹布、洋纱、毛哔叽、呢子、粗棉、土布、绸缎 | indanthrene-blue cotton; lacquered gambiered silk gauze, stiff and near-black; wool serge; heavy woollen coating; coarse handloom cotton |
| 建筑 architecture | 石库门、门楣石雕、乌漆大门、铜门环、弄堂、里弄、过街楼、天井、亭子间、老虎窗、骑楼、洋行大楼、青砖、红砖、灰泥墙、板壁、木楼梯、水磨石、马赛克地砖、百叶窗、木格窗、铸铁栏杆、竹脚手架 | stone-gate lane house with a carved lintel and black-lacquered double doors; narrow lane; archway room spanning the lane; courtyard well; dormer window; arcaded shophouse; grey brick; plank partition; terrazzo floor; louvred shutters; bamboo scaffolding |
| 器物 objects | 搪瓷缸、搪瓷面盆、竹壳热水瓶、铜脸盆、藤椅、八仙桌、太师椅、留声机、木壳收音机、拨盘电话、电报纸、钢笔、毛笔、砚台、墨水瓶、火漆、糨糊、邮票、月份牌、铁皮箱、樟木箱、藤箱、算盘、账本、火柴盒、香烟铁盒、铜脚炉 | enamel mug and washbasin; wicker-cased vacuum flask; rattan chair; square hardwood table; wind-up gramophone; wooden-cased valve radio; dial telephone; telegram form; sealing wax; calendar poster; camphor trunk; abacus; paper matchbox; tin cigarette case |
| 光源 light sources | 煤油灯、汽灯、蜡烛、钨丝灯泡（裸露）、绿玻璃罩台灯、珐琅灯罩、煤气路灯、弧光灯、纸灯笼、走马灯、霓虹灯管、手电筒 | kerosene lamp; pressure gas-mantle lamp; bare tungsten filament bulb; green glass desk shade; enamel cone shade; gas streetlamp; paper lantern; neon tube — correct for a 1930s Shanghai street and worth naming, since it reads modern and is not |
| 交通 transport | 黄包车、人力车、独轮车、板车、马车、有轨电车（木质车厢、集电杆）、老式轿车（直立式水箱格栅、辐条轮、踏板、外挂备胎、圆形大灯）、黑色重型自行车（后座货架）、舢板、拖轮、趸船 | rickshaw; handcart; wooden-bodied tram with a trolley pole; pre-war saloon car with an upright radiator grille, spoked wheels, running boards and a spare on the flank; heavy black bicycle with a rear rack; sampan; river tug |
| 街道 street | 弹格路、石板路、无划线路面、手写竖式木招牌、布幌子、手绘广告墙、木电线杆、瓷绝缘子、明线、绿色邮筒、铸铁井盖、晾衣竹竿、摊贩担子、蒸笼、铜壶、报童、墙上标语 | stone sett paving; unmarked roadway; hand-lettered vertical wooden shop signs; cloth banner sign; hand-painted wall advertisement; wooden power poles with ceramic insulators and exposed wiring; green pillar postbox; bamboo laundry poles strung across the lane; shoulder-pole vendor with stacked steamer baskets |

Never, for this era: 荧光灯 / 日光灯管, LED, 冷白光, 模压塑料, 尼龙, 铝合金型材, 印刷或背光招牌, 沥青划线路面, 塑胶鞋底. Two things worth not banning by reflex: 电木（胶木）is period-correct for switches, telephones and radio cases, and so are wristwatches and eyeglasses. Name the instance, not the category — see the F8 entry in [failure-modes.md](failure-modes.md).

### Contemporary Chinese urban

The other half of the same problem: a present-day mainland setting written in generic international nouns comes back looking like a stock photograph of nowhere.

| Setting | 中文 nouns and materials | English gloss for an English-first tool |
|---|---|---|
| 小区 residential compound | 单元楼、板楼、塔楼、防盗门、猫眼、门禁刷卡、楼道声控灯、阳台防盗窗、晾衣杆、空调外机、雨棚、瓷砖外墙、塑钢窗、水泥台阶、快递柜、电动车棚、充电桩、共享单车、道闸、岗亭、减速带、电表箱、燃气表、楼道小广告 | steel security door with a peephole; card-reader gate; sound-activated stairwell light that comes on with a footstep; balcony window cage; drying poles; outdoor AC units stacked on the façade; tiled exterior wall; uPVC windows; parcel locker bank; e-bike charging shelter; barrier gate and guard box; flyers pasted in the stairwell |
| 城中村 urban village | 握手楼、一线天、缠绕的电线束、卫星锅、卷帘门、瓷砖贴面、裸露红砖、自建水泥房、铁艺防盗网、晾衣绳、红色塑料凳、塑料水桶、泡沫箱种菜、手写"房屋出租"招牌、喷漆电话号码、排水明沟、积水、苔藓、小卖部、麻将桌、堆放的电动车 | handshake buildings almost touching, a sliver of sky between them; tangled overhead cable bundles; satellite dishes; roller shutters; self-built concrete blocks in tile and bare red brick; welded window bars; red plastic stools; vegetables grown in polystyrene boxes; hand-written "room to let" board with a phone number sprayed on the wall; open drainage channel |
| 夜市 night market | 折叠桌、红色塑料凳、铁皮推车、改装三轮摊车、遮阳伞、蓝色防水篷布、液化气罐、铁炒锅、炭炉、铁签、铁网烤架、塑料筐、泡沫箱、冰块、一次性塑料袋、LED灯条、白炽灯泡串、应急灯、泡沫板手写价目牌、红色横幅、收款二维码立牌、油烟、蒸汽、地面油渍 | folding tables and red plastic stools; converted three-wheeler food carts; blue tarpaulin awning; LPG cylinder; carbon-steel wok on a roaring burner; charcoal grill and metal skewers; polystyrene coolers; LED strip lighting and strung bare bulbs; hand-written price board on foam sheet; QR payment stand on every table; oil haze and steam over a wet greasy floor |
| 地铁 metro | 闸机、安检机、屏蔽门、不锈钢扶手、吊环拉手、塑料座椅、线路图贴纸、LED报站屏、站台黄色警戒线、导盲砖、瓷砖墙面、铝扣板天花、灯箱广告、自动扶梯、防滑地砖 | ticket gates and a bag scanner; platform screen doors; stainless grab rails and hanging loop straps; moulded plastic bench seats; route-map decal; scrolling LED station display; yellow platform edge line; tactile paving; tiled walls under an aluminium slat ceiling; backlit ad boxes |
| 便利店 convenience store | 玻璃自动门、促销海报、立式冷藏柜、关东煮锅、蒸包柜、咖啡机、微波炉、钢制货架、电子价签、促销吊旗、收银台、扫码枪、收款二维码、塑料袋卷、小票打印机、LED平板灯、白色亚光地砖 | automatic glass door plastered with promo posters; upright glass-door chillers; oden pot and steamer cabinet on the counter; steel shelving with electronic shelf labels; hanging promo flags; scanner and receipt printer; flat LED ceiling panels throwing an even cool light onto matte white floor tile |

Use three or four of these per prompt, not fifteen. The token-economy rules in [prompt-lexicon.md](prompt-lexicon.md) still apply, and a noun bank is a place to choose from, not a list to paste.
