*   1 [Testing](#Testing-wiki-anchor)
    *   1.1 [\-testnet](#testnet-wiki-anchor)
    *   1.2 [\-regtest](#regtest-wiki-anchor)
    *   1.3 [\-stn](#stn-wiki-anchor)
*   2 [Troubleshooting and Runtime Environment](#Troubleshooting-and-Runtime-Environment-wiki-anchor)
    *   2.1 [\-?](#-wiki-anchor)
    *   2.2 [\-version](#version-wiki-anchor)
    *   2.3 [\-alertnotify=&lt;cmd&gt;](#alertnotifyltcmdgt-wiki-anchor)
    *   2.4 [\-blocknotify=&lt;cmd&gt;](#blocknotifyltcmdgt-wiki-anchor)
    *   2.5 [\-assumevalid=&lt;hex&gt;](#assumevalidlthexgt-wiki-anchor)
    *   2.6 [\-loadblock=&lt;file&gt;](#loadblockltfilegt-wiki-anchor)
    *   2.7 [\-reindex-chainstate](#reindex-chainstate-wiki-anchor)
    *   2.8 [\-reindex](#reindex-wiki-anchor)
    *   2.9 [\-rejectmempoolrequest](#rejectmempoolrequest-wiki-anchor)
    *   2.10 [\-conf=&lt;file&gt;](#confltfilegt-wiki-anchor)
    *   2.11 [\-daemon](#daemon-wiki-anchor)
    *   2.12 [\-datadir=&lt;dir&gt;](#datadirltdirgt-wiki-anchor)
    *   2.13 [\-pid=&lt;file&gt;](#pidltfilegt-wiki-anchor)
    *   2.14 [\-sysperms](#sysperms-wiki-anchor)
    *   2.15 [\-printtoconsole](#printtoconsole-wiki-anchor)
    *   2.16 [\-shrinkdebugfile](#shrinkdebugfile-wiki-anchor)
*   3 [Performance General](#Performance-General-wiki-anchor)
    *   3.1 [\-dbcache=&lt;n&gt;](#dbcacheltngt-wiki-anchor)
    *   3.2 [\-frozentxodbcache=&lt;n&gt;](#frozentxodbcacheltngt-wiki-anchor)
    *   3.3 [\-persistmempool](#persistmempool-wiki-anchor)
    *   3.4 [\-threadsperblock=&lt;n&gt;](#threadsperblockltngt-wiki-anchor)
    *   3.5 [\-scriptvalidatormaxbatchsize=&lt;n&gt;](#scriptvalidatormaxbatchsizeltngt-wiki-anchor)
    *   3.6 [\-maxparallelblocks=&lt;n&gt;](#maxparallelblocksltngt-wiki-anchor)
    *   3.7 [\-maxparallelblocksperpeer=&lt;n&gt;](#maxparallelblocksperpeerltngt-wiki-anchor)
    *   3.8 [\-preload=&lt;n&gt;](#preloadltngt-wiki-anchor)
    *   3.9 [\-prune=&lt;n&gt;](#pruneltngt-wiki-anchor)
    *   3.10 [\-maxmerkletreediskspace](#maxmerkletreediskspace-wiki-anchor)
    *   3.11 [\-preferredmerkletreefilesize](#preferredmerkletreefilesize-wiki-anchor)
    *   3.12 [\-maxmerkletreememcachesize](#maxmerkletreememcachesize-wiki-anchor)
    *   3.13 [\-debug=&lt;category&gt;](#debugltcategorygt-wiki-anchor)
    *   3.14 [\-debugexclude=&lt;category&gt;](#debugexcludeltcategorygt-wiki-anchor)
    *   3.15 [\-help-debug](#help-debug-wiki-anchor)
    *   3.16 [\-debugp2pthreadstalls](#debugp2pthreadstalls-wiki-anchor)
    *   3.17 [\-logips](#logips-wiki-anchor)
    *   3.18 [\-logtimestamps](#logtimestamps-wiki-anchor)
    *   3.19 [Network Performance](#Network-Performance-wiki-anchor)
    *   3.20 [\-blockstallingmindownloadspeed=&lt;n&gt;](#blockstallingmindownloadspeedltngt-wiki-anchor)
    *   3.21 [\-broadcastdelay=&lt;n&gt;](#broadcastdelayltngt-wiki-anchor)
    *   3.22 [\-maxconnections=&lt;n&gt;](#maxconnectionsltngt-wiki-anchor)
    *   3.23 [\-maxreceivebuffer=&lt;n&gt;](#maxreceivebufferltngt-wiki-anchor)
    *   3.24 [\-maxsendbuffer=&lt;n&gt;](#maxsendbufferltngt-wiki-anchor)
    *   3.25 [\-maxsendbuffermult=&lt;n&gt;](#maxsendbuffermultltngt-wiki-anchor)
    *   3.26 [\-factormaxsendqueuesbytes=&lt;n&gt;](#factormaxsendqueuesbytesltngt-wiki-anchor)
    *   3.27 [\-maxtimeadjustment](#maxtimeadjustment-wiki-anchor)
*   4 [Other Connection Options](#Other-Connection-Options-wiki-anchor)
    *   4.1 [\-addnode=&lt;ip&gt;](#addnodeltipgt-wiki-anchor)
    *   4.2 [\-bind=&lt;addr&gt;](#bindltaddrgt-wiki-anchor)
    *   4.3 [\-connect=&lt;ip&gt;](#connectltipgt-wiki-anchor)
    *   4.4 [\-discover](#discover-wiki-anchor)
    *   4.5 [\-dns](#dns-wiki-anchor)
    *   4.6 [\-dnsseed](#dnsseed-wiki-anchor)
    *   4.7 [\-externalip=&lt;ip&gt;](#externalipltipgt-wiki-anchor)
    *   4.8 [\-forcednsseed](#forcednsseed-wiki-anchor)
    *   4.9 [\-listen](#listen-wiki-anchor)
    *   4.10 [\-multistreams](#multistreams-wiki-anchor)
    *   4.11 [\-multistreampolicies](#multistreampolicies-wiki-anchor)
    *   4.12 [\-onlynet=&lt;net&gt;](#onlynetltnetgt-wiki-anchor)
    *   4.13 [\-peerbloomfilters](#peerbloomfilters-wiki-anchor)
    *   4.14 [\-port=&lt;port&gt;](#portltportgt-wiki-anchor)
    *   4.15 [\-proxy=&lt;ip:port&gt;](#proxyltipportgt-wiki-anchor)
    *   4.16 [\-proxyrandomize](#proxyrandomize-wiki-anchor)
    *   4.17 [\-seednode=&lt;ip&gt;](#seednodeltipgt-wiki-anchor)
    *   4.18 [\-timeout=&lt;n&gt;](#timeoutltngt-wiki-anchor)
    *   4.19 [\-whitebind=&lt;addr&gt;](#whitebindltaddrgt-wiki-anchor)
    *   4.20 [\-whitelist=&lt;IP address or network&gt;](#whitelistltIP-address-or-networkgt-wiki-anchor)
    *   4.21 [\-whitelistrelay](#whitelistrelay-wiki-anchor)
    *   4.22 [\-whitelistforcerelay](#whitelistforcerelay-wiki-anchor)
    *   4.23 [\-maxuploadtarget=&lt;n&gt;](#maxuploadtargetltngt-wiki-anchor)
*   5 [Other Policies](#Other-Policies-wiki-anchor)
    *   5.1 [\-txindex](#txindex-wiki-anchor)
    *   5.2 [\-invalidateblock=&lt;hash&gt;](#invalidateblocklthashgt-wiki-anchor)

Testing<a id=Testing-wiki-anchor></a>
=======

\-testnet<a id=testnet-wiki-anchor></a>
---------

Use the test chain

\-regtest<a id=regtest-wiki-anchor></a>
---------

Enter regression test mode, which uses a special chain in which blockscan be solved instantly. This is intended for regression testing tools and app development.

\-stn<a id=stn-wiki-anchor></a>
-----

Use the Scaling Test Network

Troubleshooting and Runtime Environment<a id=Troubleshooting-and-Runtime-Environment-wiki-anchor></a>
=======================================

\-?<a id=-wiki-anchor></a>
---

Print this help message and exit

\-version<a id=version-wiki-anchor></a>
---------

Print version and exit

\-alertnotify=&lt;cmd&gt;<a id=alertnotifyltcmdgt-wiki-anchor></a>
-------------------

Execute command when a relevant alert is received or we see a really long fork (%s in cmd is replaced by message)

\-blocknotify=&lt;cmd&gt;<a id=blocknotifyltcmdgt-wiki-anchor></a>
-------------------

Execute command when the best block changes (%s in cmd is replaced by block hash)

\-assumevalid=&lt;hex&gt;<a id=assumevalidlthexgt-wiki-anchor></a>
-------------------

If this block is in the chain assume that it and its ancestors are valid and potentially skip their script verification (0 to verify all,  
default:  
000000000000000000e45ad2fbcc5ff3e85f0868dd8f00ad4e92dffabe28f8d2,  
testnet:  
0000000000327972b8470c11755adf8f4319796bafae01f5a6650490b98a17db)

\-loadblock=&lt;file&gt;<a id=loadblockltfilegt-wiki-anchor></a>
------------------

Imports blocks from external blk000??.dat file on startup

\-reindex-chainstate<a id=reindex-chainstate-wiki-anchor></a>
--------------------

Rebuild chain state from the currently indexed blocks

\-reindex<a id=reindex-wiki-anchor></a>
---------

Rebuild chain state and block index from the blk\*.dat files on disk

\-rejectmempoolrequest<a id=rejectmempoolrequest-wiki-anchor></a>
----------------------

Reject every mempool request from non-whitelisted peers (default: 1). Bitcoind Runntime Environment

\-conf=&lt;file&gt;<a id=confltfilegt-wiki-anchor></a>
-------------

Specify configuration file (default: bitcoin.conf)

\-daemon<a id=daemon-wiki-anchor></a>
--------

Run in the background as a daemon and accept commands

\-datadir=&lt;dir&gt;<a id=datadirltdirgt-wiki-anchor></a>
---------------

Specify data directory

\-pid=&lt;file&gt;<a id=pidltfilegt-wiki-anchor></a>
------------

Specify pid file (default: bitcoind.pid)

\-sysperms<a id=sysperms-wiki-anchor></a>
----------

Create new files with system default permissions, instead of umask 077 (only effective with disabled wallet functionality)

\-printtoconsole<a id=printtoconsole-wiki-anchor></a>
----------------

Send trace/debug info to console instead of bitcoind.log file

\-shrinkdebugfile<a id=shrinkdebugfile-wiki-anchor></a>
-----------------

Shrink bitcoind.log file on client startup (default: 1 when no -debug)

Performance General<a id=Performance-General-wiki-anchor></a>
===================

\-dbcache=&lt;n&gt;<a id=dbcacheltngt-wiki-anchor></a>
-------------

Set database cache size in megabytes (4 to 16384, default: 450). The value may be given in megabytes or with unit (B, KiB, MiB, GiB).

\-frozentxodbcache=&lt;n&gt;<a id=frozentxodbcacheltngt-wiki-anchor></a>
----------------------

Set cache size for database holding a list of frozen transaction outputs in bytes (default: 128000)

\-persistmempool<a id=persistmempool-wiki-anchor></a>
----------------

Whether to save the mempool on shutdown and load on restart (default: 1)

\-threadsperblock=&lt;n&gt;<a id=threadsperblockltngt-wiki-anchor></a>
---------------------

Set the number of script verification threads used when validating single block (0 to 64, 0 = auto, default: 0)

\-scriptvalidatormaxbatchsize=&lt;n&gt;<a id=scriptvalidatormaxbatchsizeltngt-wiki-anchor></a>
---------------------------------

Set size of script verification batch per thread (1 to 255, default![(smile)](/s/a2kwc5/8703/1helpav/_/images/icons/emoticons/smile.svg)

\-maxparallelblocks=&lt;n&gt;<a id=maxparallelblocksltngt-wiki-anchor></a>
-----------------------

Set the number of block that can be validated in parallel across all nodes. If additional block arrive, validation of an old block is terminated. (1 to 100, default: 4)

\-maxparallelblocksperpeer=&lt;n&gt;<a id=maxparallelblocksperpeerltngt-wiki-anchor></a>
------------------------------

Set the number of blocks that can be validated in parallel from a single peer. If peers sends another block, the validation of it is delayed. (1 to maxparallelblocks, default: 3)

\-preload=&lt;n&gt;<a id=preloadltngt-wiki-anchor></a>
-------------

If n is set to 1, blockchain state will be preloaded into memory. If n is 0, no preload will happen. Other values for n are not allowed. The default value is 0. This option is not supported on Windows operating systems.

\-prune=&lt;n&gt;<a id=pruneltngt-wiki-anchor></a>
-----------

Reduce storage requirements by enabling pruning (deleting) of old blocks. This allows the pruneblockchain RPC to be called to delete specific blocks, and enables automatic pruning of old blocks if a target size in MiB is provided. This mode is incompatible with -txindex and -rescan. Warning: Reverting this setting requires re-downloading the entire blockchain. (default: 0 = disable pruning blocks, 1 = allow manual pruning via RPC,  
\&gt;550 = automatically prune block files to stay under the  
specified target size in MiB, but still keep the last 288 blocks to speed up a potential reorg even if this results in the pruning target being exceeded)Note: Currently achievable prune target is  
~100GB (mainnet). Setting the target size too low will not affect  
pruning function, but will not guarantee block files size staying under the threshold at all times.

\-maxmerkletreediskspace<a id=maxmerkletreediskspace-wiki-anchor></a>
------------------------

Maximum disk size in bytes that can be taken by stored merkle trees. This size should not be less than default size (default: 184549376 bytes). The value may be given in bytes or with unit (B, kiB, MiB, GiB).

\-preferredmerkletreefilesize<a id=preferredmerkletreefilesize-wiki-anchor></a>
-----------------------------

Preferred size of a single datafile containing merkle trees. When size is reached, new datafile is created. If preferred size is less than size of a single merkle tree, it will still be stored, meaning datafile size can be larger than preferred size. (default: 33554432 bytes). The value may be given in bytes or with unit (B, kiB, MiB, GiB).

\-maxmerkletreememcachesize<a id=maxmerkletreememcachesize-wiki-anchor></a>
---------------------------

Maximum merkle trees memory cache size in bytes. For faster responses, requested merkle trees are stored into a memory cache. (default: 33554432 bytes). The value may be given in bytes or with unit (B, kiB, MiB, GiB). Debugging/Testing options:

\-debug=&lt;category&gt;<a id=debugltcategorygt-wiki-anchor></a>
------------------

Output debugging information (default: 0, supplying &lt;category&gt; is optional).  
If &lt;category&gt; is not supplied or if &lt;category&gt; = 1, output all debugging information.&lt;category&gt; can be: mempool, http, bench, zmq, db, rpc, addrman, selectcoins, reindex, cmpctblock, rand, prune, proxy, mempoolrej, libevent, coindb, leveldb, txnprop, txnsrc, journal, txnval, connlife, netconn, netmsg, netmsgverb, netmsgall, net, doublespend, minerid.

\-debugexclude=&lt;category&gt;<a id=debugexcludeltcategorygt-wiki-anchor></a>
-------------------------

Exclude debugging information for a category. Can be used in conjunction with -debug=1 to output debug logs for all categories except one or more specified categories.

\-help-debug<a id=help-debug-wiki-anchor></a>
------------

Show all debugging options (usage: --help -help-debug)

\-debugp2pthreadstalls<a id=debugp2pthreadstalls-wiki-anchor></a>
----------------------

Log P2P requests that stall request processing loop for longer than specified milliseconds (default: disabled)

\-logips<a id=logips-wiki-anchor></a>
--------

Include IP addresses in debug output (default: 0)

\-logtimestamps<a id=logtimestamps-wiki-anchor></a>
---------------

Prepend debug output with timestamp (default: 1)

Network Performance<a id=Network-Performance-wiki-anchor></a>
-------------------

\-blockstallingmindownloadspeed=&lt;n&gt;<a id=blockstallingmindownloadspeedltngt-wiki-anchor></a>
-----------------------------------

Minimum average download speed (Kbytes/s) we will allow a stalling peer to fall to during IBD. A value of 0 means stall detection is disabled (default: 100Kb/s)  
Variables:

*   DEFAULT\_MIN\_BLOCK\_STALLING\_RATE = 100

\-broadcastdelay=&lt;n&gt;<a id=broadcastdelayltngt-wiki-anchor></a>
--------------------

Set inventory broadcast delay duration in millisecond(min: 0, max: 50000 milliseconds)

*   MAX\_INV\_BROADCAST\_DELAY = 50 \* 1000
*   DEFAULT\_INV\_BROADCAST\_DELAY = 150

\-maxconnections=&lt;n&gt;<a id=maxconnectionsltngt-wiki-anchor></a>
--------------------

Maintain at most &lt;n&gt; connections to peers (default: 125)  
Variables:

*   DEFAULT\_MAX\_PEER\_CONNECTIONS = 125

\-maxreceivebuffer=&lt;n&gt;<a id=maxreceivebufferltngt-wiki-anchor></a>
----------------------

Maximum per-connection receive buffer in kilobytes (default: 500000). The value may be given in kilobytes or with unit (B, kB, MB, GB).  
Variables:

*   DEFAULT\_MAXRECEIVEBUFFER = 500 \* 1000

\-maxsendbuffer=&lt;n&gt;<a id=maxsendbufferltngt-wiki-anchor></a>
-------------------

Maximum per-connection send buffer in kilobytes (default: 500000). The value may be given in kilobytes or with unit (B, kB, MB, GB).  
Variables:

*   DEFAULT\_MAXSENDBUFFER = 500 \* 1000;

\-maxsendbuffermult=&lt;n&gt;<a id=maxsendbuffermultltngt-wiki-anchor></a>
-----------------------

Temporary multiplier applied to the -maxsendbuffer size to allow connections to unblock themselves in the unlikely situation where they have become paused for both sending and receiving (default: 10, values &lt; 1 will be ignored)  
Variables:

*   DEFAULT\_MAXSENDBUFFER\_MULTIPLIER = 10

\-factormaxsendqueuesbytes=&lt;n&gt;<a id=factormaxsendqueuesbytesltngt-wiki-anchor></a>
------------------------------

Factor that will be multiplied with excessiveBlockSize to limit the maximum bytes in all sending queues. If this size is exceeded, no response to block related P2P messages is sent. (default factor:  
Variables:

*   DEFAULT\_FACTOR\_MAX\_SEND\_QUEUES\_BYTES = 4

\-maxtimeadjustment<a id=maxtimeadjustment-wiki-anchor></a>
-------------------

Maximum allowed median peer time offset adjustment. Local perspective of time may be influenced by peers forward or backward by this amount. (default: 4200 seconds)  
Variables:

*   DEFAULT\_MAX\_TIME\_ADJUSTMENT = 70 \* 60

Other Connection Options<a id=Other-Connection-Options-wiki-anchor></a>
========================

\-addnode=&lt;ip&gt;<a id=addnodeltipgt-wiki-anchor></a>
--------------

Add a node to connect to and attempt to keep the connection open

\-bind=&lt;addr&gt;<a id=bindltaddrgt-wiki-anchor></a>
-------------

  

Bind to given address and always listen on it. Use \[host\]:port notation for IPv6

  

\-connect=&lt;ip&gt;<a id=connectltipgt-wiki-anchor></a>
--------------

Connect only to the specified node(s); -noconnect or -connect=0 alone to disable automatic connections

\-discover<a id=discover-wiki-anchor></a>
----------

Discover own IP addresses (default: 1 when listening and no -externalip or -proxy)

\-dns<a id=dns-wiki-anchor></a>
-----

Allow DNS lookups for -addnode, -seednode and -connect (default: 1)

\-dnsseed<a id=dnsseed-wiki-anchor></a>
---------

Query for peer addresses via DNS lookup, if low on addresses (default: 1 unless -connect/-noconnect)

\-externalip=&lt;ip&gt;<a id=externalipltipgt-wiki-anchor></a>
-----------------

Specify your own public address

\-forcednsseed<a id=forcednsseed-wiki-anchor></a>
--------------

Always query for peer addresses via DNS lookup (default: 1)

\-listen<a id=listen-wiki-anchor></a>
--------

Accept connections from outside (default: 1 if no -proxy or -connect/-noconnect)

\-multistreams<a id=multistreams-wiki-anchor></a>
--------------

Enable the use of multiple streams to our peers (default: 1)

\-multistreampolicies<a id=multistreampolicies-wiki-anchor></a>
---------------------

List of stream policies to use with our peers in order of preference (available policies: BlockPriority,Default, default: BlockPriority,Default)

\-onlynet=&lt;net&gt;<a id=onlynetltnetgt-wiki-anchor></a>
---------------

Only connect to nodes in network &lt;net&gt; (ipv4 or ipv6)

\-peerbloomfilters<a id=peerbloomfilters-wiki-anchor></a>
------------------

Support filtering of blocks and transaction with bloom filters (default:

\-port=&lt;port&gt;<a id=portltportgt-wiki-anchor></a>
-------------

Listen for connections on &lt;port&gt; (default: 8333 or testnet: 18333)

\-proxy=&lt;ip:port&gt;<a id=proxyltipportgt-wiki-anchor></a>
-----------------

Connect through SOCKS5 proxy

\-proxyrandomize<a id=proxyrandomize-wiki-anchor></a>
----------------

Randomize credentials for every proxy connection. (default: 1)

\-seednode=&lt;ip&gt;<a id=seednodeltipgt-wiki-anchor></a>
---------------

Connect to a node to retrieve peer addresses, and disconnect

\-timeout=&lt;n&gt;<a id=timeoutltngt-wiki-anchor></a>
-------------

Specify connection timeout in milliseconds (minimum: 1, default: 5000)

\-whitebind=&lt;addr&gt;<a id=whitebindltaddrgt-wiki-anchor></a>
------------------

  

Bind to given address and whitelist peers connecting to it. Use \[host\]:port notation for IPv6

  

\-whitelist=&lt;IP address or network&gt;<a id=whitelistltIP-address-or-networkgt-wiki-anchor></a>
-----------------------------------

Whitelist peers connecting from the given IP address (e.g. 1.2.3.4) or CIDR notated network (e.g. 1.2.3.0/24). Can be specified multiple times. Whitelisted peers cannot be DoS banned and their transactions are always relayed, even if they are already in the mempool, useful e.g. for a gateway

\-whitelistrelay<a id=whitelistrelay-wiki-anchor></a>
----------------

Accept relayed transactions received from whitelisted peers even when not relaying transactions (default: 1)

\-whitelistforcerelay<a id=whitelistforcerelay-wiki-anchor></a>
---------------------

Force relay of transactions from whitelisted peers even if they violate local relay policy (default: 1)

\-maxuploadtarget=&lt;n&gt;<a id=maxuploadtargetltngt-wiki-anchor></a>
---------------------

Tries to keep outbound traffic under the given target (in MiB per 24h), 0 = no limit (default: 0). The value may be given in megabytes or with unit (KiB, MiB, GiB).

Other Policies<a id=Other-Policies-wiki-anchor></a>
==============

\-txindex<a id=txindex-wiki-anchor></a>
---------

Maintain a full transaction index, used by the getrawtransaction rpc call (default: 0) This feature is also useful for servicing block explorers.

\-invalidateblock=&lt;hash&gt;<a id=invalidateblocklthashgt-wiki-anchor></a>
------------------------

Permanently marks an existing block as invalid as if it violated a consensus rule (same as InvalidateBlock RPC function). If specified block header was not received yet, the header will be ignored when it is received from a peer. This option can be specified multiple times.
