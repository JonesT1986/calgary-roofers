"""Flat-roofing pages for calgary-roofers.com (the site's main niche).

Same voice rules as content.py: referral service, no 'our crews', no
'licensed and insured', no review claims, no invented prices or specs.
Lifespans and rules of thumb are stated as general guidance and hedged.
Extra keys used by build.py: group ("flat"), title (optional custom <title>),
thumb (text on the card), no_cost (skip the planning-range sentence).
"""

FLAT_SERVICES = [
{
 "slug": "flat-roofing", "group": "flat", "thumb": "Flat roofs",
 "name": "Flat roofing", "keyword": "Flat roofing in Calgary",
 "title": "Flat Roofing in Calgary | TPO, EPDM, Torch-On | Calgary Roofers",
 "meta": "Flat roofing in Calgary: repair, replacement, leaks and ponding water on TPO, EPDM and torch-on roofs for homes, garages and small commercial buildings.",
 "lead": "Flat roofing in Calgary covers garages, infill homes, additions, townhouses and small commercial buildings, where the roof is a waterproof membrane instead of shingles. Tell us about the roof and we pass your request to an independent local roofer for a free quote.",
 "sections": [
  ("Flat roof systems used in Calgary", """<p>Most flat roofs here are one of three systems. Each has its own page with the details.</p>
<ul>
<li><b><a href="/services/torch-on-roofing/">Torch-on (modified bitumen)</a>.</b> Layered sheets bonded to the roof, common on houses, garages and small buildings.</li>
<li><b><a href="/services/tpo-roofing/">TPO</a>.</b> A white single-ply sheet with heat-welded seams, common on commercial roofs.</li>
<li><b><a href="/services/epdm-roofing/">EPDM</a>.</b> A rubber sheet, often used on simple, low-traffic roofs.</li>
</ul>
<p>Not sure which suits your roof? See the <a href="/services/tpo-vs-epdm-vs-torch-on/">TPO vs EPDM vs torch-on comparison</a>.</p>"""),
  ("What we take requests for", """<ul>
<li><a href="/services/flat-roof-repair/">Flat roof repair</a>: seams, splits, flashing, drains</li>
<li><a href="/services/flat-roof-leak-repair/">Flat roof leak repair</a>, including winter leaks</li>
<li><a href="/services/flat-roof-replacement/">Flat roof replacement</a></li>
<li><a href="/services/flat-roof-ponding-water/">Ponding water</a> and drainage problems</li>
<li><a href="/services/commercial-flat-roofing/">Commercial flat roofing</a> for small and mid-size buildings</li>
</ul>"""),
  ("Why flat roofs fail in Calgary", """<ul>
<li><b>Freeze and thaw.</b> Chinooks melt snow in the afternoon and it refreezes overnight. Water finds every weak seam and crack.</li>
<li><b>Snow that has nowhere to go.</b> A flat roof holds snow until it melts, so drains and scuppers have to work when the thaw comes.</li>
<li><b>Hail.</b> Calgary is in Hail Alley. Hail can bruise or puncture a membrane, and the damage often shows up as a leak later.</li>
<li><b>Drainage.</b> Low spots, blocked drains and poor slope leave water sitting on the roof.</li>
<li><b>Details.</b> Most leaks start at flashing, seams, drains and rooftop penetrations, not in the middle of the roof.</li>
</ul>"""),
  ("Repair or replace?", """<p>Isolated splits, open seams and failed flashing can usually be repaired. Repeated leaks in different places, wet insulation, widespread blistering or water that never drains off point toward replacement. A roofer who inspects the roof can tell you which side of that line you are on. See <a href="/services/flat-roof-repair/">repair</a> and <a href="/services/flat-roof-replacement/">replacement</a> for what each involves.</p>"""),
  ("Where Calgary flat roofs show up", """<p>Garages and carports, infill homes, additions and rear extensions, townhouse and condo buildings, and small commercial units. Many of these are low-slope rather than perfectly flat, which still counts: the same membranes and the same drainage rules apply.</p>"""),
 ],
 "asks": ["House, garage, townhouse or commercial building?", "Roughly how large is the roof?", "Is it leaking now, or do you want it assessed?", "Does water sit on it after rain or a thaw?", "What is the current roofing, if you know?", "Is this an insurance claim, such as hail?"],
 "faqs": [
  ("How long does a flat roof last?", "It depends on the system, the installation and above all the drainage. Many flat roofs are quoted at 15 to 25 years with good upkeep, but the roofer who inspects yours can give a better estimate."),
  ("Which flat roof system is best for Calgary?", "There is no single winner. Torch-on and TPO are both common here. The right choice depends on the building, the budget and how the roof is used. See the <a href=\"/services/tpo-vs-epdm-vs-torch-on/\">comparison</a>."),
  ("Can a flat roof be repaired in winter?", "Urgent repairs happen year-round, but some methods need warmth to bond, so winter fixes are often temporary until spring. Ask the roofer what is permanent and what is not."),
  ("Do you take commercial flat roof requests?", "Yes. Requests for small and mid-size commercial flat roofs are passed to roofers who do that work. See <a href=\"/services/commercial-flat-roofing/\">commercial flat roofing</a>."),
  ("Will insurance cover flat roof hail damage?", "Hail is covered on many policies, but the details depend on your policy and the roof's age. Photograph the damage and ask your broker before repairs that are not urgent."),
 ],
 "related": ["flat-roof-repair", "flat-roof-replacement", "flat-roof-leak-repair", "tpo-vs-epdm-vs-torch-on"],
},
{
 "slug": "flat-roof-repair", "group": "flat", "thumb": "Repair", "no_cost": True,
 "name": "Flat roof repair", "keyword": "Flat roof repair in Calgary",
 "meta": "Flat roof repair in Calgary: seams, splits, blisters, flashing and drains. What repairs involve, what is temporary, and when repair stops making sense.",
 "lead": "Flat roof repair in Calgary most often means fixing a seam, a split, failed flashing or a blocked drain before water gets into the insulation. Describe the roof and we pass your request to an independent local roofer.",
 "sections": [
  ("Common flat roof repairs", """<ul>
<li><b>Open seams</b> where sheets meet</li>
<li><b>Splits and punctures</b> from foot traffic, hail or fallen branches</li>
<li><b>Blisters</b> where trapped moisture lifts the membrane</li>
<li><b>Flashing</b> at walls, parapets, curbs and rooftop units</li>
<li><b>Drains and scuppers</b> that are blocked, cracked or set too high</li>
<li><b>Pipe and vent penetrations</b> that have lost their seal</li>
</ul>"""),
  ("Patch, partial repair or recover", """<p>A <b>patch</b> fixes one defect. A <b>partial repair</b> replaces a larger damaged section, often around a drain or wall. If the surrounding membrane is worn, a patch may only move the leak a metre over. Ask the roofer whether the rest of the roof is sound enough to be worth patching.</p>"""),
  ("Temporary or permanent?", """<p>Sealant and patch tape stop water quickly, but they are often temporary, especially in cold weather when adhesives cure poorly. A roofer should say plainly which repair is a stop-gap and what the permanent fix would be.</p>"""),
  ("When repair stops making sense", """<ul>
<li>Leaks keep returning in different spots</li>
<li>Insulation under the membrane is wet</li>
<li>Blisters and splits cover much of the roof</li>
<li>Water still sits on the roof days after rain</li>
<li>Repair bills over a few years are approaching the price of a new roof</li>
</ul>
<p>At that point ask for a replacement quote too. See <a href="/services/flat-roof-replacement/">flat roof replacement</a>.</p>"""),
 ],
 "asks": ["Where does water show up inside?", "How long has it been leaking?", "Roughly how large is the roof?", "House, garage or commercial?", "Does water sit on the roof after rain?", "Do you know the roof's age or membrane type?"],
 "faqs": [
  ("How much does a flat roof repair cost?", "It depends on the size of the damage and the access. A small seam or flashing repair costs far less than reworking a drain area. The roofer gives a written price after inspecting. See the <a href=\"/pricing/\">pricing guide</a>."),
  ("Can I repair a flat roof myself?", "Small DIY patches are possible, but flat roofs are slippery in cold weather and a bad patch can trap water. For anything beyond clearing a drain, a roofer is the safer choice."),
  ("Why does my flat roof keep leaking in the same place?", "Usually the leak source is somewhere else. Water travels along the deck before it drips. A proper inspection traces it back, often to flashing or a drain."),
  ("Is a flat roof repair covered by insurance?", "Sudden damage such as hail or a fallen tree may be. Wear and tear usually is not. Check your policy."),
 ],
 "related": ["flat-roof-leak-repair", "flat-roof-ponding-water", "flat-roof-replacement", "roof-inspection"],
},
{
 "slug": "flat-roof-leak-repair", "group": "flat", "thumb": "Leaks", "no_cost": True,
 "name": "Flat roof leak repair", "keyword": "Flat roof leak repair in Calgary",
 "meta": "Flat roof leak repair in Calgary: why flat roofs leak, why winter and chinook thaws make it worse, and what to do right now before a roofer arrives.",
 "lead": "Flat roof leak repair in Calgary starts with finding where the water actually enters, which is rarely where the stain shows inside. Tell us what you are seeing and we pass your request to an independent local roofer.",
 "sections": [
  ("What to do right now", """<ol>
<li>Move belongings and put a bucket under the drip. If a ceiling is bulging with water, stay clear of it and of any light fixtures, and treat it as urgent.</li>
<li>Photograph the stain, the ceiling and the roof if you can see it safely from the ground or a window. Date the photos.</li>
<li>Clear snow and debris from drains only if you can do it safely from a ladder at the edge. Do not walk on a snow-covered flat roof.</li>
<li>If it is storm or hail damage, call your insurer and keep receipts for emergency work.</li>
<li>Send the request here so a roofer can book an inspection.</li>
</ol>"""),
  ("Where flat roof leaks usually start", """<ul>
<li><b>Flashing</b> at walls, parapets and curbs</li>
<li><b>Drains and scuppers</b>, where water concentrates</li>
<li><b>Seams</b> that have opened or were never fully sealed</li>
<li><b>Penetrations</b> such as vents, pipes and rooftop units</li>
<li><b>Low spots</b> where water ponds and works through small defects</li>
<li><b>Hail or impact damage</b> that has bruised or punctured the membrane</li>
</ul>"""),
  ("Why winter and chinooks make it worse", """<p>Snow sits on the roof for weeks. A chinook melts it fast, the water runs to the drains, and anything blocked or frozen sends it looking for another route. Refreezing at night can lift seams and open small cracks that the next thaw then floods. Leaks often appear during the first big thaw of the year.</p>"""),
  ("How a roofer finds the source", """<p>A roofer will check the inside stain, then walk the roof or inspect it from above, looking at flashing, seams, drains and penetrations. Moisture meters or thermal imaging are sometimes used to find wet insulation. Expect them to explain what they found and whether the fix is temporary or permanent.</p>"""),
 ],
 "asks": ["Where is the leak showing inside?", "When did it start, and does it come and go with thaws or rain?", "Is it dripping now?", "House, garage or commercial building?", "Roughly how large is the roof?", "Was there recent hail, wind or snow buildup?"],
 "faqs": [
  ("Why does my flat roof only leak when it thaws?", "Melting snow puts a lot of water on the roof at once. If drains are slow or a seam is open, the thaw exposes it. The same roof can seem fine in dry weather."),
  ("Can a flat roof leak be fixed in winter?", "A roofer can usually stop the water for now, but cold limits some methods. Ask which part is a temporary fix and when the permanent repair can be done."),
  ("How do I tell where the leak is coming from?", "You often cannot. Water travels along the deck and insulation before it drips. A roofer traces it from the roof side."),
  ("Is a leaking flat roof an emergency?", "Active water coming in is urgent, because wet insulation and mould get worse each day. See <a href=\"/services/emergency-roofing/\">emergency roofing</a> if it cannot wait."),
 ],
 "related": ["flat-roof-repair", "flat-roof-ponding-water", "emergency-roofing", "flat-roof-replacement"],
},
{
 "slug": "flat-roof-replacement", "group": "flat", "thumb": "Replace", "no_cost": True,
 "name": "Flat roof replacement", "keyword": "Flat roof replacement in Calgary",
 "meta": "Flat roof replacement in Calgary: signs it is due, what a full replacement includes, tapered insulation and drainage, and how to compare quotes.",
 "lead": "Flat roof replacement in Calgary means removing worn membrane and any wet insulation and installing a new system with proper drainage. Tell us about the building and we pass your request to an independent local roofer for a free quote.",
 "sections": [
  ("Signs a flat roof is due", """<ul>
<li>Leaks that keep returning in different places</li>
<li>Wet or spongy insulation under the membrane</li>
<li>Widespread blisters, splits or open seams</li>
<li>Water that sits on the roof for days</li>
<li>The membrane is shrinking away from walls or curling at the edges</li>
<li>The roof is near the end of its expected life</li>
</ul>"""),
  ("What a full replacement includes", """<ul>
<li>Removal of the old membrane, and insulation if it is wet</li>
<li>Inspection and repair of the roof deck</li>
<li>New insulation, often tapered to create slope toward drains</li>
<li>The membrane system, named in the quote (torch-on, TPO or EPDM)</li>
<li>Flashing at walls, curbs and penetrations</li>
<li>Drains, scuppers and edge metal where needed</li>
<li>Clean-up and disposal</li>
</ul>
<p>A quote that names each of these lets you compare roofers line by line.</p>"""),
  ("Drainage decides how long it lasts", """<p>A roof that holds water ages faster. Ask how the new roof will drain: where the water goes, whether tapered insulation will be used and whether drains need to be added or moved. See <a href="/services/flat-roof-ponding-water/">ponding water</a>.</p>"""),
  ("Overlay or tear-off", """<p>Some roofs can be recovered with a new layer over the old. That depends on the condition of the existing roof, whether the insulation is dry and what building rules allow. If there is any wet insulation it has to come out. Ask the roofer to explain why they chose one or the other.</p>"""),
  ("Choosing the system", """<p>Torch-on, TPO and EPDM suit different buildings. See <a href="/services/torch-on-roofing/">torch-on</a>, <a href="/services/tpo-roofing/">TPO</a>, <a href="/services/epdm-roofing/">EPDM</a> or the <a href="/services/tpo-vs-epdm-vs-torch-on/">side-by-side comparison</a>.</p>"""),
 ],
 "asks": ["House, garage, townhouse or commercial building?", "Roughly how many square feet?", "What is the current roofing, and how many layers?", "Any known leaks or wet insulation?", "Does water pond on the roof?", "Is any of this an insurance claim?"],
 "faqs": [
  ("How long does a flat roof replacement take?", "A garage or small roof can take a day or two. Larger roofs and commercial buildings take longer. Weather decides the schedule."),
  ("When is the best time to replace a flat roof in Calgary?", "Roofers are usually busiest in the warmer months, and several membranes install best in mild weather. Book early if you can wait, and ask about winter work if you cannot."),
  ("Do I need a permit to replace a flat roof?", "Rules differ between the City of Calgary and surrounding counties and depend on the work. Your roofer should confirm before work starts."),
  ("Why are flat roof quotes so different?", "Usually the scope differs: tear-off or overlay, insulation, drains, flashing and warranty. Line the quotes up item by item. See the <a href=\"/pricing/\">pricing guide</a>."),
 ],
 "related": ["flat-roof-repair", "torch-on-roofing", "tpo-roofing", "tpo-vs-epdm-vs-torch-on"],
},
{
 "slug": "flat-roof-ponding-water", "group": "flat", "thumb": "Ponding", "no_cost": True,
 "name": "Flat roof ponding water", "keyword": "Flat roof ponding water repair in Calgary",
 "meta": "Flat roof ponding water repair in Calgary: why water sits on a flat roof, why it shortens roof life, and the fixes from clearing drains to adding slope.",
 "lead": "Flat roof ponding water repair in Calgary deals with water that stays on the roof after rain or a thaw. A common rule of thumb is that water still sitting after about 48 hours is a problem. Tell us about the roof and we pass your request to an independent local roofer.",
 "sections": [
  ("Why ponding matters", """<ul>
<li>Standing water stresses the membrane and seams</li>
<li>It speeds up wear at low spots</li>
<li>Freezing and thawing in the pond can crack the surface</li>
<li>Small defects under the water turn into leaks</li>
<li>It can hide a sagging deck or a failing drain</li>
</ul>"""),
  ("What causes it", """<ul>
<li><b>Blocked drains</b> and scuppers</li>
<li><b>Not enough slope</b> in the original roof</li>
<li><b>Sagging or deflected decking</b></li>
<li><b>Drains in the wrong place</b> or set above the surface</li>
<li><b>Compressed or wet insulation</b> that has settled</li>
</ul>"""),
  ("How it is fixed", """<ul>
<li><b>Clear and repair drains</b> and scuppers</li>
<li><b>Add or relocate drains</b> to reach the low spots</li>
<li><b>Tapered insulation</b> to build slope toward drains</li>
<li><b>Section repair</b> where the deck or insulation has failed</li>
<li><b>Full replacement</b> when the roof is worn out as well</li>
</ul>
<p>Which fix applies depends on why the water is sitting. A roofer should explain the cause before quoting.</p>"""),
  ("What you can check yourself", """<p>Look from a window or the ground for dark staining or dirt rings that show where water sat. Check that downspouts and scuppers are open. Do not walk on a wet, icy or snow-covered flat roof.</p>"""),
 ],
 "asks": ["Where on the roof does water sit?", "How long after rain or a thaw does it stay?", "Do you see any leaks inside?", "Roughly how large is the roof?", "Are the drains or scuppers clear?", "Do you know the age or type of the roof?"],
 "faqs": [
  ("Is some ponding normal on a flat roof?", "A little water for a short time after rain is common. Water that stays for days, or sits in the same place every time, is worth having looked at."),
  ("Can ponding be fixed without replacing the roof?", "Sometimes. Clearing or adding drains and building up slope in low areas can solve it. If the membrane is also worn, replacement may be the better choice."),
  ("Does ponding void a membrane warranty?", "Some manufacturers limit warranty coverage for ponding. Ask the roofer what the warranty says about drainage."),
 ],
 "related": ["flat-roof-repair", "flat-roof-leak-repair", "flat-roof-replacement", "roof-inspection"],
},
{
 "slug": "torch-on-roofing", "group": "flat", "thumb": "Torch-on", "no_cost": True,
 "name": "Torch-on roofing", "keyword": "Torch-on roofing in Calgary",
 "meta": "Torch-on roofing in Calgary: how modified bitumen is installed, where it suits, what to ask about fire safety, repair and cold weather.",
 "lead": "Torch-on roofing in Calgary uses sheets of modified bitumen heated with a torch so they bond to the roof, giving a layered waterproof surface. Tell us about your roof and we pass your request to an independent local roofer.",
 "sections": [
  ("How torch-on works", """<p>Torch-on is a modified bitumen system. Rolls of asphalt-based sheet are laid in two layers on most roofs. The roofer heats the underside of each roll with a propane torch so it melts into the layer below and seals the seams. SBS-modified sheets are widely used in Calgary because they stay flexible in cold temperatures.</p>"""),
  ("Where it suits", """<ul>
<li>Houses, garages and additions with flat or low-slope roofs</li>
<li>Roofs with several penetrations and tight details</li>
<li>Repairs and re-roofs of existing bitumen roofs</li>
</ul>"""),
  ("Questions to ask", """<ul>
<li>Is it torch-applied, self-adhered or a mix? Open-flame work carries fire risk, and some building owners avoid it.</li>
<li>How many plies, and which products, by name?</li>
<li>How will it be flashed at walls, drains and penetrations?</li>
<li>What is covered by the workmanship warranty, in writing?</li>
</ul>"""),
  ("Weather and timing", """<p>Torch-on can be applied in cooler weather than some other systems, but wet or icy decks are a problem. Roofers will usually not install on a roof with moisture or snow. Ask when the install will happen and what backup plan exists for a bad week.</p>"""),
  ("Repairs", """<p>Torch-on roofs can be patched at seams and flashing, usually with the same material. See <a href="/services/flat-roof-repair/">flat roof repair</a>. If you are weighing options, see the <a href="/services/tpo-vs-epdm-vs-torch-on/">comparison</a>.</p>"""),
 ],
 "asks": ["House, garage or commercial?", "Roughly how large is the roof?", "What is on it now?", "Any penetrations such as vents or skylights?", "Does water pond?", "Is a building owner or condo board involved?"],
 "faqs": [
  ("Is torch-on roofing safe?", "Done by a trained installer with proper precautions, it is widely used. It does involve an open flame, so ask about fire safety, fire watch after the job and whether the building allows it."),
  ("How long does torch-on roofing last?", "It depends on the product, the installation and the drainage. Many are quoted at 15 to 25 years with good upkeep. Ask the roofer for their estimate and the warranty terms."),
  ("Is torch-on good for Calgary winters?", "Modified bitumen is a common choice here because it handles temperature swings. Installation still needs a dry deck and suitable weather."),
 ],
 "related": ["flat-roof-replacement", "tpo-roofing", "epdm-roofing", "flat-roof-repair"],
},
{
 "slug": "tpo-roofing", "group": "flat", "thumb": "TPO", "no_cost": True,
 "name": "TPO roofing", "keyword": "TPO roofing in Calgary",
 "meta": "TPO roofing in Calgary: how the white single-ply membrane works, where it suits, seam quality, and the questions to ask before you hire.",
 "lead": "TPO roofing in Calgary uses a white single-ply membrane whose seams are welded with hot air, a common choice for commercial flat roofs and some homes. Tell us about the building and we pass your request to an independent local roofer.",
 "sections": [
  ("How TPO works", """<p>TPO (thermoplastic polyolefin) comes in wide rolls. The roofer fastens or adheres the sheet to insulation and welds the overlaps with a hot-air machine, so the seams become part of the sheet. The white surface reflects sunlight.</p>"""),
  ("Where it suits", """<ul>
<li>Commercial and industrial flat roofs</li>
<li>Larger, simple roofs with few penetrations</li>
<li>Roofs where a bright reflective surface is useful</li>
</ul>"""),
  ("What decides quality", """<ul>
<li><b>Seam welding.</b> Poor welds are the usual cause of early failure, so installer skill matters.</li>
<li><b>Membrane thickness and manufacturer.</b> Ask for both, by name.</li>
<li><b>Insulation and attachment method.</b> Mechanically fastened, adhered and ballasted all behave differently.</li>
<li><b>Flashing details</b> at walls, drains and rooftop units.</li>
</ul>"""),
  ("Calgary considerations", """<p>Hail, snow and freeze-thaw all work on a membrane. Ask how the system is rated for hail and how it handles snow sliding, drains and foot traffic from service crews. See also <a href="/services/commercial-flat-roofing/">commercial flat roofing</a> and the <a href="/services/tpo-vs-epdm-vs-torch-on/">comparison</a>.</p>"""),
 ],
 "asks": ["Commercial or residential?", "Roughly how many square feet?", "What is on the roof now?", "Are there rooftop units, vents or skylights?", "Is the existing insulation dry?", "Is a manufacturer warranty required?"],
 "faqs": [
  ("Is TPO good for Calgary?", "It is widely used on commercial roofs here. Quality varies by product and installer, so the manufacturer, thickness and seam work are worth asking about."),
  ("How long does a TPO roof last?", "It depends on the product and installation. Ask for the roofer's estimate and the manufacturer's warranty terms rather than relying on a generic number."),
  ("Can TPO be repaired?", "Yes. Splits and seams are usually repaired with patches or re-welded. Repair is easier on a roof that is otherwise sound."),
 ],
 "related": ["commercial-flat-roofing", "torch-on-roofing", "epdm-roofing", "flat-roof-replacement"],
},
{
 "slug": "epdm-roofing", "group": "flat", "thumb": "EPDM", "no_cost": True,
 "name": "EPDM roofing", "keyword": "EPDM rubber roofing in Calgary",
 "meta": "EPDM rubber roofing in Calgary: how the rubber membrane is installed, where it suits, seam and heat considerations, and what to ask a roofer.",
 "lead": "EPDM rubber roofing in Calgary uses a large synthetic rubber sheet, often black, installed with few seams on simple flat roofs. Tell us about your roof and we pass your request to an independent local roofer.",
 "sections": [
  ("How EPDM works", """<p>EPDM is a rubber membrane supplied in wide sheets. It is glued, mechanically fastened or held down with ballast such as stone. Seams and flashing are joined with adhesive or special tape. On small roofs a single sheet can cover the whole surface, which means fewer seams.</p>"""),
  ("Where it suits", """<ul>
<li>Simple, low-traffic flat roofs such as garages and additions</li>
<li>Roofs with few penetrations</li>
<li>Repairs where an existing EPDM roof is otherwise sound</li>
</ul>"""),
  ("Things to ask about", """<ul>
<li><b>Seams and flashing.</b> These are the usual weak points, so ask how they are done.</li>
<li><b>Colour.</b> Black absorbs heat. White EPDM is also available.</li>
<li><b>Attachment.</b> Fully adhered, fastened or ballasted. Ballasted roofs need a structure that can carry the weight.</li>
<li><b>Warranty.</b> Get the terms in writing.</li>
</ul>"""),
  ("Calgary considerations", """<p>Rubber stays flexible in cold weather, which helps with freeze-thaw cycles. Sharp hail, falling branches and foot traffic can puncture it, so ask about protection and how the roof will be maintained. See the <a href="/services/tpo-vs-epdm-vs-torch-on/">comparison</a> if you are choosing between systems.</p>"""),
 ],
 "asks": ["House, garage or other?", "Roughly how large is the roof?", "What is on it now?", "Any vents, pipes or skylights?", "Do trees overhang the roof?", "Does water pond?"],
 "faqs": [
  ("How long does an EPDM roof last?", "It depends on the sheet, the installation and the upkeep. Ask the roofer for their estimate and the warranty terms."),
  ("Is EPDM good in cold weather?", "The rubber stays flexible in the cold. Installation still needs a dry surface, and adhesives cure better in mild weather."),
  ("Can EPDM be repaired?", "Yes. Small punctures and seams are usually patched with tape or adhesive. Old, weathered EPDM can be harder to bond to."),
 ],
 "related": ["torch-on-roofing", "tpo-roofing", "flat-roof-replacement", "flat-roof-repair"],
},
{
 "slug": "commercial-flat-roofing", "group": "flat", "thumb": "Commercial", "no_cost": True,
 "name": "Commercial flat roofing", "keyword": "Commercial flat roofing in Calgary",
 "meta": "Commercial flat roofing in Calgary: repair, replacement, inspections and maintenance for small and mid-size buildings, with what property managers should ask.",
 "lead": "Commercial flat roofing in Calgary covers repair, replacement, inspections and maintenance for retail, office, warehouse and multi-unit buildings. Tell us about the building and we pass your request to an independent local roofer who does commercial work.",
 "sections": [
  ("What property owners and managers ask for", """<ul>
<li><a href="/services/flat-roof-leak-repair/">Leak repair</a> with minimal disruption to tenants</li>
<li>Roof condition inspections and written reports</li>
<li>Maintenance, such as drain clearing and seam checks, before winter</li>
<li><a href="/services/flat-roof-replacement/">Replacement</a> planning and budgeting</li>
<li>Repairs after hail or storm damage, with photo documentation for insurers</li>
</ul>"""),
  ("Systems used on commercial roofs", """<p><a href="/services/tpo-roofing/">TPO</a> and <a href="/services/torch-on-roofing/">torch-on modified bitumen</a> are both common, and EPDM and other membranes are used too. See the <a href="/services/tpo-vs-epdm-vs-torch-on/">comparison</a>.</p>"""),
  ("What to include in a request", """<ul>
<li>Building address and use</li>
<li>Approximate roof area</li>
<li>Rooftop equipment, such as HVAC units</li>
<li>Known leaks, with locations inside</li>
<li>Roof age and any documentation you have</li>
<li>Who has authority to approve the work</li>
</ul>"""),
  ("Before you hire", """<p>For commercial work, ask for proof of liability insurance and WCB coverage, a written scope, the products by name, the warranty terms and a schedule that accounts for tenants and access. The contractor is responsible for their own licensing, insurance and warranty.</p>"""),
 ],
 "asks": ["What type of building is it?", "Approximate roof area?", "Any rooftop equipment?", "Is there an active leak?", "Do you have the current roof's age or system type?", "Who approves the work: owner, manager or board?"],
 "faqs": [
  ("Do you handle commercial flat roofs?", "We pass commercial requests to independent roofers who do that work. Tell us the building type and size in the form."),
  ("How often should a commercial flat roof be inspected?", "Many owners inspect at least once a year, often in fall before snow, and after major storms. Your roofer can suggest a schedule."),
  ("Can repairs be done around tenants?", "Often yes, with planning. Mention access, hours and tenant needs when you request the quote."),
 ],
 "related": ["tpo-roofing", "torch-on-roofing", "flat-roof-replacement", "flat-roof-leak-repair"],
},
{
 "slug": "tpo-vs-epdm-vs-torch-on", "group": "flat", "thumb": "Compare", "no_cost": True,
 "name": "TPO vs EPDM vs torch-on", "keyword": "TPO vs EPDM vs torch-on roofing in Calgary",
 "title": "TPO vs EPDM vs Torch-On Roofing in Calgary | Calgary Roofers",
 "meta": "TPO vs EPDM vs torch-on roofing in Calgary compared side by side: how each is installed, where it suits, and what to ask before you choose.",
 "lead": "TPO vs EPDM vs torch-on roofing in Calgary comes down to the building, the budget and who installs it. This page compares the three most common flat roof systems side by side. Tell us about your roof and we pass your request to an independent local roofer.",
 "sections": [
  ("Side-by-side", """<table class="cmp">
<thead><tr><th></th><th>TPO</th><th>EPDM</th><th>Torch-on</th></tr></thead>
<tbody>
<tr><th>What it is</th><td>White single-ply plastic membrane</td><td>Synthetic rubber sheet</td><td>Layered modified bitumen sheets</td></tr>
<tr><th>Seams</th><td>Welded with hot air</td><td>Glued or taped</td><td>Heated and bonded with a torch</td></tr>
<tr><th>Typically used on</th><td>Commercial and larger roofs</td><td>Simple, low-traffic roofs</td><td>Houses, garages, small buildings</td></tr>
<tr><th>Watch for</th><td>Quality of seam welds and product</td><td>Seam and flashing adhesion</td><td>Open-flame fire safety, installer skill</td></tr>
<tr><th>Repairs</th><td>Patch or re-weld</td><td>Tape or adhesive patch</td><td>Patch with the same material</td></tr>
</tbody></table>
<p>Treat this as a starting point. Products, thickness and installation quality matter as much as the system name.</p>"""),
  ("How to choose", """<ul>
<li><b>Building type.</b> Larger commercial roofs often lean toward TPO. Houses and garages commonly use torch-on or EPDM.</li>
<li><b>Roof details.</b> Many penetrations and tight corners favour systems that are easy to flash.</li>
<li><b>Traffic.</b> If service crews walk the roof, ask about protection.</li>
<li><b>Existing roof.</b> What is there now can limit what goes on top.</li>
<li><b>Warranty.</b> A written workmanship warranty counts for more than a brand name.</li>
</ul>"""),
  ("Get all three priced", """<p>If you are unsure, ask for quotes on two systems and compare scope line by line. See the details on <a href="/services/torch-on-roofing/">torch-on</a>, <a href="/services/tpo-roofing/">TPO</a> and <a href="/services/epdm-roofing/">EPDM</a>, or the <a href="/pricing/">pricing guide</a>.</p>"""),
 ],
 "asks": ["House, garage or commercial?", "Roughly how large is the roof?", "What is on it now?", "Any rooftop equipment or vents?", "Do you have a preferred system?", "Is a manufacturer warranty required?"],
 "faqs": [
  ("Which is cheaper, TPO, EPDM or torch-on?", "It varies with the building and the quote. Compare totals only when the scope matches, including insulation, drains and flashing."),
  ("Which lasts longest?", "Installation quality and drainage matter more than the label. Ask each roofer for their estimate and the warranty terms."),
  ("Can I switch systems when I replace?", "Often yes, but the roofer has to check the deck, insulation and flashing details first."),
 ],
 "related": ["torch-on-roofing", "tpo-roofing", "epdm-roofing", "flat-roof-replacement"],
},
]

FLAT_FAQS = [
 ("Do you only do flat roofs?", "Flat and low-slope roofs are our main focus. We also take requests for shingle roofing, hail damage, metal, siding and more, listed on the <a href=\"/services/\">services page</a>."),
 ("Which flat roof system is best for Calgary?", "There is no single best. Torch-on and TPO are both common here. See the <a href=\"/services/tpo-vs-epdm-vs-torch-on/\">comparison</a> for how they differ."),
 ("My flat roof leaks when it thaws. Why?", "Melting snow puts a lot of water on the roof at once, and any open seam, weak flashing or slow drain shows up. See <a href=\"/services/flat-roof-leak-repair/\">flat roof leak repair</a>."),
 ("How long does a flat roof last?", "It depends on the system, installation and drainage. Many are quoted at 15 to 25 years with good upkeep. A roofer who inspects yours can give a better estimate."),
]
