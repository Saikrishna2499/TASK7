
# Given List:
list1 = ["a", "b", ["c", ["d", "e", ["f", "g"], "k"], "l"], "m", "n"] 
# sub list to add 
sub_list = ["h", "i", "j"]

# Extend the list by adding the sub_list at the correct position
# The target position for extension is within the innermost list ["f", "g"]
list1[2][1][2].extend(sub_list)

print(list1)
