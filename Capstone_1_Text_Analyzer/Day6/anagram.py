#anagram
s1='abc' 
s='ABC'
a=s1.lower()
b=s.lower()
if sorted(s1)==sorted(s):
    print("anagram")
else:
    print("not anagram")