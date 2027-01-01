"""Weimar and Nazi Germany, 1918 to 1939: everything its practice papers can use."""
from subjects.history_bank import Topic

T = Topic()

WEIMAR = "The Weimar Republic, 1918 to 1929"
RISE = "Hitler's rise to power, 1919 to 1933"
CONTROL = "Nazi control and dictatorship, 1933 to 1939"
LIFE = "Life in Nazi Germany, 1933 to 1939"


# ---------------------------------------------------------------- two things you can infer (4)

T.infer(WEIMAR, "how people in the Ruhr felt about the occupation of 1923",
    ("From the diary of a miner's wife in Essen, in the Ruhr, February 1923.", """
French soldiers stood at the pit gate again this morning. Not one of our men went in. Karl says he would sooner eat turnips
until summer than dig a single lump of coal for them. The baker would not serve two of the soldiers and the whole queue clapped
him. But at night it is different. Our neighbour was taken away on Tuesday for hiding the keys to the railway yard, and his
children cry through the wall. I keep the shutters closed and tell my boys not to shout in the street."""),
    [("people were united against the French", "the whole queue clapped the baker for not serving the soldiers"),
     ("workers were determined to resist, even if it cost them", "Karl would sooner eat turnips until summer than dig coal for the French"),
     ("people were frightened of the soldiers", "she keeps the shutters closed and tells her boys not to shout in the street"),
     ("resisting the French could be dangerous", "the neighbour was taken away for hiding the keys to the railway yard"),
     ("the occupation made family life harder", "the neighbour's children cry through the wall")],
    """1. What I can infer: People in the Ruhr were united against the French soldiers.
Details in the source that tell me this: The baker would not serve two of the soldiers and "the whole queue clapped him".
2. What I can infer: People were also scared of what the soldiers might do to them.
Details in the source that tell me this: She keeps "the shutters closed" and tells her boys not to shout in the street, after a neighbour was taken away.""")

T.infer(WEIMAR, "life in Berlin in the 1920s",
    ("From a letter by a young office worker in Berlin to her parents in a country village, 1927.", """
You ask if I am eating properly. I am, Mother, and I pay for it out of my own wages! On Saturday the girls from the typing room
went to the cinema, a picture palace with room for more than a thousand, and then to a cafe where an American band played jazz
until two in the morning. I have had my hair cut short, so please warn Father. He would not like the cabaret, where they make
jokes about the President himself and nobody is arrested. Last week the pastor here preached that Berlin is a wicked city.
The church was half empty."""),
    [("some young women had more independence", "she pays for her food out of her own wages, or has cut her hair short"),
     ("there was plenty of exciting entertainment", "she went to a huge cinema and then a cafe with a jazz band until two in the morning"),
     ("people were free to criticise those in power", "the cabaret makes jokes about the President and nobody is arrested"),
     ("some people disapproved of the new way of life", "the pastor preached that Berlin is a wicked city, or she has to warn her father about her hair"),
     ("American culture was popular", "an American band was playing jazz at the cafe"),
     ("the church had less influence over people in the city", "the church was half empty")],
    """1. What I can infer: Some young women in Berlin had become more independent.
Details in the source that tell me this: She pays for her food "out of my own wages" and has chosen to have her hair cut short.
2. What I can infer: Not everybody approved of the new way of life in Berlin.
Details in the source that tell me this: The pastor preached that Berlin is "a wicked city", and she knows her father would not like the cabaret.""")

T.infer(RISE, "Nazi Party meetings in the early 1920s",
    ("From the memoir of a Munich shopkeeper, written in 1951, remembering a Nazi meeting in 1922.", """
I went because my cousin had a spare ticket and the beer hall was warm. Men in armbands stood along every wall, and when a
student called out a question they threw him down the steps before he had finished it. Then Hitler came in, very late. He began
so quietly that we all leaned forward. By the end he was shouting about the traitors who had signed the peace treaty, and old
soldiers near me were standing on the tables with tears on their faces. My cousin joined the party that same night. I walked
home and felt uneasy."""),
    [("Hitler was a skilled speaker who could stir up a crowd", "he began quietly so people leaned forward, and by the end old soldiers stood on the tables in tears"),
     ("the Nazis used violence to silence people who disagreed", "the student who called out a question was thrown down the steps"),
     ("the meetings helped the party to gain members", "the cousin joined the party that same night"),
     ("the Nazis used anger about the Treaty of Versailles to win support", "Hitler shouted about the traitors who had signed the peace treaty"),
     ("the meetings were carefully organised", "men in armbands stood along every wall, or Hitler came in late and built up his speech"),
     ("not everybody was won over", "the shopkeeper walked home and felt uneasy")],
    """1. What I can infer: Hitler was a very powerful speaker who could move a crowd.
Details in the source that tell me this: By the end of his speech old soldiers were "standing on the tables with tears on their faces".
2. What I can infer: The Nazis were ready to use violence against people who challenged them.
Details in the source that tell me this: When a student called out a question, the men in armbands "threw him down the steps before he had finished it".""")

T.infer(RISE, "the effects of unemployment in Germany in the early 1930s",
    ("From a report by a welfare visitor in Hamburg, January 1932.", """
The family has two rooms for six people. Herr B., a skilled shipyard worker, has had no work for nineteen months. He told me he
still gets up at five each day and walks to the docks, because he cannot bear to be seen at home by the neighbours. The
wedding china and the children's winter coats have been sold. Supper was potatoes and salt. The eldest son, aged eighteen, has
never had a job. He no longer looks for one, and spends his days at a party hall where, he says, they give him soup and
somebody to blame."""),
    [("unemployment made families very poor", "they had sold the wedding china and the children's coats, or supper was only potatoes and salt"),
     ("unemployed people felt ashamed", "he walks to the docks every day because he cannot bear to be seen at home by the neighbours"),
     ("even skilled workers could not find jobs", "a skilled shipyard worker had been out of work for nineteen months"),
     ("unemployment helped extreme political parties to gain support", "the son spends his days at a party hall where they give him soup and somebody to blame"),
     ("young people had lost hope", "the eldest son has never had a job and no longer looks for one"),
     ("families lived in overcrowded homes", "there were two rooms for six people")],
    """1. What I can infer: Unemployment made people feel ashamed as well as poor.
Details in the source that tell me this: Herr B. still walks to the docks every day because "he cannot bear to be seen at home by the neighbours".
2. What I can infer: Unemployment pushed some young people towards political parties.
Details in the source that tell me this: The eldest son spends his days at a party hall where they give him "soup and somebody to blame".""")

T.infer(CONTROL, "how the Nazi police state affected ordinary people",
    ("From an interview in 1978 with a man who worked as a railway clerk in Cologne in the 1930s.", """
There were five of us in the office, and we had always joked together. Then in 1935 Herr Lang made a remark about Goering's
medals. Two men in long coats came for him the next morning. He was away for seven weeks, and when he came back he had lost
several teeth and would not say where he had been. Nobody ever found out which of us had reported him. After that we
talked about the weather. At home my wife put a cushion over the telephone, and we stopped asking my brother-in-law to
supper."""),
    [("people were punished for very small things", "Herr Lang was taken away for a remark about Goering's medals"),
     ("people stopped trusting each other", "nobody knew which of them had reported him, or they stopped inviting the brother-in-law"),
     ("the police used violence", "Herr Lang had lost several teeth when he came back"),
     ("people became careful about what they said", "after that they only talked about the weather"),
     ("people feared being listened to even at home", "his wife put a cushion over the telephone"),
     ("ordinary people helped the police by informing on others", "one of the people in the office must have reported Herr Lang")],
    """1. What I can infer: Ordinary people stopped trusting each other.
Details in the source that tell me this: "Nobody ever found out which of us had reported him", and the family stopped asking the brother-in-law to supper.
2. What I can infer: The police used violence and fear to keep people quiet.
Details in the source that tell me this: Herr Lang came back after seven weeks having "lost several teeth and would not say where he had been".""")

T.infer(LIFE, "how Jewish children were treated in German schools after 1933",
    ("From the memoir of a Jewish woman who went to school in Leipzig in the 1930s, written in 1986.", """
Until I was nine I sat next to Ilse, and we shared everything. In the autumn term of 1934 our new teacher moved me to a bench at the
back, by myself, and told the class it was healthier that way. He read aloud from a book that said people like us could not
be trusted. I had come top in arithmetic, but he would not read out my mark. At break nobody would hold the other end of my skipping
rope. Ilse once pushed an apple into my coat pocket when she thought no one could see. My father had won a medal for Germany in
the war. He could not explain it to me."""),
    [("teachers took part in treating Jewish children unfairly", "the teacher moved her to a bench at the back by herself"),
     ("lessons were used to teach hatred of Jewish people", "the teacher read from a book that said they could not be trusted"),
     ("Jewish children were left lonely and cut off", "nobody would hold the other end of her skipping rope"),
     ("the success of Jewish children was ignored", "she came top in arithmetic but he would not read out her mark"),
     ("some children still felt sympathy but were afraid to show it", "Ilse pushed an apple into her pocket when she thought no one could see"),
     ("Jewish families were shocked because they saw themselves as loyal Germans", "her father had won a medal for Germany and could not explain it")],
    """1. What I can infer: Teachers helped to turn classes against Jewish children.
Details in the source that tell me this: The teacher moved her to a bench at the back "by myself" and read from a book saying Jewish people could not be trusted.
2. What I can infer: Some children still cared about Jewish friends but were scared to show it.
Details in the source that tell me this: Ilse pushed an apple into her pocket "when she thought no one could see".""")


# ---------------------------------------------------------------- explain why (12)

T.explain(WEIMAR, "Explain why the Weimar Republic faced violent opposition in the years 1919 to 1923.",
    ("The Spartacists", "The Kapp Putsch"),
    ["Communists such as the Spartacists wanted a revolution like Russia's, with workers' councils in charge, so they rose up against the government in Berlin in January 1919",
     "right-wing groups hated democracy and wanted a strong leader or the Kaiser back, so they tried to overthrow the Republic or murdered its politicians",
     "many Germans were furious that the government had signed the Treaty of Versailles, so nationalists called its politicians traitors and wanted to bring them down",
     "the government tried to cut the army and disband the Freikorps, so angry Freikorps men marched on Berlin in the Kapp Putsch of March 1920",
     "many people believed the 'stab in the back' myth, that politicians had betrayed the army in 1918, so they saw attacks on the Republic as patriotic",
     "the crisis of 1923, with the Ruhr occupied and money losing its value, made the government look weak, so extremists such as Hitler thought they could seize power",
     "many judges felt sympathy for the right and gave light sentences, so right-wing extremists were not put off using violence"],
    """One reason was that Communists did not think the new Republic went far enough. The Spartacists, led by Rosa Luxemburg and Karl Liebknecht, wanted a revolution like the one in Russia in 1917, with power going to workers' councils. They did not trust Ebert's government to change Germany, so in January 1919 they tried to take over Berlin. This meant the Republic faced an armed revolt in its first few months.

A second reason was anger among the Freikorps. These were former soldiers that the government had used against the Spartacists. However, the Treaty of Versailles limited the army to 100,000 men, so in 1920 the government tried to disband Freikorps units. The men felt betrayed and had weapons, so in March 1920 around 5,000 of them marched into Berlin in the Kapp Putsch. It was only stopped when workers went on strike. So the government's own decision had turned armed men against it.

A third reason was the Treaty of Versailles itself. Germany had to accept the blame for the war, lose land and pay reparations. Nationalists called the politicians who agreed to this the 'November Criminals' and believed they had stabbed the army in the back. Because of this, some extremists thought that killing them was patriotic. Matthias Erzberger, who signed the armistice, was murdered in 1921, and the foreign minister, Walther Rathenau, was murdered in 1922. The hatred caused by the treaty therefore led directly to violence against the Republic.""")

T.explain(WEIMAR, "Explain why most Germans hated the Treaty of Versailles of 1919.",
    ("Reparations", "The War Guilt Clause"),
    ["Article 231 made Germany accept the blame for the war, which Germans thought was unfair and humiliating because they believed other countries were also to blame",
     "Germany had to pay reparations, set at 6.6 billion pounds in 1921, which people feared would ruin the economy and keep them poor",
     "Germany lost about 13 per cent of its land in Europe, such as Alsace-Lorraine, so many Germans ended up living under foreign rule and industry lost coal and iron",
     "the army was cut to 100,000 men, with no air force or submarines, so Germans felt humiliated and unable to defend themselves",
     "Germany was not allowed to take part in the talks and had to sign or face invasion, so Germans called it a 'diktat', or dictated peace",
     "many Germans did not believe their army had really been beaten, so such a harsh treaty came as a shock and seemed like a betrayal",
     "Germans had expected a fair peace based on President Wilson's Fourteen Points, so they felt tricked when the terms were so harsh"],
    """One reason was the War Guilt Clause. Article 231 of the treaty said that Germany had to accept the blame for starting the war and for the damage it had caused. Most Germans thought this was a lie, because they believed they had been defending themselves and that other countries were to blame too. It made them feel humiliated as a nation, so they hated the treaty from the start.

Another reason was reparations. Because Germany had accepted the blame, it had to pay for the damage. In 1921 the figure was set at 6.6 billion pounds, to be paid over many years. Germany was already short of money after the war, and people were hungry. They felt that ordinary families and even their children would be punished for a war they had not chosen, which made them bitter towards the Allies.

A third reason was the way the treaty was made. Germany was not invited to the talks in Paris. When the German government complained about the terms, it was told to sign or the war would start again. Germans therefore called it a 'diktat', a peace that was forced on them. This was even harder to accept because Germany had not been invaded when the armistice was signed in November 1918, so many people did not believe the army had been beaten. They thought they were being treated like a conquered country, and so they blamed both the Allies and the politicians who signed.""")

T.explain(WEIMAR, "Explain why the lives of many German women changed in the years 1918 to 1929.",
    ("The right to vote", "New jobs"),
    ["the new Republic gave women the vote on the same terms as men, so they could take part in politics and be elected to the Reichstag",
     "the Weimar Constitution said that women had equal rights with men, so they had a stronger claim to fair treatment and to enter professions",
     "office and shop work grew in the cities, so more young women could earn their own money and be independent",
     "women had done men's jobs during the First World War, so more people accepted that they could work and support themselves",
     "city entertainment such as cinemas, dance halls and clubs grew, so some young women had a freer social life, going out without a chaperone",
     "fashion and advertising spread the idea of the 'new woman', so some women copied the short hair, shorter skirts and smoking that they saw",
     "about two million German men had been killed in the war, so many women stayed single or were widowed and had to support themselves"],
    """One reason was political change. When the Kaiser fell in November 1918, the new government gave women the vote, and they first used it in January 1919. Women could vote from the age of 20, just like men, and they could also stand for election. As a result, women were elected to the National Assembly and the Reichstag. The Weimar Constitution also said that men and women had the same rights. This changed women's lives because they now had a say in how the country was run.

Another reason was that there were new kinds of jobs. During the 1920s, offices and large shops in the cities needed typists, clerks and sales assistants, and many of these jobs went to young women. Earning a wage meant that some could rent their own rooms and make their own choices, instead of depending on a father or husband. So changes in the economy gave them more independence.

A third reason was the effect of the First World War. Women had worked in factories and on trams while the men were away, which showed that they could do these jobs. About two million German men never came home, so many women were widows or never married. They had to support themselves, so working became a normal part of life for them.

These changes were greatest for young women in cities such as Berlin. In the countryside many women's lives stayed much the same.""")

T.explain(RISE, "Explain why the Munich Putsch of November 1923 failed.",
    ("The Bavarian leaders", "The police"),
    ["the Bavarian leaders, such as von Kahr, only agreed to help because they were threatened, so they turned against Hitler once Ludendorff let them go",
     "the police and the army in Bavaria stayed loyal to the government, and armed police fired on the march, so the Nazis scattered and the putsch collapsed",
     "the putsch was badly planned and rushed, and the Nazis did not take control of the army barracks, so they never really controlled Munich",
     "the Nazis were still a small party known mainly in Bavaria, with only about 2,000 marchers, so they did not have enough support to take over Germany",
     "Hitler thought that the people of Munich would rise up and join him, but most did not, so the Nazis were left on their own"],
    """One reason was that Hitler relied on people who did not really support him. On 8 November 1923 he burst into a beer hall in Munich and forced the Bavarian leader, von Kahr, and the local army commander, von Lossow, to promise their support at gunpoint. Because they had only agreed under threat, they had no reason to keep their word. Ludendorff then let them leave, and they quickly turned against the putsch. This meant that Hitler lost the allies his whole plan depended on.

A second reason was that the police and the army stayed loyal to the government. Hitler had hoped that soldiers would join him, as he had the famous General Ludendorff on his side. Instead, when about 2,000 Nazis marched into the centre of Munich on 9 November, armed police blocked the way. Shots were fired, and 16 Nazis and four policemen were killed. The marchers ran away and Hitler was arrested two days later. The Nazis could not win against trained men who were ready to shoot.

A third reason was that the Nazis did not have enough support. In 1923 they were a small party known mostly in Bavaria. Hitler had been inspired by Mussolini's march on Rome in 1922, and expected crowds to join him. Most people did not, so there was never any real chance of marching on Berlin. Without the public behind them, the Nazis were easily stopped in one morning.""")

T.explain(RISE, "Explain why the Nazi Party won little support in elections in the years 1924 to 1928.",
    ("Stresemann", "Hitler in prison"),
    ["Stresemann helped the economy to recover with a new currency and American loans, so fewer people were desperate enough to vote for extremists",
     "Germany was treated better by other countries, for example by joining the League of Nations in 1926, so angry Nazi speeches about Versailles had less appeal",
     "Hitler was in prison for most of 1924 and the party was banned, so the Nazis argued among themselves and lost direction",
     "the failure of the Munich Putsch made the Nazis look like violent failures, so many voters did not take them seriously",
     "most workers stayed loyal to the Social Democrats or the Communists, so the Nazis could not win many votes in the big cities",
     "Hindenburg, a war hero, became President in 1925, so many right-wing voters felt happier with the Republic and did not need the Nazis",
     "Hitler was banned from speaking in public in many parts of Germany until 1927 or 1928, so the party could not use its best way of winning people over"],
    """The most important reason was that life in Germany got better. In 1923 Stresemann brought in a new currency, the Rentenmark, which ended hyperinflation. The Dawes Plan of 1924 then brought large American loans, which helped German businesses to build factories and give people jobs. The Nazis did best when people were angry and frightened. Now that most families had work and money that kept its value, they saw no need to vote for an extreme party.

Another reason was that the party was weak after the Munich Putsch. It was banned, and Hitler was in prison until December 1924. While he was away, leading Nazis quarrelled and the party split into groups. When he came out, he had to spend time rebuilding the party, and many parts of Germany did not allow him to speak in public. Hitler's speeches were the Nazis' best weapon, so without them it was hard to win votes.

A third reason was that other parties and leaders already had the voters that Hitler wanted. Most workers in the big cities stayed loyal to the Social Democrats or the Communists, who had strong links with them. Many right-wing voters were happier with the Republic after 1925, when Hindenburg, a hero of the First World War, was elected President. He seemed to offer order and tradition without violence. This left the Nazis with few groups to win over.

As a result, the Nazis won only 12 seats in the Reichstag in May 1928, with less than 3 per cent of the vote.""")

T.explain(RISE, "Explain why Hitler was made Chancellor in January 1933.",
    ("Von Papen", "The Reichstag elections of 1932"),
    ["the Nazis became the largest party in the Reichstag in July 1932, with 230 seats, so it was hard to form a strong government without Hitler",
     "von Papen wanted to get back into power, so he made a deal with Hitler and talked Hindenburg into making Hitler Chancellor",
     "Hindenburg and von Papen thought they could control Hitler by having only a few Nazis in the government, so making him Chancellor seemed safe",
     "von Schleicher failed to win enough support in the Reichstag as Chancellor, so Hindenburg needed somebody to replace him",
     "business leaders and landowners were afraid of the Communists, who won 100 seats in November 1932, so some of them pressed Hindenburg to choose Hitler",
     "Hitler refused to accept any job less than Chancellor, so he could not be bought off with a smaller role",
     "the Depression left millions without work and made one government after another unpopular, so leaders were looking for somebody with mass support"],
    """One reason was the success of the Nazis in elections. The Depression had put about six million people out of work by 1932, and many voters had lost faith in the other parties. In July 1932 the Nazis won 230 seats and became the largest party in the Reichstag. They fell to 196 seats in November, but they were still the largest. This meant that no Chancellor could get laws through the Reichstag easily without Nazi help, so Hitler had a strong claim to the job.

A second reason was the weakness of the Chancellors before him. Von Papen had almost no support in the Reichstag and lost his job. Von Schleicher took over in December 1932, but he failed to split the Nazis or build a majority, and he resigned in January 1933. Hindenburg could not go on ruling by decree for ever, so he needed a new Chancellor quickly.

A third reason was the deal made by von Papen. He was angry with von Schleicher and wanted to return to power. In January 1933 he met Hitler in secret and agreed that Hitler would be Chancellor with himself as Vice-Chancellor. He told Hindenburg that there would be only a few Nazis in the government, so Hitler could be controlled. Hindenburg disliked Hitler, but this persuaded him that it was safe. He therefore appointed Hitler on 30 January 1933. Hitler's votes made him powerful, but it was this deal that finally opened the door.""")

T.explain(CONTROL, "Explain why Hitler was able to become a dictator between January 1933 and August 1934.",
    ("The Reichstag Fire", "The Night of the Long Knives"),
    ["the Reichstag Fire in February 1933 was blamed on the Communists, so Hitler could persuade Hindenburg to sign a decree that ended basic rights and let him arrest opponents",
     "the Enabling Act of March 1933 let Hitler make laws without the Reichstag, so he could destroy democracy while seeming to act legally",
     "the SA and SS frightened members of the Reichstag and the public, so few people dared to vote or speak against Hitler",
     "trade unions were shut down in May 1933, so workers could not use strikes to stop him",
     "all other political parties were banned in July 1933, so there was no legal opposition left",
     "the Night of the Long Knives in June 1934 removed Rohm and other rivals, so nobody inside the party could challenge Hitler and the army was won over",
     "Hindenburg died in August 1934, so Hitler could join the jobs of President and Chancellor and make the army swear loyalty to him"],
    """One reason was the Reichstag Fire. On 27 February 1933 the parliament building burned down and a young Dutch Communist, van der Lubbe, was arrested there. Hitler said that it was the start of a Communist revolution. Hindenburg agreed to sign an emergency decree which ended freedom of speech and let the police hold people without trial. Around 4,000 Communists were arrested. This meant that one of Hitler's biggest rivals was crushed just before the election in March.

The next reason was the Enabling Act of March 1933. Communist members were kept out of the Reichstag and the SA stood around the building to frighten the others. The Act was passed by 444 votes to 94. It gave Hitler the power to make laws without the Reichstag for four years. He then used this power to shut down the trade unions in May and to ban all other parties in July. So the Act let him remove the opposition one piece at a time, and made it look legal.

Another reason was the Night of the Long Knives on 30 June 1934. Rohm, the head of the SA, had a huge force behind him, and the army saw the SA as a threat. Hitler had Rohm and many others murdered by the SS. This removed a possible rival and pleased the army's leaders. Therefore, when Hindenburg died on 2 August 1934, the army did not object to Hitler becoming Fuhrer. Instead, every soldier swore an oath of loyalty to him, and his dictatorship was complete.""")

T.explain(CONTROL, "Explain why the Nazis were able to control what Germans read, saw and heard in the years 1933 to 1939.",
    ("Goebbels", "The radio"),
    ["Goebbels was put in charge of a new propaganda ministry in 1933, so one organisation could control all the media and give out the same message",
     "cheap radios were made and sold in large numbers, so Hitler's speeches could reach people inside their own homes",
     "newspapers were told what to print and those that opposed the Nazis were closed, so people could not read other points of view",
     "artists, writers and musicians had to belong to the Reich Chamber of Culture to work, so anyone the Nazis disliked could be stopped",
     "books by Jewish and anti-Nazi writers were banned or burned, so ideas that the Nazis disliked were harder to find",
     "rallies, posters and the 1936 Olympic Games made the Nazis look strong and popular, so people were surrounded by their message",
     "people could be arrested for criticising the government, so writers and speakers were too afraid to give another view"],
    """One reason was that everything was organised from one place. In March 1933 Goebbels became the minister in charge of propaganda. His ministry told newspapers each day which stories to print and how to write them. Papers that opposed the Nazis were shut down, and Jewish people were banned from working as journalists. Because every newspaper was saying the same thing, Germans found it very hard to read any criticism of Hitler.

A second reason was the way the Nazis used radio. They took over all the radio stations and had cheap sets made, so that ordinary families could afford one. By 1939 about 70 per cent of homes had a radio, and loudspeakers were put up in streets and factories for important speeches. The cheap sets could not easily pick up foreign stations. So Hitler's voice could reach people at home and at work, while other voices were shut out.

A third reason was control over culture. From September 1933 anyone who wanted to work in art, music, theatre, film or writing had to join the Reich Chamber of Culture. Jewish people and those who disagreed with the Nazis were refused, so they could not work. In May 1933 students had also burned thousands of banned books in Berlin. This meant that the Nazis did not only spread their own ideas, but also removed other ideas. Together with the fear of being arrested, this gave them great control over what people knew.""")

T.explain(CONTROL, "Explain why there was conflict between the Nazis and the Christian Churches in the years 1933 to 1939.",
    ("The Concordat of 1933", "Pastor Niemoller"),
    ["Nazi ideas about race, war and strength went against Christian teaching about love and forgiveness, so some Christians felt they had to speak out",
     "Hitler wanted total loyalty, but Christians were loyal to God and Catholics also to the Pope, so he saw the Churches as rivals",
     "Hitler broke the Concordat he had made with the Pope in 1933, for example by attacking Catholic schools and youth groups, so Catholics felt betrayed",
     "the Nazis tried to unite the Protestant churches in a Reich Church under a Nazi bishop, so pastors who wanted independence set up the Confessing Church",
     "Pastor Niemoller and others criticised Nazi control of the Churches, so the Nazis arrested them, which made the conflict worse",
     "Pope Pius XI criticised the Nazis in a letter read out in churches in 1937, so the Nazis put more pressure on Catholics",
     "the Nazis wanted to control the young, so they closed down church youth groups and took children away from the influence of priests and pastors"],
    """One reason was that the Nazis and the Churches had very different beliefs. Christianity teaches that people should love their neighbour and that God is above every leader. The Nazis believed that some races were better than others and that Germans should give total loyalty to Hitler. Nearly all Germans were Christians, so Hitler saw the Churches as a rival for people's minds. This made conflict likely from the start.

A second reason was that Hitler broke his promises to the Catholic Church. In July 1933 he signed the Concordat with the Pope. He agreed to leave Catholic schools and youth groups alone if the Church stayed out of politics. However, the Nazis soon put pressure on Catholic schools and youth groups, and arrested some priests. Catholics felt betrayed, so in 1937 Pope Pius XI sent a letter to be read out in German churches, which criticised the Nazis. The Nazis answered with more arrests, so the conflict grew.

A third reason was the attempt to take over the Protestant churches. In 1933 the Nazis set up a Reich Church under a Nazi supporter, Ludwig Muller. Some of its members even wanted to ban the Old Testament because it was Jewish. Pastor Martin Niemoller and others refused to accept this, and set up the Confessing Church in 1934. Because it would not obey, hundreds of its pastors were arrested. Niemoller was arrested in 1937 and sent to a concentration camp. So trying to control the churches actually created opposition.""")

T.explain(LIFE, "Explain why unemployment in Germany fell in the years 1933 to 1939.",
    ("Building autobahns", "Rearmament"),
    ["the government paid for public works such as autobahns, schools and hospitals, so many unemployed men were given building jobs",
     "rearmament meant that factories needed workers to make weapons, tanks and aircraft, so many jobs were created in industry",
     "conscription was brought back in 1935, so hundreds of thousands of young men went into the armed forces and were not counted as unemployed",
     "the National Labour Service became compulsory for young men in 1935, so they were taken off the unemployment figures while they did low-paid work for six months",
     "Jewish people and many married women were forced out of their jobs and not counted as unemployed, so the official figures looked better than the truth",
     "the Four Year Plan from 1936 tried to make Germany ready for war and able to do without imports, so more workers were needed in industries such as steel and chemicals",
     "the world economy and German trade were starting to recover from the Depression, so businesses were able to take on more workers"],
    """One reason was that the government spent money on public works. The Nazi government paid for autobahns, schools, hospitals and houses to be built. Much of this work was done by hand, so it needed a lot of men. The jobs also helped other businesses, because builders needed materials and workers had wages to spend. So public works took many people off the unemployment register in the early years.

A more important reason after 1935 was getting ready for war. Hitler wanted to rebuild Germany's armed forces, although the Treaty of Versailles did not allow it. Factories were given huge orders for tanks, guns and aircraft, which created jobs in steel, coal and engineering. Conscription was brought back in March 1935, and the army grew from 100,000 men to more than a million by 1939. Young men who might have been looking for work were now soldiers, so unemployment dropped quickly.

A third reason was that the Nazis left some people out of the figures. Jewish people who were sacked from their jobs were not counted, and nor were many women who had been pushed to give up work. From 1935 young men aged 18 to 25 had to do six months in the National Labour Service, where they got food and a little pocket money, and they were not counted either. This means that part of the fall was not real.

As a result, official unemployment fell from about six million in 1933 to about 300,000 in 1939.""")

T.explain(LIFE, "Explain why life became more and more dangerous for Jewish people in Germany in the years 1933 to 1939.",
    ("The Nuremberg Laws", "Kristallnacht"),
    ["Hitler and the Nazis held racist beliefs that falsely blamed Jewish people for Germany's problems, so once they had power they used the government to attack them",
     "Nazi laws took away Jewish people's jobs and rights, such as the Nuremberg Laws of 1935 which took away their citizenship, so they had no legal protection",
     "propaganda and school lessons spread lies and hatred about Jewish people, so more Germans accepted or joined in with their persecution",
     "on Kristallnacht in November 1938 homes, shops and synagogues were attacked and thousands of Jewish men were sent to camps, so violence was now openly backed by the state",
     "the police and courts were under Nazi control, so Jewish people could not get help when they were attacked",
     "most other Germans did not protest, because they were afraid, did not care or agreed, so the Nazis felt able to go further",
     "Jewish people were forced out of business and had their property taken, especially in 1938, so many were left too poor to live safely or to leave the country"],
    """One reason was that the Nazis turned their racist beliefs into law. Hitler falsely blamed Jewish people for Germany's defeat in 1918 and for its problems since. Once in power, his government began to take away their rights. In April 1933 most Jewish people in government jobs were sacked. In September 1935 the Nuremberg Laws took away their German citizenship and banned them from marrying non-Jewish Germans. This made life more dangerous, because they no longer had the same protection from the law as other people.

A second reason was propaganda. Newspapers, posters and school textbooks told lies about Jewish people again and again. Children were taught to see their Jewish classmates as enemies. Over time this made cruelty seem normal, so some Germans joined in and many others looked the other way. Because few people protested, the Nazis learned that they could go further without being stopped.

A third reason was that violence became openly organised by the state. On 9 and 10 November 1938, after a Jewish teenager shot a German diplomat in Paris, Nazis attacked Jewish people all over Germany. About 100 were killed, hundreds of synagogues were destroyed, and up to 30,000 men were sent to concentration camps. The police were told not to step in, and the Jewish community was fined one billion marks. After Kristallnacht it was clear that Jewish people were not safe even in their own homes. Many tried desperately to leave, but it was hard to find countries that would take them.""")

T.explain(LIFE, "Explain why the Nazis persecuted groups such as Roma people, disabled people and gay men in the years 1933 to 1939.",
    ("False ideas about race", "The sterilisation law of 1933"),
    ["the Nazis falsely believed that 'Aryans' were a master race, so they treated groups such as Roma people as inferior and a threat to it",
     "the Nazis believed in eugenics, the idea of controlling who could have children, so they forced many disabled people to be sterilised after a law of 1933",
     "the Nazis wanted more German babies and strict family roles, so they arrested gay men, who did not fit their idea of family life",
     "the Nazis wanted everybody to work and serve the nation, so people they called 'workshy' or 'asocial', such as homeless people, were sent to camps",
     "propaganda claimed that disabled people were a burden that cost healthy Germans money, so cruelty towards them was made to seem reasonable",
     "the police and the SS had the power to arrest people without a trial, so the Nazis could persecute these groups with little to stop them",
     "there was already prejudice against some of these groups, so the Nazis could go further without much protest"],
    """One reason was the Nazis' false ideas about race. They claimed that 'Aryan' Germans were a master race and that other groups were inferior. Roma people were a small minority, but the Nazis said that they threatened the purity of German blood. Because of this, Roma people were banned from marrying 'Aryans', and from 1936 many were forced into special camps. In 1938 they were ordered to be put on a register. So a belief with no truth in it was used to take away their freedom.

A second reason was eugenics. The Nazis wanted Germany to be a nation of strong, healthy people, and thought the state should decide who could have children. In July 1933 they passed a law that allowed people with certain disabilities or illnesses to be sterilised against their will. Hundreds of thousands of people suffered this. Propaganda posters said that caring for disabled people cost too much, which was meant to make other Germans accept this cruelty.

A third reason was that the Nazis wanted everybody to fit one idea of family life. They wanted a higher birth rate, with men as fathers and soldiers and women as mothers. Gay men did not fit this idea, so the law against them was made much harsher in 1935 and thousands were arrested. Some were sent to concentration camps. Since the police could hold people without trial, the victims had almost no way to defend themselves. In each case, people were persecuted for who they were, not for anything they had done.""")


# ---------------------------------------------------------------- sources and interpretations (8, 4, 4, 20)

T.interpretations(WEIMAR, "the recovery of Germany in the years 1924 to 1929",
    ("From a speech by the mayor of an industrial town to its council, opening a new housing estate, September 1928.", """
Five years ago, gentlemen, we could not pay our own street sweepers. Today I hand over the keys to two hundred and forty new homes,
each with a bathroom and a small garden. The machine works has taken on six hundred men since the spring of last year, and its new American
machines run day and night. Our young people have a swimming pool and our old people have their pensions in money that keeps its
value. Foreign visitors come here to learn from us. I say to those who still grumble about the Republic: look out of the window!"""),
    ("From a letter by a farmer in northern Germany to his brother in Canada, October 1928.", """
In the papers you will read that Germany is rich again. Do not believe it. Rye fetches less every harvest, and I have borrowed from
the bank to pay what I already owed the bank. Two farms in our village were sold up this summer, and the men stood at the gate
and wept. My wife's parents lost all their savings in 1923 and have never had a mark of it back. In the city they drive motor cars
bought with American money. What happens, I ask the schoolmaster, when the Americans want it returned? He has no answer."""),
    ("From a history book for schools about Germany between the wars.", """
The years after 1924 were a time of real success for the Weimar Republic. A new currency ended the chaos of hyperinflation, and loans from
abroad helped German industry to grow past its level before the war. Workers enjoyed higher wages, and new
homes were built in great numbers. Abroad, Stresemann turned Germany from an outcast into a respected member of the League of Nations.
Voters showed their approval by turning away from extreme parties. By 1928 democracy in Germany seemed to have put down firm roots."""),
    ("From an article for history students about the Weimar Republic.", """
The so-called golden years were mostly a shiny surface. Germany's recovery was paid for with short-term American loans that could be called
back at any time. Farmers saw prices fall and sank into debt, while many middle-class families never got back the savings they
had lost in 1923. More than a million people were still out of work. Governments came and went, because no party could win a majority, and
many Germans never learned to love the Republic. It was a fragile recovery, waiting for the first shock to break it."""),
    ("the town has 240 new homes with bathrooms, and the machine works has taken on 600 men",
     "it is a speech by a mayor opening an estate, so he wants to show off his council's success and leaves out problems, though he would know the local facts",
     "American loans under the Dawes Plan of 1924 helped industry to grow, and many new homes were built with the help of public money in the later 1920s"),
    ("the farmer says that rye prices keep falling, he is in debt and two farms in the village were sold",
     "it is a private letter to his brother, so he has no reason to hide his real feelings, but he only knows about his own farming area",
     "farmers suffered from falling food prices in the later 1920s, and many savers had been ruined by hyperinflation in 1923"),
    """Source B is useful because it shows that towns and industry were recovering. The mayor says there are 240 new homes with bathrooms, and that the machine works has taken on 600 men. This fits what I know, because American loans after the Dawes Plan of 1924 helped German factories to buy modern machines, and many new homes were built. However, it is a speech at an opening ceremony. The mayor wants to praise his own council, so he leaves out anyone who was not doing well. It is more useful for showing what had been built than for showing how everyone felt.

Source C is useful because it shows who was left out. The farmer says that the price of rye keeps falling and that two farms were sold up. This is accurate, as farmers were hit by low prices and debt in the late 1920s. It is a private letter to his brother, so he is likely to be honest about his worries. But he can only speak for one village.

Together the sources are very useful, because they show that the recovery was real in industrial towns but much weaker in the countryside. Neither says anything about politics or Germany's position abroad, so they do not give the whole picture.""",
    ("Germany's recovery was real and strong", "industry grew past its level before the war and voters turned away from extreme parties",
     "the recovery was weak and only on the surface", "it was paid for with short-term American loans, and farmers sank into debt"),
    """The main difference is about how real the recovery was. Interpretation 1 thinks that it was a real success. It says that industry grew "past its level before the war" and that democracy seemed to have "put down firm roots".

Interpretation 2 thinks that the recovery was weak and could not last. It calls it "a shiny surface" and says that it was paid for with American loans "that could be called back at any time". So one sees a country that had recovered, while the other sees one that was still in danger.""",
    ["they may have used different evidence, as Source B supports Interpretation 1 with new homes and jobs, while Source C supports Interpretation 2 with debt and falling prices",
     "they focus on different groups, as Interpretation 1 looks at industry and workers while Interpretation 2 looks at farmers and the middle class",
     "they have a different emphasis, as Interpretation 1 looks at what was achieved by 1928 while Interpretation 2 looks at the weaknesses underneath"],
    """The interpretations may differ because the historians have given weight to different sources. Interpretation 1 says that "new homes were built in great numbers" and that industry grew. This is supported by Source B, where the mayor opens 240 new homes and describes 600 new jobs.

Interpretation 2 says that farmers "sank into debt". This is supported by Source C, where a farmer has to borrow from the bank to pay the bank. A historian who used evidence from industrial towns would see success, but one who used evidence from the countryside would see failure, so they reach different views.""",
    2,
    ["the recovery depended on American loans, which could be called back, so it was not built on Germany's own strength",
     "farmers did not share in the recovery, because food prices fell and many of them got into debt",
     "unemployment never went away and stayed above a million for much of the time, so many workers were still insecure",
     "governments were short-lived coalitions, because no party won a majority, so politics was still unstable",
     "many middle-class people had lost their savings in 1923 and did not get them back, so they stayed bitter towards the Republic"],
    ["the new currency, the Rentenmark and then the Reichsmark, ended hyperinflation, so people could trust their money again",
     "industry grew and passed its level before the war by 1928, so there was real growth in the economy",
     "Stresemann's work abroad, such as Locarno in 1925 and joining the League of Nations in 1926, gave Germany back its respect, so the recovery was more than money",
     "extreme parties won fewer votes in 1928 than in early 1924, with the Nazis winning only 12 seats, so most voters seemed to accept the Republic",
     "wages rose, new homes were built and unemployment insurance began in 1927, so life really did get better for many workers"],
    """Interpretation 2 says that the recovery was "fragile" and "mostly a shiny surface". I agree with it to a large extent.

Firstly, it is right that the recovery depended on loans. The Dawes Plan of 1924 brought a loan of 800 million marks, mostly from America, and many more loans followed. Interpretation 2 points out that these could be "called back at any time". This means that Germany's wealth depended on another country's economy, which was a serious weakness. Secondly, it is right that some groups did not benefit. Farmers were hit by falling food prices in the late 1920s, and many were in debt. Middle-class families who had lost their savings in 1923 were not paid back, so they stayed bitter. Thirdly, politics was not stable. No party could win a majority, so governments were coalitions that often fell apart. This made it hard for the Republic to look strong.

However, Interpretation 1 is also partly right when it says that these were years of "real success". The new currency ended hyperinflation, so people could trust their money again, and by 1928 industry was producing more than it had before the war. These things changed people's lives and were not just a surface. Abroad, Stresemann signed the Locarno Treaties in 1925 and took Germany into the League of Nations in 1926, which brought back respect. Interpretation 1 also says that voters were "turning away from extreme parties". This is supported by the election of May 1928, when the Nazis won only 12 seats.

Overall, I mostly agree with Interpretation 2. The improvements described in Interpretation 1 did happen, but they rested on American money. That is the more important point, because a recovery that depends on loans from abroad is not secure, however good it looks at the time. Germany was better off in 1928 than in 1923, but it was not strong enough to cope with a new crisis.""")

T.interpretations(RISE, "why support for the Nazis grew in the years 1929 to 1932",
    ("From the diary of an unemployed metalworker in Dortmund, July 1932.", """
Two years and a month without work. My benefit has been cut again, and the landlord has stopped saying good morning. I voted for the
Social Democrats all my life, as my father did, but what have they done? One Chancellor follows another and nothing changes except
the face on the front page. On Sunday I shall vote for Hitler. I do not care for the marching or the shouting, and I do not believe half
of what they promise. But they say work and bread, and no one else has anything left to say to me."""),
    ("From a letter by a teacher in a small town in Saxony to her sister, April 1932.", """
I must tell you about Hitler's visit! He came down from the sky in an aeroplane, as if in a film, and the whole field roared. For
weeks there had been posters on every wall and a lorry with a loudspeaker outside the church. The brownshirts stood in perfect
lines for three hours in the rain. When he spoke I felt that he was speaking only to me. Father still has his pension and we
want for nothing, but we have all joined the party. At last here is a man who knows where Germany should go."""),
    ("From a history book for schools about the rise of Hitler.", """
Without the Depression, the Nazis would have stayed a small party on the edge of politics. In 1928 they won only twelve seats. Then the Wall Street
Crash led to American loans being called back, factories closed, and by 1932 about six million Germans were out of work. Governments
argued and cut benefits while families went hungry. Desperate people turned to anyone who offered a way out. Many of those who voted for
Hitler were not convinced Nazis. They were voting against misery, and against a Republic that had failed them."""),
    ("From an article for history students about Nazi methods.", """
Hard times alone do not explain why Germans chose the Nazis rather than another party. The Nazis earned their growth through
skill. Goebbels planned campaigns using posters, films and rallies, with a different promise for each group of voters. The brownshirts
gave an impression of order and strength. Above all there was Hitler, whose speeches gave crowds hope and whose
flights from city to city made him seem everywhere at once. Plenty of people who still had jobs and savings were won over. They voted
for a leader and a dream."""),
    ("the worker has had no job for over two years, his benefit has been cut, and he will vote for Hitler because of 'work and bread'",
     "it is a private diary written just before the July 1932 election, so he is probably honest about his reasons, but he is only one worker and most unemployed workers did not vote Nazi",
     "about six million Germans were unemployed in 1932, and the Nazis won 230 seats in July 1932"),
    ("Hitler arrived by aeroplane, there were posters on every wall, and the teacher felt that he was speaking only to her",
     "it is written by an excited new member just after seeing Hitler, so it shows the effect of his visits well, but she is not a balanced judge of them",
     "Hitler really did fly between cities in the 1932 presidential election, in campaigns organised by Goebbels, and won over 13 million votes"),
    """Source B is useful because it shows how the Depression drove people to the Nazis. The worker has been without a job for more than two years and his benefit has been cut, so he will vote for Hitler because they promise "work and bread". This fits what I know, as about six million people were unemployed in 1932 and governments had cut benefits. It is a private diary, so he had no reason to lie about his motives. However, many unemployed workers voted for the Communists instead, so he may not be typical.

Source C is useful because it shows the power of Nazi campaigns. The teacher describes posters on every wall and Hitler arriving by aeroplane. This is accurate, because Hitler flew from city to city in the presidential election of 1932, when he won over 13 million votes. She has just joined the party and is excited, so she exaggerates how wonderful it was. But this makes the source useful for showing how he made people feel.

Together they are very useful for this enquiry, because they give two different reasons from two different kinds of voter. They do not show why business leaders gave money or why others feared the Communists, so they are not a complete explanation.""",
    ("the Depression was the main reason", "six million Germans were out of work by 1932 and desperate people turned to anyone who offered a way out",
     "the skill of the Nazis and Hitler was the main reason", "Goebbels planned campaigns with a different promise for each group, and Hitler's speeches gave crowds hope"),
    """The main difference is about what caused the growth in support. Interpretation 1 thinks that it was the Depression. It says that the Nazis would have "stayed a small party" without it, and that voters were "voting against misery".

Interpretation 2 thinks that the Nazis' own skill was more important. It says that they "earned their growth", with campaigns planned by Goebbels and speeches by Hitler that gave crowds hope. So the first sees people pushed by hardship, and the second sees people pulled in by the party.""",
    ["they may have used different evidence, as Source B supports Interpretation 1 with a desperate unemployed man, while Source C supports Interpretation 2 with a teacher won over by Hitler's visit",
     "they focus on different voters, as Interpretation 1 looks at the unemployed and desperate while Interpretation 2 looks at people who still had jobs and savings",
     "they have a different emphasis, as Interpretation 1 looks at conditions in Germany while Interpretation 2 looks at what the Nazis themselves did"],
    """They may differ because they are looking at different groups of voters. Interpretation 1 looks at "desperate people" who had been hit by unemployment. Source B is an example, because the worker votes for Hitler after two years without a job even though he does not believe all the promises.

Interpretation 2 looks at people "who still had jobs and savings". Source C supports this, because the teacher's family "want for nothing" but joined the party after Hitler's visit. If you study the poor, the Depression seems the main cause. If you study comfortable people, Nazi methods seem more important.""",
    1,
    ["Nazi seats rose from 12 in 1928 to 107 in 1930 and 230 in July 1932 as unemployment rose, so the timing suggests that the Depression was the cause",
     "about six million people were out of work by 1932, so many were desperate enough to try an extreme party",
     "governments could not agree on how to deal with the crisis and cut benefits, so people lost faith in democracy",
     "the middle classes feared losing their savings and businesses again, as in 1923, so they turned to the Nazis for safety",
     "the Depression also made the Communists stronger, so frightened business owners and farmers backed the Nazis as protection"],
    ["Goebbels ran modern campaigns with posters, rallies and different messages for different groups, so the Nazis won votes that other parties could have had",
     "Hitler was a powerful speaker who seemed a strong leader, so people who were not poor were also drawn to him",
     "the SA looked disciplined and broke up opponents' meetings, so the Nazis seemed strong and their rivals were weakened",
     "the Nazis used long-standing anger about the Treaty of Versailles, which was not caused by the Depression, to win over nationalists",
     "money from some rich supporters and newspapers owned by Hugenberg helped to spread the Nazi message, so they reached more voters"],
    """Interpretation 1 argues that the Nazis would have "stayed a small party" without the Depression. I agree with this to a large extent.

The strongest evidence is the timing. In May 1928, when the economy seemed healthy, the Nazis won only 12 seats. After the Wall Street Crash of October 1929 unemployment rose quickly, and the Nazis won 107 seats in 1930 and 230 in July 1932. Their support went up as conditions got worse. Interpretation 1 also says that "about six million Germans were out of work" by 1932. This is correct, and it explains why people would try an extreme party that promised work and bread. In addition, Weimar governments made things worse. Chancellor Bruning cut unemployment benefit, and the parties could not agree on what to do, so Hindenburg had to rule by decree. This destroyed many people's faith in democracy.

On the other hand, Interpretation 2 says that "hard times alone do not explain" why people chose the Nazis. This is a good point, because the Communists also gained votes. Goebbels organised rallies, posters and films that promised different things to farmers, workers and business owners, so the Nazis could win support from every class. Hitler was also an exciting speaker. In 1932 he flew around Germany and won over 13 million votes for President. The SA added to this by looking strong and breaking up their rivals' meetings.

Overall, I mostly agree with Interpretation 1. Nazi methods explain why it was the Nazis who gained the most, but Hitler had been a powerful speaker for years before 1929, and it had won him very few seats. It was the Depression that made millions of people ready to listen. The two causes worked together, but the Depression came first and was more important.""")

T.interpretations(CONTROL, "how far Germans supported or opposed the Nazi regime in the years 1933 to 1939",
    ("From a letter by a British teacher on holiday in Bavaria to a friend at home, August 1936.", """
You would hardly believe the change since I was last here in 1932. There are flags at every window, and our landlady keeps a picture of Hitler
beside the clock with fresh flowers under it. She says her two sons have work, the streets are safe and Germany is respected
again. When the soldiers marched into the Rhineland this spring, she tells me, the whole street sang. I asked if anyone here was against him.
She laughed, and then glanced at the door and said that such people were not worth talking about. Everyone we meet is cheerful."""),
    ("From a secret report by a member of the banned Social Democratic Party in Berlin, sent abroad in 1937.", """
In the factory the men raise their arms when the foreman is looking. When he is not, they mutter about wages and the price of butter. Twelve of
our leaflets were left in the washroom last month, and nobody handed them in, which tells you something. But nobody spoke of them
either. Since Paul M. was sent to the camp, men who have known each other for twenty years no longer say what they think. Do not
mistake the flags for love. My own wife hung one out because the block warden had written down our number."""),
    ("From a history book for schools about Nazi Germany.", """
Most Germans were not forced to support Hitler. They did so because he seemed to keep his promises. Unemployment almost disappeared, the
shame of Versailles was wiped away, and order returned to the streets. When German troops marched into the Rhineland in 1936,
there was real joy. Huge crowds cheered Hitler wherever he went, and many people blamed any problems on local officials,
not on him. The Gestapo was small, and depended on ordinary citizens who chose to help it. Opposition was limited to a few brave
people with little public backing."""),
    ("From an article for history students about everyday life under the Nazis.", """
The cheering crowds tell only part of the story. Germans had learned that one careless joke could lead to a camp, so they waved
flags and kept their thoughts to themselves. Beneath the surface there was plenty of discontent. Banned parties passed leaflets
from hand to hand, hundreds of pastors were arrested for defying the state, and some young people refused to join in.
Workers grumbled about low pay and long hours. What looked like support was often only silence. A regime that is truly loved
does not need secret police."""),
    ("the landlady keeps flowers under a picture of Hitler, and says that her sons have work and Germany is respected again",
     "it is by a foreign visitor on holiday, who only saw the surface and did not understand why the landlady glanced at the door, though a visitor had no need to praise Hitler",
     "unemployment fell from six million and the Rhineland was remilitarised in March 1936, which was very popular"),
    ("workers only salute when the foreman is looking, and a flag was hung out because the block warden had written down their number",
     "it was written in secret for a banned party, so it was free from Nazi censorship, but the writer wanted to believe that people were against Hitler",
     "block wardens did report on their neighbours, and opponents such as Social Democrats were sent to concentration camps"),
    """Source B is useful because it gives reasons why people supported the Nazis. The landlady says her sons have work and that Germany is "respected again". This matches what I know, as unemployment fell quickly and sending troops into the Rhineland in March 1936 was very popular. However, the writer was a visitor on holiday, so they only saw what people were willing to show a foreigner. The landlady "glanced at the door", which suggests that fear was there too, although the writer does not seem to notice.

Source C is useful because it shows what people hid. The men only salute when the foreman is looking, and the writer's wife put out a flag because of the block warden. This is supported by my knowledge that wardens reported on people in their area and that opponents were sent to camps. It was written in secret, so it was not censored. However, the writer belonged to a banned party and hoped that people were against Hitler, so they may make the discontent sound bigger than it was.

Overall, the sources are very useful together, because they show how hard it is to tell real support from pretend support. They are limited, as each only describes a few people in one place.""",
    ("most Germans really supported Hitler", "unemployment almost disappeared, there was real joy over the Rhineland, and the Gestapo depended on citizens who chose to help",
     "much of the support was only silence caused by fear", "a careless joke could lead to a camp, and hundreds of pastors were arrested for defying the state"),
    """The main difference is about whether support for the Nazis was real. Interpretation 1 says that it was. It claims that most Germans "were not forced to support Hitler", and that there was "real joy" when troops marched into the Rhineland.

Interpretation 2 says that much of it was only for show. It argues that "what looked like support was often only silence", because people knew that a careless joke could lead to a camp. So one sees a popular leader, while the other sees frightened people hiding their real thoughts.""",
    ["they may have used different evidence, as Source B supports Interpretation 1 with a cheerful landlady who admires Hitler, while Source C supports Interpretation 2 with workers who only pretend",
     "they focus on different things, as Interpretation 1 looks at what people did in public while Interpretation 2 looks at what they thought in private",
     "they have a different emphasis, as Interpretation 1 looks at the regime's successes while Interpretation 2 looks at fear and the police state"],
    """One reason is that the historians have given weight to different sources. Interpretation 1 says that people supported Hitler because he "seemed to keep his promises". Source B supports this, as the landlady is grateful that her sons have work and Germany is respected.

Interpretation 2 says that people "waved flags and kept their thoughts to themselves". Source C supports this, because the writer's wife only hung out a flag because of the block warden. A historian who uses what visitors saw in public would find support, but one who uses secret reports would find fear, so their views are different.""",
    2,
    ["the Gestapo, informers and concentration camps made people afraid to criticise, so silence does not prove that they supported Hitler",
     "banned parties such as the Social Democrats and Communists kept up secret groups and leaflets, so some opposition carried on",
     "some Church leaders, such as Pastor Niemoller and the Confessing Church, defied the Nazis, so not everybody accepted their control",
     "some young people, such as the Edelweiss Pirates, rejected the Hitler Youth, so even the young were not all won over",
     "censorship and propaganda hid discontent and showed only cheering crowds, so the regime looked more popular than it was"],
    ["unemployment fell from about six million to very low levels, so many families were truly grateful to Hitler",
     "success abroad, such as the Rhineland in 1936 and Austria in 1938, was very popular, so many Germans were proud of Hitler",
     "the Gestapo was quite small and relied on ordinary people to report others, so many Germans were willing to help the regime",
     "organised opposition was small and divided, as Communists and Social Democrats did not work together, so it never seriously threatened Hitler",
     "propaganda built up Hitler as a hero who stood above everyday problems, so many people admired him even when they complained about other Nazis"],
    """Interpretation 2 argues that "what looked like support was often only silence". I partly agree with it.

It is right that fear was important. The Gestapo could arrest people without trial and send them to camps such as Dachau. Block wardens watched their neighbours, and nobody knew who might inform on them. In these conditions people could not say what they thought, so a lack of protest does not prove support. It is also right that there was some opposition. Hundreds of pastors in the Confessing Church were arrested, and Pastor Niemoller was sent to a concentration camp. The Social Democrats and Communists went on passing round secret leaflets. Some young people, such as the Edelweiss Pirates, refused to follow the Hitler Youth. These people took great risks, which shows that not everyone had been won over.

However, Interpretation 1 says that most people supported Hitler because he "seemed to keep his promises", and there is strong evidence for this too. Unemployment fell from about six million in 1933 to about 300,000 in 1939, so many families felt better off. Hitler's success in taking back the Rhineland in 1936 and joining Austria to Germany in 1938 made people proud. Interpretation 1 also points out that the Gestapo "was small". It had only about 15,000 officers for the whole country, so it needed ordinary Germans to report others, and many did. This suggests that the regime had real help from the public.

Overall, I agree with Interpretation 2 only to some extent. It is right that fear hid a lot of discontent, and that we cannot trust the cheering crowds completely. But most grumbling was about wages and prices, and it was not the same as wanting to remove Hitler. Jobs and success abroad seem to have won the real support of many Germans, while fear kept the rest quiet, so both views are needed to explain why there was so little resistance.""")

T.interpretations(LIFE, "the impact of Nazi policies on women in the years 1933 to 1939",
    ("From the memoir of a woman who had been a doctor in Frankfurt, written in 1962.", """
I had worked at the hospital for six years when the letter came in 1934. Because my husband was also earning, my post was to go to a man.
The director shook my hand and told me I would be happier at home. There was a young nurse who was getting married, and she gave up her job that
same month so that she could have the marriage loan. At the mothers' meeting, which I was told I ought to attend, they
taught us to make soup from leftovers. I had delivered more than a thousand babies. Now I was told that my duty was to have four."""),
    ("From a report by a factory inspector in Saxony to the local labour office, March 1938.", """
The mill now employs 410 women, which is 130 more than in 1934. The manager says that he cannot find men at any price, since they
have gone to the army or to the armaments works, where the pay is better. Most of the women are married. Asked whether they
would prefer to stay at home, they laughed and said that the rent must be paid. Leaflets on motherhood were on the notice board, but few
had read them. I recommend that a nursery be provided, as output falls when children are ill."""),
    ("From a history book for schools about Nazi Germany.", """
Nazi rule was a disaster for the freedom that German women had won in the 1920s. Women doctors, teachers and civil servants were pushed out of their jobs,
and from 1936 women could no longer be judges. Marriage loans rewarded those who gave up work, and medals were created
for mothers of large families. Girls were trained at school for the kitchen and the cradle. The
birth rate rose, just as Hitler wanted. In a few short years women were turned from citizens with choices into mothers
with duties."""),
    ("From an article for history students about women in the 1930s.", """
Nazi leaders talked endlessly about keeping women at home, but their policies changed less than they claimed. By 1939
there were more women in work than in 1933, because the factories were desperate for hands. The rule that wives must give up work to
get a marriage loan was dropped in 1937. Most couples still chose to have only one or two children, whatever the posters said. For
farmers' wives and mill workers, life went on much as before. The Nazi ideal of the full-time mother was mostly a dream."""),
    ("a woman doctor lost her hospital post to a man in 1934, and a nurse gave up work to get a marriage loan",
     "she lived through it, so she knows how it felt, but it was written nearly 30 years later and she was a professional woman, so she was not typical",
     "married women were sacked as doctors, teachers and civil servants, and marriage loans of up to 1,000 marks were offered from 1933"),
    ("the mill employs 130 more women than in 1934, and they say they must work because the rent must be paid",
     "it is an official report for the labour office, so the numbers are likely to be right as they were needed for planning, but it covers only one mill",
     "rearmament and conscription caused a shortage of workers, so the number of women in work rose by 1939"),
    """Source B is useful because it shows how Nazi policies harmed professional women. The writer lost her hospital post to a man in 1934, and a nurse gave up work to get a marriage loan. I know that married women were sacked from jobs as doctors, teachers and civil servants, and that loans of up to 1,000 marks were offered from 1933, so this is accurate. The writer went through it herself, which makes the source valuable. But she wrote it in 1962, when she may have forgotten some details, and few women were doctors, so she is not typical.

Source C is useful because it shows that many women still worked. The mill has 130 more women than in 1934, and they say that "the rent must be paid". This fits with the shortage of workers caused by conscription and rearmament. It is an official report that was meant to help the labour office to plan, so its numbers are probably reliable. However, it only covers one mill and says little about how the women felt.

Together they are very useful, because they show that the impact depended on a woman's class and job. They tell us less about women who stayed at home and supported the Nazi ideal.""",
    ("Nazi policies had a huge and harmful impact on women", "women doctors, teachers and civil servants were pushed out of their jobs and could not be judges from 1936",
     "Nazi policies had much less impact than the Nazis claimed", "there were more women in work in 1939 than in 1933, and most couples had only one or two children"),
    """The main difference is about how much the Nazis changed women's lives. Interpretation 1 thinks that the impact was huge and harmful. It calls Nazi rule "a disaster" for women's freedom, and says that they were pushed out of jobs as doctors and teachers.

Interpretation 2 thinks that the policies "changed less than they claimed". It says that there were more women in work by 1939 than in 1933, and that most couples still had small families. So the first sees a great change, while the second sees life going on as before for many.""",
    ["they may have used different evidence, as Source B supports Interpretation 1 with a doctor who lost her job, while Source C supports Interpretation 2 with a mill taking on more women",
     "they focus on different groups, as Interpretation 1 looks at professional women while Interpretation 2 looks at factory and farm workers",
     "they have a different emphasis, as Interpretation 1 looks at the laws and aims of the Nazis while Interpretation 2 looks at what actually happened by 1939"],
    """They may differ because they look at different groups of women. Interpretation 1 writes about "women doctors, teachers and civil servants", who lost the most. Source B supports this, because a doctor was told to give her post to a man in 1934.

Interpretation 2 writes about "farmers' wives and mill workers". Source C supports this, because the mill took on 130 more women who needed the money for rent. Professional women had careers to lose, while poorer women had always had to work. So a historian who studies one group will see a much bigger impact than a historian who studies the other.""",
    1,
    ["married women were forced out of professional jobs, as doctors, teachers and civil servants, so they lost careers and independence",
     "marriage loans of up to 1,000 marks were given if the wife gave up work, so many women left their jobs to marry",
     "propaganda, mothers' classes and the Mother's Cross put pressure on women to have large families, so their choices became narrower",
     "girls were taught housework and child care at school and in the League of German Maidens, so they were prepared for home instead of careers",
     "the birth rate rose between 1933 and 1939, which suggests that Nazi encouragement had some effect on family life"],
    ["the number of women in work went up by 1939, because rearmament caused a shortage of workers, so the aim of keeping women at home failed",
     "the Nazis had to change their own rules, such as letting wives with marriage loans work from 1937, so the policy was not carried through",
     "most families stayed small in spite of the medals and loans, so women did not simply obey",
     "life for many working-class and farming women changed little, because they had always had to work, so the impact was not the same for everyone",
     "some women welcomed the policies and enjoyed the loans, respect and women's groups, so it was not seen as a disaster by all"],
    """Interpretation 1 says that Nazi rule was "a disaster for the freedom that German women had won in the 1920s". I agree with this to a large extent.

There is strong evidence for it. Under the Weimar Republic women could vote and had equal rights under the constitution, and some had become doctors, lawyers and teachers. From 1933 the Nazis reversed this. Married women were sacked from government jobs, medicine and teaching, and from 1936 women could not be judges. This destroyed careers that had taken years to build. The Nazis also used money to change behaviour. From 1933 couples could get a loan of up to 1,000 marks if the wife gave up work, and they kept a quarter of it for each child. Interpretation 1 also says that girls were trained for "the kitchen and the cradle". This is true, as schools and the League of German Maidens taught them cooking and child care, so the next generation had fewer chances.

However, Interpretation 2 argues that the policies "changed less than they claimed", and some facts support it. By 1939 there were more women in work than in 1933, because conscription and rearmament caused a shortage of workers. The Nazis even had to let wives with marriage loans take jobs from 1937. This shows that they failed to keep women at home. The birth rate did rise, but most families were still small, so women did not simply do as they were told. For women in mills and on farms, hard work went on as before.

Overall, I mostly agree with Interpretation 1. Interpretation 2 is right that the Nazis did not reach their goal. But more women in work did not mean more freedom, as many were in low-paid jobs while the best careers were closed to them. They had lost rights and choices, and that matters more than the number who had jobs.""")

T.interpretations(LIFE, "the impact of Nazi policies on young people in the years 1933 to 1939",
    ("From an interview in 1984 with a man who joined the Hitler Youth in 1934, when he was eleven.", """
People want me to say that I was forced. I was not. I begged my mother for the uniform. We had campfires, we had rowing boats and maps, and a boy
of fifteen was our leader, not some old schoolmaster. For a poor boy from a back street it was paradise. When we
sang I felt part of something enormous. I even told my father off for not saying 'Heil Hitler' to the postman. I am ashamed of that now. We
did not ask what it was all for, and nobody told us that we were being made into soldiers."""),
    ("From a report by a Hitler Youth leader in Cologne to his district office, June 1939.", """
Attendance at the Wednesday evening has again been poor. Of 62 boys on my list, 27 came. Several had notes from their parents, which I do not
believe. Those who do come complain that it is nothing but drill, and that the hikes are no longer fun. Worse, a gang of about
fifteen youths in checked shirts meets in the park at weekends, with girls, and sings songs making fun of our movement. Two of
my boys were beaten when they told them to stop. I ask for police help, because the new law has not solved the problem."""),
    ("From a history book for schools about Nazi Germany.", """
The Nazis understood that whoever wins the young wins the future, and they succeeded. By 1939 around seven million young people
belonged to the Hitler Youth and its sister groups. Most joined happily, drawn by camps, sport and comradeship. At school, every subject
was rewritten to teach loyalty to Hitler and false ideas about race. Teachers who objected were removed. Many children
became keener Nazis than their parents, and some even reported them. A whole generation grew up hardly knowing that there was any other way to think."""),
    ("From an article for history students about youth in the 1930s.", """
Membership figures for the Hitler Youth are misleading. Joining had to be made compulsory because so many had stayed away, and being on a
list did not make a child a believer. By the late 1930s plenty of members were bored by endless drill and marching. Some skipped
meetings, and others joined rebel groups such as the Edelweiss Pirates, who mocked the Nazis and went on hikes of their
own. Parents and churches still had influence at home. The Nazis could control young people's timetables, but they never controlled all of
their minds."""),
    ("he begged his mother for the uniform, loved the campfires and boats, and told his father off for not saying 'Heil Hitler'",
     "he was there and admits things he is ashamed of, which makes him believable, but he is remembering 50 years later and is only one boy",
     "the Hitler Youth offered camps, sport and trips, and its membership grew to over five million by the end of 1936"),
    ("only 27 of 62 boys came, they complained about drill, and a gang in checked shirts made fun of the movement",
     "it is a private report by a Hitler Youth leader, who would not want to admit failure, so it is believable, though he may exaggerate to get police help",
     "the Edelweiss Pirates grew up in cities such as Cologne in the late 1930s, and membership was made compulsory in March 1939"),
    """Source B is useful because it explains why many young people liked the Hitler Youth. The man says that he "begged" for the uniform and loved the campfires and boats. This matches my knowledge that the movement offered camps, sport and hikes, and had over five million members by the end of 1936. He admits that he is ashamed of telling his father off, so he seems honest. However, the interview was in 1984, 50 years later, and he was from a poor family, so others may have felt differently.

Source C is useful because it shows that the Nazis did not win everybody over. Only 27 of the 62 boys came to the meeting, and a gang made fun of the movement. This fits with the Edelweiss Pirates, who were active in cities such as Cologne by the late 1930s. It was written by a Hitler Youth leader to his own bosses, and he would not invent his own failure. But he wanted police help, so he may make the gang sound worse.

Together the sources are very useful, because they show that attitudes differed and may have changed between 1934 and 1939. They are less useful on schools or on girls, which neither of them covers.""",
    ("the Nazis succeeded in winning over the young", "around seven million belonged to the Hitler Youth and its sister groups by 1939, and most joined happily",
     "the Nazis never fully won over the young", "joining had to be made compulsory, and some skipped meetings or joined rebel groups such as the Edelweiss Pirates"),
    """The main difference is about how successful the Nazis were with young people. Interpretation 1 says that "they succeeded". It points out that around seven million belonged to the Hitler Youth and its sister groups by 1939, and that most "joined happily".

Interpretation 2 says that the Nazis "never controlled all of their minds". It argues that membership had to be made compulsory, and that some young people were bored or joined rebel groups. So the first sees a generation that was won over, while the second sees many who only went along with it.""",
    ["they may have used different evidence, as Source B supports Interpretation 1 with a boy who loved the Hitler Youth, while Source C supports Interpretation 2 with poor attendance and a rebel gang",
     "they focus on different things, as Interpretation 1 looks at membership and schools while Interpretation 2 looks at what young people really thought and did",
     "they may be looking at different times, as Source B describes the excitement of the early years while Source C describes boredom by 1939"],
    """They may differ because the historians have used different evidence. Interpretation 1 says that most young people were "drawn by camps, sport and comradeship". This is supported by Source B, where the man remembers campfires and boats and says it was "paradise".

Interpretation 2 says that many "were bored by endless drill". This is supported by Source C, where fewer than half of the boys turned up and complained of "nothing but drill". A historian who listens to keen members would think the Nazis had won, but one who reads reports of bad attendance would think they had not.""",
    2,
    ["membership of the Hitler Youth had to be made compulsory in March 1939, which suggests that many had not wanted to join",
     "rebel groups such as the Edelweiss Pirates mocked the Hitler Youth and went on their own hikes, so some young people openly rejected Nazi control",
     "many members became bored with drill and military training, so being a member did not mean believing in Nazi ideas",
     "some young people in cities listened to swing music, which the Nazis hated, and copied American and British styles, so the Nazis did not control their free time",
     "parents and churches still passed on their own beliefs, so some children heard other ideas at home"],
    ["membership grew from about two million at the end of 1933 to around seven million by 1939, so the movement reached most young Germans",
     "the Hitler Youth offered camps, sport and adventure, so many young people truly enjoyed it and were loyal to Hitler",
     "schools taught Nazi ideas in subjects such as history and biology, so children heard the same message every day",
     "teachers had to support the Nazis and nearly all joined the Nazi teachers' league, so pupils rarely heard another view",
     "other youth groups were banned or taken over, so there was little choice but to join the Nazi ones",
     "rebel groups were small, with only a few thousand members by 1939, so most young people did not openly resist"],
    """Interpretation 2 argues that the Nazis "never controlled all of their minds". I agree with it to some extent.

Its strongest point is that joining "had to be made compulsory". Laws in 1936 and March 1939 put pressure on everyone to join, and this would not have been needed if all young people had been keen. It is also right that many became bored. As war came closer there was more drill and military training, so some members stopped enjoying it. A few went further. The Edelweiss Pirates, in cities such as Cologne, wore their own clothes, went on hikes and sang songs that mocked the Hitler Youth. In Hamburg some teenagers listened to swing music, which the Nazis hated. These groups show that Nazi control was not complete.

However, Interpretation 1 says that the Nazis "succeeded", and there is a lot of evidence for this as well. Membership went from about two million at the end of 1933 to around seven million by 1939. Many joined before they had to, because of the camps, sport and uniforms. Schools were also changed. Interpretation 1 says that "every subject was rewritten", and it is true that history and biology were used to teach false ideas about race. Nearly all teachers joined the Nazi teachers' league, so pupils hardly ever heard a different view. Meanwhile rebel groups were small, with only a few thousand members by 1939.

Overall, I agree with Interpretation 2 that the Nazis did not win over every young person, and that the membership figures hide boredom and quiet resistance. But I think that it makes the rebels seem more important than they were. Most young people took part, and many were enthusiastic, especially in the early years. The Nazis had a huge impact on the lives of the young, even though they did not control every mind, so Interpretation 2 is only partly convincing.""")
