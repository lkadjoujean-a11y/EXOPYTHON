# 4 - Analyse de texte 
[span_17](start_span)phrase = 
input("saisissez une phrase : ")
[span_17](end_span)
[span_18](start_span)mots = 
phrase.split()[span_18](end_span)
[span_19](start_span)mot_long = 
max(mots, key=len) if mots else 
""[span_19](end_span)
[span_20](start_span)est_palindrome = 
phrase.replace(" " " ).lower() ==
phrase.replace(" " " ).lower()[::-1]
[span_20](end_span)