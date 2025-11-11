from db_connect import load_prod
import products

def test_add_product_increases_length():
    # Get the initial number of products
    initial_count = len(load_prod())

    # Call add_prod with provided product details (no user input needed)
    products.add_prod("Test Product", "1.99")

    # Get the new number of products after adding our product
    new_count = len(load_prod())

    assert new_count == initial_count + 1, f"Expected {initial_count + 1} products, but got {new_count}"