'''
Problem:
Write a function that takes two arguments, an inventory item ID and a list of
transactions, and returns a list containing only the transactions for the specified inventory item.

I:
- Two arguments, item ID, list (of transactions)
O:
- list, contains transactions of specified item

RULES:
Ex:
- List of transactions is a list of nested dicts
- a transaction is a dict with keys 'id', 'movement' and 'quantity'

Im:
- Return a list with the appropriate dicts as elements
Qs:

Examples:

D/S:
- Lists
- dicts 

Notes:
- need a way to get the id from the nested dicts and match it with id passed to func

A:
1. Iterate through the list of transactions
2. If the 'id' of the transaction matches with the id passed to the function,
add it to a new list
3. Return this new list once we have finished iterating through the list of transactions
'''

transactions = [
    {"id": 101, "movement": 'in',  "quantity":  5},
    {"id": 105, "movement": 'in',  "quantity": 10},
    {"id": 102, "movement": 'out', "quantity": 17},
    {"id": 101, "movement": 'in',  "quantity": 12},
    {"id": 103, "movement": 'out', "quantity": 20},
    {"id": 102, "movement": 'out', "quantity": 15},
    {"id": 105, "movement": 'in',  "quantity": 25},
    {"id": 101, "movement": 'out', "quantity": 18},
    {"id": 102, "movement": 'in',  "quantity": 22},
    {"id": 103, "movement": 'out', "quantity": 15},
]

print(transactions_for(101, transactions) ==
      [
          {"id": 101, "movement": "in",  "quantity":  5},
          {"id": 101, "movement": "in",  "quantity": 12},
          {"id": 101, "movement": "out", "quantity": 18},
      ]) # True

## Part 2:
'''
Problem:
Write a function that returns True or False based on whether or not an inventory item (an ID number) is available. 

I: - item id, list of transactions

O: - Boolean True/False

RULES:
Ex:
- Function should return True only if the sum of the 'qantity' of an items value is greater than 0
- movement out means it reduces the quantity

Im:
- quantity can go into the negatives

Qs:

Examples:
transactions = [
    {"id": 101, "movement": 'in',  "quantity":  5}, -> 5
    {"id": 105, "movement": 'in',  "quantity": 10},
    {"id": 102, "movement": 'out', "quantity": 17},
    {"id": 101, "movement": 'in',  "quantity": 12}, -> 17
    {"id": 103, "movement": 'out', "quantity": 20},
    {"id": 102, "movement": 'out', "quantity": 15},
    {"id": 105, "movement": 'in',  "quantity": 25},
    {"id": 101, "movement": 'out', "quantity": 18}, -> -1
    {"id": 102, "movement": 'in',  "quantity": 22},
    {"id": 103, "movement": 'out', "quantity": 15},
]

print(is_item_available(101, transactions)) -> quantity is -1, not available

D/S:
list of quantities to keep track of

Notes:
- 'in' means adding to the quantities
- 'out' means removing from quantities
- sum()

A:
1. Get a list of the transactions of the given item ID
2. From this list calcualte the remaining quantity of the item
3. If the quantity > 0, then return True, else False

2. Calculate quantity
    - for each transaction, get the quantity
    - if it is an 'in' return the quantity as positive, else negative


'''