*   1 [\-banscore=&lt;n&gt;](#banscoreltngt-wiki-anchor)
*   2 [\-bantime=&lt;n&gt;](#bantimeltngt-wiki-anchor)
*   3 [\-uacomment=&lt;cmt&gt;](#uacommentltcmtgt-wiki-anchor)
*   4 [\-banclientua=&lt;ua&gt;](#banclientualtuagt-wiki-anchor)
*   5 [\-allowclientua=&lt;ua&gt;](#allowclientualtuagt-wiki-anchor)
*   6 [\-permitbaremultisig](#permitbaremultisig-wiki-anchor)
*   7 [\-detectselfishmining=&lt;n&gt;](#detectselfishminingltngt-wiki-anchor)
*   8 [\-selfishtxpercentthreshold=&lt;n&gt;](#selfishtxpercentthresholdltngt-wiki-anchor)
*   9 [\-minblockmempooltimedifferenceselfish=&lt;n&gt;](#minblockmempooltimedifferenceselfishltngt-wiki-anchor)

\-banscore=&lt;n&gt;<a id=banscoreltngt-wiki-anchor></a>
--------------

Threshold for disconnecting misbehaving peers (default: 100)  
Variables:

*   DEFAULT\_BANSCORE\_THRESHOLD = 100

\-bantime=&lt;n&gt;<a id=bantimeltngt-wiki-anchor></a>
-------------

Number of seconds to keep misbehaving peers from reconnecting (default: 60 \* 60 \* 24 seconds)  
Variables:

*   DEFAULT\_MISBEHAVING\_BANTIME = 24 hours

\-uacomment=&lt;cmt&gt;<a id=uacommentltcmtgt-wiki-anchor></a>
-----------------

Append comment to the user agent string

\-banclientua=&lt;ua&gt;<a id=banclientualtuagt-wiki-anchor></a>
------------------

Ban clients whose User Agent contains specified string (case insensitive). This option can be specified multiple times.  
Default banning is for all names containing (case insensitive search) BCH, ABC, CASH.

\-allowclientua=&lt;ua&gt;<a id=allowclientualtuagt-wiki-anchor></a>
--------------------

Allow clients whose User Agent equals specified string (case insensitive). This option can be specified multiple times and has precedence over '-banclientua'.

\-permitbaremultisig<a id=permitbaremultisig-wiki-anchor></a>
--------------------

Relay non-P2SH multisig (default: 1)  
Variables:

*   DEFAULT\_PERMIT\_BAREMULTISIG = true

\-detectselfishmining=&lt;n&gt;<a id=detectselfishminingltngt-wiki-anchor></a>
-------------------------

Detect selfish mining (default: 0).

\-selfishtxpercentthreshold=&lt;n&gt;<a id=selfishtxpercentthresholdltngt-wiki-anchor></a>
-------------------------------

Set percentage threshold of number of txs in mempool that are not included in received block for the block to be classified as selfishly mined (default: 10).  
Variables:

*   DEFAULT\_SELFISH\_TX\_THRESHOLD\_IN\_PERCENT = 10%

\-minblockmempooltimedifferenceselfish=&lt;n&gt;<a id=minblockmempooltimedifferenceselfishltngt-wiki-anchor></a>
------------------------------------------

Set lowest time difference in sec between the last block and last mempool transaction for the block to be classified as selfishly mined (default: 60s)  
Variables:

*   DEFAULT\_MIN\_BLOCK\_MEMPOOL\_TIME\_DIFFERENCE\_SELFISH = 60 seconds
