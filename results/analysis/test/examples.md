# Examples

We use our main system with each model.

## Qwen3.5-2B (RAG per_question hybrid-bge-small+bge-m3, k=5)

### Answer retrieved but the model is wrong (62 questions)

- **Who was the King of Libya who was overthrown by a military coupled by Colonel Qaddafi in 1969?** (odql_9121)
  - gold: IDRIS I
  - RAG: King Idris I (F1 = 0.80)
  - closed-book: Muammar Gaddafi
- **Mallard, Mandarin, Red-crested Pochard, Teal, Muscovy and Eider are all types of what?** (qw_5633)
  - gold: Duck
  - RAG: Waterfowl (F1 = 0.00)
  - closed-book: Waterfowl
- **What is the name of 'Jim Hacker's' department in the TV comedy, 'Yes Minister'?** (odql_2550)
  - gold: ADMINISTRATIVE AFFAIRS
  - RAG: Department of Administrative Affairs (F1 = 0.67)
  - closed-book: Ministry of Health
- **Charcot-Marie-Tooth disease is an inherited muscle wasting disease affecting which part of the body?** (odql_12631)
  - gold: The legs
  - RAG: Peripheral nervous system (F1 = 0.00)
  - closed-book: Muscles
- **"Whose motto is ""Je Maintiendrai""?"** (qw_10253)
  - gold: The Netherlands
  - RAG: Orange-Nassau (F1 = 0.00)
  - closed-book: Napoleon Bonaparte

### Answer not retrieved but the model is right (3 questions)

- **What is the next in the series: Carboniferous, Permian, Triassic, Jurassic ?** (qw_516)
  - gold: Cretaceous
  - RAG: Cretaceous (F1 = 1.00)
  - closed-book: Cretaceous
- **What name is given to a positive whole number that can only be divided by 1 or itself?** (qw_4244)
  - gold: Prime
  - RAG: Prime number (F1 = 1.00)
  - closed-book: Prime number
- **Who gave his name to the scientific law that states that the pressure of a gas is inversely proportional to its volume at constant temperature?** (sfq_13685)
  - gold: Robert Boyle
  - RAG: Robert Boyle (F1 = 1.00)
  - closed-book: Boyle

### Retrieval helps (150 questions)

- **The statue of the 'Little Mermaid' is in the harbour of which city?** (sfq_22593)
  - gold: Copenhagen
  - RAG: Copenhagen (F1 = 1.00)
  - closed-book: Venice
- **Who wounded Achilles in the heel, leading to his death?** (sfq_4319)
  - gold: PARIS
  - RAG: Paris (F1 = 1.00)
  - closed-book: Troy
- **The 'Scharnhorst' and the 'Prinz Eugen' defied the Royal Navy to sail the length of the English Channel when escaping from Breste in 1942. Which other German battlecruiser was involved in the escape?** (odql_3451)
  - gold: 'GNEISENAU'
  - RAG: Gneisenau (F1 = 1.00)
  - closed-book: König Wilhelm
- **Tybalt is a character in which of Shakespeare's plays?** (sfq_13224)
  - gold: ROMEO AND JULIET
  - RAG: Romeo and Juliet (F1 = 1.00)
  - closed-book: Hamlet
- **Oct 21, 1797 saw the launching of the frigate known as Old Ironsides. By what official name is she known?** (qg_3854)
  - gold: USS Constitution
  - RAG: USS Constitution (F1 = 1.00)
  - closed-book: HMS Old Ironsides

### Retrieval hurts (14 questions)

- **Weighing-in at up 48 stone, who wrestled under the ring-name Giant Haystacks?** (dpql_3492)
  - gold: Martin Ruane
  - RAG: Martin Austin Ruane (F1 = 0.80)
  - closed-book: Giant Haystacks
- **The island of Taiwan is off the coast of where?** (qw_6502)
  - gold: China
  - RAG: Mainland China (F1 = 0.67)
  - closed-book: China
- **Who became US President John Kennedy’s Vice President in 1961?** (qb_3648)
  - gold: Lyndon B Johnson
  - RAG: Richard Nixon (F1 = 0.00)
  - closed-book: Lyndon B. Johnson
- **Vermillion is a shade of which colour?** (bb_338)
  - gold: Red
  - RAG: Orange-red (F1 = 0.67)
  - closed-book: Red
- **Which modern musical instrument was developed from the shawm?** (sfq_11011)
  - gold: Oboe
  - RAG: Bassoon (F1 = 0.00)
  - closed-book: Oboe

## Qwen3.5-4B (RAG per_question hybrid-bge-small+bge-m3, k=5)

### Answer retrieved but the model is wrong (49 questions)

- **What is the name of the parson mentioned in the lyrics of the Christmas carol "Winter Wonderland"?** (qg_4628)
  - gold: Brown
  - RAG: Parson Brown (F1 = 0.67)
  - closed-book: Father Time
- **In our solar system, the sun is composed of mostly which gas?** (qb_7781)
  - gold: Hydrogen
  - RAG: Hydrogen and helium (F1 = 0.50)
  - closed-book: Hydrogen
- **Nouakchott is the capital of which Islamic African republic?** (odql_3663)
  - gold: MAURETANIA
  - RAG: Mauritania (F1 = 0.00)
  - closed-book: Mauritania
- **"What was special about ""The Daily Courant"" that appeared in the early 18th century?"** (qw_3445)
  - gold: First daily newspaper
  - RAG: It was the first daily newspaper in London (F1 = 0.60)
  - closed-book: First English newspaper
- **Green plover and peewit are alternative names for which British bird?** (sfq_19847)
  - gold: Lapwing
  - RAG: Northern lapwing (F1 = 0.67)
  - closed-book: Curlew

### Answer not retrieved but the model is right (2 questions)

- **What name is given to a positive whole number that can only be divided by 1 or itself?** (qw_4244)
  - gold: Prime
  - RAG: Prime number (F1 = 1.00)
  - closed-book: Prime number
- **Who gave his name to the scientific law that states that the pressure of a gas is inversely proportional to its volume at constant temperature?** (sfq_13685)
  - gold: Robert Boyle
  - RAG: Robert Boyle (F1 = 1.00)
  - closed-book: Boyle

### Retrieval helps (102 questions)

- **Terry Molloy, David Gooderson and Julian Bleach have all portrayed which villain in the UK television series Dr Who?** (qb_8261)
  - gold: Davros
  - RAG: Davros (F1 = 1.00)
  - closed-book: The Master
- **Which French composer wrote the symphonic poem 'The Sorcerer's Apprentice'?** (odql_13000)
  - gold: PAUL DUKAS
  - RAG: Paul Dukas (F1 = 1.00)
  - closed-book: Ralph Vaughan Williams
- **What is a group of ferrets called?** (qb_4325)
  - gold: A business
  - RAG: A business (F1 = 1.00)
  - closed-book: A ferret family
- **Who were the first ever winners of the FA Cup, in 1872?** (odql_4052)
  - gold: WANDERERS
  - RAG: Wanderers (F1 = 1.00)
  - closed-book: Stoke Moor
- **"In which "" Star Wars"" episode does Anakin Skywalker transform into the black-suited Darth Vader?"** (qw_14447)
  - gold: Episode III: Revenge of the Sith
  - RAG: Revenge of the Sith (F1 = 1.00)
  - closed-book: Episode IV: A New Hope

### Retrieval hurts (17 questions)

- **To whom was Bob Dylan supposed to be singing It Ain’t Me Babe** (bt_189)
  - gold: Joan Baez
  - RAG: Suze Rotolo (F1 = 0.00)
  - closed-book: Joan Baez
- **What type of creature is a margay ?** (wh_4195)
  - gold: (Wild) CAT
  - RAG: Small cat (F1 = 0.50)
  - closed-book: Wild cat
- **An enclave nation is (What?) by another nation?** (bb_5532)
  - gold: Surrounded
  - RAG: controlled (F1 = 0.00)
  - closed-book: Surrounded
- **Lent (Latin Quadragesima) is traditionally a Christian religious fast of how many days?** (bb_6957)
  - gold: 40
  - RAG: 40 days (F1 = 0.67)
  - closed-book: 40
- **Which acid is contained in Grapes?** (odql_10620)
  - gold: TARTARIC ACID
  - RAG: Tartaric, malic, and citric acids (F1 = 0.29)
  - closed-book: Tartaric acid

## gemma-4-E2B-it (RAG per_question hybrid-bge-small+bge-m3, k=5)

### Answer retrieved but the model is wrong (61 questions)

- **The Scottish football club Ferranti Thistle joined the Scottish Football League in 1974 as Meadowbank Thistle; in 1995 they relocated and changed their name to what?** (sfq_7091)
  - gold: Livingston
  - RAG: Livingston F.C (F1 = 0.50)
  - closed-book: Thistle
- **Actor Norman Painting died in November 2009, which part in a log running radio series did he make his own?** (sfq_8996)
  - gold: PHIL ARCHER
  - RAG: The Archers (F1 = 0.00)
  - closed-book: The Hitchhiker's Guide to the Galaxy
- **If you had two eight enders in one bonspiel what are you playing** (bt_2207)
  - gold: Curling
  - RAG: Eight enders (F1 = 0.00)
  - closed-book: Double-header
- **Which country was the birthplace of Henry V111’s first wife Catherine Of Aragon ?** (wh_3819)
  - gold: SPAIN
  - RAG: England (F1 = 0.00)
  - closed-book: England
- **What is the most popular ice cream flavor in America?** (jp_2516)
  - gold: Vanilla
  - RAG: Vanilla and chocolate (F1 = 0.50)
  - closed-book: Vanilla

### Answer not retrieved but the model is right (1 questions)

- **What name is given to a positive whole number that can only be divided by 1 or itself?** (qw_4244)
  - gold: Prime
  - RAG: Prime number (F1 = 1.00)
  - closed-book: Prime number

### Retrieval helps (109 questions)

- **The songs 'My Funny Valentine' and 'The Lady is a Tramp' were first featured in which Rodgers & Hart musical?** (sfq_8018)
  - gold: BABES IN ARMS
  - RAG: Babes in Arms (F1 = 1.00)
  - closed-book: Show Boat
- **Green plover and peewit are alternative names for which British bird?** (sfq_19847)
  - gold: Lapwing
  - RAG: Lapwing (F1 = 1.00)
  - closed-book: Green sandpiper
- **"In the James Bond film ""Goldfinger"" who played Bond girl Pussy Galore?"** (qw_6676)
  - gold: Honor Blackman
  - RAG: Honor Blackman (F1 = 1.00)
  - closed-book: Golden Globe
- **The 1987 film ‘Cry Freedom’ is a biographical drama about which South African civil rights leader?** (qb_370)
  - gold: Steve Biko
  - RAG: Steve Biko (F1 = 1.00)
  - closed-book: Nelson Mandela
- **Everton FC beat Rapid Vienna in the Final of the European Cup Winners Cup, what year?** (qf_1082)
  - gold: 1985
  - RAG: 1985 (F1 = 1.00)
  - closed-book: 1970

### Retrieval hurts (18 questions)

- **Where is the human body do you find the hammer, anvil, and stirrup?** (qg_3242)
  - gold: The ear
  - RAG: Middle ear (F1 = 0.67)
  - closed-book: Ear
- **Who first drew Mickey Mouse when ?Disney first supplied the voice?** (tc_2090)
  - gold: Ub Iwerks
  - RAG: Hugh Harman (F1 = 0.00)
  - closed-book: Ub Iwerks
- **What is the Milky Way?** (tc_3130)
  - gold: The local galaxy
  - RAG: A barred spiral galaxy (F1 = 0.40)
  - closed-book: Our galaxy
- **What is the most popular ice cream flavor in America?** (jp_2516)
  - gold: Vanilla
  - RAG: Vanilla and chocolate (F1 = 0.50)
  - closed-book: Vanilla
- **What do we call the vegetable called the rutabaga in America?** (sfq_10031)
  - gold: Swede
  - RAG: Yellow turnip (F1 = 0.00)
  - closed-book: Swede
