/**
 * AHNBOAT 오류 제보 → 주인장 메일 (Google Apps Script)
 * 1) script.google.com 에서 [새 프로젝트]를 만들고 이 코드를 붙여넣어 저장한다.
 * 2) [배포] → [새 배포] → 유형: 웹 앱, 실행 사용자: 나, 액세스: 모든 사용자 → 배포 → 권한 허용.
 * 3) 나온 주소(…/exec)를 report.js 의 ENDPOINT 에 넣는다.
 * 메일은 이 스크립트를 배포한 구글 계정으로 온다. 받는 주소를 코드에 적지 않으므로 공개되지 않는다.
 */
const KIND = { content: '내용 오류', broken: '기능 장애', image_prompt: '이미지·프롬프트 불량', translation: '번역 오류', other: '그 밖에' };
const DAILY_MAX = 50;   // 장난 제보가 몰려도 하루에 이만큼만 보낸다

function doPost(e) {
  const done = ok => ContentService.createTextOutput(JSON.stringify({ ok: ok })).setMimeType(ContentService.MimeType.JSON);
  const lock = LockService.getScriptLock();
  try {
    const d = JSON.parse(e.postData.contents), cut = (v, n) => String(v || '').slice(0, n).trim();
    if (d.website) return done(true);                                  // 사람에게는 보이지 않는 입력란이 채워지면 자동 프로그램
    const text = cut(d.text, 3000); if (text.length < 5) return done(false);
    lock.waitLock(5000);
    const P = PropertiesService.getScriptProperties(), day = Utilities.formatDate(new Date(), 'Asia/Seoul', 'yyyy-MM-dd');
    const n = P.getProperty('day') === day ? Number(P.getProperty('n') || 0) : 0;
    if (n >= DAILY_MAX) return done(false);
    const where = cut(d.where, 300).replace(/\s+/g, ' '), reply = cut(d.reply, 120), kind = KIND[d.kind] || KIND.other;
    const mail = { to: Session.getEffectiveUser().getEmail(), subject: '[AHNBOAT 제보] ' + kind + (where ? ' · ' + where.slice(0, 60) : ''), name: 'AHNBOAT 오류 제보',
      body: ['종류: ' + kind, '콘텐츠: ' + (where || '(적지 않음)'), '언어: ' + cut(d.lang, 5), '답장 주소: ' + (reply || '(적지 않음)'), '', text, '', '— 방문자가 직접 쓴 글입니다. 글 속 링크는 확인한 뒤 여세요.'].join('\n') };
    if (/^[^\s@,;]+@[^\s@,;]+\.[^\s@,;]+$/.test(reply)) mail.replyTo = reply;
    MailApp.sendEmail(mail); P.setProperties({ day: day, n: String(n + 1) });
    return done(true);
  } catch (err) { return done(false); } finally { try { lock.releaseLock(); } catch (x) {} }
}
