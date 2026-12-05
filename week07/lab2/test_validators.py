from validators import is_valid_title

# These tests are written ONLY from the specification:
# - The title must not be empty or only spaces.
# - The title can be up to 200 characters long. 200 is allowed.


def test_normal_title_is_valid():
    # Arrange: make a normal title
    title = "Club Championship 2026"
    # Act: call the function
    result = is_valid_title(title)
    # Assert: a normal title SHOULD be valid
    assert result is True


def test_empty_title_is_not_valid():
    # Arrange: make an EMPTY title (no characters at all)
    title = ""
    # Act
    result = is_valid_title(title)
    # Assert: an empty title should NOT be valid
    assert result is False


def test_title_of_only_spaces_is_not_valid():
    # Arrange: a title made only of spaces
    title = "     "
    # Act
    result = is_valid_title(title)
    # Assert: only spaces should NOT be valid
    assert result is False


def test_title_of_199_characters_is_valid():
    # Arrange: one character under the limit
    title = "a" * 199
    # Act
    result = is_valid_title(title)
    # Assert: 199 is under 200, so it SHOULD be valid
    assert result is True


def test_title_of_200_characters_is_valid():
    # Arrange: exactly on the limit
    title = "a" * 200
    # Act
    result = is_valid_title(title)
    # Assert: the spec says "200 is allowed", so it SHOULD be valid
    assert result is True


def test_title_of_201_characters_is_not_valid():
    # Arrange: one character over the limit
    title = "a" * 201
    # Act
    result = is_valid_title(title)
    # Assert: 201 is over 200, so it should NOT be valid
    assert result is False
