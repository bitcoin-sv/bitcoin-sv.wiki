*   1 [Supported Platforms](#Supported-Platforms-wiki-anchor)
*   2 [Platform Related Issues](#Platform-Related-Issues-wiki-anchor)
    *   2.1 [CentOS 7](#CentOS-7-wiki-anchor)
        *   2.1.1 [The released bitcoind binary will not run on CentOS 7 (or Ubuntu 16.04)](#The-released-bitcoind-binary-will-not-run-on-CentOS-7-or-Ubuntu-1604-wiki-anchor)
        *   2.1.2 [boost update is not compatible with CentOS 7 runtime on default kernel](#boost-update-is-not-compatible-with-CentOS-7-runtime-on-default-kernel-wiki-anchor)
    *   2.2 [Mac OS](#Mac-OS-wiki-anchor)
        *   2.2.1 [Autotools build fails on mac because of missing dependency on GetRand() in libconsensus](#Autotools-build-fails-on-mac-because-of-missing-dependency-on-GetRand-in-libconsensus-wiki-anchor)
    *   2.3 [FreeBSD](#FreeBSD-wiki-anchor)

Supported Platforms<a id=Supported-Platforms-wiki-anchor></a>
===================

The hardware should satisfy the minimium system requirements. See [https://www.bitcoinsv.io/svnode#system-req](https://www.bitcoinsv.io/svnode#system-req).

Generally node software more than 3 releases old is not supported. As of Dec 2021, the following versions are supported: 1.0.8, 1.0.9, 1.0.10. Users of software older than this should are advised to upgrade their software to the latest release.

Binaries for Ubuntu 18.04 and CentOS 8 are available on [https://download.bitcoinsv.io/bitcoinsv/](https://download.bitcoinsv.io/bitcoinsv/).  The binaries may not work on other OS.

We may provide limited help, at our discretion, for partially supported platforms. If we are unable to provide a solution to your issues, you may be advised to move to a different or later platform.

  

The following table shows fully and partially supported platforms

|     |     |     |     |     |
| --- | --- | --- | --- | --- |
| **OS** | **Version** | **Compiler** | **Toolset** | **Level** |
| CentOS | 8   | gcc 8 | Autotools | Full Support |
| Ubuntu | 18.04 | gcc 7 | Autotools | Full Support |
| Ubuntu | 18.04 | gcc 7 | CMake | Full Support |
| Ubuntu | 20.04 | gcc 9 | Autotools | Full Support |
| Ubuntu | 20.04 | gcc 9 | CMake | Full Support |
| Debian | 10 (Buster) | gcc 9 | Autotools | Full Support |
| Windows | 10  | MSVC 14.20 (2019) | CMake | \*Partial Support |
| MacOS | 10  | clang 3 | CMake | \*Partial Support |

Supported versions have passed regression tests and built regularly on our CI server.

Note that folloiwing platforms are no longer supported.

*   Ubuntu 16.04 
*   clang on Ubuntu
*   CentOS 7

Platform Related Issues<a id=Platform-Related-Issues-wiki-anchor></a>
=======================

CentOS 7<a id=CentOS-7-wiki-anchor></a>
--------

CentOS 7 is no longer supported. Clients are advised to move to CentOS 8.

However specific problems are discussed below  

### The released bitcoind binary will not run on CentOS 7 (or Ubuntu 16.04)<a id=The-released-bitcoind-binary-will-not-run-on-CentOS-7-or-Ubuntu-1604-wiki-anchor></a>

This has been the case since the v0.2.2 release. Resolved in 1.0.8 (std::thread\_local replaced by boost::thread\_specific\_ptr&lt;&gt;)

### boost update is not compatible with CentOS 7 runtime on default kernel  <a id=boost-update-is-not-compatible-with-CentOS-7-runtime-on-default-kernel-wiki-anchor></a>

CentOS7 uses kernel version 3.10 which is a decade old and is incompatible with later boost versions. The solution below does not involve any bitcoind modifications.

1.  To update the CentOS 7 kernel, type  
        rpm --import https://www.elrepo.org/RPM-GPG-KEY-elrepo.org  
        rpm -Uvh [https://www.elrepo.org/elrepo-release-7.0-3.el7.elrepo.noarch](https://www.elrepo.org/elrepo-release-7.0-3.el7.elrepo.noarch.)  
        rpm yum --enablerepo=elrepo-kernel install kernel-ml  
      
    
2.   Reboot  
      
    
3.  To check that the correct kernel is now running, type  
        uname -msr

On _**DigitalOcean**_ the following steps are needed

1.  Check available kernel versions; type  
      
    awk -F\\' '$1=="menuentry " {print $2}' /etc/grub2.cfg  
      
    
2.  Replace the version in these files with the latest available version.  
         /boot/grub2/grubenv  
        grub2-set-default  
      
    
3.  Reboot.

Mac OS<a id=Mac-OS-wiki-anchor></a>
------

Mac OS is not a fully supported platform

### Autotools build fails on mac because of missing dependency on GetRand() in libconsensus<a id=Autotools-build-fails-on-mac-because-of-missing-dependency-on-GetRand-in-libconsensus-wiki-anchor></a>

Affects versions prior to 1.0.7. Users are advised to move to a later versions of SV Node.

FreeBSD<a id=FreeBSD-wiki-anchor></a>
-------

FreeBSD is not a supported platform. The following advice has been received and may be of assistance, but we make no claims about correctness and do not take any responsibility for any damage arising from its use.

*   Must use GCC (I used GCC 11, installed from packages).
*   Must link executables 'gcc11' and 'g++11' to 'gcc' and 'g++' respectively (eg "ln /usr/local/bin/gcc11 /usr/local/bin/gcc"), because some parts of the make process use a hardcoded compiler name, ignoring CC/CXX variables. An alternative is to manually edit the make files.
*   Boost must be compiled from scratch (source) with GCC 11. Prebuilt 1.72 FreeBSD package, presumably compiled with CLANG, causes link error.
*   Add #include &lt;mutex&gt; in txn\_recent\_rejects.cpp
*   Add #include &lt;mutex&gt; in txn\_util.h
*   Change vmtouch.cpp to fix error: invalid conversion from 'unsigned char\*' to 'char\*' \[nb I have not reviewed code safety or regression implications of this cast\]

```
    -      if (mincore(mem, len_of_range, mincore_array.data()) != 0) {
    +      if (mincore(mem, len_of_range, (char*)mincore_array.data()) != 0) {

```

*   When running, regular errors related to apparently buggy FreeBSD thread\_local implementation are written to stderr, e.g. "\_\_cxa\_thread\_call\_dtors: dtr 0x80274c750 from unloaded dso, skipping" . There is some discussion of this issue here: [bitcoind on freebsd prints "\_\_cxa\_thread\_call\_dtors: dtr 0x801a85a40 from unloaded dso, skipping" bitcoin/bitcoin#16055](https://github.com/bitcoin/bitcoin/issues/16055)
*   If wallet is support is included, link fails.

Sample config (some options are probably irrelevant, I just wanted the executable to build):

```
./configure CC=gcc11 CXX=g++11 PKG_CONFIG_PATH=/usr/local/libdata/pkgconfig/ LDFLAGS=-L/usr/local/lib/db5 CPPFLAGS="-I/usr/local/include/db5 -I/usr/local/include"    --with-incompatible-bdb --disable-dependency-tracking --disable-tests --without-miniupnpc --disable-wallet --disable-bench

```
