<!-- Made by scripts/build.py from packaging/i18n/fr.txt: edit that file -->
<p align="center"><img src="../../assets/cover-en.png" alt="taskoutfit" width="100%"></p>

<h1 align="center">taskoutfit</h1>

<p align="center"><b>Une couche de qualité pour les assistants IA. Elle définit la tâche, applique les règles du métier concerné et vérifie le résultat avant de le déclarer terminé.</b></p>

<p align="center" id="languages">
<a href="../../README.md">English</a> · <a href="../../docs/i18n/uk.md">Українська</a> · <a href="../../README.ru.md">Русский</a> · <a href="../../docs/i18n/zh.md">简体中文</a> · <a href="../../docs/i18n/es.md">Español</a> · <a href="../../docs/i18n/pt.md">Português (Brasil)</a> · <b>Français</b> · <a href="../../docs/i18n/de.md">Deutsch</a> · <a href="../../docs/i18n/ja.md">日本語</a> · <a href="../../docs/i18n/ko.md">한국어</a> · <a href="../../docs/i18n/hi.md">हिन्दी</a> · <a href="../../docs/i18n/it.md">Italiano</a>
</p>

<p align="center"><sub>Traduction de l'essentiel. La version complète et la plus récente : <a href="../../README.md">English</a></sub></p>

## Installation

**Claude Code.** Exécutez la commande dans un terminal, puis ouvrez une nouvelle conversation. Une courte configuration commence au premier message.

```bash
claude plugin install taskoutfit --marketplace rettargatted/taskoutfit
```

**Autres programmes. Chacun a son propre plugin :**

| Programme | Installation |
|---|---|
| GitHub Copilot CLI | `copilot plugin marketplace add rettargatted/taskoutfit`<br>`copilot plugin install taskoutfit@taskoutfit` |
| VS Code | Command Palette, **Chat: Install Plugin from Source**, `https://github.com/rettargatted/taskoutfit` |
| Codex | `codex plugin marketplace add rettargatted/taskoutfit`<br>`/plugins`, `/hooks` |
| Gemini CLI | `gemini extensions install https://github.com/rettargatted/taskoutfit --ref gemini` |
| Factory Droid | `droid plugin marketplace add https://github.com/rettargatted/taskoutfit`<br>`droid plugin install taskoutfit@taskoutfit --scope user` |
| OpenCode | `opencode plugin add 'github:rettargatted/taskoutfit::path:plugin'` |
| Cursor, Qwen Code, Google Antigravity | [deux ou trois commandes, indiquées ici](../PLUGINS.md#installation) |

Prérequis : Python 3.9 ou version ultérieure. Aucune autre dépendance.

## La différence en pratique

| Demande | Résultat fréquent sans règles | Avec taskoutfit |
|---|---|---|
| « Fais une page pour notre café » | Une page est produite aussitôt, avec des prix inventés et sans vérification sur téléphone | Le public, le contenu et les critères d'acceptation sont d'abord définis. La page est examinée en largeur de téléphone et d'ordinateur, et les informations manquantes sont listées |
| « Ça ne marche toujours pas » | Une autre supposition est essayée | La panne est reproduite, sa cause établie et corrigée, puis le scénario initial est répété |
| « Les prix en euros, je l'ai déjà dit » | La consigne est perdue dans la conversation suivante | La consigne est enregistrée et appliquée dans les conversations suivantes |
| « Quelle est la différence entre TCP et UDP ? » | Une réponse | Une réponse, sans étape supplémentaire |

## Fonctionnement

<p align="center"><img src="../../assets/demo-en.gif" alt="Fonctionnement" width="100%"></p>

Chaque demande reçoit l'un des cinq niveaux, selon la quantité de travail et le coût d'une erreur. Le choix est automatique et ne demande aucune commande. Une question ne reçoit aucune étape supplémentaire ; une tâche importante reçoit des règles professionnelles et une vérification indépendante ; un projet critique reçoit un cahier des charges, des agents distincts pour le travail, la relecture et les tests, ainsi qu'un conseil de trois membres.

<p align="center"><img src="../../assets/levels-en.png" alt="Cinq niveaux, de la question au projet critique" width="100%"></p>

Dans Claude Code, le programme renvoie le travail tant qu'une vérification obligatoire manque. Le nombre de renvois est limité, et les vérifications non effectuées sont indiquées dans la réponse. [HOW-IT-WORKS](../HOW-IT-WORKS.md)

## Métiers et tâches

Des règles pour 142 métiers et tâches, 426 méthodes de travail et 13 normes détaillées. Les règles applicables sont choisies pour chaque demande, et elles seules sont chargées ; les autres n'occupent aucune place dans la conversation.

<p align="center"><a href="../PROFESSIONS.md"><img src="../../assets/professions-en.png" alt="Métiers et tâches" width="100%"></a></p>

Les fiches sur la santé, le droit, la finance et la construction contiennent des règles générales de travail. Elles ne remplacent pas un spécialiste agréé.

## Composants

| Composant | Fonction |
|---|---|
| **checks** | Détermine la profondeur de la vérification pour chaque demande |
| **briefs** | Développe une demande courte en cahier des charges |
| **professional rules** | Applique les normes du métier concerné |
| **corrections** | Enregistre les corrections de l'utilisateur et les applique ensuite |
| **working rules** | Exige de vérifier au lieu de supposer et de ne rien changer hors de la demande |
| **planner** | Gère les grands projets sur plusieurs conversations |
| **prompt writer** | Prépare des prompts pour d'autres outils d'IA : images, vidéo, voix et code |
| **strict check** | Examen approfondi pour la santé, l'argent, le droit et les suppressions irréversibles |
| **tool offers** | Recommande un outil issu d'une liste vérifiée. L'installation exige votre accord |
| **my skills** | Tient compte des compétences déjà installées |
| **model choice** | Dans Claude Code, attribue à chaque demande un modèle adapté, jamais supérieur à celui choisi pour la conversation |
| **command guard** | Retient une commande qui détruirait du travail jusqu'à votre accord |
| **short output** | Raccourcit les longues sorties de tests et de compilation. Les erreurs restent entières et le texte complet est conservé dans un fichier |
| **continuation** | Note où une conversation s'est arrêtée, pour que la suivante dans le même dossier puisse reprendre |
| **backups** | Crée chaque semaine une copie locale des réglages de Claude |

Écrivez vos demandes en français ; les réponses seront aussi en français. Les commandes sont les mêmes dans toutes les langues :

| Message | Effet |
|---|---|
| `taskoutfit off briefs` / `taskoutfit on briefs` | Désactive ou active un composant |
| `taskoutfit off` / `taskoutfit off everywhere` | Suspend taskoutfit dans cette conversation ou dans toutes |
| `taskoutfit 1: …` | Fixe le niveau manuellement, de 0 à 4 |
| `remember: …` | Enregistre une règle pour toutes les conversations suivantes |
| `continue the last chat` | Reprend là où la conversation précédente de ce dossier s'est arrêtée |
| `taskoutfit usage` | Affiche l'utilisation des derniers jours par modèle et par projet |
| `taskoutfit status` | Lance un autocontrôle, sans appel au modèle |

## Configuration existante

taskoutfit fonctionne avec la configuration déjà en place. Sur demande, il examine CLAUDE.md, les règles et les compétences et propose des améliorations. Chaque modification est présentée en entier et n'est faite qu'après accord ; les versions antérieures sont conservées et peuvent être rétablies.

Si vous venez d'un autre projet, un tableau de douze projets connus indique ce qui remplace quoi. [SWITCHING](../SWITCHING.md)

## Compatibilité

| Programme | État | Modèle |
|---|---|---|
| Claude Code | **vérifié** | taskoutfit le choisit pour chaque demande |
| Gemini CLI | **vérifié** | taskoutfit fait passer les questions simples de Pro à Flash (expérimental) |
| OpenCode | **vérifié** | taskoutfit fait passer les questions simples à un modèle moins cher du même fournisseur (expérimental) |
| GitHub Copilot CLI, Codex | **vérifié** | le modèle que vous avez choisi |
| VS Code, Cursor, Qwen Code, Google Antigravity, Factory Droid | expérimental | le modèle que vous avez choisi |

*Vérifié* : installé, et chargement confirmé par le programme. *Expérimental* : conçu selon la documentation officielle du programme et pas encore confirmé dans celui-ci. Si un programme ne permet pas à un plugin de changer de modèle, seule cette fonction est absente.

## Sécurité et confidentialité

- Aucun serveur, compte, télémétrie ni service en arrière-plan
- Aucun mot de passe ni aucune clé ne sont demandés
- Toutes les données sont stockées localement et peuvent être entièrement supprimées

[SECURITY](../../SECURITY.md)

## Combien cela coûte-t-il ?

taskoutfit est gratuit. Dans une conversation Claude Code sur Opus, une demande ordinaire a consommé 45 à 61 % de moins que sans taskoutfit, car Sonnet y répond ; une demande importante a consommé 10 à 14 % de plus, car une vérification suit. Dans une conversation sur Sonnet, une question simple a consommé 82 à 88 % de moins, car Haiku y répond ; les autres demandes n'y sont pas moins chères. [MEASUREMENTS](../MEASUREMENTS.md#cost-since-080)

## Mise à jour et suppression

| | Claude Code | Autres programmes |
|---|---|---|
| Mettre à jour | `claude plugin update taskoutfit@taskoutfit` | [PLUGINS](../PLUGINS.md) |
| Supprimer | `remove taskoutfit completely`, `claude plugin uninstall taskoutfit@taskoutfit` | [PLUGINS](../PLUGINS.md) |

<sub>Projet indépendant, sans lien avec Anthropic ni avec les éditeurs des autres programmes. [MIT](../../LICENSE)</sub>
