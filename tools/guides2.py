"""More guides. Bodies are HTML fragments placed inside <article class="prose">."""

MORE_GUIDES = [
    dict(
        slug="n8n-lead-follow-up", short="n8n lead follow-up", published="2027-01-02", media="auto",
        title="How to Build a Lead Follow-up Workflow in n8n | Nurexs",
        desc="Step by step: an n8n workflow that replies to new enquiries in minutes, logs them, alerts you and follows up until the lead answers, with error handling.",
        h1="How to build a lead follow-up workflow in n8n.",
        lede="Most small businesses lose leads in the gap between an enquiry arriving and someone replying. This workflow closes that gap: an instant reply, a record of every lead, an alert for you and polite follow-ups that stop when the lead answers.",
        faq=[("Do I need to self-host n8n for this?", "No. This workflow runs the same way on n8n Cloud or on a self-hosted server. Choose Cloud if nobody on the team wants to look after a server."),
             ("Can the follow-up be sent on WhatsApp?", "Yes, through the WhatsApp Business Platform. Messages you start outside the 24-hour window after a customer's last message must use a pre-approved template."),
             ("Will AI write the replies?", "It can draft them. For anything beyond a simple acknowledgement, have a person approve AI drafts before they are sent, at least until you trust the output.")],
        body="""
<h2>What the workflow does</h2>
<ol>
  <li>Catches every new enquiry, from your website form, an email inbox or an ad lead form.</li>
  <li>Saves it in one place and skips duplicates.</li>
  <li>Sends the lead a helpful reply within minutes.</li>
  <li>Alerts you with the details.</li>
  <li>Sends one or two follow-ups if there's no reply, and stops as soon as the lead answers or you mark them as handled.</li>
</ol>

<h2>Step 1: choose the trigger</h2>
<ul>
  <li><strong>Website form:</strong> point your form at an n8n <strong>Webhook</strong> node, or use n8n's own <strong>Form Trigger</strong> for a simple hosted form.</li>
  <li><strong>Email enquiries:</strong> a <strong>Gmail Trigger</strong> or <strong>IMAP</strong> node watching the inbox, filtered to enquiries only.</li>
  <li><strong>Ad lead forms:</strong> the platform's lead webhook or a scheduled pull of new leads.</li>
</ul>
<p>If leads come from several places, give each its own trigger and send them all into the same next step, so every lead is handled the same way.</p>

<h2>Step 2: clean, de-duplicate and store</h2>
<p>Normalise the fields first: trim spaces, lower-case the email address, format phone numbers with the country code. Then look the email up in your lead store, whether that's Google Sheets, an n8n Data Table, Airtable or your CRM. If it exists, update the record instead of creating a second one. Store the source, the time and a status such as <code>new</code>.</p>

<h2>Step 3: reply fast</h2>
<p>A quick, specific reply beats a long, late one. Send a short message that confirms what they asked for, says what happens next and when, and gives one way to reach you. Keep the template in one place so it's easy to update.</p>
<p>An AI step can sort enquiries by topic or urgency and draft a tailored reply. Keep a person in the loop for anything that promises prices, dates or commitments.</p>

<h2>Step 4: alert yourself</h2>
<p>Send yourself the lead's name, request and contact details by email, Slack, Telegram or WhatsApp. Include a link to the record so you can update its status in one click.</p>

<h2>Step 5: follow up, then stop</h2>
<ol>
  <li>Add a <strong>Wait</strong> node, for example two working days.</li>
  <li>Check the lead's status again. If they replied or you marked them as handled, stop.</li>
  <li>Otherwise send a short, friendly follow-up and set the status to <code>followed-up</code>.</li>
  <li>Repeat once at most. More than two follow-ups starts to feel like spam.</li>
</ol>
<p>Only email people who contacted you or agreed to hear from you, include an easy way to opt out, and follow the rules where your leads live, such as GDPR in the UK and EU or CASL in Canada.</p>

<h2>Step 6: make failures visible</h2>
<p>A workflow that fails silently is worse than none. Create a separate error workflow with an <strong>Error Trigger</strong> node that alerts you when any step fails, and set it as the error workflow in your main workflow's settings. Test it by breaking something on purpose.</p>

<h2>Step 7: test with real examples</h2>
<ul class="checks">
  <li>A normal enquiry gets a reply, a record and an alert</li>
  <li>The same person enquiring twice creates one record, not two</li>
  <li>A lead who replies gets no more follow-ups</li>
  <li>A broken credential triggers the error alert</li>
  <li>Someone else on the team can read a short note explaining the workflow</li>
</ul>
""",
        related=["n8n-automation", "landing-page-design"],
    ),
    dict(
        slug="landing-page-checklist", short="Landing page checklist", published="2027-01-02", media="landing",
        title="Landing Page Checklist: 12 Things Before You Launch | Nurexs",
        desc="A practical landing page checklist: one goal, a clear headline, proof, one call to action, fast loading, mobile layout, short forms, ad match and tracking.",
        h1="The landing page checklist: 12 things to check before you launch.",
        lede="A landing page has one job: get the right visitor to take one action. Run through these twelve checks before you send paid traffic to it.",
        faq=[("How long should a landing page be?", "As long as it takes to answer the visitor's questions and no longer. A simple offer can work in one screen; a considered purchase needs more detail and proof."),
             ("Should a landing page have navigation?", "Usually not. Removing the main menu keeps attention on the one action you want. Keep a logo link home and the legal links in the footer."),
             ("What is a good landing page load time?", "Google's Core Web Vitals treat a largest contentful paint of 2.5 seconds or less as good. Aim for that on a mid-range phone, not only on office Wi-Fi.")],
        body="""
<h2>Message</h2>
<ol>
  <li><strong>One goal.</strong> Decide the single action: book a call, buy, start a trial, join a list. Everything else on the page supports it or goes.</li>
  <li><strong>A headline that says the outcome.</strong> Visitors should know what they get within seconds. “Product photos that sell, delivered in 48 hours” beats “Elevate your brand”.</li>
  <li><strong>Matches what brought them.</strong> The headline and image should echo the ad, email or search result the visitor clicked. A mismatch feels like the wrong page.</li>
  <li><strong>Answers objections.</strong> Price or how pricing works, timing, what's included, what happens next, what if it doesn't work. Put the big ones near the call to action.</li>
</ol>

<h2>Proof</h2>
<ol start="5">
  <li><strong>Real evidence.</strong> Reviews with names, client logos you have permission to use, before-and-after examples, numbers you can back up. Never invent testimonials.</li>
  <li><strong>Show the thing.</strong> Product shots, a short demo video or screenshots of the result. Stock photos of smiling people prove nothing.</li>
</ol>

<h2>Action</h2>
<ol start="7">
  <li><strong>One clear call to action,</strong> repeated down the page, worded as what happens: “Get my quote”, not “Submit”.</li>
  <li><strong>A short form.</strong> Ask only for what you need to reply. Each extra field costs sign-ups; collect the rest later.</li>
</ol>

<h2>Technical</h2>
<ol start="9">
  <li><strong>Fast on a phone.</strong> Compress images, load video only when needed and test on a real mid-range phone. Google's guideline for a good largest contentful paint is 2.5 seconds or less.</li>
  <li><strong>Built for mobile first.</strong> Most paid social traffic is on phones. Check tap targets, text size and that the call to action is visible without hunting.</li>
  <li><strong>Tracking that works.</strong> Confirm the conversion event fires once per real conversion in your analytics and ad platforms, and respect cookie consent rules where your visitors are.</li>
  <li><strong>Search basics.</strong> A unique title and description, one H1, descriptive image alt text and a sharing image, so the page looks right when it's shared or found.</li>
</ol>

<h2>After launch</h2>
<p>Change one thing at a time, starting with the biggest lever: usually the headline or the offer. Give each version enough traffic to judge, and keep a short log of what you changed and what happened.</p>
""",
        related=["landing-page-design", "seo"],
    ),
    dict(
        slug="ai-product-video-ads", short="AI product video ads", published="2027-01-02", media="product",
        title="AI Product Video Ads for Online Stores: A Practical Guide | Nurexs",
        desc="Make AI product video ads that sell: start from real product photos, keep the product accurate, design the first seconds and follow platform AI rules.",
        h1="AI product video ads for online stores: a practical guide.",
        lede="AI can turn a few product photos into a week of video ads. The stores that get results treat AI as a camera crew, not an inventor: the product stays real, and the story around it does the selling.",
        faq=[("Can AI make a video from my product photos?", "Yes. Image-to-video tools can animate real product photos into short clips. Results are best with clean, well-lit photos from several angles."),
             ("Do I have to label AI-generated ads?", "It depends on the platform and the content. TikTok, for example, requires realistic AI-generated content to be labelled. Check each platform's current advertising policy before you publish."),
             ("What length works best for product video ads?", "Short. Most effective product ads make their point in 6 to 15 seconds, with the product and the main benefit in the first two.")]
        ,
        body="""
<h2>Start from real product photos</h2>
<p>Shoot or gather clean photos of the actual product: front, back, a close-up of the label or texture, and one in use. AI works best when it animates and stages a real product instead of imagining one.</p>

<h2>Keep the product accurate</h2>
<p>AI tools like to “improve” things: they change labels, add buttons, alter colours and bend packaging. Check every frame against the real product. An ad that shows something the customer won't receive breaks platform rules and consumer trust, and drives returns.</p>
<ul class="checks">
  <li>Logo, label text and colours match the real product</li>
  <li>Size and proportions look right next to hands or props</li>
  <li>No features, results or claims the product doesn't have</li>
</ul>

<h2>Design the first two seconds</h2>
<p>Most people decide almost instantly whether to keep watching. Open on the product in motion, a striking texture or the moment of use, not a logo card. Put a short on-screen line with the main benefit, large enough to read on a phone.</p>

<h2>Make one idea per ad</h2>
<p>Instead of one long video that says everything, make several short ones that each say one thing: the texture, the result, the gift-wrapped moment, the size comparison. Then let the ad platform show people the version that works.</p>

<h2>Export the right formats</h2>
<div class="table-wrap"><table>
  <thead><tr><th>Placement</th><th>Shape</th><th>Notes</th></tr></thead>
  <tbody>
    <tr><th>TikTok, Reels, Shorts, Stories</th><td>9:16 vertical</td><td>Keep text away from the bottom and right edges, where buttons sit.</td></tr>
    <tr><th>Facebook and Instagram feed</th><td>4:5 or 1:1</td><td>4:5 takes up more of the screen on phones.</td></tr>
    <tr><th>Website and product pages</th><td>1:1 or 16:9</td><td>Loop silently; don't rely on sound.</td></tr>
  </tbody>
</table></div>

<h2>Follow the platform rules</h2>
<p>Advertising platforms have their own rules about AI-generated and edited content, and they change often. TikTok requires realistic AI-generated content to be labelled, and Meta has disclosure rules for some ad categories. Read the current policy for every platform you advertise on, and keep the real product photos you worked from in case an ad is questioned.</p>

<h2>Measure what matters</h2>
<p>Judge ads on what they do, not how impressive they look. Compare hook rate (how many people watch past the first seconds), click-through rate and cost per purchase across versions. Keep the winners, remake the losers with a new opening, and add fresh variations every few weeks before results fade.</p>
""",
        related=["ai-product-videos", "short-form-clips"],
    ),
]
