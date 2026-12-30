# JOURNAL DE BORD — SENTINEL AI

## Session 1 — Installation et configuration

**Statut :** Terminée

### Objectifs réalisés
- Installation et configuration de Python.
- Installation de Git.
- Installation et configuration de VS Code.
- Création de la structure du projet SENTINEL AI.
- Création de l'environnement virtuel Python `.venv`.
- Initialisation du dépôt Git local.
- Création du dépôt GitHub.
- Connexion du dépôt local à GitHub.
- Premier commit et publication du projet.

### Commandes apprises

```powershell
python --version
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python main.py

git config --global user.name
git config --global user.email
git init
git status
git add .
git commit -m "Initialise SENTINEL AI project"
git remote add origin URL_DU_DEPOT
git remote -v
git push -u origin master
```

### Notions apprises
- Python : langage utilisé pour développer SENTINEL AI.
- Environnement virtuel : environnement isolé pour les dépendances Python.
- Git : outil de suivi des modifications.
- Commit : sauvegarde d'un état du projet.
- GitHub : hébergement du code en ligne.
- Git push : envoi des commits sur GitHub.
- Gitignore : exclusion de fichiers inutiles ou sensibles.

### Difficultés rencontrées
- Git initialisé dans le mauvais dossier.
- Correction avec `cd C:\Users\Leo\SENTINEL-AI`.
- URL GitHub collée seule dans PowerShell au lieu d'utiliser `git remote add`.

### Prochaine session
Commencer le développement du premier agent autonome de SENTINEL AI en Python, sans framework.

Objectif : comprendre la boucle perception → décision → action → observation.

# SESSION 2 — PREMIER AGENT AUTONOME ET TOOL CALLING

**Statut :** Terminée

## 1. Objectifs de la session

- Comprendre la structure d'un agent Python.
- Créer un premier agent SENTINEL.
- Comprendre le fonctionnement des méthodes d'un agent.
- Créer des outils indépendants.
- Apprendre à connecter un agent à ses outils.
- Comprendre la modularité d'un projet Python.

## 2. Travail réalisé

### Création du premier agent

Fichier créé : `agents/first_agent.py`

Création de la classe `FirstAgent` avec trois méthodes :

- `__init__()` : initialise l'agent.
- `think()` : analyse la mission et choisit une action.
- `act()` : exécute l'action choisie.
- `run()` : coordonne le fonctionnement de l'agent.

### Création des outils

Deux fichiers créés dans `tools/` :

- `log_tools.py` : outil simulant l'analyse de logs.
- `network_tools.py` : outil simulant l'analyse réseau.

L'agent peut maintenant sélectionner et appeler l'un de ces deux outils selon la mission reçue.

### Organisation du projet

Création de deux fichiers supplémentaires :

- `agents/__init__.py`
- `tools/__init__.py`

Ils permettent d'organiser les dossiers comme des packages Python.

## 3. Commandes utilisées

```powershell
python agents/first_agent.py
python -m agents.first_agent
```

La commande `python -m` permet de lancer notre agent comme un module Python depuis la racine du projet.

## 4. Notions apprises

**Classe :** structure permettant de regrouper des données et des méthodes.

**Méthode :** fonction définie dans une classe.

**self :** référence à l'instance actuelle de la classe.

**Import :** permet d'utiliser du code provenant d'un autre fichier.

**Return :** renvoie un résultat à la fonction qui a appelé l'outil.

**Tool :** fonction qu'un agent peut utiliser pour effectuer une tâche.

**Modularité :** organisation du code en plusieurs fichiers avec des responsabilités distinctes.

**Tool Calling :** mécanisme permettant à un agent de sélectionner et d'appeler un outil. Pour le moment, notre sélection repose sur des conditions Python et non sur un LLM.

## 5. Difficultés rencontrées

- Erreur `ModuleNotFoundError: No module named 'tools'`.
- Compréhension du lancement d'un fichier Python comme module.
- Correction avec la création des fichiers `__init__.py`.
- Utilisation de `python -m agents.first_agent`.

Les problèmes ont été résolus et les tests ont fonctionné.

## 6. État actuel de SENTINEL AI

Notre agent est capable de :

1. Recevoir une mission.
2. Identifier une catégorie de mission grâce à des règles simples.
3. Choisir un outil.
4. Appeler cet outil.
5. Récupérer les résultats.
6. Afficher les résultats.

**Limitation actuelle :** l'agent n'utilise pas encore de modèle de langage. Ses décisions sont basées sur des conditions `if/elif`. Les événements analysés sont fictifs.

## 7. Prochaine session

### Objectif : intégrer un LLM

- Comprendre ce qu'est un modèle de langage.
- Découvrir les API de modèles IA.
- Connecter un premier LLM à SENTINEL.
- Comprendre comment un LLM interprète une mission.
- Préparer le passage d'une sélection d'outils codée en dur à un véritable Tool Calling piloté par le modèle.

## 8. Bilan personnel

Première expérience de construction d'un agent avec Python.

Les bases de l'architecture agentique commencent à être comprises : séparation entre décision et exécution, utilisation d'outils et organisation modulaire.

**Progression :** les premières briques techniques de SENTINEL AI sont fonctionnelles.


# Session 3 — Intégration d'un LLM et Tool Calling

## 1. Objectifs de la session

- Installer et utiliser un LLM local avec Ollama.
- Connecter le modèle Qwen à SENTINEL AI.
- Comprendre comment un LLM peut choisir un outil.
- Mettre en place le Tool Calling.
- Construire une première boucle agentique.

## 2. Travail réalisé

- Installation d'Ollama.
- Téléchargement du modèle `qwen2.5:7b`.
- Installation de la bibliothèque Python `ollama`.
- Création du fichier `agents/llm_test.py`.
- Connexion de Python à Qwen.
- Intégration de Qwen dans `FirstAgent`.
- Remplacement de la sélection d'outils codée en dur par le Tool Calling.
- Connexion des outils `analyze_logs` et `analyze_network`.
- Modification de `act()` pour retourner les résultats.
- Modification de `run()` pour transmettre les résultats à Qwen.
- Test réussi de la boucle complète.

## 3. Commandes utilisées

```powershell
ollama --version
ollama pull qwen2.5:7b
ollama run qwen2.5:7b
pip install ollama
python -m agents.llm_test
python -m agents.first_agent
```

## 4. Notions apprises

- LLM : modèle capable de comprendre et générer du texte.
- Ollama : outil permettant d'exécuter des modèles localement.
- Qwen : modèle de langage utilisé comme cerveau de SENTINEL.
- API Python : moyen de communiquer avec le modèle.
- Tool Calling : mécanisme permettant au LLM de demander l'utilisation d'une fonction.
- Exécution d'outils : Python reste responsable de l'exécution.
- Boucle agentique : décision, action, observation et analyse.
- Transmission du résultat d'un outil au LLM.

## 5. Difficultés rencontrées

- Installation et premier démarrage d'Ollama.
- Chargement initial du modèle Qwen.
- Compréhension de la communication entre Python et le LLM.
- Différence entre une réponse textuelle indiquant un outil et un véritable Tool Calling.

Ces difficultés ont été résolues et les tests ont fonctionné.

## 6. État actuel de SENTINEL AI

SENTINEL est désormais capable de :

1. Recevoir une mission.
2. Demander à Qwen de choisir un outil.
3. Récupérer le Tool Calling.
4. Exécuter l'outil avec Python.
5. Récupérer les résultats.
6. Transmettre les résultats à Qwen.
7. Produire une analyse finale.

Les outils utilisent encore des événements fictifs. L'analyse de véritables journaux de sécurité reste à développer.

## 7. Prochaine session

- Renforcer la gestion des erreurs.
- Sécuriser la sélection et l'exécution des outils.
- Structurer les résultats des outils.
- Améliorer l'architecture de l'agent.
- Préparer l'évolution vers une architecture multi-agents.

## 8. Bilan personnel

Cette session représente une avancée importante dans SENTINEL AI.

Le projet ne se limite plus à des règles Python prédéfinies. Un LLM intervient maintenant dans la prise de décision et peut demander l'exécution d'outils.

Une première boucle agentique fonctionne : le modèle choisit un outil, Python l'exécute, puis le modèle analyse les résultats.

J'ai mieux compris le fonctionnement concret d'un agent IA et la différence entre un simple chatbot et un agent capable d'utiliser des outils.



# Session 3 — Intégration d'un LLM et Tool Calling

## 1. Objectifs de la session

- Installer et configurer Ollama.
- Télécharger et utiliser le modèle Qwen 2.5 7B.
- Connecter un modèle de langage à SENTINEL AI avec Python.
- Comprendre le fonctionnement du Tool Calling.
- Permettre au LLM de choisir les outils adaptés à une mission.
- Mettre en place une boucle d'analyse avec réflexion et conclusion.

## 2. Travail réalisé

- Installation d'Ollama sur Windows.
- Téléchargement du modèle `qwen2.5:7b`.
- Installation de la bibliothèque Python `ollama`.
- Création et test du fichier `agents/llm_test.py`.
- Connexion de Qwen à `FirstAgent`.
- Remplacement de la sélection d'outils codée en dur par une sélection pilotée par le LLM.
- Mise en place du Tool Calling avec deux outils :
  - `analyze_logs`
  - `analyze_network`
- Ajout d'une liste d'outils autorisés pour éviter l'exécution d'un outil non prévu.
- Mise en place de l'analyse des résultats par Qwen.
- Génération d'une conclusion finale avec des recommandations.

## 3. Commandes utilisées

```powershell
ollama --version
ollama pull qwen2.5:7b
ollama run qwen2.5:7b
pip install ollama
python -m agents.llm_test
python -m agents.first_agent
```

## 4. Notions apprises

- **LLM :** modèle de langage capable de comprendre une demande et de générer une réponse.
- **Ollama :** outil permettant d'exécuter des modèles de langage localement.
- **Qwen 2.5 7B :** modèle utilisé comme cerveau de SENTINEL AI.
- **Tool Calling :** mécanisme permettant au modèle de demander l'utilisation d'un outil sous forme structurée.
- **Orchestration :** coordination entre le modèle, les outils et les différentes étapes de traitement.
- **Reflection :** capacité à réexaminer les informations obtenues pour améliorer son analyse.
- **Boucle agentique :** réception d'une mission, décision, utilisation d'un outil, observation des résultats et conclusion.

## 5. Difficultés rencontrées

- Problèmes de mise en forme et d'indentation lors du copier-coller du code.
- Erreurs de syntaxe liées à des guillemets supplémentaires.
- Conflit de sauvegarde dans VS Code entre le contenu du fichier et les modifications de l'éditeur.
- Correction progressive des erreurs et vérification du fonctionnement dans le terminal.

## 6. État actuel de SENTINEL AI

SENTINEL AI dispose maintenant d'un premier agent connecté à un LLM local.

L'agent est capable de :
- Recevoir une mission en langage naturel.
- Utiliser Qwen pour choisir un outil adapté.
- Demander l'exécution d'un outil Python.
- Récupérer les résultats de l'analyse.
- Renvoyer les informations au LLM.
- Produire une conclusion et des recommandations.

Les outils d'analyse utilisent encore des événements fictifs. Le projet reste donc un prototype pédagogique et ne réalise pas encore d'analyse réelle d'un environnement informatique.

## 7. Prochaine session

- Consolider l'architecture de la boucle agentique.
- Améliorer la gestion des erreurs et des appels d'outils.
- Structurer les résultats des agents.
- Commencer à réfléchir à l'architecture multi-agents.
- Préparer la séparation des responsabilités entre l'orchestrateur et les agents spécialisés.

## 8. Bilan personnel

Cette session représente une étape importante dans le développement de SENTINEL AI.

Le projet ne repose plus uniquement sur des conditions Python prédéfinies : un véritable modèle de langage participe maintenant aux décisions et à l'analyse.

J'ai découvert le fonctionnement du Tool Calling et commencé à comprendre comment construire un agent IA capable d'utiliser des outils, d'observer leurs résultats et de produire une conclusion.

# SESSION 4 — ARCHITECTURE MULTI-AGENTS

## 1. Objectifs de la session

- Commencer à construire une architecture multi-agents.
- Créer des agents spécialisés.
- Comprendre le rôle d'un orchestrateur.
- Faire communiquer plusieurs agents dans un même programme.

## 2. Travail réalisé

### Création du Log Agent
- Création de `agents/log_agent.py`.
- Création de la classe `LogAgent`.
- Connexion à l'outil `analyze_logs`.
- L'agent récupère et renvoie les résultats de l'analyse des logs.

### Création du Network Agent
- Création de `agents/network_agent.py`.
- Création de la classe `NetworkAgent`.
- Connexion à l'outil `analyze_network`.
- L'agent récupère et renvoie les résultats de l'analyse réseau.

### Test des deux agents
- Création de `agents/test_agents.py`.
- Exécution des deux agents.
- Vérification de leurs résultats.
- Test réussi.

### Création de l'orchestrateur
- Création de `agents/orchestrator.py`.
- Création de la classe `SentinelOrchestrator`.
- Initialisation des agents spécialisés.
- Réception d'une mission.
- Lancement successif des agents.
- Regroupement des résultats dans un dictionnaire.
- Affichage d'un rapport global.

Le test de l'orchestrateur a réussi.

## 3. Commandes utilisées

```powershell
black agents/test_agents.py
python -m agents.test_agents

black agents/orchestrator.py
python -m agents.orchestrator
```

## 4. Notions apprises

- Architecture multi-agents.
- Spécialisation des agents.
- Orchestration.
- Classes et objets Python.
- Instanciation des agents.
- Appels de méthodes entre classes.
- Dictionnaires Python.
- Regroupement des résultats.
- Organisation modulaire d'un projet.

## 5. Difficultés rencontrées

La principale étape consistait à organiser les agents dans des fichiers séparés et à les faire communiquer avec un orchestrateur central.

Les tests ont permis de vérifier que chaque agent fonctionne et que l'orchestrateur récupère correctement leurs résultats.

## 6. État actuel de SENTINEL AI

Le projet possède maintenant :

- Un premier agent connecté à Qwen via Ollama.
- Un système de Tool Calling.
- Un Log Agent.
- Un Network Agent.
- Un orchestrateur central.
- Un premier rapport regroupant les résultats des agents.

L'orchestrateur lance actuellement les deux agents systématiquement. La sélection intelligente des agents par un LLM reste à développer.

Les données analysées sont encore fictives.

## 7. Prochaine session

- Faire évoluer l'orchestrateur pour le rendre intelligent.
- Lui permettre de comprendre une mission.
- Lui permettre de choisir les agents nécessaires.
- Introduire progressivement un état partagé entre les agents.
- Renforcer le fonctionnement réellement agentique du système.

## 8. Bilan personnel

Cette session marque le passage d'un agent isolé à une première architecture multi-agents.

J'ai appris à séparer les responsabilités entre plusieurs agents et à centraliser leur fonctionnement avec un orchestrateur.

Le projet commence à prendre la forme d'une véritable plateforme Agentic AI appliquée à la cybersécurité.

# SESSION 5 — Intégration du Planner LLM dans l'Orchestrator

## 1. Objectifs de la session

L'objectif était de connecter le Planner développé avec Qwen 2.5 à notre Orchestrator afin de rendre la sélection des agents intelligente et dynamique.

Nous voulions que SENTINEL AI puisse :
- Comprendre une mission formulée en langage naturel.
- Déterminer quels agents doivent intervenir.
- Transmettre le plan à l'Orchestrator.
- Exécuter uniquement les agents sélectionnés.
- Ignorer les missions qui ne correspondent pas à ses capacités.

## 2. Travail réalisé

**Connexion du Planner à l'Orchestrator**

Modification complète de `agents/orchestrator.py` pour intégrer `SentinelPlanner`.

L'Orchestrator utilise maintenant le Planner pour obtenir un plan avant de lancer les agents.

Le fonctionnement est désormais :

1. Réception d'une mission.
2. Analyse de la mission par Qwen via le Planner.
3. Sélection des agents nécessaires.
4. Transmission du plan à l'Orchestrator.
5. Exécution des agents sélectionnés.
6. Regroupement des résultats dans un rapport global.

**Tests réalisés**

Trois scénarios ont été vérifiés :

- Mission d'analyse des logs : seul le Log Agent est exécuté.
- Mission d'analyse réseau : seul le Network Agent est exécuté.
- Mission hors sujet (recette de gâteau) : aucun agent n'est sélectionné ni exécuté.

Les trois scénarios ont donné les résultats attendus.

## 3. Commandes utilisées

```powershell
black agents/orchestrator.py
python -m agents.orchestrator
```

## 4. Notions apprises

- Intégration d'un module LLM dans une architecture Python.
- Séparation entre planification et exécution.
- Rôle d'un orchestrateur dans un système multi-agents.
- Sélection dynamique d'agents.
- Utilisation d'un plan JSON pour communiquer entre composants.
- Importance de limiter les capacités d'un système aux agents autorisés.
- Gestion des missions hors périmètre.

## 5. Difficultés rencontrées

Au début, l'ancien code de l'Orchestrator était toujours utilisé.

Cela empêchait le Planner d'intervenir et les deux agents étaient encore exécutés selon l'ancienne logique.

Le problème a été identifié en vérifiant la présence de l'initialisation du Planner et de son appel dans la méthode `run()`.

Le fichier a ensuite été entièrement remplacé et les tests ont confirmé le bon fonctionnement de la nouvelle architecture.

## 6. État actuel de SENTINEL AI

L'architecture contient maintenant :

- **SentinelPlanner** : utilise Qwen 2.5 pour analyser les missions et sélectionner les agents.
- **SentinelOrchestrator** : coordonne l'exécution selon le plan.
- **LogAgent** : réalise l'analyse des logs.
- **NetworkAgent** : réalise l'analyse réseau.
- **Log Tools et Network Tools** : fournissent les fonctions d'analyse utilisées par les agents.

Le système dispose d'une première architecture multi-agents avec planification par LLM.

Attention : les agents spécialisés utilisent encore des fonctions Python relativement simples et les données analysées sont fictives. Le système reste un prototype.

## 7. Prochaine session

Approfondir l'architecture actuelle avant d'ajouter de nouvelles fonctionnalités.

Objectifs :
- Comprendre précisément le rôle de chaque composant.
- Étudier la circulation des informations entre les agents.
- Identifier les limites de l'architecture actuelle.
- Réfléchir à la mise en place d'un état partagé (Shared State).
- Préparer les prochaines évolutions vers un système multi-agents plus autonome et robuste.

## 8. Bilan personnel

Cette session a permis de franchir une étape importante dans le développement de SENTINEL AI.

Le système ne repose plus uniquement sur un orchestrateur déterministe qui lance systématiquement les agents : il utilise maintenant un LLM pour analyser une mission et choisir les agents pertinents.

J'ai également pu vérifier que le système sait ne sélectionner aucun agent lorsqu'une mission est hors de son domaine.

La prochaine étape sera de mieux comprendre et renforcer cette architecture pour construire progressivement une véritable plateforme Agentic AI.

# SESSION 6 — Shared State et collaboration multi-agents

## 1. Objectifs de la session
- Comprendre le fonctionnement d'un Shared State.
- Permettre aux agents de partager leurs informations.
- Connecter le Shared State à l'Orchestrator.
- Créer un premier Verifier Agent.
- Tester la détection d'incohérences.

## 2. Travail réalisé
- Création de `agents/shared_state.py`.
- Création de la classe `SentinelState`.
- Ajout des méthodes `update()`, `get()` et `display()`.
- Modification du Log Agent pour enregistrer ses résultats dans le Shared State.
- Modification du Network Agent pour récupérer les résultats du Log Agent.
- Intégration du Shared State dans l'Orchestrator.
- Création du `Verifier Agent`.
- Intégration du Verifier Agent dans l'Orchestrator.
- Création de `agents/test_verifier.py`.
- Test réussi de cohérence et test réussi de détection d'incohérence.

## 3. Commandes utilisées
- `black agents/shared_state.py`
- `python -m agents.shared_state`
- `black agents/log_agent.py`
- `black agents/network_agent.py`
- `black agents/orchestrator.py`
- `python -m agents.orchestrator`
- `black agents/verifier_agent.py`
- `black agents/test_verifier.py`
- `python -m agents.test_verifier`

## 4. Notions apprises
- Shared State : espace de données commun aux agents.
- `update()` : enregistrer ou modifier une information.
- `get()` : récupérer une information.
- Partage de contexte entre agents.
- Orchestration multi-agents.
- Vérification des résultats.
- Détection d'incohérences.
- Utilisation de `any()` en Python.
- Différence entre vérification déterministe et raisonnement par LLM.

## 5. Difficultés rencontrées
- Adapter les agents pour qu'ils utilisent le même état partagé.
- Faire circuler les résultats entre les agents.
- Organiser l'ordre d'exécution dans l'Orchestrator.
- Comprendre comment détecter les désaccords entre observations.

## 6. État actuel de SENTINEL AI
Le projet possède maintenant :
- Un Planner utilisant Qwen 2.5.
- Un Orchestrator Python.
- Un Log Agent.
- Un Network Agent.
- Un Shared State commun.
- Un Verifier Agent basé sur des règles Python.

Les tests de partage des résultats et de détection d'incohérences sont réussis.

Les analyses utilisent encore des données fictives. Le Verifier Agent ne garantit pas la véracité des observations et ne couvre pas encore tous les cas possibles.

## 7. Prochaine session
- Améliorer le mécanisme de vérification.
- Introduire progressivement le raisonnement par LLM dans les agents.
- Préparer une architecture plus avancée avec gestion du contexte et des décisions.

## 8. Bilan personnel
Cette session m'a permis de comprendre comment plusieurs agents peuvent collaborer grâce à une mémoire de travail commune.

J'ai également découvert l'intérêt d'un agent chargé de vérifier les résultats des autres agents plutôt que de faire confiance aveuglément à leurs conclusions.

SENTINEL AI commence à prendre une véritable forme de système multi-agents.


# Session 7 — Vérification intelligente, rapports et interface Streamlit

## 1. Objectifs de la session
- Ajouter une vérification intelligente des analyses.
- Générer des rapports de sécurité avec un LLM.
- Sauvegarder les rapports localement.
- Mettre en place un historique des analyses.
- Créer une première interface graphique avec Streamlit.

## 2. Travail réalisé
- Amélioration du Verifier Agent avec Qwen.
- Création du Report Agent pour produire des rapports structurés.
- Ajout de la sauvegarde automatique des rapports au format JSON dans `reports/`.
- Création du module ReportHistory pour consulter les rapports précédents.
- Installation de Streamlit.
- Création de `app.py`.
- Développement de l'interface SENTINEL AI avec :
  - Saisie d'une mission.
  - Lancement de l'analyse.
  - Affichage du résumé.
  - Affichage du niveau de risque.
  - Affichage des constatations et recommandations.
  - Affichage de la vérification.
  - Consultation de l'historique des rapports.

## 3. Commandes utilisées
```powershell
pip install streamlit
black app.py
streamlit run app.py
```

## 4. Notions apprises
- Création d'une interface avec Streamlit.
- Utilisation de `st.session_state` pour conserver des résultats.
- Interaction entre une interface graphique et un orchestrateur Python.
- Affichage dynamique de rapports.
- Persistance de données au format JSON.
- Organisation d'une application Python en modules.

## 5. Difficultés rencontrées
- Compréhension du premier écran de bienvenue de Streamlit.
- Lancement de l'application depuis le terminal VS Code.
- Vérification de l'affichage de l'interface et du rapport.

Les difficultés ont été résolues.

## 6. État actuel de SENTINEL AI
Le projet dispose maintenant :
- D'un Planner utilisant Qwen.
- D'un Log Agent.
- D'un Network Agent.
- D'un Verifier Agent utilisant Qwen.
- D'un Report Agent utilisant Qwen.
- D'un Shared State.
- D'un orchestrateur central.
- D'une sauvegarde JSON des rapports.
- D'un historique des rapports.
- D'une interface Streamlit fonctionnelle.

Le premier test de mission depuis l'interface a été réussi.

Les analyses utilisent encore des données fictives et certaines étapes reposent sur des règles Python. Le projet reste un prototype de laboratoire.

## 7. Prochaine session
- Améliorer l'interface Streamlit.
- Renforcer la robustesse des agents et la gestion des erreurs.
- Améliorer la qualité des analyses croisées.
- Préparer une architecture plus avancée avec LangGraph.
- Ajouter des tests pour fiabiliser le fonctionnement global.

## 8. Bilan personnel
Cette session marque une étape importante : SENTINEL AI possède désormais une interface graphique et peut être utilisé sans passer directement par le terminal pour lancer une mission.

Le projet commence à prendre la forme d'une véritable plateforme multi-agents orientée cybersécurité. Il reste du travail pour renforcer l'autonomie, la fiabilité et la pertinence des agents, mais une première version fonctionnelle est maintenant disponible.


# Session 8 — Renforcement de l'intelligence et de la fiabilité multi-agents

## 1. Objectifs de la session
- Améliorer la collaboration entre les agents.
- Renforcer les décisions du Planner.
- Fiabiliser les vérifications et les rapports.
- Ajouter une gestion des erreurs au niveau de l'orchestrateur.
- Tester les situations normales et les pannes volontaires.

## 2. Travail réalisé
- Amélioration du Network Agent : Qwen compare désormais les observations des logs et du réseau.
- Amélioration du Planner : ajout d'un ordre d'exécution déterministe pour respecter les dépendances.
- Renforcement du Verifier Agent : validation des réponses JSON et gestion des erreurs LLM.
- Renforcement du Report Agent : prise en compte des échecs et génération de rapports prudents.
- Amélioration du Shared State : suivi des statuts des agents, des erreurs et de l'état global de la mission.
- Modification de l'Orchestrator : gestion des erreurs individuelles et arrêt des agents dépendants lorsque nécessaire.
- Ajout du refus des missions hors périmètre.
- Tests de fonctionnement normal, de mission non pertinente et d'échec volontaire d'un agent.

## 3. Commandes utilisées
```powershell
black agents/network_agent.py
black agents/planner.py
black agents/verifier_agent.py
black agents/report_agent.py
black agents/shared_state.py
black agents/orchestrator.py

python -m agents.orchestrator
python -m agents.test_verifier
python -m agents.test_report
python -m agents.shared_state
```

## 4. Notions apprises
- Dépendances entre agents.
- Analyse croisée avec un LLM.
- Validation des sorties JSON.
- Gestion des exceptions Python.
- Suivi d'état partagé.
- Gestion des échecs partiels.
- Séparation entre décisions du LLM et règles déterministes Python.
- Fiabilité des systèmes multi-agents.

## 5. Difficultés rencontrées
- Erreur de syntaxe lors du remplacement du Report Agent.
- Incompatibilité entre l'appel de SentinelState.get() et sa signature initiale.
- Correction de la gestion des erreurs dans les rapports.
- Tests avec panne volontaire du Log Agent.

Les difficultés ont été corrigées.

## 6. État actuel de SENTINEL AI
Le projet dispose maintenant :
- D'un Planner utilisant Qwen.
- D'un Log Agent.
- D'un Network Agent avec analyse croisée par Qwen.
- D'un Verifier Agent avec gestion des erreurs.
- D'un Report Agent capable de produire des rapports prudents.
- D'un Shared State enrichi.
- D'un Orchestrator avec suivi des erreurs.
- D'un mécanisme de refus des missions hors périmètre.
- D'une sauvegarde JSON et d'un historique des rapports.
- D'une interface Streamlit déjà créée et testée.

Les tests normaux et les scénarios d'échec volontaire ont été exécutés avec succès.

## 7. Prochaine session
- Améliorer l'interface et l'exploitation de l'historique.
- Renforcer les tests automatisés.
- Préparer la migration vers LangGraph.
- Développer une orchestration plus dynamique et une meilleure autonomie des agents.

## 8. Bilan personnel
Cette session a permis de faire évoluer SENTINEL AI vers une architecture multi-agents plus robuste. Les agents collaborent davantage, les dépendances sont contrôlées et les erreurs sont mieux gérées. Le projet se rapproche d'une plateforme Agentic AI présentable dans un portfolio technique.
