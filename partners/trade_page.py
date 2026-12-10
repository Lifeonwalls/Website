"""Become a trade partner page. Imported by build.py after the shared helpers are defined."""

TRADE_CSS = """<style>
.low-root .tp-benefits{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:clamp(14px,1.6vw,22px)}
.low-root .tp-benefit{background:#FFFFFF;border:1px solid var(--line);padding:clamp(22px,2.4vw,32px);display:grid;gap:10px;align-content:start}
.low-root .tp-benefit h3{font-family:var(--d);font-size:24px;font-weight:400;line-height:1.2;margin:0}
.low-root .tp-who{display:flex;flex-wrap:wrap;gap:10px;margin:0;padding:0;list-style:none}
.low-root .tp-who li{padding:10px 18px;border:1px solid var(--line);border-radius:999px;background:#FFFFFF;font-size:15px}
.low-root .tp-steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:clamp(20px,3vw,48px);margin:0;padding:0;list-style:none;counter-reset:tp}
.low-root .tp-steps li{border-top:1px solid var(--line);padding-top:22px;display:grid;gap:10px;counter-increment:tp}
.low-root .tp-steps li::before{content:counter(tp,decimal-leading-zero);font-size:12px;letter-spacing:.2em;color:#3F4E0A}
.low-root .tp-steps h3{font-family:var(--d);font-size:24px;font-weight:400;margin:0}
.low-root .tp-form{display:grid;gap:18px;background:#EDF1E3;border:1px solid var(--line);padding:clamp(22px,3vw,44px)}
.low-root .tp-form label{display:grid;gap:8px;font-size:11.5px;letter-spacing:.16em;text-transform:uppercase;color:#5A6055}
.low-root .tp-form input,.low-root .tp-form select,.low-root .tp-form textarea{padding:14px;background:#FFFFFF;border:1px solid rgba(63,78,10,.16);color:#12160F;font-size:16px;letter-spacing:normal;text-transform:none;width:100%}
.low-root .tp-form textarea{resize:vertical}
.low-root .tp-row{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:18px}
.low-root .tp-submit{padding:17px 26px;background:#9BB222;color:#0B0F0B;border:0;border-radius:999px;font-size:13px;letter-spacing:.1em;text-transform:uppercase;font-weight:600;cursor:pointer;justify-self:start}
.low-root .tp-submit:hover{background:#C6DE4E}
.low-root .tp-submit[disabled]{opacity:.6;cursor:default}
.low-root .tp-note{font-size:13px;color:#5A6055;margin:0}
.low-root .tp-done{background:#0B0F0B;color:#F2F1EA;padding:clamp(26px,3vw,44px);display:grid;gap:12px}
.low-root .tp-done h3{font-family:var(--d);font-size:clamp(26px,2.6vw,36px);font-weight:300;margin:0}
.low-root .tp-form[hidden],.low-root .tp-done[hidden]{display:none}
.low-root .tp-contact{display:flex;flex-wrap:wrap;gap:12px 28px;font-size:16px}
.low-root .tp-contact a{color:#12160F;border-bottom:1px solid #9BB222}
</style>"""

TRADE_JS = """<script>(function(){var HOOK='https://n8n.lifeonwalls.co.uk/webhook/website/contact';
document.querySelectorAll('form[data-tradeform]').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();
if(f.getAttribute('data-state')==='sending')return;var b=f.querySelector('[type=submit]'),n=f.querySelector('[data-note]');
var g=function(k){var el=f.elements[k];return el&&el.value?String(el.value).trim():''};
var name=g('name'),company=g('company'),email=g('email'),type=g('business'),interest=g('interest'),loc=g('location');
var msg=['Trade partner application','Company: '+company,'Business type: '+type,'Location: '+(loc||'not given'),'Interested in: '+interest,'',g('message')].join('\\n');
var payload={task_name:'Trade partner application \\u2014 '+(company||name)+' \\u2014 '+type,name:name,email:email,phone:g('phone'),company:company,project_name:company,
project_type:'Trade system supply',timeline:'',message:msg,lead_source:'Website Trade Enquiry',enquiry_type:'trade',source:'trade-partner-page',
page_url:location.href,page_title:document.title,submitted_at:new Date().toISOString()};
f.setAttribute('data-state','sending');if(b){b.disabled=true;b.textContent='Sending\\u2026'}
fetch(HOOK,{method:'POST',mode:'cors',headers:{'Content-Type':'text/plain;charset=UTF-8'},body:JSON.stringify(payload),keepalive:true}).then(function(r){if(!r.ok)throw new Error('HTTP '+r.status)}).then(function(){
f.hidden=true;document.querySelectorAll('[data-tradedone]').forEach(function(d){d.hidden=false;d.setAttribute('tabindex','-1');d.focus()});
try{(window.dataLayer=window.dataLayer||[]).push({event:'trade_partner_application',business_type:type,partner_interest:interest})}catch(err){}
},function(){f.removeAttribute('data-state');if(b){b.disabled=false;b.textContent='Try again'}
if(n)n.textContent='That did not send. Please try again, or email info@lifeonwalls.co.uk.'})})})})()</script>"""

TRADE_FAQS = [
    ("Who can become a Life on Walls trade partner?",
     "Landscapers, garden designers, contractors, nurseries, garden centres, plant wholesalers and specifiers who want to offer bespoke "
     "living walls to their own customers. Tell us about your business in the application form and we will talk you through the options."),
    ("What do trade partners get?",
     "Trade supply of Channel Pro® and Living Louvres® hardware, irrigation kits and substrate, setting-out drawings and weight loadings "
     "with every order, a technical contact on the phone while the system goes up, and plant sourcing to your schedule. "
     "Trade pricing applies on repeat work."),
    ("Is there a minimum order for trade pricing?",
     "Trade rates are set by volume, from a 50 m² wall or a minimum annual purchase commitment agreed when you join. Published per-m² rates "
     "are on the <a href=\"" + SITE + "/living-wall-supplier/\">system supply page</a>."),
    ("How quickly will I hear back?",
     "We reply to trade applications within 24 to 48 working hours."),
]
