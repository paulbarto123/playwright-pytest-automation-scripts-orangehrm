# test_all_fundamentals.py
import pytest

# ------------------------
# 1. Fixture
# ------------------------
@pytest.fixture
def sample_list():
    """Fixture providing a sample list."""
    data = [1, 2, 3]
    yield data
    data.clear()  # teardown

# ------------------------
# 2. Simple Test using fixture
# ------------------------
def test_list_sum(sample_list):
    """Test sum of sample list."""
    assert sum(sample_list) == 6

def test_list_length(sample_list):
    """Test length of sample list."""
    assert len(sample_list) == 3

# ------------------------
# 3. Parametrization
# ------------------------
@pytest.mark.parametrize("a,b,expected", [
    (2, 3, 5),
    (1, 1, 2),
    (0, 5, 5)
])
def test_add(a, b, expected):
    """Test addition with multiple inputs."""
    assert a + b == expected

# ------------------------
# 4. Skipping and xfail
# ------------------------
@pytest.mark.skip(reason="Skipping this test temporarily")
def test_skip_example():
    """This test will be skipped."""
    assert 1 == 2

@pytest.mark.xfail(reason="Known bug, test expected to fail")
def test_expected_fail():
    """This test is expected to fail."""
    assert 1 == 2

# ------------------------
# 5. Assertions and Exceptions
# ------------------------
def test_assert_examples():
    x = 10
    y = 5
    # Equality
    assert x == 10
    # Inequality
    assert x != y
    # Membership
    assert 5 in [1, 2, 5]
    # Exception
    with pytest.raises(ZeroDivisionError):
        result = 1 / 0