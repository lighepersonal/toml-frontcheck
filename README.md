# toml-frontcheck

Validate required TOML front matter fields in Markdown files.

Requires Python 3.11 or newer. Clone this repository and run the CLI from its root.

## Example

**`post.md`**

```text
+++
title = "A note"
+++

Hello.
```

```sh
cd examples
python3 ../cli.py post.md --require title --require date
```

```text
post.md: missing date
```

The first line must be +++, with another +++ line ending the front matter. Requirements refer to top-level keys. Body text is never parsed. Exit 1 means a document is missing front matter or requested fields.

## Tests

```sh
python3 -m unittest -v
```

MIT license.
