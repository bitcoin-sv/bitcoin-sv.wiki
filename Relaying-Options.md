*   1 [\-datacarrier](#datacarrier-wiki-anchor)
*   2 [\-datacarriersize](#datacarriersize-wiki-anchor)
*   3 [\-maxstackmemoryusageconsensus](#maxstackmemoryusageconsensus-wiki-anchor)
*   4 [\-maxstackmemoryusagepolicy](#maxstackmemoryusagepolicy-wiki-anchor)
*   5 [\-maxstdtxvalidationduration=&lt;n&gt;](#maxstdtxvalidationdurationltngt-wiki-anchor)
*   6 [\-maxnonstdtxvalidationduration=&lt;n&gt;](#maxnonstdtxvalidationdurationltngt-wiki-anchor)
*   7 [\-maxtxchainvalidationbudget=&lt;n&gt;](#maxtxchainvalidationbudgetltngt-wiki-anchor)
*   8 [\-validationclockcpu](#validationclockcpu-wiki-anchor)
*   9 [\-blockassembler=&lt;type&gt;](#blockassemblerlttypegt-wiki-anchor)
*   10 [\-jbamaxtxnbatch=&lt;max batch size&gt;](#jbamaxtxnbatchltmax-batch-sizegt-wiki-anchor)
*   11 [\-invalidcsinterval=&lt;n&gt;](#invalidcsintervalltngt-wiki-anchor)
*   12 [\-invalidcsfreq=&lt;n&gt;](#invalidcsfreqltngt-wiki-anchor)
*   13 [\-blockreconstructionextratxn=&lt;n&gt;](#blockreconstructionextratxnltngt-wiki-anchor)
*   14 [\-maxorphantxsize=&lt;n&gt;](#maxorphantxsizeltngt-wiki-anchor)
*   15 [\-maxorphansinbatchpercent=&lt;n&gt;](#maxorphansinbatchpercentltngt-wiki-anchor)
*   16 [\-maxinputspertransactionoutoffirstlayerorphan=&lt;n&gt;](#maxinputspertransactionoutoffirstlayerorphanltngt-wiki-anchor)
*   17 [\-numstdtxvalidationthreads=&lt;n&gt;](#numstdtxvalidationthreadsltngt-wiki-anchor)
*   18 [\-numnonstdtxvalidationthreads=&lt;n&gt;](#numnonstdtxvalidationthreadsltngt-wiki-anchor)
*   19 [\-maxstdtxnsperthreadratio=&lt;n&gt;](#maxstdtxnsperthreadratioltngt-wiki-anchor)
*   20 [\-maxnonstdtxnsperthreadratio=&lt;n&gt;](#maxnonstdtxnsperthreadratioltngt-wiki-anchor)
*   21 [\-txnvalidationasynchrunfreq=&lt;n&gt;](#txnvalidationasynchrunfreqltngt-wiki-anchor)
*   22 [\-txnvalidationschedulestrategy=&lt;strategy&gt;](#txnvalidationschedulestrategyltstrategygt-wiki-anchor)
*   23 [\-maxtxnvalidatorasynctasksrunduration=&lt;n&gt;](#maxtxnvalidatorasynctasksrundurationltngt-wiki-anchor)
*   24 [\-maxcoinsviewcachesize=&lt;n&gt;](#maxcoinsviewcachesizeltngt-wiki-anchor)
*   25 [\-maxcoinsprovidercachesize=&lt;n&gt;](#maxcoinsprovidercachesizeltngt-wiki-anchor)
*   26 [\-maxcoinsdbfiles=&lt;n&gt;](#maxcoinsdbfilesltngt-wiki-anchor)
*   27 [\-txnvalidationqueuesmaxmemory=&lt;n&gt;](#txnvalidationqueuesmaxmemoryltngt-wiki-anchor)
*   28 [\-maxgenesisgracefulperiod=&lt;n&gt;](#maxgenesisgracefulperiodltngt-wiki-anchor)
*   29 [\-invalidtxsink=&lt;sink&gt;](#invalidtxsinkltsinkgt-wiki-anchor)
*   30 [\-invalidtxfilemaxdiskusage=&lt;n&gt;](#invalidtxfilemaxdiskusageltngt-wiki-anchor)
*   31 [\-invalidtxfileevictionpolicy=&lt;policy&gt;](#invalidtxfileevictionpolicyltpolicygt-wiki-anchor)
*   32 [\-invalidtxzmqmaxmessagesize=&lt;n&gt;](#invalidtxzmqmaxmessagesizeltngt-wiki-anchor)
*   33 [\-maxprotocolrecvpayloadlength=&lt;n&gt;](#maxprotocolrecvpayloadlengthltngt-wiki-anchor)
*   34 [\-recvinvqueuefactor=&lt;n&gt;](#recvinvqueuefactorltngt-wiki-anchor)
*   35[\-maxprotocolrecvpayloadlength=&lt;n&gt;](#RelayingOptions--maxprotocolrecvpayloadlength=&lt;n&gt;.1)
*   36 [\-softconsensusfreezeduration](#softconsensusfreezeduration-wiki-anchor)
*   37 [\-disablesafemode](#disablesafemode-wiki-anchor)
*   38 [\-safemodewebhookurl=&lt;url&gt;](#safemodewebhookurllturlgt-wiki-anchor)
*   39 [\-safemodeminblockdifference=&lt;n&gt;](#safemodeminblockdifferenceltngt-wiki-anchor)
*   40 [\-safemodemaxforkdistance=&lt;n&gt;](#safemodemaxforkdistanceltngt-wiki-anchor)
*   41 [\-safemodeminforklength=&lt;n&gt;](#safemodeminforklengthltngt-wiki-anchor)

\-datacarrier<a id=datacarrier-wiki-anchor></a>
-------------

Relay and mine data carrier transactions (default: 1)

\-datacarriersize<a id=datacarriersize-wiki-anchor></a>
-----------------

Maximum size of data in data carrier transactions we relay and mine (default: 4294967295). The value may be given in bytes or with unit (B, kB, MB, GB).

\-maxstackmemoryusageconsensus<a id=maxstackmemoryusageconsensus-wiki-anchor></a>
------------------------------

Set maximum stack memory usage in bytes used for script verification we're willing to accept from any source (0 = unlimited) after Genesis is activated (consensus level). This is a required parameter. The value may be given in bytes or with unit (B, kB, MB, GB).

\-maxstackmemoryusagepolicy<a id=maxstackmemoryusagepolicy-wiki-anchor></a>
---------------------------

Set maximum stack memory usage used for script verification we're willing to relay/mine in a single transaction (default: 100 MB, 0 = unlimited) after Genesis is activated (policy level). The value may be given in bytes or with unit (B, kB, MB, GB). Must be less or equal to -maxstackmemoryusageconsensus.

\-maxstdtxvalidationduration=&lt;n&gt;<a id=maxstdtxvalidationdurationltngt-wiki-anchor></a>
--------------------------------

Set the single standard transaction validation duration threshold in milliseconds after which the standard transaction validation will terminate with error and the transaction is not accepted to mempool (min 1ms, default: 3ms)

\-maxnonstdtxvalidationduration=&lt;n&gt;<a id=maxnonstdtxvalidationdurationltngt-wiki-anchor></a>
-----------------------------------

Set the single non-standard transaction validation duration threshold in milliseconds after which the non-standard transaction validation will terminate with error and the transaction is not accepted to mempool (min 10ms, default: 1000ms)

\-maxtxchainvalidationbudget=&lt;n&gt;<a id=maxtxchainvalidationbudgetltngt-wiki-anchor></a>
--------------------------------

Set the upper limit of unused validation time to add to the next transaction validated in the chain (min 0ms, default: 50ms)

\-validationclockcpu<a id=validationclockcpu-wiki-anchor></a>
--------------------

Use CPU time instead of wall clock time for validation duration measurement (default: 1)

\-blockassembler=&lt;type&gt;<a id=blockassemblerlttypegt-wiki-anchor></a>
-----------------------

Set the type of block assembler to use for mining. Supported options are JOURNALING. (default: JOURNALING)

\-jbamaxtxnbatch=&lt;max batch size&gt;<a id=jbamaxtxnbatchltmax-batch-sizegt-wiki-anchor></a>
---------------------------------

Set the maximum number of transactions processed in a batch by the journaling block assembler (default: 20000) RPC client/server options:

\-invalidcsinterval=&lt;n&gt;<a id=invalidcsintervalltngt-wiki-anchor></a>
-----------------------

Set the time limit on the reception of invalid message checksums from a single node in milliseconds (default: 500ms)

\-invalidcsfreq=&lt;n&gt;<a id=invalidcsfreqltngt-wiki-anchor></a>
-------------------

Set the limit on the number of invalid checksums received over a given time period from a single node (default: 100) Orphan txns config :

\-blockreconstructionextratxn=&lt;n&gt;<a id=blockreconstructionextratxnltngt-wiki-anchor></a>
---------------------------------

Extra transactions to keep in memory for compact block reconstructions (default: 100)

\-maxorphantxsize=&lt;n&gt;<a id=maxorphantxsizeltngt-wiki-anchor></a>
---------------------

Keep at most &lt;n&gt; MB of unconnectable transactions in memory (default: 1000 MB). The value may be given in megabytes or with unit (B,kB, MB, GB).

\-maxorphansinbatchpercent=&lt;n&gt;<a id=maxorphansinbatchpercentltngt-wiki-anchor></a>
------------------------------

Maximal number of orphans scheduled for re-validation as percentage of max batch size. (1 to 100, default:60)

\-maxinputspertransactionoutoffirstlayerorphan=&lt;n&gt;<a id=maxinputspertransactionoutoffirstlayerorphanltngt-wiki-anchor></a>
--------------------------------------------------

Maximal number of inputs of a non-first-layer transaction that can be scheduled for re-validation. (default:5) TxnValidator options:

\-numstdtxvalidationthreads=&lt;n&gt;<a id=numstdtxvalidationthreadsltngt-wiki-anchor></a>
-------------------------------

Set the number of 'High' priority threads used to validate standard txns (dynamically calculated default: 6)

\-numnonstdtxvalidationthreads=&lt;n&gt;<a id=numnonstdtxvalidationthreadsltngt-wiki-anchor></a>
----------------------------------

Set the number of 'Low' priority threads used to validate non-standard txns (dynamically calculated default: 2)

\-maxstdtxnsperthreadratio=&lt;n&gt;<a id=maxstdtxnsperthreadratioltngt-wiki-anchor></a>
------------------------------

Set the max ratio for a number of standard txns per 'High' priority thread (default: 1000)

\-maxnonstdtxnsperthreadratio=&lt;n&gt;<a id=maxnonstdtxnsperthreadratioltngt-wiki-anchor></a>
---------------------------------

Set the max ratio for a number of non-standard txns per 'Low' priority thread (default: 1000)

\-txnvalidationasynchrunfreq=&lt;n&gt;<a id=txnvalidationasynchrunfreqltngt-wiki-anchor></a>
--------------------------------

Set run frequency in asynchronous mode (default: 10ms)

\-txnvalidationschedulestrategy=&lt;strategy&gt;<a id=txnvalidationschedulestrategyltstrategygt-wiki-anchor></a>
------------------------------------------

Set task scheduling strategy to use in parallel transaction validation.Available strategies: CHAIN\_DETECTOR (legacy), TOPO\_SORT (default)

\-maxtxnvalidatorasynctasksrunduration=&lt;n&gt;<a id=maxtxnvalidatorasynctasksrundurationltngt-wiki-anchor></a>
------------------------------------------

Set the maximum validation duration for async tasks in a single run (default: 10000ms)

\-maxcoinsviewcachesize=&lt;n&gt;<a id=maxcoinsviewcachesizeltngt-wiki-anchor></a>
---------------------------

Set the maximum cumulative size of accepted transaction inputs inside coins cache (default: unlimited -&gt; 0). The value may be given in bytes or with unit (B, kB, MB, GB).

\-maxcoinsprovidercachesize=&lt;n&gt;<a id=maxcoinsprovidercachesizeltngt-wiki-anchor></a>
-------------------------------

Set soft maximum limit of cached coin tip buffer size (default: 1 GB, minimum: 1 MB). The value may be given in bytes or with unit (B,kB, MB, GB).

\-maxcoinsdbfiles=&lt;n&gt;<a id=maxcoinsdbfilesltngt-wiki-anchor></a>
---------------------

Set maximum number of files used by coins leveldb (default: 64).

\-txnvalidationqueuesmaxmemory=&lt;n&gt;<a id=txnvalidationqueuesmaxmemoryltngt-wiki-anchor></a>
----------------------------------

Set the maximum memory usage for the transaction queues in MB (default: 2048). The value may be given in megabytes or with unit (B, kB,MB, GB).

\-maxgenesisgracefulperiod=&lt;n&gt;<a id=maxgenesisgracefulperiodltngt-wiki-anchor></a>
------------------------------

Set maximum allowed number of blocks for Genesis graceful period (default: 72) where nodes will not be banned for violating Genesis rules in case the calling node is not yet on Genesis height and vice versa. Seting 0 will disable Genesis graceful period. Genesis graceful period range :(GENESIS\_ACTIVATION\_HEIGHT  - n |...| GENESIS\_ACTIVATION\_HEIGHT |...| GENESIS\_ACTIVATION\_HEIGHT + n) Invalid transactions sink options:

\-invalidtxsink=&lt;sink&gt;<a id=invalidtxsinkltsinkgt-wiki-anchor></a>
----------------------

Set destination for dumping invalid transactions. Specify separately for every sink you want to include. Available sinks:FILE, ZMQ, (no sink by default)

\-invalidtxfilemaxdiskusage=&lt;n&gt;<a id=invalidtxfilemaxdiskusageltngt-wiki-anchor></a>
-------------------------------

Set maximal disk usage for dumping invalid transactions when using FILE for the sink. In megabytes. (default: 3000MB) The value may be given in megabytes or with unit (B, kB, MB, GB).

\-invalidtxfileevictionpolicy=&lt;policy&gt;<a id=invalidtxfileevictionpolicyltpolicygt-wiki-anchor></a>
--------------------------------------

Set policy which is applied when disk usage limits are reached when using FILE for the sink. IGNORE\_NEW or DELETE\_OLD (default: IGNORE\_NEW)

\-invalidtxzmqmaxmessagesize=&lt;n&gt;<a id=invalidtxzmqmaxmessagesizeltngt-wiki-anchor></a>
--------------------------------

Set maximal message size for publishing invalid transactions using ZMQ, in megabytes. (default: 500MB) The value may be given in megabytes or with unit (B, kB, MB, GB).

\-maxprotocolrecvpayloadlength=&lt;n&gt;<a id=maxprotocolrecvpayloadlengthltngt-wiki-anchor></a>
----------------------------------

Set maximum protocol recv payload length you are willing to accept in bytes (default 2097152). Value should be bigger than legacy protocol payload length: 1048576 B and smaller than: 1000000000

\-recvinvqueuefactor=&lt;n&gt;<a id=recvinvqueuefactorltngt-wiki-anchor></a>
------------------------

Set maximum number of full size inventory messages that we can store for each peer (default 3). Inventory message size can be set with

\-maxprotocolrecvpayloadlength=&lt;n&gt;<a id=maxprotocolrecvpayloadlengthltngt-wiki-anchor></a>
----------------------------------

Value should be an integer between 1 and 10

\-softconsensusfreezeduration<a id=softconsensusfreezeduration-wiki-anchor></a>
-----------------------------

Set for how many blocks a block that contains transaction spending consensus frozen TXO will remain frozen before it auto unfreezes due to the amount of child blocks that were mined after it (default: 3; note: 0

*   soft consensus freeze duration is disabled and block is frozen indefinitely). Safe-mode activation options:

\-disablesafemode<a id=disablesafemode-wiki-anchor></a>
-----------------

Disable safemode, override a real safe mode event (default: 0)

\-safemodewebhookurl=&lt;url&gt;<a id=safemodewebhookurllturlgt-wiki-anchor></a>
--------------------------

URL of a webhook to notify if the node enters safe mode. For example: [http://127.0.0.1/mywebhook](http://127.0.0.1/mywebhook)

\-safemodeminblockdifference=&lt;n&gt;<a id=safemodeminblockdifferenceltngt-wiki-anchor></a>
--------------------------------

Minimum number of blocks that fork should be ahead (if positive) or behind (if negative) of active tip to enter safe mode (default: -72)

\-safemodemaxforkdistance=&lt;n&gt;<a id=safemodemaxforkdistanceltngt-wiki-anchor></a>
-----------------------------

Maximum distance of forks last common block from current active tip to enter safe mode (default: 1000)

\-safemodeminforklength=&lt;n&gt;<a id=safemodeminforklengthltngt-wiki-anchor></a>
---------------------------

Minimum length of valid fork to enter safe mode (default: 3)
