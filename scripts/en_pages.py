# -*- coding: utf-8 -*-
"""English site pages (clean English, independent of Chinese data strings)."""
from products import C, SERIES, PARTS, all_models
from scenes import SCENES, SOLUTIONS, SERVICES, CASES, RESOURCES, CLUSTERS

SER = {
 "ASL": dict(vin="380/400 V, 3-phase + N, 50 Hz", vout="440 V / 60 Hz (400 V / 50 Hz configurable)", topo="IGBT AC-DC-AC double conversion (diode rectifier + SPWM inverter)",
             apps=["Bulk carriers and general cargo vessels", "Ferries and ro-ro passenger ships", "Inland river and coastal cargo ships", "Fishing vessels and harbour craft"],
             note="Typical choice for berths serving 10–500 kVA vessels where a low-voltage connection is preferred."),
 "ASH": dict(vin="10 kV / 6.6 kV, 50 Hz", vout="6.6 kV / 60 Hz or 11 kV / 60 Hz", topo="Cascaded power cells with phase-shifting rectifier (low harmonic)",
             apps=["Cruise ships and large ro-pax vessels", "Container ships from 8,000 TEU", "LNG carriers and large tankers", "Shipyard mooring test and offshore bases"],
             note="For high-power berths where low-voltage cables would be impractical to handle."),
 "ASM": dict(vin="380/400 V, 3-phase + N, 50 Hz", vout="440 V / 60 Hz or 400 V / 50 Hz", topo="IGBT double conversion integrated in a container",
             apps=["Ship repair yards and dry docks", "Temporary and seasonal berths", "Offshore support and wind O&M bases", "Shipyard mooring and quay tests"],
             note="Containerised design for fast deployment where berths or vessels change frequently."),
 "ASF": dict(vin="380 V, 3-phase, 50 Hz", vout="400 Hz, 115 V phase / 200 V line", topo="High-frequency SPWM static conversion (AC-DC-AC)",
             apps=["Naval auxiliaries and patrol craft", "Aircraft and helicopter ground support", "Shipboard 400 Hz equipment testing", "Shipyard and workshop 400 Hz supply"],
             note="400 Hz static ground power for naval, aviation and special-purpose applications."),
}
PARTS_EN = {
 "shore-power-cabinet": ("Cabinet construction, IP54 protection, C5-M coating and forced-air cooling for 10–2000 kVA converters."),
 "isolation-transformer": ("Dyn11 isolation transformer for ship-to-shore potential separation, voltage matching and fault current limitation."),
 "shore-socket-box": ("Socket box with multiple plug configurations, mechanical interlock, IP66/IP67 enclosure and earthing terminals."),
 "shore-plug-socket": ("Quick plug and socket in 63–800 A ratings with silver-plated contacts and long insertion life."),
 "cable-management-system": ("Reel, festoon and trolley systems to store, pay out and protect heavy shore connection cables."),
 "seamless-transfer": ("Synchronising unit with voltage, frequency and phase-angle check, short-time paralleling and reverse-power protection."),
 "metering-billing": ("Class 0.5S metering, time-of-use tariffs, data upload and reconciliation reports for shore power billing."),
 "monitoring-system": ("SCADA monitoring with graded alarms, remote diagnostics and Modbus / Ethernet interfaces to terminal systems."),
 "harmonic-filter": ("12-pulse / 24-pulse phase-shifting rectifiers, active front end and hybrid filters for port power quality."),
 "anti-corrosion": ("C5-M coating system, sealed drainage and heater-thermostat control for salt-spray and condensation environments."),
 "distribution-cabinet": ("Incoming, bus-tie and outgoing feeder configuration with coordinated protection settings."),
}
SCENE_TEXT = {
 "cruise-terminal": "Cruise terminals handle vessels with very large hotel loads and short turnaround windows. High-voltage shore power with multiple parallel converters, synchronising and cruise-specific socket interfaces is the practical route.",
 "container-terminal": "Container terminals need high power for reefers, ventilation and ship systems during loading. HV shore power with 24-pulse or AFE input keeps harmonic distortion acceptable on the terminal network.",
 "bulk-terminal": "Bulk terminals usually serve a mix of handy-size and panamax bulkers. A low-voltage shore power converter in 315–630 kVA covers most calls, with a socket box positioned for easy truck-free access.",
 "ro-ro-terminal": "Ro-ro and ro-pax vessels have large ventilation loads and frequent short calls. Low-voltage shore power with quick connection and simple operation keeps turnaround times intact.",
 "ferry-terminal": "Ferries on fixed routes call several times a day, so the system must be robust and simple. 160–400 kVA low-voltage units with mechanical interlocked socket boxes work well.",
 "shipyard": "Ship repair yards serve vessels at different berths and stages of work. Containerised or mobile shore power units can be relocated as vessels move between quay, pier and anchorage.",
 "dry-dock": "In dry dock, vessel systems are tested before flooding. A low-voltage shore power unit with configurable frequency supports dock trials and habitability loads.",
 "shipyard-mooring": "Mooring tests require stable, controllable power at high capacity. HV shore power with parallel units provides a stiff voltage source for machinery and system tests.",
 "naval-port": "Naval bases require quiet, low-signature power. 400 Hz static converters supply sensitive ship systems, while low-frequency shore power covers hotel loads at the berth.",
 "offshore": "Offshore support and wind O&M bases operate varying vessel types with fluctuating schedules. Modular HV or LV units with parallel capability fit these demands.",
 "lng-terminal": "LNG terminals and gas carriers demand high power and strict safety procedures. HV shore power with certified connection sequences, gas-area rules and redundancy is required.",
 "inland-port": "Inland ports serve many small vessels with limited budgets. Standardised 100–250 kVA low-voltage shore power stations with plug-and-play socket boxes keep costs down.",
 "fishing-port": "Fishing ports have many small boats and tight margins. Small-capacity shore power units with shared socket pillars and simple metering make the economics work.",
 "marina": "Marinas serve yachts and small craft with modest loads. Small shore power pillars with metering and residual current protection are the typical solution.",
 "chemical-terminal": "Chemical and oil terminals require explosion-protected arrangements and strict earthing. Shore power design must follow the terminal's hazardous-area classification.",
 "reefer-yard": "Reefer yards concentrate many refrigeration loads. A dedicated shore power distribution with substantial capacity and harmonic control supports both ships and containers.",
}
SOL_TEXT = {
 "50hz-to-60hz": "Most ocean-going vessels are built for 440 V / 60 Hz while many port grids run at 50 Hz. The converter rectifies the 50 Hz supply and regenerates a regulated 60 Hz output, independent of grid frequency.",
 "60hz-to-50hz": "Vessels built for 60 Hz operating in 50 Hz regions, or 50 Hz vessels calling at 60 Hz terminals, need frequency conversion in the opposite direction. The same double-conversion platform covers both cases.",
 "hv-shore-power": "HV shore power (6.6 kV / 11 kV) is used where berth power exceeds about 500–630 kVA. It reduces cable weight and current, enabling practical connection of large vessels.",
 "lv-shore-power": "LV shore power (380/440 V) suits smaller vessels and terminals with existing low-voltage capacity. It requires less civil work and simpler maintenance.",
 "retrofit": "Legacy terminals often lack space and documentation. A staged retrofit starts with a survey, then a modular converter, socket box and cable route that fit existing structures.",
 "oil-to-electric": "Converting a berth from oil-fired auxiliary generation to shore power reduces local emissions and noise. The key is matching vessel load, connection method and metering arrangements.",
 "seamless-transfer": "Seamless transfer uses a synchronising unit to parallel the converter with the ship generator briefly, transfer load and then open the generator breaker without interrupting supply.",
 "system-design": "System design defines capacity, voltage, frequency, protection and layout from vessel load lists and berth data, and produces the single-line diagram and equipment schedule.",
 "cruise-shore-power": "Cruise terminals need multi-megawatt HV systems, parallel converters, synchronising and cruise-specific sockets, plus a connection procedure agreed with each operator.",
 "shipyard-power": "Shipyards need movable power for docks, piers and quays. Containerised converters with quick connections provide testing and hotel power at changing locations.",
 "naval-power": "Naval facilities use 400 Hz converters for sensitive equipment and low-frequency shore power for berth loads, with high availability and low acoustic signature.",
 "offshore-power": "Offshore bases and wind O&M ports need modular systems that adapt to changing fleets; parallel HV or LV units with remote monitoring suit this model.",
 "inland-power": "Inland ports benefit from standardised low-voltage stations and shared socket pillars that serve many small vessels with low installation cost.",
 "cold-ironing": "Cold ironing means switching off the vessel's auxiliary generators at berth and running on shore power. The system covers converter, connection, protection and metering.",
 "container-shore-power": "Container terminals combine ship power and reefer load. A coordinated HV/LV design with harmonic control avoids overloading terminal transformers.",
 "ro-ro-shore-power": "Ro-ro terminals need fast, repeatable connections for frequent calls; low-voltage converters with robust socket boxes and clear procedures work best.",
}
SERVICE_TEXT = {
 "selection": ["Vessel load list review and diversity analysis", "Capacity, voltage and frequency matching", "Single-unit or parallel configuration with margin check", "Written selection note and equipment list"],
 "design": ["Single-line diagram and equipment schedule", "Protection, earthing and interlock concept", "Layout, cable route and foundation drawing input", "Interface coordination with terminal and vessel"],
 "installation": ["Site supervision and installation guidance", "Cable termination, earthing and sealing checks", "Power-on checks and parameter configuration", "Snag list and completion records"],
 "commissioning": ["Insulation, earthing and phase-sequence tests", "No-load and load tests at stepped load levels", "Protection, interlock and transfer sequence tests", "Acceptance report and test records"],
 "maintenance": ["Periodic inspection of filters, fans and heaters", "Thermal checks of terminals and busbars", "Protection setting verification", "Annual insulation test and report"],
 "spare-parts": ["Recommended spare parts list by system", "Genuine fans, filters, contactors, fuses and boards", "Consumables for coastal environments", "Dispatch by project schedule"],
 "training": ["Operating procedure walkthrough", "Normal start, stop and transfer sequences", "Alarm handling and emergency actions", "Hands-on session with operator cards"],
 "warranty": ["Warranty terms per contract", "Remote diagnosis and telephone support", "On-site response for covered faults", "Root cause report and corrective action"],
}
CASE_TEXT = {
 "cruise-2x2000": ("A cruise berth was required to supply 11 kV / 60 Hz vessels with uninterrupted transfer from ship generators. Two 2000 kVA HV converters were installed in parallel for redundancy.",
   ["Large single-berth demand with parallel load sharing", "Short call windows needing fast connection", "Vessel already equipped for 11 kV / 60 Hz"],
   ["Two HV converters in parallel with mutual standby", "Synchronising unit with reverse-power protection", "11 kV socket and cable management package"],
   ["11 kV / 60 Hz supply with seamless transfer", "Stable load sharing between parallel units"]),
 "container-1250": ("A container terminal upgraded a legacy berth to serve larger ships, retaining the existing low-voltage distribution for smaller calls.",
   ["Limited space for new equipment", "Mixed fleet with different frequency requirements", "Harmonic limits on the terminal network"],
   ["1250 kVA HV converter with phase-shifting rectifier", "Socket box placed for crane-free access", "Metering and monitoring integrated with terminal system"],
   ["Larger vessels connected at the upgraded berth", "Harmonics within agreed limits"]),
 "bulk-630": ("A bulk terminal added shore power at a general cargo berth serving handy-size bulkers with hotel and ventilation loads.",
   ["Tight berth schedule", "Budget constrained by low call frequency", "Salt-spray exposure of outdoor equipment"],
   ["630 kVA low-voltage converter with C5-M coating", "IP66 socket box near the berth edge", "Simple metering for internal cost allocation"],
   ["Quieter berth and less auxiliary running", "Operators trained on a one-page procedure"]),
 "ro-ro-400": ("A ro-pax terminal required power for frequent short calls with large ventilation demand.",
   ["Frequent connections every day", "Passenger comfort during turnaround", "Mixed vessel types"],
   ["400 kVA low-voltage converter", "Mechanically interlocked socket box", "Seamless transfer option"],
   ["Fast, repeatable connection", "Reduced noise at the terminal"]),
 "shipyard-mobile": ("A repair yard needed power at several berths and docks. Containerised units were used so power could follow the vessel.",
   ["Changing work locations", "Varying vessel systems", "Temporary installation constraints"],
   ["630 kVA containerised converter", "Heavy-duty cable reel", "Configurable output 50/60 Hz"],
   ["Single unit serving multiple locations", "Short set-up time"]),
 "shipyard-mooring": ("A shipyard mooring test required a stiff 1000 kVA supply with stable voltage for machinery tests.",
   ["Large motor starting during tests", "Need for accurate voltage and frequency", "Temporary test schedule"],
   ["1000 kVA HV shore power converter", "Test mode with adjustable frequency", "Temporary cable route and protection"],
   ["Stable supply through stepped load tests", "Test records issued for the vessel"]),
 "naval-400hz": ("A naval base needed quiet 400 Hz power for ship systems and sensitive equipment.",
   ["Low acoustic signature", "High reliability", "400 Hz 115/200 V interface"],
   ["160 kVA 400 Hz static converter", "Redundant modules", "Shielded output distribution"],
   ["Quiet berth power", "Stable 400 Hz output"]),
 "inland-100": ("An inland port installed shared shore power for small cargo vessels.",
   ["Many small vessels with low budgets", "Simple operation by non-specialist staff", "Outdoor installation"],
   ["100 kVA low-voltage converter", "Shared socket pillar", "Simple metering"],
   ["Lower berth emissions", "Low operating cost"]),
 "lng-1600": ("An LNG terminal required 1600 kVA HV shore power under strict safety rules.",
   ["Hazardous area procedures", "High power demand", "Redundancy requirements"],
   ["1600 kVA HV converter with redundancy", "Certified connection sequence", "Earthing and protection coordination"],
   ["Compliant connection process", "Reliable supply for gas carriers"]),
 "offshore-1000": ("An offshore base needed modular power for support vessels and wind O&M craft.",
   ["Mixed fleet and schedules", "Outdoor coastal environment", "Remote monitoring"],
   ["2 × 630 kVA low-voltage converters", "Parallel capability", "Remote monitoring system"],
   ["Flexible capacity matching fleet", "Remote alarms reduce site visits"]),
}

def _en_series(code):
    s = next(x for x in SERIES if x["code"] == code)
    return s, SER[code]

def _faq_html(B, qas):
    return B["faq_html"](qas, True)


def series(B, s):
    esc, SITE = B["esc"], B["SITE"]
    d = SER[s["code"]]; caps = s["caps"]
    crumb = [("Home", "/en/"), ("Products", "/en/products/"), (s["en"], "")]
    body = B["banner"](s["en"], f"{caps[0]}–{caps[-1]} kVA · {d['vin']} → {d['vout']}", crumb, s["img"])
    rows = "".join(f'<tr><td><a href="/en/products/{s["code"].lower()}-{c}kva/">{s["code"]}-{c}</a></td><td>{c} kVA</td><td>{esc(s["vin"] + " " + s["fin"]) if False else d["vin"]}</td><td>{esc(d["vout"])}</td></tr>' for c in caps)
    body += f'''<section class="sec" style="padding-bottom:20px"><div class="wrap"><div class="pd"><div class="gal"><div class="main"><img id="mainimg" src="/img/{s['gallery'][0]}.webp" alt="{esc(s['en'])}" width="800" height="600"></div><div class="thumbs">{''.join(f'<img src="/img/{g}.webp" data-big="/img/{g}.webp" alt="{esc(s["en"])}" loading="lazy">' for g in s["gallery"])}</div></div>
<div class="pinfo"><h2>{esc(s["en"])}</h2><div class="tag">{esc(s["summary_en"])}</div><div class="kv"><div><b>Capacity</b><span>{caps[0]}–{caps[-1]} kVA</span></div><div><b>Input</b><span>{esc(d["vin"])}</span></div><div><b>Output</b><span>{esc(d["vout"])}</span></div><div><b>Topology</b><span>{esc(d["topo"])}</span></div></div>
<div class="btns"><a class="btn o" href="/en/contact/">Request a Quote</a><a class="btn" href="/en/downloads/">Download Catalog</a></div></div></div></div></section>'''
    body += f'''<section class="sec" style="padding-top:10px"><div class="wrap"><div class="prose"><p class="lead">{esc(s["summary_en"])}</p>
<p>{esc(d["note"])} Output voltage and frequency are set independently of the port grid, so the vessel receives a stable supply even when the onshore network fluctuates. Input power factor is kept at 0.95 or higher, and 12-pulse, 24-pulse or active front end rectifiers are available for weaker port networks.</p>
<h2>How it works</h2><p>The input rectifier converts the port supply to DC. The DC link filters and stabilises it, and the inverter regenerates AC at the set voltage and frequency. Voltage and frequency loops keep output accuracy within about ±1% and ±0.1 Hz. A touchscreen HMI provides local control, and Modbus RTU/TCP is optional.</p>
<h2>Models and electrical data</h2><div class="tbl-wrap"><table class="tb"><thead><tr><th>Model</th><th>Rated capacity</th><th>Input</th><th>Output</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note">Values are series ranges. Each model page gives estimated currents, breaker reference and dimensions. Custom voltages and capacities are available on request.</p>
<h2>Selection guidance</h2><p>Calculate the vessel's simultaneous active load, divide by the power factor (about 0.8–0.85) and by the load factor (0.8–0.9), add 15–20% margin and round up to the next rating. Check starting current if large motors are started direct-on-line. For parallel or standby operation, specify it at order stage so busbars and control logic are prepared in the factory.</p>
<h2>Typical applications</h2><ul class="ul">{''.join(f'<li>{esc(a)}</li>' for a in d["apps"])}</ul>
<h2>Coastal installation</h2><p>Converters are built with IP54 protection (IP55 optional), C5-M coating and stainless fasteners. Heaters with a thermostat prevent condensation when the unit is idle. Cable entries are sealed after termination, and maintenance access of at least 800 mm is recommended around the cabinet.</p>
<h2>Delivery and testing</h2><p>Each unit undergoes insulation resistance, dielectric, no-load, load, overload, protection and interlock tests before shipment, with a factory test report. On site, commissioning covers phase sequence, output settings, protection settings, interlock checks and stepped load tests.</p>
<h2>FAQ</h2>{_faq_html(B, [("Can the output voltage and frequency be changed after installation?", "Yes, within the design range the output can be set on the HMI, for example 440 V/60 Hz or 400 V/50 Hz. Confirm the vessel requirements at order stage."), ("What is the difference between this converter and a standard VFD?", "A VFD drives a motor and optimises motor control. A shore power converter supplies a whole ship's distribution network and is designed for low distortion, low output impedance, high overload, ship-to-shore protection coordination and unattended coastal sites.")])}
</div></div></section>''' + B["cta_band"]("en") + f'<section class="sec alt" style="padding-top:0"><div class="wrap">{B["inquiry_form"]("en")}</div></section>'
    ld = [B["crumb_ld"]([("Home", "/en/"), ("Products", "/en/products/"), (s["en"], f"/en/products/{s['slug']}/")]),
          {"@context": "https://schema.org", "@type": "Product", "name": s["en"], "sku": s["code"], "brand": {"@type": "Brand", "name": "Kejia Electric"}, "description": s["summary_en"],
           "offers": {"@type": "Offer", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": SITE + f"/en/products/{s['slug']}/"}}]
    B["write"](f"/en/products/{s['slug']}/", B["page"]("en", f"/products/{s['slug']}/", f"{s['en']} | {caps[0]}–{caps[-1]} kVA Shore Power Converter", s["summary_en"], body, f"{s['kw_en']}, shore power converter", ld, banner=s["img"]))
    B["add_url"](SITE + f"/en/products/{s['slug']}/", "0.8", "weekly")


def model(B, m):
    esc, SITE = B["esc"], B["SITE"]
    s = m["series"]; cap = m["cap"]; code = m["code"]; d = SER[s["code"]]
    vi = round(cap * 1000 / (1.732 * 400), 1); vo = round(cap * 1000 / (1.732 * (440 if s["code"] != "ASF" else 200)), 1)
    brk = B["std_breaker"](vi)
    body = B["banner"](f"{code} {cap} kVA {s['en']}", f"{cap} kVA · {d['vin']} → {d['vout']}", [("Home", "/en/"), ("Products", "/en/products/"), (s["en"], f"/en/products/{s['slug']}/"), (code, "")], s["img"])
    body += f'''<section class="sec" style="padding-bottom:20px"><div class="wrap"><div class="pd"><div class="gal"><div class="main"><img src="/img/{s['gallery'][0]}.webp" alt="{esc(code)}" width="800" height="600"></div></div>
<div class="pinfo"><h2>{code} {cap} kVA</h2><div class="tag">{esc(s["en"])}</div><div class="kv"><div><b>Model</b><span>{code}</span></div><div><b>Capacity</b><span>{cap} kVA</span></div><div><b>Input current</b><span>≈ {vi} A</span></div><div><b>Output current</b><span>≈ {vo} A</span></div></div>
<div class="btns"><a class="btn o" href="/en/contact/">Request a Quote</a><a class="btn lt" style="background:#eef5fc;color:#0057a6" href="/en/products/{s['slug']}/">View Series</a></div></div></div></div></section>
<section class="sec" style="padding-top:10px"><div class="wrap"><div class="prose">
<p class="lead">The {code} is a {cap} kVA shore power converter in the {s['code']} series, converting {esc(d['vin'])} port power into {esc(d['vout'])} for vessels at berth.</p>
<p>Estimated line currents are about {vi} A on the input side and {vo} A on the output side for a three-phase load; a {brk} A incoming breaker is suggested for pre-selection. The converter can carry roughly {int(cap*0.68)} kW of active load continuously at a power factor of 0.8 and a load factor of 0.85; confirm with the vessel load list and check starting current if large motors are started direct-on-line.</p>
<h2>Technical data</h2><div class="tbl-wrap"><table class="tb"><thead><tr><th>Item</th><th>Value</th></tr></thead><tbody>
<tr><td>Rated capacity</td><td>{cap} kVA</td></tr><tr><td>Input</td><td>{esc(d['vin'])}</td></tr><tr><td>Output</td><td>{esc(d['vout'])}</td></tr><tr><td>Topology</td><td>{esc(d['topo'])}</td></tr>
<tr><td>Output accuracy</td><td>Voltage ±1%, frequency ±0.1 Hz</td></tr><tr><td>Efficiency</td><td>≥ 96% at rated load</td></tr><tr><td>Input power factor</td><td>≥ 0.95</td></tr><tr><td>Overload</td><td>110% continuous, 125% for 1 minute</td></tr><tr><td>Protection</td><td>IP54 (IP55 optional)</td></tr><tr><td>Cooling</td><td>Forced air</td></tr><tr><td>Communication</td><td>Modbus RTU / TCP (optional)</td></tr><tr><td>Finish</td><td>C5-M coating, stainless fasteners</td></tr>
</tbody></table></div>
<h2>Selection notes</h2><p>Compare with the next size in the series if the calculated load exceeds about {int(cap*0.85)} kVA, if the vessel mix includes larger ships, or if several large motors start together. For parallel operation or standby, mention it at order stage.</p>
<h2>Installation</h2><p>Allow a flat, load-bearing foundation with about 800 mm clearance for doors and cable entry. Outdoor installations should have a rain canopy, a raised plinth and drainage. Check cable ampacity and voltage drop; keep terminal voltage drop below 5% on low-voltage systems.</p>
<h2>Delivery, testing and support</h2><p>Factory tests include insulation, dielectric, no-load, load, overload, protection and interlock checks. Site commissioning covers phase sequence, settings, interlocks and load steps. Our engineers support with drawings, commissioning guidance and operator training.</p>
<h2>FAQ</h2>{_faq_html(B, [(f"How much active power can the {code} supply?", f"About {int(cap*0.68)} kW continuously at 0.8 power factor and 0.85 load factor. A load list and starting check are recommended."), ("Can the unit operate in parallel with another converter?", "Yes, when specified at order stage. Parallel busbars, current sharing and master-slave logic are configured in the factory.")])}
</div></div></section>''' + B["cta_band"]("en") + f'<section class="sec alt" style="padding-top:0"><div class="wrap">{B["inquiry_form"]("en", title=f"RFQ {code}")}</div></section>'
    ld = [B["crumb_ld"]([("Home", "/en/"), ("Products", "/en/products/"), (s["en"], f"/en/products/{s['slug']}/"), (code, f"/en/products/{m['slug']}/")]),
          {"@context": "https://schema.org", "@type": "Product", "name": f"{code} {cap} kVA {s['en']}", "sku": code, "brand": {"@type": "Brand", "name": "Kejia Electric"}, "description": f"{code} {cap} kVA shore power converter"}]
    B["write"](f"/en/products/{m['slug']}/", B["page"]("en", f"/products/{m['slug']}/", f"{code} {cap} kVA {s['en']} | Shore Power Converter", f"{code} {cap} kVA shore power converter: {d['vin']} input, {d['vout']} output, efficiency ≥96%, IP54, C5-M coating.", body, f"{cap} kVA shore power converter, {code}", ld, banner=s["img"]))
    B["add_url"](SITE + f"/en/products/{m['slug']}/", "0.6", "weekly")


def part(B, p):
    esc, SITE = B["esc"], B["SITE"]
    crumb = [("Home", "/en/"), ("Products", "/en/products/"), (p["en"], "")]
    tag = PARTS_EN.get(p["slug"], "Shore power system component")
    body = B["banner"](p["en"], tag, crumb, p["img"])
    body += f'''<section class="sec" style="padding-bottom:10px"><div class="wrap"><div class="pd"><div class="gal"><div class="main"><img src="/img/{p['img']}.webp" alt="{esc(p['en'])}"></div></div>
<div class="pinfo"><h2>{esc(p['en'])}</h2><div class="tag">{esc(tag)}</div><div class="btns"><a class="btn o" href="/en/contact/">Request a Quote</a><a class="btn" href="/en/products/">All Products</a></div></div></div></div></section>
<section class="sec" style="padding-top:10px"><div class="wrap"><div class="prose"><p class="lead">{esc(tag)}</p>
<h2>Role in the shore power chain</h2><p>A shore power system is more than a converter. Power flows from the terminal incoming switch through the converter and this component to the vessel, with protection, earthing, metering and interlocks at each interface. Selecting the component to match converter output, socket type and site conditions is what makes the system operable.</p>
<h2>Matching and selection</h2><p>Match rated current to the converter output, with margin for overload and parallel operation. Confirm voltage, frequency, protection class and interface type with the vessel side. For outdoor coastal sites, specify IP-rated enclosures, C5-M coating and stainless fasteners, and plan access for operation and maintenance.</p>
<h2>Installation and checks</h2><ul class="ul"><li>Reliable earthing and equipotential bonding</li><li>Correct cable entry direction with sealed entries</li><li>Mechanical and electrical interlocks tested before energisation</li><li>Labels and operation cards visible at the point of use</li><li>Heater and thermostat checked for anti-condensation</li></ul>
<h2>Maintenance</h2><p>Inspect appearance, fasteners, sealing and coating every quarter; check insulation and earthing annually. Keep contacts clean and dry, and replace worn seals promptly. Coastal salt spray shortens the life of untreated parts, so touch-up painting is worthwhile.</p>
<h2>FAQ</h2>{_faq_html(B, [("How do I choose the current rating?", "Take the converter rated output current with 1.25 margin, or the parallel system total current, then confirm the mating plug and socket ratings on both sides."), ("Can this component be supplied for an existing system?", "Yes. Send the converter model, single-line diagram and socket type, and we will confirm compatibility and dimensions.")])}
</div></div></section>''' + B["cta_band"]("en") + f'<section class="sec alt" style="padding-top:0"><div class="wrap">{B["inquiry_form"]("en")}</div></section>'
    B["write"](f"/en/products/{p['slug']}/", B["page"]("en", f"/products/{p['slug']}/", f"{p['en']} | Shore Power Component", tag, body, f"{p['en']} shore power component", [B["crumb_ld"]([("Home", "/en/"), ("Products", "/en/products/"), (p["en"], f"/en/products/{p['slug']}/")])], banner=p["img"]))
    B["add_url"](SITE + f"/en/products/{p['slug']}/", "0.6", "weekly")


def products_hub(B):
    esc, SITE = B["esc"], B["SITE"]
    cards = "".join(f'<a class="card" href="/en/products/{s["slug"]}/"><div class="ph"><img src="/img/{s["img"]}.webp" alt="{esc(s["en"])}" loading="lazy"></div><div class="bd"><div class="k">{s["caps"][0]}–{s["caps"][-1]} kVA</div><h3>{esc(s["en"])}</h3><p>{esc(s["summary_en"])}</p><div class="go">View details →</div></div></a>' for s in SERIES)
    parts = "".join(f'<a class="card" href="/en/products/{p["slug"]}/"><div class="ph"><img src="/img/{p["img"]}.webp" alt="{esc(p["en"])}" loading="lazy"></div><div class="bd"><h3>{esc(p["en"])}</h3><p>{esc(PARTS_EN.get(p["slug"], "Shore power component"))}</p><div class="go">View details →</div></div></a>' for p in PARTS)
    body = B["banner"]("Shore Power Products", "Four converter lines and twelve key components covering the complete ship-to-shore power chain", [("Home", "/en/"), ("Products", "")], "p-asl-1")
    body += f'<section class="sec alt" style="padding-top:10px"><div class="wrap"><div class="sh"><small>Product Lines</small><h2>Four <span>Product Lines</span></h2></div><div class="grid g4">{cards}</div></div></section>'
    body += f'<section class="sec"><div class="wrap"><div class="sh"><small>Components</small><h2>Key <span>Components</span></h2><p>A shore power system combines conversion, isolation, connection, transfer, metering and monitoring.</p></div><div class="grid g4">{parts}</div></div></section>'
    body += '<section class="sec"><div class="wrap"><div class="prose" style="max-width:980px"><h2>How to use this catalogue</h2><p>Start with the four converter lines: low voltage ASL for 10–500 kVA vessels, high voltage ASH for 630–2000 kVA berths and large ships, containerised ASM for shipyards and temporary berths, and ASF 400 Hz static power for naval and aviation use. Each series page lists capacity steps, input and output, topology and selection guidance; each model page adds estimated currents, breaker reference and dimensions.</p><p>Then select the matching components: isolation transformer, socket box, cable management, seamless transfer, metering, monitoring, harmonic mitigation and corrosion protection. Supplying the complete chain from one source simplifies interface responsibility and spare parts management.</p><p>For projects with parallel units, seamless transfer or billing, tell us at the enquiry stage so that busbars, control logic and protection settings are prepared in the factory.</p></div></div></section>'
    B["write"]("/en/products/", B["page"]("en", "/products/", "Shore Power Products | LV & HV Converters, Mobile & 400Hz Units", "Shore power product range: low voltage 10–500 kVA, high voltage 630–2000 kVA, containerised 100–630 kVA and 400 Hz 30–200 kVA, plus isolation transformers, socket boxes and monitoring.", body, "shore power supply, shore power products, HVSC, LVSC", [B["crumb_ld"]([("Home", "/en/"), ("Products", "/en/products/")])], banner="p-asl-1"))
    B["add_url"](SITE + "/en/products/", "0.8", "weekly")


def scene(B, sc):
    esc, SITE = B["esc"], B["SITE"]
    s = next(x for x in SERIES if x["slug"] == sc["series"]); d = SER[s["code"]]
    txt = SCENE_TEXT.get(sc["slug"], "Shore power for this scenario follows the same engineering logic: establish vessel load, select voltage and frequency, configure connection and protection.")
    body = B["banner"](f"{sc['en']} Shore Power", "Recommended configuration, scope and engineering notes", [("Home", "/en/"), ("Applications", "/en/applications/"), (sc["en"], "")], sc["img"])
    body += f'''<section class="sec"><div class="wrap"><div class="prose"><p class="lead">{txt}</p>
<h2>Scenario profile</h2><div class="tbl-wrap"><table class="pt"><tbody><tr><th>Typical product line</th><td><a href="/en/products/{s['slug']}/">{esc(s['en'])}</a></td></tr><tr><th>Capacity range</th><td>{s['caps'][0]}–{s['caps'][-1]} kVA</td></tr><tr><th>Input</th><td>{esc(d['vin'])}</td></tr><tr><th>Output</th><td>{esc(d['vout'])}</td></tr></tbody></table></div>
<h2>Typical scope of supply</h2><ul class="ul"><li>Shore power converter with isolation transformer</li><li>Incoming and outgoing distribution with protection</li><li>Socket box and cable management at the berth</li><li>Earthing, surge protection and emergency stop</li><li>Metering, monitoring and interlocks</li><li>Optional synchronising unit for seamless transfer</li></ul>
<h2>Engineering notes</h2><p>Confirm capacity from the vessel load list rather than simple summation: divide simultaneous active power by power factor and load factor, add 15–20% margin and round up to the standard rating. Verify transformer and incoming switch headroom at the terminal.</p><p>For coastal sites, specify IP54 (IP55 optional) enclosures, C5-M coating and anti-condensation heaters. Plan cable route and socket position to avoid vehicle traffic and standing water, and keep low-voltage terminal drop below 5%.</p>
<h2>Operation and training</h2><p>Write a short operating procedure covering pre-arrival checks, plug insertion and energisation, load monitoring, disconnection and emergency actions. Train operators before the first vessel connection, and review the procedure after the first few calls.</p>
<h2>FAQ</h2>{_faq_html(B, [(f"What capacity is typical for {sc['en'].lower()}?", f"The {s['code']} series spans {s['caps'][0]}–{s['caps'][-1]} kVA. Select the step above the calculated demand with 15–20% margin."), ("Can the system be expanded later?", "Yes, if planned at order stage: parallel interface, spare feeder and space for a second converter can be reserved.")])}
</div></div></section>''' + B["cta_band"]("en") + f'<section class="sec alt" style="padding-top:0"><div class="wrap">{B["inquiry_form"]("en")}</div></section>'
    B["write"](f"/en/applications/{sc['slug']}/", B["page"]("en", f"/applications/{sc['slug']}/", f"{sc['en']} Shore Power | Configuration and Scope", f"{sc['en']} shore power: typical configuration, capacity range {s['caps'][0]}–{s['caps'][-1]} kVA and engineering notes.", body, f"{sc['en']} shore power, cold ironing", [B["crumb_ld"]([("Home", "/en/"), ("Applications", "/en/applications/"), (sc["en"], f"/en/applications/{sc['slug']}/")])], banner=sc["img"]))
    B["add_url"](SITE + f"/en/applications/{sc['slug']}/", "0.6", "weekly")


def solution(B, x):
    esc, SITE = B["esc"], B["SITE"]
    s = next(y for y in SERIES if y["slug"] == x["series"]); d = SER[s["code"]]
    txt = SOL_TEXT.get(x["slug"], "This solution combines a shore power converter with matching connection, protection and metering equipment.")
    body = B["banner"](x["en"], "Principle, scope, implementation and acceptance", [("Home", "/en/"), ("Solutions", "/en/solutions/"), (x["en"], "")], x["img"])
    body += f'''<section class="sec"><div class="wrap"><div class="prose"><p class="lead">{txt}</p>
<h2>System composition</h2><ul class="ul"><li>Incoming switchgear and protection on the terminal side</li><li>Shore power converter, with isolation transformer where required</li><li>Outgoing distribution, socket box and cable management</li><li>Earthing, surge protection and emergency stop circuit</li><li>Metering, monitoring and ship-to-shore interlocks</li><li>Synchronising unit and reverse-power protection for seamless transfer</li></ul>
<h2>Implementation steps</h2><ol class="steps"><li>Survey the berth, grid capacity and vessel mix</li><li>Calculate capacity and confirm voltage and frequency</li><li>Issue single-line diagram, equipment list and layout</li><li>Manufacture, factory test and deliver equipment</li><li>Install, commission, test and train operators</li></ol>
<h2>Interface with the port network</h2><p>Check transformer capacity, incoming switch rating and short-circuit level before ordering. Where shore power shares a transformer with cranes or reefer sockets, assess voltage and harmonic impact; 12-pulse, 24-pulse or active front end rectifiers can be specified. Protection on shore and ship sides should be coordinated to avoid nuisance tripping.</p>
<h2>Deliverables and schedule</h2><p>Typical deliverables include single-line diagram, equipment schedule, foundation and cable drawings, factory test reports, commissioning records, protection settings, O&amp;M manual and training records. Depending on scope, delivery takes roughly 4–8 weeks after drawing approval, with 1–3 weeks for installation and 1–2 weeks for commissioning.</p>
<h2>Recommended equipment</h2><p><a href="/en/products/{s['slug']}/">{esc(s['en'])}</a> ({s['caps'][0]}–{s['caps'][-1]} kVA), plus isolation transformer, socket box, cable management, metering and monitoring as required.</p>
<h2>FAQ</h2>{_faq_html(B, [("What information do you need for a proposal?", "Vessel types and load list, voltage and frequency, berth layout, upstream transformer and switch data, and whether seamless transfer or billing is required."), ("Can this solution be phased?", "Yes. Phase one can serve primary berths with space, bus and feeder provisions reserved for later expansion.")])}
</div></div></section>''' + B["cta_band"]("en") + f'<section class="sec alt" style="padding-top:0"><div class="wrap">{B["inquiry_form"]("en")}</div></section>'
    B["write"](f"/en/solutions/{x['slug']}/", B["page"]("en", f"/solutions/{x['slug']}/", f"{x['en']} | Shore Power Solution", txt, body, f"{x['en']}, shore power solution", [B["crumb_ld"]([("Home", "/en/"), ("Solutions", "/en/solutions/"), (x["en"], f"/en/solutions/{x['slug']}/")])], banner=x["img"]))
    B["add_url"](SITE + f"/en/solutions/{x['slug']}/", "0.6", "weekly")


def service(B, v):
    esc, SITE = B["esc"], B["SITE"]
    items = SERVICE_TEXT.get(v["slug"], ["Technical review and recommendation", "Documentation and records", "On-site support when required"])
    body = B["banner"](v["en"], "Scope, process and deliverables", [("Home", "/en/"), ("Service", "/en/service/"), (v["en"], "")], v["img"])
    body += f'''<section class="sec"><div class="wrap"><div class="prose"><p class="lead">Our {v['en'].lower()} service helps terminal operators, shipyards and design institutes reduce risk at the stage where it matters most.</p>
<h2>Scope of work</h2><ul class="ul">{''.join(f'<li>{esc(i)}</li>' for i in items)}</ul>
<h2>Process</h2><ol class="steps"><li>Share vessel, berth and grid information</li><li>Engineers review and calculate</li><li>Issue findings, drawing or test record</li><li>Review with your team and close actions</li></ol>
<h2>Deliverables</h2><p>Written notes, drawings, checklists or test reports as applicable. Remote support is available worldwide; on-site attendance can be scheduled around the project programme.</p>
<h2>FAQ</h2>{_faq_html(B, [("What data is needed to start?", "Vessel type, voltage and frequency, load list, berth layout and single-line diagram are enough for a first review."), ("Is this service available outside China?", "Yes. We support overseas projects with English documentation and remote or on-site commissioning.")])}
</div></div></section>''' + B["cta_band"]("en") + f'<section class="sec alt" style="padding-top:0"><div class="wrap">{B["inquiry_form"]("en")}</div></section>'
    B["write"](f"/en/service/{v['slug']}/", B["page"]("en", f"/service/{v['slug']}/", f"{v['en']} | Shore Power Service", f"{v['en']} for shore power projects.", body, f"{v['en']}, shore power service", [B["crumb_ld"]([("Home", "/en/"), ("Service", "/en/service/"), (v["en"], f"/en/service/{v['slug']}/")])], banner=v["img"]))
    B["add_url"](SITE + f"/en/service/{v['slug']}/", "0.5", "monthly")


def case(B, c):
    esc, SITE = B["esc"], B["SITE"]
    s = next(y for y in SERIES if y["slug"] == c["series"]); sc = next((z for z in SCENES if z["slug"] == c["scene"]), None)
    intro, chs, sols, res = CASE_TEXT.get(c["slug"], (f"A {c['cap']} shore power configuration for this type of project.", ["Site and interface constraints"], ["Matched converter and connection package"], ["Reliable shore power at berth"]))
    body = B["banner"](c["en"], f"{c['cap']} · {s['en']}", [("Home", "/en/"), ("Cases", "/en/cases/"), (c["en"], "")], c["img"])
    body += f'''<section class="sec"><div class="wrap"><div class="prose"><p class="lead">{esc(intro)}</p>
<img src="/img/{c['img']}.webp" alt="{esc(c['en'])}" style="border-radius:6px" loading="lazy">
<h2>Project context</h2><p>The design inputs are the vessel load, voltage and frequency, berth layout, upstream grid capacity and the required transfer method. Capacity of {c['cap']} was established from the load list with 15–20% margin and rounded to the standard rating.</p>
<h2>Challenges</h2><ul class="ul">{''.join(f'<li>{esc(x)}</li>' for x in chs)}</ul>
<h2>Solution</h2><ul class="ul">{''.join(f'<li>{esc(x)}</li>' for x in sols)}</ul>
<h2>Results</h2><ul class="ul">{''.join(f'<li>{esc(x)}</li>' for x in res)}</ul>
<h2>Lessons learned</h2><p>Confirm vessel interface, socket type and protection settings before manufacturing; plan cable route, foundation and drainage during the survey; test interlocks and transfer sequences with the vessel before handover; and train operators with simple one-page procedure cards.</p>
<p class="note">This is an anonymised reference template. Capacities and configurations illustrate the approach; actual project data is subject to contract and authorisation.</p></div></div></section>''' + B["cta_band"]("en")
    B["write"](f"/en/cases/{c['slug']}/", B["page"]("en", f"/cases/{c['slug']}/", f"{c['en']} | Shore Power Case", esc(intro), body, "shore power case", [B["crumb_ld"]([("Home", "/en/"), ("Cases", "/en/cases/"), (c["en"], f"/en/cases/{c['slug']}/")])], banner=c["img"]))
    B["add_url"](SITE + f"/en/cases/{c['slug']}/", "0.5", "monthly")


RES_EN = {
 "glossary": ("Shore Power Glossary", "Shore power, cold ironing and alternative maritime power refer to supplying a berthed vessel from the shore instead of its auxiliary generators. This glossary lists the terms buyers, designers and crews meet in specifications and standards.", ["Shore power / cold ironing / AMP: the supply of electrical power from shore to a berthed vessel.", "HVSC: high voltage shore connection system, commonly associated with IEC 80005.", "LVSC: low voltage shore connection system.", "SSN: ship-to-shore connection signal interface for safety interlocks.", "Isolation transformer: separates ship and shore earthing systems and limits fault current."], [("Is cold ironing the same as shore power?", "Yes, cold ironing is an older term for switching off ship's auxiliary engines at berth and connecting to shore power.")]),
 "faq": ("Shore Power FAQ", "Answers to common questions on selection, capacity, connection, harmonics, corrosion, acceptance and maintenance.", ["Capacity is calculated from simultaneous active load divided by power factor and load factor, plus margin.", "Check starting current if large motors start direct-on-line.", "Confirm socket type, voltage, frequency and protection with the vessel side before ordering.", "Plan for harmonic mitigation if the port network is weak.", "Use C5-M coating, IP54 or higher enclosures and anti-condensation heaters at coastal sites."], [("How much does a shore power system cost?", "Cost depends on capacity, voltage level, scope (transformer, socket box, cable, installation) and site work. Share your load list and berth data for a budgetary proposal.")]),
 "capacity-calculator": ("Shore Power Capacity Calculator", "Estimate the required converter rating from active load, power factor and load factor.", ["Enter total simultaneous active power in kW.", "Use 0.8–0.85 for the power factor of a ship's hotel load.", "Use 0.8–0.9 for the load factor, lower when reefer load dominates.", "Add 15–20% margin and round up to the next standard rating."], [("Can I order directly from the calculator result?", "No. The result is an estimate for pre-selection; an engineer should confirm it against the load list, starting current and voltage drop.")]),
 "hv-vs-lv": ("HV vs LV Shore Power", "Choosing between low voltage and high voltage shore power depends on berth capacity, vessel types, space and maintenance capability.", ["LV: lower equipment cost, simpler maintenance, but heavy cables and short reach.", "HV: smaller cable, quicker connection, better for cruise and large container ships.", "Rule of thumb: around 500 kVA per berth is a practical break-even range.", "Phase the design so HV can be added later if vessels grow."], [("Is HV always better for large terminals?", "HV is usual above about 630 kVA, but LV can still suit smaller berths in the same terminal.")]),
 "converter-vs-generator": ("Shore Power vs Ship Generators", "A comparison of converter shore power and on-board diesel generation covering emissions, noise, power quality and cost.", ["Shore power removes emissions and noise at the berth.", "Output is stable in voltage and frequency, improving comfort and equipment life.", "Economics depend on tariff, port tariffs, call duration and utilisation.", "Use actual call records for payback calculations."], [("Does shore power always cost less?", "Usually, but it depends on local electricity and fuel prices and utilisation. Calculate with real call records.")]),
 "standards": ("Shore Power Standards", "An overview of the standards framework for shore power connections, connectors and safety.", ["IEC 80005 covers high voltage shore connection systems.", "IEC 62613 covers ship-to-shore connectors.", "Local port and vessel rules may add requirements.", "Always confirm the applicable edition and clauses in the contract."], [("Are IEC standards mandatory?", "They are international consensus standards; mandatory status depends on local regulation and contract requirements.")]),
 "wiring": ("Shore Power Wiring Explained", "How the single-line structure, interlocks and connection signals work together.", ["Typical LV chain: incoming switch, converter, transformer, outgoing feeder, socket box, ship receiving panel.", "Connection signals must confirm plug engagement, earthing and readiness before closing.", "Synchronising and reverse-power protection are needed for paralleling.", "Keep as-built drawings updated after any change."], [("What signals are needed before closing?", "Plug engaged, earth connected, cable healthy, ship panel ready and emergency stop circuit healthy.")]),
 "checklist": ("Shore Power Acceptance Checklist", "Items to verify before handover and energisation of a shore power system.", ["Certificates, test reports and as-built drawings", "Insulation and earthing tests", "Phase sequence, voltage and frequency accuracy", "Overload and protection operation", "Socket interlock and emergency stop tests", "Metering, monitoring and heater checks"], [("What if an item fails?", "Record it, set a correction deadline and re-test. Safety-related items must pass before the system is used.")]),
 "carbon": ("Fuel Saving and Emission Calculation", "How to estimate fuel savings, emission reductions and payback for a shore power project.", ["Fuel saved = auxiliary consumption per hour × hours on shore power.", "Emissions = fuel saved × emission factors, noting the source.", "Payback = total investment ÷ annual net saving.", "Test scenarios for utilisation, fuel price and electricity price."], [("How can the estimate be made credible?", "Base it on actual call records and metered energy, and state the assumptions.")]),
 "ship-receiving": ("Ship Receiving Equipment", "What a vessel needs to receive shore power safely and how to organise the retrofit.", ["Receiving panel rated for the shore supply", "Compatible socket and cable", "Protection coordinated with the shore side", "Interlock signals and operating procedure", "Classification society and port requirements"], [("Can a vessel use shore power without modification?", "Only if capacity, voltage, frequency, socket and protection already match; otherwise an adapter or retrofit is needed.")]),
 "buying-guide": ("Shore Power Buying Guide", "A practical guide to specifying, comparing and contracting a shore power system.", ["Define vessel types, voltage, frequency and capacity first.", "Use the same specification and scope for every quotation.", "Compare total cost including transformer, socket, cable, installation and commissioning.", "State acceptance criteria, warranty, training and spare parts in the contract."], [("Why do quotations differ so much?", "Usually because scope differs: transformer, socket box, cable, installation, metering or tax may or may not be included.")]),
 "selection-guide": ("Shore Power Selection Guide", "A step-by-step approach to choosing a shore power converter.", ["Confirm voltage, frequency and phase on the vessel.", "Prepare the hotel load list.", "Calculate kVA with power factor, load factor and margin.", "Check motor starting and voltage drop.", "Decide single or parallel, indoor or outdoor.", "Coordinate protection on both sides."], [("What is most often overlooked?", "Motor starting current and the vessel interface are the two most common causes of problems.")]),
}
RES_EN_FAQ = {}


def resource(B, r):
    esc, SITE = B["esc"], B["SITE"]
    name, lead, bullets, faqs = RES_EN.get(r["slug"], (r["en"], "Shore power technical resource.", [], []))
    extra = ""
    if r["slug"] == "capacity-calculator":
        extra = '''<div class="tool" id="capcalc"><form id="ccf"><div><label>Total active load (kW)</label><input name="kw" type="number" value="300"></div><div><label>Power factor</label><input name="cos" type="number" value="0.8" step="0.01"></div><div><label>Load factor</label><input name="load" type="number" value="0.85" step="0.05"></div><div><label>Formula</label><input value="kVA = kW ÷ PF ÷ load factor" readonly></div><div class="out" id="ccout"></div></form></div>'''
    body = B["banner"](name, "Technical resource for shore power projects", [("Home", "/en/"), ("Resources", "/en/resources/"), (name, "")], "ws-7")
    body += f'''<section class="sec"><div class="wrap"><div class="prose" style="max-width:980px"><p class="lead">{esc(lead)}</p>{extra}
<h2>Key points</h2><ul class="ul">{''.join(f'<li>{esc(b)}</li>' for b in bullets)}</ul>
<h2>How to use this resource</h2><p>Use the points above as a checklist in internal reviews, technical specifications or vendor comparisons. For a specific project, send the vessel type, load list, berth conditions and single-line diagram; our engineers can return calculation notes, equipment schedule suggestions and a budgetary proposal.</p>
<h2>FAQ</h2>{_faq_html(B, faqs)}</div></div></section>''' + B["cta_band"]("en") + f'<section class="sec alt" style="padding-top:0"><div class="wrap">{B["inquiry_form"]("en")}</div></section>'
    B["write"](f"/en/resources/{r['slug']}/", B["page"]("en", f"/resources/{r['slug']}/", f"{name} | Shore Power Resources", lead, body, "shore power resources", [B["crumb_ld"]([("Home", "/en/"), ("Resources", "/en/resources/"), (name, f"/en/resources/{r['slug']}/")])], banner="ws-7"))
    B["add_url"](SITE + f"/en/resources/{r['slug']}/", "0.5", "monthly")


def resources_hub(B):
    esc, SITE = B["esc"], B["SITE"]
    cards = "".join(f'<a class="card" href="/en/resources/{r["slug"]}/"><div class="bd"><h3>{esc(RES_EN.get(r["slug"], (r["en"],))[0])}</h3><p>{esc(RES_EN.get(r["slug"], (r["en"], "Technical resource"))[1])}</p><div class="go">View →</div></div></a>' for r in RESOURCES)
    body = B["banner"]("Technical Resources", "Calculator, FAQ, glossary, checklist, standards and buying guides for shore power projects", [("Home", "/en/"), ("Resources", "")], "ws-7")
    body += f'<section class="sec"><div class="wrap"><div class="grid g4">{cards}</div></div></section>'
    body += '<section class="sec"><div class="wrap"><div class="prose" style="max-width:980px"><h2>Where to start</h2><p>If you are planning a project, read the selection guide and capacity calculator first, then the buying guide. If you are reviewing a tender, the acceptance checklist and standards notes are most useful. If you operate a system, the FAQ and maintenance-related solution pages answer day-to-day questions.</p><p>All resources are general technical references. Specific projects should follow the design documents, standards and contract technical agreement.</p></div></div></section>' + B["cta_band"]("en")
    B["write"]("/en/resources/", B["page"]("en", "/resources/", "Shore Power Resources | Tools, FAQ and Guides", "Shore power technical resources: capacity calculator, FAQ, glossary, acceptance checklist and standards notes.", body, "shore power resources", [B["crumb_ld"]([("Home", "/en/"), ("Resources", "/en/resources/")])], banner="ws-7"))
    B["add_url"](SITE + "/en/resources/", "0.6", "weekly")


def applications_hub(B):
    esc, SITE = B["esc"], B["SITE"]
    cards = "".join(f'<a class="card" href="/en/applications/{sc["slug"]}/"><div class="ph"><img src="/img/{sc["img"]}.webp" alt="{esc(sc["en"])}" loading="lazy"></div><div class="bd"><h3>{esc(sc["en"])}</h3><p>{esc(SCENE_TEXT.get(sc["slug"], "").split(".")[0])}.</p><div class="go">View →</div></div></a>' for sc in SCENES)
    body = B["banner"]("Shore Power Applications", "16 port and vessel scenarios with recommended converter line, scope and engineering notes", [("Home", "/en/"), ("Applications", "")], "hero-1")
    body += f'<section class="sec"><div class="wrap"><div class="grid g4">{cards}</div></div></section>'
    body += '<section class="sec"><div class="wrap"><div class="prose" style="max-width:980px"><h2>Matching the system to the terminal</h2><p>Cruise and container terminals are dominated by high voltage systems, bulk, ro-ro and inland terminals by low voltage units, and shipyards by containerised or mobile converters that move with the vessel. Naval and special berths add 400 Hz static power.</p><p>Each scenario page follows the same structure: profile, typical scope, engineering notes and FAQ. Use the scope list as a starting point for your own equipment schedule, then adjust capacity and quantities to berth count, vessel mix and site conditions.</p></div></div></section>' + B["cta_band"]("en")
    B["write"]("/en/applications/", B["page"]("en", "/applications/", "Shore Power Applications | Cruise, Container, Shipyard, Naval", "Shore power application scenarios across cruise terminals, container and bulk terminals, ro-ro, shipyards, dry docks, naval ports, offshore, LNG and inland ports.", body, "shore power applications, cold ironing", [B["crumb_ld"]([("Home", "/en/"), ("Applications", "/en/applications/")])], banner="hero-1"))
    B["add_url"](SITE + "/en/applications/", "0.7", "weekly")


def solutions_hub(B):
    esc, SITE = B["esc"], B["SITE"]
    cards = "".join(f'<a class="card" href="/en/solutions/{x["slug"]}/"><div class="ph"><img src="/img/{x["img"]}.webp" alt="{esc(x["en"])}" loading="lazy"></div><div class="bd"><h3>{esc(x["en"])}</h3><p>{esc(SOL_TEXT.get(x["slug"], "").split(".")[0])}.</p><div class="go">View →</div></div></a>' for x in SOLUTIONS)
    body = B["banner"]("Shore Power Solutions", "16 solutions from frequency conversion and voltage selection to retrofit, seamless transfer and system design", [("Home", "/en/"), ("Solutions", "")], "hero-2")
    body += f'<section class="sec"><div class="wrap"><div class="grid g3">{cards}</div></div></section>'
    body += '<section class="sec"><div class="wrap"><div class="prose" style="max-width:980px"><h2>From concept to commissioning</h2><p>Solutions describe how a system is composed and implemented, while product pages describe equipment ratings. Read them together: for example, the 50 Hz to 60 Hz solution pairs with the ASL low voltage series for smaller berths and the ASH high voltage series for large ships.</p><p>Each solution page covers composition, implementation steps, grid interface, deliverables and FAQ, so technical and commercial readers can both find what they need.</p></div></div></section>' + B["cta_band"]("en")
    B["write"]("/en/solutions/", B["page"]("en", "/solutions/", "Shore Power Solutions | 50/60 Hz Conversion, HV Retrofit, Seamless Transfer", "Shore power solutions: 50 Hz to 60 Hz conversion, HV and LV retrofit, legacy terminal upgrade, oil-to-electric, seamless transfer and system design.", body, "shore power solutions, cold ironing system", [B["crumb_ld"]([("Home", "/en/"), ("Solutions", "/en/solutions/")])], banner="hero-2"))
    B["add_url"](SITE + "/en/solutions/", "0.7", "weekly")


def services_hub(B):
    esc, SITE = B["esc"], B["SITE"]
    cards = "".join(f'<a class="card" href="/en/service/{v["slug"]}/"><div class="ph"><img src="/img/{v["img"]}.webp" alt="{esc(v["en"])}" loading="lazy"></div><div class="bd"><h3>{esc(v["en"])}</h3><p>{esc(SERVICE_TEXT.get(v["slug"], ["Technical support"])[0])}</p><div class="go">View →</div></div></a>' for v in SERVICES)
    body = B["banner"]("Service & Support", "Selection, design, commissioning, acceptance, O&M, spare parts, training and warranty", [("Home", "/en/"), ("Service", "")], "ws-5")
    body += f'<section class="sec"><div class="wrap"><div class="grid g4">{cards}</div></div></section>'
    body += '<section class="sec"><div class="wrap"><div class="prose" style="max-width:980px"><h2>Support across the project lifecycle</h2><p>Most project risk sits in the early decisions: capacity, voltage level and interface. Our selection and design services aim to settle those before equipment is ordered. During construction and commissioning we support installation checks, protection settings, interlock tests and load trials. After handover, maintenance, spare parts, training and warranty response keep the system in service.</p><p>Services can be included in the equipment contract or arranged separately after commissioning.</p></div></div></section>' + B["cta_band"]("en")
    B["write"]("/en/service/", B["page"]("en", "/service/", "Shore Power Service & Support | Commissioning, O&M, Spare Parts", "Full lifecycle shore power service: sizing, system design, installation, commissioning, acceptance, maintenance, spare parts and training.", body, "shore power service", [B["crumb_ld"]([("Home", "/en/"), ("Service", "/en/service/")])], banner="ws-5"))
    B["add_url"](SITE + "/en/service/", "0.6", "monthly")


def cases_hub(B):
    esc, SITE = B["esc"], B["SITE"]
    cards = "".join(f'<a class="card" href="/en/cases/{c["slug"]}/"><div class="ph"><img src="/img/{c["img"]}.webp" alt="{esc(c["en"])}" loading="lazy"></div><div class="bd"><div class="k">{esc(c["cap"])}</div><h3>{esc(c["en"])}</h3><p>{esc(CASE_TEXT.get(c["slug"], ("",))[0].split(".")[0])}.</p><div class="go">View →</div></div></a>' for c in CASES)
    body = B["banner"]("Project Cases", "Reference configurations by scenario and capacity (anonymised templates)", [("Home", "/en/"), ("Cases", "")], "case-10")
    body += f'<section class="sec"><div class="wrap"><div class="grid g3">{cards}</div></div></section>'
    body += '<section class="sec"><div class="wrap"><div class="prose" style="max-width:980px"><h2>How to read these references</h2><p>Each case describes a typical configuration for a scenario and capacity range: design inputs, challenges, system solution, results and lessons learned. They are anonymised templates that illustrate our engineering approach rather than measured data from a specific contract.</p></div></div></section>' + B["cta_band"]("en")
    B["write"]("/en/cases/", B["page"]("en", "/cases/", "Shore Power Project Cases | Cruise, Container, Shipyard", "Shore power project cases by scenario and capacity.", body, "shore power cases", [B["crumb_ld"]([("Home", "/en/"), ("Cases", "/en/cases/")])], banner="case-10"))
    B["add_url"](SITE + "/en/cases/", "0.5", "monthly")


def news_hub(B):
    esc, SITE = B["esc"], B["SITE"]
    notes = [("Shore power capacity: from load list to kVA", "How to move from a vessel load list to a standard converter rating with margin.", "/en/resources/selection-guide/"),
             ("HV or LV: choosing the voltage level", "Practical considerations for selecting low voltage or high voltage shore power.", "/en/resources/hv-vs-lv/"),
             ("Seamless transfer explained", "Synchronising, short-time paralleling and reverse-power protection for uninterrupted supply.", "/en/solutions/seamless-transfer/"),
             ("Coastal corrosion and condensation", "Why C5-M coating, sealing and heaters matter for unattended shore power equipment.", "/en/solutions/system-design/"),
             ("Harmonics on port networks", "12-pulse, 24-pulse and active front end rectifiers and when to use each.", "/en/resources/standards/"),
             ("Acceptance testing checklist", "What to verify before energising a new shore power system.", "/en/resources/checklist/")]
    items = "".join(f'<div class="news-item"><div class="dt"><b>{i+1:02d}</b><span>NOTE</span></div><div><h3><a href="{u}">{esc(t)}</a></h3><p>{esc(d)}</p></div></div>' for i, (t, d, u) in enumerate(notes))
    body = B["banner"]("Technical Notes", "Short engineering notes on shore power selection, design and operation", [("Home", "/en/"), ("News", "")], "ws-1")
    body += f'<section class="sec"><div class="wrap">{items}</div></section>' + B["cta_band"]("en")
    B["write"]("/en/news/", B["page"]("en", "/news/", "Shore Power Technical Notes", "Short shore power technical notes on capacity, voltage level, seamless transfer, corrosion, harmonics and acceptance.", body, "shore power news, technical notes", [B["crumb_ld"]([("Home", "/en/"), ("News", "/en/news/")])], banner="ws-1"))
    B["add_url"](SITE + "/en/news/", "0.5", "monthly")

def about(B):
    esc, SITE = B["esc"], B["SITE"]
    body = B["banner"]("About Kejia Electric", "Power electronics manufacturer for shore-to-ship power systems", [("Home", "/en/"), ("About", "")], "ws-6")
    body += f'''<section class="sec"><div class="wrap"><div class="prose" style="max-width:980px">
<p class="lead">Shandong Kejia Electric Co., Ltd. is based in Zhangqiu, Jinan, China, and designs and manufactures power electronic converters. Our marine shore power range covers 10 to 2000 kVA, including low voltage converters, high voltage converters, containerised units and 400 Hz static power supplies.</p>
<h2>What we supply</h2><p>Beyond the converter itself, we supply isolation transformers, socket boxes, cable management, seamless transfer units, metering and monitoring systems. For coastal sites, cabinets are designed with IP54 protection (IP55 optional), C5-M coating, stainless fasteners and anti-condensation heaters.</p>
<h2>Engineering and manufacturing</h2><p>Our factory carries out cabinet assembly, electrical assembly, testing and ageing. Each converter is tested for insulation, dielectric strength, no-load and load performance, overload, protection and interlocks before shipment, with a factory test report.</p>
<h2>How we work</h2><p>We treat shore power as a system: first understand the vessel mix, load profile and berth conditions, then agree capacity, voltage and configuration, and finally deliver equipment, commissioning support and operator training so that the system is actually used.</p>
<h2>Service</h2><ul class="ul"><li>Selection and capacity calculation</li><li>System design and drawings</li><li>Installation guidance and commissioning</li><li>Acceptance testing and training</li><li>O&amp;M, spare parts and warranty support</li></ul>
<h2>Contact</h2><p>Address: {esc(C['addr_en'])}<br>Tel: {esc(C['phone_en'])}<br>Email: {esc(C['email'])}<br>WhatsApp: {esc(C['whatsapp'])}</p>
</div></div></section>''' + B["cta_band"]("en")
    B["write"]("/en/about/", B["page"]("en", "/about/", "About Shandong Kejia Electric | Shore Power Manufacturer", "Shandong Kejia Electric manufactures shore power converters from 10 to 2000 kVA, including LV, HV, containerised and 400 Hz systems, with professional testing and lifecycle service.", body, "shore power manufacturer, Kejia Electric", [B["crumb_ld"]([("Home", "/en/"), ("About", "/en/about/")])], banner="ws-6"))
    B["add_url"](SITE + "/en/about/", "0.6", "monthly")
