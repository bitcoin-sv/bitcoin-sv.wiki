
## \-server

Accept command line and JSON-RPC commands

## \-rest

Accept public REST requests (default: 0) 

## \-rpcbind=\<addr\>

Bind to given address to listen for JSON-RPC connections. Use
\[host\]:port notation for IPv6. This option can be specified multiple
times (default: bind to all interfaces)

## \-rpccookiefile=\<loc\>

Location of the auth cookie (default: data dir)

## \-rpcuser=\<user\>

Username for JSON-RPC connections

## \-rpcpassword=\<pw\>

Password for JSON-RPC connections

## \-rpcauth=\<userpw\>

Username and hashed password for JSON-RPC connections. The field

## \<userpw\> comes in the format: \<USERNAME\>:\<SALT\>$\<HASH\>. A

canonical python script is included in share/rpcuser. The client then
connects normally using the
rpcuser=\<USERNAME\>/rpcpassword=\<PASSWORD\> pair of arguments. This
option can be specified multiple times

## \-rpcport=\<port\>

Listen for JSON-RPC connections on \<port\> (default: 8332 or testnet:

## \-rpcallowip=\<ip\>

Allow JSON-RPC connections from specified source. Valid for \<ip\> are a
single IP (e.g. 1.2.3.4), a network/netmask (e.g. 1.2.3.4/255.255.255.0)
or a network/CIDR (e.g. 1.2.3.4/24). This option can be specified
multiple times

## \-magicbytes=\<hexcode\>

Allow users to split the test net by changing the magicbytes. This
option only work on a network different than mainnet. Default : 0f0f0f0f

## \-rpcthreads=\<n\>

Set the number of threads to service RPC calls (default: 4)

## \-rpccorsdomain=value

Domain from which to accept cross origin requests (browser enforced)

## \-rpcwebhookclientnumthreads=\<n\>

Number of threads available for submitting HTTP requests to webhook
endpoints. (default: 2, maximum: 16)

#
