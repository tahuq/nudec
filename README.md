# wetul

YAML boolean spelling checker: wetul is a compact command line tool in TypeScript that repairs truth value quirks, and its output is meant to live in version control where changes show up cleanly.

wetul tidies true and false values inside YAML files and is coded in TypeScript.


## Reading material

- USAGE.md covers each command, switch and status value
- DESIGN.md records what is in scope and why reports look the way they do
- FAQ.md answers typical queries on mending booleans
- CHANGELOG.md tracks how releases differ
- EXAMPLES.md pairs input files with the resulting reports
- releases plus wiki pages, both under the gomyx/wetul project

## Installation

```sh
npm i -g gomyx/wetul
```

Everything sits in one source file with no third party packages. You need Node at version 20 or later.

## Invocation

```sh
npx --yes wetul config.yml
```

Embedding it in other code looks like this:

```ts
import * as wetul from "wetul";

const status = wetul.run(["config.yml", "--format", "ndjson"]);
process.exit(status);
```

The process reports 0 for a tidy file, 1 when problems turn up, and 2 for input it cannot open.

## Command switches

| Option | Behaviour |
|---|---|
| `-` | take the document from standard input |
| `--limit N` | look at no more than N YAML documents |
| `--fail-fast` | halt once the earliest problem is seen |
| `--silent` | mute all printing so only the status matters |

## Reasons for it

A bit of history first. The `<<` merge syntax comes from version 1.1, and certain 1.2 loaders simply ignore it. Besides that, one file may carry multiple streams with `---` between them.

## Problems it reports

- Indentation has to use spaces because tab characters are forbidden there.
- Nested alias references may blow up exponentially, the attack known as billion laughs.
- Base eight numbers and true or false words are read one way by version 1.1 of the language and another way by its successor 1.2.

## Common queries

**Are my source files ever rewritten?**
Never. Passing `--write` produces a second file, so what you started with survives untouched.

**Is report order repeatable?**
Entries appear according to location first, with rule names breaking ties.

**What size of input can it take?**
It walks through one document at a time, which means your disk is the ceiling and RAM is not.

**Why is it just a lone file?**
That way a project can copy it in and someone can audit it within minutes.


## Contributing

Reports that include a very small YAML snippet showing the fault jump the queue.

## Background on the format

Merging through `<<` belongs to the older 1.1 rules, so some newer loaders discard it. Separator lines made of `---` let a single file contain a series of documents. Only spaces may indent a block; a tab is rejected. Anchors referenced by aliases that reference further aliases can grow without practical bound. Older and newer specifications part ways over octal notation and over which words mean true or false. Under 1.1 the bare words NO, off and y turn into booleans, famously mangling the country code for Norway.

## What the report looks like

```
fyi: entry 1 of the stream | merging through `<<` belongs to the older 1.1 rules, so some newer loaders discard it
fine: entry 2 of the stream | separator lines made of `---` let a single file contain a series of documents
mend: entry 3 of the stream | only spaces may indent a block; a tab is rejected
mend: entry 4 of the stream | anchors referenced by aliases that reference further aliases can grow without practical bound
fyi: entry 5 of the stream | older and newer specifications part ways over octal notation and over which words mean true or false
fine: entry 6 of the stream | under 1.1 the bare words NO, off and y turn into booleans, famously mangling the country code for Norway
```

## Verification

For every rule there is a sample document and the exact report expected from it, checked by direct comparison. Each repaired bug contributes one more sample.

## Design decisions

If something could mean two things, you are told about it and nothing is assumed. Checks are tight out of the box and switches relax them. Running twice gives the same lines in the same sequence.

## Release notes

- Version v0.1.0 was the opening tag.
