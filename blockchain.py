#Bibliotecas
from  hashlib import sha256
from datetime import datetime, timezone

class Blockchain:
    pass

    def __init__(self):
        self.blocks = []
        self.set_genesis_block() #iniciar o seu bloco gênesis

    def set_genesis_block(self):
        data ='Hello, World!'
        timestamp = datetime.now(timezone.utc).timestamp() #Data Hora do Momento
        prev_hash = 0
        index = 0
        self.hash_block(data, prev_hash, timestamp, index)


    '''
    Para implementar a função "self.hash_block", vamos precisar criar uma estrutura de repetição e implementar o hash do bloco, 
    verificando se ele já é valido antes de adicionar na cadeia de blocos.
    
    nonce, o mesmo nada mais é que um valor arbitrário, um número simples que será incrementado no decorrer do processo sempre que 
    um hash não for valido.
    '''
    def hash_block(self, data, prev_hash, timestamp, index):
        hash = ''
        nonce = 1

        while not self.is_hash_valid(hash):
            block = f'{data}:{timestamp}:{prev_hash}:{index}:{nonce}'
            hash = sha256(block.encode()).hexdigest()
            nonce += 1
        print('[nonce]', nonce)
        self.blocks.append(hash)

    def is_hash_valid(self, hash):
        return hash.startswith('0000')

    def get_last_hash(self):
       return self.blocks[-1]

    def add_new_block(self, data):
        index = len(self.blocks)
        prev_hash = self.get_last_hash()
        timestamp = datetime.now(timezone.utc).timestamp()
        self.hash_block(data, timestamp, prev_hash, index)


    def get_all_blocks(self):
        return self.blocks[:]


