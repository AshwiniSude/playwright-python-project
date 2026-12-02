from cart import Cart


def test_new_cart_is_empty():
    cart = Cart()
    assert cart.count() == 0
    assert cart.total() == 0

def test_new_cart_one_item():
    cart = Cart()
    cart.add("toy",10)
    assert cart.count() == 1
    assert cart.total() == 10

def test_new_cart_two_items():
    cart = Cart()
    cart.add("toy",10)
    cart.add("sweets",55)
    assert cart.count() == 2
    assert cart.total() ==65

def test_new_cart_duplicate():
    cart = Cart()
    cart.add("toy", 10)
    cart.add("sweets", 55)
    cart.add("sweets", 55)
    assert cart.count() == 3
    assert cart.total() == 120

def test_new_cart_item_removed():
    cart = Cart()
    cart.add("toy", 10)
    cart.add("sweets", 55)
    cart.add("sweets", 55)
    cart.remove("toy")
    assert cart.count() == 2
    assert cart.total() == 110

def test_new_cart_item_not_found():
    cart = Cart()
    cart.add("toy", 10)
    cart.add("sweets", 55)
    cart.add("sweets", 55)
    cart.remove("toy")
    cart.remove("berry")
    assert cart.count() == 2
    assert cart.total() == 110

