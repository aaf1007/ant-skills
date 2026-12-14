# Engineering taste

## Function design

- Prefer descriptive function and parameter names with explicit parameter and return types so readers can understand the contract from the signature.
- Prefer named arguments when positional values would be hard to interpret, especially adjacent booleans. In TypeScript, use an options object so the call site explains each choice.

## Shared logic

- Extract shared logic when both uses implement the same rule and should change together. Keep similar code separate when the rules can evolve independently.
