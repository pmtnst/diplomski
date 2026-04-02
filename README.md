Ovaj kod koristi računalni vid za detekciju treptaja iz video snimki pomoću MediaPipe Face Mesh modela.

Cilj je analizirati ponašanje tijekom snimke (npr. pažnja, stres) kroz:
- broj treptaja
- vrijeme pojave treptaja (timestamp)
- blink rate

Folder video/ je namjerno prazan radi zaštite podataka. Korisnik treba dodati vlastitu video snimku.


Instalacija:
  pip install mediapipe opencv-python numpy pandas
- preporučena verzija Pythona: 3.8-3.11 (MediaPipe ne radi na 3.12+)


**Pokretanje:**
1. ubaci video datoteku (.avi) u folder video/
2. pokreni skriptu:
   python analyze_blinks.py


**Rezultati:**

Za svaki video generira se posebna datoteka results/<ime_videa>_blinks.csv. 
- Prvi stupac (timestamp_s) sadrži vrijeme detektiranog treptaja.
- Drugi stupac (confidence) predstavlja pouzdanost detekcije (0-1).
Datoteka results/blink_results.csv sadrži ime videa, ukupan broj detektiranih treptaja i trajanje videa.

**Detekcija** se temelji na praćenju ključnih točaka oka pomoću MediaPipe-a i računanju EAR-a (Eye Aspect Ratio).

  EAR = visina oka / širina oka
  
Otvoreno oko uzrokuje veći, a zatvoreno oko manji EAR. 
Treptaj se detektira kada EAR padne ispod thresholda i to stanje traje dulje od nekoliko frame-ova (min_frames).

Threshold i min_frames su parametri koji se moraju ručno optimirati, pa se zato u folderu analizirano/ nalazi datoteka u kojoj 
pronalazim optimalne parametre za određeni video te uspoređujem detekciju sa ručno označenim timestampovima treptaja u videu.
Za treptaj smatram da je točan ako se nalazi u intervalu +-0.5s od moje procjene jer su snimke na kojima testiram usporene, inače bi 
to moglo biti 0.2/0.3s sa snimkama normalne brzine.

Ideje za dalje:
1. testirati na različitim osvjetljenjima i s različitim osobama
2. testirati s više lica u kadru
3. detekcija pokreta glave i smjera lica
4. detekcija smjera pogleda
