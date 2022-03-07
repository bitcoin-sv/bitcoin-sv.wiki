Article reproduced from [https://www.bitpost.app/u/hashrabbit/how-to-fix-block-database-errors-when-running-a-bsv-node-E4UjN97](https://www.bitpost.app/u/hashrabbit/how-to-fix-block-database-errors-when-running-a-bsv-node-E4UjN97) ![hashrabbit](https://data.bitpost.app/avatar/e08f784f-b1d2-4783-b365-09de94bb5d10/w64.jpg?v=1630093206)

2 months ago by [hashrabbit](https://www.bitpost.app/u/hashrabbit)

In Brief
--------

Sometimes, starting up a BSV node that’s been running in prune mode fails with the following error:

```
Error loading block database.
Please restart with -reindex or -reindex-chainstate to recover.
```

When running on the scaling testnet, reindexing could involve re-downloading terabytes or more of block data. If there really is corruption in your block database, this is unavoidable. However, sometimes the problem is fixable without re-downloading any blocks at all!

The Background
--------------

The problem can be observed on a BSV node running version 1.0.8, available [**here**](https://download.bitcoinsv.io/bitcoinsv/).

In our case the node uses a config file which sets the chain to the scaling testnet (STN). Since STN’s goal is to test scaling very large blocks, the resulting blockchain takes up several terabytes. To manage this, we set the `prune` level and only keep full blocks on disk up to 500 gigs.

```
# Example from btc.conf
# Prune for very large blockchains - max disk size 500 gigs
prune=100000
```

The problem
-----------

For unclear reasons, stopping the node sometimes leaves its database and on-disk filesystem blocks in an inconsistent state. It seems that the edge of the pruned blocks has an off-by-one error- the block index database (which keeps block headers and status flags about each block) indicates we hold all the way back to block N on disk, but the FS only keeps back to block N+1. When restarting the node, all filesystem blocks referenced by the database are scanned, and an error is thrown for the missing FS block N.

For example, the directory in stn/blocks looks like:

```
> ls stn/blocks
blk11961.dat rev11961.dat
blk11962.dat rev11962.dat
blk11963.dat rev11963.dat
blk11964.dat rev11964.dat
blk11965.dat rev11965.dat ...
```

And the error is reported looks like:

```
[main] Checking all blk files are present...
[main] Unable to open file stn/blocks/blk11960.dat
[main] : Error loading block database.
Please restart with -reindex or -reindex-chainstate to recover.
```

The solutions
-------------

### Option 1: Re-indexing

As mentioned in the error message, we can run again with `-reindex` or `-reindex-chainstate`. But neither option is helpful. Since the issue lies in the block index database (it references block 11960 on disk which got pruned away), rebuilding the chainstate (which handles the UTXO set) does not solve the issue, so `-reindex-chainstate` doesn’t help.

Unfortunately, `-reindex` doesn’t work for pruned nodes- it requires the entire blockchain to reside on disk. So attempting to reindex will merely start re-syncing a fresh blockchain from the genesis block- the nuclear option, and one we can avoid!

### Option 2: Restoring from backups

An easy solution is to simply recover the offending block\*.dat from another node, or keep a rolling backup of recently-pruned FS blocks.This requires access to another node (one which also covers at least up to the offending block), or a careful backup of the `blocks/` directory, since block files continually get updated and/or pruned.

However, when applying this technique, we see an interesting phenomenon: the missing block, recovered just to pass the startup consistency check, is immediately re-pruned anyway! So while this solution works, it also highlights the root of the problem:the block truly shouldn’t need to be present at all, but somewhere in the block index db a stale reference is requiring it.

### Option 3: Fixing the stale reference

This leads us to the last solution: removing the offending stale reference from the block index DB. To do this, we need to understand the DB schema and how blocks are serialized from the node to the DB.

The DB used for the block indices is leveldb, which acts as a sorted key-value byte store.  
We can inspect the DB using a leveldb tool like python’s `plyvel` library.

###### 🚨 NOTE: It is _strongly_ recommended to back up your leveldb database before inspecting or modifying it, as data loss is always just a typo away

```
# Ex: Open a leveldb database

import plyvel
db = plyvel.DB("path/to/bsv/block/index", compression=None)
```

Note above, we explicitly set `compression=None`. By default, plyvel (and most leveldb libraries) use [Snappy](https://en.wikipedia.org/wiki/Snappy_(compression)) compression to compress data on disk. But importantly, the BSV node does not- it explicitly uses no compression when writing blocks. And when reading blocks, its version of LevelDB often fails to uncompress data- possibly from using an incompatible `Snappy` version.

In any case, we should always operate with no compression when working with BSV data in leveldb. If you do accidentally add compressed data, plyvel has a mechanism for batch writing records. You can re-open the database with no compression, read then write any entry back to itself in a batch, and end up with uncompressed datablocks parsable by BSV.

Now that we have access to the database, we should take note of the several different kinds of key/value entries in BSV. The entries we’re concerned with are the block indices.

Block indices are stored with a key prefix `b` (0x62 hex) followed by the hash of the block.

(Note, the hash is stored little-endian).  
For example the block index with hash `000000001b6d3e395c14fac4cd414813ca34141dc713e30bf2ec1617175984d3` would be stored as a bytestring key `0x62d38459171716ecf20be313c71d1434ca134841cdc4fa145c393e6d1b00000000`

```
# Ex: Fetch the value stored for block hash 000000001b6d3e395c14fac4cd414813ca34141dc713e30bf2ec1617175984d3

key = bytes.fromhex('62d38459171716ecf20be313c71d1434ca134841cdc4fa145c393e6d1b00000000')
value = db.get(key)
```

The value stored at that key is in the following serialization format:

| Size | Description |
| --- | --- |
| Size | Description |
| --- | --- |
| 4 bytes | CLIENT\_VERSION |
|     | A version tag for the BSV node version which serialized this block |
| Variable | nHeight |
|     | The height of the block. |
| Variable | nStatus |
|     | A bitmask for flags describing the status of the block index. |
| Variable | nTx |
|     | The number of transactions in the block |
| (optional) Variable | nFile |
|     | The corresponding disk file number holding transaction and undo data for the block. |
| (optional) Variable | nDataPos |
|     | The byte offset within the disk data file where the transaction data begins. |
| (optional) Variable | nUndoPos |
|     | The byte offset within the disk undo file where the undo data begins. |
| 80 bytes | blockHeader |
|     | in order: nVersion, prev block hash, merkle root, nTime, nBits, nonce |
| (optional) Variable | nDiskBlockMetaData |
|     | Additional metadata about the block |

The layout of the entry depends on the flags set in nStatus, which looks like this:

```
bit:    8  7  6  5  4  3  2  1  0
        |  |  |  |  |  |  *  *  * Validity enum (3 bits wide)
        |  |  |  |  |  * nHasData flag
        |  |  |  |  * nHasUndo flag
        |  |  |  * Invalid flag
        |  |  * Invalid parent flag
        |  * nHasDiskBlockMetaData flag
        * nSoftRejected flag
```

Of these flags, two are relevant to the task of finding stale filesystem references. `nHasData` indicates a `blkN.dat` file exists, and `nHasUndo` indicates a `revN.dat` file exists. Blocks that have either these flags set indicate that they also have an `nFile` field, which determines the N in `blkN.dat`, as well as data position/undo position information for the block within the file.

Our ultimate goal is to find the block with the offending stale nFile (such as 11960 in the startup error `[main] Unable to open file stn/blocks/blk11960.dat`), and update its entry by clearing the nHasData/nHasUndo flags and removing the equivalent following nFile/nDataPos/nUndoPos fields. Status flag helpers are given in the code reference below <sup id=”a1”>[1](https://www.bitpost.app/u/hashrabbit/how-to-fix-block-database-errors-when-running-a-bsv-node-E4UjN97#f1)</sup>.

The last wrinkle to the puzzle is the encoding of variable-length fields. BSV uses a special base-128 encoding scheme. The variable length is determined similar to utf8, where the leading bit in each byte tells us if more bytes are coming. The remaining 7 bits represent (1 plus) a scalar multiple of progressively smaller powers of 128. The last byte in the sequence starts with a leading 0 bit, and simply represents its given value, such that the sum of all bytes adds up to the number being encoded.

**It’s easiest to grasp with an example:**

Take the encoded byte sequence `10101110 11001100 01110001` (in hex `0xaecc71`).  
Notice all the non-terminal bytes start with the leading 1-bit, and the last byte starts with a leading 0-bit.  
This confirms it’s a valid variable-length integer. Let’s decode this sequence.

To start, examining the bytes while ignoring the leading bits gives us: `_0101110 _1001100 _1110001` Treated as a number, each bytes-place represents a factor of a power of 128.  
This is similar to how we treat numbers in base 10, where each digit represents a factor of a power of 10. A number like 568 in base 10 really represents the sum of three terms, `10^2 * 5` + `10^1 * 6` + `10^0 * 8`. Similarly, the byte sequence above represents the sum of three powers of 128. Next we decode each byte to find the factor it represents.

Numbers are never encoded with a _non-terminal byte_ of 0. If we encounter a so-called 0-term while encoding, a borrow is made from the next larger term to cover it. Again, using base-10 as a simpler example, a number like 309 would not encoded plainly as its factors `10^2 * 3`, `10^1 * 0`, `10^0 * 9`, but as `10^2 * 2`, `10^1 * 10`, `10^0 * 9`, with the middle term borrowing a power of 10 from the next higher term.

This sets the range of possible values for each non-terminal factor to 1-128, which can be stored in the first 7 bits as 0-127, keeping the high bit free to represent variable length. When encoding, we subtract 1 from each non-terminal factor to bring the range 1-128 down to 0-127. So to decode, we subsequently add 1 back.

Decoding each byte, with 1 added to each non-terminal byte, we’re left with: `_0101111 _1001101 _1110001`. or `128^2 * 47`, `128^1 * 77`, `128^0 * 113`. Note, the last byte is unchanged from the start. This is intentionally different from the rest to allow small numbers 0-127 to be simply encoded as their literal single byte value, much like how utf8 “encodes” ascii bytes.

Finally, summing all the terms together gives us the decoded number **780017**.  
So the varint-encoded hexstring ‘aecc71’ decodes to the integer 780017, and vice versa.  
An example implementation of encoding/decoding is included in the code reference below &lt;sup id=”a2”&gt;[2](https://www.bitpost.app/u/hashrabbit/how-to-fix-block-database-errors-when-running-a-bsv-node-E4UjN97#f2)&lt;/sup&gt;.

With that, we have all the knowledge we need to perform the manual pruning of the stale reference block.

### The method

The process is as follows:

*   Filter &lt;sup id=”a3”&gt;[3](https://www.bitpost.app/u/hashrabbit/how-to-fix-block-database-errors-when-running-a-bsv-node-E4UjN97#f3)&lt;/sup&gt; the leveldb kv entries for those which:
    *   represent blocks
    *   which reference disk files
    *   whose file number matches the missing nfile we want to prune
*   And for each filtered entry, construct a new pruned value &lt;sup id=”a4”&gt;[4](https://www.bitpost.app/u/hashrabbit/how-to-fix-block-database-errors-when-running-a-bsv-node-E4UjN97#f4)&lt;/sup&gt; with:
    *   the hasData and hasUndo status flags unset and
    *   the optional nFile, nDataPos, and nUndoPos fields removed

```
import plyvel
db = plyvel.DB("path/to/bsv/blocks/index", compression=None)

# Example stale file we want to prune
stale_fileno = 13616

# Find culprit stale blocks
stale_blocks = list(filter(is_block_with_stale_fileno(stale_fileno), db))
(stale_key, stale_value) = stale_blocks[0]
fresh_value = clear_nfile(stale_value)
```

So an example stale block value (in hex) such as:

```
af93cb60df5d801dd3d370e93008080000002080b1727efab1cb28d644fa42bd13a90970109b022dabe5b53a27a81e0000000092f08a523eeb257d7992d8edc8c0e91ff769ea7fbb8defca76c06b42151e18b1829bf960d67b211c84578939c097fc4ddcadafab66f83a2aa4a3e7d1742f0c11724d1f1b2456e7d5c805438ac234701000000000
```

Translates to:

```
af 93 cb 60 # Client version
df 5d       # Block height: 12381
80 1d       # status flags (nData and nUndo set)
d3 d3 70    # Number of tx: 1,387,120
e9 30       # nFile: 13616
08          # nDataPos: 8
08          # nUndoPos: 8

# Block header...
00 00 00 20 80 b1 72 7e fa b1 cb 28 d6 44 fa 42 bd 13 a9 09 70 10 9b 02 2d ab e5 b5 3a 27 a8 1e 00 00 00 00 92 f0 8a 52 3e eb 25 7d 79 92 d8 ed c8 c0 e9 1f f7 69 ea 7f bb 8d ef ca 76 c0 6b 42 15 1e 18 b1 82 9b f9 60 d6 7b 21 1c 84 57 89 39

# nDiskBlockMetaData...
c0 97 fc 4d dc ad af ab 66 f8 3a 2a a4 a3 e7 d1 74 2f 0c 11 72 4d 1f 1b 24 56 e7 d5 c8 05 43 8a c2 34 70 10 00 00 00 00
```

And the corresponding modified fresh block value (in hex) would be:

```
af93cb60df5d8005d3d3700000002080b1727efab1cb28d644fa42bd13a90970109b022dabe5b53a27a81e0000000092f08a523eeb257d7992d8edc8c0e91ff769ea7fbb8defca76c06b42151e18b1829bf960d67b211c84578939c097fc4ddcadafab66f83a2aa4a3e7d1742f0c11724d1f1b2456e7d5c805438ac234701000000000
```

Which translates to:

```
af 93 cb 60 # Client version
df 5d       # Block height: 12381
80 05       # status flags (nData and nUndo not set)
d3 d3 70    # Number of tx: 1,387,120

# Block header...
00 00 00 20 80 b1 72 7e fa b1 cb 28 d6 44 fa 42 bd 13 a9 09 70 10 9b 02 2d ab e5 b5 3a 27 a8 1e 00 00 00 00 92 f0 8a 52 3e eb 25 7d 79 92 d8 ed c8 c0 e9 1f f7 69 ea 7f bb 8d ef ca 76 c0 6b 42 15 1e 18 b1 82 9b f9 60 d6 7b 21 1c 84 57 89 39

# nDiskBlockMetaData...
c0 97 fc 4d dc ad af ab 66 f8 3a 2a a4 a3 e7 d1 74 2f 0c 11 72 4d 1f 1b 24 56 e7 d5 c8 05 43 8a c2 34 70 10 00 00 00 00
```

The final step is to write back the new value to the database

###### 🚨 NOTE: Once again it is _strongly_ recommended to back up your leveldb database before modifying it, as data loss is always just a typo away

```
db.put(stale_key, fresh_value)
db.close()
```

With no more stale references to the pruned disk blocks, starting up the node should verify as expected! If more than one stale reference exists, the process above can be repeated for each new offending file number. In the case of data corruption, there may be no choice but to recover from backups or reindex the entire blockchain, but otherwise this should save many hours and many terabytes of headaches.

Code Reference
--------------

1

```
  def flags_include_nfile(status_flags):
      return flags_include_data(status_flags) | flags_include_undo(status_flags)

  def flags_include_data(status_flags):
      has_data = 0x08
      return (status_flags & has_data) > 0

  def flags_include_undo(status_flags):
      has_undo = 0x10
      return (status_flags & has_undo) > 0

  def flags_minus_nfile(status_flags):
      has_data = 0x08
      has_undo = 0x10
      has_nfile = has_data | has_undo
      return (status_flags | has_nfile) ^ has_nfile
```

2

```
  # Given a hex string, parse the leading varint
  # Returns a pair of the remaining hexstring and either the parsed value or None if invalid
    def parse_varint(hexstring):
        def sum_terms(factors, remainder):
            sum = remainder
            for n, factor in enumerate(reversed(factors)):
                sum += (128 ** (n+1)) * factor
            return sum
      def _parse_varint(hexstring, terms):
          if len(hexstring) < 2:
              return (hexstring, None)
          value = int('0x' + hexstring[:2], 16)
          if value < 128:
              return (hexstring[2:], sum_terms(terms, value))
          decoded_value = value - 127
          terms.append(decoded_value)
          return _parse_varint(hexstring[2:], terms)
      return _parse_varint(hexstring, [])
```

```
  >>> parse_varint("aecc71")
  ('', 780017)
```

```
  # Given a number, encode it as a varint
  # Returns the hexstring representing the encoded varint, or None if invalid
  def encode_varint(number):
      if (number < 128):
          return f"{number:02x}"

      import math
      # Break down the number into powers of 128.
      # Return a list of the factors of each power, and the zeroth power remainder
      # For example, 163967 = 10 * 128^2 + 0 * 128^1 + 127 * 128^0
      # Thus find_terms(163967) = ([10, 0], 127)
      def find_terms(number):
          term_count = math.floor(math.log(number, 128))
          (terms, remainder) = _find_terms(term_count, number, [])
          return (terms, remainder)
      def _find_terms(nth_term, remainder, terms):
          if nth_term == 0:
              return (terms, remainder)
          factor = remainder // (128**nth_term)
          return _find_terms(nth_term - 1, remainder - factor * 128**nth_term, terms + [factor])

      # Balances terms so that no empty terms exist
      # Whenever an empty term is found, it gets filled by borrowing from the nearest bigger term
      def balance_terms(terms):
          return _balance_terms(terms, 0, [])
      def _balance_terms(terms, borrow_request, balanced_terms):
          if len(terms) == 0:
              return balanced_terms
          term = terms[-1]
          if borrow_request > 0:
              term -= 1
              balanced_terms.insert(0, borrow_request)
          if term <= 0:
              return _balance_terms(terms[:-1], 128 + term, balanced_terms)
          else:
              balanced_terms.insert(0, term)
              return _balance_terms(terms[:-1], 0, balanced_terms)

      def encode_terms(terms, remainder):
          hexstring = ""
          for term in terms:
             hexstring += f"{term + 127:02x}"
          hexstring += f"{remainder:02x}"
          return hexstring

      (terms, remainder) = find_terms(number)
      balanced_terms = balance_terms(terms)
      return encode_terms(balanced_terms, remainder)
```

```
  >>> encode_varint(780017)
  'aecc71'
```

3

```
  # Predicate for kv entries which are blocks referencing the given fileno on disk
  def is_block_with_stale_fileno(fileno):
      return lambda kv: is_block(kv) and has_file(kv) and refs_fileno(kv,fileno)

  # Test if entry is a block
  def is_block(kv):
      import re
      return re.match(b"^b.*", kv[0]) != None

  # Test if entry references on-disk files
  def has_file(kv):
      data = kv[1].hex()
      # Trim CLIENT_VERSION
      trimmed = data[8:]
      # Trim varint nheight
      (trimmed, _nheight) = parse_varint(trimmed)
      # Parse varint nstatus
      (trimmed, nstatus_flags) = parse_varint(trimmed)
      return flags_include_nfile(nstatus_flags)

  # Test if entry file reference matches target file number
  def refs_fileno(kv, fileno):
      data = kv[1].hex()
      # Trim CLIENT_VERSION
      trimmed = data[8:]
      # Trim varint nheight
      (trimmed, _nheight) = parse_varint(trimmed)
      # Trim varint nstatus
      (trimmed, _nstatus_flags) = parse_varint(trimmed)
      # Trim varint nTx
      (trimmed, _ntx) = parse_varint(trimmed)
      # Parse nfile
      (_trimmed, nfile) = parse_varint(trimmed)
      return nfile == fileno
```

4

```
  def clear_nfile(bytes):
      data = bytes.hex()
      # Trim CLIENT_VERSION
      trimmed = data[8:]

      # Trim varint nheight
      (trimmed, _nheight) = parse_varint(trimmed)
      len_up_to_flags = len(data) - len(trimmed)

      # Parse varint nstatus
      (trimmed, old_status_flags) = parse_varint(trimmed)

      len_past_flags = len(data) - len(trimmed)

      # Modify nstatus
      new_status_flags = encode_varint(flags_minus_nfile(old_status_flags))

      # Trim varint nTx
      (trimmed, _ntx) = parse_varint(trimmed)

      len_up_to_file_data = len(data) - len(trimmed)

      # Trim varint nfile
      (trimmed, _nfile) = parse_varint(trimmed)
      # Trim varint nDataPos if present
      if flags_include_data(old_status_flags):
          (trimmed, _nDataPos) = parse_varint(trimmed)
      # Trim varint nUndoPos if present
      if flags_include_undo(old_status_flags):
          (trimmed, _nUndoPos) = parse_varint(trimmed)

      len_past_file_data = len(data) - len(trimmed)

      updated = data[:len_up_to_flags]
      updated += new_status_flags
      updated += data[len_past_flags:len_up_to_file_data]
      updated += data[len_past_file_data:]

      return bytes.fromhex(updated) 
```
