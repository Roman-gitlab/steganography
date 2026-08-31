from PIL import Image
import func

def encode(image_path, secret_path, output_path):
    img = Image.open(image_path)
    img = img.convert("RGB")
    width, height = img.size
    max = width * height * 3

    with open(secret_path, "rb") as file:
        secret = file.read()

    header = func.create_header(len(secret))
    info = func.bytes_to_bits(header + secret)

    img_bytes = bytearray(img.tobytes())
    if len(info) <= max:
        for i, bit in enumerate(info):
            img_bytes[i] = (img_bytes[i] & ~1) | bit

        img = Image.frombytes("RGB", img.size, bytes(img_bytes))
        img.save(output_path, format="PNG")
    else:
        raise ValueError("File is too big for this image")

def decode(image_path, output_path):
    img = Image.open(image_path)
    img = img.convert("RGB")
    width, height = img.size
    img_bytes = bytearray(img.tobytes())

    if len(img_bytes) < 32: raise ValueError("Image is too small to contain a header")

    header = []
    for i in range(32):
        bit = img_bytes[i] & 1
        header.append(bit)
    header = func.bits_to_bytes(header)

    size = func.get_size_from_header(header)
    if size * 8 > (width * height * 3) - 32: raise ValueError("This photo doesn't contain secret")
    secret = []
    for i in range(32, 32 + (size * 8) ):
        bit = img_bytes[i] & 1
        secret.append(bit)
    secret = func.bits_to_bytes(secret)

    with open(output_path, "wb") as file:
        file.write(secret)
