from bitcoin.core import Hash, lx, b2x
from bitcoin.rpc import RawProxy
import struct
 
p = RawProxy(service_url=f"")
 
blockheight = int(input("Select block to check: "))
 
blockhash = p.getblockhash(blockheight)
 
block = p.getblock(blockhash)
 
header_hex = (
    struct.pack("<L", block['version']) +
    lx(block['previousblockhash']) +
    lx(block['merkleroot']) +
    struct.pack("<L", block['time']) +
    struct.pack("<L", int(block['bits'], 16)) +
    struct.pack("<L", block['nonce'])
)
 
computed_block_hash = Hash(header_hex)
computed_hash_hex = b2x(computed_block_hash[::-1])
 
if computed_hash_hex == blockhash:
    print("✅ Hash is correct.")
else:
    print("❌ Hash mismatch!")