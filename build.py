#!/usr/bin/env python3
"""Gulf Settlement Wire — static blog generator. Run: python3 build.py
Colour: hard deep brown #795548 on pure white — the Wire desk's ink.
Host (planned): gulf-settlement-wire.pages.dev
PLAIN RULES: worker-side, plain English. Every page carries "Information, not
legal advice". Every post cites the article of law it rests on and an official
source box. Worked examples use clearly-labelled illustrative wages only —
never a real person's case."""
import json, os

BASE = "https://gulf-settlement-wire.pages.dev"
ROOT = os.path.dirname(os.path.abspath(__file__))
CHECKED = "4 December 2026"
DATE = "2026-12-04"
INDEXNOW_KEY = "cd28c708ed2e01fb2404d06555c00c87"
ACCENT = "#795548"
SITE = "Gulf Settlement Wire"

LOGO = ('<svg width="22" height="22" viewBox="0 0 64 64" aria-hidden="true">'
        '<path d="M14 12 L26 52 L32 30 L38 52 L50 12" stroke="#fff" stroke-width="7" '
        'fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')

NAV = [("/", "Home"), ("/category/saudi-arabia/", "Saudi Arabia"),
       ("/category/uae/", "UAE"), ("/category/leaving-the-gulf/", "Leaving the Gulf"),
       ("/about/", "About")]

CATEGORIES = {
    "saudi-arabia": ("Saudi Arabia", "End-of-service awards, resignation fractions and worker rights under the Saudi Labour Law — the articles, the maths and the worked examples."),
    "uae": ("UAE", "Gratuity and final settlement under UAE Federal Decree-Law No. 33 of 2021 — basic salary rules, the 14-day payment deadline and what to do when money is late."),
    "leaving-the-gulf": ("Leaving the Gulf", "Final exit, done properly: the checklists and documents that get you home with every riyal and dirham you are owed."),
}

CSS = """
*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;color:#1a1a1a;background:#fff;line-height:1.65}
.wrap{max-width:1060px;margin:0 auto;padding:0 20px}
a{color:#795548}
.site-header{background:#795548;color:#fff}
.header-in{display:flex;align-items:center;gap:28px;flex-wrap:wrap;padding:14px 20px}
.logo{color:#fff;text-decoration:none;font-weight:800;font-size:1.25rem;display:flex;align-items:center;gap:10px}
.logo-mark{background:#5D4037;border-radius:8px;width:38px;height:38px;display:inline-flex;align-items:center;justify-content:center}
.main-nav{display:flex;gap:18px;flex-wrap:wrap}
.main-nav a{color:#fff;text-decoration:none;font-weight:600;font-size:.95rem}
.main-nav a[aria-current="page"]{text-decoration:underline;text-underline-offset:4px}
.hero{padding:44px 0 8px}
.hero h1{font-size:2.1rem;line-height:1.2;margin:0 0 12px}
.hero p.lede{font-size:1.12rem;max-width:720px;margin:0 0 18px}
.kicker{color:#795548;font-weight:800;text-transform:uppercase;letter-spacing:.08em;font-size:.8rem}
.search-box{display:flex;gap:10px;max-width:560px;margin:18px 0 6px}
.search-box input{flex:1;padding:12px 14px;border:2px solid #795548;border-radius:8px;font-size:1rem}
.search-results{max-width:560px;margin:0 0 10px}
.search-results a{display:block;padding:10px 12px;border:1px solid #e3d9d4;border-top:none;text-decoration:none;color:#1a1a1a;background:#fff}
.search-results a:first-child{border-top:1px solid #e3d9d4}
.search-results a strong{color:#795548}
.quick-links{display:flex;gap:12px;flex-wrap:wrap;margin:22px 0 8px}
.quick-links a{background:#795548;color:#fff;text-decoration:none;font-weight:700;padding:12px 18px;border-radius:8px}
.quick-links a.alt{background:#fff;color:#795548;border:2px solid #795548}
h2.sec{font-size:1.45rem;margin:34px 0 14px}
.post-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin-bottom:10px}
.post-card{border:1px solid #e3d9d4;border-radius:10px;padding:18px;text-decoration:none;color:#1a1a1a;display:block;background:#fff}
.post-card:hover{border-color:#795548}
.post-card .cat{color:#795548;font-weight:800;font-size:.78rem;text-transform:uppercase;letter-spacing:.06em}
.post-card h3{margin:8px 0;font-size:1.12rem;line-height:1.35}
.post-card p{margin:0 0 10px;font-size:.95rem}
.post-card .meta{font-size:.82rem;color:#666}
article.post{max-width:760px}
article.post h1{font-size:1.9rem;line-height:1.25;margin:10px 0}
article.post h2{font-size:1.3rem;margin:28px 0 10px}
article.post .meta{color:#666;font-size:.9rem;margin-bottom:6px}
article.post table{border-collapse:collapse;width:100%;margin:14px 0}
article.post th,article.post td{border:1px solid #d8cbc4;padding:8px 10px;text-align:left;font-size:.95rem}
article.post th{background:#795548;color:#fff}
.notice{border:2px solid #795548;border-radius:8px;padding:12px 16px;margin:18px 0;background:#fff}
.notice strong{color:#795548}
.example{border:1px solid #d8cbc4;border-left:6px solid #795548;border-radius:6px;padding:12px 16px;margin:16px 0}
.example p:first-child{margin-top:0}.example p:last-child{margin-bottom:0}
.source-box{border:1px solid #d8cbc4;border-radius:8px;padding:14px 18px;margin:26px 0;background:#fff}
.source-box h2{font-size:1.05rem;margin:0 0 8px;color:#795548}
.source-box ul{margin:0;padding-left:20px}
.related{margin:30px 0}
.cat-head{padding:34px 0 4px}
.cat-head h1{font-size:1.9rem;margin:6px 0 10px}
.plain{max-width:760px}
.plain h1{font-size:1.9rem}
.site-footer{border-top:3px solid #795548;margin-top:44px;padding:26px 0 34px}
.site-footer p{max-width:820px}
.foot-links a{margin-right:4px}
.foot-note{font-size:.88rem;color:#555}
.notfound{padding:60px 0}
@media (max-width:640px){.hero h1{font-size:1.6rem}article.post h1{font-size:1.5rem}.header-in{gap:14px}}
"""

# ---------------------------------------------------------------- posts
# body is HTML. Every post: headings, a checked-on line, a source box.
POSTS = [
 dict(
  slug="saudi-end-of-service-award-worked-example",
  title="Saudi end-of-service award: half a month, then a full month — a worked example",
  desc="Saudi Labour Law Article 84: half a month's wage for each of the first five years, a full month for every year after. A worked example on an illustrative SAR 2,000 wage, step by step.",
  category="saudi-arabia",
  law="Saudi Labour Law, Article 84",
  read="6 min read",
  body="""
<p>When a job in Saudi Arabia ends, the single biggest payment most workers are owed is the end-of-service award. It is not a gift and it is not a bonus for good behaviour. It is a legal entitlement written into Article 84 of the Saudi Labour Law, and it builds up quietly with every year you work. This post explains the rule in plain English and then works a full example, riyal by riyal, so you can check your own settlement sheet against it.</p>
<h2>The Article 84 rule</h2>
<p>Article 84 says that when the work relationship ends, the employer must pay the worker an end-of-service award calculated like this:</p>
<ul>
<li><strong>Half a month's wage</strong> for each of the first five years of service.</li>
<li><strong>One full month's wage</strong> for each year after the fifth.</li>
<li>The award is calculated on the worker's <strong>last wage</strong>.</li>
<li><strong>Part of a year counts in proportion</strong> — seven months of a year earns seven-twelfths of that year's share.</li>
</ul>
<p>Two points catch people out. First, the higher rate does not rewrite the early years: the first five years always earn half a month each, even if you stay twenty years. Second, "wage" in the Saudi Labour Law means the actual wage — your basic pay plus the fixed allowances that are part of your wage — not the basic salary alone. That is the opposite of the UAE system, which we cover in our post on <a href="/posts/uae-gratuity-basic-salary-only/">UAE gratuity on basic salary only</a>. If your Saudi settlement sheet uses basic salary only, ask — in writing — which wage figure was used and why.</p>
<h2>A worked example</h2>
<div class="example">
<p><strong>Illustrative example only — not a real person's case.</strong> Say your last wage is SAR 2,000 a month and you worked for the same employer for 8 years, and the employer ends the contract (so no resignation reduction applies).</p>
<p>First five years: 5 × half a month = 5 × SAR 1,000 = <strong>SAR 5,000</strong>.</p>
<p>Years six, seven and eight: 3 × one month = 3 × SAR 2,000 = <strong>SAR 6,000</strong>.</p>
<p>Total end-of-service award: SAR 5,000 + SAR 6,000 = <strong>SAR 11,000</strong>.</p>
</div>
<p>Notice what the award is in "months of wage": two and a half months for the first five years, plus three months for the next three years — five and a half months of wage in total. If your own years and wage are different, the same two lines of arithmetic work for you: multiply your years up to five by half your monthly wage, then add one full monthly wage for every year beyond five.</p>
<h2>Part-years count too</h2>
<p>Article 84 also says the worker is entitled to the award "for the portions of the year in proportion to the time spent on the job". So if, on the same illustrative SAR 2,000 wage, you worked 3 years and 6 months, your award is 3.5 × SAR 1,000 = <strong>SAR 3,500</strong> — the half-year is not rounded away. When you check a settlement, count your service from your actual start date to your actual last day, including the fractions.</p>
<h2>When the full award is not paid</h2>
<p>The full Article 84 figure is what you receive when the employer ends the contract or a fixed-term contract simply expires. If <em>you</em> resign, Article 85 cuts the award down by fractions that depend on your length of service — nothing at all under two years, one-third, two-thirds, or the full award at ten years. That is a large amount of money riding on timing, and we work those numbers in full in <a href="/posts/resigning-in-saudi-arabia-article-85-fractions/">Resigning in Saudi at 2, 5 and 10 years</a>. There are also cases where the award is lost entirely — for example dismissal for the serious misconduct listed in Article 80 — and special cases under Article 87 where a resigning worker still receives the full award. Those are fact-specific; if either is being used against you, get advice before you sign anything.</p>
<h2>Checking your settlement sheet</h2>
<ul>
<li>Confirm the <strong>last wage</strong> figure used, and whether allowances were included.</li>
<li>Confirm your <strong>start date and last working day</strong> — a few weeks either way changes the part-year share.</li>
<li>Re-run the two-line calculation yourself. It takes two minutes.</li>
<li>Ask for any difference to be explained <strong>in writing</strong>, line by line.</li>
<li>Keep your contract, payslips and the settlement sheet together. They are your evidence if there is a dispute later.</li>
</ul>
<p>Before you travel home, run through our <a href="/posts/gulf-final-exit-master-checklist/">Gulf final-exit master checklist</a> so the award is settled alongside your documents, your ticket and your exit paperwork — not left behind.</p>
""",
  sources=[
    "Saudi Labour Law (Royal Decree No. M/51), Article 84 — official English text published by the Ministry of Human Resources and Social Development (HRSD), hrsd.gov.sa.",
    "Ministry of Human Resources and Social Development (HRSD), Saudi Arabia — hrsd.gov.sa; call centre 19911.",
  ]),

 dict(
  slug="resigning-in-saudi-arabia-article-85-fractions",
  title="Resigning in Saudi at 2, 5 and 10 years: nothing, a third, two-thirds, or all of it",
  desc="Saudi Labour Law Article 85 cuts the end-of-service award when you resign: nothing under 2 years, one-third from 2 to 5, two-thirds after 5, the full award at 10. Worked examples and the 5-year boundary trap.",
  category="saudi-arabia",
  law="Saudi Labour Law, Article 85",
  read="6 min read",
  body="""
<p>Resigning feels like a personal decision. In Saudi Arabia it is also a financial one, because the date you hand in your resignation decides what fraction of your end-of-service award you keep. Article 85 of the Saudi Labour Law sets the fractions, and the steps between them are steep: resign a few weeks too early and you can lose a third of everything you built up. This post sets out the bands, works the numbers, and flags the boundary that catches the most people.</p>
<h2>The Article 85 fractions</h2>
<p>First, work out your full award under Article 84 — half a month's last wage for each of the first five years, one month's wage for each year after (see our <a href="/posts/saudi-end-of-service-award-worked-example/">worked example of the Article 84 award</a>). Then, if the job ends because you resigned, Article 85 applies this fraction to it:</p>
<table>
<tr><th>Continuous service when you resign</th><th>You receive</th></tr>
<tr><td>Less than 2 years</td><td>Nothing</td></tr>
<tr><td>2 years up to and including 5 years</td><td>One-third of the award</td></tr>
<tr><td>More than 5 years, less than 10 years</td><td>Two-thirds of the award</td></tr>
<tr><td>10 years or more</td><td>The full award</td></tr>
</table>
<h2>The 5-year boundary trap</h2>
<p>Read the second and third rows again. The law gives one-third after "not less than two consecutive years and not more than five years", and two-thirds only when service is "in excess of five years". That means at <strong>exactly five years</strong> you are still in the one-third band. The two-thirds band starts the day <em>after</em> your fifth anniversary. Workers regularly assume five years means two-thirds; on a long-service award that misunderstanding is worth a great deal of money. The same care applies at the bottom: at exactly two years you qualify for one-third — at one year and eleven months, you qualify for nothing.</p>
<h2>Worked examples</h2>
<div class="example">
<p><strong>Illustrative examples only — not real cases.</strong> Say your last wage is SAR 3,000 a month.</p>
<p><strong>Resigning after 18 months:</strong> your full Article 84 award would be 1.5 × SAR 1,500 = SAR 2,250 — but under two years, Article 85 pays <strong>nothing</strong>. You receive SAR 0.</p>
<p><strong>Resigning after 3 years:</strong> full award = 3 × SAR 1,500 = SAR 4,500. One-third = <strong>SAR 1,500</strong>.</p>
<p><strong>Resigning after 7 years:</strong> full award = (5 × SAR 1,500) + (2 × SAR 3,000) = SAR 7,500 + SAR 6,000 = SAR 13,500. Two-thirds = <strong>SAR 9,000</strong>.</p>
<p><strong>Resigning after 10 years:</strong> full award = (5 × SAR 1,500) + (5 × SAR 3,000) = SAR 7,500 + SAR 15,000 = SAR 22,500. At ten years Article 85 pays the <strong>full SAR 22,500</strong>.</p>
</div>
<p>Look at the jump between the 7-year and 10-year lines, and between resigning at 18 months and at 2 years. The lesson is not "never resign" — sometimes you must — but "resign on the right side of an anniversary when you possibly can". A resignation dated a month before your second, fifth or tenth anniversary can cost you thousands of riyals that one more month would have kept.</p>
<h2>Resignation is not the only way a job ends</h2>
<p>The Article 85 fractions apply when the relationship ends <em>because of your resignation</em>. If the employer ends the contract, or a fixed-term contract reaches its end and simply expires, the full Article 84 award is the starting point instead. How your leaving is recorded — resignation, termination, expiry — is therefore worth checking on your paperwork, and worth querying in writing if the record does not match what actually happened. Article 87 also restores the full award in a small number of special cases even where the worker resigns; if you left because circumstances forced your hand, ask whether Article 87 is being considered before you accept a reduced figure.</p>
<h2>Before you hand in the letter</h2>
<ul>
<li>Count your service from your contract start date — which anniversary are you near?</li>
<li>Work out your full Article 84 award, then apply the Article 85 fraction. Know your number before the meeting.</li>
<li>Serve the notice your contract and the law require, and keep a copy of your resignation letter with its date.</li>
<li>Ask for the final settlement calculation in writing, and check which article the employer says applies.</li>
<li>If the fraction looks wrong, query it in writing first — many errors are arithmetic, not intent.</li>
</ul>
<p>Resigning is one step in a longer exit. Our <a href="/posts/gulf-final-exit-master-checklist/">Gulf final-exit master checklist</a> puts it in sequence with your documents, your dues and your flight home.</p>
""",
  sources=[
    "Saudi Labour Law (Royal Decree No. M/51), Articles 84, 85 and 87 — official English text published by the Ministry of Human Resources and Social Development (HRSD), hrsd.gov.sa.",
    "Ministry of Human Resources and Social Development (HRSD), Saudi Arabia — hrsd.gov.sa; call centre 19911.",
  ]),

 dict(
  slug="uae-gratuity-basic-salary-only",
  title="UAE gratuity is on basic salary only: why total-salary maths is wrong",
  desc="UAE Federal Decree-Law 33/2021 Article 51: gratuity is 21 days of BASIC salary per year for the first five years and 30 days after — allowances never count. Worked example showing why total-salary maths doubles the answer.",
  category="uae",
  law="UAE Federal Decree-Law No. 33 of 2021, Article 51",
  read="6 min read",
  body="""
<p>Almost every argument about UAE gratuity starts with the same mistake. A worker adds up the full monthly package — basic salary plus housing, transport and other allowances — and calculates the end-of-service gratuity on that total. The employer calculates it on the basic salary alone. The two answers can differ by half, and the employer is the one following the law. Article 51 of Federal Decree-Law No. 33 of 2021 is clear: gratuity runs on the <strong>basic wage</strong>, and allowances are not part of it.</p>
<h2>The Article 51 rule</h2>
<p>A foreign worker in the UAE private sector who has completed at least one year of continuous service is entitled to end-of-service gratuity calculated on the last basic wage:</p>
<ul>
<li><strong>21 days of basic salary</strong> for each of the first five years of service.</li>
<li><strong>30 days of basic salary</strong> for each year after the fifth.</li>
<li>Part of a year is paid <strong>in proportion</strong>, once the first full year is complete.</li>
<li>The total gratuity is <strong>capped at two years' wage</strong>.</li>
</ul>
<p>The law defines the basic wage as the wage stated in the contract <em>without</em> allowances — housing, transport, utilities, schooling and benefits in kind are all outside it. The daily rate is worked from a 30-day month: monthly basic salary divided by 30. And one change in the current law surprises workers who remember the old system: since Federal Decree-Law No. 33 of 2021 took effect on 2 February 2022, resigning no longer reduces your gratuity. The old resignation fractions were abolished — the entitlement depends on length of service and basic salary, not on who ended the contract.</p>
<h2>A worked example — and the wrong one next to it</h2>
<div class="example">
<p><strong>Illustrative example only — not a real person's case.</strong> Say your total salary is AED 4,000 a month, made up of a basic salary of AED 2,000 plus AED 2,000 of allowances, and you have completed 6 years of service.</p>
<p>Daily basic rate: AED 2,000 ÷ 30 = AED 66.67.</p>
<p>First five years: 5 × 21 days = 105 days × AED 66.67 = <strong>AED 7,000</strong>.</p>
<p>Sixth year: 30 days × AED 66.67 = <strong>AED 2,000</strong>.</p>
<p><strong>Correct gratuity: AED 9,000.</strong></p>
<p>The total-salary mistake: daily rate AED 4,000 ÷ 30 = AED 133.33; 105 days = AED 14,000, plus 30 days = AED 4,000 — a wrong answer of AED 18,000, exactly double.</p>
</div>
<p>Neither figure is a trick. The law simply answers a narrower question than most workers ask: not "what was I paid each month?" but "what was my basic wage?" If your contract splits your pay 50/50 between basic and allowances — a very common structure — your gratuity will always look roughly half of what total-salary maths suggests.</p>
<h2>Why the basic figure on your contract matters so much</h2>
<p>Because gratuity, and several other entitlements, key off the basic wage, the split written into your contract on day one decides money you will not see for years. Two jobs offering the same AED 4,000 total are not equal if one is AED 2,400 basic and the other is AED 1,600 basic. When you are offered a contract or a renewal, read the basic salary line before the total line — and if a pay rise is given entirely as "allowances", understand that your gratuity has not moved at all. Equally, a promotion in your final year revalues the whole accrual, because the calculation uses your <em>last</em> basic wage for every year.</p>
<h2>One exception to know: DIFC and ADGM</h2>
<p>The Article 51 system described here is the federal private-sector system. The financial free zones run their own employment regimes: in the DIFC, gratuity was replaced by the DEWS workplace savings scheme, and ADGM has its own rules. If your employer is based in one of those zones, do not apply this post's maths to your contract — check the zone's own regime first.</p>
<h2>Checking your own figure</h2>
<ul>
<li>Find the <strong>basic salary</strong> on your contract or latest payslip — not the total.</li>
<li>Divide by 30 for the daily rate.</li>
<li>Multiply by 21 for each of the first five years, and by 30 for each year after.</li>
<li>Add the part-year in proportion, and check the two-years'-wage cap.</li>
<li>Compare with the settlement sheet, and query any difference in writing.</li>
</ul>
<p>Gratuity is only one line of your final dues, and all of it must be paid within 14 days of your contract ending. If that deadline is slipping, read <a href="/posts/uae-final-dues-14-days-late/">Final dues within 14 days (UAE): what to do when they are late</a>. And if you are planning the whole exit, start with the <a href="/posts/gulf-final-exit-master-checklist/">Gulf final-exit master checklist</a>.</p>
""",
  sources=[
    "UAE Federal Decree-Law No. 33 of 2021 on the Regulation of Labour Relations, Article 51 — official text via the UAE Legislation portal and u.ae.",
    "The Official Portal of the UAE Government (u.ae) — 'End of service benefits for workers in the private sector'.",
    "Ministry of Human Resources and Emiratisation (MOHRE) — mohre.gov.ae.",
  ]),

 dict(
  slug="uae-final-dues-14-days-late",
  title="Final dues within 14 days (UAE): what to do when they are late",
  desc="UAE Federal Decree-Law 33/2021 Article 53: your employer must pay all wages and end-of-service entitlements within 14 days of the contract ending. What counts as final dues, and the steps to take when day 14 passes.",
  category="uae",
  law="UAE Federal Decree-Law No. 33 of 2021, Article 53",
  read="6 min read",
  body="""
<p>Your contract has ended. Your visa is being cancelled, your room is packed, and the money — your last salary, your gratuity, the value of the leave you never took — is "being processed". In the UAE there is a legal clock on that processing, and it is short. Article 53 of Federal Decree-Law No. 33 of 2021 requires the employer to pay the worker's wages and <em>all</em> entitlements within <strong>14 days of the contract's expiry</strong>. This post explains what the deadline covers and the order of steps to take when it is missed.</p>
<h2>What "final dues" includes</h2>
<p>The 14-day duty is not limited to gratuity. It covers everything the employment relationship still owes you, which typically means:</p>
<ul>
<li>Salary up to your last working day.</li>
<li>End-of-service gratuity under Article 51 — calculated on basic salary only, as we explain in <a href="/posts/uae-gratuity-basic-salary-only/">UAE gratuity is on basic salary only</a>.</li>
<li>Payment for accrued but untaken annual leave.</li>
<li>Any agreed repatriation cost or ticket entitlement under your contract and the law.</li>
<li>Less any lawful deductions — which should be itemised, not bundled into a single unexplained figure.</li>
</ul>
<p>Before the clock even starts, do the arithmetic yourself. A worker who arrives at the settlement meeting already knowing their gratuity figure, their leave balance and their last pay date is in a far stronger position than one seeing the numbers for the first time on the employer's sheet.</p>
<h2>Day 1 to day 14: the paper trail</h2>
<p>Most late settlements are not refused — they drift. Your job in the first two weeks is to make the drift visible and documented. Put your request for the final settlement calculation <strong>in writing</strong> (email is fine) on or before your last day: the amount you believe is due, line by line, and the date the contract ends. Keep copies of your contract, your last payslips, and any reply. If you are handed a settlement statement, check each line against your own calculation before signing, and if a line is wrong, write the disagreement on the document or in a reply email rather than arguing it verbally and signing anyway. A signature on a "full and final settlement" you did not agree with is much harder to undo than a signature withheld for a day while figures are corrected.</p>
<h2>When day 14 passes</h2>
<p>If the deadline passes without payment, escalate in order:</p>
<ul>
<li><strong>Step 1 — a dated written reminder.</strong> Refer to your earlier message, state the amount outstanding and the date the 14 days expired, and ask for payment or a written explanation. Keep it factual; you are building a record, not winning an argument.</li>
<li><strong>Step 2 — a complaint to MOHRE.</strong> The Ministry of Human Resources and Emiratisation handles labour claims, including unpaid end-of-service dues. You can reach MOHRE through mohre.gov.ae and its official channels. Have your contract, passport and Emirates ID details, and your written trail ready — a documented claim moves faster than a story.</li>
<li><strong>Step 3 — do not let your own status expire while you wait.</strong> Once your residence is cancelled you have a limited grace period to leave or change status, and overstaying accrues daily fines. Check your own position early — our sister site, the <a href="https://uae-fines-hub.pages.dev">UAE Status &amp; Fines Hub</a>, explains overstay fines and how to check your status.</li>
</ul>
<h2>Deductions: itemised, or it did not happen</h2>
<p>Employers may lawfully deduct certain amounts from final dues — a genuine loan balance, for example, or damage the law allows them to charge. What they may not do is present a single reduced total with no breakdown. Every deduction on your settlement sheet should name what it is and the amount. If a deduction appears that you never agreed to and cannot identify, query that line specifically, in writing, before you sign — a vague "miscellaneous" line is where errors and worse like to hide, and it is far easier to challenge before the settlement is closed than months later from another country.</p>
<h2>Two warnings from the Wire desk</h2>
<p>First, do not hand over a signed blank or undated document, and do not sign a receipt saying you received money you have not received. "Sign now, we will transfer today" is the oldest sentence in final settlement. If the transfer is real, it can precede the signature by an hour. Second, keep your claim and your departure planning separate: a genuine dispute about dues does not pause the immigration clock, so if you must leave while a claim is live, make sure your complaint is properly registered and your contact details on it are ones that will still reach you at home.</p>
<p>Late dues are stressful precisely because they collide with everything else in a final exit. The <a href="/posts/gulf-final-exit-master-checklist/">Gulf final-exit master checklist</a> sequences the money, the documents and the departure so each deadline gets met in the right order.</p>
""",
  sources=[
    "UAE Federal Decree-Law No. 33 of 2021 on the Regulation of Labour Relations, Articles 51 and 53 — official text via the UAE Legislation portal and u.ae.",
    "Ministry of Human Resources and Emiratisation (MOHRE) guidance on end-of-service entitlements and the 14-day payment deadline — mohre.gov.ae.",
    "The Official Portal of the UAE Government (u.ae) — 'End of service benefits for workers in the private sector'.",
  ]),

 dict(
  slug="saudi-employer-keeping-passport-fine",
  title="Employer keeping your passport in Saudi: the SAR 5,000 fine rule",
  desc="In Saudi Arabia an employer may not keep your passport, iqama or medical insurance card — the violations table sets a fine of SAR 5,000 per worker. What the rule says, why 'company policy' and consent letters do not change it, and how to get your documents back.",
  category="saudi-arabia",
  law="Saudi Labour Law Implementing Regulations — Table of Violations (Ministerial Decision No. 178743)",
  read="6 min read",
  body="""
<p>"We keep all passports in the office safe. It is company policy." Generations of workers in Saudi Arabia have heard some version of that sentence on their first day. It sounds administrative. It is not: holding a worker's passport is a punishable violation of Saudi labour rules, and the penalty is written down in the government's own table of violations. This post explains the rule, the fine, and the practical steps to get your passport back in your own hands — where it legally belongs.</p>
<h2>The rule</h2>
<p>Saudi rules prohibit the employer from retaining the passport, residence permit (iqama) or medical insurance card of a non-Saudi worker. The prohibition sits in the framework regulating relations between migrant workers and their employers (Council of Ministers Decision No. 166) and in the Implementing Regulations of the Labour Law. The table of violations and penalties approved by Ministerial Decision No. 178743 sets the fine for an employer who retains a worker's passport, iqama or health insurance card at <strong>SAR 5,000 for each worker concerned</strong> — per worker, not per company, so an employer holding fifty passports is not risking one small fine.</p>
<h2>"But I signed a paper agreeing"</h2>
<p>Some employers ask workers to sign a letter consenting to the passport being kept "for safekeeping". In Saudi Arabia that letter does not make the practice lawful: the prohibition is on the employer, and the worker's signature does not convert a violation into a policy. Your passport is your home country's document, issued to you; the iqama is your Saudi residence document. Neither becomes company property because an office safe exists. If you are told the passport is needed for a process — a renewal, a visa step — the document should be returned when that process is done, and you are entitled to ask when that will be, in writing.</p>
<h2>Why it matters beyond principle</h2>
<p>A worker without documents is a worker who cannot easily prove identity, open or operate accounts, travel in an emergency, or leave. Passport retention is also, in practice, the first step in many worse situations: it appears again and again in cases of unpaid wages and forced labour, because a worker who cannot move cannot walk away. That is why the rule is enforced with a fine rather than left as guidance, and why getting your documents back early — before any dispute exists — is the single most protective step in this whole post.</p>
<h2>How to get your passport back</h2>
<ul>
<li><strong>Ask in writing.</strong> A short, polite message: you are requesting the return of your passport (and iqama, if held) and a date for collection. Writing creates the record; a corridor conversation does not.</li>
<li><strong>Escalate inside the company once.</strong> If the direct supervisor refuses, send the same request to HR, again in writing, and mention — factually — that retaining worker documents is a violation under the Labour Law's Implementing Regulations.</li>
<li><strong>Complain to HRSD.</strong> The Ministry of Human Resources and Social Development runs the Qiwa platform for labour services and a call centre on <strong>19911</strong>. A complaint about retained documents is a recognised labour complaint; keep your contract and your written requests ready.</li>
<li><strong>In an emergency, your embassy.</strong> If you need to travel urgently — a death or serious illness at home — your country's embassy or consulate can advise on emergency travel documents. For Pakistani workers, the embassy's community welfare attaché exists for exactly these cases.</li>
</ul>
<h2>A note on the fine figure</h2>
<p>Penalty tables in Saudi Arabia are revised by ministerial decision from time to time, and amounts can be adjusted. The SAR 5,000 per-worker figure is the fine recorded in the violations table approved by Ministerial Decision No. 178743, as summarised by the International Labour Organization. Before relying on the exact amount in a formal dispute, check the current table on hrsd.gov.sa — but do not let uncertainty about the riyal figure blur the clear part: the retention itself is prohibited, full stop.</p>
<p>Documents in hand are step one of any clean departure. The <a href="/posts/gulf-final-exit-master-checklist/">Gulf final-exit master checklist</a> builds the rest of the exit — money, clearances and the journey home — on top of it. And if you are still deciding where to work next, our sister site <a href="https://work-abroad-finder.pages.dev">Work-Abroad Finder</a> lists the official schemes open to your passport.</p>
""",
  sources=[
    "Table of Violations and Penalties to the Implementing Regulations of the Saudi Labour Law, approved by Ministerial Decision No. 178743 (2019) — retention of a worker's passport, iqama or medical insurance card: fine of SAR 5,000 per worker.",
    "International Labour Organization (ILO) — regulatory framework summary on governing migrant workers in Saudi Arabia, ilo.org.",
    "Ministry of Human Resources and Social Development (HRSD), Saudi Arabia — hrsd.gov.sa; call centre 19911; Qiwa platform, qiwa.sa.",
  ]),

 dict(
  slug="gulf-final-exit-master-checklist",
  title="The Gulf final-exit master checklist",
  desc="Leaving Saudi Arabia or the UAE for good: the full sequence — calculating your end-of-service money, getting your passport back, clearing your dues inside the legal deadlines, and protecting your record for the next job. The Wire desk's pillar checklist.",
  category="leaving-the-gulf",
  law="Saudi Labour Law Arts 84–85 · UAE Federal Decree-Law No. 33 of 2021, Arts 51 & 53",
  read="8 min read",
  body="""
<p>Every year, hundreds of thousands of workers finish a Gulf chapter and fly home. Pakistan's Bureau of Emigration and Overseas Employment (BEOE) registered 762,499 Pakistanis for overseas work in 2025 alone, around 70% of them — 530,256 people — bound for Saudi Arabia. Almost every one of those contracts will one day end, and how it ends decides whether a worker goes home with everything he or she earned, or leaves money, documents and rights scattered across two countries. This checklist is the Wire desk's master sequence for a clean final exit from Saudi Arabia or the UAE. Work it in order.</p>
<h2>Stage 1 — Know your number (start 2–3 months out)</h2>
<ul>
<li><strong>Saudi Arabia:</strong> calculate your end-of-service award under Article 84 — half a month's last wage per year for the first five years, a full month per year after. Our <a href="/posts/saudi-end-of-service-award-worked-example/">worked example</a> shows the arithmetic.</li>
<li><strong>Resigning in Saudi?</strong> Apply the Article 85 fractions before you choose your date — nothing under 2 years, one-third to 5 years, two-thirds after 5, full at 10. Timing your resignation around an anniversary can be worth thousands of riyals; see <a href="/posts/resigning-in-saudi-arabia-article-85-fractions/">the fractions worked in full</a>.</li>
<li><strong>UAE:</strong> calculate gratuity under Article 51 on <strong>basic salary only</strong> — 21 days per year for the first five years, 30 days per year after. If you have been doing the maths on total salary, read <a href="/posts/uae-gratuity-basic-salary-only/">why that doubles the answer</a> before the settlement meeting, not after.</li>
<li>Add the other lines: salary to your last day, untaken leave, any ticket or repatriation entitlement in your contract. Write your expected total down, line by line.</li>
</ul>
<h2>Stage 2 — Documents in your hands</h2>
<ul>
<li><strong>Your passport should be with you, not your employer.</strong> In Saudi Arabia, an employer keeping it faces a fine of SAR 5,000 per worker — see <a href="/posts/saudi-employer-keeping-passport-fine/">the passport fine rule</a>. Ask for it back in writing, early, while relations are good.</li>
<li>Collect copies of everything: contract, payslips, your iqama or Emirates ID, bank details, and any settlement papers. Photograph them and keep a set with family at home.</li>
<li>Check your passport's validity for your travel date, and keep your Protector and BEOE record details from when you were deployed — they matter for your record and for any future overseas job.</li>
</ul>
<h2>Stage 3 — The formal exit</h2>
<ul>
<li><strong>Notice and resignation:</strong> put your resignation or non-renewal in writing, dated, and keep a copy. How your leaving is recorded — resignation, termination, contract expiry — changes the Saudi calculation, so check the record matches the reality.</li>
<li><strong>Saudi Arabia:</strong> a final exit visa is issued through your employer; your contract status and dues should be settled as part of that process. Confirm the exit is final-exit (not exit/re-entry) if you are leaving for good, and confirm the date — you must travel within its validity.</li>
<li><strong>UAE:</strong> your residence visa is cancelled by your sponsor/employer as the job ends. From cancellation, your grace period to leave or change status starts — and overstaying beyond it accrues daily fines. The <a href="https://uae-fines-hub.pages.dev">UAE Status &amp; Fines Hub</a> explains the fine and how to check your own status.</li>
<li>Clear the practical debts: return company property against a signed receipt, close or settle housing, utilities and any loans or cards in your name, and get clearances in writing where an employer or landlord provides them.</li>
</ul>
<h2>Stage 4 — The money, inside the legal deadlines</h2>
<ul>
<li><strong>UAE:</strong> Article 53 gives your employer <strong>14 days from the contract's end</strong> to pay all wages and entitlements. If day 14 passes, follow the escalation in <a href="/posts/uae-final-dues-14-days-late/">Final dues within 14 days: what to do when they are late</a> — written reminder first, then a MOHRE complaint.</li>
<li><strong>Saudi Arabia:</strong> agree the settlement figure against your Stage 1 calculation, and query any difference in writing, line by line.</li>
<li>Never sign a receipt for money not yet received, and never sign a blank or undated settlement. If a transfer is promised "today", it can arrive before the signature.</li>
<li>Decide how the money travels: bank transfer to your home account is traceable; large cash is not. Keep the transfer proof with your Stage 2 documents.</li>
</ul>
<h2>Stage 5 — Home, and the next chapter</h2>
<ul>
<li>Keep your Gulf paperwork for years, not weeks: contracts, settlement sheets and transfer proofs are your evidence for any late dispute and your service record for the next employer.</li>
<li>If you plan to work abroad again, start from official schemes only. Our sister site <a href="https://work-abroad-finder.pages.dev">Work-Abroad Finder</a> maps working-holiday and work schemes by passport, from official sources.</li>
<li>If anything on this checklist went wrong — unpaid dues, a kept passport, a forced signature — write down dates and names while they are fresh, and keep every message. Facts recorded now are what any future complaint stands on.</li>
</ul>
<p>A final exit done well is unglamorous: a number you calculated yourself, documents in your own bag, deadlines met on both sides, and a paper trail that would survive an argument. Do those four things and the Gulf chapter closes the way it should — with everything you earned, earned and in hand.</p>
""",
  sources=[
    "Saudi Labour Law (Royal Decree No. M/51), Articles 84 and 85 — official English text published by HRSD, hrsd.gov.sa.",
    "UAE Federal Decree-Law No. 33 of 2021, Articles 51 and 53 — official text via the UAE Legislation portal and u.ae.",
    "Bureau of Emigration and Overseas Employment (BEOE), Government of Pakistan — overseas employment registration statistics for 2025 (762,499 registered; 530,256 to Saudi Arabia), beoe.gov.pk.",
  ]),
]

POST = {p["slug"]: p for p in POSTS}

# ---------------------------------------------------------------- templates
def head(title, desc, path, extra=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{BASE}{path}">
<meta property="og:site_name" content="{SITE}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE}{path}">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="{ACCENT}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<style>{CSS}</style>
{extra}</head>
"""

def header(current=""):
    links = "".join(
        f'<a href="{u}"{" aria-current=\"page\"" if u == current else ""}>{t}</a>' for u, t in NAV)
    return f"""<body>
<header class="site-header">
  <div class="wrap header-in">
    <a class="logo" href="/"><span class="logo-mark">{LOGO}</span>{SITE}</a>
    <nav class="main-nav" aria-label="Main">{links}</nav>
  </div>
</header>
"""

def footer():
    return f"""<footer class="site-footer">
  <div class="wrap">
    <p><strong>{SITE}</strong> — final settlement, gratuity and exit rights for Pakistani, Indian and Bangladeshi workers in Saudi Arabia, the UAE and the wider Gulf, explained in plain English by the Wire desk. An independent blog, not a government website and not a law firm.</p>
    <p class="foot-links"><a href="/">Home</a> · <a href="/category/saudi-arabia/">Saudi Arabia</a> · <a href="/category/uae/">UAE</a> · <a href="/category/leaving-the-gulf/">Leaving the Gulf</a> · <a href="/about/">About</a> · <a href="/privacy/">Privacy</a></p>
    <p class="foot-note"><strong>Information, not legal advice.</strong> Everything on this site is general information about the law as published by official sources, checked on {CHECKED}. It is not legal advice for your situation. For a dispute or a large amount of money, confirm your position with the labour ministry (HRSD in Saudi Arabia, MOHRE in the UAE) or a qualified lawyer.</p>
  </div>
</footer>
</body>
</html>
"""

NOTICE = ('<div class="notice"><strong>Information, not legal advice.</strong> '
          'This post explains the published law in plain English. Your contract and your facts decide your case — '
          'for a dispute, use the official channels named in the source box below.</div>')

def blog_schema():
    data = {"@context": "https://schema.org", "@type": "Blog", "name": SITE,
            "description": "Final settlement, end-of-service gratuity, resignation fractions and exit checklists for Gulf workers, in plain English.",
            "url": BASE + "/",
            "inLanguage": "en"}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def article_schema(p):
    data = {"@context": "https://schema.org", "@type": "Article",
            "headline": p["title"], "description": p["desc"],
            "url": f'{BASE}/posts/{p["slug"]}/',
            "datePublished": DATE, "dateModified": DATE,
            "author": {"@type": "Organization", "name": "The Wire desk — " + SITE},
            "publisher": {"@type": "Organization", "name": SITE},
            "articleSection": CATEGORIES[p["category"]][0],
            "isPartOf": {"@type": "Blog", "name": SITE, "url": BASE + "/"}}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def web_schema(name, desc, path):
    data = {"@context": "https://schema.org", "@type": "WebPage", "name": name,
            "description": desc, "url": BASE + path,
            "isPartOf": {"@type": "WebSite", "name": SITE, "url": BASE + "/"}}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def post_card(p):
    return (f'<a class="post-card" href="/posts/{p["slug"]}/">'
            f'<span class="cat">{CATEGORIES[p["category"]][0]}</span>'
            f'<h3>{p["title"]}</h3><p>{p["desc"]}</p>'
            f'<span class="meta">{p["law"]} · {p["read"]}</span></a>')

# ---------------------------------------------------------------- pages
def page_home():
    cards = "".join(post_card(p) for p in POSTS)
    extra = blog_schema()
    body = f"""{header("/")}
<main class="wrap">
  <section class="hero">
    <p class="kicker">The Wire desk · Worker-side, in plain English</p>
    <h1>Leaving a Gulf job? Get every riyal and dirham you are owed.</h1>
    <p class="lede">Gulf Settlement Wire explains final settlement, end-of-service gratuity, resignation fractions and exit checklists for Pakistani, Indian and Bangladeshi workers in Saudi Arabia and the UAE — with the article of law, the maths, and a worked example in every post.</p>
    <div class="search-box">
      <input type="search" id="q" placeholder="Search the Wire — try &quot;resigning&quot;, &quot;basic salary&quot;, &quot;passport&quot;…" aria-label="Search posts">
    </div>
    <div class="search-results" id="results"></div>
    <div class="quick-links">
      <a href="/category/saudi-arabia/">Saudi Arabia →</a>
      <a href="/category/uae/">UAE →</a>
      <a href="/category/leaving-the-gulf/">Leaving the Gulf →</a>
      <a class="alt" href="/posts/gulf-final-exit-master-checklist/">Start with the master checklist</a>
    </div>
  </section>
  <h2 class="sec">Latest from the Wire</h2>
  <div class="post-grid">{cards}</div>
  <h2 class="sec">The two rules worth memorising</h2>
  <div class="plain">
    <p><strong>Saudi Arabia (Article 84):</strong> half a month's wage for each of the first five years, one month's wage for each year after — on your last wage. Resign, and Article 85 pays only a fraction of it until you reach ten years.</p>
    <p><strong>UAE (Article 51):</strong> 21 days of <em>basic</em> salary per year for the first five years, 30 days per year after — and Article 53 gives your employer 14 days from the end of your contract to pay everything. Allowances never count toward UAE gratuity.</p>
    <p>Every post on this site carries its sources and a checked-on date. <strong>Information, not legal advice</strong> — for a live dispute, the labour ministries (HRSD and MOHRE) are the official route.</p>
  </div>
</main>
<script>
fetch('/posts.json').then(r=>r.json()).then(posts=>{{
  const q=document.getElementById('q'), box=document.getElementById('results');
  q.addEventListener('input',()=>{{
    const s=q.value.trim().toLowerCase();
    if(s.length<2){{box.innerHTML='';return;}}
    const hits=posts.filter(p=>(p.title+' '+p.desc+' '+p.category+' '+p.law).toLowerCase().includes(s)).slice(0,6);
    box.innerHTML=hits.length?hits.map(p=>'<a href="/posts/'+p.slug+'/"><strong>'+p.title+'</strong><br><span>'+p.law+'</span></a>').join(''):'<a href="#">No posts match — try a shorter word.</a>';
  }});
}});
</script>
"""
    return head(f"{SITE} — Gulf final settlement, gratuity & exit rights, in plain English",
                "Final settlement, end-of-service gratuity, resignation fractions and exit checklists for Pakistani, Indian and Bangladeshi workers in Saudi Arabia and the UAE — the article of law and a worked example in every post.",
                "/", extra) + body + footer()

def page_post(p):
    srcs = "".join(f"<li>{s}</li>" for s in p["sources"])
    others = [x for x in POSTS if x["slug"] != p["slug"]][:3]
    rel = "".join(post_card(x) for x in others)
    body = f"""{header()}
<main class="wrap">
  <article class="post">
    <p class="kicker">{CATEGORIES[p['category']][0]} · {p['law']}</p>
    <h1>{p['title']}</h1>
    <p class="meta">By the Wire desk · Checked on {CHECKED} · {p['read']}</p>
    {NOTICE}
    {p['body']}
    <div class="source-box">
      <h2>Sources — checked on {CHECKED}</h2>
      <ul>{srcs}</ul>
    </div>
  </article>
  <section class="related">
    <h2 class="sec">More from the Wire</h2>
    <div class="post-grid">{rel}</div>
  </section>
</main>
"""
    return head(f"{p['title']} — {SITE}", p["desc"], f"/posts/{p['slug']}/",
                article_schema(p)) + body + footer()

def page_category(slug):
    name, blurb = CATEGORIES[slug]
    posts = [p for p in POSTS if p["category"] == slug]
    cards = "".join(post_card(p) for p in posts)
    desc = f"{name} on {SITE}: {blurb}"
    body = f"""{header(f'/category/{slug}/')}
<main class="wrap">
  <section class="cat-head">
    <p class="kicker">Category</p>
    <h1>{name}</h1>
    <p class="lede" style="max-width:720px">{blurb}</p>
  </section>
  <div class="post-grid">{cards}</div>
  <div class="plain"><p><strong>Information, not legal advice.</strong> Posts in this category cite the governing article of law and official sources, checked on {CHECKED}.</p></div>
</main>
"""
    return head(f"{name} — {SITE}", desc, f"/category/{slug}/",
                web_schema(f"{name} — {SITE}", desc, f"/category/{slug}/")) + body + footer()

def page_about():
    desc = f"About {SITE}: a worker-side blog explaining Gulf final settlement and gratuity law in plain English, with the article of law cited in every post."
    body = f"""{header("/about/")}
<main class="wrap">
  <div class="plain">
    <h1>About Gulf Settlement Wire</h1>
    <p>Gulf Settlement Wire is written by "the Wire desk" for one reader: the Pakistani, Indian or Bangladeshi worker in Saudi Arabia, the UAE or the wider Gulf whose contract is ending — or who is thinking of ending it — and who wants to know, in plain English, what the law says they are owed.</p>
    <h2>What we do</h2>
    <p>We explain final settlement: end-of-service awards and gratuity, the fractions that apply when you resign, the deadlines employers must pay by, and the documents and clearances a clean final exit needs. Every post cites the article of law it rests on — Saudi Labour Law Articles 84 and 85, UAE Federal Decree-Law No. 33 of 2021 Articles 51 and 53, and their companions — and carries a source box naming the official source and the date we checked it.</p>
    <h2>How we work</h2>
    <ul>
      <li>Official sources first: the labour ministries (HRSD in Saudi Arabia, MOHRE in the UAE), the government portals (u.ae), and Pakistan's Bureau of Emigration and Overseas Employment.</li>
      <li>Worked examples use clearly-labelled illustrative wages. The arithmetic is real; the worker is not — we never present an example as a real person's case.</li>
      <li>If we cannot verify a figure, we leave it out rather than guess.</li>
    </ul>
    <h2>What we are not</h2>
    <p>We are not a government website, a law firm, a recruitment agent or a consultancy. We cannot take your case, file your complaint or calculate a binding figure for your contract. <strong>Information, not legal advice</strong> — for your own situation, the official routes are HRSD (Saudi Arabia, call centre 19911, Qiwa platform) and MOHRE (UAE), or a qualified lawyer.</p>
    <h2>Sister sites</h2>
    <p>For UAE overstay fines and status checks, see the <a href="https://uae-fines-hub.pages.dev">UAE Status &amp; Fines Hub</a>. For official work schemes open to your passport, see <a href="https://work-abroad-finder.pages.dev">Work-Abroad Finder</a>.</p>
  </div>
</main>
"""
    return head(f"About — {SITE}", desc, "/about/", web_schema(f"About — {SITE}", desc, "/about/")) + body + footer()

def page_privacy():
    desc = f"Privacy policy for {SITE}: no accounts, no personal-data collection, no forms — what the site does and does not do with your visit."
    body = f"""{header("/privacy/")}
<main class="wrap">
  <div class="plain">
    <h1>Privacy</h1>
    <p><em>Last updated {CHECKED}.</em></p>
    <p>Gulf Settlement Wire is a static information site. It has no accounts, no comments, no contact forms and no calculators that ask for your details. We never ask for — and you should never send us — your passport number, iqama or Emirates ID number, bank details or any other personal document.</p>
    <h2>What is collected</h2>
    <ul>
      <li>The site is served as static files. Standard hosting logs (such as IP address, browser type and pages visited) may be kept by the hosting provider for security and reliability, as on most websites.</li>
      <li>The search box on the home page runs entirely in your browser against a public index of our own posts. Nothing you type into it is sent anywhere.</li>
      <li>This site sets no advertising or analytics cookies of its own.</li>
    </ul>
    <h2>Links out</h2>
    <p>Posts link to official sources and to sister sites. Those sites have their own privacy policies, which govern your visit once you leave this one.</p>
    <h2>The standing warning</h2>
    <p>Your final settlement is between you, your employer and — if needed — the labour ministry. No genuine government service will ask for your documents through a blog. <strong>Information, not legal advice</strong>, and never a channel for your personal data.</p>
  </div>
</main>
"""
    return head(f"Privacy — {SITE}", desc, "/privacy/", web_schema(f"Privacy — {SITE}", desc, "/privacy/")) + body + footer()

def page_404():
    title = f"Page not found — {SITE}"
    desc = "That page is not on the Wire. Head back to the latest posts on Gulf final settlement and gratuity."
    body = f"""{header()}
<main class="wrap">
  <div class="notfound plain">
    <p class="kicker">404</p>
    <h1>Not on the Wire</h1>
    <p>That page does not exist. The settlement rules, however, do — start from the <a href="/">latest posts</a> or the <a href="/posts/gulf-final-exit-master-checklist/">final-exit master checklist</a>.</p>
    <p><strong>Information, not legal advice.</strong></p>
  </div>
</main>
"""
    return head(title, desc, "/404.html") + body + footer()

FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
           '<rect width="64" height="64" rx="12" fill="#795548"/>'
           '<path d="M14 12 L26 52 L32 30 L38 52 L50 12" stroke="#ffffff" stroke-width="7" '
           'fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')

# ---------------------------------------------------------------- main
def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    return path

def main():
    urls = []
    def emit(path, html, url):
        write(path, html); urls.append(url)
    emit("index.html", page_home(), "/")
    for p in POSTS:
        emit(f'posts/{p["slug"]}/index.html', page_post(p), f'/posts/{p["slug"]}/')
    for slug in CATEGORIES:
        emit(f"category/{slug}/index.html", page_category(slug), f"/category/{slug}/")
    emit("about/index.html", page_about(), "/about/")
    emit("privacy/index.html", page_privacy(), "/privacy/")
    write("404.html", page_404())
    index = [{"slug": p["slug"], "title": p["title"], "desc": p["desc"],
              "category": CATEGORIES[p["category"]][0], "law": p["law"]} for p in POSTS]
    write("posts.json", json.dumps(index, indent=1))
    write("favicon.svg", FAVICON)
    items = "".join(f'  <url><loc>{BASE}{u}</loc><lastmod>{DATE}</lastmod></url>\n' for u in urls)
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + items + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    write(INDEXNOW_KEY + ".txt", INDEXNOW_KEY)
    print(f"Built {len(urls)} pages + 404")

if __name__ == "__main__":
    main()
