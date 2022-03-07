*   1 [\-maxmempoolnonfinal=&lt;n&gt;](#maxmempoolnonfinalltngt-wiki-anchor)
*   2 [\-mempoolexpirynonfinal=&lt;n&gt;](#mempoolexpirynonfinalltngt-wiki-anchor)
*   3 [\-maxmempool=&lt;n&gt;](#maxmempoolltngt-wiki-anchor)
*   4 [\-mempoolmaxpercentcpfp=&lt;n&gt;](#mempoolmaxpercentcpfpltngt-wiki-anchor)
*   5 [\-mempoolexpiry=&lt;n&gt;](#mempoolexpiryltngt-wiki-anchor)

\-maxmempoolnonfinal=&lt;n&gt;<a id=maxmempoolnonfinalltngt-wiki-anchor></a>
------------------------

Keep the non-final transaction memory pool below &lt;n&gt; megabytes (default: 50). The value may be given in megabytes or with unit (B, KiB, MiB, GiB).  
Variables:

*   DEFAULT\_MAX\_NONFINAL\_MEMPOOL\_SIZE = 50MB

\-mempoolexpirynonfinal=&lt;n&gt;<a id=mempoolexpirynonfinalltngt-wiki-anchor></a>
---------------------------

Do not keep transactions in the non-final mempool longer than &lt;n&gt; hours (default: 672)  
Variables:

*   DEFAULT\_NONFINAL\_MEMPOOL\_EXPIRY = 4 Weeks

\-maxmempool=&lt;n&gt;<a id=maxmempoolltngt-wiki-anchor></a>
----------------

Keep the resident size of the transaction memory pool below &lt;n&gt; megabytes (default: 1000, must be at least 300). The value may be given in megabytes or with unit (B, kB, MB, GB).  
Variables:

*   DEFAULT\_MAX\_MEMPOOL\_SIZE = 1000MB

\-mempoolmaxpercentcpfp=&lt;n&gt;<a id=mempoolmaxpercentcpfpltngt-wiki-anchor></a>
---------------------------

Percentage of total mempool size (ram+disk) to allow for low paying transactions (0..100) (default: 10)  
Variables:

*   DEFAULT\_MEMPOOL\_MAX\_PERCENT\_CPFP = 10%

\-mempoolexpiry=&lt;n&gt;<a id=mempoolexpiryltngt-wiki-anchor></a>
-------------------

Do not keep transactions in the mempool longer than &lt;n&gt; hours (default: If a transaction expires in all mempools, then it is in a state as if it was never sent and its inputs can be used in a new transaction.  
Variables:

*   DEFAULT\_MEMPOOL\_EXPIRY = 336 Hours
