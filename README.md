# TRENDIT 배포 안내
1. index.html을 브라우저에서 열어 표지를 확인합니다.
2. GitHub에 새 저장소를 만들고 ZIP 내부 파일 전체(숨김 .github 포함)를 업로드합니다.
3. Settings > Secrets and variables > Actions > New repository secret에 OPENAI_API_KEY를 등록합니다. API 결제 및 웹 검색 지원 모델이 필요합니다. 키를 HTML에 넣지 마세요.
4. Settings > Pages > Source를 GitHub Actions로 설정합니다.
5. Actions > TRENDIT daily publication > Run workflow로 첫 실행을 테스트합니다. 성공하면 Pages 주소가 표시됩니다.
6. 스케줄은 한국시간 오전 6시 제작 시작입니다. 6:30 완료 목표이나 실행 지연 및 API 실패 가능성이 있습니다. 실패하면 기존 발행호 유지. 자동 검증은 형식 및 검색 실행 여부 검사이며 사실 자체의 독립 검증을 보장하지 않습니다.
7. 공개 Pages에는 개인정보를 넣지 마세요. 개인 전용 서버 인증은 미구현입니다. 북마크와 노트는 브라우저 로컬 저장소에만 저장됩니다.
현재 첫 발행호는 축약 샘플이며 실시간 검증되지 않았습니다. 커버는 추상 그래픽입니다. 실제 이미지 자동 수집은 미구현입니다. API 및 원격 배포는 계정 연결 전에는 테스트할 수 없습니다. 기존 ChatGPT 예약과는 별도 실행됩니다.
