/* Washborne: the LM Studio demo at the top of the homepage. It opens with one sample question already answered, so
   it is never an empty box, and visitors can ask their own questions about the sample files. The answers are written in advance for those files, and nothing typed
   here is sent anywhere. */
(function () {
  var box = document.querySelector('[data-chat-demo]');
  if (!box) return;
  var log = box.querySelector('[data-chat-log]');
  var bar = box.querySelector('[data-chat-bar]');
  var field = box.querySelector('[data-chat-field]');
  var input = box.querySelector('[data-chat-input]');
  var question = box.querySelector('[data-chat-q]');
  var dots = box.querySelector('[data-chat-thinking]');
  var steps = box.querySelectorAll('[data-chat-step]');
  var live = box.querySelector('[data-chat-live]');
  var cap = box.parentNode.querySelector('[data-chat-cap]');
  if (!log || !bar || !field || !input || !question || !dots) return;

  var reduce = !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
  var timers = [];
  function later(fn, ms) { timers.push(setTimeout(fn, ms)); }
  function stop() { while (timers.length) clearTimeout(timers.pop()); }
  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  }

  /* Prepared answers for the sample files (48 sample emails and an IEP draft). None of this is client data. */
  var A = {
    timeline: {
      intro: 'Here is the timeline from the 48 emails:',
      rows: [['Mar 4', 'Parent asks for a full reevaluation.', '1'],
             ['Apr 11', 'CSE meeting. Parent asks for a 1:1 aide.', '2'],
             ['May 20', 'Parent asks for the final IEP in writing.', '3']],
      src: ['email_0304', 'email_0411', 'email_0520']
    },
    missing: {
      intro: 'Not everything. Checked against the parent\u2019s requests:',
      rows: [['Covered', 'Full reevaluation. Testing is listed on page 2.', '1'],
             ['Missing', '1:1 aide. Asked for on Apr 11, not in the draft.', '2', 'is-miss'],
             ['Open', 'Final IEP in writing. Asked for on May 20, no reply yet.', '3']],
      src: ['IEP draft.pdf p.2', 'email_0411', 'email_0520']
    },
    aide: {
      intro: '4 of the 48 emails mention a 1:1 aide:',
      rows: [['Apr 2', 'School psychologist notes the student needs support in class.', '1'],
             ['Apr 11', 'Parent asks for a 1:1 aide at the CSE meeting.', '2'],
             ['Apr 15', 'District says it will consider an aide at the next review.', '3'],
             ['May 3', 'Parent asks again. No answer in the thread.', '4']],
      src: ['email_0402', 'email_0411', 'email_0415', 'email_0503']
    },
    iep: {
      intro: 'The IEP draft lists:',
      rows: [['Class', '12:1:1 special class.', '1'],
             ['Speech', '2 sessions a week, 30 minutes each.', '1'],
             ['OT', '1 session a week, 30 minutes.', '1'],
             ['Aide', 'None listed, though the parent asked for one.', '1', 'is-miss']],
      src: ['IEP draft.pdf p.4']
    },
    reply: {
      intro: 'Here is a draft reply to the parent\u2019s May 20 email:',
      quote: 'Dear [Parent name], thank you for your email of May 20. We have asked the district again for the final IEP ' +
             'in writing and for its decision on the 1:1 aide you requested on April 11. We will send you both as soon ' +
             'as we receive them.',
      note: 'Review before sending.',
      src: ['email_0411', 'email_0520']
    },
    summary: {
      intro: 'Summary of the 48 emails, Mar 4 to May 20:',
      body: 'The parent asked for a full reevaluation, and testing was done in April. At the Apr 11 CSE meeting the ' +
            'parent asked for a 1:1 aide, and the district said it would consider one at the next review. The IEP ' +
            'draft leaves the aide out, and the parent\u2019s May 20 request for the final IEP in writing has no reply yet.',
      src: ['email_0304', 'email_0411', 'email_0415', 'email_0520', 'IEP draft.pdf']
    },
    dates: {
      intro: 'Two dates in the emails to watch:',
      rows: [['Jun 1', 'The parent wants the final IEP in writing by this date.', '1'],
             ['Jun 10', 'Next CSE review, proposed by the district.', '2']],
      src: ['email_0520', 'email_0415']
    },
    privacy: {
      body: 'Nothing you type here leaves your browser, and this demo answers from prepared text. In a real Washborne ' +
            'setup, LM Studio runs on a computer in your office, so your files and your questions stay there.'
    },
    other: {
      body: 'This demo only knows the 48 sample emails and the IEP draft, and its answers are written in advance. Try ' +
            'one of the questions above. On a real Washborne computer, you can ask about your own files.'
    }
  };

  var RULES = [
    ['privacy', [[/\bcloud\b/, 4], [/\bprivate\b/, 3], [/\bprivacy\b/, 4], [/\binternet\b/, 3], [/\bchat ?gpt\b/, 4],
                 [/\bopenai\b/, 4], [/\bsecur/, 3], [/\bconfidential/, 3], [/\bleaves?\b/, 2], [/\bstored?\b/, 2],
                 [/\bmy data\b/, 2]]],
    ['missing', [[/\bmiss/, 3], [/\binclud/, 3], [/\beverything\b/, 2], [/\bcover/, 2], [/\bleft out\b/, 3],
                 [/\bgaps?\b/, 2], [/\bcompar/, 2], [/\bcheck/, 1], [/\biep\b/, 1], [/\bmatch/, 1]]],
    ['aide', [[/\baides?\b/, 4], [/\b1 ?: ?1\b/, 4], [/\bone[ -]on[ -]one\b/, 4], [/\bpara(professional)?s?\b/, 3]]],
    ['iep', [[/\biep\b/, 2], [/\bservices?\b/, 3], [/\bspeech\b/, 3], [/\bot\b/, 2], [/\boccupational\b/, 3],
             [/\bclass\b/, 2], [/\bratio\b/, 3], [/\bpdf\b/, 1]]],
    ['reply', [[/\brepl(y|ies)\b/, 4], [/\brespon/, 3], [/\bwrite\b/, 2], [/\bletter\b/, 2],
               [/\bdraft (a|an|the) (reply|response|email|letter|note)\b/, 4], [/\bemail (back|the parent)\b/, 3]]],
    ['summary', [[/\bsummar/, 4], [/\boverview\b/, 4], [/\bso far\b/, 2], [/\bstatus\b/, 2], [/\bwhat happened\b/, 3],
                 [/\brecap\b/, 4], [/\bbackground\b/, 2], [/\bcatch me up\b/, 4]]],
    ['dates', [[/\bdeadlines?\b/, 4], [/\bdue\b/, 3], [/\bupcoming\b/, 3], [/\bcoming up\b/, 3], [/\bcalendar\b/, 3],
               [/\bnext\b/, 1], [/\bwhen\b/, 1], [/\bdates?\b/, 1]]],
    ['timeline', [[/\btimeline\b/, 4], [/\bcse\b/, 2], [/\bmeetings?\b/, 2], [/\bchronolog/, 4], [/\bhistory\b/, 2],
                  [/\beach time\b/, 2]]]
  ];

  var SUGGEST = ['What is missing from the IEP?', 'Emails about the 1:1 aide',
                 'Draft a reply to the parent', 'Summarize the case so far'];

  function pick(q) {
    var t = q.toLowerCase().replace(/[\u2018\u2019]/g, "'");
    var best = 'other', top = 0;
    for (var i = 0; i < RULES.length; i++) {
      var score = 0, list = RULES[i][1];
      for (var j = 0; j < list.length; j++) if (list[j][0].test(t)) score += list[j][1];
      if (score > top) { top = score; best = RULES[i][0]; }
    }
    return best;
  }

  function words(node, text, speed, next) {
    if (reduce) { node.textContent = text; next(); return; }
    var parts = text.split(' '), i = 0;
    (function step() {
      i += 1;
      node.textContent = parts.slice(0, i).join(' ');
      if (i < parts.length) later(step, speed); else next();
    })();
  }

  function answer(key, q) {
    stop();
    var a = A[key] || A.other;
    var plain = [];
    var queue = [];
    log.innerHTML = '';
    if (live) live.textContent = '';
    log.appendChild(el('p', 'wbm-q wbm-new', q));
    var wrap = el('div', 'wbm-a is-wait');
    var think = el('span', 'wbm-thinking is-in');
    think.innerHTML = '<i></i><i></i><i></i>';
    wrap.appendChild(think);
    log.appendChild(wrap);

    if (a.intro) queue.push(function (next) {
      var p = el('p', 'wbm-new');
      wrap.appendChild(p);
      plain.push(a.intro);
      words(p, a.intro, 30, next);
    });
    if (a.rows) queue.push(function (next) {
      var ol = el('ol', 'wbm-list');
      var k = 0;
      wrap.appendChild(ol);
      (function row() {
        if (k >= a.rows.length) { next(); return; }
        var r = a.rows[k++];
        var li = el('li', 'wbm-new');
        li.appendChild(el('span', 'wbm-date' + (r[3] ? ' ' + r[3] : ''), r[0]));
        li.appendChild(el('span', 'wbm-text', r[1]));
        li.appendChild(el('sup', '', r[2] || ''));
        ol.appendChild(li);
        plain.push(r[0] + ': ' + r[1]);
        later(row, reduce ? 0 : 260);
      })();
    });
    if (a.body) queue.push(function (next) {
      var p = el('p', 'wbm-new' + (a.intro ? ' wbm-more' : ''));
      wrap.appendChild(p);
      plain.push(a.body);
      words(p, a.body, 22, next);
    });
    if (a.quote) queue.push(function (next) {
      var p = el('p', 'wbm-quote wbm-new');
      wrap.appendChild(p);
      plain.push(a.quote);
      words(p, a.quote, 22, next);
    });
    if (a.note) queue.push(function (next) {
      wrap.appendChild(el('p', 'wbm-note wbm-new', a.note));
      plain.push(a.note);
      next();
    });
    if (a.src) queue.push(function (next) {
      var s = el('div', 'wbm-src wbm-new');
      s.appendChild(el('span', '', 'Sources'));
      for (var m = 0; m < a.src.length; m++) s.appendChild(el('span', 'wbm-chip', (m + 1) + ' ' + a.src[m]));
      wrap.appendChild(s);
      next();
    });

    function run() {
      if (!queue.length) { if (live) live.textContent = plain.join(' '); return; }
      queue.shift()(function () { later(run, reduce ? 0 : 120); });
    }
    later(function () {
      wrap.removeChild(think);
      wrap.className = 'wbm-a';
      run();
    }, reduce ? 0 : 650 + Math.random() * 350);
  }

  function go(q) { answer(pick(q), q); }

  function enable() {
    var form = el('form', 'wbm-input wbm-form');
    var label = el('label', 'wbm-sr', 'Ask about the sample emails');
    var ask = el('input', 'wbm-ask');
    var send = el('button', 'wbm-send', 'Ask');
    var tries = el('div', 'wbm-try');
    form.setAttribute('novalidate', '');
    label.setAttribute('for', 'wbm-ask');
    ask.id = 'wbm-ask';
    ask.type = 'text';
    ask.maxLength = 200;
    ask.setAttribute('autocomplete', 'off');
    ask.setAttribute('enterkeyhint', 'send');
    ask.placeholder = 'Ask about the sample emails';
    send.type = 'submit';
    form.appendChild(label);
    form.appendChild(ask);
    form.appendChild(send);
    tries.setAttribute('role', 'group');
    tries.setAttribute('aria-label', 'Suggested questions');
    for (var i = 0; i < SUGGEST.length; i++) {
      var b = el('button', '', SUGGEST[i]);
      b.type = 'button';
      b.addEventListener('click', function () { go(this.textContent); });
      tries.appendChild(b);
    }
    bar.parentNode.insertBefore(tries, bar);
    bar.parentNode.replaceChild(form, bar);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var q = ask.value.replace(/\s+/g, ' ').trim();
      if (!q) { ask.focus(); return; }
      ask.value = '';
      go(q);
    });
    if (cap) cap.textContent = 'Try it with sample files, not client data. The answers are written in advance, and ' +
      'nothing you type leaves your browser.';
    box.classList.add('is-live');
    return ask;
  }

  /* The opening sample question, typed once when the demo comes into view. */
  var text = question.textContent;
  var resting = input.textContent;
  var done = false;

  function finish(focus) {
    if (done) return;
    done = true;
    stop();
    field.classList.remove('is-typing');
    input.textContent = resting;
    box.classList.remove('is-anim');
    dots.classList.remove('is-in');
    var ask = enable();
    if (focus) ask.focus();
  }

  /* Open with the sample answer already showing (December 18, 2026). The typing animation below is kept but not run. */
  finish(false); return;

  function reveal(node, ms) { later(function () { node.classList.add('is-in'); }, ms); }
  function type(i) {
    input.textContent = text.slice(0, i);
    if (i < text.length) later(function () { type(i + 1); }, 22 + Math.random() * 34);
    else later(sendIntro, 550);
  }
  function sendIntro() {
    field.classList.remove('is-typing');
    input.textContent = resting;
    question.classList.add('is-in');
    later(function () { dots.classList.add('is-in'); }, 250);
    later(function () {
      dots.classList.remove('is-in');
      for (var s = 0; s < steps.length; s++) reveal(steps[s], s * 350);
      later(function () { finish(false); }, steps.length * 350 + 500);
    }, 1600);
  }

  box.classList.add('is-anim');
  box.addEventListener('click', function () { if (!done) finish(true); });
  var seen = new IntersectionObserver(function (entries) {
    if (done || !entries[0].isIntersecting) return;
    seen.disconnect();
    field.classList.add('is-typing');
    input.textContent = '';
    later(function () { type(1); }, 600);
  }, { threshold: 0.25 });
  seen.observe(box);
})();
