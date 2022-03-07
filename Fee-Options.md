*   1 [\-minrelaytxfee=&lt;amt&gt;](#minrelaytxfeeltamtgt-wiki-anchor)
*   2 [\-maxtxfee=&lt;amt&gt;](#maxtxfeeltamtgt-wiki-anchor)
*   3 [\-blockmintxfee=&lt;amt&gt;](#blockmintxfeeltamtgt-wiki-anchor)
*   4 [\-minconsolidationfactor=&lt;n&gt;](#minconsolidationfactorltngt-wiki-anchor)
*   5 [\-maxconsolidationinputscriptsize=&lt;n&gt;](#maxconsolidationinputscriptsizeltngt-wiki-anchor)
*   6 [\-minconfconsolidationinput=&lt;n&gt;](#minconfconsolidationinputltngt-wiki-anchor)
*   7 [\-minconsolidationinputmaturity=\*\*(deprecated)\*\*](#minconsolidationinputmaturitydeprecated-wiki-anchor)
*   8 [\-acceptnonstdconsolidationinput=&lt;n&gt;](#acceptnonstdconsolidationinputltngt-wiki-anchor)
*   9 [\-dustrelayfee=&lt;n&gt;](#dustrelayfeeltngt-wiki-anchor)
*   10 [\-dustlimitfactor=&lt;n&gt;](#dustlimitfactorltngt-wiki-anchor)

\-minrelaytxfee=&lt;amt&gt;<a id=minrelaytxfeeltamtgt-wiki-anchor></a>
---------------------

**DEPRECATED: This option was not in the original version of bitcoin. It is not needed in SV and has been removed.**

\-maxtxfee=&lt;amt&gt;<a id=maxtxfeeltamtgt-wiki-anchor></a>
----------------

Maximum total fees (in BSV) to use in a single wallet transaction or raw transaction; setting this too low may abort large transactions (default: 0.10 Bitcoin)  
Variables:

*   DEFAULT\_TRANSACTION\_MAXFEE = 10M Satoshis

\-blockmintxfee=&lt;amt&gt;<a id=blockmintxfeeltamtgt-wiki-anchor></a>
---------------------

Set lowest fee rate (in BSV/kB) for transactions to be included in block creation. (default: 0.000005) after Genesis is activated. (default: 500000, 0 = unlimited). The value may be given in bytes or with unit (B, kB, MB, GB).  
Variables:

*   DEFAULT\_BLOCK\_MIN\_TX\_FEE = 500 Satoshis

\-minconsolidationfactor=&lt;n&gt;<a id=minconsolidationfactorltngt-wiki-anchor></a>
----------------------------

The default minimum input (previous output) ScriptPubKey size to output ScriptPubKey size ratio to qualify for consolidation transaction. A value of 0 disables free consolidation transactions altogether.  
Variables:

*   DEFAULT\_MIN\_CONSOLIDATION\_FACTOR = 20
*   DEFAULT\_MAX\_CONSOLIDATION\_INPUT\_SCRIPT\_SIZE = 150, The default maximum size for input scriptSig in a consolidation transaction
*   DEFAULT\_MIN\_CONF\_CONSOLIDATION\_INPUT = 6, The default minimum number of confirmations to be eligible as an input in consolidation transaction
*   DEFAULT\_ACCEPT\_NON\_STD\_CONSOLIDATION\_INPUT = false, consolidation transaction with non standard inputs

  

```
Formula:
         c = minconsolidationfactor
         m = minconsolidationinputmaturity
         s = maxconsolidationinputscriptsize
         a = acceptnonstdconsolidationinput
         isFree =  nInputs >= c * nOutputs 
            && confirmationCount(input) >= m for all inputs                    
            && sum(inputTxScriptPubKeyBytesLen) >= c * sum(outputTxScripPubKeytBytesLen)                    
            && inputTxScriptSig <= s for all inputTxScriptSig 
            && isStandardInput(input) for all inputs unless a == 1  
```

\-maxconsolidationinputscriptsize=&lt;n&gt;<a id=maxconsolidationinputscriptsizeltngt-wiki-anchor></a>
-------------------------------------

The default maximum size for input scriptSig in a consolidation transaction. See also\* configuration parameter -minconsolidationfactor \*for the formula.  
Variables:

*   DEFAULT\_MAX\_CONSOLIDATION\_INPUT\_SCRIPT\_SIZE = 150

\-minconfconsolidationinput=&lt;n&gt;<a id=minconfconsolidationinputltngt-wiki-anchor></a>
-------------------------------

\-minconsolidationinputmaturity=\*\***(deprecated)**\*\*
--------------------------------------------------------

The default minimum number of confirmations to be eligible as an input in consolidation transaction. See also\* configuration parameter -minconsolidationfactor \*for the formula.  
Variables:

*   DEFAULT\_MIN\_CONF\_CONSOLIDATION\_INPUT = 6

\-acceptnonstdconsolidationinput=&lt;n&gt;<a id=acceptnonstdconsolidationinputltngt-wiki-anchor></a>
------------------------------------

Accept consolidation transaction with non standard inputs. See also\* configuration parameter -minconsolidationfactor \*for the formula.  
Variables:

*   DEFAULT\_ACCEPT\_NON\_STD\_CONSOLIDATION\_INPUT = false

Formula:

\-dustrelayfee=&lt;n&gt;<a id=dustrelayfeeltngt-wiki-anchor></a>
------------------

**DEPRECATED: This option will be removed soon. The dust-threshold will be 1 Satoshi per transaction output.**

Fee rate (in %s/kB) used to define dust. A transaction output paying less than (dustlimitfactor \* output\_dust\_fee / 100) is considered dust. The output\_dust\_fee is calculated from the outputsize and the dustrelayfee. (default: 250)  
Variables:

*   DUST\_RELAY\_TX\_FEE = 250 Satoshis
*   DEFAULT\_DUST\_LIMIT\_FACTOR = 300

\-dustlimitfactor=&lt;n&gt;<a id=dustlimitfactorltngt-wiki-anchor></a>
---------------------

**DEPRECATED: This option will be removed soon. The dust-threshold will be 1 Satoshi per transaction output.**

Percent value between 300 and 0, default: 300. If the _–dustlimitfactor_ is set to zero, then no transaction output is regarded as dust.  
Variables:

*   DUST\_RELAY\_TX\_FEE = 250 Satoshis
*   DEFAULT\_DUST\_LIMIT\_FACTOR = 300

The formula for calculating the dust threshold t is as follows (integer arithmetic):

```
        s = serialized size of transaction output
        d = dustlimitfactor, percent value between 300 and 0, default: 300
        r = dustrelayfee, default: default-minrelaytxfee, 250 as of v1.0.8
        m = 148, minimum bytes of spendable input
        t = d * (r * (s + m)/1000)) / 100

```

  

Note that the division by 100 as the _dustlimitfactor_ specifies a percentage value.
