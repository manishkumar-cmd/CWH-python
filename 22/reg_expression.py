import re
text="the quick brown fox jump over the lazy dog"

#search for a paettern
match=re.search("fox",text)
print(match)

if match:
    print("Pattern found","start index",match.start(),"end index",match.end())
else:
    print("Pattern not found")

matches=re.findall("the",text,re.IGNORECASE)
print(matches)

# matches=re.finditer("the",text,re.IGNORECASE)
# for match in matches:
#     print("Pattern found","start index",match.start(),"end index",match.end())


new_text=re.sub("fox","cat",text,count=1)
print(new_text)