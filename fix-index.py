#!/usr/bin/env python3
# Copyright (c) 2022 Bitcoin Association
# Distributed under the Open BSV software license, see the accompanying file LICENSE.

import re
import sys
import os

indexfilename = "Parameter-Index.md"
try:
    os.remove(indexfilename)
except OSError:
    pass

indexlines = {}
titles = []

for inputfilename in sys.argv:

    filelink = re.sub("-","",inputfilename)  # confluence file links
    filelink = re.sub(".md$","",filelink)
    filelink = filelink.lower()
    
    with open(inputfilename, 'r') as f:
        for line in f:
            if r'[\-' in line:
                indexline = re.search(r'^[^[]*[\[][\\]-(.*?)[]][(]#(.*?)[)]',line)
                if indexline and indexline.groups() and len(indexline.groups()) > 1:
                    g = indexline.groups()
                    title = g[0]
                    target = g[1]
                    indexlines[title] = r'[[\-' + title + '|' + filelink + '#' + target + ']]'
                    titles.append(title)
           
if titles:
    titles.sort()
    with open(indexfilename, 'w') as f:
        f.write("Alphabetical Index of Configuration Options  \n\n")
        for title in titles:
            target = indexlines[title]
            f.write(target + '  \n')

