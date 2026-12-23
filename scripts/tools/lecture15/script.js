/* ---- lecture 15's demos -----------------------------------------------------
   .pdca: run the PDCA loop on a club's event page -- plan one change, do it,
   check the number, act (keep it or undo it), until the goal is reached.
   .abt: run an A/B test -- the true click rates are fixed, but each run sees
   only a sample: small samples disagree, large ones settle it.
   .pick: lecture 14's pick game (which PDCA step; which design-thinking step).
   .stepper: the code tracer of lectures 9 to 13.
   .jsrun: the live JavaScript box of lectures 12-13. The code runs in a Web
   Worker (no page, no storage) and is stopped after two seconds, or after
   200 printed lines. Keys and swipes inside a demo stay there, so typing a
   space or pressing a button does not also turn the slide. */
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

  /* ---- the code tracer ---- */
  document.querySelectorAll('.stepper').forEach(function(box){
    var steps = JSON.parse(box.getAttribute('data-steps'));
    var en = box.querySelector('.tstat .en'), ar = box.querySelector('.tstat .ar');
    var nx = box.querySelector('.nx'), pl = box.querySelector('.pl'), rs = box.querySelector('.rs');
    var lines = box.querySelectorAll('.ln'), cons = box.querySelector('.tcons');
    var i = 0, timer = null;
    function stop(){ if(timer){ clearInterval(timer); timer = null; } }
    function say(e, a){ en.textContent = e || ''; ar.textContent = iso(a); }
    function reset(){
      stop(); i = 0;
      for(var j = 0; j < lines.length; j++) lines[j].classList.remove('hot');
      cons.querySelectorAll('.line').forEach(function(l){ l.remove(); });
      box.querySelectorAll('.box b').forEach(function(b){ b.textContent = '?'; b.classList.remove('pop'); });
      nx.disabled = false; pl.disabled = false;
      say('Press Next step to start.', 'اضغط Next step عشان تبدأ.');
    }
    function next(){
      if(i >= steps.length) return;
      var s = steps[i++];
      for(var j = 0; j < lines.length; j++) lines[j].classList.toggle('hot', j === s.ln);
      if(s.set) Object.keys(s.set).forEach(function(k){
        var b = box.querySelector('.box[data-k="' + k + '"] b');
        if(!b) return;
        b.textContent = s.set[k];
        b.classList.remove('pop'); void b.offsetWidth; b.classList.add('pop');
      });
      if(s.out !== undefined){
        var l = document.createElement('span'); l.className = 'line'; l.textContent = s.out; cons.appendChild(l);
      }
      say(s.en, s.ar);
      if(i >= steps.length){ stop(); nx.disabled = true; pl.disabled = true; }
    }
    nx.addEventListener('click', function(){ stop(); next(); });
    pl.addEventListener('click', function(){
      if(timer) return;
      if(i >= steps.length) reset();
      pl.disabled = true; next(); timer = setInterval(next, 1500);
    });
    rs.addEventListener('click', reset);
    keep(box);
    reset();
  });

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

  /* ---- run the PDCA loop ---- */
  document.querySelectorAll('.pdca').forEach(function(box){
    var CH = JSON.parse(box.getAttribute('data-changes')), by = {};
    CH.forEach(function(c){ by[c.k] = c; });
    var base = +box.getAttribute('data-base'), goal = +box.getAttribute('data-goal');
    var rate, hist, plan, used, next;
    var chs = box.querySelectorAll('.pdch button');
    var bDo = box.querySelector('.pddo'), bCheck = box.querySelector('.pdcheck');
    var bKeep = box.querySelector('.pdkeep'), bUndo = box.querySelector('.pdundo');
    function step(s){
      box.querySelectorAll('.pdsteps span').forEach(function(x){ x.classList.toggle('on', x.getAttribute('data-s') === s); });
    }
    function lock(){
      chs.forEach(function(b){ b.disabled = true; });
      bDo.disabled = bCheck.disabled = bKeep.disabled = bUndo.disabled = true;
    }
    function free(){
      chs.forEach(function(b){ var k = b.getAttribute('data-k'); b.disabled = !!used[k]; b.classList.remove('on'); });
    }
    function bars(){
      var wrap = box.querySelector('.pdbars');
      wrap.innerHTML = '';
      wrap.style.setProperty('--goal', (goal * 3.4) + '%');
      hist.forEach(function(h, i){
        var row = document.createElement('div'); row.className = 'pdbar' + (h.undone ? ' undone' : '') + (h.rate >= goal ? ' hit' : '');
        var lab = document.createElement('span'); lab.className = 'pdl'; lab.textContent = i === 0 ? 'Start' : 'Round ' + i;
        var track = document.createElement('span'); track.className = 'pdt';
        var bar = document.createElement('span'); bar.className = 'pdb'; bar.style.width = Math.max(2, h.rate * 3.4) + '%';
        var v = document.createElement('b'); v.textContent = h.rate + (h.undone ? ' (undone)' : '');
        track.appendChild(bar); row.appendChild(lab); row.appendChild(track); row.appendChild(v); wrap.appendChild(row);
      });
    }
    function reset(){
      rate = base; hist = [{ rate: base }]; plan = null; used = {}; next = null;
      lock(); free(); bars(); step('plan');
      note(box, 'The club’s event page: ' + base + ' sign-ups in every 100 visits. Goal: ' + goal + '. Plan: choose one change.',
           'صفحة فعالية النادي: ' + base + ' تسجيل من كل 100 زيارة. الهدف: ' + goal + '. خطّط: اختار تغيير واحد.');
    }
    chs.forEach(function(b){
      b.addEventListener('click', function(){
        plan = b.getAttribute('data-k');
        chs.forEach(function(x){ x.classList.toggle('on', x === b); });
        bDo.disabled = false; step('plan');
        note(box, 'Plan: goal ' + goal + ' sign-ups in 100 visits. This round’s one change: ' + by[plan].t + '.',
             'خطّط: الهدف ' + goal + ' تسجيل من 100 زيارة. التغيير الوحيد في الجولة دي: ' + by[plan].ta + '.');
      });
    });
    bDo.addEventListener('click', function(){
      lock(); bCheck.disabled = false; step('do');
      note(box, 'Do: the change is live on the page. Now wait for visits, and measure.', 'نفّذ: التغيير اتعمل على الصفحة. استنى الزيارات، وبعدين قيس.');
    });
    bCheck.addEventListener('click', function(){
      var c = by[plan];
      next = rate + c.d;
      hist.push({ rate: next, k: plan }); bars();
      bCheck.disabled = true; bKeep.disabled = bUndo.disabled = false; step('check');
      var dir = c.d > 0 ? 'up' : (c.d < 0 ? 'down' : 'the same');
      note(box, 'Check: ' + next + ' sign-ups in 100 visits (it was ' + rate + ': ' + dir + '). ' + c.why + ' Now Act: keep it, or undo it?',
           'تحقّق: ' + next + ' تسجيل من 100 زيارة (كان ' + rate + '). ' + c.whya + ' دلوقتي تصرّف: تثبّته ولا تلغيه؟');
    });
    bKeep.addEventListener('click', function(){
      var c = by[plan], was = rate;
      rate = next; used[plan] = true; step('act'); lock(); free();
      if(rate >= goal) note(box, 'Act: kept. ' + rate + ' — the goal is reached in ' + (hist.length - 1) + ' rounds. A real team would set a new goal and go round again: PDCA does not end.',
                            'تصرّف: اتثبّت. ' + rate + ' — وصلنا للهدف في ' + (hist.length - 1) + ' جولات. الفريق الحقيقي يحط هدف جديد ويلف تاني: الدورة مش بتخلص.');
      else if(rate < was) note(box, 'Act: kept — but the number went down. A better Act is to undo a change that made things worse. Plan the next round.',
                               'تصرّف: اتثبّت — بس الرقم نزل. الأحسن تلغي التغيير اللي خلّى الحال أسوأ. خطّط للجولة الجاية.');
      else note(box, 'Act: kept. Now ' + rate + ' of 100. Not at ' + goal + ' yet: Plan the next round.',
                'تصرّف: اتثبّت. دلوقتي ' + rate + ' من 100. لسه موصلناش ' + goal + ': خطّط للجولة الجاية.');
    });
    bUndo.addEventListener('click', function(){
      hist[hist.length - 1].undone = true; used[plan] = true; bars(); step('act'); lock(); free();
      note(box, 'Act: undone. Back to ' + rate + ' of 100. That round still taught you something. Plan the next round.',
           'تصرّف: اتلغى. رجعنا لـ ' + rate + ' من 100. والجولة دي برضه علّمتك حاجة. خطّط للجولة الجاية.');
    });
    box.querySelector('.pdagain').addEventListener('click', reset);
    keep(box);
    reset();
  });

  /* ---- run an A/B test ---- */
  document.querySelectorAll('.abt').forEach(function(box){
    var pa = +box.getAttribute('data-a'), pb = +box.getAttribute('data-b'), rows = box.querySelector('.abrows');
    var log = [];
    function sim(p, n){ var c = 0; for(var i = 0; i < n; i++) if(Math.random() < p) c++; return c; }
    function pct(c, n){ return Math.round(c / n * 1000) / 10 + '%'; }
    function draw(){
      rows.querySelectorAll('.abr').forEach(function(r){ r.remove(); });
      log.forEach(function(r){
        var row = document.createElement('div'); row.className = 'abr w' + r.w;
        [r.n.toLocaleString('en'), r.ca + ' (' + pct(r.ca, r.n) + ')', r.cb + ' (' + pct(r.cb, r.n) + ')', r.w === 'T' ? 'a tie' : r.w].forEach(function(t){
          var s = document.createElement('span'); s.textContent = t; row.appendChild(s);
        });
        rows.appendChild(row);
      });
    }
    box.querySelectorAll('.abb button').forEach(function(b){
      b.addEventListener('click', function(){
        var n = +b.getAttribute('data-n');
        if(!n){ log = []; draw(); note(box, 'Press a button: each run shows the two versions to new visitors and counts the clicks.', 'دوس على زرار: كل مرة بنعرض النسختين لزوار جداد ونعدّ الضغطات.'); return; }
        var ca = sim(pa, n), cb = sim(pb, n);
        log.unshift({ n: n, ca: ca, cb: cb, w: ca > cb ? 'A' : (cb > ca ? 'B' : 'T') });
        if(log.length > 7) log.pop();
        draw();
        var same = log.filter(function(r){ return r.n === n; });
        var flips = same.some(function(r){ return r.w !== same[0].w; });
        if(n <= 20) note(box, 'With only 20 visitors each, a few clicks decide it' + (flips ? ' — and the winner has already changed between runs.' : '. Press it again: the winner may change.') + ' Too little data to decide.',
                         'مع 20 زائر بس لكل نسخة، شوية ضغطات بتحسم' + (flips ? ' — والفايز اتغيّر من مرة للتانية.' : '. دوس تاني: الفايز ممكن يتغيّر.') + ' بيانات قليلة مينفعش نقرر بيها.');
        else if(n <= 100) note(box, 'With 100 each it is steadier, but A can still win now and then. Collect more before deciding.',
                               'مع 100 لكل نسخة أثبت، بس A ممكن تكسب مرة كل شوية. اجمع بيانات أكتر قبل ما تقرر.');
        else note(box, 'With 1,000 visitors each, B wins almost every time: blue really is better here (about 13% against 10%). Decide only after enough data.',
                  'مع 1,000 زائر لكل نسخة، B بتكسب تقريبًا كل مرة: الأزرق فعلًا أحسن هنا (حوالي 13% قصاد 10%). متقررش غير بعد بيانات كفاية.');
      });
    });
    keep(box);
    note(box, 'Press a button: each run shows the two versions to new visitors and counts the clicks.', 'دوس على زرار: كل مرة بنعرض النسختين لزوار جداد ونعدّ الضغطات.');
  });

  /* ---- the live JavaScript box ---- */
  var WORKER = 'function show(x){ if(typeof x !== "object" || x === null) return String(x);' +
    ' try { return JSON.stringify(x); } catch(e) { return String(x); } }' +
    'var lines = 0;' +
    'var con = { log: function(){ if(++lines > 200){ postMessage({ t: "err", v: "Stopped after 200 lines. Is there a loop that never ends?" }); throw { stop: true }; }' +
    ' var a = []; for(var i = 0; i < arguments.length; i++) a.push(show(arguments[i]));' +
    ' postMessage({ t: "log", v: a.join(" ") }); } };' +
    'onmessage = function(e){ try { (new Function("console", e.data))(con); }' +
    ' catch(err) { if(!(err && err.stop)) postMessage({ t: "err", v: err.name + ": " + err.message }); }' +
    ' postMessage({ t: "done" }); };';
  var workerUrl = null;
  document.querySelectorAll('.jsrun').forEach(function(box){
    var ta = box.querySelector('textarea'), out = box.querySelector('.jout');
    var run = box.querySelector('.jrun'), w = null, timer = null, count = 0;
    function clear(label){
      out.innerHTML = '';
      var l = document.createElement('span'); l.className = 'lbl'; l.textContent = label; out.appendChild(l);
      count = 0;
    }
    function line(t, cls){
      if(count++ > 200) return;
      var l = document.createElement('span'); l.className = 'line' + (cls ? ' ' + cls : ''); l.textContent = t; out.appendChild(l);
    }
    function finish(){
      if(timer){ clearTimeout(timer); timer = null; }
      if(w){ w.terminate(); w = null; }
      run.disabled = false;
    }
    run.addEventListener('click', function(){
      finish();
      clear('Console — what prints');
      if(typeof Worker === 'undefined' || typeof Blob === 'undefined'){ line('This browser cannot run code here.', 'err'); return; }
      try {
        if(!workerUrl) workerUrl = URL.createObjectURL(new Blob([WORKER], { type: 'text/javascript' }));
        w = new Worker(workerUrl);
      } catch(e){ line('This browser cannot run code here.', 'err'); return; }
      run.disabled = true;
      w.onmessage = function(e){
        var m = e.data || {};
        if(m.t === 'log') line(m.v);
        else if(m.t === 'err') line(m.v, 'err');
        else if(m.t === 'done'){ if(!count) line('(nothing was printed)', 'dim'); finish(); }
      };
      w.onerror = function(e){ line((e && e.message) || 'Error', 'err'); if(e && e.preventDefault) e.preventDefault(); finish(); };
      timer = setTimeout(function(){
        line('Stopped: it ran too long. Is there a loop that never ends?', 'err');
        finish();
      }, 2000);
      w.postMessage(ta.value);
    });
    box.querySelector('.jreset').addEventListener('click', function(){ finish(); ta.value = ta.defaultValue; clear('Press Run'); });
    /* Tab types two spaces, as in a code editor, instead of leaving the box */
    ta.addEventListener('keydown', function(e){
      if(e.key !== 'Tab') return;
      e.preventDefault();
      var a = ta.selectionStart, b = ta.selectionEnd;
      ta.value = ta.value.slice(0, a) + '  ' + ta.value.slice(b);
      ta.selectionStart = ta.selectionEnd = a + 2;
    });
    keep(box);
  });
})();
