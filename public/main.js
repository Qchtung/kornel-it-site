// Menu toggle (mobile)
(function(){
  var btn=document.querySelector('.menu-btn'),list=document.getElementById('menu');
  if(btn&&list){
    btn.addEventListener('click',function(){
      var open=list.classList.toggle('open');btn.setAttribute('aria-expanded',open?'true':'false');
    });
    list.addEventListener('click',function(e){
      if(e.target.tagName==='A'){list.classList.remove('open');btn.setAttribute('aria-expanded','false');}
    });
  }
  var y=document.getElementById('year');if(y)y.textContent=new Date().getFullYear();
})();

// Contact form via Web3Forms (works without JS too: plain POST)
(function(){
  var form=document.getElementById('contact-form');if(!form)return;
  var status=form.querySelector('.form-status');
  var msg={ok:form.dataset.ok,err:form.dataset.err,sending:form.dataset.sending};
  form.addEventListener('submit',function(e){
    e.preventDefault();
    status.className='form-status';status.textContent=msg.sending;
    fetch(form.action,{method:'POST',headers:{'Accept':'application/json'},body:new FormData(form)})
      .then(function(r){return r.json();})
      .then(function(d){
        if(d.success){status.classList.add('ok');status.textContent=msg.ok;form.reset();}
        else{throw new Error(d.message||'error');}
      })
      .catch(function(){status.classList.add('err');status.textContent=msg.err;});
  });
})();
