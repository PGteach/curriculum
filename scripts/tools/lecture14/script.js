/* ---- lecture 14's demos -----------------------------------------------------
   .pick: lecture 12's pick game, its question and hint read from data- attributes
   (qualitative or quantitative; which heuristic).
   .stx: read the numbers -- a day of visits to a bookshop; PV, bounce rate
   and CVR worked out from them. "Another day" makes a new random day.
   .hu: spot the problem -- a booking form with one problem per heuristic
   (consistency, error prevention, visibility of system status), before and
   after the fixes.
   .boxm: the box model -- padding, border and margin, and the CSS beside it.
   .live: lecture 11's live HTML editor; its preview is a sandboxed frame, so
   nothing typed can run a script. Keys and swipes inside a demo stay there,
   so typing a space or pressing a button does not also turn the slide. */
(function(){
  if(!document.querySelectorAll) return;
  function keep(el){
    ['keydown', 'touchstart', 'touchend'].forEach(function(ev){
      el.addEventListener(ev, function(e){
        var t = e.target && e.target.tagName;
        if(ev !== 'keydown' || t === 'TEXTAREA' || (t === 'BUTTON' && (e.key === ' ' || e.key === 'Enter'))) e.stopPropagation();
      }, {passive: true});
    });
  }
  /* In an Arabic (right-to-left) line, 'n % 2 === 0' can show mirrored.
     Each run of code is wrapped in a left-to-right isolate (U+2066 ... U+2069)
     so it reads exactly as typed. */
  function iso(t){
    return String(t || '').replace(/[A-Za-z0-9_"'(][A-Za-z0-9_ .,*+\-<>=!%"'()\/]*[A-Za-z0-9_"')]/g, function(m){
      return /[<>=*+%]/.test(m) ? '⁦' + m + '⁩' : m;
    });
  }
  function note(box, en, ar){
    var n = box.querySelector('.lnote');
    if(!n) return;
    n.querySelector('.en').textContent = en;
    n.querySelector('.ar').textContent = iso(ar);
  }

  /* ---- a pick game: a situation, a row of choices ---- */
  document.querySelectorAll('.pick').forEach(function(box){
    var R = JSON.parse(box.getAttribute('data-rounds'));
    var ASK = [box.getAttribute('data-ask'), box.getAttribute('data-askar')];
    var HINT = [box.getAttribute('data-hint'), box.getAttribute('data-hintar')];
    var UNIT = box.getAttribute('data-unit') || 'Question';
    var btns = box.querySelectorAll('.pkb button'), nx = box.querySelector('.pknext');
    var i = 0, score = 0, tried = false, done = false;
    function fb(e, a){
      var p = box.querySelector('.pkfb');
      p.querySelector('.en').textContent = e;
      p.querySelector('.ar').textContent = iso(a);
    }
    function scoreline(){ box.querySelector('.pkscore').textContent = 'Right first time: ' + score; }
    function show(){
      var r = R[i];
      done = false; tried = false;
      box.querySelector('.pkn').textContent = UNIT + ' ' + (i + 1) + ' of ' + R.length;
      box.querySelector('.pkq .en').textContent = r.q;
      box.querySelector('.pkq .ar').textContent = iso(r.qa);
      btns.forEach(function(b){ b.classList.remove('ok', 'no'); b.disabled = false; });
      nx.disabled = true;
      scoreline();
      fb(ASK[0], ASK[1]);
    }
    btns.forEach(function(b){
      b.addEventListener('click', function(){
        if(done) return;
        var r = R[i];
        if(b.getAttribute('data-k') === r.a){
          done = true;
          if(!tried) score++;
          btns.forEach(function(x){ if(x.getAttribute('data-k') === r.a) x.classList.add('ok'); x.disabled = true; });
          scoreline();
          if(i === R.length - 1) fb('Yes! ' + r.why + ' Finished: ' + score + ' of ' + R.length + ' right first time.',
                                    r.whya + ' خلصت: ' + score + ' من ' + R.length + ' صح من أول مرة.');
          else { fb('Yes! ' + r.why, r.whya); nx.disabled = false; }
        } else {
          tried = true;
          b.classList.add('no'); b.disabled = true;
          fb(HINT[0], HINT[1]);
        }
      });
    });
    nx.addEventListener('click', function(){ if(i < R.length - 1){ i++; show(); } });
    box.querySelector('.pkagain').addEventListener('click', function(){ i = 0; score = 0; show(); });
    keep(box);
    show();
  });

  /* ---- read the numbers: PV, bounce rate, CVR ---- */
  var DAY1 = [['Home'], ['Home', 'Book', 'Cart', 'Pay'], ['Book'], ['Home', 'Book'], ['Home', 'Book', 'Cart'],
              ['Home'], ['Home', 'Book', 'Book', 'Cart', 'Pay'], ['Book', 'Cart'], ['Home'], ['Home', 'Book']];
  var ORDER = ['Home', 'Book', 'Cart', 'Pay'];
  function randomDay(){
    var day = [];
    for(var v = 0; v < 10; v++){
      var n = [1, 1, 1, 2, 2, 3, 3, 4, 5][Math.floor(Math.random() * 9)];
      var idx = Math.random() < 0.75 ? 0 : 1, pages = [ORDER[idx]];
      while(pages.length < n && idx < 3){
        if(Math.random() < 0.8) idx++;
        pages.push(ORDER[idx]);
      }
      day.push(pages);
    }
    return day;
  }
  document.querySelectorAll('.stx').forEach(function(box){
    var day = DAY1, grid = box.querySelector('.stgrid');
    function pct(a, b){ return Math.round(a / b * 100) + '%'; }
    function draw(){
      grid.innerHTML = '';
      day.forEach(function(pages, k){
        var row = document.createElement('div'); row.className = 'strow';
        if(pages.length === 1) row.classList.add('one');
        if(pages.indexOf('Pay') !== -1) row.classList.add('goal');
        var lab = document.createElement('span'); lab.className = 'stl'; lab.textContent = 'Visit ' + (k + 1); row.appendChild(lab);
        pages.forEach(function(p, j){
          var c = document.createElement('span'); c.className = 'stc' + (p === 'Pay' ? ' pay' : '');
          c.textContent = p; c.style.animationDelay = (k * 60 + j * 40) + 'ms'; row.appendChild(c);
        });
        if(pages.indexOf('Pay') !== -1){ var g = document.createElement('b'); g.className = 'stg'; g.textContent = '✓ bought'; row.appendChild(g); }
        grid.appendChild(row);
      });
      box.querySelectorAll('.stv').forEach(function(v){ v.textContent = '?'; });
      box.setAttribute('data-s', '');
    }
    function set(s){
      var pv = 0, one = 0, goal = 0;
      day.forEach(function(p){ pv += p.length; if(p.length === 1) one++; if(p.indexOf('Pay') !== -1) goal++; });
      box.setAttribute('data-s', s);
      box.querySelectorAll('.stb button').forEach(function(b){ b.classList.toggle('on', b.getAttribute('data-s') === s); });
      if(s === 'pv'){
        box.querySelector('.stv[data-v="pv"]').textContent = pv;
        note(box, 'PV counts every page view, repeats too: ' + day.map(function(p){ return p.length; }).join(' + ') + ' = ' + pv + '. It is not the number of people.',
             'PV بيعدّ كل مرة صفحة اتشافت، حتى لو اتكررت: المجموع ' + pv + '. ومش هو عدد الناس.');
      } else if(s === 'bounce'){
        box.querySelector('.stv[data-v="bounce"]').textContent = pct(one, day.length);
        note(box, one + ' of the ' + day.length + ' visits ended after the first page: bounce rate = ' + one + ' ÷ ' + day.length + ' = ' + pct(one, day.length) + '. (The book’s simple definition; each analytics tool defines it its own way.)',
             one + ' من ' + day.length + ' زيارات خلصت بعد أول صفحة: معدل الارتداد = ' + pct(one, day.length) + '. (ده التعريف المبسّط؛ وكل أداة تحليل ليها تعريفها.)');
      } else if(s === 'cvr'){
        box.querySelector('.stv[data-v="cvr"]').textContent = pct(goal, day.length);
        note(box, goal + ' of the ' + day.length + ' visits reached the goal, Pay: CVR = ' + goal + ' ÷ ' + day.length + ' = ' + pct(goal, day.length) + '. Here we count per visit; always say what you divided by.',
             goal + ' من ' + day.length + ' زيارات وصلت للهدف (Pay): معدل التحويل = ' + pct(goal, day.length) + '. هنا بنحسب على عدد الزيارات؛ ولازم تقول قسمت على إيه.');
      }
    }
    box.querySelectorAll('.stb button').forEach(function(b){
      b.addEventListener('click', function(){
        var s = b.getAttribute('data-s');
        if(s === 'new'){
          day = randomDay(); draw();
          box.querySelectorAll('.stb button').forEach(function(x){ x.classList.remove('on'); });
          note(box, 'A new day. Work out PV, the bounce rate and CVR yourself first, then press each button to check.',
               'يوم جديد. احسب PV ومعدل الارتداد ومعدل التحويل بنفسك الأول، وبعدين دوس على كل زرار وتأكد.');
        } else set(s);
      });
    });
    keep(box);
    draw();
    note(box, 'Ten visits to a small online bookshop. Each grey box is one page viewed. Press PV, then Bounce rate, then CVR.',
         'عشر زيارات لمكتبة صغيرة أونلاين. كل مربع رمادي صفحة اتشافت. دوس PV، وبعدين معدل الارتداد، وبعدين معدل التحويل.');
  });

  /* ---- spot the problem: three heuristics ---- */
  var HU = {
    1: ['Problem 1 · Consistency: the same kind of button looks and reads differently — “Next” in step 1, a grey “continue” in step 2. Fix: one style and one word everywhere.',
        'المشكلة 1 · الاتساق: نفس نوع الزرار شكله وكلامه مختلفين — Next في الخطوة 1، و continue رمادي في الخطوة 2. الحل: نفس الشكل ونفس الكلمة في كل مكان.'],
    2: ['Problem 2 · Error prevention: “Delete my booking” sits right next to Book, in the same colour, and deletes at once. Fix: move it away, make it look different, and ask first.',
        'المشكلة 2 · منع الأخطاء: «امسح الحجز» جنب Book على طول، بنفس اللون، وبيمسح على طول. الحل: نبعده، ونغيّر شكله، ونسأل الأول.'],
    3: ['Problem 3 · Visibility of system status: after Book, nothing shows what happened. Fix: show “Booking…”, then “✓ Booked”.',
        'المشكلة 3 · وضوح حالة النظام: بعد Book، مفيش حاجة بتقول إيه اللي حصل. الحل: نعرض «جاري الحجز…» وبعدين «✓ اتحجز».']
  };
  document.querySelectorAll('.hu').forEach(function(box){
    var page = box.querySelector('.hupage'), msg = box.querySelector('.hsmsg'), after = false, t = null;
    function mode(m){
      after = m === 'after';
      page.classList.toggle('fixed', after);
      box.querySelectorAll('.hub button[data-m]').forEach(function(b){ b.classList.toggle('on', b.getAttribute('data-m') === m); });
      if(t){ clearTimeout(t); t = null; }
      msg.textContent = '';
      if(after) note(box, 'After the fixes: one button style, Delete kept apart and asking first, and a message after Book. Press Book.',
                     'بعد التصليح: زرار بشكل واحد، وزرار المسح بعيد وبيسأل الأول، ورسالة بعد Book. دوس Book.');
      else note(box, 'An expert checks this form against three rules. Press Book, and press Problem 1, 2 and 3.',
                'خبير بيراجع النموذج ده بتلات قواعد. دوس Book، ودوس على Problem 1 و 2 و 3.');
    }
    function flag(p){
      box.querySelectorAll('[data-p]').forEach(function(el){
        if(el.tagName === 'BUTTON') el.classList.toggle('on', el.getAttribute('data-p') === p);
        else { el.classList.remove('flag'); if(el.getAttribute('data-p') === p){ void el.offsetWidth; el.classList.add('flag'); } }
      });
    }
    box.querySelectorAll('.hub button').forEach(function(b){
      b.addEventListener('click', function(){
        if(b.getAttribute('data-m')) { mode(b.getAttribute('data-m')); flag(''); return; }
        var p = b.getAttribute('data-p');
        flag(p); note(box, HU[p][0], HU[p][1]);
      });
    });
    box.querySelector('.hbook').addEventListener('click', function(){
      if(t){ clearTimeout(t); t = null; }
      if(!after){ msg.textContent = ''; note(box, 'You pressed Book. Did it work? Nothing on the screen says so.', 'دوست Book. هو اتحجز؟ مفيش حاجة على الشاشة بتقول.'); return; }
      msg.textContent = '⏳ Booking…';
      t = setTimeout(function(){ msg.textContent = '✓ Booked: Sunday, 10 am'; }, 900);
      note(box, 'Now the screen says what is happening, then that it worked.', 'دلوقتي الشاشة بتقول بيحصل إيه، وبعدين إن الحجز تم.');
    });
    box.querySelector('.hdel').addEventListener('click', function(){
      if(t){ clearTimeout(t); t = null; }
      if(!after){ msg.textContent = '✗ Your booking was deleted.'; note(box, 'One slip of the finger, and the booking is gone — with no question.', 'غلطة صباع واحدة، والحجز اتمسح — من غير ما يسأل.'); return; }
      msg.textContent = '⚠ Are you sure you want to delete your booking? (Yes / No)';
      note(box, 'Now it asks first, and it looks different and sits apart from Book.', 'دلوقتي بيسأل الأول، وشكله مختلف وبعيد عن Book.');
    });
    keep(box);
    mode('before');
  });

  /* ---- the box model ---- */
  document.querySelectorAll('.boxm').forEach(function(box){
    var v = { pad: +box.getAttribute('data-pad'), bor: +box.getAttribute('data-bor'), mar: +box.getAttribute('data-mar') };
    var LIM = { pad: [0, 40, 4], bor: [0, 12, 2], mar: [0, 40, 4] };
    var SAY = {
      pad: ['padding: space inside the border, around the content.', 'padding: مسافة جوه الإطار، حوالين المحتوى.'],
      bor: ['border: the line around the padding.', 'border: الخط اللي حوالين الـ padding.'],
      mar: ['margin: space outside the border. It pushes the next box away.', 'margin: مسافة بره الإطار. بتبعد الصندوق اللي جنبه.']
    };
    function draw(){
      var m = box.querySelector('.bmm'), c = box.querySelector('.bmc');
      m.style.padding = v.mar + 'px';
      c.style.padding = v.pad + 'px';
      c.style.borderWidth = v.bor + 'px';
      ['pad', 'bor', 'mar'].forEach(function(k){ box.querySelector('.bm-' + k).textContent = v[k]; });
      box.querySelector('.bmcode').textContent = '.card {\n  padding: ' + v.pad + 'px;\n  border: ' + v.bor + 'px solid;\n  margin: ' + v.mar + 'px;\n}';
    }
    box.querySelectorAll('[data-d]').forEach(function(b){
      b.addEventListener('click', function(){
        var d = b.getAttribute('data-d'), k = d.slice(0, 3), up = d.slice(3) === '+', L = LIM[k];
        v[k] = Math.max(L[0], Math.min(L[1], v[k] + (up ? L[2] : -L[2])));
        draw(); note(box, SAY[k][0], SAY[k][1]);
      });
    });
    keep(box);
    draw();
    note(box, 'Change padding, border and margin. Watch the box, and the CSS beside it.', 'غيّر الـ padding والـ border والـ margin. بص على الصندوق، والـ CSS اللي جنبه.');
  });

  /* ---- the live editor: HTML and CSS, in a sandboxed frame ---- */
  /* <base href="about:srcdoc">: a link such as #books then scrolls inside the
     preview. Without it the preview takes the deck's own address, and the link
     loads the whole deck into the frame. */
  var BASE = '<base href="about:srcdoc"><style>body{font:16px/1.5 Inter,Arial,sans-serif;margin:12px;color:#16233F}</style>';
  document.querySelectorAll('.live').forEach(function(box){
    var ta = box.querySelector('textarea'), fr = box.querySelector('iframe'), timer = null;
    function draw(){ fr.srcdoc = BASE + ta.value; }
    ta.addEventListener('input', function(){
      if(timer) clearTimeout(timer);
      timer = setTimeout(draw, 250);
    });
    /* Tab types two spaces, as in a code editor, instead of leaving the box */
    ta.addEventListener('keydown', function(e){
      if(e.key !== 'Tab') return;
      e.preventDefault();
      var a = ta.selectionStart, b = ta.selectionEnd;
      ta.value = ta.value.slice(0, a) + '  ' + ta.value.slice(b);
      ta.selectionStart = ta.selectionEnd = a + 2;
      if(timer) clearTimeout(timer);
      timer = setTimeout(draw, 250);
    });
    box.querySelector('.lreset').addEventListener('click', function(){ ta.value = ta.defaultValue; draw(); });
    keep(box);
    draw();
  });
})();
