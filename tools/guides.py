"""Guides and the about page. Bodies are HTML fragments placed inside <article class="prose">."""

GUIDES = [
    dict(
        slug="what-is-geo", published="2026-12-29", media="geo",
        title="What Is GEO? Generative Engine Optimization Explained | Nurexs",
        desc="Generative engine optimization (GEO) in plain English: how ChatGPT, Gemini, Perplexity and AI Overviews pick sources, and how a small business gets mentioned.",
        h1="What is GEO? Generative engine optimization, explained.",
        lede="GEO is the work of making your business easy for AI assistants to find, understand and recommend. Here's how those assistants choose what to say, and what a small business can actually do about it.",
        faq=[("What does GEO stand for?", "Generative engine optimization (or optimisation). It means improving how often and how accurately AI assistants such as ChatGPT, Gemini, Perplexity and Google AI Overviews mention your business."),
             ("Is GEO replacing SEO?", "No. AI assistants that search the web still rely on pages that are indexed and trusted, so SEO is the foundation. GEO adds a focus on clear, quotable answers and on the third-party sources assistants cite."),
             ("Do I need an llms.txt file for GEO?", "No. Google says no special files or markup are needed to appear in its AI features. An llms.txt file is optional and does little on its own.")],
        body="""
<h2>GEO in one sentence</h2>
<p>Generative engine optimization (GEO) is the practice of making sure that when someone asks an AI assistant a question your business can answer, such as <em>“who can automate my lead follow-up?”</em> or <em>“which serum should I buy for dry skin?”</em>, the assistant knows about you, understands what you do, and is confident enough to mention you.</p>
<p>It is sometimes called AI search optimization, answer engine optimization (AEO) or LLM optimization. The ideas are the same.</p>

<h2>How AI assistants decide what to say</h2>
<p>Assistants such as ChatGPT, Gemini, Perplexity, Copilot and Google's AI Overviews answer from two places:</p>
<ul>
  <li><strong>What the model learned in training.</strong> A snapshot of the public web, books and other text, frozen at a cut-off date. A new business usually isn't in it, and you can't edit it.</li>
  <li><strong>What it finds when it searches.</strong> For questions about products, services and anything recent, most assistants run a web search, read a handful of pages and summarise them, often with links. Google's AI features draw on Google's own index; other assistants use their own indexes or search partners.</li>
</ul>
<p>The second route is where a small business can make a difference. If the pages an assistant reads mention you clearly and consistently, you have a chance of being in the answer.</p>

<h2>What GEO work looks like in practice</h2>
<ol>
  <li><strong>Be indexed everywhere.</strong> Verify your site in Google Search Console and Bing Webmaster Tools and submit a sitemap. Google is explicit that pages must be indexed and eligible for a snippet to appear as a supporting link in its AI features.</li>
  <li><strong>Say who you are in plain words.</strong> Each important page should state what you do, for whom, where and how, in sentences an assistant can quote without rewriting. “We build n8n workflows for small businesses in Australia and the UK” beats “We unlock synergies”.</li>
  <li><strong>Answer the real questions.</strong> Write pages and FAQs around the questions customers ask before they buy: prices or how pricing works, timelines, comparisons, what you need from them.</li>
  <li><strong>Add structured data.</strong> Schema.org markup for your organisation, services, products, articles and FAQs makes the facts unambiguous to machines.</li>
  <li><strong>Be where assistants look.</strong> Assistants often cite directories, review sites, comparison articles, Reddit threads and YouTube videos rather than your own site. Find the sources that come up for your questions and earn a genuine place on them.</li>
  <li><strong>Keep your facts consistent.</strong> Your name, services, location and links should match across your website, Google Business Profile, LinkedIn and listings. Conflicting facts make an assistant less likely to commit to an answer.</li>
</ol>

<h2>What doesn't work</h2>
<ul>
  <li><strong>Keyword stuffing and hidden text.</strong> Assistants summarise meaning; repeating phrases doesn't help and can break search engines' spam policies.</li>
  <li><strong>Fake reviews and self-written “best of” lists.</strong> They breach platform rules, and assistants increasingly discount sources that look self-promotional.</li>
  <li><strong>Mass-produced pages.</strong> Hundreds of near-identical pages for every city or keyword count as scaled content abuse under Google's spam policies.</li>
  <li><strong>Relying on llms.txt.</strong> It's a proposed file that some tools read. Google says it doesn't need one for AI features. Add it if you like; don't expect it to move results.</li>
</ul>

<h2>How to check your own AI visibility</h2>
<p>You can start today without any tools:</p>
<ol>
  <li>Write down 10 questions a customer might ask before choosing a business like yours. Include your service, your location and a comparison: “best n8n consultant for a small business in Singapore”.</li>
  <li>Ask each question in ChatGPT (with search on), Gemini, Perplexity and Google, and note who gets mentioned and which sources are linked.</li>
  <li>Repeat every month with the same questions. The sources that keep appearing are your to-do list.</li>
</ol>

<h2>GEO and SEO side by side</h2>
<div class="table-wrap"><table>
  <thead><tr><th></th><th>SEO</th><th>GEO</th></tr></thead>
  <tbody>
    <tr><th>Goal</th><td>Rank in search results</td><td>Be mentioned in AI answers</td></tr>
    <tr><th>Unit of success</th><td>A click to your page</td><td>A mention, often with a link</td></tr>
    <tr><th>Main levers</th><td>Technical health, relevance, links</td><td>Clear facts, quotable answers, third-party citations</td></tr>
    <tr><th>Measured with</th><td>Search Console, Bing Webmaster Tools</td><td>Repeated prompt checks, plus search data</td></tr>
  </tbody>
</table></div>
<p>The short version: do SEO properly, write like you are answering a customer, and be present on the sites that people and assistants already trust.</p>
<p class="sources">Further reading: <a href="https://developers.google.com/search/docs/appearance/ai-features">Google Search Central: AI features and your website</a> · <a href="https://developers.google.com/search/docs/essentials/spam-policies">Google spam policies</a></p>
""",
        related=["geo", "seo"],
    ),
    dict(
        slug="n8n-vs-zapier-vs-make", published="2026-12-29", media="auto",
        title="n8n vs Zapier vs Make for Small Businesses | Nurexs",
        desc="A practical comparison of n8n, Zapier and Make for small businesses: pricing models, self-hosting, AI workflows, ease of use and when each one is the right choice.",
        h1="n8n vs Zapier vs Make: which one fits a small business?",
        lede="All three connect your apps and run tasks for you. They differ in how they charge, how much logic they handle and who looks after them. Here's how to choose.",
        faq=[("Is n8n free?", "The self-hosted community edition of n8n can be used for free under its fair-code licence, but you pay for and maintain the server. n8n Cloud is a paid, managed plan."),
             ("Is n8n harder to use than Zapier?", "A little. Zapier is the easiest to start with. n8n has a steeper learning curve but handles complex logic, code and AI steps more comfortably."),
             ("Which is cheapest for long workflows?", "Often n8n. Zapier and Make charge for each step or operation that runs, while n8n Cloud charges per workflow execution, so a long workflow costs the same as a short one.")],
        body="""
<h2>The short answer</h2>
<ul>
  <li><strong>Zapier</strong> if you need a few simple automations between popular apps and want the easiest set-up.</li>
  <li><strong>Make</strong> if you like building visually and need more branching than Zapier, at a lower price per step.</li>
  <li><strong>n8n</strong> if your workflows are long, use AI or custom code, handle sensitive data you'd rather keep on your own server, or run at high volume.</li>
</ul>

<h2>How each one charges</h2>
<p>This is the difference that surprises people most. Check each vendor's current pricing page before deciding, because plans change often.</p>
<ul>
  <li><strong>Zapier</strong> counts <em>tasks</em>: roughly every action step that runs. A ten-step workflow uses about ten times as many tasks as a one-step workflow.</li>
  <li><strong>Make</strong> counts each module that runs in a scenario. Also step-based, usually cheaper per step than Zapier.</li>
  <li><strong>n8n Cloud</strong> counts <em>executions</em>: one run of a workflow, however many steps it has. Self-hosted n8n has no per-run fee at all; you pay for the server instead.</li>
</ul>
<p>So for short, occasional workflows the pricing models barely matter. For long workflows that run hundreds of times a day, they can decide the bill.</p>

<h2>Side-by-side comparison</h2>
<div class="table-wrap"><table>
  <thead><tr><th></th><th>Zapier</th><th>Make</th><th>n8n</th></tr></thead>
  <tbody>
    <tr><th>Easiest to start</th><td>Yes</td><td>Fairly</td><td>Steeper</td></tr>
    <tr><th>Ready-made app connections</th><td>The largest library</td><td>Large</td><td>Large, plus any API via HTTP</td></tr>
    <tr><th>Branching and loops</th><td>Basic</td><td>Strong</td><td>Strong</td></tr>
    <tr><th>Custom code</th><td>Limited</td><td>Limited</td><td>JavaScript and Python in workflows</td></tr>
    <tr><th>AI agents and LLM steps</th><td>Yes</td><td>Yes</td><td>Yes, with built-in AI agent nodes</td></tr>
    <tr><th>Self-hosting</th><td>No</td><td>No</td><td>Yes</td></tr>
    <tr><th>Billing unit</th><td>Tasks</td><td>Module runs</td><td>Executions (Cloud) or server cost (self-hosted)</td></tr>
  </tbody>
</table></div>

<h2>When n8n is the better choice</h2>
<ul>
  <li><strong>AI inbox triage and lead follow-up.</strong> These workflows chain many steps: read the email, classify it with an AI model, look up the customer, draft a reply, wait for approval, update the CRM. Step-based pricing adds up fast; per-execution pricing doesn't.</li>
  <li><strong>Data you want to keep in-house.</strong> Self-hosting means customer data only passes through servers you control.</li>
  <li><strong>Odd or in-house systems.</strong> If an app has an API, n8n can call it even without a ready-made connector.</li>
</ul>

<h2>When Zapier or Make is the better choice</h2>
<ul>
  <li>You need two or three simple automations, such as “new form entry, add a row to a sheet”.</li>
  <li>Nobody on the team wants to look after anything technical.</li>
  <li>You rely on a niche app that only has a Zapier integration.</li>
</ul>

<h2>Self-hosted or cloud n8n?</h2>
<p>Self-hosting is cheaper at volume and keeps data on your server, but someone has to install updates, take backups and fix it when it stops. n8n Cloud removes that work for a monthly fee. For most small businesses without an IT person, Cloud is the safer start; you can move to self-hosted later.</p>

<h2>Switching from Zapier to n8n</h2>
<p>There's no one-click import. Workflows are rebuilt, which is a good moment to remove steps that are no longer needed. Start with the automation that costs the most tasks or breaks most often, run both in parallel for a week, then switch off the old one.</p>
<p class="sources">Further reading: <a href="https://docs.n8n.io/">n8n documentation</a> · <a href="https://zapier.com/pricing">Zapier pricing</a> · <a href="https://www.make.com/en/pricing">Make pricing</a></p>
""",
        related=["n8n-automation", "landing-page-design"],
    ),
    dict(
        slug="podcast-to-short-clips", published="2026-12-29", media="clips",
        title="How to Turn a Podcast Episode into Short Clips People Watch | Nurexs",
        desc="How to turn podcast and YouTube episodes into short vertical clips for Shorts, Reels, TikTok and LinkedIn: moments, hooks, captions, framing and posting.",
        h1="How to turn a podcast episode into short clips people watch.",
        lede="One good episode can feed your Shorts, Reels, TikTok and LinkedIn for a week. The difference between clips that get watched and clips that get skipped is mostly in the first few seconds.",
        faq=[("How long should a podcast clip be?", "Long enough to make one complete point. For most clips that's between 20 and 60 seconds; cut anything that doesn't serve the point."),
             ("Do short clips need captions?", "Yes. Many people scroll with the sound off, and captions also help viewers follow fast speech and accents."),
             ("How many clips should I post per episode?", "Post as many as are genuinely strong. Three excellent clips beat ten average ones, and posting consistently matters more than volume.")],
        body="""
<h2>1. Record with clips in mind</h2>
<p>Clips are easier when the recording is good: a separate camera or frame for each speaker, decent audio, and enough space around each person to crop to a vertical 9:16 frame. If you only have one wide shot, make sure faces aren't at the very edges.</p>

<h2>2. Find moments that stand on their own</h2>
<p>A good clip makes sense to someone who has never heard of your show. While reviewing the transcript, look for:</p>
<ul>
  <li><strong>A clear opinion</strong>, especially one people might disagree with.</li>
  <li><strong>A short story</strong> with a beginning, a turn and an ending.</li>
  <li><strong>A specific answer</strong> to a question your audience asks.</li>
  <li><strong>A number or a result</strong> that's surprising or concrete.</li>
</ul>
<p>AI clipping tools can suggest candidates quickly. Treat their picks as a shortlist, not the final cut: they often choose moments that depend on context the viewer doesn't have.</p>

<h2>3. Start with the strongest line</h2>
<p>People decide in the first second or two whether to keep watching. Don't start where the speaker started; start where the point gets interesting. If the best line comes 20 seconds in, open with it, then return to the setup if you need it.</p>

<h2>4. Cut tighter than feels natural</h2>
<p>Remove filler words, long pauses, false starts and “as I was saying”. Keep breaths and natural rhythm so it doesn't sound robotic. End as soon as the point lands. A clip that ends a beat early gets replayed; one that drags gets skipped.</p>

<h2>5. Frame it for a phone</h2>
<ul>
  <li>Crop to 9:16 and keep the speaker's face in the upper half, away from the platform's buttons and captions.</li>
  <li>For two speakers, switch the frame to whoever is talking, or stack both on screen.</li>
  <li>Make a 1:1 or 16:9 version only for places that need it, such as LinkedIn or a website.</li>
</ul>

<h2>6. Add captions people can read</h2>
<p>Burned-in captions, a few words at a time, large enough to read on a small screen, in high contrast. Check names and technical terms by hand: automatic transcription gets them wrong most often. Highlight a key word now and then, not every word.</p>

<h2>7. Write a title and a caption</h2>
<p>Put a short on-screen title in the first seconds that tells viewers what they'll get (“Why we stopped running ads”). In the post caption, add context, the guest's name and a pointer to the full episode.</p>

<h2>8. Post consistently and learn</h2>
<p>Pick a rhythm you can keep, such as one clip a day across platforms. After a few weeks, compare which clips kept people watching longest. Make more of those kinds of moments, and say so to your guests before you record.</p>

<h2>A quick checklist</h2>
<ul class="checks">
  <li>Makes sense without the rest of the episode</li>
  <li>Strongest line in the first two seconds</li>
  <li>One point per clip, ending as soon as it lands</li>
  <li>9:16, face in the upper half</li>
  <li>Readable captions, names checked</li>
  <li>On-screen title and a post caption that points to the full episode</li>
</ul>
""",
        related=["short-form-clips", "ai-product-videos"],
    ),
]

ABOUT = dict(
    title="About Nurexs and J | Video, Web and Automation Studio",
    desc="Nurexs is a small remote studio run by J, making short clips, AI product videos and landing pages, and working on SEO, GEO and n8n automation for clients worldwide.",
    h1="Hey, I'm J.",
    lede="I run Nurexs, a small remote studio for video, landing pages, search and automation.",
)
