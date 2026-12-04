def dna_to_rna(dna):
    rna = []
    for dna in dna:
        if dna == "T":
            rna.append("U")
        else:
            rna.append(dna)      
    return ''.join(rna)
​