**Contents**

*   1 [Blocks from BCH or BTC nodes](#Blocks-from-BCH-or-BTC-nodes-wiki-anchor)
*   2 [Replay Protection](#Replay-Protection-wiki-anchor)
*   3 [Out of memory](#Out-of-memory-wiki-anchor)
*   4 [Out of memory on Docker](#Out-of-memory-on-Docker-wiki-anchor)
*   5 [Block Withholding Attacks](#Block-Withholding-Attacks-wiki-anchor)
*   6 [Stuck at block XXXXXX](#Stuck-at-block-XXXXXX-wiki-anchor)
*   7 [Unable to complete Initial Block Download](#NodeKnowledgeBase-IBDUnabletocompleteInitialBlockDownload)
    *   7.1 [Configuration issues](#Configuration-issues-wiki-anchor)
    *   7.2 [Inadequate Network Performance - IBD](#Inadequate-Network-Performance---IBD-wiki-anchor)
    *   7.3 [Docker Issues](#Docker-Issues-wiki-anchor)
    *   7.4 [Insufficient Disk Space](#Insufficient-Disk-Space-wiki-anchor)
    *   7.5 [Insufficient Memory](#Insufficient-Memory-wiki-anchor)
    *   7.6 [Using the -loadblock option to resolve download issues with specific block](#Using-the--loadblock-option-to-resolve-download-issues-with-specific-block-wiki-anchor)
*   8 [Docker scripts for SV node](#Docker-scripts-for-SV-node-wiki-anchor)
*   9 ["Missing" Transactions](#Missing-Transactions-wiki-anchor)
*   10 [Block Errors](#Block-Errors-wiki-anchor)
    *   10.1 [Database errors](#Database-errors-wiki-anchor)
    *   10.2 [Unable to get Hex-Dump of Block](#Unable-to-get-Hex-Dump-of-Block-wiki-anchor)
*   11 [Pruning](#Pruning-wiki-anchor)
*   12 [Data transactions rejected because it exceeds CHECKSIG limit.](#Data-transactions-rejected-because-it-exceeds-CHECKSIG-limit-wiki-anchor)
*   13 [Safe Mode](#Safe-Mode-wiki-anchor)
*   14 [Warnings](#Warnings-wiki-anchor)
*   15 [Minimum Fees](#Minimum-Fees-wiki-anchor)
*   16 [Faucets](#Faucets-wiki-anchor)
*   17 [Bug Bounty for Website](#Bug-Bounty-for-Website-wiki-anchor)
*   18 [Diagnostics](#Diagnostics-wiki-anchor)
    *   18.1 [Mempool (rpc getrawmempool)](#Mempool-rpc-getrawmempool-wiki-anchor)
    *   18.2 [Non-Final Mempool (rpc getrawnonfinalmempool)](#Non-Final-Mempool-rpc-getrawnonfinalmempool-wiki-anchor)

Blocks from BCH or BTC nodes<a id=Blocks-from-BCH-or-BTC-nodes-wiki-anchor></a>
----------------------------

If a node connects to a non-BSV node, it may receive a non-BSV block. That is not desirable but does not cause any fatal issues.  To get information about connected nodes,  type the following at the command line: 

bitcoin-cli getpeerinfo

Processing these blocks may pollute the log file with message that may distract from any real problem. The following 'error' message resulted from processing a BCH block on a BSV node.

`Block 0000000000000000004626ff6e3b936941d341c5932ece4357eeccac44e6d56c at height 556767 violates TTOR order. InvalidChainFound: invalid block=0000000000000000004626ff6e3b936941d341c5932ece4357eeccac44e6d56c height=556767 log2_work=87.722566 date=2018-11-15 18:02:16`

and also

2021-10-22 11:03:54 \[msghand\] ERROR: AcceptBlockHeader: block 0000000000000000004626ff6e3b936941d341c5932ece4357eeccac44e6d56c is marked invalid,  
2021-10-22 11:03:54 \[msghand\] ERROR: invalid header received,

As of 1.0.10, SV nodes will refuse connections to non-BSV nodes. Please see the _banclieanua_ config option.

Prior to 1.0.10, the node can be configured to refuse connections to BCH nodes by adding the following lines to the config file.

banclientua=bitcoin-cash-seeder  
banclientua=bcash  
banclientua=Bitcoin ABC  
banclientua=Bitcoin Cash Node  
banclientua=bch-bu-seeder  
banclientua=[cashnodes.io](http://cashnodes.io)

See also Replay 'Protection' below.

Replay Protection<a id=Replay-Protection-wiki-anchor></a>
-----------------

&gt; We are evaluating options and consulting with Bitcoin SV miners, businesses, and the community on the approach and technical solution for adding Replay Protection to Bitcoin SV. We hope to have a proposal soon and will keep you informed.

Out of memory<a id=Out-of-memory-wiki-anchor></a>
-------------

If a node runs out of memory, the OS will kill the node process. To check if this is the case, check the syslog file for an entry such as that below.

/var/log/syslog:Jan 17 20:08:16 ubuntu kernel: \[95858.667098\] Out of memory: Killed process 3502 (main) total-vm:11606368kB, anon-rss:4790248kB, file-rss:0kB, shmem-rss:0kB, UID:1000 pgtables:12492kB oom\_score\_adj:0

Please note that ZMQ notifications can cause out-of-memory issues if enabled without subscribers.  

Similarly Docker memory limits need to correcly set.

Out of memory on Docker<a id=Out-of-memory-on-Docker-wiki-anchor></a>
-----------------------

Docker Containers may have been configured with a memory limit far below the host system capacity. 16GB for the Docker containers is common but not enough to run a node in the long term as big 4G sized blocks become more common.

Block Withholding Attacks<a id=Block-Withholding-Attacks-wiki-anchor></a>
-------------------------

The BSV blockchain has experienced attacks in the past, however measures are now in place to respond to these attacks. Further information can be found at [http://bitcoinsv.io](http://bitcoinsv.io).

Stuck at block XXXXXX<a id=Stuck-at-block-XXXXXX-wiki-anchor></a>
---------------------

Please see  [[Unable to complete Initial Block Download|Node-Knowledge-Base#NodeKnowledgeBase-IBDUnabletocompleteInitialBlockDownload]] as issues with downloading blocks also manifest themselves in the IBD.

Unable to complete Initial Block Download
-----------------------------------------

See [https://github.com/bitcoin-sv/bitcoin-sv/wiki/Block-download-issues](https://github.com/bitcoin-sv/bitcoin-sv/wiki/Block-download-issues)

Most issues related to stuck blocks and IBD (Initial Block Downloads) are the result of insufficiently powerful system, i.e. not enough available disk space, or configuration issues.

### Configuration issues<a id=Configuration-issues-wiki-anchor></a>

*   Check the excessiveblocksize is up-to date (current recommendation is 10GB = 10000000000). If a block is in excess of the excessiveblocksize, the node will regard the block as invalid and it will not be added to the blockchain.  
    I.e. Blocks arriving over the network larger than the specified size with be rejected and the blockchain will stall. An IBD (Initial Block Download) will not progress passed this block.  
    The following log message is emitted under this condition:  
        **Message:** 'Fatal error servicing streams: Bad header format: Oversized header detected, banning peer=...'  
    Note that this is a generic log entry for oversized messages. 

### Inadequate Network Performance - IBD<a id=Inadequate-Network-Performance---IBD-wiki-anchor></a>

The node (1.0.9 and below) has a hard-coded timeout for block downloads (10 mins). If a block cannot be downloaded in that time, the download times out and fails.   
Version 1.0.10 adds a new parameter **_blockdownloadtimeoutbasepercent_\=&lt;% of 10 minutes&gt; **which allows to extend the downloading time.  
A 4GB block requires both the source server and the network to sustain at least 56MB per second per connection. On rare occasions a new block may not found for 30 minutes or more. In that case, the size of the block will be roughly 3x the size of a standard block. If 4GB blocks become the norm, the source server _and_ network may need to sustain at least 168MB per second per connection. If your system does not meet that requirement, your node may timeout during IBD.

### Docker Issues<a id=Docker-Issues-wiki-anchor></a>

Docker container memory limits have been responsible for slow IBD. If a large block arrives, the limit may be reached and the process killed.

### Insufficient Disk Space<a id=Insufficient-Disk-Space-wiki-anchor></a>

The node (_1.0.10 and below_) uses separate threads to (a) download blocks over the network, and (b) validate the downloaded blocks. On some systems, the thread downloading the blocks may race ahead of validation, and as a result the amount of blocks on disk may exceed any pruning setting.

### Insufficient Memory<a id=Insufficient-Memory-wiki-anchor></a>

The node (1.0.10 and below) can under some circumstances uses up to 3x the amount of memory used by a single incoming block. This behaviour manifests itself as a short-lived memory usage spike.  
If your node crashes and does not produce a core dump (even though configured to do so), check /var/log/syslog to see if the process ran out of memory and was terminated by the OS.

### Using the -loadblock option to resolve download issues with specific block<a id=Using-the--loadblock-option-to-resolve-download-issues-with-specific-block-wiki-anchor></a>

If you have access to another working node and your download fails at a specific block height, it is possible to copy the blkXXXXX.dat file for the specific block across to you local block repository and use the -loadblock configuration option to get the node to load the version of the block stored locally on disk rather than perform a download over the network. Note that you need to ensure that you trust the source of your blkXXXXX.dat files.  See bitcoind help for more information.

Docker scripts for SV node<a id=Docker-scripts-for-SV-node-wiki-anchor></a>
--------------------------

Docker script are available at [https://github.com/bitcoin-sv/docker-sv](https://github.com/bitcoin-sv/docker-sv). Non-standard docker scripts are not supported.  

Note that docker container memory limits have been responsible for slow IBD. If a large block arrives, the limit may be reached and the process killed.

"Missing" Transactions<a id=Missing-Transactions-wiki-anchor></a>
----------------------

If a node is low on memory, the node may evict a transaction from the mempool and replace it with a transaction with higher fees. Eviction means that transaction is lost and must be resubmitted to the node.

Eviction should generate an _zmqpubdiscardedfrommempool_ notification.

If a transaction is evicted and MEMPOOL logging is enabled, a message like the following should be present in the logfile of the node to which the transaction was sent (not always available).

```
    "Removed <ID> txn, rolling minimum fee bumped to <n>"
```

The mempool limits can be adjusted using the maxmempool and maxmempoolsizedisk config options (not recommended)

Block Errors<a id=Block-Errors-wiki-anchor></a>
------------

### Database errors<a id=Database-errors-wiki-anchor></a>

See [https://www.bitpost.app/u/hashrabbit/how-to-fix-block-database-errors-when-running-a-bsv-node-E4UjN97](https://www.bitpost.app/u/hashrabbit/how-to-fix-block-database-errors-when-running-a-bsv-node-E4UjN97)

### Unable to get Hex-Dump of Block<a id=Unable-to-get-Hex-Dump-of-Block-wiki-anchor></a>

RPC-function getblock does not work for some big blocks. The error manifests in wrong content and wrong size of the hex-dump returned.

Workaround is to use the REST interface. See[https://github.com/bitcoin-sv/bitcoin-sv/blob/master/doc/REST-interface.md](https://github.com/bitcoin-sv/bitcoin-sv/blob/master/doc/REST-interface.md)

1.  enable the REST interface with "rest=1" in the config file, or "-rest" on the command line.
2.  use command`wget [http://127.0.0.1:8332/rest/block/00000000000000000f4a8e63b3c8d234e69f02054a1886ebf154aadac296f7f0.bin](http://127.0.0.1:8332/rest/block/00000000000000000f4a8e63b3c8d234e69f02054a1886ebf154aadac296f7f0.bin) > 00000000000000000f4a8e63b3c8d234e69f02054a1886ebf154aadac296f7f0.bin`

The file will contain the binary block.

Pruning<a id=Pruning-wiki-anchor></a>
-------

The first time a node is run, it downloads all the blocks in the BSV blockchain (which starts with the original BTC Genesis block). The Initial Block Download (IBD) can be time consuming and take a number of days, however the process cannot be cut short. Downloading and validating the blocks (which includes validating the transactions in the blocks) is the proof that the blockchain on disk is built up from the Genesis block using PoW, and is an unadulterated copy of the BSV blockchain.

The blocks can be found in the _blocks_ subdirectory of the bitcoin home directory, each file corresponds to one block. E.g. The file BLOCK752827 corresponds to block 752827.

The node storage requirements can be reduced by enabling pruning via the -prune configuration option The node then attempts to keep storage below the specified value (in MB) by only keeping the newest blocks on disk. If pruning is enabled, the _pruneblockchain_ RPC function can also be called to delete specific blocks.

The node (1.0.10 and below) may not obey pruning target during IBD (this is currently by design). 

The following points need to be considered:

*   The node will keep at least 288 blocks no matter what the pruning settings is.
*   Pruning is incompatible with configuration -txindex=1 and -rescan.
*   Reverting -txindex=1 or -rescan will only take effect after restarting the node which in this case will repeat the whole IBD process from scratch.
*   If pruning is enabled, getdata and getblock RPC may fail as they may attempt to access a block that is no longer available.  
    **'ERROR: GetDiskBlockStreamReader(CDiskBlockPos&): OpenBlockFile failed for CBlockDiskPos(nFile=-1, nPos=0)'  
    **This error message is generated when an RPC is attempting to retrieve a pruned block (i.e. not available to the node).
*   pruning is disabled by default.
*   There is no recommended value for -prune. Node operator should assume that blocks may exceed 4GB in size when choosing a value for -prune

The possible settings for pruning are:

\-prune=&lt;n&gt;  
0 = disable pruning blocks,  
1 = allow manual pruning via RPC  
n = automatically prune block files to stay under the specified target size in MB

Data transactions rejected because it exceeds CHECKSIG limit.<a id=Data-transactions-rejected-because-it-exceeds-CHECKSIG-limit-wiki-anchor></a>
-------------------------------------------------------------

Transaction can be used to save arbitrary data to the blockchain; the potentially binary data is placed in the script behing an OP\_RETURN. i.e. the script for a data transaction looks like

OP\_FALSE OP\_RETURN &lt;arbitrary binary data&gt;

This works fine most of the time however during validation of the submitted transaction, the script interpreter checks that the total number of OP\_CHECKSIG, OP\_CHECKSIGVERIFY, OP\_CHECKMULTISIG, OP\_CHECKMULTISIGVERIFY does not exceed the _**maxtxsigopscountspolicy**_ limit. (There is no consensus limit)  
The default value for _**maxtxsigopscountspolicy**_ is INT32\_MAX (over 4 billion) so if a transaction fails the CHECKSIG limit, the _**maxtxsigopscountspolicy**_ has almost certainly been changed. The user should use the getsettings RPC to determine the value for this config option.

If a node has set a particularly low value for _**maxtxsigopscountspolicy**_ and it rejecting a data transaction because of the check, it is possible switch off the counting of CHECKSIG opcodes after the OP\_RETURN by including a OP\_INVALIDOPCODE at the start of the data. i.e. the script for the data transaction would looks like

OP\_FALSE OP\_RETURN OP\_INVALIDOPCODE &lt;arbitrary binary data&gt;

Safe Mode<a id=Safe-Mode-wiki-anchor></a>
---------

If a node believes it has detected a potential attack, the node will enter safe mode, and the wallet RPCs (e.g. getbalance) will be disabled as a protective measure. At this point a miner should stay alert and be prepared for manual intervention. He may be required to invalidate an attackers block for e.g. It is possible but not advisable to disable safe mode at this point. Please consult the [https://bitcionsv.io](https://bitcionsv.io) documentation about safe mode.

Note that invalidating a block via rpc will pull the node out of safe mode.

safe-mode can be disabled (RPC functionality restored) by putting the **_disablesafemode_** configuration setting to 1 and restarting the node. It is recommended that this is NOT done, except in extreme circumstances. If this option is set, the node becomes vulnerable to Withholding Attacks.

In _exceptional_ circumstances it is possible that safe mode may be triggered by the presence of a valid fork (currently needs to be at least 3 blocks long by default). Once this happens, the node will remain in safe-mode until the main branch is considerably longer than the fork (default is 72 blocks). If this case, it is possible to leave safe-mode by invalidating a fork by calling the _**ignoresafemodeforblock**_ RPC however it is may be unclear which branch of the blockchain will 'win' and which branch should be ignored.

  

Warnings<a id=Warnings-wiki-anchor></a>
--------

Warnings in the log file are provided for informational and diagnostic purposes (e.g. needed to help with debugging). They do not necessarily indicate that corrective action needs to be taken.  None of the warnings below require corrective action.  
  

*   _'Failed to open mempool file from disk. Continuing with empty mempool and transaction database'_  
    The mempool could not be synced at startup, typically as a result of improper shutdown (e.g. OOM). In this case the node will start with an empty mempool and request the missing transactions.

*   _'Messages regarding misbehaving peers...'_  
    Banning misbehaving peers is an important part of normal operation. Often, the misbehaving node is a BCH node.

*   _'Found invalid chain at least ~6 blocks longer than our best chain'_  
    Forks emerge naturally as competing blocks from different miners arrive at different nodes at different times. However the network will eventually agree on the best chain,  
    Forks can also arise from 51% attacks which are generally forks (secretly produced without announcing them at first) that are much longer than those arising as a result of normal competition amongst miners.  
    The 'invalid chain' message above indicates that there is a fork where the competing chains differ in length by at least 6 blocks.  
      
    
*   _'The network does not agree...'_  
    Occasionally different nodes will have different best chaintips and these differing blocks will have the same parent block. This is a situation where different chains compete and the consensus mechanism will take care that the longer best chain will prevail.  
      
    
*   _'&lt;n&gt; of last 100 blocks have unexpected version'_  
    The “standard” version of a block header is 02000000 but most miners use ASICBoost which uses extra bytes in the version field as a nonce.

Minimum Fees<a id=Minimum-Fees-wiki-anchor></a>
------------

The minimum fee needed to send a transaction depends on many circumstances and to complicate matters, it is adjusted dynamically. This becomes an issue for a miner when his fees are adjusted upwards due to his node running out of memory. The node will evict transactions and increase the fees automatically to stay afloat in this case. Further consideration points:

*   Both, relay fees and mining fees can be configured separately by each miner individually.
*   Consolidation Transactions and Donation Transactions to miners are free.
*   Different miners may choose different settings that determine what is considered a consolidation factor and what not.

The sender of a transaction may choose to use mAPI to negotiate guaranteed fees.

See [Bitcoin SV’s transaction fee economy: Guidance for miners and application developers](https://bitcoinsv.io/2020/05/18/bitcoin-svs-transaction-fee-economy-guidance-for-miners-and-application-developers/)

Faucets<a id=Faucets-wiki-anchor></a>
-------

Try [https://testnet.satoshisvision.network/](https://testnet.satoshisvision.network/).

Bug Bounty for Website<a id=Bug-Bounty-for-Website-wiki-anchor></a>
----------------------

&gt; The Bitcoin SV Bug Bounty Program only applies to the code for the Bitcoin SV full node implementation.  There is no bug bounty for the website ([bitcoinsv.io](http://bitcoinsv.io/)).   
&gt; 
&gt; We certainly appreciate any found vulnerability on the website being reported to us. But as we use largely off the shelf products for the website and the website is informational in nature (and is not the implementing code for Bitcoin SV), the Bug Bounty Program does not apply to the website.

Diagnostics<a id=Diagnostics-wiki-anchor></a>
-----------

### Mempool (rpc getrawmempool)<a id=Mempool-rpc-getrawmempool-wiki-anchor></a>

getrawmempool answers a list of transaction id's in the mempool. Non final transactions are not in this list.

### Non-Final Mempool (rpc getrawnonfinalmempool)<a id=Non-Final-Mempool-rpc-getrawnonfinalmempool-wiki-anchor></a>

getrawnonfinalmempool answers a list of transaction id's of the non final transactions.
