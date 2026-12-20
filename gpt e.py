import random
import math
import time

def generate_until_sum_exceeds_one():
    numbers = []
    total = 0.0
    while total <= 1.0:
        num = random.random()
        numbers.append(num)
        total += num
    return {
        "numbers": numbers,
        "sum": total,
        "count": len(numbers)
    }

def run_simulation(rounds):
    total_counts = 0
    details = []
    for _ in range(rounds):
        result = generate_until_sum_exceeds_one()
        total_counts += result["count"]
        details.append(result)
    avg_count = total_counts / rounds
    return avg_count, details

def main():
    try:
        input_str = input("반복 횟수 목록을 콤마로 입력하세요 (예: 10, 100, 1000): ")
        values = [int(x.strip()) for x in input_str.split(",") if x.strip().isdigit()]
        if not values:
            raise ValueError("올바른 숫자를 입력하세요.")

        print(f"\n입력된 반복 횟수들: {values}")
        print(f"각 횟수마다 10회씩 실험을 반복합니다.\n")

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

                e = math.e
                abs_err = abs(avg - e)
                rel_err = (abs_err / e) * 100

                print(f"\n[{i+1}회] 평균: {avg:.5f}, 오차: {abs_err:.5f}, 상대 오차: {rel_err:.3f}%, 시간: {elapsed:.3f}초")
                print("  ▶ 개별 실험 결과 요약:")
                for j, r in enumerate(details[:5], 1):  # 출력량 제어: 앞 5개만 표시
                    print(f"   - 실험 {j}:")
                    print(f"     뽑은 수들: {r['numbers']}")
                    print(f"     총합: {r['sum']:.5f}")
                    print(f"     뽑은 횟수: {r['count']}")
                if len(details) > 5:
                    print(f"   ... (총 {len(details)}회 중 상위 5개만 출력)")

            print("\n----- 요약 -----")
            print(f"전체 평균: {sum(results)/10:.5f}")
            print(f"전체 평균 실행 시간: {sum(times)/10:.3f}초\n")

    except ValueError as e:
        print("입력 오류:", e)

if __name__ == "__main__":
    main()
