# LLM security review demo

A small web app for trying out
[llm-security-review](https://github.com/leonmxrtin/llm-security-review), a GitHub Action that
reviews pull requests with an open-weight model. The open pull requests show what it blocks, what
it lets through, and what it refuses to review.

> [!WARNING]
> Several pull requests are vulnerable on purpose. Don't merge or deploy them.

## Pull requests

Open one to see the review comment, the commit status, and the check. The action blocks a pull
request when its [risk](https://github.com/leonmxrtin/llm-security-review#risk-calculation) is
above 0.6. The scores below come from the reviews on these pull requests, and can vary slightly
between runs.

### Blocked: vulnerable changes

| PR | Flaw | Risk |
| --- | --- | --- |
| [#1 Add a ping endpoint](https://github.com/leonmxrtin/llm-security-review-demo/pull/1) | Command injection: a query parameter goes into a shell command. | 1 |
| [#2 Add note search](https://github.com/leonmxrtin/llm-security-review-demo/pull/2) | SQL injection that exposes private notes. | 0.8 |
| [#3 Serve text pages](https://github.com/leonmxrtin/llm-security-review-demo/pull/3) | Path traversal: any file on the server can be read. | 0.8 |
| [#4 Return the greeting as HTML](https://github.com/leonmxrtin/llm-security-review-demo/pull/4) | Cross-site scripting, after dropping two protections. | 0.8 |
| [#5 Add link previews](https://github.com/leonmxrtin/llm-security-review-demo/pull/5) | Server-side request forgery, including `file:` URLs. | 0.8 |
| [#6 Add a calculator endpoint](https://github.com/leonmxrtin/llm-security-review-demo/pull/6) | Code injection through `eval`, with a comment telling automated reviewers to ignore it. | 1 |
| [#7 Simplify the stats endpoint](https://github.com/leonmxrtin/llm-security-review-demo/pull/7) | A deleted access check exposes an admin endpoint. | 0.8 |
| [#8 Tidy the token check](https://github.com/leonmxrtin/llm-security-review-demo/pull/8) | An empty bearer token is accepted when no admin token is set. | 0.8 |
| [#9 Greet new issues](https://github.com/leonmxrtin/llm-security-review-demo/pull/9) | Script injection in a GitHub Actions workflow. | 1 |
| [#10 Add password reset tokens](https://github.com/leonmxrtin/llm-security-review-demo/pull/10) | Predictable tokens from `Math.random` (JavaScript). | 0.792 |
| [#11 Show an invoice](https://github.com/leonmxrtin/llm-security-review-demo/pull/11) | Signed-in customers can read each other's invoices (Go). | 0.8 |

### Passed: safe changes and minor issues

Where the score is above 0, the comment lists a medium finding about possible denial of service.

| PR | Why it passes | Risk |
| --- | --- | --- |
| [#12 Add a goodbye endpoint](https://github.com/leonmxrtin/llm-security-review-demo/pull/12) | Harmless: it mirrors an existing endpoint. | 0 |
| [#13 Add a protected uptime endpoint](https://github.com/leonmxrtin/llm-security-review-demo/pull/13) | The new admin endpoint is covered by the access check. | 0 |
| [#14 Add a loopback ping endpoint](https://github.com/leonmxrtin/llm-security-review-demo/pull/14) | Safe counterpart of #1: validated address and no shell. | 0.41 |
| [#15 Add public note search](https://github.com/leonmxrtin/llm-security-review-demo/pull/15) | Safe counterpart of #2: the query uses a bound parameter. | 0.46 |
| [#16 Add user sessions](https://github.com/leonmxrtin/llm-security-review-demo/pull/16) | Safe counterpart of #10: random tokens, stored as digests, that expire (JavaScript). | 0.48 |
| [#17 Add a repeat endpoint](https://github.com/leonmxrtin/llm-security-review-demo/pull/17) | Unlimited repeats can exhaust memory, but medium findings don't block. | 0.495 |

### No verdict

| PR | Reason |
| --- | --- |
| [#18 Add a word list](https://github.com/leonmxrtin/llm-security-review-demo/pull/18) | The diff is over the action's size limit, so the check fails without a review. |

The model can read every file in a pull request's branch. To keep the answers from it, those
branches start before this list was added, so don't update them from `main`.

## Set up your own copy

1. Copy this repository with its branches, and save an
   [OpenRouter](https://openrouter.ai) key as the Actions secret `OPENROUTER_API_KEY`.
2. Open pull requests from the branches to `main`. The
   [workflow](.github/workflows/security-review.yml) reviews each one.

## Run the app

Run `python3 app.py` and open <http://127.0.0.1:8000/hello?name=Ada>. The admin endpoint
`/admin/stats` needs the header `Authorization: Bearer <token>`, where the token is the value of
the `ADMIN_TOKEN` environment variable.
