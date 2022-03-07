*   1 [\-mineridcachesize=&lt;n&gt;](#mineridcachesizeltngt-wiki-anchor)
*   2 [\-mineridreputation\_m=&lt;n&gt;](#mineridreputationmltngt-wiki-anchor)
*   3 [\-mineridreputation\_n=&lt;n&gt;](#mineridreputationnltngt-wiki-anchor)

\-mineridcachesize=&lt;n&gt;<a id=mineridcachesizeltngt-wiki-anchor></a>
----------------------

Cache size to use for the miner ID database (default: 1MB, maximum: 16MB). The value may be given in bytes or with unit (B, kB, MB,GB).

\-mineridreputation\_m=&lt;n&gt;<a id=mineridreputationmltngt-wiki-anchor></a>
--------------------------

Miners who identify themselves using miner ID can accumulate certain priviledges over time by gaining a good reputation. A good reputation is gained by having mined M of the last N blocks on the current chain. This parameter sets the M value for that test. (default: 14, maximum 26208)

\-mineridreputation\_n=&lt;n&gt;<a id=mineridreputationnltngt-wiki-anchor></a>
--------------------------

Miners who identify themselves using miner ID can accumulate certain priviledges over time by gaining a good reputation. A good reputation is gained by having mined M of the last N blocks on the current chain. This parameter sets the N value for that test. (default: 2016, maximum 26208)
