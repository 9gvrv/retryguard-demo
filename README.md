# Could a retry charge a customer twice?

This repository demonstrates [RetryGuard](https://github.com/9gvrv/retryguard)
on a fictional payment flow. Follow the commits in [the demo pull request](https://github.com/9gvrv/retryguard-demo/pull/1)
to compare an unbounded retry, a three-attempt limit, and a single retry owner.

If a payment succeeds but the response gets lost, the processor needs the
same idempotency key on every retry. A fresh key can look like a new charge.

## Reproduce a check

With Chainguard Checks enabled, copy [the pinned Check](.chainguard/ci.yaml)
to `.chainguard/ci.yaml`. To inspect a commit locally, check it out and run:

```sh
uvx --from 'git+https://github.com/9gvrv/retryguard@5f2f1fe0bf1b4ab968a1c32c848c3643c7a9c110' retryguard scan .
```

The Python files are static examples. Do not run them. The scanner reads
source without installing the application's dependencies or calling a payment API.
The fix covers retries within one invocation. Production systems should also
persist the key across worker restarts and repeated order submissions.
