"""GCSE Physics papers. Questions and mark schemes written by us, not by an exam board or the AI."""
from subjects.bank import Bank, chart, claim, number, scatter, size, table, words

SIZES = {10: size("10 questions", 35, 40, {k: 2 for k in range(1, 6)}), 15: size("15 questions", 50, 55, {k: 3 for k in range(1, 6)}),
         30: size("Full paper", 70, 75, {k: 4 for k in range(1, 6)})}
BANK = Bank("GCSE Physics", "Science", "atom", {}, SIZES, "Topics", {"p1": "Energy, electricity, particles and atoms", "p2": "Forces, waves and magnetism"},
            formulas="physics", note="For Physics and Combined Science, both tiers.")
add, ask = BANK.add, BANK.ask
import math

from subjects.bank import whole

PEOPLE = ["Mia", "Amir", "Josh", "Priya", "Leah", "Omar", "Chloe", "Zara", "Tom", "Yusuf", "Aisha", "Callum", "Grace", "Dan"]


def show(n):
    """1200.0 -> 1200, 12000 -> 12,000 and 0.250 -> 0.25"""
    n = round(n, 6)
    if n == int(n):
        return f"{int(n):,}" if abs(n) >= 10000 else str(int(n))
    return f"{n:.6f}".rstrip("0")


# ================================================================ TOPIC 1: energy, electricity, particles and atoms
# ---------------------------------------------------------------- level 1

add("Energy", "Energy stores", 1, words("Name the energy store that an elastic band has more of when it is stretched.", 1,
    ["elastic potential, or elastic, or strain energy"], "The elastic potential energy store.", "only \"potential\", or gravitational potential"), only="p1")

add("Electricity", "Circuits", 1, words("Name the electrical quantity that is measured in ohms.", 1, ["resistance"], "Resistance.", "resistor, current or voltage"), only="p1")

add("Electricity", "Mains electricity", 1, words("State the colour of the insulation on the live wire in a modern UK mains cable.", 1,
    ["brown"], "It is brown.", "red, which was used in old wiring"), only="p1")

add("Particles", "Heating and changing state", 1, words("Name the change of state when a solid turns straight into a gas.", 1,
    ["sublimation, or subliming"], "Sublimation.", "evaporation, boiling or melting"), only="p1")


@ask("Atoms", "Atoms and radiation", 1, "p1")
def electrons_in_atom(r):
    name, z = r.choice([("chlorine", 17), ("sodium", 11), ("oxygen", 8), ("carbon", 6), ("magnesium", 12), ("aluminium", 13), ("calcium", 20)])
    return [number(f"The nucleus of {'an' if name[0] in 'aeiou' else 'a'} {name} atom contains {z} protons. The atom has no overall charge. How many electrons does the atom have?", z, unit="electrons", check=z)]


@ask("Energy", "Efficiency and power", 1, "p1")
def power_of_appliance(r):
    thing, p, t = r.choice([("hairdryer", 1500, 20), ("fan", 40, 30), ("toaster", 900, 50), ("lamp", 12, 60), ("blender", 350, 40), ("food mixer", 250, 30)])
    return [number(f"A {thing} transfers {show(p * t)} J of energy in {t} seconds. Calculate the power of the {thing}.", show(p), f"power = energy ÷ time, or {show(p * t)} ÷ {t}", unit="W", check=f"{p * t}/{t}")]


@ask("Atoms", "Atoms and radiation", 1, "p1")
def inside_nucleus(r):
    name, a, z = r.choice([("sodium", 23, 11), ("fluorine", 19, 9), ("aluminium", 27, 13), ("phosphorus", 31, 15), ("potassium", 39, 19), ("lithium", 7, 3), ("beryllium", 9, 4)])
    return whole([number("How many protons are in the nucleus?", z, unit="protons", check=z), number("How many neutrons are in the nucleus?", a - z, unit="neutrons", check=f"{a}-{z}")],
                 f"An atom of {name} has an atomic number of {z} and a mass number of {a}.")


add("Energy", "Energy resources", 1,
    words("State what is meant by a renewable energy resource.", 1, ["it is replaced as fast as it is used, or it is replenished as it is used, or it will not run out"], "It is one that is replaced as quickly as we use it, so it won't run out.", "it can be reused, or it is clean"),
    words("Name the only non-renewable resource in the list.", 1, ["natural gas, or gas"], "Natural gas."),
    stem="Here are four energy resources: wind, natural gas, tides, sunlight.", only="p1")


@ask("Electricity", "Circuits", 1, "p1")
def charge_flow(r):
    i, t = r.choice([1.5, 2, 2.5, 3, 4, 0.5]), r.choice([20, 40, 60, 80, 120])
    return [number(f"There is a current of {show(i)} A in a wire for {t} seconds. Calculate the charge that flows through the wire.", show(i * t), f"charge = current × time, or {show(i)} × {t}", unit="C", check=f"{i}*{t}")]


# ---------------------------------------------------------------- level 2

add("Electricity", "Circuits", 2,
    words("State how the ammeter should be connected.", 1, ["in series, or in the same loop as the lamp, or so that the same current goes through both"], "It should be in series with the lamp.", "\"in the circuit\" on its own"),
    words("State how the voltmeter should be connected.", 1, ["in parallel with the lamp, or across the lamp"], "It should be in parallel, across the lamp.", "in series"),
    stem="Priya wants to measure the current in a lamp and the potential difference across it.", only="p1")


@ask("Particles", "Particles and density", 2, "p1")
def block_density(r):
    a, b, c = r.choice([(5, 4, 2), (10, 4, 5), (6, 5, 5), (8, 5, 3), (10, 6, 3)])
    name, d = r.choice([("aluminium", 2.7), ("steel", 7.8), ("oak", 0.7), ("glass", 2.5), ("ice", 0.9)])
    v = a * b * c
    return [number(f"A solid block of {name} measures {a} cm by {b} cm by {c} cm. Its mass is {show(v * d)} g. Calculate the density of the block in g/cm³.", show(d), f"volume = {a} × {b} × {c} = {v} cm³", f"{show(v * d)} ÷ {v}, or mass ÷ volume with your own volume", unit="g/cm³", check=f"{show(v * d).replace(',', '')}/({a}*{b}*{c})")]


@ask("Electricity", "Circuits", 2, "p1")
def series_rules(r):
    a, b = r.sample([4, 6, 9, 12, 15, 20, 25], 2)
    supply, one = r.choice([(12, 5), (9, 4), (6, 2.5), (12, 7.5), (10, 3)])
    return whole([number("Calculate the total resistance of the two resistors.", a + b, unit="Ω", check=f"{a}+{b}"),
                  number(f"In a different series circuit, a {supply} V battery is connected to a lamp and a motor. The potential difference across the lamp is {show(one)} V. What is the potential difference across the motor?", show(supply - one), unit="V", check=f"{supply}-{one}")],
                 f"A {a} Ω resistor and a {b} Ω resistor are connected in series.")


add("Particles", "Particles and density", 2, words("Describe the arrangement and movement of the particles in a gas.", 3,
    ["they are far apart, or there are large gaps between them", "they have no regular pattern, or they are arranged randomly", "they move quickly, or have high speeds", "they move in random directions, or in all directions"],
    "The particles are far apart with no regular pattern. They move quickly in random directions.", "they vibrate in fixed positions"), only="p1")

add("Atoms", "Atoms and radiation", 2, claim("Strawberries are placed near a sealed source of gamma radiation to kill bacteria. Mia says, \"The strawberries will become radioactive.\" Is Mia correct?", False,
    ["the strawberries are only irradiated, or only exposed to radiation, or being irradiated does not make something radioactive", "no radioactive material (or no radioactive atoms) gets onto or into them, or they are not contaminated"],
    "No, because the strawberries are only irradiated, which doesn't make them radioactive. No radioactive atoms get onto them, so they are not contaminated.", "gamma radiation is safe"), only="p1")


@ask("Energy", "Energy stores", 2, "p1")
def kinetic_energy(r):
    thing, m, v = r.choice([("cyclist and bike", 80, 6), ("runner", 60, 5), ("car", 1200, 10), ("dog", 20, 8), ("van", 2000, 20), ("skater", 50, 4)])
    return [number(f"A {thing} with a total mass of {m} kg moves at {v} m/s. Calculate the kinetic energy.", show(m * v * v / 2), f"{v}² = {v * v}", f"0.5 × {m} × {v}², or 0.5 × mass × your own value of speed squared", unit="J", check=f"0.5*{m}*{v}**2")]


@ask("Energy", "Energy resources", 2, "p1")
def pie_of_resources(r):
    gas, nuclear, wind, solar, hydro = r.choice([(40, 15, 30, 10, 5), (35, 20, 25, 12, 8), (30, 25, 28, 7, 10), (45, 10, 24, 15, 6), (38, 16, 32, 5, 9)])
    return whole([number("What percentage of the electricity came from renewable resources?", wind + solar + hydro, unit="%", check=f"{wind}+{solar}+{hydro}"),
                  words("Give one reason why the solar percentage would be lower in winter.", 1, ["fewer hours of daylight, or shorter days, or the sunlight is less intense, or the Sun is lower in the sky, or it is cloudier"], "There are fewer hours of daylight in winter.", "it is colder")],
                 "The pie chart shows how one country generated its electricity in a year. The numbers are percentages.",
                 chart("pie", "Electricity generated (%)", [("Gas", gas), ("Nuclear", nuclear), ("Wind", wind), ("Solar", solar), ("Hydro", hydro)]))


@ask("Atoms", "Atoms and radiation", 2, "p1")
def half_life_table(r):
    start, gap = r.choice([640, 800, 480, 960, 320]), r.choice([5, 10, 20, 30])
    rows = [start, start * 0.71, start / 2, start * 0.355, start / 4]
    return whole([number("What is the half-life of the source?", 2 * gap, f"finds the time for the activity to halve, for example from {start} to {start // 2}", unit="minutes", check=f"2*{gap}"),
                  number(f"What will the activity be after {6 * gap} minutes?", start // 8, unit="Bq", check=f"{start}/2/2/2")],
                 "The table shows how the activity of a radioactive source changes with time.",
                 table(["Time (minutes)", "Activity (Bq)"], *[[i * gap, round(v)] for i, v in enumerate(rows)]))


add("Energy", "Energy stores", 2, words("Give two ways to reduce unwanted energy transfers from a heated house to its surroundings.", 2,
    ["insulate the loft or roof", "insulate the walls, or fill the wall cavity with foam, or build thicker walls", "fit double or triple glazing, or thick curtains", "block draughts, or fit draught excluders around doors and windows", "insulate the floor, or fit thick carpets"],
    "You could insulate the loft and fit double glazing.", "turn the heating down, or \"insulation\" without saying where"), only="p1")

# ---------------------------------------------------------------- level 3


@ask("Energy", "Energy stores", 3, "p1")
def height_from_energy(r):
    m, h = r.choice([5, 10, 20, 25, 50]), r.choice([2, 3, 4, 6, 8, 12])
    return [number(f"A drone of mass {m} kg rises straight up. Its gravitational potential energy store increases by {show(m * 9.8 * h)} J. Calculate how far it rises. Use g = 9.8 N/kg.", h, f"{show(m * 9.8 * h)} = {m} × 9.8 × height, or energy = mass × g × height", f"{show(m * 9.8 * h)} ÷ {show(m * 9.8)}, or rearranges to height = energy ÷ (mass × g)", unit="m", check=f"{round(m * 9.8 * h, 3)}/({m}*9.8)")]


@ask("Energy", "Efficiency and power", 3, "p1")
def motor_efficiency(r):
    total, pc = r.choice([(500, 60), (800, 75), (1200, 65), (400, 85), (2000, 70), (250, 80)])
    useful = total * pc // 100
    return whole([number("Calculate the efficiency of the motor as a percentage.", pc, f"{useful} ÷ {total}, or useful energy ÷ total energy", unit="%", check=f"{useful}/{total}*100"),
                  words("Explain why the motor is not 100% efficient.", 2, ["there is friction between moving parts, or the wires have resistance", "some energy is wasted by heating, or the motor or the surroundings get warmer", "some energy is wasted as sound"],
                        "There is friction between the moving parts, so some energy is transferred by heating to the surroundings.", "energy is lost or destroyed")],
                 f"An electric motor lifts a load. The motor is supplied with {total} J of energy and usefully transfers {useful} J.")


add("Atoms", "Atoms and radiation", 3, words("In an experiment, alpha particles were fired at very thin gold foil. Most went straight through, some changed direction, and a few bounced back. Explain what these results showed about the atom.", 3,
    ["most of the atom is empty space, because most alpha particles went straight through", "the nucleus is positively charged, because it repelled the positive alpha particles", "the nucleus is very small compared with the atom, because only a few alpha particles bounced back", "most of the mass is concentrated in the nucleus (or centre), because alpha particles could bounce back"],
    "Most alpha particles went straight through, so the atom is mostly empty space. Some were repelled, so the nucleus is positively charged. Only a few bounced back, so the nucleus is very small.", "repeating the results without saying what they show"), only="p1")


@ask("Electricity", "Mains electricity", 3, "p1")
def current_in_heater(r):
    thing, i, mins = r.choice([("heater", 8, 5), ("kettle", 10, 3), ("iron", 9, 4), ("oven", 12, 10), ("microwave oven", 5, 2), ("tumble dryer", 11, 20)])
    p = 230 * i
    return whole([number("Calculate the current in it.", i, f"{p} ÷ 230, or power ÷ potential difference", unit="A", check=f"{p}/230"),
                  number(f"Calculate the energy it transfers in {mins} minutes. Give your answer in joules.", show(p * mins * 60), f"{p} × {mins * 60}, or changes {mins} minutes into {mins * 60} seconds", unit="J", check=f"{p}*{mins}*60")],
                 f"{'An' if thing[0] in 'aeiou' else 'A'} {thing} has a power of {p} W. It is connected to the 230 V mains supply.")


@ask("Particles", "Heating and changing state", 3, "p1")
def heating_curve(r):
    start, melt = r.choice([(20, 60), (10, 50), (20, 70), (30, 80), (15, 45)])
    mid = (start + melt) // 2
    return whole([number("What is the melting point of the substance?", melt, unit="°C", check=melt),
                  words("Energy was still being supplied while the substance melted. Explain why its temperature did not change during this time.", 2,
                        ["the energy was used to break or weaken the bonds (or overcome the forces) between particles", "the kinetic energy (or average speed) of the particles did not increase", "the potential energy of the particles increased instead"],
                        "The energy was breaking the bonds between the particles. It didn't increase their kinetic energy, so the temperature stayed the same.", "the heater was turned off, or the energy was lost")],
                 "A solid is heated steadily until all of it has melted and the liquid is warmer. The line graph shows its temperature.",
                 chart("line", "Temperature (°C) against time (minutes)", [("0", start), ("2", mid), ("4", melt), ("6", melt), ("8", melt), ("10", melt + 12)]))


@ask("Atoms", "Atoms and radiation", 3, "p1")
def isotope_table(r):
    (z, a1, a2), (z3, a3) = r.choice([((6, 12, 14), (7, 14)), ((17, 35, 37), (18, 37)), ((19, 39, 40), (20, 40)), ((8, 16, 18), (9, 18)), ((1, 1, 3), (2, 3))])
    rows = [("X", z, a1 - z), ("Y", z, a2 - z), ("Z", z3, a3 - z3)]
    who = r.choice(PEOPLE)
    return whole([number("What is the mass number of atom Z?", a3, unit="", check=f"{z3}+{a3 - z3}"),
                  claim(f"{who} says, \"Atoms X and Y are isotopes of the same element.\" Is {who} correct?", True, [f"they have the same number of protons, or the same atomic number, or both have {z}", f"they have different numbers of neutrons, or different mass numbers, or {a1 - z} and {a2 - z} neutrons"],
                        f"Yes, because they both have {z} proton{'s' if z > 1 else ''}, but they have different numbers of neutrons.", "they have the same number of electrons")],
                 "The table shows the particles in the nuclei of three atoms.", table(["Atom", "Protons", "Neutrons"], *rows))


add("Particles", "Particles and density", 3, words("Omar has a small stone with an uneven shape. Describe how he could find its density using a balance, a measuring cylinder and water.", 4,
    ["measure the mass of the stone with the balance", "put water in the measuring cylinder and record the starting volume", "lower the stone in so that it is fully covered by the water", "volume of the stone = new volume − starting volume, or equals the rise in water level", "density = mass ÷ volume", "a way to improve accuracy, such as reading the scale at eye level, or repeating and finding a mean, or lowering the stone gently to avoid splashing"],
    "Measure the mass of the stone with the balance. Pour water into the measuring cylinder and record the volume. Lower the stone in until it is covered and record the new volume. The difference is the volume of the stone. Then divide the mass by the volume.", "measure the length, width and height with a ruler"), only="p1")


@ask("Particles", "Heating and changing state", 3, "p1")
def warm_a_liquid(r):
    name, c = r.choice([("water", 4200), ("cooking oil", 2000), ("milk", 3900)])
    g, low, high = r.choice([(500, 20, 70), (200, 15, 65), (250, 20, 60), (800, 10, 60), (400, 25, 75)])
    return [number(f"{g} g of {name} is heated from {low}°C to {high}°C. The specific heat capacity of {name} is {c} J/kg °C. Calculate the energy needed.\n\nenergy = mass × specific heat capacity × temperature change", show(g / 1000 * c * (high - low)),
                   f"temperature change = {high - low}°C", f"mass = {show(g / 1000)} kg", f"{show(g / 1000)} × {c} × {high - low}, or the equation with your own values", unit="J", check=f"{g}/1000*{c}*({high}-{low})")]


add("Electricity", "Circuits", 3, words("A garden light contains a light dependent resistor (LDR) in series with a battery and a fixed resistor. Explain what happens to the current in the circuit as it gets dark.", 3,
    ["the resistance of the LDR increases", "the total resistance of the circuit increases", "the current decreases", "the potential difference of the battery stays the same, or current = potential difference ÷ resistance"],
    "The resistance of the LDR increases in the dark. This makes the total resistance of the circuit bigger, so the current decreases.", "the resistance goes down, or the battery runs out"), only="p1")

# ---------------------------------------------------------------- level 4


@ask("Electricity", "Circuits", 4, "p1")
def wire_length(r):
    per = r.choice([2, 4, 5, 8, 10])                              # ohms in each metre
    i = r.choice([0.2, 0.25, 0.5])
    lengths, pick = [20, 40, 60, 80], r.choice([40, 60, 80])
    v = {n: per * n / 100 * i for n in lengths}
    return whole([number(f"Calculate the resistance of the {pick} cm length of wire.", show(per * pick / 100), f"{show(v[pick])} ÷ {show(i)}, or resistance = potential difference ÷ current", unit="Ω", check=f"{show(v[pick])}/{i}"),
                  words("State the relationship between the length of the wire and its resistance.", 1, ["they are directly proportional, or doubling the length doubles the resistance"], "The resistance is directly proportional to the length.", "the resistance goes up as the wire gets longer, with nothing about being proportional"),
                  words("Explain why the circuit should be switched off between readings.", 2, ["a current heats the wire, or the wire would get hot", "a hotter wire has a higher resistance, or its resistance would change", "so that temperature is kept the same, or so that only the length affects the results"],
                        "The current would heat the wire, and its resistance would go up as it got hotter.", "to save the battery, or only \"for safety\"")],
                 f"{r.choice(PEOPLE)} tests different lengths of the same wire. The current is kept at {show(i)} A.",
                 table(["Length (cm)", "Potential difference (V)"], *[[n, show(v[n])] for n in lengths]))


@ask("Energy", "Energy stores", 4, "p1")
def falling_speed(r):
    h, v = r.choice([(2.5, 7), (10, 14), (22.5, 21), (0.4, 2.8), (1.6, 5.6), (0.9, 4.2)])
    m = r.choice([0.2, 0.5, 2, 4])
    thing = "ball" if m < 1 else "rock"
    return [number(f"A {thing} of mass {show(m)} kg is dropped from a height of {show(h)} m. Calculate its speed just before it hits the ground. Ignore air resistance and use g = 9.8 N/kg.", show(v),
                   f"energy at the top = {show(m)} × 9.8 × {show(h)} = {show(m * 9.8 * h)} J, or uses mass × g × height", f"{show(m * 9.8 * h)} = 0.5 × {show(m)} × v², or says the kinetic energy gained equals the gravitational potential energy lost, or uses v² = 2 × g × h",
                   f"v² = {show(v * v)}", unit="m/s", check=f"sqrt(2*9.8*{h})")]


add("Electricity", "Circuits", 4, words("The lights in a house are connected in parallel, not in series. Explain why.", 4,
    ["each light can be switched on and off on its own", "if one light breaks, the others stay on, or in series one break would turn them all off", "each light has the full supply (mains) potential difference across it, or in series it would be shared", "so each light works at its normal (full) brightness, or in series they would be dimmer", "more lights can be added without changing the ones already there", "each light is on its own branch, or the current has more than one path to follow"],
    "In parallel, each light can be switched on and off on its own, and if one breaks the others stay on. Each light also gets the full 230 V, so they all shine at normal brightness.", "parallel uses less electricity, or is cheaper"), only="p1")

add("Energy", "Energy resources", 4, words("Compare using wind turbines and gas-fired power stations to generate electricity.", 5,
    ["wind is renewable, but gas is non-renewable or will run out", "wind turbines release no carbon dioxide while running, but burning gas releases carbon dioxide", "carbon dioxide from gas adds to global warming or climate change", "wind is unreliable or depends on the weather, but gas can generate at any time", "gas power stations can start up quickly when demand rises, but wind output can't be turned up when it is needed", "wind has no fuel cost, but gas has to be bought", "many turbines are needed for the same power as one gas power station, or turbines take up a large area", "wind turbines can spoil the view or make noise for people nearby"],
    "Wind is renewable but gas will run out. Wind turbines release no carbon dioxide while they run, but burning gas does, and this adds to global warming. Wind only works when it is windy, while gas can be used at any time. Wind has no fuel cost, but gas must be bought.", "wind is good for the environment, or wind is cheap, with no detail"), only="p1")


@ask("Atoms", "Atoms and radiation", 4, "p1")
def absorber_table(r):
    base = r.choice([400, 520, 610, 700, 850])
    after, lead = round(base * r.choice([0.42, 0.5, 0.55])), round(base * r.choice([0.1, 0.15]))
    paper = base - r.choice([1, 2, 3])
    return whole([words("Name the two types of radiation that the source gives out.", 1, ["beta and gamma (both are needed, and not alpha)"], "Beta and gamma.", "only one type, or alpha"),
                  words("Explain how the results show which types of radiation the source gives out.", 3,
                        ["alpha is not given out, because paper has almost no effect on the count rate, and paper stops alpha", "aluminium makes the count rate fall a lot, and a few millimetres of aluminium stops beta", "some radiation still gets through the aluminium, and only gamma can do that", "thick lead reduces the rest of the count rate, which happens with gamma"],
                        "Paper hardly changes the count rate, so there is no alpha. The count rate falls a lot with aluminium, which stops beta. Some radiation still gets through the aluminium, so there must be gamma as well.", "naming the types with no use of the results")],
                 "A radioactive source is put near a detector. Different materials are placed between them. The count rates have been corrected for background radiation.",
                 table(["Material", "Counts per minute"], ["Nothing", base], ["Paper", paper], ["3 mm aluminium", after], ["5 cm lead", lead]))


@ask("Particles", "Heating and changing state", 4, "p1")
def boil_away(r):
    kg, kw = r.choice([(0.2, 2), (0.5, 2), (0.3, 3), (0.6, 3), (0.1, 2), (0.4, 2)])
    e = kg * 2260000
    return [number(f"A kettle with a power of {kw} kW is left switched on with boiling water in it. Calculate how long it takes for {show(kg * 1000)} g of the water to turn into steam. Assume all the energy goes to the water. Give your answer in seconds.\n\nenergy = mass × specific latent heat\nspecific latent heat of vaporisation of water = 2,260,000 J/kg", show(e / (kw * 1000)),
                   f"mass = {show(kg)} kg", f"energy = {show(kg)} × 2,260,000 = {show(e)} J", f"power = {kw * 1000} W", f"{show(e)} ÷ {kw * 1000}, or time = energy ÷ power with your own values", unit="seconds", check=f"{kg}*2260000/({kw}*1000)")]


add("Electricity", "Mains electricity", 4, words("Electricity travels from power stations to homes through the National Grid. Explain why transformers are used in the National Grid.", 4,
    ["step-up transformers increase the potential difference before the power is sent through the cables", "a higher potential difference means a lower current for the same power", "a lower current means less heating of the cables", "so less energy is wasted, or transmission is more efficient", "step-down transformers decrease the potential difference before it reaches homes", "a lower potential difference (230 V) is safer to use in homes, or is what appliances are made for"],
    "Step-up transformers increase the potential difference, which makes the current lower for the same power. This means the cables heat up less, so less energy is wasted. Step-down transformers then lower the potential difference so that it is safer in homes.", "transformers create more energy or power, or a higher current is sent through the cables"), only="p1")


@ask("Electricity", "Circuits", 4, "p1")
def filament_lamp(r):
    amps, at = r.choice([((0.5, 0.8, 1.0, 1.1), 1), ((0.4, 0.64, 0.8, 0.9), 1), ((0.25, 0.4, 0.5, 0.56), 2), ((0.2, 0.32, 0.4, 0.45), 2)])
    volts = [1 * at, 2 * at, 3 * at, 4 * at]
    k = r.choice([0, 1])
    return whole([number(f"Calculate the resistance of the lamp when the potential difference is {volts[k]} V.", show(volts[k] / amps[k]), f"{volts[k]} ÷ {amps[k]}, or resistance = potential difference ÷ current", unit="Ω", check=f"{volts[k]}/{amps[k]}"),
                  words("The resistance of the lamp is higher at larger potential differences. Explain why.", 3, ["the current is larger", "the filament gets hotter, or its temperature rises", "the ions (or atoms) in the metal vibrate more", "electrons collide with the ions more often, or find it harder to flow through the metal"],
                        "The larger current makes the filament hotter. The ions in the metal vibrate more, so the electrons collide with them more often and find it harder to flow.", "the lamp is brighter, or the lamp is running out")],
                 "The table shows the current in a filament lamp at different potential differences.",
                 table(["Potential difference (V)", "Current (A)"], *[[v, a] for v, a in zip(volts, amps)]))


@ask("Atoms", "Atoms and radiation", 4, "p1")
def half_life_sums(r):
    start, life, n = r.choice([(6400, 8, 4), (4800, 6, 3), (9600, 5, 5), (1600, 12, 4), (2400, 15, 3), (8000, 3, 5)])
    m = 2 if n != 2 else 3
    return whole([number(f"Calculate the activity after {life * n} days.", show(start / 2 ** n), f"{life * n} ÷ {life} = {n} half-lives", unit="Bq", check=f"{start}/2**{n}"),
                  number(f"How long does it take for the activity to fall from {start} Bq to {start // 2 ** m} Bq?", life * m, f"the activity halves {m} times", unit="days", check=f"{m}*{life}")],
                 f"A radioactive source has a half-life of {life} days. Its activity at the start is {start} Bq.")


# ---------------------------------------------------------------- level 5

add("Particles", "Heating and changing state", 5,
    words("Describe an experiment to find the specific heat capacity of the aluminium. Include how to work out the answer.", 4,
          ["measure the mass of the block with a balance", "put the heater and the thermometer in the holes and record the starting temperature", "switch on the heater for a measured time, such as 10 minutes, and record the final (or highest) temperature", "measure the energy supplied with a joulemeter, or with energy = power × time, or potential difference × current × time", "find the temperature change by subtracting the starting temperature from the final one", "specific heat capacity = energy ÷ (mass × temperature change)"],
          "Measure the mass of the block on a balance. Put the heater and thermometer in the holes and record the starting temperature. Use a joulemeter to measure the energy supplied. After 10 minutes record the highest temperature and work out the temperature change. Specific heat capacity is the energy divided by the mass times the temperature change.", "measuring the temperature only once"),
    words("Describe two ways to make the result more accurate.", 2,
          ["wrap the block in insulation to reduce energy transferred to the surroundings", "put a drop of water or oil in the thermometer hole, so energy transfers to the thermometer better", "repeat the experiment and find a mean"],
          "Wrap the block in insulation so that less energy goes to the surroundings. Repeat the experiment and find a mean.", "\"make it a fair test\", or be more careful"),
    stem="An aluminium block has one hole for an electric heater and one for a thermometer.", only="p1")


@ask("Particles", "Heating and changing state", 5, "p1")
def find_heat_capacity(r):
    name, c, kg, p, mins, rise = r.choice([("copper", 400, 2, 40, 5, 15), ("aluminium", 900, 1, 60, 6, 24), ("iron", 450, 2, 50, 6, 20), ("aluminium", 900, 2, 60, 10, 20), ("copper", 400, 1.5, 50, 4, 20), ("iron", 450, 1, 30, 6, 24)])
    low = r.choice([18, 19, 20, 21])
    return [number(f"A {p} W heater warms {'an' if name[0] in 'aeiou' else 'a'} {name} block of mass {show(kg)} kg for {mins} minutes. The temperature of the block rises from {low}°C to {low + rise}°C. Calculate the specific heat capacity of {name}. Assume no energy is wasted.\n\nenergy = mass × specific heat capacity × temperature change", c,
                   f"time = {mins * 60} seconds", f"energy = {p} × {mins * 60} = {show(p * mins * 60)} J", f"temperature change = {rise}°C", f"{show(p * mins * 60)} ÷ ({show(kg)} × {rise}), or rearranges the equation correctly with your own values", unit="J/kg °C", check=f"{p}*{mins}*60/({kg}*{rise})")]


@ask("Electricity", "Circuits", 5, "p1")
def series_circuit(r):
    v, a, b = r.choice([(12, 4, 2), (12, 5, 3), (9, 4, 2), (6, 8, 4), (24, 7, 5), (10, 3, 2)])
    i = v / (a + b)
    return whole([number("Calculate the current in the circuit.", show(i), f"total resistance = {a} + {b} = {a + b} Ω", f"{v} ÷ {a + b}, or current = potential difference ÷ your own total resistance", unit="A", check=f"{v}/({a}+{b})"),
                  number(f"Calculate the power transferred by the {a} Ω resistor.", show(i * i * a), f"uses power = current² × resistance, or finds the potential difference across it: {show(i)} × {a} = {show(i * a)} V", f"{show(i)}² × {a}, or {show(i)} × {show(i * a)}", unit="W", check=f"({v}/({a}+{b}))**2*{a}")],
                 f"A {v} V battery is connected in series with a {a} Ω resistor and a {b} Ω resistor.")


add("Atoms", "Atoms and radiation", 5, words("Explain how and why the plum pudding model of the atom was replaced by the nuclear model.", 5,
    ["the plum pudding model said the atom was a ball of positive charge with (negative) electrons spread through it", "alpha particles were fired at thin gold foil to test the model", "scientists expected all the alpha particles to go through with little change in direction", "a few were deflected through large angles or bounced back, which the plum pudding model could not explain", "most went straight through, showing that the atom is mostly empty space", "the results showed that the positive charge and most of the mass are in a tiny nucleus", "in the nuclear model, the electrons are outside the nucleus, or orbit it", "a model is changed or replaced when new evidence does not fit it"],
    "The plum pudding model said the atom was a ball of positive charge with electrons spread through it. Scientists fired alpha particles at gold foil and expected them all to pass through. Some bounced back, which the model couldn't explain. This showed the positive charge and mass are in a tiny nucleus. Most went straight through, so the rest of the atom is mostly empty space.", "the old model was just wrong, with no evidence"), only="p1")

add("Atoms", "Atoms and radiation", 5, words("A scientist works with a source that gives out alpha radiation and a source that gives out gamma radiation. Explain why each source is dangerous, and which is the bigger danger outside the body and inside the body.", 6,
    ["alpha and gamma are ionising radiation, or can knock electrons off atoms", "ionising radiation can damage cells or DNA, or cause mutations or cancer", "alpha is strongly ionising, or much more ionising than gamma", "alpha is stopped by skin or a few centimetres of air, so it is less dangerous outside the body", "gamma is very penetrating, or can pass through skin and reach organs", "gamma is the bigger danger outside the body", "alpha is the bigger danger inside the body, for example if it is breathed in or swallowed", "inside the body, alpha particles are absorbed by nearby cells, or most gamma passes straight out"],
    "Both are ionising, so they can damage DNA and cause cancer. Outside the body gamma is the bigger danger, because it can pass through the skin and reach organs, but alpha is stopped by skin. Inside the body alpha is the bigger danger, because it is strongly ionising and is absorbed by nearby cells.", "radiation is dangerous, or it makes you ill"), only="p1")


@ask("Energy", "Efficiency and power", 5, "p1")
def solar_panel(r):
    area, light, pc, hours = r.choice([(10, 800, 20, 2), (12, 500, 20, 3), (8, 750, 20, 5), (20, 600, 15, 1), (15, 400, 25, 4), (5, 900, 20, 2)])
    p = area * light * pc // 100
    return [number(f"Solar panels on a roof have a total area of {area} m². Each square metre receives {light} J of energy from sunlight every second. The panels are {pc}% efficient. Calculate the useful energy they transfer in {hours} hour{'s' if hours > 1 else ''}. Give your answer in joules.", show(p * hours * 3600),
                   f"total power received = {area} × {light} = {show(area * light)} W", f"changes the efficiency to {pc / 100:g}, or finds {pc}% of your own power", f"useful power = {show(p)} W", f"time = {show(hours * 3600)} seconds", unit="J", check=f"{area}*{light}*{pc}/100*{hours}*3600")]


add("Energy", "Energy resources", 5, words("Which resource should the island choose for most of its electricity? Use the table and your own knowledge to justify your choice.", 6,
    ["makes a clear choice and supports it with a reason that fits the table", "uses the building costs, for example solar is the cheapest or tidal is the most expensive to build", "uses the hours of generation, for example tidal and diesel can generate for more hours a day than solar", "solar and tidal are renewable, or diesel is a fossil fuel that will run out", "burning diesel releases carbon dioxide, which adds to global warming or climate change", "solar and tidal have no fuel cost, or diesel must be bought and brought to the island", "tides can be predicted, but sunlight depends on the weather and there is none at night", "a drawback of the chosen resource, for example a tidal barrage can harm habitats or solar panels need a lot of land", "a way to cope with the drawback, such as storing energy in batteries or using two resources together"],
    "The island should choose tidal power. It costs the most to build at 90 million pounds, but it has no fuel cost and it generates for 10 hours a day, compared with 7 for solar. Tides can be predicted, but sunlight depends on the weather. It is renewable, while diesel will run out and releases carbon dioxide, which adds to global warming. A drawback is that a barrage can harm the habitats of birds.", "copying numbers from the table without using them"),
    stem="A small island needs a new way to generate its electricity. The table shows three choices that would each supply the same energy in a year.",
    picture=table(["Resource", "Cost to build (£ million)", "Hours it can run each day"], ["Diesel generators", 20, "24"], ["Solar farm", 15, "7 on average"], ["Tidal barrage", 90, "10"]), only="p1")


@ask("Particles", "Heating and changing state", 5, "p1")
def melt_and_warm(r):
    kg, t = r.choice([(0.2, 10), (0.5, 20), (0.1, 20), (0.4, 15), (0.3, 10), (0.25, 20)])
    melt, warm = kg * 334000, kg * 4200 * t
    return [number(f"{show(kg * 1000)} g of ice at 0°C melts, and the water then warms up to {t}°C. Calculate the total energy transferred to it.\n\nenergy to melt = mass × specific latent heat\nenergy to warm = mass × specific heat capacity × temperature change\nspecific latent heat of fusion of ice = 334,000 J/kg\nspecific heat capacity of water = 4200 J/kg °C", show(melt + warm),
                   f"mass = {show(kg)} kg", f"energy to melt = {show(melt)} J, or {show(kg)} × 334,000", f"energy to warm = {show(kg)} × 4200 × {t}", f"{show(melt)} + {show(warm)}, or adds your own two energies", unit="J", check=f"{kg}*334000+{kg}*4200*{t}")]


add("Particles", "Heating and changing state", 5, words("A block of ice at -10°C is heated until it becomes water at 20°C. Explain what happens to its particles and its internal energy during the whole change.", 6,
    ["internal energy is the total kinetic energy and potential energy of the particles", "while the ice warms up, its particles vibrate faster, or gain kinetic energy", "so the temperature rises to 0°C", "at 0°C the ice melts and the temperature stays constant", "during melting, energy weakens or breaks the bonds holding the particles in place, or increases their potential energy", "the particles change from fixed positions in a regular pattern to being able to move past each other", "as the water warms up, its particles move faster, or gain kinetic energy", "the internal energy increases the whole time, even while the ice is melting"],
    "Internal energy is the total kinetic and potential energy of the particles. As the ice warms, its particles vibrate faster and gain kinetic energy. At 0°C it melts and the temperature stays constant, because the energy breaks bonds and increases the potential energy of the particles. The particles can then move past each other. As the water warms to 20°C its particles move faster. The internal energy increases the whole time.", "the particles expand, melt or get hotter"), only="p1")

# ================================================================ TOPIC 2: forces, waves and magnetism
# ---------------------------------------------------------------- level 1

add("Forces", "Forces", 1, words("Which one of these is a vector quantity: mass, energy, velocity, time?", 1, ["velocity"], "Velocity.", "more than one quantity"), only="p2")

add("Forces", "Forces", 1, words("Name the force that acts between a sliding box and the floor and slows the box down.", 1, ["friction"], "Friction.", "air resistance, or gravity"), only="p2")

add("Waves", "Electromagnetic spectrum", 1, words("Name the type of electromagnetic wave that a TV remote control usually sends to the TV.", 1, ["infrared"], "Infrared.", "radio waves, or just \"light\""), only="p2")


@ask("Forces", "Forces", 1, "p2")
def resultant_force(r):
    thing, push, drag = r.choice([("car", 900, 600), ("boat", 750, 400), ("van", 1400, 950), ("bike", 120, 85), ("lorry", 6000, 4500), ("sledge", 200, 130)])
    return [number(f"A {thing} has a driving force of {push} N forwards and a total resistive force of {drag} N backwards. Calculate the size of the resultant force on the {thing}.", push - drag, unit="N", check=f"{push}-{drag}")]


add("Waves", "Waves", 1, words("State the unit of frequency.", 1, ["hertz, or Hz, or kilohertz (kHz), or waves per second"], "Hertz.", "metres or seconds"), only="p2")


@ask("Forces", "Forces", 1, "p2")
def weight_of(r):
    thing, m = r.choice([("suitcase", 20), ("cat", 5), ("bag of sand", 25), ("television", 15), ("student", 60), ("bike", 12), ("desk", 30)])
    return [number(f"A {thing} has a mass of {m} kg. Calculate its weight. Use g = 9.8 N/kg.", show(m * 9.8), f"{m} × 9.8, or weight = mass × gravitational field strength", unit="N", check=f"{m}*9.8")]


@ask("Forces", "Motion", 1, "p2")
def average_speed(r):
    who, how, v, t = r.choice([("Leah", "runs", 5, 40), ("Tom", "cycles", 6, 50), ("Zara", "walks", 1.5, 60), ("Amir", "swims", 1.2, 100), ("Chloe", "skates", 4, 35), ("Yusuf", "jogs", 2.5, 80)])
    return [number(f"{who} {how} {show(v * t)} m in {t} seconds. Calculate {who}'s average speed.", show(v), f"{show(v * t)} ÷ {t}, or speed = distance ÷ time", unit="m/s", check=f"{show(v * t)}/{t}")]


add("Magnetism", "Magnets and electromagnets", 1,
    words("Two bar magnets are placed with their north poles facing each other. State what the force between them does.", 1, ["it pushes them apart, or they repel"], "They repel each other.", "they attract"),
    words("Iron is a magnetic material. Name one other magnetic material.", 1, ["steel, or cobalt, or nickel"], "Nickel.", "metal, copper or aluminium"), only="p2")

add("Waves", "Waves", 1,
    words("State which way the vibrations go in a transverse wave, compared with the direction the energy travels.", 1, ["at right angles, or perpendicular, or at 90 degrees"], "They are at right angles to the direction the energy travels.", "up and down, with no mention of the direction the energy travels"),
    words("Give one example of a transverse wave.", 1, ["light, or any other electromagnetic wave (such as radio or X-rays), or ripples on water, or seismic S-waves, or a wave made by shaking a rope from side to side"], "Light.", "sound"), only="p2")

# ---------------------------------------------------------------- level 2


@ask("Forces", "Motion", 2, "p2")
def acceleration(r):
    thing, u, a, t = r.choice([("car", 8, 3, 4), ("train", 10, 0.5, 20), ("motorbike", 5, 4, 5), ("bus", 4, 1.5, 6), ("sprinter", 2, 2.5, 2), ("lorry", 6, 0.8, 10)])
    v = u + a * t
    return [number(f"A {thing} speeds up from {u} m/s to {show(v)} m/s in {t} seconds. Calculate its acceleration.", show(a), f"change in velocity = {show(v)} − {u} = {show(v - u)} m/s", f"{show(v - u)} ÷ {t}, or your own change in velocity ÷ time", unit="m/s²", check=f"({show(v)}-{u})/{t}")]


@ask("Waves", "Waves", 2, "p2")
def wave_speed(r):
    where, f, w = r.choice([("A water wave in a pool", 2, 0.6), ("A sound wave in air", 500, 0.68), ("A wave on a rope", 4, 1.5), ("A sound wave in water", 1000, 1.5), ("A ripple in a tank", 10, 0.03), ("A sea wave", 0.2, 40)])
    return [number(f"{where} has a frequency of {show(f)} Hz and a wavelength of {show(w)} m. Calculate the speed of the wave.", show(f * w), f"{show(f)} × {show(w)}, or wave speed = frequency × wavelength", unit="m/s", check=f"{f}*{w}")]


@ask("Forces", "Motion", 2, "p2")
def walk_graph(r):
    who = r.choice(PEOPLE)
    v, stop = r.choice([1.5, 2, 1.2, 1.8]), r.choice([1, 2])
    d = [0, v * 20, v * 40] + [v * 40] * stop + [v * 40 + 30]
    return whole([number(f"For how many seconds was {who} not moving?", 20 * stop, unit="seconds", check=f"{40 + 20 * stop}-40"),
                  number(f"Calculate {who}'s speed during the first 40 seconds.", show(v), f"reads {show(v * 40)} m at 40 seconds, and divides by 40", unit="m/s", check=f"{show(v * 40)}/40")],
                 f"The distance-time graph shows {who}'s walk. {who} walked {show(v * 40)} m in the first 40 seconds.",
                 chart("line", "Distance (m) against time (seconds)", [(str(20 * i), x) for i, x in enumerate(d)]))


@ask("Forces", "Work and springs", 2, "p2")
def work_done(r):
    who, thing, f, d = r.choice([("Dan", "a trolley", 60, 15), ("Priya", "a crate", 120, 8), ("Omar", "a broken-down car", 400, 25), ("Grace", "a pram", 25, 200), ("Josh", "a sledge", 45, 30), ("Mia", "a lawnmower", 80, 40)])
    return [number(f"{who} pushes {thing} with a force of {f} N for {d} m along a straight, flat path. The force is in the direction of movement. Calculate the work done by {who}.", show(f * d), f"{f} × {d}, or work done = force × distance", unit="J", check=f"{f}*{d}")]


@ask("Forces", "Stopping distances", 2, "p2")
def stopping_total(r):
    a, b, v = r.choice([(9, 14, 30), (12, 24, 40), (15, 38, 50), (18, 55, 60), (6, 6, 20), (21, 75, 70)])
    return whole([number("Calculate the stopping distance.", a + b, unit="m", check=f"{a}+{b}"),
                  words("State what is meant by thinking distance.", 1, ["the distance travelled during the driver's reaction time, or before the driver presses the brake"], "It is how far the car travels during the driver's reaction time.", "the time it takes to react")],
                 f"At {v} mph, a car has a thinking distance of {a} m and a braking distance of {b} m.")


add("Magnetism", "Magnets and electromagnets", 2, words("Describe how to use a small compass to plot the magnetic field around a bar magnet on a sheet of paper.", 3,
    ["place the compass near a pole of the magnet and mark where the needle points, using a dot", "move the compass so that its other end (or tail) is at the dot, and mark the new position of the tip", "repeat until the line reaches the other pole or the edge of the paper, then join the dots", "add arrows from north to south, or start again from different places to get more field lines"],
    "Put the compass near the north pole and mark a dot where the needle points. Move the compass so its tail is on the dot and mark the tip again. Keep going until you reach the south pole, then join the dots.", "use iron filings"), only="p2")

add("Waves", "Electromagnetic spectrum", 2, claim("Josh says, \"Microwaves travel faster than radio waves through space, because they have a higher frequency.\" Is Josh correct?", False,
    ["all electromagnetic waves travel at the same speed in space (a vacuum), or both travel at 300,000,000 m/s", "microwaves have a shorter wavelength than radio waves, so a higher frequency does not mean a higher speed"],
    "No, because all electromagnetic waves travel at the same speed in space. Microwaves do have a higher frequency, but they also have a shorter wavelength.", "microwaves are slower"), only="p2")

add("Forces", "Newton's laws", 2, words("A swimmer pushes backwards on the water with their hands. Use Newton's third law to explain why the swimmer moves forwards.", 2,
    ["the water pushes the swimmer forwards", "the two forces are equal in size", "the two forces are in opposite directions, or for every force there is an equal and opposite force"],
    "The water pushes forwards on the swimmer with a force that is equal in size and opposite in direction.", "the swimmer is stronger than the water, or the forces cancel out"), only="p2")

add("Waves", "Electromagnetic spectrum", 2,
    words("Describe two ways that ultraviolet waves from the Sun can harm people.", 2,
          ["they can cause sunburn, or make skin age early", "they can increase the risk of skin cancer", "they can damage the eyes"], "Ultraviolet can cause sunburn and increase the risk of skin cancer.", "it is hot, or it burns, with no mention of skin"),
    words("Give one way that people can protect themselves from ultraviolet waves.", 1, ["use sun cream, or cover up with clothing or a hat, or stay in the shade, or wear sunglasses that block ultraviolet"], "Use sun cream."), only="p2")

# ---------------------------------------------------------------- level 3


@ask("Forces", "Work and springs", 3, "p2")
def spring_constant(r):
    start, ext, k = r.choice([(12, 5, 80), (10, 4, 50), (8, 10, 25), (15, 20, 40), (6, 8, 75), (9, 5, 60)])
    f = k * ext / 100
    return [number(f"A spring is {start} cm long. When a force of {show(f)} N pulls on it, the spring becomes {start + ext} cm long. Calculate the spring constant of the spring in N/m.", k, f"extension = {start + ext} − {start} = {ext} cm", f"{ext} cm = {show(ext / 100)} m", f"{show(f)} ÷ {show(ext / 100)}, or spring constant = force ÷ extension with your own extension", unit="N/m", check=f"{show(f)}/(({start + ext}-{start})/100)")]


add("Forces", "Stopping distances", 3, words("Explain how three different things can increase the braking distance of a car.", 3,
    ["a higher speed, because the car has more kinetic energy that the brakes must transfer, or more work must be done to stop it", "a wet or icy road, because there is less friction between the tyres and the road", "worn (or bald) tyres, because they have less grip on the road", "worn brakes, because they give a smaller braking force", "a heavier car or load, because it has more kinetic energy, or needs more force to slow down at the same rate"],
    "At a higher speed the car has more kinetic energy, so more work must be done to stop it. On an icy road there is less friction with the tyres. Worn brakes give a smaller braking force.", "tiredness, alcohol or phones, which change the thinking distance"), only="p2")


@ask("Forces", "Motion", 3, "p2")
def velocity_table(r):
    a, thing = r.choice([(1.5, "tram"), (2, "car"), (2.5, "car"), (3, "motorbike"), (0.5, "train"), (0.8, "bus")])
    top = a * 8
    return whole([number(f"Calculate the acceleration of the {thing} during the first 8 seconds.", show(a), f"change in velocity = {show(top)} m/s", f"{show(top)} ÷ 8, or acceleration = change in velocity ÷ time", unit="m/s²", check=f"{show(top)}/8"),
                  words(f"Describe the motion of the {thing} between 8 and 16 seconds.", 1, ["it moves at a constant velocity, or a steady speed, or its acceleration is zero"], "It moves at a constant velocity.", "it has stopped")],
                 f"The table shows the velocity of a {thing} on a straight track or road.", table(["Time (s)", "Velocity (m/s)"], *[[t, show(min(a * t, top))] for t in (0, 4, 8, 12, 16)]))


@ask("Forces", "Newton's laws", 3, "p2")
def resultant_acceleration(r):
    thing, m, drag, a = r.choice([("car", 1200, 400, 2), ("boat", 800, 300, 0.5), ("motorbike", 250, 150, 4), ("van", 2000, 700, 1.5), ("go-kart", 160, 80, 2.5), ("lorry", 7500, 1500, 0.6)])
    f = m * a + drag
    return [number(f"A {thing} has a mass of {m} kg. Its driving force is {show(f)} N and the resistive forces on it add up to {drag} N. Calculate the acceleration of the {thing}.", show(a), f"resultant force = {show(f)} − {drag} = {show(m * a)} N", f"{show(m * a)} ÷ {m}, or acceleration = resultant force ÷ mass with your own force", unit="m/s²", check=f"({show(f).replace(',', '')}-{drag})/{m}")]


add("Waves", "Waves", 3,
    words("Describe how to measure the wavelength of the waves.", 2,
          ["take a photo of the waves, or use a flashing light (strobe), so that they seem to stay still", "use a ruler to measure the distance across several waves", "divide that distance by the number of waves"],
          "Use a ruler to measure the distance across 10 waves on a photo of the shadows, then divide by 10.", "measure one wave, with no way of doing it"),
    words("Describe how to measure the frequency of the waves.", 2,
          ["count how many waves pass a point", "use a stopwatch or timer to measure the time this takes, or count for a set time such as 10 seconds", "divide the number of waves by the time in seconds"],
          "Count how many waves pass a point in 10 seconds, then divide the number by 10.", "count the waves, with no mention of time"),
    stem="A ripple tank has a motor that makes water waves, and a lamp that shows their shadows on a screen. The shadows are the same size as the waves.", only="p2")

add("Magnetism", "Magnets and electromagnets", 3, words("An electromagnet is made from a coil of insulated wire connected to a battery. Describe three ways to make its magnetic field stronger.", 3,
    ["increase the current, or use a battery with a higher potential difference", "add more turns to the coil", "put an iron core inside the coil", "push the turns closer together, without changing the number of turns"],
    "You could increase the current, add more turns to the coil, and put an iron core inside it.", "use a bigger magnet, or a bigger coil"), only="p2")

add("Forces", "Newton's laws", 3, claim("A car travels along a straight, flat road at a steady 30 m/s. Zara says, \"The driving force must be bigger than the resistive forces, or the car would stop.\" Is Zara correct?", False,
    ["the velocity is constant, so the resultant force is zero, or the acceleration is zero", "the driving force and the resistive forces are equal in size, or balanced", "if the driving force were bigger, the car would accelerate or speed up"],
    "No, because the car has a constant velocity, so the resultant force is zero. The driving force is equal to the resistive forces. If the driving force were bigger, the car would speed up.", "there are no forces on the car"), only="p2")


@ask("Waves", "Waves", 3, "p2")
def count_waves(r):
    n, t, w = r.choice([(20, 10, 1.5), (30, 60, 8), (12, 30, 5), (15, 60, 12), (40, 20, 0.8), (18, 60, 10)])
    f = n / t
    return whole([number("Calculate the frequency of the waves.", show(f), f"{n} ÷ {t}, or number of waves ÷ time", unit="Hz", check=f"{n}/{t}"),
                  number(f"The wavelength is {show(w)} m. Calculate the speed of the waves.", show(f * w), f"your own frequency × {show(w)}", unit="m/s", check=f"{n}/{t}*{w}")],
                 f"{r.choice(PEOPLE)} watches water waves go past a post. {n} complete waves pass the post in {t} seconds.")


@ask("Forces", "Work and springs", 3, "p2")
def spring_limit(r):
    e = r.choice([1.5, 2, 2.5, 3, 4])
    odd = [e * 5 + e * 0.6, e * 6 + e * 1.8]
    rows = [[n, show(e * n)] for n in range(1, 5)] + [[5, show(odd[0])], [6, show(odd[1])]]
    return whole([number("Calculate the extension you would expect for a force of 2.5 N.", show(e * 2.5), f"extension for each newton = {show(e)} cm, or halfway between {show(e * 2)} and {show(e * 3)}", unit="cm", check=f"{e}*2.5"),
                  words("State how the results show that the spring went past its limit of proportionality.", 1, [f"after 4 N, the extension goes up by more than {show(e)} cm for each newton, or the extension is no longer directly proportional to the force"], f"Up to 4 N each newton adds {show(e)} cm, but after that each newton adds more.", "the extension got bigger")],
                 "The table shows how a spring stretches.", table(["Force (N)", "Extension (cm)"], *rows))


# ---------------------------------------------------------------- level 4


@ask("Forces", "Motion", 4, "p2")
def braking_force(r):
    v, d, m = r.choice([(20, 40, 1200), (10, 10, 900), (30, 90, 1500), (20, 50, 1000), (12, 24, 800), (15, 25, 1400)])
    a = v * v / (2 * d)
    return whole([number("Calculate the size of the deceleration of the car.\n\nfinal velocity² − starting velocity² = 2 × acceleration × distance", show(a), f"{v}² = {v * v}, or puts the numbers into the equation: 0 − {v}² = 2 × a × {d}", f"{v * v} ÷ {2 * d}, or rearranges to acceleration = velocity² ÷ (2 × distance)", unit="m/s²", check=f"{v}**2/(2*{d})"),
                  number("Calculate the size of the braking force.", show(m * a), f"{m} × your own deceleration, or force = mass × acceleration", unit="N", check=f"{m}*{v}**2/(2*{d})")],
                 f"A car of mass {m} kg is moving at {v} m/s. The driver brakes, and the car stops after a braking distance of {d} m.")


@ask("Forces", "Stopping distances", 4, "p2")
def reaction_table(r):
    t, k = r.choice([(0.6, 0.075), (0.7, 0.08), (0.5, 0.07), (0.8, 0.0725), (0.65, 0.065)])
    speeds, pick = [10, 20, 30, 40], r.choice([20, 30])
    return whole([number("Calculate the driver's reaction time.", show(t), f"{show(t * pick)} ÷ {pick}, or time = thinking distance ÷ speed, using any row of the table", unit="seconds", check=f"{show(t * pick)}/{pick}"),
                  words("Use the table to state what happens to the thinking distance when the speed doubles.", 1, ["it doubles, or is 2 times bigger"], "The thinking distance doubles.", "it goes up, with no mention of how much"),
                  words("Use the table to state what happens to the braking distance when the speed doubles.", 1, ["it is 4 times bigger, or it quadruples"], "The braking distance is 4 times bigger.", "it goes up, or it doubles")],
                 "The table shows the thinking and braking distances of one car and driver.",
                 table(["Speed (m/s)", "Thinking distance (m)", "Braking distance (m)"], *[[v, show(t * v), show(k * v * v)] for v in speeds]))


add("Forces", "Work and springs", 4, words("Describe an experiment to find out how the extension of a spring depends on the force pulling it.", 5,
    ["hang the spring from a clamp stand, with a ruler fixed next to it", "measure the length of the spring with no weights on it", "add a known weight, and measure the new length", "extension = new length − original length", "add more weights one at a time and measure each time, to get at least five different forces", "plot a graph of extension against force, or look for a straight line through the origin", "a way to be accurate, such as reading the ruler at eye level, or using a pointer on the spring, or repeating and finding a mean", "a way to be safe, such as wearing goggles, or clamping the stand to the bench, or keeping feet clear of falling weights"],
    "Hang the spring from a clamp stand with a ruler next to it and measure its length with no weights. Hang a 1 N weight on it and measure the new length at eye level. Subtract the original length to find the extension. Add more weights one at a time and measure each time. Plot a graph of extension against force.", "measure the length with no mention of finding the extension"), only="p2")


@ask("Forces", "Work and springs", 4, "p2")
def braking_distance_energy(r):
    thing, m, v, f = r.choice([("cyclist and bike", 80, 10, 200), ("car", 1000, 20, 5000), ("van", 2400, 15, 6000), ("scooter and rider", 90, 8, 160), ("car", 1200, 30, 7500), ("motorbike and rider", 300, 20, 2400)])
    e = m * v * v / 2
    return [number(f"A {thing} with a total mass of {m} kg moves at {v} m/s. The brakes give a constant total force of {f} N. Calculate the distance needed to stop.", show(e / f), f"kinetic energy = 0.5 × {m} × {v}², or deceleration = {f} ÷ {m}",
                   f"kinetic energy = {show(e)} J, or uses 0 − {v}² = 2 × acceleration × distance", f"{show(e)} ÷ {f}, or work done = kinetic energy, or the equation with your own deceleration", unit="m", check=f"0.5*{m}*{v}**2/{f}")]


add("Waves", "Waves", 4, words("Compare light waves with sound waves.", 5,
    ["light is transverse and sound is longitudinal", "in light the vibrations are at right angles to the direction the energy travels, but in sound they are parallel to it", "light can travel through a vacuum (space), but sound needs a material (medium) to travel through", "light travels much faster than sound in air", "sound has areas of compression and rarefaction, but light has peaks and troughs", "light is an electromagnetic wave, but sound is made by vibrating particles", "both transfer energy without transferring matter", "both have a frequency and a wavelength, or both obey wave speed = frequency × wavelength, or both can be reflected"],
    "Light waves are transverse but sound waves are longitudinal. In light the vibrations are at right angles to the direction of energy transfer, but in sound they are parallel. Light can travel through a vacuum but sound can't. Light is much faster than sound in air. Both transfer energy without moving matter from place to place.", "you see light and hear sound"), only="p2")

add("Magnetism", "Magnets and electromagnets", 4,
    words("Explain how the electromagnet picks up the parts.", 2,
          ["a current in the coil produces a magnetic field", "the iron core becomes magnetised, or makes the magnetic field stronger", "the steel becomes an induced magnet, or steel is a magnetic material, so it is attracted"],
          "The current in the coil makes a magnetic field. Steel is a magnetic material, so it is attracted.", "the electricity sticks to the steel"),
    words("Explain how the crane drops the parts, and why a permanent magnet would be less useful for this job.", 2,
          ["the current is switched off, so the electromagnet loses its magnetic field", "a permanent magnet always has a magnetic field, or can't be switched off", "the parts would stay stuck to a permanent magnet, or would have to be pulled off"],
          "The current is switched off, so the magnetic field disappears and the parts drop. A permanent magnet can't be switched off.", "electromagnets are stronger"),
    stem="A scrapyard crane uses an electromagnet with an iron core to pick up steel car parts.", only="p2")


@ask("Forces", "Motion", 4, "p2")
def journey_graph(r):
    who = r.choice(PEOPLE)
    a, b = r.choice([(4, 6), (5, 3), (6, 4), (3, 6), (8, 5), (2.5, 5)])      # speeds before and after the stop
    d = [0, a * 50, a * 100, a * 100, a * 100 + b * 50]
    total = d[-1]
    faster = "last" if b > a else "first"
    return whole([number(f"Calculate {who}'s average speed for the whole journey.", show(total / 200), f"{show(total)} ÷ 200, or total distance ÷ total time", unit="m/s", check=f"{show(total)}/200"),
                  words(f"In which part was {who} moving fastest: the first 100 seconds or the last 50 seconds? Explain how the graph shows this.", 2,
                        [f"the {faster} {50 if b > a else 100} seconds", f"the line is steepest there, or has the largest gradient", f"works out both speeds: {show(a)} m/s and {show(b)} m/s"],
                        f"It was the {faster} {50 if b > a else 100} seconds, because the line is steepest there.", "the line is highest there")],
                 f"The distance-time graph shows {who}'s bike ride. {who} is {show(a * 100)} m from the start after 100 seconds, and {show(total)} m from the start at the end.",
                 chart("line", "Distance (m) against time (seconds)", [(str(50 * i), x) for i, x in enumerate(d)]))


@ask("Forces", "Newton's laws", 4, "p2")
def trolley_table(r):
    m = r.choice([0.5, 0.8, 1, 1.25, 2])
    who, forces = r.choice(PEOPLE), [0.2, 0.4, 0.6, 0.8]
    return whole([words("State the relationship between the resultant force and the acceleration.", 1, ["they are directly proportional, or doubling the force doubles the acceleration"], "The acceleration is directly proportional to the force.", "the acceleration goes up"),
                  number("Calculate the total mass that was being accelerated.", show(m), f"uses a row of the table, such as 0.4 ÷ {show(0.4 / m)}, or mass = force ÷ acceleration", unit="kg", check=f"0.4/{show(0.4 / m)}"),
                  words("Suggest two ways to make the results more accurate.", 2, ["use light gates and a data logger to measure the motion, instead of a stopwatch", "tilt the track slightly, or use an air track or smoother track, to make up for friction or reduce it", "repeat each reading and find a mean"],
                        "Use light gates instead of a stopwatch, and repeat each reading to find a mean.", "be more careful, or use better equipment")],
                 f"{who} pulls a trolley along a level track with different resultant forces and measures its acceleration.",
                 table(["Resultant force (N)", "Acceleration (m/s²)"], *[[f, show(f / m)] for f in forces]))


add("Waves", "Electromagnetic spectrum", 4,
    words("Explain why X-rays can be harmful.", 2,
          ["X-rays are ionising, or can knock electrons off atoms", "they can damage cells or DNA, or cause mutations", "they can increase the risk of cancer"], "X-rays are ionising, so they can damage cells and increase the risk of cancer.", "X-rays are dangerous, or X-rays make you radioactive"),
    words("Give one reason why the staff stand behind a screen when they take the images.", 1, ["the screen absorbs X-rays, or staff would be exposed many times, so their total dose would build up"], "They take many images, so without the screen their dose would build up.", "to be safe, with no reason"),
    words("Give one reason why a patient does not need to worry much about having one X-ray.", 1, ["one X-ray gives only a small dose, so the risk is very low, or the benefit of finding the problem is greater than the risk"], "One X-ray only gives a small dose, so the risk is very low.", "X-rays are safe"),
    stem="Hospital staff take X-ray images of patients all day.", only="p2")

# ---------------------------------------------------------------- level 5

add("Forces", "Stopping distances", 5, words("A driver is reading a text message while driving quickly on a wet road. A child steps out in front of the car. Explain how each of these things affects the thinking distance, the braking distance and the danger.", 6,
    ["reading a message distracts the driver, so the reaction time is longer", "a longer reaction time increases the thinking distance", "at a higher speed the car travels further during the reaction time, so the thinking distance is longer", "at a higher speed the car has more kinetic energy", "so more work must be done by the brakes, and the braking distance is longer", "a wet road means less friction (or grip) between the tyres and the road", "less friction means a smaller braking force or a longer braking distance, or that the car could skid", "stopping distance = thinking distance + braking distance, so the total is much longer and the car is more likely to hit the child"],
    "Reading a message distracts the driver, so their reaction time is longer and the thinking distance increases. Because the car is fast, it also travels further during the reaction time. A fast car has more kinetic energy, so the brakes must do more work and the braking distance is longer. The wet road gives less friction, which makes the braking distance longer again. The total stopping distance is much longer, so the car is more likely to hit the child.", "it takes longer to stop, with no reason"), only="p2")


@ask("Forces", "Newton's laws", 5, "p2")
def driving_force_graph(r):
    a, m, drag = r.choice([(2, 1200, 500), (1.5, 1000, 300), (2.5, 900, 450), (3, 1100, 600), (0.5, 8000, 1500), (1, 1600, 700)])
    v = [a * 2 * i for i in range(5)] + [a * 8]
    return whole([number("Calculate the acceleration during the first 8 seconds.", show(a), f"{show(a * 8)} ÷ 8, or change in velocity ÷ time", unit="m/s²", check=f"{show(a * 8)}/8"),
                  number("Calculate the resultant force on the vehicle during the first 8 seconds.", show(m * a), f"{m} × your own acceleration, or force = mass × acceleration", unit="N", check=f"{m}*{a}"),
                  number(f"The resistive forces add up to {drag} N at one moment during the first 8 seconds. Calculate the driving force at this moment.", show(m * a + drag), "adds the resistive forces to the resultant force, or driving force − resistive forces = resultant force", unit="N", check=f"{m}*{a}+{drag}")],
                 f"The velocity-time graph shows a vehicle of mass {m} kg moving along a straight road. Its velocity after 8 seconds is {show(a * 8)} m/s.",
                 chart("line", "Velocity (m/s) against time (seconds)", [(str(2 * i), x) for i, x in enumerate(v)]))


add("Forces", "Newton's laws", 5, words("A trolley on a track is pulled by a string that passes over a pulley to some hanging weights. Describe how to use this to investigate how the force on the trolley affects its acceleration.", 6,
    ["hang a known weight on the string, and let the trolley go from rest", "measure the acceleration, for example with light gates and a data logger, or by timing the trolley over measured distances", "change the force by changing the number of weights on the string", "keep the total mass the same, by moving weights between the trolley and the hanger", "tilt the track slightly, or use a low-friction track, to make up for friction", "repeat for each force and find a mean", "use at least five different forces", "plot a graph of acceleration against force, and look for a straight line through the origin", "a way to be safe, such as putting something soft under the falling weights or a stop at the end of the track"],
    "Hang a 1 N weight on the string and release the trolley from rest. Use light gates and a data logger to measure its acceleration. Change the force by moving a weight from the trolley to the hanger, so that the total mass stays the same. Repeat each force three times and find a mean. Use at least five different forces. Plot a graph of acceleration against force and see if it's a straight line through the origin.", "measure the speed only, or \"keep it fair\""), only="p2")


@ask("Forces", "Work and springs", 5, "p2")
def spring_launcher(r):
    k, cm, m, v = r.choice([(200, 10, 0.02, 10), (400, 10, 0.04, 10), (500, 6, 0.05, 6), (100, 20, 0.25, 4), (800, 5, 0.08, 5), (50, 40, 0.32, 5)])
    e = 0.5 * k * (cm / 100) ** 2
    return [number(f"A toy launcher uses a spring with a spring constant of {k} N/m. The spring is stretched by {cm} cm and then released to launch a ball of mass {show(m)} kg. Calculate the speed of the ball when it leaves the launcher. Assume that all the energy stored in the spring is transferred to the ball's kinetic energy store.\n\nelastic potential energy = 0.5 × spring constant × extension²", v,
                   f"extension = {show(cm / 100)} m", f"energy stored = 0.5 × {k} × {show(cm / 100)}² = {show(e)} J", f"{show(e)} = 0.5 × {show(m)} × speed², or puts your own energy equal to the kinetic energy", f"speed² = {v * v}, or speed² = 2 × energy ÷ mass", unit="m/s", check=f"sqrt({k}*({cm}/100)**2/{m})")]


add("Waves", "Electromagnetic spectrum", 5, words("Compare microwaves and gamma rays. Include their wavelengths, their uses and their dangers.", 5,
    ["microwaves have a longer wavelength than gamma rays, or gamma rays have the shortest wavelength", "microwaves have a lower frequency than gamma rays, or gamma rays have the highest frequency", "microwaves are used for cooking food, or for satellite or mobile phone communication", "gamma rays are used to sterilise food or medical equipment, or to treat cancer, or for medical imaging", "gamma rays are ionising, but microwaves are not", "gamma rays can damage DNA or cause mutations or cancer", "microwaves can heat water inside the body, or heat and damage body tissue", "both travel at the same speed in a vacuum, or both are transverse, or both are electromagnetic waves"],
    "Microwaves have a longer wavelength than gamma rays. Microwaves are used for cooking and satellite communication, while gamma rays are used to sterilise medical equipment. Gamma rays are ionising, so they can damage DNA and cause cancer. Microwaves are not ionising, but they can heat body tissue. Both travel at the same speed in a vacuum.", "gamma rays are more dangerous, with no reason"), only="p2")


@ask("Waves", "Waves", 5, "p2")
def wave_to_shore(r):
    period, cm, d = r.choice([(0.5, 80, 24), (2, 300, 60), (0.4, 50, 25), (0.2, 30, 45), (4, 800, 90), (0.8, 160, 50)])
    f, w = 1 / period, cm / 100
    v = f * w
    return [number(f"Waves on a lake have a period of {show(period)} seconds and a wavelength of {cm} cm. Calculate how long a wave takes to travel {d} m to the shore.\n\nperiod = 1 ÷ frequency", show(d / v),
                   f"frequency = 1 ÷ {show(period)} = {show(f)} Hz, or says that a wave moves one wavelength in each period", f"wavelength = {show(w)} m", f"wave speed = {show(f)} × {show(w)} = {show(v)} m/s, or your own frequency × wavelength", f"{d} ÷ {show(v)}, or time = distance ÷ speed", unit="seconds", check=f"{d}/({w}/{period})")]


add("Magnetism", "Magnets and electromagnets", 5,
    words("Describe how Aisha could have done this experiment so that the results are valid.", 4,
          ["wrap insulated wire around an iron core (or nail), and connect it to a power supply", "change the number of turns on the coil, and count the paper clips it picks up each time", "keep the current the same each time, using an ammeter and a variable resistor", "use the same core each time, or the same type and size of paper clip", "repeat each number of turns and find a mean", "switch off the current between readings, so the wire does not get too hot"],
          "Aisha should wrap insulated wire around an iron nail and connect it to a power supply. She should count how many paper clips it picks up with 10 turns, then change the number of turns. The current should be kept the same using an ammeter and a variable resistor. The same nail should be used each time.", "\"keep everything the same\", without saying what"),
    words("Describe what the results show.", 2,
          ["the more turns there are, the more paper clips are picked up, or the stronger the electromagnet is", "uses numbers from the table to support this, for example 20 turns picked up 8 and 40 turns picked up 16", "the number picked up is directly proportional to the number of turns, or each 10 turns adds 4 paper clips"],
          "More turns make the electromagnet stronger, because 20 turns picked up 8 clips but 40 turns picked up 16.", "copying the table with no pattern"),
    stem="Aisha investigates how the number of turns on an electromagnet affects its strength. The table shows the results.",
    picture=table(["Number of turns", "Mean number of paper clips picked up"], [10, 4], [20, 8], [30, 12], [40, 16], [50, 20]), only="p2")


@ask("Forces", "Newton's laws", 5, "p2")
def crane_lift(r):
    m, a = r.choice([(500, 0.2), (200, 0.5), (400, 0.7), (1000, 0.4), (250, 1.2), (600, 0.3)])
    w = m * 9.8
    f = w + m * a
    return whole([number("Calculate the size of the acceleration of the crate.", show(a), f"weight = {m} × 9.8 = {show(w)} N", f"resultant force = {show(f)} − {show(w)} = {show(m * a)} N", f"{show(m * a)} ÷ {m}, or acceleration = your own resultant force ÷ mass", unit="m/s²", check=f"({show(f).replace(',', '')}-{m}*9.8)/{m}"),
                  words("State the direction of the acceleration, and give a reason.", 1, ["upwards, because the pull of the cable is bigger than the weight, or because the resultant force is upwards"], "It is upwards, because the cable's force is bigger than the weight.", "a direction with no reason")],
                 f"A crane lifts a crate of mass {m} kg. The cable pulls straight up on the crate with a force of {show(f)} N. Air resistance is too small to matter. Use g = 9.8 N/kg.")


@ask("Forces", "Motion", 5, "p2")
def train_journey(r):
    km1, min1, stop, km2, v2 = r.choice([(18, 15, 5, 24, 20), (12, 10, 5, 18, 20), (27, 20, 10, 36, 30), (15, 15, 10, 27, 30), (24, 20, 5, 15, 10), (9, 10, 5, 18, 15)])
    t2 = km2 * 1000 // v2
    total, time = (km1 + km2) * 1000, (min1 + stop) * 60 + t2
    v = total / time
    return [number(f"A train travels {km1} km in {min1} minutes. It then stops at a station for {stop} minutes. After that it travels another {km2} km at an average speed of {v2} m/s. Calculate the average speed for the whole journey, including the stop, in m/s. Give your answer to 1 decimal place.", f"{math.floor(v * 10 + 0.5) / 10:.1f}",
                   f"changes kilometres into metres, such as {km2} km = {show(km2 * 1000)} m", f"time for the last part = {show(km2 * 1000)} ÷ {v2} = {show(t2)} s", f"changes minutes into seconds, such as {min1} minutes = {min1 * 60} s", f"total time = {show(time)} s", f"{show(total)} ÷ {show(time)}, or total distance ÷ your own total time", unit="m/s", check=f"({km1}+{km2})*1000/(({min1}+{stop})*60+{km2}*1000/{v2})")]
