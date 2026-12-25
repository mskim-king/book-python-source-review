# 깃(Git)을 임시 폴더에서 연습합니다. 내 진짜 저장소에는 아무것도 하지 않습니다.
set -e
export GIT_AUTHOR_NAME="연습생" GIT_AUTHOR_EMAIL="learner@example.invalid"
export GIT_COMMITTER_NAME="연습생" GIT_COMMITTER_EMAIL="learner@example.invalid"
export GIT_AUTHOR_DATE="2026-12-25T09:00:00+0900" GIT_COMMITTER_DATE="2026-12-25T09:00:00+0900"
cd "$(mktemp -d)"
git init -q -b main

printf 'print("안녕하세요")\n' > hello.py
printf 'practice_out/\n.env\n__pycache__/\n' > .gitignore
printf 'FAKE_API_KEY=dummy-not-a-real-key\n' > .env

echo '$ git status --short'
git status --short

echo '$ git add hello.py .gitignore'
git add hello.py .gitignore
echo '$ git commit -m "첫 번째 저장"'
git commit -q -m "첫 번째 저장"
echo '$ git status --short   (.env 는 목록에 나오지 않음)'
git status --short

printf 'print("안녕하세요, 파이썬")\n' > hello.py
echo '$ git diff'
git diff
git commit -q -am "인사말 고침"

echo '$ git log --oneline'
git log --oneline
