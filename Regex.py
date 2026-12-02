'''Regular Expression in Python:- [Regex]

A regular expression is a special sequence of characters
that helps you match or find other strings or sets of strings,
using a specialized syntax held in a pattern.

import re

re.match()
re.search()
re.sub()
re.findall()
re.compile()
re.split()


match() :- This function always match at starting string ,
it can not match at middle or end of the string.

Syntax: -
               re.match(pattern, string, flags)

group() :-This method returns all matching subgroups
                 in a tuple (empty if there weren't any).


search() :- This function searches for first occurrence
                 of RE pattern within string with optional flags.

Syntax :-
                re.search(pattern, string, flags)

Note:- match() checks for a match only at the beginning 
of the string, while search() checks for a match anywhere 
in the string.'''

'''>>Search , Replace & Remove Using sub() function:-

sub() :- This method replaces all occurrences of the
             RE pattern in string with replace, substituting 
             all occurrences unless max provided. This 
             method returns modified string.

Syntax :-
                re.sub(pattern, replace, string)


findall() :- This is probably the single most powerful 
                 function in the re module. Above we used 
                 re.search() to find the first match for a pattern.
                 findall() finds *all* the matches and returns 
                 them as a list of strings, with each string 
                 representing one match.

Syntax :-
                re.findall(pattern, string)


split() :- The re. split() function splits the given string
              according to the occurrence of a particular 
              character or pattern.

Syntax :-
                re.split(pattern, string)


compile() :- Python's re. compile() method is used to 
                   compile a regular expression pattern 
                   provided as a string into a regex pattern 
                   object.

Syntax :-
                re.compile(pattern)


phone = "2004-959-559 # This is Phone Number"

strg="This is My First Web Page, It is using CSS , HTML & Bootstrap.'''


# .Match(pettern,string,flags)

'''import re
def main():
    line = "I things i understand the regex"
    matchresult = re.match("i things",line,re.I)
    if matchresult:
        print("Match Found:" +matchresult.group())
    else:
        print("Match not found")
main()'''

# .search(pettern,string,flags)

'''import re
def main():
    line = "I things i understand the regex"
    searchresultt = re.search("things",line,re.I)
    if searchresultt:
        print("Match Found:" +searchresultt.group())
    else:
        print("Match not found")
main()'''

# . sub()

'''import re
phone = "9876-567-345 #this is phone number"
num = re.sub("#.*","",phone)
print("Num=",num)

num = re.sub("#.*",'telephone number',phone)
print("Num=",num)

num = re.sub("\d","",phone)
print("Num=",num)

num = re.sub("\s","",phone)
print("Num=",num)'''

# .split()

'''import re
str1 = "This is my first webpage, It is using css, html & Bootstrap"
print(re.split("\s",str1))
print(re.split("\S",str1))
print(re.split(",",str1))'''

# write the programcheck if a string cantain any specific character?

'''import re
def run(string):
    regex =re.compile(r'[@_#$%^&*()?\/]')
    if(regex.search(string)==None):
        print("String is Accepted")
    else:
        print("String is not Accepted")
string = input("Enter any String:")
run(string)'''

# program to extract number digit from a string by regular expressions?

import re
string = " My 3 faverete number are 7,8 & 9"
li = re.findall(r'\d +',string)
print(li)