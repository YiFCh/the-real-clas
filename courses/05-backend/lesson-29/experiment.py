from unittest.mock import Mock
lookup=Mock(return_value=7)
print(lookup("A7"))
lookup.assert_called_once_with("A7")
print(lookup.call_count)
