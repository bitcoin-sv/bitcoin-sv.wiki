
[Testing](#testing)

[Trouble Shooting and Runntime Environment](#troubleshooting-and-runntime-environment)

[Performance General](#performance-general)

[Network Performance](#network-performance)

# Testing

## \-testnet

Use the test chain

## \-regtest

Enter regression test mode, which uses a special chain in which
blockscan be solved instantly. This is intended for regression testing
tools and app development.

## \-stn

Use the Scaling Test Network

# Troubleshooting and Runtime Environment

## <span id="anchor"></span>-?

Print this help message and exit

## <span id="anchor"></span>-version

Print version and exit

## <span id="anchor"></span>-alertnotify=\<cmd\>

Execute command when a relevant alert is received or we see a really
long fork (%s in cmd is replaced by message)

## <span id="anchor"></span>-blocknotify=\<cmd\>

Execute command when the best block changes (%s in cmd is replaced by
block hash)

## <span id="anchor"></span>-assumevalid=\<hex\>

If this block is in the chain assume that it and its ancestors are valid
and potentially skip their script verification (0 to verify all,

default:

000000000000000000e45ad2fbcc5ff3e85f0868dd8f00ad4e92dffabe28f8d2,

testnet:

0000000000327972b8470c11755adf8f4319796bafae01f5a6650490b98a17db)

## <span id="anchor"></span>-loadblock=\<file\>

Imports blocks from external blk000??.dat file on startup

## <span id="anchor"></span>-reindex-chainstate

Rebuild chain state from the currently indexed blocks

## <span id="anchor"></span>-reindex

Rebuild chain state and block index from the blk\*.dat files on disk

## <span id="anchor"></span>-rejectmempoolrequest

Reject every mempool request from non-whitelisted peers (default: 1).
Bitcoind Runntime Environment

## <span id="anchor"></span>-conf=\<file\>

Specify configuration file (default: bitcoin.conf)

## <span id="anchor"></span>-daemon

Run in the background as a daemon and accept commands

## <span id="anchor"></span>-datadir=\<dir\>

Specify data directory

## <span id="anchor"></span>-pid=\<file\>

Specify pid file (default: bitcoind.pid)

## <span id="anchor"></span>-sysperms

Create new files with system default permissions, instead of umask 077
(only effective with disabled wallet functionality)

## \-printtoconsole

Send trace/debug info to console instead of bitcoind.log file

## \-shrinkdebugfile

Shrink bitcoind.log file on client startup (default: 1 when no -debug)

# Performance General

## \-dbcache=\<n\>

Set database cache size in megabytes (4 to 16384, default: 450). The
value may be given in megabytes or with unit (B, KiB, MiB, GiB).

## \-frozentxodbcache=\<n\>

Set cache size for database holding a list of frozen transaction outputs
in bytes (default: 128000)

## \-persistmempool

Whether to save the mempool on shutdown and load on restart (default: 1)

## \-threadsperblock=\<n\>

Set the number of script verification threads used when validating
single block (0 to 64, 0 = auto, default: 0)

## \-scriptvalidatormaxbatchsize=\<n\>

Set size of script verification batch per thread (1 to 255, default:)

## \-maxparallelblocks=\<n\>

Set the number of block that can be validated in parallel across all
nodes. If additional block arrive, validation of an old block is
terminated. (1 to 100, default: 4)

## \-maxparallelblocksperpeer=\<n\>

Set the number of blocks that can be validated in parallel from a single
peer. If peers sends another block, the validation of it is delayed. (1
to maxparallelblocks, default: 3)

## \-preload=\<n\>

If n is set to 1, blockchain state will be preloaded into memory. If n
is 0, no preload will happen. Other values for n are not allowed. The
default value is 0. This option is not supported on Windows operating
systems.

## \-prune=\<n\>

Reduce storage requirements by enabling pruning (deleting) of old
blocks. This allows the pruneblockchain RPC to be called to delete
specific blocks, and enables automatic pruning of old blocks if a target
size in MiB is provided. This mode is incompatible with -txindex and
-rescan. Warning: Reverting this setting requires re-downloading the
entire blockchain. (default: 0 = disable pruning blocks, 1 = allow
manual pruning via RPC,

\>550 = automatically prune block files to stay under the

specified target size in MiB, but still keep the last 288 blocks to
speed up a potential reorg even if this results in the pruning target
being exceeded)Note: Currently achievable prune target is

\~100GB (mainnet). Setting the target size too low will not affect

pruning function, but will not guarantee block files size staying under
the threshold at all times.

## \-maxmerkletreediskspace

Maximum disk size in bytes that can be taken by stored merkle trees.
This size should not be less than default size (default: 184549376
bytes). The value may be given in bytes or with unit (B, kiB, MiB, GiB).

## \-preferredmerkletreefilesize

Preferred size of a single datafile containing merkle trees. When size
is reached, new datafile is created. If preferred size is less than size
of a single merkle tree, it will still be stored, meaning datafile size
can be larger than preferred size. (default: 33554432 bytes). The value
may be given in bytes or with unit (B, kiB, MiB, GiB).

## \-maxmerkletreememcachesize

Maximum merkle trees memory cache size in bytes. For faster responses,
requested merkle trees are stored into a memory cache. (default:
33554432 bytes). The value may be given in bytes or with unit (B, kiB,
MiB, GiB). Debugging/Testing options:

## \-debug=\<category\>

Output debugging information (default: 0, supplying \<category\> is
optional). 

If \<category\> is not supplied or if \<category\> = 1, output all
debugging information.\<category\> can be: mempool, http, bench, zmq,
db, rpc, addrman, selectcoins, reindex, cmpctblock, rand, prune, proxy,
mempoolrej, libevent, coindb, leveldb, txnprop, txnsrc, journal, txnval,
connlife, netconn, netmsg, netmsgverb, netmsgall, net, doublespend,
minerid.

## \-debugexclude=\<category\>

Exclude debugging information for a category. Can be used in conjunction
with -debug=1 to output debug logs for all categories except one or more
specified categories.

## \-help-debug

Show all debugging options (usage: --help -help-debug)

## \-debugp2pthreadstalls

Log P2P requests that stall request processing loop for longer than
specified milliseconds (default: disabled)

## \-logips

Include IP addresses in debug output (default: 0)

## \-logtimestamps

Prepend debug output with timestamp (default: 1)

## Network Performance

## \-<span id="anchor"></span>blockstallingmindownloadspeed=\<n\>

Minimum average download speed (Kbytes/s) we will allow a stalling peer
to fall to during IBD. A value of 0 means stall detection is disabled
(default: 100Kb/s)

Variables:

  - DEFAULT\_MIN\_BLOCK\_STALLING\_RATE = 100

## <span id="anchor-1"></span>-broadcastdelay=\<n\>

Set inventory broadcast delay duration in millisecond(min: 0, max: 50000
milliseconds)

  - MAX\_INV\_BROADCAST\_DELAY = 50 \* 1000
  - DEFAULT\_INV\_BROADCAST\_DELAY = 150

## <span id="anchor-2"></span>-maxconnections=\<n\>

Maintain at most \<n\> connections to peers (default: 125)

Variables:

  - <span id="anchor-3"></span>DEFAULT\_MAX\_PEER\_CONNECTIONS = 125

## <span id="anchor-4"></span>-maxreceivebuffer=\<n\>

Maximum per-connection receive buffer in kilobytes (default: 500000).
The value may be given in kilobytes or with unit (B, kB, MB, GB).

Variables:

  - DEFAULT\_MAXRECEIVEBUFFER = 500 \* 1000

## \-maxsendbuffer=\<n\>

Maximum per-connection send buffer in kilobytes (default: 500000). The
value may be given in kilobytes or with unit (B, kB, MB, GB).

Variables:

  - DEFAULT\_MAXSENDBUFFER = 500 \* 1000;

## \-maxsendbuffermult=\<n\>

Temporary multiplier applied to the -maxsendbuffer size to allow
connections to unblock themselves in the unlikely situation where they
have become paused for both sending and receiving (default: 10, values
\< 1 will be ignored)

Variables:

  - <span id="anchor-5"></span>DEFAULT\_MAXSENDBUFFER\_MULTIPLIER = 10

## <span id="anchor-6"></span>-factormaxsendqueuesbytes=\<n\>

Factor that will be multiplied with excessiveBlockSize to limit the
maximum bytes in all sending queues. If this size is exceeded, no
response to block related P2P messages is sent. (default factor:

Variables:

  - DEFAULT\_FACTOR\_MAX\_SEND\_QUEUES\_BYTES = 4

## <span id="anchor-7"></span>-maxtimeadjustment

Maximum allowed median peer time offset adjustment. Local perspective of
time may be influenced by peers forward or backward by this amount.
(default: 4200 seconds)

Variables:

  - DEFAULT\_MAX\_TIME\_ADJUSTMENT = 70 \* 60

# Other <span id="anchor-8"></span>Connection Options

## \-addnode=\<ip\>

Add a node to connect to and attempt to keep the connection open

## \-bind=\<addr\>

Bind to given address and always listen on it. Use \[host\]:port
notation for IPv6

## \-connect=\<ip\>

Connect only to the specified node(s); -noconnect or -connect=0 alone to
disable automatic connections

## \-discover

Discover own IP addresses (default: 1 when listening and no -externalip
or -proxy)

## \-dns

Allow DNS lookups for -addnode, -seednode and -connect (default: 1)

## \-dnsseed

Query for peer addresses via DNS lookup, if low on addresses (default: 1
unless -connect/-noconnect)

## \-externalip=\<ip\>

Specify your own public address 

## \-forcednsseed

Always query for peer addresses via DNS lookup (default: 1) 

## \-listen

Accept connections from outside (default: 1 if no -proxy or
-connect/-noconnect)

## \-multistreams

Enable the use of multiple streams to our peers (default: 1)

## \-multistreampolicies

List of stream policies to use with our peers in order of preference
(available policies: BlockPriority,Default, default:
BlockPriority,Default)

## \-onlynet=\<net\>

Only connect to nodes in network \<net\> (ipv4 or ipv6)

## \-peerbloomfilters

Support filtering of blocks and transaction with bloom filters (default:

## \-port=\<port\>

Listen for connections on \<port\> (default: 8333 or testnet: 18333)

## \-proxy=\<ip:port\>

Connect through SOCKS5 proxy

## \-proxyrandomize

Randomize credentials for every proxy connection. (default: 1)

## \-seednode=\<ip\>

Connect to a node to retrieve peer addresses, and disconnect

## \-timeout=\<n\>

Specify connection timeout in milliseconds (minimum: 1, default: 5000)

## \-whitebind=\<addr\>

Bind to given address and whitelist peers connecting to it. Use
\[host\]:port notation for IPv6

## \-whitelist=\<IP address or network\>

Whitelist peers connecting from the given IP address (e.g. 1.2.3.4) or
CIDR notated network (e.g. 1.2.3.0/24). Can be specified multiple times.
Whitelisted peers cannot be DoS banned and their transactions are always
relayed, even if they are already in the mempool, useful e.g. for a
gateway

## \-whitelistrelay

Accept relayed transactions received from whitelisted peers even when
not relaying transactions (default: 1)

## \-whitelistforcerelay

Force relay of transactions from whitelisted peers even if they violate
local relay policy (default: 1)

## \-maxuploadtarget=\<n\>

Tries to keep outbound traffic under the given target (in MiB per 24h),
0 = no limit (default: 0). The value may be given in megabytes or with
unit (KiB, MiB, GiB).

# ****
