*   1 [\-disablewallet](#disablewallet-wiki-anchor)
*   2 [\-keypool=&lt;n&gt;](#keypoolltngt-wiki-anchor)
*   3 [\-fallbackfee=&lt;amt&gt;](#fallbackfeeltamtgt-wiki-anchor)
*   4 [\-mintxfee=&lt;amt&gt;](#mintxfeeltamtgt-wiki-anchor)
*   5 [\-paytxfee=&lt;amt&gt;](#paytxfeeltamtgt-wiki-anchor)
*   6 [\-rescan](#rescan-wiki-anchor)
*   7 [\-salvagewallet](#salvagewallet-wiki-anchor)
*   8 [\-spendzeroconfchange](#spendzeroconfchange-wiki-anchor)
*   9 [\-usehd](#usehd-wiki-anchor)
*   10 [\-upgradewallet](#upgradewallet-wiki-anchor)
*   11 [\-wallet=&lt;file&gt;](#walletltfilegt-wiki-anchor)
*   12 [\-walletbroadcast](#walletbroadcast-wiki-anchor)
*   13 [\-walletnotify=&lt;cmd&gt;](#walletnotifyltcmdgt-wiki-anchor)
*   14 [\-zapwallettxes=&lt;mode&gt;](#zapwallettxesltmodegt-wiki-anchor)

\-disablewallet<a id=disablewallet-wiki-anchor></a>
---------------

Do not load the wallet and disable wallet RPC calls

\-keypool=&lt;n&gt;<a id=keypoolltngt-wiki-anchor></a>
-------------

Set key pool size to &lt;n&gt; (default: 1000)

\-fallbackfee=&lt;amt&gt;<a id=fallbackfeeltamtgt-wiki-anchor></a>
-------------------

A fee rate (in BSV/kB) that will be used when fee estimation has insufficient data (default: 0.0002)

\-mintxfee=&lt;amt&gt;<a id=mintxfeeltamtgt-wiki-anchor></a>
----------------

Fees (in BSV/kB) smaller than this are considered zero fee for transaction creation (default: 0.00001)

\-paytxfee=&lt;amt&gt;<a id=paytxfeeltamtgt-wiki-anchor></a>
----------------

Fee (in BSV/kB) to add to transactions you send (default: 0.00)

\-rescan<a id=rescan-wiki-anchor></a>
--------

Rescan the block chain for missing wallet transactions on startup

\-salvagewallet<a id=salvagewallet-wiki-anchor></a>
---------------

Attempt to recover private keys from a corrupt wallet on startup

\-spendzeroconfchange<a id=spendzeroconfchange-wiki-anchor></a>
---------------------

Spend unconfirmed change when sending transactions (default: 1)

\-usehd<a id=usehd-wiki-anchor></a>
-------

Use hierarchical deterministic key generation (HD) after BIP32. Only has effect during wallet creation/first start (default: 1)

\-upgradewallet<a id=upgradewallet-wiki-anchor></a>
---------------

Upgrade wallet to latest format on startup

\-wallet=&lt;file&gt;<a id=walletltfilegt-wiki-anchor></a>
---------------

Specify wallet file (within data directory) (default: wallet.dat)

\-walletbroadcast<a id=walletbroadcast-wiki-anchor></a>
-----------------

Make the wallet broadcast transactions (default: 1)

\-walletnotify=&lt;cmd&gt;<a id=walletnotifyltcmdgt-wiki-anchor></a>
--------------------

Execute command when a wallet transaction changes (%s in cmd is replaced by TxID)

\-zapwallettxes=&lt;mode&gt;<a id=zapwallettxesltmodegt-wiki-anchor></a>
----------------------

Delete all wallet transactions and only recover those parts of the blockchain through -rescan on startup (1 = keep tx meta data e.g. account owner and payment request information, 2 = drop tx meta data)
