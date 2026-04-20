# CC-CEDICT DICTD Converter

A script for converting the CC-CEDICT [v2](https://cc-cedict.org/wiki/syntax_v2) text dictionary into a `dictd` archive.

It parses CC-CEDICT entries, generates an intermediate `cc-cedict-converted.txt`, and then uses `dictfmt` and `dictzip` to create a dictd-compatible archive.

## Requirements

- Python 3
- pypinyin>=0.55.0
- dictfmt
- dictzip

## Usage

1. Download the original CC-CEDICT source file from:
   https://cc-cedict.org/editor/editor.php?handler=Download

2. Generate the dictionary files:

```bash
./convert.sh <input-cc-cedict-file>
```

3. The script produces:

- `cc-cedict-converted.txt`
- `cc-cedict.index`
- `cc-cedict.dict`
- `cc-cedict.dict.dz`

4. Install the generated files, for example:

```bash
sudo cp cc-cedict.index cc-cedict.dict.dz /usr/share/dictd/
```

5. Add the database entry to `/etc/dict/dictd.conf`:

```conf
database cc-cedict {
    data /usr/share/dictd/cc-cedict.dict.dz
    index /usr/share/dictd/cc-cedict.index
}
```