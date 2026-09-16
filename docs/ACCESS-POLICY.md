# Access Policy — hummbl-io

## Rule

`hummbl-dev` is the only account in the `hummbl-io` organization. It holds the
organization **owner** role, and that role is the only access grant in the org.

- No repository collaborators.
- No teams.
- No outside collaborators.
- No pending invitations.

## Why

1. **Cost.** The organization is on the Team plan with one paid seat. Every
   member, outside collaborator, or pending invitation can consume a seat.
2. **Conflicting roles.** An organization owner already has admin on every
   repository. Adding `hummbl-dev` as a repository admin as well creates a
   duplicate grant, and GitHub warns about conflicting roles.
3. **Single audit surface.** With one account and one role, access review is
   a single check instead of a per-repository audit.

Agent identity is recorded in commit committer fields and signing keys, not
in GitHub accounts or teams.

## CODEOWNERS

Where a repository has a CODEOWNERS file, it names only `@hummbl-dev`:

```
* @hummbl-dev
```

Do not reference other users or teams. GitHub ignores owners who lack write
access, so any other entry is dead configuration.

Do not enable "Require review from Code Owners" in branch protection or
rulesets. Every pull request is authored by `hummbl-dev`, and GitHub does not
let authors approve their own pull requests, so that setting would block
all merges.

New repositories created from `.repo-template` inherit a compliant
`.github/CODEOWNERS`.

## Changing this policy

Adding any account, team, or collaborator requires an explicit operator
decision and a change to this file in the same pull request.
