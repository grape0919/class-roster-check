**RED BRIDGE DEV　/　CLASS CHECK**

# 오전반과 오후반이 모두 정원인데, 두 사람이 잘못 배정됐습니다

공방에서 오전반과 오후반을 각각 두 자리씩 열었습니다. 결제한 사람도 네 명, 명단에 적힌 사람도 네 명입니다. 반별 인원까지 맞지만 아래 가상 사례에서는 W02와 W03이 서로 다른 시간에 배정됐습니다.

| 신청번호 | 결제한 반 | 출석부에 적힌 반 | 개강 전 확인할 내용 |
| --- | --- | --- | --- |
| W01 | 오전 | 오전 | 일치 |
| **W02** | **오전** | **오후** | 오전에서 오후로 변경을 요청했는지 확인 |
| **W03** | **오후** | **오전** | 오후에서 오전으로 변경을 요청했는지 확인 |
| W04 | 오후 | 오후 | 일치 |
| W05 | 오후 수업 환불 완료 | 없음 | 환불 반영 완료 |

이 도구는 신청번호마다 결제한 회차와 명단에 적힌 회차를 나란히 보여 줍니다. 변경 요청이 따로 있었을 수 있으므로 담당자가 원본을 확인한 뒤 배정을 확정합니다. 결제와 출석부는 그대로 유지됩니다.

**[설치 없이 웹에서 누락·환불 예시 확인하기](https://redbridgedev.ai.kr/class-check/?utm_source=github&utm_medium=referral&utm_campaign=class_session_check)**
웹 예시는 신청번호와 회차를 한 쌍으로 대조합니다. 아래 프로그램은 신청번호가 한 번씩만 등장할 때 회차 차이를 한 줄로 묶어 보여 줍니다.

## 가상 예시 실행

Python 3.10 이상에서 추가 설치 없이 실행합니다. 파일을 지정하지 않으면 위 표를 사용합니다.

```console
$ python check.py
가상 예시 · 오전반과 오후반
확인할 신청번호 2건
신청번호 | 결제 회차 | 명단 회차 | 확인 항목
W02 | 오전 | 오후 | 회차 불일치
W03 | 오후 | 오전 | 회차 불일치
```

## 내 파일로 확인하기

1. 결제 내역에서 **신청번호, 회차, 상태** 열을 순서대로 선택합니다. 신청번호별 최종 상태는 `결제완료` 또는 `환불완료`로 표시합니다.
2. 수강 명단에서 **신청번호, 회차** 열을 선택합니다. 두 파일 모두 첫 줄에 위 열 이름을 그대로 씁니다. 번호의 앞자리 0과 회차 표기를 두 파일에서 동일하게 유지하십시오.
3. 각 표를 제목 행과 함께 복사하고 텍스트 편집기에 붙여 넣습니다. 열 사이의 탭을 유지한 채 UTF-8로 저장합니다. 파일은 저장소 밖에 두십시오.
4. 아래 예시처럼 결제 파일을 먼저 지정합니다. 엑셀 통합 문서 자체는 읽지 않습니다.

```sh
python check.py ../payments.txt ../roster.txt
```

한 신청번호가 한 자리를 나타내는 경우에 사용합니다. 같은 번호가 여러 번 나오면 임의로 합치지 않고 원본 확인 대상으로 표시합니다. 여러 명을 함께 예약하거나 일부 금액만 환불한 경우에는 별도 검수가 필요합니다.

프로그램은 지정한 두 파일을 컴퓨터에서 읽고 화면에 결과만 출력합니다. 이름과 연락처는 필요하지 않습니다. 실제 명단이나 결제 기록은 공개 게시판에 올리지 마십시오.

## 검수 기준

| 조건 | 처리 |
| --- | --- |
| 두 파일에서 신청번호가 한 번씩만 나타나고 회차가 다름 | 회차 불일치 |
| 결제를 마쳤지만 출석부에 없음 | 명단 누락 |
| 환불을 마쳤지만 출석부에 남음 | 환불 후 명단 잔류 |
| 출석부에만 있는 번호 | 결제 기록 없음 |
| 어느 한쪽에서 같은 번호가 두 번 이상 나옴 | 중복 확인을 우선 표시 |

`python -m unittest -v`로 예시와 경계 조건을 검증할 수 있습니다. 실행 종료 코드는 일치하면 0, 확인할 항목이 있으면 1, 입력 오류가 있으면 2입니다.

## 기존 엑셀 양식을 유지하려는 경우

예시 프로그램은 무료입니다. RED BRIDGE DEV는 기존 결제 파일 1종과 명단 1종에 맞춘 엑셀 검수표를 29만 원부터 제작합니다. 실시간 연동은 별도 견적입니다. [검수표 제작 상담](https://redbridgedev.ai.kr/class-check/?utm_source=github&utm_medium=referral&utm_campaign=class_session_check)을 선택하고 기존 열 이름과 업무에서 꼭 확인해야 할 예외 한 가지를 남겨 주십시오.

---

**English · Class roster reconciliation**
Two full workshops can still have the wrong attendees. Run `python check.py` for a synthetic example of two swapped bookings. This offline Python utility compares a final payment record with a roster by booking ID, flags mismatched sessions, missing seats, refunds and duplicates, and leaves both files unchanged. The sample, headers and output are in Korean.
