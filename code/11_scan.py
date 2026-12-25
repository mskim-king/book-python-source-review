# 코드를 "실행하지 않고" 읽어서 위험 신호가 있는 줄을 찾아 주는 점검 도우미
import ast
import re
import sys

CALLS = {
    "삭제": {"os.remove", "os.unlink", "os.rmdir", "shutil.rmtree"},
    "이동·이름 변경": {"shutil.move", "os.rename", "os.replace"},
    "프로그램 실행": {"os.system", "eval", "exec"},
    "외부 전송 가능": {"urllib.request.urlopen", "urllib.request.Request"},
}
QUESTIONS = {
    "삭제": "무엇을 지우나? 복사본·미리 보기가 있나?",
    "이동·이름 변경": "원본이 사라지지 않나? 이름이 겹치면?",
    "프로그램 실행": "누가 넣은 글자를 실행하나? 꼭 필요한가?",
    "외부 전송 가능": "무엇을 어디로 보내나? 허락된 곳인가?",
    "쓰기 모드": "원본을 덮어쓰지 않나?",
    "키 노출": "코드에 키가 적혀 있다. 환경 변수로 바꿀 수 있나?",
}


def dotted(node):
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        base = dotted(node.value)
        return f"{base}.{node.attr}" if base else node.attr
    return ""


def scan(source):
    findings = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Call):
            name = dotted(node.func)
            for category, names in CALLS.items():
                if name in names or (category == "삭제" and name.endswith(".unlink")):
                    findings.append((node.lineno, category, name + "()"))
            if name == "open":
                mode = ""
                if len(node.args) > 1 and isinstance(node.args[1], ast.Constant):
                    mode = str(node.args[1].value)
                for kw in node.keywords:
                    if kw.arg == "mode" and isinstance(kw.value, ast.Constant):
                        mode = str(kw.value.value)
                if any(c in mode for c in "wax"):
                    findings.append((node.lineno, "쓰기 모드", f"open(..., '{mode}')"))
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            if re.search(r"sk-[A-Za-z0-9-]{6,}", node.value):
                findings.append((node.lineno, "키 노출", "키처럼 보이는 글자"))
    return sorted(set(findings))


if __name__ == "__main__":
    path = sys.argv[1]
    with open(path, encoding="utf-8") as f:
        found = scan(f.read())
    if not found:
        print("위험 신호를 찾지 못했습니다. (그래도 사람이 읽어야 합니다)")
    for line, category, what in found:
        print(f"{line:>3}번째 줄 [{category}] {what}")
        print(f"      → 질문: {QUESTIONS[category]}")
    print("합계:", len(found), "개")
