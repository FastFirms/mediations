#!/usr/bin/env python3
"""Free consent orders template builder: /consent-orders-template/

The tool produces a plain-English draft of what a couple has agreed. It is NOT
court-order wording and has no signature block on purpose: a signed, dated parenting
agreement can itself be a parenting plan. Everything typed stays in the browser tab;
only the follow-up form (name, email, phone, which service, and flags) is sent.

The lawyer panel takes an enquiry, not a payment, until the law firm confirms how
fees paid in advance are held (trust money) and exactly what the price covers.
"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from templates import (head, nav, page_end, crumb_html, faq_html, org_schema, faq_schema,
                       breadcrumb_schema, BOOK_URL, PHONE, PHONE_HREF)
OUT = os.environ.get("MED_SITE_OUT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "consent-orders-template"
PRICES = {"property": 2900, "parenting": 3200, "both": 4600}
SUPER, COURT_FEE = 495, 215

TITLE = "Free Consent Orders Template Australia | Online Builder"
DESC = "Free consent orders template for property and parenting in Australia. Build it online, download a clear draft, then have a lawyer prepare the court orders."
assert len(TITLE) <= 60 and len(DESC) <= 160, (len(TITLE), len(DESC))

QA = [
 ("Is the template really free?", "Yes. You can build it, download it and use it at no cost, and you don't need an account. If you'd like a family lawyer to turn it into court documents, that's a separate paid service."),
 ("Is it legally binding once we've filled it in?", "No. It's a draft that records what you've agreed. Your agreement becomes binding when the court makes the orders."),
 ("Do we need a lawyer for consent orders?", "The court doesn't require one, but it recommends that each of you gets independent legal advice. Property orders are usually final, so mistakes can be expensive and hard to undo. A lawyer also makes sure the wording can be enforced."),
 ("Can we sign this and file it?", "No. The court has its own forms, and orders need more precise wording than this draft. Please don't sign it. Use it as the starting point for the court's proposed orders template, or give it to a lawyer."),
 ("How much does it cost to have a lawyer do it?", f"Our fixed price is ${PRICES['property']:,} for property, ${PRICES['parenting']:,} for parenting, or ${PRICES['both']:,} for both, including GST. Splitting super is ${SUPER} for each fund. The court's filing fee of ${COURT_FEE} is extra."),
 ("Can one lawyer act for both of us?", "One lawyer can't advise you both. The lawyer acts for one of you and prepares the documents. We recommend the other person gets their own advice before signing."),
 ("What if we haven't agreed on everything?", f'Leave those parts blank or choose "Not decided yet". Your draft will list what\'s still to settle. A <a href="{BOOK_URL}">free 15-minute call with a mediator</a> is a good next step.'),
 ("Do you keep what we type?", "No. Your answers stay in your browser until you close the tab, and the file is made on your own device. If you ask us to contact you, we only receive your contact details and a short note about the type of help you need."),
 ("Does this work in Western Australia?", "Western Australia has its own Family Court, forms and some different rules. You can still use the builder to record what you've agreed, but our fixed-price lawyer service doesn't cover WA."),
]

CSS = """<style>
#builder{scroll-margin-top:84px}
.cb{max-width:820px;margin:0 auto;background:#fff;border:1px solid var(--line);border-radius:20px;padding:clamp(22px,4vw,44px);box-shadow:var(--shadow)}
.cb [hidden]{display:none!important}
.cb-bar{height:6px;border-radius:3px;background:var(--line);overflow:hidden}.cb-bar i{display:block;height:100%;background:var(--sage);transition:width .3s}
.cb-step{font-size:.88rem;color:var(--ink-soft);margin:10px 0 20px}
.cb h2{font-size:clamp(1.4rem,3vw,1.75rem);line-height:1.25;margin:0 0 6px;outline:none;color:var(--sage-deep)}
.cb h3{font-size:1.12rem;line-height:1.35;margin:26px 0 10px;color:var(--ink)}
.cb-sub{color:var(--ink-soft);margin:0 0 24px;line-height:1.6}
.cb-f{margin:0 0 20px;border:0;padding:0;min-width:0}
.cb-f>label,.cb-f>legend{display:block;font-weight:600;font-size:.96rem;margin:0 0 7px;padding:0;color:var(--ink)}
.cb-h{display:block;font-weight:400;font-size:.87rem;color:var(--ink-soft);margin-top:3px;line-height:1.5}
.cb input[type=text],.cb input[type=email],.cb input[type=tel],.cb input[type=date],.cb select,.cb textarea{width:100%;box-sizing:border-box;padding:12px 14px;border:1.5px solid var(--line);border-radius:10px;font:inherit;font-size:16px;line-height:1.4;background:#fff;color:var(--ink);min-height:48px}
.cb textarea{min-height:96px;resize:vertical}
.cb :is(input,select,textarea):focus-visible{outline:3px solid rgba(41,75,142,.35);outline-offset:1px}
.cb-o{display:grid;gap:9px}
.cb-o label,.cb-ck{display:flex;gap:11px;align-items:center;min-height:48px;box-sizing:border-box;padding:10px 14px;border:1.5px solid var(--line);border-radius:10px;cursor:pointer;line-height:1.4}
.cb-o label:has(input:checked){border-color:var(--sage-deep);background:#f0f5ff}
.cb-o input,.cb-ck input{width:18px;height:18px;flex:none;margin:0}
.cb-ck{border:0;padding:0;align-items:flex-start;font-size:.92rem}
.cb-2{display:grid;grid-template-columns:1fr 1fr;gap:0 18px}
.cb-item{border:1px solid var(--line);border-radius:14px;padding:20px 20px 2px;margin:0 0 16px;background:#f8faff}
.cb-item-h{display:flex;justify-content:space-between;align-items:center;gap:12px;margin:0 0 14px}.cb-item-h strong{color:var(--sage-deep)}
.cb-x{background:none;border:0;color:#a34208;font:inherit;font-size:.9rem;text-decoration:underline;cursor:pointer;padding:10px 0}
.cb-add{width:100%;min-height:50px;border:1.5px dashed var(--sage);border-radius:12px;background:#fff;color:var(--sage-deep);font:inherit;font-weight:600;cursor:pointer}
.cb-n{border-left:4px solid var(--terra);background:#fff6ef;border-radius:0 12px 12px 0;padding:15px 18px;margin:0 0 20px;line-height:1.6;font-size:.96rem}
.cb-n.i{border-color:var(--sage);background:#f0f5ff}.cb-n a,.cb-cl a{color:var(--sage-deep);text-decoration:underline}
.cb-nav{display:flex;gap:12px;margin-top:28px}
.cb-b{min-height:52px;padding:13px 24px;border-radius:12px;font:inherit;font-weight:700;cursor:pointer;border:1.5px solid var(--line);background:#fff;color:var(--ink);text-align:center}
.cb-b.p{flex:1;background:var(--terra);border-color:var(--terra);color:#fff}.cb-b.p:hover{background:var(--terra-deep)}
.cb-b.s{background:var(--sage-deep);border-color:var(--sage-deep);color:#fff}
.cb-err{color:var(--terra-deep);font-weight:600;margin:14px 0 0}
.cb-foot{font-size:.86rem;color:var(--ink-soft);margin:18px 0 0;line-height:1.55}
.cb-doc{border:1px solid var(--line);border-radius:14px;padding:22px;margin:22px 0 0;max-height:440px;overflow:auto;background:#fcfdff}
.cb-doc h3:first-child{margin-top:0}.cb-doc ol{margin:0;padding-left:26px}.cb-doc li{margin:0 0 9px;line-height:1.6;overflow-wrap:anywhere}
.cb-t{width:100%;border-collapse:collapse;margin:6px 0 10px}.cb .cb-t{display:table!important}.cb-t td,.cb-t th{padding:9px 6px;border-bottom:1px solid var(--line);text-align:right;font-size:.95rem}.cb-t :is(td,th):first-child{text-align:left}
.cb-dl{display:flex;gap:12px;flex-wrap:wrap}.cb-dl .cb-b{flex:1 1 210px}
.cb-law{background:var(--sage-deep);color:#e4eaf6;border-radius:18px;padding:clamp(24px,4vw,38px);margin:28px 0 0;scroll-margin-top:90px}
.cb-law h2{color:#fff}.cb-law p{color:#e4eaf6;line-height:1.6;margin:0 0 14px}.cb-law a{color:#fff;text-decoration:underline}
.cb-price{font-size:2.3rem;font-weight:700;color:#fff;line-height:1.2}.cb-price small{display:block;font-size:.92rem;font-weight:500;color:#cfd9ee}
.cb-law ul{list-style:none;margin:14px 0 20px;padding:0}.cb-law li{position:relative;padding-left:28px;margin:0 0 9px;line-height:1.5}
.cb-law li::before{content:"\\2713";position:absolute;left:2px;color:#f5c347;font-weight:700}
.cb-form{background:#fff;color:var(--ink);border-radius:14px;padding:22px}.cb-form p{color:var(--ink)}.cb-form a{color:var(--sage-deep)}
.cb-form .cb-b{width:100%}
.cb-more{padding:clamp(40px,6vw,70px) 0 0}.cb-more h2{color:var(--sage);font-size:clamp(1.6rem,3.2vw,2.2rem);line-height:1.2;margin:0 0 14px}
.cb-more h3{font-size:1.2rem;margin:26px 0 12px;color:var(--ink)}.cb-more p{line-height:1.7;margin:0 0 16px}.cb-more table{width:100%;border-collapse:collapse;margin:0 0 18px}.cb-more th{background:var(--sage-deep);color:#fff;text-align:left}.cb-more :is(td,th){padding:12px 14px;border-bottom:1px solid var(--line);line-height:1.5;vertical-align:top}.cb-more tbody tr:nth-child(even){background:#f3f7ff}
.cb-more ol,.cb-more ul{padding-left:22px}.cb-more li{margin-bottom:10px;line-height:1.65}
@media(max-width:620px){.cb-2{grid-template-columns:1fr}}
</style>"""

JS = r"""<script>
(function(){
var CFG=@@CFG@@, KEY='ma_cob', box=document.getElementById('cb-body'), S={a:{},l:{}}, cur=0, seen={}, sentId=null;
try{var sv=JSON.parse(sessionStorage.getItem(KEY));if(sv&&sv.a&&sv.l){S=sv;}}catch(e){}
function save(){try{sessionStorage.setItem(KEY,JSON.stringify(S));}catch(e){}}
function track(n,p){try{gtag('event',n,p||{});}catch(e){}}
function once(n,p){var k=n+JSON.stringify(p||{});if(seen[k])return;seen[k]=1;track(n,p);}
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function v(k){return String(S.a[k]||'').trim();}
function A(){return v('nameA')||'Person A';} function B(){return v('nameB')||'Person B';}
function other(p){return p==='A'?B():A();} function who(p){return p==='A'?A():B();}
function num(x){var n=parseFloat(String(x==null?'':x).replace(/[^0-9.]/g,''));return isFinite(n)?n:0;}
function money(n){return (n<0?'-':'')+'$'+Math.round(Math.abs(n)).toLocaleString('en-AU');}
function filled(x){return String(x==null?'':x).trim()!=='';}
function day(d){if(!d)return'';var m=/^(\d{4})-(\d\d)-(\d\d)$/.exec(d);if(!m)return d;return parseInt(m[3],10)+' '+['January','February','March','April','May','June','July','August','September','October','November','December'][m[2]-1]+' '+m[1];}
function prop(){return v('need')!=='parenting';} function kids(){return v('need')!=='property';}
function L(k){return S.l[k]||(S.l[k]=[]);}
function AB(x){return [['A',A()+x],['B',B()+x]];}
var UND=['','Not decided yet'];

/* ── Questions ── */
var LISTS={
 children:{one:'Child',add:'Add another child',min:1,f:function(){return[{k:'name',t:'Full name'},{k:'dob',t:'Date of birth',type:'date'}];}},
 homes:{one:'Property',add:'Add a home or other real estate',f:function(){return[
  {k:'addr',t:'Address',w:1},{k:'own',t:'Whose name is it in now?',type:'select',o:[['','Choose one']].concat(AB(''),[['AB','Both names'],['X','Someone else or not sure']])},
  {k:'val',t:'Value',h:'Your best estimate, in dollars'},{k:'owe',t:'Mortgage still owing',h:'Enter 0 if there isn\u2019t one'},
  {k:'out',t:'What have you agreed?',type:'select',re:1,o:[UND].concat(AB(' keeps it'),[['S','Sell it and share the money']])},
  {k:'pct',t:'Share of the sale money for '+A()+' (%)',h:B()+' gets the rest',show:function(i){return i.out==='S';}},
  {k:'by',t:'To be finished by',type:'date'},
  {k:'fall',t:'What happens if that can\u2019t be done in time?',h:'For example: \u201cIf the bank won\u2019t refinance, we sell it.\u201d',type:'area',w:1}];}},
 assets:{one:'Item',add:'Add an account, vehicle or other item',f:function(){return[
  {k:'kind',t:'What is it?',type:'select',o:[['','Choose one'],['Bank account','Bank account or savings'],['Vehicle','Car or other vehicle'],['Shares','Shares or investments'],['Household items','Furniture or household items'],['Business or trust','Business, company or trust'],['Other','Something else']]},
  {k:'desc',t:'Describe it',h:'For example: the bank and last four digits, or make and registration'},
  {k:'val',t:'Value',h:'In dollars'},
  {k:'out',t:'What have you agreed?',type:'select',re:1,o:[UND].concat(AB(' keeps it'),[['S','Share it between us']])},
  {k:'pct',t:'Share for '+A()+' (%)',h:B()+' gets the rest',show:function(i){return i.out==='S';}},
  {k:'by',t:'To be finished by',type:'date'}];}},
 supers:{one:'Super fund',add:'Add a super fund',f:function(){return[
  {k:'fund',t:'Fund name'},{k:'own',t:'Whose super is it?',type:'select',re:1,o:[['','Choose one']].concat(AB(''))},
  {k:'val',t:'Balance',h:'In dollars, from the latest statement'},{k:'asat',t:'Balance as at',type:'date'},
  {k:'out',t:'What have you agreed?',type:'select',re:1,o:[UND,['K','They keep all of it'],['S','Split it']]},
  {k:'amt',t:'Amount to go to the other person',h:'In dollars',show:function(i){return i.out==='S';}}];}},
 debts:{one:'Debt',add:'Add a debt',f:function(){return[
  {k:'desc',t:'Who is it owed to, and what for?',h:'Leave out mortgages you\u2019ve already listed'},{k:'val',t:'Amount owing',h:'In dollars'},
  {k:'out',t:'Who will pay it?',type:'select',re:1,o:[UND].concat(AB(''),[['S','We\u2019ll share it']])},
  {k:'pct',t:'Share for '+A()+' to pay (%)',h:B()+' pays the rest',show:function(i){return i.out==='S';}}];}}
};
function Q(){var P=prop(),K=kids(),both=P&&K,s=[
 {id:'start',t:'First, a few basics',s:'This takes about 10 to 15 minutes. Skip anything you\u2019re not sure about.',f:[
  {k:'need',t:'What do you want to cover?',type:'radio',o:[['property','Property and money'],['parenting','Arrangements for our children'],['both','Both']]},
  {k:'agreed',t:'How much have you agreed?',type:'radio',o:[['yes','Everything'],['mostly','Most of it'],['no','Not much yet']]},
  {k:'state',t:'Where do you live?',type:'select',o:[['','Choose one'],['NSW','NSW'],['VIC','Victoria'],['QLD','Queensland'],['SA','South Australia'],['TAS','Tasmania'],['ACT','ACT'],['NT','Northern Territory'],['WA','Western Australia'],['OS','Outside Australia']]},
  {k:'free',t:'Do you feel safe, and free to say no to anything here?',type:'radio',o:[['yes','Yes'],['no','No, or I\u2019m not sure']]}]},
 {id:'people',t:'About you both',s:'Use your full legal names if you can.',f:[
  {k:'nameA',t:'Your name',half:1},{k:'nameB',t:'The other person\u2019s name',half:1},
  {k:'rel',t:'Were you married?',type:'radio',o:[['married','Yes, married'],['defacto','No, de facto']]},
  {k:'sep',t:'Date you separated',type:'date',half:1},
  {k:'div',t:'Date your divorce became final',h:'Leave blank if you\u2019re not divorced',type:'date',half:1,show:function(){return v('rel')==='married';}},
  {k:'case',t:'Is there a court case, or are there court orders already?',type:'radio',o:[['no','No'],['yes','Yes']]}].concat(K?[{list:'children',t:'Your children'}]:[])}];
 if(P)s.push({id:'homes',t:'Homes and real estate',s:'Add each property you own together or separately. If you don\u2019t own any, go to the next step.',f:[{list:'homes'}]},
  {id:'assets',t:'Savings, vehicles and other things',s:'Add anything worth recording. You don\u2019t need to list every small item.',f:[{list:'assets'}]},
  {id:'super',t:'Superannuation',s:'Super counts as property when you separate, even if you\u2019re not splitting it.',f:[{list:'supers'}]},
  {id:'debts',t:'Debts and payments',s:'Credit cards, car loans, personal loans and tax.',f:[{list:'debts'},
   {k:'pay',t:'Will one of you pay the other a lump sum?',type:'select',re:1,o:[UND,['N','No'],['A',A()+' pays '+B()],['B',B()+' pays '+A()]]},
   {k:'payamt',t:'How much?',h:'In dollars',half:1,show:function(){return v('pay')==='A'||v('pay')==='B';}},
   {k:'payby',t:'Paid by',type:'date',half:1,show:function(){return v('pay')==='A'||v('pay')==='B';}},
   {k:'maint',t:'Will one of you pay the other ongoing support?',h:'This is called spousal maintenance. It\u2019s separate from child support.',type:'select',re:1,o:[UND,['N','No'],['A',A()+' pays '+B()],['B',B()+' pays '+A()]]},
   {k:'maintd',t:'How much, how often and until when?',show:function(){return v('maint')==='A'||v('maint')==='B';}}]});
 if(K)s.push({id:'time',t:'Where your children live',s:'Be specific about days and times. It prevents arguments later.',f:[
   {k:'live',t:'Who will the children live with?',type:'select',o:[UND].concat(AB(''),[['AB','Both of us, sharing time']])},
   {k:'sched',t:'The weekly or fortnightly routine',h:'For example: \u201cWith Sam every second weekend, from 3:30 pm Friday to 5 pm Sunday.\u201d',type:'area'},
   {k:'from',t:'Starting on',type:'date'},
   {k:'change',t:'Changeovers',h:'Where, what time, and who drives',type:'area'}]},
  {id:'hols',t:'Holidays and special days',s:'Say who has the children, and whether it swaps each year.',f:[
   {k:'school',t:'School holidays',type:'area'},{k:'xmas',t:'Christmas, or your family\u2019s main celebrations',type:'area'},
   {k:'bday',t:'Birthdays',type:'area'},{k:'mfday',t:'Mother\u2019s Day and Father\u2019s Day',type:'area'}]},
  {id:'decide',t:'Decisions, calls and travel',s:'',f:[
   {k:'major',t:'Who makes the big decisions, such as school and health?',type:'select',o:[UND,['AB','We decide together']].concat(AB(' decides'))},
   {k:'calls',t:'Calls and messages with the other parent',h:'Which days, what time and how',type:'area'},
   {k:'travel',t:'Holidays away and overseas travel',h:'How much notice, and who holds the passports',type:'area'}]});
 s.push({id:'other',t:'Anything else?',s:'Add anything we haven\u2019t asked about.',f:[
   {k:'extra',t:'Other things you\u2019ve agreed',type:'area'},{k:'open',t:'Things you still need to sort out',h:'One on each line',type:'area'}]},
  {id:'done',t:'Your draft is ready',s:'',done:1});
 return s;}

/* ── Rendering ── */
function field(f,obj,pre){
 if(f.show&&!f.show(obj))return'';
 var id=pre+f.k,val=obj[f.k]==null?'':obj[f.k],h=f.h?'<span class="cb-h" id="'+id+'-h">'+esc(f.h)+'</span>':'',d=f.h?' aria-describedby="'+id+'-h"':'',at=' data-p="'+pre+'" data-k="'+f.k+'"'+(f.re?' data-re="1"':'')+d,x;
 if(f.type==='radio')return'<fieldset class="cb-f"><legend>'+esc(f.t)+h+'</legend><div class="cb-o">'+f.o.map(function(o,i){return'<label><input type="radio" name="'+id+'" id="'+id+(i?'-'+i:'')+'" value="'+o[0]+'"'+at+(val===o[0]?' checked':'')+'>'+esc(o[1])+'</label>';}).join('')+'</div></fieldset>';
 if(f.type==='select')x='<select id="'+id+'"'+at+'>'+f.o.map(function(o){return'<option value="'+o[0]+'"'+(val===o[0]?' selected':'')+'>'+esc(o[1])+'</option>';}).join('')+'</select>';
 else if(f.type==='area')x='<textarea id="'+id+'" maxlength="1500"'+at+'>'+esc(val)+'</textarea>';
 else x='<input id="'+id+'" type="'+(f.type||'text')+'" maxlength="200" autocomplete="off"'+(/dollars|%/.test((f.h||'')+f.t)?' inputmode="decimal"':'')+at+' value="'+esc(val)+'">';
 return'<div class="cb-f"'+(f.w?' style="grid-column:1/-1"':'')+'><label for="'+id+'">'+esc(f.t)+h+'</label>'+x+'</div>';}
function listHtml(k,title){var c=LISTS[k],r=L(k);if(c.min&&!r.length)r.push({});
 return(title?'<h3>'+esc(title)+'</h3>':'')+r.map(function(it,i){return'<div class="cb-item"><div class="cb-item-h"><strong>'+c.one+' '+(i+1)+'</strong>'+(c.min&&r.length===1?'':'<button type="button" class="cb-x" data-rm="'+k+':'+i+'" aria-label="Remove '+c.one+' '+(i+1)+'">Remove</button>')+'</div><div class="cb-2">'+c.f().map(function(f){return field(f,it,k+'-'+i+'-');}).join('')+'</div></div>';}).join('')+'<button type="button" class="cb-add" data-add="'+k+'">+ '+c.add+'</button>';}
function note(t,c){return'<div class="cb-n '+(c||'')+'">'+t+'</div>';}
var SAFE='<strong>Please talk to someone before you go further.</strong> You don\u2019t have to agree to anything. For free, confidential support, call <a href="tel:1800737732">1800RESPECT (1800 737 732)</a>. If you\u2019re in danger, call <a href="tel:000">000</a>. A lawyer or your local legal aid office can explain your options privately.';
function late(){if(!prop())return false;var d=v('rel')==='defacto'?v('sep'):v('div');if(!d)return false;var t=new Date(d+'T00:00:00');if(isNaN(t))return false;t.setFullYear(t.getFullYear()+(v('rel')==='defacto'?2:1));return t<new Date();}
function notes(id){var h='';
 if(id==='start'){if(v('free')==='no')h+=note(SAFE);if(v('state')==='WA')h+=note('Western Australia has its own Family Court, forms and some different rules. You can still record what you\u2019ve agreed here, but use WA forms and a WA lawyer.');
  if(v('agreed')==='no')h+=note('That\u2019s fine. You can use this to see what needs deciding. If you get stuck, a mediator can help you settle it. <a href="@@BOOK@@" target="_blank" rel="noopener">Book a free 15-minute call</a>.','i');}
 if(id==='people'){if(late())h+=note('<strong>You may be past the time limit for property orders.</strong> The usual limit is 12 months after a divorce, or two years after a de facto relationship ends. You may still be able to apply, but talk to a lawyer first.');
  if(v('case')==='yes')h+=note('Because there\u2019s already a case or orders, please get legal advice before you agree to anything new.');}
 if(id==='assets'&&L('assets').some(function(x){return x.kind==='Business or trust';}))h+=note('Businesses and trusts can have tax and legal effects that are easy to miss. Get advice from a lawyer and an accountant on this one.');
 if(id==='super'&&L('supers').some(function(x){return x.out==='S';}))h+=note('To split super, the fund\u2019s trustee must be told in writing at least 28 days before you file.','i');
 return h;}
function render(move){var st=Q();cur=Math.max(0,Math.min(cur,st.length-1));var s=st[cur],h='';
 document.getElementById('cb-fill').style.width=Math.round((cur+1)/st.length*100)+'%';
 document.getElementById('cb-count').textContent='Step '+(cur+1)+' of '+st.length;
 h='<h2 id="cb-title" tabindex="-1">'+esc(s.t)+'</h2>'+(s.s?'<p class="cb-sub">'+esc(s.s)+'</p>':'');
 if(s.done)h+=finish();
 else{var half=[];s.f.forEach(function(f){if(f.half){half.push(field(f,S.a,'a-'));return;}if(half.length){h+='<div class="cb-2">'+half.join('')+'</div>';half=[];}h+=f.list?listHtml(f.list,f.t):field(f,S.a,'a-');});if(half.length)h+='<div class="cb-2">'+half.join('')+'</div>';
  h+='<div id="cb-notes" aria-live="polite" style="margin-top:20px">'+notes(s.id)+'</div>';}
 h+='<p class="cb-err" id="cb-err" role="alert" hidden></p><div class="cb-nav">'+(cur?'<button type="button" class="cb-b" data-go="-1">\u2190 Back</button>':'')+(s.done?'':'<button type="button" class="cb-b p" data-go="1">'+(cur===st.length-2?'See my draft':'Next')+' \u2192</button>')+'</div>';
 box.innerHTML=h;
 if(move){document.getElementById('cb-title').focus({preventScroll:true});window.scrollTo({top:Math.max(0,document.getElementById('builder').getBoundingClientRect().top+window.pageYOffset-84),behavior:'instant'});}
 if(s.done){loadPdf();once('consent_builder_complete',{need:v('need')});}}

/* ── The draft ── */
function pctOk(i){var n=num(i.pct);return filled(i.pct)&&n>=0&&n<=100;}
function by(d){return d?' by '+day(d):'';}
function line(x){x=String(x).trim().replace(/\s*\n+\s*/g,'; ');return /[.!?]$/.test(x)?x:x+'.';}
function draft(){var P=prop(),K=kids(),sec=[],gap=[],a=A(),b=B();
 function add(h,it){it=it.filter(Boolean);if(it.length)sec.push({h:h,i:it});}
 var ppl=[];ppl.push('This draft is between '+a+' and '+b+'.');
 if(v('sep'))ppl.push('They separated on '+day(v('sep'))+'.');
 if(v('rel')==='married'&&v('div'))ppl.push('Their divorce became final on '+day(v('div'))+'.');
 if(K){var ch=L('children').filter(function(c){return filled(c.name);});if(ch.length)ppl.push('It covers '+ch.map(function(c){return c.name.trim()+(c.dob?' (born '+day(c.dob)+')':'');}).join(', ')+'.');else gap.push('Your children\u2019s names and dates of birth');}
 if(!v('nameA')||!v('nameB'))gap.push('Both of your full names');
 add('Who this is about',ppl);
 if(P){
  add('Homes and real estate',L('homes').map(function(i,n){var d=filled(i.addr)?i.addr.trim():'Property '+(n+1);
   if(!i.out){gap.push('What happens to '+d);return'';}
   if(i.out!=='X'&&!i.by)gap.push('A finish date for '+d);
   if(i.out==='S'){if(!pctOk(i)){gap.push('How the sale money from '+d+' is shared');}return d+' will be sold'+by(i.by)+'. After the mortgage and selling costs are paid, '+(pctOk(i)?a+' receives '+num(i.pct)+'% and '+b+' receives '+(100-num(i.pct))+'%.':'the money is shared in proportions still to be decided.')+(filled(i.fall)?' If this can\u2019t be done in time: '+line(i.fall):'');}
   var o=i.out==='A'?'B':'A',t=who(i.out)+' keeps '+d+'.';
   if(i.own==='AB'||i.own===o)t+=' '+who(o)+' transfers their interest to '+who(i.out)+by(i.by)+'.';
   if(num(i.owe)>0)t+=' '+who(i.out)+' takes over the mortgage of about '+money(num(i.owe))+' and refinances it if needed, so '+who(o)+' is no longer responsible for it.';
   if(filled(i.fall))t+=' If this can\u2019t be done in time: '+line(i.fall);else gap.push('What happens if '+d+' can\u2019t be transferred or refinanced in time');return t;}));
  add('Savings, vehicles and other things',L('assets').map(function(i,n){var d=(filled(i.desc)?i.desc.trim():'Item '+(n+1))+(i.kind&&i.kind!=='Other'?' ('+i.kind.toLowerCase()+')':'')+(num(i.val)?', worth about '+money(num(i.val)):'');
   if(!i.out){gap.push('Who keeps '+d);return'';}
   if(i.out==='S'){if(!pctOk(i)){gap.push('How '+d+' is shared');return a+' and '+b+' share '+d+', in proportions still to be decided.';}return a+' receives '+num(i.pct)+'% and '+b+' receives '+(100-num(i.pct))+'% of '+d+by(i.by)+'.';}
   return who(i.out)+' keeps '+d+(i.by?', to be finished'+by(i.by):'')+'.';}));
  add('Superannuation',L('supers').map(function(i,n){var d=(filled(i.fund)?i.fund.trim():'Super fund '+(n+1))+(num(i.val)?' (balance about '+money(num(i.val))+(i.asat?' at '+day(i.asat):'')+')':'');
   if(!i.own){gap.push('Whose super '+d+' is');return'';}
   if(!i.out){gap.push('Whether to split '+d);return'';}
   if(i.out==='K')return who(i.own)+' keeps all of their super in '+d+'.';
   if(!num(i.amt)){gap.push('How much of '+d+' goes to '+other(i.own));return who(i.own)+'\u2019s super in '+d+' is split, with the amount still to be decided.';}
   return who(i.own)+'\u2019s super in '+d+' is split, with '+money(num(i.amt))+' going to '+other(i.own)+'.';}));
  add('Debts',L('debts').map(function(i,n){var d=(filled(i.desc)?i.desc.trim():'Debt '+(n+1))+(num(i.val)?' (about '+money(num(i.val))+')':'');
   if(!i.out){gap.push('Who pays '+d);return'';}
   if(i.out==='S'){if(!pctOk(i)){gap.push('How '+d+' is shared');return a+' and '+b+' share this debt, in proportions still to be decided: '+d+'.';}return a+' pays '+num(i.pct)+'% and '+b+' pays '+(100-num(i.pct))+'% of this debt: '+d+'.';}
   return who(i.out)+' pays this debt, and '+other(i.out)+' isn\u2019t responsible for it: '+d+'.';}));
  var pay=[];
  if(!v('pay'))gap.push('Whether one of you pays the other a lump sum');
  else if(v('pay')==='N')pay.push('No lump sum is paid between '+a+' and '+b+'.');
  else{pay.push(who(v('pay'))+' pays '+other(v('pay'))+' '+(num(v('payamt'))?money(num(v('payamt'))):'an amount still to be decided')+by(v('payby'))+'.');if(!num(v('payamt')))gap.push('The lump sum amount');if(!v('payby'))gap.push('When the lump sum is paid');}
  if(!v('maint'))gap.push('Whether one of you pays the other ongoing support');
  else if(v('maint')==='N')pay.push('Neither person pays the other ongoing support (spousal maintenance).');
  else{pay.push(who(v('maint'))+' pays '+other(v('maint'))+' ongoing support'+(v('maintd')?': '+line(v('maintd')):', with the details still to be decided.'));if(!v('maintd'))gap.push('The amount and length of ongoing support');}
  add('Payments between you',pay);}
 if(K){var t=[];
  if(!v('live'))gap.push('Who the children live with');else t.push(v('live')==='AB'?'The children live with both '+a+' and '+b+', who share their time.':'The children live with '+who(v('live'))+'.');
  if(v('sched'))t.push('Routine'+(v('from')?', starting '+day(v('from')):'')+': '+line(v('sched')));else gap.push('The weekly or fortnightly routine');
  if(v('change'))t.push('Changeovers: '+line(v('change')));else gap.push('Changeovers');
  add('Where the children live',t);
  add('Holidays and special days',[['school','School holidays'],['xmas','Christmas or main celebrations'],['bday','Birthdays'],['mfday','Mother\u2019s Day and Father\u2019s Day']].map(function(x){if(!v(x[0])){gap.push(x[1]);return'';}return x[1]+': '+line(v(x[0]));}));
  var dd=[];if(!v('major'))gap.push('Who makes the big decisions');else dd.push(v('major')==='AB'?a+' and '+b+' make big decisions together, such as school and health.':who(v('major'))+' makes the big decisions, such as school and health.');
  if(v('calls'))dd.push('Calls and messages: '+line(v('calls')));if(v('travel'))dd.push('Travel: '+line(v('travel')));
  add('Decisions, calls and travel',dd);}
 if(v('extra'))add('Other things agreed',v('extra').split(/\n+/).filter(filled).map(line));
 v('open').split(/\n+/).filter(filled).forEach(function(x){gap.push(x.trim());});
 return{sec:sec,gap:gap};}
function sums(){if(!prop())return null;var r={a:0,b:0,sa:0,sb:0,n:0,out:0};
 function put(o,p,x){if(o==='A'){r.a+=x;r.n++;}else if(o==='B'){r.b+=x;r.n++;}else if(o==='S'&&filled(p)&&num(p)<=100){r.a+=x*num(p)/100;r.b+=x*(100-num(p))/100;r.n++;}else if(x)r.out++;}
 L('homes').forEach(function(i){put(i.out,i.pct,num(i.val)-num(i.owe));});L('assets').forEach(function(i){put(i.out,i.pct,num(i.val));});L('debts').forEach(function(i){put(i.out,i.pct,-num(i.val));});
 var p=num(v('payamt'));if(v('pay')==='A'){r.a-=p;r.b+=p;}if(v('pay')==='B'){r.b-=p;r.a+=p;}
 L('supers').forEach(function(i){var x=num(i.val),m=i.out==='S'?Math.min(num(i.amt),x):0;if(!i.out&&x){r.out++;return;}if(i.own==='A'){r.sa+=x-m;r.sb+=m;}else if(i.own==='B'){r.sb+=x-m;r.sa+=m;}});
 return(r.n||r.sa||r.sb)?r:null;}
function check(){var c=['Swap financial information, so you both have the full picture before you agree.','Each get independent legal advice.','Have this turned into proposed orders, using the court\u2019s template.','Complete the court\u2019s Application for Consent Orders.','File online through the Commonwealth Courts Portal. The filing fee is $@@FEE@@.'];
 if(L('supers').some(function(x){return x.out==='S';})&&prop())c.splice(3,0,'Give the super fund\u2019s trustee written notice at least 28 days before you file.');
 if(kids())c.splice(-1,0,'Complete the court\u2019s Notice of child abuse, family violence or risk. It\u2019s needed for all parenting orders.');
 if(late())c.unshift('Talk to a lawyer about the time limit first. You may need the court\u2019s permission to apply.');return c;}
function supers(){return prop()?L('supers').filter(function(x){return x.out==='S';}).length:0;}
function flags(){var f=[];if(late())f.push('possibly out of time');if(v('case')==='yes')f.push('existing case or orders');if(prop()&&L('assets').some(function(x){return x.kind==='Business or trust';}))f.push('business or trust');return f;}
function finish(){var d=draft(),m=sums(),h='',safe=v('free')!=='no',wa=v('state')==='WA',os=v('state')==='OS',need=v('need')||'both';
 var offer=safe&&!wa&&!os&&v('agreed')!=='no';
 if(!safe)h+=note(SAFE);
 if(offer)h+=lawyer(need,d);
 else h+=note('<strong>This isn\u2019t legally binding yet.</strong> It\u2019s a draft of what you\u2019ve agreed. It becomes binding when the court makes the orders. Please don\u2019t sign it.');
 if(safe&&!offer)h+='<div class="cb-law" style="margin:0 0 28px"><h2>'+(wa||os?'Get local legal advice next':'Settle the rest with a mediator')+'</h2><p>'+(wa?'Our fixed-price lawyer service doesn\u2019t cover Western Australia. Take this draft to a WA family lawyer.':os?'Because one of you lives overseas, talk to an Australian family lawyer before you rely on this draft.':'You don\u2019t need to have it all worked out. In a free 15-minute call, a mediator can tell you how to settle what\u2019s left and what it would cost.')+'</p>'+(wa||os?'':'<p style="margin:0"><a class="btn btn-primary" style="text-decoration:none" data-cb="mediation" href="@@BOOK@@">Book a Free 15 Min with a Mediator</a></p>')+'</div>';
 h+='<h3 id="cb-get" style="scroll-margin-top:96px">Your free draft</h3>'+(offer?'<p style="margin:0 0 14px;line-height:1.6">Keep a copy, but please don\u2019t sign it. It isn\u2019t binding until the court makes the orders.</p>':'')+'<div class="cb-dl"><button type="button" class="cb-b" id="cb-pdf">Download my free draft (PDF)</button><button type="button" class="cb-b" id="cb-copy">Copy as text</button></div><p class="cb-foot" id="cb-dlmsg" role="status"></p>';
 if(d.gap.length)h+='<h3>Still to settle ('+d.gap.length+')</h3><ul class="cb-cl" style="padding-left:22px;line-height:1.7;margin:0">'+d.gap.slice(0,8).map(function(g){return'<li>'+esc(g)+'</li>';}).join('')+(d.gap.length>8?'<li>and '+(d.gap.length-8)+' more, listed in your draft</li>':'')+'</ul>';
 h+='<h3>What your draft says</h3><div class="cb-doc" tabindex="0" role="region" aria-label="Your draft">'+d.sec.map(function(s){return'<h3>'+esc(s.h)+'</h3><ol>'+s.i.map(function(x){return'<li>'+esc(x)+'</li>';}).join('')+'</ol>';}).join('')+(m?'<h3>On these figures</h3>'+table(m):'')+'</div>';
 h+='<p style="margin:18px 0 0"><button type="button" class="cb-x" id="cb-clear">Clear everything and start again</button></p>';return h;}
function table(m){var t=m.a+m.b,p=function(x){return t>0&&m.a>=0&&m.b>=0?' ('+Math.round(x/t*100)+'%)':'';};
 return'<table class="cb-t"><thead><tr><th></th><th>'+esc(A())+'</th><th>'+esc(B())+'</th></tr></thead><tbody><tr><td>Property, less debts</td><td>'+money(m.a)+p(m.a)+'</td><td>'+money(m.b)+p(m.b)+'</td></tr>'+(m.sa||m.sb?'<tr><td>Super</td><td>'+money(m.sa)+'</td><td>'+money(m.sb)+'</td></tr>':'')+'</tbody></table><p class="cb-foot" style="margin:0">'+(m.out?'Items you haven\u2019t decided aren\u2019t counted. ':'')+'This only adds up your own figures. It doesn\u2019t tell you whether the split is fair.</p>';}
function lawyer(need,d){var n=supers(),base=CFG.prices[need],f=flags(),what={property:'property',parenting:'parenting',both:'property and parenting'}[need];
 return'<div class="cb-law" id="cb-law" style="margin:16px 0 30px"><h2>It isn\u2019t legally binding yet</h2><p>A family lawyer can turn your draft into orders the court can make binding.</p>'
 +'<p class="cb-price">'+money(base+n*CFG.sup)+'<small>fixed price for '+what+', including GST'+(n?' and '+n+' super split'+(n>1?'s':''):'')+'. The $@@FEE@@ court fee is extra.</small></p>'
 +'<button type="button" class="cb-b p" id="cb-open" aria-expanded="false" aria-controls="cb-form" style="width:100%">Have a lawyer prepare my orders</button><p style="text-align:center;margin:12px 0 18px;font-size:.93rem">No payment now. Or <a href="#cb-get">download your free draft</a>.</p>'
 +'<div class="cb-form" id="cb-form" style="margin:0 0 20px" hidden><p style="font-weight:700;margin:0 0 14px">Where can we reach you?</p><div class="cb-f"><label for="cb-name">Your name</label><input type="text" id="cb-name" autocomplete="name" maxlength="120"></div><div class="cb-f"><label for="cb-email">Email</label><input type="email" id="cb-email" autocomplete="email" maxlength="160"></div><div class="cb-f"><label for="cb-phone">Phone</label><input type="tel" id="cb-phone" autocomplete="tel" maxlength="30"></div><label class="cb-ck" style="margin:0 0 16px"><input type="checkbox" id="cb-ok"><span>You can contact me about this by phone and email. I agree to the <a href="/privacy-policy/" target="_blank" rel="noopener">privacy policy</a>.</span></label><button type="button" class="cb-b p" id="cb-send">Send my lawyer request</button><p class="cb-err" id="cb-smsg" role="status" hidden></p><p class="cb-foot">Your draft isn\u2019t sent to us. Download it and have it ready when we call. The lawyer acts for one of you, so the other person should get their own advice.</p></div>'
 +'<ul><li>Your draft turned into properly worded orders</li><li>Your court application prepared</li><li>Gaps and problems found before you sign</li></ul><p style="font-size:.93rem">'+(need==='parenting'?'':'Property orders are usually final. ')+'Unclear wording can be hard to enforce.</p>'
 +(f.length?'<p><strong style="color:#fff">We\u2019ll check first:</strong> you mentioned '+f.map(function(x){return{'possibly out of time':'you may be past the time limit','existing case or orders':'an existing case or orders','business or trust':'a business or trust'}[x];}).join(', ')+'. The lawyer will confirm whether the fixed price suits you.</p>':'')
 +(d.gap.length?'<p>Still have things to settle? The lawyer can start once you\u2019ve agreed. <a data-cb="mediation" href="@@BOOK@@">A mediator can help you get there</a>.</p>':'')
 +(need==='parenting'?'<p style="margin:18px 0 0">Don\u2019t need court orders? <a data-cb="plan_check" href="/parenting-plan-check/">A mediator can check a parenting plan from $295</a>. It isn\u2019t enforceable by a court.</p>':'')+'</div>';}

/* ── Files ── */
function loadPdf(){if(window.jspdf||document.getElementById('cb-js'))return;var s=document.createElement('script');s.id='cb-js';s.src='https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js';s.onerror=function(){s.remove();};document.head.appendChild(s);}
var WARN='DRAFT ONLY. This is not a court order, is not legally binding and is not legal advice. Please do not sign it. Your agreement becomes binding when the court makes the orders.';
function text(){var d=draft(),m=sums(),o=['CONSENT ORDERS TEMPLATE','Draft of what '+A()+' and '+B()+' have agreed','',WARN,''],n=1;
 d.sec.forEach(function(s){o.push(s.h.toUpperCase());s.i.forEach(function(x){o.push((n++)+'. '+x);});o.push('');});
 if(m){o.push('ON THESE FIGURES',A()+': '+money(m.a)+' property less debts, '+money(m.sa)+' super',B()+': '+money(m.b)+' property less debts, '+money(m.sb)+' super','');}
 if(d.gap.length){o.push('STILL TO SETTLE');d.gap.forEach(function(g){o.push('- '+g);});o.push('');}
 o.push('WHAT TO DO NEXT');check().forEach(function(c){o.push('- '+c);});o.push('','Made with the free builder at www.mediationsaustralia.com.au/@@SLUG@@/');return o.join('\n');}
function plain(s){return String(s).replace(/[\u2018\u2019]/g,"'").replace(/[\u201c\u201d]/g,'"').replace(/[\u2013\u2014]/g,'-').replace(/\u2026/g,'...').replace(/[^\x0a\x20-\x7e\u00a0-\u00ff]/g,'?');}
function pdf(){var D=new window.jspdf.jsPDF(),M=20,W=170,y=24,d=draft(),m=sums(),n=1;
 function room(h){if(y+h>274){D.addPage();y=22;}}
 function put(t,z,b,g,x,c){D.setFont('helvetica',b?'bold':'normal');D.setFontSize(z);D.setTextColor.apply(D,c||[30,30,40]);var l=D.splitTextToSize(plain(t),W-(x||0)),lh=z*.48;l.forEach(function(r){room(lh);D.text(r,M+(x||0),y);y+=lh;});y+=g==null?3:g;}
 function head(t){room(20);y+=4;put(t,13,1,2.5,0,[31,47,92]);}
 function item(k,t){D.setFont('helvetica','normal');D.setFontSize(10.5);room(6);D.setTextColor(30,30,40);D.text(k,M,y);put(t,10.5,0,2.2,9);}
 put('Consent orders template',21,1,2,0,[31,47,92]);put('Draft of what '+A()+' and '+B()+' have agreed',12,0,5);
 D.setFont('helvetica','bold');D.setFontSize(10);var w=D.splitTextToSize(plain(WARN),W-12);D.setFillColor(255,246,239);D.rect(M,y-2,W,w.length*4.8+7,'F');D.setFont('helvetica','bold');D.setTextColor(130,50,5);D.text(w,M+6,y+4);y+=w.length*4.8+11;
 d.sec.forEach(function(s){head(s.h);s.i.forEach(function(x){item((n++)+'.',x);});});
 if(m){head('On these figures');put(A()+': '+money(m.a)+' in property less debts'+(m.sa||m.sb?', and '+money(m.sa)+' in super':''),10.5,0,1.5);put(B()+': '+money(m.b)+' in property less debts'+(m.sa||m.sb?', and '+money(m.sb)+' in super':''),10.5,0,2);put((m.out?'Undecided items are not counted. ':'')+'This only adds up your own figures. It does not tell you whether the split is fair.',9,0,2,0,[90,90,105]);}
 if(d.gap.length){head('Still to settle');d.gap.forEach(function(g){item('-',g);});}
 head('What to do next');check().forEach(function(c,i){item((i+1)+'.',c);});
 if(v('free')==='no'){head('Support');put('For free, confidential support, call 1800RESPECT (1800 737 732). If you are in danger, call 000.',10.5);}
 else{head('Have a family lawyer make it official');put(v('state')==='WA'||v('state')==='OS'?'Take this draft to a family lawyer before either of you signs anything.':'Fixed prices from $'+CFG.prices.property.toLocaleString('en-AU')+' including GST, plus the court fee. Call Mediations Australia on @@PHONE@@ or visit www.mediationsaustralia.com.au/@@SLUG@@/. If you still have things to settle, a free 15-minute call with a mediator can help.',10.5);}
 var c=D.getNumberOfPages();for(var i=1;i<=c;i++){D.setPage(i);D.setFont('helvetica','normal');D.setFontSize(8);D.setTextColor(110,110,125);D.text('Draft only. Not a court order, not legally binding, not legal advice.',M,288);D.text('Page '+i+' of '+c,190,288,{align:'right'});}
 return D;}

/* ── Events ── */
function target(e){var p=e.getAttribute('data-p');if(!p)return null;if(p==='a-')return S.a;var m=/^(\w+)-(\d+)-$/.exec(p);return m?L(m[1])[+m[2]]:null;}
function onEdit(e){var x=e.target,o=target(x);if(!o)return;if(x.type==='radio'&&!x.checked)return;o[x.getAttribute('data-k')]=x.value;save();once('consent_builder_start');
 if(e.type==='change'){var id=x.id,s=Q()[cur];if(x.getAttribute('data-re')||x.getAttribute('data-k')==='rel'){render();var y=document.getElementById(id);if(y)y.focus({preventScroll:true});}else{var nn=document.getElementById('cb-notes');if(nn){var hh=notes(s.id);if(nn.innerHTML!==hh)nn.innerHTML=hh;}}}}
box.addEventListener('input',onEdit);box.addEventListener('change',onEdit);
box.addEventListener('click',function(e){var t=e.target.closest('button,a');if(!t)return;var k;
 if(t.getAttribute('data-cb'))track('consent_builder_offer',{offer:t.getAttribute('data-cb')});
 if(k=t.getAttribute('data-add')){L(k).push({});save();render();var q=document.getElementById(k+'-'+(L(k).length-1)+'-'+LISTS[k].f()[0].k);if(q)q.focus();}
 else if(k=t.getAttribute('data-rm')){k=k.split(':');L(k[0]).splice(+k[1],1);save();render();var ad=box.querySelector('[data-add="'+k[0]+'"]');if(ad)ad.focus();}
 else if(k=t.getAttribute('data-go')){if(k==='1'&&Q()[cur].id==='start'){var miss=!v('need')?['a-need','Please choose what you want to cover.']:!v('agreed')?['a-agreed','Please choose how much you\u2019ve agreed.']:!v('state')?['a-state','Please choose where you live.']:!v('free')?['a-free','Please answer the question about feeling safe.']:null;if(miss){var er=document.getElementById('cb-err');er.textContent=miss[1];er.hidden=false;document.getElementById(miss[0]).focus();return;}}
  if(k==='1')once('consent_builder_step',{step:Q()[cur].id});cur+=+k;render(true);}
 else if(t.id==='cb-pdf'){var msg=document.getElementById('cb-dlmsg');if(!window.jspdf){loadPdf();msg.textContent='Getting your file ready. Please tap again in a moment, or use \u201cCopy as text\u201d.';return;}pdf().save('consent-orders-template.pdf');msg.innerHTML='Downloaded. '+(document.getElementById('cb-law')?'It isn\u2019t binding until the court makes the orders. <a href="#cb-law">See what a lawyer would do next</a>.':'It isn\u2019t binding until the court makes the orders.');track('consent_builder_download',{format:'pdf'});}
 else if(t.id==='cb-copy'){var tx=text(),m2=document.getElementById('cb-dlmsg');(navigator.clipboard?navigator.clipboard.writeText(tx):Promise.reject()).then(function(){m2.textContent='Copied. Paste it into Word or an email.';track('consent_builder_download',{format:'text'});}).catch(function(){m2.textContent='Your browser blocked copying. Please download the PDF instead.';});}
 else if(t.id==='cb-clear'){if(t.getAttribute('data-sure')){S={a:{},l:{}};cur=0;try{sessionStorage.removeItem(KEY);}catch(x){}render(true);}else{t.setAttribute('data-sure','1');t.textContent='Are you sure? Tap again to delete your answers';}}
 else if(t.id==='cb-open'){t.setAttribute('aria-expanded','true');t.hidden=true;t.nextSibling.hidden=true;document.getElementById('cb-form').hidden=false;document.getElementById('cb-name').focus();track('consent_builder_offer',{offer:'lawyer'});}
 else if(t.id==='cb-send')send(t);});
function send(b){var g=function(i){return document.getElementById(i);},name=g('cb-name').value.trim(),em=g('cb-email'),ph=g('cb-phone').value.trim(),o=g('cb-smsg'),bad=!name?['cb-name','Please enter your name.']:!em.value.trim()||!em.checkValidity()?['cb-email','Please enter a valid email address.']:ph.replace(/\D/g,'').length<8?['cb-phone','Please enter your phone number.']:!g('cb-ok').checked?['cb-ok','Please tick the box so we can contact you.']:null;
 o.hidden=false;if(bad){o.textContent=bad[1];g(bad[0]).focus();return;}
 var need=v('need'),d=draft(),n=supers(),f=flags();sentId=sentId||(window.crypto&&crypto.randomUUID?crypto.randomUUID():undefined);b.disabled=true;o.textContent='Sending\u2026';
 fetch('/api/enquiry',{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify({form_variant:'quick',submission_id:sentId,name:name,email:em.value.trim(),phone:ph,safe_email:true,safe_phone:true,privacy_consent:true,state:v('state'),matter_category:{property:'family_property',parenting:'family_parenting',both:'family_combined'}[need],
  message:'CONSENT ORDERS LAWYER REQUEST from the online builder. Type: '+need+'. Quoted '+money(CFG.prices[need]+n*CFG.sup)+' inc GST'+(n?' ('+n+' super split)':'')+' plus court fee. Agreed: '+v('agreed')+'. Points still to settle: '+d.gap.length+'.'+(f.length?' Check first: '+f.join(', ')+'.':'')+' They have the draft; it was not sent.'})})
 .then(function(r){return r.json().catch(function(){return{};}).then(function(j){if(!r.ok)throw new Error(r.status===429||r.status===503?j.error:'');return j;});})
 .then(function(j){g('cb-form').innerHTML='<p style="font-weight:700;margin:0 0 8px" tabindex="-1" id="cb-sent">Thanks. We\u2019ve got your request.</p><p style="margin:0">'+(j.reference?'Your reference is '+esc(j.reference)+'. ':'')+'We\u2019ll be in touch to check it\u2019s right for you and connect you with the lawyer. Download your draft before you close this page.</p>';g('cb-sent').focus();try{sessionStorage.setItem('ma_thanks',JSON.stringify({ref:j.reference,kind:'orders',gaps:d.gap.length>0,sup:n>0,need:need}));}catch(x){}setTimeout(function(){window.location.href='/thank-you/';},500);if(!j.duplicate){track('consent_builder_lead',{need:need});track('generate_lead',{form_id:'consent_orders_builder'});}})
 .catch(function(e){b.disabled=false;o.textContent=(e&&e.message&&e.name==='Error'&&e.message)||'That didn\u2019t send. Please try again, or call us on @@PHONE@@.';});}
// Back from the thank-you page: open the finished draft, not step 1
if(location.hash==='#draft'&&v('need')){cur=Q().length-1;render(true);}else render();
})();
</script>"""
for k, val in {"@@CFG@@": json.dumps({"prices": PRICES, "sup": SUPER}), "@@BOOK@@": BOOK_URL, "@@FEE@@": str(COURT_FEE), "@@PHONE@@": PHONE, "@@SLUG@@": SLUG}.items():
    JS = JS.replace(k, val)
assert "@@" not in JS

app = {"@context": "https://schema.org", "@type": "WebApplication", "name": "Consent Orders Template Builder", "url": f"https://www.mediationsaustralia.com.au/{SLUG}/",
       "applicationCategory": "BusinessApplication", "operatingSystem": "Any", "description": DESC, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "AUD"}}
schemas = [org_schema(), breadcrumb_schema([("Home", ""), ("Consent orders template", SLUG)]), faq_schema(QA)]
schemas.append(json.dumps(app) if isinstance(schemas[0], str) and not schemas[0].lstrip().startswith("<") else f'<script type="application/ld+json">{json.dumps(app)}</script>' if isinstance(schemas[0], str) else app)

OUTLINE = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_orders_outline.html")).read()
d = head(TITLE, DESC, SLUG, extra_schema=schemas) + nav()
d += f"""{CSS}<main id="main">
{crumb_html([("Home",""),("Consent orders template",None)])}
<section class="phero"><div class="phero-blob"></div><div class="wrap">
<h1>Free consent orders template <em>for Australia</em></h1>
<p class="lede">Agreed on property, parenting or both? Answer a few questions and download a clear draft of what you&rsquo;ve agreed. Then have a family lawyer turn it into orders the court can make binding.</p>
<div class="phero-cta"><a href="#builder" class="btn btn-primary">Start my free template <span class="arr">&darr;</span></a><a href="{BOOK_URL}" class="btn btn-ghost">Haven&rsquo;t agreed yet? Book a free call</a></div></div></section>
<div class="wrap-narrow" style="padding-top:28px;padding-bottom:28px"><div class="answer"><p><strong>In short:</strong> A consent orders template helps you record what you&rsquo;ve agreed about property, parenting or both. Ours is free to build and download. It isn&rsquo;t legally binding until the Federal Circuit and Family Court makes the orders, so have a lawyer check it before you sign or file anything.</p></div></div>

<section style="background:var(--sand);padding:clamp(28px,5vw,60px) 0" aria-label="Consent orders template builder"><div class="wrap"><div class="cb" id="builder">
<div class="cb-bar" aria-hidden="true"><i id="cb-fill" style="width:8%"></i></div><p class="cb-step" id="cb-count" aria-live="polite"></p>
<div id="cb-body"><p>The builder needs JavaScript. You can use the <a href="#outline">fill-in outline</a> instead.</p></div>
<p class="cb-foot">Free, with no account. Your answers stay in this browser until you close the tab, and aren&rsquo;t sent to us. If you share this device, clear your answers when you finish.</p>
</div></div></section>

<section class="cb-more"><div class="wrap-narrow"><h2>What&rsquo;s in the consent orders template</h2>
<p>The builder covers everything below, and skips what you don&rsquo;t need. If you&rsquo;d rather use paper or Word, copy these tables and fill in the right-hand column. Write &ldquo;not applicable&rdquo; where something doesn&rsquo;t apply.</p>
<h3 id="outline">Property and parenting consent orders: what to write down</h3>
{OUTLINE}
<p>A vague line is hard to enforce. &ldquo;We&rsquo;ll share the holidays&rdquo; leaves room for an argument. &ldquo;The first half of each school holiday with Sam in even years&rdquo; doesn&rsquo;t. For more, see our <a href="/consent-orders-example/">consent orders examples</a>.</p></div></section>

<section class="cb-more"><div class="wrap-narrow"><h2>Is there an official consent orders template in Word?</h2>
<p>Yes. The Federal Circuit and Family Court of Australia has a free <a href="https://www.fcfcoa.gov.au/fl/forms/app-consent-orders-template" target="_blank" rel="noopener">proposed orders template in Word</a>. It&rsquo;s the document you type your orders into and file, along with the <a href="https://www.fcfcoa.gov.au/fl/forms" target="_blank" rel="noopener">Application for Consent Orders kit</a>.</p>
<p>The court&rsquo;s template sets the format. It doesn&rsquo;t ask you what you&rsquo;ve agreed or tell you what you&rsquo;ve missed. That&rsquo;s what our builder is for, so do ours first and the court&rsquo;s second.</p>
<h3>Which one do you need?</h3>
<table><thead><tr><th></th><th>Our template</th><th>The court&rsquo;s template</th></tr></thead><tbody>
<tr><td>What it&rsquo;s for</td><td>Working out and recording what you agree</td><td>Setting out the orders you want made</td></tr>
<tr><td>Language</td><td>Plain English</td><td>Precise wording that can be enforced</td></tr>
<tr><td>Can you file it?</td><td>No</td><td>Yes, with the application</td></tr>
<tr><td>Cost</td><td>Free</td><td>Free, plus the ${COURT_FEE} filing fee</td></tr></tbody></table></div></section>

<section class="cb-more"><div class="wrap-narrow"><h2>Can you do consent orders yourself?</h2>
<p>Yes. The court has a do-it-yourself kit, and you don&rsquo;t have to use a lawyer. It can suit couples with simple finances who have shared all their information and agree on everything.</p>
<p>Think carefully about doing it alone if you own a business or trust, you&rsquo;re splitting super, there&rsquo;s a big difference in what you each earn or own, or you&rsquo;re past the time limit. In any case, <a href="https://www.fcfcoa.gov.au/hdi/apply-consent-orders" target="_blank" rel="noopener">the court recommends independent legal advice</a> on what the orders will mean for you.</p>
<p>Only need to agree about the children? A <a href="/parenting-plan-template/">free parenting plan template</a> may be enough, though a court can&rsquo;t enforce it the way it can enforce orders.</p></div></section>

<section class="cb-more"><div class="wrap-narrow"><h2>How it becomes legally binding</h2>
<ol><li><strong>Build your draft.</strong> It records what you&rsquo;ve agreed and lists anything still to settle.</li>
<li><strong>Get legal advice.</strong> A lawyer turns it into proposed orders, and tells you about anything that could cause problems.</li>
<li><strong>Apply to the court.</strong> You both sign the proposed orders and the application is filed online. The filing fee is ${COURT_FEE}.</li>
<li><strong>The court decides.</strong> It checks that property orders are fair to both of you, and that parenting orders are in the children&rsquo;s best interests. Your agreement becomes binding when the orders are made.</li></ol>
<p>For the official steps, see the Federal Circuit and Family Court&rsquo;s guide on <a href="https://www.fcfcoa.gov.au/hdi/apply-consent-orders" target="_blank" rel="noopener">how to apply for consent orders</a> and its free <a href="https://www.fcfcoa.gov.au/fl/forms/app-consent-orders-template" target="_blank" rel="noopener">proposed orders template</a>. You can also read our <a href="/consent-orders-example/">consent orders examples</a>.</p></div></section>

<section class="cb-more"><div class="wrap-narrow"><h2>What the lawyer service costs</h2>
<ul><li><strong>Property:</strong> ${PRICES['property']:,} including GST</li><li><strong>Parenting:</strong> ${PRICES['parenting']:,} including GST</li><li><strong>Both together:</strong> ${PRICES['both']:,} including GST</li><li><strong>Splitting super:</strong> ${SUPER} for each fund</li><li><strong>Court filing fee:</strong> ${COURT_FEE} extra</li></ul>
<p>It suits couples who agree and live in Australia, outside Western Australia. The lawyer checks your situation and gives you their terms before you pay anything.</p>
<div class="cb-n"><strong>If you feel unsafe or pressured to agree, please don&rsquo;t use this together.</strong> For free, confidential support, call <a href="tel:1800737732">1800RESPECT (1800 737 732)</a>. In an emergency, call <a href="tel:000">000</a>.</div>
<p style="color:var(--ink-soft)">This page is general information, not legal advice. Questions? Call <a href="{PHONE_HREF}">{PHONE}</a>.</p></div></section>
{faq_html(QA, heading="Common questions about the template")}
</main>""" + page_end().replace("</body>", JS + "\n</body>", 1)
p = os.path.join(OUT, SLUG); os.makedirs(p, exist_ok=True)
open(os.path.join(p, "index.html"), "w").write(d)
print("Built /" + SLUG + "/")
