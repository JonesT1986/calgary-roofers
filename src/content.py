"""Page content for calgary-roofers.com.

Voice: the site is a referral service. It passes requests to an independent
local roofer. Do not write 'our crews', 'licensed and insured' or review
claims here until a roofer is attached and has confirmed them.

Each service: slug, name (menu label), keyword (exact phrase used in title,
H1 and first sentence), lead, sections, asks (what a roofer will ask the
homeowner), faqs, related (slugs).
"""

HAIL_FACTS = [
    ("$3.25B", "insured losses from the August 5, 2024 Calgary hailstorm"),
    ("130,000+", "insurance claims from that one storm"),
    ("60,000", "homes affected in the Calgary area, roughly"),
]
HAIL_SOURCE = "Figures from the Insurance Bureau of Canada and CatIQ, reported February 2025."

SERVICES = [
{
 "slug": "roof-replacement", "name": "Roof replacement", "keyword": "Roof replacement in Calgary",
 "meta": "Roof replacement in Calgary: when a roof is due, what the job includes, how long it takes and how to compare quotes from local roofers.",
 "lead": "Roof replacement in Calgary usually means a full tear-off and new asphalt shingles, done in one to three days once the crew starts. Tell us about your roof and we pass your request to an independent local roofer for a free quote.",
 "sections": [
  ("When a Calgary roof is due", """<ul>
<li><b>Age.</b> Asphalt shingles that have been through 15 to 25 Calgary winters and hail seasons are near the end.</li>
<li><b>Hail history.</b> Hits spread across several slopes usually mean replacement, not repair.</li>
<li><b>Curling, cracking or bald shingles.</b> Granules in the eavestroughs are the early sign.</li>
<li><b>Repeated leaks</b> in more than one place.</li>
<li><b>Soft spots</b> in the roof deck when walked on.</li>
</ul>"""),
  ("What a full replacement includes", """<ul>
<li>Tear-off and disposal of the old roofing</li>
<li>Inspection and repair of the roof deck</li>
<li>Ice and water membrane at eaves and valleys</li>
<li>Underlayment, drip edge and new flashing</li>
<li>Shingles, ridge caps and vents</li>
<li>Clean-up, including a magnet sweep for nails</li>
</ul>
<p>A quote that names each of these lets you compare roofers line by line. The cheapest quote is often the one that leaves a few out.</p>"""),
  ("Choosing shingles for Calgary", """<p>Calgary sits in Hail Alley, so shingle choice matters more here than in most of Canada. Standard architectural shingles cost the least. Class 4 impact-resistant shingles cost more and stand up to hail better. Some insurers now offer lower deductibles or better roof coverage for hail-resistant materials, so ask your broker before you choose.</p>"""),
 ],
 "asks": ["How old is the roof, and is it the original?", "Asphalt, cedar, metal or something else?", "One layer of shingles or two?", "Is this an insurance claim?", "Bungalow, two-storey or walkout?"],
 "faqs": [
  ("How long does a roof replacement take?", "Most Calgary houses take one to three days once work starts. Size, pitch and weather decide which end of that range you land on."),
  ("What does a new roof cost in Calgary?", "It depends on size, pitch, layers and material. See the <a href=\"/pricing/\">pricing page</a> for what drives the number."),
  ("Can a roof be replaced in winter?", "Sometimes. Shingles need warmth to seal, so many roofers schedule full replacements for milder stretches and handle urgent repairs year-round."),
  ("Do I need a permit?", "Rules differ between the City of Calgary and the surrounding counties. Your roofer should confirm before work starts."),
 ],
 "related": ["hail-storm-damage", "roof-inspection", "metal-roofing"],
},
{
 "slug": "roof-repair", "name": "Roof repair", "keyword": "Roof repair in Calgary",
 "meta": "Roof repair in Calgary for leaks, missing shingles, flashing and vents. Where leaks start, what a repair involves and when repair stops making sense.",
 "lead": "Roof repair in Calgary most often means fixing a leak at flashing, a vent or a valley, or replacing shingles lifted by wind. Describe the problem and we pass it to an independent local roofer.",
 "sections": [
  ("Common repairs", """<ul>
<li><b>Flashing</b> around chimneys, walls and skylights</li>
<li><b>Vent pipe boots</b> that have cracked with age and sun</li>
<li><b>Valleys</b>, where two slopes meet and water concentrates</li>
<li><b>Missing or lifted shingles</b> after a chinook or a summer storm</li>
<li><b>Nail pops</b> that lift the shingle above them</li>
<li><b>Ice dam damage</b> at the eaves</li>
</ul>"""),
  ("Why the stain is rarely under the hole", """<p>Water runs along the underside of the roof deck or down a rafter before it drips. The mark on your ceiling can be a metre or more from where the water got in. Finding the real source takes a look in the attic as well as on the roof.</p>"""),
  ("Leak or attic frost?", """<p>In a Calgary cold snap, warm moist air from the house can freeze on the underside of the roof. When a chinook arrives, it melts at once and drips through the ceiling. It looks like a roof leak, but the fix is air sealing and ventilation. A proper inspection tells you which problem you have.</p>"""),
  ("When repair stops making sense", """<p>If the roof is old and leaking in several places, repair money is better put toward a <a href="/services/roof-replacement/">replacement</a>.</p>"""),
 ],
 "asks": ["Is water coming in right now?", "Where is the stain, and how long has it been there?", "Does it leak in rain, during a thaw, or both?", "How old is the roof?", "Any recent wind or hail?"],
 "faqs": [
  ("It only leaks in heavy rain. Is that a problem?", "Yes. Each leak wets the deck and insulation, which leads to rot and mould over time."),
  ("Is a roof leak covered by insurance?", "Sudden damage from wind or hail often is. Leaks from age and wear usually are not. Your broker can tell you what your policy covers."),
  ("The leak is active now. What should I do?", "Contain the water and see the <a href=\"/services/emergency-roofing/\">emergency roofing</a> page for the first steps."),
 ],
 "related": ["emergency-roofing", "roof-inspection", "roof-replacement"],
},
{
 "slug": "hail-storm-damage", "name": "Hail and storm damage", "keyword": "Hail damage roof repair in Calgary",
 "meta": "Hail damage roof repair in Calgary. Signs of hail damage, what an inspection covers, how insurance claims work and how repair or replacement is decided.",
 "lead": "Hail damage roof repair in Calgary starts with an inspection, because most hail damage cannot be seen from the ground. Tell us when the storm hit and we pass your request to an independent local roofer.",
 "hail_block": True,
 "sections": [
  ("Why Calgary gets hit", """<p>Calgary sits in Hail Alley, the corridor that runs from High River north through central Alberta. Alberta has had at least one major hailstorm every year for the past two decades.</p>
<ul>
<li><b>August 5, 2024.</b> Hail as large as hen eggs hit northern Calgary. The damage swath was more than 120 km long.</li>
<li><b>July 13, 2025.</b> A smaller storm caused close to $92 million in insured damage.</li>
<li><b>June 13, 2020.</b> Northeast Calgary took about $1.2 billion in insured damage.</li>
</ul>"""),
  ("Signs you can check from the ground", """<ul>
<li>Shingle granules collecting in eavestroughs and at downspouts</li>
<li>Dents in eavestroughs, downspouts, vents and air conditioner fins</li>
<li>Cracked or chipped siding on one side of the house</li>
<li>Torn window screens</li>
<li>Neighbours getting new roofs</li>
</ul>
<p>Stay off the roof. Damaged shingles are slippery and a proper inspection is done with fall protection.</p>"""),
  ("Repair or replace?", """<p>A newer roof with damage on one slope can often be repaired. Hits across several slopes, or shingles too old to match, usually mean replacement. On an insurance claim, the adjuster's scope decides what is covered. A roofer's own inspection gives you something to compare it against.</p>"""),
  ("Insurance on a hail claim", """<ul>
<li>Photograph everything before clean-up.</li>
<li>Temporary repairs to stop water are fine. Keep the receipts.</li>
<li>Older roofs are sometimes paid at depreciated value, not full replacement cost. Check your policy.</li>
<li>Be careful with door-knockers after a storm. Check that a roofer is local and insured.</li>
</ul>"""),
 ],
 "asks": ["What date was the storm?", "Which part of the city are you in?", "Have you opened an insurance claim?", "How old is the roof?", "Is there damage to siding, eavestroughs or windows too?"],
 "faqs": [
  ("The storm was a while ago. Is it too late to claim?", "Policies set their own deadlines. Ask your broker, and get an inspection so you know whether there is anything to claim."),
  ("My roof isn't leaking. Should I still get it checked?", "Yes, if you were in the path of the storm. Hail knocks off the granules that protect the shingle, and leaks often show up much later."),
  ("Are impact-resistant shingles worth it in Calgary?", "They cost more and resist hail better. Some insurers offer lower deductibles or better roof coverage for them, so ask your broker."),
 ],
 "related": ["roof-inspection", "roof-replacement", "siding"],
},
{
 "slug": "metal-roofing", "name": "Metal roofing", "keyword": "Metal roofing in Calgary",
 "meta": "Metal roofing in Calgary: how it handles hail, snow and chinooks, what it costs compared with asphalt, and what to ask an installer.",
 "lead": "Metal roofing in Calgary costs more up front than asphalt and lasts far longer, which is why more owners look at it after a hail claim. Tell us about the house and we pass your request to an independent local installer.",
 "sections": [
  ("Metal against Calgary weather", """<ul>
<li><b>Hail.</b> Steel resists punctures well. Large hail can still leave cosmetic dents, and some policies treat cosmetic damage differently, so check yours.</li>
<li><b>Snow.</b> Metal sheds snow quickly. Snow guards matter over doors and walkways.</li>
<li><b>Chinooks.</b> Fast temperature swings make metal expand and contract, so fastening and trim details matter.</li>
<li><b>Wildfire.</b> Metal carries a Class A fire rating, the highest.</li>
</ul>"""),
  ("Types", """<ul>
<li><b>Standing seam.</b> Hidden fasteners, clean lines, the premium choice.</li>
<li><b>Metal shingles and shakes.</b> Look like slate or cedar with the durability of steel.</li>
<li><b>Exposed fastener panels.</b> Lowest cost, common on shops and acreages.</li>
</ul>"""),
  ("Is it worth it?", """<p>The case for metal is lifespan. If you plan to stay in the home for decades, one metal roof can outlast two or three asphalt roofs. If you may sell in a few years, asphalt is usually the better value.</p>"""),
 ],
 "asks": ["House, garage, shop or cabin?", "What is on the roof now?", "What look do you want: standing seam or a shingle style?", "How long do you plan to stay in the home?", "Any steep or complex sections?"],
 "faqs": [
  ("Is a metal roof noisy in rain or hail?", "Over a solid deck with underlayment and attic insulation, it is not much louder than asphalt."),
  ("Can metal go over existing shingles?", "Sometimes, depending on the product and the condition of the deck. A full tear-off shows what is underneath."),
  ("Will hail dent it?", "Large hail can. Heavier-gauge steel and textured finishes hide it better. Ask how your insurer treats cosmetic damage."),
 ],
 "related": ["roof-replacement", "hail-storm-damage", "flat-roofing"],
},
{
 "slug": "emergency-roofing", "name": "Emergency roof repair", "keyword": "Emergency roof repair in Calgary", "urgent": True,
 "title": "Emergency Roof Repair in Calgary | Leaks & Storm Damage",
 "meta": "Emergency roof repair in Calgary. What to do in the first hour of a leak or storm damage, what a temporary repair covers and how insurance treats it.",
 "lead": "Emergency roof repair in Calgary is about stopping the water first and fixing the roof properly after. Here is what to do right now, and how to get your request to a local roofer.",
 "sections": [
  ("Is it an emergency?", """<ul>
<li>Water is dripping or running into the house</li>
<li>Shingles are gone and you can see bare wood</li>
<li>A tree or large branch is on the roof</li>
<li>A ceiling is sagging or bulging</li>
<li>More weather is coming and the roof is already open</li>
</ul>"""),
  ("What to do in the first hour", """<ol>
<li><b>Stay off the roof.</b></li>
<li><b>Catch the water.</b> Buckets under drips, valuables moved out of the way.</li>
<li><b>Keep clear of a bulging ceiling.</b> It is holding water and can come down. Move people and pets out of the room.</li>
<li><b>Mind the electricity.</b> If water is near a fixture or outlet, switch off that breaker.</li>
<li><b>Take photos</b> inside and out before cleaning up.</li>
<li><b>Call</b>, or send your request with "urgent" in the details.</li>
</ol>"""),
  ("What a temporary repair covers", """<ul>
<li>A tarp fastened over the damaged area, or a patch</li>
<li>Sealing around a failed vent, flashing or skylight</li>
<li>Removing loose material that could blow off</li>
<li>Ask for photos and a short written note for your insurer</li>
</ul>"""),
  ("Emergency leaks on a flat roof", """<p>On a flat roof the wet spot on the ceiling is often not below the hole, because water travels along the deck first. Tell the roofer where the drains are and whether water is standing on the roof, and do not shovel or chip ice off the membrane. More on <a href="/services/flat-roof-leak-repair/">flat roof leak repair in Calgary</a>.</p>"""),
  ("What it costs", """<p>Price depends on the hour, the size of the opening, the height, and whether the crew is tarping or repairing. Ask for the call-out charge and what it includes before anyone comes out. See the <a href="/pricing/">Calgary pricing guide</a>.</p>"""),
  ("Insurance", """<p>You do not need to wait for an adjuster before stopping a leak. Reasonable temporary repairs are expected and the cost can be part of your claim. Keep the receipt.</p>"""),
 ],
 "asks": ["Is water coming in right now?", "What caused it: wind, hail, a tree, ice?", "How large is the damaged area?", "Is anyone's safety at risk?", "Can you send photos?"],
 "faqs": [
  ("Is a leaking roof an emergency?", "Treat it as one if water is running, near electrical fixtures, or making a ceiling sag. A slow drip you can contain can usually wait for a normal repair visit."),
  ("How fast can someone come?", "It depends on the roofer and how widespread the storm was. After a major hailstorm, every roofer in the city is busy, so send your request early."),
  ("Should I tarp it myself?", "No. Wet and damaged roofs are a serious fall hazard. Contain the water inside and leave the roof to a crew with fall protection."),
  ("How long does a tarp last?", "It is a short-term fix meant to cover days or weeks until the permanent repair."),
 ],
 "related": ["roof-repair", "hail-storm-damage", "roof-inspection"],
},
{
 "slug": "roof-inspection", "name": "Roof inspection", "keyword": "Roof inspection in Calgary",
 "meta": "Roof inspection in Calgary before buying, selling or filing a claim. What gets checked, what you receive and when an inspection is worth it.",
 "lead": "A roof inspection in Calgary tells you how much life the roof has left and whether hail or wind has damaged it. Tell us why you need one and we pass your request to an independent local roofer.",
 "sections": [
  ("When to get one", """<ul>
<li>After any hailstorm in your part of the city</li>
<li>Before buying or selling a home</li>
<li>Before filing an insurance claim</li>
<li>When the roof passes 15 years</li>
<li>When you see a stain, granules in the troughs or lifted shingles</li>
</ul>"""),
  ("What gets checked", """<ul>
<li>Shingles on every slope, for hail hits, cracks and wear</li>
<li>Flashing at chimneys, walls, skylights and valleys</li>
<li>Vents and pipe boots</li>
<li>Eavestroughs, soffit and fascia</li>
<li>The attic, for moisture, frost and ventilation</li>
</ul>"""),
  ("What you should receive", """<p>Photos of what was found, a plain written summary, and an estimate of remaining life. For a claim, ask for close-ups and a count of hail hits per slope, which is how adjusters commonly measure damage.</p>"""),
 ],
 "asks": ["Is this for a purchase, a sale, a claim or peace of mind?", "How old is the roof?", "Any known leaks?", "Was the home in the path of a recent hailstorm?"],
 "faqs": [
  ("Is the inspection free?", "Many roofers inspect at no charge when you are getting a repair or replacement quote. A written report for a home sale may carry a fee. Ask when you book."),
  ("Can I just look from the ground?", "You can spot dents and granules from the ground, but most hail damage is only visible up close."),
  ("How often should a roof be inspected?", "After any significant hail or wind event, and every couple of years once the roof is past the halfway point of its life."),
 ],
 "related": ["hail-storm-damage", "roof-repair", "roof-replacement"],
},
{
 "slug": "siding", "name": "Siding", "keyword": "Siding repair and replacement in Calgary",
 "meta": "Siding repair and replacement in Calgary after hail or wear. Vinyl, fibre cement and metal compared, and how siding is handled on an insurance claim.",
 "lead": "Siding repair and replacement in Calgary is most often needed after hail, which cracks vinyl on the side of the house that faced the storm. Tell us what was damaged and we pass your request to an independent local contractor.",
 "sections": [
  ("Hail and siding", """<p>Wind-driven hail hits walls as well as roofs, and the August 2024 Calgary storm was exactly that kind. Vinyl cracks and holes. Older aluminum dents. If your roof was hit, check the walls that faced the storm.</p>"""),
  ("Materials", """<ul>
<li><b>Vinyl.</b> Lowest cost and the most common. Brittle in cold and vulnerable to hail.</li>
<li><b>Fibre cement.</b> Tougher against hail and fire. Heavier and costs more to install.</li>
<li><b>Steel.</b> Durable and low maintenance. Can dent in large hail.</li>
<li><b>Engineered wood.</b> A wood look with better impact resistance than vinyl.</li>
</ul>"""),
  ("Repair or full replacement?", """<p>A few cracked panels can be swapped if a matching colour and profile is still made. On older homes it often is not, which is why insurers sometimes replace a whole wall or elevation.</p>"""),
 ],
 "asks": ["Which sides of the house are damaged?", "Vinyl, aluminum, fibre cement or something else?", "How old is the siding?", "Is this part of an insurance claim?", "Is the roof damaged too?"],
 "faqs": [
  ("Can you match my existing siding?", "Sometimes. Colours fade and product lines get discontinued, so an exact match is not always possible."),
  ("Is hail damage to siding covered?", "It usually is on a standard home policy. Your policy and deductible decide the details."),
  ("Should siding and roof be done together?", "If both were damaged in the same storm, one contractor handling both keeps the claim and the scheduling simpler."),
 ],
 "related": ["hail-storm-damage", "eavestroughs-soffit-fascia", "roof-replacement"],
},
{
 "slug": "eavestroughs-soffit-fascia", "title": "Eavestrough, Soffit & Fascia Repair in Calgary", "name": "Eavestroughs, soffit and fascia", "keyword": "Eavestrough, soffit and fascia repair in Calgary",
 "meta": "Eavestrough, soffit and fascia repair in Calgary. What each part does, signs of trouble, hail damage and why they are often replaced with the roof.",
 "lead": "Eavestrough, soffit and fascia repair in Calgary often comes up with a roof job, because hail dents the troughs and a new roof is the easy time to fix what sits under its edge. Tell us what you are seeing and we pass your request to an independent local contractor.",
 "sections": [
  ("What each part does", """<ul>
<li><b>Eavestroughs</b> carry water off the roof and away from the foundation.</li>
<li><b>Fascia</b> is the board the troughs hang from. It seals the roof edge.</li>
<li><b>Soffit</b> is the underside of the overhang. Its vents let the attic breathe.</li>
</ul>"""),
  ("Signs of trouble", """<ul>
<li>Water spilling over the edge in rain</li>
<li>Troughs pulling away from the house</li>
<li>Dents from hail</li>
<li>Peeling paint or rot on the fascia</li>
<li>Ice building up at the eaves in winter</li>
<li>Stains on the soffit</li>
</ul>"""),
  ("Why it matters in Calgary", """<p>Freeze and thaw cycles are hard on troughs. Meltwater from a chinook refreezes overnight, and ice adds weight that pulls hangers loose. Blocked soffit vents trap moist air in the attic, which is behind many of the frost problems people mistake for roof leaks.</p>"""),
 ],
 "asks": ["Is water overflowing, or is it visible damage?", "How many storeys?", "Were they dented by hail?", "Are you also planning roof work?"],
 "faqs": [
  ("Should eavestroughs be replaced with the roof?", "If they are dented, leaking or old, yes. The roofer is already working at the edge, and new drip edge and troughs can be fitted together."),
  ("What size do I need?", "Five-inch troughs are standard on houses. Large or steep roofs sometimes need six-inch to handle the flow."),
  ("Do gutter guards work?", "They cut down on cleaning. They still need checking, especially under trees."),
 ],
 "related": ["roof-replacement", "siding", "hail-storm-damage"],
},
{
 "slug": "skylights", "name": "Skylights", "keyword": "Skylight repair and replacement in Calgary",
 "meta": "Skylight repair and replacement in Calgary. Why skylights leak, when to replace instead of repair, and why it is best done with a new roof.",
 "lead": "Skylight repair and replacement in Calgary usually comes down to the flashing around the skylight, not the glass. Tell us what you are seeing and we pass your request to an independent local roofer.",
 "sections": [
  ("Why skylights leak", """<ul>
<li><b>Flashing failure.</b> The most common cause. The metal around the frame lifts or the sealant fails.</li>
<li><b>Failed seal in the glass.</b> Fogging between the panes.</li>
<li><b>Condensation.</b> Warm indoor air meeting cold glass. It looks like a leak and is not.</li>
<li><b>Cracked dome or glass</b> from hail.</li>
</ul>"""),
  ("Repair or replace?", """<p>Flashing can be redone around a sound skylight. A fogged or cracked unit, or one older than the roof around it, is usually replaced. Modern units come with their own flashing kits and seal better.</p>"""),
  ("Do it with the roof", """<p>If the roof is being replaced, replace old skylights at the same time. Putting a 20-year-old skylight back into a new roof is the most common way a new roof ends up leaking.</p>"""),
 ],
 "asks": ["Is it dripping, fogged or cracked?", "How old is the skylight?", "Does it leak in rain or only in cold weather?", "Flat or sloped roof?"],
 "faqs": [
  ("Is the drip a leak or condensation?", "If it happens in cold weather with no rain, it is likely condensation. A leak follows rain or melting snow."),
  ("Can hail break a skylight?", "Large hail can crack acrylic domes and, less often, glass. Check them after a storm."),
  ("Can a skylight be removed?", "Yes. The opening is framed in and roofed over, and the ceiling is patched inside."),
 ],
 "related": ["roof-repair", "roof-replacement", "roof-inspection"],
},
{
 "slug": "flat-roofing", "name": "Flat roofing", "keyword": "Flat roof repair and replacement in Calgary",
 "meta": "Flat roof repair and replacement in Calgary for homes, garages and small commercial buildings. Membrane types, ponding water and common problems.",
 "lead": "Flat roof repair and replacement in Calgary covers garages, additions, infills and small commercial buildings, where the roof is a membrane instead of shingles. Tell us about the building and we pass your request to an independent local roofer.",
 "sections": [
  ("Membrane types", """<ul>
<li><b>Modified bitumen (torch-on or self-adhered).</b> Common on Calgary houses and garages.</li>
<li><b>EPDM.</b> A rubber sheet, good on simple roofs.</li>
<li><b>TPO.</b> A white heat-welded sheet, common on commercial roofs.</li>
</ul>"""),
  ("Common problems", """<ul>
<li><b>Ponding.</b> Water that sits more than a day or two after rain.</li>
<li><b>Blisters and splits</b> in the membrane.</li>
<li><b>Open seams.</b></li>
<li><b>Failed flashing</b> at walls, parapets and drains.</li>
<li><b>Blocked drains and scuppers.</b></li>
</ul>"""),
  ("Snow and thaw", """<p>Flat roofs hold snow. When a chinook melts it quickly, the water has to reach a drain, and any low spot or blocked scupper shows up as a leak. Clearing drains before winter prevents many calls.</p>"""),
 ],
 "asks": ["House, garage or commercial building?", "Roughly how large is the roof?", "Does water sit on it after rain?", "What is the current membrane, if you know?", "Where does the leak show inside?"],
 "faqs": [
  ("How long does a flat roof last?", "It depends on the membrane, the installation and drainage. Good drainage adds years to any flat roof."),
  ("Can a flat roof be repaired instead of replaced?", "Isolated splits, seams and flashing can be repaired. Widespread blistering or wet insulation usually means replacement."),
  ("Do you cover commercial buildings?", "Requests for small commercial flat roofs are passed to roofers who do that work."),
 ],
 "related": ["roof-repair", "roof-inspection", "metal-roofing"],
},
]

# Towns without a researched data block yet. Facts kept to what is safe to state.
# The three researched towns (Langdon, High River, Bragg Creek) load from towns.json.
OTHER_TOWNS = {
 "airdrie": {
  "name": "Airdrie", "where": "north of Calgary on the QEII",
  "intro": "Airdrie is north of Calgary on the QEII, in the same part of Hail Alley that took the worst of the 2024 storm. Calgary Roofers connects Airdrie homeowners with independent local roofers.",
  "local": [
   "Airdrie has grown fast, and much of it was built in the last 25 years. Roofs from the early 2000s in the older subdivisions are now at the age where asphalt shingles need replacing.",
   "Hail is a regular visitor. A 2012 storm across Calgary and Airdrie caused $562 million in insured damage, and Airdrie was hit hard again two years later. The August 2024 storm struck northern Calgary, just down the highway.",
   "Open prairie on three sides means wind. Lifted and missing shingles after a storm are a common repair here.",
  ],
  "areas_line": "We take quote requests from all of Airdrie, including Bayside, Kings Heights, Coopers Crossing, Windsong, Sagewood and Reunion.",
  "faqs": [
   ("My Airdrie home was built in the early 2000s. Is the roof due?", "It may be. Shingles from that period are around 20 years old and have seen several hail seasons. An inspection will tell you how much life is left."),
   ("Do Calgary roofers work in Airdrie?", "Yes. Airdrie is a short drive up the QEII and has its own local roofers as well."),
   ("Do I need a permit to re-roof in Airdrie?", "Check with the City of Airdrie. Your roofer should confirm before work starts."),
  ],
 },
 "cochrane": {
  "name": "Cochrane", "where": "northwest of Calgary on Highway 1A",
  "intro": "Cochrane sits in the Bow Valley northwest of Calgary on Highway 1A, where the wind is part of daily life. Calgary Roofers connects Cochrane homeowners with independent local roofers.",
  "local": [
   "Cochrane is one of the windiest spots in the region. Chinook winds funnel down the Bow Valley and work on shingle seals year after year, which is why blown-off tabs are the classic Cochrane repair.",
   "Hillside neighbourhoods get it worst. Homes on the ridges catch wind that the valley floor does not.",
   "Hail reaches Cochrane too. It sits inside the area covered by Alberta's hail suppression flights, which run from south of High River up to central Alberta.",
  ],
  "areas_line": "We take quote requests from all of Cochrane, including Sunset Ridge, Fireside, Heartland, Riversong and GlenEagles.",
  "faqs": [
   ("Why do shingles keep blowing off my Cochrane roof?", "Strong, repeated wind breaks the adhesive seal between shingles. Once a tab lifts, the next gust takes it. Ask about high-wind nailing patterns and shingles rated for wind when you replace."),
   ("Is metal a good choice in Cochrane?", "It handles wind well when fastened properly, and it sheds snow. It costs more up front than asphalt."),
   ("Do I need a permit to re-roof in Cochrane?", "Check with the Town of Cochrane. Your roofer should confirm before work starts."),
  ],
 },
 "chestermere": {
  "name": "Chestermere", "where": "east of Calgary on Highway 1",
  "intro": "Chestermere is just east of Calgary on Highway 1, built around the lake. Calgary Roofers connects Chestermere homeowners with independent local roofers who work the east side.",
  "local": [
   "Storms that cross Calgary often keep going east. In summer 2022 a severe storm tracked between Langdon and Chestermere with hail the size of large ping-pong balls. It tore the roof off a building and damaged siding nearby.",
   "Open prairie and the lake give wind a clear run at the houses on the east and south shores.",
   "Most of Chestermere was built from the late 1990s on, so the earliest roofs are now reaching replacement age.",
  ],
  "areas_line": "We take quote requests from all of Chestermere, including Kinniburgh, Rainbow Falls, Westmere and Dawson's Landing.",
  "faqs": [
   ("Was Chestermere hit in the 2022 storm?", "The storm tracked between Langdon and Chestermere. If your roof has not been inspected since, it is worth a look."),
   ("Do Calgary roofers work in Chestermere?", "Yes. Chestermere borders the city's east edge."),
   ("Do I need a permit to re-roof in Chestermere?", "Check with the City of Chestermere. Your roofer should confirm before work starts."),
  ],
 },
 "okotoks": {
  "name": "Okotoks", "where": "south of Calgary on Highway 2A",
  "intro": "Okotoks is south of Calgary in the Foothills, close to where Hail Alley begins. Calgary Roofers connects Okotoks homeowners with independent roofers who work south of the city.",
  "local": [
   "Hail Alley is usually described as starting at High River, a short drive south, and running north through Calgary. Okotoks sits right in it.",
   "The town is open to the west, so chinook winds reach it at full strength. Wind lifts shingle tabs and breaks their seals, and that is often where a later leak begins.",
   "Okotoks has a mix of ages, from older streets near the river to newer subdivisions on the edges. The older roofs are now being replaced for the first or second time.",
  ],
  "areas_line": "We take quote requests from all of Okotoks, including Cimarron, Drake Landing, Crystal Shores, D'Arcy and Westmount.",
  "faqs": [
   ("Are impact-resistant shingles worth it in Okotoks?", "Okotoks is in Hail Alley, so they are worth pricing. Ask your broker whether your insurer offers a lower deductible or better roof coverage for them."),
   ("Do Calgary roofers work in Okotoks?", "Yes, and Okotoks has its own Foothills roofers as well."),
   ("Do I need a permit to re-roof in Okotoks?", "Check with the Town of Okotoks. Your roofer should confirm before work starts."),
  ],
 },
 "strathmore": {
  "name": "Strathmore", "where": "east of Calgary on Highway 1",
  "intro": "Strathmore is east of Calgary on Highway 1, out on the open prairie. Calgary Roofers connects Strathmore homeowners with independent roofers who work east of the city.",
  "local": [
   "There is nothing between Strathmore and the weather. Summer storms that form over the foothills cross Calgary and keep moving east, often arriving with hail and strong wind.",
   "Wind damage is the everyday repair: lifted shingles, missing ridge caps and loosened flashing.",
   "Strathmore has older homes near the centre and newer subdivisions on the edges, so roofs range from brand new to due.",
  ],
  "areas_line": "We take quote requests from all of Strathmore, including Hillview, Strathmore Lakes, Wildflower and Edgefield, plus acreages nearby.",
  "faqs": [
   ("Will a roofer travel to Strathmore?", "Yes. It is a straight run east on Highway 1. Small repairs are often booked alongside other east-side work."),
   ("How do I know if hail damaged my roof?", "Look for granules in the eavestroughs and dents in vents and troughs. See the <a href=\"/services/hail-storm-damage/\">hail damage</a> page for the full list."),
   ("Do I need a permit to re-roof in Strathmore?", "Check with the Town of Strathmore. Your roofer should confirm before work starts."),
  ],
 },
}

# Wording fixes applied to towns.json copy: no roofer network exists yet.
TOWN_REWORDS = [
 ("Roofers in our network cover", "We take quote requests from"),
 ("Yes. Langdon is about 12 km from Calgary's east edge, and roofers in our network work the east side regularly, including Chestermere and Strathmore.",
  "Yes. Langdon is about 12 km from Calgary's east edge, well within range for Calgary-area roofers. Small repairs are often booked alongside other east-side work."),
 ("Roofers in our network work the Highway 2 corridor south of Calgary, including Okotoks and High River.",
  "High River is about 55 km south of Calgary on Highway 2. Foothills roofers cover it routinely, and Calgary roofers travel for larger jobs."),
 ("and some insurers are cautious about them.", "and wood roofs are getting harder to insure in wildfire areas."),
]

TOWN_ORDER = ["airdrie", "cochrane", "chestermere", "okotoks", "strathmore", "high-river", "langdon", "bragg-creek"]

SITE_FAQS = [
 ("Is Calgary Roofers a roofing company?", "No. Calgary Roofers is a referral service. We pass your request to an independent local roofing contractor, who gives you the quote and does the work."),
 ("Does it cost anything to request a quote?", "No. Sending a request is free and you are under no obligation."),
 ("Who is responsible for the work?", "The contractor who does it. They are responsible for their own licensing, insurance, pricing and warranty. Ask to see proof of insurance and WCB coverage before work starts."),
 ("How do I know if hail damaged my roof?", "Granules in the eavestroughs, dents in vents and troughs, and neighbours getting new roofs are the common signs. Most damage is only visible up close, so an inspection is the reliable way to know."),
 ("Should I repair or replace?", "A newer roof with damage in one area can usually be repaired. An older roof with damage across several slopes is usually replaced."),
 ("How long does a roof last in Calgary?", "It varies with the shingle, the installation and how many hailstorms it has been through. Hail, wind and chinook temperature swings all shorten roof life here."),
 ("Are impact-resistant shingles worth it?", "In Hail Alley they are worth pricing. Some insurers offer lower deductibles or better roof coverage for hail-resistant materials. Ask your broker."),
 ("Will insurance cover my roof?", "Hail and wind are covered on most home policies, but older roofs are sometimes paid at depreciated value. Your policy sets the details."),
 ("Can roofing be done in winter?", "Urgent repairs happen year-round. Full replacements are weather-dependent because shingles need warmth to seal."),
 ("Which areas do you cover?", "Calgary and the surrounding communities: Airdrie, Cochrane, Chestermere, Okotoks, Strathmore, High River, Langdon and Bragg Creek."),
]

PRICING_SECTIONS = [
 ("The short answer", """<p>Most asphalt shingle roof replacements on a detached Calgary home fall somewhere between about $9,000 and $22,000. That is a rough guide, not a quote. Size, pitch and what is found under the old shingles decide where you land.</p>
<p>Minor repairs, such as a vent boot or a few shingles, are usually a few hundred dollars.</p>"""),
 ("What drives the price", """<ul>
<li><b>Size.</b> Roof surface is larger than the floor area of the house.</li>
<li><b>Pitch.</b> Steep roofs take longer and need more safety equipment.</li>
<li><b>Shape.</b> Valleys, dormers, skylights and chimneys add cutting and flashing.</li>
<li><b>Layers.</b> A second layer of old shingles means more labour and disposal.</li>
<li><b>Decking.</b> Rotted wood found after tear-off has to be replaced.</li>
<li><b>Material.</b> Impact-resistant shingles cost more than standard ones. Metal costs more again.</li>
<li><b>Demand.</b> After a major hailstorm, labour and materials are stretched across the whole city.</li>
</ul>"""),
 ("How roofers measure", """<p>Roofing is priced by the <b>square</b>, which is 100 square feet of roof surface. Architectural shingles typically come three bundles to a square. A quote that states the number of squares lets you compare roofers on the same footing.</p>"""),
 ("What a complete quote lists", """<ul>
<li>Tear-off and disposal</li>
<li>Ice and water membrane at eaves and valleys</li>
<li>Underlayment, drip edge and flashing</li>
<li>Shingle brand and product line, by name</li>
<li>Ridge caps and vents</li>
<li>A price per sheet for replacing damaged decking</li>
<li>Clean-up</li>
<li>Workmanship warranty, in writing</li>
</ul>"""),
 ("If insurance is paying", """<p>On an approved hail or wind claim you pay your deductible and the insurer pays the rest of the approved scope. Older roofs are sometimes paid at depreciated value. Upgrades beyond what was there before are usually extra.</p>"""),
]
PRICING_FAQS = [
 ("Why are quotes so different from each other?", "Usually because they do not cover the same work. Line them up item by item before comparing totals."),
 ("Is the cheapest quote the best one?", "Not if it leaves out membrane, flashing or decking allowances. Those are where leaks and surprise charges come from."),
 ("Do roofers offer financing?", "Some do. Ask when you get your quote."),
]


# Flat roofing is the site's main niche (Dec 2026). The flat pages live in flat_roofing.py
# and go first; the old single flat-roofing entry is replaced by the new hub.
from flat_roofing import FLAT_SERVICES, FLAT_FAQS  # noqa: E402
for _s in SERVICES:
    _s.setdefault("group", "other")
SERVICES = FLAT_SERVICES + [s for s in SERVICES if s["slug"] != "flat-roofing"]

SITE_FAQS = FLAT_FAQS + SITE_FAQS
PRICING_SECTIONS.insert(0, ("Flat roof pricing", """<p>Flat roofs are usually priced by the square foot of roof area, and the system changes the number. A common planning range for a new flat roof membrane in Calgary is about <b>$8 to $18 per square foot</b>. That is a rough guide, not a quote.</p>
<ul>
<li><b>System.</b> Torch-on, TPO and EPDM price differently. See the <a href="/services/tpo-vs-epdm-vs-torch-on/">comparison</a>.</li>
<li><b>Tear-off vs overlay.</b> Removing old layers adds labour and disposal.</li>
<li><b>Insulation.</b> Wet insulation has to be replaced, and tapered insulation to fix drainage costs more than flat board.</li>
<li><b>Drains, scuppers and flashing.</b> Roofs with many details cost more per square foot than a plain rectangle.</li>
<li><b>Access.</b> Tight sites, height and tenants affect labour.</li>
<li><b>Season.</b> Prices and booking times change with demand.</li>
</ul>
<p>Small repairs, such as a seam or a flashing detail, are far less than a replacement. See <a href="/services/flat-roof-repair/">flat roof repair</a> and <a href="/services/flat-roof-replacement/">flat roof replacement</a>.</p>"""))
