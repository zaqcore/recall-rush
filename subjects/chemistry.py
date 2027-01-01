"""GCSE Chemistry papers. Questions and mark schemes written by us, not by an exam board or the AI."""
from subjects.bank import Bank, chart, claim, number, scatter, size, table, words

SIZES = {10: size("10 questions", 35, 40, {k: 2 for k in range(1, 6)}), 15: size("15 questions", 50, 55, {k: 3 for k in range(1, 6)}),
         30: size("Full paper", 70, 75, {k: 4 for k in range(1, 6)})}
BANK = Bank("GCSE Chemistry", "Science", "flask", {}, SIZES, "Topics", {"p1": "Atoms, bonding, reactions and energy", "p2": "Rates, organic, analysis and Earth"},
            note="For Chemistry and Combined Science, both tiers.")
add, ask = BANK.add, BANK.ask

import math
from fractions import Fraction as F

from subjects.bank import whole

PEOPLE = ["Mia", "Amir", "Priya", "Josh", "Leah", "Omar", "Chloe", "Zara", "Tom", "Yusuf", "Aisha", "Callum"]
ATOMS, SEPARATE, BONDS, STRUCTURE, MASS = "Atoms and the periodic table", "Separating mixtures", "Bonding", "Structures and properties", "Conservation of mass"
REACT, ACIDS, ELECTRO, ENERGY = "Reactivity of metals", "Acids and salts", "Electrolysis", "Energy changes"
RATES, REVERSE, OIL, CHROMA, GASES = "Rates of reaction", "Reversible reactions", "Crude oil and fuels", "Chromatography and purity", "Gas tests"
AIR, CLIMATE, WATER, RESOURCES = "The atmosphere", "Climate change and pollution", "Water treatment", "Resources and life cycles"


def show(n, places=None):
    """12.50 -> 12.5, or exactly this many decimal places. Halves round up."""
    n = F(str(n)) if isinstance(n, float) else F(n)
    if places is not None:
        size = 10 ** places
        n = F(math.floor(n * size + F(1, 2)), size)
        return f"{float(n):.{places}f}"
    return str(n.numerator) if n.denominator == 1 else f"{float(n):.4f}".rstrip("0").rstrip(".")


# ================================================================ PAPER 1, LEVEL 1

@ask("Atoms", ATOMS, 1, only="p1")
def count_neutrons(r):
    name, z, a = r.choice([("fluorine", 9, 19), ("sodium", 11, 23), ("aluminium", 13, 27), ("phosphorus", 15, 31), ("potassium", 19, 39), ("iron", 26, 56), ("zinc", 30, 65), ("lithium", 3, 7)])
    return [number(f"An atom of {name} has an atomic number of {z} and a mass number of {a}. Calculate the number of neutrons in the atom.", a - z, f"{a} - {z}, or mass number - atomic number", check=f"{a}-{z}")]


add("Atoms", SEPARATE, 1,
    words("Name the method used to separate sand from water.", 1, ["filtration, or filtering"], "Filtration.", "evaporation, because that loses the water"), only="p1")

add("Bonding", BONDS, 1,
    words("State what happens to electrons in a covalent bond.", 1, ["a pair of electrons is shared between two atoms, or atoms share electrons"], "Two atoms share a pair of electrons.", "electrons are transferred, because that is ionic bonding"), only="p1")

add("Bonding", STRUCTURE, 1,
    words("Give two properties that most metals have.", 2,
          ["they conduct electricity", "they conduct heat", "they are shiny when polished or freshly cut", "they can be bent or hammered into shape (malleable), or drawn into wires (ductile)", "they have high melting points", "they are strong, or have a high density"],
          "They conduct electricity and they can be hammered into shape.", "all metals are magnetic"), only="p1")


@ask("Quantities", MASS, 1, only="p1")
def formula_mass(r):
    formula, atoms = r.choice([("CO₂", [("C", 12, 1), ("O", 16, 2)]), ("H₂O", [("H", 1, 2), ("O", 16, 1)]), ("NH₃", [("N", 14, 1), ("H", 1, 3)]), ("SO₂", [("S", 32, 1), ("O", 16, 2)]),
                               ("CH₄", [("C", 12, 1), ("H", 1, 4)]), ("MgCl₂", [("Mg", 24, 1), ("Cl", 35.5, 2)]), ("Na₂O", [("Na", 23, 2), ("O", 16, 1)]), ("Al₂O₃", [("Al", 27, 2), ("O", 16, 3)])])
    total = sum(F(str(m)) * n for _, m, n in atoms)
    masses = ", ".join(f"{s} = {m}" for s, m, _ in atoms)
    return [number(f"Calculate the relative formula mass of {formula}. Relative atomic masses: {masses}.", show(total),
                   "multiplies a relative atomic mass by the number of those atoms: " + " or ".join(f"{n} × {m} = {show(F(str(m)) * n)}" for _, m, n in atoms if n > 1),
                   check="+".join(f"{n}*{m}" for _, m, n in atoms))]


add("Reactions", REACT, 1,
    words("Name the gas made when magnesium reacts with dilute hydrochloric acid.", 1, ["hydrogen, or H₂"], "Hydrogen.", "carbon dioxide"), only="p1")

add("Reactions", ACIDS, 1,
    number("State the pH of a neutral solution at room temperature.", 7, check="7"),
    words("Name the ion that all acids make when they dissolve in water.", 1, ["hydrogen ion, or H⁺"], "Hydrogen ions, H⁺.", "hydrogen, without saying ion"),
    stem="The pH scale shows how acidic or alkaline a solution is.", only="p1")

add("Reactions", ELECTRO, 1,
    words("Name the positive electrode used in electrolysis.", 1, ["the anode"], "The anode.", "cathode"), only="p1")

add("Energy", ENERGY, 1,
    words("State what happens to the temperature of the surroundings during an exothermic reaction.", 1, ["it goes up, or the surroundings get hotter"], "It goes up."),
    words("Give one example of an exothermic reaction.", 1, ["combustion, or burning a named fuel", "neutralisation, or an acid reacting with an alkali", "a metal reacting with an acid", "a displacement reaction", "respiration", "many oxidation reactions, such as those in hand warmers"],
          "Burning methane.", "melting or boiling, or thermal decomposition"),
    stem="Chemical reactions can transfer energy to or from the surroundings.", only="p1")


# ================================================================ PAPER 1, LEVEL 2

add("Atoms", ATOMS, 2,
    words("Describe the structure of an atom, including where the three types of particle are found.", 3,
          ["it has a small nucleus in the centre", "protons are in the nucleus", "neutrons are in the nucleus", "electrons go around the nucleus in shells (energy levels)", "most of the mass is in the nucleus, or most of the atom is empty space"],
          "An atom has a tiny nucleus in the centre. The nucleus contains protons and neutrons. Electrons move around the nucleus in shells."), only="p1")

add("Atoms", SEPARATE, 2,
    words("Describe how to get dry salt crystals from a solution of salt in water.", 3,
          ["heat the solution gently, for example in an evaporating basin", "stop heating when some water has gone, or when crystals start to form", "leave it to cool, or leave it so the rest of the water evaporates slowly", "filter off the crystals", "dry the crystals with filter paper, or in a warm oven"],
          "Heat the solution gently in an evaporating basin until crystals start to form. Leave it to cool so more crystals grow. Then dry the crystals with filter paper.",
          "filter the solution to get the salt out, because dissolved salt goes through filter paper"), only="p1")

add("Bonding", BONDS, 2,
    words("Describe what happens to the electrons when a sodium atom reacts with a chlorine atom.", 2,
          ["the sodium atom loses one electron", "the chlorine atom gains one electron", "both end up with a full outer shell, or like a noble gas", "Na⁺ and Cl⁻ ions are formed, or a positive sodium ion and a negative chloride ion"],
          "The sodium atom loses its one outer electron and the chlorine atom gains it. This makes Na⁺ and Cl⁻ ions.", "they share electrons"), only="p1")

add("Bonding", STRUCTURE, 2,
    words("Explain why an alloy is usually harder than the pure metal it is made from.", 2,
          ["the atoms in an alloy are different sizes", "the layers of atoms are distorted, or no longer neat and regular", "so the layers can't slide over each other as easily"],
          "An alloy has atoms of different sizes. This distorts the layers, so they can't slide over each other easily.", "alloys have stronger bonds, or are mixed together"), only="p1")


@ask("Quantities", MASS, 2, only="p1")
def mass_of_gas(r):
    before, solid = r.choice([("10.0", "5.6"), ("20.0", "11.2"), ("5.0", "2.8"), ("25.0", "14.0"), ("15.0", "8.4"), ("30.0", "16.8")])
    gas = F(before) - F(solid)
    return whole([number("Calculate the mass of carbon dioxide made.", show(gas), f"{before} - {solid}, or says the total mass stays the same", unit="g", check=f"{before}-{solid}"),
                  words("Explain why the mass of solid in the crucible goes down.", 1, ["carbon dioxide is a gas and escapes into the air"], "Carbon dioxide is a gas, so it escapes from the crucible.", "some of the mass is destroyed or used up")],
                 f"{r.choice(PEOPLE)} heats {before} g of calcium carbonate in an open crucible until it stops reacting. It breaks down into calcium oxide and carbon dioxide. The {solid} g of solid left is all calcium oxide.")


add("Reactions", REACT, 2,
    claim("Is Zara correct?", False,
          ["copper is less reactive than zinc, or is below zinc in the reactivity series", "a less reactive metal can't displace (push out) a more reactive one from its compound, so there is no reaction"],
          "No. Copper is less reactive than zinc, so it can't displace zinc from zinc sulfate and nothing happens."),
    stem="Zara puts a piece of copper into zinc sulfate solution. She says, 'The copper will soon be covered in zinc.'", only="p1")

add("Reactions", ACIDS, 2,
    words("Name the salt that is made.", 1, ["magnesium sulfate, or MgSO₄"], "Magnesium sulfate.", "magnesium sulfide"),
    words("Name the two other products of the reaction.", 1, ["water and carbon dioxide (both needed)"], "Water and carbon dioxide.", "hydrogen"),
    words("Give one thing you would see during the reaction.", 1, ["bubbles, or fizzing", "the solid disappears, or gets smaller"], "The mixture fizzes.", "carbon dioxide is made, because you can't see what the gas is"),
    stem="Solid magnesium carbonate is added to dilute sulfuric acid.", only="p1")

add("Reactions", ELECTRO, 2,
    words("Explain why solid sodium chloride does not conduct electricity but molten sodium chloride does.", 2,
          ["in the solid the ions are held in fixed positions, or can't move", "when molten the ions are free to move", "moving ions carry the charge (current)"],
          "In the solid the ions are fixed in place. When it melts, the ions can move and carry the charge.", "the electrons are free to move"), only="p1")


@ask("Energy", ENERGY, 2, only="p1")
def mean_temperature_rise(r):
    start, mean, a, b = r.choice([18, 19, 20, 21]), r.randint(7, 16), r.choice([1, 2]), r.choice([-2, -1])
    rises = [mean + a, mean + b, mean - a - b]
    return whole([number("Calculate the mean temperature rise.", mean, f"three temperature rises: {rises[0]}, {rises[1]} and {rises[2]}, or a mean highest temperature of {start + mean}°C",
                         f"adds the three rises and divides by 3, or takes {start} away from the mean highest temperature", unit="°C", check=f"({'+'.join(str(start + n) for n in rises)})/3-{start}")],
                 f"{r.choice(PEOPLE)} adds magnesium to acid three times. The acid starts at {start}°C each time.",
                 table(["Test", "1", "2", "3"], ["Highest temperature (°C)", *[start + n for n in rises]]))


# ================================================================ PAPER 1, LEVEL 3

add("Atoms", ATOMS, 3,
    words("Explain why potassium reacts more violently with water than lithium does.", 3,
          ["both have one electron in the outer shell, which is lost when they react", "potassium has more shells, or its outer electron is further from the nucleus", "there is more shielding from the inner shells in potassium",
           "the attraction between the nucleus and the outer electron is weaker in potassium", "so potassium loses its outer electron more easily"],
          "Potassium has more shells than lithium, so its outer electron is further from the nucleus. The attraction to the nucleus is weaker, so the electron is lost more easily.", "potassium is lower in the group, without a reason about electrons"), only="p1")

add("Atoms", SEPARATE, 3,
    words("Explain how fractional distillation separates a mixture of ethanol and water.", 4,
          ["the liquids have different boiling points, or ethanol boils at 78°C and water at 100°C", "the mixture is heated, and the ethanol evaporates (boils) first", "the vapour rises up the fractionating column", "water vapour that rises condenses in the cooler column and runs back down",
           "the temperature is kept at about 78°C, or checked with a thermometer", "ethanol vapour goes into the condenser, where it is cooled and turns back into a liquid"],
          "Ethanol boils at 78°C but water boils at 100°C. When the mixture is heated to about 78°C, the ethanol boils and its vapour rises up the column. Any water vapour condenses and runs back down. The ethanol vapour goes into the condenser, where it cools and turns back into a liquid."),
    picture=table(["Liquid", "Boiling point (°C)"], ["Ethanol", 78], ["Water", 100]), only="p1")

add("Bonding", BONDS, 3,
    words("Compare the bonding in sodium chloride, NaCl, with the bonding in water, H₂O.", 4,
          ["sodium chloride has ionic bonding but water has covalent bonding", "in sodium chloride electrons are transferred from one atom to another", "in water electrons are shared between atoms", "sodium chloride is made of ions but water is made of molecules",
           "in sodium chloride opposite charges attract strongly in all directions, or it forms a giant lattice", "in both, the atoms end up with full outer shells"],
          "Sodium chloride has ionic bonding, but water has covalent bonding. In sodium chloride an electron is transferred from sodium to chlorine, but in water pairs of electrons are shared. Sodium chloride is a giant lattice of ions."), only="p1")

add("Bonding", STRUCTURE, 3,
    words("Explain which substance is an ionic compound.", 3,
          ["it is substance B", "B has a high melting point", "B does not conduct when it is solid", "B conducts when it is molten"],
          "It is B. It has a high melting point, it doesn't conduct as a solid, but it does conduct when it is molten."),
    stem="The table shows some properties of four substances.",
    picture=table(["Substance", "Melting point (°C)", "Conducts as a solid", "Conducts when molten"], ["A", -78, "No", "No"], ["B", 801, "No", "Yes"], ["C", 1085, "Yes", "Yes"], ["D", 1710, "No", "No"]), only="p1")


@ask("Quantities", MASS, 3, only="p1")
def percent_by_mass(r):
    formula, element, share, total, how, masses = r.choice([
        ("CaCO₃", "calcium", 40, 100, "40 + 12 + (3 × 16)", "Ca = 40, C = 12, O = 16"), ("NH₄NO₃", "nitrogen", 28, 80, "(2 × 14) + (4 × 1) + (3 × 16)", "N = 14, H = 1, O = 16"),
        ("MgO", "magnesium", 24, 40, "24 + 16", "Mg = 24, O = 16"), ("Fe₂O₃", "iron", 112, 160, "(2 × 56) + (3 × 16)", "Fe = 56, O = 16"), ("CuO", "copper", 63.5, 79.5, "63.5 + 16", "Cu = 63.5, O = 16"),
        ("H₂SO₄", "sulfur", 32, 98, "(2 × 1) + 32 + (4 × 16)", "H = 1, S = 32, O = 16"), ("NaOH", "sodium", 23, 40, "23 + 16 + 1", "Na = 23, O = 16, H = 1")])
    percent = show(F(str(share)) / F(str(total)) * 100, 1)
    return [number(f"Calculate the percentage by mass of {element} in {formula}. Give your answer to 1 decimal place. Relative atomic masses: {masses}.", percent,
                   f"relative formula mass: {how} = {total}", f"{share} ÷ {total}, or the total mass of {element} ÷ their formula mass", unit="%", check=f"{share}/{total}*100")]


add("Reactions", REACT, 3,
    words("Explain why iron can be extracted from iron oxide by heating it with carbon, but aluminium can't be extracted this way.", 4,
          ["carbon is more reactive than iron", "so carbon takes the oxygen from (displaces iron from) iron oxide", "the iron oxide is reduced, using the word reduced or reduction", "the carbon is oxidised, or carbon dioxide or carbon monoxide forms",
           "aluminium is more reactive than carbon, so carbon can't take its oxygen", "aluminium is extracted by electrolysis instead"],
          "Carbon is more reactive than iron, so it takes the oxygen away from iron oxide. The iron oxide is reduced to iron. Aluminium is more reactive than carbon, so carbon can't remove its oxygen. Electrolysis is used instead."), only="p1")

add("Reactions", ACIDS, 3,
    words("Describe how the pH changes as the sodium hydroxide solution is added.", 2,
          ["the pH goes up", "it starts at 1 (acidic) and ends above 12 (alkaline)", "it changes slowly at first and then rises very quickly at about 20 cm³", "it is neutral (pH 7) when 20 cm³ has been added", "it levels off at the end"],
          "The pH goes up from 1 to over 12. It rises slowly at first, then very quickly at around 20 cm³."),
    words("Name the two ions that react together in the neutralisation.", 1, ["hydrogen ions (H⁺) and hydroxide ions (OH⁻) (both needed)"], "Hydrogen ions and hydroxide ions.", "acid and alkali"),
    words("Name the substance these two ions make.", 1, ["water, or H₂O"], "Water.", "salt, or sodium chloride"),
    stem="Sodium hydroxide solution is slowly added to 20 cm³ of dilute hydrochloric acid. The graph shows the pH of the mixture.",
    picture=chart("line", "pH against volume of sodium hydroxide solution added (cm³)", [("0", 1), ("5", 1.2), ("10", 1.5), ("15", 1.9), ("20", 7), ("25", 12), ("30", 12.3), ("35", 12.4)]), only="p1")

add("Reactions", ELECTRO, 3,
    words("Explain what happens at each electrode when molten lead bromide, PbBr₂, is electrolysed.", 4,
          ["lead forms at the negative electrode (cathode)", "bromine forms at the positive electrode (anode)", "positive lead ions are attracted to the negative electrode", "negative bromide ions are attracted to the positive electrode",
           "lead ions gain electrons, or are reduced", "bromide ions lose electrons, or are oxidised"],
          "The positive lead ions are attracted to the negative electrode. They gain electrons and lead forms. The negative bromide ions go to the positive electrode. They lose electrons and bromine forms.", "bromide forms at the anode"), only="p1")

add("Energy", ENERGY, 3,
    words("Describe what the reaction profile (energy level diagram) for an exothermic reaction looks like, and what it shows.", 3,
          ["the products are lower than the reactants, or have less energy", "the line goes up from the reactants to a peak before it comes down", "the height from the reactants to the peak is the activation energy", "the difference between the reactants and products is the energy given out to the surroundings"],
          "The line starts at the reactants and goes up to a peak. The rise to the peak is the activation energy. Then it goes down to the products, which are at a lower energy than the reactants.", "the temperature goes up, because the diagram shows energy and not temperature"), only="p1")


# ================================================================ PAPER 1, LEVEL 4

add("Atoms", ATOMS, 4,
    words("Compare Mendeleev's periodic table with the periodic table we use today.", 5,
          ["Mendeleev put elements mainly in order of atomic mass (weight), but today they are in order of atomic number", "Mendeleev left gaps for elements that had not been found yet, but today the gaps are filled", "Mendeleev's table had fewer elements",
           "Mendeleev's table had no noble gases (group 0), but today's does", "both put elements with similar properties in the same group", "Mendeleev swapped the order of some elements so that they fitted with similar ones",
           "today's table is linked to electron arrangement, but electrons and protons weren't known about when Mendeleev made his"],
          "Mendeleev ordered elements mainly by atomic mass, but today we use atomic number. He left gaps for elements that hadn't been discovered, and those are now filled. His table had fewer elements and no noble gases. In both tables, elements with similar properties are in the same group."), only="p1")


@ask("Atoms", SEPARATE, 4, only="p1")
def rock_salt(r):
    rock, percent, dish = r.choice([(20, 65), (20, 80), (25, 60), (25, 72), (25, 84), (40, 70), (50, 66), (50, 78)]) + (r.choice(["48.5", "52.3", "61.4", "55.7"]),)
    salt = F(rock * percent, 100)
    full = show(F(dish) + salt, 1)
    return whole([number("Calculate the percentage of salt in the rock salt.", percent, f"mass of salt = {full} - {dish} = {show(salt)} g", f"divides their mass of salt by {rock}", unit="%", check=f"({full}-{dish})/{rock}*100"),
                  words("Suggest one reason why the result may be lower than the true percentage.", 1,
                        ["some salt was left behind, for example on the sand, in the filter paper or in the beaker", "some salt spat out of the dish while it was heated", "not all of the salt dissolved"],
                        "Some salt solution may have stayed on the sand in the filter paper.", "human error, or the water had not all evaporated, because that would make the result too high")],
                 f"{r.choice(PEOPLE)} crushes {rock} g of rock salt, stirs it with warm water and filters out the sand. The solution is then heated in a dish until all the water has gone.",
                 table(["Item", "Mass (g)"], ["Rock salt", rock], ["Empty dish", dish], ["Dish and dry salt", full]))


add("Bonding", BONDS, 4,
    words("Explain how magnesium and oxygen atoms form magnesium oxide, MgO, and why the compound holds together.", 4,
          ["each magnesium atom loses two electrons", "each oxygen atom gains two electrons", "Mg²⁺ ions are formed, or magnesium ions with a 2+ charge", "O²⁻ ions are formed, or oxide ions with a 2- charge", "both ions have full outer shells",
           "the oppositely charged ions attract each other strongly (electrostatic forces)"],
          "Each magnesium atom loses two electrons to become Mg²⁺. Each oxygen atom gains the two electrons to become O²⁻. The opposite charges attract each other strongly, which holds the compound together."),
    stem="Magnesium has the electron arrangement 2,8,2 and oxygen has 2,6.", only="p1")

add("Bonding", STRUCTURE, 4,
    words("Compare the structure and properties of diamond with those of graphite.", 5,
          ["both are made only of carbon atoms, or both are giant covalent structures", "in diamond each carbon has four bonds but in graphite each has three", "graphite is in layers but diamond is a rigid 3D structure", "graphite is soft or slippery because its layers can slide",
           "diamond is very hard because of its many strong bonds", "graphite conducts electricity but diamond doesn't", "graphite has delocalised (free) electrons but diamond has none", "both have very high melting points"],
          "Both are giant covalent structures made of carbon. In diamond each carbon atom makes four bonds, but in graphite it makes three. Graphite has layers that can slide, so it is soft, but diamond is very hard. Graphite conducts electricity because it has delocalised electrons."), only="p1")


@ask("Quantities", MASS, 4, only="p1")
def concentration(r):
    volume, conc, part = r.choice([200, 250, 400, 500]), r.choice([8, 12, 20, 24, 36, 40, 60]), r.choice([25, 50, 75, 100])
    mass = F(conc * volume, 1000)
    return [number(f"{r.choice(PEOPLE)} dissolves {show(mass)} g of sodium chloride in water to make {volume} cm³ of solution, then pours {part} cm³ of it into a beaker. "
                   "Calculate the concentration of the solution in g/dm³. 1 dm³ = 1000 cm³.", conc, f"{volume} ÷ 1000 = {show(F(volume, 1000))} dm³", unit="g/dm³", check=f"{show(mass)}/({volume}/1000)"),
            number("Calculate the mass of sodium chloride in the beaker.", show(F(conc * part, 1000)), f"{part} ÷ 1000 × their concentration, or {part} ÷ {volume} × {show(mass)}", unit="g", check=f"{show(mass)}*{part}/{volume}")]


add("Reactions", REACT, 4,
    words("Describe how to use dilute hydrochloric acid to put zinc, iron and magnesium in order of reactivity. Include how to make it a fair test.", 5,
          ["put the same volume of acid in a test tube for each metal", "use the same concentration of acid each time", "start with the acid at the same temperature each time", "use the same mass of metal, or the same size pieces (surface area)", "add one metal to each tube and watch how fast it bubbles",
           "take a measurement, such as the temperature rise or the volume of gas in a set time", "the metal that bubbles fastest, or gives the biggest temperature rise, is the most reactive"],
          "Put 10 cm³ of acid in three test tubes, all with the same concentration and starting temperature. Add a piece of zinc, iron or magnesium to each one, using the same size pieces. Watch how fast they bubble. The one that bubbles fastest is the most reactive."), only="p1")

add("Reactions", ACIDS, 4,
    words("Compare the reaction of dilute hydrochloric acid with zinc and its reaction with zinc carbonate.", 4,
          ["both make a salt, or both make zinc chloride", "both fizz, or give off a gas", "zinc makes hydrogen but zinc carbonate makes carbon dioxide", "zinc carbonate also makes water but zinc does not", "the gas from zinc gives a squeaky pop with a lighted splint",
           "the gas from zinc carbonate turns limewater cloudy"],
          "Both reactions fizz and both make zinc chloride. Zinc gives off hydrogen, but zinc carbonate gives off carbon dioxide. Zinc carbonate also makes water, and zinc doesn't."), only="p1")

add("Reactions", ELECTRO, 4,
    words("Explain the products made at the electrodes for the two solutions.", 5,
          ["the water in the solutions also gives H⁺ and OH⁻ ions", "positive ions (metal and hydrogen) are attracted to the negative electrode", "copper is less reactive than hydrogen, so copper forms", "sodium is more reactive than hydrogen, so hydrogen forms instead of sodium",
           "chloride ions are attracted to the positive electrode", "chlorine forms in both because chloride (a halide) is there, instead of oxygen from OH⁻ ions", "ions gain electrons at the negative electrode, or lose electrons at the positive electrode"],
          "The water also makes H⁺ and OH⁻ ions. The positive ions go to the negative electrode. Copper is less reactive than hydrogen, so copper forms. Sodium is more reactive than hydrogen, so hydrogen forms instead. The chloride ions go to the positive electrode, and they lose electrons to make chlorine."),
    stem="Two concentrated solutions are electrolysed using graphite electrodes.",
    picture=table(["Solution", "At the negative electrode", "At the positive electrode"], ["Copper chloride", "copper", "chlorine"], ["Sodium chloride", "hydrogen", "chlorine"]), only="p1")

add("Energy", ENERGY, 4,
    number("What volume of sodium hydroxide solution gave the highest temperature?", 25, unit="cm³", check="25"),
    words("Explain why the temperature goes up and then comes down as more sodium hydroxide solution is added.", 4,
          ["the reaction (neutralisation) is exothermic, or gives out energy", "at first, adding more alkali means more acid reacts, so more energy is given out", "at the highest temperature all the acid has just been neutralised", "after that, extra alkali has nothing to react with, so no more energy is given out",
           "the extra alkali is cooler, or the same energy is spread through a bigger volume", "some energy is lost to the surroundings"],
          "Neutralisation is exothermic. At first, more alkali means more acid reacts, so more energy is given out. At the highest temperature all of the acid has been neutralised. After that the extra alkali doesn't react, and because it is cooler it brings the temperature down."),
    stem="Tom adds sodium hydroxide solution, 5 cm³ at a time, to dilute hydrochloric acid in a polystyrene cup. He stirs it and records the temperature each time.",
    picture=chart("line", "Temperature (°C) against volume of alkali added (cm³)", [("0", 20), ("5", 22), ("10", 24), ("15", 25.5), ("20", 27), ("25", 28), ("30", 27), ("35", 26)]), only="p1")


# ================================================================ PAPER 1, LEVEL 5

add("Atoms", ATOMS, 5,
    words("Explain how the results show the order of reactivity of the three halogens.", 3,
          ["chlorine is the most reactive and iodine the least, or the order is chlorine, bromine, iodine", "chlorine displaces (pushes out) bromine and iodine from their compounds", "bromine displaces iodine but not chlorine", "iodine does not displace either of the others",
           "a more reactive halogen displaces a less reactive one"],
          "Chlorine is the most reactive because it displaces both bromine and iodine. Bromine displaces iodine but not chlorine. Iodine doesn't displace anything, so it is the least reactive."),
    words("Explain, using electrons, why chlorine is more reactive than iodine.", 3,
          ["they react by gaining an electron, or both have seven outer electrons", "chlorine has fewer shells, or its outer shell is closer to the nucleus", "chlorine has less shielding from inner electrons", "the nucleus attracts an extra electron more strongly in chlorine", "so chlorine gains an electron more easily"],
          "Halogens react by gaining one electron. Chlorine has fewer shells, so its outer shell is closer to the nucleus. It attracts an extra electron more strongly.", "chlorine loses electrons more easily"),
    stem="Amir adds each halogen to solutions of the other halogens' potassium salts.",
    picture=table(["Halogen added", "Potassium chloride", "Potassium bromide", "Potassium iodide"], ["Chlorine", "not tested", "reaction", "reaction"], ["Bromine", "no reaction", "not tested", "reaction"], ["Iodine", "no reaction", "no reaction", "not tested"]), only="p1")

add("Atoms", SEPARATE, 5,
    words("Describe how simple distillation is used to get pure water from sea water, and explain why it works.", 5,
          ["heat the sea water in a flask until it boils", "water turns into a gas (steam or water vapour)", "the salt stays behind in the flask", "because the salt has a much higher boiling point than water", "the steam goes into a condenser", "the condenser is kept cool, for example by cold water flowing around it",
           "the steam cools and condenses back into liquid water", "the pure water is collected in a beaker"],
          "Heat the sea water in a flask until it boils. The water turns into steam, but the salt stays behind because its boiling point is much higher. The steam goes into a condenser, which is cooled by cold water. The steam condenses into liquid water, which is collected in a beaker."), only="p1")

add("Bonding", BONDS, 5,
    words("Explain why sodium chloride melts at 801°C but methane, CH₄, is a gas at room temperature.", 6,
          ["sodium chloride has a giant ionic lattice structure", "it has strong electrostatic forces between oppositely charged ions", "the forces act in all directions between a huge number of ions", "a lot of energy is needed to overcome these forces, so its melting point is high",
           "methane is made of small (simple) molecules", "the forces between methane molecules (intermolecular forces) are weak", "only a little energy is needed to separate methane molecules, so its boiling point is low", "the strong covalent bonds inside the methane molecules do not break when it boils"],
          "Sodium chloride is a giant ionic lattice. There are strong forces of attraction between the positive and negative ions, so a lot of energy is needed to overcome them. Methane is made of small molecules. The forces between the molecules are weak, so only a little energy is needed to separate them. The covalent bonds inside the molecules don't break.",
          "the covalent bonds in methane are weak"), only="p1")

add("Bonding", STRUCTURE, 5,
    words("Explain, using the structure of metals, why copper conducts electricity, can be bent into shape and has a high melting point.", 5,
          ["copper is made of positive ions (or atoms) in a regular pattern, or in layers", "it has delocalised (free) electrons from the outer shells", "the free electrons can move through the metal and carry charge", "the layers can slide over each other, so it bends without breaking",
           "there is a strong attraction between the positive ions and the free electrons (metallic bonding)", "a lot of energy is needed to overcome this attraction, so the melting point is high", "it is a giant structure"],
          "Copper has layers of positive ions with delocalised electrons between them. The free electrons can move and carry charge, so it conducts. The layers can slide over each other, so it can be bent. The attraction between the ions and the electrons is strong, so it takes a lot of energy to melt it."), only="p1")


@ask("Quantities", MASS, 5, only="p1")
def total_products(r):
    equation, masses, first, second, total, check = r.choice([
        ("CH₄ + 2O₂ → CO₂ + 2H₂O", "H = 1, C = 12, O = 16", "CO₂ = 44", "2H₂O = 2 × 18 = 36", 80, "44+2*18"),
        ("C₃H₈ + 5O₂ → 3CO₂ + 4H₂O", "H = 1, C = 12, O = 16", "3CO₂ = 3 × 44 = 132", "4H₂O = 4 × 18 = 72", 204, "3*44+4*18"),
        ("Fe₂O₃ + 3CO → 2Fe + 3CO₂", "C = 12, O = 16, Fe = 56", "2Fe = 2 × 56 = 112", "3CO₂ = 3 × 44 = 132", 244, "2*56+3*44"),
        ("2NaOH + H₂SO₄ → Na₂SO₄ + 2H₂O", "H = 1, O = 16, Na = 23, S = 32", "Na₂SO₄ = 142", "2H₂O = 2 × 18 = 36", 178, "142+2*18"),
        ("2KOH + H₂SO₄ → K₂SO₄ + 2H₂O", "H = 1, O = 16, S = 32, K = 39", "K₂SO₄ = 174", "2H₂O = 2 × 18 = 36", 210, "174+2*18")])
    return [number(f"Here is a balanced equation: {equation}. Calculate the total relative formula mass of all the products shown in the equation. Relative atomic masses: {masses}.", total, first, second, check=check),
            words("Marble chips react with acid in an open flask on a balance. The reading goes down as they react. Explain why this does not break the law of conservation of mass.", 3,
                  ["the reaction makes a gas, carbon dioxide", "the gas escapes from the flask into the air", "no atoms are made or destroyed, or the atoms are only rearranged", "the total mass of the products, with the gas, equals the mass of the reactants", "in a sealed container the reading would stay the same"],
                  "The reaction makes carbon dioxide gas, which escapes from the flask, so the balance doesn't measure it. No atoms are destroyed. If you added the mass of the gas, the total would be the same as at the start.", "the chips get used up, with nothing about the gas")]


add("Reactions", REACT, 5,
    words("State the order of reactivity of the four metals, starting with the most reactive.", 1, ["magnesium, zinc, iron, copper, in that order"], "Magnesium, zinc, iron, copper."),
    words("Explain how the results show where zinc comes in the order.", 3,
          ["zinc reacts with (displaces the metal from) iron(II) sulfate, so zinc is more reactive than iron", "zinc reacts with copper sulfate, so zinc is more reactive than copper", "zinc does not react with magnesium sulfate, so zinc is less reactive than magnesium",
           "a more reactive metal displaces a less reactive one from its compound"],
          "Zinc reacts with iron(II) sulfate and copper sulfate, so it is more reactive than iron and more reactive than copper. It doesn't react with magnesium sulfate, so it is less reactive than magnesium."),
    words("Describe what you would see when an iron nail is left in copper sulfate solution.", 2,
          ["a brown, orange or pink solid (copper) forms on the nail", "the blue colour of the solution fades, or gets paler", "the solution turns pale green"],
          "The nail gets a coating of orange-brown copper, and the blue colour of the solution fades.", "bubbles, or the nail disappears"),
    stem="Priya puts pieces of four metals into solutions of metal sulfates.",
    picture=table(["Metal", "Copper sulfate", "Iron(II) sulfate", "Magnesium sulfate", "Zinc sulfate"], ["Copper", "not tested", "no reaction", "no reaction", "no reaction"], ["Iron", "reaction", "not tested", "no reaction", "no reaction"],
                  ["Magnesium", "reaction", "reaction", "not tested", "reaction"], ["Zinc", "reaction", "reaction", "no reaction", "not tested"]), only="p1")

add("Reactions", ACIDS, 5,
    words("Describe how to make pure, dry crystals of copper sulfate from solid copper oxide and dilute sulfuric acid.", 6,
          ["warm the acid gently, for example with a water bath or Bunsen burner", "add copper oxide a little at a time and stir", "keep adding until some copper oxide is left over (excess), so all the acid has reacted", "filter the mixture to remove the leftover copper oxide",
           "heat the solution in an evaporating basin to remove some of the water", "stop heating when crystals start to form, or before all the water has gone", "leave it to cool so that crystals form", "filter off the crystals, or dry them with filter paper or in a warm oven"],
          "Warm the acid gently. Add copper oxide a bit at a time and stir, until some is left over and won't react. Filter to remove the extra copper oxide. Heat the blue solution in an evaporating basin until crystals start to form. Leave it to cool so more crystals grow, then dry them with filter paper."), only="p1")

add("Reactions", ELECTRO, 5,
    words("Explain how aluminium is extracted from aluminium oxide by electrolysis, and why the process costs a lot.", 5,
          ["aluminium is too reactive to be extracted with carbon", "aluminium oxide must be molten (or dissolved) so its ions can move", "it is mixed with cryolite, which lowers the melting point or saves energy", "aluminium ions go to the negative electrode and gain electrons, or aluminium forms there",
           "oxide ions go to the positive electrode and lose electrons, or oxygen forms there", "the carbon positive electrodes react with oxygen to make carbon dioxide, so they must be replaced", "a lot of energy is needed, for example electricity for the electrolysis or heat to melt the mixture"],
          "Aluminium oxide is mixed with molten cryolite, which lowers the melting point. The ions can then move. Aluminium ions go to the negative electrode and gain electrons to make aluminium. Oxygen forms at the positive electrode. It costs a lot because so much energy is needed. The carbon electrodes also burn away and have to be replaced."), only="p1")


@ask("Energy", ENERGY, 5, only="p1")
def better_cup(r):
    start, good, less = r.choice([18, 19, 20, 21]), r.choice(["12.5", "14.0", "15.5", "16.0", "13.5"]), r.choice(["2.5", "3.0", "4.5", "5.0"])
    poor = F(good) - F(less)
    a, b = show(start + F(good), 1), show(start + poor, 1)
    begin = show(start, 1)
    return whole([number("Calculate the difference between the two temperature rises.", show(F(less)), f"rise in the polystyrene cup = {a} - {begin} = {show(F(good))}°C", f"rise in the glass beaker = {b} - {begin} = {show(poor)}°C", unit="°C", check=f"({a}-{begin})-({b}-{begin})"),
                  words("Explain why the polystyrene cup with a lid gives a more accurate result.", 2,
                        ["polystyrene is a good insulator, or a poor conductor of heat", "the lid cuts down energy lost by convection or evaporation", "less energy is lost to the surroundings, so the rise measured is closer to the true value"],
                        "Polystyrene is a good insulator, so less energy is lost to the surroundings. The lid also cuts down heat lost by convection and evaporation.", "it keeps the cold out")],
                 f"{r.choice(PEOPLE)} mixes the same amounts of acid and alkali in two different containers.",
                 table(["Container", "Start (°C)", "Highest (°C)"], ["Polystyrene cup with a lid", begin, a], ["Glass beaker with no lid", begin, b]))


# ================================================================ PAPER 2, LEVEL 1

@ask("Rates", RATES, 1, only="p2")
def gas_rate(r):
    rate, secs = r.choice(["0.5", "0.8", "1.2", "1.5", "2", "2.5"]), r.choice([20, 30, 40, 50])
    volume = show(F(rate) * secs)
    return [number(f"A reaction makes {volume} cm³ of gas in {secs} seconds. Calculate the mean rate of reaction in cm³/s.", rate, f"{volume} ÷ {secs}, or volume of gas ÷ time", unit="cm³/s", check=f"{volume}/{secs}")]


add("Rates", REVERSE, 1,
    words("State what the symbol ⇌ in a chemical equation tells you.", 1, ["the reaction is reversible, or can go both ways"], "The reaction is reversible, so it can go in both directions.", "the reaction is balanced"), only="p2")

add("Organic", OIL, 1,
    words("State what a hydrocarbon is.", 1, ["a compound (or molecule) made of hydrogen and carbon only"], "A compound made of only hydrogen and carbon.", "something that contains hydrogen and carbon, without saying only"), only="p2")

add("Analysis", CHROMA, 1,
    words("State what a chemist means by a pure substance.", 1, ["it contains only one element or one compound, with nothing mixed in"], "A single element or compound with nothing else mixed in.", "it is natural, or it is clean"),
    words("Give the reason why the start line in paper chromatography is drawn in pencil and not in ink.", 1, ["pencil does not dissolve in the solvent, or ink would dissolve and move up the paper"], "Pencil doesn't dissolve in the solvent, but ink would run.", "pencil can be rubbed out"),
    stem="Chemists use tests to find out if substances are pure.", only="p2")

add("Analysis", GASES, 1,
    words("Name the gas that makes a glowing splint burst back into flame.", 1, ["oxygen, or O₂"], "Oxygen.", "hydrogen"), only="p2")

add("Earth", AIR, 1,
    words("Name gas A.", 1, ["nitrogen, or N₂"], "Nitrogen."),
    words("Name gas B.", 1, ["oxygen, or O₂"], "Oxygen.", "carbon dioxide, which is much less than 1%"),
    stem="The pie chart shows the gases in dry air today.", picture=chart("pie", "Gases in dry air (%)", [("Gas A", 78), ("Gas B", 21), ("Others", 1)]), only="p2")

add("Earth", CLIMATE, 1,
    words("Give two greenhouse gases found in the atmosphere.", 2, ["carbon dioxide, or CO₂", "methane, or CH₄", "water vapour", "nitrous oxide", "ozone, or CFCs"], "Carbon dioxide and methane.", "oxygen or nitrogen"), only="p2")

add("Earth", WATER, 1,
    words("State what is meant by potable water.", 1, ["water that is safe to drink"], "Water that is safe to drink.", "pure water, because drinking water has other substances dissolved in it"), only="p2")

add("Earth", RESOURCES, 1,
    words("Give two reasons why recycling metals is better than extracting them from ores.", 2,
          ["it uses less energy", "it saves ores, which are limited (finite)", "less waste goes to landfill", "less mining or quarrying is needed, so less land or habitat is damaged", "less carbon dioxide or pollution is made"],
          "It uses less energy and it saves limited metal ores.", "it is good for the environment, without saying how"), only="p2")


# ================================================================ PAPER 2, LEVEL 2

add("Rates", RATES, 2,
    words("Explain why powdered chalk reacts faster with acid than a lump of chalk with the same mass.", 2,
          ["the powder has a larger surface area", "more chalk particles are in contact with the acid", "so collisions happen more often (there are more collisions each second)"],
          "The powder has a bigger surface area, so the acid particles collide with the chalk more often.", "the powder is smaller, with nothing about surface area or collisions"), only="p2")

add("Rates", REVERSE, 2,
    words("State the colour change seen when a few drops of water are added to the white solid.", 1, ["white to blue, or it goes blue again"], "It turns from white to blue."),
    words("Describe the energy changes when this reaction goes in each direction.", 2,
          ["heating the blue crystals is endothermic, or takes in energy", "adding water to the white solid is exothermic, or gives out energy", "the amount of energy is the same in both directions"],
          "Heating the blue crystals takes in energy, so it is endothermic. Adding water gives out the same amount of energy, so that is exothermic."),
    stem="Blue hydrated copper sulfate crystals turn into white anhydrous copper sulfate and water when they are heated. The reaction can be reversed.", only="p2")

add("Organic", OIL, 2,
    words("Describe how crude oil is separated into fractions.", 3,
          ["the oil is heated until most of it evaporates (turns into a gas)", "the vapour goes into a tall column that is hotter at the bottom and cooler at the top", "the vapour rises and cools", "each fraction condenses at a different height, where the temperature is below its boiling point",
           "small molecules with low boiling points are collected near the top, or large ones near the bottom"],
          "Crude oil is heated until it evaporates. The vapour rises up a column that gets cooler towards the top. Each fraction condenses at a different height because they have different boiling points.", "cracking, because that breaks molecules up"), only="p2")


@ask("Analysis", CHROMA, 2, only="p2")
def rf_value(r):
    solvent = r.choice(["8.0", "7.5", "9.0", "8.4", "9.6"])
    spot = r.choice(["2.1", "3.2", "4.6", "5.3", "6.1", "6.7"])
    return [number(f"In paper chromatography a dye moves {spot} cm from the start line, and the solvent moves {solvent} cm from the start line. Calculate the Rf value of the dye. Give your answer to 2 decimal places.",
                   show(F(spot) / F(solvent), 2), f"{spot} ÷ {solvent}, or distance moved by dye ÷ distance moved by solvent", check=f"{spot}/{solvent}")]


add("Analysis", GASES, 2,
    words("Describe the test for carbon dioxide and the result that shows it is there.", 2,
          ["use limewater (calcium hydroxide solution)", "bubble the gas through the liquid, or shake the gas with it", "the liquid turns cloudy or milky"],
          "Bubble the gas through limewater. The limewater turns cloudy if the gas is carbon dioxide.", "it puts out a lighted splint, because other gases do that too"), only="p2")

add("Earth", AIR, 2,
    words("Describe how oxygen first built up in the Earth's atmosphere.", 3,
          ["algae (or other simple organisms) appeared in the oceans", "later, plants evolved and spread, adding more oxygen", "they photosynthesised", "photosynthesis takes in carbon dioxide and gives out oxygen", "it happened slowly, over a very long time (billions of years)"],
          "Algae appeared in the oceans and started to photosynthesise. This took in carbon dioxide and gave out oxygen. Later, plants evolved and made even more oxygen.", "volcanoes gave out the oxygen"), only="p2")

add("Earth", CLIMATE, 2,
    words("Give one problem caused by carbon monoxide.", 1, ["it is toxic (poisonous), or stops blood carrying enough oxygen"], "It is poisonous, because it stops the blood carrying enough oxygen.", "global warming"),
    words("Give one problem caused by sulfur dioxide.", 1, ["it causes acid rain, or damage from acid rain to trees, lakes or stone buildings", "it causes breathing problems"], "It causes acid rain.", "it causes global warming"),
    stem="Burning fuels can release gases that pollute the air.", only="p2")

add("Earth", WATER, 2,
    words("Describe how water from a river is made safe to drink.", 3,
          ["choose a suitable source, or pass the water through a screen (mesh) to remove large objects", "leave it to settle so small solids sink (sedimentation)", "filter it through sand or gravel to remove solid particles", "sterilise it, for example with chlorine, ozone or ultraviolet light", "sterilising kills harmful microorganisms"],
          "The water is left so that solids settle out. Then it is filtered through sand and gravel to remove small bits. Finally chlorine is added to kill microorganisms.", "clean it or purify it, without saying how"), only="p2")

add("Earth", RESOURCES, 2,
    claim("Is Callum correct?", False,
          ["crude oil takes millions of years to form", "it is being used up much faster than it forms, so it will run out (it is finite)"],
          "No. Crude oil takes millions of years to form, and we are using it much faster than that, so it will run out."),
    stem="Callum says, 'Crude oil is renewable, because it is made from the remains of living things.'", only="p2")


# ================================================================ PAPER 2, LEVEL 3

add("Rates", RATES, 3,
    number("At what time did the reaction first finish? Choose from the times plotted on the graph.", 50, unit="s", check="50"),
    words("Explain why the reaction slows down and then stops.", 3,
          ["the reactants are used up as the reaction goes on", "so there are fewer reactant particles in the same volume, or the acid gets less concentrated", "collisions happen less often", "it stops when one of the reactants (the magnesium or the acid) has all been used up"],
          "The magnesium and acid get used up, so there are fewer acid particles in the solution. This means they collide less often. It stops when one of the reactants has run out.", "the particles run out of energy"),
    stem="Magnesium ribbon is added to dilute hydrochloric acid. The graph shows the total volume of hydrogen collected.",
    picture=chart("line", "Volume of hydrogen (cm³) against time (s)", [("0", 0), ("10", 24), ("20", 38), ("30", 46), ("40", 49), ("50", 50), ("60", 50), ("70", 50)]), only="p2")

add("Rates", REVERSE, 3,
    claim("Is Josh correct?", False,
          ["the forward reaction is still happening", "the backward (reverse) reaction is still happening", "both go at the same rate, so the amounts of each substance stay the same"],
          "No. The forward reaction and the backward reaction are both still going. They go at the same rate, so the amounts stay the same."),
    stem="A reversible reaction is left in a sealed container until it reaches equilibrium. Josh says, 'The amounts aren't changing any more, so the reactions have stopped.'", only="p2")

add("Organic", OIL, 3,
    words("Describe how the properties of these hydrocarbons change as the molecules get longer.", 2,
          ["the boiling point gets higher, or they get less volatile (evaporate less easily)", "they get more viscous (thicker, or less runny)", "they get less flammable, or harder to set alight"],
          "As the molecules get longer the boiling point goes up. They also get more viscous."),
    words("Explain the pattern in the boiling points.", 2,
          ["there are stronger forces between larger molecules (intermolecular forces)", "so more energy is needed to separate the molecules", "only the forces between molecules are overcome when it boils, not the covalent bonds inside them"],
          "Larger molecules have stronger forces between them, so more energy is needed to separate them.", "the covalent bonds get stronger, or are broken when it boils"),
    stem="The table shows some hydrocarbons found in crude oil.",
    picture=table(["Hydrocarbon", "Carbon atoms", "Boiling point (°C)"], ["Methane", 1, -162], ["Propane", 3, -42], ["Hexane", 6, 69], ["Decane", 10, 174]), only="p2")

add("Analysis", CHROMA, 3,
    words("Explain what the results show about the dyes in the black ink.", 3,
          ["the ink contains at least three dyes, because it made three spots", "it contains red dye, because a spot moved the same distance, 2.1 cm", "it contains blue dye, because a spot moved the same distance, 6.0 cm", "it does not contain yellow dye, because no spot moved 4.5 cm",
           "it contains an unknown dye, because the spot at 7.4 cm doesn't match any of the others"],
          "The ink is a mixture of at least three dyes, because there are three spots. It contains the red and blue dyes, because the ink has a spot at 2.1 cm like the red dye and one at 6.0 cm like the blue dye. The spot at 7.4 cm is an unknown dye."),
    stem="Black ink and three known dyes are put on the same piece of chromatography paper.",
    picture=table(["Sample", "Distance moved by spots (cm)"], ["Black ink", "2.1, 6.0 and 7.4"], ["Red dye", "2.1"], ["Yellow dye", "4.5"], ["Blue dye", "6.0"]), only="p2")

add("Analysis", GASES, 3,
    words("Omar has three unlabelled tubes of gas. One is oxygen, one is hydrogen and one is carbon dioxide. Describe tests he could do to find out which is which.", 4,
          ["put a glowing splint into the gas", "the splint relights if the gas is oxygen", "hold a lighted (burning) splint at the mouth of the tube", "there is a squeaky pop if the gas is hydrogen", "shake the gas with limewater, or bubble it through limewater", "the limewater goes cloudy if the gas is carbon dioxide"],
          "He could put a glowing splint in some of the gas, and it will relight if it is oxygen. He could hold a burning splint at the mouth of the tube, and hydrogen gives a squeaky pop. The gas that turns limewater cloudy is carbon dioxide.", "smell the gases"), only="p2")

add("Earth", AIR, 3,
    words("Explain why there is much less carbon dioxide in the atmosphere now than there was billions of years ago.", 3,
          ["carbon dioxide dissolved in the oceans when they formed", "carbon was locked up in sedimentary rocks such as limestone, for example from shells or carbonates", "algae and plants took in carbon dioxide for photosynthesis", "carbon was locked up in fossil fuels such as coal, oil and gas"],
          "When the oceans formed, a lot of carbon dioxide dissolved in them. Some of it ended up in sedimentary rocks like limestone. Algae and plants also took it in for photosynthesis.", "it escaped into space, or people have used it up"), only="p2")

add("Earth", CLIMATE, 3,
    words("Explain how greenhouse gases keep the Earth warm.", 4,
          ["short wavelength radiation from the Sun passes through the atmosphere", "the Earth's surface absorbs this radiation and warms up", "the surface gives out longer wavelength (infrared) radiation", "greenhouse gases absorb the infrared radiation", "they give it out again in all directions, so some goes back to Earth",
           "without them, more energy would escape into space and the Earth would be colder"],
          "Short wavelength radiation from the Sun passes through the atmosphere and is absorbed by the Earth's surface. The warm surface gives out infrared radiation, which has a longer wavelength. Greenhouse gases absorb this and send some of it back to Earth.",
          "the ozone layer has a hole in it, or the gases reflect the Sun's rays"), only="p2")

add("Earth", WATER, 3,
    words("Compare making drinking water from sea water with making it from fresh water, such as a lake.", 4,
          ["sea water must have the salt removed (desalination), but fresh water has much less dissolved in it", "sea water can be distilled (boiled and condensed)", "fresh water is filtered to remove solids", "fresh water is sterilised, for example with chlorine, to kill microorganisms", "making it from sea water uses much more energy, or costs much more",
           "using sea water makes very salty waste water that has to be got rid of", "sea water is useful in dry places by the sea that have little fresh water"],
          "Sea water has a lot of salt in it, so the salt must be taken out, for example by distillation. This uses much more energy, so it costs more. Fresh water only has to be filtered to remove solids, and then sterilised with chlorine."), only="p2")


@ask("Earth", RESOURCES, 3, only="p2")
def recycling_energy(r):
    ore, again, kg = r.choice([190, 200, 210, 220]), r.choice([10, 11, 12]), r.choice([20, 30, 50, 80, 150, 200])
    return whole([number(f"Calculate how much energy is saved by making {kg} kg of aluminium from recycled cans and not from ore.", (ore - again) * kg, f"{ore} - {again} = {ore - again} MJ saved for each kg, or {ore} × {kg} = {ore * kg} MJ or {again} × {kg} = {again * kg} MJ",
                         f"multiplies their saving by {kg}, or takes one total away from the other", unit="MJ", check=f"({ore}-{again})*{kg}")],
                 "The table shows roughly how much energy one company uses to make aluminium.", table(["Made from", "Energy for each kg (MJ)"], ["Aluminium ore", ore], ["Recycled cans", again]))


# ================================================================ PAPER 2, LEVEL 4

add("Rates", RATES, 4,
    words("Explain, using ideas about particles, why raising the temperature and raising the concentration both make a reaction faster.", 5,
          ["particles must collide with enough energy (the activation energy) to react", "at a higher temperature the particles move faster, or have more energy", "at a higher temperature more of the collisions have enough energy to react", "faster particles collide more often",
           "at a higher concentration there are more particles in the same volume", "so at a higher concentration there are more collisions each second", "more successful collisions each second means a faster rate"],
          "Particles need to collide with enough energy to react. At a higher temperature they move faster, so they collide more often, and more of the collisions have the activation energy. At a higher concentration there are more particles in the same volume, so collisions happen more often.",
          "more collisions, without saying more often or each second"), only="p2")

add("Rates", REVERSE, 4,
    words("Explain what is happening in the tube.", 4,
          ["the solid breaks down (decomposes) when it is heated", "it makes ammonia gas", "it makes hydrogen chloride gas", "the gases rise up the tube", "near the top it is cooler, so the two gases react together", "ammonium chloride forms again, so the reaction is reversible"],
          "When it is heated, ammonium chloride breaks down into ammonia gas and hydrogen chloride gas. The gases go up the tube. At the top it is cooler, so they react together and make solid ammonium chloride again.", "the solid melts, or it simply evaporates and condenses"),
    stem="A student gently heats white ammonium chloride, NH₄Cl, at the bottom of a test tube. The white solid at the bottom disappears, and a white solid appears near the cool top of the tube.", only="p2")

add("Organic", OIL, 4,
    words("Compare complete combustion with incomplete combustion of a hydrocarbon fuel, and explain why incomplete combustion is dangerous.", 5,
          ["complete combustion happens when there is plenty of oxygen", "incomplete combustion happens when there isn't enough oxygen", "complete combustion makes carbon dioxide and water", "incomplete combustion can make carbon monoxide", "incomplete combustion can make soot (carbon particles)",
           "carbon monoxide is toxic because it stops the blood carrying enough oxygen", "carbon monoxide has no colour or smell, so people don't notice it", "soot can cause breathing problems", "complete combustion releases more energy from the same amount of fuel"],
          "Complete combustion happens with plenty of oxygen and makes carbon dioxide and water. Incomplete combustion happens when there isn't enough oxygen, and it can make carbon monoxide and soot. Carbon monoxide is toxic because it stops the blood carrying oxygen. You can't see or smell it, so you might not notice."), only="p2")


@ask("Analysis", CHROMA, 4, only="p2")
def same_rf(r):
    rf, first, second = r.choice(["0.25", "0.4", "0.5", "0.6", "0.75", "0.8"]), r.choice([8, 10]), r.choice([6, 12, 14, 16])
    spot = show(F(rf) * first)
    return [number(f"A dye moves {spot} cm when the solvent moves {first} cm. The test is done again with the same paper and solvent, but the solvent moves {second} cm. Calculate how far the dye moves this time.", show(F(rf) * second),
                   f"Rf value = {spot} ÷ {first} = {rf}, or {second} ÷ {first} = {show(F(second, first))}", f"their Rf value × {second}, or {spot} × their scale factor", unit="cm", check=f"{spot}/{first}*{second}"),
            words("Explain why the solvent must be below the start line when the paper is first put into the beaker.", 2,
                  ["the spots would be under the solvent, or touch the liquid in the beaker", "the dyes would dissolve into the solvent in the beaker, or wash off the paper", "so the dyes wouldn't travel up the paper to be separated"],
                  "If the solvent was above the line, the spots would be under the liquid. The dyes would dissolve into the solvent in the beaker and not move up the paper.", "it would mess up the results")]


add("Analysis", GASES, 4,
    words("Name the gas.", 1, ["chlorine, or Cl₂"], "Chlorine.", "chloride"),
    words("Describe how to do this test safely and correctly.", 3,
          ["work in a fume cupboard, or a very well aired room, because the gas is toxic", "wear eye protection", "make the litmus paper damp first", "hold the paper in the gas or at the mouth of the tube, without breathing the gas in", "only make or use a small amount of the gas"],
          "Do the test in a fume cupboard because the gas is toxic, and wear goggles. Make the litmus paper damp, then hold it at the mouth of the tube.", "be careful"),
    stem="A gas made in an experiment turns damp blue litmus paper red and then bleaches it white.", only="p2")

add("Earth", AIR, 4,
    words("Compare what scientists think the Earth's early atmosphere was like with the atmosphere today.", 4,
          ["the early atmosphere was mostly carbon dioxide, but today there is only a tiny amount (about 0.04%)", "the early atmosphere had little or no oxygen, but today it is about 21% (one fifth)", "today it is mostly nitrogen (about 78%), but early on there was less nitrogen", "the early atmosphere had a lot of water vapour, much of which condensed to form the oceans",
           "the early atmosphere came from gases given out by volcanoes", "the early atmosphere may have had small amounts of methane or ammonia"],
          "Scientists think the early atmosphere was mostly carbon dioxide, but today there is only about 0.04%. There was little or no oxygen, but now it is about 21%. Today's air is mostly nitrogen. The early atmosphere also had lots of water vapour, which condensed to make the oceans."), only="p2")

add("Earth", CLIMATE, 4,
    number("Calculate the increase in carbon dioxide from 1960 to 2020.", 97, unit="parts per million", check="414-317"),
    words("Explain why it is hard for scientists to predict exactly how the climate will change in the future.", 3,
          ["the Earth's climate is very complicated, with many factors that affect each other", "computer models have to be simplified, or can't include everything", "nobody knows how much greenhouse gas people will give out in future", "natural events, such as volcanic eruptions, can't be predicted far ahead",
           "changes can differ from one part of the world to another"],
          "The climate is very complicated because lots of factors affect each other. Computer models have to be simplified. We also don't know how much carbon dioxide people will give out in the future.", "scientists don't agree that the climate is changing"),
    stem="The table shows the amount of carbon dioxide measured in the air.",
    picture=table(["Year", "1960", "1980", "2000", "2020"], ["Carbon dioxide (parts per million)", 317, 339, 370, 414]), only="p2")


@ask("Earth", WATER, 4, only="p2")
def dissolved_solids(r):
    volume, left, dish = r.choice([100, 200, 250]), r.choice(["0.02", "0.03", "0.04", "0.05"]), r.choice(["42.15", "38.60", "45.32", "51.24"])
    after = show(F(dish) + F(left), 2)
    return whole([number("Calculate the mass of dissolved solids in 1 dm³ of the water. 1 dm³ = 1000 cm³.", show(F(left) * 1000 / volume), f"mass of solid = {after} - {dish} = {left} g", f"multiplies their mass by {1000 // volume}, or by 1000 ÷ {volume}", unit="g", check=f"({after}-{dish})*1000/{volume}"),
                  words("The water is safe to drink. Explain why a chemist would not call it pure.", 2,
                        ["in chemistry, pure means only one substance, or nothing but water molecules", "this water has other substances dissolved in it, or solid was left in the dish", "drinking water only needs low enough levels of dissolved substances and microbes to be safe"],
                        "To a chemist, pure means that there is only one substance. This water left some solid in the dish, so it has other substances dissolved in it.", "it is dirty")],
                 f"{r.choice(PEOPLE)} heats {volume} cm³ of bottled water in a dish until all the water has gone.",
                 table(["Item", "Mass (g)"], ["Empty dish", dish], ["Dish and dry solid", after]))


add("Earth", RESOURCES, 4,
    words("Use the table and your own knowledge to evaluate which type of bag is better for the environment.", 4,
          ["the plastic bag takes less energy to make", "the plastic bag uses much less water", "the plastic bag makes less solid waste", "plastic is made from crude oil, which is finite, but paper comes from trees, which can be replanted", "paper rots (is biodegradable) but most plastic bags stay in the environment for a very long time",
           "it depends how many times each bag is reused, and a plastic bag is stronger so can be reused more", "decides which bag is better and backs it up with a figure from the table or another fact"],
          "The plastic bag takes less energy to make and uses much less water. However, it is made from crude oil, which is finite, and it doesn't rot. Overall I think the plastic bag is better if it is reused many times, because its impact is then shared between all the uses."),
    stem="A company compares the impact of making one plastic bag and one paper bag.",
    picture=table(["Impact of one bag", "Plastic", "Paper"], ["Energy used (MJ)", 1.5, 1.7], ["Fresh water used (litres)", 0.2, 3.8], ["Solid waste (g)", 14, 50]), only="p2")


# ================================================================ PAPER 2, LEVEL 5

add("Rates", RATES, 5,
    words("Describe how to investigate the effect of concentration on the rate of this reaction. Include how to make it a fair test.", 6,
          ["draw a cross on paper and put the flask on top of it", "measure the sodium thiosulfate solution into the flask, using a measuring cylinder", "add the acid, swirl, and start a timer straight away", "look down through the flask and stop the timer when the cross can't be seen",
           "repeat with different concentrations of sodium thiosulfate, for example by adding water to it", "keep the total volume of liquid the same", "keep the temperature the same", "use the same volume and concentration of acid, or the same cross, flask or person looking", "repeat each concentration and find a mean time",
           "a shorter time means a faster rate, or use 1 ÷ time as the rate"],
          "Draw a cross on paper and stand a flask on it. Measure sodium thiosulfate solution into the flask. Add the acid, swirl it and start a timer. Look down from above and stop the timer when you can't see the cross. Repeat with different concentrations of sodium thiosulfate, made by adding water. Keep the total volume and the temperature the same. Do each one three times and find the mean."),
    stem="Sodium thiosulfate solution reacts with dilute hydrochloric acid. The mixture slowly turns cloudy because solid sulfur is made.", only="p2")

add("Rates", REVERSE, 5,
    number("At what time was equilibrium first reached? Choose from the times plotted on the graph.", 5, unit="minutes", check="5"),
    words("Explain the shape of the graph, using the rates of the forward and backward reactions.", 4,
          ["at the start there is only reactant, so the forward reaction is at its fastest", "at the start the backward reaction isn't happening, because there is no product", "the forward reaction slows down as reactant is used up", "the backward reaction speeds up as more product is made",
           "the graph goes flat when both reactions go at the same rate", "at equilibrium product is made as fast as it is used up"],
          "At the start there is only reactant, so the forward reaction is fast and the amount of product goes up quickly. As reactant is used up the forward reaction slows down. The backward reaction gets faster because there is more product. When both rates are the same, the graph goes flat."),
    stem="A reversible reaction is started in a sealed container with only the reactants inside. The graph shows the amount of product.",
    picture=chart("line", "Amount of product (%) against time (minutes)", [("0", 0), ("1", 24), ("2", 40), ("3", 51), ("4", 57), ("5", 60), ("6", 60), ("7", 60)]), only="p2")


@ask("Organic", OIL, 5, only="p2")
def petrol_shortage(r):
    supply, demand, mass = r.choice([(8, 20), (8, 22), (10, 22), (10, 25), (12, 27)]) + (r.choice([200, 400, 500, 800]),)
    return whole([number(f"The refinery separates {mass} tonnes of crude oil. Calculate how many more tonnes of petrol are needed than are made.", F(mass * (demand - supply), 100), f"{demand} - {supply} = {demand - supply}%, or petrol made = {show(F(mass * supply, 100))} tonnes, or petrol needed = {show(F(mass * demand, 100))} tonnes",
                         f"finds their percentage of {mass}, or takes one mass away from the other", unit="tonnes", check=f"{mass}*({demand}-{supply})/100"),
                  words("Explain how cracking helps the refinery to meet the demand for petrol.", 3,
                        ["cracking breaks large (long) hydrocarbon molecules into smaller ones", "there is more fuel oil than people need, so it can be used for this", "some of the smaller molecules can be used as petrol, which is in higher demand", "it is done with heat and a catalyst, or with heat and steam", "it also makes alkenes, which can be used to make plastics (polymers)"],
                        "There is more fuel oil than people need. Cracking uses heat and a catalyst to break its long molecules into shorter ones. Some of these can be used as petrol.", "it separates the crude oil, because that is fractional distillation")],
                 "The table shows how much of two fractions an oil refinery gets from crude oil, and how much its customers need.",
                 table(["Fraction", "Amount in the crude oil (%)", "Amount needed (%)"], ["Petrol", supply, demand], ["Fuel oil", 45, 30]))


add("Analysis", CHROMA, 5,
    words("Describe how to use paper chromatography to find out if two food colourings contain the same dye.", 5,
          ["draw a pencil line near the bottom of the paper", "put a small spot of each colouring on the line", "stand the paper in a solvent (such as water), with the solvent below the line", "leave the solvent to move up the paper", "take the paper out before the solvent reaches the top, and mark how far the solvent got", "let the paper dry",
           "compare how far the spots moved, or work out and compare Rf values", "spots at the same height, with the same colour or Rf value, are likely to be the same dye"],
          "Draw a pencil line near the bottom of the paper and put a small spot of each colouring on it. Stand the paper in water, with the water below the line. Let the water move up the paper, then take it out before it reaches the top. Compare the spots. If both have a spot at the same height, they probably contain the same dye."), only="p2")

add("Analysis", GASES, 5,
    words("Explain which gas is W, which is X, which is Y and which is Z.", 6,
          ["W is hydrogen", "W burned with a squeaky pop when tested with the lighted splint", "X is carbon dioxide", "X turned the limewater cloudy", "Y is chlorine", "Y bleached the damp litmus paper", "Z is oxygen", "Z relit the glowing splint"],
          "W is hydrogen because it made a squeaky pop with a lighted splint. X is carbon dioxide because it turned limewater cloudy. Y is chlorine because it bleached the damp litmus paper. Z is oxygen because it relit a glowing splint."),
    stem="Four gases are tested. They are oxygen, hydrogen, chlorine and carbon dioxide, but not in that order. The table shows one result for each gas.",
    picture=table(["Gas", "Test", "Result"], ["W", "Lighted splint", "Squeaky pop"], ["X", "Limewater", "Turns cloudy"], ["Y", "Damp blue litmus", "Turns red, then white"], ["Z", "Glowing splint", "Relights"]), only="p2")


@ask("Earth", AIR, 5, only="p2")
def oxygen_in_air(r):
    start, end, percent = r.choice([(100, "79", 21), (100, "80", 20), (100, "81", 19), (50, "39.5", 21), (50, "40", 20), (50, "40.5", 19), (80, "64", 20), (60, "48", 20)])
    used = show(start - F(end))
    return whole([number("Calculate the percentage of oxygen in the air, using these results.", percent, f"volume of oxygen = {start} - {end} = {used} cm³", f"divides their volume of oxygen by {start}", unit="%", check=f"({start}-{end})/{start}*100"),
                  words("Explain why the copper is heated until the volume stops changing.", 1, ["to make sure all the oxygen has reacted"], "It shows that all of the oxygen has reacted.", "to make it accurate, without saying how"),
                  words("Explain why the gas is left to cool before the last reading.", 1, ["warm gas takes up more space (expands), or a reading taken while it is hot would be too big, or the oxygen worked out would be too low"],
                        "Hot gas expands, so the volume would read too high if it wasn't cooled.", "to be safe, or to make it accurate, without saying how")],
                 f"{r.choice(PEOPLE)} passes {start} cm³ of air backwards and forwards over hot copper, using gas syringes. The oxygen in the air reacts with the copper. At the end, {end} cm³ of gas is left.")


add("Earth", CLIMATE, 5,
    words("Explain what is meant by a carbon footprint, how people can make theirs smaller, and why this can be difficult.", 6,
          ["it is the total amount of carbon dioxide and other greenhouse gases given out", "it is measured over the whole life of a product, service or event, or for a person's activities", "use less energy at home, for example with better insulation or by turning heating down", "walk, cycle, use public transport or fly less",
           "use renewable energy such as wind or solar power, or use an electric car charged with it", "eat less meat and dairy, because cattle give out methane", "reuse or recycle things, or buy less",
           "it can cost a lot, for example to buy solar panels or an electric car", "people may not want to change how they live, or may not know what to do", "some places don't have other choices, such as buses, or countries may not agree on what to do"],
          "A carbon footprint is the total amount of carbon dioxide and other greenhouse gases given out over the whole life of something, or by a person's activities. People can make theirs smaller by insulating their homes so they use less energy, walking or taking the bus, and eating less meat. It can be difficult because solar panels and electric cars cost a lot, and some people don't want to change how they live.",
          "it is the carbon that people breathe out"), only="p2")

add("Earth", WATER, 5,
    words("Describe tests that would show which beaker has pure water, which has tap water and which has sea water, without tasting them.", 5,
          ["heat each sample and measure the temperature at which it boils", "pure water boils at exactly 100°C (at normal pressure)", "sea water boils at a temperature above 100°C", "measure the same volume of each sample into a dish and evaporate all the water", "pure water leaves no solid behind", "sea water leaves the most solid behind",
           "tap water leaves only a little solid behind", "weigh each dish before and after to find the mass of solid"],
          "Measure the same volume of each sample into a weighed dish and heat it until the water has gone. Weigh the dishes again. Pure water leaves no solid, tap water leaves a little and sea water leaves the most. You could also check the boiling points, because pure water boils at exactly 100°C and sea water boils above 100°C.", "use pH or universal indicator, because all three can be close to neutral"),
    stem="Three beakers of clear liquid have lost their labels.", only="p2")


@ask("Earth", RESOURCES, 5, only="p2")
def bottle_reuse(r):
    new, percent = r.choice([(4.0, 60), (4.0, 70), (4.0, 75), (5.0, 60), (5.0, 70), (5.0, 80), (6.0, 60), (6.0, 75), (6.0, 80)])
    again = show(F(str(new)) * (100 - percent) / 100, 1)
    new = show(new, 1)
    return whole([number("Calculate the percentage decrease in energy when a bottle is washed and refilled, compared with making a new one.", percent, f"a decrease of {new} - {again} = {show(F(new) - F(again))} MJ", f"divides their decrease by {new}", unit="%", check=f"({new}-{again})/{new}*100"),
                  words("Evaluate whether shops should collect and refill glass bottles.", 3,
                        ["for: it uses less energy than making new bottles, so less fuel is burned or less carbon dioxide is made", "for: it saves raw materials such as sand and limestone, or means less quarrying", "for: less glass goes to landfill", "against: collecting the bottles uses fuel for transport, which gives out carbon dioxide", "against: washing them uses a lot of water, or chemicals",
                         "against: it takes effort, as people have to bring bottles back, or some break and can't be used again"],
                        "It is a good idea because it uses much less energy, and it saves raw materials like sand. However, collecting the bottles needs lorries that burn fuel. Overall I think shops should do it, as long as the bottles don't travel far.", "it is better for the planet, without a reason")],
                 "The table shows roughly how much energy one company uses for each glass bottle.", table(["Bottle", "Energy (MJ)"], ["Made new from raw materials", new], ["Washed and refilled", again]))
