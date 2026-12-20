# Model the domain as much as possible

Make the code speak the language of the business it serves. Someone who knows the domain should recognise its nouns, verbs and rules in the types and function names, and a rule should live in one place that carries its name.

- Use the domain's own words, the same ones the users and the docs use, with one word per concept.
- Give domain concepts their own types in place of bare primitives: an `OrderId` and a `CustomerId` can't be swapped, and `Money` can't be added to a quantity.
- Put a rule with the data it governs, as a function or a method of the domain type, so that it isn't repeated in handlers and views.
- Keep the domain code free of frameworks, databases and transport formats. Translate at the edges, as [boundaries.md](boundaries.md) requires.
- Name operations after what happens in the domain, such as `cancelOrder`, and not after the data change, such as `setStatus`.

Model as much of the domain as the code touches. Only a throwaway script is exempt.
