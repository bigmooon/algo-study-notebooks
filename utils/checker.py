"""문제 자동 채점기와 이전 주제 복습 퀴즈. 모든 노트북에서 공용으로 import해서 쓴다."""


def check(func, cases):
    """cases = [(args_tuple, expected), ...] 를 받아 func(*args)를 실행하고 결과를 표로 출력한다.

    args_tuple가 dict면 키워드 인자로 호출한다.
    """
    passed = 0
    for i, (args, expected) in enumerate(cases, 1):
        try:
            actual = func(**args) if isinstance(args, dict) else func(*args)
        except Exception as e:
            print(f"❌ case {i}: 실행 중 예외 발생 -> {e!r}")
            continue
        ok = actual == expected
        passed += ok
        mark = "✅" if ok else "❌"
        print(f"{mark} case {i}: 입력={args} 기대값={expected!r} 실제값={actual!r}")
    print(f"\n{passed}/{len(cases)} 통과")
    return passed == len(cases)


def recap_quiz(qa_list):
    """[(질문, 정답, 짧은해설), ...]을 input()으로 물어보고 즉시 정오 피드백.

    빈 입력(엔터만)을 넣으면 바로 정답을 보여주고 넘어간다. 표준입력을 받을 수 없는 환경(예: 헤드리스
    자동 실행)에서는 안내만 출력하고 전부 건너뛴다.
    """
    for q, answer, explain in qa_list:
        try:
            user = input(f"Q. {q}\n> ").strip()
        except Exception:
            print("(입력 환경이 아니어서 건너뜁니다)")
            break
        if not user:
            print(f"정답: {answer}  — {explain}\n")
            continue
        if user == str(answer):
            print(f"✅ 정답! — {explain}\n")
        else:
            print(f"❌ 오답. 정답: {answer}  — {explain}\n")
