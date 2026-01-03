---
icon: lucide/rocket
---

# Problém 0/1 batohu

__Formulace problému:__ V 0/1 batohu máme $n$ položek s váhami $w_i$ a hodnotami $v_i$ a kapacitu batohu $W$. Cílem je vybrat podmnožinu položek tak, aby součet vah nepřekročil $W$ a součet hodnot byl co největší.

## Brute-force řešení
Algoritmus postupně prochází všechny podmnožiny položek, sčítá váhy a hodnoty zvolených položek a udržuje nejlepší řešení. Každá položka v podmnožině buďto je, nebo není (reprezentováno stavem 0 nebo 1). Algoritmus musí tedy projít $2^n$ variací s opakováním reprezentující podmnožiny a přítomnost předmětů v nich. Pro každou podmnožinu se následně projdou všechny předměty a pokud v ní jsou, tak se přidají jejich váhy a hodnoty do součtu. Celková asymptotická složisto algoritmu hrubé síly je exponenciální: $O(n) = 2^n$.

![alt](Figure_1.png)

### Limit dat do jedné hodiny
Pokud víme, že algoritmická složitost metody hrubé síly je exponenciální, a máme naměřená některá data, můžeme spočítat, kolik dat je schopný počítač pojmout, než algoritmus překročí práh doby vykonávání. Pro $n=27$ trval algoritmus $483.76$ sekundy. Roli v tomto výpočtu bude hrát i rychlost počítače, kterou označíme koeficientem $c$.

$$\begin{aligned}
T(n) &= c \cdot 2^n \\
483.76 &= c \cdot 2^n \\
c &= \frac{483.76}{c} \\
c &\approx 3.6 \cdot 10^{-6}
\end{aligned}$$

Nyní máme konstantu reprezentující rychlost počítače. Sestavme tedy nerovnici, která omezí funkci časové složitosti $T(n)$ na $3600$ sekund.

$$\begin{aligned}
T(n) &\le 3600 \\
c \cdot 2^n &\le 3600 \\
3.6 \cdot 10^{-6} \cdot 2^n &\le 3600 \\
2^n &\le \frac{3.6 \cdot 10^3}{3.6 \cdot 10^{-6}} \\
\log_{2}{\left(2^n\right)} &\le \log_{2}{\left(\frac{3.6 \cdot 10^3}{3.6 \cdot 10^{-6}}\right)} \\
n \cdot \log_{2}{\left(2\right)} &\le \log_{2}{\left(\frac{10^3}{10^{-6}}\right)} \\
n \cdot 1 &\le \log_{2}{\left(10^3 \cdot 10^{6}\right)} \\
n &\le \log_{2}{\left(10^9\right)} \\
n &\le 9 \cdot \log_{2}{\left(5 \cdot 2\right)} \\
n &\le 9 \cdot \left(\log_{2}{\left(5\right)} + 1\right) \\
n &\approx 29.897
\end{aligned}$$

Algoritmus hrubé síly tedy do hodiny vyřeší $n=29$

## Heuristické řešení
Heuristické řešení je založené na algoritmu simulovaného žíhání. Ta funguje tak, že pracuje s řešením, které považuje za dostatečně dobré. Následně v něm udělá menší změnu a ověří, jestli tato změna vedla k lepšímu výsledku. Pokud ano, změnu přijme, jinak se vyhodnotí, jestli by algoritmus neměl přijmout i špatné řešení. To slouží jako escape mechanismus, protože lokální maximum nemusí být nutně maximum globální. Volba špatného řešení je závislá na parametru $T$. Asymptotická složitost algoritmu roste lineárně, protože před samotným vyhodnocováním algoritmus vytváří náhodně seřazené pole prvků o velikosti $n$ pro vytvoření prvního řešení problému: $O(n) = n$

![alt](Figure_2.png)

### Limit dat do jedné hodiny
Podobně jako u algoritmu hrubé síly, i zde byla stanova konstanta rychlosti počítače na $c=0.00263875$. Přenost tohoto čísla dramaticky určuje přenost odhadu, protože v tomto případě je odhad velmi zatížen aproximační chybou a nezapočtení rozptylu jednotlivých časů do výsledku odhadu (občas algoritmus trochu dřív, občas později). V každé konfiguraci je ale algoritmus schopný do hodiny zpracovat vstup zhruba $n \approx 1\ 360\ 000$. 

## Porovnání obou řešení
Pro malá $n$ dává metoda hrubé síly optimální řešení rychle. Od dvaceti předmětů výše se v této konfiguraci začne projevovat exponenciální složitost a doba na výpočet optimálního řešení začne být neudržitelná. Heuristická metoda sice obětuje optimálnost řešení, ovšem za výraznou časovou úsporu.

![alt](Figure_3.png)


Metoda hrubé síly dokáže do hodiny zpracovat vstup $n = 29$, zatímco heuristika až $n \approx 1\ 360\ 000$. Hrubá síla najde sice to skutečně optimální řešení, je ovšem otázkou, zda hledáme to nejlepší řešení, nebo jenom řešení, které je pro nás _dost_ dobré. Obzvlášťě, pokud se podíváme na časovou úsporu, kterou nám nedodržení striktní optimality přinese. 