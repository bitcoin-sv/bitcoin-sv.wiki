#!/bin/bash

echo Alphabetical Index of Configuration Options > Node-Configuration-Index.md

# fix the urls
for f in *.md
do
    ./fix-urls.py $f Node-Configuration-Index.md
done

# fix the sidebar
./fix-sidebar.sh
rm *.bak

cat Node-Configuration-Index.md | sort > tmp.md
mv tmp.md   Node-Configuration-Index.md 

echo "*   [[Node-Configuration-Index|Node-Configuration-Index]]" > tmp.md
cat Node-Configuration.md >> tmp.md
mv tmp.md Node-Configuration.md



