#!/usr/bin/env python3
"""
build/gen_enquiry.py

Generates /book-a-consultation/index.html.

Feature flag:
  ENQUIRY_FORM_V2=1  → guided multi-step form + quick enquiry component
  ENQUIRY_FORM_V2=0  → original Formspree form (fallback, preserves SLA-safe text)

Never run gen_booking.py — it is out of sync with the live page.

Usage (from repo root or build/):
  python3 build/gen_enquiry.py
  ENQUIRY_FORM_V2=1 python3 build/gen_enquiry.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from templates import head, nav, page_end, BOOK_URL, PHONE, PHONE_HREF, DOMAIN

OUT = os.environ.get("MED_SITE_OUT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V2  = os.environ.get("ENQUIRY_FORM_V2", "0").strip() == "1"

SLUG  = "book-a-consultation"
TITLE = "Book a Free 15-Minute Mediator Call | Mediations Australia"
DESC  = "Tell us about your dispute and we'll talk you through whether mediation can help. No obligation. In person or online across Australia."
CANON = f"https://{DOMAIN}/book-a-consultation/"

CONTACT_SLUG  = "contact-us"
CONTACT_TITLE = "Contact Mediations Australia | (02) 7227 7373"
CONTACT_DESC  = "Book a free 15-minute call with a mediator. Offices in Sydney, Melbourne, Brisbane and Perth, plus online mediation nationwide."
CONTACT_CANON = f"https://{DOMAIN}/contact-us/"

SCHEMA = """{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "LegalService",
      "@id": "https://mediationsaustralia.com.au/#organization",
      "name": "Mediations Australia",
      "description": "Nationally accredited mediators resolving family, business, workplace, property and estate disputes across Australia without court.",
      "url": "https://mediationsaustralia.com.au/",
      "telephone": "(02) 7227 7373",
      "areaServed": "AU",
      "priceRange": "Free 15-minute first call",
      "address": [
        {"@type":"PostalAddress","addressLocality":"Sydney","streetAddress":"Suite 523/41/464\\u2013480 Kent St, NSW 2000","addressCountry":"AU"},
        {"@type":"PostalAddress","addressLocality":"Melbourne","streetAddress":"Level 23, 727 Collins St, VIC 3008","addressCountry":"AU"},
        {"@type":"PostalAddress","addressLocality":"Brisbane","streetAddress":"Suite 507, 198 Adelaide St, QLD 4000","addressCountry":"AU"},
        {"@type":"PostalAddress","addressLocality":"Perth","streetAddress":"Level 25, 108 St Georges Tce, WA 6000","addressCountry":"AU"}
      ]
    },
    {
      "@type": "BreadcrumbList",
      "itemListElement": [
        {"@type":"ListItem","position":1,"name":"Home","item":"https://mediationsaustralia.com.au/"},
        {"@type":"ListItem","position":2,"name":"Book a Free 15 Min with a Mediator","item":"https://mediationsaustralia.com.au/book-a-consultation/"}
      ]
    }
  ]
}"""

CONTACT_SCHEMA = """{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "LegalService",
      "@id": "https://mediationsaustralia.com.au/#organization",
      "name": "Mediations Australia",
      "description": "Nationally accredited mediators resolving family, business, workplace, property and estate disputes across Australia without court.",
      "url": "https://mediationsaustralia.com.au/",
      "telephone": "(02) 7227 7373",
      "areaServed": "AU",
      "priceRange": "Free 15-minute first call",
      "address": [
        {"@type":"PostalAddress","addressLocality":"Sydney","streetAddress":"Suite 523/41/464\\u2013480 Kent St, NSW 2000","addressCountry":"AU"},
        {"@type":"PostalAddress","addressLocality":"Melbourne","streetAddress":"Level 23, 727 Collins St, VIC 3008","addressCountry":"AU"},
        {"@type":"PostalAddress","addressLocality":"Brisbane","streetAddress":"Suite 507, 198 Adelaide St, QLD 4000","addressCountry":"AU"},
        {"@type":"PostalAddress","addressLocality":"Perth","streetAddress":"Level 25, 108 St Georges Tce, WA 6000","addressCountry":"AU"}
      ]
    },
    {
      "@type": "BreadcrumbList",
      "itemListElement": [
        {"@type":"ListItem","position":1,"name":"Home","item":"https://mediationsaustralia.com.au/"},
        {"@type":"ListItem","position":2,"name":"Contact Us","item":"https://mediationsaustralia.com.au/contact-us/"}
      ]
    }
  ]
}"""

ASIDE_HTML = """<aside>
  <div style="background:var(--sage-deep);color:var(--cream);border-radius:var(--r);padding:30px">
    <h2 style="color:var(--cream);font-size:1.4rem;margin-bottom:14px">Prefer to talk now?</h2>
    <p style="color:rgba(251,248,242,.85);margin-bottom:20px;font-size:.98rem">Call us directly and speak with our team about your situation.</p>
    <a href="{phone_href}" class="btn btn-primary" style="justify-content:center;width:100%">Call {phone}</a>
    <div style="margin-top:26px;padding-top:22px;border-top:1px solid rgba(251,248,242,.18);display:flex;flex-direction:column;gap:14px;font-size:.95rem">
      <div style="display:flex;gap:10px"><svg width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M6 10.5l2.5 2.5L14 7" stroke="#8fb3ef" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>Fixed-fee, no surprises</div>
      <div style="display:flex;gap:10px"><svg width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M6 10.5l2.5 2.5L14 7" stroke="#8fb3ef" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>In person or online</div>
      <div style="display:flex;gap:10px"><svg width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M6 10.5l2.5 2.5L14 7" stroke="#8fb3ef" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>Nationally accredited mediators</div>
      <div style="display:flex;gap:10px"><svg width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M6 10.5l2.5 2.5L14 7" stroke="#8fb3ef" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>90% resolved without court</div>
    </div>
  </div>
</aside>""".format(phone_href=PHONE_HREF, phone=PHONE)


def fallback_form_html():
    """Original Formspree form — SLA text updated to not promise a specific timeframe."""
    return """<form id="bookform" action="https://formspree.io/f/xwvgjnve" method="POST" novalidate style="background:var(--cream);border:1px solid var(--line);border-radius:var(--r);padding:36px;display:flex;flex-direction:column;gap:16px">
  <input type="text" name="_gotcha" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px;opacity:0" aria-hidden="true">
  <input type="hidden" name="_subject" value="New consultation request — Mediations Australia">
  <div class="form-row"><label for="b-name">Name</label><input id="b-name" name="name" type="text" required autocomplete="name" placeholder="Your full name" style="width:100%;padding:13px 15px;border:1.5px solid var(--line);border-radius:10px;font-family:var(--sans);font-size:1rem;background:var(--sand)"></div>
  <div class="form-row"><label for="b-phone">Phone</label><input id="b-phone" name="phone" type="tel" required autocomplete="tel" placeholder="0400 000 000" style="width:100%;padding:13px 15px;border:1.5px solid var(--line);border-radius:10px;font-family:var(--sans);font-size:1rem;background:var(--sand)"></div>
  <div class="form-row"><label for="b-email">Email</label><input id="b-email" name="email" type="email" required autocomplete="email" placeholder="you@example.com" style="width:100%;padding:13px 15px;border:1.5px solid var(--line);border-radius:10px;font-family:var(--sans);font-size:1rem;background:var(--sand)"></div>
  <div class="form-row"><label for="b-matter">Type of Mediation</label><select id="b-matter" name="matter" required style="width:100%;padding:13px 15px;border:1.5px solid var(--line);border-radius:10px;font-family:var(--sans);font-size:1rem;background:var(--sand)"><option value="" disabled selected>Select&hellip;</option><option value="Property Settlement">Property Settlement</option><option value="Parenting">Parenting</option><option value="Property &amp; Parenting">Property &amp; Parenting</option><option value="Other Family Law">Other Family Law</option><option value="Workplace">Workplace</option><option value="Estate">Estate</option><option value="Something else">Something else</option></select></div>
  <div class="form-row"><label for="b-location">Your Location</label><input id="b-location" name="location" type="text" placeholder="e.g. Sydney, Melbourne, or Online" style="width:100%;padding:13px 15px;border:1.5px solid var(--line);border-radius:10px;font-family:var(--sans);font-size:1rem;background:var(--sand)"></div>
  <div class="form-row"><label for="b-message">Brief Explanation</label><textarea id="b-message" name="message" rows="4" placeholder="A few sentences about your situation&hellip;" style="width:100%;padding:13px 15px;border:1.5px solid var(--line);border-radius:10px;font-family:var(--sans);font-size:1rem;background:var(--sand);resize:vertical"></textarea></div>
  <button type="submit" class="btn btn-primary" style="justify-content:center;font-size:1.05rem;padding:15px 20px">Book a Free 15 Min with a Mediator <span class="arr">&rarr;</span></button>
  <p id="formnote" role="status" aria-live="polite" style="font-size:.88rem;color:var(--ink-soft);margin:0">We'll be in touch as soon as we can. Your details are kept private and confidential.</p>
</form>
<script>
const f=document.getElementById('bookform');
if(f){{f.addEventListener('submit',async function(e){{
  e.preventDefault();
  const note=document.getElementById('formnote');
  const btn=f.querySelector('button[type=submit]');
  const req=['b-name','b-email','b-phone'];let ok=true;
  req.forEach(id=>{{const el=document.getElementById(id);
    if(!el||!el.value.trim()){{if(el)el.style.borderColor='var(--terra)';ok=false;}}
    else{{el.style.borderColor='var(--line)';}}}});
  if(!ok){{note.textContent='Please complete the required fields so we can get back to you.';note.style.color='var(--terra-deep)';return;}}
  if(f.querySelector('[name=_gotcha]').value){{
    note.textContent='Thank you — your request has been received.';
    note.style.color='var(--sage-deep)';btn.textContent='Request sent ✓';btn.disabled=true;return;
  }}
  btn.disabled=true;btn.textContent='Sending…';
  note.textContent='Sending your request…';note.style.color='var(--ink-soft)';
  try{{
    const res=await fetch(f.action,{{method:'POST',body:new FormData(f),headers:{{Accept:'application/json'}}}});
    if(res.ok){{window.location.href='/thank-you/';}}
    else{{
      const data=await res.json().catch(()=>({{}}));
      const msg=(data.errors&&data.errors.map(x=>x.message).join(', '))||'Sorry, something went wrong. Please try again, or call us on {phone}.';
      note.textContent=msg;note.style.color='var(--terra-deep)';btn.disabled=false;btn.textContent='Book a Free 15 Min with a Mediator';
    }}
  }}catch(err){{
    note.textContent='Network error — please try again, or call us on {phone}.';
    note.style.color='var(--terra-deep)';btn.disabled=false;btn.textContent='Book a Free 15 Min with a Mediator';
  }}
}})}}</script>""".format(phone=PHONE)


def guided_form_html():
    """Guided three-step enquiry form (ENQUIRY_FORM_V2=1).
    Fees, timing and attendance are asked on the first call, not here."""
    return """<style>[hidden]{display:none!important}#enq-nav .btn{width:auto!important;min-width:0}#enq-nav #enq-back{white-space:nowrap}
#enq-app .ef{display:block;font-size:.95rem;font-weight:600;color:var(--ink);margin:0 0 6px}
#enq-app .eh{font-weight:400;color:var(--ink-soft);font-size:.85rem}
#enq-app .ei{width:100%;box-sizing:border-box;padding:13px 14px;border:1.5px solid var(--line);border-radius:9px;font-family:var(--sans);font-size:16px;line-height:1.35;background:#fff;color:var(--ink)}
#enq-app .ei:focus-visible,#enq-app .ec:focus-within{outline:3px solid rgba(41,75,142,.35);outline-offset:1px}
#enq-app .ei[aria-invalid=true]{border-color:var(--terra-deep)}
#enq-app .eg{border:0;padding:0;margin:0 0 18px;min-width:0}
#enq-app .eg legend{padding:0}
#enq-app .er{display:flex;gap:8px;flex-wrap:wrap}
#enq-app .ec{display:flex;align-items:center;gap:9px;min-height:44px;box-sizing:border-box;padding:9px 14px;border:1.5px solid var(--line);border-radius:9px;background:#fff;font-size:.95rem;cursor:pointer}
#enq-app .ec:has(input:checked){border-color:var(--sage-deep);background:#f0f5ff}
#enq-app .ec input,#enq-app .ek input{width:18px;height:18px;flex-shrink:0;margin:0}
#enq-app .ek{display:flex;gap:10px;align-items:flex-start;font-size:.9rem;cursor:pointer}
#enq-app .el{background:none;border:0;padding:8px 0;font-family:var(--sans);font-size:.9rem;color:var(--sage-deep);text-decoration:underline;cursor:pointer}
#enq-title{font-size:1.3rem;margin:0 0 16px;outline:none}</style>
<div id="enq-app" style="background:var(--cream);border:1px solid var(--line);border-radius:var(--r);padding:clamp(24px,3vw,36px)">

  <!-- Law firm referral form (opened from the link on step 1) -->
  <div id="enq-lawfirm" style="display:none;border:1px solid var(--line);border-radius:12px;padding:20px 22px;margin-bottom:20px;background:var(--sand)">
    <p style="font-size:.85rem;font-weight:600;color:var(--sage-deep);margin:0 0 12px;text-transform:uppercase;letter-spacing:.04em">Law firm referral</p>
    <div id="enq-lf-form" style="display:flex;flex-direction:column;gap:12px">
      <input id="lf-name" type="text" placeholder="Your name *" autocomplete="name" required style="width:100%;padding:12px 14px;border:1.5px solid var(--line);border-radius:9px;font-family:var(--sans);font-size:.95rem;background:#fff">
      <input id="lf-firm" type="text" placeholder="Your law firm *" autocomplete="organization" required style="width:100%;padding:12px 14px;border:1.5px solid var(--line);border-radius:9px;font-family:var(--sans);font-size:.95rem;background:#fff">
      <input id="lf-email" type="email" placeholder="Email address *" autocomplete="email" required style="width:100%;padding:12px 14px;border:1.5px solid var(--line);border-radius:9px;font-family:var(--sans);font-size:.95rem;background:#fff">
      <input id="lf-phone" type="tel" placeholder="Phone number *" autocomplete="tel" required style="width:100%;padding:12px 14px;border:1.5px solid var(--line);border-radius:9px;font-family:var(--sans);font-size:.95rem;background:#fff">
      <textarea id="lf-msg" rows="3" placeholder="Brief explanation of the matter (optional)" style="width:100%;padding:12px 14px;border:1.5px solid var(--line);border-radius:9px;font-family:var(--sans);font-size:.95rem;background:#fff;resize:vertical"></textarea>
      <label style="display:flex;gap:8px;align-items:flex-start;font-size:.82rem;color:var(--ink-soft);cursor:pointer">
        <input id="lf-consent" type="checkbox" style="margin-top:2px;flex-shrink:0">
        I agree to the <a href="/privacy-policy/" target="_blank" style="color:var(--sage-deep)">privacy policy</a>
      </label>
      <input type="text" id="lf-hp" style="position:absolute;left:-9999px;opacity:0" tabindex="-1" autocomplete="off" aria-hidden="true">
      <p id="lf-note" role="status" aria-live="polite" style="font-size:.82rem;color:var(--ink-soft);margin:0;display:none"></p>
      <button id="lf-submit" class="btn btn-primary" style="justify-content:center;font-size:.95rem">Submit referral <span class="arr">&rarr;</span></button>
    </div>
    <button type="button" id="lf-back" class="el">&larr; I&rsquo;m not a law firm</button>
    <div id="lf-confirm" style="display:none;text-align:center;padding:12px 0">
      <p style="color:var(--sage-deep);font-weight:600;margin:0 0 4px">Referral received</p>
      <p id="lf-ref" style="font-size:.82rem;color:var(--ink-soft);margin:0"></p>
    </div>
  </div>

  <!-- Guided three-step form -->
  <div id="enq-guided">
    <div id="enq-prog-wrap" style="margin-bottom:18px">
      <div aria-hidden="true" style="height:5px;background:var(--line);border-radius:3px">
        <div id="enq-prog" style="height:100%;background:var(--sage);border-radius:3px;transition:width .3s ease;width:33%"></div>
      </div>
      <p id="enq-step-label" style="font-size:.85rem;color:var(--ink-soft);margin:8px 0 0"></p>
    </div>
    <h2 id="enq-title" tabindex="-1"></h2>

    <div id="enq-steps"></div>

    <div id="enq-nav" style="display:flex;gap:10px;margin-top:18px">
      <button type="button" id="enq-back" class="btn" style="background:none;border:1px solid var(--line);color:var(--ink);flex:0 0 auto;padding:11px 18px" hidden>&larr; Back</button>
      <button type="button" id="enq-next" class="btn btn-primary" style="flex:1;justify-content:center" hidden>Next &rarr;</button>
      <button type="button" id="enq-submit" class="btn btn-primary" style="flex:1;justify-content:center" hidden>Request my free call</button>
    </div>
    <div id="enq-error" role="alert" style="display:none;color:var(--terra-deep);font-size:.95rem;font-weight:600;margin-top:12px"></div>

    <button type="button" id="enq-lf-open" class="el" style="margin-top:12px">Law firm? Refer a client here</button>
  </div>

  <!-- Confirmation screen -->
  <div id="enq-success" style="display:none;text-align:center;padding:20px 10px">
    <div style="font-size:2.5rem;margin-bottom:12px">&#10003;</div>
    <h2 id="enq-success-h" tabindex="-1" style="font-size:1.3rem;margin-bottom:8px;outline:none">Enquiry received</h2>
    <p id="enq-success-ref" style="font-size:.85rem;color:var(--ink-soft);margin-bottom:14px"></p>
    <p style="font-size:.95rem;margin-bottom:20px">We&rsquo;ll be in touch to arrange your free 15-minute call with a mediator.</p>
    <a href="/" class="btn btn-primary" style="justify-content:center">Return home</a>
  </div>
</div>

<script>
(function(){
'use strict';

// ── State ────────────────────────────────────────────────────────────────────
var _state = {
  form_variant: 'guided',
  submission_id: null,
  step: 0,
  answers: {},
  branch_answers: {}
};

// ── Category pre-fill from homepage quiz (sessionStorage, cleared after read) ─
var _prefill = null;
try {
  var raw = sessionStorage.getItem('ma_quiz_category');
  if (raw) { _prefill = raw; sessionStorage.removeItem('ma_quiz_category'); }
} catch(e) {}

var CAT_MAP = {
  property:'family_property', parenting:'family_parenting', both:'family_combined',
  workplace:'workplace_employment', business:'commercial_business',
  estate:'estate_inheritance', other:'other_unsure'
};

// ── Options ───────────────────────────────────────────────────────────────────
var CATS = [
  ['family_parenting','Parenting arrangements or children'],
  ['family_property','Property or financial settlement'],
  ['family_combined','Both parenting and property'],
  ['workplace_employment','Workplace or employment'],
  ['commercial_business','Business or commercial dispute'],
  ['estate_inheritance','Estate or inheritance'],
  ['elder_family','Elder care or family decision-making'],
  ['neighbour_property','Neighbour, boundary or strata'],
  ['construction_real_estate','Construction or real estate'],
  ['other_unsure','Not sure / something else']
];
var STAGES = [
  ['exploring','Just exploring options'],
  ['discussing','Trying to discuss but stuck'],
  ['ready_to_arrange','Ready to arrange mediation'],
  ['lawyers_involved','Lawyers are involved'],
  ['proceedings_started','Court proceedings have started'],
  ['court_date','There is a court date'],
  ['agreement_needs_formalisation','We have an agreement that needs formalising'],
  ['unsure','Not sure']
];
var OTHER = [
  ['agreed','Yes, and they are willing'],
  ['open_to_discussion','Yes, and they seem open'],
  ['not_asked','I haven’t raised it yet'],
  ['declined','They have said no'],
  ['unsure','Not sure'],
  ['not_applicable','Not applicable'],
  ['prefer_not_to_say','Prefer not to say']
];
var AU = [['NSW','NSW'],['VIC','VIC'],['QLD','QLD'],['WA','WA'],['SA','SA'],['TAS','TAS'],['ACT','ACT'],['NT','NT'],['OUTSIDE_AU','Outside Australia'],['UNSURE','Not sure']];
var TIMES = [['morning','Morning'],['afternoon','Afternoon'],['evening','Evening'],['flexible','Any time']];
var FAMILY = ['family_parenting','family_property','family_combined'];

// ── Step definitions. Nothing re-renders while someone is typing. ─────────────
var STEPS = [
  {
    id:'matter', title:'What do you need help with?',
    render: function() {
      return _select('enq-category','What is it about?',CATS,_state.answers.matter_category)
           + _select('enq-stage','Where are things at?',STAGES,_state.answers.stage)
           + _select('enq-other','Does the other person know you want to mediate?',OTHER,_state.answers.party_b_status);
    },
    save: function() {
      _state.answers.matter_category = _val('enq-category') || null;
      _state.answers.stage = _val('enq-stage') || null;
      _state.answers.party_b_status = _val('enq-other') || null;
    },
    check: function() {
      var a = _state.answers;
      if (!a.matter_category) return ['enq-category','Please choose what it is about.'];
      if (!a.stage)           return ['enq-stage','Please choose where things are at.'];
      if (!a.party_b_status)  return ['enq-other','Please tell us if the other person knows. “Not sure” is fine.'];
      return null;
    }
  },
  {
    id:'contact', title:'Your details',
    render: function() {
      var a = _state.answers;
      return _input('enq-name','Your name','text','name',a.name)
           + _input('enq-phone','Phone','tel','tel',a.phone)
           + _input('enq-email','Email','email','email',a.email)
           + _select('enq-state','Your state or territory',AU,a.state)
           + '<fieldset class="eg" style="margin-bottom:0"><legend class="ef" style="margin-bottom:8px">Is there anything about safety, pressure or an urgent legal deadline that a mediator should know before we contact you?</legend><div class="er">'
           + _radio('enq-safety','no','No',a.safety_flag) + _radio('enq-safety','yes','Yes',a.safety_flag)
           + '</div></fieldset>'
           + '<div id="enq-safety-notice" role="status"' + (a.safety_flag==='yes'?'':' hidden') + ' style="background:#fff3cd;border:1px solid #ffc107;border-radius:8px;padding:12px 14px;margin-top:12px;font-size:.9rem">'
           + '<strong>If you are in immediate danger in Australia, call <a href="tel:000">000</a>.</strong><br>For family violence support, call <strong>1800RESPECT on <a href="tel:1800737732">1800 737 732</a></strong>.<br>You don’t need to give details here. We will contact you carefully and in confidence.'
           + '<fieldset class="eg" style="margin:14px 0 0"><legend class="ef">How should we contact you? <span class="eh">Tick all that are safe</span></legend><div class="er">'
           + _check('enq-ok-phone','Phone call',a.safe_phone) + _check('enq-ok-vm','Voicemail',a.safe_voicemail) + _check('enq-ok-email','Email',a.safe_email)
           + '</div></fieldset></div>';
    },
    bind: function() {
      document.querySelectorAll('input[name="enq-safety"]').forEach(function(x) {
        x.addEventListener('change', function() { document.getElementById('enq-safety-notice').hidden = (x.value !== 'yes'); });
      });
    },
    save: function() {
      var a = _state.answers, sf = document.querySelector('input[name="enq-safety"]:checked');
      a.name = _val('enq-name') || null; a.phone = _val('enq-phone') || null; a.email = _val('enq-email') || null;
      a.state = _val('enq-state') || null;
      a.safety_flag = sf ? sf.value : null;
      // Contact methods are only asked when someone answers Yes to the safety question
      var ask = a.safety_flag === 'yes';
      a.safe_phone = ask ? _on('enq-ok-phone') : null;
      a.safe_voicemail = ask ? _on('enq-ok-vm') : null;
      a.safe_email = ask ? _on('enq-ok-email') : null;
    },
    check: function() {
      var a = _state.answers;
      if (!a.name) return ['enq-name','Please enter your name.'];
      var ask = a.safety_flag === 'yes';
      if (!a.phone && (!ask || a.safe_phone)) return ['enq-phone','Please enter your phone number.'];
      if (a.phone && a.phone.replace(/[^0-9]/g,'').length < 8) return ['enq-phone','That phone number looks too short. Please check it.'];
      if (!a.email && (!ask || a.safe_email)) return ['enq-email','Please enter your email address.'];
      if (a.email && !/^[^@ ]+@[^@ ]+[.][^@ ]+$/.test(a.email)) return ['enq-email','That email address doesn’t look right. Please check it.'];
      if (!a.state) return ['enq-state','Please choose your state or territory.'];
      if (!a.safety_flag) return ['enq-safety-no','Please answer yes or no to the last question.'];
      if (ask && !a.safe_phone && !a.safe_email) return ['enq-ok-phone','Please tick phone call or email, so we have a safe way to reach you. If neither is safe, call us on (02) 7227 7373 when you can.'];
      return null;
    }
  },
  {
    id:'finish', title:'Anything else before we call?',
    render: function() {
      var a = _state.answers;
      return '<div style="margin-bottom:18px"><label class="ef" for="enq-msg">Tell us a little more <span class="eh">(optional)</span></label>'
           + '<textarea class="ei" id="enq-msg" rows="3" maxlength="500" placeholder="A few words about your situation" style="resize:vertical">' + esc(a.message) + '</textarea></div>'
           + '<fieldset class="eg"><legend class="ef" style="margin-bottom:8px">Best time to reach you <span class="eh">(optional)</span></legend><div class="er">'
           + TIMES.map(function(t){ return _radio('enq-time',t[0],t[1],a.preferred_contact_time); }).join('') + '</div></fieldset>'
           + (FAMILY.indexOf(a.matter_category) > -1 ? '<p style="font-size:.9rem;color:var(--ink-soft);margin:0 0 18px">Worried about cost? Mention it here or on the call. You can also read about <a href="/access-mediation/" target="_blank" rel="noopener" style="color:var(--sage-deep)">reduced-fee Access Mediation</a>.</p>' : '')
           + '<label class="ek"><input id="enq-consent" type="checkbox"' + (a.agreed?' checked':'') + '><span>I agree to the <a href="/privacy-policy/" target="_blank" rel="noopener" style="color:var(--sage-deep)">privacy policy</a>, and what I’ve told you is accurate to the best of my knowledge.</span></label>';
    },
    save: function() {
      var a = _state.answers, t = document.querySelector('input[name="enq-time"]:checked');
      a.message = _val('enq-msg').slice(0,500) || null;
      a.preferred_contact_time = t ? t.value : null;
      a.agreed = _on('enq-consent');
    },
    check: function() { return _state.answers.agreed ? null : ['enq-consent','Please tick the box to agree before you send this.']; }
  }
];

// ── HTML helpers ──────────────────────────────────────────────────────────────
function esc(s) {
  return String(s||'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
}
function _val(id) { var e = document.getElementById(id); return e ? (e.value||'').trim() : ''; }
function _on(id)  { var e = document.getElementById(id); return !!(e && e.checked); }
function _select(id, label, opts, cur) {
  return '<div style="margin-bottom:18px"><label class="ef" for="'+id+'">'+esc(label)+'</label><select class="ei" id="'+id+'"><option value="">Choose one&hellip;</option>'
    + opts.map(function(o){ return '<option value="'+o[0]+'"'+(o[0]===cur?' selected':'')+'>'+esc(o[1])+'</option>'; }).join('') + '</select></div>';
}
function _input(id, label, type, ac, cur) {
  return '<div style="margin-bottom:18px"><label class="ef" for="'+id+'">'+esc(label)+'</label><input class="ei" id="'+id+'" type="'+type+'" autocomplete="'+ac+'" maxlength="160" value="'+esc(cur)+'"></div>';
}
function _check(id, label, cur) { return '<label class="ec"><input type="checkbox" id="'+id+'"'+(cur?' checked':'')+'>'+esc(label)+'</label>'; }
function _radio(name, val, label, cur) { return '<label class="ec"><input type="radio" name="'+name+'" id="'+name+'-'+val+'" value="'+val+'"'+(val===cur?' checked':'')+'>'+esc(label)+'</label>'; }

// ── Step rendering ────────────────────────────────────────────────────────────
function _track(name, extra) {
  try { if (typeof gtag !== 'undefined') { extra = extra || {}; extra.form_variant = 'guided'; extra.form_version = 'three_step'; gtag('event', name, extra); } } catch(e) {}
}
function _renderStep(idx, moved) {
  var step = STEPS[idx], last = idx === STEPS.length - 1;
  document.getElementById('enq-steps').innerHTML = step.render();
  if (step.bind) step.bind();
  document.getElementById('enq-title').textContent = step.title;
  document.getElementById('enq-step-label').textContent = 'Step ' + (idx+1) + ' of ' + STEPS.length;
  document.getElementById('enq-prog').style.width = Math.round((idx+1) / STEPS.length * 100) + '%';
  document.getElementById('enq-back').hidden   = idx === 0;
  document.getElementById('enq-next').hidden   = last;
  document.getElementById('enq-submit').hidden = !last;
  document.getElementById('enq-lf-open').hidden = idx !== 0;
  _clearError();
  _state.step = idx;
  if (moved) _toTop('enq-title');
}
function _toTop(focusId) {
  var y = document.getElementById('enq-app').getBoundingClientRect().top + window.pageYOffset - 90;
  document.getElementById(focusId).focus({preventScroll:true});
  window.scrollTo({top: Math.max(0, y), behavior: 'instant'});
}
function _showError(msg, id) {
  var el = document.getElementById('enq-error'), f = id && document.getElementById(id);
  el.textContent = msg; el.style.display = 'block';
  if (f) { f.setAttribute('aria-invalid','true'); f.setAttribute('aria-describedby','enq-error'); f.focus(); }
}
function _clearError() {
  var el = document.getElementById('enq-error');
  el.textContent = ''; el.style.display = 'none';
  document.querySelectorAll('#enq-steps [aria-invalid]').forEach(function(x){ x.removeAttribute('aria-invalid'); x.removeAttribute('aria-describedby'); });
}
function _passes() {
  _clearError();
  var step = STEPS[_state.step]; step.save();
  var bad = step.check();
  if (bad) { _showError(bad[1], bad[0]); return false; }
  return true;
}

// ── Navigation ────────────────────────────────────────────────────────────────
document.getElementById('enq-next').addEventListener('click', function() {
  if (!_passes()) return;
  _track('step_completed', {step_index:_state.step});
  _renderStep(_state.step + 1, true);
});
document.getElementById('enq-back').addEventListener('click', function() {
  STEPS[_state.step].save();
  if (_state.step > 0) _renderStep(_state.step - 1, true);
});
document.getElementById('enq-submit').addEventListener('click', function() { if (_passes()) _submitGuided(); });

// "Started" = the first answer someone gives, not a page view
document.getElementById('enq-steps').addEventListener('change', function() {
  if (_state.started) return;
  _state.started = true; _track('enquiry_started');
});

// ── Submission (guided) ───────────────────────────────────────────────────────
function _submitGuided() {
  var btn = document.getElementById('enq-submit');
  btn.disabled = true; btn.textContent = 'Sending…';

  var a = _state.answers;
  var payload = {
    form_variant:    'guided',
    submission_id:   _state.submission_id,
    matter_category: a.matter_category,
    stage:           a.stage,
    party_b_status:  a.party_b_status,
    state:           a.state,
    safety_flag:     a.safety_flag,
    safe_email:      a.safety_flag === 'yes' ? !!a.safe_email : !!a.email,
    safe_phone:      a.safety_flag === 'yes' ? !!a.safe_phone : !!a.phone,
    safe_voicemail:  a.safety_flag === 'yes' ? !!a.safe_voicemail : null, // null = not asked
    preferred_contact_time: a.preferred_contact_time || null,
    name:            a.name,
    email:           a.email || null,
    phone:           a.phone || null,
    message:         a.message || null,
    privacy_consent: true,
    accuracy_declaration: true,
    branch_answers:  _state.branch_answers,
    attribution_landing:  _safePath(window.performance?.navigation?.type === 0 ? document.referrer : ''),
    attribution_referrer: _safeTrunc(document.referrer, 300),
    attribution_utm_source:   _urlParam('utm_source'),
    attribution_utm_medium:   _urlParam('utm_medium'),
    attribution_utm_campaign: _urlParam('utm_campaign'),
    _hp: ''
  };

  fetch('/api/enquiry', {
    method:'POST',
    headers:{'Content-Type':'application/json'},
    body: JSON.stringify(payload)
  })
  .then(function(r){ return r.json(); })
  .then(function(d) {
    if (d.ok) {
      _showSuccess(d.reference, d.operational_queue);
      _thanks(d.reference, 'booking');
      if (!d.duplicate && !_state.lead_sent) { _state.lead_sent = true; try { if(typeof gtag!=='undefined') { gtag('event','enquiry_submitted',{form_variant:'guided',form_version:'three_step',operational_queue:d.operational_queue}); gtag('event','generate_lead',{service_category:a.matter_category,form_id:'enquiry_guided',page_path:location.pathname}); } } catch(e){} }
    } else {
      btn.disabled = false; btn.textContent = 'Request my free call';
      _showError(d.error || 'Something went wrong. Please try again or call us on (02) 7227 7373.');
    }
  })
  .catch(function() {
    btn.disabled = false; btn.textContent = 'Request my free call';
    _showError('Network error. Please try again or call us on (02) 7227 7373.');
  });
}

// ── Law firm referral: opened from the link on step 1 ─────────────────────────
function _lawFirm(open) {
  document.getElementById('enq-guided').style.display = open ? 'none' : 'block';
  document.getElementById('enq-lawfirm').style.display = open ? 'block' : 'none';
  _toTop(open ? 'lf-name' : 'enq-title');
}
document.getElementById('enq-lf-open').addEventListener('click', function() { STEPS[_state.step].save(); _lawFirm(true); });
document.getElementById('lf-back').addEventListener('click', function() { _lawFirm(false); });

// ── Submission (law firm referral) ────────────────────────────────────────────
document.getElementById('lf-submit').addEventListener('click', function() {
  var name    = (document.getElementById('lf-name')?.value||'').trim();
  var firm    = (document.getElementById('lf-firm')?.value||'').trim();
  var email   = (document.getElementById('lf-email')?.value||'').trim();
  var phone   = (document.getElementById('lf-phone')?.value||'').trim();
  var msg     = (document.getElementById('lf-msg')?.value||'').trim().slice(0,500);
  var consent = document.getElementById('lf-consent')?.checked;
  var hp      = document.getElementById('lf-hp')?.value||'';
  var note    = document.getElementById('lf-note');
  var btn     = document.getElementById('lf-submit');

  if (hp) {
    document.getElementById('lf-confirm').style.display='block';
    document.getElementById('lf-ref').textContent='Reference: MA-ENQ-BLOCKED';
    document.getElementById('enq-lf-form').style.display='none';
    return;
  }
  if (!name)    { note.textContent='Please enter your name.'; note.style.display='block'; return; }
  if (!firm)    { note.textContent='Please enter your law firm name.'; note.style.display='block'; return; }
  if (!email)   { note.textContent='Please enter your email address.'; note.style.display='block'; return; }
  if (!phone)   { note.textContent='Please enter your phone number.'; note.style.display='block'; return; }
  if (!consent) { note.textContent='Please confirm you agree to the privacy policy.'; note.style.display='block'; return; }

  btn.disabled = true; btn.textContent = 'Sending…'; note.style.display='none';

  fetch('/api/enquiry', {
    method:'POST',
    headers:{'Content-Type':'application/json'},
    body: JSON.stringify({
      form_variant:'law_firm_referral',
      name:         name,
      law_firm:     firm,
      email:        email,
      phone:        phone,
      message:      'Law firm: ' + firm + (msg ? '. ' + msg : ''),
      safe_email:   true,
      safe_phone:   true,
      privacy_consent: true,
      _hp: ''
    })
  })
  .then(function(r){ return r.json(); })
  .then(function(d) {
    if (d.ok) {
      document.getElementById('lf-confirm').style.display='block';
      document.getElementById('lf-ref').textContent='Reference: '+d.reference;
      document.getElementById('enq-lf-form').style.display='none';
      _thanks(d.reference, 'referral');
      if (!d.duplicate) { try { if(typeof gtag!=='undefined') { gtag('event','law_firm_referral_submitted'); gtag('event','generate_lead',{service_category:'law_firm_referral',form_id:'enquiry_law_firm',page_path:location.pathname}); } } catch(e){} }
    } else {
      btn.disabled = false; btn.textContent = 'Submit referral →';
      note.textContent = d.error || 'Something went wrong. Please try again.'; note.style.display='block';
    }
  })
  .catch(function() {
    btn.disabled=false; btn.textContent='Submit referral →';
    note.textContent='Network error. Please try again or call us.'; note.style.display='block';
  });
});

// ── Success screen ────────────────────────────────────────────────────────────
function _thanks(ref, kind) {
  // The thank-you page reads this once, then deletes it. No personal details are stored.
  try { sessionStorage.setItem('ma_thanks', JSON.stringify({ref:ref, kind:kind, cat:kind==='booking' ? _state.answers.matter_category : null, other:kind==='booking' ? _state.answers.party_b_status : null, formal:kind==='booking' && _state.answers.stage==='agreement_needs_formalisation', care:kind==='booking' && _state.answers.safety_flag==='yes'})); } catch(e) {}
  setTimeout(function() { window.location.href = '/thank-you/'; }, 400);
}
function _showSuccess(ref, queue) {
  document.getElementById('enq-app').querySelectorAll('#enq-lawfirm,#enq-guided').forEach(function(el){el.style.display='none';});
  var s = document.getElementById('enq-success');
  s.style.display = 'block';
  document.getElementById('enq-success-ref').textContent = 'Reference: ' + ref;
  _toTop('enq-success-h');
}

// ── Utility ───────────────────────────────────────────────────────────────────
function _urlParam(name) {
  try { return new URLSearchParams(window.location.search).get(name); } catch(e){ return null; }
}
function _safeTrunc(s, n) { return (typeof s==='string') ? s.slice(0,n) : null; }
function _safePath(s)      { return _safeTrunc(s, 200); }

// ── Init ──────────────────────────────────────────────────────────────────────
// Generate a stable submission_id for idempotency
try { _state.submission_id = crypto.randomUUID(); } catch(e){ _state.submission_id = null; }

// Pre-populate category from homepage quiz if available
if (_prefill && CAT_MAP[_prefill]) {
  _state.answers.matter_category = CAT_MAP[_prefill];
}

// Render first step
_renderStep(0, false);

})();
</script>"""


def build():
    form_html = guided_form_html() if V2 else fallback_form_html()
    mode_note = "<!-- ENQUIRY_FORM_V2=1 -->" if V2 else "<!-- ENQUIRY_FORM_V2=0 (fallback) -->"

    doc = f"""{head(TITLE, DESC, SLUG, extra_schema=[SCHEMA])}
{nav()}
<main id="main">
<div class="wrap"><nav class="crumb" aria-label="Breadcrumb"><a href="/">Home</a><span>&rsaquo;</span>Book a Free 15 Min with a Mediator</nav></div>
<section class="phero"><div class="phero-blob"></div><div class="wrap">
<span class="eyebrow"><span class="pulse"></span>Free 15-minute call &middot; No obligation</span>
<h1>Book a free 15 min <em>with a mediator</em></h1>
<p class="lede">Tell us about your dispute, then talk it through with a mediator for 15 minutes. You&rsquo;ll find out whether mediation can help, how it works and what it costs. The call is free and there&rsquo;s no obligation.</p>
</div></section>
<section class="sec" style="padding-top:20px"><div class="wrap" style="max-width:920px">
{mode_note}
<div class="booking-grid" style="display:grid;grid-template-columns:1.3fr 1fr;gap:48px;align-items:start">
{form_html}
{ASIDE_HTML}
</div>
</div></section>
</main>{page_end()}"""

    path = os.path.join(OUT, SLUG, "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(doc)
    print(f"Built: {path}  [{'V2 guided' if V2 else 'V1 fallback'}]")


def build_contact():
    """Generates /contact-us/index.html with the guided V2 form."""
    doc = f"""{head(CONTACT_TITLE, CONTACT_DESC, CONTACT_SLUG, extra_schema=[CONTACT_SCHEMA])}
{nav()}
<main id="main">
<div class="wrap"><nav class="crumb" aria-label="Breadcrumb"><a href="/">Home</a><span>&rsaquo;</span>Contact Us</nav></div>
<section class="phero"><div class="phero-blob"></div><div class="wrap">
<span class="eyebrow"><span class="pulse"></span>Fixed-fee &middot; No obligation &middot; In person or online</span>
<h1>Contact us &mdash; <em>we&rsquo;ll be in touch.</em></h1>
<p class="lede">Tell us a little about your situation and we&rsquo;ll respond as soon as we can. There&rsquo;s no obligation &mdash; just a conversation about whether mediation can help.</p>
</div></section>
<section class="sec" style="padding-top:20px"><div class="wrap" style="max-width:920px">
<!-- ENQUIRY_FORM_V2=1 -->
<div class="booking-grid" style="display:grid;grid-template-columns:1.3fr 1fr;gap:48px;align-items:start">
{guided_form_html()}
{ASIDE_HTML}
</div>
</div></section>
</main>{page_end()}"""

    path = os.path.join(OUT, CONTACT_SLUG, "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(doc)
    print(f"Built: {path}  [V2 guided — contact-us]")


if __name__ == "__main__":
    build()
    if V2:
        build_contact()
