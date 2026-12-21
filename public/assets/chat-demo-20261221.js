/* Washborne: the LM Studio demo at the top of the homepage (December 20, 2026: the insurance defense caption
   now says its answers are written in advance, like the tax law caption).
   Two fictional sample files, one per tab: an IRS audit (tax law, shown first) and an insurance defense claim file.
   Each tab opens with its sample answer already showing. Visitors can ask their own questions, which are matched to
   answers written in advance for the sample files, and tap any source to read the passage it came from.
   None of this is client data, and nothing typed here is sent anywhere. */
(function () {
  var box = document.querySelector('[data-chat-demo]');
  if (!box) return;
  var fig = box.parentNode;
  var log = box.querySelector('[data-chat-log]');
  var bar = box.querySelector('[data-chat-bar]');
  var files = box.querySelector('[data-chat-files]');
  var live = box.querySelector('[data-chat-live]');
  var cap = fig.querySelector('[data-chat-cap]');
  var tabs = fig.querySelectorAll('[data-demo-tab]');
  if (!log || !bar || !files) return;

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

  var PRIVACY = {
    body: 'Nothing you type here leaves your browser, and this demo answers from prepared text. In a real Washborne ' +
          'setup, LM Studio runs on a computer in your office, so your files and your questions stay there.'
  };
  var PRIVACY_RULES = [[/\bcloud\b/, 4], [/\bprivate\b/, 3], [/\bprivacy\b/, 4], [/\binternet\b/, 3],
                       [/\bchat ?gpt\b/, 4], [/\bopenai\b/, 4], [/\bsecur/, 3], [/\bconfidential/, 3],
                       [/\bleaves?\b/, 2], [/\bstored?\b/, 2], [/\bmy data\b/, 2]];

  /* Prepared answers for the fictional sample files. In each passage, [[ ]] marks the words the answer relies on. */
  var DEMOS = {
    tax: {
      files: ['41 sample emails', 'IRS letters.pdf', '2023 Form 1040.pdf'],
      q: 'Build a timeline of the client\u2019s IRS audit, with every deadline. Cite the document behind each entry.',
      first: 'timeline',
      ask: 'Ask about the sample IRS file',
      cap: 'Fictional IRS audit file, not client data. Tap any source to read its passage. The answers are written ' +
           'in advance, and nothing you type leaves your browser.',
      suggest: ['What deadlines are coming up?', 'What is the IRS still missing?', 'Which expenses were disallowed?',
                'Draft a reply to the IRS', 'Summarize the audit so far'],
      A: {
        timeline: {
          intro: 'Here is the audit timeline from the IRS letters and 41 emails:',
          rows: [['Feb 9', 'IRS opens an audit of the 2023 return and asks for receipts and a mileage log.', '1'],
                 ['Mar 26', 'Client sends receipts and bank statements. No mileage log.', '2'],
                 ['Apr 14', 'IRS asks again for the mileage log, due May 5.', '3'],
                 ['Jun 8', 'IRS proposes $7,740 more tax and a $1,548 penalty. Reply due Jul 8.', '4']],
          src: ['IRS letters p.1', 'email_0326', 'IRS letters p.6', 'IRS letters p.8']
        },
        dates: {
          intro: 'Two dates to watch:',
          rows: [['Jun 30', 'The client says she will send the rebuilt mileage log by this date.', '1'],
                 ['Jul 8', 'Reply to the IRS 30-day letter: agree, send more records, or ask for an Appeals conference.',
                  '2', 'is-miss']],
          src: ['email_0612', 'IRS letters p.8']
        },
        missing: {
          intro: 'Checked against what the IRS asked for:',
          rows: [['Sent', 'Travel and meal receipts, Mar 26.', '1'],
                 ['Sent', 'Bank statements for 2023, Mar 26.', '1'],
                 ['Missing', 'Mileage log. Asked for on Feb 9 and again on Apr 14.', '2', 'is-miss'],
                 ['Missing', 'Proof the home office is used only for business.', '3', 'is-miss']],
          src: ['email_0326', 'IRS letters p.6', 'IRS letters p.2']
        },
        disallowed: {
          intro: 'The IRS report disallows $24,200 of the $38,400 it questioned:',
          rows: [['Car', '$14,200. No mileage log.', '1', 'is-miss'],
                 ['Office', '$7,700. Not shown to be used only for business.', '1', 'is-miss'],
                 ['Meals', '$2,300 of $4,900. No business purpose recorded.', '1', 'is-miss'],
                 ['Travel', '$11,600, allowed in full.', '2']],
          src: ['IRS letters p.12', 'IRS letters p.10']
        },
        owe: {
          intro: 'The IRS report proposes:',
          rows: [['Tax', '$7,740 more for 2023.', '1'],
                 ['Penalty', '$1,548, which is 20% of the added tax.', '1'],
                 ['Total', '$9,288, plus interest.', '1']],
          src: ['IRS letters p.10']
        },
        penalty: {
          body: 'The report adds a 20% accuracy-related penalty: $1,548 on the $7,740 of added tax. The IRS ' +
                'explanation points to negligence, mainly the car expenses claimed without a mileage log.',
          src: ['IRS letters p.10', 'IRS letters p.13']
        },
        claimed: {
          intro: 'The 2023 Schedule C claimed $38,400 in the expenses under audit:',
          rows: [['Line 9', 'Car and truck expenses, $14,200.', '1'],
                 ['Line 24a', 'Travel, $11,600.', '1'],
                 ['Line 24b', 'Meals, $4,900.', '1'],
                 ['Line 30', 'Home office, $7,700.', '1']],
          src: ['Form 1040 Sch. C']
        },
        reply: {
          intro: 'Here is a draft request for an Appeals conference. The tax and penalty total under $25,000, so a ' +
                 'short letter can be used instead of a formal protest:',
          quote: 'Re: [Client name], Form 1040, 2023. We represent the taxpayer under the Form 2848 on file. We do not ' +
                 'agree with some of the changes in your letter of June 8 and request a conference with the IRS ' +
                 'Independent Office of Appeals. We disagree with the disallowed car and truck expenses of $14,200: ' +
                 'the taxpayer is rebuilding her 2023 mileage log from her calendar and client invoices and will send ' +
                 'it by June 30. We also disagree with the accuracy-related penalty.',
          note: 'Review before sending.',
          src: ['IRS letters p.8', 'email_0612']
        },
        summary: {
          intro: 'Summary of the audit so far:',
          body: 'The IRS opened an audit of the 2023 return on Feb 9, questioning $38,400 in business expenses. The ' +
                'client sent receipts and bank statements on Mar 26 but had never kept a mileage log. On Jun 8 the IRS ' +
                'proposed disallowing $24,200 of the expenses, for $7,740 more tax and a $1,548 penalty. A reply is ' +
                'due by Jul 8, and the client says she can rebuild the mileage log by Jun 30.',
          src: ['IRS letters p.1', 'email_0326', 'IRS letters p.8', 'email_0612']
        },
        privacy: PRIVACY,
        other: {
          body: 'This demo only knows the sample IRS file, and its answers are written in advance. Try one of the ' +
                'questions above, or the Insurance defense tab. On a real Washborne computer, you can ask about your ' +
                'own files.'
        }
      },
      RULES: [
        ['privacy', PRIVACY_RULES],
        ['missing', [[/\bmiss/, 3], [/\bstill (need|want)/, 3], [/\boutstanding\b/, 3], [/\bnot (been )?sent\b/, 3],
                     [/\b(have ?n.?t|did ?n.?t|never) sen[dt]\b/, 3], [/\bgaps?\b/, 2], [/\basked for\b/, 2],
                     [/\brequest(s|ed)?\b/, 1], [/\bidr\b/, 3], [/\b4564\b/, 3], [/\bwhat does the irs (want|need)\b/, 3],
                     [/\bdocuments?\b/, 1], [/\brecords?\b/, 1], [/\bmileage\b/, 2], [/\blog\b/, 1]]],
        ['disallowed', [[/\bdisallow/, 4], [/\bdenied\b/, 3], [/\bden(y|ies)\b/, 3], [/\breject/, 3], [/\badjust/, 3],
                        [/\bexpenses?\b/, 2], [/\bdeduct/, 2], [/\bcar\b/, 2], [/\btruck\b/, 2], [/\bvehicle\b/, 2],
                        [/\bhome office\b/, 3], [/\boffice\b/, 1], [/\bmeals?\b/, 2], [/\btravel\b/, 2],
                        [/\b4549\b/, 3], [/\b886/, 3], [/\bchanges?\b/, 2], [/\bwhy\b/, 1]]],
        ['owe', [[/\bowe/, 4], [/\bhow much\b/, 4], [/\bamount\b/, 2], [/\btotal\b/, 2], [/\btax due\b/, 3],
                 [/\bbalance\b/, 3], [/\bbill\b/, 2], [/\bpay\b/, 2], [/\binterest\b/, 3], [/\bcost\b/, 2]]],
        ['penalty', [[/\bpenalt/, 5], [/\b6662\b/, 4], [/\bnegligen/, 4], [/\baccuracy\b/, 3]]],
        ['claimed', [[/\bclaim/, 2], [/\breturn\b/, 1], [/\b1040\b/, 3], [/\bschedule c\b/, 4], [/\bfiled\b/, 2],
                     [/\boriginal/, 2], [/\breported\b/, 2]]],
        ['reply', [[/\brepl(y|ies)\b/, 3], [/\brespon/, 3], [/\bwrite\b/, 2], [/\bletter\b/, 1], [/\bdraft\b/, 2],
                   [/\bdraft (a|an|the) (reply|response|letter|protest|request)\b/, 4], [/\bappeal/, 3],
                   [/\bprotest\b/, 4], [/\bsmall case\b/, 4], [/\bconference\b/, 2]]],
        ['summary', [[/\bsummar/, 4], [/\boverview\b/, 4], [/\bso far\b/, 2], [/\bstatus\b/, 2],
                     [/\bwhat happened\b/, 3], [/\brecap\b/, 4], [/\bbackground\b/, 2], [/\bcatch me up\b/, 4],
                     [/\bexplain\b/, 1]]],
        ['dates', [[/\bdeadlines?\b/, 4], [/\bdue\b/, 4], [/\bupcoming\b/, 3], [/\bcoming up\b/, 3],
                   [/\bcalendar\b/, 3], [/\bnext\b/, 1], [/\bwhen\b/, 2], [/\bdates?\b/, 1],
                   [/\bhow (long|much time)\b/, 3]]],
        ['timeline', [[/\btimeline\b/, 4], [/\bchronolog/, 4], [/\bhistory\b/, 2], [/\beach (step|time)\b/, 2],
                      [/\baudit\b/, 1], [/\bhappened\b/, 1], [/\border\b/, 1]]]
      ],
      P: {
        'IRS letters p.1': {
          title: 'IRS letter, Feb 9, with Form 4564',
          text: 'Your 2023 federal income tax return has been selected for examination. We are examining car and ' +
                'truck expenses, travel, meals and business use of your home. [[Please send receipts for travel and ' +
                'meals, your 2023 bank statements, and a log of your business miles.]]'
        },
        'IRS letters p.2': {
          title: 'Form 4564, Feb 9, item 4',
          text: 'Business use of home: [[a floor plan or photos of the office, and a statement of how the space is ' +
                'used.]]'
        },
        'email_0326': {
          title: 'Email from the client, Mar 26',
          text: 'Attached are my travel and meal receipts and all 12 bank statements for 2023. [[I never kept a ' +
                'mileage log,]] but my calendar shows every client visit.'
        },
        'IRS letters p.6': {
          title: 'Form 4564, second request, Apr 14',
          text: '[[Mileage log or other records showing business miles]] for the car and truck expenses on ' +
                'Schedule C, line 9. Please provide by May 5.'
        },
        'IRS letters p.8': {
          title: 'Letter 525, Jun 8',
          text: 'We have enclosed our examination report showing proposed changes to your 2023 tax. If you agree, ' +
                'sign and return the agreement form. If you do not agree, you may send more information or request a ' +
                'conference with the IRS Independent Office of Appeals. [[Please respond within 30 days from the ' +
                'date of this letter.]]'
        },
        'IRS letters p.10': {
          title: 'Form 4549, examination changes',
          text: 'Adjustments: car and truck expenses $14,200; business use of home $7,700; meals $2,300. [[Travel: ' +
                'no change.]] Total adjustments $24,200. [[Increase in tax $7,740. Penalty under IRC 6662: $1,548.]] ' +
                'Interest is charged until the balance is paid.'
        },
        'IRS letters p.12': {
          title: 'Form 886-A, explanation of items',
          text: '[[Car and truck expenses: no mileage log or other adequate records were provided.]] [[Business use ' +
                'of home: the taxpayer did not show the space was used only for business.]] [[Meals: no business ' +
                'purpose was recorded for $2,300 of meals.]]'
        },
        'IRS letters p.13': {
          title: 'Form 886-A, penalty',
          text: 'Accuracy-related penalty, IRC 6662. [[The underpayment is due to negligence: car and truck expenses ' +
                'were claimed without a mileage log.]] The penalty is 20% of the underpayment.'
        },
        'email_0612': {
          title: 'Email from the client, Jun 12',
          text: 'I can rebuild the 2023 mileage log from my calendar and client invoices. [[I\u2019ll have it to you ' +
                'by June 30.]]'
        },
        'Form 1040 Sch. C': {
          title: '2023 Schedule C, Part II',
          text: 'Line 9, car and truck expenses: 14,200. Line 24a, travel: 11,600. Line 24b, deductible meals: ' +
                '4,900. Line 30, expenses for business use of your home: 7,700.'
        }
      }
    },

    insurance: {
      files: ['Deposition_Claimant.pdf', 'Medical records (212 pp.)'],
      q: 'Compare the claimant\u2019s deposition testimony with the medical records. Identify potential ' +
         'inconsistencies and cite the supporting documents.',
      first: 'compare',
      ask: 'Ask about the sample records',
      cap: 'Fictional claim file, not client data. Tap any source to read its passage. The answers are written ' +
           'in advance, and nothing you type leaves your browser. Inconsistencies are leads to verify, not ' +
           'conclusions.',
      suggest: ['Build a treatment timeline', 'Any prior neck injuries?', 'What did he say about work?',
                'Questions for the next deposition', 'Summarize the medical records'],
      A: {
        compare: {
          intro: 'Three potential inconsistencies to review:',
          rows: [['Onset', 'Testifies neck pain began the day of the accident. ER notes record no neck complaint ' +
                  'that day; first noted 9 days later.', '1', 'is-miss'],
                 ['History', 'Denies prior neck treatment. A 2021 chiropractic intake lists neck pain.', '2',
                  'is-miss'],
                 ['Work', 'Says he could not work for 3 months. PT notes in week 5 mention a return to light duty.',
                  '3']],
          src: ['Depo 34:12; ER p.3', 'Depo 51:8; Med p.118', 'Depo 77:20; PT p.164']
        },
        timeline: {
          intro: 'Treatment timeline from the medical records:',
          rows: [['Mar 3', 'Car accident. The ER treats wrist pain. No neck complaint.', '1'],
                 ['Mar 12', 'Primary care visit. First note of neck pain.', '2'],
                 ['Mar 20', 'Physical therapy begins, 3 times a week.', '3'],
                 ['Apr 21', 'PT note, week 5: back at work on light duty.', '4']],
          src: ['ER p.3', 'Med p.41', 'PT p.140', 'PT p.164']
        },
        prior: {
          intro: 'One earlier neck complaint in the records:',
          rows: [['2021', 'Chiropractic intake lists neck pain and stiffness for 3 weeks.', '1', 'is-miss'],
                 ['Depo', 'The claimant says he was never treated for his neck before.', '2']],
          src: ['Med p.118', 'Depo 51:8']
        },
        work: {
          intro: 'What he said about work, against the records:',
          rows: [['Depo', 'Says he could not work at all for 3 months.', '1'],
                 ['PT', 'Week 5 note, Apr 21: back at work on light duty.', '2', 'is-miss']],
          src: ['Depo 77:20', 'PT p.164']
        },
        questions: {
          intro: 'Follow-up questions, each tied to a record:',
          rows: [['Onset', 'The ER record from the day of the accident mentions only your wrist. When did you first ' +
                  'tell a doctor about your neck?', '1'],
                 ['History', 'What brought you to a chiropractor for neck pain in 2021?', '2'],
                 ['Work', 'What light duty work were you doing in April?', '3']],
          note: 'Review before use.',
          src: ['ER p.3', 'Med p.118', 'PT p.164']
        },
        summary: {
          intro: 'Summary of the medical records:',
          body: 'On the day of the accident, Mar 3, the ER treated the claimant for wrist pain and noted no neck ' +
                'complaint. Neck pain first appears at a primary care visit on Mar 12. Physical therapy began Mar 20, ' +
                'and by week 5 the notes say he was back at work on light duty. A 2021 chiropractic intake also lists ' +
                'neck pain.',
          src: ['ER p.3', 'Med p.41', 'PT p.164', 'Med p.118']
        },
        privacy: PRIVACY,
        other: {
          body: 'This demo only knows the sample deposition and medical records, and its answers are written in ' +
                'advance. Try one of the questions above, or the Tax law tab. On a real Washborne computer, you can ' +
                'ask about your own files.'
        }
      },
      RULES: [
        ['privacy', PRIVACY_RULES],
        ['prior', [[/\bprior\b/, 4], [/\bbefore\b/, 2], [/\bprevious/, 3], [/\bpre-?existing\b/, 4],
                   [/\bchiropract/, 4], [/\b2021\b/, 3], [/\bearlier\b/, 2], [/\bold injur/, 3],
                   [/\binjur(y|ies)\b/, 1]]],
        ['work', [[/\bwork/, 3], [/\bjob\b/, 3], [/\blight duty\b/, 4], [/\bemploy/, 3], [/\bwages?\b/, 3],
                  [/\bmissed\b/, 2], [/\breturn(ed)? to\b/, 2]]],
        ['questions', [[/\bquestions?\b/, 3], [/\bdeposition\b/, 1], [/\bnext depo/, 3], [/\bfollow[ -]?up\b/, 3],
                       [/\bask (him|the claimant)\b/, 4], [/\bcross\b/, 3], [/\bexamine\b/, 2]]],
        ['summary', [[/\bsummar/, 4], [/\boverview\b/, 4], [/\brecap\b/, 4], [/\bwhat happened\b/, 3],
                     [/\bcatch me up\b/, 4], [/\bmedical records?\b/, 1], [/\bexplain\b/, 1]]],
        ['timeline', [[/\btimeline\b/, 4], [/\bchronolog/, 4], [/\btreatment\b/, 3], [/\bvisits?\b/, 2],
                      [/\bwhen\b/, 1], [/\bdates?\b/, 2], [/\bhistory\b/, 1], [/\bphysical therapy\b/, 2],
                      [/\bpt\b/, 1], [/\ber\b/, 1]]],
        ['compare', [[/\binconsisten/, 4], [/\bcontradict/, 4], [/\bcompar/, 3], [/\bconflict/, 3],
                     [/\b(lie|lies|lied|lying)\b/, 2], [/\bcredib/, 3], [/\btestimony\b/, 2], [/\bdiscrepanc/, 4],
                     [/\bneck\b/, 1]]]
      ],
      P: {
        'Depo 34:12': {
          title: 'Claimant deposition, page 34',
          text: 'Q. When did your neck start hurting?\nA. [[Right away. That same day, right after the crash.]]'
        },
        'ER p.3': {
          title: 'Emergency department, Mar 3',
          text: 'Chief complaint: left wrist pain after a car accident. [[Neck: no tenderness, full range of motion.]]'
        },
        'Depo 51:8': {
          title: 'Claimant deposition, page 51',
          text: 'Q. Before this accident, were you ever treated for your neck?\nA. [[No. Never.]]'
        },
        'Med p.118': {
          title: 'Chiropractic intake, June 2021',
          text: 'Reason for visit: [[neck pain and stiffness for 3 weeks.]] No injury reported.'
        },
        'Depo 77:20': {
          title: 'Claimant deposition, page 77',
          text: 'Q. When did you go back to work?\nA. [[Not for three months. I couldn\u2019t work at all.]]'
        },
        'PT p.164': {
          title: 'Physical therapy note, Apr 21',
          text: 'Week 5. [[Patient reports he returned to work this week on light duty.]] Neck pain 3 out of 10.'
        },
        'Med p.41': {
          title: 'Primary care visit, Mar 12',
          text: '[[New complaint: neck pain and stiffness]] since a car accident on Mar 3. Referred to physical ' +
                'therapy.'
        },
        'PT p.140': {
          title: 'Physical therapy evaluation, Mar 20',
          text: 'Plan: [[physical therapy 3 times a week for 8 weeks.]]'
        }
      }
    }
  };

  var cur = null;
  var ask = null, label = null, tries = null;

  function pick(q) {
    var t = q.toLowerCase().replace(/[\u2018\u2019]/g, "'");
    var rules = DEMOS[cur].RULES;
    var best = 'other', top = 0;
    for (var i = 0; i < rules.length; i++) {
      var score = 0, list = rules[i][1];
      for (var j = 0; j < list.length; j++) if (list[j][0].test(t)) score += list[j][1];
      if (score > top) { top = score; best = rules[i][0]; }
    }
    return best;
  }

  /* Passage text: [[ ]] becomes a highlight, and a line break starts a new line. */
  function marked(node, text) {
    var parts = text.split(/(\[\[[\s\S]*?\]\])/);
    for (var i = 0; i < parts.length; i++) {
      var s = parts[i], target = node;
      if (!s) continue;
      if (s.slice(0, 2) === '[[' && s.slice(-2) === ']]') {
        target = el('mark');
        node.appendChild(target);
        s = s.slice(2, -2);
      }
      var lines = s.split('\n');
      for (var j = 0; j < lines.length; j++) {
        if (j) target.appendChild(document.createElement('br'));
        target.appendChild(document.createTextNode(lines[j]));
      }
    }
  }
  function plainText(text) { return text.replace(/\[\[|\]\]/g, '').replace(/\n/g, ' '); }

  function closePass(wrap) {
    var open = wrap.querySelector('.wbm-pass');
    if (open) open.parentNode.removeChild(open);
    var cites = wrap.querySelectorAll('.wbm-cite');
    for (var i = 0; i < cites.length; i++) {
      cites[i].setAttribute('aria-expanded', 'false');
      cites[i].classList.remove('is-on');
    }
  }

  function openPass(btn, wrap) {
    var was = btn.getAttribute('aria-expanded') === 'true';
    closePass(wrap);
    if (was) return;
    var d = DEMOS[cur];
    var keys = btn.getAttribute('data-src').split('; ');
    var panel = el('div', 'wbm-pass wbm-new');
    var head = el('div', 'wbm-pass-head');
    var x = el('button', 'wbm-pass-x', '\u00d7');
    var said = [];
    panel.setAttribute('role', 'region');
    panel.setAttribute('aria-label', 'Passage for ' + keys.join(' and '));
    head.appendChild(el('span', 'wbm-pass-tag', 'Fictional sample record'));
    x.type = 'button';
    x.setAttribute('aria-label', 'Close passage');
    x.addEventListener('click', function () { closePass(wrap); btn.focus(); });
    head.appendChild(x);
    panel.appendChild(head);
    for (var i = 0; i < keys.length; i++) {
      var p = d.P[keys[i]];
      if (!p) continue;
      var item = el('div', 'wbm-pass-item');
      var ref = el('p', 'wbm-pass-ref', keys[i]);
      var txt = el('p', 'wbm-pass-text');
      ref.appendChild(el('span', '', ' \u00b7 ' + p.title));
      marked(txt, p.text);
      item.appendChild(ref);
      item.appendChild(txt);
      panel.appendChild(item);
      said.push(keys[i] + ', ' + p.title + ': ' + plainText(p.text));
    }
    wrap.appendChild(panel);
    btn.setAttribute('aria-expanded', 'true');
    btn.classList.add('is-on');
    if (live) live.textContent = said.join(' ');
    if (panel.getBoundingClientRect && panel.scrollIntoView) {
      var r = panel.getBoundingClientRect();
      if (r.bottom > window.innerHeight) {
        try { panel.scrollIntoView({ block: 'nearest', behavior: reduce ? 'auto' : 'smooth' }); } catch (e) {}
      }
    }
  }

  log.addEventListener('click', function (e) {
    var btn = e.target && e.target.closest ? e.target.closest('.wbm-cite') : null;
    if (!btn || !log.contains(btn)) return;
    var wrap = btn.closest('.wbm-a');
    if (wrap) openPass(btn, wrap);
  });

  function words(node, text, speed, next, now) {
    if (now || reduce) { node.textContent = text; next(); return; }
    var parts = text.split(' '), i = 0;
    (function step() {
      i += 1;
      node.textContent = parts.slice(0, i).join(' ');
      if (i < parts.length) later(step, speed); else next();
    })();
  }

  /* Phones and tablets: a new answer can be much shorter than the last one, which used to leave the visitor
     looking below the demo. If the question is hidden above the header, bring it back into view. */
  function showQuestion() {
    if (window.innerWidth >= 1024 || !log.getBoundingClientRect) return;
    var top = log.getBoundingClientRect().top;
    if (top >= 72) return;
    try { window.scrollBy({ top: top - 84, behavior: 'instant' }); } catch (e) { window.scrollBy(0, top - 84); }
  }

  /* Shows an answer. now: show it at once (the opening answer of a tab). say: read it out to screen readers. */
  function answer(key, q, now, say) {
    stop();
    var d = DEMOS[cur];
    var a = d.A[key] || d.A.other;
    var fresh = now ? '' : ' wbm-new';
    var plain = [q];
    var queue = [];
    log.innerHTML = '';
    if (live) live.textContent = '';
    log.appendChild(el('p', 'wbm-q' + fresh, q));
    if (!now) showQuestion();
    var wrap = el('div', 'wbm-a');
    log.appendChild(wrap);

    if (a.intro) queue.push(function (next) {
      var p = el('p', fresh.slice(1));
      wrap.appendChild(p);
      plain.push(a.intro);
      words(p, a.intro, 30, next, now);
    });
    if (a.rows) queue.push(function (next) {
      var ol = el('ol', 'wbm-list');
      var k = 0;
      wrap.appendChild(ol);
      (function row() {
        if (k >= a.rows.length) { next(); return; }
        var r = a.rows[k++];
        var li = el('li', fresh.slice(1));
        li.appendChild(el('span', 'wbm-date' + (r[3] ? ' ' + r[3] : ''), r[0]));
        li.appendChild(el('span', 'wbm-text', r[1]));
        li.appendChild(el('sup', '', r[2] || ''));
        ol.appendChild(li);
        plain.push(r[0] + ': ' + r[1]);
        if (now || reduce) row(); else later(row, 260);
      })();
    });
    if (a.body) queue.push(function (next) {
      var p = el('p', (fresh.slice(1) + (a.intro ? ' wbm-more' : '')).trim());
      wrap.appendChild(p);
      plain.push(a.body);
      words(p, a.body, 22, next, now);
    });
    if (a.quote) queue.push(function (next) {
      var p = el('p', 'wbm-quote' + fresh);
      wrap.appendChild(p);
      plain.push(a.quote);
      words(p, a.quote, 22, next, now);
    });
    if (a.note) queue.push(function (next) {
      wrap.appendChild(el('p', 'wbm-note' + fresh, a.note));
      plain.push(a.note);
      next();
    });
    if (a.src) queue.push(function (next) {
      var s = el('div', 'wbm-src' + fresh);
      s.appendChild(el('span', '', 'Sources'));
      for (var m = 0; m < a.src.length; m++) {
        var b = el('button', 'wbm-chip wbm-cite', (m + 1) + ' ' + a.src[m]);
        b.type = 'button';
        b.title = 'Show the passage';
        b.setAttribute('data-src', a.src[m]);
        b.setAttribute('aria-expanded', 'false');
        s.appendChild(b);
      }
      wrap.appendChild(s);
      plain.push('Sources: ' + a.src.join(', ') + '.');
      next();
    });

    function run() {
      if (!queue.length) { if (live && say) live.textContent = plain.join(' '); return; }
      queue.shift()(function () { if (now || reduce) run(); else later(run, 120); });
    }
    if (now) { run(); return; }
    var think = el('span', 'wbm-thinking is-in');
    think.innerHTML = '<i></i><i></i><i></i>';
    wrap.className = 'wbm-a is-wait';
    wrap.appendChild(think);
    later(function () {
      wrap.removeChild(think);
      wrap.className = 'wbm-a';
      run();
    }, reduce ? 0 : 650 + Math.random() * 350);
  }

  function go(q) { answer(pick(q), q, false, true); }

  function enable() {
    var form = el('form', 'wbm-input wbm-form');
    var send = el('button', 'wbm-send', 'Ask');
    label = el('label', 'wbm-sr');
    ask = el('input', 'wbm-ask');
    tries = el('div', 'wbm-try');
    form.setAttribute('novalidate', '');
    label.setAttribute('for', 'wbm-ask');
    ask.id = 'wbm-ask';
    ask.type = 'text';
    ask.maxLength = 200;
    ask.setAttribute('autocomplete', 'off');
    ask.setAttribute('enterkeyhint', 'send');
    send.type = 'submit';
    form.appendChild(label);
    form.appendChild(ask);
    form.appendChild(send);
    tries.setAttribute('role', 'group');
    tries.setAttribute('aria-label', 'Suggested questions');
    bar.parentNode.insertBefore(tries, bar);
    bar.parentNode.replaceChild(form, bar);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var q = ask.value.replace(/\s+/g, ' ').trim();
      if (!q) { ask.focus(); return; }
      ask.value = '';
      /* Touch screens: close the keyboard so it does not cover the answer. */
      if (window.matchMedia && window.matchMedia('(pointer: coarse)').matches) ask.blur();
      go(q);
    });
    box.classList.add('is-live');
  }

  function select(name, say) {
    var d = DEMOS[name];
    if (!d || name === cur) return;
    cur = name;
    for (var i = 0; i < tabs.length; i++) {
      var on = tabs[i].getAttribute('data-demo-tab') === name;
      tabs[i].setAttribute('aria-selected', on ? 'true' : 'false');
      tabs[i].setAttribute('tabindex', on ? '0' : '-1');
      if (on && tabs[i].id) box.setAttribute('aria-labelledby', tabs[i].id);
    }
    files.innerHTML = '';
    for (var f = 0; f < d.files.length; f++) files.appendChild(el('span', 'wbm-chip', d.files[f]));
    tries.innerHTML = '';
    for (var s = 0; s < d.suggest.length; s++) {
      var b = el('button', '', d.suggest[s]);
      b.type = 'button';
      b.addEventListener('click', function () { go(this.textContent); });
      tries.appendChild(b);
    }
    tries.scrollLeft = 0;
    ask.placeholder = d.ask;
    label.textContent = d.ask;
    if (cap) cap.textContent = d.cap;
    answer(d.first, d.q, true, say);
  }

  function onKey(e) {
    var i = Array.prototype.indexOf.call(tabs, this), n = -1;
    if (e.key === 'ArrowRight') n = (i + 1) % tabs.length;
    else if (e.key === 'ArrowLeft') n = (i - 1 + tabs.length) % tabs.length;
    else if (e.key === 'Home') n = 0;
    else if (e.key === 'End') n = tabs.length - 1;
    if (n < 0) return;
    e.preventDefault();
    tabs[n].focus();
    select(tabs[n].getAttribute('data-demo-tab'), true);
  }
  for (var t = 0; t < tabs.length; t++) {
    tabs[t].addEventListener('click', function () { select(this.getAttribute('data-demo-tab'), true); });
    tabs[t].addEventListener('keydown', onKey);
  }

  enable();
  select('tax', false);

  /* The insurance defense example used to be its own section; old links to it open its tab. */
  if (location.hash === '#example-insurance') {
    select('insurance', false);
    if (fig.scrollIntoView) fig.scrollIntoView({ block: 'start' });
  }
})();
