"""GCSE Biology papers. Questions and mark schemes written by us, not by an exam board or the AI."""
from subjects.bank import Bank, chart, claim, number, scatter, size, table, words

SIZES = {10: size("10 questions", 35, 40, {k: 2 for k in range(1, 6)}), 15: size("15 questions", 50, 55, {k: 3 for k in range(1, 6)}),
         30: size("Full paper", 70, 75, {k: 4 for k in range(1, 6)})}
BANK = Bank("GCSE Biology", "Science", "leaf", {}, SIZES, "Topics", {"p1": "Cells, organs, disease and energy", "p2": "Control, inheritance and ecology"},
            note="For Biology and Combined Science, both tiers.")
add, ask = BANK.add, BANK.ask

import math
from fractions import Fraction as F

from subjects.bank import whole

PEOPLE = ["Mia", "Amir", "Priya", "Josh", "Leah", "Omar", "Chloe", "Zara", "Tom", "Yusuf", "Aisha", "Callum"]
CELLS, MOVING, ENZYMES, HEART, HEALTH = "Cells and microscopes", "Transport in cells", "Enzymes and digestion", "Heart and blood", "Health and disease"
INFECTION, PHOTO, RESPIRE, PLANTS = "Infection and immunity", "Photosynthesis", "Respiration", "Transport in plants"
NERVES, HORMONES, REPRODUCE, INHERIT, EVOLVE = "Nervous system", "Hormones and blood glucose", "Menstrual cycle and contraception", "Inheritance", "Variation and evolution"
BREEDING, CLASSIFY, ECO, SAMPLING = "Selective breeding and genetic engineering", "Classification", "Ecosystems and cycles", "Sampling and biodiversity"


def show(n, places=None):
    """12.50 -> 12.5, or exactly this many decimal places. Halves round up."""
    n = F(str(n)) if isinstance(n, float) else F(n)
    if places is not None:
        size = 10 ** places
        n = F(math.floor(n * size + F(1, 2)), size)
        return f"{float(n):.{places}f}"
    return str(n.numerator) if n.denominator == 1 else f"{float(n):.4f}".rstrip("0").rstrip(".")


# ================================================================ PAPER 1, LEVEL 1

add("Cells", CELLS, 1,
    words("Name the part of an animal cell that contains the chromosomes.", 1, ["the nucleus"], "The nucleus."),
    words("State the job of the ribosomes.", 1, ["they make proteins, or protein synthesis happens there"], "They make proteins.", "they make energy"),
    stem="Cells have smaller parts inside them, and each part has its own job.", only="p1")

add("Cells", MOVING, 1,
    words("Describe what is meant by diffusion.", 2,
          ["particles spread out, or there is a net (overall) movement of particles", "they go from a higher concentration to a lower concentration, or down the concentration gradient",
           "it is passive, or needs no energy from the cell, or happens because particles move randomly"],
          "Diffusion is when particles spread out, moving overall from where there is a high concentration to where there is a low concentration."), only="p1")

add("Organisation", ENZYMES, 1,
    words("Name the enzyme in saliva that breaks down starch.", 1, ["amylase, or carbohydrase"], "Amylase."), only="p1")


@ask("Organisation", HEART, 1, only="p1")
def pulse_rate(r):
    who, secs = r.choice(PEOPLE), r.choice([15, 20, 30])
    times = 60 // secs
    beats = r.randint(62, 96) // times
    return [number(f"{who} counts {beats} pulse beats in {secs} seconds while resting. Calculate {who}'s heart rate in beats per minute.", beats * times,
                   f"60 ÷ {secs} = {times}, or multiplies {beats} by {times}", unit="beats per minute", check=f"{beats}*60/{secs}")]


add("Health", HEALTH, 1,
    words("Give one lifestyle choice that increases a person's risk of heart disease.", 1,
          ["smoking", "a diet high in saturated fat, or high in salt, or eating too much", "not exercising enough, or being inactive", "drinking too much alcohol"],
          "Smoking cigarettes.", "just 'diet' without saying what is wrong with it, or something you can't choose, like age"), only="p1")

add("Health", INFECTION, 1,
    words("Give two ways the human body stops pathogens getting in or kills them before they reach the blood.", 2,
          ["the skin is a barrier", "scabs or blood clots seal cuts", "hairs in the nose trap them", "mucus in the nose or airways traps them, or cilia move the mucus away from the lungs",
           "acid in the stomach kills them", "tears or saliva contain substances (enzymes) that kill bacteria"],
          "The skin acts as a barrier, and acid in the stomach kills pathogens in food.", "white blood cells, because they work after the pathogen is inside"), only="p1")

add("Energy", PHOTO, 1,
    words("Name the green substance in plant cells that absorbs light.", 1, ["chlorophyll"], "Chlorophyll.", "chloroplast, which is the part of the cell that contains it"), only="p1")

add("Energy", RESPIRE, 1,
    words("Name the substance that builds up in human muscles when they respire without enough oxygen.", 1, ["lactic acid, or lactate"], "Lactic acid.", "carbon dioxide"), only="p1")

add("Organisation", PLANTS, 1,
    words("Name the tissue that carries water from the roots to the leaves.", 1, ["xylem"], "Xylem.", "phloem"),
    words("Name the tiny holes in a leaf that let gases in and out.", 1, ["stomata, or stoma"], "Stomata.", "guard cells, which are the cells around the holes"),
    stem="Water moves up through a plant, and some of it is lost from the leaves.", only="p1")


# ================================================================ PAPER 1, LEVEL 2

@ask("Cells", CELLS, 2, only="p1")
def magnification(r):
    real, times = r.choice(["0.02", "0.04", "0.05", "0.08", "0.1"]), r.choice([100, 200, 250, 400, 500, 600])
    image = show(F(real) * times)
    return [number(f"A photo taken through a microscope shows a cell that is {image} mm wide. The real cell is {real} mm wide. Calculate the magnification of the photo.", times,
                   f"{image} ÷ {real}, or image size ÷ real size", check=f"{image}/{real}", hint="Type just the number.")]


@ask("Cells", MOVING, 2, only="p1")
def potato_mass(r):
    start = r.choice(["2.0", "2.5", "4.0", "5.0"])
    percent = r.choice([4, 8, 12, 16, 20, 24])
    up = r.random() < 0.5
    change = F(start) * percent / 100
    end = F(start) + change if up else F(start) - change
    word = "increase" if up else "decrease"
    big, small = (show(end, 2), show(F(start), 2)) if up else (show(F(start), 2), show(end, 2))
    return [number(f"A piece of potato has a mass of {show(F(start), 2)} g. After an hour in {'pure water' if up else 'strong sugar solution'} its mass is {show(end, 2)} g. "
                   f"Calculate the percentage {word} in mass.", percent,
                   f"a change of {big} - {small} = {show(change, 2)} g", f"divides the change by the starting mass, {show(F(start), 2)}", unit="%",
                   check=f"({big}-{small})/{show(F(start), 2)}*100")]


add("Organisation", ENZYMES, 2,
    words("Describe what happens to an enzyme when it gets much too hot.", 2,
          ["its active site changes shape", "the substrate no longer fits, or can't bind to it", "it is denatured, or it stops working for good"],
          "The active site changes shape, so the substrate can't fit into it any more.", "the enzyme is killed or dies"), only="p1")

add("Organisation", HEART, 2,
    words("Compare arteries with veins.", 3,
          ["arteries carry blood away from the heart but veins carry it to the heart", "arteries have thicker walls than veins, or arteries have more muscle and elastic tissue",
           "veins have valves but arteries do not", "blood in arteries is at higher pressure than blood in veins", "arteries have a narrower space (lumen) for blood than veins"],
          "Arteries carry blood away from the heart but veins carry it back. Arteries have thicker walls. Veins have valves, but arteries don't.",
          "arteries always carry oxygenated blood, because the pulmonary artery does not"), only="p1")

add("Health", HEALTH, 2,
    claim("Is Tom correct?", False,
          ["asthma is a non-communicable disease, or it can't be passed from person to person", "only diseases caused by pathogens (microorganisms) can be caught, or asthma isn't caused by a pathogen"],
          "No. Asthma is a non-communicable disease, so it can't be passed on. You can only catch diseases that are caused by pathogens."),
    stem="Tom's friend has asthma. Tom says, 'I should stay away from her, or I might catch it.'", only="p1")

add("Health", INFECTION, 2,
    words("Describe how white blood cells help to protect the body from pathogens.", 3,
          ["some surround and digest pathogens, or phagocytosis", "some make antibodies", "antibodies stick to the pathogen (its antigens), or help to destroy it", "some make antitoxins, which cancel out the toxins (poisons) made by bacteria",
           "some stay in the body as memory cells, or respond faster if the same pathogen comes back"],
          "Some white blood cells surround pathogens and digest them. Others make antibodies, which stick to the pathogen. Some make antitoxins that cancel out its toxins.",
          "they fight the disease"), only="p1")

add("Energy", PHOTO, 2,
    words("Name the two substances a plant uses up in photosynthesis.", 1, ["carbon dioxide and water (both needed)"], "Carbon dioxide and water.", "light, because it is energy and not a substance"),
    words("Name the two substances a plant makes in photosynthesis.", 1, ["glucose (or sugar) and oxygen (both needed)"], "Glucose and oxygen."),
    stem="Plants make their own food using energy from light.", only="p1")

add("Energy", RESPIRE, 2,
    words("Compare aerobic respiration with anaerobic respiration in human muscles.", 3,
          ["aerobic respiration uses oxygen but anaerobic does not", "aerobic respiration releases more energy from each glucose molecule", "aerobic makes carbon dioxide and water but anaerobic makes lactic acid",
           "glucose is fully broken down in aerobic respiration but only partly in anaerobic", "both use glucose, or both release energy"],
          "Aerobic respiration needs oxygen but anaerobic doesn't. Aerobic releases much more energy. Aerobic makes carbon dioxide and water, but anaerobic makes lactic acid."), only="p1")

add("Organisation", PLANTS, 2,
    number("How many more grams of water did the plant lose with the fan on than with the fan off?", 7, unit="g", check="12-5"),
    words("Give a reason why the plant lost more water with the fan on.", 1,
          ["moving air carries water vapour away from the leaves, or keeps the concentration gradient steep, or makes water evaporate or diffuse out faster"],
          "The moving air blows water vapour away from the leaf, so more can diffuse out.", "the wind blew the water off the plant"),
    stem="Priya weighs a potted plant, with the soil covered by a plastic bag, before and after two hours. She does it with a fan off and then with a fan on.",
    picture=table(["Fan", "Mass lost in 2 hours (g)"], ["Off", 5], ["On", 12]), only="p1")


# ================================================================ PAPER 1, LEVEL 3

add("Cells", CELLS, 3,
    words("Compare the structure of a bacterial cell with the structure of an animal cell.", 4,
          ["an animal cell has a nucleus but a bacterial cell does not, or bacterial DNA is loose in the cytoplasm", "a bacterial cell has a cell wall but an animal cell does not",
           "a bacterial cell is much smaller", "an animal cell has mitochondria but a bacterial cell does not", "a bacterial cell may have plasmids but an animal cell does not",
           "both have a cell membrane", "both have cytoplasm, or both have ribosomes"],
          "An animal cell has a nucleus but a bacterial cell doesn't. A bacterial cell has a cell wall and an animal cell doesn't. Bacterial cells are much smaller. Both have a cell membrane."), only="p1")

add("Cells", MOVING, 3,
    words("Explain how root hair cells take in mineral ions from soil that contains only a few of them.", 3,
          ["by active transport", "ions move from a lower concentration in the soil to a higher concentration in the cell, or against the concentration gradient", "this needs energy",
           "the energy comes from respiration, or root hair cells have many mitochondria", "root hairs have a large surface area, so more ions can be taken in"],
          "They use active transport. This moves the ions from a low concentration in the soil to a higher concentration inside the cell. It needs energy, which comes from respiration.",
          "the ions diffuse in, or move in by osmosis"), only="p1")

add("Organisation", ENZYMES, 3,
    number("Which of the pH values tested did the enzyme work best at?", 7, check="7"),
    words("Explain why the starch took much longer to break down at pH 4.", 3,
          ["pH 4 is too acidic for this enzyme, or is far from its best (optimum) pH", "the active site changes shape, or the enzyme is denatured", "starch (the substrate) no longer fits the active site well",
           "fewer starch molecules are broken down each second, or fewer enzyme molecules are still working"],
          "pH 4 is too acidic for this enzyme. The shape of its active site changes, so starch doesn't fit into it properly."),
    stem="Omar mixes amylase with starch at different pH values. He times how long it takes for all the starch to be broken down.",
    picture=table(["pH", "4", "5", "6", "7", "8"], ["Time (s)", 480, 260, 120, 60, 110]), only="p1")


@ask("Organisation", HEART, 3, only="p1")
def heart_output(r):
    rate, stroke = r.choice([60, 65, 70, 75, 80, 120, 130, 140]), r.choice([60, 70, 80, 90])
    out = rate * stroke
    return [number(f"{r.choice(PEOPLE)}'s heart beats {rate} times a minute and pumps out {stroke} cm³ of blood with each beat. Calculate how many litres of blood it pumps out in one minute. "
                   "1 litre = 1000 cm³.", show(F(out, 1000)), f"multiplies {rate} by {stroke}", f"{out} cm³, or divides their volume in cm³ by 1000", unit="litres", check=f"{rate}*{stroke}/1000")]


add("Health", HEALTH, 3,
    claim("Is Leah correct?", False,
          ["the data only shows a link (correlation), which doesn't prove one thing causes the other", "another factor could be the reason, such as body mass, age, exercise or the rest of the diet",
           "more evidence is needed, such as a bigger study, other scientists getting the same result, or an explanation of how the drinks would cause it"],
          "No. The data shows a correlation, but that doesn't prove cause. Another factor, like body mass, could explain it. More studies would be needed to be sure."),
    stem="A survey looked at sugary drinks and type 2 diabetes. Leah says, 'This proves that sugary drinks cause type 2 diabetes.'",
    picture=table(["Sugary drinks a week", "People in every 1000 with type 2 diabetes"], ["0", 41], ["1 to 3", 48], ["4 to 6", 59], ["7 or more", 72]), only="p1")

add("Health", INFECTION, 3,
    words("Explain how having a vaccination can stop a person becoming ill with a disease later on.", 4,
          ["the vaccine contains a dead, weakened or inactive form of the pathogen, or parts of it (antigens)", "white blood cells (lymphocytes) respond by making antibodies", "memory cells stay in the blood",
           "if the real pathogen gets in later, the right antibodies are made faster, or more of them are made", "the pathogen is destroyed before the person gets symptoms",
           "the form of the pathogen in the vaccine does not cause the disease"],
          "The vaccine contains a dead or weakened form of the pathogen. White blood cells make antibodies against it, and memory cells are left behind. If the real pathogen gets in, antibodies are made much faster, so it is destroyed before the person feels ill.",
          "the vaccine kills the disease, or the vaccine contains antibiotics"), only="p1")

add("Energy", PHOTO, 3,
    words("State the independent variable in this experiment.", 1, ["the distance of the lamp from the pondweed, or the light intensity"], "The distance between the lamp and the pondweed.", "the number of bubbles"),
    words("Give one reason why counting bubbles may not be accurate.", 1,
          ["the bubbles are different sizes", "some bubbles can be missed or miscounted, or come out too fast to count"], "The bubbles might be different sizes.", "human error, without saying what goes wrong"),
    words("Suggest a better way to measure how much gas is given off.", 1,
          ["collect the gas and measure its volume, for example with a gas syringe or an upside-down measuring cylinder"], "Collect the gas in a gas syringe and measure its volume."),
    stem="Zara puts pondweed in water and shines a lamp on it. She moves the lamp to different distances and counts the bubbles given off in one minute at each distance.", only="p1")

add("Energy", RESPIRE, 3,
    words("Explain why a person's heart rate and breathing rate both go up when they start to run.", 4,
          ["muscles contract more, so they need more energy", "the rate of respiration in the muscles goes up", "more oxygen is needed by the muscles", "faster or deeper breathing gets more oxygen into the blood",
           "a faster heart rate carries oxygen or glucose to the muscles more quickly", "carbon dioxide (made in respiration) is removed more quickly"],
          "The muscles contract more, so they need more energy from respiration. This means they need more oxygen. Breathing faster gets more oxygen into the blood, and the heart beats faster to carry it to the muscles sooner."), only="p1")

add("Organisation", PLANTS, 3,
    words("Compare xylem with phloem.", 4,
          ["xylem carries water and mineral ions", "phloem carries sugars (dissolved food)", "xylem moves things one way, up from the roots, but phloem moves them both up and down",
           "xylem is made of dead cells but phloem is made of living cells", "xylem forms hollow tubes with no end walls, but phloem cells have end walls with small holes (pores)", "xylem walls are strengthened with lignin but phloem walls are not"],
          "Xylem carries water and mineral ions, but phloem carries sugars. Xylem only takes things up from the roots, but phloem moves sugar up and down. Xylem is made of dead cells and phloem cells are alive."), only="p1")


# ================================================================ PAPER 1, LEVEL 4

add("Cells", CELLS, 4,
    words("Describe how to prepare a slide of onion cells and look at them clearly with a light microscope.", 4,
          ["peel off a thin layer of onion", "put it flat on a slide, in a drop of water or stain", "add a stain such as iodine so the parts show up", "lower a cover slip slowly at an angle, to avoid air bubbles",
           "start with the lowest power objective lens", "turn the focusing knob until the image is clear", "then change to a higher power lens and focus again"],
          "Peel off a thin layer of onion and lay it flat on a slide in a drop of water. Add iodine to stain it. Lower a cover slip slowly so there are no air bubbles. Start with the lowest power lens and turn the focusing knob until it is clear."), only="p1")

add("Cells", MOVING, 4,
    number("Estimate the concentration of sugar solution that would cause no change in mass.", "0.36", unit="mol/dm³", check="0.36", near=(0.33, 0.39)),
    words("Explain why the potato in the 0.8 mol/dm³ solution lost mass.", 3,
          ["water moved out of the potato cells", "by osmosis", "through a partially permeable membrane", "the solution outside had less water (was more concentrated) than the solution inside the cells, or water moved from a dilute to a more concentrated solution"],
          "Water left the potato cells by osmosis. It moved through the partially permeable cell membranes, because the solution outside was more concentrated than inside the cells.", "sugar moved out of the potato"),
    words("Give one reason for using percentage change in mass, not just change in grams.", 1,
          ["the potato pieces didn't all start with the same mass, or it lets you compare pieces of different sizes fairly"], "The pieces had different starting masses, so percentages make it fair to compare them."),
    stem="Josh leaves pieces of potato in sugar solutions for an hour, then works out the percentage change in mass of each one.",
    picture=table(["Concentration (mol/dm³)", "0.0", "0.2", "0.4", "0.6", "0.8"], ["Change in mass (%)", "+18", "+8", "-2", "-9", "-13"]), only="p1")


@ask("Organisation", ENZYMES, 4, only="p1")
def enzyme_rate(r):
    secs = r.choice([20, 40, 50])
    mean = r.choice([n for n in range(16, 41) if (n * 100) % secs == 0])
    a = r.choice([1, 2, 3])
    b = r.choice([-3, -2, -1])
    tests = [mean + a, mean + b, mean - a - b]
    return whole([number("Calculate the mean rate of the reaction in cm³ of oxygen per second.", show(F(mean, secs)),
                         f"adds the three volumes: {sum(tests)}", f"a mean volume of {mean} cm³", f"divides their mean volume by {secs}", unit="cm³/s", check=f"({'+'.join(map(str, tests))})/3/{secs}")],
                 f"An enzyme in potato breaks down hydrogen peroxide and gives off oxygen. {r.choice(PEOPLE)} measures the oxygen made in the first {secs} seconds, and does the test three times.",
                 table(["Test", "1", "2", "3"], ["Oxygen (cm³)", *tests]))


add("Organisation", HEART, 4,
    words("Describe the path blood takes through the heart and lungs, starting from the vena cava and ending in the aorta.", 5,
          ["from the vena cava it goes into the right atrium", "then into the right ventricle", "it is pumped to the lungs through the pulmonary artery", "in the lungs it takes in oxygen, or loses carbon dioxide",
           "it returns to the left atrium through the pulmonary vein", "then into the left ventricle, which pumps it into the aorta", "valves stop it flowing backwards"],
          "Blood from the vena cava enters the right atrium, then goes into the right ventricle. It is pumped along the pulmonary artery to the lungs, where it picks up oxygen. It comes back in the pulmonary vein to the left atrium, then the left ventricle pumps it into the aorta."), only="p1")

add("Health", HEALTH, 4,
    words("Compare using a stent with taking statins as treatments for heart disease.", 4,
          ["a stent holds a narrowed artery open so blood can flow", "statins lower the level of cholesterol in the blood, or slow down the build-up of fatty material", "a stent works straight away but statins take time to work",
           "fitting a stent involves an operation, with a risk such as infection, bleeding or a blood clot", "statins must be taken regularly for a long time", "statins can cause side effects, such as headaches, muscle pain or liver problems"],
          "A stent holds a narrowed artery open, but statins lower the cholesterol in the blood. A stent works straight away. It needs an operation, though, which has risks like infection. Statins have to be taken regularly for a long time."), only="p1")

add("Health", INFECTION, 4,
    words("Explain why a doctor should not give antibiotics to a patient who has a cold.", 5,
          ["a cold is caused by a virus", "antibiotics only work on bacteria, or do not kill viruses", "viruses live and reproduce inside body cells, so they are hard to kill without harming the cells", "using antibiotics when they aren't needed helps resistant bacteria to become more common",
           "non-resistant bacteria are killed but resistant ones survive and reproduce", "this makes bacterial infections harder to treat in future", "the patient's immune system will clear the cold on its own"],
          "A cold is caused by a virus, and antibiotics only kill bacteria. Using them when they aren't needed lets resistant bacteria become more common, because the resistant ones survive and reproduce. Then antibiotics may not work on serious infections in future. The patient's immune system will clear the cold anyway.",
          "the patient becomes resistant, or the patient becomes immune to antibiotics"), only="p1")


@ask("Energy", PHOTO, 4, only="p1")
def pondweed_rates(r):
    hours, low, percent = r.choice([2, 4, 5]), r.choice([2, 4, 6, 8]), r.choice([25, 50, 75, 100, 150])
    high = F(low * (100 + percent), 100)
    return whole([number("Calculate the percentage increase in the rate of photosynthesis when the lamp is moved closer. Use rate = volume of oxygen ÷ time.", percent,
                         f"far lamp: {low * hours} ÷ {hours} = {low} cm³ per hour", f"near lamp: {show(high * hours)} ÷ {hours} = {show(high)} cm³ per hour", "divides the increase by the far lamp value", unit="%",
                         check=f"({show(high * hours)}/{hours}-{low * hours}/{hours})/({low * hours}/{hours})*100")],
                 f"{r.choice(PEOPLE)} collects the oxygen given off by pondweed in {hours} hours, with a lamp far away and then nearby.",
                 table(["Lamp", f"Oxygen in {hours} hours (cm³)"], ["50 cm away", low * hours], ["20 cm away", show(high * hours)]))


add("Energy", RESPIRE, 4,
    words("Explain why the temperature went up in flask A but hardly changed in flask B.", 3,
          ["the living peas in A respire", "respiration releases energy, some of it as heat, or is exothermic", "the boiled peas in B are dead, or their enzymes are denatured", "so the peas in B do not respire, or release no heat"],
          "The peas in A are alive, so they respire. Respiration releases energy and some of it heats the flask. The peas in B were killed by boiling."),
    words("Give the reason for including flask B in the experiment.", 1, ["it is a control, or it shows that the temperature rise is caused by living peas and not something else"], "It is a control, to show that the rise is caused by the peas being alive.", "to make it a fair test"),
    stem="Two vacuum flasks are set up for three days. A has living peas that are starting to grow. B has the same mass of peas that were boiled, cooled and rinsed in disinfectant.",
    picture=table(["Flask", "Start (°C)", "After 3 days (°C)"], ["A: living peas", 18, 29], ["B: boiled peas", 18, 18.5]), only="p1")

add("Organisation", PLANTS, 4,
    words("Explain why a plant loses water faster on a hot, dry, windy and sunny day.", 5,
          ["water evaporates from cells inside the leaf", "water vapour diffuses out of the leaf through the stomata", "heat makes water evaporate faster, or gives water particles more energy to move faster", "dry air outside makes the concentration gradient steeper, or there is less water vapour outside",
           "wind moves water vapour away from the leaf", "bright light makes the stomata open", "stomata open in the light to let in carbon dioxide for photosynthesis"],
          "Water evaporates inside the leaf and diffuses out of the stomata. Heat makes it evaporate faster. Dry air means there is a steeper concentration gradient, and wind carries the water vapour away. In bright light the stomata open, so more water gets out."), only="p1")


# ================================================================ PAPER 1, LEVEL 5

add("Cells", CELLS, 5,
    words("Explain how a red blood cell and a root hair cell are each suited to their jobs.", 6,
          ["a red blood cell carries oxygen", "a red blood cell contains haemoglobin, which joins with oxygen", "a red blood cell has no nucleus, so there is more room for haemoglobin or oxygen",
           "a red blood cell has a dimple in each side (biconcave), which gives a large surface area", "a red blood cell is small or flexible, so it can fit through capillaries",
           "a root hair cell takes in water or mineral ions from the soil", "a root hair cell has a long thin part that gives a large surface area for taking things in", "a root hair cell has many mitochondria, which release energy for active transport"],
          "A red blood cell carries oxygen. It is full of haemoglobin, which joins with oxygen, and it has no nucleus so there is more room. Its biconcave shape gives a large surface area. A root hair cell takes in water and minerals. It has a long hair that gives a large surface area for this."), only="p1")


@ask("Cells", MOVING, 5, only="p1")
def surface_to_volume(r):
    side = r.choice([2, 3, 4, 5, 6, 8])
    return [number(f"A cube of jelly is used as a model of a living thing. Each side is {side} cm long. Calculate how many cm² of surface it has for every 1 cm³ of its volume.", show(F(6, side)),
                   f"surface area = 6 × {side} × {side} = {6 * side * side} cm²", f"volume = {side} × {side} × {side} = {side ** 3} cm³", check=f"6*{side}*{side}/({side}*{side}*{side})"),
            words("Explain why a large animal needs lungs and a blood system, but a single-celled organism does not.", 2,
                  ["a large animal has a small surface area compared with its volume, or a single cell has a large one", "diffusion through the outer surface would be too slow, or couldn't supply enough, for a large animal",
                   "many cells in a large animal are far from the outside, but in a single cell the distance is short"],
                  "A large animal has a small surface area compared with its volume. Diffusion through its skin would be too slow to supply all its cells.", "large animals are bigger so they need more oxygen, with nothing about surface area, distance or diffusion")]


add("Organisation", ENZYMES, 5,
    words("Describe a method to find out how temperature affects how fast amylase breaks down starch. Include how to make it a fair test.", 6,
          ["put drops of iodine solution in the wells of a spotting tile", "warm the starch and amylase to the test temperature before mixing them, for example in a water bath", "mix the starch and amylase and start a timer",
           "take a sample at regular times, such as every 30 seconds, and add it to iodine", "stop when the iodine stays orange-brown and does not turn blue-black, because the starch has gone", "repeat at several different temperatures",
           "keep the volume or concentration of starch and amylase the same, or keep the pH the same", "do repeats at each temperature and find a mean"],
          "Put drops of iodine in a spotting tile. Warm the starch and amylase separately in a water bath, then mix them and start a timer. Every 30 seconds, add a drop of the mixture to iodine. Stop when the iodine stays orange-brown, as the starch has gone. Repeat at five different temperatures. Keep the volumes and concentrations the same."), only="p1")

add("Organisation", HEART, 5,
    words("Explain how a diet high in saturated fat can lead to a heart attack.", 5,
          ["it can raise the level of cholesterol in the blood", "fatty material builds up in the walls of the coronary arteries (which supply the heart muscle)", "the arteries become narrower or blocked, for example by a clot", "less blood flows to the heart muscle",
           "the heart muscle gets less oxygen or glucose", "the heart muscle cells can't respire enough, or don't release enough energy to contract", "part of the heart muscle dies or stops working"],
          "Too much saturated fat can raise cholesterol in the blood. Fatty material builds up in the coronary arteries and makes them narrower. Less blood gets to the heart muscle, so it gets less oxygen. The cells can't respire enough, and part of the heart muscle can die."), only="p1")

add("Health", HEALTH, 5,
    words("Describe how a new medicine is tested, from the laboratory to being given to patients, and explain why it is done in this way.", 6,
          ["it is first tested on cells, tissues or live animals (preclinical testing)", "to check that it is not toxic (is safe), or that it seems to work, before people take it", "it is then tested on healthy volunteers (in clinical trials)",
           "very low doses are used at first, in case it causes harm", "it is then tested on patients with the disease", "to find out how well it works, or the best dose", "some patients are given a placebo (a fake treatment), to compare with",
           "in a double-blind trial neither the doctors nor the patients know who has the real drug, which prevents bias", "results are checked by other scientists (peer review) before they are published"],
          "First it is tested on cells, tissues and animals, to check it isn't toxic. Then healthy volunteers take very low doses, in case it is harmful. After that it is tested on patients with the disease to find out how well it works and the best dose. Some patients get a placebo so the results can be compared."), only="p1")


@ask("Health", INFECTION, 5, only="p1")
def outbreak(r):
    start, percent = r.choice([200, 400, 500, 800]), r.choice([65, 70, 75, 80, 85, 90])
    end = start * (100 - percent) // 100
    middle = [round(start * 0.98), round(start * 0.8), round((start * 0.8 + end) / 2)]
    return whole([number("Calculate the percentage decrease in cases from year 1 to year 5.", percent, f"a decrease of {start} - {end} = {start - end}", f"divides the decrease by {start}", unit="%", check=f"({start}-{end})/{start}*100"),
                  words("Explain how vaccinating most people in a town also protects people who have not been vaccinated.", 3,
                        ["vaccinated people are immune, or are unlikely to catch the disease", "so fewer people carry the pathogen or can pass it on", "an unvaccinated person is less likely to meet someone who is infected",
                         "this is called herd immunity"],
                        "Vaccinated people are immune, so they don't catch the disease. That means fewer people can pass the pathogen on. Someone who isn't vaccinated is then less likely to meet an infected person.", "the vaccine spreads to other people")],
                 "A town starts a vaccination programme in year 2. The chart shows how many people caught the disease each year.",
                 chart("bar", "Cases of the disease each year", list(zip(["Year 1", "Year 2", "Year 3", "Year 4", "Year 5"], [start, *middle, end]))))


add("Energy", PHOTO, 5,
    words("Describe how the rate of photosynthesis changes as the light gets brighter.", 3,
          ["at first the rate goes up as light intensity goes up, or goes up steadily (in proportion)", "the increase then gets smaller, or slows down", "the rate levels off, or stays the same",
           "uses two correct figures from the graph, such as a rate of 30 at a light intensity of 4"],
          "At first the rate goes up steadily as the light gets brighter. Then the increase gets smaller, and after 4 units of light it stays the same at 30."),
    words("Explain why making the light even brighter would not make the plant photosynthesise faster.", 2,
          ["light is no longer the limiting factor, or the plant already has enough light", "something else is limiting the rate, such as carbon dioxide or temperature", "raising the carbon dioxide level or the temperature could make the rate go up"],
          "The plant already has enough light, so light isn't the limiting factor. Something else, like the amount of carbon dioxide, is holding it back."),
    stem="The graph shows how fast a plant photosynthesises at different light intensities. Everything else was kept the same.",
    picture=chart("line", "Rate of photosynthesis at each light intensity (arbitrary units)", [("0", 0), ("1", 8), ("2", 16), ("3", 24), ("4", 30), ("5", 30), ("6", 30)]), only="p1")

add("Energy", RESPIRE, 5,
    words("Explain what happens in a runner's muscles during a hard sprint, and why the runner keeps breathing heavily after it ends.", 5,
          ["the muscles need energy faster than oxygen can be supplied, or don't get enough oxygen", "so the muscles also respire anaerobically", "glucose is not fully broken down", "lactic acid is made and builds up",
           "muscles become tired, or hurt, or stop contracting well", "the runner has an oxygen debt after the sprint", "extra oxygen is needed to break down or remove the lactic acid"],
          "In a sprint the muscles can't get enough oxygen, so they respire anaerobically too. This makes lactic acid, which builds up and makes the muscles tired. Afterwards the runner has an oxygen debt. They keep breathing hard to get the extra oxygen needed to break down the lactic acid."), only="p1")


@ask("Organisation", PLANTS, 5, only="p1")
def potometer(r):
    mins, area = r.choice([5, 10, 20]), r.choice(["0.5", "0.8", "1.5", "2.0"])
    far = r.choice([40, 50, 60, 80, 90])
    volume = F(area) * far
    return whole([number("Calculate the mean rate of water uptake in mm³ per minute.", show(volume / mins), f"volume = {far} × {area} = {show(volume)} mm³", f"divides their volume by {mins}", unit="mm³/min", check=f"{far}*{area}/{mins}"),
                  words("Explain how water loss from the leaves makes water move up the stem.", 3,
                        ["water evaporates from cells in the leaves and diffuses out through the stomata", "more water leaves the xylem to replace it", "this pulls more water up the xylem", "the water moves in a continuous column, or the movement is called the transpiration stream",
                         "roots take in more water by osmosis to replace it"],
                        "Water evaporates from the leaves and leaves through the stomata. Water from the xylem replaces it. This pulls more water up the xylem from the roots.")],
                 f"A leafy stem is joined to a thin tube of water with an air bubble in it. As the stem takes in water, the bubble moves. It moves {far} mm in {mins} minutes. "
                 f"The volume of water taken in is the distance moved × the cross-sectional area of the inside of the tube, which is {area} mm².")


# ================================================================ PAPER 2, LEVEL 1

add("Control", NERVES, 1,
    words("Name the part of the nervous system that detects a change in the surroundings.", 1, ["receptor, or receptor cell"], "A receptor.", "effector"),
    words("Name one type of effector.", 1, ["muscle", "gland"], "A muscle."),
    stem="The nervous system helps us to react to changes, such as a loud noise.", only="p2")

add("Control", HORMONES, 1,
    words("Name the organ that releases insulin.", 1, ["the pancreas"], "The pancreas.", "the liver"), only="p2")

add("Control", REPRODUCE, 1,
    words("State what happens at ovulation.", 1, ["an egg is released from an ovary"], "An egg is released from an ovary.", "the woman has her period"), only="p2")

add("Inheritance", INHERIT, 1,
    number("How many chromosomes are there in the nucleus of a normal human body cell?", 46, check="23*2"),
    words("State which two sex chromosomes a human male normally has.", 1, ["X and Y, or XY"], "X and Y.", "XX"),
    stem="Chromosomes are found in pairs in the nucleus of body cells.", only="p2")

add("Inheritance", EVOLVE, 1,
    words("Give two features of a person that can be changed by their environment or lifestyle.", 2,
          ["body mass or weight", "skin colour, for example a tan", "scars", "muscle size, strength or fitness", "hair colour or length, for example by dyeing or cutting it", "language or accent, or a skill they have learned"],
          "Their weight and whether they have any scars.", "blood group or natural eye colour, because these are inherited"), only="p2")

add("Inheritance", BREEDING, 1,
    words("Describe what is meant by genetic engineering.", 2,
          ["changing the genome (DNA) of an organism", "a gene is taken from one organism and put into another", "to give the organism a useful (desired) feature"],
          "It means changing an organism's DNA by putting in a gene from another organism, to give it a useful feature.", "breeding two organisms together, because that is selective breeding"), only="p2")

add("Ecology", CLASSIFY, 1,
    words("Linnaeus sorted living things into kingdom, phylum, class, order, and three smaller groups. Name the group that comes straight after order.", 1, ["family"], "Family.", "genus"), only="p2")

add("Ecology", ECO, 1,
    words("Name the producer in this food chain.", 1, ["grass"], "Grass."),
    words("State what the arrows in a food chain show.", 1, ["the direction in which energy, biomass or food is passed on, or which organism is eaten by which"], "They show the direction energy passes, from the food to the animal that eats it.", "the fox is eaten by the rabbit"),
    stem="A food chain in a field is: grass → rabbit → fox.", only="p2")

add("Ecology", SAMPLING, 1,
    words("Name the square frame that is put on the ground to sample plants.", 1, ["quadrat"], "A quadrat.", "transect"), only="p2")


# ================================================================ PAPER 2, LEVEL 2

@ask("Control", NERVES, 2, only="p2")
def reaction_mean(r):
    mean, a, b = r.randint(18, 29), r.choice([1, 2, 3]), r.choice([-3, -2, -1])
    tests = [mean + a, mean + b, mean - a - b]
    odd = mean + r.randint(20, 28)
    good = [f"0.{t}" for t in tests]
    shown = [*good]
    shown.insert(r.randint(0, 3), f"0.{odd}")
    return whole([number("One result is an anomaly. Leave it out and calculate the mean reaction time.", f"0.{mean}" if mean % 10 else show(F(mean, 100)), f"leaves out 0.{odd}", f"adds the other three to get {show(F(sum(tests), 100), 2)}",
                         unit="s", check=f"({'+'.join(good)})/3")],
                 f"{r.choice(PEOPLE)} does a reaction time test four times.", table(["Test", "1", "2", "3", "4"], ["Time (s)", *shown]))


add("Control", HORMONES, 2,
    words("Compare how hormones and nerves send messages around the body.", 2,
          ["hormones travel in the blood but nerve messages travel along neurones", "nerve messages are electrical impulses but hormones are chemicals", "nerves act faster than hormones", "the effects of hormones usually last longer",
           "nerve messages go to a precise place but hormones can affect several parts of the body"],
          "Hormones are chemicals carried in the blood, but nerves use electrical impulses. Nerves act much faster than hormones."), only="p2")

add("Control", REPRODUCE, 2,
    words("Compare condoms with the contraceptive pill as ways to prevent pregnancy.", 3,
          ["condoms are a barrier that stops sperm reaching the egg", "the pill contains hormones that stop eggs maturing or being released", "condoms help protect against sexually transmitted infections but the pill does not", "the pill has to be taken regularly but a condom is only used when having sex",
           "the pill can cause side effects, such as headaches or mood changes", "condoms can split or slip off"],
          "Condoms are a barrier that stops sperm reaching the egg, but the pill uses hormones that stop eggs being released. Condoms also protect against STIs, and the pill doesn't."), only="p2")

add("Inheritance", INHERIT, 2,
    number("Work out the percentage chance that a baby rabbit from these parents has white fur.", 25, "the possible offspring are BB, Bb, Bb and bb", "only bb has white fur, or 1 out of 4", unit="%", check="1/4*100"),
    stem="In rabbits, the allele for brown fur (B) is dominant. The allele for white fur (b) is recessive. Two brown rabbits that both have the alleles Bb are bred together.", only="p2")

add("Inheritance", EVOLVE, 2,
    words("Describe what a mutation is and the effect it can have on an organism.", 2,
          ["it is a random change in DNA, a gene or a chromosome", "most mutations have no effect on the organism's features (phenotype)", "a few mutations change a feature a little, or lead to a new feature", "it can change the protein that a gene codes for"],
          "A mutation is a random change in an organism's DNA. Most have no effect, but a few lead to a new feature.", "mutations are always harmful"), only="p2")

add("Inheritance", BREEDING, 2,
    words("Give two features that farmers might choose when they selectively breed animals or crops.", 2,
          ["more food, such as more meat, milk, eggs or grain", "resistance to disease", "a calm or gentle nature in animals", "crops that can survive bad weather, such as drought or cold", "better taste, size or colour, or longer shelf life", "faster growth"],
          "Cows that make more milk, and wheat that is resistant to disease.", "to make them better, without naming a feature"), only="p2")

add("Ecology", CLASSIFY, 2,
    claim("Is Mia correct?", False,
          ["Panthera is the genus, so it only shows they are in the same genus", "the second word is the species name, and the second words are different"],
          "No. Panthera is only the genus. The second part of the name is the species, and leo and tigris are different, so they are different species."),
    stem="The scientific name of the lion is Panthera leo. The tiger is Panthera tigris. Mia says, 'Both names start with Panthera, so they must be the same species.'", only="p2")

add("Ecology", ECO, 2,
    words("Explain what is likely to happen to the other living things in this food chain if a disease kills most of the slugs.", 3,
          ["the number of thrushes goes down", "because thrushes have less food", "the number of hawks goes down, because there are fewer thrushes to eat", "the amount of lettuce goes up, because fewer slugs eat it"],
          "The lettuce would increase because fewer slugs are eating it. The number of thrushes would go down, because they have less food. Then there would be fewer hawks, as they have fewer thrushes to eat."),
    stem="A food chain in a garden is: lettuce → slug → thrush → hawk.", only="p2")


@ask("Ecology", SAMPLING, 2, only="p2")
def quadrat_estimate(r):
    plant, mean, area, n = r.choice(["daisies", "dandelions", "buttercups", "clover plants"]), r.choice([3, 4, 5, 6, 7]), r.choice([200, 300, 400, 500, 800]), r.choice([10, 20])
    return [number(f"{r.choice(PEOPLE)} puts {n} quadrats at random places in a field and counts {mean * n} {plant} in total. Each quadrat has an area of 1 m². The field has an area of {area} m². "
                   f"Estimate the number of {plant} in the field.", mean * area, f"a mean of {mean * n} ÷ {n} = {mean} in each quadrat, or a total sampled area of {n} m²", f"multiplies their mean by {area}, or multiplies {mean * n} by {area // n}",
                   check=f"{mean * n}/{n}*{area}")]


# ================================================================ PAPER 2, LEVEL 3

add("Control", NERVES, 3,
    words("Describe how the nervous system makes a person pull their hand away from a hot pan without thinking.", 4,
          ["receptors in the skin detect the heat", "an electrical impulse passes along a sensory neurone", "it passes to a relay neurone in the spinal cord", "it passes along a motor neurone", "the impulse reaches a muscle (the effector), which contracts and moves the hand",
           "chemicals carry the message across the gaps (synapses) between neurones"],
          "Receptors in the skin detect the heat. An impulse goes along a sensory neurone to the spinal cord, then through a relay neurone. A motor neurone carries it to a muscle in the arm, which contracts and pulls the hand away.",
          "the brain decides to move the hand"), only="p2")

add("Control", HORMONES, 3,
    words("Explain how the body brings blood glucose back down after a sugary meal.", 3,
          ["the pancreas detects the rise in blood glucose", "the pancreas releases insulin (into the blood)", "insulin makes glucose move from the blood into cells", "the liver or muscles change glucose into glycogen to store it"],
          "The pancreas detects that blood glucose is too high and releases insulin. The insulin makes glucose move out of the blood into cells. The liver stores some of it as glycogen.",
          "insulin breaks down or digests the glucose, or the liver makes insulin"), only="p2")

add("Control", REPRODUCE, 3,
    words("Describe what the hormones oestrogen and progesterone do in the menstrual cycle, and what happens when the level of progesterone falls.", 3,
          ["oestrogen makes the uterus lining build up or repair", "progesterone keeps the uterus lining in place (maintains it)", "the uterus lining breaks down, or a period starts, when the level of progesterone falls", "the oestrogen level is highest just before ovulation, or the progesterone level is highest after ovulation"],
          "Oestrogen makes the lining of the uterus build up. Progesterone keeps the lining thick. When progesterone falls, the lining breaks down and the woman has a period.", "they control periods, with no detail of what each one does"), only="p2")

add("Inheritance", INHERIT, 3,
    number("Two parents are both carriers of cystic fibrosis. Work out the percentage chance that their child will have cystic fibrosis.", 25, "the possible children are FF, Ff, Ff and ff, or a correct Punnett square", unit="%", check="1/4*100"),
    words("Explain what it means to be a carrier of cystic fibrosis.", 2,
          ["they have one copy of the cystic fibrosis allele and one normal allele, or are Ff", "they do not have the disorder, because the allele is recessive or two copies are needed", "they can pass the allele on to their children"],
          "A carrier has one cystic fibrosis allele and one normal one. They don't have the disorder themselves, because the allele is recessive.", "they have a mild form of the disease"),
    stem="Cystic fibrosis is caused by a recessive allele, f. The normal allele is F.", only="p2")

add("Inheritance", EVOLVE, 3,
    words("Explain how a population of hares could have become white over many generations, using the idea of natural selection.", 4,
          ["there was variation in fur colour in the population", "the variation came from mutations, or from differences in genes", "white hares were better hidden (camouflaged) in the snow", "white hares were more likely to survive, or less likely to be eaten",
           "the survivors were more likely to breed", "they passed on the allele (gene) for white fur, which became more common"],
          "The hares had different fur colours because of different genes. White hares were harder to see in the snow, so they were more likely to survive. They bred and passed on the allele for white fur, so it became more common.",
          "the hares turned white because they needed to, or decided to adapt"),
    stem="Some hares live where there is snow for most of the year. Nearly all of them now have white fur, but long ago many had brown fur.", only="p2")

add("Inheritance", BREEDING, 3,
    words("Describe how a farmer could use selective breeding to get cows that make a lot of milk.", 3,
          ["choose the cows that make the most milk", "breed them with bulls whose mothers or daughters made a lot of milk, or breed the chosen parents together", "choose the best milk producers from the offspring", "breed those offspring together", "repeat this over many generations"],
          "The farmer chooses the cows that make the most milk and breeds them with bulls from high-milk families. Then they pick the best offspring and breed from them. They repeat this for many generations.",
          "put a gene for more milk into the cow, because that is genetic engineering"), only="p2")

add("Ecology", CLASSIFY, 3,
    words("Explain why the way scientists classify living things has changed since the time of Linnaeus.", 3,
          ["better microscopes let scientists see inside cells, or see differences in cell structure", "scientists can now compare DNA, RNA or proteins", "some organisms that look alike were found not to be closely related, or some that look different were found to be close relatives",
           "Linnaeus could only use features he could see, such as body structure", "new species or new fossils have been found"],
          "Linnaeus could only use features he could see. Since then, better microscopes have shown the structure of cells. Scientists can now also compare DNA to see how closely related organisms are.", "technology got better, without saying what it showed"),
    words("Name one of the three domains used in the modern system.", 1, ["Archaea", "Bacteria (also called Eubacteria)", "Eukaryota, or Eukarya"], "Bacteria.", "a kingdom, such as animals or plants"),
    stem="Linnaeus made his system for classifying living things in the 1700s. Today many scientists use a system with three domains.", only="p2")

add("Ecology", ECO, 3,
    words("Explain how carbon in a dead leaf gets back into the air and then into a living plant.", 3,
          ["microorganisms (decomposers, such as bacteria and fungi) break down or feed on the leaf", "the microorganisms respire", "this releases carbon dioxide into the air", "a living plant takes in carbon dioxide for photosynthesis"],
          "Decomposers like bacteria and fungi break down the leaf. They respire, which releases carbon dioxide into the air. A plant then takes in the carbon dioxide for photosynthesis.", "the leaf rots away, with nothing about living things breaking it down"), only="p2")

add("Ecology", SAMPLING, 3,
    words("Describe how the amount of grass changes with distance from the tree.", 2,
          ["there is more grass further from the tree", "it rises from 5% at 1 m to 90% or more at 7 m or more, or two correct figures are used", "it goes up quickly up to 7 m and then hardly changes"],
          "The grass increases as you go further from the tree. It goes from 5% at 1 m to 92% at 9 m."),
    words("Suggest two reasons why there is less grass close to the tree.", 2,
          ["the tree's shade means there is less light for photosynthesis", "the tree's roots take in water from the soil", "the tree's roots take in mineral ions from the soil", "fallen leaves cover the grass"],
          "The tree shades the ground, so there is less light. Its roots also take up a lot of the water in the soil."),
    stem="Yusuf lays a tape measure from the trunk of a large tree out into a field. He uses a quadrat every 2 m to find the percentage of ground covered by grass.",
    picture=table(["Distance from tree (m)", "1", "3", "5", "7", "9"], ["Ground covered by grass (%)", 5, 28, 64, 90, 92]), only="p2")


# ================================================================ PAPER 2, LEVEL 4

add("Control", NERVES, 4,
    words("Describe how to use a ruler to find out if a drink with caffeine changes a person's reaction time. Include how to make the results valid.", 5,
          ["one person holds a ruler so its zero mark is level with the other person's open finger and thumb", "drop the ruler without warning, and the other person catches it", "record the distance the ruler fell, or read the scale where it was caught",
           "repeat several times and find a mean", "test before the drink and again after it, or compare with a drink that has no caffeine", "wait the same time after the drink before testing",
           "keep other things the same, such as the hand used, the person tested or the amount of drink", "use a table or equation to change the distance into a reaction time"],
          "Hold a ruler with zero level with the other person's finger and thumb. Drop it without warning and record how far it falls before they catch it. Repeat it five times and find the mean. Then give them a drink with caffeine, wait ten minutes and do it again. Use the same hand each time."), only="p2")

add("Control", HORMONES, 4,
    words("Compare the causes and treatments of type 1 diabetes and type 2 diabetes.", 4,
          ["in type 1 the pancreas makes little or no insulin", "in type 2 the body's cells no longer respond properly to insulin", "type 1 is treated with insulin injections (or an insulin pump)", "type 2 is often controlled with diet, such as eating less sugar or carbohydrate",
           "type 2 is often controlled by exercise or losing weight", "being very overweight (obese) increases the risk of type 2, but does not cause type 1", "type 2 can also be treated with medicines"],
          "In type 1 the pancreas doesn't make enough insulin, but in type 2 the cells stop responding to it properly. Type 1 is treated with insulin injections. Type 2 is often controlled by a careful diet and exercise.",
          "both are caused by eating too much sugar"), only="p2")

add("Control", REPRODUCE, 4,
    words("Aisha wants a very reliable method and often forgets to take tablets. Explain which method would suit her best, and why she might also use condoms.", 5,
          ["the implant suits her best", "the implant has the lowest number of pregnancies, less than 1 in 100", "she does not have to remember to do anything each day", "an implant lasts for a long time (several years, such as 3 to 5)",
           "the pill must be taken on time, so forgetting tablets makes pregnancy more likely", "condoms help protect against sexually transmitted infections", "the implant and the pill do not protect against sexually transmitted infections"],
          "The implant would suit her best. It has the lowest number of pregnancies, less than 1 in 100. She doesn't have to remember it every day, but if she forgot the pill she could get pregnant. She might use condoms too, because they protect against STIs and the implant doesn't."),
    stem="The table shows roughly how many women in every 100 become pregnant in a year when using each method in everyday life.",
    picture=table(["Method", "Women out of every 100"], ["Male condom", "18"], ["Contraceptive pill", "9"], ["Contraceptive implant", "less than 1"]), only="p2")


@ask("Inheritance", INHERIT, 4, only="p2")
def offspring_number(r):
    many = r.choice([80, 120, 160, 200, 240, 320])
    both = r.random() < 0.5
    short = r.random() < 0.5
    want = "short" if short else "tall"
    top, bottom = ((1, 4) if short else (3, 4)) if both else (1, 2)
    parents = "Two pea plants that both have the alleles Tt are bred together." if both else "A pea plant with the alleles Tt is bred with one that has the alleles tt."
    offspring = "TT, Tt, Tt and tt" if both else "Tt, Tt, tt and tt, or Tt and tt"
    return [number(f"In pea plants the allele for tall (T) is dominant and the allele for short (t) is recessive. {parents} They make {many} seeds, and all of them grow. How many of the new plants would you expect to be {want}?",
                   many * top // bottom, f"the possible offspring are {offspring}", f"the chance of a {want} plant is {top}/{bottom}, or the same as a decimal or percentage", f"multiplies their chance by {many}", check=f"{many}*{top}/{bottom}")]


add("Inheritance", EVOLVE, 4,
    words("Explain how a type of bacteria can become resistant to an antibiotic.", 5,
          ["bacteria reproduce very quickly, so changes can spread fast", "a random mutation gives some bacteria resistance", "the antibiotic kills the bacteria that are not resistant", "the resistant bacteria survive", "they have less competition from other bacteria",
           "the survivors reproduce and pass on the resistance (gene or allele)", "over time more and more of the population is resistant"],
          "A random mutation makes some bacteria resistant. When the antibiotic is used it kills the ones that aren't resistant, but the resistant ones survive. They reproduce and pass on the gene for resistance. Bacteria reproduce quickly, so soon most of the population is resistant.",
          "the bacteria get used to the antibiotic, or people become resistant"), only="p2")

add("Inheritance", BREEDING, 4,
    words("Explain the problems that can come from breeding pedigree dogs from only a small number of closely related parents.", 4,
          ["it is inbreeding, and there is less variation, or a smaller gene pool", "the dogs are more likely to inherit two copies of a harmful recessive allele", "so some have inherited disorders, or health problems such as heart or hip problems", "features chosen for looks can cause suffering, such as very flat faces making it hard to breathe",
           "a new disease could affect most of them, as they have similar alleles", "useful alleles can be lost from the breed"],
          "Breeding from related dogs is inbreeding, which reduces the variation. Puppies are more likely to get two copies of a harmful recessive allele, so they may have inherited disorders. Also, a new disease could affect nearly all of them because their alleles are so similar."), only="p2")

add("Ecology", CLASSIFY, 4,
    words("Name the species that is most closely related to species A.", 1, ["species C"], "Species C."),
    words("Explain how the data shows this.", 2,
          ["C has the highest percentage of DNA the same as A, or 98%", "the more similar the DNA, the more closely related the species are", "A and C shared a common ancestor more recently than A did with the others", "there has been less time for differences (mutations) to build up in their DNA"],
          "98% of its DNA is the same as A's, which is the highest. More similar DNA means they shared a common ancestor more recently."),
    words("Give one reason why comparing DNA is better than comparing what the species look like.", 1,
          ["species that aren't closely related can look alike, for example because they live in the same kind of place", "closely related species can look quite different", "DNA gives numbers that can be compared, so it's less a matter of opinion"],
          "Animals that aren't closely related can still look alike if they live in similar habitats."),
    stem="Scientists compare the DNA of four species.", picture=table(["Species", "DNA the same as species A (%)"], ["B", 85], ["C", 98], ["D", 91]), only="p2")

add("Ecology", ECO, 4,
    words("Explain the changes in the numbers of hares and lynx from year 0 to year 8.", 5,
          ["at first the hares increase, because there are few lynx to eat them", "the lynx then increase, because there are more hares to eat", "more lynx survive and have young when there is plenty of food", "the hares then fall, because more of them are eaten by the lynx, or the hares run short of food",
           "the lynx then fall, because there are fewer hares to eat", "the lynx numbers change after the hare numbers, or lag behind them", "by year 8 the lynx are few, so the hares can start to go up again"],
          "At first there are few lynx, so the hares increase. This gives the lynx more food, so they survive and breed, and their numbers go up. They eat more hares, so the hares go down. Then the lynx don't have enough food, so they go down too. The lynx numbers always change after the hares."),
    stem="Lynx are wild cats that eat hares. The table shows estimated numbers of each in one area.",
    picture=table(["Year", "0", "2", "4", "6", "8"], ["Hares", 2000, 6000, 5000, 1500, 1800], ["Lynx", 60, 110, 240, 150, 50]), only="p2")

add("Ecology", SAMPLING, 4,
    words("Describe how to use quadrats to estimate the number of dandelions in a school field.", 5,
          ["mark out the area with tape measures, or treat it as a grid", "use random numbers to choose where to put the quadrats", "count the dandelions in each quadrat", "use many quadrats, such as 10 or more", "work out the mean number in each quadrat",
           "measure the area of the whole field", "multiply the mean number for each square metre by the area of the field, or scale up from the area sampled"],
          "Lay out two tape measures along the sides of the field. Use random numbers as coordinates to place each quadrat. Count the dandelions in each one, and do this at least 10 times. Work out the mean per quadrat, then scale it up using the area of the whole field.",
          "throw the quadrat over your shoulder, because that isn't truly random"), only="p2")


# ================================================================ PAPER 2, LEVEL 5

@ask("Control", NERVES, 5, only="p2")
def impulse_time(r):
    speed, ms = r.choice([(40, 20), (50, 20), (50, 30), (50, 40), (60, 20), (60, 25), (60, 30), (80, 20), (80, 25)])
    total = F(speed * ms, 1000)
    each = total / 2
    return whole([number("Calculate how long the impulse takes to travel to the spinal cord and back. Give your answer in milliseconds. 1 second = 1000 milliseconds.", ms, f"total distance = 2 × {show(each)} = {show(total)} m",
                         f"time = distance ÷ speed, or {show(total)} ÷ {speed} = {show(total / speed)} s", unit="milliseconds", check=f"2*{show(each)}/{speed}*1000"),
                  words("The whole reflex takes longer than this. Explain why.", 3,
                        ["there are gaps (synapses) between the neurones", "a chemical (neurotransmitter) has to be released", "the chemical has to diffuse across the gap", "this is slower than the electrical impulse in a neurone", "the muscle takes time to contract, or the receptor takes time to respond"],
                        "There are synapses between the neurones. A chemical has to be released and diffuse across the gap, which is slower than an electrical impulse.", "the person has to think about it")],
                 f"In a reflex, an impulse travels {show(each)} m from the hand to the spinal cord, then {show(each)} m back to a muscle. It moves along the neurones at {speed} m/s.")


add("Control", HORMONES, 5,
    words("Explain which person is likely to have diabetes, using data from the table.", 5,
          ["person B is likely to have diabetes", "B's blood glucose is higher at the start, 8.5 compared with 5.0", "B's level goes up much more or much higher, to 15.0 compared with 7.8", "A's level is back to 5.0 by 120 minutes but B's is still high at 13.5",
           "B doesn't make enough insulin, or B's cells don't respond to insulin properly", "so B's glucose stays in the blood and isn't moved into cells", "in A, insulin makes glucose move into cells, or makes the liver store it as glycogen"],
          "Person B is likely to have diabetes. B's level starts at 8.5, which is higher than A's 5.0. It goes up to 15.0, but A's only gets to 7.8. After 120 minutes A is back to normal, but B is still at 13.5. This is because B doesn't make enough insulin, or their cells don't respond to it."),
    stem="Two people drink the same amount of glucose at 0 minutes. Their blood glucose is measured for two hours.",
    picture=table(["Time (minutes)", "0", "30", "60", "90", "120"], ["Person A (mmol/dm³)", "5.0", "7.8", "6.6", "5.4", "5.0"], ["Person B (mmol/dm³)", "8.5", "12.2", "15.0", "14.4", "13.5"]), only="p2")

add("Control", REPRODUCE, 5,
    words("Describe what happens in the ovaries and uterus during one menstrual cycle, including the hormones involved.", 6,
          ["the uterus lining breaks down and is lost at the start (a period)", "FSH makes an egg mature in an ovary", "oestrogen makes the uterus lining build up again", "LH makes an ovary release the egg (ovulation)", "ovulation is at about day 14 of a 28-day cycle",
           "progesterone keeps the uterus lining thick", "the lining is ready for a fertilised egg to settle in", "if no egg is fertilised, progesterone falls and the lining breaks down again"],
          "At the start the uterus lining breaks down, which is a period. FSH makes an egg mature in an ovary. Oestrogen makes the lining build up again. LH makes the ovary release the egg at about day 14. Progesterone keeps the lining thick. If the egg isn't fertilised, progesterone falls and the lining breaks down again."), only="p2")

add("Inheritance", INHERIT, 5,
    words("Use the sex chromosomes of the parents to explain how likely it is that a baby is a girl.", 3,
          ["the mother is XX, so all her eggs carry an X chromosome", "the father is XY", "half of the sperm carry X and half carry Y", "the chance of a girl (XX) is 50%, or half of the possible babies are XX"],
          "The mother is XX, so every egg has an X. The father is XY, so half his sperm carry an X and half carry a Y. That means half the babies would be XX, which are girls, and half would be XY."),
    claim("Is the father correct?", False,
          ["each baby is a separate event, or earlier babies make no difference to the next one", "half of the sperm still carry X and half carry Y, so a boy and a girl are still equally likely"],
          "No. Each baby is a separate event, so the earlier boys make no difference. Half the sperm still carry X and half carry Y, so a boy and a girl are equally likely."),
    stem="A couple have three boys and are expecting another baby. The father says, 'The next one is more likely to be a girl, because we've already had three boys.'", only="p2")

add("Inheritance", EVOLVE, 5,
    words("Explain how fossils and antibiotic-resistant bacteria both give evidence for evolution.", 6,
          ["fossils are the remains or traces of organisms from long ago, found in rock", "older fossils are usually found in deeper (older) rock layers", "fossils show how organisms have changed gradually over time", "fossils show that some species have died out, or can be compared with living species to show how they are related",
           "there are gaps in the fossil record, for example because soft parts rarely form fossils", "some bacteria have become resistant to antibiotics", "resistant bacteria survive when antibiotics are used and pass on their genes, which is natural selection",
           "bacteria reproduce quickly, so scientists can see evolution happening in a short time"],
          "Fossils are the remains of organisms from long ago. Older ones are in deeper rock, so they show how species have changed gradually over time. They also show that some species have died out. Bacteria reproduce so quickly that we can watch them evolve. When antibiotics are used, resistant bacteria survive and pass on their genes. Now some bacteria can't be killed by certain antibiotics."), only="p2")


@ask("Inheritance", BREEDING, 5, only="p2")
def gm_crop(r):
    normal, percent = r.choice([4, 5, 8, 10]), r.choice([10, 15, 20, 25, 30, 35, 40])
    gm = F(normal * (100 + percent), 100)
    return whole([number("Calculate the percentage increase in yield from growing the GM crop.", percent, f"an increase of {show(gm)} - {normal} = {show(gm - normal)} tonnes", f"divides the increase by {normal}", unit="%", check=f"({show(gm)}-{normal})/{normal}*100"),
                  words("Evaluate whether farmers should grow this GM crop.", 3,
                        ["for: more food from the same land, which helps to feed more people, or earns farmers more money", "for: less insecticide needs to be sprayed, which saves money or protects other wildlife", "against: the gene could spread to wild plants", "against: it may harm insects that aren't pests, or reduce biodiversity",
                         "against: GM seeds can cost more, which is hard for poorer farmers", "against: some people worry that the long-term effects on health have not been studied enough"],
                        "Farmers should grow it because it makes more food from the same land, and less insecticide is needed. However, the gene could spread to wild plants, so it should be watched carefully.", "it is unnatural, with no reason")],
                 "A crop plant has been genetically modified (GM) so that it is resistant to insect pests. The table shows the yield from two fields with the same soil and weather.",
                 table(["Crop", "Yield (tonnes per hectare)"], ["Normal", normal], ["GM", show(gm)]))


add("Ecology", CLASSIFY, 5,
    words("Explain which organism is an animal, which is a plant, which is a fungus and which is a bacterium.", 6,
          ["P is the plant", "P has a cellulose cell wall, or has chloroplasts for photosynthesis", "Q is the bacterium (a prokaryote)", "Q has no nucleus", "R is the fungus",
           "R has a nucleus and also a cell wall that isn't made of cellulose, or has a nucleus and a cell wall but no chloroplasts", "S is the animal", "S has no cell wall"],
          "P is the plant, because it has chloroplasts and a cellulose cell wall. Q is the bacterium, because its cells have no nucleus. R is the fungus, because it has a nucleus and a cell wall, but the wall isn't cellulose. S is the animal, because it has no cell wall."),
    stem="Scientists look at cells from four organisms. One is an animal, one is a plant, one is a fungus and one is a bacterium.",
    picture=table(["Organism", "Nucleus", "Cell wall", "Chloroplasts"], ["P", "Yes", "Yes, made of cellulose", "Yes"], ["Q", "No", "Yes, not made of cellulose", "No"], ["R", "Yes", "Yes, not made of cellulose", "No"], ["S", "Yes", "No", "No"]), only="p2")

add("Ecology", ECO, 5,
    words("Explain how cutting down and burning a large area of forest affects the carbon cycle and the water cycle.", 5,
          ["burning wood releases carbon dioxide into the air", "fewer trees take in carbon dioxide for photosynthesis", "microorganisms feeding on the dead wood respire and release carbon dioxide", "so carbon dioxide in the air goes up, which adds to global warming",
           "fewer trees means less water vapour goes into the air by transpiration", "so fewer clouds form, or there is less rain in the area", "with no roots or leaves in the way, more rain runs off the land into rivers, or floods are more likely"],
          "Burning the trees releases carbon dioxide. There are also fewer trees to take it in for photosynthesis, so the amount in the air goes up. Less water goes into the air from transpiration, so fewer clouds form and there may be less rain. More of the rain that falls runs straight off the land."), only="p2")


@ask("Ecology", SAMPLING, 5, only="p2")
def meadow_species(r):
    more, percent = r.choice([20, 25, 40, 50]), r.choice([20, 40, 60, 80])
    fewer = more * (100 - percent) // 100
    return whole([number("Calculate how much lower the number of plant species is in the wheat field, as a percentage of the number in the meadow.", percent, f"a difference of {more} - {fewer} = {more - fewer}", f"divides the difference by {more}", unit="%",
                         check=f"({more}-{fewer})/{more}*100"),
                  words("Describe two ways the farmer could increase the biodiversity of the farm.", 2,
                        ["plant or keep hedges, or trees", "leave strips of wild flowers or grass at the edges of fields", "use less pesticide or weedkiller", "grow several different crops, not just one", "use less fertiliser, or stop it washing into streams", "make a pond, or leave some land wild"],
                        "The farmer could plant hedges between the fields and leave strips of wild flowers around the edges.", "look after nature more")],
                 f"A farm has an old meadow and a field where only wheat is grown. {r.choice(PEOPLE)} samples both with the same number of quadrats.",
                 table(["Place", "Number of plant species found"], ["Meadow", more], ["Wheat field", fewer]))
