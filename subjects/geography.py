"""GCSE Geography papers. Questions and mark schemes written by us, not by an exam board or the AI."""
from subjects.bank import Bank, chart, claim, number, scatter, size, table, words

SIZES = {10: size("10 questions", 35, 40, {k: 2 for k in range(1, 6)}), 15: size("15 questions", 50, 55, {k: 3 for k in range(1, 6)}),
         30: size("Full paper", 70, 75, {k: 4 for k in range(1, 6)})}
BANK = Bank("GCSE Geography", "Humanities and more", "globe", {}, SIZES, "Paper", {"physical": "Physical geography", "human": "Human geography"})
add, ask = BANK.add, BANK.ask

from subjects.bank import whole

PEOPLE = ["Mia", "Amir", "Priya", "Josh", "Leah", "Omar", "Chloe", "Zara", "Tom", "Yusuf"]


def physical(topic, level, *parts, stem="", picture=None):
    add("Physical", topic, level, *parts, stem=stem, picture=picture, only="physical")


def human(topic, level, *parts, stem="", picture=None):
    add("Human", topic, level, *parts, stem=stem, picture=picture, only="human")


# ================================================================ PHYSICAL GEOGRAPHY: quick questions

physical("Tectonic hazards", 1, words("State what is meant by the epicentre of an earthquake.", 1,
         ["the point on the Earth's surface directly above the focus, or above where the earthquake starts"], "The point on the ground directly above where the earthquake starts.", "the place underground where it starts, which is the focus"))
physical("Tropical storms", 1, words("State roughly how warm the sea needs to be for a tropical storm to form.", 1,
         ["about 27°C, or any answer from 26°C to 27°C"], "About 27°C.", "warm, with no temperature"))


@ask("Physical", "UK weather", 1, "physical")
def rain_days(r):
    vals = r.sample(range(1, 29), 6)
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
    full = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
    i = r.randrange(6)
    return whole([number(f"How much rain fell on {full[i]}?", vals[i], unit="mm"),
                  number("Work out the range of the daily rainfall.", max(vals) - min(vals), unit="mm", check=f"{max(vals)}-{min(vals)}")],
                 f"{r.choice(PEOPLE)} collected rainfall data at school for six days.", table(["Day", *days], ["Rain (mm)", *vals]))


physical("Climate change", 1, words("Give two natural causes of climate change.", 2,
         ["changes in the Earth's orbit or tilt, or Milankovitch cycles", "volcanic eruptions, which put ash or gas into the air that can block sunlight", "changes in the energy given out by the Sun, or sunspots",
          "large asteroids hitting the Earth"],
         "Changes in the Earth's orbit, and volcanic eruptions.", "burning fossil fuels or farming, because these are human causes"))
physical("Ecosystems", 1, words("State what a producer is in an ecosystem.", 1,
         ["a living thing, usually a plant, that makes its own food, or that uses sunlight to make food by photosynthesis"], "A plant that uses sunlight to make its own food.", "an animal that eats plants"))
physical("Tropical rainforests", 1, words("Give two reasons why people cut down tropical rainforests.", 2,
         ["to sell the wood, or logging", "to clear land for cattle or other animals", "to clear land for crops, such as palm oil or soy, or for small farms", "to mine metals or minerals", "to build roads, homes or towns",
          "to build dams for hydroelectric power"],
         "To clear land for cattle, and to sell the timber.", "for money, with no detail"))
physical("Deserts and cold environments", 1, words("State one way that a plant or animal is adapted to living in a hot desert or a cold environment.", 1,
         ["a correct feature that helps it survive heat, cold or lack of water, such as thick fur or blubber, storing water, long roots, small leaves, growing low to the ground, or being active at night"],
         "A cactus stores water in its thick stem.", "it is used to the weather"))
physical("Rivers", 1, words("Name the type of erosion where rocks carried by a river hit each other and become smaller and rounder.", 1,
         ["attrition"], "Attrition.", "abrasion, which is when rocks scrape the bed and banks"))


@ask("Physical", "Coasts", 1, "physical")
def beach_width(r):
    vals = r.sample(range(12, 60), 5)
    i, j = sorted(r.sample(range(5), 2), key=lambda k: -vals[k])
    site = "ABCDE"
    return whole([number("What is the width of the narrowest beach?", min(vals), unit="m"),
                  number(f"How much wider is the beach at site {site[i]} than at site {site[j]}?", vals[i] - vals[j], unit="m", check=f"{vals[i]}-{vals[j]}")],
                 f"{r.choice(PEOPLE)} measured the width of the beach at five sites along a coast.", table(["Site", *site], ["Beach width (m)", *vals]))


# ---------------------------------------------------------------- level 2

physical("Tectonic hazards", 2, words("Describe what happens at a constructive plate margin.", 3,
         ["two plates move apart", "magma rises to fill the gap", "the magma cools to form new crust or rock", "volcanoes can form, usually with runny lava or gentle eruptions", "earthquakes can happen, but they are usually not very strong",
          "it often happens under the ocean, forming a mid-ocean ridge"],
         "Two plates move away from each other. Magma rises up through the gap. It cools and hardens, which makes new crust.", "plates crash together, or one plate sinks under the other"))


@ask("Physical", "Tropical storms", 2, "physical")
def storm_season(r):
    total, a, e = 20, 2, 2
    b, d = r.choice([2, 4]), r.choice([2, 4])
    c = total - a - b - d - e                               # all even, so they're easy to read off the chart
    return whole([number("Work out the percentage of the storms that were in September.", c * 100 // total, f"{c} ÷ {total}, or a total of {total} storms", unit="%", check=f"{c}/{total}*100")],
                 f"{r.choice(PEOPLE)} collected data on the tropical storms in one ocean during one season.",
                 chart("bar", "Number of tropical storms", [("July", a), ("Aug", b), ("Sept", c), ("Oct", d), ("Nov", e)]))


physical("UK weather", 2, words("Describe two ways that very heavy snow can affect people in the UK.", 2,
         ["roads, railways or airports close, or journeys are delayed", "schools or businesses close, so people miss lessons or lose money", "people slip on ice, have car accidents or become ill because of the cold",
          "power cuts happen when snow or ice brings down cables", "farmers lose money because animals are trapped or die", "people in remote places are cut off, or emergency services cannot reach them"],
         "Roads can be blocked, so people can't travel. Schools may also have to close.", "it gets cold"))
physical("Climate change", 2, claim("Amir says, \"The natural greenhouse effect is bad and life on Earth would be better without it.\" Is Amir correct?", False,
         ["without it the Earth would be too cold for most life, or it keeps the Earth warm enough for life",
          "the problem is the extra (enhanced) greenhouse effect, caused by people adding more greenhouse gases such as carbon dioxide"],
         "No. The natural greenhouse effect keeps the Earth warm enough for life. The problem is that people are adding extra greenhouse gases, which trap more heat.", "it causes global warming"))
physical("Ecosystems", 2, words("Explain what could happen to the other living things in the pond if a disease killed most of the small fish.", 3,
         ["there would be more tadpoles, because fewer of them would be eaten", "there would be less algae, because more tadpoles would be eating it", "there would be fewer herons, or they would go hungry or move away, because they would have less food",
          "later the number of tadpoles could fall, because their food was running out", "other animals might be eaten more by the herons instead"],
         "The number of tadpoles would go up because fewer fish are eating them. This means more algae would be eaten, so there would be less of it. Herons would have less food, so some might leave.", "everything would die"),
         stem="In a pond, algae are eaten by tadpoles. The tadpoles are eaten by small fish, and the small fish are eaten by herons.")
physical("Tropical rainforests", 2, words("Describe two ways that plants are adapted to living in a tropical rainforest.", 2,
         ["leaves have drip tips or a waxy surface, so that heavy rain runs off", "tall trees have buttress roots, which hold them up", "tall trees grow quickly or have few low branches, so they can reach the light",
          "vines (lianas) climb up trees to reach sunlight", "some plants grow high on tree branches (epiphytes) to get light", "plants on the forest floor have large leaves to catch the little light there is"],
         "Many leaves have drip tips, so the rain runs off them. The tallest trees have buttress roots to support them.", "they like the rain"))
physical("Deserts and cold environments", 2,
         number("Work out the temperature range shown on the graph.", 30, unit="°C", check="40-10"),
         words("Describe how the temperature changes during the day.", 2,
               ["it rises from 06:00 until 14:00, or during the morning", "it is highest at 14:00, at 40°C", "it falls after 14:00, or in the evening", "it changes a lot in one day, or is much cooler at night and early morning than in the afternoon"],
               "The temperature goes up from 10°C at 06:00 to 40°C at 14:00. After that it falls, reaching 20°C at 22:00.", "it is hot"),
         stem="A student collected temperatures at one place in a hot desert during one day.",
         picture=chart("line", "Temperature (°C)", [("06:00", 10), ("10:00", 25), ("14:00", 40), ("18:00", 30), ("22:00", 20)]))
physical("Rivers", 2, claim("Zara says, \"A river usually flows more slowly near its mouth than near its source, because the land is flatter.\" Is Zara correct?", False,
         ["average velocity usually increases downstream, or the river usually flows faster near its mouth",
          "the channel is wider, deeper or smoother near the mouth, so there is less friction to slow the water, or more water has joined from tributaries"],
         "No. A river usually gets faster downstream. The channel is deeper and smoother near the mouth, so there is less friction to slow the water down.", "the land is flatter, so the water is slow"))
physical("Coasts", 2, words("Describe how longshore drift moves sand along a beach.", 3,
         ["waves come in at an angle, because of the direction of the wind", "the swash carries sand up the beach at an angle", "the backwash carries sand straight back down the beach, because of gravity",
          "this is repeated, so sand moves along the beach in a zigzag"],
         "The wind makes waves hit the beach at an angle, so the swash carries sand up at an angle. The backwash pulls the sand straight back down. This happens again and again, so the sand moves along in a zigzag.", "the sea moves the sand"))

# ---------------------------------------------------------------- level 3

physical("Tectonic hazards", 3, words("Suggest why far more people died in Country A than in Country B.", 4,
         ["Country A may have weaker buildings that are not designed for earthquakes, so more of them collapse", "Country B may have strict building rules or earthquake-proof buildings", "Country A may have fewer hospitals, doctors or medical supplies",
          "Country A may have fewer rescue teams or less equipment, so trapped people are not saved in time", "people in Country B may have had practice drills or education about what to do", "Country A may have more people living close together near the epicentre",
          "Country A's earthquake happened at night, when people were asleep inside buildings", "poor roads or airports may slow down help reaching people in Country A"],
         "Country A has a much lower income, so its buildings may be weaker and more likely to collapse. It may also have fewer hospitals to treat injured people. Country B can afford trained rescue teams and earthquake-proof buildings. Country A's earthquake was also at night, when people were asleep indoors.",
         "the earthquake was bigger in Country A"),
         stem="The table is about two made-up earthquakes. Both had their focus at the same depth.",
         picture=table(["", "Country A", "Country B"], ["Magnitude", "7.0", "7.1"], ["Income per person", "$1,900", "$41,000"], ["Time", "2 am", "2 pm"], ["Deaths", "18,000", "45"]))
physical("Tropical storms", 3, words("Explain how a tropical storm forms.", 4,
         ["it forms over warm ocean water, of about 27°C or more", "warm, moist air rises quickly from the sea", "this leaves an area of low pressure at the surface, so more air is pulled in", "the rising air cools and condenses to make thick clouds and heavy rain",
          "condensing water releases heat, which gives the storm more energy", "the Earth's rotation, or the Coriolis effect, makes the storm spin", "an eye forms in the centre where cool air sinks"],
         "The storm starts over warm sea of about 27°C. Warm, moist air rises quickly, which leaves low pressure below it. More air is sucked in to take its place. The rising air cools and condenses into huge clouds, and the Earth's rotation makes the whole storm spin.",
         "wind and rain come together"))


@ask("Physical", "UK weather", 3, "physical")
def mean_rain(r):
    while True:
        vals = [10 * r.randint(3, 10) for _ in range(6)]        # easy to read off the chart
        if sum(vals) % 6 == 0 and len(set(vals)) == 6:
            break
    mean = sum(vals) // 6
    above = sum(v > mean for v in vals)
    return whole([number("Work out the mean monthly rainfall.", mean, f"adds the six amounts to get {sum(vals)}", unit="mm", check=f"({'+'.join(map(str, vals))})/6"),
                  number("How many of the months had more rain than the mean?", above, check=str(above))],
                 f"{r.choice(PEOPLE)} collected rainfall figures from a school weather station.",
                 chart("bar", "Monthly rainfall (mm)", list(zip(["Jan", "Feb", "Mar", "Apr", "May", "June"], vals))))


physical("Climate change", 3, words("Describe the evidence scientists use to show that the climate has changed.", 3,
         ["ice cores hold trapped air or water that shows temperatures or carbon dioxide levels in the past", "thermometer or satellite records show that average temperatures have risen", "glaciers or sea ice have shrunk", "sea level has risen",
          "tree rings show how warm or wet each year was", "pollen or fossils in soil and rock show which plants or animals lived there before", "the timing of the seasons has changed, such as birds nesting or plants flowering earlier"],
         "Ice cores contain old air bubbles, which show how much carbon dioxide there was in the past. Records from thermometers show that average temperatures have gone up. Photographs also show that many glaciers are shrinking.",
         "the weather is hotter this week"))
physical("Ecosystems", 3, words("Explain how nutrients are recycled in a woodland.", 3,
         ["leaves fall, or plants and animals die, and make a layer of litter on the ground", "decomposers, such as bacteria and fungi, break down the dead material", "nutrients from the dead material go into the soil",
          "plants take up the nutrients through their roots and use them to grow", "animals get nutrients by eating plants, and return some in their waste", "rotting is faster when it is warm and damp"],
         "Leaves fall from the trees in autumn. Decomposers such as fungi and bacteria break them down, and this puts nutrients into the soil. Tree roots then take in the nutrients, so the trees can grow new leaves.", "the soil has nutrients in it"))


@ask("Physical", "Tropical rainforests", 3, "physical")
def forest_lost(r):
    start = r.choice([80, 120, 160, 200, 240])
    p = r.choice([15, 20, 25, 30, 35, 45])
    end = start - start * p // 100
    return whole([number("Work out the percentage decrease in the area of forest.", p, f"a decrease of {start - end} hectares", f"{start - end} ÷ {start}, or {end} ÷ {start}", unit="%", check=f"({start}-{end})/{start}*100"),
                  words("Give one effect that cutting down the trees could have on this area.", 1,
                        ["a correct local effect, such as soil being washed away, animals or plants losing their habitat, more flooding, less rain, soil losing nutrients, local people losing their homes, or new jobs"],
                        "Soil could be washed away because there are no roots to hold it.", "it's bad for the environment")],
                 f"For a project, {r.choice(PEOPLE)} used satellite photos to measure one small area of tropical rainforest.", table(["Year of photo", "Forest (hectares)"], ["2005", start], ["2025", end]))


physical("Deserts and cold environments", 3, words("Explain the opportunities for making money in a hot desert or a cold environment you have studied.", 4,
         ["there are minerals, metals or rocks to mine and sell, which create jobs", "there may be oil or gas to drill for", "energy can be produced, such as solar power in deserts, or hydroelectric or geothermal power in cold places",
          "tourists come for the scenery, wildlife or activities, and spend money locally", "farming, fishing or herding can provide food and income, for example with irrigation in a desert", "gives a correct named example from the place they studied",
          "jobs or taxes from these industries can pay for better roads and services"],
         "In the desert I studied there are minerals such as phosphates that can be mined and sold. There is sunshine almost every day, so large solar farms can produce electricity. Tourists pay to visit the sand dunes, which gives local people jobs as guides. Farmers can also grow crops to sell if they use irrigation.",
         "there are lots of opportunities"))


@ask("Physical", "Rivers", 3, "physical")
def discharge(r):
    w, d, v = r.choice([4, 5, 6, 8]), r.choice([0.2, 0.3, 0.4, 0.5]), r.choice([0.5, 1.5, 2])
    area = f"{w * d:.2f}".rstrip("0").rstrip(".")
    ans = f"{w * d * v:.3f}".rstrip("0").rstrip(".")
    return whole([number("Discharge = width × depth × velocity. Work out the discharge of the river, in cubic metres per second (cumecs).", ans, f"{w} × {d} = {area}, or two of the three numbers multiplied", unit="cumecs", check=f"{w}*{d}*{v}"),
                  words("Give one way to make the depth measurement more reliable.", 1,
                        ["measure the depth at several places across the river and work out the mean, or repeat it, or keep the ruler upright or narrow edge facing the flow"], "Measure the depth at several places across the river and find the mean.", "be careful")],
                 f"{r.choice(PEOPLE)} collected these measurements at one place on a river.", table(["Width (m)", "Average depth (m)", "Average velocity (m/s)"], [w, d, v]))


physical("Coasts", 3, words("Explain how a wave-cut platform is formed.", 4,
         ["waves attack the bottom of a cliff, between high and low tide", "erosion, such as hydraulic action or abrasion, cuts a notch", "the notch gets bigger over time", "the rock above is left unsupported, so it overhangs", "the cliff collapses because of gravity",
          "the sea carries away the fallen rock", "this is repeated, so the cliff moves back and leaves a flat or gently sloping area of rock"],
         "Waves erode the foot of a cliff by hydraulic action and abrasion. This makes a wave-cut notch, which gets bigger. The cliff above has no support, so it collapses. The process repeats, and as the cliff moves back it leaves a flat platform of rock.", "the waves flatten the rock"))

# ---------------------------------------------------------------- level 4

physical("Tectonic hazards", 4, words("Explain why many people choose to live in areas at risk from volcanoes or earthquakes.", 4,
         ["volcanic soil is fertile, so farmers can grow good crops", "hot rocks can be used to make geothermal energy", "tourists visit volcanoes, which creates jobs", "minerals or other valuable materials can be mined",
          "people have family, friends or jobs there and don't want to leave", "some people cannot afford to move", "big eruptions or earthquakes are rare, so people think that it won't happen to them", "monitoring, warnings or safer buildings make people feel protected"],
         "Volcanic soil is very fertile, so farmers can grow plenty of crops. Volcanoes also attract tourists, so people can earn a living as guides or in hotels. Some people are too poor to move away. Others think an eruption is unlikely in their lifetime, or trust scientists to warn them.",
         "they like living there"))
physical("Tropical storms", 4, words("Explain how the effects of tropical storms can be reduced.", 5,
         ["satellites, radar or aircraft track storms, so their path can be predicted", "warnings give people time to leave or prepare", "people can be evacuated to safer areas or storm shelters", "homes can be built on stilts, so flood water passes underneath",
          "buildings can have stronger roofs, windows or shutters to stand up to the wind", "sea walls or flood barriers can hold back storm surges", "mangroves or other coastal plants can be protected or planted to absorb the energy of waves",
          "people can be taught what to do, or keep emergency kits of food and water", "planners can stop building in low coastal areas"],
         "Satellites are used to track storms, so scientists can predict where they will go. This means that people can be warned and evacuated to shelters. Homes can be built on stilts so that flood water does not get in. Sea walls hold back the storm surge. People can also be taught to keep an emergency kit ready.",
         "stop the storm from happening"))
physical("UK weather", 4, words("Using an example of extreme weather in the UK that you have studied, explain its effects on people and the environment.", 5,
         ["names or clearly describes a real UK event, such as a flood, storm, heatwave, drought or heavy snow", "homes or businesses were damaged, or people had to leave them", "transport was disrupted, such as closed roads, railways or airports",
          "people were hurt, became ill or died", "it cost money, such as for repairs, insurance or lost business", "farming was affected, such as flooded fields, dead animals or lost crops", "power or water supplies were cut off",
          "wildlife, trees, soil or rivers were harmed, such as pollution, fallen trees or wildfires"],
         "In the winter of 2013 to 2014 the Somerset Levels flooded. About 600 homes were flooded and some people had to move out for months. Villages such as Muchelney were cut off because the roads were under water. Farmland was flooded, so animals had to be moved. The clean-up cost millions of pounds. The flood water also carried sewage and other pollution onto the land.",
         "a list of what the weather was like, with no effects"))
physical("Climate change", 4,
         number("Work out the average rise in temperature for each 10 years between 1980 and 2020.", "0.3", "10.3 − 9.1 = 1.2", unit="°C", check="(10.3-9.1)/4"),
         words("Explain why these figures alone do not prove that the whole world is getting warmer.", 2,
               ["they come from only one place, so other places could be different", "there are only five readings, or the years in between are missing", "local changes could have affected them, such as new buildings near the weather station", "40 years is a short time compared with the Earth's history",
                "the equipment might have changed or been inaccurate"],
               "The figures are from only one weather station, so they don't show what happened in other countries. New buildings near the station could also have made it warmer.", "climate change is not real"),
         stem="A student collected average yearly temperatures from one weather station.",
         picture=table(["Year", "1980", "1990", "2000", "2010", "2020"], ["Average temperature (°C)", "9.1", "9.2", "9.6", "9.9", "10.3"]))
physical("Ecosystems", 4,
         words("Describe the relationship shown by the scatter graph.", 2,
               ["there is a positive correlation, or the number of plant species goes up as the distance from the path goes up", "uses figures from the graph, such as 2 species at 0 m and 11 at 10 m", "it is a strong relationship, or the points are close to a line"],
               "It is a positive correlation. There are only 2 species at the edge of the path, but 11 species 10 metres away.", "the dots go up"),
         words("Suggest reasons for this pattern.", 2,
               ["people walk on plants near the path, or trampling damages them", "the soil near the path is squashed hard, so roots or water cannot get in", "only a few tough plants can survive being walked on", "dogs, bikes or litter damage the area near the path"],
               "People tread on the plants near the path, so many of them die. The soil is also pressed down, which makes it hard for roots to grow.", "plants like space"),
         words("Suggest one way that the student could make the results more reliable.", 1,
               ["repeat it along other lines or at other paths, or use more quadrats, or repeat it at another time of year"], "Repeat the survey along several different lines.", "do it better"),
         stem="A student collected data on the number of plant species at different distances from a woodland path.",
         picture=scatter(("Distance from path (m)", 12, 2), ("Number of plant species", 12, 2), [(0, 2), (1, 3), (2, 3), (4, 5), (5, 7), (6, 7), (8, 9), (9, 10), (10, 11)],
                         "A scatter graph of distance from a path in metres (across) and number of plant species (up). The points go up from left to right: (0, 2), (1, 3), (2, 3), (4, 5), (5, 7), (6, 7), (8, 9), (9, 10), (10, 11)."))
physical("Tropical rainforests", 4, words("Explain how tropical rainforests can be used and managed sustainably.", 5,
         ["selective logging means that only some trees are cut, so the forest can recover", "new trees are planted to replace those that are cut down", "ecotourism lets local people earn money while the forest is kept",
          "national parks or nature reserves protect areas from logging and farming", "countries can agree to cut back on trade in rare hardwoods, or people can buy wood labelled as sustainable", "richer countries can pay or cancel debts in return for forests being protected",
          "agroforestry grows crops among the trees, so the soil is protected", "local people or visitors can be taught why the forest matters", "satellites or rangers can be used to spot illegal logging"],
         "Selective logging means only some older trees are cut, so the rest of the forest can recover. New trees can be planted to replace the ones that are taken. Ecotourism gives local people jobs, so they have a reason to protect the forest. National parks can ban logging. Richer countries can also cancel some of a country's debt if it agrees to protect its rainforest.",
         "stop cutting down trees"))
physical("Deserts and cold environments", 4, words("Explain why it is difficult to develop a hot desert or a cold environment you have studied.", 4,
         ["extreme temperatures are dangerous or make it hard for people to work", "it is a long way from towns or cities, or hard to reach", "there are few roads, or roads and pipes are hard to build because of sand, ice or melting ground",
          "it is hard to get water, because there is little rain or the water is frozen", "few people live there, so there are not enough workers", "buildings or machines need special designs, which cost more", "food is hard to grow there, so it must be brought in",
          "the environment is fragile and takes a long time to recover, so there may be rules on building"],
         "Temperatures are extreme, so it can be dangerous for people to work outside for long. Places are far from cities and there are few roads, which makes it hard to bring in supplies. Water is difficult to get. Buildings also have to be specially designed, so everything costs more.",
         "it is too hot, or too cold, with nothing about why this makes building hard"))
physical("Rivers", 4, words("Explain how a waterfall and gorge are formed.", 4,
         ["a river flows over a layer of hard rock with softer rock below it", "the soft rock is worn away faster than the hard rock", "erosion, such as hydraulic action or abrasion, undercuts the hard rock", "the hard rock is left overhanging without support",
          "the overhanging rock collapses", "fallen rocks swirl around and help to make a deep plunge pool", "this is repeated, so the waterfall moves back upstream and leaves a steep-sided gorge"],
         "The river flows over hard rock that lies on top of soft rock. The soft rock is eroded faster, so the hard rock is undercut and overhangs. In the end it collapses into the plunge pool. This happens again and again, so the waterfall moves back upstream and leaves a steep gorge.",
         "water falls off a cliff"))


@ask("Physical", "Coasts", 4, "physical")
def sea_defences(r):
    m, wall, nets = r.choice([200, 300, 400, 500]), r.choice([5000, 6000, 8000]), r.choice([1000, 1500, 2000])
    return whole([number(f"A town needs to protect {m} metres of coast. How much more would a sea wall cost than adding sand to the beach?", m * (wall - nets), f"{m} × £{wall:,} = £{m * wall:,}, or {m} × £{nets:,} = £{m * nets:,}, or £{wall:,} − £{nets:,} = £{wall - nets:,}", unit="£", check=f"{m}*{wall}-{m}*{nets}"),
                  words("Suggest why the town might still choose the sea wall.", 3,
                        ["it lasts much longer, or needs replacing less often", "it gives strong protection from erosion or flooding, or from large waves", "there are many homes, roads or businesses close to the sea that are worth more than the wall",
                         "new sand can be washed away quickly, so the beach needs topping up again and again", "people can walk along the top of it, which may attract tourists", "people feel safer"],
                        "A sea wall can last for many years, but new sand gets washed away and has to be replaced. It gives strong protection against big waves. The town may have lots of homes and shops near the sea which are worth more than the cost of the wall.", "it is better")],
                 "The table shows made-up costs for two ways of protecting a coast.", table(["Method", "Cost for each metre"], ["Sea wall", f"£{wall:,}"], ["Adding sand to the beach", f"£{nets:,}"]))


# ---------------------------------------------------------------- level 5

physical("Tectonic hazards", 5, words("'How badly a country is affected by a tectonic hazard depends mostly on how rich it is.' Discuss this statement, using examples you have studied.", 6,
         ["richer countries can afford buildings that stand up to earthquakes, so fewer collapse", "richer countries can pay for monitoring, warnings or practice drills", "richer countries have better hospitals and rescue teams, so more people are saved",
          "poorer countries may need help from abroad and take longer to rebuild", "the size of the hazard matters too, such as magnitude, depth or type of eruption", "how many people live nearby matters, because more people are at risk in crowded areas",
          "the time of day matters, because it affects where people are", "rich countries can still suffer badly, or often have the highest costs, because their buildings are worth more", "uses correct details from a real example to support a point",
          "gives a clear overall view on the statement, with a reason"],
         "Wealth matters a lot. Richer countries can afford earthquake-proof buildings, so fewer of them collapse. They also have better hospitals and rescue teams. In Haiti in 2010 many weak buildings fell and more than 100,000 people died. However, other things matter as well. An earthquake with a shallow focus near a city does more damage. Japan is a rich country, but the tsunami of 2011 still killed thousands of people because it was so powerful. Overall I mostly agree, because money can't stop a hazard but it does help people to survive one.",
         "a story about one earthquake that never answers the statement"))
physical("Tropical storms", 5,
         number("Work out the number of deaths for every 100,000 people in the path of Storm A.", 60, "1,200 ÷ 2,000,000 = 0.0006, or 2,000,000 ÷ 100,000 = 20", check="1200/2000000*100000"),
         claim("Omar says, \"Storm B had stronger winds, so it must have had worse effects on people.\" Is Omar correct?", False,
               ["fewer people died in Storm B, or 30 compared with 1,200", "Storm B's country is richer, so it could have better warnings, shelters, buildings or evacuation",
                "wind speed is not the only thing that matters, because the storm surge was higher or the warning was shorter for Storm A"],
               "No. Only 30 people died in Storm B, but 1,200 died in Storm A. Country B is richer, so it can afford stronger buildings and shelters. Storm A also had a much higher storm surge and people had less warning, so wind speed is not the only thing that matters.", "Storm A was worse"),
         stem="The table is about two made-up tropical storms that hit different countries.",
         picture=table(["", "Storm A", "Storm B"], ["Wind speed (km/h)", "210", "250"], ["Storm surge (m)", "6", "2"], ["Hours of warning", "8", "72"], ["Income per person", "$1,500", "$52,000"], ["People in its path", "2,000,000", "2,000,000"], ["Deaths", "1,200", "30"]))
physical("UK weather", 5, words("Discuss whether weather in the UK is becoming more extreme.", 6,
         ["very high temperatures or heatwaves have become more common or more severe, such as the record of over 40°C in July 2022", "there have been serious floods or very wet winters in recent years", "warmer air can hold more moisture, so heavier rain is more likely",
          "average temperatures in the UK have risen", "extreme weather has always happened, such as floods or cold winters in the past, so single events do not prove a change", "weather changes naturally from year to year, so long records are needed",
          "very cold weather or heavy snow has become less common", "we may hear about it more because of the news and social media", "damage may be greater partly because more homes have been built in risky places such as flood plains",
          "gives a clear overall view on whether it is becoming more extreme, with a reason"],
         "There is evidence that it is. In July 2022 the UK had temperatures above 40°C for the first time. There have also been serious floods in recent winters. This fits with climate change, because warmer air holds more moisture, so rain can be heavier. However, the UK has always had floods and storms, and one bad year does not prove a change. We may also notice it more because of the news. Overall, I think the weather is becoming more extreme, because records over many years show more hot spells, not just single events.",
         "the weather is bad now"))
physical("Climate change", 5, words("'Cutting greenhouse gases is a better response to climate change than adapting to it.' Discuss this statement.", 6,
         ["cutting greenhouse gases (mitigation) deals with the cause of the problem", "gives a correct way of cutting them, such as renewable energy, planting trees, carbon capture or international agreements", "it helps the whole world, including poorer countries that produce little carbon dioxide",
          "it needs many countries to agree and keep their promises, which is difficult", "it takes a long time to have an effect, because the gases stay in the air for years", "adaptation protects people from changes that are already happening",
          "gives a correct way of adapting, such as sea walls, new crops, or saving water", "adaptation can be expensive or only protects some places, so poorer countries may struggle", "adaptation does not stop temperatures from rising",
          "gives a clear overall view on which is better, or says both are needed, with a reason"],
         "Cutting greenhouse gases deals with the cause. Countries can do this by using wind and solar power instead of coal. It helps everyone in the world, not just one place. However, it only works if lots of countries agree, and it takes many years to make a difference. Adapting helps people now. For example, sea walls protect coasts from rising seas. The problem is that this costs a lot, so poorer countries can't always afford it. Overall I think cutting emissions is better in the long run, but both are needed because some warming has already happened.",
         "recycling will fix it"))
physical("Ecosystems", 5,
         words("Name the type of large ecosystem (biome) that is most likely at two of the three places. Say which places you chose.", 2, ["Place A is tropical rainforest", "Place B is hot desert", "Place C is tundra, or polar, or a cold environment"], "Place A is tropical rainforest and Place B is hot desert.", "forest, or just 'hot' and 'cold'"),
         words("Explain how climate affects the plants that can grow in Places A and B.", 3,
               ["Place A is hot and wet all year, so plants can grow quickly or all year round", "Place A has thick or tall vegetation, or many different species", "Place B has very little rain, so few plants can survive there", "plants in Place B must be able to store water or have long roots",
                "in Place B the heat makes water evaporate quickly", "links light, warmth or water to photosynthesis or growth"],
               "Place A is hot and wet all year, so plants can grow all the time. This is why there are so many tall trees and different species. Place B has very little rain, so only plants such as cacti that store water can live there.", "plants need water"),
         stem="A student made this table to show the typical climate of three places.",
         picture=table(["", "Place A", "Place B", "Place C"], ["Hottest month (°C)", "28", "36", "5"], ["Coldest month (°C)", "26", "14", "-28"], ["Rain or snow in a year (mm)", "2,400", "60", "200"]))
physical("Tropical rainforests", 5, words("'The benefits of cutting down tropical rainforest are greater than the costs.' Discuss this statement, using an example you have studied.", 6,
         ["it creates jobs, such as in farming, logging or mining", "a country earns money by selling products such as timber, beef, soy or palm oil, which can pay for services", "new roads or energy projects help an area to develop",
          "animals and plants lose their habitat, so biodiversity falls", "less carbon dioxide is taken in, or it is released when trees are burned, which adds to climate change", "soil is washed away or loses nutrients, so farming may fail after a few years",
          "indigenous people may lose their homes or way of life", "possible medicines or income from tourism could be lost", "uses correct details from a real rainforest to support a point",
          "gives a clear overall view on the statement, such as who gains and who loses, or short term against long term, with a reason"],
         "There are benefits. In Brazil, clearing the Amazon has made space for cattle and soy, which are sold to other countries. This creates jobs and brings in money. However, there are serious costs. Many animals lose their homes. Burning trees releases carbon dioxide, which adds to climate change. The soil also loses its nutrients, so farms often fail after a few years, and indigenous people can be forced to leave. Overall I disagree, because the money is mostly short term but the damage can last for ever and affects the whole world.",
         "deforestation is bad, with no reasons"))
physical("Deserts and cold environments", 5, words("Using a hot desert or a cold environment you have studied, explain how the environment can be protected while people still make use of it.", 5,
         ["explains why it needs protecting, such as plants growing slowly so damage lasts a long time", "governments can make laws or set up protected areas that limit building, mining or hunting", "countries can sign agreements, such as the Antarctic Treaty, to control what is allowed",
          "tourism can be limited or managed, such as small groups or marked paths", "technology can reduce damage, such as raised buildings or pipes in cold places, or drip irrigation in dry places", "trees can be planted, or stone lines built, to stop soil from blowing or washing away",
          "charities or local groups can check on damage or teach people how to use the land well", "farmers can keep fewer animals or change their crops, so that the soil can recover"],
         "Cold environments are fragile because plants grow very slowly, so damage from vehicles can last for years. In Alaska, parts of the oil pipeline are raised so that it does not melt the frozen ground, and caribou can pass underneath. Governments have also set up national parks where building and drilling are limited. Tourists can be kept to small groups on marked paths. Conservation groups check for damage and put pressure on companies.",
         "people should be careful"))


@ask("Physical", "Rivers", 5, "physical")
def lag_time(r):
    lag = r.choice([2, 3, 4])
    base = r.choice([4, 5, 6])
    peak = base * r.choice([5, 6, 7])
    hours = [f"{h:02d}:00" for h in range(12, 20)]
    shape = [base, base + 1]
    for i in range(1, 6):
        at = i + 1
        shape.append(peak if at == 1 + lag else base + 1 + (peak - base - 1) * (at - 1) // lag if at < 1 + lag else max(base + 2, peak - (at - 1 - lag) * (peak // 7)))
    shape.append(max(base + 1, shape[-1] - peak // 7))
    return whole([number("The heaviest rain was at 13:00. Work out the lag time.", lag, unit="hours", check=f"{13 + lag}-13"),
                  words("The river runs through a town. Explain why building towns can make a river more likely to flood.", 4,
                        ["concrete, tarmac or roofs do not let water soak into the ground", "more water runs over the surface instead of going through the soil", "drains or gutters carry water to the river quickly", "the water reaches the river faster, so the lag time is shorter",
                         "the river's peak discharge is higher, or more water arrives at once", "trees and plants have been removed, so less rain is caught or taken up", "homes may be built on flood plains, or bridges may narrow the river"],
                        "Roads and roofs are made of materials that don't let water soak in, so more of it runs over the surface. Drains then carry it quickly to the river. This gives a shorter lag time and a higher peak discharge. There are also fewer trees to catch the rain.", "there is more water in towns")],
                 "A student collected river data during a storm. The line graph shows the discharge of the river, in cubic metres per second.", chart("line", "River discharge (cumecs)", list(zip(hours, shape))))


physical("Coasts", 5, words("'Hard engineering is the best way to protect a coast.' Discuss this statement, using examples you have studied.", 6,
         ["hard engineering, such as sea walls or rock armour, gives strong protection to towns, roads or businesses", "hard structures can last for many years", "they are expensive to build and look after",
          "groynes or walls can stop sand moving along the coast, so other places are eroded faster", "they can look ugly, or make it harder to reach the beach", "soft engineering, such as adding sand or planting dunes, looks more natural and is good for wildlife or tourists",
          "soft engineering is often cheaper but needs to be repeated or looked after", "managed retreat lets low-value land flood, which can create salt marsh that protects the coast", "uses correct details from a real stretch of coast to support a point",
          "gives a clear overall view on the statement, such as that it depends on the value of the land, with a reason"],
         "Hard engineering can work very well. Sea walls and rock armour protect homes and roads from strong waves, and they can last for many years. However, they are very expensive. At Mappleton in Yorkshire, two groynes built in 1991 protected the village, but the coast further south was left with less sand and eroded faster. Soft engineering, such as adding sand, looks more natural and is good for tourism, but the sand has to be replaced. Overall I partly agree. Hard engineering is best where there are lots of homes, but it isn't worth the cost for empty farmland.",
         "sea walls are good because they stop the sea"))


# ================================================================ HUMAN GEOGRAPHY: quick questions

human("Urban growth", 1, words("State what is meant by urbanisation.", 1,
      ["a rise in the percentage or proportion of people living in towns and cities"], "An increase in the proportion of people who live in towns and cities.", "cities getting better, or people moving with no mention of towns and cities"))
human("Life in cities", 1, words("Give two problems that people may face when living in a squatter settlement.", 2,
      ["no clean water, or water has to be fetched or shared", "poor sewers, toilets or rubbish collection", "overcrowding, or very small homes", "badly built homes, which are at risk from fire, floods or landslides", "no electricity, or unsafe connections to it",
       "disease spreads easily, or there are few doctors", "crime, or gangs", "no legal right to the land, so people could be moved out", "few schools or well-paid jobs"],
      "There may be no clean water, and the homes can be overcrowded.", "it's not nice"))
human("Sustainable cities", 1, words("Give one way that parks and other green spaces make a city better for people or the environment.", 1,
      ["a correct benefit, such as cleaner air, space for exercise or relaxing, homes for wildlife, cooler temperatures, or soaking up rain to reduce flooding"], "They give people somewhere to exercise.", "they look green"))
human("Measuring development", 1, words("State what is meant by the literacy rate of a country.", 1,
      ["the percentage or proportion of people, or adults, who can read and write"], "The percentage of adults who can read and write.", "how many schools there are"))
human("Closing the development gap", 1, words("Give two reasons why some countries are less developed than others.", 2,
      ["a history of being ruled as colonies", "war or conflict", "natural hazards or an extreme climate", "having no coast, or being hard to reach for trade", "unfair trade, or selling mostly cheap raw materials", "large debts", "corruption or poor government", "disease, or poor access to clean water",
       "few natural resources"],
      "Some countries have had long wars, and some have large debts to pay back.", "they are poor"))
human("UK economy", 1, words("State which sector of the economy a hospital nurse works in.", 1, ["the tertiary sector, or services"], "Tertiary.", "secondary or primary"),
      words("State which sector of the economy a scientist who researches new medicines works in.", 1, ["the quaternary sector"], "Quaternary.", "tertiary"))
human("Food and water", 1, words("State what is meant by food security.", 1,
      ["when people can always get enough safe or healthy food"], "When everyone can get enough safe and healthy food all the time.", "when there is food in the shops"))


@ask("Human", "Energy", 1, "human")
def school_energy(r):
    coal, wind, solar = r.randint(3, 9), r.randint(20, 32), r.randint(6, 14)
    gas = r.randint(28, 38)
    nuclear = 100 - coal - wind - solar - gas
    return whole([number("What percentage came from fossil fuels?", coal + gas, "picks out coal and gas as the fossil fuels", unit="%", check=f"{coal}+{gas}")],
                 f"{r.choice(PEOPLE)} collected data on where a company's electricity came from. The amounts are percentages.", chart("pie", "Sources of electricity (%)", [("Gas", gas), ("Coal", coal), ("Wind", wind), ("Solar", solar), ("Nuclear", nuclear)]))


human("Fieldwork skills", 1, words("State what is meant by primary data.", 1,
      ["data you collect yourself, or first-hand"], "Data that you have collected yourself.", "the most important data"))


# ---------------------------------------------------------------- level 2

@ask("Human", "Urban growth", 2, "human")
def why_moved(r):
    total = r.choice([80, 120, 160, 200])
    p = r.choice([30, 35, 40, 45])
    work = total * p // 100
    left = total - work
    a = left // 2 - r.randint(3, 6)
    b = left // 4 + r.randint(1, 3)
    c = left - a - b
    return whole([number("Work out the percentage who moved to find work.", p, f"{work} ÷ {total}, or a total of {total} people", unit="%", check=f"{work}/{total}*100"),
                  words("State whether 'crops failed' is a push factor or a pull factor.", 1, ["a push factor"], "It is a push factor.", "a pull factor")],
                 f"In a survey, {total} people were asked for the main reason why they had moved from the countryside to a city.",
                 table(["Reason", "People"], ["To find work", work], ["Better schools", a], ["Crops failed", b], ["To join family", c]))


human("Life in cities", 2, words("Describe two ways that life can be improved for people living in a squatter settlement.", 2,
      ["pipes or taps can be put in for clean water", "sewers, toilets or rubbish collection can be provided", "people can be given materials, tools or loans to improve their own homes", "people can be given the legal right to their land", "schools or health centres can be built",
       "roads, buses or cable cars can connect it to the rest of the city", "electricity or street lights can be put in", "new homes can be built for people to move to"],
      "The council can put in pipes for clean water. People can also be given materials so that they can improve their own homes.", "give them money"))
human("Sustainable cities", 2, words("Describe ways that a city can reduce traffic jams.", 3,
      ["bus lanes or better bus services", "trams, trains or an underground system", "park and ride schemes at the edge of the city", "cycle lanes or bikes to hire", "charging drivers to enter the centre", "car sharing, or lanes for cars with more than one person",
       "banning cars from some streets, or raising parking prices", "encouraging people to work from home or at different times"],
      "Cities can make bus lanes so that buses are quicker than cars. They can build cycle lanes to make cycling safer. They can also charge drivers for going into the city centre.", "have fewer cars"))
human("Measuring development", 2, claim("Priya says, \"If a country has a high GNI per person, everybody who lives there must be well off.\" Is Priya correct?", False,
      ["it is an average, so it hides differences between people", "a few very rich people can raise the average, while many others are still poor"],
      "No. GNI per person is only an average, so it hides differences. A few very rich people could be raising it while lots of other people are still poor.", "money isn't everything"))
human("Closing the development gap", 2, words("Explain how fair trade can help farmers in poorer countries.", 3,
      ["farmers get a fair or guaranteed minimum price for their crops", "this gives them a steady income, even when world prices fall", "extra money (a premium) is paid to spend on the community, such as on schools or wells", "farmers can plan ahead, or invest in better tools or seeds",
       "working conditions must be safe, or child labour is not allowed", "farmers often work together in groups, which gives them more power when selling"],
      "Farmers are promised a minimum price for their crops. This means that they still earn enough if the world price drops. They also get an extra payment, which the community can spend on things such as a school.", "it is fair"))
human("UK economy", 2, words("Give two reasons why many factories and mines in the UK have closed since the 1960s.", 2,
      ["goods could be made more cheaply in other countries, or wages were lower there", "machines replaced workers, or factories in other countries were more modern", "coal or other raw materials ran out or became too expensive to get", "cheap goods or coal were brought in from other countries",
       "government decisions, such as ending support for industries that lost money", "less demand for some products, such as people using gas instead of coal"],
      "Goods could be made more cheaply in other countries because wages were lower there. Many mines also closed because it was cheaper to buy coal from abroad.", "people didn't want to work there"))


@ask("Human", "Food and water", 2, "human")
def median_water(r):
    vals = sorted(r.sample(range(180, 460, 10), 6))
    while (vals[2] + vals[3]) % 20:
        vals = sorted(r.sample(range(180, 460, 10), 6))
    shown = vals[:]
    r.shuffle(shown)
    if shown == vals:
        shown.reverse()
    mid = (vals[2] + vals[3]) // 2
    return whole([number("Work out the median amount of water used.", mid, f"puts them in order, or picks out {vals[2]} and {vals[3]}", unit="litres", check=f"({vals[2]}+{vals[3]})/2")],
                 f"{r.choice(PEOPLE)} collected data on how much water six homes used in one day.", table(["Home", *"ABCDEF"], ["Water (litres)", *shown]))


human("Energy", 2, words("Give one advantage of using wind power to make electricity.", 1,
      ["a correct advantage, such as it is renewable, makes no carbon dioxide when running, has no fuel costs, or the land around can still be farmed"], "It doesn't give off carbon dioxide while it is running.", "it's good"),
      words("Give one disadvantage of using wind power to make electricity.", 1,
            ["a correct disadvantage, such as no electricity when there is no wind, some people think turbines spoil the view, noise, the cost of building them, or harm to birds"], "It doesn't make electricity when there is no wind.", "it's bad"))
human("Fieldwork skills", 2, words("Leah wants to find out which of two streets is busier. Describe how she could collect data that gives a fair comparison.", 3,
      ["count the people or vehicles that pass a fixed point", "count at the same time of day in both streets, or have two people counting at once", "count for the same length of time, such as five minutes", "repeat the count on different days or at different times", "record the results on a tally chart",
       "choose similar places to stand in each street"],
      "She could stand at one point in each street and count the people who walk past. She should count for ten minutes in both places, at the same time of day. She should repeat it on different days.", "look at which one is busier"))

# ---------------------------------------------------------------- level 3

human("Urban growth", 3, words("Explain why many cities in poorer countries are growing quickly.", 4,
      ["people move from the countryside to cities (rural to urban migration)", "people move to look for work or better pay", "people hope for better schools or health care in cities", "farming is hard because of drought, poor soil or low pay, which pushes people away from the countryside",
       "machines have replaced farm workers", "people leave to escape war or disasters", "many of the people who move are young, so they have children in the city", "more babies are born than people die in the city (natural increase)", "better health care in cities means that fewer people die young"],
      "Many people move from the countryside to cities to find better-paid work. They also hope that their children will go to better schools. In the countryside, drought can make farming very difficult, so people are pushed out. Many who move are young adults, who then have children, so the city grows even more.",
      "cities are getting bigger because there are more people"))
human("Life in cities", 3, words("Explain how the growth of a city can create opportunities for the people who live there.", 3,
      ["new factories, shops or offices create jobs", "more people means more customers, so small businesses can do well", "it is cheaper or easier to provide clean water and electricity when people live close together", "there are more schools or colleges, so people can learn skills",
       "there are more hospitals or doctors nearby", "taxes from businesses can pay for better services or transport", "people from different places bring new food, music or ideas"],
      "Growing cities attract companies, so there are more jobs. There are usually more schools and hospitals than in the countryside, so people can get help and learn skills. Because there are lots of customers, people can also start their own small businesses.", "cities are better"))


@ask("Human", "Sustainable cities", 3, "human")
def recycling(r):
    start = r.choice([200, 240, 320, 400, 500])
    p = r.choice([15, 25, 35, 45, 55])
    end = start + start * p // 100
    return whole([number("Work out the percentage increase in the amount recycled.", p, f"an increase of {end - start} tonnes", f"{end - start} ÷ {start}, or {end} ÷ {start}", unit="%", check=f"({end}-{start})/{start}*100"),
                  words("Explain one way that recycling makes a city more sustainable.", 1,
                        ["a correct reason, such as less rubbish goes to landfill or is burned, fewer raw materials are used, or less energy is needed to make new things"], "Less rubbish has to be buried in landfill.", "it's good for the planet")],
                 "A student collected data on the rubbish recycled in one part of a city.", table(["Year", "Recycled (tonnes)"], ["2015", start], ["2025", end]))


@ask("Human", "Measuring development", 3, "human")
def natural_increase(r):
    b, d = r.randint(28, 42), r.randint(9, 17)
    return whole([number("Natural increase is the birth rate minus the death rate. Work out the natural increase per 1,000 people.", b - d, check=f"{b}-{d}"),
                  words("Explain why the death rate usually falls as a poorer country develops.", 3,
                        ["there are more doctors, hospitals or medicines", "more people are vaccinated against diseases", "more people have clean water or proper sewers, so fewer diseases spread", "people have more food or a better diet",
                         "people learn more about health and hygiene at school", "work or homes become safer"],
                        "The country can afford more hospitals and doctors. More children are vaccinated, so fewer die from disease. Clean water and sewers also stop illnesses such as cholera from spreading.", "people are richer")],
                 "The table shows data for a made-up country.", table(["Birth rate (per 1,000 people)", "Death rate (per 1,000 people)"], [b, d]))


human("Closing the development gap", 3, words("Explain how tourism can help a poorer country to develop.", 3,
      ["it creates jobs, such as in hotels or as guides", "tourists spend money in local shops, markets or restaurants", "the government gets more tax, which it can spend on schools or hospitals", "roads, airports or water supplies are improved, and local people can use them too",
       "local farmers or suppliers can sell more to hotels", "workers learn skills, such as languages", "money from visitors can help to protect wildlife or historic places"],
      "Tourism creates jobs in hotels and for tour guides. Tourists also buy things from local shops, so more people earn money. The government collects more in tax, and it can use this to build schools and hospitals.", "tourists visit and it gets better"))
human("UK economy", 3, words("Explain how the difference in wealth between different parts of the UK could be reduced.", 4,
      ["faster or better rail links make it easier to travel or do business", "new or improved roads help companies to move goods", "low taxes, grants or simpler rules, such as in enterprise zones, encourage companies to move to poorer areas", "government offices or other large employers can move out of London",
       "more power or money can be given to local councils or mayors", "better training or universities give local people skills that companies need", "improving ports or airports can bring in trade", "faster internet helps businesses to work anywhere", "spending on town centres or tourism can bring in visitors and jobs"],
      "New rail links can make it easier to do business with cities in the north. The government can offer lower taxes to companies that set up in poorer areas, which creates jobs. It can also move some of its own offices out of London. Training people in new skills would help them to get better-paid jobs.",
      "give the north more money"))
human("Food and water", 3, words("Explain how the amount of food grown can be increased.", 3,
      ["irrigation waters crops in dry places, so more can be grown", "fertilisers add nutrients to the soil, so crops grow better", "pesticides kill insects or weeds that damage crops", "new types of seed give more food or can survive drought or disease", "growing plants in water with added nutrients, or in greenhouses, means that crops can grow all year or in places with poor soil",
       "machines let farmers plant and harvest faster", "terraces or stone lines stop soil from being washed away"],
      "Irrigation brings water to dry land, so crops can grow there. Farmers can use fertiliser to add nutrients to the soil. They can also plant new types of seed that give more food and are not killed by disease.", "farm more"))
human("Energy", 3, words("Explain why the world's demand for energy is rising.", 3,
      ["the world's population is growing, so more people need energy", "countries are developing, so more people can afford things such as fridges, air conditioning or cars", "there are more factories, which use a lot of energy", "people travel more, or there are more vehicles", "new technology such as computers, phones or data centres uses electricity",
       "more people live in cities or homes with electricity"],
      "The population is growing, so more people are using energy. As countries develop, people can afford fridges, cars and other machines. There are also more factories, and these use a lot of electricity.", "we use too much"))


@ask("Human", "Fieldwork skills", 3, "human")
def odd_count(r):
    while True:
        vals = r.sample(range(11, 24), 4) + [r.randint(70, 99)]
        if sum(vals) % 5 == 0:
            break
    r.shuffle(vals)
    return whole([number("Work out the mean number of people.", sum(vals) // 5, f"adds the five counts to get {sum(vals)}", check=f"({'+'.join(map(str, vals))})/5"),
                  number("Write down the median number of people.", sorted(vals)[2], check=str(sorted(vals)[2])),
                  words("Explain why the median may be a better average to use than the mean here.", 1,
                        [f"one count ({max(vals)}) is much higher than the others, or is an anomaly, and it raises the mean but not the median"], f"One count was {max(vals)}, which is far higher than the rest, so it makes the mean too high.", "the median is easier")],
                 f"{r.choice(PEOPLE)} counted the people walking past a shop in five different five-minute periods.", table(["Count", "1", "2", "3", "4", "5"], ["People", *vals]))


# ---------------------------------------------------------------- level 4

@ask("Human", "Urban growth", 4, "human")
def city_growth(r):
    start = r.choice([1.2, 1.4, 1.6, 2.0])
    rate = r.choice([50, 60, 70, 80, 90])                   # thousands a year
    end = f"{start + rate * 20 / 1000:.1f}"
    mids = [round(start + rate * k / 1000 - n, 2) for k, n in ((5, 0.1), (10, 0.15), (15, 0.1))]    # it speeds up
    return whole([number("Work out the average number of extra people each year between 2005 and 2025.", rate * 1000, f"{end} − {start} = {float(end) - start:.1f} million, or divides by 20", check=f"({end}-{start})*1000000/20"),
                  words("Explain the problems that such fast growth can cause for housing and services in a city.", 3,
                        ["there are not enough homes, so rents rise or people become homeless", "people build their own homes on spare land, which become squatter settlements", "water, sewers or electricity cannot be provided quickly enough", "schools or hospitals become overcrowded",
                         "roads or public transport become too busy", "rubbish is not collected often enough, or pollution gets worse"],
                        "Homes can't be built quickly enough, so many people build their own in squatter settlements. The city can't put in water pipes and sewers fast enough, so disease can spread. Schools and hospitals also become overcrowded.", "there are too many people")],
                 "The table shows the population of a made-up city.", table(["Year", "2005", "2010", "2015", "2020", "2025"], ["Population (millions)", start, *mids, end]))


human("Life in cities", 4, words("Using a UK city you have studied, explain the challenges that people there face.", 5,
      ["names a UK city and gives a correct detail about it, such as an area or an industry it lost", "some areas have high unemployment, because old industries closed", "there are big differences in income, health or education between areas", "houses are too expensive, or there are not enough of them",
       "traffic jams make journeys slow", "air pollution from traffic harms people's health", "old factory land (brownfield) is left empty, or is expensive to clean up", "building on the edge of the city uses up green belt or farmland", "there is a lot of rubbish to get rid of", "services such as schools or doctors are under pressure"],
      "In Liverpool, many jobs were lost when the docks declined, so some areas have had high unemployment. There are big differences between areas, and people in the poorest parts often have worse health. Some old buildings and land were left empty. Traffic causes air pollution, which is bad for people's lungs. Building new homes at the edge of the city can also use up countryside.",
      "it is busy and crowded, with no city named"))
human("Sustainable cities", 4, words("Explain how a new housing area could be designed to be sustainable.", 4,
      ["homes can be well insulated, so that less energy is used for heating", "solar panels or other renewable energy can provide power", "rainwater can be collected, or water-saving taps and toilets fitted", "it can be built on brownfield land, so that countryside is saved",
       "shops, schools or bus stops can be close by, so that people do not need cars", "parks, trees or green roofs can be included for wildlife or to soak up rain", "recycling points can be provided to cut waste", "some homes can be affordable, so that people on different incomes can live there", "building materials can be recycled or come from nearby"],
      "The homes could have thick insulation, so they need less heating. Solar panels on the roofs would provide clean electricity. Rainwater could be collected to flush toilets. If shops, schools and bus stops were close by, people would not need to drive as much.",
      "make it eco-friendly"))
human("Measuring development", 4,
      words("Describe how life expectancy changes as income rises.", 2,
            ["there is a positive correlation, or life expectancy goes up as income goes up", "uses figures from the graph, such as 56 years at $1,000 and 82 years at $40,000", "life expectancy rises quickly at first, then levels off as countries get richer", "one country does not fit the pattern, at $15,000 and 60 years"],
            "It is a positive correlation, because countries with higher incomes have longer life expectancy. It rises fast at first but then levels off after about $20,000.", "the dots go up"),
      words("Suggest why life expectancy is usually higher in richer countries.", 2,
            ["they have more doctors, hospitals or medicines", "more people have clean water and proper sewers", "people can afford enough healthy food", "people have better education about health", "homes or jobs are safer"],
            "Richer countries can afford more hospitals and doctors. Almost everyone also has clean water, so fewer people catch diseases.", "they have more money"),
      stem="The scatter graph shows ten made-up countries. Income means GNI per person, in thousands of dollars.",
      picture=scatter(("Income ($1,000s)", 50, 10), ("Life expectancy (years)", 100, 20), [(1, 56), (2, 60), (4, 65), (7, 69), (12, 73), (15, 60), (20, 78), (28, 80), (40, 82), (47, 83)],
                      "A scatter graph of income in thousands of dollars (across) and life expectancy in years (up). The points go up quickly and then level off: (1, 56), (2, 60), (4, 65), (7, 69), (12, 73), (20, 78), (28, 80), (40, 82), (47, 83). One more point is at (15, 60)."))
human("Closing the development gap", 4, words("Explain the advantages and disadvantages for a poorer country when a large foreign company (TNC) opens factories there.", 5,
      ["it creates jobs for local people, or pays regular wages", "workers learn new skills or how to use new technology", "the country gets more tax, or earns money from exports", "roads, ports or power supplies may be improved", "local businesses can sell to the company or its workers",
       "wages may be low, or hours long and conditions poor", "most of the profit goes back to the company's home country", "it may cause pollution or use up local resources", "the company could close or move away, so jobs are not secure", "the best-paid jobs may go to people from other countries"],
      "A foreign company creates jobs, so local people have a regular wage. Workers can learn new skills, and the government gets more tax. However, wages may be very low and the hours long. Most of the profits leave the country and go to the company's home. Factories can also cause pollution in local rivers.",
      "it is good and bad"))
human("UK economy", 4, words("Explain why many science and business parks in the UK are built on the edges of towns and cities.", 4,
      ["land is cheaper than in the city centre", "there is more space for large buildings, car parks or future growth", "they are close to main roads, so workers and goods can get there easily", "they can be near an airport or railway station", "they can be close to a university, for research or skilled graduates",
       "there is less traffic than in the centre", "pleasant, green surroundings help to attract workers", "similar companies are close by, so they can share ideas or services", "workers can live in homes nearby"],
      "Land is cheaper at the edge of a city than in the centre. There is also plenty of space for car parks and for new buildings later on. They are usually near motorways, so workers can drive there easily. Many are close to a university, which helps companies to find skilled workers.",
      "there is nothing else there"))
human("Food and water", 4, words("Explain the effects that not having enough clean water can have on people and countries.", 4,
      ["people catch diseases such as cholera from dirty water", "people, often women and children, spend hours fetching water", "children miss school because they are ill or collecting water", "crops fail or animals die, so there is less food", "factories cannot make as much, so the country earns less",
       "people or countries may argue or fight over water", "people are too ill or tired to work, so they earn less", "people may have to move to another area", "food prices go up, or more food has to be bought from abroad"],
      "People may drink dirty water and catch diseases such as cholera. Children sometimes miss school because they have to walk a long way to fetch water. Crops can fail without irrigation, so there is less to eat. Countries that share a river may also argue about how much water each one can take.",
      "people get thirsty"))


@ask("Human", "Energy", 4, "human")
def solar_payback(r):
    save = r.choice([400, 500, 600, 800])
    years = r.choice([8, 9, 11, 12])
    return whole([number("How many years will it take for the savings to equal the cost of the panels?", years, f"{save * years:,} ÷ {save}, or keeps adding £{save}", unit="years", check=f"{save * years}/{save}"),
                  words("Explain why it could still be a good idea to buy the panels, even though they are expensive.", 3,
                        ["after that time they save money, because panels can last 20 years or more", "they do not give off carbon dioxide when making electricity, so they help to limit climate change", "sunlight is renewable, so it won't run out",
                         "the building is less affected if energy prices go up", "extra electricity can be sold or shared", "they set a good example, or teach people about sustainable energy"],
                        "Panels can last for more than 20 years, so they save money after they have paid for themselves. They make electricity without giving off carbon dioxide. The building would also be less affected if energy prices went up.", "they are good for the planet")],
                 "A community centre is thinking about buying solar panels.", table(["Cost of the panels", "Money saved each year"], [f"£{save * years:,}", f"£{save}"]))


human("Fieldwork skills", 4, words("Explain the weaknesses in how Omar collected his data.", 4,
      ["he only asked ten people, which is too few to stand for the whole town", "he only asked his friends, so it is biased or not a random sample", "his friends are probably a similar age, so other age groups are missing", "he asked at only one time, so other people are missed, such as those at work on a Monday morning",
       "the question leads people to a certain answer (leading question)", "it is a closed question, so he does not find out people's reasons", "he only asked in one place"],
      "He only asked ten people, which isn't enough to show what the whole town thinks. They were all his friends, so the sample is biased. They are probably the same age as him, so older people are left out. His question also pushes people to agree, because it says that the high street is boring.",
      "he did it wrong"),
      stem="Omar wanted to find out what people in his town think of the high street. At 10 am on one Monday in the holidays, he asked ten of his friends outside a cafe: \"Do you agree that the high street is boring?\"")

# ---------------------------------------------------------------- level 5

human("Urban growth", 5, words("'The growth of cities in poorer or newly emerging countries brings more problems than opportunities.' Discuss this statement, using an example you have studied.", 6,
      ["growing cities offer more jobs, in factories, services or informal work", "people can get better schools or health care than in the countryside", "companies and trade are attracted, which helps the whole country to develop", "many people live in squatter settlements with poor housing",
       "water, sewers or electricity cannot keep up with growth", "traffic and factories cause air or water pollution", "many people work in the informal sector, with low pay and no protection", "crime or big differences between rich and poor can be a problem", "uses correct details from a real city to support a point",
       "gives a clear overall view on the statement, such as that good planning can turn problems into opportunities, with a reason"],
      "Growing cities have many problems. In Lagos in Nigeria, large numbers of people live in squatter settlements such as Makoko, where homes are crowded and many have no clean water. Traffic jams are very bad and cause pollution. A lot of people work in informal jobs with low pay. However, there are opportunities as well. There are more jobs in Lagos than in the countryside, and more schools and hospitals. Overall I disagree, because people keep moving there for a better life, and the problems can be reduced if the city is planned well.",
      "cities are bad because they are crowded"))


@ask("Human", "Life in cities", 5, "human")
def area_scores(r):
    names = ["Noise", "Litter", "Green space", "Buildings", "Safety"]
    while True:
        a, b = [r.randint(1, 5) for _ in names], [r.randint(5, 9) for _ in names]
        gap = sum(b) - sum(a)
        if gap >= 13 and sum(a) != sum(b):
            break
    show = lambda n: f"{n / 5:.1f}".removesuffix(".0")
    return whole([number("How much higher is the mean score for Area B than for Area A?", show(gap), f"{sum(a)} ÷ 5 = {show(sum(a))}, or a total of {sum(a)} for Area A", f"{sum(b)} ÷ 5 = {show(sum(b))}, or a total of {sum(b)} for Area B", check=f"({sum(b)}-{sum(a)})/5"),
                  words("Explain why these scores may not give a true picture of the two areas.", 2,
                        ["the scores are one person's opinion, or someone else might give different scores", "it was done at one time or on one day, so things such as noise or litter could change", "it only covers part of each area, or one street", "it leaves out things such as jobs, house prices or health",
                         "all five things count the same, though some may matter more to people"],
                        "The scores are only one person's opinion, so somebody else might give different marks. It was also done on just one day, and the amount of litter or noise can change.", "the scores could be wrong")],
                 f"{r.choice(PEOPLE)} did an environmental quality survey in one street in each of two parts of a city, on one afternoon. Each thing was given a score from 1 (very poor) to 10 (excellent).",
                 table(["", "Area A", "Area B"], *[[n, x, y] for n, x, y in zip(names, a, b)]))


human("Sustainable cities", 5, words("Assess how successful one scheme has been in improving a city or making it more sustainable, using an example you have studied.", 6,
      ["names a real scheme or city and says what was done", "explains why the scheme was needed, such as derelict land, traffic, pollution or poor housing", "gives a success for the environment, such as cleaner air, less traffic, less waste or more green space", "gives a social success, such as better homes, transport, safety or places to go",
       "gives an economic success, such as new jobs, businesses or visitors", "uses a correct figure, place name or other detail as evidence of its effects", "gives a problem or limit, such as high cost or not enough affordable homes", "says that some groups gained less than others, such as local people who were moved or priced out",
       "gives a clear overall view on how successful it was, with a reason"],
      "In east London, the area around Stratford was improved for the 2012 Olympics. It was needed because much of the land was polluted or derelict. The land was cleaned up and turned into the Queen Elizabeth Olympic Park, so there is now more green space. The athletes' village became homes, and new transport links and shops brought jobs. However, some businesses and residents had to move out, and many local people can't afford the new homes. Overall I think it was mostly successful, because the area is much cleaner and better connected, but it helped newcomers more than some of the original community.",
      "a description of a city with nothing about whether the scheme worked"))
human("Measuring development", 5,
      words("Compare the two countries, and say which one is more developed. Use the figures in the table.", 3,
            ["says that Country Y is more developed overall", "compares health, such as 77 years of life expectancy against 61, or fewer babies dying, 8 against 58", "compares education, such as 96% literacy against 64%", "compares jobs, such as 12% working in farming against 61%",
             "points out that Country X has the higher income per person, so income does not match the other measures"],
            "Country Y is more developed. People live to 77 on average, compared with 61 in Country X, and 96% of adults can read and write but only 64% can in Country X. Country X has a higher income, but this doesn't seem to reach most people.", "Country X, because it has more money"),
      words("Explain why it is better to use several measures of development than to use just one.", 2,
            ["one measure can be misleading, or can hide problems in other areas", "averages hide differences between rich and poor people, or between regions", "development is about health, education and quality of life as well as money", "data for one measure may be out of date, wrong or missing"],
            "Development isn't only about money, because health and education matter too. Averages such as income per person can also hide the gap between rich and poor people.", "it is more accurate"),
      stem="The table shows data for two made-up countries.",
      picture=table(["", "Country X", "Country Y"], ["Income per person", "$14,000", "$11,000"], ["Life expectancy (years)", "61", "77"], ["Adults who can read and write", "64%", "96%"], ["Babies who die (per 1,000 born)", "58", "8"], ["Workers in farming", "61%", "12%"]))
human("Closing the development gap", 5, words("'Aid is the best way to help poorer countries to develop.' Discuss this statement.", 6,
      ["emergency aid saves lives after a disaster or war", "long-term aid can pay for things such as schools, wells, health care or training", "small projects that use local skills and simple tools (appropriate technology) can keep working after the donors leave", "aid may not reach the people who need it, because of corruption or poor planning",
       "a country can come to depend on aid", "some aid must be spent on goods from the donor country, or has to be paid back as a loan", "trade or fair trade gives people an income of their own, so it may last longer", "cancelling debts frees up money for services such as schools", "industry, foreign companies or tourism can create jobs",
       "gives a clear overall view on whether aid is best, with a reason"],
      "Aid can be very useful. After an earthquake, emergency aid gives people food and shelter, so it saves lives. Long-term aid can build wells and train teachers, which helps for many years. However, some aid is lost through corruption, and a country might start to depend on it. Other methods may work better in the long run. Fair trade lets farmers earn their own money, and tourism creates jobs. Overall I only partly agree, because aid is best in an emergency, but trade and jobs help a country to support itself.",
      "aid is good because it helps people"))
human("UK economy", 5, words("'Changes in the UK economy since the 1970s have been good for everyone.' Discuss this statement.", 6,
      ["many new jobs have been created in services, such as finance, health, IT or tourism", "science, technology or research has grown, with well-paid jobs", "less heavy industry has meant cleaner air or rivers in many places", "trade with other countries gives people more choice or cheaper goods",
       "many people lost their jobs when mines, shipyards or factories closed", "some areas, such as parts of the north of England or South Wales, were hit hardest, while London and the south east grew", "some new jobs are low paid, part time or not secure", "older workers did not always have the skills for the new jobs",
       "some town centres or villages declined, as shops closed or young people moved away", "gives a clear overall view on the statement, such as who has gained and who has lost, with a reason"],
      "The changes have been good for many people. There are lots of new jobs in finance, health care and technology, and some of these are very well paid. Fewer factories and coal fires also means cleaner air in many cities. However, not everyone gained. Thousands of miners and steel workers lost their jobs, and places in the north of England and South Wales were hit the hardest. Some of the new jobs there were low paid. Older workers also didn't have the right skills. Overall I disagree, because London and the south east have done much better than places that relied on one industry.",
      "the economy has changed a lot"))
human("Food and water", 5, words("Evaluate one large scheme that was built to increase the supply of food or water, using an example you have studied.", 5,
      ["names a real scheme and says what it does, such as a dam, a water transfer or an irrigation project", "explains why it was needed, such as low rainfall or a growing population", "gives a benefit for farming or food, such as more crops or a longer growing season", "gives a benefit for people, such as a safer water supply, jobs or electricity",
       "gives a problem for people, such as villages being moved, high costs or some people missing out", "gives a problem for the environment, such as harm to wildlife, less water in rivers or salty soil", "gives a clear overall view on whether the benefits are greater than the problems, with a reason"],
      "The South-North Water Transfer Project in China moves water from the wetter south to the dry north. It was needed because the north has many people and farms but not enough water. It gives cities such as Beijing a more reliable supply. However, it cost a huge amount of money, and hundreds of thousands of people had to move to make way for it. Taking water from southern rivers can also harm wildlife. Overall I think the benefits are greater because so many people rely on it, but saving water should be tried as well.",
      "a description of the scheme with no benefits or problems"))
human("Energy", 5, words("'The UK should stop using fossil fuels and use only renewable energy.' Discuss this statement.", 6,
      ["burning fossil fuels gives off carbon dioxide, which adds to climate change", "burning fossil fuels causes air pollution that harms health", "fossil fuels will run out one day, but renewable energy will not", "using UK wind or sunshine means relying less on fuel from other countries, or less risk from price rises",
       "wind and solar depend on the weather, so back-up or storage is needed", "building wind farms, solar farms or new power lines costs a lot at first", "some people object to renewable energy schemes, because of the view, noise or effects on wildlife", "the change would create new jobs, but people in oil and gas could lose theirs",
       "many homes and vehicles still use gas, petrol or diesel, so changing takes a long time", "gives a clear overall view on the statement, such as a gradual change or a mix with nuclear power, with a reason"],
      "Burning coal, oil and gas gives off carbon dioxide, which adds to climate change. Fossil fuels will also run out one day, but wind and sunshine will not. The UK is windy, so it could rely less on fuel from abroad. However, turbines make no electricity when it isn't windy, so there has to be a back-up. Most homes still use gas for heating, so changing everything would take many years and cost a lot. Overall I agree with moving to renewable energy, but it should be done step by step so that there is always enough power.",
      "renewables are better for the planet, with no reasons"))
human("Fieldwork skills", 5,
      words("Describe what the scatter graph shows about pedestrians and distance from the town centre.", 2,
            ["there is a negative correlation, or fewer people are counted further from the centre", "uses figures from the graph, such as 92 people at 0 m and 8 at 800 m", "one point, at 600 m with 60 people, does not fit the pattern (anomaly)"],
            "There is a negative correlation, so the number of people falls as you move away from the centre. However, the count of 60 at 600 metres does not fit.", "the dots go down"),
      words("The student concluded, 'The town centre is always the busiest part of town.' Explain how far this data supports that conclusion.", 3,
            ["the data does support it partly, because the highest count was at the centre", "it was collected on one day or at one time, so 'always' cannot be proved", "one place further out was busy too, perhaps because of a station, school or supermarket", "it only follows one road or one direction from the centre, so other parts of the town are not covered",
             "only pedestrians were counted, so places with many cars or people indoors may be missed", "each place was counted once, so the counts should be repeated to be reliable"],
            "It supports it partly, because the highest count was in the centre. However, the student only counted at one time on one day, so they can't say 'always'. They also only went along one road, and one place 600 metres away was quite busy, so other parts of the town might be busy too.", "the conclusion is right"),
      stem="A student counted pedestrians for five minutes at nine places along one road, starting in a town centre. All of the counts were done once, on one Saturday morning.",
      picture=scatter(("Distance from centre (m)", 1000, 200), ("Pedestrians in 5 minutes", 100, 20), [(0, 92), (100, 81), (200, 66), (300, 55), (400, 41), (500, 30), (600, 60), (700, 14), (800, 8)],
                      "A scatter graph of distance from the town centre in metres (across) and pedestrians counted in five minutes (up). The points go down from left to right: (0, 92), (100, 81), (200, 66), (300, 55), (400, 41), (500, 30), (700, 14), (800, 8). One more point is at (600, 60)."))
