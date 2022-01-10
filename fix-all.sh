#!/bin/bash

# fix the urls
for f in *.md
do
    ./fix-urls.py $f
done

# fix the sidebar
./fix-sidebar.sh
rm *.bak

