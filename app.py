import streamlit as st 
st.title("BIOTOOLKIT") 

#----------------------------Fasta file parsing function --------------------------------

def file_parser(file):
    
    content=file.read().decode("utf-8") 
    st.write("file uploaded sucessfully") 
    seq=content.splitlines() 
    seq1=seq[1:] 
    new="" 
    for line in seq1: 
        new=new+line.strip()
    return(new)
    
#----------------------------To count GC content --------------------------------------------   

def gc_count(new):
    if file is not None:
        g=new.count("G") 
        c=new.count("C") 
        return(((g+c)/len(new))*100)
    
#---------------------------To transcribe DNA function---------------------------------------------

def trans(new):
    rna="" 
    for i in range(0,len(new)): 
        if(new[i]=="A"): 
            rna=rna+"U" 
        if(new[i]=="T"): 
            rna=rna+"A" 
        if(new[i]=="G"): 
            rna=rna+"C" 
                
        if(new[i]=="C"): 
            rna=rna+"G" 
    return(rna)  

#-------------------------To translate DNA function-----------------------------------

def translate(new):
    rna="" 
    for i in range(0,len(new)): 
        if(new[i]=="A"): 
            rna=rna+"U" 
        if(new[i]=="T"): 
            rna=rna+"A" 
        if(new[i]=="G"): 
            rna=rna+"C" 
                
        if(new[i]=="C"): 
            rna=rna+"G" 
    rna_codon= {"UUU" : "F", "CUU" : "L", "AUU" : "I", "GUU" : "V", "UUC" : "F", "CUC" : "L", "AUC" : "I", "GUC" : "V", "UUA" : "L", "CUA" : "L", "AUA" : "I", "GUA" : "V", "UUG" : "L", "CUG" : "L", "AUG" : "M", "GUG" : "V",
                          "UCU" : "S", "CCU" : "P", "ACU" : "T", "GCU" : "A", "UCC" : "S", "CCC" : "P", "ACC" : "T", "GCC" : "A", "UCA" : "S", "CCA" : "P", "ACA" : "T", "GCA" : "A", "UCG" : "S", "CCG" : "P", "ACG" : "T", "GCG" : "A", 
                          "UAU" : "Y", "CAU" : "H", "AAU" : "N", "GAU" : "D", "UAC" : "Y", "CAC" : "H", "AAC" : "N", "GAC" : "D", "UAA" : "STOP", "CAA" : "Q", "AAA" : "K", "GAA" : "E", "UAG" : "STOP", "CAG" : "Q", "AAG" : "K", 
                          "GAG" : "E", "UGU" : "C", "CGU" : "R", "AGU" : "S", "GGU" : "G", "UGC" : "C", "CGC" : "R", "AGC" : "S", "GGC" : "G", "UGA" : "STOP", "CGA" : "R", "AGA" : "R", "GGA" : "G", "UGG" : "W", "CGG" : "R", "AGG" : "R",
                        "GGG" : "G" } 
    protien_seq="" 
    for k in range (0,((len(rna))-2),3): 
        aa=rna_codon[rna[k:k+3]]
        protien_seq=protien_seq+aa
        if aa=="STOP":
            break
        
    st.write(f"The protien product of the sequence is {protien_seq}")

#--------------------------------------------------------------------------------------------------------------------------------
#--------------------------------------------------------------------------------------------------------------------------------

file=st.file_uploader("Upload the file")
if file is not None:
    dna_seq=file_parser(file)
    st.write(dna_seq)
    st.write(f'The length of sequence is {len(dna_seq)}')
    

gc=st.button("Count GC content") 
if gc:
    st.write(f'The GC content is :{gc_count(dna_seq)}')

transcription=st.button("Trancribe the DNA")
if transcription:
    st.write(trans(dna_seq))

translation=st.button("Translate the sequence")
if translation:
    st.write(translate(dna_seq))
    





   
