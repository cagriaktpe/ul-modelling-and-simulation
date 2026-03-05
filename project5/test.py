email = "samet@gmail.com"
name_part, domain_part = email.split('@', 1)

last_dot = domain_part.rfind('.')
string1_part = domain_part[:last_dot]
string2_part = domain_part[last_dot+1:]
print("String1 part:", string1_part)
print("String2 part:", string2_part)
