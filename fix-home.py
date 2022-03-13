#!/usr/bin/env python3
# Copyright (c) 2022 Bitcoin Association
# Distributed under the Open BSV software license, see the accompanying file LICENSE.

import re
import fileinput
import sys

home = []
homefile = "Home.md"

with open(homefile,'r') as f:

    for line in f:
        if "[[Alphabetical List of Options" in line:
            continue

        home.append(line)

        # if its the Node Configuration link, then insert another
        # link to the index that we have created automatically
        if re.search(r'^(\s*[*]\s*[\[][\[])', line): 
            if "Node-Configuration" in line:
                link = "        *   [[Alphabetical List of Options|Parameter-Index]]  \n"
                home.append(link)

with open(homefile, 'w') as f:
    for line in home:
        f.write(line) 



