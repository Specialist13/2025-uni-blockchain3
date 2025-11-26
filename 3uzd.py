from bitcoin.rpc import RawProxy
 
p = RawProxy(service_url=f"")
 
txid = "4410c8d14ff9f87ceeed1d65cb58e7c7b2422b2d7529afc675208ce2ce09ed7d"
 
raw_tx = p.getrawtransaction(txid)
 
decoded_tx = p.decoderawtransaction(raw_tx)
 
payed = 0
 
for inp in decoded_tx['vin']:
    prev_txid = inp['txid']
    prev_index = inp['vout']
 
    raw_prev_tx = p.getrawtransaction(prev_txid)
 
    decoded_prev_tx = p.decoderawtransaction(raw_prev_tx)
 
    payed += decoded_prev_tx['vout'][prev_index]['value']
 
received = 0
 
for outp in decoded_tx['vout']:
    received += outp['value']
 
fee = payed - received
 
print(f"The fee for transaction {txid} was {fee} BTC")