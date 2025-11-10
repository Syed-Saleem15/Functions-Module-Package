def is_palindrome(s):
    return s==s[::-1]

def cnt_vowels(s):
    cnt=0
    for i in s:
        if i in 'aeiou':
            cnt+=1
    return cnt

def frequency_of_letter(name):
    freq = {}
    for char in name.lower():
        if char.isalpha():
            freq[char]=freq.get(char,0)+1
    return freq