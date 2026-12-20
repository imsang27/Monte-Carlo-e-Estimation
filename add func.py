import random
import time
from decimal import Decimal, getcontext

# 소수점 정밀도 설정
getcontext().prec = 60

def generate_until_sum_exceeds_one():
    numbers = []
    total = Decimal("0")
    
    while total <= 1:
        num = Decimal(str(random.random()))
        numbers.append(num)
        total += num

    return {
        "numbers": numbers,
        "sum": total,
        "count": len(numbers)
    }

def run_simulation(rounds):
    total_counts = Decimal("0")
    details = []
    for _ in range(rounds):
        result = generate_until_sum_exceeds_one()
        total_counts += Decimal(result["count"])
        details.append(result)
    avg_count = total_counts / Decimal(rounds)
    return avg_count, details

def format_decimal_with_spaces(d: Decimal, precision=50):
    s = f"{d:.{precision}f}"
    int_part, frac_part = s.split(".")
    frac_part_spaced = " ".join([frac_part[i:i+3] for i in range(0, len(frac_part), 3)])
    return f"{int_part}.{frac_part_spaced}"

def main():
    try:
        input_str = input("반복 횟수 목록을 콤마로 입력하세요 (예: 10, 100, 1000): ")
        values = [int(x.strip()) for x in input_str.split(",") if x.strip().isdigit()]
        if not values:
            raise ValueError("올바른 숫자를 입력하세요.")

        print(f"\n입력된 반복 횟수들: {values}")
        print(f"각 횟수마다 10회씩 실험을 반복합니다.\n")

        e = Decimal("2.71828182845904523536028747135266249775724709369995")

        for val in values:
            print(f"===== {val}회 반복 × 10회 시뮬레이션 =====")
            results = []
            times = []

            for i in range(10):
                start = time.time()
                avg, details = run_simulation(val)
                elapsed = time.time() - start
                results.append(avg)
                times.append(elapsed)

                abs_err = abs(avg - e)
                rel_err = (abs_err / e) * 100

                print(f"\n[{i+1}회] 평균: {format_decimal_with_spaces(avg)}")
                print(f"  절대 오차: {format_decimal_with_spaces(abs_err)}")
                print(f"  상대 오차: {rel_err:.5f}%")
                print(f"  시간: {elapsed:.3f}초")
                print("  ▶ 개별 실험 결과 요약:")
                for j, r in enumerate(details[:5], 1):  # 출력량 제어
                    print(f"   - 실험 {j}:")
                    print("     뽑은 수들:", ", ".join(str(n) for n in r["numbers"]))
                    print(f"     총합: {format_decimal_with_spaces(r['sum'])}")
                    print(f"     뽑은 횟수: {r['count']}")
                if len(details) > 5:
                    print(f"   ... (총 {len(details)}회 중 상위 5개만 출력)")

            print("\n----- 요약 -----")
            avg_total = sum(results) / Decimal("10")
            avg_time = sum(times) / 10
            print(f"전체 평균: {format_decimal_with_spaces(avg_total)}")
            print(f"전체 평균 실행 시간: {avg_time:.3f}초\n")

    except ValueError as e:
        print("입력 오류:", e)

if __name__ == "__main__":
    main()
