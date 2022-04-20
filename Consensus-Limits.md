**Definitions: Bitcoin Rules, Consensus Rules, Polies:**

While _Policies_ are rules local to any node, _Bitcoin Rules_ and _Consensus Rules_ are global and must be obeyed by all nodes. _Bitcoin Rules_ are immutable while _Consensus Rules_ can change over time.

Note that both _Bitcoin_ and _Consensus Rules_ must be honoured by all miners because otherwise this can lead to increased network load, unfair banning, selfish mining or even a fork in the worst case. For e.g., transactions may be rejected according to local policies, but they need to be accepted during block verification according to consensus rules. A relaying peer may not be banned if not honouring the local policy as long as it honours the consensus limits.

*   1 [\-genesisactivationheight=&lt;n&gt;](#genesisactivationheightltngt-wiki-anchor)
*   2 [Maximum Coinbase ScriptSig Size = 100B](#Maximum-Coinbase-ScriptSig-Size--100B-wiki-anchor)
*   3 [Coinbase Maturity](#Coinbase-Maturity-wiki-anchor)
*   4 [\-maxtxsizepolicy=&lt;n&gt;](#maxtxsizepolicyltngt-wiki-anchor)
*   5 [\-maxscriptsizepolicy=&lt;n&gt;](#maxscriptsizepolicyltngt-wiki-anchor)
*   6 [\-maxopsperscriptpolicy=&lt;n&gt;](#maxopsperscriptpolicyltngt-wiki-anchor)
*   7 [\-maxpubkeyspermultisigpolicy=&lt;n&gt;](#maxpubkeyspermultisigpolicyltngt-wiki-anchor)
*   8 [\-maxscriptnumlengthpolicy=&lt;n&gt;](#maxscriptnumlengthpolicyltngt-wiki-anchor)
*   9 [\-excessiveblocksize=&lt;n&gt;](#excessiveblocksizeltngt-wiki-anchor)
*   10 [\-blockmaxsize=&lt;n&gt;](#blockmaxsizeltngt-wiki-anchor)
*   11 [\-maxtxsigopscountspolicy=&lt;n&gt;](#maxtxsigopscountspolicyltngt-wiki-anchor)

\-genesisactivationheight=&lt;n&gt;<a id=genesisactivationheightltngt-wiki-anchor></a>
-----------------------------

Set block height at which genesis should be activated. (default: 620538). **_This value may not be changed on mainnet as it will break_** **_consensus._**  
Variables:

*   GENESIS\_ACTIVATION\_MAIN = 620538
*   GENESIS\_ACTIVATION\_STN = 100
*   GENESIS\_ACTIVATION\_TESTNET = 1344302
*   GENESIS\_ACTIVATION\_REGTEST = 10000

Maximum Coinbase ScriptSig Size = 100B<a id=Maximum-Coinbase-ScriptSig-Size--100B-wiki-anchor></a>
--------------------------------------

The maximum ScriptSig Size of a coinbase transaction output.  
Variables:

*   MAX\_COINBASE\_SCRIPTSIG\_SIZE = 100B

Coinbase Maturity<a id=Coinbase-Maturity-wiki-anchor></a>
-----------------

Number of confirmations for a coinbase transaction to be spendable.

*   COINBASE\_MATURITY = 100

\-maxtxsizepolicy=&lt;n&gt;<a id=maxtxsizepolicyltngt-wiki-anchor></a>
---------------------

Set maximum transaction size in bytes we relay and mine (default: 10 MB, min: 99999 B, 0 = unlimited within consensus) after Genesis is activated.  
The value may be given in bytes or with unit (B, kB, MB, GB).  
Variables:

*   MAX\_TX\_SIZE\_CONSENSUS\_AFTER\_GENESIS = 1GB
*   DEFAULT\_MAX\_TX\_SIZE\_POLICY\_AFTER\_GENESIS = 10MB
*   MAX\_TX\_SIZE\_CONSENSUS\_BEFORE\_GENESIS = 1MB

_Note that transactions greater policy allowances while still within the_ _consensus limits will not lead to banning of a node relaying such_ _transactions._

\-maxscriptsizepolicy=&lt;n&gt;<a id=maxscriptsizepolicyltngt-wiki-anchor></a>
-------------------------

Set maximum script size in bytes we're willing to relay/mine per script  
Variables:

*   DEFAULT\_MAX\_SCRIPT\_SIZE\_POLICY\_AFTER\_GENESIS = 500 \* ONE\_KILOBYTE

\-maxopsperscriptpolicy=&lt;n&gt;<a id=maxopsperscriptpolicyltngt-wiki-anchor></a>
---------------------------

Set maximum number of non-push operations we're willing to relay/mine per script (default: unlimited, 0 = unlimited), after Genesis is activated  
Variables:

*   MAX\_OPS\_PER\_SCRIPT\_AFTER\_GENESIS = UINT32\_MAX
*   DEFAULT\_OPS\_PER\_SCRIPT\_POLICY\_AFTER\_GENESIS = UINT32\_MAX
*   MAX\_OPS\_PER\_SCRIPT\_BEFORE\_GENESIS = 500
*   DEFAULT\_OPS\_PER\_SCRIPT\_POLICY\_BEFORE\_GENESIS = NA

\-maxpubkeyspermultisigpolicy=&lt;n&gt;<a id=maxpubkeyspermultisigpolicyltngt-wiki-anchor></a>
---------------------------------

Set maximum allowed number of public keys we're willing to relay/mine in a single CHECK\_MULTISIG(VERIFY) operation (default: unlimited, 0 = unlimited), after Genesis is activated  
Variables:

*   DEFAULT\_PUBKEYS\_PER\_MULTISIG\_POLICY\_AFTER\_GENESIS = UINT32\_MAX
*   DEFAULT\_PUBKEYS\_PER\_MULTISIG\_POLICY\_BEFORE\_GENESIS = NA
*   MAX\_PUBKEYS\_PER\_MULTISIG\_BEFORE\_GENESIS = 20
*   MAX\_PUBKEYS\_PER\_MULTISIG\_AFTER\_GENESIS = UINT32\_MAX

\-maxscriptnumlengthpolicy=&lt;n&gt;<a id=maxscriptnumlengthpolicyltngt-wiki-anchor></a>
------------------------------

Set maximum allowed number length we're willing to relay/mine in scripts (default: 10000, 0 = unlimited) after Genesis is activated. The value may be given in bytes or with unit (B, kB, MB, GB).  
Variables:

*   DEFAULT\_SCRIPT\_NUM\_LENGTH\_POLICY\_AFTER\_GENESIS = 10KB
*   MAX\_PUBKEYS\_PER\_MULTISIG\_AFTER\_GENESIS = 750KB
*   DEFAULT\_SCRIPT\_NUM\_LENGTH\_POLICY\_BEFORE\_GENESIS = NA
*   MAX\_PUBKEYS\_PER\_MULTISIG\_BEFORE\_GENESIS = 4KB

\-excessiveblocksize=&lt;n&gt;<a id=excessiveblocksizeltngt-wiki-anchor></a>
------------------------

Set the maximum block size in bytes we will accept from any source. This is the effective block size hard limit and it is a required parameter (0 = unlimited). The value may be given in bytes or with unit (B, kB, MB, GB).  
Variables:

*   LEGACY\_MAX\_BLOCK\_SIZE = 1MB
*   MAIN\_DEFAULT\_MAX\_BLOCK\_SIZE = INT64\_MAX
*   REGTEST\_DEFAULT\_MAX\_BLOCK\_SIZE = INT64\_MAX
*   TESTNET\_DEFAULT\_MAX\_BLOCK\_SIZE = INT64\_MAX
*   STN\_DEFAULT\_MAX\_BLOCK\_SIZE = INT64\_MAX

\-blockmaxsize=&lt;n&gt;<a id=blockmaxsizeltngt-wiki-anchor></a>
------------------

Set maximum block size in bytes we will mine. Size of the mined block will never exceed the maximum block size we will accept (-excessiveblocksize). The value may be given in bytes or with unit (B, kB, MB, GB). If not specified, the following defaults  
  

\-maxtxsigopscountspolicy=&lt;n&gt;<a id=maxtxsigopscountspolicyltngt-wiki-anchor></a>
-----------------------------

Set maximum allowed number of signature operations we're willing to  
relay/mine in a single transaction (default: unlimited, 0 =  
unlimited) after Genesis is activated.
