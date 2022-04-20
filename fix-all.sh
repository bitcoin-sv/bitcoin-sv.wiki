#!/bin/bash

# fix the url formats
for f in *.md
do
    ./fix-urls.py $f
done

# fix home
./fix-home.py
./fix-node-configuration.py

# fix the sidebar
./fix-sidebar.sh
rm *.bak

# fix alphabetical index of options
 ./fix-index.py  \
	Fee-Options.md \
	Mempool-Options.md \
	Other-Configuration-Options.md \
	Connection-Options.md \
	Double-Spend-Detection.md \
	Other-Configuration-Options.md \
	Relaying-Options.md \
	Wallet.md \
	Consensus-Limits.md \
	RPC.md \
	ZMQ-Options.md \
	MinerID-Options.md 




