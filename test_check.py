import unittest

from check import SAMPLE_PAYMENTS, SAMPLE_ROSTER, compare


class ClassCheckTests(unittest.TestCase):
    def test_same_totals_swapped_sessions(self):
        self.assertEqual(compare(SAMPLE_PAYMENTS, SAMPLE_ROSTER), [
            ("W02", "오전", "오후", "회차 불일치"),
            ("W03", "오후", "오전", "회차 불일치"),
        ])

    def test_refund_and_missing_with_equal_counts(self):
        result = compare(SAMPLE_PAYMENTS, SAMPLE_ROSTER.replace("W02\t오후", "W05\t오후")
                         .replace("W03\t오전", "W03\t오후"))
        self.assertEqual([(r[0], r[3]) for r in result],
                         [("W02", "명단 누락"), ("W05", "환불 후 명단 잔류")])

    def test_duplicate_does_not_overwrite(self):
        for pay, roster in [(SAMPLE_PAYMENTS + "\nW01\t오전\t환불완료", SAMPLE_ROSTER),
                            (SAMPLE_PAYMENTS, SAMPLE_ROSTER + "\nW01\t오전")]:
            self.assertTrue(compare(pay, roster)[0][-1].startswith("중복 확인"))

    def test_unpaid_booking_and_leading_zero(self):
        self.assertEqual(compare("신청번호\t회차\t상태\n01\tA\t결제완료",
                                 "신청번호\t회차\n1\tA"),
                         [("01", "A", "—", "명단 누락"), ("1", "—", "A", "결제 기록 없음")])

    def test_order_does_not_matter_and_refund_is_absent(self):
        seats = "\ufeff신청번호\t회차\r\nW04\t오후\r\nW01\t오전\r\nW02\t오전\r\nW03\t오후"
        self.assertEqual(compare(SAMPLE_PAYMENTS, seats), [])

    def test_reject_invalid_inputs(self):
        for text in ["이름\t회차", SAMPLE_PAYMENTS + "\nW08\tA\t부분환불",
                     SAMPLE_PAYMENTS + "\nW09\t\t결제완료", SAMPLE_PAYMENTS + "\n\tA\t결제완료"]:
            with self.assertRaises(ValueError):
                compare(text, SAMPLE_ROSTER)


if __name__ == "__main__":
    unittest.main()
