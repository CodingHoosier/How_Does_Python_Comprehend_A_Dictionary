# https://www.youtube.com/watch?v=0BZreVJcAuU
# How Does Python Comprehend A Dictionary?
# We don't need any libraries!
# Here's a dictionary 
#  to work with:
my_dict = {"A":1, "B":2, "C":3}
print(f"my_data is of type {type(my_dict)}")
# Extract the keys 
#  from my_dict into a new list.
# The variable k can be any name.
# We use k to imply "key".
data = [k for k in my_dict]
print(f"data is {data}")
# We see that data is a list:
print(f"data is of type {type(data)}")
# Here's a dictionary 
#  of strings. Both
#  keys and values
#  are strings.
my_data = {"fruit": "apple",
           "veggie": "carrot",
           "drink": "water",
           "meat": "ham"}
# Let's capitalize each key
#  and store in a new list.
caps = [k.upper() for k in my_data]
print(f"caps: {caps}")
# We can process 
#  dictionary values
#  as well.
# Any enumerable data type
#  will work.
# Let's extract all values
#  starting with b...
my_set = {"a": "bb", "b": "ba", 
          "c": "aa", "d": "ee"}
my_bs = [s for s in 
         my_set.values ()
         if s.startswith("b")]
print(f"Values that start with b: {my_bs}")
