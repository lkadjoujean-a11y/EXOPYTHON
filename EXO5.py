# TP 5 - Fichiers 
with open("notes.txt","w") as f:
    [span_21](start_span)f.write("12,
15, 08, 21")[span_21](end_span)

with open("notes.txt","r") as f :
    note = [float(n) for n in 
f.read().split(",")]
    [span_22](start_span)moy = 
sum(notes)/len(notes)[span_22]
(end_span)

with open("resultat.txt","w") as f :
    [span_23](end_span)