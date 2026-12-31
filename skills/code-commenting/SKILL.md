---
name: code-commenting
description: Add short, meaningful comments to code without changing how it works. Use whenever the user asks to comment, explain inside the code, document, or improve the readability or maintainability of code, and whenever you write new code in a project that uses this skill.
---

# Code Commenting

Make code easier to understand and maintain, without making it noisy or complicated.

## Rules

1. **Comment every variable.** Say what it stores and why it is needed.
2. **Comment every function.** Say what it does and why it is used.
3. **Keep comments short.** One line is usually enough.
4. **Explain purpose, not syntax.** Communicate intent.
5. **Use simple English.** Any developer should understand it.
6. **Do not change functionality.** Only add or fix comments.
7. **Avoid redundant comments.** Never just repeat the name or the code.

**When rules 1 and 7 seem to clash:** still comment the variable, but add what the name does not tell you (why it exists, its unit, limit or source).

## Steps

1. Read the whole file first, so you understand the intent.
2. Comment every function using the language's standard style (Python docstring, JSDoc, Javadoc). For classes and methods, treat methods as functions.
3. Comment every variable, including constants, class fields and globals. Put the comment above the line, or inline if short. Explain loop variables and parameters in the loop or function comment if a separate line would hurt readability.
4. Fix or remove old comments that are wrong or repeat the code. Keep license headers, TODOs and tool directives (`# noqa`, `// eslint-disable`).
5. Check the diff: only comments and docstrings should differ.

If the purpose of something is unclear, do not guess. Ask the user, or write `TODO: confirm purpose`.
If you notice a bug, report it to the user. Do not fix it unless asked.
For formats without comments (such as JSON), do not add any.

## Good vs bad

```python
# Bad: repeats the code
retries = 3  # Set retries to 3

# Good: explains why
retries = 3  # API often fails briefly, so try again before giving up
```

## Example: Python

Before:

```python
TOP_K = 4

def get_context(store, question):
    docs = store.similarity_search(question, k=TOP_K)
    context = "\n\n".join(d.page_content for d in docs)
    return context
```

After:

```python
# Number of chunks to fetch; more adds context but also noise and cost
TOP_K = 4

def get_context(store, question):
    """Find text related to the question, so the LLM answers from real documents."""
    # Chunks closest in meaning to the question
    docs = store.similarity_search(question, k=TOP_K)
    # One block of text to place in the prompt; blank lines keep chunks separate
    context = "\n\n".join(d.page_content for d in docs)
    return context
```

## Example: JavaScript

Before:

```javascript
const DELAY = 300;

function debounce(fn) {
  let timer;
  return (...args) => {
    clearTimeout(timer);
    timer = setTimeout(() => fn(...args), DELAY);
  };
}
```

After:

```javascript
// Wait in ms after the last call, long enough for the user to stop typing
const DELAY = 300;

/** Runs `fn` only after calls stop, to avoid repeated work. */
function debounce(fn) {
  // Pending run, kept so a newer call can cancel it
  let timer;
  // Wrapper that restarts the wait on every call
  return (...args) => {
    clearTimeout(timer);
    timer = setTimeout(() => fn(...args), DELAY);
  };
}
```

## Final check

- Every function and variable is explained.
- Comments are short, simple and match the code.
- No comment only repeats the code.
- No code was changed, renamed or reformatted.