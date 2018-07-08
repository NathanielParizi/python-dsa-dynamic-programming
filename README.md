# Dynamic programming in Python

Find the fewest coins needed for an amount with unlimited copies of each coin.

## Worked test case

```python
import unittest
from solution import minimum_coins

class Example(unittest.TestCase):
    def test_example(self):
        self.assertEqual(minimum_coins([1, 3, 4], 6), 2)
```

## Big O complexity

O((A + 1)(c + 1)) time for amount A and c denominations, O(A + 1) auxiliary space.

## Run the tests

```sh
python3 -m unittest -v
```
