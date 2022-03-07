*   1 [Remarks](#Remarks-wiki-anchor)
*   2 [\-zmqpubhashblock=&lt;address&gt;](#zmqpubhashblockltaddressgt-wiki-anchor)
*   3 [\-zmqpubhashtx=&lt;address&gt;](#zmqpubhashtxltaddressgt-wiki-anchor)
*   4 [\-zmqpubrawblock=&lt;address&gt;](#zmqpubrawblockltaddressgt-wiki-anchor)
*   5 [\-zmqpubrawtx=&lt;address&gt;](#zmqpubrawtxltaddressgt-wiki-anchor)
*   6 [\-zmqpubinvalidtx=&lt;address&gt;](#zmqpubinvalidtxltaddressgt-wiki-anchor)
*   7 [\-zmqpubremovedfrommempool=&lt;address&gt;](#zmqpubremovedfrommempoolltaddressgt-wiki-anchor)
*   8 [\-zmqpubremovedfrommempoolblock=&lt;address&gt;](#zmqpubremovedfrommempoolblockltaddressgt-wiki-anchor)
*   9 [\-zmqpubhashtx2=&lt;address&gt;](#zmqpubhashtx2ltaddressgt-wiki-anchor)
*   10 [\-zmqpubrawtx2=&lt;address&gt;](#zmqpubrawtx2ltaddressgt-wiki-anchor)
*   11 [\-zmqpubhashblock2=&lt;address&gt;](#zmqpubhashblock2ltaddressgt-wiki-anchor)
*   12 [\-zmqpubrawblock2=&lt;address&gt;](#zmqpubrawblock2ltaddressgt-wiki-anchor)

Remarks<a id=Remarks-wiki-anchor></a>
-------

The following ZMQ notifications can cause out-of-memory issues if enabled without subscribers:

*   zmqpubinvalidtx
    
*   zmqpubrawtx
    
*   zmqpubrawblock
    
*   zmqpubrawtx2
    
*   zmqpubrawblock2
    

  

\-zmqpubhashblock=&lt;address&gt;<a id=zmqpubhashblockltaddressgt-wiki-anchor></a>
---------------------------

Enable publish hash block in &lt;address&gt;. For more information see doc/zmq.md.

\-zmqpubhashtx=&lt;address&gt;<a id=zmqpubhashtxltaddressgt-wiki-anchor></a>
------------------------

Enable publish hash transaction in &lt;address&gt;. For more information see doc/zmq.md.

\-zmqpubrawblock=&lt;address&gt;<a id=zmqpubrawblockltaddressgt-wiki-anchor></a>
--------------------------

Enable publish raw block in &lt;address&gt;. For more information see doc/zmq.md.

\-zmqpubrawtx=&lt;address&gt;<a id=zmqpubrawtxltaddressgt-wiki-anchor></a>
-----------------------

Enable publish raw transaction in &lt;address&gt;. For more information see doc/zmq.md.

\-zmqpubinvalidtx=&lt;address&gt;<a id=zmqpubinvalidtxltaddressgt-wiki-anchor></a>
---------------------------

Enable publish invalid transaction in &lt;address&gt;. -invalidtxsink=ZMQ should be specified. For more information see doc/zmq.md.

\-zmqpubremovedfrommempool=&lt;address&gt;<a id=zmqpubremovedfrommempoolltaddressgt-wiki-anchor></a>
------------------------------------

Enable publish removal of transaction (txid and the reason in json format) in &lt;address&gt;. For more information see doc/zmq.md.

\-zmqpubremovedfrommempoolblock=&lt;address&gt;<a id=zmqpubremovedfrommempoolblockltaddressgt-wiki-anchor></a>
-----------------------------------------

Enable publish removal of transaction (txid and the reason in json format) in &lt;address&gt;. For more information see doc/zmq.md.

\-zmqpubhashtx2=&lt;address&gt;<a id=zmqpubhashtx2ltaddressgt-wiki-anchor></a>
-------------------------

Enable publish hash transaction in &lt;address&gt;. For more information see doc/zmq.md.

\-zmqpubrawtx2=&lt;address&gt;<a id=zmqpubrawtx2ltaddressgt-wiki-anchor></a>
------------------------

Enable publish raw transaction in &lt;address&gt;. For more information see doc/zmq.md.

\-zmqpubhashblock2=&lt;address&gt;<a id=zmqpubhashblock2ltaddressgt-wiki-anchor></a>
----------------------------

Enable publish hash block in &lt;address&gt;. For more information see doc/zmq.md.

\-zmqpubrawblock2=&lt;address&gt;<a id=zmqpubrawblock2ltaddressgt-wiki-anchor></a>
---------------------------

Enable publish raw block in &lt;address&gt;. For more information see doc/zmq.md.
