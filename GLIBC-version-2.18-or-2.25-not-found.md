Versions 1.0.0 and higher of the Bitcoin SV node implementation require GLIBC version 2.25 or higher. Some older systems do not have this version available and updating the GLIBC library is not recommended.

Systems affected include:
* Ubuntu 16.04
* Centos 6 & 7

The software will fail when started, producing an error message like this: `bitcoind: /lib64/libc.so.6: version GLIBC_2.25' not found (required by bitcoind)`.

We are aware of this issue and will address it in a future release.

In the meantime, there are a couple of options available to work around this issue:

* Upgrade the operating system to a newer version
* Run a docker image of the software, for example https://hub.docker.com/r/bitcoinsv/bitcoin-sv
* A community member has provided the following notes on compiling on Centos 7 which may be of assistance: https://github.com/youngqqcn/QBlockChainNotes/blob/master/BTC%E7%B3%BB%E5%B1%B1%E5%AF%A8%E5%B8%81/7.%E7%BC%96%E8%AF%91BSV%E6%BA%90%E7%A0%81(v1.0.1).md
