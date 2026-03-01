def create_user(db, user):
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def create_product(db, product):
    db.add(product)
    db.commit()
    db.refresh(product)
    return product

def create_order(db, order):
    db.add(order)
    db.commit()
    db.refresh(order)
    return order

