# 부산대 커리어랩 · Vibe Lab 1일차

[실습실 바로 열기](https://hyejungyun.github.io/pnu-vibe-lab/) · [완성 캘린더 예시](https://hyejungyun.github.io/pnu-vibe-lab/calendar.html)

무료 Gemini 또는 ChatGPT로 취업 공고 캘린더를 만드는 120분 실습입니다. 학생은 GitHub 로그인 없이 실습실을 열 수 있습니다. 2단계에서 무료 한도에 걸리면 ‘기본 예제로 실행’을 누르세요.

개인별로 저장한 HTML과 프로젝트 파일은 본인이 보관하세요. 실습용 공고의 모집 여부와 마감일은 반드시 원문에서 확인하세요.

---

# Vibe Lab 1일차 · 강사용 GitHub 게시 안내

이 패키지에는 첫날 실습실과 공고 예시, 공개 목록 갱신 도구만 들어 있습니다. 다운로드한 개인 앱과 프로젝트, 찜이나 메모는 저장소에 올리지 마세요. 공개 저장소의 코드와 수업 자료는 누구나 볼 수 있습니다. 강의용으로 공개해도 되는 자료와 출처만 사용하세요.

## 처음 한 번 설정하기

1. GitHub에 전용 공개 저장소를 만드세요. 기본 브랜치를 main으로 둡니다.
2. 압축을 푼 뒤 GitHub Desktop 등으로 저장소 최상위에 site 폴더, collect.py, README.md, .github 폴더를 그대로 넣고 커밋하고 푸시합니다. 숨김 폴더 .github/workflows/pages.yml이 누락되지 않았는지 확인하세요. ZIP 자체를 올리면 실행되지 않습니다.
3. 저장소의 Settings → Pages → Build and deployment → Source에서 GitHub Actions를 선택합니다.
4. Actions → Vibe Lab → Run workflow에서 main을 한 번 실행합니다. 설정 전 첫 자동 실행이 실패했으면 이 단계에서 다시 실행하세요.
5. deploy 작업 성공 후 Settings → Pages에 표시된 공개 주소를 여세요. 이 주소를 수업에서 공유합니다. 저장소의 코드 보기 주소와 다릅니다.

## 수업 전 점검

- 학생은 실습 페이지를 브라우저로 열기만 하면 됩니다. 첫 화면의 ‘출처 확인’에서 날짜와 건수를 보세요. 같은 주소의 notices.json에서도 fetched와 sources를 확인할 수 있습니다.
- 실습실 또는 완성된 my-career.html을 열면 쿠팡과 크래프톤은 직접 조회합니다. 부산대 본부·취업공지·일반채용·현장실습, 인크루트 부산·인턴, 공모아뷰는 마지막으로 게시한 목록을 읽습니다. 웹 실습실에서 저장한 개인 앱에 이 목록의 절대 주소가 자동으로 들어갑니다.
- 로컬에서 이미 저장한 앱은 다시 내보내야 합니다. 로컬 실습실 5단계에서 강사 제공 목록 주소를 입력할 수도 있습니다. 게시 주소 뒤에 슬래시 하나와 notices.json을 붙인 HTTPS 주소를 사용하세요.
- 배포 후 강사도 예제를 저장해 브라우저에서 직접 열어 ‘출처별 확인 시각’을 확인하세요. 브라우저의 외부 읽기 제한 또는 출처별 접속 제한이 있으면 이전 자료가 표시될 수 있습니다.
- 저장한 찜과 메모는 브라우저의 해당 저장 공간에 남습니다. 기기 간 동기화되지 않으며 브라우저 데이터 삭제 시 사라질 수 있습니다. 지원서나 민감한 개인정보를 저장하지 마세요. 다른 서비스와 출처가 겹치지 않는 전용 웹 주소를 권장합니다.

## 운영

약 3시간 간격으로 최신 목록을 수집해 배포합니다. 실제 실행이 지연될 수 있습니다. 수집이 모두 실패하면 이전 배포를 유지합니다. 출처 일부가 실패하면 해당 출처는 이전 자료와 시각을 사용합니다. 오류 기록은 Actions 실행 내역에서 확인하세요. 공개 저장소의 활동이 60일 없으면 예약 실행이 정지될 수 있습니다. 특강 뒤 중지하는 경우 Actions에서 Vibe Lab 워크플로를 비활성화하세요.

[Pages 설정 문서](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) · [예약 실행 제약](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)

