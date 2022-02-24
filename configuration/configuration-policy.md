
[Limit Policies](#limit-policies)

[Fee Policies](#fee-policies)

[Connection Policies](#connection-policies)

[Other Policies](#other-policies)


# Limit Policies

## <span id="anchor"></span>-maxtxsizepolicy=\<n\>

Set maximum transaction size in bytes we relay and mine (default: 10 MB,
min: 99999 B, 0 = unlimited within consensus) after Genesis is
activated.

The value may be given in bytes or with unit (B, kB, MB, GB).

Variables:

  - MAX\_TX\_SIZE\_CONSENSUS\_AFTER\_GENESIS = 1GB
  - DEFAULT\_MAX\_TX\_SIZE\_POLICY\_AFTER\_GENESIS = 10MB
  - MAX\_TX\_SIZE\_CONSENSUS\_BEFORE\_GENESIS = 1MB

*Note that transactions greater policy allowances while still within the
consensus limits will not lead to banning of a node relaying such
transactions.*

## <span id="anchor"></span>-maxscriptsizepolicy=\<n\>

Set maximum script size in bytes we're willing to relay/mine per script

Variables:

  - DEFAULT\_MAX\_SCRIPT\_SIZE\_POLICY\_AFTER\_GENESIS = 500 \*
    ONE\_KILOBYTE

## <span id="anchor-1"></span>-<span id="anchor-2"></span>maxopsperscriptpolicy=\<n\>

Set maximum number of non-push operations we're willing to relay/mine
per script (default: unlimited, 0 = unlimited), after Genesis is
activated

Variables:

  - MAX\_OPS\_PER\_SCRIPT\_AFTER\_GENESIS = UINT32\_MAX
  - DEFAULT\_OPS\_PER\_SCRIPT\_POLICY\_AFTER\_GENESIS = UINT32\_MAX
  - MAX\_OPS\_PER\_SCRIPT\_BEFORE\_GENESIS = 500
  - DEFAULT\_OPS\_PER\_SCRIPT\_POLICY\_BEFORE\_GENESIS = NA

## <span id="anchor-1"></span>-<span id="anchor-3"></span>maxpubkeyspermultisigpolicy=\<n\>

Set maximum allowed number of public keys we're willing to relay/mine in
a single CHECK\_MULTISIG(VERIFY) operation (default: unlimited, 0 =
unlimited), after Genesis is activated

Variables:

  - DEFAULT\_PUBKEYS\_PER\_MULTISIG\_POLICY\_AFTER\_GENESIS =
    UINT32\_MAX
  - DEFAULT\_PUBKEYS\_PER\_MULTISIG\_POLICY\_BEFORE\_GENESIS = NA
  - MAX\_PUBKEYS\_PER\_MULTISIG\_BEFORE\_GENESIS = 20
  - MAX\_PUBKEYS\_PER\_MULTISIG\_AFTER\_GENESIS = UINT32\_MAX

## <span id="anchor-1"></span>-maxscriptnumlengthpolicy=\<n\>

Set maximum allowed number length we're willing to relay/mine in scripts
(default: 10000, 0 = unlimited) after Genesis is activated. The value
may be given in bytes or with unit (B, kB, MB, GB).

Variables:

  - DEFAULT\_SCRIPT\_NUM\_LENGTH\_POLICY\_AFTER\_GENESIS = 10KB

  - MAX\_PUBKEYS\_PER\_MULTISIG\_AFTER\_GENESIS = 750KB

  - DEFAULT\_SCRIPT\_NUM\_LENGTH\_POLICY\_BEFORE\_GENESIS = NA

  - MAX\_PUBKEYS\_PER\_MULTISIG\_BEFORE\_GENESIS = 4KB
    
      - ## <span id="anchor-1"></span>-excessiveblocksize=\<n\>

Set the maximum block size in bytes we will accept from any source. This
is the effective block size hard limit and it is a required parameter (0
= unlimited). The value may be given in bytes or with unit (B, kB, MB,
GB).

Variables:

  - LEGACY\_MAX\_BLOCK\_SIZE = 1MB 
  - MAIN\_DEFAULT\_MAX\_BLOCK\_SIZE = INT64\_MAX
  - REGTEST\_DEFAULT\_MAX\_BLOCK\_SIZE = INT64\_MAX
  - TESTNET\_DEFAULT\_MAX\_BLOCK\_SIZE = INT64\_MAX
  - STN\_DEFAULT\_MAX\_BLOCK\_SIZE = INT64\_MAX

## <span id="anchor-4"></span>-blockmaxsize=\<n\>

Set maximum block size in bytes we will mine. Size of the mined block
will never exceed the maximum block size we will accept
(-excessiveblocksize). The value may be given in bytes or with unit (B,
kB, MB, GB). If not specified, the following defaults

## 

# Fee Policies

## <span id="anchor-6"></span>-minrelaytxfee=\<amt\>

Fees (in BSV/kB) smaller than this are considered zero fee for relaying,
mining and transaction creation (default: 0.0000025)

Variables:

  - DEFAULT\_MIN\_RELAY\_TX\_FEE = 250 Satoshis

## <span id="anchor-7"></span>-maxtxfee=\<amt\>

Maximum total fees (in BSV) to use in a single wallet transaction or raw
transaction; setting this too low may abort large transactions (default:
0.10 Bitcoin)

Variables:

  - DEFAULT\_TRANSACTION\_MAXFEE = 10M Satoshis

## <span id="anchor-8"></span>-blockmintxfee=\<amt\>

Set lowest fee rate (in BSV/kB) for transactions to be included in block
creation. (default: 0.000005) after Genesis is activated. (default:
500000, 0 = unlimited). The value may be given in bytes or with unit (B,
kB, MB, GB).

Variables:

  - DEFAULT\_BLOCK\_MIN\_TX\_FEE = 500 Satoshis

## <span id="anchor-9"></span>-minconsolidationfactor=\<n\> 

The default minimum input (previous output) ScriptPubKey size to output
ScriptPubKey size ratio to qualify for consolidation transaction. A
value of 0 disables free consolidation transactions altogether.

Variables:

  - DEFAULT\_MIN\_CONSOLIDATION\_FACTOR = 20
  - DEFAULT\_MAX\_CONSOLIDATION\_INPUT\_SCRIPT\_SIZE = 150, The default
    maximum size for input scriptSig in a consolidation transaction
  - DEFAULT\_MIN\_CONF\_CONSOLIDATION\_INPUT = 6, The default minimum
    number of confirmations to be eligible as an input in consolidation
    transaction
  - DEFAULT\_ACCEPT\_NON\_STD\_CONSOLIDATION\_INPUT = false,
    consolidation transaction with non standard inputs

Formula:

```

        c = minconsolidationfactor\~  
        m = minconsolidationinputmaturity  
        s = maxconsolidationinputscriptsize  
        a = acceptnonstdconsolidationinput  
        isFree = nInputs \>= c \* nOutputs  
                && confirmationCount(input) \>= m for all inputs  
                && sum(inputTxScriptPubKeyBytesLen\[\]) \>= c \* sum(outputTxScripPubKeytBytesLen\[\])  
                && inputTxScriptSig \<= s for all inputTxScriptSig  
                && isStandardInput(input) for all inputs unless a == 1

```

## \-maxconsolidationinputscriptsize=\<n\> 

The default maximum size for input scriptSig in a consolidation
transaction. See also* configuration parameter -minconsolidationfactor
*for the formula.

Variables:

  - DEFAULT\_MAX\_CONSOLIDATION\_INPUT\_SCRIPT\_SIZE = 150

## <span id="anchor-10"></span>-minconfconsolidationinput=\<n\> 

## \-minconsolidationinputmaturity=***(deprecated)***

The default minimum number of confirmations to be eligible as an input
in consolidation transaction. See also* configuration parameter
-minconsolidationfactor *for the formula.

Variables:

  - DEFAULT\_MIN\_CONF\_CONSOLIDATION\_INPUT = 6

## \-acceptnonstdconsolidationinput=\<n\> 

Accept consolidation transaction with non standard inputs. See also*
configuration parameter -minconsolidationfactor *for the formula.

Variables:

  - DEFAULT\_ACCEPT\_NON\_STD\_CONSOLIDATION\_INPUT = false

Formula:

## \-dustrelayfee=\<n\>

Fee rate (in %s/kB) used to define dust. A transaction output paying
less than (dustlimitfactor \* output\_dust\_fee / 100) is considered
dust. The output\_dust\_fee is calculated from the outputsize and the
dustrelayfee. (default: 250)

Variables:

  - DUST\_RELAY\_TX\_FEE = 250 Satoshis

<!-- end list -->

  - DEFAULT\_DUST\_LIMIT\_FACTOR = 300

## \-dustlimitfactor=\<n\>

Percent value between 300 and 0, default: 300. If the *–dustlimitfactor*
is set to zero, then no transaction output is regarded as dust.

Variables:

  - DUST\_RELAY\_TX\_FEE = 250 Satoshis

<!-- end list -->

  - DEFAULT\_DUST\_LIMIT\_FACTOR = 300

Formula:

The formula for calculating the dust threshold t is as follows (integer
arithmetic):

```

        s = serialized size of transaction output  
        d = dustlimitfactor, percent value between 300 and 0, default: 300  
        r = dustrelayfee, default: default-minrelaytxfee, 250 as of v1.0.8  
        m = 148, minimum bytes of spendable input  
        t = d * (r * (s + m)/1000)) / 100

```

Note that the division by 100 as the *dustlimitfactor* specifies a
percentage value.

# Connection Policies

## \-banscore=\<n\>

Threshold for disconnecting misbehaving peers (default: 100)

Variables:

  - DEFAULT\_BANSCORE\_THRESHOLD = 100

## \-bantime=\<n\>

Number of seconds to keep misbehaving peers from reconnecting (default:
60 \* 60 \* 24 seconds)

Variables:

  - DEFAULT\_MISBEHAVING\_BANTIME = 24 hours

## \-uacomment=\<cmt\>

Append comment to the user agent string

## \-banclientua=\<ua\>

Ban clients whose User Agent contains specified string (case
insensitive). This option can be specified multiple times.

Default banning is for all names containing (case insensitive search)
BCH, ABC, CASH.

## \-allowclientua=\<ua\>

Allow clients whose User Agent equals specified string (case
insensitive). This option can be specified multiple times and has
precedence over '-banclientua'.

## <span id="anchor-11"></span>-permitbaremultisig

Relay non-P2SH multisig (default: 1)

Variables:

  - DEFAULT\_PERMIT\_BAREMULTISIG = true

## \-detectselfishmining=\<n\>

Detect selfish mining (default: 0).

## \-selfishtxpercentthreshold=\<n\>

Set percentage threshold of number of txs in mempool that are not
included in received block for the block to be classified as selfishly
mined (default: 10).

Variables:

  - DEFAULT\_SELFISH\_TX\_THRESHOLD\_IN\_PERCENT = 10%

## \-minblockmempooltimedifferenceselfish=\<n\>

Set lowest time difference in sec between the last block and last
mempool transaction for the block to be classified as selfishly mined
(default: 60s)

Variables:

  - DEFAULT\_MIN\_BLOCK\_MEMPOOL\_TIME\_DIFFERENCE\_SELFISH = 60 seconds

# Other Policies

## <span id="anchor-12"></span>-txindex

Maintain a full transaction index, used by the getrawtransaction rpc
call (default: 0) This feature is also useful for servicing block
explorers.

## \-maxtxsigopscountspolicy=\<n\>

Set maximum allowed number of signature operations we're willing to

relay/mine in a single transaction (default: unlimited, 0 =

unlimited) after Genesis is activated.

## \-invalidateblock=\<hash\>

Permanently marks an existing block as invalid as if it violated a
consensus rule (same as InvalidateBlock RPC function). If specified
block header was not received yet, the header will be ignored when it is
received from a peer. This option can be specified multiple times.
