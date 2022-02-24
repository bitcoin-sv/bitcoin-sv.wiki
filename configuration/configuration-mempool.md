# <span id="anchor"></span>Mempool

## <span id="anchor-1"></span><span id="anchor-2"></span>-maxmempoolnonfinal=\<n\>

Keep the non-final transaction memory pool below \<n\> megabytes
(default: 50). The value may be given in megabytes or with unit (B, KiB,
MiB, GiB).

Variables:

  - DEFAULT\_MAX\_NONFINAL\_MEMPOOL\_SIZE = 50MB

## <span id="anchor-2"></span>-mempoolexpirynonfinal=\<n\>

Do not keep transactions in the non-final mempool longer than \<n\>
hours (default: 672)

Variables:

  - DEFAULT\_NONFINAL\_MEMPOOL\_EXPIRY = 4 Weeks

## <span id="anchor-2"></span><span id="anchor-3"></span>-maxmempool=\<n\>

Keep the resident size of the transaction memory pool below \<n\>
megabytes (default: 1000, must be at least 300). The value may be given
in megabytes or with unit (B, kB, MB, GB).

Variables:

  - DEFAULT\_MAX\_MEMPOOL\_SIZE = 1000MB

## <span id="anchor-3"></span><span id="anchor-4"></span>-mempoolmaxpercentcpfp=\<n\>

Percentage of total mempool size (ram+disk) to allow for low paying
transactions (0..100) (default: 10)

Variables:

  - DEFAULT\_MEMPOOL\_MAX\_PERCENT\_CPFP = 10%

## <span id="anchor-4"></span><span id="anchor-5"></span>-mempoolexpiry=\<n\>

Do not keep transactions in the mempool longer than \<n\> hours
(default: If a transaction expires in all mempools, then it is in a
state as if it was never sent and its inputs can be used in a new
transaction.

Variables:

  - DEFAULT\_MEMPOOL\_EXPIRY = 336 Hours

#
