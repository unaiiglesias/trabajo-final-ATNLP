# Examples

We use our main system with each model.

## Qwen3.5-2B (RAG full hybrid-bge-small+bge-m3, k=10)

### Answer retrieved but the model is wrong (65 questions)

- **What is the name of 'Jim Hacker's' department in the TV comedy, 'Yes Minister'?** (odql_2550)
  - gold: ADMINISTRATIVE AFFAIRS
  - RAG: Department of Administrative Affairs (F1 = 0.67)
  - closed-book: Ministry of Health
- **Who was the Liberal Prime Minister of Great Britain from 1855 to 1858?** (odql_4218)
  - gold: PALMERSTON
  - RAG: The Viscount Palmerston (F1 = 0.67)
  - closed-book: William Ewart Gladstone
- **Which company were responsible for the production of the Spitfire?** (qz_4706)
  - gold: Supermarine
  - RAG: Vickers-Armstrongs (F1 = 0.00)
  - closed-book: De Havilland
- **The Council of Trent in the 16th century was held between believers of what religious faith?** (qw_15678)
  - gold: Christianity
  - RAG: Roman Catholic (F1 = 0.00)
  - closed-book: Catholic
- **What do you practice in a dojo?** (qg_2013)
  - gold: Martial Arts
  - RAG: Martial arts training (F1 = 0.80)
  - closed-book: Kung Fu

### Answer not retrieved but the model is right (0 questions)


### Retrieval helps (150 questions)

- **The statue of the 'Little Mermaid' is in the harbour of which city?** (sfq_22593)
  - gold: Copenhagen
  - RAG: Copenhagen (F1 = 1.00)
  - closed-book: Venice
- **Which actress played The Sculptress on TV?** (sfq_4164)
  - gold: PAULINE QUIRKE
  - RAG: Pauline Quirke (F1 = 1.00)
  - closed-book: Lily Tomlin
- **Which geological period is named after an ancient tribe which once inhabited South Wales?** (odql_3793)
  - gold: Silurian
  - RAG: Silurian (F1 = 1.00)
  - closed-book: Celtic
- **Tybalt is a character in which of Shakespeare's plays?** (sfq_13224)
  - gold: ROMEO AND JULIET
  - RAG: Romeo and Juliet (F1 = 1.00)
  - closed-book: Hamlet
- **Oct 21, 1797 saw the launching of the frigate known as Old Ironsides. By what official name is she known?** (qg_3854)
  - gold: USS Constitution
  - RAG: USS Constitution (F1 = 1.00)
  - closed-book: HMS Old Ironsides

### Retrieval hurts (14 questions)

- **Vermillion is a shade of which colour?** (bb_338)
  - gold: Red
  - RAG: Orange-red (F1 = 0.67)
  - closed-book: Red
- **The island of Taiwan is off the coast of where?** (qw_6502)
  - gold: China
  - RAG: Mainland China (F1 = 0.67)
  - closed-book: China
- **Weighing-in at up 48 stone, who wrestled under the ring-name Giant Haystacks?** (dpql_3492)
  - gold: Martin Ruane
  - RAG: Martin Austin Ruane (F1 = 0.80)
  - closed-book: Giant Haystacks
- **Generally the standard steps per minute for a military 'quick march' pace is?** (bb_3981)
  - gold: 120
  - RAG: 120 beats per minute (F1 = 0.40)
  - closed-book: 120
- **What is the flavouring of the liqueur Amaretto?** (sfq_15907)
  - gold: Almond
  - RAG: Almonds, apricot kernels, or both (F1 = 0.33)
  - closed-book: Almond

## Qwen3.5-4B (RAG full hybrid-bge-small+bge-m3, k=10)

### Answer retrieved but the model is wrong (51 questions)

- **What do you practice in a dojo?** (qg_2013)
  - gold: Martial Arts
  - RAG: Martial arts and meditation (F1 = 0.67)
  - closed-book: Martial arts
- **What is the minimum legal age for a female to marry in Kuwait?** (qb_9573)
  - gold: 15 years
  - RAG: 15 (F1 = 0.67)
  - closed-book: 18
- **Which 2010 3D fantasy film, starring Sam Worthington and Liam Neeson, is loosely based on the Greek myth of 'Perseus'?** (odql_2833)
  - gold: 'CLASH OF THE TITANS'
  - RAG: Wrath of the Titans (F1 = 0.67)
  - closed-book: Clash of the Titans
- **"What was special about ""The Daily Courant"" that appeared in the early 18th century?"** (qw_3445)
  - gold: First daily newspaper
  - RAG: It was the first British daily newspaper (F1 = 0.67)
  - closed-book: First English newspaper
- **Which river rises in Huyton and meets the coast at Hightown?** (sfq_17520)
  - gold: ALT
  - RAG: River Alt (F1 = 0.67)
  - closed-book: River Ribble

### Answer not retrieved but the model is right (0 questions)


### Retrieval helps (100 questions)

- **Who wrote the children's books 'Pigeon Post' and 'Coot Club'?** (odql_9743)
  - gold: ARTHUR RANSOME
  - RAG: Arthur Ransome (F1 = 1.00)
  - closed-book: Lynne Murray Barton
- **From which film, for which Chaplin film wrote the music, did Petula Clark have a Number One with 'This Is My Song'?** (odql_113)
  - gold: 'COUNTESS FROM HONG KONG'
  - RAG: A Countess from Hong Kong (F1 = 1.00)
  - closed-book: A Night in Cadenhead
- **Which song was a UK number one for Terry Jacks in 1974 and for Westlife in 1999?** (dpql_5071)
  - gold: Seasons in the Sun
  - RAG: Seasons in the Sun (F1 = 1.00)
  - closed-book: Walking in the Rain
- **A second referendum is due to be held for which commonwealth to decide whether, among other options, to become the 51st state of the USA?** (qw_11987)
  - gold: Puerto Rico
  - RAG: Puerto Rico (F1 = 1.00)
  - closed-book: New Zealand
- **What is the nickname of the frontiersman Nathaniel Poe, played by Daniel Day Lewis, in the 1992, film ‘The Last of the Mohicans’?** (qb_8589)
  - gold: Hawkeye
  - RAG: Hawkeye (F1 = 1.00)
  - closed-book: Natty Bumppo

### Retrieval hurts (13 questions)

- **To whom was Bob Dylan supposed to be singing It Ain’t Me Babe** (bt_189)
  - gold: Joan Baez
  - RAG: Suze Rotolo (F1 = 0.00)
  - closed-book: Joan Baez
- **What type of creature is a margay ?** (wh_4195)
  - gold: (Wild) CAT
  - RAG: Small cat (F1 = 0.50)
  - closed-book: Wild cat
- **Which 2010 3D fantasy film, starring Sam Worthington and Liam Neeson, is loosely based on the Greek myth of 'Perseus'?** (odql_2833)
  - gold: 'CLASH OF THE TITANS'
  - RAG: Wrath of the Titans (F1 = 0.67)
  - closed-book: Clash of the Titans
- **Mallard, Mandarin, Red-crested Pochard, Teal, Muscovy and Eider are all types of what?** (qw_5633)
  - gold: Duck
  - RAG: Waterfowl (F1 = 0.00)
  - closed-book: Ducks
- **What do we call the vegetable called the rutabaga in America?** (sfq_10031)
  - gold: Swede
  - RAG: Swedish turnip (F1 = 0.00)
  - closed-book: Swede

## gemma-4-E2B-it (RAG full hybrid-bge-small+bge-m3, k=10)

### Answer retrieved but the model is wrong (66 questions)

- **Which country was the birthplace of Henry V111’s first wife Catherine Of Aragon ?** (wh_3819)
  - gold: SPAIN
  - RAG: Castile (F1 = 0.00)
  - closed-book: England
- **Whose cottage features in Constable's painting 'The Hay Wain'?** (sfq_12634)
  - gold: WILLY LOTT
  - RAG: Willy Lott's (F1 = 0.80)
  - closed-book: A farmer
- **Nouakchott is the capital of which Islamic African republic?** (odql_3663)
  - gold: MAURETANIA
  - RAG: Mauritania (F1 = 0.00)
  - closed-book: Mauritania
- **When suffix letters were first used on British car registration plates the letter was used for a calendar year, later, to suit the car industry, the letter changed on August 1 each year, which letter was consequently used for only seven months?** (sfq_6452)
  - gold: E
  - RAG: F (F1 = 0.00)
  - closed-book: Q
- **"What was special about ""The Daily Courant"" that appeared in the early 18th century?"** (qw_3445)
  - gold: First daily newspaper
  - RAG: First British daily newspaper (F1 = 0.86)
  - closed-book: It was a popular newspaper

### Answer not retrieved but the model is right (0 questions)


### Retrieval helps (107 questions)

- **Who was the choreographer of the dance troupe Hot Gossip?** (sfq_22920)
  - gold: Arlene Phillips
  - RAG: Arlene Phillips (F1 = 1.00)
  - closed-book: Bill T. Jones
- **Who gave his name to the scientific law that states that the pressure of a gas is inversely proportional to its volume at constant temperature?** (sfq_13685)
  - gold: Robert Boyle
  - RAG: Robert Boyle (F1 = 1.00)
  - closed-book: Boyle
- **Which disease of the central nervous system is named after the Englishman who wrote 'An Essay on the Shaking Palsy'?** (sfq_8956)
  - gold: Parkinson's Disease
  - RAG: Parkinson's disease (F1 = 1.00)
  - closed-book: Tabes Dorsalis
- **Green plover and peewit are alternative names for which British bird?** (sfq_19847)
  - gold: Lapwing
  - RAG: Lapwing (F1 = 1.00)
  - closed-book: Green sandpiper
- **Prince Philip, Duke of Edinburgh, was born on which island?** (qw_4320)
  - gold: Corfu
  - RAG: Corfu (F1 = 1.00)
  - closed-book: United Kingdom

### Retrieval hurts (16 questions)

- **Which hormone helps control ovulation?** (tc_2957)
  - gold: Luteinizing hormone
  - RAG: LH and FSH (F1 = 0.40)
  - closed-book: Luteinizing hormone
- **What is the flavouring of the liqueur Amaretto?** (sfq_15907)
  - gold: Almond
  - RAG: Almond or apricot (F1 = 0.50)
  - closed-book: Almond
- **What is the official language of the People's Republic of Bangladesh?** (qw_14685)
  - gold: Bengali
  - RAG: Bangla (F1 = 0.00)
  - closed-book: Bengali
- **Who first drew Mickey Mouse when ?Disney first supplied the voice?** (tc_2090)
  - gold: Ub Iwerks
  - RAG: Hugh Harman in 1925 (F1 = 0.00)
  - closed-book: Ub Iwerks
- **Where is the human body do you find the hammer, anvil, and stirrup?** (qg_3242)
  - gold: The ear
  - RAG: Middle ear (F1 = 0.67)
  - closed-book: Ear
