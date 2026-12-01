/* ---- lecture 12's demos -----------------------------------------------------
   .stepper: the code tracer of lectures 9 and 10 -- lights a code line, fills
   the value boxes and prints to the console, one press at a time.
   .mx: the media explorer. .pick: pick the medium for a situation.
   .candy: share candies -- what is left over is the remainder (%).
   .jsrun: a live JavaScript box. The code runs in a Web Worker (no page, no
   storage) and is stopped after two seconds, so a loop that never ends
   cannot freeze the deck. Keys and swipes inside a demo stay there, so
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

  /* ---- the media explorer ---- */
  var DIR = {
    one:  'One-way: from the sender to the receivers only.',
    two:  'Two-way: users can respond and share.',
    both: 'Basically one-way, but two-way is possible through forms and comments.'
  };
  document.querySelectorAll('.mx').forEach(function(box){
    var data = JSON.parse(box.getAttribute('data-media')), by = {};
    data.forEach(function(m){ by[m.k] = m; });
    var arrow = box.querySelector('.mxarrow');
    function set(k){
      var m = by[k];
      box.setAttribute('data-dir', m.dir);
      box.querySelector('.mxico').textContent = m.ico;
      box.querySelector('.mxname').textContent = m.name;
      box.querySelectorAll('.mxc').forEach(function(c){
        c.classList.toggle('on', m.has.indexOf(c.getAttribute('data-c')) !== -1);
      });
      box.querySelector('.mxdt').textContent = DIR[m.dir];
      box.querySelector('.mxnet').textContent = m.net ? 'needed' : 'not needed';
      box.querySelectorAll('.mxb button').forEach(function(b){ b.classList.toggle('on', b.getAttribute('data-k') === k); });
      /* a fresh arrow restarts its animation */
      var copy = arrow.cloneNode(true); arrow.parentNode.replaceChild(copy, arrow); arrow = copy;
      note(box, m.en, m.ar);
    }
    box.querySelectorAll('.mxb button').forEach(function(b){
      b.addEventListener('click', function(){ set(b.getAttribute('data-k')); });
    });
    keep(box);
    set(data[0].k);
  });

  /* ---- pick the medium ---- */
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
      box.querySelector('.pkn').textContent = 'Situation ' + (i + 1) + ' of ' + R.length;
      box.querySelector('.pkq .en').textContent = r.q;
      box.querySelector('.pkq .ar').textContent = iso(r.qa);
      btns.forEach(function(b){ b.classList.remove('ok', 'no', 'also'); b.disabled = false; });
      nx.disabled = true;
      scoreline();
      fb('Which medium fits best? Press one.', 'أنهي وسيلة أنسب؟ دوس على واحدة.');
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
          fb('Not the best fit. Ask: wide reach, full detail, word of mouth, or one person?',
             'مش الأنسب. اسأل نفسك: انتشار واسع، ولا تفاصيل كاملة، ولا تناقل، ولا شخص واحد؟');
        }
      });
    });
    nx.addEventListener('click', function(){ if(i < R.length - 1){ i++; show(); } });
    box.querySelector('.pkagain').addEventListener('click', function(){ i = 0; score = 0; show(); });
    keep(box);
    show();
  });

  /* ---- share the candies ---- */
  document.querySelectorAll('.candy').forEach(function(box){
    var t = +box.getAttribute('data-total'), k = +box.getAttribute('data-kids');
    var grid = box.querySelector('.cdgrid');
    function cell(cls, txt, d){
      var s = document.createElement('span');
      s.className = cls; s.textContent = txt;
      if(d !== undefined) s.style.animationDelay = d + 'ms';
      grid.appendChild(s);
    }
    function draw(){
      var q = Math.floor(t / k), r = t % k;
      box.querySelector('.cdt').textContent = t;
      box.querySelector('.cdk').textContent = k;
      grid.innerHTML = '';
      grid.style.gridTemplateColumns = 'repeat(' + k + ', minmax(0, 1fr))';
      for(var c = 0; c < k; c++) cell('kid', '🧒');
      for(var n = 0; n < t; n++) cell(n < q * k ? 'cd full' : 'cd left', '', n * 45);
      box.querySelector('.cdeach').textContent = t + ' candies ÷ ' + k + ' children: ' + q + ' each, ' + r + ' left over';
      box.querySelector('.cdmod').textContent = t + ' % ' + k + ' = ' + r;
      if(r === 0) note(box, 'Nothing is left over: ' + t + ' shares exactly between ' + k + '. So ' + t + ' % ' + k + ' is 0.',
                       'مفيش حاجة فاضلة: الـ ' + t + ' اتقسموا بالظبط على ' + k + '. يبقى ' + t + ' % ' + k + ' = 0.');
      else if(q === 0) note(box, 'Fewer candies than children: nobody gets a full share, so all ' + t + ' are left over. ' + t + ' % ' + k + ' is ' + t + '.',
                            'الحلويات أقل من العيال: محدش ياخد دور كامل، فالـ ' + t + ' كلهم فاضلين. ' + t + ' % ' + k + ' = ' + t + '.');
      else note(box, 'Each child gets ' + q + '. The ' + r + ' gold ones are left over: that is the remainder, ' + t + ' % ' + k + '.',
                'كل طفل ياخد ' + q + '. والـ ' + r + ' الدهبي هما اللي فاضلين: ده باقي القسمة، ' + t + ' % ' + k + '.');
    }
    box.querySelectorAll('[data-d]').forEach(function(b){
      b.addEventListener('click', function(){
        var d = b.getAttribute('data-d');
        if(d === 't-') t = Math.max(0, t - 1);
        if(d === 't+') t = Math.min(40, t + 1);
        if(d === 'k-') k = Math.max(1, k - 1);
        if(d === 'k+') k = Math.min(9, k + 1);
        draw();
      });
    });
    keep(box);
    draw();
  });

  /* ---- the live JavaScript box ---- */
  var WORKER = 'function show(x){ if(typeof x !== "object" || x === null) return String(x);' +
    ' try { return JSON.stringify(x); } catch(e) { return String(x); } }' +
    'var con = { log: function(){ var a = []; for(var i = 0; i < arguments.length; i++) a.push(show(arguments[i]));' +
    ' postMessage({ t: "log", v: a.join(" ") }); } };' +
    'onmessage = function(e){ try { (new Function("console", e.data))(con); }' +
    ' catch(err) { postMessage({ t: "err", v: err.name + ": " + err.message }); }' +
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
