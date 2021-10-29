There can be a number of reasons for errors during initial block download.

## System Requirements
The most common errors are related to system requirements. You must meet the minimum specifications described [here](https://bitcoinsv.io/documentation/miners/system-requirements/).

Take particular note of the network connection speed. You will need a network connection with high capacity to download large blocks.

## Adding Connections to Known Good Peers
It can help to force the software to connect to known good peers. You can do this by adding `addnode=` lines to the configuration files. Some recommended nodes are:
```
addnode=206.189.104.98
addnode=159.65.152.200
addnode=104.248.245.82
addnode=167.99.92.186
addnode=206.189.81.233
addnode=178.128.232.188
```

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
A future version of the Bitcoin SV node software will contain something like this as a default setting.
