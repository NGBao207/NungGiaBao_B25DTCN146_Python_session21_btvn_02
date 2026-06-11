
import unittest

from highlands_pos import (
    InvalidQuantityError,
    add_to_order,
    calculate_total,
)


class TestHighlandsPOS(unittest.TestCase):
    """Bộ kiểm thử cho các hàm nghiệp vụ của Highlands Mini POS."""

    def test_calculate_total(self):
        """
        Kiểm tra hàm calculate_total tính đúng tổng tiền.

        Mock order: 2 x Phin Sữa Đá (P1, 35,000 VNĐ) + 1 x Freeze Trà Xanh (F1, 55,000 VNĐ)
        Kỳ vọng: 2*35000 + 1*55000 = 125,000 VNĐ
        """
        mock_order = [
            {"code": "P1", "quantity": 2},
            {"code": "F1", "quantity": 1},
        ]
        result = calculate_total(mock_order)
        self.assertEqual(result, 125000)

    def test_invalid_quantity(self):
        """
        Kiểm tra add_to_order ném ra InvalidQuantityError khi số lượng âm.
        """
        with self.assertRaises(InvalidQuantityError):
            add_to_order("P1", "-1")


if __name__ == "__main__":
    unittest.main()