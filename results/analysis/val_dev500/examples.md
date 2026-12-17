# Examples

We use our main system with each model.

## Qwen3.5-2B (RAG per_question hybrid-bge-small+bge-m3, k=5)

### Answer retrieved but the model is wrong (134 questions)

- **In which country was Sam Neill born?** (tc_846)
  - gold: N. Ireland
  - RAG: New Zealand (F1 = 0.00)
  - closed-book: Scotland
- **Which golfer became only the fifth in history to win both the British and US Open championships in the same year, in 1982?** (tc_895)
  - gold: Tom Watson
  - RAG: Jack Nicklaus (F1 = 0.00)
  - closed-book: Arnold Palmer
- **Where is the multinational Nestle based?** (tc_63)
  - gold: Switzerland
  - RAG: Vevey, Switzerland (F1 = 0.67)
  - closed-book: Switzerland
- **Who was Theodore Roosevelt's Vice President between 1901 and 1905?** (tc_570)
  - gold: No one
  - RAG: Charles Warren Fairbanks (F1 = 0.00)
  - closed-book: William Howard Taft
- **Who tries to save the world from virtual reality in The Matrix?** (tc_1109)
  - gold: Keanu Reeves
  - RAG: Neo (F1 = 0.00)
  - closed-book: Neo

### Answer not retrieved but the model is right (2 questions)

- **In which decade did motor car pioneer Henry Ford die?** (tc_951)
  - gold: 1940s
  - RAG: 1940s (F1 = 1.00)
  - closed-book: 1920s
- **On a computer keyboard, which letter is between G ad J?** (tc_535)
  - gold: H
  - RAG: H (F1 = 1.00)
  - closed-book: H

### Retrieval helps (240 questions)

- **What was the name of Drew Barrymore's character in E.T.?** (tc_1093)
  - gold: Gertie
  - RAG: Gertie (F1 = 1.00)
  - closed-book: E.T
- **Ed Gagliardi, Al Greenwood and Dennis Elliot have all been in which group?** (tc_953)
  - gold: Foreigner
  - RAG: Foreigner (F1 = 1.00)
  - closed-book: The Three Stooges
- **In which state do most Cree Indians live in the USA?** (tc_1010)
  - gold: Montana
  - RAG: Montana (F1 = 1.00)
  - closed-book: North Dakota
- **In the Robin Hood stories, what was the real name of Little John?** (tc_386)
  - gold: John Little
  - RAG: John Little (F1 = 1.00)
  - closed-book: John
- **Balice international airport is in which country?** (tc_649)
  - gold: Poland
  - RAG: Poland (F1 = 1.00)
  - closed-book: Italy

### Retrieval hurts (13 questions)

- **What was the Statue of Liberty originally called?** (tc_331)
  - gold: Liberty Enlightening the World
  - RAG: La Liberté éclairant le monde (F1 = 0.00)
  - closed-book: Liberty Enlightening the World
- **What was the profession of William Eugene Smith?** (tc_817)
  - gold: Photographer
  - RAG: Photojournalist (F1 = 0.00)
  - closed-book: Photographer
- **Which country was called Upper Volta until 1984?** (tc_215)
  - gold: Burkina Faso
  - RAG: Republic of Upper Volta (F1 = 0.20)
  - closed-book: Burkina Faso
- **John Singer Sargent worked in which branch of the arts?** (tc_811)
  - gold: Painting
  - RAG: Portrait painter (F1 = 0.67)
  - closed-book: Painting
- **Which parallel was the truce line in the Korean War?** (tc_130)
  - gold: 38th Parallel
  - RAG: 38th (F1 = 0.67)
  - closed-book: 38th Parallel

## Qwen3.5-4B (RAG per_question hybrid-bge-small+bge-m3, k=5)

### Answer retrieved but the model is wrong (98 questions)

- **How many vice presidents did Franklin D Roosevelt have?** (tc_314)
  - gold: Three
  - RAG: Two (F1 = 0.00)
  - closed-book: Three
- **Nickelodeon was founded in 1979 by which company?** (tc_125)
  - gold: Warner Amex
  - RAG: Warner Cable (F1 = 0.50)
  - closed-book: Paramount
- **What is the name of Kate Winslet's character in Titanic?** (tc_1112)
  - gold: Rose
  - RAG: Rose DeWitt Bukater (F1 = 0.50)
  - closed-book: Rose
- **1998 was the Chinese year of which creature?** (tc_98)
  - gold: Tiger
  - RAG: Goat (F1 = 0.00)
  - closed-book: Dragon
- **Which Swiss-born Californian first used an amplifier with a guitar?** (tc_878)
  - gold: Adolph Rickenbacker
  - RAG: George Barnes (F1 = 0.00)
  - closed-book: Les Paul

### Answer not retrieved but the model is right (8 questions)

- **What year was the centenary of Arkansas joining the Union?** (tc_701)
  - gold: 1936
  - RAG: 1936 (F1 = 1.00)
  - closed-book: 1871
- **How old was Laurel and Hardy producer Hal Roach when he died in 1992?** (tc_1090)
  - gold: 100
  - RAG: 100 (F1 = 1.00)
  - closed-book: 84
- **From 1903 to 1958, every Pope--bar one--took which name?** (tc_714)
  - gold: Pius
  - RAG: Pius (F1 = 1.00)
  - closed-book: Pius
- **In which decade did motor car pioneer Henry Ford die?** (tc_951)
  - gold: 1940s
  - RAG: 1940s (F1 = 1.00)
  - closed-book: 1940s
- **On a computer keyboard which letter on the same line is between C and B?** (tc_274)
  - gold: V
  - RAG: V (F1 = 1.00)
  - closed-book: V

### Retrieval helps (197 questions)

- **Amelia Earhart was born in which state?** (tc_569)
  - gold: Kansas
  - RAG: Kansas (F1 = 1.00)
  - closed-book: Ohio
- **What was CBS TV news broadcaster Walter Cronkite's stock closing phrase?** (tc_115)
  - gold: And that's the way it is
  - RAG: And that's the way it is (F1 = 1.00)
  - closed-book: That's the way it is
- **Who had a 50s No 1 with Stagger Lee?** (tc_1081)
  - gold: Lloyd Price
  - RAG: Lloyd Price (F1 = 1.00)
  - closed-book: Buddy Holly
- **Which musical featured the song Thank Heaven for Little Girls?** (tc_86)
  - gold: Gigi
  - RAG: Gigi (F1 = 1.00)
  - closed-book: Oklahoma!
- **Who had a big 50s No 1 with A Big Hunk O' Love?** (tc_1042)
  - gold: Elvis Presley
  - RAG: Elvis Presley (F1 = 1.00)
  - closed-book: Bobby Darin

### Retrieval hurts (14 questions)

- **The title of what poetic drama by Robert Browning was used to name a Kentucky town?** (tc_417)
  - gold: Pippa Passes
  - RAG: Sordello (F1 = 0.00)
  - closed-book: Pippa Passes
- **What was the profession of New Yorker Garry Winogrand?** (tc_567)
  - gold: Photographer
  - RAG: Street photographer (F1 = 0.67)
  - closed-book: Photographer
- **With which instrument was Charlie Christian associated?** (tc_578)
  - gold: Guitar
  - RAG: Electric guitar (F1 = 0.67)
  - closed-book: Guitar
- **In the 90s how many points have been awarded for finishing second in a Grand Prix?** (tc_67)
  - gold: 6
  - RAG: 18 (F1 = 0.00)
  - closed-book: 6
- **What is the name of Kate Winslet's character in Titanic?** (tc_1112)
  - gold: Rose
  - RAG: Rose DeWitt Bukater (F1 = 0.50)
  - closed-book: Rose

## gemma-4-E2B-it (RAG per_question hybrid-bge-small+bge-m3, k=5)

### Answer retrieved but the model is wrong (132 questions)

- **When did field hockey become an Olympic event for men?** (tc_960)
  - gold: 1908
  - RAG: 1928 (F1 = 0.00)
  - closed-book: 1908
- **What finally knocked One Sweet Day off the No 1 position in the charts in the 90s?** (tc_707)
  - gold: Because You Loved Me
  - RAG: Celine Dion's "Because You Loved Me (F1 = 0.73)
  - closed-book: Backstreet Boys
- **How many vice presidents did Franklin D Roosevelt have?** (tc_314)
  - gold: Three
  - RAG: One (F1 = 0.00)
  - closed-book: Zero
- **Which element is named after Pierre and Marie Curie?** (tc_1062)
  - gold: Curium
  - RAG: Curie (F1 = 0.00)
  - closed-book: Polonium
- **Which word used to be in the name of The San Francisco Ballet?** (tc_983)
  - gold: Opera
  - RAG: San Francisco Opera Ballet (F1 = 0.40)
  - closed-book: San Francisco Opera

### Answer not retrieved but the model is right (3 questions)

- **In which decade did motor car pioneer Henry Ford die?** (tc_951)
  - gold: 1940s
  - RAG: 1940s (F1 = 1.00)
  - closed-book: 1910s
- **What year was the centenary of Arkansas joining the Union?** (tc_701)
  - gold: 1936
  - RAG: 1936 (F1 = 1.00)
  - closed-book: 1861
- **On a computer keyboard, which letter is between G ad J?** (tc_535)
  - gold: H
  - RAG: H (F1 = 1.00)
  - closed-book: H

### Retrieval helps (205 questions)

- **In which country was Sam Neill born?** (tc_846)
  - gold: N. Ireland
  - RAG: Northern Ireland (F1 = 1.00)
  - closed-book: South Africa
- **In which country did he widespread use of ISDN begin in 1988?** (tc_15)
  - gold: Japan
  - RAG: Japan (F1 = 1.00)
  - closed-book: United States
- **What was CBS TV news broadcaster Walter Cronkite's stock closing phrase?** (tc_115)
  - gold: And that's the way it is
  - RAG: And that's the way it is (F1 = 1.00)
  - closed-book: Good evening
- **Which British liner was sunk by a German submarine in 1915?** (tc_1030)
  - gold: Lusitania
  - RAG: Lusitania (F1 = 1.00)
  - closed-book: RMS Lusitania
- **What year was the centenary of Arkansas joining the Union?** (tc_701)
  - gold: 1936
  - RAG: 1936 (F1 = 1.00)
  - closed-book: 1861

### Retrieval hurts (28 questions)

- **John Singer Sargent worked in which branch of the arts?** (tc_811)
  - gold: Painting
  - RAG: Portrait painter (F1 = 0.67)
  - closed-book: Painting
- **When did field hockey become an Olympic event for men?** (tc_960)
  - gold: 1908
  - RAG: 1928 (F1 = 0.00)
  - closed-book: 1908
- **Who bought CBS in 1929 and remained on the board until 1983?** (tc_915)
  - gold: William S. Paley
  - RAG: Paramount (F1 = 0.00)
  - closed-book: William S. Paley
- **From 1903 to 1958, every Pope--bar one--took which name?** (tc_714)
  - gold: Pius
  - RAG: Pope John Paul II (F1 = 0.00)
  - closed-book: Pius
- **What is the Alaskan terminus of the Alaskan Highway?** (tc_712)
  - gold: Fairbanks
  - RAG: Delta Junction (F1 = 0.00)
  - closed-book: Fairbanks
