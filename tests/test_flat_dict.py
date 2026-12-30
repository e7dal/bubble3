import time
import unittest

from bubble3 import Bubble
from bubble3.util.flat_dict import flat, unflat


class TestFlatDict(unittest.TestCase):
    def test_struct_time_uses_list_paths(self):
        ctx = Bubble()
        parsed = time.struct_time((2018, 9, 4, 7, 6, 0, 1, 247, 0))
        result = flat(ctx, {'published_parsed': parsed})

        self.assertEqual(result, flat(ctx, {'published_parsed': list(parsed)}))
        self.assertEqual(result['published_parsed.1'], 2018)
        self.assertEqual(result['published_parsed.9'], 0)
        self.assertEqual(unflat(ctx, result)['published_parsed'], list(parsed))

    def test_plain_tuple_stays_a_single_value(self):
        point = (3, 4)
        result = flat(Bubble(), {'point': point})
        self.assertEqual(result['point'], point)
