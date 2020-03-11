Welcome to the Bitcoin SV Node implementation wiki!

This wiki is used to share and publish additional information about the node software that is not yet available in the either the repository itself or the https://bitcoinsv.io website.

Note that this repository only covers the node software. For information about the Bitcoin SV specification and protocols, please see https://wiki.bitcoinsv.io/.

# Known Issues
* [[GLIBC version 2.18 or 2.25 not found]]

# Planned Changes

Here is an incomplete list of functional changes to the node software that are planned. 

## Short Term
* fixes for the "safe mode" issue
* static compilation of GLIBC to prevent GLIBC linking errors
* increase the default maxscriptsize parameter

## Long Term
* remove support for Tor
* remove the wallet
* remove support for bloom filtering in the network protocol

