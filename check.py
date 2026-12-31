"""Check class assignments offline. No third-party packages or network calls."""
import argparse
import csv
import io
from pathlib import Path
import sys

SAMPLE_PAYMENTS = """신청번호\t회차\t상태
W01\t오전\t결제완료
W02\t오전\t결제완료
W03\t오후\t결제완료
W04\t오후\t결제완료
W05\t오후\t환불완료"""
SAMPLE_ROSTER = """신청번호\t회차
W01\t오전
W02\t오후
W03\t오전
W04\t오후"""


def index_rows(text, payment):
    """Keep all occurrences. A second row must never silently replace the first."""
    header = ["신청번호", "회차"] + (["상태"] if payment else [])
    label = "결제" if payment else "명단"
    reader = csv.reader(io.StringIO(text.lstrip("\ufeff")), delimiter="\t", strict=True)
    if next(reader, None) != header:
        raise ValueError(f"{label} 파일 첫 줄의 열 순서를 확인하십시오. {' / '.join(header)}")
    rows = {}
    for raw in reader:
        if not raw:
            continue
        fields = [v.strip() for v in raw]
        if len(fields) != len(header) or not all(fields) or any(
            not field.isprintable() for field in fields
        ):
            raise ValueError(f"{label} 파일 {reader.line_num}행의 열 수, 빈칸 또는 제어 문자를 확인하십시오.")
        if payment and fields[2] not in ("결제완료", "환불완료"):
            raise ValueError(f"결제 파일 {reader.line_num}행의 상태를 확인하십시오.")
        rows.setdefault(fields[0], []).append(fields[1:])
    return rows


def compare(payments, roster):
    """Return one finding per booking. Ambiguous bookings need manual review."""
    orders = index_rows(payments, True)
    seats = index_rows(roster, False)
    issues = []
    for key in sorted(orders.keys() | seats.keys()):
        pay = orders.get(key, [])
        seat = seats.get(key, [])
        if len(pay) > 1 or len(seat) > 1:
            reason = f"중복 확인 · 결제 내역 {len(pay)}행 / 명단 {len(seat)}행"
        elif not pay:
            reason = "결제 기록 없음"
        elif pay[0][1] == "환불완료":
            if not seat:
                continue
            reason = "환불 후 명단 잔류"
        elif not seat:
            reason = "명단 누락"
        elif pay[0][0] != seat[0][0]:
            reason = "회차 불일치"
        else:
            continue
        def sessions(rows):
            return ", ".join(row[0] for row in rows) or "—"
        issues.append((key, sessions(pay), sessions(seat), reason))
    return issues


def main():
    parser = argparse.ArgumentParser(description="수강 명단 회차 확인 · 파일을 생략하면 가상 예시를 실행합니다.")
    parser.add_argument("payments", nargs="?", type=Path)
    parser.add_argument("roster", nargs="?", type=Path)
    args = parser.parse_args()
    if bool(args.payments) != bool(args.roster):
        parser.error("결제 파일과 명단 파일을 함께 지정하십시오.")
    try:
        if args.payments:
            payments = args.payments.read_text(encoding="utf-8-sig")
            roster = args.roster.read_text(encoding="utf-8-sig")
        else:
            print("가상 예시 · 오전반과 오후반")
            payments, roster = SAMPLE_PAYMENTS, SAMPLE_ROSTER
        findings = compare(payments, roster)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    print(f"확인할 신청번호 {len(findings)}건")
    if findings:
        print("신청번호 | 결제 회차 | 명단 회차 | 확인 항목")
        for row in findings:
            print(" | ".join(row))
    return int(bool(findings))


if __name__ == "__main__":
    sys.exit(main())
