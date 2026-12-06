/* ---- lecture 13's demos -----------------------------------------------------
   .stepper: the code tracer of lectures 9 to 12 -- lights a code line, fills
   the value boxes and prints to the console, one press at a time.
   .cf: fix the page -- a messy shop page, and one button per principle of
   design (contrast, repetition, alignment, proximity).
   .wf: the same page as a wireframe, then as the final design.
   .cmp: compare two numbers -- every comparison shows true or false.
   .pick: highlight, unify, order or group? (lecture 12's pick game, retold).
   .jsrun: a live JavaScript box. The code runs in a Web Worker (no page, no
   storage) and is stopped after two seconds, or after 200 printed lines, so
   a while loop that never ends cannot freeze the deck. Keys and swipes inside a demo stay there, so
   typing a space or pressing a button does not also turn the slide. */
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

  /* ---- fix the page: the four principles of design ---- */
  var CRAP = {
    c: ['Contrast: the shop name is big and bold, the prices stand out, and Buy looks like a button. The most important things are seen first.',
        'التباين: اسم المحل كبير وغامق، والأسعار باينة، وزرار Buy شكله زرار. أهم حاجة بتتشاف الأول.'],
    r: ['Repetition: both headings now share one style, and the bullets match. The page feels like one design.',
        'التكرار: العنوانين بقوا بنفس الشكل، والنقط زي بعض. الصفحة بقت تصميم واحد.'],
    a: ['Alignment: everything lines up on one left edge. The page looks ordered. (On an Arabic page, that edge is on the right.)',
        'المحاذاة: كل حاجة على نفس الخط من الشمال، فالصفحة بقت منظمة. (وفي صفحة عربي، الخط ده بيبقى على اليمين.)'],
    p: ['Proximity: each book’s picture, name, price and button sit together, with space between the books. Each book reads as one group.',
        'التقارب: صورة كل كتاب واسمه وسعره وزراره جنب بعض، وفيه مسافة بين الكتب. كل كتاب بقى مجموعة واحدة.']
  };
  var CRAP_OFF = {
    c: ['Contrast is off: everything looks the same size and weight, so nothing stands out.', 'التباين اتشال: كل حاجة بقت بنفس الحجم، فمفيش حاجة باينة.'],
    r: ['Repetition is off: each heading has its own style, and the bullets do not match.', 'التكرار اتشال: كل عنوان بشكل، والنقط مش زي بعض.'],
    a: ['Alignment is off: things start at different places, so the page looks untidy.', 'المحاذاة اتشالت: كل حاجة بتبدأ من مكان، فالصفحة شكلها مكركب.'],
    p: ['Proximity is off: the pictures, names and prices sit in rows far apart. Which price goes with which book?', 'التقارب اتشال: الصور والأسماء والأسعار في صفوف بعيدة عن بعض. أنهي سعر لأنهي كتاب؟']
  };
  document.querySelectorAll('.cf').forEach(function(box){
    var page = box.querySelector('.cfpage'), on = {}, K = ['c', 'r', 'a', 'p'];
    function sync(){
      K.forEach(function(k){
        page.classList.toggle('fx-' + k, !!on[k]);
        var b = box.querySelector('.cfb button[data-p="' + k + '"]');
        if(b) b.classList.toggle('on', !!on[k]);
      });
    }
    function start(){
      on = {}; sync();
      note(box, 'A messy page. Switch on one principle at a time, and watch what changes.',
           'صفحة مكركبة. شغّل مبدأ واحد كل مرة، وشوف إيه اللي بيتغيّر.');
    }
    box.querySelectorAll('.cfb button').forEach(function(b){
      b.addEventListener('click', function(){
        var p = b.getAttribute('data-p');
        if(p === 'x'){ start(); return; }
        on[p] = !on[p]; sync();
        var n = K.filter(function(k){ return on[k]; }).length;
        if(!on[p]) note(box, CRAP_OFF[p][0], CRAP_OFF[p][1]);
        else if(n === 4) note(box, CRAP[p][0] + ' All four are on: now press Messy again and compare.',
                              CRAP[p][1] + ' الأربعة شغالين: دوس Messy again وقارن.');
        else note(box, CRAP[p][0], CRAP[p][1]);
      });
    });
    keep(box);
    start();
  });

  /* ---- wireframe, then the final design ---- */
  document.querySelectorAll('.wf').forEach(function(box){
    var page = box.querySelector('.wfpage');
    function set(m){
      page.classList.toggle('design', m === 'design');
      box.querySelectorAll('.wfb button').forEach(function(b){ b.classList.toggle('on', b.getAttribute('data-m') === m); });
      if(m === 'design') note(box, 'The final design: colour, fonts and pictures are added, but every block stayed in its place. The wireframe had already decided what goes where.',
                             'التصميم النهائي: اتضاف لون وخطوط وصور، بس كل جزء فضل في مكانه. المخطط الهيكلي كان حدد كل حاجة فين.');
      else note(box, 'The wireframe: grey boxes only, no colour or decoration. It decides what goes where, and what comes first.',
                'المخطط الهيكلي: صناديق رمادي بس، من غير ألوان ولا زخارف. بيحدد كل حاجة فين، وإيه اللي ييجي الأول.');
    }
    box.querySelectorAll('.wfb button').forEach(function(b){
      b.addEventListener('click', function(){ set(b.getAttribute('data-m')); });
    });
    keep(box);
    set('wire');
  });

  /* ---- compare two numbers ---- */
  document.querySelectorAll('.cmp').forEach(function(box){
    var a = +box.getAttribute('data-a'), b = +box.getAttribute('data-b');
    function test(op){
      if(op === '<') return a < b;
      if(op === '>') return a > b;
      if(op === '<=') return a <= b;
      if(op === '>=') return a >= b;
      if(op === '===') return a === b;
      return a !== b;
    }
    function draw(){
      box.querySelector('.cma').textContent = a;
      box.querySelector('.cmb').textContent = b;
      box.querySelectorAll('.cmpr').forEach(function(r){
        var op = r.getAttribute('data-op'), v = test(op), res = r.querySelector('.cmpres');
        r.querySelector('.cmpv').textContent = a + ' ' + op + ' ' + b;
        res.textContent = v ? 'true' : 'false';
        r.classList.toggle('yes', v);
        res.classList.remove('pop'); void res.offsetWidth; res.classList.add('pop');
      });
      if(a === b) note(box, 'a and b are equal. Look: a <= b and a >= b are true, but a < b and a > b are false. The = in <= and >= lets "equal" count.',
                       'a و b متساويين. بص: a <= b و a >= b صح، بس a < b و a > b غلط. علامة = في <= و >= بتخلّي «يساوي» يتحسب.');
      else if(a < b) note(box, a + ' is less than ' + b + ': a < b, a <= b and a !== b are true. Now make a and b equal.',
                          a + ' أصغر من ' + b + ': a < b و a <= b و a !== b صح. دلوقتي خلّي a و b زي بعض.');
      else note(box, a + ' is greater than ' + b + ': a > b, a >= b and a !== b are true. Now make a and b equal.',
                a + ' أكبر من ' + b + ': a > b و a >= b و a !== b صح. دلوقتي خلّي a و b زي بعض.');
    }
    box.querySelectorAll('[data-d]').forEach(function(btn){
      btn.addEventListener('click', function(){
        var d = btn.getAttribute('data-d');
        if(d === 'a-') a = Math.max(0, a - 1);
        if(d === 'a+') a = Math.min(20, a + 1);
        if(d === 'b-') b = Math.max(0, b - 1);
        if(d === 'b+') b = Math.min(20, b + 1);
        draw();
      });
    });
    keep(box);
    draw();
  });

  /* ---- highlight, unify, order or group? ---- */
  document.querySelectorAll('.pick').forEach(function(box){
    var R = JSON.parse(box.getAttribute('data-rounds'));
    var btns = box.querySelectorAll('.pkb button'), nx = box.querySelector('.pknext');
    var i = 0, score = 0, tried = false, done = false;
    function fb(e, a){
      var p = box.querySelector('.pkfb');
      p.querySelector('.en').textContent = e;
      p.querySelector('.ar').textContent = iso(a);
    }
    function scoreline(){
      box.querySelector('.pkscore').textContent = 'Right first time: ' + score;
    }
    function show(){
      var r = R[i];
      done = false; tried = false;
      box.querySelector('.pkn').textContent = 'Change ' + (i + 1) + ' of ' + R.length;
      box.querySelector('.pkq .en').textContent = r.q;
      box.querySelector('.pkq .ar').textContent = iso(r.qa);
      btns.forEach(function(b){ b.classList.remove('ok', 'no', 'also'); b.disabled = false; });
      nx.disabled = true;
      scoreline();
      fb('Which principle is it? Press one.', 'أنهي مبدأ ده؟ دوس على واحد.');
    }
    btns.forEach(function(b){
      b.addEventListener('click', function(){
        if(done) return;
        var k = b.getAttribute('data-k'), r = R[i];
        var right = k === r.a, fine = r.ok && r.ok.indexOf(k) !== -1;
        if(right || fine){
          done = true;
          if(!tried) score++;
          btns.forEach(function(x){
            var xk = x.getAttribute('data-k');
            if(xk === r.a) x.classList.add('ok');
            else if(r.ok && r.ok.indexOf(xk) !== -1) x.classList.add('also');
            x.disabled = true;
          });
          scoreline();
          if(i === R.length - 1){
            fb((right ? 'Yes! ' : 'That works too. ') + r.why + ' Finished: ' + score + ' of ' + R.length + ' right first time.',
               r.whya + ' خلصت: ' + score + ' من ' + R.length + ' صح من أول مرة.');
          } else {
            fb((right ? 'Yes! ' : 'That works too. ') + r.why, r.whya);
            nx.disabled = false;
          }
        } else {
          tried = true;
          b.classList.add('no'); b.disabled = true;
          fb('Not this one. Ask: does it highlight, unify, order, or group?',
             'مش ده. اسأل نفسك: بيبرز، ولا بيوحّد، ولا بينظّم، ولا بيجمّع؟');
        }
      });
    });
    nx.addEventListener('click', function(){ if(i < R.length - 1){ i++; show(); } });
    box.querySelector('.pkagain').addEventListener('click', function(){ i = 0; score = 0; show(); });
    keep(box);
    show();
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
