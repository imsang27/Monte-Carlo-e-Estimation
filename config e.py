import random
import time
import json
import os
from decimal import Decimal, getcontext

getcontext().prec = 60
CONFIG_FILE = "config.json"

def load_config():
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {
        "use_batch_mode": False,
        "rounds_list": [10, 100, 1000],
        "repeat_per_round": 10
    }

def save_config(config):
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2, ensure_ascii=False)

def prompt_user_for_config(config):
    print("\n📌 현재 설정:")
    print(f"  고급 모드(다중 반복 실행): {config['use_batch_mode']}")
    if config["use_batch_mode"]:
        print(f"  반복 횟수 목록: {config['rounds_list']}")
        print(f"  각 항목당 반복 횟수: {config['repeat_per_round']}회")

    change = input("\n설정을 변경하시겠습니까? (y/N): ").strip().lower()
    if change != "y":
        return config

    use_batch = input("고급 모드를 사용하시겠습니까? (여러 개 반복 횟수 입력) (y/N): ").strip().lower() == "y"

    if use_batch:
        input_str = input("반복 횟수 목록을 콤마로 입력하세요 (예: 10, 100, 1000): ")
        rounds = [int(x.strip()) for x in input_str.split(",") if x.strip().isdigit()]
        repeat = input("각 항목당 반복할 횟수를 입력하세요 (기본: 10): ").strip()
        repeat = int(repeat) if repeat.isdigit() and int(repeat) > 0 else 10
        config = {
            "use_batch_mode": True,
            "rounds_list": rounds if rounds else [10, 100, 1000],
            "repeat_per_round": repeat
        }
    else:
        config = {
            "use_batch_mode": False,
            "rounds_list": [],
            "repeat_per_round": 1
        }

    save_config(config)
    return config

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
    config = load_config()
    config = prompt_user_for_config(config)
    e = Decimal("2.71828182845904523536028747135266249775724709369995")

    if config["use_batch_mode"]:
        print(f"\n🧪 고급 모드 실행 중: {config['rounds_list']} × {config['repeat_per_round']}회\n")
        for val in config["rounds_list"]:
            print(f"===== {val}회 반복 × {config['repeat_per_round']}회 시뮬레이션 =====")
            results = []
            times = []
            for i in range(config["repeat_per_round"]):
                start = time.time()
                avg, details = run_simulation(val)
                elapsed = time.time() - start
                results.append(avg)
                times.append(elapsed)

                abs_err = abs(avg - e)
                rel_err = (abs_err / e) * 100

                print(f"\n[{i+1}회] 평균: {format_decimal_with_spaces(avg)}")
                print(f"  오차: {format_decimal_with_spaces(abs_err)}")
                print(f"  상대 오차: {rel_err:.5f}%")
                print(f"  시간: {elapsed:.3f}초")
                print("  ▶ 개별 실험 결과 요약:")
                for j, r in enumerate(details[:5], 1):
                    print(f"   - 실험 {j}:")
                    print("     뽑은 수들:", ", ".join(str(n) for n in r["numbers"]))
                    print(f"     총합: {format_decimal_with_spaces(r['sum'])}")
                    print(f"     뽑은 횟수: {r['count']}")
                if len(details) > 5:
                    print(f"   ... (총 {len(details)}회 중 상위 5개만 출력)")

            avg_total = sum(results) / Decimal(config["repeat_per_round"])
            avg_time = sum(times) / config["repeat_per_round"]
            print("\n----- 요약 -----")
            print(f"전체 평균: {format_decimal_with_spaces(avg_total)}")
            print(f"전체 평균 실행 시간: {avg_time:.3f}초\n")

    else:
        try:
            n = int(input("한 번만 실행합니다. 몇 번 반복할까요?: "))
            if n <= 0:
                raise ValueError
        except ValueError:
            print("잘못된 입력입니다. 양의 정수를 입력해주세요.")
            return

        avg, details = run_simulation(n)
        abs_err = abs(avg - e)
        rel_err = (abs_err / e) * 100

        print(f"\n실행 결과: {n}회 실험")
        print(f"평균: {format_decimal_with_spaces(avg)}")
        print(f"오차: {format_decimal_with_spaces(abs_err)}")
        print(f"상대 오차: {rel_err:.5f}%")
        print("  ▶ 상위 실험 결과:")
        for j, r in enumerate(details[:5], 1):
            print(f"   - 실험 {j}:")
            print("     뽑은 수들:", ", ".join(str(n) for n in r["numbers"]))
            print(f"     총합: {format_decimal_with_spaces(r['sum'])}")
            print(f"     뽑은 횟수: {r['count']}")

if __name__ == "__main__":
    main()
