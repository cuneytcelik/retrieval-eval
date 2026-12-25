"""A small made-up corpus with labelled questions."""

DOCS = {
    "solar-inverter": "An inverter turns the direct current of solar modules into alternating current. A failed inverter stops the whole string. Check the error code on the display first.",
    "solar-cleaning": "Dust and pollen lower the yield of photovoltaic modules. Clean the glass early in the morning with soft water and no pressure washer.",
    "wind-icing": "Ice on rotor blades changes their balance. The turbine stops by itself and starts again after the blades have been heated.",
    "wind-gearbox": "The gearbox oil of a wind turbine is sampled twice a year. Metal particles in the sample point to worn bearings.",
    "battery-storage": "Battery storage shifts energy from noon to the evening. Keep the state of charge between 10 and 90 percent to slow down ageing.",
    "grid-frequency": "The grid runs at 50 hertz. If demand is higher than supply, the frequency drops and reserve power is activated.",
    "day-ahead-market": "In the day-ahead market, electricity for each hour of the next day is traded in one auction at noon.",
    "intraday-market": "The intraday market lets traders correct forecast errors until shortly before delivery.",
    "smart-meter": "A smart meter records consumption every 15 minutes and sends the readings to the grid operator once a day.",
    "heat-pump": "A heat pump moves heat from outside air into the house. Its efficiency falls when it is very cold outside.",
}

QUESTIONS = [
    ("Why did one string of solar modules stop producing?", {"solar-inverter"}),
    ("How should I wash photovoltaic modules?", {"solar-cleaning"}),
    ("What happens when ice builds up on the blades?", {"wind-icing"}),
    ("What do metal particles in the oil mean?", {"wind-gearbox"}),
    ("How can I make a battery last longer?", {"battery-storage"}),
    ("What happens if demand exceeds supply?", {"grid-frequency"}),
    ("When is electricity for tomorrow traded?", {"day-ahead-market"}),
    ("How do traders fix a wrong forecast?", {"intraday-market"}),
    ("How often does the meter record consumption?", {"smart-meter"}),
    ("Why does heating get less efficient in winter?", {"heat-pump"}),
    ("Which turbine faults need attention?", {"wind-icing", "wind-gearbox"}),
    ("Where is electricity traded?", {"day-ahead-market", "intraday-market"}),
]
