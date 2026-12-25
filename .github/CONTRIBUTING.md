# Contributing

Bug reports, ideas and small fixes are welcome.

## Before you share anything

Never put real passwords, keys, domain names, hosts or other private details in an issue, a pull request or a skill. Use made-up names such as `example.com` and documentation addresses such as `203.0.113.10`.

## Suggest a change

1. For anything larger than a small fix, open an issue first so we can agree on it.
2. Fork the repository and make the change in a new branch.
3. Keep each skill short and in the same shape: the pinned tool line, how to get the tool, the steps, `## Rules` and `## How to report`.
4. Run the checks:

   ```
   python tests/check_skills.py --online
   ```

5. Open a pull request that says what changed and why.

## Keep it safe

- Every step that changes, publishes or goes live must say the agent asks first.
- A skill must never tell an agent to download or run code without the person's OK, or to print a secret.
- Pin each tool to a release tag, never to a branch.
