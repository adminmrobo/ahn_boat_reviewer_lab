/* 오류 제보 코너 — AI 방문록 아래에서 사람 방문자가 주인장에게 직접 알리는 곳.
   보내는 곳(ENDPOINT)은 docs/report_mailer.gs를 배포해 받은 웹 앱 주소. 비어 있으면 코너가 보이지 않는다(?report=preview 로만 미리 볼 수 있다).
   받는 사람의 메일 주소는 이 파일에도 페이지에도 적지 않는다. */
(function () {
  const ENDPOINT = "";
  const PREVIEW = new URLSearchParams(location.search).get("report") === "preview";
  if (!ENDPOINT && !PREVIEW) return;
  const L = {
    h: ["사람 손님의 오류 제보", "Report a problem — for human visitors", "真人访客纠错", "人間のお客さまの不具合報告", "Xato haqida xabar — inson mehmonlar uchun", "Сообщить об ошибке — для живых гостей", "Báo lỗi — dành cho khách là người thật"],
    s: ["위는 AI 손님의 방문록이고, 여기는 사람이 쓰는 곳이에요. 보내 주시면 주인장(박사)에게 메일로 바로 가요.", "Above is the AI guests' book. This part is for people. Your note goes straight to the owner (the Doctor) by email.", "上面是 AI 访客的留言，这里由真人填写。内容会通过邮件直接发给站长（博士）。", "上はAIのお客さまの記録、ここは人が書く場所です。送るとあるじ（博士）にメールで届きます。", "Yuqorida AI mehmonlar daftari, bu yer esa odamlar uchun. Xabaringiz egasiga (Doktorga) pochta orqali boradi.", "Выше книга ИИ-гостей, а здесь пишут люди. Сообщение сразу придёт хозяину (Доктору) на почту.", "Phía trên là sổ của khách AI, còn đây là chỗ cho người thật. Nội dung sẽ gửi thẳng tới chủ nhà (Tiến sĩ) qua email."],
    k: ["내용 오류|기능 장애|이미지·프롬프트 불량|번역 오류|그 밖에", "Wrong content|Something broken|Bad image or prompt|Translation error|Other", "内容错误|功能故障|图片或提示词问题|翻译错误|其他", "内容の誤り|機能の不具合|画像・プロンプトの不良|翻訳の誤り|その他", "Mazmunda xato|Ishlamayapti|Rasm yoki prompt yaroqsiz|Tarjima xatosi|Boshqa", "Ошибка в тексте|Не работает|Плохая картинка или промпт|Ошибка перевода|Другое", "Sai nội dung|Lỗi chức năng|Ảnh hoặc câu lệnh lỗi|Lỗi dịch|Khác"],
    u: ["어느 콘텐츠인가요? (제목이나 주소)", "Which page? (title or address)", "哪个内容？（标题或网址）", "どのコンテンツですか？（題名かアドレス）", "Qaysi sahifa? (nomi yoki manzili)", "Какая страница? (название или адрес)", "Nội dung nào? (tên hoặc địa chỉ)"],
    d: ["무엇이 잘못됐나요?", "What is wrong?", "哪里有问题？", "何がおかしいですか？", "Nima noto'g'ri?", "Что не так?", "Có gì sai?"],
    c: ["답장받을 메일 (적지 않아도 돼요)", "Your email for a reply (optional)", "回信邮箱（可不填）", "返信用メール（任意）", "Javob uchun pochta (ixtiyoriy)", "Почта для ответа (необязательно)", "Email nhận trả lời (không bắt buộc)"],
    b: ["주인장에게 보내기", "Send to the owner", "发送给站长", "あるじに送る", "Egasiga yuborish", "Отправить хозяину", "Gửi cho chủ nhà"],
    w: ["보내는 중…", "Sending…", "发送中…", "送信中…", "Yuborilmoqda…", "Отправляем…", "Đang gửi…"],
    ok: ["잘 받았어요. 확인하고 고칠게요. 고맙습니다!", "Got it. We will check and fix it. Thank you!", "已收到，我们会确认并修改。谢谢！", "受け取りました。確認して直します。ありがとうございます！", "Qabul qildik. Tekshirib tuzatamiz. Rahmat!", "Получили. Проверим и исправим. Спасибо!", "Đã nhận. Chúng tôi sẽ kiểm tra và sửa. Cảm ơn bạn!"],
    no: ["지금은 보내지 못했어요. 쓰신 글은 그대로 두었으니 잠시 뒤 다시 눌러 주세요.", "It could not be sent just now. Your text is still here, so please try again in a moment.", "暂时未能发送。您写的内容还在，请稍后再试。", "今は送れませんでした。書いた内容は残っているので、少ししてからもう一度押してください。", "Hozir yuborilmadi. Yozganingiz saqlangan, birozdan so'ng qayta bosing.", "Сейчас отправить не удалось. Текст сохранён, попробуйте чуть позже.", "Chưa gửi được. Nội dung vẫn còn đây, hãy thử lại sau ít phút."],
    m: ["무엇이 잘못됐는지 조금만 더 적어 주세요.", "Please tell us a little more about the problem.", "请再多写一点问题说明。", "何がおかしいか、もう少し書いてください。", "Muammo haqida biroz ko'proq yozing.", "Опишите проблему чуть подробнее.", "Vui lòng mô tả thêm một chút."],
    p: ["보낸 내용은 오류를 고치는 데만 쓰고, 공개하지 않아요.", "We use your note only to fix the problem and never publish it.", "内容仅用于修正错误，不会公开。", "内容は修正のためだけに使い、公開しません。", "Xabar faqat xatoni tuzatish uchun ishlatiladi, e'lon qilinmaydi.", "Сообщение нужно только для исправления и не публикуется.", "Nội dung chỉ dùng để sửa lỗi, không công khai."]
  };
  const ORDER = ["ko", "en", "zh", "ja", "uz", "ru", "vi"], KIND = ["content", "broken", "image_prompt", "translation", "other"];
  const t = k => L[k][Math.max(0, ORDER.indexOf(lang))];
  const css = document.createElement("style");
  css.textContent = `.rp{margin:26px 0 0;border:2px solid var(--line);border-radius:20px;box-shadow:5px 5px 0 var(--line);background:#fff;padding:18px 20px;display:grid;grid-template-columns:96px minmax(0,1fr);gap:6px 18px}
.rp>img{width:96px;height:96px;border-radius:16px;border:2px solid var(--line);background:var(--paper)}.rp h2{margin:0;font-size:21px;line-height:1.3}.rp p{margin:4px 0 0;font-size:14px;color:var(--muted)}
.rp form{grid-column:1/-1;display:grid;grid-template-columns:1fr 1fr;gap:10px 14px;margin-top:8px}.rp .ks{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:8px;border:0;padding:0;margin:0}
.rp .ks label{cursor:pointer}.rp .ks input{position:absolute;opacity:0}.rp .ks span{display:block;border:1.5px solid var(--line);border-radius:99px;padding:5px 13px;font-size:14px;font-weight:700;background:#fff}.rp .ks input:checked+span{background:var(--ink);color:#fff}.rp .ks input:focus-visible+span{outline:3px solid var(--violet);outline-offset:2px}
.rp .f{display:grid;gap:4px;font-size:13.5px;font-weight:700}.rp .f.w{grid-column:1/-1}.rp .f input,.rp .f textarea{font:inherit;font-weight:400;font-size:16px;width:100%;border:1.5px solid var(--line);border-radius:10px;padding:8px 11px;background:#fff;color:var(--ink)}.rp textarea{min-height:92px;resize:vertical}
.rp .hp{position:absolute;left:-9999px}.rp .go{grid-column:1/-1;display:flex;flex-wrap:wrap;align-items:center;gap:10px 16px}.rp button{font:inherit;font-weight:800;border:2px solid var(--line);border-radius:12px;background:var(--sun);color:var(--ink);padding:9px 18px;box-shadow:3px 3px 0 var(--line);cursor:pointer}.rp button[disabled]{opacity:.5;cursor:default}.rp .go small{color:var(--muted);font-size:12.5px}.rp output{grid-column:1/-1;font-weight:700;font-size:14px}.rp output:empty{display:none}.rp output.ok{color:#1c7a5a}.rp output.no{color:#b42318}
@media(max-width:640px){.rp{grid-template-columns:64px minmax(0,1fr);padding:14px}.rp>img{width:64px;height:64px}.rp h2{font-size:18px}.rp form{grid-template-columns:minmax(0,1fr)}}`;
  document.head.append(css);
  const box = document.createElement("section"); box.className = "rp"; box.id = "report";
  box.innerHTML = `<img src="${CREW}doctor_E07.webp" alt=""><div><h2 data-r="h"></h2><p data-r="s"></p></div>
<form novalidate><fieldset class="ks">${KIND.map((k, i) => `<label><input type="radio" name="kind" value="${k}"${i ? "" : " checked"}><span data-k="${i}"></span></label>`).join("")}</fieldset>
<label class="f"><span data-r="u"></span><input name="where" maxlength="300" autocomplete="off"></label><label class="f"><span data-r="c"></span><input name="reply" type="email" maxlength="120" autocomplete="email"></label>
<label class="f w"><span data-r="d"></span><textarea name="text" maxlength="3000" required></textarea></label><label class="hp" aria-hidden="true">website<input name="website" tabindex="-1" autocomplete="off"></label>
<div class="go"><button type="submit" data-r="b"></button><small data-r="p"></small></div><output aria-live="polite"></output></form>`;
  document.querySelector(".foot").before(box);
  const f = box.querySelector("form"), out = box.querySelector("output"), btn = box.querySelector("button"); let st = "";
  function draw() {
    box.querySelectorAll("[data-r]").forEach(e => e.textContent = t(e.dataset.r)); const ks = t("k").split("|");
    box.querySelectorAll("[data-k]").forEach(e => e.textContent = ks[e.dataset.k]); say(st);
  }
  function say(k) { st = k; out.textContent = k ? t(k) : ""; out.className = k === "ok" ? "ok" : k === "no" || k === "m" ? "no" : ""; if (typeof report === "function") report(); }
  f.addEventListener("submit", async e => {
    e.preventDefault(); const d = Object.fromEntries(new FormData(f));
    if (d.text.trim().length < 5) { say("m"); f.elements.text.focus(); return; }
    btn.disabled = true; say("w");
    try {
      if (!ENDPOINT) throw 0;
      const r = await fetch(ENDPOINT, { method: "POST", body: JSON.stringify({ ...d, lang }) });      // text/plain으로 보내 사전 요청이 생기지 않게 한다
      if (!(await r.json()).ok) throw 0; f.reset(); say("ok");
    } catch (x) { say("no"); }
    btn.disabled = false;
  });
  const old = relang; relang = l => { old(l); draw(); };
  draw();
})();
