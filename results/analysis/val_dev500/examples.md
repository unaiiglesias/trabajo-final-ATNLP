# Examples

We use our main system with each model.

## Qwen3.5-2B (RAG full hybrid-bge-small+bge-m3, k=10)

### Answer retrieved but the model is wrong (124 questions)

- **What was the first film Alfred Hitchcock made in Hollywood?** (tc_966)
  - gold: Rebecca
  - RAG: Rebecca (1940) (F1 = 0.67)
  - closed-book: The 39 Steps
- **Who was born first, James Caan or Michael Douglas?** (tc_508)
  - gold: James Caan
  - RAG: Michael Douglas (F1 = 0.00)
  - closed-book: Michael Douglas
- **Which Swiss-born Californian first used an amplifier with a guitar?** (tc_878)
  - gold: Adolph Rickenbacker
  - RAG: Dick Dale (F1 = 0.00)
  - closed-book: Les Paul
- **What was Sean Penn's first movie?** (tc_1019)
  - gold: Taps
  - RAG: The Indian Runner (1991) (F1 = 0.00)
  - closed-book: The Departed
- **In which John Logie Baird invent television?** (tc_528)
  - gold: 1920s
  - RAG: 1925 (F1 = 0.00)
  - closed-book: 1926

### Answer not retrieved but the model is right (4 questions)

- **On a computer keyboard, which letter is between G ad J?** (tc_535)
  - gold: H
  - RAG: H (F1 = 1.00)
  - closed-book: H
- **In which decade was the Oral Roberts University founded at Tulsa?** (tc_753)
  - gold: 1960s
  - RAG: 1960s (F1 = 1.00)
  - closed-book: 1920s
- **What star sign is shared by peter Gabriel and Stevie Wonder?** (tc_1050)
  - gold: Taurus
  - RAG: Taurus (F1 = 1.00)
  - closed-book: Leo
- **How old was Laurel and Hardy producer Hal Roach when he died in 1992?** (tc_1090)
  - gold: 100
  - RAG: 100 (F1 = 1.00)
  - closed-book: 82

### Retrieval helps (257 questions)

- **Who wrote Riders of the Purple Sage?** (tc_744)
  - gold: Zane Gray
  - RAG: Zane Grey (F1 = 1.00)
  - closed-book: Robert A. Heinlein
- **Which rock star featured in Marvel's 50th issue of Marvel Premiere in 1979?** (tc_1071)
  - gold: Alice Cooper
  - RAG: Alice Cooper (F1 = 1.00)
  - closed-book: Tommy Lee Jones
- **Who was the third wife of the leader of China's Long March?** (tc_857)
  - gold: Jiang Qing
  - RAG: Jiang Qing (F1 = 1.00)
  - closed-book: Zhou Enlai
- **Carrasco international airport is in which country?** (tc_562)
  - gold: Uruguay
  - RAG: Uruguay (F1 = 1.00)
  - closed-book: Venezuela
- **In which country was Arnold Schwarzenegger born?** (tc_334)
  - gold: Austria
  - RAG: Austria (F1 = 1.00)
  - closed-book: USA

### Retrieval hurts (12 questions)

- **What was the Statue of Liberty originally called?** (tc_331)
  - gold: Liberty Enlightening the World
  - RAG: Bedloe's Island (F1 = 0.00)
  - closed-book: Liberty Enlightening the World
- **Which parallel was the truce line in the Korean War?** (tc_130)
  - gold: 38th Parallel
  - RAG: 38th (F1 = 0.67)
  - closed-book: 38th Parallel
- **In which decade was Arnold Schwarzenegger born?** (tc_85)
  - gold: 1950s
  - RAG: 1940s (F1 = 0.00)
  - closed-book: 1950s
- **What is the name of Kate Winslet's character in Titanic?** (tc_1112)
  - gold: Rose
  - RAG: Rose DeWitt Bukater (F1 = 0.50)
  - closed-book: Rose
- **"Which song starts, ""On a dark desert highway?"""** (tc_956)
  - gold: Hotel California
  - RAG: Love's Dear Yearning (F1 = 0.00)
  - closed-book: Hotel California

## Qwen3.5-4B (RAG full hybrid-bge-small+bge-m3, k=10)

### Answer retrieved but the model is wrong (101 questions)

- **Which company was responsible for the oil spill in New York harbor in 1990?** (tc_333)
  - gold: Exxon
  - RAG: ExxonMobil (F1 = 0.00)
  - closed-book: Amoco
- **On which Caribbean island did Princess Diana spend he first Christmas after her divorce was announced?** (tc_84)
  - gold: Barbuda
  - RAG: Saint Lucia (F1 = 0.00)
  - closed-book: Bermuda
- **Which British liner was sunk by a German submarine in 1915?** (tc_1030)
  - gold: Lusitania
  - RAG: RMS Lusitania (F1 = 0.67)
  - closed-book: HMS Hesperus
- **Where is the multinational Nestle based?** (tc_63)
  - gold: Switzerland
  - RAG: Vevey, Switzerland (F1 = 0.67)
  - closed-book: Switzerland
- **Who first funded Sesame Street?** (tc_934)
  - gold: Children's Television Workshop
  - RAG: Carnegie Foundation (F1 = 0.00)
  - closed-book: Carnegie Corporation of New York

### Answer not retrieved but the model is right (10 questions)

- **Cuscatlan international airport is in which country?** (tc_813)
  - gold: El Salvador
  - RAG: El Salvador (F1 = 1.00)
  - closed-book: El Salvador
- **What star sign is shared by peter Gabriel and Stevie Wonder?** (tc_1050)
  - gold: Taurus
  - RAG: Taurus (F1 = 1.00)
  - closed-book: Aries
- **On a computer keyboard, which letter is between G ad J?** (tc_535)
  - gold: H
  - RAG: H (F1 = 1.00)
  - closed-book: H
- **What are the international registration letters of a vehicle from Brunei?** (tc_581)
  - gold: BRU
  - RAG: BRU (F1 = 1.00)
  - closed-book: B
- **What year was the centenary of Arkansas joining the Union?** (tc_701)
  - gold: 1936
  - RAG: 1936 (F1 = 1.00)
  - closed-book: 1871

### Retrieval helps (202 questions)

- **Which duo had a 60s No 1 with A World Without Love?** (tc_546)
  - gold: Peter & Gordon
  - RAG: Peter and Gordon (F1 = 1.00)
  - closed-book: The Spencer Davis Group
- **Which comedian starred in the ABC sitcom Chicken Soup?** (tc_929)
  - gold: Jackie Mason
  - RAG: Jackie Mason (F1 = 1.00)
  - closed-book: Bill Cosby
- **What was Paul Newman's first movie?** (tc_971)
  - gold: The Silver Chalice
  - RAG: The Silver Chalice (F1 = 1.00)
  - closed-book: The Young Runaways
- **"What was the name of the ""girl with kaleidoscope eyes"" in a Beatles song?"** (tc_339)
  - gold: Lucy
  - RAG: Lucy (F1 = 1.00)
  - closed-book: Lucy in the Sky with Diamonds
- **How many times did tennis legend Jimmy Connors win the US Open in the 1970s?** (tc_896)
  - gold: Three
  - RAG: Three (F1 = 1.00)
  - closed-book: 5

### Retrieval hurts (14 questions)

- **How tall was Goliath, the Philistine giant slain by David with a stone hurled from a sling?** (tc_442)
  - gold: Six cubits and a span,
  - RAG: Six cubits and a span (9 ft) or four cubits and a span (6 ft) (F1 = 0.47)
  - closed-book: Six cubits and a span
- **What is the name of Kate Winslet's character in Titanic?** (tc_1112)
  - gold: Rose
  - RAG: Rose DeWitt Bukater (F1 = 0.50)
  - closed-book: Rose
- **What was the profession of New Yorker Garry Winogrand?** (tc_567)
  - gold: Photographer
  - RAG: Street photographer (F1 = 0.67)
  - closed-book: Photographer
- **Where was the peace treaty signed that brought World War I to an end?** (tc_279)
  - gold: Versailles
  - RAG: Paris (F1 = 0.00)
  - closed-book: Versailles
- **Where is the multinational Nestle based?** (tc_63)
  - gold: Switzerland
  - RAG: Vevey, Switzerland (F1 = 0.67)
  - closed-book: Switzerland

## gemma-4-E2B-it (RAG full hybrid-bge-small+bge-m3, k=10)

### Answer retrieved but the model is wrong (132 questions)

- **The VS-300 was a type of what?** (tc_24)
  - gold: Helicopter
  - RAG: Single-engine helicopter (F1 = 0.50)
  - closed-book: Jet fighter
- **What American city produces most of the egg rolls sold in grocery stores in the United States?** (tc_196)
  - gold: Houston Texas
  - RAG: China (F1 = 0.00)
  - closed-book: Baltimore
- **How many times did tennis legend Jimmy Connors win the US Open in the 1970s?** (tc_896)
  - gold: Three
  - RAG: Three times (F1 = 0.67)
  - closed-book: One time
- **Where in England was Dame Judi Dench born?** (tc_3)
  - gold: York
  - RAG: Yorkshire (F1 = 0.67)
  - closed-book: London
- **How is seriously rich Percy Miller better known?** (tc_1089)
  - gold: Master P
  - RAG: Third-richest figure in hip hop (F1 = 0.00)
  - closed-book: Actor

### Answer not retrieved but the model is right (8 questions)

- **In which decade did motor car pioneer Henry Ford die?** (tc_951)
  - gold: 1940s
  - RAG: 1940s (F1 = 1.00)
  - closed-book: 1910s
- **How old would Rocky Marciano have been had he lived to the end of the 20th century?** (tc_589)
  - gold: 76
  - RAG: 76 (F1 = 1.00)
  - closed-book: Around 60
- **How old was Laurel and Hardy producer Hal Roach when he died in 1992?** (tc_1090)
  - gold: 100
  - RAG: 100 (F1 = 1.00)
  - closed-book: 84
- **Which country does the airline Gronlandsfly come from?** (tc_592)
  - gold: Greenland
  - RAG: Greenland (F1 = 1.00)
  - closed-book: Greenland
- **On a computer keyboard, which letter is between G ad J?** (tc_535)
  - gold: H
  - RAG: H (F1 = 1.00)
  - closed-book: H

### Retrieval helps (209 questions)

- **What was the name of Gene Autry's horse?** (tc_317)
  - gold: Champion
  - RAG: Champion (F1 = 1.00)
  - closed-book: Goldie
- **Who was the third wife of the leader of China's Long March?** (tc_857)
  - gold: Jiang Qing
  - RAG: Jiang Qing (F1 = 1.00)
  - closed-book: Zhou Enlai
- **What was the name of the she-ape that rescued the infant Tarzan and raised him to be Lord of the Apes?** (tc_368)
  - gold: Kala
  - RAG: Kala (F1 = 1.00)
  - closed-book: Jane Porter
- **By what pseudonym is writer Frederick Dannay Manfred Bennington Lee better known?** (tc_389)
  - gold: Ellery Queen
  - RAG: Ellery Queen (F1 = 1.00)
  - closed-book: Frederick Dannay
- **What number Star Trek movie was called The Wrath of Khan?** (tc_1101)
  - gold: II
  - RAG: Two (F1 = 1.00)
  - closed-book: The Wrath of Khan

### Retrieval hurts (21 questions)

- **In which decade did golfer Gary Player last win the British Open?** (tc_277)
  - gold: 70s
  - RAG: 1990s (F1 = 0.00)
  - closed-book: 1970s
- **What was the profession of William Eugene Smith?** (tc_817)
  - gold: Photographer
  - RAG: Photojournalist (F1 = 0.00)
  - closed-book: Photographer
- **What is the Alaskan terminus of the Alaskan Highway?** (tc_712)
  - gold: Fairbanks
  - RAG: Delta Junction (F1 = 0.00)
  - closed-book: Fairbanks
- **Which country was called Upper Volta until 1984?** (tc_215)
  - gold: Burkina Faso
  - RAG: Republic of Upper Volta (F1 = 0.20)
  - closed-book: Burkina Faso
- **When did field hockey become an Olympic event for men?** (tc_960)
  - gold: 1908
  - RAG: 1928 (F1 = 0.00)
  - closed-book: 1908
