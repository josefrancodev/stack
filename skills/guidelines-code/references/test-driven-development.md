# Drive the code with meaningful tests

Write the test before the code, and make it a test of behaviour that someone would notice. An agent works in a loop: it changes the code, runs the tests and reads what failed. The tests are the only signal in that loop, so a test that passes while the feature is broken, or fails when only the structure changed, sends the next round the wrong way.

## The cycle

1. Write one test for the next piece of behaviour, in the terms of the request: what goes in, and what a user or a caller sees come out.
2. Run it and see it fail, for the reason you expect. A test that passes before the code exists tests nothing.
3. Write the least code that makes it pass.
4. Tidy the code with the tests green, then take the next piece of behaviour.

## Which test to write

Prefer the test that exercises the most real code for the behaviour, and still runs in every round of the loop. That is usually an integration test or a component test, and not a unit test of one function or class.

- Enter where a real caller enters: the endpoint, the command, the public function of the module, or the rendered component.
- Assert on what comes out: the response, the stored record, the text on the screen. Don't assert on which internal functions were called.
- Keep the real collaborators inside the system, including the database where it can run locally or in memory. Replace only what the tests can't own: other companies' services, the clock, randomness and the network.
- Write a unit test where the logic has many cases and no collaborators, such as a parser, a price calculation or a state machine. A table of inputs and outputs is the cheapest test there.

```text
Avoid:  mock the repository, the mailer and the clock, then assert that
        OrderService.cancel called repository.save once
Prefer: POST /orders/42/cancel against the app with a test database, then
        assert the response is 200, the order reads as cancelled and
        one refund is queued
```

The first test passes when the route is missing, the query is wrong or the status is never stored. It fails when `save` is renamed.

## What makes a test useful in the loop

- **It fails only when the behaviour breaks.** A refactor that keeps the behaviour keeps the test green, so a red test always means something to fix.
- **Its failure says what is wrong.** Name the test after the behaviour, and assert on values that show the difference, so that the output alone is enough to act on.
- **It is quick and repeatable.** A test that takes minutes or fails at random gets skipped. Give each test its own data, and don't depend on the order of the tests.
- **It covers the failure cases** that the request implies: the invalid input, the missing record, the user without permission.

## Gotchas

- **Don't make a test pass by weakening it.** If a test is wrong, say so and say why. Don't loosen the assertion or delete the test.
- **Don't test what the types already rule out,** as [impossible-states.md](impossible-states.md) describes.
- **Follow the project's test setup.** Use its runner, its helpers and its layout. If it has no way to run an integration test, write the closest test it allows, and report the gap. Don't add a test framework unasked.
- **Code with no tests around it** still gets a test for the behaviour you add or change. Don't write tests for the rest unasked.
