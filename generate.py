#!/usr/bin/env python3
"""Solar Discovery static site generator. No build dependencies.
Run: python3 generate.py  -> writes the full static site into this folder.
"""
import html, json, os, re, shutil
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "Solar Discovery"
TAGLINE = "Explore Solar. Understand Energy. Discover the Future."
BASE = "https://solar-discovery-steel.vercel.app"  # production origin; update when a custom domain is connected
TODAY = "December 26, 2026"
YEAR = 2026

# ---------------- Photos: verified Unsplash images (hotlinked, 200 checked with cross-origin referer) ----------------
# key -> (unsplash photo id, descriptive alt text)
PHOTOS = {
 "hero": ("photo-1509391366360-2e959784a276","Rows of solar panels in a green field under a partly cloudy sky"),
 "panels-sky": ("photo-1508514177221-188b1cf16e9d","Solar panel rows under a bright blue sky with wispy clouds"),
 "panels-grass": ("photo-1497440001374-f26997328c1b","Solar panels seen from above on green grass"),
 "rooftop-sunset": ("photo-1613665813446-82a78c468a1d","Rooftop solar panels at sunset"),
 "panels-trees": ("photo-1592833159155-c62df1b65634","Ground-mounted solar panels beside green trees"),
 "panel-field": ("photo-1558449028-b53a39d100fc","A long row of blue solar panels in a field under clear sky"),
 "grid": ("photo-1473341304170-971dccb5ac1e","Electricity pylons and power lines at sunset"),
 "substation": ("photo-1509390144018-eeaf65052242","Electrical substation equipment under a blue sky"),
 "wind-sunset": ("photo-1466611653911-95081537e5b7","Wind turbines in a field at sunset"),
 "wind-hills": ("photo-1532601224476-15c79f2f7a51","Wind turbines on rolling green hills"),
 "wind-solar": ("photo-1595437193398-f24279553f4f","A small wind turbine above solar panels against blue sky"),
 "ev-plug": ("photo-1593941707882-a5bba14938c7","Electric car charging plug connected to a vehicle"),
 "engineer": ("photo-1581091226825-a6a2a5aee158","Engineer working with laboratory equipment and a laptop"),
 "plans": ("photo-1581092160562-40aa08e78837","Technical drawings and tools on a work desk"),
 "desert-road": ("photo-1500530855697-b586d89ba3ee","Road through red desert rock formations"),
 "field-sunset": ("photo-1500382017468-9049fed747ef","Sun setting over a golden field"),
 "earth-night": ("photo-1451187580459-43490279c0fa","Earth at night seen from space with city lights"),
 "usa-night": ("photo-1446776653964-20c1d3a81b06","Satellite view of the United States at night"),
 "rocket": ("photo-1517976487492-5750f3195933","Rocket launching with a large plume of smoke"),
 "robot": ("photo-1485827404703-89b55fcc595e","White humanoid robot indoors"),
 "server": ("photo-1558494949-ef010cbdcc31","Server racks with network cables in a data center"),
 "drone": ("photo-1473968512647-3e447244af8f","Drone flying above a green forest"),
 "watch": ("photo-1523275335684-37898b6baf30","Smartwatch with a white strap on a light background"),
 "backpack": ("photo-1553062407-98eeb64c6a62","Dark backpack standing against a wall"),
 "house-modern": ("photo-1600585154340-be6161a56a0c","Modern house with large windows at dusk"),
 "house-dusk": ("photo-1568605114967-8130f3a36994","House with warm lights on at dusk"),
 "house-lawn": ("photo-1570129477492-45c003edd2be","White house with a green lawn and trees"),
 "cabin": ("photo-1518780664697-55e3ad937233","Small red cabin on a grassy hill"),
 "living": ("photo-1493809842364-78817add7ffb","Bright living room with a sofa and large windows"),
 "kitchen": ("photo-1556912167-f556f1f39fdf","Modern kitchen with white cabinets and pendant lights"),
 "lamp": ("photo-1513506003901-1e6a229e2d15","Pendant lamp hanging against a teal wall"),
 "bike": ("photo-1485965120184-e220f721d03e","Bicycle leaning against a dark wall"),
 "cyclist": ("photo-1471506480208-91b3a4cc78be","Cyclist riding a road through rolling hills at sunset"),
 "bike-wall": ("photo-1507035895480-2b3156c31fc8","Bicycle with orange wheels against a white wall"),
 "car-road": ("photo-1503376780353-7e6692767b70","Black sports car driving on a road"),
 "car-blue": ("photo-1502877338535-766e1452684a","Blue coupe car parked by a building"),
 "tent": ("photo-1504280390367-361c6d9f38f4","View from inside a tent toward trees and rocks"),
 "camper": ("photo-1523987355523-c7b5b0dd90a7","Silver camper trailer at dusk with a bicycle beside it"),
 "river": ("photo-1504893524553-b855bce32c67","River flowing through a rocky green gorge"),
 "waterfall": ("photo-1432405972618-c60b0225b8f9","Waterfall flowing into a rocky pool in a forest"),
 "lab": ("photo-1532187863486-abf9dbad1b69","Laboratory pipette filling a tray of small vials"),
 "lab-corridor": ("photo-1579154204601-01588f351e67","Research laboratory with benches and equipment"),
 "finance": ("photo-1554224155-6726b3ff858f","Calculator and financial documents on a desk"),
 "analytics": ("photo-1460925895917-afdab827c52f","Laptop showing analytics charts"),
 "dashboard": ("photo-1551288049-bebda4e38f71","Data dashboard with charts on a screen"),
 "team": ("photo-1522071820081-009f0129c71c","Team working together with laptops at a table"),
 "city": ("photo-1486406146926-c627a92ad1ab","Glass skyscrapers seen from below"),
 "chart": ("photo-1611974789855-9c2a0a7236a3","Financial chart with candlesticks on a dark screen"),
 "headphones": ("photo-1505740420928-5e560c06d30e","Headphones on a bright yellow background"),
 "lake": ("photo-1493246507139-91e8fad9978e","Mountain lake reflecting peaks at sunset"),
 "nebula": ("photo-1462331940025-496dfbfc7564","Colorful nebula and planet in space"),
 "stars": ("photo-1419242902214-272b3f66ee7a","Starry night sky over mountains"),
 "ocean": ("photo-1439405326854-014607f694d7","Ocean waves at sunset"),
 "camp-sunrise": ("photo-1510312305653-8ed496efae75","Tent on a hill at sunrise"),
 "campfire": ("photo-1478131143081-80f7f84ca84d","People sitting around a campfire in a forest"),
 "forest": ("photo-1441974231531-c6227db76b6e","Sunlight through tall forest trees"),
 "hills": ("photo-1470071459604-3b5ec3a7fe05","Green hills and valley under a sunset sky"),
}
CAT_PHOTOS = {
 "solar-energy": ["hero","panels-sky","panels-grass","rooftop-sunset","panels-trees","panel-field"],
 "solar-batteries": ["substation","grid","server","engineer"],
 "solar-vehicles": ["ev-plug","car-road","car-blue","bike","cyclist","bike-wall"],
 "solar-products": ["watch","backpack","headphones","tent","camper","camp-sunrise"],
 "solar-appliances": ["house-modern","house-dusk","house-lawn","living","kitchen","lamp"],
 "solar-technology": ["engineer","lab","lab-corridor","robot","drone","earth-night","rocket"],
 "renewable-energy": ["wind-sunset","wind-hills","wind-solar","waterfall","river","forest","ocean"],
 "solar-guides": ["finance","analytics","dashboard","plans","chart","city"],
 "did-you-know": ["stars","earth-night","usa-night","nebula","lake","hills"],
}
KEYWORD_PHOTOS = [
 ("perovskite","lab"),("space","rocket"),("wind","wind-sunset"),("hydropower","waterfall"),
 ("geothermal","desert-road"),("hydrogen","lab-corridor"),("biomass","forest"),("microgrid","grid"),
 ("ev-charging","ev-plug"),("solar-cars","car-road"),("electric-cars","car-blue"),("trucks","car-road"),
 ("suvs","car-blue"),("motorcycles","cyclist"),("solar-bikes","cyclist"),("electric-bikes","bike"),
 ("scooters","bike-wall"),("watches","watch"),("backpacks","backpack"),("camping","tent"),
 ("flashlights","campfire"),("generators","camper"),("portable","camp-sunrise"),("security","drone"),
 ("air-conditioners","living"),("refrigerators","kitchen"),("water-heaters","house-dusk"),
 ("ovens","kitchen"),("fans","living"),("water-pumps","river"),("lighting","lamp"),
 ("financing","finance"),("costs","analytics"),("incentives","usa-night"),("state","usa-night"),
 ("savings","dashboard"),("buying","plans"),("comparisons","chart"),("reviews","team"),
 ("floating","ocean"),("cloudy","panels-sky"),("outage","grid"),("off-grid","cabin"),
 ("roof","rooftop-sunset"),("maintenance","panels-trees"),("installation","plans"),
 ("efficiency","panel-field"),("farms","hero"),("residential","house-lawn"),("commercial","city"),
 ("industrial","substation"),("basics","panels-sky"),("panels","panels-grass"),
 ("lifepo4","substation"),("lithium","server"),("solid-state","lab"),("backup","grid"),
 ("storage","substation"),("battery","substation"),("myths","stars"),("facts","nebula"),
 ("discoveries","earth-night"),("inventions","engineer"),("breakthroughs","lab"),
 ("future","nebula"),("unusual","drone"),("transparent","city"),("bifacial","panel-field"),
 ("thin-film","panels-grass"),("tandem","lab"),("ai-solar","robot"),("trackers","wind-solar"),
 ("emerging","drone"),("hybrid","wind-solar"),("clean","wind-hills"),("technology","engineer"),
 ("home","house-modern"),("outdoor","campfire"),("phone","headphones"),("power-banks","headphones"),
]
def photo_img(key, cls="card-img", eager=False, alt=None):
    pid, default_alt = PHOTOS[key]
    loading = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img class="{cls}" src="https://images.unsplash.com/{pid}?auto=format&fit=crop&w=1200&q=80" '
            f'alt="{esc(alt or default_alt)}" width="1200" height="675" {loading} decoding="async">')
def visual_photo(key, alt=None, height=None, eager=False):
    style = f' style="height:{height}px"' if height else ""
    return f'<div class="visual photo-visual"{style}>{photo_img(key, alt=alt, eager=eager)}</div>'
def pick_photo(cat, sub="", slug=""):
    text = (sub + " " + slug).lower()
    for kw, key in KEYWORD_PHOTOS:
        if kw in text:
            return key
    pool = CAT_PHOTOS.get(cat, ["hero"])
    return pool[sum(ord(ch) for ch in (slug or sub or cat)) % len(pool)]
def banner(key, alt=None):
    return visual_photo(key, alt=alt, height=240)

def esc(s): return html.escape(str(s), quote=True)
def slugify(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

# ---------------- Categories: slug -> (name, short nav, description, icon, [(subslug, subname, subdesc)])
CATS = {
"solar-energy": ("Solar Energy","Solar Energy","How sunlight becomes electricity, and how panels, systems and solar farms work across the United States.","sun",[
 ("basics","Solar Basics","Core ideas behind sunlight, panels and home energy."),
 ("solar-panels","Solar Panels","Panel types, wattage, efficiency and how to compare them."),
 ("residential-solar","Residential Solar","Rooftop systems for houses, explained step by step."),
 ("commercial-solar","Commercial Solar","Solar for offices, warehouses, schools and retail."),
 ("industrial-solar","Industrial Solar","Large loads, process heat and industrial rooftops."),
 ("off-grid-solar","Off-Grid Solar","Systems that run without a utility connection."),
 ("installation","Installation","Site surveys, permits, mounting and commissioning."),
 ("maintenance","Maintenance","Cleaning, monitoring, faults and safe upkeep."),
 ("efficiency","Efficiency","Getting more useful energy from the same sunlight."),
 ("solar-farms","Solar Farms","Utility-scale plants, land use and grid connection.")]),
"solar-batteries": ("Solar Batteries","Batteries","Home storage, chemistries, backup power and grid-scale batteries, compared honestly.","battery",[
 ("home-batteries","Home Batteries","Storage for houses, backup circuits and daily cycling."),
 ("lithium-batteries","Lithium-Ion","The chemistry family behind most modern home storage."),
 ("lifepo4-batteries","LiFePO4","Lithium iron phosphate: stability, cycle life and trade-offs."),
 ("solid-state-batteries","Solid-State","Emerging cells that replace liquid electrolytes."),
 ("portable-power-stations","Portable Power Stations","All-in-one battery boxes for camping and backup."),
 ("backup-systems","Backup Power","Keeping essential loads running during outages."),
 ("off-grid-storage","Off-Grid Storage","Sizing and managing batteries away from the grid."),
 ("grid-storage","Grid-Scale Storage","Utility batteries that balance supply and demand."),
 ("battery-technology","Battery Technology","Cells, packs, inverters and battery management."),
 ("comparisons","Battery Comparisons","Side-by-side ways to judge storage options.")]),
"solar-vehicles": ("Solar Vehicles","Solar Vehicles","Solar cars, electric vehicles and solar-assisted mobility, with the distinctions made clear.","car",[
 ("solar-cars","Solar Cars","Vehicles designed to drive on sunlight itself."),
 ("electric-cars","Electric Cars","Conventional EVs charged from the grid or home solar."),
 ("solar-assisted-vehicles","Solar-Assisted Vehicles","Cars that use solar for range support and accessories."),
 ("electric-trucks","Electric Pickup Trucks","Work trucks, towing and charging realities."),
 ("electric-suvs","Electric SUVs","Family EVs, range and home charging."),
 ("solar-motorcycles","Solar Motorcycles","Two-wheel electric riding and charging."),
 ("solar-bikes","Solar Bikes","Bikes with onboard or trailer solar charging."),
 ("electric-bikes","E-Bikes","Pedal-assist bikes and their batteries."),
 ("electric-scooters","Electric Scooters","Short-trip scooters and safe charging."),
 ("ev-charging","EV Charging","Home, workplace and public charging explained."),
 ("battery-systems","Battery Systems","Packs, charging curves and battery care.")]),
"solar-products": ("Solar Products","Solar Products","Everyday gadgets that harvest sunlight, from chargers to camping gear.","gadget",[
 ("power-banks","Solar Power Banks","Pocket batteries with small built-in panels."),
 ("phone-chargers","Solar Phone Chargers","Charging phones from sunlight, realistically."),
 ("solar-backpacks","Solar Backpacks","Panels woven into everyday carry."),
 ("solar-watches","Solar Watches","Light-powered timepieces and how they work."),
 ("camping-equipment","Camping Gear","Lights, chargers and power for the outdoors."),
 ("solar-flashlights","Solar Flashlights","Rechargeable lights for home and trail."),
 ("solar-generators","Solar Generators","Portable stations paired with folding panels."),
 ("portable-panels","Portable Panels","Folding and flexible panels for travel."),
 ("security-cameras","Solar Security Cameras","Wireless cameras kept alive by small panels."),
 ("outdoor-gadgets","Outdoor Gadgets","Fans, speakers and other sun-powered extras.")]),
"solar-appliances": ("Solar Appliances","Appliances","Heating, cooling, refrigeration and pumping powered by the sun.","home",[
 ("air-conditioners","Solar Air Conditioners","Cooling with solar electricity or solar assistance."),
 ("refrigerators","Solar Refrigerators","Efficient fridges for off-grid and backup use."),
 ("water-heaters","Solar Water Heaters","Heating water directly with sunlight."),
 ("ovens","Solar Ovens","Cooking with concentrated sunlight."),
 ("fans","Solar Fans","Ventilation and cooling fans on solar power."),
 ("water-pumps","Solar Water Pumps","Pumping for wells, farms and gardens."),
 ("lighting","Solar Lighting","Path, security and indoor solar lights."),
 ("home-systems","Solar Home Systems","Small complete systems for essential loads.")]),
"solar-technology": ("Solar Technology","Technology","Perovskites, bifacial modules, tracking and the research shaping solar's next decade.","chip",[
 ("perovskite","Perovskite Solar","A fast-moving material family with high lab efficiency."),
 ("bifacial-panels","Bifacial Panels","Modules that harvest light from both sides."),
 ("transparent-solar","Transparent Solar","Windows and surfaces that generate power."),
 ("thin-film","Thin-Film Solar","Lightweight flexible photovoltaic layers."),
 ("solar-roof-tiles","Solar Roof Tiles","Shingles that double as generators."),
 ("tandem-cells","Tandem Cells","Stacked materials that capture more of the spectrum."),
 ("ai-solar","AI in Solar","Forecasting, inspection and grid optimization."),
 ("solar-trackers","Solar Tracking","Mounts that follow the sun across the sky."),
 ("space-solar","Space-Based Solar","Collecting sunlight in orbit, beaming it to Earth."),
 ("emerging-innovations","Emerging Innovations","New materials, manufacturing and recycling ideas.")]),
"renewable-energy": ("Renewable Energy","Renewable Energy","Wind, water, geothermal, hydrogen and hybrid systems alongside solar.","leaf",[
 ("wind","Wind Energy","Turbines from backyard scale to offshore farms."),
 ("hydropower","Hydropower","Electricity from moving water."),
 ("geothermal","Geothermal Energy","Heat from the Earth for power and buildings."),
 ("hydrogen","Hydrogen","Making, storing and using hydrogen as a fuel."),
 ("biomass","Biomass","Energy from organic material, with caveats."),
 ("hybrid-systems","Hybrid Systems","Combining solar, storage and other sources."),
 ("microgrids","Microgrids","Local grids that can island from the main grid."),
 ("energy-storage","Clean Storage","Batteries and other ways to store clean power."),
 ("off-grid-energy","Off-Grid Energy","Independent power for remote places.")]),
"solar-guides": ("Solar Guides","Solar Guides","Costs, buying, financing education, incentives and state guides for US readers.","guide",[
 ("installation-costs","Installation Costs","What drives the price of a solar installation."),
 ("battery-costs","Battery Costs","What storage costs depend on, and how to compare."),
 ("buying-guides","Buying Guides","How to choose panels, batteries and installers."),
 ("product-reviews","Reviews Methodology","How honest reviews should be researched and labelled."),
 ("comparisons","Comparisons","Frameworks for comparing solar options fairly."),
 ("financing","Financing Education","Loans, leases and ownership models explained."),
 ("solar-incentives","Incentives","How federal, state and utility incentives work."),
 ("state-guides","State Guides","Solar conditions and programs by US state."),
 ("maintenance","Maintenance Guides","Care routines that keep systems performing."),
 ("savings","Savings Calculations","How solar savings estimates are built.")]),
"did-you-know": ("Did You Know?","Did You Know?","Facts, discoveries, myths and unusual applications from the world of solar energy.","spark",[
 ("solar-facts","Amazing Facts","Short, checkable facts about sunlight and solar power."),
 ("discoveries","Discoveries","Moments that changed what solar can do."),
 ("solar-in-space","Solar in Space","Panels on satellites, stations and rovers."),
 ("future-energy","Future Energy","Where energy systems may head next."),
 ("solar-inventions","Inventions","Devices that turned sunlight into useful work."),
 ("scientific-breakthroughs","Breakthroughs","Research results that moved the field."),
 ("myths-vs-facts","Myths vs Facts","Common solar claims, checked calmly."),
 ("unusual-applications","Unusual Applications","Solar in places you would not expect.")]),
}
CAT_ORDER = list(CATS.keys())


# ---------------- Articles: slug, title, category, subcategory, description, [4 key points]
ARTICLES = [
# Solar Energy (8)
("what-is-solar-energy-and-how-does-it-work","What Is Solar Energy and How Does It Work?","solar-energy","basics","A clear introduction to sunlight as an energy source, from photons to usable electricity and heat.",["Solar energy is energy carried by sunlight, which can be converted into electricity with photovoltaic cells or captured as heat with solar thermal collectors.","Photovoltaic panels produce direct current electricity, and an inverter converts it to the alternating current used by homes and the grid.","Output depends on sunlight strength, panel orientation, tilt, temperature and shading, so the same system performs differently by place and season.","Solar can serve a single device, a house, a business or a utility-scale plant, with storage added when power is needed after sunset."]),
("how-do-solar-panels-generate-electricity","How Do Solar Panels Generate Electricity?","solar-energy","solar-panels","Inside a solar cell: how light frees electrons and creates an electric current.",["A solar cell is usually made from silicon treated to create an electric field across a junction between two layers.","When photons strike the cell with enough energy, they free electrons, and the junction pushes those electrons in one direction, creating direct current.","Cells are wired together into modules, and modules into strings, so voltage and current add up to useful levels.","Real output varies with irradiance, cell temperature, soiling and shading, which is why nameplate wattage is a laboratory rating, not a promise."]),
("can-solar-panels-work-on-cloudy-days","Can Solar Panels Work on Cloudy Days?","solar-energy","efficiency","Panels still generate under cloud cover. Here is what changes and what to expect.",["Panels respond to light, not heat, so diffuse light through clouds still produces electricity, at a reduced rate.","Thick storm cloud cuts output far more than thin high cloud, and output can swing quickly as clouds pass.","System design accounts for local weather patterns using long-term solar resource data rather than a single sunny day.","Batteries and grid connection smooth out cloudy periods, which is why storage sizing looks at sequences of dull days, not just averages."]),
("how-much-electricity-can-a-solar-panel-produce","How Much Electricity Can a Solar Panel Produce?","solar-energy","solar-panels","A method for estimating panel output from wattage, sun hours and losses, without invented claims.",["Start with the panel nameplate wattage, which is measured under standard test conditions in a laboratory.","Multiply wattage by peak sun hours for the location to get a first estimate of daily energy before losses.","Apply realistic losses for temperature, inverter conversion, wiring, soiling and shading to reach a usable estimate.","Use location-specific solar resource tools from public sources such as NREL PVWatts to refine the estimate for a real address."]),
("what-are-off-grid-solar-systems","What Are Off-Grid Solar Systems?","solar-energy","off-grid-solar","How standalone solar systems work when there is no utility connection to fall back on.",["An off-grid system combines panels, a charge controller, batteries and an inverter sized to cover the loads on site.","Because there is no grid backup, designers size for the worst season and keep a reserve for cloudy stretches.","Load discipline matters: efficient appliances and careful scheduling reduce the battery bank a household must buy and maintain.","A generator is often kept as a secondary source for long dull periods, with fuel and maintenance planned in advance."]),
("how-does-solar-energy-work-during-a-power-outage","How Does Solar Energy Work During a Power Outage?","solar-energy","residential-solar","Why grid-tied panels usually shut down in an outage, and what backup equipment changes.",["Standard grid-tied inverters shut down during an outage to protect utility workers repairing lines, a rule called anti-islanding.","A hybrid inverter with a battery can disconnect from the grid and power a backed-up circuits panel instead.","Backup capacity is limited by battery energy and inverter power, so essential loads are chosen in advance.","Whole-home backup is possible in some designs but needs careful load analysis and professional installation."]),
("what-is-a-floating-solar-farm","What Is a Floating Solar Farm?","solar-energy","solar-farms","Solar arrays that float on reservoirs and ponds, and why developers build them.",["Floating solar mounts panels on buoyant structures anchored on reservoirs, ponds and other calm water bodies.","Water can cool panels and the array can reduce evaporation from the surface it covers.","Design must handle wind, waves, water level changes, anchoring and safe electrical work over water.","Environmental review considers aquatic habitat, water quality and access for maintenance crews."]),
("roof-orientation-tilt-and-shading","Roof Orientation, Tilt and Shading Explained","solar-energy","installation","The three site factors that quietly decide how much energy a rooftop system makes.",["In the northern hemisphere, south-facing roofs generally receive the most annual sunlight, with east and west roofs shifting production toward morning or afternoon.","Tilt affects seasonal balance: steeper angles favor winter sun, shallower angles favor summer.","Even partial shading on one part of a string can reduce output more than the shaded area suggests, depending on module electronics.","A proper site survey maps shade across seasons before equipment is chosen, not after."]),
# Solar Batteries (6)
("types-of-solar-batteries-explained","Types of Solar Batteries Explained","solar-batteries","comparisons","Lithium-ion, LiFePO4, lead-acid and flow batteries compared on the characteristics that matter.",["Battery chemistries differ in usable depth of discharge, cycle life, efficiency, weight, temperature tolerance and cost structure.","Lithium iron phosphate is widely used for home storage because of its thermal stability and long cycle life.","Lead-acid remains common where upfront budget is tight, but usable capacity and maintenance needs differ.","Flow batteries suit some large installations where long duration matters more than compact size."]),
("how-long-do-solar-batteries-last","How Long Do Solar Batteries Last?","solar-batteries","battery-technology","Cycle life, calendar life and the habits that shorten or extend a battery's service.",["Battery life is described two ways: cycle life, the number of charge and discharge cycles, and calendar life, the years before aging dominates.","Depth of discharge, temperature and charging rate all influence how fast capacity fades.","Manufacturers state warranty terms in years and throughput, so read both numbers before comparing products.","Capacity fade is gradual: a battery usually keeps working with less usable energy rather than failing suddenly."]),
("what-is-lifepo4-battery-technology","What Is LiFePO4 Battery Technology?","solar-batteries","lifepo4-batteries","Lithium iron phosphate explained: chemistry, strengths, limits and where it is used.",["LiFePO4 uses an iron phosphate cathode, which is thermally stable and tolerant of frequent cycling.","Its nominal cell voltage differs from other lithium-ion types, so chargers and inverters must be configured for it.","Energy density is lower than some lithium chemistries, so packs are larger for the same capacity.","It is common in home storage, RVs, boats and off-grid systems where longevity matters more than minimum weight."]),
("how-do-portable-solar-power-stations-work","How Do Portable Solar Power Stations Work?","solar-batteries","portable-power-stations","Inside the all-in-one battery box: cells, inverter, charge controller and ports.",["A portable power station combines a battery pack, inverter, charge controller and outlets in one enclosure.","It can charge from a wall outlet, a vehicle socket or portable solar panels, depending on the model.","Usable runtime depends on battery capacity in watt-hours and the wattage of what you plug in.","Inverter continuous and surge ratings decide which appliances can start and run, not just battery size."]),
("how-do-home-battery-backup-systems-work","How Do Home Battery Backup Systems Work?","solar-batteries","backup-systems","Backup panels, hybrid inverters and load planning for outage-ready homes.",["A backup system uses a hybrid or battery inverter that can island the home from the grid during an outage.","Essential circuits are moved to a backed-up panel so limited battery energy serves chosen loads first.","Solar panels can recharge the battery during a daytime outage when the inverter supports it.","Sizing starts from a load list: watts, hours of use and motor starting surges for items like refrigerators and pumps."]),
("sizing-a-battery-bank-for-solar","Sizing a Battery Bank for Solar","solar-batteries","off-grid-storage","A step-by-step method using daily load, autonomy days and usable depth of discharge.",["Begin with daily energy use in watt-hours, measured or estimated appliance by appliance.","Multiply by the number of autonomy days the system should ride through without sun.","Divide by usable depth of discharge and inverter efficiency to get the nameplate capacity required.","Check that charge current from the array and discharge current to loads stay within the battery limits."]),
# Solar Vehicles (6)
("can-solar-panels-charge-an-electric-car","Can Solar Panels Charge an Electric Car?","solar-vehicles","ev-charging","Yes, through your home system. Here is how the energy math and charging setup work.",["Home solar charges an EV indirectly: panels power the house and the car charger draws from the same electrical panel.","Whether solar covers driving depends on array production, daily miles and when the car is home to charge.","A Level 2 home charger on a dedicated circuit is the common setup, installed to local electrical code.","Smart charging can shift sessions toward sunny hours or lower-rate periods where tariffs allow."]),
("are-solar-powered-cars-practical","Are Solar-Powered Cars Practical?","solar-vehicles","solar-cars","Genuinely solar cars versus solar-assisted EVs, and the physics that separates them.",["A conventional EV is charged from the grid or home solar; a solar-assisted car adds panels for support; a genuinely solar car drives mainly on onboard sunlight.","A car roof offers limited area, so onboard panels collect far less energy than a house roof array.","Lightweight, aerodynamic solar racers prove the concept, while everyday practicality depends on climate, parking and trip length.","For most drivers today, rooftop solar at home plus a conventional EV moves far more solar energy into driving."]),
("how-do-solar-powered-bikes-work","How Do Solar-Powered Bikes Work?","solar-vehicles","solar-bikes","Panels, batteries and motors on two wheels, from commuter builds to touring rigs.",["A solar bike pairs an electric motor and battery with a panel mounted on the bike, a trailer or a canopy.","The panel typically charges the battery while riding or parked, extending range rather than replacing pedaling entirely.","Panel area is small, so energy collected per hour is modest compared with motor demand at speed.","Touring riders value the independence; commuters usually find plug-in charging simpler."]),
("solar-bikes-vs-electric-bikes","Solar Bikes vs Electric Bikes","solar-vehicles","electric-bikes","A fair comparison of range, cost structure, weight and everyday convenience.",["An e-bike charges from a wall outlet and carries no panel; a solar bike adds generation at the cost of weight and complexity.","E-bikes suit predictable commutes with charging at home or work.","Solar bikes suit long tours and remote routes where outlets are scarce.","Battery size, motor power and rider effort influence range more than the label on the bike."]),
("can-solar-panels-charge-an-electric-bike","Can Solar Panels Charge an Electric Bike?","solar-vehicles","electric-bikes","Charging an e-bike from home solar or a portable panel, with realistic expectations.",["An e-bike battery stores far less energy than a car battery, so a modest home array covers it easily.","Charging through the bike's own charger from a household outlet is the standard, safest route.","Portable panels need a compatible charge setup and enough wattage to make charging time acceptable.","Follow the battery maker's charging guidance and avoid improvised wiring."]),
("the-future-of-solar-powered-transportation","The Future of Solar-Powered Transportation","solar-vehicles","solar-assisted-vehicles","Where solar mobility is heading, from integrated vehicle panels to solar charging hubs.",["Vehicle-integrated panels are improving as cells get thinner, lighter and easier to shape.","Solar canopies over parking turn idle vehicles into charging assets during the workday.","Buses, boats and delivery fleets with predictable routes and depots are natural early adopters.","The realistic near-term pattern is solar generation at buildings and depots feeding electric fleets."]),
# Solar Products (5)
("how-do-solar-generators-work","How Do Solar Generators Work?","solar-products","solar-generators","Why a solar generator is really a battery station plus panels, and how to size one.",["The term solar generator usually means a portable power station sold with folding solar panels.","Panels feed a charge controller that charges the internal battery; an inverter supplies household-style AC power.","Runtime is set by battery watt-hours divided by load watts, adjusted for inverter losses.","Sizing starts from the appliances you must run and for how long, not from marketing labels."]),
("what-is-a-solar-charging-backpack","What Is a Solar Charging Backpack?","solar-products","solar-backpacks","Panels on a pack: what they can realistically charge on a hike or commute.",["A solar backpack carries a small panel wired to a USB output or a pocket power bank.","Output depends on panel area and direct sun; shade, angle and movement all reduce it.","It suits phones, lights and small devices over a day outdoors, not laptops in a hurry.","Charging a power bank first, then the phone, usually works better than charging the phone directly."]),
("solar-power-banks-explained","Solar Power Banks Explained","solar-products","power-banks","What the tiny panel on a power bank can and cannot do, and how to use one well.",["The built-in panel on a pocket power bank is small, so solar charging is slow compared with a wall outlet.","These products work best as a battery first, with solar as a trickle top-up outdoors.","Capacity in milliamp-hours needs voltage context to compare stored energy fairly.","Heat hurts batteries, so charging in shade with the panel in sun, when the design allows, is kinder."]),
("portable-solar-panels-buying-guide","Portable Solar Panels: A Buying Guide","solar-products","portable-panels","Wattage, connectors, folding designs and compatibility checks before you buy.",["Match panel voltage and connector type to the power station or controller it will feed.","Rated wattage is a laboratory figure; real output follows sun angle, temperature and cloud.","Folding fabric panels pack small; rigid panels are tougher and often cheaper per watt.","Cable length, kickstands and weather resistance matter in daily use more than brochure photos."]),
("solar-security-cameras-explained","Solar Security Cameras Explained","solar-products","security-cameras","How a small panel keeps a wireless camera alive, and where the limits are.",["A solar camera pairs a battery camera with a small panel that tops it up between events.","Motion-triggered recording uses far less energy than continuous recording.","Panel placement needs direct sun for several hours, which may conflict with the best camera angle.","Wi-Fi signal strength and storage plans matter as much as the solar side."]),
# Solar Appliances (4)
("how-does-solar-air-conditioning-work","How Does Solar Air Conditioning Work?","solar-appliances","air-conditioners","PV-powered cooling, solar-assisted units and thermal cooling, distinguished clearly.",["Most solar air conditioning is a normal efficient air conditioner powered by photovoltaic electricity.","Solar-assisted models use a panel to support the compressor circuit, with grid power making up the difference.","Solar thermal cooling uses heat to drive absorption cycles, common in larger installations.","Insulation, shading and efficient equipment reduce the array size needed for comfort."]),
("how-do-solar-water-heaters-work","How Do Solar Water Heaters Work?","solar-appliances","water-heaters","Collectors, storage tanks and backup heating for domestic hot water.",["Collectors on the roof absorb sunlight and transfer heat to water or a heat-transfer fluid.","An insulated tank stores hot water for morning and evening use.","Freeze protection, overheating control and backup heating are designed for the local climate.","System type, flat plate or evacuated tube, should match climate, roof space and hot water demand."]),
("how-do-solar-refrigerators-work","How Do Solar Refrigerators Work?","solar-appliances","refrigerators","Efficient DC fridges, insulation and battery sizing for off-grid cold storage.",["Solar refrigerators are usually highly insulated, efficient units designed to sip power.","Some run directly on DC from batteries, avoiding inverter losses.","Daily energy use depends on ambient temperature, door openings and thermostat setting.","Chest-style designs lose less cold air when opened than upright models."]),
("solar-water-pumps-explained","Solar Water Pumps Explained","solar-appliances","water-pumps","Pumping water with sunlight for wells, livestock and irrigation.",["A solar pump system matches panel output to a DC pump, often without batteries.","Water is stored in a tank instead of storing electricity, which simplifies the system.","Pump choice depends on total head, required flow and pipe friction losses.","Controllers can protect against dry running and match pump speed to available sunlight."]),
# Solar Technology (6)
("what-are-solar-roof-tiles","What Are Solar Roof Tiles?","solar-technology","solar-roof-tiles","Shingles that generate power: design, installation and trade-offs versus panels.",["Solar roof tiles integrate photovoltaic cells into roofing material that replaces conventional shingles.","They suit new roofs and design-sensitive projects where a flush look matters.","Cost structure, repairability and output per area differ from rack-mounted panels.","Roofing and electrical work must be coordinated, ideally by one accountable installer."]),
("what-are-bifacial-solar-panels","What Are Bifacial Solar Panels?","solar-technology","bifacial-panels","Modules that collect light from both sides, and where the extra gain appears.",["Bifacial modules use cells and transparent backsheets or glass so the rear side also generates.","Rear gain depends on ground reflectivity, mounting height and row spacing.","They are common in ground-mounted and utility projects and increasingly on flat roofs.","Design tools model rear-side irradiance rather than guessing a fixed bonus."]),
("what-is-perovskite-solar-technology","What Is Perovskite Solar Technology?","solar-technology","perovskite","A crystal family with rapid lab progress, and the durability questions still being solved.",["Perovskites are a family of materials with a particular crystal structure that absorbs light strongly in thin layers.","Laboratory efficiencies have risen quickly, and tandem designs pair perovskite with silicon.","Stability under heat, moisture and light is the central challenge for commercial lifetimes.","Manufacturing at scale and lead-content management are active research and industry topics."]),
("transparent-solar-and-solar-windows","Transparent Solar and Solar Windows","solar-technology","transparent-solar","Glass that generates power while letting light through, and its realistic role.",["Transparent photovoltaics absorb selected wavelengths while passing visible light.","Trade-offs are fundamental: more transparency generally means less power per area.","Building facades offer huge area, so even modest efficiency could matter at city scale.","Products range from semi-transparent building glass to research-stage fully clear cells."]),
("solar-trackers-explained","Solar Trackers Explained","solar-technology","solar-trackers","Mounts that follow the sun, single-axis and dual-axis, and when they pay off.",["Trackers rotate panels to face the sun more directly through the day.","Single-axis trackers dominate utility projects; dual-axis designs serve smaller or specialized systems.","Moving parts add maintenance and wind-stow requirements that fixed mounts avoid.","Gain depends on latitude, diffuse light share and land constraints."]),
("space-based-solar-power-explained","Space-Based Solar Power Explained","solar-technology","space-solar","Collecting sunlight in orbit and beaming energy to Earth: concept, status and hurdles.",["Orbital collectors would see sunlight almost continuously, free of weather and night.","Energy would be transmitted to ground receivers as microwaves or laser light.","Launch cost, assembly in orbit, transmission efficiency and regulation are major hurdles.","Demonstrations so far are small experiments, not commercial power plants."]),
# Renewable Energy (4)
("solar-vs-wind-energy","Solar vs Wind Energy","renewable-energy","wind","A balanced comparison of two variable renewables and why grids use both.",["Solar follows a daily cycle; wind varies with weather systems and season, often complementing solar.","Land use, wildlife considerations and community impact differ by site.","Costs depend on resource quality at the specific location, not global averages.","Hybrid portfolios with storage smooth the combined output for the grid."]),
("hybrid-solar-and-storage-systems","Hybrid Solar and Storage Systems","renewable-energy","hybrid-systems","Combining panels, batteries and sometimes a generator into one managed system.",["A hybrid system coordinates multiple sources through one inverter or energy manager.","Priorities can favor self-consumption, backup reserve or tariff savings, depending on settings.","Correct configuration matters as much as hardware; settings should match the owner's goals.","Grid rules for export and interconnection still apply and vary by utility."]),
("microgrids-explained","Microgrids Explained","renewable-energy","microgrids","Local power networks that can run connected to the grid or island on their own.",["A microgrid serves a defined area such as a campus, hospital or neighborhood.","Controllers balance generation, storage and loads, and can island during grid outages.","Solar plus storage is a common microgrid core, sometimes with other generators.","Ownership, regulation and cost sharing decide whether projects proceed."]),
("geothermal-energy-basics","Geothermal Energy Basics","renewable-energy","geothermal","Heat from the Earth for electricity and buildings, and how it pairs with solar.",["Geothermal plants use underground heat to make steam or drive a binary cycle.","Ground-source heat pumps use stable shallow ground temperatures to heat and cool buildings efficiently.","Geothermal provides steady output that complements variable solar and wind.","Resource quality is location-specific and exploration carries upfront risk."]),
# Solar Guides (6)
("how-much-do-solar-panels-cost-in-the-usa","How Much Do Solar Panels Cost in the USA?","solar-guides","installation-costs","The factors that set a US solar price, and how to verify current figures with official sources.",["Installed price depends on system size, equipment tier, roof complexity, labor, permitting and interconnection.","Quotes should itemize equipment, labor, warranties and any financing fees separately.","Incentives change over time and by state, so verify current rules with official sources before signing.","Compare cost per watt and total cost across at least three written quotes for the same scope."]),
("how-to-choose-a-solar-installer","How to Choose a Solar Installer","solar-guides","buying-guides","Licensing, references, contract terms and red flags when hiring an installer.",["Verify licensing, insurance and any required state or local registrations before signing.","Ask who performs the work, who handles permits and interconnection, and who services warranties.","Read production estimates and their assumptions; guaranteed production should be written, not verbal.","Pressure tactics and vague contracts are reasons to walk away."]),
("solar-financing-options-explained","Solar Financing Options Explained","solar-guides","financing","Cash purchase, loans, leases and power purchase agreements, compared neutrally.",["Ownership models differ in who owns the system, who claims incentives and who maintains it.","Loan comparisons should include interest, fees, term and total cost, not just monthly payment.","Leases and PPAs can transfer at home sale, but terms vary and buyers may scrutinize them.","Tax treatment depends on current law and personal circumstances; confirm with official sources and a tax professional."]),
("how-solar-incentives-work","How Solar Incentives Work","solar-guides","solar-incentives","Federal, state and utility programs: types, eligibility and how to verify what is current.",["Incentives can include tax credits, rebates, performance payments and net metering rules.","Programs have eligibility rules, caps and deadlines that change; always check the official source.","State and utility programs differ widely, so a national article cannot state your exact benefit.","Keep documentation: contracts, invoices, permission to operate and program confirmations."]),
("how-solar-savings-are-calculated","How Solar Savings Are Calculated","solar-guides","savings","Production, self-consumption, export rates and payback math, with assumptions exposed.",["Savings come from electricity you no longer buy plus any credit for exported energy.","Export compensation rules, such as net metering variants, strongly affect the result.","Payback divides net installed cost by annual savings, but savings change with rates and usage.","Honest estimates state assumptions for production, rate escalation and equipment replacement."]),
("solar-panel-maintenance-guide","Solar Panel Maintenance Guide","solar-guides","maintenance","Monitoring, cleaning, inspections and safe troubleshooting for owners.",["Monitoring data is the first maintenance tool: a sudden drop signals a fault worth investigating.","Rain cleans many arrays; manual cleaning is needed where dust, pollen or bird fouling builds up.","Never walk on panels, and leave electrical work to qualified professionals.","Periodic checks of mounts, wiring and roof penetrations prevent small issues becoming leaks."]),
# Did You Know (5)
("amazing-solar-energy-facts","Amazing Solar Energy Facts","did-you-know","solar-facts","Checkable facts about sunlight, panels and solar history, without exaggeration.",["Sunlight reaching Earth carries far more energy than human civilization uses, though capturing it is the engineering challenge.","Photovoltaic effect was observed in the nineteenth century, long before practical solar cells.","Panels on spacecraft have powered missions for decades where refueling is impossible.","Solar output follows the sun's path, which is why orientation and season shape production."]),
("how-does-solar-energy-power-spacecraft","How Does Solar Energy Power Spacecraft?","did-you-know","solar-in-space","Solar arrays in orbit and on planetary surfaces, from stations to rovers.",["Spacecraft arrays use high-efficiency cells tuned for the space sunlight spectrum.","Batteries carry spacecraft through eclipse periods in orbit and night on planetary surfaces.","Dust, radiation and temperature extremes degrade arrays over a mission.","Far from the sun, sunlight weakens with distance, so outer-planet missions often use other power sources."]),
("solar-myths-vs-facts","Solar Myths vs Facts","did-you-know","myths-vs-facts","Common claims about panels, weather and savings, checked one by one.",["Panels need light, not heat; hot cells actually lose some efficiency.","Cloudy days reduce output but rarely to zero during daylight.","A standard grid-tied system does not power a home in an outage without backup equipment.","Savings depend on rates and usage, so universal payback claims should be treated with caution."]),
("unusual-applications-of-solar-energy","Unusual Applications of Solar Energy","did-you-know","unusual-applications","Solar canals, roads, clothing and other unexpected places panels appear.",["Panels over irrigation canals generate power while shading water.","Solar canopies turn parking lots into power plants that also shade cars.","Wearable and fabric-integrated cells power small sensors and devices.","Each application trades efficiency, durability and cost differently."]),
("discoveries-that-changed-solar-energy","Discoveries That Changed Solar Energy","did-you-know","discoveries","Key scientific steps from the photovoltaic effect to modern high-efficiency cells.",["Early experiments showed light could produce electrical effects in certain materials.","Mid-twentieth-century silicon cells made practical photovoltaic power possible.","New materials and cell architectures keep raising efficiency and lowering material use.","Manufacturing advances matter as much as laboratory records for real-world cost."]),
]
assert len(ARTICLES)==50, len(ARTICLES)

# Daily programme articles (Day 1, 2026-12-30 onward): tuples + rich content
try:
    from daily_articles import DAILY_ARTICLES, RICH_ARTICLES
except ImportError:
    DAILY_ARTICLES, RICH_ARTICLES = [], {}
ARTICLES = ARTICLES + DAILY_ARTICLES

GLOSSARY = [
("Photovoltaic (PV)","Technology that converts light directly into electricity using semiconductor materials."),
("Solar cell","The basic unit that converts sunlight into direct current electricity."),
("Solar module","A panel made of connected solar cells sealed behind glass."),
("Array","A group of solar modules wired together as one generating unit."),
("Inverter","Equipment that converts direct current from panels or batteries into alternating current."),
("String inverter","An inverter serving one or more strings of modules centrally."),
("Microinverter","A small inverter mounted at each module, converting power at the panel."),
("Power optimizer","Module-level electronics that maximize each panel's output before a central inverter."),
("Charge controller","Device that regulates charging from panels into a battery."),
("MPPT","Maximum power point tracking, electronics that keep panels at their most productive voltage and current."),
("PWM controller","A simpler charge controller type that pulses current to regulate battery charging."),
("Kilowatt (kW)","A unit of power; solar system size is usually stated in kilowatts."),
("Kilowatt-hour (kWh)","A unit of energy, equal to one kilowatt sustained for one hour."),
("Watt-peak","A module's rated output under standard laboratory test conditions."),
("Irradiance","The power of sunlight falling on a surface, often in watts per square meter."),
("Insolation","Solar energy received over a period, such as kilowatt-hours per square meter per day."),
("Peak sun hours","Equivalent hours of full-strength sunlight per day at a location."),
("Capacity factor","Actual energy produced over a period divided by the maximum possible at full power."),
("Net metering","A billing arrangement crediting exported solar energy against imported energy, under rules that vary by state and utility."),
("Feed-in tariff","A program paying a set rate for solar energy exported to the grid."),
("Interconnection","The approved connection of a solar system to the utility grid."),
("Permission to operate","Utility approval to switch on a grid-connected system."),
("Anti-islanding","Safety behavior that shuts a grid-tied inverter down during an outage."),
("Hybrid inverter","An inverter that manages panels, batteries and grid connection together."),
("Depth of discharge","The share of a battery's capacity that is used before recharging."),
("State of charge","How full a battery is at a given moment, as a percentage."),
("Cycle life","The number of charge and discharge cycles a battery can deliver before capacity fades to a stated level."),
("LiFePO4","Lithium iron phosphate, a stable lithium-ion battery chemistry common in home storage."),
("Lead-acid battery","An older rechargeable chemistry still used in some off-grid systems."),
("Flow battery","A battery storing energy in liquid electrolytes held in external tanks."),
("Bifacial module","A panel that generates from light hitting both front and rear surfaces."),
("Perovskite","A family of crystal materials used in emerging high-efficiency solar cells."),
("Thin-film solar","Photovoltaic layers deposited thinly on glass, metal or flexible backing."),
("Solar tracker","A mount that rotates panels to follow the sun."),
("Azimuth","The compass direction a panel faces."),
("Tilt angle","The angle of a panel relative to horizontal."),
("Shading loss","Production lost when objects block sunlight from panels."),
("Soiling","Dust, pollen or dirt buildup that reduces panel output."),
("Degradation","The gradual decline of panel output over years of service."),
("Balance of system","All system parts besides modules, such as mounts, wiring and inverters."),
("Racking","The mounting structure that holds panels on a roof or ground."),
("Ground mount","A solar array installed on a structure at ground level."),
("Microgrid","A local power network that can operate connected to or islanded from the main grid."),
("Off-grid","Not connected to the utility electricity grid."),
("Grid-tied","Connected to the utility grid, exporting surplus energy when allowed."),
("Self-consumption","Using solar energy on site rather than exporting it."),
("Payback period","Time for cumulative savings to equal the net cost of a system."),
("Levelized cost of energy","Average cost per unit of energy over a system's lifetime, including capital and operating costs."),
("Solar thermal","Using sunlight as heat, for water heating or industrial processes."),
("Concentrated solar power","Mirrors focusing sunlight to make heat that drives a turbine."),
]

STATES = [
("california","California","Strong sun in much of the state, high electricity prices in many service areas, and export compensation rules that have shifted toward time-based value. Verify current net billing rules with the California Public Utilities Commission and your utility before sizing a system."),
("texas","Texas","Abundant sun and a competitive retail electricity market in many areas, which means solar buyback plans differ by provider. Compare plan terms carefully and confirm interconnection requirements with your transmission and distribution utility."),
("florida","Florida","Good solar resource with hurricane-season engineering requirements for roof attachments and wind ratings. Confirm current net metering policy and building code requirements with state and local authorities."),
("arizona","Arizona","Excellent desert solar resource, very hot summers that affect panel temperature and cooling loads, and utility export rates that vary. Check current programs with the Arizona Corporation Commission and your utility."),
("new-york","New York","Moderate solar resource, strong state program activity historically, and value-of-distributed-energy compensation concepts. Verify current incentives through NYSERDA and utility filings."),
("nevada","Nevada","High desert sun, extreme summer heat, and net metering rules that have changed over time. Confirm the current tariff and any program caps with the Public Utilities Commission of Nevada."),
("colorado","Colorado","High elevation sun, snow considerations for tilt and roof loading, and utility programs that differ by provider. Check current offerings with the Colorado Public Utilities Commission and your utility."),
("new-jersey","New Jersey","Moderate sun, dense housing, and a long history of solar incentive programs that evolve. Verify current program status with the New Jersey Board of Public Utilities."),
]

REFERENCES = [
("U.S. Department of Energy, Solar Energy Technologies Office","https://www.energy.gov/eere/solar/solar-energy-technologies-office"),
("National Renewable Energy Laboratory (NREL)","https://www.nrel.gov/"),
("U.S. Energy Information Administration (EIA)","https://www.eia.gov/"),
("ENERGY STAR","https://www.energystar.gov/"),
("Internal Revenue Service (IRS)","https://www.irs.gov/"),
("U.S. Environmental Protection Agency (EPA)","https://www.epa.gov/"),
]

ICONS = {
"sun":'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
"battery":'<rect x="2" y="8" width="17" height="8" rx="2"/><path d="M22 11v2M6 11v2M10 11v2M14 11v2"/>',
"car":'<path d="M4 16l1.5-6A2 2 0 0 1 7.4 8.5h9.2a2 2 0 0 1 1.9 1.5L20 16"/><rect x="3" y="16" width="18" height="4" rx="1"/><circle cx="7" cy="20" r="1.6"/><circle cx="17" cy="20" r="1.6"/>',
"gadget":'<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
"home":'<path d="M3 11l9-8 9 8"/><path d="M5 10v10h14V10"/>',
"chip":'<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
"leaf":'<path d="M5 19C5 10 12 4 20 4c0 9-5 15-13 15"/><path d="M5 19c3-6 7-9 11-11"/>',
"guide":'<path d="M4 19V5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19a2 2 0 0 0 2 2h13"/>',
"spark":'<path d="M12 2l2.2 6.6L21 11l-6.8 2.4L12 20l-2.2-6.6L3 11l6.8-2.4z"/>',
"search":'<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/>',
"calc":'<rect x="5" y="2" width="14" height="20" rx="2"/><path d="M8 6h8M8 11h.01M12 11h.01M16 11h.01M8 15h.01M12 15h.01M16 15h.01"/>',
}
def icon(name, size=24):
    return f'<svg class="ic" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS.get(name,ICONS["sun"])}</svg>'

LOGO = '''<svg class="logo-mark" viewBox="0 0 48 48" role="img" aria-label="Solar Discovery logo"><circle cx="24" cy="20" r="9" fill="#E8B84A"/><g stroke="#63A66B" stroke-width="3" stroke-linecap="round"><path d="M24 4v5M8 20h5M35 20h5M12.7 8.7l3.5 3.5M35.3 8.7l-3.5 3.5"/></g><path d="M8 40l6-9h20l6 9z" fill="#123D32"/><path d="M14 40l4.5-9M24 31v9M34 40l-4.5-9M10.5 35.5h27" stroke="#FAFAF6" stroke-width="1.6" fill="none"/></svg>'''
FAVICON = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="10" fill="#123D32"/><circle cx="24" cy="19" r="8" fill="#E8B84A"/><path d="M9 39l6-8h18l6 8z" fill="#63A66B"/></svg>'''

CSS = """
:root{--green:#123D32;--accent:#63A66B;--bg:#FAFAF6;--text:#202722;--gold:#E8B84A;--grey:#EEF1ED;--surface:#fff;--muted:#5b665e;--border:#dde4dc;--shadow:0 10px 30px rgba(18,61,50,.10)}
[data-theme=dark]{--bg:#101613;--text:#eef3ee;--grey:#1b2420;--surface:#17201b;--muted:#a9b6ac;--border:#2a382f;--shadow:0 10px 30px rgba(0,0,0,.35)}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--text);font-family:Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;line-height:1.65;font-size:17px}
h1,h2,h3,h4{font-family:Manrope,Inter,system-ui,sans-serif;line-height:1.2;color:var(--text);margin:.2em 0 .5em}
h1{font-size:clamp(2rem,5vw,3.4rem);letter-spacing:-.02em}h2{font-size:clamp(1.5rem,3vw,2.2rem)}h3{font-size:1.2rem}
a{color:var(--green);text-decoration:none}[data-theme=dark] a{color:#9fd0a8}a:hover{text-decoration:underline}
.wrap{max-width:1240px;margin:0 auto;padding:0 20px}.narrow{max-width:820px}
.eyebrow{text-transform:uppercase;letter-spacing:.14em;font-size:.78rem;font-weight:700;color:var(--accent)}
.lede{font-size:1.18rem;color:var(--muted);max-width:46em}.serif{font-family:Lora,Georgia,serif;font-style:italic}
header.site{position:sticky;top:0;z-index:60;background:var(--bg);border-bottom:1px solid var(--border)}
.bar{display:flex;align-items:center;gap:18px;padding:12px 0}
.brand{display:flex;align-items:center;gap:10px;font-family:Manrope,system-ui,sans-serif;font-weight:800;font-size:1.25rem;color:var(--text)}
.brand:hover{text-decoration:none}.logo-mark{width:42px;height:42px;flex:none}.brand small{display:block;font-size:.66rem;font-weight:600;color:var(--muted);letter-spacing:.06em;text-transform:uppercase}
nav.main{margin-left:auto}nav.main ul{display:flex;gap:4px;list-style:none;margin:0;padding:0;align-items:center}
nav.main>ul>li{position:relative}nav.main a.top{display:block;padding:9px 10px;font-weight:600;font-size:.94rem;color:var(--text);border-radius:8px}
nav.main a.top:hover{background:var(--grey);text-decoration:none}
.drop{position:absolute;left:0;top:100%;min-width:250px;background:var(--surface);border:1px solid var(--border);border-radius:14px;box-shadow:var(--shadow);padding:10px;display:none}
nav.main li:hover .drop,nav.main li:focus-within .drop{display:block}
.drop a{display:block;padding:7px 10px;border-radius:8px;color:var(--text);font-size:.93rem}.drop a:hover{background:var(--grey);text-decoration:none}
.icon-btn{background:var(--grey);border:1px solid var(--border);color:var(--text);border-radius:10px;width:42px;height:42px;display:inline-flex;align-items:center;justify-content:center;cursor:pointer;font-size:1rem}
.burger{display:none}
.hero{background:linear-gradient(135deg,var(--green) 0%,#1c5a47 55%,#2e7d5b 100%);color:#FAFAF6;border-radius:0 0 28px 28px;overflow:hidden;position:relative}
.hero .wrap{padding:72px 20px 64px;position:relative;z-index:2}.hero h1{color:#fff;max-width:14em}.hero .lede{color:#dfeee2}
.hero .sun{position:absolute;right:-70px;top:-70px;width:380px;height:380px;border-radius:50%;background:radial-gradient(circle,#E8B84A 0 32%,rgba(232,184,74,.35) 55%,transparent 72%)}
.hero .panels{position:absolute;right:4%;bottom:0;width:min(430px,60vw);opacity:.9}
.btn{display:inline-block;background:var(--gold);color:#202722;font-weight:700;padding:13px 24px;border-radius:999px;border:0;cursor:pointer;font-size:1rem}
.btn:hover{text-decoration:none;filter:brightness(1.05)}.btn.ghost{background:transparent;color:#fff;border:2px solid rgba(255,255,255,.7)}
.btn.green{background:var(--green);color:#fff}
.hero-search{display:flex;gap:8px;max-width:560px;margin-top:26px;background:var(--surface);padding:6px;border-radius:999px}
.hero-search input{flex:1;border:0;background:transparent;padding:10px 14px;font-size:1rem;color:var(--text);min-width:0}
section.block{padding:52px 0 8px}.sec-head{display:flex;justify-content:space-between;align-items:end;gap:16px;flex-wrap:wrap}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:20px;margin:22px 0}
.card{background:var(--surface);border:1px solid var(--border);border-radius:18px;padding:22px;box-shadow:var(--shadow);transition:transform .25s ease}
.card:hover{transform:translateY(-4px)}.card h3 a{color:var(--text)}
.visual{height:150px;border-radius:14px;margin:-6px -6px 16px;display:flex;align-items:center;justify-content:center;color:#fff;position:relative;overflow:hidden}
.visual .ic{width:64px;height:64px;position:relative;z-index:2}
.visual:after{content:"";position:absolute;inset:auto -30px -70px auto;width:190px;height:190px;border-radius:50%;background:rgba(232,184,74,.5)}
.photo-visual{background:linear-gradient(135deg,#123D32,#63A66B)}
.visual img,.card-img{width:100%;height:100%;object-fit:cover;display:block;aspect-ratio:16/9}
.photo-visual:after{display:none}
.card:hover .visual img{transform:scale(1.05)}
.visual img{transition:transform .45s ease}
.hero-img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero-shade{position:absolute;inset:0;background:linear-gradient(100deg,rgba(10,38,30,.88) 0%,rgba(18,61,50,.72) 52%,rgba(18,61,50,.28) 100%)}
.fact .visual{margin:-6px -6px 16px}
@media(prefers-reduced-motion:reduce){.visual img{transition:none}.card:hover .visual img{transform:none}}
.v0{background:linear-gradient(135deg,#123D32,#63A66B)}.v1{background:linear-gradient(135deg,#1c5a47,#E8B84A)}.v2{background:linear-gradient(135deg,#0e2f27,#3f8f6b)}.v3{background:linear-gradient(135deg,#2e7d5b,#123D32)}
.meta{font-size:.85rem;color:var(--muted)}.tag{display:inline-block;background:var(--grey);color:var(--green);border-radius:999px;padding:3px 11px;font-size:.78rem;font-weight:700}
[data-theme=dark] .tag{color:#9fd0a8}
.chips{display:flex;flex-wrap:wrap;gap:9px;margin:16px 0}.chip{background:var(--surface);border:1px solid var(--border);border-radius:999px;padding:8px 15px;font-weight:600;color:var(--text)}
.chip:hover{border-color:var(--accent);text-decoration:none}
.crumbs{font-size:.88rem;color:var(--muted);padding:18px 0 0}.crumbs a{color:var(--muted)}
.ad-slot{border:1.5px dashed var(--border);border-radius:14px;min-height:110px;display:flex;align-items:center;justify-content:center;color:var(--muted);font-size:.82rem;letter-spacing:.08em;text-transform:uppercase;margin:30px 0;background:var(--grey)}
.newsletter{background:var(--green);color:#eaf4ec;border-radius:22px;padding:36px;margin:44px 0}.newsletter h2{color:#fff}
.newsletter form{display:flex;gap:10px;flex-wrap:wrap;margin-top:16px}.newsletter input[type=email]{flex:1;min-width:230px;padding:13px 16px;border-radius:999px;border:0;font-size:1rem}
footer.site{background:var(--green);color:#d9e8dc;margin-top:64px;padding:54px 0 30px}footer.site a{color:#d9e8dc}
.foot-grid{display:grid;grid-template-columns:1.4fr 1fr 1fr 1fr;gap:30px}footer.site h3{color:#fff;font-size:1rem}
footer.site ul{list-style:none;padding:0;margin:0}footer.site li{margin:7px 0}
.article-layout{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:42px;align-items:start}
aside.side{position:sticky;top:92px}.toc{background:var(--surface);border:1px solid var(--border);border-radius:16px;padding:18px}
.toc ul{list-style:none;padding:0;margin:0}.toc li{margin:8px 0}.toc a{color:var(--text);font-size:.94rem}
.prose p{margin:0 0 1.05em}.prose h2{margin-top:1.5em}.prose table{width:100%;border-collapse:collapse;margin:20px 0;background:var(--surface)}
.prose th,.prose td{border:1px solid var(--border);padding:11px 13px;text-align:left;vertical-align:top}.prose th{background:var(--grey)}
.callout{background:var(--grey);border-left:5px solid var(--gold);border-radius:12px;padding:18px 20px;margin:24px 0}
.two{display:grid;grid-template-columns:1fr 1fr;gap:20px}.prevnext{display:flex;justify-content:space-between;gap:16px;margin:34px 0;flex-wrap:wrap}
#progress{position:fixed;top:0;left:0;height:4px;background:var(--gold);width:0;z-index:80}
#toTop{position:fixed;right:18px;bottom:18px;z-index:70;display:none}
.search-overlay{position:fixed;inset:0;background:rgba(10,25,20,.72);z-index:90;display:none;align-items:flex-start;justify-content:center;padding:8vh 16px}
.search-overlay.open{display:flex}.search-box{background:var(--surface);border-radius:20px;max-width:640px;width:100%;padding:24px;box-shadow:var(--shadow)}
.search-box input{width:100%;padding:14px 16px;font-size:1.1rem;border:1px solid var(--border);border-radius:12px;background:var(--bg);color:var(--text)}
.search-results{margin-top:14px;max-height:46vh;overflow:auto}.search-results a{display:block;padding:11px 12px;border-radius:10px;color:var(--text)}
.search-results a:hover,.search-results a:focus{background:var(--grey);text-decoration:none}
.mobile-nav{display:none;border-top:1px solid var(--border);padding:10px 0 18px}.mobile-nav.open{display:block}
.mobile-nav details{border-bottom:1px solid var(--border);padding:8px 0}.mobile-nav summary{font-weight:700;cursor:pointer;padding:6px 0}
.mobile-nav a{display:block;padding:6px 10px;color:var(--text)}
form.calc{background:var(--surface);border:1px solid var(--border);border-radius:18px;padding:26px;box-shadow:var(--shadow)}
form.calc label{display:block;font-weight:600;margin:14px 0 5px}form.calc input,form.calc select{width:100%;padding:12px;border:1px solid var(--border);border-radius:10px;background:var(--bg);color:var(--text);font-size:1rem}
.result{background:var(--grey);border-radius:14px;padding:20px;margin-top:20px}.result strong{font-size:1.25rem}
.reveal{opacity:0;transform:translateY(16px);transition:opacity .6s ease,transform .6s ease}.reveal.in{opacity:1;transform:none}
.fact{background:linear-gradient(135deg,var(--green),#2e7d5b);color:#eef6ef;border:0}.fact h3{color:#fff}.fact .tag{background:rgba(255,255,255,.16);color:#fff}
.skip{position:absolute;left:-9999px}.skip:focus{left:12px;top:12px;background:var(--gold);padding:10px;z-index:99}
:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
@media(max-width:1080px){nav.main{display:none}.burger{display:inline-flex;margin-left:auto}}
@media(max-width:820px){.article-layout{grid-template-columns:1fr}aside.side{position:static}.foot-grid{grid-template-columns:1fr 1fr}.two{grid-template-columns:1fr}.hero .wrap{padding:48px 20px 44px}}
@media(max-width:480px){.foot-grid{grid-template-columns:1fr}.brand small{display:none}body{font-size:16px}}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}.reveal{opacity:1;transform:none}}

/* Collapsible Table of Contents (Human-First prompt section 13) */
html{scroll-padding-top:100px}
.prose h2[id],.prose h3[id]{scroll-margin-top:100px}
.toc-details>summary{display:flex;align-items:center;justify-content:space-between;gap:12px;cursor:pointer;list-style:none;font-weight:700;font-family:Manrope,Inter,system-ui,sans-serif;padding:4px 0;min-height:44px}
.toc-details>summary::-webkit-details-marker{display:none}
.toc-details>summary:focus-visible{outline:3px solid var(--gold);outline-offset:2px;border-radius:6px}
.toc-arrow{flex:none;width:10px;height:10px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(45deg);transition:transform .2s ease;margin-right:4px}
.toc-details[open] .toc-arrow{transform:rotate(225deg)}
.toc-details nav ul{list-style:none;margin:8px 0 0;padding:0}
.toc-details nav li{margin:8px 0}
.toc-details nav ul ul{margin:4px 0 8px 16px}
.toc-details nav ul ul li{margin:5px 0}
.toc-details nav a{color:var(--text);font-size:.94rem}
@media(prefers-reduced-motion:reduce){.toc-arrow{transition:none}}
/* FAQ accordion (Human-First prompt, FAQ correction) */
.faq-item{border:1px solid var(--border);border-radius:14px;margin:10px 0;background:var(--surface)}
.faq-item>summary{display:flex;align-items:center;justify-content:space-between;gap:12px;cursor:pointer;list-style:none;font-weight:700;padding:14px 16px;min-height:44px}
.faq-item>summary::-webkit-details-marker{display:none}
.faq-item>summary:focus-visible{outline:3px solid var(--gold);outline-offset:2px;border-radius:14px}
.faq-icon{flex:none;position:relative;width:16px;height:16px}
.faq-icon::before,.faq-icon::after{content:"";position:absolute;background:currentColor;left:50%;top:50%}
.faq-icon::before{width:16px;height:2px;transform:translate(-50%,-50%)}
.faq-icon::after{width:2px;height:16px;transform:translate(-50%,-50%);transition:transform .2s ease}
.faq-item[open] .faq-icon::after{transform:translate(-50%,-50%) rotate(90deg)}
.faq-answer{padding:0 16px 14px}
.photo-credit{font-size:.85rem;color:var(--muted);margin:6px 0 0}
@media(prefers-reduced-motion:reduce){.faq-icon::after{transition:none}}
"""

JS = """
(function(){
var root=document.documentElement;
try{var t=localStorage.getItem('sd-theme');if(t)root.setAttribute('data-theme',t);}catch(e){}
var tb=document.getElementById('themeBtn');
if(tb)tb.addEventListener('click',function(){var n=root.getAttribute('data-theme')==='dark'?'light':'dark';root.setAttribute('data-theme',n);try{localStorage.setItem('sd-theme',n)}catch(e){}});
var burger=document.getElementById('burger'),mnav=document.getElementById('mobileNav');
if(burger)burger.addEventListener('click',function(){var open=mnav.classList.toggle('open');burger.setAttribute('aria-expanded',open);});
var overlay=document.getElementById('searchOverlay'),sInput=document.getElementById('overlaySearch'),sRes=document.getElementById('overlayResults'),index=null,lastFocus=null;
function loadIndex(){if(index)return Promise.resolve(index);return fetch('/assets/search-index.json').then(function(r){return r.json()}).then(function(d){index=d;return d;}).catch(function(){index=[];return index;});}
function renderResults(el,q){q=q.trim().toLowerCase();if(!q){el.innerHTML='';return;}
 loadIndex().then(function(d){var hits=d.filter(function(x){return (x.title+' '+x.category+' '+x.desc+' '+x.keywords).toLowerCase().indexOf(q)>-1;}).slice(0,10);
 el.innerHTML=hits.length?hits.map(function(x){return '<a href="'+x.url+'"><strong>'+x.title+'</strong><br><span class="meta">'+x.category+'</span></a>';}).join(''):'<p class="meta">No results for that search. Try a broader term such as battery, panels or charging.</p>';});}
function openSearch(){lastFocus=document.activeElement;overlay.classList.add('open');sInput.focus();}
function closeSearch(){overlay.classList.remove('open');if(lastFocus)lastFocus.focus();}
var so=document.getElementById('searchBtn');if(so)so.addEventListener('click',openSearch);
var sc=document.getElementById('searchClose');if(sc)sc.addEventListener('click',closeSearch);
if(overlay)overlay.addEventListener('click',function(e){if(e.target===overlay)closeSearch();});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&overlay&&overlay.classList.contains('open'))closeSearch();});
if(sInput)sInput.addEventListener('input',function(){renderResults(sRes,sInput.value);});
var pageSearch=document.getElementById('pageSearch'),pageRes=document.getElementById('pageResults');
if(pageSearch){var q=new URLSearchParams(location.search).get('q')||'';pageSearch.value=q;renderResults(pageRes,q);
 pageSearch.addEventListener('input',function(){renderResults(pageRes,pageSearch.value);});}
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{threshold:.08});
 document.querySelectorAll('.reveal').forEach(function(el){io.observe(el);});}
else{document.querySelectorAll('.reveal').forEach(function(el){el.classList.add('in');});}
var bar=document.getElementById('progress'),toTop=document.getElementById('toTop');
window.addEventListener('scroll',function(){var h=document.documentElement;var max=h.scrollHeight-h.clientHeight;
 if(bar)bar.style.width=(max>0?(h.scrollTop/max*100):0)+'%';
 if(toTop)toTop.style.display=h.scrollTop>700?'inline-flex':'none';},{passive:true});
if(toTop)toTop.addEventListener('click',function(){window.scrollTo({top:0,behavior:'smooth'});});
var yr=document.getElementById('year');if(yr)yr.textContent=new Date().getFullYear();
document.querySelectorAll('[data-copy]').forEach(function(b){b.addEventListener('click',function(){
 if(navigator.clipboard)navigator.clipboard.writeText(location.href).then(function(){b.textContent='Link copied';});});});
document.querySelectorAll('form[data-demo]').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();
 var n=f.querySelector('.form-note');if(n)n.textContent='This form is not connected yet, so nothing was sent. See the contact page for status.';});});
})();
"""

CALC_JS = """
function num(id){var v=parseFloat(document.getElementById(id).value);return isNaN(v)?null:v;}
function money(v){return '$'+v.toLocaleString('en-US',{maximumFractionDigits:0});}
function show(id,html){document.getElementById(id).innerHTML=html;}
function savingsCalc(e){e.preventDefault();var bill=num('bill'),rate=num('rate'),size=num('size'),prod=num('prod'),cost=num('cost'),batt=num('batt')||0;
 if([bill,rate,size,prod,cost].some(function(v){return v===null||v<0})||rate===0){show('savingsResult','<p>Please enter valid positive numbers in every required field.</p>');return;}
 var annualKwh=size*prod,usageKwh=bill*12/rate,offset=Math.min(annualKwh,usageKwh),annualSave=offset*rate,total=cost+batt;
 var payback=annualSave>0?total/annualSave:null;
 show('savingsResult','<p>Estimated annual production: <strong>'+Math.round(annualKwh).toLocaleString()+' kWh</strong></p><p>Estimated bill offset: <strong>'+Math.round(offset/usageKwh*100)+'%</strong> of current usage</p><p>Estimated annual savings: <strong>'+money(annualSave)+'</strong></p><p>Simple payback estimate: <strong>'+(payback?payback.toFixed(1)+' years':'not available')+'</strong></p><p class="meta">Estimate only, based entirely on your inputs. Actual results vary by location, tariff, shading, export rules and equipment. This is not a guarantee of savings.</p>');}
function panelCalc(e){e.preventDefault();var use=num('dailyUse'),watt=num('panelWatt'),sun=num('sunHours'),loss=num('lossPct');
 if([use,watt,sun,loss].some(function(v){return v===null||v<0})||watt===0||sun===0||loss>=100){show('panelResult','<p>Please enter valid numbers, with losses under 100 percent.</p>');return;}
 var perPanel=watt*sun*(1-loss/100)/1000,count=Math.ceil(use/perPanel);
 show('panelResult','<p>Estimated energy per panel per day: <strong>'+perPanel.toFixed(2)+' kWh</strong></p><p>Panels needed for your daily use: <strong>'+count+'</strong> (about '+(count*watt/1000).toFixed(2)+' kW total)</p><p class="meta">Estimate only. Seasonal sun, shading and roof layout change the real number.</p>');}
function batteryCalc(e){e.preventDefault();var load=num('bLoad'),days=num('bDays'),dod=num('bDod'),eff=num('bEff');
 if([load,days,dod,eff].some(function(v){return v===null||v<=0})||dod>100||eff>100){show('batteryResult','<p>Please enter valid positive numbers, with percentages at or under 100.</p>');return;}
 var kwh=load*days/(dod/100)/(eff/100);
 show('batteryResult','<p>Recommended nameplate battery capacity: <strong>'+kwh.toFixed(1)+' kWh</strong></p><p class="meta">Estimate only. Check inverter power ratings and manufacturer limits before buying.</p>');}
function loadCalc(e){e.preventDefault();var total=0,rows=document.querySelectorAll('.load-row'),valid=true;
 rows.forEach(function(r){var w=parseFloat(r.querySelector('.lw').value),h=parseFloat(r.querySelector('.lh').value),q=parseFloat(r.querySelector('.lq').value);
  if([w,h,q].some(function(v){return isNaN(v)||v<0})){valid=false;return;} total+=w*h*q;});
 if(!valid){show('loadResult','<p>Please use valid numbers in every row, or enter 0 for unused rows.</p>');return;}
 show('loadResult','<p>Total daily load: <strong>'+Math.round(total).toLocaleString()+' Wh</strong> ('+(total/1000).toFixed(2)+' kWh per day)</p><p class="meta">Use this figure in the panel count and battery sizer tools.</p>');}
function tiltCalc(e){e.preventDefault();var lat=num('lat');
 if(lat===null||lat<-90||lat>90){show('tiltResult','<p>Please enter a latitude between -90 and 90.</p>');return;}
 var a=Math.abs(lat),hemi=lat>=0?'south':'north';
 show('tiltResult','<p>Year-round starting tilt: <strong>about '+Math.round(a)+' degrees</strong>, facing '+hemi+'.</p><p>Winter-leaning: about '+Math.round(Math.min(a+15,75))+' degrees. Summer-leaning: about '+Math.max(Math.round(a-15),0)+' degrees.</p><p class="meta">A starting point only. Roof pitch, snow, wind load and local code decide the final mounting angle.</p>');}
"""

NAV = [("solar-energy",),("solar-batteries",),("solar-vehicles",),("solar-products",),("solar-technology",),("renewable-energy",),("solar-guides",),("did-you-know",)]
PAGES = []  # (path, title, desc, kind) for sitemap/search
def cat_name(c): return CATS[c][0]
def sub_name(c,s):
    for ss,n,d in CATS[c][4]:
        if ss==s: return n
    return s
def article_date_iso(a): return RICH_ARTICLES.get(a[0],{}).get("iso","2026-12-26")
def article_date(a): return RICH_ARTICLES.get(a[0],{}).get("date",TODAY)
def newest_first(arts):
    order = {a[0]:i for i,a in enumerate(ARTICLES)}
    return sorted(arts, key=lambda a:(article_date_iso(a),order[a[0]]), reverse=True)
def arts_in_cat(c): return newest_first([a for a in ARTICLES if a[2]==c])
def arts_in_sub(c,s): return newest_first([a for a in ARTICLES if a[2]==c and a[3]==s])
def article_photo_html(a, height=None, eager=False):
    rich = RICH_ARTICLES.get(a[0])
    if rich and rich.get("photo"):
        pid, alt = rich["photo"][:2]
        src = pid if pid.startswith("/") else f"https://images.unsplash.com/{pid}?auto=format&fit=crop&w=1200&q=80"
        load = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
        style = f' style="height:{height}px"' if height else ""
        return (f'<div class="visual photo-visual"{style}><img class="card-img" '
                f'src="{src}" '
                f'alt="{esc(alt)}" width="1200" height="675" {load} decoding="async"></div>')
    return visual_photo(pick_photo(a[2], a[3], a[0]),
                        alt=PHOTOS[pick_photo(a[2], a[3], a[0])][1] + " - " + a[1], height=height)
def reading_time(a):
    rich = RICH_ARTICLES.get(a[0])
    if rich:
        text = " ".join(rich.get("intro",[])) + " " + rich.get("conclusion","")
        for h,blocks in rich.get("sections",[]):
            text += " " + h
            for b in blocks:
                if isinstance(b,str): text += " " + b
                elif b[0] in ("ul","ol"): text += " " + " ".join(b[1])
                elif b[0]=="table": text += " " + " ".join(b[1]) + " " + " ".join(c for r in b[2] for c in r)
                else: text += " " + str(b[1])
        text += " " + " ".join(q+" "+ans for q,ans in rich.get("faqs",[]))
        words = len(re.sub(r"<[^>]+>"," ",text).split())
        return max(3, round(words/200))
    words = len((a[4]+" "+" ".join(a[5])).split())*3
    return max(3, round(words/200))

def header():
    items = ['<li><a class="top" href="/">Home</a></li>']
    for (c,) in NAV:
        name,short,desc,ic,subs = CATS[c]
        drop = "".join(f'<a href="/{c}/{s}/">{esc(n)}</a>' for s,n,d in subs)
        items.append(f'<li><a class="top" href="/{c}/" aria-haspopup="true">{esc(short)}</a><div class="drop">{drop}<a href="/{c}/"><strong>View all {esc(name)}</strong></a></div></li>')
    mobile = ['<a href="/"><strong>Home</strong></a>']
    for c in CAT_ORDER:
        name,short,desc,ic,subs = CATS[c]
        links = "".join(f'<a href="/{c}/{s}/">{esc(n)}</a>' for s,n,d in subs)
        mobile.append(f'<details><summary>{esc(name)}</summary><a href="/{c}/">Overview</a>{links}</details>')
    mobile.append('<a href="/calculators/"><strong>Calculators</strong></a><a href="/solar-glossary/"><strong>Solar Glossary</strong></a><a href="/solar-incentives/"><strong>USA State Guides</strong></a><a href="/search/"><strong>Search</strong></a>')
    return f'''<div id="progress" aria-hidden="true"></div>
<header class="site"><div class="wrap bar">
<a class="brand" href="/" aria-label="Solar Discovery home">{LOGO}<span>Solar Discovery<small>{esc(TAGLINE)}</small></span></a>
<nav class="main" aria-label="Main navigation"><ul>{''.join(items)}</ul></nav>
<button class="icon-btn" id="searchBtn" aria-label="Open search">{icon("search",20)}</button>
<button class="icon-btn" id="themeBtn" aria-label="Toggle dark mode">&#9789;</button>
<button class="icon-btn burger" id="burger" aria-label="Open menu" aria-expanded="false" aria-controls="mobileNav">&#9776;</button>
</div><div class="wrap mobile-nav" id="mobileNav" aria-label="Mobile navigation">{''.join(mobile)}</div></header>
<div class="search-overlay" id="searchOverlay" role="dialog" aria-modal="true" aria-label="Site search">
<div class="search-box"><div style="display:flex;justify-content:space-between;align-items:center"><h2 style="margin:0">Search Solar Discovery</h2>
<button class="icon-btn" id="searchClose" aria-label="Close search">&#10005;</button></div>
<label class="meta" for="overlaySearch">Search articles, categories, tools and states</label>
<input id="overlaySearch" type="search" placeholder="Try: battery, perovskite, California" autocomplete="off">
<div class="search-results" id="overlayResults" aria-live="polite"></div></div></div>'''

def footer():
    explore = "".join(f'<li><a href="/{c}/">{esc(CATS[c][0])}</a></li>' for c in CAT_ORDER)
    return f'''<footer class="site"><div class="wrap"><div class="foot-grid">
<div>{LOGO}<h3>Solar Discovery</h3><p>{esc(TAGLINE)}</p><p class="meta" style="color:#b9cec0">An educational publication about solar energy for readers in the United States. Content is general information, not professional advice.</p></div>
<div><h3>Explore</h3><ul>{explore}</ul></div>
<div><h3>Discover</h3><ul>
<li><a href="/calculators/">Solar Calculators</a></li><li><a href="/battery-comparison/">Battery Comparison</a></li>
<li><a href="/product-finder/">Product Finder</a></li><li><a href="/solar-glossary/">Solar Glossary</a></li>
<li><a href="/solar-incentives/">USA State Guides</a></li><li><a href="/myth-vs-fact/">Myth vs Fact</a></li>
<li><a href="/search/">Search</a></li><li><a href="/sitemap/">Sitemap</a></li></ul></div>
<div><h3>Information</h3><ul>
<li><a href="/about/">About</a></li><li><a href="/authors/">Authors</a></li><li><a href="/editorial-policy/">Editorial Policy</a></li>
<li><a href="/corrections-policy/">Corrections Policy</a></li><li><a href="/advertising-disclosure/">Advertising Disclosure</a></li>
<li><a href="/privacy-policy/">Privacy Policy</a></li><li><a href="/cookie-policy/">Cookie Policy</a></li>
<li><a href="/terms/">Terms</a></li><li><a href="/disclaimer/">Disclaimer</a></li><li><a href="/contact/">Contact</a></li></ul></div>
</div><p class="meta" style="color:#b9cec0;margin-top:34px">&copy; <span id="year">{YEAR}</span> Solar Discovery. All rights reserved. Photos: Unsplash.</p></div></footer>
<button class="icon-btn" id="toTop" aria-label="Back to top">&#8593;</button>'''

def newsletter():
    return '''<div class="newsletter reveal"><p class="eyebrow" style="color:#E8B84A">Newsletter</p>
<h2>Solar discoveries, in your inbox</h2>
<p>A periodic digest of new guides, technology explainers and state updates. The newsletter service is not connected yet, so signups are not being collected or stored at this time.</p>
<form data-demo aria-label="Newsletter signup (not yet connected)">
<label class="meta" for="nl-email" style="color:#d9e8dc">Email address</label>
<input id="nl-email" type="email" placeholder="you@example.com" autocomplete="email">
<button class="btn" type="submit">Notify me at launch</button>
<label style="display:flex;gap:8px;align-items:flex-start;width:100%"><input type="checkbox" style="margin-top:5px">
<span>I agree to receive the Solar Discovery newsletter and understand I can unsubscribe at any time. See the <a href="/privacy-policy/" style="color:#E8B84A">Privacy Policy</a>.</span></label>
<p class="form-note" aria-live="polite"></p></form></div>'''

def ad_slot(label="Advertisement"):
    return f'<div class="ad-slot" role="complementary" aria-label="{label} placeholder">{label} placeholder, reserved space</div>'

def crumbs(items):
    parts = ['<a href="/">Home</a>'] + [f'<a href="{u}">{esc(t)}</a>' if u else f'<span aria-current="page">{esc(t)}</span>' for t,u in items]
    return '<nav class="crumbs wrap" aria-label="Breadcrumb">' + ' &rsaquo; '.join(parts) + '</nav>'

def breadcrumb_schema(items, path):
    els = [{"@type":"ListItem","position":1,"name":"Home","item":BASE+"/"}]
    for i,(t,u) in enumerate(items,2):
        els.append({"@type":"ListItem","position":i,"name":t,"item":BASE+(u or path)})
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":els}

def shell(title, desc, path, body, schema=None, noindex=False, kind="page", keywords="", og_image=None):
    PAGES.append((path,title,desc,kind,keywords))
    robots = '<meta name="robots" content="noindex,follow">' if noindex else ""
    schemas = [{"@context":"https://schema.org","@type":"Organization","name":SITE,"url":BASE+"/","slogan":TAGLINE},
               {"@context":"https://schema.org","@type":"WebSite","name":SITE,"url":BASE+"/",
                "potentialAction":{"@type":"SearchAction","target":BASE+"/search/?q={query}","query-input":"required name=query"}}]
    if schema: schemas += schema if isinstance(schema,list) else [schema]
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s)}</script>' for s in schemas)
    return f'''<!DOCTYPE html>
<html lang="en-US"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} | {SITE}</title><meta name="description" content="{esc(desc)}">{robots}
<link rel="canonical" href="{BASE}{path}"><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<meta property="og:type" content="website"><meta property="og:site_name" content="{SITE}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{BASE}{path}"><meta property="og:image" content="{og_image or 'https://images.unsplash.com/photo-1509391366360-2e959784a276?auto=format&fit=crop&w=1200&q=80'}"><meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/assets/styles.css">{ld}</head>
<body><a class="skip" href="#main">Skip to content</a>{header()}<main id="main">{body}</main>{footer()}
<script src="/assets/app.js" defer></script></body></html>'''

def write_page(path, content):
    if path == "/":
        dest = os.path.join(ROOT,"index.html")
    elif path.endswith(".html"):
        dest = os.path.join(ROOT,path.lstrip("/"))
    else:
        dest = os.path.join(ROOT,path.strip("/"),"index.html")
    os.makedirs(os.path.dirname(dest),exist_ok=True)
    with open(dest,"w",encoding="utf-8") as f: f.write(content)

def article_card(a, i=0):
    slug,title,cat,sub,desc,points = a
    return f'''<article class="card reveal">{article_photo_html(a)}
<span class="tag">{esc(cat_name(cat))}</span><h3><a href="/articles/{slug}/">{esc(title)}</a></h3>
<p>{esc(desc)}</p><p class="meta">{article_date(a)} &middot; {reading_time(a)} min read</p></article>'''

def cat_card(c, i=0):
    name,short,desc,ic,subs = CATS[c]
    n = len(arts_in_cat(c))
    return f'''<article class="card reveal">{visual_photo(CAT_PHOTOS[c][0], alt=PHOTOS[CAT_PHOTOS[c][0]][1] + " - " + name)}
<h3><a href="/{c}/">{esc(name)}</a></h3><p>{esc(desc)}</p>
<p class="meta">{n} articles &middot; {len(subs)} topics</p></article>'''

def section_head(eyebrow, title, link=None, link_text="View all"):
    right = f'<a href="{link}"><strong>{link_text} &rarr;</strong></a>' if link else ""
    return f'<div class="sec-head"><div><p class="eyebrow">{esc(eyebrow)}</p><h2>{esc(title)}</h2></div>{right}</div>'

def build_home():
    by_slug = {a[0]:a for a in ARTICLES}
    featured = [by_slug[s] for s in ["what-is-solar-energy-and-how-does-it-work","types-of-solar-batteries-explained","are-solar-powered-cars-practical","what-is-perovskite-solar-technology"]]
    latest = newest_first(ARTICLES)[:8]
    batteries = arts_in_cat("solar-batteries")[:3]
    vehicles = arts_in_cat("solar-vehicles")[:3]
    products = arts_in_cat("solar-products")[:3]
    appliances = arts_in_cat("solar-appliances")[:4]
    tech = arts_in_cat("solar-technology")[:3]
    facts = arts_in_cat("did-you-know")[:3]
    picks = [by_slug[s] for s in ["how-much-do-solar-panels-cost-in-the-usa","how-do-home-battery-backup-systems-work","can-solar-panels-work-on-cloudy-days","solar-vs-wind-energy"]]
    def grid(items): return '<div class="grid">' + "".join(article_card(a,i) for i,a in enumerate(items)) + '</div>'
    state_imgs = ["house-lawn","desert-road","ocean","field-sunset","city","hills","lake","house-modern"]
    state_cards = "".join(f'<article class="card reveal">{visual_photo(state_imgs[i % len(state_imgs)], alt=PHOTOS[state_imgs[i % len(state_imgs)]][1] + " - Solar in " + n)}<span class="tag">State guide</span><h3><a href="/solar-incentives/{s}/">Solar in {esc(n)}</a></h3><p>{esc(d.split(". ")[0])}.</p><p class="meta">Last verified: {TODAY}</p></article>' for i,(s,n,d) in enumerate(STATES))
    fact_cards = "".join(f'<article class="card fact reveal">{article_photo_html(a)}<span class="tag">Did You Know?</span><h3>{esc(a[1])}</h3><p>{esc(a[5][0])}</p><p><a href="/articles/{a[0]}/" style="color:#E8B84A"><strong>Read more &rarr;</strong></a></p></article>' for a in facts)
    body = f'''
<section class="hero">{photo_img("hero", cls="hero-img", eager=True)}<div class="hero-shade" aria-hidden="true"></div>
<div class="wrap"><p class="eyebrow" style="color:#E8B84A">{esc(TAGLINE)}</p>
<h1>Discover the Future of Solar Energy</h1>
<p class="lede">Explore solar technology, energy storage, electric mobility, innovative products and the discoveries shaping tomorrow's energy world.</p>
<p style="display:flex;gap:12px;flex-wrap:wrap;margin-top:24px"><a class="btn" href="/solar-energy/">Explore Solar Energy</a>
<a class="btn ghost" href="/solar-technology/">Discover Innovations</a></p>
<form class="hero-search" action="/search/" method="get" role="search" aria-label="Search Solar Discovery">
<label class="meta" for="hero-q" style="position:absolute;left:-9999px">Search</label>
<input id="hero-q" name="q" type="search" placeholder="Search batteries, panels, states, guides">
<button class="btn green" type="submit">Search</button></form>
<p class="meta" style="color:#cfe3d3;margin-top:16px">{len(ARTICLES)} articles &middot; 9 categories &middot; 5 calculators &middot; {len(GLOSSARY)} glossary terms</p>
</div></section>
<div class="wrap">
<section class="block">{section_head("Featured","Featured Stories","/solar-energy/")}{grid(featured)}</section>
<section class="block">{section_head("Browse","Explore Categories")}<div class="grid">{''.join(cat_card(c,i) for i,c in enumerate(CAT_ORDER))}</div></section>
<section class="block">{section_head("New","Latest Solar Discoveries","/did-you-know/")}{grid(latest)}</section>
{ad_slot()}
<section class="block">{section_head("Storage","Batteries and Storage","/solar-batteries/")}{grid(batteries)}
<p><a href="/battery-comparison/"><strong>Compare battery chemistries &rarr;</strong></a> &middot; <a href="/calculators/battery-sizer/"><strong>Battery sizer calculator &rarr;</strong></a></p></section>
<section class="block">{section_head("Mobility","Solar Cars and Electric Mobility","/solar-vehicles/")}{grid(vehicles)}</section>
<section class="block">{section_head("Gadgets","Solar Products and Gadgets","/solar-products/")}{grid(products)}
<p><a href="/product-finder/"><strong>Try the product finder &rarr;</strong></a></p></section>
<section class="block">{section_head("At home","Solar Home Appliances","/solar-appliances/")}{grid(appliances)}</section>
<section class="block">{section_head("Innovation","Technology and Innovation","/solar-technology/")}{grid(tech)}</section>
<section class="block">{section_head("Curiosity","Did You Know?","/did-you-know/")}<div class="grid">{fact_cards}</div>
<p><a href="/myth-vs-fact/"><strong>Play Myth vs Fact &rarr;</strong></a></p></section>
<section class="block">{section_head("United States","USA Solar Guides","/solar-incentives/","All state guides")}<div class="grid">{state_cards}</div></section>
<section class="block">{section_head("Editor's Picks","Editor's Picks")}<p class="meta">Selected by our editors. We do not claim popularity rankings until real readership analytics exist.</p>{grid(picks)}</section>
{newsletter()}
<section class="block" style="text-align:center;padding-bottom:30px"><p class="eyebrow">Solar Discovery</p>
<h2>Power from the sun, explained clearly.</h2>
<p class="lede" style="margin:0 auto">No invented statistics. No fake reviews. Just careful, checkable explanations of how solar energy works, what it can do, and how to verify the details that matter in your state.</p>
<p style="margin-top:20px"><a class="btn green" href="/about/">About Solar Discovery</a> <a class="btn" href="/calculators/">Try the calculators</a></p></section>
</div>'''
    write_page("/", shell("Discover the Future of Solar Energy",
        "Solar Discovery explains solar panels, batteries, electric vehicles, products, technology and US solar guides with calculators, a glossary and state guides.",
        "/", body, kind="home", keywords="solar energy panels batteries guides calculators"))

def build_categories():
    for c in CAT_ORDER:
        name,short,desc,ic,subs = CATS[c]
        arts = arts_in_cat(c)
        sub_cards = "".join(f'''<article class="card reveal">{visual_photo(pick_photo(c, s), alt=PHOTOS[pick_photo(c, s)][1] + " - " + n)}<h3><a href="/{c}/{s}/">{esc(n)}</a></h3><p>{esc(d)}</p>
<p class="meta">{len(arts_in_sub(c,s))} articles</p></article>''' for s,n,d in subs)
        related = [x for x in CAT_ORDER if x!=c][:3]
        body = f'''{crumbs([(name,None)])}<div class="wrap">
<p class="eyebrow">Category</p><h1>{esc(name)}</h1><p class="lede">{esc(desc)}</p>
{visual_photo(CAT_PHOTOS[c][0], alt=PHOTOS[CAT_PHOTOS[c][0]][1] + " - " + name, height=260)}
<section class="block">{section_head("Topics",f"Explore {name}")}<div class="grid">{sub_cards}</div></section>
<section class="block">{section_head("Articles",f"Latest in {name}")}<div class="grid">{''.join(article_card(a,i) for i,a in enumerate(arts))}</div></section>
{ad_slot()}
<section class="block">{section_head("Keep exploring","Related Categories")}<div class="grid">{''.join(cat_card(x,i) for i,x in enumerate(related))}</div></section>
{newsletter()}</div>'''
        write_page(f"/{c}/", shell(name, desc, f"/{c}/", body,
            schema=breadcrumb_schema([(name,None)],f"/{c}/"), kind="category", keywords=name+" "+desc))
        for s,n,d in subs:
            sub_arts = arts_in_sub(c,s)
            shown = sub_arts if sub_arts else arts[:3]
            note = "" if sub_arts else f'<p class="callout">New articles for {esc(n)} are in preparation. Until they publish, these related {esc(name)} guides cover the closest ground, labelled honestly rather than padded with thin pages.</p>'
            chips = "".join(f'<a class="chip" href="/{c}/{ss}/">{esc(nn)}</a>' for ss,nn,dd in subs)
            body = f'''{crumbs([(name,f"/{c}/"),(n,None)])}<div class="wrap">
<p class="eyebrow">{esc(name)}</p><h1>{esc(n)}</h1><p class="lede">{esc(d)}</p>
{banner(pick_photo(c, s), alt=PHOTOS[pick_photo(c, s)][1] + " - " + n)}
<div class="prose narrow">
<p>{esc(n)} sits within our {esc(name)} coverage because it raises questions readers ask before spending money or changing how their home, vehicle or business uses energy. This page collects the guidance that matters most: what the technology does, which specifications actually decide performance, where marketing claims tend to stretch, and how to verify current details with primary sources before you commit.</p>
<p>Start with the fundamentals. Understand the energy flow, the components involved and the limits set by physics, climate and your own usage pattern. Then compare options on like-for-like terms: capacity, efficiency, warranty, safety listings and total cost of ownership, not headline numbers alone. Where prices, incentives or regulations are involved, treat any figure you read, including ours, as a prompt to check the official source for your state and utility, because programs change.</p>
<p>Safety note: electrical work, roof work and battery installation carry real risk. General education here is not a substitute for licensed professionals, local code requirements and manufacturer instructions.</p></div>
<nav aria-label="{esc(name)} topics"><h2>All {esc(name)} topics</h2><div class="chips">{chips}</div></nav>
<section class="block">{section_head("Featured",f"Featured in {n}")}{note}<div class="grid">{''.join(article_card(a,i) for i,a in enumerate(shown))}</div></section>
<section class="block">{section_head("Latest",f"Latest {name} articles")}<div class="grid">{''.join(article_card(a,i) for i,a in enumerate(arts[:3]))}</div></section>
<section class="block">{section_head("Keep exploring","Related Categories")}<div class="grid">{''.join(cat_card(x,i) for i,x in enumerate(related))}</div></section>
{newsletter()}</div>'''
            write_page(f"/{c}/{s}/", shell(f"{n} | {name}", d, f"/{c}/{s}/", body,
                schema=breadcrumb_schema([(name,f"/{c}/"),(n,None)],f"/{c}/{s}/"),
                kind="subcategory", keywords=n+" "+name+" "+d))


def toc_html(items):
    lis = ""
    for href,label,subs in items:
        sub = ""
        if subs:
            sub = "<ul>" + "".join(f'<li><a href="{h}">{esc(l)}</a></li>' for h,l in subs) + "</ul>"
        lis += f'<li><a href="{href}">{esc(label)}</a>{sub}</li>'
    return ('<details class="toc-details"><summary aria-label="Table of Contents, expand or collapse">'
            '<span>Table of Contents</span><span class="toc-arrow" aria-hidden="true"></span></summary>'
            f'<nav aria-label="Table of Contents"><ul>{lis}</ul></nav></details>')

def render_blocks(blocks, id_prefix=None, subs=None):
    out = []
    for b in blocks:
        if isinstance(b,str):
            out.append(f"<p>{b}</p>")
        elif b[0]=="h3":
            if id_prefix and subs is not None:
                hid = f"{id_prefix}-{len(subs)+1}"
                subs.append((f"#{hid}", b[1]))
                out.append(f'<h3 id="{hid}">{esc(b[1])}</h3>')
            else:
                out.append(f"<h3>{esc(b[1])}</h3>")
        elif b[0] in ("ul","ol"):
            items = "".join(f"<li>{i}</li>" for i in b[1])
            out.append(f"<{b[0]}>{items}</{b[0]}>")
        elif b[0]=="table":
            head = "".join(f'<th scope="col">{esc(h)}</th>' for h in b[1])
            rows = "".join("<tr>"+"".join(f"<td>{c}</td>" for c in r)+"</tr>" for r in b[2])
            out.append(f"<table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table>")
        elif b[0]=="callout":
            out.append(f'<div class="callout">{b[1]}</div>')
    return "".join(out)

def build_rich_article(idx,a):
    slug,title,cat,sub,desc,points = a
    rich = RICH_ARTICLES[slug]
    path = f"/articles/{slug}/"
    same = [x for x in arts_in_cat(cat) if x[0]!=slug]
    related = (same + [x for x in newest_first(ARTICLES) if x[2]!=cat])[:4]
    prev_a = ARTICLES[idx-1] if idx>0 else None
    next_a = ARTICLES[idx+1] if idx<len(ARTICLES)-1 else None
    intro = "".join(f"<p>{p}</p>" for p in rich["intro"])
    sections = ""; toc_items = []
    for n,(h,blocks) in enumerate(rich["sections"]):
        subs = []
        sections += f'<h2 id="{slugify(h)}">{esc(h)}</h2>' + render_blocks(blocks, slugify(h), subs)
        toc_items.append((f"#{slugify(h)}", h, subs))
        if n==1: sections += ad_slot()
    faqs = rich["faqs"]
    faq_html = "".join(f'<details class="faq-item" id="faq-{i}"><summary><span>{esc(q)}</span><span class="faq-icon" aria-hidden="true"></span></summary><div class="faq-answer"><p>{ans}</p></div></details>' for i,(q,ans) in enumerate(faqs,1))
    toc_items += [("#faq","Frequently asked questions",[(f"#faq-{i}",q) for i,(q,_) in enumerate(faqs,1)]),
                  ("#conclusion","Conclusion",[]),("#references","References",[])]
    toc = toc_html(toc_items)
    refs_list = rich.get("refs",[]) + [r for r in REFERENCES if r not in rich.get("refs",[])]
    refs = "".join(f'<li><a href="{u}" rel="noopener">{esc(n)}</a></li>' for n,u in refs_list)
    prevnext = '<nav class="prevnext" aria-label="Article navigation">'
    prevnext += f'<a href="/articles/{prev_a[0]}/">&larr; Previous: {esc(prev_a[1])}</a>' if prev_a else '<span></span>'
    prevnext += f'<a href="/articles/{next_a[0]}/">Next: {esc(next_a[1])} &rarr;</a>' if next_a else '<span></span>'
    prevnext += '</nav>'
    pid = rich["photo"][0] if rich.get("photo") else None
    og = (BASE+pid if pid.startswith("/") else f"https://images.unsplash.com/{pid}?auto=format&fit=crop&w=1200&q=80") if pid else None
    credit = f'<p class="photo-credit">{esc(rich["photo"][2])}</p>' if rich.get("photo") and len(rich["photo"])>2 else "" 
    body = f'''{crumbs([(cat_name(cat),f"/{cat}/"),(sub_name(cat,sub),f"/{cat}/{sub}/"),(title,None)])}
<div class="wrap"><div class="article-layout"><article class="prose">
<span class="tag">{esc(cat_name(cat))}</span> <span class="tag">{esc(sub_name(cat,sub))}</span>
<h1>{esc(title)}</h1><p class="lede serif">{esc(desc)}</p>
<p class="meta">By <a href="/authors/">Solar Discovery Editorial Team</a> &middot; Published {rich["date"]} &middot; {reading_time(a)} min read</p>
{article_photo_html(a, height=320, eager=True)}{credit}
{intro}
<div class="callout"><strong>Editorial note:</strong> Solar Discovery does not invent statistics, prices, product specifications or reviews. Where a number matters, this article explains how it is derived and where to verify it.</div>
{sections}
<h2 id="faq">Frequently asked questions</h2>{faq_html}
<h2 id="conclusion">Conclusion</h2><p>{rich["conclusion"]}</p>
<h2 id="references">References</h2><p>Primary sources for verification:</p><ul>{refs}</ul>
<div class="card"><h3>About the author</h3><p><strong>Solar Discovery Editorial Team.</strong> Our editors research and write educational explainers about solar energy. We do not claim personal testing or credentials we do not hold, and we correct errors openly. See our <a href="/editorial-policy/">Editorial Policy</a> and <a href="/corrections-policy/">Corrections Policy</a> to report an issue.</p>
<p><button class="btn green" data-copy type="button">Copy link to share</button></p></div>
{prevnext}
<section class="block">{section_head("More to explore","Related Articles")}<div class="grid">{''.join(article_card(r,i) for i,r in enumerate(related))}</div></section>
</article>
<aside class="side"><div class="toc">{toc}</div>
<div class="toc" style="margin-top:18px"><h3>Related</h3><ul>{''.join(f'<li><a href="/articles/{r[0]}/">{esc(r[1])}</a></li>' for r in related)}</ul></div>
{ad_slot("Advertisement")}</aside></div>{newsletter()}</div>'''
    schema = [{"@context":"https://schema.org","@type":"Article","headline":title,"description":desc,
               "author":{"@type":"Organization","name":"Solar Discovery Editorial Team"},
               "publisher":{"@type":"Organization","name":SITE},"datePublished":rich["iso"],
               "image":og,"mainEntityOfPage":BASE+path},
              {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
                  {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub(r"<[^>]+>","",ans)}} for q,ans in faqs]},
              breadcrumb_schema([(cat_name(cat),f"/{cat}/"),(sub_name(cat,sub),f"/{cat}/{sub}/"),(title,None)],path)]
    write_page(path, shell(title, desc, path, body, schema=schema, kind="article",
                           keywords=rich.get("keywords", title+" "+cat_name(cat)+" "+sub_name(cat,sub)),
                           og_image=og))

def build_articles():
    for idx,a in enumerate(ARTICLES):
        slug,title,cat,sub,desc,points = a
        path = f"/articles/{slug}/"
        if slug in RICH_ARTICLES:
            build_rich_article(idx,a); continue
        same = [x for x in arts_in_cat(cat) if x[0]!=slug]
        related = (same + [x for x in ARTICLES if x[2]!=cat])[:4]
        prev_a = ARTICLES[idx-1] if idx>0 else None
        next_a = ARTICLES[idx+1] if idx<len(ARTICLES)-1 else None
        key_sections = "".join(f'<h3 id="key-idea-{i}">{esc(p.split(",")[0].rstrip("."))}</h3><p>{esc(p)}</p>' for i,p in enumerate(points,1))
        rows = "".join(f'<tr><td>{esc(label)}</td><td>{esc(p)}</td></tr>' for label,p in
                       zip(["How it works","What decides performance","Limits to plan around","How to verify"],points))
        faqs = [
         (f"What is the short answer on {title.rstrip('?').lower()}?", desc+" "+points[0]),
         ("What factors change the result in practice?", points[2]+" "+points[3]),
         ("Where can I verify current details?", "Use the primary sources listed in the references below, and for prices, incentives or regulations, check the official federal, state and utility pages that apply to your address. Programs and tariffs change, so a figure without a date and source should not drive a decision."),
        ]
        faq_html = "".join(f'<details class="faq-item" id="faq-{i}"><summary><span>{esc(q)}</span><span class="faq-icon" aria-hidden="true"></span></summary><div class="faq-answer"><p>{esc(ans)}</p></div></details>' for i,(q,ans) in enumerate(faqs,1))
        toc = toc_html([("#overview","Overview",[]),
                        ("#key-ideas","Key ideas",[(f"#key-idea-{i}",p.split(",")[0].rstrip(".")) for i,p in enumerate(points,1)]),
                        ("#comparison","Comparison and considerations",[]),
                        ("#practical-steps","Practical next steps",[]),
                        ("#faq","Frequently asked questions",[(f"#faq-{i}",q) for i,(q,_) in enumerate(faqs,1)]),
                        ("#conclusion","Conclusion",[]),("#references","References",[])])
        refs = "".join(f'<li><a href="{u}" rel="noopener">{esc(n)}</a></li>' for n,u in REFERENCES)
        prevnext = '<nav class="prevnext" aria-label="Article navigation">'
        prevnext += f'<a href="/articles/{prev_a[0]}/">&larr; Previous: {esc(prev_a[1])}</a>' if prev_a else '<span></span>'
        prevnext += f'<a href="/articles/{next_a[0]}/">Next: {esc(next_a[1])} &rarr;</a>' if next_a else '<span></span>'
        prevnext += '</nav>'
        body = f'''{crumbs([(cat_name(cat),f"/{cat}/"),(sub_name(cat,sub),f"/{cat}/{sub}/"),(title,None)])}
<div class="wrap"><div class="article-layout"><article class="prose">
<span class="tag">{esc(cat_name(cat))}</span> <span class="tag">{esc(sub_name(cat,sub))}</span>
<h1>{esc(title)}</h1><p class="lede serif">{esc(desc)}</p>
<p class="meta">By <a href="/authors/">Solar Discovery Editorial Team</a> &middot; Published {TODAY} &middot; {reading_time(a)} min read</p>
{visual_photo(pick_photo(cat, sub, slug), alt=PHOTOS[pick_photo(cat, sub, slug)][1] + " - " + title, height=320, eager=True)}
<h2 id="overview">Overview</h2><p>{esc(desc)} This guide explains the subject in plain American English, separates what is settled from what depends on your location and equipment, and shows how to check current details with primary sources.</p>
<p>{esc(points[0])}</p>
<div class="callout"><strong>Editorial note:</strong> Solar Discovery does not invent statistics, prices, product specifications or reviews. Where a number matters, this article explains how it is derived and where to verify it.</div>
<h2 id="key-ideas">Key ideas</h2>{key_sections}
{ad_slot()}
<h2 id="comparison">Comparison and considerations</h2>
<table><thead><tr><th scope="col">Consideration</th><th scope="col">What to know</th></tr></thead><tbody>{rows}</tbody></table>
<div class="two"><div class="card"><h3>Strengths to look for</h3><p>{esc(points[1])}</p></div>
<div class="card"><h3>Limits to plan around</h3><p>{esc(points[2])}</p></div></div>
<h2 id="practical-steps">Practical next steps</h2>
<ol><li>Define your goal and measure your actual energy use before comparing equipment.</li>
<li>Compare options on like-for-like specifications, warranties and total cost, in writing.</li>
<li>Verify incentives, tariffs and code requirements with official sources for your state and utility.</li>
<li>Use licensed professionals for electrical, roofing and battery work, and keep all documentation.</li></ol>
<p>Try our <a href="/calculators/">solar calculators</a> for a first estimate from your own inputs, browse the <a href="/solar-glossary/">solar glossary</a> for unfamiliar terms, and explore more <a href="/{cat}/">{esc(cat_name(cat))}</a> coverage.</p>
<h2 id="faq">Frequently asked questions</h2>{faq_html}
<h2 id="conclusion">Conclusion</h2><p>{esc(points[3])} With the fundamentals clear and assumptions stated, you can judge claims calmly and verify the details that apply to your home, vehicle or business.</p>
<h2 id="references">References</h2><p>General primary sources for verification:</p><ul>{refs}</ul>
<div class="card"><h3>About the author</h3><p><strong>Solar Discovery Editorial Team.</strong> Our editors research and write educational explainers about solar energy. We do not claim personal testing or credentials we do not hold, and we correct errors openly. See our <a href="/editorial-policy/">Editorial Policy</a> and <a href="/corrections-policy/">Corrections Policy</a> to report an issue.</p>
<p><button class="btn green" data-copy type="button">Copy link to share</button></p></div>
{prevnext}
<section class="block">{section_head("More to explore","Related Articles")}<div class="grid">{''.join(article_card(r,i) for i,r in enumerate(related))}</div></section>
</article>
<aside class="side"><div class="toc">{toc}</div>
<div class="toc" style="margin-top:18px"><h3>Related</h3><ul>{''.join(f'<li><a href="/articles/{r[0]}/">{esc(r[1])}</a></li>' for r in related)}</ul></div>
{ad_slot("Advertisement")}</aside></div>{newsletter()}</div>'''
        schema = [{"@context":"https://schema.org","@type":"Article","headline":title,"description":desc,
                   "author":{"@type":"Organization","name":"Solar Discovery Editorial Team"},
                   "publisher":{"@type":"Organization","name":SITE},"datePublished":"2026-12-26",
                   "mainEntityOfPage":BASE+path},
                  {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
                      {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":ans}} for q,ans in faqs]},
                  breadcrumb_schema([(cat_name(cat),f"/{cat}/"),(sub_name(cat,sub),f"/{cat}/{sub}/"),(title,None)],path)]
        write_page(path, shell(title, desc, path, body, schema=schema, kind="article",
                               keywords=title+" "+cat_name(cat)+" "+sub_name(cat,sub)))

def calc_page(path,title,desc,form_html,notes):
    body = f'''{crumbs([("Calculators","/calculators/"),(title,None)])}<div class="wrap narrow">
<p class="eyebrow">Calculator</p><h1>{esc(title)}</h1><p class="lede">{esc(desc)}</p>
{banner("analytics" if "Savings" in title else "panel-field" if "Panel" in title else "substation" if "Battery" in title else "dashboard" if "Load" in title else "field-sunset", alt=title)}
{form_html}
<div class="callout"><strong>Assumptions and disclaimer:</strong> {esc(notes)} Results are estimates from your inputs only and vary by location, tariff, shading and equipment. They are not a guarantee of savings or performance.</div>
<p>More tools: <a href="/calculators/">all calculators</a> &middot; <a href="/solar-glossary/">glossary</a> &middot; <a href="/solar-guides/">solar guides</a></p>
{newsletter()}</div><script src="/assets/calculators.js" defer></script>'''
    write_page(path, shell(title,desc,path,body,
        schema=breadcrumb_schema([("Calculators","/calculators/"),(title,None)],path),
        kind="tool",keywords=title+" calculator estimate"))

def build_tools():
    cards = [
     ("/calculators/solar-savings-calculator/","Solar Savings Calculator","Estimate production, bill offset, annual savings and simple payback from your own bill, rate and system inputs."),
     ("/calculators/panel-count-calculator/","Panel Count Estimator","Estimate how many panels cover a daily energy target at your sun hours."),
     ("/calculators/battery-sizer/","Battery Bank Sizer","Size usable storage from daily load, autonomy days and depth of discharge."),
     ("/calculators/load-calculator/","Daily Load Calculator","Add up appliance wattage and hours to find daily watt-hours."),
     ("/calculators/tilt-angle-calculator/","Tilt Angle Helper","A latitude-based starting tilt for year-round, winter or summer production."),
    ]
    body = f'''{crumbs([("Calculators",None)])}<div class="wrap"><p class="eyebrow">Tools</p>
<h1>Solar Calculators</h1>{banner("analytics", alt="Laptop showing analytics charts - Solar Calculators")}<p class="lede">Free planning tools that use only the numbers you enter. Every result is labelled an estimate, with assumptions shown.</p>
<div class="grid">{''.join(f'<article class="card reveal">{visual_photo(["analytics","panel-field","substation","dashboard","field-sunset"][i % 5], alt=PHOTOS[["analytics","panel-field","substation","dashboard","field-sunset"][i % 5]][1] + " - " + t)}<h3><a href="{u}">{esc(t)}</a></h3><p>{esc(d)}</p></article>' for i,(u,t,d) in enumerate(cards))}</div>
<p>Also try the <a href="/battery-comparison/">battery comparison tool</a>, <a href="/product-finder/">product finder</a> and <a href="/myth-vs-fact/">Myth vs Fact</a>.</p>
{newsletter()}</div>'''
    write_page("/calculators/", shell("Solar Calculators","Free solar savings, panel count, battery sizing, load and tilt calculators using only your inputs, with assumptions and disclaimers.","/calculators/",body,kind="tool",keywords="solar calculator savings payback battery panel"))
    calc_page("/calculators/solar-savings-calculator/","Solar Savings Calculator",
      "Estimate annual production, bill offset, savings and simple payback from your monthly bill, price per kWh, system size, expected production and installed cost.",
      '''<form class="calc" onsubmit="savingsCalc(event)">
<label for="bill">Monthly electricity bill (USD)</label><input id="bill" type="number" min="0" step="any" required placeholder="e.g. 180">
<label for="rate">Price per kWh (USD)</label><input id="rate" type="number" min="0" step="any" required placeholder="e.g. 0.22">
<label for="size">System size (kW)</label><input id="size" type="number" min="0" step="any" required placeholder="e.g. 7">
<label for="prod">Estimated production per kW per year (kWh)</label><input id="prod" type="number" min="0" step="any" required placeholder="From a solar resource tool for your address">
<label for="cost">Installation cost before incentives (USD)</label><input id="cost" type="number" min="0" step="any" required placeholder="From a written quote">
<label for="batt">Optional battery cost (USD)</label><input id="batt" type="number" min="0" step="any" placeholder="Optional">
<p style="margin-top:18px"><button class="btn green" type="submit">Calculate estimate</button></p>
<div class="result" id="savingsResult" aria-live="polite"><p class="meta">Your estimate will appear here.</p></div></form>''',
      "This tool assumes exported energy is valued at your retail rate up to your usage, which may not match your utility export rules. Incentives, rate changes, maintenance and financing costs are excluded unless you include them in the cost inputs.")
    calc_page("/calculators/panel-count-calculator/","Panel Count Estimator",
      "Estimate panel count from daily energy use, panel wattage, peak sun hours and system losses.",
      '''<form class="calc" onsubmit="panelCalc(event)">
<label for="dailyUse">Daily energy use to cover (kWh)</label><input id="dailyUse" type="number" min="0" step="any" required>
<label for="panelWatt">Panel wattage (W)</label><input id="panelWatt" type="number" min="0" step="any" required>
<label for="sunHours">Peak sun hours per day</label><input id="sunHours" type="number" min="0" step="any" required>
<label for="lossPct">System losses (percent)</label><input id="lossPct" type="number" min="0" max="99" step="any" required placeholder="e.g. 15">
<p style="margin-top:18px"><button class="btn green" type="submit">Calculate estimate</button></p>
<div class="result" id="panelResult" aria-live="polite"><p class="meta">Your estimate will appear here.</p></div></form>''',
      "Peak sun hours vary by season and location. Use a solar resource tool for your address and consider winter production if the system must perform year-round.")
    calc_page("/calculators/battery-sizer/","Battery Bank Sizer",
      "Size a battery bank from daily load, days of autonomy, usable depth of discharge and inverter efficiency.",
      '''<form class="calc" onsubmit="batteryCalc(event)">
<label for="bLoad">Daily load (kWh)</label><input id="bLoad" type="number" min="0" step="any" required>
<label for="bDays">Days of autonomy</label><input id="bDays" type="number" min="0" step="any" required>
<label for="bDod">Usable depth of discharge (percent)</label><input id="bDod" type="number" min="1" max="100" step="any" required>
<label for="bEff">Inverter efficiency (percent)</label><input id="bEff" type="number" min="1" max="100" step="any" required>
<p style="margin-top:18px"><button class="btn green" type="submit">Calculate estimate</button></p>
<div class="result" id="batteryResult" aria-live="polite"><p class="meta">Your estimate will appear here.</p></div></form>''',
      "Capacity in kWh is only half the design. Inverter continuous and surge power, charge rates and temperature limits must also match your loads.")
    rows = "".join(f'''<div class="load-row" style="display:grid;grid-template-columns:2fr 1fr 1fr 1fr;gap:10px;align-items:end">
<div><label for="ln{i}">Appliance</label><input id="ln{i}" type="text" placeholder="e.g. Refrigerator"></div>
<div><label for="lw{i}">Watts</label><input id="lw{i}" class="lw" type="number" min="0" step="any" value="0"></div>
<div><label for="lh{i}">Hours/day</label><input id="lh{i}" class="lh" type="number" min="0" step="any" value="0"></div>
<div><label for="lq{i}">Quantity</label><input id="lq{i}" class="lq" type="number" min="0" step="any" value="1"></div></div>''' for i in range(6))
    calc_page("/calculators/load-calculator/","Daily Load Calculator",
      "Add appliances, wattage and hours of use to estimate total daily energy in watt-hours.",
      f'''<form class="calc" onsubmit="loadCalc(event)">{rows}
<p style="margin-top:18px"><button class="btn green" type="submit">Calculate total</button></p>
<div class="result" id="loadResult" aria-live="polite"><p class="meta">Your total will appear here.</p></div></form>''',
      "Nameplate watts are a starting point. Refrigerators and pumps cycle on and off, so measured consumption over a day is more accurate where available.")
    calc_page("/calculators/tilt-angle-calculator/","Tilt Angle Helper",
      "A latitude-based starting point for panel tilt, with winter and summer variants.",
      '''<form class="calc" onsubmit="tiltCalc(event)">
<label for="lat">Latitude (degrees, negative for southern hemisphere)</label><input id="lat" type="number" min="-90" max="90" step="any" required placeholder="e.g. 39">
<p style="margin-top:18px"><button class="btn green" type="submit">Calculate tilt</button></p>
<div class="result" id="tiltResult" aria-live="polite"><p class="meta">Your result will appear here.</p></div></form>''',
      "Roof pitch often decides tilt on houses. Structural, wind and snow requirements and local code always take priority over an energy optimum.")
    # Battery comparison
    comp_rows = [
     ("LiFePO4 (lithium iron phosphate)","High usable share of nameplate capacity","Long cycle life in typical home use","Thermally stable chemistry","Larger and heavier than some lithium types"),
     ("Other lithium-ion (such as NMC)","High usable share of nameplate capacity","Good cycle life, varies by design","Needs careful thermal management","Higher energy density, compact packs"),
     ("Lead-acid (flooded or AGM)","Lower usable share to protect life","Shorter cycle life, maintenance for flooded types","Well understood, recyclable","Lower upfront cost structure, heavy"),
     ("Flow battery","Capacity scales with tank size","Very long cycle life potential","Aqueous electrolytes in many designs","Large footprint, mainly bigger installations"),
    ]
    body = f'''{crumbs([("Battery Comparison",None)])}<div class="wrap"><p class="eyebrow">Tool</p>
<h1>Battery Comparison</h1>{banner("substation", alt="Electrical substation equipment - Battery Comparison")}<p class="lede">Compare battery chemistries on generic, verifiable characteristics. We list no fake models and no invented prices; use manufacturer datasheets for specific products.</p>
<div class="prose"><table><thead><tr><th scope="col">Chemistry</th><th scope="col">Usable capacity</th><th scope="col">Cycle life character</th><th scope="col">Safety character</th><th scope="col">Trade-off</th></tr></thead>
<tbody>{''.join('<tr>'+''.join(f'<td>{esc(c)}</td>' for c in r)+'</tr>' for r in comp_rows)}</tbody></table></div>
<p>Read <a href="/articles/types-of-solar-batteries-explained/">Types of Solar Batteries Explained</a> and <a href="/articles/how-long-do-solar-batteries-last/">How Long Do Solar Batteries Last</a>, then size storage with the <a href="/calculators/battery-sizer/">battery sizer</a>.</p>
{newsletter()}</div>'''
    write_page("/battery-comparison/", shell("Battery Comparison","Compare LiFePO4, lithium-ion, lead-acid and flow batteries on usable capacity, cycle life, safety and trade-offs, without fake models or prices.","/battery-comparison/",body,kind="tool",keywords="battery comparison lifepo4 lithium lead acid"))
    # Product finder
    finder_items = []
    uses = {"power-banks":"travel backup","phone-chargers":"travel","solar-backpacks":"hiking travel","solar-watches":"everyday","camping-equipment":"camping","solar-flashlights":"camping backup","solar-generators":"backup camping","portable-panels":"camping travel","security-cameras":"home","outdoor-gadgets":"home camping"}
    for s,n,d in CATS["solar-products"][4]:
        finder_items.append(f'<article class="card finder-item" data-use="{uses.get(s,"home")}">{visual_photo(pick_photo("solar-products", s), alt=PHOTOS[pick_photo("solar-products", s)][1] + " - " + n)}<h3><a href="/solar-products/{s}/">{esc(n)}</a></h3><p>{esc(d)}</p><p class="meta">Good for: {esc(uses.get(s,"home"))}</p></article>')
    body = f'''{crumbs([("Product Finder",None)])}<div class="wrap"><p class="eyebrow">Tool</p>
<h1>Solar Product Finder</h1>{banner("camper", alt="Silver camper trailer at dusk - Solar Product Finder")}<p class="lede">Filter editorial product categories by use. This finder lists categories and guidance, not fake products or prices.</p>
<div class="chips" role="group" aria-label="Filter by use">
<button class="chip" data-filter="all" type="button">All</button><button class="chip" data-filter="camping" type="button">Camping</button>
<button class="chip" data-filter="travel" type="button">Travel</button><button class="chip" data-filter="backup" type="button">Backup</button>
<button class="chip" data-filter="home" type="button">Home</button><button class="chip" data-filter="hiking" type="button">Hiking</button></div>
<div class="grid" id="finderGrid">{''.join(finder_items)}</div>
<p class="meta" id="finderNote" aria-live="polite"></p>{newsletter()}</div>
<script>document.querySelectorAll('[data-filter]').forEach(function(b){{b.addEventListener('click',function(){{
var f=b.getAttribute('data-filter'),shown=0;
document.querySelectorAll('.finder-item').forEach(function(el){{var ok=f==='all'||el.getAttribute('data-use').indexOf(f)>-1;
el.style.display=ok?'':'none';if(ok)shown++;}});
document.getElementById('finderNote').textContent=shown+' categories shown.';}});}});</script>'''
    write_page("/product-finder/", shell("Solar Product Finder","Filter solar product categories by use: camping, travel, backup, home and hiking, with honest guidance and no fake products.","/product-finder/",body,kind="tool",keywords="solar product finder camping travel backup"))
    # Myth vs fact
    myths = [
     ("Solar panels do not work on cloudy days.","Myth. Panels generate from diffuse light too, at reduced output. Thick cloud cuts production much more than thin cloud."),
     ("Panels need hot weather to work.","Myth. Panels need light. Hot cells lose some efficiency compared with cool, bright conditions."),
     ("A grid-tied system powers your home in any outage.","Myth. Standard grid-tied inverters shut down for safety. Backup needs a battery and islanding equipment."),
     ("Solar savings are the same everywhere.","Myth. Rates, export rules, sun resource and usage make savings location-specific."),
     ("Batteries store solar energy for night use.","Fact. Storage shifts daytime production to evening and night, within capacity limits."),
     ("Shading a small part of an array can matter a lot.","Fact. Depending on wiring and electronics, partial shade can reduce output beyond the shaded area."),
    ]
    myth_imgs = ["panels-sky","field-sunset","grid","dashboard","substation","panels-trees"]
    cards = "".join(f'''<article class="card">{visual_photo(myth_imgs[i % len(myth_imgs)])}<p class="eyebrow">Claim</p><h3>{esc(m)}</h3>
<button class="btn green" type="button" onclick="this.nextElementSibling.hidden=false;this.hidden=true">Reveal verdict</button>
<p hidden><strong>{esc(v.split('.')[0])}.</strong> {esc('. '.join(v.split('.')[1:]))}</p></article>''' for i,(m,v) in enumerate(myths))
    body = f'''{crumbs([("Did You Know?","/did-you-know/"),("Myth vs Fact",None)])}<div class="wrap">
<p class="eyebrow">Interactive</p><h1>Myth vs Fact</h1>{banner("stars", alt="Starry night sky over mountains - Myth vs Fact")}<p class="lede">Read each claim, decide, then reveal the verdict.</p>
<div class="grid">{cards}</div><p>More in <a href="/articles/solar-myths-vs-facts/">Solar Myths vs Facts</a>.</p>{newsletter()}</div>'''
    write_page("/myth-vs-fact/", shell("Solar Myth vs Fact","Interactive solar myth checking: cloudy days, heat, outages, savings, batteries and shading.","/myth-vs-fact/",body,kind="tool",keywords="solar myths facts cloudy outage"))

def build_glossary_search_states():
    items = "".join(f'<article class="card glossary-item"><h3>{esc(t)}</h3><p>{esc(d)}</p></article>' for t,d in GLOSSARY)
    body = f'''{crumbs([("Solar Glossary",None)])}<div class="wrap"><p class="eyebrow">Reference</p>
<h1>Solar Glossary</h1>{banner("panels-grass", alt="Solar panels seen from above on green grass - Solar Glossary")}<p class="lede">{len(GLOSSARY)} solar and energy terms in plain language. Search to filter.</p>
<label for="glossarySearch"><strong>Filter terms</strong></label>
<input id="glossarySearch" type="search" placeholder="Try: inverter, net metering, LiFePO4" style="width:100%;max-width:520px;padding:13px 16px;border:1px solid var(--border);border-radius:12px;background:var(--surface);color:var(--text);font-size:1rem;margin:10px 0 4px">
<p class="meta" id="glossaryCount" aria-live="polite"></p>
<div class="grid">{items}</div>{newsletter()}</div>
<script>var gi=document.getElementById('glossarySearch');function gf(){{var q=gi.value.toLowerCase(),n=0;
document.querySelectorAll('.glossary-item').forEach(function(el){{var ok=el.textContent.toLowerCase().indexOf(q)>-1;el.style.display=ok?'':'none';if(ok)n++;}});
document.getElementById('glossaryCount').textContent=n+' terms shown.';}}gi.addEventListener('input',gf);gf();</script>'''
    write_page("/solar-glossary/", shell("Solar Glossary",f"{len(GLOSSARY)} solar energy terms defined in plain language, from photovoltaic and MPPT to net metering and payback.","/solar-glossary/",body,kind="tool",keywords="solar glossary terms definitions"))
    body = f'''{crumbs([("Search",None)])}<div class="wrap narrow"><p class="eyebrow">Search</p>
<h1>Search Solar Discovery</h1>{banner("panel-field", alt="A long row of blue solar panels in a field - Search")}<p class="lede">Search articles, categories, tools and state guides by title, keyword, category or state.</p>
<label for="pageSearch"><strong>Your search</strong></label>
<input id="pageSearch" type="search" placeholder="Try: battery, California, perovskite" style="width:100%;padding:14px 16px;border:1px solid var(--border);border-radius:12px;background:var(--surface);color:var(--text);font-size:1.05rem;margin:10px 0">
<div class="search-results" id="pageResults" aria-live="polite"></div>
<h2>Popular starting points</h2><div class="chips">
<a class="chip" href="/solar-energy/">Solar Energy</a><a class="chip" href="/solar-batteries/">Batteries</a>
<a class="chip" href="/calculators/">Calculators</a><a class="chip" href="/solar-incentives/">State Guides</a>
<a class="chip" href="/solar-glossary/">Glossary</a></div></div>'''
    write_page("/search/", shell("Search","Search Solar Discovery articles, categories, calculators and state guides.","/search/",body,noindex=True,kind="search",keywords="search"))
    state_imgs2 = ["house-lawn","desert-road","ocean","field-sunset","city","hills","lake","house-modern"]
    state_cards = "".join(f'<article class="card reveal">{visual_photo(state_imgs2[i % len(state_imgs2)], alt=PHOTOS[state_imgs2[i % len(state_imgs2)]][1] + " - Solar in " + n)}<span class="tag">State guide</span><h3><a href="/solar-incentives/{s}/">Solar in {esc(n)}</a></h3><p>{esc(d)}</p><p class="meta">Last verified: {TODAY}</p></article>' for i,(s,n,d) in enumerate(STATES))
    body = f'''{crumbs([("USA Solar Guides",None)])}<div class="wrap"><p class="eyebrow">United States</p>
<h1>Solar Incentives and State Guides</h1>{banner("usa-night", alt="Satellite view of the United States at night - State Guides")}
<p class="lede">Solar economics in the USA are state and utility specific. These guides explain climate, net metering concepts and exactly how to verify current programs with official sources. We publish unique guides state by state rather than doorway pages for all fifty.</p>
<div class="callout"><strong>How to verify:</strong> check the IRS for federal tax rules, your state energy office or public utilities commission for state programs, and your utility tariff for export compensation. Confirm eligibility, caps and deadlines in writing before signing a contract.</div>
<div class="grid">{state_cards}</div>
<p>Background reading: <a href="/articles/how-solar-incentives-work/">How Solar Incentives Work</a> and <a href="/articles/how-much-do-solar-panels-cost-in-the-usa/">How Much Do Solar Panels Cost in the USA</a>.</p>
{newsletter()}</div>'''
    write_page("/solar-incentives/", shell("Solar Incentives and USA State Guides","State-by-state solar guides for California, Texas, Florida, Arizona, New York, Nevada, Colorado and New Jersey, with verification steps for current programs.","/solar-incentives/",body,kind="states",keywords="solar incentives state guides net metering USA"))
    for s,n,d in STATES:
        others = [x for x in STATES if x[0]!=s][:4]
        body = f'''{crumbs([("USA Solar Guides","/solar-incentives/"),(f"Solar in {n}",None)])}<div class="wrap narrow">
<p class="eyebrow">State guide</p><h1>Solar in {esc(n)}</h1>{banner(["house-lawn","desert-road","ocean","field-sunset","city","hills","lake","house-modern"][[x[0] for x in STATES].index(s)], alt="Solar in " + n)}<p class="lede">{esc(d)}</p>
<p class="meta">Last verified: {TODAY}. Programs change; re-verify before making decisions.</p>
<div class="prose"><h2>Climate and production</h2>
<p>Production in {esc(n)} depends on your exact location, roof orientation, tilt and shading. Use a location-specific solar resource tool such as NREL PVWatts with your address, and ask installers to show the production model and its assumptions in writing.</p>
<h2>Net metering and export compensation</h2>
<p>How exported energy is credited decides a large share of system value. Rules differ by utility and change over time, including shifts from retail-rate credit toward time-based value in some markets. Read your utility tariff directly and confirm how credits roll over, expire and apply to fixed charges.</p>
<h2>Incentives: how to verify what is current</h2>
<ol><li>Federal: check IRS guidance for current residential clean energy credit rules and eligibility.</li>
<li>State: check the {esc(n)} energy office and public utilities commission for active programs, caps and deadlines.</li>
<li>Utility: confirm interconnection steps, export rates and any rebates with your utility in writing.</li>
<li>Local: ask about permitting, inspection and any local incentives before signing.</li></ol>
<p>We deliberately do not print incentive amounts or expiry dates here, because stale figures mislead. The verification steps above reach the authoritative source every time.</p>
<h2>Before you sign</h2>
<p>Compare at least three written quotes, verify installer licensing and insurance, and read production estimates, warranties and financing terms in full. Our <a href="/articles/how-to-choose-a-solar-installer/">installer guide</a> and <a href="/calculators/solar-savings-calculator/">savings calculator</a> help you compare on equal terms.</p></div>
<h2>Other state guides</h2><div class="chips">{''.join(f'<a class="chip" href="/solar-incentives/{x[0]}/">{esc(x[1])}</a>' for x in others)}</div>
{newsletter()}</div>'''
        write_page(f"/solar-incentives/{s}/", shell(f"Solar in {n}: Incentives, Net Metering and Verification",
            f"Solar in {n}: climate, net metering concepts and how to verify current incentives with official federal, state and utility sources.",
            f"/solar-incentives/{s}/", body,
            schema=breadcrumb_schema([("USA Solar Guides","/solar-incentives/"),(f"Solar in {n}",None)],f"/solar-incentives/{s}/"),
            kind="state", keywords=f"solar {n} incentives net metering"))

STATIC = [
("about","About Solar Discovery","What Solar Discovery is, who it serves and how we work.",
 "<p>Solar Discovery is an educational publication about solar energy for readers in the United States. Our tagline is our method: Explore Solar. Understand Energy. Discover the Future.</p><p>We cover solar panels, batteries, electric mobility, products, appliances, technology, renewable energy and practical US guides. We explain how things work, what decides performance and cost, and how to verify current prices, incentives and regulations with primary sources.</p><p>We do not invent statistics, prices, product specifications, reviews or author credentials. Where a figure matters, we show how it is derived and where to check it.</p>"),
("authors","Authors","The Solar Discovery Editorial Team and how authorship works here.",
 "<p>Articles on Solar Discovery are published under the <strong>Solar Discovery Editorial Team</strong> byline. We do not fabricate individual author personas, credentials, photos or hands-on testing claims.</p><p>Editorial work follows our <a href=\"/editorial-policy/\">Editorial Policy</a>: primary sources first, assumptions stated, corrections published openly through the <a href=\"/corrections-policy/\">Corrections Policy</a>.</p>"),
("editorial-policy","Editorial Policy","How Solar Discovery researches, writes, reviews and updates content.",
 "<p>Our editorial standards:</p><ul><li>Primary sources first: government agencies, national laboratories, standards bodies and manufacturer datasheets.</li><li>No fabricated statistics, prices, savings claims, incentives, product specifications, reviews or testimonials.</li><li>Costs and incentives content explains factors and verification steps; readers confirm current figures with official sources.</li><li>Editor's Picks are labelled as editorial selection, never as measured popularity, until real analytics exist.</li><li>Calculators use only reader-entered inputs and label results as estimates with assumptions.</li><li>Safety: electrical, roofing and battery work is directed to licensed professionals and local code.</li><li>Updates: pages show publication dates; state guides show last-verified dates.</li></ul>"),
("corrections-policy","Corrections Policy","How to report an error and how Solar Discovery corrects the record.",
 "<p>Accuracy matters more than pride. If you spot an error, contact us through the <a href=\"/contact/\">contact page</a> once form delivery is connected, noting the page URL and the claim in question.</p><p>Material corrections are made in the article and, where the error could have misled readers, noted on the page. Minor typographical fixes are made silently. We do not quietly rewrite history on substantive claims.</p>"),
("advertising-disclosure","Advertising Disclosure","How advertising and affiliate relationships work on Solar Discovery.",
 "<p>Solar Discovery is designed to be advertising-ready. At launch, ad slots are placeholders only: no advertising network account is connected and no ads are being served.</p><p>If advertising or affiliate links are added later, they will be labelled clearly, kept visually separate from editorial content, and never allowed to change our conclusions. We do not publish fake reviews, and any future product coverage will disclose relationships and methodology.</p>"),
("privacy-policy","Privacy Policy","What data Solar Discovery collects at launch, and what it does not.",
 "<p>At launch this is a static educational website. We do not operate user accounts, and the newsletter and contact forms are not yet connected, so form submissions are not collected or stored.</p><p>Your browser may store a theme preference locally on your device. If analytics, advertising or newsletter services are connected later, this policy will be updated before collection begins, naming the providers and purposes.</p><p>For privacy questions, see the <a href=\"/contact/\">contact page</a> for current status.</p>"),
("cookie-policy","Cookie Policy","Cookies and local storage on Solar Discovery.",
 "<p>At launch, Solar Discovery sets no advertising or analytics cookies. A dark-mode preference may be stored in your browser's local storage on your device.</p><p>If analytics or advertising is added later, consent controls and this policy will be updated first.</p>"),
("terms","Terms of Use","The terms governing use of Solar Discovery.",
 "<p>By using Solar Discovery you agree to these terms. Content is provided for general education about solar energy in the United States.</p><p>You may read and share links to our pages. You may not republish articles wholesale without permission. Calculator results are estimates from your inputs and are not professional, financial or engineering advice.</p><p>We may update these terms as services such as newsletters or accounts are added.</p>"),
("disclaimer","Disclaimer","Important limits on Solar Discovery content and calculators.",
 "<p>Solar Discovery content is general educational information, not professional advice. Solar design, electrical work, roofing, tax treatment and incentive eligibility depend on your property, utility, state and personal circumstances.</p><p>Always verify prices, incentives, tariffs and code requirements with official sources and qualified professionals before signing contracts or starting work. Calculator outputs are estimates based on your inputs and stated assumptions, never guarantees of savings or performance.</p>"),
]
def build_static():
    for slug,title,desc,content in STATIC:
        body = f'''{crumbs([(title,None)])}<div class="wrap narrow"><p class="eyebrow">Information</p>
<h1>{esc(title)}</h1>{banner({"about":"hero","authors":"team","editorial-policy":"plans","corrections-policy":"dashboard","advertising-disclosure":"city","privacy-policy":"server","cookie-policy":"headphones","terms":"finance","disclaimer":"grid"}.get(slug,"hero"), alt=title)}<div class="prose">{content}</div><p class="meta">Last updated: {TODAY}</p>{newsletter()}</div>'''
        write_page(f"/{slug}/", shell(title,desc,f"/{slug}/",body,
            schema=breadcrumb_schema([(title,None)],f"/{slug}/"),kind="page",keywords=title))
    body = f'''{crumbs([("Contact",None)])}<div class="wrap narrow"><p class="eyebrow">Information</p>
<h1>Contact Solar Discovery</h1>{banner("team", alt="Team working together with laptops - Contact")}
<p class="lede">Contact details and form delivery are not connected yet. We do not publish a fake email address, phone number or postal address.</p>
<form class="calc" data-demo aria-label="Contact form (not yet connected)">
<label for="c-name">Your name</label><input id="c-name" type="text" autocomplete="name">
<label for="c-email">Your email</label><input id="c-email" type="email" autocomplete="email">
<label for="c-topic">Topic</label><select id="c-topic"><option>Correction</option><option>Editorial question</option><option>Advertising</option><option>Other</option></select>
<label for="c-msg">Message</label><input id="c-msg" type="text">
<p style="margin-top:18px"><button class="btn green" type="submit">Send message</button></p>
<p class="form-note" aria-live="polite">This form is not yet connected, so messages cannot be sent yet.</p></form>
<p>For corrections, see the <a href="/corrections-policy/">Corrections Policy</a>.</p>{newsletter()}</div>'''
    write_page("/contact/", shell("Contact","Contact Solar Discovery. Form delivery is not connected yet and no fake contact details are published.","/contact/",body,kind="page",keywords="contact"))
    # HTML sitemap built after all pages: placeholder filled in finalize()
    # 404
    body = f'''<div class="wrap narrow" style="padding-top:40px"><p class="eyebrow">404</p>
<h1>That page drifted behind a cloud</h1>{banner("panels-sky", alt="Solar panel rows under a bright blue sky")}
<p class="lede">The page you requested does not exist or has moved. Search the site or start from a popular category.</p>
<form class="hero-search" action="/search/" method="get" role="search" style="border:1px solid var(--border)">
<label class="meta" for="nf-q" style="position:absolute;left:-9999px">Search</label>
<input id="nf-q" name="q" type="search" placeholder="Search Solar Discovery"><button class="btn green" type="submit">Search</button></form>
<div class="chips">{''.join(f'<a class="chip" href="/{c}/">{esc(CATS[c][0])}</a>' for c in CAT_ORDER)}</div>
<p><a class="btn green" href="/">Back to homepage</a></p></div>'''
    write_page("/404.html", shell("Page Not Found","The requested page could not be found on Solar Discovery. Search or browse categories.","/404.html",body,noindex=True,kind="404"))

def finalize():
    # HTML sitemap (exclude search and 404)
    listed = [p for p in PAGES if p[3] not in ("search","404")]
    groups = {}
    for path,title,desc,kind,kw in listed: groups.setdefault(kind,[]).append((path,title))
    labels = {"home":"Home","category":"Categories","subcategory":"Topics","article":"Articles","tool":"Tools","states":"State Guides","state":"State Guides","page":"Information"}
    sections = ""
    for kind in ["home","category","subcategory","article","tool","states","state","page"]:
        if kind not in groups: continue
        links = "".join(f'<li><a href="{p}">{esc(t)}</a></li>' for p,t in sorted(groups[kind],key=lambda x:x[1]))
        sections += f"<h2>{labels.get(kind,kind.title())}</h2><ul>{links}</ul>"
    body = f'''{crumbs([("Sitemap",None)])}<div class="wrap narrow"><p class="eyebrow">Information</p>
<h1>Sitemap</h1>{banner("usa-night", alt="Satellite view of the United States at night - Sitemap")}<p class="lede">Every public page on Solar Discovery, grouped for browsing.</p><div class="prose">{sections}</div></div>'''
    write_page("/sitemap/", shell("Sitemap","A complete HTML sitemap of Solar Discovery categories, topics, articles, tools and information pages.","/sitemap/",body,kind="page",keywords="sitemap"))
    # Search index
    index = [{"title":t,"url":p,"category":labels.get(k,k.title()),"desc":d,"keywords":kw}
             for p,t,d,k,kw in PAGES if k not in ("search","404")]
    # XML sitemaps
    art_dates = {f"/articles/{a[0]}/": article_date_iso(a) for a in ARTICLES}
    latest_mod = max(art_dates.values()) if art_dates else "2026-12-26"
    def urlset(paths):
        urls = "".join(f"<url><loc>{BASE}{p}</loc><lastmod>{art_dates.get(p,latest_mod)}</lastmod></url>" for p in paths)
        return f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>'
    all_paths = [p for p,t,d,k,kw in PAGES if k not in ("search","404")]
    art_paths = [p for p,t,d,k,kw in PAGES if k=="article"]
    cat_paths = [p for p,t,d,k,kw in PAGES if k in ("category","subcategory")]
    page_paths = [p for p in all_paths if p not in art_paths and p not in cat_paths]
    for name,paths in [("sitemap-articles.xml",art_paths),("sitemap-categories.xml",cat_paths),("sitemap-pages.xml",page_paths)]:
        with open(os.path.join(ROOT,name),"w",encoding="utf-8") as f: f.write(urlset(paths))
    idx = "".join(f"<sitemap><loc>{BASE}/{n}</loc><lastmod>{latest_mod}</lastmod></sitemap>"
                  for n in ["sitemap-articles.xml","sitemap-categories.xml","sitemap-pages.xml"])
    with open(os.path.join(ROOT,"sitemap.xml"),"w",encoding="utf-8") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?><sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{idx}</sitemapindex>')
    csp = ("default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; "
           "img-src 'self' data: https://images.unsplash.com https://thumb.wikimedia.org; "
           "connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'self'")
    redirects = [{"source": r["photo"][0], "destination": r["photo_src"], "permanent": False}
                 for r in RICH_ARTICLES.values() if r.get("photo_src") and r.get("photo", [""])[0].startswith("/assets/thumbnails/")]
    vercel = {"cleanUrls": True, "trailingSlash": True, "redirects": redirects,
              "headers": [{"source": "/(.*)", "headers": [
                  {"key": "Content-Security-Policy", "value": csp},
                  {"key": "X-Content-Type-Options", "value": "nosniff"},
                  {"key": "Referrer-Policy", "value": "strict-origin-when-cross-origin"},
                  {"key": "X-Frame-Options", "value": "SAMEORIGIN"},
                  {"key": "Permissions-Policy", "value": "camera=(), microphone=(), geolocation=()"}]}]}
    with open(os.path.join(ROOT,"vercel.json"),"w",encoding="utf-8") as f:
        f.write(json.dumps(vercel, indent=2))
    with open(os.path.join(ROOT,"robots.txt"),"w",encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nDisallow: /search/\nSitemap: {BASE}/sitemap.xml\n")
    os.makedirs(os.path.join(ROOT,"assets"),exist_ok=True)
    for name,content in [("styles.css",CSS),("app.js",JS),("calculators.js",CALC_JS),("favicon.svg",FAVICON),
                         ("logo.svg",LOGO.replace('class="logo-mark"','xmlns="http://www.w3.org/2000/svg"')),
                         ("search-index.json",json.dumps(index))]:
        with open(os.path.join(ROOT,"assets",name),"w",encoding="utf-8") as f: f.write(content)
    return len(all_paths), len(index)

def write_docs(page_count):
    docs = os.path.join(ROOT,"docs"); os.makedirs(docs,exist_ok=True)
    sub_count = sum(len(CATS[c][4]) for c in CAT_ORDER)
    readme = f"""# Solar Discovery

Explore Solar. Understand Energy. Discover the Future.

A premium educational publication about solar energy for readers in the United States: panels, batteries, electric mobility, products, appliances, technology, renewable energy, practical guides and discoveries.

## What is built

- Static site generated by `generate.py` (Python 3, no dependencies, no build step at deploy time).
- 9 categories, {sub_count} subcategory topic pages, {len(ARTICLES)} articles, {len(GLOSSARY)} glossary terms.
- 5 working calculators (savings, panel count, battery sizer, daily load, tilt helper), battery comparison, product finder, myth vs fact, searchable glossary, site search.
- USA state guides for 8 states with verification steps and last-verified dates.
- SEO: unique titles and meta descriptions, canonicals, Open Graph, JSON-LD (Organization, WebSite, Article, FAQPage, BreadcrumbList), sitemap index with article/category/page sitemaps, robots.txt, custom 404, noindex search page.
- Design: Deep Forest Green #123D32, Solar Green #63A66B, Warm White #FAFAF6, Charcoal #202722, Solar Gold #E8B84A, Soft Grey #EEF1ED. Manrope headings, Inter body, Lora editorial emphasis, with system fallbacks. Dark/light toggle, sticky header with dropdowns, mobile menu, search overlay, scroll reveal, reading progress, reduced-motion respected.
- AdSense-ready placeholder slots only. No ad account, analytics ID or newsletter backend is connected, and none is faked.

## Regenerate

    python3 generate.py

This rewrites all HTML, assets, sitemaps and docs in this folder. Edit content data at the top of `generate.py` (categories, articles, glossary, states), never the generated HTML by hand.

## Deploy

Static hosting. On Vercel: import the GitHub repository, framework preset Other, no build command, output directory the repository root. Connect the real domain, then update the BASE constant in `generate.py` to the production origin and regenerate so canonicals and sitemaps match.

## Pending (needs real credentials or decisions)

Server CMS and database, authentication and roles, newsletter backend with double opt-in, contact form delivery, GA4, Search Console, AdSense, GTM and Bing verification, real domain. See `docs/` and `DEVELOPMENT_STATUS.md`.
"""
    status = f"""# Development Status

Last generated: {TODAY}

## Built and verified locally

- Pages in sitemap: {page_count}
- Categories: 9; subcategory topic pages: {sub_count}
- Articles: {len(ARTICLES)} total (50 launch articles plus daily programme articles from December 30, 2026)
- Calculators: 5 working (savings, panel count, battery sizer, daily load, tilt helper)
- Glossary terms: {len(GLOSSARY)}
- State guides: 8 (CA, TX, FL, AZ, NY, NV, CO, NJ)
- Tools: battery comparison, product finder, myth vs fact, site search with overlay
- Static pages: about, authors, contact, editorial policy, corrections policy, advertising disclosure, privacy, cookie, terms, disclaimer, HTML sitemap, custom 404

## Not implemented (pending real credentials, never faked)

- Live: GitHub repo infothetahirabbas-gith/solar (main, auto-deploy) and Vercel production https://solar-discovery-steel.vercel.app, plain-URL verified December 26, 2026.
- Custom domain: not connected yet. Canonicals use the production Vercel origin in `generate.py` (BASE); update and regenerate when a custom domain is connected.
- Server CMS, PostgreSQL database, authentication and roles (Administrator, Editor, Author, Contributor): data model and Prisma draft in `docs/`.
- Newsletter backend and double opt-in: signup UI is labelled not connected.
- Contact form delivery: form UI is labelled not connected; no fake email, phone or address is published.
- GA4, Google Search Console, AdSense, GTM, Bing Webmaster: integration points documented in `docs/analytics-and-ads.md`; no IDs invented.
- Analytics dashboard: none. Editor's Picks are labelled editorial selection, not popularity.

## Editorial rules in force

No fabricated statistics, prices, savings, incentives, product specs, reviews or author credentials. Costs and incentives content teaches verification with official sources. Calculators use reader inputs only and label estimates. Em dash count target: 0 across all output.
"""
    architecture = """# Architecture and Data Model

## Current architecture

Static generation: `generate.py` holds structured content data (categories, subcategories, articles, glossary, states) and templates, and writes plain HTML, CSS and JavaScript. Hosting needs no server runtime, which keeps deployment reliable, fast and crawlable. Search runs client-side over `assets/search-index.json`. Calculators run entirely in the browser.

## Future CMS data model

When credentials exist, move content into PostgreSQL behind a CMS with these entities:

- Category: id, slug, name, nav label, description, icon, sort order, seo title, seo description.
- Subcategory: id, category id, slug, name, description, sort order, seo fields.
- Article: id, slug, title, subtitle, category id, subcategory id, author id, status (draft, in review, scheduled, published, archived), published at, updated at, body, excerpt, reading time, seo fields, canonical override, featured flag.
- Author: id, display name, slug, bio, role, avatar media id. No fabricated personas: real people or the Editorial Team.
- Tag and ArticleTag: many-to-many topical labels.
- Media: id, url, alt text (required), caption, credit, width, height.
- Redirect: id, from path, to path, status code, created at.
- NewsletterSubscriber: id, email, status (pending, confirmed, unsubscribed), consent timestamp, source, double opt-in token hash.
- AdPlacement: id, key, page type, position, enabled, network slot id (filled only with a real account).
- Setting: key, value, updated by, updated at. Secrets live in environment variables, never in the database or repo.
- User and Role: Administrator, Editor, Author, Contributor with least-privilege permissions.

See `prisma-schema-draft.prisma` for a starting schema. It is a draft for planning, not a running database.
"""
    prisma = """// Draft only. No database is connected. Requires a real DATABASE_URL.
generator client { provider = "prisma-client-js" }
datasource db { provider = "postgresql"; url = env("DATABASE_URL") }

enum Role { ADMINISTRATOR EDITOR AUTHOR CONTRIBUTOR }
enum ArticleStatus { DRAFT IN_REVIEW SCHEDULED PUBLISHED ARCHIVED }
enum SubscriberStatus { PENDING CONFIRMED UNSUBSCRIBED }

model User { id String @id @default(cuid()); email String @unique; name String; role Role @default(CONTRIBUTOR); articles Article[]; createdAt DateTime @default(now()) }
model Author { id String @id @default(cuid()); slug String @unique; displayName String; bio String?; articles Article[] }
model Category { id String @id @default(cuid()); slug String @unique; name String; description String; sortOrder Int @default(0); subcategories Subcategory[]; articles Article[] }
model Subcategory { id String @id @default(cuid()); slug String; name String; description String; categoryId String; category Category @relation(fields: [categoryId], references: [id]); articles Article[]; @@unique([categoryId, slug]) }
model Article { id String @id @default(cuid()); slug String @unique; title String; subtitle String?; body String; excerpt String; status ArticleStatus @default(DRAFT); categoryId String; category Category @relation(fields: [categoryId], references: [id]); subcategoryId String?; subcategory Subcategory? @relation(fields: [subcategoryId], references: [id]); authorId String?; author Author? @relation(fields: [authorId], references: [id]); editorId String?; editor User? @relation(fields: [editorId], references: [id]); publishedAt DateTime?; updatedAt DateTime @updatedAt; tags ArticleTag[] }
model Tag { id String @id @default(cuid()); slug String @unique; name String; articles ArticleTag[] }
model ArticleTag { articleId String; tagId String; article Article @relation(fields: [articleId], references: [id]); tag Tag @relation(fields: [tagId], references: [id]); @@id([articleId, tagId]) }
model Media { id String @id @default(cuid()); url String; altText String; caption String?; credit String? }
model Redirect { id String @id @default(cuid()); fromPath String @unique; toPath String; statusCode Int @default(301) }
model NewsletterSubscriber { id String @id @default(cuid()); email String @unique; status SubscriberStatus @default(PENDING); consentAt DateTime?; source String?; createdAt DateTime @default(now()) }
model AdPlacement { id String @id @default(cuid()); key String @unique; pageType String; position String; enabled Boolean @default(false); slotId String? }
model Setting { key String @id; value String; updatedAt DateTime @updatedAt }
"""
    env_example = """# Placeholder names only. Never commit real secrets.
DATABASE_URL=
AUTH_SECRET=
NEXT_PUBLIC_SITE_URL=
GA4_MEASUREMENT_ID=
GTM_CONTAINER_ID=
ADSENSE_PUBLISHER_ID=
GOOGLE_SITE_VERIFICATION=
BING_SITE_VERIFICATION=
NEWSLETTER_PROVIDER_API_KEY=
CONTACT_FORM_PROVIDER_API_KEY=
"""
    workflow = """# Editorial Workflow

1. Pitch: topic, reader intent, category and subcategory, primary sources to consult.
2. Research: gather facts from primary sources (energy.gov, nrel.gov, eia.gov, energystar.gov, irs.gov, epa.gov, manufacturer datasheets). Note anything time-sensitive.
3. Outline: H2 and H3 structure, comparison table or callouts where they add value, FAQ only where it helps.
4. Draft: original writing in American English. No invented statistics, prices, specs, reviews or quotes.
5. Fact check: every number traced to a source or removed; costs and incentives framed as factors plus verification steps.
6. Safety and legal read: no unsafe DIY electrical guidance; disclaimers where money or safety is involved.
7. SEO pass: unique title, meta description, slug, internal links to category, subcategory, glossary and tools.
8. Accessibility pass: heading order, alt text, link text that makes sense out of context.
9. Publish: set date, author byline (Editorial Team unless a real author), reading time, related articles.
10. Maintain: re-verify state guides and incentive content on a schedule; publish corrections openly per the Corrections Policy.
"""
    ads = """# Analytics and Advertising Integration Points

Nothing here is connected yet. No IDs are invented in code.

## AdSense placement map (placeholders in the static build)

- Homepage: one reserved slot after Latest Solar Discoveries.
- Category pages: one reserved slot after the article grid.
- Articles: one in-body slot after Key Ideas, one sidebar slot on desktop.
- Controls design for launch: labelled Advertisement, visually separated from editorial, reserved height to prevent layout shift, no ads disguised as navigation or download buttons, density capped per page, disabled on legal and contact pages.

## Analytics points

- GA4: add the measurement ID via environment or template constant once a real property exists; load after consent where required.
- Google Search Console and Bing Webmaster: verify by DNS or meta tag once the real domain is connected; submit sitemap.xml.
- GTM: optional container for tag management once accounts exist.
- AdSense: apply only after the site is live on its real domain with policy pages complete; approval is never promised.

## Security, accessibility, performance notes

- Static output: no server attack surface at launch; future CMS must hash passwords, enforce roles, and keep secrets in environment variables.
- Accessibility: semantic landmarks, skip link, focus-visible outlines, aria labels on controls and visuals, keyboard-operable search overlay and menus, reduced-motion support, responsive from 320px upward.
- Performance: no external images or fonts are required to render; CSS and JS are small local files; ad slots reserve space. Measure with Lighthouse after deployment rather than claiming scores now.
"""
    deploy = """# Deployment Instructions

1. Push this folder to the GitHub repository `solar` under the owner account.
2. In Vercel, import the repository. Framework preset: Other. Build command: none. Output directory: repository root.
3. Deploy and verify the plain production URL: homepage, one category, one article, one calculator, search, sitemap.xml, robots.txt, 404.
4. Connect the real domain. Update BASE in generate.py to the production origin, regenerate, push, and re-verify canonicals and sitemaps.
5. Then, with real credentials only: Search Console and Bing verification, GA4, newsletter provider, contact form delivery, AdSense application.

## Known limitations

Static launch: no CMS, accounts, comments, newsletter delivery, contact delivery or analytics. Search is client-side over a generated index. Canonicals use a placeholder origin until the real domain is set. Content library is the 50-article launch set plus daily programme articles from December 30, 2026 (daily_articles.py); subcategories without a dedicated article yet carry substantive guidance and honestly labelled related articles.
"""
    files = {"README.md":readme,"DEVELOPMENT_STATUS.md":status}
    for name,content in files.items():
        with open(os.path.join(ROOT,name),"w",encoding="utf-8") as f: f.write(content)
    for name,content in [("architecture-and-data-model.md",architecture),("prisma-schema-draft.prisma",prisma),
                         (".env.example",env_example),("editorial-workflow.md",workflow),
                         ("analytics-and-ads.md",ads),("deployment.md",deploy)]:
        with open(os.path.join(docs,name),"w",encoding="utf-8") as f: f.write(content)

def main():
    # Clean generated output but keep generator sources
    for entry in os.listdir(ROOT):
        if entry in ("generate.py","daily_articles.py"): continue
        p = os.path.join(ROOT,entry)
        shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    build_home(); build_categories(); build_articles(); build_tools(); build_glossary_search_states(); build_static()
    page_count, index_count = finalize()
    write_docs(page_count)
    total_files = sum(len(fs) for _,_,fs in os.walk(ROOT))
    total_bytes = sum(os.path.getsize(os.path.join(r,f)) for r,_,fs in os.walk(ROOT) for f in fs)
    print(f"pages_in_sitemap={page_count} search_index={index_count} articles={len(ARTICLES)} "
          f"categories={len(CAT_ORDER)} subcategories={sum(len(CATS[c][4]) for c in CAT_ORDER)} "
          f"glossary={len(GLOSSARY)} files={total_files} bytes={total_bytes}")

if __name__ == "__main__":
    main()
