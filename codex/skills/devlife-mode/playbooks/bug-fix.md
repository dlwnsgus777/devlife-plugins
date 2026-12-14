### Bug fix

When: something behaves wrong.

1. Reproduce it. Write the steps and the observed result. When it does not reproduce, stop and report what was tried.
2. Find the cause in code, logs, or data. Name the file and line, or the log line. A guess is not a cause.
3. Write a test that fails for that cause. When the cause cannot be put in a test (configuration, an external system), say why and use the reproduction from step 1 as the check.
4. Fix the cause, not the symptom. Change only what the cause needs.
5. Run the reproduction from step 1 again, and the test. Both must pass.
6. Give the after-work briefing with `briefing`.

Reply: how to reproduce, the cause with its evidence, the fix, and the check.
