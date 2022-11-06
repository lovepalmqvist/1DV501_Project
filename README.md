************************

# Mini-project report 
Members: Sohil Moghimi och Love Palmqvist

Program: Mjukvaruteknik

Course: 1DV501

Date of submission: 2022-11-06



## Part 1: Count unique words 1
Part 1 består av 2 program ``Unique_words.py`` och ``Top_ten_words.py`` 



- ``Swedish_news_2020``: inehåller 15095078 ord

- ``life_of_brian``: inehåller 13372 ord


 I programmet nedan har vi skrivit ut ``Top_ten_words.py``

 I Top_ten_words så tar de ord från en txt fil och radar upp de mest använda orden som är längre än 4 bokstäver i en top 10 lista. Vi börjar med att importera en txt fil och delar upp alla ord för sig, sen gör vi alla bokstäver blir till stora bokstäver genom att använda ``n = n.upper()`` och kollar om orden är längre än 4 bokstäver. Om det stämmer överens över vilkoren så lägger den till ordet i en lista. Sen tar vi ut varje ord för sig och kollar om det finns i vårt dictonary. Om den inte finns i dictonary så lägger den bara till den och ger den värdet 1. Om ordet finns i dictonary så adderar den plus 1 till ordets värde. Sedan så sorterar man orden beroende på hur stort värde de har och sen så tar man de 10 första orden.

 

```python
input_file = input("What is the name of the file to read?: ")
lst = []
count = {}

with open(input_file, 'r', encoding='utf-8') as file:
    for line in file:
        n = line.strip()
        n = n.upper()
        if len(n) > 4:
            lst.append(n)

for i in lst:
    if i not in count:
        count[i] = 0
    count[i] += 1

sorted_dict = sorted(count.items(), key=lambda tpl: tpl[1], reverse=True)
for i in range(10):
    print(sorted_dict[i][0], sorted_dict[i][1])

```  
| Most used words: Life of Brian|  | 
|:------------- |:----------:
| Brian         | 368       |
| Crowd         | 161       |
| Centurion     | 121       |
| Mother        | 104       |
| Right         | 99        |
| Crucifixion   | 78        |
| Pilate        | 68        |  
| Pontius       | 65        |
| Rogers        | 52        |
| There         | 44        |               





| Most used words: Swe_News|| 
|:------------- |:----------:
| Under         | 54024     |
| Säger         | 47539     |
| Efter         | 44059     |
| Kommer        | 42845     |
| Eller         | 32067     |
| Också         | 30473     |  
| Sedan         | 30375     |
| Andra         | 28063     |
| Finns         | 27580     |
| Många         | 26811     | 


	
 I programmet nedan har vi skrivit ut ``Unique_words.py``
 
 Där Unique_words tar ord från ett txt fil, delar upp alla ord, gör alla bokstäver till stora bokstäver och sätter in orden i en lst = set() som inte tar emot dubletter. På så sätt får vi bara unika ord.

```python
input_file = input("What is the name of the file to read?: ")
lst = set()

with open(input_file, 'r', encoding='utf-8') as file:
    for line in file:
        n = line.strip()
        n = n.upper()
        lst.add(n)

print("Number of unique words is:", len(lst))

Swe_news_2020 = Number of unique words is: 406775
life_of_brian = Number of unique words is: 2033
````


## Part 2: Implementing data structures

Part 2 består av 2 program ``HashSet.py`` och ``BstMap.py``

## Hashset
Hashset är ett program som tar en lista med namn och kollar Hash värdet på namnen eftersom att varje ord har ett värde. Efter den har kollat Hash värdet så lägger den in ordet i en bucket som är dedikerad till de hash värdet. 

Den fortsätter göra så tills det tar slut på buckets. När de är slut på buckets så dubblar programmet förra antalet buckets och fortsätter att lägga in namn tills namnen är slut.  


Funktionen ``add`` funkar på så sätt att den hämtar ett namn som ``word`` och kollar om ordet finns i någon bucket genom att skicka den till en funktion som heter
 ``contains`` när ordet är i contains så kollar den hash värdet på ordet genom att den skickas till 
 ``get_hash`` där varje bokstavs ASCII-värde räknas ut och multipliceras med sin plats i ordet. Sedan adderas alla bokstäver i ordets värde för att skapa att specifikt värde för varje ord. Sedan så tar man modulus antal buckets och får en specifik bucket sen kollar den om ordet finns i den bucket. Om den finns i bucket så returnas den 
 ``True`` annars returnar den ``False``. Om den kommer tillbaka true så skipar den resten av funktionen och kollar om alla buckets är fulla. Om den kommer tillbaka false så räknar han hash värdet igen och sätter in namnet i den bucket som är ägnat till det värdet.

 ``Rehash`` funktionen används bara då det finns lika många ord som buckets i hashsetet. 'old_buckets' sätts som lika med våra buckets. Eftersom att det i teorin inte finns fler platser för namn så dubblas nu antal buckets som fanns i den förra. Därefter läggs varje läggs alla ord till i det nya fördubblade hashsetet genom att använda add-funktionen för varje variabel från 'old_buckets' Om man hade 8 buckets innan så har man nu 16 buckets osv.

 Om man kollar på outputen från ``Hash_main.py`` så kan man se att allt stämmer överns med vår output.
```python
def add(self, word):
    if self.contains(word):
            pass
        else:
            self.buckets[self.get_hash(word)].append(word)
            self.size += 1
        if self.size / (len(self.buckets)) >= 1:
            self.rehash()


  def contains(self, word):
        if word in self.buckets [self.get_hash(word)]:
            return True
        else:
            return False


  def get_hash(self, word):
        add = []
        counter = 1
        add2 = 0
        for i in word:
            add.append(ord(i))
        for j in add:
            add2 += counter * j
            counter += 1
        return add2 % len(self.buckets)



def rehash(self):
        self.size = 0
        old_buckets = self.buckets
        self.buckets = [[] for i in range(len(self.buckets) * 2)]
        for i in old_buckets:
            for j in i:
                self.add(j)
        return self.buckets
````


## BstMap
Bst map är ett program som tar namn med ett värde och skapar ett träd där de mindre värdet går till vänster och det högre värdet går till höger hela tiden. Nedan presenteras vår put, samt max_depth funktion. Vår put-funktion är utformad som så att den inledningvis kontrollerar huruvida key-värdet redan finns i trädet, om det är fallet så byts den nodens värde ut mot det nya värdet som anges. Denna används i båda part 2 där åldern för vissa personer ska ändras, samt i part 3 där den används för att öka förekommandet av en specifikt ord men hjälp av kod i en main-funktion.
I övrigt så kontrolleras det i koden om den angivna värdet är större eller mindre än rooten på trädet, och går till vänster eller höger beroende på resultatet. Om ett barn inte skulle finnas så skapas en ny nod och det ingående värdet placeras där, annars så används rekursion då funktionen kallar sig själv igen, fast med vänster eller högernoden som input.

max_depth funktionen tar redan på hur djupt Bst-trädet är, dvs hur många steg ner den lägsta noden befinner sig. Funktionen fungerar på så vis att den kontrollerar huruvida vänsterbarnet samt högerbarnet är tomma eller inte. Om de inte är tomma kallar funktionen sig rekursivt med self.right respektive self.left. På detta sätt räknas egentligen det största djupet för höger samt vänster ut. Då man tillslut kommer till botten av trädet så tas det maximala värdet utav dessa två värden + 1, och returneras för att ange hur djupt trädet går.


```python
def put(self, key, value):
    new = Node(key, value)
    if self.key == key:
        self.value = value
    elif self.key > key:
        if self.left is None:
            self.left = new
        else:
            self.left.put(key, value)
    else:
        if self.right is None:
            self.right = new
        else:
            self.right.put(key, value)

````


````python
def max_depth(self):
    if self.left is not None:
        left_depth = self.left.max_depth()
    else:
        left_depth = 0
    if self.right is not None:
        right_depth = self.right.max_depth()
    else:
        right_depth = 0
    return max(left_depth, right_depth) + 1
````  


## Part 3: Count unique words 2
I part 3 så skulle vi göra de vi gjorde i part 1 fast använda egna data strukturer


Här nedan har vi en kod från ``mostusedwords_bstmap.py`` Koden används för att implementera de mest använda orden i txt filen. Det var nästan samma som i part 1 förutom att vi var tvugna att få alla ord från trädet i en lista som vi hade gjort i part 2. Därifrån så tar vi ut ordet och om det är större än 4 bokstäver så lägger vi till den i en annan lista. Sedan så sorterar vi listan och loopar de första 10 orden i listan.
``` python
for tpl in map.as_list():
    if len(tpl[0]) > 4:
        lst.append(tpl)

sorted_lst = sorted(lst, key=lambda x: x[1], reverse=True)
print('Top ten most used words in read file:')
for i in range(10):
    print(sorted_lst[i][0], sorted_lst[i][1])

```````  
| Most used words: Life of Brian|  | 
|:------------- |:----------:
| Brian         | 368       |
| Crowd         | 161       |
| Centurion     | 121       |
| Mother        | 104       |
| Right         | 99        |
| Crucifixion   | 78        |
| Pilate        | 68        |  
| Pontius       | 65        |
| Rogers        | 52        |
| There         | 44        |               





| Most used words: Swe_News|| 
|:------------- |:----------:
| Under         | 54024     |
| Säger         | 47539     |
| Efter         | 44059     |
| Kommer        | 42845     |
| Eller         | 32067     |
| Också         | 30473     |  
| Sedan         | 30375     |
| Andra         | 28063     |
| Finns         | 27580     |
| Många         | 26811     |   


Här nedan har vi programmet ``countwords_hashset.py`` den stripar alla ord från txt filen och lägger de i buckets som har samma hashvärde som de. Den undviker att lägga samma ord i bucketsen. På så sätt så får vi bara unika ord
```python
import HashSet as hset


words = hset.HashSet()
words.init()

names = input("What is the name of the file to read?: ")
with open(names, 'r', encoding='utf-8') as file:
    for line in file:
        n = line.strip()
        n = n.lower()
        words.add(n)

print("Number of unique words is:", words.get_size())

mx = words.max_bucket_size()
print("\nmax bucket:", mx)
buckets = words.bucket_list_size()
print("bucket list size:", buckets)
zero_buckets_ratio = words.zero_bucket_ratio()
print("zero bucket ratio:", round(zero_buckets_ratio, 2))
````
| Brian.txt || 
|:------------- |:----------:
| Antal unika ord :        | 2033     |

| Swe_news.txt || 
|:------------- |:----------:
| Antal unika ord :        | 406775     |


## Output Swenews


| Countwords_hashset.py || 
|:------------- |:----------:
| Bucket list size: | 524288    |
| Max bucket:       | 171       |
| Zero bucket ratio:| 0.94      |



| Mostusedwords_bstmap.py || 
|:------------- |:----------:
| Number of tree nodes:| 406775     |
| Max depth:           | 121        |
| Count leafs:         | 134199     |


## Output Brian

| Countwords_hashset.py || 
|:------------- |:----------:
| Bucket list size:   | 2048     |
| Max bucket:         | 9        |
| Zero bucket ratio: :| 0.52     |



| Mostusedwords_bstmap.py || 
|:------------- |:----------:
| Number of tree nodes:| 2033    |
| Max depth:           | 27      |
| Count leafs:         | 656     |




Man vill ha max bucket size så låg som möjligt och zero bucket ratio så låg som möjligt eftersom att då behöver man inte gå igenom så många buckets för att få fram till exempel till exempel max bucket eller zero bucket ratio. Man vill ha låg zero bucket ratio för då får man ut mer effektivitet ur programmet om man jämför att de finns 10000 buckets o 1 finns det alla ord i


Samma med Max depth och leaf count. Om det fanns mindre leafs så behövde man inte gå igenom så många nodes. Trädet hade varit mer kompakt och det hade tagit mindre tid att gå igenom allt för att hitta ett ord. Tänk dig att du har en max depth på 100000 de tar lång tid att kolla allt de där men om du har en depth på 10 så tar de inte lång tid att kolla allt. 



## Project conclusions and lessons learned

### Technical issues 
Det tekniskt svåra va var att få ihop part 2 och 3 och hur man skulle gå vidare. Vi fastnade alltid på en plats och så tog det lång tid innan man kom igång igen. Bst på part 2 va krångligt för man förstod inte så mycket och de kändes som att man började om på noll och det tog lång tid att förstå innan man kunde komma igång och programera. Part 3 var också svår fast på ett annat sätt. Det var jobbigt att veta vad du skulle göra eftersom att du hade ingen mall att gå på. Men du förstod vad du skulle göra från efarenhter från part 2. De andra som var svårt va att när man skulle testa swe news så tog de lång tid och det var svårt att få ner tiden till en rimlig tid.

Vi har lärt oss att det finns jättemånga sätt att komma fram till det svaret vi vill ha. Vi hade haft mer tid att tänka på vad det bästa sättet att gå till väga är.


### Project issues
Vi delade upp varje part i två så vi försökte göra var sitt program. Sen hjälps vi åt om man fastnar eller inte förstår. Sedan förklarar vi för varandra hur vi tänkte och hur programmet funkar. Även om vi delade upp jobbet så blev de att någon hamnade efter då fick de kompensera genom att kanske skriva lite i raporten eller göra någon annan uppgift. Sättet vi kommunicerade var email och snapchat. Vi brukade skicka programmen till varandra på mail innan vi fixade gitlab. Om någon inte förstod någonting eller ville ha något förklarat så skrev vi vanligtvis på snapchat till varandra. Det var dock lite svårt för man kan inte förklara sig på samma sätt på mobilen som i verkligheten. Det var svårt eftersom att en av oss bor inte i Kalmar så vi fick göra så mycket distans arbete som vi kunde.
Love gjorde det mesta i programering medans jag gjorde det mesta i rapporten. Eftersom jag hade svårt att förstå och hamnade efter lite. Jag skulle säga att Love var Main contibutor och jag var Co-contributors

Jag(Love), var i denna uppgiften inledningsvis ansvarig för Hashseteti part 2. Det var något trögstartat men efter stor hjälp av lecture 10 slidesen samt bollat men andra klasskamrater så kom jag igång. Jag skulle säga att efter rehash-funktionen så lossnade det rejält, inte bara i själva programmerandet utan även i förståelsen över hur HashSetet faktiskt fungerar.
När jag väl var klar med detta så kollade jag med Sohil även han hade det tufft men sig del, BstMapen. Jag satte mig och kikade på den också, och denna var betydligt svårare en HashSetet kändes det som. Efter ett par lektionen av diskuterande med såväl Sohil, som andra klasskamrater samt lärare så kom vi igång med även denna del men till skillnad fråm Hashsetet så lossnade det inte riktigt på en gång här. Men efter ytterligare någon produktiv lektion och lite latenight-grind hemma så lyckades vi i alla fall ha skrivit alla funktioner i uppgiften som fungerade för part 2. Part 3 bestod sedan i stor utsträckning av att fixa till existerande funktioner, försöka få det att bli mer effektivt så att inte swenews tog en evighet, något som vi till slut lyckades med! Jag finner mig fortfarande sitta och funderar på alternativa lösningar till funktioner jag inte riktigt är nöjd med, men som en av lärarna sa, 'om det fungerar så kanske man inte ska ändra på det såhär nära deadline'.

Vi la ner ungefär 25-30 timmar i veckan på projectet där tiden att köra programmet tog upp ganska mycket.

Vi hade nog varit mer social och försökt hänga med i vad som händer. Vi har lärt oss att jobba i grupp och det kommer med att förstå vad hur den andra kamraten tänker. Vi har även  lärt oss hur man gör en binärt sökträd och hur man använder Hashing. Desutom har vi även lärt oss hur man skriver ett dokument i python och hur man får fram tabeller och får allt o se snyggt ut.
