# Spécification : Outil de tri automatique de fichiers

## 1. Objectif et périmètre
Créer un script Python exécutable ponctuellement (manuellement ou via un planificateur de tâches) permettant de trier automatiquement les fichiers d'un dossier cible. Les fichiers sont déplacés dans des sous-dossiers correspondant à leurs types, basés sur leurs extensions.

## 2. Hors périmètre
- Surveillance continue en temps réel (daemon / service système ou watcher d'événements).
- Tri récursif (les fichiers contenus dans les sous-dossiers existants ne sont pas évalués ni déplacés).
- Interface graphique (GUI) : l'outil sera utilisable en ligne de commande (CLI).
- Modification ou analyse du contenu des fichiers.

## 3. Règles métier
- **Configuration** : Les correspondances `extension -> sous-dossier` sont définies dans un fichier de configuration externe (ex: `config.json` ou `config.yaml`).
  - Exemple : `.jpg`, `.png` -> dossier `Images` ; `.pdf`, `.docx` -> dossier `Documents`.
- **Dossiers de destination** : Les sous-dossiers de tri sont créés directement à la racine du dossier surveillé (s'ils n'existent pas déjà).
- **Fichiers non reconnus** : Tout fichier ayant une extension absente du fichier de configuration (ou n'ayant aucune extension) est déplacé vers un sous-dossier par défaut nommé `Autres`.
- **Gestion des conflits** : Si un fichier avec le même nom existe déjà dans le sous-dossier de destination, le nouveau fichier ne l'écrase pas. Il est renommé avec un suffixe incrémental (ex: `document (1).pdf`, `document (2).pdf`).
- **Résilience** : Si un fichier est verrouillé par un autre processus (ex: en cours de téléchargement) ou interdit d'accès, le script l'ignore, loggue un avertissement, et continue le tri des fichiers suivants.

## 4. Cas nominaux et limites
- **Cas nominal** : Un dossier contient `photo.jpg`, `facture.pdf` et `archive.zip`. Après exécution, les dossiers `Images`, `Documents` et `Autres` sont créés, et les fichiers y sont respectivement déplacés.
- **Cas limite 1 (Casse)** : Le tri est insensible à la casse des extensions (`.JPG` et `.jpg` sont traités de manière identique).
- **Cas limite 2 (Fichier sans extension)** : Traité comme un fichier non reconnu -> `Autres`.
- **Cas limite 3 (Dossiers existants)** : Le script ne doit traiter que les **fichiers** présents à la racine. Il ne doit pas essayer de trier ou déplacer des dossiers.

## 5. Critères d'acceptation vérifiables
- **CA1** : Le script déplace correctement les fichiers situés à la racine du répertoire cible vers les sous-dossiers configurés.
- **CA2** : Un fichier dont l'extension n'est pas configurée est déplacé dans le dossier `Autres`.
- **CA3** : En cas de doublon de nom dans la destination, le fichier déplacé est suffixé `(1)`, `(2)`, etc. sans perte de données.
- **CA4** : L'extension est évaluée sans tenir compte de la casse.
- **CA5** : Les sous-dossiers présents à la racine du dossier cible sont ignorés.
- **CA6** : Une erreur explicite est remontée si le fichier de configuration est introuvable ou mal formaté, arrêtant l'exécution avant tout déplacement.

## 6. Découpage en tickets
- **Ticket 1** : Mise en place du projet (CLI acceptant en paramètres : dossier à trier, chemin du fichier de configuration).
- **Ticket 2** : Module de lecture et de validation du fichier de configuration (ex: JSON).
- **Ticket 3** : Module d'analyse du dossier (lister uniquement les fichiers de la racine, identifier le dossier de destination en gérant la casse des extensions).
- **Ticket 4** : Module de déplacement de fichiers avec création dynamique des dossiers et gestion des conflits (renommage avec suffixe).
- **Ticket 5** : Intégration de la gestion des erreurs (fichiers verrouillés) et des logs d'exécution.
