---
status: transient
---

# Todo

## Rapatrier le skill d'écriture des plugins dans un CLAUDE.md

Le skill [klaudeus-writing-plugins](/home/neimad/git/conf/claude/skills/klaudeus-writing-plugins/SKILL.md) existait parce que les plugins étaient éclatés entre plusieurs dépôts. Avec un seul dépôt, son contenu rejoint un CLAUDE.md de ce dépôt, et le skill disparaît.

## Refaire le README

Le [README.md](../README.md) actuel décrit encore un méta-paquet sans code, à réécrire entièrement. Il explique aux utilisateurs toutes les subtilités de l'architecture à prérequis : installer le framework à la main avant tout plugin, lancer `/reload-plugins` après chaque installation ou mise à jour d'un plugin, lancer `uv tool upgrade klaudeus` quand on met à jour ses plugins, le message qu'un hook affiche quand le framework manque ou est trop ancien, et le fait qu'un plugin désinstallé laisse les commandes du framework en place.

## Reverser la proposition d'architecture dans la documentation

Reverser dans des fichiers de documentation les contenus importants de la [proposition d'architecture](/home/neimad/git/klaudeus-topics/.agents/2026-12-24-16-50-38-887-7822cd1a-a7f2-448c-b569-927f42dd0d20/proposition-architecture.md), document de travail qui n'a servi qu'à implémenter. Ce document vit dans le dépôt `klaudeus-topics`, à reverser avant la suppression de ce dépôt.

## Vérifier le framework depuis un plugin sans hook

Un plugin qui n'apporte que des skills n'a aucun hook pour vérifier que le framework est présent et assez récent. Point gardé pour plus tard par le mandant. Sa piste : un hook `PreToolUse` sur Bash, puisqu'une commande ne passe que par Bash, ou une variable d'environnement. Idée de l'agent : tout plugin porte au moins un hook de démarrage qui ne fait que cette vérification. Comme aucun hook n'installe, il n'y a ni ordre ni concurrence à gérer.

## Revoir le lanceur des hooks et le nom de leur module

Ajustements que le mandant fera : le nom et la forme du lanceur commun, [klaudeus.core.run](../src/klaudeus/core/run.py), et le nom du module d'un hook, comme `klaudeus.topics`, qui ne contient pas le mot hook, ce que le mandant juge contre-intuitif pour un utilisateur.

## Essayer le plugin installé

Recenser les chemins d'installation et de configuration du plugin, avec et sans les bugs de Claude Code. En premier, une installation réelle : `uv tool install klaudeus`, `/plugin marketplace add`, `/plugin install klaudeus-topics@klaudeus`, `/reload-plugins`, et constater que le plugin fonctionne : les fichiers qu'il doit créer existent, avec les bonnes valeurs. Ensuite, un parcours d'essai par bug à corriger, comme le chargement par `--plugin-dir`. Points à vérifier sur l'installation réelle : un hook trouve le framework installé par `uv tool install klaudeus`, et Claude Code affiche clairement son message quand le framework manque ou est trop ancien. Déjà constaté, commande du hook lancée à la main contre le framework installé : les 4 cas répondent comme attendu, en 78 ms. Aucun dossier `bin/` à la racine du plugin, [plugins/klaudeus-topics/](../plugins/klaudeus-topics/) : claude.ai et Cowork refusent le plugin. La marketplace `klaudeus`, dans [marketplace.json](../.claude-plugin/marketplace.json), désigne le plugin par le chemin relatif `./plugins/klaudeus-topics` : ajoutée par le chemin local du dépôt, elle charge les fichiers courants, sans dépôt poussé sur GitHub.

## Sortir la marketplace de développement du dépôt

Le mandant ne veut pas de `marketplace.json` de développement dans le dépôt, qu'un utilisateur inattentif pourrait ajouter, sans perdre pour autant l'installation locale. Piste : une marketplace hors du dépôt, dont l'entrée prend une source `command` en mode `link`, comme `echo /home/neimad/git/klaudeus/plugins/klaudeus-topics`, que Claude Code charge en place (https://code.claude.com/docs/en/plugins/marketplace-reference). Limite : une session lancée dans le dossier du plugin, ou plus bas, ne charge pas le plugin. Pistes écartées : un chemin avec `..` ou absolu échoue à la validation, un lien symbolique n'est pas suivi, une source `url` en `file://` copie le plugin en cache, modifications prises seulement après commit et `claude plugin update`.

## Nommer l'agent principal de son vrai nom

Remplacer `main`, valeur par défaut du type et de l'identifiant de l'agent principal, par ses vraies valeurs, puisque l'utilisateur peut changer d'agent principal. Pistes à confirmer : le champ `agent_type` des payloads, présent avec `claude --agent <name>`, le transcript de la session. Piste du mandant : la clé d'agent par défaut des settings, et sans elle, le nom de l'agent par défaut de Claude Code, à trouver.

## Confirmer la stabilité de `session_id`

Confirmer par un essai manuel que `session_id` reste stable sur `resume` et `compact`, affirmé par le mandant, contredit par l'issue https://github.com/anthropics/claude-code/issues/12235, confirmé par l'issue https://github.com/anthropics/claude-code/issues/8207.

## Brancher Claudius sur le plugin

Le plugin fixe l'emplacement du fichier des sujets sous `.klaudeus/`, alors que Claudius range les fichiers d'un agent dans son répertoire agent, horodaté comme `.agents/2026-12-23-18-29-47-944-<session_id>/` : choisir comment brancher Claudius sur le plugin.

## Décider des exemptions de sous-agents

Décider si le plugin expose une option qui exempte certains types de sous-agents du fichier des sujets, comme les agents intégrés `Explore` ou `Plan`, alors que le protocole vaut aujourd'hui pour tous les agents. Interrogation du mandant : restreindre plutôt le protocole aux seuls agents de type klaudeus.

## Traduire le plugin en anglais

Traduire en anglais tout le plugin, sans exception. Le code et les configurations, comme `plugin.json`, sont traduits. Les textes injectés de [prompts/](../src/klaudeus/topics/prompts/) aussi. Restent le README, à revoir avec le mandant avant sa traduction, et ce TODO.

## Retirer l'ancien mécanisme de Claudius

Une fois le plugin installé, retirer de Claudius la section Arbre des sujets de `agents/definitions/claudius-main/instructions.md` et la création de `topics.md` par `ensure_topics_file` de `src/claudius/hook/start_agent/hook.py`.

## Extraire le plugin dans son propre dépôt

Extraire le plugin dans un dépôt propre, avec son historique, comme par `git subtree split --prefix=plugins/klaudeus-topics` ou `git filter-repo`. Condition : le plugin n'importe rien de `src/claudius/`, ses commits ne mêlent pas le reste de Claudius.

## Identifier l'agent principal dans `Stop`

Le payload de `Stop` ne porte pas `agent_id`, celui de `SubagentStop` le porte : l'absence d'`agent_id` désigne l'agent principal. `agent_type` n'apparaît dans le payload de `SessionStart` qu'avec `claude --agent <name>`. À confirmer sur des payloads réels.

## Gérer les changements de `session_id`

Le `session_id` change sur `/clear` (`SessionStart` de source `clear`), sur `/branch` et `--fork-session`, et peut valoir l'identifiant de démarrage sur `--continue` ou `--resume` sans identifiant (https://code.claude.com/docs/en/env-vars). Chaque changement ouvre un nouveau fichier des sujets, l'arbre précédent n'est plus suivi. Décider du comportement, comme une reprise de l'arbre précédent sur `clear`. Un sous-agent repris garde son `agent_id`, donc son fichier.

## Vérifier `CLAUDE_PROJECT_DIR` dans les cas limites

Vérifier la valeur de `CLAUDE_PROJECT_DIR` hors dépôt Git, non documentée, et sa présence dans chaque événement du plugin (`SessionStart`, `SubagentStart`, `Stop`, `SubagentStop`), que la documentation n'énumère pas. Cas particuliers documentés : une session worktree lancée depuis l'application desktop pointe vers la racine du checkout principal, `/cd` ne change pas `CLAUDE_PROJECT_DIR`.

## Tracer un 2e manquement

Après un rejet, `stop_hook_active` laisse le tour finir, même si l'agent n'a toujours pas écrit son fichier : décider s'il faut le signaler, comme par un `systemMessage` à l'utilisateur.

## Versionner le plugin

Claude Code ne met à jour un plugin que si sa `version` change, `version` de `plugin.json` d'abord, puis celle de l'entrée de marketplace, sinon SHA du commit : changer la version à chaque livraison, ou l'omettre. L'auto-update est désactivé hors marketplace officielle, l'utilisateur lance `claude plugin update`. `claude plugin validate` avertit d'une `version` absente, alors que la documentation d'hébergement propose de l'omettre (https://code.claude.com/docs/en/plugins/host-marketplace.md#release-a-new-version). Une marketplace ajoutée par chemin local charge les fichiers courants à chaque session, quelle que soit la version.

La version d'une release vit à plusieurs endroits : le tag Git, que hatch-vcs lit pour le paquet PyPI, la `version` du `plugin.json` de chaque plugin, et la version minimale du framework que ses hooks demandent. Le framework et tous les plugins portent la même version. La commande locale [klaudeus-release](../scripts/klaudeus-release) écrit la version dans ces fichiers, commite, pose le tag annoté et pousse, le tag déclenchant le workflow `publish-to-pypi.yml`. Aucun workflow GitHub ne commite dans le dépôt, ce qui évite aussi un `git pull` après chaque release. La commande vit dans le dépôt, hors du paquet publié, pour ne pas s'exposer aux utilisateurs du framework. Elle n'a jamais été exécutée.

## Compléter les métadonnées de distribution

`plugin.json` n'a pas de `keywords` (https://code.claude.com/docs/en/plugins-reference#fields). Une seule source de vérité : `plugin.json`, l'entrée de marketplace ne répète pas ces champs.

## Rendre l'instruction personnalisable

Décider d'une option qui remplace le texte de l'instruction injectée, et de la langue de ce texte, aujourd'hui en anglais, pour des utilisateurs d'autres langues.

## Vérifier le plugin dans l'extension VS Code

L'issue https://github.com/anthropics/claude-code/issues/18547 (v2.1.9, janvier 2026) rapporte que l'extension VS Code ne déclenche pas les hooks des plugins. Un bot l'a fermée en `not_planned` pour inactivité, sans correctif. La documentation affirme que les hooks tournent dans les extensions IDE (https://code.claude.com/docs/en/hooks), et des issues plus récentes constatent dans l'extension le déclenchement de `SessionStart` et `Stop` venus d'un plugin (https://github.com/anthropics/claude-code/issues/69380, https://github.com/anthropics/claude-code/issues/114408). Aucune source ne couvre `SubagentStart` et `SubagentStop` dans l'extension, mais un constat les couvre : dans l'extension VS Code, le `SubagentStart` du plugin a créé les fichiers des sujets de sous-agents de la session `461792a3-6249-4f81-90ac-fa87df324829`. En CLI, `SubagentStart` d'un plugin ne se déclencherait pas (https://github.com/anthropics/claude-code/issues/16288, ouverte), ni `SubagentStop` d'un sous-agent lancé en arrière-plan (https://github.com/anthropics/claude-code/issues/82249). Les sessions distantes de l'app desktop ne copient pas `hooks/` (https://github.com/anthropics/claude-code/issues/83643, ouverte). À vérifier, puis à documenter dans le README.

## Prévoir la neutralisation d'un hook `Stop`

Claude Code ignore un hook `Stop` après 8 blocages consécutifs sans appel d'outil (https://code.claude.com/docs/en/hooks-guide). Sans effet avec la garde `stop_hook_active`, à garder en tête.

## Documenter le développement du plugin

Documenter dans le README, ou un guide de contribution, la boucle de développement : `claude plugin validate <chemin>`, `claude --debug --plugin-dir <chemin absolu>`, `/reload-plugins`, journal `~/.claude/debug/<session-id>.txt`, essai d'un hook à la main par un payload JSON sur stdin.

## Traiter `clear` comme un démarrage

Sur `SessionStart` de source `clear`, le hook crée le fichier du nouveau `session_id` et injecte l'instruction, comme sur `startup`. Sur `resume` et `compact`, il crée aussi le fichier s'il manque, même sans réinjection. À valider avec la gestion des changements de `session_id`.

## Corriger le lien vers le TODO de Claudius

Le lien vers le TODO.md de Claudius de la section Migrer en Rust pointe encore vers l'ancien emplacement `../../TODO.md`.

## Valider l'encadrement des erreurs

Un message d'erreur émis avant la lecture du payload, ou d'un payload sans `hook_event_name`, porte `<hook event="unknown">`, valeur à valider. Claude Code pourrait n'afficher que la 1re ligne de la sortie d'erreur d'un hook en échec non bloquant, soit la seule balise ouvrante : à vérifier sur une installation réelle. La trace d'une erreur imprévue sort dans un 1er bloc encadré, le message générique dans un 2e.

## Gérer les options de plugin dans `core`

Le plugin n'a plus d'options, mais le problème persiste pour les prochains plugins klaudeus qui en auront : `core` devra le traiter. Constats sur les options `userConfig` de `plugin.json` :

- Lecture : les options arrivent aux hooks en variables d'environnement `CLAUDE_PLUGIN_OPTION_<KEY>`. La substitution `${user_config.KEY}` ne marche qu'en forme exec, une commande en forme shell qui la contient échoue. Les options valent pour l'utilisateur, tous projets confondus, Claude Code ignore les valeurs posées au niveau d'un projet
- Valeur par défaut absente : Claude Code n'exporte pas la variable d'une option jamais saisie, malgré son `default`, en `--plugin-dir` comme après installation (https://github.com/anthropics/claude-code/issues/103104, ouverte). Constaté après `claude plugin install` : `SessionStart:startup hook failed`, `variable d'environnement absente`. Correctif retenu à l'époque : une option absente ou vide prend le `default` lu dans `plugin.json`. À décider : le sort d'une option sans `default`
- Format : celui d'un booléen dans la variable n'est pas documenté, à confirmer sur une installation réelle
- Configuration : dans `/plugin configure` en CLI, les options à choix (`options`) se règlent aux flèches, mais une option texte s'affiche vide, sans son `default`, ce que le mandant juge anormal. `/plugin` n'existe pas dans l'extension VS Code, et la boîte de configuration ne s'ouvre pas sous `--plugin-dir`. Valeurs d'essai par `--settings '{"pluginConfigs":{"<plugin>@inline":{"options":{…}}}}'`
- Versions de Claude Code : le champ `options` exige v2.1.271, une version plus ancienne ne charge pas le plugin. Les lignes du panneau `/config` exigent v2.1.269
- Langue : les titres et descriptions des options suivent la langue du plugin, à décider avec sa traduction

## Reprendre les briques génériques des hooks de conf/claude

Une fois la refonte du plugin terminée, reprendre dans `klaudeus.core` les briques génériques des hooks de [conf/claude](/home/neimad/git/conf/claude/), utiles aux prochains plugins klaudeus :

- Sorties complètes de Claude Code : `permissionDecision` `deny`, `ask`, `allow` avec `updatedInput`, `continue: false`, `stopReason`, `systemMessage` ([harness.py](/home/neimad/git/conf/claude/src/claudius/hook/harness.py#L32-L73))
- Le wrapper de hooks [hook_entry_point.py](/home/neimad/git/conf/claude/configuration/hook_entry_point.py), en entier : [Intégrer le wrapper de hooks de conf/claude](#intégrer-le-wrapper-de-hooks-de-confclaude)
- `agent_type` et la détection d'un agent de plugin, par un `:` dans `agent_type` ([plugin_agent.py](/home/neimad/git/conf/claude/src/claudius/plugin_agent.py#L4-L5)), utiles aux exemptions de sous-agents

Écartés : la génération des settings, que `hooks.json` remplace, le `chdir(cwd)`, puisque le plugin part de `CLAUDE_PROJECT_DIR`.

## Intégrer le wrapper de hooks de conf/claude

Intégrer dans `core` le wrapper de hooks [hook_entry_point.py](/home/neimad/git/conf/claude/configuration/hook_entry_point.py), pour qu'aucun hook n'échoue en silence : il lance le hook dans un sous-processus, et transforme une panne en verdict d'arrêt adapté à l'événement. Le mandant décide seul de son contenu. Ce dépôt bâtit les fondations de la série klaudeus en reprenant des éléments de conf/claude, que le mandant sépare de ses mécanismes enchevêtrés.

L'intégration est une fusion de `hook_entry_point.py` dans `klaudeus.core.hook`, sans doublon entre les deux :

- Objet d'intention `{exit_code, stdout, stderr}` du wrapper et sortie directe du verdict par `dispatch_hook_event` : un seul contrat
- Encadrement `<hook event="…">` du wrapper et `wrap_in_hook_tag` de `additional_context` et `block` : un seul encadrement
- Le wrapper reçoit le module du hook, au lieu du module `claudius.hook.<nom>.hook`, et le lance avec l'interpréteur du framework installé, au lieu de celui de `CLAUDIUS_VENV_BIN_DIR`
- Taille : le wrapper compte 530 lignes, la fusion dépasse la limite de 500 lignes d'un fichier et impose un découpage

Mise à disposition : le wrapper rejoint le lanceur commun des hooks, [klaudeus.core.run](../src/klaudeus/core/run.py), que la commande de chaque hook appelle par `python -m`. Placé au plus haut niveau, il rattrape aussi une erreur à l'import du code d'une fonctionnalité.

Une fois le wrapper intégré, la commande de hook de chaque plugin, comme celle de [hooks.json](../plugins/klaudeus-topics/hooks/hooks.json), passe par lui : ce point d'entrée global, qui vit toujours dans conf/claude, devient le seul chemin d'exécution d'un hook.

## Contrôler le format de l'arbre des sujets

Le hook vérifie que l'agent respecte le format de l'arbre, notamment la cohérence des cases, récursivement : une case parente n'est cochée que si toutes ses cases filles le sont. L'instruction injectée devra alors énoncer cette règle, pour que l'agent évite le rejet.

## Industrialiser la création des plugins klaudeus

Donner aux agents les moyens de créer chaque futur plugin klaudeus sans erreur, avec les mêmes recettes. Les conventions communes vivent d'abord dans [klaudeus-writing-plugins](/home/neimad/git/conf/claude/skills/klaudeus-writing-plugins/SKILL.md), à [rapatrier dans un CLAUDE.md](#rapatrier-le-skill-décriture-des-plugins-dans-un-claudemd). Restent :

- Génération : un plugin klaudeus crée le squelette d'un nouveau plugin, sans copier ni cookiecutter
- Contrôles mécaniques : des hooks pre-commit qui vérifient l'arborescence et les conventions de chaque plugin

## Stabiliser le dossier de l'agent principal

Le dossier d'un sous-agent est stable, puisque son `agent_type` et son `agent_id` ne changent pas. Celui de l'agent principal dépend de son `agent_type`, qui pourrait changer si l'utilisateur modifie sa configuration avant de reprendre une session, ce que rien ne confirme encore. Essai du mandant : démarrer un agent principal, changer l'agent par défaut dans la configuration, reprendre la session (`resume`), puis lire l'`agent_type` du `SessionStart` de source `resume`. Piste du mandant : un type spécial `__main__`, lien symbolique vers le dossier du type réel de l'agent principal.

## Explorer les fichiers d'événements et les transcripts

Explorer les fichiers d'événements que le mandant enregistre, comme `~/.claudius/data/events/*.jsonl`, et les transcripts des sessions, pour s'en inspirer et y trouver des idées.

## Mettre en place le rêve du framework

Mettre en place des processus d'auto-amélioration du framework klaudeus, selon le concept de rêve (dreaming) : des traitements par lots, des CI, éventuellement des notifications par téléphone, analysent périodiquement les transcripts des sessions, y détectent des motifs récurrents, puis proposent des améliorations du framework. Exemple de motif : l'agent se précipite sur l'implémentation quand le mandant lui pose une question, au lieu d'y répondre. Visée : un framework qui finit par s'améliorer lui-même, une fois assez qualitatif.

## Revoir le code par un catalogue de code smells

Idée du mandant : une base de code smells, chacun décrit en quelques lignes avec 2 ou 3 exemples de code faux puis corrigé, puisqu'un agent adhère mal à une règle générique sans exemple. À chaque édition d'un fichier, autant de sous-agents de très faible intelligence que de smells démarrent, chacun vérifiant le sien, vite et à faible coût. Exemple : à l'édition d'un fichier Python, 30 agents vérifient chacun un smell.

Analyse de l'agent :
- Juste : une règle étroite, illustrée d'exemples avant/après, fait adhérer un modèle bien mieux qu'un relecteur généraliste. Le catalogue devient la source unique, qui sert à écrire, sous forme de rule, et à revoir
- Déclencheur : un agent fait des dizaines d'éditions par tâche, chacune lancerait 30 relectures, d'où un coût et un bruit qui explosent. Revoir plutôt un diff en fin d'unité de travail, comme la fin du tour ou avant un commit
- Très petit modèle : il convient aux smells mécaniques, mais multiplie les faux positifs sur les smells de jugement, comme le nommage ou YAGNI. Des rapports bruités finissent par ne plus être lus
- Portée : une partie des défauts relevés pendant la refonte traverse plusieurs fichiers, comme une responsabilité mal placée ou un couplage entre `core` et le plugin, invisible à un relecteur d'un seul fichier

Proposition de l'agent :
1. Un outil déterministe pour le mécanique, comme le code mort ou une comparaison à `None` : un linter, comme ruff ou vulture, en pre-commit, gratuit, instantané, sans faux positif
2. 4 ou 5 relecteurs par famille de smells, comme nommage, responsabilités et couplage, code défensif ou improbable, sur-architecture, de niveau moyen, chacun avec son petit catalogue d'exemples, lancés en parallèle sur le diff en fin de tour
3. Commencer avec 5 smells relevés pendant la refonte, puis mesurer la précision avant d'en ajouter

## Écrire les tests et les lancer en CI

Doter le dépôt de tests, et les faire tourner dans un workflow GitHub Actions. Le mandant pilote les tests : il décide du moment où on s'en occupe et de chaque test, aucun agent n'écrit ni ne lance de test de sa propre initiative. Un agent qui doit lancer les tests en charge un sous-agent. Le code vit sous `src/`, les tests emploient pytest.

## Configurer Dependabot

Configurer Dependabot pour qu'il propose les mises à jour des actions des workflows GitHub Actions, comme `astral-sh/setup-uv`, épinglée à une version complète faute de tag majeur, et celles des dépendances Python du projet.

## Moderniser la syntaxe par ruff

Activer en pre-commit les règles `UP` de ruff, réimplémentation de pyupgrade, avec `target-version = "py311"` : elles signalent et corrigent automatiquement les syntaxes que Python 3.11 rend inutiles, comme `Optional` (UP045) ou `timezone.utc` (UP017). pyupgrade lui-même n'est pas nécessaire.
