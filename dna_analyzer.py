
def transcribe_dna(dna_seq):
  #converts Dna to mRNA by replacing thymine with uracil
  dna=dna_seq.upper().strip()
  return dna.replace('T','U')
#dictionary for codon
RNA_CODE = {
    'UUA':'L', 'UUG':'L', 'UCU':'S', 'UCC':'S', 'UCA':'S', 'UCG':'S',
    'UAU':'Y', 'UAC':'Y', 'UAA':'_', 'UAG':'_', 'UGU':'C', 'UGC':'C',
    'UGA':'_', 'UGG':'W', 'CUU':'L', 'CUC':'L', 'CUA':'L', 'CUG':'L',
    'CCU':'P', 'CCC':'P', 'CCA':'P', 'CCG':'P', 'CAU':'H', 'CAC':'H',
    'CAA':'Q', 'CAG':'Q', 'CGU':'R', 'CGC':'R', 'CGA':'R', 'CGG':'R',
    'AUU':'I', 'AUC':'I', 'AUA':'I', 'AUG':'M', 'ACU':'T', 'ACC':'T',
    'ACA':'T', 'ACG':'T', 'AAU':'N', 'AAC':'N', 'AAA':'K', 'AAG':'K',
    'AGU':'S', 'AGC':'S', 'AGA':'R', 'AGG':'R', 'GUU':'V', 'GUC':'V',
    'GUA':'V', 'GUG':'V', 'GCU':'A', 'GCC':'A', 'GCA':'A', 'GCG':'A',
    'GAU':'D', 'GAC':'D', 'GAA':'E', 'GAG':'E', 'GGU':'G', 'GGC':'G',
    'GGA':'G', 'GGG':'G', 'UUU':F ,  'UUC':F
}
#translation
def translate_rna(mrna_seq):
  protein=[]
  for i in range(0,len(mrna_seq),3):
    codon=mrna_seq[i:i+3]
    amino_acid=RNA_CODE.get(codon,"X")
    if amino_acid=='_':
      break          #stop codon
    protein.append(amino_acid)
  return  "".join(protein)

dna_input=input("Enter a dna sequence(eg:ATGC) :")
#1.Transcription
mrna_seq=transcribe_dna(dna_input)
print(f"Original DNA sequence: {dna_input}")
print(f"mRNA sequence: {mrna_seq}")
#2.Translation
protein=translate_rna(mrna_seq)
print(f"the Translated protein: {protein}")

