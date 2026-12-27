# Consignes communes aux veilles du carnet

Ces consignes complètent celles de chaque veille. Elles s'appliquent à tous les fichiers `veille/AAAA-MM-JJ.*.json`.

## 1. Médias et sources à consulter

En plus des sources déjà citées dans ta consigne, consulte selon le sujet :

- Écologie, climat, énergie : Reporterre, Bon Pote, Vert, The Shift Project, les publications de Jean-Marc Jancovici, Carbone 4, Carbon Brief, Novethic, Connaissance des énergies.
- Économie et société : Alternatives économiques, Les Échos, La Tribune, The Economist, Financial Times, OFCE, France Stratégie, Institut Montaigne, Terra Nova, Fondation Jean-Jaurès, Fondapol.
- International : Courrier international, Le Grand Continent, Le Monde diplomatique, The Guardian, The New York Times, Der Spiegel, El País, BBC.
- Enquête et politique : Mediapart, Le Monde, Le Figaro, Libération, L'Opinion, La Croix, Contexte, Public Sénat, vie-publique.fr.
- Sciences et techniques : CNRS Le Journal, Pour la Science, The Conversation, Nature, Science, MIT Technology Review, Next.

Règles d'usage :

- Varie. Pas plus de deux items par jour appuyés sur le même média, et fais tourner les médias d'un jour à l'autre.
- Plusieurs médias et cercles de réflexion de cette liste ont une ligne éditoriale affirmée, de sensibilités différentes. Sers-toi de leurs enquêtes, de leurs angles et de leurs données, mais vérifie chaque chiffre à sa source primaire, distingue le fait de l'opinion du média, et sur un sujet politique ou controversé donne aussi la lecture d'un média ou d'un acteur d'une autre sensibilité, avec la même rigueur.
- Articles payants : ne cite que ce que tu as réellement pu lire. Ne contourne jamais un accès payant. Si seul le début est lisible, appuie-toi sur une autre source.
- Reformule tout avec tes mots. Pas de longue citation.

## 2. Thème de bibliothèque : champ `h`

Chaque item (sauf les offres) reçoit un champ `h`, qui range l'article sur une étagère de la bibliothèque. Une seule valeur, parmi :

- `energie` : énergie, climat, ressources ;
- `batiment` : bâtiment, rénovation, ville, réseaux ;
- `nature` : arbres, océan, montagne, ciel, animaux ;
- `histoire` : histoire et art ;
- `politique` : politique française, institutions, économie, finances publiques ;
- `monde` : actualité internationale et géopolitique ;
- `sciences` : sciences, techniques, découvertes ;
- `corps` : corps humain, santé, sport ;
- `data` : data, logiciel, numérique ;
- `esprit` : esprit critique, concepts, courants de pensée ;
- `langue` : expressions et mots ;
- `culture` : culture générale qui n'entre nulle part ailleurs.

## 3. Image : champ `im` (facultatif)

Sur les textes longs, et sur tout sujet qui gagne à être vu (un arbre, un style d'architecture, une carte, un instrument), tu peux ajouter une image de Wikimedia Commons :

`"im": {"u": "https://upload.wikimedia.org/wikipedia/commons/thumb/…/640px-….jpg", "a": "légende de 160 caractères maximum", "cr": "Auteur, licence", "p": "https://commons.wikimedia.org/wiki/File:…"}`

- Ouvre la page du fichier sur commons.wikimedia.org : c'est là que tu lis l'auteur, la licence et l'adresse exacte de l'image. N'invente jamais une adresse.
- `u` doit commencer par `https://upload.wikimedia.org/wikipedia/commons/` et finir par .jpg, .jpeg, .png, .webp ou .gif. Prends une largeur d'environ 640 pixels.
- Uniquement des images sous licence libre ou du domaine public. Aucune photo de personne vivante ou identifiable. Paysages, objets, schémas, cartes, bâtiments, œuvres anciennes du domaine public.
- Dans le doute, pas d'image.

## 4. Graphes et schémas

En plus des cinq formes existantes du champ `v`, une courbe est possible :

`{"type": "line", "title": "…", "unit": "…", "data": [["2000", 12], ["2010", 18], ["2020", 31]]}` : 3 à 14 points, pour une évolution dans le temps.

Un texte long peut porter jusqu'à trois schémas supplémentaires dans un champ `vv` (un tableau de schémas de la même forme que `v`). Place chacun dans le texte avec une ligne seule `[schéma 1]`, `[schéma 2]` ou `[schéma 3]`, à l'endroit où il aide à comprendre. Uniquement des données vraies, tirées de tes sources.

## 5. Index de la bibliothèque

Juste avant le commit, lance depuis la racine du dépôt :

`python3 outils/bibliotheque.py SOURCE`

où SOURCE est `actu`, `energie` ou `fond` selon le fichier que tu viens d'écrire. Le script reconstruit `veille/index.SOURCE.json`. Ajoute ce fichier au même commit.
