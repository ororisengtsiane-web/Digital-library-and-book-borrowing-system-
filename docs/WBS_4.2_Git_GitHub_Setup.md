# WBS 4.2 — Git and GitHub Repository

## Purpose
This package supports Work Package 4.2 of the Digital Library and Book Borrowing System.

## WBS deliverable
A GitHub repository with `main` and `develop` branches.

## Current project context
The `rory-digital-library` branch contains the WBS 4.1 audit commit (`ed32892`).
The repository remote is:

`https://github.com/ororisengtsiane-web/Digital-library-and-book-borrowing-system-`

The 4.1 audit commit should be preserved. Do not delete or overwrite it.

## Branch setup

The repository already contained the `main` branch on GitHub.

The existing WBS 4.1 audit branch was preserved:

`rory-digital-library`

The `develop` branch was created from the existing `origin/main` branch. The WBS 4.1 audit commit (`ed32892`) was then brought into `develop`.

The following commands were used:

```bash
git switch develop
git push -u origin develop
```

## Security checks
The existing `.gitignore` should continue excluding `.env`, database files, virtual environments, Python cache files, and generated media/static files.

Check what is tracked:

```bash
git ls-files
```

Check the current commit contents:

```bash
git ls-tree -r --name-only HEAD
```

Never add real `.env` files, passwords, API keys, `db.sqlite3`, or `myenv/` to Git.

## Suggested branch workflow
- `main`: stable, reviewed project version.
- `develop`: integration branch for ongoing work.
- Feature branches: optional branches for individual features, merged into `develop` after testing.

## Completion evidence
After creating and pushing the branches, verify:

```bash
git branch -a
git status
```

Then confirm that GitHub displays both `main` and `develop` in the repository's branch list.

## Status
This package contains the instructions and evidence checklist. Work Package 4.2 is complete only after the local branch setup and GitHub pushes have succeeded and been verified.
