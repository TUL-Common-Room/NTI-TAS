# Problém 0/1 batohu

__Formulace problému:__ V 0/1 batohu máme $n$ položek s váhami $w_i$ a hodnotami $v_i$ a kapacitu batohu $W$. Cílem je vybrat podmnožinu položek tak, aby součet vah nepřekročil $W$ a součet hodnot byl co největší.

## Brute-force řešení
Algoritmus postupně prochází všechny podmnožiny položek, sčítá váhy a hodnoty zvolených položek a udržuje nejlepší řešení. Každá položka v podmnožině buďto je, nebo není (reprezentováno stavem 0 nebo 1). Algoritmus musí tedy projít $2^n$ variací s opakováním reprezentující podmnožiny a přítomnost předmětů v nich. Pro každou podmnožinu se následně projdou všechny předměty a pokud v ní jsou, tak se přidají jejich váhy a hodnoty do součtu. Celková asymptotická složisto algoritmu hrubé síly je exponenciální: $O(n) = 2^n$.

![alt](Figure_1.png)

## Heuristické řešení
Heuristické řešení je založené na algoritmu simulovaného žíhání. Ta funguje tak, že pracuje s řešením, které považuje za dostatečně dobré. Následně v něm udělá menší změnu a ověří, jestli tato změna vedla k lepšímu výsledku. Pokud ano, změnu přijme, jinak se vyhodnotí, jestli by algoritmus neměl přijmout i špatné řešení. To slouží jako escape mechanismus, protože lokální maximum nemusí být nutně maximum globální. Volba špatného řešení je závislá na parametru $T$. Asymptotická složitost algoritmu roste lineárně, protože před samotným vyhodnocováním algoritmus vytváří náhodně seřazené pole prvků o velikosti $n$ pro vytvoření prvního řešení problému: $O(n) = n$

![alt](Figure_2.png)

## Porovnání obou řešení
Pro malá $n$ dává metoda hrubé síly optimální řešení rychle. Od dvaceti předmětů výše se v této konfiguraci začne projevovat exponenciální složitost a doba na výpočet optimálního řešení začne být neudržitelná. Heuristická metoda sice obětuje optimálnost řešení, ovšem za výraznou časovou úsporu.

![alt](Figure_3.png)
