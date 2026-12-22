# For a team or a company

The point: everyone's AI works by the same rules, in a version you have looked at, and nobody's personal settings are touched. Start with [what it reads, writes, runs and sends](../SECURITY.md).

## One command prepares the files

```bash
git clone https://github.com/rettargatted/taskoutfit
```

```bash
python3 taskoutfit/scripts/setup.py team taskoutfit-for-us --pace balanced --off backups
```

It only writes a new folder, `taskoutfit-for-us`. Nothing is installed.

| File | For what | Who puts it in place |
|---|---|---|
| `repository/.claude/settings.json` | one repository | anyone who can commit to it |
| `company/50-taskoutfit.json` | every computer of the company | the administrator of Claude Code |
| `READ-ME-FIRST.md` | what to do with both, and the exact version | |

- `--pace economical`, `balanced` or `careful`: how much checking, and so how much of the limit it uses.
- `--off "backups, tool offers"`: parts nobody should have. A person cannot switch these back on.
- `--pin commit` (the default) fixes the exact commit; `--pin version` fixes the release tag. Automatic updates are off in both. A commit needs Claude Code 2.1.324 or newer on every computer.

## One repository

Merge the file into `.claude/settings.json`. That makes the plugin known and enabled; each person still installs it once, from the repository's folder:

```bash
claude plugin install taskoutfit@taskoutfit --scope project
```

## Every computer

`50-taskoutfit.json` is a managed settings file. Deliver it the way you deliver the others: see [Claude Code for organisations](https://code.claude.com/docs/en/plugins/org.md). People cannot switch off what is set there. If you limit marketplaces with `strictKnownMarketplaces`, allow `rettargatted/taskoutfit` with the same `ref`.

## A team with different AI programs

```bash
python3 taskoutfit/scripts/setup.py connect --project path/to/repository
```

This adds the same rules to `AGENTS.md` and the skills to `.agents/skills`. Both are plain text without anything personal: review and commit them like any change. To take them out: `disconnect --project path/to/repository`.

## Your own rules

Fork the repository, add your standards as a set in `fields/` ([how](../fields/new-field.md)), and point the settings file at your fork.

## Moving to a new version

Read the changes, run the command above again from the new version into a new folder, try it with a few people, then replace the `ref`.

## What was checked

The files are made and their contents checked by an automatic test, against the official description of the settings. They have not been rolled out in a real company yet, so begin with a few computers.
