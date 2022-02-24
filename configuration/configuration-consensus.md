
## \-genesisactivationheight=\\\<n\\\>

Set block height at which genesis should be activated. (default:
620538). ***This value may not be changed on mainnet as it will break
consensus.***

Variables:

  - GENESIS\\\_ACTIVATION\\\_MAIN = 620538
  - GENESIS\\\_ACTIVATION\\\_STN = 100
  - GENESIS\\\_ACTIVATION\\\_TESTNET = 1344302
  - GENESIS\\\_ACTIVATION\\\_REGTEST = 10000

## Maximum Block Size

The block size consensus has been removed with Genesis and is now a
configurable policy. See configuration parameter *-excessiveblocksize*

## <span id="anchor"></span>Maximum Coinbase ScriptSig Size = 100B

The maximum ScriptSig Size of a coinbase transaction output.

Variables:

  - <span id="anchor"></span>MAX\_COINBASE\_SCRIPTSIG\_SIZE = 100B

## Coinbase Maturity

Number of confirmations for a coinbase transaction to be spendable.

  - COINBASE\_MATURITY = 100

#
