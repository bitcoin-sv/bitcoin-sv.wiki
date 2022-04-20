*   1 [\-server](#server-wiki-anchor)
*   2 [\-rest](#rest-wiki-anchor)
*   3 [\-rpcbind=&lt;addr&gt;](#rpcbindltaddrgt-wiki-anchor)
*   4 [\-rpccookiefile=&lt;loc&gt;](#rpccookiefileltlocgt-wiki-anchor)
*   5 [\-rpcuser=&lt;user&gt;](#rpcuserltusergt-wiki-anchor)
*   6 [\-rpcpassword=&lt;pw&gt;](#rpcpasswordltpwgt-wiki-anchor)
*   7 [\-rpcauth=&lt;userpw&gt;](#rpcauthltuserpwgt-wiki-anchor)
*   8 [&lt;userpw&gt; comes in the format: &lt;USERNAME&gt;:&lt;SALT&gt;$&lt;HASH&gt;. A](#ltuserpwgt-comes-in-the-format-ltUSERNAMEgtltSALTgtltHASHgt-A-wiki-anchor)
*   9 [\-rpcport=&lt;port&gt;](#rpcportltportgt-wiki-anchor)
*   10 [\-rpcallowip=&lt;ip&gt;](#rpcallowipltipgt-wiki-anchor)
*   11 [\-magicbytes=&lt;hexcode&gt;](#magicbyteslthexcodegt-wiki-anchor)
*   12 [\-rpcthreads=&lt;n&gt;](#rpcthreadsltngt-wiki-anchor)
*   13 [\-rpccorsdomain=value](#rpccorsdomainvalue-wiki-anchor)
*   14 [\-rpcwebhookclientnumthreads=&lt;n&gt;](#rpcwebhookclientnumthreadsltngt-wiki-anchor)

\-server<a id=server-wiki-anchor></a>
--------

Accept command line and JSON-RPC commands

\-rest<a id=rest-wiki-anchor></a>
------

Accept public REST requests (default: 0)

\-rpcbind=&lt;addr&gt;<a id=rpcbindltaddrgt-wiki-anchor></a>
----------------

  

Bind to given address to listen for JSON-RPC connections. Use \[host\]:port notation for IPv6. This option can be specified multiple times (default: bind to all interfaces)

  

\-rpccookiefile=&lt;loc&gt;<a id=rpccookiefileltlocgt-wiki-anchor></a>
---------------------

Location of the auth cookie (default: data dir)

\-rpcuser=&lt;user&gt;<a id=rpcuserltusergt-wiki-anchor></a>
----------------

Username for JSON-RPC connections

\-rpcpassword=&lt;pw&gt;<a id=rpcpasswordltpwgt-wiki-anchor></a>
------------------

Password for JSON-RPC connections

\-rpcauth=&lt;userpw&gt;<a id=rpcauthltuserpwgt-wiki-anchor></a>
------------------

Username and hashed password for JSON-RPC connections. The field

&lt;userpw&gt; comes in the format: &lt;USERNAME&gt;:&lt;SALT&gt;$&lt;HASH&gt;. A<a id=ltuserpwgt-comes-in-the-format-ltUSERNAMEgtltSALTgtltHASHgt-A-wiki-anchor></a>
---------------------------------------------------------

canonical python script is included in share/rpcuser. The client then connects normally using the rpcuser=&lt;USERNAME&gt;/rpcpassword=&lt;PASSWORD&gt; pair of arguments. This option can be specified multiple times

\-rpcport=&lt;port&gt;<a id=rpcportltportgt-wiki-anchor></a>
----------------

Listen for JSON-RPC connections on &lt;port&gt; (default: 8332 or testnet:

\-rpcallowip=&lt;ip&gt;<a id=rpcallowipltipgt-wiki-anchor></a>
-----------------

Allow JSON-RPC connections from specified source. Valid for &lt;ip&gt; are a single IP (e.g. 1.2.3.4), a network/netmask (e.g. 1.2.3.4/255.255.255.0) or a network/CIDR (e.g. 1.2.3.4/24). This option can be specified multiple times

\-magicbytes=&lt;hexcode&gt;<a id=magicbyteslthexcodegt-wiki-anchor></a>
----------------------

Allow users to split the test net by changing the magicbytes. This option only work on a network different than mainnet. Default : 0f0f0f0f

\-rpcthreads=&lt;n&gt;<a id=rpcthreadsltngt-wiki-anchor></a>
----------------

Set the number of threads to service RPC calls (default: 4)

\-rpccorsdomain=value<a id=rpccorsdomainvalue-wiki-anchor></a>
---------------------

Domain from which to accept cross origin requests (browser enforced)

\-rpcwebhookclientnumthreads=&lt;n&gt;<a id=rpcwebhookclientnumthreadsltngt-wiki-anchor></a>
--------------------------------

Number of threads available for submitting HTTP requests to webhook endpoints. (default: 2, maximum: 16)
