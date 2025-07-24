def transactions_for(item_id, transaction_list):
    return [t for t in transaction_list if t['id'] == item_id]

def quantity_movement(transaction):
    quantity = transaction['quantity']
    return quantity if transaction['movement'] == 'in' else -quantity
    
def is_item_available(item_id, transactions):
    id_transactions = transactions_for(item_id, transactions)
    final_quantity = sum(quantity_movement(transaction) for transaction in id_transactions)

    return final_quantity > 0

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

print(is_item_available(101, transactions) == False)  # True
print(is_item_available(103, transactions) == False)  # True
print(is_item_available(105, transactions) == True)   # True