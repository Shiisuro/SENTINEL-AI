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
