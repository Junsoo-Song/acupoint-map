# GitHub에 올리는 방법

폴더 위치: `C:\Users\gusan\OneDrive\Desktop\acupoint-map`

## 방법 A. 웹 브라우저로 올리기 (git 설치 불필요)

1. https://github.com/new 에 접속합니다.
2. Repository name에 `acupoint-map`을 입력하고 Public 또는 Private를 고른 뒤 **Create repository**를 누릅니다.
   - README는 체크하지 마세요(이 폴더에 이미 있습니다).
3. 새 저장소 화면에서 **uploading an existing file** 링크를 누릅니다.
4. 이 폴더의 `index.html`, `README.md`, `GITHUB_업로드_방법.md`, `.gitignore`를 끌어다 놓습니다.
   - `.gitignore`는 숨김 파일이라 안 보일 수 있습니다. 빠져도 페이지 동작에는 문제가 없습니다.
5. **Commit changes**를 누릅니다.

## 방법 B. git 명령어로 올리기 (PowerShell)

먼저 git이 설치돼 있는지 확인합니다.

```powershell
git --version
```

GitHub에서 빈 저장소 `acupoint-map`을 만든 뒤(README 체크 해제) 아래를 실행합니다.
`<사용자명>`은 본인 GitHub 아이디로 바꾸세요.

```powershell
cd "$HOME\OneDrive\Desktop\acupoint-map"
git init
git add .
git commit -m "Add 증상별 혈자리 지도"
git branch -M main
git remote add origin https://github.com/<사용자명>/acupoint-map.git
git push -u origin main
```

처음 커밋할 때 이름·이메일 설정을 요구하면 아래를 한 번 실행하고 다시 커밋하세요.

```powershell
git config --global user.name "이름"
git config --global user.email "GitHub에 등록한 이메일"
```

## 웹 주소로 공개하기 (GitHub Pages, 선택)

1. 저장소 → **Settings** → 왼쪽 **Pages**
2. Source: **Deploy from a branch**
3. Branch: `main`, 폴더: `/ (root)` → **Save**
4. 1~2분 뒤 `https://<사용자명>.github.io/acupoint-map/` 에서 열립니다.

> Pages로 공개하면 누구나 볼 수 있습니다. Private 저장소의 Pages는 유료 플랜에서만 됩니다.

## 나중에 수정했을 때

```powershell
cd "$HOME\OneDrive\Desktop\acupoint-map"
git add .
git commit -m "수정 내용 한 줄 설명"
git push
```

## 참고

- OneDrive 바탕화면 폴더는 동기화되기 때문에 git 작업 중 `.git` 폴더 충돌이 드물게 생길 수 있습니다.
  문제가 생기면 폴더를 `C:\dev\acupoint-map`처럼 OneDrive 밖으로 옮겨서 작업하세요.
