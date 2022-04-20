#!/usr/bin/env python3
# Copyright (c) 2022 Bitcoin Association
# Distributed under the Open BSV software license, see the accompanying file LICENSE.

import re
import fileinput
import sys

filename = sys.argv[1]
filelink = re.sub("-","",filename)  # confluence file links
filelink = re.sub(".md$","",filelink)

lowername = re.sub(".md$","",filename)
lowername = lowername.lower()

targets = {}

with fileinput.FileInput(filename, inplace = True, backup ='.bak') as f:
 
    skipping_code_block = False
    for line in f:

        line = re.sub(r"\n", "", line)

        #
        #skip formulas and lines that alreay contain an anchor
        #

        if line.startswith(r'```'):
            if skipping_code_block:
                skipping_code_block = False
            else:
                skipping_code_block = True

        if skipping_code_block:
            print(line)
            continue

        if r'`' in line or r'-wiki-anchor' in line:
            print(line)
            continue

        #
        # replace greater than less than
        #

        line = re.sub(r'[<]', '&lt;',line)
        line = re.sub(r'[>]', '&gt;',line)

        #
        #add anchor to target
        #

        line_stripped = re.sub(r'^[#]*[ ]*', '', line)
        line_stripped = re.sub(r'[ ]*$', '', line_stripped)
        if line_stripped in targets:
            line = line + r'<a id=' + targets[line_stripped] + r'></a>'



        #
        # replace '+' with '-' in file names
        #

        while True:
            line2 = re.sub(
                r"(/display/BSV/[^)]+)[+]",
                r"\1-",
                line
                )
            if line2 == line:
                break;
            line = line2

        #
        # replace relative or confluence url with github url
        #
        line = re.sub(
            r"[\[]([^]]+)[\]][(].*[/]display/BSV/([^)]+)[)]",
            r"[[\1|\2]]",
            line
            )

        # replace confluence header links with github header links to fix the TOC
        toc_entry = re.search( r"[\[]([^]]+)[\]][(][#]"+ filelink + r"-(.+)[)]", line)
        if toc_entry:
            g = toc_entry.groups()
            s = g[0]
            t = re.sub(' ','',s)
            tt = re.sub(r'\\', '', t)
            #sys.stderr.write('\n')
            #sys.stderr.write("s:" + s + '\n')
            #sys.stderr.write("t:" + t + '\n')
            #sys.stderr.write("g:" + g[1] + '\n')
            # if this is something like [foo bar](#page-foo-bar)
            # then convert it to [foo bar](#foo-bar)
            if tt == g[1]:
                #sys.stderr.write("s:" + s +  '\n')
                t = re.sub(' ','-',s)
                #sys.stderr.write("s:" + s +  '\n')
                #sys.stderr.write("t:" + t +  '\n')
                #t = re.sub(r'=.*','', t)
                #s = re.sub(r'=.*','',s)
                t = re.sub(r'[^0-9^a-z^A-Z^-]','',t)
                t = re.sub('^-','',t)
                t = t + '-wiki-anchor'
                #sys.stderr.write("t:" + t +  '\n')
                tmp_line = line
                line = re.sub( r"[\[][^]]+[\]][(][#][^-]*-.*[)]", " [{}](#{})".format(s,t), tmp_line)
                indexline = re.sub( r"[\[][^]]+[\]][(][#][^-]*-.*[)]", " [[{}|{}#{}]]".format(s,lowername,t), tmp_line)

                #sys.stderr.write("line:" + line + '\n')
                targets[s] = t

        print(line)

