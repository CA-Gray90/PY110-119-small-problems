# Using sorted which returns a list
def order_by_value(d):
    return sorted(d, key=d.get) # .get() returns the value of the key passed to it

# What if we can't use sorted?
def order_by_value(d):
    def get_value(tup):
        return tup[1]

    dict_tuple_list = list(d.items())
    dict_tuple_list.sort(key=get_value)

    return [tup[0] for tup in dict_tuple_list]

# Test case:
my_dict = {'p': 8, 'q': 2, 'r': 6}
keys = ['q', 'r', 'p']
print(order_by_value(my_dict) == keys)  # True