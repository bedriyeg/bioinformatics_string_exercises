"""
***** String Manipulation Exercises *****

Author: Bedriye Gencer
Date: 2025-10-19
Description:
This Python script contains exercises for practicing string manipulation
techniques with DNA/RNA sequences, including slicing, replacing,
counting, finding motifs, reverse complement, and RNA transcription.
Exercise questions are obtained from Python for Biologists course by Hüseyin Koçak, University of Miami
and Başar Koç, Stetson University. (https://www.pythonforbiologists.org/)

*********************<3******************
#1. Codons in a list

zika_DNA = "agttgttgatctgtg"
print(zika_DNA)
codon1 = zika_DNA[:3] #slicing the string to get each 5 codons
codon2 = zika_DNA[3:6]
codon3 = zika_DNA[6:9]
codon4 = zika_DNA[9:12]
codon5 = zika_DNA[12:15]
codons = [codon1, codon2, codon3, codon4, codon5]
print(f"Zika_DNA codons are: ", "\t".join(codons)) #printing the codon list as a string with tab spaces in between

#2. Fore-and-aft

BRAC2_gene = 'gggtgcgacg attcattgtt ttcggacaag tggataggca accactaccg gtggattgtc'
BRAC2_gene = BRAC2_gene.replace(" ","") #removing the spaces in the gene string
first_three = [BRAC2_gene[:3], BRAC2_gene[3:6], BRAC2_gene[6:9]] #slicing the string to get first three codons
last_three = [BRAC2_gene[-1:-4:-1], BRAC2_gene[-4:-7:-1], BRAC2_gene[-7:-10:-1]] #slicing the string to get last three codons in reverse order
last_three.reverse() #reversing the last three codons to get them in correct order

print("First three codons of the BRAC2 gene are:"," ".join(first_three))
print("Last three codons of the BRAC2 gene are:"," ".join(last_three))

#3. Finding motifs

DNA_seq = 'GACGTCGCCAGAGAggcataTAACGATAtgacacagagagagcaGAGACAAGT'
DNA_seq_lower = DNA_seq.lower() #normalizing to lowercase
lower_seq = 'agag'
is_in = lower_seq in DNA_seq_lower  #checking if the motif is in the sequence
print(lower_seq, "is in", DNA_seq_lower, ":", is_in) #printing the result

numbers_of_repeat = DNA_seq_lower.count(lower_seq) #counting the number of times the motif is repeated
print(lower_seq, "is repeated in", DNA_seq_lower, numbers_of_repeat, "times.") #printing the result

first_index = DNA_seq_lower.find(lower_seq) #finding the first index of the motif
print("first appearence index of", lower_seq, "in", DNA_seq_lower, "is", first_index)

last_index = DNA_seq_lower.rfind(lower_seq) #finding the last index of the motif
print("last appearence index of", lower_seq, "in", DNA_seq_lower, "is", last_index)
print("Numbers of nucleotides in between:", last_index - (first_index+4)) #calculating the number of nucleotides in between


#4. Reverse complement
seq = "GACGTCGCCAGAGAggcataTAACGATAtgacacagagagagcaGAGACAAGT"
print("Original sequence is: 5'", seq, "3'")
seq_reverse = seq[::-1] #reversing the sequence
print("Reversed sequence is: 3'", seq_reverse, "5'")
complement = seq_reverse.maketrans("ATGCatgc", "TACGtacg") #making the complement translation table
seq_reverse_complement = seq_reverse.translate(complement) #getting the reverse complement sequence
print("Reverse complement sequence is: 5'", seq_reverse_complement, "3'")

#5. DNA to RNA

dna = "AGCTACTATCAGCAacgatATGCTATAacagtctaATCGATCGTA"
print("Original DNA sequence is: 5'", dna, "3'")
rna = dna.replace("T","U").replace("t","u") #replacing T with U to transcribe RNA
print("RNA sequence is \t: 5'", rna, "3'")

#6. Counting base pairs
BRAC2_gene = "gggtgcgacg attcattgtt ttcggacaag tggataggca accactaccg gtggattgtc "
print(f"BRAC2 gene is \t\t: 5' {BRAC2_gene} 3'")

BRAC2_gene = BRAC2_gene.replace(" ","").lower() #removing spaces and normalizing to lowercase
total_bases = len(BRAC2_gene) #calculating total number of bases
num_a = BRAC2_gene.count("a") #counting number of adenine bases
percent_a = (num_a / total_bases) * 100  #calculating percentage of adenine bases and doing the same for each base
num_t = BRAC2_gene.count("t")
percent_t = (num_t / total_bases) * 100
num_c = BRAC2_gene.count("c")
percent_c = (num_c / total_bases) * 100
num_g = BRAC2_gene.count("g")
percent_g = (num_g / total_bases) * 100

print(f"Total number of bases in BRAC2 gene is: {total_bases}")
print(f"Adenine percentage \t: {percent_a:.2f}%") #printing the percentages with 2 decimal points for each base
print(f"Thymine percentage \t: {percent_t:.2f}%")
print(f"Cytosine percentage \t: {percent_c:.2f}%")
print(f"Guanine percentage \t: {percent_g:.2f}%")


#7. Modifying strings
BRAC2_seq = "gggtgcgacgattcattgttttcggacaag"
BRAC2_seq = BRAC2_seq.lower() #normalizing to lowercase
print("Original BRAC' sequence is \t\t: 5'", BRAC2_seq, "3'")

g_index_4 = BRAC2_seq.find("g", 4) #finding the index of 4th g
t_index_4 = BRAC2_seq.find("t", 4) #finding the index of 4th t
BRAC2_seq = list(BRAC2_seq) #converting the string to a list to be able to modify
BRAC2_seq[g_index_4] = "a"  #mutating the 4th g to a
BRAC2_seq.pop(t_index_4) #deleting the 4th t 
BRAC2_seq = "".join(BRAC2_seq) #joining the list back to string
print("Mutated sequence of BRAC2 gene is \t: 5'", BRAC2_seq, "3'")

"""