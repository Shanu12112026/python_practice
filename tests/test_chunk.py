import unittest
from python_practice.practice_chunkQuestion import chunk

class TestChunk(unittest.TestCase):
    def test_chunk(self):
        self.assertEqual(chunk([1,2,3,4],2), [[1,2], [3,4]])
        self.assertEqual(chunk([1,2,3,4,5],2), [[1,2], [3,4], [5]])
        self.assertEqual(chunk([1,2,3,4,5],3), [[1,2,3], [4,5]])
        self.assertEqual(chunk([1,2,3,4,5],4), [[1,2,3,4], [5]])
        self.assertEqual(chunk([1,2,3,4,5],5), [[1,2,3,4,5]])
        self.assertEqual(chunk([1,2,3,4,5],6), [[1,2,3,4,5]])

if __name__ == '__main__':
    unittest.main()
    