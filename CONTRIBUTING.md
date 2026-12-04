# Come contribuire a sensori

## Postazione
Configura Git con lo standard di team (`team.gitconfig`, incluso con `include.path`)
e l'indirizzo email noreply di GitHub.

## Workflow: GitHub Flow
- `main` è sempre rilasciabile ed è protetto: si modifica solo tramite pull request.
- Ogni lavoro parte da un'issue e da un branch nato da `main`:
  `feature/<n>-descrizione`, `fix/<n>-descrizione`, `docs/descrizione`.
- I branch vivono pochi giorni; si aggiornano con `git rebase main`.

## Commit
- Conventional Commits: `tipo(ambito): descrizione`, tipi feat, fix, docs, test, refactor, chore, ci.
- Commit atomici; `Refs: #<n>` nel corpo.

## Pull request
- Titolo in formato Conventional Commits: diventa il commit su main.
- Descrizione dal template, con `Closes #<n>`.
- Almeno un'approvazione di un code owner; i controlli automatici devono essere verdi.
- Strategia di merge: squash. Il branch viene cancellato dopo il merge.

## Versioni e release
- Versionamento semantico: feat ? MINOR, fix ? PATCH, feat! ? MAJOR.
- Tag annotato `vX.Y.Z` su main e GitHub Release con note generate.
- Le correzioni alle versioni rilasciate vanno su `release/X.Y` con `git cherry-pick -x`.
