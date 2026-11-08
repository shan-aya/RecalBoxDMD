# Test du lecteur de scores ESPN (widget Scores, id 11)

Le widget lit la reponse ESPN en FLUX (jamais stockee). Deux controles hors carte, a refaire des que le bloc `SPORTS_MAXM` du .ino change :

1. `sp_emul.py <dossier>` : emulation Python de l'algorithme, comparee a un vrai parseur JSON sur des fichiers `*.body` (reponses
   `http://site.api.espn.com/apis/site/v2/sports/<sport>/<ligue>/scoreboard` telechargees avec `curl --http1.0`). Attendu : « OK » partout.
2. Le VRAI code C++ du firmware, compile sur le PC (WSL, g++) avec la couche `rpi_daemon/compat/Arduino.h` :
   - extraire du .ino le texte entre `#define SPORTS_MAXM 6` et `// ---- affichage : un match a la fois` dans `core.inc` (a cote de `host_main.cpp`, renomme `main.cpp`) ;
   - `g++ -std=c++17 -Wall -Wno-unused -I stubs -I ../../rpi_daemon/compat main.cpp -o t` ;
   - `./t "soccer/uefa.nations" "FRA,ESP" 1` (competitions, equipes favorites, prochains matchs) interroge le vrai serveur ESPN.