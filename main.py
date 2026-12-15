'''
- File: main.py
- Author: Rafael Amorim (Institute of Physics, Federal University of Alagoas)
- Last Updated: 01-12-2026 (DD-MM-YYYY)
- License: MIT License (Copyright 2026-)
- Description: This program has the objective to execute a simulation of the Bennet-Brassard 1984 (BB84) quantum key distribution (QKD) algorithm.
'''

# LIBRARIES 

import numpy as np 
from typing import Tuple, List

# AUXILIARY FUNCTIONS

def measure(bit_received: Tuple[int, str], base: str) -> int: 
    """Measures a bit received in a certain base with a certain base.

    Args:
        bit_received (Tuple[int, str]): Bit to be measured. Has the structure (bit, base).
        base (str): Base chosen for measurement 

    Returns:
        int: Measured bit
    """
    # If bases are coincident, the bit measured is the bit received 
    if bit_received[1] == base:
        return int(bit_received[0])
    
    # If bases aren't coincident, the bit measured is either 0 or 1 with equal probability
    else: 
        return int(np.random.choice([0, 1]))


def produce_sequence_received_bits(bits_received: List[Tuple[int, str]], bob_bases: np.ndarray) -> List[Tuple[int, str]]:
    """Produces a sequence of measured bits from the received bits and the bases chosen by Bob.

    Args:
        bits_received (List[Tuple[int, str]]): List of (bit, basis) pairs sent by Alice
        bob_bases (np.ndarray): Array of bases chosen by Bob

    Returns:
        List[Tuple[int, str]]: List of (bit, basis) pairs measured by Bob
    """
    received_bits_bob = []
    
    for base_bob, (bit_alice, base_alice) in zip(bob_bases, bits_received): 
        bit_measured = measure((bit_alice, base_alice), base_bob)
        received_bits_bob.append(bit_measured)
        
    return list(zip(received_bits_bob, bob_bases))


def produce_sequence_sent_bits(bases: np.ndarray) -> List[Tuple[int, str]]:
    """Models the sequence of bits sent by Alice.

    Args:
        bases (np.ndarray): Sequence of bases chosen by Alice for bit encoding

    Returns:
        List[Tuple[int, str]]: List of (bit, basis) pairs sent by Alice
    """
    chosen_bits = [int(b) for b in np.random.choice([0, 1], size=len(bases))]
    
    return list(zip(chosen_bits, bases))


def choose_sequence_bases(password_size: int) -> np.ndarray:
    """Outputs a random sequence of bases of specified size.

    Args:
        password_size (int): Size of the expected final password

    Returns:
        np.ndarray: Sequence of bases
    """
    bases = ["orthogonal", "diagonal"]
    
    base_sequence = np.random.choice(bases, size=password_size * 2)
    return base_sequence


def produce_keyword(alice_bits: List[Tuple[int, str]], bob_bits: List[Tuple[int, str]]) -> str:
    """Compares the sent bits of Alice and measured bits of Bob to sift the shared keyword.

    Args:
        alice_bits (List[Tuple[int, str]]): List containing (bit, basis) pairs emitted by Alice
        bob_bits (List[Tuple[int, str]]): List containing (bit, basis) pairs measured by Bob

    Returns:
        str: Sifted shared password
    """
    keyword = []
    total_bits = 0 
    diff_bits = 0
    
    for (alice_bit, alice_base), (bob_bit, bob_base) in zip(alice_bits, bob_bits):
        if alice_bit == bob_bit:
            print(f"{alice_bit} {alice_base}    {bob_bit}   {bob_base} (V)")
            keyword.append(str(bob_bit))
            
        else:
            print(f"{alice_bit} {alice_base}    {bob_bit}   {bob_base} (F)")
            
            diff_bits += 1 
            
        total_bits += 1
            
            
    qber = diff_bits / total_bits
    return ("".join(keyword), qber)


# MAIN PROGRAM

def main(): 
    # Expected size of the final password
    size_password = 10
    
    # Alice and Bob choose their emission (Alice) and measurement (Bob) bases
    alice_bases = choose_sequence_bases(password_size=size_password)
    bob_bases = choose_sequence_bases(password_size=size_password)
    # Eva chooses their bases
    eva_bases = choose_sequence_bases(password_size=size_password)
    
    # Alice chooses the sequence of bits to be sent
    bits_sent = produce_sequence_sent_bits(bases=alice_bases)
    
    # Eva intercepts the bits sent by Alice
    bits_intercepted = produce_sequence_received_bits(bits_received=bits_sent, bob_bases=eva_bases)
    
    # Bob measures the bits sent by Eva
    bits_received = produce_sequence_received_bits(bits_received=bits_intercepted, bob_bases=bob_bases)
    
    # The final keyword is produced by comparison between the sent and received bits 
    shared_key, qber = produce_keyword(alice_bits=bits_sent, bob_bits=bits_received)
    print(f"\nSifted Key ({len(shared_key)} bits): {shared_key}")
    print(f"QBER: {qber}")

if __name__ == "__main__":
    main()