#!/bin/bash
set -eo pipefail

# Use Python script to convert the original CEDICT file to shortened format
python preprocess.py $1

# Format the converted file into dictd format
dictfmt -f \
-u https://www.mdbg.net/chinese/dictionary?page=cc-cedict \
-s cc-cedict \
--utf8 \
--allchars \
--headword-separator %%% \
--without-headword \
cc-cedict < cc-cedict-converted.txt

# Compress the dict file using dictzip
dictzip cc-cedict.dict