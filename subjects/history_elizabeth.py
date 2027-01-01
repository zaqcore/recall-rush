"""Early Elizabethan England, 1558 to 1588: everything its papers can choose from."""
from subjects.history_bank import Topic

T = Topic()

QUEEN = "Queen, government and religion, 1558 to 1569"
CHALLENGES = "Challenges at home and abroad, 1569 to 1588"
SOCIETY = "Society and exploration, 1558 to 1588"


# ---------------------------------------------------------------- describe one feature (2 marks)

T.feature(QUEEN, "Describe one feature of Parliament in Elizabeth's reign.",
    [("it met only when the queen called it", "Elizabeth could also send it home whenever she wanted"),
     ("it agreed to extra taxes", "the queen needed these when her normal income did not cover costs such as war"),
     ("it passed laws", "the Act of Supremacy and the Act of Uniformity were passed in 1559"),
     ("it was made up of two houses", "the House of Lords had nobles and bishops, and the House of Commons had elected MPs"),
     ("there were limits on what MPs could discuss", "Elizabeth did not want MPs to debate her marriage or the succession without her permission")],
    "Parliament met only when the queen called it. Elizabeth usually called it when she needed something, such as extra taxes, and she could send it home whenever she wanted.")

T.feature(QUEEN, "Describe one feature of society in the countryside when Elizabeth became queen.",
    [("the nobility and gentry were at the top", "they owned large areas of land and rented it out to others"),
     ("yeoman farmers were below the gentry", "they owned their own land, so they were fairly well off"),
     ("tenant farmers rented their land", "they paid rent to a landowner from the gentry or nobility"),
     ("landless labourers were near the bottom", "they had to work for other people to earn money for food"),
     ("people were expected to respect those above them", "landowners were meant to look after their tenants in return")],
    "Society was a hierarchy, with the nobility and gentry at the top. They owned large areas of land, and tenant farmers paid them rent to farm parts of it.")

T.feature(QUEEN, "Describe one feature of the work of Justices of the Peace.",
    [("they kept law and order in their county", "they judged people accused of crimes in local courts, such as the quarter sessions"),
     ("they carried out the government's orders locally", "they reported to the Privy Council about their area"),
     ("they helped to carry out the poor laws", "people who refused to give money for the poor could be sent to them"),
     ("they were unpaid", "the job was popular with the gentry because it gave them respect and power in their area")],
    "Justices of the Peace kept law and order in their county. They judged people accused of crimes at local courts called the quarter sessions, which were held four times a year.")

T.feature(QUEEN, "Describe one feature of the way the religious changes of 1559 were enforced.",
    [("the clergy had to swear an oath of supremacy", "most parish priests took it, but nearly all of the bishops refused and lost their jobs"),
     ("people were fined for missing church", "the fine was a shilling for each absence on a Sunday or holy day"),
     ("royal officials went on visitations to check churches", "they checked what the clergy were doing, and many statues and images were destroyed"),
     ("the queen gave the clergy a set of instructions, called the Royal Injunctions", "these told priests to teach that the queen was in charge of the Church, and to wear special clothing"),
     ("churches had to use the same Book of Common Prayer", "priests who refused to use it could be punished or lose their post")],
    "Members of the clergy had to swear an oath accepting Elizabeth as Supreme Governor of the Church. Most parish priests took the oath, but nearly all of the bishops refused and were replaced.")

T.feature(CHALLENGES, "Describe one feature of the Ridolfi Plot of 1571.",
    [("it was organised by Roberto Ridolfi", "he was an Italian banker who had been living in England"),
     ("it aimed to put Mary, Queen of Scots, on the English throne", "Elizabeth would be killed and Mary would marry the Duke of Norfolk"),
     ("it relied on a foreign invasion", "the Duke of Alba was meant to bring Spanish troops over from the Netherlands"),
     ("an English nobleman, the Duke of Norfolk, was involved", "he was found guilty of treason and executed in 1572"),
     ("it was discovered before it could happen", "William Cecil found evidence, including letters in code, that proved Norfolk was involved")],
    "The plot involved an English nobleman, the Duke of Norfolk. He was supposed to marry Mary, Queen of Scots, after Elizabeth was killed, but he was found guilty of treason and executed in 1572.")

T.feature(CHALLENGES, "Describe one feature of the Throckmorton Plot of 1583.",
    [("it planned for a French Catholic nobleman to invade England", "the Duke of Guise, a relative of Mary, Queen of Scots, would lead the attack"),
     ("it aimed to free Mary, Queen of Scots", "she would replace Elizabeth and make England Catholic again"),
     ("Francis Throckmorton carried messages for the plotters", "he passed letters between Mary and the Spanish ambassador, and he was executed in 1584"),
     ("Spain was involved", "the Spanish ambassador, Mendoza, was sent out of England in 1584"),
     ("Walsingham's agents uncovered it", "they watched Throckmorton for months, then found papers at his house and arrested him")],
    "Spain was involved in the plot. The Spanish ambassador, Mendoza, was helping the plotters, so he was forced to leave England in 1584.")

T.feature(CHALLENGES, "Describe one feature of Sir Francis Walsingham's spy network.",
    [("it had agents in towns in England and abroad", "Walsingham was sent information from countries such as France and Spain"),
     ("it used codes and people who could break them", "Thomas Phelippes decoded the letters of Mary, Queen of Scots, in 1586"),
     ("it secretly opened and read letters", "messages hidden in beer barrels for Mary, Queen of Scots, were read before they reached her"),
     ("some spies and informers were paid", "others were arrested Catholics who agreed to give information in return for better treatment"),
     ("torture was sometimes used on suspects", "Francis Throckmorton was tortured until he confessed")],
    "Walsingham used experts who could break codes. One of them, Thomas Phelippes, decoded letters between Anthony Babington and Mary, Queen of Scots, in 1586.")

T.feature(CHALLENGES, "Describe one feature of Drake's raid on Cadiz in 1587.",
    [("it was a surprise attack on a Spanish harbour", "Drake's ships sailed in and destroyed about 30 ships, though the Spanish said it was fewer"),
     ("it destroyed supplies for the Armada", "food and equipment that Philip II had been collecting were burned or lost"),
     ("it delayed the Armada", "Philip II could not send his fleet until 1588, so England had another year to prepare"),
     ("it was part of a longer voyage along the coasts of Spain and Portugal", "Drake also destroyed a large amount of wood that was meant for making barrels"),
     ("it became famous in England", "it was known as 'singeing the King of Spain's beard'")],
    "The raid delayed the Spanish Armada. Drake destroyed ships and supplies that Philip II was collecting, so the fleet could not sail until 1588.")

T.feature(SOCIETY, "Describe one feature of grammar schools in Elizabethan England.",
    [("they were mainly for boys", "most girls who were educated learned at home or in a dame school instead"),
     ("the main subject was Latin", "pupils learned and repeated it, and some also studied Greek"),
     ("discipline was strict", "boys could be beaten for bad behaviour or for mistakes in their work"),
     ("many pupils came from families with some money", "they were often the sons of gentry, merchants, yeoman farmers or craftsmen"),
     ("some offered free places", "a few clever boys from poorer families could go because rich people gave money to the school"),
     ("the school day was long", "lessons started early in the morning and went on until late afternoon")],
    "The main subject at grammar schools was Latin. Boys had to learn it by heart and repeat it, and this prepared some of them for university.")

T.feature(SOCIETY, "Describe one feature of London theatres in the years 1576 to 1588.",
    [("they were special buildings made for plays", "The Theatre was built by James Burbage in 1576, and The Curtain opened the next year"),
     ("the poorest people stood in an open yard around the stage", "they paid about a penny and were known as groundlings"),
     ("richer people sat in covered galleries", "they paid more for a seat and for shelter from the rain"),
     ("plays were performed in the daytime", "the yard had no roof, so they could use natural light"),
     ("they were built outside the area controlled by the City of London", "the city's leaders disliked plays because of crime, disease and bad behaviour"),
     ("all the actors were male", "boys played the parts of women")],
    "The poorest members of the audience stood in an open yard around the stage. They paid about a penny to watch and had no shelter if it rained.")

T.feature(SOCIETY, "Describe one feature of Drake's voyage around the world, 1577 to 1580.",
    [("Drake attacked Spanish ships and ports on the way", "he captured a treasure ship, nicknamed the Cacafuego, off the west coast of South America in 1579"),
     ("it made a huge profit", "the treasure was worth hundreds of thousands of pounds, and Elizabeth got a large share"),
     ("only one of Drake's ships completed the voyage", "this was the Golden Hind, although he had set out with five ships"),
     ("Drake claimed land for England", "he landed on the west coast of North America and named the area New Albion"),
     ("Drake was rewarded by the queen", "he was knighted on his ship in 1581, which angered Philip II")],
    "Drake attacked Spanish ships during the voyage. In 1579 he captured a Spanish treasure ship off the coast of South America and took its silver back to England.")

T.feature(SOCIETY, "Describe one feature of the Vagabonds Act of 1572.",
    [("it set harsh punishments for vagabonds", "they could be whipped and have a hole burned through the ear"),
     ("people who were caught again and again faced death", "a vagabond could be executed for a third offence"),
     ("it brought in a national poor rate", "local people had to pay this tax to help the poor"),
     ("it made local officials find out who the poor were", "Justices of the Peace had to keep a list of the poor in their area"),
     ("it separated the old and sick from people who were thought able to work", "towns had to find somewhere to live for poor people who were too old or ill to work")],
    "The Act set harsh punishments for vagabonds. Someone caught for the first time could be whipped and have a hole burned through the ear.")


# ---------------------------------------------------------------- explain why (12 marks)

T.explain(QUEEN, "Explain why Elizabeth was able to keep control of the government of England in the years 1558 to 1569.",
    ("The Privy Council", "Patronage"),
    ["Elizabeth chose the members of her Privy Council and could ignore their advice, so the final decision on big matters stayed with her",
     "she used patronage, giving jobs, land and titles to nobles who served her, so they stayed loyal in the hope of more rewards",
     "she decided when Parliament met and when it ended, so MPs had few chances to challenge her",
     "she had prerogative powers over matters such as foreign policy and her marriage, so she could refuse to let Parliament decide them",
     "she relied on skilled and loyal ministers such as William Cecil, so the government was well run and she got sensible advice",
     "Justices of the Peace and Lords Lieutenant carried out her orders in the counties, so her power reached people far from London",
     "she was clever, well educated and a good public speaker, so she could win over people who doubted that a woman could rule"],
    "One reason was that Elizabeth controlled the Privy Council. She chose its members herself, and in 1558 she picked about 20 men, which was fewer than Mary I had used. Councillors such as William Cecil gave advice on religion and foreign policy, but Elizabeth did not have to follow it. This meant she could use the skills of experienced men without letting them rule for her.\n\nAnother reason was patronage. The queen could give out jobs, land and titles. Nobles came to court to win her favour, and men such as Robert Dudley, who became Earl of Leicester in 1564, were rewarded for their loyalty. Because these rewards came from the queen and could be taken away, nobles had a strong reason to support her instead of plotting against her.\n\nElizabeth also had power over Parliament. It met only when she called it, and she could send it home when she liked. When MPs asked her to marry in the 1560s, she made it clear that this was a matter for her. She could use her prerogative powers to stop them from deciding it. As a result, Parliament helped her by passing laws and agreeing to taxes, but it could not take control of the biggest decisions.\n\nFinally, her orders were carried out across the country. She had no police force, but Justices of the Peace ran local courts and reported to the Privy Council. They were local landowners, so people respected them. This meant that her government had control in the counties as well as in London.")

T.explain(QUEEN, "Explain why it was difficult for Elizabeth to choose a husband in the years 1558 to 1569.",
    ("Robert Dudley", "Foreign princes"),
    ["a husband was expected to be in charge of his wife, so marrying could have meant losing some of her power to rule",
     "marrying Robert Dudley would have caused a scandal, because his wife was found dead in 1560 and some people thought he was to blame",
     "marrying an English nobleman would have made other nobles jealous, so it could have divided the court",
     "marrying a Catholic such as Philip II or Archduke Charles would have worried Protestants, who feared that England would become Catholic again",
     "Mary I's marriage to Philip of Spain had been unpopular and had drawn England into a war with France, so people distrusted foreign husbands",
     "staying unmarried helped foreign policy, because she could use talk of marriage to keep good relations with other countries, and choosing one man would end this",
     "her councillors did not agree on who would be best, so any choice would have upset some of the people she relied on"],
    "One reason was that marriage threatened Elizabeth's power. In the sixteenth century a wife was expected to obey her husband. If Elizabeth married, her husband might expect to make decisions about the government. This made any marriage a risk, because she could lose the independence that she had as an unmarried queen.\n\nIt was also difficult to marry an Englishman. Elizabeth was very close to Robert Dudley, but he was already married. In 1560 his wife, Amy, was found dead at the bottom of some stairs, and there were rumours that he was involved. If Elizabeth had married him, people might have believed that she was part of a murder. Other nobles would also have been jealous of his power, so the court could have been split.\n\nForeign husbands caused different problems. Philip II of Spain proposed in 1559, and later there were talks about Archduke Charles of Austria. Both were Catholic. Elizabeth was making England Protestant again, so a Catholic husband could have upset her supporters and put her religious changes in danger. Talks with the Archduke failed partly because he wanted to hear Catholic Mass.\n\nFinally, the example of Mary I made people suspicious. Her marriage to Philip of Spain had been unpopular, and it had led England into a war with France in which Calais was lost in 1558. This made many people fear that a foreign husband would drag England into his own country's wars, so there was no choice that would please everyone.")

T.explain(QUEEN, "Explain why Puritans were unhappy with the Church of England in the years 1559 to 1569.",
    ("Vestments", "Crucifixes"),
    ["priests had to wear special clothing called vestments, which Puritans hated because it looked Catholic and made priests seem holier than other people",
     "Elizabeth wanted crucifixes in churches, which Puritans saw as the worship of images, so some Puritan bishops said they would resign",
     "the Church still had bishops in charge, and some Puritans objected because they could not find this system in the Bible",
     "the wording about the bread and wine in the Prayer Book could be understood in a Catholic way, so Puritans thought it left room for false beliefs",
     "services kept old customs, such as making the sign of the cross at a baptism or kneeling for bread and wine, which Puritans thought were superstitious",
     "many Puritans had lived abroad during Mary I's reign and seen stricter Protestant churches, such as in Geneva, so they expected Elizabeth to change much more",
     "the government forced priests to obey the rules, and in 1566 some London priests lost their posts for refusing, which made Puritans feel that they were being punished for their faith"],
    "One reason was the argument over vestments. Elizabeth ordered priests to wear special clothing, such as a white surplice, during services. Puritans thought this was wrong because it was like the clothing of Catholic priests and made the clergy seem more important than ordinary people. In 1566 Archbishop Parker insisted that the rules were followed, and 37 priests in London refused. They were suspended or lost their posts, so Puritans became even more angry with the Church.\n\nAnother reason was crucifixes. Elizabeth wanted each church to have one, because this would make the change from Catholicism less sudden. Puritans believed that the Bible banned the worship of images, so for them a crucifix was sinful. Some bishops threatened to resign over this. Elizabeth backed down in most churches, but she kept a crucifix in her own chapel, which made Puritans doubt that she was a true Protestant.\n\nPuritans were also unhappy because of what they had seen abroad. Many had escaped to cities such as Geneva in Mary I's reign, where churches were very plain and followed strict Protestant ideas. When they came home in 1558 and 1559 they hoped for the same in England. Elizabeth's middle way was a disappointment, as it kept old customs such as making the sign of the cross at baptisms.\n\nFinally, some Puritans disliked the way the Church was organised. It was still run by bishops and archbishops, as it had been under the Pope. Some Puritans wanted each church to have more control, because they could not find bishops of this kind in the Bible. This meant they objected to the whole system, as well as to details of the services.")

T.explain(CHALLENGES, "Explain why the Revolt of the Northern Earls broke out in 1569.",
    ("The Catholic religion", "Loss of power"),
    ["the earls and many people in the north were still Catholic, so they wanted to end the Protestant changes and bring back the Mass",
     "the earls had lost power under Elizabeth, as men from outside the old northern families were given important jobs, so they wanted their influence back",
     "the Earl of Northumberland had lost the rights to a valuable copper mine found on his land, so he had a money reason to resent the queen",
     "Mary, Queen of Scots, had been in England since 1568, which gave the rebels a Catholic who could replace Elizabeth",
     "Elizabeth refused to name an heir, so nobles were worried about the future and some wanted Mary to be recognised as the next queen",
     "James Pilkington, a strong Protestant, was made Bishop of Durham in 1561, and his attempts to change religion in the area made local Catholics angry",
     "Elizabeth stopped the plan for Mary to marry the Duke of Norfolk and sent him to the Tower, so when she ordered the earls to come to court they feared arrest and decided to rebel"],
    "One reason was religion. The earls of Northumberland and Westmorland were Catholic, and so were many people in the north of England. They disliked the Protestant changes of 1559, and they were angry when James Pilkington, a strong Protestant, became Bishop of Durham in 1561. When the revolt began in November 1569, the rebels held a Catholic Mass in Durham Cathedral. This shows that they were fighting to bring back their old religion.\n\nAnother reason was that the earls had lost power. Their families had controlled the north for many years, but Elizabeth gave important jobs to other men that she trusted more. Northumberland also lost the rights to a copper mine on his land, so he lost money as well. This made the earls feel insulted, and they believed that a new queen would give them back their influence.\n\nThe arrival of Mary, Queen of Scots, in 1568 was also important. She was a Catholic with a strong claim to the throne, so the rebels now had someone who could replace Elizabeth. Before this, unhappy Catholics had no clear leader to support.\n\nFinally, the failure of a marriage plan set off the revolt. Some nobles wanted Mary to marry the Duke of Norfolk, who was England's most senior noble. Elizabeth found out and sent Norfolk to the Tower. The northern earls knew about the plan, so when the queen ordered them to come to court they feared that they would be arrested or executed. This fear pushed them into starting the rebellion, because they thought they had little left to lose.")

T.explain(CHALLENGES, "Explain why Mary, Queen of Scots, was executed in 1587.",
    ("The Babington Plot", "The threat from Spain"),
    ["letters in the Babington Plot of 1586 showed that Mary supported a plan to murder Elizabeth, so she could be tried for treason",
     "Walsingham's spies opened and decoded Mary's letters, which gave the government the proof that it had not had in earlier plots",
     "a law of 1585 said that anyone who would gain from a plot against the queen could be put on trial, so there was now a legal way to deal with Mary",
     "earlier plots, such as Ridolfi and Throckmorton, had also aimed to make Mary queen, so the Privy Council believed that the plots would go on while she was alive",
     "England was fighting Spain from 1585 and feared an invasion, so a Catholic who could replace Elizabeth had become too dangerous to keep alive",
     "Parliament and the Privy Council put strong pressure on Elizabeth, so she finally signed the death warrant that she had been avoiding",
     "the council sent off the signed warrant without telling Elizabeth, so the execution went ahead before she could change her mind"],
    "The most direct reason was the Babington Plot of 1586. Anthony Babington wrote to Mary about a plan to murder Elizabeth, free Mary and bring in a foreign Catholic army. Mary replied and supported it. This meant that she was guilty of treason, and after a trial at Fotheringhay Castle in October 1586 she was found guilty. Without this, Elizabeth would not have had a strong enough reason to kill another queen.\n\nThe work of Sir Francis Walsingham was also important. Mary's letters were hidden in beer barrels, but his agents opened them and broke the code. In earlier plots there had not been enough proof against Mary herself. This time the government had her own words as evidence, so Elizabeth could not ignore the danger any longer.\n\nAnother reason was the threat from Spain. Elizabeth had sent an army to help the Dutch rebels in 1585, so England was now fighting Philip II, and there were reports that he was planning an invasion. If Spanish soldiers landed, they could free Mary and make her queen. This made her much more dangerous than she had been in 1568.\n\nFinally, there was pressure from Elizabeth's ministers. Mary had been linked to the Ridolfi and Throckmorton plots, so the Privy Council and Parliament believed that Elizabeth would never be safe while Mary was alive. Elizabeth did not want to execute her, but she signed the death warrant in February 1587. Her councillors quickly sent it off without telling her. This meant that Mary was beheaded on 8 February before Elizabeth could change her mind.")

T.explain(CHALLENGES, "Explain why Elizabeth sent an army to the Netherlands in 1585.",
    ("William of Orange", "The Treaty of Joinville"),
    ["the Dutch leader William of Orange was murdered in 1584, so the Protestant rebels had lost their leader and were likely to be beaten without help",
     "the Treaty of Joinville in 1584 joined Spain with French Catholics, so Elizabeth feared that two strong Catholic powers would work together against England",
     "the Duke of Parma's Spanish army was winning back Dutch towns, and Antwerp fell in 1585, so the rebels were running out of time",
     "if Spain controlled the whole Netherlands, its army would be just across the sea, so it would be easier to invade England",
     "the Dutch were fellow Protestants, and councillors such as Leicester and Walsingham wanted to help them, so Elizabeth was under pressure to act",
     "trade with the Netherlands was very important for selling English cloth, so Elizabeth wanted to stop the Spanish from controlling it",
     "cheaper and less direct help had failed, such as giving money and supporting the Duke of Anjou, who died in 1584, so sending soldiers was one of the few choices left"],
    "One reason was the murder of William of Orange in July 1584. He had been the leader of the Dutch Protestants in their revolt against Spanish rule. His death left the rebels weak and divided at a time when they were already losing. Elizabeth realised that they could be defeated completely if England did not help, so she could no longer stay out of the fighting.\n\nAnother reason was the Treaty of Joinville, signed at the end of 1584. In it, Philip II agreed to support the Catholic League in France. Elizabeth had always tried to stop France and Spain from working together, because England was not strong enough to fight both. The treaty meant that she might soon face two Catholic enemies, so she needed the Dutch to keep Spain busy.\n\nThe success of the Spanish army also made the danger more urgent. Under the Duke of Parma it won back many towns, and the great port of Antwerp surrendered in August 1585. The Netherlands is just across the sea from England. If Spain controlled the whole coast, Philip could use its harbours and his experienced soldiers there for an invasion. Helping the Dutch was therefore a way of defending England.\n\nFinally, other methods had failed. For years Elizabeth had sent money, and she had supported the Duke of Anjou, who fought for the Dutch. This was cheaper and avoided open war, but Anjou gave up and died in 1584. As a result, in August 1585 she signed the Treaty of Nonsuch, which promised the Dutch more than 7,000 English soldiers.")

T.explain(SOCIETY, "Explain why the English colonies in Virginia ran into serious problems in the years 1585 to 1588.",
    ("Food supplies", "Native Americans"),
    ["the colonists of 1585 arrived too late in the year to plant crops, so they could not grow enough food for themselves",
     "sea water got into one of the ships, the Tiger, and ruined much of the food, so the colonists were short of supplies from the start",
     "relations with Native Americans turned violent, partly because the colonists kept asking for food, so they lost the help that they needed",
     "the first group had the wrong mix of people, with many soldiers and gentlemen and too few farmers, so they did not have the skills to live off the land",
     "many of the first colonists hoped to find gold or get rich quickly, so they did not put enough effort into building a lasting settlement",
     "the threat from the Armada kept English ships at home in 1588, so John White could not bring supplies to the second colony",
     "Raleigh did not go himself and the leaders argued, such as Ralph Lane and Sir Richard Grenville, so the colony was not well led",
     "Virginia was thousands of miles from England, so help took many weeks to arrive if anything went wrong"],
    "One reason was a lack of food. The first group of colonists left England in April 1585 and reached Roanoke in the summer, which was too late to plant crops. One of their ships, the Tiger, had also let in sea water when it ran aground, and this ruined much of the food on board. This meant that the colonists did not have enough to eat and had to depend on other people to survive.\n\nThis led to trouble with Native Americans. At first, local people gave the English food. However, they did not have enough to spare over the winter, and they grew tired of the demands. Fighting broke out, and in 1586 the English killed a chief called Wingina. After this the colonists were surrounded by enemies, so they chose to go home with Drake when his ships visited that year.\n\nAnother problem was the type of people who went. Many of the 107 men were soldiers, and others were gentlemen who were not used to hard work. There were not enough farmers. Some hoped to find gold, so they were not prepared for the slow work of growing food and building a settlement.\n\nFinally, war with Spain damaged the second colony. In 1587 John White took a new group, including families, and then went back to England to get supplies. In 1588 the government needed ships to fight the Armada, so he could not bring the help he had promised. This left the settlers cut off, which shows how much the colony depended on a country thousands of miles away.")

T.explain(SOCIETY, "Explain why the government and towns did more to deal with the poor in the years 1558 to 1588.",
    ("Fear of crime", "Norwich"),
    ["many people thought that vagabonds were criminals who stole and cheated, so the government wanted to control them",
     "the government was afraid that hungry and homeless people could riot or join a rebellion, so helping and controlling the poor would keep the country calm",
     "the number of poor people was growing, as the population rose and food became more expensive, so poverty was now too big a problem to ignore",
     "people began to accept that some of the poor could not find work and were not just lazy, so the 1576 Act gave them wool and other materials to work with",
     "towns such as Norwich counted their poor in 1570 and set up their own schemes, which showed the government what could be done across the country",
     "the monasteries had been closed under Henry VIII and had once given food and shelter, so someone else now had to provide this help",
     "asking people to give money by choice did not raise enough, so the government brought in rules to make them pay, such as the poor rate of 1572"],
    "One reason was fear of crime. Homeless people who travelled around looking for work were known as vagabonds. Many people believed that they were thieves who pretended to be ill to get money. This fear led Parliament to pass the Vagabonds Act in 1572, which said that they could be whipped and burned through the ear. The government acted because property owners wanted protection.\n\nThe government was also worried about rebellion. There had been serious risings in 1549, before Elizabeth was queen, and the north rebelled in 1569. Ministers feared that poor people with nothing to lose might join the next one. Giving some help to the poor was therefore a way of keeping order, as well as being kind.\n\nAnother reason was that attitudes were changing. In 1570 the city of Norwich made a survey of its poor and found more than 2,000 people who needed help, including many who had some work but earned too little. The city gave work to those who could do it and help to those who could not. This showed that poverty was not always caused by laziness. In 1576 a new Act told towns across the country to provide materials such as wool, so that poor people could earn money.\n\nFinally, the old ways of helping were no longer enough. The monasteries, which had given food and shelter, had been closed under Henry VIII. Parishes depended on people choosing to give, but this did not raise enough as the number of poor grew. As a result, the 1572 Act brought in a national poor rate, so people had to pay a tax to help.")


# ---------------------------------------------------------------- how far do you agree? (16 marks)

T.essay(QUEEN, "Lack of money was the most serious problem that Elizabeth faced when she became queen in 1558.",
    ("Crown debts", "Elizabeth's legitimacy"),
    ["the crown was heavily in debt, by around 300,000 pounds, so Elizabeth started her reign owing money and had to cut back on spending",
     "the value of coins had been lowered by earlier rulers, so prices rose and people trusted English money less",
     "asking Parliament for more taxes could make a new queen unpopular, so money was hard to raise and she had to be careful",
     "being short of money made other problems worse, because England could not afford to go on fighting France or to guard against Scotland"],
    ["many Catholics thought that Elizabeth was illegitimate, because they did not accept Henry VIII's marriage to Anne Boleyn, so her right to rule could be challenged",
     "the country was divided between Catholics and Protestants, so any decision on religion could have led to unrest",
     "England had been at war with France and had lost Calais in 1558, and French troops were in Scotland, so there was a real danger of invasion",
     "Mary, Queen of Scots, was a Catholic with a strong claim to the throne and was married to the heir to the French throne, so she was a dangerous rival",
     "Elizabeth was an unmarried woman with no heir, and many people doubted that a woman could rule alone, so her position was weak"],
    "Lack of money was certainly a serious problem. When Elizabeth became queen in November 1558 the crown was around 300,000 pounds in debt, partly because of war. Earlier rulers had also put less silver into the coins, which made prices rise. This mattered because Elizabeth had no money for a strong army, so she could not afford another war. She could ask Parliament for taxes, but this risked making her unpopular at the start of her reign.\n\nHowever, there were other dangers. Some people did not think that Elizabeth had the right to be queen. Catholics did not accept Henry VIII's divorce from Catherine of Aragon, so they saw his marriage to Anne Boleyn as false and Elizabeth as illegitimate. This was very serious because it gave her enemies a reason to remove her.\n\nFrance was also a threat. England had lost Calais to the French in 1558, and there were French soldiers in Scotland. Mary, Queen of Scots, was married to the heir to the French throne, and she had a strong claim to be queen of England. This meant that England could be attacked from both the north and the south.\n\nReligion was another problem. Mary I had made England Catholic and had burned nearly 300 Protestants. Elizabeth was a Protestant, so any change that she made would upset a large part of the country and might lead to rebellion.\n\nOverall, I disagree with the statement. Debt limited what Elizabeth could do, but it could be fixed slowly by spending less and being careful. Doubts about her right to rule were more serious, because they could have cost her the throne straight away. They also made the other problems worse, as Catholics at home and France abroad could use them to support Mary, Queen of Scots, instead.")

T.essay(QUEEN, "Catholics were a greater threat than Puritans to Elizabeth's Church of England in the years 1559 to 1569.",
    ("The northern nobles", "Vestments"),
    ["many people, especially in the north of England, kept their Catholic beliefs, and some secretly heard Mass, so the new Church was not accepted everywhere",
     "powerful noble families such as the Percys and Nevilles were Catholic, so they had the money and men to fight the religious changes",
     "nearly all of Mary I's bishops refused the oath of supremacy, which showed that the old Church leaders rejected Elizabeth's control",
     "in 1566 the Pope told English Catholics not to go to Church of England services, so obeying the queen became harder for them",
     "English Catholics might get help from strong Catholic countries such as France and Spain, so they could be more dangerous than Puritans",
     "in 1569 the northern earls led an armed revolt and heard Mass in Durham Cathedral, which shows that Catholics were ready to use force"],
    ["Puritans challenged the Church from inside, because many were priests or bishops, so they could weaken the rules from within",
     "some Puritan priests refused to wear vestments, and 37 in London refused in 1566, so they openly disobeyed the queen's orders",
     "Puritan bishops threatened to resign over crucifixes, and Elizabeth had to give way, which shows that Puritans could force her to change her plans",
     "some Puritans had support from important people at court and in Parliament, so they were hard to ignore",
     "most Catholics caused little trouble before 1569, as many went to church or quietly stayed away, so they were not a great danger for most of the decade"],
    "Catholics were a serious threat to the Church of England. In 1559 nearly all of Mary I's bishops refused to take the oath of supremacy and lost their jobs. Many ordinary people, especially in the north, still held Catholic beliefs, and some heard Mass in secret. This meant that in parts of the country the new Church was accepted only on the surface.\n\nCatholics also had powerful supporters. Noble families such as the Percys and Nevilles could raise men to fight. In November 1569 the earls of Northumberland and Westmorland did this, and they held a Mass in Durham Cathedral. There was a chance of help from abroad as well, because France and Spain were Catholic. Puritans had no army and no foreign king behind them, so this made Catholics more dangerous.\n\nHowever, Puritans were a threat of a different kind. Many were priests and even bishops, so they could challenge the Church from inside. When Elizabeth said that churches must have crucifixes, some bishops threatened to resign and she had to back down in most places. This shows that Puritans could change the queen's policy, which Catholics had not managed to do.\n\nPuritan priests also broke the rules in public. In 1566, 37 priests in London refused to wear vestments and were suspended or lost their posts. This was embarrassing for Elizabeth, because it showed that she could not make her own clergy obey.\n\nOverall, I agree with the statement. For most of the 1560s Puritans were the louder problem, while most Catholics stayed quiet. However, Puritans wanted to change the Church, not destroy it, and they supported a Protestant queen. Catholics who rebelled in 1569 wanted to end the Church of England completely, and they were ready to use weapons to do it, so they were the greater threat.")

T.essay(QUEEN, "The arrival of Mary, Queen of Scots, in 1568 was the greatest danger that Elizabeth faced in the years 1558 to 1569.",
    ("Mary's claim to the throne", "France"),
    ["Mary was the great-granddaughter of Henry VII, so many Catholics thought that she had a better right to the throne than Elizabeth",
     "Mary was a Catholic living in England, so unhappy Catholics now had someone close by to support",
     "there was no safe way to deal with Mary, because helping her, sending her abroad or keeping her in England all carried risks",
     "within a year nobles were planning for Mary to marry the Duke of Norfolk, which shows how quickly she became a centre for plots",
     "the northern earls rebelled in 1569 and hoped to free Mary, so her arrival helped to cause an armed revolt"],
    ["French troops in Scotland in 1559 and 1560 could have invaded from the north, so France was a more immediate danger at the start of the reign",
     "Elizabeth nearly died of smallpox in 1562 with no heir, which could have led to a civil war over the throne",
     "religious divisions after 1559 could have caused unrest across the country, and these existed long before Mary arrived",
     "relations with Spain became worse when Elizabeth kept a loan meant for the Spanish army in 1568, so she risked making an enemy of the strongest country in Europe",
     "Mary was kept under guard and moved away from the rebels in 1569, so Elizabeth was able to control the danger"],
    "Mary's arrival in May 1568 was a serious danger. She was the great-granddaughter of Henry VII, so she had a strong claim to the throne. Many Catholics believed that Elizabeth was illegitimate, which made Mary the rightful queen in their eyes. Now that she was in England, people who were unhappy with Elizabeth had someone nearby to support.\n\nHer arrival also gave Elizabeth a problem with no easy answer. If she helped Mary to get back her throne, she would upset the Protestant lords in Scotland. If she let her go to France, the French might use her against England. Elizabeth kept her under guard, but this did not stop trouble. In 1569 there was a plan for Mary to marry the Duke of Norfolk, and then the northern earls rebelled. Mary was a main cause of both.\n\nHowever, there had been other great dangers. In 1559 and 1560 there were French troops in Scotland. Mary was then queen of France as well as Scotland, so the French had a reason to invade England. Elizabeth had little money and a weak army. The danger ended only when the Treaty of Edinburgh was signed in 1560 and the French left.\n\nThe succession was another danger. In 1562 Elizabeth caught smallpox and nearly died. She had no children and had not named an heir. If she had died, different groups might have fought a civil war over the throne.\n\nOverall, I agree to a large extent. The French threat and the smallpox were very dangerous, but both passed quickly. Mary's arrival was worse because it was a danger that stayed. It also joined several problems together, because religion, the succession and foreign enemies could all be linked to her. The revolt of 1569 showed that this could turn into real fighting.")

T.essay(CHALLENGES, "The work of Walsingham's spies was the main reason why plots against Elizabeth failed in the years 1571 to 1586.",
    ("Secret letters", "Loyal Catholics"),
    ["Walsingham's agents watched Francis Throckmorton for months and found papers at his house, so the plot of 1583 was stopped before any invasion",
     "his agents read the letters hidden in beer barrels in 1586, so he knew what Babington was planning from an early stage",
     "his code breakers could read secret messages, which gave the proof that was needed to put plotters and Mary on trial",
     "he had informers in many towns and in other countries, so it was hard for plotters to keep their plans secret",
     "harsh punishments and torture were used on people who were caught, which gave information and frightened others away from plotting"],
    ["the Ridolfi Plot of 1571 was uncovered mainly by William Cecil, with the help of warnings from other people, so Walsingham's network cannot explain why every plot failed",
     "most English Catholics stayed loyal to Elizabeth, so the plotters never had enough support for a rising",
     "foreign help did not arrive, because Philip II was careful and did not want to send an army unless Elizabeth was already dead or removed",
     "the plotters made mistakes, such as Ridolfi talking too freely and Babington writing the plan down in a letter to Mary",
     "Mary, Queen of Scots, was kept under close guard, so plotters could not easily free her or make plans with her",
     "strict laws against Catholic priests and people who hid them, such as those of 1581 and 1585, made it harder for plotters to find help"],
    "Walsingham's spies were very important. In 1583 his agents watched Francis Throckmorton for about six months. They then searched his house and found papers about a plan for the Duke of Guise to invade. Because Throckmorton was arrested in time, the invasion never happened.\n\nThe Babington Plot of 1586 is even stronger evidence. Letters to Mary, Queen of Scots, were hidden in beer barrels, but Walsingham had set up this route so that he could read them. His code breaker, Thomas Phelippes, worked out what they said. This meant that Walsingham knew about the plan to murder Elizabeth, and he could wait until he had enough proof to arrest everyone, including Mary.\n\nHowever, spies were not the only reason. The Ridolfi Plot of 1571 was discovered mainly by William Cecil, before Walsingham became Secretary of State in 1573. Ridolfi had also talked about his plans to too many people. This shows that plots could fail because the plotters were careless.\n\nThe plots also lacked support. All three needed help from abroad, but Philip II was cautious. In 1571 the Duke of Alba had doubts about the plan, and his army never came. There was no big Catholic rising either, because most Catholics in England were loyal to the queen or did not want to risk their lives. Without an army or a large rising, the plotters could not have taken control of the country.\n\nOverall, I agree with the statement to some extent. The lack of support at home and abroad meant that an invasion was never very likely. However, one person with a weapon could have killed Elizabeth without an army, as happened to William of Orange in 1584. Only good information could stop that, so Walsingham's spies were the main reason why the later and most dangerous plots failed.")

T.essay(CHALLENGES, "The Revolt of the Northern Earls was a more serious threat to Elizabeth than the plots of 1571 to 1586.",
    ("The capture of Durham", "The Babington Plot"),
    ["the revolt was a real armed rising with several thousand rebels, while the plots were stopped before any fighting began",
     "it was led by two powerful earls, who could call on their tenants to fight, so it had more support in England than the later plots",
     "the rebels took control of Durham and captured Barnard Castle, so for a few weeks the queen lost control of part of her country",
     "the government was so worried that Mary, Queen of Scots, was moved south to Coventry and hundreds of rebels were executed afterwards",
     "it helped to persuade the Pope to excommunicate Elizabeth in 1570, so it led to more danger from Catholics in later years"],
    ["the plots aimed to murder or overthrow Elizabeth, so just one success would have ended her reign straight away",
     "the plots involved foreign powers such as Spain and the Duke of Guise, so they could have led to an invasion",
     "the revolt had little support outside the north and collapsed when the royal army came near, so it was weaker than it looked",
     "the Spanish help that the rebels hoped for in 1569 never came, so they had no chance of beating the queen's larger army",
     "the plots kept happening over 15 years and came at a time when relations with Spain were getting worse, so the danger was longer lasting"],
    "The Revolt of the Northern Earls was a serious threat because it was a real rising. In November 1569 the earls of Northumberland and Westmorland gathered several thousand men. They took Durham, held Mass in the cathedral and then captured Barnard Castle. For a few weeks Elizabeth had lost control of part of the north. None of the later plots got as far as this, because they were all discovered before any fighting started.\n\nThe way the government reacted also shows how serious it was. Mary, Queen of Scots, was moved to Coventry so that the rebels could not free her. Afterwards hundreds of rebels were executed as a warning. The revolt also had lasting effects, because the Pope excommunicated Elizabeth in 1570 to encourage English Catholics to turn against her.\n\nHowever, the revolt had weaknesses. Most Catholic nobles in other areas did not join in, and Spanish help never arrived. When a large royal army marched north, the earls fled to Scotland. This suggests that it was unlikely to remove Elizabeth.\n\nThe later plots were dangerous in a different way. Ridolfi in 1571, Throckmorton in 1583 and Babington in 1586 all hoped for foreign troops. Spain was a stronger enemy than the two earls. The Babington Plot also planned to murder Elizabeth. She had no heir, so her death could have put Mary on the throne or started a civil war. It would have needed only a few men, not thousands.\n\nOverall, I disagree with the statement. The revolt caused more fighting, but it was local and the government had a much bigger army. The plots were more serious because they mixed murder with the chance of a foreign invasion. They were stopped mainly because of good spying, while the revolt fell apart because it did not have enough support.")

T.essay(CHALLENGES, "English ships and tactics were the main reason why the Spanish Armada was defeated in 1588.",
    ("Fireships", "The Duke of Parma"),
    ["fireships sent into the Spanish fleet near Calais made captains cut their anchors, so the Armada's strong formation was broken",
     "newer English ships were faster and easier to turn, so they could attack without letting the Spanish get close enough to board them",
     "English guns could be reloaded more quickly, so they did more damage to Spanish ships at the Battle of Gravelines",
     "English sailors had experienced leaders such as Lord Howard, Drake and Hawkins, who made good decisions during the fighting",
     "Drake's raid on Cadiz in 1587 destroyed ships and supplies, so the Armada sailed a year late and with poorer equipment"],
    ["Philip II's plan depended on meeting the Duke of Parma's army in the Netherlands, but it was not ready, so the invasion could not happen",
     "the Spanish leader, the Duke of Medina Sidonia, had little experience of war at sea and had told Philip that he was not the right man",
     "the Armada's food and water went bad on the voyage, so its crews became weak and ill",
     "strong winds blew the Armada into the North Sea, so it could not go back to collect Parma's army",
     "storms wrecked many ships off Scotland and Ireland on the way home, so the weather caused more losses than the battles did"],
    "English ships and tactics were very important. The newer English ships were faster and easier to turn than the large Spanish ones. This meant that the English could fire from a distance and stay away from the Spanish soldiers, who wanted to climb on board and fight. English guns could also be reloaded more quickly.\n\nThe best tactic was the use of fireships. When the Armada was anchored near Calais, the English sent eight burning ships towards it at night. The Spanish panicked, cut their anchors and lost their strong formation. The next day, at the Battle of Gravelines, the English were able to attack the scattered ships and do serious damage. This stopped the Armada from protecting an invasion.\n\nHowever, Spanish mistakes also mattered. Philip's plan was for the Armada of about 130 ships to meet the Duke of Parma's army in the Netherlands and take it across the sea. Messages were slow, so Parma was not ready when the fleet arrived. This left the Armada waiting at Calais, where it was easy to attack. Its leader, Medina Sidonia, had little experience at sea, and much of the food had gone bad.\n\nThe weather played a part too. Strong winds pushed the Spanish into the North Sea, so they had to sail home around Scotland and Ireland. Storms there wrecked many ships and killed thousands of men.\n\nOverall, I agree with the statement. The storms turned a defeat into a disaster, but the Armada had already failed to collect Parma's army by then. The Spanish plan was weak, but it was English tactics that took advantage of this. Without the fireships, the Armada might have stayed in formation near Calais until Parma's men were ready, so these tactics were the most important reason.")

T.essay(CHALLENGES, "English sailors did more harm to Spain than English soldiers did in the years 1572 to 1588.",
    ("Francis Drake", "The Earl of Leicester"),
    ["Drake attacked Spanish treasure in Panama in 1572 and 1573, so Spain lost silver that it needed to pay for its armies",
     "on his voyage of 1577 to 1580 Drake captured a fortune from Spanish ships and ports, which showed that even the Pacific was not safe for Spain",
     "in 1585 and 1586 Drake raided Spanish towns in the Caribbean, such as Santo Domingo and Cartagena, so Spain had to spend more on defending its empire",
     "the raid on Cadiz in 1587 destroyed ships and supplies, so Philip II had to delay the Armada by a year",
     "the English fleet stopped the Armada in 1588, so it ended Philip's plan to invade England that year"],
    ["Elizabeth sent more than 7,000 soldiers to the Netherlands in 1585, which helped the Dutch to keep fighting, so a large Spanish army was kept busy there",
     "English and Dutch troops held ports such as Flushing and Ostend, so the Duke of Parma did not have a good deep harbour for the Armada in 1588",
     "raids by sailors were often small and did not last, so Spain could rebuild its fleet and still get treasure from America",
     "raids by sailors also made Philip more determined to attack England, so they did not weaken him in the way that Elizabeth hoped"],
    "English sailors did a great deal of harm to Spain. In 1572 and 1573 Drake attacked Panama and captured Spanish silver. On his voyage of 1577 to 1580 he took even more, including treasure from a ship nicknamed the Cacafuego. Philip II used silver from America to pay his armies, so these losses hurt him. They also made Spain look weak, because Drake had reached places where the Spanish had thought they were safe.\n\nThe harm became more serious once the two countries were at war. In 1585 and 1586 Drake raided Santo Domingo and Cartagena in the Caribbean. In 1587 he attacked Cadiz and destroyed about 30 ships along with supplies. This delayed the Armada by a year. In 1588 the English fleet then broke up the Armada and stopped the invasion.\n\nEnglish soldiers had less success. The Earl of Leicester took an army to the Netherlands in 1585, but he argued with the Dutch and did not have enough money to pay his men. He did not win back much land, and the Duke of Parma captured the port of Sluys in 1587.\n\nHowever, the soldiers did have some effect. They helped the Dutch to keep fighting, so Spain had to go on paying for a large army. English and Dutch troops also held ports such as Flushing and Ostend. This meant that Parma had no deep harbour where the Armada could safely meet him. In contrast, some raids by sailors did only short-term damage, and they made Philip more determined to invade.\n\nOverall, I agree with the statement. The soldiers were useful because they kept Spain busy, but they mainly stopped things from getting worse. Sailors took Spain's money, ruined its supplies and defeated its greatest fleet, so they did much more direct harm.")

T.essay(SOCIETY, "The chance to make money was the main reason for English voyages of exploration in the years 1558 to 1588.",
    ("New trade", "Better ships and maps"),
    ["merchants needed new places to sell goods, because wars and quarrels had damaged the cloth trade with the Netherlands",
     "goods such as spices, silk and furs could be sold for high prices, so merchants were willing to pay for voyages",
     "Spanish ships carried silver from America, so sailors such as Drake could make a fortune by attacking them",
     "the queen and her courtiers invested in voyages and took a share of the profits, which shows that even the government hoped to get rich",
     "John Hawkins made large profits in the 1560s by selling enslaved Africans in the Spanish colonies, which led others to invest in his voyages"],
    ["ships were better designed, with improved sails and steering, so long voyages became safer and more possible",
     "new maps and instruments such as the astrolabe helped sailors to work out where they were, so they were more confident about crossing oceans",
     "England wanted to weaken Spain, so voyages were a way to attack Spanish power without a full war",
     "Protestants such as Raleigh's supporters wanted colonies in America, so that Catholic Spain would not control the whole continent",
     "some young gentlemen went for adventure and fame, and they were encouraged by printed stories of earlier voyages"],
    "Money was a very important reason for the voyages. English merchants had sold most of their cloth through the Netherlands, but this trade was damaged by quarrels with Spain from the late 1560s. They needed new markets, and goods such as spices and silk could be sold for a large profit. This is why merchants were ready to pay for ships.\n\nSailors could also get rich from Spain's empire. In 1579 Drake captured a Spanish treasure ship, and he came home in 1580 with a huge fortune. Elizabeth was given a large share. John Hawkins had made money in the 1560s in a terrible way, by selling enslaved Africans in Spanish colonies. Both examples show that profit attracted sailors and rich investors.\n\nHowever, better technology was also needed. Ships had improved sails and steering, so they could sail further and more safely. Instruments such as the astrolabe helped sailors to work out how far north or south they were, and maps were becoming more accurate. People had always wanted money, so these changes help to explain why the voyages grew in this period.\n\nRivalry with Spain was another reason. Spain was Catholic and had become powerful because of its American empire. Raiding its ships was a way to weaken it. Raleigh's plan for a colony in Virginia in 1585 was partly meant to give England a base in America, so that Spain would not control everything.\n\nOverall, I agree with the statement. Better ships and maps made long voyages possible, but they do not explain why people wanted to go. Rivalry with Spain did matter, but even this was closely linked to money, because the best way to hurt Philip II was to take his silver. Most voyages needed investors, and they paid because they hoped for a profit.")

T.essay(SOCIETY, "Education in England helped only the rich in the years 1558 to 1588.",
    ("Private tutors", "Petty schools"),
    ["children of the nobility were taught at home by private tutors, so they learned languages and other subjects that poor families could not pay for",
     "universities at Oxford and Cambridge cost a lot of money, so most students came from families with money",
     "children of labourers had to work from an early age, so most of them did not go to school and could not read or write",
     "grammar schools mostly took the sons of gentry, merchants and yeoman farmers, and taught Latin, which was of little use to a farm worker",
     "even schools that did not charge for lessons often expected families to pay for things such as books, paper or candles, so poor families could not afford them"],
    ["some grammar schools gave free places to clever boys from poorer families, so a few could move up in society",
     "petty schools and dame schools taught younger children to read, often for a small fee, so some families who were not rich could use them",
     "craftsmen's sons learned a trade through apprenticeships, so they gained useful skills without going to a grammar school",
     "new grammar schools were set up in many towns, so more sons of merchants and craftsmen could get an education than before",
     "Protestants wanted people to read the Bible in English, so reading was encouraged for more people than just the rich",
     "being a girl mattered as well as being poor, because even rich girls could not go to university, so education did not help all of the rich equally"],
    "There is a lot of evidence that education mainly helped the rich. Children of the nobility were taught at home by private tutors. They studied languages such as Latin and French, and boys also learned skills such as fencing and riding. This prepared them for life at court. Poor families could not pay for this. Most labourers' children had to work from a young age to help their parents, so they did not go to school and could not read or write.\n\nUniversity was also out of reach for most people. Oxford and Cambridge were expensive, and most students came from families with money.\n\nHowever, education was not only for the very rich. More grammar schools were being set up in this period. Their pupils were often the sons of merchants, yeoman farmers and craftsmen, who were comfortable but not noble. Some schools also gave free places to clever boys from poorer homes. This gave a small number of them a chance to move up in society.\n\nThere were other kinds of learning too. Petty schools, often run in a teacher's home, taught young boys to read and write, and dame schools taught some girls. Boys could also become apprentices. They trained with a master for about seven years and learned a trade, so they could earn a living. Protestants believed that people should read the Bible, which encouraged reading among ordinary families.\n\nOverall, I agree only partly. The very poor gained almost nothing and the rich gained the most. However, the word 'only' is too strong, because the biggest change was for people in the middle, such as merchants and craftsmen. They had more schools to choose from than before, and reading and trade skills helped them to do better.")

T.essay(SOCIETY, "In the years 1558 to 1588 the way people spent their leisure time depended mainly on how rich they were.",
    ("Hunting", "The theatre"),
    ["hunting and hawking were mostly for the nobility and gentry, because they needed land, horses or trained birds",
     "real tennis and fencing were mainly played by rich men, who had the money for the space, equipment and lessons",
     "football was mainly played by ordinary working men, and it was so rough that gentlemen usually kept away from it",
     "rich people had more free time, while working people mostly had only Sundays and holy days, so money affected how much leisure they had",
     "at the theatre rich people paid for seats in the galleries while the poorest stood in the yard, so money still separated people"],
    ["people of all classes went to the theatre, because standing in the yard cost only about a penny",
     "rich and poor people both enjoyed watching cruel sports such as bear-baiting and cock-fighting, and both gambled on them",
     "being a man or a woman mattered, because women did not usually take part in sports such as football, wrestling or fencing, even if they were rich",
     "religion made a difference, because strict Puritans stayed away from plays and thought that sport on Sundays was sinful",
     "music and dancing were enjoyed by everyone, even though rich and poor did them in different places and styles"],
    "Money made a big difference to leisure. The nobility and gentry enjoyed hunting deer and hawking, which needed land, horses and trained birds. Rich men also played real tennis and learned fencing. Ordinary people could not afford these. Working men played football instead, which was a violent game with few rules, and gentlemen usually kept away from it.\n\nRich people also had more time. Most labourers worked long days for six days a week, so they had only Sundays and holy days for fun. This shows that wealth affected how often people could enjoy themselves, as well as what they did.\n\nHowever, some activities were shared. The Theatre opened in London in 1576 and The Curtain opened a year later. Ordinary people could stand in the yard for about a penny, while richer people sat in the galleries. They were separated by price, but they watched the same play. Bear-baiting and cock-fighting were also popular with all classes, and Elizabeth herself enjoyed bear-baiting.\n\nOther things mattered as well as money. Women did not usually take part in sports such as football or fencing. Rich women might hunt or play music, but they had fewer choices than rich men. Religion was important too. Strict Puritans believed that plays were sinful and that Sunday should be kept for prayer, so they avoided activities that other people with the same money enjoyed.\n\nOverall, I agree with the statement. The theatre and cruel sports brought rich and poor together, but even there the rich paid for better places. Being a woman or a Puritan did limit some people. However, money decided what most people could take part in and how much free time they had, so it had the widest effect.")
