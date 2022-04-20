#!/usr/bin/env python3
# Copyright (c) 2022 Bitcoin Association
# Distributed under the Open BSV software license, see the accompanying file LICENSE.

import re
import fileinput
import sys

lines = []
conffile = "Node-Configuration.md"

with open(conffile,'r') as f:
    link = "*   [[Alphabetical List of Options|Parameter-Index]]  \n"
    lines.append(link)

    for line in f:
        if "[[Alphabetical List of Options" in line:
            exit (0) 
        lines.append(line)


with open(conffile, 'w') as f:
    for line in lines:
        f.write(line) 



