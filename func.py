import struct

def bytes_to_bits(data: bytes):
    bits = []
    for byte in data:
        for i in range(7, -1, -1):
            bits.append((byte >> i) & 1)
    return bits

def bits_to_bytes(bits: list[int]):
    byte_list = []
    for i in range(0, len(bits), 8):
        byte = bits[i: i+8]
        byte_value = 0
        for bit in byte:
            byte_value = (byte_value << 1) | bit
        byte_list.append(byte_value)
    return bytes(byte_list)

def create_header(size: int):
    header = struct.pack(">I", size)
    return header

def get_size_from_header(header):
    (size,) = struct.unpack(">I", header)
    return size
