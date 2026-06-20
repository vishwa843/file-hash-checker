import hashlib

def generate_hash(file_bytes, algo="sha256"):
    h = hashlib.new(algo)
    h.update(file_bytes)
    return h.hexdigest()

def compare_hashes(generated, expected):
    return generated.strip().lower() == expected.strip().lower()