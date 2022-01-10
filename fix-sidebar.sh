#!/bin/bash

# put Home into the sidebar too
echo '[[Home|Home]]' > _Sidebar.md
# Only copy TOC lines into the sidebar
cat Home.md | grep -E "^\s*[*]\s*[[][[]" >> _Sidebar.md
