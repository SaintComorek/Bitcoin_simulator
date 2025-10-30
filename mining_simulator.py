import hashlib
import random


def hash_data(data):
    """Vytvorí MD5 hash z dát."""
    return hashlib.md5(str(data).encode()).hexdigest()


def mine_block(block_height, previous_hash, difficulty):
    """
    Simuluje ťaženie bloku s danou obtiažnosťou.
    
    Args:
        block_height: Výška bloku
        previous_hash: Hash predchádzajúceho bloku
        difficulty: Počet núl na začiatku hashu
    
    Returns:
        Dict s informáciami o bloku
    """
    # Vygeneruj náhodné dáta raz
    data_raw = random.randint(1000, 999999)
    data_hash = hash_data(data_raw)
    
    # Hľadaj správny nonce
    nonce = 0
    target = "0" * difficulty
    
    while True:
        # Hash = MD5(data_hash + previous_hash + nonce)
        block_content = data_hash + previous_hash + str(nonce)
        block_hash = hashlib.md5(block_content.encode()).hexdigest()
        
        if block_hash.startswith(target):
            return {
                'height': block_height,
                'hash': block_hash,
                'previous_hash': previous_hash,
                'data_hash': data_hash,
                'data_raw': data_raw,
                'nonce': nonce,
                'difficulty': difficulty
            }
        
        nonce += 1


def format_block(block):
    """Formátuje blok do požadovaného textového formátu."""
    prev_hash = block['previous_hash'] if block['previous_hash'] else '-'
    
    return f"""Výška bloku: {block['height']}
Hash bloku: {block['hash']}
Hash předchozího: {prev_hash}
Data: {block['data_hash']} -> Hash(Data RAW)
Data RAW: {block['data_raw']} -> (Random číslo)
Nonce: {block['nonce']}
Obtížnost: {block['difficulty']}"""


def main():
    """Hlavná funkcia - vyťaží bloky a zapíše ich do súboru."""
    blocks = []
    difficulties = [2, 2, 3, 4, 5, 6]  # Obtiažnosti pre 6 blokov (index 0-5)
    
    previous_hash = ""
    
    print("Začínam ťažbu blokov...")
    
    for i, difficulty in enumerate(difficulties):
        print(f"Ťažím blok {i} s obtiažnosťou {difficulty}...")
        
        block = mine_block(i, previous_hash, difficulty)
        blocks.append(block)
        
        previous_hash = block['hash']
        print(f"Blok {i} vyťažený! Hash: {block['hash']}, Nonce: {block['nonce']}")
    
    # Zápis do súboru
    output_file = "mined_blocks.txt"
    with open(output_file, 'w', encoding='utf-8') as f:
        for i, block in enumerate(blocks):
            f.write(format_block(block))
            if i < len(blocks) - 1:  # Pridaj prázdny riadok medzi bloky
                f.write("\n\n")
    
    print(f"\nVšetky bloky boli vyťažené a zapísané do súboru: {output_file}")


if __name__ == "__main__":
    main()
