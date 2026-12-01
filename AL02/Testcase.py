"""Test cases for the catalog lookup functions.
"""

from Catalog_Data import BOOKS, validate_book_ids
from Main import find_Book, build_index, indexed_lookup, record_builder

# Test cases for the catalog lookup functions.
def test_find_Book():
    # Test the find_Book function with a small catalog.
    records = record_builder(5)
    # Validate the book IDs before running the tests.
    assert find_Book(records, 0) == {"id": 0}
    # Test the first and last valid IDs, and an absent ID.
    assert find_Book(records, 4) == {"id": 4}
    # Test a middle valid ID.
    assert find_Book(records, 5) is None
    
# Test the indexed_lookup function.
def test_indexed_lookup():
    # Test the indexed_lookup function with a small catalog.
    records = record_builder(5)
    # Validate the book IDs before building the index.
    index = build_index(records)
    # Test the first and last valid IDs, and an absent ID.
    assert indexed_lookup(index, 0) == {"id": 0}
    # Test a middle valid ID.
    assert indexed_lookup(index, 4) == {"id": 4}
    # Test an absent ID.
    assert indexed_lookup(index, 5) is None

# Test the validate_book_ids function.
def test_validate_book_ids():
    # Test the validate_book_ids function with the main BOOKS catalog.
    assert validate_book_ids(BOOKS) is None

def test_empty_catalog():
    # Functions without a catalog test.
    empty_records = []
    validate_book_ids(empty_records)
    index = build_index(empty_records)

    assert find_Book(empty_records, "B1") is None
    assert indexed_lookup(index, "B1") is None

def test_request_repeated():
    # Test handling of requests that are repeated in the catalog.
    index = build_index(BOOKS)
    requests = ["B2", "B1", "missing", "B2"]
    expected = [BOOKS[1], BOOKS[0], None, BOOKS[1]]

    scan_results = [find_Book(BOOKS, book_id) for book_id in requests]
    index_results = [indexed_lookup(index, book_id) for book_id in requests]


    assert scan_results == expected
    assert index_results == expected

def test_unchanged_records():
    # Test to make sure catalog records remain unchanged after lookups.
    records = [book.copy() for book in BOOKS]
    original_records = [book.copy() for book in records]

    validate_book_ids(records)
    index = build_index(records)
    find_Book(records, "B1")
    indexed_lookup(index, "B1")

    assert records == original_records

def test_repeated_ids():
    # Test repeated book IDs in catalog.
    records = [{"id": "B1"}, {"id": "B1"}]

    try:
        validate_book_ids(records)
    except ValueError as error:
        assert "Duplicate book ID" in str(error)
    else:
        raise AssertionError("IDs duplicated should be denied")

if __name__ == "__main__":
    test_find_Book()
    test_indexed_lookup()
    test_validate_book_ids()
    test_empty_catalog()
    test_request_repeated()
    test_unchanged_records()
    test_repeated_ids()
    print("All checks passed.")