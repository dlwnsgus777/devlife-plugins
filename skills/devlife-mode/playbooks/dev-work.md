### Dev work

When: adding or changing behavior, two or more steps.

1. Plan. Use `plan-creator`. When the user skips the plan, give the before-work briefing with `briefing` and wait for a yes.
2. Run to the end once the plan is approved. Stop only for items the plan marks "ask first" and for irreversible actions: a push to a shared branch, a deploy, a data deletion, a message to other people.
3. Before saying done, run `verify`.
4. Finish what the user asked for — commit, PR (`pr`), or merge — and go no further than that last step.
5. Give the after-work briefing with `briefing`.

Reply: the after-work briefing.
