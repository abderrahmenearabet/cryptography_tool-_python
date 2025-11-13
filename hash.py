import hashlib

#hash_object= hashlib.sha256(text.encode())
#hash_digest= hash_object.hexdigest()
#print("SHA hash of",text,"is :",hash_digest)

def hash_file(path_file):
    h = hashlib.sha256()
    with open(path_file,"rb") as file: 
        while True:
            chunk =file.read(1024)

            if chunk ==b"":
                break
            h.update(chunk)
    return h.hexdigest()    

def verify_integrity(file1, file2):
    hash1 = hash_file(file1)
    hash2 = hash_file(file2)

    print("\nChecking integrity between ", file1, " and ", file2)
    
    if hash1 == hash2:
        return "File is intact. No modifications have been made."
    return "File has been modified. Possibly unsafe."

if __name__== "__main__":
    print("SHA Hash of File is: ", hash_file(r"venv\sample_files\sample.txt"))
    print(verify_integrity(r"venv\sample_files\orpheus_l1.svg", r"venv\sample_files\orpheus_l2.svg"))
    print(verify_integrity(r"venv\sample_files\orpheus_l1.svg", r"venv\sample_files\orpheus_t.svg"))