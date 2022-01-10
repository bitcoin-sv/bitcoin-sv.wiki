#!/usr/bin/env python3
# Copyright (c) 2020 Bitcoin Association
# Distributed under the Open BSV software license, see the accompanying file LICENSE.

import re
import fileinput
import sys

filename = sys.argv[1]
filelink = re.sub("-","",filename)  # confluence file links
filelink = re.sub(".md$","",filelink)
#sys.stderr.write("filelink:" + filelink + '\n')

with fileinput.FileInput(filename, inplace = True, backup ='.bak') as f:
  
    for line in f:

        #sys.stderr.write(line)
        line = re.sub(r"\n", "", line)

        # replace '+' with '-' in file names
        while True:
            line2 = re.sub(
                r"(/display/BSV/[^)]+)[+]",
                r"\1-",
                line
                )
            if line2 == line:
                break;
            line = line2

        # replace relative or confluence url with github url
        line = re.sub(
            r"[\[]([^]]+)[\]][(].*[/]display/BSV/([^)]+)[)]",
            r"[[\1|\2]]",
            line
            )

        # remove
        # replace confluence header links with github header links to fix the TOC
        toc_entry = re.search( r"[\[]([^]]+)[\]][(][#]"+ filelink + "-(.+)[)]", line)
        if toc_entry:
            g = toc_entry.groups()
            s = g[0]
            t = re.sub(' ','',s)
            #sys.stderr.write('\n')
            #sys.stderr.write("s:" + s + '\n')
            #sys.stderr.write("t:" + t + '\n')
            # if this is something like [foo bar](#page-foobar)
            # then convert it to [foo bar](#foo-bar)
            if t == g[1]:
                #sys.stderr.write("s:" + s +  '\n')
                t = re.sub(' ','-',s)
                #sys.stderr.write("s:" + s +  '\n')
                #sys.stderr.write("t:" + t +  '\n')
                t = re.sub('[^0-9^a-z^A-Z^-]','',t)
                #sys.stderr.write("t:" + t +  '\n')
                line = re.sub( r"[\[][^]]+[\]][(][#][^-]*-.*[)]", " [{}](#{})".format(s,t), line)
                #sys.stderr.write("line:" + line + '\n')

        print (line)

