There can be a number of reasons for errors during initial block download.

The most common errors are related to system requirements. You must meet the minimum specifications described [here](https://bitcoinsv.io/documentation/miners/system-requirements/).

## Bitcoin Cash nodes
Your node may initially be in a state where it is only connected to Bitcoin Cash nodes. This situation will resolve itself with time but it can be useful to speed up the process by preventing Bitcoin Cash nodes from connecting to your system. To do this, you can use the following lines in your bitcoin.conf file:
```
banclientua=bitcoin-cash-seeder
banclientua=bcash
banclientua=Bitcoin ABC
banclientua=Bitcoin Cash Node
banclientua=cashnodes.io
banclientua=bch-bu-seeder
banclientua=btc-seeder
```
A future version of the Bitcoin SV node software will contain something like as a default setting.
